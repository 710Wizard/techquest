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


def legend(items, x0, y0, colw=440, rows=4, size=12.5, wrapn=52, start=1, step=30):
    s = ''
    for i, lab in enumerate(items):
        c, r = divmod(i, rows)
        x, y = x0 + c * colw, y0 + r * step
        s += badge(x, y, i + start) + text(x + 18, y + 4.5, lab, size, 700, INK, anchor='start', wrapn=wrapn)
    return s


def hw_svg(W, H, body, title, note=None):
    b = DEFS + text(W / 2, 30, title, 19, 700) + body
    if note:
        n = int(W / 6.3)
        b += text(W / 2, H - 14 - (14.4 if len(note) > n else 0), note, 11.5, 700, MUTED, wrapn=n if len(note) > n else None)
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
    b += legend([t('Connecting blocks pressed onto the wires, color-coded by pair', 'Blocos de conexão encaixados sobre os fios, com cores por par', 'Bloques de conexión sobre los cables, con colores por par'),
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
    b += callout(rx + 120, y2 - 2, rx - 40, y3 + 110, t('Patch cables: short cords from panel to switch (color by use)', 'Patch cords: cabos curtos do painel ao switch (cor por uso)', 'Latiguillos: cables cortos del panel al switch (color por uso)'), 'left', 11.5, 26)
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
    b += callout(kx + 75, ky + 80, kx - 40, ky + 140, t('Color labels show where each wire goes (T568A or T568B)', 'Etiquetas coloridas mostram onde vai cada fio (T568A ou T568B)', 'Etiquetas de color indican dónde va cada cable (T568A o T568B)'), 'left', 11.5, 24)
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


# ================================================================ Batch 2
def nums(b, pts, start=1):
    """Numbered badges at (x, y) positions; returns body."""
    for i, (x, y) in enumerate(pts):
        b += badge(x, y, i + start)
    return b


# ---------------------------------------------------------------- Inside a laptop
def hw_laptop(L):
    t = lab3(L)
    title = t('Inside a laptop (bottom cover removed)', 'Por dentro de um notebook (sem a tampa inferior)', 'Dentro de un portátil (sin la tapa inferior)')
    W, H = 940, 640
    lx, ly, lw, lh = 140, 60, 660, 380
    b = R(lx - 10, ly - 10, lw + 20, lh + 20, 'url(#gDark)', '#020617', 2, 22) + R(lx, ly, lw, lh, '#1e293b', '#334155', 1.5, 16)
    # mainboard (top area)
    b += PATH(f'M{lx + 20},{ly + 20} L{lx + 640},{ly + 20} L{lx + 640},{ly + 170} L{lx + 420},{ly + 170} L{lx + 420},{ly + 120} L{lx + 20},{ly + 120} Z', 'url(#gBoard)', '#052e16', 2)
    # fan + heatpipe + CPU
    b += fan(lx + 90, ly + 72, 40)
    b += R(lx + 150, ly + 60, 230, 14, 'url(#gCopper)', '#92400e', 1, 7)
    b += R(lx + 300, ly + 40, 60, 54, 'url(#gMetal)', '#334155', 1.5, 4)
    # vents
    for i in range(10):
        b += LN(lx + 40 + i * 9, ly + 2, lx + 40 + i * 9, ly + 14, '#475569', 2)
    # SO-DIMM
    b += R(lx + 430, ly + 34, 150, 34, 'url(#gBoard)', '#052e16', 1.5, 2) + R(lx + 436, ly + 40, 30, 18, '#0f172a', 'none', 0, 1) + R(lx + 474, ly + 40, 30, 18, '#0f172a', 'none', 0, 1) + R(lx + 512, ly + 40, 30, 18, '#0f172a', 'none', 0, 1)
    # M.2 SSD
    b += R(lx + 440, ly + 92, 150, 26, '#0f172a', '#64748b', 1.2, 2) + R(lx + 452, ly + 97, 30, 16, '#334155', 'none', 0, 1) + R(lx + 490, ly + 97, 30, 16, '#334155', 'none', 0, 1)
    # Wi-Fi card + antenna cables
    b += R(lx + 440, ly + 130, 50, 30, '#0f172a', '#64748b', 1.2, 2) + PATH(f'M{lx + 460},{ly + 130} C{lx + 460},{ly + 10} {lx + 600},{ly + 10} {lx + 640},{ly + 6}', 'none', '#f8fafc', 2) + PATH(f'M{lx + 476},{ly + 130} C{lx + 476},{ly + 20} {lx + 620},{ly + 18} {lx + 650},{ly + 14}', 'none', '#111827', 2)
    # ports on sides
    for i, y in enumerate([ly + 60, ly + 90]):
        b += R(lx - 4, y, 14, 18, '#0f172a', '#94a3b8', 1.2, 6)
    b += R(lx + lw - 10, ly + 60, 14, 22, '#0f172a', '#94a3b8', 1.2, 2)
    # CMOS / RTC coin cell
    b += CIR(lx + 400, ly + 145, 10, 'url(#gMetal)', '#334155', 1.2)
    # battery (bottom area)
    bx, by = lx + 120, ly + 190
    b += R(bx, by, 420, 150, '#111827', '#475569', 2, 8)
    for k in range(3):
        b += R(bx + 12 + k * 136, by + 14, 124, 122, '#1f2937', '#374151', 1, 6)
    b += R(bx + 170, by - 16, 60, 18, '#f8fafc', '#475569', 1, 2)
    # speakers
    b += R(lx + 30, ly + 230, 70, 100, '#0f172a', '#334155', 1.5, 8) + R(lx + 560, ly + 230, 70, 100, '#0f172a', '#334155', 1.5, 8)
    # trackpad ribbon / keyboard connector
    b += R(lx + 280, ly + 350, 100, 14, '#f59e0b', '#92400e', 1, 2)
    b = nums(b, [(lx + 90, ly + 72 - 52), (lx + 330, ly + 30), (lx + 505, ly + 22), (lx + 515, ly + 82), (lx + 465, ly + 172), (lx + 400, ly + 124),
                 (bx + 210, by + 75), (bx + 200, by - 28), (lx + 65, ly + 280), (lx + 330, ly + 340), (lx - 18, ly + 75)])
    b += legend([t('Cooling fan; it blows hot air out of the vents', 'Ventoinha: sopra o ar quente pelas saídas', 'Ventilador: expulsa el aire caliente por las rejillas'),
                 t('CPU under a copper heat pipe (often soldered)', 'CPU sob um tubo de calor de cobre (muitas vezes soldada)', 'CPU bajo un tubo de calor de cobre (a menudo soldada)'),
                 t('SO-DIMM memory slot (RAM may be soldered instead)', 'Slot de memória SO-DIMM (a RAM pode ser soldada)', 'Ranura SO-DIMM (la RAM puede ir soldada)'),
                 t('M.2 NVMe SSD, held by one screw', 'SSD NVMe M.2, preso por um parafuso', 'SSD NVMe M.2, sujeto con un tornillo'),
                 t('Wi-Fi card with two antenna cables to the screen', 'Placa Wi-Fi com dois cabos de antena até a tela', 'Tarjeta wifi con dos cables de antena a la pantalla'),
                 t('Coin cell for the clock and firmware settings', 'Bateria de relógio para hora e configurações', 'Pila para el reloj y la configuración'),
                 t('Lithium-ion battery: never puncture or bend it', 'Bateria de íons de lítio: nunca fure nem dobre', 'Batería de iones de litio: nunca la perfore ni doble'),
                 t('Battery connector: unplug it first, before any repair', 'Conector da bateria: desligue-o antes de qualquer reparo', 'Conector de batería: desconéctelo antes de cualquier reparación'),
                 t('Speakers', 'Alto-falantes', 'Altavoces'),
                 t('Ribbon cable to keyboard and touchpad (lift the latch)', 'Cabo flat do teclado e touchpad (levante a trava)', 'Cable plano al teclado y touchpad (levante el cierre)'),
                 t('USB-C ports for charging, data and display', 'Portas USB-C para carga, dados e vídeo', 'Puertos USB-C para carga, datos y pantalla')], 50, 482, colw=440, rows=6, size=11.5, wrapn=62)
    return hw_svg(W, H, b, title)


# ---------------------------------------------------------------- Motherboard close-up
def hw_motherboard(L):
    t = lab3(L)
    title = t('A desktop motherboard (ATX), seen from above', 'Uma placa-mãe de desktop (ATX), vista de cima', 'Una placa base de sobremesa (ATX), vista desde arriba')
    W, H = 940, 700
    mx, my, mw, mh = 230, 50, 480, 440
    b = R(mx, my, mw, mh, 'url(#gBoard)', '#052e16', 2, 6)
    for i in range(12):
        b += LN(mx + 12, my + 30 + i * 34, mx + mw - 12, my + 26 + i * 35, '#166534', 1, "opacity='0.6'")
    # rear I/O cover
    b += R(mx + 8, my + 10, 60, 150, 'url(#gDark)', '#020617', 1.5, 4)
    # VRM heatsinks
    b += R(mx + 80, my + 12, 150, 26, 'url(#gMetalH)', '#334155', 1.5, 4) + R(mx + 76, my + 44, 26, 120, 'url(#gMetalH)', '#334155', 1.5, 4)
    # CPU socket
    sx, sy = mx + 120, my + 56
    b += R(sx, sy, 110, 110, 'url(#gMetal)', '#334155', 2, 4) + R(sx + 16, sy + 16, 78, 78, '#b45309', '#78350f', 1.2, 2)
    for i in range(8):
        for k in range(8):
            b += CIR(sx + 22 + i * 9.5, sy + 22 + k * 9.5, 1.2, '#fde68a', 'none', 0)
    b += LN(sx + 112, sy + 10, sx + 112, sy + 100, '#cbd5e1', 3)
    # 8-pin EPS
    b += R(mx + 20, my + 170, 40, 18, '#0f172a', '#cbd5e1', 1.2, 2)
    # DIMM slots
    for i in range(4):
        x = mx + 270 + i * 22
        b += R(x, my + 30, 12, 190, '#1e293b' if i % 2 == 0 else '#334155', '#94a3b8', 1, 2) + R(x, my + 30, 12, 10, '#e2e8f0', 'none', 0, 1)
        b += text(x + 6, my + 236, ['A1', 'A2', 'B1', 'B2'][i], 9, 800, '#bbf7d0')
    # 24-pin ATX
    b += R(mx + 380, my + 60, 22, 90, '#0f172a', '#cbd5e1', 1.2, 2)
    # fan headers
    b += R(mx + 240, my + 20, 18, 8, '#f8fafc', 'none', 0, 1) + R(mx + 420, my + 30, 18, 8, '#f8fafc', 'none', 0, 1)
    # USB 3 header
    b += R(mx + 418, my + 180, 16, 44, '#1d4ed8', '#93c5fd', 1, 2)
    # PCIe x16 + x1 + M.2 heatsinks
    b += R(mx + 40, my + 262, 300, 16, '#0f172a', '#cbd5e1', 1.5, 2) + R(mx + 40, my + 262, 26, 16, '#cbd5e1', 'none', 0, 1)
    b += R(mx + 40, my + 330, 90, 12, '#0f172a', '#cbd5e1', 1.2, 2)
    b += R(mx + 40, my + 230, 260, 22, 'url(#gMetalH)', '#334155', 1.5, 4) + R(mx + 150, my + 300, 210, 22, 'url(#gMetalH)', '#334155', 1.5, 4)
    # chipset heatsink
    b += R(mx + 330, my + 340, 70, 60, 'url(#gMetalH)', '#334155', 1.5, 6)
    # SATA ports
    for i in range(4):
        b += R(mx + 440, my + 290 + i * 18, 26, 12, '#0f172a', '#cbd5e1', 1, 1)
    # CMOS battery
    b += CIR(mx + 200, my + 380, 16, 'url(#gMetal)', '#334155', 1.5)
    # BIOS chip
    b += R(mx + 250, my + 372, 26, 18, '#0f172a', '#64748b', 1, 1)
    # front panel + USB 2 headers
    b += R(mx + 380, my + 420, 50, 12, '#0f172a', '#cbd5e1', 1, 1) + R(mx + 300, my + 420, 34, 12, '#0f172a', '#cbd5e1', 1, 1)
    # audio header
    b += R(mx + 30, my + 420, 34, 12, '#0f172a', '#cbd5e1', 1, 1)
    pts = [(mx + 175, my + 111), (mx + 155, my + 25), (mx + 314, my + 125), (mx + 391, my + 105), (mx + 40, my + 179), (mx + 190, my + 270),
           (mx + 85, my + 336), (mx + 170, my + 241), (mx + 365, my + 370), (mx + 453, my + 317), (mx + 426, my + 202), (mx + 200, my + 380),
           (mx + 263, my + 381), (mx + 405, my + 426), (mx + 38, my + 85), (mx + 249, my + 24)]
    # leader badges offset slightly so they do not hide the part
    b = nums(b, [(x + 14, y - 14) for x, y in pts])
    b += legend([t('CPU socket (LGA) with retention lever', 'Soquete da CPU (LGA) com alavanca de fixação', 'Zócalo de la CPU (LGA) con palanca'),
                 t('VRM heatsinks: power for the CPU', 'Dissipadores dos VRMs: energia para a CPU', 'Disipadores VRM: energía para la CPU'),
                 t('DIMM slots: with two sticks use A2 and B2 (dual channel)', 'Slots DIMM: com dois pentes use A2 e B2 (dual channel)', 'Ranuras DIMM: con dos módulos use A2 y B2 (doble canal)'),
                 t('24-pin ATX main power connector', 'Conector de energia ATX de 24 pinos', 'Conector de alimentación ATX de 24 pines'),
                 t('8-pin EPS CPU power connector', 'Conector EPS de 8 pinos (energia da CPU)', 'Conector EPS de 8 pines (CPU)'),
                 t('PCIe x16 slot for the graphics card', 'Slot PCIe x16 para a placa de vídeo', 'Ranura PCIe x16 para la tarjeta gráfica'),
                 t('PCIe x1 slot for small cards', 'Slot PCIe x1 para placas pequenas', 'Ranura PCIe x1 para tarjetas pequeñas'),
                 t('M.2 slots under heatsinks', 'Slots M.2 sob dissipadores', 'Ranuras M.2 bajo disipadores'),
                 t('Chipset under its heatsink', 'Chipset sob o dissipador', 'Chipset bajo su disipador'),
                 t('SATA ports for drives', 'Portas SATA para unidades', 'Puertos SATA para unidades'),
                 t('USB 3 front-panel header (blue)', 'Conector USB 3 do painel frontal (azul)', 'Conector USB 3 del panel frontal (azul)'),
                 t('CMOS battery (CR2032)', 'Bateria do CMOS (CR2032)', 'Pila CMOS (CR2032)'),
                 t('Firmware (BIOS/UEFI) chip', 'Chip do firmware (BIOS/UEFI)', 'Chip del firmware (BIOS/UEFI)'),
                 t('Front-panel header: power button, reset, LEDs', 'Conector do painel frontal: botão, reset, LEDs', 'Conector del panel frontal: botón, reset, LED'),
                 t('Rear I/O ports (USB, network, audio, video)', 'Portas traseiras (USB, rede, áudio, vídeo)', 'Puertos traseros (USB, red, audio, vídeo)'),
                 t('CPU fan header (CPU_FAN)', 'Conector da ventoinha da CPU (CPU_FAN)', 'Conector del ventilador CPU (CPU_FAN)')], 40, 520, colw=450, rows=8, size=11.5, wrapn=62)
    return hw_svg(W, H, b, title)


# ---------------------------------------------------------------- Laser printer
def hw_laser(L):
    t = lab3(L)
    title = t('Inside a laser printer: the paper path', 'Por dentro de uma impressora a laser: o caminho do papel', 'Dentro de una impresora láser: el recorrido del papel')
    W, H = 940, 660
    px, py, pw, ph = 140, 60, 660, 380
    b = R(px, py, pw, ph, 'url(#gPlastic)', '#64748b', 2, 16)
    # paper tray bottom
    b += R(px + 40, py + 300, 520, 50, '#e2e8f0', '#64748b', 1.5, 4)
    for i in range(5):
        b += LN(px + 50, py + 310 + i * 6, px + 540, py + 310 + i * 6, '#ffffff', 3)
    # pickup roller
    b += CIR(px + 560, py + 290, 18, '#334155', '#0f172a', 1.5)
    # paper path curve
    b += PATH(f'M{px + 560},{py + 310} C{px + 640},{py + 300} {px + 640},{py + 200} {px + 560},{py + 190} L{px + 120},{py + 190} C{px + 60},{py + 190} {px + 60},{py + 60} {px + 140},{py + 40}', 'none', '#94a3b8', 3, "stroke-dasharray='8 6'")
    # laser scanner unit
    b += R(px + 300, py + 30, 180, 56, '#cbd5e1', '#475569', 1.5, 6) + PATH(f'M{px + 390},{py + 86} L{px + 380},{py + 140}', 'none', '#ef4444', 2.5) + CIR(px + 330, py + 58, 12, '#94a3b8', '#475569', 1)
    # toner cartridge with drum
    b += R(px + 300, py + 100, 200, 70, '#111827', '#475569', 2, 10)
    b += CIR(px + 380, py + 168, 22, '#16a34a', '#14532d', 2)
    b += CIR(px + 440, py + 150, 14, '#334155', '#0f172a', 1.5)
    # transfer roller under the path
    b += CIR(px + 380, py + 214, 14, '#475569', '#0f172a', 1.5)
    # fuser
    b += R(px + 140, py + 150, 110, 80, '#fee2e2', '#b91c1c', 2, 8) + CIR(px + 180, py + 176, 16, '#f87171', '#7f1d1d', 1.5) + CIR(px + 180, py + 206, 16, '#cbd5e1', '#475569', 1.5)
    b += text(px + 215, py + 170, '180 °C', 11, 800, '#b91c1c')
    # output tray
    b += R(px + 120, py + 18, 260, 10, '#e2e8f0', '#64748b', 1.5, 3)
    b = nums(b, [(px + 300, py + 325), (px + 560, py + 262), (px + 480, py + 30), (px + 340, py + 115), (px + 360, py + 168), (px + 380, py + 240), (px + 150, py + 150), (px + 250, py + 18)])
    b += legend([t('Paper tray', 'Bandeja de papel', 'Bandeja de papel'),
                 t('Pickup roller (and separation pad): worn rollers cause jams and double feeds', 'Rolo de tração (e almofada separadora): rolos gastos causam atolamentos', 'Rodillo de arrastre (y almohadilla): rodillos gastados causan atascos'),
                 t('Laser scanner: a laser and spinning mirror draw the page on the drum', 'Scanner laser: laser e espelho giratório desenham a página no cilindro', 'Escáner láser: láser y espejo giratorio dibujan la página en el tambor'),
                 t('Toner cartridge: fine plastic powder, often with the drum inside', 'Cartucho de toner: pó plástico fino, muitas vezes com o cilindro', 'Cartucho de tóner: polvo plástico fino, a menudo con el tambor'),
                 t('Imaging drum: light-sensitive; keep it out of bright light', 'Cilindro fotossensível: proteja da luz forte', 'Tambor fotosensible: protéjalo de la luz intensa'),
                 t('Transfer roller: pulls the toner from the drum onto the paper', 'Rolo de transferência: puxa o toner do cilindro para o papel', 'Rodillo de transferencia: pasa el tóner del tambor al papel'),
                 t('Fuser: heat and pressure melt the toner into the paper. HOT!', 'Fusor: calor e pressão derretem o toner no papel. QUENTE!', 'Fusor: calor y presión funden el tóner en el papel. ¡CALIENTE!'),
                 t('Output tray', 'Bandeja de saída', 'Bandeja de salida')], 50, 470, colw=440, rows=4, size=11.5, wrapn=62)
    b += text(W / 2, 600, t('The seven steps: processing, charging, exposing, developing, transferring, fusing, cleaning.', 'Os sete passos: processamento, carga, exposição, revelação, transferência, fusão e limpeza.', 'Los siete pasos: procesamiento, carga, exposición, revelado, transferencia, fusión y limpieza.'), 12.5, 800, INK)
    note = t('Toner spills: use a toner-rated vacuum, never an ordinary one; turn the printer off and let the fuser cool first.', 'Toner derramado: use aspirador próprio para toner, nunca um comum; desligue a impressora e espere o fusor esfriar.', 'Tóner derramado: use una aspiradora apta para tóner, nunca una normal; apague la impresora y deje enfriar el fusor.')
    return hw_svg(W, H, b, title, note)


# ---------------------------------------------------------------- Inkjet printer
def hw_inkjet(L):
    t = lab3(L)
    title = t('Inside an inkjet printer', 'Por dentro de uma impressora jato de tinta', 'Dentro de una impresora de inyección de tinta')
    W, H = 940, 560
    px, py, pw, ph = 120, 70, 700, 260
    b = R(px, py, pw, ph, 'url(#gPlastic)', '#64748b', 2, 14) + R(px + 20, py + 20, pw - 40, ph - 70, '#e2e8f0', '#94a3b8', 1, 8)
    # stabilizer bar + belt
    b += R(px + 40, py + 70, pw - 80, 10, 'url(#gMetalH)', '#334155', 1.2, 5)
    b += LN(px + 40, py + 96, px + pw - 40, py + 96, '#0f172a', 3)
    b += CIR(px + 50, py + 96, 10, '#334155', '#0f172a', 1.2) + CIR(px + pw - 50, py + 96, 10, '#334155', '#0f172a', 1.2)
    b += R(px + pw - 90, py + 110, 40, 30, '#475569', '#0f172a', 1.5, 4)
    # carriage with cartridges
    cx = px + 260
    b += R(cx, py + 50, 150, 80, '#cbd5e1', '#334155', 2, 8)
    for i, c in enumerate(['#0f172a', '#06b6d4', '#ec4899', '#facc15']):
        b += R(cx + 10 + i * 34, py + 58, 28, 54, c, '#1e293b', 1.2, 4)
    b += R(cx + 10, py + 118, 130, 8, '#94a3b8', '#334155', 1, 2)
    # paper and rollers
    b += R(px + 200, py + 180, 300, 30, '#ffffff', '#94a3b8', 1, 2)
    for x in (px + 190, px + 520):
        b += CIR(x, py + 195, 12, '#334155', '#0f172a', 1.2)
    # maintenance station
    b += R(px + 560, py + 140, 100, 50, '#94a3b8', '#334155', 1.5, 6) + R(px + 575, py + 150, 70, 12, '#0f172a', 'none', 0, 3)
    # ink tank variant at right outside
    b += R(px + pw + 10, py + 80, 40, 170, '#f8fafc', '#64748b', 1.5, 6)
    for i, c in enumerate(['#0f172a', '#06b6d4', '#ec4899', '#facc15']):
        b += R(px + pw + 14, py + 90 + i * 40, 32, 32, c, '#1e293b', 1, 3)
    b = nums(b, [(cx + 75, py + 38), (cx + 160, py + 120), (px + 120, py + 70), (px + 200, py + 96), (px + pw - 70, py + 152), (px + 350, py + 222), (px + 610, py + 128), (px + pw + 30, py + 66)])
    b += legend([t('Ink cartridges: black, cyan, magenta, yellow (CMYK)', 'Cartuchos: preto, ciano, magenta, amarelo (CMYK)', 'Cartuchos: negro, cian, magenta, amarillo (CMYK)'),
                 t('Printhead: tiny nozzles fire drops of ink (sometimes built into the cartridge)', 'Cabeça de impressão: bicos minúsculos lançam gotas (às vezes no próprio cartucho)', 'Cabezal: boquillas diminutas lanzan gotas (a veces en el propio cartucho)'),
                 t('Stabilizer bar the carriage slides on', 'Barra estabilizadora onde o carro desliza', 'Barra estabilizadora por la que se desliza el carro'),
                 t('Belt that moves the carriage left and right', 'Correia que move o carro para os lados', 'Correa que mueve el carro de lado a lado'),
                 t('Stepper motor', 'Motor de passo', 'Motor paso a paso'),
                 t('Feed rollers move the paper one line at a time', 'Rolos de alimentação avançam o papel linha a linha', 'Rodillos de alimentación avanzan el papel línea a línea'),
                 t('Maintenance station: cleans and caps the nozzles so they do not dry out', 'Estação de manutenção: limpa e tampa os bicos para não secarem', 'Estación de mantenimiento: limpia y tapa las boquillas para que no se sequen'),
                 t('Ink tank models: refillable bottles, much lower cost per page', 'Modelos com tanque: frascos recarregáveis, custo por página bem menor', 'Modelos con tanque: botellas recargables, costo por página mucho menor')], 50, 380, colw=440, rows=4, size=11.5, wrapn=62)
    note = t('Faded or streaky prints: run the nozzle check and head cleaning from the printer software before replacing anything.', 'Impressão falhada ou riscada: rode o teste de bicos e a limpeza da cabeça pelo software da impressora antes de trocar peças.', 'Impresión desvaída o con rayas: ejecute la comprobación de boquillas y la limpieza del cabezal antes de cambiar piezas.')
    return hw_svg(W, H, b, title, note)


# ---------------------------------------------------------------- Rack server
def hw_server(L):
    t = lab3(L)
    title = t('A rack server: front, inside and back', 'Um servidor de rack: frente, interior e traseira', 'Un servidor de rack: delante, dentro y detrás')
    W, H = 940, 720
    fx, fy = 120, 60
    # front
    b = R(fx, fy, 700, 70, 'url(#gDark)', '#020617', 2, 6)
    for i in range(8):
        x = fx + 20 + i * 66
        b += R(x, fy + 10, 58, 50, '#334155', '#94a3b8', 1.2, 3) + CIR(x + 8, fy + 18, 3, '#22c55e', 'none', 0) + CIR(x + 18, fy + 18, 3, '#38bdf8', 'none', 0) + R(x + 6, fy + 40, 46, 6, '#475569', 'none', 0, 2)
    b += CIR(fx + 580, fy + 35, 12, '#0f172a', '#94a3b8', 2) + CIR(fx + 620, fy + 35, 8, '#1d4ed8', '#93c5fd', 1.5) + R(fx + 650, fy + 22, 32, 26, '#0f172a', '#94a3b8', 1, 2)
    b += text(fx + 350, fy + 90, t('FRONT', 'FRENTE', 'FRENTE'), 11, 800, MUTED)
    # inside (top view)
    ix, iy = fx, fy + 110
    b += R(ix, iy, 700, 300, '#1e293b', '#020617', 2, 6)
    for i in range(6):
        b += fan(ix + 70 + i * 100, iy + 30, 22)
    for k, cx in enumerate([ix + 150, ix + 420]):
        b += R(cx, iy + 90, 110, 110, 'url(#gMetal)', '#334155', 1.5, 4)
        for j in range(10):
            b += LN(cx + 6, iy + 96 + j * 10, cx + 104, iy + 96 + j * 10, '#64748b', 1)
        for d in range(6):
            b += R(cx - 60 + d * 9, iy + 80, 6, 140, '#1d4ed8', '#0f172a', 0.8, 1)
            b += R(cx + 120 + d * 9, iy + 80, 6, 140, '#1d4ed8', '#0f172a', 0.8, 1)
    b += R(ix + 600, iy + 90, 80, 50, '#0f172a', '#64748b', 1.5, 3)
    b += R(ix + 600, iy + 230, 80, 60, '#111827', '#64748b', 1.5, 3) + R(ix + 520, iy + 230, 70, 60, '#111827', '#64748b', 1.5, 3)
    b += R(ix + 20, iy + 240, 150, 40, '#0f172a', '#64748b', 1.5, 3)
    b += text(fx + 350, iy + 320, t('INSIDE (cover off)', 'INTERIOR (sem tampa)', 'INTERIOR (sin tapa)'), 11, 800, MUTED)
    # back
    bx, by = fx, iy + 340
    b += R(bx, by, 700, 70, 'url(#gDark)', '#020617', 2, 6)
    for k in range(2):
        x = bx + 520 + k * 88
        b += R(x, by + 8, 80, 54, '#334155', '#94a3b8', 1.5, 4) + fan(x + 24, by + 35, 14) + R(x + 48, by + 24, 22, 22, '#0f172a', '#94a3b8', 1, 2)
    for k in range(4):
        b += port_rj45(bx + 160 + k * 36, by + 30, 26, 22, True)
    b += R(bx + 320, by + 24, 40, 30, '#64748b', '#cbd5e1', 1, 2) + R(bx + 368, by + 24, 40, 30, '#64748b', '#cbd5e1', 1, 2)
    b += R(bx + 60, by + 28, 34, 26, '#16a34a', '#14532d', 1.2, 2) + port_rj45(bx + 64, by + 32, 26, 20, False)
    b += R(bx + 430, by + 30, 30, 14, '#0f172a', '#94a3b8', 1, 1) + R(bx + 470, by + 26, 30, 22, '#1d4ed8', '#93c5fd', 1, 2)
    b += text(fx + 350, by + 90, t('BACK', 'TRASEIRA', 'PARTE TRASERA'), 11, 800, MUTED)
    b = nums(b, [(fx + 50, fy - 4), (fx + 580, fy + 6), (ix + 370, iy + 12), (ix + 205, iy + 78), (ix + 110, iy + 72), (ix + 640, iy + 78), (ix + 95, iy + 228), (bx + 560, by - 4), (bx + 77, by + 18), (bx + 210, by + 12), (bx + 360, by + 12)])
    b += legend([t('Hot-swap drive bays: replace a failed disk without shutting down', 'Baias de disco hot-swap: troque um disco com defeito sem desligar', 'Bahías hot-swap: cambie un disco averiado sin apagar'),
                 t('Power button, ID light and front USB/video', 'Botão liga, luz de identificação e USB/vídeo frontais', 'Botón, luz de identificación y USB/vídeo frontales'),
                 t('Fan wall: front-to-back airflow', 'Parede de ventoinhas: fluxo de ar da frente para trás', 'Pared de ventiladores: flujo de aire de delante a atrás'),
                 t('Two CPUs under passive heatsinks', 'Duas CPUs sob dissipadores passivos', 'Dos CPU bajo disipadores pasivos'),
                 t('Many DIMM slots for ECC memory', 'Muitos slots DIMM para memória ECC', 'Muchas ranuras DIMM para memoria ECC'),
                 t('RAID controller', 'Controladora RAID', 'Controladora RAID'),
                 t('Network and expansion cards (risers)', 'Placas de rede e expansão (risers)', 'Tarjetas de red y expansión (risers)'),
                 t('Redundant hot-swap power supplies', 'Fontes redundantes hot-swap', 'Fuentes redundantes hot-swap'),
                 t('Management port (BMC): remote console even when the server is off', 'Porta de gerenciamento (BMC): console remoto mesmo com o servidor desligado', 'Puerto de gestión (BMC): consola remota incluso con el servidor apagado'),
                 t('Network ports (1/10 GbE)', 'Portas de rede (1/10 GbE)', 'Puertos de red (1/10 GbE)'),
                 t('SFP+ slots for fiber or DAC cables', 'Slots SFP+ para fibra ou cabos DAC', 'Ranuras SFP+ para fibra o cables DAC')], 40, 548, colw=450, rows=6, size=11.5, wrapn=62)
    return hw_svg(W, H, b, title)


# ---------------------------------------------------------------- UPS
def hw_ups(L):
    t = lab3(L)
    title = t('An uninterruptible power supply (UPS)', 'Um nobreak (UPS)', 'Un sistema de alimentación ininterrumpida (SAI/UPS)')
    W, H = 940, 640
    # front of tower UPS
    ux, uy = 100, 70
    b = R(ux, uy, 160, 300, 'url(#gDark)', '#020617', 2, 14) + R(ux + 30, uy + 30, 100, 56, '#0f172a', '#334155', 1.5, 4)
    b += text(ux + 80, uy + 54, '230V  58%', 12, 800, '#22c55e', mono=True) + text(ux + 80, uy + 74, 'BAT ▮▮▮▯', 11, 800, '#22c55e', mono=True)
    b += CIR(ux + 80, uy + 130, 16, '#334155', '#94a3b8', 2) + CIR(ux + 50, uy + 170, 5, '#22c55e', 'none', 0) + CIR(ux + 80, uy + 170, 5, '#f59e0b', 'none', 0) + CIR(ux + 110, uy + 170, 5, '#ef4444', 'none', 0)
    b += text(ux + 80, uy + 330, t('FRONT', 'FRENTE', 'FRENTE'), 11, 800, MUTED)
    # back panel
    bx, by = 330, 70
    b += R(bx, by, 520, 300, 'url(#gDark)', '#020617', 2, 14)
    def outlet(x, y, col):
        return R(x, y, 46, 46, col, '#020617', 1.5, 23) + CIR(x + 15, y + 20, 4, '#020617', 'none', 0) + CIR(x + 31, y + 20, 4, '#020617', 'none', 0) + CIR(x + 23, y + 32, 4, '#020617', 'none', 0)
    b += R(bx + 20, by + 20, 230, 130, '#14532d', '#22c55e', 1.5, 8) + text(bx + 135, by + 40, t('Battery + surge', 'Bateria + surto', 'Batería + sobretensión'), 11, 800, '#bbf7d0')
    b += R(bx + 270, by + 20, 230, 130, '#1e3a8a', '#60a5fa', 1.5, 8) + text(bx + 385, by + 40, t('Surge only', 'Só proteção contra surto', 'Solo sobretensión'), 11, 800, '#bfdbfe')
    for i in range(4):
        b += outlet(bx + 30 + (i % 2) * 110, by + 52 + (i // 2) * 48, '#e2e8f0')
        b += outlet(bx + 280 + (i % 2) * 110, by + 52 + (i // 2) * 48, '#e2e8f0')
    b += R(bx + 30, by + 180, 70, 50, '#cbd5e1', '#475569', 1.5, 6) + PATH(f'M{bx + 65},{by + 230} C{bx + 65},{by + 290} {bx + 10},{by + 270} {bx - 20},{by + 300}', 'none', '#111827', 6)
    b += R(bx + 130, by + 190, 26, 18, '#0f172a', '#94a3b8', 1.2, 2) + CIR(bx + 190, by + 200, 10, '#0f172a', '#94a3b8', 1.5)
    b += R(bx + 240, by + 180, 120, 70, '#334155', '#94a3b8', 1.5, 4) + port_rj45(bx + 285, by + 205, 26, 22, False)
    b += R(bx + 390, by + 190, 20, 20, '#0f172a', '#94a3b8', 1.2, 2) + R(bx + 420, by + 190, 20, 20, '#0f172a', '#94a3b8', 1.2, 2)
    b += text(bx + 260, by + 330, t('BACK', 'TRASEIRA', 'PARTE TRASERA'), 11, 800, MUTED)
    b = nums(b, [(ux + 80, uy + 18), (ux + 112, uy + 120), (bx + 135, by + 8), (bx + 385, by + 8), (bx + 65, by + 168), (bx + 143, by + 178), (bx + 190, by + 182), (bx + 300, by + 168), (bx + 415, by + 178)])
    b += legend([t('Display: input voltage, load and battery charge', 'Visor: tensão de entrada, carga e bateria', 'Pantalla: tensión de entrada, carga y batería'),
                 t('Power button and status lights (on line / on battery / fault)', 'Botão e luzes de status (rede / bateria / falha)', 'Botón y luces de estado (red / batería / fallo)'),
                 t('Battery-backed outlets: servers, switches, the modem', 'Tomadas com bateria: servidores, switches, modem', 'Tomas con batería: servidores, switches, módem'),
                 t('Surge-only outlets: printers and non-critical devices', 'Tomadas só com proteção: impressoras e itens não críticos', 'Tomas solo con protección: impresoras y equipos no críticos'),
                 t('Input power cord', 'Cabo de entrada de energia', 'Cable de entrada de corriente'),
                 t('USB or serial port: tells the server to shut down safely', 'Porta USB ou serial: avisa o servidor para desligar com segurança', 'Puerto USB o serie: avisa al servidor para apagarse con seguridad'),
                 t('Circuit breaker reset', 'Rearme do disjuntor', 'Rearme del disyuntor'),
                 t('Network management card: alerts and remote monitoring', 'Placa de gerenciamento de rede: alertas e monitoramento remoto', 'Tarjeta de gestión de red: alertas y monitorización remota'),
                 t('Data line surge protection (in/out)', 'Proteção contra surto da linha de dados (entrada/saída)', 'Protección de la línea de datos (entrada/salida)')], 50, 410, colw=440, rows=5, size=11.5, wrapn=62)
    b += text(W / 2, 580, t('Types: standby (switches to battery on failure), line-interactive (also corrects voltage), online double-conversion (always runs from the inverter).', 'Tipos: standby (passa para a bateria na falha), interativo (também corrige a tensão), online de dupla conversão (sempre pelo inversor).', 'Tipos: standby (pasa a batería al fallar), interactivo (también corrige la tensión), online de doble conversión (siempre por el inversor).'), 11.5, 800, INK, wrapn=120)
    note = t('Never plug a laser printer into the battery side: its fuser draws far more power than the UPS can supply.', 'Nunca ligue uma impressora a laser no lado da bateria: o fusor consome muito mais do que o nobreak fornece.', 'Nunca conecte una impresora láser al lado de batería: el fusor consume mucho más de lo que el SAI puede dar.')
    return hw_svg(W, H, b, title, note)


# ---------------------------------------------------------------- Smartphone inside
def hw_phone(L):
    t = lab3(L)
    title = t('Inside a smartphone (back cover removed)', 'Por dentro de um smartphone (sem a tampa traseira)', 'Dentro de un smartphone (sin la tapa trasera)')
    W, H = 940, 620
    px, py, pw, ph = 300, 60, 240, 480
    b = R(px, py, pw, ph, 'url(#gDark)', '#020617', 3, 34) + R(px + 10, py + 10, pw - 20, ph - 20, '#1e293b', '#334155', 1.5, 26)
    # logic board top
    b += R(px + 22, py + 24, pw - 44, 120, 'url(#gBoard)', '#052e16', 1.5, 10)
    b += R(px + 40, py + 40, 60, 60, '#0f172a', '#334155', 1.5, 8) + CIR(px + 58, py + 58, 13, '#111827', '#64748b', 2) + CIR(px + 84, py + 84, 11, '#111827', '#64748b', 2) + CIR(px + 84, py + 56, 5, '#fde68a', 'none', 0)
    b += R(px + 120, py + 50, 50, 40, 'url(#gMetal)', '#334155', 1.2, 3) + R(px + 120, py + 100, 70, 30, 'url(#gMetal)', '#334155', 1.2, 3)
    # SIM tray
    b += R(px + pw - 14, py + 160, 10, 50, '#cbd5e1', '#475569', 1.2, 3)
    # battery
    b += R(px + 30, py + 160, pw - 60, 230, '#111827', '#475569', 1.5, 8) + text(px + pw / 2, py + 280, 'Li-ion', 13, 800, '#64748b')
    # wireless charging coil overlay
    b += f"<circle cx='{px + pw / 2}' cy='{py + 270}' r='60' fill='none' stroke='url(#gCopper)' stroke-width='6' opacity='0.8'/>" + f"<circle cx='{px + pw / 2}' cy='{py + 270}' r='44' fill='none' stroke='url(#gCopper)' stroke-width='5' opacity='0.8'/>"
    # bottom: speaker, USB-C, antenna lines
    b += R(px + 30, py + 404, pw - 60, 50, 'url(#gBoard)', '#052e16', 1.5, 8)
    b += R(px + pw / 2 - 18, py + ph - 14, 36, 10, '#0f172a', '#94a3b8', 1.2, 5) + R(px + 40, py + 414, 60, 30, '#0f172a', '#334155', 1, 4)
    for y in (py + 150, py + 396):
        b += LN(px + 6, y, px + 14, y, '#94a3b8', 3)
        b += LN(px + pw - 14, y, px + pw - 6, y, '#94a3b8', 3)
    b += R(px + 140, py + 414, 50, 30, '#0f172a', '#334155', 1, 4)
    pts = [(px + 70, py + 30), (px + 145, py + 40), (px + 155, py + 96), (px + pw, py + 150), (px + 60, py + 230), (px + pw / 2, py + 200), (px + 70, py + 410), (px + pw / 2, py + ph + 4), (px + 165, py + 410), (px - 4, py + 150)]
    b = nums(b, pts)
    left = [t('Camera modules (wide, ultra-wide) and flash', 'Módulos de câmera (grande-angular, ultra) e flash', 'Módulos de cámara (gran angular, ultra) y flash'),
            t('System-on-chip (CPU, GPU, modem) under a shield', 'System-on-chip (CPU, GPU, modem) sob blindagem', 'System-on-chip (CPU, GPU, módem) bajo blindaje'),
            t('Storage and RAM chips (soldered, not upgradeable)', 'Chips de armazenamento e RAM (soldados, sem upgrade)', 'Chips de almacenamiento y RAM (soldados, no ampliables)'),
            t('SIM tray (or eSIM inside)', 'Gaveta do SIM (ou eSIM interno)', 'Bandeja SIM (o eSIM interno)'),
            t('Battery: glued in; swollen = stop using it', 'Bateria: colada; inchada = pare de usar', 'Batería: pegada; hinchada = deje de usarla'),
            t('Wireless charging coil (Qi)', 'Bobina de carregamento sem fio (Qi)', 'Bobina de carga inalámbrica (Qi)'),
            t('Loudspeaker', 'Alto-falante', 'Altavoz'),
            t('USB-C port: charging and data; clean lint gently', 'Porta USB-C: carga e dados; limpe o pó com cuidado', 'Puerto USB-C: carga y datos; limpie la pelusa con cuidado'),
            t('Vibration motor', 'Motor de vibração', 'Motor de vibración'),
            t('Antenna bands in the frame (cellular, Wi-Fi, NFC nearby)', 'Faixas de antena na moldura (celular, Wi-Fi, NFC)', 'Bandas de antena en el marco (celular, wifi, NFC)')]
    b += legend(left[:5], 30, 110, colw=260, rows=5, size=11, wrapn=30, step=80)
    b += legend(left[5:], 590, 110, colw=340, rows=5, size=11, wrapn=34, start=6, step=80)
    note = t('Tablets have the same parts, larger. Phones are sealed with adhesive: repairs need heat, picks and replacement seals.', 'Tablets têm as mesmas peças, maiores. Celulares são vedados com adesivo: reparos exigem calor, espátulas e vedações novas.', 'Las tabletas tienen las mismas piezas, más grandes. Los móviles van sellados con adhesivo: las reparaciones requieren calor, púas y juntas nuevas.')
    return hw_svg(W, H, b, title, note)


HW.update({'hw-laptop': ('pc', T('Inside a laptop', 'Por dentro de um notebook', 'Dentro de un portátil')),
           'hw-motherboard': ('pc', T('Motherboard close-up', 'Placa-mãe em detalhe', 'Placa base en detalle')),
           'hw-phone': ('pc', T('Inside a smartphone', 'Por dentro de um smartphone', 'Dentro de un smartphone')),
           'hw-laser': ('print', T('Inside a laser printer', 'Por dentro de uma impressora a laser', 'Dentro de una impresora láser')),
           'hw-inkjet': ('print', T('Inside an inkjet printer', 'Por dentro de uma jato de tinta', 'Dentro de una impresora de tinta')),
           'hw-server': ('net', T('Rack server', 'Servidor de rack', 'Servidor de rack')),
           'hw-ups': ('net', T('UPS (battery backup)', 'Nobreak (UPS)', 'SAI / UPS'))})
FIGS.update({'hw-laptop': hw_laptop, 'hw-motherboard': hw_motherboard, 'hw-phone': hw_phone, 'hw-laser': hw_laser, 'hw-inkjet': hw_inkjet, 'hw-server': hw_server, 'hw-ups': hw_ups})


# ================================================================ Realistic detail helpers (v2)
DEFS2 = ("<defs>"
         "<linearGradient id='gSlot' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#0b0f17'/><stop offset='0.5' stop-color='#2a3140'/><stop offset='1' stop-color='#0b0f17'/></linearGradient>"
         "<linearGradient id='gSlotV' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0b0f17'/><stop offset='0.5' stop-color='#2a3140'/><stop offset='1' stop-color='#0b0f17'/></linearGradient>"
         "<linearGradient id='gAlu' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#f1f5f9'/><stop offset='0.35' stop-color='#a8b3c2'/><stop offset='0.6' stop-color='#d7dee8'/><stop offset='1' stop-color='#7c8899'/></linearGradient>"
         "<linearGradient id='gAluDark' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#64748b'/><stop offset='0.5' stop-color='#334155'/><stop offset='1' stop-color='#1e293b'/></linearGradient>"
         "<linearGradient id='gPcb' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#1d2b26'/><stop offset='1' stop-color='#0f1a16'/></linearGradient>"
         "<linearGradient id='gPcbG' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#166534'/><stop offset='1' stop-color='#0b3d21'/></linearGradient>"
         "<radialGradient id='gCap' cx='0.4' cy='0.35' r='0.7'><stop offset='0' stop-color='#e2e8f0'/><stop offset='0.6' stop-color='#64748b'/><stop offset='1' stop-color='#1e293b'/></radialGradient>"
         "<radialGradient id='gCoin' cx='0.4' cy='0.35' r='0.7'><stop offset='0' stop-color='#ffffff'/><stop offset='0.7' stop-color='#b8c2cf'/><stop offset='1' stop-color='#6b7787'/></radialGradient>"
         "<linearGradient id='gGold' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fde68a'/><stop offset='1' stop-color='#b45309'/></linearGradient>"
         "<linearGradient id='gPouch' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2b2f36'/><stop offset='1' stop-color='#111318'/></linearGradient>"
         "<linearGradient id='gCase' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3b4250'/><stop offset='1' stop-color='#232832'/></linearGradient>"
         "<pattern id='pFins' width='4' height='10' patternUnits='userSpaceOnUse'><rect width='4' height='10' fill='#c7cfd9'/><rect width='1.4' height='10' fill='#7c8899'/></pattern>"
         "<pattern id='pFinsH' width='10' height='4' patternUnits='userSpaceOnUse'><rect width='10' height='4' fill='#c7cfd9'/><rect width='10' height='1.4' fill='#7c8899'/></pattern>"
         "<pattern id='pGrille' width='6' height='6' patternUnits='userSpaceOnUse'><rect width='6' height='6' fill='#1f2937'/><circle cx='3' cy='3' r='1.4' fill='#0b0f17'/></pattern>"
         "<pattern id='pTrace' width='24' height='24' patternUnits='userSpaceOnUse'><path d='M0,12 H8 L12,8 H24 M12,24 V16 L16,12' fill='none' stroke='#26443a' stroke-width='0.8'/></pattern>"
         "<pattern id='pTraceG' width='24' height='24' patternUnits='userSpaceOnUse'><path d='M0,12 H8 L12,8 H24 M12,24 V16 L16,12' fill='none' stroke='#1f7a45' stroke-width='0.8'/></pattern>"
         "<filter id='fSh' x='-10%' y='-10%' width='130%' height='130%'><feDropShadow dx='1.5' dy='2' stdDeviation='1.6' flood-color='#000' flood-opacity='0.45'/></filter>"
         "</defs>")


def silk(x, y, s, size=6.5, anchor='start', rot=0, color='#e5e7eb'):
    tr = f" transform='rotate({rot} {x} {y})'" if rot else ''
    return f"<text x='{x}' y='{y}' font-size='{size}' font-weight='700' fill='{color}' text-anchor='{anchor}' font-family='Arial, Helvetica, sans-serif' letter-spacing='0.3'{tr}>{esc(s)}</text>"


def screw(x, y, r=4.5):
    return CIR(x, y, r, 'url(#gCoin)', '#475569', 1) + LN(x - r * 0.6, y - r * 0.6, x + r * 0.6, y + r * 0.6, '#475569', 1.2) + LN(x - r * 0.6, y + r * 0.6, x + r * 0.6, y - r * 0.6, '#475569', 1.2)


def mhole(x, y):
    return CIR(x, y, 6, '#c9a227', '#7c5f10', 1) + CIR(x, y, 3, '#0b0f17', 'none', 0)


def cap(x, y, r=4):
    return CIR(x, y, r, 'url(#gCap)', '#0f172a', 0.8) + LN(x - r * 0.5, y, x + r * 0.5, y, '#334155', 0.8) + LN(x, y - r * 0.5, x, y + r * 0.5, '#334155', 0.8)


def choke(x, y, s=11):
    return R(x, y, s, s, '#4b5563', '#111827', 0.8, 1.5) + silk(x + s / 2, y + s * 0.62, 'R22', 3.6, 'middle', 0, '#cbd5e1')


def smd(x, y, w=3, h=1.6, c='#a16207'):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{c}'/>"


def header(x, y, cols, rows, pitch=4.2, shroud=True, color='#111827'):
    w, h = cols * pitch + 2, rows * pitch + 2
    s = R(x, y, w, h, color, '#020617', 0.8, 1) if shroud else ''
    for i in range(cols):
        for k in range(rows):
            s += f"<rect x='{x + 1.6 + i * pitch}' y='{y + 1.6 + k * pitch}' width='1.6' height='1.6' fill='url(#gGold)'/>"
    return s


def dimm_slot(x, y, length, w=9, color='#111827', latch='#e5e7eb', vertical=True):
    if vertical:
        s = R(x, y, w, length, color, '#020617', 1, 1.5) + R(x + w * 0.35, y + 4, w * 0.3, length - 8, '#020617', 'none', 0, 1)
        s += R(x - 1, y - 6, w + 2, 8, latch, '#475569', 0.8, 1.5) + R(x - 1, y + length - 2, w + 2, 8, latch, '#475569', 0.8, 1.5)
        s += R(x + w * 0.35, y + length * 0.58, w * 0.3, 3, color, 'none', 0, 0)
        return s
    s = R(x, y, length, w, color, '#020617', 1, 1.5)
    return s


def pcie_slot(x, y, length, reinforced=True, label=''):
    s = ''
    if reinforced:
        s += R(x - 2, y - 2, length + 4, 13, 'url(#gAlu)', '#475569', 0.8, 2)
    s += R(x, y, length, 9, '#111827', '#020617', 1, 1.5) + R(x + 3, y + 3.5, length - 6, 2, '#020617', 'none', 0, 0)
    s += R(x + length * 0.13, y, 2, 9, '#2a3140', 'none', 0, 0)
    s += R(x + length, y - 1, 9, 11, '#d1d5db', '#475569', 0.8, 1.5)
    if label:
        s += silk(x, y - 5, label, 5.5)
    return s


def sata(x, y, rot=0):
    s = f"<g transform='rotate({rot} {x} {y})'>" + R(x, y, 18, 9, '#111827', '#020617', 0.8, 1) + PATH(f'M{x + 3},{y + 3} h10 v3 h-12 z', '#020617', 'none', 0) + "</g>"
    return s


def socket_lga(x, y, s=78):
    o = R(x - 8, y - 8, s + 16, s + 16, '#1f2937', '#020617', 1, 2)
    o += R(x - 4, y - 4, s + 8, s + 8, 'url(#gAlu)', '#475569', 1, 3)
    o += R(x + 8, y + 8, s - 16, s - 16, '#3b2f1e', '#0b0f17', 1, 1)
    for i in range(14):
        for k in range(14):
            o += f"<rect x='{x + 11 + i * 4}' y='{y + 11 + k * 4}' width='1.4' height='1.4' fill='#d4a017'/>"
    o += R(x + 8 + (s - 16) / 2 - 7, y + 8 + (s - 16) / 2 - 7, 14, 14, '#3b2f1e', 'none', 0, 0)
    o += LN(x + s + 10, y - 2, x + s + 10, y + s + 2, '#cbd5e1', 2.4) + LN(x + s + 10, y + s + 2, x + s + 4, y + s + 8, '#cbd5e1', 2.4)
    o += screw(x - 2, y - 2, 3) + screw(x + s + 2, y - 2, 3) + screw(x - 2, y + s + 2, 3)
    o += f"<path d='M{x - 4},{y + s + 4} l7,0 l-7,-7 z' fill='#facc15'/>"
    return o


def finsink(x, y, w, h, horizontal=False, rx=3):
    return R(x, y, w, h, 'url(#pFinsH)' if horizontal else 'url(#pFins)', '#475569', 1, rx)


def hw_svg2(W, H, body, title, note=None):
    b = DEFS + DEFS2 + text(W / 2, 30, title, 19, 700) + body
    if note:
        n = int(W / 6.3)
        b += text(W / 2, H - 14 - (14.4 if len(note) > n else 0), note, 11.5, 700, MUTED, wrapn=n if len(note) > n else None)
    return svg(W, H, b, title)


# ---------------------------------------------------------------- Motherboard (realistic ATX, 1.5 px per mm)
def hw_motherboard(L):
    t = lab3(L)
    title = t('A desktop motherboard (ATX), seen from above', 'Uma placa-mãe de desktop (ATX), vista de cima', 'Una placa base de sobremesa (ATX), vista desde arriba')
    W, H = 1000, 700
    k = 1.9
    ox, oy = 272, 52                 # board origin; board is 244 x 305 mm (portrait, rear I/O on the left edge)
    X = lambda mm: ox + mm * k
    Y = lambda mm: oy + mm * k
    b = f"<rect x='{X(0)}' y='{Y(0)}' width='{244 * k}' height='{305 * k}' rx='4' fill='url(#gPcb)' stroke='#020617' stroke-width='2' filter='url(#fSh)'/>"
    b += f"<rect x='{X(0)}' y='{Y(0)}' width='{244 * k}' height='{305 * k}' rx='4' fill='url(#pTrace)' opacity='0.8'/>"
    for mx, my in [(6.35, 10.16), (6.35, 165.1), (6.35, 288), (163.83, 10.16), (163.83, 165.1), (163.83, 288), (238, 10.16), (238, 165.1), (238, 288)]:
        b += mhole(X(mx), Y(my))
    # rear I/O shroud (on the left edge)
    b += R(X(-6), Y(10), 30 * k, 160 * k, 'url(#gAluDark)', '#020617', 1.5, 3)
    ports = [('#1f2937', 14, 8), ('#1d4ed8', 14, 10), ('#1d4ed8', 14, 10), ('#111827', 16, 12), ('#111827', 14, 14), ('#f8fafc', 14, 9), ('#16a34a', 10, 10), ('#ec4899', 10, 10)]
    py = 14
    for col, w, h in ports:
        b += R(X(-2), Y(py), w, h, col, '#94a3b8', 0.8, 1.5)
        py += h / k + 6
    # VRM: chokes, caps and heatsinks
    for i in range(7):
        b += choke(X(30), Y(36 + i * 10), 11)
    for i in range(6):
        b += choke(X(62 + i * 10), Y(14), 11)
    b += finsink(X(25), Y(28), 13 * k, 88 * k, horizontal=True) + finsink(X(56), Y(2), 72 * k, 10 * k)
    for i in range(6):
        b += cap(X(48), Y(40 + i * 11), 3.6)
    # EPS 8-pin
    b += header(X(16), Y(2.5), 4, 2, 5.4, color='#e5e7eb') + silk(X(16), Y(13.5), 'EATX12V', 5)
    # CPU socket
    b += socket_lga(X(72), Y(36), 72 * k * 0.72)
    b += silk(X(72), Y(30), 'CPU', 6) + silk(X(126), Y(102), 'LGA', 5)
    # CPU fan header
    b += header(X(140), Y(6), 4, 1, 4.2, color='#f8fafc') + silk(X(140), Y(14), 'CPU_FAN', 5)
    # DIMM slots (133 mm long)
    for i, lab in enumerate(['DIMM_A1', 'DIMM_A2', 'DIMM_B1', 'DIMM_B2']):
        x = X(160 + i * 9.5)
        b += dimm_slot(x, Y(18), 133 * k, 9, '#111827' if i % 2 == 0 else '#3f4654')
        b += silk(x + 7, Y(160), lab, 4.6, 'start', -90)
    # 24-pin ATX
    b += header(X(228), Y(64), 2, 12, 5.4, color='#e5e7eb') + silk(X(226), Y(64), 'ATX 24PIN', 5, 'end', -90)
    # system fan, USB 3 front header, USB-C header
    b += header(X(214), Y(6), 4, 1, 4.2, color='#f8fafc') + silk(X(214), Y(14), 'SYS_FAN1', 5)
    b += header(X(229), Y(150), 2, 10, 4.2, color='#1d4ed8') + silk(X(226), Y(150), 'USB3_12', 5, 'end', -90)
    b += R(X(228), Y(128), 8 * k, 12 * k, '#111827', '#64748b', 0.8, 1.5) + silk(X(226), Y(128), 'USB_C', 5, 'end', -90)
    # M.2 slot with heatsink (between socket and first PCIe)
    b += R(X(40), Y(147), 82 * k, 14 * k, 'url(#gAluDark)', '#020617', 1, 3) + silk(X(42), Y(156), 'M.2_1 (PCIe 5.0 x4)', 5.5, 'start', 0, '#cbd5e1') + screw(X(124), Y(154), 3)
    # PCIe slots
    b += pcie_slot(X(20), Y(170), 89 * k, True, 'PCIEX16_1')
    b += pcie_slot(X(20), Y(192), 25 * k, False, 'PCIEX1_1')
    b += R(X(40), Y(204), 82 * k, 14 * k, 'url(#gAluDark)', '#020617', 1, 3) + silk(X(42), Y(213), 'M.2_2', 5.5, 'start', 0, '#cbd5e1')
    b += pcie_slot(X(20), Y(232), 89 * k, False, 'PCIEX16_2 (x4)')
    # chipset heatsink
    b += R(X(158), Y(196), 52 * k, 44 * k, 'url(#gAlu)', '#475569', 1.2, 6) + silk(X(184), Y(220), 'CHIPSET', 6, 'middle', 0, '#334155')
    # SATA ports (right-angle on the right edge)
    for i in range(4):
        b += sata(X(224), Y(204 + i * 9.5))
    b += silk(X(222), Y(200), 'SATA6G_1-4', 5, 'end')
    # CMOS battery, BIOS chip, clear CMOS jumper
    b += CIR(X(126), Y(262), 10 * k, 'url(#gCoin)', '#475569', 1.2) + silk(X(126), Y(264), 'CR2032', 5, 'middle', 0, '#334155')
    b += R(X(146), Y(256), 8 * k, 6 * k, '#111827', '#64748b', 0.8, 1) + silk(X(146), Y(253), 'BIOS', 5)
    b += header(X(170), Y(258), 1, 2, 4.2) + silk(X(176), Y(262), 'CLR_CMOS', 5)
    # audio codec + capacitors
    b += R(X(14), Y(258), 9 * k, 9 * k, '#111827', '#64748b', 0.8, 1) + cap(X(32), Y(262), 4) + cap(X(40), Y(262), 4)
    # bottom headers
    b += header(X(12), Y(292), 5, 2, 4.2) + silk(X(12), Y(290), 'AAFP', 5)
    b += header(X(120), Y(292), 5, 2, 4.2) + silk(X(120), Y(290), 'USB_E12', 5)
    b += header(X(150), Y(292), 5, 2, 4.2) + silk(X(150), Y(290), 'USB_E34', 5)
    b += header(X(196), Y(292), 5, 2, 4.2) + silk(X(196), Y(290), 'F_PANEL', 5)
    b += header(X(222), Y(292), 4, 1, 4.2, color='#f8fafc') + silk(X(222), Y(290), 'SYS_FAN2', 5)
    # callouts (badges outside the board, leader lines)
    items = [(t('CPU socket (LGA) with load plate and lever; the triangle marks pin 1', 'Soquete da CPU (LGA) com moldura e alavanca; o triângulo marca o pino 1', 'Zócalo de la CPU (LGA) con marco y palanca; el triángulo marca el pin 1'), X(100), Y(64)),
             (t('VRM: chokes and heatsinks that power the CPU', 'VRM: indutores e dissipadores que alimentam a CPU', 'VRM: bobinas y disipadores que alimentan la CPU'), X(28), Y(70)),
             (t('8-pin EPS (EATX12V) CPU power', 'EPS de 8 pinos (EATX12V): energia da CPU', 'EPS de 8 pines (EATX12V): energía de la CPU'), X(26), Y(6)),
             (t('Rear I/O: USB, network, video and audio ports', 'Painel traseiro: USB, rede, vídeo e áudio', 'Panel trasero: USB, red, vídeo y audio'), X(4), Y(100)),
             (t('M.2 slots under heatsinks for NVMe SSDs', 'Slots M.2 sob dissipadores, para SSDs NVMe', 'Ranuras M.2 bajo disipadores, para SSD NVMe'), X(60), Y(154)),
             (t('PCIe x16 slot (reinforced) for the graphics card', 'Slot PCIe x16 (reforçado) para a placa de vídeo', 'Ranura PCIe x16 (reforzada) para la tarjeta gráfica'), X(70), Y(174)),
             (t('PCIe x1 slot', 'Slot PCIe x1', 'Ranura PCIe x1'), X(32), Y(196)),
             (t('Front audio header (AAFP)', 'Conector de áudio frontal (AAFP)', 'Conector de audio frontal (AAFP)'), X(20), Y(296)),
             (t('DIMM slots: with two sticks, use A2 and B2', 'Slots DIMM: com dois pentes, use A2 e B2', 'Ranuras DIMM: con dos módulos, use A2 y B2'), X(178), Y(80)),
             (t('24-pin ATX main power', 'Energia principal ATX de 24 pinos', 'Alimentación principal ATX de 24 pines'), X(231), Y(95)),
             (t('Fan headers (CPU_FAN, SYS_FAN)', 'Conectores de ventoinha (CPU_FAN, SYS_FAN)', 'Conectores de ventilador (CPU_FAN, SYS_FAN)'), X(148), Y(8)),
             (t('USB 3 (blue) and USB-C front-panel headers', 'Conectores frontais USB 3 (azul) e USB-C', 'Conectores frontales USB 3 (azul) y USB-C'), X(232), Y(160)),
             (t('Chipset under its heatsink', 'Chipset sob o dissipador', 'Chipset bajo su disipador'), X(184), Y(212)),
             (t('SATA ports for drives', 'Portas SATA para unidades', 'Puertos SATA para unidades'), X(230), Y(220)),
             (t('CMOS battery, BIOS chip and clear-CMOS jumper', 'Bateria do CMOS, chip do BIOS e jumper de limpar CMOS', 'Pila CMOS, chip BIOS y puente para borrar CMOS'), X(140), Y(262)),
             (t('Front-panel header: power button, reset and LEDs', 'Conector do painel frontal: botão, reset e LEDs', 'Conector del panel frontal: botón, reset y LED'), X(206), Y(296))]
    left = items[:8]
    right = items[8:]
    for i, (lab, px, py) in enumerate(left):
        ly = 80 + i * 72
        b += LN(px, py, 252, ly, '#be123c', 1.2) + CIR(px, py, 3, '#be123c', '#ffffff', 1) + badge(240, ly, i + 1) + text(224, ly + 4, lab, 11, 700, INK, anchor='end', wrapn=30)
    for i, (lab, px, py) in enumerate(right):
        ly = 80 + i * 72
        b += LN(px, py, 748, ly, '#be123c', 1.2) + CIR(px, py, 3, '#be123c', '#ffffff', 1) + badge(760, ly, i + 9) + text(776, ly + 4, lab, 11, 700, INK, anchor='start', wrapn=28)
    note = t('Real boards differ in details, but the layout above is the common ATX pattern. The board manual shows the exact header pins.', 'As placas reais variam nos detalhes, mas o arranjo acima é o padrão ATX comum. O manual da placa mostra os pinos exatos.', 'Las placas reales varían en los detalles, pero la disposición de arriba es el patrón ATX habitual. El manual de la placa muestra los pines exactos.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-motherboard': hw_motherboard})


def leader_list(b, items, side, x_badge, y0, step, start=1, wrapn=30, size=11):
    """items: (label, px, py). Badges in a column with leader lines to the part."""
    for i, (lab, px, py) in enumerate(items):
        ly = y0 + i * step
        if side == 'left':
            b += LN(px, py, x_badge + 12, ly, '#be123c', 1.2) + CIR(px, py, 3, '#be123c', '#ffffff', 1) + badge(x_badge, ly, i + start) + text(x_badge - 16, ly + 4, lab, size, 700, INK, anchor='end', wrapn=wrapn)
        else:
            b += LN(px, py, x_badge - 12, ly, '#be123c', 1.2) + CIR(px, py, 3, '#be123c', '#ffffff', 1) + badge(x_badge, ly, i + start) + text(x_badge + 16, ly + 4, lab, size, 700, INK, anchor='start', wrapn=wrapn)
    return b


def heatpipe(d, w=7):
    return PATH(d, 'none', '#7c2d12', w + 2) + PATH(d, 'none', 'url(#gCopper)', w) + PATH(d, 'none', '#fde68a', 1.2, "opacity='0.6'")


def blower(x, y, r):
    s = CIR(x, y, r + 6, '#111827', '#020617', 1.2) + CIR(x, y, r, '#1f2937', '#020617', 1)
    import math
    for a in range(0, 360, 15):
        t = math.radians(a)
        s += LN(x + r * 0.35 * math.cos(t), y + r * 0.35 * math.sin(t), x + r * 0.95 * math.cos(t + 0.35), y + r * 0.95 * math.sin(t + 0.35), '#4b5563', 2)
    return s + CIR(x, y, r * 0.32, '#374151', '#9ca3af', 1) + silk(x, y + 2, 'DC 5V', 4.2, 'middle', 0, '#d1d5db')


def flex(d, w=10, c='#d97706'):
    return PATH(d, 'none', '#92400e', w + 1.5) + PATH(d, 'none', c, w)


# ---------------------------------------------------------------- Laptop (realistic, 2 px per mm, 320 x 215 mm)
def hw_laptop(L):
    t = lab3(L)
    title = t('Inside a laptop (bottom cover removed)', 'Por dentro de um notebook (sem a tampa inferior)', 'Dentro de un portátil (sin la tapa inferior)')
    W, H = 1000, 640
    k = 2.0
    ox, oy = 180, 70
    X = lambda mm: ox + mm * k
    Y = lambda mm: oy + mm * k
    b = f"<rect x='{X(-4)}' y='{Y(-4)}' width='{328 * k}' height='{223 * k}' rx='22' fill='url(#gCase)' stroke='#0b0f17' stroke-width='2' filter='url(#fSh)'/>"
    b += f"<rect x='{X(2)}' y='{Y(2)}' width='{316 * k}' height='{211 * k}' rx='16' fill='#2a303b' stroke='#11151c' stroke-width='1.2'/>"
    # hinges (top corners) and display cable
    for hx in (X(12), X(278)):
        b += R(hx, Y(2), 30 * k, 14 * k, 'url(#gAluDark)', '#0b0f17', 1, 3) + screw(hx + 10, Y(9), 3.5) + screw(hx + 48, Y(9), 3.5)
    # mainboard
    mb = f"M{X(50)},{Y(6)} H{X(270)} V{Y(30)} H{X(305)} V{Y(100)} H{X(225)} V{Y(92)} H{X(95)} V{Y(100)} H{X(12)} V{Y(30)} H{X(50)} Z"
    b += PATH(mb, 'url(#pcbmix)', '#0b0f17', 1.5).replace("url(#pcbmix)", "url(#gPcb)") + PATH(mb, 'url(#pTrace)', 'none', 0, "opacity='0.8'")
    # fans and fin stacks at the rear vents
    b += blower(X(40), Y(55), 34) + blower(X(276), Y(58), 34)
    b += R(X(16), Y(18), 18 * k, 8 * k, 'url(#pFins)', '#475569', 0.8, 1) + R(X(286), Y(20), 18 * k, 8 * k, 'url(#pFins)', '#475569', 0.8, 1)
    # SoC with heat pipes to both fans
    b += R(X(140), Y(40), 34 * k, 30 * k, '#0f172a', '#020617', 1, 2) + R(X(146), Y(45), 22 * k, 20 * k, 'url(#gAlu)', '#475569', 1, 2)
    b += heatpipe(f"M{X(60)},{Y(52)} C{X(100)},{Y(48)} {X(120)},{Y(52)} {X(150)},{Y(54)}") + heatpipe(f"M{X(60)},{Y(60)} C{X(100)},{Y(62)} {X(120)},{Y(60)} {X(150)},{Y(60)}")
    b += heatpipe(f"M{X(165)},{Y(56)} C{X(200)},{Y(56)} {X(230)},{Y(58)} {X(258)},{Y(58)}")
    b += R(X(144), Y(42), 26 * k, 26 * k, 'url(#gAlu)', '#475569', 1, 3) + screw(X(144), Y(42), 3) + screw(X(170), Y(42), 3) + screw(X(144), Y(68), 3) + screw(X(170), Y(68), 3)
    # soldered RAM chips + SO-DIMM
    for i in range(4):
        b += R(X(100 + i * 9), Y(76), 7 * k, 6 * k, '#111827', '#4b5563', 0.8, 1)
    b += R(X(185), Y(66), 69 * k, 15 * k, 'url(#gPcbG)', '#052e16', 1, 2) + R(X(185) - 6, Y(66), 6, 15 * k, '#d1d5db', '#475569', 0.8, 1) + R(X(254), Y(66), 6, 15 * k, '#d1d5db', '#475569', 0.8, 1)
    for i in range(4):
        b += R(X(190 + i * 15), Y(68), 12 * k, 10 * k, '#111827', 'none', 0, 1)
    b += silk(X(186), Y(64), 'SO-DIMM DDR5', 5.5)
    # M.2 SSD 2280 with label
    b += R(X(196), Y(10), 80 * k, 22 * k, '#111827', '#475569', 1, 2) + R(X(206), Y(13), 50 * k, 16 * k, '#e5e7eb', '#9ca3af', 0.8, 2) + silk(X(208), Y(22), 'NVMe SSD 1TB  M.2 2280', 5, 'start', 0, '#111827') + screw(X(276), Y(21), 3)
    # Wi-Fi M.2 2230 with antenna leads
    b += R(X(96), Y(10), 30 * k, 22 * k, '#1e3a8a', '#0b0f17', 1, 2) + silk(X(98), Y(18), 'Wi-Fi 7', 5, 'start', 0, '#e5e7eb') + CIR(X(110), Y(26), 3, '#d4a017', 'none', 0) + CIR(X(118), Y(26), 3, '#d4a017', 'none', 0)
    b += PATH(f"M{X(110)},{Y(26)} C{X(110)},{Y(4)} {X(90)},{Y(5)} {X(46)},{Y(4)}", 'none', '#f8fafc', 1.6) + PATH(f"M{X(118)},{Y(26)} C{X(118)},{Y(3)} {X(140)},{Y(3)} {X(190)},{Y(3)}", 'none', '#111827', 1.6)
    # CMOS / RTC cell
    b += CIR(X(232), Y(85), 6 * k, 'url(#gCoin)', '#475569', 1) + silk(X(232), Y(86), 'RTC', 4.5, 'middle', 0, '#334155')
    # USB-C ports on sides
    for yy in (Y(40), Y(58)):
        b += R(X(-4) - 4, yy, 12, 10 * k, '#0b0f17', '#94a3b8', 1, 5)
    b += R(X(320) - 6, Y(50), 12, 10 * k, '#0b0f17', '#94a3b8', 1, 3)
    # battery (pouch cells with label)
    bx, by, bw, bh = X(48), Y(112), 226 * k, 82 * k
    b += R(bx, by, bw, bh, 'url(#gPouch)', '#0b0f17', 1.5, 6)
    for i in range(4):
        b += R(bx + 8 + i * (bw - 16) / 4, by + 8, (bw - 16) / 4 - 6, bh - 16, '#23272e', '#3a3f48', 0.8, 4)
    b += R(bx + bw / 2 - 90, by + bh / 2 - 26, 180, 52, '#e5e7eb', '#9ca3af', 0.8, 3)
    b += silk(bx + bw / 2, by + bh / 2 - 10, 'Li-ion  11.55 V  57 Wh', 7, 'middle', 0, '#111827') + silk(bx + bw / 2, by + bh / 2 + 4, t('Do not puncture, crush or heat', 'Não furar, esmagar nem aquecer', 'No perforar, aplastar ni calentar'), 6, 'middle', 0, '#b91c1c') + silk(bx + bw / 2, by + bh / 2 + 16, '4S1P', 6, 'middle', 0, '#111827')
    for sx in (bx + 10, bx + bw - 10):
        b += screw(sx, by + 10, 3.5) + screw(sx, by + bh - 10, 3.5)
    b += flex(f"M{bx + bw / 2},{by} L{bx + bw / 2},{Y(98)}", 14, '#f1f5f9') + R(bx + bw / 2 - 16, Y(94), 32, 12, '#e5e7eb', '#475569', 1, 2)
    # speakers
    b += R(X(10), Y(130), 30 * k, 56 * k, 'url(#pGrille)', '#0b0f17', 1, 8) + R(X(280), Y(130), 30 * k, 56 * k, 'url(#pGrille)', '#0b0f17', 1, 8)
    # keyboard / touchpad flex
    b += flex(f"M{X(120)},{Y(100)} L{X(120)},{Y(108)}", 18, '#d97706') + flex(f"M{X(200)},{Y(100)} L{X(200)},{Y(108)}", 12, '#d97706')
    # perimeter screw posts
    for sx, sy in [(8, 108), (8, 200), (160, 206), (312, 108), (312, 200), (90, 206), (230, 206)]:
        b += screw(X(sx), Y(sy), 4)
    left = [(t('Cooling fans: they blow air through copper fin stacks at the rear vents', 'Ventoinhas: sopram ar pelas aletas de cobre nas saídas traseiras', 'Ventiladores: soplan aire por las aletas de cobre de las rejillas traseras'), X(40), Y(55)),
            (t('Heat pipes carry heat from the processor to the fins', 'Tubos de calor levam o calor do processador às aletas', 'Los tubos de calor llevan el calor del procesador a las aletas'), X(110), Y(52)),
            (t('Wi-Fi card (M.2 2230) with two antenna cables to the screen', 'Placa Wi-Fi (M.2 2230) com dois cabos de antena até a tela', 'Tarjeta wifi (M.2 2230) con dos cables de antena a la pantalla'), X(108), Y(18)),
            (t('USB-C ports: charging, data and display', 'Portas USB-C: carga, dados e vídeo', 'Puertos USB-C: carga, datos y pantalla'), X(-4), Y(45)),
            (t('Speakers', 'Alto-falantes', 'Altavoces'), X(24), Y(160)),
            (t('Ribbon (flex) cables to keyboard and touchpad: lift the latch before pulling', 'Cabos flat do teclado e touchpad: levante a trava antes de puxar', 'Cables planos del teclado y touchpad: levante el cierre antes de tirar'), X(120), Y(104))]
    right = [(t('M.2 2280 NVMe SSD, held by one screw', 'SSD NVMe M.2 2280, preso por um parafuso', 'SSD NVMe M.2 2280, sujeto con un tornillo'), X(236), Y(21)),
             (t('Processor (SoC) under the cooling plate; usually soldered', 'Processador (SoC) sob a placa de resfriamento; em geral soldado', 'Procesador (SoC) bajo la placa de refrigeración; normalmente soldado'), X(157), Y(55)),
             (t('Memory: a SO-DIMM slot, or chips soldered to the board', 'Memória: slot SO-DIMM, ou chips soldados na placa', 'Memoria: ranura SO-DIMM, o chips soldados en la placa'), X(220), Y(73)),
             (t('Coin cell for the clock (RTC)', 'Bateria do relógio (RTC)', 'Pila del reloj (RTC)'), X(232), Y(85)),
             (t('Battery connector: unplug it first, before any repair', 'Conector da bateria: desligue-o antes de qualquer reparo', 'Conector de la batería: desconéctelo antes de cualquier reparación'), X(160), Y(100)),
             (t('Lithium-ion battery (pouch cells): never puncture or bend; swollen = replace', 'Bateria de íons de lítio: nunca fure nem dobre; inchada = troque', 'Batería de iones de litio: nunca la perfore ni doble; hinchada = cámbiela'), X(230), Y(150))]
    b = leader_list(b, left, 'left', 160, 90, 84, 1, 22)
    b = leader_list(b, right, 'right', 842, 90, 84, 7, 20)
    note = t('Use a plastic spudger to open the cover, keep screws in order (they often differ in length), and wear an ESD strap.', 'Use uma espátula plástica para abrir a tampa, guarde os parafusos em ordem (costumam ter tamanhos diferentes) e use pulseira antiestática.', 'Use una espátula de plástico para abrir la tapa, guarde los tornillos en orden (suelen tener longitudes distintas) y use pulsera antiestática.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-laptop': hw_laptop})


def roller(x, y, r, core='#9ca3af', rubber='#1f2937'):
    return CIR(x, y, r, rubber, '#020617', 1) + CIR(x, y, r * 0.35, core, '#475569', 0.8)


# ---------------------------------------------------------------- Laser printer (realistic cross-section)
def hw_laser(L):
    t = lab3(L)
    title = t('Inside a laser printer (side cutaway)', 'Por dentro de uma impressora a laser (corte lateral)', 'Dentro de una impresora láser (corte lateral)')
    W, H = 1000, 640
    x0, y0 = 220, 70
    b = PATH(f"M{x0},{y0 + 40} Q{x0},{y0} {x0 + 40},{y0} H{x0 + 520} Q{x0 + 560},{y0} {x0 + 560},{y0 + 40} V{y0 + 420} H{x0} Z", 'url(#gPlastic)', '#64748b', 2, "filter='url(#fSh)'")
    b += PATH(f"M{x0 + 16},{y0 + 50} Q{x0 + 16},{y0 + 18} {x0 + 48},{y0 + 18} H{x0 + 512} Q{x0 + 544},{y0 + 18} {x0 + 544},{y0 + 50} V{y0 + 404} H{x0 + 16} Z", '#f1f5f9', '#cbd5e1', 1)
    # output tray (top, recessed)
    b += PATH(f"M{x0 + 40},{y0 + 30} L{x0 + 330},{y0 + 52} L{x0 + 330},{y0 + 60} L{x0 + 40},{y0 + 38} Z", '#cbd5e1', '#64748b', 1)
    for i in range(4):
        b += LN(x0 + 60, y0 + 34 + i * 2, x0 + 300, y0 + 52 + i * 2, '#ffffff', 1.4)
    # paper tray with stack
    tx, ty = x0 + 40, y0 + 330
    b += R(tx, ty, 470, 64, '#e2e8f0', '#64748b', 1.5, 4)
    for i in range(10):
        b += LN(tx + 10, ty + 14 + i * 4, tx + 440, ty + 14 + i * 4, '#ffffff' if i % 2 else '#e5e7eb', 3)
    b += R(tx + 440, ty + 8, 10, 50, '#94a3b8', '#475569', 1, 2)
    # pickup roller (D-shaped) + separation pad
    b += PATH(f"M{x0 + 455},{y0 + 304} a22,22 0 1,1 30,20 z", '#1f2937', '#020617', 1.2) + CIR(x0 + 470, y0 + 312, 6, '#9ca3af', '#475569', 0.8)
    b += R(x0 + 492, y0 + 300, 14, 26, '#7c2d12', '#431407', 1, 2)
    # paper path (dashed): tray -> up the front -> registration -> drum -> fuser -> exit top
    path = f"M{x0 + 470},{y0 + 336} C{x0 + 530},{y0 + 330} {x0 + 530},{y0 + 250} {x0 + 470},{y0 + 246} L{x0 + 150},{y0 + 246} C{x0 + 110},{y0 + 246} {x0 + 101},{y0 + 236} {x0 + 101},{y0 + 210} L{x0 + 101},{y0 + 100} C{x0 + 101},{y0 + 84} {x0 + 112},{y0 + 74} {x0 + 136},{y0 + 72} L{x0 + 160},{y0 + 58}"
    b += PATH(path, 'none', '#ffffff', 7) + PATH(path, 'none', '#2563eb', 2, "stroke-dasharray='9 6'")
    for (ax, ay, bx2, by2) in [(x0 + 380, y0 + 246, x0 + 340, y0 + 246), (x0 + 200, y0 + 246, x0 + 170, y0 + 246)]:
        b += f"<line x1='{ax}' y1='{ay}' x2='{bx2}' y2='{by2}' stroke='#2563eb' stroke-width='2' marker-end='url(#ar)'/>"
    # registration rollers
    b += roller(x0 + 470, y0 + 236, 9) + roller(x0 + 470, y0 + 256, 9, '#d1d5db', '#6b7280')
    # laser scanner unit (top): box, hexagon polygon mirror, lens, fold mirror, beam
    lx, ly = x0 + 250, y0 + 80
    b += R(lx, ly, 230, 70, '#cbd5e1', '#475569', 1.5, 6) + R(lx + 6, ly + 6, 218, 58, '#e2e8f0', '#94a3b8', 1, 4)
    b += PATH(f"M{lx + 40},{ly + 22} l14,0 l7,12 l-7,12 l-14,0 l-7,-12 z", 'url(#gAlu)', '#334155', 1.2)
    b += R(lx + 12, ly + 30, 14, 8, '#7f1d1d', '#450a0a', 1, 1)
    b += f"<ellipse cx='{lx + 130}' cy='{ly + 34}' rx='8' ry='22' fill='#bae6fd' stroke='#0369a1' stroke-width='1.2' opacity='0.85'/>"
    b += LN(lx + 190, ly + 14, lx + 214, ly + 54, '#94a3b8', 4)
    b += PATH(f"M{lx + 26},{ly + 34} L{lx + 40},{ly + 34} L{lx + 200},{ly + 34} L{lx + 160},{ly + 128}", 'none', '#ef4444', 1.6)
    # toner cartridge with drum, developer, hopper
    cx, cy = x0 + 290, y0 + 160
    b += PATH(f"M{cx},{cy} H{cx + 180} Q{cx + 200},{cy} {cx + 200},{cy + 20} V{cy + 58} Q{cx + 200},{cy + 70} {cx + 186},{cy + 70} H{cx - 10} Q{cx - 26},{cy + 70} {cx - 26},{cy + 54} V{cy + 20} Q{cx - 26},{cy} {cx},{cy} Z", '#1f2937', '#020617', 1.5)
    b += CIR(cx + 110, cy + 36, 24, '#111827', '#374151', 1) + silk(cx + 110, cy + 39, 'TONER', 6, 'middle', 0, '#9ca3af')
    b += roller(cx + 40, cy + 64, 13, '#9ca3af', '#4b5563')
    b += CIR(cx - 4, cy + 72, 18, '#15803d', '#052e16', 1.5) + CIR(cx - 4, cy + 72, 6, '#9ca3af', '#475569', 0.8)
    b += roller(cx - 4, cy + 104, 9, '#9ca3af', '#111827')
    # fuser assembly (heat roller and pressure roller side by side; the sheet passes up through the nip)
    fx, fy = x0 + 101, y0 + 160
    b += R(fx - 52, fy - 46, 104, 96, '#fee2e2', '#b91c1c', 1.5, 8)
    b += CIR(fx - 21, fy, 20, '#fca5a5', '#7f1d1d', 1.5) + LN(fx - 21, fy - 12, fx - 21, fy + 12, '#facc15', 3) + CIR(fx + 21, fy, 20, '#cbd5e1', '#475569', 1.5)
    b += silk(fx, fy + 62, '≈180–200 °C', 7, 'middle', 0, '#b91c1c')
    # exit rollers
    b += roller(x0 + 126, y0 + 68, 8) + roller(x0 + 146, y0 + 76, 8, '#d1d5db', '#6b7280')
    # control board + power supply
    b += R(x0 + 520, y0 + 80, 14, 220, 'url(#gPcbG)', '#052e16', 1, 2)
    left = [(t('Fuser: a heated roller and a pressure roller melt the toner into the paper (HOT)', 'Fusor: rolo aquecido e rolo de pressão derretem o toner no papel (QUENTE)', 'Fusor: rodillo calentado y rodillo de presión funden el tóner en el papel (CALIENTE)'), fx - 21, fy),
            (t('Exit rollers and output tray', 'Rolos de saída e bandeja de saída', 'Rodillos de salida y bandeja de salida'), x0 + 136, y0 + 70),
            (t('Imaging drum (green): light-sensitive; keep out of bright light', 'Cilindro fotossensível (verde): proteja da luz forte', 'Tambor fotosensible (verde): protéjalo de la luz intensa'), cx - 4, cy + 72),
            (t('Transfer roller: pulls toner from the drum onto the paper', 'Rolo de transferência: puxa o toner do cilindro para o papel', 'Rodillo de transferencia: pasa el tóner del tambor al papel'), cx - 4, cy + 104),
            (t('Paper tray', 'Bandeja de papel', 'Bandeja de papel'), tx + 120, ty + 30)]
    right = [(t('Laser scanner unit: laser diode, spinning polygon mirror, lens and mirror draw the page on the drum', 'Unidade laser: diodo, espelho poligonal giratório, lente e espelho desenham a página no cilindro', 'Unidad láser: diodo, espejo poligonal giratorio, lente y espejo dibujan la página en el tambor'), lx + 47, ly + 34),
             (t('Toner cartridge: toner hopper and developer roller', 'Cartucho de toner: reservatório e rolo revelador', 'Cartucho de tóner: depósito y rodillo revelador'), cx + 110, cy + 36),
             (t('Formatter and power boards', 'Placas lógica e de alimentação', 'Placas lógica y de alimentación'), x0 + 527, y0 + 190),
             (t('Registration rollers: time the sheet to meet the image', 'Rolos de registro: sincronizam a folha com a imagem', 'Rodillos de registro: sincronizan la hoja con la imagen'), x0 + 470, y0 + 246),
             (t('Pickup roller and separation pad: worn rubber causes jams and double feeds', 'Rolo de tração e almofada separadora: borracha gasta causa atolamentos', 'Rodillo de arrastre y almohadilla: la goma gastada causa atascos'), x0 + 470, y0 + 312)]
    b = leader_list(b, left, 'left', 200, 90, 96, 1, 24)
    b = leader_list(b, right, 'right', 800, 90, 96, 6, 24)
    b += text(W / 2, 590, t('The seven steps: processing, charging, exposing, developing, transferring, fusing, cleaning. The blue dashed line is the paper path.', 'Os sete passos: processamento, carga, exposição, revelação, transferência, fusão e limpeza. A linha azul tracejada é o caminho do papel.', 'Los siete pasos: procesamiento, carga, exposición, revelado, transferencia, fusión y limpieza. La línea azul discontinua es el recorrido del papel.'), 12, 800, INK)
    note = t('Turn the printer off and let the fuser cool before clearing jams; clean toner spills with a toner-rated vacuum only.', 'Desligue a impressora e espere o fusor esfriar antes de tirar atolamentos; limpe toner derramado só com aspirador próprio.', 'Apague la impresora y deje enfriar el fusor antes de quitar atascos; limpie el tóner solo con aspiradora apta.')
    return hw_svg2(W, H, b, title, note)


# ---------------------------------------------------------------- Inkjet printer (realistic front view, lid open)
def hw_inkjet(L):
    t = lab3(L)
    title = t('Inside an inkjet printer (scanner lid raised)', 'Por dentro de uma jato de tinta (tampa do scanner levantada)', 'Dentro de una impresora de tinta (tapa del escáner levantada)')
    W, H = 1000, 600
    x0, y0 = 170, 80
    b = R(x0, y0 + 40, 660, 260, 'url(#gCase)', '#0b0f17', 2, 18) + R(x0 + 24, y0 + 60, 612, 180, '#1f2937', '#0b0f17', 1.5, 10)
    b += PATH(f"M{x0 + 10},{y0 + 40} L{x0 + 40},{y0 - 20} L{x0 + 620},{y0 - 20} L{x0 + 650},{y0 + 40} Z", '#4b5563', '#0b0f17', 1.5) + R(x0 + 70, y0 - 12, 520, 30, '#94a3b8', '#475569', 1, 3)
    # stabilizer rod, encoder strip, belt
    b += R(x0 + 40, y0 + 92, 580, 8, 'url(#gAlu)', '#475569', 0.8, 4)
    b += R(x0 + 40, y0 + 108, 580, 4, '#e0f2fe', '#7dd3fc', 0.6, 1)
    b += LN(x0 + 44, y0 + 124, x0 + 616, y0 + 124, '#0b0f17', 4) + CIR(x0 + 48, y0 + 124, 9, '#4b5563', '#0b0f17', 1) + CIR(x0 + 612, y0 + 124, 9, '#4b5563', '#0b0f17', 1)
    b += R(x0 + 590, y0 + 140, 34, 34, '#374151', '#0b0f17', 1, 4) + CIR(x0 + 607, y0 + 157, 8, 'url(#gAlu)', '#475569', 0.8)
    # carriage with four cartridges (chip contacts)
    cx, cy = x0 + 220, y0 + 66
    b += R(cx, cy, 170, 108, '#d1d5db', '#475569', 1.5, 8) + R(cx + 6, cy + 6, 158, 80, '#9ca3af', '#4b5563', 1, 6)
    for i, (c, n) in enumerate([('#111827', 'BK'), ('#06b6d4', 'C'), ('#d946ef', 'M'), ('#facc15', 'Y')]):
        x = cx + 12 + i * 38
        b += R(x, cy + 10, 32, 70, c, '#0b0f17', 1, 4) + R(x + 4, cy + 14, 24, 14, '#f8fafc', '#475569', 0.6, 2) + silk(x + 16, cy + 24, n, 7, 'middle', 0, '#111827') + R(x + 8, cy + 64, 16, 10, 'url(#gGold)', '#78350f', 0.5, 1)
    b += R(cx + 10, cy + 92, 150, 10, '#475569', '#1f2937', 1, 2)
    # carriage flex cable
    b += flex(f"M{cx + 170},{cy + 40} C{cx + 260},{cy + 40} {cx + 300},{cy + 120} {x0 + 560},{y0 + 200}", 12, '#e5e7eb')
    # platen, paper and feed rollers
    b += R(x0 + 60, y0 + 190, 460, 34, '#111827', '#0b0f17', 1, 3)
    b += R(x0 + 100, y0 + 182, 360, 30, '#ffffff', '#cbd5e1', 1, 2)
    for i in range(6):
        b += roller(x0 + 120 + i * 64, y0 + 230, 7, '#9ca3af', '#374151')
    # maintenance station (capping + wiper) at the right
    b += R(x0 + 470, y0 + 140, 100, 44, '#9ca3af', '#374151', 1.5, 6) + R(x0 + 484, y0 + 148, 72, 14, '#111827', 'none', 0, 4) + R(x0 + 490, y0 + 168, 6, 12, '#ef4444', 'none', 0, 1)
    # output tray and paper input slot
    b += R(x0 + 120, y0 + 300, 420, 18, '#4b5563', '#0b0f17', 1, 3)
    # ink tank variant (below, front view of the tanks)
    for i, c in enumerate(['#111827', '#06b6d4', '#d946ef', '#facc15']):
        b += R(x0 + 30 + i * 46, y0 + 340, 40, 56, '#f8fafc', '#94a3b8', 1, 4) + R(x0 + 34 + i * 46, y0 + 360, 32, 32, c, 'none', 0, 2)
    b += silk(x0 + 30, y0 + 334, t('Ink tank model', 'Modelo com tanque', 'Modelo con tanque'), 7, 'start', 0, '#334155')
    left = [(t('Stabilizer rod the carriage slides on', 'Barra estabilizadora onde o carro desliza', 'Barra estabilizadora por la que se desliza el carro'), x0 + 120, y0 + 96),
            (t('Encoder (timing) strip: tells the printer where the carriage is; smudges cause banding', 'Fita do encoder: informa a posição do carro; sujeira causa faixas', 'Tira del codificador: indica la posición del carro; la suciedad causa bandas'), x0 + 140, y0 + 110),
            (t('Belt that moves the carriage left and right', 'Correia que move o carro para os lados', 'Correa que mueve el carro de lado a lado'), x0 + 160, y0 + 124),
            (t('Paper, platen and feed rollers: the sheet advances one band at a time', 'Papel, base e rolos de alimentação: a folha avança uma faixa por vez', 'Papel, base y rodillos: la hoja avanza una banda cada vez'), x0 + 200, y0 + 200)]
    right = [(t('Ink cartridges (black, cyan, magenta, yellow) with chip contacts', 'Cartuchos (preto, ciano, magenta, amarelo) com contatos de chip', 'Cartuchos (negro, cian, magenta, amarillo) con contactos de chip'), cx + 85, cy + 40),
             (t('Printhead underneath: thousands of tiny nozzles fire drops', 'Cabeça de impressão embaixo: milhares de bicos lançam gotas', 'Cabezal debajo: miles de boquillas lanzan gotas'), cx + 85, cy + 97),
             (t('Flex cable carries signals to the moving carriage', 'Cabo flat leva os sinais ao carro em movimento', 'El cable plano lleva las señales al carro móvil'), x0 + 470, y0 + 160),
             (t('Maintenance station: caps and wipes the nozzles so they do not dry out', 'Estação de manutenção: tampa e limpa os bicos para não secarem', 'Estación de mantenimiento: tapa y limpia las boquillas para que no se sequen'), x0 + 520, y0 + 155),
             (t('Ink tank models: refillable tanks, much lower cost per page', 'Modelos com tanque: reservatórios recarregáveis, custo por página bem menor', 'Modelos con tanque: depósitos recargables, costo por página mucho menor'), x0 + 200, y0 + 370)]
    b = leader_list(b, left, 'left', 150, 110, 100, 1, 22)
    b = leader_list(b, right, 'right', 860, 100, 92, 5, 20)
    note = t('Faded or streaky prints: run the nozzle check and head cleaning from the printer software before replacing anything.', 'Impressão falhada ou riscada: rode o teste de bicos e a limpeza da cabeça pelo software antes de trocar peças.', 'Impresión desvaída o con rayas: ejecute la comprobación de boquillas y la limpieza del cabezal antes de cambiar piezas.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-laser': hw_laser, 'hw-inkjet': hw_inkjet})


def dimm_bank(x, y, n, length, gap=7, horiz=False):
    s = ''
    for i in range(n):
        if horiz:
            s += R(x, y + i * gap, length, 5, '#111827', '#020617', 0.6, 1) + R(x, y + i * gap + 1, length, 3, '#1d4ed8', 'none', 0, 0)
        else:
            s += R(x + i * gap, y, 5, length, '#111827', '#020617', 0.6, 1) + R(x + i * gap + 1, y, 3, length, '#1d4ed8', 'none', 0, 0)
    return s


# ---------------------------------------------------------------- Rack server (realistic 1U, top view + front + back)
def hw_server(L):
    t = lab3(L)
    title = t('A 1U rack server: front, inside (lid off) and back', 'Um servidor de rack 1U: frente, interior (sem tampa) e traseira', 'Un servidor de rack 1U: delante, dentro (sin tapa) y detrás')
    W, H = 1000, 760
    x0, w = 210, 580
    # front panel strip
    fy = 60
    b = R(x0 - 18, fy, w + 36, 44, '#1f2937', '#020617', 1.5, 4) + R(x0 - 18, fy, 18, 44, '#9ca3af', '#475569', 1, 2) + R(x0 + w, fy, 18, 44, '#9ca3af', '#475569', 1, 2)
    for i in range(10):
        x = x0 + 8 + i * 46
        b += R(x, fy + 6, 42, 32, '#374151', '#0b0f17', 1, 2) + R(x + 3, fy + 26, 36, 8, '#1f2937', 'none', 0, 1) + CIR(x + 6, fy + 11, 2, '#22c55e', 'none', 0) + CIR(x + 12, fy + 11, 2, '#f59e0b', 'none', 0)
    b += CIR(x0 + 498, fy + 22, 8, '#0b0f17', '#9ca3af', 1.5) + CIR(x0 + 522, fy + 22, 6, '#1d4ed8', '#93c5fd', 1) + R(x0 + 538, fy + 14, 14, 16, '#0b0f17', '#9ca3af', 1, 1) + R(x0 + 558, fy + 14, 18, 16, '#1d4ed8', '#93c5fd', 1, 1)
    b += silk(x0 + w / 2, fy + 58, t('FRONT', 'FRENTE', 'FRENTE'), 9, 'middle', 0, '#64748b')
    # chassis top view (front at the bottom of this view is confusing; front at top, matching the strip)
    cy, ch = 140, 420
    b += R(x0, cy, w, ch, '#d1d5db', '#4b5563', 2, 4, "filter='url(#fSh)'") + R(x0 + 6, cy + 6, w - 12, ch - 12, '#9ca3af', '#6b7280', 1, 2)
    # drive cage + backplane
    b += R(x0 + 8, cy + 8, w - 16, 52, '#4b5563', '#1f2937', 1, 2)
    for i in range(10):
        b += R(x0 + 12 + i * 56.4, cy + 12, 50, 44, '#6b7280', '#1f2937', 0.8, 2)
    b += R(x0 + 8, cy + 62, w - 16, 10, 'url(#gPcbG)', '#052e16', 1, 1)
    # fan wall
    for i in range(8):
        x = x0 + 14 + i * 70
        b += R(x, cy + 80, 62, 40, '#111827', '#020617', 1, 3) + CIR(x + 16, cy + 100, 14, 'url(#gFan)', '#374151', 1) + CIR(x + 46, cy + 100, 14, 'url(#gFan)', '#374151', 1)
    # motherboard area
    mx, my = x0 + 10, cy + 128
    b += R(mx, my, w - 20, ch - 136, 'url(#gPcbG)', '#052e16', 1.2, 2) + R(mx, my, w - 20, ch - 136, 'url(#pTraceG)', 'none', 0, 2)
    for k, sx in enumerate([x0 + 150, x0 + 380]):
        b += dimm_bank(sx - 76, my + 8, 8, 140, 8) + dimm_bank(sx + 68, my + 8, 8, 140, 8)
        b += R(sx - 6, my + 30, 64, 96, 'url(#pFinsH)', '#475569', 1, 3) + screw(sx - 2, my + 34, 3) + screw(sx + 54, my + 34, 3) + screw(sx - 2, my + 122, 3) + screw(sx + 54, my + 122, 3)
    # PSUs at rear right
    for i in range(2):
        b += R(x0 + w - 110, my + 170 + i * 58, 100, 52, '#4b5563', '#1f2937', 1.2, 3) + R(x0 + w - 24, my + 176 + i * 58, 12, 40, '#facc15', '#854d0e', 0.8, 2)
    # riser with PCIe cards rear left, RAID card, OCP NIC, BMC chip
    b += R(mx + 8, my + 170, 150, 50, '#1f2937', '#020617', 1, 2) + R(mx + 14, my + 176, 138, 16, 'url(#gPcbG)', '#052e16', 0.8, 1) + R(mx + 14, my + 198, 138, 16, 'url(#gPcbG)', '#052e16', 0.8, 1)
    b += R(mx + 180, my + 176, 96, 40, 'url(#gPcbG)', '#052e16', 0.8, 2) + R(mx + 196, my + 184, 34, 24, '#111827', 'none', 0, 1) + silk(mx + 240, my + 200, 'RAID', 6, 'start')
    b += R(mx + 290, my + 230, 120, 40, '#1e3a8a', '#0b0f17', 1, 2) + silk(mx + 300, my + 254, 'OCP 3.0 NIC', 6, 'start', 0, '#e5e7eb')
    b += R(mx + 300, my + 176, 22, 22, '#111827', '#64748b', 0.8, 1) + silk(mx + 326, my + 191, 'BMC', 6, 'start')
    b += silk(x0 + w / 2, cy + ch + 16, t('INSIDE (front at the top, air flows top to bottom)', 'INTERIOR (frente em cima, o ar flui de cima para baixo)', 'INTERIOR (frente arriba, el aire fluye de arriba abajo)'), 9, 'middle', 0, '#64748b')
    # back panel strip
    by = cy + ch + 30
    b += R(x0 - 18, by, w + 36, 44, '#1f2937', '#020617', 1.5, 4)
    b += R(x0 + 6, by + 6, 140, 32, '#374151', '#0b0f17', 1, 2) + R(x0 + 152, by + 6, 30, 32, '#374151', '#0b0f17', 1, 2)
    b += port_rj45(x0 + 200, by + 14, 22, 18, False) + R(x0 + 230, by + 12, 22, 22, '#16a34a', '#14532d', 1, 2)
    for i in range(2):
        b += port_rj45(x0 + 270 + i * 28, by + 14, 22, 18, True)
    for i in range(2):
        b += R(x0 + 340 + i * 30, by + 12, 24, 18, '#9ca3af', '#4b5563', 1, 1)
    b += R(x0 + 410, by + 14, 14, 10, '#0b0f17', '#9ca3af', 1, 1) + R(x0 + 430, by + 14, 20, 12, '#1d4ed8', '#93c5fd', 1, 1)
    for i in range(2):
        b += R(x0 + w - 110, by + 4 + i * 0, 100, 36, '#4b5563', '#0b0f17', 1, 2) if i == 0 else ''
    b += R(x0 + w - 110, by + 4, 48, 36, '#4b5563', '#0b0f17', 1, 2) + R(x0 + w - 58, by + 4, 48, 36, '#4b5563', '#0b0f17', 1, 2)
    b += R(x0 + w - 100, by + 12, 18, 16, '#0b0f17', '#9ca3af', 1, 2) + R(x0 + w - 48, by + 12, 18, 16, '#0b0f17', '#9ca3af', 1, 2)
    b += silk(x0 + w / 2, by + 58, t('BACK', 'TRASEIRA', 'PARTE TRASERA'), 9, 'middle', 0, '#64748b')
    left = [(t('Hot-swap drive bays (2.5"): swap a failed disk while the server runs', 'Baias hot-swap (2,5"): troque um disco com defeito com o servidor ligado', 'Bahías hot-swap (2,5"): cambie un disco averiado con el servidor encendido'), x0 + 40, fy + 22),
            (t('Drive backplane', 'Backplane dos discos', 'Backplane de discos'), x0 + 60, cy + 67),
            (t('Fan wall: redundant, hot-swap fans', 'Parede de ventoinhas: redundantes e hot-swap', 'Pared de ventiladores: redundantes y hot-swap'), x0 + 45, cy + 100),
            (t('Two CPUs under passive heatsinks (the fans do the cooling)', 'Duas CPUs sob dissipadores passivos (as ventoinhas resfriam)', 'Dos CPU bajo disipadores pasivos (los ventiladores refrigeran)'), x0 + 176, my + 78),
            (t('Riser with PCIe cards', 'Riser com placas PCIe', 'Riser con tarjetas PCIe'), mx + 80, my + 195),
            (t('Management port (BMC): remote console even when the server is off', 'Porta de gerenciamento (BMC): console remoto mesmo com o servidor desligado', 'Puerto de gestión (BMC): consola remota incluso con el servidor apagado'), x0 + 241, by + 22)]
    right = [(t('Power button, ID light, USB and video for the crash cart', 'Botão liga, luz de identificação, USB e vídeo', 'Botón, luz de identificación, USB y vídeo'), x0 + 510, fy + 22),
             (t('DIMM slots: 16 per CPU, for ECC memory; fill them in the order the manual shows', 'Slots DIMM: 16 por CPU, para memória ECC; preencha na ordem do manual', 'Ranuras DIMM: 16 por CPU, para memoria ECC; llénelas en el orden del manual'), x0 + 430, my + 60),
             (t('RAID controller and BMC chip', 'Controladora RAID e chip do BMC', 'Controladora RAID y chip del BMC'), mx + 230, my + 196),
             (t('OCP network card', 'Placa de rede OCP', 'Tarjeta de red OCP'), mx + 350, my + 250),
             (t('Redundant hot-swap power supplies: connect them to two different power feeds', 'Fontes redundantes hot-swap: ligue-as a duas alimentações diferentes', 'Fuentes redundantes hot-swap: conéctelas a dos alimentaciones distintas'), x0 + w - 60, my + 220),
             (t('Network ports and SFP+ cages', 'Portas de rede e gaiolas SFP+', 'Puertos de red y jaulas SFP+'), x0 + 352, by + 22)]
    b = leader_list(b, left, 'left', 190, 90, 110, 1, 22)
    b = leader_list(b, right, 'right', 812, 90, 110, 7, 22)
    return hw_svg2(W, H, b, title)


# ---------------------------------------------------------------- UPS (realistic tower, Brazilian NBR 14136 outlets)
def nbr_outlet(x, y, s=46):
    o = R(x, y, s, s, '#e5e7eb', '#475569', 1.2, 6)
    hexd = f"M{x + s * 0.5},{y + 5} L{x + s - 7},{y + s * 0.3} L{x + s - 7},{y + s * 0.72} L{x + s * 0.5},{y + s - 5} L{x + 7},{y + s * 0.72} L{x + 7},{y + s * 0.3} Z"
    o += PATH(hexd, '#cbd5e1', '#64748b', 1)
    o += CIR(x + s * 0.3, y + s * 0.6, 3.6, '#111827', 'none', 0) + CIR(x + s * 0.7, y + s * 0.6, 3.6, '#111827', 'none', 0) + CIR(x + s * 0.5, y + s * 0.34, 3.6, '#111827', 'none', 0)
    return o


def hw_ups(L):
    t = lab3(L)
    title = t('An uninterruptible power supply (UPS)', 'Um nobreak (UPS)', 'Un sistema de alimentación ininterrumpida (SAI)')
    W, H = 1000, 700
    # front
    fx, fy = 110, 70
    b = R(fx, fy, 170, 330, 'url(#gCase)', '#0b0f17', 2, 16, "filter='url(#fSh)'") + R(fx + 14, fy + 14, 142, 302, '#2b313c', '#11151c', 1, 12)
    b += R(fx + 30, fy + 40, 110, 64, '#0b1220', '#334155', 1.5, 4)
    b += f"<text x='{fx + 85}' y='{fy + 66}' font-size='15' font-weight='700' fill='#4ade80' text-anchor='middle' font-family='DejaVu Sans Mono, monospace'>IN 127V</text>"
    b += f"<text x='{fx + 85}' y='{fy + 90}' font-size='12' font-weight='700' fill='#4ade80' text-anchor='middle' font-family='DejaVu Sans Mono, monospace'>LOAD 58%</text>"
    b += CIR(fx + 85, fy + 150, 18, '#374151', '#9ca3af', 2) + PATH(f"M{fx + 85},{fy + 140} v10 M{fx + 78},{fy + 144} a10,10 0 1,0 14,0", 'none', '#e5e7eb', 2)
    for i, c in enumerate(['#22c55e', '#f59e0b', '#ef4444']):
        b += CIR(fx + 55 + i * 30, fy + 200, 5, c, '#0b0f17', 1)
    for i in range(6):
        b += R(fx + 40, fy + 240 + i * 10, 90, 4, '#1f2937', 'none', 0, 2)
    b += silk(fx + 85, fy + 350, t('FRONT', 'FRENTE', 'FRENTE'), 9, 'middle', 0, '#64748b')
    # back
    bx, by = 340, 70
    b += R(bx, by, 340, 330, 'url(#gCase)', '#0b0f17', 2, 16, "filter='url(#fSh)'") + R(bx + 14, by + 14, 312, 302, '#2b313c', '#11151c', 1, 12)
    b += R(bx + 28, by + 28, 140, 160, '#14532d', '#22c55e', 1.5, 8) + silk(bx + 98, by + 46, t('BATTERY + SURGE', 'BATERIA + SURTO', 'BATERÍA + SOBRETENSIÓN'), 7, 'middle', 0, '#bbf7d0')
    b += R(bx + 176, by + 28, 136, 160, '#1e3a8a', '#60a5fa', 1.5, 8) + silk(bx + 244, by + 46, t('SURGE ONLY', 'SÓ SURTO', 'SOLO SOBRETENSIÓN'), 7, 'middle', 0, '#bfdbfe')
    for i in range(4):
        b += nbr_outlet(bx + 40 + (i % 2) * 64, by + 58 + (i // 2) * 62)
        b += nbr_outlet(bx + 186 + (i % 2) * 64, by + 58 + (i // 2) * 62)
    b += R(bx + 30, by + 206, 70, 40, '#cbd5e1', '#475569', 1.2, 6) + PATH(f"M{bx + 65},{by + 246} C{bx + 65},{by + 300} {bx + 10},{by + 290} {bx - 30},{by + 320}", 'none', '#111827', 7)
    b += R(bx + 118, by + 214, 22, 16, '#0b0f17', '#9ca3af', 1, 2) + silk(bx + 129, by + 242, 'USB', 6, 'middle')
    b += CIR(bx + 168, by + 222, 10, '#0b0f17', '#9ca3af', 1.5) + silk(bx + 168, by + 242, t('RESET', 'REARME', 'REARME'), 6, 'middle')
    b += R(bx + 200, by + 204, 110, 56, '#4b5563', '#9ca3af', 1.2, 4) + port_rj45(bx + 242, by + 222, 26, 20, False) + silk(bx + 255, by + 258, 'NMC', 6, 'middle')
    b += screw(bx + 26, by + 300, 4) + screw(bx + 314, by + 300, 4)
    b += silk(bx + 170, by + 350, t('BACK', 'TRASEIRA', 'PARTE TRASERA'), 9, 'middle', 0, '#64748b')
    # inside: battery blocks
    ix, iy = 720, 110
    b += R(ix, iy, 190, 250, '#d1d5db', '#4b5563', 1.5, 8)
    for i in range(2):
        b += R(ix + 16, iy + 20 + i * 110, 158, 96, '#1f2937', '#0b0f17', 1.2, 4) + R(ix + 30, iy + 28 + i * 110, 14, 10, '#dc2626', '#7f1d1d', 0.8, 1) + R(ix + 146, iy + 28 + i * 110, 14, 10, '#111827', '#9ca3af', 0.8, 1)
        b += silk(ix + 95, iy + 72 + i * 110, '12 V  9 Ah  VRLA', 8, 'middle', 0, '#e5e7eb')
    b += silk(ix + 95, iy + 270, t('INSIDE: sealed lead-acid batteries', 'INTERIOR: baterias seladas de chumbo-ácido', 'INTERIOR: baterías selladas de plomo-ácido'), 8, 'middle', 0, '#64748b')
    pts = [(fx + 132, fy + 30), (fx + 85, fy + 150), (fx + 85, fy + 200), (bx + 98, by + 120), (bx + 244, by + 120), (bx + 65, by + 226), (bx + 129, by + 222), (bx + 168, by + 222), (bx + 255, by + 232), (ix + 95, iy + 68)]
    b = nums(b, [(x + 16, y - 16) for x, y in pts])
    b += legend([t('Display: input voltage, load and battery', 'Visor: tensão de entrada, carga e bateria', 'Pantalla: tensión de entrada, carga y batería'),
                 t('Power button', 'Botão liga/desliga', 'Botón de encendido'),
                 t('Status lights: on line, on battery, fault', 'Luzes: rede, bateria, falha', 'Luces: red, batería, fallo'),
                 t('Battery-backed outlets: servers, switches, modem', 'Tomadas com bateria: servidores, switches, modem', 'Tomas con batería: servidores, switches, módem'),
                 t('Surge-only outlets: printers, non-critical devices', 'Tomadas só com proteção: impressoras, itens não críticos', 'Tomas solo con protección: impresoras, equipos no críticos'),
                 t('Input power cord', 'Cabo de entrada', 'Cable de entrada'),
                 t('USB port: tells the server to shut down safely', 'Porta USB: avisa o servidor para desligar com segurança', 'Puerto USB: avisa al servidor para apagarse con seguridad'),
                 t('Circuit breaker reset', 'Rearme do disjuntor', 'Rearme del disyuntor'),
                 t('Network management card (NMC): alerts and remote monitoring', 'Placa de gerenciamento (NMC): alertas e monitoramento remoto', 'Tarjeta de gestión (NMC): alertas y monitorización remota'),
                 t('Batteries: replace every 3 to 5 years; test them regularly', 'Baterias: troque a cada 3 a 5 anos; teste regularmente', 'Baterías: cámbielas cada 3 a 5 años; pruébelas con regularidad')], 60, 452, colw=470, rows=5, size=11.5, wrapn=64)
    b += text(W / 2, 624, t('Types: standby (switches to battery on failure), line-interactive (also corrects voltage), online double-conversion (always runs from the inverter).', 'Tipos: standby (passa para a bateria na falha), interativo (também corrige a tensão), online de dupla conversão (sempre pelo inversor).', 'Tipos: standby (pasa a batería al fallar), interactivo (también corrige la tensión), online de doble conversión (siempre por el inversor).'), 11.5, 800, INK, wrapn=130)
    note = t('Outlets shown are the Brazilian NBR 14136 type. Never plug a laser printer into the battery side: its fuser draws far more than the UPS supplies.', 'As tomadas mostradas são do padrão brasileiro NBR 14136. Nunca ligue uma impressora a laser no lado da bateria: o fusor consome muito mais do que o nobreak fornece.', 'Las tomas mostradas son del tipo brasileño NBR 14136. Nunca conecte una impresora láser al lado de batería: el fusor consume mucho más de lo que da el SAI.')
    return hw_svg2(W, H, b, title, note)


# ---------------------------------------------------------------- Smartphone (realistic, back cover removed)
def hw_phone(L):
    t = lab3(L)
    title = t('Inside a smartphone (back glass removed)', 'Por dentro de um smartphone (sem o vidro traseiro)', 'Dentro de un smartphone (sin el cristal trasero)')
    W, H = 1000, 680
    k = 3.2
    ox, oy = 380, 60
    X = lambda mm: ox + mm * k
    Y = lambda mm: oy + mm * k
    pw, ph = 74, 160
    b = f"<rect x='{X(-2)}' y='{Y(-2)}' width='{(pw + 4) * k}' height='{(ph + 4) * k}' rx='{12 * k}' fill='url(#gAluDark)' stroke='#0b0f17' stroke-width='2' filter='url(#fSh)'/>"
    b += f"<rect x='{X(1.5)}' y='{Y(1.5)}' width='{(pw - 3) * k}' height='{(ph - 3) * k}' rx='{10 * k}' fill='#1b1f27' stroke='#0b0f17' stroke-width='1'/>"
    # antenna bands
    for yy in (Y(18), Y(ph - 18)):
        b += R(X(-2), yy, 2 * k, 3, '#cbd5e1', 'none', 0, 0) + R(X(pw), yy, 2 * k, 3, '#cbd5e1', 'none', 0, 0)
    # buttons and SIM tray
    b += R(X(pw + 1.2), Y(40), 3, 18 * k, '#9ca3af', '#475569', 0.6, 1) + R(X(-2.8), Y(32), 3, 10 * k, '#9ca3af', '#475569', 0.6, 1) + R(X(-2.8), Y(46), 3, 10 * k, '#9ca3af', '#475569', 0.6, 1)
    b += R(X(pw + 0.5), Y(70), 4, 16 * k, '#d1d5db', '#475569', 0.6, 1)
    # logic board (L-shaped, top)
    lb = f"M{X(4)},{Y(5)} H{X(70)} V{Y(52)} H{X(48)} V{Y(36)} H{X(4)} Z"
    b += PATH(lb, 'url(#gPcb)', '#0b0f17', 1.2) + PATH(lb, 'url(#pTrace)', 'none', 0)
    # camera module
    b += R(X(6), Y(6), 30 * k, 28 * k, '#0b0f17', '#4b5563', 1.2, 6)
    for cxm, cym, r in [(14, 14, 6.5), (28, 14, 6.5), (14, 27, 6.5)]:
        b += CIR(X(cxm), Y(cym), r * k, '#111827', '#6b7280', 2) + CIR(X(cxm), Y(cym), r * k * 0.55, '#1e3a8a', '#0b0f17', 1) + CIR(X(cxm) - 3, Y(cym) - 3, r * k * 0.15, '#93c5fd', 'none', 0)
    b += CIR(X(28), Y(27), 2.4 * k, '#fde68a', '#a16207', 1) + CIR(X(28), Y(31.5), 1.4 * k, '#111827', '#4b5563', 0.6)
    # shields over SoC / memory
    b += R(X(40), Y(8), 26 * k, 24 * k, 'url(#gAlu)', '#475569', 1, 2) + silk(X(53), Y(21), 'SoC + RAM', 6, 'middle', 0, '#334155')
    b += R(X(50), Y(34), 18 * k, 16 * k, 'url(#gAlu)', '#475569', 1, 2) + silk(X(59), Y(43), 'NAND', 5.5, 'middle', 0, '#334155')
    for sx, sy in [(5.5, 35), (68.5, 6.5), (68.5, 50), (37, 34)]:
        b += screw(X(sx), Y(sy), 2.6)
    # battery
    bx, by, bw, bh = X(6), Y(54), 62 * k, 78 * k
    b += R(bx, by, bw, bh, 'url(#gPouch)', '#0b0f17', 1.2, 4) + R(bx + 12, by + 14, bw - 24, 60, '#e5e7eb', '#9ca3af', 0.8, 2)
    b += silk(bx + bw / 2, by + 34, 'Li-ion Polymer  3.87 V', 7, 'middle', 0, '#111827') + silk(bx + bw / 2, by + 48, '4500 mAh  17.4 Wh', 7, 'middle', 0, '#111827') + silk(bx + bw / 2, by + 62, t('Do not puncture', 'Não perfurar', 'No perforar'), 6, 'middle', 0, '#b91c1c')
    for i in range(3):
        b += R(bx + 30 + i * 60, by + bh - 10, 30, 6, '#f1f5f9', '#94a3b8', 0.6, 2)
    # wireless charging coil (shown over the battery, normally attached to the back glass)
    ccx, ccy = bx + bw / 2, by + bh * 0.62
    for r in (52, 44, 36, 28):
        b += f"<circle cx='{ccx}' cy='{ccy}' r='{r}' fill='none' stroke='#b45309' stroke-width='3.4' opacity='0.85'/>"
    # battery flex connector
    b += flex(f"M{X(60)},{by} L{X(60)},{Y(50)}", 10, '#d97706') + R(X(57), Y(47.5), 6 * k, 3 * k, '#111827', '#4b5563', 0.8, 1)
    # display flex
    b += flex(f"M{X(46)},{Y(48)} L{X(46)},{Y(53)}", 14, '#d97706')
    # bottom board: speaker, taptic, USB-C, microphone
    b += R(X(4), Y(134), 66 * k, 22 * k, 'url(#gPcb)', '#0b0f17', 1.2, 4)
    b += R(X(6), Y(136), 24 * k, 16 * k, 'url(#pGrille)', '#0b0f17', 1, 4)
    b += R(X(44), Y(137), 22 * k, 12 * k, '#4b5563', '#0b0f17', 1, 3) + silk(X(55), Y(144), t('vibration', 'vibração', 'vibración'), 5.5, 'middle', 0, '#e5e7eb')
    b += R(X(31), Y(158), 12 * k, 3.5 * k, '#0b0f17', '#9ca3af', 1, 5)
    b += CIR(X(26), Y(159.5), 2.5, '#0b0f17', 'none', 0) + CIR(X(48), Y(159.5), 2.5, '#0b0f17', 'none', 0)
    b += flex(f"M{X(12)},{Y(134)} L{X(12)},{Y(52)}", 8, '#d97706')
    left = [(t('Camera module: main, ultra-wide and telephoto lenses', 'Módulo de câmera: lentes principal, ultra-angular e teleobjetiva', 'Módulo de cámara: lentes principal, gran angular y teleobjetivo'), X(14), Y(14)),
            (t('Flash and microphone', 'Flash e microfone', 'Flash y micrófono'), X(28), Y(27)),
            (t('Volume buttons', 'Botões de volume', 'Botones de volumen'), X(-2), Y(40)),
            (t('Flex cable linking the bottom board', 'Cabo flat que liga a placa inferior', 'Cable plano que une la placa inferior'), X(12), Y(100)),
            (t('Loudspeaker', 'Alto-falante', 'Altavoz'), X(17), Y(144)),
            (t('USB-C port: charging and data; clean lint gently with a plastic pick', 'Porta USB-C: carga e dados; limpe o pó com palito plástico', 'Puerto USB-C: carga y datos; limpie la pelusa con una púa de plástico'), X(37), Y(160))]
    right = [(t('System-on-chip and RAM under a metal shield', 'System-on-chip e RAM sob blindagem metálica', 'System-on-chip y RAM bajo blindaje metálico'), X(53), Y(20)),
             (t('Storage (NAND flash), soldered: not upgradeable', 'Armazenamento (flash NAND) soldado: sem upgrade', 'Almacenamiento (flash NAND) soldado: no ampliable'), X(59), Y(42)),
             (t('Battery connector: disconnect first', 'Conector da bateria: desligue primeiro', 'Conector de batería: desconéctelo primero'), X(60), Y(49)),
             (t('SIM tray (or eSIM on the board) and side button', 'Gaveta do SIM (ou eSIM na placa) e botão lateral', 'Bandeja SIM (o eSIM en la placa) y botón lateral'), X(pw + 2), Y(78)),
             (t('Battery (lithium polymer), glued with pull tabs; swollen = stop using', 'Bateria (polímero de lítio), colada com abas de remoção; inchada = pare de usar', 'Batería (polímero de litio), pegada con pestañas; hinchada = deje de usarla'), bx + bw - 30, by + 30),
             (t('Wireless charging coil (on the back glass)', 'Bobina de carregamento sem fio (no vidro traseiro)', 'Bobina de carga inalámbrica (en el cristal trasero)'), ccx + 44, ccy),
             (t('Vibration motor', 'Motor de vibração', 'Motor de vibración'), X(55), Y(143))]
    b = leader_list(b, left, 'left', 340, 90, 92, 1, 26)
    b = leader_list(b, right, 'right', 690, 80, 80, 7, 26)
    note = t('Tablets use the same parts, larger. Phones are sealed with adhesive: repairs need heat, plastic picks and new seals, and the water resistance may be lost.', 'Tablets usam as mesmas peças, maiores. Celulares são vedados com adesivo: reparos exigem calor, palhetas plásticas e vedação nova, e a resistência à água pode se perder.', 'Las tabletas usan las mismas piezas, más grandes. Los móviles van sellados con adhesivo: las reparaciones requieren calor, púas de plástico y juntas nuevas, y puede perderse la resistencia al agua.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-server': hw_server, 'hw-ups': hw_ups, 'hw-phone': hw_phone})


# ================================================================ batch 1, realistic redraws
def rj45_jack(x, y, w=30, h=26, shield=True, leds=True, body='#0b0f17'):
    """Front view of a real RJ45 jack: metal shield, cavity, latch notch at the bottom, 8 gold contacts."""
    s = ''
    if shield:
        s += R(x - 3, y - 3, w + 6, h + 6, 'url(#gAlu)', '#475569', 0.8, 2)
    s += R(x, y, w, h, body, '#020617', 0.8, 1)
    s += R(x + w * 0.3, y + h - 7, w * 0.4, 7, '#2a3140', 'none', 0, 0)
    for i in range(8):
        cx = x + 4 + i * (w - 8) / 7
        s += LN(cx, y + 3, cx, y + 9, '#facc15', 1.1)
    if leds:
        s += R(x + 1, y + h - 5, 5, 3, '#22c55e', 'none', 0, 0.5) + R(x + w - 6, y + h - 5, 5, 3, '#f59e0b', 'none', 0, 0.5)
    return s


def rj11_jack(x, y, w=20, h=18):
    s = R(x, y, w, h, '#0b0f17', '#64748b', 1, 1) + R(x + w * 0.32, y + h - 5, w * 0.36, 5, '#2a3140', 'none', 0, 0)
    for i in range(4):
        s += LN(x + 5 + i * (w - 10) / 3, y + 3, x + 5 + i * (w - 10) / 3, y + 8, '#facc15', 1.1)
    return s


def dc_jack(x, y, r=9):
    return CIR(x, y, r + 3, '#9ca3af', '#475569', 1) + CIR(x, y, r, '#0b0f17', '#020617', 1) + CIR(x, y, r * 0.3, '#d1d5db', 'none', 0)


def usb_a(x, y, w=26, h=11, tongue='#2563eb'):
    return R(x - 2, y - 2, w + 4, h + 4, 'url(#gAlu)', '#475569', 0.8, 1) + R(x, y, w, h, '#0b0f17', 'none', 0, 0) + R(x + 2, y + 1.5, w - 4, h * 0.42, tongue, 'none', 0, 0.5)


def antenna(x, y, h, w=13):
    """Hinged dipole antenna seen from the front, standing up from point (x, y) (the hinge)."""
    s = R(x - w * 0.62, y - 4, w * 1.24, 14, '#1f2937', '#020617', 1, 3) + CIR(x, y + 3, 4, '#374151', '#020617', 0.8)
    d = f"M{x - w / 2},{y - 4} L{x - w / 2 + 1.5},{y - h + 8} Q{x},{y - h - 2} {x + w / 2 - 1.5},{y - h + 8} L{x + w / 2},{y - 4} Z"
    s += PATH(d, 'url(#gCase)', '#020617', 1.2) + LN(x - w / 2 + 3, y - 10, x - w / 2 + 4, y - h + 12, '#64748b', 1.2)
    return s


def hw_router(L):
    t = lab3(L)
    title = t('A home or small-office Wi-Fi router', 'Um roteador Wi-Fi doméstico ou de pequeno escritório', 'Un router wifi doméstico o de pequeña oficina')
    W, H = 1000, 700
    # front view
    x0, y0, w = 290, 210, 420
    b = ''
    for ax in (x0 + 34, x0 + 140, x0 + 280, x0 + 386):
        b += antenna(ax, y0 - 4, 150)
    body = f"M{x0 + 14},{y0} L{x0 + w - 14},{y0} Q{x0 + w},{y0} {x0 + w + 4},{y0 + 14} L{x0 + w + 10},{y0 + 52} Q{x0 + w + 10},{y0 + 62} {x0 + w - 4},{y0 + 62} L{x0 + 4},{y0 + 62} Q{x0 - 10},{y0 + 62} {x0 - 10},{y0 + 52} L{x0 - 4},{y0 + 14} Q{x0},{y0} {x0 + 14},{y0} Z"
    b += PATH(body, 'url(#gCase)', '#020617', 2, "filter='url(#fSh)'") + PATH(f"M{x0 + 6},{y0 + 8} L{x0 + w - 6},{y0 + 8}", 'none', '#64748b', 1.5)
    for i in range(36):
        b += R(x0 + 30 + i * 10, y0 + 14, 5, 10, '#11151c', 'none', 0, 2)
    icons = ['⏻', '◍', '2.4', '5G', '6G', '⇄', 'WPS']
    for i, ic in enumerate(icons):
        cx = x0 + 70 + i * 47
        b += CIR(cx, y0 + 40, 3, '#22c55e' if i != 1 else '#f8fafc', '#020617', 0.5) + silk(cx, y0 + 55, ic, 7, 'middle', 0, '#cbd5e1')
    b += CIR(x0 + 117, y0 + 40, 3, '#ffffff', 'none', 0)
    b += silk(x0 + w / 2, y0 + 84, t('FRONT', 'FRENTE', 'FRENTE'), 9, 'middle', 0, '#64748b')
    # back view
    bx, by, bw, bh = 170, 340, 660, 92
    b += R(bx, by, bw, bh, 'url(#gCase)', '#020617', 2, 10, "filter='url(#fSh)'") + R(bx + 10, by + 10, bw - 20, bh - 20, '#262c37', '#11151c', 1, 6)
    b += dc_jack(bx + 50, by + 46) + silk(bx + 50, by + 76, 'DC 12V 1.5A', 6, 'middle')
    b += R(bx + 86, by + 34, 26, 24, '#0b0f17', '#64748b', 1, 3) + R(bx + 92, by + 38, 14, 16, '#1f2937', '#9ca3af', 0.8, 2) + silk(bx + 99, by + 76, 'ON/OFF', 6, 'middle')
    b += CIR(bx + 140, by + 46, 4, '#0b0f17', '#64748b', 1) + silk(bx + 140, by + 76, 'RESET', 6, 'middle')
    b += usb_a(bx + 168, by + 40) + silk(bx + 181, by + 76, 'USB 3.0', 6, 'middle')
    b += R(bx + 232, by + 24, 50, 48, '#1e3a8a', 'none', 0, 3) + rj45_jack(bx + 242, by + 32) + silk(bx + 257, by + 22, 'WAN', 7, 'middle', 0, '#93c5fd')
    b += R(bx + 300, by + 24, 200, 48, '#3f3a1e', 'none', 0, 3)
    for i in range(4):
        b += rj45_jack(bx + 312 + i * 47, by + 32) + silk(bx + 327 + i * 47, by + 22, str(i + 1), 7, 'middle', 0, '#fde68a')
    b += silk(bx + 400, by + 84, 'LAN', 7, 'middle', 0, '#fde68a')
    b += CIR(bx + 540, by + 46, 9, '#374151', '#9ca3af', 1.2) + silk(bx + 540, by + 76, 'WPS', 6, 'middle')
    b += R(bx + 580, by + 30, 50, 34, '#e5e7eb', '#9ca3af', 0.8, 2)
    for i in range(4):
        b += LN(bx + 586, by + 37 + i * 7, bx + 624, by + 37 + i * 7, '#64748b', 1.2)
    b += silk(bx + bw / 2, by + bh + 18, t('BACK', 'TRASEIRA', 'PARTE TRASERA'), 9, 'middle', 0, '#64748b')
    top = [(t('Antennas: hinged, point them straight up for the best coverage', 'Antenas articuladas: deixe-as na vertical para melhor cobertura', 'Antenas articuladas: póngalas en vertical para mejor cobertura'), x0 + 140, y0 - 110),
           (t('Vents: never cover them or stack things on top', 'Ventilação: nunca cubra nem empilhe coisas em cima', 'Ventilación: nunca la tape ni apile cosas encima'), x0 + 60, y0 + 19)]
    topr = [(t('Status lights: power, internet, Wi-Fi bands, LAN, WPS. Internet light off or red: check the WAN cable and the modem', 'Luzes de status: energia, internet, bandas Wi-Fi, LAN, WPS. Luz de internet apagada ou vermelha: verifique o cabo WAN e o modem', 'Luces de estado: energía, internet, bandas wifi, LAN, WPS. Luz de internet apagada o roja: revise el cable WAN y el módem'), x0 + 117, y0 + 40)]
    b = leader_list(b, top, 'left', 220, 80, 100, 1, 24)
    b = leader_list(b, topr, 'right', 780, 120, 100, 3, 30)
    pts = [(bx + 50, by + 46), (bx + 99, by + 46), (bx + 140, by + 46), (bx + 181, by + 45), (bx + 257, by + 45), (bx + 327, by + 45), (bx + 540, by + 46), (bx + 605, by + 47)]
    b += ''.join(LN(px, py, px, by - 14, '#be123c', 1.2) + CIR(px, py, 3, '#be123c', '#ffffff', 1) + badge(px, by - 26, i + 4) for i, (px, py) in enumerate(pts))
    b += legend([t('Power input (DC adapter)', 'Entrada de energia (fonte DC)', 'Entrada de alimentación (adaptador DC)'),
                 t('Power switch', 'Botão liga/desliga', 'Interruptor'),
                 t('Reset hole: hold 10 s with a pin = factory settings', 'Furo de reset: segure 10 s com um clipe = padrão de fábrica', 'Orificio de reset: 10 s con un clip = valores de fábrica'),
                 t('USB: share a disk or printer', 'USB: compartilhar disco ou impressora', 'USB: compartir disco o impresora'),
                 t('WAN / Internet: cable to the modem or fiber ONT', 'WAN / Internet: cabo para o modem ou a ONT de fibra', 'WAN / Internet: cable al módem o a la ONT de fibra'),
                 t('LAN 1–4: computers, TVs, switches. Each jack has link and activity lights', 'LAN 1–4: computadores, TVs, switches. Cada porta tem luzes de link e atividade', 'LAN 1–4: ordenadores, TV, switches. Cada toma tiene luces de enlace y actividad'),
                 t('WPS button: better disabled for security', 'Botão WPS: melhor desativado por segurança', 'Botón WPS: mejor desactivado por seguridad'),
                 t('Label: default Wi-Fi name, password and admin address; change them', 'Etiqueta: nome e senha Wi-Fi e endereço de administração padrão; troque-os', 'Etiqueta: nombre y clave wifi y dirección de administración por defecto; cámbielos')], 40, 500, colw=480, rows=4, size=10.5, wrapn=86, start=4)
    note = t('Many internet providers supply a single box that is modem and router in one; the ports are the same.', 'Muitos provedores entregam um único aparelho que é modem e roteador ao mesmo tempo; as portas são as mesmas.', 'Muchos proveedores entregan un solo equipo que es módem y router a la vez; los puertos son los mismos.')
    return hw_svg2(W, H, b, title, note)


def sc_apc(x, y, s=1.0, color='#16a34a'):
    """SC/APC connector (green) plugged into a port, seen from the front with the boot pointing down."""
    o = R(x - 9 * s, y - 9 * s, 18 * s, 18 * s, '#9ca3af', '#475569', 1, 2)
    o += R(x - 7 * s, y - 7 * s, 14 * s, 26 * s, color, '#14532d', 1, 2) + R(x - 4 * s, y + 19 * s, 8 * s, 18 * s, color, '#14532d', 1, 2)
    return o


def hw_modems(L):
    t = lab3(L)
    title = t('Three kinds of "modem": fiber ONT, cable and DSL', 'Três tipos de "modem": ONT de fibra, a cabo e DSL', 'Tres tipos de "módem": ONT de fibra, de cable y DSL')
    W, H = 1000, 760
    b = ''
    cols = [(60, t('Fiber modem (ONT / ONU)', 'Modem de fibra (ONT / ONU)', 'Módem de fibra (ONT / ONU)'), ['POWER', 'PON', 'LOS', 'LAN']),
            (380, t('Cable modem (DOCSIS)', 'Modem a cabo (DOCSIS)', 'Módem de cable (DOCSIS)'), ['POWER', 'DS', 'US', 'ONLINE', 'LINK']),
            (700, t('DSL modem', 'Modem DSL', 'Módem DSL'), ['POWER', 'DSL', 'INTERNET', 'LAN'])]
    for k, (cx, name, leds) in enumerate(cols):
        b += text(cx + 120, 66, name, 14, 800, INK)
        # front (box standing) with LED column
        fx, fy = cx + 10, 84
        fill = 'url(#gPlastic)' if k == 0 else 'url(#gCase)'
        lc = '#334155' if k == 0 else '#cbd5e1'
        b += R(fx, fy, 220, 150, fill, '#64748b' if k == 0 else '#020617', 1.8, 14, "filter='url(#fSh)'")
        b += R(fx + 14, fy + 14, 192, 6, '#cbd5e1' if k == 0 else '#11151c', 'none', 0, 3)
        for i, ld in enumerate(leds):
            on = not (ld == 'LOS')
            b += CIR(fx + 34, fy + 38 + i * 22, 4.5, '#22c55e' if on else '#e5e7eb', '#64748b', 0.8) + silk(fx + 48, fy + 42 + i * 22, ld, 8, 'start', 0, lc)
        if k == 0:
            b += R(fx + 120, fy + 40, 80, 86, '#f8fafc', '#cbd5e1', 1, 3)
            for i in range(6):
                b += LN(fx + 128, fy + 52 + i * 11, fx + 190 - (i % 3) * 12, fy + 52 + i * 11, '#94a3b8', 1.5)
            b += R(fx + 128, fy + 112, 40, 8, 'none', '#94a3b8', 1, 0)
        # back panel
        by = 290
        b += R(cx, by, 260, 76, 'url(#gCase)', '#020617', 2, 8) + R(cx + 8, by + 8, 244, 60, '#262c37', '#11151c', 1, 5)
        b += dc_jack(cx + 30, by + 38, 7)
        b += rj45_jack(cx + 156, by + 24)
        if k == 0:
            b += rj45_jack(cx + 196, by + 24)
            b += sc_apc(cx + 90, by + 32)
            b += PATH(f"M{cx + 90},{by + 69} C{cx + 90},{by + 120} {cx + 60},{by + 130} {cx + 40},{by + 170}", 'none', '#facc15', 4)
            b += silk(cx + 90, by + 18, 'PON', 7, 'middle')
        elif k == 1:
            b += rj45_jack(cx + 196, by + 24)
            b += PATH(f"M{cx + 78},{by + 24} l9,-5 l9,5 v14 l-9,5 l-9,-5 Z", 'url(#gGold)', '#78350f', 1.2) + CIR(cx + 87, by + 31, 4, '#d1d5db', '#64748b', 1) + CIR(cx + 87, by + 31, 1.2, '#78350f', 'none', 0)
            b += R(cx + 80, by + 44, 14, 20, '#6b7280', '#374151', 1, 2) + PATH(f"M{cx + 87},{by + 64} C{cx + 87},{by + 120} {cx + 50},{by + 130} {cx + 40},{by + 170}", 'none', '#111827', 6)
            b += silk(cx + 87, by + 18, 'CABLE IN', 7, 'middle')
        else:
            b += rj45_jack(cx + 196, by + 24)
            b += rj11_jack(cx + 78, by + 28) + R(cx + 80, by + 34, 16, 26, '#e5e7eb', '#94a3b8', 1, 2)
            b += PATH(f"M{cx + 88},{by + 60} C{cx + 88},{by + 120} {cx + 50},{by + 130} {cx + 40},{by + 170}", 'none', '#cbd5e1', 3.5)
            b += silk(cx + 88, by + 18, 'DSL', 7, 'middle')
        b += silk(cx + 170, by + 18, 'LAN', 7, 'middle')
        b += silk(cx + 130, by + 90, t('back panel', 'painel traseiro', 'panel trasero'), 8, 'middle', 0, '#64748b')
    pts = [(cx0, cy0) for cx0, cy0 in [(60 + 90, 322), (60 + 44, 84 + 82), (60 + 160, 140 - 4), (380 + 87, 321), (380 + 44, 84 + 104), (700 + 88, 330), (700 + 171, 337)]]
    offs = [(-26, 14), (-24, 0), (0, -18), (-26, 14), (-24, 0), (-24, 10), (0, 26)]
    b = nums(b, [(x + dx, y + dy) for (x, y), (dx, dy) in zip(pts, offs)])
    b += legend([t('Green SC/APC fiber connector: angled polish, never mix it with blue (UPC)', 'Conector de fibra SC/APC verde: polimento angular, não misture com o azul (UPC)', 'Conector de fibra SC/APC verde: pulido angular, no lo mezcle con el azul (UPC)'),
                 t('LOS light: red or blinking = no light arriving; call the provider', 'Luz LOS: vermelha ou piscando = não chega luz; chame o provedor', 'Luz LOS: roja o parpadeando = no llega luz; llame al proveedor'),
                 t('Label: serial number and GPON ID the provider uses to activate the box', 'Etiqueta: número de série e ID GPON usados pelo provedor para ativar', 'Etiqueta: número de serie e ID GPON que usa el proveedor para activar'),
                 t('Coaxial F connector: screws on; finger-tight, then a quarter turn', 'Conector coaxial F: rosqueado; aperte com os dedos e mais um quarto de volta', 'Conector coaxial F: roscado; apriete con los dedos y un cuarto de vuelta más'),
                 t('DS and US lights: downstream and upstream channels locked', 'Luzes DS e US: canais de descida e subida sincronizados', 'Luces DS y US: canales de bajada y subida sincronizados'),
                 t('RJ11 phone jack: narrower than RJ45, 4 contacts used', 'Tomada telefônica RJ11: mais estreita que a RJ45, 4 contatos', 'Toma telefónica RJ11: más estrecha que la RJ45, 4 contactos'),
                 t('LAN (RJ45): Ethernet cable to the router\'s WAN port', 'LAN (RJ45): cabo de rede até a porta WAN do roteador', 'LAN (RJ45): cable de red al puerto WAN del router')], 40, 486, colw=480, rows=4, size=10.5, wrapn=84)
    steps = [t('Provider network', 'Rede do provedor', 'Red del proveedor'), t('Wall outlet / fiber box', 'Tomada / caixa de fibra', 'Toma / caja de fibra'), t('Modem or ONT', 'Modem ou ONT', 'Módem u ONT'), t('Router (WAN port)', 'Roteador (porta WAN)', 'Router (puerto WAN)'), t('Your devices', 'Seus aparelhos', 'Sus dispositivos')]
    for i, s in enumerate(steps):
        x = 40 + i * 190
        b += R(x, 624, 160, 44, '#f1f5f9', '#94a3b8', 1.2, 8) + text(x + 80, 650, s, 11.5, 700, INK, wrapn=22)
        if i < 4:
            b += arrow(x + 162, 646, x + 188, 646)
    b += text(W / 2, 694, t('The modem converts the provider\'s signal (light, radio over coax, or phone line) into Ethernet.', 'O modem converte o sinal do provedor (luz, rádio pelo coaxial ou linha telefônica) em Ethernet.', 'El módem convierte la señal del proveedor (luz, radio por coaxial o línea telefónica) en Ethernet.'), 11.5, 600, MUTED)
    note = t('Never look into a fiber end; the laser light is invisible and can damage your eyes.', 'Nunca olhe dentro de uma ponta de fibra; a luz do laser é invisível e pode ferir os olhos.', 'Nunca mire el extremo de una fibra; la luz láser es invisible y puede dañar los ojos.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-router': hw_router, 'hw-modems': hw_modems})


PAIR25 = [('#f8fafc', '#2563eb'), ('#f8fafc', '#f97316'), ('#f8fafc', '#16a34a'), ('#f8fafc', '#92400e'), ('#f8fafc', '#94a3b8'),
          ('#dc2626', '#2563eb'), ('#dc2626', '#f97316'), ('#dc2626', '#16a34a'), ('#dc2626', '#92400e'), ('#dc2626', '#94a3b8'),
          ('#111827', '#2563eb'), ('#111827', '#f97316')]


def wire(x1, y1, x2, y2, base, stripe, w=3.4, d=None):
    path = d or f"M{x1},{y1} L{x2},{y2}"
    return PATH(path, 'none', '#0f172a', w + 1.2) + PATH(path, 'none', base, w) + PATH(path, 'none', stripe, w * 0.45, "stroke-dasharray='4 4'")


def clip66(x, y):
    """One 66-block clip seen from the front: a metal fork with a slot at the top."""
    return (PATH(f"M{x - 5},{y + 16} L{x - 5},{y + 2} L{x - 1.2},{y} L{x - 1.2},{y + 9} L{x + 1.2},{y + 9} L{x + 1.2},{y} L{x + 5},{y + 2} L{x + 5},{y + 16} Z", 'url(#gAlu)', '#475569', 0.9))


def hw_blocks(L):
    t = lab3(L)
    title = t('Punch-down blocks: the 66 block and the 110 block', 'Blocos de inserção: o bloco 66 e o bloco 110', 'Bloques de inserción: el bloque 66 y el bloque 110')
    W, H = 1000, 800
    b = ''
    # ---- 66 block (top half of a 50-pair block, M66 style, on its standoff bracket)
    bx, by, bw = 150, 92, 250
    rows = 22
    rh = 22
    bh = rows * rh + 40
    b += text(bx + bw / 2, 64, t('66 block (telephone, legacy)', 'Bloco 66 (telefonia, legado)', 'Bloque 66 (telefonía, heredado)'), 14, 800, INK)
    b += R(bx - 14, by - 10, bw + 28, bh + 20, '#cbd5e1', '#64748b', 1.5, 3) + screw(bx - 4, by, 4) + screw(bx + bw + 4, by, 4) + screw(bx - 4, by + bh, 4) + screw(bx + bw + 4, by + bh, 4)
    b += R(bx, by, bw, bh, '#f5f0e6', '#a8a29e', 1.8, 4, "filter='url(#fSh)'")
    # fanning strips (teeth) on both sides
    for side in (bx + 4, bx + bw - 18):
        b += R(side, by + 14, 14, bh - 28, '#ece4d4', '#a8a29e', 1, 2)
        for r in range(rows):
            b += R(side + 2, by + 22 + r * rh + 12, 10, 4, '#d6cbb6', 'none', 0, 1)
    cols = [bx + 50, bx + 98, bx + 152, bx + 200]
    for r in range(rows):
        y = by + 20 + r * rh
        for cx in cols:
            b += clip66(cx, y)
        if r % 5 == 4:
            b += LN(bx + 30, y + rh - 1.5, bx + bw - 30, y + rh - 1.5, '#a8a29e', 1)
    # bridging clips on the first pairs
    for r in range(8):
        y = by + 20 + r * rh
        b += R(cols[1] - 6, y + 4, cols[2] - cols[1] + 12, 9, 'url(#gAlu)', '#475569', 0.9, 2) + R(cols[1] + 14, y + 2, cols[2] - cols[1] - 28, 13, '#1f2937', '#020617', 0.8, 2)
    # incoming 25-pair cable from the left, wires to the left clips
    cxc, cyc = 40, by + 330
    b += R(cxc - 18, cyc, 36, 220, '#9ca3af', '#4b5563', 1.5, 8) + R(cxc - 18, cyc - 8, 36, 12, '#6b7280', '#374151', 1, 3)
    for r in range(12):
        y = by + 20 + r * rh + 10
        base, stripe = PAIR25[r // 2]
        if r % 2:
            base, stripe = stripe, base
        d = f"M{cxc - 8 + (r % 6) * 3},{cyc - 4} C{cxc},{cyc - 120 + r * 6} {bx - 30},{y} {cols[0]},{y}"
        b += wire(0, 0, 0, 0, base, stripe, 3.2, d)
    # cross-connect wires leaving to the right clips
    for r in range(6):
        y = by + 20 + r * rh + 10
        b += wire(0, 0, 0, 0, '#f8fafc', '#2563eb' if r % 2 == 0 else '#f8fafc', 2.6, f"M{cols[3]},{y} C{bx + bw + 20},{y} {bx + bw + 40},{y + 40} {bx + bw + 60},{y + 60}")
    left = [(t('25-pair cable from the street or phone system', 'Cabo de 25 pares vindo da rua ou da central', 'Cable de 25 pares desde la calle o la centralita'), cxc, cyc + 110),
            (t('Fanning strip: each wire passes between two teeth before its clip', 'Pente guia: cada fio passa entre dois dentes antes do clipe', 'Peine guía: cada cable pasa entre dos dientes antes de su clip'), bx + 11, by + 300),
            (t('50 rows × 4 clips. The two left clips of a row are joined, and so are the two right ones', '50 linhas × 4 clipes. Os dois clipes da esquerda de uma linha são ligados, e os dois da direita também', '50 filas × 4 clips. Los dos clips izquierdos de una fila están unidos, y los dos derechos también'), cols[0], by + 20 + 15 * rh + 8)]
    right = [(t('Bridging clip: joins the left and right halves; pull it to isolate a line for testing', 'Clipe de ponte: une as metades esquerda e direita; retire-o para isolar a linha e testar', 'Clip puente: une las mitades izquierda y derecha; quítelo para aislar la línea y probar'), (cols[1] + cols[2]) / 2, by + 20 + 3 * rh + 8),
             (t('Cross-connect wire to the phones or the next block', 'Fio de jumper para os telefones ou o próximo bloco', 'Cable de puente hacia los teléfonos o el siguiente bloque'), bx + bw + 40, by + 20 + 3 * rh + 40),
             (t('Standoff bracket screwed to the plywood backboard', 'Suporte espaçador parafusado na placa de madeira', 'Soporte separador atornillado al tablero de madera'), bx + bw + 10, by + bh)]
    # numbered badges near the parts, legend below
    marks = [(cxc + 26, cyc + 110), (bx + 11, by + 300), (cols[0] - 20, by + 20 + 15 * rh + 8), ((cols[1] + cols[2]) / 2, by + 20 + 3 * rh - 6), (bx + bw + 58, by + 20 + 3 * rh + 60), (bx + bw + 24, by + bh + 6)]
    for i, ((lab, px, py), (mx, my)) in enumerate(zip(left + right, marks)):
        b += badge(mx, my, i + 1)
    # ---- 110 block
    qx, qy, qw = 560, 100, 380
    b += text(qx + qw / 2, 64, t('110 block (data and voice, Cat 5e/6)', 'Bloco 110 (dados e voz, Cat 5e/6)', 'Bloque 110 (datos y voz, Cat 5e/6)'), 14, 800, INK)
    b += R(qx, qy, qw, 300, '#1f2937', '#020617', 2, 4, "filter='url(#fSh)'")
    b += R(qx - 10, qy + 6, 10, 288, '#111827', '#020617', 1, 2) + R(qx + qw, qy + 6, 10, 288, '#111827', '#020617', 1, 2)
    colors = ['#2563eb', '#f97316', '#16a34a', '#92400e', '#64748b']
    for r in range(4):
        y = qy + 16 + r * 70
        # index strip with teeth and laid-in wires
        b += R(qx + 12, y + 30, qw - 24, 26, '#f1f5f9', '#64748b', 1, 2)
        for k in range(48):
            px = qx + 22 + k * 7.1
            pc = PAIR25[(k // 2) % 4]
            col = [colors[(k // 2) % 4], '#f8fafc'][k % 2]
            b += LN(px, y + 32, px, y + 54, '#0f172a', 3.4) + LN(px, y + 32, px, y + 54, col, 2.3)
        # connecting blocks (C-4) pressed on top, only on first rows
        if r < 3:
            for k in range(6):
                cx = qx + 18 + k * 57
                b += R(cx, y, 54, 30, '#f8fafc', '#475569', 1.2, 3)
                for j in range(4):
                    b += R(cx + 3 + j * 12.5, y + 4, 10, 22, colors[j], '#0f172a', 0.6, 1.5)
                b += LN(cx + 2, y + 15, cx + 52, y + 15, '#ffffff', 1.2, "opacity='0.6'")
        else:
            b += R(qx + 12, y, qw - 24, 26, '#334155', '#020617', 1, 2)
            for k in range(48):
                b += R(qx + 20 + k * 7.1, y + 6, 3, 14, '#0b0f17', 'none', 0, 0.5)
        b += R(qx + 12, y + 58, qw - 24, 8, '#e5e7eb', '#9ca3af', 0.6, 1)
    marks2 = [(qx + 18 + 1 * 57 + 27, qy + 6), (qx + 70, qy + 16 + 3 * 70 + 43), (qx + qw + 18, qy + 16 + 3 * 70 + 12), (qx + qw + 18, qy + 16 + 62)]
    for i, (mx, my) in enumerate(marks2):
        b += badge(mx, my, i + 7)
    # punch-down tool
    tx, ty = 590, 436
    b += PATH(f"M{tx},{ty + 6} Q{tx},{ty} {tx + 8},{ty} L{tx + 170},{ty + 4} L{tx + 170},{ty + 34} L{tx + 8},{ty + 38} Q{tx},{ty + 38} {tx},{ty + 32} Z", '#f59e0b', '#92400e', 1.8, "filter='url(#fSh)'")
    for i in range(9):
        b += LN(tx + 20 + i * 14, ty + 5, tx + 20 + i * 14, ty + 33, '#b45309', 2)
    b += R(tx + 170, ty + 8, 26, 22, '#1f2937', '#020617', 1.2, 2) + R(tx + 196, ty + 12, 46, 14, 'url(#gAlu)', '#475569', 1, 1)
    b += PATH(f"M{tx + 242},{ty + 12} L{tx + 262},{ty + 14} L{tx + 262},{ty + 19} L{tx + 248},{ty + 19} L{tx + 248},{ty + 26} L{tx + 242},{ty + 26} Z", 'url(#gAlu)', '#334155', 1)
    b += badge(tx + 280, ty + 19, 11)
    leg = [t('25-pair cable from the street or phone system', 'Cabo de 25 pares vindo da rua ou da central', 'Cable de 25 pares desde la calle o la centralita'),
           t('Fanning strip: each wire passes between two teeth', 'Pente guia: cada fio passa entre dois dentes', 'Peine guía: cada cable pasa entre dos dientes'),
           t('Split clips: the two left clips of a row are joined; so are the two right ones', 'Clipes divididos: os dois da esquerda são ligados; os dois da direita também', 'Clips divididos: los dos izquierdos están unidos; los dos derechos también'),
           t('Bridging clip: joins both halves; pull it to isolate a line for testing', 'Clipe de ponte: une as metades; retire-o para isolar a linha e testar', 'Clip puente: une las mitades; quítelo para aislar la línea y probar'),
           t('Cross-connect wire to the phones or the next block', 'Fio de jumper para os telefones ou o próximo bloco', 'Cable de puente hacia los teléfonos u otro bloque'),
           t('Standoff bracket on the plywood backboard', 'Suporte espaçador na placa de madeira', 'Soporte separador en el tablero de madera'),
           t('Connecting blocks (C-4 or C-5) pressed over the wires, color-coded by pair', 'Blocos de conexão (C-4 ou C-5) prensados sobre os fios, com cores por par', 'Bloques de conexión (C-4 o C-5) prensados sobre los cables, con colores por par'),
           t('Index strip: wires laid in pair order before the block goes on', 'Régua de índice: fios na ordem dos pares antes do bloco', 'Regleta índice: cables en orden de pares antes del bloque'),
           t('Black 110 wiring base with legs', 'Base 110 preta com pés', 'Base 110 negra con patas'),
           t('Label strip for circuit numbers', 'Régua de etiquetas para os circuitos', 'Regleta de etiquetas para los circuitos'),
           t('Impact punch-down tool: the blade\'s cutting edge faces the wire end', 'Ferramenta de impacto: o corte da lâmina fica para a ponta do fio', 'Herramienta de impacto: el filo mira al extremo del cable')]
    b += legend(leg, 560, 512, colw=430, rows=11, size=10.5, wrapn=78, step=23)
    note = t('66 blocks are found in older phone rooms and are not rated for modern data; 110 blocks (and the back of patch panels) carry Ethernet.', 'Blocos 66 aparecem em salas de telefonia antigas e não servem para dados modernos; blocos 110 (e o verso dos patch panels) levam Ethernet.', 'Los bloques 66 están en salas telefónicas antiguas y no sirven para datos modernos; los 110 (y la parte trasera de los paneles) llevan Ethernet.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-blocks': hw_blocks})


W568B = [('#f8fafc', '#f97316'), ('#f97316', '#f97316'), ('#f8fafc', '#16a34a'), ('#2563eb', '#2563eb'),
         ('#f8fafc', '#2563eb'), ('#16a34a', '#16a34a'), ('#f8fafc', '#92400e'), ('#92400e', '#92400e')]


def swatch(x, y, base, stripe, w=30, h=14):
    s = R(x, y, w, h, base, '#475569', 1, 3)
    if base != stripe:
        for k in range(max(1, int(w / 8))):
            s += PATH(f"M{x + 2 + k * 8},{y + h} L{x + min(w - 1, 6 + k * 8)},{y}", 'none', stripe, 3.2 if w > 20 else 2.2)
        s += R(x, y, w, h, 'none', '#475569', 1, 3)
    return s


def plug_small(x, y, flip=False, boot='#2563eb'):
    """Patch-cable end seen from above: snagless boot plus clear plug. flip: plug points left."""
    sgn = -1 if flip else 1
    s = ''
    bx = x if not flip else x - 46
    s += R(bx, y - 9, 46, 18, boot, '#1e3a8a', 1.2, 5)
    px = x + 46 if not flip else x - 46 - 40
    s += R(px, y - 11, 40, 22, '#e2e8f0', '#94a3b8', 1.2, 2, "opacity='0.9'")
    for i in range(8):
        s += LN(px + (2 if not flip else 6), y - 8 + i * 2.3, px + 34, y - 8 + i * 2.3, W568B[i][0] if W568B[i][0] != '#f8fafc' else W568B[i][1], 1)
    tip = px + 36 if not flip else px + 1
    s += R(tip, y - 10, 3, 20, '#facc15', 'none', 0, 0)
    return s


def hw_patch(L):
    t = lab3(L)
    title = t('A network patch cable and its RJ45 plug', 'Um patch cord de rede e seu conector RJ45', 'Un latiguillo de red y su conector RJ45')
    W, H = 1000, 760
    b = ''
    # whole cable
    b += PATH("M196,110 C330,40 430,170 520,110 S700,50 800,110", 'none', '#1e3a8a', 13) + PATH("M196,110 C330,40 430,170 520,110 S700,50 800,110", 'none', '#3b82f6', 10) + PATH("M196,106 C330,36 430,166 520,106 S700,46 800,106", 'none', '#93c5fd', 2, "opacity='0.7'")
    b += plug_small(150, 110, True) + plug_small(800, 110, False)
    b += silk(500, 152, 'CAT6 U/UTP 24AWG 4PR ISO/IEC 11801   1.5 m', 7.5, 'middle', 0, '#334155')
    # big plug, top view (contacts facing you), tip to the left
    px, py, pl, pw = 120, 250, 300, 160
    b += text(px + pl / 2 + 60, 236, t('RJ45 plug, enlarged (contacts facing you)', 'Conector RJ45 ampliado (contatos para você)', 'Conector RJ45 ampliado (contactos hacia usted)'), 12.5, 800, INK)
    # boot and cable jacket
    b += R(px + pl + 70, py + 40, 150, 80, '#3b82f6', '#1e3a8a', 1.5, 10)
    b += PATH(f"M{px + pl - 10},{py + 18} L{px + pl + 80},{py + 30} L{px + pl + 80},{py + 130} L{px + pl - 10},{py + 142} Z", '#2563eb', '#1e3a8a', 1.5)
    # jacket inside plug
    b += R(px + 170, py + 44, 150, 72, '#3b82f6', '#1e40af', 1.2, 6)
    # conductors
    for i in range(8):
        y = py + 22 + i * 16.5
        base, stripe = W568B[i]
        b += wire(0, 0, 0, 0, base, stripe, 7, f"M{px + 44},{y} L{px + 150},{y} C{px + 165},{y} {px + 170},{py + 60 + i * 5.5} {px + 190},{py + 60 + i * 5.5}")
    # clear plastic body
    body = f"M{px},{py} L{px + pl},{py} L{px + pl},{py + pw} L{px},{py + pw} Z"
    b += PATH(body, '#dbeafe', '#64748b', 1.8, "fill-opacity='0.28' filter='url(#fSh)'")
    b += R(px + 6, py + 6, pl - 12, 8, '#ffffff', 'none', 0, 2, "opacity='0.55'")
    # contact blades and ribs
    for i in range(8):
        y = py + 22 + i * 16.5
        b += R(px + 6, y - 5, 34, 10, 'url(#gGold)', '#78350f', 0.9, 1) + silk(px - 8, y + 3, str(i + 1), 9, 'end', 0, '#334155')
    for i in range(9):
        b += LN(px + 4, py + 13.5 + i * 16.5, px + 44, py + 13.5 + i * 16.5, '#94a3b8', 1)
    # strain-relief bar (crimped)
    b += R(px + 196, py + 34, 22, 92, '#e2e8f0', '#64748b', 1.2, 2, "fill-opacity='0.75'")
    b += R(px + 98, py + 12, 16, 136, '#e2e8f0', '#64748b', 1.2, 2, "fill-opacity='0.55'")
    # side view with latch
    sx, sy = 120, 470
    b += text(sx + 210, sy - 10, t('Side view: the latch clicks into the jack', 'Vista lateral: a trava encaixa na tomada', 'Vista lateral: la pestaña encaja en la toma'), 11.5, 700, MUTED)
    b += R(sx, sy, 160, 44, '#dbeafe', '#64748b', 1.5, 3, "fill-opacity='0.4'") + PATH(f"M{sx + 20},{sy + 44} L{sx + 140},{sy + 64} L{sx + 146},{sy + 58} L{sx + 60},{sy + 44}", '#dbeafe', '#64748b', 1.5, "fill-opacity='0.6'")
    b += R(sx + 160, sy + 4, 60, 36, '#2563eb', '#1e3a8a', 1.2, 4) + PATH(f"M{sx + 150},{sy + 44} L{sx + 178},{sy + 66} L{sx + 200},{sy + 60} L{sx + 186},{sy + 44} Z", '#2563eb', '#1e3a8a', 1.2)
    b += R(sx + 220, sy + 10, 180, 24, '#3b82f6', '#1e3a8a', 1.2, 10)
    for i in range(8):
        b += R(sx + 4, sy + 3, 30, 4, 'url(#gGold)', 'none', 0, 0)
    marks = [(px + 23, py + 14), (px + 106, py + 4), (px + 207, py + 28), (px + 120, py + 100), (px + pl + 145, py + 42), (sx + 120, sy + 74), (500, 70)]
    b = nums(b, marks)
    # T568B / A tables
    tx = 610
    names = [t('white-orange', 'branco-laranja', 'blanco-naranja'), t('orange', 'laranja', 'naranja'), t('white-green', 'branco-verde', 'blanco-verde'), t('blue', 'azul', 'azul'),
             t('white-blue', 'branco-azul', 'blanco-azul'), t('green', 'verde', 'verde'), t('white-brown', 'branco-marrom', 'blanco-marrón'), t('brown', 'marrom', 'marrón')]
    amap = [2, 5, 0, 3, 4, 1, 6, 7]
    for k, (hdr, idx, x0) in enumerate([('T568B', list(range(8)), tx), ('T568A', amap, tx + 190)]):
        b += text(x0 + 70, 270, hdr, 15, 800, '#1d4ed8' if k == 0 else '#15803d')
        for i, j in enumerate(idx):
            y = 286 + i * 26
            b += swatch(x0, y, *W568B[j]) + text(x0 + 38, y + 12, f'{i + 1}  {names[j]}', 11.5, 600, INK, anchor='start')
    b += text(tx + 180, 512, t('Same standard on both ends = straight-through (normal).', 'Mesmo padrão nas duas pontas = direto (normal).', 'Mismo estándar en ambos extremos = directo (normal).'), 11, 700, INK)
    b += text(tx + 180, 530, t('A on one end and B on the other = crossover.', 'A numa ponta e B na outra = cruzado.', 'A en un extremo y B en el otro = cruzado.'), 11, 700, INK)
    b += legend([t('Gold contact blades, pins 1 to 8: pressed down into the wires when crimped', 'Lâminas de contato douradas, pinos 1 a 8: descem sobre os fios na crimpagem', 'Cuchillas de contacto doradas, pines 1 a 8: bajan sobre los cables al crimpar'),
                 t('Conductor channels: each wire must reach the end of its channel', 'Canais dos condutores: cada fio deve chegar ao fim do canal', 'Canales de los conductores: cada cable debe llegar al final del canal'),
                 t('Strain relief: crimped onto the jacket, not onto bare wires', 'Alívio de tensão: prende a capa do cabo, não os fios soltos', 'Alivio de tensión: sujeta la cubierta, no los cables sueltos'),
                 t('Wires in T568B order, untwisted as little as possible', 'Fios na ordem T568B, destrançados o mínimo possível', 'Cables en orden T568B, destrenzados lo mínimo posible'),
                 t('Snagless boot: protects the latch from breaking', 'Capa protetora (boot): evita que a trava quebre', 'Funda (boot): evita que la pestaña se rompa'),
                 t('Latch: press it to release the plug', 'Trava: pressione para soltar o conector', 'Pestaña: presiónela para soltar el conector'),
                 t('Jacket print: category, shielding, wire gauge and length', 'Impressão na capa: categoria, blindagem, bitola e comprimento', 'Impresión en la cubierta: categoría, blindaje, calibre y longitud')], 40, 586, colw=480, rows=4, size=11, wrapn=82)
    note = t('Hold the plug with the latch away from you and the contacts up: pin 1 is on the left.', 'Segure o conector com a trava para longe de você e os contatos para cima: o pino 1 fica à esquerda.', 'Sujete el conector con la pestaña hacia el otro lado y los contactos hacia arriba: el pin 1 queda a la izquierda.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-patch': hw_patch})


def fan120(x, y, s, frame='#111827'):
    """Square case fan (s = frame size in px) seen from the front, centered at x, y."""
    import math
    o = R(x - s / 2, y - s / 2, s, s, frame, '#020617', 1.4, s * 0.08)
    for dx in (-1, 1):
        for dy in (-1, 1):
            o += CIR(x + dx * s * 0.41, y + dy * s * 0.41, s * 0.035, '#374151', '#020617', 0.6)
    r = s * 0.46
    o += CIR(x, y, r, '#0b0f17', '#020617', 1)
    for a in range(0, 360, 40):
        t = math.radians(a)
        x1, y1 = x + r * 0.3 * math.cos(t), y + r * 0.3 * math.sin(t)
        x2, y2 = x + r * 0.95 * math.cos(t + 0.55), y + r * 0.95 * math.sin(t + 0.55)
        x3, y3 = x + r * 0.95 * math.cos(t + 0.95), y + r * 0.95 * math.sin(t + 0.95)
        x4, y4 = x + r * 0.3 * math.cos(t + 0.5), y + r * 0.3 * math.sin(t + 0.5)
        o += PATH(f"M{x1:.1f},{y1:.1f} Q{x + r * 0.8 * math.cos(t + 0.15):.1f},{y + r * 0.8 * math.sin(t + 0.15):.1f} {x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f} Q{x + r * 0.7 * math.cos(t + 0.6):.1f},{y + r * 0.7 * math.sin(t + 0.6):.1f} {x4:.1f},{y4:.1f} Z", '#3f4756', '#1f2937', 0.6)
    return o + CIR(x, y, r * 0.3, '#1f2937', '#4b5563', 1) + CIR(x, y, r * 0.12, '#4b5563', 'none', 0)


def cable_bundle(d, n=4, color='#111827', w=3):
    return PATH(d, 'none', '#020617', w * n + 2) + PATH(d, 'none', color, w * n) + PATH(d, 'none', '#4b5563', 1, "stroke-dasharray='2 5'")


def fan_side(x, y, w, h):
    """Case fan seen edge-on (its frame side): x, y top-left; w = thickness, h = size."""
    o = R(x, y, w, h, '#111827', '#020617', 1.2, 3) + R(x + 3, y + 6, w - 6, h - 12, '#1f2937', 'none', 0, 2)
    for i in range(7):
        yy = y + 12 + i * (h - 24) / 6
        o += LN(x + 4, yy + 6, x + w - 4, yy - 6, '#4b5563', 2.2)
    o += R(x + w * 0.3, y + h / 2 - 9, w * 0.4, 18, '#374151', '#020617', 0.8, 2)
    return o + R(x - 1, y, w + 2, 8, '#0b0f17', 'none', 0, 2) + R(x - 1, y + h - 8, w + 2, 8, '#0b0f17', 'none', 0, 2)


def hw_pc_inside(L):
    t = lab3(L)
    title = t('Inside a desktop PC (side panel removed)', 'Por dentro de um PC de mesa (sem a tampa lateral)', 'Dentro de un PC de sobremesa (sin el panel lateral)')
    W, H = 1000, 650
    k = 1.15
    cx0, cy0, cw, ch = 250, 50, 500, 560
    b = R(cx0, cy0, cw, ch, 'url(#gCase)', '#020617', 2.5, 10, "filter='url(#fSh)'") + R(cx0 + 12, cy0 + 12, cw - 24, ch - 24, '#1a1e26', '#0b0f17', 1, 6)
    # rear (left): I/O shield and PCI brackets; front (right): intake fans behind mesh
    b += R(cx0 + 16, cy0 + 116, 14, 110, 'url(#gAlu)', '#475569', 1, 1)
    for i in range(7):
        b += R(cx0 + 14, cy0 + 236 + i * 23, 14, 19, '#9ca3af', '#475569', 0.8, 1)
    b += fan_side(cx0 + 14, cy0 + 16, 22, 94)
    for i in range(3):
        b += fan_side(cx0 + cw - 50, cy0 + 50 + i * 146, 30, 138)
    b += R(cx0 + cw - 18, cy0 + 40, 8, ch - 80, '#0b0f17', 'none', 0, 2)
    # motherboard
    mx, my = cx0 + 32, cy0 + 40
    mw, mh = 244 * k, 305 * k
    b += R(mx, my, mw, mh, 'url(#gPcb)', '#0b0f17', 1.2, 2) + R(mx, my, mw, mh, 'url(#pTrace)', 'none', 0, 2)
    for hx, hy in [(mx + 10, my + 10), (mx + mw - 10, my + 10), (mx + 10, my + mh - 10), (mx + mw - 10, my + mh - 10), (mx + mw * 0.55, my + mh * 0.5)]:
        b += mhole(hx, hy)
    # VRM heatsinks
    b += R(mx + 8, my + 40, 22, 120, 'url(#pFins)', '#475569', 1, 3) + R(mx + 52, my + 8, 110, 20, 'url(#pFinsH)', '#475569', 1, 3)
    # tower cooler over socket: seen from the side as fin stack + fan
    sx, sy = mx + 66, my + 52
    b += R(sx + 22, sy + 96, 52, 16, 'url(#gAlu)', '#475569', 1, 2)
    b += heatpipe(f"M{sx + 34},{sy + 104} L{sx + 34},{sy - 6} Q{sx + 34},{sy - 14} {sx + 42},{sy - 14} L{sx + 46},{sy - 14}", 5)
    b += heatpipe(f"M{sx + 62},{sy + 104} L{sx + 62},{sy - 6} Q{sx + 62},{sy - 14} {sx + 54},{sy - 14} L{sx + 50},{sy - 14}", 5)
    b += R(sx + 14, sy - 10, 68, 106, 'url(#pFinsH)', '#475569', 1.2, 2) + R(sx + 14, sy - 12, 68, 6, 'url(#gAlu)', '#475569', 1, 2)
    b += fan_side(sx - 12, sy - 6, 24, 100)
    # 8-pin EPS
    b += R(mx + 26, my + 6, 22, 12, '#f8fafc', '#475569', 0.8, 1)
    b += cable_bundle(f"M{mx + 37},{my + 6} C{mx + 37},{my - 20} {cx0 + 200},{cy0 + 22} {cx0 + 220},{cy0 + 30}", 2)
    # DIMMs
    for i in range(4):
        dx = mx + 182 + i * 13
        b += dimm_slot(dx, my + 30, 128, 9, '#111827', '#e5e7eb') + R(dx + 1, my + 30, 7, 128, '#334155', '#020617', 0.6, 1) + R(dx + 1, my + 34, 7, 120, '#0f172a', 'none', 0, 0)
    # 24-pin
    b += R(mx + mw - 18, my + 70, 12, 60, '#f8fafc', '#475569', 0.8, 1)
    b += cable_bundle(f"M{mx + mw - 6},{my + 100} C{mx + mw + 30},{my + 100} {mx + mw + 30},{my + 300} {mx + mw + 10},{cy0 + ch - 150}", 4)
    # M.2 slot with heatsink
    b += R(mx + 60, my + 172, 120, 16, 'url(#pFinsH)', '#475569', 1, 2) + screw(mx + 186, my + 180, 2.5)
    # PCIe x16 with GPU (seen from side: long card with shroud and fans hanging below the slot)
    b += pcie_slot(mx + 30, my + 202, 140, True)
    gx, gy = cx0 + 28, my + 212
    b += R(gx, gy, 300, 52, '#1f2937', '#020617', 1.5, 5) + R(gx + 4, gy + 4, 292, 8, '#374151', 'none', 0, 2)
    b += R(gx + 4, gy + 44, 292, 6, 'url(#pFins)', 'none', 0, 1) + PATH(f"M{gx + 40},{gy + 24} L{gx + 120},{gy + 24} L{gx + 132},{gy + 34} L{gx + 260},{gy + 34}", 'none', '#64748b', 2)
    b += R(gx + 6, gy + 14, 6, 26, '#6b7280', 'none', 0, 1)
    b += R(gx + 260, gy - 8, 22, 12, '#111827', '#475569', 0.8, 1)
    b += cable_bundle(f"M{gx + 271},{gy - 8} C{gx + 271},{gy - 30} {gx + 330},{gy - 30} {gx + 340},{cy0 + ch - 150}", 3)
    # lower board: chipset, PCIe x1, CMOS battery, SATA
    b += pcie_slot(mx + 30, my + 300, 40, False)
    b += R(mx + 150, my + 290, 50, 40, 'url(#gAlu)', '#475569', 1, 4)
    b += CIR(mx + 112, my + 314, 11, 'url(#gCoin)', '#475569', 1) + silk(mx + 112, my + 317, 'CR2032', 4.5, 'middle', 0, '#334155')
    for i in range(2):
        b += R(mx + mw - 20, my + 250 + i * 18, 12, 14, '#111827', '#475569', 0.8, 1)
    b += header(mx + 120, my + mh - 18, 5, 2, 4.2)
    # PSU shroud with PSU at the rear, drive cage at the front
    sy2 = cy0 + ch - 140
    b += R(cx0 + 14, sy2, cw - 150, 126, '#20252e', '#0b0f17', 1.2, 4)
    b += R(cx0 + 28, sy2 + 22, 180, 92, 'url(#gCase)', '#020617', 1.2, 4) + R(cx0 + 40, sy2 + 34, 140, 6, '#475569', 'none', 0, 2) + silk(cx0 + 118, sy2 + 76, '750W 80+ GOLD', 8, 'middle', 0, '#cbd5e1')
    b += CIR(cx0 + 300, sy2 + 22, 9, '#0b0f17', '#475569', 1) + CIR(cx0 + 220, my + 24, 9, '#0b0f17', '#475569', 1)
    # drive cage
    dx0 = cx0 + cw - 136
    b += R(dx0, sy2 - 70, 110, 196, '#9ca3af', '#4b5563', 1.2, 3)
    b += R(dx0 + 8, sy2 - 60, 94, 120, 'url(#gAlu)', '#475569', 1, 4) + CIR(dx0 + 55, sy2 - 4, 30, '#cbd5e1', '#64748b', 1) + CIR(dx0 + 55, sy2 - 4, 6, '#64748b', 'none', 0)
    b += R(dx0 + 10, sy2 + 70, 90, 46, '#1f2937', '#020617', 1, 3) + R(dx0 + 20, sy2 + 80, 50, 10, '#e5e7eb', 'none', 0, 1)
    b += PATH(f"M{mx + mw - 14},{my + 264} C{mx + mw + 60},{my + 264} {dx0 - 20},{sy2 - 30} {dx0 + 8},{sy2 - 30}", 'none', '#dc2626', 3)
    left = [(t('Rear exhaust fan (seen edge-on)', 'Ventoinha traseira de exaustão (vista de lado)', 'Ventilador trasero de extracción (visto de canto)'), cx0 + 25, cy0 + 60),
            (t('Rear I/O ports (USB, network, audio, video)', 'Portas traseiras (USB, rede, áudio, vídeo)', 'Puertos traseros (USB, red, audio, vídeo)'), cx0 + 23, cy0 + 170),
            (t('CPU under its tower cooler: heat pipes carry heat up into the fin stack; the fan blows across it toward the rear', 'CPU sob o cooler torre: os heat pipes levam o calor às aletas; a ventoinha sopra para trás', 'CPU bajo su disipador torre: los heat pipes llevan el calor a las aletas; el ventilador sopla hacia atrás'), sx + 48, sy + 40),
            (t('M.2 NVMe SSD under its heatsink', 'SSD M.2 NVMe sob o dissipador', 'SSD M.2 NVMe bajo su disipador'), mx + 120, my + 180),
            (t('Graphics card in the PCIe x16 slot (fans face down), with its power cable', 'Placa de vídeo no slot PCIe x16 (ventoinhas para baixo), com seu cabo de energia', 'Tarjeta gráfica en la ranura PCIe x16 (ventiladores hacia abajo), con su cable'), gx + 150, gy + 26),
            (t('CMOS battery (CR2032)', 'Bateria do CMOS (CR2032)', 'Pila del CMOS (CR2032)'), mx + 112, my + 314),
            (t('Power supply (PSU) under the shroud', 'Fonte (PSU) sob a cobertura', 'Fuente (PSU) bajo la cubierta'), cx0 + 118, sy2 + 60)]
    right = [(t('8-pin CPU power (EPS)', 'Energia da CPU de 8 pinos (EPS)', 'Alimentación de CPU de 8 pines (EPS)'), mx + 37, my + 12),
             (t('RAM in four DIMM slots', 'RAM em quatro slots DIMM', 'RAM en cuatro ranuras DIMM'), mx + 201, my + 90),
             (t('24-pin ATX power connector', 'Conector de energia ATX de 24 pinos', 'Conector de alimentación ATX de 24 pines'), mx + mw - 12, my + 100),
             (t('Front intake fans (seen edge-on)', 'Ventoinhas frontais de entrada (vistas de lado)', 'Ventiladores frontales de entrada (vistos de canto)'), cx0 + cw - 35, cy0 + 120),
             (t('Chipset under a heatsink, SATA ports at the board edge', 'Chipset sob dissipador, portas SATA na borda da placa', 'Chipset bajo disipador, puertos SATA en el borde de la placa'), mx + 175, my + 310),
             (t('3.5" hard disk drive', 'Disco rígido de 3,5"', 'Disco duro de 3,5"'), dx0 + 55, sy2 - 4),
             (t('2.5" SATA SSD', 'SSD SATA de 2,5"', 'SSD SATA de 2,5"'), dx0 + 55, sy2 + 92)]
    b = leader_list(b, left, 'left', 222, 70, 84, 1, 24)
    b = leader_list(b, right, 'right', 778, 70, 84, 8, 22)
    note = t('Always unplug the power cable and touch bare metal (or wear an ESD strap) before touching parts. Air flows in at the front and out at the back and top.', 'Sempre desligue o cabo de energia e toque em metal sem pintura (ou use pulseira antiestática) antes de mexer nas peças. O ar entra pela frente e sai por trás e por cima.', 'Desenchufe siempre el cable y toque metal sin pintar (o use pulsera antiestática) antes de tocar las piezas. El aire entra por delante y sale por detrás y por arriba.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-pc-inside': hw_pc_inside})


def lc_conn(x, y, housing='#1d4ed8', dark='#1e3a8a', boot='#facc15'):
    """LC connector side view, ferrule pointing left; (x, y) = ferrule tip center."""
    o = R(x, y - 3, 16, 6, '#f8fafc', '#94a3b8', 0.8, 1.5)
    o += R(x + 16, y - 9, 34, 18, housing, dark, 1.2, 2)
    o += PATH(f"M{x + 22},{y - 9} L{x + 56},{y - 20} L{x + 60},{y - 16} L{x + 40},{y - 9}", housing, dark, 1.2)
    o += R(x + 50, y - 8, 30, 16, housing, dark, 1.2, 3) + PATH(f"M{x + 80},{y - 7} L{x + 120},{y - 4} L{x + 120},{y + 4} L{x + 80},{y + 7} Z", boot, '#a16207', 1.2)
    return o


def sc_conn(x, y, housing='#16a34a', dark='#14532d', boot='#facc15'):
    o = R(x, y - 4, 18, 8, '#f8fafc', '#94a3b8', 0.8, 2)
    o += R(x + 18, y - 16, 56, 32, housing, dark, 1.4, 3) + R(x + 24, y - 12, 44, 4, '#ffffff', 'none', 0, 1, "opacity='0.35'")
    for i in range(5):
        o += LN(x + 44 + i * 6, y - 15, x + 44 + i * 6, y + 15, dark, 1)
    o += PATH(f"M{x + 74},{y - 10} L{x + 140},{y - 5} L{x + 140},{y + 5} L{x + 74},{y + 10} Z", boot, '#a16207', 1.2)
    return o


def hw_fiber(L):
    t = lab3(L)
    title = t('Fiber optic cable, connectors and transceivers', 'Fibra óptica: cabo, conectores e transceptores', 'Fibra óptica: cable, conectores y transceptores')
    W, H = 1000, 720
    b = ''
    # stripped cable, layer by layer
    y0 = 110
    b += text(250, 66, t('A fiber patch cord, stripped', 'Um cordão de fibra, decapado', 'Un latiguillo de fibra, pelado'), 13, 800, INK)
    b += R(40, y0 - 14, 200, 28, '#facc15', '#a16207', 1.4, 12) + R(46, y0 - 10, 188, 5, '#fde68a', 'none', 0, 2)
    for i in range(14):
        b += PATH(f"M{240},{y0 - 9 + i * 1.3} C{270},{y0 - 16 + i * 2.4} {300},{y0 - 2 + i * 0.6} {330},{y0 - 8 + i * 1.2}", 'none', '#e9d5a1', 1.1)
    b += R(240, y0 - 5, 170, 10, '#f8fafc', '#94a3b8', 1, 5)
    b += R(410, y0 - 2.5, 50, 5, '#e0f2fe', '#7dd3fc', 0.8, 2) + LN(460, y0, 490, y0, '#38bdf8', 1.4)
    b += silk(80, y0 + 34, '3.0 mm', 8, 'middle', 0, '#475569') + silk(325, y0 + 26, '900 µm', 8, 'middle', 0, '#475569') + silk(450, y0 + 18, '250 / 125 µm', 7, 'middle', 0, '#475569')
    b = nums(b, [(120, y0 - 28), (290, y0 - 26), (360, y0 - 20), (440, y0 - 18)])
    # cross-section
    cx, cy = 140, 270
    for r, c in [(80, '#facc15'), (64, '#efe2b8'), (44, '#f8fafc'), (26, '#e0f2fe'), (6, '#38bdf8')]:
        b += CIR(cx, cy, r, c, '#475569', 1.2)
    for i in range(36):
        import math
        a = math.radians(i * 10)
        b += CIR(cx + 54 * math.cos(a), cy + 54 * math.sin(a), 1.4, '#c8a95a', 'none', 0)
    b += silk(cx, cy + 100, t('cross-section (not to scale)', 'corte transversal (fora de escala)', 'sección (no a escala)'), 8, 'middle', 0, '#64748b')
    pts = [(cx, cy), (cx + 18, cy - 12), (cx + 34, cy + 22), (cx + 54, cy), (cx + 72, cy + 26)]
    b = leader_list(b, [(t('Core: the light travels here (9 µm single-mode, 50 µm multimode)', 'Núcleo: a luz viaja aqui (9 µm monomodo, 50 µm multimodo)', 'Núcleo: la luz viaja aquí (9 µm monomodo, 50 µm multimodo)'), *pts[0]),
                        (t('Cladding (125 µm): reflects the light back into the core', 'Casca (125 µm): reflete a luz de volta ao núcleo', 'Revestimiento (125 µm): refleja la luz hacia el núcleo'), *pts[1]),
                        (t('Tight buffer (900 µm)', 'Buffer apertado (900 µm)', 'Buffer ajustado (900 µm)'), *pts[2]),
                        (t('Aramid yarn: takes the pulling strain', 'Fios de aramida: suportam a tração', 'Hilos de aramida: soportan la tracción'), *pts[3]),
                        (t('Jacket: yellow = single-mode; aqua, orange or violet = multimode', 'Capa: amarela = monomodo; água, laranja ou violeta = multimodo', 'Cubierta: amarilla = monomodo; aguamarina, naranja o violeta = multimodo'), *pts[4])], 'right', 260, 210, 30, 5, 44, 10.5)
    # connectors
    b += text(780, 66, t('Connectors (side view)', 'Conectores (vista lateral)', 'Conectores (vista lateral)'), 13, 800, INK)
    b += lc_conn(640, 110) + lc_conn(640, 136)
    b += R(668, 98, 14, 50, '#1d4ed8', '#1e3a8a', 1, 2)
    b += text(700, 172, t('LC duplex (single-mode, UPC): 1.25 mm ferrule, latch on top; used on SFPs and switches', 'LC duplex (monomodo, UPC): ferrolho de 1,25 mm, trava em cima; usado em SFPs e switches', 'LC dúplex (monomodo, UPC): férula de 1,25 mm, pestaña arriba; se usa en SFP y switches'), 10.5, 700, INK, wrapn=48)
    b += sc_conn(640, 236) + text(720, 278, t('SC/APC: 2.5 mm ferrule, square push-pull body; green = angled polish (APC), blue = flat (UPC). Common on Brazilian FTTH drops and ONTs.', 'SC/APC: ferrolho de 2,5 mm, corpo quadrado de encaixe; verde = polimento angular (APC), azul = plano (UPC). Comum nas instalações FTTH e ONTs no Brasil.', 'SC/APC: férula de 2,5 mm, cuerpo cuadrado de presión; verde = pulido angular (APC), azul = plano (UPC). Común en instalaciones FTTH y ONT.'), 10.5, 700, INK, wrapn=50)
    b += lc_conn(640, 350, '#06b6d4', '#155e75', '#06b6d4') + text(720, 388, t('Aqua LC: multimode (OM3/OM4)', 'LC água: multimodo (OM3/OM4)', 'LC aguamarina: multimodo (OM3/OM4)'), 10.5, 700, INK)
    # SFP+ module, top view
    fx, fy = 80, 470
    b += text(fx + 220, fy - 18, t('SFP+ transceiver (top view)', 'Transceptor SFP+ (vista de cima)', 'Transceptor SFP+ (vista superior)'), 13, 800, INK)
    b += R(fx - 22, fy + 18, 24, 44, 'url(#gPcbG)', '#052e16', 1, 1)
    for i in range(8):
        b += R(fx - 20, fy + 21 + i * 5, 14, 3, 'url(#gGold)', 'none', 0, 0)
    b += R(fx, fy, 300, 80, 'url(#gAlu)', '#475569', 1.6, 4, "filter='url(#fSh)'") + R(fx + 30, fy + 14, 170, 52, '#f8fafc', '#94a3b8', 1, 2)
    b += f"<text x='{fx + 40}' y='{fy + 34}' font-size='11' font-weight='700' fill='#0f172a' font-family='DejaVu Sans Mono, monospace'>10GBASE-LR  SFP+</text>"
    b += f"<text x='{fx + 40}' y='{fy + 50}' font-size='9' fill='#334155' font-family='DejaVu Sans Mono, monospace'>1310 nm  10 km  SMF  LC</text>"
    b += R(fx + 300, fy + 6, 54, 68, '#111827', '#020617', 1.4, 3) + R(fx + 310, fy + 14, 34, 22, '#0b0f17', '#475569', 1, 2) + R(fx + 310, fy + 44, 34, 22, '#0b0f17', '#475569', 1, 2)
    b += CIR(fx + 327, fy + 25, 3, '#f8fafc', 'none', 0) + CIR(fx + 327, fy + 55, 3, '#f8fafc', 'none', 0) + silk(fx + 352, fy + 28, 'TX', 7, 'start', 0, '#e5e7eb') + silk(fx + 352, fy + 58, 'RX', 7, 'start', 0, '#e5e7eb')
    b += PATH(f"M{fx + 300},{fy - 2} L{fx + 380},{fy - 2} Q{fx + 392},{fy - 2} {fx + 392},{fy + 10} L{fx + 392},{fy + 70} Q{fx + 392},{fy + 82} {fx + 380},{fy + 82} L{fx + 300},{fy + 82}", 'none', '#2563eb', 5)
    b = nums(b, [(fx - 30, fy + 8), (fx + 115, fy + 6), (fx + 368, fy + 2), (fx + 408, fy + 40)], 10)
    b += legend([t('Edge connector: slides into the switch\'s SFP cage', 'Conector de borda: encaixa na gaiola SFP do switch', 'Conector de borde: entra en la jaula SFP del switch'),
                 t('Label: speed, standard, wavelength, reach', 'Etiqueta: velocidade, padrão, comprimento de onda, alcance', 'Etiqueta: velocidad, estándar, longitud de onda, alcance'),
                 t('Bail latch: pull it to remove the module (color often shows the type)', 'Alavanca: puxe para retirar o módulo (a cor costuma indicar o tipo)', 'Palanca: tire de ella para sacar el módulo (el color suele indicar el tipo)'),
                 t('Duplex LC port: TX on one fiber, RX on the other; cross them end to end', 'Porta LC duplex: TX numa fibra, RX na outra; cruze de ponta a ponta', 'Puerto LC dúplex: TX en una fibra, RX en la otra; crúcelos de extremo a extremo')], 520, 470, colw=460, rows=4, size=10.5, wrapn=74, start=10)
    b += legend([t('Jacket', 'Capa', 'Cubierta'), t('Aramid yarn', 'Aramida', 'Aramida'), t('900 µm buffer', 'Buffer de 900 µm', 'Buffer de 900 µm'), t('Glass fiber (coated)', 'Fibra de vidro (revestida)', 'Fibra de vidrio (recubierta)')], 520, 600, colw=230, rows=2, size=10.5, wrapn=30)
    note = t('Dust is the most common cause of fiber problems: clean and inspect every connector before mating it. Never look into a fiber end.', 'A poeira é a causa mais comum de problemas na fibra: limpe e inspecione cada conector antes de encaixar. Nunca olhe dentro de uma ponta de fibra.', 'El polvo es la causa más común de problemas en la fibra: limpie e inspeccione cada conector antes de conectarlo. Nunca mire el extremo de una fibra.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-fiber': hw_fiber})


def ear_screws(x0, x1, y, h):
    """Rack ears: one screw at each side of a 1U/2U device."""
    o = ''
    for x in (x0, x1):
        o += screw(x, y + h / 2, 4)
    return o


def hw_rack(L):
    t = lab3(L)
    title = t('A 19-inch network rack (12U), front view to scale', 'Um rack de rede de 19 polegadas (12U), vista frontal em escala', 'Un rack de red de 19 pulgadas (12U), vista frontal a escala')
    W, H = 1000, 660
    U = 44.45
    rx, ry = 259, 70            # left edge of the 19" (482.6 mm) mounting width, k = 1 px/mm
    rw = 482.6
    b = ''
    # frame and rails
    b += R(rx - 30, ry - 24, rw + 60, 12 * U + 48, '#1f2937', '#020617', 2, 6, "filter='url(#fSh)'")
    b += R(rx - 22, ry, rw + 44, 12 * U, '#0b0f17', 'none', 0, 0)
    for side in (rx - 20, rx + rw + 4):
        b += R(side, ry, 16, 12 * U, '#4b5563', '#1f2937', 1, 1)
        for u in range(12):
            for k in (6.35, 22.225, 38.1):
                b += R(side + 4.5, ry + u * U + k - 4.75, 7, 7, '#0b0f17', 'none', 0, 0.5)
            b += LN(side, ry + (u + 1) * U, side + 16, ry + (u + 1) * U, '#6b7280', 0.6)
    for u in range(12):
        b += silk(rx - 24, ry + u * U + U / 2 + 3, str(12 - u), 7, 'end', 0, '#9ca3af')
    def dev(u, n, fill='#1f2937'):
        y = ry + u * U
        return y, R(rx, y + 1, rw, n * U - 2, fill, '#020617', 1.2, 2) + ear_screws(rx + 7, rx + rw - 7, y, n * U)
    # U12: patch panel
    y, s = dev(0, 1, '#111827'); b += s
    for i in range(24):
        gx = rx + 34 + i * 17.6 + (i // 6) * 4
        b += R(gx, y + 14, 14, 13, '#0b0f17', '#4b5563', 0.6, 1) + R(gx + 4, y + 24, 6, 3, '#2a3140', 'none', 0, 0) + silk(gx + 7, y + 10, str(i + 1), 5, 'middle', 0, '#cbd5e1')
        b += R(gx, y + 30, 14, 8, '#f8fafc', 'none', 0, 1)
    # U11: horizontal cable manager with D-rings
    y, s = dev(1, 1, '#111827'); b += s
    for i in range(5):
        b += R(rx + 40 + i * 98, y + 6, 22, 32, 'none', '#4b5563', 3, 6)
    # U10: switch
    y, s = dev(2, 1, '#1f2937'); b += s
    for i in range(24):
        gx = rx + 30 + (i // 2) * 27 + (i // 12) * 8
        gy = y + (6 if i % 2 == 0 else 23)
        b += R(gx, gy, 18, 15, '#0b0f17', '#64748b', 0.6, 1) + CIR(gx + 3, gy + 13, 1.2, '#22c55e', 'none', 0)
    for i in range(4):
        b += R(rx + 372 + i * 20, y + 12, 16, 20, '#9ca3af', '#475569', 0.8, 1) + R(rx + 375 + i * 20, y + 16, 10, 12, '#0b0f17', 'none', 0, 0)
    b += R(rx + 455, y + 14, 14, 12, '#2563eb', '#1e3a8a', 0.8, 1)
    # U9: cable manager (brush)
    y, s = dev(3, 1, '#111827'); b += s
    b += R(rx + 30, y + 16, rw - 60, 12, '#0b0f17', '#374151', 0.8, 2)
    for i in range(90):
        b += LN(rx + 32 + i * 4.7, y + 17, rx + 34 + i * 4.7, y + 27, '#374151', 0.8)
    # patch cables panel -> switch
    cols = ['#2563eb', '#2563eb', '#facc15', '#2563eb', '#dc2626', '#16a34a', '#2563eb', '#2563eb']
    for i, c in enumerate(cols):
        x1 = rx + 41 + i * 17.6 + (i // 6) * 4
        x2 = rx + 39 + (i // 2) * 27 + (0 if i < 12 else 8)
        y2 = ry + 2 * U + (6 if i % 2 == 0 else 23) + 2
        d = f"M{x1},{ry + 26} C{x1},{ry + U + 30} {x2 + 4},{ry + U + 6} {x2},{y2}"
        b += PATH(d, 'none', '#0f172a', 5) + PATH(d, 'none', c, 3.6)
    # U8: blank panel
    y, s = dev(4, 1, '#111827'); b += s + silk(rx + rw / 2, y + 26, t('blank panel (keeps airflow front to back)', 'tampa cega (mantém o fluxo de ar)', 'panel ciego (mantiene el flujo de aire)'), 7, 'middle', 0, '#6b7280')
    # U7-U6: 2U server
    y, s = dev(5, 2, '#262c37'); b += s
    for i in range(8):
        b += R(rx + 30 + i * 40, y + 10, 36, 68, '#374151', '#0b0f17', 0.8, 2) + R(rx + 34 + i * 40, y + 60, 28, 12, '#1f2937', 'none', 0, 1) + CIR(rx + 36 + i * 40, y + 16, 1.6, '#22c55e', 'none', 0)
    b += CIR(rx + 380, y + 30, 8, '#0b0f17', '#9ca3af', 1.2) + CIR(rx + 410, y + 30, 5, '#1d4ed8', '#93c5fd', 1) + R(rx + 360, y + 56, 90, 22, 'url(#pGrille)', '#0b0f17', 0.6, 2)
    # U5: blank; U4: PDU
    y, s = dev(7, 1, '#111827'); b += s
    y, s = dev(8, 1, '#111827'); b += s
    for i in range(8):
        b += R(rx + 40 + i * 46, y + 6, 32, 32, '#1f2937', '#4b5563', 0.8, 4) + CIR(rx + 50 + i * 46, y + 26, 2.6, '#0b0f17', 'none', 0) + CIR(rx + 62 + i * 46, y + 26, 2.6, '#0b0f17', 'none', 0) + CIR(rx + 56 + i * 46, y + 16, 2.6, '#0b0f17', 'none', 0)
    b += R(rx + 420, y + 12, 22, 20, '#dc2626', '#7f1d1d', 0.8, 2)
    # U3-U1: 2U UPS + 1U spare... use U2-U1 for UPS, U3 blank
    y, s = dev(9, 1, '#111827'); b += s
    y, s = dev(10, 2, 'url(#gCase)'); b += s
    b += R(rx + 40, y + 22, 90, 44, '#0b1220', '#334155', 1, 3) + f"<text x='{rx + 85}' y='{y + 50}' font-size='13' font-weight='700' fill='#4ade80' text-anchor='middle' font-family='DejaVu Sans Mono, monospace'>100%</text>"
    b += CIR(rx + 170, y + 44, 12, '#374151', '#9ca3af', 1.5)
    for i in range(14):
        b += R(rx + 220 + i * 16, y + 18, 8, 52, '#1a1e26', 'none', 0, 2)
    right = [(t('Patch panel (1U): building cables are punched down on the back; numbered ports on the front', 'Patch panel (1U): os cabos do prédio são inseridos atrás; portas numeradas na frente', 'Panel de parcheo (1U): los cables del edificio se insertan detrás; puertos numerados delante'), rx + 300, ry + 20),
             (t('Patch cables: short cords from panel to switch, colored by use', 'Patch cords: cabos curtos do painel ao switch, com cor por uso', 'Latiguillos: cables cortos del panel al switch, con color por uso'), rx + 110, ry + U + 22),
             (t('Switch: 24 ports with link lights, 4 SFP+ uplinks, console port', 'Switch: 24 portas com luzes de link, 4 uplinks SFP+, porta de console', 'Switch: 24 puertos con luces de enlace, 4 enlaces SFP+, puerto de consola'), rx + 400, ry + 2 * U + 22),
             (t('Cable managers (D-rings and brush strip) keep the cords tidy', 'Organizadores de cabos (argolas e escova) arrumam os cabos', 'Organizadores (anillas y cepillo) ordenan los cables'), rx + 250, ry + 3 * U + 22),
             (t('Server (2U): hot-swap drive bays at the front', 'Servidor (2U): baias hot-swap na frente', 'Servidor (2U): bahías hot-swap delante'), rx + 200, ry + 6 * U),
             (t('PDU (1U): power outlets for the rack, with a breaker', 'PDU (1U): tomadas de energia do rack, com disjuntor', 'PDU (1U): tomas de energía del rack, con disyuntor'), rx + 300, ry + 8 * U + 22),
             (t('UPS (2U) at the bottom: it is the heaviest item', 'Nobreak (2U) embaixo: é o item mais pesado', 'SAI (2U) abajo: es el equipo más pesado'), rx + 170, ry + 11 * U)]
    b = leader_list(b, right, 'right', 790, 90, 74, 1, 22, 10.5)
    left = [(t('Rail with square holes: 3 per U, for cage nuts', 'Trilho com furos quadrados: 3 por U, para porcas-gaiola', 'Riel con agujeros cuadrados: 3 por U, para tuercas enjauladas'), rx - 12, ry + 4 * U + 22.2),
            (t('1U = 1.75 in (44.45 mm); mounting width 19 in (482.6 mm)', '1U = 1,75 pol (44,45 mm); largura de montagem 19 pol (482,6 mm)', '1U = 1,75 pulg (44,45 mm); ancho de montaje 19 pulg (482,6 mm)'), rx - 26, ry + 7.5 * U),
            (t('Blank panels fill empty spaces', 'Tampas cegas fecham os espaços vazios', 'Paneles ciegos cubren los huecos'), rx + 40, ry + 4.5 * U)]
    b = leader_list(b, left, 'left', 210, 260, 110, 8, 18, 10.5)
    note = t('Label both ends of every cable and keep a port map ("panel 12 = room 204, desk 3"). Heavy items go at the bottom.', 'Etiquete as duas pontas de cada cabo e mantenha um mapa de portas ("painel 12 = sala 204, mesa 3"). Itens pesados vão embaixo.', 'Etiquete ambos extremos de cada cable y mantenga un mapa de puertos ("panel 12 = sala 204, puesto 3"). Lo pesado va abajo.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-rack': hw_rack})


def hw_tools(L):
    t = lab3(L)
    title = t('A network technician\'s tool kit', 'O kit de ferramentas do técnico de redes', 'El kit de herramientas del técnico de redes')
    W, H = 1000, 800
    b = ''
    cells = []
    # 1 crimper (ratchet, side view)
    def crimper(x, y):
        o = PATH(f"M{x + 10},{y + 40} L{x + 120},{y + 20} L{x + 128},{y + 34} L{x + 20},{y + 60} Z", 'url(#gAluDark)', '#020617', 1.4)
        o += PATH(f"M{x + 120},{y + 20} L{x + 250},{y - 10} Q{x + 262},{y - 12} {x + 262},{y} L{x + 262},{y + 10} L{x + 128},{y + 34} Z", '#dc2626', '#7f1d1d', 1.4)
        o += PATH(f"M{x + 20},{y + 60} L{x + 128},{y + 40} L{x + 250},{y + 74} Q{x + 262},{y + 78} {x + 258},{y + 88} L{x + 250},{y + 94} L{x + 116},{y + 60} Z", '#1f2937', '#020617', 1.4)
        o += R(x + 30, y + 30, 26, 18, '#9ca3af', '#475569', 1, 2, f"transform='rotate(-12 {x + 43} {y + 39})'") + R(x + 62, y + 24, 20, 16, '#9ca3af', '#475569', 1, 2, f"transform='rotate(-12 {x + 72} {y + 32})'")
        o += CIR(x + 124, y + 37, 9, 'url(#gAlu)', '#334155', 1.2) + CIR(x + 124, y + 37, 3, '#334155', 'none', 0)
        o += silk(x + 43, y + 26, '8P', 7, 'middle', 0, '#111827') + silk(x + 72, y + 20, '6P', 7, 'middle', 0, '#111827')
        return o
    def punch(x, y):
        o = PATH(f"M{x},{y + 46} Q{x},{y + 30} {x + 14},{y + 30} L{x + 170},{y + 34} L{x + 170},{y + 62} L{x + 14},{y + 66} Q{x},{y + 66} {x},{y + 52} Z", '#f59e0b', '#92400e', 1.6)
        for i in range(9):
            o += LN(x + 22 + i * 15, y + 33, x + 22 + i * 15, y + 63, '#b45309', 2)
        o += R(x + 170, y + 36, 26, 24, '#1f2937', '#020617', 1.2, 2) + R(x + 196, y + 41, 50, 14, 'url(#gAlu)', '#475569', 1, 1)
        o += PATH(f"M{x + 246},{y + 41} L{x + 268},{y + 43} L{x + 268},{y + 48} L{x + 252},{y + 48} L{x + 252},{y + 55} L{x + 246},{y + 55} Z", 'url(#gAlu)', '#334155', 1)
        return o
    def tester(x, y):
        o = R(x, y, 120, 92, '#facc15', '#a16207', 1.6, 12) + R(x + 12, y + 10, 96, 30, '#0b1220', '#334155', 1, 3)
        o += f"<text x='{x + 60}' y='{y + 30}' font-size='9' font-weight='700' fill='#4ade80' text-anchor='middle' font-family='DejaVu Sans Mono, monospace'>1 2 3 4 5 6 7 8 G</text>"
        for i in range(9):
            o += CIR(x + 18 + i * 10.5, y + 52, 3.4, '#22c55e' if i < 8 else '#e5e7eb', '#14532d', 0.6)
        o += R(x + 36, y + 66, 48, 16, '#1f2937', '#020617', 1, 4)
        o += R(x + 140, y + 30, 64, 62, '#facc15', '#a16207', 1.6, 10)
        for i in range(8):
            o += CIR(x + 150 + i * 6.3, y + 44, 2.2, '#22c55e', '#14532d', 0.4)
        o += rj45_jack(x + 158, y + 58, 28, 22, True, False)
        o += rj45_jack(x + 46, y + 92 - 2, 28, 0.1, False, False) if False else ''
        o += PATH(f"M{x + 60},{y + 92} C{x + 60},{y + 130} {x + 172},{y + 130} {x + 172},{y + 92}", 'none', '#2563eb', 4)
        return o
    def toner(x, y):
        o = R(x, y, 72, 90, '#dc2626', '#7f1d1d', 1.6, 10) + R(x + 12, y + 12, 48, 18, '#7f1d1d', 'none', 0, 3) + CIR(x + 36, y + 56, 10, '#1f2937', '#020617', 1)
        o += PATH(f"M{x + 20},{y + 90} C{x + 20},{y + 120} {x + 4},{y + 120} {x + 2},{y + 136}", 'none', '#111827', 2.4) + PATH(f"M{x + 52},{y + 90} C{x + 52},{y + 120} {x + 66},{y + 120} {x + 70},{y + 136}", 'none', '#dc2626', 2.4)
        o += R(x - 6, y + 134, 14, 20, '#111827', '#020617', 1, 2) + R(x + 62, y + 134, 14, 20, '#dc2626', '#7f1d1d', 1, 2)
        # probe wand
        o += PATH(f"M{x + 130},{y + 150} L{x + 200},{y + 20} L{x + 222},{y + 30} L{x + 156},{y + 160} Z", '#facc15', '#a16207', 1.6)
        o += PATH(f"M{x + 200},{y + 20} L{x + 214},{y - 8} L{x + 222},{y - 4} L{x + 216},{y + 26}", '#111827', '#020617', 1.2)
        o += CIR(x + 168, y + 110, 6, '#1f2937', '#020617', 1) + R(x + 176, y + 66, 18, 8, '#111827', 'none', 0, 1, f"transform='rotate(62 {x + 185} {y + 70})'")
        for r in (10, 18, 26):
            o += PATH(f"M{x + 220 + r * 0.6},{y - 14 - r * 0.5} a{r},{r} 0 0,1 {r * 0.5},{r * 0.9}", 'none', '#dc2626', 1.5)
        return o
    def stripper(x, y):
        o = PATH(f"M{x},{y + 20} Q{x},{y} {x + 20},{y} L{x + 120},{y} Q{x + 140},{y} {x + 140},{y + 20} L{x + 140},{y + 60} Q{x + 140},{y + 80} {x + 120},{y + 80} L{x + 20},{y + 80} Q{x},{y + 80} {x},{y + 60} Z", '#2563eb', '#1e3a8a', 1.6)
        o += CIR(x + 40, y + 40, 22, '#e5e7eb', '#475569', 1.2) + CIR(x + 40, y + 40, 12, '#ffffff', '#475569', 1) + R(x + 36, y + 18, 8, 12, 'url(#gAlu)', '#334155', 0.8, 1)
        o += R(x + 80, y + 18, 46, 44, '#1e40af', '#172554', 1, 4) + R(x + 90, y + 34, 26, 12, '#0b0f17', 'none', 0, 2)
        o += silk(x + 70, y + 94, 'UTP / COAX', 8, 'middle', 0, '#334155')
        return o
    def loopback(x, y):
        o = R(x, y, 46, 30, '#e0f2fe', '#94a3b8', 1.4, 3) + R(x + 46, y + 4, 34, 22, '#dc2626', '#7f1d1d', 1.4, 5)
        o += PATH(f"M{x + 80},{y + 10} C{x + 104},{y - 6} {x + 104},{y + 36} {x + 80},{y + 20}", 'none', '#7f1d1d', 4)
        for i in range(8):
            o += LN(x + 4, y + 4 + i * 3, x + 40, y + 4 + i * 3, '#facc15' if i in (0, 1, 2, 5) else '#e0f2fe', 1)
        return o
    def vfl(x, y):
        o = R(x, y, 180, 30, '#e5e7eb', '#64748b', 1.4, 14) + R(x + 120, y + 4, 34, 22, '#dc2626', '#7f1d1d', 1, 4) + R(x + 180, y + 8, 22, 14, 'url(#gAlu)', '#475569', 1, 2) + CIR(x + 30, y + 15, 6, '#1f2937', 'none', 0)
        o += PATH(f"M{x + 204},{y + 15} L{x + 270},{y - 4} M{x + 204},{y + 15} L{x + 270},{y + 15} M{x + 204},{y + 15} L{x + 270},{y + 34}", 'none', '#ef4444', 1.5, "stroke-dasharray='5 4'")
        o += silk(x + 137, y + 18, '650nm', 6.5, 'middle', 0, '#ffffff')
        o += R(x + 20, y + 60, 150, 26, '#06b6d4', '#155e75', 1.4, 12) + R(x + 170, y + 66, 26, 14, '#e5e7eb', '#64748b', 1, 3) + silk(x + 95, y + 77, t('CLICK', 'CLIQUE', 'CLIC'), 8, 'middle', 0, '#ffffff')
        return o
    items = [(crimper, 40, 120, t('Crimping tool (ratchet)', 'Alicate de crimpagem (catraca)', 'Crimpadora (de trinquete)'), t('Dies for 8P (RJ45) and 6P (RJ11) plugs, a cutter and a stripping blade', 'Matrizes para plugues 8P (RJ45) e 6P (RJ11), corte e decapagem', 'Matrices para conectores 8P (RJ45) y 6P (RJ11), corte y pelado')),
             (punch, 360, 110, t('Punch-down tool (impact)', 'Ferramenta de inserção (impacto)', 'Herramienta de inserción (impacto)'), t('Seats wires in jacks, patch panels and 110/66 blocks, and trims them', 'Assenta os fios em tomadas, patch panels e blocos 110/66 e corta a sobra', 'Asienta los cables en tomas, paneles y bloques 110/66 y corta el sobrante')),
             (tester, 700, 100, t('Cable tester: main unit and remote', 'Testador de cabos: unidade principal e remota', 'Comprobador de cables: unidad principal y remota'), t('Lights 1 to 8 in order on both units = wired correctly', 'Luzes 1 a 8 em ordem nas duas unidades = ligação correta', 'Luces 1 a 8 en orden en ambas unidades = cableado correcto')),
             (toner, 60, 330, t('Tone generator and probe', 'Gerador de tom e sonda', 'Generador de tono y sonda'), t('Clip the tone on one end; the probe beeps near the right cable', 'Prenda o gerador numa ponta; a sonda apita perto do cabo certo', 'Conecte el tono en un extremo; la sonda pita cerca del cable correcto')),
             (stripper, 420, 350, t('Cable stripper', 'Decapador de cabos', 'Pelacables'), t('Rotate it once to cut the jacket without nicking the wires', 'Gire uma vez para cortar a capa sem ferir os fios', 'Gírelo una vez para cortar la cubierta sin dañar los cables')),
             (loopback, 740, 380, t('Loopback plug', 'Plugue de loopback', 'Conector de loopback'), t('Sends a port\'s output back to its input to test the port alone', 'Devolve a saída da porta para a entrada, para testar só a porta', 'Devuelve la salida del puerto a su entrada para probar solo el puerto')),
             (vfl, 60, 590, t('Visual fault locator and fiber cleaner', 'Localizador visual de falhas e limpador de fibra', 'Localizador visual de fallos y limpiador de fibra'), t('Red laser light leaks out at breaks and tight bends; the click cleaner wipes ferrule ends', 'A luz laser vermelha escapa em quebras e curvas fechadas; o limpador de clique limpa os ferrolhos', 'La luz láser roja escapa en roturas y curvas cerradas; el limpiador de clic limpia las férulas'))]
    for fn, x, y, name, desc in items:
        if fn is loopback:
            b += f"<g transform='translate({x - 30},{y - 10}) scale(1.9)'>" + fn(0, 0) + '</g>'
        else:
            b += fn(x, y)
    pos = [(170, 250), (500, 250), (820, 250), (170, 530), (500, 530), (820, 530), (180, 720)]
    for (fn, x, y, name, desc), (px, py) in zip(items, pos):
        b += text(px, py, name, 13, 800, INK) + text(px, py + 18, desc, 10.5, 600, MUTED, wrapn=44)
    b += R(560, 600, 400, 110, '#f1f5f9', '#cbd5e1', 1, 10)
    b += text(760, 630, t('Also in the bag', 'Também na bolsa', 'También en la bolsa'), 12.5, 800, INK)
    b += text(760, 654, t('Multimeter, label maker, flashlight, cable ties and Velcro, spare plugs, and a laptop with a USB-to-serial console cable.', 'Multímetro, rotuladora, lanterna, abraçadeiras e velcro, plugues extras e um notebook com cabo de console USB-serial.', 'Multímetro, rotuladora, linterna, bridas y velcro, conectores de repuesto y un portátil con cable de consola USB-serie.'), 10.5, 600, MUTED, wrapn=62)
    note = t('Test every cable you make before you leave the site, and label it.', 'Teste cada cabo que você fizer antes de sair do local e etiquete-o.', 'Pruebe cada cable que haga antes de irse y etiquételo.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-tools': hw_tools})


def _shell(d, inner=None):
    """Metal port shell from an SVG path drawn around (0,0); inner = dark cavity path."""
    o = PATH(d, 'url(#gAlu)', '#475569', 1.2)
    if inner:
        o += PATH(inner, '#0b0f17', '#020617', 0.8)
    return o


def hw_ports(L):
    t = lab3(L)
    title = t('Ports you will find on computers and displays (drawn to the same scale)', 'Portas encontradas em computadores e monitores (na mesma escala)', 'Puertos que encontrará en ordenadores y monitores (a la misma escala)')
    W, H = 1000, 600
    k = 4.2  # px per mm
    def rr(w, h, r):
        return f"M{-w / 2 + r},{-h / 2} H{w / 2 - r} Q{w / 2},{-h / 2} {w / 2},{-h / 2 + r} V{h / 2 - r} Q{w / 2},{h / 2} {w / 2 - r},{h / 2} H{-w / 2 + r} Q{-w / 2},{h / 2} {-w / 2},{h / 2 - r} V{-h / 2 + r} Q{-w / 2},{-h / 2} {-w / 2 + r},{-h / 2} Z"
    shapes = []
    # USB-A 12 x 4.5 mm
    w, h = 12 * k, 4.5 * k
    shapes.append(_shell(rr(w + 4, h + 4, 1), rr(w, h, 0.5)) + R(-w / 2 + 2, -h / 2 + 2, w - 4, h * 0.42, '#2563eb', 'none', 0, 0.5) + ''.join(R(-w / 2 + 6 + i * 6, -h / 2 + 2 + h * 0.42, 3, 2, '#facc15', 'none', 0, 0) for i in range(4)))
    # USB-C 8.4 x 2.6 mm
    w, h = 8.4 * k, 2.6 * k
    shapes.append(_shell(rr(w + 4, h + 4, (h + 4) / 2), rr(w, h, h / 2)) + R(-w * 0.32, -1.6, w * 0.64, 3.2, '#9ca3af', 'none', 0, 1.6))
    shapes.append(_shell(rr(w + 4, h + 4, (h + 4) / 2), rr(w, h, h / 2)) + R(-w * 0.32, -1.6, w * 0.64, 3.2, '#9ca3af', 'none', 0, 1.6) + PATH(f"M{w / 2 + 14},-12 L{w / 2 + 8},1 L{w / 2 + 15},1 L{w / 2 + 9},13", 'none', '#334155', 2.2))
    # HDMI 14 x 4.55 mm, tapered bottom
    w, h = 14 * k, 4.55 * k
    hd = lambda w, h, c: f"M{-w / 2},{-h / 2} H{w / 2} V{h / 2 - c} L{w / 2 - c},{h / 2} H{-w / 2 + c} L{-w / 2},{h / 2 - c} Z"
    shapes.append(_shell(hd(w + 5, h + 5, 6), hd(w, h, 4.5)) + R(-w * 0.38, -3, w * 0.76, 5, '#1f2937', 'none', 0, 0.5) + ''.join(LN(-w * 0.36 + i * (w * 0.72 / 9), -2.5, -w * 0.36 + i * (w * 0.72 / 9), 1, '#facc15', 1) for i in range(10)))
    # DisplayPort 16 x 4.8, one corner cut
    w, h = 16 * k, 4.8 * k
    dp = lambda w, h, c: f"M{-w / 2},{-h / 2} H{w / 2} V{h / 2} H{-w / 2 + c} L{-w / 2},{h / 2 - c} Z"
    shapes.append(_shell(dp(w + 5, h + 5, 8), dp(w, h, 6)) + R(-w * 0.36, -3, w * 0.72, 5, '#1f2937', 'none', 0, 0.5))
    # VGA DE-15: shell ~ 16.9 x 8.4 mm trapezoid, screws 25 mm apart
    def dsub(wt, wb, h):
        return f"M{-wt / 2},{-h / 2} H{wt / 2} L{wb / 2},{h / 2} H{-wb / 2} Z"
    s = CIR(-12.5 * k, 0, 5, '#9ca3af', '#475569', 1) + CIR(12.5 * k, 0, 5, '#9ca3af', '#475569', 1) + CIR(-12.5 * k, 0, 2, '#334155', 'none', 0) + CIR(12.5 * k, 0, 2, '#334155', 'none', 0)
    s += _shell(dsub(19 * k, 17 * k, 9.6 * k), dsub(16.9 * k, 15.2 * k, 8 * k))
    for row, n, off in ((-2.3, 5, 0), (0, 5, 1.15), (2.3, 5, 0)):
        for j in range(5):
            s += CIR((-4.6 + j * 2.3 + (1.15 if row == 0 else 0) - (0.6 if row == 0 else 0)) * k * 0.98, row * k, 2.4, '#d1d5db', 'none', 0)
    shapes.append(s)
    # DVI-D: 24+1, shell ~ 26 x 9 mm (white insert)
    s = CIR(-16 * k, 0, 5, '#9ca3af', '#475569', 1) + CIR(16 * k, 0, 5, '#9ca3af', '#475569', 1)
    s += _shell(dsub(28 * k, 26 * k, 10 * k), dsub(25 * k, 23.5 * k, 8.4 * k)) + PATH(dsub(23 * k, 22 * k, 7 * k), '#f1f5f9', '#94a3b8', 0.8)
    for r2 in range(3):
        for j in range(8):
            s += R((-9.5 + j * 2) * k, (-2.6 + r2 * 2) * k - 1.5, 4, 3, '#0b0f17', 'none', 0, 0)
    s += R(7.2 * k, -1.5, 8, 3, '#0b0f17', 'none', 0, 0)
    shapes.append(s)
    # RJ45 11.7 x 13.5 mm opening
    shapes.append(rj45_jack(-5.85 * k, -6.75 * k + 4, 11.7 * k, 11.5 * k))
    # RJ11 9.6 x 10
    shapes.append(R(-5.4 * k, -5 * k, 10.8 * k, 10 * k, '#e5e7eb', '#9ca3af', 1, 2) + R(-4.8 * k, -4.4 * k, 9.6 * k, 8.4 * k, '#0b0f17', '#020617', 0.8, 1) + ''.join(LN((-1.8 + i * 1.2) * k, -4 * k, (-1.8 + i * 1.2) * k, -2 * k, '#facc15', 1.2) for i in range(4)) + R(-1.6 * k, 2.6 * k, 3.2 * k, 1.4 * k, '#2a3140', 'none', 0, 0))
    # 3.5 mm audio jacks
    s = ''
    for x0, c in ((-5 * k, '#16a34a'), (5 * k, '#ec4899')):
        s += CIR(x0, 0, 4.2 * k, c, '#475569', 1.2) + CIR(x0, 0, 2.6 * k, 'url(#gAlu)', '#475569', 0.8) + CIR(x0, 0, 1.75 * k, '#0b0f17', 'none', 0)
    shapes.append(s)
    # SD slot 24 x 2.1
    shapes.append(R(-13 * k, -2 * k, 26 * k, 4 * k, '#1f2937', '#475569', 1, 3) + R(-12 * k, -1.05 * k, 24 * k, 2.1 * k, '#0b0f17', 'none', 0, 1))
    # DC barrel 5.5 mm
    shapes.append(CIR(0, 0, 4.4 * k, 'url(#gAlu)', '#475569', 1.2) + CIR(0, 0, 2.75 * k, '#0b0f17', '#020617', 1) + CIR(0, 0, 1.05 * k, '#d1d5db', 'none', 0))
    names = [('USB-A', t('the classic rectangle; blue inside = USB 3', 'o retângulo clássico; azul por dentro = USB 3', 'el rectángulo clásico; azul dentro = USB 3')),
             ('USB-C', t('small oval, reversible: data, video and power', 'oval pequeno e reversível: dados, vídeo e energia', 'óvalo pequeño y reversible: datos, vídeo y energía')),
             ('Thunderbolt / USB4', t('same USB-C shape, marked with a lightning bolt', 'mesmo formato USB-C, marcado com um raio', 'misma forma USB-C, marcada con un rayo')),
             ('HDMI', t('TVs and monitors: video + audio; bottom corners angled', 'TVs e monitores: vídeo + áudio; cantos de baixo chanfrados', 'TV y monitores: vídeo + audio; esquinas inferiores en ángulo')),
             ('DisplayPort', t('monitors; only one corner cut off', 'monitores; só um canto cortado', 'monitores; solo una esquina cortada')),
             ('VGA (DE-15)', t('old analog video: 15 pins in 3 rows, two screws', 'vídeo analógico antigo: 15 pinos em 3 fileiras, dois parafusos', 'vídeo analógico antiguo: 15 pines en 3 filas, dos tornillos')),
             ('DVI-D', t('older digital video: wide, white insert, flat blade', 'vídeo digital antigo: largo, inserto branco, lâmina plana', 'vídeo digital antiguo: ancho, inserto blanco, lámina plana')),
             ('RJ45', t('wired network (Ethernet), 8 contacts', 'rede cabeada (Ethernet), 8 contatos', 'red cableada (Ethernet), 8 contactos')),
             ('RJ11', t('phone line: narrower, 4 contacts used', 'linha telefônica: mais estreita, 4 contatos', 'línea telefónica: más estrecha, 4 contactos')),
             (t('3.5 mm audio', 'Áudio 3,5 mm', 'Audio 3,5 mm'), t('green = headphones/speakers, pink = microphone', 'verde = fone/caixas, rosa = microfone', 'verde = auriculares/altavoces, rosa = micrófono')),
             (t('SD card slot', 'Leitor de cartão SD', 'Ranura de tarjeta SD'), t('cameras and memory cards', 'câmeras e cartões de memória', 'cámaras y tarjetas de memoria')),
             (t('DC power input', 'Entrada de energia DC', 'Entrada de corriente DC'), t('round barrel jack on older laptops and devices', 'conector redondo em notebooks e aparelhos antigos', 'conector redondo en portátiles y equipos antiguos'))]
    b = ''
    for i, (sh, (n, d)) in enumerate(zip(shapes, names)):
        x = 130 + (i % 4) * 247
        y = 120 + (i // 4) * 170
        b += R(x - 115, y - 52, 230, 84, '#262c37', '#020617', 1.4, 8) + R(x - 109, y - 46, 218, 72, '#1f2430', 'none', 0, 6)
        b += f"<g transform='translate({x},{y - 10})'>{sh}</g>"
        b += text(x, y + 52, n, 13.5, 800, INK) + text(x, y + 70, d, 10.5, 700, MUTED, wrapn=36)
    note = t('All twelve are drawn at the same scale (about 4 px per mm), so you can compare their real sizes.', 'As doze estão na mesma escala (cerca de 4 px por mm), para comparar os tamanhos reais.', 'Los doce están a la misma escala (unos 4 px por mm), para comparar sus tamaños reales.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-ports': hw_ports})


def gold_fingers(x, y, w, h, n, notch_at=None, notch_w=6):
    o = ''
    step = w / n
    for i in range(n):
        xx = x + i * step
        if notch_at is not None and notch_at - notch_w / 2 <= xx - x <= notch_at + notch_w / 2:
            continue
        o += R(xx + step * 0.15, y, step * 0.7, h, 'url(#gGold)', 'none', 0, 0)
    return o


def hw_memstore(L):
    t = lab3(L)
    title = t('Memory and storage, drawn to the same scale', 'Memória e armazenamento na mesma escala', 'Memoria y almacenamiento a la misma escala')
    W, H = 1000, 650
    k = 2.5
    b = ''
    # DIMM 133.35 x 31.25 mm
    dx, dy = 40, 70
    dw, dh = 133.35 * k, 31.25 * k
    b += PATH(f"M{dx},{dy} H{dx + dw} V{dy + dh} H{dx + dw * 0.55 + 4} V{dy + dh - 8} H{dx + dw * 0.55 - 4} V{dy + dh} H{dx} Z", 'url(#gPcbG)', '#052e16', 1.2)
    b += R(dx - 0.01, dy + dh * 0.42, 4, 10, '#ffffff', 'none', 0, 0) + R(dx + dw - 4, dy + dh * 0.42, 4, 10, '#ffffff', 'none', 0, 0)
    for i in range(8):
        b += R(dx + 14 + i * 38, dy + 10, 30, 22, '#111827', '#020617', 0.8, 1) + silk(dx + 29 + i * 38, dy + 24, 'DDR5', 4.5, 'middle', 0, '#6b7280')
    b += R(dx + 140, dy + 38, 60, 14, '#111827', '#020617', 0.8, 1) + R(dx + 210, dy + 36, 24, 12, '#111827', 'none', 0, 1)
    b += R(dx + 250, dy + 36, 70, 22, '#f8fafc', '#cbd5e1', 0.6, 1) + silk(dx + 285, dy + 46, '16GB DDR5-5600', 5, 'middle', 0, '#334155') + silk(dx + 285, dy + 54, 'CL46 1.1V', 4.5, 'middle', 0, '#334155')
    b += gold_fingers(dx + 6, dy + dh - 8, dw - 12, 8, 72, dw * 0.55 - 6, 10)
    b += text(dx + dw / 2, dy + dh + 22, t('DIMM: desktop memory, 133 mm', 'DIMM: memória de desktop, 133 mm', 'DIMM: memoria de sobremesa, 133 mm'), 12.5, 800, INK)
    # SO-DIMM 69.6 x 30 mm
    sx, sy = 440, 70
    sw, sh = 69.6 * k, 30 * k
    b += PATH(f"M{sx},{sy} H{sx + sw} V{sy + sh} H{sx + sw * 0.43 + 4} V{sy + sh - 8} H{sx + sw * 0.43 - 4} V{sy + sh} H{sx} Z", 'url(#gPcbG)', '#052e16', 1.2)
    b += PATH(f"M{sx},{sy + 30} a6,6 0 0,0 0,12", '#ffffff', 'none', 0) + PATH(f"M{sx + sw},{sy + 30} a6,6 0 0,1 0,12", '#ffffff', 'none', 0)
    for i in range(4):
        b += R(sx + 12 + i * 38, sy + 10, 30, 22, '#111827', '#020617', 0.8, 1)
    b += gold_fingers(sx + 6, sy + sh - 8, sw - 12, 8, 40, sw * 0.43 - 6, 10)
    b += text(sx + sw / 2, sy + sh + 22, t('SO-DIMM: laptop memory, 70 mm', 'SO-DIMM: memória de notebook, 70 mm', 'SO-DIMM: memoria de portátil, 70 mm'), 12.5, 800, INK)
    # M.2 2280: 22 x 80 mm
    mx, my = 680, 96
    mw, mh = 80 * k, 22 * k
    b += PATH(f"M{mx},{my} H{mx + mw - 4} a{mh / 2 - 6},{mh / 2 - 6} 0 0,1 0,0 V{my + mh / 2 - 5} a5,5 0 0,0 0,10 V{my + mh} H{mx} V{my + mh * 0.62} H{mx + 4} V{my + mh * 0.5} H{mx} Z", 'url(#gPcb)', '#0b0f17', 1.2)
    b += gold_fingers(mx, my + 2, 9, mh - 4, 1) if False else ''
    for i in range(20):
        yy = my + 3 + i * (mh - 6) / 20
        if my + mh * 0.5 - 2 <= yy <= my + mh * 0.62:
            continue
        b += R(mx - 0.01, yy, 9, (mh - 6) / 20 * 0.7, 'url(#gGold)', 'none', 0, 0)
    b += R(mx + 22, my + 10, 30, 30, '#111827', '#475569', 0.8, 1) + silk(mx + 37, my + 28, 'CTRL', 5, 'middle', 0, '#9ca3af')
    b += R(mx + 62, my + 8, 44, 36, '#111827', '#020617', 0.8, 1) + R(mx + 112, my + 8, 44, 36, '#111827', '#020617', 0.8, 1)
    b += R(mx + 64, my + 14, 40, 6, '#f8fafc', 'none', 0, 0, "opacity='0.15'")
    b += text(mx + mw / 2, my + mh + 30, t('M.2 2280 NVMe SSD (22 × 80 mm)', 'SSD NVMe M.2 2280 (22 × 80 mm)', 'SSD NVMe M.2 2280 (22 × 80 mm)'), 12.5, 800, INK)
    b += text(mx + mw / 2, my + mh + 48, t('One notch (M key) = usually NVMe; two notches (B+M) = usually SATA. Held by one screw at the round end.', 'Um entalhe (chave M) = em geral NVMe; dois (B+M) = em geral SATA. Preso por um parafuso na ponta redonda.', 'Una muesca (llave M) = normalmente NVMe; dos (B+M) = normalmente SATA. Sujeto por un tornillo en el extremo redondo.'), 10.5, 600, MUTED, wrapn=40)
    # 3.5" HDD 147 x 101.6 mm, cover removed
    hx, hy = 40, 270
    hw_, hh = 147 * k, 101.6 * k
    b += R(hx, hy, hw_, hh, 'url(#gAlu)', '#475569', 1.4, 6, "filter='url(#fSh)'") + R(hx + 8, hy + 8, hw_ - 16, hh - 16, '#cbd5e1', '#94a3b8', 1, 10)
    for sx_, sy_ in [(hx + 10, hy + 10), (hx + hw_ - 10, hy + 10), (hx + 10, hy + hh - 10), (hx + hw_ - 10, hy + hh - 10)]:
        b += screw(sx_, sy_, 3.5)
    pcx, pcy, pr = hx + 50 * k, hy + hh / 2, 47.5 * k
    b += CIR(pcx, pcy, pr, 'url(#gCoin)', '#64748b', 1.2) + CIR(pcx, pcy, pr * 0.94, 'none', '#e2e8f0', 0.8) + CIR(pcx, pcy, pr * 0.5, 'none', '#94a3b8', 0.6)
    b += CIR(pcx, pcy, 14 * k, 'url(#gAlu)', '#475569', 1.2)
    for a in range(6):
        import math
        b += screw(pcx + 9 * k * math.cos(a * math.pi / 3), pcy + 9 * k * math.sin(a * math.pi / 3), 2.4)
    # actuator
    ax, ay = hx + 118 * k, hy + 72 * k
    b += PATH(f"M{ax + 10 * k},{ay - 6 * k} L{ax + 24 * k},{ay + 2 * k} L{ax + 20 * k},{ay + 20 * k} L{ax + 2 * k},{ay + 22 * k} Z", '#64748b', '#334155', 1.2)
    b += PATH(f"M{ax},{ay} L{pcx + 20 * k},{pcy - 28 * k} L{pcx + 23 * k},{pcy - 24 * k} L{ax + 4 * k},{ay + 6 * k} Z", 'url(#gAlu)', '#334155', 1.2)
    b += R(pcx + 18 * k, pcy - 30 * k, 6, 6, '#111827', 'none', 0, 1)
    b += CIR(ax + 2 * k, ay + 3 * k, 7 * k, 'url(#gAlu)', '#334155', 1.2) + CIR(ax + 2 * k, ay + 3 * k, 2.5 * k, '#475569', 'none', 0)
    b += flex(f"M{ax + 6 * k},{ay + 10 * k} C{ax + 14 * k},{ay + 18 * k} {hx + hw_ - 30},{hy + hh - 40} {hx + hw_ - 16},{hy + hh - 26}", 6, '#d97706')
    b += text(hx + hw_ / 2, hy + hh + 24, t('3.5" hard disk drive, cover removed (147 × 102 mm)', 'Disco rígido de 3,5" sem tampa (147 × 102 mm)', 'Disco duro de 3,5" sin tapa (147 × 102 mm)'), 12.5, 800, INK)
    b = leader_list(b, [(t('Platter: spins at 5,400 or 7,200 rpm', 'Prato: gira a 5.400 ou 7.200 rpm', 'Plato: gira a 5.400 o 7.200 rpm'), pcx - 60, pcy + 40),
                        (t('Read/write head on the arm: never move or bump a running disk', 'Cabeça de leitura/gravação no braço: nunca mova um disco ligado', 'Cabeza de lectura/escritura en el brazo: nunca mueva un disco encendido'), pcx + 21 * k, pcy - 27 * k),
                        (t('Voice-coil actuator moves the arm', 'Atuador de bobina move o braço', 'El actuador de bobina mueve el brazo'), ax + 14 * k, ay + 8 * k),
                        (t('Spindle motor and clamp', 'Motor do eixo e grampo', 'Motor del eje y abrazadera'), pcx, pcy)], 'right', 440, 300, 52, 1, 30, 10.5)
    # 2.5" SSD 100 x 69.85 mm
    ssx, ssy = 740, 270
    ssw, ssh = 69.85 * k, 100 * k
    b += R(ssx, ssy, ssw, ssh, 'url(#gCase)', '#020617', 1.4, 6, "filter='url(#fSh)'") + R(ssx + 14, ssy + 30, ssw - 28, 120, '#f8fafc', '#cbd5e1', 0.8, 3)
    b += silk(ssx + ssw / 2, ssy + 60, 'SSD 1TB', 11, 'middle', 0, '#111827') + silk(ssx + ssw / 2, ssy + 78, 'SATA III 6Gb/s', 8, 'middle', 0, '#334155') + silk(ssx + ssw / 2, ssy + 92, '2.5"  7 mm', 8, 'middle', 0, '#334155')
    for i in range(5):
        b += LN(ssx + 26, ssy + 108 + i * 8, ssx + ssw - 26 - (i % 2) * 30, ssy + 108 + i * 8, '#94a3b8', 1.4)
    # connector edge
    b += R(ssx + 18, ssy + ssh, 46, 8, '#111827', '#475569', 0.8, 1) + R(ssx + 70, ssy + ssh, 80, 8, '#111827', '#475569', 0.8, 1)
    b += silk(ssx + 41, ssy + ssh + 18, t('data', 'dados', 'datos'), 7, 'middle', 0, '#334155') + silk(ssx + 110, ssy + ssh + 18, t('power', 'energia', 'energía'), 7, 'middle', 0, '#334155')
    b += text(ssx + ssw / 2, ssy + ssh + 40, t('2.5" SATA SSD (100 × 70 mm)', 'SSD SATA de 2,5" (100 × 70 mm)', 'SSD SATA de 2,5" (100 × 70 mm)'), 12.5, 800, INK)
    b += text(dx + dw / 2, dy + dh + 40, t('The notch sits in a different place on DDR4 and DDR5, so the wrong type will not fit.', 'O entalhe fica em lugar diferente no DDR4 e no DDR5; o tipo errado não encaixa.', 'La muesca está en otro lugar en DDR4 y DDR5; el tipo equivocado no encaja.'), 10.5, 600, MUTED, wrapn=60)
    note = t('Speed, roughly: HDD about 150 MB/s, SATA SSD about 550 MB/s, NVMe SSD 3,000 MB/s and up.', 'Velocidade aproximada: HD cerca de 150 MB/s, SSD SATA cerca de 550 MB/s, SSD NVMe a partir de 3.000 MB/s.', 'Velocidad aproximada: HDD unos 150 MB/s, SSD SATA unos 550 MB/s, SSD NVMe desde 3.000 MB/s.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-memstore': hw_memstore})


def idc_tower(x, y, color, stripe=None):
    o = R(x, y, 16, 26, '#e5e7eb', '#64748b', 1, 2) + R(x + 6.5, y + 2, 3, 22, '#0b0f17', 'none', 0, 0) + R(x + 6, y + 4, 4, 18, 'url(#gGold)', 'none', 0, 0)
    return o + swatch(x, y + 30, color, stripe or color, 16, 8)


def hw_jack(L):
    t = lab3(L)
    title = t('Wall plate and keystone jack', 'Espelho de tomada e conector keystone', 'Placa de pared y conector keystone')
    W, H = 1000, 540
    b = ''
    # Brazilian 4x2 plate with two keystones
    px, py = 70, 70
    b += R(px, py, 170, 290, 'url(#gPlastic)', '#94a3b8', 1.6, 12, "filter='url(#fSh)'") + R(px + 10, py + 10, 150, 270, 'none', '#e2e8f0', 1, 8)
    b += screw(px + 85, py + 24, 4.5) + screw(px + 85, py + 266, 4.5)
    for i, yy in enumerate((py + 56, py + 166)):
        b += R(px + 42, yy, 86, 76, '#f1f5f9', '#94a3b8', 1.2, 4) + rj45_jack(px + 61, yy + 16, 48, 40, False, False)
        b += R(px + 46, yy + 64, 78, 8, '#e2e8f0', 'none', 0, 2)
    b += R(px + 44, py + 140, 82, 20, '#ffffff', '#94a3b8', 1, 2) + f"<text x='{px + 85}' y='{py + 155}' font-size='12' font-weight='700' fill='#0f172a' text-anchor='middle' font-family='DejaVu Sans Mono, monospace'>204-03</text>"
    b += text(px + 85, py + 316, t('Wall plate (4×2 box, two keystones)', 'Espelho 4×2 com dois keystones', 'Placa 4×2 con dos keystones'), 12, 800, INK)
    # keystone back, enlarged
    kx, ky = 470, 80
    b += text(kx + 130, 62, t('Keystone jack, back (enlarged): where the cable is punched down', 'Keystone, parte traseira (ampliada): onde o cabo é inserido', 'Keystone, parte trasera (ampliada): donde se inserta el cable'), 12.5, 800, INK)
    b += R(kx, ky, 260, 230, '#f8fafc', '#64748b', 1.8, 10, "filter='url(#fSh)'") + R(kx + 12, ky + 12, 236, 206, '#eef2f7', '#cbd5e1', 1, 6)
    # T568B layout on a typical jack: upper row pairs 1-2 / 3-6, lower 4-5 / 7-8
    up = [('#f8fafc', '#f97316'), ('#f97316', '#f97316'), ('#f8fafc', '#16a34a'), ('#16a34a', '#16a34a')]
    lo = [('#f8fafc', '#2563eb'), ('#2563eb', '#2563eb'), ('#f8fafc', '#92400e'), ('#92400e', '#92400e')]
    for row, cols, yy in ((0, up, ky + 30), (1, lo, ky + 120)):
        for i, (c1, c2) in enumerate(cols):
            x = kx + 40 + i * 48 + (16 if i > 1 else 0)
            b += idc_tower(x, yy, c1, c2)
    # wires laid into two of the towers
    b += wire(0, 0, 0, 0, '#f8fafc', '#f97316', 3.4, f"M{kx + 130},{ky + 330} C{kx + 120},{ky + 260} {kx + 52},{ky + 120} {kx + 48},{ky + 44}")
    b += wire(0, 0, 0, 0, '#f97316', '#f97316', 3.4, f"M{kx + 134},{ky + 330} C{kx + 126},{ky + 260} {kx + 98},{ky + 120} {kx + 96},{ky + 44}")
    b += R(kx + 116, ky + 300, 36, 70, '#3b82f6', '#1e3a8a', 1.2, 8)
    b += R(kx + 90, ky + 196, 80, 16, '#cbd5e1', '#64748b', 0.8, 3) + silk(kx + 130, ky + 207, 'T568A | T568B', 7, 'middle', 0, '#334155')
    # punch-down cap
    b += R(kx + 290, ky + 70, 110, 60, '#f8fafc', '#64748b', 1.2, 6) + R(kx + 300, ky + 80, 90, 40, '#e2e8f0', 'none', 0, 4)
    b += text(kx + 345, ky + 150, t('Dust/strain cap snaps on after punching', 'A tampa encaixa depois da inserção', 'La tapa encaja tras insertar'), 10.5, 700, MUTED, wrapn=22)
    b = leader_list(b, [(t('RJ45 jack: plug the patch cable from the computer here', 'Tomada RJ45: aqui se liga o patch cord do computador', 'Toma RJ45: aquí se conecta el latiguillo del ordenador'), px + 85, py + 92),
                        (t('Label matches the patch panel port', 'A etiqueta corresponde à porta do patch panel', 'La etiqueta coincide con el puerto del panel'), px + 120, py + 150)], 'right', 290, 140, 70, 1, 22, 10.5)
    b = leader_list(b, [(t('IDC slots: each wire is pushed in with a punch-down tool, which also trims it', 'Fendas IDC: cada fio é inserido com a ferramenta punch-down, que corta a sobra', 'Ranuras IDC: cada cable se inserta con la herramienta punch-down, que corta el sobrante'), kx + 48, ky + 40),
                        (t('Color labels show where each wire goes (A or B scheme)', 'Etiquetas coloridas mostram onde vai cada fio (esquema A ou B)', 'Etiquetas de color indican dónde va cada cable (esquema A o B)'), kx + 104, ky + 64),
                        (t('Cable from the wall: keep the twists up to the jack', 'Cabo da parede: mantenha as tranças até o conector', 'Cable de la pared: mantenga los trenzados hasta la toma'), kx + 134, ky + 360)], 'right', 900, 300, 66, 3, 14, 10.5) if False else b
    b += legend([t('IDC slots: each wire is pushed in with a punch-down tool, which also trims it', 'Fendas IDC: cada fio é inserido com a ferramenta punch-down, que corta a sobra', 'Ranuras IDC: cada cable se inserta con la herramienta punch-down, que corta el sobrante'),
                 t('Color labels show where each wire goes (A or B scheme)', 'Etiquetas coloridas mostram onde vai cada fio (esquema A ou B)', 'Etiquetas de color indican dónde va cada cable (esquema A o B)'),
                 t('Cable from the wall: keep the twists right up to the jack', 'Cabo da parede: mantenha as tranças até o conector', 'Cable de la pared: mantenga los trenzados hasta la toma')], 40, 430, colw=500, rows=3, size=11, wrapn=66, start=3)
    b = nums(b, [(kx + 48, ky + 20), (kx + 22, ky + 66), (kx + 168, ky + 340)], 3)
    note = t('Untwist no more than about 13 mm (1/2 in) of each pair, or the link may fail certification.', 'Não destrance mais que cerca de 13 mm de cada par, ou o link pode falhar na certificação.', 'No destrence más de unos 13 mm de cada par, o el enlace puede fallar la certificación.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-jack': hw_jack})


def hw_ap(L):
    t = lab3(L)
    title = t('Ceiling access point powered over Ethernet (PoE)', 'Ponto de acesso de teto alimentado por Ethernet (PoE)', 'Punto de acceso de techo alimentado por Ethernet (PoE)')
    W, H = 1000, 620
    b = ''
    # ceiling cross-section: grid tile with the AP below, cable above
    cy = 120
    b += R(20, cy - 70, 960, 70, '#f8fafc', 'none', 0, 0) + silk(40, cy - 50, t('space above the ceiling', 'espaço acima do forro', 'espacio sobre el falso techo'), 8, 'start', 0, '#94a3b8')
    b += R(20, cy, 960, 12, '#e5e7eb', '#cbd5e1', 1, 0)
    for x in (20, 340, 660, 980):
        b += R(x - 5, cy - 4, 10, 20, '#9ca3af', '#64748b', 0.8, 1)
    # AP (side view), mounted under the tile
    ax = 260
    b += R(ax - 40, cy + 12, 80, 10, 'url(#gAlu)', '#475569', 1, 2)
    b += PATH(f"M{ax - 120},{cy + 24} Q{ax - 120},{cy + 22} {ax - 110},{cy + 22} L{ax + 110},{cy + 22} Q{ax + 120},{cy + 22} {ax + 120},{cy + 24} L{ax + 116},{cy + 46} Q{ax + 110},{cy + 56} {ax + 90},{cy + 56} L{ax - 90},{cy + 56} Q{ax - 110},{cy + 56} {ax - 116},{cy + 46} Z", 'url(#gPlastic)', '#94a3b8', 1.6, "filter='url(#fSh)'")
    b += R(ax - 30, cy + 52, 60, 4, '#38bdf8', 'none', 0, 2)
    # AP seen from below (inset)
    bx, by = 120, 300
    b += text(bx + 140, by - 20, t('Seen from below', 'Vista de baixo', 'Vista desde abajo'), 11.5, 700, MUTED)
    b += R(bx + 40, by, 200, 200, 'url(#gPlastic)', '#94a3b8', 1.6, 40, "filter='url(#fSh)'") + CIR(bx + 140, by + 100, 70, 'none', '#e2e8f0', 1.2) + CIR(bx + 140, by + 100, 16, 'none', '#38bdf8', 4)
    # wave arcs
    for r in (40, 70, 100):
        b += PATH(f"M{ax - r},{cy + 80 + r * 0.25} Q{ax},{cy + 80 + r * 0.9} {ax + r},{cy + 80 + r * 0.25}", 'none', '#38bdf8', 2, "opacity='0.7'")
    # cable from AP up through the tile and across to the switch
    b += PATH(f"M{ax},{cy + 12} L{ax},{cy - 20} C{ax},{cy - 50} {ax + 60},{cy - 50} {ax + 120},{cy - 50} L{630},{cy - 50} C{680},{cy - 50} {693},{cy - 30} {693},{cy + 30} L{693},{350}", 'none', '#1e3a8a', 6)
    b += PATH(f"M{ax},{cy + 12} L{ax},{cy - 20} C{ax},{cy - 50} {ax + 60},{cy - 50} {ax + 120},{cy - 50} L{630},{cy - 50} C{680},{cy - 50} {693},{cy - 30} {693},{cy + 30} L{693},{350}", 'none', '#3b82f6', 4)
    # PoE switch, front panel
    sx, sy = 470, 330
    b += R(sx, sy, 480, 70, 'url(#gCase)', '#020617', 2, 6, "filter='url(#fSh)'") + R(sx + 10, sy + 8, 460, 54, '#262c37', '#11151c', 1, 4)
    for i in range(8):
        b += rj45_jack(sx + 24 + i * 46, sy + 22, 30, 26) + CIR(sx + 39 + i * 46, sy + 14, 2.4, '#f59e0b' if i < 5 else '#374151', 'none', 0)
    for i in range(2):
        b += R(sx + 400 + i * 30, sy + 22, 24, 26, '#9ca3af', '#475569', 0.8, 1) + R(sx + 404 + i * 30, sy + 26, 16, 18, '#0b0f17', 'none', 0, 0)
    b += silk(sx + 210, sy + 66, 'PoE+  802.3at  120 W', 7, 'middle', 0, '#fbbf24')
    # injector
    ix, iy = 780, 420
    b += R(ix, iy, 160, 70, 'url(#gPlastic)', '#94a3b8', 1.6, 10, "filter='url(#fSh)'")
    b += rj45_jack(ix + 22, iy + 22, 30, 26, False) + rj45_jack(ix + 104, iy + 22, 30, 26, False)
    b += silk(ix + 37, iy + 16, 'LAN', 7, 'middle', 0, '#334155') + silk(ix + 119, iy + 16, 'PoE', 7, 'middle', 0, '#334155')
    b += PATH(f"M{ix + 160},{iy + 40} L{ix + 190},{iy + 40}", 'none', '#111827', 5) + R(ix + 186, iy + 30, 14, 20, '#111827', '#020617', 1, 3)
    b = leader_list(b, [(t('Access point: one Ethernet cable brings both data and power', 'Ponto de acesso: um único cabo Ethernet leva dados e energia', 'Punto de acceso: un solo cable Ethernet lleva datos y energía'), ax + 90, cy + 40),
                        (t('Status light ring: color shows on, connecting or fault', 'Anel de luz: a cor indica ligado, conectando ou falha', 'Anillo de luz: el color indica encendido, conectando o fallo'), bx + 156, by + 100),
                        (t('Mounting bracket clips to the ceiling grid', 'O suporte prende-se ao perfil do forro', 'El soporte se sujeta a la perfilería del techo'), ax + 30, cy + 16)], 'left', 70, 200, 0.1, 1, 1) if False else b
    pts = [(ax + 100, cy + 40), (bx + 156, by + 100), (ax + 40, cy + 17), (sx + 39, sy + 14), (sx + 412, sy + 35), (ix + 119, iy + 35)]
    b = nums(b, [(x + 14, y - 14) for x, y in pts])
    b += legend([t('Access point: one Ethernet cable brings both data and power', 'Ponto de acesso: um único cabo Ethernet leva dados e energia', 'Punto de acceso: un solo cable Ethernet lleva datos y energía'),
                 t('Status light ring: color shows on, connecting or fault', 'Anel de luz: a cor indica ligado, conectando ou falha', 'Anillo de luz: el color indica encendido, conectando o fallo'),
                 t('Mounting bracket clips onto the ceiling grid', 'O suporte prende-se ao perfil do forro', 'El soporte se sujeta a la perfilería del techo'),
                 t('PoE switch: amber light = this port is supplying power (802.3af/at/bt)', 'Switch PoE: luz âmbar = esta porta está fornecendo energia (802.3af/at/bt)', 'Switch PoE: luz ámbar = este puerto suministra energía (802.3af/at/bt)'),
                 t('SFP uplink ports', 'Portas SFP de uplink', 'Puertos SFP de enlace'),
                 t('PoE injector, when the switch has no PoE: "LAN" from the switch, "PoE" to the AP', 'Injetor PoE, quando o switch não tem PoE: "LAN" vem do switch, "PoE" vai para o AP', 'Inyector PoE, si el switch no tiene PoE: "LAN" desde el switch, "PoE" hacia el AP')], 470, 410 + 150, colw=500, rows=6, size=10.5, wrapn=80, step=0.01) if False else ''
    b += legend([t('Access point: one Ethernet cable brings both data and power', 'Ponto de acesso: um único cabo Ethernet leva dados e energia', 'Punto de acceso: un solo cable Ethernet lleva datos y energía'),
                 t('Status light ring: color shows on, connecting or fault', 'Anel de luz: a cor indica ligado, conectando ou falha', 'Anillo de luz: el color indica encendido, conectando o fallo'),
                 t('Mounting bracket clips onto the ceiling grid', 'O suporte prende-se ao perfil do forro', 'El soporte se sujeta a la perfilería del techo'),
                 t('PoE switch: amber light = port is supplying power (802.3af/at/bt)', 'Switch PoE: luz âmbar = porta fornecendo energia (802.3af/at/bt)', 'Switch PoE: luz ámbar = puerto suministrando energía (802.3af/at/bt)'),
                 t('SFP uplink ports', 'Portas SFP de uplink', 'Puertos SFP de enlace'),
                 t('PoE injector (if the switch has no PoE): "LAN" from switch, "PoE" to AP', 'Injetor PoE (se o switch não tiver PoE): "LAN" do switch, "PoE" para o AP', 'Inyector PoE (si el switch no tiene PoE): "LAN" del switch, "PoE" al AP')], 30, 530, colw=480, rows=3, size=10, wrapn=80, step=24)
    note = t('PoE budget: add up what every device needs (watts) and check the switch can supply it all.', 'Orçamento PoE: some o consumo de cada aparelho (watts) e confira se o switch fornece tudo.', 'Presupuesto PoE: sume lo que consume cada equipo (vatios) y compruebe que el switch puede suministrarlo.')
    return hw_svg2(W, H, b, title, note)


FIGS.update({'hw-ap': hw_ap})


def hw_physsec(L):
    t = lab3(L)
    title = t('Physical security devices', 'Dispositivos de segurança física', 'Dispositivos de seguridad física')
    W, H = 1000, 770
    b = ''
    # 1 badge reader with keypad, mounted beside a door
    x, y = 60, 90
    b += R(x - 20, y - 20, 210, 250, '#e7e5e4', '#a8a29e', 1, 4) + R(x + 120, y - 20, 70, 250, '#a16207', '#713f12', 1.4, 2) + CIR(x + 134, y + 150, 6, 'url(#gAlu)', '#475569', 1)
    b += R(x + 10, y + 40, 86, 150, 'url(#gCase)', '#020617', 1.6, 12, "filter='url(#fSh)'")
    for r in (8, 15, 22):
        b += PATH(f"M{x + 53 - r},{y + 82} a{r},{r} 0 0,1 {2 * r},0", 'none', '#38bdf8', 2)
    b += CIR(x + 53, y + 82, 3, '#38bdf8', 'none', 0)
    for i in range(12):
        b += R(x + 22 + (i % 3) * 22, y + 104 + (i // 3) * 18, 18, 14, '#374151', '#0b0f17', 0.6, 3) + silk(x + 31 + (i % 3) * 22, y + 114 + (i // 3) * 18, '123456789*0#'[i], 7, 'middle', 0, '#e5e7eb')
    b += CIR(x + 53, y + 56, 3.5, '#22c55e', 'none', 0)
    b += R(x + 132, y + 140, 12, 26, '#9ca3af', '#475569', 1, 2)
    # 2 dome camera (ceiling)
    x2, y2 = 380, 70
    b += R(x2 - 40, y2 - 16, 200, 16, '#e5e7eb', '#cbd5e1', 1, 0)
    b += R(x2 + 6, y2, 108, 16, '#f8fafc', '#94a3b8', 1.2, 4)
    b += PATH(f"M{x2 + 10},{y2 + 16} A50,50 0 0,0 {x2 + 110},{y2 + 16} Z", '#1f2937', '#020617', 1.4, "fill-opacity='0.85' filter='url(#fSh)'")
    b += CIR(x2 + 60, y2 + 40, 13, '#0b0f17', '#64748b', 2) + CIR(x2 + 60, y2 + 40, 5, '#1e3a8a', 'none', 0) + CIR(x2 + 56, y2 + 36, 2, '#93c5fd', 'none', 0)
    for k in range(4):
        b += CIR(x2 + 36 + k * 16, y2 + 58, 2, '#7f1d1d', 'none', 0)
    # 3 bullet camera (wall)
    x3, y3 = 650, 70
    b += R(x3 + 200, y3 - 20, 16, 110, '#e7e5e4', '#a8a29e', 1, 0) + R(x3 + 180, y3 + 18, 22, 34, 'url(#gAlu)', '#475569', 1, 3) + R(x3 + 150, y3 + 28, 34, 12, 'url(#gAlu)', '#475569', 1, 2)
    b += PATH(f"M{x3 + 20},{y3 + 6} L{x3 + 150},{y3 + 6} Q{x3 + 160},{y3 + 6} {x3 + 160},{y3 + 16} L{x3 + 160},{y3 + 46} Q{x3 + 160},{y3 + 56} {x3 + 150},{y3 + 56} L{x3 + 20},{y3 + 56} Z", '#f8fafc', '#94a3b8', 1.4, "filter='url(#fSh)'")
    b += R(x3 + 6, y3, 40, 6, '#f8fafc', '#94a3b8', 1, 2) + R(x3 + 14, y3 + 12, 10, 38, '#0b0f17', '#475569', 1, 3) + CIR(x3 + 19, y3 + 31, 7, '#1e3a8a', '#0b0f17', 1)
    for k in range(3):
        b += CIR(x3 + 34, y3 + 18 + k * 13, 2, '#7f1d1d', 'none', 0)
    # 4 laptop cable lock
    x4, y4 = 70, 470
    b += PATH(f"M{x4},{y4 + 50} L{x4 + 220},{y4 + 50} L{x4 + 230},{y4 + 62} L{x4 - 10},{y4 + 62} Z", 'url(#gAlu)', '#475569', 1.4) + R(x4, y4 + 30, 220, 20, 'url(#gAluDark)', '#334155', 1.2, 3)
    b += R(x4 + 216, y4 + 36, 6, 8, '#0b0f17', 'none', 0, 1)
    b += R(x4 + 222, y4 + 30, 44, 22, 'url(#gAlu)', '#334155', 1.4, 6) + CIR(x4 + 250, y4 + 41, 6, '#475569', '#1f2937', 1) + R(x4 + 248, y4 + 37, 4, 8, '#0b0f17', 'none', 0, 0)
    b += PATH(f"M{x4 + 266},{y4 + 41} C{x4 + 330},{y4 + 41} {x4 + 330},{y4 + 140} {x4 + 260},{y4 + 140} C{x4 + 190},{y4 + 140} {x4 + 150},{y4 + 110} {x4 + 120},{y4 + 120}", 'none', '#334155', 6)
    b += PATH(f"M{x4 + 266},{y4 + 41} C{x4 + 330},{y4 + 41} {x4 + 330},{y4 + 140} {x4 + 260},{y4 + 140} C{x4 + 190},{y4 + 140} {x4 + 150},{y4 + 110} {x4 + 120},{y4 + 120}", 'none', '#94a3b8', 2, "stroke-dasharray='3 3'")
    b += CIR(x4 + 112, y4 + 122, 12, 'none', '#334155', 5) + R(x4 + 40, y4 + 116, 70, 14, '#a16207', '#713f12', 1, 2)
    # 5 rack door lock and tamper-evident seal
    x5, y5 = 440, 440
    b += R(x5, y5, 170, 220, '#1f2937', '#020617', 2, 6, "filter='url(#fSh)'")
    for i in range(10):
        for j in range(6):
            b += CIR(x5 + 22 + j * 25, y5 + 20 + i * 19, 4, '#0b0f17', 'none', 0)
    b += R(x5 + 140, y5 + 90, 22, 60, 'url(#gAlu)', '#334155', 1.2, 4) + CIR(x5 + 151, y5 + 104, 6, '#475569', '#1f2937', 1) + R(x5 + 149, y5 + 100, 4, 9, '#0b0f17', 'none', 0, 0)
    b += R(x5 + 132, y5 + 160, 40, 16, '#dc2626', '#7f1d1d', 1, 2) + silk(x5 + 152, y5 + 171, 'Nº 004127', 5.5, 'middle', 0, '#ffffff')
    # 6 USB port blocker
    x6, y6 = 700, 480
    b += R(x6, y6, 220, 70, 'url(#gAluDark)', '#334155', 1.4, 6)
    for i in range(3):
        b += usb_a(x6 + 20 + i * 66, y6 + 28)
    b += R(x6 + 18, y6 + 24, 30, 15, '#facc15', '#a16207', 1, 2) + R(x6 + 84, y6 + 24, 30, 15, '#facc15', '#a16207', 1, 2)
    b += R(x6 + 40, y6 + 100, 60, 26, '#facc15', '#a16207', 1.2, 4) + R(x6 + 100, y6 + 108, 26, 10, 'url(#gAlu)', '#475569', 1, 1)
    pts = [(x + 53, y + 30), (x2 + 60, y2 + 76), (x3 + 90, y3 + 74), (x4 + 250, y4 + 20), (x5 + 160, y5 + 70), (x6 + 110, y6 - 10)]
    b = nums(b, pts)
    names = [(t('Badge reader with PIN keypad', 'Leitor de crachá com teclado de PIN', 'Lector de tarjetas con teclado PIN'), t('Tap a card or phone, then type a PIN for two factors. Each entry is logged; the door has an electric strike.', 'Aproxime o crachá ou o celular e digite um PIN: dois fatores. Cada entrada fica registrada; a porta tem fechadura elétrica.', 'Acerque la tarjeta o el móvil y teclee un PIN: dos factores. Cada entrada queda registrada; la puerta tiene cerradura eléctrica.')),
             (t('Dome camera', 'Câmera dome', 'Cámara domo'), t('Ceiling mounted; hard to see where it points. Infrared LEDs see in the dark.', 'Fica no teto; difícil saber para onde aponta. LEDs infravermelhos enxergam no escuro.', 'Va en el techo; es difícil saber adónde apunta. Los LED infrarrojos ven a oscuras.')),
             (t('Bullet camera', 'Câmera bullet', 'Cámara bullet'), t('Wall mounted and visible: a deterrent as well as a recorder. Usually PoE powered.', 'Fica na parede e é visível: dissuade e grava. Em geral alimentada por PoE.', 'Va en la pared y es visible: disuade y graba. Suele alimentarse por PoE.')),
             (t('Laptop cable lock', 'Trava de cabo para notebook', 'Candado de cable para portátil'), t('Locks into the security slot and loops round a desk leg. Stops quick theft, not a determined thief.', 'Encaixa no slot de segurança e dá a volta no pé da mesa. Impede o furto rápido, não o ladrão decidido.', 'Encaja en la ranura de seguridad y rodea la pata de la mesa. Evita el robo rápido, no al ladrón decidido.')),
             (t('Locked rack door and tamper seal', 'Porta de rack trancada e lacre', 'Puerta de rack cerrada y precinto'), t('A numbered seal shows if someone opened the door; record the number at each check.', 'Um lacre numerado mostra se alguém abriu a porta; anote o número a cada verificação.', 'Un precinto numerado muestra si alguien abrió la puerta; anote el número en cada revisión.')),
             (t('USB port blockers', 'Bloqueadores de porta USB', 'Bloqueadores de puerto USB'), t('Plug unused ports so nobody can connect a stick; they need a key to remove.', 'Tampam portas sem uso para ninguém conectar um pendrive; só saem com uma chave.', 'Tapan los puertos sin uso para que nadie conecte un USB; solo salen con una llave.'))]
    for k, (n, d) in enumerate(names):
        cx = 60 + (k % 3) * 310; cy = 352 if k < 3 else 682
        b += text(cx, cy, f'{k + 1}. ' + n, 12.5, 800, INK, anchor='start') + text(cx, cy + 18, d, 10.5, 600, MUTED, anchor='start', wrapn=48)
    return hw_svg2(W, H, b, title)


HW.update({'hw-physsec': ('sec', T('Physical security devices', 'Dispositivos de segurança física', 'Dispositivos de seguridad física'))})
FIGS.update({'hw-physsec': hw_physsec})
