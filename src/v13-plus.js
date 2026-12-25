/* v13 "1% better": daily goal ring, mistakes notebook, share cards, easier reading font, key-term pop-ups,
   reading position memory, minutes left and a sleep timer for the audiobook. Everything stays on this device. */
(function () {
  const TL = s => s.split('|');
  const X = {
    today: TL('Today|Hoje|Hoy'), of: TL('of|de|de'), min: TL('min|min|min'), goalTap: TL('Tap to change your daily goal|Toque para mudar sua meta diária|Toca para cambiar tu meta diaria'),
    goalHit: TL('Daily goal reached. +10 XP|Meta diária alcançada. +10 XP|Meta diaria alcanzada. +10 XP'), goalSet: TL('Daily goal|Meta diária|Meta diaria'),
    mbT: TL('Mistakes notebook|Caderno de erros|Cuaderno de errores'), mbCard: TL('questions to retry|questões para refazer|preguntas para repetir'),
    mbIntro: TL('Every question you get wrong in a quiz, chapter quiz or practice exam is saved here. Answer it right twice in a row and it leaves the notebook.|Toda questão que você erra num quiz, quiz de capítulo ou simulado fica guardada aqui. Acerte duas vezes seguidas e ela sai do caderno.|Cada pregunta que fallas en un cuestionario, cuestionario de capítulo o examen de práctica se guarda aquí. Acierta dos veces seguidas y sale del cuaderno.'),
    mbEmpty: TL('No mistakes saved. Answer some quizzes and come back.|Nenhum erro guardado. Responda alguns quizzes e volte.|No hay errores guardados. Responde algunos cuestionarios y vuelve.'),
    mbGo: TL('Retry my mistakes|Refazer meus erros|Repetir mis errores'), mbMissed: TL('missed|errou|fallada'), mbTimes: TL('times|vezes|veces'), mbRight: TL('right in a row|certas seguidas|aciertos seguidos'),
    mbDone: TL('Round finished|Rodada concluída|Ronda terminada'), mbLeft: TL('still in the notebook|ainda no caderno|siguen en el cuaderno'), home: TL('Home|Início|Inicio'),
    left: TL('min left|min restantes|min restantes'), readDone: TL('read|lido|leído'), resumed: TL('Back where you stopped.|De volta onde você parou.|De vuelta donde lo dejaste.'), toTop: TL('Start from the top|Começar do início|Empezar desde el inicio'),
    sleep: TL('Sleep timer|Timer para dormir|Temporizador para dormir'), sleepOff: TL('off|desligado|apagado'), sleepOn: TL('Narration will stop in|A narração vai parar em|La narración se detendrá en'), sleepEnd: TL('Sleep timer: narration stopped.|Timer: narração parada.|Temporizador: narración detenida.'),
    inCh: TL('In this chapter|Neste capítulo|En este capítulo'), goTo: TL('Go to it|Ir até lá|Ir allí'), close: TL('Close|Fechar|Cerrar'), glossary: TL('Glossary|Glossário|Glosario'), tapTerm: TL('Tap a term to see what it means.|Toque num termo para ver o que significa.|Toca un término para ver qué significa.'),
    easy: TL('Easier-to-read text (wider letters and spacing)|Texto mais fácil de ler (letras e espaços mais largos)|Texto más fácil de leer (letras y espacios más amplios)'),
    shareT: TL('Share your progress|Compartilhe seu progresso|Comparte tu progreso'), share: TL('Share|Compartilhar|Compartir'), save: TL('Save image|Salvar imagem|Guardar imagen'),
    chDone: TL('Chapter finished|Capítulo concluído|Capítulo terminado'), exPass: TL('Practice exam passed|Simulado aprovado|Examen de práctica aprobado'), score: TL('Score|Nota|Puntuación'),
    shareMsg: TL('I am learning IT with TechQuest.|Estou aprendendo TI com o TechQuest.|Estoy aprendiendo TI con TechQuest.'), shareAsk: TL('Nice work! Share it?|Mandou bem! Quer compartilhar?|¡Buen trabajo! ¿Lo compartes?')
  };
  let A = null;
  const t = v => A ? A.t(v) : v[0];
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const ls = { get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };

  // ---------- daily goal ring (minutes of active study today)
  const dkey = () => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  function day() { const S = A.S; if (!S.day || S.day.d !== dkey()) S.day = { d: dkey(), s: 0, hit: 0 }; return S.day; }
  const goal = () => (A && +A.S.goal) || 10;
  let lastAct = Date.now(), savedAt = 0;
  function active() {
    if (document.hidden) return false;
    if (Date.now() - lastAct < 60000) return true;
    try { const el = window.FX && FX.audioEl && FX.audioEl(); if (el && el.src && !el.paused) return true; if (window.speechSynthesis && speechSynthesis.speaking) return true; } catch (e) {}
    return false;
  }
  function tick() {
    if (!A || !active()) return;
    const D = day(); D.s += 15;
    if (!D.hit && D.s >= goal() * 60) { D.hit = 1; try { A.addXP && A.addXP(10); A.play && A.play('win'); A.toast && A.toast('🎯 ' + t(X.goalHit)); } catch (e) {} A.save(); savedAt = Date.now(); }
    else if (Date.now() - savedAt > 60000) { A.save(); savedAt = Date.now(); }
    updRing();
  }
  function ringSvg(p, s) { const r = s / 2 - 5, c = 2 * Math.PI * r; return `<svg width="${s}" height="${s}" viewBox="0 0 ${s} ${s}" aria-hidden="true"><circle cx="${s / 2}" cy="${s / 2}" r="${r}" fill="none" stroke="rgba(148,163,184,.3)" stroke-width="6"/><circle cx="${s / 2}" cy="${s / 2}" r="${r}" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-dasharray="${(c * Math.min(1, p)).toFixed(1)} ${c.toFixed(1)}" transform="rotate(-90 ${s / 2} ${s / 2})"/></svg>`; }
  function ringInner() { const D = day(); const m = Math.floor(D.s / 60), g = goal(); return `<span class="v13-ring ${D.hit ? 'hit' : ''}">${ringSvg(D.s / (g * 60), 44)}<i>${D.hit ? '✓' : Math.min(99, m)}</i></span><span class="v13-gt"><b>${t(X.today)}: ${Math.min(m, 999)} ${t(X.of)} ${g} ${t(X.min)}</b><small>${t(X.goalTap)}</small></span>`; }
  function updRing() { document.querySelectorAll('.v13-goal').forEach(b => { b.innerHTML = ringInner(); }); }

  // ---------- mistakes notebook
  const qmap = () => (window.V9 && V9.qmap ? V9.qmap(A) : new Map());
  function mbHook(key, ok) {
    if (!A || !key) return; const S = A.S; S.mbook = S.mbook || {};
    const e = S.mbook[key];
    if (!ok) S.mbook[key] = { w: (e ? e.w : 0) + 1, s: 0, at: Date.now() };
    else if (e) { e.s = (e.s || 0) + 1; if (e.s >= 2) delete S.mbook[key]; }
  }
  function mbItems() {
    const S = A.S; const mb = S.mbook || {}; const keys = Object.keys(mb); if (!keys.length) return [];
    const out = []; for (const [q, k] of qmap()) if (mb[k]) out.push({ q, k, e: mb[k] });
    return out.sort((a, b) => b.e.w - a.e.w || b.e.at - a.e.at);
  }
  function mbCount() { return A && A.S.mbook ? Object.keys(A.S.mbook).length : 0; }
  function mistakes($app) {
    const items = mbItems(); const UIC = window.UIC || (() => '');
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="home">${UIC('home', 16)} ${t(X.home)}</button> › <span>${t(X.mbT)}</span></div>
      <h1>${t(X.mbT)}</h1><p class="lead">${t(X.mbIntro)}</p>
      <div class="panel v13-mbbox">${items.length ? `<p><b>${items.length}</b> ${t(X.mbCard)}</p><button class="btn v13-mbgo">${t(X.mbGo)} →</button>` : `<p>${t(X.mbEmpty)}</p>`}</div>
      ${items.length ? `<div class="panel"><ol class="v13-mblist">${items.slice(0, 40).map(o => `<li>${esc(t(o.q.q))} <small class="muted">· ${t(X.mbMissed)} ${o.e.w} ${t(X.mbTimes)}${o.e.s ? ` · ${o.e.s} ${t(X.mbRight)}` : ''}</small></li>`).join('')}</ol></div>` : ''}</div>`;
    A.bindGo($app);
    const go = $app.querySelector('.v13-mbgo'); if (go) go.onclick = () => run($app.querySelector('.v13-mbbox'));
    function run(el) {
      const qs = A.shuffle(mbItems().map(o => o.q)).slice(0, 10); if (!qs.length) { mistakes($app); return; }
      A.runQuiz(el, qs, (sc, total) => {
        A.save(); if (sc === total) { A.play && A.play('win'); A.confetti && A.confetti(); }
        el.innerHTML = `<div class="fb ${sc >= total * 0.7 ? 'good' : 'bad'}">🏁 ${t(X.mbDone)}: ${sc} / ${total}</div><p>${mbCount()} ${t(X.mbLeft)}</p><p class="row"><button class="btn v13-again">${t(X.mbGo)}</button><button class="btn ghost" data-go="home">${t(X.home)}</button></p>`;
        A.bindGo(el); const ag = el.querySelector('.v13-again'); if (ag) ag.onclick = () => mistakes($app);
      });
    }
  }
  function homeCards() {
    if (!A) return '';
    const n = mbCount();
    return `<div class="v13-row"><button class="v13-goal" data-v13="goal" aria-label="${esc(t(X.goalSet))}">${ringInner()}</button>${n ? `<button class="v13-mb" data-go="mistakes"><span class="v13-mbic">${window.UIC ? UIC('bookOpen', 24) : ''}</span><span><b>${t(X.mbT)}</b><small>${n} ${t(X.mbCard)}</small></span><span aria-hidden="true">→</span></button>` : ''}</div>`;
  }

  // ---------- settings: easier reading and daily goal
  function applyEasy() { document.documentElement.classList.toggle('easy-read', !!(A && A.S.easy)); }
  function settingsHtml() {
    const S = A.S;
    return `<p><span class="sw st-easy ${S.easy ? 'on' : ''}" role="switch" aria-checked="${!!S.easy}" tabindex="0"><i></i>${t(X.easy)}</span></p>
      <p><label class="st-goal"><b>${t(X.goalSet)}</b> <select class="st-goalsel">${[5, 10, 15, 20, 30].map(m => `<option value="${m}" ${goal() === m ? 'selected' : ''}>${m} ${t(X.min)}</option>`).join('')}</select></label></p>`;
  }
  function bindSettings($app) {
    const e = $app.querySelector('.st-easy');
    if (e) { const fn = () => { A.S.easy = !A.S.easy; A.save(); applyEasy(); e.classList.toggle('on', !!A.S.easy); e.setAttribute('aria-checked', !!A.S.easy); }; e.onclick = fn; e.onkeydown = ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); fn(); } }; }
    const g = $app.querySelector('.st-goalsel'); if (g) g.onchange = () => { A.S.goal = +g.value; A.save(); updRing(); };
  }

  // ---------- share card (an image made on this device; no name or personal data)
  function wrapLines(ctx, s, w) { const words = String(s).split(/\s+/); const out = []; let line = ''; for (const wd of words) { const tr = line ? line + ' ' + wd : wd; if (ctx.measureText(tr).width > w && line) { out.push(line); line = wd; } else line = tr; } if (line) out.push(line); return out; }
  function draw(kind, title, sub) {
    const c = document.createElement('canvas'); c.width = 1080; c.height = 1080; const x = c.getContext('2d');
    const g = x.createLinearGradient(0, 0, 1080, 1080); g.addColorStop(0, '#1e3a8a'); g.addColorStop(1, '#0e7490'); x.fillStyle = g; x.fillRect(0, 0, 1080, 1080);
    x.globalAlpha = 0.08; x.fillStyle = '#fff'; for (let i = 0; i < 14; i++) { x.beginPath(); x.arc(80 + i * 75, 980 - (i % 3) * 40, 30 + (i % 4) * 14, 0, 7); x.fill(); } x.globalAlpha = 1;
    x.fillStyle = '#ffffff'; x.font = '800 54px system-ui, -apple-system, Segoe UI, sans-serif'; x.fillText('TechQuest', 90, 140);
    x.fillStyle = '#facc15'; x.beginPath(); x.arc(540, 380, 120, 0, 7); x.fill();
    x.fillStyle = '#1e3a8a'; x.font = '900 120px system-ui, sans-serif'; x.textAlign = 'center'; x.fillText(kind === 'exam' ? '★' : '✓', 540, 425);
    x.fillStyle = '#e0f2fe'; x.font = '700 44px system-ui, sans-serif'; x.fillText(t(kind === 'exam' ? X.exPass : X.chDone), 540, 580);
    x.fillStyle = '#ffffff'; x.font = '800 60px system-ui, sans-serif'; const L = wrapLines(x, title, 900).slice(0, 3); L.forEach((ln, i) => x.fillText(ln, 540, 670 + i * 74));
    x.fillStyle = '#bae6fd'; x.font = '600 38px system-ui, sans-serif'; if (sub) x.fillText(sub, 540, 690 + L.length * 74);
    x.fillStyle = '#ffffff'; x.font = '600 34px system-ui, sans-serif'; x.fillText(t(X.shareMsg), 540, 960);
    x.fillStyle = 'rgba(255,255,255,.75)'; x.font = '500 28px system-ui, sans-serif'; x.fillText(new Date().toLocaleDateString(A.S.lang === 'pt' ? 'pt-BR' : A.S.lang), 540, 1010);
    return c;
  }
  function shareDialog(kind, title, sub) {
    const c = draw(kind, title, sub); const url = c.toDataURL('image/png');
    const d = document.createElement('div'); d.className = 'v13-dlg'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', t(X.shareT));
    d.innerHTML = `<div class="v13-card"><h2>${t(X.shareT)}</h2><img src="${url}" alt="${esc(t(kind === 'exam' ? X.exPass : X.chDone) + ': ' + title)}"><div class="row"><button class="btn v13-sh">${t(X.share)}</button><a class="btn ghost" download="techquest.png" href="${url}">${t(X.save)}</a><button class="btn ghost v13-x">${t(X.close)}</button></div></div>`;
    document.body.appendChild(d);
    const close = () => d.remove(); d.querySelector('.v13-x').onclick = close; d.onclick = e => { if (e.target === d) close(); };
    const sh = d.querySelector('.v13-sh');
    sh.onclick = () => c.toBlob(b => {
      try {
        const f = new File([b], 'techquest.png', { type: 'image/png' });
        if (navigator.canShare && navigator.canShare({ files: [f] })) { navigator.share({ files: [f], text: t(X.shareMsg) }).catch(() => {}); return; }
        if (navigator.share) { navigator.share({ text: t(X.shareMsg) + ' ' + title }).catch(() => {}); return; }
      } catch (e) {}
      d.querySelector('a[download]').click();
    }, 'image/png');
    sh.focus();
  }
  function offer(kind, title, sub) {
    if (!A || A.S.noShare) return;
    const old = document.querySelector('.v13-snack'); if (old) old.remove();
    const s = document.createElement('div'); s.className = 'v13-snack'; s.setAttribute('role', 'status');
    s.innerHTML = `<span>🎉 ${t(X.shareAsk)}</span><button class="btn small">${t(X.share)}</button><button class="v13-sx" aria-label="${t(X.close)}">×</button>`;
    document.body.appendChild(s);
    s.querySelector('.btn').onclick = () => { s.remove(); shareDialog(kind, title, sub); };
    s.querySelector('.v13-sx').onclick = () => s.remove();
    setTimeout(() => s.remove(), 12000);
  }

  // ---------- reader extras: position memory, minutes left, sleep timer, key-term pop-ups
  let sleepT = 0, sleepEnd = 0, sleepTick = 0;
  function sleepLabel() { if (!sleepEnd) return `☾ ${t(X.sleepOff)}`; return `☾ ${Math.max(1, Math.ceil((sleepEnd - Date.now()) / 60000))} ${t(X.min)}`; }
  function setSleep(mins) {
    clearTimeout(sleepT); clearInterval(sleepTick); sleepEnd = 0;
    if (mins) {
      sleepEnd = Date.now() + mins * 60000;
      sleepT = setTimeout(() => { try { window.V11 && V11.stopListen && V11.stopListen(); const el = FX.audioEl(); el && el.pause(); FX.stopSpeech && FX.stopSpeech(); } catch (e) {} sleepEnd = 0; clearInterval(sleepTick); A.toast && A.toast('☾ ' + t(X.sleepEnd)); document.querySelectorAll('.v13-sleep').forEach(b => b.textContent = sleepLabel()); }, mins * 60000);
      sleepTick = setInterval(() => document.querySelectorAll('.v13-sleep').forEach(b => b.textContent = sleepLabel()), 30000);
    }
    document.querySelectorAll('.v13-sleep').forEach(b => b.textContent = sleepLabel());
  }
  function glossFor(term) {
    const G = window.GLOSSARY || []; const i = A.S.lang === 'pt' ? 1 : A.S.lang === 'es' ? 2 : 0; const norm = s => s.toLowerCase().replace(/\s*\(.*?\)\s*/g, ' ').trim();
    const n = norm(term);
    const g = G.find(x => { const a = norm(x[0][i]), full = x[0][i].toLowerCase(); return a === n || full === term.toLowerCase() || full.includes('(' + n + ')') || (full.match(/\((.*?)\)/) || [])[1] === n; });
    return g ? g[1][i] : '';
  }
  function sentenceOf(el, term) {
    const txt = el.textContent.replace(/\s+/g, ' ').trim(); const low = txt.toLowerCase(); const at = low.indexOf(term.toLowerCase().replace(/\s*\(.*?\)\s*/g, ' ').trim().split(' ')[0]);
    const parts = txt.match(/[^.!?:]+[.!?:]*\s*/g) || [txt]; let pos = 0;
    for (const p of parts) { if (at >= pos && at < pos + p.length) return p.trim(); pos += p.length; }
    return parts[0] || txt;
  }
  function findTerm(art, term) {
    const base = term.replace(/\s*\(.*?\)\s*/g, ' ').trim().toLowerCase(); const abbr = (term.match(/\((.*?)\)/) || [])[1];
    const strongs = [...art.querySelectorAll('strong')].filter(s => !s.closest('.terms'));
    let s = strongs.find(x => { const v = x.textContent.trim().toLowerCase(); return v === base || v === term.toLowerCase() || (abbr && v === abbr.toLowerCase()); }) || strongs.find(x => x.textContent.trim().toLowerCase().startsWith(base));
    if (s) return s.closest('p,li,td,figcaption') || s;
    const blocks = [...art.querySelectorAll('p,li')].filter(b => !b.closest('.terms'));
    return blocks.find(b => b.textContent.toLowerCase().includes(base)) || null;
  }
  function termPop(art, chip, term) {
    document.querySelectorAll('.v13-pop').forEach(p => p.remove());
    const el = findTerm(art, term); const gl = glossFor(term);
    const pop = document.createElement('div'); pop.className = 'v13-pop'; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', term);
    pop.innerHTML = `<b>${esc(term)}</b>${el ? `<p><small>${t(X.inCh)}:</small> ${esc(sentenceOf(el, term))}</p>` : ''}${gl ? `<p><small>${t(X.glossary)}:</small> ${esc(gl)}</p>` : ''}<div class="row">${el ? `<button class="btn small v13-goto">${t(X.goTo)}</button>` : ''}<button class="btn small ghost v13-pc">${t(X.close)}</button></div>`;
    chip.after(pop);
    pop.querySelector('.v13-pc').onclick = () => { pop.remove(); chip.focus(); };
    const gt = pop.querySelector('.v13-goto'); if (gt) gt.onclick = () => { pop.remove(); el.scrollIntoView({ behavior: 'smooth', block: 'center' }); el.classList.add('v13-flash'); setTimeout(() => el.classList.remove('v13-flash'), 2200); };
  }
  function reader(stage, art, ctx) {
    if (!A) return;
    const { vol, lang, n, min } = ctx; const bar = stage.querySelector('.cr-bar');
    // minutes left
    const ml = document.createElement('div'); ml.className = 'v13-left'; const hint = stage.querySelector('.cr-hint'); if (hint) hint.before(ml); else if (bar) bar.after(ml);
    // sleep timer
    const sb = document.createElement('button'); sb.className = 'btn small ghost v13-sleep'; sb.title = t(X.sleep); sb.setAttribute('aria-label', t(X.sleep)); sb.textContent = sleepLabel();
    sb.onclick = () => { const opts = [0, 15, 30, 45, 60]; const cur = sleepEnd ? Math.ceil((sleepEnd - Date.now()) / 60000) : 0; const nx = opts.find(o => o > cur + 1) || 0; setSleep(nx); if (nx) A.toast && A.toast('☾ ' + t(X.sleepOn) + ' ' + nx + ' ' + t(X.min)); };
    const rb = bar && bar.querySelector('.cr-rate'); if (rb) rb.before(sb); else if (bar) bar.appendChild(sb);
    // position memory
    const pk = `tq-pos-${vol}-${n}`; const blocks = [...art.querySelectorAll('[data-bi]')];
    const first = () => { for (let i = 0; i < blocks.length; i++) { const r = blocks[i].getBoundingClientRect(); if (r.bottom > 90) return i; } return 0; };
    const pct = () => { const r = art.getBoundingClientRect(); return Math.max(0, Math.min(100, Math.round((window.innerHeight - r.top) / r.height * 100))); };
    const upd = () => { const p = pct(); ml.textContent = p >= 98 ? `✓ ${t(X.readDone)}` : `${Math.max(1, Math.ceil((min || 30) * (1 - p / 100)))} ${t(X.left)}`; };
    let st = 0; const onS = () => { if (!art.isConnected) { window.removeEventListener('scroll', onS); return; } upd(); clearTimeout(st); st = setTimeout(() => ls.set(pk, first()), 400); };
    window.addEventListener('scroll', onS, { passive: true });
    const saved = +ls.get(pk, 0);
    if (saved > 2 && blocks[saved] && !/-(rev|quiz|prac)$/.test(location.hash)) {
      setTimeout(() => {
        blocks[saved].scrollIntoView({ block: 'start' }); window.scrollBy(0, -120); upd();
        const chip = document.createElement('div'); chip.className = 'v13-resumed'; chip.innerHTML = `<span>↩ ${t(X.resumed)}</span><button class="linkbtn">${t(X.toTop)}</button>`;
        document.body.appendChild(chip); chip.querySelector('button').onclick = () => { chip.remove(); window.scrollTo({ top: 0, behavior: 'smooth' }); };
        setTimeout(() => chip.remove(), 6000);
      }, 350);
    } else setTimeout(upd, 300);
    // key terms: turn the list into tappable chips
    art.querySelectorAll('.terms p').forEach(p => {
      const strong = p.querySelector('strong'); const head = strong ? strong.textContent : '';
      const raw = p.textContent.slice(head.length).replace(/\.\s*$/, ''); const terms = (raw.includes('·') ? raw.split(/\s*·\s*/) : raw.split(/,\s*(?![^()]*\))/)).map(s => s.trim()).filter(Boolean);
      if (terms.length < 3) return;
      p.innerHTML = `<small class="muted">${t(X.tapTerm)}</small><span class="v13-chips">${terms.map(x => `<button class="v13-chip">${esc(x)}</button>`).join('')}</span>`;
      p.querySelectorAll('.v13-chip').forEach(b => b.onclick = ev => { ev.stopPropagation(); termPop(art, b, b.textContent); });
    });
  }
  function audioPos(base, sec) { if (sec === undefined) return +ls.get('tq-apos-' + base, 0); ls.set('tq-apos-' + base, Math.floor(sec)); }

  function init(api) {
    A = api; applyEasy();
    ['pointerdown', 'keydown', 'wheel', 'touchmove'].forEach(e => document.addEventListener(e, () => { lastAct = Date.now(); }, { passive: true }));
    window.addEventListener('scroll', () => { lastAct = Date.now(); }, { passive: true });
    setInterval(tick, 15000);
    document.addEventListener('visibilitychange', () => { if (document.hidden && A) (A.flush || A.save)(); });
    document.addEventListener('click', e => {
      const b = e.target.closest && e.target.closest('[data-v13="goal"]'); if (b) { const G = [5, 10, 15, 20, 30]; A.S.goal = G[(G.indexOf(goal()) + 1) % G.length]; if (day().s < A.S.goal * 60) day().hit = 0; A.save(); updRing(); A.play && A.play('tap'); }
      if (!e.target.closest('.v13-pop,.v13-chip')) document.querySelectorAll('.v13-pop').forEach(p => p.remove());
    });
    window.addEventListener('hashchange', () => document.querySelectorAll('.v13-resumed,.v13-pop').forEach(x => x.remove()));
    document.addEventListener('keydown', e => { if (e.key === 'Escape') { document.querySelectorAll('.v13-pop,.v13-dlg').forEach(p => p.remove()); } });
  }

  window.V13 = { init, homeCards, mistakes, mbHook, settingsHtml, bindSettings, offer, shareDialog, reader, audioPos, setSleep, applyEasy, X };
})();
