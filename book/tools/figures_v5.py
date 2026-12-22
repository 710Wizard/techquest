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
