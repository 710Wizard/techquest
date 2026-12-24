/* Quick start, offline books, sync with a private code, voice and sync protection.
   Needs the site served by the Worker with a KV namespace bound as SYNC (wrangler dev), then: TQ_URL=http://localhost:8787 node tests/next.js */
const { chromium, devices } = require('playwright'); const U = process.env.TQ_URL || 'http://localhost:8787';
(async () => {
  const b = await chromium.launch(); let bad = 0; const errs = []; const ok = (c, m) => { if (!c) bad++; console.log((c ? 'PASS ' : 'FAIL ') + m); };
  const mk = async (s, o) => { const c = await b.newContext({ ...devices['iPhone 13'], ...o }); if (s) await c.addInitScript(s => { if (!localStorage.getItem('techquest-v1')) localStorage.setItem('techquest-v1', JSON.stringify(s)); sessionStorage.setItem('tq-splash', '1'); }, s); const p = await c.newPage(); p.on('pageerror', e => errs.push(e.message)); return p; };
  const base = { lang: 'pt', tour: 1, onb: { done: 1 }, done: {} };
  // a tap while the app is still downloading is not lost
  let p = await mk(null, { serviceWorkers: 'block' }); await p.route(/\/js\//, async r => { await new Promise(z => setTimeout(z, 1500)); r.continue(); }); p.goto(U).catch(() => {}); await p.waitForSelector('#boot'); await p.waitForTimeout(400); ok(await p.isVisible('.sp-ctitle'), 'start screen shows before the app has downloaded'); await p.click('#boot'); await p.waitForSelector('.tour', { timeout: 15000 }); ok(true, 'early tap opens the app when ready');
  for (let i = 0; i < 6; i++) await p.click('.tour-n'); await p.waitForTimeout(500); ok((await p.evaluate(() => location.hash)) === '#m-hw1', 'tutorial leads to the first lesson'); await p.context().close();
  // the books save themselves: nothing to tap
  p = await mk(base); const reqs = []; p.on('request', r => { if (/\/book\/.*json/.test(r.url())) reqs.push(r.url()); });
  await p.goto(U + '/#library'); await p.evaluate(() => navigator.serviceWorker.ready); await p.waitForSelector('.off-row .off-ok', { timeout: 120000 }); ok(true, 'all books saved in the background (' + reqs.length + ' files)');
  await p.reload(); await p.waitForTimeout(6500); reqs.length = 0; await p.reload(); await p.waitForTimeout(6000); ok(reqs.length === 0, 'the next visit downloads no chapter again (' + reqs.length + ')');
  await p.evaluate(() => { const m = JSON.parse(localStorage.getItem('tq-off')); m['vol2/pt/ch03.json'] = 'old'; localStorage.setItem('tq-off', JSON.stringify(m)); }); await p.reload(); await p.waitForTimeout(6000); ok(reqs.length === 1 && /vol2\/pt\/ch03/.test(reqs[0]), 'only a revised chapter is fetched');
  await p.context().setOffline(true); await p.reload(); await p.waitForTimeout(1200); for (const r of ['read-vol7-9', 'read-vol1-7']) { await p.evaluate(h => { location.hash = h; }, r); await p.waitForTimeout(1500); ok((await p.evaluate(() => document.querySelector('.rd-flow').textContent.length)) > 5000, r + ' reads offline without ever being opened'); }
  await p.evaluate(() => { location.hash = 'v3ch-5'; }); await p.waitForTimeout(1200); ok((await p.evaluate(() => (document.querySelector('.bk-read') || { textContent: '' }).textContent.length)) > 5000, 'course chapter reads offline'); await p.evaluate(() => { location.hash = 'gallery'; }); await p.waitForTimeout(900); ok(await p.evaluate(() => document.querySelectorAll('#app svg').length) > 3, 'equipment drawings work offline'); await p.context().close();
  const sv = await b.newContext({ ...devices['iPhone 13'] }); await sv.addInitScript(() => Object.defineProperty(navigator, 'connection', { value: { saveData: true } })); const q = await sv.newPage(); let nb = 0; q.on('request', r => { if (/\/book\//.test(r.url())) nb++; }); await q.goto(U); await q.waitForTimeout(6000); ok(nb === 0, 'data saver mode is respected'); await sv.close();
  // sync
  const a = await mk({ ...base, name: 'Ana', xp: 300, done: { hw1: { best: 5, passed: true } } }), c = await mk({ ...base, xp: 90, done: { net2: { best: 4, passed: true } } });
  await a.goto(U + '/#prefs'); await a.waitForSelector('.sy-on'); await a.click('.sy-on'); await a.waitForSelector('.sy-code'); const code = await a.textContent('.sy-code'); ok(/^([A-Z2-9]{5}-){3}[A-Z2-9]{5}$/.test(code), 'private code created');
  await c.goto(U + '/#prefs'); await c.waitForSelector('.sy-in'); await c.fill('.sy-in', 'AAAAA-AAAAA-AAAAA-AAAAA'); await c.click('.sy-join'); await c.waitForSelector('.sy-msg .bad'); ok(true, 'wrong code is refused');
  await c.fill('.sy-in', code.toLowerCase()); await c.click('.sy-join'); await c.waitForSelector('.sy-code', { timeout: 15000 }); await c.waitForTimeout(500); const S = await c.evaluate(() => window.__TQ.S); ok(S.done.hw1 && S.done.net2 && S.xp === 300 && S.name === 'Ana', 'second device keeps the work of both');
  await a.click('.sy-now'); await a.waitForSelector('.sy-msg .good'); ok(await a.evaluate(() => !!window.__TQ.S.done.net2), 'first device receives it too');
  const id = await a.evaluate(async c => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode('tq-id|' + c.replace(/-/g, ''))))].map(x => x.toString(16).padStart(2, '0')).join(''), code);
  const raw = await (await fetch(U + '/api/sync/' + id)).text(); ok(raw.length > 50 && !/Ana|hw1|xp/.test(raw), 'the server only holds an encrypted copy');
  ok((await fetch(U + '/api/sync/' + id, { headers: { origin: 'https://evil.example' } })).status === 403, 'other sites are refused'); ok((await fetch(U + '/api/sync/' + id, { method: 'PUT', body: 'x'.repeat(500000) })).status === 413, 'oversized copies are refused');
  await a.click('.sy-del'); await a.click('.sy-del'); await a.waitForSelector('.sy-on'); ok((await fetch(U + '/api/sync/' + id)).status === 404, 'online copy can be deleted');
  let n = 0; for (let i = 0; i < 45; i++) if ((await fetch(U + '/api/sync/' + id)).status === 429) n++; ok(n > 0, 'too many requests are slowed down (' + n + ' refused)');
  ok(!errs.length, 'no page errors ' + errs.join('; ')); await b.close(); process.exit(bad ? 1 : 0);
})();
