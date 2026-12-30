/* Start screen centering, first-visit tutorial and audiobook background music.
   Needs the web kit served over HTTP: npm run serve (port 8080), then node tests/tour-music.js. Screenshots go to /tmp/tmshot. */
const { chromium, devices } = require('playwright'); const D = '/tmp/tmshot/'; require('fs').mkdirSync(D, { recursive: true });
const URL0 = process.env.TQ_URL || 'http://localhost:8080';
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const errs = []; let bad = 0; const ok = (c, m) => { if (!c) bad++; console.log((c ? 'PASS ' : 'FAIL ') + m); };
  const page = async (ctx) => { const p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message)); return p; };
  for (const [lang, w, h] of [['pt', 393, 700], ['en', 320, 480], ['es', 1280, 800]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: w < 800, isMobile: w < 800, serviceWorkers: 'block' }); const p = await page(ctx);
    await p.addInitScript(l => { if (!localStorage.getItem('techquest-v1')) localStorage.setItem('techquest-v1', JSON.stringify({ lang: l, name: 'Tay', xp: 50, done: {} })); }, lang); await p.goto(URL0); await p.waitForSelector('.sp-tap'); await p.waitForTimeout(800);
    const m = await p.evaluate(() => { const r = document.querySelector('.splash .sp-cover').getBoundingClientRect(), l = document.querySelector('.sp-clangs').getBoundingClientRect(); return { dx: r.left + r.right - innerWidth, dy: r.top + r.bottom - innerHeight, gap: r.top - l.bottom, fits: r.height + 128 <= innerHeight }; });
    ok(Math.abs(m.dx) < 3 && (!m.fits || Math.abs(m.dy) < 3) && m.gap >= 0, `${lang} ${w}x${h}: start screen centered, clear of the language buttons ${JSON.stringify(m)}`); await p.screenshot({ path: D + 'cover-' + lang + '.png' });
    await p.click('.sp-cover'); await p.waitForSelector('.tour', { timeout: 4000 }); ok(true, 'tutorial opens on the first visit'); await p.waitForTimeout(700);
    for (let i = 0; i < 6; i++) { const o = await p.evaluate(() => { const c = document.querySelector('.tour-card'); return c.scrollWidth <= c.clientWidth + 1; }); ok(o, 'step ' + (i + 1) + ' fits'); await p.screenshot({ path: D + `tour-${lang}-${i + 1}.png` }); await p.click('.tour-n'); }
    ok(!(await p.$('.tour')), 'last step closes it');
    await p.evaluate(() => sessionStorage.clear()); await p.reload(); await p.waitForTimeout(500); await p.click('.sp-cover'); await p.waitForTimeout(700); await p.evaluate(() => { location.hash = 'library'; }); await p.waitForTimeout(900);
    ok(!(await p.$('.tour')), 'second visit: does not open again'); await p.locator('.lib-tour').scrollIntoViewIfNeeded(); await p.screenshot({ path: D + 'lib-' + lang + '.png' });
    await p.click('.lib-tour'); ok(await p.isVisible('.tour'), 'opens from the Library'); await p.keyboard.press('Escape'); ok(!(await p.$('.tour')), 'Escape closes it'); await ctx.close();
  }
  const ctx = await b.newContext({ ...devices['iPhone 13'], serviceWorkers: 'block' });
  await ctx.addInitScript(() => { window.__TQ_NOSPLASH = 1; if (!localStorage.getItem('techquest-v1')) localStorage.setItem('techquest-v1', JSON.stringify({ lang: 'pt', onb: { done: 1 }, done: {}, music: true })); });
  const p = await page(ctx); const st = () => p.evaluate(() => ({ m: BOOKMUSIC.isPlaying(), n: !FX.audioEl().paused, t: FX.bookAudio.currentTime }));
  await p.goto(URL0 + '/#read-vol1'); await p.waitForSelector('.rd-bgmc'); await p.waitForTimeout(700); await p.screenshot({ path: D + 'bookcover.png' });
  await p.click('.rd-golisten'); await p.waitForFunction(() => FX.bookAudio.currentTime > 1 && !FX.audioEl().paused && /^blob/.test(FX.audioEl().src) && FX.audioEl().currentTime > 0.3, null, { timeout: 20000 }); let s = await st(); ok(s.n && !s.m, 'music is off by default: narration alone');
  await p.click('.rd-bgm'); await p.waitForTimeout(500); s = await st(); ok(s.n && s.m, 'switch on: music under the narration'); await p.waitForTimeout(2500); await p.screenshot({ path: D + 'player.png' });
  await p.click('.rd-pp'); await p.waitForTimeout(400); s = await st(); ok(!s.n && !s.m, 'pause stops both'); await p.click('.rd-pp'); await p.waitForTimeout(500); s = await st(); ok(s.n && s.m, 'play resumes both');
  await p.evaluate(() => { FX.audioEl().pause(); }); await p.waitForTimeout(300); ok(!(await st()).m, 'pausing from the lock screen stops the music'); await p.evaluate(() => FX.audioEl().play()); await p.waitForTimeout(500);
  await p.evaluate(() => { const e = FX.bookAudio; e.currentTime = e.duration - 0.5; }); await p.waitForFunction(() => /ch02/.test(FX.bookAudio.src) && FX.bookAudio.currentTime > 0.5, null, { timeout: 20000 }); s = await st(); ok(s.n && s.m, 'music continues into the next chapter');
  await p.click('.rd-bgm'); await p.waitForTimeout(300); s = await st(); ok(s.n && !s.m, 'switch off: narration continues'); await p.click('.rd-bgm'); await p.click('.rd-px'); await p.waitForTimeout(300); s = await st(); ok(!s.n && !s.m, 'closing the player stops both');
  await p.goto(URL0 + '/#ch-5'); await p.reload(); await p.waitForSelector('.cr-player'); ok(await p.evaluate(() => BOOKMUSIC.isOn()), 'choice is remembered'); await p.click('.cr-listen'); await p.waitForFunction(() => FX.bookAudio.currentTime > 1 && !FX.audioEl().paused && /^blob/.test(FX.audioEl().src) && FX.audioEl().currentTime > 0.3, null, { timeout: 20000 }); ok(await p.waitForFunction(() => BOOKMUSIC.isPlaying(), null, { timeout: 2000 }).then(() => true, () => false), 'course chapter: music plays'); await p.screenshot({ path: D + 'course.png' }); ok(await p.evaluate(() => [...document.querySelectorAll('.cr-bar button')].every(e => { const r = e.getBoundingClientRect(); return r.right <= innerWidth + 1 && r.width > 25; })), 'course toolbar fits the phone'); await p.click('.cr-listen'); await p.waitForTimeout(300); ok(!(await st()).m, 'course chapter: pause stops it');
  const w = await p.evaluate(async () => { const t = performance.now(), u = BOOKMUSIC._wav(), ms = performance.now() - t; const v = new Int16Array((await (await fetch(u)).arrayBuffer()).slice(44)); let q = 0, mx = 0; for (const x of v) { q += x * x; mx = Math.max(mx, Math.abs(x)); } return { ms: Math.round(ms), rms: 20 * Math.log10(Math.sqrt(q / v.length) / 32768), peak: 20 * Math.log10(mx / 32768), edge: [v[0], v[v.length - 1]] }; });
  ok(w.rms < -36 && w.rms > -42 && w.edge.every(x => Math.abs(x) < 5), 'music level and loop ends ' + JSON.stringify(w));
  ok(!errs.length, 'no page errors ' + errs.join('; ')); await b.close(); process.exit(bad ? 1 : 0);
})();
