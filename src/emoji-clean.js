/* Beta 1.2: professional look. Older lessons, widgets and screens were written with emoji. This pass keeps the words and
   drops the emoji everywhere the app renders text; ticks and arrows become plain symbols (✓ ✗ → ★), and a cell that held
   only a picture (a scene item, a card face) gets a matching line icon instead of an empty box.
   Covers text nodes, SVG <text>, and the title / aria-label / placeholder / alt attributes, including anything added later.
   Inputs, textareas, contenteditable areas and .keep-emo are never touched (people's own words stay theirs). */
(function () {
  const EMO = /\p{Emoji_Presentation}|\p{Extended_Pictographic}️|\p{Regional_Indicator}|[#*0-9]️?⃣|[\u{1F3FB}-\u{1F3FF}]/u;
  const ANY = new RegExp(EMO.source, 'u');
  const SEG = typeof Intl !== 'undefined' && Intl.Segmenter ? new Intl.Segmenter(undefined, { granularity: 'grapheme' }) : null;
  const gs = s => SEG ? Array.from(SEG.segment(s), g => g.segment) : Array.from(s);
  const SWAP = { '✅': '✓', '✔️': '✓', '☑️': '✓', '❌': '✗', '❎': '✗', '✖️': '✗', '➡️': '→', '⬅️': '←', '⬆️': '↑', '⬇️': '↓', '↔️': '↔', '⭐': '★', '🌟': '★', '➕': '+', '➖': '−', '✳️': '*', '©️': '©', '®️': '®', '™️': '™' };
  const word = /[\p{L}\p{N}]/u;
  function clean(s) {
    if (!s || !ANY.test(s)) return s;
    let out = gs(s).map(g => {
      if (!ANY.test(g)) return g;
      const k = g.match(/^([#*0-9])️?⃣$/); if (k) return k[1];
      const sw = SWAP[g] ?? SWAP[g.replace(/️/g, '')] ?? SWAP[g + '️']; return sw !== undefined ? sw : '';
    }).join('');
    out = out.replace(/[  ]{2,}/g, ' ').replace(/ ([!?.,;:])(?=\s|$)/g, '$1').replace(/\(\s*\)/g, '');
    if (!/^\s/.test(s)) out = out.replace(/^\s+/, ''); if (!/\s$/.test(s)) out = out.replace(/\s+$/, '');
    return out;
  }
  const only = s => ANY.test(s) && !word.test(clean(s).replace(/[✓✗→←↑↓↔★+−*]/g, ''));
  const SKIP = 'input,textarea,[contenteditable],[contenteditable] *,.keep-emo,script,style';
  const isSvg = n => n && n.namespaceURI === 'http://www.w3.org/2000/svg';
  function fixText(n) {
    const v = n.nodeValue; if (!v || !ANY.test(v)) return;
    const p = n.parentElement; if (!p || p.closest(SKIP)) return;
    if (isSvg(p)) {
      const t = p.closest('text');
      if (t && only(t.textContent) && window.TVICON) { // a picture drawn as SVG text: swap in the matching drawn icon
        const fs = parseFloat(t.getAttribute('font-size')) || parseFloat(getComputedStyle(t).fontSize) || 20;
        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        const x = parseFloat(t.getAttribute('x')) || 0, y = parseFloat(t.getAttribute('y')) || 0;
        const base = (t.getAttribute('dominant-baseline') || '').includes('central') || (t.getAttribute('dominant-baseline') || '').includes('middle') ? 0 : fs * .35;
        g.setAttribute('transform', `translate(${x} ${y - base})${t.getAttribute('transform') ? ' ' + t.getAttribute('transform') : ''}`);
        g.innerHTML = gs(t.textContent.trim()).filter(x => ANY.test(x)).slice(0, 1).map(x => window.TVICON(x, fs * .8) || '').join('');
        t.replaceWith(g); return;
      }
      n.nodeValue = clean(v); return;
    }
    if (only(v) && window.TVSVG) { // emoji-only cell: keep a visual, as a line icon
      const px = Math.min(64, Math.max(14, (parseFloat(getComputedStyle(p).fontSize) || 16) * 1.1));
      const span = document.createElement('span'); span.className = 'emi-w'; span.setAttribute('aria-hidden', 'true');
      span.innerHTML = gs(v).filter(x => ANY.test(x)).map(x => window.TVSVG(x, px) || '').join('');
      const lead = /^\s/.test(v) ? ' ' : '', tail = /\s$/.test(v) ? ' ' : '';
      if (lead) p.insertBefore(document.createTextNode(lead), n); p.insertBefore(span, n); if (tail) p.insertBefore(document.createTextNode(tail), n); n.remove(); return;
    }
    n.nodeValue = clean(v);
  }
  const ATTR = ['title', 'aria-label', 'placeholder', 'alt'];
  function fixAttrs(el) { if (!el.getAttribute || el.matches && el.matches('.keep-emo')) return; for (const a of ATTR) { const v = el.getAttribute(a); if (v && ANY.test(v)) { const c = clean(v); if (c !== v) el.setAttribute(a, c); } } }
  function scan(root) {
    if (!root) return;
    if (root.nodeType === 3) return fixText(root);
    if (root.nodeType !== 1) return;
    fixAttrs(root);
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT); const texts = [];
    let n; while ((n = w.nextNode())) { if (n.nodeType === 3) { if (ANY.test(n.nodeValue)) texts.push(n); } else fixAttrs(n); }
    texts.forEach(fixText);
  }
  let busy = false;
  const mo = new MutationObserver(ms => {
    if (busy) return; busy = true;
    try { for (const m of ms) { if (m.type === 'childList') m.addedNodes.forEach(scan); else if (m.type === 'characterData') fixText(m.target); else if (m.type === 'attributes') fixAttrs(m.target); } }
    finally { busy = false; }
  });
  function start() { scan(document.body); mo.observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTR }); }
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
  window.TQ_CLEAN = clean; window.TQ_CLEAN.only = only;
})();
