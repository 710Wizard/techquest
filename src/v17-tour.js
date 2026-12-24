/* v17 Tutorial: a short guided tour. It opens by itself once, on the first visit, and stays in the Library after that. */
(function () {
  const TL = window.TQ_L; const UIC = window.UIC;
  const T = { title: TL('How TechQuest works|Como o TechQuest funciona|Cómo funciona TechQuest'), sub: TL('A one-minute tutorial|Um tutorial de um minuto|Un tutorial de un minuto'), skip: TL('Skip|Pular|Omitir'), close: TL('Close|Fechar|Cerrar'), next: TL('Next|Próximo|Siguiente'), first: TL('Start the first lesson|Começar a primeira lição|Empezar la primera lección'), back: TL('Back|Voltar|Atrás'), done: TL('Got it|Entendi|Entendido'), of: TL('of|de|de') };
  const STEPS = [
    ['rocket', '#4F46E5', TL('Welcome to TechQuest|Boas-vindas ao TechQuest|Te damos la bienvenida a TechQuest'), TL('Learn IT from your first computer to your first job, for free. This short tutorial shows you where everything is.|Aprenda TI do primeiro computador ao primeiro emprego, de graça. Este tutorial rápido mostra onde fica cada coisa.|Aprende TI desde tu primer computador hasta tu primer empleo, gratis. Este tutorial breve te muestra dónde está cada cosa.')],
    ['home', '#2563EB', TL('Start at Home|Comece pelo Início|Empieza en Inicio'), TL('Home gives you a small plan for today and brings you back to where you stopped. In Learn you find every lesson, with activities and a quiz.|O Início traz um pequeno plano para hoje e leva você de volta ao ponto em que parou. Em Aprender ficam todas as lições, com atividades e quiz.|Inicio te da un pequeño plan para hoy y te lleva de vuelta a donde te quedaste. En Aprender están todas las lecciones, con actividades y un cuestionario.')],
    ['book', '#B45309', TL('Choose a book in the Library|Escolha um livro na Biblioteca|Elige un libro en la Biblioteca'), TL('Tap a book on the shelf. "Start learning" opens it as a course with questions and labs. "Read & listen" opens it as a book.|Toque num livro da estante. "Começar a estudar" abre como curso, com questões e laboratórios. "Ler e ouvir" abre como livro.|Toca un libro de la estantería. "Empezar a aprender" lo abre como curso, con preguntas y laboratorios. "Leer y escuchar" lo abre como libro.')],
    ['headset', '#7C3AED', TL('Listen your way|Ouça do seu jeito|Escucha a tu manera'), TL('Tap the headphones to hear the book read aloud. In the player you can change the speed, set a sleep timer and turn background music on or off.|Toque no fone para ouvir o livro. No player, você pode mudar a velocidade, usar o timer para dormir e ligar ou desligar a música de fundo.|Toca los auriculares para escuchar el libro. En el reproductor puedes cambiar la velocidad, usar el temporizador y activar o desactivar la música de fondo.')],
    ['lab', '#0D9488', TL('Practice, then test yourself|Pratique e depois teste|Practica y luego ponte a prueba'), TL('In the Lab you fix realistic problems safely, because nothing there can break your device. Exams has timed practice tests.|No Laboratório você resolve problemas realistas com segurança: nada ali estraga seu aparelho. Em Simulados há provas cronometradas para treinar.|En el Laboratorio resuelves problemas realistas sin riesgo: nada de lo que hagas daña tu dispositivo. En Exámenes hay simulacros cronometrados.')],
    ['gear', '#475569', TL('Make it yours|Deixe do seu jeito|Hazlo tuyo'), TL('The gear at the top changes language, sound and dark mode. Your progress is saved on this device, and you can download a backup in Settings. To see this tutorial again, open the Library.|A engrenagem no topo muda o idioma, o som e o modo escuro. Seu progresso fica salvo neste aparelho, e você pode baixar um backup nas Configurações. Para rever este tutorial, abra a Biblioteca.|El engranaje de arriba cambia el idioma, el sonido y el modo oscuro. Tu progreso se guarda en este dispositivo y puedes descargar una copia en Ajustes. Para volver a ver este tutorial, abre la Biblioteca.')],
  ];
  function open(A, isNew) {
    if (document.querySelector('.tour')) return;
    const t = A.t, esc = A.esc, from = document.activeElement; let i = 0;
    const d = document.createElement('div'); d.className = 'tour'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', t(T.title));
    const close = () => { A.S.tour = 1; A.save(); document.removeEventListener('keydown', key, true); d.remove(); if (from && from.isConnected && from.focus) from.focus({ preventScroll: true }); };
    const move = n => { i = n; A.play('click'); draw(); };
    const key = e => {
      if (e.key === 'Escape') { e.preventDefault(); close(); }
      else if (e.key === 'ArrowRight' && i < STEPS.length - 1) move(i + 1); else if (e.key === 'ArrowLeft' && i > 0) move(i - 1);
      else if (e.key === 'Tab') { const b = [...d.querySelectorAll('button')], a = b.indexOf(document.activeElement); e.preventDefault(); b[(a + (e.shiftKey ? b.length - 1 : 1)) % b.length].focus(); }
    };
    const draw = () => {
      const [ic, c, h, p] = STEPS[i], last = i === STEPS.length - 1;
      d.innerHTML = `<div class="tour-card" style="--c:${c}"><div class="tour-top"><small>${i + 1} ${t(T.of)} ${STEPS.length}</small><button type="button" class="tour-x">${t(last ? T.close : T.skip)}</button></div>
        <div class="tour-ic">${UIC(ic, 44)}</div><div class="tour-tx" aria-live="polite"><h2>${esc(t(h))}</h2><p>${esc(t(p))}</p></div>
        <div class="tour-dots" aria-hidden="true">${STEPS.map((s, k) => `<i class="${k === i ? 'on' : ''}"></i>`).join('')}</div>
        <div class="tour-nav">${i ? `<button type="button" class="btn ghost tour-b">${t(T.back)}</button>` : ''}<button type="button" class="btn tour-n">${t(last ? isNew ? T.first : T.done : T.next)}</button></div></div>`;
      d.querySelector('.tour-x').onclick = close; d.querySelector('.tour-n').onclick = () => { if (!last) { move(i + 1); return; } close(); const nx = isNew && A.nextMod(); if (nx) A.go('m-' + nx.m.id); };
      const b = d.querySelector('.tour-b'); if (b) b.onclick = () => move(i - 1);
      d.querySelector('.tour-n').focus({ preventScroll: true });
    };
    document.body.appendChild(d); document.addEventListener('keydown', key, true); draw();
  }
  // first visit only, and never on top of the start screen or the welcome questions
  function auto(A) { if (A.S.tour || window.__TQ_NOSPLASH || document.querySelector('.splash:not(.out),.onb')) return; open(A, TQX.on('start') && !Object.keys(A.S.done).length && !location.hash.match(/^#(m|ch|read|lab)-/)); }
  const link = A => `<button class="lib-link lib-tour">${UIC('play', 18)} <span><b>${A.t(T.title)}</b><small>${A.t(T.sub)}</small></span> →</button>`;
  window.V17 = { open, auto, link };
})();
