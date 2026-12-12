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
