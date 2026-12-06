/* TechQuest widget: Set up a router and home network */
(function () {
  const L = {
    inst: ["You just got a new router! Connect the cables, set it up safely, and get every device online.", "Você ganhou um roteador novo! Ligue os cabos, configure com segurança e coloque todos os aparelhos na internet.", "¡Tienes un router nuevo! Conecta los cables, configúralo de forma segura y conecta todos los dispositivos."],
    m: [
      ["Plug an Ethernet cable from the modem into the router's Internet (WAN) port", "Ligue um cabo Ethernet do modem na porta Internet (WAN) do roteador", "Conecta un cable Ethernet del módem al puerto Internet (WAN) del router"],
      ["Plug in the router's power adapter", "Ligue a fonte de energia do roteador", "Conecta el adaptador de corriente del router"],
      ["Connect the desktop PC to a LAN port with an Ethernet cable", "Ligue o PC numa porta LAN com um cabo Ethernet", "Conecta la PC de escritorio a un puerto LAN con un cable Ethernet"],
      ["Open the router's admin page: type its address in the browser (look at the sticker!)", "Abra a página de admin do roteador: digite o endereço no navegador (veja a etiqueta!)", "Abre la página de administración del router: escribe su dirección en el navegador (¡mira la etiqueta!)"],
      ["Log in with the default username and password from the sticker", "Entre com o usuário e a senha padrão da etiqueta", "Inicia sesión con el usuario y la contraseña de la etiqueta"],
      ["Change the admin password to a strong one", "Troque a senha de admin por uma forte", "Cambia la contraseña de admin por una fuerte"],
      ["Set up Wi-Fi: new name, WPA3 or WPA2 security, and a strong Wi-Fi password", "Configure o Wi-Fi: nome novo, segurança WPA3 ou WPA2 e uma senha forte", "Configura el Wi-Fi: nombre nuevo, seguridad WPA3 o WPA2 y una contraseña fuerte"],
      ["Turn on a Guest network for visitors", "Ative uma rede de convidados para as visitas", "Activa una red de invitados para las visitas"],
      ["Update the router's firmware", "Atualize o firmware do roteador", "Actualiza el firmware del router"],
      ["Connect the phone, tablet, game console and laptop to YOUR Wi-Fi", "Conecte o celular, tablet, videogame e notebook no SEU Wi-Fi", "Conecta el celular, la tableta, la consola y la portátil a TU Wi-Fi"],
      ["Test the network: ping the router from the laptop", "Teste a rede: faça ping no roteador pelo notebook", "Prueba la red: haz ping al router desde la portátil"],
    ],
    cable: ["🔌 Ethernet cable", "🔌 Cabo Ethernet", "🔌 Cable Ethernet"], power: ["⚡ Power adapter", "⚡ Fonte de energia", "⚡ Adaptador de corriente"],
    tray: ["🧰 Your cables", "🧰 Seus cabos", "🧰 Tus cables"],
    pickCable: ["Pick a cable from your cables first.", "Escolha um cabo primeiro.", "Primero elige un cable."],
    lanNotWan: ["Oops! LAN ports (yellow) are for your devices. The internet from the modem goes into the WAN / Internet port (blue).", "Ops! As portas LAN (amarelas) são para seus aparelhos. A internet do modem vai na porta WAN / Internet (azul).", "¡Uy! Los puertos LAN (amarillos) son para tus dispositivos. El internet del módem va en el puerto WAN / Internet (azul)."],
    wanTaken: ["The WAN port is for the modem. Use a yellow LAN port for the PC.", "A porta WAN é do modem. Use uma porta LAN amarela para o PC.", "El puerto WAN es para el módem. Usa un puerto LAN amarillo para la PC."],
    notPort: ["That's not the right spot. Look at the glowing area.", "Não é aí. Olhe a área brilhando.", "No es ahí. Mira la zona que brilla."],
    sticker: ["🏷️ Router sticker (bottom)", "🏷️ Etiqueta do roteador (embaixo)", "🏷️ Etiqueta del router (abajo)"],
    stickerTip: ["Click the router to read its sticker.", "Clique no roteador para ler a etiqueta.", "Haz clic en el router para leer su etiqueta."],
    pcOff: ["The PC isn't connected to the router yet.", "O PC ainda não está ligado ao roteador.", "La PC aún no está conectada al router."],
    browserPh: ["type an address…", "digite um endereço…", "escribe una dirección…"],
    go: ["Go", "Ir", "Ir"],
    notFound: ["This site can't be reached. Tip: the router's address is on its sticker (it's also the Default Gateway).", "Não foi possível acessar. Dica: o endereço do roteador está na etiqueta (é o Gateway Padrão).", "No se puede acceder. Pista: la dirección del router está en su etiqueta (es la puerta de enlace)."],
    user: ["Username", "Usuário", "Usuario"], pass: ["Password", "Senha", "Contraseña"], login: ["Log in", "Entrar", "Entrar"],
    badLogin: ["Wrong username or password. Check the sticker!", "Usuário ou senha errados. Veja a etiqueta!", "Usuario o contraseña incorrectos. ¡Mira la etiqueta!"],
    tabs: { status: ["Status", "Status", "Estado"], admin: ["Admin password", "Senha de admin", "Contraseña admin"], wifi: ["Wi-Fi", "Wi-Fi", "Wi-Fi"], guest: ["Guest network", "Rede de convidados", "Red de invitados"], fw: ["Firmware", "Firmware", "Firmware"], devs: ["Devices (DHCP)", "Aparelhos (DHCP)", "Dispositivos (DHCP)"] },
    statusTxt: ["Internet: connected ✅ · Router IP 192.168.1.1 · DHCP server: ON (hands out IP addresses automatically)", "Internet: conectada ✅ · IP do roteador 192.168.1.1 · Servidor DHCP: LIGADO (distribui endereços IP automaticamente)", "Internet: conectada ✅ · IP del router 192.168.1.1 · Servidor DHCP: ACTIVADO (reparte direcciones IP automáticamente)"],
    newPass: ["New admin password", "Nova senha de admin", "Nueva contraseña de admin"], save: ["Save", "Salvar", "Guardar"],
    weakAdmin: ["Too weak! Use at least 10 characters with letters AND numbers. Hackers know default router passwords.", "Fraca demais! Use pelo menos 10 caracteres com letras E números. Hackers conhecem as senhas padrão de roteadores.", "¡Muy débil! Usa al menos 10 caracteres con letras Y números. Los hackers conocen las contraseñas por defecto."],
    saved: ["Saved ✅", "Salvo ✅", "Guardado ✅"],
    ssid: ["Wi-Fi name (SSID)", "Nome do Wi-Fi (SSID)", "Nombre del Wi-Fi (SSID)"],
    ssidTip: ["Tip: don't use your name or address in the Wi-Fi name.", "Dica: não use seu nome ou endereço no nome do Wi-Fi.", "Consejo: no uses tu nombre ni tu dirección en el nombre del Wi-Fi."],
    sec: ["Security", "Segurança", "Seguridad"], wpass: ["Wi-Fi password", "Senha do Wi-Fi", "Contraseña del Wi-Fi"],
    secOpen: ["Open = anyone nearby can join and watch traffic. Never leave Wi-Fi open!", "Aberta = qualquer pessoa por perto entra e pode espiar o tráfego. Nunca deixe o Wi-Fi aberto!", "Abierta = cualquiera cerca puede entrar y espiar el tráfico. ¡Nunca dejes el Wi-Fi abierto!"],
    secWep: ["WEP is ancient and can be cracked in minutes. Choose WPA3 (best) or WPA2.", "WEP é antigo e pode ser quebrado em minutos. Escolha WPA3 (melhor) ou WPA2.", "WEP es antiguo y se descifra en minutos. Elige WPA3 (mejor) o WPA2."],
    ssidSame: ["Change the Wi-Fi name from the factory default.", "Mude o nome do Wi-Fi do padrão de fábrica.", "Cambia el nombre del Wi-Fi del predeterminado de fábrica."],
    wpassWeak: ["The Wi-Fi password needs at least 12 characters.", "A senha do Wi-Fi precisa de pelo menos 12 caracteres.", "La contraseña del Wi-Fi necesita al menos 12 caracteres."],
    guestTxt: ["Visitors get internet without seeing your computers, printers or shared files.", "As visitas usam a internet sem ver seus computadores, impressoras ou arquivos.", "Las visitas usan internet sin ver tus computadoras, impresoras ni archivos."],
    guestOn: ["Guest network ON", "Rede de convidados LIGADA", "Red de invitados ACTIVADA"],
    fwCur: ["Current version: 1.2 · New version 1.4 available (security fixes)", "Versão atual: 1.2 · Nova versão 1.4 disponível (correções de segurança)", "Versión actual: 1.2 · Nueva versión 1.4 disponible (correcciones de seguridad)"],
    fwBtn: ["⬆️ Update firmware", "⬆️ Atualizar firmware", "⬆️ Actualizar firmware"],
    fwWait: ["Updating… DO NOT unplug the router!", "Atualizando… NÃO desligue o roteador!", "Actualizando… ¡NO desconectes el router!"],
    fwDone: ["Firmware 1.4 installed ✅", "Firmware 1.4 instalado ✅", "Firmware 1.4 instalado ✅"],
    needLogin: ["Finish the cables and log in first.", "Termine os cabos e faça login primeiro.", "Primero termina los cables e inicia sesión."],
    devsT: ["📱 Devices: click each one to connect it to Wi-Fi", "📱 Aparelhos: clique em cada um para conectar no Wi-Fi", "📱 Dispositivos: haz clic en cada uno para conectarlo al Wi-Fi"],
    needWifi: ["Set up the Wi-Fi in the router first (mission 7).", "Configure o Wi-Fi no roteador primeiro (missão 7).", "Primero configura el Wi-Fi en el router (misión 7)."],
    pickNet: ["Choose a Wi-Fi network for", "Escolha uma rede Wi-Fi para", "Elige una red Wi-Fi para"],
    openTrap: ["🚩 That's an open network from a stranger. Never connect to unknown free Wi-Fi! Choose YOUR network.", "🚩 Essa é uma rede aberta de um desconhecido. Nunca conecte em Wi-Fi grátis desconhecido! Escolha a SUA rede.", "🚩 Esa es una red abierta de un desconocido. ¡Nunca te conectes a Wi-Fi gratis desconocido! Elige TU red."],
    neighbor: ["That's your neighbor's network, and you don't know its password!", "Essa é a rede do vizinho, e você não sabe a senha!", "¡Esa es la red del vecino y no sabes su contraseña!"],
    typePw: ["Type your Wi-Fi password", "Digite a senha do seu Wi-Fi", "Escribe la contraseña de tu Wi-Fi"], join: ["Join", "Conectar", "Conectar"],
    wrongPw: ["Wrong password. Use the Wi-Fi password you created in the router.", "Senha errada. Use a senha do Wi-Fi que você criou no roteador.", "Contraseña incorrecta. Usa la contraseña de Wi-Fi que creaste en el router."],
    offline: ["Not connected", "Desconectado", "Sin conexión"],
    devNames: { phone: ["Phone", "Celular", "Celular"], tablet: ["Tablet", "Tablet", "Tableta"], console: ["Game console", "Videogame", "Consola"], laptop: ["Laptop", "Notebook", "Portátil"] },
    ping: ["📡 Ping the router from the laptop", "📡 Ping no roteador pelo notebook", "📡 Ping al router desde la portátil"],
    allDone: ["🏆 Your home network is online and secure!", "🏆 Sua rede de casa está online e segura!", "🏆 ¡Tu red de casa está en línea y segura!"],
  };

  function router(el, a, ctx) {
    const { t, esc } = ctx;
    const S = { wan: false, pw: false, lan: null, sel: null, url: '', page: 'blank', logged: false, tab: 'status', admin: false, ssid: 'TQ-ROUTER-4821', sec: 'WPA2', wpw: '', wifi: false, guest: false, fw: 0, fwDone: false, devs: { phone: 0, tablet: 0, console: 0, laptop: 0 }, pick: null, pinged: false, sticker: false };
    const DEF_SSID = 'TQ-ROUTER-4821';
    const done = () => [S.wan, S.pw, S.lan !== null, S.page !== 'blank' && S.page !== 'err', S.logged, S.admin, S.wifi, S.guest, S.fwDone, Object.values(S.devs).every(Boolean), S.pinged];
    el.innerHTML = `<p class="inst">${t(L.inst)}</p><ul class="missions"></ul><div class="cols2"><div class="net-scene"></div><div><h4>${t(L.tray)}</h4><div class="pcb-tray tr"></div><div class="stk"></div><div class="msgx"></div></div></div><div class="brw"></div><h4 style="margin-top:14px">${t(L.devsT)}</h4><div class="devs"></div><div class="pick"></div><div class="pingout"></div>`;
    const $ = s => el.querySelector(s);
    const msg = (x, good) => { $('.msgx').innerHTML = x ? `<div class="fb ${good ? 'good' : 'bad'}">${x}</div>` : ''; };
    let fired = false;
    function missions() {
      const d = done(); const cur = d.indexOf(false);
      $('.missions').innerHTML = L.m.map((m, i) => `<li class="${d[i] ? 'ok' : i === cur ? 'cur' : ''}"><span class="ck">${d[i] ? '✅' : i === cur ? '👉' : '⬜'}</span><span>${t(m)}</span></li>`).join('');
      if (cur < 0 && !fired) { fired = true; ctx.toast(t(L.allDone)); ctx.done(); }
    }
    function scene() {
      const cur = done().indexOf(false);
      const glow = k => (cur === 0 && k === 'wan' && S.sel === 'cable') || (cur === 1 && k === 'pwr' && S.sel === 'power') || (cur === 2 && k === 'lan' && S.sel === 'cable');
      const internetLed = S.pw && S.wan ? '#16A36A' : S.pw ? '#F2A30F' : '#555';
      let s = `<svg viewBox="0 0 520 300" role="img">`;
      // wall + modem
      s += `<rect x="10" y="30" width="90" height="130" rx="12" fill="#fff" stroke="#B5BCCF" stroke-width="2"/><text x="55" y="70" text-anchor="middle" font-size="26">📦</text><text x="55" y="95" text-anchor="middle" font-size="12" font-weight="800">Modem</text><text x="55" y="110" text-anchor="middle" font-size="9" fill="#5B6385">(fiber/cable)</text><rect x="38" y="125" width="34" height="18" rx="3" fill="#333"/>`;
      s += `<rect x="20" y="200" width="60" height="70" rx="8" fill="#fff" stroke="#B5BCCF"/><circle cx="40" cy="235" r="5" fill="#333"/><circle cx="60" cy="235" r="5" fill="#333"/><text x="50" y="290" text-anchor="middle" font-size="10" font-weight="700">⚡ outlet</text>`;
      // router body
      s += `<g class="rbody" style="cursor:pointer"><rect x="150" y="70" width="230" height="90" rx="16" fill="#2B3245"/><text x="265" y="100" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">TQ Router AX</text>`;
      [['PWR', S.pw ? '#16A36A' : '#555'], ['NET', internetLed], ['WiFi', S.pw ? '#16A36A' : '#555'], ['LAN', S.lan !== null ? '#16A36A' : '#555']].forEach(([lb, c], k) => { s += `<circle class="led ${S.pw && lb === 'WiFi' ? 'blink' : ''}" cx="${200 + k * 40}" cy="118" r="5" fill="${c}"/><text x="${200 + k * 40}" y="138" text-anchor="middle" font-size="8" fill="#AAB">${lb}</text>`; });
      s += `<path d="M175 70 l-12 -45 M355 70 l12 -45" stroke="#2B3245" stroke-width="6" stroke-linecap="round"/></g>`;
      // ports row
      s += `<rect x="150" y="170" width="230" height="40" rx="8" fill="#DDE2EE"/>`;
      s += `<rect data-port="wan" x="160" y="178" width="34" height="24" rx="3" fill="#2563EB"/><text x="177" y="222" text-anchor="middle" font-size="8" font-weight="800">WAN</text>`;
      [0, 1, 2, 3].forEach(k => { s += `<rect data-port="lan" data-n="${k}" x="${206 + k * 38}" y="178" width="30" height="24" rx="3" fill="#EAB308"/><text x="${221 + k * 38}" y="222" text-anchor="middle" font-size="8" font-weight="800">LAN${k + 1}</text>`; });
      s += `<circle data-port="pwr" cx="368" cy="190" r="9" fill="#111"/><text x="368" y="222" text-anchor="middle" font-size="8" font-weight="800">DC</text>`;
      // pc
      s += `<rect x="430" y="40" width="70" height="120" rx="8" fill="#37474F"/><circle cx="465" cy="60" r="5" fill="${S.lan !== null ? '#7CF2B0' : '#777'}"/><text x="465" y="110" text-anchor="middle" font-size="22">🖥️</text><text x="465" y="180" text-anchor="middle" font-size="11" font-weight="800">PC</text>`;
      // cables
      if (S.wan) s += `<path d="M55 143 C 60 260, 170 250, 177 202" stroke="#2563EB" stroke-width="4" fill="none"/>`;
      if (S.pw) s += `<path d="M50 235 C 120 300, 360 290, 368 199" stroke="#111" stroke-width="3" fill="none"/>`;
      if (S.lan !== null) { const x = 221 + S.lan * 38; s += `<path d="M${x} 202 C ${x} 270, 470 260, 465 160" stroke="#EAB308" stroke-width="4" fill="none"/>`; }
      // wifi waves
      if (S.pw && S.wifi) s += `<g fill="none" stroke="#22B8CF" stroke-width="3" opacity=".8"><path d="M240 40 q25 -18 50 0"/><path d="M228 28 q37 -26 74 0"/></g>`;
      // targets
      if (glow('wan')) s += `<rect class="tgt" x="155" y="174" width="44" height="32" rx="5"/>`;
      if (glow('lan')) s += `<rect class="tgt" x="202" y="174" width="154" height="32" rx="5"/>`;
      if (glow('pwr')) s += `<circle class="tgt" cx="368" cy="190" r="15"/>`;
      return s + '</svg>';
    }
    function tray() {
      const cur = done().indexOf(false);
      const items = [];
      if (cur <= 2 && (!S.wan || S.lan === null)) items.push('cable');
      if (!S.pw) items.push('power');
      $('.tr').innerHTML = items.map(k => `<button data-k="${k}" class="${S.sel === k ? 'on' : ''}">${t(k === 'cable' ? L.cable : L.power)}</button>`).join('') || '✅';
      $('.tr').querySelectorAll('button').forEach(b => b.onclick = () => { S.sel = b.dataset.k; msg(''); draw(); });
      $('.stk').innerHTML = S.sticker ? `<div class="panel" style="margin-top:10px;border:2px dashed #B5BCCF;box-shadow:none;font-size:.9rem"><b>${t(L.sticker)}</b><div class="mono" style="margin-top:6px">Admin: http://192.168.1.1<br>User: admin · Password: admin<br>Wi-Fi: ${DEF_SSID}<br>Wi-Fi key: 12345678</div></div>` : `<p style="color:var(--muted);font-size:.9rem;margin-top:10px">💡 ${t(L.stickerTip)}</p>`;
    }
    function bindScene() {
      const svg = $('.net-scene svg');
      svg.querySelector('.rbody').addEventListener('click', () => { S.sticker = true; draw(); });
      svg.querySelectorAll('[data-port], .tgt').forEach(p => p.addEventListener('click', ev => {
        ev.stopPropagation();
        let port = p.dataset.port; let n = p.dataset.n !== undefined ? +p.dataset.n : 0;
        if (p.classList.contains('tgt')) { const cur = done().indexOf(false); port = cur === 0 ? 'wan' : cur === 1 ? 'pwr' : 'lan'; }
        const cur = done().indexOf(false);
        if (!S.sel) { msg(t(L.pickCable)); return; }
        if (S.sel === 'power') { if (port !== 'pwr') { msg(t(L.notPort)); return; } S.pw = true; S.sel = null; draw(); msg('✅ ' + t(L.m[1]), true); return; }
        if (port === 'pwr') { msg(t(L.notPort)); return; }
        if (!S.wan) { if (port === 'lan') { msg(t(L.lanNotWan)); return; } S.wan = true; S.sel = null; draw(); return; }
        if (port === 'wan') { msg(t(L.wanTaken)); return; }
        if (S.lan === null) { S.lan = n; S.sel = null; draw(); return; }
      }));
    }
    function browser() {
      const $b = $('.brw');
      if (S.lan === null || !S.pw || !S.wan) { $b.innerHTML = ''; return; }
      const body = () => {
        if (S.page === 'blank') return `<p style="color:var(--muted)">🖥️ PC · 🌐</p>`;
        if (S.page === 'err') return `<div class="fb bad">${t(L.notFound)}</div>`;
        if (!S.logged) return `<h3>TQ Router AX</h3><div class="field"><label>${t(L.user)}</label><input class="lu" autocomplete="off"></div><div class="field"><label>${t(L.pass)}</label><input class="lp" type="password" autocomplete="off"></div><button class="btn small lg">${t(L.login)}</button><div class="lm"></div>`;
        const tabs = ['status', 'admin', 'wifi', 'guest', 'fw', 'devs'];
        const okTab = { admin: S.admin, wifi: S.wifi, guest: S.guest, fw: S.fwDone };
        let pane = '';
        if (S.tab === 'status') pane = `<p>${t(L.statusTxt)}</p>`;
        if (S.tab === 'admin') pane = `<div class="field"><label>${t(L.newPass)}</label><input class="ap" type="text" autocomplete="off"></div><button class="btn small sv-a">${t(L.save)}</button><div class="pm"></div>`;
        if (S.tab === 'wifi') pane = `<div class="field"><label>${t(L.ssid)}</label><input class="ss" value="${esc(S.ssid)}" autocomplete="off"><small>${t(L.ssidTip)}</small></div><div class="field"><label>${t(L.sec)}</label><select class="sc">${['Open', 'WEP', 'WPA2', 'WPA3'].map(x => `<option ${S.sec === x ? 'selected' : ''}>${x}</option>`).join('')}</select></div><div class="field"><label>${t(L.wpass)}</label><input class="wp" type="text" value="${esc(S.wpw)}" autocomplete="off"></div><button class="btn small sv-w">${t(L.save)}</button><div class="pm"></div>`;
        if (S.tab === 'guest') pane = `<p>${t(L.guestTxt)}</p><span class="sw gs ${S.guest ? 'on' : ''}"><i></i>${t(L.guestOn)}</span>${S.guest ? `<p class="mono" style="margin-top:8px">SSID: ${esc(S.ssid)}-Guest</p>` : ''}`;
        if (S.tab === 'fw') pane = S.fwDone ? `<div class="fb good">${t(L.fwDone)}</div>` : S.fw > 0 ? `<p><b>${t(L.fwWait)}</b></p><div class="meter"><i style="width:${S.fw}%;background:var(--c)"></i></div>` : `<p>${t(L.fwCur)}</p><button class="btn small fwb">${t(L.fwBtn)}</button>`;
        if (S.tab === 'devs') { const rows = [['PC', '192.168.1.100', 'Ethernet']].concat(Object.keys(S.devs).filter(k => S.devs[k]).map((k, i) => [t(L.devNames[k]), '192.168.1.' + (101 + Object.keys(S.devs).indexOf(k)), 'Wi-Fi'])); pane = `<table class="tbl"><tr><th>Device</th><th>IP</th><th></th></tr>${rows.map(r => `<tr><td>${r[0]}</td><td class="mono">${r[1]}</td><td>${r[2]}</td></tr>`).join('')}</table>`; }
        return `<div class="adm"><nav>${tabs.map(k => `<button data-tab="${k}" class="${S.tab === k ? 'on' : ''} ${okTab[k] ? 'ok' : ''}">${t(L.tabs[k])}</button>`).join('')}</nav><div>${pane}</div></div>`;
      };
      $b.innerHTML = `<div class="browser"><div class="bbar">🌐 <input class="url" placeholder="${t(L.browserPh)}" value="${esc(S.url)}" autocomplete="off" spellcheck="false"><button class="btn small gob">${t(L.go)}</button></div><div class="bbody">${body()}</div></div>`;
      const url = $b.querySelector('.url');
      const go = () => { S.url = url.value.trim(); const ok = /^(https?:\/\/)?(192\.168\.1\.1|router\.home)\/?$/i.test(S.url); S.page = ok ? 'login' : 'err'; draw(); };
      $b.querySelector('.gob').onclick = go; url.onkeydown = e => { if (e.key === 'Enter') go(); };
      const lg = $b.querySelector('.lg'); if (lg) lg.onclick = () => { if ($b.querySelector('.lu').value.trim().toLowerCase() === 'admin' && $b.querySelector('.lp').value === 'admin') { S.logged = true; S.tab = 'admin'; draw(); } else $b.querySelector('.lm').innerHTML = `<div class="fb bad">${t(L.badLogin)}</div>`; };
      $b.querySelectorAll('[data-tab]').forEach(x => x.onclick = () => { S.tab = x.dataset.tab; draw(); });
      const pm = x => { const e = $b.querySelector('.pm'); if (e) e.innerHTML = x; };
      const sa = $b.querySelector('.sv-a'); if (sa) sa.onclick = () => { const v = $b.querySelector('.ap').value; if (v.length >= 10 && /[a-z]/i.test(v) && /\d/.test(v) && v.toLowerCase() !== 'admin') { S.admin = true; S.tab = 'wifi'; draw(); ctx.toast(t(L.saved)); } else pm(`<div class="fb bad">${t(L.weakAdmin)}</div>`); };
      const sc = $b.querySelector('.sc'); if (sc) sc.onchange = () => { S.sec = sc.value; S.ssid = $b.querySelector('.ss').value; S.wpw = $b.querySelector('.wp').value; draw(); if (S.sec === 'Open') pm(`<div class="fb bad">${t(L.secOpen)}</div>`); if (S.sec === 'WEP') pm(`<div class="fb bad">${t(L.secWep)}</div>`); };
      const sw = $b.querySelector('.sv-w'); if (sw) sw.onclick = () => {
        S.ssid = $b.querySelector('.ss').value.trim(); S.wpw = $b.querySelector('.wp').value; S.sec = $b.querySelector('.sc').value;
        if (!S.ssid || S.ssid === DEF_SSID) { pm(`<div class="fb bad">${t(L.ssidSame)}</div>`); return; }
        if (S.sec === 'Open') { pm(`<div class="fb bad">${t(L.secOpen)}</div>`); return; }
        if (S.sec === 'WEP') { pm(`<div class="fb bad">${t(L.secWep)}</div>`); return; }
        if (S.wpw.length < 12) { pm(`<div class="fb bad">${t(L.wpassWeak)}</div>`); return; }
        S.wifi = true; Object.keys(S.devs).forEach(k => S.devs[k] = 0); S.tab = 'guest'; draw(); ctx.toast(t(L.saved));
      };
      const gs = $b.querySelector('.gs'); if (gs) gs.onclick = () => { S.guest = !S.guest; draw(); };
      const fb = $b.querySelector('.fwb'); if (fb) fb.onclick = () => { S.fw = 1; draw(); const iv = setInterval(() => { if (!document.body.contains(el)) { clearInterval(iv); return; } S.fw += 20; if (S.fw >= 100) { clearInterval(iv); S.fwDone = true; } if (S.tab === 'fw') draw(); else missions(); }, 350); };
    }
    function devices() {
      const icons = { phone: '📱', tablet: '@tablet', console: '🎮', laptop: '💻' };
      $('.devs').innerHTML = Object.keys(S.devs).map((k, i) => `<div class="dev ${S.devs[k] ? 'ok' : ''}" data-d="${k}"><div class="e">${window.TQ_EMO ? TQ_EMO(icons[k], 40) : icons[k]}</div><b>${t(L.devNames[k])}</b><div style="font-size:.85rem">${S.devs[k] ? `📶 ${esc(S.ssid)}<br><span class="mono">192.168.1.${101 + i}</span>` : t(L.offline)}</div></div>`).join('');
      $('.devs').querySelectorAll('.dev').forEach(d => d.onclick = () => { if (!S.wifi) { $('.pick').innerHTML = `<div class="fb bad">${t(L.needWifi)}</div>`; return; } S.pick = d.dataset.d; pick(); });
      $('.pingout').innerHTML = Object.values(S.devs).every(Boolean) ? `<p style="margin-top:12px"><button class="btn small pg">${t(L.ping)}</button></p>${S.pinged ? `<div class="term"><div class="out" style="height:auto">laptop$ ping -c 3 192.168.1.1\n64 bytes from 192.168.1.1: icmp_seq=1 ttl=64 time=2.1 ms\n64 bytes from 192.168.1.1: icmp_seq=2 ttl=64 time=1.8 ms\n64 bytes from 192.168.1.1: icmp_seq=3 ttl=64 time=1.9 ms\n3 packets transmitted, 3 received, 0% packet loss ✅</div></div>` : ''}` : '';
      const pg = $('.pingout .pg'); if (pg) pg.onclick = () => { S.pinged = true; draw(); };
    }
    function pick() {
      const k = S.pick; if (!k) { $('.pick').innerHTML = ''; return; }
      const nets = [[S.ssid, '🔒', 'mine'], ['Neighbor_Home_5G', '🔒', 'nb'], ['FREE_WiFi_GIFT', '🔓', 'open']];
      $('.pick').innerHTML = `<div class="panel" style="margin-top:10px"><b>${t(L.pickNet)} ${t(L.devNames[k])}:</b><div class="netlist">${nets.map(n => `<button data-n="${n[2]}"><span>📶 ${esc(n[0])}</span><span>${n[1]}</span></button>`).join('')}</div><div class="pk"></div></div>`;
      $('.pick').querySelectorAll('[data-n]').forEach(b => b.onclick = () => {
        const n = b.dataset.n; const pk = $('.pick .pk');
        if (n === 'open') { pk.innerHTML = `<div class="fb bad">${t(L.openTrap)}</div>`; return; }
        if (n === 'nb') { pk.innerHTML = `<div class="fb bad">${t(L.neighbor)}</div>`; return; }
        pk.innerHTML = `<div class="field"><label>${t(L.typePw)}</label><input class="jp" type="text" autocomplete="off"></div><button class="btn small jn">${t(L.join)}</button><div class="jm"></div>`;
        const jp = pk.querySelector('.jp'); jp.focus({ preventScroll: true });
        const join = () => { if (jp.value === S.wpw) { S.devs[k] = 1; S.pick = null; draw(); } else pk.querySelector('.jm').innerHTML = `<div class="fb bad">${t(L.wrongPw)}</div>`; };
        pk.querySelector('.jn').onclick = join; jp.onkeydown = e => { if (e.key === 'Enter') join(); };
      });
    }
    function draw() { $('.net-scene').innerHTML = scene(); bindScene(); tray(); browser(); devices(); if (!S.pick) $('.pick').innerHTML = ''; missions(); }
    draw();
  }
  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { router: L });
  window.WIDGETS = Object.assign(window.WIDGETS || {}, { router });
})();
