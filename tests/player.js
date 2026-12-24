/* TechQuest TV + read-aloud tests.
   Uses a fake speech engine so results don't depend on the voices installed on the machine.
   Usage: node tests/player.js   (run python build.py first) */
const { chromium } = require('playwright');
const path = require('path'); const url = require('url');
const APP = url.pathToFileURL(path.resolve(__dirname, '../dist/' + (process.env.TQ_FILE || 'index.html'))).href;
const results = []; const ok = (name, pass, info) => { results.push([pass ? 'PASS' : 'FAIL', name, info || '']); };

// mode 'works': every sentence starts and ends quickly. mode 'blocked': speech never starts (like a blocked browser).
const fakeSpeech = mode => {
  window.__spoken = [];
  class U { constructor(t) { this.text = t; } }
  const synth = {
    speaking: false, pending: false, _q: [],
    getVoices: () => [{ name: 'Google US English', lang: 'en-US' }, { name: 'Google português do Brasil', lang: 'pt-BR' }, { name: 'Google español', lang: 'es-ES' }],
    speak(u) { window.__spoken.push(u.text); if (mode === 'blocked') return; this.speaking = true; const me = this; setTimeout(() => { u.onstart && u.onstart(); setTimeout(() => { me.speaking = false; u.onend && u.onend(); }, 40); }, 10); },
    cancel() { this.speaking = false; }, resume() {}, pause() {}, addEventListener() {},
  };
  Object.defineProperty(window, 'speechSynthesis', { value: synth, configurable: true });
  window.SpeechSynthesisUtterance = U;
};

(async () => {
  const b = await chromium.launch();
  const open = async mode => {
    const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
    p.errs = []; p.on('pageerror', e => p.errs.push(e.message));
    await p.addInitScript(()=>{window.__TQ_NOSPLASH=1});
    await p.addInitScript(fakeSpeech, mode);
    await p.goto(APP); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(200);
    p.hash = async h => { await p.evaluate(h => { location.hash = h; }, h); await p.waitForTimeout(150); };
    return p;
  };

  // ---------- 1. Speech works
  const p = await open('works');
  await p.hash('m-hw1');
  ok('Module opens on the 🎬 Watch step with the TV player', !!(await p.$('.tv')) && /on/.test(await p.getAttribute('[data-step="watch"]', 'class')));
  ok('Poster shows scene 1 before playing', /1 \/ 3/.test(await p.textContent('.tv-sc')) && (await p.$$eval('.tv-svg .it', x => x.length)) > 5);
  await p.click('.tv-big'); await p.waitForTimeout(300);
  ok('Play starts the video', await p.evaluate(() => document.querySelector('.tv').classList.contains('started') && !document.querySelector('.tv').classList.contains('paused')));
  ok('Narration speaks the scene caption', await p.evaluate(() => window.__spoken.length > 0 && /INPUT/.test(window.__spoken.join(' '))));
  ok('Captions are shown', /INPUT/.test(await p.textContent('.tv-cap')));
  await p.click('.tv-pp'); await p.waitForTimeout(100);
  ok('Pause button pauses', await p.evaluate(() => document.querySelector('.tv').classList.contains('paused')));
  await p.click('.tv-pp');
  await p.click('.tv-cc');
  ok('CC button hides captions', (await p.textContent('.tv-cap')).trim() === '');
  await p.click('.tv-cc');
  await p.click('.tv-sp');
  ok('Speed button switches to 1.5×', (await p.textContent('.tv-sp')).trim() === '1.5×');
  await p.click('.tv-nx'); await p.waitForTimeout(150);
  ok('Next button goes to scene 2', /2 \/ 3/.test(await p.textContent('.tv-sc')));
  await p.click('.tv-pv'); await p.waitForTimeout(150);
  ok('Previous button goes back to scene 1', /1 \/ 3/.test(await p.textContent('.tv-sc')));
  // let it run on its own: scene 1 must advance by itself
  const t0 = Date.now();
  await p.waitForFunction(() => /2 \/ 3/.test(document.querySelector('.tv-sc').textContent), null, { timeout: 15000 }).catch(() => {});
  ok('Video moves to the next scene by itself', /2 \/ 3/.test(await p.textContent('.tv-sc')), ((Date.now() - t0) / 1000).toFixed(1) + 's');
  await p.click('.tv-ch[data-i="2"]'); await p.waitForTimeout(150);
  ok('Chapter bar jumps to scene 3', /3 \/ 3/.test(await p.textContent('.tv-sc')));
  const xp0 = await p.evaluate(() => window.__TQ.S.xp);
  await p.click('.tv-nx'); await p.waitForTimeout(250);
  const st = await p.evaluate(() => ({ w: window.__TQ.S.watched && window.__TQ.S.watched.hw1, xp: window.__TQ.S.xp, ended: document.querySelector('.tv').classList.contains('ended') }));
  ok('Finishing the video marks it watched and gives 5 XP', st.w === 1 && st.xp === xp0 + 5 && st.ended, JSON.stringify(st));
  ok('Watch step shows a ✓ after finishing', /ok/.test(await p.getAttribute('[data-step="watch"]', 'class')));
  await p.click('.tv-big'); await p.waitForTimeout(200);
  ok('Replay restarts from scene 1', /1 \/ 3/.test(await p.textContent('.tv-sc')));
  await p.click('.tl'); await p.waitForTimeout(150);
  ok('"Continue to lesson" opens the Learn step', !!(await p.$('.lesson')));
  // read aloud
  await p.evaluate(() => { window.__spoken = []; });
  await p.click('.spk'); await p.waitForTimeout(150);
  ok('Read aloud shows the read-along panel', /\d+ \/ \d+/.test(await p.textContent('.readalong .ra-n')));
  await p.waitForTimeout(1200);
  const sp = await p.evaluate(() => window.__spoken);
  ok('Read aloud speaks the lesson one sentence at a time', sp.length >= 3 && sp.every(s => s.length <= 200) && /four jobs|instructions/i.test(sp.join(' ')), sp.length + ' sentences');
  ok('Read aloud skips emoji and markup', sp.every(s => !/[<>]/.test(s) && !/[\u{1F300}-\u{1FAFF}]/u.test(s)));
  await p.waitForFunction(() => !document.querySelector('.spk.on'), null, { timeout: 4000 }).catch(() => {});
  ok('Button returns to "Read aloud" when finished', !(await p.$('.spk.on')), await p.evaluate(() => document.querySelector('.spk').textContent + ' | ' + (document.querySelector('.readalong') || {}).textContent));
  // language: Portuguese uses a Portuguese voice
  await p.evaluate(l => { document.body.classList.remove('tb-hid'); const m = document.querySelector('.qs-menu'); if (m && m.hidden) document.querySelector('.qs-btn').click(); document.querySelector(`.qs-menu .langs [data-l="${l}"]`).click(); const b = document.querySelector('.qs-btn'); if (b.getAttribute('aria-expanded') === 'true') b.click(); }, 'pt'); await p.waitForTimeout(80); await p.waitForTimeout(150);
  const vtag = await p.evaluate(() => { const v = window.__TQ.FX.pickVoice('pt'); return v && v.lang; });
  ok('Portuguese picks a pt-BR voice', vtag === 'pt-BR', vtag);
  await p.click('.spk'); await p.waitForTimeout(400);
  ok('Read aloud works in Portuguese', await p.evaluate(() => window.__spoken.some(s => /computador|instruç/i.test(s))));
  ok('No errors (speech working)', p.errs.length === 0, p.errs.join('; '));

  // ---------- 2. Speech blocked: kids still get a working fallback
  const q = await open('blocked');
  await q.hash('m-net2'); await q.click('[data-step="learn"]');
  await q.click('.spk'); await q.waitForTimeout(8500);
  ok('Blocked speech shows a friendly message and a read-along button', !!(await q.$('.readalong .ra-go')));
  await q.click('.ra-go'); await q.waitForTimeout(150);
  ok('Read-along mode shows the text sentence by sentence', /1 \/ \d+/.test(await q.textContent('.readalong .ra-n')));
  await q.hash('home'); await q.hash('m-net2'); await q.click('.tv-big'); await q.waitForTimeout(8500);
  ok('Video tells you when narration is unavailable', !!(await q.$('.tv-msg .fb')));
  ok('Video keeps playing with captions when narration fails', await q.evaluate(() => !document.querySelector('.tv').classList.contains('paused')) && /IP/.test(await q.textContent('.tv-cap')));
  ok('No errors (speech blocked)', q.errs.length === 0, q.errs.join('; '));

  // ---------- 3. Every video, every scene, every language
  const r = await open('works');
  const ids = await r.evaluate(() => window.__TQ.MODS.map(x => x.m.id));
  let scenes = 0; const empty = []; const missing = [];
  for (const l of ['en', 'pt', 'es']) {
    await r.hash('home'); await r.evaluate(l => { document.body.classList.remove('tb-hid'); const m = document.querySelector('.qs-menu'); if (m && m.hidden) document.querySelector('.qs-btn').click(); document.querySelector(`.qs-menu .langs [data-l="${l}"]`).click(); const b = document.querySelector('.qs-btn'); if (b.getAttribute('aria-expanded') === 'true') b.click(); }, `${l}`); await r.waitForTimeout(80);
    for (const id of ids) {
      await r.evaluate(h => { location.hash = h; }, 'm-' + id); await r.waitForTimeout(40);
      if (!(await r.$('.tv'))) { missing.push(id); continue; }
      const n = await r.$$eval('.tv-ch', x => x.length);
      for (let i = 0; i < n; i++) {
        await r.click(`.tv-ch[data-i="${i}"]`);
        const info = await r.evaluate(() => ({ items: document.querySelectorAll('.tv-svg .it').length, cap: document.querySelector('.tv-cap').textContent.trim() }));
        scenes++; if (info.items < 3 || info.cap.length < 20) empty.push(`${l}:${id}#${i}`);
      }
    }
  }
  ok(`All ${ids.length} modules have a video`, missing.length === 0 && ids.length >= 43, missing.join(','));
  ok('Every scene has pictures and a caption in EN/PT/ES', empty.length === 0, `${scenes} scenes; ${empty.slice(0, 5).join(', ')}`);
  ok('Every module has 5 quiz questions', await r.evaluate(() => window.__TQ.MODS.every(x => x.m.quiz.length === 5)));
  ok('No errors (all videos)', r.errs.length === 0, r.errs.slice(0, 3).join('; '));

  await b.close();
  console.log('\nTechQuest TV + read-aloud tests');
  for (const [s, n, i] of results) console.log(`${s === 'PASS' ? '✅' : '❌'} ${n}${i ? '  (' + i + ')' : ''}`);
  const fails = results.filter(x => x[0] === 'FAIL').length;
  console.log(`\n${results.length - fails}/${results.length} passed`);
  process.exitCode = fails ? 1 : 0;
})();
