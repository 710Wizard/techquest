/* v17 Audiobook background music: an optional, quiet instrumental loop under the narration (original, made on the device,
   no files, works offline). It plays through its own <audio> tag, not Web Audio, so it continues with the screen off.
   BOOKMUSIC.narrating(true|false) follows the narration; the on/off choice is remembered on this device. */
(function () {
  const TL = window.TQ_L; const KEY = 'tq-book-music';
  const L = { name: TL('Background music|Música de fundo|Música de fondo'), short: TL('Music|Música|Música'), on: TL('Background music on|Música de fundo ligada|Música de fondo activada'), off: TL('Background music off|Música de fundo desligada|Música de fondo desactivada') };
  let on = false; try { on = localStorage.getItem(KEY) === '1'; } catch (e) {}
  let el = null, active = false, hooked = false;

  // ---- the music: 64 seconds of slow chords and a few soft notes; it fades to silence at both ends, so the loop has no click
  function wav() {
    const SR = 16000, BAR = 8, N = SR * BAR * 8, mix = new Float32Array(N);
    const note = (f, at, dur, vol, attack) => {
      const a = Math.floor(at * SR), n = Math.min(Math.floor(dur * SR), N - a), w = 2 * Math.PI * f / SR, k = 2 * Math.cos(w); let y1 = -Math.sin(w), y2 = -Math.sin(2 * w);
      const at0 = attack * SR; for (let i = 0; i < n; i++) { const y = k * y1 - y2; y2 = y1; y1 = y; const x = i / n; mix[a + i] += y * vol * Math.min(1, i / at0) * (1 - x) * (1 - x); }
    };
    const CH = [[262, 330, 392, 494], [220, 262, 330, 392], [175, 262, 330, 440], [196, 294, 392, 440]]; // Cmaj7 Am7 Fmaj7 Gsus
    const MEL = [[784, 659], [523, 659], [880, 784], [587, 0], [659, 784], [784, 523], [698, 659], [587, 523]];
    for (let b = 0; b < 8; b++) {
      CH[b % 4].forEach((f, i) => { note(f, b * BAR + i * 0.12, BAR - 0.5, 0.3, 1.6); note(f * 1.003, b * BAR + i * 0.12, BAR - 0.5, 0.18, 2.2); });
      MEL[b].forEach((f, i) => { if (f) { note(f, b * BAR + 1.5 + i * 3, 3.2, 0.26, 0.03); note(f * 2, b * BAR + 1.5 + i * 3, 1.4, 0.05, 0.02); } });
    }
    let sum = 0; for (let i = 0; i < N; i++) sum += mix[i] * mix[i];
    const g = 0.0112 / Math.sqrt(sum / N) * 32767; // about 15 dB under the narrator (iPhones ignore the volume setting, so the level is baked in)
    const buf = new ArrayBuffer(44 + N * 2), v = new DataView(buf), s = (o, t) => [...t].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
    s(0, 'RIFF'); v.setUint32(4, 36 + N * 2, true); s(8, 'WAVE'); s(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, SR, true); v.setUint32(28, SR * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); s(36, 'data'); v.setUint32(40, N * 2, true);
    for (let i = 0; i < N; i++) v.setInt16(44 + i * 2, Math.max(-32767, Math.min(32767, Math.round(mix[i] * g))), true);
    return URL.createObjectURL(new Blob([buf], { type: 'audio/wav' }));
  }
  function tag() { if (!el) { el = new Audio(); el.loop = true; el.setAttribute('playsinline', ''); el.src = wav(); } return el; }
  // phones only let a sound start later if its <audio> tag was first played inside a tap
  let primed = false;
  function prime() { if (primed || !on || active) return; primed = true; try { const a = tag(); a.muted = true; const p = a.play(); const end = () => { if (!active) a.pause(); a.muted = false; }; if (p && p.then) p.then(end, () => { a.muted = false; primed = false; }); else end(); } catch (e) { primed = false; } }
  ['touchend', 'click', 'keydown'].forEach(ev => window.addEventListener(ev, prime, { capture: true, passive: true }));

  function sync(want) {
    if (want && on) { try { const a = tag(); a.muted = false; const p = a.play(); primed = true; if (p && p.catch) p.catch(() => { primed = false; }); } catch (e) {} }
    else if (el) el.pause();
  }
  // follow the narration itself, so pausing from the lock screen or headphones pauses the music too
  function hook() {
    if (hooked || !FX.audioEl) return; hooked = true; const n = FX.audioEl();
    n.addEventListener('pause', () => { if (active && !n.ended) sync(false); });
    n.addEventListener('playing', () => { if (active) sync(true); });
  }
  function narrating(v) { active = !!v; if (active) hook(); FX.holdMusic(active); sync(active); }
  function set(v) { on = !!v; try { localStorage.setItem(KEY, on ? '1' : '0'); } catch (e) {} paint(); sync(active); }

  // ---- the switch, used by both players and the book cover
  const paintOne = b => { b.classList.toggle('on', on); b.setAttribute('aria-checked', on); };
  function paint() { document.querySelectorAll('.bgm').forEach(paintOne); }
  const button = (A, cls, long) => `<button type="button" class="bgm ${cls}${on ? ' on' : ''}" role="switch" aria-checked="${on}" aria-label="${A.esc(A.t(L.name))}" title="${A.esc(A.t(L.name))}">${window.UIC('music', 16)} <span>${A.esc(A.t(long ? L.name : L.short))}</span><i class="bgm-sw" aria-hidden="true"></i></button>`;
  function bind(root, A) { root.querySelectorAll('.bgm').forEach(b => b.onclick = e => { e.stopPropagation(); set(!on); A.toast && A.toast(A.t(on ? L.on : L.off)); }); }
  window.BOOKMUSIC = { narrating, set, button, bind, isOn: () => on, isPlaying: () => !!el && !el.paused && !el.muted, _wav: wav };
})();
