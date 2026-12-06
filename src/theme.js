/* v9.4 Modern theme helpers: theme default (set by build.py) and a gentle 3D tilt on cards (mouse only, off with reduced motion). */
(function () {
  if (!window.TQ_THEME || window.TQ_THEME.indexOf('__') === 0) window.TQ_THEME = 'classic';
  const SEL = '.scard,.arc,.pw-card,.weak-i,.job';
  const still = () => window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let cur = null;
  document.addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse' || !document.body.classList.contains('modern') || still() || document.body.classList.contains('calm')) return;
    const el = e.target.closest && e.target.closest(SEL);
    if (cur && cur !== el) { cur.style.removeProperty('--rx'); cur.style.removeProperty('--ry'); }
    cur = el; if (!el) return;
    const r = el.getBoundingClientRect(); const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
    el.style.setProperty('--ry', (x * 6).toFixed(2) + 'deg'); el.style.setProperty('--rx', (-y * 6).toFixed(2) + 'deg');
  }, { passive: true });
})();
