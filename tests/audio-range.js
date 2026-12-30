// The audiobook server (worker/audio.js): asking for part of a chapter gives exactly that part, so skipping works. No browser needed.
//   npx wrangler dev --local --port 8787   then   node tests/audio-range.js      (TQ_WORKER=https://… checks another address)
const U = process.env.TQ_WORKER || 'http://localhost:8787', P = '/book/vol1/pt/audio/ch01.mp3';
let bad = 0; const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) bad++; };
const get = async (range, more) => { const r = await fetch(U + P, { headers: Object.assign(range ? { range } : {}, more) }); return { s: r.status, h: r.headers, b: Buffer.from(await r.arrayBuffer()) }; };
(async () => {
  const all = await get(), n = all.b.length; ok(all.s === 200 && n > 1e6, `whole file: ${all.s}, ${n} bytes`); ok(all.h.get('accept-ranges') === 'bytes', 'says that skipping is possible');
  const part = async (range, a, z, name) => { const r = await get(range); ok(r.s === 206 && r.h.get('content-range') === `bytes ${a}-${z}/${n}` && r.b.equals(all.b.subarray(a, z + 1)), `${name}: ${r.s} ${r.h.get('content-range')} ${r.b.length} bytes`); };
  await part('bytes=0-1', 0, 1, 'first two bytes (what Safari asks first)');
  await part('bytes=0-', 0, n - 1, 'from the start to the end');
  await part(`bytes=${n >> 1}-`, n >> 1, n - 1, 'from the middle to the end');
  await part('bytes=5000001-5300000', 5000001, 5300000, 'a piece in the middle');
  await part('bytes=-1000', n - 1000, n - 1, 'the last 1000 bytes');
  await part(`bytes=${n - 1}-${n + 500}`, n - 1, n - 1, 'an end past the file');
  const past = await get(`bytes=${n}-`); ok(past.s === 416 && past.h.get('content-range') === `bytes */${n}`, `past the end: ${past.s}`);
  const old = await get('bytes=0-1', { 'if-range': '"old"' }); ok(old.s === 200 && old.b.length === n, 'a changed file is sent whole');
  const tag = all.h.get('etag'); if (tag) { const same = await get('bytes=0-1', { 'if-range': tag }); ok(same.s === 206 || /^W\//.test(tag), `same file, same tag: ${same.s}`); }
  const none = await fetch(U + '/book/vol1/pt/audio/ch99.mp3'); ok(!/audio/.test(none.headers.get('content-type') || ''), 'a missing chapter is not audio');
  const tts = await fetch(U + '/api/tts?l=en&t=Hello'); ok(!/audio/.test(tts.headers.get('content-type') || ''), `the paid voice is gone: ${tts.status}`);
  const he = await (await fetch(U + '/api/health')).json(); ok(he.ok && !('ai' in he), 'no AI service connected');
  process.exit(bad ? 1 : 0);
})();
