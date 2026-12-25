/* TechQuest main app engine (v3) */
(function () {
  const LANGS = ['en', 'pt', 'es'];
  const KEY = 'techquest-v1';
  let canSave = true;
  let loadNote = '', loadedRaw = null;
  function load() {
    let raw = null;
    try { raw = localStorage.getItem(KEY); loadedRaw = raw; } catch (e) { canSave = false; return null; }
    if (!raw) return null;
    let s = null;
    try { s = JSON.parse(raw); } catch (e) {
      // keep a copy of damaged progress instead of overwriting it, and tell the learner
      try { localStorage.setItem(KEY + '-damaged-' + new Date().toISOString().slice(0, 10), raw); } catch (er) {}
      loadNote = 'damaged'; return null;
    }
    const c = window.TQ_SAFE ? TQ_SAFE.clean(s) : s;
    if (!c) { loadNote = 'damaged'; return null; }
    return c;
  }
  function detect() { const n = (navigator.language || 'en').toLowerCase(); return n.startsWith('pt') ? 'pt' : n.startsWith('es') ? 'es' : 'en'; }
  const DEFAULTS = () => ({ lang: detect(), name: '', done: {}, acts: {}, xp: 0, final: { best: 0, passed: false }, sound: true, mode: 'explorer', big: false, hc: false, streak: { n: 0, last: '' }, best: {}, fb: {}, watched: {}, music: false, vibe: true, avatar: '', badges: {}, arcade: {}, langs: {}, onb: null, lite: false, dark: undefined, theme: window.TQ_THEME || 'classic', calm: false, listen: false, qstat: {}, lab: {}, week: {} });
  const S = Object.assign(DEFAULTS(), load() || {});
  // Beta v1.2: the Modern design is the default (Classic stays in Settings). Dark mode follows the device the first time.
  if (S.themeBuild !== window.TQ_THEME) { S.theme = window.TQ_THEME; if (S.dark === undefined) { try { S.dark = !!(window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches); } catch (e) { S.dark = false; } } S.themeBuild = window.TQ_THEME; }
  let saveWarned = false, lastJSON = loadedRaw;
  // flush() runs when the tab hides or closes. If another tab, a restore or a fresh start has written newer
  // progress since this tab last saved, keep that and don't write this tab's older copy over it.
  function flush() { let cur = null; try { cur = localStorage.getItem(KEY); } catch (e) {} if (cur !== null && cur !== lastJSON) return; if (JSON.stringify(S) !== lastJSON) save(); }
  function save() {
    if (window.__tqWipe) return; // a restore or a fresh start is reloading the page: don't write the old progress back
    try { lastJSON = JSON.stringify(S); localStorage.setItem(KEY, lastJSON); canSave = true; }
    catch (e) {
      canSave = false;
      if (!saveWarned) { saveWarned = true; setTimeout(() => toast(t(["Your progress could not be saved on this device (storage is full or blocked). Open Settings to download a backup.", "Seu progresso não pôde ser salvo neste aparelho (armazenamento cheio ou bloqueado). Abra Configurações para baixar um backup.", "No se pudo guardar tu progreso en este dispositivo (almacenamiento lleno o bloqueado). Abre Configuración para descargar una copia."])), 50); }
    }
  }
  // ask the browser to keep this app's data (Safari may otherwise clear it after a week without use)
  try { if (navigator.storage && navigator.storage.persist) navigator.storage.persisted().then(p => { if (!p) navigator.storage.persist(); }).catch(() => {}); } catch (e) {}

  const li = () => Math.max(0, LANGS.indexOf(S.lang));
  const t = x => Array.isArray(x) ? (x[li()] !== undefined ? x[li()] : x[0]) : (x == null ? '' : x);
  const u = k => t(UI[k]);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const shuffle = arr => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  const SECS = COURSE.sections;
  const MODS = [];
  SECS.forEach((s, si) => s.modules.forEach((m, mi) => MODS.push({ m, s, si, mi })));
  // Beta 1.2: section icons are clean line icons; module emoji are dropped from headings and lists
  SECS.forEach(s => { if (s.emo) return; s.emo = s.icon; s.icon = `<span class="sic">${UIC.sec(s.id, '1em')}</span>`; s.modules.forEach(m => { m.emo = m.icon; m.icon = ''; }); });
  const findMod = id => MODS.find(x => x.m.id === id);
  const findSec = id => SECS.find(s => s.id === id);
  const isDone = id => !!(S.done[id] && S.done[id].passed);
  const secDone = s => s.modules.filter(m => isDone(m.id)).length;
  const allDone = () => MODS.every(x => isDone(x.m.id));
  const nextMod = () => MODS.find(x => !isDone(x.m.id));

  const $app = document.getElementById('app');
  const SITE = (() => { try { return window.self === window.top; } catch (e) { return false; } })();
  let deferredInstall = null;
  window.addEventListener('beforeinstallprompt', e => { e.preventDefault(); deferredInstall = e; renderTop(); });
  window.addEventListener('appinstalled', () => { deferredInstall = null; renderTop(); });
  const NATIVE = !!(window.__TAURI_INTERNALS__ || window.__TAURI__ || window.Capacitor) || /tauri/.test(location.protocol + location.host);
  const isStandalone = () => { if (NATIVE) return true; try { return window.matchMedia('(display-mode: standalone)').matches || navigator.standalone === true; } catch (e) { return false; } };
  const $top = document.getElementById('top');
  let view = { name: 'home' };

  function toast(msg) { const d = document.createElement('div'); d.className = 'toast'; d.setAttribute('role', 'status'); d.textContent = msg; document.body.appendChild(d); setTimeout(() => d.remove(), 2200); }
  function addXP(n) { if (n > 0) { const before = GAME.levelOf(S.xp); S.xp += n; save(); renderTop(); toast(`+${n} XP`); FX.play('coin'); const after = GAME.levelOf(S.xp); if (after > before) setTimeout(() => GAME.levelUp(api, after), 700); setTimeout(() => GAME.check(api), 300); } }
  function stars(n, max) { max = max || 3; let s = `<span class="stars" aria-label="${n}/${max}">`; for (let i = 0; i < max; i++) s += i < n ? '★' : '<span class="off">★</span>'; return s + '</span>'; }
  // Dark mode follows the phone or computer until the learner picks a setting in Settings
  const prefersDark = () => { try { return !!(window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches); } catch (e) { return false; } };
  const isDark = () => (S.darkSet ? !!S.dark : prefersDark());
  try { matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => { if (!S.darkSet) applyPrefs(); }); } catch (e) {}
  function applyPrefs() { document.body.classList.toggle('big', !!S.big); document.body.classList.toggle('hc', !!S.hc); document.body.classList.toggle('dark', isDark() && !S.hc); try { const tc = document.querySelector('meta[name="theme-color"]'); if (tc) tc.setAttribute('content', isDark() ? '#070B14' : '#F6F7FB'); } catch (e) {} document.body.classList.toggle('modern', S.theme === 'modern' && !S.hc); document.body.classList.toggle('lite', !!S.lite); document.body.classList.toggle('calm', !!S.calm || !!S.lite); document.body.classList.toggle('listen', !!S.listen); FX.setSound(S.sound); FX.setVibe(S.vibe !== false); FX.music(!!S.music && S.sound !== false); }
  const dayKey = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  function bumpStreak() {
    const today = dayKey(new Date()); if (S.streak.last === today) return;
    const y = new Date(); y.setDate(y.getDate() - 1);
    S.streak.n = S.streak.last === dayKey(y) ? S.streak.n + 1 : 1; S.streak.last = today; save(); renderTop();
    if (S.streak.n > 1) toast(`${S.streak.n} ${u('streak')}`);
  }
  const streakNow = () => { const today = dayKey(new Date()); const y = new Date(); y.setDate(y.getDate() - 1); return (S.streak.last === today || S.streak.last === dayKey(y)) ? S.streak.n : 0; };

  // ---------- routing (plain #name hashes)
  // in-app back button (the phone's own back button may close the app inside some viewers, so the top bar has its own)
  const NAV = [];
  function track(h) { if (NAV.length > 1 && NAV[NAV.length - 2] === h) NAV.pop(); else if (NAV[NAV.length - 1] !== h) NAV.push(h); if (NAV.length > 60) NAV.shift(); }
  function parentOf(h) { if (h.startsWith('v2ch-')) return 'vol2'; if (h.startsWith('v3ch-')) return 'vol3'; if (h.startsWith('v4ch-')) return 'vol4'; if (h.startsWith('v5ch-')) return 'vol5'; if (h.startsWith('v6ch-')) return 'vol6'; if (h.startsWith('v7ch-')) return 'vol7'; if (h.startsWith('m-')) { const f = findMod(h.slice(2)); return f ? 's-' + f.s.id : 'home'; } if (h.startsWith('lab-')) return 'lab'; if (h.startsWith('path-')) return 'paths'; if (h.startsWith('play-')) return 'arcade'; if (h.startsWith('tk-')) return 'home'; if (h.startsWith('ch-')) return 'course'; return 'home'; }
  function goBack() { const cur = NAV[NAV.length - 1] || 'home'; if (NAV.length > 1) go(NAV[NAV.length - 2]); else { NAV.length = 0; go(parentOf(cur)); } }
  // App · Library · Lab switcher: a drop-down at the very top of every screen. The top bar hides while you scroll down
  // and comes back when you scroll up, or when you tap the small tab that stays at the top edge.
  const SWITCH = [
    { id: 'app', ic: 'bookOpen', c: '#4F46E5', t: ['App', 'App', 'App'], d: ['Lessons, games, quizzes and the final quest', 'Lições, jogos, quizzes e a missão final', 'Lecciones, juegos, cuestionarios y la misión final'] },
    { id: 'book', ic: 'book', c: '#B45309', t: ['Library', 'Biblioteca', 'Biblioteca'], d: ['Read and listen to the 7-volume book series', 'Leia e ouça a série de 7 livros', 'Lee y escucha la serie de 7 libros'] },
    { id: 'lab', ic: 'lab', c: '#0D9488', t: ['Lab', 'Laboratório', 'Laboratorio'], d: ['Hands-on practice: code, Linux, Windows, security', 'Prática: código, Linux, Windows, segurança', 'Práctica: código, Linux, Windows, seguridad'] },
  ];
  const curSw = () => view.name === 'course' || view.name === 'unit' || view.name === 'library' || view.name === 'reader' ? 'book' : view.name === 'lab' || view.name === 'labrun' ? 'lab' : 'app';
  function swMenu(open) {
    const m = $top.querySelector('.tsw-menu'), b = $top.querySelector('.tsw-btn'); if (!m || !b) return;
    if (open) { document.body.classList.remove('tb-hid'); qsOpen(false); }
    m.hidden = !open; b.setAttribute('aria-expanded', open);
    if (open) { const f = m.querySelector('.on') || m.querySelector('button'); f && f.focus({ preventScroll: true }); }
  }
  function markSw() {
    const cur = curSw(), x = SWITCH.find(z => z.id === cur), b = $top.querySelector('.tsw-btn'); if (!b) return;
    b.style.setProperty('--c', x.c); b.querySelector('.tsw-ic').innerHTML = UIC(x.ic, 18); b.querySelector('.tsw-cur').textContent = t(x.t);
    $top.querySelectorAll('[data-sw]').forEach(i => { const on = i.dataset.sw === cur; i.classList.toggle('on', on); if (on) i.setAttribute('aria-current', 'page'); else i.removeAttribute('aria-current'); });
  }
  (function autoHide() {
    let lastY = window.scrollY || 0;
    window.addEventListener('scroll', () => {
      const y = window.scrollY || 0, m = $top.querySelector('.tsw-menu');
      const q = $top.querySelector('.qs-menu'); if ((m && !m.hidden) || (q && !q.hidden)) { lastY = y; return; }
      if (y > lastY + 8 && y > 120) document.body.classList.add('tb-hid');
      else if (y < lastY - 8 || y < 60) document.body.classList.remove('tb-hid');
      if (Math.abs(y - lastY) > 8) lastY = y;
    }, { passive: true });
    $top.addEventListener('focusin', () => document.body.classList.remove('tb-hid'));
    const setH = () => document.documentElement.style.setProperty('--tbh', $top.offsetHeight + 'px');
    window.addEventListener('resize', setH); if (window.ResizeObserver) new ResizeObserver(setH).observe($top); setH();
    // the header hides while reading down and comes back as soon as you scroll up, so no floating tab is needed
    document.addEventListener('click', e => { if (!e.target.closest('.tsw')) swMenu(false); if (!e.target.closest('.qs')) qsOpen(false); });
    document.addEventListener('keydown', e => { if (e.key !== 'Escape') return; const m = $top.querySelector('.tsw-menu'); if (m && !m.hidden) { swMenu(false); $top.querySelector('.tsw-btn').focus(); } const q = $top.querySelector('.qs-menu'); if (q && !q.hidden) { qsOpen(false); $top.querySelector('.qs-btn').focus(); } });
  })();
  function updateBack() {
    markSw();
    const w = $top.querySelector('.wrap.tmain'); if (!w) return; const old = w.querySelector('.tb-back'); if (old) old.remove();
    const inner = view.name !== 'home'; $top.classList.toggle('inner', inner); if (!inner) return;
    const b = document.createElement('button'); b.className = 'tb-back'; b.setAttribute('aria-label', t(['Back', 'Voltar', 'Atrás'])); b.title = b.getAttribute('aria-label'); b.innerHTML = '<span aria-hidden="true">‹</span>'; b.onclick = () => { FX.play && FX.play('click'); goBack(); }; w.insertBefore(b, w.firstChild);
  }
  // remember the last lesson, chapter or lab so Home can offer "Continue where you left off"
  function trackLast() {
    const h = location.hash.replace(/^#/, ''); let L = null;
    if (view.name === 'module') L = { k: 'm', id: view.id }; else if (view.name === 'unit') L = { k: 'u', vol: view.vol || 'vol1', n: view.n }; else if (view.name === 'labrun') L = { k: 'l', id: view.id };
    if (!L) return; L.h = h; L.at = Date.now(); S.last = L; save();
  }
  // a short plan for today: spaced reviews that are due, plus the next lesson, with an honest time estimate
  function todayPlan() {
    let due = 0; try { due = V9.revDue ? V9.revDue(api).length : 0; } catch (e) {}
    const nx = nextMod(); if (!due && !nx) return '';
    const mins = Math.round(due * 1.5 + (nx ? (nx.m.min || 12) : 0));
    const parts = [];
    if (due) parts.push(`<button class="tp-it" data-go="review">${UIC('brain', 18)} ${due} ${t(due === 1 ? ['review', 'revisão', 'repaso'] : ['reviews', 'revisões', 'repasos'])}</button>`);
    if (nx) parts.push(`<button class="tp-it" data-go="m-${nx.m.id}">${UIC('play', 18)} ${t(['1 lesson', '1 lição', '1 lección'])}</button>`);
    return `<div class="tplan"><span class="tp-h">${UIC('target', 18)} ${t(['Today', 'Hoje', 'Hoy'])} · ${t(['about', 'cerca de', 'unos'])} ${Math.max(5, mins)} min</span><span class="tp-its">${parts.join('')}</span></div>`;
  }
  function resumeCard() {
    const L = S.last; if (!L || !L.h) return '';
    let title = '', kind = '', ic = 'bookOpen';
    try {
      if (L.k === 'm') { const x = findMod(L.id); if (!x) return ''; title = t(x.m.title); kind = t(['Lesson', 'Lição', 'Lección']); ic = 'play'; }
      else if (L.k === 'u') { const v = (V11.VOLLIST || []).find(z => z.v === L.vol); if (!v) return ''; title = t(v.titles[L.n - 1]); kind = `${t(v.l)} · ${t(['Chapter', 'Capítulo', 'Capítulo'])} ${L.n}`; ic = 'book'; }
      else if (L.k === 'l') { const lb = V9.LABS && V9.LABS[L.id]; if (!lb) return ''; title = t(lb.t); kind = t(['Lab', 'Laboratório', 'Laboratorio']); ic = 'lab'; }
    } catch (e) { return ''; }
    if (!title) return '';
    return `<button class="resume" data-go="${esc(L.h)}"><span class="resume-ic">${UIC(ic, 22)}</span><span class="resume-tx"><small>${t(['Continue where you left off', 'Continue de onde parou', 'Continúa donde lo dejaste'])} · ${esc(kind)}</small><b>${esc(title)}</b></span><span class="resume-go" aria-hidden="true">→</span></button>`;
  }
  function go(hash) { if (location.hash === '#' + hash) route(); else location.hash = hash; }
  // A running exam (or anything else with unsaved work) can set window.TQ_GUARD to a function returning a warning message.
  let curHash = location.hash;
  window.addEventListener('beforeunload', e => { const g = window.TQ_GUARD && window.TQ_GUARD(); if (g) { e.preventDefault(); e.returnValue = g; return g; } });
  function route() {
    const g = window.TQ_GUARD && window.TQ_GUARD();
    if (g && location.hash !== curHash) {
      if (!window.confirm(g)) { try { history.replaceState(null, '', curHash || '#home'); } catch (e) {} return; }
      window.TQ_GUARD = null;
    }
    curHash = location.hash;
    FX.stopSpeech();
    const h = location.hash.replace(/^#/, '');
    if (h.startsWith('s-') && findSec(h.slice(2))) view = { name: 'section', id: h.slice(2) };
    else if (h.startsWith('m-') && findMod(h.slice(2))) view = { name: 'module', id: h.slice(2), step: VIDEOS[h.slice(2)] ? 'watch' : 'learn', card: 0 };
    else if (['glossary', 'final', 'certificate', 'battle', 'teachers', 'certs', 'history', 'arcade', 'trophies', 'lab', 'community', 'coverage', 'symptoms', 'careers', 'paths', 'review', 'verify', 'skills', 'book', 'toolkit', 'course', 'library', 'gallery', 'mistakes', 'prefs'].includes(h)) view = { name: h === 'book' ? 'course' : h };
    else if (/^ch-\d+(-(rev|quiz|prac))?$/.test(h)) { const mm = h.split('-'); view = { name: 'unit', n: +mm[1], tab: mm[2] || 'read' }; }
    else if (h === 'vol2') view = { name: 'course', vol: 'vol2' };
    else if (/^v2ch-\d+(-(rev|quiz|prac))?$/.test(h)) { const mm = h.split('-'); view = { name: 'unit', vol: 'vol2', n: +mm[1], tab: mm[2] || 'read' }; }
    else if (h === 'vol3') view = { name: 'course', vol: 'vol3' };
    else if (/^v3ch-\d+(-(rev|quiz|prac))?$/.test(h)) { const mm = h.split('-'); view = { name: 'unit', vol: 'vol3', n: +mm[1], tab: mm[2] || 'read' }; }
    else if (h === 'vol4') view = { name: 'course', vol: 'vol4' };
    else if (h === 'vol5') view = { name: 'course', vol: 'vol5' };
    else if (h === 'vol6') view = { name: 'course', vol: 'vol6' };
    else if (h === 'vol7') view = { name: 'course', vol: 'vol7' };
    else if (/^v4ch-\d+(-(rev|quiz|prac))?$/.test(h)) { const mm = h.split('-'); view = { name: 'unit', vol: 'vol4', n: +mm[1], tab: mm[2] || 'read' }; }
    else if (/^v5ch-\d+(-(rev|quiz|prac))?$/.test(h)) { const mm = h.split('-'); view = { name: 'unit', vol: 'vol5', n: +mm[1], tab: mm[2] || 'read' }; }
    else if (/^v6ch-\d+(-(rev|quiz|prac))?$/.test(h)) { const mm = h.split('-'); view = { name: 'unit', vol: 'vol6', n: +mm[1], tab: mm[2] || 'read' }; }
    else if (/^v7ch-\d+(-(rev|quiz|prac))?$/.test(h)) { const mm = h.split('-'); view = { name: 'unit', vol: 'vol7', n: +mm[1], tab: mm[2] || 'read' }; }
    else if (/^read-(vol[1-7]|all)(-\d+)?$/.test(h)) view = { name: 'reader', book: h.slice(5) };
    else if (window.V19 && V19.match(h)) view = { name: 'v19', id: h };
    else if (h === 'learn') view = { name: 'learn' };
    else if (h === 'start') { view = { name: 'home' }; setTimeout(() => GAME.splash(api, () => { applyPrefs(); renderTop(); if (location.hash === '#start') go('home'); else render(); }, true), 0); }
    else if (h.startsWith('tk-')) view = { name: 'toolkit', tab: h.slice(3) };
    else if (h.startsWith('gl-')) view = { name: 'gallery', id: h.slice(3) };
    else if (h.startsWith('path-')) view = { name: 'path', id: h.slice(5) };
    else if (h.startsWith('lab-') && V9.LABS[h.slice(4)]) view = { name: 'labrun', id: h.slice(4) };
    else if (h.startsWith('play-')) view = { name: 'play', id: h.slice(5) };
    else view = { name: 'home' };
    track(view.name === 'home' ? 'home' : h);
    document.body.classList.toggle('in-reader', view.name === 'unit');
    trackLast();
    render(); updateBack(); window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', route);

  // ---------- top bar
  function swRow() {
    return `<div class="tsw"><button class="tsw-btn" type="button" aria-haspopup="true" aria-expanded="false" aria-controls="tswm"><span class="tsw-ic"></span><span class="tsw-lbl"><small>${t(['You are in', 'Você está em', 'Estás en'])}</small><b class="tsw-cur"></b></span><span class="tsw-car" aria-hidden="true">▾</span></button>
      <div class="tsw-menu" id="tswm" hidden>${SWITCH.map(x => `<button class="tsw-it" type="button" data-sw="${x.id}" style="--c:${x.c}"><span class="tsw-iic">${UIC(x.ic, 20)}</span><span class="tsw-tx"><b>${t(x.t)}</b><small>${t(x.d)}</small></span><span class="tsw-ok">${UIC('check', 16)}</span></button>`).join('')}</div></div>`;
  }
  // quick settings: language, sound, music and dark mode live in one menu instead of crowding the top bar
  function qsMenu() {
    const sw = (cls, on, label) => `<button type="button" class="qs-row ${cls}" role="switch" aria-checked="${!!on}"><span>${label}</span><i class="qs-sw ${on ? 'on' : ''}" aria-hidden="true"></i></button>`;
    return `<div class="qs"><button class="navbtn qs-btn" type="button" aria-haspopup="true" aria-expanded="false" aria-controls="qsm" aria-label="${t(['Settings', 'Configurações', 'Ajustes'])}" title="${t(['Settings', 'Configurações', 'Ajustes'])}">${UIC('gear')}</button>
      <div class="qs-menu" id="qsm" hidden><p class="qs-h">${t(['Language', 'Idioma', 'Idioma'])}</p><div class="langs" role="group" aria-label="Language">${LANGS.map(l => `<button type="button" data-l="${l}" class="${S.lang === l ? 'on' : ''}" aria-pressed="${S.lang === l}">${['English', 'Português', 'Español'][LANGS.indexOf(l)]}</button>`).join('')}</div>
      ${sw('qs-snd', S.sound, `${UIC(S.sound ? 'sound' : 'mute', 18)} ${u('sound')}`)}${sw('qs-mus', !!S.music, `${UIC('music', 18)} ${t(GAME.G.music)}`)}${sw('qs-dark', isDark(), `${UIC('spark', 18)} ${t(['Dark mode', 'Modo escuro', 'Modo oscuro'])}`)}
      ${window.VACC && VACC.shown() ? `<button type="button" class="qs-more qs-acc">${UIC('users', 18)} ${VACC.me() ? esc(VACC.me().name || t(VACC.T.h)) : t(VACC.T.menu)} →</button>` : ''}
      <button type="button" class="qs-more qs-all">${UIC('gear', 18)} ${t(['All settings, backup and progress', 'Todas as configurações, backup e progresso', 'Todos los ajustes, copia y progreso'])} →</button></div></div>`;
  }
  function qsOpen(open) { const m = $top.querySelector('.qs-menu'), b = $top.querySelector('.qs-btn'); if (!m || !b) return; m.hidden = !open; b.setAttribute('aria-expanded', open); if (open) { document.body.classList.remove('tb-hid'); const f = m.querySelector('.langs .on') || m.querySelector('button'); f && f.focus({ preventScroll: true }); } }
  function openSettings() { if (TQX.on('home')) { go('prefs'); return; } go('learn'); setTimeout(() => { const d = document.querySelector('details[data-hs="settings"]'); if (d) { d.open = true; d.scrollIntoView({ behavior: 'smooth', block: 'start' }); } }, 120); }
  function renderTop() {
    const st = streakNow();
    $top.innerHTML = `<div class="wrap tmain"><button class="logo" data-go="home" aria-label="TechQuest home">${UIC.logo(32)}<span>TechQuest<small class="beta">Beta 1.4</small></span></button>${swRow()}<div class="spacer"></div>
      <button class="navbtn hide-m" data-go="arcade" aria-label="${t(GAME.G.arcade)}" title="${t(GAME.G.arcade)}">${UIC('arcade')} <span class="nl">${t(GAME.G.arcade)}</span></button><button class="navbtn hide-m" data-go="trophies" aria-label="${t(GAME.G.trophies)}" title="${t(GAME.G.trophies)}">${UIC('trophy')} <span class="nl">${t(GAME.G.trophies)}</span></button><button class="navbtn hide-m" data-go="glossary" aria-label="${u('glossary')}" title="${u('glossary')}">${UIC('book')} <span class="nl">${u('glossary')}</span></button><button class="navbtn hide-m" data-go="battle" aria-label="${u('battle')}" title="${u('battle')}">${UIC('swords')} <span class="nl">${u('battle')}</span></button><button class="navbtn hide-m" data-go="final" aria-label="${u('final')}" title="${u('final')}">${UIC('flag')} <span class="nl">${u('final')}</span></button>
      ${deferredInstall ? `<button class="btn small inst" style="--c:#16A34A">${UIC('download', 16)} ${u('install')}</button>` : ''}
      ${st ? `<span class="xp streak" title="${st} ${u('streak')}">${UIC('flame', 16)} ${st}</span>` : ''}${GAME.playerChip(api)}<span class="xp hide-xs">${UIC('star', 16)} ${esc(S.xp)}</span>
      <button class="navbtn srch-btn" type="button" aria-label="${t(['Search', 'Buscar', 'Buscar'])}" title="${t(['Search', 'Buscar', 'Buscar'])}">${UIC('search')}</button>${qsMenu()}</div>`;
    const reopen = () => { renderTop(); qsOpen(true); };
    $top.querySelectorAll('[data-l]').forEach(b => b.onclick = () => { setLang(b.dataset.l); FX.stopSpeech(); render(); GAME.check(api); reopen(); });
    $top.querySelector('.qs-snd').onclick = () => { S.sound = !S.sound; save(); FX.unlock(); applyPrefs(); reopen(); if (S.sound) FX.play('ok'); };
    $top.querySelector('.qs-mus').onclick = () => { S.music = !S.music; save(); FX.unlock(); FX.music(S.music); reopen(); };
    $top.querySelector('.qs-dark').onclick = () => { S.dark = !isDark(); S.darkSet = true; save(); applyPrefs(); render(); reopen(); };
    $top.querySelector('.srch-btn').onclick = () => { FX.play && FX.play('click'); qsOpen(false); swMenu(false); window.TQ_SEARCH && TQ_SEARCH.open(api); };
    $top.querySelectorAll('.qs-more').forEach(b => b.onclick = () => { qsOpen(false); openSettings(); });
    $top.querySelector('.qs-btn').onclick = e => { e.stopPropagation(); FX.play && FX.play('click'); swMenu(false); qsOpen($top.querySelector('.qs-menu').hidden); };
    const tb = $top.querySelector('.tsw-btn'); tb.onclick = e => { e.stopPropagation(); FX.play && FX.play('click'); swMenu($top.querySelector('.tsw-menu').hidden); };
    $top.querySelector('.tsw-menu').addEventListener('keydown', e => { if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return; e.preventDefault(); const it = [...$top.querySelectorAll('.tsw-it')], i = it.indexOf(document.activeElement); it[(i + (e.key === 'ArrowDown' ? 1 : it.length - 1)) % it.length].focus(); });
    $top.querySelectorAll('[data-sw]').forEach(b => b.onclick = () => {
      FX.play && FX.play('click'); swMenu(false); const d = b.dataset.sw; if (d === curSw()) return;
      // the standalone Lab is its own page on the website; the offline file uses the in-app Lab
      if (d === 'lab') { if ((SITE || window.TQ_PREVIEW) && /^https?:/.test(location.protocol)) { location.href = 'lab/'; return; } go('lab'); }
      else if (d === 'book') go('library'); else go('learn');
    });
    updateBack();
    bindGo($top);
    const ib = $top.querySelector('.inst');
    if (ib) ib.onclick = async () => { try { deferredInstall.prompt(); await deferredInstall.userChoice; } catch (e) {} deferredInstall = null; renderTop(); };
  }
  function setLang(l) { S.lang = l; if (window.__TQ) setTimeout(() => V18.saveBooks(api), 1500); S.langs = S.langs || {}; S.langs[l] = 1; save(); document.documentElement.lang = l === 'pt' ? 'pt-BR' : l; }
  function bindGo(root) { root.querySelectorAll('[data-go]').forEach(b => b.onclick = () => go(b.dataset.go)); }

  function render() {
    document.title = 'TechQuest: ' + u('tagline');
    const v = view.name;
    if (v === 'home') V16.today($app, api); else if (v === 'learn' || v === 'prefs') home(); else if (v === 'section') section(); else if (v === 'module') moduleView(); else if (v === 'glossary') glossary(); else if (v === 'final') finalView(); else if (v === 'certificate') certView(); else if (v === 'verify') V9.verifyView($app, api); else if (v === 'skills') V9.skillsView($app, api); else if (v === 'battle') battleView(); else if (v === 'teachers') TEACHER($app, api); else if (v === 'certs') PAGES.certs($app, api); else if (v === 'history') PAGES.history($app, api); else if (v === 'arcade') GAME.arcade($app, api); else if (v === 'trophies') GAME.trophies($app, api); else if (v === 'play') GAME.playGame($app, api, view.id); else if (v === 'lab') V9.labHome($app, api); else if (v === 'labrun') V9.labRun($app, api, view.id); else if (v === 'community') V9.community($app, api); else if (v === 'coverage') V9.coverage($app, api); else if (v === 'review') V9.reviewView($app, api); else if (v === 'symptoms') V9.symptoms($app, api); else if (v === 'careers') V9.careers($app, api); else if (v === 'paths') V9.paths($app, api); else if (v === 'path') V9.pathView($app, api, view.id); else if (v === 'course') V11.home($app, api, view.vol); else if (v === 'library') V10.book($app, api); else if (v === 'unit') V11.unit($app, api, view.n, view.tab, view.vol); else if (v === 'toolkit') V10.toolkit($app, api, view.tab); else if (v === 'gallery') V12G.view($app, api, view.id); else if (v === 'mistakes') V13.mistakes($app); else if (v === 'reader') V14.reader($app, api, view.book); else if (v === 'v19') V19.render($app, api, view.id);
    bindGo($app);
    GAME.bottomNav(api, v === 'play' ? 'play-' + view.id : v === 'labrun' ? 'lab' : v === 'v19' ? 'coverage' : ['section', 'module', 'glossary', 'final', 'certificate', 'battle', 'arcade', 'review'].includes(v) ? 'learn' : v);
    $app.classList.remove('enter'); void $app.offsetWidth; $app.classList.add('enter');
  }

  // ---------- LEARNING PATH (Beta v1.2: a clean grid of program sections instead of the cartoon island map)
  function worldMap() {
    const nx = nextMod(); const curSec = nx ? nx.s.id : 'final';
    const cards = SECS.map((s, i) => {
      const dn = secDone(s), tot = s.modules.length, here = s.id === curSec, pct = Math.round(dn / tot * 100);
      const mins = s.modules.reduce((a, m) => a + (m.min || 15), 0);
      return `<button class="seccard ${dn === tot ? 'done' : ''} ${here ? 'here' : ''}" data-go="s-${s.id}" style="--sc:${s.color}" aria-label="${esc(t(s.title))}: ${dn}/${tot}">
        <span class="sc-ic">${UIC.sec(s.id, 22)}</span><span class="sc-main"><small>${u('unit')} ${i + 1}${here ? ` · <b class="sc-now">${u('upNext')}</b>` : ''}</small><b>${esc(t(s.title))}</b><span class="sc-meta">${dn}/${tot} ${u('lessons')} · ${Math.round(mins / 60 * 10) / 10} h</span><span class="sc-bar"><i style="width:${pct}%"></i></span></span><span class="sc-pct">${dn === tot ? UIC('check', 18) : pct + '%'}</span></button>`;
    }).join('');
    const fin = `<button class="seccard final ${curSec === 'final' ? 'here' : ''}" data-go="final" style="--sc:#C9A227"><span class="sc-ic">${UIC('flag', 22)}</span><span class="sc-main"><small>${u('capstone')}</small><b>${u('final')}</b><span class="sc-meta">${S.final.passed ? u('passed') : (S.final.best ? u('best') + ': ' + S.final.best + '%' : '15 ' + u('questionsW'))}</span></span><span class="sc-pct">${S.final.passed ? UIC('check', 18) : ''}</span></button>`;
    const secsDone = SECS.filter(s => secDone(s) === s.modules.length).length;
    return `${hsOpen('path', `${UIC('path', 22)} ${u('mapT')}`, true, `${secsDone}/${SECS.length}`)}<p class="hs-hint">${u('sectionsHint')}</p><div class="secgrid">${cards}${fin}</div>${HS_END}`;
  }
  // ---------- HOME
  // Home sections fold open and closed; each one remembers how you left it.
  function hsOpen(id, title, def, meta) {
    const open = S.hs && id in S.hs ? S.hs[id] : def;
    return `<details class="hsec" data-hs="${id}" ${open ? 'open' : ''}><summary class="sectitle"><h2>${title}</h2><span class="hs-r">${meta ? `<small class="hs-meta">${meta}</small>` : ''}<span class="hs-chev" aria-hidden="true"></span></span></summary><div class="hs-body">`;
  }
  const HS_END = '</div></details>';
  function home() {
    const done = MODS.filter(x => isDone(x.m.id)).length, pct = Math.round(done / MODS.length * 100);
    const nx = nextMod();
    const X2 = TQX.on('home'), prefs = view.name === 'prefs';
    const hero2 = `<section class="hero lrn2"><div><h1>${u('learn')}</h1><div class="progress" role="progressbar" aria-valuenow="${pct}" aria-valuemin="0" aria-valuemax="100" aria-label="${u('overall')}"><i style="width:${pct}%"></i></div><p class="lrn2-n">${done} / ${MODS.length} ${u('modulesDone')}</p>${V9.homeTop(api)}</div></section>`;
    const prefsHead = `<div class="crumb"><button data-go="home">${UIC('home', 16)} ${t(GAME.G.home)}</button></div><h1>${t(['Settings', 'Configurações', 'Ajustes'])}</h1>`;
    $app.innerHTML = `<div class="wrap${X2 ? prefs ? ' only-prefs' : ' no-prefs' : ''}">${X2 ? prefs ? prefsHead : hero2 : `
      <section class="hero"><div>
        <h1>${S.name ? `${u('hi')}, ${esc(S.name)}` : t(['Welcome to TechQuest', 'Bem-vindo ao TechQuest', 'Bienvenido a TechQuest'])}</h1>
        ${resumeCard()}
        ${todayPlan()}
        ${window.V13 ? V13.homeCards(api) : ''}
        ${V9.homeTop(api)}
        ${V9.revCard ? V9.revCard(api) : ''}
        ${done || S.onb ? '' : `<p class="lead"><b>${u('tagline')}</b></p><p>${u('intro')}</p>`}
        <div class="progress" role="progressbar" aria-valuenow="${pct}" aria-valuemin="0" aria-valuemax="100" aria-label="${u('overall')}"><i style="width:${pct}%"></i></div>
        <div class="stats"><span>${UIC('bookOpen', 16)} ${done} / ${MODS.length} ${u('modulesDone')}</span><span>${UIC('star', 16)} ${S.xp} XP</span>${streakNow() ? `<span>${UIC('flame', 16)} ${streakNow()} ${u('streak')}</span>` : ''}<span>${UIC('flag', 16)} ${u('final')}: ${S.final.passed ? u('passed') : (S.final.best ? S.final.best + '%' : '—')}</span></div>
        ${GAME.playerCard(api)}
      </div></section>`}
      ${worldMap()}
      ${hsOpen('more', `${UIC('spark', 22)} ${u('more')}`, false, '16')}
      <div class="grid">
        <button class="scard" style="--sc:#2563EB" data-go="toolkit"><div class="ic">${UIC('briefcase', 26)}</div><h3>${t(V10.T.tk)}</h3><p>${t(V10.T.tkIntro)}</p></button>
        <button class="scard" style="--sc:#0E7490" data-go="gallery"><div class="ic">${UIC('devices', 26)}</div><h3>${t(V12G.T.title)}</h3><p>${t(V12G.T.intro)}</p></button>
        <button class="scard" style="--sc:#B45309" data-go="course"><div class="ic">${UIC('bookOpen', 26)}</div><h3>${t(V11.T.course)}: ${t(V11.T.title)}</h3><p>${t(V11.T.sub)}</p></button>
        <button class="scard" style="--sc:#16A34A" data-go="paths"><div class="ic">${UIC('path', 26)}</div><h3>${t(V9.L.pw)}</h3><p>${t(V9.L.pwIntro)}</p></button>
        <button class="scard" style="--sc:#0D9488" data-go="lab"><div class="ic">${UIC('lab', 26)}</div><h3>${t(V9.L.lab)}</h3><p>${t(V9.L.labIntro)}</p></button>
        <button class="scard" style="--sc:#DB2777" data-go="community"><div class="ic">${UIC('chat', 26)}</div><h3>${t(V9.L.comm)}</h3><p>${t(V9.L.commIntro)}</p></button>
        <button class="scard" style="--sc:#4F46E5" data-go="coverage"><div class="ic">${UIC('target', 26)}</div><h3>${t(V9.L.cov)}</h3><p>${t(V9.L.covIntro)}</p></button>
        <button class="scard" style="--sc:#EA580C" data-go="symptoms"><div class="ic">${UIC('gear', 26)}</div><h3>${t(V9.L.sym)}</h3><p>${t(V9.L.symIntro)}</p></button>
        <button class="scard" style="--sc:#B45309" data-go="careers"><div class="ic">${UIC('briefcase', 26)}</div><h3>${t(V9.L.car)}</h3><p>${t(V9.L.carIntro)}</p></button>
        <button class="scard" style="--sc:#C9A227" data-go="final"><div class="ic">${UIC('award', 26)}</div><h3>${u('final')}</h3><p>${u('finalIntro')}</p></button>
        <button class="scard" style="--sc:#E0464B" data-go="battle"><div class="ic">${UIC('swords', 26)}</div><h3>${u('battle')}</h3><p>${u('battleIntro')}</p></button>
        <button class="scard" style="--sc:#F97316" data-go="arcade"><div class="ic">${UIC('arcade', 26)}</div><h3>${t(GAME.G.arcade)}</h3><p>${t(GAME.G.arcadeIntro)}</p></button>
        <button class="scard" style="--sc:#EAB308" data-go="trophies"><div class="ic">${UIC('trophy', 26)}</div><h3>${t(GAME.G.trophies)}</h3><p>${t(["Your level, avatar and badges.", "Seu nível, avatar e medalhas.", "Tu nivel, avatar e insignias."])}</p></button>
        <button class="scard" style="--sc:#7C3AED" data-go="certs"><div class="ic">${UIC('award', 26)}</div><h3>${t(["Cert Map", "Mapa de Certificações", "Mapa de Certificaciones"])}</h3><p>${t(["See how TechQuest matches CompTIA Tech+ and A+, and take a practice test.", "Veja como o TechQuest combina com a CompTIA Tech+ e A+, e faça um simulado.", "Mira cómo TechQuest coincide con CompTIA Tech+ y A+, y haz un simulacro."])}</p></button>
        <button class="scard" style="--sc:#0EA5E9" data-go="history"><div class="ic">${UIC('clock', 26)}</div><h3>${t(["Time Machine", "Máquina do Tempo", "Máquina del Tiempo"])}</h3><p>${t(["From ENIAC to ChatGPT: explore tech history and play the Time Challenge.", "Do ENIAC ao ChatGPT: explore a história e jogue o Desafio do Tempo.", "Del ENIAC a ChatGPT: explora la historia y juega el Desafío del Tiempo."])}</p></button>
        <button class="scard" style="--sc:#22B8CF" data-go="glossary"><div class="ic">${UIC('book', 26)}</div><h3>${u('glossary')}</h3><p>${GLOSSARY.length} ${t(["tech words explained simply", "palavras de tecnologia explicadas", "palabras de tecnología explicadas"])}</p></button>
        <button class="scard" style="--sc:#16A34A" data-go="teachers"><div class="ic">${UIC('users', 26)}</div><h3>${u('teachers')}</h3><p>${t(["Lesson plans, worksheets, answer keys and more.", "Planos de aula, atividades, gabaritos e mais.", "Planes de clase, fichas, respuestas y más."])}</p></button>
      </div>${HS_END}
      ${hsOpen('settings', `${UIC('gear', 22)} ${t(['Settings, saving and parents', 'Configurações, salvamento e pais', 'Ajustes, guardado y familias'])}`, prefs)}
      <div class="ac-slot"></div><div class="sy-slot"></div>
      <div class="panel" style="margin-bottom:12px"><h3>${t(['Your name', 'Seu nome', 'Tu nombre'])}</h3><form class="namebox"><input maxlength="30" value="${esc(S.name)}" placeholder="${u('namePh')}" aria-label="${u('namePh')}"><button class="btn ghost small">${u('save')}</button></form></div>
      <div class="cols2" style="margin-bottom:16px">
        <div class="panel"><h3>${u('settings')}</h3>
          <div class="field"><label>${u('mode')}</label><div class="seg st-mode"><button data-v="explorer" class="${S.mode === 'explorer' ? 'on' : ''}" aria-pressed="${S.mode === 'explorer'}">${u('explorer')}</button><button data-v="pro" class="${S.mode === 'pro' ? 'on' : ''}" aria-pressed="${S.mode === 'pro'}">${u('pro')}</button></div></div>
          <div class="field"><label>${u('textSize')}</label><div class="seg st-big"><button data-v="0" class="${!S.big ? 'on' : ''}">${u('normal')}</button><button data-v="1" class="${S.big ? 'on' : ''}">${u('large')} A+</button></div></div>
          <p><span class="sw st-hc ${S.hc ? 'on' : ''}" role="switch" aria-checked="${!!S.hc}" tabindex="0"><i></i>${u('contrast')}</span></p>
          ${V9.settingsRows(api)}
          <p><span class="sw st-snd ${S.sound ? 'on' : ''}" role="switch" aria-checked="${!!S.sound}" tabindex="0"><i></i>${u('soundFx')}</span></p>
          <p><span class="sw st-mus ${S.music ? 'on' : ''}" role="switch" aria-checked="${!!S.music}" tabindex="0"><i></i>🎵 ${t(GAME.G.music)}</span></p>
          <p><span class="sw st-vib ${S.vibe !== false ? 'on' : ''}" role="switch" aria-checked="${S.vibe !== false}" tabindex="0"><i></i>📳 ${t(["Vibration (phones)", "Vibração (celulares)", "Vibración (teléfonos)"])}</span></p>
          <p><button class="btn small ghost st-vc">${t(VOICECHECK.L.btn)}</button> <button class="btn small ghost st-test">${t(GAME.G.testSnd)}</button></p><p class="st-snote" style="font-size:.88rem;color:var(--muted)"></p></div>
        <div class="panel"><h3>${u('saveCodeT')}</h3><p>${u('saveCodeTxt')}</p><button class="btn small cpy">${u('copyCode')}</button><textarea class="search codebox" rows="3" readonly aria-label="save code" style="display:none"></textarea>
          <div class="field" style="margin-top:10px"><input class="search ldin" style="margin:0" placeholder="${u('loadPh')}" aria-label="${u('loadPh')}" autocomplete="off"></div><button class="btn small ghost ldb">${u('loadCode')}</button><div class="ldm"></div></div>
      </div>
      ${V9.backupPanel ? V9.backupPanel(api) : ''}
      ${SITE && !isStandalone() ? `<div class="panel tint" style="margin-bottom:16px;--c:#16A34A"><h3>${u('installT')}</h3><p style="margin:0">${u('installHow')}</p>${deferredInstall ? `<p style="margin-top:10px"><button class="btn small inst2" style="--c:#16A34A">📲 ${u('install')}</button></p>` : ''}</div>` : ''}
      <div class="panel" style="margin-bottom:20px"><h3>${u('parentsT')}</h3><p>${u('parents')}</p><p style="color:var(--muted);font-size:.9rem">${canSave ? u('savedLocal') : u('noSave')}</p><button class="btn ghost small rst">${u('reset')}</button></div>${HS_END}
      <p style="text-align:center;margin-top:18px"><button class="btn small ghost" data-go="start">${UIC('home', 16)} ${t(V10.T.startScr)}</button></p>
      <footer>TechQuest Beta v1.2 · EN · PT · ES${SITE ? ` · <a href="privacy.html">${u('privacy')}</a> · <a href="TechQuest-offline.html" __DL_ATTR__>${u('offlineDl')}</a>` : ''}</footer></div>`;
    const $ = s => $app.querySelector(s);
    if (prefs) { const d = $('details[data-hs="settings"]'); if (d) d.open = true; }
    V18.syncPanel($('.sy-slot'), api); VACC.panel($('.ac-slot'), api);
    $app.querySelectorAll('details[data-hs]').forEach(d => d.addEventListener('toggle', () => { S.hs = S.hs || {}; S.hs[d.dataset.hs] = d.open; save(); }));
    const i2 = $('.inst2'); if (i2) i2.onclick = () => $top.querySelector('.inst') && $top.querySelector('.inst').click();
    const f = $('.namebox');
    f.querySelector('input').oninput = e => { S.name = e.target.value.trim().slice(0, 30); save(); };
    f.onsubmit = e => { e.preventDefault(); S.name = f.querySelector('input').value.trim().slice(0, 30); save(); rerender(); toast('✅'); };
    $app.querySelectorAll('.st-mode button').forEach(b => b.onclick = () => { S.mode = b.dataset.v; save(); rerender(); });
    $app.querySelectorAll('.st-big button').forEach(b => b.onclick = () => { S.big = b.dataset.v === '1'; save(); applyPrefs(); rerender(); });
    const tog = (sel, fn) => { const e = $(sel); e.onclick = fn; e.onkeydown = ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); fn(); } }; };
    tog('.st-hc', () => { S.hc = !S.hc; save(); applyPrefs(); rerender(); });
    tog('.st-snd', () => { S.sound = !S.sound; save(); FX.unlock(); applyPrefs(); renderTop(); rerender(); });
    tog('.st-mus', () => { S.music = !S.music; save(); FX.unlock(); applyPrefs(); renderTop(); rerender(); });
    tog('.st-vib', () => { S.vibe = S.vibe === false; save(); applyPrefs(); rerender(); if (S.vibe) FX.play('ok'); });
    $('.st-vc').onclick = () => VOICECHECK.open(api);
    V9.bindHome($app, api, { applyPrefs, rerender });
    $('.st-test').onclick = () => { FX.unlock(); const was = S.sound; FX.setSound(true); FX.play('win'); FX.setSound(was); setTimeout(() => { const st = FX.audioState(); $('.st-snote').textContent = st === 'running' ? '✅ ' + t(["Sound is working. If you heard nothing, turn your volume up.", "O som está funcionando. Se não ouviu nada, aumente o volume.", "El sonido funciona. Si no oíste nada, sube el volumen."]) : t(GAME.G.soundHelp); }, 400); };
    $('.cpy').onclick = async () => {
      const code = FX.makeCode(S); const box = $('.codebox'); box.style.display = ''; box.value = code;
      try { await navigator.clipboard.writeText(code); toast(u('copied')); } catch (e) { box.focus(); box.select(); toast(u('copyFail')); }
    };
    $('.ldb').onclick = () => {
      const d = FX.readCode($('.ldin').value.trim());
      if (!d) { $('.ldm').innerHTML = `<div class="fb bad">${u('loadBad')}</div>`; return; }
      Object.assign(S, { name: d.n || '', done: d.d || {}, acts: d.a || {}, xp: d.x || 0, final: d.f || { best: 0, passed: false }, streak: d.s || { n: 0, last: '' }, best: d.b || {} });
      save(); renderTop(); rerender(); toast(u('loadOk')); FX.play('win');
    };
    if (V9.bindBackup) V9.bindBackup($app, api, rerender);
    let armed = false; const rb = $('.rst');
    rb.onclick = () => { if (!armed) { armed = true; rb.textContent = u('resetSure'); return; } const keep = {}; ['lang', 'sound', 'music', 'vibe', 'mode', 'big', 'hc', 'theme', 'themeBuild', 'dark', 'darkSet', 'calm', 'lite', 'listen'].forEach(k => { if (k in S) keep[k] = S[k]; }); Object.keys(S).forEach(k => delete S[k]); Object.assign(S, DEFAULTS(), keep); save(); renderTop(); rerender(); toast(t(['Progress reset.', 'Progresso apagado.', 'Progreso borrado.'])); };
  }
  function rerender() { render(); }

  // ---------- SECTION
  function section() {
    const s = findSec(view.id); const idx = SECS.indexOf(s);
    document.documentElement.style.setProperty('--c', s.color);
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="learn">${UIC('bookOpen', 16)} ${t(['Learn', 'Aprender', 'Aprender'])}</button> › <span>${t(s.title)}</span></div>
      <div class="sechead"><div class="ic">${UIC.sec(s.id, 34)}</div><div><small style="font-weight:800;color:var(--muted)">${u('unit')} ${idx + 1}</small><h1>${t(s.title)}</h1><p style="margin:0">${t(s.desc)}</p></div></div>
      <div class="mlist">${s.modules.map((m, i) => { const d = S.done[m.id]; return `<button class="mitem ${isDone(m.id) ? 'done' : ''}" data-go="m-${m.id}"><span class="num">${isDone(m.id) ? '✓' : i + 1}</span><span class="tx"><b>${m.icon} ${t(m.title)}${V9.isAdv(m.id) ? ` <span class="adv-tag">${u('adv')}</span>` : ''}</b><span>${t(m.sub)}</span></span>${d ? stars(d.best) : `<span style="color:var(--muted);font-weight:800;font-size:.85rem;white-space:nowrap">${m.min || 10} ${u('minutes')}</span>`}</button>`; }).join('')}</div>
      <div class="navrow">${idx > 0 ? `<button class="btn ghost" data-go="s-${SECS[idx - 1].id}">← ${SECS[idx - 1].icon} ${t(SECS[idx - 1].title)}</button>` : '<span></span>'}${idx < SECS.length - 1 ? `<button class="btn ghost" data-go="s-${SECS[idx + 1].id}">${SECS[idx + 1].icon} ${t(SECS[idx + 1].title)} →</button>` : `<button class="btn" data-go="final">${UIC('award', 16)} ${u('final')}</button>`}</div></div>`;
  }

  // ---------- MODULE
  function moduleView() {
    const x = findMod(view.id); const { m, s } = x;
    document.documentElement.style.setProperty('--c', s.color);
    const acts = m.act ? (Array.isArray(m.act) ? m.act : [m.act]) : [];
    const hasAct = acts.length > 0;
    const step = view.step;
    const stepBtn = (k, ic, lbl, ok) => `<button data-step="${k}" class="${step === k ? 'on' : ''} ${ok ? 'ok' : ''}" aria-current="${step === k ? 'step' : 'false'}">${ic} ${lbl}${ok ? ' ✓' : ''}</button>`;
    const actsDone = acts.every((a, i) => S.acts[m.id + ':' + i]);
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="learn">${UIC('bookOpen', 16)} ${t(['Learn', 'Aprender', 'Aprender'])}</button> › <button data-go="s-${s.id}">${s.icon} ${t(s.title)}</button></div>
      <h1>${m.icon} ${t(m.title)}</h1>${window.V11 ? V11.lessonLink(m.id, t) : ''}
      <div class="steps">${VIDEOS[m.id] ? stepBtn('watch', UIC('play', 18), u('watch'), !!(S.watched && S.watched[m.id])) : ''}${stepBtn('learn', UIC('bookOpen', 18), u('learn'), false)}${hasAct ? stepBtn('practice', UIC('practice', 18), u('practice'), actsDone) : ''}${stepBtn('quiz', UIC('quiz', 18), u('quiz'), isDone(m.id))}</div>
      <div id="stage"></div></div>`;
    $app.querySelectorAll('[data-step]').forEach(b => b.onclick = () => { FX.stopSpeech(); view.step = b.dataset.step; view.card = 0; moduleView(); bindGo($app); });
    const st = $app.querySelector('#stage');
    if (step === 'watch') watch(st, x);
    else if (step === 'learn') learn(st, x, hasAct);
    else if (step === 'practice') practice(st, x, acts);
    else if (step === 'quiz') quizStep(st, x);
    else if (step === 'result') resultStep(st, x);
    if (V9.confusedBox && step !== 'result') V9.confusedBox(st, api, m, step);
  }
  function setStep(k) { FX.stopSpeech(); view.step = k; view.card = 0; moduleView(); bindGo($app); window.scrollTo({ top: 0, behavior: 'smooth' }); }

  function watch(st, x) {
    st.innerHTML = `<div class="tvwrap"></div><div class="navrow"><span></span><button class="btn tl">${u('toLearn')} →</button></div>`;
    TQTV(st.querySelector('.tvwrap'), VIDEOS[x.m.id], { t, lang: S.lang, play: FX.play, onDone: () => {
      S.watched = S.watched || {}; FX.play('ok');
      if (!S.watched[x.m.id]) { S.watched[x.m.id] = 1; save(); addXP(5); bumpStreak(); }
      const b = $app.querySelector('[data-step="watch"]'); if (b) b.classList.add('ok');
      toast(u('watched'));
    } });
    st.querySelector('.tl').onclick = () => setStep('learn');
  }
  function learn(st, x, hasAct) {
    const L = x.m.lesson; const i = Math.min(view.card || 0, L.length - 1); const c = L[i];
    const vz = c.viz ? `<div class="viz">${VIZ[c.viz](t)}</div>` : '';
    const pro = S.mode === 'pro';
    const body = c.deep ? deepHTML(c.deep, 'top') : t(c.p);
    const tryKey = x.m.id + ':try' + i; const tried = !!S.acts[tryKey];
    const tryBox = c.try ? `<div class="try ${tried ? 'done' : ''}"><div class="try-h"><span>${UIC('lab', 16)} ${t(TRYW.h)}</span><small>${tried ? t(TRYW.done) : '⭐ +5 XP'}</small></div>${c.try.intro ? `<div class="inst">${t(c.try.intro)}</div>` : ''}<div class="try-b"></div></div>` : '';
    st.innerHTML = `<div class="lesson" key="${i}"><div class="lhead"><div class="pg">${u('learn')} ${i + 1} ${u('of')} ${L.length}</div>${FX.canSpeak() ? `<button class="btn small ghost spk" aria-live="polite">${u('readAloud')}</button>` : ''}</div><h2>${t(c.h)}</h2>${c.viz ? '' : V21.html(x, i)}<div>${body}</div>${tryBox}${c.deep ? deepHTML(c.deep, 'bottom') : ''}${vz}${c.fact ? `<div class="fact"><b>${UIC('spark', 16)} ${u('funFact')}</b><span>${t(c.fact)}</span></div>` : ''}${c.more ? `<details class="more" ${pro ? 'open' : ''}><summary>${u('goDeeper')}</summary><div>${t(c.more)}</div></details>` : ''}</div>
      <div class="navrow"><button class="btn ghost pv" ${i === 0 ? 'disabled' : ''}>← ${u('prev')}</button><div class="dots" aria-hidden="true">${L.map((_, j) => `<i class="${j === i ? 'on' : ''}"></i>`).join('')}</div>${i < L.length - 1 ? `<button class="btn nx">${u('next')} →</button>` : `<button class="btn go2">${hasAct ? u('toPractice') : u('toQuiz')} →</button>`}</div>`;
    const pv = st.querySelector('.pv'), nx = st.querySelector('.nx'), g2 = st.querySelector('.go2'), spk = st.querySelector('.spk');
    V21.show(st, api, x);
    if (c.try) renderAct(st.querySelector('.try-b'), c.try, () => { if (!S.acts[tryKey]) { S.acts[tryKey] = 1; save(); addXP(5); } const tb = st.querySelector('.try'); if (tb) { tb.classList.add('done'); tb.querySelector('.try-h small').textContent = t(TRYW.done); } FX.play('win'); }, tryKey);
    if (spk) spk.onclick = () => readAloud(st, spk, `<h2>${t(c.h)}</h2>${c.deep ? deepHTML(c.deep, 'top') + deepHTML(c.deep, 'bottom') : t(c.p)}${c.fact ? '<p>' + u('funFact') + ' ' + t(c.fact) + '</p>' : ''}${c.more && (pro || st.querySelector('details.more[open]')) ? '<p>' + t(c.more) + '</p>' : ''}`);
    if (spk && S.listen && !window.__TQ_NOSPLASH) setTimeout(() => { if (document.body.contains(spk)) spk.click(); }, 400);
    if (pv) pv.onclick = () => { FX.stopSpeech(); view.card = i - 1; learn(st, x, hasAct); };
    if (nx) nx.onclick = () => { FX.stopSpeech(); FX.play('click'); view.card = i + 1; learn(st, x, hasAct); window.scrollTo({ top: 0, behavior: 'smooth' }); };
    if (g2) g2.onclick = () => setStep(hasAct ? 'practice' : 'quiz');
  }

  const TRYW = { h: ["Try it now!", "Experimente agora!", "¡Pruébalo ahora!"], done: ["Done", "Feito", "Hecho"] };
  const DW = { an: ["Think of it like this", "Pense assim", "Piénsalo así"], st: ["How it works, step by step", "Como funciona, passo a passo", "Cómo funciona, paso a paso"], ex: ["Real-world example", "Exemplo do mundo real", "Ejemplo del mundo real"], oops: ["Common mistake", "Erro comum", "Error común"], tip: ["Pro tip", "Dica de profissional", "Consejo de experto"] };
  function deepHTML(d, part) {
    if (part === 'top') return `${d.intro ? `<p class="dp-intro">${t(d.intro)}</p>` : ''}${d.an ? `<div class="dp dp-an"><b>${t(DW.an)}</b><p>${t(d.an)}</p></div>` : ''}${d.steps ? `<div class="dp dp-st"><b>${t(DW.st)}</b><ol>${d.steps.map(x => `<li>${t(x)}</li>`).join('')}</ol></div>` : ''}`;
    return `${d.ex ? `<div class="dp dp-ex"><b>${t(DW.ex)}</b><p>${t(d.ex)}</p></div>` : ''}${d.oops ? `<div class="dp dp-oops"><b>${t(DW.oops)}</b><p>${t(d.oops)}</p></div>` : ''}${d.tip ? `<div class="dp dp-tip"><b>${t(DW.tip)}</b><p>${t(d.tip)}</p></div>` : ''}`;
  }
  function readAloud(st, btn, html) {
    let box = st.querySelector('.readalong');
    if (btn.classList.contains('on')) { FX.stopSpeech(); btn.classList.remove('on'); btn.textContent = u('readAloud'); if (box) box.remove(); return; }
    const list = FX.sentences(FX.htmlToText(html)); if (!list.length) return;
    if (!box) { box = document.createElement('div'); box.className = 'readalong'; box.setAttribute('aria-live', 'polite'); st.querySelector('.lhead').after(box); }
    btn.classList.add('on'); btn.textContent = u('stopRead');
    const ios = FX.voiceInfo(S.lang).ios;
    const show = i => { box.innerHTML = `<div class="ra-n">${i + 1} / ${list.length}</div><div class="ra-s">${esc(list[i])}</div>${ios ? `<div class="ra-ios">${u('iosSilent')}</div>` : ''}`; };
    const finish = () => { btn.classList.remove('on'); btn.textContent = u('readAloud'); setTimeout(() => { if (!btn.classList.contains('on') && box.isConnected) box.remove(); }, 1500); };
    const silent = () => { let i = 0; const tick = () => { if (!btn.classList.contains('on') || !box.isConnected) return; if (i >= list.length) { finish(); return; } show(i); const ms = Math.max(1800, list[i].split(/\s+/).length * 420); i++; setTimeout(tick, ms); }; tick(); };
    show(0);
    FX.speakList(list, S.lang, { onsentence: show, onend: finish, onfail: () => {
      if (!btn.classList.contains('on')) return;
      FX.stopSpeech(); box.innerHTML = `<div class="fb bad" style="font-weight:700">${u('speechFail')}</div><button class="btn small ra-go" style="margin-top:8px">${u('readAlong')}</button> <button class="btn small ghost ra-vc" style="margin-top:8px">${t(VOICECHECK.L.btn)}</button>`;
      box.querySelector('.ra-go').onclick = () => silent(); box.querySelector('.ra-vc').onclick = () => VOICECHECK.open(api);
    } });
  }

  function practice(st, x, acts) {
    st.innerHTML = acts.map((a, i) => `<div class="act" data-a="${i}"></div>`).join('') + `<div class="navrow"><button class="btn ghost bk">← ${u('review')}</button><button class="btn tq">${u('toQuiz')} →</button></div>`;
    acts.forEach((a, i) => {
      const el = st.querySelector(`[data-a="${i}"]`);
      const key = x.m.id + ':' + i;
      el.innerHTML = `<h3>${t(a.title) || u('practice')}</h3>${a.intro ? `<p class="inst">${t(a.intro)}</p>` : ''}<div class="body"></div><div class="donemsg" aria-live="polite"></div>`;
      let fired = false;
      const done = () => {
        if (fired) return; fired = true; el.querySelector('.donemsg').innerHTML = `<div class="fb good">${UIC('check', 16)} ${u('activityDone')}</div>`;
        FX.play('win'); bumpStreak();
        if (!S.acts[key]) { S.acts[key] = 1; save(); addXP(10); }
        const sb = $app.querySelector('[data-step="practice"]'); if (sb && acts.every((_, j) => S.acts[x.m.id + ':' + j])) sb.classList.add('ok');
      };
      renderAct(el.querySelector('.body'), a, done, x.m.id + ':' + i);
    });
    st.querySelector('.bk').onclick = () => setStep('learn');
    st.querySelector('.tq').onclick = () => setStep('quiz');
  }

  // ---------- ACTIVITIES
  function renderAct(el, a, done, key) {
    const ctx = { t, done, esc, toast, UI, S, mode: S.mode, play: FX.play, lang: S.lang,
      best: (k, ms) => { const kk = key + ':' + k; if (ms === undefined) return S.best[kk]; if (!S.best[kk] || ms < S.best[kk]) { S.best[kk] = ms; save(); return true; } return false; } };
    if (a.type === 'sort') return actSort(el, a, done);
    if (a.type === 'match') return actMatch(el, a, done);
    if (a.type === 'order') return actOrder(el, a, done);
    if (a.type === 'terminal') return actTerm(el, a, done);
    if (WIDGETS[a.type]) return WIDGETS[a.type](el, a, ctx);
    el.textContent = '?';
  }
  function actSort(el, a, done) {
    const items = shuffle(a.items); let i = 0, right = 0;
    function show() {
      if (i >= items.length) { el.innerHTML = `<div class="sortcard">${u('sortDone')} ${right} / ${items.length}</div>`; done(); return; }
      const it = items[i];
      el.innerHTML = `<p class="inst">${u('sortInst')} (${u('card')} ${i + 1} ${u('of')} ${items.length})</p><div class="sortcard">${t(it.t)}</div><div class="buckets">${a.buckets.map((b, j) => `<button data-b="${j}">${window.TQ_EMO ? TQ_EMO(t(b), 22) : t(b)}</button>`).join('')}</div><div class="fbx" aria-live="polite"></div>`;
      el.querySelectorAll('[data-b]').forEach(btn => btn.onclick = () => {
        const ok = +btn.dataset.b === it.b; if (ok) right++; FX.play(ok ? 'ok' : 'bad');
        el.querySelectorAll('[data-b]').forEach(bb => { bb.disabled = true; if (+bb.dataset.b === it.b) bb.style.borderColor = 'var(--good)'; });
        if (!ok) btn.style.borderColor = 'var(--bad)';
        el.querySelector('.fbx').innerHTML = `<div class="fb ${ok ? 'good' : 'bad'}">${ok ? UIC('check', 16) + ' ' + u('correct') : UIC('x', 16) + ' ' + u('notQuite') + ' ' + u('answerWas') + ': ' + (window.TQ_EMO ? TQ_EMO(t(a.buckets[it.b]), 18) : t(a.buckets[it.b]))}${it.why ? ' ' + t(it.why) : ''}</div><p style="margin-top:10px"><button class="btn small nx">${u('next')} →</button></p>`;
        const nb = el.querySelector('.nx'); nb.onclick = () => { i++; show(); }; nb.focus({ preventScroll: true }); try { const fb = el.querySelector(".fbx") || nb; setTimeout(() => fb.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "nearest" }), 30); } catch (e) {}
      });
    }
    show();
  }
  function actMatch(el, a, done) {
    const P = a.pairs.map((p, i) => ({ l: p[0], r: p[1], i }));
    const L = shuffle(P), R = shuffle(P); let sel = null; let matched = 0;
    el.innerHTML = `<p class="inst">${u('matchInst')}</p><div class="match"><div class="col l">${L.map(p => `<button data-i="${p.i}">${t(p.l)}</button>`).join('')}</div><div class="col r">${R.map(p => `<button data-i="${p.i}">${t(p.r)}</button>`).join('')}</div></div>`;
    el.querySelectorAll('.l button').forEach(b => b.onclick = () => { if (b.classList.contains('ok')) return; el.querySelectorAll('.l button').forEach(x => { x.classList.remove('sel'); x.setAttribute('aria-pressed', 'false'); }); b.classList.add('sel'); b.setAttribute('aria-pressed', 'true'); sel = b; FX.play('click'); });
    el.querySelectorAll('.r button').forEach(b => b.onclick = () => {
      if (b.classList.contains('ok') || !sel) return;
      if (sel.dataset.i === b.dataset.i) { sel.classList.remove('sel'); sel.classList.add('ok'); b.classList.add('ok'); sel.textContent = '✅ ' + sel.textContent; sel = null; matched++; FX.play('ok'); if (matched === P.length) done(); }
      else { FX.play('bad'); b.classList.remove('no'); void b.offsetWidth; b.classList.add('no'); }
    });
  }
  function actOrder(el, a, done) {
    let ord = a.items.map((_, i) => i); do { ord = shuffle(ord); } while (ord.every((v, i) => v === i) && ord.length > 1);
    let checked = null;
    function draw(focusSel) {
      el.innerHTML = `<p class="inst">${u('orderInst')}</p><div class="order">${ord.map((k, pos) => `<div class="it ${checked ? (k === pos ? 'ok' : 'no') : ''}"><span class="n">${pos + 1}</span><span>${t(a.items[k])}</span><button data-up="${pos}" aria-label="up">▲</button><button data-dn="${pos}" aria-label="down">▼</button></div>`).join('')}</div><button class="btn small ck">${u('check')}</button><div class="fbx" aria-live="polite"></div>`;
      el.querySelectorAll('[data-up]').forEach(b => b.onclick = () => { const p = +b.dataset.up; if (p > 0) { [ord[p - 1], ord[p]] = [ord[p], ord[p - 1]]; checked = null; draw(`[data-up="${p - 1}"]`); } });
      el.querySelectorAll('[data-dn]').forEach(b => b.onclick = () => { const p = +b.dataset.dn; if (p < ord.length - 1) { [ord[p + 1], ord[p]] = [ord[p], ord[p + 1]]; checked = null; draw(`[data-dn="${p + 1}"]`); } });
      if (focusSel && el.contains(document.activeElement) === false && document.activeElement === document.body) { const f = el.querySelector(focusSel); if (f) f.focus({ preventScroll: true }); }
      el.querySelector('.ck').onclick = () => {
        checked = true; const ok = ord.every((k, i) => k === i); draw(); FX.play(ok ? 'ok' : 'bad');
        el.querySelector('.fbx').innerHTML = ok ? `<div class="fb good">${UIC('check', 16)} ${u('correct')}${a.why ? ' ' + t(a.why) : ''}</div>` : `<div class="fb bad">${u('orderBad')}</div>`;
        if (ok) { el.querySelectorAll('.order button, .ck').forEach(b => b.disabled = true); done(); }
      };
    }
    draw();
  }
  function actTerm(el, a, done) {
    const M = a.missions; let cur = 0; const auto = S.mode === 'explorer'; let showHint = auto;
    el.innerHTML = `<p class="inst" style="font-size:.9rem">${u('termTip')}</p><h4>${u('missions')}</h4><ul class="missions"></ul><div class="th"></div>`;
    const $m = el.querySelector('.missions');
    function drawM() {
      $m.innerHTML = M.map((m, i) => `<li class="${i < cur ? 'ok' : i === cur ? 'cur' : ''}"><span class="ck">${i < cur ? UIC('check', 16) : i === cur ? UIC('play', 16) : '<span class="dot"></span>'}</span><span>${t(m.t)}${i === cur && m.hint ? (showHint ? ` <button class="usehint" title="${u('hint')}"><code>${esc(m.hint)}</code> ↵</button>` : ` <button class="hintbtn">💡 ${u('hint')}</button>`) : ''}</span></li>`).join('');
      const hb = $m.querySelector('.hintbtn'); if (hb) hb.onclick = () => { showHint = true; drawM(); };
      const uh = $m.querySelector('.usehint'); if (uh) uh.onclick = () => term.setInput(M[cur].hint);
      if (cur >= M.length) { $m.insertAdjacentHTML('beforeend', `<li class="ok">${UIC('check', 16)} ${u('allMissions')}</li>`); }
    }
    const term = Terminal(el.querySelector('.th'), a.shell, {
      placeholder: u('typeHere'), ext: a.ext,
      onCommand(cmd, api) {
        if (cur >= M.length) return;
        const m = M[cur];
        let ok = true;
        if (m.re && !(new RegExp(m.re, 'i')).test(cmd)) ok = false;
        if (ok && m.exists && !api.existsRel(m.exists)) ok = false;
        if (ok && m.cwd && api.cwdName().toLowerCase() !== m.cwd.toLowerCase()) ok = false;
        if (ok && m.home && !api.atHome()) ok = false;
        if (ok) { cur++; showHint = auto; FX.play('ok'); api.print('✔ ' + t(["Mission complete!", "Missão cumprida!", "¡Misión cumplida!"]) + (cur < M.length ? '' : ' 🏆'), 'ok'); drawM(); if (cur >= M.length) done(); }
      }
    });
    drawM();
  }

  // ---------- QUIZ
  function runQuiz(el, qs, onFinish, opts) {
    opts = opts || {};
    let i = 0, score = 0;
    function show() {
      const q = qs[i];
      if (q.ty === 'type') {
        el.innerHTML = `<div class="quiz">${opts.head ? opts.head(i) : ''}<div class="qtop"><span>${u('question')} ${i + 1} ${u('of')} ${qs.length} · ⌨️ ${t(["Type the answer", "Digite a resposta", "Escribe la respuesta"])}</span><span>${opts.noScore ? '' : `${opts.label || ''} ${u('score')}: ${score}`}</span></div><div class="progress" style="height:8px;margin-bottom:16px"><i style="width:${Math.round(i / qs.length * 100)}%"></i></div><div class="q" id="qq">${t(q.q)}</div><form class="tq-f row">${q.pre ? `<span class="mono">${esc(q.pre)}</span>` : ''}<input class="tq-in ${q.mono ? 'mono' : ''}" autocomplete="off" autocapitalize="off" spellcheck="false" aria-labelledby="qq" placeholder="${t(["Type here…", "Digite aqui…", "Escribe aquí…"])}"><button class="btn">${u('check')}</button></form><div class="fbx" aria-live="polite"></div></div>`;
        const inp = el.querySelector('.tq-in'); inp.focus({ preventScroll: true });
        el.querySelector('.tq-f').onsubmit = ev => {
          ev.preventDefault(); if (!inp.value.trim()) return; inp.readOnly = true; el.querySelector('.tq-f button').disabled = true;
          const ok = TQ_MATCH(inp.value, q.ans, t); V9.qhook(api, q, ok); if (ok) score++; FX.play(ok ? 'ok' : 'bad'); inp.classList.add(ok ? 'good' : 'bad');
          const show = q.show ? t(q.show) : Array.isArray(q.ans) ? (Array.isArray(q.ans[0]) ? t(q.ans[0]) : q.ans[0]) : q.ans;
          el.querySelector('.fbx').innerHTML = `<div class="fb ${ok ? 'good' : 'bad'}">${ok ? UIC('check', 16) + ' ' + u('correct') : UIC('x', 16) + ' ' + u('notQuite') + ' ' + u('answerWas') + ': <code>' + esc(String(show)) + '</code>.'} ${q.e ? t(q.e) : ''}</div><p style="margin-top:12px"><button class="btn nx">${i < qs.length - 1 ? u('next') + ' →' : '🏁 ' + u('continue')}</button></p>`;
          V20.answer(api, ok, el, i === 0); if (opts.onAnswer) opts.onAnswer(i, ok);
          const nb = el.querySelector('.nx'); nb.focus({ preventScroll: true }); try { const fb = el.querySelector(".fbx") || nb; setTimeout(() => fb.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "nearest" }), 30); } catch (e) {}
          nb.onclick = () => { i++; if (i < qs.length) { if (opts.between) opts.between(i, show2); else show2(); } else onFinish(score, qs.length); };
        };
        return;
      }
      const order = shuffle(q.o.map((_, k) => k));
      el.innerHTML = `<div class="quiz">${opts.head ? opts.head(i) : ''}<div class="qtop"><span>${u('question')} ${i + 1} ${u('of')} ${qs.length}</span><span>${opts.noScore ? '' : `${opts.label || ''} ${u('score')}: ${score}`}</span></div><div class="progress" style="height:8px;margin-bottom:16px"><i style="width:${Math.round(i / qs.length * 100)}%"></i></div><div class="q" id="qq">${t(q.q)}</div><div class="opts" role="group" aria-labelledby="qq">${order.map((k, n) => `<button data-k="${k}"${window.__TQFAST && k === q.a ? ' data-ok="1"' : ''}><span class="L">${'ABCD'[n]}</span><span>${t(q.o[k])}</span></button>`).join('')}</div><div class="fbx" aria-live="polite"></div></div>`;
      el.querySelectorAll('.opts button').forEach(b => b.onclick = () => {
        const k = +b.dataset.k; const ok = k === q.a; if (ok) score++; V9.qhook(api, q, ok); FX.play(ok ? 'ok' : 'bad');
        el.querySelectorAll('.opts button').forEach(x => { x.disabled = true; if (+x.dataset.k === q.a) x.classList.add('right'); });
        if (!ok) b.classList.add('wrong');
        el.querySelector('.fbx').innerHTML = `<div class="fb ${ok ? 'good' : 'bad'}">${ok ? UIC('check', 16) + ' ' + u('correct') : UIC('x', 16) + ' ' + u('notQuite')} ${q.e ? t(q.e) : ''}</div><p style="margin-top:12px"><button class="btn nx">${i < qs.length - 1 ? u('next') + ' →' : '🏁 ' + u('continue')}</button></p>`;
        V20.answer(api, ok, el, i === 0); if (opts.onAnswer) opts.onAnswer(i, ok);
        const nb = el.querySelector('.nx'); nb.focus({ preventScroll: true }); try { const fb = el.querySelector(".fbx") || nb; setTimeout(() => fb.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "nearest" }), 30); } catch (e) {}
        nb.onclick = () => { i++; if (i < qs.length) { if (opts.between) opts.between(i, show); else show(); } else onFinish(score, qs.length); };
      });
    }
    const show2 = () => show();
    if (opts.between) opts.between(0, show); else show();
  }
  function quizStep(st, x) {
    const qs = x.m.tq ? x.m.quiz.slice(0, 2).concat(x.m.tq, x.m.quiz.slice(2)) : x.m.quiz;
    runQuiz(st, qs, (score, total) => {
      const need = Math.ceil(total * 0.6);
      const passed = score >= need;
      const prev = S.done[x.m.id] || { best: 0, passed: false };
      const pts = s => s >= need ? 30 + 10 * s : 0;
      const gain = Math.max(0, pts(score) - pts(prev.best));
      S.done[x.m.id] = { best: Math.max(prev.best, score), passed: prev.passed || passed };
      if (passed) { bumpStreak(); if (V9.revSeed) V9.revSeed(api, x.m.id); }
      save();
      view.last = { score, total, passed, gain, first: passed && !prev.passed };
      if (gain) addXP(gain);
      setStep('result');
      if (passed) { FX.play('win'); }
    });
  }
  function resultStep(st, x) {
    const r = view.last || { score: S.done[x.m.id] ? S.done[x.m.id].best : 0, total: x.m.quiz.length + (x.m.tq ? x.m.tq.length : 0), passed: isDone(x.m.id), gain: 0 };
    const idx = MODS.indexOf(x); const nxt = MODS[idx + 1];
    const fb = S.fb[x.m.id];
    st.innerHTML = `<div class="quiz result"><div class="big rs-ic ${r.passed ? 'ok' : 'no'}">${UIC(r.passed ? (r.score === r.total ? 'award' : 'check') : 'target', 44)}</div><h2>${r.passed ? u('moduleDone') : u('notQuite')}</h2>${stars(r.score, r.total)}<p style="font-size:1.2rem;font-weight:800">${u('score')}: ${r.score} / ${r.total}${r.gain ? ` · +${r.gain} ${u('xpGained')}` : ''}</p>${r.passed ? '' : `<p>${u('keepGoing').replace('{need}', Math.ceil((r.total || 5) * 0.6)).replace('{total}', r.total || 5)}</p>`}
      ${V20.result(api, x, r)}<p class="rs-note">${r.passed ? u('bitGood') : u('bitTry')}</p>
      <div class="row" style="justify-content:center;margin-top:14px">${r.passed && nxt ? `<button class="btn" data-go="m-${nxt.m.id}">${u('nextModule')}: ${nxt.m.icon} ${t(nxt.m.title)} →</button>` : ''}${r.passed && !nxt ? `<button class="btn" data-go="final">${UIC('award', 16)} ${u('final')}</button>` : ''}<button class="btn ghost rq">${u('retake')}</button><button class="btn ghost rv">${u('review')}</button><button class="btn ghost" data-go="s-${x.s.id}">${u('backToSection')}</button></div>
      <div class="fbq"><span>${u('feedbackQ')}</span> <button class="mini-btn" data-fb="1" aria-label="${t(['Helpful','Útil','Útil'])}" aria-pressed="${fb === 1}">👍</button><button class="mini-btn" data-fb="-1" aria-label="${t(['Not helpful','Não foi útil','No fue útil'])}" aria-pressed="${fb === -1}">👎</button> <span class="fbt">${fb ? u('thanks') : ''}</span></div></div>`;
    st.querySelector('.rq').onclick = () => setStep('quiz');
    st.querySelector('.rv').onclick = () => setStep('learn');
    st.querySelectorAll('[data-fb]').forEach(b => b.onclick = () => { S.fb[x.m.id] = +b.dataset.fb; save(); st.querySelector('.fbt').textContent = u('thanks'); st.querySelectorAll('[data-fb]').forEach(z => z.setAttribute('aria-pressed', String(z === b))); });
  }

  // ---------- GLOSSARY
  function glossary() {
    document.documentElement.style.setProperty('--c', '#22B8CF');
    const sorted = GLOSSARY.slice().sort((a, b) => t(a[0]).localeCompare(t(b[0]), S.lang));
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="learn">${UIC('bookOpen', 16)} ${t(['Learn', 'Aprender', 'Aprender'])}</button> › <span>${u('glossary')}</span></div><h1>${u('glossary')}</h1><input class="search" placeholder="${u('searchPh')}" aria-label="${u('searchPh')}"><div class="gl"></div></div>`;
    const box = $app.querySelector('.gl'), inp = $app.querySelector('.search');
    const draw = () => { const q = inp.value.toLowerCase().trim(); box.innerHTML = sorted.filter(g => !q || (t(g[0]) + ' ' + t(g[1])).toLowerCase().includes(q)).map(g => `<div><b>${esc(t(g[0]))}</b><br>${esc(t(g[1]))}</div>`).join('') || '<p>—</p>'; };
    inp.oninput = draw; draw();
  }

  // ---------- question pool
  function pool(n) {
    const per = []; SECS.forEach(s => { const qs = []; s.modules.forEach(m => m.quiz.forEach(q => qs.push(q))); per.push(shuffle(qs)); });
    const picked = shuffle(per).map(p => p[0]); const rest = shuffle([].concat(...per.map(p => p.slice(1))));
    while (picked.length < n && rest.length) picked.push(rest.pop());
    return shuffle(picked).slice(0, n);
  }

  // ---------- FINAL CHALLENGE
  function finalView() {
    document.documentElement.style.setProperty('--c', '#C9A227');
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="learn">${UIC('bookOpen', 16)} ${t(['Learn', 'Aprender', 'Aprender'])}</button> › <span>${u('final')}</span></div><h1>${u('final')}</h1><div id="fz"><div class="panel"><p>${u('finalIntro')}</p><p><b>${u('best')}:</b> ${S.final.best ? S.final.best + '%' : '—'} ${S.final.passed ? '✅' : ''}</p><p>📚 ${MODS.filter(x => isDone(x.m.id)).length} / ${MODS.length} ${u('modulesDone')}</p><div class="row"><button class="btn sf">${u('startFinal')}</button><button class="btn ghost" data-go="certificate">📜 ${u('cert')}</button></div></div></div></div>`;
    $app.querySelector('.sf').onclick = () => {
      runQuiz($app.querySelector('#fz'), pool(15), (score, total) => {
        const pct = Math.round(score / total * 100); const pass = pct >= 70;
        const first = pass && !S.final.passed;
        S.final.best = Math.max(S.final.best, pct); S.final.passed = S.final.passed || pass; save();
        if (first) addXP(100);
        if (pass) { FX.play('win'); FX.confetti(140); bumpStreak(); }
        $app.querySelector('#fz').innerHTML = `<div class="quiz result"><div class="big rs-ic ${pass ? 'ok mastered' : 'no'}">${UIC(pass ? 'award' : 'target', 44)}</div><h2>${pass ? u('finalPass') : u('finalFail')}</h2><p style="font-size:1.3rem;font-weight:900">${score} / ${total} (${pct}%)</p><div class="row" style="justify-content:center">${pass ? `<button class="btn" data-go="certificate">📜 ${u('cert')}</button>` : ''}<button class="btn ghost" data-go="home">${UIC('home', 16)} ${u('home')}</button></div></div>`;
        bindGo($app);
      }, { label: '🏆' });
    };
  }

  // ---------- QUIZ BATTLE (2 players, pass the device)
  function battleView() {
    document.documentElement.style.setProperty('--c', '#E0464B');
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="learn">${UIC('bookOpen', 16)} ${t(['Learn', 'Aprender', 'Aprender'])}</button> › <span>${u('battle')}</span></div><h1>${u('battle')}</h1><div id="bz"><div class="panel"><p>${u('battleIntro')}</p>
      <div class="cols2"><div class="field"><label for="bt-p1">🔴 ${u('player')} 1</label><input id="bt-p1" class="p1" maxlength="16" value="${u('player')} 1"></div><div class="field"><label for="bt-p2">🔵 ${u('player')} 2</label><input id="bt-p2" class="p2" maxlength="16" value="${u('player')} 2"></div></div>
      <div class="field"><label>${u('qEach')}</label><div class="seg nq">${[3, 5, 8].map(n => `<button data-n="${n}" class="${n === 5 ? 'on' : ''}">${n}</button>`).join('')}</div></div>
      <button class="btn sb">${u('startBattle')}</button></div></div></div>`;
    let nq = 5;
    $app.querySelectorAll('.nq button').forEach(b => b.onclick = () => { nq = +b.dataset.n; $app.querySelectorAll('.nq button').forEach(x => x.classList.toggle('on', x === b)); });
    $app.querySelector('.sb').onclick = () => {
      const names = [$app.querySelector('.p1').value.trim() || u('player') + ' 1', $app.querySelector('.p2').value.trim() || u('player') + ' 2'];
      const qs = pool(nq * 2); const sc = [0, 0]; const bz = $app.querySelector('#bz');
      const who = i => i % 2;
      runQuiz(bz, qs, () => {
        const w = sc[0] === sc[1] ? -1 : sc[0] > sc[1] ? 0 : 1;
        FX.play('win'); FX.confetti(120);
        bz.innerHTML = `<div class="quiz result"><div class="big rs-ic ok">${UIC(w < 0 ? 'users' : 'award', 44)}</div><h2>${w < 0 ? u('tie') : `${w ? '🔵' : '🔴'} ${esc(names[w])} ${u('wins')}`}</h2><div class="kpis" style="max-width:420px;margin:12px auto"><div class="kpi"><b>${sc[0]}</b>🔴 ${esc(names[0])}</div><div class="kpi"><b>${sc[1]}</b>🔵 ${esc(names[1])}</div></div><div class="row" style="justify-content:center"><button class="btn again">${u('again')}</button><button class="btn ghost" data-go="home">${UIC('home', 16)} ${u('home')}</button></div></div>`;
        bz.querySelector('.again').onclick = () => battleView(); bindGo($app);
      }, {
        label: '⚔️', noScore: true,
        head: i => `<div class="battlebar"><span class="${who(i) === 0 ? 'on' : ''}">🔴 ${esc(names[0])}: <b>${sc[0]}</b></span><span class="${who(i) === 1 ? 'on' : ''}">🔵 ${esc(names[1])}: <b>${sc[1]}</b></span></div>`,
        onAnswer: (i, ok) => { if (ok) sc[who(i)]++; const bar = bz.querySelector('.battlebar'); if (bar) bar.outerHTML = `<div class="battlebar"><span class="${who(i) === 0 ? 'on' : ''}">🔴 ${esc(names[0])}: <b>${sc[0]}</b></span><span class="${who(i) === 1 ? 'on' : ''}">🔵 ${esc(names[1])}: <b>${sc[1]}</b></span></div>`; },
        between: (i, show) => { bz.innerHTML = `<div class="quiz result"><div class="big">${who(i) ? '🔵' : '🔴'}</div><h2>${u('turnOf')} ${esc(names[who(i)])}</h2><p>${u('passIt')}</p><button class="btn rdy">${u('ready')}</button></div>`; const r = bz.querySelector('.rdy'); r.focus({ preventScroll: true }); r.onclick = () => { FX.play('click'); show(); }; },
      });
    };
  }

  // ---------- CERTIFICATE
  function certView() {
    document.documentElement.style.setProperty('--c', '#C9A227');
    const CS = V9.certStatus ? V9.certStatus(api) : { ok: allDone() && S.final.passed }; const ok = CS.ok || !!S.certV1;
    const dateStr = new Date().toLocaleDateString(S.lang === 'pt' ? 'pt-BR' : S.lang, { year: 'numeric', month: 'long', day: 'numeric' });
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="learn">${UIC('bookOpen', 16)} ${t(['Learn', 'Aprender', 'Aprender'])}</button> › <span>${u('cert')}</span></div>${ok ? `<div class="cert"><div class="cert-ic">${UIC('award', 52)}</div><h1>${u('certTitle')}</h1><div class="nm">${esc(S.name || u('student'))}</div><p>${u('certText')}</p>${CS.ok ? `<p class="cert-seal">${t(V9.REV.R.seal)}</p>` : `<p class="muted noprint">${t(V9.REV.R.kept)}</p>`}<div class="tags">${UI.topicsT[li()].map(x => `<span class="chip">${x}</span>`).join('')}</div><p><b>TechQuest</b> · ${u('date')}: ${dateStr} · ⭐ ${S.xp} XP · ${u('final')}: ${S.final.best}%</p>${V9.certIdHtml ? V9.certIdHtml(api) : ''}</div><p style="text-align:center;color:var(--muted)">📸 ${u('certTip')}</p>${SITE ? `<p style="text-align:center" class="noprint"><button class="btn prt">${UIC('download', 18)} ${u('printCert')}</button></p>` : ''}` : `<div class="panel" style="text-align:center"><div class="rs-ic no" style="color:var(--muted);background:color-mix(in srgb,var(--ink) 7%,transparent)">${UIC('lock', 40)}</div><h2>${u('cert')}</h2><p>${u('certLocked')}</p><div style="text-align:left;max-width:640px;margin:0 auto">${V9.certChecklist ? V9.certChecklist(api) : ''}</div><div class="row" style="justify-content:center">${nextMod() ? `<button class="btn" data-go="m-${nextMod().m.id}">▶ ${t(nextMod().m.title)}</button>` : ''}<button class="btn ghost" data-go="final">${UIC('award', 16)} ${u('final')}</button></div></div>`}<p class="noprint" style="text-align:center;margin-top:14px"><button class="btn small ghost" data-go="verify">${UIC('check', 16)} ${t(['Check a certificate', 'Conferir um certificado', 'Verificar un certificado'])}</button> ${V9.skillsLink ? V9.skillsLink(api) : ''}</p></div>`;
  }

  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('.prt'); if (b) { try { window.print(); } catch (er) {} } });
  const api = { S, MODS, SECS, t, u, esc, li, SITE, LABPAGE: SITE || !!window.TQ_PREVIEW, go, save, flush, isDark, loadNote: () => loadNote, bindGo, stars, isDone, runQuiz, shuffle, addXP, play: FX.play, confetti: FX.confetti, renderAct, renderTop, toast, setLang, nextMod, findMod, streakNow, applyPrefs, speak: (txt) => FX.speak && FX.speak(txt, S.lang), check: () => GAME.check(api), rerender: () => { renderTop(); render(); }, onboard: () => V9.onboard(api, { applyPrefs, rerender: render }, true) };
  if (window.V13) V13.init(api);
  // ---------- start
  document.documentElement.lang = S.lang === 'pt' ? 'pt-BR' : S.lang;
  S.langs = S.langs || {}; S.langs[S.lang] = 1;
  // v9.8: the certificate now needs mastery + labs + an 80% A+ exam. Anyone who already earned it under the old rule keeps it.
  if (!S.certRule2) { const NEW98 = ['hw9', 'hw10', 'hw11', 'hw12', 'st6', 'net17', 'cl9', 'os5', 'os6', 'os7', 'sec8', 'sec9', 'sec10', 'hd3', 'hd4']; if (S.final.passed && MODS.every(x => NEW98.includes(x.m.id) || isDone(x.m.id))) S.certV1 = true; S.certRule2 = 1; save(); }
  applyPrefs(); renderTop(); route();
  if (loadNote === 'damaged') setTimeout(() => toast(t(['Your saved progress was damaged and could not be read. A copy was kept on this device; you can restore a backup in Settings.', 'Seu progresso salvo estava danificado e não pôde ser lido. Uma cópia foi guardada neste aparelho; você pode restaurar um backup em Configurações.', 'Tu progreso guardado estaba dañado y no se pudo leer. Se guardó una copia en este dispositivo; puedes restaurar una copia de seguridad en Configuración.'])), 1800);
  GAME.splash(api, () => { applyPrefs(); renderTop(); render(); if (view.name === 'home' && !TQX.on('start')) V9.onboard(api, { applyPrefs, rerender: render, done: () => V17.auto(api) }); setTimeout(() => V17.auto(api), 500); });
  setTimeout(() => V17.auto(api), 300); // the start screen was already passed in this session (for example, coming back from the Lab page)
  // soft tap sound + haptic on every button outside the activities (activities play their own sounds)
  document.addEventListener('pointerdown', e => { const b = e.target.closest && e.target.closest('button, [role=button], .mitem, .scard'); if (b && !b.disabled && !b.closest('.act, .try, .tv, .term, .splash')) FX.play('tap'); }, { passive: true });
  const boot = document.getElementById('boot'); if (boot) boot.remove();
  if (window.__tqTap) { const c = document.querySelector('.sp-cover'); if (c) c.click(); } // tapped while the app was still loading
  V18.preview(api); V18.startBooks(api); if (/^https?:/.test(location.protocol)) V18.start(api);
  window.__TQ = { S, MODS, go, FX, api };
})();
