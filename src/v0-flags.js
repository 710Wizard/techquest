/* Preview switches: each redesign piece can be turned on or off to compare it with the current site.
   The switches (and the Preview button) only show in test builds (window.TQ_PREVIEW); everywhere else every piece is on. */
(function () {
  const KEY = 'tq-x'; let off = {}; try { if (window.TQ_PREVIEW) off = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) {}
  const IDS = ['home', 'start', 'look', 'motion', 'alive', 'art'];
  const X = window.TQX = { on: k => !off[k], IDS, set: (k, v) => { if (v) delete off[k]; else off[k] = 1; try { localStorage.setItem(KEY, JSON.stringify(off)); } catch (e) {} } };
  const paint = () => IDS.forEach(k => document.documentElement.classList.toggle('x-' + k, X.on(k))); X.paint = paint; paint();
})();
