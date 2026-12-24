const { chromium, devices } = require('playwright');
/* TechQuest game layer + touch test: start screen, sound unlock, sounds really play,
   bottom nav, arcade games played with real touch taps and a touch drag, level-up, badges, trophies.
   Usage: node tests/game.js   (run python3 build.py first) */
(async () => {
  const url = require('url').pathToFileURL(require('path').resolve(__dirname, '../dist/' + (process.env.TQ_FILE || 'index.html'))).href;
  const b = await chromium.launch();
  const ctx = await b.newContext({ ...devices['iPhone 13'] });
  // count every sound the app actually makes
  await ctx.addInitScript(() => {
    window.__snd = 0; const AC = window.AudioContext || window.webkitAudioContext;
    if (AC) { const o = AC.prototype.createOscillator; AC.prototype.createOscillator = function () { window.__snd++; return o.apply(this, arguments); }; }
  });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push('PAGEERR ' + e.message));
  const R = []; const ok = (c, m) => { R.push((c ? 'PASS ' : 'FAIL ') + m); };
  await p.goto(url); await p.evaluate(() => { localStorage.clear(); sessionStorage.clear(); }); await p.reload(); await p.waitForTimeout(300);

  // 1. start screen
  ok(!!(await p.$('.splash')), 'start screen shows on first visit');
  ok(await p.isVisible('.sp-cover'), 'cover screen first'); await p.tap('.sp-cover'); await p.waitForTimeout(200);
  // quick start: the first tap opens the app; the short tutorial follows on the first visit; name and avatar are set later
  await p.waitForSelector('.tour', { timeout: 4000 }); await p.waitForTimeout(500); ok(!(await p.$('.splash')), 'first tap opens the app'); ok(true, 'tutorial follows on the first visit');
  await p.tap('.tour-x'); ok(!(await p.$('.tour')), 'tutorial can be skipped');
  await p.evaluate(() => { location.hash = 'start'; }); await p.tap('[data-avopen]'); await p.tap('[data-av="a2"]'); await p.fill('#sp-name', 'Ana'); await p.tap('.sp-next'); ok((await p.$$('.sp-tile')).length === 3, 'chooser: App, Book, Lab'); await p.tap('.sp-go', { force: true }); await p.waitForTimeout(700);
  const st = await p.evaluate(() => ({ a: window.__TQ.S.avatar, n: window.__TQ.S.name, au: window.__TQ.FX.audioState() }));
  ok(st.a === 'a2' && st.n === 'Ana', 'avatar + name saved (' + st.a + ' ' + st.n + ')');
  ok(st.au === 'running', 'audio unlocked by first tap (' + st.au + ')');
  ok(!(await p.evaluate(() => window.__TQ.FX.isMusic())), 'app music stays off until it is turned on');
  const s0 = await p.evaluate(() => window.__snd);
  ok(s0 > 0, 'boot jingle played sounds (' + s0 + ' notes)');

  // 2. bottom nav (phone) + player chip
  ok(await p.isVisible('#bnav'), 'bottom nav visible on phone');
  ok(await p.isVisible('.pchip'), 'player chip in top bar');
  await p.evaluate(() => { location.hash = 'arcade'; }); await p.waitForTimeout(200);
  ok(/arcade/.test(await p.evaluate(() => location.hash)), 'Arcade opens');
  const cards = await p.$$('.arc'); ok(cards.length >= 19, 'arcade lists games (' + cards.length + ')');

  // 3. robot game, all by touch taps
  await p.evaluate(() => { window.__TQFAST = 1; });
  await p.evaluate(() => location.hash = 'play-robot'); await p.waitForTimeout(200);
  const rob = await p.evaluate(() => JSON.parse(JSON.stringify(window.GAME.cfgFor(window.__TQ, 'robot'))));
  const before = await p.evaluate(() => window.__snd);
  for (const L of rob.levels) {
    for (const k of L.sol.prog) await p.tap(`.game-stage .rb-b[data-k="${k}"]`);
    if (L.reps && L.reps.length > 1) await p.selectOption('.game-stage .rb-rs', String(L.sol.rep));
    await p.tap('.game-stage .rb-run'); await p.waitForFunction(() => { const b = document.querySelector('.game-stage .rb-run'); return !b || !b.disabled; }, null, { timeout: 10000 }); await p.waitForTimeout(30);
    const nx = await p.$('.game-stage .rb-next'); if (nx) await nx.tap();
  }
  ok(!!(await p.$('.game-stage .donemsg .fb')), 'Robot Coder won with touch taps');
  ok((await p.evaluate(() => window.__snd)) > before, 'taps/win made sounds');

  // 4. flags game by touch
  await p.evaluate(() => location.hash = 'play-phish'); await p.waitForTimeout(200);
  const ph = await p.evaluate(() => JSON.parse(JSON.stringify(window.GAME.cfgFor(window.__TQ, 'phish'))));
  for (let i = 0; i < ph.parts.length; i++) if (ph.parts[i].flag) await p.tap(`.game-stage .fl-p[data-f="${i}"]`);
  ok(!!(await p.$('.game-stage .donemsg .fb')), 'Phish Hunter won with touch taps');

  // 5. logic game by touch (AND/OR/NOT/pick)
  await p.evaluate(() => location.hash = 'play-logic'); await p.waitForTimeout(200);
  const lg = await p.evaluate(() => JSON.parse(JSON.stringify(window.GAME.cfgFor(window.__TQ, 'logic'))));
  const r = '.game-stage';
  for (const C of lg.ch) {
    if (C.need === 'on') { if (C.gate === 'NOT') { await p.tap(`${r} [data-sw="A"]`); await p.tap(`${r} [data-sw="A"]`); } else { await p.tap(`${r} [data-sw="A"]`); await p.tap(`${r} [data-sw="B"]`); } }
    else if (C.need === 'all') { for (const s of ['A', 'B', 'A', 'B']) await p.tap(`${r} [data-sw="${s}"]`); }
    else if (C.pick) { const want = ['AND', 'OR', 'XOR'].find(g => [[0, 0], [0, 1], [1, 0], [1, 1]].every((x, i) => (g === 'AND' ? x[0] & x[1] : g === 'OR' ? x[0] | x[1] : x[0] ^ x[1]) === C.target[i])); for (let g = 0; g < 4; g++) { if ((await p.textContent(`${r} .lg-gate text`)).trim() === want) break; await p.tap(`${r} .lg-gate`); } await p.tap(`${r} .lg-test`); }
  }
  ok(!!(await p.$('.game-stage .donemsg .fb')), 'Logic Lab won with touch taps');

  // 6. motherboard map: real finger DRAG for the first label, taps for the rest
  await p.evaluate(() => location.hash = 'play-board'); await p.waitForTimeout(250);
  const bd = await p.evaluate(() => JSON.parse(JSON.stringify(window.GAME.cfgFor(window.__TQ, 'board'))));
  const cdp = await ctx.newCDPSession(p);
  const touch = (type, x, y) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x, y }] });
  await p.evaluate(() => { document.querySelector('.game-stage .lb-board').scrollIntoView({ block: 'center' }); }); await p.waitForTimeout(500);
  const center = async sel => { const bb = await (await p.$(sel)).boundingBox(); return [bb.x + bb.width / 2, bb.y + bb.height / 2]; };
  // the chip tray sticks to the bottom and can cover part of the board, so drag onto a spot that is in view (as a person would)
  const li0 = await p.evaluate(L => L.findIndex((l, i) => { const e = document.querySelector(`.game-stage .lb-spot[data-s="${[].concat(l.to)[0]}"]`), r = e && e.getBoundingClientRect(); return e && [].concat(l.to).length === 1 && document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2)?.closest('.lb-spot') === e && (k => { const c = document.querySelector(`.game-stage .lb-chip[data-l="${k}"]`), q = c.getBoundingClientRect(); return document.elementFromPoint(q.x + q.width / 2, q.y + q.height / 2)?.closest('.lb-chip') === c; })(i); }), bd.labels);
  const lab0 = bd.labels[li0]; const sid0 = [].concat(lab0.to)[0];
  const [sx2, sy2] = await center(`.game-stage .lb-spot[data-s="${sid0}"]`);
  const [cx2, cy2] = await center(`.game-stage .lb-chip[data-l="${li0}"]`);
  await touch('touchStart', cx2, cy2);
  for (let i = 1; i <= 12; i++) await touch('touchMove', cx2 + (sx2 - cx2) * i / 12, cy2 + (sy2 - cy2) * i / 12);
  await touch('touchEnd'); await p.waitForTimeout(400);
  ok(!!(await p.$(`.game-stage .lb-spot[data-s="${sid0}"].ok`)), 'finger drag drops a label on the board');
  for (let k = 0; k < bd.labels.length; k++) { if (k === li0) continue;
    for (const sid of [].concat(bd.labels[k].to)) { const chip = await p.$(`.game-stage .lb-chip[data-l="${k}"]`); if (!chip) break; const spot = await p.$(`.game-stage .lb-spot[data-s="${sid}"]:not(.ok)`); if (!spot) continue; await chip.tap(); await spot.tap(); }
  }
  ok(!!(await p.$('.game-stage .donemsg .fb')), 'Motherboard Map completed by touch (chips left: ' + (await p.$$('.game-stage .lb-chip')).length + ', hash ' + (await p.evaluate(()=>location.hash)) + ')');
  if (!(await p.$('.game-stage .donemsg .fb'))) await p.screenshot({ path: require('path').join(__dirname, 'fail_board_touch.png'), fullPage: true });

  // 7. pixels by touch
  await p.evaluate(() => location.hash = 'play-pixels'); await p.waitForTimeout(200);
  const px = await p.evaluate(() => JSON.parse(JSON.stringify(window.GAME.cfgFor(window.__TQ, 'pixels'))));
  ok(!!(await p.$('.game-stage .px')), 'Pixel Decoder grid renders');
  const h0 = await p.innerHTML('.game-stage .body'); await p.tap('.game-stage .px[data-p="0"]'); await p.waitForTimeout(80);
  ok((await p.innerHTML('.game-stage .body')) !== h0, 'pixel responds to tap');

  // 8. XP, level-up, badges, trophies
  const lv = await p.evaluate(() => ({ xp: window.__TQ.S.xp, ar: Object.keys(window.__TQ.S.arcade || {}).length, bd: Object.keys(window.__TQ.S.badges || {}).length }));
  ok(lv.ar >= 4 && lv.xp >= 40, 'arcade wins give XP (' + lv.ar + ' wins, ' + lv.xp + ' XP)');
  ok(lv.bd >= 1, 'badges earned (' + lv.bd + ')');
  await p.evaluate(() => window.GAME.levelUp(window.__TQ.api, 3)); await p.waitForTimeout(200);
  ok(!!(await p.$('.lvup')), 'level-up celebration shows');
  const lb = await p.$('.lvup button'); if (lb) await lb.tap({ force: true }); await p.waitForTimeout(400);
  await p.tap('.pchip'); await p.waitForTimeout(250);
  ok(!!(await p.$('.bdg.on')), 'trophies page shows earned badge');
  await p.tap('[data-avopen]'); await p.tap('[data-av="a12"]'); await p.waitForTimeout(150);
  ok((await p.evaluate(() => window.__TQ.S.avatar)) === 'a12', 'avatar changed from trophies by tap');

  // 9. returning visit: new session shows "Continue" screen
  const p2 = await ctx.newPage(); await p2.goto(url); await p2.waitForTimeout(600);
  ok(/Ana/.test(await p2.textContent('.splash')), 'returning player is welcomed by name');
  await p2.close();

  // 10. no horizontal scroll on phone for main screens
  for (const h of ['home', 'arcade', 'trophies', 'play-robot', 'play-board', 'm-hw2']) {
    await p.evaluate(h => location.hash = h, h); await p.waitForTimeout(200);
    const w = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    ok(w <= 1, 'no sideways scroll on #' + h + (w > 1 ? ' (' + w + 'px)' : ''));
  }
  await p.screenshot({ path: require('path').join(__dirname, 'game_phone.png') });

  ok(errs.length === 0, 'no page errors ' + (errs.length ? JSON.stringify(errs) : ''));
  console.log(R.join('\n'));
  const fails = R.filter(x => x.startsWith('FAIL')).length;
  console.log(fails ? `GAME TEST: ${fails} failed` : `GAME TEST: all ${R.length} passed`);
  if (fails) process.exitCode = 1;
  await b.close();
})();
