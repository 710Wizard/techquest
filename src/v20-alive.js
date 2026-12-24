/* v20 Motion and interaction with a reason. Each piece answers one question: did I get it right, how far have I come, what do I do next?
   1) one question a day on Home (recall is what makes learning last)  2) quiz answers that react, and count answers in a row
   3) a lesson result that shows the unit moving forward  4) progress that fills and counts up when it changes.
   Switch: "alive". Reduced motion, calm mode and light mode show the same information without movement. */
(function () {
  const TL = window.TQ_L, UIC = window.UIC;
  const T = {
    h: TL('Question of the day|Pergunta do dia|Pregunta del día'), rec: TL('Do you still remember?|Você ainda se lembra?|¿Todavía te acuerdas?'), try: TL('Give it a try, no pressure|Tente responder, sem pressão|Inténtalo, sin presión'),
    ok: TL('Correct!|Certo!|¡Correcto!'), no: TL('Not quite.|Ainda não.|Casi.'), les: TL('See the lesson|Ver a lição|Ver la lección'), back: TL('Answered for today. A new question comes tomorrow.|Respondida por hoje. Amanhã tem outra pergunta.|Respondida por hoy. Mañana hay otra pregunta.'),
    row: TL('{n} in a row|{n} seguidas|{n} seguidas'), unit: TL('lessons in this unit|lições nesta unidade|lecciones en esta unidad'),
  };
  const on = () => TQX.on('alive');
  const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches || /\b(calm|lite)\b/.test(document.body.className);
  const day = () => { const d = new Date(); return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`; };
  // the same question all day, from a lesson already passed (or from the next lesson for someone new)
  function pick(A) {
    const done = A.MODS.filter(x => A.isDone(x.m.id) && (x.m.quiz || []).some(q => q.o)); const nx = A.nextMod(); const from = done.length ? done : nx ? [nx] : A.MODS.slice(0, 1);
    let h = 7; for (const c of day()) h = (h * 31 + c.charCodeAt(0)) % 99991; const x = from[h % from.length], qs = x.m.quiz.filter(q => q.o && q.o.length > 1); return { x, q: qs[h % qs.length], known: !!done.length, h };
  }
  function daily(root, A) {
    if (!root || !on()) return; const S = A.S, t = A.t, st = S.dq && S.dq.d === day() ? S.dq : null; const x0 = st && A.findMod(st.m); const { x, q, known, h } = pick(A); if (!q && !st) return;
    if (st) { root.innerHTML = `<div class="dq dq-done"><span class="dq-mk ${st.ok ? 'ok' : 'no'}">${UIC(st.ok ? 'check' : 'target', 20)}</span><span>${t(T.back)}</span>${x0 ? `<button class="sp-link" data-go="m-${x0.m.id}">${t(T.les)}</button>` : ''}</div>`; A.bindGo(root); return; }
    const order = q.o.map((_, k) => k).sort((a, b) => ((a * 7 + h) % 5) - ((b * 7 + h) % 5) || a - b);
    root.innerHTML = `<div class="dq"><h2>${t(T.h)} <small>${t(known ? T.rec : T.try)} · +5 XP</small></h2><p class="dq-q" id="dqq">${t(q.q)}</p><div class="dq-o" role="group" aria-labelledby="dqq">${order.map(k => `<button type="button" data-k="${k}"><span>${t(q.o[k])}</span></button>`).join('')}</div><div class="dq-f" aria-live="polite"></div></div>`;
    root.querySelectorAll('.dq-o button').forEach(b => b.onclick = () => {
      const ok = +b.dataset.k === q.a; S.dq = { d: day(), m: x.m.id, ok }; A.save(); V9.qhook && V9.qhook(A, q, ok); V9.markToday && V9.markToday(A); A.play(ok ? 'ok' : 'bad');
      root.querySelectorAll('.dq-o button').forEach(z => { z.disabled = true; if (+z.dataset.k === q.a) z.classList.add('right'); }); if (!ok) b.classList.add('wrong');
      root.querySelector('.dq-f').innerHTML = `<p><b>${t(ok ? T.ok : T.no)}</b> ${q.e ? t(q.e) : ''}</p><button class="btn small ghost" data-go="m-${x.m.id}">${t(T.les)} →</button>`; A.bindGo(root); A.addXP(5);
    });
  }
  let run = 0; // answers in a row inside one quiz
  function answer(A, ok, el, first) {
    if (first) run = 0; run = ok ? run + 1 : 0; if (!on() || run < 2 || !el) return; const f = el.querySelector('.fbx .fb'); if (!f) return;
    const s = document.createElement('span'); s.className = 'combo'; s.innerHTML = UIC('flame', 16) + ' ' + A.t(T.row).replace('{n}', run); f.appendChild(s);
  }
  // after a quiz: the unit's bar moves from where it was to where it is now
  function result(A, x, r) {
    if (!on() || !r.passed) return ''; const all = x.s.modules.length, n = x.s.modules.filter(m => A.isDone(m.id)).length, was = Math.max(0, n - (r.first ? 1 : 0));
    return `<div class="rs-unit" style="--a:${was / all};--b:${n / all}"><span class="rs-bar"><i></i></span><span><b>${n}/${all}</b> ${A.t(T.unit)}</span></div>`;
  }
  function count(root) {
    if (!on() || still()) return; root.querySelectorAll('[data-n]').forEach(e => { const to = +e.dataset.n, t0 = performance.now(); if (!(to > 0)) return; const tail = e.dataset.t || '';
      const f = now => { const p = Math.min(1, (now - t0) / 700); e.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))) + tail; if (p < 1 && e.isConnected) requestAnimationFrame(f); }; requestAnimationFrame(f); });
  }
  window.V20 = { daily, answer, result, count };
})();
