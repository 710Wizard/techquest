import { auth, providers } from './auth.js';
import { bookAudio, isBookAudio } from './audio.js';
// TechQuest Worker: serves the static site, the audiobook files (with jump-ahead), optional sign-in and optional sync.
// It uses no paid AI: every voice in the app is a recording made in advance or the device's own voice.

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

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (isBookAudio(url.pathname)) return bookAudio(request, env, ctx, url);
    if (url.pathname === '/api/health') return json({ ok: true, sync: !!env.SYNC, login: providers(env) }, 200);
    if (/^\/api\/(auth\/|me$|progress$)/.test(url.pathname)) return (await tooMany(env.SYNC_USER, 'a|' + ip(request))) ? json({ error: 'busy' }, 429) : auth(request, env, url, sameSite(request, url));
    if (url.pathname.startsWith('/api/sync/')) return sync(request, env, url);
    return env.ASSETS.fetch(request);
  },
};
