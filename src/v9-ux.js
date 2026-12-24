/* v9 UX layer: welcome questions, personal path, "Continue" card with trail, weekly goal,
   accessibility switches (dark, calm, lite, listen), quiz stats, coverage, symptom library, careers. */
(function () {
  const TL = window.TQ_L;
  const L = {
    lab: TL(`Lab|Laboratório|Laboratorio`), labIntro: TL(`Safe practice: build a network, fix a PC, run a help-desk shift.|Prática segura: monte uma rede, conserte um PC, faça um turno de suporte.|Práctica segura: arma una red, repara una PC, haz un turno de soporte.`),
    comm: TL(`Ask the community|Pergunte à comunidade|Pregunta a la comunidad`), commIntro: TL(`Find answers or ask a question. Every post is reviewed by a moderator first.|Ache respostas ou faça uma pergunta. Toda mensagem é revisada por um moderador antes.|Encuentra respuestas o haz una pregunta. Un moderador revisa cada mensaje primero.`),
    cov: TL(`Exam coverage & my weak spots|Cobertura das provas e meus pontos fracos|Cobertura de exámenes y mis puntos débiles`), covIntro: TL(`See what each exam covers, how you're doing, and practice exam-level questions.|Veja o que cada prova cobre, como você está indo e treine questões de nível de prova.|Mira qué cubre cada examen, cómo vas y practica preguntas de nivel examen.`),
    sym: TL(`Fix-it library|Biblioteca de consertos|Biblioteca de arreglos`), symIntro: TL(`Symptom → cause → fix. Search what's wrong and see what to try.|Sintoma → causa → solução. Pesquise o problema e veja o que tentar.|Síntoma → causa → arreglo. Busca qué falla y mira qué probar.`),
    car: TL(`Jobs & next steps|Empregos e próximos passos|Empleos y próximos pasos`), carIntro: TL(`First tech jobs, free programs and which certificate to take next.|Primeiros empregos em TI, programas grátis e qual certificado fazer depois.|Primeros empleos en TI, programas gratis y qué certificado sigue.`),
    home: TL(`Home|Início|Inicio`), back: TL(`← Back|← Voltar|← Volver`),
    cont: TL(`Continue|Continuar|Continuar`), start: TL(`Start here|Comece aqui|Empieza aquí`), mins: TL(`about 15 min|uns 15 min|unos 15 min`),
    path: TL(`Your path|Sua trilha|Tu ruta`), pathAll: TL(`See all topics below ↓|Veja todos os assuntos abaixo ↓|Mira todos los temas abajo ↓`),
    week: TL(`This week|Esta semana|Esta semana`), weekGoal: TL(`Weekly goal: 4 study days|Meta semanal: 4 dias de estudo|Meta semanal: 4 días de estudio`),
    doLab: TL(`Or practice in the Lab 🧪|Ou pratique no Laboratório 🧪|O practica en el Laboratorio 🧪`),
    q1: TL(`Where are you starting?|Qual é o seu ponto de partida?|¿Desde dónde empiezas?`), q2: TL(`What is your goal?|Qual é o seu objetivo?|¿Cuál es tu meta?`), q3: TL(`How do you like to learn?|Como você gosta de aprender?|¿Cómo te gusta aprender?`),
    a1: [TL(`New to IT|Novo em TI|Nuevo en TI`), TL(`I know the basics|Sei o básico|Sé lo básico`), TL(`Preparing for a job or exam|Me preparando para emprego ou prova|Preparándome para un trabajo o examen`)],
    advNote: TL(`{n} advanced lessons are not on your path yet. You can still open them, or choose "Full program" in Settings.|{n} lições avançadas ainda não estão na sua trilha. Você pode abri-las mesmo assim ou escolher "Programa completo" em Configurações.|{n} lecciones avanzadas aún no están en tu ruta. Puedes abrirlas igual o elegir "Programa completo" en Ajustes.`), advTag: TL(`16+|16+|16+`),
    a2: [TL(`🎮 Have fun and learn|🎮 Me divertir e aprender|🎮 Divertirme y aprender`), TL(`💼 Get my first tech job|💼 Conseguir meu primeiro emprego em TI|💼 Conseguir mi primer empleo en TI`), TL(`🏅 Pass a certificate exam|🏅 Passar numa prova de certificação|🏅 Aprobar un examen de certificación`)],
    a3: [TL(`📖 Reading|📖 Lendo|📖 Leyendo`), TL(`🔊 Listening|🔊 Ouvindo|🔊 Escuchando`), TL(`🛠️ Doing|🛠️ Fazendo|🛠️ Haciendo`)],
    skip: TL(`Skip|Pular|Saltar`), of: TL(`of|de|de`), welcomeT: TL(`Set up your learning path|Configure sua trilha de estudos|Configura tu ruta de estudio`),
    liteAsk: TL(`This phone has little memory. Lite mode was turned on to keep the app fast. You can change it in Settings.|Este celular tem pouca memória. O modo Leve foi ligado para o app ficar rápido. Você pode mudar em Configurações.|Este teléfono tiene poca memoria. Se activó el modo Ligero para que la app vaya rápido. Puedes cambiarlo en Ajustes.`),
    ready: TL(`Your path is ready.|Sua trilha está pronta.|Tu ruta está lista.`),
    dark: TL(`Dark mode|Modo escuro|Modo oscuro`), modern: TL(`Modern design (off = Classic)|Visual moderno (desligado = Clássico)|Diseño moderno (apagado = Clásico)`), voice: TL(`Reading voice|Voz da leitura|Voz de lectura`), vAuto: TL(`Automatic (most natural)|Automática (mais natural)|Automática (más natural)`), vTry: TL(`▶️ Try|▶️ Testar|▶️ Probar`), vNone: TL(`This browser has no voices for this language.|Este navegador não tem vozes para este idioma.|Este navegador no tiene voces para este idioma.`),
    vSample: TL(`Hi! This is how I'll read your lessons. Networks connect devices so they can share files, printers and the internet.|Oi! É assim que vou ler as suas lições. Redes conectam aparelhos para compartilhar arquivos, impressoras e a internet.|¡Hola! Así leeré tus lecciones. Las redes conectan equipos para compartir archivos, impresoras e internet.`),
    vBetter: TL(`Get a more natural voice (free)|Conseguir uma voz mais natural (grátis)|Conseguir una voz más natural (gratis)`),
    vHow: TL(`<b>iPhone / iPad:</b> Settings → Accessibility → Spoken Content → Voices → English: download <b>Ava (Premium)</b> or <b>Zoe (Premium)</b>; Português (Brasil): <b>Luciana (Enhanced)</b> or <b>Felipe (Enhanced)</b>; Español: <b>Mónica (Enhanced)</b> or <b>Paulina (Enhanced)</b>. Then close and reopen TechQuest and pick it here.<br><b>Android:</b> Settings → Text-to-speech → Speech Services by Google → ⚙️ → Install voice data → choose the language → pick a voice marked as high quality.<br><b>Windows / Edge:</b> Microsoft Edge has free "Natural" online voices that sound very human.<br><b>Mac:</b> System Settings → Accessibility → Spoken Content → System voice → Manage Voices → download a Premium voice.|<b>iPhone / iPad:</b> Ajustes → Acessibilidade → Conteúdo Falado → Vozes → Português (Brasil): baixe <b>Luciana (Melhorada)</b> ou <b>Felipe (Melhorada)</b>; English: <b>Ava (Premium)</b> ou <b>Zoe (Premium)</b>; Español: <b>Mónica (Melhorada)</b> ou <b>Paulina (Melhorada)</b>. Depois feche e abra o TechQuest e escolha aqui.<br><b>Android:</b> Configurações → Conversão de texto em voz → Serviços de voz do Google → ⚙️ → Instalar dados de voz → escolha o idioma → escolha uma voz de alta qualidade.<br><b>Windows / Edge:</b> o Microsoft Edge tem vozes online "Natural" grátis que soam bem humanas.<br><b>Mac:</b> Ajustes do Sistema → Acessibilidade → Conteúdo Falado → Voz do sistema → Gerenciar vozes → baixe uma voz Premium.|<b>iPhone / iPad:</b> Ajustes → Accesibilidad → Contenido leído → Voces → Español: descarga <b>Mónica (Mejorada)</b> o <b>Paulina (Mejorada)</b>; English: <b>Ava (Premium)</b> o <b>Zoe (Premium)</b>; Português (Brasil): <b>Luciana (Mejorada)</b>. Luego cierra y abre TechQuest y elígela aquí.<br><b>Android:</b> Ajustes → Texto a voz → Servicios de voz de Google → ⚙️ → Instalar datos de voz → elige el idioma → elige una voz de alta calidad.<br><b>Windows / Edge:</b> Microsoft Edge tiene voces en línea "Natural" gratis que suenan muy humanas.<br><b>Mac:</b> Ajustes del Sistema → Accesibilidad → Contenido leído → Voz del sistema → Gestionar voces → descarga una voz Premium.`), calm: TL(`🧘 Less motion|🧘 Menos movimento|🧘 Menos movimiento`), lite: TL(`🪶 Lite mode (for slow phones)|🪶 Modo Leve (celulares lentos)|🪶 Modo Ligero (teléfonos lentos)`), listen: TL(`🔊 Listen mode (reads lessons aloud, bigger buttons)|🔊 Modo Ouvir (lê as lições em voz alta, botões maiores)|🔊 Modo Escuchar (lee las lecciones en voz alta, botones más grandes)`),
    redo: TL(`Change my path|Mudar minha trilha|Cambiar mi ruta`),
    covT: TL(`Exam coverage|Cobertura das provas|Cobertura de exámenes`), covNote: TL(`Lessons and questions are tagged by exam domain. Your score counts every quiz answer on this device.|Lições e questões são marcadas por domínio da prova. Sua nota conta cada resposta de quiz neste aparelho.|Las lecciones y preguntas se etiquetan por dominio del examen. Tu nota cuenta cada respuesta de quiz en este equipo.`),
    mods: TL(`lessons|lições|lecciones`), qs: TL(`questions|questões|preguntas`), you: TL(`You|Você|Tú`), notYet: TL(`not tried yet|ainda não tentou|aún sin intentar`),
    weak: TL(`Your weak spots|Seus pontos fracos|Tus puntos débiles`), weakNone: TL(`Answer some quizzes and your weak spots will show here.|Responda alguns quizzes e seus pontos fracos aparecem aqui.|Responde algunos quizzes y tus puntos débiles aparecerán aquí.`), review: TL(`Review|Revisar|Repasar`),
    bankT: TL(`Exam-level practice|Treino nível de prova|Práctica nivel examen`), bankI: TL(`Harder questions. After each answer you see why every option is right or wrong.|Questões mais difíceis. Depois de cada resposta você vê por que cada opção está certa ou errada.|Preguntas más difíciles. Tras cada respuesta ves por qué cada opción es correcta o incorrecta.`), bankGo: TL(`Start 10 questions|Começar 10 questões|Empezar 10 preguntas`),
    lv: [TL(`Easy|Fácil|Fácil`), TL(`Medium|Média|Media`), TL(`Exam|Prova|Examen`)],
    whyAll: TL(`Why each option:|Por que cada opção:|Por qué cada opción:`),
    statsT: TL(`Anonymous totals|Totais anônimos|Totales anónimos`), statsI: TL(`These numbers stay on this device. Nothing is sent. A teacher can copy the totals (no names) to see which questions are hardest.|Estes números ficam neste aparelho. Nada é enviado. Um professor pode copiar os totais (sem nomes) para ver quais questões são mais difíceis.|Estos números se quedan en este equipo. No se envía nada. Un docente puede copiar los totales (sin nombres) para ver qué preguntas son más difíciles.`), statsCopy: TL(`Copy totals|Copiar totais|Copiar totales`), missed: TL(`Most-missed questions|Questões mais erradas|Preguntas más falladas`),
    factsT: TL(`Fact check dates|Datas de checagem dos fatos|Fechas de verificación`), checked: TL(`checked|checado em|verificado`), recheck: TL(`recheck every|rechecar a cada|reverificar cada`), months: TL(`months|meses|meses`),
    search: TL(`Search: "no sound", "printer", "slow"…|Pesquise: "sem som", "impressora", "lento"…|Busca: "sin sonido", "impresora", "lento"…`), cause: TL(`Likely cause|Causa provável|Causa probable`), fix: TL(`Try this|Tente isto|Prueba esto`), none: TL(`Nothing found. Try another word.|Nada encontrado. Tente outra palavra.|Nada encontrado. Prueba otra palabra.`),
    jobsT: TL(`First tech jobs|Primeiros empregos em TI|Primeros empleos en TI`), skills: TL(`Skills job ads ask for|Habilidades que as vagas pedem|Habilidades que piden las vacantes`), learnIt: TL(`Learn it here|Aprenda aqui|Apréndelo aquí`),
    progT: TL(`Free programs|Programas grátis|Programas gratis`), treeT: TL(`Which certificate next?|Qual certificado depois?|¿Qué certificado sigue?`), never: TL(`Applying is always free. Never pay to get a job or internship.|Candidatar-se é sempre grátis. Nunca pague para conseguir emprego ou estágio.|Postularse siempre es gratis. Nunca pagues por un empleo o pasantía.`),
    doneX: TL(`done|feitos|hechos`),
    pw: TL(`Career pathways|Trilhas de carreira|Rutas de carrera`), pwIntro: TL(`IT support, networks, servers, Microsoft 365, security, data: see every topic each job needs.|Suporte, redes, servidores, Microsoft 365, segurança, dados: veja tudo que cada emprego pede.|Soporte, redes, servidores, Microsoft 365, seguridad, datos: mira todo lo que pide cada empleo.`),
    pwPick: TL(`🧭 Choose a career pathway|🧭 Escolha uma trilha de carreira|🧭 Elige una ruta de carrera`), pwOn: TL(`Following|Seguindo|Siguiendo`),
  };

  // ---------- personal path
  const ORDER = {
    fun: ['hardware', 'coding', 'ai', 'network', 'security', 'os', 'storage', 'cloud', 'servers', 'crypto', 'helpdesk', 'career'],
    job: ['helpdesk', 'career', 'os', 'network', 'hardware', 'security', 'storage', 'cloud', 'servers', 'coding', 'ai', 'crypto'],
    cert: null, // course order follows the Tech+ then A+ flow
  };
  // Advanced (16+) lessons: hidden from the Basics path, still one tap away in their section
  const ADV = new Set(['st6', 'os7', 'hd4', 'net6', 'net7', 'srv1', 'st5', 'bc1', 'fw1', 'sec7', 'osw', 'cl3', 'cl7', 'cl8', 'cd8', 'cd9', 'ai4', 'job2', 'job3', 'sup2', 'sup3', 'sup4', 'net9', 'net10', 'net11', 'net14', 'net15', 'srv2', 'srv3', 'srv4', 'srv5', 'srv6', 'srv7', 'srv8', 'srv9', 'ep1', 'ep2', 'ep3', 'ep4', 'sec11', 'sec12', 'sec13', 'sec14']);
  const isAdv = id => ADV.has(id);
  function pathMods(A) {
    if (A.S.path && V9.pathModsFor) { const pm = V9.pathModsFor(A, A.S.path); if (pm && pm.length) return pm; }
    const g = A.S.onb && A.S.onb.goal; const ord = ORDER[g];
    const base = A.S.mode === 'explorer' ? A.MODS.filter(x => !ADV.has(x.m.id)) : A.MODS;
    if (!ord) return base;
    const rank = id => { const i = ord.indexOf(id); return i < 0 ? 99 : i; };
    return base.slice().sort((a, b) => rank(a.s.id) - rank(b.s.id) || a.si - b.si || a.mi - b.mi);
  }
  const nextOnPath = A => pathMods(A).find(x => !A.isDone(x.m.id));

  // ---------- week goal (forgiving: 4 of 7 days)
  const dayKey = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  function markToday(A) { const S = A.S; S.week = S.week || {}; const k = dayKey(new Date()); if (!S.week[k]) { S.week[k] = 1; const keys = Object.keys(S.week).sort(); while (keys.length > 21) delete S.week[keys.shift()]; A.save(); } }
  function weekDots(A) {
    const S = A.S; const now = new Date(); const dow = (now.getDay() + 6) % 7; let n = 0; let h = '';
    for (let i = 0; i < 7; i++) { const d = new Date(now); d.setDate(now.getDate() - dow + i); const on = !!(S.week && S.week[dayKey(d)]); if (on) n++; h += `<i class="${on ? 'on' : ''} ${i === dow ? 'today' : ''}"></i>`; }
    return `<div class="wk" aria-label="${A.t(L.week)}: ${n}/4"><b>${A.t(L.week)}</b><span class="wk-d">${h}</span><small>${n}/4 · ${A.t(L.weekGoal)}${n >= 4 ? ' ✓' : ''}</small></div>`;
  }

  // ---------- home: big Continue card + trail of the next stops
  function homeTop(A) {
    const S = A.S; const P = pathMods(A); const nx = P.find(x => !A.isDone(x.m.id));
    const doneN = P.filter(x => A.isDone(x.m.id)).length;
    if (!nx) return `<div class="row" style="margin-top:16px"><button class="btn" data-go="final">${UIC('flag', 18)} ${A.u('allDone')}</button></div>`;
    const i0 = P.indexOf(nx); const from = Math.max(0, i0 - 1); const stops = P.slice(from, from + 5);
    const trail = stops.map((x, k) => { const d = A.isDone(x.m.id), here = x === nx; return `<button class="tr-stop ${d ? 'done' : ''} ${here ? 'here' : ''} ${k % 2 ? 'r' : 'l'}" data-go="m-${x.m.id}" style="--sc:${x.s.color}"><span class="tr-dot">${d ? UIC('check', 18) : UIC.sec(x.s.id, 18)}</span><span class="tr-t"><b>${A.esc(A.t(x.m.title))}</b><small>${A.esc(A.t(x.s.title))} · ${x.m.min || 15} min</small></span></button>`; }).join('');
    return `<button class="cta" data-go="m-${nx.m.id}"><span class="cta-ic">${UIC('play', 30)}</span><span class="cta-t"><b>${doneN ? A.t(L.cont) : A.t(L.start)}: ${nx.m.icon} ${A.esc(A.t(nx.m.title))}</b><small>${UIC('clock', 14)} ${A.t(L.mins)}</small></span></button>
      ${S.onb && S.onb.style === 'do' ? `<p style="margin:8px 0 0"><button class="btn small ghost" data-go="lab">${A.t(L.doLab)}</button></p>` : ''}
      ${weekDots(A)}
      <details class="trail" data-hs="trail" ${S.hs && 'trail' in S.hs ? (S.hs.trail ? 'open' : '') : ''}><summary class="trail-h"><b>${UIC('path', 18)} ${A.t(L.path)}${S.path && V9.PATHS ? ` · ${A.esc(A.t(V9.PATHS.find(p => p.id === S.path).t))}` : ''}</b><span class="hs-r"><small>${doneN}/${P.length} ${A.t(L.doneX)}</small><span class="hs-chev" aria-hidden="true"></span></span></summary>${trail}${S.path ? '' : `<button class="btn small ghost" data-go="paths" style="justify-self:start">${A.t(L.pwPick)}</button>`}${S.mode === 'explorer' && !S.path ? `<small class="trail-all">${A.t(L.advNote).replace('{n}', ADV.size)}</small>` : ''}<small class="trail-all">${A.t(L.pathAll)}</small></details>`;
  }

  function voiceRow(A) {
    const lang = A.S.lang || 'en'; const vs = (FX.voicesFor && FX.canSpeak()) ? FX.voicesFor(lang) : [];
    let pref = ''; try { pref = (JSON.parse(localStorage.getItem('tq-voice') || '{}') || {})[lang] || ''; } catch (e) {}
    return `<div class="st-voice"><label><b>${A.t(L.voice)}</b><select class="st-vsel"><option value="">${A.t(L.vAuto)}${vs[0] && !pref ? ' · ' + A.esc(vs[0].name) : ''}</option>${vs.slice(0, 14).map(v => `<option value="${A.esc(v.name)}" ${v.name === pref ? 'selected' : ''}>${v.top ? '⭐ ' : v.robot ? '🤖 ' : ''}${A.esc(v.name)}${v.local ? '' : ' ☁️'}</option>`).join('')}</select></label><button class="btn small ghost st-vtry">${A.t(L.vTry)}</button>${vs.length ? '' : `<small class="muted">${A.t(L.vNone)}</small>`}<details class="st-vhow"><summary>${A.t(L.vBetter)}</summary><p>${A.t(L.vHow)}</p></details></div>`;
  }
  function settingsRows(A) {
    const S = A.S; const sw = (cls, on, label) => `<p><span class="sw ${cls} ${on ? 'on' : ''}" role="switch" aria-checked="${!!on}" tabindex="0"><i></i>${A.t(label)}</span></p>`;
    return sw('st-modern', S.theme === 'modern', L.modern) + sw('st-dark', A.isDark ? A.isDark() : S.dark, L.dark) + sw('st-calm', S.calm, L.calm) + sw('st-lite', S.lite, L.lite) + sw('st-listen', S.listen, L.listen) + voiceRow(A) + (window.V13 ? V13.settingsHtml(A) : '') + `<p><button class="btn small ghost st-redo">${A.t(L.redo)}</button></p>`;
  }
  function bindHome($app, A, H) {
    const S = A.S; const tog = (sel, key) => { const e = $app.querySelector(sel); if (!e) return; const fn = () => { S[key] = !S[key]; A.save(); H.applyPrefs(); H.rerender(); }; e.onclick = fn; e.onkeydown = ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); fn(); } }; };
    const tm = $app.querySelector('.st-modern'); if (tm) { const fn = () => { S.theme = S.theme === 'modern' ? 'classic' : 'modern'; A.save(); H.applyPrefs(); H.rerender(); }; tm.onclick = fn; tm.onkeydown = ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); fn(); } }; }
    const vsel = $app.querySelector('.st-vsel'); if (vsel) { const lang = () => S.lang || 'en'; vsel.onchange = () => { FX.setVoice(lang(), vsel.value); FX.unlock(); FX.sayOnce(A.t(L.vSample), lang(), vsel.value || (FX.voicesFor(lang())[0] || {}).name); }; const tr = $app.querySelector('.st-vtry'); if (tr) tr.onclick = () => { FX.unlock(); FX.sayOnce(A.t(L.vSample), lang(), vsel.value || (FX.voicesFor(lang())[0] || {}).name); }; }
    const td = $app.querySelector('.st-dark'); if (td) { const fn = () => { S.dark = !(A.isDark ? A.isDark() : S.dark); S.darkSet = true; A.save(); H.applyPrefs(); H.rerender(); }; td.onclick = fn; td.onkeydown = ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); fn(); } }; }
    tog('.st-calm', 'calm'); tog('.st-lite', 'lite'); tog('.st-listen', 'listen');
    const r = $app.querySelector('.st-redo'); if (r) r.onclick = () => onboard(A, H, true);
    if (window.V13) V13.bindSettings($app);
  }

  // ---------- welcome questions
  function onboard(A, H, force) {
    const S = A.S; if (S.onb && !force) return;
    if (document.querySelector('.onb')) return;
    const ans = {}; let step = 0;
    const QS = [['age', L.q1, L.a1, ['teen', 'older', 'adult']], ['goal', L.q2, L.a2, ['fun', 'job', 'cert']], ['style', L.q3, L.a3, ['read', 'listen', 'do']]];
    const d = document.createElement('div'); d.className = 'onb'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', A.t(L.welcomeT));
    const finish = (skipped) => {
      S.onb = skipped ? { skipped: 1 } : ans;
      if (!skipped) { S.mode = ans.age === 'teen' ? 'explorer' : 'pro'; if (ans.style === 'listen') S.listen = true; }
      let lowMem = false; try { lowMem = navigator.deviceMemory && navigator.deviceMemory <= 2; } catch (e) {}
      if (lowMem && !S.lite && !S.liteAsked) { S.lite = true; S.liteAsked = 1; setTimeout(() => A.toast('🪶 ' + A.t(L.liteAsk)), 600); }
      A.save(); d.remove(); H.applyPrefs(); H.rerender(); H.done && H.done(); if (!skipped) A.toast('🗺️ ' + A.t(L.ready));
    };
    const draw = () => {
      const [key, q, opts, vals] = QS[step];
      d.innerHTML = `<div class="onb-card"><div class="onb-top"><small>${step + 1} ${A.t(L.of)} 3</small><button class="onb-skip">${A.t(L.skip)}</button></div><div class="onb-bar"><i style="width:${(step + 1) / 3 * 100}%"></i></div><h2>${A.t(q)}</h2><div class="onb-opts">${opts.map((o, i) => `<button data-v="${vals[i]}">${A.t(o)}</button>`).join('')}</div></div>`;
      d.querySelector('.onb-skip').onclick = () => finish(true);
      d.querySelectorAll('[data-v]').forEach(b => b.onclick = () => { ans[key] = b.dataset.v; A.play('pop'); step++; if (step < QS.length) draw(); else finish(false); });
    };
    draw(); document.body.appendChild(d);
  }

  // ---------- quiz stats (on device only): per-module right/total and per-question misses
  let QMAP = null;
  function qmap(A) {
    if (QMAP) return QMAP; QMAP = new Map();
    A.MODS.forEach(x => { (x.m.quiz || []).forEach((q, i) => QMAP.set(q, x.m.id + ':' + i)); (x.m.tq || []).forEach((q, i) => QMAP.set(q, x.m.id + ':t' + i)); });
    V9DATA.BANK.forEach((q, i) => QMAP.set(q, 'bank:' + q.dom + ':' + i));
    return QMAP;
  }
  function qhook(A, q, ok) {
    try {
      const S = A.S; const k = qmap(A).get(q); markToday(A); if (!k) return; if (window.V13) V13.mbHook(k, ok);
      S.qstat = S.qstat || {}; const grp = k.startsWith('bank:') ? 'bank:' + k.split(':').slice(1, 3).join(':') : k.split(':')[0];
      const g = S.qstat[grp] || (S.qstat[grp] = [0, 0]); g[1]++; if (ok) g[0]++;
      S.qmiss = S.qmiss || {}; const m = S.qmiss[k] || (S.qmiss[k] = [0, 0]); m[1]++; if (!ok) m[0]++;
      A.save();
    } catch (e) {}
  }

  // ---------- coverage: domains of each exam, lessons, questions, learner accuracy
  const EXAMS = [['tp', 'tp'], ['c1', 'ap', '1'], ['c2', 'ap', '2'], ['n', 'n']].concat(['md', 'sc3', 'sec', 'cld', 'ccna', 'lnx', 'itil', 'pjp', 'psm'].map(x => [x, x])).filter(x => window.CERTMAP && CERTMAP[x[0]]);
  function domainsOf(modId) { // -> ['tp:1','c1:3',...]
    const r = (window.TQ_RW || {})[modId]; if (!r) return [];
    return (r.tp || []).map(n => 'tp:' + n).concat((r.ap || []).map(s => 'c' + s)).concat((r.n || []).map(n => 'n:' + n)).concat(r.ex || []);
  }
  function covData(A) {
    const S = A.S; const out = {};
    EXAMS.forEach(([ex]) => CERTMAP[ex].d.forEach((d, i) => { out[ex + ':' + (i + 1)] = { ex, n: i + 1, name: d[0], w: d[1], mods: [], qn: 0, r: 0, t: 0 }; }));
    A.MODS.forEach(x => domainsOf(x.m.id).forEach(k => { const o = out[k]; if (!o) return; o.mods.push(x); o.qn += (x.m.quiz || []).length + (x.m.tq || []).length; const st = (S.qstat || {})[x.m.id]; if (st) { o.r += st[0]; o.t += st[1]; } }));
    V9DATA.BANK.forEach(q => { const o = out[q.dom]; if (o) o.qn++; });
    Object.keys(S.qstat || {}).forEach(k => { if (k.startsWith('bank:')) { const o = out[k.slice(5)]; if (o) { o.r += S.qstat[k][0]; o.t += S.qstat[k][1]; } } });
    return out;
  }
  function coverage($app, A) {
    const S = A.S; const C = covData(A);
    const weak = A.MODS.map(x => ({ x, st: (S.qstat || {})[x.m.id] })).filter(o => o.st && o.st[1] >= 3 && o.st[0] / o.st[1] < 0.7).sort((a, b) => a.st[0] / a.st[1] - b.st[0] / b.st[1]).slice(0, 6);
    const missed = Object.entries(S.qmiss || {}).filter(([k, v]) => v[0] > 0).sort((a, b) => b[1][0] - a[1][0]).slice(0, 5);
    const qText = k => { for (const [q, key] of qmap(A)) if (key === k) return A.t(q.q); return k; };
    const now = new Date(); const ym = now.getFullYear() * 12 + now.getMonth();
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.t(L.home)}</button></div><h1>${A.t(L.covT)}</h1><p class="lead">${A.t(L.covNote)}</p>${window.V19 ? `<div class="v19-links"><button class="btn" data-go="ready">${UIC('target', 17)} ${A.t(TQ_L('Exam readiness|Prontidão para a prova|Preparación para el examen'))}</button><button class="btn ghost" data-go="duel">${UIC('swords', 17)} ${A.t(TQ_L('Beat the Bot|Vença o Robô|Vence al Robot'))}</button><button class="btn ghost" data-go="pbq">${UIC('lab', 17)} ${A.t(TQ_L('Hands-on tasks|Tarefas práticas|Tareas prácticas'))}</button></div>` : ''}
      <div class="panel"><h3>💪 ${A.t(L.weak)}</h3>${weak.length ? `<div class="weak">${weak.map(o => `<button class="weak-i" data-go="m-${o.x.m.id}"><span>${o.x.m.icon}</span><b>${A.esc(A.t(o.x.m.title))}</b><small>${Math.round(o.st[0] / o.st[1] * 100)}% · ${A.t(L.review)} →</small></button>`).join('')}</div>` : `<p class="muted">${A.t(L.weakNone)}</p>`}</div>
      ${V9.revSecTable ? `<div class="panel cov-mast"><h3>🏅 ${A.t(V9.REV.R.mastery)}: ${V9.revPct(A)}% ${A.t(V9.REV.R.mastPct)}</h3>${V9.revSecTable(A)}<p><button class="btn small" data-go="review">🧠 ${A.t(V9.REV.R.title)}</button></p></div>` : ''}
      <div class="panel"><h3>🧠 ${A.t(L.bankT)}</h3><p>${A.t(L.bankI)}</p><div class="bank-box"><button class="btn bank-go">${A.t(L.bankGo)}</button></div></div>
      ${V9.examPanel ? V9.examPanel(A) : ''}
      <div class="panel cov-all" data-fold="cov"><h3>📚 ${A.t(['Coverage by exam domain', 'Cobertura por domínio da prova', 'Cobertura por dominio del examen'])}</h3><label class="ex-pickl"><span>${A.t(['Exam', 'Prova', 'Examen'])}</span><select class="search cov-pick">${EXAMS.map(([ex]) => `<option value="${ex}" ${ex === (S.covPick && CERTMAP[S.covPick] ? S.covPick : EXAMS[0][0]) ? 'selected' : ''}>${CERTMAP[ex].name} (${CERTMAP[ex].code})</option>`).join('')}</select></label>${EXAMS.map(([ex]) => `<div class="cov-ex" data-ex="${ex}" ${ex === (S.covPick && CERTMAP[S.covPick] ? S.covPick : EXAMS[0][0]) ? '' : 'hidden'}>${CERTMAP[ex].d.map((d, i) => { const o = C[ex + ':' + (i + 1)]; const pc = o.t ? Math.round(o.r / o.t * 100) : null; return `<div class="cov ${o.mods.length ? '' : 'gap'}"><div class="cov-h"><b>${i + 1}. ${A.esc(A.t(d[0]))}</b><span class="cov-w">${d[1]}%</span></div><div class="cov-m"><span>📚 ${o.mods.length} ${A.t(L.mods)}</span><span>❓ ${o.qn} ${A.t(L.qs)}</span><span class="${pc === null ? 'muted' : pc >= 70 ? 'good' : 'bad'}">${A.t(L.you)}: ${pc === null ? A.t(L.notYet) : pc + '%'}</span></div><div class="progress" style="height:8px"><i style="width:${pc || 0}%"></i></div></div>`; }).join('')}</div>`).join('')}</div>
      <div class="panel"><h3>📊 ${A.t(L.statsT)}</h3><p class="muted">${A.t(L.statsI)}</p>${missed.length ? `<p><b>${A.t(L.missed)}</b></p><ol class="missed">${missed.map(([k, v]) => `<li>${A.esc(qText(k))} <small class="muted">(${v[0]}/${v[1]})</small></li>`).join('')}</ol>` : ''}<button class="btn small ghost st-copy">${A.t(L.statsCopy)}</button><textarea class="search st-out" rows="3" readonly style="display:none" aria-label="totals"></textarea></div>
      <div class="panel"><h3>🗓️ ${A.t(L.factsT)}</h3><ul class="facts">${V9DATA.FACTS.map(f => { const [y, m] = f.checked.split('-').map(Number); const due = ym - (y * 12 + m - 1) >= f.every; return `<li class="${due ? 'due' : ''}">${due ? '⚠️' : '✅'} ${A.esc(A.t(f.f))} <small class="muted">${f.src} · ${A.t(L.checked)} ${f.checked} · ${A.t(L.recheck)} ${f.every} ${A.t(L.months)}</small></li>`; }).join('')}</ul></div></div>`;
    const exP = $app.querySelector('.ex-panel'); const cores = exP ? [...exP.querySelectorAll('.ex-core')] : [];
    if (cores.length > 1) {
      const names = cores.map(c => (c.querySelector('b') || c).textContent.replace(/\s+/g, ' ').trim());
      let k = Math.max(0, cores.findIndex(c => c.querySelector('.ex-go') && c.querySelector('.ex-go').dataset.core === S.exPick));
      const lab = document.createElement('label'); lab.className = 'ex-pickl'; lab.innerHTML = `<span>${A.t(['Exam', 'Prova', 'Examen'])}</span><select class="search ex-pick">${names.map((n, i) => `<option value="${i}" ${i === k ? 'selected' : ''}>${A.esc(n)}</option>`).join('')}</select>`;
      cores[0].before(lab); const show = () => cores.forEach((c, i) => { c.hidden = i !== k; }); show();
      lab.querySelector('select').onchange = e => { k = +e.target.value; const g = cores[k].querySelector('.ex-go'); S.exPick = g ? g.dataset.core : ''; A.save(); show(); };
    }
    const cp = $app.querySelector('.cov-pick'); if (cp) cp.onchange = () => { S.covPick = cp.value; A.save(); $app.querySelectorAll('.cov-ex').forEach(x => { x.hidden = x.dataset.ex !== cp.value; }); };
    if (window.TQ_FOLD) TQ_FOLD($app, A, 'exams', p => p.classList.contains('ex-panel'));
    $app.querySelector('.bank-go').onclick = () => bankRun($app.querySelector('.bank-box'), A);
    if (V9.examBind) V9.examBind($app, A);
    $app.querySelector('.st-copy').onclick = () => { const o = $app.querySelector('.st-out'); o.style.display = ''; o.value = JSON.stringify({ app: 'TechQuest', totals: S.qstat || {}, missed: S.qmiss || {}, labs: Object.keys(S.lab || {}).length }); o.select(); try { navigator.clipboard.writeText(o.value); } catch (e) {} A.toast('✅'); };
  }
  function bankRun(el, A) {
    const S = A.S; const C = covData(A);
    // weakest domains first, then random
    const score = q => { const o = C[q.dom]; return (o && o.t ? o.r / o.t : 0.5) + Math.random() * 0.4; };
    const qs = V9DATA.BANK.slice().sort((a, b) => score(a) - score(b)).slice(0, 10);
    A.runQuiz(el, qs, (sc, total) => {
      el.innerHTML = `<div class="fb ${sc >= total * 0.7 ? 'good' : 'bad'}">🏁 ${sc} / ${total}</div><p><button class="btn bank-go">${A.t(L.bankGo)}</button></p>`;
      el.querySelector('.bank-go').onclick = () => bankRun(el, A); if (sc >= total * 0.7) { A.play('win'); A.addXP(20); }
    }, {
      head: i => `<div class="bank-tag"><span>${CERTMAP[qs[i].dom.split(':')[0]].code} · ${qs[i].dom.split(':')[1]}</span><span>${A.t(L.lv[qs[i].lv - 1])}</span></div>`,
      onAnswer: (i) => { const q = qs[i]; const fb = el.querySelector('.fbx .fb'); if (fb) fb.insertAdjacentHTML('afterend', `<div class="whyall"><b>${A.t(L.whyAll)}</b><ul>${q.o.map((o, k) => `<li class="${k === q.a ? 'ok' : ''}">${k === q.a ? '✅' : '❌'} <b>${A.esc(A.t(o))}</b>: ${A.esc(A.t(q.why[k]))}</li>`).join('')}</ul></div>`); },
    });
  }

  // ---------- symptom library
  function symptoms($app, A) {
    const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.t(L.home)}</button></div><h1>${A.t(L.sym)}</h1><p class="lead">${A.t(L.symIntro)}</p><input class="search sy-q" placeholder="${A.t(L.search)}" aria-label="${A.t(L.sym)}"><div class="sy-list"></div></div>`;
    const list = $app.querySelector('.sy-list');
    const draw = v => { const w = norm(v).split(/\s+/).filter(Boolean); const hits = V9DATA.SYMPTOMS.filter(s => { const txt = norm(A.t(s.s) + ' ' + A.t(s.c) + ' ' + A.t(s.f)); return w.every(x => txt.includes(x)); });
      list.innerHTML = hits.length ? hits.map(s => `<details class="sy"><summary><span class="sy-ic">${window.TQ_EMO ? TQ_EMO(s.ic, 28) : s.ic}</span><b>${A.esc(A.t(s.s))}</b></summary><p><b>🔎 ${A.t(L.cause)}:</b> ${A.esc(A.t(s.c))}</p><p><b>🛠️ ${A.t(L.fix)}:</b> ${A.esc(A.t(s.f))}</p><small class="muted">${CERTMAP[s.dom.split(':')[0]].name} · ${A.esc(A.t(CERTMAP[s.dom.split(':')[0]].d[s.dom.split(':')[1] - 1][0]))}</small></details>`).join('') : `<p class="muted">${A.t(L.none)}</p>`; };
    $app.querySelector('.sy-q').oninput = e => draw(e.target.value); draw('');
  }

  // ---------- careers
  function careers($app, A) {
    const D = V9DATA; const has = id => A.findMod(id);
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.t(L.home)}</button></div><h1>${A.t(L.car)}</h1><p class="lead">${A.t(L.carIntro)}</p>
      <h2>${A.t(L.jobsT)}</h2><div class="jobs">${D.JOBS.map(j => `<div class="panel job"><h3>${j.ic} ${A.esc(A.t(j.t))}</h3><p>${A.esc(A.t(j.d))}</p><p><b>${A.t(L.skills)}:</b> ${A.esc(A.t(j.sk))}</p><div class="row"><small>${A.t(L.learnIt)}:</small>${j.mods.filter(has).map(id => { const x = has(id); return `<button class="btn small ghost" data-go="m-${id}">${x.m.icon} ${A.esc(A.t(x.m.title))}</button>`; }).join('')}</div></div>`).join('')}</div>
      <h2>${A.t(L.treeT)}</h2><div class="tree">${D.CERTTREE.map((s, i) => `<div class="tree-s"><div class="tree-h">${i + 1}. ${A.esc(A.t(s.h))}</div>${s.items.map(it => `<div class="tree-i"><b>${A.esc(it.n)}</b><small>${A.esc(A.t(it.d))}</small></div>`).join('')}</div>`).join('<div class="tree-a">↓</div>')}</div>
      <h2>${A.t(L.progT)}</h2><div class="fb good" style="margin-bottom:12px">🚫💸 ${A.t(L.never)}</div>${D.PROGRAMS.map(p => `<div class="panel"><h3>${p.ic} ${A.esc(A.t(p.t))}</h3><p>${A.esc(A.t(p.d))}</p><a href="${p.url}" target="_blank" rel="noopener">🆓 ${p.url.replace(/^https:\/\/(www\.)?/, '').replace(/\/$/, '')}</a></div>`).join('')}</div>`;
  }

  window.V9 = Object.assign(window.V9 || {}, { L, isAdv, ADV, homeTop, settingsRows, bindHome, onboard, qhook, qmap, coverage, symptoms, careers, pathMods, nextOnPath, markToday, domainsOf, covData, EXAMS, LABS: {} });
})();
