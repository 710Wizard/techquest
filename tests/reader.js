/* Book reader test (v14): cover, page turns, contents, settings, figures, tables, audiobook, Complete Edition.
   Needs the web kit served over HTTP: npm run serve (port 8080), then node tests/reader.js. Screenshots go to /tmp/rdshot. */
const { chromium, devices } = require('playwright'); require('fs').mkdirSync('/tmp/rdshot', { recursive: true });
(async () => { const b = await chromium.launch(); const errs = [];
  const ctx = await b.newContext({ ...devices['iPhone 13'] });
  await ctx.addInitScript(() => { localStorage.setItem('techquest-v1', JSON.stringify({ lang: 'en', onb: { done: 1 }, done: {} })); window.__TQ_NOSPLASH = 1; });
  const p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/fonts|Failed to load/.test(m.text())) errs.push(m.text()); });
  await p.goto((process.env.TQ_URL || 'http://localhost:8080') + '/#library'); await p.waitForTimeout(1500); await p.screenshot({ path: '/tmp/rdshot/0lib.png' });
  await p.goto((process.env.TQ_URL || 'http://localhost:8080') + '/#read-vol7'); await p.waitForTimeout(2000); await p.screenshot({ path: '/tmp/rdshot/1cover.png' });
  await p.click('.rd-go'); await p.waitForTimeout(2500); await p.screenshot({ path: '/tmp/rdshot/2ch1.png' });
  const info = await p.evaluate(() => ({ where: document.querySelector('.rd-where').textContent, pg: document.querySelector('.rd-pg').textContent }));
  for (let i = 0; i < 3; i++) { await p.click('.rd-next'); await p.waitForTimeout(400); }
  await p.screenshot({ path: '/tmp/rdshot/3p4.png' });
  const info2 = await p.evaluate(() => document.querySelector('.rd-pg').textContent);
  await p.click('.rd-tocb'); await p.waitForTimeout(500); await p.screenshot({ path: '/tmp/rdshot/4toc.png' });
  await p.click('.rd-shx'); await p.click('.rd-setb'); await p.waitForTimeout(300); await p.click('.rd-opt[data-v=night]'); await p.waitForTimeout(500); await p.screenshot({ path: '/tmp/rdshot/5set.png' });
  await p.click('.rd-shx'); await p.waitForTimeout(400); await p.screenshot({ path: '/tmp/rdshot/6night.png' });
  await p.goto((process.env.TQ_URL || 'http://localhost:8080') + '/#read-vol7-20'); await p.waitForTimeout(2500);
  // go to a figure page: find first svgfig and its page
  const fp = await p.evaluate(() => { const f = document.querySelector('.rd-flow .svgfig'); return f ? Math.floor((f.offsetLeft + 2) / document.querySelector('.rd-view').clientWidth) : -1; });
  for (let i = 0; i < fp; i++) { await p.click('.rd-next'); await p.waitForTimeout(150); }
  await p.waitForTimeout(400); await p.screenshot({ path: '/tmp/rdshot/7fig.png' });
  const tbl = await p.evaluate(() => { const f = document.querySelector('.rd-flow table'); return f ? Math.floor((f.offsetLeft + 2) / document.querySelector('.rd-view').clientWidth) : -1; });
  const cur = await p.evaluate(() => document.querySelector('.rd-pg').textContent);
  await p.evaluate(n => { for (let i = 0; i < n; i++) document.querySelector('.rd-next').click(); }, Math.max(0, tbl - fp)); await p.waitForTimeout(600); await p.screenshot({ path: '/tmp/rdshot/8tbl.png' });
  // listen (ch20 has no mp3 yet -> device voice fallback; ch1 has mp3)
  await p.goto((process.env.TQ_URL || 'http://localhost:8080') + '/#read-vol7-1'); await p.waitForTimeout(2500); await p.click('.rd-listen'); await p.waitForTimeout(2500);
  const au = await p.evaluate(() => ({ pl: !document.querySelector('.rd-player').hidden, time: document.querySelector('.rd-time').textContent, hl: !!document.querySelector('.rd-flow .cr-hl') }));
  await p.screenshot({ path: '/tmp/rdshot/9listen.png' });
  // scroll mode on desktop
  const ctx2 = await b.newContext({ viewport: { width: 1280, height: 800 } }); await ctx2.addInitScript(() => { localStorage.setItem('techquest-v1', JSON.stringify({ lang: 'pt', onb: { done: 1 }, done: {} })); window.__TQ_NOSPLASH = 1; });
  const q = await ctx2.newPage(); q.on('pageerror', e => errs.push(e.message));
  await q.goto((process.env.TQ_URL || 'http://localhost:8080') + '/#read-all'); await q.waitForTimeout(3000); await q.screenshot({ path: '/tmp/rdshot/aall.png' });
  await q.click('.rd-tocb'); await q.waitForTimeout(600); await q.screenshot({ path: '/tmp/rdshot/btoc.png' });
  await q.goto((process.env.TQ_URL || 'http://localhost:8080') + '/#read-vol3-5'); await q.waitForTimeout(2500); await q.screenshot({ path: '/tmp/rdshot/cdesk.png' }); await q.click('.rd-next'); await q.waitForTimeout(500); await q.screenshot({ path: '/tmp/rdshot/ddesk.png' });
  console.log(JSON.stringify({ info, info2, fp, tbl, cur, au, errs }, null, 1)); await b.close(); })();
