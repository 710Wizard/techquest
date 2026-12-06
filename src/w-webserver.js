/* TechQuest widget: Launch a website in the cloud (VM + firewall + SSH + nginx + live preview) */
(function () {
  const L = {
    inst: ["Launch a cloud server, open the right firewall ports, connect with SSH, install a web server and publish YOUR web page!", "Crie um servidor na nuvem, abra as portas certas do firewall, conecte por SSH, instale um servidor web e publique a SUA página!", "¡Lanza un servidor en la nube, abre los puertos correctos del firewall, conéctate por SSH, instala un servidor web y publica TU página!"],
    m: [
      ["Launch an Ubuntu Linux server in the cloud console", "Crie um servidor Ubuntu Linux no console da nuvem", "Lanza un servidor Ubuntu Linux en la consola de la nube"],
      ["Open port 22 (SSH) in the security group so you can connect", "Abra a porta 22 (SSH) no grupo de segurança para poder conectar", "Abre el puerto 22 (SSH) en el grupo de seguridad para poder conectarte"],
      ["Connect from your laptop: <code>ssh student@203.0.113.10</code>", "Conecte pelo notebook: <code>ssh student@203.0.113.10</code>", "Conéctate desde tu portátil: <code>ssh student@203.0.113.10</code>"],
      ["Update the package list: <code>sudo apt update</code>", "Atualize a lista de pacotes: <code>sudo apt update</code>", "Actualiza la lista de paquetes: <code>sudo apt update</code>"],
      ["Install the nginx web server: <code>sudo apt install nginx</code>", "Instale o servidor web nginx: <code>sudo apt install nginx</code>", "Instala el servidor web nginx: <code>sudo apt install nginx</code>"],
      ["Start it: <code>sudo systemctl start nginx</code>", "Inicie: <code>sudo systemctl start nginx</code>", "Inícialo: <code>sudo systemctl start nginx</code>"],
      ["Open port 80 (HTTP) and refresh the browser to see the nginx welcome page", "Abra a porta 80 (HTTP) e atualize o navegador para ver a página de boas-vindas do nginx", "Abre el puerto 80 (HTTP) y actualiza el navegador para ver la página de bienvenida de nginx"],
      ["Make your page: <code>echo '&lt;h1&gt;Hello from Ana!&lt;/h1&gt;' &gt; index.html</code>", "Crie sua página: <code>echo '&lt;h1&gt;Ola da Ana!&lt;/h1&gt;' &gt; index.html</code>", "Crea tu página: <code>echo '&lt;h1&gt;Hola de Ana!&lt;/h1&gt;' &gt; index.html</code>"],
      ["Publish it: <code>sudo cp index.html /var/www/html/index.html</code>, then refresh the browser", "Publique: <code>sudo cp index.html /var/www/html/index.html</code> e atualize o navegador", "Publícala: <code>sudo cp index.html /var/www/html/index.html</code> y actualiza el navegador"],
      ["Disconnect from the server: <code>exit</code>", "Desconecte do servidor: <code>exit</code>", "Desconéctate del servidor: <code>exit</code>"],
    ],
    console: ["☁️ Cloud console", "☁️ Console da nuvem", "☁️ Consola de la nube"], launch: ["🚀 Launch Ubuntu server", "🚀 Criar servidor Ubuntu", "🚀 Lanzar servidor Ubuntu"],
    starting: ["Starting…", "Iniciando…", "Iniciando…"], running: ["Running", "Rodando", "En ejecución"], none: ["No server yet", "Nenhum servidor ainda", "Aún no hay servidor"],
    sg: ["🧱 Security group (cloud firewall): inbound ports", "🧱 Grupo de segurança (firewall da nuvem): portas de entrada", "🧱 Grupo de seguridad (firewall de la nube): puertos de entrada"],
    p22: ["Port 22: SSH (remote terminal)", "Porta 22: SSH (terminal remoto)", "Puerto 22: SSH (terminal remota)"], p80: ["Port 80: HTTP (website)", "Porta 80: HTTP (site)", "Puerto 80: HTTP (sitio web)"], p3389: ["Port 3389: RDP (Windows desktop)", "Porta 3389: RDP (área de trabalho Windows)", "Puerto 3389: RDP (escritorio de Windows)"],
    rdpTip: ["This is a Linux server, so it doesn't need RDP. Only open the ports you need: every open port is a door attackers can knock on!", "Este é um servidor Linux, não precisa de RDP. Abra só as portas necessárias: cada porta aberta é uma porta onde atacantes podem bater!", "Este es un servidor Linux, no necesita RDP. Abre solo los puertos necesarios: ¡cada puerto abierto es una puerta donde los atacantes pueden tocar!"],
    term: ["💻 Your laptop's terminal", "💻 Terminal do seu notebook", "💻 Terminal de tu portátil"],
    browser: ["🌐 Browser", "🌐 Navegador", "🌐 Navegador"], refresh: ["🔄 Refresh", "🔄 Atualizar", "🔄 Actualizar"],
    timeout: ["This site can't be reached: the connection timed out.", "Não foi possível acessar o site: a conexão expirou.", "No se puede acceder al sitio: se agotó el tiempo de conexión."],
    refused: ["This site can't be reached: connection refused (is a web server running?).", "Não foi possível acessar: conexão recusada (tem um servidor web rodando?).", "No se puede acceder: conexión rechazada (¿hay un servidor web en ejecución?)."],
    allDone: ["🏆 Your website is live on the internet (in our simulation)! This is exactly how real web servers are set up.", "🏆 Seu site está no ar (na nossa simulação)! É exatamente assim que servidores web reais são configurados.", "🏆 ¡Tu sitio está en línea (en nuestra simulación)! Así se configuran los servidores web reales."],
  };
  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { webserver: L });
  const IP = '203.0.113.10';
  const NGINX_DEFAULT = '<h1>Welcome to nginx!</h1><p>If you see this page, the nginx web server is successfully installed and working.</p>';
  const clean = html => { const d = document.createElement('div'); d.innerHTML = html; d.querySelectorAll('script,iframe,object,embed,link,meta,style').forEach(x => x.remove()); d.querySelectorAll('*').forEach(x => [...x.attributes].forEach(at => { if (/^on/i.test(at.name) || /javascript:/i.test(at.value)) x.removeAttribute(at.name); })); return d.innerHTML; };

  function webserver(el, a, ctx) {
    const { t } = ctx;
    const S = { vm: 'none', p22: false, p80: false, p3389: false, ssh: false, updated: false, nginx: false, up: false, page: null, saw80: false, custom: false, exited: false, rdpWarn: false };
    let fired = false;
    const done = () => [S.vm === 'run', S.p22, S.ssh || S.exited, S.updated, S.nginx, S.up, S.saw80, S.made || S.page !== null, S.custom, S.exited && S.custom];
    el.innerHTML = `<p class="inst">${t(L.inst)}</p><ul class="missions"></ul><div class="cols2"><div class="console"><div class="ch"><span>${t(L.console)}</span></div><div class="cb ws-con"></div></div><div class="win"><div class="wt"><span>${t(L.browser)}</span></div><div class="wb ws-br"></div></div></div><h4 style="margin-top:14px">${t(L.term)}</h4><div class="ws-term"></div>`;
    const $ = s => el.querySelector(s);
    function missions() {
      const d = done(); const cur = d.indexOf(false);
      $('.missions').innerHTML = L.m.map((m, i) => `<li class="${d[i] ? 'ok' : i === cur ? 'cur' : ''}"><span class="ck">${d[i] ? '✅' : i === cur ? '👉' : '⬜'}</span><span>${t(m)}</span></li>`).join('');
      if (cur < 0 && !fired) { fired = true; ctx.toast(t(L.allDone)); ctx.done(); }
    }
    function con() {
      const sw = (k, lb) => `<p><span class="sw ${S[k] ? 'on' : ''}" data-p="${k}" role="switch" aria-checked="${S[k]}" tabindex="0"><i></i>${t(lb)}</span></p>`;
      $('.ws-con').innerHTML = `<div class="vm"><div style="font-size:1.8rem">🐧</div><div style="flex:1"><b>web-server</b> ${S.vm === 'none' ? `<span class="pill stop">${t(L.none)}</span>` : S.vm === 'pend' ? `<span class="pill pend">${t(L.starting)}</span>` : `<span class="pill run">${t(L.running)}</span><br><small class="mono">Ubuntu · ${IP}</small>`}</div>${S.vm === 'none' ? `<button class="btn small ws-l">${t(L.launch)}</button>` : ''}</div>
        <div><b>${t(L.sg)}</b>${sw('p22', L.p22)}${sw('p80', L.p80)}${sw('p3389', L.p3389)}${S.rdpWarn ? `<div class="fb bad">${t(L.rdpTip)}</div>` : ''}</div>`;
      const lb = $('.ws-l'); if (lb) lb.onclick = () => { S.vm = 'pend'; con(); setTimeout(() => { if (!document.body.contains(el)) return; S.vm = 'run'; con(); missions(); }, 1200); };
      el.querySelectorAll('[data-p]').forEach(s => { const f = () => { const k = s.dataset.p; S[k] = !S[k]; if (k === 'p3389') S.rdpWarn = S.p3389; con(); missions(); }; s.onclick = f; s.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f(); } }; });
    }
    function br() {
      let body;
      if (S.vm !== 'run' || !S.p80) body = `<div class="fb bad">⏳ ${t(L.timeout)}</div>`;
      else if (!S.up) body = `<div class="fb bad">⛔ ${t(L.refused)}</div>`;
      else { body = `<div class="webview">${S.page === null ? NGINX_DEFAULT : clean(S.page)}</div>`; S.saw80 = true; if (S.page !== null) S.custom = true; }
      $('.ws-br').innerHTML = `<div class="bbar" style="background:#EEF0F7;border-radius:10px;padding:6px 8px;display:flex;gap:6px;margin-bottom:10px"><input class="mono" style="flex:1;border:1px solid #CCD2E3;border-radius:999px;padding:5px 10px" value="http://${IP}" readonly aria-label="URL"><button class="btn small ws-r">${t(L.refresh)}</button></div>${body}`;
      $('.ws-r').onclick = () => { ctx.play && ctx.play('click'); br(); missions(); };
    }
    const ext = (c, args, T) => {
      const remote = T.host() === 'web-server';
      if (c === 'ssh') {
        const target = args.find(x => !/^-/.test(x)) || '';
        if (!/^(student@)?203\.0\.113\.10$/.test(target)) { T.err(`ssh: Could not resolve hostname ${target || '(none)'}`); T.p(`(Try: ssh student@${IP})`, 'dim'); return true; }
        if (remote) { T.p('(You are already connected to web-server.)', 'dim'); return true; }
        if (S.vm !== 'run' || !S.p22) { T.p(`ssh: connect to host ${IP} port 22: Connection timed out`, 'err'); T.p(S.vm !== 'run' ? '(The server is not running. Launch it in the cloud console.)' : '(Port 22 is closed in the security group. Open it!)', 'dim'); return true; }
        T.p(`The authenticity of host '${IP}' can't be established.\nED25519 key fingerprint is SHA256:Tq7Xh2s9kQ3vL0mE8bN4cR1dY6wP5aZ.\nWarning: Permanently added '${IP}' to the list of known hosts.\nWelcome to Ubuntu 24.04 LTS (GNU/Linux x86_64)\n\n  * Practice server for TechQuest`);
        T.setHost('web-server'); S.ssh = true; return true;
      }
      if (c === 'exit' || c === 'logout') { if (remote) { T.p(`logout\nConnection to ${IP} closed.`); T.setHost('laptop'); if (S.ssh) S.exited = true; } else T.p('(In a real terminal, this would close the window.)', 'dim'); return true; }
      if (c === 'apt' || c === 'apt-get') {
        const sub = args.filter(x => !/^-/.test(x))[0], pk = args.filter(x => !/^-/.test(x))[1];
        if (!remote && (sub === 'install' && pk === 'nginx')) { T.err('Hmm, you are on your LAPTOP. Connect to the server first: ssh student@' + IP); return true; }
        if (!T.sudo && (sub === 'install' || sub === 'update')) { T.err('E: Could not open lock file - are you root?'); T.p('(Use sudo in front!)', 'dim'); return true; }
        if (sub === 'update') { if (remote) S.updated = true; T.p('Hit:1 http://archive.ubuntu.com/ubuntu noble InRelease\nGet:2 http://security.ubuntu.com/ubuntu noble-security InRelease [126 kB]\nReading package lists... Done\nAll packages are up to date.'); return true; }
        if (sub === 'install' && pk === 'nginx') { T.p('Reading package lists... Done\nThe following NEW packages will be installed:\n  nginx nginx-common\nSetting up nginx (1.24.0) ...\nCreated symlink /etc/systemd/system/multi-user.target.wants/nginx.service'); S.nginx = true; T.mk('/var', true); T.mk('/var/www', true); T.mk('/var/www/html', true); return true; }
        return false;
      }
      if (c === 'systemctl') {
        const sub = args[0], svc = args[1];
        if (svc !== 'nginx' && svc !== 'nginx.service') { T.err(`Unit ${svc || ''} could not be found.`); return true; }
        if (!remote || !S.nginx) { T.err('Unit nginx.service could not be found.'); T.p(remote ? '(Install it first: sudo apt install nginx)' : '(Connect to the server first with ssh.)', 'dim'); return true; }
        if (sub === 'status') { T.p(`● nginx.service - A high performance web server\n     Loaded: loaded (/usr/lib/systemd/system/nginx.service; enabled)\n     Active: ${S.up ? 'active (running)' : 'inactive (dead)'}`); return true; }
        if (!T.sudo) { T.err('Failed to start nginx.service: Interactive authentication required.'); T.p('(Use sudo in front!)', 'dim'); return true; }
        if (sub === 'start' || sub === 'restart' || sub === 'enable') { S.up = true; return true; }
        if (sub === 'stop') { S.up = false; return true; }
        return false;
      }
      if (c === 'curl') { const target = args[0] || ''; if (remote && /localhost|127\.0\.0\.1/.test(target)) { if (!S.up) T.err('curl: (7) Failed to connect to localhost port 80: Connection refused'); else T.p(S.page === null ? NGINX_DEFAULT : S.page); return true; } return false; }
      if (c === 'cp') {
        const files = args.filter(x => !/^-/.test(x));
        if (files[1] && /^\/var\/www/.test(files[1])) {
          if (!remote) { T.err('Hmm, you are on your LAPTOP. Connect to the server first: ssh student@' + IP); return true; }
          if (!T.sudo) { T.err(`cp: cannot create regular file '${files[1]}': Permission denied`); T.p('(Web folders belong to the system. Use sudo cp …)', 'dim'); return true; }
          if (!S.nginx) { T.err(`cp: cannot create regular file '${files[1]}': No such file or directory`); return true; }
          const f = T.catFile(files[0]); if (!f || f.dir) { T.err(`cp: cannot stat '${files[0]}': No such file or directory`); return true; }
          S.page = f.txt; T.mk('/var/www/html/index.html', false, f.txt); return true;
        }
        return false;
      }
      if (c === 'hostname') { T.p(T.host()); return true; }
      return false;
    };
    const term = Terminal($('.ws-term'), 'bash', { placeholder: t(ctx.UI.typeHere), host: 'laptop', ext, onCommand(cmd, api) { if (api.existsRel('index.html')) S.made = true; con(); missions(); } });
    con(); br(); missions();
  }
  window.WIDGETS = Object.assign(window.WIDGETS || {}, { webserver });
})();
