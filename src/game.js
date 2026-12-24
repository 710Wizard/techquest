/* TechQuest game layer: player levels & ranks, avatars, badges, start screen, Arcade, Trophy room, phone bottom menu */
(function () {
  const G = {
    start: ["Get started", "Começar", "Empezar"], cont: ["Continue", "Continuar", "Continuar"], welcome: ["Welcome back", "Bem-vindo de volta", "Bienvenido de nuevo"],
    tagline: ["Hands-on IT training: hardware, networks, security, cloud and code. Free, offline and ready for your first tech job.", "Treinamento prático de TI: hardware, redes, segurança, nuvem e código. Grátis, offline e pronto para o seu primeiro emprego em tecnologia.", "Formación práctica en TI: hardware, redes, seguridad, nube y código. Gratis, sin conexión y lista para tu primer trabajo en tecnología."], learner: ["Learner", "Estudante", "Estudiante"], color: ["Color", "Cor", "Color"],
    pick: ["Profile color", "Cor do perfil", "Color del perfil"], avH: ["Avatar", "Avatar", "Avatar"], avInit: ["Initials", "Iniciais", "Iniciales"], avFun: ["Fun", "Divertidos", "Divertidos"], avPro: ["Serious", "Sérios", "Serios"], skin: ["Skin tone", "Tom de pele", "Tono de piel"], tapColor: ["Tap your avatar to change its color", "Toque no avatar para mudar a cor", "Toca tu avatar para cambiar su color"], yourName: ["Your name", "Seu nome", "Tu nombre"], sfx: ["Sound effects", "Efeitos sonoros", "Efectos de sonido"], music: ["Music", "Música", "Música"],
    level: ["Level", "Nível", "Nivel"], lvShort: ["Lv", "Nv", "Nv"], toNext: ["XP to next level", "XP para o próximo nível", "XP para el siguiente nivel"],
    lvUp: ["Level up", "Novo nível", "Nuevo nivel"], youAre: ["New rank", "Novo cargo", "Nuevo rango"], keep: ["Keep going", "Continue", "Sigue así"], awesome: ["Continue", "Continuar", "Continuar"],
    newBadge: ["Achievement unlocked", "Conquista desbloqueada", "Logro desbloqueado"], arcade: ["Arcade", "Fliperama", "Arcade"], trophies: ["Progress", "Progresso", "Progreso"], home: ["Home", "Início", "Inicio"], certs: ["Certs", "Provas", "Exámenes"], battle: ["Battle", "Batalha", "Batalla"],
    arcadeT: ["Arcade", "Fliperama", "Arcade"], arcadeIntro: ["Quick skill drills. Each game trains one real tech skill against the clock. Your first clear earns +10 XP.", "Treinos rápidos de habilidade. Cada jogo treina uma habilidade real contra o relógio. A primeira vitória vale +10 XP.", "Prácticas rápidas de habilidad. Cada juego entrena una habilidad real contra el reloj. Tu primera victoria da +10 XP."],
    play: ["Play", "Jogar", "Jugar"], again: ["↻ Play again", "↻ Jogar de novo", "↻ Jugar otra vez"], back: ["← Arcade", "← Fliperama", "← Arcade"], cleared: ["Cleared", "Concluído", "Superado"], learnMore: ["📖 Learn the lesson behind it", "📖 Ver a lição por trás", "📖 Ver la lección detrás"],
    trophT: ["Your progress", "Seu progresso", "Tu progreso"], badges: ["Achievements", "Conquistas", "Logros"], locked: ["Locked", "Bloqueada", "Bloqueada"], stats: ["Your stats", "Suas estatísticas", "Tus estadísticas"],
    sMods: ["lessons completed", "lições concluídas", "lecciones completadas"], sTries: ["hands-on tasks", "tarefas práticas", "tareas prácticas"], sVids: ["videos watched", "vídeos vistos", "videos vistos"], sGames: ["arcade wins", "vitórias no fliperama", "victorias en arcade"], sStreak: ["day streak", "dias seguidos", "días seguidos"],
    soundHelp: ["🔇 No sound? Turn your device volume up and make sure the silent switch is off. In some app previews sound is blocked: open TechQuest in its own browser tab or install it.", "🔇 Sem som? Aumente o volume e confira se o modo silencioso está desligado. Em algumas pré-visualizações o som é bloqueado: abra o TechQuest numa aba própria ou instale.", "🔇 ¿Sin sonido? Sube el volumen y revisa que el modo silencio esté apagado. En algunas vistas previas el sonido está bloqueado: abre TechQuest en su propia pestaña o instálalo."],
    testSnd: ["🔊 Test sound", "🔊 Testar som", "🔊 Probar sonido"],
  };
  const AVATARS = UIC.avKeys; // Beta v1.2: profile colors with initials instead of cartoon animals
  const RANKS = [[1, 'star', ["Trainee", "Trainee", "Aprendiz"]], [3, 'headset', ["Help Desk Tier 1", "Suporte Nível 1", "Soporte Nivel 1"]], [5, 'cpu', ["Technician", "Técnico", "Técnico"]], [7, 'network', ["Specialist", "Especialista", "Especialista"]], [9, 'gear', ["Administrator", "Administrador", "Administrador"]], [11, 'code', ["Engineer", "Engenheiro", "Ingeniero"]], [13, 'award', ["Architect", "Arquiteto", "Arquitecto"]]];
  const need = n => 25 * n * (n - 1);
  const levelOf = xp => { let n = 1; while (xp >= need(n + 1)) n++; return n; };
  const rankOf = lv => RANKS.filter(r => lv >= r[0]).pop();

  // ---------- Badges
  const B = (id, icon, name, desc, test) => ({ id, icon, name, desc, test });
  const GAME_IC = ic => /^sec:/.test(ic) ? UIC.sec(ic.slice(4), 26) : UIC.has(ic) ? UIC(ic, 26) : ic;
  const SEC_NAMES = { hardware: ["Hardware specialist", "Especialista em hardware", "Especialista en hardware"], os: ["Operating systems specialist", "Especialista em sistemas", "Especialista en sistemas"], storage: ["Storage & data specialist", "Especialista em armazenamento", "Especialista en almacenamiento"], network: ["Network specialist", "Especialista em redes", "Especialista en redes"], security: ["Security specialist", "Especialista em segurança", "Especialista en seguridad"], cloud: ["Cloud specialist", "Especialista em nuvem", "Especialista en nube"], ai: ["AI practitioner", "Profissional de IA", "Profesional de IA"], crypto: ["Blockchain basics", "Fundamentos de blockchain", "Fundamentos de blockchain"], coding: ["Scripting & code", "Scripts e código", "Scripts y código"], helpdesk: ["IT support pro", "Profissional de suporte", "Profesional de soporte"], career: ["Career ready", "Pronto para o mercado", "Listo para el trabajo"] };
  function badges(A) {
    const list = [
      B('first', 'rocket', ["First lesson", "Primeira lição", "Primera lección"], ["Finish your first module", "Termine seu primeiro módulo", "Termina tu primer módulo"], s => s.mods >= 1),
      B('five', 'star', ["Five down", "Cinco concluídas", "Cinco completadas"], ["Finish 5 modules", "Termine 5 módulos", "Termina 5 módulos"], s => s.mods >= 5),
      B('half', 'chart', ["Halfway there", "Metade do caminho", "A mitad de camino"], ["Finish half the course", "Termine metade do curso", "Termina la mitad del curso"], s => s.mods >= Math.ceil(s.total / 2)),
      B('grad', 'award', ["Program complete", "Programa concluído", "Programa completo"], ["Finish every module", "Termine todos os módulos", "Termina todos los módulos"], s => s.mods >= s.total),
      B('try1', 'lab', ["Hands-on", "Mão na massa", "Manos a la obra"], ["Finish your first hands-on task", "Conclua sua primeira tarefa prática", "Termina tu primera tarea práctica"], s => s.tries >= 1),
      B('try10', 'gear', ["Practitioner", "Praticante", "Practicante"], ["Finish 10 hands-on tasks", "Conclua 10 tarefas práticas", "Termina 10 tareas prácticas"], s => s.tries >= 10),
      B('tryall', 'cpu', ["Hands-on expert", "Especialista prático", "Experto práctico"], ["Finish every hands-on task", "Conclua todas as tarefas práticas", "Termina todas las tareas prácticas"], s => s.tries >= s.totalTries),
      B('vid', 'play', ["Visual learner", "Aprendiz visual", "Aprendiz visual"], ["Watch 10 videos", "Assista a 10 vídeos", "Mira 10 videos"], s => s.vids >= 10),
      B('perfect', 'target', ["Perfect score", "Nota máxima", "Puntaje perfecto"], ["Get every quiz question right", "Acerte todas as perguntas de um quiz", "Acierta todas las preguntas de un quiz"], s => s.perfect >= 1),
      B('streak3', 'flame', ["Three-day streak", "Três dias seguidos", "Tres días seguidos"], ["Learn 3 days in a row", "Aprenda 3 dias seguidos", "Aprende 3 días seguidos"], s => s.streak >= 3),
      B('arc3', 'arcade', ["Quick thinker", "Raciocínio rápido", "Mente rápida"], ["Win 3 arcade games", "Vença 3 jogos do fliperama", "Gana 3 juegos del arcade"], s => s.games >= 3),
      B('arcall', 'trophy', ["Arcade champion", "Campeão do fliperama", "Campeón del arcade"], ["Win every arcade game", "Vença todos os jogos", "Gana todos los juegos"], s => s.games >= s.totalGames),
      B('final', 'flag', ["Final Challenge passed", "Desafio Final aprovado", "Desafío Final aprobado"], ["Pass the Final Challenge", "Passe no Desafio Final", "Aprueba el Desafío Final"], s => s.final),
      B('poly', 'chat', ["Bilingual", "Bilíngue", "Bilingüe"], ["Use TechQuest in 2 languages", "Use o TechQuest em 2 idiomas", "Usa TechQuest en 2 idiomas"], s => s.langs >= 2),
    ];
    A.SECS.forEach(sec => list.push(B('sec-' + sec.id, 'sec:' + sec.id, SEC_NAMES[sec.id] || sec.title, [`${A.t(["Finish", "Termine", "Termina"])}: ${A.t(sec.title)}`, `${A.t(["Finish", "Termine", "Termina"])}: ${A.t(sec.title)}`, `${A.t(["Finish", "Termine", "Termina"])}: ${A.t(sec.title)}`], s => s.secs[sec.id])));
    return list;
  }
  function stats(A) {
    const S = A.S; const totalTries = A.MODS.reduce((n, x) => n + x.m.lesson.filter(c => c.try).length, 0);
    const perfect = A.MODS.filter(x => { const d = S.done[x.m.id]; return d && d.best >= x.m.quiz.length + (x.m.tq ? x.m.tq.length : 0); }).length;
    const secs = {}; A.SECS.forEach(s => { secs[s.id] = s.modules.every(m => A.isDone(m.id)); });
    return { mods: A.MODS.filter(x => A.isDone(x.m.id)).length, total: A.MODS.length, tries: Object.keys(S.acts).filter(k => k.includes(':try')).length, totalTries, vids: Object.keys(S.watched || {}).length, perfect, streak: (S.streak && S.streak.n) || 0, games: Object.keys(S.arcade || {}).length, totalGames: GAMES.filter(g => g.mod).length, final: !!(S.final && S.final.passed), langs: Object.keys(S.langs || {}).length, secs };
  }
  function check(A) {
    const S = A.S; S.badges = S.badges || {}; const st = stats(A); const got = [];
    badges(A).forEach(b => { if (!S.badges[b.id] && b.test(st)) { S.badges[b.id] = new Date().toISOString().slice(0, 10); got.push(b); } });
    if (got.length) { A.save(); got.forEach((b, i) => setTimeout(() => popBadge(A, b), 400 + i * 1600)); }
    return got;
  }
  function popBadge(A, b) {
    const d = document.createElement('div'); d.className = 'badgepop'; d.setAttribute('role', 'status');
    d.innerHTML = `<span class="bp-ic">${GAME_IC(b.icon)}</span><span><small>${A.t(G.newBadge)}</small><b>${A.esc(A.t(b.name))}</b></span>`;
    document.body.appendChild(d); A.play('badge'); setTimeout(() => d.classList.add('out'), 2600); setTimeout(() => d.remove(), 3200);
  }
  function levelUp(A, lv) {
    const r = rankOf(lv); A.play('levelup'); A.confetti(140);
    const d = document.createElement('div'); d.className = 'lvup'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', A.t(G.lvUp));
    d.innerHTML = `<div class="lvup-card"><div class="lvup-burst">${UIC.avatar(A.S.avatar, A.S.name, 76)}</div><h2>${A.t(G.lvUp)}</h2><div class="lvup-n">${A.t(G.level)} ${lv}</div><p>${A.t(G.youAre)}: <b>${r[1]} ${A.t(r[2])}</b></p><button class="btn lvup-ok">${A.t(G.awesome)}</button></div>`;
    document.body.appendChild(d); const ok = d.querySelector('.lvup-ok'); ok.focus(); let shut = false; const close = () => { if (shut) return; shut = true; d.classList.add('out'); setTimeout(() => d.remove(), 300); };
    ok.onclick = close; d.onclick = close; setTimeout(close, window.__TQFAST ? 150 : 4500);
  }
  function playerChip(A) {
    const S = A.S; const lv = levelOf(S.xp), r = rankOf(lv); const a = need(lv), b = need(lv + 1); const pct = Math.round((S.xp - a) / (b - a) * 100);
    return `<button class="pchip" data-go="trophies" aria-label="${A.t(G.level)} ${lv}, ${A.esc(A.t(r[2]))}, ${S.xp} XP"><span class="pc-av">${UIC.avatar(S.avatar, S.name, 30)}</span><span class="pc-txt"><b>${A.t(G.lvShort)} ${lv}</b><span class="pc-bar"><i style="width:${pct}%"></i></span></span></button>`;
  }
  function playerCard(A) {
    const S = A.S; const lv = levelOf(S.xp), r = rankOf(lv); const a = need(lv), b = need(lv + 1); const pct = Math.round((S.xp - a) / (b - a) * 100);
    return `<div class="pcard"><div class="pcard-av">${UIC.avatar(S.avatar, S.name, 56)}</div><div class="pcard-main"><div class="pcard-name">${A.esc(S.name || A.t(G.learner))}</div><div class="pcard-rank">${UIC(r[1], 16)} ${A.t(r[2])} · ${A.t(G.level)} ${lv}</div><div class="progress pcard-bar"><i style="width:${pct}%"></i></div><small>${UIC('star', 14)} ${S.xp} XP · ${b - S.xp} ${A.t(G.toNext)}</small></div></div>`;
  }

  // ---------- Start screen (also unlocks sound on phones and tablets)
  // Cover screen (logo, tap to start) -> chooser (App, Book, Lab). force = reopened from the home screen.
  const CH = {
    tap: ["Tap anywhere to start", "Toque em qualquer lugar para começar", "Toca en cualquier lugar para empezar"],
    pickWhere: ["Where do you want to go?", "Para onde você quer ir?", "¿Adónde quieres ir?"],
    app: ["TechQuest App", "App TechQuest", "App TechQuest"], appD: ["Lessons, labs, games and practice exams.", "Lições, laboratórios, jogos e simulados.", "Lecciones, laboratorios, juegos y simulacros."],
    book: ["TechQuest Library", "Biblioteca TechQuest", "Biblioteca TechQuest"], bookD: ["IT books to read and listen to, from support to architecture.", "Livros de TI para ler e ouvir, do suporte à arquitetura.", "Libros de TI para leer y escuchar, del soporte a la arquitectura."],
    lab: ["TechQuest Lab", "Laboratório TechQuest", "Laboratorio TechQuest"], labD: ["Practice code, Linux, Windows and security.", "Pratique código, Linux, Windows e segurança.", "Practica código, Linux, Windows y seguridad."],
  };
  const TQL = x => x;
  function splash(A, onGo, force) {
    if (window.__TQ_NOSPLASH && !force) return;
    if (!force) try { if (sessionStorage.getItem('tq-splash')) return; } catch (e) {}
    if (document.querySelector('.splash:not(#boot)')) return;
    const S = A.S; const back = !!(S.name || S.xp);
    const d = document.createElement('div'); d.className = 'splash'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'TechQuest');
    let stage = force ? (back ? 'where' : 'profile') : 'cover';
    const draw = () => {
      if (stage === 'cover') {
        d.innerHTML = `<button class="sp-cover" aria-label="TechQuest: ${A.esc(A.t(CH.tap))}"><span class="sp-cbot">${UIC.logo(132)}</span><span class="sp-title sp-ctitle">TechQuest</span><span class="sp-ctag">${A.esc(A.t(G.tagline))}</span>${back ? `<span class="sp-wb">${A.t(G.welcome)}${S.name ? ', <b>' + A.esc(S.name) + '</b>' : ''}!</span>` : ''}<span class="sp-tap">${A.esc(A.t(CH.tap))}</span></button><div class="sp-clangs" role="group" aria-label="Language · Idioma"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>${['en', 'pt', 'es'].map(l => `<button type="button" data-cl="${l}" class="${S.lang === l ? 'on' : ''}" aria-pressed="${S.lang === l}" lang="${l}">${{ en: 'English', pt: 'Português', es: 'Español' }[l]}</button>`).join('')}</div>`;
        d.querySelectorAll('[data-cl]').forEach(b => b.onclick = e => { e.stopPropagation(); S.lang = b.dataset.cl; A.setLang(b.dataset.cl); A.save(); draw(); });
        d.querySelector('.sp-cover').onclick = () => { if (TQX.on('start')) { FX.unlock(); if (!S.avatar) S.avatar = 'a1'; A.save(); FX.setSound(S.sound); A.play('boot'); FX.music(!!S.music); try { sessionStorage.setItem('tq-splash', '1'); } catch (e) {} d.classList.add('out'); setTimeout(() => d.remove(), 450); onGo && onGo(); return; } FX.unlock(); A.play('click'); stage = back ? 'where' : 'profile'; draw(); const f = d.querySelector('.sp-name') || d.querySelector('.sp-go'); if (f) f.focus(); };
        return;
      }
      const nextB = TQL(['Next', 'Próximo', 'Siguiente']), backB = TQL(['Back', 'Voltar', 'Atrás']), editB = TQL(['Edit profile', 'Editar perfil', 'Editar perfil']);
      const head = `<div class="sp-bot">${UIC.logo(72)}</div><h1 class="sp-title">TechQuest</h1>`;
      if (stage === 'profile') {
        d.innerHTML = `<div class="sp-card sp-step">${head}<p class="sp-steps"><span class="on"></span><span></span></p>
          ${avPicker(A)}
          <div class="sp-sec"><label for="sp-name"><b>${A.t(G.yourName)}</b></label><input id="sp-name" class="sp-name" maxlength="30" value="${A.esc(S.name || '')}" autocomplete="off" placeholder="${A.esc(A.t(['Your first name (optional)', 'Seu primeiro nome (opcional)', 'Tu nombre (opcional)']))}"></div>
          <div class="sp-row"><div class="sp-langs">${['en', 'pt', 'es'].map(l => `<button type="button" data-l="${l}" class="${S.lang === l ? 'on' : ''}" aria-pressed="${S.lang === l}">${l.toUpperCase()}</button>`).join('')}</div>
          <label class="sp-tg"><input type="checkbox" class="sp-sfx" ${S.sound ? 'checked' : ''}> ${A.t(G.sfx)}</label><label class="sp-tg"><input type="checkbox" class="sp-mus" ${S.music ? 'checked' : ''}> ${A.t(G.music)}</label></div>
          <button class="btn sp-next">${A.t(nextB)} →</button></div>`;
      } else {
        d.innerHTML = `<div class="sp-card sp-step">${head}${back ? `<p class="sp-wb">${A.t(G.welcome)}${S.name ? ', <b>' + A.esc(S.name) + '</b>' : ''}! · ${A.t(G.level)} ${levelOf(S.xp)}</p>` : '<p class="sp-steps"><span></span><span class="on"></span></p>'}
          <p class="sp-pick"><b>${A.esc(A.t(CH.pickWhere))}</b></p>
          <div class="sp-choose">
            <button class="sp-tile sp-go" data-dest="app" style="--c:#4F46E5">${UIC('bookOpen', 30)}<span class="sp-tt"><b>${A.esc(A.t(CH.app))}</b><small>${A.esc(A.t(CH.appD))}</small></span></button>
            <button class="sp-tile" data-dest="book" style="--c:#B45309">${UIC('book', 30)}<span class="sp-tt"><b>${A.esc(A.t(CH.book))}</b><small>${A.esc(A.t(CH.bookD))}</small></span></button>
            <button class="sp-tile" data-dest="lab" style="--c:#0D9488">${UIC('lab', 30)}<span class="sp-tt"><b>${A.esc(A.t(CH.lab))}</b><small>${A.esc(A.t(CH.labD))}</small></span></button>
          </div><p class="sp-backrow"><button type="button" class="sp-link sp-prof">${back ? A.t(editB) : '← ' + A.t(backB)}</button></p></div>`;
      }
      // keep whatever name was typed: save it on every keystroke, and before any redraw
      const keepName = () => { const nm = d.querySelector('.sp-name'); if (nm) { S.name = nm.value.trim().slice(0, 30); A.save(); } };
      const nmIn = d.querySelector('.sp-name'); if (nmIn) nmIn.oninput = keepName;
      bindAv(d, A, keepName, draw);
      d.querySelectorAll('[data-l]').forEach(b => b.onclick = () => { keepName(); S.lang = b.dataset.l; A.setLang(b.dataset.l); FX.unlock(); A.play('click'); draw(); });
      const nb = d.querySelector('.sp-next'); if (nb) nb.onclick = () => { keepName(); if (!S.avatar) S.avatar = 'a1'; A.save(); FX.unlock(); A.play('click'); stage = 'where'; draw(); const g = d.querySelector('.sp-go'); if (g) g.focus(); };
      const pb = d.querySelector('.sp-prof'); if (pb) pb.onclick = () => { A.play('click'); stage = 'profile'; draw(); };
      if (d.querySelector('.sp-sfx')) d.querySelector('.sp-sfx').onchange = e => { S.sound = e.target.checked; FX.setSound(S.sound); FX.unlock(); if (S.sound) A.play('ok'); };
      if (d.querySelector('.sp-mus')) d.querySelector('.sp-mus').onchange = e => { S.music = e.target.checked; FX.unlock(); FX.music(S.music); };
      d.querySelectorAll('.sp-tile').forEach(b => b.onclick = () => {
        const dest = b.dataset.dest;
        FX.unlock(); const nm = d.querySelector('.sp-name'); if (nm && nm.value.trim()) S.name = nm.value.trim().slice(0, 30); if (!S.avatar) S.avatar = 'a1';
        A.save(); FX.setSound(S.sound); A.play('boot'); FX.music(!!S.music);
        try { sessionStorage.setItem('tq-splash', '1'); } catch (e) {}
        // the standalone Lab is a separate page on the website; the single offline file falls back to the in-app Lab
        if (dest === 'lab' && (A.SITE || window.TQ_PREVIEW) && /^https?:/.test(location.protocol)) { location.href = 'lab/'; return; }
        d.classList.add('out'); setTimeout(() => d.remove(), 450); onGo && onGo();
        if (dest === 'book') A.go('library'); else if (dest === 'lab') A.go('lab');
      });
    };
    draw(); document.body.appendChild(d); setTimeout(() => { const g = d.querySelector('.sp-cover') || d.querySelector('.sp-go'); if (g) g.focus(); }, 50);
  }

  // ---------- Arcade
  const ARC_IC = { parts: 'server', robot: 'code', logic: 'spark', pixels: 'tag', pcb: 'cpu', board: 'cpu', dns: 'book', pkt: 'network', router: 'router', crack: 'lock', phish: 'flag', cipher: 'shield', inbox: 'chat', sql: 'database', scale: 'cloud', aidata: 'ai', facts: 'check', hash: 'chain', html: 'code', help: 'headset', time: 'clock', battle: 'swords' };
  const GAMES = [
    // Beta 1.2: line icons for the game tiles
    { id: 'robot', emo: '🤖', mod: 'cd5', type: 'robot', t: ["Robot Coder", "Robô Programador", "Robot Programador"], d: ["Guide the robot with code blocks, loops and if-statements.", "Guie o robô com blocos de código, loops e ifs.", "Guía al robot con bloques de código, bucles e if."] },
    { id: 'logic', emo: '💡', mod: 'hw1', type: 'logic', t: ["Logic Lab", "Laboratório Lógico", "Laboratorio Lógico"], d: ["Flip switches, light bulbs, build a real circuit.", "Ligue interruptores, acenda lâmpadas, monte um circuito.", "Activa interruptores, enciende bombillas, arma un circuito."] },
    { id: 'pixels', emo: '🎨', mod: 'st1', type: 'pixels', t: ["Pixel Decoder", "Decodificador de Pixels", "Decodificador de Píxeles"], d: ["Turn binary into a secret picture.", "Transforme binário numa imagem secreta.", "Convierte binario en una imagen secreta."] },
    { id: 'pcb', emo: '🛠️', mod: 'hw5', type: 'pcbuild', t: ["PC Builder", "Montador de PC", "Armador de PC"], d: ["Build a computer from parts, against the clock.", "Monte um computador peça por peça, contra o relógio.", "Arma una computadora pieza por pieza, contra reloj."] },
    { id: 'parts', emo: '🧰', mod: 'hw10', type: 'parts', t: ["PC & Server Parts Builder", "Montador de Peças de PC e Servidor", "Armador de Piezas de PC y Servidor"], d: ["Pick compatible parts for four real goals, within budget.", "Escolha peças compatíveis para quatro objetivos reais, dentro do orçamento.", "Elige piezas compatibles para cuatro objetivos reales, dentro del presupuesto."] },
    { id: 'board', emo: '🧩', mod: 'hw2', type: 'label', t: ["Motherboard Map", "Mapa da Placa-mãe", "Mapa de la Placa"], d: ["Drag every part to its place.", "Arraste cada peça para o lugar.", "Arrastra cada pieza a su lugar."] },
    { id: 'dns', emo: '📒', mod: 'net2', type: 'packet', t: ["Packet Run: DNS", "Corrida do Pacote: DNS", "Carrera del Paquete: DNS"], d: ["Find the address, then deliver around a broken link.", "Ache o endereço e entregue desviando do link quebrado.", "Encuentra la dirección y entrega esquivando el enlace roto."] },
    { id: 'pkt', emo: '📦', mod: 'net3', type: 'packet', t: ["Packet Puzzle", "Quebra-cabeça de Pacotes", "Rompecabezas de Paquetes"], d: ["Send packets across the internet and rebuild the message.", "Envie pacotes e remonte a mensagem.", "Envía paquetes y rearma el mensaje."] },
    { id: 'router', emo: '📡', mod: 'net4', type: 'flags', t: ["Router Rescue", "Resgate do Roteador", "Rescate del Router"], d: ["Find every risky router setting.", "Ache cada configuração arriscada.", "Encuentra cada ajuste riesgoso."] },
    { id: 'crack', emo: '🔐', mod: 'sec1', type: 'calc', t: ["Password Strength Lab", "Laboratório de Senhas Fortes", "Laboratorio de Contraseñas Seguras"], d: ["Build a password that would take 100+ years to crack.", "Crie uma senha que levaria 100+ anos para quebrar.", "Crea una contraseña que tardaría 100+ años en descifrarse."] },
    { id: 'phish', emo: '🎣', mod: 'sec2', type: 'flags', t: ["Phish Hunter", "Caçador de Phishing", "Cazador de Phishing"], d: ["Spot the red flags in a scam email.", "Ache os alertas num e-mail golpe.", "Encuentra las alertas en un correo estafa."] },
    { id: 'cipher', emo: '🕵️', mod: 'sec4', type: 'cipher', t: ["Code Breaker", "Decifrador", "Descifrador"], d: ["Make and crack secret codes.", "Crie e quebre códigos secretos.", "Crea y rompe códigos secretos."] },
    { id: 'inbox', emo: '📥', mod: 'sec5', type: 'inbox', t: ["Inbox Detective", "Detetive da Caixa de Entrada", "Detective del Correo"], d: ["Sort safe mail, spam and phishing.", "Separe e-mails seguros, spam e phishing.", "Clasifica correo seguro, spam y phishing."] },
    { id: 'sql', emo: '🗄️', mod: 'st4', type: 'query', t: ["SQL Detective", "Detetive SQL", "Detective SQL"], d: ["Ask a database questions to solve cases.", "Faça perguntas a um banco de dados.", "Hazle preguntas a una base de datos."] },
    { id: 'scale', emo: '☁️', mod: 'cl1', type: 'calc', t: ["Cloud Scaler", "Escalador de Nuvem", "Escalador de Nube"], d: ["Keep the site up on sale day without wasting money.", "Mantenha o site no ar na promoção sem desperdiçar.", "Mantén el sitio en el día de ofertas sin desperdiciar."] },
    { id: 'aidata', emo: '🧹', mod: 'ai2', type: 'flags', t: ["Data Cleaner", "Limpador de Dados", "Limpiador de Datos"], d: ["Fix bad training data for an AI.", "Conserte dados ruins de treino de IA.", "Arregla datos malos de entrenamiento de IA."] },
    { id: 'facts', emo: '🤥', mod: 'ai3', type: 'flags', t: ["AI Fact Check", "Checagem de Fatos da IA", "Verificación de Datos de IA"], d: ["Catch the AI's made-up facts.", "Pegue os fatos inventados pela IA.", "Atrapa los datos inventados por la IA."] },
    { id: 'hash', emo: '⛓️', mod: 'cr1', type: 'type', t: ["Hash Check", "Verificação de Hash", "Verificación de Hash"], d: ["Compute hashes and catch a blockchain cheater.", "Calcule hashes e pegue um trapaceiro.", "Calcula hashes y atrapa a un tramposo."] },
    { id: 'html', emo: '🌐', mod: 'cd7', type: 'fill', t: ["Web Page Maker", "Criador de Páginas", "Creador de Páginas"], d: ["Write real HTML and see it come alive.", "Escreva HTML de verdade e veja ganhar vida.", "Escribe HTML real y velo cobrar vida."] },
    { id: 'help', emo: '🎧', mod: 'hd2', type: 'detective', t: ["Help Desk Detective", "Detetive do Suporte", "Detective de Soporte"], d: ["Solve real tech-support tickets.", "Resolva chamados de suporte reais.", "Resuelve tickets de soporte reales."] },
    { id: 'time', emo: '⏳', go: 'history', t: ["Time Challenge", "Desafio do Tempo", "Desafío del Tiempo"], d: ["Put tech history in order.", "Coloque a história da tecnologia em ordem.", "Ordena la historia de la tecnología."] },
    { id: 'battle', emo: '⚔️', go: 'battle', t: ["Quiz Battle", "Batalha de Quiz", "Batalla de Quiz"], d: ["Two players, one winner.", "Dois jogadores, um vencedor.", "Dos jugadores, un ganador."] },
  ];
  function findCfg(A, g) {
    const x = A.MODS.find(y => y.m.id === g.mod); if (!x) return null;
    const card = x.m.lesson.find(c => c.try && c.try.type === g.type); if (card) return { cfg: card.try, x };
    const acts = x.m.act ? (Array.isArray(x.m.act) ? x.m.act : [x.m.act]) : []; const a = acts.find(z => z.type === g.type); return a ? { cfg: a, x } : null;
  }
  function arcade($app, A) {
    const S = A.S; S.arcade = S.arcade || {};
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="learn">${UIC('bookOpen', 16)} ${A.t(['Learn', 'Aprender', 'Aprender'])}</button> › <span>${A.t(G.arcadeT)}</span></div><h1>${A.t(G.arcadeT)}</h1><p class="lead">${A.t(G.arcadeIntro)}</p>
      <div class="arc-grid">${GAMES.filter(g => g.go || findCfg(A, g)).map(g => `<button class="arc" data-go="${g.go || 'play-' + g.id}"><span class="arc-emo">${UIC(ARC_IC[g.id] || 'arcade', 28)}</span><b>${A.esc(A.t(g.t))}</b><small>${A.esc(A.t(g.d))}</small><span class="arc-st">${S.arcade[g.id] ? UIC('check', 15) + ' ' + A.t(G.cleared) : UIC('play', 15) + ' ' + A.t(G.play)}</span></button>`).join('')}</div></div>`;
  }
  function playGame($app, A, id) {
    const g = GAMES.find(z => z.id === id); const f = g && findCfg(A, g); if (!f) { A.go('arcade'); return; }
    const S = A.S; S.arcade = S.arcade || {};
    document.documentElement.style.setProperty('--c', f.x.s.color);
    const draw = () => {
      $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="arcade">${A.t(G.back)}</button></div><div class="game-head"><span class="arc-emo">${UIC(ARC_IC[g.id] || 'arcade', 28)}</span><div><h1>${A.esc(A.t(g.t))}</h1><p>${A.esc(A.t(g.d))}</p></div></div>
        <div class="act game-stage"><div class="inst">${f.cfg.intro ? A.t(f.cfg.intro) : ''}</div><div class="body"></div><div class="donemsg" aria-live="polite"></div></div>
        <div class="row"><button class="btn ghost g-again">${A.t(G.again)}</button><button class="btn ghost" data-go="m-${f.x.m.id}">${A.t(G.learnMore)}</button></div></div>`;
      A.bindGo($app);
      A.renderAct($app.querySelector('.game-stage .body'), f.cfg, () => {
        $app.querySelector('.donemsg').innerHTML = `<div class="fb good">🏆 ${A.t(G.cleared)}</div>`; A.play('win');
        if (!S.arcade[id]) { S.arcade[id] = 1; A.save(); A.addXP(10); } A.check();
      }, 'arcade:' + id);
      $app.querySelector('.g-again').onclick = () => { A.play('whoosh'); draw(); };
    };
    draw();
  }
  function trophies($app, A) {
    const S = A.S; const st = stats(A); const list = badges(A); S.badges = S.badges || {};
    const got = list.filter(b => S.badges[b.id]).length;
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.u('home')}</button> › <span>${A.t(G.trophT)}</span></div><h1>${A.t(G.trophT)}</h1>
      ${playerCard(A)}
      ${V9.skillsLink ? `<div class="panel skr-cta"><b>${A.esc(A.t(V9.SKILLS_L.open))}</b><p class="muted">${A.esc(A.t(V9.SKILLS_L.openD))}</p>${V9.skillsLink(A)}</div>` : ''}
      <div class="panel av-panel" style="margin-bottom:20px">${avPicker(A)}</div>
      <h2>${A.t(G.stats)}</h2><div class="stat-grid">${[[UIC('bookOpen', 26), st.mods + ' / ' + st.total, G.sMods], [UIC('lab', 26), st.tries + ' / ' + st.totalTries, G.sTries], [UIC('play', 26), st.vids, G.sVids], [UIC('arcade', 26), st.games, G.sGames], [UIC('flame', 26), st.streak, G.sStreak]].map(x => `<div class="stat"><span>${x[0]}</span><b>${x[1]}</b><small>${A.t(x[2])}</small></div>`).join('')}</div>
      <h2>${A.t(G.badges)} <small>${got} / ${list.length}</small></h2><div class="bdg-grid">${list.map(b => { const on = S.badges[b.id]; return `<div class="bdg ${on ? 'on' : ''}"><span class="bdg-ic">${on ? GAME_IC(b.icon) : UIC('lock', 26)}</span><b>${A.esc(A.t(b.name))}</b><small>${A.esc(A.t(b.desc))}</small>${on ? `<small class="bdg-d">✅ ${on}</small>` : ''}</div>`; }).join('')}</div></div>`;
    bindAv($app, A, null, () => { const y = scrollY; A.renderTop(); trophies($app, A); A.bindGo($app); scrollTo(0, y); });
  }

  // v17 avatar picker: profile color + character (initials, fun faces or serious people) + skin tone for people
  let avTab = null, avOpen = false;
  function avPicker(A) {
    const S = A.S, P = UIC.avParts(S.avatar), F = UIC.faces;
    if (!avTab) avTab = P.f ? (F.fun.includes(P.f) ? 'fun' : 'pro') : 'init';
    const colors = `<div class="av-cur"><button type="button" class="av-curbtn" data-avopen aria-expanded="${avOpen}" aria-label="${A.t(G.pick)}">${UIC.avatar(S.avatar, S.name, 76)}<span class="av-caret">▾</span></button><small>${A.t(G.tapColor)}</small>${avOpen ? `<div class="av-pop" role="listbox">${AVATARS.map(a => `<button class="av-sw ${P.c === a ? 'on' : ''}" data-av="${a}" role="option" aria-selected="${P.c === a}" aria-label="${A.t(G.color)} ${a.slice(1)}" style="background:${UIC.avGrad(a)}"></button>`).join('')}</div>` : ''}</div>`;
    const tabs = [['init', G.avInit], ['fun', G.avFun], ['pro', G.avPro]].map(([k, l]) => `<button type="button" class="av-tab ${avTab === k ? 'on' : ''}" data-avtab="${k}" aria-pressed="${avTab === k}">${A.t(l)}</button>`).join('');
    const list = avTab === 'init' ? [''] : F[avTab];
    const faces = list.map(f => `<button class="sp-av ${P.f === f ? 'on' : ''}" data-face="${f}" aria-label="${A.esc(f || A.t(G.avInit))}">${UIC.avatar(UIC.avMake(P.c, f, P.f === f ? P.t : (UIC.faceTone[f] ?? 1)), S.name, 34)}</button>`).join('');
    const tones = F.pro.includes(P.f) ? `<div class="av-tones"><small>${A.t(G.skin)}</small>${UIC.skins.map((c, i) => `<button class="av-tone ${P.t === i ? 'on' : ''}" data-tone="${i}" style="background:${c}" aria-label="${A.t(G.skin)} ${i + 1}"></button>`).join('')}</div>` : '';
    return `<div class="sp-sec av-sec">${colors}</div><div class="sp-sec av-sec"><b>${A.t(G.avH)}</b><div class="av-tabs">${tabs}</div><div class="sp-avs av-faces">${faces}</div>${tones}</div>`;
  }
  function bindAv(root, A, before, after) {
    const S = A.S, set = v => { if (before) before(); S.avatar = v; A.save(); try { FX.unlock(); } catch (e) {} A.play('pop'); after(); };
    root.querySelectorAll('[data-av]').forEach(b => b.onclick = () => { const P = UIC.avParts(S.avatar); avOpen = false; set(UIC.avMake(b.dataset.av, P.f, P.t)); });
    root.querySelectorAll('[data-avopen]').forEach(b => b.onclick = () => { if (before) before(); avOpen = !avOpen; A.play('click'); after(); });
    root.querySelectorAll('[data-face]').forEach(b => b.onclick = () => { const P = UIC.avParts(S.avatar), f = b.dataset.face; set(UIC.avMake(P.c, f, P.f === f ? P.t : (UIC.faceTone[f] ?? 1))); });
    root.querySelectorAll('[data-tone]').forEach(b => b.onclick = () => { const P = UIC.avParts(S.avatar); set(UIC.avMake(P.c, P.f, +b.dataset.tone)); });
    root.querySelectorAll('[data-avtab]').forEach(b => b.onclick = () => { if (before) before(); avTab = b.dataset.avtab; A.play('click'); after(); });
  }
  function bottomNav(A, cur) {
    let n = document.getElementById('bnav'); if (!n) { n = document.createElement('nav'); n.id = 'bnav'; n.setAttribute('aria-label', 'Main'); document.body.appendChild(n); }
    const items = [['home', UIC('home', 24), G.home], ['learn', UIC('bookOpen', 24), ['Learn', 'Aprender', 'Aprender']], ['library', UIC('book', 24), ['Library', 'Biblioteca', 'Biblioteca']], ['lab', UIC('lab', 24), V9.L.lab], ['coverage', UIC('quiz', 24), ['Exams', 'Simulados', 'Exámenes']]];
    n.innerHTML = items.map(([k, ic, l]) => `<button data-go="${k}" class="${cur === k || (k === 'library' && (cur === 'course' || cur === 'unit' || cur === 'reader')) ? 'on' : ''}" ${cur === k ? 'aria-current="page"' : ''} aria-label="${A.esc(A.t(l))}"><span>${ic}</span><small>${A.esc(A.t(l))}</small></button>`).join('');
    A.bindGo(n);
  }
  window.GAME = { G, levelOf, rankOf, need, check, levelUp, playerChip, playerCard, splash, arcade, playGame, trophies, bottomNav, badges, stats, GAMES, AVATARS, cfgFor: (A, id) => { const g = GAMES.find(z => z.id === id); const f = g && findCfg(A, g); return f && f.cfg; } };
})();
