/* Beta 1.4: search everything from one box (lessons, book chapters and their sections, labs, glossary, pages).
   Opens from the search button in the top bar, Ctrl/Cmd+K or "/". Works offline for everything already in the app;
   chapter section titles are added once the book indexes have been downloaded. */
(function () {
  const L = {
    ph: ['Search lessons, chapters, labs, terms…', 'Buscar lições, capítulos, laboratórios, termos…', 'Buscar lecciones, capítulos, laboratorios, términos…'],
    title: ['Search', 'Buscar', 'Buscar'], close: ['Close', 'Fechar', 'Cerrar'],
    none: ['No results. Try fewer or different words.', 'Nenhum resultado. Tente menos palavras ou outras.', 'Sin resultados. Prueba con menos palabras o con otras.'],
    hint: ['Type at least 2 letters. Tip: press / or Ctrl+K to search from anywhere.', 'Digite pelo menos 2 letras. Dica: tecle / ou Ctrl+K para buscar de qualquer lugar.', 'Escribe al menos 2 letras. Consejo: pulsa / o Ctrl+K para buscar desde cualquier lugar.'],
    kinds: { m: ['Lesson', 'Lição', 'Lección'], c: ['Chapter', 'Capítulo', 'Capítulo'], s: ['Section', 'Seção', 'Sección'], l: ['Lab', 'Laboratório', 'Laboratorio'], g: ['Glossary', 'Glossário', 'Glosario'], p: ['Page', 'Página', 'Página'] },
  };
  const en = x => (Array.isArray(x) ? x[0] : '');
  const norm = s => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const secCache = {};
  function loadSections(A) {
    const lang = A.S.lang; if (!window.V11 || secCache[lang]) return;
    secCache[lang] = [];
    (V11.VOLLIST || []).forEach(v => {
      if (!/^https?:$/.test(location.protocol)) return;
      fetch(`book/${v.v}/${lang}/index.json`).then(r => (r.ok ? r.json() : null)).then(ix => {
        if (!ix || !ix.chapters) return;
        ix.chapters.forEach(c => (c.sec || []).forEach(s => secCache[lang].push({ k: 's', t: s.t, sub: `${A.t(v.l)} · ${A.t(L.kinds.c)} ${c.n}: ${c.title}`, go: v.pfx + c.n })));
      }).catch(() => {});
    });
  }
  function items(A) {
    const out = [];
    A.MODS.forEach(x => out.push({ k: 'm', t: A.t(x.m.title), sub: A.t(x.s.title), alt: en(x.m.title), go: 'm-' + x.m.id }));
    (window.V11 && V11.VOLLIST || []).forEach(v => (v.titles || []).forEach((tt, i) => out.push({ k: 'c', t: A.t(tt), sub: `${A.t(v.l)} · ${A.t(L.kinds.c)} ${i + 1}`, alt: en(tt), go: v.pfx + (i + 1) })));
    (secCache[A.S.lang] || []).forEach(x => out.push(x));
    Object.keys((window.V9 && V9.LABS) || {}).forEach(k => { const lb = V9.LABS[k]; out.push({ k: 'l', t: A.t(lb.t), sub: A.t(lb.d || ''), alt: en(lb.t), go: 'lab-' + k }); });
    (window.GLOSSARY || []).forEach(g => out.push({ k: 'g', t: A.t(g[0]), sub: A.t(g[1] || ''), alt: en(g[0]) + ' ' + en(g[1]), go: 'glossary' }));
    [['coverage', ['Practice exams and exam coverage', 'Simulados e cobertura das provas', 'Exámenes de práctica y cobertura']], ['review', ['Spaced review', 'Revisão espaçada', 'Repaso espaciado']], ['library', ['TechQuest Library', 'Biblioteca TechQuest', 'Biblioteca TechQuest']], ['arcade', ['Arcade games', 'Jogos do fliperama', 'Juegos arcade']], ['trophies', ['Progress, level and badges', 'Progresso, nível e medalhas', 'Progreso, nivel e insignias']], ['careers', ['IT careers', 'Carreiras em TI', 'Carreras en TI']], ['toolkit', ['Toolkit: fixes and cheat sheets', 'Kit de ferramentas: soluções e resumos', 'Caja de herramientas: soluciones y resúmenes']], ['certs', ['Certification map', 'Mapa de certificações', 'Mapa de certificaciones']], ['certificate', ['Your certificate', 'Seu certificado', 'Tu certificado']], ['glossary', ['Glossary', 'Glossário', 'Glosario']]].forEach(([g, tt]) => out.push({ k: 'p', t: A.t(tt), sub: '', go: g }));
    return out;
  }
  function find(A, q) {
    const words = norm(q).split(/\s+/).filter(Boolean); if (!words.length) return [];
    const res = [];
    items(A).forEach(x => {
      const nt = norm(x.t), ns = norm(x.sub) + ' ' + norm(x.alt);
      if (!words.every(w => nt.includes(w) || ns.includes(w))) return;
      let score = words.reduce((s, w) => s + (nt.startsWith(w) ? 6 : nt.includes(w) ? 3 : 1), 0);
      if ({ m: 1, c: 1, l: 1 }[x.k]) score += 1;
      res.push([score, x]);
    });
    const seen = new Set();
    return res.sort((a, b) => b[0] - a[0]).map(r => r[1]).filter(x => { const key = x.k + '|' + x.go + '|' + x.t; if (seen.has(key)) return false; seen.add(key); return true; }).slice(0, 40);
  }
  let last = null;
  function open(A) {
    if (document.querySelector('.srch')) return;
    loadSections(A); last = document.activeElement;
    const d = document.createElement('div'); d.className = 'srch'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', A.t(L.title));
    d.innerHTML = `<div class="srch-box"><div class="srch-in">${UIC('search', 20)}<input type="search" class="srch-q" placeholder="${A.esc(A.t(L.ph))}" aria-label="${A.esc(A.t(L.title))}" autocomplete="off" spellcheck="false"><button type="button" class="srch-x" aria-label="${A.esc(A.t(L.close))}">${UIC('x', 20)}</button></div><div class="srch-out" aria-live="polite"><p class="muted">${A.t(L.hint)}</p></div></div>`;
    document.body.appendChild(d); document.body.classList.add('srch-open');
    const q = d.querySelector('.srch-q'), out = d.querySelector('.srch-out');
    const close = () => { d.remove(); document.body.classList.remove('srch-open'); if (last && last.focus) try { last.focus({ preventScroll: true }); } catch (e) {} };
    const draw = () => {
      const v = q.value.trim();
      if (v.length < 2) { out.innerHTML = `<p class="muted">${A.t(L.hint)}</p>`; return; }
      const r = find(A, v);
      out.innerHTML = r.length ? `<ul class="srch-list">${r.map(x => `<li><button type="button" class="srch-it" data-go="${A.esc(x.go)}"><span class="srch-k k-${x.k}">${A.esc(A.t(L.kinds[x.k]))}</span><span class="srch-tx"><b>${A.esc(x.t)}</b>${x.sub ? `<small>${A.esc(x.sub.length > 110 ? x.sub.slice(0, 107) + '…' : x.sub)}</small>` : ''}</span></button></li>`).join('')}</ul>` : `<p class="muted">${A.t(L.none)}</p>`;
      out.querySelectorAll('.srch-it').forEach(b => b.onclick = () => { close(); A.go(b.dataset.go); });
    };
    let tmr = null; q.oninput = () => { clearTimeout(tmr); tmr = setTimeout(draw, 90); };
    d.querySelector('.srch-x').onclick = close;
    d.addEventListener('click', e => { if (e.target === d) close(); });
    d.addEventListener('keydown', e => {
      if (e.key === 'Escape') { e.preventDefault(); close(); return; }
      const its = [...d.querySelectorAll('.srch-it')]; if (!its.length) return;
      const i = its.indexOf(document.activeElement);
      if (e.key === 'ArrowDown') { e.preventDefault(); (its[i + 1] || its[0]).focus(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); if (i <= 0) q.focus(); else its[i - 1].focus(); }
      else if (e.key === 'Enter' && document.activeElement === q) { e.preventDefault(); its[0].click(); }
      else if (e.key === 'Tab') { const f = [q, ...its, d.querySelector('.srch-x')]; const j = f.indexOf(document.activeElement); if (e.shiftKey && j <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && j === f.length - 1) { e.preventDefault(); q.focus(); } }
    });
    setTimeout(() => q.focus(), 30);
  }
  document.addEventListener('keydown', e => {
    if (!window.__TQ) return;
    const typing = /^(INPUT|TEXTAREA|SELECT)$/.test((e.target && e.target.tagName) || '') || (e.target && e.target.isContentEditable);
    if (((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') || (e.key === '/' && !typing)) { e.preventDefault(); open(window.__TQ.api); }
  });
  window.TQ_SEARCH = { open, find };
})();
