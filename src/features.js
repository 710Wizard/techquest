/* TechQuest shared features: sound effects, confetti, read-aloud, save codes, accessibility helpers */
(function () {
  // ---------- Sound (Web Audio, no files needed)
  // Browsers (especially iPhone/iPad) only allow sound after the first tap, so we "unlock" audio on the first touch/click/key.
  let ctx = null; let enabled = true; let master = null; let unlocked = false; let vibeOn = true;
  function ac() {
    try {
      if (!ctx) { ctx = new (window.AudioContext || window.webkitAudioContext)(); master = ctx.createGain(); master.gain.value = 0.9; master.connect(ctx.destination); }
      if (ctx.state === 'suspended' || ctx.state === 'interrupted') ctx.resume();
      return ctx;
    } catch (e) { return null; }
  }
  function silentWav() { // tiny silent WAV, played through an <audio> tag so the iPhone silent switch doesn't mute Web Audio
    const n = 800, buf = new ArrayBuffer(44 + n), v = new DataView(buf); const w = (o, str) => [...str].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
    w(0, 'RIFF'); v.setUint32(4, 36 + n, true); w(8, 'WAVE'); w(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, 8000, true); v.setUint32(28, 8000, true); v.setUint16(32, 1, true); v.setUint16(34, 8, true); w(36, 'data'); v.setUint32(40, n, true); for (let i = 0; i < n; i++) v.setUint8(44 + i, 128);
    return URL.createObjectURL(new Blob([buf], { type: 'audio/wav' }));
  }
  function unlock() {
    const c = ac(); if (!c) return;
    try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch (e) {}
    try { const b = c.createBuffer(1, 1, 22050), src = c.createBufferSource(); src.buffer = b; src.connect(c.destination); src.start(0); } catch (e) {}
    if (!unlocked) { try { const el = new Audio(silentWav()); el.setAttribute('playsinline', ''); el.volume = 0.01; const pr = el.play(); if (pr && pr.catch) pr.catch(() => {}); } catch (e) {} }
    unlocked = true;
    primeSpeech();
    if (musicWanted) startMusic();
  }
  ['pointerdown', 'touchend', 'keydown', 'click'].forEach(ev => window.addEventListener(ev, () => { if (!ctx || ctx.state !== 'running') unlock(); }, { capture: true, passive: true }));
  function tone(freq, start, dur, type, vol, dest) {
    const c = ac(); if (!c) return;
    const t0 = c.currentTime + 0.01 + start;
    const o = c.createOscillator(), g = c.createGain();
    o.type = type || 'sine'; o.frequency.setValueAtTime(freq, t0);
    g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(vol || 0.2, t0 + 0.012); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
    o.connect(g); g.connect(dest || master); o.start(t0); o.stop(t0 + dur + 0.05);
  }
  function slide(f1, f2, dur, type, vol) { const c = ac(); if (!c) return; const t0 = c.currentTime + 0.01, o = c.createOscillator(), g = c.createGain(); o.type = type || 'sine'; o.frequency.setValueAtTime(f1, t0); o.frequency.exponentialRampToValueAtTime(f2, t0 + dur); g.gain.setValueAtTime(vol || 0.15, t0); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur); o.connect(g); g.connect(master); o.start(t0); o.stop(t0 + dur + 0.05); }
  const SOUNDS = {
    tap: () => tone(1200, 0, 0.035, 'sine', 0.08),
    click: () => tone(900, 0, 0.05, 'triangle', 0.14),
    pop: () => slide(400, 900, 0.09, 'sine', 0.2),
    ok: () => { tone(660, 0, 0.12, 'triangle', 0.28); tone(990, 0.09, 0.22, 'triangle', 0.28); },
    bad: () => { tone(240, 0, 0.16, 'square', 0.1); tone(170, 0.12, 0.24, 'square', 0.09); },
    win: () => { [523, 659, 784, 1047].forEach((f, i) => tone(f, i * 0.11, 0.28, 'triangle', 0.25)); tone(1568, 0.46, 0.4, 'sine', 0.12); },
    boot: () => { [392, 523, 659, 784].forEach((f, i) => tone(f, i * 0.12, 0.32, 'sine', 0.2)); },
    coin: () => { tone(988, 0, 0.08, 'square', 0.1); tone(1319, 0.07, 0.25, 'square', 0.1); },
    whoosh: () => slide(300, 1400, 0.18, 'sawtooth', 0.04),
    badge: () => { [784, 988, 1175, 1568].forEach((f, i) => tone(f, i * 0.08, 0.3, 'triangle', 0.22)); },
    levelup: () => { [523, 659, 784, 659, 784, 1047].forEach((f, i) => tone(f, i * 0.1, 0.22, 'square', 0.12)); [1047, 1319, 1568].forEach((f, i) => tone(f, 0.62 + i * 0.02, 0.8, 'triangle', 0.16)); },
  };
  function play(name) { if (!enabled) return; try { SOUNDS[name] && SOUNDS[name](); } catch (e) {} if (vibeOn && navigator.vibrate) { try { navigator.vibrate(name === 'bad' ? [30, 40, 30] : name === 'win' || name === 'levelup' ? [20, 30, 20, 30, 40] : name === 'ok' ? 15 : 0); } catch (e) {} } }
  // ---------- Background music: a gentle, generated chiptune loop (no files)
  let musicHeld = false, musicWanted = false, musicTimer = null, musicGain = null, step = 0, nextT = 0;
  const PROG = [[262, 330, 392], [196, 247, 294], [220, 262, 330], [175, 220, 262]]; // C G Am F
  const MEL = [0, 1, 2, 1, 2, 1, 0, 2];
  function startMusic() {
    if (musicHeld) return; const c = ac(); if (!c || musicTimer) return;
    if (!musicGain) { musicGain = c.createGain(); musicGain.gain.value = 0.05; musicGain.connect(master); }
    nextT = c.currentTime + 0.1;
    musicTimer = setInterval(() => {
      if (!ctx || ctx.state !== 'running') return;
      while (nextT < ctx.currentTime + 0.4) {
        const ch = PROG[Math.floor(step / 8) % 4], k = step % 8, beat = 0.28;
        const n = ch[MEL[k]] * 2; const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'triangle'; o.frequency.value = n;
        g.gain.setValueAtTime(0.0001, nextT); g.gain.exponentialRampToValueAtTime(0.5, nextT + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, nextT + beat * 0.9);
        o.connect(g); g.connect(musicGain); o.start(nextT); o.stop(nextT + beat);
        if (k === 0) { const b = ctx.createOscillator(), bg = ctx.createGain(); b.type = 'sine'; b.frequency.value = ch[0] / 2; bg.gain.setValueAtTime(0.0001, nextT); bg.gain.exponentialRampToValueAtTime(0.7, nextT + 0.05); bg.gain.exponentialRampToValueAtTime(0.0001, nextT + beat * 8); b.connect(bg); bg.connect(musicGain); b.start(nextT); b.stop(nextT + beat * 8); }
        nextT += beat; step++;
      }
    }, 100);
  }
  function stopMusic() { clearInterval(musicTimer); musicTimer = null; }
  function music(on) { musicWanted = !!on; if (on) { if (ctx && ctx.state === 'running') startMusic(); } else stopMusic(); }
  // the audiobook has its own background music switch, so the app's music waits while a book is being read aloud
  function holdMusic(on) { musicHeld = !!on; if (on) stopMusic(); else if (musicWanted && ctx && ctx.state === 'running') startMusic(); }
  function musicVol(v) { if (musicGain) musicGain.gain.value = v; }
  // Quieter music while a voice is talking, so every word is easy to hear
  let ducked = false;
  function duck(on) {
    on = !!on; if (on === ducked) return; ducked = on;
    try { const c = ctx; if (!c) return; const t0 = c.currentTime;
      if (musicGain) { musicGain.gain.cancelScheduledValues(t0); musicGain.gain.setTargetAtTime(on ? 0.015 : 0.05, t0, 0.15); }
      if (bedGain) { bedGain.gain.cancelScheduledValues(t0); bedGain.gain.setTargetAtTime(on ? 0.02 : 0.07, t0, 0.15); } } catch (e) {}
  }
  // ---------- Video soundtrack: a soft "TV show" bed that plays while a TechQuest TV video runs
  let bedTimer = null, bedGain = null, bedStep = 0, bedT = 0;
  const BED = [[262, 330, 392, 494], [220, 262, 330, 392], [175, 220, 262, 330], [196, 247, 294, 349]]; // Cmaj7 Am7 Fmaj7 G7
  function bed(on) {
    if (!on) { clearInterval(bedTimer); bedTimer = null; if (bedGain && ctx) { try { bedGain.gain.setTargetAtTime(0.0001, ctx.currentTime, 0.2); } catch (e) {} } return; }
    if (!enabled || bedTimer) return; if (musicTimer) return; // the game music is already playing
    const c = ac(); if (!c) return;
    if (!bedGain) { bedGain = c.createGain(); bedGain.connect(master); }
    bedGain.gain.cancelScheduledValues(c.currentTime); bedGain.gain.setValueAtTime(ducked ? 0.02 : 0.07, c.currentTime);
    bedT = c.currentTime + 0.05;
    bedTimer = setInterval(() => {
      if (!ctx || ctx.state !== 'running') return;
      while (bedT < ctx.currentTime + 0.5) {
        const beat = 0.5, ch = BED[Math.floor(bedStep / 8) % BED.length], k = bedStep % 8;
        if (k === 0) ch.forEach(f => { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'sine'; o.frequency.value = f / 2; g.gain.setValueAtTime(0.0001, bedT); g.gain.exponentialRampToValueAtTime(0.32, bedT + 0.6); g.gain.exponentialRampToValueAtTime(0.0001, bedT + beat * 8); o.connect(g); g.connect(bedGain); o.start(bedT); o.stop(bedT + beat * 8 + 0.1); });
        if (k % 2 === 0) { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'triangle'; o.frequency.value = ch[[0, 2, 1, 3][(k / 2) % 4]] * 2; g.gain.setValueAtTime(0.0001, bedT); g.gain.exponentialRampToValueAtTime(0.25, bedT + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, bedT + 0.45); o.connect(g); g.connect(bedGain); o.start(bedT); o.stop(bedT + 0.5); }
        bedT += beat; bedStep++;
      }
    }, 120);
  }
  document.addEventListener('visibilitychange', () => { if (document.hidden) stopMusic(); else if (musicWanted && ctx && ctx.state === 'running') startMusic(); });
  const audioState = () => ctx ? ctx.state : 'none';

  // ---------- Confetti
  function confetti(n) {
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const colors = ['#5B5BF7', '#22B8CF', '#F2A30F', '#16A36A', '#E0464B', '#DB2777', '#FFD60A'];
    const box = document.createElement('div'); box.className = 'confetti'; document.body.appendChild(box);
    for (let i = 0; i < (n || 90); i++) {
      const s = document.createElement('i');
      s.style.left = Math.random() * 100 + 'vw'; s.style.background = colors[i % colors.length];
      s.style.animationDelay = (Math.random() * 0.6) + 's'; s.style.animationDuration = (1.6 + Math.random() * 1.4) + 's';
      s.style.transform = `rotate(${Math.random() * 360}deg)`; if (i % 3 === 0) s.style.borderRadius = '50%';
      box.appendChild(s);
    }
    setTimeout(() => box.remove(), 3600);
  }

  // ---------- Read aloud (Speech Synthesis), robust version
  const devCan = () => { try { return 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined'; } catch (e) { return false; } };
  // Cloud voice: real MP3 audio from the TechQuest site (/api/tts, Cloudflare Workers AI). Works on phones with no installed voices.
  const cloudBase = () => { try { if (window.__TQ_TTS_URL) return window.__TQ_TTS_URL; return /^https?:$/.test(location.protocol) ? location.origin + '/api/tts' : ''; } catch (e) { return ''; } };
  const cloudBad = {};
  const cloudOn = lang => !!cloudBase() && !cloudBad[lang] && navigator.onLine !== false && (function () { try { return localStorage.getItem('tq-voice-src') === 'cloud'; } catch (e) { return false; } })();
  // Pre-recorded narration clips (free): audio/vid/<lang>/<hash>.mp3, listed in audio/vid/<lang>.json
  const clipText = list => (Array.isArray(list) ? list.join(' ') : String(list || '')).replace(/\s+/g, ' ').trim();
  const clipHash = t => { const b = new TextEncoder().encode(t); let h = 0x811c9dc5; for (let i = 0; i < b.length; i++) { h ^= b[i]; h = Math.imul(h, 0x01000193) >>> 0; } return h.toString(16).padStart(8, '0'); };
  const clipSets = {}, clipLoading = {};
  function loadClips(lang) { if (clipSets[lang] || clipLoading[lang] || !/^https?:$/.test(location.protocol)) return; clipLoading[lang] = 1; fetch('audio/vid/' + lang + '.json').then(r => r.ok ? r.json() : []).then(a => { clipSets[lang] = new Set(a); }).catch(() => { clipLoading[lang] = 0; }); }
  const clipFor = (list, lang) => { const t = clipText(list); const h = t && clipSets[lang] && clipHash(t); return h && clipSets[lang].has(h) ? 'audio/vid/' + lang + '/' + h + '.mp3' : ''; };
  try { ['en', 'pt', 'es'].forEach(l => setTimeout(() => loadClips(l), 1500)); } catch (e) {}
  const canSpeak = () => devCan() || /^https?:$/.test(location.protocol);
  const LANGTAG = { en: 'en-US', pt: 'pt-BR', es: 'es-ES' };
  let voices = [];
  function loadVoices() { try { voices = speechSynthesis.getVoices() || []; } catch (e) { voices = []; } }
  if (devCan()) { loadVoices(); try { speechSynthesis.addEventListener ? speechSynthesis.addEventListener('voiceschanged', loadVoices) : (speechSynthesis.onvoiceschanged = loadVoices); } catch (e) {} }
  const norm = l => (l || '').replace('_', '-');
  // Best voices first. Phones ship many voices: some sound natural (Premium/Enhanced/Neural/Online), some are novelty or
  // old "Eloquence" voices that sound very robotic (Albert, Zarvox, Eddy, Grandpa…). Rank so the natural ones win.
  const ROBOT = /\b(albert|bad news|bahh|bells|boing|bubbles|cellos|good news|jester|organ|superstar|trinoids|whisper|wobble|zarvox|fred|junior|kathy|ralph|eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley|espeak|pico|mbrola)\b/i;
  const TOP = /\b(premium|neural|natural|online|enhanced|wavenet|studio|journey|siri)\b|\(enhanced\)|\(premium\)/i;
  const GOOD = /\b(ava|zoe|evan|nathan|joelle|noelle|samantha|allison|susan|tom|karen|daniel|serena|moira|tessa|fiona|aria|jenny|guy|libby|sonia|luciana|felipe|fernanda|francisca|antonio|thalita|monica|mónica|paulina|jorge|juan|marisol|diego|isabela|dalia|elvira|alvaro|google)\b/i;
  function voiceScore(v, lang) {
    const tag = LANGTAG[lang] || 'en-US'; const n = v.name || '';
    let s = (norm(v.lang) === tag ? 6 : 0) + (TOP.test(n) ? 8 : 0) + (GOOD.test(n) ? 4 : 0) + (v.localService ? 1 : 0) + (v.default ? 1 : 0);
    if (/\(premium\)/i.test(n)) s += 3; // Premium beats Enhanced on Apple devices
    if (ROBOT.test(n)) s -= 30;
    if (/compact/i.test(n)) s -= 2;
    return s;
  }
  function voiceList(lang) {
    if (!voices.length) loadVoices();
    const base = (lang || 'en').toLowerCase();
    const list = voices.filter(v => norm(v.lang).toLowerCase().startsWith(base)).sort((x, y) => voiceScore(y, lang) - voiceScore(x, lang));
    // a voice the learner picked in Settings goes first
    let pref = ''; try { pref = ((JSON.parse(localStorage.getItem('tq-voice') || '{}')) || {})[lang] || ''; } catch (e) {}
    if (pref) { const i = list.findIndex(v => v.name === pref); if (i > 0) list.unshift(list.splice(i, 1)[0]); }
    return list;
  }
  function setVoice(lang, name) { try { const o = JSON.parse(localStorage.getItem('tq-voice') || '{}') || {}; if (name) o[lang] = name; else delete o[lang]; localStorage.setItem('tq-voice', JSON.stringify(o)); } catch (e) {} }
  function voicesFor(lang) { return voiceList(lang).map(v => ({ name: v.name, local: !!v.localService, robot: ROBOT.test(v.name || ''), top: TOP.test(v.name || '') })); }
  function sayOnce(text, lang, name) { if (!devCan()) return false; stopSpeech(); const v = voices.find(x => x.name === name); try { const u = new SpeechSynthesisUtterance(text); u.lang = LANGTAG[lang] || 'en-US'; if (v) try { u.voice = v; } catch (e) {} u.rate = 1; u.pitch = 1; (window.__tqUtter = window.__tqUtter || []).push(u); keepAlive(true); u.onend = u.onerror = () => keepAlive(false); speechSynthesis.speak(u); return true; } catch (e) { return false; } }
  const pickVoice = lang => voiceList(lang)[0] || null;
  // iPhone/iPad only allow speech that starts inside a tap: speak one silent "space" on the first tap to switch speech on
  let primed = false;
  function primeSpeech() { if (primed) return; primeCloud(); if (!devCan()) return; primed = true; try { loadVoices(); const u = new SpeechSynthesisUtterance(' '); u.volume = 0; (window.__tqUtter = window.__tqUtter || []).push(u); speechSynthesis.speak(u); } catch (e) {} }
  function voiceInfo(lang) {
    const api = devCan(); if (api) loadVoices();
    const mine = api ? voiceList(lang) : [];
    let frame = false; try { frame = window.self !== window.top; } catch (e) { frame = true; }
    const ua = navigator.userAgent || '';
    return { api, total: voices.length, forLang: mine.length, local: mine.filter(v => v.localService).length, names: mine.slice(0, 4).map(v => v.name + (v.localService ? '' : ' ☁️')), frame, webview: /; wv\)|FBAN|FBAV|Instagram|Line\//.test(ua), ios: /iPhone|iPad|iPod/.test(ua) || (/Mac/.test(ua) && navigator.maxTouchPoints > 1), android: /Android/.test(ua), primed };
  }
  function htmlToText(html) {
    const d = document.createElement('div'); d.innerHTML = html;
    d.querySelectorAll('li').forEach(li => li.append('. '));
    d.querySelectorAll('td,th').forEach(c => c.append(', '));
    d.querySelectorAll('tr,p,h1,h2,h3,h4').forEach(c => c.append('. '));
    // a small title right before a block, and a line break, end a sentence (or the title runs into the next word)
    d.querySelectorAll('b,strong,.box-h').forEach(c => { const n = c.nextSibling; if (n && n.nodeType === 1 && /^(P|OL|UL|DIV)$/.test(n.tagName)) c.append('. '); });
    d.querySelectorAll('pre').forEach(c => { c.textContent = c.textContent.split('\n').map(x => x.trim()).filter(Boolean).join('. '); c.append('. '); });
    d.querySelectorAll('br').forEach(c => c.replaceWith('. ')); d.querySelectorAll('small').forEach(c => c.append('. '));
    return d.textContent.replace(/[\u{1F100}-\u{1F2FF}\u{1F300}-\u{1FAFF}\u{2300}-\u{23FF}\u{2600}-\u{27BF}\u{FE0F}\u{200D}]/gu, '').replace(/\s*→\s*/g, ', ').replace(/\s+/g, ' ').replace(/\s+([.,!?:])/g, '$1').replace(/([.,!?:])(\s*[.,]){1,}/g, '$1').replace(/^[.,\s]+/, '').trim();
  }
  // Split into sentences only at real sentence ends: punctuation followed by a space (or the end), not inside "192.168.1.25", "2.4 GHz",
  // "S.M.A.R.T." or "e.g. this", so nothing is dropped from the narration.
  function sentences(text) {
    const t = String(text || '').replace(/\s+/g, ' ').trim(); if (!t) return [];
    const raw = []; let start = 0, m; const re = /[.!?…]+["”)]?(?= |$)/g;
    while ((m = re.exec(t))) {
      const end = m.index + m[0].length, after = t.slice(end).trimStart();
      const last = (t.slice(start, m.index).match(/(\S+)$/) || ['', ''])[1] + m[0].replace(/["”)]+$/, '');
      if (after && (/^[\p{Ll}]/u.test(after) || /^(?:\p{L}\.){2,}$/u.test(last) || /^(?:e\.g|i\.e|etc|ex|p\. ?ej|vs|approx|aprox|nº|n\.º|Dr|Sr|Sra|Mr|Mrs|Ms)\.$/i.test(last))) continue;
      raw.push(t.slice(start, end).trim()); start = end;
    }
    if (start < t.length) raw.push(t.slice(start).trim());
    const parts = raw.filter(s => s.replace(/[^\p{L}\p{N}]/gu, '').length > 1);
    const out = [];
    parts.forEach(s => { while (s.length > 180) { let cut = s.lastIndexOf(', ', 180); if (cut < 60) cut = s.lastIndexOf(' ', 180); if (cut < 40) cut = 180; out.push(s.slice(0, cut + 1).trim()); s = s.slice(cut + 1).trim(); } if (s) out.push(s); });
    return out;
  }
  // iPhone/iPad: the Silent switch mutes web speech. Playing a (silent) media track while talking switches the page to
  // "media playback", like a video app, so the voice is heard even on Silent. Started inside the tap, stopped when speech ends.
  let keepEl = null;
  function keepAlive(on) {
    try {
      if (on) { if (navigator.audioSession) navigator.audioSession.type = 'playback'; if (!keepEl) { keepEl = new Audio(silentWav()); keepEl.loop = true; keepEl.setAttribute('playsinline', ''); keepEl.volume = 0.01; } const pr = keepEl.play(); if (pr && pr.catch) pr.catch(() => {}); }
      else if (keepEl && !keepEl.paused) keepEl.pause();
    } catch (e) {}
  }
  let session = 0;
  function stopSpeech() { session++; keepAlive(false); duck(false); try { if (cloudEl) { cloudEl.pause(); cloudEl.onended = cloudEl.onerror = cloudEl.ontimeupdate = null; } } catch (e) {} try { if (devCan() && (speechSynthesis.speaking || speechSynthesis.pending)) speechSynthesis.cancel(); } catch (e) {} }
  // Speak a list of sentences one by one. hooks: onsentence(i), onend(), onfail(reason)
  // If a voice doesn't start, try the next voice, then the device's default voice, before giving up.
  function devSpeakList(list, lang, hooks) {
    hooks = hooks || {};
    if (!devCan()) { hooks.onfail && hooks.onfail('unsupported'); return { stop() {} }; }
    let busy = false; try { busy = speechSynthesis.speaking || speechSynthesis.pending; } catch (e) {}
    stopSpeech(); const id = session; let i = 0, started = false, failed = false; const keep = (window.__tqUtter = []); keepAlive(true);
    const cands = voiceList(lang).slice(0, 2); const attempts = cands.length ? cands.concat([null]) : [null]; let ai = 0, tok = 0;
    const fail = why => { if (failed || started || id !== session) return; failed = true; duck(false); keepAlive(false); hooks.onfail && hooks.onfail(why); };
    const nextAttempt = why => {
      if (started || failed || id !== session) return;
      if (ai < attempts.length - 1) { ai++; tok++; try { speechSynthesis.cancel(); } catch (e) {} setTimeout(begin, 200); }
      else fail(why || (voices.length ? 'blocked' : 'novoices'));
    };
    const markStart = idx => { if (!started) { started = true; duck(true); } if (id === session && hooks.onsentence) hooks.onsentence(idx); };
    const next = () => {
      if (id !== session || failed) return;
      if (i >= list.length) { duck(false); keepAlive(false); hooks.onend && hooks.onend(); return; }
      let u; try { u = new SpeechSynthesisUtterance(list[i]); } catch (e) { fail('error'); return; }
      u.lang = LANGTAG[lang] || 'en-US'; const v = attempts[ai]; if (v) try { u.voice = v; } catch (e) {} u.rate = hooks.rate || 1; u.pitch = 1; u.volume = 1;
      const idx = i, my = tok; keep.push(u); // keep a reference: Chrome drops events of garbage-collected utterances
      u.onstart = () => { if (my === tok) markStart(idx); };
      u.onend = () => { if (id !== session || my !== tok) return; if (!started) markStart(idx); i++; setTimeout(next, 60); };
      u.onerror = e => { if (id !== session || my !== tok) return; const er = e && e.error; if (er === 'interrupted' || er === 'canceled') return; if (!started) { nextAttempt(er); return; } i++; setTimeout(next, 60); };
      try { if (speechSynthesis.paused) speechSynthesis.resume(); speechSynthesis.speak(u); } catch (e) { nextAttempt('error'); }
    };
    const begin = () => {
      if (id !== session || started || failed) return; const my = tok; i = 0; next();
      setTimeout(() => {
        if (id !== session || started || failed || my !== tok) return;
        let sp = false; try { sp = speechSynthesis.speaking && !speechSynthesis.pending; } catch (e) {}
        if (sp) { markStart(i); return; } // some phones speak without sending "start"
        nextAttempt();
      }, ai === 0 ? 3000 : 2200);
    };
    // Speak right away when idle (iPhone/iPad Safari only allows speech inside the tap itself);
    // after cancel() browsers need a short pause or they swallow the next sentence.
    if (busy) setTimeout(begin, 180); else begin();
    return { stop: () => { if (id === session) stopSpeech(); }, id };
  }

  // ---------- Cloud voice ----------
  // One audio element, "blessed" by the first tap (iPhone/iPad only let an element play sound after a tap).
  let cloudEl = null, cloudPrimed = false;
  function getCloudEl() { if (!cloudEl) { cloudEl = new Audio(); cloudEl.setAttribute('playsinline', ''); cloudEl.preload = 'auto'; } return cloudEl; }
  function primeCloud() { if (cloudPrimed || !cloudBase()) return; cloudPrimed = true; try { const el = getCloudEl(); if (el.src && !el.src.startsWith('data:')) return; /* already in use: real audio counts as unlocked */ el.src = silentWav(); el.volume = 1; const pr = el.play(); if (pr && pr.catch) pr.catch(e => { if (e && e.name === 'NotAllowedError') cloudPrimed = false; }); } catch (e) { cloudPrimed = false; } }
  ['pointerdown', 'touchend', 'click', 'keydown'].forEach(ev => window.addEventListener(ev, () => { if (!cloudPrimed) primeCloud(); }, { capture: true, passive: true }));
  const audioCache = new Map(); // url -> Promise<objectURL>
  function fetchAudio(url) {
    if (audioCache.has(url)) return audioCache.get(url);
    const pr = fetch(url).then(r => { if (!r.ok || !/audio/.test(r.headers.get('content-type') || '')) throw new Error('tts ' + r.status); return r.blob(); }).then(b => { if (b.size < 200) throw new Error('empty'); return URL.createObjectURL(b); });
    pr.catch(() => audioCache.delete(url)); audioCache.set(url, pr);
    if (audioCache.size > 60) { const k = audioCache.keys().next().value; audioCache.get(k).then(u => URL.revokeObjectURL(u)).catch(() => {}); audioCache.delete(k); }
    return pr;
  }
  // group sentences into chunks of about 280 characters: fewer requests, natural phrasing
  function chunk(list) {
    const out = []; let cur = null;
    list.forEach((s, i) => { if (cur && cur.text.length + s.length < 280) { cur.text += ' ' + s; cur.idx.push(i); cur.len.push(s.length); } else { cur = { text: s, idx: [i], len: [s.length] }; out.push(cur); } });
    return out;
  }
  const ttsUrl = (lang, text) => cloudBase() + '?l=' + encodeURIComponent(lang) + '&t=' + encodeURIComponent(text.slice(0, 1200));
  function cloudSpeakList(list, lang, hooks, clipUrl) {
    const id = ++session; const parts = clipUrl ? [{ text: clipText(list), idx: list.map((_, i) => i), len: list.map(x => x.length), url: clipUrl }] : chunk(list); let k = 0, started = false, failed = false;
    const el = getCloudEl(); el.playbackRate = Math.max(0.5, Math.min(2, hooks.rate || 1)); try { el.preservesPitch = true; } catch (e) {}
    const fallback = why => { if (failed || started || id !== session) return; failed = true; if (!clipUrl) cloudBad[lang] = true; session++; devSpeakList(list, lang, hooks); };
    const urlOf = p => p.url || ttsUrl(lang, p.text);
    const play = () => {
      if (id !== session) return;
      if (k >= parts.length) { duck(false); hooks.onend && hooks.onend(); return; }
      const part = parts[k]; if (parts[k + 1]) fetchAudio(urlOf(parts[k + 1])).catch(() => {});
      fetchAudio(urlOf(part)).then(src => {
        if (id !== session) return;
        el.onended = () => { if (id !== session) return; k++; play(); };
        el.onerror = () => { if (id !== session) return; if (!started) fallback('error'); else { k++; play(); } };
        let shown = 0; const total = part.len.reduce((a, b) => a + b, 0);
        el.ontimeupdate = () => { if (id !== session || !el.duration || !isFinite(el.duration)) return; const at = el.currentTime / el.duration * total; let acc = 0, j = 0; while (j < part.len.length - 1 && acc + part.len[j] <= at) { acc += part.len[j]; j++; } if (j > shown) { shown = j; hooks.onsentence && hooks.onsentence(part.idx[j]); } };
        el.src = src; const pr = el.play();
        const ok = () => { if (id !== session) return; if (!started) { started = true; duck(true); } hooks.onsentence && hooks.onsentence(part.idx[0]); };
        if (pr && pr.then) pr.then(ok, () => { if (!started) fallback('blocked'); else { k++; play(); } }); else ok();
      }, () => { if (id !== session) return; if (!started) fallback('network'); else { k++; play(); } });
    };
    play();
    return { stop: () => { if (id === session) stopSpeech(); }, id, cloud: true };
  }
  function speakList(list, lang, hooks) {
    hooks = hooks || {};
    loadClips(lang);
    const clip = list && list.length ? clipFor(list, lang) : '';
    if (clip) { stopSpeech(); return cloudSpeakList(list, lang, hooks, clip); }
    if (cloudOn(lang) && list && list.length) { stopSpeech(); return cloudSpeakList(list, lang, hooks); }
    return devSpeakList(list, lang, hooks);
  }
  const isSpeaking = () => { try { return (cloudEl && !cloudEl.paused && !cloudEl.ended) || speechSynthesis.speaking; } catch (e) { return false; } };
  // ---------- Save codes (no accounts: progress packed into a text code)
  function b64e(str) { return btoa(unescape(encodeURIComponent(str))); }
  function b64d(str) { return decodeURIComponent(escape(atob(str))); }
  function makeCode(S) {
    const data = { v: 1, n: S.name, d: S.done, a: S.acts, x: S.xp, f: S.final, s: S.streak, b: S.best };
    const body = b64e(JSON.stringify(data)); let sum = 0; for (const ch of body) sum = (sum * 31 + ch.charCodeAt(0)) % 9973;
    return 'TQ1-' + body + '-' + sum.toString(36).toUpperCase();
  }
  function readCode(code) {
    const m = /^TQ1-([A-Za-z0-9+/=]+)-([0-9A-Z]+)$/.exec(String(code).replace(/\s+/g, ''));
    if (!m) return null; let sum = 0; for (const ch of m[1]) sum = (sum * 31 + ch.charCodeAt(0)) % 9973;
    if (sum.toString(36).toUpperCase() !== m[2]) return null;
    try { const d = JSON.parse(b64d(m[1])); if (!d || d.v !== 1 || typeof d.d !== 'object' || d.d === null) return null; return window.TQ_SAFE ? TQ_SAFE.cleanCode(d) : null; } catch (e) { return null; }
  }

  // ---------- Accessibility: make clickable SVG/div targets keyboard-usable
  const CLICKABLE = '.tgt, .zone, .clue, .dev, .rbody, .pwrhit, .mapnode, .mlcard[data-i]';
  function a11yScan(root) { (root || document).querySelectorAll(CLICKABLE).forEach(e => { if (!e.hasAttribute('tabindex')) { e.setAttribute('tabindex', '0'); e.setAttribute('role', 'button'); } }); }
  document.addEventListener('keydown', e => {
    if ((e.key === 'Enter' || e.key === ' ') && e.target && e.target.matches && e.target.matches(CLICKABLE)) {
      e.preventDefault(); e.target.dispatchEvent(new MouseEvent('click', { bubbles: true }));
    }
  });
  try { new MutationObserver(() => a11yScan()).observe(document.documentElement, { childList: true, subtree: true }); } catch (e) {}

  window.FX = { cloudOn, clipText, clipHash, clipFor, loadClips, primeAudio: () => primeCloud(), audioEl: () => getCloudEl(), setVoiceSource: v => { try { localStorage.setItem('tq-voice-src', v); } catch (e) {} if (v !== 'device') for (const k in cloudBad) delete cloudBad[k]; }, voiceInfo, voicesFor, setVoice, sayOnce, primeSpeech, bed, play, confetti, setSound: v => { enabled = !!v; if (!enabled) bed(false); }, music, holdMusic, musicVol, audioState, unlock, setVibe: v => { vibeOn = !!v; }, isMusic: () => musicWanted, canSpeak, speakList, sentences, stopSpeech, isSpeaking, htmlToText, makeCode, readCode, a11yScan, pickVoice };
})();
