/* v19 practice: exam readiness score (#ready), Beat the Bot quiz duel (#duel) and hands-on drag-and-drop tasks (#pbq).
   Everything runs on the device; results live in the learner's saved state (backups and sync). Original TechQuest content. */
(function () {
  const TL = window.TQ_L, UIC = window.UIC;
  const X = {
    readyH: TL('Exam readiness|Prontidão para a prova|Preparación para el examen'),
    readyI: TL('How ready you are for each exam, from your answers, your lessons and your practice exams. Weakest topics first.|Quão pronto você está para cada prova, a partir das suas respostas, lições e simulados. Os temas mais fracos primeiro.|Qué tan preparado estás para cada examen, según tus respuestas, tus lecciones y tus exámenes de práctica. Los temas más débiles primero.'),
    exam: TL('Exam|Prova|Examen'), ready: TL('ready|pronto|preparado'),
    lv: [TL('Just starting: learn the lessons first.|Começando: estude as lições primeiro.|Empezando: estudia las lecciones primero.'), TL('Building up: keep practicing the weak topics.|Evoluindo: continue treinando os temas fracos.|Avanzando: sigue practicando los temas débiles.'), TL('Almost ready: take full practice exams.|Quase pronto: faça simulados completos.|Casi listo: haz exámenes de práctica completos.'), TL('Ready: consider booking the exam.|Pronto: pense em agendar a prova.|Listo: considera reservar el examen.')],
    noExam: TL('Take a practice exam to confirm this number; until then it is capped at 85%.|Faça um simulado para confirmar este número; até lá ele fica limitado a 85%.|Haz un examen de práctica para confirmar este número; hasta entonces está limitado al 85%.'),
    how: TL('How it is calculated: 50% your accuracy in each topic (weighted like the exam), 25% lessons finished, 25% your last practice exams. A TechQuest estimate, not an official prediction.|Como é calculado: 50% seus acertos em cada tema (com o peso da prova), 25% lições concluídas, 25% seus últimos simulados. Uma estimativa do TechQuest, não uma previsão oficial.|Cómo se calcula: 50% tus aciertos en cada tema (con el peso del examen), 25% lecciones terminadas, 25% tus últimos exámenes de práctica. Una estimación de TechQuest, no una predicción oficial.'),
    weight: TL('of the exam|da prova|del examen'), acc: TL('accuracy|acertos|aciertos'), from: TL('from|em|en'), answers: TL('answers|respostas|respuestas'), lessons: TL('lessons|lições|lecciones'), noAns: TL('no answers yet|sem respostas ainda|sin respuestas aún'),
    drill: TL('Practice 10 questions|Treinar 10 questões|Practicar 10 preguntas'), lesson: TL('Next lesson|Próxima lição|Siguiente lección'), takeExam: TL('Timed practice exam|Simulado cronometrado|Examen de práctica cronometrado'),
    lastEx: TL('Last practice exams|Últimos simulados|Últimos exámenes de práctica'), pass: TL('pass|aprovação|aprobación'),
    q: TL('Question|Questão|Pregunta'), of: TL('of|de|de'), check: TL('Check|Verificar|Comprobar'), next: TL('Next|Próxima|Siguiente'), done: TL('Done|Concluir|Terminar'), right: TL('Correct!|Correto!|¡Correcto!'), wrong: TL('Not quite.|Quase.|Casi.'),
    score: TL('Score|Pontuação|Puntuación'), back: TL('Back|Voltar|Volver'), again: TL('Play again|Jogar de novo|Jugar de nuevo'), none: TL('No questions for this topic yet.|Ainda não há questões para este tema.|Aún no hay preguntas para este tema.'),
    duelH: TL('Beat the Bot|Vença o Robô|Vence al Robot'),
    duelI: TL('A 7-question duel against a bot that plays at your level. Answer right and fast to score. Win to raise your rating; the bot gets better as you do.|Um duelo de 7 questões contra um robô do seu nível. Acerte rápido para pontuar. Vença para subir seu rating; o robô melhora junto com você.|Un duelo de 7 preguntas contra un robot de tu nivel. Acierta rápido para sumar puntos. Gana para subir tu rating; el robot mejora contigo.'),
    rating: TL('Your rating|Seu rating|Tu rating'), start: TL('Start duel|Começar duelo|Empezar duelo'), you: TL('You|Você|Tú'), bot: TL('Bot|Robô|Robot'),
    thinking: TL('is thinking…|está pensando…|está pensando…'), answered: TL('answered|respondeu|respondió'), botRight: TL('got it right|acertou|acertó'), botWrong: TL('got it wrong|errou|falló'),
    win: TL('You win!|Você venceu!|¡Ganaste!'), lose: TL('The bot wins this time.|O robô venceu desta vez.|El robot gana esta vez.'), draw: TL('A draw!|Empate!|¡Empate!'), record: TL('Wins, draws, losses|Vitórias, empates, derrotas|Victorias, empates, derrotas'),
    time: TL('Time|Tempo|Tiempo'),
    pbqH: TL('Hands-on tasks|Tarefas práticas|Tareas prácticas'),
    pbqI: TL('Exam-style tasks like the simulations in CompTIA exams: drag items into place, put steps in order and set up a device. Drag with your finger or mouse, or tap an item and then tap where it goes.|Tarefas no estilo das simulações das provas CompTIA: arraste itens para o lugar, ponha passos em ordem e configure um aparelho. Arraste com o dedo ou o mouse, ou toque num item e depois no lugar dele.|Tareas al estilo de las simulaciones de los exámenes CompTIA: arrastra elementos a su lugar, ordena pasos y configura un dispositivo. Arrastra con el dedo o el ratón, o toca un elemento y luego donde va.'),
    best: TL('Best|Melhor|Mejor'), reset: TL('Start over|Recomeçar|Empezar de nuevo'), all: TL('All exams|Todas as provas|Todos los exámenes'),
    placed: TL('Tap where it goes|Toque onde ele vai|Toca dónde va'), up: TL('Move up|Subir|Subir'), down: TL('Move down|Descer|Bajar'),
    perfect: TL('Perfect! Every answer is right.|Perfeito! Todas as respostas estão certas.|¡Perfecto! Todas las respuestas son correctas.'), some: TL('Green is right, red needs another look. Read why, then try again.|Verde está certo, vermelho precisa de outra olhada. Leia o porquê e tente de novo.|El verde está bien, el rojo necesita otra mirada. Lee por qué e inténtalo de nuevo.'),
    why: TL('Why|Por quê|Por qué'), pick: TL('Choose…|Escolha…|Elige…'), fill: TL('Place every item before checking.|Coloque todos os itens antes de verificar.|Coloca todos los elementos antes de comprobar.'),
  };
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const CM = () => window.CERTMAP || {};
  const exams = () => (V9.EXAMS || []).map(x => x[0]).filter(k => CM()[k]);
  const PASS = { c1: 675, c2: 700, n: 720 };
  const passOf = c => (CM()[c].pass || PASS[c] || 700), scaleOf = c => CM()[c].scale || [100, 900];
  const exName = (A, c) => CM()[c].name + (CM()[c].code ? ' (' + CM()[c].code + ')' : '');
  const defEx = A => { const S = A.S; const ex = (S.exams || []).slice(-1)[0]; return S.v19ex && CM()[S.v19ex] ? S.v19ex : ex && CM()[ex.c] ? ex.c : 'c1'; };
  const exSelect = (A, cur, cls) => `<label class="v19-sel">${A.t(X.exam)} <select class="${cls}">${exams().map(k => `<option value="${k}" ${k === cur ? 'selected' : ''}>${A.esc(exName(A, k))}</option>`).join('')}</select></label>`;
  const isDone = (A, id) => !!(A.S.done[id] && A.S.done[id].passed);

  // questions for one exam (optionally one domain): the exam bank plus lesson quizzes tagged with that domain
  function pool(A, ex, dom) {
    const out = [], seen = new Set();
    (V9DATA.BANK || []).forEach(q => { const [e, n] = q.dom.split(':'); if (e === ex && (!dom || +n === dom) && !seen.has(q)) { seen.add(q); out.push(q); } });
    A.MODS.forEach(x => V9.domainsOf(x.m.id).forEach(k => { const [e, n] = k.split(':'); if (e !== ex || (dom && +n !== dom)) return; (x.m.quiz || []).forEach(q => { if (q && q.o && q.o.length > 1 && !seen.has(q)) { seen.add(q); out.push(q); } }); }));
    return out;
  }

  // ---------- readiness
  function readiness(A, ex) {
    const C = V9.covData(A); const D = CM()[ex].d; let wSum = 0, accW = 0, lesW = 0; const doms = [];
    D.forEach((d, i) => { const o = C[ex + ':' + (i + 1)] || { mods: [], r: 0, t: 0, qn: 0 }; const w = d[1];
      const nm = o.mods.length, nd = o.mods.filter(x => isDone(A, x.m.id)).length; const les = nm ? nd / nm : 0;
      const acc = o.t >= 5 ? o.r / o.t : null; const dom = acc === null ? les * 0.6 : 0.65 * acc + 0.35 * les;
      wSum += w; accW += w * (acc === null ? les * 0.5 : acc); lesW += w * les;
      doms.push({ i: i + 1, name: d[0], w, acc, t: o.t, nm, nd, les, dom, mods: o.mods }); });
    const accP = wSum ? accW / wSum : 0, lesP = wSum ? lesW / wSum : 0;
    const mine = (A.S.exams || []).filter(e => e.c === ex && e.n >= 20).slice(-3); const [s0] = scaleOf(ex), ps = passOf(ex);
    const exP = mine.length ? mine.reduce((s, e) => s + Math.max(0, Math.min(1.15, (e.s - s0) / (ps - s0))), 0) / mine.length : null;
    let pct = exP === null ? Math.min(0.85, (0.5 * accP + 0.25 * lesP) / 0.75) : 0.5 * accP + 0.25 * lesP + 0.25 * Math.min(1, exP);
    pct = Math.round(Math.max(0, Math.min(1, pct)) * 100);
    return { pct, doms: doms.sort((a, b) => a.dom - b.dom), mine, ps };
  }
  const ring = (pct, col) => `<svg class="v19-ring" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="50" fill="none" stroke="rgba(100,116,139,.18)" stroke-width="12"/><circle cx="60" cy="60" r="50" fill="none" stroke="${col}" stroke-width="12" stroke-linecap="round" stroke-dasharray="${(pct / 100 * 314.2).toFixed(1)} 314.2" transform="rotate(-90 60 60)"/><text x="60" y="68" text-anchor="middle" font-size="26" font-weight="800" fill="currentColor">${pct}%</text></svg>`;
  const colOf = p => p >= 90 ? '#16A34A' : p >= 75 ? '#0EA5E9' : p >= 50 ? '#F59E0B' : '#EF4444';
  function readyView($app, A) {
    const ex = defEx(A); const R = readiness(A, ex); const t = A.t, esc = A.esc; const lv = R.pct >= 90 ? 3 : R.pct >= 75 ? 2 : R.pct >= 50 ? 1 : 0;
    $app.innerHTML = `<div class="crumb"><button data-go="coverage">${UIC('target', 14)} ${t(TL('Exams|Provas|Exámenes'))}</button></div>
      <h1 class="v19-h">${UIC('target', 26)} ${t(X.readyH)}</h1><p class="muted">${t(X.readyI)}</p>
      <div class="panel v19-top">${exSelect(A, ex, 'v19-ex')}<div class="v19-score">${ring(R.pct, colOf(R.pct))}<div><b class="v19-big">${R.pct}% ${t(X.ready)}</b><p>${t(X.lv[lv])}</p>${R.mine.length ? `<p class="muted small">${t(X.lastEx)}: ${R.mine.map(e => e.s).join(' · ')} (${t(X.pass)} ${R.ps})</p>` : `<p class="muted small">${t(X.noExam)}</p>`}
        <div class="row"><button class="btn small" data-go="coverage">${UIC('clock', 15)} ${t(X.takeExam)}</button><button class="btn small ghost" data-go="duel">${UIC('swords', 15)} ${t(X.duelH)}</button></div></div></div></div>
      <div class="v19-doms">${R.doms.map(d => { const p = Math.round(d.dom * 100); const nx = d.mods.find(x => !isDone(A, x.m.id)) || d.mods[0];
        return `<div class="panel v19-dom"><div class="v19-dh"><b>${d.i}. ${esc(t(d.name))}</b><small>${d.w}% ${t(X.weight)}</small></div><div class="v19-bar"><i style="width:${p}%;background:${colOf(p)}"></i></div>
        <p class="small muted">${d.acc === null ? t(X.noAns) : `${Math.round(d.acc * 100)}% ${t(X.acc)} ${t(X.from)} ${d.t} ${t(X.answers)}`} · ${d.nd}/${d.nm} ${t(X.lessons)}</p>
        <div class="row"><button class="btn small v19-drill" data-d="${d.i}">${UIC('quiz', 15)} ${t(X.drill)}</button>${nx ? `<button class="btn small ghost" data-go="m-${nx.m.id}">${UIC('book', 15)} ${t(X.lesson)}</button>` : ''}</div></div>`; }).join('')}</div>
      <p class="muted small">${t(X.how)}</p>`;
    $app.querySelector('.v19-ex').onchange = e => { A.S.v19ex = e.target.value; A.save(); readyView($app, A); A.bindGo($app); };
    $app.querySelectorAll('.v19-drill').forEach(b => b.onclick = () => drill($app, A, ex, +b.dataset.d));
  }
  function drill($app, A, ex, dom) {
    const t = A.t, esc = A.esc; const qs = shuffle(pool(A, ex, dom)).slice(0, 10); let i = 0, score = 0;
    const name = t(CM()[ex].d[dom - 1][0]);
    if (!qs.length) { $app.innerHTML = `<div class="panel"><p>${t(X.none)}</p><button class="btn" data-go="ready">${t(X.back)}</button></div>`; A.bindGo($app); return; }
    const draw = () => {
      const q = qs[i]; const ord = shuffle(q.o.map((_, k) => k));
      $app.innerHTML = `<div class="crumb"><button data-go="ready">${UIC('target', 14)} ${t(X.readyH)}</button></div><h2>${esc(name)}</h2>
        <div class="quiz"><div class="qtop"><span>${t(X.q)} ${i + 1} ${t(X.of)} ${qs.length}</span><span>${t(X.score)}: ${score}</span></div><div class="q">${t(q.q)}</div>
        <div class="opts">${ord.map((k, n) => `<button data-k="${k}"><span class="L">${'ABCDEF'[n]}</span><span>${t(q.o[k])}</span></button>`).join('')}</div><div class="v19-fb"></div></div>`;
      A.bindGo($app);
      $app.querySelectorAll('.opts button').forEach(b => b.onclick = () => {
        const k = +b.dataset.k, ok = k === q.a; if (ok) score++; V9.qhook(A, q, ok); A.play(ok ? 'ok' : 'bad');
        $app.querySelectorAll('.opts button').forEach(x => { x.disabled = true; if (+x.dataset.k === q.a) x.classList.add('good'); else if (x === b) x.classList.add('bad'); });
        const why = q.why ? q.why[k] : q.e; const last = i === qs.length - 1;
        $app.querySelector('.v19-fb').innerHTML = `<div class="fb ${ok ? 'good' : 'bad'}"><b>${t(ok ? X.right : X.wrong)}</b> ${why ? t(why) : q.e ? t(q.e) : ''}</div><p><button class="btn v19-nx">${t(last ? X.done : X.next)} →</button></p>`;
        const nx = $app.querySelector('.v19-nx'); try { nx.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch (e) {} nx.onclick = () => { if (last) { A.addXP(score * 2); readyView($app, A); A.bindGo($app); } else { i++; draw(); } };
      });
    };
    draw();
  }

  // ---------- Beat the Bot
  const BOTS = ['Bit', 'Byte', 'Pixel', 'Kernel', 'Cache', 'Ping', 'Router', 'Patch'];
  const BOTFACE = ['robot', 'alien', 'ghost', 'dino', 'cat', 'nerd', 'shades', 'party'];
  function duelView($app, A) {
    const t = A.t, S = A.S; const ex = defEx(A); S.duel = S.duel || {}; const me = S.duel[ex] || { r: 1000, w: 0, d: 0, l: 0 };
    $app.innerHTML = `<div class="crumb"><button data-go="coverage">${UIC('target', 14)} ${t(TL('Exams|Provas|Exámenes'))}</button></div>
      <h1 class="v19-h">${UIC('swords', 26)} ${t(X.duelH)}</h1><p class="muted">${t(X.duelI)}</p>
      <div class="panel">${exSelect(A, ex, 'v19-ex')}<div class="v19-score"><div class="v19-rate"><small>${t(X.rating)}</small><b>${Math.round(me.r)}</b></div><div><p class="small muted">${t(X.record)}: ${me.w} · ${me.d} · ${me.l}</p><button class="btn v19-go">${UIC('play', 16)} ${t(X.start)}</button></div></div></div>
      <div class="row"><button class="btn small ghost" data-go="ready">${UIC('target', 15)} ${t(X.readyH)}</button><button class="btn small ghost" data-go="pbq">${UIC('lab', 15)} ${t(X.pbqH)}</button></div>`;
    $app.querySelector('.v19-ex').onchange = e => { S.v19ex = e.target.value; A.save(); duelView($app, A); A.bindGo($app); };
    $app.querySelector('.v19-go').onclick = () => duel($app, A, ex);
  }
  function duel($app, A, ex) {
    const t = A.t, esc = A.esc, S = A.S; const me = S.duel[ex] || (S.duel[ex] = { r: 1000, w: 0, d: 0, l: 0 });
    const P = pool(A, ex); if (P.length < 7) { $app.innerHTML = `<div class="panel"><p>${t(X.none)}</p><button class="btn" data-go="duel">${t(X.back)}</button></div>`; A.bindGo($app); return; }
    const k = Math.floor(Math.random() * BOTS.length); const botR = Math.max(600, me.r + Math.round(Math.random() * 250 - 100)); const botName = BOTS[k]; const botAv = UIC.avKeys[(k * 5) % 12] + ':' + BOTFACE[k];
    const pBot = lv => Math.max(0.3, Math.min(0.95, 0.55 + (botR - 1000) / 900 - ((lv || 2) - 2) * 0.08));
    const qs = shuffle(P).slice(0, 7); let i = 0, my = 0, bt = 0, timer = 0, botT = 0; const LIMIT = 20;
    const stop = () => { clearInterval(timer); clearTimeout(botT); };
    const head = () => `<div class="v19-vs"><div>${UIC.avatar(S.avatar, S.name, 44)}<b>${esc(S.name || t(X.you))}</b><span class="v19-pts">${my}</span></div><span class="v19-vsx">VS</span><div>${UIC.avatar(botAv, botName, 44)}<b>${botName} · ${botR}</b><span class="v19-pts">${bt}</span></div></div>`;
    const draw = () => {
      if (!$app.isConnected) return stop();
      const q = qs[i]; const ord = shuffle(q.o.map((_, n) => n)); const t0 = Date.now(); let mine = null, botAns = null, botAt = 0;
      const willRight = Math.random() < pBot(q.lv); const botDelay = 3500 + Math.random() * 11000;
      $app.innerHTML = `${head()}<div class="quiz"><div class="qtop"><span>${t(X.q)} ${i + 1} ${t(X.of)} ${qs.length}</span><span class="v19-clock">${LIMIT}s</span></div><div class="v19-tbar"><i></i></div><div class="q">${t(q.q)}</div>
        <div class="opts">${ord.map((n, j) => `<button data-k="${n}"><span class="L">${'ABCDEF'[j]}</span><span>${t(q.o[n])}</span></button>`).join('')}</div><p class="v19-botst muted">${botName} ${t(X.thinking)}</p><div class="v19-fb"></div></div>`;
      const bar = $app.querySelector('.v19-tbar i'), clk = $app.querySelector('.v19-clock');
      const finishQ = () => { stop(); const ok = mine === q.a; const botOk = botAns === q.a;
        const pts = (ok ? 100 + Math.round(50 * Math.max(0, 1 - (mine === null ? 1 : (mineAt - t0) / 1000 / LIMIT))) : 0); const bpts = botOk ? 100 + Math.round(50 * Math.max(0, 1 - (botAt - t0) / 1000 / LIMIT)) : 0; my += pts; bt += bpts;
        if (mine !== null) V9.qhook(A, q, ok);
        $app.querySelectorAll('.opts button').forEach(x => { x.disabled = true; if (+x.dataset.k === q.a) x.classList.add('good'); else if (+x.dataset.k === mine) x.classList.add('bad'); });
        $app.querySelector('.v19-botst').textContent = `${botName} ${botAns === null ? '—' : t(botOk ? X.botRight : X.botWrong)} (+${bpts})`;
        $app.querySelectorAll('.v19-pts')[0].textContent = my; $app.querySelectorAll('.v19-pts')[1].textContent = bt;
        const last = i === qs.length - 1;
        $app.querySelector('.v19-fb').innerHTML = `<div class="fb ${ok ? 'good' : 'bad'}"><b>${t(ok ? X.right : X.wrong)} +${pts}</b> ${q.e ? t(q.e) : ''}</div><p><button class="btn v19-nx">${t(last ? X.done : X.next)} →</button></p>`;
        const nx = $app.querySelector('.v19-nx'); try { nx.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch (e) {} nx.onclick = () => { if (last) end(); else { i++; draw(); } };
      };
      let mineAt = 0;
      $app.querySelectorAll('.opts button').forEach(b => b.onclick = () => { if (mine !== null) return; mine = +b.dataset.k; mineAt = Date.now(); A.play('click'); b.classList.add('picked'); $app.querySelectorAll('.opts button').forEach(x => x.disabled = true); if (botAns !== null) finishQ(); else { clearTimeout(botT); botT = setTimeout(botGo, Math.min(1800, Math.max(300, botDelay - (Date.now() - t0)))); } });
      const botGo = () => { if (!$app.isConnected || botAns !== null) return; const wrongs = q.o.map((_, n) => n).filter(n => n !== q.a); botAns = willRight ? q.a : wrongs[Math.floor(Math.random() * wrongs.length)]; botAt = Date.now(); $app.querySelector('.v19-botst').textContent = `${botName} ${t(X.answered)}!`; if (mine !== null) finishQ(); };
      botT = setTimeout(botGo, botDelay);
      timer = setInterval(() => { if (!$app.isConnected) return stop(); const left = LIMIT - (Date.now() - t0) / 1000; bar.style.width = Math.max(0, left / LIMIT * 100) + '%'; clk.textContent = Math.max(0, Math.ceil(left)) + 's'; if (left <= 0) { if (botAns === null) botGo(); if (mine === null) { mineAt = Date.now(); } finishQ(); } }, 200);
    };
    const end = () => { stop(); const res = my > bt ? 1 : my === bt ? 0.5 : 0; const E = 1 / (1 + Math.pow(10, (botR - me.r) / 400)); const d = Math.round(32 * (res - E)); me.r = Math.max(100, me.r + d); if (res === 1) me.w++; else if (res === 0.5) me.d++; else me.l++; A.save(); if (res === 1) { A.play('win'); FX.confetti && FX.confetti(100); A.addXP(25); } else A.play(res ? 'ok' : 'bad');
      $app.innerHTML = `${head()}<div class="panel v19-end"><h2>${t(res === 1 ? X.win : res ? X.draw : X.lose)}</h2><p>${t(X.rating)}: <b>${Math.round(me.r)}</b> (${d >= 0 ? '+' : ''}${d})</p><div class="row"><button class="btn v19-again">${UIC('swords', 16)} ${t(X.again)}</button><button class="btn ghost" data-go="ready">${UIC('target', 16)} ${t(X.readyH)}</button></div></div>`;
      A.bindGo($app); $app.querySelector('.v19-again').onclick = () => duel($app, A, ex); };
    draw();
  }

  // ---------- hands-on (performance-based) tasks
  // kinds: match (each item to one slot), order (put steps in order), bucket (items into groups), config (pick a value for each setting)
  const PB = [
    { id: 'ports', ex: 'c1', kind: 'match', t: 'Match each protocol to its default port|Ligue cada protocolo à sua porta padrão|Une cada protocolo con su puerto predeterminado',
      slots: ['22 (TCP)', '25 (TCP)', '53 (UDP/TCP)', '67/68 (UDP)', '80 (TCP)', '443 (TCP)', '445 (TCP)', '3389 (TCP)'], items: ['SSH', 'SMTP', 'DNS', 'DHCP', 'HTTP', 'HTTPS', 'SMB', 'RDP'],
      why: 'SSH 22, SMTP 25, DNS 53, DHCP 67 (server) and 68 (client), HTTP 80, HTTPS 443, SMB 445, RDP 3389.|SSH 22, SMTP 25, DNS 53, DHCP 67 (servidor) e 68 (cliente), HTTP 80, HTTPS 443, SMB 445, RDP 3389.|SSH 22, SMTP 25, DNS 53, DHCP 67 (servidor) y 68 (cliente), HTTP 80, HTTPS 443, SMB 445, RDP 3389.' },
    { id: 'trouble', ex: 'c1', kind: 'order', t: 'Put the troubleshooting method in order|Coloque o método de solução de problemas em ordem|Ordena el método de solución de problemas',
      items: ['Identify the problem: question the user, note changes, back up data|Identifique o problema: pergunte ao usuário, veja o que mudou, faça backup|Identifica el problema: pregunta al usuario, revisa qué cambió, haz copia de seguridad', 'Form a theory of the likely cause, starting with the obvious|Forme uma teoria da causa provável, começando pelo óbvio|Forma una teoría de la causa probable, empezando por lo obvio', 'Test the theory; if it fails, form a new one or escalate|Teste a teoria; se falhar, crie outra ou escale|Prueba la teoría; si falla, forma otra o escala', 'Plan the fix, then carry it out|Planeje a correção e execute|Planifica la solución y aplícala', 'Verify everything works and prevent a repeat|Verifique se tudo funciona e evite que se repita|Verifica que todo funcione y evita que se repita', 'Document what you found, did and the result|Documente o que encontrou, fez e o resultado|Documenta lo que encontraste, hiciste y el resultado'],
      why: 'Diagnose before fixing, test before acting, confirm the whole system works, and always document at the end so the next technician benefits.|Diagnostique antes de corrigir, teste antes de agir, confirme que o sistema todo funciona e sempre documente no fim para o próximo técnico.|Diagnostica antes de corregir, prueba antes de actuar, confirma que todo el sistema funciona y documenta siempre al final para el próximo técnico.' },
    { id: 'raid', ex: 'c1', kind: 'match', t: 'Match each RAID level to its description|Ligue cada nível de RAID à descrição|Une cada nivel de RAID con su descripción',
      slots: ['RAID 0', 'RAID 1', 'RAID 5', 'RAID 6', 'RAID 10'], items: ['Striping, no redundancy: fastest, one failed disk loses everything|Striping sem redundância: mais rápido, um disco com falha perde tudo|Striping sin redundancia: el más rápido, un disco fallido lo pierde todo', 'Mirroring: two copies of the same data|Espelhamento: duas cópias dos mesmos dados|Espejo: dos copias de los mismos datos', 'Striping with parity: survives one failed disk, needs at least 3|Striping com paridade: aguenta um disco com falha, precisa de 3 ou mais|Striping con paridad: soporta un disco fallido, necesita al menos 3', 'Double parity: survives two failed disks, needs at least 4|Paridade dupla: aguenta dois discos com falha, precisa de 4 ou mais|Paridad doble: soporta dos discos fallidos, necesita al menos 4', 'A stripe of mirrors: fast and redundant, needs at least 4|Striping de espelhos: rápido e redundante, precisa de 4 ou mais|Striping de espejos: rápido y redundante, necesita al menos 4'],
      why: 'RAID 0 is not a backup and not redundant. RAID 5 and 6 trade some capacity for parity; RAID 10 uses half the raw capacity.|RAID 0 não é backup nem redundância. RAID 5 e 6 trocam capacidade por paridade; RAID 10 usa metade da capacidade bruta.|RAID 0 no es copia de seguridad ni redundancia. RAID 5 y 6 cambian capacidad por paridad; RAID 10 usa la mitad de la capacidad bruta.' },
    { id: 'cables', ex: 'c1', kind: 'match', t: 'Choose the right cable for each job|Escolha o cabo certo para cada tarefa|Elige el cable correcto para cada tarea',
      slots: ['A PC to a switch 80 m away|Um PC a um switch a 80 m|Un PC a un switch a 80 m', 'Two buildings 2 km apart|Dois prédios a 2 km|Dos edificios a 2 km', 'Cable modem to the ISP wall outlet|Modem a cabo até a tomada do provedor|Módem de cable a la toma del proveedor', 'Laptop to a switch console port|Notebook à porta de console do switch|Portátil al puerto de consola del switch', 'A 4K monitor at 144 Hz|Um monitor 4K a 144 Hz|Un monitor 4K a 144 Hz'],
      items: ['Cat 6 twisted pair with RJ45|Par trançado Cat 6 com RJ45|Par trenzado Cat 6 con RJ45', 'Single-mode fiber|Fibra monomodo|Fibra monomodo', 'Coaxial with an F connector|Coaxial com conector F|Coaxial con conector F', 'USB-to-RJ45 console (rollover) cable|Cabo de console USB-RJ45 (rollover)|Cable de consola USB a RJ45 (rollover)', 'DisplayPort 1.4 or HDMI 2.1|DisplayPort 1.4 ou HDMI 2.1|DisplayPort 1.4 o HDMI 2.1'],
      why: 'Copper Ethernet reaches 100 m; kilometers need single-mode fiber; cable internet uses coax with F connectors; switch consoles use rollover or USB console cables; high refresh 4K needs DisplayPort 1.4 or HDMI 2.1.|Ethernet de cobre chega a 100 m; quilômetros pedem fibra monomodo; internet a cabo usa coaxial com conector F; consoles de switch usam cabo rollover ou USB; 4K com alta taxa precisa de DisplayPort 1.4 ou HDMI 2.1.|El Ethernet de cobre llega a 100 m; los kilómetros piden fibra monomodo; el internet por cable usa coaxial con conector F; las consolas de switch usan cable rollover o USB; el 4K de alta frecuencia necesita DisplayPort 1.4 o HDMI 2.1.' },
    { id: 'soho', ex: 'c2', kind: 'config', t: 'Secure a new small-office wireless router|Proteja um roteador sem fio novo de escritório|Asegura un router inalámbrico nuevo de oficina',
      settings: [['Wireless security|Segurança sem fio|Seguridad inalámbrica', ['WEP', 'WPA2-Personal (TKIP)', 'WPA3-Personal'], 2], ['Admin password|Senha de administrador|Contraseña de administrador', ['Keep the default "admin"|Manter o padrão "admin"|Mantener el predeterminado "admin"', 'A long, unique password|Uma senha longa e única|Una contraseña larga y única'], 1], ['WPS (push-button setup)|WPS (botão de configuração)|WPS (botón de configuración)', ['Enabled|Ativado|Activado', 'Disabled|Desativado|Desactivado'], 1], ['Remote management from the internet|Gerenciamento remoto pela internet|Administración remota desde internet', ['Enabled|Ativado|Activado', 'Disabled|Desativado|Desactivado'], 1], ['Firmware|Firmware|Firmware', ['Leave as shipped|Deixar como veio|Dejar como vino', 'Update to the latest version|Atualizar para a versão mais nova|Actualizar a la última versión'], 1], ['Visitors|Visitantes|Visitantes', ['Share the staff network|Usar a rede da equipe|Usar la red del personal', 'A separate, isolated guest network|Uma rede de convidados separada e isolada|Una red de invitados separada y aislada'], 1]],
      why: 'Use WPA3, replace default credentials, turn off WPS and remote management, patch the firmware and keep guests off the staff network.|Use WPA3, troque as credenciais padrão, desligue o WPS e o gerenciamento remoto, atualize o firmware e mantenha visitantes fora da rede da equipe.|Usa WPA3, cambia las credenciales predeterminadas, desactiva WPS y la administración remota, actualiza el firmware y deja a los invitados fuera de la red del personal.' },
    { id: 'cmds', ex: 'c2', kind: 'match', t: 'Match each Windows command to what it does|Ligue cada comando do Windows ao que ele faz|Une cada comando de Windows con lo que hace',
      slots: ['ipconfig /all', 'tracert', 'nslookup', 'netstat -an', 'sfc /scannow', 'chkdsk /f', 'gpupdate /force'],
      items: ['Show IP, DNS servers and MAC address|Mostra IP, servidores DNS e endereço MAC|Muestra IP, servidores DNS y dirección MAC', 'Show each router hop to a destination|Mostra cada salto até um destino|Muestra cada salto hasta un destino', 'Ask a DNS server to resolve a name|Pede a um servidor DNS para resolver um nome|Pide a un servidor DNS que resuelva un nombre', 'List connections and listening ports|Lista conexões e portas em escuta|Lista conexiones y puertos a la escucha', 'Check and repair protected system files|Verifica e repara arquivos protegidos do sistema|Comprueba y repara archivos protegidos del sistema', 'Find and fix file system errors on a disk|Encontra e corrige erros do sistema de arquivos|Busca y corrige errores del sistema de archivos', 'Apply Group Policy again right now|Aplica a Política de Grupo de novo agora|Vuelve a aplicar la directiva de grupo ahora'],
      why: 'These are among the most-used Windows command-line tools on the help desk.|Estes estão entre os comandos do Windows mais usados no suporte.|Estos están entre los comandos de Windows más usados en soporte.' },
    { id: 'subnet', ex: 'n', kind: 'match', t: 'Subnet 192.168.10.0/26: match each value|Sub-rede 192.168.10.0/26: ligue cada valor|Subred 192.168.10.0/26: une cada valor',
      slots: ['Network address|Endereço de rede|Dirección de red', 'First usable host|Primeiro host utilizável|Primer host utilizable', 'Last usable host|Último host utilizável|Último host utilizable', 'Broadcast address|Endereço de broadcast|Dirección de broadcast', 'Subnet mask|Máscara de sub-rede|Máscara de subred', 'Usable hosts|Hosts utilizáveis|Hosts utilizables'],
      items: ['192.168.10.0', '192.168.10.1', '192.168.10.62', '192.168.10.63', '255.255.255.192', '62'],
      why: '/26 leaves 6 host bits: 2^6 = 64 addresses, minus the network and broadcast addresses = 62 hosts. The mask is 255.255.255.192.|/26 deixa 6 bits de host: 2^6 = 64 endereços, menos rede e broadcast = 62 hosts. A máscara é 255.255.255.192.|/26 deja 6 bits de host: 2^6 = 64 direcciones, menos red y broadcast = 62 hosts. La máscara es 255.255.255.192.' },
    { id: 'zones', ex: 'n', kind: 'bucket', t: 'Place each system in the right network zone|Coloque cada sistema na zona de rede certa|Coloca cada sistema en la zona de red correcta',
      buckets: ['Internet|Internet|Internet', 'Screened subnet (DMZ)|Sub-rede filtrada (DMZ)|Subred filtrada (DMZ)', 'Internal network|Rede interna|Red interna'],
      items: [['Customer on home Wi-Fi|Cliente no Wi-Fi de casa|Cliente en el Wi-Fi de casa', 0], ['Public web server|Servidor web público|Servidor web público', 1], ['Mail relay for incoming email|Relay de e-mail de entrada|Relé de correo entrante', 1], ['Database with customer records|Banco de dados com clientes|Base de datos de clientes', 2], ['File server|Servidor de arquivos|Servidor de archivos', 2], ['Staff PCs|PCs da equipe|PCs del personal', 2]],
      why: 'Systems the public must reach go in the screened subnet; sensitive data and staff devices stay inside, behind a second firewall layer.|Sistemas que o público precisa acessar ficam na sub-rede filtrada; dados sensíveis e aparelhos da equipe ficam dentro, atrás de outra camada de firewall.|Los sistemas a los que accede el público van en la subred filtrada; los datos sensibles y los equipos del personal quedan dentro, detrás de otra capa de firewall.' },
    { id: 'ir', ex: 'sec', kind: 'order', t: 'Put the incident response process in order|Coloque a resposta a incidentes em ordem|Ordena el proceso de respuesta a incidentes',
      items: ['Preparation|Preparação|Preparación', 'Detection|Detecção|Detección', 'Analysis|Análise|Análisis', 'Containment|Contenção|Contención', 'Eradication|Erradicação|Erradicación', 'Recovery|Recuperação|Recuperación', 'Lessons learned|Lições aprendidas|Lecciones aprendidas'],
      why: 'Prepare before anything happens; confirm and understand the incident; stop it spreading; remove the cause; restore service; then improve.|Prepare-se antes; confirme e entenda o incidente; impeça que se espalhe; remova a causa; restaure o serviço; depois melhore.|Prepárate antes; confirma y entiende el incidente; evita que se propague; elimina la causa; restaura el servicio; luego mejora.' },
    { id: 'attacks', ex: 'sec', kind: 'bucket', t: 'Sort the threats into the right group|Separe as ameaças no grupo certo|Clasifica las amenazas en el grupo correcto',
      buckets: ['Social engineering|Engenharia social|Ingeniería social', 'Malware|Malware|Malware', 'Network attack|Ataque de rede|Ataque de red'],
      items: [['Phishing email|E-mail de phishing|Correo de phishing', 0], ['Tailgating through a door|Entrar de carona por uma porta|Colarse por una puerta', 0], ['Vishing (voice call)|Vishing (ligação)|Vishing (llamada)', 0], ['Ransomware|Ransomware|Ransomware', 1], ['Trojan|Cavalo de Troia|Troyano', 1], ['Rootkit|Rootkit|Rootkit', 1], ['DDoS flood|Inundação DDoS|Inundación DDoS', 2], ['On-path (man-in-the-middle)|On-path (intermediário)|On-path (intermediario)', 2], ['DNS poisoning|Envenenamento de DNS|Envenenamiento de DNS', 2]],
      why: 'Social engineering tricks people; malware is harmful software; network attacks target traffic and services.|Engenharia social engana pessoas; malware é software nocivo; ataques de rede miram tráfego e serviços.|La ingeniería social engaña a personas; el malware es software dañino; los ataques de red apuntan al tráfico y los servicios.' },
    { id: 'boot', ex: 'lnx', kind: 'order', t: 'Put the Linux boot process in order|Coloque a inicialização do Linux em ordem|Ordena el arranque de Linux',
      items: ['Firmware (UEFI) runs its power-on self-test|O firmware (UEFI) faz o autoteste|El firmware (UEFI) hace la autoprueba', 'The firmware starts the boot loader (GRUB)|O firmware inicia o carregador (GRUB)|El firmware inicia el cargador (GRUB)', 'GRUB loads the kernel and the initramfs|O GRUB carrega o kernel e o initramfs|GRUB carga el kernel y el initramfs', 'The kernel starts and mounts the root file system|O kernel inicia e monta o sistema de arquivos raiz|El kernel arranca y monta el sistema de archivos raíz', 'systemd (PID 1) starts the services|O systemd (PID 1) inicia os serviços|systemd (PID 1) inicia los servicios', 'The login prompt or desktop appears|Aparece o login ou a área de trabalho|Aparece el inicio de sesión o el escritorio'],
      why: 'Firmware, boot loader, kernel, init system, then the user session. Knowing the order tells you where a boot failure happens.|Firmware, carregador, kernel, sistema de init e a sessão do usuário. Saber a ordem mostra onde a falha acontece.|Firmware, cargador, kernel, sistema de init y la sesión del usuario. Conocer el orden indica dónde ocurre la falla.' },
    { id: 'cloud', ex: 'cld', kind: 'bucket', t: 'Sort each service into its cloud model|Separe cada serviço no seu modelo de nuvem|Clasifica cada servicio en su modelo de nube',
      buckets: ['IaaS', 'PaaS', 'SaaS'],
      items: [['Virtual machines you patch yourself|Máquinas virtuais que você mesmo atualiza|Máquinas virtuales que tú actualizas', 0], ['Virtual networks and disks|Redes e discos virtuais|Redes y discos virtuales', 0], ['Managed database service|Banco de dados gerenciado|Base de datos administrada', 1], ['App hosting: upload code, the provider runs it|Hospedagem de apps: envie o código e o provedor roda|Alojamiento de apps: sube el código y el proveedor lo ejecuta', 1], ['Web email for the whole company|E-mail web para a empresa toda|Correo web para toda la empresa', 2], ['Online CRM used in the browser|CRM online usado no navegador|CRM en línea usado en el navegador', 2]],
      why: 'IaaS gives you raw infrastructure; PaaS runs your code on a managed platform; SaaS is a finished application.|IaaS entrega infraestrutura bruta; PaaS roda seu código numa plataforma gerenciada; SaaS é um aplicativo pronto.|IaaS entrega infraestructura en bruto; PaaS ejecuta tu código en una plataforma administrada; SaaS es una aplicación terminada.' },
  ].map(p => Object.assign(p, { t: TL(p.t), why: TL(p.why) }));

  function pbqList($app, A) {
    const t = A.t, esc = A.esc, S = A.S; S.pbq = S.pbq || {}; const f = S.pbqF || '';
    const list = PB.filter(p => !f || p.ex === f); const exs = [...new Set(PB.map(p => p.ex))];
    $app.innerHTML = `<div class="crumb"><button data-go="coverage">${UIC('target', 14)} ${t(TL('Exams|Provas|Exámenes'))}</button></div>
      <h1 class="v19-h">${UIC('lab', 26)} ${t(X.pbqH)}</h1><p class="muted">${t(X.pbqI)}</p>
      <div class="row v19-chips"><button class="rd-opt ${!f ? 'on' : ''}" data-f="">${t(X.all)}</button>${exs.map(e => `<button class="rd-opt ${f === e ? 'on' : ''}" data-f="${e}">${esc(CM()[e] ? CM()[e].name.replace('CompTIA ', '') : e)}</button>`).join('')}</div>
      <div class="v19-grid">${list.map(p => { const b = S.pbq[p.id]; return `<button class="panel v19-card" data-go="pbq-${p.id}"><small>${esc(CM()[p.ex] ? CM()[p.ex].name : p.ex)}</small><b>${esc(t(p.t))}</b>${b !== undefined ? `<span class="v19-best ${b === 100 ? 'ok' : ''}">${t(X.best)}: ${b}%</span>` : ''}</button>`; }).join('')}</div>`;
    $app.querySelectorAll('[data-f]').forEach(b => b.onclick = () => { S.pbqF = b.dataset.f; A.save(); pbqList($app, A); A.bindGo($app); });
  }
  function pbqRun($app, A, id) {
    const p = PB.find(x => x.id === id); if (!p) return pbqList($app, A); const t = A.t, esc = A.esc, S = A.S;
    const L = s => t(TL(s));
    // state: place[slotIndex] = itemIndex (match/bucket) or order array
    const items = p.kind === 'bucket' ? p.items.map(x => x[0]) : (p.items || []);
    let order = shuffle(items.map((_, i) => i)), place = {}, sel = null, checked = null;
    const pool0 = shuffle(items.map((_, i) => i));
    const draw = () => {
      let body = '';
      if (p.kind === 'match') {
        const used = new Set(Object.values(place));
        body = `<div class="v19-pool" data-drop="pool">${pool0.filter(i => !used.has(i)).map(i => chip(i)).join('')}</div>
          <div class="v19-slots">${p.slots.map((s, k) => `<div class="v19-slot ${checked ? (place[k] === k ? 'ok' : 'bad') : ''}" data-drop="s${k}"><span class="v19-sl">${esc(L(s))}</span><span class="v19-sv">${place[k] !== undefined ? chip(place[k]) : `<i>${t(X.placed)}</i>`}</span></div>`).join('')}</div>`;
      } else if (p.kind === 'bucket') {
        const used = new Set(Object.keys(place).map(Number));
        body = `<div class="v19-pool" data-drop="pool">${pool0.filter(i => !used.has(i)).map(i => chip(i)).join('')}</div>
          <div class="v19-bks">${p.buckets.map((b, k) => `<div class="v19-bk" data-drop="b${k}"><b>${esc(L(b))}</b>${Object.keys(place).map(Number).filter(i => place[i] === k).map(i => chip(i, checked ? (p.items[i][1] === k ? 'ok' : 'bad') : '')).join('')}</div>`).join('')}</div>`;
      } else if (p.kind === 'order') {
        body = `<ol class="v19-ord">${order.map((i, k) => `<li class="${checked ? (i === k ? 'ok' : 'bad') : ''}" data-drop="o${k}">${chip(i)}<span class="v19-mv"><button class="rd-ib" data-up="${k}" aria-label="${esc(t(X.up))}" ${k ? '' : 'disabled'}>↑</button><button class="rd-ib" data-dn="${k}" aria-label="${esc(t(X.down))}" ${k < order.length - 1 ? '' : 'disabled'}>↓</button></span></li>`).join('')}</ol>`;
      } else if (p.kind === 'config') {
        body = `<div class="v19-cfg">${p.settings.map((st, k) => `<label class="v19-cf ${checked ? (+place[k] === st[2] ? 'ok' : 'bad') : ''}"><span>${esc(L(st[0]))}</span><select data-cf="${k}"><option value="">${t(X.pick)}</option>${st[1].map((o, j) => `<option value="${j}" ${String(place[k]) === String(j) ? 'selected' : ''}>${esc(L(o))}</option>`).join('')}</select></label>`).join('')}</div>`;
      }
      const sc = checked;
      $app.innerHTML = `<div class="crumb"><button data-go="pbq">${UIC('lab', 14)} ${t(X.pbqH)}</button></div>
        <p class="muted small">${esc(CM()[p.ex] ? CM()[p.ex].name : p.ex)}</p><h2>${esc(t(p.t))}</h2><div class="v19-task v19-${p.kind}">${body}</div>
        ${sc ? `<div class="fb ${sc === 100 ? 'good' : 'bad'}"><b>${sc}%</b> ${t(sc === 100 ? X.perfect : X.some)}<br><b>${t(X.why)}:</b> ${t(p.why)}</div>` : ''}<p class="v19-msg muted small"></p>
        <div class="row"><button class="btn v19-chk">${UIC('check', 16)} ${t(X.check)}</button><button class="btn ghost v19-rs">${t(X.reset)}</button></div>`;
      A.bindGo($app); bind();
    };
    const chip = (i, st) => `<span class="v19-chip ${sel === i ? 'sel' : ''} ${st || ''}" data-i="${i}" tabindex="0" role="button">${esc(L(items[i]))}</span>`;
    const dropTo = (i, target) => {
      if (target == null) return;
      if (p.kind === 'match') { Object.keys(place).forEach(k => { if (place[k] === i) delete place[k]; }); if (target.startsWith('s')) place[+target.slice(1)] = i; }
      else if (p.kind === 'bucket') { if (target.startsWith('b')) place[i] = +target.slice(1); else delete place[i]; }
      else if (p.kind === 'order' && target.startsWith('o')) { const from = order.indexOf(i), to = +target.slice(1); order.splice(from, 1); order.splice(to, 0, i); }
      checked = null; sel = null; A.play('click'); draw();
    };
    function bind() {
      const root = $app.querySelector('.v19-task');
      root.querySelectorAll('.v19-chip').forEach(c => {
        c.onpointerdown = e => { if (e.button > 0) return; const i = +c.dataset.i; const sx = e.clientX, sy = e.clientY; let ghost = null, moved = false;
          const mv = ev => { if (!moved && Math.hypot(ev.clientX - sx, ev.clientY - sy) < 8) return; if (!moved) { moved = true; ghost = c.cloneNode(true); ghost.classList.add('v19-ghost'); document.body.appendChild(ghost); c.classList.add('v19-dragging'); } ghost.style.left = ev.clientX + 'px'; ghost.style.top = ev.clientY + 'px'; ev.preventDefault(); };
          const up = ev => { document.removeEventListener('pointermove', mv); document.removeEventListener('pointerup', up); if (moved) { ghost.remove(); const el = document.elementFromPoint(ev.clientX, ev.clientY); const d = el && el.closest('[data-drop]'); dropTo(i, d ? d.dataset.drop : null); if (!d) { c.classList.remove('v19-dragging'); } } else if (sel !== null && sel !== i) { const d = c.closest('[data-drop]'); dropTo(sel, d ? (p.kind === 'order' ? 'o' + order.indexOf(i) : d.dataset.drop) : null); } else { sel = sel === i ? null : i; draw(); } };
          document.addEventListener('pointermove', mv, { passive: false }); document.addEventListener('pointerup', up); };
        c.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); sel = sel === +c.dataset.i ? null : +c.dataset.i; draw(); } };
      });
      root.querySelectorAll('[data-drop]').forEach(d => d.addEventListener('click', e => { if (sel === null || e.target.closest('.v19-chip, button')) return; dropTo(sel, d.dataset.drop); }));
      root.querySelectorAll('[data-up]').forEach(b => b.onclick = () => { const k = +b.dataset.up; [order[k - 1], order[k]] = [order[k], order[k - 1]]; checked = null; draw(); });
      root.querySelectorAll('[data-dn]').forEach(b => b.onclick = () => { const k = +b.dataset.dn; [order[k + 1], order[k]] = [order[k], order[k + 1]]; checked = null; draw(); });
      root.querySelectorAll('[data-cf]').forEach(s => s.onchange = () => { if (s.value === '') delete place[+s.dataset.cf]; else place[+s.dataset.cf] = +s.value; checked = null; });
      $app.querySelector('.v19-chk').onclick = check; $app.querySelector('.v19-rs').onclick = () => { order = shuffle(items.map((_, i) => i)); place = {}; sel = null; checked = null; draw(); };
    }
    function check() {
      let ok = 0, n = 0;
      if (p.kind === 'match') { n = p.slots.length; if (Object.keys(place).length < n) return msg(); for (let k = 0; k < n; k++) if (place[k] === k) ok++; }
      else if (p.kind === 'bucket') { n = p.items.length; if (Object.keys(place).length < n) return msg(); p.items.forEach((x, i) => { if (place[i] === x[1]) ok++; }); }
      else if (p.kind === 'order') { n = order.length; order.forEach((i, k) => { if (i === k) ok++; }); }
      else if (p.kind === 'config') { n = p.settings.length; if (Object.keys(place).length < n) return msg(); p.settings.forEach((st, k) => { if (place[k] === st[2]) ok++; }); }
      checked = Math.round(ok / n * 100); S.pbq = S.pbq || {}; const first = S.pbq[p.id] === undefined; S.pbq[p.id] = Math.max(S.pbq[p.id] || 0, checked); A.save(); V9.markToday && V9.markToday(A);
      if (checked === 100) { A.play('win'); if (first) A.addXP(20); } else A.play('bad'); draw();
    }
    const msg = () => { $app.querySelector('.v19-msg').textContent = t(X.fill); A.play('bad'); };
    draw();
  }

  // ---------- real photos next to the drawings (Wikimedia Commons, free licenses, credited). Loaded only when the reader taps "Photo".
  const PHOTOS = {
    'ch03-hdd': { f: 'Seagate_ST33232A_hard_disk_inner_view.jpg', a: 'Eric Gaba (Sting)', l: 'CC BY-SA 3.0', u: 'https://creativecommons.org/licenses/by-sa/3.0/' },
    'ch03-m2': { f: 'M.2_2230_M-key_SSD_in_comparison_with_Micro-SD_card.jpg', a: 'Phiarc', l: 'CC BY-SA 4.0', u: 'https://creativecommons.org/licenses/by-sa/4.0/' },
    'ch04-psu': { f: 'ATX-Netzteil.jpg', a: 'Rainer Knäpper', l: 'Free Art License', u: 'https://artlibre.org/licence/lal/en/' },
 'ch02-dimm': { f: 'Micron_MTC40F204681RC48BA1R_20240407_076.jpg', a: 'PantheraLeo1359531', l: 'CC BY 4.0', u: 'https://creativecommons.org/licenses/by/4.0/' },
 'hw-patch': { f: '8p8c_crimpable.JPG', a: 'Thomas Wydra', l: 'Public domain', u: 'https://creativecommons.org/publicdomain/mark/1.0/' },
 'hw-router': { f: 'ADSL_router_with_Wi-Fi_(802.11_b-g).jpg', a: 'Asim18', l: 'CC BY-SA 3.0', u: 'https://creativecommons.org/licenses/by-sa/3.0/' },
 'ch05-usbc': { f: 'USB_Type-C_plug_20170626_crop.jpg', a: 'Santeri Viinamäki', l: 'CC BY-SA 4.0', u: 'https://creativecommons.org/licenses/by-sa/4.0/' },
 'hw-laser': { f: 'Four_Samsung_laser_toner_cartridges_side_view.jpg', a: 'W.carter', l: 'CC BY-SA 4.0', u: 'https://creativecommons.org/licenses/by-sa/4.0/' },
  };
  const PH = { draw: TL('Drawing|Desenho|Dibujo'), photo: TL('Photo|Foto|Foto'), by: TL('Photo|Foto|Foto'), via: TL('via Wikimedia Commons|via Wikimedia Commons|vía Wikimedia Commons'), off: TL('The photo needs an internet connection.|A foto precisa de conexão com a internet.|La foto necesita conexión a internet.') };
  const phL = () => ({ pt: 1, es: 2 }[(document.documentElement.lang || 'en').slice(0, 2)] || 0);
  function enhancePhotos(root) {
    (root || document).querySelectorAll('.svgfig[data-fig]:not([data-ph])').forEach(fig => {
      const P = PHOTOS[fig.dataset.fig]; fig.dataset.ph = P ? '1' : '0'; if (!P) return; const L = phL();
      const bar = document.createElement('div'); bar.className = 'ph-tog'; bar.setAttribute('role', 'group');
      bar.innerHTML = `<button type="button" class="on" aria-pressed="true">${PH.draw[L]}</button><button type="button" aria-pressed="false">${PH.photo[L]}</button>`;
      fig.parentNode.insertBefore(bar, fig);
      let box = null; const [bD, bP] = bar.querySelectorAll('button');
      const show = photo => { bD.classList.toggle('on', !photo); bP.classList.toggle('on', photo); bD.setAttribute('aria-pressed', !photo); bP.setAttribute('aria-pressed', photo); fig.hidden = photo;
        if (photo && !box) { box = document.createElement('figure'); box.className = 'ph-box'; const page = 'https://commons.wikimedia.org/wiki/File:' + encodeURIComponent(P.f);
          box.innerHTML = `<img src="https://commons.wikimedia.org/wiki/Special:FilePath/${encodeURIComponent(P.f)}?width=960" alt="" loading="lazy" referrerpolicy="no-referrer"><figcaption>${PH.by[L]}: <a href="${page}" target="_blank" rel="noopener noreferrer">${P.a}</a>, <a href="${P.u}" target="_blank" rel="noopener noreferrer">${P.l}</a>, ${PH.via[L]}</figcaption>`;
          box.querySelector('img').onerror = () => { box.querySelector('img').replaceWith(Object.assign(document.createElement('p'), { className: 'muted', textContent: PH.off[L] })); };
          box.querySelector('img').alt = (fig.querySelector('title') || {}).textContent || ''; fig.parentNode.insertBefore(box, fig.nextSibling); }
        if (box) box.hidden = !photo; };
      bD.onclick = e => { e.stopPropagation(); show(false); }; bP.onclick = e => { e.stopPropagation(); show(true); };
    });
  }
  let phT = 0; new MutationObserver(() => { clearTimeout(phT); phT = setTimeout(() => enhancePhotos(), 120); }).observe(document.documentElement, { childList: true, subtree: true });

  window.V19 = {
    match: h => h === 'ready' || h === 'duel' || h === 'pbq' || /^pbq-[a-z0-9]+$/.test(h),
    render: ($app, A, h) => { if (h === 'ready') readyView($app, A); else if (h === 'duel') duelView($app, A); else if (h === 'pbq') pbqList($app, A); else pbqRun($app, A, h.slice(4)); },
    readiness, PB, PHOTOS, enhancePhotos,
  };
})();
