const { chromium } = require('playwright');
/* v9.8 spaced review & mastery tests. A fake clock (Date.now override stored in localStorage 'tq-now')
   proves the day 1 / day 3 / day 10 schedule, the forgiving rules, mastery counts and the certificate gate.
   Usage: node tests/review.js [en|pt|es] (after python3 build.py); TQ_FILE=index-modern.html for the preview build. */
(async () => {
  const lang = process.argv[2] || 'en';
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 800 } });
  await ctx.addInitScript(() => { window.__TQ_NOSPLASH = 1; const real = Date.now.bind(Date); Date.now = () => +(localStorage.getItem('tq-now') || 0) || real(); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  const r = []; const ok = (c, m) => { r.push(!!c); console.log((c ? '✓ ' : '✗ ') + m); };
  const url = 'file://' + __dirname + '/../dist/' + (process.env.TQ_FILE || 'index.html');
  const DAY = 864e5; const T0 = Date.parse('2026-12-01T12:00:00Z');
  const hash = async h => { await p.evaluate(h => { location.hash = '#' + h; }, h); await p.waitForTimeout(200); };
  const setNow = async t => { await p.evaluate(t => localStorage.setItem('tq-now', String(t)), t); };
  const S = () => p.evaluate(() => window.__TQ.S);
  // The review card sits on the classic Home; the new Today screen (24 Dec 2026) shows the same count as a plan step,
  // so the card is drawn into the page here to keep testing its scheduling.
  const rerender = async () => { await hash('glossary'); await hash('home'); await p.evaluate(() => { const A = window.__TQ.api; document.querySelector('#app').insertAdjacentHTML('afterbegin', window.V9.revCard(A)); }); };

  await p.goto(url); await p.evaluate(l => { localStorage.clear(); localStorage.setItem('techquest-v1', JSON.stringify({ lang: l, name: 'Rafa', onb: { age: 'teen', goal: 'job', style: 'read' } })); }, lang);
  await setNow(T0); await p.reload(); await p.waitForTimeout(500);
  ok(await p.evaluate(t => Date.now() === t, T0), 'fake clock is active');

  // ---- pass a lesson through the real quiz
  const passQuiz = async id => {
    await hash('m-' + id); await p.click('[data-step="quiz"]'); await p.waitForTimeout(100);
    const qs = await p.evaluate(id => { const m = window.__TQ.MODS.find(x => x.m.id === id).m; return (m.tq ? m.quiz.slice(0, 2).concat(m.tq, m.quiz.slice(2)) : m.quiz).map(q => ({ ty: q.ty, a: q.a, ans: q.ans })); }, id);
    for (const q of qs) { if (q.ty === 'type') { await p.fill('.tq-in', [].concat(q.ans).find(x => typeof x === 'string')); await p.press('.tq-in', 'Enter'); } else await p.click(`.opts button[data-k="${q.a}"]`); await p.click('.fbx .nx'); }
  };
  await passQuiz('hw9');
  let s = await S();
  ok(s.done.hw9 && s.done.hw9.passed, 'lesson quiz passed');
  ok(s.rev && s.rev.hw9 && s.rev.hw9.s === 0 && s.rev.hw9.due === T0 + DAY, 'passing a lesson schedules its first review for day 1');
  await rerender();
  ok(await p.$('.rv-card') && !(await p.$('.rv-start')), 'home review card shows nothing due on day 0');
  ok(/tomorrow|amanhã|mañana/i.test(await p.textContent('.rv-card')), 'card says the next review is tomorrow');

  // ---- answer a review: all right (good=true) or all wrong
  const doReview = async good => {
    await p.evaluate(() => { const o = window.V9.revQuestions; window.V9.revQuestions = (A, x) => { const qs = o(A, x); window.__rq = qs; return qs; }; });
    await hash('home'); await hash('review'); await p.click('.rv-run'); await p.waitForTimeout(80);
    for (let i = 0; i < 5; i++) {
      const a = await p.evaluate(i => window.__rq[i].a, i);
      const k = good ? a : (await p.$$eval('.opts button', (bs, a) => bs.map(x => +x.dataset.k).find(k => k !== a), a));
      await p.click(`.opts button[data-k="${k}"]`); await p.click('.fbx .nx');
    }
    await p.waitForTimeout(80);
  };

  await setNow(T0 + DAY); await rerender();
  ok(await p.$('.rv-card.due .rv-start'), 'day 1: "Reviews due today" card appears with a start button');
  ok(/\(1\)/.test(await p.textContent('.rv-start')), 'card counts 1 lesson due');
  const qn = await p.evaluate(() => { const A = window.__TQ.api; const qs = window.V9.revQuestions(A, A.findMod('hw9')); return { n: qs.length, bank: qs.filter(q => q.dom).length }; });
  ok(qn.n === 5 && qn.bank >= 1, `review has 5 questions mixing the lesson quiz and the exam bank (${qn.bank} bank)`);
  await doReview(true); s = await S();
  ok(s.rev.hw9.s === 1 && s.rev.hw9.due === T0 + 3 * DAY, 'day 1 review passed → next review on day 3');
  ok(await p.$('.quiz.result') && /5 \/ 5/.test(await p.textContent('.quiz.result')), 'review result shows the score');

  await setNow(T0 + 2 * DAY); await rerender();
  ok(!(await p.$('.rv-start')), 'day 2: nothing due');
  await setNow(T0 + 3 * DAY); await rerender();
  ok(await p.$('.rv-start'), 'day 3: review due again');
  await doReview(true); s = await S();
  ok(s.rev.hw9.s === 2 && s.rev.hw9.due === T0 + 10 * DAY, 'day 3 review passed → next review on day 10');

  await setNow(T0 + 9 * DAY); await rerender(); ok(!(await p.$('.rv-start')), 'day 9: nothing due');
  await setNow(T0 + 10 * DAY); await rerender(); ok(await p.$('.rv-start'), 'day 10: final review due');
  await doReview(true); s = await S();
  ok(s.rev.hw9.s === 3, 'day 10 review passed → lesson mastered');
  ok(await p.$('.quiz.result .rs-ic.mastered'), 'mastery is celebrated');
  ok(await p.evaluate(() => window.V9.revStatus(window.__TQ.api, 'hw9') === 'mastered' && window.V9.revStatus(window.__TQ.api, 'hw10') === 'new'), 'status: mastered vs new');
  await setNow(T0 + 40 * DAY); await rerender(); ok(!(await p.$('.rv-start')), 'a mastered lesson never comes back as due');

  // ---- forgiving rules
  await setNow(T0 + 10 * DAY); await passQuiz('hw10');
  await setNow(T0 + 15 * DAY); await rerender();
  ok(await p.$('.rv-start'), 'a late review (day 5 instead of day 1) is still waiting, not lost');
  await doReview(false); s = await S();
  ok(s.rev.hw10.s === 0 && s.rev.hw10.due === T0 + 16 * DAY, 'a failed review keeps the step and comes back tomorrow');
  ok(await p.$('.quiz.result [data-go="m-hw10"]'), 'after a failed review the lesson is one tap away');
  await setNow(T0 + 16 * DAY); await doReview(true); s = await S();
  ok(s.rev.hw10.s === 1 && s.rev.hw10.due === T0 + 18 * DAY, 'late but passed: the schedule restarts from the review day (no penalty)');
  ok(await p.evaluate(() => { const A = window.__TQ.api; return window.V9.revRecord(A, 'hw10', 4, 5).ok; }), '4 of 5 right counts as a pass');
  await p.evaluate(() => { window.__TQ.S.rev.hw10.s = 1; });

  // ---- lessons finished before v9.8 join the schedule spread over a week
  await p.evaluate(() => { const S = window.__TQ.S; ['hw1', 'hw2', 'hw3'].forEach(id => { S.done[id] = { best: 5, passed: true }; }); });
  await rerender(); s = await S();
  ok(s.rev.hw1 && s.rev.hw2 && s.rev.hw3 && s.rev.hw1.due < s.rev.hw2.due, 'earlier finished lessons are added to the schedule, spread out');

  // ---- mastery shown per section, on coverage and on pathways
  await hash('review');
  ok((await p.$$('.rv-sec')).length >= 10, 'review page shows mastery for every section');
  ok((await p.textContent('.rv-sec small .m')).trim() === '1', 'hardware section counts 1 mastered');
  ok(await p.$('.kpis') && /%/.test(await p.textContent('.kpis')), 'review page shows overall mastery %');
  await hash('coverage'); ok(await p.$('.cov-mast .rv-sec'), 'coverage page shows mastery by section');
  await hash('paths'); ok(await p.$('.pw-mast'), 'pathway cards show mastery %');
  await hash('path-support'); ok(await p.$('.pw-mastp'), 'pathway page shows mastery %');

  // ---- certificate gate
  await hash('certificate');
  ok(!(await p.$('.cert')) && (await p.$$('.cert-req li')).length === 4, 'certificate is locked and lists its 4 requirements');
  ok((await p.$$('.cert-req li.ok')).length === 0, 'no requirement met yet');
  await p.evaluate(() => { const A = window.__TQ.api, S = A.S; A.MODS.forEach(x => { S.done[x.m.id] = { best: 5, passed: true }; }); });
  await hash('home'); await hash('certificate');
  ok((await p.$$('.cert-req li.ok')).length === 1, 'finishing every lesson ticks one requirement');
  await p.evaluate(() => { const A = window.__TQ.api, S = A.S; const n = Math.ceil(A.MODS.length * 0.9); A.MODS.forEach((x, i) => { S.rev[x.m.id] = { s: i < n ? 3 : 1, due: i < n ? 9e15 : Date.now() + 864e5, last: Date.now(), n: 3 }; }); Object.keys(window.V9.LABS).forEach(k => { S.lab = S.lab || {}; S.lab[k] = 1; }); S.exams = [{ c: 'c1', n: 90, r: 71, s: 731, d: '2026-12-20' }, { c: 'c2', n: 20, r: 20, s: 900, d: '2026-12-20' }]; });
  await hash('home'); await hash('certificate');
  ok((await p.$$('.cert-req li.ok')).length === 3 && !(await p.$('.cert')), '90% mastered + all labs, but 79% on the full exam (and 100% on a short one) is not enough');
  await p.evaluate(() => { window.__TQ.S.exams.push({ c: 'c2', n: 90, r: 72, s: 740, d: '2026-12-21' }); });
  await hash('home'); await hash('certificate');
  ok(await p.$('.cert') && await p.$('.cert-seal'), '80% on a full A+ exam unlocks the certificate with the mastery seal');

  // ---- an older certificate is never taken away
  await p.evaluate(() => { const A = window.__TQ.api; const S = { lang: A.S.lang, name: 'Old', onb: A.S.onb, final: { best: 90, passed: true }, done: {} }; const NEW = ['hw9', 'hw10', 'hw11', 'hw12', 'st6', 'net17', 'cl9', 'os5', 'os6', 'os7', 'sec8', 'sec9', 'sec10', 'hd3', 'hd4']; A.MODS.forEach(x => { if (!NEW.includes(x.m.id)) S.done[x.m.id] = { best: 5, passed: true }; }); localStorage.setItem('techquest-v1', JSON.stringify(S)); });
  await p.reload(); await p.waitForTimeout(400); await hash('certificate');
  s = await S();
  ok(s.certV1 === true && await p.$('.cert') && !(await p.$('.cert-seal')), 'a certificate earned under the old rules stays (without the new seal)');
  await p.evaluate(() => localStorage.setItem('techquest-v1', JSON.stringify({ lang: 'en', final: { best: 90, passed: true }, done: {}, certRule2: 1 }))); await p.reload(); await p.waitForTimeout(400); await hash('certificate');
  ok(!(await p.$('.cert')), 'new learners need the new requirements');

  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  console.log(`${r.filter(Boolean).length}/${r.length} passed (${lang})`); await b.close(); process.exit(r.every(Boolean) ? 0 : 1);
})();
