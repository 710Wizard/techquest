// Export every lesson-video narration line (per language) for pre-recorded audio.
// Run after `python3 build.py`:  NODE_PATH=/opt/npm-tools/node_modules node tools/tts/export_lines.js
// Writes tools/tts/lines.json = { en: { <hash>: text }, pt: {...}, es: {...} }.
// The hash must match FX.clipHash in src/features.js (FNV-1a 32-bit of the normalized text).
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.addInitScript(() => { window.__TQ_NOSPLASH = 1; });
  await p.goto('file://' + path.resolve(__dirname, '../../dist/index.html')); await p.waitForTimeout(800);
  const out = await p.evaluate(() => {
    const res = { en: {}, pt: {}, es: {} }; const L = ['en', 'pt', 'es'];
    for (const id in window.VIDEOS) for (const s of window.VIDEOS[id]) {
      if (!s.cap) continue; const arr = Array.isArray(s.cap) ? s.cap : TQ_L(s.cap);
      arr.forEach((txt, i) => { const t = FX.clipText(FX.sentences(txt)); if (t) res[L[i]][FX.clipHash(t)] = t; });
    }
    return res;
  });
  // keep what is already there: the lesson cards' text (export_lessons.js) is in the same file
  const old = JSON.parse(fs.readFileSync(path.resolve(__dirname, 'lines.json'), 'utf8')); for (const l in out) out[l] = Object.assign(old[l] || {}, out[l]);
  fs.writeFileSync(path.resolve(__dirname, 'lines.json'), JSON.stringify(out, null, 0));
  console.log(Object.entries(out).map(([l, o]) => l + ': ' + Object.keys(o).length).join(', '));
  await b.close();
})();
