/* v9.8 Spaced review & mastery.
   After a lesson's quiz is passed, it comes back for a short review on day 1, day 3 and day 10.
   Pass all three (4 of 5 right each time) and the lesson is "mastered".
   Forgiving by design: a late review is never punished (the clock simply restarts from the day you do it),
   and a failed review keeps your step and comes back tomorrow, so nobody loses progress.
   State: S.rev[modId] = { s: step 0..3, due: ms timestamp, last: ms, n: reviews taken }.
   Time always comes from Date.now(), so tests can move the clock. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9;
  const DAY = 864e5;
  const GAP = [1, 2, 7]; // days until the next review after step 0, 1, 2: learn day 0 → review day 1 → day 3 → day 10
  const PASS_OF_5 = 4;
  const CERT_MASTERY = 0.9; // forgiving: 90% of lessons mastered is enough for the certificate
  const CERT_EXAM = 0.8;
  const R = {
    dueT: TL(`Reviews due today|Revisões para hoje|Repasos para hoy`),
    dueN: TL(`lessons are waiting for a quick 5-question review.|lições esperam uma revisão rápida de 5 questões.|lecciones esperan un repaso rápido de 5 preguntas.`),
    due1: TL(`lesson is waiting for a quick 5-question review.|lição espera uma revisão rápida de 5 questões.|lección espera un repaso rápido de 5 preguntas.`),
    start: TL(`Start review|Começar revisão|Empezar repaso`),
    none: TL(`No reviews due today.|Nenhuma revisão para hoje.|No hay repasos para hoy.`),
    next: TL(`Next review|Próxima revisão|Próximo repaso`), inD: TL(`in|em|en`), days: TL(`days|dias|días`), day: TL(`day|dia|día`), today: TL(`today|hoje|hoy`), tomorrow: TL(`tomorrow|amanhã|mañana`),
    mastered: TL(`Mastered|Dominadas|Dominadas`), learning: TL(`Learning|Aprendendo|Aprendiendo`), fresh: TL(`New|Novas|Nuevas`),
    title: TL(`Review & mastery|Revisão e domínio|Repaso y dominio`),
    intro: TL(`Real learning sticks when you remember it later. Each lesson you pass comes back on day 1, day 3 and day 10 for a 5-question review. Get 4 of 5 right three times and the lesson is mastered. Late? No problem: the schedule just starts again from the day you review. Missed some? It comes back tomorrow and you keep your progress.|O aprendizado fica quando você lembra depois. Cada lição aprovada volta no dia 1, no dia 3 e no dia 10 para uma revisão de 5 questões. Acerte 4 de 5 três vezes e a lição está dominada. Atrasou? Sem problema: o calendário recomeça do dia em que você revisar. Errou? Ela volta amanhã e você não perde o progresso.|El aprendizaje se queda cuando lo recuerdas después. Cada lección aprobada vuelve el día 1, el día 3 y el día 10 para un repaso de 5 preguntas. Acierta 4 de 5 tres veces y la lección queda dominada. ¿Te atrasaste? No pasa nada: el calendario empieza de nuevo el día que repases. ¿Fallaste? Vuelve mañana y no pierdes tu progreso.`),
    bySec: TL(`Mastery by section|Domínio por seção|Dominio por sección`),
    queue: TL(`Waiting for review|Esperando revisão|Esperando repaso`),
    upcoming: TL(`Coming up|Próximas|Próximas`),
    stepOf: TL(`Review|Revisão|Repaso`), of3: TL(`of 3|de 3|de 3`),
    passR: TL(`Review passed. Next review|Revisão aprovada. Próxima revisão|Repaso aprobado. Próximo repaso`),
    masterR: TL(`Lesson mastered. You remembered it on day 1, 3 and 10.|Lição dominada. Você lembrou nos dias 1, 3 e 10.|Lección dominada. La recordaste los días 1, 3 y 10.`),
    failR: TL(`Not yet. This lesson comes back tomorrow, and you keep your progress. Re-read the lesson if you want.|Ainda não. Esta lição volta amanhã, e você não perde o progresso. Releia a lição se quiser.|Todavía no. Esta lección vuelve mañana y no pierdes tu progreso. Vuelve a leer la lección si quieres.`),
    goOn: TL(`Next review →|Próxima revisão →|Siguiente repaso →`), back: TL(`Back to review|Voltar à revisão|Volver al repaso`), lesson: TL(`Open lesson|Abrir lição|Abrir lección`),
    allClear: TL(`All caught up. Come back tomorrow.|Tudo em dia. Volte amanhã.|Todo al día. Vuelve mañana.`),
    mastery: TL(`Mastery|Domínio|Dominio`), mastPct: TL(`of lessons mastered|das lições dominadas|de las lecciones dominadas`),
    certT: TL(`What your certificate needs|O que seu certificado precisa|Lo que necesita tu certificado`),
    cMods: TL(`Every lesson finished|Todas as lições concluídas|Todas las lecciones terminadas`),
    cMast: TL(`At least 90% of lessons mastered (passed the day 1, 3 and 10 reviews)|Pelo menos 90% das lições dominadas (revisões dos dias 1, 3 e 10)|Al menos 90% de las lecciones dominadas (repasos de los días 1, 3 y 10)`),
    cLabs: TL(`Every hands-on lab completed|Todos os laboratórios práticos concluídos|Todos los laboratorios prácticos completados`),
    cExam: TL(`80% or more on one full 90-question timed A+ practice exam (Core 1 or Core 2)|80% ou mais em um simulado completo de 90 questões do A+ (Core 1 ou Core 2)|80% o más en un examen de práctica completo de 90 preguntas de A+ (Core 1 o Core 2)`),
    best: TL(`best|melhor|mejor`), kept: TL(`You earned this certificate under the earlier rules, so it stays yours. Keep going for the mastery seal!|Você ganhou este certificado pelas regras anteriores, então ele continua seu. Continue para conquistar o selo de domínio!|Ganaste este certificado con las reglas anteriores, así que sigue siendo tuyo. ¡Sigue para ganar el sello de dominio!`),
    seal: TL(`🧠 Mastery seal: lessons remembered over 10 days, all labs done, and an A+ practice exam passed at 80%+.|🧠 Selo de domínio: lições lembradas ao longo de 10 dias, todos os laboratórios feitos e um simulado A+ com 80%+.|🧠 Sello de dominio: lecciones recordadas durante 10 días, todos los laboratorios hechos y un examen de práctica A+ con 80%+.`),
    go: TL(`Go|Ir|Ir`),
  };
  const now = () => Date.now();
  const st = A => (A.S.rev = A.S.rev || {});

  // put a passed lesson on the schedule (keeps any existing progress)
  function seed(A, id, t) {
    const rv = st(A); if (rv[id]) return rv[id];
    const t0 = t || now(); rv[id] = { s: 0, due: t0 + GAP[0] * DAY, last: t0, n: 0 }; return rv[id];
  }
  // lessons finished before v9.8 join the schedule gently: spread over a week so day one isn't a wall of reviews
  function autoSeed(A) {
    const rv = st(A); let k = 0, changed = false;
    A.MODS.forEach(x => { if (A.isDone(x.m.id) && !rv[x.m.id]) { seed(A, x.m.id, now() + (k++ % 7) * DAY); changed = true; } });
    if (changed) A.save();
  }
  const status = (A, id) => { const r = st(A)[id]; if (!A.isDone(id)) return 'new'; if (r && r.s >= 3) return 'mastered'; return 'learning'; };
  const dueList = A => { autoSeed(A); const t = now(); const rv = st(A); return A.MODS.filter(x => { const r = rv[x.m.id]; return r && r.s < 3 && r.due <= t; }).sort((a, b) => rv[a.m.id].due - rv[b.m.id].due); };
  const nextDue = A => { const rv = st(A); let m = Infinity; Object.values(rv).forEach(r => { if (r.s < 3 && r.due < m) m = r.due; }); return m; };
  function counts(A, mods) { const c = { mastered: 0, learning: 0, new: 0 }; (mods || A.MODS).forEach(x => { c[status(A, x.m.id)]++; }); return c; }
  const pctOf = (A, mods) => { mods = mods || A.MODS; return mods.length ? Math.round(counts(A, mods).mastered / mods.length * 100) : 0; };
  const when = (A, ts) => { const d = Math.ceil((ts - now()) / DAY); return d <= 0 ? A.t(R.today) : d === 1 ? A.t(R.tomorrow) : `${A.t(R.inD)} ${d} ${A.t(R.days)}`; };

  // 5 questions: 3 from the lesson quiz + 2 exam-bank items from the same exam domains (falls back to the lesson quiz)
  function questions(A, x) {
    const quiz = A.shuffle((x.m.quiz || []).filter(q => q && q.o && q.o.length > 1));
    const doms = new Set(V9.domainsOf ? V9.domainsOf(x.m.id) : []);
    const bank = A.shuffle((V9DATA.BANK || []).filter(q => doms.has(q.dom)));
    const out = quiz.slice(0, 3).concat(bank.slice(0, 2));
    for (const q of quiz.slice(3)) { if (out.length >= 5) break; out.push(q); }
    return A.shuffle(out.slice(0, 5));
  }
  // record a review result; returns the new record
  function record(A, id, score, total) {
    const r = seed(A, id); const t = now(); r.n = (r.n || 0) + 1; r.last = t;
    const need = Math.min(PASS_OF_5, total); const ok = score >= need;
    if (ok) { r.s = Math.min(3, r.s + 1); r.due = r.s >= 3 ? Infinity : t + GAP[r.s] * DAY; } else { r.due = t + DAY; }
    if (r.due === Infinity) r.due = 9e15; // JSON-safe "never"
    A.save(); return { ok, r };
  }

  function card(A) {
    const rv = st(A); if (!Object.keys(rv).length && !A.MODS.some(x => A.isDone(x.m.id))) return '';
    const due = dueList(A); const c = counts(A);
    const nd = nextDue(A);
    const body = due.length
      ? `<p><b>${due.length}</b> ${A.t(due.length === 1 ? R.due1 : R.dueN)}</p><div class="rv-chips">${due.slice(0, 4).map(x => `<span class="chip">${x.m.icon} ${A.esc(A.t(x.m.title))}</span>`).join('')}${due.length > 4 ? `<span class="chip">+${due.length - 4}</span>` : ''}</div><p><button class="btn rv-start" data-go="review">${A.t(R.start)} (${due.length})</button></p>`
      : `<p>${A.t(R.none)}${nd < 9e15 && nd !== Infinity ? ` ${A.t(R.next)}: ${when(A, nd)}.` : ''}</p>`;
    return `<div class="panel rv-card ${due.length ? 'due' : ''}"><h3>${A.t(R.dueT)}</h3>${body}<div class="rv-bar" title="${A.t(R.mastery)}"><i class="m" style="width:${c.mastered / A.MODS.length * 100}%"></i><i class="l" style="width:${c.learning / A.MODS.length * 100}%"></i></div><p class="rv-leg"><span class="m"><i class="dot m"></i>${A.t(R.mastered)} ${c.mastered}</span><span class="l"><i class="dot l"></i>${A.t(R.learning)} ${c.learning}</span><span class="n"><i class="dot n"></i>${A.t(R.fresh)} ${c.new}</span> <button class="btn small ghost" data-go="review">${A.t(R.go)} →</button></p></div>`;
  }

  function secTable(A) {
    return `<div class="rv-secs">${A.SECS.map(s => { const mods = A.MODS.filter(x => x.s === s); const c = counts(A, mods); return `<button class="rv-sec" data-go="s-${s.id}" style="--sc:${s.color || 'var(--c)'}"><b>${UIC.sec(s.id, 16)} ${A.esc(A.t(s.title))}</b><span class="rv-bar"><i class="m" style="width:${c.mastered / mods.length * 100}%"></i><i class="l" style="width:${c.learning / mods.length * 100}%"></i></span><small><span class="m"><i class="dot m"></i>${c.mastered}</span> · <span class="l"><i class="dot l"></i>${c.learning}</span> · <span class="n"><i class="dot n"></i>${c.new}</span></small></button>`; }).join('')}</div>`;
  }

  function view($app, A) {
    const due = dueList(A); const rv = st(A); const c = counts(A);
    const up = A.MODS.filter(x => rv[x.m.id] && rv[x.m.id].s < 3 && rv[x.m.id].due > now()).sort((a, b) => rv[a.m.id].due - rv[b.m.id].due).slice(0, 8);
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="learn">${UIC('bookOpen', 16)} ${A.t(['Learn', 'Aprender', 'Aprender'])}</button></div><h1>${A.t(R.title)}</h1><p class="lead">${A.t(R.intro)}</p>
      <div class="kpis"><div class="kpi"><b>${pctOf(A)}%</b>${A.t(R.mastPct)}</div><div class="kpi"><b>${c.mastered}</b>${A.t(R.mastered)}</div><div class="kpi"><b>${c.learning}</b>${A.t(R.learning)}</div><div class="kpi"><b>${c.new}</b>${A.t(R.fresh)}</div></div>
      <div id="rvz" class="panel"><h3>${A.t(R.queue)} (${due.length})</h3>${due.length ? `<ol class="rv-q">${due.map(x => `<li>${x.m.icon} ${A.esc(A.t(x.m.title))} <small class="muted">${A.t(R.stepOf)} ${rv[x.m.id].s + 1} ${A.t(R.of3)}</small></li>`).join('')}</ol><button class="btn rv-run">${A.t(R.start)}</button>` : `<p>${A.t(R.allClear)}</p>`}</div>
      ${up.length ? `<div class="panel"><h3>${A.t(R.upcoming)}</h3><ul class="rv-up">${up.map(x => `<li>${x.m.icon} ${A.esc(A.t(x.m.title))} · <b>${when(A, rv[x.m.id].due)}</b> <small class="muted">(${A.t(R.stepOf)} ${rv[x.m.id].s + 1} ${A.t(R.of3)})</small></li>`).join('')}</ul></div>` : ''}
      <div class="panel"><h3>${A.t(R.bySec)}</h3>${secTable(A)}</div>
      <div class="panel">${certChecklist(A)}</div></div>`;
    const b = $app.querySelector('.rv-run'); if (b) b.onclick = () => runNext($app.querySelector('#rvz'), A, $app);
  }
  function runNext(el, A, $app) {
    const due = dueList(A); if (!due.length) { el.innerHTML = `<p>${A.t(R.allClear)}</p><button class="btn ghost" data-go="home">${UIC('home', 16)} ${A.u('home')}</button>`; A.bindGo(el); return; }
    const x = due[0]; const r = st(A)[x.m.id]; const qs = V9.revQuestions(A, x);
    A.runQuiz(el, qs, (score, total) => {
      const res = record(A, x.m.id, score, total); V9.markToday && V9.markToday(A);
      let msg;
      if (res.ok && res.r.s >= 3) { msg = A.t(R.masterR); A.play('win'); A.confetti && A.confetti(90); A.addXP(30); }
      else if (res.ok) { msg = `${A.t(R.passR)}: ${when(A, res.r.due)}.`; A.play('win'); A.addXP(10); }
      else { msg = A.t(R.failR); A.play('bad'); }
      const more = dueList(A).length;
      el.innerHTML = `<div class="quiz result"><div class="big rs-ic ${res.ok ? 'ok' : 'no'} ${res.ok && res.r.s >= 3 ? 'mastered' : ''}">${UIC(res.ok ? (res.r.s >= 3 ? 'award' : 'check') : 'target', 44)}</div><h2>${x.m.icon} ${A.esc(A.t(x.m.title))}</h2><p style="font-size:1.3rem;font-weight:900">${score} / ${total}</p><p class="rv-msg">${msg}</p><div class="row" style="justify-content:center">${more ? `<button class="btn rv-more">${A.t(R.goOn)} (${more})</button>` : `<button class="btn rv-done">${A.t(R.back)}</button>`}${res.ok ? '' : `<button class="btn ghost" data-go="m-${x.m.id}">📖 ${A.t(R.lesson)}</button>`}</div></div>`;
      A.bindGo(el);
      const m = el.querySelector('.rv-more'); if (m) m.onclick = () => runNext(el, A, $app);
      const d = el.querySelector('.rv-done'); if (d) d.onclick = () => { view($app, A); A.bindGo($app); };
    }, { label: '🧠', head: () => `<div class="bank-tag"><span>🧠 ${A.t(R.stepOf)} ${r.s + 1} ${A.t(R.of3)}</span><span>${x.m.icon} ${A.esc(A.t(x.m.title))}</span></div>` });
  }

  // ---------- certificate rules
  function certStatus(A) {
    const S = A.S; const labs = Object.keys(V9.LABS || {}); const doneLabs = labs.filter(k => (S.lab || {})[k]);
    const ex = (S.exams || []).filter(e => (e.c === 'c1' || e.c === 'c2') && e.n >= 90);
    const bestEx = ex.reduce((m, e) => Math.max(m, e.r / e.n), 0);
    const doneMods = A.MODS.filter(x => A.isDone(x.m.id)).length; const mast = counts(A).mastered;
    const req = [
      { k: 'mods', ok: doneMods === A.MODS.length, txt: R.cMods, v: `${doneMods} / ${A.MODS.length}`, go: (A.MODS.find(x => !A.isDone(x.m.id)) || {}).m },
      { k: 'mast', ok: mast >= Math.ceil(A.MODS.length * CERT_MASTERY), txt: R.cMast, v: `${mast} / ${Math.ceil(A.MODS.length * CERT_MASTERY)}`, go: 'review' },
      { k: 'labs', ok: doneLabs.length === labs.length, txt: R.cLabs, v: `${doneLabs.length} / ${labs.length}`, go: 'lab' },
      { k: 'exam', ok: bestEx >= CERT_EXAM, txt: R.cExam, v: ex.length ? `${A.t(R.best)} ${Math.round(bestEx * 100)}%` : '—', go: 'coverage' },
    ];
    return { ok: req.every(r => r.ok), req };
  }
  function certChecklist(A) {
    const c = certStatus(A);
    return `<h3>${A.t(R.certT)}</h3><ul class="cert-req">${c.req.map(r => `<li class="${r.ok ? 'ok' : ''}"><span class="cr-ck ${r.ok ? 'ok' : ''}">${r.ok ? UIC('check', 18) : ''}</span><span>${A.t(r.txt)} <small class="muted">(${r.v})</small></span>${r.ok ? '' : `<button class="btn small ghost" data-go="${typeof r.go === 'string' ? r.go : r.go ? 'm-' + r.go.id : 'home'}">${A.t(R.go)} →</button>`}</li>`).join('')}</ul>`;
  }

  Object.assign(V9, { REV: { DAY, GAP, PASS_OF_5, CERT_MASTERY, CERT_EXAM, R }, revSeed: seed, revAuto: autoSeed, revStatus: status, revDue: dueList, revCounts: counts, revPct: pctOf, revQuestions: questions, revRecord: record, revCard: card, reviewView: view, revSecTable: secTable, certStatus, certChecklist });
})();
