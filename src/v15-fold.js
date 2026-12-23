/* Fold long pages: turn each top-level .panel with a heading into a section that opens and closes.
   Each section remembers how the learner left it (S.hs, like the home sections). Usage:
   TQ_FOLD(root, A, 'exams', (panel, i) => openByDefault) after the page's HTML is set. */
(function () {
  function fold(root, A, key, def) {
    const S = A.S; S.hs = S.hs || {};
    const panels = [...root.querySelectorAll(':scope .wrap > .panel, :scope > .wrap > .panel')].filter((p, i, a) => a.indexOf(p) === i && p.querySelector(':scope > h3'));
    panels.forEach((p, i) => {
      const h = p.querySelector(':scope > h3'); const id = key + ':' + (p.dataset.fold || i);
      const open = id in S.hs ? !!S.hs[id] : !!(def && def(p, i));
      const d = document.createElement('details'); d.className = p.className + ' fold'; d.dataset.hs = id; if (open) d.open = true;
      const sm = document.createElement('summary'); sm.className = 'fold-h'; h.parentNode.removeChild(h); sm.appendChild(h);
      const ch = document.createElement('span'); ch.className = 'hs-chev'; ch.setAttribute('aria-hidden', 'true'); sm.appendChild(ch);
      const body = document.createElement('div'); body.className = 'fold-b'; while (p.firstChild) body.appendChild(p.firstChild);
      d.appendChild(sm); d.appendChild(body); p.replaceWith(d);
      d.addEventListener('toggle', () => { S.hs[id] = d.open ? 1 : 0; A.save && A.save(); });
    });
  }
  window.TQ_FOLD = fold;
})();
