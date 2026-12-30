// Audiobook files with "jump ahead": Cloudflare's static files always send the whole file, so players can't skip to a part that hasn't
// downloaded yet (and Safari may refuse to play). This answers a request for part of a chapter with just that part (206).
// Sizes come from worker/audio-sizes.js, written by build.py, because the size isn't available on the stored file here.
import sizes from './audio-sizes.js';

const etagOf = r => r.headers.get('etag');

// Copy bytes start..end of a stream. Big reads keep the work per request small (the free plan allows 10 ms of CPU):
// drop everything before `start`, then hand an open end straight over, or copy a short piece.
const STEP = 1 << 19;
async function copyPart(body, writable, start, end, size) {
  const reader = body.getReader({ mode: 'byob' }); let buf = new ArrayBuffer(STEP), pos = 0, open = true;
  const read = async want => { const r = await reader.readAtLeast(want, new Uint8Array(buf, 0, want)); if (!r.value) return null; buf = r.value.buffer; pos += r.value.byteLength; return r.value; };
  try {
    while (pos < start) if (!await read(Math.min(STEP, start - pos))) return await writable.abort('short file');
    if (end === size - 1) { reader.releaseLock(); open = false; return await body.pipeTo(writable); }
    const w = writable.getWriter();
    while (pos <= end) { const v = await read(Math.min(STEP, end + 1 - pos)); if (!v) return await w.abort('short file'); await w.write(v.slice()); }
    await w.close();
  } finally { if (open) reader.cancel().catch(() => {}); }
}

export const isBookAudio = p => /^\/book\/.+\/audio\/[^/]+\.mp3$/.test(p);

export async function bookAudio(request, env, ctx, url) {
  const range = request.headers.get('range'), size = sizes[url.pathname];
  const h = new Headers(request.headers); h.delete('range'); h.delete('if-range');
  const file = await env.ASSETS.fetch(new Request(request.url, { method: request.method, headers: h }));
  if (file.status !== 200 || !size) return file;
  const out = new Headers(file.headers); out.set('accept-ranges', 'bytes');
  const whole = () => new Response(file.body, { status: 200, headers: out });
  const m = /^bytes=(\d*)-(\d*)$/.exec((range || '').trim()); if (request.method !== 'GET' || !m || (!m[1] && !m[2])) return whole();
  const cond = request.headers.get('if-range'); if (cond && cond !== etagOf(file)) return whole(); // the file changed since the player started
  let start, end;
  if (!m[1]) { start = Math.max(0, size - +m[2]); end = size - 1; if (+m[2] === 0) start = size; } else { start = +m[1]; end = m[2] ? Math.min(+m[2], size - 1) : size - 1; if (m[2] && +m[2] < start) return whole(); }
  if (start >= size) { if (file.body) await file.body.cancel(); out.delete('content-length'); out.set('content-range', 'bytes */' + size); return new Response(null, { status: 416, headers: out }); }
  out.set('content-range', `bytes ${start}-${end}/${size}`); out.set('content-length', String(end - start + 1));
  const { readable, writable } = new FixedLengthStream(end - start + 1);
  ctx.waitUntil(copyPart(file.body, writable, start, end, size).catch(() => {})); // the player often closes a request early
  return new Response(readable, { status: 206, headers: out });
}
