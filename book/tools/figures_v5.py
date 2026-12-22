# TechQuest Library, Volume 5 (Modern Device Management) figures.
# Executed inside tools/figures.py after figures_v4.py, so it shares T, box, text, arrow, svg, C, INK, MUTED, LINE, FIGS, _node, _line.


def _s(v, L):
    return v if isinstance(v, str) else v[L]


# ---------------------------------------------------------------- Chapter 1: the big picture
def v5_ch01_shift(L):
    title = T('From the office network to identity and the cloud', 'Da rede do escritório para a identidade e a nuvem', 'De la red de la oficina a la identidad y la nube')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    cols = [(30, 'slate', T('Traditional management', 'Gerenciamento tradicional', 'Gestión tradicional'),
             [T('Devices joined to an on-premises domain', 'Dispositivos ingressados num domínio local', 'Dispositivos unidos a un dominio local'),
              T('Group Policy needs line of sight to a DC', 'A Diretiva de Grupo precisa enxergar um DC', 'La directiva de grupo necesita ver un DC'),
              T('Images built and applied by IT', 'Imagens criadas e aplicadas pela TI', 'Imágenes creadas y aplicadas por TI'),
              T('VPN to reach anything at home', 'VPN para acessar qualquer coisa de casa', 'VPN para llegar a todo desde casa'),
              T('Trust = being inside the network', 'Confiança = estar dentro da rede', 'Confianza = estar dentro de la red')]),
            (480, 'blue', T('Modern management', 'Gerenciamento moderno', 'Gestión moderna'),
             [T('Devices joined to a cloud identity (Entra ID)', 'Dispositivos ingressados numa identidade na nuvem (Entra ID)', 'Dispositivos unidos a una identidad en la nube (Entra ID)'),
              T('MDM policy over the internet (Intune)', 'Política de MDM pela internet (Intune)', 'Directiva MDM por internet (Intune)'),
              T('Factory image shipped to the user (Autopilot)', 'Imagem de fábrica enviada ao usuário (Autopilot)', 'Imagen de fábrica enviada al usuario (Autopilot)'),
              T('Cloud apps reached directly, any network', 'Apps na nuvem acessados direto, de qualquer rede', 'Apps en la nube accesibles desde cualquier red'),
              T('Trust = verified user + healthy device', 'Confiança = usuário verificado + dispositivo saudável', 'Confianza = usuario verificado + dispositivo sano')])]
    for x, col, head, items in cols:
        b += box(x, 60, 410, 340, col, 14) + text(x + 205, 92, head[L], 15, 800, C[col][1])
        for i, it in enumerate(items):
            b += box(x + 20, 112 + i * 56, 370, 44, col, 8) + text(x + 205, 139 + i * 56, it[L], 11, 700, INK)
    b += arrow(442, 230, 476, 230)
    b += text(W / 2, 440, T('The management tools moved to the cloud because the users, apps and data already had.', 'As ferramentas de gerenciamento foram para a nuvem porque usuários, apps e dados já tinham ido.', 'Las herramientas de gestión se fueron a la nube porque usuarios, apps y datos ya estaban allí.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch01_stack(L):
    title = T('The building blocks of modern management', 'Os blocos do gerenciamento moderno', 'Los componentes de la gestión moderna')[L]
    W, H = 920, 500; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 56, 860, 70, 'violet', 12) + text(460, 84, T('Microsoft Entra ID: users, groups, devices, apps, sign-in, Conditional Access', 'Microsoft Entra ID: usuários, grupos, dispositivos, apps, entrada, Acesso Condicional', 'Microsoft Entra ID: usuarios, grupos, dispositivos, apps, inicio de sesión, acceso condicional')[L], 13, 800, C['violet'][1]) + text(460, 108, T('identity: who you are and what you may reach', 'identidade: quem você é e o que pode acessar', 'identidad: quién eres y a qué puedes llegar')[L], 11, 700, INK)
    mid = [('blue', 'Microsoft Intune', T('MDM and MAM: enroll,\nconfigure, comply,\napps, updates', 'MDM e MAM: registrar,\nconfigurar, conformidade,\napps, atualizações', 'MDM y MAM: inscribir,\nconfigurar, cumplimiento,\napps, actualizaciones')),
           ('teal', 'Windows Autopilot', T('first-run setup of new\nor reset Windows PCs\nwithout imaging', 'configuração inicial de PCs\nWindows novos ou redefinidos\nsem imagem', 'configuración inicial de PC\nWindows nuevos o\nrestablecidos sin imagen')),
           ('rose', 'Defender for Endpoint', T('detects attacks,\nreports device risk\nto Intune', 'detecta ataques,\ninforma o risco do\ndispositivo ao Intune', 'detecta ataques,\ninforma el riesgo del\ndispositivo a Intune')),
           ('amber', 'Windows 365', T('Cloud PCs streamed\nto any device,\nmanaged in Intune', 'Cloud PCs transmitidos\npara qualquer dispositivo,\ngerenciados no Intune', 'Cloud PC transmitidos\na cualquier dispositivo,\ngestionados en Intune'))]
    for i, (col, n, d) in enumerate(mid):
        x = 30 + i * 218
        b += box(x, 150, 206, 150, col, 12) + text(x + 103, 180, n, 13, 800, C[col][1]) + text(x + 103, 214, d[L], 11, 700, INK)
    plats = [('slate', 'Windows', T('Entra join, Autopilot,\nWindows Update', 'Entra join, Autopilot,\nWindows Update', 'Entra join, Autopilot,\nWindows Update')),
             ('slate', 'iOS · iPadOS · macOS', T('Apple Business,\nAutomated Device Enrollment', 'Apple Business,\nAutomated Device Enrollment', 'Apple Business,\nAutomated Device Enrollment')),
             ('slate', 'Android', T('Android Enterprise,\nManaged Google Play', 'Android Enterprise,\nManaged Google Play', 'Android Enterprise,\nManaged Google Play'))]
    for i, (col, n, d) in enumerate(plats):
        x = 30 + i * 290
        b += box(x, 330, 280, 100, 'green', 12) + text(x + 140, 360, n, 13, 800, C['green'][1]) + text(x + 140, 388, d[L], 11, 700, INK)
    b += text(W / 2, 466, T('Admin centres: entra.microsoft.com · intune.microsoft.com · security.microsoft.com. Automation: Microsoft Graph and PowerShell.', 'Centros de administração: entra.microsoft.com · intune.microsoft.com · security.microsoft.com. Automação: Microsoft Graph e PowerShell.', 'Centros de administración: entra.microsoft.com · intune.microsoft.com · security.microsoft.com. Automatización: Microsoft Graph y PowerShell.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch01_mdm(L):
    title = T('How MDM reaches a device: push, check-in, policy, report', 'Como o MDM chega ao dispositivo: push, check-in, política, relatório', 'Cómo llega MDM al dispositivo: push, check-in, directiva, informe')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    nodes = [(110, 'blue', T('Admin', 'Administrador', 'Administrador'), T('changes a policy\nin Intune', 'altera uma política\nno Intune', 'cambia una directiva\nen Intune')),
             (330, 'violet', T('MDM service', 'Serviço de MDM', 'Servicio MDM'), T('queues the change\nfor each device', 'enfileira a mudança\npara cada dispositivo', 'pone el cambio en cola\npara cada dispositivo')),
             (550, 'amber', T('Push service', 'Serviço de push', 'Servicio push'), 'APNs · WNS · FCM'),
             (770, 'teal', T('Device', 'Dispositivo', 'Dispositivo'), T('wakes up and\nchecks in', 'acorda e\nfaz check-in', 'despierta y\nhace check-in'))]
    for x, col, n, d in nodes:
        b += box(x - 80, 70, 160, 110, col, 12) + text(x, 100, n[L], 13, 800, C[col][1]) + text(x, 130, _s(d, L), 11, 700, INK)
    b += arrow(190, 125, 250, 125) + arrow(410, 125, 470, 125) + arrow(630, 125, 690, 125)
    for i, (lab, col) in enumerate([(T('1 · "you have something waiting" (no data in the push)', '1 · "há algo esperando por você" (sem dados no push)', '1 · "tienes algo pendiente" (sin datos en el push)'), 'amber'),
                                    (T('2 · device opens a secure session to the MDM service', '2 · o dispositivo abre uma sessão segura com o serviço de MDM', '2 · el dispositivo abre una sesión segura con el servicio MDM'), 'teal'),
                                    (T('3 · MDM sends commands and settings', '3 · o MDM envia comandos e configurações', '3 · MDM envía comandos y ajustes'), 'violet'),
                                    (T('4 · device applies them and reports status and inventory', '4 · o dispositivo aplica e informa status e inventário', '4 · el dispositivo los aplica e informa estado e inventario'), 'teal'),
                                    (T('5 · compliance is evaluated and sent to Entra ID for Conditional Access', '5 · a conformidade é avaliada e enviada ao Entra ID para o Acesso Condicional', '5 · se evalúa el cumplimiento y se envía a Entra ID para el acceso condicional'), 'blue')]):
        y = 216 + i * 40
        b += box(120, y, 680, 32, col, 8) + text(460, y + 21, lab[L], 11, 700, INK)
    b += text(W / 2, 438, T('Devices also check in on a schedule, so a missed push only delays a change.', 'Os dispositivos também fazem check-in periódico, então um push perdido só atrasa a mudança.', 'Los dispositivos también hacen check-in periódico: un push perdido solo retrasa el cambio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch01_owner(L):
    title = T('Who owns the device decides how much IT controls', 'Quem é dono do dispositivo decide quanto a TI controla', 'Quién es dueño del dispositivo decide cuánto controla TI')[L]
    W, H = 920, 410; b = text(W / 2, 30, title, 19, 700)
    b += f"<defs><linearGradient id='own' x1='0' x2='1'><stop offset='0' stop-color='{C['blue'][1]}'/><stop offset='1' stop-color='{C['green'][1]}'/></linearGradient></defs>"
    b += f"<rect x='40' y='62' width='840' height='14' rx='7' fill='url(#own)'/>"
    b += text(40, 98, T('more company control', 'mais controle da empresa', 'más control de la empresa')[L], 11, 800, C['blue'][1], anchor='start') + text(880, 98, T('more user privacy', 'mais privacidade do usuário', 'más privacidad del usuario')[L], 11, 800, C['green'][1], anchor='end')
    cols = [('blue', T('Corporate, dedicated', 'Corporativo, dedicado', 'Corporativo, dedicado'), T('kiosk, shared iPad,\nscanner, meeting room', 'quiosque, iPad compartilhado,\nleitor, sala de reunião', 'quiosco, iPad compartido,\nlector, sala de reuniones'), T('full MDM, locked\nto a few apps', 'MDM completo, travado\nem poucos apps', 'MDM completo, bloqueado\na pocas apps')),
            ('violet', T('Corporate, one user', 'Corporativo, um usuário', 'Corporativo, un usuario'), T('company laptop or\nphone for work only', 'notebook ou celular da\nempresa só para trabalho', 'portátil o móvil de la\nempresa solo para trabajo'), T('full MDM, supervised,\nwipe allowed', 'MDM completo, supervisionado,\napagar permitido', 'MDM completo, supervisado,\nborrado permitido')),
            ('teal', T('Corporate, personal use', 'Corporativo, uso pessoal', 'Corporativo, uso personal'), T('COPE: company phone\nwith a private side', 'COPE: celular da empresa\ncom um lado pessoal', 'COPE: móvil de la empresa\ncon un lado personal'), T('MDM plus a separate\nwork area', 'MDM mais uma área de\ntrabalho separada', 'MDM más un área de\ntrabajo separada')),
            ('green', T('Personal (BYOD)', 'Pessoal (BYOD)', 'Personal (BYOD)'), T("employee's own phone\nor home computer", 'celular ou computador\npessoal do funcionário', 'móvil u ordenador\npersonal del empleado'), T('user enrollment or\nMAM only: protect the\napps, not the device', 'registro de usuário ou\nsó MAM: proteger os\napps, não o dispositivo', 'inscripción de usuario o\nsolo MAM: proteger las\napps, no el dispositivo'))]
    for i, (col, n, ex, ctl) in enumerate(cols):
        x = 30 + i * 218
        b += box(x, 120, 206, 230, col, 12) + text(x + 103, 150, n[L], 13, 800, C[col][1], wrapn=22)
        b += text(x + 103, 190, ex[L], 11, 700, INK) + f"<line x1='{x + 20}' y1='{236}' x2='{x + 186}' y2='{236}' stroke='{LINE}' stroke-width='1.5'/>"
        b += text(x + 103, 266, ctl[L], 11, 800, C[col][1])
    b += text(W / 2, 386, T('Match the enrollment type to ownership before you write a single policy.', 'Escolha o tipo de registro pela propriedade antes de escrever qualquer política.', 'Elige el tipo de inscripción según la propiedad antes de escribir ninguna directiva.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch01_zt(L):
    title = T('Zero Trust sign-in: user, device and risk decide access', 'Entrada Zero Trust: usuário, dispositivo e risco decidem o acesso', 'Inicio de sesión Zero Trust: usuario, dispositivo y riesgo deciden el acceso')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    sig = [T('Who: user and group', 'Quem: usuário e grupo', 'Quién: usuario y grupo'), T('Device: compliant? joined?', 'Dispositivo: em conformidade? ingressado?', 'Dispositivo: ¿cumple? ¿unido?'), T('Where: location, network', 'Onde: local, rede', 'Dónde: ubicación, red'), T('App being opened', 'App que está sendo aberto', 'App que se abre'), T('Risk: sign-in and user', 'Risco: entrada e usuário', 'Riesgo: inicio de sesión y usuario')]
    b += text(140, 70, T('Signals', 'Sinais', 'Señales')[L], 14, 800, C['blue'][1])
    for i, s in enumerate(sig):
        b += box(30, 86 + i * 62, 220, 48, 'blue', 8) + text(140, 115 + i * 62, s[L], 11, 700, INK)
        b += arrow(250, 110 + i * 62, 360, 240)
    b += box(360, 170, 200, 140, 'violet', 14) + text(460, 214, T('Conditional', 'Acesso', 'Acceso')[L], 15, 800, C['violet'][1]) + text(460, 238, T('Access', 'Condicional', 'condicional')[L], 15, 800, C['violet'][1]) + text(460, 272, T('evaluates policies', 'avalia as políticas', 'evalúa las directivas')[L], 11, 700, INK)
    out = [('green', T('Allow', 'Permitir', 'Permitir'), T('compliant device, normal sign-in', 'dispositivo em conformidade, entrada normal', 'dispositivo que cumple, inicio normal')),
           ('amber', T('Allow with conditions', 'Permitir com condições', 'Permitir con condiciones'), T('require MFA, app protection, limited session', 'exigir MFA, proteção de app, sessão limitada', 'exigir MFA, protección de app, sesión limitada')),
           ('rose', T('Block', 'Bloquear', 'Bloquear'), T('unknown or non-compliant device, high risk', 'dispositivo desconhecido ou fora de conformidade, risco alto', 'dispositivo desconocido o que no cumple, riesgo alto'))]
    b += text(760, 70, T('Decision', 'Decisão', 'Decisión')[L], 14, 800, C['violet'][1])
    for i, (col, n, d) in enumerate(out):
        y = 100 + i * 100
        b += box(620, y, 280, 80, col, 10) + text(760, y + 30, n[L], 13, 800, C[col][1]) + text(760, y + 56, d[L], 10, 700, INK, wrapn=40)
        b += arrow(560, 240, 620, y + 40)
    b += text(W / 2, 440, T('Intune supplies the device signal; Entra ID makes the decision at every sign-in.', 'O Intune fornece o sinal do dispositivo; o Entra ID decide a cada entrada.', 'Intune aporta la señal del dispositivo; Entra ID decide en cada inicio de sesión.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch01-shift': v5_ch01_shift, 'v5-ch01-stack': v5_ch01_stack, 'v5-ch01-mdm': v5_ch01_mdm, 'v5-ch01-owner': v5_ch01_owner, 'v5-ch01-zt': v5_ch01_zt})


# ---------------------------------------------------------------- Chapter 2: Entra ID tenants, users, groups, roles
def v5_ch02_tenant(L):
    title = T('Inside a Microsoft Entra tenant', 'Por dentro de um locatário do Microsoft Entra', 'Dentro de un inquilino de Microsoft Entra')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 860, 380, 'violet', 16) + text(460, 80, T('Tenant: one organisation · tenant ID (GUID) · techquestlab.onmicrosoft.com + verified custom domains', 'Locatário: uma organização · ID do locatário (GUID) · techquestlab.onmicrosoft.com + domínios personalizados verificados', 'Inquilino: una organización · ID de inquilino (GUID) · techquestlab.onmicrosoft.com + dominios personalizados verificados')[L], 12, 800, C['violet'][1])
    items = [('blue', T('Users', 'Usuários', 'Usuarios'), T('members and guests\ncloud-only or synced', 'membros e convidados\nsó na nuvem ou sincronizados', 'miembros e invitados\nsolo nube o sincronizados')),
             ('teal', T('Groups', 'Grupos', 'Grupos'), T('security · Microsoft 365\nassigned or dynamic', 'segurança · Microsoft 365\natribuídos ou dinâmicos', 'seguridad · Microsoft 365\nasignados o dinámicos')),
             ('amber', T('Devices', 'Dispositivos', 'Dispositivos'), T('joined · hybrid joined\nregistered', 'ingressados · híbridos\nregistrados', 'unidos · híbridos\nregistrados')),
             ('green', T('Applications', 'Aplicativos', 'Aplicaciones'), T('enterprise apps\napp registrations', 'apps empresariais\nregistros de apps', 'apps empresariales\nregistros de apps')),
             ('rose', T('Roles', 'Funções', 'Roles'), T('built-in and custom\nscoped assignments', 'internas e personalizadas\natribuições com escopo', 'integrados y personalizados\nasignaciones con ámbito')),
             ('slate', T('Admin units', 'Unidades administrativas', 'Unidades administrativas'), T('slices of the directory\nfor delegation', 'fatias do diretório\npara delegar', 'partes del directorio\npara delegar'))]
    for i, (col, n, d) in enumerate(items):
        x = 60 + (i % 3) * 270; y = 104 + (i // 3) * 130
        b += box(x, y, 250, 110, col, 12) + text(x + 125, y + 32, n[L], 14, 800, C[col][1]) + text(x + 125, y + 62, d[L], 11, 700, INK)
    b += box(60, 370, 790, 46, 'slate', 10) + text(455, 398, T('Settings: tenant properties · company branding · user, group, device and external collaboration settings · licences', 'Configurações: propriedades do locatário · identidade visual · usuários, grupos, dispositivos e colaboração externa · licenças', 'Ajustes: propiedades del inquilino · personalización de marca · usuarios, grupos, dispositivos y colaboración externa · licencias')[L], 11, 700, INK)
    b += text(W / 2, 455, T('Editions: Free · P1 (Conditional Access, dynamic groups) · P2 (ID Protection, PIM) · ID Governance add-on', 'Edições: Free · P1 (Acesso Condicional, grupos dinâmicos) · P2 (ID Protection, PIM) · complemento ID Governance', 'Ediciones: Free · P1 (acceso condicional, grupos dinámicos) · P2 (ID Protection, PIM) · complemento ID Governance')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch02_groups(L):
    title = T('Group types and membership types', 'Tipos de grupo e tipos de associação', 'Tipos de grupo y tipos de pertenencia')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    hdr = [T('Assigned', 'Atribuído', 'Asignado'), T('Dynamic user', 'Usuário dinâmico', 'Usuario dinámico'), T('Dynamic device', 'Dispositivo dinâmico', 'Dispositivo dinámico')]
    for j, h in enumerate(hdr):
        b += box(250 + j * 215, 56, 205, 44, 'slate', 8) + text(352 + j * 215, 84, h[L], 13, 800, INK)
    rows = [('blue', T('Security group', 'Grupo de segurança', 'Grupo de seguridad'), T('access to apps, policies,\nlicences, Intune targeting', 'acesso a apps, políticas,\nlicenças, destino no Intune', 'acceso a apps, directivas,\nlicencias, destino en Intune'), ['✓', '✓', '✓']),
            ('teal', T('Microsoft 365 group', 'Grupo do Microsoft 365', 'Grupo de Microsoft 365'), T('shared mailbox, calendar,\nfiles, Teams', 'caixa, calendário,\narquivos, Teams', 'buzón, calendario,\narchivos, Teams'), ['✓', '✓', '✗']),
            ('rose', T('Role-assignable group', 'Grupo atribuível a função', 'Grupo asignable a roles'), T('holds Entra roles;\nset only at creation', 'recebe funções do Entra;\ndefinido só na criação', 'recibe roles de Entra;\nsolo al crearlo'), ['✓', '✗', '✗'])]
    for i, (col, n, d, marks) in enumerate(rows):
        y = 116 + i * 96
        b += box(30, y, 210, 84, col, 10) + text(135, y + 28, n[L], 12, 800, C[col][1], wrapn=30) + text(135, y + 56, d[L], 9, 700, INK)
        for j, m in enumerate(marks):
            ok = m == '✓'
            b += box(250 + j * 215, y, 205, 84, 'green' if ok else 'rose', 10) + text(352 + j * 215, y + 52, m, 28, 800, C['green' if ok else 'rose'][1])
    b += text(W / 2, 420, T('Dynamic rules: user.department -eq "Finance" · device.deviceOSType -startsWith "iOS". Members can\'t be added by hand.', 'Regras dinâmicas: user.department -eq "Finance" · device.deviceOSType -startsWith "iOS". Membros não podem ser adicionados à mão.', 'Reglas dinámicas: user.department -eq "Finance" · device.deviceOSType -startsWith "iOS". No se pueden añadir miembros a mano.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch02_roles(L):
    title = T('Least privilege: pick the smallest role that does the job', 'Privilégio mínimo: escolha a menor função que resolve', 'Privilegio mínimo: elige el rol más pequeño que haga el trabajo')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', 'Global Administrator', T('everything; keep fewer than five, plus emergency accounts', 'tudo; mantenha menos de cinco, mais contas de emergência', 'todo; menos de cinco, más cuentas de emergencia')),
            ('rose', 'Privileged Role Administrator', T('assigns roles and manages PIM', 'atribui funções e gerencia o PIM', 'asigna roles y gestiona PIM')),
            ('amber', 'User Administrator', T('users and groups, resets most passwords', 'usuários e grupos, redefine a maioria das senhas', 'usuarios y grupos, restablece casi todas las contraseñas')),
            ('amber', 'Intune Administrator', T('everything in Intune', 'tudo no Intune', 'todo en Intune')),
            ('amber', 'Conditional Access Administrator', T('Conditional Access policies', 'políticas de Acesso Condicional', 'directivas de acceso condicional')),
            ('blue', 'Helpdesk Administrator', T('passwords of non-admins, invalidate sessions', 'senhas de não administradores, invalidar sessões', 'contraseñas de no administradores, invalidar sesiones')),
            ('blue', 'Groups Administrator', T('groups and group settings', 'grupos e configurações de grupos', 'grupos y ajustes de grupos')),
            ('blue', 'License Administrator', T('licence assignments, usage location', 'atribuição de licenças, local de uso', 'asignación de licencias, ubicación de uso')),
            ('green', 'Global Reader', T('read everything, change nothing', 'lê tudo, não altera nada', 'lee todo, no cambia nada'))]
    for i, (col, n, d) in enumerate(rows):
        y = 56 + i * 40
        b += box(40 + (0 if col == 'rose' else 30 if col == 'amber' else 60 if col == 'blue' else 90), y, 300, 32, col, 8) + text(190 + (0 if col == 'rose' else 30 if col == 'amber' else 60 if col == 'blue' else 90), y + 21, n, 11, 800, C[col][1])
        b += text(460, y + 21, d[L], 11, 700, INK, anchor='start')
    b += box(40, 424, 840, 32, 'violet', 8) + text(460, 445, T('Assign at the narrowest scope (an administrative unit or one app), through PIM when possible, to groups that are role-assignable.', 'Atribua no menor escopo (uma unidade administrativa ou um app), pelo PIM quando possível, a grupos atribuíveis a funções.', 'Asigna en el ámbito más pequeño (una unidad administrativa o una app), con PIM cuando sea posible, a grupos asignables a roles.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch02_au(L):
    title = T('Administrative units: delegate a slice of the directory', 'Unidades administrativas: delegue uma fatia do diretório', 'Unidades administrativas: delega una parte del directorio')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 56, 860, 60, 'slate', 12) + text(460, 82, T('Tenant scope: a role assigned here applies to every user, group and device', 'Escopo do locatário: uma função atribuída aqui vale para todos os usuários, grupos e dispositivos', 'Ámbito del inquilino: un rol asignado aquí se aplica a todos los usuarios, grupos y dispositivos')[L], 12, 800, INK) + text(460, 104, T('Global Administrator · User Administrator (tenant-wide)', 'Administrador Global · Administrador de Usuários (todo o locatário)', 'Administrador global · Administrador de usuarios (todo el inquilino)')[L], 11, 700, MUTED)
    aus = [('blue', T('AU: Brazil', 'UA: Brasil', 'UA: Brasil'), T('Helpdesk Administrator\nscoped to this AU', 'Administrador de Assistência\nTécnica com escopo nesta UA', 'Administrador de soporte\ncon ámbito en esta UA'), T('users in Brazil\n(dynamic: country = BR)', 'usuários no Brasil\n(dinâmica: país = BR)', 'usuarios en Brasil\n(dinámica: país = BR)')),
           ('teal', T('AU: Spain', 'UA: Espanha', 'UA: España'), T('Helpdesk Administrator\nscoped to this AU', 'Administrador de Assistência\nTécnica com escopo nesta UA', 'Administrador de soporte\ncon ámbito en esta UA'), T('users in Spain\n(dynamic: country = ES)', 'usuários na Espanha\n(dinâmica: país = ES)', 'usuarios en España\n(dinámica: país = ES)')),
           ('rose', T('AU: Executives', 'UA: Executivos', 'UA: Directivos'), T('restricted management:\nonly roles scoped here', 'gerenciamento restrito:\nsó funções com escopo aqui', 'administración restringida:\nsolo roles con ámbito aquí'), T('CEO, CFO and their\ndevices', 'CEO, CFO e seus\ndispositivos', 'CEO, CFO y sus\ndispositivos'))]
    for i, (col, n, r, m) in enumerate(aus):
        x = 40 + i * 290
        b += box(x, 150, 260, 230, col, 14) + text(x + 130, 180, n[L], 14, 800, C[col][1])
        b += box(x + 16, 198, 228, 70, col, 8) + text(x + 130, 226, r[L], 11, 700, INK)
        b += box(x + 16, 284, 228, 80, 'slate', 8) + text(x + 130, 316, m[L], 11, 700, INK)
    b += text(W / 2, 410, T('Adding a group to an AU scopes the group itself, not its members. AUs cannot be nested.', 'Adicionar um grupo a uma UA dá escopo ao grupo, não aos membros. UAs não podem ser aninhadas.', 'Añadir un grupo a una UA da ámbito sobre el grupo, no sobre sus miembros. Las UA no se pueden anidar.')[L], 12, 800, INK)
    b += text(W / 2, 434, T('Licence: Entra ID P1 for each AU administrator (and for members of dynamic AUs).', 'Licença: Entra ID P1 para cada administrador de UA (e para membros de UAs dinâmicas).', 'Licencia: Entra ID P1 para cada administrador de UA (y para miembros de UA dinámicas).')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch02_effective(L):
    title = T('Effective permissions: who can do what, where?', 'Permissões efetivas: quem pode fazer o quê, onde?', 'Permisos efectivos: ¿quién puede hacer qué, y dónde?')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    parts = [('blue', T('Principal', 'Entidade', 'Entidad'), T('a user, a role-assignable\ngroup, or an app', 'um usuário, um grupo\natribuível ou um app', 'un usuario, un grupo\nasignable o una app')),
             ('violet', T('Role definition', 'Definição da função', 'Definición del rol'), T('the list of allowed\nactions', 'a lista de ações\npermitidas', 'la lista de acciones\npermitidas')),
             ('teal', T('Scope', 'Escopo', 'Ámbito'), T('tenant, administrative\nunit, or one object', 'locatário, unidade\nadministrativa ou um objeto', 'inquilino, unidad\nadministrativa o un objeto'))]
    for i, (col, n, d) in enumerate(parts):
        x = 40 + i * 290
        b += box(x, 60, 250, 110, col, 12) + text(x + 125, 92, n[L], 14, 800, C[col][1]) + text(x + 125, 124, d[L], 11, 700, INK)
        if i < 2:
            b += text(x + 270, 122, '+', 26, 800, INK)
    b += arrow(460, 172, 460, 210)
    b += box(160, 212, 600, 54, 'amber', 12) + text(460, 245, T('Role assignment = principal + role + scope (active or eligible)', 'Atribuição de função = entidade + função + escopo (ativa ou qualificada)', 'Asignación de rol = entidad + rol + ámbito (activa o apta)')[L], 13, 800, C['amber'][1])
    checks = [T('Assigned directly or through a group?', 'Atribuída diretamente ou por grupo?', '¿Asignada directamente o por un grupo?'), T('Is the target inside the scope (AU membership)?', 'O alvo está dentro do escopo (membro da UA)?', '¿Está el destino dentro del ámbito (miembro de la UA)?'), T('Is the target an admin protected from this role?', 'O alvo é um administrador protegido dessa função?', '¿Es el destino un administrador protegido de este rol?'), T('Is the assignment eligible and not yet activated?', 'A atribuição é qualificada e ainda não ativada?', '¿Es la asignación apta y aún no activada?')]
    for i, c in enumerate(checks):
        x = 40 + (i % 2) * 430; y = 290 + (i // 2) * 56
        b += box(x, y, 410, 44, 'slate', 8) + text(x + 205, y + 27, c[L], 11, 700, INK)
    b += text(W / 2, 410, T('Roles are additive: permissions from every assignment are combined; there is no deny.', 'As funções se somam: as permissões de todas as atribuições se combinam; não existe negação.', 'Los roles se suman: los permisos de todas las asignaciones se combinan; no hay denegación.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch02-tenant': v5_ch02_tenant, 'v5-ch02-groups': v5_ch02_groups, 'v5-ch02-roles': v5_ch02_roles, 'v5-ch02-au': v5_ch02_au, 'v5-ch02-effective': v5_ch02_effective})
