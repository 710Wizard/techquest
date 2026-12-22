# TechQuest Library: hardware illustrations ("what does it look like?").
# Executed inside tools/figures.py, so it shares T, text, svg, esc, C, INK, MUTED, LINE and FIGS.
# Original drawings of generic equipment: no brand, logo or product is reproduced.

HW = {}  # id -> (category, title dict), used by the app gallery

DEFS = ("<defs>"
        "<linearGradient id='gMetal' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#e2e8f0'/><stop offset='0.5' stop-color='#94a3b8'/><stop offset='1' stop-color='#cbd5e1'/></linearGradient>"
        "<linearGradient id='gMetalH' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#cbd5e1'/><stop offset='0.5' stop-color='#f1f5f9'/><stop offset='1' stop-color='#94a3b8'/></linearGradient>"
        "<linearGradient id='gDark' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#475569'/><stop offset='1' stop-color='#1e293b'/></linearGradient>"
        "<linearGradient id='gPlastic' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ffffff'/><stop offset='1' stop-color='#e2e8f0'/></linearGradient>"
        "<linearGradient id='gBoard' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#14532d'/><stop offset='1' stop-color='#0b3b22'/></linearGradient>"
        "<linearGradient id='gCopper' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#b45309'/><stop offset='0.5' stop-color='#fbbf24'/><stop offset='1' stop-color='#b45309'/></linearGradient>"
        "<radialGradient id='gFan' cx='0.5' cy='0.5' r='0.5'><stop offset='0' stop-color='#64748b'/><stop offset='1' stop-color='#0f172a'/></radialGradient>"
        "</defs>")


def R(x, y, w, h, fill, stroke='#0f172a', sw=1.5, rx=3, extra=''):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' {extra}/>"


def CIR(x, y, r, fill, stroke='#0f172a', sw=1.5):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>"


def LN(x1, y1, x2, y2, color='#0f172a', sw=1.5, extra=''):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{sw}' stroke-linecap='round' {extra}/>"


def PATH(d, fill='none', stroke='#0f172a', sw=1.5, extra=''):
    return f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linecap='round' stroke-linejoin='round' {extra}/>"


def fan(x, y, r):
    s = CIR(x, y, r, 'url(#gFan)', '#020617', 2)
    for a in range(0, 360, 60):
        import math
        t = math.radians(a)
        x1, y1 = x + r * 0.25 * math.cos(t), y + r * 0.25 * math.sin(t)
        x2, y2 = x + r * 0.88 * math.cos(t + 0.6), y + r * 0.88 * math.sin(t + 0.6)
        cx, cy = x + r * 0.75 * math.cos(t - 0.2), y + r * 0.75 * math.sin(t - 0.2)
        s += PATH(f'M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}', 'none', '#94a3b8', 3)
    return s + CIR(x, y, r * 0.22, '#334155', '#94a3b8', 1.5)


def port_rj45(x, y, w=26, h=22, led=True):
    s = R(x, y, w, h, '#0f172a', '#475569', 1.5, 2) + R(x + w * 0.3, y + h - 6, w * 0.4, 6, '#475569', 'none', 0, 1)
    s += ''.join(LN(x + 4 + i * (w - 8) / 7, y + 3, x + 4 + i * (w - 8) / 7, y + 8, '#fbbf24', 1.2) for i in range(8))
    if led:
        s += CIR(x + 4, y - 5, 2.5, '#22c55e', 'none', 0) + CIR(x + w - 4, y - 5, 2.5, '#f59e0b', 'none', 0)
    return s


def callout(px, py, lx, ly, label, side='left', size=12.5, wrapn=24):
    """A dot on the part, a leader line, and a label placed at (lx, ly)."""
    anchor = 'end' if side == 'left' else 'start'
    tx = lx - 6 if side == 'left' else lx + 6
    s = LN(px, py, lx, ly, '#be123c', 1.6) + CIR(px, py, 4, '#be123c', '#ffffff', 1.5)
    from_text = text(tx, ly + 4, label, size, 800, INK, anchor=anchor, wrapn=wrapn)
    return s + from_text


def badge(x, y, n):
    return CIR(x, y, 11, '#be123c', '#ffffff', 2) + text(x, y + 4.5, str(n), 12, 800, '#ffffff')


def legend(items, x0, y0, colw=440, rows=4, size=12.5, wrapn=52):
    s = ''
    for i, lab in enumerate(items):
        c, r = divmod(i, rows)
        x, y = x0 + c * colw, y0 + r * 30
        s += badge(x, y, i + 1) + text(x + 18, y + 4.5, lab, size, 700, INK, anchor='start', wrapn=wrapn)
    return s


def hw_svg(W, H, body, title, note=None):
    b = DEFS + text(W / 2, 30, title, 19, 700) + body
    if note:
        b += text(W / 2, H - 14, note, 11.5, 700, MUTED)
    return svg(W, H, b, title)


# ---------------------------------------------------------------- Inside a desktop PC
def hw_pc_inside(L):
    title = T('Inside a desktop PC (side panel removed)', 'Por dentro de um PC de mesa (sem a tampa lateral)', 'Dentro de un PC de sobremesa (sin el panel lateral)')[L]
    W, H = 940, 600
    x0, y0, cw, ch = 250, 60, 440, 500
    b = R(x0 - 12, y0 - 12, cw + 24, ch + 24, 'url(#gDark)', '#020617', 2, 14)
    b += R(x0, y0, cw, ch, '#1e293b', '#334155', 1.5, 6)
    # motherboard
    mbx, mby, mbw, mbh = x0 + 30, y0 + 20, 300, 330
    b += R(mbx, mby, mbw, mbh, 'url(#gBoard)', '#052e16', 2, 4)
    for i in range(9):
        b += LN(mbx + 10, mby + 40 + i * 32, mbx + mbw - 20, mby + 30 + i * 33, '#166534', 1, "opacity='0.7'")
    # rear I/O
    b += R(mbx - 18, mby + 10, 22, 110, 'url(#gMetalH)', '#334155', 1.5, 2)
    for i in range(5):
        b += R(mbx - 14, mby + 18 + i * 20, 14, 12, '#0f172a', '#64748b', 1, 1)
    # CPU cooler
    b += R(mbx + 60, mby + 30, 120, 120, 'url(#gMetal)', '#334155', 1.5, 4)
    for i in range(12):
        b += LN(mbx + 66 + i * 9.5, mby + 34, mbx + 66 + i * 9.5, mby + 146, '#64748b', 1)
    b += fan(mbx + 120, mby + 90, 48)
    # RAM
    for i in range(4):
        b += R(mbx + 200 + i * 16, mby + 20, 11, 150, '#1d4ed8' if i % 2 == 0 else '#1e3a8a', '#0f172a', 1.2, 2)
        b += R(mbx + 200 + i * 16, mby + 20, 11, 10, '#94a3b8', 'none', 0, 1)
    # 24-pin
    b += R(mbx + 276, mby + 60, 16, 70, '#f8fafc', '#334155', 1.2, 2)
    # CPU 8-pin power
    b += R(mbx + 20, mby + 8, 30, 12, '#f8fafc', '#334155', 1.2, 2)
    # chipset heatsink
    b += R(mbx + 190, mby + 292, 56, 32, 'url(#gMetalH)', '#334155', 1.5, 4)
    # SATA ports
    for i in range(4):
        b += R(mbx + 276, mby + 230 + i * 14, 18, 9, '#0f172a', '#64748b', 1, 1)
    # M.2 SSD
    b += R(mbx + 70, mby + 185, 110, 22, '#0f172a', '#64748b', 1.2, 2) + R(mbx + 82, mby + 190, 26, 12, '#334155', 'none', 0, 1) + R(mbx + 114, mby + 190, 26, 12, '#334155', 'none', 0, 1)
    # GPU
    gx, gy = mbx + 10, mby + 220
    b += R(gx - 26, gy, 22, 64, 'url(#gMetalH)', '#334155', 1.5, 2)
    b += R(gx, gy, 250, 64, '#0f172a', '#475569', 2, 6) + fan(gx + 70, gy + 32, 27) + fan(gx + 160, gy + 32, 27)
    b += R(gx + 4, gy + 64, 110, 6, 'url(#gCopper)', 'none', 0, 1)
    # CMOS battery
    b += CIR(mbx + 60, mby + 310, 11, 'url(#gMetal)', '#334155', 1.5)
    # front-panel header
    b += R(mbx + 240, mby + 315, 40, 10, '#0f172a', '#64748b', 1, 1)
    # PSU
    px, py = x0 + 20, y0 + ch - 110
    b += R(px, py, 220, 95, '#111827', '#475569', 2, 4)
    for i in range(7):
        b += LN(px + 14 + i * 12, py + 12, px + 14 + i * 12, py + 83, '#374151', 2)
    b += R(px - 18, py + 20, 18, 55, 'url(#gMetalH)', '#334155', 1.5, 2)
    b += PATH(f'M{px + 30},{py} C{mbx + 4},{py - 90} {mbx + 4},{mby + 60} {mbx + 35},{mby + 14}', 'none', '#0f172a', 5)
    b += PATH(f'M{mbx + 292},{mby + 95} C{mbx + 325},{mby + 110} {mbx + 318},{py - 40} {px + 200},{py}', 'none', '#0f172a', 7)
    # drive cage: HDD + 2.5 SSD
    dx, dy = x0 + cw - 110, y0 + ch - 230
    b += R(dx, dy, 95, 210, 'url(#gMetal)', '#334155', 1.5, 4)
    b += R(dx + 8, dy + 14, 80, 100, '#cbd5e1', '#475569', 1.5, 4) + CIR(dx + 48, dy + 60, 26, '#e2e8f0', '#64748b', 1.2) + CIR(dx + 48, dy + 60, 6, '#94a3b8', '#475569', 1)
    b += R(dx + 12, dy + 130, 72, 56, '#1e293b', '#64748b', 1.5, 3) + R(dx + 22, dy + 142, 52, 10, '#334155', 'none', 0, 2)
    b += PATH(f'M{dx},{dy + 160} C{dx - 40},{dy + 150} {mbx + 330},{mby + 260} {mbx + 294},{mby + 244}', 'none', '#dc2626', 3)
    # case fans: rear and front
    b += R(x0 + cw - 34, y0 + 30, 26, 180, '#020617', '#334155', 1.5, 4)
    for i in range(3):
        b += CIR(x0 + cw - 21, y0 + 58 + i * 60, 11, 'url(#gFan)', '#64748b', 1.2)
    # labels left
    lab = lambda en, pt, es: T(en, pt, es)[L]
    b += callout(mbx - 8, mby + 60, 230, 74, lab('Rear I/O ports (USB, network, audio)', 'Portas traseiras (USB, rede, áudio)', 'Puertos traseros (USB, red, audio)'), 'left')
    b += callout(mbx + 120, mby + 90, 230, 140, lab('CPU under its cooler (heatsink + fan)', 'CPU sob o cooler (dissipador + ventoinha)', 'CPU bajo su disipador y ventilador'), 'left')
    b += callout(mbx + 125, mby + 196, 230, 208, lab('M.2 NVMe SSD', 'SSD NVMe M.2', 'SSD NVMe M.2'), 'left')
    b += callout(gx + 120, gy + 10, 230, 262, lab('Graphics card in a PCIe x16 slot', 'Placa de vídeo num slot PCIe x16', 'Tarjeta gráfica en ranura PCIe x16'), 'left')
    b += callout(mbx + 60, mby + 310, 230, 330, lab('CMOS battery (CR2032)', 'Bateria do CMOS (CR2032)', 'Pila CMOS (CR2032)'), 'left')
    b += callout(px + 100, py + 50, 230, 470, lab('Power supply (PSU)', 'Fonte de alimentação (PSU)', 'Fuente de alimentación (PSU)'), 'left')
    # labels right
    b += callout(mbx + 224, mby + 60, 710, 90, lab('RAM: four DIMM slots', 'RAM: quatro slots DIMM', 'RAM: cuatro ranuras DIMM'), 'right')
    b += callout(mbx + 284, mby + 110, 710, 150, lab('24-pin ATX power connector', 'Conector de energia ATX de 24 pinos', 'Conector de alimentación ATX de 24 pines'), 'right')
    b += callout(x0 + cw - 21, y0 + 118, 710, 205, lab('Front intake fans', 'Ventoinhas frontais de entrada', 'Ventiladores frontales de entrada'), 'right')
    b += callout(mbx + 218, mby + 308, 710, 262, lab('Chipset under a heatsink', 'Chipset sob um dissipador', 'Chipset bajo un disipador'), 'right')
    b += callout(mbx + 285, mby + 251, 710, 318, lab('SATA ports and cable', 'Portas e cabo SATA', 'Puertos y cable SATA'), 'right')
    b += callout(dx + 48, dy + 60, 710, 380, lab('3.5" hard disk drive (HDD)', 'Disco rígido (HDD) de 3,5"', 'Disco duro (HDD) de 3,5"'), 'right')
    b += callout(dx + 48, dy + 158, 710, 440, lab('2.5" SATA SSD', 'SSD SATA de 2,5"', 'SSD SATA de 2,5"'), 'right')
    b += callout(mbx + 262, mby + 196, 710, 500, lab('Motherboard (holds and connects everything)', 'Placa-mãe (sustenta e conecta tudo)', 'Placa base (sostiene y conecta todo)'), 'right')
    note = T('Always unplug the power cable and touch bare metal (or wear an ESD strap) before touching parts.', 'Sempre desligue o cabo de energia e toque em metal sem pintura (ou use pulseira antiestática) antes de mexer nas peças.', 'Desconecte siempre el cable de corriente y toque metal sin pintar (o use una pulsera antiestática) antes de tocar las piezas.')[L]
    return hw_svg(W, H, b, title, note)


HW['hw-pc-inside'] = ('pc', T('Inside a desktop PC', 'Por dentro de um PC de mesa', 'Dentro de un PC de sobremesa'))
FIGS.update({'hw-pc-inside': hw_pc_inside})


def lab3(L):
    return lambda en, pt, es: T(en, pt, es)[L]


# ---------------------------------------------------------------- Wi-Fi router: front and back
def hw_router(L):
    t = lab3(L)
    title = t('A home or small-office Wi-Fi router', 'Um roteador Wi-Fi doméstico ou de pequeno escritório', 'Un router wifi doméstico o de pequeña oficina')
    W, H = 940, 600
    b = ''
    # front view
    bx, by, bw, bh = 300, 150, 340, 70
    for i, ax in enumerate([320, 400, 540, 620]):
        b += R(ax - 7, 60, 14, 95, 'url(#gDark)', '#020617', 1.5, 7) + R(ax - 9, 140, 18, 16, '#334155', '#020617', 1.2, 3)
    b += PATH(f'M{bx},{by + bh} L{bx + 20},{by} L{bx + bw - 20},{by} L{bx + bw},{by + bh} Z', 'url(#gDark)', '#020617', 2)
    leds = [('#22c55e', t('Power', 'Energia', 'Encendido')), ('#22c55e', t('Internet', 'Internet', 'Internet')), ('#38bdf8', '2.4 GHz'), ('#38bdf8', '5 GHz'), ('#22c55e', 'LAN')]
    for i, (c, _) in enumerate(leds):
        b += CIR(bx + 90 + i * 40, by + 42, 5, c, '#020617', 1)
    b += text(470, 248, t('FRONT', 'FRENTE', 'FRENTE'), 12, 800, MUTED)
    b += callout(320, 90, 260, 90, t('Antennas (Wi-Fi 2.4, 5 and 6 GHz)', 'Antenas (Wi-Fi 2,4, 5 e 6 GHz)', 'Antenas (wifi 2,4, 5 y 6 GHz)'), 'left')
    b += callout(bx + 130, by + 42, 260, 190, t('Status lights: power, internet, Wi-Fi, LAN', 'Luzes de status: energia, internet, Wi-Fi, LAN', 'Luces de estado: encendido, internet, wifi, LAN'), 'left')
    b += callout(bx + 250, by + 42, 680, 190, t('Internet light off or red: check the WAN cable and the modem', 'Luz de internet apagada ou vermelha: verifique o cabo WAN e o modem', 'Luz de internet apagada o roja: revise el cable WAN y el módem'), 'right', wrapn=26)
    # back panel
    px, py, pw, ph = 190, 330, 560, 90
    b += R(px, py, pw, ph, 'url(#gDark)', '#020617', 2, 10)
    b += CIR(px + 34, py + 45, 11, '#0f172a', '#94a3b8', 2) + CIR(px + 34, py + 45, 3, '#94a3b8', 'none', 0)           # DC in
    b += R(px + 64, py + 33, 22, 22, '#334155', '#94a3b8', 1.5, 11)                                                     # power button
    b += CIR(px + 112, py + 45, 4, '#020617', '#94a3b8', 1.5)                                                           # reset
    b += R(px + 134, py + 36, 30, 14, '#0f172a', '#94a3b8', 1.5, 1) + R(px + 140, py + 40, 18, 5, '#1d4ed8', 'none', 0, 0)  # USB
    b += R(px + 186, py + 22, 40, 40, '#1d4ed8', '#93c5fd', 1.5, 4) + port_rj45(px + 193, py + 30, 26, 22, False)        # WAN
    for i in range(4):
        b += R(px + 250 + i * 44, py + 22, 40, 40, '#a16207', '#fde68a', 1.5, 4) + port_rj45(px + 257 + i * 44, py + 30, 26, 22, False)
    b += R(px + 440, py + 33, 26, 22, '#334155', '#94a3b8', 1.5, 11)                                                    # WPS
    b += text(470, py + ph + 22, t('BACK', 'TRASEIRA', 'PARTE TRASERA'), 12, 800, MUTED)
    pos = [(px + 34, py + 45), (px + 75, py + 44), (px + 112, py + 45), (px + 149, py + 43), (px + 206, py + 42), (px + 336, py + 42), (px + 453, py + 44)]
    for i, (x, y) in enumerate(pos):
        b += LN(x, y - 14, x, py - 14, '#be123c', 1.4) + badge(x, py - 22, i + 1)
    b += legend([t('Power input (DC adapter)', 'Entrada de energia (fonte DC)', 'Entrada de corriente (adaptador DC)'),
                 t('Power button', 'Botão liga/desliga', 'Botón de encendido'),
                 t('Reset hole: press 10 s with a pin = factory settings', 'Furo de reset: 10 s com um clipe = configuração de fábrica', 'Orificio de reset: 10 s con un clip = valores de fábrica'),
                 t('USB: share a disk or printer', 'USB: compartilhar disco ou impressora', 'USB: compartir disco o impresora'),
                 t('WAN / Internet (blue): cable to the modem or fiber ONT', 'WAN / Internet (azul): cabo para o modem ou ONT', 'WAN / Internet (azul): cable al módem u ONT'),
                 t('LAN 1-4 (yellow): computers, TVs, switches', 'LAN 1-4 (amarelas): computadores, TVs, switches', 'LAN 1-4 (amarillos): ordenadores, TV, switches'),
                 t('WPS button: better disabled for security', 'Botão WPS: melhor desativado por segurança', 'Botón WPS: mejor desactivado por seguridad')], 60, 470, colw=440, rows=4, size=12, wrapn=66)
    note = t('Many internet providers supply a single box that is modem and router in one; the ports are the same.', 'Muitos provedores entregam uma caixa única que é modem e roteador ao mesmo tempo; as portas são as mesmas.', 'Muchos proveedores entregan una sola caja que es módem y router a la vez; los puertos son los mismos.')
    return hw_svg(W, H, b, title, note)


# ---------------------------------------------------------------- Modems: fiber ONT, cable, DSL
def hw_modems(L):
    t = lab3(L)
    title = t('Three kinds of "modem": fiber ONT, cable and DSL', 'Três tipos de "modem": ONT de fibra, cabo e DSL', 'Tres tipos de "módem": ONT de fibra, cable y DSL')
    W, H = 940, 620
    b = ''
    cols = [(160, t('Fiber modem (ONT / ONU)', 'Modem de fibra (ONT / ONU)', 'Módem de fibra (ONT / ONU)'), 'fiber'),
            (470, t('Cable modem (DOCSIS)', 'Modem a cabo (DOCSIS)', 'Módem de cable (DOCSIS)'), 'cable'),
            (780, t('DSL modem', 'Modem DSL', 'Módem DSL'), 'dsl')]
    for cx, name, kind in cols:
        b += text(cx, 70, name, 14, 800, INK)
        # device body (front)
        b += R(cx - 110, 90, 220, 130, 'url(#gPlastic)', '#64748b', 2, 14)
        if kind == 'fiber':
            leds = ['PWR', 'PON', 'LOS', 'LAN']
            colors = ['#22c55e', '#22c55e', '#e2e8f0', '#22c55e']
        elif kind == 'cable':
            leds = ['PWR', 'DS', 'US', 'ONLINE']
            colors = ['#22c55e', '#22c55e', '#22c55e', '#22c55e']
        else:
            leds = ['PWR', 'DSL', 'INTERNET', 'LAN']
            colors = ['#22c55e', '#22c55e', '#22c55e', '#22c55e']
        for i, (n, c) in enumerate(zip(leds, colors)):
            y = 112 + i * 26
            b += CIR(cx - 70, y, 6, c, '#475569', 1.2) + text(cx - 56, y + 4, n, 11, 800, MUTED, anchor='start')
        # back panel
        b += R(cx - 130, 250, 260, 70, 'url(#gDark)', '#020617', 2, 8)
        b += CIR(cx - 108, 285, 8, '#0f172a', '#94a3b8', 2)
        b += port_rj45(cx + 10, 274, 24, 20, False) + port_rj45(cx + 44, 274, 24, 20, False)
        b += R(cx + 80, 276, 18, 16, '#0f172a', '#94a3b8', 1.2, 2)
        if kind == 'fiber':
            b += R(cx - 82, 268, 30, 34, '#16a34a', '#14532d', 1.5, 3) + R(cx - 72, 274, 10, 22, '#f8fafc', '#14532d', 1, 1)
            b += PATH(f'M{cx - 67},{268} C{cx - 67},{330} {cx - 90},{320} {cx - 95},{345}', 'none', '#facc15', 4)
            b += callout(cx - 67, 285, cx - 40, 355, t('Green SC/APC fiber connector', 'Conector de fibra SC/APC verde', 'Conector de fibra SC/APC verde'), 'right', 11.5, 18)
        elif kind == 'cable':
            b += CIR(cx - 67, 285, 15, 'url(#gMetal)', '#334155', 1.5) + CIR(cx - 67, 285, 4, '#0f172a', 'none', 0)
            b += PATH(f'M{cx - 67},{300} C{cx - 67},{330} {cx - 90},{320} {cx - 95},{345}', 'none', '#111827', 6)
            b += callout(cx - 67, 285, cx - 40, 355, t('Coaxial F connector (screws on)', 'Conector coaxial F (de rosca)', 'Conector coaxial F (de rosca)'), 'right', 11.5, 18)
        else:
            b += R(cx - 78, 276, 20, 16, '#0f172a', '#94a3b8', 1.2, 2)
            b += PATH(f'M{cx - 68},{292} C{cx - 68},{330} {cx - 90},{320} {cx - 95},{345}', 'none', '#cbd5e1', 4)
            b += callout(cx - 68, 284, cx - 40, 355, t('RJ11 phone line', 'Linha telefônica RJ11', 'Línea telefónica RJ11'), 'right', 11.5, 18)
        b += callout(cx + 22, 294, cx + 40, 420, t('LAN: to the router', 'LAN: para o roteador', 'LAN: al router'), 'right', 11.5, 18)
    # connection chain
    y = 470
    b += R(20, y - 10, 900, 110, '#f8fafc', '#cbd5e1', 1.5, 12)
    steps = [t('Provider network', 'Rede do provedor', 'Red del proveedor'), t('Wall outlet / fiber box', 'Tomada / caixa de fibra', 'Roseta / caja de fibra'), t('Modem or ONT', 'Modem ou ONT', 'Módem u ONT'), t('Router (WAN port)', 'Roteador (porta WAN)', 'Router (puerto WAN)'), t('Your devices: cable or Wi-Fi', 'Seus aparelhos: cabo ou Wi-Fi', 'Sus dispositivos: cable o wifi')]
    for i, s in enumerate(steps):
        x = 40 + i * 178
        b += R(x, y + 15, 150, 56, ['#e0e7ff', '#fef3c7', '#dcfce7', '#dbeafe', '#fce7f3'][i], '#64748b', 1.5, 10) + text(x + 75, y + 40, s, 12, 800, INK, wrapn=18)
        if i < 4:
            b += arrow(x + 150, y + 43, x + 178, y + 43)
    b += text(470, y + 92, t('The modem converts the provider\'s signal (light, radio over coax, or phone line) into Ethernet.', 'O modem converte o sinal do provedor (luz, rádio pelo coaxial ou linha telefônica) em Ethernet.', 'El módem convierte la señal del proveedor (luz, radio por coaxial o línea telefónica) en Ethernet.'), 11.5, 700, MUTED)
    note = t('Fiber: a red LOS light means no light is arriving. Never look into a fiber end; the laser can damage your eyes.', 'Fibra: luz LOS vermelha significa que a luz não está chegando. Nunca olhe dentro da ponta da fibra; o laser pode ferir os olhos.', 'Fibra: una luz LOS roja significa que no llega luz. Nunca mire dentro del extremo de la fibra; el láser puede dañar los ojos.')
    return hw_svg(W, H, b, title, note)


# ---------------------------------------------------------------- Patch cable and RJ45 plug
def hw_patch(L):
    t = lab3(L)
    title = t('A network patch cable and its RJ45 plug', 'Um cabo de rede (patch cord) e seu conector RJ45', 'Un latiguillo de red y su conector RJ45')
    W, H = 940, 600
    b = ''
    # full cable on top
    b += PATH('M120,110 C300,40 640,180 820,110', 'none', '#2563eb', 10)
    for x, flip in [(120, -1), (820, 1)]:
        b += R(x - 30 if flip < 0 else x, 98, 30, 24, '#1d4ed8', '#1e3a8a', 1.5, 6)
        hx = x - 66 if flip < 0 else x + 30
        b += R(hx, 99, 36, 22, '#e0f2fe', '#64748b', 1.5, 3)
    b += callout(470, 112, 540, 175, t('Cable: 4 twisted pairs inside a jacket (Cat 5e, 6 or 6a)', 'Cabo: 4 pares trançados dentro de uma capa (Cat 5e, 6 ou 6a)', 'Cable: 4 pares trenzados dentro de una cubierta (Cat 5e, 6 o 6a)'), 'right', 12, 40)
    b += callout(105, 110, 100, 175, t('Boot (protects the latch)', 'Capa (protege a trava)', 'Funda (protege la pestaña)'), 'right', 12, 22)
    # big RJ45 plug
    px, py = 120, 250
    b += R(px, py, 240, 150, '#e0f2fe', '#64748b', 2, 10, "fill-opacity='0.85'")
    b += PATH(f'M{px + 240},{py + 30} L{px + 330},{py + 40} L{px + 330},{py + 110} L{px + 240},{py + 120}', '#2563eb', '#1e3a8a', 2)
    b += PATH(f'M{px + 30},{py} L{px + 20},{py - 40} L{px + 160},{py - 40} L{px + 170},{py}', '#dbeafe', '#64748b', 1.5)
    pairs = ['#fdba74', '#f97316', '#86efac', '#2563eb', '#bfdbfe', '#16a34a', '#e7e5e4', '#92400e']
    stripes = [True, False, True, False, True, False, True, False]
    for i, (c, st) in enumerate(zip(pairs, stripes)):
        y = py + 20 + i * 15
        b += LN(px + 330, y + 10, px + 60, y, '#ffffff', 8) + LN(px + 330, y + 10, px + 60, y, c, 6)
        if st:
            b += LN(px + 330, y + 10, px + 60, y, '#ffffff', 2, "stroke-dasharray='6 6'")
        b += R(px + 12, y - 5, 30, 10, 'url(#gCopper)', '#92400e', 0.8, 1)
        b += text(px - 10, y + 4, str(i + 1), 11, 800, INK, anchor='end')
    b += callout(px + 27, py + 20, px - 26, py - 40, t('Gold contacts, pins 1 to 8', 'Contatos dourados, pinos 1 a 8', 'Contactos dorados, pines 1 a 8'), 'left', 12, 18)
    b += callout(px + 300, py + 128, px + 150, py + 190, t('Jacket crimped inside the plug', 'Capa presa (crimpada) dentro do conector', 'Cubierta sujeta (crimpada) dentro del conector'), 'right', 12, 26)
    # T568B / T568A tables
    names_b = [t('white-orange', 'branco-laranja', 'blanco-naranja'), t('orange', 'laranja', 'naranja'), t('white-green', 'branco-verde', 'blanco-verde'), t('blue', 'azul', 'azul'), t('white-blue', 'branco-azul', 'blanco-azul'), t('green', 'verde', 'verde'), t('white-brown', 'branco-marrom', 'blanco-marrón'), t('brown', 'marrom', 'marrón')]
    order_a = [2, 5, 0, 3, 4, 1, 6, 7]  # T568A swaps the orange and green pairs
    cols_a = [pairs[2], pairs[5], pairs[0], pairs[3], pairs[4], pairs[1], pairs[6], pairs[7]]
    names_a = [names_b[2], names_b[5], names_b[0], names_b[3], names_b[4], names_b[1], names_b[6], names_b[7]]
    for k, (hdr, cl, nm, x0) in enumerate([('T568B', pairs, names_b, 560), ('T568A', cols_a, names_a, 760)]):
        b += text(x0 + 70, 245, hdr, 15, 800, '#1d4ed8' if k == 0 else '#15803d')
        for i in range(8):
            y = 258 + i * 26
            b += R(x0, y, 22, 18, cl[i], '#475569', 1, 3)
            if stripes[i]:
                b += LN(x0 + 2, y + 9, x0 + 20, y + 9, '#ffffff', 4)
            b += text(x0 + 30, y + 13, f'{i + 1}  {nm[i]}', 11.5, 700, INK, anchor='start')
    b += text(760, 480, t('Same standard on both ends = straight-through (normal).', 'Mesmo padrão nas duas pontas = cabo direto (normal).', 'Mismo estándar en ambos extremos = cable directo (normal).'), 11.5, 800, INK)
    b += text(760, 500, t('A on one end, B on the other = crossover.', 'A numa ponta e B na outra = cabo cruzado (crossover).', 'A en un extremo y B en el otro = cable cruzado.'), 11.5, 700, INK)
    b += text(760, 520, t('Most installations in Brazil use T568A or T568B; pick one and keep it.', 'No Brasil usa-se T568A ou T568B; escolha um e mantenha.', 'Se usa T568A o T568B; elija uno y manténgalo.'), 11, 700, MUTED)
    note = t('Hold the plug with the latch facing away from you and the contacts up: pin 1 is on the left.', 'Segure o conector com a trava para longe de você e os contatos para cima: o pino 1 fica à esquerda.', 'Sujete el conector con la pestaña hacia el otro lado y los contactos hacia arriba: el pin 1 queda a la izquierda.')
    return hw_svg(W, H, b, title, note)


HW.update({'hw-router': ('net', T('Wi-Fi router', 'Roteador Wi-Fi', 'Router wifi')),
           'hw-modems': ('net', T('Fiber ONT, cable and DSL modems', 'ONT de fibra, modem a cabo e DSL', 'ONT de fibra, módem de cable y DSL')),
           'hw-patch': ('cable', T('Patch cable and RJ45 plug', 'Patch cord e conector RJ45', 'Latiguillo y conector RJ45'))})
FIGS.update({'hw-router': hw_router, 'hw-modems': hw_modems, 'hw-patch': hw_patch})


# ---------------------------------------------------------------- 66 block and 110 block
def hw_blocks(L):
    t = lab3(L)
    title = t('Punch-down blocks: the 66 block and the 110 block', 'Blocos de inserção: o bloco 66 e o bloco 110', 'Bloques de inserción: el bloque 66 y el bloque 110')
    W, H = 940, 640
    b = ''
    # 66 block
    bx, by, bw, bh = 120, 70, 230, 470
    b += text(bx + bw / 2, 62, t('66 block (telephone, legacy)', 'Bloco 66 (telefonia, legado)', 'Bloque 66 (telefonía, heredado)'), 14, 800, INK)
    b += R(bx, by + 8, bw, bh, 'url(#gPlastic)', '#64748b', 2, 6)
    b += R(bx + 10, by + 20, bw - 20, 12, '#e2e8f0', '#94a3b8', 1, 2)
    rows = 18
    for r in range(rows):
        y = by + 44 + r * 24
        for c, cx in enumerate([bx + 40, bx + 80, bx + 150, bx + 190]):
            b += R(cx - 9, y, 18, 14, 'url(#gMetal)', '#475569', 1, 2) + LN(cx, y + 2, cx, y + 12, '#334155', 1.2)
        if r < 6:
            b += R(bx + 82, y + 3, 106, 8, '#f1f5f9', '#0f172a', 1.2, 2)  # bridging clip
    pc = ['#2563eb', '#ffffff', '#f97316', '#ffffff', '#16a34a', '#ffffff', '#92400e', '#ffffff', '#64748b', '#ffffff']
    for r in range(10):
        y = by + 51 + r * 24
        b += LN(bx - 60, y + 4 + (r // 2) * 2, bx + 32, y, '#0f172a', 4) + LN(bx - 60, y + 4 + (r // 2) * 2, bx + 32, y, pc[r] if pc[r] != '#ffffff' else '#f8fafc', 2.6)
    b += R(bx - 100, by + 40, 44, 250, '#475569', '#1e293b', 1.5, 8)
    # labels for 66 block (right side)
    b += callout(bx + 80, by + 44 + 7 * 24 + 7, bx + bw + 30, by + 210, t('Metal clips, 4 per row: the left two are joined, and so are the right two', 'Clipes de metal, 4 por linha: os dois da esquerda são ligados entre si, e os dois da direita também', 'Clips metálicos, 4 por fila: los dos de la izquierda están unidos, y los dos de la derecha también'), 'right', 11.5, 30)
    b += callout(bx + 135, by + 51 + 24 * 2, bx + bw + 30, by + 90, t('Bridging clip: joins the two halves (remove it to disconnect a line for testing)', 'Clipe de ponte: une as duas metades (retire-o para desligar uma linha e testar)', 'Clip puente: une las dos mitades (quítelo para desconectar una línea y probar)'), 'right', 11.5, 30)
    b += callout(bx - 78, by + 290, 18, by + 330, t('Incoming cable; its pairs are punched into the left column, and wires to the phones leave from the right', 'Cabo de entrada: os pares são inseridos na coluna da esquerda, e os fios para os telefones saem pela direita', 'Cable de entrada: los pares se insertan en la columna izquierda, y los cables a los teléfonos salen por la derecha'), 'right', 11, 15)
    # 110 block
    qx, qy = 640, 110
    b += text(qx + 110, 62, t('110 block (data and voice, Cat 5e/6)', 'Bloco 110 (dados e voz, Cat 5e/6)', 'Bloque 110 (datos y voz, Cat 5e/6)'), 14, 800, INK)
    b += R(qx, qy - 30, 230, 250, 'url(#gPlastic)', '#64748b', 2, 6)
    for r in range(4):
        y = qy - 10 + r * 56
        b += R(qx + 12, y, 206, 22, '#f1f5f9', '#475569', 1.2, 3)
        cl = ['#2563eb', '#f97316', '#16a34a', '#92400e']
        for k in range(6):
            b += R(qx + 18 + k * 34, y + 2, 28, 18, cl[k % 4], '#0f172a', 1, 2)
            b += LN(qx + 32 + k * 34, y + 2, qx + 32 + k * 34, y + 20, '#ffffff', 1.4)
        b += R(qx + 12, y + 24, 206, 26, '#0f172a', '#475569', 1, 2)
        for k in range(24):
            b += LN(qx + 18 + k * 8.5, y + 26, qx + 18 + k * 8.5, y + 48, ['#2563eb', '#f8fafc', '#f97316', '#f8fafc', '#16a34a', '#f8fafc', '#92400e', '#f8fafc'][k % 8], 2)
    b += badge(qx + 180, qy - 22, 1) + badge(qx + 120, qy + 26, 2)
    b += legend([t('Connecting blocks pressed onto the wires, colour-coded by pair', 'Blocos de conexão encaixados sobre os fios, com cores por par', 'Bloques de conexión sobre los cables, con colores por par'),
                 t('Wires laid into the base rows, then punched down', 'Fios assentados nas fileiras da base e depois inseridos', 'Cables colocados en las filas de la base y luego insertados')], qx - 40, qy + 250, colw=300, rows=2, size=11.5, wrapn=40)
    # punch-down tool
    tx, ty = 520, 470
    b += R(tx, ty, 200, 44, '#f59e0b', '#92400e', 2, 20) + R(tx + 200, ty + 14, 40, 16, 'url(#gMetalH)', '#334155', 1.5, 2) + PATH(f'M{tx + 240},{ty + 14} L{tx + 262},{ty + 22} L{tx + 240},{ty + 30} Z', 'url(#gMetal)', '#334155', 1.5)
    b += text(tx + 120, ty + 70, t('Punch-down tool (impact tool) with 66 and 110 blades', 'Ferramenta de inserção (punch-down) com lâminas 66 e 110', 'Herramienta de inserción (punch-down) con cuchillas 66 y 110'), 12, 800, INK)
    b += text(tx + 120, ty + 90, t('The cutting side of the blade faces the end of the wire to trim.', 'O lado de corte da lâmina fica virado para a ponta do fio a aparar.', 'El lado de corte de la cuchilla mira al extremo del cable a recortar.'), 11, 700, MUTED)
    note = t('66 blocks are found in older phone rooms and are not rated for modern data; 110 blocks (and the back of patch panels) carry Ethernet.', 'Blocos 66 aparecem em salas de telefonia antigas e não servem para dados modernos; blocos 110 (e o verso dos patch panels) levam Ethernet.', 'Los bloques 66 están en salas telefónicas antiguas y no sirven para datos modernos; los 110 (y la parte trasera de los paneles) llevan Ethernet.')
    return hw_svg(W, H, b, title, note)


# ---------------------------------------------------------------- Rack: patch panel, switch, cable manager, UPS
def hw_rack(L):
    t = lab3(L)
    title = t('A network rack: patch panel, switch and patch cables', 'Um rack de rede: patch panel, switch e patch cords', 'Un rack de red: panel de parcheo, switch y latiguillos')
    W, H = 940, 620
    b = ''
    rx, ry, rw, rh = 230, 60, 470, 500
    b += R(rx - 26, ry - 10, rw + 52, rh + 20, '#0f172a', '#020617', 2, 6)
    for side in (rx - 20, rx + rw + 6):
        b += R(side, ry, 14, rh, '#334155', '#020617', 1, 2)
        for i in range(0, rh, 12):
            b += R(side + 4, ry + 4 + i, 6, 5, '#0f172a', 'none', 0, 1)
    U = 40
    # patch panel (U1)
    y1 = ry + 20
    b += R(rx, y1, rw, U, 'url(#gMetal)', '#334155', 1.5, 2)
    for i in range(24):
        x = rx + 20 + i * 18.5
        b += R(x, y1 + 14, 14, 13, '#0f172a', '#475569', 1, 1)
        b += text(x + 7, y1 + 10, str(i + 1), 7, 700, INK)
    # cable manager (U2)
    y2 = y1 + U + 6
    b += R(rx, y2, rw, U, '#1e293b', '#020617', 1.5, 2)
    for i in range(8):
        b += R(rx + 14 + i * 57, y2 + 6, 40, U - 12, '#0f172a', '#334155', 1, 6)
    # switch (U3)
    y3 = y2 + U + 6
    b += R(rx, y3, rw, U, 'url(#gDark)', '#020617', 1.5, 2)
    for i in range(24):
        x = rx + 20 + (i // 2) * 30
        yy = y3 + 6 if i % 2 == 0 else y3 + 22
        b += R(x, yy, 14, 12, '#0f172a', '#64748b', 1, 1) + CIR(x + 3, yy + 3, 1.6, '#22c55e', 'none', 0)
    for k in range(4):
        b += R(rx + 390 + k * 18, y3 + 10, 14, 20, '#475569', '#cbd5e1', 1, 1)
    b += R(rx + 372, y3 + 12, 12, 10, '#1d4ed8', '#93c5fd', 1, 1)
    # patch cables between panel and switch
    cl = ['#2563eb', '#2563eb', '#f59e0b', '#2563eb', '#dc2626', '#2563eb', '#2563eb', '#16a34a']
    for i in range(8):
        x1 = rx + 27 + i * 18.5
        x2 = rx + 27 + (i // 2) * 30 + (0 if i % 2 == 0 else 0)
        y2b = y3 + 6 if i % 2 == 0 else y3 + 22
        b += PATH(f'M{x1},{y1 + 27} C{x1},{y2 + 30} {x2},{y2 + 10} {x2},{y2b}', 'none', cl[i], 3)
    # empty U and server
    y4 = y3 + U + 6
    for k in range(3):
        b += R(rx, y4 + k * (U + 6), rw, U, '#111827', '#020617', 1, 2) + text(rx + rw / 2, y4 + k * (U + 6) + 25, t('blank / free U', 'U livre', 'U libre'), 10, 700, '#64748b')
    ys = y4 + 3 * (U + 6)
    b += R(rx, ys, rw, 2 * U, 'url(#gDark)', '#020617', 1.5, 3)
    for i in range(8):
        b += R(rx + 20 + i * 42, ys + 12, 36, 56, '#334155', '#94a3b8', 1, 2) + CIR(rx + 30 + i * 42, ys + 22, 2, '#22c55e', 'none', 0)
    yu = ys + 2 * U + 6
    b += R(rx, yu, rw, 2 * U, '#1f2937', '#020617', 1.5, 3) + R(rx + 30, yu + 20, 120, 40, '#0f172a', '#475569', 1, 4) + text(rx + 90, yu + 45, 'UPS', 13, 800, '#22c55e')
    # callouts
    b += callout(rx + 100, y1 + 20, rx - 40, y1 + 20, t('Patch panel: building cables end on the back; numbered ports on the front', 'Patch panel: os cabos do prédio terminam atrás; portas numeradas na frente', 'Panel de parcheo: los cables del edificio terminan detrás; puertos numerados delante'), 'left', 11.5, 26)
    b += callout(rx + 60, y2 + 20, rx - 40, y2 + 70, t('Cable manager keeps patch cables tidy', 'Organizador de cabos mantém os patch cords arrumados', 'El organizador mantiene ordenados los latiguillos'), 'left', 11.5, 26)
    b += callout(rx + 120, y2 - 2, rx - 40, y3 + 110, t('Patch cables: short cords from panel to switch (colour by use)', 'Patch cords: cabos curtos do painel ao switch (cor por uso)', 'Latiguillos: cables cortos del panel al switch (color por uso)'), 'left', 11.5, 26)
    b += callout(rx + 200, y3 + 12, rx + rw + 40, y3 + 10, t('Switch: 24 ports with link lights', 'Switch: 24 portas com luzes de link', 'Switch: 24 puertos con luces de enlace'), 'right', 11.5, 24)
    b += callout(rx + 425, y3 + 20, rx + rw + 40, y3 + 60, t('SFP slots for fiber uplinks', 'Slots SFP para uplinks de fibra', 'Ranuras SFP para enlaces de fibra'), 'right', 11.5, 24)
    b += callout(rx + 378, y3 + 17, rx + rw + 40, y3 + 110, t('Console port for setup', 'Porta de console para configuração', 'Puerto de consola para configurar'), 'right', 11.5, 24)
    b += callout(rx + rw / 2, ys + 40, rx + rw + 40, ys + 40, t('Server (2U)', 'Servidor (2U)', 'Servidor (2U)'), 'right', 11.5, 24)
    b += callout(rx + 150, yu + 40, rx + rw + 40, yu + 40, t('UPS: battery backup at the bottom (it is heavy)', 'Nobreak (UPS): bateria embaixo (é pesado)', 'SAI (UPS): batería abajo (es pesado)'), 'right', 11.5, 24)
    b += callout(rx - 13, ry + 260, rx - 40, ry + 300, t('Rails with holes: 1U = 1.75 in (4.45 cm); racks are 19 in wide', 'Trilhos furados: 1U = 1,75 pol (4,45 cm); racks têm 19 pol de largura', 'Rieles con agujeros: 1U = 1,75 pulg (4,45 cm); los racks miden 19 pulg de ancho'), 'left', 11.5, 26)
    note = t('Label both ends of every cable, and keep a port map: "panel 12 = room 204, desk 3".', 'Etiquete as duas pontas de cada cabo e mantenha um mapa de portas: "painel 12 = sala 204, mesa 3".', 'Etiquete ambos extremos de cada cable y mantenga un mapa de puertos: "panel 12 = sala 204, puesto 3".')
    return hw_svg(W, H, b, title, note)


# ---------------------------------------------------------------- Wall jack and keystone
def hw_jack(L):
    t = lab3(L)
    title = t('Wall plate and keystone jack', 'Espelho de tomada e conector keystone', 'Placa de pared y conector keystone')
    W, H = 940, 470
    b = ''
    # wall plate
    b += R(90, 70, 170, 270, 'url(#gPlastic)', '#64748b', 2, 12)
    for y in (120, 230):
        b += R(135, y, 80, 70, '#e2e8f0', '#94a3b8', 1.5, 6) + port_rj45(150, y + 22, 50, 34, False)
    b += CIR(175, 90, 5, '#cbd5e1', '#64748b', 1) + CIR(175, 320, 5, '#cbd5e1', '#64748b', 1)
    b += R(120, 200, 110, 20, '#ffffff', '#94a3b8', 1, 3) + text(175, 214, '204-03', 11, 800, INK, mono=True)
    b += callout(215, 155, 300, 110, t('RJ45 jack: plug the patch cable from the computer here', 'Tomada RJ45: aqui se liga o patch cord do computador', 'Toma RJ45: aquí se conecta el latiguillo del ordenador'), 'right', 11.5, 26)
    b += callout(225, 210, 300, 190, t('Label matches the patch panel port', 'A etiqueta corresponde à porta do patch panel', 'La etiqueta coincide con el puerto del panel'), 'right', 11.5, 26)
    # keystone back view
    kx, ky = 610, 90
    b += text(kx + 100, 72, t('Keystone jack (back): where the cable is punched down', 'Keystone (traseira): onde o cabo é inserido', 'Keystone (parte trasera): donde se inserta el cable'), 13, 800, INK)
    b += R(kx, ky, 200, 230, '#f8fafc', '#475569', 2, 10)
    labs = [('#fdba74', '#f97316'), ('#86efac', '#16a34a'), ('#bfdbfe', '#2563eb'), ('#e7e5e4', '#92400e')]
    for i, (c1, c2) in enumerate(labs):
        side = i % 2
        y = ky + 30 + (i // 2) * 90
        x = kx + 20 if side == 0 else kx + 110
        for k, c in enumerate((c1, c2)):
            b += R(x + k * 36, y, 30, 40, '#e2e8f0', '#475569', 1, 3) + R(x + k * 36 + 4, y + 44, 22, 10, c, '#0f172a', 0.8, 2)
            b += R(x + k * 36 + 12, y + 4, 6, 32, 'url(#gCopper)', '#92400e', 0.8, 1)
    b += R(kx + 60, ky + 210, 80, 14, '#cbd5e1', '#475569', 1, 3) + text(kx + 100, ky + 221, 'A | B', 10, 800, INK)
    b += PATH(f'M{kx + 100},{ky + 330} L{kx + 100},{ky + 240}', 'none', '#2563eb', 14)
    b += callout(kx + 35, ky + 20, kx - 40, ky + 30, t('IDC slots: each wire is pushed in with a punch-down tool', 'Fendas IDC: cada fio é inserido com a ferramenta punch-down', 'Ranuras IDC: cada cable se inserta con la herramienta punch-down'), 'left', 11.5, 24)
    b += callout(kx + 75, ky + 80, kx - 40, ky + 140, t('Colour labels show where each wire goes (T568A or T568B)', 'Etiquetas coloridas mostram onde vai cada fio (T568A ou T568B)', 'Etiquetas de color indican dónde va cada cable (T568A o T568B)'), 'left', 11.5, 24)
    b += callout(kx + 100, ky + 290, kx - 40, ky + 280, t('Cable from the wall, keeping the twists up to the jack', 'Cabo da parede, mantendo as tranças até o conector', 'Cable de la pared, manteniendo el trenzado hasta el conector'), 'left', 11.5, 24)
    note = t('Untwist no more than about 13 mm (1/2 in) of each pair, or the link may fail certification.', 'Não destrance mais que cerca de 13 mm de cada par, ou o link pode falhar na certificação.', 'No destrence más de unos 13 mm de cada par, o el enlace puede fallar la certificación.')
    return hw_svg(W, H, b, title, note)


HW.update({'hw-blocks': ('cable', T('66 block and 110 block', 'Bloco 66 e bloco 110', 'Bloque 66 y bloque 110')),
           'hw-rack': ('net', T('Network rack: patch panel and switch', 'Rack de rede: patch panel e switch', 'Rack de red: panel y switch')),
           'hw-jack': ('cable', T('Wall plate and keystone jack', 'Espelho e keystone', 'Placa de pared y keystone'))})
FIGS.update({'hw-blocks': hw_blocks, 'hw-rack': hw_rack, 'hw-jack': hw_jack})


# ---------------------------------------------------------------- Network technician's tools
def hw_tools(L):
    t = lab3(L)
    title = t('A network technician\'s tool kit', 'O kit de ferramentas do técnico de redes', 'El kit de herramientas del técnico de redes')
    W, H = 940, 560
    b = ''
    cells = [(150, 120), (470, 120), (790, 120), (150, 340), (470, 340), (790, 340)]
    # 1 crimper
    x, y = cells[0]
    b += PATH(f'M{x - 90},{y + 40} L{x - 10},{y} L{x + 80},{y + 20}', 'none', '#dc2626', 16) + PATH(f'M{x - 90},{y + 60} L{x - 10},{y + 20} L{x + 80},{y + 60}', 'none', '#1f2937', 16)
    b += R(x - 34, y - 6, 50, 40, 'url(#gMetal)', '#334155', 1.5, 6) + R(x - 26, y + 4, 14, 12, '#0f172a', 'none', 0, 1) + R(x - 6, y + 4, 10, 10, '#0f172a', 'none', 0, 1)
    # 2 punch-down
    x, y = cells[1]
    b += R(x - 110, y + 10, 150, 36, '#f59e0b', '#92400e', 2, 18) + R(x + 40, y + 20, 40, 14, 'url(#gMetalH)', '#334155', 1.5, 2) + PATH(f'M{x + 80},{y + 20} L{x + 98},{y + 27} L{x + 80},{y + 34} Z', 'url(#gMetal)', '#334155', 1.2)
    # 3 cable tester main + remote
    x, y = cells[2]
    b += R(x - 100, y - 20, 110, 90, '#facc15', '#854d0e', 2, 12) + R(x - 88, y - 8, 86, 30, '#0f172a', '#334155', 1, 4)
    for i in range(8):
        b += CIR(x - 82 + i * 11, y + 40, 3.5, '#22c55e', '#14532d', 0.8)
    b += text(x - 45, y + 13, '1 2 3 4 5 6 7 8', 8, 800, '#22c55e', mono=True)
    b += R(x + 30, y, 60, 60, '#facc15', '#854d0e', 2, 10) + port_rj45(x + 47, y + 18, 26, 22, False)
    b += PATH(f'M{x - 45},{y + 70} C{x - 45},{y + 110} {x + 60},{y + 110} {x + 60},{y + 60}', 'none', '#2563eb', 4)
    # 4 tone generator and probe
    x, y = cells[3]
    b += R(x - 110, y - 10, 70, 60, '#ef4444', '#7f1d1d', 2, 10) + LN(x - 100, y + 50, x - 110, y + 90, '#dc2626', 2.5) + LN(x - 60, y + 50, x - 50, y + 90, '#111827', 2.5)
    b += CIR(x - 110, y + 92, 4, 'url(#gMetal)', '#334155', 1) + CIR(x - 50, y + 92, 4, 'url(#gMetal)', '#334155', 1)
    b += PATH(f'M{x - 10},{y + 70} L{x + 70},{y - 10} L{x + 90},{y + 10} L{x + 10},{y + 90} Z', '#facc15', '#854d0e', 2) + PATH(f'M{x + 80},{y} L{x + 105},{y - 25}', 'none', '#334155', 5)
    for k in range(3):
        b += PATH(f'M{x + 100 + k * 8},{y - 40 - k * 4} q6,6 0,12', 'none', '#be123c', 1.6)
    # 5 loopback plug and stripper
    x, y = cells[4]
    b += R(x - 110, y, 40, 26, '#e0f2fe', '#64748b', 1.5, 3) + R(x - 70, y + 4, 26, 18, '#e11d48', '#881337', 1.5, 4)
    b += PATH(f'M{x - 44},{y + 8} c20,-14 20,24 0,10', 'none', '#e11d48', 3)
    b += PATH(f'M{x + 10},{y + 30} L{x + 100},{y - 10} L{x + 110},{y + 6} L{x + 20},{y + 46} Z', '#16a34a', '#14532d', 2) + CIR(x + 92, y + 0, 6, '#ffffff', '#14532d', 1.5)
    # 6 fiber: visual fault locator and cleaner
    x, y = cells[5]
    b += R(x - 110, y + 4, 120, 26, '#e5e7eb', '#475569', 2, 12) + R(x + 10, y + 10, 16, 14, 'url(#gMetalH)', '#334155', 1.2, 2)
    b += PATH(f'M{x + 26},{y + 17} L{x + 80},{y + 4} M{x + 26},{y + 17} L{x + 80},{y + 30}', 'none', '#ef4444', 2, "stroke-dasharray='4 3'")
    b += R(x - 60, y + 56, 90, 30, '#38bdf8', '#075985', 2, 8) + text(x - 15, y + 76, 'CLEAN', 10, 800, '#ffffff')
    names = [(t('Crimper', 'Alicate de crimpagem', 'Crimpadora'), t('Fixes an RJ45 plug onto a cable', 'Fixa o conector RJ45 no cabo', 'Fija el conector RJ45 al cable')),
             (t('Punch-down tool', 'Ferramenta punch-down', 'Herramienta punch-down'), t('Seats wires in jacks, panels and 110 or 66 blocks', 'Insere fios em tomadas, painéis e blocos 110 ou 66', 'Inserta cables en tomas, paneles y bloques 110 o 66')),
             (t('Cable tester (main and remote)', 'Testador de cabos (principal e remoto)', 'Probador de cables (principal y remoto)'), t('Lights 1 to 8 in order = wired correctly', 'Luzes de 1 a 8 em ordem = cabo correto', 'Luces de 1 a 8 en orden = cable correcto')),
             (t('Tone generator and probe', 'Gerador de tom e sonda', 'Generador de tono y sonda'), t('Find which cable is which: the probe beeps near the right one', 'Descobre qual cabo é qual: a sonda apita perto do certo', 'Encuentra qué cable es cuál: la sonda pita cerca del correcto')),
             (t('Loopback plug and cable stripper', 'Plugue de loopback e decapador', 'Conector de bucle y pelacables'), t('Test a port by itself; remove the jacket without nicking wires', 'Testa a porta sozinha; tira a capa sem ferir os fios', 'Prueba un puerto solo; quita la cubierta sin dañar los hilos')),
             (t('Visual fault locator and fiber cleaner', 'Localizador visual de falhas e limpador de fibra', 'Localizador visual de fallos y limpiador de fibra'), t('Red light shows breaks; always clean connectors before plugging in', 'A luz vermelha mostra quebras; limpe os conectores antes de encaixar', 'La luz roja muestra roturas; limpie siempre los conectores antes de conectar'))]
    for (x, y), (n, d) in zip(cells, names):
        b += text(x, y + 130, n, 13.5, 800, INK, wrapn=34) + text(x, y + 152 + (16 if len(n) > 34 else 0), d, 11.5, 700, MUTED, wrapn=40)
    note = t('A multimeter, a label printer, a flashlight and a laptop with a USB-to-serial console cable complete the kit.', 'Multímetro, rotuladora, lanterna e um notebook com cabo de console USB-serial completam o kit.', 'Un multímetro, una rotuladora, una linterna y un portátil con cable de consola USB-serie completan el kit.')
    return hw_svg(W, H, b, title, note)


# ---------------------------------------------------------------- Ports and connectors on computers
def hw_ports(L):
    t = lab3(L)
    title = t('Ports you will find on computers and displays', 'Portas encontradas em computadores e monitores', 'Puertos que encontrará en ordenadores y monitores')
    W, H = 940, 600
    b = ''
    cells = []
    for r in range(3):
        for c in range(4):
            cells.append((130 + c * 225, 110 + r * 170))

    def frame(x, y):
        return R(x - 95, y - 50, 190, 100, 'url(#gDark)', '#020617', 1.5, 10)

    shapes = []
    # USB-A
    shapes.append(R(-30, -12, 60, 24, '#0f172a', '#cbd5e1', 2, 2) + R(-24, -6, 48, 8, '#1d4ed8', 'none', 0, 1))
    # USB-C
    shapes.append(R(-22, -8, 44, 16, '#0f172a', '#cbd5e1', 2, 8) + R(-14, -2, 28, 4, '#94a3b8', 'none', 0, 2))
    # Thunderbolt / USB4 (USB-C with bolt)
    shapes.append(R(-22, -8, 44, 16, '#0f172a', '#cbd5e1', 2, 8) + R(-14, -2, 28, 4, '#94a3b8', 'none', 0, 2) + PATH('M34,-16 L28,-2 L36,-2 L30,14', 'none', '#facc15', 2.5))
    # HDMI
    shapes.append(PATH('M-34,-12 L34,-12 L34,2 L26,12 L-26,12 L-34,2 Z', '#0f172a', '#cbd5e1', 2))
    # DisplayPort
    shapes.append(PATH('M-30,-12 L30,-12 L30,12 L-22,12 L-30,4 Z', '#0f172a', '#cbd5e1', 2))
    # VGA
    s = PATH('M-38,-14 L38,-14 L32,14 L-32,14 Z', '#1d4ed8', '#cbd5e1', 2)
    for row, n, off in ((-7, 5, -24), (0, 5, -20), (7, 5, -24)):
        for k in range(n):
            s += CIR(off + k * 12 + (4 if row == 0 else 0), row, 2.2, '#0f172a', 'none', 0)
    shapes.append(s)
    # DVI
    s = R(-40, -14, 70, 28, '#f8fafc', '#cbd5e1', 2, 3)
    for rr in range(3):
        for k in range(8):
            s += R(-36 + k * 7, -10 + rr * 8, 4, 4, '#0f172a', 'none', 0, 0)
    s += R(18, -4, 10, 8, '#0f172a', 'none', 0, 1)
    shapes.append(s)
    # RJ45
    shapes.append(port_rj45(-16, -14, 32, 28, True))
    # RJ11
    shapes.append(R(-12, -11, 24, 22, '#0f172a', '#cbd5e1', 2, 2) + ''.join(LN(-6 + i * 4, -8, -6 + i * 4, -3, '#fbbf24', 1.2) for i in range(4)) + R(-5, 6, 10, 5, '#475569', 'none', 0, 1))
    # 3.5 mm audio
    shapes.append(CIR(-20, 0, 12, '#16a34a', '#cbd5e1', 2) + CIR(-20, 0, 5, '#0f172a', 'none', 0) + CIR(20, 0, 12, '#ec4899', '#cbd5e1', 2) + CIR(20, 0, 5, '#0f172a', 'none', 0))
    # SD card slot
    shapes.append(R(-36, -5, 72, 10, '#0f172a', '#cbd5e1', 2, 2))
    # DC barrel / power
    shapes.append(CIR(0, 0, 14, '#0f172a', '#cbd5e1', 2) + CIR(0, 0, 4, '#cbd5e1', 'none', 0))
    names = [('USB-A', t('the classic rectangle; blue inside = USB 3', 'o retângulo clássico; azul por dentro = USB 3', 'el rectángulo clásico; azul dentro = USB 3')),
             ('USB-C', t('oval, reversible: data, video and power', 'oval e reversível: dados, vídeo e energia', 'ovalado y reversible: datos, vídeo y energía')),
             ('Thunderbolt / USB4', t('USB-C shape with a lightning bolt icon', 'formato USB-C com o ícone de raio', 'forma USB-C con el icono de rayo')),
             ('HDMI', t('TVs and monitors: video + audio', 'TVs e monitores: vídeo + áudio', 'TV y monitores: vídeo + audio')),
             ('DisplayPort', t('monitors; one corner cut off', 'monitores; um canto cortado', 'monitores; una esquina cortada')),
             ('VGA', t('old analog video, 15 pins, often blue', 'vídeo analógico antigo, 15 pinos, muitas vezes azul', 'vídeo analógico antiguo, 15 pines, a menudo azul')),
             ('DVI', t('older digital video, white, wide', 'vídeo digital mais antigo, branco e largo', 'vídeo digital antiguo, blanco y ancho')),
             ('RJ45', t('wired network (Ethernet), 8 pins', 'rede cabeada (Ethernet), 8 pinos', 'red cableada (Ethernet), 8 pines')),
             ('RJ11', t('phone line, smaller, 4 or 6 positions', 'linha telefônica, menor, 4 ou 6 posições', 'línea telefónica, más pequeño, 4 o 6 posiciones')),
             (t('3.5 mm audio', 'Áudio 3,5 mm', 'Audio 3,5 mm'), t('green = headphones/speakers, pink = microphone', 'verde = fone/caixas, rosa = microfone', 'verde = auriculares/altavoces, rosa = micrófono')),
             (t('SD card slot', 'Leitor de cartão SD', 'Ranura de tarjeta SD'), t('cameras and memory cards', 'câmeras e cartões de memória', 'cámaras y tarjetas de memoria')),
             (t('DC power input', 'Entrada de energia DC', 'Entrada de corriente DC'), t('barrel jack on older laptops and devices', 'conector redondo em notebooks e aparelhos antigos', 'conector redondo en portátiles y equipos antiguos'))]
    for (x, y), sh, (n, d) in zip(cells, shapes, names):
        b += R(x - 95, y - 50, 190, 64, 'url(#gDark)', '#020617', 1.5, 10)
        b += f"<g transform='translate({x},{y - 18})'>{sh}</g>"
        b += text(x, y + 36, n, 13.5, 800, INK) + text(x, y + 54, d, 10.5, 700, MUTED, wrapn=34)
    return hw_svg(W, H, b, title)


# ---------------------------------------------------------------- Memory and storage
def hw_memstore(L):
    t = lab3(L)
    title = t('Memory and storage: what they look like', 'Memória e armazenamento: como são', 'Memoria y almacenamiento: cómo son')
    W, H = 940, 660
    b = ''
    # DIMM
    def stick(x, y, w, h, notch, chips):
        s = R(x, y, w, h, 'url(#gBoard)', '#052e16', 1.5, 3)
        for i in range(chips):
            s += R(x + 12 + i * (w - 24) / chips, y + 10, (w - 24) / chips - 8, h * 0.45, '#0f172a', '#334155', 1, 1)
        for i in range(int(w / 5)):
            s += R(x + 3 + i * 5, y + h - 12, 3, 10, 'url(#gCopper)', 'none', 0, 0)
        s += R(x + notch - 4, y + h - 13, 8, 14, '#ffffff', 'none', 0, 0)
        return s
    b += stick(60, 70, 380, 70, 380 * 0.55, 8)
    b += text(250, 162, t('DIMM: desktop memory (about 13 cm)', 'DIMM: memória de desktop (cerca de 13 cm)', 'DIMM: memoria de sobremesa (unos 13 cm)'), 13, 800, INK)
    b += stick(60, 190, 200, 70, 200 * 0.4, 4)
    b += text(160, 282, t('SO-DIMM: laptop memory (about 7 cm)', 'SO-DIMM: memória de notebook (cerca de 7 cm)', 'SO-DIMM: memoria de portátil (unos 7 cm)'), 13, 800, INK)
    b += callout(60 + 380 * 0.55, 140, 480, 120, t('The notch position differs between DDR4 and DDR5, so the wrong type will not fit', 'A posição do chanfro muda entre DDR4 e DDR5, por isso o tipo errado não encaixa', 'La posición de la muesca cambia entre DDR4 y DDR5, así que el tipo equivocado no encaja'), 'right', 11.5, 34)
    # HDD with cover off
    hx, hy = 60, 320
    b += R(hx, hy, 200, 250, 'url(#gMetal)', '#334155', 2, 10)
    b += CIR(hx + 100, hy + 100, 80, '#e2e8f0', '#64748b', 1.5) + CIR(hx + 100, hy + 100, 60, '#f1f5f9', '#cbd5e1', 1) + CIR(hx + 100, hy + 100, 16, '#94a3b8', '#475569', 1.5)
    b += PATH(f'M{hx + 160},{hy + 210} L{hx + 120},{hy + 70}', 'none', '#475569', 8) + CIR(hx + 160, hy + 210, 16, '#334155', '#0f172a', 1.5) + R(hx + 114, hy + 62, 10, 12, '#0f172a', 'none', 0, 1)
    b += text(hx + 100, hy + 270, t('3.5" HDD (cover removed)', 'HDD de 3,5" (sem tampa)', 'HDD de 3,5" (sin tapa)'), 13, 800, INK)
    b += callout(hx + 60, hy + 70, hx + 230, hy + 30, t('Spinning platters store the data', 'Pratos giratórios guardam os dados', 'Los platos giratorios guardan los datos'), 'right', 11, 20)
    b += callout(hx + 120, hy + 68, hx + 230, hy + 90, t('Read/write head on an arm: never move a running disk', 'Cabeça de leitura/gravação num braço: não mova o disco ligado', 'Cabezal de lectura/escritura en un brazo: no mueva el disco encendido'), 'right', 11, 20)
    # 2.5 SSD
    sx, sy = 450, 330
    b += R(sx, sy, 150, 200, '#1e293b', '#020617', 2, 8) + R(sx + 20, sy + 30, 110, 40, '#334155', 'none', 0, 4) + text(sx + 75, sy + 55, 'SSD', 14, 800, '#e2e8f0')
    b += R(sx + 20, sy + 200, 50, 10, '#0f172a', '#64748b', 1, 1) + R(sx + 80, sy + 200, 50, 10, '#0f172a', '#64748b', 1, 1)
    b += text(sx + 75, sy + 240, t('2.5" SATA SSD', 'SSD SATA de 2,5"', 'SSD SATA de 2,5"'), 13, 800, INK)
    b += text(sx + 75, sy + 258, t('data + power connectors', 'conectores de dados + energia', 'conectores de datos + energía'), 11, 700, MUTED)
    # M.2
    mx, my = 650, 340
    b += R(mx, my, 240, 50, '#0f172a', '#334155', 1.5, 3)
    for i in range(3):
        b += R(mx + 40 + i * 58, my + 10, 46, 30, '#334155', '#475569', 1, 2)
    b += R(mx - 6, my + 6, 8, 38, 'url(#gCopper)', '#92400e', 0.8, 1) + R(mx - 6, my + 12, 8, 4, '#ffffff', 'none', 0, 0)
    b += CIR(mx + 236, my + 25, 6, '#ffffff', '#64748b', 1)
    b += text(mx + 120, my + 75, t('M.2 2280 NVMe SSD (22 mm × 80 mm)', 'SSD NVMe M.2 2280 (22 mm × 80 mm)', 'SSD NVMe M.2 2280 (22 mm × 80 mm)'), 13, 800, INK)
    b += text(mx + 120, my + 93, t('one notch (M key) = usually NVMe; two notches (B+M) = usually SATA', 'um chanfro (chave M) = em geral NVMe; dois (B+M) = em geral SATA', 'una muesca (clave M) = normalmente NVMe; dos (B+M) = normalmente SATA'), 10.5, 700, MUTED, wrapn=44)
    b += text(mx + 120, my + 128, t('held by one small screw at the end', 'preso por um parafuso pequeno na ponta', 'sujeto por un tornillo pequeño en el extremo'), 10.5, 700, MUTED)
    note = t('Speed, roughly: HDD ~150 MB/s, SATA SSD ~550 MB/s, NVMe SSD 3,000 MB/s and up.', 'Velocidade, aproximadamente: HDD ~150 MB/s, SSD SATA ~550 MB/s, SSD NVMe a partir de 3.000 MB/s.', 'Velocidad aproximada: HDD ~150 MB/s, SSD SATA ~550 MB/s, SSD NVMe desde 3.000 MB/s.')
    return hw_svg(W, H, b, title, note)


# ---------------------------------------------------------------- Fiber cable, connectors and SFP
def hw_fiber(L):
    t = lab3(L)
    title = t('Fiber optic cable, connectors and transceivers', 'Fibra óptica: cabo, conectores e transceptores', 'Fibra óptica: cable, conectores y transceptores')
    W, H = 940, 500
    b = ''
    # cross-section
    cx, cy = 150, 170
    for r, c, n in [(90, '#facc15', 0), (70, '#f8fafc', 1), (50, '#e0f2fe', 2), (12, '#38bdf8', 3)]:
        b += CIR(cx, cy, r, c, '#475569', 1.5)
    b += callout(cx, cy, 330, 90, t('Core: the light travels here (9 µm single-mode, 50 µm multimode)', 'Núcleo: a luz viaja aqui (9 µm monomodo, 50 µm multimodo)', 'Núcleo: la luz viaja aquí (9 µm monomodo, 50 µm multimodo)'), 'right', 11.5, 30)
    b += callout(cx + 30, cy + 20, 330, 150, t('Cladding keeps the light inside the core', 'A casca mantém a luz dentro do núcleo', 'El revestimiento mantiene la luz en el núcleo'), 'right', 11.5, 30)
    b += callout(cx + 55, cy + 40, 330, 200, t('Buffer coating', 'Revestimento (buffer)', 'Recubrimiento (buffer)'), 'right', 11.5, 30)
    b += callout(cx + 70, cy + 60, 330, 250, t('Jacket: yellow = single-mode, aqua or orange = multimode', 'Capa: amarela = monomodo; água ou laranja = multimodo', 'Cubierta: amarilla = monomodo; aguamarina o naranja = multimodo'), 'right', 11.5, 30)
    # connectors on the right
    def lc(x, y):
        s = R(x, y, 26, 54, '#1d4ed8', '#1e3a8a', 1.5, 3) + R(x + 9, y + 54, 8, 14, '#f8fafc', '#475569', 1, 1) + R(x + 5, y - 10, 16, 12, '#1d4ed8', '#1e3a8a', 1.2, 2)
        return s
    ox = 640
    b += lc(ox, 80) + lc(ox + 30, 80) + R(ox - 2, 66, 60, 10, '#1d4ed8', '#1e3a8a', 1.5, 3) + PATH(f'M{ox + 13},{70} L{ox + 13},{40} M{ox + 43},{70} L{ox + 43},{40}', 'none', '#facc15', 5)
    b += text(ox + 28, 170, t('LC duplex', 'LC duplex', 'LC dúplex'), 13, 800, INK) + text(ox + 28, 186, t('small; on SFPs and switches', 'pequeno; em SFPs e switches', 'pequeño; en SFP y switches'), 10.5, 700, MUTED)
    sx = 800
    b += R(sx, 70, 44, 64, '#16a34a', '#14532d', 1.5, 3) + R(sx + 16, 134, 12, 16, '#f8fafc', '#475569', 1, 1) + PATH(f'M{sx + 22},{70} L{sx + 22},{40}', 'none', '#facc15', 5)
    b += text(sx + 22, 170, 'SC/APC', 13, 800, INK) + text(sx + 22, 186, t('square, push-pull; green = angled (APC), blue = UPC', 'quadrado, de encaixe; verde = angulado (APC), azul = UPC', 'cuadrado, de presión; verde = en ángulo (APC), azul = UPC'), 10.5, 700, MUTED, wrapn=22)
    # SFP module
    fx, fy = 120, 330
    b += R(fx, fy, 300, 70, 'url(#gMetal)', '#334155', 2, 4) + R(fx + 300, fy + 10, 60, 50, '#0f172a', '#334155', 1.5, 3)
    b += R(fx + 310, fy + 18, 16, 34, '#f8fafc', '#475569', 1, 2) + R(fx + 334, fy + 18, 16, 34, '#f8fafc', '#475569', 1, 2)
    b += PATH(f'M{fx + 360},{fy + 15} L{fx + 400},{fy + 15} L{fx + 400},{fy + 55} L{fx + 360},{fy + 55}', 'none', '#1d4ed8', 4)
    b += R(fx - 18, fy + 20, 18, 30, '#16a34a', '#14532d', 1, 1)
    for i in range(10):
        b += R(fx - 16 + 0, fy + 22 + i * 2.6, 14, 1.4, 'url(#gCopper)', 'none', 0, 0)
    b += text(fx + 150, fy + 40, 'SFP+  10G  LR  1310 nm', 12, 800, '#0f172a', mono=True)
    b += text(fx + 180, fy + 100, t('SFP / SFP+ transceiver: slides into a switch port; LC connectors on the end', 'Transceptor SFP / SFP+: encaixa na porta do switch; conectores LC na ponta', 'Transceptor SFP / SFP+: se inserta en el puerto del switch; conectores LC en el extremo'), 12.5, 800, INK)
    b += text(fx + 180, fy + 120, t('The label tells speed, reach and wavelength. Both ends must match.', 'A etiqueta indica velocidade, alcance e comprimento de onda. As duas pontas precisam combinar.', 'La etiqueta indica velocidad, alcance y longitud de onda. Ambos extremos deben coincidir.'), 11, 700, MUTED)
    # TX/RX
    b += R(560, 300, 340, 140, '#f8fafc', '#cbd5e1', 1.5, 10)
    b += text(730, 325, t('Duplex fiber: transmit to receive', 'Fibra duplex: transmissão para recepção', 'Fibra dúplex: transmisión a recepción'), 12.5, 800, INK)
    b += R(580, 345, 60, 70, '#0f172a', '#334155', 1.5, 4) + R(820, 345, 60, 70, '#0f172a', '#334155', 1.5, 4)
    b += text(610, 370, 'TX', 11, 800, '#facc15') + text(610, 400, 'RX', 11, 800, '#38bdf8') + text(850, 370, 'TX', 11, 800, '#facc15') + text(850, 400, 'RX', 11, 800, '#38bdf8')
    b += PATH('M640,366 C720,366 740,396 820,396', 'none', '#facc15', 3) + PATH('M640,396 C720,396 740,366 820,366', 'none', '#38bdf8', 3)
    note = t('Dust is the most common cause of fiber problems: clean and inspect every connector before mating it.', 'Poeira é a causa mais comum de problemas em fibra: limpe e inspecione cada conector antes de encaixar.', 'El polvo es la causa más común de problemas de fibra: limpie e inspeccione cada conector antes de conectarlo.')
    return hw_svg(W, H, b, title, note)


# ---------------------------------------------------------------- Access point, PoE switch and injector
def hw_ap(L):
    t = lab3(L)
    title = t('Ceiling access point powered over Ethernet (PoE)', 'Ponto de acesso de teto alimentado por Ethernet (PoE)', 'Punto de acceso de techo alimentado por Ethernet (PoE)')
    W, H = 940, 480
    b = R(30, 50, 880, 26, '#e2e8f0', '#94a3b8', 1, 2) + text(470, 68, t('ceiling', 'teto', 'techo'), 11, 700, MUTED)
    # AP
    b += f"<ellipse cx='240' cy='130' rx='130' ry='38' fill='url(#gPlastic)' stroke='#64748b' stroke-width='2'/>" + R(170, 76, 140, 20, '#cbd5e1', '#64748b', 1.5, 4)
    b += CIR(240, 140, 6, '#38bdf8', '#0369a1', 1)
    for k in range(3):
        b += PATH(f'M{200 - k * 18},{185 + k * 14} Q240,{205 + k * 20} {280 + k * 18},{185 + k * 14}', 'none', '#38bdf8', 2.5)
    b += PATH('M300,86 C420,86 480,120 560,200', 'none', '#2563eb', 6)
    b += callout(240, 140, 100, 280, t('Access point: one Ethernet cable brings both data and power', 'Ponto de acesso: um único cabo Ethernet leva dados e energia', 'Punto de acceso: un solo cable Ethernet lleva datos y energía'), 'right', 12, 34)
    # PoE switch
    sx, sy = 520, 200
    b += R(sx, sy, 360, 60, 'url(#gDark)', '#020617', 2, 6)
    for i in range(8):
        b += port_rj45(sx + 20 + i * 36, sy + 22, 26, 22, True)
    b += text(sx + 330, sy + 36, 'PoE+', 12, 800, '#facc15')
    b += callout(sx + 200, sy + 60, sx + 120, sy + 110, t('PoE switch: ports supply power to APs, phones and cameras (802.3af/at/bt)', 'Switch PoE: as portas fornecem energia a APs, telefones e câmeras (802.3af/at/bt)', 'Switch PoE: los puertos alimentan AP, teléfonos y cámaras (802.3af/at/bt)'), 'right', 12, 36)
    # injector alternative
    ix, iy = 120, 360
    b += R(ix, iy, 120, 60, 'url(#gPlastic)', '#64748b', 2, 8) + port_rj45(ix + 14, iy + 22, 26, 22, False) + port_rj45(ix + 80, iy + 22, 26, 22, False)
    b += text(ix + 27, iy + 15, 'LAN', 9, 800, INK) + text(ix + 93, iy + 15, 'PoE', 9, 800, INK)
    b += PATH(f'M{ix + 60},{iy + 60} L{ix + 60},{iy + 90}', 'none', '#111827', 4)
    b += callout(ix + 120, iy + 30, ix + 160, iy + 40, t('PoE injector: adds power when the switch has no PoE. "LAN" from the switch, "PoE" to the AP.', 'Injetor PoE: acrescenta energia quando o switch não tem PoE. "LAN" vem do switch, "PoE" vai para o AP.', 'Inyector PoE: añade energía cuando el switch no tiene PoE. "LAN" viene del switch, "PoE" va al AP.'), 'right', 12, 52)
    note = t('PoE budget: add up what every device needs (watts) and check the switch can supply it all.', 'Orçamento PoE: some o consumo de cada aparelho (watts) e confira se o switch fornece tudo.', 'Presupuesto PoE: sume lo que consume cada equipo (vatios) y compruebe que el switch puede suministrarlo.')
    return hw_svg(W, H, b, title, note)


HW.update({'hw-tools': ('tools', T('Network tool kit', 'Kit de ferramentas de rede', 'Kit de herramientas de red')),
           'hw-ports': ('pc', T('Ports and connectors', 'Portas e conectores', 'Puertos y conectores')),
           'hw-memstore': ('pc', T('Memory and storage', 'Memória e armazenamento', 'Memoria y almacenamiento')),
           'hw-fiber': ('cable', T('Fiber cable, connectors and SFP', 'Fibra, conectores e SFP', 'Fibra, conectores y SFP')),
           'hw-ap': ('net', T('Access point and PoE', 'Ponto de acesso e PoE', 'Punto de acceso y PoE'))})
FIGS.update({'hw-tools': hw_tools, 'hw-ports': hw_ports, 'hw-memstore': hw_memstore, 'hw-fiber': hw_fiber, 'hw-ap': hw_ap})
