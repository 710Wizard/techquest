const { chromium } = require('playwright');
/* Design themes (Beta 1.2): every build opens in the Modern design; Settings can switch to Classic; Settings switches between them.
   Usage: node tests/theme.js (after python3 build.py) */
(async () => {
  const b = await chromium.launch(); const r = []; const ok = (c, m) => { r.push(!!c); console.log((c ? '✓ ' : '✗ ') + m); };
  const open = async f => { const c = await b.newContext({ viewport: { width: 390, height: 800 } }); await c.addInitScript(() => { window.__TQ_NOSPLASH = 1; }); const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto('file://' + __dirname + '/../dist/' + f); await p.waitForTimeout(400); await p.evaluate(() => document.querySelectorAll('.onb').forEach(e => e.remove())); return { p, errs }; };
  let { p, errs } = await open('index.html');
  ok(await p.evaluate(() => document.body.classList.contains('modern')), 'live build opens in the Modern design');
  await p.evaluate(() => { location.hash = '#prefs'; }); await p.waitForTimeout(300);
  await p.evaluate(() => { const d = document.querySelector('details.settings'); if (d) d.open = true; });
  ok(await p.$('.st-modern'), 'Settings has a Modern 3D design switch');
  await p.click('.st-modern'); await p.waitForTimeout(150);
  ok(await p.evaluate(() => !document.body.classList.contains('modern') && window.__TQ.S.theme === 'classic'), 'switching to Classic works and is saved');
  await p.reload(); await p.waitForTimeout(300); ok(await p.evaluate(() => !document.body.classList.contains('modern')), 'Classic stays after reload');
  ok(!errs.length, 'no page errors (live) ' + errs.join(' | '));
  ({ p, errs } = await open('index-modern.html'));
  ok(await p.evaluate(() => document.body.classList.contains('modern') && document.body.classList.contains('dark') === matchMedia('(prefers-color-scheme: dark)').matches), 'preview build opens in Modern, dark following the device');
  for (const h of ['home', 's-network', 'm-net1', 'lab', 'lab-win', 'arcade', 'coverage', 'paths', 'trophies']) { await p.evaluate(h => { location.hash = '#' + h; }, h); await p.waitForTimeout(200); }
  ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'Modern: no page scrolls sideways on a phone');
  ok(await p.evaluate(() => { const c = getComputedStyle(document.body).color; const bg = getComputedStyle(document.body).backgroundColor; return c !== bg; }), 'Modern: text and background differ');
  await p.evaluate(() => { window.__TQ.S.hc = true; window.__TQ.api.applyPrefs(); }); ok(!(await p.evaluate(() => document.body.classList.contains('modern'))), 'high-contrast mode turns the Modern layer off');
  ok(!errs.length, 'no page errors (preview) ' + errs.join(' | '));
  // natural voices are picked before robotic ones (v9.4.3)
  { const c = await b.newContext(); await c.addInitScript(() => { window.__TQ_NOSPLASH = 1; const V = [['Albert', 'en-US', 1], ['Eddy (English (US))', 'en-US', 1], ['Samantha', 'en-US', 1], ['Ava (Premium)', 'en-US', 1], ['Grandpa (Português (Brasil))', 'pt-BR', 1], ['Luciana', 'pt-BR', 1]].map(([name, lang, l]) => ({ name, lang, localService: !!l, voiceURI: name })); speechSynthesis.getVoices = () => V; });
    const q = await c.newPage(); await q.goto('file://' + __dirname + '/../dist/index.html'); await q.waitForTimeout(300);
    ok(await q.evaluate(() => FX.voicesFor('en')[0].name === 'Ava (Premium)' && FX.voicesFor('en').slice(-2).every(v => v.robot)), 'voices: Premium first, robotic voices last');
    ok(await q.evaluate(() => FX.voicesFor('pt')[0].name === 'Luciana'), 'voices: natural Portuguese voice before Grandpa');
    ok(await q.evaluate(() => { FX.setVoice('en', 'Samantha'); return FX.voicesFor('en')[0].name === 'Samantha'; }), 'voices: the voice picked in Settings is used first'); }
  console.log(`${r.filter(Boolean).length}/${r.length} passed`); await b.close(); process.exit(r.every(Boolean) ? 0 : 1);
})();
