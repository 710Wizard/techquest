/* Beta 1.2: reusable "admin console" lab builder. A lab is data: tabs, a window title and missions. Each mission shows
   one or more info cards (a mock portal screen: tables, logs, settings) and a form of fields. Field types:
     sel   : a dropdown; ok = the right value; bad = { value: why it's wrong }
     multi : checkboxes; ok = the exact set of right values; bad = { value: why it shouldn't be ticked }
     text  : free text; ok = a RegExp; badText = why it's wrong
     order : put steps in order with dropdowns; ok = the step keys in the right order
   Missions can also add buttons that must be pressed first (need: [{ k, label, out }]), which reveal output cards.
   All state is saved per mission; "Reset" restores that mission; earlier missions are auto-solved when you jump ahead. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const { shell, missions } = V9._lab;
  const C = { choose: TL(`(choose)|(escolha)|(elige)`), save: TL(`Save|Salvar|Guardar`), saved: TL(`Saved.|Salvo.|Guardado.`), step: TL(`Step|Passo|Paso`), notYet: TL(`Fill in every field.|Preencha todos os campos.|Completa todos los campos.`), press: TL(`Run the required action first:|Faça antes a ação necessária:|Haz primero la acción necesaria:`) };
  const tx = (A, x) => (x == null ? '' : typeof x === 'string' ? x : A.t(x));
  const same = (a, b) => a.length === b.length && a.every(x => b.includes(x));
  function okField(f, v) {
    if (f.type === 'multi') return same(v || [], f.ok);
    if (f.type === 'order') return (v || []).join('|') === f.ok.join('|');
    if (f.type === 'text') return f.ok.test(String(v || '').trim());
    return v === f.ok;
  }
  function solved(f) { return f.type === 'multi' || f.type === 'order' ? f.ok.slice() : f.type === 'text' ? f.sol : f.ok; }

  V9.formLab = function (def) {
    V9.LABS[def.id] = { ic: '', t: def.t, d: def.d, run($app, A, lab) {
      const M0 = def.missions; let st, tab = def.missions[0].tab, msg = null;
      const fresh = () => ({ v: M0.map(() => ({})), pressed: M0.map(() => []) });
      const fill = (st, k) => { M0[k].fields.forEach(f => { st.v[k][f.k] = solved(f); }); st.pressed[k] = (M0[k].need || []).map(n => n.k); };
      const reset = k => { st = fresh(); for (let j = 0; j < k; j++) fill(st, j); msg = null; };
      reset(0);
      const fieldWhy = (A, m, k) => {
        const vals = st.v[k];
        const miss = (m.need || []).filter(n => !st.pressed[k].includes(n.k));
        if (miss.length) return [`${A.t(C.press)} ${miss.map(n => A.t(n.label)).join(', ')}`];
        for (const f of m.fields) {
          const v = vals[f.k];
          if (v == null || v === '' || (Array.isArray(v) && f.type === 'order' && v.some(x => !x))) return C.notYet;
          if (okField(f, v)) continue;
          if (f.type === 'multi') { const extra = (v || []).find(x => !f.ok.includes(x)); if (extra && f.bad && f.bad[extra]) return f.bad[extra]; return f.missing || m.why || C.notYet; }
          if (f.type === 'text') return f.badText || m.why || C.notYet;
          if (f.type === 'order') return f.badOrder || m.why || C.notYet;
          return (f.bad && f.bad[v]) || m.why || C.notYet;
        }
        return m.why || C.notYet;
      };
      const M = M0.map((m, k) => ({ t: m.t, hint: m.hint, win: m.win,
        check: () => (m.need || []).every(n => st.pressed[k].includes(n.k)) && m.fields.every(f => okField(f, st.v[k][f.k])),
        why: () => fieldWhy(A, m, k),
        setup: force => { if (force || k === 0 || !M0.slice(0, k).every((mm, j) => (mm.need || []).every(n => st.pressed[j].includes(n.k)) && mm.fields.every(f => okField(f, st.v[j][f.k])))) reset(k); tab = m.tab; msg = null; } }));
      const el = shell($app, A, lab, '');
      let curK = 0;
      missions(el, A, def.id, M, (body, m) => {
        curK = M.indexOf(m); const mk = curK; const md = M0[mk];
        const say = (ok, t) => { msg = [ok, t]; A.play(ok ? 'ok' : 'bad'); };
        const paint = () => {
          const vals = st.v[mk];
          const opts = (f, cur) => [['', C.choose]].concat(f.o).map(([v, l]) => `<option value="${A.esc(v)}" ${String(v) === String(cur) ? 'selected' : ''}>${A.esc(tx(A, l))}</option>`).join('');
          const fieldHtml = f => {
            const v = vals[f.k];
            if (f.type === 'multi') return `<fieldset class="fl-f"><legend>${A.esc(tx(A, f.l))}</legend>${f.o.map(([ov, ol]) => `<label class="row"><input type="checkbox" data-mf="${f.k}" value="${A.esc(ov)}" ${(v || []).includes(ov) ? 'checked' : ''}> ${A.esc(tx(A, ol))}</label>`).join('')}</fieldset>`;
            if (f.type === 'text') return `<label class="fl-f">${A.esc(tx(A, f.l))}<input class="mono" data-tf="${f.k}" value="${A.esc(v || '')}" placeholder="${A.esc(tx(A, f.ph) || '')}" autocomplete="off" spellcheck="false"></label>`;
            if (f.type === 'order') { const arr = v || f.ok.map(() => ''); return `<fieldset class="fl-f"><legend>${A.esc(tx(A, f.l))}</legend>${f.ok.map((_, i) => `<label class="fl-o">${A.t(C.step)} ${i + 1} <select data-of="${f.k}" data-i="${i}">${opts(f, arr[i])}</select></label>`).join('')}</fieldset>`; }
            return `<label class="fl-f">${A.esc(tx(A, f.l))} <select data-sf="${f.k}">${opts(f, v)}</select></label>`;
          };
          const cards = (md.cards || []).map(c => `<div class="dr-form fl-card">${c.h ? `<b>${A.esc(tx(A, c.h))}</b>` : ''}${typeof c.html === 'function' ? c.html(A) : tx(A, c.html)}</div>`).join('');
          const needs = (md.need || []).map(n => `<div class="fl-need"><button class="btn small ${st.pressed[mk].includes(n.k) ? 'ghost' : ''}" data-need="${n.k}">${A.esc(A.t(n.label))}</button>${st.pressed[mk].includes(n.k) && n.out ? `<div class="fl-out">${typeof n.out === 'function' ? n.out(A) : tx(A, n.out)}</div>` : ''}</div>`).join('');
          body.innerHTML = `<div class="win"><div class="win-bar">${UIC(def.icon || 'window', 16)} ${A.esc(tx(A, def.bar))} <small>(${A.t(TL(`practice copy, offline|cópia de treino, offline|copia de práctica, sin conexión`))})</small></div><div class="win-tabs">${def.tabs.map(([k, t]) => `<button data-tab="${k}" class="${tab === k ? 'on' : ''}">${A.esc(tx(A, t))}</button>`).join('')}</div><div class="win-a">${tab === md.tab ? `${cards}${needs}<div class="dr-form fl-form">${md.fields.map(fieldHtml).join('')}<button class="btn small fl-save">${A.t(C.save)}</button></div>` : `<div class="dr-form"><p class="muted">${A.esc(tx(A, (def.idle || {})[tab]) || A.t(TL(`Nothing to do on this tab for this mission.|Nada a fazer nesta aba nesta missão.|Nada que hacer en esta pestaña en esta misión.`)))}</p></div>`}${msg ? `<div class="fb ${msg[0] ? 'good' : 'bad'}">${A.t(msg[1])}</div>` : ''}</div></div>`;
          const all = (s, f) => body.querySelectorAll(s).forEach(f);
          all('[data-tab]', b => b.onclick = () => { tab = b.dataset.tab; msg = null; paint(); });
          all('[data-sf]', s => s.onchange = () => { vals[s.dataset.sf] = s.value; });
          all('[data-tf]', s => s.oninput = () => { vals[s.dataset.tf] = s.value; });
          all('[data-mf]', c => c.onchange = () => { const k = c.dataset.mf; vals[k] = [...body.querySelectorAll(`[data-mf="${k}"]`)].filter(x => x.checked).map(x => x.value); });
          all('[data-of]', s => s.onchange = () => { const k = s.dataset.of; const f = md.fields.find(x => x.k === k); const arr = (vals[k] || f.ok.map(() => '')).slice(); arr[+s.dataset.i] = s.value; vals[k] = arr; });
          all('[data-need]', b => b.onclick = () => { if (!st.pressed[mk].includes(b.dataset.need)) st.pressed[mk].push(b.dataset.need); msg = null; paint(); });
          const sv = body.querySelector('.fl-save'); if (sv) sv.onclick = () => { say(1, C.saved); paint(); };
        };
        paint();
      });
      V9['_' + def.id] = { get st() { return st; } };
    } };
  };
  V9.formLab.okField = okField;
})();
