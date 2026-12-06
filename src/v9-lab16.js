/* Beta 1.2 Lab: Log triage, a night in the SOC (original TechQuest lab, fully offline).
   Filter one day of sign-in, firewall and Windows Security logs to find password guessing followed by a successful logon,
   an impossible-travel sign-in, a new admin account (persistence), then sort alerts into incident / informational / IT
   operations and write the first incident note. Windows event IDs are real: 4624 logon, 4625 failed logon, 4720 account
   created, 4728 member added to a security-enabled global group, 4740 account locked out. IPs use the documentation
   ranges (RFC 5737). Supports Security+ SY0-701 obj. 4.4 and 4.9, CySA+ and Tech+ domain 6. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const LABS = V9.LABS; const { shell, missions } = V9._lab;
  const X = {
    logs: TL(`Logs|Logs|Registros`), alerts: TL(`Alerts|Alertas|Alertas`), note: TL(`Incident note|Nota do incidente|Nota del incidente`),
    choose: TL(`(choose)|(escolha)|(elige)`), save: TL(`Save|Salvar|Guardar`), saved: TL(`Saved.|Salvo.|Guardado.`), all: TL(`All sources|Todas as fontes|Todas las fuentes`),
  };
  const SRC = { signin: TL(`Sign-ins|Logins|Inicios de sesión`), fw: TL(`Firewall|Firewall|Firewall`), win: TL(`Windows Security|Segurança do Windows|Seguridad de Windows`) };
  const ATK = '203.0.113.77';
  // ---- build the day's log: [id, time, source, text]
  const LOG = [];
  const add = (id, time, src, text) => LOG.push([id, time, src, text]);
  add('n1', '01:58:12', 'fw', 'ALLOW out TCP 10.10.2.15:51544 -> 52.96.0.10:443 (backup sync)');
  for (let i = 0; i < 30; i++) { const s = 10 + Math.floor(i * 270 / 30), mm = String(10 + Math.floor(s / 60)).padStart(2, '0'), ss = String(s % 60).padStart(2, '0'); add('f' + i, `02:${mm}:${ss}`, 'win', `4625 An account failed to log on. Account: ana.souza  Source IP: ${ATK}  Logon type: 3  Reason: bad password`); }
  add('w-succ', '02:15:02', 'win', `4624 An account was successfully logged on. Account: ana.souza  Source IP: ${ATK}  Logon type: 3`);
  add('fw-vpn', '02:15:40', 'fw', `ALLOW in UDP ${ATK}:41022 -> 198.51.100.10:443 (VPN session ana.souza)`);
  add('w-4720', '02:21:10', 'win', '4720 A user account was created. New account: svc-backup2  Created by: ana.souza');
  add('w-4728', '02:21:44', 'win', '4728 A member was added to a security-enabled global group. Member: svc-backup2  Group: Domain Admins  Changed by: ana.souza');
  for (let i = 0; i < 6; i++) add('scan' + i, `03:0${i}:1${i}`, 'fw', `DENY in TCP 198.51.100.200:${40000 + i * 7} -> 198.51.100.10:23 (telnet, blocked by policy)`);
  add('s1', '07:55:03', 'signin', 'Sign-in OK  user: maria.costa  location: São Paulo, BR  IP: 198.51.100.10  device: TQL-NB-114 (managed)');
  add('s-sp', '08:02:41', 'signin', 'Sign-in OK  user: joao.lima  location: São Paulo, BR  IP: 198.51.100.10  device: TQL-NB-087 (managed)');
  add('w2', '08:03:10', 'win', '4624 An account was successfully logged on. Account: joao.lima  Source IP: 10.10.4.87  Logon type: 2');
  add('s-fra', '08:20:15', 'signin', 'Sign-in OK  user: joao.lima  location: Frankfurt, DE  IP: 192.0.2.44  device: unknown (unmanaged)  MFA: approved by push');
  add('n2', '08:31:00', 'fw', 'ALLOW out TCP 10.10.4.87:50211 -> 151.101.1.69:443 (web)');
  for (let i = 0; i < 3; i++) add('p' + i, `09:1${i}:0${i}`, 'win', '4625 An account failed to log on. Account: pedro.alves  Source IP: 10.10.4.31  Logon type: 2  Reason: bad password');
  add('w-lock', '09:12:40', 'win', '4740 A user account was locked out. Account: pedro.alves  Caller: TQL-NB-031');
  add('s-lis', '09:05:22', 'signin', 'Sign-in OK  user: maria.costa  location: Lisbon, PT  IP: 192.0.2.150  device: TQL-NB-114 (managed)');
  add('s3', '09:40:18', 'signin', 'Sign-in OK  user: pedro.alves  location: São Paulo, BR  IP: 198.51.100.10  device: TQL-NB-031 (managed)');
  add('n3', '10:02:55', 'fw', 'ALLOW out TCP 10.10.2.50:9100 -> 10.10.2.51:9100 (print)');
  LOG.sort((a, b) => a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : 0);
  const ALERTS = [
    ['a1', TL(`30 failed logons for ana.souza from one external IP, then a success|30 logons falhos de ana.souza de um IP externo e depois um sucesso|30 inicios de sesión fallidos de ana.souza desde una IP externa y luego uno exitoso`), 'inc'],
    ['a2', TL(`Firewall blocked inbound telnet (port 23) scans from the internet|Firewall bloqueou varreduras de telnet (porta 23) vindas da internet|El firewall bloqueó escaneos de telnet (puerto 23) desde internet`), 'info'],
    ['a3', TL(`New account svc-backup2 added to Domain Admins at 02:21|Conta nova svc-backup2 adicionada a Domain Admins às 02:21|Cuenta nueva svc-backup2 agregada a Domain Admins a las 02:21`), 'inc'],
    ['a4', TL(`pedro.alves locked out after 3 wrong passwords on his own laptop|pedro.alves bloqueado após 3 senhas erradas no próprio notebook|pedro.alves bloqueado tras 3 contraseñas incorrectas en su propia laptop`), 'ops'],
    ['a5', TL(`Printer PRINT02 stopped answering SNMP|A impressora PRINT02 parou de responder SNMP|La impresora PRINT02 dejó de responder SNMP`), 'ops'],
    ['a6', TL(`Antivirus definitions updated on 212 PCs|Definições do antivírus atualizadas em 212 PCs|Definiciones del antivirus actualizadas en 212 PCs`), 'info'],
  ];
  const ALO = [['', X.choose], ['inc', TL(`Security incident: escalate now|Incidente de segurança: escalar agora|Incidente de seguridad: escalar ya`)], ['info', TL(`Informational: no action|Informativo: sem ação|Informativo: sin acción`)], ['ops', TL(`IT operations ticket|Chamado de operações de TI|Ticket de operaciones de TI`)]];
  const ACCTS = ['ana.souza', 'joao.lima', 'svc-backup2', 'maria.costa', 'pedro.alves'], BAD = ['ana.souza', 'joao.lima', 'svc-backup2'];
  const SEV = [['', X.choose], ['low', TL(`Low|Baixa|Baja`)], ['med', TL(`Medium|Média|Media`)], ['high', TL(`High|Alta|Alta`)]];
  const ACT = [['', X.choose],
    ['contain', TL(`Disable svc-backup2, reset passwords and revoke sessions for ana.souza and joao.lima, block ${ATK}|Desativar svc-backup2, redefinir senhas e encerrar sessões de ana.souza e joao.lima, bloquear ${ATK}|Desactivar svc-backup2, restablecer contraseñas y revocar sesiones de ana.souza y joao.lima, bloquear ${ATK}`)],
    ['wipe', TL(`Delete the logs so the attacker doesn't know we saw them|Apagar os logs para o atacante não saber que vimos|Borrar los registros para que el atacante no sepa que lo vimos`)],
    ['wait', TL(`Wait until Monday to see if it happens again|Esperar até segunda para ver se acontece de novo|Esperar al lunes para ver si vuelve a pasar`)],
    ['mail', TL(`Email all staff the attacker's IP and ask them to watch out|Mandar e-mail a todos com o IP do atacante pedindo atenção|Enviar un correo a todos con la IP del atacante pidiendo atención`)]];
  const same = (a, b) => a.length === b.length && a.every(x => b.includes(x));
  const fresh = () => ({ src: '', qy: '', mark: [], ip: '', al: {}, sev: '', acc: [], act: '', keep: false, noteDone: false });
  const SOL = [
    st => { st.ip = ATK; st.mark.push('w-succ'); },
    st => { st.mark.push('s-fra'); },
    st => { st.mark.push('w-4720', 'w-4728'); },
    st => { ALERTS.forEach(([k, , v]) => { st.al[k] = v; }); },
    st => { st.sev = 'high'; st.acc = BAD.slice(); st.act = 'contain'; st.keep = true; st.noteDone = true; },
  ];

  LABS.logs = { ic: '', t: TL(`Log triage: a night in the SOC|Triagem de logs: uma noite no SOC|Triaje de registros: una noche en el SOC`), d: TL(`Filter sign-in, firewall and Windows Security logs to find password guessing, an impossible-travel sign-in and a new admin account, sort the alerts and write the incident note. Offline.|Filtre logs de login, firewall e segurança do Windows para achar tentativa de senha, um login de viagem impossível e uma conta admin nova, separe os alertas e escreva a nota do incidente. Offline.|Filtra registros de inicio de sesión, firewall y seguridad de Windows para encontrar adivinación de contraseñas, un inicio de sesión de viaje imposible y una cuenta admin nueva, clasifica las alertas y escribe la nota del incidente. Sin conexión.`),
    run($app, A, lab) {
      let st = fresh(), tab = 'logs', msg = null;
      const reset = k => { st = fresh(); for (let j = 0; j < k; j++) SOL[j](st); msg = null; };
      const M = [
        { t: TL([`Monday, 08:45. The SIEM shows many failed logons overnight. Filter the Windows Security log, type the attacker's IP, and mark the line that shows the attack worked.`, `Segunda, 08:45. O SIEM mostra muitos logons falhos de madrugada. Filtre o log de Segurança do Windows, digite o IP do atacante e marque a linha que mostra que o ataque deu certo.`, `Lunes, 08:45. El SIEM muestra muchos inicios de sesión fallidos de madrugada. Filtra el registro de Seguridad de Windows, escribe la IP del atacante y marca la línea que muestra que el ataque funcionó.`]),
          hint: TL(`Search for 4625 (failed logon), note the source IP, then look for a 4624 (successful logon) from the same IP right after.|Busque 4625 (logon falho), anote o IP de origem e procure um 4624 (logon com sucesso) do mesmo IP logo depois.|Busca 4625 (inicio fallido), anota la IP de origen y luego busca un 4624 (inicio exitoso) desde la misma IP justo después.`),
          check: () => st.ip.trim() === ATK && st.mark.includes('w-succ'),
          why: () => st.ip.trim() !== ATK ? TL(`The IP isn't right yet. All the failures come from one external address.|O IP ainda não está certo. Todas as falhas vêm de um endereço externo.|La IP todavía no es correcta. Todos los fallos vienen de una dirección externa.`) : TL(`Mark the successful logon that came right after the failures.|Marque o logon com sucesso que veio logo depois das falhas.|Marca el inicio exitoso que vino justo después de los fallos.`),
          win: TL(`Many failures and then one success from the same outside IP means the attacker probably guessed the password. The success is the line that turns noise into an incident.|Muitas falhas e depois um sucesso do mesmo IP externo significa que o atacante provavelmente acertou a senha. O sucesso é a linha que transforma ruído em incidente.|Muchos fallos y luego un éxito desde la misma IP externa significa que el atacante probablemente adivinó la contraseña. El éxito es la línea que convierte el ruido en incidente.`) },
        { t: TL(`Check the sign-in log too. Mark the sign-in that can't be the real user. HR's travel calendar says maria.costa is at a supplier in Lisbon this week.|Confira o log de logins também. Marque o login que não pode ser o usuário de verdade. O calendário de viagens do RH diz que maria.costa está num fornecedor em Lisboa esta semana.|Revisa también el registro de inicios de sesión. Marca el inicio que no puede ser el usuario real. El calendario de viajes de RR. HH. dice que maria.costa está en un proveedor en Lisboa esta semana.`),
          hint: TL(`Same user, two countries, 18 minutes apart, on an unknown device.|Mesmo usuário, dois países, 18 minutos de diferença, num aparelho desconhecido.|Mismo usuario, dos países, 18 minutos de diferencia, en un equipo desconocido.`),
          check: () => st.mark.includes('s-fra') && !st.mark.includes('s-lis'),
          why: () => st.mark.includes('s-lis') ? TL(`Maria's Lisbon sign-in is expected: approved travel and her own managed laptop. Unmark it.|O login de Maria em Lisboa é esperado: viagem aprovada e o próprio notebook gerenciado. Desmarque.|El inicio de María en Lisboa es esperado: viaje aprobado y su propia laptop administrada. Desmárcalo.`) : TL(`Look for one user in two far-apart places too close in time.|Procure um usuário em dois lugares distantes com pouco tempo entre eles.|Busca un usuario en dos lugares lejanos con muy poco tiempo entre ellos.`),
          win: TL(`That's "impossible travel". The MFA push was approved, so João may have tapped Approve without thinking (MFA fatigue). Number matching in the authenticator app helps stop that.|Isso é "viagem impossível". O push do MFA foi aprovado, então o João pode ter tocado em Aprovar sem pensar (fadiga de MFA). A correspondência de números no app autenticador ajuda a evitar isso.|Eso es "viaje imposible". El push de MFA fue aprobado, así que João pudo tocar Aprobar sin pensar (fatiga de MFA). La coincidencia de números en la app autenticadora ayuda a evitarlo.`) },
        { t: TL(`Attackers who get in try to stay in. Find what ana.souza's account did after 02:15 and mark both lines.|Atacantes que entram tentam ficar. Ache o que a conta ana.souza fez depois de 02:15 e marque as duas linhas.|Los atacantes que entran intentan quedarse. Encuentra lo que hizo la cuenta ana.souza después de las 02:15 y marca las dos líneas.`),
          hint: TL(`Search for 4720 and 4728.|Busque 4720 e 4728.|Busca 4720 y 4728.`),
          check: () => st.mark.includes('w-4720') && st.mark.includes('w-4728'),
          why: () => TL(`A new account was created and then given admin rights. Mark both.|Uma conta nova foi criada e depois ganhou direitos de admin. Marque as duas.|Se creó una cuenta nueva y luego recibió derechos de admin. Marca las dos.`),
          win: TL(`This is persistence: a backdoor account that keeps working even after ana.souza's password is reset. New members of admin groups should always raise an alert.|Isso é persistência: uma conta de porta dos fundos que continua funcionando mesmo depois de redefinir a senha de ana.souza. Novos membros em grupos de admin sempre devem gerar alerta.|Esto es persistencia: una cuenta de puerta trasera que sigue funcionando aunque se restablezca la contraseña de ana.souza. Los nuevos miembros de grupos de admin siempre deben generar una alerta.`) },
        { t: TL(`Six alerts are waiting in the queue. Sort each one.|Seis alertas estão na fila. Classifique cada um.|Seis alertas esperan en la cola. Clasifica cada una.`),
          hint: TL(`Blocked and expected = informational. Broken but not an attack = IT operations. Signs of an attacker inside = incident.|Bloqueado e esperado = informativo. Quebrado mas sem ataque = operações de TI. Sinal de atacante dentro = incidente.|Bloqueado y esperado = informativo. Roto pero sin ataque = operaciones de TI. Señales de un atacante dentro = incidente.`),
          check: () => ALERTS.every(([k, , v]) => st.al[k] === v),
          why: () => TL([`${ALERTS.filter(([k, , v]) => st.al[k] !== v).length} still wrong or empty.`, `${ALERTS.filter(([k, , v]) => st.al[k] !== v).length} ainda errado(s) ou vazio(s).`, `${ALERTS.filter(([k, , v]) => st.al[k] !== v).length} todavía incorrecta(s) o vacía(s).`]),
          win: TL(`Most alerts are noise. Good triage is fast on the noise, so there's time for the two that matter. If a "noisy" alert keeps coming, tune the rule instead of ignoring it.|A maioria dos alertas é ruído. Boa triagem é rápida no ruído, para sobrar tempo para os dois que importam. Se um alerta "barulhento" não para, ajuste a regra em vez de ignorar.|La mayoría de las alertas son ruido. Un buen triaje es rápido con el ruido, para que quede tiempo para las dos que importan. Si una alerta "ruidosa" no para, ajusta la regla en vez de ignorarla.`) },
        { t: TL(`Write the first incident note for the security lead: severity, affected accounts, the first action, and keep the evidence.|Escreva a primeira nota do incidente para o responsável de segurança: severidade, contas afetadas, primeira ação e preservar as evidências.|Escribe la primera nota del incidente para el responsable de seguridad: severidad, cuentas afectadas, primera acción y conservar la evidencia.`),
          hint: TL(`A domain admin backdoor is high severity. Three accounts are involved; one is just a locked-out user. Contain first, and export the logs before changing anything.|Uma porta dos fundos com admin de domínio é severidade alta. Três contas estão envolvidas; uma é só um usuário bloqueado. Contenha primeiro e exporte os logs antes de mudar qualquer coisa.|Una puerta trasera con admin de dominio es severidad alta. Hay tres cuentas involucradas; una es solo un usuario bloqueado. Contén primero y exporta los registros antes de cambiar nada.`),
          check: () => st.noteDone && st.sev === 'high' && same(st.acc, BAD) && st.act === 'contain' && st.keep,
          why: () => !st.noteDone ? TL(`Save the note first.|Salve a nota primeiro.|Guarda la nota primero.`) : st.act === 'wipe' ? TL(`Deleting logs destroys the evidence and may break the law and company policy. Never.|Apagar logs destrói as evidências e pode violar a lei e a política da empresa. Nunca.|Borrar registros destruye la evidencia y puede violar la ley y la política de la empresa. Nunca.`) : st.act === 'mail' ? TL(`Mass emails cause panic and tip off the attacker if a mailbox is compromised. Contain quietly and let the security lead communicate.|E-mails em massa causam pânico e avisam o atacante se uma caixa estiver comprometida. Contenha em silêncio e deixe o responsável de segurança comunicar.|Los correos masivos causan pánico y avisan al atacante si un buzón está comprometido. Contén en silencio y deja que el responsable de seguridad comunique.`) : !st.keep ? TL(`Preserve the evidence: export the logs before you change accounts.|Preserve as evidências: exporte os logs antes de mexer nas contas.|Conserva la evidencia: exporta los registros antes de cambiar las cuentas.`) : !same(st.acc, BAD) ? TL(`Check the accounts: who was actually used by the attacker?|Confira as contas: quais o atacante realmente usou?|Revisa las cuentas: ¿cuáles usó realmente el atacante?`) : TL(`An attacker with domain admin rights is not low or medium.|Um atacante com direitos de admin de domínio não é baixa nem média.|Un atacante con derechos de admin de dominio no es baja ni media.`),
          win: TL(`Order matters: preserve evidence, contain, then eradicate and recover, and finish with lessons learned. Under the LGPD, if personal data may have been exposed, the company's encarregado decides whether to notify the ANPD and the people affected.|A ordem importa: preservar evidências, conter, depois erradicar e recuperar, e terminar com as lições aprendidas. Pela LGPD, se dados pessoais podem ter sido expostos, o encarregado da empresa decide se notifica a ANPD e os titulares afetados.|El orden importa: conservar la evidencia, contener, luego erradicar y recuperar, y terminar con las lecciones aprendidas. Según la LGPD, si se pudieron exponer datos personales, el encargado de la empresa decide si notifica a la ANPD y a las personas afectadas.`) },
      ];
      const TABS = ['logs', 'logs', 'logs', 'alerts', 'note'];
      M.forEach((m, k) => { m.setup = force => { if (force || k === 0 || !M.slice(0, k).every(x => x.check())) reset(k); tab = TABS[k]; msg = null; }; });
      const el = shell($app, A, lab, '');
      missions(el, A, 'logs', M, (body) => {
        const say = (ok, t) => { msg = [ok, t]; A.play(ok ? 'ok' : 'bad'); };
        const sel = (cls, opts, cur, attr = '') => `<select class="${cls}" ${attr}>${opts.map(([v, l]) => `<option value="${v}" ${String(v) === String(cur) ? 'selected' : ''}>${A.esc(typeof l === 'string' ? l : A.t(l))}</option>`).join('')}</select>`;
        const shown = () => LOG.filter(([, , s, tx]) => (!st.src || s === st.src) && (!st.qy || tx.toLowerCase().includes(st.qy.toLowerCase())));
        const paint = (keepFocus) => {
          let h = '';
          if (tab === 'logs') {
            const rows = shown();
            h = `<div class="dr-form lt-bar"><div class="row">${sel('lt-src', [['', X.all], ['signin', SRC.signin], ['fw', SRC.fw], ['win', SRC.win]], st.src)}<input class="lt-q mono" placeholder="${A.esc(A.t(TL(`Search: 4625, an IP, a user…|Buscar: 4625, um IP, um usuário…|Buscar: 4625, una IP, un usuario…`)))}" value="${A.esc(st.qy)}" autocomplete="off"></div><p class="xs-st lt-n">${A.t(TL([`Showing ${rows.length} of ${LOG.length} lines · ${st.mark.length} marked as evidence · tap a line to mark it`, `Mostrando ${rows.length} de ${LOG.length} linhas · ${st.mark.length} marcadas como evidência · toque numa linha para marcar`, `Mostrando ${rows.length} de ${LOG.length} líneas · ${st.mark.length} marcadas como evidencia · toca una línea para marcarla`]))}</p></div>
              <div class="lt-list">${rows.map(([id, tm, s, tx]) => `<button class="lt-r ${st.mark.includes(id) ? 'on' : ''}" data-ln="${id}" aria-pressed="${st.mark.includes(id)}"><span class="lt-t mono">${tm}</span><span class="lt-s lt-${s}">${A.esc(A.t(SRC[s]))}</span><span class="lt-x mono">${A.esc(tx)}</span></button>`).join('') || `<p class="xs-st">${A.t(TL(`No lines match.|Nenhuma linha encontrada.|Ninguna línea coincide.`))}</p>`}</div>
              <div class="dr-form"><label>${A.t(TL(`Attacker IP|IP do atacante|IP del atacante`))}<input class="lt-ip mono" value="${A.esc(st.ip)}" autocomplete="off" inputmode="decimal"></label><button class="btn small lt-igo">${A.t(X.save)}</button></div>`;
          }
          if (tab === 'alerts') h = `<div class="dr-form"><b>${A.t(TL(`Alert queue|Fila de alertas|Cola de alertas`))}</b>${ALERTS.map(([k, l]) => `<div class="ph-tk"><p>${A.esc(A.t(l))}</p>${sel('lt-a', ALO, st.al[k] || '', `data-al="${k}"`)}</div>`).join('')}<button class="btn small lt-ago">${A.t(X.save)}</button></div>`;
          if (tab === 'note') h = `<div class="dr-form"><b>${A.t(TL(`Incident INC-2026-1130|Incidente INC-2026-1130|Incidente INC-2026-1130`))}</b><label>${A.t(TL(`Severity|Severidade|Severidad`))} ${sel('lt-sev', SEV, st.sev)}</label><p class="xs-st">${A.t(TL(`Affected accounts|Contas afetadas|Cuentas afectadas`))}</p>${ACCTS.map(a => `<label class="row"><input type="checkbox" data-acc="${a}" ${st.acc.includes(a) ? 'checked' : ''}> <span class="mono">${a}</span></label>`).join('')}<label>${A.t(TL(`First action|Primeira ação|Primera acción`))} ${sel('lt-act', ACT, st.act)}</label><label class="row"><input type="checkbox" class="lt-keep" ${st.keep ? 'checked' : ''}> ${A.t(TL(`Export a copy of the logs before changing anything|Exportar uma cópia dos logs antes de mudar qualquer coisa|Exportar una copia de los registros antes de cambiar nada`))}</label><p class="xs-st">${A.t(TL([`Evidence attached: ${st.mark.length} log lines`, `Evidência anexada: ${st.mark.length} linhas de log`, `Evidencia adjunta: ${st.mark.length} líneas de registro`]))}</p><button class="btn small lt-ngo">${A.t(TL(`Save note|Salvar nota|Guardar nota`))}</button></div>`;
          const tabs = [['logs', X.logs], ['alerts', X.alerts], ['note', X.note]];
          body.innerHTML = `<div class="win"><div class="win-bar">${UIC('shield', 16)} SIEM <small>(${A.t(TL(`practice data, offline|dados de treino, offline|datos de práctica, sin conexión`))})</small></div><div class="win-tabs">${tabs.map(([k, t]) => `<button data-tab="${k}" class="${tab === k ? 'on' : ''}">${A.t(t)}</button>`).join('')}</div><div class="win-a">${h}${msg ? `<div class="fb ${msg[0] ? 'good' : 'bad'}">${A.t(msg[1])}</div>` : ''}</div></div>`;
          const q = s => body.querySelector(s); const all = (s, f) => body.querySelectorAll(s).forEach(f);
          all('[data-tab]', b => b.onclick = () => { tab = b.dataset.tab; msg = null; paint(); });
          if (q('.lt-src')) q('.lt-src').onchange = () => { st.src = q('.lt-src').value; paint(); };
          if (q('.lt-q')) { q('.lt-q').oninput = () => { st.qy = q('.lt-q').value; paint(true); }; if (keepFocus) { const i = q('.lt-q'); i.focus(); i.setSelectionRange(i.value.length, i.value.length); } }
          all('[data-ln]', b => b.onclick = () => { const i = st.mark.indexOf(b.dataset.ln); if (i >= 0) st.mark.splice(i, 1); else st.mark.push(b.dataset.ln); msg = null; paint(); });
          if (q('.lt-ip')) q('.lt-ip').oninput = () => { st.ip = q('.lt-ip').value; };
          if (q('.lt-igo')) q('.lt-igo').onclick = () => { st.ip = q('.lt-ip').value; say(1, X.saved); paint(); };
          all('[data-al]', s => s.onchange = () => { st.al[s.dataset.al] = s.value; });
          if (q('.lt-ago')) q('.lt-ago').onclick = () => { all('[data-al]', s => { st.al[s.dataset.al] = s.value; }); say(1, X.saved); paint(); };
          if (q('.lt-sev')) q('.lt-sev').onchange = () => { st.sev = q('.lt-sev').value; st.noteDone = false; };
          all('[data-acc]', c => c.onchange = () => { st.acc = []; all('[data-acc]', x => { if (x.checked) st.acc.push(x.dataset.acc); }); st.noteDone = false; });
          if (q('.lt-act')) q('.lt-act').onchange = () => { st.act = q('.lt-act').value; st.noteDone = false; };
          if (q('.lt-keep')) q('.lt-keep').onchange = () => { st.keep = q('.lt-keep').checked; st.noteDone = false; };
          if (q('.lt-ngo')) q('.lt-ngo').onclick = () => { st.noteDone = true; say(1, X.saved); paint(); };
        };
        paint();
      });
      V9._logs = { get st() { return st; }, LOG };
    } };
})();
