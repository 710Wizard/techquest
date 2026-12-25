/* v14 Book reader: read each TechQuest volume (or the Complete Edition) like a real book, from the cover to the last page,
   with page turns or scrolling, a table of contents, bookmarks, reading settings and the audiobook (recorded MP3 with
   highlighting, or the device voice when a chapter has no recording yet). Route: #read-vol1 … #read-vol7, #read-all,
   optional chapter: #read-vol7-12. Trilingual ("EN|PT|ES"). */
(function () {
  const TL = window.TQ_L; const UIC = window.UIC || (() => '');
  const VOLS = ['vol1', 'vol2', 'vol3', 'vol4', 'vol5', 'vol6', 'vol7'];
  const PFX = { vol1: 'ch-', vol2: 'v2ch-', vol3: 'v3ch-', vol4: 'v4ch-', vol5: 'v5ch-', vol6: 'v6ch-', vol7: 'v7ch-' };
  const COL = { vol1: '#15803D', vol2: '#1D4ED8', vol3: '#BE123C', vol4: '#0E7490', vol5: '#7C3AED', vol6: '#B45309', vol7: '#0F766E', all: '#1E3A8A' };
  const T = {
    lib: TL('Library|Biblioteca|Biblioteca'), contents: TL('Contents|Sumário|Índice'), marks: TL('Bookmarks|Marcadores|Marcadores'),
    settings: TL('Reading settings|Configurações de leitura|Ajustes de lectura'), listen: TL('Listen|Ouvir|Escuchar'), pause: TL('Pause|Pausar|Pausa'),
    start: TL('Start reading|Começar a ler|Empezar a leer'), cont: TL('Continue reading|Continuar lendo|Seguir leyendo'), audiobook: TL('Listen to the audiobook|Ouvir o audiolivro|Escuchar el audiolibro'),
    apps: TL('Appendices|Apêndices|Apéndices'), chapter: TL('Chapter|Capítulo|Capítulo'), appendix: TL('Appendix|Apêndice|Apéndice'), page: TL('Page|Página|Página'), of: TL('of|de|de'), book: TL('of the book|do livro|del libro'),
    min: TL('min|min|min'), loading: TL('Loading…|Carregando…|Cargando…'), offline: TL('This chapter could not be loaded. Check your connection and try again.|Não foi possível carregar este capítulo. Verifique a conexão e tente de novo.|No se pudo cargar este capítulo. Revisa la conexión y vuelve a intentarlo.'),
    retry: TL('Try again|Tentar de novo|Reintentar'), size: TL('Text size|Tamanho do texto|Tamaño del texto'), theme: TL('Page color|Cor da página|Color de la página'),
    paper: TL('Paper|Papel|Papel'), sepia: TL('Sepia|Sépia|Sepia'), night: TL('Night|Noite|Noche'), font: TL('Font|Fonte|Fuente'), serif: TL('Book|Livro|Libro'), sans: TL('Clean|Simples|Sencilla'),
    spacing: TL('Line spacing|Espaçamento|Interlineado'), mode: TL('Layout|Layout|Diseño'), pages: TL('Pages|Páginas|Páginas'), scroll: TL('Scroll|Rolagem|Desplazamiento'),
    addMark: TL('Add a bookmark here|Marcar esta página|Marcar esta página'), marked: TL('Bookmark added|Marcador adicionado|Marcador añadido'), noMarks: TL('No bookmarks yet. Tap the bookmark button to save a page.|Nenhum marcador ainda. Toque no botão de marcador para salvar uma página.|Aún no hay marcadores. Toca el botón de marcador para guardar una página.'),
    del: TL('Remove|Remover|Quitar'), close: TL('Close|Fechar|Cerrar'), speed: TL('Speed|Velocidade|Velocidad'), sleep: TL('Sleep timer|Timer para dormir|Temporizador'), sleepOff: TL('Off|Desligado|Apagado'),
    endCh: TL('End of chapter|Fim do capítulo|Fin del capítulo'), voiceNote: TL('This chapter has no recording yet, so your device voice reads it.|Este capítulo ainda não tem gravação, então a voz do seu aparelho lê o texto.|Este capítulo aún no tiene grabación, así que lo lee la voz de tu dispositivo.'),
    noVoice: TL("Sound isn't available on this device. Check the volume and the silent switch.|O som não está disponível neste aparelho. Confira o volume e o modo silencioso.|El sonido no está disponible en este dispositivo. Revisa el volumen y el modo silencio."),
    howH: TL('How to use this book|Como usar este livro|Cómo usar este libro'),
    how: TL('Each chapter starts with what you will learn and a real story set in a Brazilian city, then explains the ideas with figures. Look for the boxes: Oops (real mistakes), Exam tip, From the field and Try it. Each chapter ends with a summary, key terms, 30 review questions with answers, hands-on labs and practice scenarios. Turn pages by tapping the sides of the page, swiping or using the arrow keys.|Cada capítulo começa com o que você vai aprender e uma história real numa cidade brasileira, e depois explica as ideias com figuras. Procure os quadros: Ops (erros reais), Dica de prova, Da prática e Experimente. Cada capítulo termina com um resumo, termos-chave, 30 questões de revisão com respostas, laboratórios práticos e cenários de prática. Vire as páginas tocando nas laterais da página, deslizando o dedo ou usando as setas do teclado.|Cada capítulo empieza con lo que vas a aprender y una historia real en una ciudad brasileña, y después explica las ideas con figuras. Busca los recuadros: Ups (errores reales), Consejo para el examen, Desde el terreno y Pruébalo. Cada capítulo termina con un resumen, términos clave, 30 preguntas de repaso con respuestas, laboratorios prácticos y escenarios de práctica. Pasa las páginas tocando los lados de la página, deslizando el dedo o con las flechas del teclado.'),
    audioH: TL('The audiobook|O audiolivro|El audiolibro'),
    audio: TL('Every chapter can be read aloud. Tap Listen: the narration starts on the page you are reading, highlights each paragraph and turns the pages for you, then continues with the next chapter. It keeps playing with the screen off. Turn background music on or off in the player, and use the sleep timer to stop at the end of a chapter.|Todo capítulo pode ser lido em voz alta. Toque em Ouvir: a narração começa na página que você está lendo, destaca cada parágrafo, vira as páginas para você e continua no capítulo seguinte. Continua tocando com a tela desligada. Ligue ou desligue a música de fundo no player e use o timer para parar no fim de um capítulo.|Cada capítulo se puede escuchar. Toca Escuchar: la narración empieza en la página que estás leyendo, resalta cada párrafo, pasa las páginas por ti y continúa con el capítulo siguiente. Sigue sonando con la pantalla apagada. Activa o desactiva la música de fondo en el reproductor y usa el temporizador para parar al final de un capítulo.'),
    endH: TL('The end|Fim|Fin'), endP: TL('You have reached the end of this book. Well done!|Você chegou ao fim deste livro. Parabéns!|Has llegado al final de este libro. ¡Enhorabuena!'),
    nextVol: TL('Next volume|Próximo volume|Siguiente volumen'), practice: TL('Practice this volume|Praticar este volume|Practicar este volumen'), again: TL('Back to the cover|Voltar à capa|Volver a la portada'),
    all: TL('Complete Edition|Edição Completa|Edición Completa'), allSub: TL('All seven volumes of the TechQuest Library in one book: from your first help desk ticket to architecture and project leadership.|Os sete volumes da Biblioteca TechQuest num só livro: do primeiro chamado de suporte até arquitetura e liderança de projetos.|Los siete volúmenes de la Biblioteca TechQuest en un solo libro: del primer ticket de soporte a la arquitectura y el liderazgo de proyectos.'),
    series: TL('TechQuest Library|Biblioteca TechQuest|Biblioteca TechQuest'), volume: TL('Volume|Volume|Volumen'),
    allLegal: TL('© 2026 TechQuest. All rights reserved. Product and exam names are trademarks of their owners. This book is independent, is not endorsed by them and does not reproduce their publications: all explanations are original. Exam details were checked in December 2026; always confirm the current objectives with the exam provider.|© 2026 TechQuest. Todos os direitos reservados. Os nomes de produtos e de provas são marcas de seus donos. Este livro é independente, não é endossado por eles e não reproduz suas publicações: todas as explicações são originais. Os detalhes das provas foram conferidos em dezembro de 2026; confirme sempre os objetivos atuais com o fornecedor da prova.|© 2026 TechQuest. Todos los derechos reservados. Los nombres de productos y exámenes son marcas de sus dueños. Este libro es independiente, no está avalado por ellos y no reproduce sus publicaciones: todas las explicaciones son originales. Los detalles de los exámenes se revisaron en diciembre de 2026; confirma siempre los objetivos actuales con el proveedor del examen.'),
    chapters: TL('chapters|capítulos|capítulos'), hours: TL('hours of reading|horas de leitura|horas de lectura'),
    find: TL('Search|Buscar|Buscar'), findPh: TL('Search the book…|Buscar no livro…|Buscar en el libro…'), thisBook: TL('This book|Este livro|Este libro'), all7: TL('All 7 books|Os 7 livros|Los 7 libros'),
    searching: TL('Searching|Buscando|Buscando'), noHits: TL('Nothing found. Try a shorter word.|Nada encontrado. Tente uma palavra mais curta.|No se encontró nada. Prueba una palabra más corta.'), hits: TL('results|resultados|resultados'),
    notes: TL('Highlights|Destaques|Destacados'), note: TL('Note|Nota|Nota'), saveNote: TL('Save note|Salvar nota|Guardar nota'), notePh: TL('Write your note…|Escreva sua nota…|Escribe tu nota…'),
    noNotes: TL('Select text in a chapter to highlight it in a color or add a note. Your highlights and notes stay on this device and in your backups.|Selecione um trecho de um capítulo para destacá-lo com uma cor ou adicionar uma nota. Seus destaques e notas ficam neste aparelho e nos seus backups.|Selecciona un texto de un capítulo para destacarlo con un color o añadir una nota. Tus destacados y notas se quedan en este dispositivo y en tus copias de seguridad.'),
    hlColor: TL('Highlight color|Cor do destaque|Color del destacado'),
    qmH: TL('Check yourself|Teste você mesmo|Ponte a prueba'), qmP: TL('Answer this chapter\'s questions now, while it is fresh. You come back to this page afterwards.|Responda às questões deste capítulo agora, enquanto está fresco. Depois você volta para esta página.|Responde las preguntas de este capítulo ahora, mientras está fresco. Después vuelves a esta página.'),
    qmRev: TL('Review questions|Questões de revisão|Preguntas de repaso'), qmQuiz: TL('Quiz me on this chapter|Quiz deste capítulo|Quiz de este capítulo'), back: TL('Back to the book|Voltar ao livro|Volver al libro'),
    prev: TL('Previous page|Página anterior|Página anterior'), next: TL('Next page|Próxima página|Página siguiente'),
  };
  const lsGet = (k, d) => { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } };
  const lsSet = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  const cache = {};
  const getJSON = p => { if (cache[p]) return cache[p]; const pr = V18.chapter(p); pr.catch(() => delete cache[p]); return (cache[p] = pr); };
  const fmt = x => { x = Math.max(0, Math.floor(x || 0)); const h = Math.floor(x / 3600), m = Math.floor(x % 3600 / 60), s = x % 60; return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(s).padStart(2, '0'); };

  let R = null; // the open reader

  function reader($app, A, arg) {
    if (R) R.destroy();
    const m = String(arg || 'vol1').match(/^(vol[1-7]|all)(?:-(\d+))?$/) || [0, 'vol1'];
    const book = m[1], jump = m[2] ? +m[2] : 0; const lang = A.S.lang || 'en'; const t = A.t, esc = A.esc;
    const vols = book === 'all' ? VOLS : [book];
    $app.innerHTML = `<div class="rd" style="--rdc:${COL[book]}"><div class="rd-load"><span class="sk-t">${t(T.loading)}</span><div class="sk" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div></div></div>`;
    const root = $app.querySelector('.rd'); document.documentElement.classList.add('rd-open');
    const IX = {};
    Promise.all(vols.map(v => getJSON(`book/${v}/${lang}/index.json`).catch(() => getJSON(`book/${v}/en/index.json`)).then(j => { IX[v] = j; }).catch(() => {}))).then(() => {
      if (!root.isConnected) return;
      if (!vols.some(v => IX[v])) { root.innerHTML = `<div class="rd-load"><p>${t(T.offline)}</p><button class="btn" data-go="library">${t(T.lib)}</button></div>`; A.bindGo(root); return; }
      build(root, A, book, vols, IX, lang, jump);
    });
  }

  function build(root, A, book, vols, IX, lang, jump) {
    const t = A.t, esc = A.esc;
    // ---- the spine: every "section" of the book in reading order
    const spine = [{ k: 'cover' }, { k: 'front' }, { k: 'toc' }];
    vols.forEach(v => { if (!IX[v]) return; if (book === 'all') spine.push({ k: 'vol', v }); IX[v].chapters.forEach(c => spine.push({ k: 'ch', v, n: c.n, c })); (IX[v].apps || []).forEach(c => spine.push({ k: 'ch', v, n: c.n, c, app: c.n })); });
    spine.push({ k: 'end' });
    const W = s => s.k === 'ch' ? Math.max(300, s.c.words || 3000) : 300; const TOT = spine.reduce((a, s) => a + W(s), 0);
    const key = `tq-rd-${book}-${lang}`; const pos = lsGet(key, { i: 0, f: 0, bm: [] }); pos.bm = pos.bm || [];
    const P = Object.assign({ fs: 100, th: document.body.classList.contains('dark') ? 'night' : 'paper', ff: 'serif', lh: 1.6, mode: 'page', rate: 1 }, lsGet('tq-rd-prefs', {}));
    const savePrefs = () => lsSet('tq-rd-prefs', P);
    const label = book === 'all' ? t(T.all) : (IX[book].volume || t(T.volume) + ' ' + book.slice(3)) + ' · ' + IX[book].title;
    root.dataset.th = P.th; root.dataset.ff = P.ff;
    root.innerHTML = `
      <header class="rd-top"><button class="rd-ib rd-back" aria-label="${esc(t(T.lib))}">←</button><div class="rd-tt"><b>${esc(label)}</b><small class="rd-where"></small></div>
        <button class="rd-ib rd-listen" aria-label="${esc(t(T.listen))}" aria-pressed="false">${UIC('headset', 20)}</button>
        <button class="rd-ib rd-mark" aria-label="${esc(t(T.addMark))}">${UIC('tag', 20)}</button>
        <button class="rd-ib rd-tocb" aria-label="${esc(t(T.contents))}">${UIC('menu', 20)}</button>
        <button class="rd-ib rd-setb" aria-label="${esc(t(T.settings))}">Aa</button></header>
      <div class="rd-view" tabindex="0"><div class="rd-flow bk-read" lang="${lang}"></div></div>
      <div class="rd-player" hidden><button class="rd-ib rd-pp" aria-label="${esc(t(T.pause))}">❚❚</button><button class="rd-ib rd-b15" aria-label="−15 s">↺15</button>
        <input type="range" class="rd-seek" min="0" max="1" value="0" step="1" aria-label="${esc(t(TL('Position|Posição|Posición')))}"><span class="rd-time">0:00</span>
        <button class="rd-ib rd-f15" aria-label="+15 s">15↻</button><button class="rd-ib rd-rate" aria-label="${esc(t(T.speed))}">${P.rate}×</button>${BOOKMUSIC.button(A, 'rd-ib rd-bgm')}<button class="rd-ib rd-sleep" aria-label="${esc(t(T.sleep))}">☾</button><button class="rd-ib rd-px" aria-label="${esc(t(T.close))}">✕</button></div>
      <footer class="rd-foot"><button class="rd-ib rd-prev" aria-label="${esc(t(T.prev))}">‹</button><div class="rd-prog"><input type="range" class="rd-slide" min="0" max="1000" value="0" aria-label="%"><small class="rd-pg"></small></div><button class="rd-ib rd-next" aria-label="${esc(t(T.next))}">›</button></footer>
      <div class="rd-sheet" hidden></div>`;
    const $ = s => root.querySelector(s);
    const view = $('.rd-view'), flow = $('.rd-flow');
    let cur = -1, page = 0, pages = 1, stride = 1, blocks = [], audio = null, sleepAt = 0, sleepEnd = false, sleepK = 0, busy = false;

    // ---- section HTML
    const cover = () => {
      const ix = book === 'all' ? null : IX[book]; const nCh = spine.filter(s => s.k === 'ch' && !s.app).length; const mins = spine.reduce((a, s) => a + (s.k === 'ch' ? s.c.min || 0 : 0), 0);
      const resume = pos.i > 2 && spine[pos.i];
      return `<div class="rd-cover"><div class="rd-cv"><div class="rd-cvlogo">${UIC.logo ? UIC.logo(54) : ''}</div><p class="rd-cvser">${esc(book === 'all' ? t(T.series) : ix.series || t(T.series))}</p>
        <p class="rd-cvvol">${esc(book === 'all' ? t(T.all) : ix.volume || t(T.volume) + ' ' + book.slice(3))}</p><h1 class="rd-cvh">${esc(book === 'all' ? t(T.series) : ix.title)}</h1>
        <p class="rd-cvsub">${esc(book === 'all' ? t(T.allSub) : ix.sub)}</p><p class="rd-cvmeta">${nCh} ${t(T.chapters)} · ${Math.round(mins / 60)} ${t(T.hours)}</p>${book !== 'all' && ix.edition ? `<p class="rd-cvmeta rd-cved">${esc(ix.edition)}</p>` : ''}</div>
        <div class="rd-cvbtn"><button class="btn rd-go" data-i="${resume ? pos.i : 3}">${resume ? t(T.cont) + ': ' + esc(secTitle(spine[pos.i])) : t(T.start)} →</button><button class="btn ghost rd-go rd-golisten" data-i="${resume ? pos.i : 3}">${UIC('headset', 16)} ${t(T.audiobook)}</button>${BOOKMUSIC.button(A, 'rd-bgmc', true)}</div></div>`;
    };
    const lab = s => `${t(s.app ? T.appendix : T.chapter)} ${s.n}`;
    const secTitle = s => s.k === 'ch' ? `${lab(s)}: ${s.c.title}` : s.k === 'vol' ? `${IX[s.v].volume || t(T.volume)} · ${IX[s.v].title}` : s.k === 'toc' ? t(T.contents) : s.k === 'end' ? t(T.endH) : s.k === 'front' ? t(T.howH) : label;
    const front = () => {
      const ix = book === 'all' ? null : IX[book];
      return `<div class="rd-front"><p class="rd-tpser">${esc(book === 'all' ? t(T.series) : ix.series || t(T.series))}</p><h1 class="rd-tph">${esc(book === 'all' ? t(T.all) : ix.title)}</h1><p class="rd-tpsub">${esc(book === 'all' ? t(T.allSub) : ix.sub)}</p>
        <p class="rd-tped">${esc(book === 'all' ? '' : ix.edition || '')}</p><p class="rd-legal">${esc(book === 'all' ? t(T.allLegal) : ix.legal || t(T.allLegal))}</p>
        <h2>${t(T.howH)}</h2><p>${t(T.how)}</p><h2>${t(T.audioH)}</h2><p>${t(T.audio)}</p></div>`;
    };
    const tocHtml = (inSheet) => {
      let h = ''; let lastV = null;
      spine.forEach((s, i) => {
        if (s.k !== 'ch' && s.k !== 'vol') return;
        if (s.k === 'vol') { h += `<li class="rd-tocv"><button class="rd-tl" data-i="${i}"><b>${esc(IX[s.v].volume || t(T.volume))}</b> · ${esc(IX[s.v].title)}</button></li>`; return; }
        if (s.app === 'A') h += `<li class="rd-tocv rd-tocapp"><b>${t(T.apps)}</b></li>`;
        h += `<li class="${i === cur ? 'on' : ''}"><button class="rd-tl" data-i="${i}"><span class="rd-tn">${s.n}</span><span class="rd-tx">${esc(s.c.title)}<small>${s.c.min || ''} ${t(T.min)}</small></span></button>${inSheet && i === cur && s.c.sec ? `<ul class="rd-secs">${s.c.sec.map(x => `<li><button class="rd-tl" data-i="${i}" data-sec="${esc(x.id)}">${esc(x.t)}</button></li>`).join('')}</ul>` : ''}</li>`;
      });
      return `<ol class="rd-toc">${h}</ol>`;
    };
    const volPage = s => `<div class="rd-volpg"><p class="rd-cvvol">${esc(IX[s.v].volume || t(T.volume))}</p><h1 class="rd-cvh">${esc(IX[s.v].title)}</h1><p class="rd-cvsub">${esc(IX[s.v].sub)}</p><p class="rd-cvmeta">${IX[s.v].chapters.length} ${t(T.chapters)}</p></div>`;
    const endPage = () => {
      const nv = book !== 'all' && VOLS[VOLS.indexOf(book) + 1];
      return `<div class="rd-endpg"><h1 class="rd-cvh">${t(T.endH)}</h1><p>${t(T.endP)}</p><div class="rd-cvbtn">${nv ? `<button class="btn rd-nv" data-v="${nv}">${t(T.nextVol)} →</button>` : ''}${book !== 'all' ? `<button class="btn ghost" data-go="${book === 'vol1' ? 'course' : book}">${t(T.practice)}</button>` : ''}<button class="btn ghost rd-go" data-i="0">${t(T.again)}</button><button class="btn ghost" data-go="library">${t(T.lib)}</button></div></div>`;
    };

    // ---- layout and pagination
    function applyStyle() {
      root.dataset.th = P.th; root.dataset.ff = P.ff; root.dataset.mode = P.mode;
      flow.style.fontSize = P.fs + '%'; flow.style.lineHeight = P.lh;
    }
    function layout(keepFrac) {
      const f = keepFrac === undefined ? frac() : keepFrac;
      applyStyle();
      if (P.mode === 'page') {
        const vw = view.clientWidth, vh = view.clientHeight; const n = vw >= 1100 && vh >= 560 && spine[cur] && spine[cur].k === 'ch' ? 2 : 1; // two facing pages on wide screens
        const colW = n === 2 ? Math.min(580, Math.floor((vw - 140) / 2)) : Math.min(vw - (vw < 600 ? 40 : 80), 700); const g = (vw - n * colW) / n; stride = vw;
        flow.style.width = (n * colW + (n - 1) * g) + 'px'; flow.style.height = (vh - 44) + 'px'; flow.style.columnWidth = colW + 'px'; flow.style.columnGap = g + 'px'; flow.style.marginLeft = (g / 2) + 'px';
        // tables with four or more columns: size columns by their text, unless that makes the table wider than the page
        const wideT = [...flow.querySelectorAll('.bk-read table')].filter(t => t.rows[0] && t.rows[0].cells.length > 3);
        wideT.forEach(t => t.classList.add('tw')); wideT.filter(t => t.rows[0].getBoundingClientRect().width > colW + 1).forEach(t => t.classList.remove('tw'));
        root.classList.toggle('rd-spread', n === 2);
        root.style.setProperty('--rdh', (vh - 44) + 'px');
        const end = flow.querySelector('.rd-endmark'); pages = end ? Math.max(1, Math.floor((end.offsetLeft + 1) / stride) + 1) : 1;
        goPage(Math.round(f * (pages - 1)), true);
      } else {
        flow.style.width = flow.style.height = flow.style.columnWidth = flow.style.columnGap = flow.style.marginLeft = ''; flow.style.transform = '';
        pages = 1; view.scrollTop = f * Math.max(0, view.scrollHeight - view.clientHeight); status();
      }
    }
    const frac = () => P.mode === 'page' ? (pages > 1 ? page / (pages - 1) : 0) : (view.scrollHeight > view.clientHeight ? view.scrollTop / (view.scrollHeight - view.clientHeight) : 0);
    function goPage(p, quiet) { page = Math.max(0, Math.min(pages - 1, p)); flow.style.transform = `translateX(${-page * stride}px)`; if (!quiet) save(); status(); }
    function pageOf(el) { return P.mode === 'page' ? Math.max(0, Math.min(pages - 1, Math.floor((el.offsetLeft + 2) / stride))) : 0; }
    function status() {
      const s = spine[cur]; if (!s) return;
      const before = spine.slice(0, cur).reduce((a, x) => a + W(x), 0); const pct = Math.min(100, Math.round((before + frac() * W(s)) / TOT * 100));
      $('.rd-where').textContent = s.k === 'ch' ? `${lab(s)}${book === 'all' ? ' · ' + (IX[s.v].volume || '') : ''}` : secTitle(s);
      $('.rd-pg').textContent = (P.mode === 'page' ? `${t(T.page)} ${page + 1} ${t(T.of)} ${pages} · ` : '') + `${pct}% ${t(T.book)}`;
      if (!sliding) $('.rd-slide').value = Math.round((before + frac() * W(s)) / TOT * 1000);
      $('.rd-prev').disabled = cur === 0 && page === 0; $('.rd-next').disabled = cur === spine.length - 1 && page >= pages - 1;
      if (s.k === 'ch' && !s.app) courseRead(s);
    }
    function courseRead(s) { // reading in the book also counts in the volume's course progress
      try { const S = A.S; S.course = S.course || {}; const c = S.course[s.v] = S.course[s.v] || {}; const u = c[s.n] = c[s.n] || { read: 0, rv: {}, q: 0 }; const p = Math.round(frac() * 100); if (p > u.read) { u.read = p; clearTimeout(courseRead.t); courseRead.t = setTimeout(() => A.save(), 1500); } } catch (e) {}
    }
    let saveT = 0; function save() { pos.i = cur; pos.f = frac(); pos.at = Date.now(); pos.label = spine[cur] ? secTitle(spine[cur]) : ''; clearTimeout(saveT); saveT = setTimeout(() => lsSet(key, pos), 300); }

    // ---- open a section
    function open(i, at, then) {
      i = Math.max(0, Math.min(spine.length - 1, i)); const s = spine[i]; busy = true;
      const render = html => {
        if (!root.isConnected) return;
        cur = i; flow.innerHTML = html + '<span class="rd-endmark"></span>'; root.classList.toggle('rd-iscover', s.k === 'cover');
        flow.querySelectorAll('a[href^="http"]').forEach(a => { a.target = '_blank'; a.rel = 'noopener noreferrer'; });
        const tagged = flow.querySelectorAll('[data-a]'); blocks = [...tagged];
        blocks.forEach((el, bi) => { el.dataset.bi = bi; });
        bind(); A.bindGo(flow); paintHL();
        const fin = () => { layout(at === 'end' ? 1 : typeof at === 'number' ? at : 0); if (typeof at === 'string' && at !== 'end') { const el = flow.querySelector('#' + CSS.escape(at)); if (el) { if (P.mode === 'page') goPage(pageOf(el)); else el.scrollIntoView({ block: 'start' }); } } busy = false; save(); then && then(); prefetch(i + 1); };
        // wait for fonts and layout before measuring pages
        requestAnimationFrame(() => requestAnimationFrame(fin));
      };
      if (s.k === 'cover') render(cover()); else if (s.k === 'front') render(front()); else if (s.k === 'toc') render(`<div class="rd-tocpg"><h1 class="rd-cvh">${t(T.contents)}</h1>${tocHtml(false)}</div>`);
      else if (s.k === 'vol') render(volPage(s)); else if (s.k === 'end') render(endPage());
      else { flow.innerHTML = `<div class="rd-load"><span class="sk-t">${t(T.loading)}</span><div class="sk" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div></div>`; chJSON(s).then(d => render(`<div class="rd-chhead"><span class="rd-chno">${lab(s)}</span></div>` + d.html + (s.app ? '' : quizMe(s)))).catch(() => { busy = false; flow.innerHTML = `<div class="rd-load"><p>${t(T.offline)}</p><button class="btn rd-retry">${t(T.retry)}</button></div>`; flow.querySelector('.rd-retry').onclick = () => open(i, at, then); }); }
    }
    const fid = s => s.app ? 'app' + s.app : 'ch' + String(s.n).padStart(2, '0');
    const chJSON = s => getJSON(`book/${s.v}/${lang}/${fid(s)}.json`).catch(() => getJSON(`book/${s.v}/en/${fid(s)}.json`));
    const quizMe = s => `<aside class="rd-quizme"><h2>${t(T.qmH)}</h2><p>${t(T.qmP)}</p><div class="rd-cvbtn"><button class="btn rd-qm" data-r="${PFX[s.v]}${s.n}-quiz">${UIC('quiz', 16)} ${t(T.qmQuiz)}</button><button class="btn ghost rd-qm" data-r="${PFX[s.v]}${s.n}-rev">${t(T.qmRev)}</button></div></aside>`;
    const prefetch = i => { const s = spine[i]; if (s && s.k === 'ch') chJSON(s).catch(() => {}); };
    function bind() {
      BOOKMUSIC.bind(flow, A);
      flow.querySelectorAll('.rd-go').forEach(b => b.onclick = e => { e.stopPropagation(); const lis = b.classList.contains('rd-golisten'); open(+b.dataset.i, b.dataset.i == pos.i && pos.i > 2 ? pos.f : 0, lis ? () => startListen() : null); });
      flow.querySelectorAll('.rd-tl').forEach(b => b.onclick = e => { e.stopPropagation(); open(+b.dataset.i, b.dataset.sec || 0); });
      flow.querySelectorAll('.rd-qm').forEach(b => b.onclick = e => { e.stopPropagation(); stopListen(); pos.i = cur; pos.f = frac(); pos.at = Date.now(); lsSet(key, pos); try { sessionStorage.setItem('tq-rd-ret', JSON.stringify({ book, base: b.dataset.r.replace(/-(quiz|rev)$/, '') })); } catch (e2) {} A.go(b.dataset.r); });
      flow.querySelectorAll('.rd-nv').forEach(b => b.onclick = e => { e.stopPropagation(); A.go('read-' + b.dataset.v); });
      blocks.forEach((el, bi) => el.addEventListener('click', ev => { if (!audio || ev.target.closest('a,button')) return; ev.stopPropagation(); audio.jump(bi); }));
    }

    // ---- turning pages
    function next() { if (busy) return; if (P.mode === 'page' && page < pages - 1) goPage(page + 1); else if (cur < spine.length - 1) { stopIfLeaving(); open(cur + 1, 0); } }
    function prev() { if (busy) return; if (P.mode === 'page' && page > 0) goPage(page - 1); else if (cur > 0) { stopIfLeaving(); open(cur - 1, 'end'); } }
    function stopIfLeaving() { if (audio && !audio.auto) stopListen(); }
    $('.rd-next').onclick = next; $('.rd-prev').onclick = prev;
    view.addEventListener('click', e => { if (P.mode !== 'page' || e.target.closest('a,button,input,select,summary,details,pre,table,.rd-cover,mark,.rd-hlbar') || hasSel()) return; const x = e.clientX / view.clientWidth; if (x > 0.66) next(); else if (x < 0.34) prev(); });
    let tx = 0, ty = 0; view.addEventListener('touchstart', e => { tx = e.touches[0].clientX; ty = e.touches[0].clientY; }, { passive: true });
    view.addEventListener('touchend', e => { if (P.mode !== 'page') return; const dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty; if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.3) { if (dx < 0) next(); else prev(); } }, { passive: true });
    view.addEventListener('scroll', () => { if (P.mode === 'scroll') { status(); save(); } }, { passive: true });
    const onKey = e => { if (!root.isConnected) { document.removeEventListener('keydown', onKey); return; } if ($('.rd-sheet').hidden === false || /INPUT|SELECT|TEXTAREA/.test((e.target || {}).tagName)) return; if (P.mode === 'page' && (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ')) { e.preventDefault(); next(); } else if (P.mode === 'page' && (e.key === 'ArrowLeft' || e.key === 'PageUp')) { e.preventDefault(); prev(); } };
    document.addEventListener('keydown', onKey);
    let sliding = false; const sl = $('.rd-slide');
    sl.oninput = () => { sliding = true; const target = +sl.value / 1000 * TOT; let acc = 0, i = 0; for (; i < spine.length; i++) { if (acc + W(spine[i]) > target) break; acc += W(spine[i]); } i = Math.min(i, spine.length - 1); $('.rd-pg').textContent = secTitle(spine[i]); };
    sl.onchange = () => { sliding = false; const target = +sl.value / 1000 * TOT; let acc = 0, i = 0; for (; i < spine.length; i++) { if (acc + W(spine[i]) > target) break; acc += W(spine[i]); } i = Math.min(i, spine.length - 1); stopIfLeaving(); open(i, Math.max(0, Math.min(1, (target - acc) / W(spine[i])))); };
    let rz = 0; const onResize = () => { if (!root.isConnected) { window.removeEventListener('resize', onResize); return; } clearTimeout(rz); rz = setTimeout(() => layout(), 150); }; window.addEventListener('resize', onResize);

    // ---- sheets: contents, bookmarks, settings
    const sheet = $('.rd-sheet');
    function showSheet(html) { sheet.innerHTML = `<div class="rd-sh"><button class="rd-ib rd-shx" aria-label="${esc(t(T.close))}">✕</button>${html}</div>`; sheet.hidden = false; sheet.querySelector('.rd-shx').onclick = () => { sheet.hidden = true; }; sheet.onclick = e => { if (e.target === sheet) sheet.hidden = true; }; }
    let openTab = '';
    $('.rd-tocb').onclick = () => {
      showSheet(`<div class="rd-tabs"><button class="on" data-tb="toc">${t(T.contents)}</button><button data-tb="find">${t(T.find)}</button><button data-tb="hl">${t(T.notes)} (${bookHL().length})</button><button data-tb="bm">${t(T.marks)} (${pos.bm.length})</button></div><div class="rd-shb"></div>`);
      const body = sheet.querySelector('.rd-shb');
      const drawToc = () => { body.innerHTML = `<button class="rd-tl rd-tlfront" data-i="0">${esc(label)}</button>` + tocHtml(true); body.querySelectorAll('.rd-tl').forEach(b => b.onclick = () => { sheet.hidden = true; stopIfLeaving(); open(+b.dataset.i, b.dataset.sec || 0); }); const on = body.querySelector('li.on'); if (on) on.scrollIntoView({ block: 'center' }); };
      const drawBm = () => { body.innerHTML = pos.bm.length ? `<ul class="rd-bms">${pos.bm.map((b, k) => `<li><button class="rd-bmgo" data-k="${k}"><b>${esc(b.l)}</b><small>${esc(b.d)}</small></button><button class="rd-ib rd-bmdel" data-k="${k}" aria-label="${esc(t(T.del))}">✕</button></li>`).join('')}</ul>` : `<p class="muted">${t(T.noMarks)}</p>`;
        body.querySelectorAll('.rd-bmgo').forEach(b => b.onclick = () => { const m = pos.bm[+b.dataset.k]; sheet.hidden = true; stopIfLeaving(); open(m.i, m.f); });
        body.querySelectorAll('.rd-bmdel').forEach(b => b.onclick = () => { pos.bm.splice(+b.dataset.k, 1); lsSet(key, pos); drawBm(); }); };
      sheet.querySelectorAll('[data-tb]').forEach(b => b.onclick = () => { sheet.querySelectorAll('[data-tb]').forEach(x => x.classList.toggle('on', x === b)); ({ toc: drawToc, bm: drawBm, find: () => drawFind(body), hl: () => drawHL(body) })[b.dataset.tb](); });
      if (openTab) { const tb = sheet.querySelector(`[data-tb="${openTab}"]`); openTab = ''; tb.click(); } else drawToc();
    };
    $('.rd-mark').onclick = () => {
      const s = spine[cur]; const first = P.mode === 'page' ? blocks.find(el => pageOf(el) === page) : blocks.find(el => el.getBoundingClientRect().bottom > view.getBoundingClientRect().top + 10);
      const snip = first ? first.textContent.trim().replace(/\s+/g, ' ').slice(0, 70) : '';
      pos.bm.unshift({ i: cur, f: frac(), l: secTitle(s) + (P.mode === 'page' ? ` · ${t(T.page)} ${page + 1}` : ''), d: snip + (snip.length >= 70 ? '…' : '') }); pos.bm = pos.bm.slice(0, 50); lsSet(key, pos);
      A.toast ? A.toast(t(T.marked)) : 0;
    };
    $('.rd-setb').onclick = () => {
      const opt = (k, v, l) => `<button class="rd-opt ${P[k] === v ? 'on' : ''}" data-k="${k}" data-v="${v}">${l}</button>`;
      showSheet(`<h3>${t(T.settings)}</h3>
        <div class="rd-row"><span>${t(T.size)}</span><button class="rd-opt rd-fs" data-d="-10">A−</button><b class="rd-fsv">${P.fs}%</b><button class="rd-opt rd-fs" data-d="10">A+</button></div>
        <div class="rd-row"><span>${t(T.theme)}</span>${opt('th', 'paper', t(T.paper))}${opt('th', 'sepia', t(T.sepia))}${opt('th', 'night', t(T.night))}</div>
        <div class="rd-row"><span>${t(T.font)}</span>${opt('ff', 'serif', t(T.serif))}${opt('ff', 'sans', t(T.sans))}</div>
        <div class="rd-row"><span>${t(T.spacing)}</span>${opt('lh', 1.4, '1.4')}${opt('lh', 1.6, '1.6')}${opt('lh', 1.9, '1.9')}</div>
        <div class="rd-row"><span>${t(T.mode)}</span>${opt('mode', 'page', t(T.pages))}${opt('mode', 'scroll', t(T.scroll))}</div>`);
      sheet.querySelectorAll('.rd-opt[data-k]').forEach(b => b.onclick = () => { const k = b.dataset.k; P[k] = k === 'lh' ? +b.dataset.v : b.dataset.v; savePrefs(); sheet.querySelectorAll(`.rd-opt[data-k="${k}"]`).forEach(x => x.classList.toggle('on', x === b)); layout(); });
      sheet.querySelectorAll('.rd-fs').forEach(b => b.onclick = () => { P.fs = Math.max(80, Math.min(170, P.fs + +b.dataset.d)); savePrefs(); sheet.querySelector('.rd-fsv').textContent = P.fs + '%'; layout(); });
    };
    $('.rd-back').onclick = () => { stopListen(); A.go(book === 'all' ? 'library' : 'library'); };

    // ---- highlights and notes: kept in the learner's saved state (A.S.rdhl), so they travel with backups and sync
    const HLC = ['y', 'g', 'b', 'p'];
    const allHL = () => (A.S.rdhl = A.S.rdhl || []);
    const chKey = s => s.v + ':' + s.n;
    const bookHL = () => allHL().filter(h => h.l === lang && (book === 'all' || h.v === book));
    const hasSel = () => { const g = window.getSelection(); return !!(g && g.rangeCount && !g.isCollapsed && flow.contains(g.anchorNode)); };
    const offIn = (blk, node, off) => { const r = document.createRange(); r.setStart(blk, 0); r.setEnd(node, off); return r.toString().length; };
    function wrapHL(el, h) {
      const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let acc = 0, n; const segs = [];
      while ((n = tw.nextNode())) { const L = n.nodeValue.length, a = Math.max(h.s, acc), b = Math.min(h.e, acc + L); if (b > a) segs.push([n, a - acc, b - acc]); acc += L; if (acc >= h.e) break; }
      segs.forEach(([node, a, b], k) => { let mid = a > 0 ? node.splitText(a) : node; if (b - a < mid.nodeValue.length) mid.splitText(b - a); const m = document.createElement('mark'); m.className = `rd-mk rd-mk-${h.c}${h.note && k === segs.length - 1 ? ' rd-mkn' : ''}`; m.dataset.id = h.id; mid.parentNode.insertBefore(m, mid); m.appendChild(mid); });
    }
    // where a highlight is now: its saved place, or (if the chapter was revised) wherever its words are; nowhere if they are gone
    function place(h) {
      const el = flow.querySelector(`[data-a="${h.a}"]`), sq = x => x.replace(/\s+/g, ' ').trim(), want = sq(h.t || '');
      if (!want || (el && sq(el.textContent.slice(h.s, h.e)).startsWith(want.slice(0, 380)))) return el && { el, s: h.s, e: h.e };
      for (const b of flow.querySelectorAll('[data-a]')) { const i = b.textContent.indexOf(h.t); if (i >= 0 && !b.querySelector('[data-a]')) return { el: b, s: i, e: i + (h.e - h.s) }; }
      return null;
    }
    function paintHL() {
      flow.querySelectorAll('mark.rd-mk').forEach(m => { const p = m.parentNode; while (m.firstChild) p.insertBefore(m.firstChild, m); p.removeChild(m); p.normalize(); });
      const s = spine[cur]; if (!s || s.k !== 'ch') return;
      allHL().filter(h => h.l === lang && h.ch === chKey(s)).sort((a, b) => a.s - b.s).forEach(h => { const p = place(h); if (p) try { wrapHL(p.el, { ...h, s: p.s, e: p.e }); } catch (e) {} });
    }
    const bar = document.createElement('div'); bar.className = 'rd-hlbar'; bar.hidden = true; root.appendChild(bar);
    let pend = null;
    function showBar(rect, h) {
      bar.innerHTML = HLC.map(c => `<button class="rd-hc rd-mk-${c} ${h && h.c === c ? 'on' : ''}" data-c="${c}" aria-label="${esc(t(T.hlColor))} ${c}"></button>`).join('') + `<button class="rd-hn">${UIC('chat', 15)} ${t(T.note)}</button>` + (h ? `<button class="rd-hx" aria-label="${esc(t(T.del))}">✕</button>` : '');
      bar.hidden = false; const bw = bar.offsetWidth || 240, bh = bar.offsetHeight || 44;
      let top = rect.bottom + 14; if (top + bh > innerHeight - 70) top = Math.max(60, rect.top - bh - 14);
      bar.style.top = top + 'px'; bar.style.left = Math.max(8, Math.min(innerWidth - bw - 8, rect.left + rect.width / 2 - bw / 2)) + 'px';
      const make = c => { const s = spine[cur]; const nh = { id: Date.now().toString(36) + Math.random().toString(36).slice(2, 6), l: lang, ch: chKey(s), v: s.v, n: s.n, a: pend.a, s: pend.s, e: pend.e, c, t: pend.t.slice(0, 400), note: '', at: Date.now(), lb: secTitle(s) }; allHL().push(nh); return nh; };
      bar.querySelectorAll('.rd-hc').forEach(b => b.onclick = e => { e.stopPropagation(); if (h) h.c = b.dataset.c; else if (pend) make(b.dataset.c); A.save(); try { getSelection().removeAllRanges(); } catch (e2) {} hideBar(); paintHL(); });
      bar.querySelector('.rd-hn').onclick = e => { e.stopPropagation(); const hh = h || (pend && make('y')); if (!hh) return; A.save(); try { getSelection().removeAllRanges(); } catch (e2) {} hideBar(); paintHL(); noteSheet(hh); };
      const x = bar.querySelector('.rd-hx'); if (x) x.onclick = e => { e.stopPropagation(); const L = allHL(); const k = L.indexOf(h); if (k >= 0) L.splice(k, 1); A.save(); hideBar(); paintHL(); };
    }
    function hideBar() { bar.hidden = true; pend = null; }
    function noteSheet(h) {
      showSheet(`<h3>${t(T.note)}</h3><blockquote class="rd-nq rd-mk-${h.c}">${esc(h.t)}</blockquote><textarea class="rd-ta" maxlength="2000" rows="5" placeholder="${esc(t(T.notePh))}">${esc(h.note || '')}</textarea><p><button class="btn rd-nsave">${t(T.saveNote)}</button></p>`);
      const ta = sheet.querySelector('.rd-ta'); setTimeout(() => ta.focus(), 50);
      sheet.querySelector('.rd-nsave').onclick = () => { h.note = ta.value.trim(); h.at = Date.now(); A.save(); sheet.hidden = true; paintHL(); };
    }
    let selT = 0;
    const onSel = () => { if (!root.isConnected) { document.removeEventListener('selectionchange', onSel); return; } clearTimeout(selT); selT = setTimeout(() => {
      const g = getSelection(); if (!g || !g.rangeCount || g.isCollapsed) { if (pend) hideBar(); return; }
      const r = g.getRangeAt(0); if (!flow.contains(r.commonAncestorContainer)) return;
      const sc = r.startContainer.nodeType === 1 ? r.startContainer : r.startContainer.parentElement; const blk = sc && sc.closest('[data-a]'); if (!blk || !flow.contains(blk)) return;
      const s0 = offIn(blk, r.startContainer, r.startOffset), e0 = blk.contains(r.endContainer) ? offIn(blk, r.endContainer, r.endOffset) : blk.textContent.length;
      if (e0 - s0 < 2) return; pend = { a: blk.dataset.a, s: s0, e: e0, t: blk.textContent.slice(s0, e0).replace(/\s+/g, ' ').trim() };
      showBar(r.getBoundingClientRect(), null); }, 350); };
    document.addEventListener('selectionchange', onSel);
    flow.addEventListener('click', e => { const m = e.target.closest('mark.rd-mk'); if (!m || hasSel()) return; e.stopPropagation(); const h = allHL().find(x => x.id === m.dataset.id); if (h) showBar(m.getBoundingClientRect(), h); });
    root.addEventListener('pointerdown', e => { if (!bar.hidden && !bar.contains(e.target) && !e.target.closest('mark.rd-mk')) setTimeout(() => { if (!hasSel()) hideBar(); }, 0); });
    const spineOf = (v, n) => spine.findIndex(x => x.k === 'ch' && x.v === v && String(x.n) === String(n));
    function goTo(i, a, id) { stopIfLeaving(); open(i, 0, () => { const el = (id && flow.querySelector(`mark[data-id="${id}"]`)) || flow.querySelector(`[data-a="${a}"]`); if (!el) return; if (P.mode === 'page') goPage(pageOf(el)); else el.scrollIntoView({ block: 'center' }); const blk = el.closest('[data-a]') || el; blk.classList.add('rd-found'); setTimeout(() => blk.classList.remove('rd-found'), 2600); }); }
    function drawHL(body) {
      const L = bookHL().map(h => ({ h, i: spineOf(h.v, h.n) })).filter(x => x.i >= 0).sort((a, b) => a.i - b.i || a.h.a - b.h.a || a.h.s - b.h.s);
      body.innerHTML = L.length ? `<ul class="rd-hls">${L.map(({ h, i }) => `<li class="rd-mkb-${h.c}"><button class="rd-hlgo" data-id="${h.id}" data-i="${i}"><small>${esc(h.lb || secTitle(spine[i]))}</small><span class="rd-hlq">${esc(h.t)}</span>${h.note ? `<em>${esc(h.note)}</em>` : ''}</button><button class="rd-ib rd-hledit" data-id="${h.id}" aria-label="${esc(t(T.note))}">${UIC('chat', 15)}</button><button class="rd-ib rd-hldel" data-id="${h.id}" aria-label="${esc(t(T.del))}">✕</button></li>`).join('')}</ul>` : `<p class="muted">${t(T.noNotes)}</p>`;
      const byId = id => allHL().find(x => x.id === id);
      body.querySelectorAll('.rd-hlgo').forEach(b => b.onclick = () => { const h = byId(b.dataset.id); sheet.hidden = true; goTo(+b.dataset.i, h.a, h.id); });
      body.querySelectorAll('.rd-hledit').forEach(b => b.onclick = () => noteSheet(byId(b.dataset.id)));
      body.querySelectorAll('.rd-hldel').forEach(b => b.onclick = () => { const L2 = allHL(); L2.splice(L2.indexOf(byId(b.dataset.id)), 1); A.save(); paintHL(); drawHL(body); });
    }

    // ---- search the open book or all seven
    const norm = x => x.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
    const textCache = {};
    const chapterText = (v, c, isApp) => { const path = `book/${v}/${lang}/${isApp ? 'app' + c.n : 'ch' + String(c.n).padStart(2, '0')}.json`; if (textCache[path]) return textCache[path];
      return (textCache[path] = getJSON(path).then(d => { const doc = new DOMParser().parseFromString(`<div>${d.html}</div>`, 'text/html'); return [...doc.querySelectorAll('[data-a]')].filter(el => !el.querySelector('[data-a]')).map(el => { const tx = el.textContent.replace(/\s+/g, ' ').trim(); return { a: el.dataset.a, tx, nx: norm(tx) }; }); }).catch(() => [])); };
    let lastQ = '', scope = 'book', srun = 0;
    function drawFind(body) {
      body.innerHTML = `<div class="rd-srch"><input type="search" class="search rd-q" placeholder="${esc(t(T.findPh))}" value="${esc(lastQ)}" aria-label="${esc(t(T.find))}">${book !== 'all' ? `<div class="rd-row rd-scope"><button class="rd-opt ${scope === 'book' ? 'on' : ''}" data-sc="book">${t(T.thisBook)}</button><button class="rd-opt ${scope === 'all' ? 'on' : ''}" data-sc="all">${t(T.all7)}</button></div>` : ''}<p class="rd-sst muted"></p><ul class="rd-sres"></ul></div>`;
      const q = body.querySelector('.rd-q'); let tm = 0; q.oninput = () => { clearTimeout(tm); tm = setTimeout(() => runFind(body, q.value), 380); };
      body.querySelectorAll('[data-sc]').forEach(b => b.onclick = () => { scope = b.dataset.sc; body.querySelectorAll('[data-sc]').forEach(x => x.classList.toggle('on', x === b)); runFind(body, q.value); });
      setTimeout(() => q.focus(), 50); if (lastQ) runFind(body, lastQ);
    }
    async function runFind(body, q0) {
      const q = q0.trim(); lastQ = q; const run = ++srun; const st = body.querySelector('.rd-sst'), ul = body.querySelector('.rd-sres'); ul.innerHTML = '';
      if (q.length < 2) { st.textContent = ''; return; }
      const nq = norm(q); const vs = book === 'all' || scope === 'all' ? VOLS : [book]; let hits = 0, done = 0;
      const ixs = await Promise.all(vs.map(v => (IX[v] ? Promise.resolve(IX[v]) : getJSON(`book/${v}/${lang}/index.json`).catch(() => null))));
      const jobs = []; vs.forEach((v, k) => { const ix = ixs[k]; if (!ix) return; ix.chapters.forEach(c => jobs.push([v, ix, c, false])); (ix.apps || []).forEach(c => jobs.push([v, ix, c, true])); });
      for (const [v, ix, c, isApp] of jobs) {
        if (run !== srun || !body.isConnected) return;
        const blocksT = await chapterText(v, c, isApp); done++;
        for (const b of blocksT) { const at = b.nx.indexOf(nq); if (at < 0) continue; if (++hits > 300) break;
          const a0 = Math.max(0, at - 50), snip = (a0 ? '…' : '') + esc(b.tx.slice(a0, at)) + '<mark>' + esc(b.tx.slice(at, at + q.length)) + '</mark>' + esc(b.tx.slice(at + q.length, at + q.length + 70)) + '…';
          const where = (vs.length > 1 ? (ix.volume || v) + ' · ' : '') + `${t(isApp ? T.appendix : T.chapter)} ${c.n}`;
          const li = document.createElement('li'); li.innerHTML = `<button class="rd-sr"><small>${esc(where)} · ${esc(c.title)}</small><span>${snip}</span></button>`;
          li.firstChild.onclick = () => { sheet.hidden = true; const i = spineOf(v, c.n); if (i >= 0) goTo(i, b.a); else { try { sessionStorage.setItem('tq-rd-find', JSON.stringify({ v, n: c.n, a: b.a })); } catch (e) {} A.go('read-' + v); } };
          ul.appendChild(li); }
        st.textContent = `${t(T.searching)}… ${done}/${jobs.length}`; if (hits > 300) break;
      }
      if (run === srun) st.textContent = hits ? `${Math.min(hits, 300)}${hits > 300 ? '+' : ''} ${t(T.hits)}` : t(T.noHits);
    }

    // ---- the audiobook
    const lbtn = $('.rd-listen'), player = $('.rd-player');
    function hl(bi) { const el = blocks[bi]; const old = flow.querySelector('.cr-hl'); if (old === el) return; if (old) old.classList.remove('cr-hl'); if (!el) return; el.classList.add('cr-hl'); if (P.mode === 'page') { const p = pageOf(el); if (p !== page) goPage(p); } else { const r = el.getBoundingClientRect(), vr = view.getBoundingClientRect(); if (r.top < vr.top + 10 || r.bottom > vr.bottom - 10) el.scrollIntoView({ behavior: 'smooth', block: 'center' }); } }
    const firstOnScreen = () => { if (P.mode === 'page') { const i = blocks.findIndex(el => pageOf(el) >= page); return i < 0 ? 0 : i; } const vr = view.getBoundingClientRect(); const i = blocks.findIndex(el => el.getBoundingClientRect().bottom > vr.top + 10); return i < 0 ? 0 : i; };
    function setOn(on) { BOOKMUSIC.narrating(on); lbtn.classList.toggle('on', on); lbtn.setAttribute('aria-pressed', on); player.hidden = !on && !audio; $('.rd-pp').textContent = on ? '❚❚' : '▶'; }
    function stopListen() { if (audio) { audio.stop(); audio = null; } FX.stopSpeech(); flow.querySelectorAll('.cr-hl').forEach(e => e.classList.remove('cr-hl')); setOn(false); player.hidden = true; sleepAt = 0; sleepEnd = false; sleepK = 0; $('.rd-sleep').textContent = '☾'; }
    function toNextChapter() {
      const s = spine[cur]; if (sleepEnd) { stopListen(); return; }
      let j = cur + 1; while (j < spine.length && spine[j].k !== 'ch') j++;
      if (j >= spine.length) { stopListen(); open(spine.length - 1, 0); return; }
      if (audio) audio.auto = true; open(j, 0, () => { startListen(0); });
    }
    function startListen(fromBlock) {
      const s = spine[cur];
      if (s.k !== 'ch') { let j = cur; while (j < spine.length && spine[j].k !== 'ch') j++; if (j < spine.length) open(j, 0, () => startListen(0)); return; }
      if (audio) { audio.stop(); audio = null; }
      const from = fromBlock === undefined ? firstOnScreen() : fromBlock;
      const base = `book/${s.v}/${lang}/audio/${fid(s)}`;
      player.hidden = false; setOn(true); updateMedia(s);
      getJSON(base + '.json').then(j => { if (spine[cur] !== s) return; playFile(s, base, j, from); }).catch(() => { if (spine[cur] === s) playVoice(s, from); });
    }
    function playFile(s, base, j, from) {
      const byKey = {}; blocks.forEach((el, bi) => { if (el.dataset.a) byKey[el.dataset.a] = bi; });
      const marks = j.m.map(([k, s0]) => [byKey[k], s0]).filter(x => x[0] !== undefined).sort((a, b) => a[1] - b[1]);
      const markAt = sec => { let lo = 0, hi = marks.length - 1, ans = 0; while (lo <= hi) { const mid = (lo + hi) >> 1; if (marks[mid][1] <= sec + 0.05) { ans = mid; lo = mid + 1; } else hi = mid - 1; } return marks[ans]; };
      const startOf = bi => { for (const m of marks) if (m[0] >= bi) return m[1]; return 0; };
      const el = FX.audioEl(); FX.stopSpeech(); const url = base + '.mp3';
      if (!el.src || !el.src.endsWith(url)) el.src = url; try { el.preservesPitch = true; } catch (e) {} el.playbackRate = P.rate;
      const seek = x => { try { el.currentTime = x; } catch (e) {} };
      const at = startOf(from); if (el.readyState >= 1) seek(at); else el.addEventListener('loadedmetadata', () => seek(at), { once: true });
      const rng = $('.rd-seek'); rng.max = Math.round(j.dur);
      el.ontimeupdate = () => { const c = el.currentTime; const m = markAt(c); if (m) hl(m[0]); rng.value = Math.floor(c); $('.rd-time').textContent = fmt(c) + ' / ' + fmt(j.dur); if (sleepAt && Date.now() > sleepAt) stopListen(); };
      el.onended = () => toNextChapter();
      el.onerror = () => { if (audio && audio.file && spine[cur] === s) { audio = null; playVoice(s, from); } };
      const pr = el.play(); if (pr && pr.catch) pr.catch(() => setOn(false));
      audio = { file: true, auto: false, stop: () => { el.pause(); el.ontimeupdate = el.onended = el.onerror = null; }, toggle: () => { if (el.paused) { el.play(); setOn(true); } else { el.pause(); $('.rd-pp').textContent = '▶'; } }, jump: bi => seek(startOf(bi)), skip: d => seek(Math.max(0, Math.min(j.dur, el.currentTime + d))), seek: x => seek(x), rate: r => { el.playbackRate = r; } };
      $('.rd-b15').hidden = $('.rd-f15').hidden = rng.hidden = false;
    }
    function playVoice(s, from) {
      const list = [], map = []; const clean = x => x.replace(/\s+/g, ' ').replace(/→/g, ', ').replace(/[•·]/g, ', ').trim();
      for (let i = from; i < blocks.length; i++) { let tx = clean(blocks[i].textContent); if (/^H[1-4]$/.test(blocks[i].tagName) && !/[.!?:]$/.test(tx)) tx += '.'; FX.sentences(tx).forEach(sn => { list.push(sn); map.push(i); }); }
      $('.rd-b15').hidden = $('.rd-f15').hidden = $('.rd-seek').hidden = true; $('.rd-time').textContent = t(T.voiceNote);
      if (!list.length) { if (blocks.length) toNextChapter(); else stopListen(); return; }
      let curB = from; let h = null;
      const go = k0 => { h = FX.speakList(list.slice(k0), lang, { rate: P.rate, onsentence: k => { curB = map[k0 + k]; hl(curB); if (sleepAt && Date.now() > sleepAt) stopListen(); }, onend: () => { if (audio && audio.voice) toNextChapter(); }, onfail: () => { stopListen(); $('.rd-where').textContent = t(T.noVoice); } }); };
      go(0);
      audio = { voice: true, auto: false, stop: () => { audio && (audio.voice = false); h && h.stop && h.stop(); FX.stopSpeech(); }, toggle: () => { if (lbtn.classList.contains('on')) { const keep = curB; audio.stop(); audio.voice = true; audio.paused = keep; setOn(false); player.hidden = false; } else { audio.voice = true; go(Math.max(0, map.indexOf(audio.paused !== undefined ? audio.paused : curB))); setOn(true); } }, jump: bi => { audio.stop(); audio.voice = true; go(Math.max(0, map.indexOf(bi))); }, skip: () => {}, seek: () => {}, rate: () => { const keep = curB; audio.stop(); audio.voice = true; go(Math.max(0, map.indexOf(keep))); } };
    }
    function updateMedia(s) {
      try { if (!('mediaSession' in navigator)) return; navigator.mediaSession.metadata = new MediaMetadata({ title: `${s.app ? t(T.appendix) + ' ' : ''}${s.n}. ${s.c.title}`, artist: 'TechQuest', album: book === 'all' ? t(T.all) : (IX[s.v].volume || '') + ' · ' + IX[s.v].title });
        const ms = navigator.mediaSession; ms.setActionHandler('play', () => audio && audio.toggle()); ms.setActionHandler('pause', () => audio && audio.toggle());
        ms.setActionHandler('seekbackward', () => audio && audio.skip(-15)); ms.setActionHandler('seekforward', () => audio && audio.skip(15));
        ms.setActionHandler('nexttrack', () => toNextChapter()); ms.setActionHandler('previoustrack', () => { let j = cur - 1; while (j > 0 && spine[j].k !== 'ch') j--; if (spine[j] && spine[j].k === 'ch') open(j, 0, () => startListen(0)); });
      } catch (e) {}
    }
    BOOKMUSIC.bind(player, A);
    lbtn.onclick = () => { if (audio) stopListen(); else startListen(); };
    $('.rd-pp').onclick = () => audio && audio.toggle();
    $('.rd-b15').onclick = () => audio && audio.skip(-15); $('.rd-f15').onclick = () => audio && audio.skip(15);
    $('.rd-seek').oninput = e => audio && audio.seek(+e.target.value);
    $('.rd-px').onclick = () => stopListen();
    $('.rd-rate').onclick = e => { const RR = [0.85, 1, 1.15, 1.3, 1.5, 1.75]; P.rate = RR[(RR.indexOf(P.rate) + 1) % RR.length]; e.target.textContent = P.rate + '×'; savePrefs(); audio && audio.rate(P.rate); };
    $('.rd-sleep').onclick = e => { const opts = [0, 15, 30, 60, -1]; sleepK = (sleepK + 1) % opts.length; const o = opts[sleepK]; sleepEnd = o === -1; sleepAt = o > 0 ? Date.now() + o * 60000 : 0; e.target.textContent = o === 0 ? '☾' : o === -1 ? '☾ ' + t(T.endCh) : '☾ ' + o + ' min'; };

    R = { destroy: () => { stopListen(); document.removeEventListener('selectionchange', onSel); bar.remove(); document.removeEventListener('keydown', onKey); window.removeEventListener('resize', onResize); document.documentElement.classList.remove('rd-open'); R = null; } };
    // start: a chapter from the link, else where the reader stopped (on the cover the first time)
    const jumpI = jump ? spine.findIndex(s => s.k === 'ch' && s.n === jump) : -1;
    let pf = null; try { pf = JSON.parse(sessionStorage.getItem('tq-rd-find') || 'null'); sessionStorage.removeItem('tq-rd-find'); } catch (e) {}
    const pfI = pf ? spineOf(pf.v, pf.n) : -1;
    if (pfI > 0) goTo(pfI, pf.a); else if (jumpI > 0) open(jumpI, 0); else if (pos.i > 0 && pos.i < spine.length) open(pos.i, pos.f); else open(0, 0);
  }

  // leaving the reader: stop the narration and restore page scrolling
  window.addEventListener('hashchange', () => { if (!/^#read-/.test(location.hash) && R) R.destroy(); });
  // "Quiz me on this chapter": while the learner is on that chapter's quiz or review, a pill brings them back to the same page of the book
  function backPill() {
    let ret = null; try { ret = JSON.parse(sessionStorage.getItem('tq-rd-ret') || 'null'); } catch (e) {}
    const old = document.querySelector('.rd-backbook'); const h = location.hash.slice(1);
    const onIt = ret && (h === ret.base || h === ret.base + '-quiz' || h === ret.base + '-rev');
    if (!onIt) { if (old) old.remove(); if (ret && !/^read-/.test(h)) try { sessionStorage.removeItem('tq-rd-ret'); } catch (e) {} return; }
    if (old) return;
    const L = { pt: 1, es: 2 }[(document.documentElement.lang || 'en').slice(0, 2)] || 0;
    const b = document.createElement('button'); b.className = 'rd-backbook'; b.type = 'button';
    b.innerHTML = `${UIC('bookOpen', 18)} <span>${T.back[L]}</span>`;
    b.onclick = () => { try { sessionStorage.removeItem('tq-rd-ret'); } catch (e) {} b.remove(); location.hash = '#read-' + ret.book; };
    document.body.appendChild(b);
  }
  window.addEventListener('hashchange', () => setTimeout(backPill, 50));
  window.V14 = { reader, COL };
})();
