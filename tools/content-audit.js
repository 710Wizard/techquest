/* Content audit: which exam topics (tools/exam-terms.js) the lessons actually mention, and how much material there is.
   Usage: python3 build.py && node tools/content-audit.js */
const { chromium } = require('playwright'); const T = require('./exam-terms.js');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage(); await p.addInitScript(() => { window.__TQ_NOSPLASH = 1; });
  await p.goto('file://' + __dirname + '/../dist/index.html'); await p.waitForTimeout(800);
  const C = await p.evaluate(() => {
    const strip = h => String(h || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
    const en = (o, acc) => { if (o == null) return acc; if (Array.isArray(o)) { if (o.length === 3 && o.every(x => typeof x === 'string')) { acc.push(strip(o[0])); return acc; } o.forEach(x => en(x, acc)); return acc; } if (typeof o === 'object') Object.values(o).forEach(x => en(x, acc)); return acc; };
    const mm = COURSE.sections.flatMap(s => s.modules); const teach = mm.flatMap(m => en(m.lesson, []).concat(en(TQ_DEEP[m.id], [])));
    return { lessons: mm.map(m => en([m.lesson, TQ_DEEP[m.id], m.quiz, m.act, VIDEOS[m.id]], []).join(' ')).join('\n'), words: teach.join(' ').split(/\s+/).length, min: mm.reduce((n, m) => n + (m.min || 0), 0), mods: mm.length };
  });
  await b.close();
  console.log(`${C.mods} modules · ${(C.min / 60).toFixed(1)} h listed · ${C.words} teaching words (~${(C.words / 150 / 60).toFixed(1)} h of reading)`);
  for (const ex in T) { const E = T[ex]; let tot = 0, hit = 0; console.log(`\n${E.name} (${E.code})`);
    for (const [d, w, items] of E.domains) { const miss = items.filter(([, re]) => !re.test(C.lessons)); tot += items.length; hit += items.length - miss.length; console.log(`  ${d} (${w}%): ${items.length - miss.length}/${items.length}${miss.length ? '\n    missing: ' + miss.map(x => x[0]).join('; ') : ''}`); }
    console.log(`  TOTAL ${hit}/${tot} = ${Math.round(hit / tot * 100)}%`); }
})();
