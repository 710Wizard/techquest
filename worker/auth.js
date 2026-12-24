// Optional accounts: sign in with Google or Facebook, so progress follows the person between devices.
//   GET    /api/auth/start?p=google|facebook&age=1   sends the person to the provider
//   GET    /api/auth/cb/<provider>                    comes back here, opens a session, returns to the app
//   GET    /api/me · DELETE /api/me                   who is signed in · delete the account and everything stored for it
//   GET|PUT /api/progress                             the saved progress
//   POST   /api/auth/logout
// What is stored: a random user id, the provider's id for this app, the first name, the progress, and a hash of each session.
// No email, no password, no picture, no provider tokens. Two providers are never joined by email, because that would let
// someone who controls an address take over another person's account.
// A provider is on only when its keys are set as Worker secrets: GOOGLE_ID + GOOGLE_SECRET, FACEBOOK_ID + FACEBOOK_SECRET.
const DAY = 86400, SESSION = 90 * DAY, MAX = 600000;
const enc = new TextEncoder();
const b64u = b => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const unb64 = s => new TextDecoder().decode(Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0)));
const rand = n => b64u(crypto.getRandomValues(new Uint8Array(n)));
const sha = async s => b64u(await crypto.subtle.digest('SHA-256', enc.encode(s)));
const now = () => Math.floor(Date.now() / 1000);
const json = (o, status = 200, h = {}) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', ...h } });
const cookie = (r, n) => { const m = (r.headers.get('cookie') || '').split(/;\s*/).find(c => c.startsWith(n + '=')); return m ? m.slice(n.length + 1) : ''; };
const setC = (n, v, age, site) => `${n}=${v}; Path=/; Max-Age=${age}; HttpOnly; Secure; SameSite=${site || 'Lax'}`;
const SC = '__Host-tq', FC = '__Host-tqf';

const P = {
  google: {
    keys: e => [e.GOOGLE_ID, e.GOOGLE_SECRET], auth: 'https://accounts.google.com/o/oauth2/v2/auth', token: 'https://oauth2.googleapis.com/token', scope: 'openid profile',
    async who(t, f, id) { // the token comes straight from Google over HTTPS, so its claims can be read without checking the signature again
      const c = JSON.parse(unb64(String(t.id_token).split('.')[1]));
      if (c.aud !== id || !/^(https:\/\/)?accounts\.google\.com$/.test(c.iss) || c.exp < now() || c.nonce !== f.n || !c.sub) throw new Error('token');
      return { sub: c.sub, name: c.given_name || c.name || '' };
    },
  },
  facebook: {
    keys: e => [e.FACEBOOK_ID, e.FACEBOOK_SECRET], auth: 'https://www.facebook.com/v26.0/dialog/oauth', token: 'https://graph.facebook.com/v26.0/oauth/access_token', scope: 'public_profile',
    async who(t, f, id, secret, base) {
      const k = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
      const proof = [...new Uint8Array(await crypto.subtle.sign('HMAC', k, enc.encode(t.access_token)))].map(x => x.toString(16).padStart(2, '0')).join('');
      const r = await fetch((base || 'https://graph.facebook.com/v26.0') + '/me?fields=id,first_name&appsecret_proof=' + proof, { headers: { authorization: 'Bearer ' + t.access_token } });
      const d = await r.json(); if (!r.ok || !d.id) throw new Error('profile'); return { sub: d.id, name: d.first_name || '' };
    },
  },
};
export const providers = env => env.DB ? Object.keys(P).filter(p => P[p].keys(env).every(Boolean)) : [];

let ready = false;
async function db(env) {
  if (!ready) { await env.DB.batch([
    'CREATE TABLE IF NOT EXISTS users (id TEXT PRIMARY KEY, name TEXT, created INTEGER, age16 INTEGER)',
    'CREATE TABLE IF NOT EXISTS identities (provider TEXT, sub TEXT, user_id TEXT NOT NULL, PRIMARY KEY (provider, sub))',
    'CREATE TABLE IF NOT EXISTS sessions (hash TEXT PRIMARY KEY, user_id TEXT NOT NULL, expires INTEGER)',
    'CREATE TABLE IF NOT EXISTS progress (user_id TEXT PRIMARY KEY, data TEXT, updated INTEGER)',
  ].map(q => env.DB.prepare(q))); ready = true; }
  return env.DB;
}
async function userOf(request, env) {
  const t = cookie(request, SC); if (!t) return null;
  return (await db(env)).prepare('SELECT u.id, u.name, i.provider FROM sessions s JOIN users u ON u.id = s.user_id JOIN identities i ON i.user_id = u.id WHERE s.hash = ? AND s.expires > ?').bind(await sha(t), now()).first();
}
const home = (url, how, cookies = []) => { const h = new Headers({ location: url.origin + '/?login=' + how + '#prefs', 'cache-control': 'no-store' }); cookies.forEach(c => h.append('set-cookie', c)); return new Response(null, { status: 302, headers: h }); };

export async function auth(request, env, url, sameSite) {
  const path = url.pathname, on = providers(env);
  if (!on.length) return json({ error: 'sign-in is not set up' }, 503);
  if (path === '/api/auth/start' && request.method === 'GET') {
    const p = url.searchParams.get('p'); if (!on.includes(p)) return json({ error: 'provider' }, 400);
    if (url.searchParams.get('age') !== '1') return json({ error: 'age' }, 400);
    if (!sameSite) return json({ error: 'origin' }, 403);
    const f = { p, s: rand(24), n: rand(16), v: rand(48) }; const c = P[p], [id] = c.keys(env);
    const u = new URL(env.OAUTH_TEST_BASE ? env.OAUTH_TEST_BASE + '/' + p + '/auth' : c.auth);
    const q = { client_id: id, redirect_uri: url.origin + '/api/auth/cb/' + p, response_type: 'code', scope: c.scope, state: f.s };
    if (p === 'google') Object.assign(q, { nonce: f.n, code_challenge: await sha(f.v), code_challenge_method: 'S256', prompt: 'select_account' });
    Object.entries(q).forEach(([k, v]) => u.searchParams.set(k, v));
    return new Response(null, { status: 302, headers: { location: u.href, 'cache-control': 'no-store', 'set-cookie': setC(FC, b64u(enc.encode(JSON.stringify(f))), 600) } });
  }
  const m = /^\/api\/auth\/cb\/(google|facebook)$/.exec(path);
  if (m && request.method === 'GET') {
    const p = m[1], clear = setC(FC, '', 0); let f = null; try { f = JSON.parse(unb64(cookie(request, FC))); } catch (e) {}
    if (url.searchParams.get('error')) return home(url, 'cancel', [clear]);
    const code = url.searchParams.get('code'); if (!f || f.p !== p || !code || url.searchParams.get('state') !== f.s || !on.includes(p)) return home(url, 'fail', [clear]);
    try {
      const c = P[p], [id, secret] = c.keys(env), T = env.OAUTH_TEST_BASE;
      const body = new URLSearchParams({ client_id: id, client_secret: secret, code, redirect_uri: url.origin + '/api/auth/cb/' + p, grant_type: 'authorization_code' }); if (p === 'google') body.set('code_verifier', f.v);
      const r = await fetch(T ? T + '/' + p + '/token' : c.token, { method: 'POST', body }); if (!r.ok) throw new Error('exchange ' + r.status);
      const who = await c.who(await r.json(), f, id, secret, T && T + '/' + p); const name = String(who.name).replace(/[<>"`]/g, '').slice(0, 30);
      const D = await db(env); let uid = (await D.prepare('SELECT user_id FROM identities WHERE provider = ? AND sub = ?').bind(p, who.sub).first() || {}).user_id;
      if (!uid) { uid = crypto.randomUUID(); await D.batch([D.prepare('INSERT INTO users VALUES (?, ?, ?, 1)').bind(uid, name, now()), D.prepare('INSERT INTO identities VALUES (?, ?, ?)').bind(p, who.sub, uid)]); }
      const t = rand(32); await D.batch([D.prepare('DELETE FROM sessions WHERE expires < ?').bind(now()), D.prepare('INSERT INTO sessions VALUES (?, ?, ?)').bind(await sha(t), uid, now() + SESSION)]);
      return home(url, 'ok', [clear, setC(SC, t, SESSION)]);
    } catch (e) { console.error('sign-in', p, String(e && e.message)); return home(url, 'fail', [clear]); }
  }
  if (!sameSite) return json({ error: 'origin' }, 403);
  if (path === '/api/auth/logout' && request.method === 'POST') { const t = cookie(request, SC); if (t) await (await db(env)).prepare('DELETE FROM sessions WHERE hash = ?').bind(await sha(t)).run(); return json({ ok: true }, 200, { 'set-cookie': setC(SC, '', 0) }); }
  const me = await userOf(request, env);
  if (path === '/api/me' && request.method === 'GET') return json({ user: me ? { key: (await sha('key|' + me.id)).slice(0, 16), name: me.name, provider: me.provider } : null });
  if (!me) return json({ error: 'signed out' }, 401);
  const D = env.DB;
  if (path === '/api/me' && request.method === 'DELETE') { await D.batch(['progress', 'sessions', 'identities'].map(t => D.prepare(`DELETE FROM ${t} WHERE user_id = ?`).bind(me.id)).concat(D.prepare('DELETE FROM users WHERE id = ?').bind(me.id))); return json({ ok: true }, 200, { 'set-cookie': setC(SC, '', 0) }); }
  if (path === '/api/progress' && request.method === 'GET') { const r = await D.prepare('SELECT data FROM progress WHERE user_id = ?').bind(me.id).first(); return r ? new Response(r.data, { headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } }) : json(null); }
  if (path === '/api/progress' && request.method === 'PUT') {
    const text = await request.text(); if (text.length > MAX) return json({ error: 'size' }, 413);
    try { const o = JSON.parse(text); if (!o || typeof o !== 'object' || typeof o.done !== 'object') throw 0; } catch (e) { return json({ error: 'format' }, 400); }
    await D.prepare('INSERT INTO progress VALUES (?, ?, ?) ON CONFLICT (user_id) DO UPDATE SET data = excluded.data, updated = excluded.updated').bind(me.id, text, now()).run(); return json({ ok: true });
  }
  return json({ error: 'not found' }, 404);
}
