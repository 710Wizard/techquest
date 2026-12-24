/* TechQuest feature tests: save codes, worksheets/answer keys, Quiz Battle, modes, accessibility,
   tap-target audit on a phone screen (automated "pilot"), every page in 3 languages without errors.
   Usage: node tests/features.js   (run python build.py first) */
const { chromium, devices } = require('playwright');
const path = require('path'); const url = require('url');
const APP = url.pathToFileURL(path.resolve(__dirname, '../dist/' + (process.env.TQ_FILE || 'index.html'))).href;
const results = []; const ok = (name, pass, info) => { results.push([pass ? 'PASS' : 'FAIL', name, info || '']); };

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
  await p.addInitScript(()=>{window.__TQ_NOSPLASH=1});
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(APP); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(200);
  const hash = async h => { await p.evaluate(h => { location.hash = h; }, h); await p.waitForTimeout(120); };
  // the save-code box lives in the Settings section, which is collapsed by default since Beta 1.2
  const openSettings = async () => { await p.evaluate(() => { location.hash = 'prefs'; }); await p.waitForTimeout(150); };

  // 1. Save code round trip
  await p.evaluate(() => { const S = window.__TQ.S; S.name = 'Ana'; S.xp = 345; S.done.hw1 = { best: 3, passed: true }; S.done.net2 = { best: 2, passed: true }; });
  const code = await p.evaluate(() => window.__TQ.FX.makeCode(window.__TQ.S));
  await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(200);
  await openSettings(); await p.fill('.ldin', code); await p.click('.ldb'); await p.waitForTimeout(150);
  const st = await p.evaluate(() => ({ n: window.__TQ.S.name, x: window.__TQ.S.xp, d: Object.keys(window.__TQ.S.done) }));
  ok('Save code restores progress', st.n === 'Ana' && st.x === 345 && st.d.includes('hw1') && st.d.includes('net2'), JSON.stringify(st));
  await openSettings(); await p.fill('.ldin', code.slice(0, -2) + 'ZZ'); await p.click('.ldb');
  ok('Corrupted save code is rejected', !!(await p.$('.ldm .fb.bad')));

  // 2. Worksheets vs answer keys (answers spread over A/B/C and the key letter matches the worksheet)
  await hash('teachers');
  const sections = await p.$$eval('.tpane', () => 0) || 0;
  let letters = { A: 0, B: 0, C: 0, D: 0 }, mismatches = 0, total = 0;
  const secIds = await p.evaluate(() => window.COURSE.sections.map(s => s.id));
  for (const sid of secIds) {
    await p.click('[data-tab="ws"]'); await p.selectOption('.tsec', sid);
    const ws = await p.$$eval('.wsq', qs => qs.map(q => [...q.querySelectorAll('li')].map(li => li.textContent.replace(/^☐\s*[A-D]\)\s*/, '').trim())));
    await p.click('[data-tab="keys"]'); await p.selectOption('.tsec', sid);
    const keys = await p.$$eval('.wsq', qs => qs.map(q => { const m = /:\s*([A-D])\)\s*(.*)$/.exec(q.querySelectorAll('p')[1].textContent.split('\n')[0].replace(/Why.*|Por qu.*/, '')); return m ? [m[1], m[2].trim()] : null; }));
    ws.forEach((opts, i) => { total++; const k = keys[i]; if (!k) { mismatches++; return; } letters[k[0]]++; if (!opts[k[0].charCodeAt(0) - 65] || !k[1].startsWith(opts[k[0].charCodeAt(0) - 65].slice(0, 12))) mismatches++; });
  }
  ok('Worksheet answers match the answer key', mismatches === 0, `${total} questions, ${mismatches} mismatches`);
  ok('Worksheet correct answers are spread out (not always A)', letters.A < total * 0.6 && letters.B > 0 && letters.C > 0, JSON.stringify(letters));

  // 3. Teacher hub tabs render in each language
  for (const l of ['en', 'pt', 'es']) {
    await p.evaluate(l => { document.body.classList.remove('tb-hid'); const m = document.querySelector('.qs-menu'); if (m && m.hidden) document.querySelector('.qs-btn').click(); document.querySelector(`.qs-menu .langs [data-l="${l}"]`).click(); const b = document.querySelector('.qs-btn'); if (b.getAttribute('aria-expanded') === 'true') b.click(); }, `${l}`); await p.waitForTimeout(80);
    for (const tab of ['over', 'plans', 'ws', 'keys', 'cert', 'pilot', 'review']) { await p.click(`[data-tab="${tab}"]`); }
  }
  ok('Teacher hub: all 7 tabs in 3 languages', errs.length === 0, errs.join('; '));
  await p.evaluate(l => { document.body.classList.remove('tb-hid'); const m = document.querySelector('.qs-menu'); if (m && m.hidden) document.querySelector('.qs-btn').click(); document.querySelector(`.qs-menu .langs [data-l="${l}"]`).click(); const b = document.querySelector('.qs-btn'); if (b.getAttribute('aria-expanded') === 'true') b.click(); }, 'en'); await p.waitForTimeout(80);

  // 4. Quiz Battle plays to the end with a winner or tie
  await hash('battle'); await p.click('.nq [data-n="3"]'); await p.click('.sb');
  for (let i = 0; i < 6; i++) { await p.click('.rdy'); await p.click(i % 2 === 0 ? '.opts button[data-k="0"]' : '.opts button[data-k="1"]'); await p.click('.fbx .nx'); }
  const res = await p.textContent('.result h2');
  ok('Quiz Battle finishes and names a winner', /wins|tie/i.test(res), res.trim());

  // 5. Explorer vs Pro mode
  await hash('home'); await openSettings(); await p.click('.st-mode [data-v="explorer"]');
  await hash('m-cd4'); await p.click('[data-step="practice"]');
  ok('Explorer mode shows terminal hints automatically', !!(await p.$('.usehint')));
  await hash('home'); await openSettings(); await p.click('.st-mode [data-v="pro"]');
  await hash('m-cd4'); await p.click('[data-step="practice"]');
  ok('Pro mode hides hints until asked', !(await p.$('.usehint')) && !!(await p.$('.hintbtn')));
  await hash('m-hw2'); await p.click('[data-step="learn"]'); await p.click('.nx');
  ok('Pro mode opens "Go deeper" boxes', !!(await p.$('details.more[open]')));
  await hash('home'); await openSettings(); await p.click('.st-mode [data-v="explorer"]');

  // 6. Accessibility settings
  await openSettings(); await p.click('.st-big [data-v="1"]'); await p.click('.st-hc');
  const cls = await p.evaluate(() => document.body.className);
  ok('Large text and high contrast apply', /big/.test(cls) && /hc/.test(cls), cls);
  await p.click('.st-big [data-v="0"]'); await p.click('.st-hc');
  await hash('m-hw2'); await p.click('[data-step="practice"]');
  const focusable = await p.$$eval('.zone', z => z.filter(e => e.getAttribute('tabindex') === '0').length);
  ok('Clickable diagram parts are keyboard-focusable', focusable >= 5, focusable + ' zones');
  await p.focus('.zone[data-k="cpu"]'); await p.keyboard.press('Enter');
  ok('Keyboard Enter activates a diagram part', /CPU/.test(await p.textContent('.infobox')));
  await hash('m-hw1'); await p.click('[data-step="learn"]');
  ok('Read-aloud button is shown on lessons', !!(await p.$('.spk')) || !(await p.evaluate(() => 'speechSynthesis' in window)));

  // 7. Every page and lesson card renders in all 3 languages without errors
  const ids = await p.evaluate(() => window.__TQ.MODS.map(x => x.m.id));
  for (const l of ['en', 'pt', 'es']) {
    await hash('home'); await p.evaluate(l => { document.body.classList.remove('tb-hid'); const m = document.querySelector('.qs-menu'); if (m && m.hidden) document.querySelector('.qs-btn').click(); document.querySelector(`.qs-menu .langs [data-l="${l}"]`).click(); const b = document.querySelector('.qs-btn'); if (b.getAttribute('aria-expanded') === 'true') b.click(); }, `${l}`); await p.waitForTimeout(80);
    for (const h of ['home', 'glossary', 'final', 'certificate', 'battle', 'teachers']) await hash(h);
    for (const id of ids) { await hash('m-' + id); await p.click('[data-step="learn"]'); const n = await p.$$eval('.dots i', d => d.length); for (let i = 1; i < n; i++) await p.click('.nx'); }
    const secs = await p.evaluate(() => window.COURSE.sections.map(s => s.id)); for (const s of secs) await hash('s-' + s);
  }
  ok('All pages, sections and lesson cards render in EN/PT/ES with no errors', errs.length === 0, errs.slice(0, 3).join('; '));

  // 8. Automated "pilot": phone layout audit (tap targets, sideways scrolling, readable text)
  const phone = await b.newPage({ ...devices['iPhone 13'] });
  await phone.addInitScript(()=>{window.__TQ_NOSPLASH=1});
  const perrs = []; phone.on('pageerror', e => perrs.push(e.message));
  await phone.goto(APP); await phone.waitForTimeout(200);
  const pages = ['home', 'certs', 'history', 'm-st4', 'm-sec1', 'm-hw5', 'm-net4', 'm-net5', 'm-cl5', 'm-cl6', 'm-cd7', 'm-sec5', 'm-hd2', 'battle', 'teachers'];
  const small = []; const overflow = [];
  for (const h of pages) {
    await phone.evaluate(h => { location.hash = h; }, h); await phone.waitForTimeout(150);
    if (h.startsWith('m-')) await phone.click('[data-step="practice"]');
    await phone.waitForTimeout(150);
    const r = await phone.evaluate(() => {
      const tiny = [...document.querySelectorAll('button, a, input, select, .tgt')].filter(e => { const b = e.getBoundingClientRect(); return b.width > 0 && b.height > 0 && (b.height < 28 || b.width < 28) && !e.closest('.term') && !e.classList.contains('mini-btn') && !e.classList.contains('hintbtn'); }).map(e => (e.className || e.tagName) + ':' + (e.textContent || '').trim().slice(0, 12));
      const wide = document.documentElement.scrollWidth > window.innerWidth + 2;
      const fs = parseFloat(getComputedStyle(document.body).fontSize);
      return { tiny, wide, fs };
    });
    if (r.tiny.length) small.push(h + ' → ' + r.tiny.slice(0, 3).join(', '));
    if (r.wide) overflow.push(h);
    if (h === 'home') ok('Phone: body text is at least 16px', r.fs >= 16, r.fs + 'px');
  }
  ok('Phone: no page scrolls sideways', overflow.length === 0, overflow.join(', '));
  ok('Phone: tap targets are at least 28px', small.length === 0, small.join(' | '));
  ok('Phone: no errors', perrs.length === 0, perrs.join('; '));

  await b.close();
  console.log('\nTechQuest feature tests');
  results.forEach(r => console.log(`${r[0]}  ${r[1]}${r[2] ? '  (' + r[2] + ')' : ''}`));
  const fails = results.filter(r => r[0] === 'FAIL').length;
  console.log(`\n${results.length - fails}/${results.length} passed`);
  if (fails) process.exitCode = 1;
})();
