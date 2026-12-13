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


def v3_ch02_symasym(L):
    title = T('Symmetric and asymmetric encryption', 'Criptografia simétrica e assimétrica', 'Cifrado simétrico y asimétrico')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    for k, (y, c, h, note) in enumerate([(60, 'blue', T('Symmetric: one shared secret key', 'Simétrica: uma chave secreta compartilhada', 'Simétrico: una clave secreta compartida'), T('Fast, for bulk data (AES-256, ChaCha20). Problem: sharing the key safely.', 'Rápida, para grandes volumes (AES-256, ChaCha20). Problema: compartilhar a chave com segurança.', 'Rápido, para grandes volúmenes (AES-256, ChaCha20). Problema: compartir la clave con seguridad.')),
                                         (240, 'violet', T('Asymmetric: a public and private key pair', 'Assimétrica: um par de chaves pública e privada', 'Asimétrico: un par de claves pública y privada'), T('Slower; solves key exchange and enables signatures (RSA, ECC, ML-KEM, ML-DSA).', 'Mais lenta; resolve a troca de chaves e permite assinaturas (RSA, ECC, ML-KEM, ML-DSA).', 'Más lento; resuelve el intercambio de claves y permite firmas (RSA, ECC, ML-KEM, ML-DSA).'))]):
        b += f"<rect x='20' y='{y}' width='840' height='166' rx='14' fill='#f8fafc' stroke='{LINE}'/>" + text(40, y + 24, h[L], 14, 800, C[c][1], anchor='start')
        b += box(40, y + 50, 150, 54, 'slate', 8) + text(115, y + 82, T('Plaintext', 'Texto claro', 'Texto en claro')[L], 12, 800, INK)
        b += box(320, y + 50, 200, 54, c, 8) + text(420, y + 82, T('Encrypt', 'Cifrar', 'Cifrar')[L], 12, 800, C[c][1])
        b += box(650, y + 50, 190, 54, 'slate', 8) + text(745, y + 82, T('Ciphertext', 'Texto cifrado', 'Texto cifrado')[L], 12, 800, INK)
        b += arrow(192, y + 77, 318, y + 77) + arrow(522, y + 77, 648, y + 77)
        kl = T('same key decrypts', 'a mesma chave decifra', 'la misma clave descifra') if k == 0 else T("recipient's public key; only their private key decrypts", 'chave pública do destinatário; só a privada dele decifra', 'clave pública del destinatario; solo su privada descifra')
        b += text(420, y + 124, kl[L], 11, 800, C[c][1])
        b += text(W / 2, y + 148, note[L], 11, 700, MUTED)
    b += text(W / 2, 426, T('Real systems use both: asymmetric to agree on a session key, symmetric to encrypt the data (hybrid encryption).', 'Sistemas reais usam as duas: assimétrica para combinar a chave de sessão, simétrica para cifrar os dados (criptografia híbrida).', 'Los sistemas reales usan ambos: asimétrico para acordar la clave de sesión, simétrico para cifrar los datos (cifrado híbrido).')[L], 11, 800, INK)
    return svg(W, H, b, title)


def v3_ch02_sign(L):
    title = T('Hashing and digital signatures', 'Hash e assinaturas digitais', 'Hash y firmas digitales')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    b += text(220, 62, T('Sender signs', 'O remetente assina', 'El emisor firma')[L], 14, 800, C['blue'][1]) + text(660, 62, T('Recipient verifies', 'O destinatário verifica', 'El destinatario verifica')[L], 14, 800, C['teal'][1])
    s = [(T('Document', 'Documento', 'Documento'), 'slate'), (T('Hash (SHA-256)', 'Hash (SHA-256)', 'Hash (SHA-256)'), 'amber'), (T("Encrypt hash with sender's private key", 'Cifrar o hash com a chave privada do remetente', 'Cifrar el hash con la clave privada del emisor'), 'blue'), (T('Document + signature', 'Documento + assinatura', 'Documento + firma'), 'violet')]
    for i, (n, c) in enumerate(s):
        y = 80 + i * 78
        b += box(80, y, 280, 56, c, 8) + text(220, y + 33, n[L], 11, 800, C[c][1] if c != 'slate' else INK, wrapn=30)
        if i: b += arrow(220, y - 22, 220, y - 2)
    v = [(T("Decrypt signature with sender's public key", 'Decifrar a assinatura com a chave pública do remetente', 'Descifrar la firma con la clave pública del emisor'), 'teal'), (T('Hash the received document', 'Calcular o hash do documento recebido', 'Calcular el hash del documento recibido'), 'amber'), (T('Hashes match?', 'Os hashes batem?', '¿Coinciden los hashes?'), 'green')]
    for i, (n, c) in enumerate(v):
        y = 80 + i * 78
        b += box(520, y, 280, 56, c, 8) + text(660, y + 33, n[L], 11, 800, C[c][1], wrapn=30)
        if i: b += arrow(660, y - 22, 660, y - 2)
    b += arrow(362, 342, 518, 108)
    b += text(660, 345, T('Yes: authentic, unchanged, non-repudiable', 'Sim: autêntico, inalterado, sem repúdio', 'Sí: auténtico, sin cambios, sin repudio')[L], 11, 800, C['green'][1])
    b += text(660, 365, T('No: altered or not from that sender', 'Não: alterado ou não veio desse remetente', 'No: alterado o no procede de ese emisor')[L], 11, 800, C['rose'][1])
    b += text(W / 2, 404, T('A signature proves integrity and origin. It does not hide the content: encrypt as well if it must stay confidential.', 'A assinatura prova integridade e origem. Não esconde o conteúdo: cifre também se ele precisar ser confidencial.', 'La firma demuestra integridad y origen. No oculta el contenido: cifra también si debe ser confidencial.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v3_ch02_pki(L):
    title = T('PKI: the chain of trust', 'PKI: a cadeia de confiança', 'PKI: la cadena de confianza')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    ch = [(T('Root CA', 'CA raiz', 'CA raíz'), T('Self-signed. Kept offline. Pre-installed in OS and browser trust stores.', 'Autoassinada. Mantida offline. Pré-instalada nos repositórios de confiança do SO e do navegador.', 'Autofirmada. Se guarda fuera de línea. Preinstalada en los almacenes de confianza del SO y del navegador.'), 'green'),
          (T('Intermediate CA', 'CA intermediária', 'CA intermedia'), T('Signed by the root. Issues end-entity certificates every day.', 'Assinada pela raiz. Emite os certificados finais no dia a dia.', 'Firmada por la raíz. Emite a diario los certificados finales.'), 'teal'),
          (T('Server certificate (leaf)', 'Certificado do servidor (folha)', 'Certificado del servidor (hoja)'), T('Subject, SANs (www.example.com, example.com), public key, validity, issuer signature.', 'Sujeito, SANs (www.example.com, example.com), chave pública, validade, assinatura do emissor.', 'Sujeto, SAN (www.example.com, example.com), clave pública, validez, firma del emisor.'), 'blue')]
    for i, (n, d, c) in enumerate(ch):
        y = 60 + i * 110
        b += box(40, y, 420, 82, c, 10) + text(60, y + 30, n[L], 14, 800, C[c][1], anchor='start') + text(60, y + 54, d[L], 10, 700, INK, anchor='start', wrapn=62)
        if i: b += arrow(250, y - 4, 250, y - 26) + text(262, y - 10, T('signed by', 'assinado por', 'firmado por')[L], 10, 700, MUTED, anchor='start')
    side = [(T('CSR', 'CSR', 'CSR'), T('Request with your public key and names; the private key never leaves you.', 'Pedido com sua chave pública e nomes; a chave privada nunca sai de você.', 'Solicitud con tu clave pública y nombres; la clave privada nunca sale de ti.')),
            (T('Revocation', 'Revogação', 'Revocación'), T('CRL (list) or OCSP (live check); OCSP stapling lets the server attach the answer.', 'CRL (lista) ou OCSP (consulta ao vivo); o OCSP stapling deixa o servidor anexar a resposta.', 'CRL (lista) u OCSP (consulta en vivo); el OCSP stapling permite al servidor adjuntar la respuesta.')),
            (T('Certificate Transparency', 'Certificate Transparency', 'Certificate Transparency'), T('Public CAs log every certificate in public, append-only logs.', 'CAs públicas registram cada certificado em logs públicos só de acréscimo.', 'Las CA públicas registran cada certificado en registros públicos de solo anexado.')),
            (T('Lifetimes', 'Validade', 'Validez'), T('Public TLS max 200 days from Mar 2026, 100 from Mar 2027, 47 from Mar 2029.', 'TLS público: máx. 200 dias desde mar/2026, 100 desde mar/2027, 47 desde mar/2029.', 'TLS público: máx. 200 días desde mar. 2026, 100 desde mar. 2027, 47 desde mar. 2029.'))]
    for i, (n, d) in enumerate(side):
        y = 60 + i * 84
        b += box(500, y, 350, 70, 'slate', 8) + text(516, y + 24, n[L], 12, 800, INK, anchor='start') + text(516, y + 46, d[L], 10, 700, MUTED, anchor='start', wrapn=56)
    b += text(W / 2, 420, T('The client trusts the leaf because it can follow signatures up to a root it already trusts.', 'O cliente confia na folha porque segue as assinaturas até uma raiz em que já confia.', 'El cliente confía en la hoja porque sigue las firmas hasta una raíz en la que ya confía.')[L], 11, 800, INK)
    return svg(W, H, b, title)


def v3_ch02_tls(L):
    title = T('A TLS 1.3 handshake (simplified)', 'Um handshake TLS 1.3 (simplificado)', 'Un handshake TLS 1.3 (simplificado)')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(60, 56, 160, 44, 'blue', 8) + text(140, 84, T('Client', 'Cliente', 'Cliente')[L], 14, 800, C['blue'][1])
    b += box(660, 56, 160, 44, 'teal', 8) + text(740, 84, T('Server', 'Servidor', 'Servidor')[L], 14, 800, C['teal'][1])
    b += _line(140, 100, 140, 400, LINE, 2, True) + _line(740, 100, 740, 400, LINE, 2, True)
    msgs = [(1, 'ClientHello', T('versions, cipher suites, key share (e.g. X25519 + ML-KEM-768)', 'versões, suítes de cifra, key share (ex.: X25519 + ML-KEM-768)', 'versiones, suites de cifrado, key share (p. ej., X25519 + ML-KEM-768)')),
            (-1, 'ServerHello', T('chosen suite + its key share → both derive session keys', 'suíte escolhida + key share → ambos derivam as chaves de sessão', 'suite elegida + key share → ambos derivan las claves de sesión')),
            (-1, '{Certificate, CertificateVerify, Finished}', T('encrypted: certificate chain and proof of the private key', 'cifrado: cadeia de certificados e prova da chave privada', 'cifrado: cadena de certificados y prueba de la clave privada')),
            (1, '{Finished}', T('client verifies chain, name and signature', 'o cliente verifica a cadeia, o nome e a assinatura', 'el cliente verifica la cadena, el nombre y la firma')),
            (1, T('Application data', 'Dados da aplicação', 'Datos de la aplicación'), T('AES-GCM or ChaCha20-Poly1305 with the session keys', 'AES-GCM ou ChaCha20-Poly1305 com as chaves de sessão', 'AES-GCM o ChaCha20-Poly1305 con las claves de sesión'))]
    for i, (d, m, note) in enumerate(msgs):
        y = 130 + i * 56
        m = m if isinstance(m, str) else m[L]
        b += (arrow(144, y, 736, y) if d > 0 else arrow(736, y, 144, y)) + text(440, y - 8, m, 12, 800, INK) + text(440, y + 16, note[L], 10, 700, MUTED)
    b += text(W / 2, 420, T('One round trip. Forward secrecy by design: past sessions stay safe even if the server key leaks later.', 'Uma ida e volta. Sigilo futuro por padrão: sessões antigas seguem seguras mesmo que a chave do servidor vaze depois.', 'Un solo viaje de ida y vuelta. Secreto hacia adelante por diseño: las sesiones pasadas siguen a salvo aunque la clave del servidor se filtre después.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v3_ch02_keys(L):
    title = T('Where keys live', 'Onde as chaves ficam', 'Dónde viven las claves')[L]
    W, H = 880, 380; b = text(W / 2, 30, title, 19, 700)
    k = [('TPM', T('Chip in a PC or server', 'Chip no PC ou servidor', 'Chip en el PC o servidor'), T('Secure boot measurements, BitLocker keys, device identity', 'Medições de boot seguro, chaves do BitLocker, identidade do dispositivo', 'Mediciones de arranque seguro, claves de BitLocker, identidad del dispositivo'), 'blue'),
         ('HSM', T('Dedicated appliance or card', 'Appliance ou placa dedicada', 'Appliance o tarjeta dedicada'), T('CA keys, payment keys, high-volume signing; tamper-resistant', 'Chaves de CA, de pagamento, assinatura em volume; resistente a violação', 'Claves de CA, de pagos, firma masiva; resistente a manipulaciones'), 'violet'),
         ('KMS', T('Cloud or enterprise service', 'Serviço de nuvem ou corporativo', 'Servicio en la nube o corporativo'), T('Create, rotate, audit and revoke keys; often HSM-backed', 'Criar, rotacionar, auditar e revogar chaves; muitas vezes com HSM', 'Crear, rotar, auditar y revocar claves; a menudo respaldado por HSM'), 'teal'),
         (T('Secure enclave', 'Enclave seguro', 'Enclave seguro')[L], T('Isolated processor area', 'Área isolada do processador', 'Zona aislada del procesador'), T('Phone biometrics, passkeys, payment credentials', 'Biometria do celular, passkeys, credenciais de pagamento', 'Biometría del móvil, passkeys, credenciales de pago'), 'amber')]
    for i, (n, w, u, c) in enumerate(k):
        x = 20 + i * 212
        b += box(x, 60, 200, 230, c, 12) + text(x + 100, 96, n, 18, 800, C[c][1]) + text(x + 100, 128, w[L], 11, 800, INK, wrapn=24) + text(x + 100, 190, u[L], 11, 700, MUTED, wrapn=24)
    b += text(W / 2, 330, T('The goal is the same: the private key is used inside protected hardware and never exported in plain form.', 'O objetivo é o mesmo: a chave privada é usada dentro de hardware protegido e nunca exportada às claras.', 'El objetivo es el mismo: la clave privada se usa dentro de hardware protegido y nunca se exporta en claro.')[L], 12, 800, INK)
    b += text(W / 2, 354, T('Key escrow keeps a protected copy with a trusted party for recovery.', 'O key escrow guarda uma cópia protegida com uma parte confiável para recuperação.', 'El key escrow guarda una copia protegida con un tercero de confianza para recuperarla.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v3-ch02-symasym': v3_ch02_symasym, 'v3-ch02-sign': v3_ch02_sign, 'v3-ch02-pki': v3_ch02_pki, 'v3-ch02-tls': v3_ch02_tls, 'v3-ch02-keys': v3_ch02_keys})
