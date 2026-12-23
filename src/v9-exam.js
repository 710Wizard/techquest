/* v9.3 Timed A+ practice exams (Core 1 220-1201, Core 2 220-1202).
   Questions are drawn from the exam bank and from lesson quizzes tagged with that domain, weighted like the real exam.
   No feedback until you submit, like the real test. The scaled score is only an estimate. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9;
  const E = {
    h: TL(`⏱️ Timed practice exams|⏱️ Simulados cronometrados|⏱️ Exámenes de práctica cronometrados`),
    i: TL(`Like the real test: one question at a time, a clock, no answers until you submit. Questions follow each domain's weight. The real exam also has hands-on simulations, so practice in the Lab too.|Como a prova real: uma questão por vez, relógio e respostas só no final. As questões seguem o peso de cada domínio. A prova real também tem simulações práticas, então treine no Laboratório também.|Como el examen real: una pregunta a la vez, un reloj y respuestas solo al final. Las preguntas siguen el peso de cada dominio. El examen real también tiene simulaciones prácticas, así que practica también en el Laboratorio.`),
    quick: TL(`Quick · 20 questions · 20 min|Rápido · 20 questões · 20 min|Rápido · 20 preguntas · 20 min`), half: TL(`Half · 45 questions · 45 min|Meio · 45 questões · 45 min|Medio · 45 preguntas · 45 min`), full: TL(`Full · 90 questions · 90 min|Completo · 90 questões · 90 min|Completo · 90 preguntas · 90 min`),
    pool: TL(`questions available|questões disponíveis|preguntas disponibles`), last: TL(`Last result|Último resultado|Último resultado`),
    q: TL(`Question|Questão|Pregunta`), of: TL(`of|de|de`), flag: TL(`🚩 Flag for review|🚩 Marcar para revisar|🚩 Marcar para revisar`), unflag: TL(`🚩 Flagged|🚩 Marcada|🚩 Marcada`), prev: TL(`← Back|← Voltar|← Atrás`), next: TL(`Next →|Próxima →|Siguiente →`),
    submit: TL(`Submit exam|Entregar prova|Entregar examen`), sure: TL(`questions are not answered. Submit anyway?|questões estão sem resposta. Entregar mesmo assim?|preguntas sin responder. ¿Entregar de todos modos?`), yes: TL(`Yes, submit|Sim, entregar|Sí, entregar`), keep: TL(`Keep going|Continuar|Seguir`),
    exit: TL(`✕ Quit exam|✕ Sair da prova|✕ Salir del examen`), quitQ: TL(`Quit? Your answers will be lost.|Sair? Suas respostas serão perdidas.|¿Salir? Tus respuestas se perderán.`), timeUp: TL(`⏰ Time is up! Your exam was submitted.|⏰ O tempo acabou! Sua prova foi entregue.|⏰ ¡Se acabó el tiempo! Tu examen fue entregado.`),
    res: TL(`Results|Resultado|Resultado`), raw: TL(`correct|corretas|correctas`), scaled: TL(`Estimated scaled score|Nota estimada na escala|Puntaje estimado en la escala`), passM: TL(`pass mark|nota de aprovação|nota para aprobar`),
    pass: TL(`✅ On track to pass. Keep practicing the weak domains below.|✅ No caminho da aprovação. Continue treinando os domínios fracos abaixo.|✅ Vas bien para aprobar. Sigue practicando los dominios débiles abajo.`), fail: TL(`📚 Not yet. Review the lessons for your weakest domains and try again.|📚 Ainda não. Revise as lições dos domínios mais fracos e tente de novo.|📚 Todavía no. Repasa las lecciones de tus dominios más débiles e inténtalo otra vez.`),
    est: TL(`This is an estimate made by TechQuest, not an official score. Exam providers don't publish how they convert answers into a scaled score.|Isto é uma estimativa do TechQuest, não uma nota oficial. As certificadoras não publicam como convertem acertos em nota na escala.|Esto es una estimación de TechQuest, no un puntaje oficial. Los proveedores de exámenes no publican cómo convierten las respuestas en puntaje escalado.`),
    byDom: TL(`By domain|Por domínio|Por dominio`), review: TL(`Review your mistakes|Revise seus erros|Revisa tus errores`), your: TL(`Your answer|Sua resposta|Tu respuesta`), right: TL(`Correct answer|Resposta certa|Respuesta correcta`), blank: TL(`(no answer)|(sem resposta)|(sin respuesta)`),
    again: TL(`New exam|Nova prova|Nuevo examen`), back: TL(`Back to coverage|Voltar à cobertura|Volver a la cobertura`), study: TL(`Study|Estudar|Estudiar`),
  };
  const PASS = { c1: 675, c2: 700, n: 720 };
  const examList = () => ['c1', 'c2', 'n'].concat(Object.keys(window.CERTMAP || {}).filter(k => CERTMAP[k].exam));
  const passOf = c => (CERTMAP[c].pass || PASS[c] || 700); const scaleOf = c => CERTMAP[c].scale || [100, 900];
  const SIZES = [['quick', 20], ['half', 45], ['full', 90]];
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  // pool: per domain list of {q, mod?}
  function pools(A, core) {
    const P = {}; const D = CERTMAP[core].d;
    D.forEach((d, i) => { P[i + 1] = []; });
    (V9DATA.BANK || []).forEach(q => { const [ex, n] = q.dom.split(':'); if (ex === core && P[n]) P[n].push({ q }); });
    A.MODS.forEach(x => V9.domainsOf(x.m.id).forEach(k => { const [ex, n] = k.split(':'); if (ex === core && P[n]) (x.m.quiz || []).forEach(q => { if (q && q.o && q.o.length > 1) P[n].push({ q, mod: x.m.id }); }); }));
    return P;
  }
  const poolSize = (A, core) => { const seen = new Set(); Object.values(pools(A, core)).forEach(l => l.forEach(o => seen.add(o.q))); return seen.size; };
  function build(A, core, N) {
    const P = pools(A, core); const D = CERTMAP[core].d; const used = new Set(); const out = [];
    // counts per domain by weight (largest remainder)
    const raw = D.map((d, i) => ({ n: i + 1, x: N * d[1] / 100 })); raw.forEach(r => { r.c = Math.floor(r.x); });
    let left = N - raw.reduce((s, r) => s + r.c, 0); raw.slice().sort((a, b) => (b.x - b.c) - (a.x - a.c)).forEach(r => { if (left > 0) { r.c++; left--; } });
    const take = (n, c) => { let got = 0; for (const o of shuffle(P[n])) { if (got >= c) break; if (used.has(o.q)) continue; used.add(o.q); out.push(Object.assign({ dom: n }, o)); got++; } return got; };
    let short = 0; raw.forEach(r => { short += r.c - take(r.n, r.c); });
    for (const r of raw.slice().sort((a, b) => b.x - a.x)) { if (short <= 0) break; short -= take(r.n, short); }
    return shuffle(out).map(o => Object.assign(o, { order: shuffle(o.q.o.map((_, k) => k)) }));
  }

  function panel(A) {
    const S = A.S; const last = (S.exams || []).slice(-1)[0];
    return `<div class="panel ex-panel"><h3>${A.t(E.h)}</h3><p>${A.t(E.i)}</p>${examList().map(c => `<div class="ex-core"><b>${CERTMAP[c].name} <small class="muted">(${CERTMAP[c].code}) · ${poolSize(A, c)} ${A.t(E.pool)}</small></b><div class="row">${SIZES.filter(([k, n], j) => j === 0 || n <= poolSize(A, c)).map(([k, n]) => `<button class="btn small ${k === 'full' ? '' : 'ghost'} ex-go" data-core="${c}" data-n="${n}">${A.t(E[k])}</button>`).join('')}</div></div>`).join('')}${last ? `<p class="muted">${A.t(E.last)}: ${CERTMAP[last.c].code} · ${last.r}/${last.n} · ${last.s} (${A.t(E.passM)} ${passOf(last.c)}) · ${last.d}</p>` : ''}</div>`;
  }
  function bind($app, A) { $app.querySelectorAll('.ex-go').forEach(b => b.onclick = () => run($app, A, b.dataset.core, +b.dataset.n)); }

  function run($app, A, core, N) {
    const qs = build(A, core, N); const ans = qs.map(() => null); const flag = qs.map(() => false);
    const end = Date.now() + N * 60 * 1000; let i = 0, tick = null, done = false;
    const mmss = ms => { const s = Math.max(0, Math.round(ms / 1000)); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); };
    $app.innerHTML = `<div class="wrap ex"><div class="ex-top"><b>${CERTMAP[core].name}</b><span class="ex-clock" aria-live="off">⏱️ ${mmss(end - Date.now())}</span><button class="btn small ghost ex-quit">${A.t(E.exit)}</button></div><div class="ex-body"></div></div>`;
    const root = $app.querySelector('.ex'); const body = root.querySelector('.ex-body'); const clock = root.querySelector('.ex-clock');
    const stop = () => { if (tick) clearInterval(tick); tick = null; if (window.TQ_GUARD === guard) window.TQ_GUARD = null; };
    const guard = () => (done || !root.isConnected ? null : A.t(E.quitQ));
    window.TQ_GUARD = guard;
    tick = setInterval(() => { if (!root.isConnected) { stop(); return; } const r = end - Date.now(); root.querySelectorAll('.ex-clock,.ex-clock2').forEach(c => { c.textContent = '⏱️ ' + mmss(r); c.classList.toggle('low', r < 5 * 60 * 1000); }); if (r <= 0) { finish(true); } }, 1000);
    root.querySelector('.ex-quit').onclick = () => { body.insertAdjacentHTML('afterbegin', `<div class="fb bad ex-confirm">${A.t(E.quitQ)} <button class="btn small ex-q-yes">${A.t(E.yes).replace(/,.*/, '')}</button> <button class="btn small ghost ex-q-no">${A.t(E.keep)}</button></div>`); body.querySelector('.ex-q-yes').onclick = () => { stop(); V9.coverage($app, A); A.bindGo($app); }; body.querySelector('.ex-q-no').onclick = draw; };
    function draw() {
      if (done) return; const o = qs[i]; const q = o.q;
      body.innerHTML = `<div class="quiz"><div class="qtop"><span>${A.t(E.q)} ${i + 1} ${A.t(E.of)} ${qs.length}</span><span class="ex-clock2">⏱️ ${mmss(end - Date.now())}</span></div><div class="progress" style="height:8px;margin-bottom:16px"><i style="width:${Math.round(ans.filter(x => x !== null).length / qs.length * 100)}%"></i></div>
        <div class="q" id="exq">${A.t(q.q)}</div><div class="opts" role="radiogroup" aria-labelledby="exq">${o.order.map((k, n) => `<button role="radio" aria-checked="${ans[i] === k}" class="${ans[i] === k ? 'picked' : ''}" data-k="${k}"><span class="L">${'ABCDEF'[n]}</span><span>${A.t(q.o[k])}</span></button>`).join('')}</div>
        <div class="row ex-nav"><button class="btn small ghost ex-prev" ${i ? '' : 'disabled'}>${A.t(E.prev)}</button><button class="btn small ghost ex-flag ${flag[i] ? 'on' : ''}">${A.t(flag[i] ? E.unflag : E.flag)}</button>${i < qs.length - 1 ? `<button class="btn small ex-next">${A.t(E.next)}</button>` : `<button class="btn small ex-sub">${A.t(E.submit)}</button>`}</div>
        <div class="ex-grid" aria-label="questions">${qs.map((_, k) => `<button class="${k === i ? 'cur' : ''} ${ans[k] !== null ? 'ans' : ''} ${flag[k] ? 'fl' : ''}" data-j="${k}">${k + 1}</button>`).join('')}</div>
        <p><button class="btn ghost ex-sub2">${A.t(E.submit)}</button></p></div>`;
      body.querySelectorAll('.opts button').forEach(b => b.onclick = () => { ans[i] = +b.dataset.k; A.play('click'); draw(); });
      const g = s => body.querySelector(s);
      g('.ex-prev').onclick = () => { if (i) { i--; draw(); } };
      g('.ex-flag').onclick = () => { flag[i] = !flag[i]; draw(); };
      if (g('.ex-next')) g('.ex-next').onclick = () => { i++; draw(); };
      body.querySelectorAll('[data-j]').forEach(b => b.onclick = () => { i = +b.dataset.j; draw(); });
      const ask = () => { const blank = ans.filter(x => x === null).length; if (!blank) return finish(false); g('.ex-nav').insertAdjacentHTML('afterend', `<div class="fb bad ex-confirm">${blank} ${A.t(E.sure)} <button class="btn small ex-yes">${A.t(E.yes)}</button> <button class="btn small ghost ex-no">${A.t(E.keep)}</button></div>`); g('.ex-yes').onclick = () => finish(false); g('.ex-no').onclick = draw; };
      if (g('.ex-sub')) g('.ex-sub').onclick = ask; g('.ex-sub2').onclick = ask;
    }
    function finish(timeUp) {
      if (done) return; done = true; stop();
      const S = A.S; const D = CERTMAP[core].d; const per = D.map(() => [0, 0]); let r = 0;
      qs.forEach((o, k) => { const ok = ans[k] === o.q.a; if (ok) r++; per[o.dom - 1][1]++; if (ok) per[o.dom - 1][0]++; if (ans[k] !== null) V9.qhook(A, o.q, ok); });
      const pct = qs.length ? r / qs.length : 0; const [s0, s1] = scaleOf(core); const sc = Math.round(s0 + (s1 - s0) * pct); const pass = sc >= passOf(core);
      { // keep the 40 most recent results plus each exam's best full and best short result, so a pass never drops out of the certificate check
        const all = (S.exams || []).concat([{ c: core, n: qs.length, r, s: sc, d: new Date().toISOString().slice(0, 10) }]);
        const keep = new Set(all.slice(-40)); const top = {};
        all.forEach(e => { const k = e.c + (e.n >= 45 ? ':full' : ':short'); if (!top[k] || e.s > top[k].s) top[k] = e; });
        Object.values(top).forEach(e => keep.add(e)); S.exams = all.filter(e => keep.has(e)); } A.save(); V9.markToday(A);
      if (pass) { A.play('win'); A.confetti && A.confetti(); A.addXP(qs.length >= 45 ? 60 : 30); if (window.V13) setTimeout(() => V13.offer('exam', CERTMAP[core].name, A.t(V13.X.score) + ': ' + sc), 1500); } else A.play('bad');
      const wrong = qs.map((o, k) => ({ o, k })).filter(x => ans[x.k] !== x.o.q.a);
      clock.textContent = '⏱️ ' + mmss(Math.max(0, end - Date.now()));
      body.innerHTML = `${timeUp ? `<div class="fb bad">${A.t(E.timeUp)}</div>` : ''}<div class="panel ex-res"><h2>📋 ${A.t(E.res)}</h2><div class="ex-score ${pass ? 'good' : 'bad'}"><b>${sc}</b><small>${A.t(E.scaled)} · ${A.t(E.passM)} ${passOf(core)}${CERTMAP[core].passNote ? ' (' + A.t(CERTMAP[core].passNote) + ')' : ''}</small></div><p><b>${r}/${qs.length}</b> ${A.t(E.raw)} (${Math.round(pct * 100)}%)</p><div class="fb ${pass ? 'good' : 'bad'}">${A.t(pass ? E.pass : E.fail)}</div><p class="muted"><small>${A.t(E.est)}</small></p>
        <h3>${A.t(E.byDom)}</h3>${D.map((d, k) => { const [a, t] = per[k]; const p = t ? Math.round(a / t * 100) : 0; return `<div class="cov"><div class="cov-h"><b>${k + 1}. ${A.esc(A.t(d[0]))}</b><span class="cov-w">${a}/${t}</span></div><div class="progress" style="height:8px"><i style="width:${p}%"></i></div></div>`; }).join('')}
        <p class="row"><button class="btn ex-again">${A.t(E.again)}</button><button class="btn ghost ex-back">${A.t(E.back)}</button></p></div>
        ${wrong.length ? `<div class="panel"><h3>🔁 ${A.t(E.review)} (${wrong.length})</h3>${wrong.map(({ o, k }) => { const mod = o.mod && A.findMod(o.mod); return `<details class="sy ex-w"><summary><b>${k + 1}.</b> ${A.t(o.q.q)}</summary><p>❌ ${A.t(E.your)}: ${ans[k] === null ? A.t(E.blank) : A.t(o.q.o[ans[k]])}</p><p>✅ ${A.t(E.right)}: <b>${A.t(o.q.o[o.q.a])}</b></p>${o.q.e ? `<p class="muted">${A.esc(A.t(o.q.e))}</p>` : ''}${mod ? `<button class="btn small ghost" data-go="m-${o.mod}">📚 ${A.t(E.study)}: ${A.esc(A.t(mod.m.title))}</button>` : ''}</details>`; }).join('')}</div>` : ''}`;
      body.querySelector('.ex-again').onclick = () => run($app, A, core, N);
      body.querySelector('.ex-back').onclick = () => { V9.coverage($app, A); A.bindGo($app); };
      A.bindGo($app);
    }
    draw();
  }
  Object.assign(V9, { examPanel: panel, examBind: bind, examRun: run, examBuild: build, examPools: pools, EXAM_PASS: PASS });
})();
