/* TechQuest hands-on widgets: Choose-your-move scenarios, slider calculators, SQL query builder */
(function () {
  const L = {
    step: ["Step", "Passo", "Paso"], of: ["of", "de", "de"], next: ["Next", "Próximo", "Siguiente"],
    tryAgain: ["Try another move!", "Tente outra jogada!", "¡Prueba otra jugada!"], great: ["Great move!", "Ótima jogada!", "¡Gran jugada!"],
    scDone: ["Mission complete! Best moves on the first try:", "Missão cumprida! Melhores jogadas de primeira:", "¡Misión cumplida! Mejores jugadas al primer intento:"],
    replay: ["Play again", "Jogar de novo", "Jugar otra vez"], goals: ["Your challenges", "Seus desafios", "Tus desafíos"],
    allGoals: ["All challenges done! You learned it by doing it. 🎉", "Todos os desafios feitos! Você aprendeu fazendo. 🎉", "¡Todos los desafíos listos! Aprendiste haciéndolo. 🎉"],
    sql: ["Your query (SQL)", "Sua consulta (SQL)", "Tu consulta (SQL)"], run: ["▶ Run query", "▶ Executar consulta", "▶ Ejecutar consulta"],
    show: ["Show columns", "Mostrar colunas", "Mostrar columnas"], all: ["all (*)", "todas (*)", "todas (*)"], where: ["Filter (WHERE)", "Filtro (WHERE)", "Filtro (WHERE)"],
    none: ["no filter", "sem filtro", "sin filtro"], order: ["Sort (ORDER BY)", "Ordenar (ORDER BY)", "Ordenar (ORDER BY)"], nosort: ["no sorting", "sem ordenar", "sin ordenar"],
    asc: ["smallest first", "menor primeiro", "menor primero"], desc: ["biggest first", "maior primeiro", "mayor primero"], rows: ["rows", "linhas", "filas"],
    result: ["Result", "Resultado", "Resultado"], table: ["Table", "Tabela", "Tabla"], pk: ["🔑 = primary key: a unique ID for each row", "🔑 = chave primária: um ID único para cada linha", "🔑 = clave primaria: un ID único para cada fila"],
    notYet: ["That's not the answer to this challenge yet. Change the query and run it again.", "Ainda não é a resposta deste desafio. Mude a consulta e execute de novo.", "Todavía no es la respuesta de este desafío. Cambia la consulta y ejecútala otra vez."],
  };
  const shuffle = a => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
  const goalList = (t, goals, d) => { const cur = d.indexOf(false); return `<ul class="missions">${goals.map((g, i) => `<li class="${d[i] ? 'ok' : i === cur ? 'cur' : ''}"><span class="ck">${d[i] ? '✅' : i === cur ? '👉' : '⬜'}</span><span>${t(g.t)}</span></li>`).join('')}</ul>`; };

  /* ---------- Choose your move: a short story where every step has one best choice ---------- */
  function scenario(el, a, ctx) {
    const { t, esc, play, done } = ctx;
    let i = 0, first = 0, tried = false; const order = a.steps.map(s => shuffle(s.ch.map((_, k) => k)));
    function draw() {
      if (i >= a.steps.length) {
        el.innerHTML = `<div class="scn end"><div class="scn-emo">${a.endEmo || '🏆'}</div><p><b>${t(L.scDone)} ${first} / ${a.steps.length}</b></p>${a.end ? `<p>${t(a.end)}</p>` : ''}<button class="btn small ghost scn-re">↺ ${t(L.replay)}</button></div>`;
        el.querySelector('.scn-re').onclick = () => { i = 0; first = 0; tried = false; draw(); };
        done(); return;
      }
      const s = a.steps[i];
      el.innerHTML = `<div class="scn"><div class="scn-top"><span>${t(L.step)} ${i + 1} ${t(L.of)} ${a.steps.length}</span><span class="scn-dots">${a.steps.map((_, k) => `<i class="${k < i ? 'ok' : k === i ? 'on' : ''}"></i>`).join('')}</span></div>
        <div class="scn-card"><div class="scn-emo" aria-hidden="true">${window.TQ_EMO ? TQ_EMO(s.emo || '🤔', 52) : (s.emo || '🤔')}</div><div class="scn-sit">${t(s.sit)}</div></div>
        <div class="scn-ch" role="group">${order[i].map(k => `<button class="scn-b" data-k="${k}">${esc(t(s.ch[k].t))}</button>`).join('')}</div><div class="fbx" aria-live="polite"></div></div>`;
      el.querySelectorAll('.scn-b').forEach(b => b.onclick = () => {
        const c = s.ch[+b.dataset.k]; const ok = !!c.ok; play(ok ? 'ok' : 'bad');
        b.classList.add(ok ? 'right' : 'wrong'); b.disabled = true;
        const fb = el.querySelector('.fbx');
        if (ok) {
          if (!tried) first++;
          el.querySelectorAll('.scn-b').forEach(x => x.disabled = true);
          fb.innerHTML = `<div class="fb good">✅ <b>${t(L.great)}</b> ${t(c.fb)}</div><p style="margin-top:10px"><button class="btn small nx">${t(L.next)} →</button></p>`;
          const nb = fb.querySelector('.nx'); nb.onclick = () => { i++; tried = false; draw(); }; nb.focus({ preventScroll: true });
        } else { tried = true; fb.innerHTML = `<div class="fb bad">❌ ${t(c.fb)} <b>${t(L.tryAgain)}</b></div>`; }
      });
    }
    draw();
  }

  /* ---------- Slider calculator with challenges ---------- */
  // a.sliders: [{id, l, min, max, step, v, unit, opts?:[labels for an index slider], toggle?:true}]
  // a.calc(vals) -> {big, small?, bar?:0..100, color?}; a.goals: [{t, test(vals,res), sol:{id:value}}]
  function calc(el, a, ctx) {
    const { t, esc, play, done } = ctx;
    const vals = {}; a.sliders.forEach(s => vals[s.id] = s.v);
    const d = a.goals.map(() => false); let fired = false;
    el.innerHTML = `<div class="calc"><div class="calc-in">${a.sliders.map(s => s.toggle
      ? `<label class="calc-tg"><input type="checkbox" data-s="${s.id}" ${s.v ? 'checked' : ''}> ${esc(t(s.l))}</label>`
      : `<div class="field"><label>${esc(t(s.l))}: <b class="cv" data-v="${s.id}"></b></label><input type="range" data-s="${s.id}" min="${s.min}" max="${s.max}" step="${s.step || 1}" value="${s.v}" aria-label="${esc(t(s.l))}"></div>`).join('')}</div>
      <div class="calc-out" aria-live="polite"></div></div><h4 style="margin:14px 0 4px">${t(L.goals)}</h4><div class="calc-goals"></div>`;
    const fmt = s => s.opts ? t(s.opts[vals[s.id]]) : `${Number(vals[s.id]).toLocaleString(ctx.lang === 'en' ? 'en-US' : ctx.lang === 'pt' ? 'pt-BR' : 'es-ES')}${s.unit ? ' ' + t(s.unit) : ''}`;
    function update() {
      a.sliders.forEach(s => { const v = el.querySelector(`[data-v="${s.id}"]`); if (v) v.textContent = fmt(s); });
      const r = a.calc(vals, t);
      el.querySelector('.calc-out').innerHTML = `<div class="calc-big" style="color:${r.color || 'var(--c)'}">${r.big}</div>${r.small ? `<div class="calc-small">${r.small}</div>` : ''}${r.bar !== undefined ? `<div class="progress calc-bar"><i style="width:${Math.max(0, Math.min(100, r.bar))}%;background:${r.color || 'var(--c)'}"></i></div>` : ''}${r.pic ? `<div class="calc-pic" aria-hidden="true">${window.TQ_EMO ? TQ_EMO(r.pic, 34) : r.pic}</div>` : ''}`;
      let changed = false;
      a.goals.forEach((g, k) => { if (!d[k] && d.slice(0, k).every(Boolean) && g.test(vals, r)) { d[k] = true; changed = true; } });
      el.querySelector('.calc-goals').innerHTML = goalList(t, a.goals, d) + (d.every(Boolean) ? `<div class="fb good">${t(L.allGoals)}</div>` : '');
      if (changed) play('ok');
      if (d.every(Boolean) && !fired) { fired = true; done(); }
    }
    el.querySelectorAll('[data-s]').forEach(inp => inp.addEventListener('input', () => { vals[inp.dataset.s] = inp.type === 'checkbox' ? (inp.checked ? 1 : 0) : +inp.value; update(); }));
    update();
  }

  /* ---------- SQL query builder on a small table ---------- */
  // a.table: {name, cols:[{k, l, num?}], rows:[{...}]}; a.goals: [{t, sol:{cols:'*'|[k], wf, wo, wv, ob, od}, test(rows, q)}]
  function query(el, a, ctx) {
    const { t, esc, play, done } = ctx; const T = a.table;
    const q = { cols: '*', wf: '', wo: '=', wv: '', ob: '', od: 'ASC' }; const d = a.goals.map(() => false); let fired = false; let lastRows = null;
    const val = (r, k) => { const v = r[k]; return Array.isArray(v) ? t(v) : v; };
    const colName = k => { const c = T.cols.find(c => c.k === k); return c ? (Array.isArray(c.l) ? t(c.l) : c.l) : k; };
    const vals = k => { const c = T.cols.find(c => c.k === k); if (c && c.num) { const mx = Math.max(...T.rows.map(r => r[k])); return Array.from({ length: mx + 1 }, (_, i) => i); } return [...new Set(T.rows.map(r => val(r, k)))].sort((x, y) => String(x).localeCompare(String(y))); };
    function sqlText() {
      const cols = q.cols === '*' ? '*' : q.cols.join(', ');
      const num = q.wf && T.cols.find(c => c.k === q.wf).num;
      return `SELECT ${cols}\nFROM ${T.name}` + (q.wf && q.wv !== '' ? `\nWHERE ${q.wf} ${q.wo} ${num ? q.wv : `'${q.wv}'`}` : '') + (q.ob ? `\nORDER BY ${q.ob} ${q.od}` : '') + ';';
    }
    function exec() {
      let rows = T.rows.slice();
      if (q.wf && q.wv !== '') {
        const num = T.cols.find(c => c.k === q.wf).num; const w = num ? +q.wv : q.wv;
        rows = rows.filter(r => { const v = val(r, q.wf); return q.wo === '=' ? v == w : q.wo === '>' ? v > w : q.wo === '<' ? v < w : v != w; });
      }
      if (q.ob) { const num = T.cols.find(c => c.k === q.ob).num; rows.sort((x, y) => { const A = val(x, q.ob), B = val(y, q.ob); const c = num ? A - B : String(A).localeCompare(String(B)); return q.od === 'ASC' ? c : -c; }); }
      return rows;
    }
    const tableHTML = (rows, cols) => `<div class="qtbl-wrap"><table class="tbl qtbl"><tr>${cols.map(k => `<th>${k === T.pk ? '🔑 ' : ''}${esc(k)}</th>`).join('')}</tr>${rows.map(r => `<tr>${cols.map(k => `<td>${esc(String(val(r, k)))}</td>`).join('')}</tr>`).join('')}</table></div>`;
    function draw() {
      const allCols = T.cols.map(c => c.k);
      el.innerHTML = `<div class="cols2"><div><div class="win"><div class="wt">🗄️ ${t(L.table)}: ${esc(T.name)} <small>${T.rows.length} ${t(L.rows)}</small></div><div class="wb">${tableHTML(T.rows, allCols)}<small>${t(L.pk)}</small></div></div></div>
        <div><div class="qb">
          <div class="field"><label>${t(L.show)}</label><div class="seg q-cols"><button data-c="*" class="${q.cols === '*' ? 'on' : ''}">${t(L.all)}</button>${allCols.map(k => `<button data-c="${k}" class="${q.cols !== '*' && q.cols.includes(k) ? 'on' : ''}">${esc(k)}</button>`).join('')}</div></div>
          <div class="field"><label>${t(L.where)}</label><div class="row q-w"><select class="q-wf" aria-label="WHERE column"><option value="">${t(L.none)}</option>${allCols.map(k => `<option ${q.wf === k ? 'selected' : ''}>${k}</option>`).join('')}</select>
            <select class="q-wo" aria-label="operator" ${q.wf ? '' : 'disabled'}>${['=', '>', '<', '!='].map(o => `<option ${q.wo === o ? 'selected' : ''}>${o}</option>`).join('')}</select>
            <select class="q-wv" aria-label="value" ${q.wf ? '' : 'disabled'}><option value=""></option>${q.wf ? vals(q.wf).map(v => `<option ${String(q.wv) === String(v) ? 'selected' : ''}>${esc(String(v))}</option>`).join('') : ''}</select></div></div>
          <div class="field"><label>${t(L.order)}</label><div class="row"><select class="q-ob" aria-label="ORDER BY"><option value="">${t(L.nosort)}</option>${allCols.map(k => `<option ${q.ob === k ? 'selected' : ''}>${k}</option>`).join('')}</select>
            <select class="q-od" aria-label="direction" ${q.ob ? '' : 'disabled'}><option value="ASC" ${q.od === 'ASC' ? 'selected' : ''}>ASC (${t(L.asc)})</option><option value="DESC" ${q.od === 'DESC' ? 'selected' : ''}>DESC (${t(L.desc)})</option></select></div></div>
          <div class="win"><div class="wt">${t(L.sql)}</div><pre class="mono q-sql">${esc(sqlText())}</pre></div>
          <p style="margin-top:10px"><button class="btn small q-run">${t(L.run)}</button></p></div></div></div>
        <div class="q-res" aria-live="polite">${lastRows ? `<h4>${t(L.result)}: ${lastRows.length} ${t(L.rows)}</h4>${tableHTML(lastRows, q.cols === '*' ? allCols : q.cols)}` : ''}</div>
        <h4 style="margin:14px 0 4px">${t(L.goals)}</h4>${goalList(t, a.goals, d)}<div class="q-fb"></div>${d.every(Boolean) ? `<div class="fb good">${t(L.allGoals)}</div>` : ''}`;
      el.querySelectorAll('.q-cols button').forEach(b => b.onclick = () => {
        const c = b.dataset.c;
        if (c === '*') q.cols = '*'; else { let s = q.cols === '*' ? [] : q.cols.slice(); s = s.includes(c) ? s.filter(x => x !== c) : s.concat(c); q.cols = s.length ? allCols.filter(k => s.includes(k)) : '*'; }
        draw();
      });
      const on = (sel, fn) => { const e = el.querySelector(sel); e.onchange = () => { fn(e.value); draw(); }; };
      on('.q-wf', v => { q.wf = v; q.wv = ''; }); on('.q-wo', v => q.wo = v); on('.q-wv', v => q.wv = v); on('.q-ob', v => q.ob = v); on('.q-od', v => q.od = v);
      el.querySelector('.q-run').onclick = () => {
        lastRows = exec(); const k = d.indexOf(false);
        let msg = '';
        if (k >= 0) { if (a.goals[k].test(lastRows, q)) { d[k] = true; play('ok'); } else { play('bad'); msg = `<div class="fb bad">${t(L.notYet)}</div>`; } }
        else play('click');
        draw(); el.querySelector('.q-fb').innerHTML = msg;
        if (d.every(Boolean) && !fired) { fired = true; done(); }
      };
    }
    draw();
  }

  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { hands: L });
  window.WIDGETS = Object.assign(window.WIDGETS || {}, { scenario, calc, query });
})();
