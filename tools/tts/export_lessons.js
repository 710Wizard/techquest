// Add the "Read aloud" text of lesson cards to tools/tts/lines.json, so it is recorded once with the free voice (Kokoro) like the video lines.
// The app needs no change: FX.speakList already plays audio/vid/<lang>/<hash>.mp3 when a recording of exactly that text exists.
// Run after `python3 build.py`, with tests/serve.py running:
//   NODE_PATH=/opt/npm-tools/node_modules node tools/tts/export_lessons.js pt <module id> [more ids]     (or "all" for every lesson)
// It presses the real button on every card, in both lesson modes (the full mode also reads the extra text), so the recording always matches.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const [lang, ...ids] = process.argv.slice(2); const F = path.resolve(__dirname, 'lines.json');
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); await p.addInitScript(() => { window.__TQ_NOSPLASH = 1; });
  await p.goto(process.env.TQ_URL || 'http://localhost:8080'); await p.waitForFunction(() => window.__TQ && window.FX);
  const out = await p.evaluate(async ({ lang, ids }) => {
    const A = window.__TQ, wait = ms => new Promise(r => setTimeout(r, ms)), res = {}, info = {}; let got = null;
    FX.speakList = l => { got = l; return { stop() {} }; };
    A.api.setLang(lang); const mods = ids[0] === 'all' ? A.MODS.map(x => x.m.id) : ids;
    for (const id of mods) for (const mode of ['explorer', 'pro']) {
      A.S.mode = mode; location.hash = ''; await wait(30); location.hash = '#m-' + id; await wait(120);
      const lb = document.querySelector('[data-step="learn"]'); if (!lb) { info[id] = 'no learn step'; continue; } lb.click(); await wait(60);
      for (let g = 0; g < 40; g++) {
        const s = document.querySelector('.spk'); got = null; if (s) s.click();
        if (got) { const t = FX.clipText(got), h = FX.clipHash(t); res[h] = t; (info[id] = info[id] || []).push(mode + ' ' + h + ' ' + t.length); FX.stopSpeech(); }
        const nx = document.querySelector('.nx'); if (!nx) break; nx.click(); await wait(40);
      }
    }
    return { res, info };
  }, { lang, ids });
  await b.close(); const L = JSON.parse(fs.readFileSync(F, 'utf8')); const n0 = Object.keys(L[lang]).length; Object.assign(L[lang], out.res);
  fs.writeFileSync(F, JSON.stringify(L)); console.log(JSON.stringify(out.info, null, 1)); console.log(`${lang}: ${Object.keys(L[lang]).length - n0} new lines, ${Object.values(out.res).join('').length} characters`);
})().catch(e => { console.error(e); process.exit(1); });
