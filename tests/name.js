const { chromium } = require('playwright');
/* Regression test: the typed name must never be erased when picking an avatar or language,
   and must survive a reload even if Save wasn't pressed.
   Quick start (24 Dec 2026): the start screen goes straight in, so the name is typed in Settings
   and avatars are picked on the Trophies page. Usage: node tests/name.js (after python3 build.py) */
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 800 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + __dirname + '/../dist/' + (process.env.TQ_FILE || 'index.html')); await p.waitForTimeout(600);
  const r = []; const ok = (c, m) => { r.push(c); console.log((c ? '✓ ' : '✗ ') + m); };
  const go = async h => { await p.evaluate(x => { location.hash = x; }, h); await p.waitForTimeout(500); };
  const name = () => p.evaluate(() => window.__TQ ? window.__TQ.S.name : JSON.parse(localStorage.getItem('techquest-v1') || '{}').name);
  await p.click('.sp-cover'); await p.waitForTimeout(700);
  ok(!(await p.$('.splash')), 'start screen opens the app in one tap');
  await go('prefs'); await p.fill('.namebox input', 'Maria'); await p.waitForTimeout(200);
  ok(await name() === 'Maria', 'name saved while typing');
  await go('trophies');
  await p.$eval('.av-panel [data-avtab="fun"]', e => e.click()); await p.waitForTimeout(200);
  const avs = await p.$$('.av-panel [data-face]'); ok(avs.length > 5, 'avatars to pick on Trophies');
  await p.$$eval('.av-panel [data-face]', a => a[3].click()); await p.waitForTimeout(200);
  ok(await name() === 'Maria', 'name kept after picking an avatar');
  await p.$eval('.av-panel [data-avopen]', e => e.click()); await p.waitForTimeout(200);
  await p.$$eval('.av-panel [data-av]', a => a[5].click()); await p.waitForTimeout(200);
  ok(await name() === 'Maria', 'name kept after picking a color');
  await p.$eval('[data-l="pt"]', e => e.click()); await p.waitForTimeout(300);
  ok(await name() === 'Maria', 'name kept after changing language');
  await go('prefs');
  ok(await p.inputValue('.namebox input') === 'Maria', 'name shown in settings');
  await p.fill('.namebox input', 'Maria Silva'); await p.reload(); await p.waitForTimeout(800);
  const sc = await p.$('.sp-cover'); if (sc) { await sc.click(); await p.waitForTimeout(700); }
  await go('prefs');
  ok(await p.evaluate(() => (document.querySelector('.namebox input') || {}).value) === 'Maria Silva', 'edited name survives reload without pressing Save');
  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  console.log(`${r.filter(Boolean).length}/${r.length} passed`); await b.close(); process.exit(r.every(Boolean) ? 0 : 1);
})();
