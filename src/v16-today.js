/* v16 Today: the real Home. One screen for everything: continue where you left off (a book page, a lesson or a lab),
   today's 20-minute plan (one lesson, 10 review cards, one lab), streak, level and exam readiness, shortcuts,
   what is new this week and a daily tech tip. The lessons app moved to the Learn tab (#learn). Trilingual. */
(function () {
  const TL = window.TQ_L; const UIC = window.UIC || (() => '');
  const T = {
    hi: TL('Hi|Olá|Hola'), welcome: TL('Welcome to TechQuest|Bem-vindo ao TechQuest|Bienvenido a TechQuest'),
    sub: TL("Here's your day: pick up where you stopped, or do today's 20-minute plan.|Este é o seu dia: continue de onde parou ou faça o plano de 20 minutos de hoje.|Este es tu día: sigue donde lo dejaste o haz el plan de 20 minutos de hoy."),
    cont: TL('Continue where you left off|Continue de onde parou|Continúa donde lo dejaste'), nothing: TL('Nothing started yet. Start with the plan below, or open a book in the Library.|Nada começado ainda. Comece pelo plano abaixo ou abra um livro na Biblioteca.|Aún no has empezado nada. Empieza con el plan de abajo o abre un libro en la Biblioteca.'),
    book: TL('Book|Livro|Libro'), lesson: TL('Lesson|Lição|Lección'), lab: TL('Lab|Laboratório|Laboratorio'), chapter: TL('Chapter|Capítulo|Capítulo'), page: TL('page|página|página'),
    plan: TL("Today's plan|Plano de hoje|Plan de hoy"), about: TL('about|cerca de|unos'), min: TL('min|min|min'),
    pLesson: TL('1 lesson|1 lição|1 lección'), pCards: TL('review cards|cartões de revisão|tarjetas de repaso'), pLab: TL('1 lab|1 laboratório|1 laboratorio'),
    noCards: TL('No cards due today: practice 10 questions instead|Nenhum cartão para hoje: pratique 10 questões|No hay tarjetas para hoy: practica 10 preguntas'),
    allLessons: TL('All lessons done: review the final quest|Todas as lições feitas: revise a missão final|Todas las lecciones hechas: repasa la misión final'), allLabs: TL('All labs done: repeat your favorite|Todos os laboratórios feitos: repita o seu favorito|Todos los laboratorios hechos: repite tu favorito'),
    done: TL('Done today|Feito hoje|Hecho hoy'),
    you: TL('Your progress|Seu progresso|Tu progreso'), streak: TL('day streak|dias seguidos|días seguidos'), level: TL('Level|Nível|Nivel'), xp: TL('XP to next level|XP para o próximo nível|XP para el siguiente nivel'),
    ready: TL('Exam readiness|Prontidão para a prova|Preparación para el examen'), readyHow: TL('average of your last practice exams|média dos seus últimos simulados|media de tus últimos exámenes de práctica'),
    readyNone: TL('Take a quick practice exam to measure it.|Faça um simulado rápido para medir.|Haz un examen de práctica rápido para medirlo.'), readyGo: TL('Practice exam|Simulado|Examen de práctica'),
    mastered: TL('lessons mastered|lições dominadas|lecciones dominadas'), trophies: TL('Trophies|Troféus|Trofeos'),
    go: TL('Go to|Ir para|Ir a'), lib: TL('Library|Biblioteca|Biblioteca'), libD: TL('7 books to read and listen to|7 livros para ler e ouvir|7 libros para leer y escuchar'),
    labs: TL('Lab|Laboratório|Laboratorio'), labsD: TL('Hands-on practice|Prática na mão|Práctica real'), exams: TL('Exams|Simulados|Exámenes'), examsD: TL('Timed practice exams|Simulados cronometrados|Exámenes cronometrados'),
    learn: TL('Learn|Aprender|Aprender'), learnD: TL('Lessons, games and quizzes|Lições, jogos e quizzes|Lecciones, juegos y cuestionarios'),
    news: TL('New this week|Novidades da semana|Novedades de la semana'), tip: TL('Tech tip of the day|Dica de tecnologia do dia|Consejo tecnológico del día'),
  };
  // newest first; items older than 14 days are hidden automatically
  const NEWS = [
    { d: '2026-12-24', t: TL('Background music for the audiobooks: turn it on or off in the player.|Música de fundo nos audiolivros: ligue ou desligue no player.|Música de fondo en los audiolibros: actívala o desactívala en el reproductor.'), go: 'library' },
    { d: '2026-12-24', t: TL('New avatars: 12 fun faces and 21 people of many backgrounds, with 7 skin tones. Tap your avatar to change its color.|Novos avatares: 12 carinhas divertidas e 21 pessoas de muitas origens, com 7 tons de pele. Toque no avatar para mudar a cor.|Nuevos avatares: 12 caras divertidas y 21 personas de muchos orígenes, con 7 tonos de piel. Toca tu avatar para cambiar su color.'), go: 'trophies' },
    { d: '2026-12-24', t: TL('New chapter: Operating Systems Through History, from Unix to Windows 11, macOS 27 and Android 17.|Novo capítulo: Sistemas Operacionais ao Longo da História, do Unix ao Windows 11, macOS 27 e Android 17.|Nuevo capítulo: Los Sistemas Operativos a Través de la Historia, de Unix a Windows 11, macOS 27 y Android 17.'), go: 'ch-19' },
    { d: '2026-12-23', t: TL('Volume 7 is complete: 20 chapters on projects, agile, architecture and leadership.|O Volume 7 está completo: 20 capítulos sobre projetos, ágil, arquitetura e liderança.|El Volumen 7 está completo: 20 capítulos sobre proyectos, ágil, arquitectura y liderazgo.'), go: 'vol7' },
    { d: '2026-12-23', t: TL('Read any volume as a real book, with the audiobook that turns the pages for you.|Leia qualquer volume como um livro de verdade, com o audiolivro que vira as páginas para você.|Lee cualquier volumen como un libro de verdad, con el audiolibro que pasa las páginas por ti.'), go: 'library' },
    { d: '2026-12-23', t: TL('New bookshelf in the Library, and the Labs and Exams pages fold into sections.|Nova estante na Biblioteca, e as páginas de Laboratórios e Simulados agora se dobram em seções.|Nueva estantería en la Biblioteca, y las páginas de Laboratorios y Exámenes se pliegan en secciones.'), go: 'library' },
    { d: '2026-12-23', t: TL('The Complete Edition: all seven volumes in one book.|A Edição Completa: os sete volumes num só livro.|La Edición Completa: los siete volúmenes en un solo libro.'), go: 'read-all' },
  ];
  const TIPS = [
    TL('Restart before you research: a reboot fixes a surprising number of problems, and it is the first step most help desks ask for.|Reinicie antes de pesquisar: reiniciar resolve muitos problemas, e é o primeiro passo que a maioria das centrais de suporte pede.|Reinicia antes de investigar: reiniciar resuelve muchos problemas, y es el primer paso que piden la mayoría de los centros de soporte.'),
    TL('Write down what you changed while troubleshooting. Undoing an unknown change is much harder than undoing a known one.|Anote o que você mudou ao solucionar um problema. Desfazer uma mudança desconhecida é muito mais difícil.|Anota lo que cambiaste al resolver un problema. Deshacer un cambio desconocido es mucho más difícil.'),
    TL('ping tests reachability, not service: a server can answer ping while its website is down.|O ping testa se o host responde, não o serviço: um servidor pode responder ao ping com o site fora do ar.|El ping prueba si el host responde, no el servicio: un servidor puede responder al ping con la web caída.'),
    TL('An address starting with 169.254 means the computer could not reach a DHCP server.|Um endereço começando com 169.254 significa que o computador não alcançou um servidor DHCP.|Una dirección que empieza por 169.254 significa que el equipo no alcanzó un servidor DHCP.'),
    TL('Use a password manager and a different password for every site; turn on multifactor authentication for email first.|Use um gerenciador de senhas e uma senha diferente para cada site; ative a autenticação multifator primeiro no e-mail.|Usa un gestor de contraseñas y una contraseña distinta para cada sitio; activa primero la autenticación multifactor en el correo.'),
    TL('Follow the 3-2-1 backup rule: 3 copies, on 2 types of media, with 1 copy off site.|Siga a regra de backup 3-2-1: 3 cópias, em 2 tipos de mídia, com 1 cópia fora do local.|Sigue la regla de copia 3-2-1: 3 copias, en 2 tipos de soporte, con 1 copia fuera del sitio.'),
    TL('A backup you have never restored is only a hope. Test a restore regularly.|Um backup que você nunca restaurou é só uma esperança. Teste a restauração com regularidade.|Una copia que nunca has restaurado es solo una esperanza. Prueba la restauración con regularidad.'),
    TL('Hover over a link before you click it: the real address appears at the bottom of the browser.|Passe o mouse sobre um link antes de clicar: o endereço real aparece no canto do navegador.|Pasa el ratón sobre un enlace antes de hacer clic: la dirección real aparece en la esquina del navegador.'),
    TL('In Windows, Win + X opens a menu with Device Manager, Disk Management and the terminal.|No Windows, Win + X abre um menu com o Gerenciador de Dispositivos, o Gerenciamento de Disco e o terminal.|En Windows, Win + X abre un menú con el Administrador de dispositivos, la Administración de discos y el terminal.'),
    TL('In Linux, man followed by a command opens its manual; press q to quit.|No Linux, man seguido de um comando abre o manual dele; pressione q para sair.|En Linux, man seguido de un comando abre su manual; pulsa q para salir.'),
    TL('Explain the problem back to the user in your own words before you start: it often reveals a misunderstanding.|Repita o problema para o usuário com suas palavras antes de começar: isso costuma revelar um mal-entendido.|Repite el problema al usuario con tus palabras antes de empezar: suele revelar un malentendido.'),
    TL('Most network problems live in the lower layers: check the cable, the light and the IP address before the application.|A maioria dos problemas de rede está nas camadas de baixo: confira o cabo, a luz e o IP antes da aplicação.|La mayoría de los problemas de red están en las capas bajas: revisa el cable, la luz y la IP antes de la aplicación.'),
    TL('Least privilege: give each account only the access it needs, and remove it when it is no longer needed.|Menor privilégio: dê a cada conta só o acesso de que ela precisa, e remova quando não for mais necessário.|Mínimo privilegio: da a cada cuenta solo el acceso que necesita, y quítalo cuando ya no haga falta.'),
    TL('When a disk is almost full, look for large log, download and temporary folders before deleting anything important.|Quando um disco está quase cheio, procure pastas grandes de logs, downloads e temporários antes de apagar algo importante.|Cuando un disco está casi lleno, busca carpetas grandes de registros, descargas y temporales antes de borrar algo importante.'),
    TL('Keep a personal knowledge base: every problem you solve and how. Future you will thank you.|Mantenha uma base de conhecimento pessoal: cada problema que você resolve e como. O seu eu do futuro agradece.|Mantén una base de conocimiento personal: cada problema que resuelves y cómo. Tu yo del futuro te lo agradecerá.'),
    TL('Update software promptly: most attacks use weaknesses that already have a fix.|Atualize os programas logo: a maioria dos ataques usa falhas que já têm correção.|Actualiza el software pronto: la mayoría de los ataques usan fallos que ya tienen corrección.'),
    TL('Ten minutes a day beats two hours once a week: spaced practice is how memory works.|Dez minutos por dia valem mais do que duas horas uma vez por semana: a prática espaçada é como a memória funciona.|Diez minutos al día valen más que dos horas una vez a la semana: la práctica espaciada es como funciona la memoria.'),
    TL('Before changing a production system, write the backout plan: how you will undo it if it fails.|Antes de mudar um sistema em produção, escreva o plano de retorno: como desfazer se der errado.|Antes de cambiar un sistema en producción, escribe el plan de marcha atrás: cómo deshacerlo si falla.'),
    TL('DNS is a common suspect: if a site works by IP address but not by name, check name resolution.|O DNS é um suspeito comum: se um site funciona pelo IP mas não pelo nome, verifique a resolução de nomes.|El DNS es un sospechoso habitual: si un sitio funciona por IP pero no por nombre, revisa la resolución de nombres.'),
    TL('Lock your screen every time you leave your desk: Win + L on Windows, Control + Command + Q on a Mac.|Bloqueie a tela sempre que sair da mesa: Win + L no Windows, Control + Command + Q no Mac.|Bloquea la pantalla cada vez que te levantes: Win + L en Windows, Control + Command + Q en Mac.'),
    TL('Good tickets have three parts: what the user sees, what you checked, and what you did. Write them as you go.|Bons chamados têm três partes: o que o usuário vê, o que você verificou e o que você fez. Escreva enquanto trabalha.|Los buenos tickets tienen tres partes: lo que ve el usuario, lo que comprobaste y lo que hiciste. Escríbelos sobre la marcha.'),
  ];
  const lsGet = (k, d) => { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } };
  const dayKey = () => new Date().toISOString().slice(0, 10);

  function today($app, A) {
    const t = A.t, esc = A.esc, S = A.S, lang = S.lang || 'en';
    // ---- continue: the most recent lesson / chapter / lab, plus the most recent book in the reader
    const items = [];
    const L = S.last;
    try {
      if (L && L.h) {
        if (L.k === 'm') { const x = A.findMod(L.id); if (x) items.push({ at: L.at || 0, h: L.h, ic: 'play', kind: t(T.lesson), title: t(x.m.title) }); }
        else if (L.k === 'u') { const v = (V11.VOLLIST || []).find(z => z.v === L.vol); if (v) items.push({ at: L.at || 0, h: L.h, ic: 'bookOpen', kind: `${t(v.l)} · ${t(T.chapter)} ${L.n}`, title: t(v.titles[L.n - 1]) }); }
        else if (L.k === 'l') { const lb = V9.LABS && V9.LABS[L.id]; if (lb) items.push({ at: L.at || 0, h: L.h, ic: 'lab', kind: t(T.lab), title: t(lb.t) }); }
      }
    } catch (e) {}
    ['vol1', 'vol2', 'vol3', 'vol4', 'vol5', 'vol6', 'vol7', 'all'].forEach(b => {
      const p = lsGet(`tq-rd-${b}-${lang}`, null); if (!p || !p.at || !(p.i > 2)) return;
      const vi = b === 'all' ? -1 : +b.slice(3) - 1; const v = vi >= 0 && (V11.VOLLIST || [])[vi];
      items.push({ at: p.at, h: 'read-' + b, ic: 'book', kind: `${t(T.book)} · ${b === 'all' ? t(TL('Complete Edition|Edição Completa|Edición Completa')) : (v ? t(v.l) : b)}`, title: p.label || t(TL('Continue reading|Continuar lendo|Seguir leyendo')) });
    });
    items.sort((a, b) => b.at - a.at);
    const cont = items.slice(0, 3);
    // ---- the plan
    // follow the learner's path (their goal from the welcome questions, or a chosen pathway), like the classic Continue button
    let nx = null; try { nx = V9.pathMods ? V9.pathMods(A).find(x => !A.isDone(x.m.id)) || null : null; } catch (e) {} if (!nx) nx = A.nextMod();
    let due = 0; try { due = V9.revDue ? V9.revDue(A).length : 0; } catch (e) {}
    const labIds = Object.keys(V9.LABS || {}); S.lab = S.lab || {};
    const nextLab = labIds.find(id => !S.lab[id]) || labIds[new Date().getDate() % Math.max(1, labIds.length)];
    const pd = (S.plan && S.plan.d === dayKey()) ? S.plan : { d: dayKey() };
    const cards = Math.min(10, due);
    const mins = (nx ? (nx.m.min || 10) : 5) + Math.max(5, Math.round((cards || 10) * 0.5)) + 6;
    const step = (k, ic, title, sub, go) => `<button class="td-step ${pd[k] ? 'done' : ''}" data-step="${k}" data-to="${esc(go)}"><span class="td-sic">${pd[k] ? UIC('check', 20) : UIC(ic, 20)}</span><span class="td-stx"><b>${title}</b><small>${sub}</small></span><span aria-hidden="true">→</span></button>`;
    // ---- progress
    const lv = GAME.levelOf(S.xp); const need = GAME.need || (x => x * 100); const a = need(lv), b2 = need(lv + 1); const lvPct = Math.max(0, Math.min(100, Math.round((S.xp - a) / Math.max(1, b2 - a) * 100)));
    const st = A.streakNow ? A.streakNow() : 0;
    const ex = (S.exams || []).slice(); const lastC = ex.length ? ex[ex.length - 1].c : 'c1'; const CM = window.CERTMAP || {};
    const mine = ex.filter(e => e.c === lastC).slice(-3); let ready = mine.length ? Math.round(mine.reduce((s, e) => s + e.r / Math.max(1, e.n), 0) / mine.length * 100) : null; try { if (window.V19 && CM[lastC]) ready = V19.readiness(A, lastC).pct; } catch (e) {}
    const exName = CM[lastC] ? CM[lastC].name : 'CompTIA A+ Core 1';
    let mast = 0; try { mast = V9.revPct ? V9.revPct(A) : 0; } catch (e) {}
    // ---- news and tip
    const fresh = NEWS.filter(n => (Date.now() - Date.parse(n.d)) / 864e5 <= 14);
    const doy = Math.floor((Date.now() - Date.parse(new Date().getFullYear() + '-01-01')) / 864e5); const tip = TIPS[doy % TIPS.length];

    if (TQX.on('home')) {
      const main = cont[0] || (nx ? { h: 'm-' + nx.m.id, ic: 'play', kind: `${t(T.lesson)} · ${nx.m.min || 15} ${t(T.min)}`, title: t(nx.m.title) } : { h: 'final', ic: 'flag', kind: '', title: t(T.allLessons) });
      const doneN = A.MODS.filter(x => A.isDone(x.m.id)).length;
      const H = { cont: TL('Continue|Continuar|Continuar'), also: TL('Also open|Também em andamento|También en curso'), today: TL("Today's plan|Plano de hoje|Plan de hoy"), pers: TL('Make a plan for me|Montar um plano para mim|Crear un plan para mí'), persD: TL('3 quick questions|3 perguntas rápidas|3 preguntas rápidas'), lessons: TL('lessons|lições|lecciones'), more: TL('News and tip of the day|Novidades e dica do dia|Novedades y consejo del día') };
      $app.innerHTML = `<div class="wrap today t2">
        <h1>${S.name ? `${t(T.hi)}, ${esc(S.name)}` : t(T.welcome)}</h1>
        <button class="t2-main" data-go="${esc(main.h)}"><span class="t2-kind">${esc(main.kind)}</span><b>${esc(main.title)}</b><span class="t2-go">${UIC('play', 20)} ${t(cont.length || doneN ? H.cont : TL('Start|Começar|Empezar'))}</span></button>
        ${cont.length > 1 ? `<section><h2>${t(H.also)}</h2><div class="t2-list">${cont.slice(1).map(c => `<button data-go="${esc(c.h)}">${UIC(c.ic, 20)}<span><b>${esc(c.title)}</b><small>${esc(c.kind)}</small></span><span aria-hidden="true">→</span></button>`).join('')}</div></section>` : ''}
        ${S.onb && !S.onb.skipped ? '' : `<button class="t2-pers">${UIC('target', 20)}<span><b>${t(H.pers)}</b><small>${t(H.persD)}</small></span><span aria-hidden="true">→</span></button>`}
        <div class="dq-slot"></div>
        <section><h2>${t(H.today)} <small>${t(T.about)} ${Math.round(mins / 5) * 5} ${t(T.min)}</small></h2><div class="td-plan">
          ${step('l', 'bookOpen', t(T.pLesson), nx ? esc(t(nx.m.title)) : t(T.allLessons), nx ? 'm-' + nx.m.id : 'final')}
          ${step('r', 'brain', cards ? `${cards} ${t(T.pCards)}` : `10 ${t(T.pCards)}`, cards ? '' : t(T.noCards), cards ? 'review' : 'mistakes')}
          ${step('b', 'lab', t(T.pLab), nextLab && V9.LABS[nextLab] ? esc(t(V9.LABS[nextLab].t)) : t(T.allLabs), nextLab ? 'lab-' + nextLab : 'lab')}</div></section>
        <button class="t2-prog" data-go="trophies" aria-label="${esc(t(T.you))}"><span><b>${t(T.level)} ${lv}</b><span class="td-bar"><i style="width:${lvPct}%"></i></span></span><span><b data-n="${doneN}" data-t="/${A.MODS.length}">${doneN}/${A.MODS.length}</b><small>${t(H.lessons)}</small></span><span><b data-n="${st}">${st}</b><small>${t(T.streak)}</small></span></button>
        <details class="t2-more"><summary>${t(H.more)}</summary>${fresh.length ? `<ul class="td-news">${fresh.map(n => `<li><button data-go="${n.go}"><span>${t(n.t)}</span><span aria-hidden="true">→</span></button></li>`).join('')}</ul>` : ''}<p><b>${t(T.tip)}:</b> ${t(tip)}</p></details></div>`;
      const pb = $app.querySelector('.t2-pers'); if (pb) pb.onclick = () => A.onboard();
      $app.querySelectorAll('.td-step').forEach(b => b.onclick = () => { S.plan = pd; pd[b.dataset.step] = 1; A.save(); A.go(b.dataset.to); });
      A.bindGo($app); V20.daily($app.querySelector('.dq-slot'), A); V20.count($app); return;
    }
    $app.innerHTML = `<div class="wrap today">
      <section class="td-hero"><div class="td-hi"><h1>${S.name ? `${t(T.hi)}, ${esc(S.name)}` : t(T.welcome)}</h1><p class="lead">${t(T.sub)}</p></div>
        <button class="td-me" data-go="trophies" aria-label="${esc(t(T.trophies))}">${GAME.playerChip ? GAME.playerChip(A) : ''}</button></section>
      <section class="td-sec"><h2>${UIC('play', 20)} ${t(T.cont)}</h2>${cont.length ? `<div class="td-cont">${cont.map((c, i) => `<button class="td-c ${i === 0 ? 'main' : ''}" data-go="${esc(c.h)}"><span class="td-cic">${UIC(c.ic, i === 0 ? 26 : 20)}</span><span class="td-ctx"><small>${esc(c.kind)}</small><b>${esc(c.title)}</b></span><span aria-hidden="true">→</span></button>`).join('')}</div>` : `<p class="muted">${t(T.nothing)}</p>`}</section>
      <section class="td-sec"><h2>${UIC('target', 20)} ${t(T.plan)} <small>· ${t(T.about)} ${Math.round(mins / 5) * 5} ${t(T.min)}</small></h2><div class="td-plan">
        ${step('l', 'bookOpen', t(T.pLesson), nx ? esc(t(nx.m.title)) : t(T.allLessons), nx ? 'm-' + nx.m.id : 'final')}
        ${step('r', 'brain', cards ? `${cards} ${t(T.pCards)}` : `10 ${t(T.pCards)}`, cards ? esc(t(TL('Spaced review of what you learned|Revisão espaçada do que você aprendeu|Repaso espaciado de lo que aprendiste'))) : t(T.noCards), cards ? 'review' : 'mistakes')}
        ${step('b', 'lab', t(T.pLab), nextLab && V9.LABS[nextLab] ? esc(t(V9.LABS[nextLab].t)) : t(T.allLabs), nextLab ? 'lab-' + nextLab : 'lab')}
      </div></section>
      <section class="td-sec"><h2>${UIC('trophy', 20)} ${t(T.you)}</h2><div class="td-stats">
        <button class="td-st" data-go="trophies"><span class="td-big">${UIC('flame', 22)} ${st}</span><small>${t(T.streak)}</small></button>
        <button class="td-st" data-go="trophies"><span class="td-big">${t(T.level)} ${lv}</span><span class="td-bar"><i style="width:${lvPct}%"></i></span><small>${Math.max(0, b2 - S.xp)} ${t(T.xp)}</small></button>
        <button class="td-st td-ready" data-go="ready"><small>${t(T.ready)} · ${esc(exName)}</small>${ready === null ? `<span class="td-big">—</span><small>${t(T.readyNone)}</small>` : `<span class="td-big">${ready}%</span><span class="td-bar ${ready >= 80 ? 'ok' : ''}"><i style="width:${ready}%"></i></span><small>${t(T.readyHow)}</small>`}<small>${mast}% ${t(T.mastered)}</small></button>
      </div></section>
      <section class="td-sec"><h2>${UIC('spark', 20)} ${t(T.go)}</h2><div class="td-short">
        ${[['library', 'book', '#B45309', T.lib, T.libD], ['lab', 'lab', '#0D9488', T.labs, T.labsD], ['coverage', 'quiz', '#4F46E5', T.exams, T.examsD], ['learn', 'bookOpen', '#2563EB', T.learn, T.learnD]].map(([g, ic, c, a1, d]) => `<button class="td-sc" data-go="${g}" style="--c:${c}"><span class="td-scic">${UIC(ic, 22)}</span><b>${t(a1)}</b><small>${t(d)}</small></button>`).join('')}
      </div></section>
      ${fresh.length ? `<section class="td-sec"><h2>${UIC('rocket', 20)} ${t(T.news)}</h2><ul class="td-news">${fresh.map(n => `<li><button data-go="${n.go}"><span>${t(n.t)}</span><span aria-hidden="true">→</span></button></li>`).join('')}</ul></section>` : ''}
      <section class="td-sec td-tip"><h2>${UIC('spark', 20)} ${t(T.tip)}</h2><p>${t(tip)}</p></section>
    </div>`;
    $app.querySelectorAll('.td-step').forEach(b => b.onclick = () => { const S2 = A.S; S2.plan = (S2.plan && S2.plan.d === dayKey()) ? S2.plan : { d: dayKey() }; S2.plan[b.dataset.step] = 1; A.save(); A.go(b.dataset.to); });
    A.bindGo($app);
  }
  window.V16 = { today, NEWS, TIPS };
})();
