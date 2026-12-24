# TechQuest Library, Volume 2 (Networking) figures.
# Executed inside tools/figures.py (exec), so it uses that file's helpers: T, box, text, arrow, svg, C, INK, MUTED, LINE, FIGS.

def _node(x, y, label, col='blue', w=70, h=34, size=12):
    return box(x - w / 2, y - h / 2, w, h, col, 6) + text(x, y + 4, label, size, 700, C[col][1])

def _line(x1, y1, x2, y2, col=None, w=2.2, dash=False):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{col or LINE}' stroke-width='{w}'{' stroke-dasharray=\"6 5\"' if dash else ''}/>"


def v2_ch01_topologies(L):
    title = T('Common network topologies', 'Topologias de rede comuns', 'Topologías de red comunes')[L]
    W, H = 840, 520; b = text(W / 2, 30, title, 19, 700)
    import math
    panels = [(140, 150, T('Star', 'Estrela', 'Estrella')), (420, 150, T('Full mesh', 'Malha completa', 'Malla completa')), (700, 150, T('Bus (legacy)', 'Barramento (legado)', 'Bus (heredado)')),
              (140, 380, T('Ring', 'Anel', 'Anillo')), (420, 380, T('Point-to-point', 'Ponto a ponto', 'Punto a punto')), (700, 380, T('Hub-and-spoke', 'Hub-and-spoke', 'Hub-and-spoke'))]
    for cx, cy, name in panels:
        b += f"<rect x='{cx - 125}' y='{cy - 95}' width='250' height='205' rx='12' fill='#f8fafc' stroke='{LINE}'/>"
        b += text(cx, cy + 98, name[L], 15, 800)
    # star
    cx, cy = 140, 140
    for i in range(6):
        a = i * math.pi / 3; x, y = cx + 85 * math.cos(a), cy + 60 * math.sin(a)
        b += _line(cx, cy, x, y) + f"<circle cx='{x}' cy='{y}' r='11' fill='{C['blue'][0]}' stroke='{C['blue'][1]}' stroke-width='2'/>"
    b += _node(cx, cy, 'SW', 'teal', 46, 28)
    # full mesh
    cx = 420; pts = [(cx + 75 * math.cos(i * 2 * math.pi / 5 - math.pi / 2), 140 + 62 * math.sin(i * 2 * math.pi / 5 - math.pi / 2)) for i in range(5)]
    for i in range(5):
        for j in range(i + 1, 5): b += _line(*pts[i], *pts[j])
    for x, y in pts: b += f"<circle cx='{x}' cy='{y}' r='13' fill='{C['teal'][0]}' stroke='{C['teal'][1]}' stroke-width='2'/>"
    b += text(cx, 222, T('5 nodes = 10 links', '5 nós = 10 enlaces', '5 nodos = 10 enlaces')[L], 12, 600, MUTED)
    # bus
    cx = 700; b += _line(595, 150, 805, 150, INK, 4)
    for i in range(5):
        x = 610 + i * 45; y = 105 if i % 2 == 0 else 195
        b += _line(x, 150, x, y) + f"<circle cx='{x}' cy='{y}' r='11' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='2'/>"
    # ring
    cx, cy = 140, 370; pts = [(cx + 80 * math.cos(i * math.pi / 3), cy + 62 * math.sin(i * math.pi / 3)) for i in range(6)]
    for i in range(6): b += _line(*pts[i], *pts[(i + 1) % 6])
    for x, y in pts: b += f"<circle cx='{x}' cy='{y}' r='11' fill='{C['violet'][0]}' stroke='{C['violet'][1]}' stroke-width='2'/>"
    # point to point
    b += _node(345, 370, 'R1', 'blue', 54, 34) + _node(495, 370, 'R2', 'blue', 54, 34) + _line(372, 370, 468, 370, INK, 3)
    b += text(420, 352, T('one link', 'um enlace', 'un enlace')[L], 12, 600, MUTED)
    # hub and spoke
    cx, cy = 700, 370
    for i in range(5):
        a = i * 2 * math.pi / 5 - math.pi / 2; x, y = cx + 88 * math.cos(a), cy + 62 * math.sin(a)
        b += _line(cx, cy, x, y) + _node(x, y, T('Branch', 'Filial', 'Sucursal')[L], 'slate', 58, 24, 10)
    b += _node(cx, cy, 'HQ', 'rose', 46, 28)
    return svg(W, H, b, title)


def v2_ch01_dc(L):
    title = T('Three-tier campus design and spine-leaf data center', 'Projeto de campus em três camadas e data center spine-leaf', 'Diseño de campus en tres capas y centro de datos spine-leaf')[L]
    W, H = 860, 470; b = text(W / 2, 30, title, 18, 700)
    # three tier (left)
    b += text(210, 62, T('Three-tier (hierarchical)', 'Três camadas (hierárquico)', 'Tres capas (jerárquico)')[L], 15, 800)
    core = [(150, 110), (270, 110)]
    dist = [(95, 210), (175, 210), (245, 210), (325, 210)]
    acc = [(60, 320), (120, 320), (170, 320), (230, 320), (290, 320), (350, 320)]
    for c in core:
        for d in dist: b += _line(*c, *d)
    b += _line(core[0][0], core[0][1], core[1][0], core[1][1], INK, 3)
    blocks = [(dist[0], dist[1], acc[:3]), (dist[2], dist[3], acc[3:])]
    for d1, d2, accs in blocks:
        for a in accs: b += _line(*d1, *a) + _line(*d2, *a)
    for x, y in core: b += _node(x, y, 'Core', 'rose', 64, 30)
    for x, y in dist: b += _node(x, y, 'Dist', 'violet', 56, 28, 11)
    for x, y in acc: b += _node(x, y, T('Acc', 'Ac', 'Ac')[L], 'blue', 44, 26, 11)
    b += text(210, 375, T('Core: fast backbone · Distribution: aggregation, routing, policy', 'Núcleo: backbone rápido · Distribuição: agregação, roteamento, política', 'Núcleo: troncal rápida · Distribución: agregación, enrutamiento, política')[L], 11, 600, MUTED, wrapn=44)
    b += text(210, 410, T('Access: endpoints, PoE, VLANs. North-south traffic.', 'Acesso: aparelhos, PoE, VLANs. Tráfego norte-sul.', 'Acceso: equipos, PoE, VLAN. Tráfico norte-sur.')[L], 11, 600, MUTED, wrapn=44)
    b += _line(430, 60, 430, 440, LINE, 1.5, True)
    # spine-leaf (right)
    b += text(645, 62, 'Spine-leaf', 15, 800)
    spines = [(560, 120), (645, 120), (730, 120)]
    leaves = [(500, 250), (573, 250), (646, 250), (719, 250), (792, 250)]
    for s in spines:
        for l in leaves: b += _line(*s, *l)
    for x, y in spines: b += _node(x, y, 'Spine', 'teal', 64, 30)
    for x, y in leaves: b += _node(x, y, 'Leaf', 'amber', 54, 28, 11)
    for x, y in leaves:
        for k in (-14, 14): b += _line(x + k, y + 14, x + k, y + 52) + f"<rect x='{x + k - 9}' y='{y + 52}' width='18' height='22' rx='3' fill='{C['slate'][0]}' stroke='{C['slate'][1]}'/>"
    b += text(645, 360, T('Every leaf connects to every spine; leaves never connect to each other.', 'Cada leaf se liga a cada spine; leaves nunca se ligam entre si.', 'Cada leaf se conecta a cada spine; las leaves nunca se conectan entre sí.')[L], 11, 600, MUTED, wrapn=48)
    b += text(645, 400, T('Any server to any server: leaf → spine → leaf. East-west traffic.', 'Qualquer servidor a qualquer outro: leaf → spine → leaf. Tráfego leste-oeste.', 'De cualquier servidor a otro: leaf → spine → leaf. Tráfico este-oeste.')[L], 11, 600, MUTED, wrapn=48)
    return svg(W, H, b, title)


def v2_ch01_osi(L):
    title = T('The OSI model: layers, PDUs, examples and devices', 'O modelo OSI: camadas, PDUs, exemplos e dispositivos', 'El modelo OSI: capas, PDU, ejemplos y dispositivos')[L]
    W, H = 860, 500; b = text(W / 2, 30, title, 18, 700)
    rows = [('7', T('Application', 'Aplicação', 'Aplicación'), T('Data', 'Dados', 'Datos'), 'HTTP, DNS, SMTP, SSH', T('NGFW, proxy', 'NGFW, proxy', 'NGFW, proxy'), 'violet'),
            ('6', T('Presentation', 'Apresentação', 'Presentación'), T('Data', 'Dados', 'Datos'), 'TLS, UTF-8, JSON', '—', 'violet'),
            ('5', T('Session', 'Sessão', 'Sesión'), T('Data', 'Dados', 'Datos'), 'RPC, SIP', '—', 'violet'),
            ('4', T('Transport', 'Transporte', 'Transporte'), T('Segment', 'Segmento', 'Segmento'), T('TCP, UDP, ports', 'TCP, UDP, portas', 'TCP, UDP, puertos'), T('L4 firewall, load balancer', 'Firewall L4, balanceador', 'Firewall L4, balanceador'), 'blue'),
            ('3', T('Network', 'Rede', 'Red'), T('Packet', 'Pacote', 'Paquete'), 'IPv4, IPv6, ICMP, OSPF', T('Router, L3 switch', 'Roteador, switch L3', 'Router, switch L3'), 'teal'),
            ('2', T('Data link', 'Enlace', 'Enlace de datos'), 'Frame', 'Ethernet, 802.11, VLAN, STP', T('Switch, bridge, AP', 'Switch, bridge, AP', 'Switch, puente, AP'), 'amber'),
            ('1', T('Physical', 'Física', 'Física'), 'Bits', T('cables, fiber, radio', 'cabos, fibra, rádio', 'cables, fibra, radio'), T('Hub, repeater, media converter', 'Hub, repetidor, conversor de mídia', 'Hub, repetidor, conversor de medios'), 'rose')]
    hdr = [(30, T('Layer', 'Camada', 'Capa')), (230, 'PDU'), (340, T('Examples', 'Exemplos', 'Ejemplos')), (570, T('Devices', 'Dispositivos', 'Dispositivos'))]
    for x, h in hdr: b += text(x, 66, h if isinstance(h, str) else h[L], 13, 800, MUTED, anchor='start')
    for i, (n, name, pdu, ex, dev, col) in enumerate(rows):
        y = 80 + i * 52; g = lambda v: v if isinstance(v, str) else v[L]
        b += box(20, y, 820, 44, col, 6) + text(38, y + 28, n, 16, 800, C[col][1]) + text(62, y + 28, g(name), 14, 800, INK, anchor='start')
        b += text(230, y + 28, g(pdu), 13, 700, C[col][1], anchor='start') + text(340, y + 28, g(ex), 13, 500, INK, anchor='start') + text(570, y + 28, g(dev), 12, 500, INK, anchor='start')
    b += text(W / 2, 460, T('TCP/IP: application = 5–7 · transport = 4 · internet = 3 · link = 1–2', 'TCP/IP: aplicação = 5–7 · transporte = 4 · internet = 3 · enlace = 1–2', 'TCP/IP: aplicación = 5–7 · transporte = 4 · internet = 3 · enlace = 1–2')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch01_encap(L):
    title = T('Encapsulation on the way down, decapsulation on the way up', 'Encapsulamento na descida, desencapsulamento na subida', 'Encapsulación al bajar, desencapsulación al subir')[L]
    W, H = 860, 400; b = text(W / 2, 30, title, 18, 700)
    rows = [(T('Data', 'Dados', 'Datos'), [('', 0, 0)], 'violet'),
            (T('Segment', 'Segmento', 'Segmento'), [('TCP', 'blue', 70)], 'blue'),
            (T('Packet', 'Pacote', 'Paquete'), [('IP', 'teal', 60), ('TCP', 'blue', 70)], 'teal'),
            ('Frame', [('Eth', 'amber', 60), ('IP', 'teal', 60), ('TCP', 'blue', 70)], 'amber')]
    for i, (name, hdrs, col) in enumerate(rows):
        y = 64 + i * 66; x = 330 - sum(h[2] for h in hdrs)
        b += text(30, y + 30, name if isinstance(name, str) else name[L], 15, 800, C[col][1], anchor='start')
        for lab, c, w in hdrs:
            if not w: continue
            b += box(x, y, w, 44, c, 4) + text(x + w / 2, y + 28, lab, 13, 800, C[c][1]); x += w
        b += box(330, y, 300, 44, 'violet', 4) + text(480, y + 28, T('application data (encrypted by TLS)', 'dados da aplicação (cifrados pelo TLS)', 'datos de la aplicación (cifrados por TLS)')[L], 12, 600, C['violet'][1])
        if name == 'Frame': b += box(630, y, 54, 44, 'amber', 4) + text(657, y + 28, 'FCS', 12, 800, C['amber'][1])
    y = 64 + 4 * 66
    b += text(30, y + 26, 'Bits', 15, 800, C['rose'][1], anchor='start') + text(190, y + 26, '1011 0100 0110 1110 0001 1010 1101 0010 0111 1000 …', 15, 600, INK, anchor='start', mono=True)
    b += arrow(760, 70, 760, 320) + arrow(820, 320, 820, 70)
    b += text(745, 200, T('send', 'envio', 'envío')[L], 12, 700, MUTED, anchor='end') + text(812, 200, T('receive', 'recepção', 'recepción')[L], 12, 700, MUTED, anchor='end')
    b += text(W / 2, 385, T('TCP header: ports · IP header: IP addresses, TTL · Ethernet header: MAC addresses · FCS: error check', 'Cabeçalho TCP: portas · IP: endereços IP, TTL · Ethernet: endereços MAC · FCS: verificação de erros', 'Encabezado TCP: puertos · IP: direcciones IP, TTL · Ethernet: direcciones MAC · FCS: control de errores')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch01_headers(L):
    title = T('Header fields to recognize', 'Campos de cabeçalho para reconhecer', 'Campos de encabezado que debes reconocer')[L]
    W, H = 860, 470; b = text(W / 2, 30, title, 18, 700)
    def row(y, name, col, fields, total):
        out = text(20, y - 8, name, 14, 800, C[col][1], anchor='start'); x = 20; scale = 820 / total
        for lab, w in fields:
            ww = w * scale; out += box(x, y, ww, 46, col, 3, 1.5) + text(x + ww / 2, y + 22, lab, 11, 700, INK, wrapn=max(6, int(ww / 7))); x += ww
        return out
    b += row(70, T('Ethernet frame (bytes)', 'Quadro Ethernet (bytes)', 'Trama Ethernet (bytes)')[L], 'amber',
             [(T('Dest MAC 6', 'MAC destino 6', 'MAC destino 6')[L], 6), (T('Source MAC 6', 'MAC origem 6', 'MAC origen 6')[L], 6), (T('802.1Q tag 4 (optional)', 'Tag 802.1Q 4 (opcional)', 'Etiqueta 802.1Q 4 (opcional)')[L], 4.5), ('EtherType 2', 3.5), (T('Payload 46–1500 (MTU)', 'Carga 46–1500 (MTU)', 'Carga útil 46–1500 (MTU)')[L], 14), ('FCS 4', 3)], 37)
    ip4 = [(T('Ver, length', 'Versão, tamanho', 'Versión, longitud'), 2), ('DSCP', 1.5), (T('Total length', 'Tamanho total', 'Longitud total'), 2), (T('ID, flags (DF), fragment', 'ID, flags (DF), fragmento', 'ID, flags (DF), fragmento'), 3.5), ('TTL', 1.3), (T('Protocol 6/17/1', 'Protocolo 6/17/1', 'Protocolo 6/17/1'), 2.2), ('Checksum', 2), (T('Source IP', 'IP origem', 'IP origen'), 3), (T('Dest IP', 'IP destino', 'IP destino'), 3)]
    b += row(175, T('IPv4 header (20 bytes)', 'Cabeçalho IPv4 (20 bytes)', 'Encabezado IPv4 (20 bytes)')[L], 'teal', [(f[0] if isinstance(f[0], str) else f[0][L], f[1]) for f in ip4], 20.5)
    b += row(280, T('TCP header (20 bytes)', 'Cabeçalho TCP (20 bytes)', 'Encabezado TCP (20 bytes)')[L], 'blue',
             [(f[0] if isinstance(f[0], str) else f[0][L], f[1]) for f in [(T('Source port', 'Porta origem', 'Puerto origen'), 2.5), (T('Dest port', 'Porta destino', 'Puerto destino'), 2.5), (T('Sequence number', 'Número de sequência', 'Número de secuencia'), 4), (T('Ack number', 'Número de ack', 'Número de ack'), 4), (T('Flags SYN ACK FIN RST', 'Flags SYN ACK FIN RST', 'Flags SYN ACK FIN RST'), 3.5), (T('Window', 'Janela', 'Ventana'), 2), ('Checksum', 2)]], 20.5)
    b += row(385, T('UDP header (8 bytes)', 'Cabeçalho UDP (8 bytes)', 'Encabezado UDP (8 bytes)')[L], 'violet',
             [(f[0] if isinstance(f[0], str) else f[0][L], f[1]) for f in [(T('Source port', 'Porta origem', 'Puerto origen'), 2), (T('Dest port', 'Porta destino', 'Puerto destino'), 2), (T('Length', 'Tamanho', 'Longitud'), 2), ('Checksum', 2)]], 20.5)
    return svg(W, H, b, title)


def v2_ch01_ports(L):
    title = T('Ports and protocols for Network+ and CCNA', 'Portas e protocolos para Network+ e CCNA', 'Puertos y protocolos para Network+ y CCNA')[L]
    W, H = 860, 470; b = text(W / 2, 30, title, 18, 700)
    items = [('20/21', 'FTP', 'TCP', 'rose'), ('22', 'SSH · SFTP · SCP', 'TCP', 'teal'), ('23', 'Telnet', 'TCP', 'rose'), ('25', 'SMTP', 'TCP', 'blue'),
             ('53', 'DNS', 'UDP/TCP', 'blue'), ('67/68', 'DHCP', 'UDP', 'blue'), ('69', 'TFTP', 'UDP', 'rose'), ('80', 'HTTP', 'TCP', 'rose'),
             ('123', 'NTP', 'UDP', 'blue'), ('161/162', 'SNMP', 'UDP', 'blue'), ('389', 'LDAP', 'TCP', 'blue'), ('443', 'HTTPS', 'TCP', 'teal'),
             ('445', 'SMB', 'TCP', 'blue'), ('514', 'Syslog', 'UDP', 'blue'), ('587/465', 'SMTP TLS', 'TCP', 'teal'), ('636', 'LDAPS', 'TCP', 'teal'),
             ('1433', 'SQL Server', 'TCP', 'blue'), ('3389', 'RDP', 'TCP', 'blue'), ('5060/5061', 'SIP', 'UDP/TCP', 'blue')]
    for i, (p, n, tr, col) in enumerate(items):
        cx = 20 + (i % 4) * 210; y = 56 + (i // 4) * 72
        b += box(cx, y, 196, 62, col, 8) + text(cx + 12, y + 26, p, 17, 800, C[col][1], anchor='start', mono=True) + text(cx + 12, y + 50, n, 13, 700, INK, anchor='start') + text(cx + 186, y + 50, tr, 11, 600, MUTED, anchor='end')
    b += box(650, 56 + 4 * 72, 196, 62, 'slate', 8) + text(748, 56 + 4 * 72 + 26, T('IP protocols', 'Protocolos IP', 'Protocolos IP')[L], 13, 800, C['slate'][1]) + text(748, 56 + 4 * 72 + 48, 'ICMP 1 · TCP 6 · UDP 17', 11, 600, INK)
    b += text(W / 2, 440, T('Teal: encrypted · Rose: unencrypted, replace or restrict · Blue: other common services', 'Verde-azulado: cifrado · Rosa: sem cifra, substitua ou restrinja · Azul: outros serviços comuns', 'Verde azulado: cifrado · Rosa: sin cifrar, reemplaza o restringe · Azul: otros servicios comunes')[L], 12, 700, MUTED)
    b += text(W / 2, 460, 'GRE 47 · ESP 50 · AH 51', 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch01_journey(L):
    title = T('The life of a web request', 'A vida de uma requisição web', 'La vida de una solicitud web')[L]
    W, H = 880, 470; b = text(W / 2, 30, title, 18, 700)
    nodes = [(70, T('Laptop', 'Notebook', 'Laptop'), '10.20.30.45', 'blue'), (205, 'AP', '', 'slate'), (330, 'Switch', '', 'amber'), (465, T('Router + firewall (NAT)', 'Roteador + firewall (NAT)', 'Router + firewall (NAT)'), '10.20.30.1 → 203.0.113.7', 'teal'),
             (620, T('Internet routers', 'Roteadores da internet', 'Routers de internet'), '', 'violet'), (780, T('Web server', 'Servidor web', 'Servidor web'), '198.51.100.20', 'rose')]
    for i, (x, lab, ip, col) in enumerate(nodes):
        b += box(x - 58, 70, 116, 64, col, 8) + text(x, 98, lab[L] if not isinstance(lab, str) else lab, 12, 800, C[col][1], wrapn=16)
        if ip: b += text(x, 152, ip, 10, 600, MUTED, mono=True, wrapn=24)
        if i < len(nodes) - 1: b += arrow(x + 58, 102, nodes[i + 1][0] - 60, 102)
    steps = [T('1 DHCP: IP, mask, gateway, DNS', '1 DHCP: IP, máscara, gateway, DNS', '1 DHCP: IP, máscara, puerta de enlace, DNS'),
             T('2 Same subnet? No → send to the gateway', '2 Mesma sub-rede? Não → enviar ao gateway', '2 ¿Misma subred? No → enviar a la puerta de enlace'),
             T('3 ARP: MAC address of 10.20.30.1', '3 ARP: endereço MAC de 10.20.30.1', '3 ARP: dirección MAC de 10.20.30.1'),
             T('4 DNS (UDP 53): portal.example.com = 198.51.100.20', '4 DNS (UDP 53): portal.example.com = 198.51.100.20', '4 DNS (UDP 53): portal.example.com = 198.51.100.20'),
             T('5 Switch forwards by destination MAC', '5 Switch encaminha pelo MAC de destino', '5 El switch reenvía por MAC de destino'),
             T('6 Router: routing table, TTL − 1, new frame', '6 Roteador: tabela de rotas, TTL − 1, novo quadro', '6 Router: tabla de rutas, TTL − 1, nueva trama'),
             T('7 PAT: private source → public address and port', '7 PAT: origem privada → endereço e porta públicos', '7 PAT: origen privado → dirección y puerto públicos'),
             T('8 TCP handshake on 443, then TLS, then HTTP', '8 Handshake TCP na 443, depois TLS, depois HTTP', '8 Handshake TCP en 443, luego TLS, luego HTTP')]
    for i, s in enumerate(steps):
        x = 30 + (i % 2) * 420; y = 200 + (i // 2) * 52
        b += box(x, y, 400, 40, 'slate', 6, 1.2) + text(x + 14, y + 25, s[L], 13, 600, INK, anchor='start')
    b += text(W / 2, 425, T('MAC addresses change at every router hop; IP addresses stay end to end (except where NAT rewrites them).', 'Os endereços MAC mudam a cada roteador; os endereços IP ficam de ponta a ponta (exceto onde o NAT os reescreve).', 'Las direcciones MAC cambian en cada router; las direcciones IP se mantienen de extremo a extremo (salvo donde el NAT las reescribe).')[L], 13, 700, C['teal'][1], wrapn=95)
    return svg(W, H, b, title)


FIGS.update({'v2-ch01-topologies': v2_ch01_topologies, 'v2-ch01-dc': v2_ch01_dc, 'v2-ch01-osi': v2_ch01_osi, 'v2-ch01-encap': v2_ch01_encap,
             'v2-ch01-headers': v2_ch01_headers, 'v2-ch01-ports': v2_ch01_ports, 'v2-ch01-journey': v2_ch01_journey})


# ---------------------------------------------------------------- Volume 2, Chapter 2 figures
def v2_ch02_pinout(L):
    title = T('T568A and T568B pinouts', 'Pinagens T568A e T568B', 'Asignación de pines T568A y T568B')[L]
    W, H = 860, 430; b = text(W / 2, 30, title, 19, 700)
    O, G, Bl, Br = ('#f97316', '#16a34a', '#2563eb', '#92400e')
    A = [(G, 1), (G, 0), (O, 1), (Bl, 0), (Bl, 1), (O, 0), (Br, 1), (Br, 0)]
    Bv = [(O, 1), (O, 0), (G, 1), (Bl, 0), (Bl, 1), (G, 0), (Br, 1), (Br, 0)]
    for k, (name, seq, x0) in enumerate([('T568A', A, 40), ('T568B', Bv, 460)]):
        b += text(x0 + 180, 70, name, 17, 800)
        b += f"<rect x='{x0 + 20}' y='90' width='320' height='190' rx='14' fill='#f8fafc' stroke='{LINE}' stroke-width='2'/>"
        for i, (col, white) in enumerate(seq):
            x = x0 + 46 + i * 38
            b += f"<rect x='{x}' y='110' width='22' height='130' rx='4' fill='{'#ffffff' if white else col}' stroke='{col}' stroke-width='3'/>"
            if white:
                for yy in range(118, 236, 16): b += f"<rect x='{x}' y='{yy}' width='22' height='6' fill='{col}'/>"
            b += text(x + 11, 262, str(i + 1), 14, 800)
        b += text(x0 + 180, 305, T('pins 1–8, clip facing away', 'pinos 1–8, trava para trás', 'pines 1–8, traba hacia atrás')[L], 12, 600, MUTED)
    rows = [T('Only the orange and green pairs swap between A and B.', 'Só os pares laranja e verde trocam entre A e B.', 'Solo los pares naranja y verde se intercambian entre A y B.'),
            T('Same standard on both ends = straight-through · A on one end, B on the other = crossover (Auto-MDIX makes it unnecessary)', 'Mesmo padrão nas duas pontas = direto · A numa ponta e B na outra = crossover (o Auto-MDIX dispensa)', 'Mismo estándar en ambos extremos = directo · A en un extremo y B en el otro = cruzado (Auto-MDIX lo hace innecesario)'),
            T('10/100 Mbps uses pins 1, 2, 3, 6 · 1 Gbps and faster use all four pairs', '10/100 Mbps usa os pinos 1, 2, 3, 6 · 1 Gbps ou mais usa os quatro pares', '10/100 Mbps usa los pines 1, 2, 3, 6 · 1 Gbps o más usa los cuatro pares')]
    for i, r in enumerate(rows): b += text(W / 2, 345 + i * 26, r[L], 13, 700 if i == 0 else 600, INK if i == 0 else MUTED)
    return svg(W, H, b, title)


def v2_ch02_fiber(L):
    title = T('Single-mode and multimode fiber', 'Fibra monomodo e multimodo', 'Fibra monomodo y multimodo')[L]
    W, H = 860, 400; b = text(W / 2, 30, title, 19, 700)
    for k, (name, core, col, lines, facts) in enumerate([
        (T('Single-mode', 'Monomodo', 'Monomodo'), 10, 'amber', 1, [T('core ≈ 9 µm · laser', 'núcleo ≈ 9 µm · laser', 'núcleo ≈ 9 µm · láser'), '1310 / 1550 nm', T('kilometers (10, 40, 80 km+)', 'quilômetros (10, 40, 80 km+)', 'kilómetros (10, 40, 80 km+)'), T('jacket usually yellow · OS1/OS2', 'capa geralmente amarela · OS1/OS2', 'cubierta normalmente amarilla · OS1/OS2')]),
        (T('Multimode', 'Multimodo', 'Multimodo'), 46, 'teal', 3, [T('core 50 µm (62.5 old) · VCSEL', 'núcleo 50 µm (62,5 antigo) · VCSEL', 'núcleo 50 µm (62,5 antiguo) · VCSEL'), '850 nm', T('hundreds of meters', 'centenas de metros', 'cientos de metros'), T('OM3/OM4 aqua · OM5 lime', 'OM3/OM4 aqua · OM5 verde-limão', 'OM3/OM4 aqua · OM5 verde lima')])]):
        y = 80 + k * 155
        b += text(30, y + 4, name[L], 16, 800, C[col][1], anchor='start')
        b += f"<rect x='30' y='{y + 20}' width='470' height='80' rx='40' fill='#e2e8f0' stroke='{LINE}' stroke-width='2'/>"
        b += f"<rect x='30' y='{y + 60 - core / 2}' width='470' height='{core}' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.5'/>"
        if lines == 1:
            b += f"<line x1='40' y1='{y + 60}' x2='490' y2='{y + 60}' stroke='#dc2626' stroke-width='2.5'/>"
        else:
            pts = ' '.join(f"{40 + i * 30},{y + 60 + (core / 2 - 3) * (1 if i % 2 else -1)}" for i in range(16))
            b += f"<polyline points='{pts}' fill='none' stroke='#dc2626' stroke-width='2'/>"
            pts2 = ' '.join(f"{40 + i * 50},{y + 60 + (core / 2 - 8) * (1 if i % 2 else -1)}" for i in range(10))
            b += f"<polyline points='{pts2}' fill='none' stroke='#f97316' stroke-width='2'/>"
            b += f"<line x1='40' y1='{y + 60}' x2='490' y2='{y + 60}' stroke='#7c3aed' stroke-width='2'/>"
        b += text(265, y + 120, T('cladding · core · light paths', 'casca · núcleo · caminhos da luz', 'revestimiento · núcleo · trayectorias de la luz')[L], 11, 600, MUTED)
        for i, f in enumerate(facts): b += text(530, y + 30 + i * 24, '• ' + (f if isinstance(f, str) else f[L]), 13, 600, INK, anchor='start')
    b += text(W / 2, 385, T('Wider core = many light paths (modes) arriving at different times = shorter distance.', 'Núcleo largo = muitos caminhos (modos) chegando em tempos diferentes = distância menor.', 'Núcleo ancho = muchas trayectorias (modos) que llegan en tiempos distintos = menor distancia.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch02_connectors(L):
    title = T('Copper and fiber connectors', 'Conectores de cobre e fibra', 'Conectores de cobre y fibra')[L]
    W, H = 860, 380; b = text(W / 2, 30, title, 19, 700)
    def card(x, name, desc, draw):
        return box(x, 60, 155, 230, 'slate', 10, 1.5) + draw(x + 77) + text(x + 77, 230, name, 16, 800) + text(x + 77, 252, desc, 11, 600, MUTED, wrapn=22)
    rj = lambda cx: f"<rect x='{cx - 30}' y='90' width='60' height='70' rx='4' fill='#e0f2fe' stroke='#0369a1' stroke-width='2'/>" + ''.join(f"<rect x='{cx - 24 + i * 6.5}' y='96' width='3.5' height='18' fill='#ca8a04'/>" for i in range(8)) + f"<rect x='{cx - 12}' y='160' width='24' height='26' fill='#0369a1'/>"
    lc = lambda cx: ''.join(f"<rect x='{cx - 34 + k * 38}' y='95' width='30' height='60' rx='3' fill='#dbeafe' stroke='#1d4ed8' stroke-width='2'/><rect x='{cx - 23 + k * 38}' y='155' width='8' height='22' fill='#e5e7eb' stroke='{LINE}'/>" for k in range(2)) + f"<rect x='{cx - 30}' y='88' width='60' height='10' rx='3' fill='#1d4ed8'/>"
    sc = lambda cx: f"<rect x='{cx - 28}' y='92' width='56' height='70' rx='4' fill='#dbeafe' stroke='#1d4ed8' stroke-width='2'/><rect x='{cx - 6}' y='162' width='12' height='22' fill='#e5e7eb' stroke='{LINE}'/>"
    st = lambda cx: f"<circle cx='{cx}' cy='125' r='34' fill='#f1f5f9' stroke='#334155' stroke-width='3'/><circle cx='{cx}' cy='125' r='12' fill='#e5e7eb' stroke='{LINE}'/><rect x='{cx + 30}' y='118' width='12' height='10' fill='#334155'/>"
    mpo = lambda cx: f"<rect x='{cx - 42}' y='100' width='84' height='50' rx='5' fill='#ccfbf1' stroke='#0f766e' stroke-width='2'/>" + ''.join(f"<circle cx='{cx - 33 + i * 6}' cy='125' r='2.3' fill='#0f766e'/>" for i in range(12))
    items = [('RJ45', T('8P8C copper Ethernet', 'Ethernet de cobre 8P8C', 'Ethernet de cobre 8P8C'), rj), ('LC', T('small duplex; SFP standard', 'pequeno, duplex; padrão do SFP', 'pequeño, dúplex; estándar del SFP'), lc), ('SC', T('square push-pull', 'quadrado, push-pull', 'cuadrado, push-pull'), sc), ('ST', T('round bayonet; legacy', 'redondo, baioneta; legado', 'redondo, bayoneta; heredado'), st), ('MPO/MTP', T('12 or more fibers; 40/100G', '12 ou mais fibras; 40/100G', '12 o más fibras; 40/100G'), mpo)]
    for i, (n, d, f) in enumerate(items): b += card(25 + i * 165, n, d[L], f)
    b += box(150, 310, 260, 44, 'blue', 8) + text(280, 338, T('UPC: flat polish · blue body', 'UPC: polimento plano · corpo azul', 'UPC: pulido plano · cuerpo azul')[L], 13, 800, C['blue'][1])
    b += box(450, 310, 260, 44, 'green', 8) + text(580, 338, T('APC: 8° angle · green body', 'APC: ângulo de 8° · corpo verde', 'APC: ángulo de 8° · cuerpo verde')[L], 13, 800, C['green'][1])
    b += text(W / 2, 374, T('Never mate APC with UPC.', 'Nunca conecte APC com UPC.', 'Nunca conectes APC con UPC.')[L], 12, 800, C['rose'][1])
    return svg(W, H, b, title)


def v2_ch02_transceivers(L):
    title = T('Transceiver form factors and speeds', 'Formatos e velocidades de transceptores', 'Formatos y velocidades de transceptores')[L]
    W, H = 860, 400; b = text(W / 2, 30, title, 19, 700)
    rows = [('SFP', '1 Gbps', T('fiber or copper (1000BASE-T)', 'fibra ou cobre (1000BASE-T)', 'fibra o cobre (1000BASE-T)'), 'slate', 1),
            ('SFP+', '10 Gbps', T('same size as SFP; usually accepts 1G', 'mesmo tamanho do SFP; costuma aceitar 1G', 'mismo tamaño que SFP; suele aceptar 1G'), 'blue', 2),
            ('SFP28', '25 Gbps', T('server and uplinks', 'servidores e uplinks', 'servidores y enlaces ascendentes'), 'teal', 3),
            ('QSFP+', '40 Gbps', T('4 × 10G lanes; breakout', '4 vias de 10G; breakout', '4 carriles de 10G; breakout'), 'violet', 4),
            ('QSFP28', '100 Gbps', T('4 × 25G lanes; breakout', '4 vias de 25G; breakout', '4 carriles de 25G; breakout'), 'amber', 5),
            ('QSFP-DD / OSFP', '400 Gbps+', T('spines, providers', 'spines, provedores', 'spines, proveedores'), 'rose', 6)]
    for i, (n, sp, d, col, w) in enumerate(rows):
        y = 56 + i * 44
        b += box(30, y, 170, 36, col, 6) + text(115, y + 24, n, 14, 800, C[col][1])
        b += f"<rect x='215' y='{y + 8}' width='{w * 40}' height='20' rx='4' fill='{C[col][1]}' opacity='.75'/>" + text(225 + w * 40, y + 24, sp, 14, 800, INK, anchor='start')
        b += text(570, y + 24, d[L], 12, 600, MUTED, anchor='start')
    b += box(30, 330, 390, 50, 'slate', 8, 1.2) + text(225, 352, T('DAC: twinax copper, plugs built in, ≈ 5–7 m', 'DAC: cobre twinax, plugues embutidos, ≈ 5–7 m', 'DAC: cobre twinax, conectores integrados, ≈ 5–7 m')[L], 12, 700, INK) + text(225, 370, T('cheapest, for servers in the same rack', 'mais barato, para servidores no mesmo rack', 'el más barato, para servidores en el mismo rack')[L], 11, 600, MUTED)
    b += box(440, 330, 390, 50, 'slate', 8, 1.2) + text(635, 352, T('AOC: fiber, transceivers built in, ≈ 100 m', 'AOC: fibra, transceptores embutidos, ≈ 100 m', 'AOC: fibra, transceptores integrados, ≈ 100 m')[L], 12, 700, INK) + text(635, 370, T('lighter and longer than DAC', 'mais leve e mais longo que o DAC', 'más ligero y largo que el DAC')[L], 11, 600, MUTED)
    return svg(W, H, b, title)


def v2_ch02_structured(L):
    title = T('Structured cabling in a building', 'Cabeamento estruturado num prédio', 'Cableado estructurado en un edificio')[L]
    W, H = 860, 470; b = text(W / 2, 30, title, 19, 700)
    floors = [(70, T('Floor 3', 'Andar 3', 'Piso 3')), (190, T('Floor 2', 'Andar 2', 'Piso 2')), (310, T('Floor 1', 'Andar 1', 'Piso 1'))]
    b += f"<rect x='20' y='55' width='820' height='370' rx='8' fill='#f8fafc' stroke='{LINE}' stroke-width='2'/>"
    for y, name in floors:
        b += f"<line x1='20' y1='{y + 115}' x2='840' y2='{y + 115}' stroke='{LINE}'/>" + text(40, y + 20, name[L], 13, 800, MUTED, anchor='start')
        idf = 'MDF' if y == 310 else 'IDF'
        col = 'rose' if idf == 'MDF' else 'violet'
        b += box(330, y + 20, 110, 70, col, 8) + text(385, y + 50, idf, 15, 800, C[col][1]) + text(385, y + 72, T('patch panel + switch', 'patch panel + switch', 'panel de parcheo + switch')[L], 10, 600, INK, wrapn=16)
        b += _line(440, y + 55, 750, y + 55, '#2563eb', 2)
        for k in range(3):
            x = 560 + k * 95
            b += box(x - 22, y + 40, 44, 30, 'blue', 4) + text(x, y + 59, T('jack', 'tomada', 'toma')[L], 10, 700, C['blue'][1])
        if y != 310: b += _line(385, y + 90, 385, y + 140 if y == 190 else y + 140, '#d97706', 4)
    b += _line(385, 285, 385, 330, '#d97706', 4)
    b += box(100, 330, 140, 60, 'amber', 8) + text(170, 356, 'Demarc', 14, 800, C['amber'][1]) + text(170, 376, T('provider ONT / CPE', 'ONT / CPE do provedor', 'ONT / CPE del proveedor')[L], 10, 600, INK)
    b += arrow(240, 360, 328, 360)
    b += text(560, 445 - 10, '', 1)
    leg = [('#d97706', T('backbone (vertical): usually fiber', 'backbone (vertical): normalmente fibra', 'troncal (vertical): normalmente fibra')), ('#2563eb', T('horizontal: Cat 6/6a, ≤ 90 m to the work area', 'horizontal: Cat 6/6a, ≤ 90 m até a área de trabalho', 'horizontal: Cat 6/6a, ≤ 90 m hasta el área de trabajo'))]
    for i, (c, t) in enumerate(leg):
        b += f"<line x1='120' y1='{445 + i * 0}' x2='120' y2='445' stroke='{c}'/>"
    b += f"<line x1='60' y1='448' x2='100' y2='448' stroke='#d97706' stroke-width='4'/>" + text(108, 453, leg[0][1][L], 12, 600, INK, anchor='start')
    b += f"<line x1='460' y1='448' x2='500' y2='448' stroke='#2563eb' stroke-width='3'/>" + text(508, 453, leg[1][1][L], 12, 600, INK, anchor='start')
    return svg(W, H, b, title)


def v2_ch02_counters(L):
    title = T('Reading interface counters', 'Lendo os contadores da interface', 'Leer los contadores de la interfaz')[L]
    W, H = 860, 460; b = text(W / 2, 30, title, 19, 700)
    rows = [('CRC / FCS', T('bad checksum on received frames', 'quadros recebidos com checksum errado', 'tramas recibidas con checksum erróneo'), T('cable, connector, EMI, dirty fiber, duplex mismatch (full side)', 'cabo, conector, EMI, fibra suja, duplex incompatível (lado full)', 'cable, conector, EMI, fibra sucia, dúplex discordante (lado full)'), 'rose'),
            ('Runts', T('frames < 64 bytes', 'quadros < 64 bytes', 'tramas < 64 bytes'), T('duplex mismatch, collisions, bad NIC', 'duplex incompatível, colisões, placa ruim', 'dúplex discordante, colisiones, NIC defectuosa'), 'rose'),
            ('Giants', T('frames > 1518 bytes (1522 tagged)', 'quadros > 1518 bytes (1522 com tag)', 'tramas > 1518 bytes (1522 con etiqueta)'), T('MTU / jumbo-frame mismatch', 'MTU / jumbo frame diferente', 'MTU / tramas jumbo distintas'), 'amber'),
            ('Late collisions', T('collisions after 64 bytes', 'colisões depois de 64 bytes', 'colisiones después de 64 bytes'), T('duplex mismatch (half side), cable too long', 'duplex incompatível (lado half), cabo longo demais', 'dúplex discordante (lado half), cable demasiado largo'), 'rose'),
            ('Output drops', T('outgoing queue full', 'fila de saída cheia', 'cola de salida llena'), T('congestion, not a cable fault', 'congestionamento, não defeito de cabo', 'congestión, no falla de cable'), 'blue'),
            ('Resets / flaps', T('link going down and up', 'link caindo e voltando', 'enlace que cae y vuelve'), T('loose cable, failing optic, far-end power', 'cabo solto, transceptor falhando, energia na outra ponta', 'cable flojo, transceptor fallando, energía en el otro extremo'), 'violet'),
            ('err-disabled', T('port shut by the switch', 'porta desligada pelo switch', 'puerto apagado por el switch'), T('port security, BPDU guard, loop, flapping', 'port security, BPDU guard, laço, flapping', 'port security, BPDU guard, bucle, flapping'), 'amber')]
    b += text(30, 64, T('Counter', 'Contador', 'Contador')[L], 13, 800, MUTED, anchor='start') + text(210, 64, T('Means', 'Significa', 'Significa')[L], 13, 800, MUTED, anchor='start') + text(500, 64, T('Usual cause', 'Causa comum', 'Causa habitual')[L], 13, 800, MUTED, anchor='start')
    for i, (n, m, c, col) in enumerate(rows):
        y = 76 + i * 48
        b += box(20, y, 820, 40, col, 6, 1.4) + text(32, y + 26, n, 14, 800, C[col][1], anchor='start') + text(210, y + 26, m[L], 12, 600, INK, anchor='start') + text(500, y + 26, c[L], 12, 600, INK, anchor='start')
    b += text(W / 2, 430, T('Clear the counters, wait, and check whether they are still rising.', 'Zere os contadores, espere e veja se continuam subindo.', 'Pon los contadores a cero, espera y comprueba si siguen subiendo.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch02-pinout': v2_ch02_pinout, 'v2-ch02-fiber': v2_ch02_fiber, 'v2-ch02-connectors': v2_ch02_connectors,
             'v2-ch02-transceivers': v2_ch02_transceivers, 'v2-ch02-structured': v2_ch02_structured, 'v2-ch02-counters': v2_ch02_counters})


# ---------------------------------------------------------------- Volume 2, Chapter 3 figures
def v2_ch03_mac(L):
    title = T('Anatomy of a MAC address', 'Anatomia de um endereço MAC', 'Anatomía de una dirección MAC')[L]
    W, H = 860, 400; b = text(W / 2, 30, title, 19, 700)
    octs = ['3C', '52', '82', '1A', '7F', '09']
    for i, o in enumerate(octs):
        x = 70 + i * 122; col = 'blue' if i < 3 else 'teal'
        b += box(x, 70, 108, 70, col, 8) + text(x + 54, 116, o, 30, 800, C[col][1], mono=True)
    b += f"<path d='M70 155 h352' stroke='{C['blue'][1]}' stroke-width='3'/>" + text(246, 180, T('OUI: manufacturer (24 bits)', 'OUI: fabricante (24 bits)', 'OUI: fabricante (24 bits)')[L], 14, 800, C['blue'][1])
    b += f"<path d='M436 155 h352' stroke='{C['teal'][1]}' stroke-width='3'/>" + text(612, 180, T('device part (24 bits)', 'parte do dispositivo (24 bits)', 'parte del dispositivo (24 bits)')[L], 14, 800, C['teal'][1])
    bits = '00111100'
    b += text(124, 222, T('first byte 0x3C in binary:', 'primeiro byte 0x3C em binário:', 'primer byte 0x3C en binario:')[L], 13, 700, MUTED)
    for i, bt in enumerate(bits):
        x = 70 + i * 40; col = 'rose' if i == 7 else ('amber' if i == 6 else 'slate')
        b += box(x, 236, 34, 40, col, 4) + text(x + 17, 263, bt, 18, 800, C[col][1], mono=True)
    b += arrow(377, 282, 377, 312) + arrow(337, 282, 300, 312)
    b += text(400, 330, T('I/G bit: 0 = unicast, 1 = multicast', 'Bit I/G: 0 = unicast, 1 = multicast', 'Bit I/G: 0 = unicast, 1 = multicast')[L], 13, 800, C['rose'][1], anchor='start')
    b += text(300, 352, T('U/L bit: 0 = universal (burned in), 1 = locally administered', 'Bit U/L: 0 = universal (de fábrica), 1 = administrado localmente', 'Bit U/L: 0 = universal (de fábrica), 1 = administrada localmente')[L], 13, 800, C['amber'][1], anchor='start')
    b += box(560, 216, 280, 100, 'slate', 8, 1.2)
    for i, (k, v) in enumerate([(T('Broadcast', 'Broadcast', 'Broadcast'), 'FF-FF-FF-FF-FF-FF'), (T('IPv4 multicast', 'Multicast IPv4', 'Multicast IPv4'), '01-00-5E-…'), (T('IPv6 multicast', 'Multicast IPv6', 'Multicast IPv6'), '33-33-…')]):
        b += text(575, 244 + i * 26, k[L], 12, 700, INK, anchor='start') + text(825, 244 + i * 26, v, 12, 600, INK, anchor='end', mono=True)
    b += text(W / 2, 388, 'Windows 3C-52-82-1A-7F-09 · Linux/macOS 3c:52:82:1a:7f:09 · Cisco 3c52.821a.7f09', 12, 600, MUTED, mono=True)
    return svg(W, H, b, title)


def v2_ch03_learning(L):
    title = T('How a switch learns, floods and forwards', 'Como um switch aprende, inunda e encaminha', 'Cómo un switch aprende, inunda y reenvía')[L]
    W, H = 880, 490; b = text(W / 2, 30, title, 19, 700)
    steps = [(T('1. A sends to B. Table empty: learn A, flood.', '1. A envia para B. Tabela vazia: aprende A, inunda.', '1. A envía a B. Tabla vacía: aprende A, inunda.'), [1, 2, 3], ['A → 1']),
             (T('2. B replies to A: learn B, forward to port 1 only.', '2. B responde a A: aprende B, encaminha só pela porta 1.', '2. B responde a A: aprende B, reenvía solo por el puerto 1.'), [0], ['A → 1', 'B → 2'])]
    for k, (cap, outs, table) in enumerate(steps):
        ox = 20 + k * 440
        b += f"<rect x='{ox}' y='50' width='420' height='395' rx='12' fill='#f8fafc' stroke='{LINE}'/>"
        b += text(ox + 210, 76, cap[L], 13, 800, INK, wrapn=48)
        sx, sy = ox + 210, 230
        pcs = [(ox + 70, 150, 'A', 1), (ox + 350, 150, 'B', 2), (ox + 70, 320, 'C', 3), (ox + 350, 320, 'D', 4)]
        src = 0 if k == 0 else 1
        for i, (x, y, n, p) in enumerate(pcs):
            active = (i == src) or (i in outs)
            col = '#2563eb' if i == src else ('#dc2626' if (k == 0 and i in outs) else ('#15803d' if i in outs else LINE))
            b += f"<line x1='{x}' y1='{y}' x2='{sx}' y2='{sy}' stroke='{col}' stroke-width='{3.5 if active else 2}'{'' if active else ' stroke-dasharray=\"5 5\"'}/>"
            b += box(x - 26, y - 20, 52, 40, 'blue', 6) + text(x, y + 6, n, 16, 800, C['blue'][1])
            b += text((x + sx) / 2 + (14 if x > sx else -14), (y + sy) / 2 - 4, f'{p}', 12, 800, MUTED)
        b += box(sx - 50, sy - 22, 100, 44, 'teal', 8) + text(sx, sy + 6, 'Switch', 14, 800, C['teal'][1])
        b += box(ox + 120, 360, 180, 26 + 20 * len(table), 'amber', 6, 1.2) + text(ox + 210, 380, T('MAC table', 'Tabela MAC', 'Tabla MAC')[L], 12, 800, C['amber'][1])
        for j, row in enumerate(table): b += text(ox + 210, 400 + j * 20, row, 13, 700, INK, mono=True)
    b += text(W / 2, 472, T('Blue: sender · red: flooded (unknown destination) · green: forwarded (known destination)', 'Azul: emissor · vermelho: inundado (destino desconhecido) · verde: encaminhado (destino conhecido)', 'Azul: emisor · rojo: inundado (destino desconocido) · verde: reenviado (destino conocido)')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch03_domains(L):
    title = T('Collision domains and broadcast domains', 'Domínios de colisão e de broadcast', 'Dominios de colisión y de broadcast')[L]
    W, H = 880, 430; b = text(W / 2, 30, title, 19, 700)
    b += f"<rect x='20' y='60' width='430' height='300' rx='16' fill='none' stroke='{C['violet'][1]}' stroke-width='2.5' stroke-dasharray='8 6'/>"
    b += f"<rect x='470' y='60' width='390' height='300' rx='16' fill='none' stroke='{C['violet'][1]}' stroke-width='2.5' stroke-dasharray='8 6'/>"
    b += box(395, 70, 90, 40, 'rose', 8) + text(440, 96, T('Router', 'Roteador', 'Router')[L], 14, 800, C['rose'][1])
    b += box(180, 150, 100, 40, 'teal', 8) + text(230, 176, 'Switch', 14, 800, C['teal'][1])
    b += box(620, 150, 90, 40, 'slate', 8) + text(665, 176, 'Hub', 14, 800, C['slate'][1])
    b += _line(480, 110, 650, 150, INK, 2.5)
    def badge(x, y, n): return f"<circle cx='{x}' cy='{y}' r='12' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='2'/>" + text(x, y + 5, str(n), 12, 800, C['amber'][1])
    b += _line(400, 110, 260, 150, C['amber'][1], 4) + badge(330, 130, 1)
    for i in range(4):
        x = 60 + i * 110
        b += _line(230, 190, x, 300, C['amber'][1], 4) + box(x - 24, 300, 48, 32, 'blue', 5) + text(x, 321, 'PC', 12, 800, C['blue'][1])
        b += badge((230 + x) / 2, 245, i + 2)
    for i in range(3):
        x = 560 + i * 105
        b += _line(665, 190, x, 300, INK, 2) + box(x - 24, 300, 48, 32, 'blue', 5) + text(x, 321, 'PC', 12, 800, C['blue'][1])
    b += badge(790, 140, 6)
    b += f"<rect x='510' y='120' width='310' height='225' rx='26' fill='none' stroke='{C['amber'][1]}' stroke-width='2'/>"
    b += text(W / 2, 390, T('Dashed violet = broadcast domains (2: one per router interface) · amber = collision domains (6)', 'Violeta tracejado = domínios de broadcast (2: um por interface do roteador) · âmbar = domínios de colisão (6)', 'Violeta discontinuo = dominios de broadcast (2: uno por interfaz del router) · ámbar = dominios de colisión (6)')[L], 12, 700, INK)
    b += text(W / 2, 412, T('Routers and VLANs separate broadcast domains · switch and router ports separate collision domains · hubs separate nothing', 'Roteadores e VLANs separam broadcast · portas de switch e roteador separam colisão · hubs não separam nada', 'Routers y VLAN separan broadcast · puertos de switch y router separan colisión · los hubs no separan nada')[L], 12, 600, MUTED)
    return svg(W, H, b, title)


def v2_ch03_methods(L):
    title = T('Switching methods: when does forwarding start?', 'Métodos de comutação: quando o encaminhamento começa?', 'Métodos de conmutación: ¿cuándo empieza el reenvío?')[L]
    W, H = 860, 360; b = text(W / 2, 30, title, 19, 700)
    segs = [(T('Preamble', 'Preâmbulo', 'Preámbulo'), 70, 'slate'), (T('Dest MAC', 'MAC destino', 'MAC destino'), 80, 'amber'), (T('Src MAC', 'MAC origem', 'MAC origen'), 80, 'amber'), (T('Type', 'Tipo', 'Tipo'), 50, 'amber'), (T('Payload', 'Carga útil', 'Carga útil'), 380, 'violet'), ('FCS', 50, 'rose')]
    x = 60
    for n, w, col in segs:
        b += box(x, 60, w, 44, col, 3, 1.5) + text(x + w / 2, 87, n[L] if not isinstance(n, str) else n, 12, 700, INK); x += w
    marks = [(210, T('Cut-through: after the destination MAC', 'Cut-through: depois do MAC de destino', 'Cut-through: después de la MAC de destino'), 'amber', 150),
             (130 + 64 * 4.2 + 60, T('Fragment-free: after the first 64 bytes', 'Fragment-free: depois dos primeiros 64 bytes', 'Fragment-free: después de los primeros 64 bytes'), 'teal', 205),
             (770, T('Store-and-forward: after the whole frame and FCS check', 'Store-and-forward: depois do quadro inteiro e da checagem do FCS', 'Store-and-forward: después de toda la trama y la comprobación del FCS'), 'blue', 260)]
    for mx, lab, col, y in marks:
        b += f"<line x1='{mx}' y1='108' x2='{mx}' y2='{y - 14}' stroke='{C[col][1]}' stroke-width='3'/>"
        b += box(max(20, min(mx - 200, 440)), y - 14, 400, 34, col, 6) + text(max(20, min(mx - 200, 440)) + 200, y + 8, lab[L], 12, 800, C[col][1])
    b += text(W / 2, 330, T('Earlier start = lower latency, but corrupted frames get forwarded.', 'Começar antes = menos latência, mas quadros corrompidos são encaminhados.', 'Empezar antes = menos latencia, pero se reenvían tramas dañadas.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch03-mac': v2_ch03_mac, 'v2-ch03-learning': v2_ch03_learning, 'v2-ch03-domains': v2_ch03_domains, 'v2-ch03-methods': v2_ch03_methods})


# ---------------------------------------------------------------- Volume 2, Chapter 4 figures
def v2_ch04_modes(L):
    title = T('IOS command modes', 'Modos de comando do IOS', 'Modos de comando de IOS')[L]
    W, H = 860, 470; b = text(W / 2, 30, title, 19, 700)
    nodes = [(430, 80, T('User EXEC', 'EXEC usuário', 'EXEC de usuario'), 'Switch>', 'slate'),
             (430, 180, T('Privileged EXEC', 'EXEC privilegiado', 'EXEC privilegiado'), 'Switch#', 'blue'),
             (430, 280, T('Global configuration', 'Configuração global', 'Configuración global'), 'Switch(config)#', 'teal')]
    for x, y, n, p, col in nodes:
        b += box(x - 150, y - 30, 300, 60, col, 10) + text(x, y - 5, n[L], 15, 800, C[col][1]) + text(x, y + 18, p, 13, 700, INK, mono=True)
    b += arrow(390, 112, 390, 148) + text(380, 135, 'enable', 12, 700, MUTED, anchor='end', mono=True)
    b += arrow(470, 148, 470, 112) + text(480, 135, 'disable', 12, 700, MUTED, anchor='start', mono=True)
    b += arrow(390, 212, 390, 248) + text(380, 235, 'configure terminal', 12, 700, MUTED, anchor='end', mono=True)
    b += arrow(470, 248, 470, 212) + text(480, 235, T('exit / end / Ctrl+Z', 'exit / end / Ctrl+Z', 'exit / end / Ctrl+Z')[L], 12, 700, MUTED, anchor='start', mono=True)
    subs = [(130, T('Interface', 'Interface', 'Interfaz'), '(config-if)#', 'interface gi1/0/1'), (330, T('Line', 'Linha', 'Línea'), '(config-line)#', 'line vty 0 15'),
            (530, T('Router', 'Roteador', 'Router'), '(config-router)#', 'router ospf 1'), (730, 'VLAN', '(config-vlan)#', 'vlan 10')]
    for x, n, p, c in subs:
        b += _line(430, 310, x, 370, LINE, 2) + box(x - 90, 370, 180, 64, 'amber', 8) + text(x, 394, n if isinstance(n, str) else n[L], 14, 800, C['amber'][1]) + text(x, 416, p, 12, 700, INK, mono=True)
        b += text(x, 452, c, 11, 600, MUTED, mono=True)
    return svg(W, H, b, title)


def v2_ch04_memory(L):
    title = T('Device memory and the boot sequence', 'Memória do dispositivo e sequência de boot', 'Memoria del dispositivo y secuencia de arranque')[L]
    W, H = 860, 420; b = text(W / 2, 30, title, 19, 700)
    mems = [('ROM', T('bootstrap · POST · ROMMON', 'bootstrap · POST · ROMMON', 'bootstrap · POST · ROMMON'), 'slate', True),
            ('Flash', T('IOS image files', 'imagens do IOS', 'imágenes de IOS'), 'blue', True),
            ('NVRAM', T('startup-config', 'startup-config', 'startup-config'), 'teal', True),
            ('RAM', T('running IOS · running-config · tables', 'IOS em execução · running-config · tabelas', 'IOS en ejecución · running-config · tablas'), 'rose', False)]
    for i, (n, d, col, keep) in enumerate(mems):
        x = 30 + i * 207
        b += box(x, 60, 190, 110, col, 10) + text(x + 95, 92, n, 18, 800, C[col][1]) + text(x + 95, 118, d[L], 12, 600, INK, wrapn=24)
        b += text(x + 95, 160, (T('kept when powered off', 'mantida sem energia', 'se conserva sin energía') if keep else T('lost when powered off', 'perdida sem energia', 'se pierde sin energía'))[L], 11, 700, C['green'][1] if keep else C['rose'][1])
    steps = [T('1 POST checks hardware', '1 POST testa o hardware', '1 POST prueba el hardware'), T('2 Bootstrap loads from ROM', '2 Bootstrap carrega da ROM', '2 Bootstrap se carga desde ROM'),
             T('3 IOS loaded from flash (boot system or first image; none → ROMMON)', '3 IOS carregado da flash (boot system ou primeira imagem; nenhuma → ROMMON)', '3 IOS se carga desde flash (boot system o primera imagen; ninguna → ROMMON)'),
             T('4 startup-config (NVRAM) copied to RAM as running-config', '4 startup-config (NVRAM) copiada para a RAM como running-config', '4 startup-config (NVRAM) se copia a RAM como running-config')]
    for i, s in enumerate(steps):
        y = 200 + i * 44
        b += box(60, y, 740, 36, 'slate', 6, 1.2) + text(76, y + 23, s[L], 13, 700, INK, anchor='start')
    b += text(W / 2, 392, T('copy running-config startup-config saves RAM → NVRAM · register 0x2102 normal, 0x2142 ignore startup-config', 'copy running-config startup-config salva RAM → NVRAM · registro 0x2102 normal, 0x2142 ignora a startup-config', 'copy running-config startup-config guarda RAM → NVRAM · registro 0x2102 normal, 0x2142 ignora la startup-config')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch04_cdp(L):
    title = T('Discovering neighbors with CDP and LLDP', 'Descobrindo vizinhos com CDP e LLDP', 'Descubrir vecinos con CDP y LLDP')[L]
    W, H = 860, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(60, 80, 200, 70, 'teal', 10) + text(160, 110, 'BR1-ACC-SW01', 14, 800, C['teal'][1]) + text(160, 132, 'Gi1/0/48', 12, 600, INK, mono=True)
    b += box(600, 80, 200, 70, 'violet', 10) + text(700, 110, 'BR1-DIST-SW01', 14, 800, C['violet'][1]) + text(700, 132, 'Gi1/0/1', 12, 600, INK, mono=True)
    b += _line(260, 115, 600, 115, INK, 3)
    b += arrow(300, 100, 560, 100, True) + arrow(560, 130, 300, 130, True)
    b += text(430, 92, T('advertisements (layer 2 multicast)', 'anúncios (multicast de camada 2)', 'anuncios (multicast de capa 2)')[L], 12, 700, MUTED)
    info = [T('Device ID (hostname)', 'Device ID (nome)', 'Device ID (nombre)'), T('Local and remote port', 'Porta local e remota', 'Puerto local y remoto'), T('Platform / model', 'Plataforma / modelo', 'Plataforma / modelo'), T('Capabilities (router, switch, phone)', 'Capacidades (roteador, switch, telefone)', 'Capacidades (router, switch, teléfono)'), T('Management IP address (detail)', 'Endereço IP de gerência (detail)', 'Dirección IP de administración (detail)'), T('Software version (detail)', 'Versão do software (detail)', 'Versión de software (detail)')]
    b += box(60, 180, 360, 42 + 26 * len(info), 'slate', 8, 1.2) + text(240, 204, T('What a neighbor learns', 'O que o vizinho aprende', 'Lo que aprende el vecino')[L], 13, 800, INK)
    for i, s in enumerate(info): b += text(80, 232 + i * 26, '• ' + s[L], 12, 600, INK, anchor='start')
    rows = [('', 'CDP', 'LLDP'), (T('Standard', 'Padrão', 'Estándar'), 'Cisco', 'IEEE 802.1AB'), (T('Default on Cisco', 'Padrão na Cisco', 'Predeterminado en Cisco'), T('on', 'ligado', 'activado'), T('off (lldp run)', 'desligado (lldp run)', 'desactivado (lldp run)')), (T('Timers', 'Temporizadores', 'Temporizadores'), '60 s / 180 s', '30 s / 120 s')]
    for i, (a, c, l) in enumerate(rows):
        y = 190 + i * 40; g = lambda v: v if isinstance(v, str) else v[L]
        col = 'blue' if i == 0 else 'slate'
        b += box(450, y, 350, 34, col, 4, 1) + text(460, y + 22, g(a), 12, 800, INK, anchor='start') + text(640, y + 22, g(c), 12, 700, INK) + text(740, y + 22, g(l), 12, 700, INK)
    b += text(625, 370, T('Disable on untrusted ports (internet edge, guest, partners).', 'Desative em portas não confiáveis (borda da internet, visitantes, parceiros).', 'Desactívalos en puertos no confiables (borde de internet, invitados, socios).')[L], 12, 700, C['rose'][1], wrapn=48)
    return svg(W, H, b, title)


def v2_ch04_docs(L):
    title = T('Physical, logical and rack documentation', 'Documentação física, lógica e de rack', 'Documentación física, lógica y de rack')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    heads = [(20, T('Physical (cabling)', 'Física (cabeamento)', 'Física (cableado)')), (310, T('Logical layer 3', 'Lógica camada 3', 'Lógica capa 3')), (600, T('Rack elevation', 'Elevação do rack', 'Elevación del rack'))]
    for x, h in heads:
        b += f"<rect x='{x}' y='50' width='270' height='340' rx='12' fill='#f8fafc' stroke='{LINE}'/>" + text(x + 135, 76, h[L], 14, 800)
    # physical
    b += box(60, 100, 190, 40, 'violet', 6) + text(155, 125, 'DIST-SW01 Gi1/0/1', 11, 700, C['violet'][1], mono=True)
    b += _line(155, 140, 155, 200, '#d97706', 4) + text(165, 175, T('fiber F03, 120 m', 'fibra F03, 120 m', 'fibra F03, 120 m')[L], 11, 600, MUTED, anchor='start')
    b += box(60, 200, 190, 40, 'teal', 6) + text(155, 225, 'ACC-SW01 Gi1/0/48', 11, 700, C['teal'][1], mono=True)
    b += _line(155, 240, 155, 300, '#2563eb', 3) + text(165, 275, T('panel A-17 → jack 2-117', 'painel A-17 → tomada 2-117', 'panel A-17 → toma 2-117')[L], 11, 600, MUTED, anchor='start')
    b += box(95, 300, 120, 36, 'blue', 6) + text(155, 323, 'PC 2-117', 12, 700, C['blue'][1])
    # logical
    b += box(370, 100, 150, 44, 'rose', 6) + text(445, 127, T('Router / L3', 'Roteador / L3', 'Router / L3')[L], 12, 800, C['rose'][1])
    b += _line(445, 144, 445, 190, LINE, 2) + _line(330, 190 - 12, 330, 190 + 2 * 62 + 22, LINE, 2) + _line(330, 178, 445, 178, LINE, 2)
    for i, (sub, v) in enumerate([('10.20.10.0/24', 'VLAN 10'), ('10.20.20.0/24', 'VLAN 20'), ('10.20.99.0/24', 'VLAN 99')]):
        y = 190 + i * 62
        b += _line(330, y + 22, 345, y + 22, LINE, 2) + box(345, y, 200, 44, 'teal', 6) + text(445, y + 19, sub, 12, 800, C['teal'][1], mono=True) + text(445, y + 36, v + ' · .1 gateway', 10, 600, INK)
    # rack
    units = [('Patch panel A', 'slate'), ('Patch panel B', 'slate'), ('ACC-SW01', 'teal'), ('ACC-SW02', 'teal'), ('', None), ('DIST-SW01', 'violet'), ('', None), ('UPS 2U', 'amber')]
    for i, (n, col) in enumerate(units):
        y = 96 + i * 34
        b += text(625, y + 22, str(42 - i), 10, 600, MUTED, anchor='end')
        if col: b += box(632, y, 220, 30, col, 3, 1.2) + text(742, y + 20, n, 11, 700, C[col][1])
        else: b += f"<rect x='632' y='{y}' width='220' height='30' fill='#e2e8f0' stroke='{LINE}'/>" + text(742, y + 20, T('blanking panel', 'painel cego', 'panel ciego')[L], 10, 600, MUTED)
    b += text(W / 2, 420, T('Plus: IPAM, asset inventory, naming conventions, baselines and golden configurations.', 'Além disso: IPAM, inventário, convenções de nomes, baselines e configurações-padrão.', 'Además: IPAM, inventario, convenciones de nombres, líneas base y configuraciones de referencia.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch04-modes': v2_ch04_modes, 'v2-ch04-memory': v2_ch04_memory, 'v2-ch04-cdp': v2_ch04_cdp, 'v2-ch04-docs': v2_ch04_docs})


# ---------------------------------------------------------------- Volume 2, Chapter 5 figures
def v2_ch05_binary(L):
    title = T('Binary place values in an octet', 'Valores posicionais binários num octeto', 'Valores posicionales binarios en un octeto')[L]
    W, H = 860, 400; b = text(W / 2, 30, title, 19, 700)
    vals = [128, 64, 32, 16, 8, 4, 2, 1]
    for row, (dec, bits) in enumerate([(77, '01001101'), (200, '11001000')]):
        y = 70 + row * 130
        b += text(40, y + 64, str(dec), 26, 800, C['blue'][1], anchor='start')
        for i, v in enumerate(vals):
            x = 140 + i * 82; on = bits[i] == '1'; col = 'teal' if on else 'slate'
            b += text(x + 36, y + 16, str(v), 13, 700, MUTED)
            b += box(x, y + 26, 72, 54, col, 6) + text(x + 36, y + 62, bits[i], 24, 800, C[col][1], mono=True)
        parts = ' + '.join(str(v) for v, bt in zip(vals, bits) if bt == '1')
        b += text(140, y + 106, f"{parts} = {dec}", 15, 700, INK, anchor='start')
    b += text(W / 2, 345, T('Mask octet values (bits on from the left):', 'Valores de octeto de máscara (bits ligados da esquerda):', 'Valores de octeto de máscara (bits activados desde la izquierda):')[L], 14, 800, INK)
    b += text(W / 2, 375, '0 · 128 · 192 · 224 · 240 · 248 · 252 · 254 · 255', 18, 800, C['violet'][1], mono=True)
    return svg(W, H, b, title)


def v2_ch05_anatomy(L):
    title = T('Network and host portions: 172.16.45.200/20', 'Partes de rede e de host: 172.16.45.200/20', 'Partes de red y de host: 172.16.45.200/20')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    rows = [(T('Address', 'Endereço', 'Dirección'), '10101100.00010000.0010', '1101.11001000', '172.16.45.200'),
            (T('Mask /20', 'Máscara /20', 'Máscara /20'), '11111111.11111111.1111', '0000.00000000', '255.255.240.0'),
            (T('Network (host bits 0)', 'Rede (bits de host 0)', 'Red (bits de host en 0)'), '10101100.00010000.0010', '0000.00000000', '172.16.32.0'),
            (T('Broadcast (host bits 1)', 'Broadcast (bits de host 1)', 'Broadcast (bits de host en 1)'), '10101100.00010000.0010', '1111.11111111', '172.16.47.255')]
    b += box(250, 52, 300, 26, 'blue', 4) + text(400, 70, T('network portion: 20 bits', 'parte de rede: 20 bits', 'parte de red: 20 bits')[L], 12, 800, C['blue'][1])
    b += box(550, 52, 160, 26, 'amber', 4) + text(630, 70, T('host: 12 bits', 'host: 12 bits', 'host: 12 bits')[L], 12, 800, C['amber'][1])
    for i, (lab, net, host, dec) in enumerate(rows):
        y = 100 + i * 64
        b += text(30, y + 26, lab[L], 13, 800, INK, anchor='start')
        b += box(250, y, 300, 40, 'blue', 4, 1.2) + text(400, y + 26, net, 14, 700, INK, mono=True)
        b += box(550, y, 160, 40, 'amber', 4, 1.2) + text(630, y + 26, host, 14, 700, INK, mono=True)
        b += text(730, y + 26, dec, 14, 800, C['teal'][1], anchor='start', mono=True)
    b += text(W / 2, 380, T('Usable: 172.16.32.1 – 172.16.47.254 · hosts = 2^12 − 2 = 4,094', 'Utilizáveis: 172.16.32.1 – 172.16.47.254 · hosts = 2^12 − 2 = 4.094', 'Utilizables: 172.16.32.1 – 172.16.47.254 · hosts = 2^12 − 2 = 4094')[L], 15, 800, INK)
    b += text(W / 2, 410, T('Block-size check: 256 − 240 = 16; 45 falls in 32–47', 'Conferência pelo bloco: 256 − 240 = 16; 45 cai em 32–47', 'Comprobación por bloque: 256 − 240 = 16; 45 cae en 32–47')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch05_blocks(L):
    title = T('Prefix, mask and block size', 'Prefixo, máscara e tamanho do bloco', 'Prefijo, máscara y tamaño de bloque')[L]
    W, H = 880, 430; b = text(W / 2, 30, title, 19, 700)
    masks = [128, 192, 224, 240, 248, 252, 254, 255]
    hdr = [(T('Mask value', 'Valor da máscara', 'Valor de máscara')), (T('Block size', 'Tamanho do bloco', 'Tamaño de bloque')), (T('2nd octet', '2º octeto', '2.º octeto')), (T('3rd octet', '3º octeto', '3.er octeto')), (T('4th octet (hosts)', '4º octeto (hosts)', '4.º octeto (hosts)'))]
    for r, h in enumerate(hdr):
        b += text(30, 82 + r * 62, h[L], 13, 800, INK, anchor='start')
    for i, m in enumerate(masks):
        x = 200 + i * 83
        cols = [(str(m), 'violet'), (str(256 - m), 'teal'), (f'/{9 + i}', 'slate'), (f'/{17 + i}', 'slate'), (f'/{25 + i} · {max(256 - m - 2, 0) if 25 + i < 31 else (2 if 25 + i == 31 else 1)}', 'blue')]
        for r, (t, col) in enumerate(cols):
            y = 60 + r * 62
            b += box(x, y, 76, 40, col, 5, 1.2) + text(x + 38, y + 26, t, 12 if r == 4 else 14, 800, C[col][1])
    b += text(W / 2, 395, T('Network = the multiple of the block size at or below the address; broadcast = next network − 1', 'Rede = múltiplo do bloco igual ou abaixo do endereço; broadcast = próxima rede − 1', 'Red = múltiplo del bloque igual o inferior a la dirección; broadcast = siguiente red − 1')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch05_vlsm(L):
    title = T('A VLSM plan for 192.168.50.0/24', 'Um plano VLSM para 192.168.50.0/24', 'Un plan VLSM para 192.168.50.0/24')[L]
    W, H = 880, 330; b = text(W / 2, 30, title, 19, 700)
    segs = [(0, 128, T('Sales /25', 'Vendas /25', 'Ventas /25'), '.0', 'blue'), (128, 64, T('Engineering /26', 'Engenharia /26', 'Ingeniería /26'), '.128', 'teal'), (192, 32, T('Office /27', 'Escritório /27', 'Oficina /27'), '.192', 'violet'),
            (224, 16, 'Lab /28', '.224', 'amber'), (240, 4, '/30', '.240', 'rose'), (244, 4, '/30', '.244', 'rose'), (248, 8, T('spare /29', 'livre /29', 'libre /29'), '.248', 'slate')]
    x0, scale = 30, 820 / 256
    for start, size, lab, s, col in segs:
        x = x0 + start * scale; w = size * scale
        b += box(x, 70, w, 80, col, 3, 1.5)
        if w > 60: b += text(x + w / 2, 115, lab if isinstance(lab, str) else lab[L], 13, 800, C[col][1])
        b += text(x + 2, 168, s, 11, 700, MUTED, anchor='start', mono=True) if size >= 16 or start == 240 else ''
    b += text(x0 + 242 * scale, 60, T('links', 'enlaces', 'enlaces')[L], 11, 700, C['rose'][1])
    rows = [(T('Sales', 'Vendas', 'Ventas'), '100', '/25', '.1 – .126'), (T('Engineering', 'Engenharia', 'Ingeniería'), '50', '/26', '.129 – .190'), (T('Office', 'Escritório', 'Oficina'), '25', '/27', '.193 – .222'), ('Lab', '12', '/28', '.225 – .238'), (T('Links', 'Enlaces', 'Enlaces'), '2 + 2', '/30', '.241–.242 · .245–.246')]
    for i, (n, h, p, r) in enumerate(rows):
        y = 200 + i * 24
        b += text(60, y, n if isinstance(n, str) else n[L], 13, 700, INK, anchor='start') + text(260, y, h, 13, 600, INK) + text(360, y, p, 13, 700, C['teal'][1]) + text(470, y, r, 13, 600, INK, anchor='start', mono=True)
    b += text(700, 250, T('Largest first;', 'Maiores primeiro;', 'Los mayores primero;')[L], 13, 800, INK) + text(700, 272, T('each on a multiple', 'cada um num múltiplo', 'cada uno en un múltiplo')[L], 13, 600, MUTED) + text(700, 292, T('of its own size', 'do próprio tamanho', 'de su propio tamaño')[L], 13, 600, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch05-binary': v2_ch05_binary, 'v2-ch05-anatomy': v2_ch05_anatomy, 'v2-ch05-blocks': v2_ch05_blocks, 'v2-ch05-vlsm': v2_ch05_vlsm})


# ---------------------------------------------------------------- Volume 2, Chapter 6 figures
def v2_ch06_notation(L):
    title = T('Abbreviating an IPv6 address', 'Abreviando um endereço IPv6', 'Abreviar una dirección IPv6')[L]
    W, H = 880, 380; b = text(W / 2, 30, title, 19, 700)
    full = ['2001', '0db8', '0000', '0000', '0a00', '0000', '0000', '0042']
    step1 = ['2001', 'db8', '0', '0', 'a00', '0', '0', '42']
    def row(y, groups, lab, hl=None):
        out = text(30, y + 28, lab, 13, 800, INK, anchor='start')
        for i, g in enumerate(groups):
            x = 230 + i * 80; col = 'amber' if hl and i in hl else 'blue'
            out += box(x, y, 70, 42, col, 5, 1.3) + text(x + 35, y + 28, g, 15, 800, C[col][1], mono=True)
            if i < 7: out += text(x + 75, y + 28, ':', 16, 800, MUTED)
        return out
    b += row(60, full, T('Full (8 hextets)', 'Completo (8 hextetos)', 'Completa (8 hextetos)')[L])
    b += row(140, step1, T('1. Drop leading zeros', '1. Tirar zeros à esquerda', '1. Quitar ceros iniciales')[L], hl={2, 3, 5, 6})
    b += text(30, 248, T('2. Replace ONE run of zeros with ::', '2. Trocar UMA sequência de zeros por ::', '2. Reemplazar UNA serie de ceros por ::')[L], 13, 800, INK, anchor='start')
    b += box(230, 222, 600, 46, 'teal', 6) + text(530, 252, '2001:db8::a00:0:0:42', 22, 800, C['teal'][1], mono=True)
    b += text(W / 2, 310, T('Two equal runs of zeros: replace the first. Never use :: twice.', 'Duas sequências iguais: troque a primeira. Nunca use :: duas vezes.', 'Dos series iguales: reemplaza la primera. Nunca uses :: dos veces.')[L], 13, 700, C['rose'][1])
    b += text(W / 2, 340, T('Expand: restore 4 digits per hextet, then fill :: with 0000 hextets until there are 8.', 'Expandir: volte a 4 dígitos por hexteto e preencha o :: com hextetos 0000 até chegar a 8.', 'Expandir: vuelve a 4 dígitos por hexteto y rellena :: con hextetos 0000 hasta llegar a 8.')[L], 13, 600, MUTED)
    return svg(W, H, b, title)


def v2_ch06_types(L):
    title = T('IPv6 address types', 'Tipos de endereço IPv6', 'Tipos de direcciones IPv6')[L]
    W, H = 880, 470; b = text(W / 2, 30, title, 19, 700)
    rows = [('2000::/3', T('Global unicast', 'Unicast global', 'Unicast global'), T('starts with 2 or 3 · internet-routable', 'começa com 2 ou 3 · roteável na internet', 'empieza por 2 o 3 · enrutable en internet'), 'blue'),
            ('fd00::/8', T('Unique local (fc00::/7)', 'Local única (fc00::/7)', 'Local única (fc00::/7)'), T('private, inside the organization', 'privado, dentro da organização', 'privada, dentro de la organización'), 'teal'),
            ('fe80::/10', 'Link-local', T('every interface · never routed · next hop', 'toda interface · nunca roteado · próximo salto', 'toda interfaz · nunca se enruta · siguiente salto'), 'amber'),
            ('ff00::/8', 'Multicast', T('ff02::1 all nodes · ff02::2 all routers', 'ff02::1 todos os nós · ff02::2 todos os roteadores', 'ff02::1 todos los nodos · ff02::2 todos los routers'), 'violet'),
            ('ff02::1:ffXX:XXXX', 'Solicited-node', T('last 24 bits of a unicast address', 'últimos 24 bits de um endereço unicast', 'últimos 24 bits de una dirección unicast'), 'violet'),
            ('::1/128', 'Loopback', T('the local host', 'o próprio host', 'el propio host'), 'slate'),
            ('::/128 · ::/0', T('Unspecified · default route', 'Não especificado · rota padrão', 'No especificada · ruta predeterminada'), T('no address yet (DAD) · any destination', 'ainda sem endereço (DAD) · qualquer destino', 'todavía sin dirección (DAD) · cualquier destino'), 'slate'),
            ('2001:db8::/32', T('Documentation', 'Documentação', 'Documentación'), T('examples only', 'só exemplos', 'solo ejemplos'), 'rose')]
    for i, (p, n, d, col) in enumerate(rows):
        y = 52 + i * 50
        b += box(20, y, 840, 42, col, 6, 1.3) + text(36, y + 27, p, 14, 800, C[col][1], anchor='start', mono=True) + text(300, y + 27, n if isinstance(n, str) else n[L], 14, 800, INK, anchor='start') + text(560, y + 27, d[L], 12, 600, INK, anchor='start')
    return svg(W, H, b, title)


def v2_ch06_eui64(L):
    title = T('Modified EUI-64 from a MAC address', 'EUI-64 modificado a partir de um MAC', 'EUI-64 modificado a partir de una MAC')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    mac = ['00', '12', '34', '56', '78', '90']
    b += text(30, 88, 'MAC', 15, 800, INK, anchor='start')
    for i, o in enumerate(mac):
        x = 160 + i * 90 + (40 if i >= 3 else 0)
        b += box(x, 62, 76, 42, 'slate', 5) + text(x + 38, 90, o, 18, 800, INK, mono=True)
    b += text(30, 168, T('1. Split, insert FFFE', '1. Dividir, inserir FFFE', '1. Dividir, insertar FFFE')[L], 13, 800, INK, anchor='start')
    seq = [('00', 'slate'), ('12', 'slate'), ('34', 'slate'), ('FF', 'amber'), ('FE', 'amber'), ('56', 'slate'), ('78', 'slate'), ('90', 'slate')]
    for i, (o, col) in enumerate(seq):
        x = 230 + i * 74
        b += box(x, 142, 64, 42, col, 5) + text(x + 32, 170, o, 17, 800, C[col][1], mono=True)
    b += text(30, 248, T('2. Flip the 7th bit of byte 1', '2. Inverter o 7º bit do 1º byte', '2. Invertir el 7.º bit del 1.er byte')[L], 13, 800, INK, anchor='start')
    for i, bt in enumerate('00000000'):
        x = 290 + i * 40; col = 'rose' if i == 6 else 'slate'
        b += box(x, 222, 34, 38, col, 4) + text(x + 17, 247, '1' if i == 6 else bt, 16, 800, C[col][1], mono=True)
    b += text(640, 247, '00 → 02', 17, 800, C['rose'][1], anchor='start', mono=True)
    b += text(30, 318, T('Interface ID', 'ID de interface', 'ID de interfaz')[L], 14, 800, INK, anchor='start')
    b += box(230, 292, 600, 46, 'teal', 6) + text(530, 322, '0212:34ff:fe56:7890', 22, 800, C['teal'][1], mono=True)
    b += text(W / 2, 380, T('Shortcut: second hex digit ± 2 (00→02, 3c→3e, ab→a9). Look for ff:fe in the middle.', 'Atalho: segundo dígito hexa ± 2 (00→02, 3c→3e, ab→a9). Procure ff:fe no meio.', 'Atajo: segundo dígito hexadecimal ± 2 (00→02, 3c→3e, ab→a9). Busca ff:fe en el medio.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch06_ndp(L):
    title = T('Neighbor Discovery messages', 'Mensagens do Neighbor Discovery', 'Mensajes de Neighbor Discovery')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    cols = [(130, T('Host A', 'Host A', 'Host A'), 'blue'), (440, T('Router', 'Roteador', 'Router'), 'rose'), (750, T('Host B', 'Host B', 'Host B'), 'blue')]
    for x, n, col in cols:
        b += box(x - 70, 54, 140, 40, col, 8) + text(x, 80, n[L], 14, 800, C[col][1]) + _line(x, 94, x, 410, LINE, 2, True)
    msgs = [(130, 440, 120, 'RS → ff02::2', T('"Any routers here?"', '"Há roteadores aqui?"', '"¿Hay routers aquí?"')),
            (440, 130, 165, 'RA → ff02::1', T('prefix, gateway (fe80::1), M/O/A flags', 'prefixo, gateway (fe80::1), flags M/O/A', 'prefijo, puerta de enlace (fe80::1), flags M/O/A')),
            (130, 130, 220, T('DAD: NS from ::', 'DAD: NS de ::', 'DAD: NS desde ::'), T('"Is my new address in use?"', '"Meu novo endereço já está em uso?"', '"¿Mi nueva dirección ya está en uso?"')),
            (130, 750, 280, 'NS → ff02::1:ffXX:XXXX', T('"Who has B? Send your MAC" (like an ARP request)', '"Quem tem B? Mande seu MAC" (como requisição ARP)', '"¿Quién tiene B? Envía tu MAC" (como solicitud ARP)')),
            (750, 130, 340, 'NA (unicast)', T('"That\'s me, here\'s my MAC" (like an ARP reply)', '"Sou eu, eis meu MAC" (como resposta ARP)', '"Soy yo, esta es mi MAC" (como respuesta ARP)'))]
    for x1, x2, y, lab, d in msgs:
        if x1 == x2:
            b += f"<path d='M{x1} {y} h60 v24 h-56' fill='none' stroke='{MUTED}' stroke-width='2.2' marker-end='url(#ar)'/>" + text(x1 + 70, y + 8, lab if isinstance(lab, str) else lab[L], 12, 800, INK, anchor='start', mono=True) + text(x1 + 70, y + 26, d[L], 11, 600, MUTED, anchor='start')
        else:
            b += arrow(x1 + (6 if x2 > x1 else -6), y, x2 - (6 if x2 > x1 else -6), y)
            mx = (x1 + x2) / 2
            b += text(mx, y - 8, lab if isinstance(lab, str) else lab[L], 12, 800, INK, mono=True) + text(mx, y + 18, d[L], 11, 600, MUTED)
    return svg(W, H, b, title)


def v2_ch06_subnet(L):
    title = T('Subnetting a /48 into /64s', 'Dividindo um /48 em /64', 'Dividir un /48 en /64')[L]
    W, H = 880, 380; b = text(W / 2, 30, title, 19, 700)
    parts = [('2001:0db8:abcd', 330, T('site prefix /48 (from provider)', 'prefixo do site /48 (do provedor)', 'prefijo del sitio /48 (del proveedor)'), 'blue'), ('0010', 110, T('subnet (16 bits)', 'sub-rede (16 bits)', 'subred (16 bits)'), 'amber'), ('0000:0000:0000:0001', 360, T('interface ID (64 bits)', 'ID de interface (64 bits)', 'ID de interfaz (64 bits)'), 'teal')]
    x = 40
    for t, w, lab, col in parts:
        b += box(x, 70, w, 50, col, 5) + text(x + w / 2, 102, t, 16, 800, C[col][1], mono=True) + text(x + w / 2, 142, lab[L], 12, 700, INK); x += w + 10
    rows = [(':0000::/64', T('first subnet', 'primeira sub-rede', 'primera subred')), (':0010::/64', 'VLAN 10'), (':0020::/64', 'VLAN 20'), (':ffff::/64', T('last of 65,536', 'última de 65.536', 'última de 65 536'))]
    for i, (s, d) in enumerate(rows):
        y = 180 + i * 34
        b += text(260, y, '2001:db8:abcd' + s, 14, 700, INK, anchor='start', mono=True) + text(560, y, d if isinstance(d, str) else d[L], 13, 600, MUTED, anchor='start')
    b += text(W / 2, 340, T('Nibble boundaries: /52 = 16 blocks · /56 = 256 blocks · /60 = 4,096 blocks of a /48', 'Fronteiras de nibble: /52 = 16 blocos · /56 = 256 blocos · /60 = 4.096 blocos de um /48', 'Límites de nibble: /52 = 16 bloques · /56 = 256 bloques · /60 = 4096 bloques de un /48')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch06-notation': v2_ch06_notation, 'v2-ch06-types': v2_ch06_types, 'v2-ch06-eui64': v2_ch06_eui64, 'v2-ch06-ndp': v2_ch06_ndp, 'v2-ch06-subnet': v2_ch06_subnet})


# ---------------------------------------------------------------- Volume 2, Chapter 7 figures
def v2_ch07_dora(L):
    title = T('DHCP: Discover, Offer, Request, Acknowledge', 'DHCP: Discover, Offer, Request, Acknowledge', 'DHCP: Discover, Offer, Request, Acknowledge')[L]
    W, H = 880, 470; b = text(W / 2, 30, title, 19, 700)
    b += box(90, 54, 180, 48, 'blue', 8) + text(180, 76, T('Client', 'Cliente', 'Cliente')[L], 14, 800, C['blue'][1]) + text(180, 94, 'UDP 68', 11, 700, INK, mono=True)
    b += box(610, 54, 180, 48, 'teal', 8) + text(700, 76, T('DHCP server', 'Servidor DHCP', 'Servidor DHCP')[L], 14, 800, C['teal'][1]) + text(700, 94, 'UDP 67', 11, 700, INK, mono=True)
    b += _line(180, 102, 180, 400, LINE, 2, True) + _line(700, 102, 700, 400, LINE, 2, True)
    msgs = [(True, 'DISCOVER', '0.0.0.0 → 255.255.255.255', T('"I need an address" (broadcast)', '"Preciso de um endereço" (broadcast)', '"Necesito una dirección" (broadcast)')),
            (False, 'OFFER', '→ 192.168.10.57', T('"You can have .57, mask, gateway, DNS, 8 days"', '"Pode usar o .57, máscara, gateway, DNS, 8 dias"', '"Puedes usar la .57, máscara, puerta de enlace, DNS, 8 días"')),
            (True, 'REQUEST', '0.0.0.0 → 255.255.255.255', T('"I accept the offer from this server" (broadcast)', '"Aceito a oferta deste servidor" (broadcast)', '"Acepto la oferta de este servidor" (broadcast)')),
            (False, 'ACK', '→ 192.168.10.57', T('"Confirmed: the lease starts now"', '"Confirmado: a concessão começa agora"', '"Confirmado: la concesión empieza ahora"'))]
    for i, (up, name, _addr, d) in enumerate(msgs):
        y = 150 + i * 66
        b += arrow(186, y, 694, y) if up else arrow(694, y, 186, y)
        b += text(440, y - 10, name, 14, 800, INK) + text(440, y + 20, d[L], 11, 600, MUTED)
        b += text(30, y + 4, f'{i + 1}', 18, 800, C['amber'][1], anchor='start')
    b += text(W / 2, 430, T('Offer and ACK may be broadcast or unicast, depending on the client\'s broadcast flag.', 'O Offer e o ACK podem ser broadcast ou unicast, conforme o flag de broadcast do cliente.', 'El Offer y el ACK pueden ser broadcast o unicast, según el flag de broadcast del cliente.')[L], 12, 700, MUTED)
    b += text(W / 2, 452, T('Remember DORA, and the ports: server 67, client 68.', 'Lembre DORA e as portas: servidor 67, cliente 68.', 'Recuerda DORA y los puertos: servidor 67, cliente 68.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch07_relay(L):
    title = T('DHCP relay: ip helper-address', 'Relay DHCP: ip helper-address', 'Relay DHCP: ip helper-address')[L]
    W, H = 880, 380; b = text(W / 2, 30, title, 19, 700)
    b += _node(100, 150, T('PC', 'PC', 'PC')[L], 'blue', 90, 44, 14)
    b += box(330, 118, 220, 64, 'rose', 8) + text(440, 144, T('Router (relay agent)', 'Roteador (agente relay)', 'Router (agente relay)')[L], 13, 800, C['rose'][1]) + text(440, 166, 'Gi0/0/1 10.1.20.1', 11, 700, INK, mono=True)
    b += _node(780, 150, T('DHCP server', 'Servidor DHCP', 'Servidor DHCP')[L], 'teal', 150, 44, 13)
    b += text(780, 192, '10.1.99.10', 12, 700, INK, mono=True)
    b += arrow(148, 140, 326, 140) + text(237, 128, T('broadcast', 'broadcast', 'broadcast')[L], 11, 700, MUTED)
    b += arrow(554, 140, 702, 140) + text(628, 128, T('unicast', 'unicast', 'unicast')[L], 11, 700, MUTED)
    b += arrow(702, 162, 554, 162, True) + arrow(326, 162, 148, 162, True)
    b += text(237, 186, T('VLAN 20: 10.1.20.0/24', 'VLAN 20: 10.1.20.0/24', 'VLAN 20: 10.1.20.0/24')[L], 11, 600, MUTED)
    b += box(150, 230, 580, 110, 'slate', 8, 1.2)
    b += text(170, 258, 'interface gigabitethernet0/0/1', 13, 700, INK, anchor='start', mono=True)
    b += text(190, 280, 'ip address 10.1.20.1 255.255.255.0', 13, 700, INK, anchor='start', mono=True)
    b += text(190, 302, 'ip helper-address 10.1.99.10', 13, 800, C['rose'][1], anchor='start', mono=True)
    b += text(170, 328, T('The relay fills in giaddr = 10.1.20.1, so the server picks the 10.1.20.0/24 scope.', 'O relay preenche giaddr = 10.1.20.1, e o servidor escolhe o escopo 10.1.20.0/24.', 'El relay completa giaddr = 10.1.20.1 y el servidor elige el ámbito 10.1.20.0/24.')[L], 12, 600, MUTED, anchor='start')
    return svg(W, H, b, title)


def v2_ch07_lease(L):
    title = T('A DHCP lease and its timers', 'Uma concessão DHCP e seus temporizadores', 'Una concesión DHCP y sus temporizadores')[L]
    W, H = 880, 300; b = text(W / 2, 30, title, 19, 700)
    x0, x1 = 60, 820; y = 120
    seg = [(0, .5, 'green', T('Bound: use the address', 'Vinculado: usa o endereço', 'Vinculado: usa la dirección')),
           (.5, .875, 'amber', T('Renewing: unicast REQUEST to the same server', 'Renovando: REQUEST unicast ao mesmo servidor', 'Renovando: REQUEST unicast al mismo servidor')),
           (.875, 1, 'rose', T('Rebinding: broadcast', 'Revinculando: broadcast', 'Revinculando: broadcast'))]
    for a, z, col, lab in seg:
        xa, xz = x0 + (x1 - x0) * a, x0 + (x1 - x0) * z
        b += box(xa, y, xz - xa, 40, col, 4)
        b += text((xa + xz) / 2, y + 66, lab[L], 12, 700, C[col][1], wrapn=26 if z - a < .2 else 40)
    for f, lab in [(0, T('lease start', 'início', 'inicio')), (.5, 'T1 = 50%'), (.875, 'T2 = 87.5%'), (1, T('expiry', 'expira', 'vence'))]:
        xx = x0 + (x1 - x0) * f
        b += _line(xx, y - 14, xx, y + 40, INK, 2) + text(xx, y - 22, lab if isinstance(lab, str) else lab[L], 12, 800, INK)
    b += text(W / 2, 250, T('Example: 8-day lease → renew after 4 days, rebind after 7 days. At expiry with no answer, the client stops using the address.', 'Exemplo: concessão de 8 dias → renova após 4 dias, revincula após 7 dias. Ao expirar sem resposta, o cliente deixa de usar o endereço.', 'Ejemplo: concesión de 8 días → renueva a los 4 días, revincula a los 7. Si vence sin respuesta, el cliente deja de usar la dirección.')[L], 12, 600, MUTED, wrapn=110)
    return svg(W, H, b, title)


def v2_ch07_dns(L):
    title = T('Resolving www.example.com', 'Resolvendo www.example.com', 'Resolver www.example.com')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += _node(100, 250, T('Client', 'Cliente', 'Cliente')[L], 'blue', 120, 48, 14)
    b += box(290, 70, 170, 320, 'violet', 10) + text(375, 220, T('Recursive', 'Resolvedor', 'Resolutor')[L], 14, 800, C['violet'][1]) + text(375, 240, T('resolver', 'recursivo', 'recursivo')[L], 14, 800, C['violet'][1]) + text(375, 266, T('(caches answers)', '(guarda em cache)', '(guarda en caché)')[L], 11, 600, INK)
    servers = [(120, T('Root server (.)', 'Servidor raiz (.)', 'Servidor raíz (.)'), T('"Ask the .com servers"', '"Pergunte aos servidores .com"', '"Pregunta a los servidores .com"')),
               (230, T('.com TLD server', 'Servidor TLD .com', 'Servidor TLD .com'), T('"Ask example.com\'s name servers"', '"Pergunte aos servidores de example.com"', '"Pregunta a los servidores de example.com"')),
               (340, T('Authoritative for example.com', 'Autoritativo de example.com', 'Autoritativo de example.com'), T('"www = 203.0.113.80, TTL 3600"', '"www = 203.0.113.80, TTL 3600"', '"www = 203.0.113.80, TTL 3600"'))]
    for i, (y, n, d) in enumerate(servers):
        b += box(600, y - 36, 250, 72, 'teal', 8) + text(725, y - 10, n[L], 12, 800, C['teal'][1]) + text(725, y + 14, d[L], 10, 600, INK, wrapn=40)
        b += arrow(464, y - 12, 596, y - 12) + arrow(596, y + 12, 464, y + 12, True)
        b += text(530, y - 20, str(2 * i + 2), 12, 800, C['amber'][1]) + text(530, y + 30, str(2 * i + 3), 12, 800, C['amber'][1])
    b += arrow(162, 238, 286, 238) + arrow(286, 262, 162, 262, True)
    b += text(224, 228, '1', 12, 800, C['amber'][1]) + text(224, 282, '8', 12, 800, C['amber'][1])
    b += text(224, 310, T('recursive query', 'consulta recursiva', 'consulta recursiva')[L], 11, 700, MUTED)
    b += text(530, 410, T('iterative queries', 'consultas iterativas', 'consultas iterativas')[L], 11, 700, MUTED)
    b += text(W / 2, 432, T('Next time, the resolver answers from its cache until the TTL runs out.', 'Na próxima vez, o resolvedor responde do cache até o TTL acabar.', 'La próxima vez, el resolutor responde desde su caché hasta que vence el TTL.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch07_ntp(L):
    title = T('NTP strata', 'Estratos do NTP', 'Estratos de NTP')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    rows = [(0, 'amber', [T('GPS / atomic clock', 'GPS / relógio atômico', 'GPS / reloj atómico')], T('reference clock, not on the network', 'relógio de referência, fora da rede', 'reloj de referencia, fuera de la red')),
            (1, 'rose', [T('Stratum 1 server', 'Servidor estrato 1', 'Servidor estrato 1')], T('directly attached to stratum 0', 'ligado diretamente ao estrato 0', 'conectado directamente al estrato 0')),
            (2, 'violet', [T('Core router', 'Roteador de núcleo', 'Router de núcleo'), T('Domain controller', 'Controlador de domínio', 'Controlador de dominio')], T('your internal time sources', 'suas fontes internas de hora', 'tus fuentes internas de hora')),
            (3, 'blue', [T('Switches', 'Switches', 'Switches'), T('Servers', 'Servidores', 'Servidores'), T('PCs', 'PCs', 'PC')], T('clients of stratum 2', 'clientes do estrato 2', 'clientes del estrato 2'))]
    for i, (s, col, nodes, d) in enumerate(rows):
        y = 80 + i * 80; n = len(nodes)
        b += text(40, y + 6, f'{T("Stratum", "Estrato", "Estrato")[L]} {s}', 13, 800, INK, anchor='start')
        xs = [400 + (j - (n - 1) / 2) * 160 for j in range(n)]
        for x, nd in zip(xs, nodes):
            b += _node(x, y, nd[L], col, 150, 40, 12)
        if i:
            px = [400 + (j - (len(rows[i - 1][2]) - 1) / 2) * 160 for j in range(len(rows[i - 1][2]))]
            for x in xs:
                p = min(px, key=lambda q: abs(q - x)); b += arrow(p, y - 60, x, y - 22)
        b += text(650, y + 5, d[L], 12, 600, MUTED, anchor='start', wrapn=30)
    b += text(W / 2, 390, T('Stratum = hops from the reference clock (16 = unsynchronized).', 'Estrato = saltos desde o relógio de referência (16 = não sincronizado).', 'Estrato = saltos desde el reloj de referencia (16 = no sincronizado).')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch07-dora': v2_ch07_dora, 'v2-ch07-relay': v2_ch07_relay, 'v2-ch07-lease': v2_ch07_lease, 'v2-ch07-dns': v2_ch07_dns, 'v2-ch07-ntp': v2_ch07_ntp})


# ---------------------------------------------------------------- Volume 2, Chapter 8 figures
def v2_ch08_vlans(L):
    title = T('One switch, three VLANs, three broadcast domains', 'Um switch, três VLANs, três domínios de broadcast', 'Un switch, tres VLAN, tres dominios de broadcast')[L]
    W, H = 880, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(140, 190, 600, 60, 'slate', 10) + text(440, 226, T('Switch', 'Switch', 'Switch')[L], 15, 800, INK)
    vl = [('blue', 'VLAN 10', T('Staff', 'Funcionários', 'Personal'), [180, 250, 320]), ('amber', 'VLAN 20', T('Guests', 'Visitantes', 'Invitados'), [400, 470]), ('teal', 'VLAN 30', T('Printers', 'Impressoras', 'Impresoras'), [560, 630, 700])]
    for col, v, n, xs in vl:
        for x in xs:
            b += _line(x, 190, x, 120, C[col][1], 2.4) + _node(x, 100, 'PC' if col != 'teal' else T('Printer', 'Impr.', 'Impr.')[L], col, 54, 34, 11) + box(x - 9, 184, 18, 12, col, 2, 1.5)
        x0, x1 = xs[0] - 36, xs[-1] + 36
        b += f"<rect x='{x0}' y='62' width='{x1 - x0}' height='68' rx='10' fill='none' stroke='{C[col][1]}' stroke-width='1.8' stroke-dasharray='6 5'/>"
        b += text((x0 + x1) / 2, 284, v, 14, 800, C[col][1]) + text((x0 + x1) / 2, 304, n[L], 12, 700, INK)
    b += text(W / 2, 352, T('A broadcast from a VLAN 10 PC reaches only VLAN 10 ports.', 'Um broadcast de um PC da VLAN 10 só chega às portas da VLAN 10.', 'Un broadcast de una PC de la VLAN 10 solo llega a los puertos de la VLAN 10.')[L], 13, 700, MUTED)
    b += text(W / 2, 376, T('Traffic between VLANs must go through a router or a layer 3 switch.', 'O tráfego entre VLANs precisa passar por um roteador ou switch de camada 3.', 'El tráfico entre VLAN debe pasar por un router o un switch de capa 3.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch08_dot1q(L):
    title = T('The 802.1Q tag inside an Ethernet frame', 'A etiqueta 802.1Q dentro de um quadro Ethernet', 'La etiqueta 802.1Q dentro de una trama Ethernet')[L]
    W, H = 880, 340; b = text(W / 2, 30, title, 19, 700)
    parts = [(T('Destination MAC', 'MAC de destino', 'MAC de destino'), 6, 'slate', 120), (T('Source MAC', 'MAC de origem', 'MAC de origen'), 6, 'slate', 120), ('802.1Q', 4, 'amber', 110), ('Type', 2, 'slate', 70), (T('Data', 'Dados', 'Datos'), '46–1500', 'blue', 240), ('FCS', 4, 'rose', 70)]
    x = 50
    for n, by, col, w in parts:
        b += box(x, 70, w, 54, col, 4) + text(x + w / 2, 96, n if isinstance(n, str) else n[L], 13, 800, C[col][1]) + text(x + w / 2, 114, f'{by} B', 11, 600, INK); x += w + 4
    tx = 50 + 120 + 4 + 120 + 4
    b += _line(tx, 124, 160, 190, C['amber'][1], 1.5, True) + _line(tx + 110, 124, 740, 190, C['amber'][1], 1.5, True)
    fields = [('TPID 0x8100', '16 bits', T('"this frame is tagged"', '"este quadro tem etiqueta"', '"esta trama tiene etiqueta"'), 220), ('PCP', '3 bits', T('priority (CoS 0–7)', 'prioridade (CoS 0–7)', 'prioridad (CoS 0–7)'), 130), ('DEI', '1 bit', T('drop eligible', 'pode descartar', 'descartable'), 90), ('VLAN ID', '12 bits', T('1–4094', '1–4094', '1–4094'), 140)]
    x = 160
    for n, bits, d, w in fields:
        b += box(x, 190, w, 54, 'amber', 4, 1.5) + text(x + w / 2, 214, n, 13, 800, C['amber'][1]) + text(x + w / 2, 232, bits, 11, 600, INK) + text(x + w / 2, 266, d[L], 11, 600, MUTED); x += w + 4
    b += text(W / 2, 310, T('The switch inserts the tag on a trunk and recalculates the FCS. Access ports send untagged frames.', 'O switch insere a etiqueta no tronco e recalcula o FCS. Portas de acesso enviam quadros sem etiqueta.', 'El switch inserta la etiqueta en el troncal y recalcula el FCS. Los puertos de acceso envían tramas sin etiqueta.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch08_trunk(L):
    title = T('A trunk carries many VLANs over one link', 'Um tronco leva várias VLANs num só enlace', 'Un troncal lleva varias VLAN por un solo enlace')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    for x, n in [(170, 'SW1'), (710, 'SW2')]:
        b += box(x - 100, 170, 200, 56, 'slate', 10) + text(x, 204, n, 15, 800, INK)
        for i, col in enumerate(['blue', 'amber', 'teal']):
            px = x - 60 + i * 60
            b += _line(px, 170, px, 118, C[col][1], 2.4) + _node(px, 100, 'PC', col, 46, 32, 11)
    for i, (col, v) in enumerate([('blue', 'VLAN 10'), ('amber', 'VLAN 20'), ('teal', 'VLAN 30')]):
        y = 186 + i * 12
        b += _line(270, y, 610, y, C[col][1], 3.2)
    b += text(440, 166, T('Trunk (802.1Q): allowed VLANs 10, 20, 30', 'Tronco (802.1Q): VLANs permitidas 10, 20, 30', 'Troncal (802.1Q): VLAN permitidas 10, 20, 30')[L], 12, 800, INK)
    b += text(440, 236, 'Gi1/0/24  ⟷  Gi1/0/24', 11, 700, MUTED, mono=True)
    b += box(150, 280, 580, 90, 'amber', 8, 1.2)
    b += text(440, 306, T('Native VLAN (default 1): frames cross the trunk untagged.', 'VLAN nativa (padrão 1): os quadros cruzam o tronco sem etiqueta.', 'VLAN nativa (por defecto 1): las tramas cruzan el troncal sin etiqueta.')[L], 12, 800, C['amber'][1])
    b += text(440, 330, T('It must match on both ends. Best practice: an unused VLAN (for example 999).', 'Precisa ser igual nas duas pontas. Boa prática: uma VLAN sem uso (por exemplo, 999).', 'Debe coincidir en ambos extremos. Buena práctica: una VLAN sin uso (por ejemplo, 999).')[L], 12, 600, INK)
    b += text(440, 352, T('All other VLANs are tagged with their VLAN ID.', 'Todas as outras VLANs levam etiqueta com seu ID.', 'Todas las demás VLAN llevan etiqueta con su ID.')[L], 12, 600, INK)
    return svg(W, H, b, title)


def v2_ch08_roas(L):
    title = T('Router-on-a-stick: subinterfaces on one trunk', 'Router-on-a-stick: subinterfaces num só tronco', 'Router-on-a-stick: subinterfaces en un solo troncal')[L]
    W, H = 880, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(300, 60, 280, 104, 'rose', 10) + text(440, 84, 'R1  Gi0/0/0', 14, 800, C['rose'][1])
    subs = [('.10', '10.1.10.1/24', 'blue'), ('.20', '10.1.20.1/24', 'amber'), ('.30', '10.1.30.1/24', 'teal')]
    for i, (s, ip, col) in enumerate(subs):
        b += box(316 + i * 88, 98, 80, 52, col, 6, 1.5) + text(356 + i * 88, 118, s, 13, 800, C[col][1], mono=True) + text(356 + i * 88, 138, ip.split('/')[0].replace('10.1.', '…'), 10, 700, INK, mono=True)
    b += _line(440, 164, 440, 236, INK, 3) + text(452, 206, T('trunk (802.1Q)', 'tronco (802.1Q)', 'troncal (802.1Q)')[L], 12, 700, MUTED, anchor='start')
    b += box(240, 236, 400, 54, 'slate', 10) + text(440, 268, 'SW1', 15, 800, INK)
    for i, (col, v) in enumerate([('blue', 'VLAN 10'), ('amber', 'VLAN 20'), ('teal', 'VLAN 30')]):
        x = 300 + i * 140
        b += _line(x, 290, x, 330, C[col][1], 2.4) + _node(x, 350, 'PC', col, 54, 34, 12) + text(x, 390, v, 12, 800, C[col][1])
    b += box(650, 60, 210, 120, 'slate', 8, 1.2)
    lines = ['interface g0/0/0.10', ' encapsulation dot1q 10', ' ip address 10.1.10.1', '   255.255.255.0']
    for i, s in enumerate(lines): b += text(664, 86 + i * 22, s, 11, 700, INK, anchor='start', mono=True)
    b += text(W / 2, 420, T('Each subinterface is the default gateway for its VLAN; all routed traffic shares the one link.', 'Cada subinterface é o gateway padrão da sua VLAN; todo o tráfego roteado divide o mesmo enlace.', 'Cada subinterfaz es la puerta de enlace de su VLAN; todo el tráfico enrutado comparte el mismo enlace.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch08_l3(L):
    title = T('Inter-VLAN routing on a layer 3 switch', 'Roteamento entre VLANs num switch de camada 3', 'Enrutamiento entre VLAN en un switch de capa 3')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += _node(440, 80, T('Firewall / internet', 'Firewall / internet', 'Firewall / internet')[L], 'rose', 200, 40, 13)
    b += _line(440, 100, 440, 150, INK, 3) + text(452, 128, T('routed port: no switchport, 10.1.255.1/30', 'porta roteada: no switchport, 10.1.255.1/30', 'puerto enrutado: no switchport, 10.1.255.1/30')[L], 11, 700, MUTED, anchor='start')
    b += box(170, 150, 540, 120, 'violet', 12) + text(440, 174, T('Core switch (ip routing)', 'Switch de núcleo (ip routing)', 'Switch de núcleo (ip routing)')[L], 14, 800, C['violet'][1])
    for i, (col, v, ip) in enumerate([('blue', 'SVI Vlan10', '10.1.10.1'), ('amber', 'SVI Vlan20', '10.1.20.1'), ('teal', 'SVI Vlan30', '10.1.30.1')]):
        x = 260 + i * 180
        b += box(x - 75, 190, 150, 56, col, 6, 1.5) + text(x, 212, v, 12, 800, C[col][1]) + text(x, 232, ip, 11, 700, INK, mono=True)
    for i, (col, v) in enumerate([('blue', 'VLAN 10'), ('amber', 'VLAN 20'), ('teal', 'VLAN 30')]):
        x = 260 + i * 180
        b += _line(x, 270, x, 320, C[col][1], 2.4) + _node(x, 340, T('access switch', 'switch de acesso', 'switch de acceso')[L], 'slate', 130, 34, 11) + text(x, 380, v, 12, 800, C[col][1])
    b += text(W / 2, 420, T('Routing happens in hardware inside the switch: fast, with no single trunk to a router as a bottleneck.', 'O roteamento acontece em hardware dentro do switch: rápido, sem um tronco único até um roteador como gargalo.', 'El enrutamiento ocurre en hardware dentro del switch: rápido, sin un único troncal hacia un router como cuello de botella.')[L], 12, 700, MUTED, wrapn=110)
    return svg(W, H, b, title)


FIGS.update({'v2-ch08-vlans': v2_ch08_vlans, 'v2-ch08-dot1q': v2_ch08_dot1q, 'v2-ch08-trunk': v2_ch08_trunk, 'v2-ch08-roas': v2_ch08_roas, 'v2-ch08-l3': v2_ch08_l3})


# ---------------------------------------------------------------- Volume 2, Chapter 9 figures
def v2_ch09_loop(L):
    title = T('Why a layer 2 loop melts the network', 'Por que um loop de camada 2 derruba a rede', 'Por qué un bucle de capa 2 colapsa la red')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(120, 150, 160, 60, 'slate', 10) + text(200, 186, 'SW1', 15, 800, INK)
    b += box(600, 150, 160, 60, 'slate', 10) + text(680, 186, 'SW2', 15, 800, INK)
    b += _line(280, 165, 600, 165, INK, 3) + _line(280, 195, 600, 195, INK, 3)
    b += arrow(300, 152, 580, 152) + arrow(580, 208, 300, 208)
    b += text(440, 140, T('broadcast copy 1 →', 'cópia 1 do broadcast →', 'copia 1 del broadcast →')[L], 12, 800, C['rose'][1])
    b += text(440, 230, T('← copy 2, then 3, 4, 5…', '← cópia 2, depois 3, 4, 5…', '← copia 2, luego 3, 4, 5…')[L], 12, 800, C['rose'][1])
    b += _node(200, 80, 'PC A', 'blue', 90, 34, 12) + _line(200, 97, 200, 150, C['blue'][1], 2.2)
    b += _node(680, 80, 'PC B', 'blue', 90, 34, 12) + _line(680, 97, 680, 150, C['blue'][1], 2.2)
    items = [(T('Broadcast storm', 'Tempestade de broadcast', 'Tormenta de broadcast'), T('frames loop forever: no TTL at layer 2', 'quadros circulam para sempre: não há TTL na camada 2', 'las tramas giran para siempre: no hay TTL en capa 2')),
             (T('MAC table instability', 'Instabilidade da tabela MAC', 'Inestabilidad de la tabla MAC'), T('PC A\'s MAC flaps between ports', 'o MAC do PC A alterna entre portas', 'la MAC de la PC A salta entre puertos')),
             (T('Duplicate frames', 'Quadros duplicados', 'Tramas duplicadas'), T('PC B receives the same frame many times', 'o PC B recebe o mesmo quadro várias vezes', 'la PC B recibe la misma trama muchas veces'))]
    for i, (h, d) in enumerate(items):
        x = 60 + i * 260
        b += box(x, 270, 240, 90, 'rose', 8, 1.5) + text(x + 120, 298, h[L], 13, 800, C['rose'][1]) + text(x + 120, 322, d[L], 11, 600, INK, wrapn=34)
    return svg(W, H, b, title)


def v2_ch09_election(L):
    title = T('Spanning tree election: root, root ports and the blocked port', 'Eleição do spanning tree: raiz, portas raiz e a porta bloqueada', 'Elección de spanning tree: raíz, puertos raíz y el puerto bloqueado')[L]
    W, H = 880, 500; b = text(W / 2, 30, title, 19, 700)
    pos = {'SW1': (440, 110), 'SW2': (200, 360), 'SW3': (680, 360)}
    info = {'SW1': ('32769', '0019.aaaa.0001', 'amber'), 'SW2': ('32769', '0019.aaaa.0002', 'slate'), 'SW3': ('32769', '0019.aaaa.0003', 'slate')}
    b += _line(440, 145, 200, 325, INK, 3) + _line(440, 145, 680, 325, INK, 3) + _line(285, 360, 595, 360, INK, 3)
    for n, (x, y) in pos.items():
        p, m, col = info[n]
        b += box(x - 85, y - 35, 170, 70, col, 10) + text(x, y - 10, n + (T(' (root)', ' (raiz)', ' (raíz)')[L] if n == 'SW1' else ''), 14, 800, C[col][1]) + text(x, y + 10, f'{p} · {m}', 10, 700, INK, mono=True)
    def tag(x, y, s, col):
        return box(x - 26, y - 13, 52, 24, col, 12, 1.5) + text(x, y + 4, s, 11, 800, C[col][1])
    b += tag(390, 178, 'DP', 'green') + tag(490, 178, 'DP', 'green')
    b += tag(250, 300, 'RP', 'blue') + tag(630, 300, 'RP', 'blue')
    b += tag(320, 340, 'DP', 'green') + tag(560, 340, 'ALT', 'rose')
    b += text(560, 380, 'X', 22, 900, C['rose'][1])
    b += text(300, 230, T('cost 4', 'custo 4', 'costo 4')[L], 11, 700, MUTED) + text(580, 230, T('cost 4', 'custo 4', 'costo 4')[L], 11, 700, MUTED) + text(440, 350, T('cost 4', 'custo 4', 'costo 4')[L], 11, 700, MUTED)
    notes = [T('1. Root: lowest bridge ID → SW1 (same priority, lowest MAC).', '1. Raiz: menor bridge ID → SW1 (mesma prioridade, menor MAC).', '1. Raíz: menor bridge ID → SW1 (misma prioridad, menor MAC).'),
             T('2. Root ports: SW2 and SW3 each reach the root directly (cost 4).', '2. Portas raiz: SW2 e SW3 chegam direto à raiz (custo 4).', '2. Puertos raíz: SW2 y SW3 llegan directo a la raíz (costo 4).'),
             T('3. SW2–SW3 link: equal cost 4, so the lower bridge ID (SW2) is designated; SW3 blocks.', '3. Enlace SW2–SW3: custo igual 4, então o menor bridge ID (SW2) é designado; SW3 bloqueia.', '3. Enlace SW2–SW3: costo igual 4, así que el menor bridge ID (SW2) es designado; SW3 bloquea.')]
    for i, s in enumerate(notes): b += text(60, 430 + i * 22, s[L], 12, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v2_ch09_states(L):
    title = T('From blocking to forwarding: 802.1D compared with RSTP', 'Do bloqueio ao encaminhamento: 802.1D comparado com o RSTP', 'Del bloqueo al reenvío: 802.1D comparado con RSTP')[L]
    W, H = 880, 330; b = text(W / 2, 30, title, 19, 700)
    b += text(40, 92, '802.1D', 14, 800, INK, anchor='start')
    st = [(T('Blocking', 'Bloqueio', 'Bloqueo'), 'rose', 200, T('up to 20 s (max age)', 'até 20 s (max age)', 'hasta 20 s (max age)')), (T('Listening', 'Escuta', 'Escucha'), 'amber', 150, '15 s'), (T('Learning', 'Aprendizado', 'Aprendizaje'), 'violet', 150, '15 s'), (T('Forwarding', 'Encaminhamento', 'Reenvío'), 'green', 160, '')]
    x = 140
    for n, col, w, t in st:
        b += box(x, 66, w, 44, col, 6) + text(x + w / 2, 93, n[L], 13, 800, C[col][1])
        if t: b += text(x + w / 2, 130, t if isinstance(t, str) else t[L], 11, 700, MUTED)
        x += w + 6
    b += text(W / 2, 156, T('30 to 50 seconds before a port forwards after a change', '30 a 50 segundos até uma porta encaminhar depois de uma mudança', '30 a 50 segundos hasta que un puerto reenvía tras un cambio')[L], 12, 800, C['rose'][1])
    b += text(40, 212, 'RSTP', 14, 800, INK, anchor='start')
    st2 = [(T('Discarding', 'Descarte', 'Descarte'), 'rose', 260), (T('Learning', 'Aprendizado', 'Aprendizaje'), 'violet', 180), (T('Forwarding', 'Encaminhamento', 'Reenvío'), 'green', 220)]
    x = 140
    for n, col, w in st2:
        b += box(x, 186, w, 44, col, 6) + text(x + w / 2, 213, n[L], 13, 800, C[col][1]); x += w + 6
    b += text(W / 2, 262, T('Proposal/agreement handshake on point-to-point links: usually under a second', 'Handshake de proposta/acordo em enlaces ponto a ponto: normalmente menos de um segundo', 'Intercambio de propuesta/acuerdo en enlaces punto a punto: normalmente menos de un segundo')[L], 12, 800, C['green'][1])
    b += text(W / 2, 300, T('Edge (PortFast) ports go straight to forwarding.', 'Portas de borda (PortFast) vão direto para o encaminhamento.', 'Los puertos de borde (PortFast) pasan directo al reenvío.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch09_guards(L):
    title = T('Where the spanning tree protections go', 'Onde ficam as proteções do spanning tree', 'Dónde van las protecciones de spanning tree')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(170, 60, 200, 54, 'amber', 10) + text(270, 92, T('DIST1 (root primary)', 'DIST1 (raiz primária)', 'DIST1 (raíz primaria)')[L], 13, 800, C['amber'][1])
    b += box(510, 60, 200, 54, 'slate', 10) + text(610, 92, T('DIST2 (root secondary)', 'DIST2 (raiz secundária)', 'DIST2 (raíz secundaria)')[L], 13, 800, INK)
    b += _line(370, 87, 510, 87, INK, 3)
    for x in (200, 440, 680):
        b += box(x - 70, 200, 140, 46, 'slate', 8) + text(x, 228, T('Access', 'Acesso', 'Acceso')[L], 12, 800, INK)
        b += _line(270, 114, x, 200, LINE, 2.2) + _line(610, 114, x, 200, LINE, 2.2)
        for dx in (-40, 0, 40):
            b += _line(x + dx, 246, x + dx, 300, C['blue'][1], 2) + _node(x + dx, 314, 'PC', 'blue', 34, 26, 10)
    b += box(250, 150, 380, 30, 'violet', 6, 1.2) + text(440, 170, T('Root guard on distribution downlinks', 'Root guard nos enlaces descendentes da distribuição', 'Root guard en los enlaces descendentes de distribución')[L], 12, 800, C['violet'][1])
    b += box(110, 344, 660, 52, 'green', 8, 1.2) + text(440, 366, T('PortFast + BPDU Guard on every access port', 'PortFast + BPDU Guard em toda porta de acesso', 'PortFast + BPDU Guard en cada puerto de acceso')[L], 13, 800, C['green'][1]) + text(440, 386, T('A BPDU from a user port (a rogue switch) err-disables it.', 'Um BPDU vindo de porta de usuário (switch não autorizado) a coloca em err-disabled.', 'Un BPDU desde un puerto de usuario (switch no autorizado) lo pone en err-disabled.')[L], 11, 600, INK)
    b += text(W / 2, 424, T('Loop guard (or UDLD) on links between switches protects against one-way links.', 'Loop guard (ou UDLD) nos enlaces entre switches protege contra enlaces unidirecionais.', 'Loop guard (o UDLD) en los enlaces entre switches protege contra enlaces unidireccionales.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch09_etherchannel(L):
    title = T('EtherChannel: several links, one logical link', 'EtherChannel: vários enlaces, um enlace lógico', 'EtherChannel: varios enlaces, un enlace lógico')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(90, 130, 170, 120, 'slate', 10) + text(175, 196, 'SW1', 15, 800, INK)
    b += box(620, 130, 170, 120, 'slate', 10) + text(705, 196, 'SW2', 15, 800, INK)
    cols = ['blue', 'amber', 'teal', 'violet']
    for i in range(4):
        y = 150 + i * 26
        b += _line(260, y, 620, y, C[cols[i]][1], 3)
        b += text(252, y + 4, f'Gi1/0/{21 + i}', 10, 700, MUTED, anchor='end', mono=True)
    b += f"<ellipse cx='440' cy='189' rx='190' ry='62' fill='none' stroke='{C['amber'][1]}' stroke-width='2' stroke-dasharray='7 5'/>"
    b += text(440, 116, T('Port-channel 1 (LACP): 4 × 1 Gbps', 'Port-channel 1 (LACP): 4 × 1 Gbps', 'Port-channel 1 (LACP): 4 × 1 Gbps')[L], 13, 800, C['amber'][1])
    pts = [T('Spanning tree sees one link, so no port blocks.', 'O spanning tree vê um só enlace, então nenhuma porta bloqueia.', 'Spanning tree ve un solo enlace, así que ningún puerto se bloquea.'),
           T('A member fails: traffic moves to the others in milliseconds.', 'Um membro falha: o tráfego passa para os outros em milissegundos.', 'Falla un miembro: el tráfico pasa a los demás en milisegundos.'),
           T('Each flow is hashed onto one member (for example by source and destination IP).', 'Cada fluxo vai para um membro por hash (por exemplo, IP de origem e destino).', 'Cada flujo va a un miembro por hash (por ejemplo, IP de origen y destino).'),
           T('So one single transfer never goes faster than one member link.', 'Por isso uma única transferência nunca passa da velocidade de um membro.', 'Por eso una sola transferencia nunca supera la velocidad de un miembro.')]
    for i, s in enumerate(pts): b += text(90, 290 + i * 24, '• ' + s[L], 12, 700, INK, anchor='start')
    return svg(W, H, b, title)


FIGS.update({'v2-ch09-loop': v2_ch09_loop, 'v2-ch09-election': v2_ch09_election, 'v2-ch09-states': v2_ch09_states, 'v2-ch09-guards': v2_ch09_guards, 'v2-ch09-etherchannel': v2_ch09_etherchannel})


# ---------------------------------------------------------------- Volume 2, Chapter 10 figures
def v2_ch10_bands(L):
    title = T('Wi-Fi bands and channels', 'Bandas e canais de Wi-Fi', 'Bandas y canales de Wi-Fi')[L]
    W, H = 880, 470; b = text(W / 2, 30, title, 19, 700)
    b += text(40, 70, '2.4 GHz', 15, 800, INK, anchor='start') + text(140, 70, T('about 83 MHz wide: 11–13 channels 5 MHz apart, each ~20 MHz wide', 'cerca de 83 MHz: 11–13 canais a 5 MHz um do outro, cada um com ~20 MHz', 'unos 83 MHz: 11–13 canales separados 5 MHz, cada uno de ~20 MHz')[L], 12, 600, MUTED, anchor='start')
    x0, step = 80, 52
    for ch in range(1, 12):
        cx = x0 + (ch - 1) * step + 100
        good = ch in (1, 6, 11)
        col = C['blue'][1] if good else LINE
        b += f"<path d='M{cx - 100} 180 Q{cx} {90 if good else 110} {cx + 100} 180' fill='{C['blue'][0] if good else 'none'}' fill-opacity='0.55' stroke='{col}' stroke-width='{2.4 if good else 1.2}'/>"
        b += text(cx, 200, str(ch), 12, 800 if good else 500, C['blue'][1] if good else MUTED)
    b += text(W / 2, 224, T('Only 1, 6 and 11 don\'t overlap: use just those three.', 'Só 1, 6 e 11 não se sobrepõem: use apenas esses três.', 'Solo 1, 6 y 11 no se solapan: usa solo esos tres.')[L], 13, 800, C['blue'][1])
    b += text(40, 266, '5 GHz', 15, 800, INK, anchor='start')
    blocks = [('UNII-1', '36–48', 'teal', 120, ''), ('UNII-2', '52–64', 'amber', 120, 'DFS'), ('UNII-2e', '100–144', 'amber', 260, 'DFS'), ('UNII-3', '149–165', 'teal', 150, '')]
    x = 120
    for n, chs, col, w, dfs in blocks:
        b += box(x, 280, w, 50, col, 6) + text(x + w / 2, 300, n, 12, 800, C[col][1]) + text(x + w / 2, 318, chs + (' · ' + dfs if dfs else ''), 11, 700, INK); x += w + 8
    b += text(W / 2, 352, T('About 25 non-overlapping 20 MHz channels; DFS channels must move away from radar.', 'Cerca de 25 canais de 20 MHz sem sobreposição; os canais DFS precisam sair quando há radar.', 'Unos 25 canales de 20 MHz sin solapamiento; los canales DFS deben apartarse si hay radar.')[L], 12, 700, MUTED)
    b += text(40, 394, '6 GHz', 15, 800, INK, anchor='start')
    b += box(120, 378, 700, 40, 'violet', 6) + text(470, 403, T('Up to 1200 MHz (5.925–7.125 GHz where allowed): 59 × 20 MHz or 7 × 160 MHz channels', 'Até 1200 MHz (5,925–7,125 GHz onde permitido): 59 canais de 20 MHz ou 7 de 160 MHz', 'Hasta 1200 MHz (5,925–7,125 GHz donde se permite): 59 canales de 20 MHz o 7 de 160 MHz')[L], 12, 800, C['violet'][1])
    b += text(W / 2, 448, T('Wi-Fi 6E and Wi-Fi 7 only; WPA3 required; no legacy devices.', 'Só Wi-Fi 6E e Wi-Fi 7; WPA3 obrigatório; sem dispositivos legados.', 'Solo Wi-Fi 6E y Wi-Fi 7; WPA3 obligatorio; sin dispositivos antiguos.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch10_dbm(L):
    title = T('Power in dBm, and the path to EIRP', 'Potência em dBm e o caminho até o EIRP', 'Potencia en dBm y el camino hasta el EIRP')[L]
    W, H = 880, 470; b = text(W / 2, 30, title, 19, 700)
    rows = [('30 dBm', '1 W', ''), ('20 dBm', '100 mW', T('typical AP maximum', 'máximo típico de AP', 'máximo típico de un AP')), ('17 dBm', '50 mW', T('−3 dB = half', '−3 dB = metade', '−3 dB = la mitad')), ('10 dBm', '10 mW', T('−10 dB = one tenth', '−10 dB = um décimo', '−10 dB = una décima')), ('0 dBm', '1 mW', T('the reference', 'a referência', 'la referencia')), ('−67 dBm', '0.0000002 mW', T('good signal for voice', 'sinal bom para voz', 'buena señal para voz')), ('−90 dBm', '0.000000001 mW', T('typical noise floor', 'piso de ruído típico', 'piso de ruido típico'))]
    for i, (d, m, n) in enumerate(rows):
        y = 70 + i * 40; col = 'amber' if i < 5 else 'blue'
        b += box(40, y, 110, 30, col, 5) + text(95, y + 20, d, 13, 800, C[col][1], mono=True) + text(170, y + 20, m, 12, 700, INK, anchor='start', mono=True) + text(320, y + 20, n if isinstance(n, str) else n[L], 11, 600, MUTED, anchor='start')
    b += text(660, 80, T('EIRP: what actually leaves the antenna', 'EIRP: o que realmente sai da antena', 'EIRP: lo que realmente sale de la antena')[L], 13, 800, INK)
    chain = [(T('Transmitter', 'Transmissor', 'Transmisor'), '17 dBm', 'slate'), (T('Cable and connectors', 'Cabo e conectores', 'Cable y conectores'), '−2 dB', 'rose'), (T('Antenna gain', 'Ganho da antena', 'Ganancia de antena'), '+6 dBi', 'teal'), ('EIRP', '21 dBm ≈ 126 mW', 'violet')]
    for i, (n, v, col) in enumerate(chain):
        y = 104 + i * 78
        b += box(560, y, 200, 56, col, 8) + text(660, y + 24, n[L] if not isinstance(n, str) else n, 12, 800, C[col][1]) + text(660, y + 44, v, 13, 800, INK, mono=True)
        if i < 3: b += arrow(660, y + 56, 660, y + 76)
    b += text(W / 2, 440, T('Rule of 3s and 10s: +3 dB doubles the power, +10 dB multiplies it by 10.', 'Regra dos 3 e dos 10: +3 dB dobra a potência, +10 dB a multiplica por 10.', 'Regla de los 3 y los 10: +3 dB duplica la potencia, +10 dB la multiplica por 10.')[L], 13, 800, C['amber'][1])
    return svg(W, H, b, title)


def v2_ch10_assoc(L):
    title = T('Joining a WPA2 or WPA3 network', 'Entrando numa rede WPA2 ou WPA3', 'Unirse a una red WPA2 o WPA3')[L]
    W, H = 880, 520; b = text(W / 2, 30, title, 19, 700)
    b += box(90, 54, 170, 44, 'blue', 8) + text(175, 82, T('Client', 'Cliente', 'Cliente')[L], 14, 800, C['blue'][1])
    b += box(620, 54, 170, 44, 'teal', 8) + text(705, 82, 'AP', 14, 800, C['teal'][1])
    b += _line(175, 98, 175, 480, LINE, 2, True) + _line(705, 98, 705, 480, LINE, 2, True)
    msgs = [(False, 'Beacon', T('"SSID Office, WPA3, channel 36" (about 10 per second)', '"SSID Office, WPA3, canal 36" (cerca de 10 por segundo)', '"SSID Office, WPA3, canal 36" (unas 10 por segundo)')),
            (True, 'Probe request', T('active scan: "is Office here?"', 'varredura ativa: "a Office está aqui?"', 'búsqueda activa: "¿está Office aquí?"')),
            (False, 'Probe response', T('capabilities and security', 'capacidades e segurança', 'capacidades y seguridad')),
            (True, T('Authentication (open system or SAE)', 'Autenticação (open system ou SAE)', 'Autenticación (open system o SAE)'), ''),
            (True, 'Association request', T('rates, streams, security chosen', 'taxas, fluxos, segurança escolhida', 'tasas, flujos, seguridad elegida')),
            (False, 'Association response', T('association ID', 'ID de associação', 'ID de asociación')),
            (True, T('802.1X/EAP (Enterprise only)', '802.1X/EAP (só Enterprise)', '802.1X/EAP (solo Enterprise)'), T('via the AP to a RADIUS server', 'pelo AP até um servidor RADIUS', 'a través del AP hasta un servidor RADIUS')),
            (False, T('4-way handshake', 'Handshake de 4 vias', 'Intercambio de 4 vías'), T('encryption keys created', 'chaves de criptografia criadas', 'se crean las claves de cifrado')),
            (True, T('DHCP, then traffic', 'DHCP e depois tráfego', 'DHCP y luego tráfico'), T('encrypted from here on', 'criptografado daqui em diante', 'cifrado desde aquí'))]
    for i, (up, n, d) in enumerate(msgs):
        y = 126 + i * 40
        b += arrow(181, y, 699, y) if up else arrow(699, y, 181, y)
        b += text(440, y - 6, n if isinstance(n, str) else n[L], 12, 800, INK)
        if d: b += text(440, y + 13, d if isinstance(d, str) else d[L], 10, 600, MUTED)
    b += text(W / 2, 506, T('In WPA3-Personal, the authentication step is SAE, which resists offline password guessing.', 'No WPA3-Personal, a etapa de autenticação é o SAE, que resiste a adivinhação de senha offline.', 'En WPA3-Personal, el paso de autenticación es SAE, que resiste la adivinación de contraseñas fuera de línea.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch10_wlc(L):
    title = T('Lightweight APs, CAPWAP and the wireless controller', 'APs leves, CAPWAP e a controladora wireless', 'AP ligeros, CAPWAP y la controladora inalámbrica')[L]
    W, H = 880, 470; b = text(W / 2, 30, title, 19, 700)
    b += box(330, 60, 220, 80, 'violet', 10) + text(440, 90, 'WLC', 16, 800, C['violet'][1]) + text(440, 112, T('WLAN "Staff" → VLAN 10', 'WLAN "Staff" → VLAN 10', 'WLAN "Staff" → VLAN 10')[L], 11, 700, INK) + text(440, 128, T('WLAN "Guest" → VLAN 60', 'WLAN "Guest" → VLAN 60', 'WLAN "Guest" → VLAN 60')[L], 11, 700, INK)
    b += box(330, 200, 220, 50, 'slate', 10) + text(440, 230, T('Campus network', 'Rede do campus', 'Red del campus')[L], 13, 800, INK)
    b += _line(440, 140, 440, 200, INK, 2.5)
    b += box(60, 320, 220, 60, 'teal', 10) + text(170, 344, T('AP in local mode', 'AP em modo local', 'AP en modo local')[L], 13, 800, C['teal'][1]) + text(170, 364, T('headquarters', 'matriz', 'oficina central')[L], 11, 600, INK)
    b += box(600, 320, 220, 60, 'amber', 10) + text(710, 344, T('AP in FlexConnect mode', 'AP em modo FlexConnect', 'AP en modo FlexConnect')[L], 13, 800, C['amber'][1]) + text(710, 364, T('branch office', 'filial', 'sucursal')[L], 11, 600, INK)
    b += f"<path d='M170 320 C 170 220, 300 150, 330 110' fill='none' stroke='{C['teal'][1]}' stroke-width='2.4' stroke-dasharray='8 5'/>"
    b += f"<path d='M710 320 C 710 220, 580 150, 550 110' fill='none' stroke='{C['amber'][1]}' stroke-width='2.4' stroke-dasharray='8 5'/>"
    b += text(150, 210, T('CAPWAP: control', 'CAPWAP: controle', 'CAPWAP: control')[L], 11, 800, C['teal'][1]) + text(150, 226, T('+ client data tunneled', '+ dados dos clientes no túnel', '+ datos de clientes por el túnel')[L], 11, 700, C['teal'][1])
    b += text(730, 210, T('CAPWAP: control only', 'CAPWAP: só controle', 'CAPWAP: solo control')[L], 11, 800, C['amber'][1]) + text(730, 226, T('data switched locally', 'dados comutados localmente', 'datos conmutados localmente')[L], 11, 700, C['amber'][1])
    b += box(600, 400, 220, 30, 'slate', 6, 1.2) + text(710, 420, T('branch switch: VLANs 10 and 60', 'switch da filial: VLANs 10 e 60', 'switch de la sucursal: VLAN 10 y 60')[L], 11, 700, INK)
    b += _line(710, 380, 710, 400, INK, 2)
    b += text(W / 2, 458, 'CAPWAP: UDP 5246 (' + T('control, encrypted with DTLS', 'controle, criptografado com DTLS', 'control, cifrado con DTLS')[L] + ') · UDP 5247 (' + T('data', 'dados', 'datos')[L] + ')', 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch10_cells(L):
    title = T('A 2.4 GHz channel plan: neighbors on different channels', 'Um plano de canais de 2,4 GHz: vizinhos em canais diferentes', 'Un plan de canales de 2,4 GHz: vecinos en canales distintos')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    cols = {1: 'blue', 6: 'amber', 11: 'teal'}
    grid = [(0, 0, 1), (1, 0, 6), (2, 0, 11), (3, 0, 1), (0.5, 1, 11), (1.5, 1, 1), (2.5, 1, 6), (3.5, 1, 11), (0, 2, 1), (1, 2, 6), (2, 2, 11), (3, 2, 1)]
    for gx, gy, ch in grid:
        cx, cy = 180 + gx * 150, 130 + gy * 95
        col = cols[ch]
        b += f"<circle cx='{cx}' cy='{cy}' r='80' fill='{C[col][0]}' fill-opacity='0.45' stroke='{C[col][1]}' stroke-width='1.6'/>"
    for gx, gy, ch in grid:
        cx, cy = 180 + gx * 150, 130 + gy * 95
        b += box(cx - 22, cy - 13, 44, 26, cols[ch], 6, 1.5) + text(cx, cy + 5, str(ch), 13, 800, C[cols[ch]][1])
    b += text(W / 2, 425, T('Cells overlap about 15–20% for roaming; no two neighbors share a channel.', 'As células se sobrepõem uns 15–20% para o roaming; nenhum par de vizinhos divide um canal.', 'Las celdas se solapan un 15–20% para el roaming; ningún par de vecinos comparte canal.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch10-bands': v2_ch10_bands, 'v2-ch10-dbm': v2_ch10_dbm, 'v2-ch10-assoc': v2_ch10_assoc, 'v2-ch10-wlc': v2_ch10_wlc, 'v2-ch10-cells': v2_ch10_cells})


# ---------------------------------------------------------------- Volume 2, Chapter 11 figures
def v2_ch11_topo(L):
    title = T('The chapter\'s three-router network', 'A rede de três roteadores do capítulo', 'La red de tres routers del capítulo')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    R = {'R1': (140, 230), 'R2': (400, 130), 'R3': (660, 230)}
    b += _line(140, 230, 400, 130, INK, 3) + _line(400, 130, 660, 230, INK, 3)
    b += f"<line x1='140' y1='230' x2='660' y2='230' stroke='{C['amber'][1]}' stroke-width='2.4' stroke-dasharray='9 6'/>"
    b += _line(660, 230, 800, 230, INK, 3)
    for n, (x, y) in R.items():
        b += box(x - 45, y - 26, 90, 52, 'rose', 12) + text(x, y + 6, n, 15, 800, C['rose'][1])
    b += box(760, 205, 90, 50, 'slate', 10) + text(805, 236, 'ISP', 14, 800, INK)
    b += text(232, 166, '10.0.12.0/30', 12, 800, INK, mono=True) + text(200, 202, '.1', 11, 700, MUTED, mono=True) + text(340, 136, '.2', 11, 700, MUTED, mono=True)
    b += text(568, 166, '10.0.23.0/30', 12, 800, INK, mono=True) + text(460, 136, '.1', 11, 700, MUTED, mono=True) + text(600, 202, '.2', 11, 700, MUTED, mono=True)
    b += text(400, 254, '10.0.13.0/30 ' + T('(backup link)', '(enlace de reserva)', '(enlace de respaldo)')[L], 12, 800, C['amber'][1], mono=True) + text(196, 250, '.1', 11, 700, MUTED, mono=True) + text(604, 250, '.2', 11, 700, MUTED, mono=True)
    b += text(732, 200, '198.51.100.0/30', 11, 800, INK, mono=True) + text(732, 274, 'R3 .2 · ISP .1', 10, 700, MUTED, mono=True)
    b += _line(400, 104, 400, 80, INK, 2.4) + box(300, 50, 200, 30, 'blue', 8) + text(400, 70, 'LAN 10.2.2.0/24 (.1)', 12, 800, C['blue'][1], mono=True)
    for x, net in [(140, '10.1.1.0/24'), (660, '10.3.3.0/24')]:
        b += _line(x, 256, x, 310, INK, 2.4) + box(x - 95, 310, 190, 34, 'blue', 8) + text(x, 332, 'LAN ' + net + ' (.1)', 12, 800, C['blue'][1], mono=True)
    b += text(W / 2, 390, T('Each LAN\'s gateway is .1 on its router. The backup link is used only if the path through R2 fails.', 'O gateway de cada LAN é o .1 no seu roteador. O enlace de reserva só é usado se o caminho pelo R2 falhar.', 'La puerta de enlace de cada LAN es la .1 de su router. El enlace de respaldo solo se usa si falla el camino por R2.')[L], 12, 700, MUTED)
    b += text(W / 2, 412, T('R3 has the only connection to the internet (the ISP).', 'O R3 tem a única conexão com a internet (o ISP).', 'R3 tiene la única conexión a internet (el ISP).')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch11_lpm(L):
    title = T('Longest prefix match: the most specific route wins', 'Correspondência de prefixo mais longo: vence a rota mais específica', 'Coincidencia de prefijo más largo: gana la ruta más específica')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    b += text(W / 2, 64, T('Destination: 10.2.2.130', 'Destino: 10.2.2.130', 'Destino: 10.2.2.130')[L], 15, 800, INK, mono=True)
    rows = [('0.0.0.0/0', '0', True, False), ('10.0.0.0/8', '8', True, False), ('10.2.0.0/16', '16', True, False), ('10.2.2.0/24', '24', True, False), ('10.2.2.128/26', '26', True, True), ('10.2.2.200/32', '32', False, False)]
    for i, (n, pl, match, best) in enumerate(rows):
        y = 90 + i * 46; col = 'green' if best else ('blue' if match else 'slate')
        b += box(140, y, 600, 36, col, 6, 2 if best else 1.2)
        b += text(170, y + 23, n, 13, 800, C[col][1] if match else MUTED, anchor='start', mono=True)
        b += text(420, y + 23, (T('matches every address', 'combina com qualquer endereço', 'coincide con cualquier dirección')[L] if pl == '0' else T('first ', 'primeiros ', 'primeros ')[L] + pl + T(' bits match', ' bits iguais', ' bits coinciden')[L]) if match else T('does not contain 10.2.2.130', 'não contém 10.2.2.130', 'no contiene 10.2.2.130')[L], 12, 700, INK if match else MUTED, anchor='start')
        if best: b += text(710, y + 23, T('WINS', 'VENCE', 'GANA')[L], 13, 900, C['green'][1], anchor='end')
    b += text(W / 2, 384, T('10.2.2.128/26 covers .128–.191, so it contains .130 and is the longest matching prefix.', '10.2.2.128/26 cobre .128–.191, então contém o .130 e é o prefixo correspondente mais longo.', '10.2.2.128/26 cubre .128–.191, así que contiene la .130 y es el prefijo coincidente más largo.')[L], 12, 700, MUTED)
    b += text(W / 2, 404, T('Administrative distance and metric are only compared between routes to the same prefix.', 'A distância administrativa e a métrica só são comparadas entre rotas para o mesmo prefixo.', 'La distancia administrativa y la métrica solo se comparan entre rutas al mismo prefijo.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch11_forward(L):
    title = T('Hop by hop: MAC addresses change, IP addresses don\'t', 'Salto a salto: os MACs mudam, os IPs não', 'Salto a salto: las MAC cambian, las IP no')[L]
    W, H = 880, 430; b = text(W / 2, 30, title, 19, 700)
    nodes = [(80, 'PC A', 'blue', '10.1.1.10'), (330, 'R1', 'rose', ''), (580, 'R2', 'rose', ''), (810, 'PC B', 'blue', '10.2.2.20')]
    for x, n, col, ipa in nodes:
        b += _node(x, 90, n, col, 90, 40, 13)
        if ipa: b += text(x, 128, ipa, 11, 700, MUTED, mono=True)
    b += _line(125, 90, 285, 90, INK, 2.4) + _line(375, 90, 535, 90, INK, 2.4) + _line(625, 90, 765, 90, INK, 2.4)
    hops = [(205, 'MAC A → MAC R1', 'TTL 64'), (455, 'MAC R1 → MAC R2', 'TTL 63'), (695, 'MAC R2 → MAC B', 'TTL 62')]
    for x, mac, ttl in hops:
        b += box(x - 105, 160, 210, 120, 'slate', 8, 1.2)
        b += box(x - 95, 170, 190, 30, 'amber', 4, 1.2) + text(x, 190, mac, 11, 800, C['amber'][1], mono=True)
        b += box(x - 95, 206, 190, 30, 'teal', 4, 1.2) + text(x, 226, '10.1.1.10 → 10.2.2.20', 11, 800, C['teal'][1], mono=True)
        b += text(x, 262, ttl, 12, 800, INK, mono=True)
    b += text(80, 186, T('frame', 'quadro', 'trama')[L], 11, 700, C['amber'][1], anchor='middle') + text(80, 226, T('packet', 'pacote', 'paquete')[L], 11, 700, C['teal'][1], anchor='middle')
    steps = [T('Each router: check the destination IP against its routing table (longest match).', 'Cada roteador: compara o IP de destino com a tabela de roteamento (prefixo mais longo).', 'Cada router: compara la IP de destino con su tabla de enrutamiento (prefijo más largo).'),
             T('Decrement the TTL (drop the packet at 0) and update the header checksum.', 'Diminui o TTL (descarta o pacote no 0) e atualiza o checksum do cabeçalho.', 'Reduce el TTL (descarta el paquete en 0) y actualiza el checksum del encabezado.'),
             T('Find the next hop\'s MAC (ARP cache) and build a new frame for the outgoing link.', 'Encontra o MAC do próximo salto (cache ARP) e monta um quadro novo para o enlace de saída.', 'Encuentra la MAC del siguiente salto (caché ARP) y arma una trama nueva para el enlace de salida.')]
    for i, s in enumerate(steps): b += text(60, 330 + i * 26, f'{i + 1}. ' + s[L], 12, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v2_ch11_decision(L):
    title = T('How a router chooses: three questions, in order', 'Como o roteador escolhe: três perguntas, em ordem', 'Cómo elige el router: tres preguntas, en orden')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    q = [('1', T('Longest prefix', 'Prefixo mais longo', 'Prefijo más largo'), T('in the routing table, at forwarding time', 'na tabela de roteamento, na hora de encaminhar', 'en la tabla de enrutamiento, al reenviar'), 'green', 640),
         ('2', T('Lowest administrative distance', 'Menor distância administrativa', 'Menor distancia administrativa'), T('which source to trust for the same prefix', 'em qual fonte confiar para o mesmo prefixo', 'en qué fuente confiar para el mismo prefijo'), 'amber', 540),
         ('3', T('Lowest metric', 'Menor métrica', 'Menor métrica'), T('best path within one routing protocol (ties: load sharing)', 'melhor caminho dentro de um protocolo (empate: divisão de carga)', 'mejor camino dentro de un protocolo (empate: reparto de carga)'), 'blue', 440)]
    for i, (num, h, d, col, w) in enumerate(q):
        y = 60 + i * 80; x = (W - w) / 2
        b += box(x, y, w, 64, col, 10) + text(x + 34, y + 40, num, 22, 900, C[col][1]) + text(W / 2 + 10, y + 28, h[L], 15, 800, C[col][1]) + text(W / 2 + 10, y + 48, d[L], 11, 600, INK)
    ads = [('Connected', '0'), ('Static', '1'), ('eBGP', '20'), ('EIGRP', '90'), ('OSPF', '110'), ('IS-IS', '115'), ('RIP', '120'), ('iBGP', '200')]
    for i, (n, v) in enumerate(ads):
        x = 70 + i * 94
        nm = {'Connected': T('Connected', 'Conectada', 'Conectada')[L], 'Static': T('Static', 'Estática', 'Estática')[L]}.get(n, n)
        b += box(x, 318, 86, 52, 'amber', 6, 1.2) + text(x + 43, 338, nm, 11, 800, INK) + text(x + 43, 360, v, 14, 900, C['amber'][1], mono=True)
    b += text(W / 2, 302, T('Default administrative distances (Cisco)', 'Distâncias administrativas padrão (Cisco)', 'Distancias administrativas predeterminadas (Cisco)')[L], 12, 800, INK)
    b += text(W / 2, 400, T('255 = never trusted (not installed).', '255 = nunca confiável (não é instalada).', '255 = nunca confiable (no se instala).')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch11_floating(L):
    title = T('A floating static route: a backup that waits', 'Uma rota estática flutuante: um backup que espera', 'Una ruta estática flotante: un respaldo que espera')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(90, 150, 110, 52, 'rose', 12) + text(145, 182, 'R1', 15, 800, C['rose'][1])
    b += box(385, 60, 110, 52, 'rose', 12) + text(440, 92, 'R2', 15, 800, C['rose'][1])
    b += box(680, 150, 110, 52, 'rose', 12) + text(735, 182, 'R3', 15, 800, C['rose'][1])
    b += _line(200, 160, 385, 100, C['green'][1], 4) + _line(495, 100, 680, 160, C['green'][1], 4)
    b += f"<line x1='200' y1='190' x2='680' y2='190' stroke='{C['amber'][1]}' stroke-width='3' stroke-dasharray='10 7'/>"
    b += text(285, 118, T('primary: AD 1', 'principal: AD 1', 'principal: AD 1')[L], 12, 800, C['green'][1])
    b += text(440, 214, T('backup: AD 200 (only used if the primary disappears)', 'reserva: AD 200 (só é usada se a principal sumir)', 'respaldo: AD 200 (solo se usa si desaparece la principal)')[L], 12, 800, C['amber'][1])
    b += box(110, 260, 660, 90, 'slate', 8, 1.2)
    b += text(130, 288, 'ip route 10.3.3.0 255.255.255.0 10.0.12.2', 13, 700, INK, anchor='start', mono=True)
    b += text(130, 312, 'ip route 10.3.3.0 255.255.255.0 10.0.13.2 200', 13, 800, C['amber'][1], anchor='start', mono=True)
    b += text(130, 336, T('Only the AD 1 route is in the table; the AD 200 route appears when the first one is removed.', 'Só a rota com AD 1 fica na tabela; a de AD 200 aparece quando a primeira é removida.', 'Solo la ruta con AD 1 está en la tabla; la de AD 200 aparece cuando se elimina la primera.')[L], 11, 600, MUTED, anchor='start')
    b += text(W / 2, 384, T('The primary is removed only if its exit interface goes down or its next hop becomes unreachable.', 'A principal só é removida se a interface de saída cair ou o próximo salto ficar inalcançável.', 'La principal solo se elimina si su interfaz de salida cae o su siguiente salto deja de ser alcanzable.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch11-topo': v2_ch11_topo, 'v2-ch11-lpm': v2_ch11_lpm, 'v2-ch11-forward': v2_ch11_forward, 'v2-ch11-decision': v2_ch11_decision, 'v2-ch11-floating': v2_ch11_floating})


# ---------------------------------------------------------------- Volume 2, Chapter 12 figures
def v2_ch12_types(L):
    title = T('Three families of routing protocols', 'Três famílias de protocolos de roteamento', 'Tres familias de protocolos de enrutamiento')[L]
    W, H = 880, 418; b = text(W / 2, 30, title, 19, 700)
    cols = [('Distance vector', T('Distance vector', 'Vetor de distância', 'Vector de distancia'), 'amber', T('"Network X is 3 hops away, trust me."', '"A rede X está a 3 saltos, confie em mim."', '"La red X está a 3 saltos, confía en mí."'), [T('Knows only what neighbors tell it', 'Só sabe o que os vizinhos contam', 'Solo sabe lo que le cuentan los vecinos'), T('Periodic full updates', 'Atualizações completas periódicas', 'Actualizaciones completas periódicas'), T('Example: RIP', 'Exemplo: RIP', 'Ejemplo: RIP')]),
            ('Link state', T('Link state', 'Estado de enlace', 'Estado de enlace'), 'teal', T('"Here is the full map; I will work out the paths."', '"Aqui está o mapa completo; eu calculo os caminhos."', '"Aquí está el mapa completo; yo calculo los caminos."'), [T('Every router has the same topology database', 'Todos os roteadores têm o mesmo banco de topologia', 'Todos los routers tienen la misma base de topología'), T('Each runs SPF (Dijkstra) itself', 'Cada um roda o SPF (Dijkstra)', 'Cada uno ejecuta SPF (Dijkstra)'), T('Examples: OSPF, IS-IS', 'Exemplos: OSPF, IS-IS', 'Ejemplos: OSPF, IS-IS')]),
            ('Path vector', T('Path vector', 'Vetor de caminho', 'Vector de ruta'), 'violet', T('"X is reached through AS 64510, then AS 64500."', '"Chega-se a X pelo AS 64510, depois pelo AS 64500."', '"A X se llega por el AS 64510, luego por el AS 64500."'), [T('Lists the autonomous systems on the path', 'Lista os sistemas autônomos no caminho', 'Lista los sistemas autónomos del camino'), T('Policy-based choices between organizations', 'Escolhas por política entre organizações', 'Elecciones por política entre organizaciones'), T('Example: BGP', 'Exemplo: BGP', 'Ejemplo: BGP')])]
    for i, (_, n, col, quote, pts) in enumerate(cols):
        x = 40 + i * 275
        b += box(x, 60, 255, 300, col, 12)
        b += text(x + 127, 92, n[L], 16, 800, C[col][1])
        b += text(x + 127, 132, quote[L], 12, 700, INK, wrapn=32)
        for j, p in enumerate(pts):
            b += text(x + 20, 210 + j * 42, '• ' + p[L], 12, 600, INK, anchor='start', wrapn=30)
    b += text(W / 2, 388, T('EIGRP is often called an advanced distance vector protocol: distance vector ideas with fast, loop-free backup paths.', 'O EIGRP costuma ser chamado de vetor de distância avançado: ideias de vetor de distância com caminhos de reserva rápidos e sem loops.', 'A EIGRP se lo suele llamar vector de distancia avanzado: ideas de vector de distancia con caminos de respaldo rápidos y sin bucles.')[L], 11, 700, MUTED, wrapn=120)
    return svg(W, H, b, title)


def v2_ch12_spf(L):
    title = T('OSPF chooses the lowest total cost, not the fewest hops', 'O OSPF escolhe o menor custo total, não o menor número de saltos', 'OSPF elige el menor costo total, no la menor cantidad de saltos')[L]
    W, H = 880, 470; b = text(W / 2, 30, title, 19, 700)
    P = {'R1': (110, 220), 'R2': (330, 110), 'R3': (330, 330), 'R4': (560, 220), 'R5': (770, 220)}
    links = [('R1', 'R2', '10G', 10, True), ('R1', 'R3', '1G', 100, False), ('R2', 'R4', '1G', 100, False), ('R3', 'R4', '10G', 10, True), ('R2', 'R3', '10G', 10, True), ('R4', 'R5', '10G', 10, True)]
    for a, z, sp, c, best in links:
        (x1, y1), (x2, y2) = P[a], P[z]
        b += _line(x1, y1, x2, y2, C['green'][1] if best else LINE, 5 if best else 2.4)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ox = 18 if a + z == 'R2R3' else 0
        b += box(mx - 34 + ox, my - 15, 68, 30, 'green' if best else 'slate', 6, 1.2) + text(mx + ox, my + 5, f'{sp} · {c}', 11, 800, C['green'][1] if best else INK)
    for n, (x, y) in P.items():
        b += box(x - 34, y - 22, 68, 44, 'rose', 10) + text(x, y + 6, n, 14, 800, C['rose'][1])
    b += _line(804, 220, 840, 220, INK, 2.4) + box(790, 270, 80, 34, 'blue', 6) + text(830, 292, 'LAN', 12, 800, C['blue'][1]) + _line(840, 220, 840, 270, INK, 2.4) + text(830, 322, '1G · 100', 11, 700, INK)
    b += text(W / 2, 400, T('Reference bandwidth 100 Gbps: 10G = cost 10, 1G = cost 100.', 'Banda de referência de 100 Gbps: 10G = custo 10, 1G = custo 100.', 'Ancho de banda de referencia de 100 Gbps: 10G = costo 10, 1G = costo 100.')[L], 12, 700, MUTED)
    b += text(W / 2, 424, T('R1 → R5: via R2, R3, R4 = 10 + 10 + 10 + 10 = 40 (4 hops) beats R1-R2-R4-R5 = 120 (3 hops).', 'R1 → R5: por R2, R3, R4 = 10 + 10 + 10 + 10 = 40 (4 saltos) vence R1-R2-R4-R5 = 120 (3 saltos).', 'R1 → R5: por R2, R3, R4 = 10 + 10 + 10 + 10 = 40 (4 saltos) le gana a R1-R2-R4-R5 = 120 (3 saltos).')[L], 12, 800, C['green'][1])
    b += text(W / 2, 448, T('Route to R5\'s LAN: 40 + 100 = 140.', 'Rota para a LAN do R5: 40 + 100 = 140.', 'Ruta hacia la LAN de R5: 40 + 100 = 140.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch12_states(L):
    title = T('OSPF neighbor states', 'Estados de vizinhança do OSPF', 'Estados de vecino de OSPF')[L]
    W, H = 880, 330; b = text(W / 2, 30, title, 19, 700)
    st = [('Down', T('no hellos heard', 'nenhum hello ouvido', 'no se oyen hellos'), 'slate'), ('Init', T('hello received, my RID not in it yet', 'hello recebido, meu RID ainda não está nele', 'hello recibido, mi RID aún no está'), 'slate'), ('2-Way', T('each sees itself in the other\'s hello', 'cada um se vê no hello do outro', 'cada uno se ve en el hello del otro'), 'amber'), ('ExStart', T('choose who starts the exchange', 'escolhe quem começa a troca', 'eligen quién empieza el intercambio'), 'blue'), ('Exchange', T('swap database descriptions', 'trocam descrições do banco', 'intercambian descripciones de la base'), 'blue'), ('Loading', T('request missing LSAs', 'pedem as LSAs que faltam', 'piden las LSA que faltan'), 'blue'), ('Full', T('databases identical', 'bancos idênticos', 'bases idénticas'), 'green')]
    for i, (n, d, col) in enumerate(st):
        x = 30 + i * 120
        b += box(x, 80, 108, 50, col, 8) + text(x + 54, 110, n, 13, 800, C[col][1])
        b += text(x + 54, 156, d[L], 10, 600, INK, wrapn=18)
        if i < 6: b += arrow(x + 108, 105, x + 120, 105)
    b += box(150, 230, 580, 70, 'amber', 8, 1.2)
    b += text(440, 256, T('On a LAN, DROTHER routers stay in 2-Way with each other: that is normal.', 'Numa LAN, os roteadores DROTHER ficam em 2-Way entre si: isso é normal.', 'En una LAN, los routers DROTHER se quedan en 2-Way entre sí: es normal.')[L], 12, 800, C['amber'][1])
    b += text(440, 280, T('Stuck in ExStart/Exchange usually means an MTU mismatch.', 'Preso em ExStart/Exchange normalmente é MTU diferente.', 'Atascado en ExStart/Exchange suele ser una MTU distinta.')[L], 12, 700, INK)
    return svg(W, H, b, title)


def v2_ch12_dr(L):
    title = T('DR and BDR on a shared Ethernet segment', 'DR e BDR num segmento Ethernet compartilhado', 'DR y BDR en un segmento Ethernet compartido')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(120, 180, 640, 40, 'slate', 8) + text(440, 205, T('Switch / VLAN 10.1.1.0/24', 'Switch / VLAN 10.1.1.0/24', 'Switch / VLAN 10.1.1.0/24')[L], 12, 800, INK)
    rs = [(190, 'R1', '1', '1.1.1.1', 'DROTHER', 'slate'), (360, 'R2', '1', '2.2.2.2', 'BDR', 'amber'), (530, 'R3', '0', '9.9.9.9', 'DROTHER', 'slate'), (700, 'R4', '10', '4.4.4.4', 'DR', 'green')]
    for x, n, pr, rid, role, col in rs:
        b += _line(x, 130, x, 180, INK, 2.4) + box(x - 62, 60, 124, 70, col, 10) + text(x, 84, n + ' · ' + role, 13, 800, C[col][1]) + text(x, 104, T('priority ', 'prioridade ', 'prioridad ')[L] + pr, 11, 700, INK) + text(x, 120, 'RID ' + rid, 10, 700, MUTED, mono=True)
    pts = [T('1. Highest priority wins (R4, priority 10) → DR. Priority 0 (R3) can never be DR or BDR.', '1. A maior prioridade vence (R4, prioridade 10) → DR. Prioridade 0 (R3) nunca pode ser DR nem BDR.', '1. Gana la mayor prioridad (R4, prioridad 10) → DR. La prioridad 0 (R3) nunca puede ser DR ni BDR.'),
           T('2. Tie on priority → highest router ID: R2 (2.2.2.2) beats R1 (1.1.1.1) → BDR.', '2. Empate de prioridade → maior router ID: R2 (2.2.2.2) vence R1 (1.1.1.1) → BDR.', '2. Empate de prioridad → mayor router ID: R2 (2.2.2.2) le gana a R1 (1.1.1.1) → BDR.'),
           T('3. Others send updates to 224.0.0.6 (DR and BDR); the DR forwards them to 224.0.0.5 (all OSPF routers).', '3. Os outros enviam atualizações para 224.0.0.6 (DR e BDR); o DR as repassa para 224.0.0.5 (todos os roteadores OSPF).', '3. Los demás envían actualizaciones a 224.0.0.6 (DR y BDR); el DR las reenvía a 224.0.0.5 (todos los routers OSPF).'),
           T('4. No preemption: a better router added later waits until the DR fails (or OSPF is reset).', '4. Sem preempção: um roteador melhor adicionado depois espera até o DR falhar (ou o OSPF ser reiniciado).', '4. Sin preferencia: un router mejor agregado después espera a que falle el DR (o se reinicie OSPF).')]
    for i, p in enumerate(pts): b += text(60, 268 + i * 30, p[L], 12, 700, INK, anchor='start', wrapn=125)
    return svg(W, H, b, title)


def v2_ch12_areas(L):
    title = T('Multi-area OSPF: area 0 in the middle', 'OSPF multiárea: área 0 no meio', 'OSPF multiárea: el área 0 en el centro')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += f"<ellipse cx='440' cy='170' rx='170' ry='90' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='2'/>" + text(440, 250, T('Area 0 (backbone)', 'Área 0 (backbone)', 'Área 0 (backbone)')[L], 14, 800, C['amber'][1])
    b += f"<ellipse cx='150' cy='300' rx='120' ry='80' fill='{C['blue'][0]}' stroke='{C['blue'][1]}' stroke-width='2'/>" + text(150, 350, T('Area 1', 'Área 1', 'Área 1')[L], 14, 800, C['blue'][1])
    b += f"<ellipse cx='730' cy='300' rx='120' ry='80' fill='{C['teal'][0]}' stroke='{C['teal'][1]}' stroke-width='2'/>" + text(730, 350, T('Area 2', 'Área 2', 'Área 2')[L], 14, 800, C['teal'][1])
    b += _node(440, 170, T('Core', 'Núcleo', 'Núcleo')[L], 'rose', 90, 40, 12)
    b += _node(300, 230, 'ABR', 'violet', 80, 40, 12) + _node(580, 230, 'ABR', 'violet', 80, 40, 12)
    b += _node(130, 290, T('Branch', 'Filial', 'Sucursal')[L], 'rose', 90, 36, 11) + _node(750, 290, T('Branch', 'Filial', 'Sucursal')[L], 'rose', 90, 36, 11)
    b += _line(395, 180, 340, 220, INK, 2) + _line(485, 180, 540, 220, INK, 2) + _line(260, 240, 175, 285, INK, 2) + _line(620, 240, 705, 285, INK, 2)
    b += _node(440, 70 + 0, 'ASBR', 'slate', 80, 34, 12)
    b += _line(440, 87, 440, 150, INK, 2) + text(530, 66, T('→ internet / other protocols', '→ internet / outros protocolos', '→ internet / otros protocolos')[L], 11, 700, MUTED, anchor='start')
    lsas = [T('Type 1 (router) and 2 (network, from the DR): stay inside their area', 'Tipo 1 (roteador) e 2 (rede, do DR): ficam dentro da área', 'Tipo 1 (router) y 2 (red, del DR): se quedan dentro de su área'),
            T('Type 3 (summary): the ABR advertises one area\'s networks into another', 'Tipo 3 (sumário): o ABR anuncia as redes de uma área em outra', 'Tipo 3 (resumen): el ABR anuncia las redes de un área en otra'),
            T('Type 5 (external): routes the ASBR brings in, such as a default route', 'Tipo 5 (externa): rotas que o ASBR traz, como uma rota padrão', 'Tipo 5 (externa): rutas que trae el ASBR, como una ruta predeterminada')]
    for i, s in enumerate(lsas): b += text(W / 2, 388 + i * 18, s[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v2-ch12-types': v2_ch12_types, 'v2-ch12-spf': v2_ch12_spf, 'v2-ch12-states': v2_ch12_states, 'v2-ch12-dr': v2_ch12_dr, 'v2-ch12-areas': v2_ch12_areas})


# ---------------------------------------------------------------- Volume 2, Chapter 13 figures
def v2_ch13_fhrp(L):
    title = T('First-hop redundancy: one virtual gateway, two real routers', 'Redundância de primeiro salto: um gateway virtual, dois roteadores reais', 'Redundancia de primer salto: una puerta de enlace virtual, dos routers reales')[L]
    W, H = 880, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(150, 70, 200, 70, 'green', 10) + text(250, 96, T('R1 · Active', 'R1 · Ativo', 'R1 · Activo')[L], 14, 800, C['green'][1]) + text(250, 116, T('real 10.1.10.2 · priority 110', 'real 10.1.10.2 · prioridade 110', 'real 10.1.10.2 · prioridad 110')[L], 11, 700, INK) + text(250, 132, 'preempt', 10, 700, MUTED, mono=True)
    b += box(530, 70, 200, 70, 'slate', 10) + text(630, 96, T('R2 · Standby', 'R2 · Standby', 'R2 · Standby')[L], 14, 800, INK) + text(630, 116, T('real 10.1.10.3 · priority 100', 'real 10.1.10.3 · prioridade 100', 'real 10.1.10.3 · prioridad 100')[L], 11, 700, INK)
    b += f"<rect x='300' y='175' width='280' height='56' rx='28' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='2' stroke-dasharray='7 5'/>"
    b += text(440, 199, T('Virtual IP 10.1.10.1', 'IP virtual 10.1.10.1', 'IP virtual 10.1.10.1')[L], 14, 800, C['amber'][1]) + text(440, 219, T('virtual MAC 0000.0c07.ac0a (HSRPv1 group 10)', 'MAC virtual 0000.0c07.ac0a (HSRPv1 grupo 10)', 'MAC virtual 0000.0c07.ac0a (HSRPv1 grupo 10)')[L], 10, 700, INK, mono=True)
    b += _line(250, 140, 360, 178, C['green'][1], 3) + f"<line x1='630' y1='140' x2='520' y2='178' stroke='{LINE}' stroke-width='2' stroke-dasharray='6 5'/>"
    b += box(240, 260, 400, 36, 'slate', 8) + text(440, 283, T('Switch · VLAN 10', 'Switch · VLAN 10', 'Switch · VLAN 10')[L], 12, 800, INK)
    b += _line(440, 231, 440, 260, INK, 2)
    for i in range(4):
        x = 230 + i * 140
        b += _line(x, 296, x, 330, C['blue'][1], 2) + _node(x, 348, 'PC', 'blue', 60, 30, 11)
    b += text(W / 2, 392, T('Every PC uses 10.1.10.1 as its gateway. If R1 fails, R2 takes over the virtual IP and MAC in seconds.', 'Todo PC usa 10.1.10.1 como gateway. Se o R1 falhar, o R2 assume o IP e o MAC virtuais em segundos.', 'Todas las PC usan 10.1.10.1 como puerta de enlace. Si falla R1, R2 toma la IP y la MAC virtuales en segundos.')[L], 12, 700, MUTED)
    b += text(W / 2, 414, T('The PCs never notice: their ARP entry for the gateway stays the same.', 'Os PCs nem percebem: a entrada ARP do gateway continua a mesma.', 'Las PC ni se enteran: su entrada ARP de la puerta de enlace sigue igual.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch13_natterms(L):
    title = T('NAT address terms', 'Termos de endereço do NAT', 'Términos de direcciones de NAT')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 300, 230, 'blue', 12) + text(180, 86, T('Inside (private)', 'Dentro (privado)', 'Dentro (privado)')[L], 14, 800, C['blue'][1])
    b += box(550, 60, 300, 230, 'violet', 12) + text(700, 86, T('Outside (internet)', 'Fora (internet)', 'Fuera (internet)')[L], 14, 800, C['violet'][1])
    b += _node(110, 170, 'PC', 'blue', 90, 40, 12) + text(110, 210, '10.1.1.10', 11, 700, INK, mono=True)
    b += box(380, 140, 120, 60, 'rose', 10) + text(440, 166, 'R3 NAT', 13, 800, C['rose'][1]) + text(440, 186, '198.51.100.2', 10, 700, INK, mono=True)
    b += _node(770, 170, T('Web server', 'Servidor web', 'Servidor web')[L], 'violet', 120, 40, 11) + text(770, 210, '203.0.113.80', 11, 700, INK, mono=True)
    b += _line(155, 170, 380, 170, INK, 2.4) + _line(500, 170, 710, 170, INK, 2.4)
    b += text(268, 160, 'ip nat inside', 10, 700, MUTED, mono=True) + text(605, 160, 'ip nat outside', 10, 700, MUTED, mono=True)
    rows = [(T('Inside local', 'Inside local', 'Inside local'), '10.1.1.10', T('the inside host\'s real (private) address', 'o endereço real (privado) do host de dentro', 'la dirección real (privada) del host de dentro')),
            (T('Inside global', 'Inside global', 'Inside global'), '198.51.100.2', T('how the inside host appears on the internet', 'como o host de dentro aparece na internet', 'cómo aparece el host de dentro en internet')),
            (T('Outside local', 'Outside local', 'Outside local'), '203.0.113.80', T('the outside host as seen from inside (usually = global)', 'o host de fora visto de dentro (normalmente = global)', 'el host de fuera visto desde dentro (normalmente = global)')),
            (T('Outside global', 'Outside global', 'Outside global'), '203.0.113.80', T('the outside host\'s real address', 'o endereço real do host de fora', 'la dirección real del host de fuera'))]
    for i, (n, a, d) in enumerate(rows):
        y = 312 + i * 26
        b += text(60, y, n[L], 12, 800, INK, anchor='start') + text(230, y, a, 12, 800, C['amber'][1], anchor='start', mono=True) + text(400, y, d[L], 11, 600, MUTED, anchor='start')
    return svg(W, H, b, title)


def v2_ch13_pat(L):
    title = T('PAT: many inside hosts share one public address', 'PAT: muitos hosts de dentro dividem um endereço público', 'PAT: muchos hosts de dentro comparten una dirección pública')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    hosts = [('10.1.1.10', '51000', '51000'), ('10.1.1.11', '51000', '51001'), ('10.1.1.12', '49152', '49152')]
    for i, (h, p, q) in enumerate(hosts):
        y = 90 + i * 70
        b += _node(110, y, 'PC', 'blue', 70, 34, 11) + text(110, y + 30, f'{h}:{p}', 10, 700, INK, mono=True) + _line(145, y, 380, 180, LINE, 1.8)
    b += box(380, 150, 130, 60, 'rose', 10) + text(445, 176, 'R3 PAT', 13, 800, C['rose'][1]) + text(445, 196, 'overload', 10, 700, INK, mono=True)
    b += _line(510, 180, 680, 180, INK, 3) + text(590, 170, '198.51.100.2', 11, 800, C['amber'][1], mono=True)
    b += _node(740, 180, 'Internet', 'violet', 120, 44, 12)
    b += box(60, 300, 760, 30, 'slate', 6) + text(90, 320, T('Inside local', 'Inside local', 'Inside local')[L], 11, 800, INK, anchor='start') + text(330, 320, T('Inside global', 'Inside global', 'Inside global')[L], 11, 800, INK, anchor='start') + text(580, 320, T('Outside', 'Fora', 'Fuera')[L], 11, 800, INK, anchor='start')
    for i, (h, p, q) in enumerate(hosts):
        y = 348 + i * 22
        b += text(90, y, f'{h}:{p}', 11, 700, INK, anchor='start', mono=True) + text(330, y, f'198.51.100.2:{q}', 11, 700, C['amber'][1], anchor='start', mono=True) + text(580, y, '203.0.113.80:443', 11, 700, INK, anchor='start', mono=True)
    b += text(W / 2, 414, T('Two PCs chose the same port, so the router changed the second one (51000 → 51001).', 'Dois PCs escolheram a mesma porta, então o roteador mudou a do segundo (51000 → 51001).', 'Dos PC eligieron el mismo puerto, así que el router cambió el del segundo (51000 → 51001).')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch13_dscp(L):
    title = T('Where QoS markings live', 'Onde ficam as marcações de QoS', 'Dónde viven las marcas de QoS')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += text(40, 74, T('Layer 2: 802.1Q tag', 'Camada 2: etiqueta 802.1Q', 'Capa 2: etiqueta 802.1Q')[L], 13, 800, INK, anchor='start')
    for i, (n, w, col) in enumerate([('TPID', 160, 'slate'), ('PCP (CoS) 3 bits', 180, 'amber'), ('DEI', 60, 'slate'), ('VLAN ID', 160, 'slate')]):
        x = 260 + sum([160, 180, 60, 160][:i]) + i * 4
        b += box(x, 56, w, 32, col, 4) + text(x + w / 2, 77, n, 11, 800, C[col][1] if col != 'slate' else INK)
    b += text(40, 130, T('Layer 3: IPv4 ToS / IPv6 Traffic Class byte', 'Camada 3: byte ToS do IPv4 / Traffic Class do IPv6', 'Capa 3: byte ToS de IPv4 / Traffic Class de IPv6')[L], 13, 800, INK, anchor='start')
    for i in range(8):
        x = 260 + i * 52; col = 'teal' if i < 6 else 'slate'
        b += box(x, 146, 48, 32, col, 4) + text(x + 24, 167, str(7 - i), 11, 800, C[col][1] if col != 'slate' else INK)
    b += text(260 + 3 * 52, 198, 'DSCP (6 bits, 0–63)', 12, 800, C['teal'][1]) + text(260 + 7 * 52 - 26, 198, 'ECN', 12, 800, INK)
    b += text(260 + 78, 214, T('first 3 bits = old IP Precedence', 'os 3 primeiros bits = antigo IP Precedence', 'los 3 primeros bits = antiguo IP Precedence')[L], 10, 600, MUTED)
    rows = [('EF', '46', T('voice', 'voz', 'voz'), 'rose'), ('AF41', '34', T('interactive video', 'vídeo interativo', 'video interactivo'), 'amber'), ('CS3', '24', T('call signaling', 'sinalização de chamadas', 'señalización de llamadas'), 'violet'), ('AF21', '18', T('important data', 'dados importantes', 'datos importantes'), 'blue'), ('CS1', '8', T('scavenger / bulk', 'scavenger / em massa', 'scavenger / masivo'), 'slate'), ('0 (BE)', '0', T('best effort (default)', 'melhor esforço (padrão)', 'mejor esfuerzo (predeterminado)'), 'slate')]
    for i, (n, v, d, col) in enumerate(rows):
        x = 60 + (i % 3) * 260; y = 250 + (i // 3) * 70
        b += box(x, y, 240, 56, col, 8) + text(x + 60, y + 34, n, 15, 900, C[col][1] if col != 'slate' else INK) + text(x + 140, y + 24, 'DSCP ' + v, 12, 800, INK, anchor='start') + text(x + 140, y + (38 if len(d[L]) > 17 else 42), d[L], 10, 600, MUTED, anchor='start', wrapn=17 if len(d[L]) > 17 else None)
    b += text(W / 2, 420, T('AFxy: DSCP = 8x + 2y. Class x (1–4) chooses the queue, y (1–3) the drop priority.', 'AFxy: DSCP = 8x + 2y. A classe x (1–4) escolhe a fila, y (1–3) a prioridade de descarte.', 'AFxy: DSCP = 8x + 2y. La clase x (1–4) elige la cola, y (1–3) la prioridad de descarte.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch13_queues(L):
    title = T('Low-latency queuing on a congested WAN link', 'Enfileiramento de baixa latência num enlace WAN congestionado', 'Encolado de baja latencia en un enlace WAN congestionado')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(40, 150, 140, 70, 'slate', 10) + text(110, 180, T('Classify', 'Classificar', 'Clasificar')[L], 13, 800, INK) + text(110, 200, T('by DSCP', 'pelo DSCP', 'por DSCP')[L], 11, 600, MUTED)
    qs = [(T('Priority queue: voice (EF)', 'Fila prioritária: voz (EF)', 'Cola prioritaria: voz (EF)'), 'rose', T('always first, but policed to 20%', 'sempre primeiro, mas limitada a 20%', 'siempre primero, pero limitada al 20%')),
          (T('Video (AF41): 30%', 'Vídeo (AF41): 30%', 'Video (AF41): 30%'), 'amber', T('guaranteed bandwidth', 'banda garantida', 'ancho de banda garantizado')),
          (T('Business data (AF21): 25%', 'Dados de negócio (AF21): 25%', 'Datos de negocio (AF21): 25%'), 'blue', T('guaranteed bandwidth, WRED', 'banda garantida, WRED', 'ancho de banda garantizado, WRED')),
          (T('Everything else: fair share', 'Todo o resto: divisão justa', 'Todo lo demás: reparto justo'), 'slate', T('class-default', 'class-default', 'class-default'))]
    for i, (n, col, d) in enumerate(qs):
        y = 70 + i * 70
        b += arrow(180, 185, 250, y + 25) + box(250, y, 330, 50, col, 8) + text(266, y + 22, n[L], 12, 800, C[col][1] if col != 'slate' else INK, anchor='start') + text(266, y + 40, d[L], 10, 600, MUTED, anchor='start')
        for k in range(3 - (i == 0)):
            b += box(554 - k * 20, y + 12, 14, 26, col, 2, 1)
        b += arrow(580, y + 25, 650, 185)
    b += box(650, 150, 110, 70, 'teal', 10) + text(705, 180, T('Scheduler', 'Escalonador', 'Planificador')[L], 12, 800, C['teal'][1]) + text(705, 200, 'CBWFQ + LLQ', 10, 700, INK)
    b += arrow(760, 185, 840, 185) + text(800, 175, 'WAN', 11, 800, INK)
    b += text(W / 2, 380, T('Queuing only matters when the link is congested: then voice jumps the queue and the rest share by policy.', 'O enfileiramento só importa quando o enlace está congestionado: aí a voz fura a fila e o resto divide conforme a política.', 'El encolado solo importa cuando el enlace está congestionado: entonces la voz pasa primero y el resto se reparte según la política.')[L], 12, 700, MUTED, wrapn=110)
    b += text(W / 2, 414, T('Shaping buffers traffic above a rate; policing drops or re-marks it.', 'O shaping armazena o tráfego acima de uma taxa; o policing o descarta ou remarca.', 'El shaping almacena el tráfico por encima de una tasa; el policing lo descarta o lo remarca.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch13-fhrp': v2_ch13_fhrp, 'v2-ch13-natterms': v2_ch13_natterms, 'v2-ch13-pat': v2_ch13_pat, 'v2-ch13-dscp': v2_ch13_dscp, 'v2-ch13-queues': v2_ch13_queues})


# ---------- Chapter 14: Network security ----------
def v2_ch14_aaa(L):
    title = T('AAA: the device asks a server who you are and what you may do', 'AAA: o equipamento pergunta a um servidor quem você é e o que pode fazer', 'AAA: el equipo pregunta a un servidor quién eres y qué puedes hacer')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 18, 700)
    b += _node(100, 150, T('Admin', 'Admin', 'Admin')[L], 'blue', 110, 44, 13) + text(100, 192, 'ssh 10.0.0.1', 10, 700, MUTED, mono=True)
    b += box(330, 118, 180, 64, 'green', 10) + text(420, 144, T('Router / switch', 'Roteador / switch', 'Router / switch')[L], 13, 800, C['green'][1]) + text(420, 164, T('AAA client · 10.0.0.1', 'cliente AAA · 10.0.0.1', 'cliente AAA · 10.0.0.1')[L], 10, 700, INK)
    b += box(650, 118, 190, 64, 'violet', 10) + text(745, 144, T('AAA server', 'Servidor AAA', 'Servidor AAA')[L], 13, 800, C['violet'][1]) + text(745, 164, 'ISE · 10.9.9.10', 10, 700, INK, mono=True)
    b += arrow(155, 150, 328, 150) + arrow(512, 140, 648, 140) + arrow(648, 162, 512, 162)
    steps = [T('1 Authentication: who are you?', '1 Autenticação: quem é você?', '1 Autenticación: ¿quién eres?'),
             T('2 Authorization: what may you do?', '2 Autorização: o que você pode fazer?', '2 Autorización: ¿qué puedes hacer?'),
             T('3 Accounting: what did you do?', '3 Contabilização: o que você fez?', '3 Registro: ¿qué hiciste?')]
    for i, s in enumerate(steps):
        b += text(580, 210 + i * 20, s[L], 11, 700, INK)
    cols = [('RADIUS', 'amber', [T('Open standard', 'Padrão aberto', 'Estándar abierto'), 'UDP 1812 / 1813',
                                  T('Encrypts only the password', 'Criptografa só a senha', 'Cifra solo la contraseña'),
                                  T('Combines authentication + authorization', 'Junta autenticação + autorização', 'Une autenticación + autorización'),
                                  T('Best for network access (802.1X, VPN, Wi-Fi)', 'Ideal para acesso à rede (802.1X, VPN, Wi-Fi)', 'Ideal para acceso a la red (802.1X, VPN, Wi-Fi)')]),
            ('TACACS+', 'teal', [T('Cisco-developed (now an RFC)', 'Criado pela Cisco (hoje RFC)', 'Creado por Cisco (hoy RFC)'), 'TCP 49',
                                 T('Encrypts the whole payload', 'Criptografa todo o conteúdo', 'Cifra todo el contenido'),
                                 T('Separates the three A\'s', 'Separa os três A', 'Separa las tres A'),
                                 T('Best for device admin (per-command control)', 'Ideal para administrar equipamentos (por comando)', 'Ideal para administrar equipos (por comando)')])]
    for j, (n, c, rows) in enumerate(cols):
        x = 40 + j * 410
        b += box(x, 280, 390, 140, c, 10) + text(x + 195, 302, n, 14, 800, C[c][1])
        for k, r in enumerate(rows):
            s = r if isinstance(r, str) else r[L]
            b += text(x + 20, 326 + k * 20, '• ' + s, 11, 600, INK, anchor='start')
    return svg(W, H, b, title)


def v2_ch14_aclplace(L):
    title = T('Where to put ACLs', 'Onde colocar as ACLs', 'Dónde colocar las ACL')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 90, 150, 90, 'blue', 10) + text(105, 118, T('Users', 'Usuários', 'Usuarios')[L], 13, 800, C['blue'][1]) + text(105, 140, '10.1.1.0/24', 11, 700, INK, mono=True)
    b += box(310, 105, 110, 60, 'green', 10) + text(365, 140, 'R1', 14, 800, C['green'][1])
    b += box(500, 105, 110, 60, 'green', 10) + text(555, 140, 'R2', 14, 800, C['green'][1])
    b += box(700, 90, 150, 90, 'violet', 10) + text(775, 118, T('Servers', 'Servidores', 'Servidores')[L], 13, 800, C['violet'][1]) + text(775, 140, '10.2.2.0/24', 11, 700, INK, mono=True)
    b += _line(180, 135, 310, 135, INK, 2.4) + _line(420, 135, 500, 135, INK, 2.4) + _line(610, 135, 700, 135, INK, 2.4)
    b += f"<circle cx='294' cy='135' r='11' fill='{C['teal'][0]}' stroke='{C['teal'][1]}' stroke-width='2.5'/>" + text(294, 139, 'E', 11, 800, C['teal'][1])
    b += f"<circle cx='626' cy='135' r='11' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='2.5'/>" + text(626, 139, 'S', 11, 800, C['amber'][1])
    b += text(300, 80, T('Extended ACL in', 'ACL estendida in', 'ACL extendida in')[L], 11, 800, C['teal'][1]) + text(620, 80, T('Standard ACL out', 'ACL padrão out', 'ACL estándar out')[L], 11, 800, C['amber'][1])
    b += box(40, 220, 390, 150, 'teal', 10) + text(235, 244, T('Extended: close to the SOURCE', 'Estendida: perto da ORIGEM', 'Extendida: cerca del ORIGEN')[L], 13, 800, C['teal'][1])
    ex = [T('Matches source, destination, protocol and ports', 'Compara origem, destino, protocolo e portas', 'Compara origen, destino, protocolo y puertos'),
          T('So it can drop unwanted traffic early', 'Então pode descartar o tráfego cedo', 'Así puede descartar el tráfico pronto'),
          T('without blocking anything else', 'sem bloquear mais nada', 'sin bloquear nada más'),
          'deny tcp 10.1.1.0 0.0.0.255 host 10.2.2.20 eq 23']
    for k, r in enumerate(ex):
        s = r if isinstance(r, str) else r[L]
        b += text(60, 272 + k * 22, s, 10 if isinstance(r, str) else 11, 700 if isinstance(r, str) else 600, INK, anchor='start', mono=isinstance(r, str))
    b += box(450, 220, 390, 150, 'amber', 10) + text(645, 244, T('Standard: close to the DESTINATION', 'Padrão: perto do DESTINO', 'Estándar: cerca del DESTINO')[L], 13, 800, C['amber'][1])
    st = [T('Matches only the source address', 'Compara só o endereço de origem', 'Compara solo la dirección de origen'),
          T('Placed near the source, it would block', 'Perto da origem, bloquearia', 'Cerca del origen, bloquearía'),
          T('that source from every destination', 'essa origem para todos os destinos', 'ese origen hacia todos los destinos'),
          'deny 10.1.1.0 0.0.0.255']
    for k, r in enumerate(st):
        s = r if isinstance(r, str) else r[L]
        b += text(470, 272 + k * 22, s, 10 if isinstance(r, str) else 11, 700 if isinstance(r, str) else 600, INK, anchor='start', mono=isinstance(r, str))
    return svg(W, H, b, title)


def v2_ch14_aclorder(L):
    title = T('How an ACL is processed: top down, first match wins', 'Como uma ACL é processada: de cima para baixo, vale a primeira', 'Cómo se procesa una ACL: de arriba abajo, gana la primera')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 18, 700)
    b += box(40, 62, 280, 46, 'blue', 10) + text(180, 82, T('Packet from 10.1.1.77', 'Pacote de 10.1.1.77', 'Paquete de 10.1.1.77')[L], 13, 800, C['blue'][1]) + text(180, 99, T('to 10.2.2.20 TCP 22', 'para 10.2.2.20 TCP 22', 'a 10.2.2.20 TCP 22')[L], 11, 700, INK)
    lines = [('10', 'deny   tcp 10.1.1.0 0.0.0.255 host 10.2.2.20 eq 23', False),
             ('20', 'permit tcp 10.1.1.0 0.0.0.255 host 10.2.2.20 eq 22', True),
             ('30', 'deny   ip  10.1.1.64 0.0.0.63 any', False),
             ('40', 'permit ip  10.1.0.0 0.0.255.255 any', False),
             ('—', T('(implicit) deny any any', '(implícito) deny any any', '(implícito) deny any any')[L], False)]
    for i, (sq, ace, hit) in enumerate(lines):
        y = 130 + i * 46
        col = 'green' if hit else ('rose' if sq == '—' else 'slate')
        b += box(40, y, 560, 36, col, 8) + text(70, y + 23, sq, 12, 800, INK, mono=True) + text(100, y + 23, ace, 11, 700, INK, anchor='start', mono=True)
        if i < 1:
            b += text(700, y + 23, T('no match: TCP 22 ≠ 23 → next', 'não combina: TCP 22 ≠ 23 → próxima', 'no coincide: TCP 22 ≠ 23 → siguiente')[L], 11, 700, MUTED)
        elif hit:
            b += text(700, y + 16, T('MATCH → permit', 'COMBINA → permit', 'COINCIDE → permit')[L], 12, 800, C['green'][1]) + text(700, y + 32, T('processing stops here', 'o processamento para aqui', 'el procesamiento se detiene aquí')[L], 11, 700, MUTED)
        else:
            b += text(700, y + 23, T('never checked for this packet', 'nunca verificada para este pacote', 'nunca se revisa para este paquete')[L], 11, 600, MUTED)
    b += text(W / 2, 382, T('Line 30 would also match 10.1.1.77 (64–127), but line 20 matched first. Order matters.', 'A linha 30 também combinaria com 10.1.1.77 (64–127), mas a 20 combinou antes. A ordem importa.', 'La línea 30 también coincidiría con 10.1.1.77 (64–127), pero la 20 coincidió antes. El orden importa.')[L], 12, 700, INK)
    b += text(W / 2, 404, T('Wildcard 0.0.0.63: 0 bits must match, 1 bits are ignored.', 'Curinga 0.0.0.63: bits 0 precisam combinar, bits 1 são ignorados.', 'Comodín 0.0.0.63: los bits 0 deben coincidir, los bits 1 se ignoran.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch14_snoop(L):
    title = T('DHCP snooping and Dynamic ARP Inspection', 'DHCP snooping e Dynamic ARP Inspection', 'DHCP snooping y Dynamic ARP Inspection')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(300, 160, 280, 70, 'green', 10) + text(440, 186, T('Access switch', 'Switch de acesso', 'Switch de acceso')[L], 14, 800, C['green'][1]) + text(440, 208, T('binding table: MAC · IP · VLAN · port', 'tabela de vínculos: MAC · IP · VLAN · porta', 'tabla de vínculos: MAC · IP · VLAN · puerto')[L], 10, 700, INK)
    b += box(340, 58, 200, 52, 'violet', 10) + text(440, 80, T('Legitimate DHCP server', 'Servidor DHCP legítimo', 'Servidor DHCP legítimo')[L], 12, 800, C['violet'][1]) + text(440, 98, T('via uplink', 'pelo uplink', 'por el enlace ascendente')[L], 10, 700, INK)
    b += _line(440, 110, 440, 160, C['green'][1], 3) + text(500, 140, T('TRUSTED', 'CONFIÁVEL', 'DE CONFIANZA')[L], 11, 800, C['green'][1])
    b += _node(140, 330, T('User PC', 'PC do usuário', 'PC del usuario')[L], 'blue', 120, 40, 11) + text(140, 366, '10.1.10.25', 10, 700, INK, mono=True)
    b += _node(440, 330, T('Rogue DHCP', 'DHCP falso', 'DHCP falso')[L], 'rose', 120, 40, 11)
    b += _node(740, 330, T('Attacker', 'Atacante', 'Atacante')[L], 'rose', 120, 40, 11) + text(740, 366, T('fake ARP for .1', 'ARP falso para .1', 'ARP falso para .1')[L], 10, 700, INK)
    for x in (140, 440, 740):
        b += f"<line x1='{x}' y1='310' x2='{300 + (x - 140) * 280 / 600}' y2='230' stroke='{LINE}' stroke-width='2'/>"
    b += text(140, 270, T('untrusted', 'não confiável', 'no confiable')[L], 10, 700, MUTED) + text(500, 280, T('untrusted', 'não confiável', 'no confiable')[L], 10, 700, MUTED) + text(740, 270, T('untrusted', 'não confiável', 'no confiable')[L], 10, 700, MUTED)
    b += text(440, 400, T('Snooping drops DHCP offers on untrusted ports ✗', 'O snooping descarta ofertas DHCP em portas não confiáveis ✗', 'El snooping descarta ofertas DHCP en puertos no confiables ✗')[L], 12, 800, C['rose'][1])
    b += text(440, 422, T('DAI drops ARP replies that don\'t match the binding table ✗', 'O DAI descarta respostas ARP que não batem com a tabela ✗', 'DAI descarta respuestas ARP que no coinciden con la tabla ✗')[L], 12, 800, C['rose'][1])
    return svg(W, H, b, title)


def v2_ch14_dot1x(L):
    title = T('802.1X: three roles', '802.1X: três papéis', '802.1X: tres roles')[L]
    W, H = 880, 380; b = text(W / 2, 30, title, 19, 700)
    roles = [(130, T('Supplicant', 'Suplicante', 'Suplicante'), T('laptop or phone', 'notebook ou telefone', 'portátil o teléfono'), 'blue'),
             (440, T('Authenticator', 'Autenticador', 'Autenticador'), T('switch or wireless AP/WLC', 'switch ou AP/WLC sem fio', 'switch o AP/WLC inalámbrico'), 'green'),
             (750, T('Authentication server', 'Servidor de autenticação', 'Servidor de autenticación'), T('RADIUS (e.g. ISE)', 'RADIUS (ex.: ISE)', 'RADIUS (p. ej., ISE)'), 'violet')]
    for x, n, d, c in roles:
        b += box(x - 105, 70, 210, 70, c, 10) + text(x, 98, n[L], 14, 800, C[c][1]) + text(x, 120, d[L], 11, 700, INK)
    b += arrow(237, 105, 333, 105) + arrow(333, 120, 237, 120) + arrow(547, 105, 643, 105) + arrow(643, 120, 547, 120)
    b += text(285, 160, 'EAPoL', 12, 800, C['blue'][1]) + text(595, 160, T('EAP in RADIUS', 'EAP no RADIUS', 'EAP en RADIUS')[L], 12, 800, C['violet'][1])
    st = [T('1  Port starts unauthorized: only EAPoL frames are allowed', '1  A porta começa não autorizada: só quadros EAPoL passam', '1  El puerto empieza sin autorizar: solo pasan tramas EAPoL'),
          T('2  The switch relays the user\'s credentials or certificate to RADIUS', '2  O switch repassa as credenciais ou o certificado ao RADIUS', '2  El switch reenvía las credenciales o el certificado a RADIUS'),
          T('3  Access-Accept: the port opens (and may get a VLAN or ACL)', '3  Access-Accept: a porta abre (e pode receber uma VLAN ou ACL)', '3  Access-Accept: el puerto se abre (y puede recibir una VLAN o ACL)'),
          T('4  Devices without a supplicant (printers): MAC Authentication Bypass', '4  Dispositivos sem suplicante (impressoras): MAC Authentication Bypass', '4  Dispositivos sin suplicante (impresoras): MAC Authentication Bypass')]
    for i, s in enumerate(st):
        b += text(110, 210 + i * 34, s[L], 13, 700, INK, anchor='start')
    return svg(W, H, b, title)


FIGS.update({'v2-ch14-aaa': v2_ch14_aaa, 'v2-ch14-aclplace': v2_ch14_aclplace, 'v2-ch14-aclorder': v2_ch14_aclorder, 'v2-ch14-snoop': v2_ch14_snoop, 'v2-ch14-dot1x': v2_ch14_dot1x})


# ---------- Chapter 15: VPNs, WAN, SD-WAN, SASE ----------
def v2_ch15_wan(L):
    title = T('WAN connection options for a branch', 'Opções de conexão WAN para uma filial', 'Opciones de conexión WAN para una sucursal')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 175, 150, 70, 'blue', 10) + text(105, 203, T('Branch', 'Filial', 'Sucursal')[L], 14, 800, C['blue'][1]) + text(105, 224, T('edge router', 'roteador de borda', 'router de borde')[L], 11, 700, INK)
    b += box(700, 175, 150, 70, 'violet', 10) + text(775, 203, T('Head office / DC', 'Matriz / DC', 'Sede / CPD')[L], 13, 800, C['violet'][1]) + text(775, 224, T('or cloud', 'ou nuvem', 'o nube')[L], 11, 700, INK)
    rows = [('amber', T('MPLS L3VPN', 'MPLS L3VPN', 'MPLS L3VPN'), T('private, SLA, provider routes your prefixes', 'privado, SLA, o provedor roteia seus prefixos', 'privado, SLA, el proveedor enruta tus prefijos')),
            ('teal', T('Metro Ethernet', 'Metro Ethernet', 'Metro Ethernet'), T('E-Line / E-LAN: looks like one big switch', 'E-Line / E-LAN: parece um grande switch', 'E-Line / E-LAN: parece un gran switch')),
            ('green', T('Broadband + VPN', 'Banda larga + VPN', 'Banda ancha + VPN'), T('fiber, cable, DSL: cheap, no SLA, encrypt it', 'fibra, cabo, DSL: barato, sem SLA, criptografe', 'fibra, cable, DSL: barato, sin SLA, cífralo')),
            ('rose', T('4G / 5G cellular', '4G / 5G celular', '4G / 5G celular'), T('backup or quick deployment', 'backup ou instalação rápida', 'respaldo o despliegue rápido')),
            ('slate', T('Satellite (GEO / LEO)', 'Satélite (GEO / LEO)', 'Satélite (GEO / LEO)'), T('remote sites; LEO ~25–60 ms, GEO ~600 ms RTT', 'locais remotos; LEO ~25–60 ms, GEO ~600 ms RTT', 'sitios remotos; LEO ~25–60 ms, GEO ~600 ms RTT'))]
    for i, (c, n, d) in enumerate(rows):
        y = 70 + i * 66
        b += box(250, y, 380, 54, c, 10) + text(440, y + 22, n[L], 13, 800, C[c][1]) + text(440, y + 41, d[L], 10, 600, INK)
        b += f"<line x1='180' y1='210' x2='250' y2='{y + 27}' stroke='{LINE}' stroke-width='1.8'/>" + f"<line x1='630' y1='{y + 27}' x2='700' y2='210' stroke='{LINE}' stroke-width='1.8'/>"
    b += text(W / 2, 425, T('Most branches combine two: a primary link and a different-technology backup.', 'A maioria das filiais combina dois: um enlace principal e um backup de outra tecnologia.', 'La mayoría de las sucursales combina dos: un enlace principal y un respaldo de otra tecnología.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch15_vpns(L):
    title = T('Site-to-site and remote-access VPNs', 'VPNs site-to-site e de acesso remoto', 'VPN de sitio a sitio y de acceso remoto')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    b += f"<ellipse cx='440' cy='175' rx='130' ry='62' fill='{C['slate'][0]}' stroke='{C['slate'][1]}' stroke-width='2'/>" + text(440, 180, 'Internet', 15, 800, INK)
    b += box(40, 70, 170, 64, 'blue', 10) + text(125, 96, T('Branch LAN', 'LAN da filial', 'LAN de la sucursal')[L], 13, 800, C['blue'][1]) + text(125, 116, '10.10.0.0/16', 11, 700, INK, mono=True)
    b += box(670, 70, 170, 64, 'violet', 10) + text(755, 96, T('HQ LAN', 'LAN da matriz', 'LAN de la sede')[L], 13, 800, C['violet'][1]) + text(755, 116, '10.1.0.0/16', 11, 700, INK, mono=True)
    b += box(40, 230, 170, 64, 'green', 10) + text(125, 256, T('Remote worker', 'Trabalhador remoto', 'Teletrabajador')[L], 13, 800, C['green'][1]) + text(125, 276, T('VPN client', 'cliente VPN', 'cliente VPN')[L], 11, 700, INK)
    b += f"<path d='M210 102 Q440 40 670 102' fill='none' stroke='{C['amber'][1]}' stroke-width='5' stroke-dasharray='10 6'/>"
    b += text(440, 66, T('Site-to-site IPsec tunnel (router to router)', 'Túnel IPsec site-to-site (roteador a roteador)', 'Túnel IPsec de sitio a sitio (router a router)')[L], 12, 800, C['amber'][1])
    b += f"<path d='M210 262 Q470 300 690 134' fill='none' stroke='{C['teal'][1]}' stroke-width='5' stroke-dasharray='10 6'/>"
    b += text(530, 300, T('Remote-access VPN (IPsec/IKEv2 or TLS)', 'VPN de acesso remoto (IPsec/IKEv2 ou TLS)', 'VPN de acceso remoto (IPsec/IKEv2 o TLS)')[L], 12, 800, C['teal'][1])
    b += box(40, 330, 390, 74, 'teal', 10) + text(235, 354, T('Full tunnel', 'Túnel completo', 'Túnel completo')[L], 13, 800, C['teal'][1]) + text(235, 376, T('all traffic goes to HQ, including internet', 'todo o tráfego vai à matriz, inclusive internet', 'todo el tráfico va a la sede, incluido internet')[L], 11, 600, INK)
    b += box(450, 330, 390, 74, 'amber', 10) + text(645, 354, T('Split tunnel', 'Split tunnel', 'Túnel dividido')[L], 13, 800, C['amber'][1]) + text(645, 376, T('only company prefixes use the tunnel', 'só os prefixos da empresa usam o túnel', 'solo los prefijos de la empresa usan el túnel')[L], 11, 600, INK)
    return svg(W, H, b, title)


def v2_ch15_esp(L):
    title = T('ESP transport mode and tunnel mode', 'ESP em modo transporte e modo túnel', 'ESP en modo transporte y modo túnel')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    def seg(x, y, w, lab, col, sub=None):
        s = box(x, y, w, 46, col, 6) + text(x + w / 2, y + (20 if sub else 28), lab, 11, 800, C[col][1] if col != 'slate' else INK)
        if sub: s += text(x + w / 2, y + 37, sub, 9, 700, MUTED)
        return s
    b += text(40, 74, T('Original packet', 'Pacote original', 'Paquete original')[L], 12, 800, INK, anchor='start')
    b += seg(220, 52, 110, 'IP', 'slate', '10.10.1.5 → 10.1.2.9') + seg(330, 52, 110, 'TCP', 'slate') + seg(440, 52, 220, T('Data', 'Dados', 'Datos')[L], 'slate')
    b += text(40, 154, T('Transport mode', 'Modo transporte', 'Modo transporte')[L], 12, 800, INK, anchor='start') + text(40, 172, T('host to host', 'host a host', 'host a host')[L], 10, 600, MUTED, anchor='start')
    b += seg(160, 132, 90, 'IP', 'slate') + seg(250, 132, 80, 'ESP', 'amber') + seg(330, 132, 90, 'TCP', 'green') + seg(420, 132, 190, T('Data', 'Dados', 'Datos')[L], 'green') + seg(610, 132, 80, T('ESP trl', 'ESP trl', 'ESP trl')[L], 'amber') + seg(690, 132, 80, 'ICV', 'rose')
    b += text(40, 244, T('Tunnel mode', 'Modo túnel', 'Modo túnel')[L], 12, 800, INK, anchor='start') + text(40, 262, T('gateway to gateway', 'gateway a gateway', 'gateway a gateway')[L], 10, 600, MUTED, anchor='start')
    b += seg(160, 222, 90, T('New IP', 'IP novo', 'IP nuevo')[L], 'violet') + text(205, 214, '192.0.2.1 → 203.0.113.1', 9, 700, MUTED) + seg(250, 222, 70, 'ESP', 'amber') + seg(320, 222, 80, 'IP', 'green') + seg(400, 222, 70, 'TCP', 'green') + seg(470, 222, 140, T('Data', 'Dados', 'Datos')[L], 'green') + seg(610, 222, 80, T('ESP trl', 'ESP trl', 'ESP trl')[L], 'amber') + seg(690, 222, 80, 'ICV', 'rose')
    b += f"<rect x='320' y='278' width='370' height='8' fill='{C['green'][1]}'/>" + text(505, 304, T('encrypted', 'criptografado', 'cifrado')[L], 11, 800, C['green'][1])
    b += f"<rect x='250' y='316' width='440' height='8' fill='{C['amber'][1]}'/>" + text(470, 342, T('authenticated (integrity)', 'autenticado (integridade)', 'autenticado (integridad)')[L], 11, 800, C['amber'][1])
    b += text(W / 2, 380, T('Tunnel mode hides the private addresses; with NAT-T, a UDP 4500 header sits between the new IP and ESP.', 'O modo túnel esconde os endereços privados; com NAT-T, um cabeçalho UDP 4500 fica entre o IP novo e o ESP.', 'El modo túnel oculta las direcciones privadas; con NAT-T, un encabezado UDP 4500 va entre la IP nueva y ESP.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch15_sdwan(L):
    title = T('SD-WAN: controllers, edges and application-aware paths', 'SD-WAN: controladores, edges e caminhos por aplicação', 'SD-WAN: controladores, edges y caminos según la aplicación')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 18, 700)
    ctl = [(180, T('Orchestrator', 'Orquestrador', 'Orquestador'), T('onboarding, ZTP', 'integração, ZTP', 'alta, ZTP')),
           (440, T('Management', 'Gerência', 'Gestión'), T('GUI, policy, monitoring', 'GUI, política, monitoramento', 'GUI, política, supervisión')),
           (700, T('Control', 'Controle', 'Control'), T('routes, keys, policy', 'rotas, chaves, política', 'rutas, claves, política'))]
    for x, n, d in ctl:
        b += box(x - 100, 56, 200, 56, 'violet', 10) + text(x, 80, n[L], 13, 800, C['violet'][1]) + text(x, 99, d[L], 10, 700, INK)
    b += text(W / 2, 130, T('Control plane (cloud or on premises)', 'Plano de controle (nuvem ou local)', 'Plano de control (nube o local)')[L], 11, 700, MUTED)
    b += box(40, 230, 170, 70, 'blue', 10) + text(125, 258, T('Branch edge', 'Edge da filial', 'Edge de sucursal')[L], 13, 800, C['blue'][1]) + text(125, 278, T('SD-WAN router', 'roteador SD-WAN', 'router SD-WAN')[L], 10, 700, INK)
    b += box(670, 230, 170, 70, 'blue', 10) + text(755, 258, T('DC / hub edge', 'Edge do DC / hub', 'Edge del CPD / hub')[L], 13, 800, C['blue'][1]) + text(755, 278, T('SD-WAN router', 'roteador SD-WAN', 'router SD-WAN')[L], 10, 700, INK)
    paths = [(200, 'amber', 'MPLS', T('voice, video: lowest jitter', 'voz, vídeo: menor jitter', 'voz, video: menor jitter')),
             (265, 'green', T('Internet', 'Internet', 'Internet'), T('SaaS, bulk: cheap bandwidth', 'SaaS, volume: banda barata', 'SaaS, masivo: ancho de banda barato')),
             (330, 'rose', '5G', T('failover when both degrade', 'failover se os dois degradarem', 'conmutación si ambos se degradan'))]
    for y, c, n, d in paths:
        b += f"<path d='M210 265 C330 {y} 550 {y} 670 265' fill='none' stroke='{C[c][1]}' stroke-width='3.5' stroke-dasharray='9 5'/>"
        b += text(440, {200: 192, 265: 250, 330: 340}[y], (n if isinstance(n, str) else n[L]) + ' · ' + d[L], 11, 800, C[c][1])
    for x in (125, 755):
        b += f"<line x1='{x}' y1='230' x2='440' y2='142' stroke='{C['violet'][1]}' stroke-width='1.5' stroke-dasharray='3 4'/>"
    b += text(W / 2, 395, T('Encrypted overlay tunnels run over every transport; the edges measure loss, latency and jitter', 'Túneis overlay criptografados rodam sobre cada transporte; os edges medem perda, latência e jitter', 'Túneles overlay cifrados funcionan sobre cada transporte; los edges miden pérdida, latencia y jitter')[L], 11, 700, MUTED)
    b += text(W / 2, 415, T('and steer each application to a path that meets its policy.', 'e direcionam cada aplicação para um caminho que atenda à política.', 'y dirigen cada aplicación por un camino que cumpla su política.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch15_sase(L):
    title = T('SASE: networking and security delivered from the cloud', 'SASE: rede e segurança entregues pela nuvem', 'SASE: red y seguridad entregadas desde la nube')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    users = [(90, T('Office', 'Escritório', 'Oficina')), (240, T('Home', 'Casa', 'Casa')), (390, T('Travel', 'Viagem', 'Viaje'))]
    for y, n in [(110, users[0][1]), (200, users[1][1]), (290, users[2][1])]:
        b += _node(100, y, n[L], 'blue', 120, 40, 12) + _line(160, y, 300, 200, LINE, 1.8)
    b += box(300, 70, 280, 260, 'teal', 14) + text(440, 96, T('SASE cloud edge', 'Borda de nuvem SASE', 'Borde de nube SASE')[L], 14, 800, C['teal'][1])
    b += box(320, 110, 240, 40, 'green', 8) + text(440, 135, T('SD-WAN (network)', 'SD-WAN (rede)', 'SD-WAN (red)')[L], 12, 800, C['green'][1])
    b += text(440, 172, T('SSE (security service edge):', 'SSE (security service edge):', 'SSE (security service edge):')[L], 11, 800, INK)
    sse = ['SWG', 'CASB', 'ZTNA', 'FWaaS']
    for i, s in enumerate(sse):
        x = 320 + (i % 2) * 124; y = 186 + (i // 2) * 60
        b += box(x, y, 116, 48, 'amber', 8) + text(x + 58, y + 30, s, 13, 800, C['amber'][1])
    dests = [(110, T('Internet / SaaS', 'Internet / SaaS', 'Internet / SaaS')), (200, T('Public cloud', 'Nuvem pública', 'Nube pública')), (290, T('Private apps (DC)', 'Apps privados (DC)', 'Apps privadas (CPD)'))]
    for y, n in dests:
        b += _line(580, 200, 700, y, LINE, 1.8) + _node(770, y, n[L], 'violet', 150, 40, 11)
    defs = [T('SWG: filters web traffic', 'SWG: filtra o tráfego web', 'SWG: filtra el tráfico web'),
            T('CASB: controls SaaS use and data', 'CASB: controla o uso e os dados de SaaS', 'CASB: controla el uso y los datos de SaaS'),
            T('ZTNA: per-app access after identity check', 'ZTNA: acesso por app após checar a identidade', 'ZTNA: acceso por app tras comprobar la identidad'),
            T('FWaaS: firewall as a cloud service', 'FWaaS: firewall como serviço de nuvem', 'FWaaS: firewall como servicio en la nube')]
    for i, d in enumerate(defs):
        b += text(60 + (i % 2) * 420, 362 + (i // 2) * 24, d[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


FIGS.update({'v2-ch15-wan': v2_ch15_wan, 'v2-ch15-vpns': v2_ch15_vpns, 'v2-ch15-esp': v2_ch15_esp, 'v2-ch15-sdwan': v2_ch15_sdwan, 'v2-ch15-sase': v2_ch15_sase})


# ---------- Chapter 16: Network operations and monitoring ----------
def v2_ch16_snmp(L):
    title = T('SNMP: managers poll agents; agents send traps', 'SNMP: gerentes consultam agentes; agentes enviam traps', 'SNMP: los gestores consultan a los agentes; los agentes envían traps')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 18, 700)
    b += box(40, 130, 220, 90, 'violet', 12) + text(150, 160, T('SNMP manager (NMS)', 'Gerente SNMP (NMS)', 'Gestor SNMP (NMS)')[L], 13, 800, C['violet'][1]) + text(150, 182, '10.0.0.50', 11, 700, INK, mono=True) + text(150, 202, T('graphs, alerts', 'gráficos, alertas', 'gráficas, alertas')[L], 10, 700, MUTED)
    b += box(560, 110, 280, 130, 'green', 12) + text(700, 136, T('Agent on router R1', 'Agente no roteador R1', 'Agente en el router R1')[L], 13, 800, C['green'][1])
    b += box(580, 150, 240, 74, 'slate', 8) + text(700, 170, 'MIB', 12, 800, INK)
    b += text(700, 190, 'ifInOctets 1.3.6.1.2.1.2.2.1.10', 9, 700, INK, mono=True) + text(700, 208, 'sysUpTime 1.3.6.1.2.1.1.3', 9, 700, INK, mono=True)
    msgs = [(120, T('Get / GetNext / GetBulk → (UDP 161)', 'Get / GetNext / GetBulk → (UDP 161)', 'Get / GetNext / GetBulk → (UDP 161)'), True),
            (150, T('← Response', '← Response', '← Response'), False),
            (180, T('Set → (change a value)', 'Set → (altera um valor)', 'Set → (cambia un valor)'), True),
            (210, T('← Trap / Inform (UDP 162)', '← Trap / Inform (UDP 162)', '← Trap / Inform (UDP 162)'), False)]
    for y, m, right in msgs:
        b += (arrow(262, y + 5, 558, y + 5) if right else arrow(558, y + 5, 262, y + 5)) + text(410, y - 1, m[L], 10, 700, INK)
    vers = [('v1', 'rose', T('community string in clear text', 'community string em texto puro', 'community string en texto plano')),
            ('v2c', 'amber', T('adds GetBulk and Inform; still a clear-text community', 'acrescenta GetBulk e Inform; community ainda em texto puro', 'añade GetBulk e Inform; community aún en texto plano')),
            ('v3', 'green', T('users; noAuthNoPriv, authNoPriv, authPriv (authentication + encryption)', 'usuários; noAuthNoPriv, authNoPriv, authPriv (autenticação + criptografia)', 'usuarios; noAuthNoPriv, authNoPriv, authPriv (autenticación + cifrado)'))]
    for i, (v, c, d) in enumerate(vers):
        y = 280 + i * 46
        b += box(40, y, 80, 36, c, 8) + text(80, y + 23, v, 13, 800, C[c][1]) + text(140, y + 23, d[L], 12, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v2_ch16_syslog(L):
    title = T('Syslog severity levels', 'Níveis de severidade do syslog', 'Niveles de gravedad de syslog')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    lv = [('0', 'Emergency', T('system unusable', 'sistema inutilizável', 'sistema inutilizable'), 'rose'),
          ('1', 'Alert', T('immediate action needed', 'ação imediata necessária', 'se requiere acción inmediata'), 'rose'),
          ('2', 'Critical', T('critical condition', 'condição crítica', 'condición crítica'), 'rose'),
          ('3', 'Error', T('error condition', 'condição de erro', 'condición de error'), 'amber'),
          ('4', 'Warning', T('warning condition', 'condição de aviso', 'condición de advertencia'), 'amber'),
          ('5', 'Notice', T('normal but significant (e.g. interface up/down)', 'normal mas significativo (ex.: interface up/down)', 'normal pero significativo (p. ej., interfaz up/down)'), 'teal'),
          ('6', 'Informational', T('informational messages', 'mensagens informativas', 'mensajes informativos'), 'teal'),
          ('7', 'Debugging', T('debug output', 'saída de debug', 'salida de depuración'), 'slate')]
    for i, (n, name, d, c) in enumerate(lv):
        y = 58 + i * 42
        b += box(60, y, 60, 34, c, 8) + text(90, y + 22, n, 15, 800, C[c][1] if c != 'slate' else INK)
        b += text(140, y + 22, name, 14, 800, INK, anchor='start') + text(300, y + 22, d[L], 12, 600, MUTED, anchor='start')
    b += box(640, 58, 200, 330, 'blue', 12) + text(740, 84, T('logging trap 5', 'logging trap 5', 'logging trap 5')[L], 13, 800, C['blue'][1], mono=True)
    b += text(740, 112, T('sends levels', 'envia os níveis', 'envía los niveles')[L], 11, 700, INK) + text(740, 132, T('0 to 5', '0 a 5', '0 a 5')[L], 18, 800, C['blue'][1])
    b += text(740, 158, T('to the syslog server', 'ao servidor syslog', 'al servidor syslog')[L], 11, 700, INK) + text(740, 178, 'UDP 514', 11, 800, INK, mono=True)
    b += text(740, 230, T('Lower number =', 'Número menor =', 'Número menor =')[L], 12, 800, INK) + text(740, 250, T('more severe', 'mais grave', 'más grave')[L], 12, 800, C['rose'][1])
    b += text(740, 300, T('Mnemonic:', 'Mnemônico:', 'Regla:')[L], 11, 800, INK) + text(740, 320, '"Every Awesome Cisco', 10, 700, MUTED) + text(740, 336, 'Engineer Will Need', 10, 700, MUTED) + text(740, 352, 'Ice-cream Daily"', 10, 700, MUTED)
    b += text(W / 2, 418, T('Choosing a level includes every more severe level above it.', 'Escolher um nível inclui todos os níveis mais graves acima dele.', 'Elegir un nivel incluye todos los niveles más graves por encima.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch16_flow(L):
    title = T('NetFlow / IPFIX: who talked to whom, and how much', 'NetFlow / IPFIX: quem falou com quem, e quanto', 'NetFlow / IPFIX: quién habló con quién, y cuánto')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 18, 700)
    b += _node(90, 120, 'PC 10.1.1.25', 'blue', 150, 40, 11) + _node(790, 120, T('Server', 'Servidor', 'Servidor')[L] + ' 10.2.2.20', 'violet', 170, 40, 11)
    b += box(360, 90, 160, 60, 'green', 10) + text(440, 116, T('Router (exporter)', 'Roteador (exportador)', 'Router (exportador)')[L], 12, 800, C['green'][1]) + text(440, 136, T('flow cache', 'cache de fluxos', 'caché de flujos')[L], 10, 700, INK)
    b += _line(165, 120, 360, 120, INK, 2.4) + _line(520, 120, 705, 120, INK, 2.4)
    b += box(360, 300, 160, 60, 'violet', 10) + text(440, 326, T('Collector / analyzer', 'Coletor / analisador', 'Colector / analizador')[L], 12, 800, C['violet'][1]) + text(440, 346, '10.0.0.60', 10, 700, INK, mono=True)
    b += arrow(440, 152, 440, 298) + text(430, 262, T('flow records (UDP)', 'registros de fluxo (UDP)', 'registros de flujo (UDP)')[L], 11, 800, INK, anchor='end')
    keys = [T('Key fields (define a flow):', 'Campos-chave (definem um fluxo):', 'Campos clave (definen un flujo):'), 'src 10.1.1.25  dst 10.2.2.20', 'TCP  51515 → 443', T('ToS/DSCP · input interface', 'ToS/DSCP · interface de entrada', 'ToS/DSCP · interfaz de entrada')]
    for i, k in enumerate(keys):
        s = k if isinstance(k, str) else k[L]
        b += text(40, 200 + i * 22, s, 11, 800 if i == 0 else 700, INK, anchor='start', mono=isinstance(k, str))
    rec = [T('Counted per flow:', 'Contado por fluxo:', 'Contado por flujo:'), T('packets, bytes', 'pacotes, bytes', 'paquetes, bytes'), T('start and end time', 'início e fim', 'inicio y fin'), T('TCP flags', 'flags TCP', 'flags TCP')]
    for i, k in enumerate(rec):
        b += text(640, 200 + i * 22, k[L], 11, 800 if i == 0 else 700, INK, anchor='start')
    b += text(W / 2, 396, T('Uses: top talkers, capacity planning, billing, spotting scans and DDoS', 'Usos: maiores consumidores, planejamento de capacidade, cobrança, detecção de varreduras e DDoS', 'Usos: mayores consumidores, planificación de capacidad, facturación, detección de escaneos y DDoS')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch16_nines(L):
    title = T('Availability and allowed downtime', 'Disponibilidade e indisponibilidade permitida', 'Disponibilidad e indisponibilidad permitida')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('99%', T('3.65 days', '3,65 dias', '3,65 días'), T('7.3 hours', '7,3 horas', '7,3 horas'), 1.0),
            ('99.9%', T('8.76 hours', '8,76 horas', '8,76 horas'), T('43.8 minutes', '43,8 minutos', '43,8 minutos'), 0.62),
            ('99.99%', T('52.6 minutes', '52,6 minutos', '52,6 minutos'), T('4.4 minutes', '4,4 minutos', '4,4 minutos'), 0.34),
            ('99.999%', T('5.3 minutes', '5,3 minutos', '5,3 minutos'), T('26 seconds', '26 segundos', '26 segundos'), 0.12)]
    b += text(110, 72, T('Availability', 'Disponibilidade', 'Disponibilidad')[L], 12, 800, MUTED) + text(330, 72, T('Downtime per year', 'Parado por ano', 'Caída por año')[L], 12, 800, MUTED) + text(720, 72, T('per month', 'por mês', 'por mes')[L], 12, 800, MUTED)
    for i, (a, y1, m, w) in enumerate(rows):
        y = 88 + i * 50
        a2 = a if L == 0 else a.replace('.', ',')
        b += text(110, y + 24, a2, 15, 800, C['blue'][1]) + box(200, y + 6, 360 * w, 28, 'rose', 6) + text(210 + 360 * w, y + 25, y1[L], 12, 800, INK, anchor='start') + text(720, y + 25, m[L], 12, 700, INK)
    b += box(40, 300, 800, 100, 'teal', 12)
    b += text(440, 328, T('Availability = MTBF ÷ (MTBF + MTTR)', 'Disponibilidade = MTBF ÷ (MTBF + MTTR)', 'Disponibilidad = MTBF ÷ (MTBF + MTTR)')[L], 15, 800, C['teal'][1])
    b += text(440, 354, T('MTBF: mean time between failures · MTTR: mean time to repair', 'MTBF: tempo médio entre falhas · MTTR: tempo médio para reparo', 'MTBF: tiempo medio entre fallos · MTTR: tiempo medio de reparación')[L], 12, 700, INK)
    b += text(440, 380, T('Example: MTBF 2,000 h, MTTR 4 h → 2000 ÷ 2004 = 99.80%', 'Exemplo: MTBF 2.000 h, MTTR 4 h → 2000 ÷ 2004 = 99,80%', 'Ejemplo: MTBF 2000 h, MTTR 4 h → 2000 ÷ 2004 = 99,80%')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch16_change(L):
    title = T('A change management process', 'Um processo de gestão de mudanças', 'Un proceso de gestión de cambios')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [(T('Request', 'Solicitação', 'Solicitud'), T('RFC: what, why, risk', 'RFC: o quê, por quê, risco', 'RFC: qué, por qué, riesgo'), 'blue'),
             (T('Assess', 'Avaliação', 'Evaluación'), T('impact, test, rollback plan', 'impacto, teste, plano de volta', 'impacto, prueba, plan de vuelta atrás'), 'violet'),
             (T('Approve', 'Aprovação', 'Aprobación'), T('CAB or change owner', 'CAB ou dono da mudança', 'CAB o responsable del cambio'), 'amber'),
             (T('Implement', 'Implementação', 'Implantación'), T('in the maintenance window', 'na janela de manutenção', 'en la ventana de mantenimiento'), 'green'),
             (T('Verify', 'Verificação', 'Verificación'), T('tests pass, or roll back', 'testes passam, ou volta atrás', 'las pruebas pasan, o vuelta atrás'), 'teal'),
             (T('Close', 'Encerramento', 'Cierre'), T('update docs, review', 'atualizar docs, revisar', 'actualizar docs, revisar'), 'slate')]
    for i, (n, d, c) in enumerate(steps):
        x = 30 + i * 140
        b += box(x, 80, 125, 90, c, 10) + text(x + 62, 112, n[L], 13, 800, C[c][1] if c != 'slate' else INK) + text(x + 62, 140, d[L], 9, 700, INK, wrapn=18)
        if i < 5:
            b += arrow(x + 125, 125, x + 140, 125)
    typ = [('green', T('Standard', 'Padrão', 'Estándar'), T('pre-approved, low risk, repeatable (add a VLAN to a port)', 'pré-aprovada, baixo risco, repetível (pôr uma VLAN numa porta)', 'preaprobado, bajo riesgo, repetible (asignar una VLAN a un puerto)')),
           ('amber', T('Normal', 'Normal', 'Normal'), T('assessed and approved before the window (core upgrade)', 'avaliada e aprovada antes da janela (atualizar o núcleo)', 'evaluado y aprobado antes de la ventana (actualizar el núcleo)')),
           ('rose', T('Emergency', 'Emergencial', 'De emergencia'), T('fix an outage now, approve fast, document after', 'corrigir uma queda já, aprovar rápido, documentar depois', 'arreglar una caída ya, aprobar rápido, documentar después'))]
    for i, (c, n, d) in enumerate(typ):
        y = 210 + i * 54
        b += box(40, y, 160, 42, c, 8) + text(120, y + 27, n[L], 13, 800, C[c][1]) + text(220, y + 27, d[L], 12, 700, INK, anchor='start')
    return svg(W, H, b, title)


FIGS.update({'v2-ch16-snmp': v2_ch16_snmp, 'v2-ch16-syslog': v2_ch16_syslog, 'v2-ch16-flow': v2_ch16_flow, 'v2-ch16-nines': v2_ch16_nines, 'v2-ch16-change': v2_ch16_change})


# ---------- Chapter 17: Automation, programmability and AI ----------
def v2_ch17_planes(L):
    title = T('Traditional and controller-based networking', 'Redes tradicionais e baseadas em controlador', 'Redes tradicionales y basadas en controlador')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += text(210, 66, T('Traditional: every device decides alone', 'Tradicional: cada equipamento decide sozinho', 'Tradicional: cada equipo decide solo')[L], 12, 800, INK)
    for i in range(3):
        x = 40 + i * 120
        b += box(x, 84, 100, 150, 'slate', 8)
        b += box(x + 8, 92, 84, 38, 'violet', 6) + text(x + 50, 116, T('Mgmt', 'Gerência', 'Gestión')[L], 10, 800, C['violet'][1])
        b += box(x + 8, 136, 84, 38, 'amber', 6) + text(x + 50, 160, T('Control', 'Controle', 'Control')[L], 10, 800, C['amber'][1])
        b += box(x + 8, 180, 84, 38, 'green', 6) + text(x + 50, 204, T('Data', 'Dados', 'Datos')[L], 10, 800, C['green'][1])
    b += text(210, 258, T('configured one by one (CLI/SSH)', 'configurados um a um (CLI/SSH)', 'configurados uno a uno (CLI/SSH)')[L], 11, 700, MUTED)
    b += text(660, 66, T('Controller-based (SDN)', 'Baseada em controlador (SDN)', 'Basada en controlador (SDN)')[L], 12, 800, INK)
    b += box(540, 80, 240, 36, 'blue', 8) + text(660, 103, T('Apps, scripts, GUI', 'Apps, scripts, GUI', 'Apps, scripts, GUI')[L], 11, 800, C['blue'][1])
    b += arrow(660, 116, 660, 140) + text(752, 133, T('northbound API (REST)', 'API northbound (REST)', 'API northbound (REST)')[L], 10, 700, MUTED)
    b += box(540, 142, 240, 50, 'violet', 10) + text(660, 164, T('Controller', 'Controlador', 'Controlador')[L], 13, 800, C['violet'][1]) + text(660, 182, T('management + central control', 'gerência + controle central', 'gestión + control central')[L], 10, 700, INK)
    for i in range(3):
        x = 520 + i * 100
        b += arrow(660, 192, x + 40, 240) + box(x, 242, 80, 44, 'green', 8) + text(x + 40, 268, T('Data', 'Dados', 'Datos')[L], 11, 800, C['green'][1])
    b += text(770, 222, T('southbound', 'southbound', 'southbound')[L], 10, 700, MUTED)
    b += text(660, 308, 'NETCONF · RESTCONF · gNMI · SSH · OpenFlow', 10, 700, MUTED, mono=True)
    pl = [('violet', T('Management plane', 'Plano de gerência', 'Plano de gestión'), T('how we configure and monitor (SSH, SNMP, APIs)', 'como configuramos e monitoramos (SSH, SNMP, APIs)', 'cómo configuramos y supervisamos (SSH, SNMP, API)')),
          ('amber', T('Control plane', 'Plano de controle', 'Plano de control'), T('decides where traffic goes (OSPF, STP, ARP)', 'decide para onde o tráfego vai (OSPF, STP, ARP)', 'decide adónde va el tráfico (OSPF, STP, ARP)')),
          ('green', T('Data plane', 'Plano de dados', 'Plano de datos'), T('forwards each packet or frame (tables, ACLs)', 'encaminha cada pacote ou quadro (tabelas, ACLs)', 'reenvía cada paquete o trama (tablas, ACL)'))]
    for i, (c, n, d) in enumerate(pl):
        y = 336 + i * 32
        b += box(40, y, 180, 26, c, 6) + text(130, y + 18, n[L], 11, 800, C[c][1]) + text(236, y + 18, d[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v2_ch17_rest(L):
    title = T('REST APIs: HTTP verbs, CRUD and status codes', 'APIs REST: verbos HTTP, CRUD e códigos de status', 'API REST: verbos HTTP, CRUD y códigos de estado')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 18, 700)
    b += box(40, 60, 380, 90, 'blue', 10) + text(230, 82, T('Request', 'Requisição', 'Solicitud')[L], 13, 800, C['blue'][1])
    b += text(60, 106, 'GET https://ctrl.example.com/api/v1/devices', 10, 700, INK, anchor='start', mono=True) + text(60, 124, 'Accept: application/json', 10, 700, MUTED, anchor='start', mono=True) + text(60, 140, 'X-Auth-Token: eyJh...', 10, 700, MUTED, anchor='start', mono=True)
    b += box(460, 60, 380, 90, 'green', 10) + text(650, 82, T('Response', 'Resposta', 'Respuesta')[L], 13, 800, C['green'][1])
    b += text(480, 106, 'HTTP/1.1 200 OK', 10, 700, INK, anchor='start', mono=True) + text(480, 124, 'Content-Type: application/json', 10, 700, MUTED, anchor='start', mono=True) + text(480, 140, '[{"hostname": "SW1", ...}]', 10, 700, MUTED, anchor='start', mono=True)
    b += arrow(420, 95, 458, 95) + arrow(458, 118, 420, 118)
    rows = [('Create', 'POST', 'amber'), ('Read', 'GET', 'blue'), ('Update', 'PUT / PATCH', 'violet'), ('Delete', 'DELETE', 'rose')]
    b += text(160, 184, 'CRUD', 12, 800, MUTED) + text(320, 184, 'HTTP', 12, 800, MUTED)
    for i, (c, h, col) in enumerate(rows):
        y = 196 + i * 46
        b += box(90, y, 140, 36, col, 8) + text(160, y + 23, c, 13, 800, C[col][1]) + arrow(232, y + 18, 258, y + 18) + box(260, y, 140, 36, col, 8) + text(330, y + 23, h, 12, 800, INK, mono=True)
    codes = [('200', 'OK'), ('201', 'Created'), ('204', 'No Content'), ('400', 'Bad Request'), ('401', 'Unauthorized'), ('403', 'Forbidden'), ('404', 'Not Found'), ('500', 'Internal Server Error')]
    b += text(650, 184, T('Status codes', 'Códigos de status', 'Códigos de estado')[L], 12, 800, MUTED)
    for i, (n, d) in enumerate(codes):
        y = 200 + i * 26
        col = C['green'][1] if n[0] == '2' else (C['amber'][1] if n[0] == '4' else C['rose'][1])
        b += text(520, y + 14, n, 13, 800, col, anchor='start', mono=True) + text(570, y + 14, d, 12, 700, INK, anchor='start')
    b += text(650, 420, T('2xx success · 4xx client error · 5xx server error', '2xx sucesso · 4xx erro do cliente · 5xx erro do servidor', '2xx éxito · 4xx error del cliente · 5xx error del servidor')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch17_formats(L):
    title = T('The same data in JSON, YAML and XML', 'Os mesmos dados em JSON, YAML e XML', 'Los mismos datos en JSON, YAML y XML')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    js = ['{', '  "hostname": "SW1",', '  "vlans": [10, 20],', '  "mgmt": {', '    "ip": "10.0.0.11",', '    "enabled": true', '  }', '}']
    ya = ['hostname: SW1', 'vlans:', '  - 10', '  - 20', 'mgmt:', '  ip: 10.0.0.11', '  enabled: true']
    xm = ['<device>', '  <hostname>SW1</hostname>', '  <vlan>10</vlan>', '  <vlan>20</vlan>', '  <mgmt>', '    <ip>10.0.0.11</ip>', '    <enabled>true</enabled>', '  </mgmt>', '</device>']
    for j, (n, c, lines, note) in enumerate([('JSON', 'amber', js, T('braces, brackets, quoted keys', 'chaves, colchetes, chaves entre aspas', 'llaves, corchetes, claves entre comillas')),
                                             ('YAML', 'teal', ya, T('indentation, dashes for lists', 'indentação, hífens para listas', 'sangría, guiones para listas')),
                                             ('XML', 'violet', xm, T('opening and closing tags', 'tags de abertura e fechamento', 'etiquetas de apertura y cierre'))]):
        x = 30 + j * 280
        b += box(x, 56, 260, 280, c, 10) + text(x + 130, 80, n, 14, 800, C[c][1])
        for k, ln in enumerate(lines):
            b += f"<text x='{x + 16}' y='{108 + k * 22}' font-family='DejaVu Sans Mono, monospace' font-size='12' font-weight='700' fill='{INK}' xml:space='preserve'>{ln.replace('<', '&lt;').replace('>', '&gt;')}</text>"
        b += text(x + 130, 358, note[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch17_models(L):
    title = T('Model-driven programmability', 'Programabilidade orientada a modelos', 'Programabilidad basada en modelos')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(40, 60, 800, 50, 'blue', 10) + text(440, 82, T('Automation: Python, Ansible, controllers, telemetry collectors', 'Automação: Python, Ansible, controladores, coletores de telemetria', 'Automatización: Python, Ansible, controladores, colectores de telemetría')[L], 13, 800, C['blue'][1]) + text(440, 100, T('read and change data in a structured way', 'leem e alteram dados de forma estruturada', 'leen y cambian datos de forma estructurada')[L], 10, 700, INK)
    protos = [('NETCONF', 'amber', 'SSH · TCP 830', 'XML', T('get-config, edit-config, commit; candidate datastore', 'get-config, edit-config, commit; datastore candidate', 'get-config, edit-config, commit; datastore candidate')),
              ('RESTCONF', 'green', 'HTTPS · TCP 443', 'JSON / XML', T('REST verbs on YANG paths', 'verbos REST em caminhos YANG', 'verbos REST sobre rutas YANG')),
              ('gNMI', 'violet', 'gRPC · HTTP/2', 'Protobuf / JSON', T('get, set, subscribe (streaming telemetry)', 'get, set, subscribe (telemetria por streaming)', 'get, set, subscribe (telemetría en streaming)'))]
    for i, (n, c, t, enc, d) in enumerate(protos):
        x = 40 + i * 275
        b += box(x, 140, 250, 130, c, 10) + text(x + 125, 166, n, 14, 800, C[c][1]) + text(x + 125, 190, t, 11, 700, INK, mono=True) + text(x + 125, 210, enc, 11, 700, MUTED) + text(x + 125, 240, d[L], 10, 700, INK, wrapn=34)
        b += arrow(x + 125, 112, x + 125, 138)
    b += box(40, 300, 800, 50, 'teal', 10) + text(440, 322, T('YANG data models', 'Modelos de dados YANG', 'Modelos de datos YANG')[L], 13, 800, C['teal'][1]) + text(440, 340, T('define the structure: interfaces, VLANs, routing... (IETF, OpenConfig, vendor models)', 'definem a estrutura: interfaces, VLANs, roteamento... (IETF, OpenConfig, modelos do fabricante)', 'definen la estructura: interfaces, VLAN, enrutamiento... (IETF, OpenConfig, modelos del fabricante)')[L], 10, 700, INK)
    for i in range(3):
        b += arrow(165 + i * 275, 272, 165 + i * 275, 298)
    b += text(440, 390, T('Network device: configuration and operational state', 'Equipamento de rede: configuração e estado operacional', 'Equipo de red: configuración y estado operativo')[L], 12, 800, MUTED)
    return svg(W, H, b, title)


def v2_ch17_tools(L):
    title = T('Configuration management tools', 'Ferramentas de gerência de configuração', 'Herramientas de gestión de la configuración')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 400, 220, 'amber', 12) + text(230, 86, T('Ansible: agentless push', 'Ansible: push sem agente', 'Ansible: push sin agente')[L], 14, 800, C['amber'][1])
    b += box(60, 104, 140, 60, 'blue', 8) + text(130, 128, T('Control node', 'Nó de controle', 'Nodo de control')[L], 11, 800, C['blue'][1]) + text(130, 148, 'playbook.yml', 10, 700, INK, mono=True)
    for i in range(3):
        y = 100 + i * 34
        b += arrow(202, 134, 300, y + 12) + box(302, y, 108, 26, 'slate', 6) + text(356, y + 17, f'SW{i + 1}', 10, 800, INK)
    b += text(256, 98, 'SSH / API', 10, 700, MUTED)
    b += text(230, 210, T('inventory + playbooks (YAML) + modules', 'inventário + playbooks (YAML) + módulos', 'inventario + playbooks (YAML) + módulos')[L], 11, 700, INK)
    b += text(230, 232, T('nothing to install on the switches', 'nada para instalar nos switches', 'nada que instalar en los switches')[L], 11, 700, MUTED)
    b += text(230, 254, T('procedural tasks, idempotent modules', 'tarefas procedurais, módulos idempotentes', 'tareas procedimentales, módulos idempotentes')[L], 11, 700, MUTED)
    b += box(450, 60, 400, 220, 'violet', 12) + text(650, 86, T('Puppet / Chef: agent pull', 'Puppet / Chef: pull com agente', 'Puppet / Chef: pull con agente')[L], 14, 800, C['violet'][1])
    b += box(480, 110, 140, 50, 'blue', 8) + text(550, 132, T('Server', 'Servidor', 'Servidor')[L], 11, 800, C['blue'][1]) + text(550, 150, T('desired state', 'estado desejado', 'estado deseado')[L], 10, 700, INK)
    for i in range(3):
        y = 100 + i * 34
        b += arrow(720, y + 12, 622, 134) + box(722, y, 108, 26, 'slate', 6) + text(776, y + 17, T('agent', 'agente', 'agente')[L], 10, 800, INK)
    b += text(650, 210, T('agents check in and pull their config', 'os agentes consultam e puxam a config', 'los agentes consultan y descargan su config')[L], 11, 700, INK)
    b += text(650, 232, T('declarative manifests / recipes', 'manifestos / receitas declarativos', 'manifiestos / recetas declarativos')[L], 11, 700, MUTED)
    b += text(650, 254, T('suits servers more than network devices', 'serve mais a servidores que a equipamentos de rede', 'encaja más con servidores que con equipos de red')[L], 11, 700, MUTED)
    b += box(30, 300, 820, 90, 'teal', 12) + text(440, 326, T('Terraform: declarative infrastructure as code', 'Terraform: infraestrutura como código declarativa', 'Terraform: infraestructura como código declarativa')[L], 14, 800, C['teal'][1])
    b += text(440, 350, T('describe the end state → plan shows the difference → apply makes it so', 'descreva o estado final → o plan mostra a diferença → o apply o realiza', 'describe el estado final → plan muestra la diferencia → apply lo aplica')[L], 11, 700, INK)
    b += text(440, 372, T('keeps a state file; strong for cloud networks, firewalls and controllers', 'guarda um arquivo de estado; forte em redes de nuvem, firewalls e controladores', 'guarda un archivo de estado; fuerte en redes en la nube, firewalls y controladores')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch17-planes': v2_ch17_planes, 'v2-ch17-rest': v2_ch17_rest, 'v2-ch17-formats': v2_ch17_formats, 'v2-ch17-models': v2_ch17_models, 'v2-ch17-tools': v2_ch17_tools})


# ---------- Chapter 18: Troubleshooting ----------
def v2_ch18_method(L):
    title = T('A seven-step troubleshooting method', 'Um método de solução de problemas em sete passos', 'Un método de solución de problemas en siete pasos')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    import math
    st = [(T('Identify the problem', 'Identificar o problema', 'Identificar el problema'), T('ask, observe, reproduce, what changed?', 'pergunte, observe, reproduza, o que mudou?', 'pregunta, observa, reproduce, ¿qué cambió?'), 'blue'),
          (T('Form a theory', 'Formular uma teoria', 'Formular una teoría'), T('obvious first; pick an OSI approach', 'o óbvio primeiro; escolha uma abordagem OSI', 'lo obvio primero; elige un enfoque OSI'), 'violet'),
          (T('Test the theory', 'Testar a teoria', 'Probar la teoría'), T('confirmed → plan; not → new theory', 'confirmada → plano; não → nova teoria', 'confirmada → plan; no → nueva teoría'), 'amber'),
          (T('Plan the fix', 'Planejar a correção', 'Planificar la solución'), T('effects, risks, rollback, approval', 'efeitos, riscos, volta atrás, aprovação', 'efectos, riesgos, vuelta atrás, aprobación'), 'teal'),
          (T('Implement or escalate', 'Implementar ou escalar', 'Implantar o escalar'), T('make the change, or hand over with notes', 'faça a mudança, ou passe adiante com notas', 'haz el cambio, o escálalo con notas'), 'green'),
          (T('Verify and prevent', 'Verificar e prevenir', 'Verificar y prevenir'), T('user confirms; stop it happening again', 'o usuário confirma; evite que se repita', 'el usuario confirma; evita que se repita'), 'rose'),
          (T('Document', 'Documentar', 'Documentar'), T('cause, fix, outcome, lessons', 'causa, correção, resultado, lições', 'causa, solución, resultado, lecciones'), 'slate')]
    cx, cy, R = 440, 238, 150
    pts = []
    for i in range(7):
        a = -math.pi / 2 + i * 2 * math.pi / 7
        pts.append((cx + R * 1.75 * math.cos(a), cy + R * math.sin(a)))
    for i, ((n, d, c), (x, y)) in enumerate(zip(st, pts)):
        b += box(x - 105, y - 30, 210, 60, c, 10) + text(x, y - 7, f'{i + 1}  ' + n[L], 12, 800, C[c][1] if c != 'slate' else INK) + text(x, y + 14, d[L], 9, 700, INK)
    b += text(cx, cy - 8, T('Not fixed?', 'Não resolveu?', '¿No se resolvió?')[L], 12, 800, MUTED) + text(cx, cy + 12, T('back to step 2', 'volte ao passo 2', 'vuelve al paso 2')[L], 12, 800, MUTED)
    return svg(W, H, b, title)


def v2_ch18_osi(L):
    title = T('Ways to work through the OSI layers', 'Formas de percorrer as camadas OSI', 'Formas de recorrer las capas OSI')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    layers = ['7 ' + T('Application', 'Aplicação', 'Aplicación')[L], '6 ' + T('Presentation', 'Apresentação', 'Presentación')[L], '5 ' + T('Session', 'Sessão', 'Sesión')[L], '4 ' + T('Transport', 'Transporte', 'Transporte')[L], '3 ' + T('Network', 'Rede', 'Red')[L], '2 ' + T('Data link', 'Enlace', 'Enlace de datos')[L], '1 ' + T('Physical', 'Física', 'Física')[L]]
    for i, l in enumerate(layers):
        y = 56 + i * 36
        b += box(40, y, 170, 30, 'slate', 6) + text(125, y + 20, l, 11, 800, INK)
    ap = [(270, T('Top-down', 'De cima para baixo', 'De arriba abajo'), T('start at the app; good when lower layers look fine', 'comece pela aplicação; bom quando as camadas baixas parecem bem', 'empieza por la aplicación; útil si las capas bajas parecen bien'), 'blue', 'down'),
          (420, T('Bottom-up', 'De baixo para cima', 'De abajo arriba'), T('cables and lights first; good for "nothing works"', 'cabos e luzes primeiro; bom para "nada funciona"', 'cables y luces primero; útil para "nada funciona"'), 'green', 'up'),
          (570, T('Divide and conquer', 'Dividir para conquistar', 'Divide y vencerás'), T('start in the middle (ping, layer 3) and go up or down', 'comece no meio (ping, camada 3) e suba ou desça', 'empieza en medio (ping, capa 3) y sube o baja'), 'amber', 'mid'),
          (720, T('Follow the path', 'Seguir o caminho', 'Seguir el camino'), T('trace the traffic hop by hop from source to destination', 'siga o tráfego salto a salto da origem ao destino', 'sigue el tráfico salto a salto del origen al destino'), 'violet', 'path')]
    for x, n, d, c, kind in ap:
        b += text(x, 58, n[L], 12, 800, C[c][1])
        top, bot = 74, 300
        if kind == 'down':
            b += arrow(x, top, x, bot)
        elif kind == 'up':
            b += arrow(x, bot, x, top)
        elif kind == 'mid':
            mid = 56 + 4 * 36 + 15
            b += f"<circle cx='{x}' cy='{mid}' r='7' fill='{C[c][1]}'/>" + arrow(x, mid - 10, x, top) + arrow(x, mid + 10, x, bot)
        else:
            for k in range(4):
                yy = 90 + k * 55
                b += _node(x, yy, ['PC', 'SW', 'R1', 'SRV'][k], c, 56, 26, 10)
                if k < 3:
                    b += arrow(x, yy + 14, x, yy + 40)
        b += text(x, 330, d[L], 10, 700, INK, wrapn=24)
    return svg(W, H, b, title)


def v2_ch18_tree(L):
    title = T('"I can\'t reach the website": a quick decision path', '"Não consigo acessar o site": um caminho rápido de decisão', '"No puedo entrar en la web": un camino rápido de decisión')[L]
    W, H = 880, 460; b = text(W / 2, 30, title, 17, 700)
    q = [(T('Link up? IP address valid (not 169.254)?', 'Enlace ativo? IP válido (não 169.254)?', '¿Enlace activo? ¿IP válida (no 169.254)?'), T('Cable, Wi-Fi, DHCP', 'Cabo, Wi-Fi, DHCP', 'Cable, Wi-Fi, DHCP')),
         (T('Ping the default gateway?', 'Ping no gateway padrão?', '¿Ping a la puerta de enlace?'), T('Local LAN: VLAN, port, gateway setting', 'LAN local: VLAN, porta, gateway configurado', 'LAN local: VLAN, puerto, puerta de enlace')),
         (T('Ping an internet IP (203.0.113.10)?', 'Ping num IP da internet (203.0.113.10)?', '¿Ping a una IP de internet (203.0.113.10)?'), T('Routing, NAT, firewall, ISP: traceroute', 'Roteamento, NAT, firewall, ISP: traceroute', 'Enrutamiento, NAT, firewall, ISP: traceroute')),
         (T('Does the name resolve? (nslookup)', 'O nome resolve? (nslookup)', '¿Se resuelve el nombre? (nslookup)'), T('DNS: server, record, cache', 'DNS: servidor, registro, cache', 'DNS: servidor, registro, caché')),
         (T('Does the page load? (curl, browser)', 'A página carrega? (curl, navegador)', '¿Carga la página? (curl, navegador)'), T('Proxy, TLS certificate, web filter, the site itself', 'Proxy, certificado TLS, filtro web, o próprio site', 'Proxy, certificado TLS, filtro web, el propio sitio'))]
    for i, (qq, fail) in enumerate(q):
        y = 60 + i * 74
        b += box(60, y, 360, 46, 'blue', 10) + text(240, y + 28, qq[L], 12, 800, C['blue'][1])
        b += arrow(422, y + 23, 498, y + 23) + text(460, y + 14, T('no', 'não', 'no')[L], 11, 800, C['rose'][1])
        b += box(500, y, 330, 46, 'rose', 10) + text(665, y + 28, fail[L], 11, 700, INK)
        if i < 4:
            b += arrow(240, y + 48, 240, y + 72) + text(258, y + 64, T('yes', 'sim', 'sí')[L], 11, 800, C['green'][1], anchor='start')
    b += text(240, 446, T('All yes? The problem is with the application or the user\'s account.', 'Tudo sim? O problema está na aplicação ou na conta do usuário.', '¿Todo sí? El problema está en la aplicación o en la cuenta del usuario.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch18_trace(L):
    title = T('How traceroute works: TTL counts down', 'Como o traceroute funciona: o TTL diminui', 'Cómo funciona traceroute: el TTL baja')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    nodes = [(80, 'PC'), (260, 'R1'), (440, 'R2'), (620, 'R3'), (800, T('Server', 'Servidor', 'Servidor')[L])]
    for x, n in nodes:
        b += _node(x, 80, n, 'blue' if n == 'PC' else ('violet' if x == 800 else 'green'), 80, 34, 11)
    b += text(260, 112, '10.1.1.1', 9, 700, MUTED, mono=True) + text(440, 112, '198.51.100.1', 9, 700, MUTED, mono=True) + text(620, 112, '192.0.2.9', 9, 700, MUTED, mono=True) + text(800, 112, '203.0.113.10', 9, 700, MUTED, mono=True)
    for x1, x2 in zip([80, 260, 440, 620], [260, 440, 620, 800]):
        b += _line(x1 + 40, 80, x2 - 40, 80, INK, 2)
    rows = [(1, 260, T('R1: TTL hits 0 → "time exceeded"', 'R1: TTL chega a 0 → "time exceeded"', 'R1: el TTL llega a 0 → "time exceeded"')),
            (2, 440, T('R2: TTL hits 0 → "time exceeded"', 'R2: TTL chega a 0 → "time exceeded"', 'R2: el TTL llega a 0 → "time exceeded"')),
            (3, 620, T('R3: TTL hits 0 → "time exceeded"', 'R3: TTL chega a 0 → "time exceeded"', 'R3: el TTL llega a 0 → "time exceeded"')),
            (4, 800, T('Server replies: destination reached', 'O servidor responde: destino alcançado', 'El servidor responde: destino alcanzado'))]
    for i, (ttl, xe, d) in enumerate(rows):
        y = 150 + i * 50
        b += text(40, y + 5, f'TTL={ttl}', 12, 800, C['amber'][1], anchor='start', mono=True)
        b += arrow(120, y, xe - 8, y) + f"<line x1='{xe - 10}' y1='{y + 12}' x2='130' y2='{y + 12}' stroke='{C['rose'][1]}' stroke-width='1.6' stroke-dasharray='5 4'/>"
        b += text(xe + 10, y + 5, d[L], 10, 700, INK, anchor='start') if xe <= 620 else text(470, y - 7, d[L], 10, 700, C['green'][1])
    b += text(440, 362, T('Each reply shows one hop and its round-trip time. "* * *" means a hop didn\'t answer, which isn\'t always a fault.', 'Cada resposta mostra um salto e o tempo de ida e volta. "* * *" significa que um salto não respondeu, o que nem sempre é falha.', 'Cada respuesta muestra un salto y su tiempo de ida y vuelta. "* * *" significa que un salto no respondió, lo que no siempre es una avería.')[L], 11, 700, MUTED)
    b += text(440, 384, T('Windows tracert uses ICMP; Linux/macOS traceroute uses UDP by default.', 'O tracert do Windows usa ICMP; o traceroute do Linux/macOS usa UDP por padrão.', 'tracert de Windows usa ICMP; traceroute de Linux/macOS usa UDP por defecto.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch18_tools(L):
    title = T('Troubleshooting tools by layer', 'Ferramentas de diagnóstico por camada', 'Herramientas de diagnóstico por capa')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('7', T('Application', 'Aplicação', 'Aplicación'), 'curl · nslookup / dig · browser dev tools · logs', 'blue'),
            ('4', T('Transport', 'Transporte', 'Transporte'), 'netstat / ss · Test-NetConnection · nmap · iperf', 'violet'),
            ('3', T('Network', 'Rede', 'Red'), 'ping · traceroute / tracert · mtr / pathping · ip route · show ip route', 'amber'),
            ('2', T('Data link', 'Enlace', 'Enlace de datos'), 'arp -a · show mac address-table · show vlan · show interfaces', 'teal'),
            ('1', T('Physical', 'Física', 'Física'), T('cable tester · certifier · TDR / OTDR · light meter · toner · Wi-Fi / spectrum analyzer', 'testador de cabos · certificador · TDR / OTDR · medidor óptico · toner · analisador Wi-Fi / espectro', 'probador de cables · certificador · TDR / OTDR · medidor óptico · tonificador · analizador Wi-Fi / espectro'), 'green')]
    for i, (n, l, tl, c) in enumerate(rows):
        y = 60 + i * 64
        s = tl if isinstance(tl, str) else tl[L]
        b += box(40, y, 160, 50, c, 10) + text(120, y + 22, n, 15, 800, C[c][1]) + text(120, y + 40, l[L], 11, 800, INK)
        b += box(215, y, 625, 50, 'slate', 10) + text(527, y + 31, s, 11, 700, INK, mono=isinstance(tl, str))
    b += text(440, 400, T('Packet capture (Wireshark, tcpdump) sees every layer from 2 to 7.', 'A captura de pacotes (Wireshark, tcpdump) vê todas as camadas de 2 a 7.', 'La captura de paquetes (Wireshark, tcpdump) ve todas las capas de la 2 a la 7.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch18-method': v2_ch18_method, 'v2-ch18-osi': v2_ch18_osi, 'v2-ch18-tree': v2_ch18_tree, 'v2-ch18-trace': v2_ch18_trace, 'v2-ch18-tools': v2_ch18_tools})


# ---------- Chapter 19: Exam preparation and careers ----------
def v2_ch19_netplus(L):
    title = T('Network+ N10-009: domain weights', 'Network+ N10-009: peso dos domínios', 'Network+ N10-009: peso de los dominios')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    d = [(T('Networking concepts', 'Conceitos de redes', 'Conceptos de redes'), 23, 'blue', 'Ch 1, 2, 5, 6, 7, 15'),
         (T('Network implementation', 'Implementação de redes', 'Implementación de redes'), 20, 'violet', 'Ch 3, 8, 9, 10, 11, 12, 13'),
         (T('Network operations', 'Operação de redes', 'Operación de redes'), 19, 'teal', 'Ch 7, 16, 17'),
         (T('Network security', 'Segurança de redes', 'Seguridad de redes'), 14, 'rose', 'Ch 14, 15'),
         (T('Network troubleshooting', 'Solução de problemas', 'Solución de problemas'), 24, 'amber', T('Ch 2, 18 (+ every chapter)', 'Cap. 2, 18 (+ todos os capítulos)', 'Cap. 2, 18 (+ todos los capítulos)'))]
    for i, (n, p, c, ch) in enumerate(d):
        y = 64 + i * 58
        b += text(40, y + 26, n[L], 13, 800, INK, anchor='start')
        b += box(270, y + 6, p * 15, 32, c, 6) + text(280 + p * 15, y + 28, f'{p}%', 14, 800, C[c][1], anchor='start')
        b += text(840, y + 28, ch if isinstance(ch, str) else ch[L], 10, 700, MUTED, anchor='end')
    b += text(W / 2, 372, T('Up to 90 questions (multiple choice and performance-based) · 90 minutes · pass at 720 on a 100–900 scale', 'Até 90 questões (múltipla escolha e baseadas em desempenho) · 90 minutos · aprovação com 720 numa escala de 100 a 900', 'Hasta 90 preguntas (opción múltiple y basadas en rendimiento) · 90 minutos · aprobado con 720 en una escala de 100 a 900')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch19_ccna(L):
    title = T('CCNA 200-301: v1.1 and v2.0 domains', 'CCNA 200-301: domínios da v1.1 e da v2.0', 'CCNA 200-301: dominios de la v1.1 y la v2.0')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    b += text(220, 64, T('v1.1 · until 2 Feb 2027', 'v1.1 · até 2 fev 2027', 'v1.1 · hasta el 2 feb 2027')[L], 13, 800, C['slate'][1] if False else INK)
    b += text(660, 64, T('v2.0 · from 3 Feb 2027', 'v2.0 · a partir de 3 fev 2027', 'v2.0 · desde el 3 feb 2027')[L], 13, 800, INK)
    v1 = [(T('Network fundamentals', 'Fundamentos de redes', 'Fundamentos de redes'), 20), (T('Network access', 'Acesso à rede', 'Acceso a la red'), 20), (T('IP connectivity', 'Conectividade IP', 'Conectividad IP'), 25),
          (T('IP services', 'Serviços IP', 'Servicios IP'), 10), (T('Security fundamentals', 'Fundamentos de segurança', 'Fundamentos de seguridad'), 15), (T('Automation and programmability', 'Automação e programabilidade', 'Automatización y programabilidad'), 10)]
    v2 = [(T('Infrastructure and connectivity', 'Infraestrutura e conectividade', 'Infraestructura y conectividad'), 25, 'blue'), (T('Switching and network access', 'Comutação e acesso à rede', 'Conmutación y acceso a la red'), 25, 'violet'),
          (T('IP routing', 'Roteamento IP', 'Enrutamiento IP'), 20, 'amber'), (T('Network services and security', 'Serviços e segurança de rede', 'Servicios y seguridad de red'), 20, 'rose'), (T('AI, operations and management', 'IA, operação e gerência', 'IA, operación y gestión'), 10, 'teal')]
    ys1 = []
    for i, (n, p) in enumerate(v1):
        y = 80 + i * 52; ys1.append(y + 20)
        b += box(40, y, 360, 40, 'slate', 8) + text(56, y + 25, n[L], 12, 800, INK, anchor='start') + text(388, y + 25, f'{p}%', 13, 800, INK, anchor='end')
    ys2 = []
    for i, (n, p, c) in enumerate(v2):
        y = 86 + i * 62; ys2.append(y + 22)
        b += box(480, y, 360, 44, c, 8) + text(496, y + 27, n[L], 12, 800, C[c][1], anchor='start') + text(828, y + 27, f'{p}%', 13, 800, C[c][1], anchor='end')
    for a, z in [(0, 0), (1, 1), (2, 2), (3, 3), (4, 3), (5, 4)]:
        b += f"<line x1='400' y1='{ys1[a]}' x2='480' y2='{ys2[z]}' stroke='{LINE}' stroke-width='2'/>"
    b += text(W / 2, 410, T('Both: 120 minutes, same exam number. Services and security merge; AI and day-to-day operations get their own domain.', 'Ambas: 120 minutos, mesmo número de prova. Serviços e segurança se unem; IA e operação ganham domínio próprio.', 'Ambas: 120 minutos, mismo número de examen. Servicios y seguridad se unen; IA y operación tienen dominio propio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v2_ch19_plan(L):
    title = T('A 12-week study plan with this book', 'Um plano de estudo de 12 semanas com este livro', 'Un plan de estudio de 12 semanas con este libro')[L]
    W, H = 880, 400; b = text(W / 2, 30, title, 19, 700)
    ph = [(1, 3, 'blue', T('Foundations', 'Fundamentos', 'Fundamentos'), 'Ch 1–6'), (4, 6, 'violet', T('Switching, services, wireless', 'Comutação, serviços, sem fio', 'Conmutación, servicios, inalámbrico'), 'Ch 7–10'),
          (7, 8, 'amber', T('Routing and redundancy', 'Roteamento e redundância', 'Enrutamiento y redundancia'), 'Ch 11–13'), (9, 10, 'rose', T('Security, WAN, ops, automation', 'Segurança, WAN, operação, automação', 'Seguridad, WAN, operación, automatización'), 'Ch 14–17'),
          (11, 12, 'green', T('Troubleshooting, review, practice exams', 'Diagnóstico, revisão, simulados', 'Diagnóstico, repaso, simulacros'), 'Ch 18–19')]
    x0, wk = 40, 66.6
    for i in range(12):
        b += text(x0 + i * wk + wk / 2, 70, f'{i + 1}', 12, 800, MUTED)
    b += text(x0, 52, T('Week', 'Semana', 'Semana')[L], 11, 800, MUTED, anchor='start')
    for i, (s, e, c, n, ch) in enumerate(ph):
        y = 86 + i * 44
        b += box(x0 + (s - 1) * wk + 2, y, (e - s + 1) * wk - 4, 36, c, 8) + text(x0 + (s - 1) * wk + 12, y + 23, ch, 11, 800, C[c][1], anchor='start')
        b += text(x0 + e * wk + 8, y + 23, n[L], 11, 700, INK, anchor='start') if e < 10 else text(x0 + (s - 1) * wk - 8, y + 23, n[L], 11, 700, INK, anchor='end')
    daily = [T('Every week: read and listen to 1–2 chapters', 'Toda semana: leia e ouça 1–2 capítulos', 'Cada semana: lee y escucha 1–2 capítulos'),
             T('do the labs · review questions · app quizzes', 'faça os labs · questões de revisão · quizzes do app', 'haz los laboratorios · preguntas de repaso · cuestionarios de la app'),
             T('15 minutes a day: subnetting and flashcards', '15 minutos por dia: sub-redes e flashcards', '15 minutos al día: subredes y tarjetas')]
    for i, d in enumerate(daily):
        b += text(W / 2, 328 + i * 22, d[L], 12, 800 if i == 0 else 700, INK if i == 0 else MUTED)
    return svg(W, H, b, title)


def v2_ch19_career(L):
    title = T('Networking career paths', 'Caminhos de carreira em redes', 'Trayectorias profesionales en redes')[L]
    W, H = 880, 440; b = text(W / 2, 30, title, 19, 700)
    steps = [(T('Help desk / IT support', 'Suporte técnico / help desk', 'Soporte técnico / mesa de ayuda'), 'A+ · CCST', 'slate'),
             (T('NOC technician / network technician', 'Técnico de NOC / técnico de redes', 'Técnico de NOC / técnico de redes'), 'Network+ · CCNA', 'blue'),
             (T('Network administrator', 'Administrador de redes', 'Administrador de redes'), 'CCNA', 'violet'),
             (T('Network engineer', 'Engenheiro de redes', 'Ingeniero de redes'), 'CCNP', 'amber'),
             (T('Senior engineer / architect', 'Engenheiro sênior / arquiteto', 'Ingeniero sénior / arquitecto'), 'CCIE · CCDE', 'green')]
    for i, (n, cert, c) in enumerate(steps):
        x = 40 + i * 50; y = 360 - i * 64
        b += box(x, y, 300, 48, c, 10) + text(x + 16, y + 22, n[L], 12, 800, C[c][1] if c != 'slate' else INK, anchor='start') + text(x + 16, y + 39, cert, 10, 700, MUTED, anchor='start')
    sp = [(T('Security', 'Segurança', 'Seguridad'), 'Security+ · CCNP Security', 'rose'), (T('Cloud networking', 'Redes na nuvem', 'Redes en la nube'), T('AWS / Azure / GCP networking', 'redes AWS / Azure / GCP', 'redes AWS / Azure / GCP'), 'teal'),
          (T('Wireless', 'Sem fio', 'Inalámbrico'), 'CWNA · CCNP Enterprise', 'green'), (T('Automation / NetDevOps', 'Automação / NetDevOps', 'Automatización / NetDevOps'), 'CCNA → DevNet / CCNP Automation', 'violet')]
    b += text(700, 78, T('Specializations', 'Especializações', 'Especializaciones')[L], 13, 800, INK)
    for i, (n, cert, c) in enumerate(sp):
        y = 92 + i * 62
        s = cert if isinstance(cert, str) else cert[L]
        b += box(560, y, 290, 50, c, 10) + text(576, y + 22, n[L], 12, 800, C[c][1], anchor='start') + text(576, y + 40, s, 10, 700, MUTED, anchor='start')
    b += text(700, 360, T('Experience + portfolio + certifications', 'Experiência + portfólio + certificações', 'Experiencia + portafolio + certificaciones')[L], 11, 800, MUTED)
    return svg(W, H, b, title)


def v2_ch19_lab(L):
    title = T('A practical home and virtual lab', 'Um laboratório prático em casa e virtual', 'Un laboratorio práctico en casa y virtual')[L]
    W, H = 880, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(40, 60, 380, 300, 'blue', 12) + text(230, 86, T('Laptop or small server', 'Notebook ou servidor pequeno', 'Portátil o servidor pequeño')[L], 13, 800, C['blue'][1])
    sw = [('Packet Tracer', T('free, CCNA-level labs', 'gratuito, labs nível CCNA', 'gratuito, laboratorios de nivel CCNA')), ('CML / GNS3 / EVE-NG', T('real router and switch images', 'imagens reais de roteadores e switches', 'imágenes reales de routers y switches')),
          ('Linux VMs', T('DNS, DHCP, syslog, Ansible, Wireshark', 'DNS, DHCP, syslog, Ansible, Wireshark', 'DNS, DHCP, syslog, Ansible, Wireshark')), (T('Free cloud tier', 'Camada gratuita de nuvem', 'Nivel gratuito de nube')[L], T('VPCs, VPNs, security groups', 'VPCs, VPNs, grupos de segurança', 'VPC, VPN, grupos de seguridad'))]
    for i, (n, d) in enumerate(sw):
        y = 104 + i * 62
        b += box(60, y, 340, 50, 'slate', 8) + text(76, y + 22, n, 12, 800, INK, anchor='start') + text(76, y + 40, d[L], 10, 700, MUTED, anchor='start')
    b += box(460, 60, 380, 300, 'amber', 12) + text(650, 86, T('Optional hardware', 'Hardware opcional', 'Hardware opcional')[L], 13, 800, C['amber'][1])
    hw = [(T('2–3 used managed switches', '2–3 switches gerenciáveis usados', '2–3 switches gestionables usados'), T('VLANs, trunks, STP, EtherChannel', 'VLANs, troncos, STP, EtherChannel', 'VLAN, troncales, STP, EtherChannel')),
          (T('1–2 used routers', '1–2 roteadores usados', '1–2 routers usados'), T('OSPF, NAT, ACLs, VPNs', 'OSPF, NAT, ACLs, VPNs', 'OSPF, NAT, ACL, VPN')),
          (T('A Wi-Fi access point', 'Um access point Wi-Fi', 'Un punto de acceso Wi-Fi'), T('SSIDs, VLANs, WPA3', 'SSIDs, VLANs, WPA3', 'SSID, VLAN, WPA3')),
          (T('Console cable + patch cords', 'Cabo de console + patch cords', 'Cable de consola + latiguillos'), T('USB console, crimper, tester', 'console USB, alicate, testador', 'consola USB, crimpadora, probador'))]
    for i, (n, d) in enumerate(hw):
        y = 104 + i * 62
        b += box(480, y, 340, 50, 'slate', 8) + text(496, y + 22, n[L], 12, 800, INK, anchor='start') + text(496, y + 40, d[L], 10, 700, MUTED, anchor='start')
    b += text(W / 2, 392, T('Use only private and documentation addresses, and keep the lab isolated from your home or office network.', 'Use só endereços privados e de documentação, e mantenha o laboratório isolado da rede de casa ou do escritório.', 'Usa solo direcciones privadas y de documentación, y mantén el laboratorio aislado de la red de casa o de la oficina.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v2-ch19-netplus': v2_ch19_netplus, 'v2-ch19-ccna': v2_ch19_ccna, 'v2-ch19-plan': v2_ch19_plan, 'v2-ch19-career': v2_ch19_career, 'v2-ch19-lab': v2_ch19_lab})
