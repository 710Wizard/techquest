/* v12 gallery (Dec 22, 2026): "What does it look like?" Labeled illustrations of real equipment (PC parts, routers,
   modems, cables, punch-down blocks, racks, tools), loaded from book/gallery/<lang>.json, which book/tools/app_gallery.py
   writes from the same drawings used in the books. Trilingual: "EN|PT|ES". */
(function () {
  const TL = window.TQ_L;
  const T = {
    title: TL(`What does it look like?|Como é isso?|¿Cómo es?`),
    intro: TL(`Labeled illustrations of the equipment you will meet: the inside of a computer, routers, fiber and cable modems, patch cables, 66 and 110 blocks, racks and tools. Tap a picture to see it full size.|Ilustrações com legendas dos equipamentos que você vai encontrar: o interior de um computador, roteadores, modems de fibra e a cabo, patch cords, blocos 66 e 110, racks e ferramentas. Toque numa imagem para vê-la em tamanho grande.|Ilustraciones con etiquetas de los equipos que encontrará: el interior de un ordenador, routers, módems de fibra y de cable, latiguillos, bloques 66 y 110, racks y herramientas. Toque una imagen para verla en grande.`),
    all: TL(`All|Todos|Todos`), back: TL(`Back to the gallery|Voltar à galeria|Volver a la galería`), home: TL(`Home|Início|Inicio`),
    inBook: TL(`In the books|Nos livros|En los libros`), vol: TL(`Volume|Volume|Volumen`), ch: TL(`chapter|capítulo|capítulo`),
    load: TL(`Loading…|Carregando…|Cargando…`), fail: TL(`The gallery needs an internet connection the first time.|A galeria precisa de internet na primeira vez.|La galería necesita conexión a internet la primera vez.`),
    zoom: TL(`Pinch or use the browser zoom to see details.|Use o gesto de pinça ou o zoom do navegador para ver os detalhes.|Use el gesto de pellizco o el zoom del navegador para ver los detalles.`),
    zin: TL(`Zoom in|Ampliar|Ampliar`), zout: TL(`Fit to screen|Ajustar à tela|Ajustar a la pantalla`),
  };
  const PFX = { vol1: 'ch-', vol2: 'v2ch-', vol3: 'v3ch-', vol4: 'v4ch-', vol5: 'v5ch-', vol6: 'v6ch-', vol7: 'v7ch-' };
  const cache = {};
  function data(lang) {
    if (!cache[lang]) {
      cache[lang] = fetch(`book/gallery/${lang}.json`, { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
      cache[lang].catch(() => delete cache[lang]);
    }
    return cache[lang];
  }
  const css = `<style>.gl-chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 16px}.gl-chips button{border:1px solid rgba(148,163,184,.5);background:transparent;color:inherit;border-radius:999px;padding:6px 14px;font:inherit;cursor:pointer}.gl-chips button.on{background:#2563EB;border-color:#2563EB;color:#fff}
.gl-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px}.gl-card{display:block;width:100%;text-align:left;border:1px solid rgba(148,163,184,.4);border-radius:14px;background:#fff;color:#0f172a;padding:10px;cursor:pointer;font:inherit}
.gl-big svg{width:100%;height:auto;display:block}.gl-card .gl-th svg{width:100%;height:100%;display:block}.gl-card .gl-th{height:170px;overflow:hidden;border-radius:8px;background:#fff}.gl-card b{display:block;margin-top:8px}.gl-big{background:#fff;border-radius:14px;padding:8px;overflow:auto;-webkit-overflow-scrolling:touch}
.gl-big.z svg{width:1100px;max-width:none}.gl-zoom{margin:8px 0}.gl-where a{display:inline-block;margin:4px 8px 4px 0}</style>`;
  function view($app, A, id) {
    const lang = A.S.lang || 'en';
    $app.innerHTML = `<div class="wrap"><p class="muted">${A.t(T.load)}</p></div>`;
    data(lang).catch(() => data('en')).then(d => {
      const crumb = `<div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.t(T.home)}</button>${id ? ` <button data-go="gallery">${A.t(T.title)}</button>` : ''}</div>`;
      const it = id && d.items.find(x => x.id === id);
      if (it) {
        const where = (it.where || []).map(([v, n]) => `<a href="#${PFX[v]}${n}">${A.t(T.vol)} ${v.slice(3)}, ${A.t(T.ch)} ${n}</a>`).join('');
        $app.innerHTML = `${css}<div class="wrap">${crumb}<h1>${A.esc(it.title)}</h1><button class="btn ghost gl-zoom">${A.t(T.zin)}</button><div class="gl-big">${it.svg}</div>
          <p class="muted">${A.t(T.zoom)}</p>${where ? `<div class="gl-where"><h3>${A.t(T.inBook)}</h3>${where}</div>` : ''}
          <p><button class="btn ghost" data-go="gallery">${A.t(T.back)}</button></p></div>`;
        const zb = $app.querySelector('.gl-zoom'), big = $app.querySelector('.gl-big');
        zb.addEventListener('click', () => { const z = big.classList.toggle('z'); zb.textContent = A.t(z ? T.zout : T.zin); });
        return;
      }
      let cat = 'all';
      const draw = () => {
        const list = d.items.filter(x => cat === 'all' || x.cat === cat);
        $app.querySelector('.gl-grid').innerHTML = list.map(x => `<button class="gl-card" data-gl="${x.id}"><div class="gl-th">${x.svg}</div><b>${A.esc(x.title)}</b></button>`).join('');
        $app.querySelectorAll('.gl-chips button').forEach(b => b.classList.toggle('on', b.dataset.cat === cat));
      };
      $app.innerHTML = `${css}<div class="wrap">${crumb}<h1>${UIC('devices', 28)} ${A.t(T.title)}</h1><p class="lead">${A.t(T.intro)}</p>
        <div class="gl-chips"><button data-cat="all">${A.t(T.all)}</button>${Object.entries(d.cats).map(([k, v]) => `<button data-cat="${k}">${A.esc(v)}</button>`).join('')}</div>
        <div class="gl-grid"></div></div>`;
      $app.querySelector('.gl-chips').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { cat = b.dataset.cat; draw(); } });
      $app.querySelector('.gl-grid').addEventListener('click', e => { const b = e.target.closest('[data-gl]'); if (b) location.hash = 'gl-' + b.dataset.gl; });
      draw();
    }).catch(() => { $app.innerHTML = `<div class="wrap"><p>${A.t(T.fail)}</p><p><button class="btn" data-go="home">${A.t(T.home)}</button></p></div>`; });
  }
  window.V12G = { T, view };
})();
