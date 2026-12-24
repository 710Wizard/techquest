/* v9 Lab tab: safe practice sandboxes that run fully on the device.
   net = network builder, linux = terminal missions, sql = query lab (small built-in SQL engine),
   win = Windows break-fix, desk = help-desk shift simulator. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const L = V9.L;
  const T = {
    title: TL(`Lab|Laboratório|Laboratorio`),
    intro: TL(`Practice on safe copies of real tools. Nothing here can harm your phone or computer, and it all works offline.|Pratique em cópias seguras de ferramentas reais. Nada aqui pode estragar seu celular ou computador, e tudo funciona offline.|Practica en copias seguras de herramientas reales. Nada aquí puede dañar tu teléfono o computadora, y todo funciona sin internet.`),
    done: TL(`Done|Feito|Hecho`), mission: TL(`Mission|Missão|Misión`), check: TL(`Check mission|Conferir missão|Revisar misión`), hint: TL(`💡 Hint|💡 Dica|💡 Pista`), reset: TL(`↺ Reset|↺ Reiniciar|↺ Reiniciar`), next: TL(`Next mission →|Próxima missão →|Siguiente misión →`),
    allDone: TL(`🏆 Lab complete!|🏆 Laboratório concluído!|🏆 ¡Laboratorio completo!`), notYet: TL(`Not fixed yet. Look again!|Ainda não resolveu. Olhe de novo!|Aún no está resuelto. ¡Mira otra vez!`), solved: TL(`✅ Solved!|✅ Resolvido!|✅ ¡Resuelto!`),
    more: TL(`More hands-on games are in the Arcade 🕹️|Mais jogos práticos no Fliperama 🕹️|Más juegos prácticos en el Arcade 🕹️`),
    ip: TL(`IP address|Endereço IP|Dirección IP`), mask: TL(`Subnet mask|Máscara|Máscara`), gw: TL(`Gateway|Gateway|Puerta de enlace`), cable: TL(`Cable plugged in|Cabo conectado|Cable conectado`), dhcp: TL(`Automatic (DHCP)|Automático (DHCP)|Automático (DHCP)`),
    tap: TL(`Tap a device to change its settings.|Toque num aparelho para mudar as configurações.|Toca un equipo para cambiar sus ajustes.`), from: TL(`From|De|Desde`), to: TL(`to|para|a`), internet: TL(`Internet|Internet|Internet`), close: TL(`Close|Fechar|Cerrar`),
    run: TL(`Run|Executar|Ejecutar`), rows: TL(`rows|linhas|filas`), tables: TL(`Tables|Tabelas|Tablas`), sample: TL(`Practice data. City numbers are rounded from the IBGE 2022 census.|Dados de treino. Os números das cidades são arredondados do Censo IBGE 2022.|Datos de práctica. Las cifras de ciudades están redondeadas del Censo IBGE 2022.`),
    sqlErr: TL(`I couldn't read that query. Pattern: SELECT columns FROM table WHERE … ORDER BY … LIMIT …|Não entendi a consulta. Modelo: SELECT colunas FROM tabela WHERE … ORDER BY … LIMIT …|No entendí la consulta. Modelo: SELECT columnas FROM tabla WHERE … ORDER BY … LIMIT …`),
    tm: TL(`Task Manager|Gerenciador de Tarefas|Administrador de tareas`), su: TL(`Startup apps|Apps de inicialização|Apps de arranque`), dm: TL(`Device Manager|Gerenciador de Dispositivos|Administrador de dispositivos`), ev: TL(`Event Viewer|Visualizador de Eventos|Visor de eventos`),
    end: TL(`End task|Finalizar tarefa|Finalizar tarea`), upd: TL(`Update driver|Atualizar driver|Actualizar controlador`), dis: TL(`Disable|Desativar|Desactivar`), en: TL(`Enable|Ativar|Activar`), impact: TL(`Impact|Impacto|Impacto`), stat: TL(`Status|Status|Estado`), tapSw: TL(`Tap a switch to enable or disable an app at start-up. Disabled apps are not deleted.|Toque no botão para ativar ou desativar um app ao ligar. Apps desativados não são apagados.|Toca el interruptor para activar o desactivar una app al arrancar. Las apps desactivadas no se borran.`), onS: TL(`On|Ativo|Activo`), offS: TL(`Off|Inativo|Inactivo`), boot: TL(`Estimated start-up time|Tempo estimado para ligar|Tiempo estimado de arranque`), keepAv: TL(`Keep the antivirus on: it protects the PC and only adds a few seconds.|Mantenha o antivírus ligado: ele protege o PC e só adiciona alguns segundos.|Mantén el antivirus activado: protege la PC y solo suma unos segundos.`), keepDrv: TL(`Keep drivers on: without the audio driver there is no sound.|Mantenha os drivers ligados: sem o driver de áudio não há som.|Mantén los controladores activados: sin el de audio no hay sonido.`),
    wrongEnd: TL(`⛔ Windows needs that one! Ending it can crash the PC.|⛔ O Windows precisa desse! Finalizar pode travar o PC.|⛔ ¡Windows necesita ese! Finalizarlo puede colgar la PC.`), fine: TL(`That one is working fine.|Esse está funcionando bem.|Ese funciona bien.`),
    shiftT: TL(`Your shift starts at 08:00. Five tickets are waiting. Each one takes 20 minutes. Open the most urgent first!|Seu turno começa às 08:00. Cinco chamados estão esperando. Cada um leva 20 minutos. Abra o mais urgente primeiro!|Tu turno empieza a las 08:00. Hay cinco tickets esperando. Cada uno toma 20 minutos. ¡Abre el más urgente primero!`),
    pri: TL(`1. Set the priority|1. Defina a prioridade|1. Asigna la prioridad`), act: TL(`2. Choose the action|2. Escolha a ação|2. Elige la acción`), note: TL(`3. Choose the best ticket note|3. Escolha a melhor nota do chamado|3. Elige la mejor nota del ticket`),
    sla: TL(`SLA|SLA|SLA`), met: TL(`met|cumprido|cumplido`), miss: TL(`missed|estourado|incumplido`), report: TL(`Shift report|Relatório do turno|Informe del turno`), again: TL(`Play again|Jogar de novo|Jugar de nuevo`), clock: TL(`Clock|Relógio|Reloj`),
    scoreP: TL(`Priority|Prioridade|Prioridad`), scoreA: TL(`Action|Ação|Acción`), scoreN: TL(`Note|Nota|Nota`),
  };
  const LABS = V9.LABS;
  const finish = (A, id) => { const S = A.S; S.lab = S.lab || {}; const first = !S.lab[id]; S.lab[id] = 1; A.save(); V9.markToday(A); A.play('win'); A.confetti && A.confetti(); if (first) A.addXP(30); A.check && A.check(); };
  const LIC = { code: 'code', net: 'network', linux: 'terminal', sql: 'database', win: 'window', desk: 'headset', drive: 'folder', rma: 'tag', ios: 'router', vm: 'server', soho: 'wifi', ntool: 'gear', srv: 'rack', mdm: 'devices', sheet: 'table', azure: 'cloud', phone: 'devices', mac: 'window', printer: 'printer', ml: 'ai', prompt: 'chat', crypto: 'lock', logs: 'shield', entra: 'users', apple: 'devices', risk: 'shield', cloudops: 'cloud', sandbox: 'rack', itsm: 'headset' };
  const labIc = (id, sz) => `<span class="arc-emo lab-ic">${UIC(LIC[id] || 'lab', sz || 28)}</span>`;
  V9.labIc = labIc;
  const shell = ($app, A, lab, inner) => { $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="lab">${A.t(L.back)}</button></div><div class="game-head">${labIc(Object.keys(LABS).find(k => LABS[k] === lab), 32)}<div><h1>${A.esc(A.t(lab.t))}</h1><p>${A.esc(A.t(lab.d))}</p></div></div><div class="act lab-stage">${inner}</div></div>`; return $app.querySelector('.lab-stage'); };

  const LCAT = [
    { k: 'support', ic: 'headset', c: '#B45309', t: TL(`Help desk and support|Suporte e help desk|Soporte y mesa de ayuda`), ids: ['desk', 'win', 'drive', 'printer', 'rma', 'itsm', 'sheet'] },
    { k: 'devices', ic: 'devices', c: '#7C3AED', t: TL(`Mac, mobile and device management|Mac, celulares e gestão de dispositivos|Mac, móviles y gestión de dispositivos`), ids: ['mac', 'phone', 'mdm', 'apple'] },
    { k: 'network', ic: 'network', c: '#1D4ED8', t: TL(`Networking|Redes|Redes`), ids: ['net', 'soho', 'ntool', 'ios'] },
    { k: 'servers', ic: 'server', c: '#0F766E', t: TL(`Linux, servers and virtualization|Linux, servidores e virtualização|Linux, servidores y virtualización`), ids: ['linux', 'vm', 'srv', 'sandbox'] },
    { k: 'cloud', ic: 'cloud', c: '#0E7490', t: TL(`Cloud and identity|Nuvem e identidade|Nube e identidad`), ids: ['azure', 'cloudops', 'entra'] },
    { k: 'security', ic: 'shield', c: '#BE123C', t: TL(`Security|Segurança|Seguridad`), ids: ['logs', 'crypto', 'risk'] },
    { k: 'code', ic: 'code', c: '#4338CA', t: TL(`Code, data and AI|Código, dados e IA|Código, datos e IA`), ids: ['code', 'sql', 'ml', 'prompt'] },
  ];
  const LT = { all: TL(`All|Todos|Todos`), find: TL(`Search labs…|Buscar laboratórios…|Buscar laboratorios…`), none: TL(`No lab matches that search.|Nenhum laboratório corresponde à busca.|Ningún laboratorio coincide con la búsqueda.`), of: TL(`done|feitos|hechos`) };
  function labHome($app, A) {
    const S = A.S; S.lab = S.lab || {};
    const known = new Set(LCAT.flatMap(c => c.ids));
    const extra = Object.keys(LABS).filter(id => !known.has(id));
    const cats = LCAT.map(c => Object.assign({}, c, { ids: c.ids.filter(id => LABS[id]).concat(c.k === 'support' ? extra : []) })).filter(c => c.ids.length);
    let cur = cats.some(c => c.k === S.labCat) ? S.labCat : 'all', q = '';
    const norm = x => String(x || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    const card = id => { const b = LABS[id]; return `<button class="arc lab-card" data-go="lab-${id}">${labIc(id, 24)}<span class="lab-tx"><b>${A.esc(A.t(b.t))}</b><small>${A.esc(A.t(b.d))}</small></span><span class="arc-st">${S.lab[id] ? '🏆' : '+30 XP'}</span></button>`; };
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.t(L.home)}</button></div><h1>${A.t(T.title)}</h1><p class="lead">${A.t(T.intro)}</p>
      <input class="search lab-q" type="search" placeholder="${A.esc(A.t(LT.find))}" aria-label="${A.esc(A.t(LT.find))}" autocomplete="off">
      <div class="lab-cats" role="tablist"></div><div class="lab-list"></div>
      ${A.LABPAGE && /^https?:$/.test(location.protocol) ? `<a class="lib-link lab-full" href="lab/">${UIC('terminal', 20)}<span><b>${A.t(TL(`Lab workspace|Bancada do Laboratório|Espacio del Laboratorio`))}</b><small>${A.t(TL(`Write and run your own code, plus Linux, Windows, macOS and security practice|Escreva e rode seu próprio código, além de prática em Linux, Windows, macOS e segurança|Escribe y ejecuta tu propio código, además de práctica en Linux, Windows, macOS y seguridad`))}</small></span><span aria-hidden="true">→</span></a>` : ''}
      <p style="margin-top:18px"><button class="btn ghost" data-go="arcade">${A.t(T.more)}</button></p></div>`;
    const $cats = $app.querySelector('.lab-cats'), $list = $app.querySelector('.lab-list');
    const done = ids => ids.filter(id => S.lab[id]).length;
    function draw() {
      const total = Object.keys(LABS).length;
      $cats.innerHTML = [`<button class="lab-cat ${cur === 'all' ? 'on' : ''}" role="tab" aria-selected="${cur === 'all'}" data-k="all" style="--c:#475569">${A.t(LT.all)} <span>${total}</span></button>`].concat(cats.map(c => `<button class="lab-cat ${cur === c.k ? 'on' : ''}" role="tab" aria-selected="${cur === c.k}" data-k="${c.k}" style="--c:${c.c}">${UIC(c.ic, 16)} ${A.esc(A.t(c.t))} <span>${c.ids.length}</span></button>`)).join('');
      $cats.querySelectorAll('.lab-cat').forEach(b => b.onclick = () => { cur = b.dataset.k; S.labCat = cur; A.save(); A.play && A.play('click'); draw(); });
      const words = norm(q).split(/\s+/).filter(Boolean);
      const hit = id => !words.length || words.every(w => norm(A.t(LABS[id].t) + ' ' + A.t(LABS[id].d)).includes(w));
      const groups = cats.filter(c => cur === 'all' || words.length || c.k === cur).map(c => ({ c, ids: c.ids.filter(hit) })).filter(g => g.ids.length);
      S.hs = S.hs || {}; const forceOpen = words.length || cur !== 'all' || groups.length === 1;
      $list.innerHTML = groups.length ? groups.map(g => `<details class="lab-grp fold" data-k="${g.c.k}" style="--c:${g.c.c}" ${forceOpen || S.hs['lab:' + g.c.k] ? 'open' : ''}><summary class="fold-h"><h2><span class="lab-gic">${UIC(g.c.ic, 18)}</span>${A.esc(A.t(g.c.t))}<small>${done(g.c.ids)}/${g.c.ids.length} ${A.t(LT.of)}</small></h2><span class="hs-chev" aria-hidden="true"></span></summary><div class="lab-cards">${g.ids.map(card).join('')}</div></details>`).join('') : `<p class="panel">${A.t(LT.none)}</p>`;
      if (!forceOpen) $list.querySelectorAll('details.lab-grp').forEach(d => d.addEventListener('toggle', () => { S.hs['lab:' + d.dataset.k] = d.open ? 1 : 0; A.save(); }));
      A.bindGo($list);
    }
    $app.querySelector('.lab-q').oninput = e => { q = e.target.value; draw(); };
    draw();
  }
  function labRun($app, A, id) { const lab = LABS[id]; if (!lab) { A.go('lab'); return; } lab.run($app, A, lab); A.bindGo($app); }

  // Generic mission runner: missions = [{t, hint, setup(), check() -> bool}]
  function missions(el, A, id, M, drawBody) {
    let cur = 0, showHint = false;
    const draw = () => {
      if (cur >= M.length) { el.innerHTML = `<div class="sortcard">${A.t(T.allDone)}</div><p><button class="btn ghost lab-again">${A.t(T.again)}</button></p>`; el.querySelector('.lab-again').onclick = () => { cur = 0; M[0].setup && M[0].setup(); draw(); }; finish(A, id); return; }
      const m = M[cur];
      el.innerHTML = `<div class="lab-m"><small>${A.t(T.mission)} ${cur + 1}/${M.length}</small><b>${A.t(m.t)}</b>${showHint ? `<p class="lab-hint">💡 ${A.t(m.hint)}</p>` : ''}</div><div class="lab-body"></div><div class="row lab-bar"><button class="btn lab-check">${A.t(T.check)}</button><button class="btn small ghost lab-hintb">${A.t(T.hint)}</button><button class="btn small ghost lab-reset">${A.t(T.reset)}</button></div><div class="fbx" aria-live="polite"></div>`;
      drawBody(el.querySelector('.lab-body'), m, draw);
      el.querySelector('.lab-hintb').onclick = () => { showHint = true; draw(); };
      el.querySelector('.lab-reset').onclick = () => { m.setup && m.setup(true); draw(); };
      if (V9.reportDialog && !el.querySelector('.lab-rep')) { const rb = document.createElement('p'); rb.className = 'lab-repw'; rb.innerHTML = `<button class="link-btn lab-rep">${UIC('chat', 15)} ${A.t(['Report a problem with this lab', 'Relatar um problema neste laboratório', 'Reportar un problema en este laboratorio'])}</button>`; el.appendChild(rb); rb.querySelector('.lab-rep').onclick = () => V9.reportDialog(A, '#lab-' + id + ' · ' + (cur + 1)); }
      el.querySelector('.lab-check').onclick = () => {
        const ok = m.check(); A.play(ok ? 'ok' : 'bad');
        el.querySelector('.fbx').innerHTML = ok ? `<div class="fb good">${A.t(T.solved)} ${m.win ? A.t(m.win) : ''}</div><p><button class="btn lab-next">${A.t(T.next)}</button></p>` : `<div class="fb bad">${A.t(T.notYet)}${m.why ? ' ' + A.t(m.why()) : ''}</div>`;
        const nb = el.querySelector('.lab-next'); if (nb) nb.onclick = () => { cur++; showHint = false; if (M[cur] && M[cur].setup) M[cur].setup(); draw(); };
      };
    };
    M[0].setup && M[0].setup(); draw();
  }

  // ======================= NETWORK BUILDER =======================
  const ROUTER = '192.168.1.1';
  const ipOK = s => { const p = String(s || '').trim().split('.'); return p.length === 4 && p.every(x => /^\d{1,3}$/.test(x) && +x <= 255); };
  const ipN = s => s.trim().split('.').reduce((a, x) => (a * 256 + +x), 0);
  const sameNet = (a, b, mask) => ipOK(a) && ipOK(b) && ipOK(mask) && Math.floor(ipN(a) / 1) >= 0 && ((ipN(a) & ipN(mask)) >>> 0) === ((ipN(b) & ipN(mask)) >>> 0);
  function NetSim() {
    const dev = [];
    const eff = d => { // effective settings after DHCP
      if (!d.dhcp) return { ip: d.ip, mask: d.mask, gw: d.gw };
      if (!d.cable) return { ip: '169.254.' + (10 + dev.indexOf(d)) + '.7', mask: '255.255.0.0', gw: '' };
      return { ip: '192.168.1.' + (100 + dev.indexOf(d)), mask: '255.255.255.0', gw: ROUTER };
    };
    const dup = d => { const e = eff(d).ip; return dev.some(o => o !== d && eff(o).ip === e) || e === ROUTER; };
    function ping(a, b) { // b = device or 'net'
      const ea = eff(a);
      if (!a.cable) return [false, TL(`${a.name}: the network cable is unplugged.|${a.name}: o cabo de rede está desconectado.|${a.name}: el cable de red está desconectado.`)];
      if (!ipOK(ea.ip) || !ipOK(ea.mask)) return [false, TL(`${a.name} has no valid IP address or mask.|${a.name} não tem IP ou máscara válidos.|${a.name} no tiene IP o máscara válidos.`)];
      if (dup(a)) return [false, TL(`IP address conflict: another device also uses ${ea.ip}.|Conflito de IP: outro aparelho também usa ${ea.ip}.|Conflicto de IP: otro equipo también usa ${ea.ip}.`)];
      if (b === 'net') {
        if (ea.gw !== ROUTER) return [false, TL(`${a.name} sends internet traffic to gateway "${ea.gw || '—'}", but the router is ${ROUTER}.|${a.name} manda o tráfego da internet para o gateway "${ea.gw || '—'}", mas o roteador é ${ROUTER}.|${a.name} envía el tráfico de internet a la puerta "${ea.gw || '—'}", pero el router es ${ROUTER}.`)];
        if (!sameNet(ea.ip, ROUTER, ea.mask)) return [false, TL(`${a.name} (${ea.ip}) is not in the router's network (192.168.1.x).|${a.name} (${ea.ip}) não está na rede do roteador (192.168.1.x).|${a.name} (${ea.ip}) no está en la red del router (192.168.1.x).`)];
        return [true, TL(`Reply from 8.8.8.8: time=24ms ✅|Resposta de 8.8.8.8: tempo=24ms ✅|Respuesta desde 8.8.8.8: tiempo=24ms ✅`)];
      }
      const eb = eff(b);
      if (!b.cable) return [false, TL(`${b.name}: the network cable is unplugged.|${b.name}: o cabo de rede está desconectado.|${b.name}: el cable de red está desconectado.`)];
      if (!ipOK(eb.ip)) return [false, TL(`${b.name} has no valid IP address.|${b.name} não tem IP válido.|${b.name} no tiene IP válida.`)];
      if (dup(b)) return [false, TL(`IP address conflict on ${eb.ip}.|Conflito de IP em ${eb.ip}.|Conflicto de IP en ${eb.ip}.`)];
      if (!sameNet(ea.ip, eb.ip, ea.mask) || !sameNet(ea.ip, eb.ip, eb.mask)) return [false, TL(`${a.name} (${ea.ip}) and ${b.name} (${eb.ip}) are in different networks. Request timed out.|${a.name} (${ea.ip}) e ${b.name} (${eb.ip}) estão em redes diferentes. Tempo esgotado.|${a.name} (${ea.ip}) y ${b.name} (${eb.ip}) están en redes distintas. Tiempo agotado.`)];
      return [true, TL(`Reply from ${eb.ip}: time<1ms ✅|Resposta de ${eb.ip}: tempo<1ms ✅|Respuesta desde ${eb.ip}: tiempo<1ms ✅`)];
    }
    const set = list => { dev.length = 0; list.forEach(d => dev.push(Object.assign({ mask: '255.255.255.0', gw: ROUTER, cable: true, dhcp: false }, d))); };
    return { dev, eff, ping, set, get: id => dev.find(d => d.id === id) };
  }
  V9.NetSim = NetSim;
  const BASE = () => [{ id: 'pc1', ic: '💻', name: 'PC-1', ip: '192.168.1.10' }, { id: 'pc2', ic: '💻', name: 'PC-2', ip: '192.168.1.11' }, { id: 'pc3', ic: '🖥️', name: 'PC-3', ip: '192.168.1.12' }, { id: 'prn', ic: '🖨️', name: 'Printer', ip: '192.168.1.50' }];
  LABS.net = { ic: '🌐', t: TL(`Network builder|Construtor de redes|Constructor de redes`), d: TL(`Set IP addresses, plug cables and ping until everything talks.|Configure IPs, conecte cabos e faça ping até tudo conversar.|Configura IP, conecta cables y haz ping hasta que todo se hable.`),
    run($app, A, lab) {
      const N = NetSim(); let sel = null, out = null, pf = 'pc1', pt = 'prn';
      const mod = (f) => () => { const l = BASE(); f(l); N.set(l); sel = null; out = null; };
      const ok = (a, b) => N.ping(N.get(a), b === 'net' ? 'net' : N.get(b))[0];
      const M = [
        { t: TL(`PC-3 can't print. Find out why and fix it.|O PC-3 não imprime. Descubra o motivo e conserte.|La PC-3 no imprime. Averigua por qué y arréglalo.`), hint: TL(`Ping from PC-3 to the Printer. With mask 255.255.255.0, the first three numbers of both IPs must match.|Faça ping do PC-3 para a Impressora. Com máscara 255.255.255.0, os três primeiros números dos dois IPs precisam ser iguais.|Haz ping de PC-3 a la Impresora. Con máscara 255.255.255.0, los tres primeros números de ambas IP deben coincidir.`), setup: mod(l => { l[2].ip = '192.168.2.30'; }), check: () => ok('pc3', 'prn'), win: TL(`Same network = they can talk.|Mesma rede = conseguem conversar.|Misma red = pueden hablarse.`) },
        { t: TL(`PC-2 shows a 169.254 address and has no internet.|O PC-2 mostra um endereço 169.254 e está sem internet.|La PC-2 muestra una dirección 169.254 y no tiene internet.`), hint: TL(`169.254 means DHCP did not answer. Is the cable plugged in?|169.254 significa que o DHCP não respondeu. O cabo está conectado?|169.254 significa que DHCP no respondió. ¿Está conectado el cable?`), setup: mod(l => { l[1].dhcp = true; l[1].cable = false; }), check: () => ok('pc2', 'net'), win: TL(`With the cable in, DHCP gave it a real address.|Com o cabo conectado, o DHCP deu um endereço de verdade.|Con el cable conectado, DHCP le dio una dirección real.`) },
        { t: TL(`PC-1 can print but can't open any website.|O PC-1 imprime mas não abre nenhum site.|La PC-1 imprime pero no abre ningún sitio web.`), hint: TL(`Local works, internet doesn't: check the gateway. The router is 192.168.1.1.|Local funciona, internet não: confira o gateway. O roteador é 192.168.1.1.|Local funciona, internet no: revisa la puerta de enlace. El router es 192.168.1.1.`), setup: mod(l => { l[0].gw = '192.168.1.254'; }), check: () => ok('pc1', 'net') && ok('pc1', 'prn'), win: TL(`The gateway is the door to other networks.|O gateway é a porta para outras redes.|La puerta de enlace es la puerta a otras redes.`) },
        { t: TL(`Windows warns "IP address conflict". Make every device reach the printer and the internet.|O Windows avisa "conflito de endereço IP". Faça todos os aparelhos alcançarem a impressora e a internet.|Windows avisa "conflicto de dirección IP". Haz que todos los equipos alcancen la impresora e internet.`), hint: TL(`Two devices have the same IP. Give one of them a free address like 192.168.1.20.|Dois aparelhos têm o mesmo IP. Dê a um deles um endereço livre como 192.168.1.20.|Dos equipos tienen la misma IP. Dale a uno una dirección libre como 192.168.1.20.`), setup: mod(l => { l[0].ip = '192.168.1.50'; }), check: () => ['pc1', 'pc2', 'pc3'].every(p => ok(p, 'prn') && ok(p, 'net')) && ok('prn', 'net') },
        { t: TL(`A new PC-3 arrived with no settings. Set it up by hand (no DHCP) so it prints and reaches the internet.|Chegou um PC-3 novo sem configuração. Configure na mão (sem DHCP) para imprimir e acessar a internet.|Llegó una PC-3 nueva sin ajustes. Configúrala a mano (sin DHCP) para que imprima y llegue a internet.`), hint: TL(`IP 192.168.1.x (not used by others), mask 255.255.255.0, gateway 192.168.1.1.|IP 192.168.1.x (livre), máscara 255.255.255.0, gateway 192.168.1.1.|IP 192.168.1.x (libre), máscara 255.255.255.0, puerta 192.168.1.1.`), setup: mod(l => { l[2].ip = ''; l[2].mask = ''; l[2].gw = ''; }), check: () => !N.get('pc3').dhcp && ok('pc3', 'prn') && ok('pc3', 'net') },
      ];
      const el = shell($app, A, lab, '');
      missions(el, A, 'net', M, (body, m, redraw) => {
        const dv = id => N.get(id);
        const paint = () => {
          body.innerHTML = `<p class="inst">${A.t(T.tap)}</p><div class="net-board"><div class="net-top"><div class="net-dev fixed"><span>☁️</span><b>${A.t(T.internet)}</b></div><div class="net-dev fixed"><span>${window.TQ_EMO ? TQ_EMO('@router', 34) : '📡'}</span><b>Router</b><small>${ROUTER}</small></div><div class="net-dev fixed"><span>${window.TQ_EMO ? TQ_EMO('@switch', 34) : '🔀'}</span><b>Switch</b></div></div><div class="net-row">${N.dev.map(d => { const e = N.eff(d); return `<button class="net-dev ${sel === d.id ? 'sel' : ''} ${d.cable ? '' : 'off'}" data-d="${d.id}"><i class="net-wire"></i><span>${d.ic}</span><b>${d.name}</b><small>${e.ip || '—'}</small></button>`; }).join('')}</div></div>
            ${sel ? (() => { const d = dv(sel); return `<div class="net-edit" data-for="${d.id}"><b>${d.ic} ${d.name}</b><label class="net-ck"><input type="checkbox" class="ne-cable" ${d.cable ? 'checked' : ''}> 🔌 ${A.t(T.cable)}</label><label class="net-ck"><input type="checkbox" class="ne-dhcp" ${d.dhcp ? 'checked' : ''}> ${A.t(T.dhcp)}</label><label>${A.t(T.ip)}<input class="ne-ip" inputmode="decimal" value="${A.esc(d.dhcp ? N.eff(d).ip : d.ip)}" ${d.dhcp ? 'disabled' : ''}></label><label>${A.t(T.mask)}<input class="ne-mask" inputmode="decimal" value="${A.esc(d.dhcp ? N.eff(d).mask : d.mask)}" ${d.dhcp ? 'disabled' : ''}></label><label>${A.t(T.gw)}<input class="ne-gw" inputmode="decimal" value="${A.esc(d.dhcp ? N.eff(d).gw : d.gw)}" ${d.dhcp ? 'disabled' : ''}></label><button class="btn small ne-ok">${A.t(T.close)}</button></div>`; })() : ''}
            <div class="net-ping"><b>ping</b> ${A.t(T.from)} <select class="np-f">${N.dev.map(d => `<option value="${d.id}" ${pf === d.id ? 'selected' : ''}>${d.name}</option>`).join('')}</select> ${A.t(T.to)} <select class="np-t">${N.dev.map(d => `<option value="${d.id}" ${pt === d.id ? 'selected' : ''}>${d.name}</option>`).join('')}<option value="net" ${pt === 'net' ? 'selected' : ''}>${A.t(T.internet)} (8.8.8.8)</option></select> <button class="btn small np-go">ping</button></div>
            ${out ? `<pre class="net-out ${out[0] ? 'ok' : 'no'}">${A.esc(A.t(out[1]))}</pre>` : ''}`;
          body.querySelectorAll('[data-d]').forEach(b => b.onclick = () => { sel = sel === b.dataset.d ? null : b.dataset.d; paint(); });
          const ed = body.querySelector('.net-edit');
          if (ed) { const d = dv(sel); const save = () => { if (!d.dhcp) { d.ip = ed.querySelector('.ne-ip').value.trim(); d.mask = ed.querySelector('.ne-mask').value.trim(); d.gw = ed.querySelector('.ne-gw').value.trim(); } };
            ed.querySelectorAll('input:not([type=checkbox])').forEach(i => i.oninput = save);
            ed.querySelector('.ne-cable').onchange = e => { save(); d.cable = e.target.checked; paint(); };
            ed.querySelector('.ne-dhcp').onchange = e => { save(); d.dhcp = e.target.checked; if (!d.dhcp && !ipOK(d.ip)) { d.ip = ''; } paint(); };
            ed.querySelector('.ne-ok').onclick = () => { save(); sel = null; paint(); }; }
          body.querySelector('.np-f').onchange = e => { pf = e.target.value; }; body.querySelector('.np-t').onchange = e => { pt = e.target.value; };
          body.querySelector('.np-go').onclick = () => { if (pf === pt) pt = 'net'; out = N.ping(dv(pf), pt === 'net' ? 'net' : dv(pt)); A.play(out[0] ? 'ok' : 'bad'); paint(); };
        };
        paint();
      });
    } };

  // ======================= LINUX TERMINAL =======================
  LABS.linux = { ic: '🐧', t: TL(`Linux terminal|Terminal Linux|Terminal Linux`), d: TL(`Files, folders and permissions in a safe practice shell.|Arquivos, pastas e permissões num terminal de treino seguro.|Archivos, carpetas y permisos en una terminal de práctica segura.`),
    run($app, A, lab) {
      const el = shell($app, A, lab, '<div class="body"></div>');
      const m = (t, re, hint, x) => Object.assign({ t: TL(t), re, hint }, x || {});
      const cfg = { type: 'terminal', shell: 'bash', missions: [
        m(`Where am I? Print the current folder.|Onde estou? Mostre a pasta atual.|¿Dónde estoy? Muestra la carpeta actual.`, '^pwd', 'pwd'),
        m(`List the files here, with details.|Liste os arquivos daqui, com detalhes.|Lista los archivos de aquí, con detalles.`, '^ls\\s+-', 'ls -l'),
        m(`Go into the Documents folder.|Entre na pasta Documents.|Entra a la carpeta Documents.`, '^cd\\s', 'cd Documents', { cwd: 'Documents' }),
        m(`Read the file notes.txt.|Leia o arquivo notes.txt.|Lee el archivo notes.txt.`, '^cat\\s+notes', 'cat notes.txt'),
        m(`Make a folder called backup.|Crie uma pasta chamada backup.|Crea una carpeta llamada backup.`, '^mkdir\\s', 'mkdir backup', { exists: 'Documents/backup' }),
        m(`Copy notes.txt into backup.|Copie notes.txt para backup.|Copia notes.txt a backup.`, '^cp\\s', 'cp notes.txt backup/', { exists: 'Documents/backup/notes.txt' }),
        m(`Find the word "copies" inside notes.txt.|Ache a palavra "copies" dentro de notes.txt.|Busca la palabra "copies" dentro de notes.txt.`, '^grep\\s', 'grep copies notes.txt'),
        m(`Go back up one folder.|Volte uma pasta.|Sube una carpeta.`, '^cd\\s+\\.\\.', 'cd ..'),
        m(`Make the script hello.sh runnable.|Deixe o script hello.sh executável.|Haz ejecutable el script hello.sh.`, '^chmod\\s+(\\+x|u\\+x|7\\d\\d)\\s+hello', 'chmod +x hello.sh'),
        m(`Check the network: ping the router 192.168.1.1.|Teste a rede: faça ping no roteador 192.168.1.1.|Prueba la red: haz ping al router 192.168.1.1.`, '^ping\\s', 'ping 192.168.1.1'),
      ] };
      A.renderAct(el.querySelector('.body'), cfg, () => finish(A, 'linux'), 'lab-linux');
    } };

  // ======================= SQL LAB (tiny engine) =======================
  const DB = {
    produtos: [[1, 'Mouse', 'perifericos', 35, 40], [2, 'Teclado', 'perifericos', 80, 25], [3, 'Monitor 24', 'telas', 650, 8], [4, 'SSD 480GB', 'armazenamento', 220, 15], [5, 'Pendrive 64GB', 'armazenamento', 30, 60], [6, 'Cabo de rede 5m', 'redes', 18, 100], [7, 'Roteador Wi-Fi 6', 'redes', 260, 12], [8, 'Webcam', 'perifericos', 120, 0], [9, 'Notebook usado', 'computadores', 1400, 3], [10, 'Fonte 500W', 'pecas', 190, 9]].map(r => ({ id: r[0], nome: r[1], categoria: r[2], preco: r[3], estoque: r[4] })),
    cidades: [['Sao Paulo', 'SP', 11.5], ['Rio de Janeiro', 'RJ', 6.2], ['Brasilia', 'DF', 2.8], ['Fortaleza', 'CE', 2.4], ['Salvador', 'BA', 2.4], ['Belo Horizonte', 'MG', 2.3], ['Manaus', 'AM', 2.1], ['Curitiba', 'PR', 1.8], ['Recife', 'PE', 1.5], ['Goiania', 'GO', 1.4]].map(r => ({ nome: r[0], uf: r[1], populacao_milhoes: r[2] })),
  };
  function sql(q) {
    const m = /^\s*select\s+(.+?)\s+from\s+(\w+)(?:\s+where\s+(.+?))?(?:\s+group\s+by\s+(\w+))?(?:\s+order\s+by\s+(\w+)(?:\s+(asc|desc))?)?(?:\s+limit\s+(\d+))?\s*;?\s*$/i.exec(q.replace(/\s+/g, ' '));
    if (!m) throw new Error('syntax');
    const tb = DB[m[2].toLowerCase()]; if (!tb) throw new Error('table');
    const val = s => { s = s.trim(); const q2 = /^'(.*)'$|^"(.*)"$/.exec(s); return q2 ? (q2[1] !== undefined ? q2[1] : q2[2]) : (isNaN(+s) ? s : +s); };
    const cond = c => { const k = /^(\w+)\s*(=|!=|<>|>=|<=|>|<|like)\s*(.+)$/i.exec(c.trim()); if (!k) throw new Error('where'); const col = k[1].toLowerCase(), op = k[2].toLowerCase(), v = val(k[3]);
      return r => { if (!(col in r)) throw new Error('column'); const a = r[col]; const eq = (x, y) => String(x).toLowerCase() === String(y).toLowerCase();
        return op === '=' ? eq(a, v) : op === '!=' || op === '<>' ? !eq(a, v) : op === '>' ? a > v : op === '<' ? a < v : op === '>=' ? a >= v : op === '<=' ? a <= v : new RegExp('^' + String(v).replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/%/g, '.*').replace(/_/g, '.') + '$', 'i').test(String(a)); }; };
    let rows = tb.slice();
    if (m[3]) { const ors = m[3].split(/\s+or\s+/i).map(o => o.split(/\s+and\s+/i).map(cond)); rows = rows.filter(r => ors.some(ands => ands.every(f => f(r)))); }
    const cols = m[1].split(',').map(s => s.trim());
    const agg = c => /^(count|sum|avg|min|max)\s*\(\s*(\*|\w+)\s*\)$/i.exec(c);
    const doAgg = (c, rs) => { const a = agg(c); const fn = a[1].toLowerCase(), col = a[2].toLowerCase(); if (fn === 'count') return rs.length; const v = rs.map(r => { if (!(col in r)) throw new Error('column'); return r[col]; }); if (!v.length) return null; return fn === 'sum' ? v.reduce((x, y) => x + y, 0) : fn === 'avg' ? Math.round(v.reduce((x, y) => x + y, 0) / v.length * 100) / 100 : fn === 'min' ? Math.min(...v) : Math.max(...v); };
    let out;
    if (m[4]) { const g = m[4].toLowerCase(); const groups = {}; rows.forEach(r => { (groups[r[g]] = groups[r[g]] || []).push(r); }); out = Object.keys(groups).map(k => { const o = {}; cols.forEach(c => { o[c.toLowerCase()] = agg(c) ? doAgg(c, groups[k]) : groups[k][0][c.toLowerCase()]; }); return o; }); }
    else if (cols.some(agg)) { const o = {}; cols.forEach(c => { if (!agg(c)) throw new Error('syntax'); o[c.toLowerCase()] = doAgg(c, rows); }); out = [o]; }
    else { if (m[5]) { const k = m[5].toLowerCase(), dir = (m[6] || 'asc').toLowerCase() === 'desc' ? -1 : 1; rows.sort((a, b) => (a[k] > b[k] ? 1 : a[k] < b[k] ? -1 : 0) * dir); }
      out = cols[0] === '*' ? rows : rows.map(r => { const o = {}; cols.forEach(c => { const k = c.toLowerCase(); if (!(k in r)) throw new Error('column'); o[k] = r[k]; }); return o; }); }
    if (m[4] && m[5]) { const k = m[5].toLowerCase(), dir = (m[6] || 'asc').toLowerCase() === 'desc' ? -1 : 1; out.sort((a, b) => (a[k] > b[k] ? 1 : a[k] < b[k] ? -1 : 0) * dir); }
    if (m[7]) out = out.slice(0, +m[7]);
    return out;
  }
  V9.sql = sql;
  LABS.sql = { ic: '🗄️', t: TL(`SQL lab|Laboratório de SQL|Laboratorio de SQL`), d: TL(`Ask a shop's database real questions with SELECT.|Faça perguntas de verdade ao banco de dados de uma loja com SELECT.|Hazle preguntas reales a la base de datos de una tienda con SELECT.`),
    run($app, A, lab) {
      let last = null, text = '', err = null;
      const vals = k => (last || []).map(r => r[k]);
      const M = [
        { t: TL(`Show every column of every product.|Mostre todas as colunas de todos os produtos.|Muestra todas las columnas de todos los productos.`), hint: TL(`SELECT * FROM produtos|SELECT * FROM produtos|SELECT * FROM produtos`), check: () => last && last.length === 10 && 'preco' in last[0] && 'estoque' in last[0] },
        { t: TL(`List only the name and price of products that cost more than 200.|Liste só o nome e o preço dos produtos que custam mais de 200.|Lista solo el nombre y el precio de los productos que cuestan más de 200.`), hint: TL(`SELECT nome, preco FROM produtos WHERE preco > 200|SELECT nome, preco FROM produtos WHERE preco > 200|SELECT nome, preco FROM produtos WHERE preco > 200`), check: () => last && last.length === 4 && Object.keys(last[0]).length === 2 && vals('preco').every(p => p > 200) },
        { t: TL(`Which products are out of stock (estoque is 0)?|Quais produtos estão sem estoque (estoque igual a 0)?|¿Qué productos no tienen stock (estoque igual a 0)?`), hint: TL(`SELECT nome FROM produtos WHERE estoque = 0|SELECT nome FROM produtos WHERE estoque = 0|SELECT nome FROM produtos WHERE estoque = 0`), check: () => last && last.length === 1 && vals('nome')[0] === 'Webcam' },
        { t: TL(`Show the 3 cheapest products, cheapest first.|Mostre os 3 produtos mais baratos, do mais barato ao mais caro.|Muestra los 3 productos más baratos, del más barato al más caro.`), hint: TL(`SELECT nome, preco FROM produtos ORDER BY preco LIMIT 3|SELECT nome, preco FROM produtos ORDER BY preco LIMIT 3|SELECT nome, preco FROM produtos ORDER BY preco LIMIT 3`), check: () => last && last.length === 3 && vals('preco').join() === '18,30,35' },
        { t: TL(`How many products are in the category 'redes'? Use COUNT.|Quantos produtos há na categoria 'redes'? Use COUNT.|¿Cuántos productos hay en la categoría 'redes'? Usa COUNT.`), hint: TL(`SELECT COUNT(*) FROM produtos WHERE categoria = 'redes'|SELECT COUNT(*) FROM produtos WHERE categoria = 'redes'|SELECT COUNT(*) FROM produtos WHERE categoria = 'redes'`), check: () => last && last.length === 1 && Object.values(last[0])[0] === 2 },
        { t: TL(`Count the products in each category.|Conte os produtos de cada categoria.|Cuenta los productos de cada categoría.`), hint: TL(`SELECT categoria, COUNT(*) FROM produtos GROUP BY categoria|SELECT categoria, COUNT(*) FROM produtos GROUP BY categoria|SELECT categoria, COUNT(*) FROM produtos GROUP BY categoria`), check: () => last && last.length === 6 && 'categoria' in last[0] && last.some(r => r.categoria === 'perifericos' && Object.values(r).includes(3)) },
        { t: TL(`In the table cidades, list cities with more than 2.3 million people, biggest first.|Na tabela cidades, liste as cidades com mais de 2,3 milhões de pessoas, da maior para a menor.|En la tabla cidades, lista las ciudades con más de 2,3 millones de personas, de mayor a menor.`), hint: TL(`SELECT nome FROM cidades WHERE populacao_milhoes > 2.3 ORDER BY populacao_milhoes DESC|SELECT nome FROM cidades WHERE populacao_milhoes > 2.3 ORDER BY populacao_milhoes DESC|SELECT nome FROM cidades WHERE populacao_milhoes > 2.3 ORDER BY populacao_milhoes DESC`), check: () => last && last.length === 5 && vals('nome')[0] === 'Sao Paulo' },
      ];
      M.forEach(m => { m.setup = () => { last = null; text = ''; err = null; }; });
      const el = shell($app, A, lab, '');
      missions(el, A, 'sql', M, (body) => {
        const table = rs => !rs.length ? `<p class="muted">0 ${A.t(T.rows)}</p>` : `<div class="sql-res"><table><tr>${Object.keys(rs[0]).map(k => `<th>${A.esc(k)}</th>`).join('')}</tr>${rs.map(r => `<tr>${Object.values(r).map(v => `<td>${A.esc(String(v))}</td>`).join('')}</tr>`).join('')}</table></div><small class="muted">${rs.length} ${A.t(T.rows)}</small>`;
        const paint = () => {
          body.innerHTML = `<details class="sql-sch" open><summary>📋 ${A.t(T.tables)}</summary><p><code>produtos</code> (id, nome, categoria, preco, estoque)</p><p><code>cidades</code> (nome, uf, populacao_milhoes)</p>${A.S.lang === 'pt' ? '' : `<p class="muted" style="font-size:.88rem">${A.t(TL(`🇧🇷 This shop is in Brazil, so its tables use Portuguese names: <b>produtos</b> = products, <b>nome</b> = name, <b>categoria</b> = category, <b>preco</b> = price, <b>estoque</b> = stock, <b>cidades</b> = cities, <b>uf</b> = state, <b>populacao_milhoes</b> = population in millions.|🇧🇷|🇧🇷 Esta tienda está en Brasil, así que sus tablas usan nombres en portugués: <b>produtos</b> = productos, <b>nome</b> = nombre, <b>categoria</b> = categoría, <b>preco</b> = precio, <b>estoque</b> = stock, <b>cidades</b> = ciudades, <b>uf</b> = estado, <b>populacao_milhoes</b> = población en millones.`))}</p>`}<small class="muted">${A.t(T.sample)}</small></details>
            <form class="sql-f"><textarea class="sql-in mono" rows="3" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="SQL" placeholder="SELECT * FROM produtos">${A.esc(text)}</textarea><button class="btn sql-run">▶ ${A.t(T.run)}</button></form>
            ${err ? `<div class="fb bad">${A.t(T.sqlErr)}</div>` : ''}${last ? table(last) : ''}`;
          const ta = body.querySelector('.sql-in'); ta.oninput = () => { text = ta.value; };
          body.querySelector('.sql-f').onsubmit = e => { e.preventDefault(); text = ta.value; try { last = sql(text); err = null; A.play('pop'); } catch (x) { last = null; err = x.message; A.play('bad'); } paint(); };
        };
        paint();
      });
    } };

  // ======================= WINDOWS BREAK-FIX =======================
  LABS.win = { ic: '🪟', t: TL(`Windows break-fix|Conserte o Windows|Repara Windows`), d: TL(`Four broken PCs. Use the Windows tools to find and fix each fault.|Quatro PCs com defeito. Use as ferramentas do Windows para achar e consertar cada falha.|Cuatro PC con fallas. Usa las herramientas de Windows para encontrar y arreglar cada una.`),
    run($app, A, lab) {
      let st, tab = 'tm', msg = null;
      const fresh = () => ({
        proc: [['System', 1, 1], ['explorer.exe', 2, 1], ['svchost.exe', 3, 1], ['msedge.exe', 6, 0], ['Teams.exe', 4, 0], ['MsMpEng.exe (Antivirus)', 2, 1]].map(p => ({ n: p[0], cpu: p[1], sys: p[2] })),
        start: [['Antivirus', 'low', 1, 1], ['Audio driver', 'low', 1, 1], ['OneDrive', 'medium', 1, 0]].map(s => ({ n: s[0], im: s[1], on: s[2], need: s[3] })),
        devs: [['🖥️ Display adapter', 0], ['🔊 Audio device', 0], ['🌐 Network adapter', 0], ['⌨️ Keyboard', 0]].map(d => ({ n: d[0], bad: d[1] })),
        events: [['ℹ️', '08:02', 'Windows Update installed successfully'], ['ℹ️', '08:00', 'System started']], action: null,
      });
      const M = [
        { t: TL(`"My PC is super slow and the fan is screaming."|"Meu PC está lentíssimo e a ventoinha não para."|"Mi PC está lentísima y el ventilador no para."`), hint: TL(`Open Task Manager and sort by CPU in your head: which process is using almost everything? Don't end Windows' own processes.|Abra o Gerenciador de Tarefas: qual processo usa quase toda a CPU? Não finalize processos do próprio Windows.|Abre el Administrador de tareas: ¿qué proceso usa casi toda la CPU? No finalices procesos propios de Windows.`), setup: () => { st = fresh(); st.proc.splice(3, 0, { n: 'free-coins-helper.exe', cpu: 91, sys: 0, bad: 1 }); tab = 'tm'; msg = null; }, check: () => !st.proc.some(p => p.bad) && st.proc.filter(p => p.sys).length === 4, win: TL(`An unknown process eating the CPU is a classic sign of unwanted software. Next: run an antivirus scan.|Processo desconhecido comendo a CPU é sinal clássico de programa indesejado. Depois: rode o antivírus.|Un proceso desconocido devorando la CPU es señal clásica de software no deseado. Luego: pasa el antivirus.`) },
        { t: TL(`"There is no sound since yesterday."|"Estou sem som desde ontem."|"No tengo sonido desde ayer."`), hint: TL(`Device Manager shows a yellow ⚠️ on hardware with a driver problem.|O Gerenciador de Dispositivos mostra um ⚠️ amarelo no hardware com problema de driver.|El Administrador de dispositivos muestra un ⚠️ amarillo en el hardware con problema de controlador.`), setup: () => { st = fresh(); st.devs[1].bad = 1; tab = 'tm'; msg = null; }, check: () => !st.devs.some(d => d.bad) },
        { t: TL(`"It takes 5 minutes to start."|"Leva 5 minutos para ligar."|"Tarda 5 minutos en arrancar."`), hint: TL(`Startup apps: disable the high-impact apps the user doesn't need at boot. Keep the antivirus and drivers on.|Apps de inicialização: desative os de alto impacto que o usuário não precisa ao ligar. Mantenha antivírus e drivers.|Apps de arranque: desactiva las de alto impacto que el usuario no necesita. Mantén antivirus y controladores.`), setup: () => { st = fresh(); st.start.push({ n: 'GameLauncher', im: 'high', on: 1 }, { n: 'MusicStream', im: 'high', on: 1 }, { n: 'ChatApp', im: 'high', on: 1 }, { n: 'PrinterToolbar', im: 'medium', on: 1 }); tab = 'tm'; msg = null; }, check: () => st.start.every(s => s.need ? s.on : (s.im === 'high' ? !s.on : true)), win: TL(`Start-up went from almost 5 minutes to about 1 minute. Disabling a startup app doesn't delete it: the user can still open the game launcher or music app when they want. It just stops loading every time the PC turns on.|O tempo para ligar caiu de quase 5 minutos para cerca de 1 minuto. Desativar um app de inicialização não apaga o app: o usuário ainda pode abrir o launcher de jogos ou o app de música quando quiser. Ele só para de carregar toda vez que o PC liga.|El arranque bajó de casi 5 minutos a cerca de 1 minuto. Desactivar una app de arranque no la borra: el usuario aún puede abrir el lanzador de juegos o la app de música cuando quiera. Solo deja de cargarse cada vez que la PC enciende.`) },
        { t: TL(`"It froze three times last night and a file is damaged."|"Travou três vezes ontem à noite e um arquivo estragou."|"Se congeló tres veces anoche y un archivo se dañó."`), hint: TL(`Event Viewer keeps the history. Read the red errors, then choose what to do.|O Visualizador de Eventos guarda o histórico. Leia os erros vermelhos e escolha o que fazer.|El Visor de eventos guarda el historial. Lee los errores rojos y elige qué hacer.`), setup: () => { st = fresh(); st.events.unshift(['🔴', '23:41', 'Disk: The device \\Device\\Harddisk0 has a bad block'], ['🔴', '23:12', 'Disk: The device \\Device\\Harddisk0 has a bad block'], ['🟡', '22:58', 'Ntfs: A corruption was found in a file system structure on volume C:'], ['🔴', '22:40', 'Disk: The device \\Device\\Harddisk0 has a bad block']); st.ask = 1; tab = 'tm'; msg = null; }, check: () => st.action === 'disk', win: TL(`"Bad block" errors mean the drive is failing: back up first, then replace it.|Erros de "bad block" indicam disco falhando: primeiro backup, depois troca.|Los errores de "bad block" indican disco fallando: primero respaldo, luego reemplazo.`) },
      ];
      const ACTS = [['disk', TL(`Back up the files now and replace the drive|Fazer backup agora e trocar o disco|Respaldar ahora y cambiar el disco`)], ['browser', TL(`Reinstall the web browser|Reinstalar o navegador|Reinstalar el navegador`)], ['ignore', TL(`Ignore it, it was probably an update|Ignorar, deve ter sido atualização|Ignorarlo, seguro fue una actualización`)]];
      const el = shell($app, A, lab, '');
      missions(el, A, 'win', M, (body) => {
        const paint = () => {
          const tabs = [['tm', '📊', T.tm], ['su', '🚀', T.su], ['dm', '🧩', T.dm], ['ev', '🧾', T.ev]];
          let h = '';
          if (tab === 'tm') h = `<table class="win-t"><tr><th>Process</th><th>CPU</th><th></th></tr>${st.proc.map((p, i) => `<tr class="${p.cpu > 50 ? 'hotp' : ''}"><td>${A.esc(p.n)}</td><td>${p.cpu}%</td><td><button class="btn small ghost" data-end="${i}">${A.t(T.end)}</button></td></tr>`).join('')}</table>`;
          if (tab === 'su') { const sec = 25 + st.start.reduce((n, s) => n + (s.on ? ({ high: 75, medium: 15, low: 3 })[s.im] : 0), 0); const mm = `${Math.floor(sec / 60)} min ${String(sec % 60).padStart(2, '0')} s`; h = `<div class="boot ${sec > 120 ? 'slow' : 'fast'}">⏱️ ${A.t(T.boot)}: <b>${mm}</b><i style="width:${Math.min(100, Math.round(sec / 3))}%"></i></div><table class="win-t"><tr><th>App</th><th>${A.t(T.impact)}</th><th>${A.t(T.stat)}</th></tr>${st.start.map((s, i) => `<tr class="${s.on ? '' : 'off'}"><td>${A.esc(s.n)}</td><td class="im-${s.im}">${s.im}</td><td><button class="su-sw ${s.on ? 'on' : ''}" role="switch" aria-checked="${!!s.on}" aria-label="${A.esc(s.n)}" title="${s.on ? A.t(T.dis) : A.t(T.en)}" data-su="${i}"><i></i><span>${s.on ? A.t(T.onS) : A.t(T.offS)}</span></button></td></tr>`).join('')}</table><p class="muted"><small>${A.t(T.tapSw)}</small></p>`; }
          if (tab === 'dm') h = `<ul class="win-d">${st.devs.map((d, i) => `<li>${d.bad ? '⚠️ ' : ''}${d.n} <button class="btn small ghost" data-dm="${i}">${A.t(T.upd)}</button></li>`).join('')}</ul>`;
          if (tab === 'ev') h = `<ul class="win-e">${st.events.map(e => `<li><span>${e[0]}</span><small>${e[1]}</small> ${A.esc(e[2])}</li>`).join('')}</ul>${st.ask ? `<div class="win-a">${ACTS.map(([k, t]) => `<button class="${st.action === k ? 'on' : ''}" data-act="${k}">${A.t(t)}</button>`).join('')}</div>` : ''}`;
          body.innerHTML = `<div class="win"><div class="win-bar">🪟 Windows 11 <small>(practice copy)</small></div><div class="win-tabs" role="tablist">${tabs.map(([k, ic, t]) => `<button role="tab" data-tab="${k}" class="${tab === k ? 'on' : ''}">${ic} ${A.t(t)}</button>`).join('')}</div><div class="win-body">${h}</div>${msg ? `<div class="fb ${msg[0] ? 'good' : 'bad'}">${A.t(msg[1])}</div>` : ''}</div>`;
          body.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => { tab = b.dataset.tab; msg = null; paint(); });
          body.querySelectorAll('[data-end]').forEach(b => b.onclick = () => { const p = st.proc[+b.dataset.end]; if (p.sys) { msg = [0, T.wrongEnd]; A.play('bad'); } else { st.proc.splice(+b.dataset.end, 1); msg = null; A.play('pop'); } paint(); });
          body.querySelectorAll('[data-su]').forEach(b => b.onclick = () => { const s = st.start[+b.dataset.su]; s.on = s.on ? 0 : 1; msg = s.need && !s.on ? [0, /driver/i.test(s.n) ? T.keepDrv : T.keepAv] : null; A.play(msg ? 'bad' : 'click'); paint(); });
          body.querySelectorAll('[data-dm]').forEach(b => b.onclick = () => { const d = st.devs[+b.dataset.dm]; if (d.bad) { d.bad = 0; msg = [1, TL(`Driver updated. The warning is gone.|Driver atualizado. O aviso sumiu.|Controlador actualizado. El aviso desapareció.`)]; A.play('ok'); } else { msg = [0, T.fine]; } paint(); });
          body.querySelectorAll('[data-act]').forEach(b => b.onclick = () => { st.action = b.dataset.act; A.play('click'); paint(); });
        };
        paint();
      });
    } };

  // ======================= HELP-DESK SHIFT =======================
  const P = ['P1', 'P2', 'P3', 'P4']; const SLA = [30, 60, 240, 480];
  const TK = [
    { id: 101, pri: 0, who: 'Loja Centro', s: TL(`Card machines are down in the whole shop. Customers are leaving.|As maquininhas de cartão caíram na loja toda. Os clientes estão indo embora.|Los lectores de tarjeta cayeron en toda la tienda. Los clientes se van.`),
      acts: [[TL(`Send a long email to every employee explaining how card machines connect to the bank, and ask the shop to wait for a reply before doing anything else|Mandar um e-mail longo a todos os funcionários explicando como as maquininhas se conectam ao banco e pedir para a loja esperar uma resposta antes de fazer qualquer coisa|Enviar un correo largo a todos los empleados explicando cómo se conectan los lectores al banco y pedir a la tienda que espere una respuesta antes de hacer nada`), 0], [TL(`Check the shop's router and internet link now, call the provider if it's down|Conferir roteador e link da loja agora e acionar o provedor se estiver fora|Revisar el router y enlace de la tienda ahora y llamar al proveedor si está caído`), 1], [TL(`Ask them to email photos and wait|Pedir fotos por e-mail e aguardar|Pedir fotos por correo y esperar`), 0], [TL(`Schedule a visit for next week|Agendar visita para semana que vem|Agendar visita para la próxima semana`), 0]],
      notes: [[TL(`"Card readers are down at Loja Centro. The staff said they probably pressed something wrong again, so I told the manager to restart everything and call me back tomorrow if it still fails, because I have many other tickets today."|"As maquininhas da Loja Centro caíram. O pessoal disse que provavelmente apertaram algo errado de novo, então mandei o gerente reiniciar tudo e me ligar amanhã se continuar, porque tenho muitos outros chamados hoje."|"Los lectores de Loja Centro cayeron. El personal dijo que seguro apretaron algo mal otra vez, así que le dije al gerente que reinicie todo y me llame mañana si sigue, porque tengo muchos otros tickets hoy."`), 0], [TL(`"All 4 card readers offline at Loja Centro since 07:50. Router WAN light red; provider ticket 5521 opened; shop using backup 4G hotspot, payments working. Manager informed."|"As 4 maquininhas da Loja Centro fora desde 07:50. Luz WAN do roteador vermelha; protocolo 5521 aberto no provedor; loja usando 4G reserva, pagamentos funcionando. Gerente avisado."|"Los 4 lectores de Loja Centro caídos desde 07:50. Luz WAN del router en rojo; ticket 5521 abierto con el proveedor; tienda usando 4G de respaldo, pagos funcionando. Gerente avisado."`), 1], [TL(`"Internet thing. Called someone."|"Negócio de internet. Liguei pra alguém."|"Cosa de internet. Llamé a alguien."`), 0], [TL(`"They always break stuff over there."|"Lá eles sempre quebram tudo."|"Allá siempre rompen todo."`), 0]] },
    { id: 102, pri: 1, who: 'Diretora Paula', s: TL(`Can't join a client video call that starts in 30 minutes. Camera not found.|Não consegue entrar numa videochamada com cliente que começa em 30 minutos. Câmera não encontrada.|No puede entrar a una videollamada con un cliente que empieza en 30 minutos. Cámara no encontrada.`),
      acts: [[TL(`Open a new ticket for the hardware team to order a new 4K camera, a ring light and a better headset for all directors before next quarter|Abrir um chamado para a equipe de hardware comprar uma câmera 4K, um ring light e um headset melhor para todos os diretores antes do próximo trimestre|Abrir un ticket para que el equipo de hardware compre una cámara 4K, un aro de luz y mejores audífonos para todos los directores antes del próximo trimestre`), 0], [TL(`Check the camera privacy switch and app permission, test, and offer a spare webcam|Conferir a trava de privacidade e a permissão do app, testar e oferecer webcam reserva|Revisar el interruptor de privacidad y el permiso de la app, probar y ofrecer una cámara de repuesto`), 1], [TL(`Reinstall Windows|Reinstalar o Windows|Reinstalar Windows`), 0], [TL(`Tell her to use the phone and close the ticket|Mandar usar o celular e fechar o chamado|Decirle que use el teléfono y cerrar el ticket`), 0]],
      notes: [[TL(`"Director could not use the camera before her client call. I explained to her in detail that this happens because people don't read the IT guide, and sent her the 40-page manual."|"A diretora não conseguiu usar a câmera antes da chamada. Expliquei em detalhes que isso acontece porque as pessoas não leem o guia da TI e mandei o manual de 40 páginas."|"La directora no pudo usar la cámara antes de su llamada. Le expliqué en detalle que pasa porque la gente no lee la guía de TI y le envié el manual de 40 páginas."`), 0], [TL(`"Camera blocked by the laptop's privacy shutter. Opened it, tested in Teams OK, user confirmed before her 09:00 call."|"Câmera bloqueada pela trava de privacidade do notebook. Abri, testei no Teams OK, usuária confirmou antes da chamada das 09:00."|"Cámara bloqueada por la tapa de privacidad de la laptop. La abrí, probé en Teams OK, la usuaria confirmó antes de su llamada de las 09:00."`), 1], [TL(`"User didn't know how to open a camera lol"|"Usuária não sabia abrir a câmera kkk"|"La usuaria no sabía abrir la cámara jaja"`), 0], [TL(`"Fixed."|"Resolvido."|"Arreglado."`), 0]] },
    { id: 103, pri: 2, who: 'João (Financeiro)', s: TL(`Excel is slow with one big spreadsheet. He can keep working in the web version.|O Excel está lento com uma planilha grande. Ele consegue continuar na versão web.|Excel va lento con una hoja grande. Puede seguir trabajando en la versión web.`),
      acts: [[TL(`Escalate straight to the security team as a possible virus, take the computer away from the user for a full week of tests, and give him paper forms to use meanwhile|Escalar direto para segurança como possível vírus, tirar o computador do usuário por uma semana de testes e dar formulários de papel enquanto isso|Escalar directo a seguridad como posible virus, quitarle la computadora al usuario una semana para pruebas y darle formularios de papel mientras tanto`), 0], [TL(`Check memory use, update Office, turn off unneeded add-ins|Ver uso de memória, atualizar o Office, desligar suplementos desnecessários|Revisar uso de memoria, actualizar Office, desactivar complementos innecesarios`), 1], [TL(`Escalate to the network team as critical|Escalar para redes como crítico|Escalar a redes como crítico`), 0], [TL(`Buy a new computer today|Comprar um computador novo hoje|Comprar una computadora nueva hoy`), 0]],
      notes: [[TL(`"João's Excel is slow. I think his computer is old and he keeps too many files open, so I told him to stop using big spreadsheets until the company buys new PCs next year."|"O Excel do João está lento. Acho que o computador é velho e ele abre arquivos demais, então falei para parar de usar planilhas grandes até a empresa comprar PCs novos ano que vem."|"El Excel de João va lento. Creo que su computadora es vieja y abre demasiados archivos, así que le dije que deje de usar hojas grandes hasta que la empresa compre PC nuevas el próximo año."`), 0], [TL(`"Excel slow on Budget2026.xlsx (85 MB). RAM at 95%. Disabled 2 unused add-ins and updated Office; file opens in 12 s instead of 70 s. User confirmed."|"Excel lento na Orcamento2026.xlsx (85 MB). RAM em 95%. Desativei 2 suplementos sem uso e atualizei o Office; abre em 12 s em vez de 70 s. Usuário confirmou."|"Excel lento con Presupuesto2026.xlsx (85 MB). RAM al 95%. Desactivé 2 complementos sin uso y actualicé Office; abre en 12 s en vez de 70 s. Usuario confirmó."`), 1], [TL(`"Slow PC. Told him to be patient."|"PC lento. Falei pra ter paciência."|"PC lenta. Le dije que tenga paciencia."`), 0], [TL(`"Did some things, seems better?"|"Fiz umas coisas, parece melhor?"|"Hice unas cosas, ¿parece mejor?"`), 0]] },
    { id: 104, pri: 3, who: 'RH', s: TL(`A new employee starts next Monday and needs a laptop and an account.|Um funcionário novo começa na próxima segunda e precisa de notebook e conta.|Un empleado nuevo empieza el próximo lunes y necesita laptop y cuenta.`),
      acts: [[TL(`Create the account now with a simple shared password, post it in the team chat so everyone can help her on day one, and give her full admin rights to save time later|Criar a conta agora com uma senha simples, postar no grupo da equipe para todos ajudarem no primeiro dia e dar direitos de administrador para economizar tempo depois|Crear la cuenta ahora con una contraseña simple, publicarla en el chat del equipo para que todos ayuden el primer día y darle derechos de administrador para ahorrar tiempo`), 0], [TL(`Follow the onboarding checklist and schedule it this week|Seguir o checklist de entrada e agendar para esta semana|Seguir la lista de ingreso y agendarlo esta semana`), 1], [TL(`Drop everything and do it right now|Largar tudo e fazer agora|Dejar todo y hacerlo ahora`), 0], [TL(`Wait until Monday morning|Esperar até segunda de manhã|Esperar hasta el lunes en la mañana`), 0]],
      notes: [[TL(`"New employee next week. I will see what laptop is free on Monday morning and ask around who knows her manager, then decide what she needs when she arrives at the office."|"Funcionária nova semana que vem. Vou ver qual notebook está livre na segunda de manhã e perguntar quem conhece o gestor dela, aí decido o que ela precisa quando chegar."|"Empleada nueva la próxima semana. Veré qué laptop está libre el lunes en la mañana y preguntaré quién conoce a su jefe, luego decido qué necesita cuando llegue."`), 0], [TL(`"Onboarding for Ana Lima (start Mon 16). Laptop TQ-0412 reserved, account request sent to her manager for approval, setup scheduled Thu 14:00."|"Entrada de Ana Lima (início seg. 16). Notebook TQ-0412 reservado, pedido de conta enviado ao gestor para aprovação, preparação agendada qui. 14:00."|"Ingreso de Ana Lima (inicio lun. 16). Laptop TQ-0412 reservada, solicitud de cuenta enviada a su jefe para aprobación, preparación agendada jue. 14:00."`), 1], [TL(`"New person. Later."|"Pessoa nova. Depois."|"Persona nueva. Luego."`), 0], [TL(`"Account created, password is Welcome123, told everyone in the group chat."|"Conta criada, a senha é Bemvindo123, avisei no grupo."|"Cuenta creada, la contraseña es Bienvenido123, avisé en el grupo."`), 0]] },
    { id: 105, pri: 1, who: 'Vendas (8 pessoas)', s: TL(`The sales team's shared printer shows "offline". They must print contracts before noon.|A impressora da equipe de vendas aparece "offline". Precisam imprimir contratos antes do meio-dia.|La impresora del equipo de ventas aparece "sin conexión". Deben imprimir contratos antes del mediodía.`),
      acts: [[TL(`Uninstall every printer from all eight sales computers, reinstall Windows on the one that sent the last job, and then add the printers back one by one in the afternoon|Desinstalar todas as impressoras dos oito PCs de vendas, reinstalar o Windows no que mandou o último trabalho e depois adicionar as impressoras uma a uma à tarde|Desinstalar todas las impresoras de las ocho PC de ventas, reinstalar Windows en la que envió el último trabajo y luego agregar las impresoras una por una en la tarde`), 0], [TL(`Check power, cable and the printer's IP, restart the print queue, send them to another printer meanwhile|Conferir energia, cabo e IP da impressora, reiniciar a fila, e mandar para outra impressora enquanto isso|Revisar energía, cable e IP de la impresora, reiniciar la cola, y enviarlos a otra impresora mientras tanto`), 1], [TL(`Order a new printer|Encomendar uma impressora nova|Pedir una impresora nueva`), 0], [TL(`Tell them to email the contracts instead and close it|Mandar enviar os contratos por e-mail e fechar|Decirles que envíen los contratos por correo y cerrar`), 0]],
      notes: [[TL(`"The sales printer said offline. I restarted it twice and it came back for a while, so I closed the ticket. If it happens again they should just restart it themselves instead of opening a new ticket every single time."|"A impressora de vendas estava offline. Reiniciei duas vezes e voltou por um tempo, então fechei o chamado. Se acontecer de novo, eles mesmos podem reiniciar em vez de abrir um chamado novo toda vez que isso acontecer."|"La impresora de ventas estaba sin conexión. La reinicié dos veces y volvió un rato, así que cerré el ticket. Si vuelve a pasar, que la reinicien ellos en lugar de abrir un ticket nuevo cada vez que eso pase."`), 0], [TL(`"VND-PRN-01 offline: its IP changed after a router restart. Reserved 192.168.1.50 in DHCP, queue cleared, test page OK. Team printed via FIN-PRN-02 meanwhile. Confirmed by Carla."|"VND-IMP-01 offline: o IP mudou depois que o roteador reiniciou. Reservei 192.168.1.50 no DHCP, fila limpa, página de teste OK. A equipe imprimiu na FIN-IMP-02 enquanto isso. Confirmado pela Carla."|"VND-IMP-01 sin conexión: su IP cambió tras reiniciar el router. Reservé 192.168.1.50 en DHCP, cola limpia, página de prueba OK. El equipo imprimió en FIN-IMP-02 mientras tanto. Confirmado por Carla."`), 1], [TL(`"Printer fixed I think."|"Acho que arrumei a impressora."|"Creo que arreglé la impresora."`), 0], [TL(`"Sales team complains too much."|"O pessoal de vendas reclama demais."|"Los de ventas se quejan demasiado."`), 0]] },
  ];
  V9.DESK = TK;
  LABS.desk = { ic: '🎧', t: TL(`Help-desk shift|Turno no help desk|Turno en la mesa de ayuda`), d: TL(`Work a real queue: pick the order, set priorities, act and write the note. Beat the SLA clock.|Trabalhe uma fila real: escolha a ordem, defina prioridades, aja e escreva a nota. Vença o relógio do SLA.|Trabaja una fila real: elige el orden, asigna prioridades, actúa y escribe la nota. Vence el reloj del SLA.`),
    run($app, A, lab) {
      const el = shell($app, A, lab, '');
      let clock, doneT, cur, pick;
      const hhmm = m => { const t = 8 * 60 + m; return String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0'); };
      const start = () => { clock = 0; doneT = {}; cur = null; pick = {}; inbox(); };
      const inbox = () => {
        const left = TK.filter(t => !doneT[t.id]);
        if (!left.length) return report();
        el.innerHTML = `<p class="inst">${A.t(T.shiftT)}</p><div class="dk-clock">🕗 ${A.t(T.clock)}: <b>${hhmm(clock)}</b></div><div class="dk-in">${TK.map(t => doneT[t.id] ? `<div class="dk-t done"><b>#${t.id}</b> ✅ ${A.esc(t.who)}</div>` : `<button class="dk-t" data-t="${t.id}"><b>#${t.id} · ${A.esc(t.who)}</b><span>${A.esc(A.t(t.s))}</span></button>`).join('')}</div>`;
        el.querySelectorAll('[data-t]').forEach(b => b.onclick = () => { cur = TK.find(t => t.id === +b.dataset.t); pick = {}; ticket(); });
      };
      const ticket = () => {
        const t = cur; const sh = (arr, key) => arr.map((o, i) => `<button class="${pick[key] === i ? 'on' : ''}" data-${key}="${i}">${A.esc(A.t(o[0]))}</button>`).join('');
        if (!t.oa) { t.oa = A.shuffle(t.acts.map((x, i) => i)); t.on = A.shuffle(t.notes.map((x, i) => i)); }
        el.innerHTML = `<div class="dk-clock">🕗 <b>${hhmm(clock)}</b> · #${t.id} · ${A.esc(t.who)}</div><div class="dk-s">${A.esc(A.t(t.s))}</div>
          <h4>${A.t(T.pri)}</h4><div class="dk-p">${P.map((p, i) => `<button class="${pick.p === i ? 'on' : ''}" data-p="${i}">${['🔴', '🟠', '🟡', '🟢'][i]} ${p}</button>`).join('')}</div>
          <h4>${A.t(T.act)}</h4><div class="dk-o">${sh(t.oa.map(i => t.acts[i]), 'a')}</div>
          <h4>${A.t(T.note)}</h4><div class="dk-o">${sh(t.on.map(i => t.notes[i]), 'n')}</div>
          <p><button class="btn dk-ok" ${pick.p === undefined || pick.a === undefined || pick.n === undefined ? 'disabled' : ''}>✔ ${A.t(T.done)} (+20 min)</button></p>`;
        ['p', 'a', 'n'].forEach(k => el.querySelectorAll(`[data-${k}]`).forEach(b => b.onclick = () => { pick[k] = +b.dataset[k]; A.play('click'); ticket(); }));
        el.querySelector('.dk-ok').onclick = () => { clock += 20; doneT[t.id] = { at: clock, p: pick.p === t.pri, a: !!t.acts[t.oa[pick.a]][1], n: !!t.notes[t.on[pick.n]][1], sla: clock <= SLA[t.pri] }; A.play('pop'); inbox(); };
      };
      const report = () => {
        const rs = TK.map(t => Object.assign({ t }, doneT[t.id])); const pts = rs.reduce((s, r) => s + r.p + r.a + r.n + r.sla, 0); const max = TK.length * 4; const pass = pts >= max * 0.75;
        const ic = b => b ? '✅' : '❌';
        el.innerHTML = `<h3>📋 ${A.t(T.report)}: ${pts}/${max}</h3><div class="sql-res"><table><tr><th>#</th><th>${A.t(T.scoreP)}</th><th>${A.t(T.scoreA)}</th><th>${A.t(T.scoreN)}</th><th>${A.t(T.sla)}</th></tr>${rs.map(r => `<tr><td>${r.t.id} <small>(${P[r.t.pri]})</small></td><td>${ic(r.p)}</td><td>${ic(r.a)}</td><td>${ic(r.n)}</td><td>${r.sla ? '✅ ' + A.t(T.met) : '⏰ ' + A.t(T.miss)} <small>${hhmm(r.at)}</small></td></tr>`).join('')}</table></div>
          <div class="fb ${pass ? 'good' : 'bad'}">${pass ? A.t(T.allDone) : A.t(TL(`Tip: handle P1 first, then P2. Good notes say what you found, what you did and who confirmed.|Dica: atenda o P1 primeiro, depois os P2. Boas notas dizem o que você achou, o que fez e quem confirmou.|Consejo: atiende el P1 primero, luego los P2. Las buenas notas dicen qué encontraste, qué hiciste y quién confirmó.`))}</div><p><button class="btn ghost dk-again">${A.t(T.again)}</button></p>`;
        el.querySelector('.dk-again').onclick = () => { TK.forEach(t => { delete t.oa; delete t.on; }); start(); };
        if (pass) finish(A, 'desk'); else A.play('bad');
      };
      start();
    } };

  Object.assign(V9, { labHome, labRun, _lab: { T, finish, shell, missions } });
})();
