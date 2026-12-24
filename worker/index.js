import { auth, providers } from './auth.js';
// TechQuest Worker: serves the static site and a text-to-speech endpoint.
//   GET /api/tts?l=en|pt|es&t=<text>  ->  audio/mpeg
// English and Spanish use Deepgram Aura 2 on Workers AI (MeloTTS was retired on 2026-11-20).
// Portuguese uses Inworld TTS-2 through Workers AI (multilingual voices; the language comes from the text).
// Every clip is cached at the edge, so a sentence is only generated once.
// If a voice is not available on the account the endpoint answers 503 and the app falls back to the device voice.

const MAX = 1200;
const VOICE_PT = 'Julia';
const AURA = { en: { model: '@cf/deepgram/aura-2-en', speaker: 'asteria' }, es: { model: '@cf/deepgram/aura-2-es', speaker: 'diana' } };

function b64ToBytes(b64) {
  const bin = atob(b64);
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
}

async function toBytes(r) {
  if (!r) throw new Error('empty response');
  if (r instanceof ReadableStream) return new Uint8Array(await new Response(r).arrayBuffer());
  if (r instanceof ArrayBuffer) return new Uint8Array(r);
  if (ArrayBuffer.isView(r)) return new Uint8Array(r.buffer, r.byteOffset, r.byteLength);
  if (r instanceof Response) { if (!r.ok) throw new Error('model ' + r.status + ' ' + (await r.text()).slice(0, 150)); return new Uint8Array(await r.arrayBuffer()); }
  const a = r.audio ?? (r.result && r.result.audio) ?? r.audioContent;
  if (!a) throw new Error('no audio in response');
  if (typeof a === 'string') {
    if (/^https?:\/\//.test(a)) {
      const f = await fetch(a);
      if (!f.ok) throw new Error('audio url ' + f.status);
      return new Uint8Array(await f.arrayBuffer());
    }
    return b64ToBytes(a.replace(/^data:audio\/[a-z0-9]+;base64,/, ''));
  }
  return toBytes(a);
}

async function synth(env, lang, text) {
  if (lang === 'pt') {
    const r = await env.AI.run('inworld/tts-2', { text, voice_id: VOICE_PT, output_format: 'mp3', temperature: 1, timestamp_type: 'none', sample_rate: 24000, bit_rate: 64000 });
    return toBytes(r);
  }
  const a = AURA[lang];
  try {
    return await toBytes(await env.AI.run(a.model, { text, speaker: a.speaker, encoding: 'mp3' }, { returnRawResponse: true }));
  } catch (e) {
    // a speaker name the model doesn't know: try its default voice
    return toBytes(await env.AI.run(a.model, { text, encoding: 'mp3' }, { returnRawResponse: true }));
  }
}

function json(obj, status) {
  return new Response(JSON.stringify(obj), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
}

const ip = r => r.headers.get('cf-connecting-ip') || 'unknown';
const tooMany = async (limiter, key) => { if (!limiter) return false; const { success } = await limiter.limit({ key }); return !success; };
function sameSite(request, url) {
  const origin = request.headers.get('origin'), site = request.headers.get('sec-fetch-site');
  return !(origin && origin !== url.origin) && !(site && site !== 'same-origin');
}

// Optional sync: /api/sync/<id>. The browser encrypts the progress before sending it, and the id is made from the person's
// private code, so this only stores a locked file. Copies nobody opens or updates for a year are deleted automatically.
const SYNC_MAX = 400000;
async function sync(request, env, url) {
  if (!env.SYNC) return json({ error: 'sync is not set up' }, 503);
  if (!sameSite(request, url)) return json({ error: 'origin' }, 403);
  const id = url.pathname.slice('/api/sync/'.length);
  if (!/^[0-9a-f]{64}$/.test(id)) return json({ error: 'id' }, 400);
  if (await tooMany(env.SYNC_USER, ip(request))) return json({ error: 'busy' }, 429);
  if (request.method === 'GET') { const v = await env.SYNC.get(id, 'arrayBuffer'); return v ? new Response(v, { headers: { 'content-type': 'application/octet-stream', 'cache-control': 'no-store' } }) : json({ error: 'none' }, 404); }
  if (request.method === 'DELETE') { await env.SYNC.delete(id); return json({ ok: true }, 200); }
  if (request.method !== 'PUT') return json({ error: 'method' }, 405);
  if (+(request.headers.get('content-length') || 0) > SYNC_MAX) return json({ error: 'size' }, 413);
  const body = await request.arrayBuffer(); if (body.byteLength < 29 || body.byteLength > SYNC_MAX) return json({ error: 'size' }, 413);
  await env.SYNC.put(id, body, { expirationTtl: 31536000 }); return json({ ok: true }, 200);
}

async function tts(request, env, ctx) {
  const url = new URL(request.url);
  const lang = (url.searchParams.get('l') || 'en').slice(0, 2);
  const text = (url.searchParams.get('t') || '').replace(/\s+/g, ' ').trim().slice(0, MAX);
  if (!['en', 'pt', 'es'].includes(lang)) return json({ error: 'language' }, 400);
  if (!text) return json({ error: 'text' }, 400);
  // only the TechQuest pages may use the voice
  if (!sameSite(request, url)) return json({ error: 'origin' }, 403);
  if (!env.AI) return json({ error: 'Workers AI is not connected', fallback: true }, 503);

  const key = new Request(url.origin + '/api/tts?l=' + lang + '&t=' + encodeURIComponent(text), { method: 'GET' });
  const cache = caches.default;
  const hit = await cache.match(key);
  if (hit) return hit;
  // only new sentences cost AI usage, so only those are counted: per visitor, and for the whole site as a ceiling
  if (await tooMany(env.TTS_USER, ip(request)) || await tooMany(env.TTS_ALL, 'all')) return json({ error: 'busy', fallback: true }, 429);
  let bytes;
  try {
    bytes = await synth(env, lang, text);
  } catch (e) {
    return json({ error: String((e && e.message) || e).slice(0, 200), fallback: true }, 503);
  }
  if (!bytes || bytes.length < 200) return json({ error: 'empty audio', fallback: true }, 503);
  const res = new Response(bytes, { headers: { 'content-type': 'audio/mpeg', 'cache-control': 'public, max-age=31536000, immutable', 'access-control-allow-origin': url.origin } });
  ctx.waitUntil(cache.put(key, res.clone()));
  return res;
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === '/api/tts') {
      if (request.method !== 'GET') return json({ error: 'method' }, 405);
      return tts(request, env, ctx);
    }
    if (url.pathname === '/api/health') return json({ ok: true, ai: !!env.AI, sync: !!env.SYNC, login: providers(env) }, 200);
    if (/^\/api\/(auth\/|me$|progress$)/.test(url.pathname)) return (await tooMany(env.SYNC_USER, 'a|' + ip(request))) ? json({ error: 'busy' }, 429) : auth(request, env, url, sameSite(request, url));
    if (url.pathname.startsWith('/api/sync/')) return sync(request, env, url);
    return env.ASSETS.fetch(request);
  },
};
