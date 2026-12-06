const { chromium } = require('playwright');
/* Regression test: the typed name must never be erased when picking an avatar or language,
   and must survive a reload even if Save wasn't pressed. Usage: node tests/name.js (after python3 build.py) */
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + __dirname + '/../dist/' + (process.env.TQ_FILE || 'index.html')); await p.waitForTimeout(600);
  const r = []; const ok = (c, m) => { r.push(c); console.log((c ? '✓ ' : '✗ ') + m); };
  await p.click('.sp-cover'); await p.waitForTimeout(300); await p.fill('.sp-name', 'Maria');
  await (await p.$$('.splash [data-av]'))[3].click(); await p.waitForTimeout(200);
  ok(await p.inputValue('.sp-name') === 'Maria', 'name kept after picking an avatar');
  await (await p.$$('.splash [data-av]'))[5].click(); await p.waitForTimeout(200);
  ok(await p.inputValue('.sp-name') === 'Maria', 'name kept after picking another avatar');
  await p.click('.splash [data-l="pt"]'); await p.waitForTimeout(200);
  ok(await p.inputValue('.sp-name') === 'Maria', 'name kept after changing language');
  await p.click('.sp-go', { force: true }); await p.waitForTimeout(500);
  ok(await p.inputValue('.namebox input') === 'Maria', 'name shown on home screen');
  await p.fill('.namebox input', 'Maria Silva'); await p.reload(); await p.waitForTimeout(600);
  ok(await p.evaluate(() => (document.querySelector('.namebox input') || {}).value) === 'Maria Silva', 'edited name survives reload without pressing Save');
  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  console.log(`${r.filter(Boolean).length}/${r.length} passed`); await b.close(); process.exit(r.every(Boolean) ? 0 : 1);
})();
