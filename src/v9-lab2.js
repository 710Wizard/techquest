/* v9.3 Lab: drives & printers (map shares, add printers by IP or print server, CMD/PowerShell)
   and warranty & RMA (find the serial, vendor portal, diagnostics, case form, asset inventory).
   Practice copies only: the vendor "NovaTech" and every server, serial and number are made up. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const LABS = V9.LABS; const { T, shell, missions } = V9._lab;
  const low = s => String(s || '').trim().toLowerCase().replace(/\s+/g, ' ');
  const unc = s => { const m = String(s || '').trim().match(/^\\\\([a-z0-9.\-]+)\\([a-z0-9.\-]+)\\?$/i); return m ? [m[1].toLowerCase(), m[2].toLowerCase()] : null; };
  const X = {
    pc: TL(`📁 This PC|📁 Este Computador|📁 Este equipo`), pr: TL(`🖨️ Printers|🖨️ Impressoras|🖨️ Impresoras`), term: TL(`⌨️ Terminal|⌨️ Terminal|⌨️ Terminal`),
    map: TL(`Map network drive|Mapear unidade de rede|Conectar unidad de red`), drive: TL(`Drive|Unidade|Unidad`), folder: TL(`Folder|Pasta|Carpeta`), recon: TL(`Reconnect at sign-in|Reconectar ao entrar|Conectar de nuevo al iniciar sesión`), fin: TL(`Finish|Concluir|Finalizar`),
    disc: TL(`Disconnect|Desconectar|Desconectar`), local: TL(`Local disk|Disco local|Disco local`), broken: TL(`Disconnected|Desconectada|Desconectada`),
    add: TL(`Add device|Adicionar dispositivo|Agregar dispositivo`), manual: TL(`Add manually: IP address or \\\\server\\printer|Adicionar manualmente: IP ou \\\\servidor\\impressora|Agregar manualmente: IP o \\\\servidor\\impresora`), addB: TL(`Add|Adicionar|Agregar`), def: TL(`Set as default|Definir como padrão|Establecer como predeterminada`), isDef: TL(`Default|Padrão|Predeterminada`), found: TL(`Printers found on the network:|Impressoras encontradas na rede:|Impresoras encontradas en la red:`), none: TL(`No printers installed yet.|Nenhuma impressora instalada.|Aún no hay impresoras.`),
    noPr: TL(`No printer answered at that address.|Nenhuma impressora respondeu nesse endereço.|Ninguna impresora respondió en esa dirección.`), prOk: TL(`Printer added. Test page printed ✅|Impressora adicionada. Página de teste impressa ✅|Impresora agregada. Página de prueba impresa ✅`),
    ticket: TL(`🎫 Ticket|🎫 Chamado|🎫 Ticket`),
  };
  const ERR = {
    53: TL(`System error 53: The network path was not found.|Erro de sistema 53: O caminho da rede não foi encontrado.|Error de sistema 53: No se encontró la ruta de red.`),
    67: TL(`System error 67: The network name cannot be found.|Erro de sistema 67: Não foi possível encontrar o nome da rede.|Error de sistema 67: No se encuentra el nombre de red.`),
    5: TL(`System error 5: Access is denied.|Erro de sistema 5: Acesso negado.|Error de sistema 5: Acceso denegado.`),
    85: TL(`System error 85: The local device name is already in use.|Erro de sistema 85: O nome do dispositivo local já está em uso.|Error de sistema 85: El nombre del dispositivo local ya está en uso.`),
    bad: TL(`The syntax of this command is incorrect. Example: net use S: \\\\fs01\\public /persistent:yes|A sintaxe do comando está incorreta. Exemplo: net use S: \\\\fs01\\public /persistent:yes|La sintaxis del comando no es correcta. Ejemplo: net use S: \\\\fs01\\public /persistent:yes`),
  };

  // ======================= DRIVES & PRINTERS =======================
  const SRV = { fs01: { ip: '192.168.1.20', sh: { hr: 1, public: 1, finance: 0, it: 1 } }, ps01: { ip: '192.168.1.21', pr: { 'finance-printer': 'Finance-Printer' } } };
  LABS.drive = { ic: '🗂️', t: TL(`Drives & printers|Unidades e impressoras|Unidades e impresoras`), d: TL(`Map shared folders, fix a broken drive letter and add printers by IP or print server.|Mapeie pastas compartilhadas, conserte uma unidade quebrada e adicione impressoras pelo IP ou servidor de impressão.|Mapea carpetas compartidas, arregla una unidad rota y agrega impresoras por IP o servidor de impresión.`),
    run($app, A, lab) {
      let st, tab = 'pc', out = [], msg = null, scan = false;
      const fresh = () => ({ drv: {}, prn: [], def: null, choice: null });
      const say = (l, ok) => { msg = [ok ? 1 : 0, l]; };
      const mapD = (letter, path, persist) => {
        letter = String(letter || '').toUpperCase().replace(':', ''); const u = unc(path);
        if (!/^[D-Z]$/.test(letter) || !u) return ERR.bad;
        if (st.drv[letter]) return ERR[85];
        const s = SRV[u[0]]; if (!s) return ERR[53]; if (!s.sh || !(u[1] in s.sh)) return ERR[67]; if (!s.sh[u[1]]) return ERR[5];
        st.drv[letter] = { path: '\\\\' + u[0] + '\\' + u[1], persist: !!persist, ok: 1 }; return null;
      };
      const addPr = v => {
        v = String(v || '').trim(); const u = unc(v);
        if (/^192\.168\.1\.50$/.test(v) || low(v) === 'canon-hr') { if (!st.prn.includes('Canon-HR')) st.prn.push('Canon-HR'); return true; }
        if (/^192\.168\.1\.51$/.test(v)) { if (!st.prn.includes('HP-Lobby')) st.prn.push('HP-Lobby'); return true; }
        if (u && SRV[u[0]] && SRV[u[0]].pr && SRV[u[0]].pr[u[1]]) { const n = SRV[u[0]].pr[u[1]] + ' (ps01)'; if (!st.prn.includes(n)) st.prn.push(n); return true; }
        return false;
      };
      const cmd = line => {
        const raw = line.trim(); const l = low(raw); if (!l) return [];
        if (l === 'cls' || l === 'clear') { out = []; return null; }
        if (l === 'net use') { const k = Object.keys(st.drv); return k.length ? ['Status       Local     Remote', ...k.map(x => `${st.drv[x].ok ? 'OK          ' : 'Unavailable '} ${x}:        ${st.drv[x].path}`), 'The command completed successfully.'] : ['There are no entries in the list.']; }
        let m = raw.match(/^net use ([a-z]):?\s+\/d(elete)?$/i);
        if (m) { const L = m[1].toUpperCase(); if (!st.drv[L]) return ['The network connection could not be found.']; delete st.drv[L]; return [`${L}: was deleted successfully.`]; }
        m = raw.match(/^net use ([a-z]):?\s+(\\\\\S+)(\s+\/(persistent|p):(yes|no))?$/i);
        if (m) { const e = mapD(m[1], m[2], m[5] && m[5].toLowerCase() === 'yes'); return [e ? A.t(e) : 'The command completed successfully.']; }
        m = raw.match(/^new-psdrive\s+(?=.*-name\s+([a-z])\b)(?=.*-root\s+(\\\\\S+))(?=.*-psprovider\s+filesystem\b).*$/i);
        if (m) { const e = mapD(m[1], m[2], /-persist\b/i.test(raw)); return [e ? A.t(e) : `Name  Provider    Root\n----  --------    ----\n${m[1].toUpperCase()}     FileSystem  ${m[2]}`]; }
        m = raw.match(/^add-printer\s+-connectionname\s+(\\\\\S+)$/i);
        if (m) return [addPr(m[1]) ? A.t(X.prOk) : 'Add-Printer : The specified server does not exist, or the server or printer name is invalid.'];
        if (l === 'get-printer') return st.prn.length ? ['Name', '----', ...st.prn] : [''];
        m = l.match(/^ping\s+(\S+)$/);
        if (m) { const h = m[1]; const s = SRV[h] || Object.values(SRV).find(x => x.ip === h); const ip = s ? s.ip : /^192\.168\.1\.5[01]$/.test(h) ? h : null; return ip ? [`Pinging ${h} [${ip}] with 32 bytes of data:`, `Reply from ${ip}: bytes=32 time<1ms TTL=128`, `Reply from ${ip}: bytes=32 time<1ms TTL=128`, `Packets: Sent = 2, Received = 2, Lost = 0 (0% loss)`] : [`Ping request could not find host ${h}. Please check the name and try again.`]; }
        if (l === 'help' || l === '?') return ['net use · net use S: \\\\server\\share /persistent:yes · net use S: /delete', 'New-PSDrive -Name S -PSProvider FileSystem -Root \\\\server\\share -Persist', 'Add-Printer -ConnectionName \\\\server\\printer · Get-Printer · ping name · cls'];
        return [`'${raw.split(' ')[0]}' is not recognized here. Type help.`];
      };
      const M = [
        { t: TL(`New employee Bia (HR) needs the HR share as drive H:, and it must come back after every restart. The share is \\\\fs01\\hr.|A nova funcionária Bia (RH) precisa do compartilhamento do RH como unidade H:, e ele tem que voltar a cada reinício. O caminho é \\\\fs01\\hr.|La nueva empleada Bia (RRHH) necesita el recurso de RRHH como unidad H:, y debe volver tras cada reinicio. La ruta es \\\\fs01\\hr.`),
          hint: TL(`This PC → Map network drive → H: → \\\\fs01\\hr → tick "Reconnect at sign-in". Or in the Terminal: net use H: \\\\fs01\\hr /persistent:yes|Este Computador → Mapear unidade → H: → \\\\fs01\\hr → marque "Reconectar ao entrar". Ou no Terminal: net use H: \\\\fs01\\hr /persistent:yes|Este equipo → Conectar unidad → H: → \\\\fs01\\hr → marca "Conectar de nuevo". O en la Terminal: net use H: \\\\fs01\\hr /persistent:yes`),
          setup: () => { st = fresh(); tab = 'pc'; out = []; msg = null; }, check: () => !!(st.drv.H && st.drv.H.path === '\\\\fs01\\hr' && st.drv.H.persist && st.drv.H.ok) },
        { t: TL(`"My S: drive has a red X since the weekend." IT moved the shared folder from the old server fs-old to \\\\fs01\\public. Fix S:.|"Minha unidade S: está com X vermelho desde o fim de semana." A TI mudou a pasta do servidor antigo fs-old para \\\\fs01\\public. Conserte o S:.|"Mi unidad S: tiene una X roja desde el fin de semana." TI movió la carpeta del servidor viejo fs-old a \\\\fs01\\public. Arregla S:.`),
          hint: TL(`Try ping fs-old, then disconnect the old S: (net use S: /delete) and map S: again to \\\\fs01\\public with reconnect on.|Teste ping fs-old, depois desconecte o S: antigo (net use S: /delete) e mapeie S: de novo para \\\\fs01\\public com reconectar ligado.|Prueba ping fs-old, luego desconecta la S: vieja (net use S: /delete) y vuelve a mapear S: a \\\\fs01\\public con reconectar activado.`),
          setup: () => { st = fresh(); st.drv.S = { path: '\\\\fs-old\\shared', persist: true, ok: 0 }; tab = 'pc'; out = []; msg = null; }, check: () => !!(st.drv.S && st.drv.S.path === '\\\\fs01\\public' && st.drv.S.ok && st.drv.S.persist),
          win: TL(`The old path pointed to a server that no longer exists. Always ask what changed recently.|O caminho antigo apontava para um servidor que não existe mais. Sempre pergunte o que mudou recentemente.|La ruta vieja apuntaba a un servidor que ya no existe. Siempre pregunta qué cambió recientemente.`) },
        { t: TL(`HR's printer Canon-HR doesn't show up in "Add device". The label on it says IP 192.168.1.50. Install it.|A impressora do RH, Canon-HR, não aparece em "Adicionar dispositivo". A etiqueta diz IP 192.168.1.50. Instale.|La impresora de RRHH, Canon-HR, no aparece en "Agregar dispositivo". La etiqueta dice IP 192.168.1.50. Instálala.`),
          hint: TL(`Printers tab → "Add manually" → type 192.168.1.50 → Add. You can ping 192.168.1.50 first.|Aba Impressoras → "Adicionar manualmente" → digite 192.168.1.50 → Adicionar. Pode testar ping 192.168.1.50 antes.|Pestaña Impresoras → "Agregar manualmente" → escribe 192.168.1.50 → Agregar. Puedes probar ping 192.168.1.50 antes.`),
          setup: () => { st = fresh(); tab = 'pr'; out = []; msg = null; scan = false; }, check: () => st.prn.includes('Canon-HR') },
        { t: TL(`The finance team prints through the print server. Connect \\\\ps01\\Finance-Printer and make it the default printer.|A equipe financeira imprime pelo servidor de impressão. Conecte \\\\ps01\\Finance-Printer e deixe como padrão.|El equipo de finanzas imprime por el servidor de impresión. Conecta \\\\ps01\\Finance-Printer y déjala como predeterminada.`),
          hint: TL(`Printers → Add manually → \\\\ps01\\Finance-Printer, or Terminal: Add-Printer -ConnectionName \\\\ps01\\Finance-Printer. Then "Set as default".|Impressoras → Adicionar manualmente → \\\\ps01\\Finance-Printer, ou Terminal: Add-Printer -ConnectionName \\\\ps01\\Finance-Printer. Depois "Definir como padrão".|Impresoras → Agregar manualmente → \\\\ps01\\Finance-Printer, o Terminal: Add-Printer -ConnectionName \\\\ps01\\Finance-Printer. Luego "Establecer como predeterminada".`),
          setup: () => { st = fresh(); st.prn = ['HP-Lobby']; st.def = 'HP-Lobby'; tab = 'pr'; out = []; msg = null; scan = false; }, check: () => st.def === 'Finance-Printer (ps01)' },
        { t: TL(`Bia now asks for \\\\fs01\\finance. Try to map it as F:, read the error, then choose what to do.|Agora a Bia pede \\\\fs01\\finance. Tente mapear como F:, leia o erro e escolha o que fazer.|Ahora Bia pide \\\\fs01\\finance. Intenta mapearla como F:, lee el error y elige qué hacer.`),
          hint: TL(`"Access is denied" means the server answered but Bia isn't allowed. Access is approved by the data owner, not by the technician.|"Acesso negado" quer dizer que o servidor respondeu, mas a Bia não tem permissão. Quem aprova é o dono dos dados, não o técnico.|"Acceso denegado" significa que el servidor respondió pero Bia no tiene permiso. Lo aprueba el dueño de los datos, no el técnico.`),
          setup: () => { st = fresh(); st.drv.H = { path: '\\\\fs01\\hr', persist: true, ok: 1 }; st.ask = 1; tab = 'pc'; out = []; msg = null; }, check: () => st.choice === 'mgr',
          win: TL(`Right: escalate the access request for approval and note it in the ticket. Never use your admin account to "make it work".|Certo: encaminhe o pedido de acesso para aprovação e registre no chamado. Nunca use sua conta de admin para "funcionar".|Correcto: escala la solicitud para aprobación y anótalo en el ticket. Nunca uses tu cuenta de admin para "que funcione".`) },
      ];
      const CH = [['mgr', TL(`Ask Bia's manager (the data owner) to approve adding her to the Finance group, and note it in the ticket|Pedir ao gestor da Bia (dono dos dados) para aprovar a entrada dela no grupo Financeiro e registrar no chamado|Pedir al jefe de Bia (dueño de los datos) que apruebe agregarla al grupo Finanzas y anotarlo en el ticket`)], ['admin', TL(`Map the drive with your own admin account so it works today|Mapear com sua conta de admin para funcionar hoje|Mapearla con tu cuenta de admin para que funcione hoy`)], ['all', TL(`Give "Everyone" Full control on the finance folder|Dar Controle total para "Todos" na pasta financeiro|Dar Control total a "Todos" en la carpeta de finanzas`)]];
      const el = shell($app, A, lab, '');
      missions(el, A, 'drive', M, (body) => {
        const used = () => ['C'].concat(Object.keys(st.drv));
        const paint = () => {
          const tabs = [['pc', X.pc], ['pr', X.pr], ['term', X.term]];
          let h = '';
          if (tab === 'pc') {
            const free = 'DEFGHIJKLMNOPQRSTUVWXYZ'.split('').filter(x => !used().includes(x)).reverse();
            h = `<ul class="win-d dr-list"><li>💽 <b>C:</b> ${A.t(X.local)}</li>${Object.keys(st.drv).sort().map(k => { const d = st.drv[k]; return `<li class="${d.ok ? '' : 'bad'}">${d.ok ? '🗂️' : '❌'} <b>${k}:</b> <code>${A.esc(d.path)}</code> ${d.ok ? '' : `<small>(${A.t(X.broken)})</small>`} ${d.persist ? '🔁' : ''} <button class="btn small ghost" data-dc="${k}">${A.t(X.disc)}</button></li>`; }).join('')}</ul>
              <div class="dr-form"><b>${A.t(X.map)}</b><label>${A.t(X.drive)} <select class="dr-l">${free.map(x => `<option>${x}:</option>`).join('')}</select></label><label>${A.t(X.folder)} <input class="dr-p mono" placeholder="\\\\server\\share" autocomplete="off" autocapitalize="off" spellcheck="false"></label><label class="dr-c"><input type="checkbox" class="dr-r" checked> ${A.t(X.recon)}</label><button class="btn small dr-go">${A.t(X.fin)}</button></div>
              ${st.ask ? `<div class="win-a">${CH.map(([k, t]) => `<button class="${st.choice === k ? 'on' : ''}" data-ch="${k}">${A.t(t)}</button>`).join('')}</div>` : ''}`;
          }
          if (tab === 'pr') h = `<ul class="win-d">${st.prn.length ? st.prn.map(p => `<li>🖨️ <b>${A.esc(p)}</b> ${st.def === p ? `<span class="chip">✔ ${A.t(X.isDef)}</span>` : `<button class="btn small ghost" data-def="${A.esc(p)}">${A.t(X.def)}</button>`}</li>`).join('') : `<li class="muted">${A.t(X.none)}</li>`}</ul>
              <p><button class="btn small pr-scan">🔍 ${A.t(X.add)}</button></p>${scan ? `<div class="pr-found"><small>${A.t(X.found)}</small> <button class="btn small ghost" data-addp="192.168.1.51">🖨️ HP-Lobby</button></div>` : ''}
              <div class="dr-form"><label>${A.t(X.manual)} <input class="pr-in mono" placeholder="192.168.1.x" autocomplete="off" autocapitalize="off" spellcheck="false"></label><button class="btn small pr-go">${A.t(X.addB)}</button></div>`;
          if (tab === 'term') h = `<div class="term"><div class="bar"><i></i><i></i><i></i> Windows PowerShell</div><pre class="dr-out" aria-live="polite">${A.esc(out.join('\n'))}</pre><form class="dr-tf row"><span class="mono">PS C:\\&gt;</span><input class="dr-ti mono" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="command" placeholder="help"></form></div>`;
          body.innerHTML = `<div class="win"><div class="win-bar">🪟 Windows 11 <small>(practice copy)</small></div><div class="win-tabs" role="tablist">${tabs.map(([k, t]) => `<button role="tab" data-tab="${k}" class="${tab === k ? 'on' : ''}">${A.t(t)}</button>`).join('')}</div><div class="win-body">${h}</div>${msg ? `<div class="fb ${msg[0] ? 'good' : 'bad'}">${A.t(msg[1])}</div>` : ''}</div>`;
          body.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => { tab = b.dataset.tab; msg = null; paint(); });
          body.querySelectorAll('[data-dc]').forEach(b => b.onclick = () => { delete st.drv[b.dataset.dc]; msg = null; A.play('pop'); paint(); });
          body.querySelectorAll('[data-ch]').forEach(b => b.onclick = () => { st.choice = b.dataset.ch; A.play('click'); paint(); });
          body.querySelectorAll('[data-def]').forEach(b => b.onclick = () => { st.def = b.dataset.def; A.play('click'); paint(); });
          body.querySelectorAll('[data-addp]').forEach(b => b.onclick = () => { addPr(b.dataset.addp); say(X.prOk, 1); A.play('ok'); paint(); });
          const go = body.querySelector('.dr-go'); if (go) go.onclick = () => { const e = mapD(body.querySelector('.dr-l').value, body.querySelector('.dr-p').value, body.querySelector('.dr-r').checked); if (e) { say(e, 0); A.play('bad'); } else { msg = null; A.play('ok'); } paint(); };
          const sc = body.querySelector('.pr-scan'); if (sc) sc.onclick = () => { scan = true; paint(); };
          const pg = body.querySelector('.pr-go'); if (pg) pg.onclick = () => { const ok = addPr(body.querySelector('.pr-in').value); say(ok ? X.prOk : X.noPr, ok); A.play(ok ? 'ok' : 'bad'); paint(); };
          const tf = body.querySelector('.dr-tf'); if (tf) { const ti = body.querySelector('.dr-ti'); tf.onsubmit = ev => { ev.preventDefault(); const v = ti.value; const r = cmd(v); if (r !== null) out.push('PS C:\\> ' + v, ...r, ''); out = out.slice(-40); paint(); const n = body.querySelector('.dr-ti'); n && n.focus({ preventScroll: true }); }; }
        };
        paint();
      });
    } };

  // ======================= WARRANTY & RMA =======================
  const SER = 'NT7XK2P93', SER2 = 'NT3QL81', RMA = 'RMA-58213';
  const W = {
    cmdT: TL(`⌨️ Terminal|⌨️ Terminal|⌨️ Terminal`), diagT: TL(`🩺 Diagnostics|🩺 Diagnóstico|🩺 Diagnóstico`), portT: TL(`🌐 Vendor portal|🌐 Portal do fabricante|🌐 Portal del fabricante`), invT: TL(`📋 Inventory|📋 Inventário|📋 Inventario`),
    serial: TL(`Serial number|Número de série|Número de serie`), look: TL(`Check warranty|Consultar garantia|Consultar garantía`), notF: TL(`Serial number not found. Check every letter and number.|Número de série não encontrado. Confira cada letra e número.|Número de serie no encontrado. Revisa cada letra y número.`),
    runD: TL(`Run full diagnostics|Rodar diagnóstico completo|Ejecutar diagnóstico completo`), pass: TL(`PASS|OK|OK`), failW: TL(`FAIL|FALHOU|FALLÓ`),
    caseH: TL(`Open a warranty case|Abrir caso de garantia|Abrir caso de garantía`), part: TL(`Failed part|Peça com defeito|Pieza con falla`), code: TL(`Error code|Código de erro|Código de error`), tried: TL(`Steps already done|Passos já feitos|Pasos ya hechos`), svc: TL(`Service type|Tipo de atendimento|Tipo de servicio`), send: TL(`Submit case|Enviar caso|Enviar caso`),
    onsite: TL(`Technician visit (onsite)|Técnico no local (on-site)|Técnico en sitio`), mail: TL(`Mail-in to repair center|Enviar ao centro de reparo|Enviar al centro de reparación`),
    t1: TL(`Backed up the user's data|Fiz backup dos dados do usuário|Respaldé los datos del usuario`), t2: TL(`Ran the vendor diagnostics|Rodei o diagnóstico do fabricante|Ejecuté el diagnóstico del fabricante`), t3: TL(`Updated BIOS and drivers|Atualizei BIOS e drivers|Actualicé BIOS y controladores`), t4: TL(`Opened the laptop and swapped parts myself|Abri o notebook e troquei peças por conta própria|Abrí la laptop y cambié piezas por mi cuenta`),
    asset: TL(`Asset tag|Patrimônio|Etiqueta de activo`), model: TL(`Model|Modelo|Modelo`), user: TL(`User|Usuário|Usuario`), status: TL(`Status|Status|Estado`), notes: TL(`Notes|Observações|Notas`), save: TL(`Save|Salvar|Guardar`), saved: TL(`Saved.|Salvo.|Guardado.`),
    sUse: TL(`In use|Em uso|En uso`), sRep: TL(`In repair (vendor RMA)|Em reparo (RMA do fabricante)|En reparación (RMA del fabricante)`), sRet: TL(`Retired|Baixado|Dado de baja`),
  };
  const PARTS = [['battery', TL(`Battery|Bateria|Batería`)], ['ssd', TL(`SSD|SSD|SSD`)], ['ram', TL(`Memory (RAM)|Memória (RAM)|Memoria (RAM)`)], ['screen', TL(`Screen|Tela|Pantalla`)]];
  LABS.rma = { ic: '🏷️', t: TL(`Warranty & RMA desk|Balcão de garantia e RMA|Mostrador de garantía y RMA`), d: TL(`Find the serial number, check warranty, prove the fault, open the vendor case and update the inventory.|Ache o número de série, consulte a garantia, prove o defeito, abra o caso no fabricante e atualize o inventário.|Encuentra el número de serie, revisa la garantía, demuestra la falla, abre el caso con el fabricante y actualiza el inventario.`),
    run($app, A, lab) {
      let st, tab = 'cmd', out = [], msg = null;
      const fresh = () => ({ look: null, diag: 0, rma: null, f: { part: '', code: '', t: {}, svc: '' }, inv: { st: 'use', note: '' }, choice: null, two: 0 });
      const cmd = line => {
        const l = low(line); if (!l) return [];
        if (l === 'cls' || l === 'clear') { out = []; return null; }
        if (/^wmic bios get serialnumber$/.test(l)) return ['SerialNumber', SER];
        if (/^(get-ciminstance|gcim)\s+(-classname\s+)?win32_bios(\s*\|\s*select(-object)?\s+(-property\s+)?serialnumber)?$/.test(l)) return l.includes('select') ? ['SerialNumber', '------------', SER] : ['SMBIOSBIOSVersion : 1.21.0', 'Manufacturer      : NovaTech', 'Name              : NovaTech BIOS 1.21.0', 'SerialNumber      : ' + SER, 'Version           : NOVA - 1072009'];
        if (l === 'hostname') return ['TQ-0412'];
        if (l === 'help' || l === '?') return ['wmic bios get serialnumber', 'Get-CimInstance Win32_BIOS | Select SerialNumber', 'hostname · cls'];
        return [`'${line.trim().split(' ')[0]}' is not recognized here. Type help.`];
      };
      const M = [
        { t: TL(`Laptop TQ-0412's battery is swelling. First, find its serial number (the sticker is worn off) and check the warranty on the vendor portal.|A bateria do notebook TQ-0412 está estufando. Primeiro, ache o número de série (a etiqueta está apagada) e consulte a garantia no portal do fabricante.|La batería de la laptop TQ-0412 se está hinchando. Primero, encuentra el número de serie (la etiqueta está borrada) y revisa la garantía en el portal del fabricante.`),
          hint: TL(`Terminal: wmic bios get serialnumber (or Get-CimInstance Win32_BIOS). Then copy the serial into the Vendor portal.|Terminal: wmic bios get serialnumber (ou Get-CimInstance Win32_BIOS). Depois copie a série no Portal do fabricante.|Terminal: wmic bios get serialnumber (o Get-CimInstance Win32_BIOS). Luego copia la serie en el Portal del fabricante.`),
          setup: () => { st = fresh(); tab = 'cmd'; out = []; msg = null; }, check: () => st.look === SER },
        { t: TL(`Warranty is active with onsite service. Run the diagnostics, then open a case with the right part, error code, steps done and service type.|A garantia está ativa com atendimento no local. Rode o diagnóstico e abra o caso com a peça certa, código de erro, passos feitos e tipo de atendimento.|La garantía está activa con servicio en sitio. Ejecuta el diagnóstico y abre el caso con la pieza correcta, código de error, pasos hechos y tipo de servicio.`),
          hint: TL(`Diagnostics shows which test failed and its code. In the case: don't tick anything you shouldn't have done, and pick the service the warranty includes.|O diagnóstico mostra qual teste falhou e o código. No caso: não marque nada que não deveria ter feito e escolha o atendimento que a garantia inclui.|El diagnóstico muestra qué prueba falló y su código. En el caso: no marques nada que no debiste hacer y elige el servicio que incluye la garantía.`),
          setup: () => { st = fresh(); st.look = SER; tab = 'diag'; out = []; msg = null; }, check: () => st.rma === RMA },
        { t: TL(`Case approved! Update asset TQ-0412 in the inventory: status and a note with the RMA number.|Caso aprovado! Atualize o patrimônio TQ-0412 no inventário: status e uma observação com o número do RMA.|¡Caso aprobado! Actualiza el activo TQ-0412 en el inventario: estado y una nota con el número RMA.`),
          hint: TL(`Inventory → Status: In repair → Notes: include ${RMA} → Save.|Inventário → Status: Em reparo → Observações: inclua ${RMA} → Salvar.|Inventario → Estado: En reparación → Notas: incluye ${RMA} → Guardar.`),
          setup: () => { st = fresh(); st.look = SER; st.diag = 1; st.rma = RMA; tab = 'inv'; out = []; msg = null; }, check: () => st.inv.st === 'rep' && st.inv.note.toUpperCase().includes(RMA) },
        { t: TL(`Another laptop, TQ-0388 (serial ${SER2}), has a cracked screen. Check its warranty and choose the next step.|Outro notebook, TQ-0388 (série ${SER2}), está com a tela trincada. Consulte a garantia e escolha o próximo passo.|Otra laptop, TQ-0388 (serie ${SER2}), tiene la pantalla rota. Revisa la garantía y elige el siguiente paso.`),
          hint: TL(`Read the end date. Out of warranty means the company pays, so compare repair and replacement costs and let the manager decide.|Leia a data de fim. Fora da garantia, a empresa paga; compare o custo de reparo e de troca e deixe o gestor decidir.|Lee la fecha de fin. Fuera de garantía paga la empresa; compara el costo de reparar y reemplazar y deja que el jefe decida.`),
          setup: () => { st = fresh(); st.two = 1; tab = 'port'; out = []; msg = null; }, check: () => st.look === SER2 && st.choice === 'quote',
          win: TL(`Good call. Asset age and repair cost decide if it's worth fixing.|Boa decisão. A idade do equipamento e o custo do reparo decidem se vale consertar.|Buena decisión. La antigüedad y el costo de reparación deciden si vale la pena arreglarlo.`) },
      ];
      const CH = [['quote', TL(`Out of warranty: get a paid repair quote, compare it with a replacement, and ask the manager to approve|Fora da garantia: pedir orçamento do reparo, comparar com a troca e pedir aprovação ao gestor|Fuera de garantía: pedir presupuesto, compararlo con reemplazar y pedir aprobación al jefe`)], ['claim', TL(`Open a warranty claim anyway and say it's new|Abrir a garantia mesmo assim e dizer que é novo|Abrir el reclamo igual y decir que es nuevo`)], ['diy', TL(`Order the cheapest screen online and install it during lunch|Comprar a tela mais barata na internet e instalar no almoço|Comprar la pantalla más barata en internet e instalarla en el almuerzo`)]];
      const el = shell($app, A, lab, '');
      missions(el, A, 'rma', M, (body) => {
        const paint = () => {
          const tabs = [['cmd', W.cmdT], ['diag', W.diagT], ['port', W.portT], ['inv', W.invT]];
          let h = '';
          if (tab === 'cmd') h = `<div class="term"><div class="bar"><i></i><i></i><i></i> TQ-0412 · Command Prompt</div><pre class="dr-out" aria-live="polite">${A.esc(out.join('\n'))}</pre><form class="dr-tf row"><span class="mono">C:\\&gt;</span><input class="dr-ti mono" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="command" placeholder="help"></form></div>`;
          if (tab === 'diag') h = `<p><button class="btn small rm-diag">🩺 ${A.t(W.runD)}</button></p>${st.diag ? `<table class="win-t"><tr><th>Test</th><th></th><th>Code</th></tr>${[['Memory', 1], ['SSD', 1], ['CPU', 1], ['Battery health', 0], ['Display', 1], ['Fan', 1]].map(([n, ok]) => `<tr class="${ok ? '' : 'hot'}"><td>${n}</td><td>${ok ? '✅ ' + A.t(W.pass) : '❌ ' + A.t(W.failW)}</td><td>${ok ? '' : '2000-0131'}</td></tr>`).join('')}</table>` : ''}`;
          if (tab === 'port') {
            const res = st.look === SER ? `<div class="fb good">✅ NovaTech ProBook 14 · ${A.t(W.serial)} ${SER}<br>🛡️ ProSupport Onsite · <b>Active until 2027-03-15</b></div>` : st.look === SER2 ? `<div class="fb bad">⚠️ NovaTech ProBook 14 · ${A.t(W.serial)} ${SER2}<br>🛡️ Basic mail-in · <b>Expired 2025-06-30</b></div>` : '';
            const f = st.f;
            const form = st.look === SER && !st.two ? (st.rma ? `<div class="fb good">📦 ${A.t(W.caseH)}: <b>${st.rma}</b> · Onsite visit scheduled</div>` : `<div class="dr-form rm-form"><b>${A.t(W.caseH)}</b>
              <label>${A.t(W.part)} <select class="rm-part"><option value="">—</option>${PARTS.map(([k, t]) => `<option value="${k}" ${f.part === k ? 'selected' : ''}>${A.t(t)}</option>`).join('')}</select></label>
              <label>${A.t(W.code)} <input class="rm-code mono" value="${A.esc(f.code)}" placeholder="0000-0000" autocomplete="off"></label>
              <fieldset><legend>${A.t(W.tried)}</legend>${['t1', 't2', 't3', 't4'].map(k => `<label class="dr-c"><input type="checkbox" data-t="${k}" ${f.t[k] ? 'checked' : ''}> ${A.t(W[k])}</label>`).join('')}</fieldset>
              <label>${A.t(W.svc)} <select class="rm-svc"><option value="">—</option><option value="onsite" ${f.svc === 'onsite' ? 'selected' : ''}>${A.t(W.onsite)}</option><option value="mail" ${f.svc === 'mail' ? 'selected' : ''}>${A.t(W.mail)}</option></select></label>
              <button class="btn small rm-send">${A.t(W.send)}</button></div>`) : '';
            h = `<div class="browser-mini"><div class="win-bar">🌐 support.novatech.example <small>(practice)</small></div><div class="dr-form"><label>${A.t(W.serial)} <input class="rm-ser mono" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="NT…"></label><button class="btn small rm-look">${A.t(W.look)}</button></div>${res}${form}${st.look === SER2 ? `<div class="win-a">${CH.map(([k, t]) => `<button class="${st.choice === k ? 'on' : ''}" data-ch="${k}">${A.t(t)}</button>`).join('')}</div>` : ''}</div>`;
          }
          if (tab === 'inv') h = `<table class="win-t"><tr><th>${A.t(W.asset)}</th><th>${A.t(W.serial)}</th><th>${A.t(W.model)}</th><th>${A.t(W.user)}</th></tr><tr><td>TQ-0412</td><td>${SER}</td><td>ProBook 14</td><td>Ana Lima</td></tr><tr><td>TQ-0388</td><td>${SER2}</td><td>ProBook 14</td><td>Rafael Souza</td></tr></table>
              <div class="dr-form"><b>TQ-0412</b><label>${A.t(W.status)} <select class="rm-st">${[['use', W.sUse], ['rep', W.sRep], ['ret', W.sRet]].map(([k, t]) => `<option value="${k}" ${st.inv.st === k ? 'selected' : ''}>${A.t(t)}</option>`).join('')}</select></label><label>${A.t(W.notes)} <input class="rm-note" value="${A.esc(st.inv.note)}" autocomplete="off"></label><button class="btn small rm-save">${A.t(W.save)}</button></div>`;
          body.innerHTML = `<div class="win"><div class="win-bar">🏷️ IT asset desk <small>(practice copy)</small></div><div class="win-tabs" role="tablist">${tabs.map(([k, t]) => `<button role="tab" data-tab="${k}" class="${tab === k ? 'on' : ''}">${A.t(t)}</button>`).join('')}</div><div class="win-body">${h}</div>${msg ? `<div class="fb ${msg[0] ? 'good' : 'bad'}">${A.t(msg[1])}</div>` : ''}</div>`;
          const q = s => body.querySelector(s);
          body.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => { tab = b.dataset.tab; msg = null; paint(); });
          body.querySelectorAll('[data-ch]').forEach(b => b.onclick = () => { st.choice = b.dataset.ch; A.play('click'); paint(); });
          if (q('.rm-diag')) q('.rm-diag').onclick = () => { st.diag = 1; A.play('pop'); paint(); };
          if (q('.rm-look')) q('.rm-look').onclick = () => { const v = q('.rm-ser').value.trim().toUpperCase(); if (v === SER || v === SER2) { st.look = v; msg = null; A.play('ok'); } else { msg = [0, W.notF]; A.play('bad'); } paint(); };
          if (q('.rm-form')) {
            const sync = () => { st.f.part = q('.rm-part').value; st.f.code = q('.rm-code').value; st.f.svc = q('.rm-svc').value; body.querySelectorAll('[data-t]').forEach(c => { st.f.t[c.dataset.t] = c.checked; }); };
            q('.rm-send').onclick = () => {
              sync(); const f = st.f; let e = null;
              if (f.part !== 'battery') e = TL(`Vendor: our records and your diagnostics don't match that part. Check the diagnostics results.|Fabricante: nossos registros e seu diagnóstico não batem com essa peça. Veja o resultado do diagnóstico.|Fabricante: nuestros registros y tu diagnóstico no coinciden con esa pieza. Revisa el resultado del diagnóstico.`);
              else if (f.code.replace(/\s/g, '') !== '2000-0131') e = TL(`Vendor: please enter the exact error code from the diagnostics.|Fabricante: informe o código de erro exato do diagnóstico.|Fabricante: ingresa el código de error exacto del diagnóstico.`);
              else if (f.t.t4) e = TL(`Vendor: unauthorized repairs can void the warranty. Never open a device under warranty yourself.|Fabricante: reparos não autorizados podem cancelar a garantia. Nunca abra um aparelho na garantia por conta própria.|Fabricante: las reparaciones no autorizadas pueden anular la garantía. Nunca abras un equipo en garantía por tu cuenta.`);
              else if (!f.t.t1 || !f.t.t2) e = TL(`Team lead: back up the data and run diagnostics before every warranty case.|Líder: faça backup e rode o diagnóstico antes de todo caso de garantia.|Líder: respalda los datos y ejecuta el diagnóstico antes de cada caso de garantía.`);
              else if (f.svc !== 'onsite') e = TL(`This warranty includes a technician visit, so the laptop doesn't have to leave the office.|Esta garantia inclui técnico no local, então o notebook não precisa sair do escritório.|Esta garantía incluye técnico en sitio, así que la laptop no tiene que salir de la oficina.`);
              if (e) { msg = [0, e]; A.play('bad'); } else { st.rma = RMA; msg = [1, TL(`Case approved: ${RMA}. Write it in the ticket.|Caso aprovado: ${RMA}. Anote no chamado.|Caso aprobado: ${RMA}. Anótalo en el ticket.`)]; A.play('ok'); }
              paint();
            };
          }
          if (q('.rm-save')) q('.rm-save').onclick = () => { st.inv.st = q('.rm-st').value; st.inv.note = q('.rm-note').value; msg = [1, W.saved]; A.play('pop'); paint(); };
          const tf = q('.dr-tf'); if (tf) { const ti = q('.dr-ti'); tf.onsubmit = ev => { ev.preventDefault(); const v = ti.value; const r = cmd(v); if (r !== null) out.push('C:\\> ' + v, ...r, ''); out = out.slice(-40); paint(); const n = q('.dr-ti'); n && n.focus({ preventScroll: true }); }; }
        };
        paint();
      });
    } };
})();
