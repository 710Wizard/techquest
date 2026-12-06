/* TechQuest widget: Cloud device management lab (inventory, apps, policies, compliance, lost device) */
(function () {
  const L = {
    inst: ["You are the IT admin at TechQuest Logistics, a delivery company with office staff and drivers in the field. Use the cloud admin center to manage every device from one screen.", "Você é o admin de TI da TechQuest Logística, uma transportadora com equipe de escritório e motoristas em campo. Use a central de administração na nuvem para gerenciar todos os aparelhos numa só tela.", "Eres el admin de TI de TechQuest Logística, una empresa de reparto con personal de oficina y conductores en campo. Usa el centro de administración en la nube para gestionar todos los dispositivos desde una sola pantalla."],
    m: [
      ["Inventory: enroll the 2 new tablets waiting in Devices", "Inventário: cadastre os 2 tablets novos que estão esperando em Aparelhos", "Inventario: inscribe las 2 tabletas nuevas que esperan en Dispositivos"],
      ["Inventory: filter the device list and answer how many iPads the company has", "Inventário: filtre a lista e responda quantos iPads a empresa tem", "Inventario: filtra la lista y responde cuántos iPads tiene la empresa"],
      ["Apps: assign Route Planner to Field staff, HR Portal to Managers, Company Portal to All devices, and block the suspicious app", "Apps: atribua o Roteirizador à Equipe de campo, o Portal de RH aos Gestores, o Portal da Empresa a Todos os aparelhos e bloqueie o app suspeito", "Apps: asigna el Planificador de rutas al Personal de campo, el Portal de RR. HH. a los Gerentes, el Portal de la empresa a Todos los dispositivos y bloquea la app sospechosa"],
      ["Policies: create a compliance policy (PIN + encryption + OS up to date) for All devices", "Políticas: crie uma política de conformidade (PIN + criptografia + SO atualizado) para Todos os aparelhos", "Políticas: crea una política de cumplimiento (PIN + cifrado + SO actualizado) para Todos los dispositivos"],
      ["Compliance: fix every non-compliant device until the dashboard shows 100%", "Conformidade: corrija cada aparelho fora do padrão até o painel mostrar 100%", "Cumplimiento: arregla cada dispositivo que no cumple hasta que el panel muestre 100%"],
      ["Security: a driver lost a work iPad. Find it and lock it remotely", "Segurança: um motorista perdeu um iPad da empresa. Encontre e bloqueie à distância", "Seguridad: un conductor perdió un iPad de trabajo. Encuéntralo y bloquéalo a distancia"],
    ],
    nav: { dash: ["📊 Dashboard", "📊 Painel", "📊 Panel"], devs: ["💻 Devices", "💻 Aparelhos", "💻 Dispositivos"], apps: ["📦 Apps", "📦 Apps", "📦 Apps"], pol: ["📜 Policies", "📜 Políticas", "📜 Políticas"] },
    total: ["Devices", "Aparelhos", "Dispositivos"], compliant: ["Compliant", "Em conformidade", "Cumplen"], pending: ["Pending enrollment", "Aguardando cadastro", "Pendientes de inscripción"], issues: ["Need attention", "Precisam de atenção", "Requieren atención"],
    noPolicy: ["No compliance policy yet, so devices can't be checked. Create one in Policies.", "Ainda não há política de conformidade, então os aparelhos não são verificados. Crie uma em Políticas.", "Aún no hay política de cumplimiento, así que no se revisan los dispositivos. Crea una en Políticas."],
    col: { name: ["Device", "Aparelho", "Dispositivo"], os: ["OS", "SO", "SO"], user: ["User", "Usuário", "Usuario"], group: ["Group", "Grupo", "Grupo"], st: ["Status", "Status", "Estado"], act: ["Actions", "Ações", "Acciones"] },
    enroll: ["✅ Enroll", "✅ Cadastrar", "✅ Inscribir"], all: ["All", "Todos", "Todos"],
    q: ["How many iPads (iPadOS) are in the inventory?", "Quantos iPads (iPadOS) há no inventário?", "¿Cuántos iPads (iPadOS) hay en el inventario?"],
    qWrong: ["Not quite. Use the iPadOS filter button and count the rows.", "Quase. Use o filtro iPadOS e conte as linhas.", "Casi. Usa el filtro iPadOS y cuenta las filas."],
    qRight: ["Correct! Filters make big inventories easy.", "Certo! Filtros facilitam inventários grandes.", "¡Correcto! Los filtros facilitan los inventarios grandes."],
    st: { ok: ["Compliant", "Conforme", "Cumple"], bad: ["Not compliant", "Não conforme", "No cumple"], ne: ["Not evaluated", "Não avaliado", "No evaluado"], pend: ["Pending", "Pendente", "Pendiente"], lock: ["🔒 Locked", "🔒 Bloqueado", "🔒 Bloqueado"] },
    iss: { enc: ["Not encrypted", "Sem criptografia", "Sin cifrado"], pin: ["No PIN", "Sem PIN", "Sin PIN"], upd: ["OS out of date", "SO desatualizado", "SO desactualizado"] },
    fix: { enc: ["🔐 Turn on encryption", "🔐 Ativar criptografia", "🔐 Activar cifrado"], pin: ["📩 Ask user to set a PIN", "📩 Pedir PIN ao usuário", "📩 Pedir PIN al usuario"], upd: ["🔄 Push OS update", "🔄 Enviar atualização", "🔄 Enviar actualización"] },
    working: ["Sending to device…", "Enviando ao aparelho…", "Enviando al dispositivo…"],
    appsT: ["App catalog: choose who gets each app", "Catálogo de apps: escolha quem recebe cada app", "Catálogo de apps: elige quién recibe cada app"],
    assign: ["Assign to", "Atribuir a", "Asignar a"], none: ["Nobody", "Ninguém", "Nadie"], stud: ["Field staff", "Equipe de campo", "Personal de campo"], teach: ["Managers", "Gestores", "Gerentes"], alld: ["All devices", "Todos os aparelhos", "Todos los dispositivos"],
    block: ["⛔ Block", "⛔ Bloquear", "⛔ Bloquear"], blocked: ["⛔ Blocked", "⛔ Bloqueado", "⛔ Bloqueado"],
    apps: [
      ["Route Planner", ["Delivery routes and proof-of-delivery photos for drivers", "Rotas de entrega e fotos de comprovante para motoristas", "Rutas de reparto y fotos de comprobante para conductores"]],
      ["HR Portal", ["Managers approve timesheets and reviews here", "Gestores aprovam pontos e avaliações aqui", "Los gerentes aprueban horas y evaluaciones aquí"]],
      ["Company Portal", ["Self-service apps and IT help for everyone", "Apps e ajuda da TI para todos", "Apps y ayuda de TI para todos"]],
      ["FreeVPN Turbo", ["Unknown developer · asks for your work password", "Desenvolvedor desconhecido · pede sua senha do trabalho", "Desarrollador desconocido · pide tu contraseña del trabajo"]],
    ],
    gbStud: ["Field staff shouldn't get the managers' HR Portal: it shows everyone's pay and reviews. Give each group only what it needs (least privilege).", "A equipe de campo não deve receber o Portal de RH dos gestores: ele mostra salários e avaliações de todos. Dê a cada grupo só o que ele precisa (menor privilégio).", "El personal de campo no debe recibir el Portal de RR. HH. de los gerentes: muestra los sueldos y evaluaciones de todos. Da a cada grupo solo lo que necesita (mínimo privilegio)."],
    badApp: ["⚠️ Never deploy an unknown app that asks for passwords. Block it!", "⚠️ Nunca instale um app desconhecido que pede senhas. Bloqueie!", "⚠️ Nunca instales una app desconocida que pide contraseñas. ¡Bloquéala!"],
    polT: ["New compliance policy: rules every device must follow", "Nova política de conformidade: regras que todo aparelho deve seguir", "Nueva política de cumplimiento: reglas que todo dispositivo debe seguir"],
    pPin: ["Require a PIN or password to unlock", "Exigir PIN ou senha para desbloquear", "Exigir PIN o contraseña para desbloquear"], pEnc: ["Require storage encryption", "Exigir criptografia do armazenamento", "Exigir cifrado del almacenamiento"], pUpd: ["Require the latest OS updates", "Exigir as atualizações mais recentes do SO", "Exigir las últimas actualizaciones del SO"], pCam: ["Block the camera", "Bloquear a câmera", "Bloquear la cámara"],
    camTip: ["Blocking the camera would stop drivers from scanning package barcodes and photographing proof of delivery. Only block what you must.", "Bloquear a câmera impede os motoristas de ler códigos de barras dos pacotes e fotografar o comprovante de entrega. Bloqueie só o necessário.", "Bloquear la cámara impide a los conductores leer códigos de barras de los paquetes y fotografiar el comprobante de entrega. Bloquea solo lo necesario."],
    pAssign: ["Assign policy to", "Atribuir política a", "Asignar política a"], create: ["💾 Create policy", "💾 Criar política", "💾 Crear política"],
    polNeed: ["The policy needs PIN, encryption and OS updates, assigned to All devices.", "A política precisa de PIN, criptografia e atualizações, atribuída a Todos os aparelhos.", "La política necesita PIN, cifrado y actualizaciones, asignada a Todos los dispositivos."],
    polDone: ["Policy active ✅ Devices are being checked…", "Política ativa ✅ Verificando os aparelhos…", "Política activa ✅ Revisando los dispositivos…"],
    lost: ["Help desk ticket: \"Caio left his work iPad (IPAD-07) in a taxi after his last delivery.\"", "Chamado no suporte: \"O Caio esqueceu o iPad da empresa (IPAD-07) num táxi depois da última entrega.\"", "Ticket de soporte: \"Caio dejó su iPad de trabajo (IPAD-07) en un taxi después de su última entrega.\""],
    lock: ["🔒 Remote lock", "🔒 Bloquear à distância", "🔒 Bloqueo remoto"], wipe: ["🧹 Wipe", "🧹 Apagar tudo", "🧹 Borrar"],
    wipeTip: ["Wait! Wiping erases everything forever. First LOCK it with a message so whoever finds it can return it. Wipe only if it's truly stolen.", "Espere! Apagar tudo é para sempre. Primeiro BLOQUEIE com uma mensagem para quem achar devolver. Apague só se for roubo de verdade.", "¡Espera! Borrar elimina todo para siempre. Primero BLOQUÉALO con un mensaje para que quien lo encuentre lo devuelva. Borra solo si de verdad fue robado."],
    locked: ["Locked. The screen shows: \"This iPad belongs to TechQuest Logistics. Please call the front desk.\"", "Bloqueado. A tela mostra: \"Este iPad é da TechQuest Logística. Ligue para a recepção.\"", "Bloqueado. La pantalla muestra: \"Este iPad es de TechQuest Logística. Llama a recepción.\""],
    lostHint: ["Go to Devices, find IPAD-07 and choose the right action.", "Vá em Aparelhos, ache o IPAD-07 e escolha a ação certa.", "Ve a Dispositivos, busca IPAD-07 y elige la acción correcta."],
    allDone: ["Every device is managed, secure and compliant.", "Todos os aparelhos estão gerenciados, seguros e em conformidade.", "Todos los dispositivos están gestionados, seguros y cumplen."],
  };
  const DEVS = () => [
    { n: 'OFFICE-PC-01', os: 'Windows 11', u: 'Lia (manager)', g: 'teach', enc: 1, pin: 1, upd: 1, en: 1 },
    { n: 'OFFICE-PC-02', os: 'Windows 11', u: 'Ana', g: 'stud', enc: 0, pin: 1, upd: 1, en: 1 },
    { n: 'MAC-DESIGN-01', os: 'macOS', u: 'Bruno', g: 'stud', enc: 1, pin: 1, upd: 0, en: 1 },
    { n: 'IPAD-07', os: 'iPadOS', u: 'Caio', g: 'stud', enc: 1, pin: 0, upd: 1, en: 1 },
    { n: 'IPAD-08', os: 'iPadOS', u: 'Duda', g: 'stud', enc: 1, pin: 1, upd: 1, en: 1 },
    { n: 'CHROME-12', os: 'ChromeOS', u: 'Eva', g: 'stud', enc: 1, pin: 1, upd: 1, en: 1 },
    { n: 'PHONE-RUI', os: 'Android', u: 'Rui (manager)', g: 'teach', enc: 1, pin: 1, upd: 0, en: 1 },
    { n: 'TAB-NEW-1', os: 'Android', u: 'Fábio', g: 'stud', enc: 1, pin: 1, upd: 1, en: 0 },
    { n: 'TAB-NEW-2', os: 'Android', u: 'Gabi', g: 'stud', enc: 0, pin: 1, upd: 1, en: 0 },
  ];

  function mdm(el, a, ctx) {
    const { t, esc } = ctx;
    const D = DEVS();
    const S = { view: 'dash', filter: 'all', answered: false, qmsg: '', apps: ['none', 'none', 'none', 'none'], blocked: false, appMsg: '', pol: { pin: false, enc: false, upd: false, cam: false, to: 'none' }, polOn: false, polMsg: '', busy: {}, locked: false, lostMsg: '' };
    const issues = d => S.polOn ? ['enc', 'pin', 'upd'].filter(k => !d[k]) : [];
    const enrolled = () => D.filter(d => d.en);
    const pct = () => { const e = enrolled(); return Math.round(e.filter(d => issues(d).length === 0).length / e.length * 100); };
    const appsOk = () => S.apps[0] === 'stud' && S.apps[1] === 'teach' && S.apps[2] === 'all' && S.blocked;
    const done = () => [D.every(d => d.en), S.answered, appsOk(), S.polOn, S.polOn && enrolled().length === D.length && pct() === 100, S.locked];
    let fired = false;
    el.innerHTML = `<p class="inst">${t(L.inst)}</p><ul class="missions"></ul><div class="ca"><div class="ch"><span>☁️ TechQuest Cloud Admin Center</span><span class="hd"></span></div><div class="cbody"><nav></nav><main></main></div></div>`;
    const $ = s => el.querySelector(s);
    function missions() {
      const d = done(); const cur = d.indexOf(false);
      $('.missions').innerHTML = L.m.map((m, i) => `<li class="${d[i] ? 'ok' : i === cur ? 'cur' : ''}"><span class="ck">${d[i] ? '✅' : i === cur ? '👉' : '⬜'}</span><span>${t(m)}</span></li>`).join('');
      if (cur < 0 && !fired) { fired = true; ctx.toast(t(L.allDone)); ctx.done(); }
    }
    const status = d => !d.en ? `<span class="tag n">${t(L.st.pend)}</span>` : (d.n === 'IPAD-07' && S.locked) ? `<span class="tag y">${t(L.st.lock)}</span>` : !S.polOn ? `<span class="tag n">${t(L.st.ne)}</span>` : issues(d).length ? `<span class="tag r">${t(L.st.bad)}</span> <small>${issues(d).map(k => t(L.iss[k])).join(', ')}</small>` : `<span class="tag g">${t(L.st.ok)}</span>`;
    const grp = g => g === 'stud' ? t(L.stud) : t(L.teach);
    function actions(d, i) {
      if (!d.en) return `<button class="mini-btn" data-en="${i}">${t(L.enroll)}</button>`;
      let s = issues(d).map(k => S.busy[i + k] ? `<span class="tag y">${t(L.working)}</span>` : `<button class="mini-btn" data-fix="${i}" data-k="${k}">${t(L.fix[k])}</button>`).join('');
      if (d.n === 'IPAD-07' && done()[4] && !S.locked) s += `<button class="mini-btn" data-lock="1">${t(L.lock)}</button><button class="mini-btn" data-wipe="1">${t(L.wipe)}</button>`;
      return s;
    }
    function view() {
      const v = S.view;
      if (v === 'dash') {
        const e = enrolled(); const p = S.polOn ? pct() : null;
        const ring = p === null ? '' : `<svg viewBox="0 0 120 120" width="130"><circle cx="60" cy="60" r="48" fill="none" stroke="#E6E9F5" stroke-width="14"/><circle cx="60" cy="60" r="48" fill="none" stroke="${p === 100 ? '#16A36A' : p >= 60 ? '#F2A30F' : '#E0464B'}" stroke-width="14" stroke-dasharray="${(p / 100 * 301.6).toFixed(1)} 301.6" transform="rotate(-90 60 60)" stroke-linecap="round"/><text x="60" y="66" text-anchor="middle" font-size="22" font-weight="900">${p}%</text></svg>`;
        return `${done()[4] && !S.locked ? `<div class="alert">${t(L.lost)}<br><small>${t(L.lostHint)}</small></div>` : ''}<div class="kpis"><div class="kpi"><b>${e.length}</b>${t(L.total)}</div><div class="kpi"><b>${D.length - e.length}</b>${t(L.pending)}</div><div class="kpi"><b>${S.polOn ? e.filter(d => issues(d).length === 0).length : '—'}</b>${t(L.compliant)}</div><div class="kpi"><b>${S.polOn ? e.filter(d => issues(d).length).length : '—'}</b>${t(L.issues)}</div></div>${p === null ? `<div class="fb bad" style="font-weight:700">${t(L.noPolicy)}</div>` : `<div class="row">${ring}<div><b>${t(L.compliant)}</b><br>${e.filter(d => issues(d).length === 0).length} / ${e.length}</div></div>`}`;
      }
      if (v === 'devs') {
        const oses = ['all', 'Windows 11', 'macOS', 'iPadOS', 'ChromeOS', 'Android'];
        const rows = D.map((d, i) => [d, i]).filter(([d]) => S.filter === 'all' || d.os === S.filter);
        return `${done()[4] && !S.locked ? `<div class="alert">${t(L.lost)}</div>` : ''}${S.lostMsg}<div class="seg" style="margin-bottom:10px">${oses.map(o => `<button data-f="${o}" class="${S.filter === o ? 'on' : ''}">${o === 'all' ? t(L.all) : o}</button>`).join('')}</div>
          <table><tr><th>${t(L.col.name)}</th><th>${t(L.col.os)}</th><th>${t(L.col.user)}</th><th>${t(L.col.group)}</th><th>${t(L.col.st)}</th><th>${t(L.col.act)}</th></tr>${rows.map(([d, i]) => `<tr><td class="mono">${d.n}</td><td>${d.os}</td><td>${esc(d.u)}</td><td>${grp(d.g)}</td><td>${status(d)}</td><td>${actions(d, i)}</td></tr>`).join('')}</table>
          ${!S.answered && D.every(d => d.en) ? `<div class="panel tint" style="margin-top:12px"><b>❓ ${t(L.q)}</b><div class="seg" style="margin-top:8px">${[1, 2, 3, 4].map(n => `<button data-ans="${n}">${n}</button>`).join('')}</div>${S.qmsg}</div>` : S.answered ? `<div class="fb good" style="margin-top:10px">${t(L.qRight)}</div>` : ''}`;
      }
      if (v === 'apps') {
        const opts = [['none', L.none], ['stud', L.stud], ['teach', L.teach], ['all', L.alld]];
        return `<h4>${t(L.appsT)}</h4><table>${L.apps.map((ap, i) => `<tr><td><b>${ap[0]}</b><br><small>${t(ap[1])}</small></td><td>${i === 3 ? (S.blocked ? `<span class="tag r">${t(L.blocked)}</span>` : `<select data-app="3">${opts.map(o => `<option value="${o[0]}" ${S.apps[3] === o[0] ? 'selected' : ''}>${t(o[1])}</option>`).join('')}</select> <button class="mini-btn" data-block="1">${t(L.block)}</button>`) : `${t(L.assign)}: <select data-app="${i}">${opts.map(o => `<option value="${o[0]}" ${S.apps[i] === o[0] ? 'selected' : ''}>${t(o[1])}</option>`).join('')}</select>`}</td></tr>`).join('')}</table>${S.appMsg}`;
      }
      if (v === 'pol') {
        const P = S.pol; const sw = (k, lb) => `<p><span class="sw" data-p="${k}" ${S.polOn ? 'style="pointer-events:none;opacity:.7"' : ''}><i></i>${t(lb)}</span></p>`.replace('class="sw"', `class="sw ${P[k] ? 'on' : ''}"`);
        return `<h4>${t(L.polT)}</h4>${sw('pin', L.pPin)}${sw('enc', L.pEnc)}${sw('upd', L.pUpd)}${sw('cam', L.pCam)}${P.cam ? `<div class="fb bad">${t(L.camTip)}</div>` : ''}<div class="field" style="max-width:280px"><label>${t(L.pAssign)}</label><select class="pto" ${S.polOn ? 'disabled' : ''}>${[['none', L.none], ['stud', L.stud], ['teach', L.teach], ['all', L.alld]].map(o => `<option value="${o[0]}" ${P.to === o[0] ? 'selected' : ''}>${t(o[1])}</option>`).join('')}</select></div>${S.polOn ? `<div class="fb good">${t(L.polDone)}</div>` : `<button class="btn small pcr">${t(L.create)}</button>`}${S.polMsg}`;
      }
    }
    function draw() {
      $('.hd').textContent = `admin@techquest-logistics.example`;
      $('nav').innerHTML = Object.keys(L.nav).map(k => `<button data-v="${k}" class="${S.view === k ? 'on' : ''}">${t(L.nav[k])}</button>`).join('');
      $('nav').querySelectorAll('button').forEach(b => b.onclick = () => { S.view = b.dataset.v; draw(); });
      $('main').innerHTML = view(); bind(); missions();
    }
    function bind() {
      const m = $('main');
      m.querySelectorAll('[data-en]').forEach(b => b.onclick = () => { D[+b.dataset.en].en = 1; draw(); });
      m.querySelectorAll('[data-f]').forEach(b => b.onclick = () => { S.filter = b.dataset.f; draw(); });
      m.querySelectorAll('[data-ans]').forEach(b => b.onclick = () => { if (+b.dataset.ans === D.filter(d => d.os === 'iPadOS').length) { S.answered = true; S.qmsg = ''; } else S.qmsg = `<div class="fb bad">${t(L.qWrong)}</div>`; draw(); });
      m.querySelectorAll('[data-fix]').forEach(b => b.onclick = () => { const i = +b.dataset.fix, k = b.dataset.k; S.busy[i + k] = 1; draw(); setTimeout(() => { if (!document.body.contains(el)) return; D[i][k] = 1; delete S.busy[i + k]; draw(); }, 900); });
      m.querySelectorAll('[data-app]').forEach(s => s.onchange = () => { const i = +s.dataset.app; S.apps[i] = s.value; S.appMsg = i === 1 && (s.value === 'stud' || s.value === 'all') ? `<div class="fb bad">${t(L.gbStud)}</div>` : i === 3 && s.value !== 'none' ? `<div class="fb bad">${t(L.badApp)}</div>` : ''; draw(); });
      const bl = m.querySelector('[data-block]'); if (bl) bl.onclick = () => { S.blocked = true; S.apps[3] = 'none'; S.appMsg = ''; draw(); };
      m.querySelectorAll('[data-p]').forEach(s => s.onclick = () => { S.pol[s.dataset.p] = !S.pol[s.dataset.p]; draw(); });
      const pto = m.querySelector('.pto'); if (pto) pto.onchange = () => { S.pol.to = pto.value; };
      const pcr = m.querySelector('.pcr'); if (pcr) pcr.onclick = () => { const P = S.pol; if (P.pin && P.enc && P.upd && P.to === 'all') { S.polOn = true; S.polMsg = ''; } else S.polMsg = `<div class="fb bad">${t(L.polNeed)}</div>`; draw(); };
      const lk = m.querySelector('[data-lock]'); if (lk) lk.onclick = () => { S.locked = true; S.lostMsg = `<div class="fb good">${t(L.locked)}</div>`; draw(); };
      const wp = m.querySelector('[data-wipe]'); if (wp) wp.onclick = () => { S.lostMsg = `<div class="fb bad">${t(L.wipeTip)}</div>`; draw(); };
    }
    draw();
  }
  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { mdm: L });
  window.WIDGETS = Object.assign(window.WIDGETS || {}, { mdm });
})();
