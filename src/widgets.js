/* TechQuest interactive widgets. Each widget: (el, activity, ctx) where ctx = { t, done, esc } */
(function () {
  const W = {
    click: ["Click each part of the computer to learn what it does.", "Clique em cada peça do computador para descobrir o que ela faz.", "Haz clic en cada parte de la computadora para saber qué hace."],
    explored: ["explored", "exploradas", "exploradas"],
    pickPart: ["👆 Pick a part!", "👆 Escolha uma peça!", "👆 ¡Elige una parte!"],
    bitsInst: ["Each switch is a bit. Turn bits on (1) or off (0) to make the target number.", "Cada interruptor é um bit. Ligue (1) ou desligue (0) para formar o número pedido.", "Cada interruptor es un bit. Enciende (1) o apaga (0) los bits para formar el número pedido."],
    target: ["Make the number", "Forme o número", "Forma el número"],
    letter: ["In ASCII code, this byte is the letter", "No código ASCII, esse byte é a letra", "En código ASCII, este byte es la letra"],
    nice: ["Nice! Next target.", "Boa! Próximo número.", "¡Bien! Siguiente número."],
    pwInst: ["Type a practice password (never your real one!) and watch how strong it gets. Reach \"Super strong\" to finish.", "Digite uma senha de treino (nunca a sua de verdade!) e veja a força dela. Chegue em \"Super forte\" para terminar.", "Escribe una contraseña de práctica (¡nunca la real!) y mira qué tan fuerte es. Llega a \"Súper fuerte\" para terminar."],
    pwPh: ["e.g. Purple-Tiger-Eats-42-Tacos!", "ex: Tigre-Roxo-Come-42-Pasteis!", "ej: Tigre-Morado-Come-42-Tacos!"],
    pwChecks: [["At least 12 characters", "Pelo menos 12 caracteres", "Al menos 12 caracteres"], ["Uppercase letter (A-Z)", "Letra maiúscula (A-Z)", "Letra mayúscula (A-Z)"], ["Lowercase letter (a-z)", "Letra minúscula (a-z)", "Letra minúscula (a-z)"], ["Number (0-9)", "Número (0-9)", "Número (0-9)"], ["Symbol (! ? # - …)", "Símbolo (! ? # - …)", "Símbolo (! ? # - …)"], ["Not a common password", "Não é uma senha comum", "No es una contraseña común"]],
    pwLv: [["Very weak", "Muito fraca", "Muy débil"], ["Weak", "Fraca", "Débil"], ["Okay", "Razoável", "Regular"], ["Strong", "Forte", "Fuerte"], ["Super strong", "Super forte", "Súper fuerte"]],
    crack: ["A fast computer guessing could crack it in about", "Um computador rápido tentando adivinhar levaria cerca de", "Una computadora rápida adivinando tardaría unos"],
    units: [["an instant", "um instante", "un instante"], ["seconds", "segundos", "segundos"], ["minutes", "minutos", "minutos"], ["hours", "horas", "horas"], ["days", "dias", "días"], ["years", "anos", "años"], ["thousands of years", "milhares de anos", "miles de años"], ["millions of years+", "milhões de anos+", "millones de años+"]],
    phInst: ["This is a FAKE practice email. Find the warning signs by clicking on anything suspicious. Find at least 5!", "Este é um e-mail FALSO de treino. Encontre os sinais de alerta clicando em tudo que parecer suspeito. Ache pelo menos 5!", "Este es un correo FALSO de práctica. Encuentra las señales de alerta haciendo clic en lo sospechoso. ¡Encuentra al menos 5!"],
    from: ["From", "De", "De"], subject: ["Subject", "Assunto", "Asunto"], to: ["To", "Para", "Para"],
    clues: ["Clues found", "Pistas encontradas", "Pistas encontradas"],
    // cloud console
    cloudInst: ["You are a cloud engineer! Use this practice console to complete the missions.", "Você é engenheiro(a) de nuvem! Use este console de treino para completar as missões.", "¡Eres ingeniero(a) de la nube! Usa esta consola de práctica para completar las misiones."],
    region: ["Region (where the data center is)", "Região (onde fica o data center)", "Región (dónde está el centro de datos)"],
    os: ["Operating system", "Sistema operacional", "Sistema operativo"],
    size: ["Server size", "Tamanho do servidor", "Tamaño del servidor"],
    launch: ["🚀 Launch server", "🚀 Criar servidor", "🚀 Lanzar servidor"],
    start: ["▶ Start", "▶ Ligar", "▶ Iniciar"], stop: ["⏸ Stop", "⏸ Parar", "⏸ Detener"], snap: ["📸 Snapshot (backup)", "📸 Snapshot (backup)", "📸 Snapshot (copia)"], del: ["🗑 Terminate", "🗑 Excluir", "🗑 Eliminar"], open: ["🌐 Open website", "🌐 Abrir site", "🌐 Abrir sitio"],
    st: { pend: ["Starting…", "Iniciando…", "Iniciando…"], run: ["Running", "Rodando", "En ejecución"], stop: ["Stopped", "Parado", "Detenido"], term: ["Terminated", "Excluído", "Eliminado"] },
    cost: ["Cost so far", "Custo até agora", "Costo hasta ahora"], coins: ["coins", "moedas", "monedas"],
    perHour: ["coins / hour", "moedas / hora", "monedas / hora"],
    snaps: ["Snapshots", "Snapshots", "Snapshots"],
    noServer: ["No servers yet. Choose options and launch one!", "Nenhum servidor ainda. Escolha as opções e crie um!", "Aún no hay servidores. ¡Elige las opciones y lanza uno!"],
    site: ["Hello from my cloud server! 👋", "Olá do meu servidor na nuvem! 👋", "¡Hola desde mi servidor en la nube! 👋"],
    cm: [["Launch a Linux server in the region closest to you", "Crie um servidor Linux na região mais perto de você", "Lanza un servidor Linux en la región más cercana a ti"], ["Open the website your server is hosting", "Abra o site que o seu servidor hospeda", "Abre el sitio web que tu servidor aloja"], ["Take a snapshot backup before making changes", "Faça um snapshot (backup) antes de mudar algo", "Haz un snapshot (copia) antes de hacer cambios"], ["Stop the server to save money when nobody uses it", "Pare o servidor para economizar quando ninguém usa", "Detén el servidor para ahorrar cuando nadie lo usa"], ["Terminate the server when the project is finished", "Exclua o servidor quando o projeto terminar", "Elimina el servidor cuando termine el proyecto"]],
    regions: [["South America (São Paulo)", "América do Sul (São Paulo)", "Sudamérica (São Paulo)"], ["US East (Virginia)", "EUA Leste (Virgínia)", "EE. UU. Este (Virginia)"], ["Europe (Frankfurt)", "Europa (Frankfurt)", "Europa (Fráncfort)"], ["Asia (Tokyo)", "Ásia (Tóquio)", "Asia (Tokio)"]],
    regionTip: ["Tip: pick the region closest to your users. Closer = faster!", "Dica: escolha a região mais perto dos seus usuários. Mais perto = mais rápido!", "Consejo: elige la región más cercana a tus usuarios. ¡Más cerca = más rápido!"],
    sizes: [["Small: 1 CPU, 1 GB RAM", "Pequeno: 1 CPU, 1 GB RAM", "Pequeño: 1 CPU, 1 GB RAM"], ["Medium: 2 CPU, 4 GB RAM", "Médio: 2 CPU, 4 GB RAM", "Mediano: 2 CPU, 4 GB RAM"], ["Large: 8 CPU, 32 GB RAM", "Grande: 8 CPU, 32 GB RAM", "Grande: 8 CPU, 32 GB RAM"]],
    sizeTip: ["A small website only needs a small server. Bigger costs more!", "Um site pequeno só precisa de um servidor pequeno. Maior custa mais!", "Un sitio pequeño solo necesita un servidor pequeño. ¡Más grande cuesta más!"],
    needLinux: ["Mission 1 asks for a Linux server. Terminate this one or keep going and launch Linux next time!", "A missão 1 pede um servidor Linux. Tente de novo escolhendo Linux!", "La misión 1 pide un servidor Linux. ¡Inténtalo de nuevo eligiendo Linux!"],
    // ML
    mlInst: ["Teach the robot! Label each animal: does it live in water or on land? Then train the robot and test it on animals it has never seen.", "Ensine o robô! Classifique cada animal: vive na água ou na terra? Depois treine o robô e teste com animais que ele nunca viu.", "¡Enseña al robot! Clasifica cada animal: ¿vive en el agua o en la tierra? Luego entrena al robot y pruébalo con animales que nunca vio."],
    water: ["🌊 Water", "🌊 Água", "🌊 Agua"], land: ["🌳 Land", "🌳 Terra", "🌳 Tierra"],
    train: ["🤖 Train the robot", "🤖 Treinar o robô", "🤖 Entrenar al robot"],
    step1: ["Step 1: Training data (you are the teacher)", "Passo 1: Dados de treino (você é o professor)", "Paso 1: Datos de entrenamiento (tú eres el maestro)"],
    step2: ["Step 2: Testing (new animals)", "Passo 2: Teste (animais novos)", "Paso 2: Prueba (animales nuevos)"],
    guess: ["Robot guesses", "O robô acha", "El robot cree"],
    because: ["because it looks most like", "porque parece mais com", "porque se parece más a"],
    unsure: ["🤔 Not sure", "🤔 Não sei", "🤔 No sé"],
    tie: ["your examples disagree", "seus exemplos se contradizem", "tus ejemplos se contradicen"],
    acc: ["Accuracy", "Precisão", "Precisión"],
    mlGood: ["Great teaching! The robot learned the pattern from your examples. That's machine learning!", "Ótimo ensino! O robô aprendeu o padrão com seus exemplos. Isso é aprendizado de máquina!", "¡Gran enseñanza! El robot aprendió el patrón con tus ejemplos. ¡Eso es aprendizaje automático!"],
    mlBad: ["The robot made mistakes because some training labels were wrong. Bad data in = bad answers out! Fix the labels and train again.", "O robô errou porque alguns rótulos de treino estavam errados. Dados ruins entram = respostas ruins saem! Corrija e treine de novo.", "El robot se equivocó porque algunas etiquetas estaban mal. ¡Datos malos entran = respuestas malas salen! Corrige y entrena otra vez."],
    feats: { fins: ["fins", "nadadeiras", "aletas"], legs: ["legs", "patas", "patas"], tent: ["tentacles", "tentáculos", "tentáculos"], fur: ["fur/feathers", "pelos/penas", "pelo/plumas"], big: ["big", "grande", "grande"] },
    // Blockchain
    chInst: ["Each block stores data plus the hash (digital fingerprint) of the block before it. A block is valid when its hash starts with 00.", "Cada bloco guarda dados e o hash (impressão digital) do bloco anterior. Um bloco é válido quando o hash começa com 00.", "Cada bloque guarda datos y el hash (huella digital) del bloque anterior. Un bloque es válido cuando su hash empieza con 00."],
    block: ["Block", "Bloco", "Bloque"], data: ["Data", "Dados", "Datos"], prev: ["Previous hash", "Hash anterior", "Hash anterior"], hash: ["Hash", "Hash", "Hash"], nonce: ["Nonce", "Nonce", "Nonce"],
    mine: ["⛏ Mine", "⛏ Minerar", "⛏ Minar"], valid: ["✅ Valid", "✅ Válido", "✅ Válido"], invalid: ["❌ Broken", "❌ Quebrado", "❌ Roto"],
    tries: ["tries", "tentativas", "intentos"],
    chData: [["Ana pays Bruno 5 coins", "Ana paga 5 moedas ao Bruno", "Ana paga 5 monedas a Bruno"], ["Bruno pays Caio 2 coins", "Bruno paga 2 moedas ao Caio", "Bruno paga 2 monedas a Caio"], ["Caio pays Ana 1 coin", "Caio paga 1 moeda à Ana", "Caio paga 1 moneda a Ana"]],
    chM: [["Be a hacker: change the data in Block 1 (e.g. make it 500 coins)", "Seja um hacker: mude os dados do Bloco 1 (ex: 500 moedas)", "Sé un hacker: cambia los datos del Bloque 1 (ej: 500 monedas)"], ["Watch the chain break, then Mine Block 1 to fix it", "Veja a corrente quebrar e depois Minere o Bloco 1 para consertar", "Mira cómo se rompe la cadena y luego Mina el Bloque 1 para arreglarlo"], ["Blocks 2 and 3 are still broken! Mine them too", "Os Blocos 2 e 3 continuam quebrados! Minere eles também", "¡Los Bloques 2 y 3 siguen rotos! Mínalos también"]],
    chLesson: ["See? Changing old data means redoing the work for EVERY block after it. On a real blockchain, thousands of computers keep copies, so cheating is practically impossible.", "Viu? Mudar dados antigos obriga a refazer o trabalho de TODOS os blocos seguintes. Numa blockchain real, milhares de computadores guardam cópias, então trapacear é praticamente impossível.", "¿Ves? Cambiar datos antiguos obliga a rehacer el trabajo de TODOS los bloques siguientes. En una blockchain real, miles de computadoras guardan copias, así que hacer trampa es prácticamente imposible."],
  };
  window.W = W;

  const pick = (ctx, arr) => ctx.t(arr);

  /* ---------- Clickable PC diagram ---------- */
  function hotspot(el, a, ctx) {
    const { t } = ctx; const P = a.parts; const seen = {};
    const Z = {
      mb: '<rect class="zone" data-k="mb" x="50" y="30" width="290" height="270" rx="8" fill="#2F8A5F"/>',
      io: '<rect class="zone" data-k="io" x="18" y="40" width="28" height="120" rx="4" fill="#90A4AE"/><g pointer-events="none" fill="#455A64"><rect x="24" y="50" width="16" height="10" rx="2"/><rect x="24" y="66" width="16" height="10" rx="2"/><rect x="24" y="82" width="16" height="10" rx="2"/><circle cx="32" cy="110" r="5"/><circle cx="32" cy="128" r="5"/></g>',
      cpu: '<rect class="zone" data-k="cpu" x="150" y="62" width="76" height="76" rx="6" fill="#CFD8DC"/><rect x="166" y="78" width="44" height="44" rx="4" fill="#90A4AE" pointer-events="none"/>',
      ram: '<g class="zone" data-k="ram"><rect x="250" y="50" width="11" height="118" rx="2" fill="#4C6EF5"/><rect x="266" y="50" width="11" height="118" rx="2" fill="#4C6EF5"/><rect x="282" y="50" width="11" height="118" rx="2" fill="#4C6EF5"/><rect x="298" y="50" width="11" height="118" rx="2" fill="#4C6EF5"/></g>',
      bios: '<rect class="zone" data-k="bios" x="96" y="96" width="30" height="24" rx="3" fill="#212121"/>',
      ssd: '<rect class="zone" data-k="ssd" x="80" y="160" width="100" height="16" rx="3" fill="#263238"/>',
      gpu: '<rect class="zone" data-k="gpu" x="66" y="200" width="250" height="46" rx="6" fill="#37474F"/><g pointer-events="none" fill="#546E7A"><circle cx="130" cy="223" r="16"/><circle cx="220" cy="223" r="16"/></g>',
      psu: '<rect class="zone" data-k="psu" x="50" y="316" width="170" height="70" rx="8" fill="#5D6470"/><circle cx="135" cy="351" r="24" fill="#3B414B" pointer-events="none"/>',
      hdd: '<rect class="zone" data-k="hdd" x="370" y="60" width="120" height="70" rx="8" fill="#78909C"/><circle cx="410" cy="95" r="20" fill="#B0BEC5" pointer-events="none"/>',
      fan: '<circle class="zone" data-k="fan" cx="430" cy="230" r="46" fill="#B0BEC5"/><g pointer-events="none" fill="#78909C"><ellipse cx="430" cy="208" rx="10" ry="20"/><ellipse cx="452" cy="230" rx="20" ry="10"/><ellipse cx="430" cy="252" rx="10" ry="20"/><ellipse cx="408" cy="230" rx="20" ry="10"/></g>',
    };
    const keys = Object.keys(P);
    // v9.8.2: a realistic open-case view (side panel off) built on the ATX board drawing; clickable zones sit on top of each part
    const R = { mb: [96, 14, 244, 305], io: [98, 22, 26, 114], cpu: [167, 55, 60, 60], ram: [252, 27, 42, 128], bios: [164, 242, 22, 22], ssd: [150, 128, 112, 19], gpu: [104, 160, 268, 54], psu: [52, 332, 230, 58], hdd: [396, 224, 100, 100], fan: [396, 34, 100, 100] };
    const realArt = () => {
      const fanG = (cx, cy, r) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#0b0f14" stroke="#4b5563" stroke-width="2"/>${[0, 72, 144, 216, 288].map(a0 => { const a = a0 * Math.PI / 180, b = (a0 - 45) * Math.PI / 180; return `<path d="M${cx} ${cy} Q${(cx + r * .55 * Math.cos(b)).toFixed(1)} ${(cy + r * .55 * Math.sin(b)).toFixed(1)} ${(cx + r * .92 * Math.cos(a)).toFixed(1)} ${(cy + r * .92 * Math.sin(a)).toFixed(1)}" stroke="#6b7280" stroke-width="${(r / 4.5).toFixed(1)}" fill="none" stroke-linecap="round"/>`; }).join('')}<circle cx="${cx}" cy="${cy}" r="${(r * .3).toFixed(1)}" fill="#374151"/>`;
      const board = window.TQ_MOBO.replace('class="mobo-svg" viewBox="0 0 244 305" preserveAspectRatio="none"', 'x="96" y="14" width="244" height="305" viewBox="0 0 244 305"');
      return `<rect x="4" y="4" width="502" height="392" rx="14" fill="#0f141b" stroke="#475569" stroke-width="3"/><rect x="14" y="12" width="482" height="376" rx="8" fill="#1a212b"/>
        ${[60, 150, 240].map(y => `<rect x="352" y="${y}" width="12" height="52" rx="6" fill="#0b0f14" stroke="#334155"/>`).join('')}
        <rect x="16" y="22" width="70" height="70" rx="6" fill="#141a22" stroke="#334155"/>${fanG(51, 57, 28)}
        ${board}
        <path d="M344 330 C 346 250, 360 200, 346 140 L 334 128" stroke="#0b0f14" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M344 330 C 346 250, 360 200, 346 140 L 334 128" stroke="#1f2937" stroke-width="6" fill="none" stroke-linecap="round" stroke-dasharray="2 3"/>
        <rect x="104" y="150" width="8" height="68" rx="1.5" fill="#cbd5e1" stroke="#64748b"/><rect x="112" y="164" width="258" height="48" rx="7" fill="#262d37" stroke="#64748b" stroke-width="1.5"/><path d="M118 170 h246" stroke="#475569" stroke-width="1"/>${fanG(185, 189, 19)}${fanG(296, 189, 19)}<rect x="340" y="172" width="22" height="32" rx="3" fill="#1f2630"/><rect x="232" y="158" width="20" height="8" rx="1.5" fill="#0b0f14" stroke="#94a3b8" stroke-width=".8"/>
        <rect x="14" y="326" width="482" height="62" rx="4" fill="#111720" stroke="#334155"/><rect x="54" y="334" width="226" height="54" rx="5" fill="#1f2630" stroke="#4b5563" stroke-width="1.5"/><rect x="72" y="346" width="96" height="30" rx="3" fill="#e2e8f0"/><rect x="80" y="353" width="56" height="4" rx="2" fill="#94a3b8"/><rect x="80" y="362" width="74" height="3" rx="1.5" fill="#cbd5e1"/><rect x="80" y="368" width="44" height="3" rx="1.5" fill="#cbd5e1"/>${[0, 1, 2, 3, 4, 5].map(i => `<rect x="${190 + i * 13}" y="344" width="8" height="36" rx="2" fill="#0b0f14"/>`).join('')}
        <rect x="392" y="20" width="108" height="300" rx="6" fill="#141a22" stroke="#334155"/>
        <rect x="398" y="36" width="96" height="96" rx="8" fill="#0f141b" stroke="#4b5563"/>${[0, 1].map(i => [0, 1].map(j => `<circle cx="${406 + i * 80}" cy="${44 + j * 80}" r="3" fill="#4b5563"/>`).join('')).join('')}${fanG(446, 84, 40)}
        ${[230, 276].map(y => `<rect x="398" y="${y}" width="96" height="40" rx="3" fill="#1f2630" stroke="#475569"/>`).join('')}<g transform="translate(400 230)"><rect width="92" height="88" rx="4" fill="#9aa3ad"/><rect x="4" y="4" width="84" height="80" rx="3" fill="#c3cad2"/><circle cx="40" cy="44" r="28" fill="#dfe4e9" stroke="#94a3b8"/><circle cx="40" cy="44" r="6" fill="#94a3b8"/><path d="M78 76 L52 52" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><rect x="60" y="8" width="24" height="12" rx="2" fill="#475569"/></g>`;
    };
    const real = !!window.TQ_MOBO && keys.every(k => R[k]);
    const zones = real ? keys.map(k => { const [x, y, w, h] = R[k]; return `<rect class="zone hz" data-k="${k}" x="${x}" y="${y}" width="${w}" height="${h}" rx="6"/>`; }).join('') : keys.map(k => Z[k] || '').join('');
    el.innerHTML = `<p class="inst">${t(W.click)}</p><div class="hot ${real ? 'real' : ''}"><svg viewBox="0 0 510 400" role="img">${real ? realArt() : '<rect x="4" y="4" width="502" height="392" rx="16" fill="#E9EDF7" stroke="#B8C1DB" stroke-width="3"/>'}${zones}</svg><div><div class="infobox"><b>${t(W.pickPart)}</b></div><p class="cnt" style="font-weight:800;margin-top:10px"></p></div></div>`;
    const info = el.querySelector('.infobox'), cnt = el.querySelector('.cnt');
    const upd = () => { cnt.textContent = `${Object.keys(seen).length} / ${keys.length} ${t(W.explored)}`; };
    upd();
    el.querySelectorAll('.zone').forEach(z => z.addEventListener('click', () => {
      const k = z.dataset.k; seen[k] = 1; z.classList.add('seen');
      if (z.tagName === 'g') z.querySelectorAll('rect').forEach(r => r.setAttribute('stroke', '#16A36A'));
      info.innerHTML = `<h3>${t(P[k].n)}</h3><p>${t(P[k].d)}</p>`;
      upd(); if (Object.keys(seen).length === keys.length) ctx.done();
    }));
  }

  /* ---------- Binary bits ---------- */
  function bits(el, a, ctx) {
    const { t } = ctx; const vals = [128, 64, 32, 16, 8, 4, 2, 1]; const on = vals.map(() => 0);
    let ti = 0; const targets = a.targets || [5, 12, 65, 255];
    el.innerHTML = `<p class="inst">${t(W.bitsInst)}</p><div class="sortcard"><span class="tg"></span></div><div class="bits">${vals.map((v, i) => `<button data-i="${i}">0<small>${v}</small></button>`).join('')}</div><div class="bigval">0</div><p class="lt" style="text-align:center;font-weight:700;min-height:1.6em"></p>`;
    const tg = el.querySelector('.tg'), bv = el.querySelector('.bigval'), lt = el.querySelector('.lt');
    const showT = () => { tg.textContent = ti < targets.length ? `${t(W.target)}: ${targets[ti]}  (${ti + 1}/${targets.length})` : '🎉'; };
    showT();
    el.querySelectorAll('.bits button').forEach(b => b.addEventListener('click', () => {
      const i = +b.dataset.i; on[i] ^= 1; b.classList.toggle('on', !!on[i]); b.firstChild.textContent = on[i];
      const v = on.reduce((s, x, j) => s + x * vals[j], 0); bv.textContent = v;
      lt.textContent = (v >= 65 && v <= 90) || (v >= 97 && v <= 122) ? `${t(W.letter)} "${String.fromCharCode(v)}"` : '';
      if (ti < targets.length && v === targets[ti]) { ti++; ctx.toast(ti < targets.length ? t(W.nice) : t(ctx.UI.activityDone)); showT(); if (ti === targets.length) ctx.done(); }
    }));
  }

  /* ---------- Password strength ---------- */
  const COMMON = ['password', 'senha', 'contraseña', 'contrasena', '123456', '12345678', 'qwerty', 'abc123', 'iloveyou', 'admin', 'letmein', 'welcome', 'football', 'futebol', 'monkey', 'dragon', '111111', 'minecraft', 'fortnite', 'roblox'];
  function password(el, a, ctx) {
    const { t } = ctx;
    el.innerHTML = `<p class="inst">${t(W.pwInst)}</p><input class="search" type="text" autocomplete="off" spellcheck="false" placeholder="${t(W.pwPh)}"><div class="meter"><i style="width:0"></i></div><p class="lv" style="font-weight:900"></p><ul class="checklist">${W.pwChecks.map(c => `<li>⬜ ${t(c)}</li>`).join('')}</ul><p class="ct" style="margin-top:10px;color:var(--muted)"></p>`;
    const inp = el.querySelector('input'), bar = el.querySelector('.meter i'), lv = el.querySelector('.lv'), lis = el.querySelectorAll('.checklist li'), ct = el.querySelector('.ct');
    let finished = false;
    inp.addEventListener('input', () => {
      const s = inp.value; const low = s.toLowerCase();
      const ch = [s.length >= 12, /[A-Z]/.test(s), /[a-z]/.test(s), /\d/.test(s), /[^A-Za-z0-9]/.test(s), !!s && !COMMON.some(w => low.includes(w))];
      ch.forEach((ok, i) => { lis[i].className = ok ? 'ok' : ''; lis[i].textContent = (ok ? '✅ ' : '⬜ ') + t(W.pwChecks[i]); });
      let pool = 0; if (/[a-z]/.test(s)) pool += 26; if (/[A-Z]/.test(s)) pool += 26; if (/\d/.test(s)) pool += 10; if (/[^A-Za-z0-9]/.test(s)) pool += 33;
      let secs = s ? Math.pow(pool || 1, s.length) / 1e10 / 2 : 0; if (!ch[5]) secs = 0.001;
      let score = ch.filter(Boolean).length; if (!ch[5]) score = Math.min(score, 1); if (s.length < 8) score = Math.min(score, 1);
      const lvl = !s ? 0 : score <= 1 ? 0 : score <= 3 ? 1 : score === 4 ? 2 : score === 5 ? 3 : 4;
      const colors = ['#E0464B', '#F07A2E', '#F2C00F', '#69C34B', '#16A36A'];
      bar.style.width = s ? (20 + lvl * 20) + '%' : '0'; bar.style.background = colors[lvl];
      lv.textContent = s ? t(W.pwLv[lvl]) : ''; lv.style.color = colors[lvl];
      const U = W.units; let u;
      if (secs < 1) u = t(U[0]); else if (secs < 60) u = Math.round(secs) + ' ' + t(U[1]); else if (secs < 3600) u = Math.round(secs / 60) + ' ' + t(U[2]); else if (secs < 86400) u = Math.round(secs / 3600) + ' ' + t(U[3]); else if (secs < 3.15e7) u = Math.round(secs / 86400) + ' ' + t(U[4]); else if (secs < 3.15e10) u = Math.round(secs / 3.15e7) + ' ' + t(U[5]); else if (secs < 3.15e13) u = t(U[6]); else u = t(U[7]);
      ct.textContent = s ? `⏱ ${t(W.crack)}: ${u}` : '';
      if (lvl === 4 && !finished) { finished = true; ctx.done(); }
    });
  }

  /* ---------- Phishing email ---------- */
  function phish(el, a, ctx) {
    const { t, esc } = ctx; const E = a.email; let found = 0; const need = a.need || 5;
    let total = 0;
    const clue = (txt, why) => { total++; return `<span class="clue" data-w="${esc(t(why))}">${esc(t(txt))}</span>`; };
    const body = E.body.map(seg => Array.isArray(seg) ? esc(t(seg)).replace(/\n/g, '<br>') : (seg.btn ? `<span class="clue fakebtn" data-w="${esc(t(seg.c))}">${esc(t(seg.t))}</span>` : clue(seg.t, seg.c))).join('');
    el.innerHTML = `<p class="inst">${t(W.phInst)}</p><div class="email"><div class="eh"><div><b>${t(W.from)}:</b> ${clue(E.from, E.fromC)}</div><div><b>${t(W.to)}:</b> you@example.com</div><div><b>${t(W.subject)}:</b> ${clue(E.subject, E.subjectC)}</div></div><div class="eb">${body}</div></div><p class="cnt" style="font-weight:800;margin-top:10px"></p><div class="why"></div>`;
    total = el.querySelectorAll('.clue').length;
    const cnt = el.querySelector('.cnt'), why = el.querySelector('.why');
    const upd = () => cnt.textContent = `🔎 ${t(W.clues)}: ${found} / ${total}`;
    upd();
    el.querySelectorAll('.clue').forEach(c => c.addEventListener('click', () => {
      if (c.classList.contains('found')) return;
      c.classList.add('found'); found++; upd();
      why.innerHTML = `<div class="fb good">🚩 ${c.dataset.w}</div>`;
      if (found === need) ctx.done();
    }));
  }

  /* ---------- Cloud console ---------- */
  function cloud(el, a, ctx) {
    const { t } = ctx;
    let region = 0, os = 0, size = 0; let vm = null; const done = [0, 0, 0, 0, 0]; let tick = null; let cost = 0;
    const rates = [1, 4, 16];
    el.innerHTML = `<p class="inst">${t(W.cloudInst)}</p><ul class="missions"></ul><div class="console"><div class="ch"><span>☁️ TechQuest Cloud Console</span><span class="cost"></span></div><div class="cb">
      <div><b>${t(W.region)}</b><div class="seg rg">${W.regions.map((r, i) => `<button data-i="${i}">${t(r)}</button>`).join('')}</div><small class="muted">${t(W.regionTip)}</small></div>
      <div><b>${t(W.os)}</b><div class="seg osg"><button data-i="0">🐧 Linux</button><button data-i="1">🪟 Windows Server</button></div></div>
      <div><b>${t(W.size)}</b><div class="seg szg">${W.sizes.map((s, i) => `<button data-i="${i}">${t(s)} · ${rates[i]} ${t(W.perHour)}</button>`).join('')}</div><small>${t(W.sizeTip)}</small></div>
      <div><button class="btn small launch">${t(W.launch)}</button></div>
      <div class="vms"></div></div></div>`;
    const $m = el.querySelector('.missions'), $v = el.querySelector('.vms'), $c = el.querySelector('.cost');
    const segSet = (sel, idx, cb) => { const bs = el.querySelectorAll(sel + ' button'); bs.forEach(b => { b.classList.toggle('on', +b.dataset.i === idx); b.onclick = () => { cb(+b.dataset.i); segSet(sel, +b.dataset.i, cb); }; }); };
    segSet('.rg', region, i => region = i); segSet('.osg', os, i => os = i); segSet('.szg', size, i => size = i);
    function missions() { const cur = done.indexOf(0); $m.innerHTML = W.cm.map((m, i) => `<li class="${done[i] ? 'ok' : i === cur ? 'cur' : ''}"><span class="ck">${done[i] ? '✅' : i === cur ? '👉' : '⬜'}</span><span>${t(m)}</span></li>`).join(''); }
    function finish(i) { if (done[i]) return; if (done.slice(0, i).some(x => !x)) return; done[i] = 1; missions(); if (done.every(Boolean)) { ctx.toast(t(ctx.UI.allMissions)); ctx.done(); } }
    function render() {
      $c.textContent = `${t(W.cost)}: ${cost.toFixed(1)} ${t(W.coins)}`;
      if (!vm) { $v.innerHTML = `<p style="color:var(--muted)">${t(W.noServer)}</p>`; return; }
      const stl = { pend: 'pend', run: 'run', stop: 'stop', term: 'term' }[vm.st];
      $v.innerHTML = `<div class="vm"><div style="font-size:2rem">${vm.os ? '🪟' : '🐧'}</div><div style="flex:1"><b>my-web-server</b> <span class="pill ${stl}">${t(W.st[vm.st])}</span><br><small>${t(W.regions[vm.region])} · ${t(W.sizes[vm.size])}${vm.st === 'run' ? ' · IP 203.0.113.' + (10 + vm.region) : ''}</small><br><small>${t(W.snaps)}: ${vm.snaps}</small></div>
      <div class="row">${vm.st === 'run' ? `<button class="btn small ghost op">${t(W.open)}</button><button class="btn small ghost sn">${t(W.snap)}</button><button class="btn small ghost sp">${t(W.stop)}</button>` : ''}${vm.st === 'stop' ? `<button class="btn small ghost stt">${t(W.start)}</button><button class="btn small ghost sn">${t(W.snap)}</button>` : ''}${vm.st !== 'term' && vm.st !== 'pend' ? `<button class="btn small ghost dl">${t(W.del)}</button>` : ''}</div></div>${vm.site && vm.st === 'run' ? `<div class="panel" style="margin-top:10px;text-align:center;font-size:1.3rem;font-weight:800;border:2px solid var(--line)">🌐 http://203.0.113.${10 + vm.region}<br>${t(W.site)}</div>` : ''}`;
      const on = (s, f) => { const b = $v.querySelector(s); if (b) b.onclick = f; };
      on('.op', () => { vm.site = true; finish(1); render(); });
      on('.sn', () => { vm.snaps++; finish(2); render(); });
      on('.sp', () => { vm.st = 'stop'; vm.site = false; finish(3); render(); });
      on('.stt', () => { vm.st = 'pend'; render(); setTimeout(() => { if (vm && vm.st === 'pend') { vm.st = 'run'; render(); } }, 1200); });
      on('.dl', () => { vm.st = 'term'; if (done[3]) finish(4); render(); setTimeout(() => { if (vm && vm.st === 'term') { vm = null; render(); } }, 1500); });
    }
    el.querySelector('.launch').onclick = () => {
      if (vm && vm.st !== 'term') return;
      vm = { region, os, size, st: 'pend', snaps: 0, site: false };
      render();
      setTimeout(() => { if (!vm) return; vm.st = 'run'; if (vm.os === 0) finish(0); else ctx.toast(t(W.needLinux)); render(); }, 1300);
    };
    tick = setInterval(() => { if (!document.body.contains(el)) { clearInterval(tick); return; } if (vm && vm.st === 'run') { cost += rates[vm.size] / 10; $c.textContent = `${t(W.cost)}: ${cost.toFixed(1)} ${t(W.coins)}`; } }, 1000);
    missions(); render();
  }

  /* ---------- Machine learning: teach the robot ---------- */
  const ANIMALS = {
    train: [['🐟', ["Fish", "Peixe", "Pez"], [1, 0, 0, 0, 0], 0], ['🐶', ["Dog", "Cachorro", "Perro"], [0, 1, 0, 1, 0], 1], ['🐙', ["Octopus", "Polvo", "Pulpo"], [0, 0, 1, 0, 0], 0], ['🐘', ["Elephant", "Elefante", "Elefante"], [0, 1, 0, 0, 1], 1], ['🐬', ["Dolphin", "Golfinho", "Delfín"], [1, 0, 0, 0, 1], 0], ['🐔', ["Chicken", "Galinha", "Gallina"], [0, 1, 0, 1, 0], 1], ['🦑', ["Squid", "Lula", "Calamar"], [0, 0, 1, 0, 0], 0], ['🐱', ["Cat", "Gato", "Gato"], [0, 1, 0, 1, 0], 1]],
    test: [['🦈', ["Shark", "Tubarão", "Tiburón"], [1, 0, 0, 0, 1], 0], ['🐴', ["Horse", "Cavalo", "Caballo"], [0, 1, 0, 1, 1], 1], ['🐳', ["Whale", "Baleia", "Ballena"], [1, 0, 0, 0, 1], 0], ['🐰', ["Rabbit", "Coelho", "Conejo"], [0, 1, 0, 1, 0], 1], ['🪼', ["Jellyfish", "Água-viva", "Medusa"], [0, 0, 1, 0, 0], 0]],
  };
  function ml(el, a, ctx) {
    const { t } = ctx; const labels = ANIMALS.train.map(() => null);
    const fk = ['fins', 'legs', 'tent', 'fur', 'big'];
    const feat = f => f.map((v, i) => v ? t(W.feats[fk[i]]) : null).filter(Boolean).join(', ');
    el.innerHTML = `<p class="inst">${t(W.mlInst)}</p><h4>${t(W.step1)}</h4><div class="mlgrid tr">${ANIMALS.train.map((x, i) => `<div class="mlcard" data-i="${i}"><div class="e">${x[0]}</div><b>${t(x[1])}</b><div><small>${feat(x[2])}</small></div><div class="seg"><button data-l="0">${t(W.water)}</button><button data-l="1">${t(W.land)}</button></div></div>`).join('')}</div><p style="margin-top:12px"><button class="btn trn" disabled>${t(W.train)}</button></p><div class="res"></div>`;
    const trn = el.querySelector('.trn'), res = el.querySelector('.res');
    el.querySelectorAll('.tr .mlcard').forEach(card => card.querySelectorAll('button').forEach(b => b.onclick = () => {
      labels[+card.dataset.i] = +b.dataset.l; card.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b));
      trn.disabled = labels.some(l => l === null);
    }));
    trn.onclick = () => {
      let right = 0;
      const rows = ANIMALS.test.map(x => {
        const d = ANIMALS.train.map(y => y[2].reduce((s, v, k) => s + Math.abs(v - x[2][k]), 0));
        const min = Math.min(...d); const near = d.map((v, j) => v === min ? j : -1).filter(j => j >= 0);
        const votes = [0, 0]; near.forEach(j => votes[labels[j]]++);
        const g = votes[0] === votes[1] ? null : (votes[1] > votes[0] ? 1 : 0); const ok = g === x[3]; if (ok) right++;
        const guessTxt = g === null ? t(W.unsure) : (g ? t(W.land) : t(W.water));
        return `<div class="mlcard ${ok ? 'ok' : 'no'}"><div class="e">${x[0]}</div><b>${t(x[1])}</b><div><small>${feat(x[2])}</small></div><div>${t(W.guess)}: <b>${guessTxt}</b> ${ok ? '✅' : '❌'}</div><small>${g === null ? t(W.tie) + ' ' : t(W.because) + ' '}${near.map(j => ANIMALS.train[j][0]).join(' ')}</small></div>`;
      });
      const badTrain = ANIMALS.train.map((x, i) => labels[i] !== x[3]);
      el.querySelectorAll('.tr .mlcard').forEach((c, i) => { c.classList.toggle('no', badTrain[i]); });
      const pct = Math.round(right / ANIMALS.test.length * 100);
      const good = pct === 100 && !badTrain.some(Boolean);
      res.innerHTML = `<h4 style="margin-top:14px">${t(W.step2)}</h4><div class="mlgrid">${rows.join('')}</div><div class="fb ${good ? 'good' : 'bad'}">${t(W.acc)}: ${pct}%. ${good ? t(W.mlGood) : t(W.mlBad)}</div>`;
      if (good) ctx.done();
    };
  }

  /* ---------- Blockchain demo ---------- */
  function hash(str) { let h1 = 0x811c9dc5, h2 = 0x12345678; for (let i = 0; i < str.length; i++) { const c = str.charCodeAt(i); h1 = Math.imul(h1 ^ c, 16777619) >>> 0; h2 = Math.imul(h2 ^ c, 2246822519) >>> 0; h2 = (h2 ^ (h2 >>> 13)) >>> 0; } return (h1.toString(16).padStart(8, '0') + h2.toString(16).padStart(8, '0')); }
  function chain(el, a, ctx) {
    const { t, esc } = ctx;
    const B = W.chData.map((d, i) => ({ data: t(d), nonce: 0, hash: '' }));
    const prevOf = i => i === 0 ? '0000000000000000' : calc(i - 1);
    function calc(i) { return hash(i + '|' + prevOf(i) + '|' + B[i].data + '|' + B[i].nonce); }
    function mineB(i) { let n = 0; B[i].nonce = 0; while (!calc(i).startsWith('00') && n < 200000) { B[i].nonce++; n++; } B[i].hash = calc(i); return n + 1; }
    B.forEach((b, i) => mineB(i));
    const okB = i => B[i].hash === calc(i) && B[i].hash.startsWith('00');
    const ms = [0, 0, 0]; let edited = false;
    el.innerHTML = `<p class="inst">${t(W.chInst)}</p><ul class="missions"></ul><div class="blocks"></div><div class="lesson-end"></div>`;
    const $b = el.querySelector('.blocks'), $m = el.querySelector('.missions');
    function missions() { const cur = ms.indexOf(0); $m.innerHTML = W.chM.map((m, i) => `<li class="${ms[i] ? 'ok' : i === cur ? 'cur' : ''}"><span class="ck">${ms[i] ? '✅' : i === cur ? '👉' : '⬜'}</span><span>${t(m)}</span></li>`).join(''); }
    function render(focusIdx) {
      $b.innerHTML = B.map((b, i) => { const ok = okB(i); return `<div class="block ${ok ? '' : 'badb'}"><b>${t(W.block)} ${i + 1}</b> · ${ok ? t(W.valid) : t(W.invalid)}<div style="margin-top:6px">${t(W.data)}:</div><textarea data-i="${i}">${esc(b.data)}</textarea><div>${t(W.prev)}: <span class="h">${prevOf(i)}</span></div><div>${t(W.nonce)}: <b>${b.nonce}</b></div><div>${t(W.hash)}: <span class="h">${calc(i)}</span></div><button class="btn small" data-m="${i}" style="margin-top:8px">${t(W.mine)}</button><span class="tr" data-t="${i}"></span></div>`; }).join('');
      $b.querySelectorAll('textarea').forEach(ta => ta.addEventListener('input', () => {
        const i = +ta.dataset.i; B[i].data = ta.value; if (i === 0) { edited = true; if (!ms[0]) { ms[0] = 1; missions(); } }
        const pos = ta.selectionStart; refreshStatus();
        ta.focus(); ta.setSelectionRange(pos, pos);
      }));
      $b.querySelectorAll('[data-m]').forEach(btn => btn.onclick = () => {
        const i = +btn.dataset.m; const n = mineB(i); render();
        el.querySelector(`[data-t="${i}"]`).textContent = ` ${n} ${t(W.tries)}`;
        if (i === 0 && ms[0] && okB(0)) { ms[1] = 1; }
        if (ms[1] && [0, 1, 2].every(okB)) { ms[2] = 1; el.querySelector('.lesson-end').innerHTML = `<div class="fb good">${t(W.chLesson)}</div>`; ctx.done(); }
        missions();
      });
    }
    function refreshStatus() {
      // update validity without re-rendering textareas
      $b.querySelectorAll('.block').forEach((d, i) => { const ok = okB(i); d.classList.toggle('badb', !ok); d.querySelector('b').nextSibling.textContent = ' · ' + (ok ? t(W.valid) : t(W.invalid)); const hs = d.querySelectorAll('.h'); hs[0].textContent = prevOf(i); hs[1].textContent = calc(i); });
    }
    missions(); render();
  }

  window.WIDGETS = { hotspot, bits, password, phish, cloud, ml, chain };
})();
