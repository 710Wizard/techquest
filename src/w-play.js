/* TechQuest learn-by-doing widgets (no multiple choice):
   label (drag & drop labels), robot (block coding puzzles), logic (logic gates), pixels (pixel art ↔ binary),
   packet (deliver a message across the internet), flags (find the red flags), type (type the answer), fill (fill in real code) */
(function () {
  const L = {
    drag: ["Drag each label to the right spot (or tap a label, then tap the spot).", "Arraste cada etiqueta para o lugar certo (ou toque na etiqueta e depois no lugar).", "Arrastra cada etiqueta a su lugar (o toca la etiqueta y luego el lugar)."],
    nope: ["Not there. Read the label again and look for a clue!", "Não é aí. Leia a etiqueta de novo e procure uma pista!", "Ahí no. ¡Lee la etiqueta otra vez y busca una pista!"],
    allPlaced: ["Everything is in the right place! 🎉", "Tudo no lugar certo! 🎉", "¡Todo en su lugar! 🎉"],
    level: ["Level", "Fase", "Nivel"], prog: ["Your program", "Seu programa", "Tu programa"], blocks: ["Blocks", "Blocos", "Bloques"], run: ["▶ Run", "▶ Executar", "▶ Ejecutar"], clear: ["Clear", "Limpar", "Borrar"], undo: ["⌫ Undo", "⌫ Desfazer", "⌫ Deshacer"],
    rep: ["Repeat the program", "Repetir o programa", "Repetir el programa"], times: ["time(s)", "vez(es)", "vez/veces"], until: ["until the goal 🏁", "até o objetivo 🏁", "hasta la meta 🏁"], max: ["max blocks", "máx. de blocos", "máx. de bloques"],
    crash: ["💥 Bonk! The robot hit a wall. Change the program and try again.", "💥 Pof! O robô bateu na parede. Mude o programa e tente de novo.", "💥 ¡Pum! El robot chocó con una pared. Cambia el programa e inténtalo otra vez."],
    short: ["The robot stopped before the 🏁. Add more steps!", "O robô parou antes da 🏁. Coloque mais passos!", "El robot se detuvo antes de la 🏁. ¡Agrega más pasos!"],
    tooMany: ["Too many blocks for this level. Can a loop do the repeating for you?", "Blocos demais para esta fase. Um loop pode repetir por você?", "Demasiados bloques para este nivel. ¿Un bucle puede repetir por ti?"],
    win: ["🏁 You did it!", "🏁 Conseguiu!", "🏁 ¡Lo lograste!"], next: ["Next level →", "Próxima fase →", "Siguiente nivel →"], allLevels: ["All levels solved! You're thinking like a programmer. 🤖", "Todas as fases resolvidas! Você está pensando como programador. 🤖", "¡Todos los niveles resueltos! Piensas como programador. 🤖"],
    F: ["Forward", "Frente", "Avanzar"], Lt: ["Turn left", "Virar à esquerda", "Girar izquierda"], Rt: ["Turn right", "Virar à direita", "Girar derecha"], IFR: ["If wall ahead → turn right", "Se parede à frente → virar à direita", "Si hay pared → girar derecha"],
    sw: ["Switch", "Interruptor", "Interruptor"], on: ["ON (1)", "LIGADO (1)", "ENCENDIDO (1)"], off: ["OFF (0)", "DESLIGADO (0)", "APAGADO (0)"], bulb: ["Bulb", "Lâmpada", "Bombilla"], gate: ["Gate", "Porta", "Compuerta"], tapGate: ["tap the gate to change it", "toque na porta para trocar", "toca la compuerta para cambiarla"],
    table: ["Truth table", "Tabela-verdade", "Tabla de verdad"], test: ["Test my circuit", "Testar meu circuito", "Probar mi circuito"], wrongGate: ["Not quite: some rows don't match. Try another gate.", "Ainda não: algumas linhas não batem. Tente outra porta.", "Todavía no: algunas filas no coinciden. Prueba otra compuerta."],
    paint: ["Tap squares to paint them. Each row becomes 8 bits!", "Toque nos quadrados para pintar. Cada linha vira 8 bits!", "Toca los cuadros para pintarlos. ¡Cada fila se vuelve 8 bits!"], bits: ["bits", "bits", "bits"], secret: ["Secret picture code", "Código da imagem secreta", "Código de la imagen secreta"], clearP: ["Clear", "Limpar", "Borrar"],
    size: ["Your picture = 64 pixels × 1 bit = 64 bits = 8 bytes. A color photo uses 24 bits for EACH pixel!", "Sua imagem = 64 pixels × 1 bit = 64 bits = 8 bytes. Uma foto colorida usa 24 bits para CADA pixel!", "Tu imagen = 64 píxeles × 1 bit = 64 bits = 8 bytes. ¡Una foto a color usa 24 bits para CADA píxel!"],
    pkStep: ["Step", "Passo", "Paso"], you: ["You", "Você", "Tú"], showFb: ["", "", ""],
    flagsLeft: ["red flags left to find", "alertas ainda para achar", "alertas por encontrar"], fine: ["This part looks normal. Keep looking!", "Esta parte parece normal. Continue procurando!", "Esta parte parece normal. ¡Sigue buscando!"], allFlags: ["You found every red flag! 🕵️", "Você achou todos os alertas! 🕵️", "¡Encontraste todas las alertas! 🕵️"], tapSus: ["Tap everything that looks suspicious.", "Toque em tudo o que parecer suspeito.", "Toca todo lo que parezca sospechoso."],
    check: ["Check", "Verificar", "Comprobar"], hint: ["💡 Hint", "💡 Dica", "💡 Pista"], show: ["Show me", "Me mostre", "Muéstrame"], answer: ["Answer", "Resposta", "Respuesta"], typeHere: ["Type here…", "Digite aqui…", "Escribe aquí…"],
    wrongT: ["Not yet, try again!", "Ainda não, tente de novo!", "¡Todavía no, inténtalo otra vez!"], okT: ["✅ Correct!", "✅ Correto!", "✅ ¡Correcto!"], output: ["Output", "Saída", "Salida"], runCode: ["▶ Run code", "▶ Rodar código", "▶ Ejecutar código"], fixBlanks: ["Some blanks aren't right yet (they're marked in red).", "Algumas lacunas ainda não estão certas (marcadas em vermelho).", "Algunos espacios aún no están bien (marcados en rojo)."],
  };
  const norm = s => String(s == null ? '' : s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[“”"']/g, '"').replace(/\s+/g, ' ').trim();
  const matches = (v, acc, t) => { const list = (Array.isArray(acc) ? acc : [acc]).map(x => Array.isArray(x) ? t(x) : x); return list.some(a => a instanceof RegExp ? a.test(v.trim()) : norm(a) === norm(v)); };
  const missionUL = (t, list, d) => { const cur = d.indexOf(false); return `<ul class="missions">${list.map((m, i) => `<li class="${d[i] ? 'ok' : i === cur ? 'cur' : ''}"><span class="ck">${d[i] ? '✅' : i === cur ? '👉' : '⬜'}</span><span>${t(m)}</span></li>`).join('')}</ul>`; };
  const shuffle = a => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };

  /* ======================= LABEL: drag & drop labels onto a picture ======================= */
  // a.spots: [{id, x, y, emo, w}] (x,y in % of board); a.labels: [{to, t, why}]; a.h: board height px
  // or a.ar (CSS aspect-ratio, e.g. '244/305') + a.mw (max width px) for drawn boards like TQ_MOBO, so spots stay on the parts; a.cls adds a board class
  function label(el, a, ctx) {
    const { t, esc, play, done } = ctx; const placed = {}; let sel = null; let fired = false;
    const order = shuffle(a.labels.map((_, i) => i));
    el.innerHTML = `<p class="inst">${t(L.drag)}</p><div class="lb-board ${a.cls || ''}" style="${a.ar ? `aspect-ratio:${a.ar};max-width:${a.mw || 440}px;margin:0 auto;` : `height:${a.h || 300}px;`}${a.bg ? 'background:' + a.bg : ''}">${a.deco || ''}${a.spots.map(s => `<div class="lb-spot" data-s="${s.id}" role="button" tabindex="0" style="left:${s.x}%;top:${s.y}%;${s.w ? 'width:' + s.w + 'px' : ''}"><span class="lb-emo">${window.TQ_EMO ? TQ_EMO(s.emo || '', 46) : (s.emo || '')}</span>${s.cap ? `<small class="lb-cap">${esc(t(s.cap))}</small>` : ''}<span class="lb-slot">?</span></div>`).join('')}</div>
      <div class="lb-tray">${order.map(i => `<button class="lb-chip" data-l="${i}">${esc(t(a.labels[i].t))}</button>`).join('')}</div><div class="fbx" aria-live="polite"></div>`;
    const fb = el.querySelector('.fbx');
    const tryPlace = (li, sid, chip) => {
      const lab = a.labels[li];
      if ([].concat(lab.to).includes(sid) && !Object.values(placed).includes(sid)) {
        placed[li] = sid; play('ok');
        const spot = el.querySelector(`.lb-spot[data-s="${sid}"]`); spot.classList.add('ok'); spot.querySelector('.lb-slot').textContent = t(lab.t);
        chip.remove(); fb.innerHTML = lab.why ? `<div class="fb good">✅ ${t(lab.why)}</div>` : '';
        if (Object.keys(placed).length === a.labels.length && !fired) { fired = true; fb.innerHTML += `<div class="fb good">${t(L.allPlaced)}</div>`; done(); }
      } else { play('bad'); chip.classList.remove('no'); void chip.offsetWidth; chip.classList.add('no'); fb.innerHTML = `<div class="fb bad">${t(lab.hint || L.nope)}</div>`; }
      sel = null; el.querySelectorAll('.lb-chip').forEach(c => c.classList.remove('sel'));
    };
    el.querySelectorAll('.lb-chip').forEach(chip => {
      const pick = () => { el.querySelectorAll('.lb-chip').forEach(c => c.classList.remove('sel')); sel = chip; chip.classList.add('sel'); play('click'); };
      chip.onclick = () => { if (chip.dataset.dragged) { delete chip.dataset.dragged; return; } if (Date.now() - (+chip.dataset.tap || 0) < 700) return; pick(); };
      chip.addEventListener('pointerdown', e => {
        if (e.button > 0) return; const sx = e.clientX, sy = e.clientY; let ghost = null;
        const move = ev => { if (!ghost && Math.hypot(ev.clientX - sx, ev.clientY - sy) > 6) { ghost = chip.cloneNode(true); ghost.classList.add('lb-ghost'); document.body.appendChild(ghost); chip.classList.add('lifting'); } if (ghost) { ghost.style.left = ev.clientX + 'px'; ghost.style.top = ev.clientY + 'px'; el.querySelectorAll('.lb-spot').forEach(s => { const r = s.getBoundingClientRect(); s.classList.toggle('hover', ev.clientX > r.left && ev.clientX < r.right && ev.clientY > r.top && ev.clientY < r.bottom); }); } };
        const up = ev => {
          document.removeEventListener('pointermove', move); document.removeEventListener('pointerup', up); document.removeEventListener('pointercancel', up);
          if (!ghost) { if (ev.type === 'pointerup') { chip.dataset.tap = Date.now(); pick(); } return; } if (ev.type === 'pointercancel') { ghost.remove(); chip.classList.remove('lifting'); el.querySelectorAll('.lb-spot').forEach(s => s.classList.remove('hover')); return; } ghost.remove(); chip.classList.remove('lifting'); chip.dataset.dragged = '1';
          const hit = [...el.querySelectorAll('.lb-spot')].find(s => { const r = s.getBoundingClientRect(); return ev.clientX > r.left && ev.clientX < r.right && ev.clientY > r.top && ev.clientY < r.bottom; });
          el.querySelectorAll('.lb-spot').forEach(s => s.classList.remove('hover'));
          if (hit && !hit.classList.contains('ok')) tryPlace(+chip.dataset.l, hit.dataset.s, chip); else setTimeout(() => delete chip.dataset.dragged, 0);
        };
        document.addEventListener('pointermove', move); document.addEventListener('pointerup', up); document.addEventListener('pointercancel', up);
      });
    });
    el.querySelectorAll('.lb-spot').forEach(s => { const act = () => { if (sel && !s.classList.contains('ok')) tryPlace(+sel.dataset.l, s.dataset.s, sel); }; s.onclick = act; s.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); act(); } }; });
  }

  /* ======================= ROBOT: block coding puzzles ======================= */
  const DIRS = [[0, 1], [1, 0], [0, -1], [-1, 0]]; // E S W N  (row, col)
  const ARROW = ['➡️', '⬇️', '⬅️', '⬆️'];
  function robot(el, a, ctx) {
    const { t, play, done } = ctx; let lv = 0, prog = [], rep = 1, running = false, fired = false;
    const BL = { F: ['⬆️', L.F], L: ['↩️', L.Lt], R: ['↪️', L.Rt], IFR: ['🧱↪️', L.IFR] };
    function parse(g) { let s, goal; g.forEach((row, r) => [...row].forEach((ch, c) => { if (ch === 'S') s = [r, c]; if (ch === 'G') goal = [r, c]; })); return { s, goal }; }
    function draw(state, msg) {
      const Lv = a.levels[lv]; const g = Lv.grid; const { goal } = parse(g); const pos = state ? state.p : parse(g).s; const dir = state ? state.d : (Lv.dir || 0);
      const reps = (Lv.reps || [1]);
      el.innerHTML = `<div class="rb-top"><b>${t(L.level)} ${lv + 1} / ${a.levels.length}: ${t(Lv.name)}</b></div><p class="inst">${t(Lv.goal)}</p>
        <div class="rb-wrap"><div class="rb-grid" style="grid-template-columns:repeat(${g[0].length},1fr)">${g.map((row, r) => [...row].map((ch, c) => `<div class="rb-c ${ch === '#' ? 'w' : ''} ${state && state.trail && state.trail.has(r + ',' + c) ? 'tr' : ''}">${pos[0] === r && pos[1] === c ? `<span class="rb-bot" style="transform:rotate(${dir * 90}deg)">🤖<i>▸</i></span>` : goal[0] === r && goal[1] === c ? '🏁' : ''}</div>`).join('')).join('')}</div>
        <div class="rb-side"><div class="rb-lbl">${t(L.blocks)}</div><div class="rb-pal">${Lv.blocks.map(k => `<button class="rb-b" data-k="${k}" ${running ? 'disabled' : ''}><span>${BL[k][0]}</span> ${t(BL[k][1])}</button>`).join('')}</div>
          <div class="rb-lbl">${t(L.prog)} <small>(${prog.length}/${Lv.max} ${t(L.max)})</small></div><ol class="rb-prog">${prog.map((k, i) => `<li><span>${BL[k][0]}</span> ${t(BL[k][1])}</li>`).join('') || '<li class="empty">…</li>'}</ol>
          ${reps.length > 1 ? `<label class="rb-rep">🔁 ${t(L.rep)}: <select class="rb-rs">${reps.map(r => `<option value="${r}" ${String(r) === String(rep) ? 'selected' : ''}>${r === 'until' ? t(L.until) : r + ' ' + t(L.times)}</option>`).join('')}</select></label>` : ''}
          <div class="row"><button class="btn small rb-run" ${running ? 'disabled' : ''}>${t(L.run)}</button><button class="btn small ghost rb-undo" ${running ? 'disabled' : ''}>${t(L.undo)}</button><button class="btn small ghost rb-clr" ${running ? 'disabled' : ''}>${t(L.clear)}</button></div></div></div>
        <div class="fbx" aria-live="polite">${msg || (Lv.tip ? `<div class="fb">💡 ${t(Lv.tip)}</div>` : '')}</div>`;
      el.querySelectorAll('.rb-b').forEach(b => b.onclick = () => { if (prog.length >= Lv.max) { el.querySelector('.fbx').innerHTML = `<div class="fb bad">${t(L.tooMany)}</div>`; play('bad'); return; } prog.push(b.dataset.k); play('click'); draw(); });
      const rs = el.querySelector('.rb-rs'); if (rs) rs.onchange = () => { rep = rs.value === 'until' ? 'until' : +rs.value; };
      el.querySelector('.rb-undo').onclick = () => { prog.pop(); draw(); };
      el.querySelector('.rb-clr').onclick = () => { prog = []; draw(); };
      el.querySelector('.rb-run').onclick = run;
      const nx = el.querySelector('.rb-next'); if (nx) nx.onclick = () => { lv++; prog = []; rep = 1; draw(); };
    }
    function run() {
      const Lv = a.levels[lv]; const g = Lv.grid; const { s, goal } = parse(g); if (!prog.length) return;
      const st = { p: s.slice(), d: Lv.dir || 0, trail: new Set([s.join(',')]) };
      const steps = []; const times = rep === 'until' ? 60 : rep; let crashed = false, won = false;
      const wallAhead = () => { const [dr, dc] = DIRS[st.d]; const r = st.p[0] + dr, c = st.p[1] + dc; return !g[r] || !g[r][c] || g[r][c] === '#'; };
      outer: for (let k = 0; k < times; k++) for (const op of prog) {
        if (op === 'L') st.d = (st.d + 3) % 4; else if (op === 'R') st.d = (st.d + 1) % 4;
        else if (op === 'IFR') { if (wallAhead()) st.d = (st.d + 1) % 4; }
        else if (op === 'F') { if (wallAhead()) { crashed = true; steps.push({ p: st.p.slice(), d: st.d, crash: 1 }); break outer; } st.p[0] += DIRS[st.d][0]; st.p[1] += DIRS[st.d][1]; }
        steps.push({ p: st.p.slice(), d: st.d });
        if (st.p[0] === goal[0] && st.p[1] === goal[1]) { won = true; break outer; }
        if (steps.length > 200) break outer;
      }
      running = true; let i = 0; const trail = new Set([s.join(',')]);
      const tick = () => {
        if (!el.isConnected) return;
        if (i >= steps.length) {
          running = false;
          if (won) { play('win'); const last = lv === a.levels.length - 1; draw({ p: goal, d: steps[steps.length - 1].d, trail }, `<div class="fb good">${t(L.win)} ${Lv.learn ? t(Lv.learn) : ''}</div>${last ? `<div class="fb good">${t(L.allLevels)}</div>` : `<p style="margin-top:8px"><button class="btn small rb-next">${t(L.next)}</button></p>`}`); if (last && !fired) { fired = true; done(); } }
          else { play('bad'); draw({ p: steps.length ? steps[steps.length - 1].p : s, d: steps.length ? steps[steps.length - 1].d : (Lv.dir || 0), trail }, `<div class="fb bad">${crashed ? t(L.crash) : t(L.short)}</div>`); }
          return;
        }
        const sp = steps[i++]; trail.add(sp.p.join(',')); draw({ p: sp.p, d: sp.d, trail }); setTimeout(tick, window.__TQFAST ? 0 : 260);
      };
      tick();
    }
    draw();
  }

  /* ======================= LOGIC: logic gates playground ======================= */
  const GATES = { AND: (a, b) => a & b, OR: (a, b) => a | b, NOT: a => a ? 0 : 1, XOR: (a, b) => a ^ b };
  function logic(el, a, ctx) {
    const { t, play, done } = ctx; let ci = 0; const d = a.ch.map(() => false); let A = 0, B = 0, gate = a.ch[0].gate, tried = new Set(); let fired = false;
    function out() { return gate === 'NOT' ? GATES.NOT(A) : GATES[gate](A, B); }
    function draw(msg) {
      const C = a.ch[ci]; const one = gate === 'NOT'; const o = out(); const c1 = A ? '#22C55E' : '#94A3B8', c2 = B ? '#22C55E' : '#94A3B8', c3 = o ? '#FACC15' : '#94A3B8';
      const rows = one ? [[0], [1]] : [[0, 0], [0, 1], [1, 0], [1, 1]];
      el.innerHTML = missionUL(t, a.ch.map(c => c.t), d) + `<div class="lg-wrap"><svg viewBox="0 0 420 200" class="lg-svg" role="img" aria-label="circuit">
        <line x1="90" y1="${one ? 100 : 60}" x2="190" y2="${one ? 100 : 75}" stroke="${c1}" stroke-width="7" stroke-linecap="round"/>${one ? '' : `<line x1="90" y1="140" x2="190" y2="125" stroke="${c2}" stroke-width="7" stroke-linecap="round"/>`}
        <line x1="270" y1="100" x2="340" y2="100" stroke="${c3}" stroke-width="7" stroke-linecap="round"/>
        <g class="lg-gate" role="button" tabindex="0"><rect x="185" y="60" width="90" height="80" rx="${gate === 'OR' ? 40 : 14}" fill="#4338CA"/><text x="230" y="102" text-anchor="middle" dominant-baseline="central" font-size="22" font-weight="900" fill="#fff">${gate}</text></g>
        <text x="370" y="100" text-anchor="middle" dominant-baseline="central" font-size="56" ${o ? 'class="lg-glow"' : 'opacity=".45"'}>💡</text></svg>
        <div class="lg-sw"><button class="lg-s ${A ? 'on' : ''}" data-sw="A">A: ${A ? t(L.on) : t(L.off)}</button>${one ? '' : `<button class="lg-s ${B ? 'on' : ''}" data-sw="B">B: ${B ? t(L.on) : t(L.off)}</button>`}</div>
        ${C.pick ? `<p><small>👆 ${t(L.tapGate)}</small></p>` : ''}</div>
        <p class="inst">${t(C.txt)}</p>
        <table class="tbl lg-t"><tr><th>A</th>${one ? '' : '<th>B</th>'}<th>💡</th>${C.target ? `<th>🎯</th>` : ''}</tr>${rows.map(r => { const key = r.join(''); const seen = tried.has(key); const v = one ? GATES.NOT(r[0]) : GATES[gate](r[0], r[1]); return `<tr class="${seen ? 'seen' : ''}"><td>${r[0]}</td>${one ? '' : `<td>${r[1]}</td>`}<td>${seen || C.pick ? v : '?'}</td>${C.target ? `<td>${C.target[rows.indexOf(r)]}</td>` : ''}</tr>`; }).join('')}</table>
        ${C.pick ? `<button class="btn small lg-test">${t(L.test)}</button>` : ''}<div class="fbx" aria-live="polite">${msg || ''}</div>`;
      el.querySelectorAll('[data-sw]').forEach(b => b.onclick = () => { if (b.dataset.sw === 'A') A ^= 1; else B ^= 1; play('click'); tried.add(gate === 'NOT' ? String(A) : `${A}${B}`); check(); });
      const g = el.querySelector('.lg-gate'); if (C.pick) { const cyc = () => { const list = C.pick; gate = list[(list.indexOf(gate) + 1) % list.length]; play('click'); draw(); }; g.onclick = cyc; g.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); cyc(); } }; }
      const tb = el.querySelector('.lg-test'); if (tb) tb.onclick = () => { const C = a.ch[ci]; const ok = rows.every((r, i) => (gate === 'NOT' ? GATES.NOT(r[0]) : GATES[gate](r[0], r[1])) === C.target[i]) && (C.target.length === rows.length); if (ok) win(); else { play('bad'); draw(`<div class="fb bad">${t(L.wrongGate)}</div>`); } };
    }
    function check() {
      const C = a.ch[ci]; let ok = false;
      if (C.need === 'on') ok = out() === 1; else if (C.need === 'all') ok = tried.size >= (gate === 'NOT' ? 2 : 4);
      if (ok) win(); else draw();
    }
    function win() {
      d[ci] = true; play('ok'); const C = a.ch[ci]; const msg = `<div class="fb good">✅ ${t(C.learn)}</div>`;
      if (ci < a.ch.length - 1) { ci++; A = 0; B = 0; tried = new Set(); gate = a.ch[ci].gate; draw(msg); } else { draw(msg); if (!fired) { fired = true; done(); } }
    }
    draw();
  }

  /* ======================= PIXELS: paint pixels, see binary; decode a secret picture ======================= */
  function pixels(el, a, ctx) {
    const { t, play, done } = ctx; const N = 8; let px = Array(N * N).fill(0); const d = [false, false]; let fired = false; let phase = 0;
    const secret = a.secret; // array of 8 strings of 0/1
    function draw(msg) {
      const rows = Array.from({ length: N }, (_, r) => px.slice(r * N, r * N + N).join(''));
      el.innerHTML = missionUL(t, a.goals, d) + `<p class="inst">${phase === 0 ? t(L.paint) : t(a.decodeTxt)}</p><div class="px-wrap"><div class="px-grid">${px.map((v, i) => `<button class="px ${v ? 'on' : ''}" data-p="${i}" aria-label="pixel ${i}" aria-pressed="${!!v}"></button>`).join('')}</div>
        <div class="px-bits mono">${phase === 0 ? rows.map(r => `<div>${r}</div>`).join('') : `<b>${t(L.secret)}</b>${secret.map((r, i) => `<div class="${rows[i] === r ? 'ok' : ''}">${r} ${rows[i] === r ? '✅' : ''}</div>`).join('')}`}</div></div>
        <p><small>${t(L.size)}</small></p><button class="btn small ghost px-clr">${t(L.clearP)}</button><div class="fbx" aria-live="polite">${msg || ''}</div>`;
      el.querySelectorAll('.px').forEach(b => b.onclick = () => { const i = +b.dataset.p; px[i] ^= 1; play('click'); after(); });
      el.querySelector('.px-clr').onclick = () => { px.fill(0); draw(); };
    }
    function after() {
      const rows = Array.from({ length: N }, (_, r) => px.slice(r * N, r * N + N).join(''));
      if (phase === 0 && px.filter(Boolean).length >= (a.minPaint || 8)) { d[0] = true; phase = 1; px.fill(0); play('ok'); draw(`<div class="fb good">✅ ${t(a.learn1)}</div>`); return; }
      if (phase === 1 && rows.every((r, i) => r === secret[i])) { d[1] = true; play('win'); draw(`<div class="fb good">🎉 ${t(a.learn2)}</div>`); if (!fired) { fired = true; done(); } return; }
      draw();
    }
    draw();
  }

  /* ======================= PACKET: send a message across the internet ======================= */
  // a.nodes: {id:{x,y,emo,l}}, a.edges: [[a,b]], a.down: [[a,b]] broken links, a.from, a.to, a.dns (node id), a.ip
  function packet(el, a, ctx) {
    const { t, esc, play, done } = ctx; let stage = a.dns ? 0 : 1; let at = a.from; const path = [a.from]; let got = []; let fired = false;
    const d = a.goals.map(() => false);
    const isDown = (x, y) => (a.down || []).some(e => (e[0] === x && e[1] === y) || (e[0] === y && e[1] === x));
    const nbrs = x => a.edges.filter(e => e[0] === x || e[1] === x).map(e => e[0] === x ? e[1] : e[0]);
    const parts = a.parts || [];
    function draw(msg) {
      const N = a.nodes; const goalNode = stage === 0 ? a.dns : a.to;
      const svg = `<svg viewBox="0 0 640 300" class="pk-svg">${a.edges.map(([x, y]) => { const used = path.some((p, i) => i && ((path[i - 1] === x && p === y) || (path[i - 1] === y && p === x))); return `<line x1="${N[x].x}" y1="${N[x].y}" x2="${N[y].x}" y2="${N[y].y}" stroke="${isDown(x, y) ? '#EF4444' : used ? '#22C55E' : '#CBD5E1'}" stroke-width="${used ? 7 : 5}" ${isDown(x, y) ? 'stroke-dasharray="8 8"' : ''} stroke-linecap="round"/>${isDown(x, y) ? `<text x="${(N[x].x + N[y].x) / 2}" y="${(N[x].y + N[y].y) / 2}" font-size="22" text-anchor="middle" dominant-baseline="central">💥</text>` : ''}`; }).join('')}
        ${Object.entries(N).map(([id, n]) => { const can = stage < 2 && nbrs(at).includes(id) && !isDown(at, id); return `<g class="pk-n ${can ? 'can' : ''} ${id === at ? 'at' : ''}" data-n="${id}" ${can ? 'role="button" tabindex="0"' : ''}><circle cx="${n.x}" cy="${n.y}" r="28" fill="${id === at ? '#FDE68A' : can ? '#DBEAFE' : '#fff'}" stroke="${id === goalNode ? '#F59E0B' : can ? '#2563EB' : '#94A3B8'}" stroke-width="${id === goalNode || can ? 4 : 2}"/>${window.TQ_ISICON && TQ_ISICON(n.emo) ? `<g transform="translate(${n.x} ${n.y})">${TQ_ICONG(n.emo, 34)}</g>` : `<text x="${n.x}" y="${n.y}" font-size="26" text-anchor="middle" dominant-baseline="central">${n.emo}</text>`}<text x="${n.x}" y="${n.y + 44}" font-size="13" font-weight="800" text-anchor="middle" fill="#334155">${esc(t(n.l))}</text></g>`; }).join('')}
        <text x="${N[at].x + 22}" y="${N[at].y - 26}" font-size="24">📦</text></svg>`;
      el.innerHTML = missionUL(t, a.goals, d) + `<p class="inst">${t(a.steps[Math.min(stage, a.steps.length - 1)])}</p>${svg}
        ${stage === 2 ? `<div class="pk-parts">${shuffleOnce().map(p => `<button class="btn small ghost pk-p" data-i="${p}" ${got.includes(p) ? 'disabled' : ''}>📦 #${p + 1}: ${got.includes(p) ? esc(t(parts[p])) : '???'}</button>`).join('')}</div><div class="pk-msg mono">${got.map(i => esc(t(parts[i]))).join(' ')}</div>` : ''}
        <div class="fbx" aria-live="polite">${msg || ''}</div>`;
      el.querySelectorAll('.pk-n.can').forEach(g => { const go = () => hop(g.dataset.n); g.onclick = go; g.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } }; });
      el.querySelectorAll('.pk-p').forEach(b => b.onclick = () => { const i = +b.dataset.i; if (i === got.length) { got.push(i); play('ok'); if (got.length === parts.length) { d[d.length - 1] = true; draw(`<div class="fb good">🎉 ${t(a.learn3)}</div>`); if (!fired) { fired = true; done(); } } else draw(); } else { play('bad'); draw(`<div class="fb bad">${t(a.orderHint)}</div>`); } });
    }
    let shuf = null; const shuffleOnce = () => shuf || (shuf = shuffle(parts.map((_, i) => i)));
    function hop(id) {
      at = id; path.push(id); play('click');
      if (stage === 0 && id === a.dns) { d[0] = true; stage = 1; play('ok'); at = a.from; path.length = 0; path.push(a.from); draw(`<div class="fb good">✅ ${t(a.learn1)}</div>`); return; }
      if (stage === 1 && id === a.to) { d[a.dns ? 1 : 0] = true; play('ok'); if (parts.length) { stage = 2; draw(`<div class="fb good">✅ ${t(a.learn2)}</div>`); } else { draw(`<div class="fb good">🎉 ${t(a.learn2)}</div>`); if (!fired) { fired = true; done(); } } return; }
      draw();
    }
    draw();
  }

  /* ======================= FLAGS: find the red flags (tap suspicious parts) ======================= */
  // a.parts: [{t, flag?, why}] shown in a message box (a.frame: 'email'|'sms'|'screen'), or a.cards for a grid
  function flags(el, a, ctx) {
    const { t, esc, play, done } = ctx; const found = new Set(); let fired = false; const total = a.parts.filter(p => p.flag).length;
    const head = a.head ? `<div class="fl-head">${a.head.map(h => `<div>${esc(t(h))}</div>`).join('')}</div>` : '';
    el.innerHTML = `<p class="inst">${t(a.ask || L.tapSus)} <b class="fl-n">${total}</b> ${t(L.flagsLeft)}</p><div class="fl-box fl-${a.frame || 'email'}">${head}<div class="fl-body">${a.parts.map((p, i) => `<span class="fl-p ${a.frame === 'grid' ? 'card' : ''}" data-f="${i}" role="button" tabindex="0">${esc(t(p.t))}</span>`).join(a.frame === 'grid' ? '' : ' ')}</div></div><div class="fbx" aria-live="polite"></div>`;
    const fb = el.querySelector('.fbx');
    el.querySelectorAll('.fl-p').forEach(s => { const act = () => {
      const p = a.parts[+s.dataset.f]; if (s.classList.contains('hit')) return;
      if (p.flag) { found.add(s.dataset.f); s.classList.add('hit'); play('ok'); fb.innerHTML = `<div class="fb good">🚩 ${t(p.why)}</div>`; el.querySelector('.fl-n').textContent = total - found.size; if (found.size === total && !fired) { fired = true; fb.innerHTML += `<div class="fb good">${t(a.doneTxt || L.allFlags)}</div>`; done(); } }
      else { s.classList.add('fine'); play('click'); fb.innerHTML = `<div class="fb">👍 ${p.why ? t(p.why) : t(L.fine)}</div>`; }
    }; s.onclick = act; s.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); act(); } }; });
  }

  /* ======================= TYPE: type the answer (numbers, words, commands) ======================= */
  // a.qs: [{q, ans (string|[3]|RegExp|array), ok(v)?, hint, e, pre?}]
  function type(el, a, ctx) {
    const { t, esc, play, done } = ctx; let i = 0, tries = 0; let fired = false; let firstDraw = true;
    function draw(msg) {
      if (i >= a.qs.length) { el.innerHTML = `${msg || ''}<div class="fb good">🎉 ${t(a.doneTxt || L.allPlaced)}</div>`; if (!fired) { fired = true; done(); } return; }
      const q = a.qs[i];
      el.innerHTML = `<div class="ty"><div class="ty-n">${i + 1} / ${a.qs.length}</div><div class="ty-q">${t(q.q)}</div><form class="ty-f">${q.pre ? `<span class="mono ty-pre">${esc(q.pre)}</span>` : ''}<input class="ty-in ${q.mono ? 'mono' : ''}" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="${t(L.typeHere)}" aria-label="${esc(t(q.q).replace(/<[^>]+>/g, ''))}"><button class="btn small">${t(L.check)}</button></form>
        <div class="row" style="margin-top:6px">${q.hint ? `<button class="btn small ghost ty-h">${t(L.hint)}</button>` : ''}${tries >= 2 ? `<button class="btn small ghost ty-s">${t(L.show)}</button>` : ''}</div><div class="fbx" aria-live="polite">${msg || ''}</div></div>`;
      const inp = el.querySelector('.ty-in'); if (!firstDraw) inp.focus({ preventScroll: true }); firstDraw = false;
      el.querySelector('.ty-f').onsubmit = e => {
        e.preventDefault(); const v = inp.value; if (!v.trim()) return;
        const ok = q.ok ? q.ok(v) : matches(v, q.ans, t);
        if (ok) { play('ok'); i++; tries = 0; const m = `<div class="fb good">${t(L.okT)} ${q.e ? t(q.e) : ''}</div>`; draw(m); }
        else { tries++; play('bad'); draw(`<div class="fb bad">${t(L.wrongT)}${q.why ? ' ' + t(q.why) : ''}</div>`); el.querySelector('.ty-in').value = v; }
      };
      const h = el.querySelector('.ty-h'); if (h) h.onclick = () => { el.querySelector('.fbx').innerHTML = `<div class="fb">💡 ${t(q.hint)}</div>`; };
      const s = el.querySelector('.ty-s'); if (s) s.onclick = () => { const first = q.show ? t(q.show) : Array.isArray(q.ans) ? (Array.isArray(q.ans[0]) ? t(q.ans[0]) : q.ans[0]) : q.ans; el.querySelector('.ty-in').value = typeof first === 'string' ? first : ''; el.querySelector('.fbx').innerHTML = `<div class="fb">${t(L.answer)}: <code>${esc(String(first))}</code>. ${q.e ? t(q.e) : ''}</div>`; };
    }
    draw();
  }

  /* ======================= FILL: fill in the blanks of real code, then run it ======================= */
  // a.tasks: [{t (instructions), code: "SELECT [[0]] FROM pets", ans: [[...accepted], ...], out (string|[3]) , html?: true}]
  function fill(el, a, ctx) {
    const { t, esc, play, done } = ctx; let i = 0; let fired = false;
    function draw(msg) {
      const T = a.tasks[i];
      const parts = T.code.split(/\[\[(\d+)\]\]/);
      const code = parts.map((p, k) => k % 2 ? `<input class="fl-in mono" data-b="${p}" size="${Math.max(3, ...[].concat(T.ans[+p]).map(x => String(Array.isArray(x) ? x[0] : x).length)) + 1}" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="blank ${+p + 1}">` : esc(p)).join('');
      el.innerHTML = `<div class="fi-top"><b>${i + 1} / ${a.tasks.length}</b> ${t(T.t)}</div><div class="win"><div class="wt">${esc(T.file || a.file || 'code')}</div><pre class="fi-code mono">${code}</pre></div>
        <div class="row" style="margin-top:8px"><button class="btn small fi-run">${t(L.runCode)}</button>${T.hint ? `<button class="btn small ghost fi-h">${t(L.hint)}</button>` : ''}</div><div class="fi-out"></div><div class="fbx" aria-live="polite">${msg || ''}</div>`;
      const first = el.querySelector('.fl-in'); if (first && i > 0) first.focus({ preventScroll: true });
      el.querySelectorAll('.fl-in').forEach(inp => inp.onkeydown = e => { if (e.key === 'Enter') { e.preventDefault(); runIt(); } });
      el.querySelector('.fi-run').onclick = runIt;
      const h = el.querySelector('.fi-h'); if (h) h.onclick = () => { el.querySelector('.fbx').innerHTML = `<div class="fb">💡 ${t(T.hint)}</div>`; };
      function runIt() {
        let all = true;
        el.querySelectorAll('.fl-in').forEach(inp => { const acc = T.ans[+inp.dataset.b]; const ok = matches(inp.value, acc, t); inp.classList.toggle('bad', !ok); inp.classList.toggle('good', ok); if (!ok) all = false; });
        const outEl = el.querySelector('.fi-out');
        if (!all) { play('bad'); el.querySelector('.fbx').innerHTML = `<div class="fb bad">${t(L.fixBlanks)}</div>`; return; }
        play('ok');
        const filled = parts.map((p, k) => k % 2 ? el.querySelector(`.fl-in[data-b="${p}"]`).value : p).join('');
        if (T.html) { const fr = document.createElement('div'); fr.className = 'fi-prev'; const sh = fr.attachShadow ? fr.attachShadow({ mode: 'open' }) : fr; sh.innerHTML = filled.replace(/<script[\s\S]*?<\/script>/gi, '').replace(/ on\w+=/gi, ' x='); outEl.innerHTML = `<div class="wt">${t(L.output)}</div>`; outEl.appendChild(fr); }
        else { const vals = [...el.querySelectorAll('.fl-in')].map(x => x.value); const o = typeof T.out === 'function' ? T.out(vals, t) : Array.isArray(T.out) ? t(T.out) : (T.out || ''); outEl.innerHTML = `<div class="win"><div class="wt">${t(L.output)}</div><pre class="mono fi-o">${esc(o)}</pre></div>`; }
        el.querySelector('.fbx').innerHTML = `<div class="fb good">✅ ${T.e ? t(T.e) : ''}</div>${i < a.tasks.length - 1 ? `<p style="margin-top:8px"><button class="btn small fi-next">${t(L.next)}</button></p>` : ''}`;
        el.querySelectorAll('.fl-in').forEach(x => x.readOnly = true);
        const nx = el.querySelector('.fi-next'); if (nx) nx.onclick = () => { i++; draw(); };
        if (i === a.tasks.length - 1 && !fired) { fired = true; done(); }
      }
    }
    draw();
  }

  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { play: L });
  window.WIDGETS = Object.assign(window.WIDGETS || {}, { label, robot, logic, pixels, packet, flags, type, fill });
  window.TQ_MATCH = matches;
})();
