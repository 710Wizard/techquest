/* v8 content kit: compact builder for the new modules and the Career section.
   Strings are written "English|Português|Español" and split into [en, pt, es]. */
(function () {
  const L = s => { if (Array.isArray(s)) return s; const p = String(s).split('|'); return [p[0], p[1] || p[0], p[2] || p[1] || p[0]]; };
  const H = ["🔎 How it really works", "🔎 Como funciona de verdade", "🔎 Cómo funciona de verdad"];
  const NX = {
    h: ["🚀 Next step: free official training", "🚀 Próximo passo: treinamento oficial grátis", "🚀 Siguiente paso: formación oficial gratis"],
    intro: ["Ready for more? These courses are free. Many give a certificate or badge you can add to your résumé.", "Quer mais? Estes cursos são grátis. Muitos dão certificado ou selo para colocar no currículo.", "¿Quieres más? Estos cursos son gratis. Muchos dan un certificado o insignia para tu currículum."],
    upd: ["🗓️ Updated for", "🗓️ Atualizado para", "🗓️ Actualizado para"],
    ms: ["📄 Parts of this lesson are adapted and translated from Microsoft Learn, licensed CC BY 4.0. Changes were made for new learners.", "📄 Partes desta lição foram adaptadas e traduzidas do Microsoft Learn, licença CC BY 4.0. Fizemos mudanças para quem está começando.", "📄 Partes de esta lección se adaptaron y tradujeron de Microsoft Learn, licencia CC BY 4.0. Se hicieron cambios para quienes empiezan."],
    code: ["📄 This lesson is adapted from Code.org curriculum ideas, licensed CC BY-NC-SA 4.0. This adapted lesson is shared under the same license (free, non-commercial).", "📄 Esta lição é adaptada de ideias do currículo do Code.org, licença CC BY-NC-SA 4.0. Esta versão é compartilhada com a mesma licença (grátis, não comercial).", "📄 Esta lección está adaptada de ideas del currículo de Code.org, licencia CC BY-NC-SA 4.0. Esta versión se comparte con la misma licencia (gratis, no comercial)."],
    own: ["📄 Original TechQuest lesson. It teaches the same goals as the official exam objectives, in our own words.", "📄 Lição original do TechQuest. Ensina os mesmos objetivos das provas oficiais, com nossas palavras.", "📄 Lección original de TechQuest. Enseña los mismos objetivos de los exámenes oficiales, con nuestras palabras."],
    data: ["📶 Tip: open links on Wi-Fi to save mobile data.", "📶 Dica: abra os links no Wi-Fi para economizar dados móveis.", "📶 Consejo: abre los enlaces con Wi-Fi para ahorrar datos."],
  };
  const tri = f => [0, 1, 2].map(f);
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const nextCard = (N, up, lic) => ({ h: NX.h, nx: 1, p: tri(li => `<div class="nx-card"><p>${NX.intro[li]}</p><ul>${N.map(([n, u]) => `<li>🆓 <a href="${u}" target="_blank" rel="noopener">${esc(L(n)[li])}</a></li>`).join('')}</ul><p class="nx-up"><b>${NX.upd[li]}:</b> ${esc(L(up)[li])}</p><p class="nx-lic">${NX[lic || 'own'][li]}</p><p class="nx-data">${NX.data[li]}</p></div>`) });
  window.TQ_NEXT = nextCard;

  const mkAct = a => {
    if (!a || !a.type) return a;
    const c = Object.assign({}, a);
    ['title', 'intro', 'ask', 'doneTxt', 'end', 'inst'].forEach(k => { if (c[k]) c[k] = L(c[k]); });
    if (c.buckets) c.buckets = c.buckets.map(L);
    if (c.type === 'sort') c.items = c.items.map(([t, b]) => ({ t: L(t), b }));
    if (c.type === 'order') c.items = c.items.map(L);
    if (c.type === 'match') c.pairs = c.pairs.map(([x, y]) => [L(x), L(y)]);
    if (c.type === 'flags') { c.parts = c.parts.map(([t, f, w]) => (f ? { t: L(t), flag: 1, why: L(w) } : { t: L(t), why: L(w) })); if (c.head) c.head = c.head.map(L); c.frame = c.frame || 'screen'; }
    if (c.type === 'type') c.qs = c.qs.map(([q, ans, show, e]) => ({ q: L(q), ans, show: L(show || ans[0]), e: e ? L(e) : undefined }));
    if (c.type === 'scenario') c.steps = c.steps.map(s => ({ emo: s.emo, sit: L(s.sit), ch: s.ch.map(([t, fb, ok]) => (ok ? { t: L(t), fb: L(fb), ok: 1 } : { t: L(t), fb: L(fb) })) }));
    c.icon = c.icon || ({ sort: '🧩', order: '🔢', match: '🔗', flags: '🚩', type: '⌨️', scenario: '🧭' })[c.type];
    return c;
  };
  window.TQ_ACT = mkAct;

  const COLORS = ['#1E3A8A', '#0F766E', '#7C2D12', '#4C1D95', '#065F46', '#831843'];
  // Build three simple animated scenes from [emoji, caption, [extra emojis]]
  // First sentence of a caption, cut cleanly at a word with an ellipsis (keeps "S.M.A.R.T." and "e.g." intact)
  const shortCap = (c, max) => { max = max || 66; let x = String(c).replace(/\s+/g, ' ').trim(); const m = x.match(/^.*?(?<=[a-z0-9)\]"'%»])[.!?;](?=\s|$)/); if (m) x = m[0].replace(/[.;]$/, ''); if (x.length > max) { x = x.slice(0, max - 1); x = x.slice(0, x.lastIndexOf(' ')).replace(/[,:;–-]$/, '') + '…'; } return x; };
  // Greedy word wrap into at most `rows` lines of about `n` characters
  const wrap = (x, n, rows) => { const out = []; let cur = ''; String(x).split(' ').forEach(w => { if ((cur + ' ' + w).trim().length > n && cur) { out.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); }); if (cur) out.push(cur); if (out.length > rows) { const keep = out.slice(0, rows); keep[rows - 1] = keep[rows - 1].replace(/[,.;:]?$/, '') + '…'; return keep; } return out; };
  // Beta 1.2 explainer layout: icon tile on the left, headline on the right, related icons as a row of chips
  const mkVideo = (id, V, title, icon) => {
    const { e, t, b } = window.V; let ci = id.length % COLORS.length;
    VIDEOS[id] = V.map(([emo, cap, ex], k) => {
      const extra = (ex || []).slice(0, 3);
      const txt = k === 0 ? title : L(cap).map(c => shortCap(c, 120));
      const longest = Math.max(...txt.map(x => String(x).length));
      const big = k === 0 ? (longest > 44 ? 26 : 30) : (longest > 80 ? 20 : longest > 48 ? 22 : 25);
      const per = Math.floor(318 / (big * .55)), rows = k === 0 ? 3 : 4;
      const lines = txt.map(x => wrap(x, per, rows)); const n = Math.max(...lines.map(l => l.length));
      const lh = big * 1.28, top = 172 - (n - 1) * lh / 2 - (extra.length ? 26 : 0);
      const items = [e(emo, 150, 172, { s: 92, a: 'pulse' }), b(290, top - lh * .5 - 18, 36, 4, '#FBBF24', { rx: 2, d: .2 })];
      for (let r = 0; r < n; r++) items.push(t([0, 1, 2].map(li => lines[li][r] || ''), 290, top + r * lh, { s: big, b: true, c: '#F8FAFC', anchor: 'start', d: .3 + r * .12 }));
      extra.forEach((x, j) => items.push(e(x, 308 + j * 52, top + (n - 1) * lh + 50, { s: 24, d: .7 + j * .2 })));
      if (k > 0) items.push(t(title.map(x => shortCap(x, 44)), 290, 40, { s: 14, b: false, c: '#94A3B8', anchor: 'start', d: .1 }));
      if (k > 0 && icon) items.push(e(icon, 268, 40, { s: 14, d: .1 }));
      return { bg: COLORS[(ci + k) % COLORS.length], cap: L(cap), items };
    });
  };

  /* TQ_MOD(sectionId, afterId|null, spec) */
  window.TQ_MOD = function (secId, after, s) {
    const sec = COURSE.sections.find(x => x.id === secId); if (!sec) return;
    const lesson = s.L.map(([h, p, fact, more]) => { const c = { h: L(h), p: L(p) }; if (fact) c.fact = L(fact); if (more) c.more = L(more); return c; });
    if (s.D) {
      const d = s.D; const deep = { intro: L(d.intro), an: L(d.an), steps: d.steps.map(L), ex: L(d.ex), oops: L(d.oops), tip: L(d.tip) };
      lesson.splice(Math.min(lesson.length, s.Dat || 1), 0, { h: H, deep, try: mkAct(s.T) });
    }
    if (s.N) lesson.push(nextCard(s.N, s.up || 'Nov 2026|Nov 2026|Nov 2026', s.lic));
    const mod = {
      id: s.id, icon: s.icon, min: s.min || 15, title: L(s.t), sub: L(s.s), lesson,
      act: (s.A || []).map(mkAct),
      quiz: s.Q.map(([q, o, a, e]) => ({ q: L(q), o: o.map(L), a, e: L(e) })),
    };
    if (s.tq) mod.tq = [{ ty: 'type', q: L(s.tq[0]), ans: s.tq[1], e: L(s.tq[2]) }];
    if (s.upd) mod.upd = L(s.upd);
    const i = after ? sec.modules.findIndex(m => m.id === after) : -1;
    if (i >= 0) sec.modules.splice(i + 1, 0, mod); else sec.modules.push(mod);
    if (s.V) mkVideo(s.id, s.V, mod.title, s.icon);
    if (s.G) { s.G.forEach(([w, d]) => GLOSSARY.push([L(w), L(d)])); GLOSSARY.sort((a, b) => a[0][0].localeCompare(b[0][0])); }
    if (s.RW && window.TQ_RWCARD) { const k = mod.lesson.findIndex(c => c.nx); const tmp = { id: mod.id, lesson: [] }; window.TQ_RWCARD(tmp, s.RW); mod.lesson.splice(k < 0 ? mod.lesson.length : k, 0, ...tmp.lesson); }
    return mod;
  };
  window.TQ_L = L;
})();
