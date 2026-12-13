# TechQuest Library, Volume 3 (Security) figures.
# Executed inside tools/figures.py after figures_v2.py, so it shares T, box, text, arrow, svg, C, INK, MUTED, LINE, FIGS, _node, _line.


def v3_ch01_cia(L):
    title = T('The CIA triad and its companions', 'A tríade CIA e seus complementos', 'La tríada CIA y sus complementos')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    pts = [(300, 90, 'blue', T('Confidentiality', 'Confidencialidade', 'Confidencialidad'), T('Only the right people can read it', 'Só as pessoas certas podem ler', 'Solo las personas correctas pueden leerlo'), T('encryption · access control', 'criptografia · controle de acesso', 'cifrado · control de acceso')),
           (140, 330, 'teal', T('Integrity', 'Integridade', 'Integridad'), T('It hasn\'t been changed without permission', 'Não foi alterado sem permissão', 'No se ha cambiado sin permiso'), T('hashing · signatures', 'hash · assinaturas', 'hash · firmas')),
           (460, 330, 'amber', T('Availability', 'Disponibilidade', 'Disponibilidad'), T('It works when people need it', 'Funciona quando as pessoas precisam', 'Funciona cuando se necesita'), T('redundancy · backups', 'redundância · backups', 'redundancia · copias'))]
    b += f"<polygon points='300,130 160,310 440,310' fill='none' stroke='{LINE}' stroke-width='3'/>"
    for x, y, c, n, d, e in pts:
        b += box(x - 120, y - 38, 240, 82, c, 12) + text(x, y - 12, n[L], 15, 800, C[c][1]) + text(x, y + 10, d[L], 11, 700, INK) + text(x, y + 30, e[L], 10, 700, MUTED)
    b += text(300, 245, 'CIA', 26, 800, MUTED)
    ex = [('violet', T('Non-repudiation', 'Não repúdio', 'No repudio'), T('The sender can\'t deny it: digital signatures, logs', 'O remetente não pode negar: assinaturas digitais, logs', 'El emisor no puede negarlo: firmas digitales, registros')),
          ('rose', T('Authentication', 'Autenticação', 'Autenticación'), T('Prove who you are', 'Prove quem você é', 'Demuestra quién eres')),
          ('green', T('Authorization', 'Autorização', 'Autorización'), T('Decide what you may do', 'Decida o que você pode fazer', 'Decide qué puedes hacer')),
          ('slate', T('Accounting', 'Registro (accounting)', 'Registro (accounting)'), T('Record what you did', 'Registre o que você fez', 'Registra lo que hiciste'))]
    b += text(720, 70, T('Also tested', 'Também cobrado', 'También evaluado')[L], 13, 800, INK)
    for i, (c, n, d) in enumerate(ex):
        y = 86 + i * 78
        b += box(600, y, 250, 64, c, 10) + text(616, y + 26, n[L], 13, 800, C[c][1] if c != 'slate' else INK, anchor='start') + text(616, y + 46, d[L], 10, 700, MUTED, anchor='start', wrapn=40)
    b += text(725, 412, T('Authentication + authorization + accounting = AAA', 'Autenticação + autorização + registro = AAA', 'Autenticación + autorización + registro = AAA')[L], 10, 800, MUTED)
    return svg(W, H, b, title)


def v3_ch01_controls(L):
    title = T('Security controls: categories and types', 'Controles de segurança: categorias e tipos', 'Controles de seguridad: categorías y tipos')[L]
    W, H = 900, 500; b = text(W / 2, 30, title, 19, 700)
    cats = [(T('Technical', 'Técnico', 'Técnico'), 'blue'), (T('Managerial', 'Gerencial', 'Gerencial'), 'violet'), (T('Operational', 'Operacional', 'Operativo'), 'teal'), (T('Physical', 'Físico', 'Físico'), 'amber')]
    types = [T('Preventive', 'Preventivo', 'Preventivo'), T('Deterrent', 'Dissuasivo', 'Disuasorio'), T('Detective', 'Detectivo', 'Detectivo'), T('Corrective', 'Corretivo', 'Correctivo'), T('Compensating', 'Compensatório', 'Compensatorio'), T('Directive', 'Diretivo', 'Directivo')]
    cells = [
        [T('Firewall rule', 'Regra de firewall', 'Regla de firewall'), T('Login warning banner', 'Aviso de login', 'Aviso de inicio de sesión'), T('IDS, SIEM alert', 'IDS, alerta do SIEM', 'IDS, alerta del SIEM'), T('Antivirus quarantine', 'Quarentena do antivírus', 'Cuarentena del antivirus'), T('Extra MFA on legacy app', 'MFA extra em app legado', 'MFA extra en app heredada'), T('Forced password change', 'Troca de senha forçada', 'Cambio de contraseña forzado')],
        [T('Least-privilege policy', 'Política de menor privilégio', 'Política de mínimo privilegio'), T('Disciplinary policy', 'Política disciplinar', 'Política disciplinaria'), T('Risk assessment', 'Avaliação de risco', 'Evaluación de riesgos'), T('Updated policy after incident', 'Política revisada após incidente', 'Política revisada tras incidente'), T('Separation of duties alternative', 'Alternativa à segregação de funções', 'Alternativa a la segregación de funciones'), T('Acceptable use policy', 'Política de uso aceitável', 'Política de uso aceptable')],
        [T('Change approval', 'Aprovação de mudanças', 'Aprobación de cambios'), T('Security guard patrol', 'Ronda de vigilante', 'Ronda de vigilante'), T('Log review', 'Revisão de logs', 'Revisión de registros'), T('Restore from backup', 'Restauração de backup', 'Restauración de copia'), T('Manual reconciliation', 'Conciliação manual', 'Conciliación manual'), T('Training, procedures', 'Treinamento, procedimentos', 'Formación, procedimientos')],
        [T('Door lock, fence', 'Fechadura, cerca', 'Cerradura, valla'), T('Warning sign, lighting', 'Placa de aviso, iluminação', 'Cartel de aviso, iluminación'), T('CCTV, motion sensor', 'CFTV, sensor de movimento', 'CCTV, sensor de movimiento'), T('Fire suppression', 'Supressão de incêndio', 'Extinción de incendios'), T('Guard while lock is repaired', 'Vigilante enquanto a fechadura é consertada', 'Vigilante mientras se repara la cerradura'), T('"Authorized only" sign', 'Placa "somente autorizados"', 'Cartel "solo autorizados"')]]
    x0, cw, y0, rh = 140, 126, 60, 90
    for j, t in enumerate(types):
        b += box(x0 + j * cw + 2, y0, cw - 4, 34, 'slate', 6) + text(x0 + j * cw + cw / 2, y0 + 22, t[L], 11, 800, INK)
    for i, (n, c) in enumerate(cats):
        y = y0 + 44 + i * rh
        b += box(20, y, 112, rh - 8, c, 8) + text(76, y + rh / 2, n[L], 12, 800, C[c][1])
        for j in range(6):
            b += f"<rect x='{x0 + j * cw + 2}' y='{y}' width='{cw - 4}' height='{rh - 8}' rx='6' fill='#fff' stroke='{C[c][1]}' stroke-opacity='0.35'/>"
            b += text(x0 + j * cw + cw / 2, y + rh / 2 - 6, cells[i][j][L], 10, 700, INK, wrapn=18)
    b += text(W / 2, 485, T('Category = how the control is implemented. Type = what it does. Every control has one of each.', 'Categoria = como o controle é implementado. Tipo = o que ele faz. Todo controle tem um de cada.', 'Categoría = cómo se implementa el control. Tipo = qué hace. Todo control tiene uno de cada.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v3_ch01_zerotrust(L):
    title = T('Zero trust: control plane and data plane', 'Confiança zero: plano de controle e plano de dados', 'Confianza cero: plano de control y plano de datos')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    b += f"<rect x='30' y='56' width='820' height='150' rx='14' fill='{C['violet'][0]}' stroke='{C['violet'][1]}' stroke-dasharray='6 5'/>" + text(50, 80, T('Control plane', 'Plano de controle', 'Plano de control')[L], 13, 800, C['violet'][1], anchor='start')
    b += box(300, 96, 220, 90, 'violet', 10) + text(410, 124, T('Policy engine', 'Mecanismo de política', 'Motor de políticas')[L], 13, 800, C['violet'][1]) + text(410, 144, T('decides: allow or deny', 'decide: permitir ou negar', 'decide: permitir o denegar')[L], 10, 700, INK) + text(410, 162, T('+ policy administrator', '+ administrador de política', '+ administrador de políticas')[L], 10, 700, MUTED)
    sig = [T('Identity + MFA', 'Identidade + MFA', 'Identidad + MFA'), T('Device health', 'Saúde do dispositivo', 'Estado del dispositivo'), T('Location, time, risk', 'Local, horário, risco', 'Ubicación, hora, riesgo')]
    for i, s in enumerate(sig):
        y = 96 + i * 32
        b += box(60, y, 190, 26, 'slate', 6) + text(155, y + 18, s[L], 10, 800, INK) + arrow(252, y + 13, 298, 140)
    b += box(580, 96, 240, 90, 'slate', 10) + text(700, 124, T('Adaptive identity', 'Identidade adaptativa', 'Identidad adaptativa')[L], 12, 800, INK) + text(700, 146, T('Threat scope reduction', 'Redução do escopo de ameaça', 'Reducción del alcance de amenazas')[L], 11, 700, MUTED) + text(700, 166, T('Policy-driven access', 'Acesso guiado por política', 'Acceso guiado por políticas')[L], 11, 700, MUTED)
    b += f"<rect x='30' y='226' width='820' height='150' rx='14' fill='{C['teal'][0]}' stroke='{C['teal'][1]}' stroke-dasharray='6 5'/>" + text(50, 250, T('Data plane', 'Plano de dados', 'Plano de datos')[L], 13, 800, C['teal'][1], anchor='start')
    b += box(60, 276, 170, 70, 'blue', 10) + text(145, 306, T('User / device', 'Usuário / dispositivo', 'Usuario / dispositivo')[L], 12, 800, C['blue'][1]) + text(145, 326, T('untrusted by default', 'não confiável por padrão', 'no confiable por defecto')[L], 10, 700, MUTED)
    b += box(330, 276, 180, 70, 'amber', 10) + text(420, 304, T('Policy enforcement point', 'Ponto de aplicação de política', 'Punto de aplicación de políticas')[L], 11, 800, C['amber'][1], wrapn=20) + text(420, 334, T('gateway, proxy', 'gateway, proxy', 'gateway, proxy')[L], 10, 700, MUTED)
    b += box(620, 276, 200, 70, 'green', 10) + text(720, 306, T('Resource', 'Recurso', 'Recurso')[L], 12, 800, C['green'][1]) + text(720, 326, T('implicit trust zone', 'zona de confiança implícita', 'zona de confianza implícita')[L], 10, 700, MUTED)
    b += arrow(232, 311, 328, 311) + arrow(512, 311, 618, 311) + arrow(420, 274, 410, 188) + arrow(410, 188, 420, 274)
    b += text(W / 2, 404, T('Never trust, always verify: every request is evaluated, every time, with the least access needed.', 'Nunca confie, sempre verifique: cada solicitação é avaliada, toda vez, com o mínimo de acesso necessário.', 'Nunca confíes, verifica siempre: cada solicitud se evalúa, cada vez, con el mínimo acceso necesario.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v3_ch01_layers(L):
    title = T('Defense in depth', 'Defesa em profundidade', 'Defensa en profundidad')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    rings = [(T('Policies, training, awareness', 'Políticas, treinamento, conscientização', 'Políticas, formación, concienciación'), 'slate'), (T('Physical: locks, badges, cameras', 'Físico: fechaduras, crachás, câmeras', 'Físico: cerraduras, tarjetas, cámaras'), 'amber'),
             (T('Perimeter: firewall, email filter', 'Perímetro: firewall, filtro de e-mail', 'Perímetro: firewall, filtro de correo'), 'rose'), (T('Network: segmentation, IPS, NAC', 'Rede: segmentação, IPS, NAC', 'Red: segmentación, IPS, NAC'), 'violet'),
             (T('Endpoint: EDR, patching, hardening', 'Endpoint: EDR, patches, hardening', 'Endpoint: EDR, parches, bastionado'), 'blue'), (T('Application: authN, input validation', 'Aplicação: autenticação, validação de entrada', 'Aplicación: autenticación, validación de entrada'), 'teal'),
             (T('Data', 'Dados', 'Datos'), 'green')]
    cx, cy = 300, 236
    for i, (n, c) in enumerate(rings):
        r = 190 - i * 27
        b += f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{C[c][0]}' stroke='{C[c][1]}' stroke-width='2'/>"
    b += text(cx, cy + 5, T('Data', 'Dados', 'Datos')[L], 13, 800, C['green'][1])
    for i, (n, c) in enumerate(rings[:-1]):
        y = 70 + i * 52
        b += f"<circle cx='{cx + 6}' cy='{cy - 190 + i * 27 + 12}' r='4' fill='{C[c][1]}'/>" + _line(cx + 6, cy - 190 + i * 27 + 12, 540, y + 16, C[c][1], 1.2, True)
        b += box(540, y, 310, 34, c, 8) + text(556, y + 22, n[L], 11, 800, C[c][1] if c != 'slate' else INK, anchor='start')
    b += text(695, 400, T('If one layer fails, the next one still stands.', 'Se uma camada falha, a próxima continua de pé.', 'Si una capa falla, la siguiente sigue en pie.')[L], 11, 800, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v3-ch01-cia': v3_ch01_cia, 'v3-ch01-controls': v3_ch01_controls, 'v3-ch01-zerotrust': v3_ch01_zerotrust, 'v3-ch01-layers': v3_ch01_layers})
