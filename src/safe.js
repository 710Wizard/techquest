/* TechQuest data safety: every saved, restored or imported progress record passes through TQ_SAFE.clean().
   It removes markup characters from all text, drops dangerous keys, and forces known fields to the right type,
   so a forged save code or backup file can neither run code nor break the app. */
(function () {
  const BAD_KEYS = new Set(['__proto__', 'prototype', 'constructor']);
  const MAX_DEPTH = 8;
  function scrub(v, depth) {
    if (depth > MAX_DEPTH) return undefined;
    if (typeof v === 'string') return v.replace(/[<>"`]/g, '').slice(0, 2000);
    if (typeof v === 'number') return Number.isFinite(v) ? v : 0;
    if (typeof v === 'boolean' || v === null) return v;
    if (Array.isArray(v)) return v.slice(0, 500).map(x => scrub(x, depth + 1)).filter(x => x !== undefined);
    if (typeof v === 'object') {
      const o = {};
      Object.keys(v).slice(0, 5000).forEach(k => { if (BAD_KEYS.has(k)) return; const x = scrub(v[k], depth + 1); if (x !== undefined) o[String(k).replace(/[<>]/g, '')] = x; });
      return o;
    }
    return undefined;
  }
  const isObj = v => v && typeof v === 'object' && !Array.isArray(v);
  const num = (v, d) => (typeof v === 'number' && Number.isFinite(v) && v >= 0 ? v : d);
  const OBJ_KEYS = ['done', 'acts', 'best', 'fb', 'watched', 'badges', 'arcade', 'langs', 'rev', 'course', 'confused', 'certV1'];
  function clean(input) {
    if (!isObj(input)) return null;
    const s = scrub(input, 0);
    OBJ_KEYS.forEach(k => { if (k in s && !isObj(s[k])) s[k] = {}; });
    if ('done' in s) Object.keys(s.done).forEach(id => { if (!isObj(s.done[id])) delete s.done[id]; });
    s.xp = Math.min(num(s.xp, 0), 10000000);
    if ('name' in s) s.name = typeof s.name === 'string' ? s.name.slice(0, 30) : '';
    if ('lang' in s && !['en', 'pt', 'es'].includes(s.lang)) delete s.lang;
    if ('streak' in s && !(isObj(s.streak))) s.streak = { n: 0, last: '' };
    if (isObj(s.streak)) { s.streak.n = num(s.streak.n, 0); if (typeof s.streak.last !== 'string') s.streak.last = ''; }
    if ('final' in s && !isObj(s.final)) s.final = { best: 0, passed: false };
    if (isObj(s.final)) { s.final.best = Math.min(num(s.final.best, 0), 100); s.final.passed = s.final.passed === true; }
    if ('exams' in s && !Array.isArray(s.exams)) s.exams = [];
    if ('examBest' in s && !isObj(s.examBest)) s.examBest = {};
    ['sound', 'music', 'dark', 'big', 'hc', 'lite', 'vibe'].forEach(k => { if (k in s && typeof s[k] !== 'boolean') delete s[k]; });
    return s;
  }
  // A save code holds a short record: { v, n, d, a, x, f, s, b }
  function cleanCode(d) {
    if (!isObj(d) || d.v !== 1) return null;
    const c = clean({ name: d.n, done: isObj(d.d) ? d.d : {}, acts: isObj(d.a) ? d.a : {}, xp: d.x, final: d.f, streak: d.s, best: isObj(d.b) ? d.b : {} });
    return c ? { v: 1, n: c.name || '', d: c.done, a: c.acts, x: c.xp, f: c.final || { best: 0, passed: false }, s: c.streak || { n: 0, last: '' }, b: c.best } : null;
  }
  window.TQ_SAFE = { clean, cleanCode, scrub };
})();
