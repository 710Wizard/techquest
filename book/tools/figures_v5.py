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


# ---------------------------------------------------------------- Chapter 3: hybrid identity
def v5_ch03_hybrid(L):
    title = T('Hybrid identity: one person, two directories, one sign-in', 'Identidade híbrida: uma pessoa, dois diretórios, uma entrada', 'Identidad híbrida: una persona, dos directorios, un inicio de sesión')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 70, 260, 280, 'slate', 14) + text(160, 98, T('On-premises', 'Local', 'Local')[L], 14, 800, INK)
    for i, t in enumerate([T('Active Directory DS', 'Active Directory DS', 'Active Directory DS'), T('domain controllers', 'controladores de domínio', 'controladores de dominio'), T('users · groups · computers', 'usuários · grupos · computadores', 'usuarios · grupos · equipos'), T('file servers, old apps', 'servidores de arquivos, apps antigos', 'servidores de archivos, apps antiguas')]):
        b += box(50, 116 + i * 56, 220, 44, 'slate', 8) + text(160, 143 + i * 56, t[L], 11, 700, INK)
    b += box(330, 130, 260, 160, 'amber', 14) + text(460, 160, T('Sync', 'Sincronização', 'Sincronización')[L], 14, 800, C['amber'][1])
    b += text(460, 192, T('Entra Connect Sync (server)', 'Entra Connect Sync (servidor)', 'Entra Connect Sync (servidor)')[L], 11, 700, INK) + text(460, 214, T('or Entra Cloud Sync (agents)', 'ou Entra Cloud Sync (agentes)', 'o Entra Cloud Sync (agentes)')[L], 11, 700, INK)
    b += text(460, 246, T('objects every 30 min (Connect)', 'objetos a cada 30 min (Connect)', 'objetos cada 30 min (Connect)')[L], 10, 700, MUTED) + text(460, 266, T('password hashes every 2 min', 'hashes de senha a cada 2 min', 'hashes de contraseña cada 2 min')[L], 10, 700, MUTED)
    b += arrow(290, 210, 330, 210) + arrow(590, 210, 630, 210)
    b += box(630, 70, 260, 280, 'violet', 14) + text(760, 98, 'Microsoft Entra ID', 14, 800, C['violet'][1])
    for i, t in enumerate([T('synchronised users', 'usuários sincronizados', 'usuarios sincronizados'), T('groups and devices', 'grupos e dispositivos', 'grupos y dispositivos'), T('Microsoft 365, SaaS apps', 'Microsoft 365, apps SaaS', 'Microsoft 365, apps SaaS'), T('Conditional Access, MFA', 'Acesso Condicional, MFA', 'acceso condicional, MFA')]):
        b += box(650, 116 + i * 56, 220, 44, 'violet', 8) + text(760, 143 + i * 56, t[L], 11, 700, INK)
    b += box(30, 370, 860, 50, 'blue', 10) + text(460, 400, T('Sign-in: password hash sync (cloud checks) · pass-through auth (agent asks AD) · federation (AD FS decides)', 'Entrada: sincronização de hash (a nuvem confere) · autenticação de passagem (o agente pergunta ao AD) · federação (o AD FS decide)', 'Inicio de sesión: sincronización de hash (la nube comprueba) · autenticación de paso a través (el agente pregunta al AD) · federación (AD FS decide)')[L], 11, 800, C['blue'][1])
    return svg(W, H, b, title)


def v5_ch03_auth(L):
    title = T('Three ways to check a hybrid user\'s password', 'Três maneiras de conferir a senha de um usuário híbrido', 'Tres formas de comprobar la contraseña de un usuario híbrido')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    cols = [('green', T('Password hash sync', 'Sincronização de hash', 'Sincronización de hash'), T('Recommended default', 'Padrão recomendado', 'Opción recomendada'),
             [T('hash of the hash sent to Entra ID', 'hash do hash enviado ao Entra ID', 'hash del hash enviado a Entra ID'), T('Entra ID checks the password', 'o Entra ID confere a senha', 'Entra ID comprueba la contraseña'), T('works if on-premises is down', 'funciona se o local cair', 'funciona si cae lo local'), T('enables leaked credential detection', 'permite detectar credenciais vazadas', 'permite detectar credenciales filtradas'), T('no extra servers', 'sem servidores extras', 'sin servidores extra')]),
            ('blue', T('Pass-through auth', 'Autenticação de passagem', 'Autenticación de paso a través'), T('Password checked on-premises', 'Senha conferida no local', 'Contraseña comprobada en local'),
             [T('agents make outbound calls only', 'agentes só fazem chamadas de saída', 'los agentes solo hacen llamadas salientes'), T('a DC validates each sign-in', 'um DC valida cada entrada', 'un DC valida cada inicio'), T('AD lockout and logon hours apply at once', 'bloqueio e horários do AD valem na hora', 'bloqueo y horarios de AD al instante'), T('3+ agents for availability', '3+ agentes para disponibilidade', '3+ agentes para disponibilidad'), T('fails if all agents or DCs fail', 'falha se todos os agentes ou DCs caírem', 'falla si caen todos los agentes o DC')]),
            ('amber', T('Federation (AD FS)', 'Federação (AD FS)', 'Federación (AD FS)'), T('Legacy: migrate away', 'Legado: migre para fora', 'Heredado: migra fuera'),
             [T('Entra ID redirects to AD FS', 'o Entra ID redireciona ao AD FS', 'Entra ID redirige a AD FS'), T('AD FS farm, WAP, certificates', 'farm de AD FS, WAP, certificados', 'granja AD FS, WAP, certificados'), T('smart cards, third-party MFA', 'smart cards, MFA de terceiros', 'tarjetas inteligentes, MFA de terceros'), T('outage = nobody signs in', 'queda = ninguém entra', 'caída = nadie entra'), T('PHS can be a backup', 'a sincronização de hash serve de reserva', 'la sincronización de hash sirve de respaldo')])]
    for i, (col, n, sub, items) in enumerate(cols):
        x = 30 + i * 290
        b += box(x, 56, 270, 380, col, 14) + text(x + 135, 86, n[L], 14, 800, C[col][1]) + text(x + 135, 108, sub[L], 11, 700, MUTED)
        for j, it in enumerate(items):
            b += box(x + 14, 126 + j * 60, 242, 48, col, 8) + text(x + 135, 155 + j * 60, it[L], 10, 700, INK, wrapn=34)
    b += text(W / 2, 458, T('Seamless SSO can be added to PHS or PTA for domain-joined PCs on the corporate network.', 'O SSO contínuo pode ser somado à sincronização de hash ou à PTA para PCs no domínio dentro da rede.', 'El SSO de conexión directa se puede añadir a PHS o PTA para PC del dominio en la red corporativa.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch03_sync(L):
    title = T('Connect Sync or Cloud Sync?', 'Connect Sync ou Cloud Sync?', '¿Connect Sync o Cloud Sync?')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    cols = [('amber', 'Microsoft Entra Connect Sync', T('sync engine on a Windows server\n(one active, one in staging mode)', 'motor de sincronização num servidor Windows\n(um ativo, um em modo de preparo)', 'motor de sincronización en un servidor Windows\n(uno activo, otro en modo de ensayo)'),
             [T('advanced sync rules and filters', 'regras e filtros avançados', 'reglas y filtros avanzados'), T('very large directories, big groups', 'diretórios muito grandes, grupos grandes', 'directorios muy grandes, grupos grandes'), T('configures PTA and AD FS', 'configura PTA e AD FS', 'configura PTA y AD FS'), T('device writeback, merged attributes', 'write-back de dispositivos, atributos mesclados', 'escritura diferida de dispositivos, atributos combinados'), T('2.6.84.0+ and app-based auth by 7 Apr 2027', '2.6.84.0+ e autenticação por app até 7 abr. 2027', '2.6.84.0+ y autenticación por app antes del 7 abr. 2027')]),
            ('teal', 'Microsoft Entra Cloud Sync', T('lightweight agents; the sync engine\nruns in Microsoft\'s cloud', 'agentes leves; o motor de sincronização\nroda na nuvem da Microsoft', 'agentes ligeros; el motor de sincronización\nse ejecuta en la nube de Microsoft'),
             [T('several active agents = high availability', 'vários agentes ativos = alta disponibilidade', 'varios agentes activos = alta disponibilidad'), T('disconnected forests (mergers)', 'florestas desconectadas (fusões)', 'bosques desconectados (fusiones)'), T('configured in the Entra admin center', 'configurado no centro de administração', 'configurado en el centro de administración'), T('on-demand provisioning to test', 'provisionamento sob demanda para testar', 'aprovisionamiento a petición para probar'), T('group provisioning to AD', 'provisionamento de grupos para o AD', 'aprovisionamiento de grupos a AD')])]
    for i, (col, n, d, items) in enumerate(cols):
        x = 30 + i * 440
        b += box(x, 56, 420, 370, col, 14) + text(x + 210, 86, n, 14, 800, C[col][1]) + text(x + 210, 112, d[L], 11, 700, INK)
        for j, it in enumerate(items):
            b += box(x + 20, 150 + j * 54, 380, 42, col, 8) + text(x + 210, 176 + j * 54, it[L], 11, 700, INK)
    b += text(W / 2, 448, T('Both: password hash sync, password writeback, Exchange hybrid, seamless SSO. They can run side by side.', 'Os dois: sincronização de hash, write-back de senha, Exchange híbrido, SSO contínuo. Podem rodar lado a lado.', 'Ambos: sincronización de hash, escritura diferida de contraseñas, Exchange híbrido, SSO de conexión directa. Pueden convivir.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch03_match(L):
    title = T('One sync cycle: import, match, filter, protect, export', 'Um ciclo de sincronização: importar, combinar, filtrar, proteger, exportar', 'Un ciclo de sincronización: importar, emparejar, filtrar, proteger, exportar')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Import', 'Importar', 'Importar'), T('read changes from\nAD and Entra ID', 'ler mudanças do\nAD e do Entra ID', 'leer cambios de\nAD y Entra ID')),
             ('blue', T('Filter', 'Filtrar', 'Filtrar'), T('domains, OUs,\ngroup, attributes', 'domínios, UOs,\ngrupo, atributos', 'dominios, UO,\ngrupo, atributos')),
             ('violet', T('Match', 'Combinar', 'Emparejar'), T('hard match: sourceAnchor\nsoft match: UPN / SMTP', 'hard match: sourceAnchor\nsoft match: UPN / SMTP', 'hard match: sourceAnchor\nsoft match: UPN / SMTP')),
             ('rose', T('Protect', 'Proteger', 'Proteger'), T('stop if deletes exceed\nthe threshold (500)', 'parar se exclusões\npassarem do limite (500)', 'parar si las eliminaciones\nsuperan el umbral (500)')),
             ('green', T('Export', 'Exportar', 'Exportar'), T('create, update, delete\nin Entra ID', 'criar, atualizar, excluir\nno Entra ID', 'crear, actualizar, eliminar\nen Entra ID'))]
    for i, (col, n, d) in enumerate(steps):
        x = 24 + i * 180
        b += box(x, 70, 160, 130, col, 12) + text(x + 80, 100, n[L], 14, 800, C[col][1]) + text(x + 80, 136, d[L], 10, 700, INK)
        if i < 4:
            b += arrow(x + 160, 135, x + 180, 135)
    b += box(30, 236, 420, 160, 'violet', 12) + text(240, 262, T('Source anchor', 'Âncora de origem', 'Delimitador de origen')[L], 13, 800, C['violet'][1])
    for j, t in enumerate([T('ms-DS-ConsistencyGuid ↔ immutableId', 'ms-DS-ConsistencyGuid ↔ immutableId', 'ms-DS-ConsistencyGuid ↔ immutableId'), T('never changes for the life of the object', 'nunca muda durante a vida do objeto', 'nunca cambia en la vida del objeto'), T('lets a user move OU or forest safely', 'permite mover o usuário de UO ou floresta', 'permite mover al usuario de UO o bosque')]):
        b += text(240, 292 + j * 30, '• ' + t[L], 11, 700, INK)
    b += box(470, 236, 420, 160, 'rose', 12) + text(680, 262, T('Classic accidents', 'Acidentes clássicos', 'Accidentes clásicos')[L], 13, 800, C['rose'][1])
    for j, t in enumerate([T('OU moved out of scope → mass delete', 'UO movida para fora do escopo → exclusão em massa', 'UO fuera del ámbito → eliminación masiva'), T('duplicate UPN or proxy address → error', 'UPN ou endereço proxy duplicado → erro', 'UPN o dirección proxy duplicada → error'), T('.local UPN suffix → user@tenant.onmicrosoft.com', 'sufixo UPN .local → user@tenant.onmicrosoft.com', 'sufijo UPN .local → user@tenant.onmicrosoft.com')]):
        b += text(680, 292 + j * 30, '• ' + t[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch03_adfs(L):
    title = T('Leaving AD FS: move authentication to the cloud in stages', 'Saindo do AD FS: leve a autenticação para a nuvem em etapas', 'Salir de AD FS: llevar la autenticación a la nube por etapas')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('1 Inventory', '1 Inventário', '1 Inventario'), T('relying parties,\nclaims, MFA, apps', 'terceiras partes,\ndeclarações, MFA, apps', 'usuarios de confianza,\nnotificaciones, MFA, apps')),
             ('blue', T('2 Move apps', '2 Mover apps', '2 Mover apps'), T('SAML/OIDC apps to\nEntra enterprise apps', 'apps SAML/OIDC para\napps empresariais do Entra', 'apps SAML/OIDC a\napps empresariales de Entra')),
             ('green', T('3 Enable PHS', '3 Ativar PHS', '3 Activar PHS'), T('sync hashes now;\nbackup from day one', 'sincronize os hashes já;\nreserva desde o 1º dia', 'sincroniza los hashes ya;\nrespaldo desde el día 1')),
             ('violet', T('4 Staged rollout', '4 Distribuição em etapas', '4 Lanzamiento por fases'), T('pilot groups use cloud\nauth; others stay federated', 'grupos piloto usam a nuvem;\nos outros seguem federados', 'grupos piloto usan la nube;\nel resto sigue federado')),
             ('amber', T('5 Convert domain', '5 Converter domínio', '5 Convertir dominio'), T('federated → managed\nfor everyone', 'federado → gerenciado\npara todos', 'federado → administrado\npara todos')),
             ('rose', T('6 Decommission', '6 Desativar', '6 Retirar'), T('watch logs, then\nremove AD FS and WAP', 'observe os logs, depois\nremova AD FS e WAP', 'vigila registros y luego\nquita AD FS y WAP'))]
    for i, (col, n, d) in enumerate(steps):
        x = 24 + (i % 3) * 296; y = 64 + (i // 3) * 150
        b += box(x, y, 276, 124, col, 12) + text(x + 138, y + 34, n[L], 14, 800, C[col][1]) + text(x + 138, y + 70, d[L], 11, 700, INK)
    b += text(W / 2, 390, T('Staged rollout lets you test cloud authentication with groups before switching the whole domain.', 'A distribuição em etapas testa a autenticação na nuvem com grupos antes de trocar o domínio inteiro.', 'El lanzamiento por fases prueba la autenticación en la nube con grupos antes de cambiar todo el dominio.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch03-hybrid': v5_ch03_hybrid, 'v5-ch03-auth': v5_ch03_auth, 'v5-ch03-sync': v5_ch03_sync, 'v5-ch03-match': v5_ch03_match, 'v5-ch03-adfs': v5_ch03_adfs})


# ---------------------------------------------------------------- Chapter 4: authentication
def v5_ch04_ladder(L):
    title = T('Not all second factors are equal', 'Nem todo segundo fator é igual', 'No todos los segundos factores son iguales')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    rungs = [('rose', T('Password only', 'Só senha', 'Solo contraseña'), T('phished, sprayed, reused, leaked', 'capturada, pulverizada, reutilizada, vazada', 'capturada, pulverizada, reutilizada, filtrada')),
             ('amber', T('Password + SMS or voice', 'Senha + SMS ou voz', 'Contraseña + SMS o voz'), T('SIM swap, interception; keep for recovery only', 'troca de SIM, interceptação; só para recuperação', 'cambio de SIM, interceptación; solo para recuperación')),
             ('amber', T('Password + OATH code', 'Senha + código OATH', 'Contraseña + código OATH'), T('a fake site can relay the six digits', 'um site falso pode repassar os seis dígitos', 'un sitio falso puede reenviar los seis dígitos')),
             ('blue', T('Authenticator push with number matching', 'Push do Authenticator com correspondência de número', 'Push de Authenticator con coincidencia de números'), T('stops MFA fatigue; still phishable by a real-time proxy', 'barra a fadiga de MFA; ainda vulnerável a proxy em tempo real', 'frena la fatiga de MFA; aún vulnerable a un proxy en tiempo real')),
             ('green', T('Phishing-resistant', 'Resistente a phishing', 'Resistente al phishing'), T('passkeys (FIDO2) · Windows Hello for Business · certificate-based auth', 'passkeys (FIDO2) · Windows Hello for Business · autenticação por certificado', 'claves de acceso (FIDO2) · Windows Hello para empresas · autenticación por certificado'))]
    for i, (col, n, d) in enumerate(rungs):
        y = 380 - i * 76; x = 40 + i * 40; w = 840 - i * 80
        b += box(x, y, w, 62, col, 10) + text(x + 20, y + 26, n[L], 13, 800, C[col][1], anchor='start') + text(x + 20, y + 48, d[L], 11, 700, INK, anchor='start')
    b += text(W / 2, 462, T('Aim for the top rung for admins first, then everyone; use authentication strengths to require it.', 'Mire o degrau mais alto, primeiro para administradores, depois para todos; exija-o com forças de autenticação.', 'Apunta al peldaño más alto, primero para administradores y luego para todos; exígelo con las fortalezas de autenticación.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch04_passkey(L):
    title = T('Why a passkey can\'t be phished', 'Por que uma passkey não pode ser capturada', 'Por qué una clave de acceso no se puede capturar')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    nodes = [(130, 'blue', T('Authenticator', 'Autenticador', 'Autenticador'), T('security key, phone\nor Windows Hello', 'chave de segurança,\ncelular ou Windows Hello', 'llave de seguridad,\nmóvil o Windows Hello')),
             (460, 'slate', T('Browser', 'Navegador', 'Navegador'), T('adds the real site\nname (origin)', 'acrescenta o nome real\ndo site (origem)', 'añade el nombre real\ndel sitio (origen)')),
             (790, 'violet', 'Microsoft Entra ID', T('holds only the\npublic key', 'guarda só a\nchave pública', 'solo guarda la\nclave pública'))]
    for x, col, n, d in nodes:
        b += box(x - 110, 60, 220, 110, col, 12) + text(x, 92, _s(n, L), 13, 800, C[col][1]) + text(x, 124, d[L], 11, 700, INK)
    steps = [(T('1 · Entra ID sends a random challenge', '1 · o Entra ID envia um desafio aleatório', '1 · Entra ID envía un reto aleatorio'), 790, 460),
             (T('2 · browser passes challenge + origin login.microsoftonline.com', '2 · o navegador repassa desafio + origem login.microsoftonline.com', '2 · el navegador pasa reto + origen login.microsoftonline.com'), 460, 130),
             (T('3 · user unlocks with PIN or biometrics; private key signs (never leaves)', '3 · o usuário desbloqueia com PIN ou biometria; a chave privada assina (nunca sai)', '3 · el usuario desbloquea con PIN o biometría; la clave privada firma (nunca sale)'), 130, 460),
             (T('4 · Entra ID checks the signature with the public key', '4 · o Entra ID confere a assinatura com a chave pública', '4 · Entra ID comprueba la firma con la clave pública'), 460, 790)]
    for i, (lab, a, z) in enumerate(steps):
        y = 200 + i * 44
        b += arrow(a, y, z, y) + text((a + z) / 2, y - 8, lab[L], 11, 700, INK)
    b += box(60, 386, 800, 50, 'rose', 10) + text(460, 416, T('On a look-alike site the origin is different, so the key for login.microsoftonline.com is never used.', 'Num site imitador a origem é outra, então a chave de login.microsoftonline.com nunca é usada.', 'En un sitio imitador el origen es otro, así que la clave de login.microsoftonline.com nunca se usa.')[L], 12, 800, C['rose'][1])
    return svg(W, H, b, title)


def v5_ch04_whfb(L):
    title = T('Windows Hello for Business: three ways to trust a key on-premises', 'Windows Hello for Business: três formas de confiar numa chave no local', 'Windows Hello para empresas: tres formas de confiar en una clave en local')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 54, 860, 70, 'slate', 12) + text(460, 82, T('Every model: PIN or biometrics unlock a private key in the TPM; the PIN never leaves the device.', 'Em todos os modelos: PIN ou biometria desbloqueiam uma chave privada no TPM; o PIN nunca sai do dispositivo.', 'En todos los modelos: PIN o biometría desbloquean una clave privada en el TPM; el PIN nunca sale del dispositivo.')[L], 12, 800, INK) + text(460, 106, T('Cloud-only Entra joined devices need no trust model for cloud apps.', 'Dispositivos só ingressados no Entra não precisam de modelo de confiança para apps na nuvem.', 'Los dispositivos unidos solo a Entra no necesitan modelo de confianza para apps en la nube.')[L], 11, 700, MUTED)
    cols = [('green', T('Cloud Kerberos trust', 'Confiança Kerberos na nuvem', 'Confianza Kerberos en la nube'), T('Recommended for hybrid', 'Recomendado para híbrido', 'Recomendado para híbrido'), [T('Entra ID issues partial Kerberos tickets', 'o Entra ID emite tíquetes Kerberos parciais', 'Entra ID emite vales Kerberos parciales'), T('AzureADKerberos object in AD', 'objeto AzureADKerberos no AD', 'objeto AzureADKerberos en AD'), T('no PKI, no key sync wait', 'sem PKI, sem esperar a sincronização', 'sin PKI, sin esperar la sincronización')]),
            ('blue', T('Key trust', 'Confiança por chave', 'Confianza por clave'), T('Older hybrid model', 'Modelo híbrido mais antigo', 'Modelo híbrido anterior'), [T('public key written back to AD', 'chave pública gravada de volta no AD', 'clave pública escrita de vuelta en AD'), T('DCs need certificates', 'os DCs precisam de certificados', 'los DC necesitan certificados'), T('wait for sync before first use', 'espere a sincronização antes do 1º uso', 'esperar la sincronización antes del primer uso')]),
            ('amber', T('Certificate trust', 'Confiança por certificado', 'Confianza por certificado'), T('When certificates are required', 'Quando certificados são exigidos', 'Cuando se exigen certificados'), [T('user gets a certificate (PKI)', 'o usuário recebe um certificado (PKI)', 'el usuario recibe un certificado (PKI)'), T('supports RDP with certificates', 'suporta RDP com certificados', 'admite RDP con certificados'), T('most infrastructure to run', 'mais infraestrutura para manter', 'más infraestructura que mantener')])]
    for i, (col, n, sub, items) in enumerate(cols):
        x = 30 + i * 290
        b += box(x, 146, 270, 280, col, 14) + text(x + 135, 176, n[L], 14, 800, C[col][1]) + text(x + 135, 198, sub[L], 11, 700, MUTED)
        for j, it in enumerate(items):
            b += box(x + 14, 216 + j * 68, 242, 56, col, 8) + text(x + 135, 249 + j * 68, it[L], 11, 700, INK, wrapn=30)
    return svg(W, H, b, title)


def v5_ch04_sspr(L):
    title = T('Self-service password reset, end to end', 'Redefinição de senha por autoatendimento, do começo ao fim', 'Autoservicio de restablecimiento de contraseña, de principio a fin')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('1 Forgot password', '1 Esqueci a senha', '1 He olvidado la contraseña'), T('aka.ms/sspr or the\nWindows sign-in screen', 'aka.ms/sspr ou a tela\nde entrada do Windows', 'aka.ms/sspr o la pantalla\nde inicio de Windows')),
             ('violet', T('2 Prove identity', '2 Provar identidade', '2 Demostrar identidad'), T('1 or 2 registered methods\n(admins: always 2)', '1 ou 2 métodos registrados\n(administradores: sempre 2)', '1 o 2 métodos registrados\n(administradores: siempre 2)')),
             ('green', T('3 New password', '3 Nova senha', '3 Nueva contraseña'), T('checked against banned\npassword lists', 'conferida nas listas de\nsenhas proibidas', 'comprobada con las listas\nde contraseñas prohibidas')),
             ('amber', T('4 Writeback', '4 Write-back', '4 Escritura diferida'), T('synced users: new password\nwritten to AD (P1)', 'usuários sincronizados: a nova\nsenha vai para o AD (P1)', 'usuarios sincronizados: la nueva\ncontraseña se escribe en AD (P1)'))]
    for i, (col, n, d) in enumerate(steps):
        x = 24 + i * 222
        b += box(x, 66, 204, 150, col, 12) + text(x + 102, 100, n[L], 13, 800, C[col][1]) + text(x + 102, 146, d[L], 11, 700, INK)
        if i < 3:
            b += arrow(x + 204, 141, x + 222, 141)
    b += box(30, 250, 860, 140, 'slate', 12) + text(460, 278, T('Design checklist', 'Lista de verificação do projeto', 'Lista de comprobación del diseño')[L], 13, 800, INK)
    for j, t in enumerate([T('Enable for a pilot group, then all users; require registration at sign-in', 'Ative para um grupo piloto, depois para todos; exija registro na entrada', 'Activa para un grupo piloto y luego para todos; exige el registro al iniciar sesión'), T('Prefer Authenticator and passkeys; avoid security questions', 'Prefira Authenticator e passkeys; evite perguntas de segurança', 'Prefiere Authenticator y claves de acceso; evita las preguntas de seguridad'), T('Notify users and admins when a password is reset', 'Notifique usuários e administradores quando uma senha for redefinida', 'Notifica a usuarios y administradores cuando se restablece una contraseña')]):
        b += text(460, 308 + j * 26, '• ' + t[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch04_banned(L):
    title = T('How Entra password protection judges a new password', 'Como a proteção de senha do Entra julga uma senha nova', 'Cómo juzga la protección de contraseñas de Entra una contraseña nueva')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Normalise', 'Normalizar', 'Normalizar'), T('lower case; common\nswaps: 0→o 1→l $→s @→a', 'minúsculas; trocas\ncomuns: 0→o 1→l $→s @→a', 'minúsculas; cambios\nhabituales: 0→o 1→l $→s @→a')),
             ('blue', T('Fuzzy match', 'Correspondência aproximada', 'Coincidencia aproximada'), T('banned terms within\none edit', 'termos proibidos a\numa edição de distância', 'términos prohibidos a\nuna edición')),
             ('violet', T('Substring', 'Subcadeia', 'Subcadena'), T('user\'s name and the\ntenant name', 'nome do usuário e\nnome do locatário', 'nombre del usuario y\nnombre del inquilino')),
             ('green', T('Score', 'Pontuação', 'Puntuación'), T('1 point per banned term,\n1 per other character;\nneeds 5 or more', '1 ponto por termo proibido,\n1 por outro caractere;\nprecisa de 5 ou mais', '1 punto por término prohibido,\n1 por otro carácter;\nnecesita 5 o más'))]
    for i, (col, n, d) in enumerate(steps):
        x = 24 + i * 222
        b += box(x, 66, 204, 150, col, 12) + text(x + 102, 98, n[L], 13, 800, C[col][1]) + text(x + 102, 144, d[L], 11, 700, INK)
        if i < 3:
            b += arrow(x + 204, 141, x + 222, 141)
    ex = [('rose', 'Ex@mple!', T('normalises to "example!": banned term (1) + "!" (1) = 2 → rejected', 'normaliza para "example!": termo proibido (1) + "!" (1) = 2 → recusada', 'se normaliza a "example!": término prohibido (1) + "!" (1) = 2 → rechazada')),
          ('green', 'Blue-Kettle-Rain-77', T('no banned terms: 19 characters = 19 points → accepted', 'sem termos proibidos: 19 caracteres = 19 pontos → aceita', 'sin términos prohibidos: 19 caracteres = 19 puntos → aceptada'))]
    for j, (col, pw, d) in enumerate(ex):
        y = 250 + j * 76
        b += box(60, y, 800, 60, col, 10) + text(80, y + 26, pw, 14, 800, C[col][1], anchor='start', mono=True) + text(80, y + 48, d[L], 11, 700, INK, anchor='start')
    b += text(W / 2, 418, T('Global list from Microsoft + custom list (up to 1,000 terms); on-premises agents apply it to AD passwords.', 'Lista global da Microsoft + lista personalizada (até 1.000 termos); agentes locais a aplicam às senhas do AD.', 'Lista global de Microsoft + lista personalizada (hasta 1.000 términos); agentes locales la aplican a las contraseñas de AD.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch04-ladder': v5_ch04_ladder, 'v5-ch04-passkey': v5_ch04_passkey, 'v5-ch04-whfb': v5_ch04_whfb, 'v5-ch04-sspr': v5_ch04_sspr, 'v5-ch04-banned': v5_ch04_banned})


# ---------------------------------------------------------------- Chapter 5: Conditional Access, ID Protection, GSA
def v5_ch05_anatomy(L):
    title = T('Anatomy of a Conditional Access policy', 'Anatomia de uma política de Acesso Condicional', 'Anatomía de una directiva de acceso condicional')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    b += text(250, 64, T('IF (assignments)', 'SE (atribuições)', 'SI (asignaciones)')[L], 14, 800, C['blue'][1])
    rows = [(T('Who', 'Quem', 'Quién'), T('users, groups, roles, guests; exclude emergency accounts', 'usuários, grupos, funções, convidados; exclua as contas de emergência', 'usuarios, grupos, roles, invitados; excluye las cuentas de emergencia')),
            (T('What', 'O quê', 'Qué'), T('apps, user actions, authentication context, GSA traffic', 'apps, ações de usuário, contexto de autenticação, tráfego do GSA', 'apps, acciones de usuario, contexto de autenticación, tráfico GSA')),
            (T('Where', 'Onde', 'Dónde'), T('named locations (IP ranges, countries), compliant network', 'locais nomeados (faixas de IP, países), rede em conformidade', 'ubicaciones con nombre (rangos IP, países), red conforme')),
            (T('Conditions', 'Condições', 'Condiciones'), T('user and sign-in risk, device platform, client app, device filter', 'risco de usuário e de entrada, plataforma, app cliente, filtro de dispositivo', 'riesgo de usuario e inicio, plataforma, app cliente, filtro de dispositivo'))]
    for i, (k, v) in enumerate(rows):
        y = 80 + i * 70
        b += box(30, y, 120, 56, 'blue', 8) + text(90, y + 34, k[L], 13, 800, C['blue'][1]) + box(156, y, 300, 56, 'blue', 8) + text(306, y + 33, v[L], 10, 700, INK, wrapn=44)
    b += arrow(462, 220, 492, 220)
    b += text(700, 64, T('THEN (access controls)', 'ENTÃO (controles de acesso)', 'ENTONCES (controles de acceso)')[L], 14, 800, C['violet'][1])
    b += box(496, 80, 394, 160, 'violet', 12) + text(693, 106, T('Grant', 'Conceder', 'Conceder')[L], 13, 800, C['violet'][1])
    for j, t in enumerate([T('block, or grant requiring:', 'bloquear, ou conceder exigindo:', 'bloquear, o conceder exigiendo:'), T('MFA or an authentication strength', 'MFA ou uma força de autenticação', 'MFA o una fortaleza de autenticación'), T('compliant or hybrid joined device', 'dispositivo em conformidade ou híbrido', 'dispositivo conforme o unido a híbrido'), T('app protection, password change, risk remediation, terms of use', 'proteção de app, troca de senha, correção de risco, termos de uso', 'protección de app, cambio de contraseña, corrección de riesgo, términos de uso')]):
        b += text(693, 132 + j * 26, t[L], 10, 700, INK)
    b += box(496, 252, 394, 108, 'teal', 12) + text(693, 278, T('Session', 'Sessão', 'Sesión')[L], 13, 800, C['teal'][1])
    for j, t in enumerate([T('sign-in frequency, persistent browser', 'frequência de entrada, navegador persistente', 'frecuencia de inicio, explorador persistente'), T('app-enforced restrictions, App Control, CAE', 'restrições impostas pelo app, App Control, CAE', 'restricciones de la app, App Control, CAE'), T('token protection', 'proteção de token', 'protección de tokens')]):
        b += text(693, 302 + j * 22, t[L], 10, 700, INK)
    b += box(30, 384, 860, 60, 'slate', 10) + text(460, 410, T('State: Off · Report-only · On. Test with What If and report-only before turning a policy on.', 'Estado: Desativado · Somente relatório · Ativado. Teste com What If e somente relatório antes de ativar.', 'Estado: Desactivado · Solo informe · Activado. Prueba con What If y solo informe antes de activar.')[L], 12, 800, INK) + text(460, 432, T('Requires Entra ID P1; risk conditions require P2.', 'Exige Entra ID P1; condições de risco exigem P2.', 'Requiere Entra ID P1; las condiciones de riesgo requieren P2.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch05_eval(L):
    title = T('Several policies, one sign-in: how the result is decided', 'Várias políticas, uma entrada: como o resultado é decidido', 'Varias directivas, un inicio de sesión: cómo se decide el resultado')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    pol = [('blue', 'CA01', T('All users · all apps → MFA', 'Todos · todos os apps → MFA', 'Todos · todas las apps → MFA'), T('applies', 'se aplica', 'se aplica')),
           ('violet', 'CA02', T('All users · Office 365 → compliant device', 'Todos · Office 365 → dispositivo em conformidade', 'Todos · Office 365 → dispositivo conforme'), T('applies', 'se aplica', 'se aplica')),
           ('rose', 'CA03', T('All users · legacy clients → block', 'Todos · clientes herdados → bloquear', 'Todos · clientes heredados → bloquear'), T('not a legacy client: skipped', 'não é cliente herdado: ignorada', 'no es cliente heredado: omitida')),
           ('amber', 'CA04', T('Guests · all apps → terms of use (report-only)', 'Convidados · todos os apps → termos de uso (somente relatório)', 'Invitados · todas las apps → términos de uso (solo informe)'), T('logged only', 'só registrada', 'solo registrada'))]
    b += text(460, 62, T('Ana opens Outlook on the web from her laptop', 'Ana abre o Outlook na Web no notebook', 'Ana abre Outlook en la web desde su portátil')[L], 13, 800, INK)
    for i, (col, n, d, r) in enumerate(pol):
        y = 80 + i * 56
        b += box(30, y, 600, 46, col, 8) + text(48, y + 29, n, 12, 800, C[col][1], anchor='start', mono=True) + text(108, y + 29, d[L], 11, 700, INK, anchor='start')
        b += box(642, y, 248, 46, 'slate', 8) + text(766, y + 29, r[L], 11, 700, INK)
    b += box(30, 312, 860, 96, 'green', 12) + text(460, 340, T('Result: Ana must satisfy MFA AND use a compliant device', 'Resultado: Ana precisa cumprir MFA E usar um dispositivo em conformidade', 'Resultado: Ana debe cumplir MFA Y usar un dispositivo conforme')[L], 14, 800, C['green'][1])
    b += text(460, 368, T('All applicable policies apply together; every grant control must be met; any block wins.', 'Todas as políticas aplicáveis valem juntas; todo controle exigido deve ser cumprido; qualquer bloqueio vence.', 'Todas las directivas aplicables se combinan; hay que cumplir todos los controles; cualquier bloqueo gana.')[L], 11, 700, INK)
    b += text(460, 392, T('Report-only policies are evaluated and logged but never enforced.', 'Políticas em somente relatório são avaliadas e registradas, mas nunca aplicadas.', 'Las directivas en solo informe se evalúan y registran, pero nunca se aplican.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch05_baseline(L):
    title = T('A starter set of Conditional Access policies', 'Um conjunto inicial de políticas de Acesso Condicional', 'Un conjunto inicial de directivas de acceso condicional')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', 'CA001', T('Block legacy authentication', 'Bloquear autenticação herdada', 'Bloquear la autenticación heredada'), T('all users · other clients → block', 'todos · outros clientes → bloquear', 'todos · otros clientes → bloquear')),
            ('violet', 'CA002', T('Phishing-resistant MFA for admins', 'MFA resistente a phishing para administradores', 'MFA resistente al phishing para administradores'), T('admin roles · all apps → strength', 'funções de admin · todos os apps → força', 'roles de admin · todas las apps → fortaleza')),
            ('blue', 'CA003', T('MFA for all users', 'MFA para todos os usuários', 'MFA para todos los usuarios'), T('all users · all apps → MFA', 'todos · todos os apps → MFA', 'todos · todas las apps → MFA')),
            ('blue', 'CA004', T('Secure security info registration', 'Proteger o registro de informações de segurança', 'Proteger el registro de información de seguridad'), T('user action → trusted location or TAP', 'ação de usuário → local confiável ou TAP', 'acción de usuario → ubicación de confianza o TAP')),
            ('teal', 'CA005', T('Compliant device for computers', 'Dispositivo em conformidade para computadores', 'Dispositivo conforme para ordenadores'), T('Windows, macOS → compliant or hybrid joined', 'Windows, macOS → conformidade ou híbrido', 'Windows, macOS → conforme o híbrido')),
            ('teal', 'CA006', T('App protection on phones', 'Proteção de app nos celulares', 'Protección de apps en móviles'), T('iOS, Android → app protection policy', 'iOS, Android → política de proteção de app', 'iOS, Android → directiva de protección de apps')),
            ('amber', 'CA007', T('High sign-in risk → MFA (P2)', 'Risco de entrada alto → MFA (P2)', 'Riesgo de inicio alto → MFA (P2)'), T('sign-in frequency every time', 'frequência de entrada: sempre', 'frecuencia de inicio: cada vez')),
            ('amber', 'CA008', T('High user risk → secure password change (P2)', 'Risco de usuário alto → troca de senha segura (P2)', 'Riesgo de usuario alto → cambio seguro de contraseña (P2)'), T('or require risk remediation', 'ou exigir correção do risco', 'o exigir corrección del riesgo'))]
    for i, (col, n, t, d) in enumerate(rows):
        y = 52 + i * 48
        b += box(30, y, 860, 40, col, 8) + text(46, y + 26, n, 12, 800, C[col][1], anchor='start', mono=True) + text(120, y + 26, t[L], 12, 800, INK, anchor='start') + text(874, y + 26, d[L], 10, 700, MUTED, anchor='end')
    b += text(W / 2, 452, T('Every policy excludes the two emergency access accounts and starts in report-only mode.', 'Toda política exclui as duas contas de acesso de emergência e começa em somente relatório.', 'Cada directiva excluye las dos cuentas de acceso de emergencia y empieza en solo informe.')[L], 12, 800, C['rose'][1])
    return svg(W, H, b, title)


def v5_ch05_risk(L):
    title = T('ID Protection: from detections to automatic response', 'ID Protection: das detecções à resposta automática', 'ID Protection: de las detecciones a la respuesta automática')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    b += text(160, 62, T('Detections', 'Detecções', 'Detecciones')[L], 14, 800, C['rose'][1])
    for i, t in enumerate([T('leaked credentials', 'credenciais vazadas', 'credenciales filtradas'), T('impossible travel', 'viagem impossível', 'viaje imposible'), T('anonymous IP address', 'endereço IP anônimo', 'dirección IP anónima'), T('unfamiliar sign-in properties', 'propriedades de entrada desconhecidas', 'propiedades de inicio desconocidas'), T('anomalous token', 'token anômalo', 'token anómalo'), T('password spray', 'pulverização de senhas', 'difusión de contraseñas')]):
        b += box(30, 76 + i * 50, 260, 40, 'rose', 8) + text(160, 101 + i * 50, t[L], 11, 700, INK)
    b += box(340, 110, 230, 90, 'amber', 12) + text(455, 144, T('Sign-in risk', 'Risco de entrada', 'Riesgo de inicio')[L], 13, 800, C['amber'][1]) + text(455, 170, T('this sign-in is not the owner?', 'esta entrada não é do dono?', '¿este inicio no es del dueño?')[L], 10, 700, INK)
    b += box(340, 240, 230, 90, 'amber', 12) + text(455, 274, T('User risk', 'Risco de usuário', 'Riesgo de usuario')[L], 13, 800, C['amber'][1]) + text(455, 300, T('is the account compromised?', 'a conta está comprometida?', '¿está comprometida la cuenta?')[L], 10, 700, INK)
    b += arrow(290, 160, 340, 155) + arrow(290, 250, 340, 285)
    b += box(620, 110, 270, 90, 'blue', 12) + text(755, 144, T('CA: require MFA', 'AC: exigir MFA', 'AC: exigir MFA')[L], 13, 800, C['blue'][1]) + text(755, 170, T('user proves it is them', 'o usuário prova que é ele', 'el usuario demuestra que es él')[L], 10, 700, INK)
    b += box(620, 240, 270, 90, 'blue', 12) + text(755, 274, T('CA: secure password change', 'AC: troca de senha segura', 'AC: cambio seguro de contraseña')[L], 13, 800, C['blue'][1]) + text(755, 300, T('or risk remediation; risk closes', 'ou correção de risco; o risco fecha', 'o corrección de riesgo; se cierra')[L], 10, 700, INK)
    b += arrow(570, 155, 620, 155) + arrow(570, 285, 620, 285)
    b += box(340, 360, 550, 76, 'slate', 10) + text(615, 390, T('Analysts: confirm compromised · confirm safe · dismiss risk · investigate', 'Analistas: confirmar comprometimento · confirmar seguro · descartar risco · investigar', 'Analistas: confirmar compromiso · confirmar seguro · descartar riesgo · investigar')[L], 11, 800, INK) + text(615, 414, T('Legacy risk policies in ID Protection retired on 1 October 2026: use Conditional Access.', 'As políticas de risco antigas do ID Protection foram desativadas em 1º/10/2026: use o Acesso Condicional.', 'Las directivas de riesgo antiguas de ID Protection se retiraron el 1/10/2026: usa el acceso condicional.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch05_gsa(L):
    title = T('Global Secure Access: identity-aware network access', 'Global Secure Access: acesso à rede com base na identidade', 'Global Secure Access: acceso a la red basado en la identidad')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 170, 190, 110, 'slate', 12) + text(125, 204, T('Device', 'Dispositivo', 'Dispositivo')[L], 13, 800, INK) + text(125, 232, T('GSA client or\nbranch network', 'cliente GSA ou\nrede da filial', 'cliente GSA o\nred de sucursal')[L], 11, 700, INK)
    b += box(270, 110, 230, 230, 'violet', 14) + text(385, 140, T('Microsoft SSE edge', 'Borda SSE da Microsoft', 'Perímetro SSE de Microsoft')[L], 13, 800, C['violet'][1])
    for j, t in enumerate([T('identity of user and device', 'identidade do usuário e do dispositivo', 'identidad de usuario y dispositivo'), T('Conditional Access', 'Acesso Condicional', 'acceso condicional'), T('compliant network check', 'verificação de rede em conformidade', 'comprobación de red conforme'), T('logs and traffic insights', 'logs e análise de tráfego', 'registros y análisis de tráfico')]):
        b += text(385, 176 + j * 36, '• ' + t[L], 10, 700, INK)
    b += arrow(220, 225, 270, 225)
    outs = [('blue', T('Microsoft traffic', 'Tráfego Microsoft', 'Tráfico de Microsoft'), T('Exchange, SharePoint, Teams, Entra ID\n(P1 prerequisite)', 'Exchange, SharePoint, Teams, Entra ID\n(pré-requisito: P1)', 'Exchange, SharePoint, Teams, Entra ID\n(requisito: P1)')),
            ('green', T('Private Access', 'Private Access', 'Private Access'), T('internal apps through connectors;\nreplaces the VPN', 'apps internos por conectores;\nsubstitui a VPN', 'apps internas mediante conectores;\nsustituye a la VPN')),
            ('amber', T('Internet Access', 'Internet Access', 'Internet Access'), T('web content filtering\nfor SaaS and websites', 'filtragem de conteúdo web\npara SaaS e sites', 'filtrado de contenido web\npara SaaS y sitios'))]
    for i, (col, n, d) in enumerate(outs):
        y = 60 + i * 120
        b += box(560, y, 330, 100, col, 12) + text(725, y + 30, n[L], 13, 800, C[col][1]) + text(725, y + 60, d[L], 10, 700, INK)
        b += arrow(500, 225, 560, y + 50)
    b += text(W / 2, 440, T('Profiles are evaluated in order: Microsoft, then Private, then Internet. Unmatched traffic goes direct.', 'Os perfis são avaliados em ordem: Microsoft, depois Private, depois Internet. O resto vai direto.', 'Los perfiles se evalúan en orden: Microsoft, luego Private y después Internet. El resto va directo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch05-anatomy': v5_ch05_anatomy, 'v5-ch05-eval': v5_ch05_eval, 'v5-ch05-baseline': v5_ch05_baseline, 'v5-ch05-risk': v5_ch05_risk, 'v5-ch05-gsa': v5_ch05_gsa})


# ---------------------------------------------------------------- Chapter 6: joining and enrolling devices
def v5_ch06_joins(L):
    title = T('Three ways a Windows device can be known to Entra ID', 'Três formas de o Entra ID conhecer um dispositivo Windows', 'Tres formas en que Entra ID conoce un dispositivo Windows')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    cols = [('green', T('Entra registered', 'Registrado no Entra', 'Registrado en Entra'), T('personal device', 'dispositivo pessoal', 'dispositivo personal'), [T('user signs in with a local or\npersonal account', 'o usuário entra com conta\nlocal ou pessoal', 'el usuario entra con cuenta\nlocal o personal'), T('"Add work or school account"', '"Adicionar conta corporativa\nou de estudante"', '"Agregar cuenta profesional\no educativa"'), T('optional MDM or app\nprotection only', 'MDM opcional ou só\nproteção de app', 'MDM opcional o solo\nprotección de apps')]),
            ('blue', T('Entra joined', 'Ingressado no Entra', 'Unido a Entra'), T('corporate, cloud-first', 'corporativo, nuvem primeiro', 'corporativo, nube primero'), [T('user signs in with the\nwork account', 'o usuário entra com a\nconta de trabalho', 'el usuario entra con la\ncuenta de trabajo'), T('setup (OOBE), Autopilot or\nSettings › Join', 'configuração (OOBE), Autopilot\nou Configurações › Ingressar', 'configuración (OOBE), Autopilot\no Configuración › Unirse'), T('automatic MDM enrollment;\nno domain controller needed', 'registro automático no MDM;\nsem controlador de domínio', 'inscripción MDM automática;\nsin controlador de dominio')]),
            ('violet', T('Hybrid joined', 'Ingressado no híbrido', 'Unido a híbrido'), T('corporate, existing AD', 'corporativo, AD existente', 'corporativo, AD existente'), [T('joined to AD DS and\nregistered in Entra ID', 'ingressado no AD DS e\nregistrado no Entra ID', 'unido a AD DS y\nregistrado en Entra ID'), T('needs device sync and the\nSCP (or Cloud Sync)', 'exige sincronizar dispositivos\ne o SCP (ou Cloud Sync)', 'requiere sincronizar dispositivos\ny el SCP (o Cloud Sync)'), T('enrolls with Group Policy\nor co-management', 'registra por Diretiva de Grupo\nou cogerenciamento', 'se inscribe por directiva de\ngrupo o administración conjunta')])]
    for i, (col, n, sub, items) in enumerate(cols):
        x = 30 + i * 290
        b += box(x, 56, 270, 380, col, 14) + text(x + 135, 86, n[L], 15, 800, C[col][1]) + text(x + 135, 108, sub[L], 11, 700, MUTED)
        for j, it in enumerate(items):
            b += box(x + 14, 126 + j * 100, 242, 86, col, 8) + text(x + 135, 162 + j * 100, it[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch06_windows(L):
    title = T('Ways to enroll Windows devices in Intune', 'Formas de registrar dispositivos Windows no Intune', 'Formas de inscribir dispositivos Windows en Intune')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', 'Windows Autopilot', T('new or reset corporate PCs; user-driven, pre-provisioned or self-deploying', 'PCs corporativos novos ou redefinidos; pelo usuário, pré-provisionado ou autoimplantável', 'PC corporativos nuevos o restablecidos; por el usuario, preaprovisionado o autoimplementable'), T('corporate', 'corporativo', 'corporativo')),
            ('blue', T('Entra join + automatic enrollment', 'Ingresso no Entra + registro automático', 'Unión a Entra + inscripción automática'), T('MDM user scope covers the user; join in setup or Settings', 'o escopo de usuário do MDM cobre o usuário; ingresso na configuração ou em Configurações', 'el ámbito de usuario MDM incluye al usuario; unión en la configuración o en Configuración'), T('corporate*', 'corporativo*', 'corporativo*')),
            ('violet', T('Group Policy (hybrid joined)', 'Diretiva de Grupo (híbrido)', 'Directiva de grupo (híbrido)'), T('"Enable automatic MDM enrollment using default Entra credentials"', '"Habilitar registro automático no MDM com as credenciais padrão do Entra"', '"Habilitar la inscripción MDM automática con credenciales predeterminadas de Entra"'), T('corporate', 'corporativo', 'corporativo')),
            ('violet', T('Co-management', 'Cogerenciamento', 'Administración conjunta'), T('Configuration Manager clients enroll; workloads move to Intune', 'clientes do Configuration Manager registram; cargas passam ao Intune', 'los clientes de Configuration Manager se inscriben; las cargas pasan a Intune'), T('corporate', 'corporativo', 'corporativo')),
            ('amber', T('Bulk enrollment (provisioning package)', 'Registro em massa (pacote de provisionamento)', 'Inscripción masiva (paquete de aprovisionamiento)'), T('Windows Configuration Designer; kiosks, labs, shared PCs', 'Windows Configuration Designer; quiosques, laboratórios, PCs compartilhados', 'Windows Configuration Designer; quioscos, laboratorios, PC compartidos'), T('corporate', 'corporativo', 'corporativo')),
            ('amber', T('Device enrollment manager', 'Gerenciador de registro de dispositivos', 'Administrador de inscripción de dispositivos'), T('one account enrolls many shared devices (up to 1,000)', 'uma conta registra muitos dispositivos compartilhados (até 1.000)', 'una cuenta inscribe muchos dispositivos compartidos (hasta 1.000)'), T('corporate', 'corporativo', 'corporativo')),
            ('green', T('Add work or school account (BYOD)', 'Adicionar conta de trabalho (BYOD)', 'Agregar cuenta profesional (BYOD)'), T('Entra registered + MDM; or MDM-only enrollment', 'registrado no Entra + MDM; ou só MDM', 'registrado en Entra + MDM; o solo MDM'), T('personal', 'pessoal', 'personal'))]
    for i, (col, n, d, o) in enumerate(rows):
        y = 52 + i * 56
        b += box(30, y, 860, 48, col, 8) + text(46, y + 20, _s(n, L), 12, 800, C[col][1], anchor='start') + text(46, y + 39, d[L], 10, 700, INK, anchor='start') + text(874, y + 30, o[L], 11, 800, C[col][1], anchor='end')
    b += text(W / 2, 452, T('* Entra joined devices count as corporate when they come through Autopilot or match a corporate identifier.', '* Dispositivos ingressados no Entra contam como corporativos quando vêm do Autopilot ou batem com um identificador corporativo.', '* Los dispositivos unidos a Entra cuentan como corporativos si llegan por Autopilot o coinciden con un identificador corporativo.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch06_apple(L):
    title = T('Enrolling iPhone, iPad and Mac in Intune', 'Registrando iPhone, iPad e Mac no Intune', 'Inscribir iPhone, iPad y Mac en Intune')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    b += text(240, 64, T('Corporate-owned', 'Corporativo', 'Corporativo')[L], 14, 800, C['blue'][1]) + text(690, 64, T('Personally owned (BYOD)', 'Pessoal (BYOD)', 'Personal (BYOD)')[L], 14, 800, C['green'][1])
    corp = [(T('Automated Device Enrollment', 'Automated Device Enrollment', 'Automated Device Enrollment'), T('Apple Business + token; supervised;\nenrolls during Setup Assistant', 'Apple Business + token; supervisionado;\nregistra no Assistente de Configuração', 'Apple Business + token; supervisado;\nse inscribe en el Asistente de configuración')),
            (T('Account-driven device enrollment', 'Registro de dispositivo por conta', 'Inscripción de dispositivo por cuenta'), T('user signs in with a Managed\nApple Account in Settings', 'o usuário entra com uma Conta\nApple Gerenciada em Ajustes', 'el usuario inicia sesión con una cuenta\nde Apple gestionada en Ajustes')),
            (T('Apple Configurator', 'Apple Configurator', 'Apple Configurator'), T('add existing devices to Apple\nBusiness by cable or iPhone app', 'adicione dispositivos existentes ao\nApple Business por cabo ou app', 'añade dispositivos existentes a Apple\nBusiness por cable o con la app'))]
    pers = [(T('Account-driven User Enrollment', 'Registro de Usuário por conta', 'Inscripción de usuario por cuenta'), T('separate work volume; IT sees only\nwork apps and data (recommended)', 'volume de trabalho separado; a TI vê\nsó apps e dados de trabalho (recomendado)', 'volumen de trabajo separado; TI solo ve\napps y datos de trabajo (recomendado)')),
            (T('Web-based device enrollment', 'Registro de dispositivo pela web', 'Inscripción de dispositivo web'), T('whole device, no Company Portal\nneeded (iOS 15 and later)', 'dispositivo inteiro, sem Portal da\nEmpresa (iOS 15 ou posterior)', 'todo el dispositivo, sin Portal de\nempresa (iOS 15 y posteriores)')),
            (T('Device enrollment with Company Portal', 'Registro com o Portal da Empresa', 'Inscripción con Portal de empresa'), T('whole device; profile installed\nfrom the app', 'dispositivo inteiro; perfil\ninstalado pelo app', 'todo el dispositivo; perfil\ninstalado desde la app'))]
    for i, (n, d) in enumerate(corp):
        y = 80 + i * 106
        b += box(30, y, 420, 94, 'blue', 10) + text(240, y + 28, n[L], 13, 800, C['blue'][1]) + text(240, y + 56, d[L], 11, 700, INK)
    for i, (n, d) in enumerate(pers):
        y = 80 + i * 106
        b += box(470, y, 420, 94, 'green', 10) + text(680, y + 28, n[L], 13, 800, C['green'][1]) + text(680, y + 56, d[L], 11, 700, INK)
    b += text(W / 2, 422, T('Prerequisite for all: an Apple MDM push certificate, renewed every year with the same Apple Account.', 'Pré-requisito para todos: um certificado push de MDM da Apple, renovado todo ano com a mesma Conta Apple.', 'Requisito para todos: un certificado push de MDM de Apple, renovado cada año con la misma cuenta de Apple.')[L], 12, 800, C['rose'][1])
    b += text(W / 2, 444, T('Profile-based User Enrollment with Company Portal is no longer available for new enrollments.', 'O Registro de Usuário por perfil com o Portal da Empresa não está mais disponível para novos registros.', 'La inscripción de usuario basada en perfil con Portal de empresa ya no está disponible para nuevas inscripciones.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch06_android(L):
    title = T('Android Enterprise management modes and how devices enroll', 'Modos de gerenciamento do Android Enterprise e como os dispositivos se registram', 'Modos de gestión de Android Enterprise y cómo se inscriben los dispositivos')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    modes = [('green', T('Personally owned\nwork profile', 'Perfil de trabalho\nem dispositivo pessoal', 'Perfil de trabajo\nen dispositivo personal'), T('Company Portal from\nGoogle Play', 'Portal da Empresa\npelo Google Play', 'Portal de empresa\ndesde Google Play')),
             ('teal', T('Corporate-owned\nwork profile (COPE)', 'Corporativo com\nperfil de trabalho (COPE)', 'Corporativo con\nperfil de trabajo (COPE)'), T('QR code, token,\nzero-touch, Knox', 'QR code, token,\nzero-touch, Knox', 'código QR, token,\nzero-touch, Knox')),
             ('blue', T('Fully managed', 'Totalmente gerenciado', 'Totalmente gestionado'), T('QR code, NFC, token,\nzero-touch, Knox', 'QR code, NFC, token,\nzero-touch, Knox', 'código QR, NFC, token,\nzero-touch, Knox')),
             ('violet', T('Dedicated\n(kiosk, shared)', 'Dedicado\n(quiosque, compartilhado)', 'Dedicado\n(quiosco, compartido)'), T('enrollment profile token;\nno user affinity', 'token do perfil de registro;\nsem afinidade de usuário', 'token del perfil de inscripción;\nsin afinidad de usuario'))]
    b += f"<defs><linearGradient id='and' x1='0' x2='1'><stop offset='0' stop-color='{C['green'][1]}'/><stop offset='1' stop-color='{C['violet'][1]}'/></linearGradient></defs>"
    b += f"<rect x='40' y='60' width='840' height='12' rx='6' fill='url(#and)'/>"
    b += text(40, 92, T('more user privacy', 'mais privacidade do usuário', 'más privacidad del usuario')[L], 11, 800, C['green'][1], anchor='start') + text(880, 92, T('more company control', 'mais controle da empresa', 'más control de la empresa')[L], 11, 800, C['violet'][1], anchor='end')
    for i, (col, n, how) in enumerate(modes):
        x = 30 + i * 218
        b += box(x, 108, 206, 182, col, 12) + text(x + 103, 140, n[L], 13, 800, C[col][1]) + f"<line x1='{x + 20}' y1='190' x2='{x + 186}' y2='190' stroke='{LINE}' stroke-width='1.5'/>" + text(x + 103, 214, T('Enroll with', 'Registro por', 'Inscripción con')[L], 11, 800, MUTED) + text(x + 103, 242, how[L], 11, 700, INK)
    b += box(30, 306, 860, 54, 'slate', 10) + text(460, 330, T('Link Intune to Managed Google Play first. Device administrator mode is legacy; AOSP covers devices without Google services.', 'Vincule primeiro o Intune ao Google Play gerenciado. O modo administrador de dispositivo é legado; o AOSP cobre dispositivos sem serviços Google.', 'Vincula primero Intune con Google Play administrado. El modo administrador de dispositivos es heredado; AOSP cubre dispositivos sin servicios de Google.')[L], 11, 700, INK, wrapn=118)
    return svg(W, H, b, title)


def v5_ch06_restrict(L):
    title = T('Will this enrollment be allowed?', 'Este registro vai ser permitido?', '¿Se permitirá esta inscripción?')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Can the user enroll?', 'O usuário pode registrar?', '¿Puede inscribirse el usuario?'), T('licence for Intune; inside MDM\nuser scope (Windows); join allowed', 'licença do Intune; dentro do escopo\nde usuário do MDM (Windows); ingresso permitido', 'licencia de Intune; dentro del ámbito\nde usuario MDM (Windows); unión permitida')),
             ('violet', T('Which restriction policy?', 'Qual política de restrição?', '¿Qué directiva de restricción?'), T('highest-priority policy assigned\nto the user; otherwise Default', 'política de maior prioridade atribuída\nao usuário; senão a Default', 'directiva de mayor prioridad asignada\nal usuario; si no, la predeterminada')),
             ('amber', T('Platform rules', 'Regras de plataforma', 'Reglas de plataforma'), T('platform allowed? OS version in range?\nmanufacturer? personal allowed?', 'plataforma permitida? versão do sistema na faixa?\nfabricante? pessoal permitido?', '¿plataforma permitida? ¿versión en rango?\n¿fabricante? ¿personal permitido?')),
             ('rose', T('Device limit', 'Limite de dispositivos', 'Límite de dispositivos'), T('Intune limit (1–15, default 5) and\nEntra maximum per user: lowest wins', 'limite do Intune (1–15, padrão 5) e\nmáximo do Entra por usuário: o menor vence', 'límite de Intune (1–15, 5 por defecto) y\nmáximo de Entra por usuario: gana el menor'))]
    for i, (col, n, d) in enumerate(steps):
        y = 54 + i * 86
        b += box(30, y, 560, 74, col, 10) + text(50, y + 28, n[L], 13, 800, C[col][1], anchor='start') + text(50, y + 52, d[L].replace('\n', ' '), 11, 700, INK, anchor='start')
        if i < 3:
            b += arrow(310, y + 74, 310, y + 86)
    b += box(620, 54, 270, 330, 'slate', 12) + text(755, 84, T('Common errors', 'Erros comuns', 'Errores habituales')[L], 13, 800, INK)
    errs = [('0x801c0003', T('user not allowed to join', 'usuário sem permissão para ingressar', 'usuario sin permiso para unirse')), ('0x80180018', T('licence problem', 'problema de licença', 'problema de licencia')), ('0x80180014', T('Windows MDM blocked or\nrestriction not met', 'MDM do Windows bloqueado\nou restrição não cumprida', 'MDM de Windows bloqueado\no restricción no cumplida')), ('DeviceCapReached', T('device limit reached', 'limite de dispositivos atingido', 'límite de dispositivos alcanzado'))]
    for j, (code, d) in enumerate(errs):
        y = 104 + j * 68
        b += text(755, y + 14, code, 12, 800, C['rose'][1], mono=True) + text(755, y + 34, d[L], 10, 700, INK)
    b += text(W / 2, 420, T('Check Devices › Enrollment › Enrollment failures, then the device\'s event log.', 'Confira Dispositivos › Registro › Falhas de registro e depois o log de eventos do dispositivo.', 'Revisa Dispositivos › Inscripción › Errores de inscripción y después el registro de eventos del dispositivo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch06-joins': v5_ch06_joins, 'v5-ch06-windows': v5_ch06_windows, 'v5-ch06-apple': v5_ch06_apple, 'v5-ch06-android': v5_ch06_android, 'v5-ch06-restrict': v5_ch06_restrict})


# ---------------- Chapter 7: Deploying Windows ----------------
def v5_ch07_flow(L):
    title = T('A user-driven Windows Autopilot deployment', 'Uma implantação do Windows Autopilot pelo usuário', 'Una implementación de Windows Autopilot por el usuario')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('1. Register', '1. Registrar', '1. Registrar'), T('OEM, reseller or IT uploads\nthe hardware hash', 'OEM, revenda ou TI envia\no hash de hardware', 'OEM, distribuidor o TI sube\nel hash de hardware')),
             ('violet', T('2. Assign', '2. Atribuir', '2. Asignar'), T('device group (group tag)\ngets a deployment profile', 'grupo de dispositivos (group tag)\nrecebe um perfil de implantação', 'grupo de dispositivos (group tag)\nrecibe un perfil de implementación')),
             ('blue', T('3. Power on', '3. Ligar', '3. Encender'), T('device connects to the internet\nand downloads its profile', 'o dispositivo acessa a internet\ne baixa o seu perfil', 'el dispositivo se conecta a internet\ny descarga su perfil')),
             ('blue', T('4. Sign in', '4. Entrar', '4. Iniciar sesión'), T('branded sign-in page;\nuser signs in with MFA', 'página de entrada da empresa;\no usuário entra com MFA', 'página de inicio con la marca;\nel usuario entra con MFA')),
             ('green', T('5. Join and enroll', '5. Ingressar e registrar', '5. Unir e inscribir'), T('Entra join (or hybrid)\nand automatic Intune enrollment', 'ingresso no Entra (ou híbrido)\ne registro automático no Intune', 'unión a Entra (o híbrida)\ne inscripción automática en Intune')),
             ('amber', T('6. ESP', '6. ESP', '6. ESP'), T('Enrollment Status Page holds\nuntil required apps and\npolicies are in place', 'a Página de Status do Registro\nsegura até chegarem os apps\ne as políticas exigidos', 'la página de estado de\ninscripción espera hasta que\nllegan apps y directivas')),
             ('green', T('7. Desktop', '7. Área de trabalho', '7. Escritorio'), T('ready to work; the rest\ninstalls in the background', 'pronto para trabalhar; o resto\ninstala em segundo plano', 'listo para trabajar; el resto\nse instala en segundo plano'))]
    for i, (col, n, d) in enumerate(steps):
        r, c = divmod(i, 4)
        x = 30 + c * 222 + (111 if r else 0); y = 66 + r * 190
        b += box(x, y, 198, 150, col, 12) + text(x + 99, y + 34, n[L], 14, 800, C[col][1]) + text(x + 99, y + 80, d[L], 11, 700, INK)
        if c < 3 and i < 6 and not (r == 0 and c == 3):
            b += arrow(x + 198, y + 75, x + 222, y + 75)
    b += arrow(30 + 3 * 222 + 99, 216, 30 + 2 * 222 + 111 + 99 + 60, 256)
    b += text(W / 2, 448, T('No image to build: the device keeps the OEM\'s Windows and Intune adds the organisation\'s apps and settings.', 'Sem imagem para criar: o dispositivo mantém o Windows do OEM e o Intune adiciona apps e configurações.', 'Sin imagen que crear: el dispositivo conserva el Windows del OEM e Intune añade apps y configuración.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch07_modes(L):
    title = T('Autopilot scenarios and device preparation', 'Cenários do Autopilot e preparação de dispositivos', 'Escenarios de Autopilot y preparación de dispositivos')[L]
    W, H = 920, 484; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('User-driven', 'Pelo usuário', 'Por el usuario'), T('the user unboxes and signs in; Entra or hybrid join', 'o usuário desembala e entra; ingresso no Entra ou híbrido', 'el usuario desembala e inicia sesión; unión a Entra o híbrida'), T('most single-user PCs', 'maioria dos PCs de um usuário', 'la mayoría de PC de un usuario')),
            ('violet', T('Pre-provisioned', 'Pré-provisionado', 'Preaprovisionado'), T('IT or reseller runs the device phase (Windows key ×5); user finishes', 'TI ou revenda faz a fase do dispositivo (tecla Windows ×5); o usuário termina', 'TI o el distribuidor hace la fase de dispositivo (tecla Windows ×5); el usuario termina'), T('big app sets, slow links', 'muitos apps, links lentos', 'muchas apps, enlaces lentos')),
            ('amber', T('Self-deploying', 'Autoimplantável', 'Autoimplementable'), T('no user at all; needs TPM 2.0 attestation; Entra join only', 'nenhum usuário; exige atestado TPM 2.0; só ingresso no Entra', 'sin usuario; requiere atestación TPM 2.0; solo unión a Entra'), T('kiosks, shared devices', 'quiosques, compartilhados', 'quioscos, compartidos')),
            ('slate', T('Existing devices', 'Dispositivos existentes', 'Dispositivos existentes'), T('Configuration Manager task sequence puts a JSON profile on a PC', 'sequência de tarefas do Configuration Manager grava um perfil JSON', 'una secuencia de tareas de Configuration Manager deja un perfil JSON'), T('reimage old PCs', 'recriar PCs antigos', 'recrear PC antiguos')),
            ('rose', T('Autopilot Reset', 'Autopilot Reset', 'Autopilot Reset'), T('local (Ctrl+Win+R) or remote; keeps enrollment and Entra join', 'local (Ctrl+Win+R) ou remoto; mantém registro e ingresso', 'local (Ctrl+Win+R) o remoto; conserva inscripción y unión'), T('hand a PC to a new user', 'passar PC a outro usuário', 'pasar un PC a otro usuario')),
            ('green', T('Device preparation', 'Preparação de dispositivos', 'Preparación de dispositivos'), T('no hash registration; device group + policy; no ESP; user-driven and Windows 365', 'sem registro de hash; grupo + política; sem ESP; pelo usuário e Windows 365', 'sin registro de hash; grupo + directiva; sin ESP; por el usuario y Windows 365'), T('simpler, faster reports', 'mais simples, relatórios rápidos', 'más simple, informes rápidos'))]
    for i, (col, n, d, u) in enumerate(rows):
        y = 52 + i * 66
        b += box(30, y, 860, 58, col, 8) + text(46, y + 24, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 45, d[L], 10, 700, INK, anchor='start') + text(874, y + 34, u[L], 11, 800, C[col][1], anchor='end')
    b += text(W / 2, 466, T('If a device has both, the Windows Autopilot profile wins over a device preparation policy.', 'Se um dispositivo tiver os dois, o perfil do Windows Autopilot vence a política de preparação.', 'Si un dispositivo tiene ambos, el perfil de Windows Autopilot gana a la directiva de preparación.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch07_esp(L):
    title = T('The Enrollment Status Page', 'A Página de Status do Registro (ESP)', 'La página de estado de inscripción (ESP)')[L]
    W, H = 920, 410; b = text(W / 2, 30, title, 19, 700)
    ph = [('slate', T('Device preparation', 'Preparação do dispositivo', 'Preparación del dispositivo'), T('TPM attestation, Entra join,\nIntune enrollment, IME install', 'atestado TPM, ingresso no Entra,\nregistro no Intune, instalar IME', 'atestación TPM, unión a Entra,\ninscripción en Intune, instalar IME')),
          ('blue', T('Device setup', 'Configuração do dispositivo', 'Configuración del dispositivo'), T('device-targeted policies,\ncertificates, network, apps', 'políticas para o dispositivo,\ncertificados, rede, apps', 'directivas de dispositivo,\ncertificados, red, apps')),
          ('green', T('Account setup', 'Configuração da conta', 'Configuración de la cuenta'), T('user-targeted policies\nand apps after sign-in', 'políticas e apps para o\nusuário após a entrada', 'directivas y apps del\nusuario tras iniciar sesión'))]
    for i, (col, n, d) in enumerate(ph):
        x = 30 + i * 296
        b += box(x, 60, 268, 140, col, 12) + text(x + 134, 94, n[L], 14, 800, C[col][1]) + text(x + 134, 140, d[L], 11, 700, INK)
        if i < 2:
            b += arrow(x + 268, 130, x + 296, 130)
    sets = [T('Show app and profile progress: Yes', 'Mostrar progresso de apps e perfis: Sim', 'Mostrar progreso de apps y perfiles: Sí'),
            T('Time limit (default 60 minutes) and custom error message', 'Limite de tempo (padrão 60 minutos) e mensagem de erro', 'Límite de tiempo (60 minutos por defecto) y mensaje de error'),
            T('Block device use until required apps install: all or selected', 'Bloquear o uso até instalar os apps exigidos: todos ou selecionados', 'Bloquear el uso hasta instalar las apps requeridas: todas o seleccionadas'),
            T('Allow users to reset or use the device if an error occurs', 'Permitir redefinir ou usar o dispositivo se houver erro', 'Permitir restablecer o usar el dispositivo si hay un error'),
            T('Collect logs; only show to Autopilot devices (OOBE)', 'Coletar logs; mostrar só para dispositivos Autopilot (OOBE)', 'Recopilar registros; mostrar solo a dispositivos Autopilot (OOBE)'),
            T('Install Windows quality updates (might restart the device)', 'Instalar atualizações de qualidade (pode reiniciar)', 'Instalar actualizaciones de calidad (puede reiniciar)')]
    b += box(30, 222, 860, 166, 'amber', 12) + text(W / 2, 250, T('Profile settings that matter', 'Configurações do perfil que importam', 'Ajustes del perfil que importan')[L], 13, 800, C['amber'][1])
    for j, s in enumerate(sets):
        c, r = divmod(j, 3)
        b += text(52 + c * 430, 284 + r * 44, '• ' + s[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v5_ch07_upgrade(L):
    title = T('Getting the fleet to a supported Windows 11', 'Levando o parque a um Windows 11 suportado', 'Llevar el parque a un Windows 11 compatible')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 54, 400, 390, 'slate', 12) + text(230, 84, T('Hardware readiness', 'Prontidão do hardware', 'Preparación del hardware')[L], 14, 800, INK)
    req = [T('TPM 2.0', 'TPM 2.0', 'TPM 2.0'), T('UEFI with Secure Boot', 'UEFI com Inicialização Segura', 'UEFI con arranque seguro'), T('supported 64-bit CPU, 2+ cores, 1 GHz', 'CPU 64 bits suportada, 2+ núcleos, 1 GHz', 'CPU de 64 bits compatible, 2+ núcleos, 1 GHz'), T('4 GB RAM, 64 GB storage', '4 GB de RAM, 64 GB de armazenamento', '4 GB de RAM, 64 GB de almacenamiento'), T('check: Endpoint analytics or\nAutopatch readiness reports', 'verifique: relatórios de prontidão\ndo Endpoint analytics ou Autopatch', 'compruebe: informes de preparación\nde Endpoint analytics o Autopatch')]
    for j, r in enumerate(req):
        b += text(230, 124 + j * 52 + (8 if j == 4 else 0), r[L], 12, 700, INK)
    paths = [('blue', T('In-place upgrade', 'Atualização in-place', 'Actualización en contexto'), T('Intune feature update policy; keeps\napps and data; Windows 10 → 11', 'política de atualização de recursos do\nIntune; mantém apps e dados', 'directiva de actualizaciones de\ncaracterísticas; conserva apps y datos')),
             ('green', T('Enablement package', 'Pacote de habilitação', 'Paquete de habilitación'), T('24H2 / 25H2 → 26H2 with\na single restart', '24H2 / 25H2 → 26H2 com\num único reinício', '24H2 / 25H2 → 26H2 con\nun solo reinicio')),
             ('violet', T('Replace or reset', 'Trocar ou redefinir', 'Sustituir o restablecer'), T('new hardware with Autopilot, or\nwipe and redeploy unsupported PCs', 'hardware novo com Autopilot, ou\napagar e reimplantar PCs incompatíveis', 'hardware nuevo con Autopilot, o\nborrar y reimplementar PC no compatibles')),
             ('rose', T('Windows 10 ESU', 'ESU do Windows 10', 'ESU de Windows 10'), T('paid security updates for up to\nthree years after Oct 2025', 'atualizações de segurança pagas por\naté três anos após out. 2025', 'actualizaciones de seguridad de pago\nhasta tres años tras oct. 2025'))]
    for i, (col, n, d) in enumerate(paths):
        y = 54 + i * 100
        b += box(456, y, 434, 88, col, 10) + text(476, y + 28, n[L], 13, 800, C[col][1], anchor='start') + text(673, y + 60, d[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch07_w365(L):
    title = T('Windows 365: Cloud PCs managed by Intune', 'Windows 365: Cloud PCs gerenciados pelo Intune', 'Windows 365: Cloud PC administrados por Intune')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 56, 420, 250, 'blue', 12) + text(240, 86, T('Provisioning policy', 'Política de provisionamento', 'Directiva de aprovisionamiento')[L], 14, 800, C['blue'][1])
    pp = [T('join type: Entra or hybrid', 'tipo de ingresso: Entra ou híbrido', 'tipo de unión: Entra o híbrida'), T('network: Microsoft-hosted or\nAzure network connection', 'rede: hospedada pela Microsoft ou\nconexão de rede do Azure', 'red: hospedada por Microsoft o\nconexión de red de Azure'), T('image: gallery or custom', 'imagem: galeria ou personalizada', 'imagen: galería o personalizada'), T('region, language, naming,\nassigned user groups', 'região, idioma, nomenclatura,\ngrupos de usuários atribuídos', 'región, idioma, nomenclatura,\ngrupos de usuarios asignados')]
    for j, p in enumerate(pp):
        b += text(240, [124, 166, 222, 262][j], p[L], 11, 700, INK)
    b += arrow(450, 180, 486, 180)
    b += box(486, 56, 404, 250, 'green', 12) + text(688, 86, T('Cloud PC', 'Cloud PC', 'Cloud PC')[L], 14, 800, C['green'][1])
    cp = [T('a full Windows 11 PC in Azure,\nenrolled in Intune automatically', 'um PC Windows 11 completo no Azure,\nregistrado automaticamente no Intune', 'un PC Windows 11 completo en Azure,\ninscrito automáticamente en Intune'), T('same policies, apps, compliance\nand Conditional Access', 'mesmas políticas, apps, conformidade\ne Acesso Condicional', 'mismas directivas, apps, cumplimiento\ny acceso condicional'), T('reached from the Windows app,\na browser or Windows 365 Link', 'acessado pelo app Windows,\nnavegador ou Windows 365 Link', 'accesible desde la app Windows,\nun navegador o Windows 365 Link')]
    for j, p in enumerate(cp):
        b += text(688, 130 + j * 58, p[L], 11, 700, INK)
    eds = [('blue', 'Enterprise', T('one user, one Cloud PC', 'um usuário, um Cloud PC', 'un usuario, un Cloud PC')), ('slate', 'Business', T('up to 300 users, simple setup', 'até 300 usuários, simples', 'hasta 300 usuarios, sencillo')), ('violet', 'Flex', T('shift workers: dedicated or shared', 'turnos: dedicado ou compartilhado', 'turnos: dedicado o compartido')), ('amber', 'Reserve', T('temporary PC during an outage', 'PC temporário numa falha', 'PC temporal durante una caída'))]
    for i, (col, n, d) in enumerate(eds):
        x = 30 + i * 218
        b += box(x, 330, 202, 100, col, 10) + text(x + 101, 364, n, 14, 800, C[col][1]) + text(x + 101, 396, d[L], 10, 700, INK)
    b += text(W / 2, 455, T('Windows 365 Frontline is now called Windows 365 Flex; Cloud Apps run on Flex in shared mode.', 'O Windows 365 Frontline agora se chama Windows 365 Flex; os Cloud Apps rodam no Flex compartilhado.', 'Windows 365 Frontline ahora se llama Windows 365 Flex; Cloud Apps se ejecuta en Flex compartido.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch07-flow': v5_ch07_flow, 'v5-ch07-modes': v5_ch07_modes, 'v5-ch07-esp': v5_ch07_esp, 'v5-ch07-upgrade': v5_ch07_upgrade, 'v5-ch07-w365': v5_ch07_w365})


# ---------------- Chapter 8: Configuring devices ----------------
def v5_ch08_types(L):
    title = T('Ways to configure devices in Intune', 'Formas de configurar dispositivos no Intune', 'Formas de configurar dispositivos en Intune')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('Settings catalog', 'Catálogo de configurações', 'Catálogo de configuración'), T('thousands of searchable settings (incl. ADMX); Windows, macOS, iOS/iPadOS', 'milhares de configurações pesquisáveis (inclui ADMX); Windows, macOS, iOS/iPadOS', 'miles de ajustes con búsqueda (incluye ADMX); Windows, macOS, iOS/iPadOS'), T('start here', 'comece aqui', 'empiece aquí')),
            ('blue', T('Templates', 'Modelos', 'Plantillas'), T('Wi-Fi, VPN, email, certificates, device restrictions, kiosk, Domain Join', 'Wi-Fi, VPN, e-mail, certificados, restrições, quiosque, Domain Join', 'wifi, VPN, correo, certificados, restricciones, quiosco, Domain Join'), T('grouped features', 'recursos agrupados', 'funciones agrupadas')),
            ('violet', T('Imported ADMX', 'ADMX importado', 'ADMX importado'), T('upload a third-party ADMX/ADML pair, then configure its policies', 'envie um par ADMX/ADML de terceiros e configure as políticas', 'suba un par ADMX/ADML de terceros y configure sus directivas'), T('apps not in catalog', 'apps fora do catálogo', 'apps fuera del catálogo')),
            ('amber', T('Custom', 'Personalizado', 'Personalizado'), T('OMA-URI (Windows CSPs), .mobileconfig (Apple), OEMConfig (Android)', 'OMA-URI (CSPs do Windows), .mobileconfig (Apple), OEMConfig (Android)', 'OMA-URI (CSP de Windows), .mobileconfig (Apple), OEMConfig (Android)'), T('last resort', 'último recurso', 'último recurso')),
            ('rose', T('Scripts and remediations', 'Scripts e correções', 'Scripts y correcciones'), T('PowerShell or shell scripts; detect-and-fix script pairs on a schedule', 'scripts PowerShell ou shell; pares detectar-e-corrigir agendados', 'scripts de PowerShell o shell; pares detectar y corregir programados'), T('what policy can\'t do', 'o que política não faz', 'lo que la directiva no hace')),
            ('slate', T('Endpoint security', 'Segurança de endpoints', 'Seguridad de puntos de conexión'), T('antivirus, firewall, disk encryption, ASR, account protection (Chapter 9)', 'antivírus, firewall, criptografia, ASR, proteção de conta (Capítulo 9)', 'antivirus, firewall, cifrado, ASR, protección de cuentas (capítulo 9)'), T('security teams', 'equipes de segurança', 'equipos de seguridad'))]
    for i, (col, n, d, u) in enumerate(rows):
        y = 52 + i * 66
        b += box(30, y, 860, 58, col, 8) + text(46, y + 24, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 45, d[L], 10, 700, INK, anchor='start') + text(874, y + 34, u[L], 11, 800, C[col][1], anchor='end')
    b += text(W / 2, 462, T('The legacy Administrative Templates profile is read-only; its settings live in the settings catalog.', 'O antigo perfil Modelos Administrativos é só leitura; as configurações estão no catálogo.', 'El antiguo perfil Plantillas administrativas es de solo lectura; sus ajustes están en el catálogo.')[L], 11, 700, MUTED)
    return svg(W, H + 10, b, title)


def v5_ch08_assign(L):
    title = T('How an assignment reaches a device', 'Como uma atribuição chega a um dispositivo', 'Cómo llega una asignación a un dispositivo')[L]
    W, H = 920, 350; b = text(W / 2, 30, title, 19, 700)
    cols = [('blue', T('1. Groups', '1. Grupos', '1. Grupos'), T('include: user or device groups,\nor All users / All devices\n\nexclude: groups that must\nnever get it (wins)', 'incluir: grupos de usuários ou\ndispositivos, ou Todos os usuários /\nTodos os dispositivos\n\nexcluir: grupos que nunca\ndevem receber (vence)', 'incluir: grupos de usuarios o\ndispositivos, o Todos los usuarios /\nTodos los dispositivos\n\nexcluir: grupos que nunca\ndeben recibirla (gana)')),
            ('violet', T('2. Filter', '2. Filtro', '2. Filtro'), T('optional, one per assignment:\ninclude or exclude devices by\nproperties such as OS version,\nmanufacturer, model, ownership,\nenrollment profile', 'opcional, um por atribuição:\nincluir ou excluir por propriedades\ncomo versão do sistema,\nfabricante, modelo, propriedade,\nperfil de registro', 'opcional, uno por asignación:\nincluir o excluir por propiedades\ncomo versión del sistema,\nfabricante, modelo, propiedad,\nperfil de inscripción')),
            ('green', T('3. Device', '3. Dispositivo', '3. Dispositivo'), T('evaluated at check-in;\nsettings applied; status\nreported: Succeeded, Error,\nConflict, Not applicable,\nPending', 'avaliado no check-in;\nconfigurações aplicadas; status:\nÊxito, Erro, Conflito,\nNão aplicável, Pendente', 'evaluado al sincronizar;\najustes aplicados; estado:\nCorrecto, Error, Conflicto,\nNo aplicable, Pendiente'))]
    for i, (col, n, d) in enumerate(cols):
        x = 30 + i * 296
        b += box(x, 60, 268, 200, col, 12) + text(x + 134, 94, n[L], 15, 800, C[col][1]) + text(x + 134, 140, d[L], 11, 700, INK)
        if i < 2:
            b += arrow(x + 268, 160, x + 296, 160)
    b += box(30, 280, 860, 52, 'amber', 10) + text(W / 2, 312, T('Tip: use filters, not dynamic groups, for simple device properties; they are evaluated instantly at check-in.', 'Dica: use filtros, não grupos dinâmicos, para propriedades simples; são avaliados na hora do check-in.', 'Consejo: use filtros, no grupos dinámicos, para propiedades sencillas; se evalúan al instante al sincronizar.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch08_conflict(L):
    title = T('When policies disagree', 'Quando as políticas discordam', 'Cuando las directivas no coinciden')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', T('Same setting, different values', 'Mesma configuração, valores diferentes', 'Mismo ajuste, valores distintos'), T('two profiles reach one device → status Conflict; the setting may not apply. Fix: one owner per setting.', 'dois perfis chegam ao mesmo dispositivo → status Conflito; a configuração pode não ser aplicada. Solução: um dono por configuração.', 'dos perfiles llegan al mismo dispositivo → estado Conflicto; el ajuste puede no aplicarse. Solución: un dueño por ajuste.')),
            ('violet', T('Include and exclude', 'Incluir e excluir', 'Incluir y excluir'), T('a device in both an included and an excluded group is excluded. Exclusion wins.', 'um dispositivo num grupo incluído e num excluído fica excluído. A exclusão vence.', 'un dispositivo en un grupo incluido y en uno excluido queda excluido. Gana la exclusión.')),
            ('blue', T('User and device groups', 'Grupos de usuários e de dispositivos', 'Grupos de usuarios y de dispositivos'), T('don\'t mix them in include/exclude for one assignment; exclude like with like.', 'não misture os dois em incluir/excluir numa atribuição; exclua o mesmo tipo.', 'no los mezcle en incluir/excluir de una asignación; excluya el mismo tipo.')),
            ('amber', T('Group Policy and MDM', 'Diretiva de Grupo e MDM', 'Directiva de grupo y MDM'), T('on hybrid PCs both can set a value; the MDMWinsOverGP setting makes Intune win.', 'em PCs híbridos os dois definem valores; a configuração MDMWinsOverGP faz o Intune vencer.', 'en PC híbridos ambos fijan valores; el ajuste MDMWinsOverGP hace que gane Intune.')),
            ('green', T('Compliance and security', 'Conformidade e segurança', 'Cumplimiento y seguridad'), T('the most restrictive compliance value wins; avoid setting one thing in two policy types.', 'o valor de conformidade mais restritivo vence; evite definir algo em dois tipos de política.', 'gana el valor de cumplimiento más restrictivo; evite fijar algo en dos tipos de directiva.'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 78
        b += box(30, y, 860, 68, col, 8) + text(46, y + 26, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 50, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v5_ch08_rbac(L):
    title = T('Intune role-based access control', 'Controle de acesso baseado em funções do Intune', 'Control de acceso basado en roles de Intune')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    parts = [('blue', T('Role', 'Função', 'Rol'), T('WHAT they can do', 'O QUE podem fazer', 'QUÉ pueden hacer'), T('built-in (Help Desk Operator,\nPolicy and Profile Manager,\nApplication Manager...) or\ncustom permissions', 'interna (Help Desk Operator,\nPolicy and Profile Manager,\nApplication Manager...) ou\npermissões personalizadas', 'integrado (Help Desk Operator,\nPolicy and Profile Manager,\nApplication Manager...) o\npermisos personalizados')),
             ('violet', T('Members', 'Membros', 'Miembros'), T('WHO gets the role', 'QUEM recebe a função', 'QUIÉN recibe el rol'), T('a group of admins,\nfor example\n"IT-Helpdesk-Lisbon"', 'um grupo de administradores,\npor exemplo\n"IT-Helpdesk-Lisbon"', 'un grupo de administradores,\npor ejemplo\n"IT-Helpdesk-Lisbon"')),
             ('green', T('Scope groups', 'Grupos de escopo', 'Grupos de ámbito'), T('WHICH users and devices', 'QUAIS usuários e dispositivos', 'QUÉ usuarios y dispositivos'), T('they can act on, for\nexample "Lisbon users"\nand "Lisbon devices"', 'em que podem agir, por\nexemplo "Lisbon users"\ne "Lisbon devices"', 'sobre los que pueden actuar,\npor ejemplo "Lisbon users"\ny "Lisbon devices"')),
             ('amber', T('Scope tags', 'Marcas de escopo', 'Etiquetas de ámbito'), T('WHICH objects they see', 'QUAIS objetos veem', 'QUÉ objetos ven'), T('policies, apps and devices\ntagged "Lisbon" are\nvisible to them;\nothers are hidden', 'políticas, apps e dispositivos\ncom a marca "Lisbon"\nficam visíveis;\nos outros ficam ocultos', 'directivas, apps y dispositivos\ncon la etiqueta "Lisbon"\nson visibles;\nlos demás se ocultan'))]
    for i, (col, n, q, d) in enumerate(parts):
        x = 30 + i * 218
        b += box(x, 60, 202, 210, col, 12) + text(x + 101, 94, n[L], 15, 800, C[col][1]) + text(x + 101, 122, q[L], 11, 800, INK) + text(x + 101, 176, d[L], 11, 700, INK)
        if i < 3:
            b += text(x + 210, 170, '+', 18, 800, MUTED)
    b += text(W / 2, 306, T('Role assignment = role + members + scope groups (+ scope tags). Use the least privilege that does the job.', 'Atribuição de função = função + membros + grupos de escopo (+ marcas de escopo). Use o menor privilégio suficiente.', 'Asignación de rol = rol + miembros + grupos de ámbito (+ etiquetas). Use el mínimo privilegio suficiente.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch08_remed(L):
    title = T('Remediations: detect, fix, report', 'Correções: detectar, corrigir, relatar', 'Correcciones: detectar, corregir, informar')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Schedule', 'Agenda', 'Programación'), T('once, hourly or daily,\nassigned to a group', 'uma vez, por hora ou\npor dia, para um grupo', 'una vez, cada hora o\ncada día, a un grupo')),
             ('blue', T('Detection script', 'Script de detecção', 'Script de detección'), T('exit 0 = fine\nexit 1 = problem found', 'exit 0 = tudo bem\nexit 1 = problema', 'exit 0 = todo bien\nexit 1 = problema')),
             ('rose', T('Remediation script', 'Script de correção', 'Script de corrección'), T('runs only after exit 1;\nfixes the problem', 'roda só após exit 1;\ncorrige o problema', 'se ejecuta solo tras exit 1;\ncorrige el problema')),
             ('green', T('Report', 'Relatório', 'Informe'), T('without issues, issue fixed,\nissue recurred, failed;\noutput of each script', 'sem problemas, corrigido,\nvoltou a ocorrer, falhou;\nsaída de cada script', 'sin problemas, corregido,\nrepetido, error;\nsalida de cada script'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 222
        b += box(x, 60, 198, 170, col, 12) + text(x + 99, 96, n[L], 14, 800, C[col][1]) + text(x + 99, 144, d[L], 11, 700, INK)
        if i < 3:
            b += arrow(x + 198, 145, x + 222, 145)
    b += box(30, 254, 860, 124, 'amber', 12) + text(W / 2, 284, T('Platform scripts vs remediations', 'Scripts de plataforma x correções', 'Scripts de plataforma frente a correcciones')[L], 13, 800, C['amber'][1])
    b += text(W / 2, 324, T('Platform script: runs once per device (or again if changed), as system or user, through the Intune Management Extension.', 'Script de plataforma: roda uma vez por dispositivo (ou de novo se mudar), como sistema ou usuário, pela Intune Management Extension.', 'Script de plataforma: se ejecuta una vez por dispositivo (o de nuevo si cambia), como sistema o usuario, mediante Intune Management Extension.')[L], 11, 700, INK)
    b += text(W / 2, 360, T('Remediation: a detect/fix pair on a schedule, with reporting; needs Windows Enterprise E3/E5 (or equivalent) licences.', 'Correção: par detectar/corrigir agendado, com relatório; exige licenças Windows Enterprise E3/E5 (ou equivalentes).', 'Corrección: par detectar/corregir programado, con informes; requiere licencias Windows Enterprise E3/E5 (o equivalentes).')[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v5-ch08-types': v5_ch08_types, 'v5-ch08-assign': v5_ch08_assign, 'v5-ch08-conflict': v5_ch08_conflict, 'v5-ch08-rbac': v5_ch08_rbac, 'v5-ch08-remed': v5_ch08_remed})


# ---------------- Chapter 9: Compliance and endpoint security ----------------
def v5_ch09_flow(L):
    title = T('From compliance policy to access decision', 'Da política de conformidade à decisão de acesso', 'De la directiva de cumplimiento a la decisión de acceso')[L]
    W, H = 920, 350; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Compliance policy', 'Política de conformidade', 'Directiva de cumplimiento'), T('rules: OS version, encryption,\npassword, Secure Boot,\nrisk score, jailbreak', 'regras: versão do sistema,\ncriptografia, senha, Inicialização\nSegura, risco, jailbreak', 'reglas: versión del sistema,\ncifrado, contraseña, arranque\nseguro, riesgo, jailbreak')),
             ('violet', T('Device evaluates', 'Dispositivo avalia', 'El dispositivo evalúa'), T('at check-in; result sent\nto Intune: Compliant,\nNot compliant, In grace', 'no check-in; resultado\nvai ao Intune: Em conformidade,\nNão conforme, Em carência', 'al sincronizar; resultado\na Intune: Conforme,\nNo conforme, En gracia')),
             ('amber', T('Entra device object', 'Objeto do dispositivo no Entra', 'Objeto de dispositivo en Entra'), T('Intune writes the\nisCompliant flag on\nthe device object', 'o Intune grava o\nindicador isCompliant\nno objeto do dispositivo', 'Intune escribe el\nindicador isCompliant\nen el objeto')),
             ('green', T('Conditional Access', 'Acesso Condicional', 'Acceso condicional'), T('"Require device to be\nmarked as compliant":\ngrant or block', '"Exigir que o dispositivo\nseja marcado em conformidade":\nconceder ou bloquear', '"Requerir que el dispositivo\nesté marcado como conforme":\nconceder o bloquear'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 222
        b += box(x, 60, 198, 150, col, 12) + text(x + 99, 96, n[L], 13, 800, C[col][1]) + text(x + 99, 144, d[L], 11, 700, INK)
        if i < 3:
            b += arrow(x + 198, 135, x + 222, 135)
    b += box(30, 230, 860, 96, 'rose', 12) + text(W / 2, 260, T('When blocked', 'Quando bloqueado', 'Si se bloquea')[L], 13, 800, C['rose'][1]) + text(W / 2, 294, T('the user sees why in the Company Portal, fixes it (update, encrypt, set a PIN), syncs, and is allowed again', 'o usuário vê o motivo no Portal da Empresa, corrige (atualiza, criptografa, define PIN), sincroniza e volta a ter acesso', 'el usuario ve el motivo en el Portal de empresa, lo corrige (actualiza, cifra, pone un PIN), sincroniza y vuelve a tener acceso')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch09_actions(L):
    title = T('Actions for noncompliance: a timeline', 'Ações para não conformidade: uma linha do tempo', 'Acciones por incumplimiento: una línea de tiempo')[L]
    W, H = 920, 360; b = text(W / 2, 30, title, 19, 700)
    b += f'<line x1="60" y1="110" x2="860" y2="110" stroke="{LINE}" stroke-width="4"/>'
    ev = [(60, 'rose', T('Day 0', 'Dia 0', 'Día 0'), T('mark noncompliant\n(or start grace)', 'marcar não conforme\n(ou iniciar carência)', 'marcar no conforme\n(o iniciar gracia)')),
          (220, 'amber', T('Day 0', 'Dia 0', 'Día 0'), T('email the user\n(message template)', 'e-mail ao usuário\n(modelo de mensagem)', 'correo al usuario\n(plantilla de mensaje)')),
          (380, 'amber', T('Day 2', 'Dia 2', 'Día 2'), T('push notification\n(Company Portal)', 'notificação push\n(Portal da Empresa)', 'notificación push\n(Portal de empresa)')),
          (540, 'violet', T('Day 3', 'Dia 3', 'Día 3'), T('grace ends: access\nblocked by CA', 'fim da carência: acesso\nbloqueado pelo AC', 'fin de la gracia: acceso\nbloqueado por AC')),
          (700, 'slate', T('Day 14', 'Dia 14', 'Día 14'), T('remote lock\n(mobile devices)', 'bloqueio remoto\n(dispositivos móveis)', 'bloqueo remoto\n(móviles)')),
          (860, 'rose', T('Day 60', 'Dia 60', 'Día 60'), T('retire the\ndevice', 'desativar o\ndispositivo', 'retirar el\ndispositivo'))]
    for x, col, d, t in ev:
        b += f'<circle cx="{x}" cy="110" r="12" fill="{C[col][0]}" stroke="{C[col][1]}" stroke-width="3"/>'
        b += text(x, 78, d[L], 13, 800, C[col][1]) + text(x, 146, t[L], 10, 700, INK)
    b += box(30, 200, 860, 140, 'blue', 12) + text(W / 2, 230, T('Tenant-wide compliance settings', 'Configurações de conformidade do locatário', 'Configuración de cumplimiento del inquilino')[L], 13, 800, C['blue'][1])
    tl = [T('Mark devices with no compliance policy assigned as: Not compliant (safer than the default, Compliant)', 'Marcar dispositivos sem política atribuída como: Não conforme (mais seguro que o padrão, Em conformidade)', 'Marcar dispositivos sin directiva asignada como: No conforme (más seguro que el valor predeterminado, Conforme)'),
          T('Compliance status validity period: devices that stop reporting become noncompliant (default 30 days)', 'Período de validade do status: dispositivos que param de relatar ficam não conformes (padrão 30 dias)', 'Periodo de validez del estado: los dispositivos que dejan de informar pasan a no conformes (30 días por defecto)'),
          T('Example schedule only: choose days that fit your users and risk', 'Agenda só de exemplo: escolha dias que sirvam aos seus usuários e riscos', 'Calendario solo de ejemplo: elija días adecuados a sus usuarios y riesgos')]
    for j, t in enumerate(tl):
        b += text(W / 2, 264 + j * 28, t[L], 11, 700, INK if j < 2 else MUTED)
    return svg(W, H, b, title)


def v5_ch09_epsec(L):
    title = T('Endpoint security policies in Intune', 'Políticas de segurança de endpoints no Intune', 'Directivas de seguridad de puntos de conexión en Intune')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Antivirus', 'Antivírus', 'Antivirus'), T('Defender AV settings,\nexclusions, tamper protection', 'configurações do Defender AV,\nexclusões, proteção contra adulteração', 'ajustes de Defender AV,\nexclusiones, protección contra alteraciones')),
             ('violet', T('Disk encryption', 'Criptografia de disco', 'Cifrado de disco'), T('BitLocker (Windows),\nFileVault (macOS); keys escrowed', 'BitLocker (Windows),\nFileVault (macOS); chaves guardadas', 'BitLocker (Windows),\nFileVault (macOS); claves custodiadas')),
             ('green', T('Firewall', 'Firewall', 'Firewall'), T('profiles and rules for\nWindows and macOS', 'perfis e regras para\nWindows e macOS', 'perfiles y reglas para\nWindows y macOS')),
             ('rose', T('Endpoint detection and response', 'Detecção e resposta (EDR)', 'Detección y respuesta (EDR)'), T('onboard devices to\nDefender for Endpoint', 'integrar dispositivos ao\nDefender for Endpoint', 'incorporar dispositivos a\nDefender for Endpoint')),
             ('amber', T('Attack surface reduction', 'Redução da superfície de ataque', 'Reducción de la superficie de ataque'), T('ASR rules, device control,\nApp Control for Business', 'regras ASR, controle de dispositivos,\nApp Control for Business', 'reglas ASR, control de dispositivos,\nApp Control for Business')),
             ('slate', T('Account protection', 'Proteção de conta', 'Protección de cuentas'), T('Windows Hello for Business,\nLAPS, Credential Guard', 'Windows Hello para Empresas,\nLAPS, Credential Guard', 'Windows Hello para empresas,\nLAPS, Credential Guard')),
             ('blue', T('Endpoint Privilege Management', 'Endpoint Privilege Management', 'Endpoint Privilege Management'), T('standard users elevate\napproved apps only', 'usuários padrão elevam\nsó apps aprovados', 'usuarios estándar elevan\nsolo apps aprobadas')),
             ('green', T('Security baselines', 'Linhas de base de segurança', 'Líneas base de seguridad'), T('Microsoft-recommended sets:\nWindows, Defender, Edge, 365', 'conjuntos recomendados:\nWindows, Defender, Edge, 365', 'conjuntos recomendados:\nWindows, Defender, Edge, 365'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 4)
        x = 30 + c * 218; y = 60 + r * 190
        b += box(x, y, 202, 170, col, 12) + text(x + 101, y + 32, n[L], 12, 800, C[col][1], wrapn=22) + text(x + 101, y + 100, d[L], 10, 700, INK)
    return svg(W, H, b, title)


def v5_ch09_mde(L):
    title = T('Intune and Microsoft Defender for Endpoint', 'Intune e Microsoft Defender for Endpoint', 'Intune y Microsoft Defender for Endpoint')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 300, 300, 'blue', 12) + text(180, 92, 'Intune', 16, 800, C['blue'][1])
    li = [T('EDR policy onboards devices', 'política EDR integra dispositivos', 'directiva EDR incorpora equipos'), T('compliance: machine risk score\nat or under Clear/Low/Medium/High', 'conformidade: risco do dispositivo\naté Limpo/Baixo/Médio/Alto', 'cumplimiento: riesgo del equipo\nhasta Limpio/Bajo/Medio/Alto'), T('security tasks from Defender\nfixed by IT (update, configure)', 'tarefas de segurança do Defender\nresolvidas pela TI', 'tareas de seguridad de Defender\nresueltas por TI')]
    for j, t in enumerate(li):
        b += text(180, 140 + j * 72, t[L], 11, 700, INK)
    b += box(590, 60, 300, 300, 'rose', 12) + text(740, 92, 'Defender for Endpoint', 16, 800, C['rose'][1])
    ri = [T('sensors detect threats\nand calculate risk', 'sensores detectam ameaças\ne calculam o risco', 'los sensores detectan amenazas\ny calculan el riesgo'), T('vulnerability management\ncreates recommendations', 'gerenciamento de vulnerabilidades\ncria recomendações', 'la gestión de vulnerabilidades\ncrea recomendaciones'), T('security settings management\nfor devices not in Intune', 'gerenciamento de configurações\nde segurança fora do Intune', 'administración de configuración\nde seguridad fuera de Intune')]
    for j, t in enumerate(ri):
        b += text(740, 140 + j * 72, t[L], 11, 700, INK)
    b += arrow(330, 140, 590, 140) + text(460, 128, T('onboarding', 'integração', 'incorporación')[L], 11, 800, MUTED)
    b += arrow(590, 220, 330, 220) + text(460, 208, T('risk level', 'nível de risco', 'nivel de riesgo')[L], 11, 800, MUTED)
    b += arrow(590, 300, 330, 300) + text(460, 288, T('security tasks', 'tarefas de segurança', 'tareas de seguridad')[L], 11, 800, MUTED)
    b += text(W / 2, 396, T('Connect both services in Endpoint security › Microsoft Defender for Endpoint, then use risk in compliance and Conditional Access.', 'Conecte os dois serviços em Segurança de endpoints › Microsoft Defender for Endpoint e use o risco na conformidade e no AC.', 'Conecte ambos servicios en Seguridad de puntos de conexión › Microsoft Defender for Endpoint y use el riesgo en cumplimiento y AC.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch09_laps(L):
    title = T('Windows LAPS with Intune and Entra ID', 'Windows LAPS com Intune e Entra ID', 'Windows LAPS con Intune y Entra ID')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('LAPS policy', 'Política de LAPS', 'Directiva de LAPS'), T('account protection:\nbackup to Entra ID,\nage, length, complexity', 'proteção de conta:\nbackup no Entra ID,\nidade, tamanho, complexidade', 'protección de cuentas:\ncopia en Entra ID,\nedad, longitud, complejidad')),
             ('violet', T('Device', 'Dispositivo', 'Dispositivo'), T('sets a unique random\npassword for the local\nadmin account', 'define uma senha aleatória\núnica para a conta de\nadministrador local', 'pone una contraseña aleatoria\núnica a la cuenta de\nadministrador local')),
             ('green', T('Entra ID', 'Entra ID', 'Entra ID'), T('stores the password\nwith the device object\n(encrypted)', 'guarda a senha com o\nobjeto do dispositivo\n(criptografada)', 'guarda la contraseña con\nel objeto de dispositivo\n(cifrada)')),
             ('amber', T('Admin', 'Administrador', 'Administrador'), T('with permission: view\nor rotate; every read\nis audited', 'com permissão: ver\nou girar; cada leitura\né auditada', 'con permiso: ver\no rotar; cada lectura\nse audita'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 222
        b += box(x, 60, 198, 180, col, 12) + text(x + 99, 96, n[L], 14, 800, C[col][1]) + text(x + 99, 144, d[L], 11, 700, INK)
        if i < 3:
            b += arrow(x + 198, 150, x + 222, 150)
    b += box(30, 266, 860, 104, 'rose', 12) + text(W / 2, 296, T('After the password is used', 'Depois que a senha é usada', 'Después de usar la contraseña')[L], 13, 800, C['rose'][1]) + text(W / 2, 332, T('post-authentication actions: reset the password and sign out (or restart) after a grace period, so a shared password never stays valid', 'ações pós-autenticação: redefinir a senha e sair (ou reiniciar) após uma carência, para que uma senha compartilhada não continue válida', 'acciones posautenticación: restablecer la contraseña y cerrar sesión (o reiniciar) tras un periodo de gracia, para que una contraseña compartida no siga válida')[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v5-ch09-flow': v5_ch09_flow, 'v5-ch09-actions': v5_ch09_actions, 'v5-ch09-epsec': v5_ch09_epsec, 'v5-ch09-mde': v5_ch09_mde, 'v5-ch09-laps': v5_ch09_laps})


# ---------------- Chapter 10: Updates ----------------
def v5_ch10_types(L):
    title = T('Kinds of Windows updates', 'Tipos de atualização do Windows', 'Tipos de actualizaciones de Windows')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', T('Quality update (B release)', 'Atualização de qualidade (versão B)', 'Actualización de calidad (versión B)'), T('monthly, second Tuesday ("Patch Tuesday"); cumulative security and fixes', 'mensal, segunda terça-feira ("Patch Tuesday"); cumulativa, segurança e correções', 'mensual, segundo martes ("Patch Tuesday"); acumulativa, seguridad y correcciones')),
            ('amber', T('Optional preview', 'Prévia opcional', 'Versión preliminar opcional'), T('later in the month; non-security fixes and new features to test early', 'mais tarde no mês; correções sem segurança e recursos novos para testar', 'más tarde en el mes; correcciones sin seguridad y funciones nuevas para probar')),
            ('violet', T('Out-of-band', 'Fora de banda', 'Fuera de banda'), T('any day, for urgent fixes; often expedited', 'qualquer dia, para correções urgentes; muitas vezes aceleradas', 'cualquier día, para correcciones urgentes; a menudo aceleradas')),
            ('blue', T('Feature update', 'Atualização de recursos', 'Actualización de características'), T('yearly, second half (26H2); new version and new support clock', 'anual, segundo semestre (26H2); nova versão e novo prazo de suporte', 'anual, segundo semestre (26H2); nueva versión y nuevo plazo de soporte')),
            ('green', T('Drivers and firmware', 'Drivers e firmware', 'Controladores y firmware'), T('from OEMs through Windows Update; approve automatically or manually', 'dos OEMs pelo Windows Update; aprovação automática ou manual', 'de los OEM mediante Windows Update; aprobación automática o manual')),
            ('slate', T('Defender intelligence', 'Inteligência do Defender', 'Inteligencia de Defender'), T('several times a day; keeps antivirus detections current', 'várias vezes ao dia; mantém as detecções do antivírus atuais', 'varias veces al día; mantiene al día las detecciones del antivirus'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 60
        b += box(30, y, 860, 52, col, 8) + text(46, y + 22, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 42, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v5_ch10_rings(L):
    title = T('Deployment rings: let a few devices find problems first', 'Anéis de implantação: poucos dispositivos acham os problemas antes', 'Anillos de implementación: pocos dispositivos encuentran antes los problemas')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rings = [('rose', 'Test', T('IT lab devices', 'dispositivos de laboratório', 'equipos de laboratorio'), '0', '1%'), ('amber', 'Ring 1', T('IT staff and\nvolunteers', 'TI e\nvoluntários', 'TI y\nvoluntarios'), '1', '5%'),
             ('violet', 'Ring 2', T('a sample of\nevery team', 'amostra de\ncada equipe', 'muestra de\ncada equipo'), '5', '20%'), ('blue', 'Ring 3', T('most users', 'a maioria\ndos usuários', 'la mayoría\nde usuarios'), '9', '70%'), ('slate', 'Last', T('critical or\nfragile devices', 'dispositivos críticos\nou frágeis', 'equipos críticos\no frágiles'), '14', '4%')]
    for i, (col, n, who, d, pct) in enumerate(rings):
        x = 30 + i * 176
        b += box(x, 60, 160, 210, col, 12) + text(x + 80, 92, n, 15, 800, C[col][1]) + text(x + 80, 128, who[L], 11, 700, INK)
        b += text(x + 80, 196, T('deferral', 'adiamento', 'aplazamiento')[L], 10, 700, MUTED) + text(x + 80, 222, d + (T(' day', ' dia', ' día') if d == '1' else T(' days', ' dias', ' días'))[L], 15, 800, INK) + text(x + 80, 254, pct + T(' of devices', ' dos dispositivos', ' de equipos')[L], 10, 700, MUTED)
        if i < 4:
            b += arrow(x + 160, 165, x + 176, 165)
    b += box(30, 292, 860, 100, 'green', 12) + text(W / 2, 320, T('When something breaks', 'Quando algo quebra', 'Cuando algo se rompe')[L], 13, 800, C['green'][1])
    b += text(W / 2, 350, T('pause the ring (up to 35 days) so later rings stop; uninstall the update from affected rings; resume when fixed', 'pause o anel (até 35 dias) para os anéis seguintes pararem; desinstale a atualização nos anéis afetados; retome quando corrigir', 'pause el anillo (hasta 35 días) para que se detengan los siguientes; desinstale la actualización en los anillos afectados; reanude al corregir')[L], 11, 700, INK)
    b += text(W / 2, 374, T('Example values: choose your own deferrals and deadlines', 'Valores de exemplo: escolha os seus adiamentos e prazos', 'Valores de ejemplo: elija sus propios aplazamientos y plazos')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch10_hotpatch(L):
    title = T('A hotpatch year', 'Um ano de hotpatch', 'Un año de hotpatch')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    months = T('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec', 'jan fev mar abr mai jun jul ago set out nov dez', 'ene feb mar abr may jun jul ago sep oct nov dic')[L].split()
    for i, m in enumerate(months):
        base = i % 3 == 0
        col = 'amber' if base else 'green'
        x = 30 + i * 72
        b += box(x, 60, 64, 110, col, 10) + text(x + 32, 92, m, 13, 800, C[col][1]) + text(x + 32, 128, T('baseline', 'base', 'base')[L] if base else 'hotpatch', 10, 800, INK) + text(x + 32, 150, T('restart', 'reinicia', 'reinicia')[L] if base else T('no restart', 'sem reiniciar', 'sin reiniciar')[L], 9, 700, MUTED)
    b += box(30, 196, 860, 176, 'blue', 12) + text(W / 2, 226, T('Requirements and behaviour', 'Requisitos e comportamento', 'Requisitos y comportamiento')[L], 13, 800, C['blue'][1])
    req = [T('Windows 11 Enterprise 24H2 or later; Windows Enterprise E3/E5 (or equivalent) licence', 'Windows 11 Enterprise 24H2 ou posterior; licença Windows Enterprise E3/E5 (ou equivalente)', 'Windows 11 Enterprise 24H2 o posterior; licencia Windows Enterprise E3/E5 (o equivalente)'),
           T('virtualization-based security (VBS) on; managed with Intune quality update policies (Autopatch)', 'segurança baseada em virtualização (VBS) ligada; gerenciado por políticas de qualidade do Intune (Autopatch)', 'seguridad basada en virtualización (VBS) activada; administrado con directivas de calidad de Intune (Autopatch)'),
           T('on by default since May 2026 for eligible devices not in a quality update policy', 'ligado por padrão desde maio de 2026 para dispositivos elegíveis fora de uma política de qualidade', 'activado por defecto desde mayo de 2026 para equipos aptos sin directiva de calidad'),
           T('protection applies at once; the restart waits for the next baseline month', 'a proteção vale na hora; o reinício espera o próximo mês de base', 'la protección se aplica al instante; el reinicio espera al siguiente mes base')]
    for j, r in enumerate(req):
        b += text(W / 2, 262 + j * 28, '• ' + r[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch10_do(L):
    title = T('Delivery Optimization: download once, share locally', 'Otimização de Entrega: baixe uma vez, compartilhe localmente', 'Optimización de distribución: descargar una vez, compartir en local')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(340, 56, 240, 64, 'slate', 12) + text(460, 94, T('Microsoft cloud (CDN)', 'Nuvem da Microsoft (CDN)', 'Nube de Microsoft (CDN)')[L], 13, 800, INK)
    b += box(340, 156, 240, 64, 'violet', 12) + text(460, 186, 'Connected Cache', 13, 800, C['violet'][1]) + text(460, 206, T('on-site cache server (optional)', 'servidor de cache local (opcional)', 'servidor de caché local (opcional)')[L], 10, 700, INK)
    b += arrow(460, 120, 460, 156)
    for i in range(4):
        x = 110 + i * 190
        b += box(x, 262, 130, 60, 'blue', 10) + text(x + 65, 298, 'PC', 13, 800, C['blue'][1])
        b += arrow(460, 220, x + 65, 262)
    for i in range(3):
        x = 110 + i * 190
        b += f'<line x1="{x + 130}" y1="292" x2="{x + 190}" y2="292" stroke="{C["green"][1]}" stroke-width="3" stroke-dasharray="6 4"/>'
    b += text(W / 2, 346, T('peers on the same network (or group) share pieces of the update', 'pares na mesma rede (ou grupo) compartilham pedaços da atualização', 'los equipos de la misma red (o grupo) comparten trozos de la actualización')[L], 11, 700, C['green'][1])
    b += text(W / 2, 384, T('Download modes: 0 HTTP only · 1 LAN · 2 Group (group ID) · 3 Internet · 99 Simple', 'Modos de download: 0 só HTTP · 1 LAN · 2 Grupo (ID de grupo) · 3 Internet · 99 Simples', 'Modos de descarga: 0 solo HTTP · 1 LAN · 2 Grupo (ID de grupo) · 3 Internet · 99 Simple')[L], 11, 800, INK)
    b += text(W / 2, 410, T('Also: bandwidth limits, cache size and age, minimum RAM and disk for peering', 'Também: limites de banda, tamanho e idade do cache, RAM e disco mínimos', 'También: límites de ancho de banda, tamaño y edad de la caché, RAM y disco mínimos')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch10_platforms(L):
    title = T('Updates beyond Windows', 'Atualizações além do Windows', 'Actualizaciones más allá de Windows')[L]
    W, H = 920, 320; b = text(W / 2, 30, title, 19, 700)
    cols = [('slate', 'Apple', T('declarative software update\n(only option from OS 27)\n\ntarget version and\nenforcement date/time,\nor "enforce latest" with a delay\n\ndeferrals and notifications\nin Software Update Settings', 'atualização declarativa\n(única opção a partir do OS 27)\n\nversão de destino e\ndata/hora de aplicação,\nou "aplicar a mais recente" com atraso\n\nadiamentos e notificações\nnas Configurações de Atualização', 'actualización declarativa\n(única opción desde OS 27)\n\nversión de destino y\nfecha/hora de aplicación,\no "aplicar la última" con retraso\n\naplazamientos y avisos\nen Ajustes de actualización')),
            ('green', 'Android', T('system update policy\n(fully managed, dedicated,\ncorporate work profile)\n\nautomatic, postpone,\nor a maintenance window\n\nfreeze periods (up to 90 days);\nvendor FOTA for Samsung, Zebra', 'política de atualização\n(totalmente gerenciado, dedicado,\nperfil de trabalho corporativo)\n\nautomática, adiar\nou janela de manutenção\n\nperíodos de congelamento (até 90 dias);\nFOTA do fabricante: Samsung, Zebra', 'directiva de actualización\n(totalmente administrado, dedicado,\nperfil de trabajo corporativo)\n\nautomática, posponer\no ventana de mantenimiento\n\nperiodos de congelación (hasta 90 días);\nFOTA del fabricante: Samsung, Zebra')),
            ('blue', T('Microsoft apps', 'Apps da Microsoft', 'Apps de Microsoft'), T('Microsoft 365 Apps channels:\nCurrent, Monthly Enterprise,\nSemi-Annual Enterprise\n\nEdge: automatic updates,\noptional target version\n\nStore apps: updated\nby the Store or Intune', 'canais do Microsoft 365 Apps:\nAtual, Empresarial Mensal,\nEmpresarial Semestral\n\nEdge: atualização automática,\nversão de destino opcional\n\napps da Store: atualizados\npela Store ou pelo Intune', 'canales de Microsoft 365 Apps:\nActual, Empresarial mensual,\nEmpresarial semestral\n\nEdge: actualización automática,\nversión de destino opcional\n\napps de Store: actualizadas\npor la Store o Intune'))]
    for i, (col, n, d) in enumerate(cols):
        x = 30 + i * 296
        b += box(x, 60, 268, 240, col, 12) + text(x + 134, 94, n if isinstance(n, str) else n[L], 16, 800, C[col][1]) + text(x + 134, 134, d[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v5-ch10-types': v5_ch10_types, 'v5-ch10-rings': v5_ch10_rings, 'v5-ch10-hotpatch': v5_ch10_hotpatch, 'v5-ch10-do': v5_ch10_do, 'v5-ch10-platforms': v5_ch10_platforms})


# ---------------- Chapter 11: Apps ----------------
def v5_ch11_types(L):
    title = T('App types Intune can deliver', 'Tipos de app que o Intune entrega', 'Tipos de apps que entrega Intune')[L]
    W, H = 920, 290; b = text(W / 2, 30, title, 19, 700)
    cols = [('blue', 'Windows', T('Microsoft Store (WinGet)\nWin32 (.intunewin)\nMSI and MSIX (line-of-business)\nMicrosoft 365 Apps, Edge\nEnterprise App Catalog\nweb links', 'Microsoft Store (WinGet)\nWin32 (.intunewin)\nMSI e MSIX (linha de negócios)\nMicrosoft 365 Apps, Edge\nEnterprise App Catalog\nlinks da web', 'Microsoft Store (WinGet)\nWin32 (.intunewin)\nMSI y MSIX (línea de negocio)\nMicrosoft 365 Apps, Edge\nEnterprise App Catalog\nvínculos web')),
            ('slate', 'iOS/iPadOS', T('App Store apps\nVolume Purchase (Apple Business)\nline-of-business (.ipa)\nweb clips\nbuilt-in apps', 'apps da App Store\ncompra por volume (Apple Business)\nlinha de negócios (.ipa)\nweb clips\napps internos', 'apps de App Store\ncompras por volumen (Apple Business)\nlínea de negocio (.ipa)\nclips web\napps integradas')),
            ('violet', 'macOS', T('Volume Purchase apps\nPKG and DMG\nMicrosoft 365 Apps, Edge,\nDefender for Endpoint\nshell scripts', 'apps de compra por volume\nPKG e DMG\nMicrosoft 365 Apps, Edge,\nDefender for Endpoint\nscripts de shell', 'apps de compras por volumen\nPKG y DMG\nMicrosoft 365 Apps, Edge,\nDefender for Endpoint\nscripts de shell')),
            ('green', 'Android', T('managed Google Play:\npublic, private and\nweb apps\nline-of-business (APK)\nsystem apps (dedicated)', 'Google Play gerenciado:\napps públicos, privados\ne da web\nlinha de negócios (APK)\napps do sistema (dedicados)', 'Google Play administrado:\napps públicas, privadas\ny web\nlínea de negocio (APK)\napps del sistema (dedicados)'))]
    for i, (col, n, d) in enumerate(cols):
        x = 30 + i * 218
        b += box(x, 60, 202, 200, col, 12) + text(x + 101, 94, n, 16, 800, C[col][1]) + text(x + 101, 140, d[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch11_win32(L):
    title = T('The life of a Win32 app in Intune', 'A vida de um app Win32 no Intune', 'La vida de una app Win32 en Intune')[L]
    W, H = 920, 390; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Package', 'Empacotar', 'Empaquetar'), T('IntuneWinAppUtil wraps the\ninstaller into .intunewin', 'o IntuneWinAppUtil empacota\no instalador em .intunewin', 'IntuneWinAppUtil empaqueta\nel instalador en .intunewin')),
             ('blue', T('Program', 'Programa', 'Programa'), T('install and uninstall\ncommands, system or user,\nreturn codes', 'comandos de instalar e\ndesinstalar, sistema ou\nusuário, códigos de retorno', 'comandos de instalar y\ndesinstalar, sistema o\nusuario, códigos de retorno')),
             ('violet', T('Requirements', 'Requisitos', 'Requisitos'), T('OS version, architecture,\ndisk, RAM, or a\nscript or registry check', 'versão do sistema, arquitetura,\ndisco, RAM, ou uma\nverificação por script ou registro', 'versión del sistema, arquitectura,\ndisco, RAM, o una\ncomprobación por script o registro')),
             ('rose', T('Detection', 'Detecção', 'Detección'), T('MSI product code, file or\nfolder, registry value,\nor custom script', 'código de produto MSI, arquivo\nou pasta, valor do registro,\nou script personalizado', 'código de producto MSI, archivo\no carpeta, valor del registro,\no script personalizado')),
             ('amber', T('Relationships', 'Relações', 'Relaciones'), T('dependencies install first;\nsupersedence updates or\nreplaces older apps', 'dependências instalam antes;\na substituição atualiza\nou troca apps antigos', 'las dependencias se instalan\nantes; el reemplazo actualiza\no sustituye apps antiguas')),
             ('green', T('Assign and run', 'Atribuir e executar', 'Asignar y ejecutar'), T('Intune Management Extension\ninstalls, detects, reports;\nlogs on the device', 'a Intune Management Extension\ninstala, detecta e relata;\nlogs no dispositivo', 'Intune Management Extension\ninstala, detecta e informa;\nregistros en el dispositivo'))]
    for i, (col, n, d) in enumerate(steps):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = 60 + r * 156
        b += box(x, y, 268, 130, col, 12) + text(x + 134, y + 34, n[L], 14, 800, C[col][1]) + text(x + 134, y + 72, d[L], 11, 700, INK)
        if c < 2:
            b += arrow(x + 268, y + 65, x + 296, y + 65)
    b += arrow(30 + 2 * 296 + 134, 190, 30 + 134, 216)
    b += text(W / 2, 378, T('If detection is wrong, Intune reinstalls forever or reports failure for an app that works.', 'Se a detecção estiver errada, o Intune reinstala sem parar ou informa falha de um app que funciona.', 'Si la detección es errónea, Intune reinstala sin fin o informa de un fallo en una app que funciona.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch11_intent(L):
    title = T('Assignment intents', 'Intenções de atribuição', 'Intenciones de asignación')[L]
    W, H = 920, 280; b = text(W / 2, 30, title, 19, 700)
    items = [('rose', T('Required', 'Obrigatório', 'Requerido'), T('installed automatically;\nreinstalled if removed', 'instalado automaticamente;\nreinstalado se removido', 'se instala automáticamente;\nse reinstala si se quita')),
             ('blue', T('Available for enrolled devices', 'Disponível para dispositivos registrados', 'Disponible para dispositivos inscritos'), T('users install it from\nthe Company Portal', 'o usuário instala pelo\nPortal da Empresa', 'el usuario la instala desde\nel Portal de empresa')),
             ('green', T('Available with or without enrollment', 'Disponível com ou sem registro', 'Disponible con o sin inscripción'), T('for app protection on\npersonal devices (MAM)', 'para proteção de apps em\ndispositivos pessoais (MAM)', 'para protección de apps en\ndispositivos personales (MAM)')),
             ('slate', T('Uninstall', 'Desinstalar', 'Desinstalar'), T('removed from devices\nin the group', 'removido dos dispositivos\ndo grupo', 'se quita de los dispositivos\ndel grupo'))]
    for i, (col, n, d) in enumerate(items):
        x = 30 + i * 218
        b += box(x, 60, 202, 170, col, 12) + text(x + 101, 96, n[L], 13, 800, C[col][1], wrapn=20) + text(x + 101, 160, d[L], 11, 700, INK)
    b += text(W / 2, 262, T('In conflicts, Required wins over Uninstall and Available; Uninstall wins over Available. Avoid conflicts.', 'Em conflitos, Obrigatório vence Desinstalar e Disponível; Desinstalar vence Disponível. Evite conflitos.', 'En conflictos, Requerido gana a Desinstalar y Disponible; Desinstalar gana a Disponible. Evite conflictos.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch11_mam(L):
    title = T('App protection: a boundary around work data', 'Proteção de apps: um limite em volta dos dados de trabalho', 'Protección de apps: un límite alrededor de los datos de trabajo')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 460, 320, 'blue', 14) + text(260, 90, T('Policy-managed apps (work data)', 'Apps gerenciados por política (dados de trabalho)', 'Apps administradas por directiva (datos de trabajo)')[L], 13, 800, C['blue'][1])
    for i, a in enumerate(['Outlook', 'Teams', 'Word', 'Edge', 'OneDrive', 'Excel']):
        r, c = divmod(i, 3)
        x = 60 + c * 140; y = 116 + r * 80
        b += box(x, y, 120, 56, 'slate', 8) + text(x + 60, y + 34, a, 12, 800, INK)
    b += text(260, 300, T('copy, paste and "open in" allowed\ninside the boundary; data encrypted;\nPIN or biometrics to open', 'copiar, colar e "abrir em" permitidos\ndentro do limite; dados criptografados;\nPIN ou biometria para abrir', 'copiar, pegar y "abrir en" permitidos\ndentro del límite; datos cifrados;\nPIN o biometría para abrir')[L], 11, 700, INK)
    b += box(560, 60, 330, 150, 'rose', 14) + text(725, 90, T('Personal apps', 'Apps pessoais', 'Apps personales')[L], 13, 800, C['rose'][1]) + text(725, 132, T('personal email, social,\nchat, photo gallery', 'e-mail pessoal, redes sociais,\nchat, galeria de fotos', 'correo personal, redes sociales,\nchat, galería de fotos')[L], 11, 700, INK)
    b += arrow(490, 150, 560, 150) + text(525, 136, '✕', 18, 800, C['rose'][1])
    b += box(560, 230, 330, 150, 'amber', 14) + text(725, 260, T('If the rules fail', 'Se as regras falham', 'Si fallan las reglas')[L], 13, 800, C['amber'][1]) + text(725, 300, T('conditional launch: warn, block\naccess or wipe work data\n(jailbreak, old OS, offline too long)', 'inicialização condicional: avisar,\nbloquear ou apagar os dados de trabalho\n(jailbreak, sistema antigo, offline demais)', 'inicio condicional: avisar, bloquear\no borrar los datos de trabajo\n(jailbreak, sistema antiguo, sin conexión)')[L], 11, 700, INK)
    b += text(W / 2, 406, T('Works on enrolled and personal devices; a selective wipe removes only work data.', 'Funciona em dispositivos registrados e pessoais; o apagamento seletivo remove só os dados de trabalho.', 'Funciona en dispositivos inscritos y personales; el borrado selectivo quita solo los datos de trabajo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch11_levels(L):
    title = T('The app protection data protection framework', 'O framework de proteção de dados das políticas de apps', 'El marco de protección de datos de las directivas de apps')[L]
    W, H = 920, 290; b = text(W / 2, 30, title, 19, 700)
    lv = [('green', T('Level 1: basic', 'Nível 1: básico', 'Nivel 1: básico'), T('PIN for access, encrypted\nwork data, selective wipe,\nminimum OS and app\nversions; minimal friction', 'PIN de acesso, dados de\ntrabalho criptografados,\napagamento seletivo, versões\nmínimas; pouco atrito', 'PIN de acceso, datos de\ntrabajo cifrados, borrado\nselectivo, versiones\nmínimas; poca fricción')),
          ('blue', T('Level 2: enhanced', 'Nível 2: avançado', 'Nivel 2: mejorado'), T('level 1 plus: no data\ntransfer to personal apps,\nno backup, restricted\ncut/copy/paste', 'nível 1 mais: sem\ntransferência para apps pessoais,\nsem backup, copiar/colar\nrestrito', 'nivel 1 más: sin\ntransferencia a apps personales,\nsin copia de seguridad,\ncopiar/pegar restringido')),
          ('rose', T('Level 3: high', 'Nível 3: alto', 'Nivel 3: alto'), T('level 2 plus: stronger PIN,\nno printing, device threat\nlevel, shorter offline\nperiods, newer OS', 'nível 2 mais: PIN mais forte,\nsem impressão, nível de ameaça\ndo dispositivo, offline mais\ncurto, sistema mais novo', 'nivel 2 más: PIN más fuerte,\nsin impresión, nivel de amenaza\ndel dispositivo, menos tiempo\nsin conexión, sistema más nuevo'))]
    for i, (col, n, d) in enumerate(lv):
        x = 30 + i * 296
        b += box(x, 60, 268, 180, col, 12) + text(x + 134, 94, n[L], 14, 800, C[col][1]) + text(x + 134, 150, d[L], 11, 700, INK)
        if i < 2:
            b += arrow(x + 268, 150, x + 296, 150)
    b += text(W / 2, 272, T('Start with level 2 for most users; use level 3 for people who handle the most sensitive data.', 'Comece com o nível 2 para a maioria; use o nível 3 para quem lida com os dados mais sensíveis.', 'Empiece con el nivel 2 para la mayoría; use el nivel 3 para quien maneja los datos más sensibles.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch11-types': v5_ch11_types, 'v5-ch11-win32': v5_ch11_win32, 'v5-ch11-intent': v5_ch11_intent, 'v5-ch11-mam': v5_ch11_mam, 'v5-ch11-levels': v5_ch11_levels})


# ---------------- Chapter 12: Apple platforms ----------------
def v5_ch12_stack(L):
    title = T('How organisations manage Apple devices', 'Como as organizações gerenciam dispositivos Apple', 'Cómo administran las organizaciones los dispositivos Apple')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    nodes = [('slate', 'Apple Business', T('device assignment,\napps and books,\nManaged Apple Accounts', 'atribuição de dispositivos,\napps e livros,\nContas Apple Gerenciadas', 'asignación de dispositivos,\napps y libros,\ncuentas de Apple administradas'), 30),
             ('blue', T('MDM service (Intune)', 'Serviço MDM (Intune)', 'Servicio MDM (Intune)'), T('enrollment, declarations,\nprofiles, commands,\ninventory', 'registro, declarações,\nperfis, comandos,\ninventário', 'inscripción, declaraciones,\nperfiles, órdenes,\ninventario'), 330),
             ('green', T('iPhone, iPad, Mac', 'iPhone, iPad, Mac', 'iPhone, iPad, Mac'), T('apply settings, report\nstatus (DDM), ask for\nupdates and apps', 'aplicam configurações,\nrelatam status (DDM), pedem\natualizações e apps', 'aplican ajustes, informan\nestado (DDM), piden\nactualizaciones y apps'), 630)]
    for col, n, d, x in nodes:
        b += box(x, 60, 260, 170, col, 12) + text(x + 130, 94, n if isinstance(n, str) else n[L], 14, 800, C[col][1]) + text(x + 130, 142, d[L], 11, 700, INK)
    b += arrow(290, 145, 330, 145) + arrow(590, 145, 630, 145)
    b += box(330, 270, 260, 110, 'amber', 12) + text(460, 302, 'APNs', 14, 800, C['amber'][1]) + text(460, 340, T('push notification\ntells the device to check in', 'notificação push manda\no dispositivo fazer check-in', 'la notificación push pide\nal dispositivo que sincronice')[L], 11, 700, INK)
    b += arrow(460, 270, 460, 230) + arrow(590, 325, 700, 230)
    b += box(30, 270, 260, 110, 'violet', 12) + text(160, 302, 'Microsoft Entra ID', 14, 800, C['violet'][1]) + text(160, 340, T('federated sign-in for\nManaged Apple Accounts', 'entrada federada para\nContas Apple Gerenciadas', 'inicio de sesión federado para\ncuentas de Apple administradas')[L], 11, 700, INK)
    b += arrow(160, 270, 160, 230)
    return svg(W, H, b, title)


def v5_ch12_boot(L):
    title = T('Secure boot on a Mac with Apple silicon', 'Inicialização segura num Mac com Apple silicon', 'Arranque seguro en un Mac con Apple silicon')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', 'Boot ROM', T('immutable code in the\nchip; the root of trust', 'código imutável no chip;\na raiz da confiança', 'código inmutable en el\nchip; la raíz de confianza')),
             ('violet', 'LLB / iBoot', T('verified by the Boot ROM;\nchecks the next stage', 'verificado pela Boot ROM;\nconfere a próxima etapa', 'verificado por la Boot ROM;\ncomprueba la siguiente fase')),
             ('blue', T('Kernel and SSV', 'Kernel e SSV', 'Kernel y SSV'), T('signed kernel; sealed,\nread-only system volume', 'kernel assinado; volume de\nsistema selado, só leitura', 'kernel firmado; volumen de\nsistema sellado, solo lectura')),
             ('green', 'macOS', T('user space starts;\nGatekeeper, SIP, TCC', 'o espaço do usuário inicia;\nGatekeeper, SIP, TCC', 'arranca el espacio de usuario;\nGatekeeper, SIP, TCC'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 222
        b += box(x, 60, 198, 140, col, 12) + text(x + 99, 94, n if isinstance(n, str) else n[L], 14, 800, C[col][1]) + text(x + 99, 138, d[L], 11, 700, INK)
        if i < 3:
            b += arrow(x + 198, 130, x + 222, 130)
    b += box(30, 226, 860, 146, 'amber', 12) + text(W / 2, 256, T('Startup Security Utility (in recoveryOS), per operating system', 'Utilitário de Segurança de Inicialização (no recoveryOS), por sistema', 'Utilidad de Seguridad de Arranque (en recoveryOS), por sistema')[L], 13, 800, C['amber'][1])
    lv = [T('Full Security: only the current, Apple-signed macOS (the default)', 'Segurança Total: só o macOS atual assinado pela Apple (o padrão)', 'Seguridad completa: solo el macOS actual firmado por Apple (predeterminado)'),
          T('Reduced Security: older signed macOS versions and approved kernel extensions', 'Segurança Reduzida: versões antigas assinadas e extensões de kernel aprovadas', 'Seguridad reducida: versiones firmadas anteriores y extensiones de kernel aprobadas'),
          T('Permissive Security: unsigned or custom kernels (development only)', 'Segurança Permissiva: kernels não assinados ou próprios (só desenvolvimento)', 'Seguridad permisiva: kernels no firmados o propios (solo desarrollo)')]
    for j, t in enumerate(lv):
        b += text(W / 2, 290 + j * 28, t[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch12_volumes(L):
    title = T('A Mac startup disk: one APFS container, several volumes', 'O disco de inicialização do Mac: um contêiner APFS, vários volumes', 'El disco de arranque del Mac: un contenedor APFS, varios volúmenes')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 56, 860, 260, 'slate', 14) + text(W / 2, 84, T('APFS container (space shared by all volumes)', 'Contêiner APFS (espaço compartilhado por todos os volumes)', 'Contenedor APFS (espacio compartido por todos los volúmenes)')[L], 13, 800, INK)
    b += box(56, 104, 520, 190, 'blue', 12) + text(316, 130, T('Volume group (what users see as "Macintosh HD")', 'Grupo de volumes (o que o usuário vê como "Macintosh HD")', 'Grupo de volúmenes (lo que el usuario ve como "Macintosh HD")')[L], 12, 800, C['blue'][1])
    b += box(76, 150, 230, 126, 'violet', 10) + text(191, 180, T('System', 'Sistema', 'Sistema')[L], 13, 800, C['violet'][1]) + text(191, 222, T('read-only, cryptographically\nsealed snapshot of macOS\n(signed system volume)', 'só leitura, instantâneo do\nmacOS selado com criptografia\n(volume de sistema assinado)', 'solo lectura, instantánea de\nmacOS sellada con criptografía\n(volumen de sistema firmado)')[L], 10, 700, INK)
    b += box(326, 150, 230, 126, 'green', 10) + text(441, 180, T('Data', 'Dados', 'Datos')[L], 13, 800, C['green'][1]) + text(441, 222, T('users, apps, settings;\njoined to System by\nfirmlinks; FileVault encrypts', 'usuários, apps, configurações;\nligado ao Sistema por\nfirmlinks; o FileVault criptografa', 'usuarios, apps, ajustes;\nunido a Sistema mediante\nfirmlinks; FileVault cifra')[L], 10, 700, INK)
    for j, (n, d) in enumerate([('Preboot', T('boot files, FileVault unlock', 'arquivos de boot, desbloqueio', 'archivos de arranque, desbloqueo')), ('Recovery', 'recoveryOS'), ('VM', T('swap and sleep image', 'swap e imagem de repouso', 'intercambio e imagen de reposo'))]):
        y = 104 + j * 66
        b += box(600, y, 270, 56, 'amber', 10) + text(616, y + 24, n, 12, 800, C['amber'][1], anchor='start') + text(616, y + 44, d if isinstance(d, str) else d[L], 10, 700, INK, anchor='start')
    b += text(W / 2, 346, T('An update installs a new sealed snapshot; if anything changes the system, the seal fails and the Mac won\'t boot from it.', 'Uma atualização instala um novo instantâneo selado; se algo alterar o sistema, o selo falha e o Mac não inicia por ele.', 'Una actualización instala una nueva instantánea sellada; si algo altera el sistema, el sello falla y el Mac no arranca desde ella.')[L], 11, 700, MUTED)
    b += text(W / 2, 372, T('Users and apps write only to Data; they never need to change System.', 'Usuários e apps só gravam em Dados; nunca precisam mudar o Sistema.', 'Usuarios y apps solo escriben en Datos; nunca necesitan cambiar Sistema.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch12_layers(L):
    title = T('Layers of protection in macOS and iOS', 'Camadas de proteção no macOS e no iOS', 'Capas de protección en macOS e iOS')[L]
    W, H = 920, 370; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', 'Gatekeeper', T('apps must be from the App\nStore or signed and notarized', 'apps da App Store ou\nassinados e notarizados', 'apps de App Store o\nfirmadas y notarizadas')),
             ('violet', 'XProtect', T('built-in malware detection\nand removal, updated silently', 'detecção e remoção de malware\ninterna, atualizada em silêncio', 'detección y eliminación de malware\nintegrada, actualizada en silencio')),
             ('rose', 'SIP', T('System Integrity Protection:\neven root can\'t change system files', 'Proteção da Integridade do Sistema:\nnem o root altera arquivos do sistema', 'Protección de la Integridad del Sistema:\nni root cambia archivos del sistema')),
             ('amber', T('Privacy (TCC)', 'Privacidade (TCC)', 'Privacidad (TCC)'), T('user or MDM consent for\ncamera, files, screen, contacts', 'consentimento do usuário ou MDM\npara câmera, arquivos, tela, contatos', 'consentimiento del usuario o MDM\npara cámara, archivos, pantalla, contactos')),
             ('green', T('Sandbox', 'Sandbox', 'Sandbox'), T('each app in its own container;\nrequired on iOS and App Store', 'cada app no seu contêiner;\nobrigatório no iOS e na App Store', 'cada app en su contenedor;\nobligatorio en iOS y App Store')),
             ('slate', T('Data Protection / FileVault', 'Proteção de Dados / FileVault', 'Protección de datos / FileVault'), T('everything encrypted with keys\nin the Secure Enclave', 'tudo criptografado com chaves\nno Secure Enclave', 'todo cifrado con claves\nen el Secure Enclave')),
             ('blue', T('Activation Lock', 'Bloqueio de Ativação', 'Bloqueo de activación'), T('ties a lost device to its\nApple Account; MDM bypass', 'liga um dispositivo perdido à\nConta Apple; desvio pelo MDM', 'vincula un dispositivo perdido a\nsu cuenta de Apple; omisión MDM')),
             ('rose', T('Lockdown Mode', 'Modo de Bloqueio', 'Modo de aislamiento'), T('extreme protection for people\nat risk of targeted attacks', 'proteção extrema para pessoas\nem risco de ataques direcionados', 'protección extrema para personas\nen riesgo de ataques dirigidos'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 4)
        x = 30 + c * 218; y = 60 + r * 150
        b += box(x, y, 202, 134, col, 12) + text(x + 101, y + 32, n if isinstance(n, str) else n[L], 12, 800, C[col][1], wrapn=22) + text(x + 101, y + 84, d[L], 10, 700, INK)
    return svg(W, H, b, title)


def v5_ch12_accounts(L):
    title = T('Accounts on Apple devices', 'Contas nos dispositivos Apple', 'Cuentas en los dispositivos Apple')[L]
    W, H = 920, 350; b = text(W / 2, 30, title, 19, 700)
    cols = [('slate', T('Local Mac accounts', 'Contas locais do Mac', 'Cuentas locales del Mac'), T('administrator: installs apps,\nchanges settings\n\nstandard: everyday use\n(recommended)\n\nsharing only: file sharing,\nno login\n\nguest: temporary,\nerased at logout', 'administrador: instala apps,\nmuda configurações\n\npadrão: uso diário\n(recomendado)\n\nsó compartilhamento: arquivos,\nsem login\n\nconvidado: temporário,\napagado ao sair', 'administrador: instala apps,\ncambia ajustes\n\nestándar: uso diario\n(recomendado)\n\nsolo compartir: archivos,\nsin inicio de sesión\n\ninvitado: temporal,\nse borra al salir')),
            ('blue', T('Apple Account', 'Conta Apple', 'Cuenta de Apple'), T('personal; owned by the user\n\niCloud, App Store purchases,\nFind My, Activation Lock\n\nused on personal devices\nand with User Enrollment\nonly for personal data', 'pessoal; pertence ao usuário\n\niCloud, compras na App Store,\nBuscar, Bloqueio de Ativação\n\nusada em dispositivos pessoais\ne, no Registro de Usuário,\nsó para dados pessoais', 'personal; pertenece al usuario\n\niCloud, compras en App Store,\nBuscar, Bloqueo de activación\n\nse usa en dispositivos personales\ny, en la inscripción de usuario,\nsolo para datos personales')),
            ('green', T('Managed Apple Account', 'Conta Apple Gerenciada', 'Cuenta de Apple administrada'), T('owned by the organisation;\ncreated in Apple Business\n\nfederated with Entra ID:\nusers sign in with their\nwork password and MFA\n\nfor account-driven enrollment,\nwork iCloud, Shared iPad', 'pertence à organização;\ncriada no Apple Business\n\nfederada com o Entra ID:\no usuário entra com a senha\nde trabalho e MFA\n\npara registro por conta,\niCloud de trabalho, iPad Compartilhado', 'pertenece a la organización;\ncreada en Apple Business\n\nfederada con Entra ID:\nel usuario entra con su\ncontraseña de trabajo y MFA\n\npara la inscripción por cuenta,\niCloud de trabajo, iPad compartido'))]
    for i, (col, n, d) in enumerate(cols):
        x = 30 + i * 296
        b += box(x, 60, 268, 260, col, 12) + text(x + 134, 92, n[L], 14, 800, C[col][1]) + text(x + 134, 130, d[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v5-ch12-stack': v5_ch12_stack, 'v5-ch12-boot': v5_ch12_boot, 'v5-ch12-volumes': v5_ch12_volumes, 'v5-ch12-layers': v5_ch12_layers, 'v5-ch12-accounts': v5_ch12_accounts})


# ---------------- Chapter 13: Deploying Apple devices ----------------
def v5_ch13_flow(L):
    title = T('Zero-touch deployment with Automated Device Enrollment', 'Implantação sem toque com o Automated Device Enrollment', 'Implementación sin contacto con Automated Device Enrollment')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('1. Buy', '1. Comprar', '1. Comprar'), T('from Apple or an\nauthorised reseller\nlinked to your account', 'da Apple ou de uma\nrevenda autorizada\nligada à sua conta', 'a Apple o a un\ndistribuidor autorizado\nvinculado a su cuenta')),
             ('violet', T('2. Assign', '2. Atribuir', '2. Asignar'), T('device appears in\nApple Business; assign\nit to the Intune server', 'o dispositivo aparece no\nApple Business; atribua-o\nao servidor do Intune', 'el dispositivo aparece en\nApple Business; asígnelo\nal servidor de Intune')),
             ('blue', T('3. Profile', '3. Perfil', '3. Perfil'), T('Intune syncs the token;\nan enrollment profile is\nassigned to the device', 'o Intune sincroniza o token;\num perfil de registro é\natribuído ao dispositivo', 'Intune sincroniza el token;\nse asigna un perfil de\ninscripción al dispositivo')),
             ('amber', T('4. Power on', '4. Ligar', '4. Encender'), T('Setup Assistant checks\nwith Apple and downloads\nthe MDM profile', 'o Assistente de Configuração\nconsulta a Apple e baixa\no perfil de MDM', 'el Asistente de configuración\nconsulta a Apple y descarga\nel perfil MDM')),
             ('green', T('5. Ready', '5. Pronto', '5. Listo'), T('user signs in (modern\nauth); apps and settings\narrive; supervised', 'o usuário entra (autenticação\nmoderna); chegam apps\ne configurações; supervisionado', 'el usuario inicia sesión\n(autenticación moderna); llegan\napps y ajustes; supervisado'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 176
        b += box(x, 60, 160, 200, col, 12) + text(x + 80, 92, n[L], 14, 800, C[col][1]) + text(x + 80, 146, d[L], 10, 700, INK)
        if i < 4:
            b += arrow(x + 160, 160, x + 176, 160)
    b += box(30, 288, 860, 104, 'rose', 12) + text(W / 2, 318, T('What makes it "zero touch"', 'O que o torna "sem toque"', 'Qué lo hace "sin contacto"')[L], 13, 800, C['rose'][1])
    b += text(W / 2, 344, T('the device is tied to the organisation before it ships, so even after an erase it re-enrolls;\nusers can\'t skip or remove management', 'o dispositivo fica ligado à organização antes do envio, então mesmo depois de apagado\nele se registra de novo; o usuário não pula nem remove o gerenciamento', 'el dispositivo queda vinculado a la organización antes del envío, así que incluso tras un borrado\nvuelve a inscribirse; el usuario no puede omitir ni quitar la administración')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch13_ab(L):
    title = T('What Apple Business does for IT', 'O que o Apple Business faz pela TI', 'Qué hace Apple Business por TI')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Devices', 'Dispositivos', 'Dispositivos'), T('purchased devices appear\nautomatically; assign each\nto an MDM server', 'os dispositivos comprados\naparecem sozinhos; atribua\ncada um a um servidor MDM', 'los dispositivos comprados\naparecen solos; asigne cada\nuno a un servidor MDM')),
             ('violet', T('Device management', 'Gerenciamento', 'Administración'), T('built-in MDM with Blueprints,\nor link a third-party MDM\nsuch as Intune', 'MDM interno com Blueprints,\nou vincule um MDM de\nterceiros como o Intune', 'MDM integrado con Blueprints,\no vincule un MDM de\nterceros como Intune')),
             ('green', T('Apps and books', 'Apps e livros', 'Apps y libros'), T('buy licences in volume;\nlocations and tokens\nsync them to the MDM', 'compre licenças por volume;\nlocais e tokens as\nsincronizam com o MDM', 'compre licencias por volumen;\nubicaciones y tokens las\nsincronizan con el MDM')),
             ('amber', T('Accounts', 'Contas', 'Cuentas'), T('Managed Apple Accounts;\nfederation and directory\nsync with Entra ID', 'Contas Apple Gerenciadas;\nfederação e sincronização\nde diretório com o Entra ID', 'cuentas de Apple administradas;\nfederación y sincronización\nde directorio con Entra ID')),
             ('slate', T('People and roles', 'Pessoas e funções', 'Personas y roles'), T('groups, built-in and\ncustom roles for\nadministrators', 'grupos, funções internas\ne personalizadas para\nadministradores', 'grupos, roles integrados\ny personalizados para\nadministradores')),
             ('rose', T('More', 'Mais', 'Más'), T('email and calendar with your\ndomain, AppleCare+ for\nBusiness, Admin API', 'e-mail e agenda com o seu\ndomínio, AppleCare+ for\nBusiness, Admin API', 'correo y calendario con su\ndominio, AppleCare+ for\nBusiness, Admin API'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = 60 + r * 170
        b += box(x, y, 268, 150, col, 12) + text(x + 134, y + 34, n[L], 14, 800, C[col][1]) + text(x + 134, y + 76, d[L], 11, 700, INK)
    b += text(W / 2, 404, T('Free since 14 April 2026; it replaced Apple Business Manager, Apple Business Essentials and Apple Business Connect.', 'Gratuito desde 14 de abril de 2026; substituiu o Apple Business Manager, o Apple Business Essentials e o Apple Business Connect.', 'Gratuito desde el 14 de abril de 2026; sustituyó a Apple Business Manager, Apple Business Essentials y Apple Business Connect.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch13_paths(L):
    title = T('Choosing the enrollment path for Apple devices', 'Escolhendo o caminho de registro dos dispositivos Apple', 'Elegir la vía de inscripción de los dispositivos Apple')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Bought from Apple or a linked reseller', 'Comprado da Apple ou de revenda vinculada', 'Comprado a Apple o a un distribuidor vinculado'), T('Automated Device Enrollment: supervised, locked, zero-touch', 'Automated Device Enrollment: supervisionado, travado, sem toque', 'Automated Device Enrollment: supervisado, bloqueado, sin contacto')),
            ('violet', T('Company-owned, bought elsewhere', 'Da empresa, comprado em outro lugar', 'De la empresa, comprado en otro sitio'), T('add with Apple Configurator (Mac or iPhone), then ADE; 30-day provisional period', 'adicionar com o Apple Configurator (Mac ou iPhone), depois ADE; 30 dias provisórios', 'añadir con Apple Configurator (Mac o iPhone), después ADE; 30 días provisionales')),
            ('green', T('Company-owned, user signs in', 'Da empresa, usuário entra', 'De la empresa, el usuario inicia sesión'), T('account-driven device enrollment with a Managed Apple Account', 'registro de dispositivo por conta com uma Conta Apple Gerenciada', 'inscripción de dispositivo por cuenta con una cuenta de Apple administrada')),
            ('amber', T('Personal (BYOD)', 'Pessoal (BYOD)', 'Personal (BYOD)'), T('account-driven User Enrollment: separate work volume, privacy kept', 'Registro de Usuário por conta: volume de trabalho separado, privacidade mantida', 'inscripción de usuario por cuenta: volumen de trabajo separado, privacidad')),
            ('slate', T('Shared iPad', 'iPad Compartilhado', 'iPad compartido'), T('ADE without user affinity + Shared iPad (Managed Apple Accounts or temporary session)', 'ADE sem afinidade + iPad Compartilhado (Contas Gerenciadas ou sessão temporária)', 'ADE sin afinidad + iPad compartido (cuentas administradas o sesión temporal)')),
            ('rose', T('Kiosk or single purpose', 'Quiosque ou uso único', 'Quiosco o uso único'), T('ADE without user affinity + single app mode or app lock', 'ADE sem afinidade + modo de app único ou bloqueio de app', 'ADE sin afinidad + modo de app única o bloqueo de app'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    b += text(W / 2, 430, T('Supervision comes only from ADE or Apple Configurator.', 'A supervisão só vem do ADE ou do Apple Configurator.', 'La supervisión solo llega con ADE o Apple Configurator.')[L], 11, 700, MUTED)
    return svg(W, H + 6, b, title)


def v5_ch13_shared(L):
    title = T('Shared iPad', 'iPad Compartilhado', 'iPad compartido')[L]
    W, H = 920, 290; b = text(W / 2, 30, title, 19, 700)
    cols = [('blue', T('Managed Apple Account sessions', 'Sessões com Conta Apple Gerenciada', 'Sesiones con cuenta de Apple administrada'), T('each user signs in; their data\nis cached on the iPad and\nsynced with iCloud; IT sets\nthe number of users or\nstorage per user', 'cada usuário entra; os dados\nficam em cache no iPad e\nsincronizados com o iCloud; a TI\ndefine o número de usuários\nou o espaço por usuário', 'cada usuario inicia sesión; sus\ndatos se guardan en caché en el\niPad y se sincronizan con iCloud;\nTI fija el número de usuarios\no el espacio por usuario')),
            ('green', T('Temporary session only', 'Só sessão temporária', 'Solo sesión temporal'), T('no account needed; everything\nis erased when the user\nsigns out; good for kiosks,\nshops and guests', 'sem conta; tudo é apagado\nquando o usuário sai;\nbom para quiosques,\nlojas e visitantes', 'sin cuenta; todo se borra\ncuando el usuario sale;\nbueno para quioscos,\ntiendas e invitados')),
            ('amber', T('Requirements', 'Requisitos', 'Requisitos'), T('supervised through ADE,\nenrollment profile set to\nShared iPad, enough storage;\nsign-in with Entra ID via\nfederation', 'supervisionado pelo ADE,\nperfil de registro como\niPad Compartilhado, espaço\nsuficiente; entrada com\nEntra ID por federação', 'supervisado mediante ADE,\nperfil de inscripción como\niPad compartido, espacio\nsuficiente; inicio de sesión\ncon Entra ID por federación'))]
    for i, (col, n, d) in enumerate(cols):
        x = 30 + i * 296
        b += box(x, 60, 268, 200, col, 12) + text(x + 134, 94, n[L], 13, 800, C[col][1], wrapn=26) + text(x + 134, 150, d[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch13_life(L):
    title = T('Apple device lifecycle actions', 'Ações no ciclo de vida dos dispositivos Apple', 'Acciones del ciclo de vida de los dispositivos Apple')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Enrollment deadline', 'Prazo de registro', 'Plazo de inscripción'), T('OS 26+: Apple Business can make a device enroll by a set date', 'OS 26+: o Apple Business pode exigir que o dispositivo se registre até uma data', 'OS 26+: Apple Business puede exigir que el dispositivo se inscriba antes de una fecha')),
            ('violet', T('Management migration', 'Migração de gerenciamento', 'Migración de administración'), T('OS 26+: move devices to a new MDM service without erasing them', 'OS 26+: passar dispositivos para outro MDM sem apagá-los', 'OS 26+: pasar dispositivos a otro MDM sin borrarlos')),
            ('green', T('Return to Service', 'Return to Service', 'Return to Service'), T('erase and re-enroll automatically, keeping Wi-Fi: ready for the next user', 'apagar e registrar de novo automaticamente, mantendo o Wi-Fi: pronto para o próximo', 'borrar y volver a inscribir automáticamente, conservando el wifi: listo para el siguiente')),
            ('amber', T('Lost Mode', 'Modo Perdido', 'Modo Perdido'), T('supervised: lock with a message and phone number, and locate the device', 'supervisionado: bloquear com mensagem e telefone, e localizar o dispositivo', 'supervisado: bloquear con un mensaje y un teléfono, y localizar el dispositivo')),
            ('rose', T('Erase or retire', 'Apagar ou desativar', 'Borrar o retirar'), T('erase: company device back to factory; retire: remove work data only', 'apagar: dispositivo da empresa volta ao de fábrica; desativar: só dados de trabalho', 'borrar: dispositivo de empresa a fábrica; retirar: solo datos de trabajo')),
            ('slate', T('Release', 'Liberar', 'Liberar'), T('remove from Apple Business when sold or given away, so it isn\'t re-enrolled', 'remover do Apple Business ao vender ou doar, para não ser registrado de novo', 'quitar de Apple Business al venderlo o regalarlo, para que no se reinscriba'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


FIGS.update({'v5-ch13-flow': v5_ch13_flow, 'v5-ch13-ab': v5_ch13_ab, 'v5-ch13-paths': v5_ch13_paths, 'v5-ch13-shared': v5_ch13_shared, 'v5-ch13-life': v5_ch13_life})


def v5_ch14_ladder(L):
    title = T('A support ladder for Apple devices', 'Uma escada de suporte para dispositivos Apple', 'Una escalera de soporte para dispositivos Apple')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('1. Ask and reproduce', '1. Perguntar e reproduzir', '1. Preguntar y reproducir'), T('what changed, who is affected, can you see it happen? Check Intune and Apple service status', 'o que mudou, quem é afetado, dá para ver acontecer? Veja o Intune e o status dos serviços Apple', 'qué cambió, a quién afecta, puede verlo ocurrir? Revise Intune y el estado de los servicios de Apple')),
            ('blue', T('2. Quick fixes', '2. Correções rápidas', '2. Arreglos rápidos'), T('restart, update the OS and apps, check network and storage, sync with Intune', 'reiniciar, atualizar sistema e apps, conferir rede e espaço, sincronizar com o Intune', 'reiniciar, actualizar sistema y apps, revisar red y espacio, sincronizar con Intune')),
            ('violet', T('3. Logs and diagnostics', '3. Logs e diagnósticos', '3. Registros y diagnósticos'), T('sysdiagnose, Console, System Information, Apple Diagnostics, Company Portal logs', 'sysdiagnose, Console, Informações do Sistema, Apple Diagnostics, logs do Portal da Empresa', 'sysdiagnose, Consola, Información del sistema, Apple Diagnostics, registros del Portal de empresa')),
            ('amber', T('4. Recover', '4. Recuperar', '4. Recuperar')
             , T('Safe Mode, macOS Recovery, reinstall without erasing, revive firmware', 'Modo Seguro, Recuperação do macOS, reinstalar sem apagar, reviver o firmware', 'Modo seguro, Recuperación de macOS, reinstalar sin borrar, revivir el firmware')),
            ('rose', T('5. Restore', '5. Restaurar', '5. Restaurar'), T('back up, then erase and restore; ADE re-enrolls the device', 'fazer backup, depois apagar e restaurar; o ADE registra o dispositivo de novo', 'hacer copia, después borrar y restaurar; ADE vuelve a inscribir el dispositivo')),
            ('green', T('6. Repair or escalate', '6. Reparar ou escalar', '6. Reparar o escalar'), T('hardware fault: AppleCare, Apple or an authorised service provider; Find My off first', 'falha de hardware: AppleCare, Apple ou assistência autorizada; desligue o Buscar antes', 'fallo de hardware: AppleCare, Apple o un proveedor autorizado; desactive Encontrar antes'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v5_ch14_mac(L):
    title = T('Mac with Apple silicon: startup and recovery tools', 'Mac com Apple silicon: ferramentas de inicialização e recuperação', 'Mac con Apple silicon: herramientas de arranque y recuperación')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Startup Options', 'Opções de Inicialização', 'Opciones de arranque'), T('press and hold the power\nbutton until "Loading\nstartup options" appears', 'mantenha o botão liga/desliga\npressionado até aparecer\n"Carregando opções"', 'mantenga pulsado el botón\nde encendido hasta ver\n"Cargando opciones"')),
             ('green', T('Safe Mode', 'Modo Seguro', 'Modo seguro'), T('select the disk, hold Shift,\nchoose Continue in Safe Mode;\nskips login items and extensions', 'selecione o disco, segure Shift\ne escolha Continuar no Modo\nSeguro; ignora itens e extensões', 'seleccione el disco, mantenga\nMayúsculas y elija Continuar en\nmodo seguro; omite ítems y extensiones')),
             ('violet', T('macOS Recovery', 'Recuperação do macOS', 'Recuperación de macOS'), T('choose Options: reinstall macOS,\nDisk Utility, Terminal, Startup\nSecurity Utility, Safari', 'escolha Opções: reinstalar o\nmacOS, Utilitário de Disco, Terminal,\nUtilitário de Segurança, Safari', 'elija Opciones: reinstalar macOS,\nUtilidad de Discos, Terminal,\nUtilidad de Seguridad, Safari')),
             ('amber', T('Apple Diagnostics', 'Apple Diagnostics', 'Apple Diagnostics'), T('from Startup Options press\nCommand-D; tests hardware\nand gives reference codes', 'nas Opções pressione\nCommand-D; testa o hardware\ne mostra códigos de referência', 'en las Opciones pulse\nComando-D; prueba el hardware\ny da códigos de referencia')),
             ('slate', T('Recovery Lock', 'Recovery Lock', 'Recovery Lock'), T('an MDM command sets a\npassword so only IT can\nuse recoveryOS', 'um comando MDM define\numa senha para só a TI\nusar o recoveryOS', 'un comando MDM fija una\ncontraseña para que solo\nTI use recoveryOS')),
             ('rose', T('Revive or restore (DFU)', 'Reviver ou restaurar (DFU)', 'Revivir o restaurar (DFU)'), T('another Mac with Apple\nConfigurator: revive keeps\ndata, restore erases it', 'outro Mac com o Apple\nConfigurator: reviver mantém\nos dados, restaurar apaga', 'otro Mac con Apple\nConfigurator: revivir conserva\nlos datos, restaurar los borra'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = 60 + r * 170
        b += box(x, y, 268, 150, col, 12) + text(x + 134, y + 34, n[L], 14, 800, C[col][1]) + text(x + 134, y + 76, d[L], 11, 700, INK)
    b += text(W / 2, 404, T('Try the gentlest tool first; erase only after the data is safe.', 'Tente primeiro a ferramenta mais suave; apague só com os dados seguros.', 'Pruebe primero la herramienta más suave; borre solo con los datos a salvo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch14_ios(L):
    title = T('iPhone and iPad: from gentle to drastic', 'iPhone e iPad: do mais suave ao mais drástico', 'iPhone y iPad: de lo más suave a lo más drástico')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('green', T('1. Restart', '1. Reiniciar', '1. Reiniciar'), T('turn off and on;\nclose the stuck app;\ncheck storage', 'desligar e ligar;\nfechar o app travado;\nconferir o espaço', 'apagar y encender;\ncerrar la app bloqueada;\nrevisar el espacio')),
             ('blue', T('2. Force restart', '2. Forçar', '2. Forzar'), T('volume up, volume\ndown, then hold the\nside button', 'volume para cima, para\nbaixo, depois segurar\no botão lateral', 'subir volumen, bajar\nvolumen y mantener el\nbotón lateral')),
             ('violet', T('3. Update', '3. Atualizar', '3. Actualizar'), T('recovery mode with a\nMac: Update reinstalls\nthe OS, keeps data', 'modo de recuperação com\num Mac: Atualizar reinstala\no sistema, mantém dados', 'modo de recuperación con\nun Mac: Actualizar reinstala\nel sistema, conserva datos')),
             ('amber', T('4. Restore', '4. Restaurar', '4. Restaurar'), T('erase and reinstall;\nrestore from backup;\nADE re-enrolls', 'apagar e reinstalar;\nrestaurar do backup;\no ADE registra de novo', 'borrar y reinstalar;\nrestaurar la copia;\nADE vuelve a inscribir')),
             ('rose', T('5. DFU restore', '5. Restaurar DFU', '5. Restaurar DFU'), T('last resort: reloads\nfirmware and OS;\nerases everything', 'último recurso: recarrega\nfirmware e sistema;\napaga tudo', 'último recurso: recarga\nfirmware y sistema;\nlo borra todo'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 176
        b += box(x, 60, 160, 200, col, 12) + text(x + 80, 92, n[L], 14, 800, C[col][1]) + text(x + 80, 146, d[L], 10, 700, INK)
        if i < 4:
            b += arrow(x + 160, 160, x + 176, 160)
    b += box(30, 288, 860, 104, 'slate', 12) + text(W / 2, 318, T('Before you erase', 'Antes de apagar', 'Antes de borrar')[L], 13, 800, C['slate'][1])
    b += text(W / 2, 344, T('check the backup (iCloud or an encrypted Finder backup), and that Activation Lock can be\ncleared (Intune bypass code on supervised devices) so the device can be set up again', 'confira o backup (iCloud ou backup criptografado no Finder) e se o Bloqueio de Ativação\npode ser liberado (código de desvio do Intune em supervisionados) para configurar de novo', 'compruebe la copia (iCloud o una copia cifrada en el Finder) y que el Bloqueo de activación\npuede liberarse (código de omisión de Intune en supervisados) para configurarlo de nuevo')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch14_net(L):
    title = T('What Apple devices need from the network', 'O que os dispositivos Apple precisam da rede', 'Qué necesitan los dispositivos Apple de la red')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Push notifications (APNs)', 'Notificações push (APNs)', 'Notificaciones push (APNs)'), T('device → *.push.apple.com on TCP 5223; TCP 443 at activation and as fallback', 'dispositivo → *.push.apple.com na TCP 5223; TCP 443 na ativação e como alternativa', 'dispositivo → *.push.apple.com en TCP 5223; TCP 443 en la activación y como respaldo')),
            ('violet', T('MDM service to APNs', 'Serviço MDM para o APNs', 'Servicio MDM a APNs'), T('Intune → APNs on TCP 443 or 2197 to wake the device so it checks in', 'Intune → APNs na TCP 443 ou 2197 para acordar o dispositivo e ele fazer check-in', 'Intune → APNs en TCP 443 o 2197 para despertar al dispositivo y que se registre')),
            ('green', T('Activation and enrollment', 'Ativação e registro', 'Activación e inscripción'), T('albert.apple.com (activation), deviceenrollment.apple.com (ADE), TCP 443', 'albert.apple.com (ativação), deviceenrollment.apple.com (ADE), TCP 443', 'albert.apple.com (activación), deviceenrollment.apple.com (ADE), TCP 443')),
            ('amber', T('Software updates', 'Atualizações', 'Actualizaciones'), T('gdmf.apple.com lists available updates; downloads from Apple or a content cache', 'gdmf.apple.com lista as atualizações; downloads da Apple ou de um cache de conteúdo', 'gdmf.apple.com lista las actualizaciones; descargas de Apple o de una caché de contenido')),
            ('slate', T('Address block', 'Bloco de endereços', 'Bloque de direcciones'), T('allow traffic to Apple\'s 17.0.0.0/8 network, directly or through a proxy', 'permitir o tráfego para a rede 17.0.0.0/8 da Apple, direto ou por proxy', 'permitir el tráfico a la red 17.0.0.0/8 de Apple, directo o por proxy')),
            ('rose', T('No TLS inspection', 'Sem inspeção TLS', 'Sin inspección TLS'), T('decrypting or rerouting APNs traffic makes the device treat it as compromised', 'descriptografar ou desviar o tráfego do APNs faz o dispositivo tratá-lo como comprometido', 'descifrar o desviar el tráfico de APNs hace que el dispositivo lo trate como comprometido'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v5_ch14_tools(L):
    title = T('Where to look: support tools by place', 'Onde olhar: ferramentas de suporte por lugar', 'Dónde mirar: herramientas de soporte por lugar')[L]
    W, H = 920, 290; b = text(W / 2, 30, title, 19, 700)
    cols = [('blue', T('On the Mac', 'No Mac', 'En el Mac'), T('System Information\nConsole and log show\nActivity Monitor, Disk Utility\nsysdiagnose, networkQuality\nprofiles, app-sso platform -s', 'Informações do Sistema\nConsole e log show\nMonitor de Atividade, Utilitário\nde Disco, sysdiagnose, networkQuality\nprofiles, app-sso platform -s', 'Información del sistema\nConsola y log show\nMonitor de Actividad, Utilidad\nde Discos, sysdiagnose, networkQuality\nprofiles, app-sso platform -s')),
            ('green', T('On iPhone and iPad', 'No iPhone e iPad', 'En iPhone y iPad'), T('Settings › General ›\nVPN & Device Management\nsysdiagnose (buttons)\nAnalytics data\nCompany Portal logs', 'Ajustes › Geral ›\nVPN e Gerenciamento\nsysdiagnose (botões)\nDados de análise\nlogs do Portal da Empresa', 'Ajustes › General ›\nVPN y gestión de dispositivos\nsysdiagnose (botones)\nDatos de análisis\nregistros del Portal de empresa')),
            ('violet', T('In Intune', 'No Intune', 'En Intune'), T('device: last check-in, OS,\nsupervised, compliance\nprofile and app status\nSync, recovery keys,\nActivation Lock bypass code', 'dispositivo: último check-in,\nsistema, supervisão, conformidade\nstatus de perfis e apps\nSincronizar, chaves de\nrecuperação, código de desvio', 'dispositivo: último registro,\nsistema, supervisión, cumplimiento\nestado de perfiles y apps\nSincronizar, claves de\nrecuperación, código de omisión'))]
    for i, (col, n, d) in enumerate(cols):
        x = 30 + i * 296
        b += box(x, 60, 268, 200, col, 12) + text(x + 134, 94, n[L], 14, 800, C[col][1]) + text(x + 134, 150, d[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v5-ch14-ladder': v5_ch14_ladder, 'v5-ch14-mac': v5_ch14_mac, 'v5-ch14-ios': v5_ch14_ios, 'v5-ch14-net': v5_ch14_net, 'v5-ch14-tools': v5_ch14_tools})


def v5_ch15_modes(L):
    title = T('Android management modes in Intune', 'Modos de gerenciamento Android no Intune', 'Modos de administración de Android en Intune')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('Personally owned work profile (BYOD)', 'Perfil de trabalho pessoal (BYOD)', 'Perfil de trabajo personal (BYOD)'), T('the user\'s phone; IT manages only the work profile; personal side stays private', 'o celular do usuário; a TI gerencia só o perfil de trabalho; o lado pessoal fica privado', 'el móvil del usuario; TI administra solo el perfil de trabajo; lo personal sigue privado')),
            ('blue', T('Corporate-owned work profile (COPE)', 'Perfil de trabalho corporativo (COPE)', 'Perfil de trabajo corporativo (COPE)'), T('company device with personal use allowed; IT controls the device and the work profile', 'dispositivo da empresa com uso pessoal; a TI controla o dispositivo e o perfil de trabalho', 'dispositivo de la empresa con uso personal; TI controla el dispositivo y el perfil de trabajo')),
            ('violet', T('Fully managed (COBO)', 'Totalmente gerenciado (COBO)', 'Totalmente administrado (COBO)'), T('company device for work only, one user; IT controls everything', 'dispositivo da empresa só para trabalho, um usuário; a TI controla tudo', 'dispositivo de la empresa solo para trabajo, un usuario; TI lo controla todo')),
            ('amber', T('Dedicated (COSU)', 'Dedicado (COSU)', 'Dedicado (COSU)'), T('kiosks and shared devices: one app or Managed Home Screen; optional shared device mode', 'quiosques e compartilhados: um app ou Managed Home Screen; modo de dispositivo compartilhado', 'quioscos y compartidos: una app o Managed Home Screen; modo de dispositivo compartido')),
            ('slate', T('AOSP (no Google services)', 'AOSP (sem serviços Google)', 'AOSP (sin servicios de Google)'), T('headsets, Teams devices and others from supported makers; user-associated or userless', 'headsets, dispositivos Teams e outros de fabricantes suportados; com usuário ou sem usuário', 'visores, dispositivos de Teams y otros de fabricantes admitidos; con usuario o sin usuario'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    b += text(W / 2, 370, T('Android device administrator is no longer supported on devices with Google services.', 'O administrador de dispositivos Android não é mais suportado em dispositivos com serviços Google.', 'El administrador de dispositivos Android ya no se admite en dispositivos con servicios de Google.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch15_enroll(L):
    title = T('Enrolling corporate Android devices', 'Registrando dispositivos Android corporativos', 'Inscribir dispositivos Android corporativos')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Zero-touch', 'Zero-touch', 'Inscripción sin contacto'), T('reseller links devices to\nyour Google portal; device\nenrolls at first boot', 'a revenda vincula os aparelhos\nao seu portal Google; o\naparelho se registra ao ligar', 'el distribuidor vincula los equipos\na su portal de Google; se\ninscriben al encenderlos')),
             ('violet', T('Knox Mobile Enrollment', 'Knox Mobile Enrollment', 'Knox Mobile Enrollment'), T('the same idea for\nSamsung devices, through\nthe Knox portal', 'a mesma ideia para\ndispositivos Samsung, pelo\nportal Knox', 'la misma idea para\ndispositivos Samsung, mediante\nel portal Knox')),
             ('green', T('QR code', 'Código QR', 'Código QR'), T('tap the welcome screen\nsix times, connect to\nWi-Fi, scan the code', 'toque seis vezes na tela\nde boas-vindas, conecte ao\nWi-Fi, leia o código', 'toque seis veces la pantalla\nde bienvenida, conéctese al\nwifi, escanee el código')),
             ('amber', T('NFC', 'NFC', 'NFC'), T('bump the new device\nagainst a programmed\nNFC tag or device', 'encoste o aparelho novo\nnuma etiqueta ou aparelho\nNFC programado', 'acerque el equipo nuevo\na una etiqueta o equipo\nNFC programado')),
             ('slate', T('Token (afw#setup)', 'Token (afw#setup)', 'Token (afw#setup)'), T('type afw#setup at the\nGoogle sign-in, then\nenter the token', 'digite afw#setup no\nlogin do Google e depois\nindique o token', 'escriba afw#setup en el\ninicio de sesión de Google\ny después el token')),
             ('rose', T('Personal devices', 'Dispositivos pessoais', 'Dispositivos personales'), T('the user starts from the\nweb or Company Portal;\na work profile is created', 'o usuário começa pela web\nou pelo Portal da Empresa;\num perfil de trabalho é criado', 'el usuario empieza en la web\no en el Portal de empresa;\nse crea un perfil de trabajo'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = 60 + r * 170
        b += box(x, y, 268, 150, col, 12) + text(x + 134, y + 34, n[L], 14, 800, C[col][1]) + text(x + 134, y + 76, d[L], 11, 700, INK)
    b += text(W / 2, 404, T('Zero-touch and Knox scale best; QR, NFC and tokens suit devices bought elsewhere.', 'Zero-touch e Knox escalam melhor; QR, NFC e tokens servem para aparelhos comprados em outro lugar.', 'La inscripción sin contacto y Knox escalan mejor; QR, NFC y tokens sirven para equipos comprados en otro sitio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch15_wp(L):
    title = T('The work profile: two sides of one phone', 'O perfil de trabalho: dois lados de um celular', 'El perfil de trabajo: dos lados de un móvil')[L]
    W, H = 920, 360; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 420, 220, 'green', 14) + text(240, 92, T('Personal side', 'Lado pessoal', 'Lado personal')[L], 15, 800, C['green'][1])
    b += text(240, 160, T('personal apps, photos, messages\nand accounts\n\nIT can\'t see or wipe them', 'apps, fotos, mensagens\ne contas pessoais\n\na TI não os vê nem apaga', 'apps, fotos, mensajes\ny cuentas personales\n\nTI no puede verlos ni borrarlos')[L], 12, 700, INK)
    b += box(470, 60, 420, 220, 'blue', 14) + text(680, 92, T('Work profile', 'Perfil de trabalho', 'Perfil de trabajo')[L], 15, 800, C['blue'][1])
    b += text(680, 160, T('work apps with a briefcase badge,\nfrom managed Google Play\n\nIT sets policies, deploys apps\nand can remove the profile', 'apps de trabalho com uma maleta,\ndo Google Play gerenciado\n\na TI define políticas, instala apps\ne pode remover o perfil', 'apps de trabajo con un maletín,\ndesde Google Play administrado\n\nTI fija directivas, instala apps\ny puede quitar el perfil')[L], 12, 700, INK)
    b += text(W / 2, 312, T('Data sharing between the sides is controlled by policy (copy and paste, contacts, files).', 'O compartilhamento entre os lados é controlado por política (copiar e colar, contatos, arquivos).', 'El intercambio entre los lados se controla por directiva (copiar y pegar, contactos, archivos).')[L], 11, 700, MUTED)
    b += text(W / 2, 334, T('COPE adds device-level controls on a company-owned phone.', 'O COPE acrescenta controles do dispositivo num celular da empresa.', 'COPE añade controles del dispositivo en un móvil de la empresa.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch15_shared(L):
    title = T('A shared device through one shift', 'Um dispositivo compartilhado num turno', 'Un dispositivo compartido durante un turno')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('1. Pick up', '1. Pegar', '1. Recoger'), T('device in the charger,\nManaged Home Screen\nwaiting for sign-in', 'aparelho no carregador,\nManaged Home Screen\nesperando o login', 'equipo en el cargador,\nManaged Home Screen\nesperando el inicio')),
             ('blue', T('2. Sign in', '2. Entrar', '2. Iniciar sesión'), T('worker signs in once\nwith Entra ID (shared\ndevice mode)', 'o funcionário entra uma\nvez com o Entra ID (modo\ncompartilhado)', 'el empleado inicia sesión\nuna vez con Entra ID\n(modo compartido)')),
             ('green', T('3. Work', '3. Trabalhar', '3. Trabajar'), T('Teams, the scanner app\nand others open already\nsigned in', 'o Teams, o app de leitura\ne outros abrem já\nautenticados', 'Teams, la app de escaneo\ny otras abren ya\ncon la sesión iniciada')),
             ('amber', T('4. Sign out', '4. Sair', '4. Cerrar sesión'), T('one sign-out signs out\nof every app and clears\nthe user\'s data', 'uma saída encerra a\nsessão em todos os apps\ne limpa os dados', 'un cierre de sesión sale\nde todas las apps y\nborra los datos')),
             ('violet', T('5. Next worker', '5. Próximo', '5. Siguiente'), T('back in the charger,\nready for the next\nshift', 'de volta ao carregador,\npronto para o próximo\nturno', 'de vuelta al cargador,\nlisto para el siguiente\nturno'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 176
        b += box(x, 60, 160, 200, col, 12) + text(x + 80, 92, n[L], 14, 800, C[col][1]) + text(x + 80, 146, d[L], 10, 700, INK)
        if i < 4:
            b += arrow(x + 160, 160, x + 176, 160)
    b += box(30, 288, 860, 104, 'rose', 12) + text(W / 2, 318, T('What it needs', 'O que é preciso', 'Qué necesita')[L], 13, 800, C['rose'][1])
    b += text(W / 2, 344, T('a dedicated device enrolled with the Entra shared device mode token, Microsoft Authenticator,\nManaged Home Screen with sign-in turned on, and apps that support shared device mode', 'um dispositivo dedicado registrado com o token do modo compartilhado do Entra, o Microsoft\nAuthenticator, o Managed Home Screen com login ligado e apps que suportem o modo compartilhado', 'un dispositivo dedicado inscrito con el token del modo compartido de Entra, Microsoft\nAuthenticator, Managed Home Screen con inicio de sesión activado y apps compatibles con el modo')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch15_special(L):
    title = T('Specialty devices and how to manage them', 'Dispositivos especiais e como gerenciá-los', 'Dispositivos especiales y cómo administrarlos')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Rugged devices', 'Dispositivos robustos', 'Dispositivos robustos'), T('scanners and handhelds:\nOEMConfig for vendor settings,\nvendor firmware services', 'leitores e coletores:\nOEMConfig para ajustes do\nfabricante, firmware do fabricante', 'lectores y terminales:\nOEMConfig para ajustes del\nfabricante, firmware del fabricante')),
             ('violet', T('Teams devices', 'Dispositivos Teams', 'Dispositivos de Teams'), T('Teams Rooms on Android,\nphones and panels:\nmanaged as AOSP devices', 'Teams Rooms em Android,\ntelefones e painéis:\ngerenciados como AOSP', 'Teams Rooms en Android,\nteléfonos y paneles:\nadministrados como AOSP')),
             ('green', T('AR and VR headsets', 'Headsets de RA e RV', 'Visores de RA y RV'), T('no Google services:\nAOSP enrollment with\na QR code', 'sem serviços Google:\nregistro AOSP com\num código QR', 'sin servicios de Google:\ninscripción AOSP con\nun código QR')),
             ('amber', T('Windows kiosks', 'Quiosques Windows', 'Quioscos Windows'), T('Assigned Access: one app\nor a few apps for a\nlocal or Entra account', 'Acesso Atribuído: um app\nou alguns apps para uma\nconta local ou do Entra', 'Acceso asignado: una app\no unas pocas para una\ncuenta local o de Entra')),
             ('slate', T('Cloud PC devices', 'Dispositivos de Cloud PC', 'Dispositivos de Cloud PC'), T('Windows 365 Link:\nboots straight to the\nuser\'s Cloud PC', 'Windows 365 Link:\ninicia direto no\nCloud PC do usuário', 'Windows 365 Link:\narranca directamente en\nel Cloud PC del usuario')),
             ('rose', T('Signage and displays', 'Sinalização e telas', 'Cartelería y pantallas'), T('dedicated Android or\nWindows kiosk, locked to\none app, scheduled restarts', 'Android dedicado ou\nquiosque Windows num app,\ncom reinícios agendados', 'Android dedicado o\nquiosco Windows en una app,\ncon reinicios programados'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = 60 + r * 170
        b += box(x, y, 268, 150, col, 12) + text(x + 134, y + 34, n[L], 14, 800, C[col][1]) + text(x + 134, y + 76, d[L], 11, 700, INK)
    b += text(W / 2, 404, T('Decide who owns it, who uses it and whether it has Google services, then pick the mode.', 'Decida quem é o dono, quem usa e se tem serviços Google; depois escolha o modo.', 'Decida de quién es, quién lo usa y si tiene servicios de Google; después elija el modo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch15-modes': v5_ch15_modes, 'v5-ch15-enroll': v5_ch15_enroll, 'v5-ch15-wp': v5_ch15_wp, 'v5-ch15-shared': v5_ch15_shared, 'v5-ch15-special': v5_ch15_special})


def v5_ch16_objects(L):
    title = T('App registrations, service principals and managed identities', 'Registros de apps, entidades de serviço e identidades gerenciadas', 'Registros de apps, entidades de servicio e identidades administradas')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 270, 200, 'blue', 12) + text(165, 92, T('App registration', 'Registro de app', 'Registro de app')[L], 14, 800, C['blue'][1])
    b += text(165, 150, T('the application object:\none per app, in its home\ntenant; holds redirect URIs,\ncredentials, API permissions\nand app roles', 'o objeto de aplicativo:\num por app, no locatário\nde origem; guarda URIs,\ncredenciais, permissões\nde API e funções de app', 'el objeto de aplicación:\nuno por app, en su inquilino\nde origen; guarda URI,\ncredenciales, permisos\nde API y roles de app')[L], 11, 700, INK)
    b += arrow(300, 160, 330, 160)
    b += box(330, 60, 270, 200, 'violet', 12) + text(465, 92, T('Service principal', 'Entidade de serviço', 'Entidad de servicio')[L], 14, 800, C['violet'][1])
    b += text(465, 150, T('the app\'s identity in each\ntenant that uses it: shown as\nan enterprise app; holds\nassignments, consents\nand sign-in settings', 'a identidade do app em cada\nlocatário que o usa: aparece\ncomo app empresarial; guarda\natribuições, consentimentos\ne ajustes de login', 'la identidad de la app en cada\ninquilino que la usa: aparece\ncomo app empresarial; guarda\nasignaciones, consentimientos\ny ajustes de inicio de sesión')[L], 11, 700, INK)
    b += box(620, 60, 270, 200, 'green', 12) + text(755, 92, T('Managed identity', 'Identidade gerenciada', 'Identidad administrada')[L], 14, 800, C['green'][1])
    b += text(755, 150, T('a service principal that Azure\ncreates for a resource;\nno secrets to manage;\nsystem-assigned (one resource)\nor user-assigned (shared)', 'uma entidade de serviço que o\nAzure cria para um recurso;\nsem segredos para gerenciar;\natribuída pelo sistema (um\nrecurso) ou pelo usuário', 'una entidad de servicio que\nAzure crea para un recurso;\nsin secretos que gestionar;\nasignada por el sistema (un\nrecurso) o por el usuario')[L], 11, 700, INK)
    b += box(30, 284, 860, 92, 'amber', 12) + text(W / 2, 312, T('Agent identities (Microsoft Entra Agent ID)', 'Identidades de agente (Microsoft Entra Agent ID)', 'Identidades de agente (Microsoft Entra Agent ID)')[L], 13, 800, C['amber'][1])
    b += text(W / 2, 340, T('a newer kind of workload identity for AI agents, created from an agent identity blueprint,\nwith sponsors, lifecycle policies, Conditional Access and ID Protection', 'um tipo mais novo de identidade de carga de trabalho para agentes de IA, criado de um blueprint,\ncom responsáveis, políticas de ciclo de vida, Acesso Condicional e ID Protection', 'un tipo más reciente de identidad de carga de trabajo para agentes de IA, creado desde un blueprint,\ncon patrocinadores, directivas de ciclo de vida, acceso condicional e ID Protection')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch16_choose(L):
    title = T('Which identity should a workload use?', 'Que identidade uma carga de trabalho deve usar?', '¿Qué identidad debe usar una carga de trabajo?')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('Runs in Azure', 'Roda no Azure', 'Se ejecuta en Azure'), T('managed identity: no secrets; Azure rotates the credentials for you', 'identidade gerenciada: sem segredos; o Azure gira as credenciais por você', 'identidad administrada: sin secretos; Azure rota las credenciales por usted')),
            ('blue', T('Runs in GitHub, Kubernetes or another cloud', 'Roda no GitHub, Kubernetes ou outra nuvem', 'Se ejecuta en GitHub, Kubernetes u otra nube'), T('workload identity federation: trust the platform\'s token; no secret stored', 'federação de identidade de carga de trabalho: confiar no token da plataforma; sem segredo', 'federación de identidad de carga de trabajo: confiar en el token de la plataforma; sin secreto')),
            ('violet', T('Runs anywhere else', 'Roda em qualquer outro lugar', 'Se ejecuta en cualquier otro sitio'), T('app registration with a certificate (better) or a short-lived client secret', 'registro de app com certificado (melhor) ou um segredo de cliente de vida curta', 'registro de app con certificado (mejor) o un secreto de cliente de vida corta')),
            ('amber', T('Windows service on premises', 'Serviço Windows local', 'Servicio Windows local'), T('group managed service account (gMSA): AD rotates the password', 'conta de serviço gerenciada de grupo (gMSA): o AD gira a senha', 'cuenta de servicio administrada de grupo (gMSA): AD rota la contraseña')),
            ('slate', T('AI agent', 'Agente de IA', 'Agente de IA'), T('agent identity from Microsoft Entra Agent ID, with a human sponsor', 'identidade de agente do Microsoft Entra Agent ID, com um responsável humano', 'identidad de agente de Microsoft Entra Agent ID, con un patrocinador humano')),
            ('rose', T('Avoid', 'Evitar', 'Evitar'), T('a user account with a password used by a script: no MFA, shared, never rotated', 'uma conta de usuário com senha usada por um script: sem MFA, compartilhada, nunca girada', 'una cuenta de usuario con contraseña usada por un script: sin MFA, compartida, nunca rotada'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v5_ch16_consent(L):
    title = T('Permissions and consent', 'Permissões e consentimento', 'Permisos y consentimiento')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 420, 150, 'blue', 12) + text(240, 90, T('Delegated permissions', 'Permissões delegadas', 'Permisos delegados')[L], 14, 800, C['blue'][1])
    b += text(240, 140, T('the app acts for a signed-in user;\nit can do only what the user can do;\nusers may consent to low-risk ones', 'o app age por um usuário conectado;\nsó pode fazer o que o usuário pode;\nusuários podem consentir as de baixo risco', 'la app actúa por un usuario conectado;\nsolo puede hacer lo que él puede;\nlos usuarios pueden consentir las de bajo riesgo')[L], 11, 700, INK)
    b += box(470, 60, 420, 150, 'rose', 12) + text(680, 90, T('Application permissions', 'Permissões de aplicativo', 'Permisos de aplicación')[L], 14, 800, C['rose'][1])
    b += text(680, 140, T('the app acts as itself, with no user;\noften across the whole tenant;\nalways need admin consent', 'o app age por si mesmo, sem usuário;\nmuitas vezes no locatário inteiro;\nsempre exigem consentimento do admin', 'la app actúa por sí misma, sin usuario;\na menudo en todo el inquilino;\nsiempre requieren consentimiento del admin')[L], 11, 700, INK)
    steps = [('slate', T('User signs in', 'Usuário entra', 'El usuario entra'), T('app asks for\npermissions', 'o app pede\npermissões', 'la app pide\npermisos')),
             ('green', T('Allowed?', 'Permitido?', '¿Permitido?'), T('consent settings:\nverified publisher,\nlow-impact only', 'ajustes de consentimento:\neditor verificado,\nsó baixo impacto', 'ajustes de consentimiento:\neditor verificado,\nsolo bajo impacto')),
             ('amber', T('If not: request', 'Se não: pedido', 'Si no: solicitud'), T('admin consent\nworkflow sends\na request', 'o fluxo de consentimento\ndo admin envia\num pedido', 'el flujo de consentimiento\ndel admin envía\nuna solicitud')),
             ('violet', T('Reviewer decides', 'Revisor decide', 'El revisor decide'), T('approve (grant for\nthe tenant) or deny', 'aprovar (conceder ao\nlocatário) ou negar', 'aprobar (conceder al\ninquilino) o denegar'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 222
        b += box(x, 236, 200, 150, col, 12) + text(x + 100, 264, n[L], 13, 800, C[col][1]) + text(x + 100, 312, d[L], 11, 700, INK)
        if i < 3:
            b += arrow(x + 200, 311, x + 222, 311)
    b += text(W / 2, 410, T('Grant the fewest permissions that do the job; review grants regularly.', 'Conceda o mínimo de permissões que resolvam; revise as concessões com frequência.', 'Conceda los mínimos permisos necesarios; revise las concesiones con regularidad.')[L], 11, 700, MUTED)
    return svg(W, H + 10, b, title)


def v5_ch16_sso(L):
    title = T('Integrating enterprise applications', 'Integrando aplicativos empresariais', 'Integrar aplicaciones empresariales')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Single sign-on', 'Logon único', 'Inicio de sesión único'), T('SAML or OpenID Connect from\nthe app gallery; password-\nbased or linked for the rest', 'SAML ou OpenID Connect da\ngaleria; baseado em senha\nou vinculado para o resto', 'SAML u OpenID Connect desde\nla galería; basado en\ncontraseña o vinculado')),
             ('green', T('Provisioning', 'Provisionamento', 'Aprovisionamiento')
              , T('SCIM creates, updates and\ndisables accounts in the\nSaaS app automatically', 'o SCIM cria, atualiza e\ndesativa contas no app\nSaaS automaticamente', 'SCIM crea, actualiza y\ndeshabilita cuentas en la\napp SaaS automáticamente')),
             ('violet', T('Assignment', 'Atribuição', 'Asignación'), T('require assignment; assign\ngroups and app roles;\nhide or show in My Apps', 'exigir atribuição; atribuir\ngrupos e funções de app;\nmostrar ou ocultar no Meus Apps', 'requerir asignación; asignar\ngrupos y roles de app;\nmostrar u ocultar en Mis apps')),
             ('amber', T('On-premises apps', 'Apps locais', 'Apps locales'), T('Application Proxy: a private\nnetwork connector makes only\noutbound connections', 'Proxy de Aplicativo: um conector\nde rede privada faz só\nconexões de saída', 'Proxy de aplicación: un conector\nde red privada solo hace\nconexiones salientes')),
             ('slate', T('Collections', 'Coleções', 'Colecciones'), T('group apps into tabs in\nMy Apps for each team\nor department', 'agrupar apps em abas no\nMeus Apps para cada equipe\nou departamento', 'agrupar apps en pestañas de\nMis apps para cada equipo\no departamento')),
             ('rose', T('Protect access', 'Proteger o acesso', 'Proteger el acceso'), T('Conditional Access per app;\nsession control through\nDefender for Cloud Apps', 'Acesso Condicional por app;\ncontrole de sessão pelo\nDefender for Cloud Apps', 'acceso condicional por app;\ncontrol de sesión mediante\nDefender for Cloud Apps'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = 60 + r * 170
        b += box(x, y, 268, 150, col, 12) + text(x + 134, y + 34, n[L], 14, 800, C[col][1]) + text(x + 134, y + 76, d[L], 11, 700, INK)
    b += text(W / 2, 404, T('Every enterprise app is a service principal: give it an owner, and review who can use it.', 'Todo app empresarial é uma entidade de serviço: dê a ele um dono e revise quem pode usá-lo.', 'Toda app empresarial es una entidad de servicio: asígnele un dueño y revise quién puede usarla.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch16_mdca(L):
    title = T('Managing app access with Defender for Cloud Apps', 'Gerenciando o acesso a apps com o Defender for Cloud Apps', 'Administrar el acceso a apps con Defender for Cloud Apps')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('1. Discover', '1. Descobrir', '1. Descubrir'), T('cloud discovery from\nfirewall logs or\nDefender for Endpoint', 'descoberta de nuvem\npor logs do firewall ou\nDefender for Endpoint', 'detección en la nube\ncon registros del firewall\no Defender for Endpoint')),
             ('blue', T('2. Assess', '2. Avaliar', '2. Evaluar'), T('cloud app catalog:\nrisk score; sanction\nor unsanction', 'catálogo de apps:\npontuação de risco;\nsancionar ou não', 'catálogo de apps:\npuntuación de riesgo;\nautorizar o no')),
             ('green', T('3. Connect', '3. Conectar', '3. Conectar'), T('app connectors (APIs)\ngive activity, files\nand governance', 'conectores (APIs) dão\natividade, arquivos\ne governança', 'conectores (API) dan\nactividad, archivos\ny gobernanza')),
             ('amber', T('4. Control', '4. Controlar', '4. Controlar'), T('Conditional Access app\ncontrol: access and\nsession policies', 'controle de apps do\nAcesso Condicional:\nacesso e sessão', 'control de apps del\nacceso condicional:\nacceso y sesión')),
             ('rose', T('5. Govern OAuth', '5. Governar OAuth', '5. Gobernar OAuth'), T('app governance policies\nfind risky or unused\nOAuth apps', 'políticas de governança\nacham apps OAuth\narriscados ou sem uso', 'directivas de gobernanza\nencuentran apps OAuth\narriesgadas o sin uso'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 176
        b += box(x, 60, 160, 200, col, 12) + text(x + 80, 92, n[L], 14, 800, C[col][1]) + text(x + 80, 146, d[L], 10, 700, INK)
        if i < 4:
            b += arrow(x + 160, 160, x + 176, 160)
    b += box(30, 288, 860, 104, 'violet', 12) + text(W / 2, 318, T('Session control examples', 'Exemplos de controle de sessão', 'Ejemplos de control de sesión')[L], 13, 800, C['violet'][1])
    b += text(W / 2, 344, T('block downloads of sensitive files on unmanaged devices, protect files on download,\nblock copy and paste or printing, monitor activity in real time', 'bloquear downloads de arquivos sensíveis em dispositivos não gerenciados, proteger arquivos\nao baixar, bloquear copiar e colar ou imprimir, monitorar a atividade em tempo real', 'bloquear descargas de archivos sensibles en dispositivos no administrados, proteger archivos\nal descargar, bloquear copiar y pegar o imprimir, supervisar la actividad en tiempo real')[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v5-ch16-objects': v5_ch16_objects, 'v5-ch16-choose': v5_ch16_choose, 'v5-ch16-consent': v5_ch16_consent, 'v5-ch16-sso': v5_ch16_sso, 'v5-ch16-mdca': v5_ch16_mdca})


def v5_ch17_pillars(L):
    title = T('Identity governance: the right access, for the right time', 'Governança de identidades: o acesso certo, pelo tempo certo', 'Gobernanza de identidades: el acceso adecuado, durante el tiempo adecuado')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Entitlement management', 'Gerenciamento de direitos', 'Administración de derechos'), T('access packages bundle groups,\napps and sites; users request\nthem; access expires', 'pacotes de acesso juntam grupos,\napps e sites; usuários pedem;\no acesso expira', 'los paquetes de acceso agrupan\ngrupos, apps y sitios; se\nsolicitan; el acceso caduca')),
             ('green', T('Access reviews', 'Revisões de acesso', 'Revisiones de acceso'), T('reviewers confirm, on a\nschedule, who still needs\naccess; results applied', 'revisores confirmam, num\ncalendário, quem ainda precisa\ndo acesso; resultados aplicados', 'los revisores confirman, con un\ncalendario, quién sigue necesitando\nacceso; se aplican los resultados')),
             ('rose', T('Privileged Identity Management', 'Privileged Identity Management', 'Privileged Identity Management'), T('admin roles are eligible,\nactivated just in time, with\napproval and an audit trail', 'funções de admin qualificadas,\nativadas na hora, com\naprovação e trilha de auditoria', 'roles de administrador elegibles,\nactivados justo a tiempo, con\naprobación y registro de auditoría')),
             ('violet', T('Lifecycle workflows', 'Fluxos de ciclo de vida', 'Flujos de trabajo de ciclo de vida'), T('joiner, mover and leaver\ntasks run automatically\nfrom HR dates', 'tarefas de entrada, mudança\ne saída rodam sozinhas pelas\ndatas do RH', 'tareas de alta, cambio y baja\nse ejecutan solas a partir\nde las fechas de RR. HH.')),
             ('amber', T('External users', 'Usuários externos', 'Usuarios externos'), T('connected organizations,\nsponsors, guest lifecycle\npolicies', 'organizações conectadas,\nresponsáveis, políticas de\nciclo de vida de convidados', 'organizaciones conectadas,\npatrocinadores, directivas de\nciclo de vida de invitados')),
             ('slate', T('Agents', 'Agentes', 'Agentes'), T('agent identities need\nsponsors, reviews and\nlifecycle policies too', 'identidades de agente também\nprecisam de responsáveis,\nrevisões e ciclo de vida', 'las identidades de agente también\nnecesitan patrocinadores,\nrevisiones y ciclo de vida'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = 60 + r * 170
        b += box(x, y, 268, 150, col, 12) + text(x + 134, y + 34, n[L], 13, 800, C[col][1], wrapn=30) + text(x + 134, y + 80, d[L], 11, 700, INK)
    b += text(W / 2, 404, T('Most features need Microsoft Entra ID P2 or Microsoft Entra ID Governance licences.', 'A maioria dos recursos exige licenças Microsoft Entra ID P2 ou Microsoft Entra ID Governance.', 'La mayoría de las funciones requieren licencias Microsoft Entra ID P2 o Microsoft Entra ID Governance.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch17_package(L):
    title = T('Anatomy of an access package', 'Anatomia de um pacote de acesso', 'Anatomía de un paquete de acceso')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Catalog', 'Catálogo', 'Catálogo'), T('a container of resources\nwith its own owners:\ngroups, apps, SharePoint\nsites, custom data', 'um contêiner de recursos\ncom donos próprios:\ngrupos, apps, sites do\nSharePoint, dados próprios', 'un contenedor de recursos\ncon sus propios dueños:\ngrupos, apps, sitios de\nSharePoint, datos propios')),
             ('blue', T('Access package', 'Pacote de acesso', 'Paquete de acceso'), T('the resource roles a\nperson needs for a job\nor project, bundled', 'as funções de recurso de\nque uma pessoa precisa\npara um trabalho, juntas', 'los roles de recurso que\nuna persona necesita para\nun trabajo, agrupados')),
             ('violet', T('Policies', 'Políticas', 'Directivas'), T('who can request,\napproval stages,\nquestions, terms of use,\nexpiry, reviews', 'quem pode pedir,\netapas de aprovação,\nperguntas, termos de uso,\nvalidade, revisões', 'quién puede solicitar,\nfases de aprobación,\npreguntas, condiciones,\ncaducidad, revisiones')),
             ('green', T('Assignment', 'Atribuição', 'Asignación'), T('requested in My Access\nor assigned automatically;\naccess added for the user', 'pedida no Meu Acesso\nou automática; o acesso\né dado ao usuário', 'solicitada en Mi acceso\no automática; se da\nel acceso al usuario')),
             ('rose', T('Expiry', 'Expiração', 'Caducidad'), T('at the end date or after\na denied review, access\nis removed for you', 'na data final ou após\numa revisão negada, o\nacesso é removido', 'en la fecha final o tras\nuna revisión denegada,\nse quita el acceso'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 176
        b += box(x, 60, 160, 210, col, 12) + text(x + 80, 92, n[L], 14, 800, C[col][1], wrapn=18) + text(x + 80, 150, d[L], 10, 700, INK)
        if i < 4:
            b += arrow(x + 160, 165, x + 176, 165)
    b += box(30, 292, 860, 100, 'amber', 12) + text(W / 2, 322, T('For partners and suppliers', 'Para parceiros e fornecedores', 'Para socios y proveedores')[L], 13, 800, C['amber'][1])
    b += text(W / 2, 348, T('a connected organization lets its users request the package; their guest account is created\non approval and removed when their last assignment ends', 'uma organização conectada deixa os usuários dela pedirem o pacote; a conta de convidado é\ncriada na aprovação e removida quando a última atribuição termina', 'una organización conectada permite a sus usuarios solicitar el paquete; la cuenta de invitado se\ncrea al aprobarse y se quita cuando termina su última asignación')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch17_review(L):
    title = T('How an access review works', 'Como funciona uma revisão de acesso', 'Cómo funciona una revisión de acceso')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('1. Scope', '1. Escopo', '1. Ámbito'), T('members of a group,\nusers of an app, an\naccess package or a role', 'membros de um grupo,\nusuários de um app, um\npacote ou uma função', 'miembros de un grupo,\nusuarios de una app, un\npaquete o un rol')),
             ('blue', T('2. Reviewers', '2. Revisores', '2. Revisores'), T('managers, group owners,\nchosen people, or users\nreviewing themselves', 'gestores, donos do grupo,\npessoas escolhidas ou\nautorrevisão', 'responsables, dueños del\ngrupo, personas elegidas\no autorrevisión')),
             ('green', T('3. Decide', '3. Decidir', '3. Decidir'), T('approve or deny, helped\nby recommendations such\nas last sign-in', 'aprovar ou negar, com\nrecomendações como o\núltimo login', 'aprobar o denegar, con\nrecomendaciones como el\núltimo inicio de sesión')),
             ('amber', T('4. Apply', '4. Aplicar', '4. Aplicar'), T('auto-apply removes denied\naccess; choose what\nhappens with no answer', 'aplicar automaticamente\nremove o negado; defina o\nque fazer sem resposta', 'aplicar automáticamente\nquita lo denegado; elija qué\npasa si no hay respuesta')),
             ('violet', T('5. Repeat', '5. Repetir', '5. Repetir'), T('weekly to yearly; multi-\nstage reviews add a second\nlevel of reviewers', 'semanal a anual; revisões\nem várias etapas somam\noutro nível de revisores', 'semanal a anual; las\nrevisiones por fases añaden\notro nivel de revisores'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 176
        b += box(x, 60, 160, 200, col, 12) + text(x + 80, 92, n[L], 14, 800, C[col][1]) + text(x + 80, 146, d[L], 10, 700, INK)
        if i < 4:
            b += arrow(x + 160, 160, x + 176, 160)
    b += box(30, 288, 860, 104, 'rose', 12) + text(W / 2, 318, T('Make reviews easy to answer well', 'Torne as revisões fáceis de responder bem', 'Haga que las revisiones sean fáciles de responder bien')[L], 13, 800, C['rose'][1])
    b += text(W / 2, 344, T('small scopes, the right reviewer, decision helpers turned on, a clear default for no response,\nand a short note explaining why the review matters', 'escopos pequenos, o revisor certo, auxiliares de decisão ligados, um padrão claro sem resposta\ne uma nota curta explicando por que a revisão importa', 'ámbitos pequeños, el revisor adecuado, ayudas para decidir activadas, un valor claro sin respuesta\ny una nota breve que explique por qué importa la revisión')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch17_pim(L):
    title = T('Privileged Identity Management: just-in-time admin access', 'Privileged Identity Management: acesso de admin na hora certa', 'Privileged Identity Management: acceso de administrador justo a tiempo')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Eligible', 'Qualificado', 'Elegible'), T('the admin can use the\nrole, but holds no\npermissions until activated', 'o admin pode usar a\nfunção, mas não tem\npermissões até ativar', 'el administrador puede usar\nel rol, pero no tiene\npermisos hasta activarlo')),
             ('blue', T('Request', 'Pedido', 'Solicitud'), T('in PIM or My Access:\nMFA, justification,\nticket number', 'no PIM ou Meu Acesso:\nMFA, justificativa,\nnúmero do chamado', 'en PIM o Mi acceso:\nMFA, justificación,\nnúmero de ticket')),
             ('amber', T('Approve', 'Aprovar', 'Aprobar'), T('optional approvers;\ncustom extensions can\ncheck the ticket', 'aprovadores opcionais;\nextensões personalizadas\nconferem o chamado', 'aprobadores opcionales;\nlas extensiones pueden\ncomprobar el ticket')),
             ('green', T('Active', 'Ativo', 'Activo'), T('permissions for a set\ntime (for example\n2 to 8 hours)', 'permissões por um tempo\ndefinido (por exemplo\n2 a 8 horas)', 'permisos durante un tiempo\nfijado (por ejemplo\nde 2 a 8 horas)')),
             ('rose', T('Expire and audit', 'Expirar e auditar', 'Caducar y auditar'), T('back to eligible; every\nactivation is in the\naudit history', 'volta a qualificado; toda\nativação fica no\nhistórico de auditoria', 'vuelve a elegible; cada\nactivación queda en el\nhistorial de auditoría'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 176
        b += box(x, 60, 160, 200, col, 12) + text(x + 80, 92, n[L], 14, 800, C[col][1]) + text(x + 80, 146, d[L], 10, 700, INK)
        if i < 4:
            b += arrow(x + 160, 160, x + 176, 160)
    b += box(30, 288, 860, 104, 'violet', 12) + text(W / 2, 318, T('What PIM covers', 'O que o PIM cobre', 'Qué cubre PIM')[L], 13, 800, C['violet'][1])
    b += text(W / 2, 344, T('Microsoft Entra roles, Azure resource roles, and membership or ownership of groups (PIM for Groups);\nemergency access accounts stay permanently active and outside these rules', 'funções do Microsoft Entra, funções de recursos do Azure e associação ou propriedade de grupos (PIM para Grupos);\ncontas de acesso de emergência ficam ativas permanentemente, fora dessas regras', 'roles de Microsoft Entra, roles de recursos de Azure y pertenencia o propiedad de grupos (PIM para grupos);\nlas cuentas de acceso de emergencia siguen activas de forma permanente, fuera de estas reglas')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch17_lcw(L):
    title = T('Lifecycle workflows: joiners, movers and leavers', 'Fluxos de ciclo de vida: entradas, mudanças e saídas', 'Flujos de ciclo de vida: altas, cambios y bajas')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('Before day one (joiner)', 'Antes do primeiro dia (entrada)', 'Antes del primer día (alta)'), T('generate a Temporary Access Pass, email the manager, add to groups and Teams', 'gerar um Passe de Acesso Temporário, avisar o gestor, adicionar a grupos e Teams', 'generar un Pase de acceso temporal, avisar al responsable, añadir a grupos y Teams')),
            ('blue', T('First day', 'Primeiro dia', 'Primer día'), T('enable the account, send a welcome email, assign licences and access packages', 'ativar a conta, enviar boas-vindas, atribuir licenças e pacotes de acesso', 'habilitar la cuenta, enviar la bienvenida, asignar licencias y paquetes de acceso')),
            ('amber', T('Change of job (mover)', 'Mudança de cargo', 'Cambio de puesto')
             , T('department or title changes: remove old access, add new, notify the manager', 'mudança de departamento ou cargo: tirar o acesso antigo, dar o novo, avisar o gestor', 'cambia el departamento o el puesto: quitar el acceso antiguo, dar el nuevo, avisar')),
            ('rose', T('Last day (leaver)', 'Último dia (saída)', 'Último día (baja)'), T('disable the account, revoke sessions, remove groups, licences and access packages', 'desativar a conta, revogar sessões, remover grupos, licenças e pacotes', 'deshabilitar la cuenta, revocar sesiones, quitar grupos, licencias y paquetes')),
            ('slate', T('After leaving', 'Depois da saída', 'Después de la baja'), T('delete the account after a set number of days; guests: inactivity and sponsor checks', 'excluir a conta após alguns dias; convidados: inatividade e verificação do responsável', 'eliminar la cuenta tras unos días; invitados: inactividad y comprobación del patrocinador'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    b += text(W / 2, 370, T('Triggers come from HR attributes such as the hire date and leave date, before or after the day.', 'Os gatilhos vêm de atributos do RH, como as datas de admissão e de saída, antes ou depois do dia.', 'Los desencadenadores salen de atributos de RR. HH., como las fechas de alta y de baja, antes o después del día.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch17-pillars': v5_ch17_pillars, 'v5-ch17-package': v5_ch17_package, 'v5-ch17-review': v5_ch17_review, 'v5-ch17-pim': v5_ch17_pim, 'v5-ch17-lcw': v5_ch17_lcw})


def v5_ch18_sources(L):
    title = T('Where identity and device data comes from, and where it can go', 'De onde vêm os dados de identidade e dispositivos, e para onde podem ir', 'De dónde salen los datos de identidad y dispositivos, y adónde pueden ir')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    srcs = [('blue', T('Microsoft Entra', 'Microsoft Entra', 'Microsoft Entra'), T('sign-ins (4 kinds), audit,\nprovisioning, risk', 'entradas (4 tipos), auditoria,\nprovisionamento, risco', 'inicios de sesión (4 tipos),\nauditoría, aprovisionamiento, riesgo')),
            ('green', T('Microsoft Intune', 'Microsoft Intune', 'Microsoft Intune'), T('audit and operational logs,\ndevices, compliance', 'logs de auditoria e operação,\ndispositivos, conformidade', 'registros de auditoría y\noperación, dispositivos, cumplimiento')),
            ('violet', T('Endpoint analytics', 'Análise de ponto de extremidade', 'Análisis de puntos de conexión'), T('startup, app reliability,\nbattery, anomalies', 'inicialização, confiabilidade\nde apps, bateria, anomalias', 'arranque, fiabilidad de apps,\nbatería, anomalías'))]
    for i, (col, n, d) in enumerate(srcs):
        y = 60 + i * 110
        b += box(30, y, 300, 94, col, 10) + text(180, y + 30, n[L], 13, 800, C[col][1]) + text(180, y + 58, d[L], 10, 700, INK)
    b += box(370, 150, 180, 110, 'amber', 12) + text(460, 190, T('Diagnostic\nsettings', 'Configurações\nde diagnóstico', 'Configuración\nde diagnóstico')[L], 13, 800, C['amber'][1])
    for i in range(3):
        b += arrow(330, 107 + i * 110, 370, 205)
    dst = [('slate', T('Log Analytics', 'Log Analytics', 'Log Analytics'), T('KQL, workbooks, alerts,\nMicrosoft Sentinel', 'KQL, pastas de trabalho,\nalertas, Microsoft Sentinel', 'KQL, libros, alertas,\nMicrosoft Sentinel')),
           ('rose', T('Storage account', 'Conta de armazenamento', 'Cuenta de almacenamiento'), T('cheap long-term\narchive for audits', 'arquivo barato de\nlongo prazo', 'archivo barato a\nlargo plazo')),
           ('blue', T('Event Hubs', 'Hubs de Eventos', 'Event Hubs'), T('stream to another\nSIEM or tool', 'enviar a outro\nSIEM ou ferramenta', 'enviar a otro\nSIEM o herramienta'))]
    for i, (col, n, d) in enumerate(dst):
        y = 60 + i * 110
        b += arrow(550, 205, 590, 107 + i * 110)
        b += box(590, y, 300, 94, col, 10) + text(740, y + 30, n[L], 13, 800, C[col][1]) + text(740, y + 58, d[L], 10, 700, INK)
    b += text(W / 2, 404, T('In the portals, Entra keeps logs for 7 days (free) or 30 days (P1/P2): export what you need to keep.', 'Nos portais, o Entra guarda os logs por 7 dias (gratuito) ou 30 dias (P1/P2): exporte o que precisa guardar.', 'En los portales, Entra guarda los registros 7 días (gratis) o 30 días (P1/P2): exporte lo que deba conservar.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch18_kql(L):
    title = T('Reading a KQL query', 'Lendo uma consulta KQL', 'Leer una consulta KQL')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', 'SigninLogs', T('start from a table', 'comece por uma tabela', 'empiece por una tabla')),
             ('blue', '| where', T('keep the rows you\nwant (time, result)', 'fique com as linhas\nque quer (tempo, resultado)', 'quédese con las filas\nque quiere (tiempo, resultado)')),
             ('green', '| summarize', T('count or group\n(by user, app, code)', 'conte ou agrupe\n(por usuário, app, código)', 'cuente o agrupe\n(por usuario, app, código)')),
             ('amber', '| order by', T('sort, biggest first', 'ordene, maiores primeiro', 'ordene, primero lo mayor')),
             ('violet', '| render', T('chart it, or pin it\nto a workbook', 'faça um gráfico ou fixe\nnuma pasta de trabalho', 'haga un gráfico o fíjelo\nen un libro'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 176
        b += box(x, 60, 160, 160, col, 12) + text(x + 80, 96, n, 14, 800, C[col][1], mono=True) + text(x + 80, 146, d[L], 10, 700, INK)
        if i < 4:
            b += arrow(x + 160, 140, x + 176, 140)
    b += box(30, 246, 860, 110, 'slate', 12)
    q = ['SigninLogs', '| where TimeGenerated > ago(1d) and ResultType != "0"', '| summarize Failures = count() by UserPrincipalName, ResultType', '| order by Failures desc']
    for i, line in enumerate(q):
        b += text(50, 276 + i * 22, line, 12, 700, INK, mono=True, anchor='start')
    return svg(W, H, b, title)


def v5_ch18_analytics(L):
    title = T('Endpoint analytics: measuring the user experience', 'Análise de ponto de extremidade: medindo a experiência do usuário', 'Análisis de puntos de conexión: medir la experiencia del usuario')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Startup performance', 'Desempenho da inicialização', 'Rendimiento de arranque'), T('boot and sign-in times;\nstartup processes and\nGroup Policy delays', 'tempos de inicialização e\nlogin; processos de início\ne atrasos de GPO', 'tiempos de arranque e\ninicio de sesión; procesos\nde inicio y retrasos de GPO')),
             ('green', T('App reliability', 'Confiabilidade de apps', 'Fiabilidad de apps'), T('app crashes and hangs\nby app, version, model\nand OS', 'travamentos e falhas por\napp, versão, modelo\ne sistema', 'bloqueos y cierres por\napp, versión, modelo\ny sistema')),
             ('violet', T('Work from anywhere', 'Trabalho em qualquer lugar', 'Trabajo desde cualquier lugar'), T('readiness for cloud\nmanagement, identity,\nprovisioning and Windows', 'prontidão para gestão na\nnuvem, identidade,\nprovisionamento e Windows', 'preparación para gestión en\nla nube, identidad,\naprovisionamiento y Windows')),
             ('amber', T('Battery health', 'Saúde da bateria', 'Estado de la batería'), T('capacity and runtime;\nfind laptops whose\nbatteries need replacing', 'capacidade e autonomia;\nnotebooks cuja bateria\nprecisa de troca', 'capacidad y autonomía;\nportátiles cuya batería\nhay que cambiar')),
             ('slate', T('Resource performance', 'Desempenho de recursos', 'Rendimiento de recursos'), T('CPU and memory pressure;\ndevices that need an\nupgrade', 'pressão de CPU e memória;\ndispositivos que precisam\nde upgrade', 'presión de CPU y memoria;\ndispositivos que necesitan\nmejora')),
             ('rose', T('Anomalies and queries', 'Anomalias e consultas', 'Anomalías y consultas'), T('spikes after a change;\ndevice and multi-device\nqueries in real time', 'picos depois de uma mudança;\nconsultas de dispositivo e\nde vários em tempo real', 'picos tras un cambio;\nconsultas de dispositivo y\nde varios en tiempo real'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = 60 + r * 170
        b += box(x, y, 268, 150, col, 12) + text(x + 134, y + 34, n[L], 13, 800, C[col][1], wrapn=30) + text(x + 134, y + 80, d[L], 11, 700, INK)
    b += text(W / 2, 404, T('Scores compare your devices with a baseline; the details show which models, apps or settings to fix.', 'As pontuações comparam os seus dispositivos com uma linha de base; os detalhes mostram o que corrigir.', 'Las puntuaciones comparan sus dispositivos con una línea base; los detalles muestran qué corregir.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch18_reports(L):
    title = T('Intune reports for daily operations', 'Relatórios do Intune para a operação diária', 'Informes de Intune para la operación diaria')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('Device compliance', 'Conformidade', 'Cumplimiento'), T('noncompliant devices and the settings that fail; devices without a compliance policy', 'dispositivos fora de conformidade e as configurações que falham; dispositivos sem política', 'dispositivos no conformes y los ajustes que fallan; dispositivos sin directiva')),
            ('blue', T('Configuration', 'Configuração', 'Configuración'), T('profile status per device and per setting: succeeded, error, conflict, not applicable', 'status por dispositivo e por configuração: êxito, erro, conflito, não aplicável', 'estado por dispositivo y por ajuste: correcto, error, conflicto, no aplicable')),
            ('violet', T('Apps', 'Apps', 'Apps'), T('install status per app, device and user, with error codes', 'status de instalação por app, dispositivo e usuário, com códigos de erro', 'estado de instalación por app, dispositivo y usuario, con códigos de error')),
            ('amber', T('Updates', 'Atualizações', 'Actualizaciones'), T('Windows quality and feature update status, Autopatch reports, Apple and Android updates', 'status das atualizações do Windows, relatórios do Autopatch, atualizações Apple e Android', 'estado de actualizaciones de Windows, informes de Autopatch, actualizaciones Apple y Android')),
            ('rose', T('Endpoint security', 'Segurança', 'Seguridad'), T('antivirus, firewall, encryption, attack surface reduction and Defender onboarding', 'antivírus, firewall, criptografia, redução da superfície de ataque e integração do Defender', 'antivirus, firewall, cifrado, reducción de la superficie de ataque e incorporación a Defender')),
            ('slate', T('Audit', 'Auditoria', 'Auditoría'), T('who changed which policy, assignment or device action, and when', 'quem mudou qual política, atribuição ou ação de dispositivo, e quando', 'quién cambió qué directiva, asignación o acción de dispositivo, y cuándo'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v5_ch18_auto(L):
    title = T('Ways to automate identity and device work', 'Formas de automatizar o trabalho com identidades e dispositivos', 'Formas de automatizar el trabajo con identidades y dispositivos')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Microsoft Graph', 'Microsoft Graph', 'Microsoft Graph'), T('one API for Entra, Intune and Microsoft 365; paging with @odata.nextLink; least-privilege permissions', 'uma API para Entra, Intune e Microsoft 365; paginação com @odata.nextLink; permissões mínimas', 'una API para Entra, Intune y Microsoft 365; paginación con @odata.nextLink; permisos mínimos')),
            ('violet', T('Graph PowerShell SDK', 'Graph PowerShell SDK', 'Graph PowerShell SDK'), T('the Microsoft.Graph modules replace the retired AzureAD and MSOnline modules', 'os módulos Microsoft.Graph substituem os módulos AzureAD e MSOnline aposentados', 'los módulos Microsoft.Graph sustituyen a los módulos AzureAD y MSOnline retirados')),
            ('green', T('Azure Automation and Functions', 'Azure Automation e Functions', 'Azure Automation y Functions'), T('scheduled runbooks and functions with a managed identity: no stored secrets', 'runbooks e funções agendados com identidade gerenciada: sem segredos guardados', 'runbooks y funciones programados con una identidad administrada: sin secretos guardados')),
            ('amber', T('Logic Apps and Power Automate', 'Logic Apps e Power Automate', 'Logic Apps y Power Automate'), T('low-code flows; custom extensions in access packages and lifecycle workflows', 'fluxos low-code; extensões personalizadas em pacotes de acesso e fluxos de ciclo de vida', 'flujos low-code; extensiones personalizadas en paquetes de acceso y flujos de ciclo de vida')),
            ('slate', T('Remediations', 'Correções', 'Correcciones'), T('detect and fix scripts on Windows devices, on a schedule or on demand', 'scripts de detecção e correção em dispositivos Windows, agendados ou sob demanda', 'scripts de detección y corrección en dispositivos Windows, programados o a petición')),
            ('rose', T('AI assistants', 'Assistentes de IA', 'Asistentes de IA'), T('Copilot and MCP tools query Entra and Intune data; a person approves every change', 'Copilot e ferramentas MCP consultam dados do Entra e Intune; uma pessoa aprova cada mudança', 'Copilot y herramientas MCP consultan datos de Entra e Intune; una persona aprueba cada cambio'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


FIGS.update({'v5-ch18-sources': v5_ch18_sources, 'v5-ch18-kql': v5_ch18_kql, 'v5-ch18-analytics': v5_ch18_analytics, 'v5-ch18-reports': v5_ch18_reports, 'v5-ch18-auto': v5_ch18_auto})


def v5_ch19_layers(L):
    title = T('Where is the problem? Five layers to check', 'Onde está o problema? Cinco camadas para conferir', '¿Dónde está el problema? Cinco capas que revisar')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Identity', 'Identidade', 'Identidad'), T('account state, password, MFA methods, risk, sync from AD; first look: the sign-in log', 'estado da conta, senha, métodos de MFA, risco, sincronização do AD; primeiro: o log de entrada', 'estado de la cuenta, contraseña, métodos de MFA, riesgo, sincronización con AD; primero: el registro de inicio de sesión')),
            ('green', T('Device', 'Dispositivo', 'Dispositivo'), T('join and registration, enrollment, compliance, PRT; first look: dsregcmd /status and the Intune device page', 'ingresso e registro, inscrição, conformidade, PRT; primeiro: dsregcmd /status e a página do dispositivo', 'unión y registro, inscripción, cumplimiento, PRT; primero: dsregcmd /status y la página del dispositivo')),
            ('rose', T('Policy', 'Política', 'Directiva'), T('Conditional Access, configuration, assignments and filters; first look: What If and policy status', 'Acesso Condicional, configuração, atribuições e filtros; primeiro: What If e o status da política', 'acceso condicional, configuración, asignaciones y filtros; primero: What If y el estado de la directiva')),
            ('amber', T('Network', 'Rede', 'Red'), T('proxies, TLS inspection, required endpoints, DNS; first look: can the device reach the service?', 'proxies, inspeção TLS, endpoints necessários, DNS; primeiro: o dispositivo alcança o serviço?', 'proxies, inspección TLS, puntos de conexión necesarios, DNS; primero: ¿llega el dispositivo al servicio?')),
            ('violet', T('App', 'App', 'App'), T('licence, assignment, consent, install and detection, SSO; first look: the app\'s logs and assignment', 'licença, atribuição, consentimento, instalação e detecção, SSO; primeiro: logs e atribuição do app', 'licencia, asignación, consentimiento, instalación y detección, SSO; primero: registros y asignación de la app'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    b += text(W / 2, 384, T('Find the layer first; the fix is usually obvious once you know where to look.', 'Ache primeiro a camada; a correção costuma ficar óbvia quando você sabe onde olhar.', 'Encuentre primero la capa; el arreglo suele ser evidente cuando sabe dónde mirar.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch19_ca(L):
    title = T('Troubleshooting a blocked sign-in', 'Solucionando um login bloqueado', 'Resolver un inicio de sesión bloqueado')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('1. Find it', '1. Achar', '1. Buscar'), T('the sign-in in the log:\nuser, app, time,\nerror code', 'a entrada no log:\nusuário, app, horário,\ncódigo de erro', 'el inicio en el registro:\nusuario, app, hora,\ncódigo de error')),
             ('blue', T('2. Read CA', '2. Ler o AC', '2. Leer el AC'), T('Conditional Access tab:\nwhich policy failed\nand which control', 'aba Acesso Condicional:\nque política falhou\ne qual controle', 'pestaña Acceso condicional:\nqué directiva falló\ny qué control')),
             ('green', T('3. What If', '3. What If', '3. What If'), T('simulate the user, app,\ndevice and location\nto test a fix', 'simular usuário, app,\ndispositivo e local\npara testar a correção', 'simular usuario, app,\ndispositivo y ubicación\npara probar un arreglo')),
             ('amber', T('4. Check state', '4. Ver o estado', '4. Ver el estado'), T('device compliant and\nregistered? MFA method\nregistered? risk?', 'dispositivo em conformidade\ne registrado? método de\nMFA? risco?', '¿dispositivo conforme y\nregistrado? ¿método de\nMFA? ¿riesgo?')),
             ('violet', T('5. Fix and verify', '5. Corrigir', '5. Corregir'), T('fix the cause, not the\npolicy; sign in again\nand check the log', 'corrigir a causa, não\na política; entrar de\nnovo e ver o log', 'arreglar la causa, no\nla directiva; volver a\nentrar y ver el registro'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 176
        b += box(x, 60, 160, 200, col, 12) + text(x + 80, 92, n[L], 14, 800, C[col][1]) + text(x + 80, 146, d[L], 10, 700, INK)
        if i < 4:
            b += arrow(x + 160, 160, x + 176, 160)
    b += box(30, 288, 860, 104, 'rose', 12) + text(W / 2, 318, T('Avoid the quick "fix"', 'Evite a "correção" rápida', 'Evite el "arreglo" rápido')[L], 13, 800, C['rose'][1])
    b += text(W / 2, 344, T('excluding the user from the policy hides the problem and leaves a gap; use a time-limited exception\nonly when needed, and record it', 'excluir o usuário da política esconde o problema e deixa uma brecha; use uma exceção com prazo\nsó quando preciso, e registre-a', 'excluir al usuario de la directiva oculta el problema y deja un hueco; use una excepción con plazo\nsolo cuando haga falta, y regístrela')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch19_win(L):
    title = T('Windows management troubleshooting tools', 'Ferramentas para solucionar o gerenciamento do Windows', 'Herramientas para resolver la administración de Windows')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', 'dsregcmd /status', T('join state, device\nauthentication and the\nPrimary Refresh Token', 'estado de ingresso,\nautenticação do dispositivo\ne o Primary Refresh Token', 'estado de unión,\nautenticación del dispositivo\ny el Primary Refresh Token')),
             ('green', T('MDM diagnostics', 'Diagnóstico MDM', 'Diagnóstico MDM'), T('Access work or school ›\nExport management log\nfiles: policies and errors', 'Acessar trabalho ou escola ›\nExportar arquivos de log:\npolíticas e erros', 'Acceso al trabajo o escuela ›\nExportar archivos de registro:\ndirectivas y errores')),
             ('violet', T('Event Viewer', 'Visualizador de Eventos', 'Visor de eventos'), T('DeviceManagement-Enterprise-\nDiagnostics-Provider\n› Admin', 'DeviceManagement-Enterprise-\nDiagnostics-Provider\n› Admin', 'DeviceManagement-Enterprise-\nDiagnostics-Provider\n› Admin')),
             ('amber', T('IME logs', 'Logs do IME', 'Registros de IME'), T('ProgramData\\Microsoft\\\nIntuneManagementExtension\\Logs:\nWin32 apps and scripts', 'ProgramData\\Microsoft\\\nIntuneManagementExtension\\Logs:\napps Win32 e scripts', 'ProgramData\\Microsoft\\\nIntuneManagementExtension\\Logs:\napps Win32 y scripts')),
             ('slate', 'mdmdiagnosticstool', T('-area Autopilot;\nDeviceEnrollment: a zip\nfor Autopilot problems', '-area Autopilot;\nDeviceEnrollment: um zip\npara problemas do Autopilot', '-area Autopilot;\nDeviceEnrollment: un zip\npara problemas de Autopilot')),
             ('rose', T('Collect diagnostics', 'Coletar diagnósticos', 'Recopilar diagnósticos'), T('Intune remote action:\nlogs and registry keys\nuploaded to the portal', 'ação remota do Intune:\nlogs e chaves do registro\nenviados ao portal', 'acción remota de Intune:\nregistros y claves del\nregistro subidos al portal'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = 60 + r * 170
        nm = n if isinstance(n, str) else n[L]
        b += box(x, y, 268, 150, col, 12) + text(x + 134, y + 34, nm, 13, 800, C[col][1], mono=isinstance(n, str)) + text(x + 134, y + 80, d[L], 11, 700, INK)
    b += text(W / 2, 404, T('Collect logs before you reset or re-enroll: a wipe also wipes the evidence.', 'Colete os logs antes de redefinir ou registrar de novo: apagar também apaga as evidências.', 'Recopile los registros antes de restablecer o reinscribir: borrar también borra las pruebas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch19_comp(L):
    title = T('Why does a device show as not compliant?', 'Por que um dispositivo aparece fora de conformidade?', '¿Por qué un dispositivo aparece como no conforme?')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', T('A setting fails', 'Uma configuração falha', 'Un ajuste falla'), T('the per-setting report shows which: OS version, encryption, password, Defender risk', 'o relatório por configuração mostra qual: versão do sistema, criptografia, senha, risco', 'el informe por ajuste muestra cuál: versión del sistema, cifrado, contraseña, riesgo')),
            ('amber', T('No policy assigned', 'Sem política atribuída', 'Sin directiva asignada'), T('the tenant setting decides: devices with no compliance policy are compliant or not compliant', 'o ajuste do locatário decide: dispositivos sem política ficam em conformidade ou não', 'el ajuste del inquilino decide: los dispositivos sin directiva son conformes o no')),
            ('slate', T('Not checked in', 'Sem check-in', 'Sin registrarse'), T('after the validity period (30 days by default) without check-in, the device turns noncompliant', 'depois do período de validade (30 dias por padrão) sem check-in, o dispositivo sai de conformidade', 'tras el periodo de validez (30 días por defecto) sin registrarse, deja de ser conforme')),
            ('blue', T('Grace period', 'Período de carência', 'Periodo de gracia'), T('marked noncompliant after the grace period set in the actions for noncompliance', 'marcado fora de conformidade depois da carência definida nas ações', 'se marca no conforme tras el periodo de gracia fijado en las acciones')),
            ('violet', T('Entra doesn\'t see it', 'O Entra não vê', 'Entra no lo ve'), T('compliant in Intune but the device record in Entra is a different one, or the PRT is missing', 'em conformidade no Intune, mas o registro no Entra é outro, ou falta o PRT', 'conforme en Intune, pero el registro en Entra es otro, o falta el PRT')),
            ('green', T('User vs device', 'Usuário vs dispositivo', 'Usuario o dispositivo'), T('policies assigned to users apply on every device they enroll; check the right target', 'políticas atribuídas a usuários valem em cada dispositivo deles; confira o alvo', 'las directivas asignadas a usuarios se aplican en cada dispositivo suyo; revise el destino'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v5_ch19_sync(L):
    title = T('Hybrid identity: where sync problems hide', 'Identidade híbrida: onde se escondem os problemas de sincronização', 'Identidad híbrida: dónde se esconden los problemas de sincronización')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 70, 220, 150, 'slate', 12) + text(140, 104, 'Active Directory', 14, 800, C['slate'][1]) + text(140, 150, T('users, groups,\ndevices, attributes', 'usuários, grupos,\ndispositivos, atributos', 'usuarios, grupos,\ndispositivos, atributos')[L], 11, 700, INK)
    b += arrow(250, 145, 350, 145)
    b += box(350, 70, 220, 150, 'amber', 12) + text(460, 104, T('Connect Sync\nor Cloud Sync', 'Connect Sync\nou Cloud Sync', 'Connect Sync\no Cloud Sync')[L], 14, 800, C['amber'][1]) + text(460, 168, T('scope, rules,\nevery 30 minutes', 'escopo, regras,\na cada 30 minutos', 'ámbito, reglas,\ncada 30 minutos')[L], 11, 700, INK)
    b += arrow(570, 145, 670, 145)
    b += box(670, 70, 220, 150, 'blue', 12) + text(780, 104, 'Microsoft Entra ID', 14, 800, C['blue'][1]) + text(780, 150, T('cloud objects,\nsign-in, licences', 'objetos na nuvem,\nlogin, licenças', 'objetos en la nube,\ninicio de sesión, licencias')[L], 11, 700, INK)
    b += box(30, 246, 860, 130, 'rose', 12) + text(W / 2, 274, T('Common causes and tools', 'Causas comuns e ferramentas', 'Causas habituales y herramientas')[L], 13, 800, C['rose'][1])
    b += text(W / 2, 316, T('object outside the sync scope (OU or group filter) · duplicate UPN or proxy address · attribute errors\npassword hash sync stopped · device not in scope for hybrid join\nsync errors report and Microsoft Entra Connect Health · Start-ADSyncSyncCycle -PolicyType Delta', 'objeto fora do escopo (filtro de UO ou grupo) · UPN ou endereço proxy duplicado · erros de atributo\nsincronização de hash de senha parada · dispositivo fora do escopo do ingresso híbrido\nrelatório de erros de sincronização e Microsoft Entra Connect Health · Start-ADSyncSyncCycle -PolicyType Delta', 'objeto fuera del ámbito (filtro de UO o grupo) · UPN o dirección proxy duplicados · errores de atributos\nsincronización de hash de contraseña detenida · dispositivo fuera del ámbito de la unión híbrida\ninforme de errores de sincronización y Microsoft Entra Connect Health · Start-ADSyncSyncCycle -PolicyType Delta')[L], 10, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v5-ch19-layers': v5_ch19_layers, 'v5-ch19-ca': v5_ch19_ca, 'v5-ch19-win': v5_ch19_win, 'v5-ch19-comp': v5_ch19_comp, 'v5-ch19-sync': v5_ch19_sync})


def v5_ch20_exams(L):
    title = T('The four exams this volume prepares you for', 'As quatro provas para as quais este volume prepara', 'Los cuatro exámenes para los que prepara este volumen')[L]
    W, H = 920, 360; b = text(W / 2, 30, title, 19, 700)
    cols = [('blue', 'MD-102', T('Endpoint Administrator\nAssociate\n\n100 minutes\npass mark 700 of 1000\nrenew yearly, free\nonline assessment', 'Endpoint Administrator\nAssociate\n\n100 minutos\nnota 700 de 1000\nrenovação anual gratuita\npor avaliação on-line', 'Endpoint Administrator\nAssociate\n\n100 minutos\naprobado 700 de 1000\nrenovación anual gratuita\ncon evaluación en línea')),
            ('violet', 'SC-300', T('Identity and Access\nAdministrator Associate\n\n100 minutes\npass mark 700 of 1000\nrenew yearly, free\nonline assessment', 'Identity and Access\nAdministrator Associate\n\n100 minutos\nnota 700 de 1000\nrenovação anual gratuita\npor avaliação on-line', 'Identity and Access\nAdministrator Associate\n\n100 minutos\naprobado 700 de 1000\nrenovación anual gratuita\ncon evaluación en línea')),
            ('green', 'Apple Device Support', T('Apple Certified\nSupport Professional\n\nabout 2 hours\nabout 80 scored questions\nbased on iOS 27, iPadOS 27\nand macOS Golden Gate', 'Apple Certified\nSupport Professional\n\ncerca de 2 horas\ncerca de 80 questões\nbaseada no iOS 27, iPadOS 27\ne macOS Golden Gate', 'Apple Certified\nSupport Professional\n\nunas 2 horas\nunas 80 preguntas\nbasado en iOS 27, iPadOS 27\ny macOS Golden Gate')),
            ('amber', 'Apple Deployment\nand Management', T('Apple Certified\nIT Professional\n\nabout 2 hours\nbuilds on Device Support\nsame OS versions;\nlocalized from 28 Jan 2027', 'Apple Certified\nIT Professional\n\ncerca de 2 horas\nparte do Device Support\nmesmas versões; traduzida\na partir de 28/01/2027', 'Apple Certified\nIT Professional\n\nunas 2 horas\nparte de Device Support\nmismas versiones; traducido\ndesde el 28/01/2027'))]
    for i, (col, n, d) in enumerate(cols):
        x = 30 + i * 220
        b += box(x, 60, 200, 250, col, 12) + text(x + 100, 92, n, 14, 800, C[col][1]) + text(x + 100, 176, d[L], 11, 700, INK)
    b += text(W / 2, 340, T('Details change: always check the official exam page and objectives before you book.', 'Os detalhes mudam: sempre confira a página oficial e os objetivos antes de agendar.', 'Los detalles cambian: compruebe siempre la página oficial y los objetivos antes de reservar.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch20_map(L):
    title = T('Which chapters cover each exam', 'Que capítulos cobrem cada prova', 'Qué capítulos cubren cada examen')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', 'MD-102', T('chapters 1, 6-11 (enrollment, Windows, configuration, compliance, updates, apps), the Intune parts of 12-15, 18 and 19', 'capítulos 1, 6-11 (inscrição, Windows, configuração, conformidade, atualizações, apps), partes do Intune dos 12-15, 18 e 19', 'capítulos 1, 6-11 (inscripción, Windows, configuración, cumplimiento, actualizaciones, apps), partes de Intune de 12-15, 18 y 19')),
            ('violet', 'SC-300', T('chapters 2-5 (tenant, hybrid, authentication, Conditional Access, GSA), 16, 17, 18 and 19', 'capítulos 2-5 (locatário, híbrido, autenticação, Acesso Condicional, GSA), 16, 17, 18 e 19', 'capítulos 2-5 (inquilino, híbrido, autenticación, acceso condicional, GSA), 16, 17, 18 y 19')),
            ('green', 'Apple Device Support', T('chapters 12 and 14 (Apple platforms, support and troubleshooting), with 13 for context', 'capítulos 12 e 14 (plataformas Apple, suporte e solução de problemas), com o 13 de contexto', 'capítulos 12 y 14 (plataformas Apple, soporte y resolución de problemas), con el 13 de contexto')),
            ('amber', T('Apple Deployment and Management', 'Apple Deployment and Management', 'Apple Deployment and Management'), T('chapters 12 and 13 (Apple Business, ADE, apps, lifecycle), with 14 and the Apple parts of 6, 9 and 10', 'capítulos 12 e 13 (Apple Business, ADE, apps, ciclo de vida), com o 14 e as partes Apple dos 6, 9 e 10', 'capítulos 12 y 13 (Apple Business, ADE, apps, ciclo de vida), con el 14 y las partes Apple de 6, 9 y 10'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n if isinstance(n, str) else n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    b += text(W / 2, 314, T('Chapter 20 and the review questions of every chapter apply to all four.', 'O capítulo 20 e as questões de revisão de todos os capítulos valem para as quatro.', 'El capítulo 20 y las preguntas de repaso de todos los capítulos sirven para los cuatro.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v5_ch20_plan(L):
    title = T('A ten-week plan per exam', 'Um plano de dez semanas por prova', 'Un plan de diez semanas por examen')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Weeks 1-4: learn', 'Semanas 1-4: aprender', 'Semanas 1-4: aprender'), T('read the chapters for\nthe exam, do every\nlab, make flash cards', 'ler os capítulos da\nprova, fazer todos os\nlabs, criar flashcards', 'leer los capítulos del\nexamen, hacer todos los\nlabs, crear tarjetas')),
             ('green', T('Weeks 5-7: practise', 'Semanas 5-7: praticar', 'Semanas 5-7: practicar'), T('a lab tenant and test\ndevices; redo labs from\nmemory; break and fix', 'um locatário de teste e\ndispositivos; refazer\nlabs de memória', 'un inquilino de prueba y\ndispositivos; rehacer\nlabs de memoria')),
             ('amber', T('Weeks 8-9: test', 'Semanas 8-9: testar', 'Semanas 8-9: evaluar'), T('timed practice exams;\nmistake log; study the\nweak, heavy domains', 'simulados com tempo;\nlog de erros; estudar\nos domínios fracos', 'exámenes cronometrados;\nregistro de errores;\nestudiar lo débil')),
             ('violet', T('Week 10: exam', 'Semana 10: prova', 'Semana 10: examen'), T('light review of the\nmistake log; check\nID and booking; sleep', 'revisão leve do log de\nerros; conferir ID e\nagendamento; dormir', 'repaso ligero del\nregistro; comprobar\nID y reserva; dormir'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 222
        b += box(x, 60, 200, 210, col, 12) + text(x + 100, 94, n[L], 13, 800, C[col][1], wrapn=22) + text(x + 100, 160, d[L], 11, 700, INK)
        if i < 3:
            b += arrow(x + 200, 165, x + 222, 165)
    b += box(30, 292, 860, 64, 'slate', 12) + text(W / 2, 330, T('Ready when you score 85% or more on practice questions you have never seen, and can explain every wrong option.', 'Pronto quando tirar 85% ou mais em questões nunca vistas e souber explicar cada opção errada.', 'Listo cuando saque un 85 % o más en preguntas nunca vistas y sepa explicar cada opción incorrecta.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v5_ch20_day(L):
    title = T('Question types and how to handle them', 'Tipos de questão e como lidar com eles', 'Tipos de pregunta y cómo afrontarlos')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Multiple choice', 'Múltipla escolha', 'Opción múltiple'), T('read the last sentence first; watch for BEST, FIRST, LEAST and "minimize administrative effort"', 'leia a última frase primeiro; atenção a MELHOR, PRIMEIRO, MENOS e "minimizar o esforço"', 'lea primero la última frase; atención a MEJOR, PRIMERO, MENOS y "minimizar el esfuerzo"')),
            ('violet', T('Multiple select', 'Seleção múltipla', 'Selección múltiple'), T('the question says how many to choose; each must be true on its own', 'a questão diz quantas escolher; cada uma precisa ser verdadeira sozinha', 'la pregunta dice cuántas elegir; cada una debe ser cierta por sí sola')),
            ('green', T('Drag and drop, ordering', 'Arrastar e soltar, ordenar', 'Arrastrar y soltar, ordenar'), T('steps in the right order, settings to the right place; not every option is used', 'passos na ordem certa, configurações no lugar certo; nem toda opção é usada', 'pasos en el orden correcto, ajustes en su sitio; no se usan todas las opciones')),
            ('amber', T('Case studies', 'Estudos de caso', 'Casos prácticos'), T('read the requirements and constraints tabs first; answers must fit this company', 'leia primeiro as abas de requisitos e restrições; as respostas devem servir a esta empresa', 'lea primero las pestañas de requisitos y restricciones; las respuestas deben encajar en esta empresa')),
            ('rose', T('Series that lock', 'Séries que travam', 'Series que se bloquean'), T('"does this solution meet the goal?" items can\'t be revisited: decide before moving on', 'itens "esta solução atende ao objetivo?" não podem ser revistos: decida antes de seguir', 'las preguntas "¿cumple la solución el objetivo?" no se pueden revisar: decida antes de seguir')),
            ('slate', T('Time', 'Tempo', 'Tiempo'), T('about a minute per question; flag and move on; never leave one blank', 'cerca de um minuto por questão; marque e siga; nunca deixe em branco', 'un minuto por pregunta aproximadamente; marque y siga; nunca deje una en blanco'))]
    for i, (col, n, d) in enumerate(rows):
        y = 52 + i * 62
        b += box(30, y, 860, 54, col, 8) + text(46, y + 23, n[L], 13, 800, C[col][1], anchor='start') + text(46, y + 43, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v5_ch20_careers(L):
    title = T('Modern workplace career paths', 'Carreiras em modern workplace', 'Carreras en modern workplace')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Endpoint administrator', 'Administrador de endpoints', 'Administrador de endpoints'), T('Intune, Autopilot, updates,\napps; next: modern workplace\nengineer, MS-102', 'Intune, Autopilot, atualizações,\napps; depois: engenheiro de\nmodern workplace, MS-102', 'Intune, Autopilot, actualizaciones,\napps; después: ingeniero de\nmodern workplace, MS-102')),
             ('violet', T('Identity administrator', 'Administrador de identidade', 'Administrador de identidades'), T('Entra, Conditional Access,\ngovernance; next: IAM\nengineer, SC-100', 'Entra, Acesso Condicional,\ngovernança; depois:\nengenheiro de IAM, SC-100', 'Entra, acceso condicional,\ngobernanza; después:\ningeniero de IAM, SC-100')),
             ('green', T('Apple and Mac administrator', 'Administrador Apple e Mac', 'Administrador de Apple y Mac'), T('Apple Business, ADE, macOS,\niOS; next: Apple Certified IT\nProfessional, Jamf or Intune', 'Apple Business, ADE, macOS,\niOS; depois: Apple Certified IT\nProfessional, Jamf ou Intune', 'Apple Business, ADE, macOS,\niOS; después: Apple Certified IT\nProfessional, Jamf o Intune')),
             ('amber', T('Modern workplace engineer', 'Engenheiro de modern workplace', 'Ingeniero de modern workplace'), T('designs and automates\ndevices, identity and\nMicrosoft 365 together', 'desenha e automatiza\ndispositivos, identidade\ne Microsoft 365 juntos', 'diseña y automatiza\ndispositivos, identidad\ny Microsoft 365 juntos')),
             ('rose', T('Security operations', 'Operações de segurança', 'Operaciones de seguridad'), T('Defender, Sentinel, incident\nresponse; next: SC-200,\nthen Volume 3 topics', 'Defender, Sentinel, resposta\na incidentes; depois: SC-200,\ntemas do Volume 3', 'Defender, Sentinel, respuesta\na incidentes; después: SC-200,\ntemas del Volumen 3')),
             ('slate', T('Architect', 'Arquiteto', 'Arquitecto'), T('end-to-end design across\nidentity, devices, cloud\nand security (Volume 7)', 'desenho ponta a ponta de\nidentidade, dispositivos,\nnuvem e segurança (Volume 7)', 'diseño integral de\nidentidad, dispositivos,\nnube y seguridad (Volumen 7)'))]
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = 60 + r * 170
        b += box(x, y, 268, 150, col, 12) + text(x + 134, y + 34, n[L], 13, 800, C[col][1], wrapn=30) + text(x + 134, y + 80, d[L], 11, 700, INK)
    b += text(W / 2, 404, T('Most people start at the service desk; the labs in this book are your first portfolio.', 'A maioria começa no service desk; os labs deste livro são o seu primeiro portfólio.', 'La mayoría empieza en el service desk; los labs de este libro son su primer portafolio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v5-ch20-exams': v5_ch20_exams, 'v5-ch20-map': v5_ch20_map, 'v5-ch20-plan': v5_ch20_plan, 'v5-ch20-day': v5_ch20_day, 'v5-ch20-careers': v5_ch20_careers})
