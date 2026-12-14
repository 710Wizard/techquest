/* Tests for Cert Map, practice test, old-book updater and Time Machine. Usage: node tests/pages.js */
const { chromium } = require('playwright');
const path = require('path'); const url = require('url');
const APP = url.pathToFileURL(path.resolve(__dirname, '../dist/' + (process.env.TQ_FILE || 'index.html'))).href;
const results = []; const ok = (n, pass, info) => results.push([pass, n, info || '']);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
  await p.addInitScript(()=>{window.__TQ_NOSPLASH=1});
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(APP); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(200);
  const hash = async h => { await p.evaluate(h => { location.hash = h; }, h); await p.waitForTimeout(150); };
  for (const l of ['en', 'pt', 'es']) {
    await hash('home'); await p.evaluate(l => { document.body.classList.remove('tb-hid'); const m = document.querySelector('.qs-menu'); if (m && m.hidden) document.querySelector('.qs-btn').click(); document.querySelector(`.qs-menu .langs [data-l="${l}"]`).click(); }, `${l}`); await p.waitForTimeout(80);
    await hash('certs'); const n = await p.$$eval('.cm-d', d => d.length);
    ok(`Cert Map shows all 15 exam domains (${l})`, n === 15, n + '');
    await hash('history'); const ev = await p.$$eval('.tl li', d => d.length);
    ok(`Time Machine shows the timeline (${l})`, ev >= 35, ev + ' events');
  }
  await hash('home'); await p.evaluate(l => { document.body.classList.remove('tb-hid'); const m = document.querySelector('.qs-menu'); if (m && m.hidden) document.querySelector('.qs-btn').click(); document.querySelector(`.qs-menu .langs [data-l="${l}"]`).click(); }, 'en'); await p.waitForTimeout(80);
  await hash('certs');
  const linked = await p.$$eval('.cm-mods .chip', c => c.length); ok('Exam domains link to modules', linked >= 40, linked + ' links');
  const xp0 = await p.evaluate(() => window.__TQ.S.xp);
  for (let i = 0; i < 13; i++) await p.click(`.flip[data-f="${i}"]`);
  ok('Flipping all old-book cards gives XP once', (await p.evaluate(() => window.__TQ.S.xp)) === xp0 + 10 && (await p.textContent('.cm-fn')) === '13');
  await p.click('.cm-start');
  let q = 0; while (await p.$('.cm-pt .opts button') && q < 30) { await p.click('.cm-pt .opts button'); await p.click('.cm-pt .fbx .nx'); q++; }
  ok('Practice test has 20 questions and shows a domain breakdown', q === 20 && !!(await p.$('.cm-dom .cm-h')), q + ' questions');
  await hash('history');
  await p.click('.tl-i'); ok('Tapping a moment opens its details', await p.$eval('.tl-d', d => !d.hidden));
  // solve the time challenge using the real years
  const years = await p.evaluate(() => [...document.querySelectorAll('.tm-o .it span:nth-child(2)')].map(s => s.textContent));
  const ev = await p.evaluate(() => window.TQ_HISTORY.map(e => [e[0], e[3][0]]));
  const yearOf = txt => ev.find(e => txt.includes(e[1]))[0];
  for (let guard = 0; guard < 40; guard++) {
    const cur = (await p.$$eval('.tm-o .it span:nth-child(2)', s => s.map(x => x.textContent))).map(yearOf);
    const pos = cur.findIndex((y, i) => i > 0 && y < cur[i - 1]); if (pos < 0) break;
    await p.click(`.tm-o [data-up="${pos}"]`);
  }
  await p.click('.tm-ck');
  ok('Time Challenge can be solved', /Perfect/.test(await p.textContent('.tm-fb')));
  await p.click('.tm-new'); ok('New round deals new cards', (await p.$$eval('.tm-o .it', d => d.length)) === 5);
  await p.click('.tm-f [data-s="ai"]'); const ai = await p.$$eval('.tl li', d => d.length); ok('Topic filter works', ai >= 4 && ai < 15, ai + '');
  ok('No errors on new pages', errs.length === 0, errs.join('; '));
  await b.close();
  console.log('\nTechQuest pages tests');
  results.forEach(([pass, n, i]) => console.log(`${pass ? '✅' : '❌'} ${n}${i ? '  (' + i + ')' : ''}`));
  const f = results.filter(r => !r[0]).length; console.log(`\n${results.length - f}/${results.length} passed`); process.exitCode = f ? 1 : 0;
})();
