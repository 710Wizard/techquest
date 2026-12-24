/* v21 Pictures on the Learn cards: labeled figures from the books, equipment drawings from the gallery, or a scene from the
   lesson's own video, in the person's language. Figures are read from the saved books, so they work offline too.
   Tap a picture to see it large. The choice for each card is in src/v21-art-map.js. Preview switch: "art". */
(function () {
  const TL = window.TQ_L, UIC = window.UIC;
  const T = { zoom: TL('Tap to enlarge|Toque para ampliar|Toca para ampliar'), close: TL('Close|Fechar|Cerrar'), bigger: TL('Zoom in|Ampliar|Ampliar'), fit: TL('Fit to screen|Ajustar à tela|Ajustar a la pantalla') };
  const spec = (x, i) => { const m = (window.TQ_ART || {})[x.m.id]; const r = m && m[i]; if (!r) return null; const [id, wh] = r.split('@'); return { id, wh: wh || '640/360' }; };
  function html(x, i) {
    if (!TQX.on('art')) return ''; const s = spec(x, i); if (!s) return ''; if (s.id[0] !== 's' && location.protocol === 'file:') return ''; // the single offline file has no books beside it
    return `<figure class="lart ${s.id[0] === 's' ? 'lart-s' : 'lart-f'}" data-art="${s.id}"><button type="button" class="lart-b" style="aspect-ratio:${s.wh}"></button><figcaption></figcaption></figure>`;
  }
  const parse = h => new DOMParser().parseFromString(h, 'text/html');
  async function load(A, x, id) { // -> { svg, cap }
    const t = A.t, lang = A.S.lang || 'en';
    if (id[0] === 's') { const v = window.VIDEOS[x.m.id], sc = (v.scenes || v)[+id.slice(1)]; return { svg: window.TQTV.still(sc, t), cap: t(sc.cap).replace(/<[^>]*>/g, ''), scene: true }; }
    if (id[0] === 'g') { const d = await V18.chapter(`book/gallery/${lang}.json`); const it = d.items.find(z => z.id === id.slice(2)); return { svg: it.svg, cap: it.title }; }
    const [v, c, n] = id.slice(1).split('-'); const d = await V18.chapter(`book/vol${v}/${lang}/ch${c.padStart(2, '0')}.json`);
    const f = parse(d.html).querySelectorAll('.svgfig')[+n]; const cap = f.parentElement.querySelector('figcaption'); if (cap) { const no = cap.querySelector('.fig-no'); if (no) no.remove(); }
    return { svg: f.innerHTML, cap: cap ? cap.textContent.trim() : '' };
  }
  function show(st, A, x) {
    const f = st.querySelector('.lart'); if (!f) return; const b = f.querySelector('.lart-b');
    load(A, x, f.dataset.art).then(p => {
      if (!f.isConnected) return; b.innerHTML = (p.scene ? `<span class="tv started">${p.svg}</span>` : p.svg) + `<span class="lart-z" aria-hidden="true">${UIC('search', 16)}</span>`;
      b.setAttribute('aria-label', p.cap + '. ' + A.t(T.zoom)); const s = b.querySelector('svg'); if (s) { s.setAttribute('aria-hidden', 'true'); s.removeAttribute('role'); s.removeAttribute('width'); s.removeAttribute('height'); }
      f.querySelector('figcaption').textContent = p.cap; f.classList.add('in'); b.onclick = () => large(A, p, b);
    }).catch(() => f.remove());
  }
  function large(A, p, from) {
    const d = document.createElement('div'); d.className = 'lart-big'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', p.cap);
    d.innerHTML = `<div class="lart-top"><button type="button" class="btn small ghost lart-in" aria-pressed="false">${A.t(T.bigger)}</button><button type="button" class="btn small lart-x">${A.t(T.close)}</button></div><div class="lart-v ${p.scene ? 'tv' : ''}" tabindex="0">${p.svg}</div><p></p>`; d.querySelector('p').textContent = p.cap;
    const svg = d.querySelector('svg'); svg.removeAttribute('width'); svg.removeAttribute('height'); const v = d.querySelector('.lart-v'), z = d.querySelector('.lart-in');
    const close = () => { d.remove(); document.removeEventListener('keydown', key, true); from && from.focus({ preventScroll: true }); };
    const key = e => { if (e.key === 'Escape') { e.preventDefault(); close(); } else if (e.key === 'Tab') { const k = [z, d.querySelector('.lart-x'), v], a = k.indexOf(document.activeElement); e.preventDefault(); k[(a + (e.shiftKey ? 2 : 1)) % 3].focus(); } };
    const zoom = () => { const on = v.classList.toggle('z'); z.textContent = A.t(on ? T.fit : T.bigger); z.setAttribute('aria-pressed', on); if (on) v.scrollLeft = (v.scrollWidth - v.clientWidth) / 2; };
    z.onclick = zoom; v.onclick = zoom; d.querySelector('.lart-x').onclick = close; d.onclick = e => { if (e.target === d) close(); }; document.addEventListener('keydown', key, true); document.body.appendChild(d); d.querySelector('.lart-x').focus();
  }
  window.V21 = { html, show, load };
})();
