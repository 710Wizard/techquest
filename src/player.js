/* TechQuest TV: an animated "video" player built from SVG scenes, with chapters, subtitles (EN/PT/ES),
   optional narration (text-to-speech), speed control and fullscreen. No video files needed: works offline. */
(function () {
  window.VIDEOS = window.VIDEOS || {};
  const L = {
    tv: ["TechQuest TV", "TechQuest TV", "TechQuest TV"], play: ["▶ Play", "▶ Assistir", "▶ Ver"], replay: ["↺ Watch again", "↺ Ver de novo", "↺ Ver otra vez"],
    narr: ["Narration", "Narração", "Narración"], cc: ["Subtitles", "Legendas", "Subtítulos"], speed: ["Speed", "Velocidade", "Velocidad"], scene: ["Scene", "Cena", "Escena"],
    full: ["Full screen", "Tela cheia", "Pantalla completa"], prev: ["Previous scene", "Cena anterior", "Escena anterior"], next: ["Next scene", "Próxima cena", "Siguiente escena"],
    noVoice: ["Narration isn't available on this device, so the video plays with subtitles.", "A narração não está disponível neste aparelho, então o vídeo toca com legendas.", "La narración no está disponible en este dispositivo, así que el video se reproduce con subtítulos."],
  };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const DUR = (cap) => Math.max(4.5, cap.split(/\s+/).length * 0.42 + 2.2);

  // '@name' draws a real hardware/network icon (content/00-icons.js); emoji become clean line icons (tv-icons.js)
  const isI = e => window.TQ_ISICON && TQ_ISICON(e);
  const one = (tok, sz, it) => {
    if (isI(tok)) return TQ_ICONG(tok, sz * 1.25);
    const ic = window.TVICON && TVICON(tok, sz * .9);
    if (ic) return ic;
    return `<text x="0" y="0" text-anchor="middle" dominant-baseline="central" font-size="${sz}" fill="${(it && it.c) || '#fff'}" font-weight="800">${esc(tok)}</text>`;
  };
  const tokens = e => {
    const out = [];
    String(e).split(' ').filter(Boolean).forEach(p => {
      if (isI(p) || !window.TVICON || !TVICON.isEmo(p)) { out.push(p); return; }
      const gs = TVICON.split(p);
      if (gs.every(TVICON.isEmo)) out.push(...gs); else out.push(TVTEXT(p) || p);
    });
    return out;
  };
  const row = (toks, sz, it) => {
    if (toks.length === 1) return one(toks[0], sz, it);
    const g = sz * (toks.length > 3 ? .8 : .95), step = g * (toks.every(x => window.TVICON && TVICON.isEmo(x) && !isI(x)) ? 1.5 : 1.3);
    return toks.map((p, i) => `<g transform="translate(${((i - (toks.length - 1) / 2) * step).toFixed(1)} 0)">${one(p, g, it)}</g>`).join('');
  };
  const glyph = (it, def) => { const sz = it.s || def; if (typeof it.emo !== 'string') return one(String(it.emo), sz, it); if (isI(it.emo)) return one(it.emo, sz, it); return row(tokens(it.emo), sz, it); };
  const emoOnly = s => !!(window.TVICON && typeof s === 'string' && TVICON.isEmo(s) && TVICON.split(s.replace(/\s+/g, '')).every(TVICON.isEmo));
  const tx = s => window.TVTEXT ? TVTEXT(s) : s;
  const mixHex = (a, b, f) => { const h = x => { x = String(x || '').replace('#', ''); if (x.length === 3) x = x.split('').map(c => c + c).join(''); const n = parseInt(x, 16); return isNaN(n) ? [43, 47, 119] : [n >> 16 & 255, n >> 8 & 255, n & 255]; }; const A = h(a), B = h(b); return '#' + A.map((v, i) => Math.round(v * (1 - f) + B[i] * f).toString(16).padStart(2, '0')).join(''); };
  function drawItem(it, t) {
    const d = it.d || 0, an = it.a || (it.k === 'm' ? '' : 'pop');
    const st = `animation-delay:${d}s;${it.dur ? `animation-duration:${it.dur}s;` : ''}`;
    const cls = `it a-${an}`;
    const lab = it.l ? `<text x="0" y="${(it.s || 48) * 0.92}" text-anchor="middle" font-size="${it.ls || 15}" font-weight="700" fill="${it.lc || '#E2E8F0'}">${esc(tx(t(it.l)))}</text>` : '';
    switch (it.k) {
      case 'e': return `<g transform="translate(${it.x} ${it.y})"><g class="${cls}" style="${st}">${glyph(it, 48)}${lab}</g></g>`;
      case 'g': return `<g transform="translate(${it.x} ${it.y})"><g class="${cls}" style="${st}">${typeof it.svg === 'function' ? it.svg() : it.svg}</g></g>`;
      case 't': if (emoOnly(t(it.txt))) return `<g transform="translate(${it.x} ${it.y})"><g class="${cls}" style="${st}">${row(tokens(t(it.txt)), it.s || 20, it)}</g></g>`; return `<g transform="translate(${it.x} ${it.y})"><g class="${cls}" style="${st}"><text x="0" y="0" text-anchor="${it.anchor || 'middle'}" dominant-baseline="central" font-size="${it.s || 20}" font-weight="${it.b === false ? 500 : 800}" fill="${it.c || '#fff'}" ${it.mono ? 'font-family="monospace"' : ''}>${esc(tx(t(it.txt)))}</text></g></g>`;
      case 'b': return `<g transform="translate(${it.x} ${it.y})"><g class="${cls}" style="${st}"><rect x="0" y="0" width="${it.w}" height="${it.h}" rx="${it.rx === undefined ? 12 : it.rx}" fill="${it.c}" ${it.stroke ? `stroke="${it.stroke}" stroke-width="3"` : ''}/>${it.l ? `<text x="${it.w / 2}" y="${it.h / 2}" text-anchor="middle" dominant-baseline="central" font-size="${it.ls || 15}" font-weight="800" fill="${it.tc || '#fff'}" ${it.mono ? 'font-family="monospace"' : ''}>${esc(tx(t(it.l)))}</text>` : ''}</g></g>`;
      case 'c': return `<g transform="translate(${it.x} ${it.y})"><g class="${cls}" style="${st}"><circle cx="0" cy="0" r="${it.r}" fill="${it.c}" ${it.stroke ? `stroke="${it.stroke}" stroke-width="3"` : ''}/>${it.l ? `<text x="0" y="0" text-anchor="middle" dominant-baseline="central" font-size="${it.ls || 14}" font-weight="800" fill="${it.tc || '#fff'}">${esc(tx(t(it.l)))}</text>` : ''}</g></g>`;
      case 'a': { const len = Math.hypot(it.x2 - it.x1, it.y2 - it.y1); return `<line class="it a-draw" style="${st}--len:${len.toFixed(0)}" x1="${it.x1}" y1="${it.y1}" x2="${it.x2}" y2="${it.y2}" stroke="${it.c || '#fff'}" stroke-width="${it.w || 4}" stroke-linecap="round" stroke-dasharray="${len.toFixed(0)}" marker-end="url(#tvah)"/>`; }
      case 'p': return `<path class="it a-drawp" style="${st}" d="${it.pd}" fill="none" stroke="${it.c || '#fff'}" stroke-width="${it.w || 4}" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1"/>`;
      case 'r': return `<g transform="translate(${it.x} ${it.y + it.h}) scale(1 -1)"><g class="it a-grow" style="${st}"><rect x="0" y="0" width="${it.w}" height="${it.h}" rx="6" fill="${it.c}"/></g></g>${it.l ? `<text x="${it.x + it.w / 2}" y="${it.y + it.h + 18}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">${esc(tx(t(it.l)))}</text>` : ''}`;
      case 'm': return `<g transform="translate(${it.x1} ${it.y1})"><g class="it a-move" style="${st}--dx:${it.x2 - it.x1}px;--dy:${it.y2 - it.y1}px;">${glyph(it, 34)}${lab}</g></g>`;
    }
    return '';
  }

  const sceneSvg = (sc, t) => `<defs>${window.TQ_ICON_DEFS || ''}<marker id="tvah" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#fff"/></marker><radialGradient id="tvbg" cx="50%" cy="30%" r="85%"><stop offset="0" stop-color="${mixHex(sc.bg || '#2B2F77', '#0F172A', .55)}"/><stop offset="1" stop-color="#070B16"/></radialGradient><pattern id="tvgrid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#fff" stroke-opacity=".045"/></pattern></defs><rect width="640" height="360" fill="url(#tvbg)"/><rect width="640" height="360" fill="url(#tvgrid)"/>` +
        (sc.items || []).map(it => drawItem(it, t)).join('');
  window.TQTV = function (el, scenes, ctx) {
    const t = ctx.t, lang = ctx.lang;
    const S = { i: 0, playing: false, started: false, narr: !!FX.canSpeak() && ctx.narr !== false, cc: true, speed: 1, timer: null, t0: 0, elapsed: 0, voiceOk: true, done: false, raf: 0 };
    const caps = scenes.map(s => t(s.cap));
    const durs = caps.map(DUR);
    el.innerHTML = `<div class="tv" tabindex="-1"><div class="tv-stage"><svg viewBox="0 0 640 360" class="tv-svg" role="img" aria-label="${t(ctx.title || L.scene)}"></svg><button class="tv-big" aria-label="${t(L.play)}">▶</button></div>
      <div class="tv-cap" aria-live="polite"></div>
      <div class="tv-bar"><div class="tv-prog" role="group" aria-label="${t(L.scene)}">${scenes.map((s, i) => `<button class="tv-ch" data-i="${i}" title="${t(L.scene)} ${i + 1}" style="flex:${durs[i]}"><i></i></button>`).join('')}</div>
      <div class="tv-ctl"><button class="tv-pp" aria-label="play">▶</button><button class="tv-pv" aria-label="${t(L.prev)}">⏮</button><button class="tv-nx" aria-label="${t(L.next)}">⏭</button><span class="tv-sc"></span><span class="spacer"></span>
      <button class="tv-cc on" aria-pressed="true" title="${t(L.cc)}">CC</button>${FX.canSpeak() ? `<button class="tv-nr ${S.narr ? 'on' : ''}" aria-pressed="${S.narr}" title="${t(L.narr)}">${UIC(S.narr ? 'sound' : 'mute', 18)}</button>` : ''}<button class="tv-sp" title="${t(L.speed)}">1×</button><button class="tv-fs" title="${t(L.full)}">⛶</button></div></div><div class="tv-msg"></div></div>`;
    const $ = s => el.querySelector(s);
    const svg = $('.tv-svg'), tv = $('.tv');
    function drawScene() {
      const sc = scenes[S.i];
      svg.innerHTML = sceneSvg(sc, t);
      $('.tv-cap').innerHTML = S.cc ? `<span>${esc(caps[S.i])}</span>` : '';
      $('.tv-sc').textContent = `${t(L.scene)} ${S.i + 1} / ${scenes.length}`;
      tv.classList.toggle('paused', !S.playing);
      el.querySelectorAll('.tv-ch').forEach((c, k) => c.classList.toggle('past', k < S.i));
    }
    function progress() {
      if (gone()) return;
      const now = S.playing ? (performance.now() - S.t0) / 1000 * S.speed + S.elapsed : S.elapsed;
      const f = Math.min(1, now / durs[S.i]);
      el.querySelectorAll('.tv-ch').forEach((c, k) => { c.firstChild.style.width = (k < S.i ? 100 : k === S.i ? f * 100 : 0) + '%'; });
      if (S.playing) S.raf = requestAnimationFrame(progress);
    }
    let speech = null, speechDone = false, timeDone = false;
    function schedule() {
      clearTimeout(S.timer); cancelAnimationFrame(S.raf);
      if (!S.playing) return;
      S.t0 = performance.now();
      const remain = Math.max(0, durs[S.i] - S.elapsed) / S.speed * 1000;
      timeDone = false;
      S.timer = setTimeout(() => { timeDone = true; if (!S.narr || !S.voiceOk || speechDone) advance(); }, remain);
      progress();
    }
    function narrate() {
      speechDone = !S.narr || !S.voiceOk;
      if (!S.narr || !S.voiceOk) return;
      const idx = S.i;
      speech = FX.speakList(FX.sentences(caps[idx]), lang, { rate: Math.min(1.4, S.speed),
        onend: () => { if (S.i !== idx || gone()) return; speechDone = true; if (timeDone && S.playing) advance(); },
        onfail: () => { if (S.i !== idx || gone()) return; S.voiceOk = false; speechDone = true; $('.tv-msg').innerHTML = `<div class="fb bad" style="font-weight:700;margin-top:8px">${t(L.noVoice)} <button class="btn small ghost tv-vc">${window.VOICECHECK ? t(VOICECHECK.L.btn) : ''}</button></div>`; const vcb = $('.tv-vc'); if (vcb && window.VOICECHECK) vcb.onclick = () => VOICECHECK.open(window.__TQ.api); const nb = $('.tv-nr'); if (nb) { nb.classList.remove('on'); nb.innerHTML = UIC('mute', 18); } if (timeDone && S.playing) advance(); } });
    }
    function go(i, keepPlaying) {
      FX.stopSpeech(); S.i = Math.max(0, Math.min(scenes.length - 1, i)); S.elapsed = 0; drawScene();
      if (keepPlaying && S.playing) { narrate(); schedule(); } else progress();
    }
    // Stop quietly once the player has been removed from the page (user left the Watch step)
    const gone = () => { if (tv.isConnected) return false; FX.bed && FX.bed(false); S.playing = false; clearTimeout(S.timer); cancelAnimationFrame(S.raf); return true; };
    function advance() {
      if (gone()) { FX.bed && FX.bed(false); return; }
      if (S.i < scenes.length - 1) { go(S.i + 1, true); FX.play && FX.play('whoosh'); return; }
      FX.bed && FX.bed(false); S.playing = false; FX.stopSpeech(); clearTimeout(S.timer); S.elapsed = durs[S.i]; progress(); updBtns();
      $('.tv-big').textContent = '↺'; $('.tv-big').style.display = ''; $('.tv-big').setAttribute('aria-label', t(L.replay)); tv.classList.add('ended');
      if (!S.done) { S.done = true; ctx.onDone && ctx.onDone(); }
    }
    function play() {
      const ended = tv.classList.contains('ended'), first = !S.started || ended;
      if (ended) { tv.classList.remove('ended'); S.i = 0; S.elapsed = 0; }
      S.playing = true; S.started = true; FX.bed && FX.bed(true); tv.classList.add('started'); $('.tv-big').style.display = 'none';
      if (first) drawScene(); tv.classList.remove('paused'); updBtns();
      if (S.elapsed === 0) narrate(); else speechDone = true;
      schedule();
    }
    function pause() {
      if (!S.playing) return; FX.bed && FX.bed(false); S.elapsed += (performance.now() - S.t0) / 1000 * S.speed; S.playing = false; clearTimeout(S.timer); cancelAnimationFrame(S.raf); FX.stopSpeech(); speechDone = true; tv.classList.add('paused'); updBtns();
    }
    function updBtns() { $('.tv-pp').textContent = S.playing ? '⏸' : '▶'; $('.tv-pp').setAttribute('aria-label', S.playing ? 'pause' : 'play'); }
    $('.tv-big').onclick = play;
    $('.tv-pp').onclick = () => S.playing ? pause() : play();
    $('.tv-stage').addEventListener('click', e => { if (e.target.closest('.tv-big')) return; if (S.started) (S.playing ? pause() : play()); });
    $('.tv-pv').onclick = () => go(S.i - 1, true);
    $('.tv-nx').onclick = () => { if (S.i === scenes.length - 1) { advance(); return; } go(S.i + 1, true); };
    el.querySelectorAll('.tv-ch').forEach(c => c.onclick = () => go(+c.dataset.i, true));
    $('.tv-cc').onclick = () => { S.cc = !S.cc; $('.tv-cc').classList.toggle('on', S.cc); $('.tv-cc').setAttribute('aria-pressed', S.cc); drawScene(); };
    const nr = $('.tv-nr'); if (nr) nr.onclick = () => { S.narr = !S.narr; S.voiceOk = true; $('.tv-msg').innerHTML = ''; nr.classList.toggle('on', S.narr); nr.innerHTML = UIC(S.narr ? 'sound' : 'mute', 18); nr.setAttribute('aria-pressed', S.narr); if (!S.narr) { FX.stopSpeech(); speechDone = true; if (timeDone && S.playing) advance(); } };
    $('.tv-sp').onclick = () => { const sp = [1, 1.5, 0.75]; const wasPlaying = S.playing; if (wasPlaying) pause(); S.speed = sp[(sp.indexOf(S.speed) + 1) % sp.length]; $('.tv-sp').textContent = S.speed + '×'; if (wasPlaying) play(); };
    $('.tv-fs').onclick = () => { try { if (document.fullscreenElement) document.exitFullscreen(); else (tv.requestFullscreen || tv.webkitRequestFullscreen).call(tv); } catch (e) {} };
    tv.addEventListener('keydown', e => { if (e.key === ' ' && e.target === tv) { e.preventDefault(); S.playing ? pause() : play(); } if (e.key === 'ArrowRight') $('.tv-nx').click(); if (e.key === 'ArrowLeft') $('.tv-pv').click(); });
    drawScene(); progress();
    const obs = setInterval(() => { if (!document.body.contains(el)) { clearInterval(obs); clearTimeout(S.timer); cancelAnimationFrame(S.raf); if (S.playing) FX.stopSpeech(); } }, 1000);
    return { play, pause, go, state: S };
  };
  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { player: L });
  // one scene as a picture (used on the Learn cards)
  // A scene as a picture: things that travel in the video (and fade out on arrival) stay visible along their path, and everything appears sooner
  window.TQTV.still = (sc, t) => {
    const path = it => [it.x1, it.y1, it.x2, it.y2].join(), n = {}, at = {};
    sc.items.forEach(it => { if (it.k === 'm') n[path(it)] = (n[path(it)] || 0) + 1; });
    const items = sc.items.map(it => {
      const o = { ...it, d: Math.min((it.d || 0) * .3, 1.2) }; if (o.a === 'spin') o.a = 'pop'; if (it.k !== 'm') return o;
      // dropped straight down (or marked lands:1): show it where it ends up
      const k = path(it), lands = it.lands || it.x1 === it.x2, f = lands ? 1 : (at[k] = (at[k] || 0) + 1) / (n[k] + 1);
      return { ...o, k: 'e', a: 'fade', dur: 0, s: it.s || 34, x: Math.round(it.x1 + (it.x2 - it.x1) * f), y: Math.round(it.y1 + (it.y2 - it.y1) * f) };
    });
    return `<svg viewBox="0 0 640 360" class="tv-svg">${sceneSvg({ ...sc, items }, t)}</svg>`;
  };
})();
