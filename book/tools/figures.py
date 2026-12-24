"""TechQuest Library: figure generator.
Every figure is drawn as SVG from code, once per language (en/pt/es), so labels are translated and the drawings stay sharp in
print, EPUB and the app. Output: book/build/fig/<lang>/<id>.svg
Palette is print-safe (works in grayscale too): navy text, blue/teal/amber/rose accents on light fills."""
import os, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'build', 'fig')
INK, MUTED, LINE = '#0f172a', '#475569', '#94a3b8'
C = {'blue': ('#dbeafe', '#1d4ed8'), 'teal': ('#ccfbf1', '#0f766e'), 'amber': ('#fef3c7', '#b45309'), 'rose': ('#ffe4e6', '#be123c'),
     'violet': ('#ede9fe', '#6d28d9'), 'slate': ('#f1f5f9', '#334155'), 'green': ('#dcfce7', '#15803d')}
FONT = "font-family='Fira Sans, DejaVu Sans, Arial, sans-serif'"
MONO = "font-family='DejaVu Sans Mono, monospace'"

def esc(s): return html.escape(str(s), quote=True)

def svg(w, h, body, title):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' role='img' aria-label='{esc(title)}'>"
            f"<title>{esc(title)}</title><defs><marker id='ar' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'>"
            f"<path d='M0,0 L10,5 L0,10 z' fill='{MUTED}'/></marker></defs>{body}</svg>")

def box(x, y, w, h, color='blue', r=10, sw=2):
    f, s = C[color]; return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{f}' stroke='{s}' stroke-width='{sw}'/>"

def wrap(s, n):
    out = []
    for para in str(s).split('\n'):
        line = ''
        for w in para.split(' '):
            if line and len(line) + 1 + len(w) > n: out.append(line); line = w
            else: line = (line + ' ' + w).strip()
        out.append(line)
    return '\n'.join(out)

def text(x, y, s, size=16, weight=500, color=INK, anchor='middle', mono=False, wrapn=None):
    if wrapn: s = wrap(s, wrapn)
    lines = str(s).split('\n'); out = []
    for i, ln in enumerate(lines):
        out.append(f"<text x='{x}' y='{y + i * size * 1.25}' font-size='{size}' font-weight='{weight}' fill='{color}' text-anchor='{anchor}' {MONO if mono else FONT}>{esc(ln)}</text>")
    return ''.join(out)

def arrow(x1, y1, x2, y2, dash=False):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{MUTED}' stroke-width='2.2' marker-end='url(#ar)'{' stroke-dasharray=\"6 5\"' if dash else ''}/>"

T = lambda en, pt, es: {'en': en, 'pt': pt, 'es': es}

# ---------------------------------------------------------------- Chapter 1 figures
def ch01_layers(L):
    t = {'title': T('The layers of a computer system', 'As camadas de um sistema computacional', 'Las capas de un sistema informático')[L],
         'rows': [
             (T('You (the user)', 'Você (o usuário)', 'Tú (el usuario)'), T('clicks, taps, types, speaks', 'clica, toca, digita, fala', 'hace clic, toca, escribe, habla'), 'violet'),
             (T('Applications', 'Aplicativos', 'Aplicaciones'), T('browser, Excel, Teams, games', 'navegador, Excel, Teams, jogos', 'navegador, Excel, Teams, juegos'), 'blue'),
             (T('Operating system', 'Sistema operacional', 'Sistema operativo'), T('Windows, macOS, Linux, Android, iOS: files, memory, drivers, security', 'Windows, macOS, Linux, Android, iOS: arquivos, memória, drivers, segurança', 'Windows, macOS, Linux, Android, iOS: archivos, memoria, controladores, seguridad'), 'teal'),
             (T('Firmware', 'Firmware', 'Firmware'), T('UEFI/BIOS: wakes the hardware and starts the OS', 'UEFI/BIOS: acorda o hardware e inicia o SO', 'UEFI/BIOS: despierta el hardware e inicia el SO'), 'amber'),
             (T('Hardware', 'Hardware', 'Hardware'), T('CPU, memory, storage, network, screen, keyboard', 'CPU, memória, armazenamento, rede, tela, teclado', 'CPU, memoria, almacenamiento, red, pantalla, teclado'), 'rose')]}
    W, H = 760, 430; b = text(W / 2, 32, t['title'], 20, 700)
    for i, (name, desc, col) in enumerate(t['rows']):
        y = 56 + i * 72; inset = i * 14
        b += box(40 + inset, y, W - 80 - 2 * inset, 60, col) + text(60 + inset, y + 26, name[L], 18, 700, anchor='start') + text(60 + inset, y + 48, desc[L], 14, 400, MUTED, 'start')
    b += arrow(W - 24, 70, W - 24, 400) + text(W - 32, 420, T('closer to the metal', 'mais perto do hardware', 'más cerca del hardware')[L], 12, 500, MUTED, 'end')
    return svg(W, H + 10, b, t['title'])

def ch01_ipos(L):
    title = T('Input, processing, output and storage', 'Entrada, processamento, saída e armazenamento', 'Entrada, procesamiento, salida y almacenamiento')[L]
    W, H = 780, 330; b = text(W / 2, 30, title, 20, 700)
    cols = [(T('Input', 'Entrada', 'Entrada'), T('keyboard\nmouse, touch\nmicrophone\ncamera, scanner\nnetwork', 'teclado\nmouse, toque\nmicrofone\ncâmera, scanner\nrede', 'teclado\nmouse, táctil\nmicrófono\ncámara, escáner\nred'), 'blue', 30),
            (T('Processing', 'Processamento', 'Procesamiento'), T('CPU runs\ninstructions\nGPU draws\nand computes\nRAM holds work', 'CPU executa\ninstruções\nGPU desenha\ne calcula\nRAM guarda o trabalho', 'CPU ejecuta\ninstrucciones\nGPU dibuja\ny calcula\nRAM guarda el trabajo'), 'teal', 290),
            (T('Output', 'Saída', 'Salida'), T('screen\nspeakers\nprinter\nnetwork\nvibration', 'tela\nalto-falantes\nimpressora\nrede\nvibração', 'pantalla\naltavoces\nimpresora\nred\nvibración'), 'amber', 550)]
    for name, items, col, x in cols:
        b += box(x, 56, 200, 170, col) + text(x + 100, 86, name[L], 18, 700) + text(x + 100, 116, items[L], 14, 400, MUTED)
    b += arrow(232, 140, 286, 140) + arrow(492, 140, 546, 140)
    b += box(250, 256, 280, 56, 'slate') + text(390, 280, T('Storage', 'Armazenamento', 'Almacenamiento')[L], 17, 700) + text(390, 301, T('SSD, HDD, USB, cloud: keeps data when power is off', 'SSD, HD, USB, nuvem: guarda dados sem energia', 'SSD, HDD, USB, nube: guarda datos sin energía')[L], 12.5, 400, MUTED)
    b += f"<line x1='370' y1='228' x2='370' y2='252' stroke='{MUTED}' stroke-width='2.2' marker-end='url(#ar)'/><line x1='410' y1='254' x2='410' y2='230' stroke='{MUTED}' stroke-width='2.2' marker-end='url(#ar)'/>"
    return svg(W, H, b, title)

def ch01_binary(L):
    title = T('One byte: eight bits that mean the number 65 and the letter "A"', 'Um byte: oito bits que significam o número 65 e a letra "A"', 'Un byte: ocho bits que significan el número 65 y la letra "A"')[L]
    W, H = 780, 300; b = text(W / 2, 30, title, 18, 700)
    bits = '01000001'; vals = [128, 64, 32, 16, 8, 4, 2, 1]
    for i, (bt, v) in enumerate(zip(bits, vals)):
        x = 70 + i * 82; on = bt == '1'
        b += box(x, 70, 70, 70, 'blue' if on else 'slate', 8) + text(x + 35, 118, bt, 34, 700, C['blue'][1] if on else MUTED, mono=True)
        b += text(x + 35, 164, str(v), 15, 600, INK if on else LINE) + text(x + 35, 60, "2" + "⁷⁶⁵⁴³²¹⁰"[i], 12, 400, MUTED)
    b += text(W / 2, 205, T('64 + 1 = 65', '64 + 1 = 65', '64 + 1 = 65')[L], 22, 700, C['teal'][1])
    b += text(W / 2, 236, T('In ASCII and UTF-8, 65 is the letter "A". In hexadecimal it is 0x41.', 'Em ASCII e UTF-8, 65 é a letra "A". Em hexadecimal é 0x41.', 'En ASCII y UTF-8, 65 es la letra "A". En hexadecimal es 0x41.')[L], 15, 400, MUTED)
    b += text(W / 2, 266, T('Same bits, different meaning: the program decides how to read them.', 'Mesmos bits, outro significado: o programa decide como ler.', 'Mismos bits, otro significado: el programa decide cómo leerlos.')[L], 15, 500)
    return svg(W, H, b, title)

def ch01_cpu(L):
    title = T('The instruction cycle: fetch, decode, execute, store', 'O ciclo de instrução: buscar, decodificar, executar, gravar', 'El ciclo de instrucción: buscar, decodificar, ejecutar, guardar')[L]
    W, H = 780, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 440, 320, 'slate', 14) + text(250, 88, 'CPU', 20, 800)
    steps = [(T('1. Fetch', '1. Buscar', '1. Buscar'), T('get the next instruction', 'pega a próxima instrução', 'trae la siguiente instrucción'), 'blue', 60, 110),
             (T('2. Decode', '2. Decodificar', '2. Decodificar'), T('control unit works out what it means', 'a unidade de controle entende o que é', 'la unidad de control entiende qué es'), 'violet', 260, 110),
             (T('3. Execute', '3. Executar', '3. Ejecutar'), T('ALU adds, compares, moves', 'a ULA soma, compara, move', 'la ALU suma, compara, mueve'), 'teal', 260, 250),
             (T('4. Store', '4. Gravar', '4. Guardar'), T('result to a register or memory', 'resultado num registrador ou memória', 'resultado en un registro o memoria'), 'amber', 60, 250)]
    for name, d, col, x, y in steps:
        b += box(x, y, 180, 96, col) + text(x + 90, y + 32, name[L], 17, 700) + text(x + 90, y + 56, d[L], 12.5, 400, MUTED, wrapn=24)
    b += arrow(242, 158, 256, 158) + arrow(350, 208, 350, 246) + arrow(258, 298, 244, 298) + arrow(150, 246, 150, 210)
    b += box(510, 60, 240, 140, 'green') + text(630, 92, 'RAM', 19, 800) + text(630, 120, T('program instructions\nand data waiting\nto be used', 'instruções do programa\ne dados esperando\npara serem usados', 'instrucciones del programa\ny datos esperando\nser usados')[L], 13.5, 400, MUTED)
    b += box(500, 230, 260, 150, 'rose') + text(630, 262, T('Inside the CPU', 'Dentro da CPU', 'Dentro de la CPU')[L], 16, 700) + text(630, 290, T('registers: tiny, fastest\ncache L1, L2, L3: fast copies\nclock: billions of ticks/s (GHz)\ncores: several cycles at once', 'registradores: mínimos, os mais rápidos\ncache L1, L2, L3: cópias rápidas\nclock: bilhões de pulsos/s (GHz)\nnúcleos: vários ciclos ao mesmo tempo', 'registros: mínimos, los más rápidos\ncaché L1, L2, L3: copias rápidas\nreloj: miles de millones de pulsos/s (GHz)\nnúcleos: varios ciclos a la vez')[L], 11.5, 400, MUTED)
    b += f"<line x1='472' y1='130' x2='506' y2='130' stroke='{MUTED}' stroke-width='2.2' marker-end='url(#ar)' marker-start='url(#ar)'/>"
    return svg(W, H, b, title)

def ch01_pyramid(L):
    title = T('The memory and storage hierarchy', 'A hierarquia de memória e armazenamento', 'La jerarquía de memoria y almacenamiento')[L]
    W, H = 780, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [(T('Registers', 'Registradores', 'Registros'), T('bytes · under 1 ns', 'bytes · menos de 1 ns', 'bytes · menos de 1 ns'), 'rose'),
            (T('CPU cache (L1–L3)', 'Cache da CPU (L1–L3)', 'Caché de CPU (L1–L3)'), T('KB to MB · ~1–15 ns', 'KB a MB · ~1–15 ns', 'KB a MB · ~1–15 ns'), 'amber'),
            ('RAM', T('8–64 GB in a PC · ~70–100 ns · lost at power-off', '8–64 GB num PC · ~70–100 ns · some ao desligar', '8–64 GB en una PC · ~70–100 ns · se pierde al apagar'), 'green'),
            (T('SSD (NVMe/SATA)', 'SSD (NVMe/SATA)', 'SSD (NVMe/SATA)'), T('256 GB–4 TB · ~20–100 µs · kept at power-off', '256 GB–4 TB · ~20–100 µs · fica sem energia', '256 GB–4 TB · ~20–100 µs · se conserva sin energía'), 'teal'),
            (T('Hard disk', 'Disco rígido', 'Disco duro'), T('1–24 TB · ~5–10 ms', '1–24 TB · ~5–10 ms', '1–24 TB · ~5–10 ms'), 'blue'),
            (T('Network, cloud, tape', 'Rede, nuvem, fita', 'Red, nube, cinta'), T('practically unlimited · ms to hours', 'praticamente ilimitado · ms a horas', 'prácticamente ilimitado · ms a horas'), 'violet')]
    n = len(rows)
    for i, (name, d, col) in enumerate(rows):
        y = 52 + i * 58; half = 56 + i * 38; cx = 260
        f, s = C[col]; b += f"<polygon points='{cx - half},{y + 52} {cx - half + 26},{y} {cx + half - 26},{y} {cx + half},{y + 52}' fill='{f}' stroke='{s}' stroke-width='2'/>"
        nm = name[L] if isinstance(name, dict) else name
        b += text(cx, y + 32, nm, 15, 700) + text(cx + 270, y + 22, d[L].replace(' · ', '\n'), 12.5, 400, MUTED, 'start')
    b += arrow(20, 390, 20, 60) + text(30, 404, T('faster, smaller, costlier per GB', 'mais rápido, menor, mais caro por GB', 'más rápido, más chico, más caro por GB')[L], 12, 600, MUTED, 'start')
    return svg(W, H, b, title)

def ch01_boot(L):
    title = T('What happens when you press the power button', 'O que acontece quando você aperta o botão de ligar', 'Qué pasa cuando presionas el botón de encendido')[L]
    W, H = 780, 270; b = text(W / 2, 30, title, 19, 700)
    steps = [(T('Power', 'Energia', 'Energía'), T('PSU sends\n"power good"', 'fonte envia\n"power good"', 'fuente envía\n"power good"'), 'rose'),
             ('POST', T('firmware tests\nCPU, RAM, video', 'firmware testa\nCPU, RAM, vídeo', 'firmware prueba\nCPU, RAM, video'), 'amber'),
             ('UEFI', T('finds the boot\ndrive, checks\nSecure Boot', 'acha o disco de\nboot, confere o\nSecure Boot', 'encuentra el disco\nde arranque, revisa\nSecure Boot'), 'green'),
             (T('Boot loader', 'Gerenciador', 'Cargador'), T('Windows Boot\nManager or GRUB', 'Windows Boot\nManager ou GRUB', 'Windows Boot\nManager o GRUB'), 'teal'),
             (T('Kernel', 'Kernel', 'Kernel'), T('loads drivers,\nstarts services', 'carrega drivers,\ninicia serviços', 'carga controladores,\ninicia servicios'), 'blue'),
             (T('Sign-in', 'Login', 'Inicio de sesión'), T('desktop and\nyour apps', 'área de trabalho\ne seus apps', 'escritorio y\ntus apps'), 'violet')]
    for i, (name, d, col) in enumerate(steps):
        x = 20 + i * 126; nm = name[L] if isinstance(name, dict) else name
        b += box(x, 60, 112, 170, col) + text(x + 56, 92, nm, 15 if len(nm) <= 11 else 12.5, 700, wrapn=13) + text(x + 56, 124 + (14 if len(nm) > 13 else 0), d[L], 12, 400, MUTED)
        if i < len(steps) - 1: b += arrow(x + 113, 145, x + 125, 145)
    b += text(W / 2, 258, T('A failure at each step has its own clues: no lights, beep codes, "no boot device", a blue screen, or a slow sign-in.', 'Cada etapa que falha deixa pistas próprias: nenhuma luz, bipes, "no boot device", tela azul ou login lento.', 'Cada etapa que falla deja sus propias pistas: sin luces, pitidos, "no boot device", pantalla azul o un inicio lento.')[L], 13, 500, MUTED)
    return svg(W, H, b, title)

FIGS = {'ch01-layers': ch01_layers, 'ch01-ipos': ch01_ipos, 'ch01-binary': ch01_binary, 'ch01-cpu': ch01_cpu, 'ch01-pyramid': ch01_pyramid, 'ch01-boot': ch01_boot}

# ---------------------------------------------------------------- Chapter 2 figures
def ch02_mobo(L):
    title = T('Parts of a modern ATX motherboard', 'Partes de uma placa-mãe ATX moderna', 'Partes de una placa base ATX moderna')[L]
    W, H = 780, 560; b = text(W / 2, 28, title, 19, 700)
    b += f"<rect x='150' y='50' width='480' height='490' rx='10' fill='#ecfdf5' stroke='#15803d' stroke-width='2.5'/>"
    parts = [  # x, y, w, h, color, label
        (170, 70, 150, 60, 'slate', T('Rear I/O', 'Painel traseiro', 'Panel trasero')),
        (340, 80, 150, 130, 'blue', T('CPU socket', 'Soquete da CPU', 'Zócalo de CPU')),
        (510, 70, 100, 30, 'amber', T('CPU 8-pin', 'CPU 8 pinos', 'CPU 8 pines')),
        (510, 110, 20, 200, 'violet', ''), (538, 110, 20, 200, 'violet', ''), (566, 110, 20, 200, 'violet', ''), (594, 110, 20, 200, 'violet', ''),
        (300, 70, 30, 150, 'rose', 'VRM'),
        (612, 320, 14, 120, 'amber', ''),
        (170, 250, 300, 22, 'teal', T('PCIe x16 (from CPU)', 'PCIe x16 (da CPU)', 'PCIe x16 (de la CPU)')),
        (230, 290, 200, 40, 'slate', T('M.2 slot', 'Slot M.2', 'Ranura M.2')),
        (170, 350, 300, 22, 'teal', T('PCIe x16 size (often x4)', 'PCIe tamanho x16 (muitas vezes x4)', 'PCIe tamaño x16 (a menudo x4)')),
        (170, 400, 120, 22, 'teal', 'PCIe x1'),
        (420, 390, 110, 80, 'green', T('Chipset', 'Chipset', 'Chipset')),
        (550, 450, 60, 70, 'blue', 'SATA'),
        (330, 450, 60, 60, 'slate', 'CMOS'),
        (170, 480, 140, 40, 'amber', T('Front panel, USB, fans', 'Painel frontal, USB, fans', 'Panel frontal, USB, ventiladores')),
    ]
    for x, y, w, h, col, lab in parts:
        b += box(x, y, w, h, col, 6)
        if lab:
            lb = lab[L] if isinstance(lab, dict) else lab
            if w < 40: continue
            b += text(x + w / 2, y + h / 2 + 5, lb, 11.5 if w < 130 else 13, 600, INK, wrapn=18 if w < 160 else 34)
    b += f"<circle cx='360' cy='480' r='14' fill='#e2e8f0' stroke='#475569' stroke-width='2'/>"
    labels = [(650, 210, T('Memory slots (DIMM)', 'Slots de memória (DIMM)', 'Ranuras de memoria (DIMM)'), 600), (650, 380, T('24-pin ATX power', 'Energia ATX 24 pinos', 'Energía ATX 24 pines'), 626), (20, 140, T('VRM: turns 12 V into ~1 V for the CPU', 'VRM: transforma 12 V em ~1 V para a CPU', 'VRM: convierte 12 V en ~1 V para la CPU'), 300), (20, 474, T('CMOS battery (CR2032)', 'Bateria do CMOS (CR2032)', 'Pila del CMOS (CR2032)'), 346)]
    for x, y, lab, tx in labels:
        b += text(x, y, lab[L], 12.5, 600, MUTED, 'start' if x > 600 else 'start', wrapn=18)
        b += f"<line x1='{x + (0 if x > 600 else 125)}' y1='{y - 4}' x2='{tx}' y2='{y - 4 if x > 600 else (y - 4)}' stroke='{LINE}' stroke-width='1.5' stroke-dasharray='4 3'/>"
    return svg(W, H, b, title)

def ch02_formfactors(L):
    title = T('Motherboard form factors, to scale', 'Formatos de placa-mãe, em escala', 'Formatos de placa base, a escala')[L]
    W, H = 780, 380; b = text(W / 2, 28, title, 19, 700); k = 0.93
    boards = [('ATX', 305, 244, 'blue', '305 × 244 mm'), ('microATX', 244, 244, 'teal', '244 × 244 mm'), ('Mini-ITX', 170, 170, 'amber', '170 × 170 mm')]
    x = 24
    for name, w, h, col, dims in boards:
        bw, bh = w * k, h * k
        b += box(x, 340 - bh, bw, bh, col, 6) + text(x + bw / 2, 340 - bh / 2, name, 18, 800) + text(x + bw / 2, 340 - bh / 2 + 22, dims, 12.5, 500, MUTED)
        x += bw + 28
    b += text(W / 2, 368, T('A smaller board fits in a bigger case, never the other way round.', 'Placa menor cabe em gabinete maior, nunca o contrário.', 'Una placa menor cabe en un gabinete mayor, nunca al revés.')[L], 13, 500, MUTED)
    return svg(W, H, b, title)

def ch02_pcie(L):
    title = T('PCIe bandwidth per direction (GB/s)', 'Banda do PCIe por sentido (GB/s)', 'Ancho de banda PCIe por sentido (GB/s)')[L]
    W, H = 780, 340; b = text(W / 2, 28, title, 19, 700)
    gens = [('3.0', 1, 4, 16), ('4.0', 2, 8, 32), ('5.0', 4, 16, 63), ('6.0', 8, 30, 121)]
    cols = [('x1', 'slate'), ('x4', 'teal'), ('x16', 'blue')]
    base, scale = 300, 1.9
    for i, (g, a, c, d) in enumerate(gens):
        gx = 70 + i * 175
        for j, (val, (lab, col)) in enumerate(zip((a, c, d), cols)):
            h = max(4, val * scale); x = gx + j * 46
            f, s2 = C[col]; b += f"<rect x='{x}' y='{base - h}' width='40' height='{h}' fill='{f}' stroke='{s2}' stroke-width='2' rx='3'/>"
            b += text(x + 20, base - h - 6, str(val), 12, 700) + text(x + 20, base + 16, lab, 11.5, 600, MUTED)
        b += text(gx + 66, base + 38, 'PCIe ' + g, 14, 700)
    b += f"<line x1='50' y1='{base}' x2='740' y2='{base}' stroke='{LINE}' stroke-width='1.5'/>"
    return svg(W, H, b, title)

def ch02_cpuname(L):
    title = T('Reading processor model names', 'Lendo nomes de processadores', 'Cómo leer nombres de procesadores')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    rows = [(70, 'Intel Core Ultra', ' 7 ', '2', '65', 'K', [T('brand', 'marca', 'marca'), T('tier', 'nível', 'nivel'), T('series', 'série', 'serie'), T('model', 'modelo', 'modelo'), T('K = unlocked\nF = no graphics', 'K = desbloqueado\nF = sem vídeo', 'K = desbloqueado\nF = sin gráficos')]),
            (200, 'AMD Ryzen', ' 7 ', '9', '700', 'X3D', [T('brand', 'marca', 'marca'), T('tier', 'nível', 'nivel'), T('gen.', 'geração', 'gen.'), T('model', 'modelo', 'modelo'), T('X3D = big cache\nG = graphics', 'X3D = cache grande\nG = vídeo forte', 'X3D = caché grande\nG = gráficos')])]
    for y, brand, tier, gen, model, suf, labs in rows:
        parts = [(brand, 'slate', 200), (tier.strip(), 'blue', 50), (gen, 'teal', 50), (model, 'amber', 70), (suf, 'rose', 90)]
        x = 60
        for (txt, col, w), lab in zip(parts, labs):
            b += box(x, y, w, 50, col, 6) + text(x + w / 2, y + 33, txt, 20, 800, mono=True)
            b += text(x + w / 2, y + 72, lab[L], 12, 500, MUTED)
            x += w + 14
    return svg(W, H, b, title)

def ch02_install(L):
    title = T('Installing a CPU and cooler', 'Instalando CPU e cooler', 'Instalar CPU y disipador')[L]
    W, H = 780, 250; b = text(W / 2, 28, title, 19, 700)
    steps = [T('Ground yourself (ESD strap)', 'Aterre-se (pulseira ESD)', 'Conéctate a tierra (pulsera ESD)'), T('Open the socket lever', 'Abra a alavanca do soquete', 'Abre la palanca del zócalo'), T('Match the triangle, lower straight down', 'Alinhe o triângulo, desça reto', 'Alinea el triángulo, baja recto'), T('Close the lever', 'Feche a alavanca', 'Cierra la palanca'), T('Pea-sized thermal paste', 'Pasta térmica do tamanho de uma ervilha', 'Pasta térmica del tamaño de un guisante'), T('Mount cooler in a cross pattern; fan to CPU_FAN', 'Fixe o cooler em X; fan no CPU_FAN', 'Fija el disipador en cruz; ventilador a CPU_FAN')]
    cols = ['rose', 'amber', 'blue', 'teal', 'violet', 'green']
    for i, (st, col) in enumerate(zip(steps, cols)):
        x = 18 + i * 126
        b += box(x, 60, 114, 150, col) + f"<circle cx='{x + 57}' cy='88' r='16' fill='#fff' stroke='{C[col][1]}' stroke-width='2'/>" + text(x + 57, 94, str(i + 1), 16, 800, C[col][1])
        b += text(x + 57, 130, st[L], 12.5, 500, INK, wrapn=14)
        if i < 5: b += arrow(x + 115, 135, x + 125, 135)
    b += text(W / 2, 238, T('Never press or slide the CPU into place. Bent socket pins are the most expensive mistake.', 'Nunca pressione nem arraste a CPU. Pino entortado no soquete é o erro mais caro.', 'Nunca presiones ni deslices la CPU. Un pin doblado en el zócalo es el error más caro.')[L], 13, 600, C['rose'][1])
    return svg(W, H, b, title)

def ch02_dimm(L):
    title = T('DDR4 and DDR5 are keyed differently', 'DDR4 e DDR5 têm chanfros diferentes', 'DDR4 y DDR5 tienen muescas distintas')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    def stick(y, label, notch, col, sub):
        out = f"<rect x='60' y='{y}' width='600' height='80' rx='4' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='2'/>"
        for i in range(8): out += f"<rect x='{90 + i * 68}' y='{y + 12}' width='50' height='36' rx='3' fill='#334155'/>"
        out += f"<rect x='60' y='{y + 62}' width='600' height='18' fill='#fcd34d' opacity='.7'/>"
        out += f"<rect x='{notch - 6}' y='{y + 60}' width='12' height='22' fill='#fff'/>"
        out += text(680, y + 35, label, 17, 800, anchor='start') + text(680, y + 56, sub, 11.5, 500, MUTED, 'start', wrapn=14)
        return out
    b += stick(60, 'DDR4', 60 + 600 * 0.52, 'blue', T('288 pins, 1.2 V', '288 pinos, 1,2 V', '288 pines, 1,2 V')[L])
    b += stick(190, 'DDR5', 60 + 600 * 0.49, 'teal', T('288 pins, 1.1 V, PMIC on module', '288 pinos, 1,1 V, PMIC no módulo', '288 pines, 1,1 V, PMIC en el módulo')[L])
    b += text(370, 305, T('The notch sits in a different place, so the wrong generation will not go in. Never force it.', 'O chanfro fica em outro lugar, então a geração errada não entra. Nunca force.', 'La muesca está en otro lugar, así que la generación equivocada no entra. Nunca la fuerces.')[L], 13, 600, MUTED)
    return svg(W, H, b, title)

def ch02_channels(L):
    title = T('Two sticks, dual channel: use slots A2 and B2', 'Dois pentes em dual channel: use os slots A2 e B2', 'Dos módulos en doble canal: usa las ranuras A2 y B2')[L]
    W, H = 780, 300; b = text(W / 2, 28, title, 19, 700)
    b += box(40, 70, 170, 170, 'slate') + text(125, 160, 'CPU', 22, 800) + text(125, 184, T('memory controller', 'controlador de memória', 'controlador de memoria')[L], 12, 500, MUTED)
    slots = [('A1', False), ('A2', True), ('B1', False), ('B2', True)]
    for i, (n, filled) in enumerate(slots):
        x = 300 + i * 100; col = 'teal' if filled else 'slate'
        b += box(x, 60, 40, 200, col, 4) + text(x + 20, 284, n, 14, 700)
        if filled: b += text(x + 20, 165, '16 GB', 11, 700, C['teal'][1])
    b += f"<line x1='212' y1='120' x2='296' y2='120' stroke='{C['blue'][1]}' stroke-width='3'/>" + text(254, 112, T('channel A', 'canal A', 'canal A')[L], 11, 700, C['blue'][1])
    b += f"<line x1='212' y1='200' x2='296' y2='200' stroke='{C['amber'][1]}' stroke-width='3'/>" + text(254, 222, T('channel B', 'canal B', 'canal B')[L], 11, 700, C['amber'][1])
    b += text(500, 306, T('Check the manual: some boards label the slots differently.', 'Confira o manual: algumas placas nomeiam os slots de outro jeito.', 'Revisa el manual: algunas placas nombran las ranuras de otra forma.')[L], 12.5, 500, MUTED)
    return svg(W, H + 20, b, title)

def ch02_nopost(L):
    title = T('No POST? Follow the debug LEDs', 'Sem POST? Siga os LEDs de diagnóstico', '¿Sin POST? Sigue los LED de diagnóstico')[L]
    W, H = 780, 360; b = text(W / 2, 28, title, 19, 700)
    leds = [('CPU', 'rose', T('CPU seated? 8-pin EPS power? Supported by this firmware?', 'CPU encaixada? Energia EPS 8 pinos? Firmware suporta?', '¿CPU asentada? ¿Energía EPS de 8 pines? ¿El firmware la soporta?')),
            ('DRAM', 'amber', T('Wait for training. Reseat. One stick in A2. Clear CMOS.', 'Espere o treinamento. Reencaixe. Um pente no A2. Limpe o CMOS.', 'Espera el entrenamiento. Reasienta. Un módulo en A2. Borra el CMOS.')),
            ('VGA', 'blue', T('Monitor on the right port? Card seated and powered?', 'Monitor na porta certa? Placa encaixada e alimentada?', '¿Monitor en el puerto correcto? ¿Tarjeta asentada y con energía?')),
            ('BOOT', 'teal', T('Firmware works: check boot drive and boot order.', 'O firmware funciona: confira o disco e a ordem de boot.', 'El firmware funciona: revisa el disco y el orden de arranque.'))]
    for i, (led, col, tip) in enumerate(leds):
        y = 60 + i * 72
        b += f"<circle cx='70' cy='{y + 26}' r='14' fill='{C[col][1]}'/>" + text(110, y + 32, led, 17, 800, anchor='start')
        b += box(190, y, 560, 54, col, 8) + text(206, y + 32, tip[L], 13.5, 500, INK, 'start')
    b += text(W / 2, 352, T('The LED that stays lit shows where startup stopped. Strip to minimum and swap known-good parts.', 'O LED que fica aceso mostra onde a inicialização parou. Reduza ao mínimo e troque por peças boas.', 'El LED que queda encendido muestra dónde se detuvo el arranque. Reduce al mínimo y cambia por piezas buenas.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

FIGS.update({'ch02-mobo': ch02_mobo, 'ch02-formfactors': ch02_formfactors, 'ch02-pcie': ch02_pcie, 'ch02-cpuname': ch02_cpuname, 'ch02-install': ch02_install, 'ch02-dimm': ch02_dimm, 'ch02-channels': ch02_channels, 'ch02-nopost': ch02_nopost})

def ch02_platform(L):
    title = T('CPU and chipset: who connects what', 'CPU e chipset: quem conecta o quê', 'CPU y chipset: quién conecta qué')[L]
    W, H = 780, 420; b = text(W / 2, 28, title, 19, 700)
    b += box(300, 60, 180, 110, 'blue') + text(390, 110, 'CPU', 22, 800) + text(390, 134, T('memory controller + fast PCIe', 'controlador de memória + PCIe rápido', 'controlador de memoria + PCIe rápido')[L], 11.5, 500, MUTED, wrapn=22)
    b += box(300, 260, 180, 90, 'green') + text(390, 300, 'Chipset', 20, 800) + text(390, 322, T('extra ports and slots', 'portas e slots extras', 'puertos y ranuras extra')[L], 11.5, 500, MUTED)
    b += f"<line x1='390' y1='172' x2='390' y2='258' stroke='{C['rose'][1]}' stroke-width='5'/>" + text(400, 220, T('one shared link (DMI / PCIe x4)', 'um link compartilhado (DMI / PCIe x4)', 'un enlace compartido (DMI / PCIe x4)')[L], 12, 700, C['rose'][1], 'start')
    left = [(60, 'violet', T('Memory (DDR5)', 'Memória (DDR5)', 'Memoria (DDR5)')), (120, 'teal', T('Graphics x16', 'Placa de vídeo x16', 'Gráfica x16')), (180, 'amber', T('M.2 SSD x4 (fastest)', 'SSD M.2 x4 (mais rápido)', 'SSD M.2 x4 (más rápido)'))]
    for y, col, lab in left:
        b += box(40, y, 190, 44, col, 6) + text(135, y + 27, lab[L], 13, 600)
        b += arrow(232, y + 22, 298, min(max(y + 22, 80), 160))
    right = [(240, T('More M.2 slots', 'Mais slots M.2', 'Más ranuras M.2')), (290, 'SATA'), (340, T('USB, network, Wi-Fi, audio', 'USB, rede, Wi-Fi, áudio', 'USB, red, Wi-Fi, audio'))]
    for y, lab in right:
        lb = lab[L] if isinstance(lab, dict) else lab
        b += box(550, y, 200, 40, 'slate', 6) + text(650, y + 25, lb, 12.5, 600)
        b += arrow(548, y + 20, 482, min(max(y + 20, 275), 335))
    b += text(W / 2, 410, T('Put the main SSD in a CPU-connected slot; the manual shows which one.', 'Coloque o SSD principal no slot ligado à CPU; o manual mostra qual.', 'Pon el SSD principal en la ranura conectada a la CPU; el manual indica cuál.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch02_cache(L):
    title = T('Cache and memory: speed versus size', 'Cache e memória: velocidade versus tamanho', 'Caché y memoria: velocidad frente a tamaño')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    lv = [('L1', 'rose', T('~48 KB per core', '~48 KB por núcleo', '~48 KB por núcleo'), '~1 ns'), ('L2', 'amber', T('1–3 MB per core', '1–3 MB por núcleo', '1–3 MB por núcleo'), '~4 ns'), ('L3', 'teal', T('30–100+ MB shared', '30–100+ MB compartilhado', '30–100+ MB compartida'), '~10–15 ns'), ('RAM', 'blue', T('16–128 GB', '16–128 GB', '16–128 GB'), '~70–90 ns'), ('SSD', 'slate', T('1–4 TB', '1–4 TB', '1–4 TB'), '~50,000+ ns')]
    for i, (n, col, size, lat) in enumerate(lv):
        w = 300 + i * 90; x = (W - w) / 2; y = 52 + i * 52
        b += box(x, y, w, 44, col, 6) + text(x + 30, y + 28, n, 15, 800) + text(x + w / 2 + 20, y + 28, size[L] + ' · ' + lat, 12, 500, INK)
    b += text(W / 2, 322, T('Typical figures for a 2026 desktop. Each step down is bigger and slower.', 'Valores típicos de um desktop de 2026. Cada nível abaixo é maior e mais lento.', 'Valores típicos de un equipo de 2026. Cada nivel inferior es más grande y más lento.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch02_soc(L):
    title = T('A system on a chip (SoC)', 'Um sistema em um chip (SoC)', 'Un sistema en un chip (SoC)')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    b += f"<rect x='140' y='50' width='500' height='250' rx='16' fill='#f8fafc' stroke='#475569' stroke-width='2.5'/>"
    parts = [(160, 70, 140, 90, 'blue', T('P-cores', 'Núcleos P', 'Núcleos P')), (310, 70, 110, 90, 'teal', T('E-cores', 'Núcleos E', 'Núcleos E')), (430, 70, 190, 90, 'violet', 'GPU'),
             (160, 170, 110, 50, 'amber', 'NPU'), (280, 170, 140, 50, 'green', T('Media engine', 'Mídia (vídeo)', 'Motor multimedia')), (430, 170, 190, 50, 'rose', T('Security processor', 'Processador de segurança', 'Procesador de seguridad')),
             (160, 230, 460, 54, 'slate', T('Memory (LPDDR5X) in the same package', 'Memória (LPDDR5X) no mesmo encapsulamento', 'Memoria (LPDDR5X) en el mismo encapsulado'))]
    for x, y, w, h, col, lab in parts:
        lb = lab[L] if isinstance(lab, dict) else lab
        b += box(x, y, w, h, col, 6) + text(x + w / 2, y + h / 2 + 5, lb, 13.5, 700, wrapn=20)
    b += text(W / 2, 320, T('Efficient and fast, but nothing inside can be upgraded later.', 'Eficiente e rápido, mas nada aqui dentro pode ser trocado depois.', 'Eficiente y rápido, pero nada de lo que hay dentro se puede ampliar después.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

FIGS.update({'ch02-platform': ch02_platform, 'ch02-cache': ch02_cache, 'ch02-soc': ch02_soc})

# ---------------------------------------------------------------- Chapter 3 figures
def ch03_hdd(L):
    title = T('Inside a hard disk drive', 'Por dentro de um HD', 'Dentro de un disco duro')[L]
    W, H = 780, 380; b = text(W / 2, 28, title, 19, 700)
    b += f"<rect x='120' y='50' width='420' height='310' rx='18' fill='#f1f5f9' stroke='#475569' stroke-width='2.5'/>"
    b += f"<circle cx='300' cy='200' r='130' fill='#cbd5e1' stroke='#64748b' stroke-width='2'/><circle cx='300' cy='200' r='100' fill='none' stroke='#94a3b8' stroke-dasharray='3 4'/><circle cx='300' cy='200' r='70' fill='none' stroke='#94a3b8' stroke-dasharray='3 4'/><circle cx='300' cy='200' r='22' fill='#475569'/>"
    b += f"<line x1='490' y1='320' x2='360' y2='130' stroke='{C['amber'][1]}' stroke-width='10' stroke-linecap='round'/><circle cx='490' cy='320' r='16' fill='{C['amber'][1]}'/><rect x='350' y='118' width='16' height='16' fill='{C['rose'][1]}'/>"
    labels = [(250, T('Platter (spins at 5,400–7,200 rpm)', 'Prato (gira a 5.400–7.200 rpm)', 'Plato (gira a 5400–7200 rpm)'), 175, 'start', 600, 90),
              (126, T('Read/write head', 'Cabeça de leitura/gravação', 'Cabezal de lectura/escritura'), 600, 'start', 368, 126),
              (320, T('Actuator arm', 'Braço atuador', 'Brazo actuador'), 600, 'start', 505, 320),
              (200, T('Spindle motor', 'Motor do eixo', 'Motor del eje'), 600, 'start', 322, 200)]
    for y, lab, x, anc, tx, ty in labels:
        b += text(x, y, lab[L], 13, 600, INK, anc, wrapn=22) + f"<line x1='{x - 6}' y1='{y - 4}' x2='{tx}' y2='{ty}' stroke='{LINE}' stroke-width='1.5' stroke-dasharray='4 3'/>"
    b += text(600, 86, T('Tracks', 'Trilhas', 'Pistas')[L], 13, 600, INK, 'start') + f"<line x1='594' y1='82' x2='392' y2='150' stroke='{LINE}' stroke-width='1.5' stroke-dasharray='4 3'/>"
    return svg(W, H, b, title)

def ch03_ssd(L):
    title = T('Inside an NVMe SSD', 'Por dentro de um SSD NVMe', 'Dentro de un SSD NVMe')[L]
    W, H = 780, 300; b = text(W / 2, 28, title, 19, 700)
    b += f"<rect x='40' y='70' width='700' height='150' rx='8' fill='#14532d' opacity='.12' stroke='#15803d' stroke-width='2'/>"
    b += f"<rect x='40' y='100' width='26' height='90' fill='#fcd34d'/>" + text(53, 240, T('M.2 connector', 'Conector M.2', 'Conector M.2')[L], 12, 600)
    b += box(90, 95, 130, 100, 'blue', 6) + text(155, 140, T('Controller', 'Controlador', 'Controlador')[L], 14, 800) + text(155, 160, T('wear leveling, ECC', 'nivelamento, ECC', 'nivelación, ECC')[L], 11, 500, MUTED)
    b += box(240, 110, 70, 70, 'teal', 6) + text(275, 150, 'DRAM', 13, 700)
    for i in range(4):
        b += box(330 + i * 98, 95, 86, 100, 'slate', 6) + text(373 + i * 98, 150, 'NAND', 13, 700)
    b += text(526, 240, T('NAND flash chips (TLC or QLC)', 'Chips de memória flash NAND (TLC ou QLC)', 'Chips de memoria flash NAND (TLC o QLC)')[L], 12.5, 600)
    b += text(275, 240, T('map cache', 'cache do mapa', 'caché del mapa')[L], 12, 600)
    b += text(W / 2, 285, T('No moving parts: silent, shock-resistant, responds in microseconds.', 'Sem partes móveis: silencioso, resistente a impactos, responde em microssegundos.', 'Sin piezas móviles: silencioso, resistente a golpes, responde en microsegundos.')[L], 13, 600, MUTED)
    return svg(W, H, b, title)

def ch03_speed(L):
    title = T('Random 4K read: operations per second (log scale)', 'Leitura aleatória 4K: operações por segundo (escala log)', 'Lectura aleatoria 4K: operaciones por segundo (escala log)')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    import math
    rows = [(T('HDD 7,200 rpm', 'HD 7.200 rpm', 'HDD 7200 rpm')[L], 150, 'slate'), ('SATA SSD', 90000, 'teal'), ('NVMe PCIe 4.0', 1000000, 'blue'), ('NVMe PCIe 5.0', 1500000, 'violet')]
    x0, maxw = 220, 500
    for i, (n, v, col) in enumerate(rows):
        y = 60 + i * 58; w = maxw * math.log10(v) / math.log10(2000000)
        f, s2 = C[col]
        b += text(x0 - 10, y + 26, n, 13.5, 700, INK, 'end') + f"<rect x='{x0}' y='{y}' width='{w}' height='38' rx='5' fill='{f}' stroke='{s2}' stroke-width='2'/>" + text(x0 + w + 8, y + 25, f"{v:,}".replace(',', '.' if L != 'en' else ','), 13, 700, s2, 'start')
    b += text(W / 2, 310, T('Each step to the right is ten times more. This is why an SSD feels so much faster.', 'Cada passo para a direita é dez vezes mais. Por isso o SSD parece tão mais rápido.', 'Cada paso a la derecha es diez veces más. Por eso un SSD se siente mucho más rápido.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch03_m2(L):
    title = T('M.2 sizes and keys', 'Tamanhos e chaves M.2', 'Tamaños y muescas M.2')[L]
    W, H = 780, 360; b = text(W / 2, 28, title, 19, 700)
    sizes = [('2230', 30, 'amber'), ('2242', 42, 'teal'), ('2280', 80, 'blue')]
    for i, (n, ln, col) in enumerate(sizes):
        y = 60 + i * 56; w = ln * 5.2
        b += f"<rect x='60' y='{y}' width='{w}' height='38' rx='4' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='2'/><rect x='60' y='{y}' width='10' height='38' fill='#fcd34d'/>"
        b += text(60 + w + 12, y + 25, f"{n}: 22 × {ln} mm", 14, 700, INK, 'start')
    keys = [(T('M key', 'Chave M', 'Muesca M'), T('NVMe PCIe x4 (most SSDs)', 'NVMe PCIe x4 (maioria dos SSDs)', 'NVMe PCIe x4 (la mayoría de SSD)'), [0.72]), (T('B+M key', 'Chave B+M', 'Muesca B+M'), T('Usually M.2 SATA SSD', 'Normalmente SSD M.2 SATA', 'Normalmente SSD M.2 SATA'), [0.25, 0.72]), (T('A+E key', 'Chave A+E', 'Muesca A+E'), T('Wi-Fi / Bluetooth', 'Wi-Fi / Bluetooth', 'Wi-Fi / Bluetooth'), [0.2, 0.55])]
    for i, (k, d, notches) in enumerate(keys):
        x = 60 + i * 240; y = 240
        b += f"<rect x='{x}' y='{y}' width='180' height='30' fill='#fcd34d' stroke='#b45309' stroke-width='1.5'/>"
        for n in notches: b += f"<rect x='{x + 180 * n - 5}' y='{y + 10}' width='10' height='22' fill='#fff'/>"
        b += text(x + 90, y + 54, k[L], 14, 800) + text(x + 90, y + 74, d[L], 12, 500, MUTED, wrapn=26)
    return svg(W, H, b, title)

def ch03_layout(L):
    title = T('A Windows 11 system disk (GPT)', 'Um disco de sistema do Windows 11 (GPT)', 'Un disco de sistema de Windows 11 (GPT)')[L]
    W, H = 780, 270; b = text(W / 2, 28, title, 19, 700)
    parts = [(40, 40, 'rose', 'GPT', T('table', 'tabela', 'tabla')), (82, 90, 'amber', 'EFI', 'FAT32 · 100 MB'), (174, 50, 'slate', 'MSR', '16 MB'), (226, 376, 'blue', 'C: Windows', 'NTFS'), (606, 90, 'teal', T('Recovery', 'Recuperação', 'Recuperación'), 'WinRE'), (700, 40, 'rose', 'GPT', T('backup', 'cópia', 'copia'))]
    for x, w, col, n, sub in parts:
        nn = n[L] if isinstance(n, dict) else n; ss = sub[L] if isinstance(sub, dict) else sub
        b += box(x, 70, w, 90, col, 4) + text(x + w / 2, 110, nn, 13 if w > 60 else 11.5, 800, wrapn=12) + text(x + w / 2, 132, ss, 11, 500, MUTED, wrapn=12)
    b += text(W / 2, 200, T('1. Initialize (GPT)   →   2. Create partitions   →   3. Format with a file system', '1. Inicializar (GPT)   →   2. Criar partições   →   3. Formatar com um sistema de arquivos', '1. Inicializar (GPT)   →   2. Crear particiones   →   3. Formatear con un sistema de archivos')[L], 14, 700)
    b += text(W / 2, 236, T('GPT keeps a backup copy of the partition table at the end of the disk.', 'O GPT guarda uma cópia da tabela de partições no fim do disco.', 'GPT guarda una copia de la tabla de particiones al final del disco.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch03_diskmgmt(L):
    title = T('Reading Disk Management', 'Lendo o Gerenciamento de Disco', 'Cómo leer Administración de discos')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    rows = [(T('Disk 0\nNVMe 931 GB\nOnline', 'Disco 0\nNVMe 931 GB\nOnline', 'Disco 0\nNVMe 931 GB\nEn línea'), [(70, 'amber', T('EFI', 'EFI', 'EFI')), (390, 'blue', T('(C:) NTFS\nHealthy (Boot)', '(C:) NTFS\nÍntegro (Inicialização)', '(C:) NTFS\nCorrecto (Arranque)')), (60, 'teal', T('Recovery', 'Recuper.', 'Recuper.'))]),
            (T('Disk 1\n1.82 TB\nNot Initialized', 'Disco 1\n1,82 TB\nNão inicializado', 'Disco 1\n1,82 TB\nNo inicializado'), [(520, 'slate', T('Unallocated', 'Não alocado', 'No asignado'))]),
            (T('Disk 2\n58 GB\nRemovable', 'Disco 2\n58 GB\nRemovível', 'Disco 2\n58 GB\nExtraíble'), [(520, 'green', T('(E:) exFAT\nHealthy', '(E:) exFAT\nÍntegro', '(E:) exFAT\nCorrecto'))])]
    for i, (hd, parts) in enumerate(rows):
        y = 56 + i * 86
        b += box(30, y, 160, 70, 'slate', 4) + text(110, y + 24, hd[L], 12, 700, wrapn=40)
        x = 200
        for w, col, lab in parts:
            if col == 'slate':
                b += f"<rect x='{x}' y='{y}' width='{w}' height='70' fill='#fff' stroke='#1e293b' stroke-width='2'/><rect x='{x}' y='{y}' width='{w}' height='8' fill='#1e293b'/>"
            else:
                b += f"<rect x='{x}' y='{y}' width='{w}' height='70' fill='#fff' stroke='{C[col][1]}' stroke-width='2'/><rect x='{x}' y='{y}' width='{w}' height='8' fill='{C[col][1]}'/>"
            b += text(x + w / 2, y + 34, lab[L], 12, 600, wrapn=40)
            x += w + 4
    b += text(W / 2, 318, T('Black bar = unallocated. Blue bar = primary partition. Right-click a disk or volume for actions.', 'Barra preta = não alocado. Barra azul = partição primária. Clique com o botão direito para ver as ações.', 'Barra negra = no asignado. Barra azul = partición primaria. Clic derecho para ver las acciones.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch03_raid(L):
    title = T('RAID levels at a glance', 'Níveis de RAID num relance', 'Niveles RAID de un vistazo')[L]
    W, H = 780, 470; b = text(W / 2, 28, title, 19, 700)
    def disk(x, y, blocks):
        o = f"<rect x='{x}' y='{y}' width='58' height='118' rx='8' fill='#f8fafc' stroke='#475569' stroke-width='2'/>"
        for j, (t, col) in enumerate(blocks):
            o += f"<rect x='{x + 6}' y='{y + 8 + j * 27}' width='46' height='22' rx='3' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.5'/>" + text(x + 29, y + 24 + j * 27, t, 11, 700)
        return o
    lv = [
        (40, 50, 'RAID 0', [[('A1', 'blue'), ('A3', 'blue'), ('A5', 'blue'), ('A7', 'blue')], [('A2', 'blue'), ('A4', 'blue'), ('A6', 'blue'), ('A8', 'blue')]], T('Fast, no protection', 'Rápido, sem proteção', 'Rápido, sin protección')),
        (300, 50, 'RAID 1', [[('A1', 'teal'), ('A2', 'teal'), ('A3', 'teal'), ('A4', 'teal')], [('A1', 'teal'), ('A2', 'teal'), ('A3', 'teal'), ('A4', 'teal')]], T('Mirror: 1 can fail', 'Espelho: 1 pode falhar', 'Espejo: puede fallar 1')),
        (540, 50, 'RAID 5', [[('A1', 'blue'), ('B1', 'blue'), ('Cp', 'amber'), ('D1', 'blue')], [('A2', 'blue'), ('Bp', 'amber'), ('C1', 'blue'), ('D2', 'blue')], [('Ap', 'amber'), ('B2', 'blue'), ('C2', 'blue'), ('Dp', 'amber')]], T('Parity: 1 can fail', 'Paridade: 1 pode falhar', 'Paridad: puede fallar 1')),
        (40, 270, 'RAID 6', [[('A1', 'blue'), ('B1', 'blue'), ('Cp', 'amber'), ('Dq', 'rose')], [('A2', 'blue'), ('Bp', 'amber'), ('Cq', 'rose'), ('D1', 'blue')], [('Ap', 'amber'), ('Bq', 'rose'), ('C1', 'blue'), ('D2', 'blue')], [('Aq', 'rose'), ('B2', 'blue'), ('C2', 'blue'), ('Dp', 'amber')]], T('Double parity: 2 can fail', 'Paridade dupla: 2 podem falhar', 'Doble paridad: pueden fallar 2')),
        (400, 270, 'RAID 10', [[('A1', 'teal'), ('A3', 'teal'), ('A5', 'teal'), ('A7', 'teal')], [('A1', 'teal'), ('A3', 'teal'), ('A5', 'teal'), ('A7', 'teal')], [('A2', 'violet'), ('A4', 'violet'), ('A6', 'violet'), ('A8', 'violet')], [('A2', 'violet'), ('A4', 'violet'), ('A6', 'violet'), ('A8', 'violet')]], T('Mirrors, striped: fast + safe', 'Espelhos em faixa: rápido + seguro', 'Espejos en bandas: rápido + seguro'))]
    for x, y, n, disks, cap in lv:
        b += text(x + len(disks) * 33, y + 14, n, 15, 800)
        for k, d in enumerate(disks): b += disk(x + k * 66, y + 24, d)
        b += text(x + len(disks) * 33, y + 166, cap[L], 12.5, 600, MUTED)
    b += text(W / 2, 462, T('p, q = parity blocks. None of these replaces a backup.', 'p, q = blocos de paridade. Nenhum deles substitui um backup.', 'p, q = bloques de paridad. Ninguno sustituye a una copia de seguridad.')[L], 13, 700, C['rose'][1])
    return svg(W, H, b, title)

def ch03_321(L):
    title = T('The 3-2-1-1-0 backup rule', 'A regra de backup 3-2-1-1-0', 'La regla de copias 3-2-1-1-0')[L]
    W, H = 780, 250; b = text(W / 2, 28, title, 19, 700)
    items = [('3', 'blue', T('copies of the data', 'cópias dos dados', 'copias de los datos')), ('2', 'teal', T('different media types', 'tipos de mídia diferentes', 'tipos de soporte distintos')), ('1', 'amber', T('copy off-site', 'cópia fora do local', 'copia fuera de las instalaciones')), ('1', 'violet', T('offline or immutable', 'offline ou imutável', 'sin conexión o inmutable')), ('0', 'green', T('errors after testing restores', 'erros depois de testar a restauração', 'errores tras probar la restauración'))]
    for i, (n, col, lab) in enumerate(items):
        x = 24 + i * 150
        b += box(x, 56, 134, 160, col) + text(x + 67, 130, n, 54, 800, C[col][1]) + text(x + 67, 172, lab[L], 13, 600, INK, wrapn=16)
    return svg(W, H, b, title)

def ch03_notdetected(L):
    title = T('New drive not showing up?', 'Disco novo não aparece?', '¿No aparece el disco nuevo?')[L]
    W, H = 780, 400; b = text(W / 2, 28, title, 19, 700)
    steps = [(T('Seen in UEFI?', 'Aparece na UEFI?', '¿Aparece en la UEFI?'), T('No: reseat, check cables/power, M.2 type (SATA vs NVMe), lane sharing, firmware', 'Não: reencaixe, cabos/energia, tipo M.2 (SATA x NVMe), linhas compartilhadas, firmware', 'No: reasienta, cables/energía, tipo M.2 (SATA o NVMe), carriles compartidos, firmware'), 'rose'),
             (T('Seen in Disk Management?', 'Aparece no Gerenciamento de Disco?', '¿Aparece en Administración de discos?'), T('No: install storage/RAID driver (Intel RST/VMD), check Device Manager', 'Não: instale o driver de armazenamento/RAID (Intel RST/VMD), veja o Gerenciador de Dispositivos', 'No: instala el controlador de almacenamiento/RAID (Intel RST/VMD), revisa el Administrador de dispositivos'), 'amber'),
             (T('Initialized?', 'Inicializado?', '¿Inicializado?'), T('No: initialize as GPT', 'Não: inicialize como GPT', 'No: inicialízalo como GPT'), 'blue'),
             (T('Has a volume?', 'Tem um volume?', '¿Tiene un volumen?'), T('No: New Simple Volume, format, assign a letter', 'Não: Novo Volume Simples, formate, atribua uma letra', 'No: Nuevo volumen simple, formatea, asigna una letra'), 'teal'),
             (T('Has a letter and is Online?', 'Tem letra e está Online?', '¿Tiene letra y está En línea?'), T('No: bring Online, add a drive letter', 'Não: coloque Online, adicione uma letra', 'No: ponlo En línea, añade una letra'), 'green')]
    for i, (q, a, col) in enumerate(steps):
        y = 52 + i * 68
        b += box(30, y, 230, 52, col, 8) + text(145, y + 31, q[L], 13.5, 700, INK, wrapn=28)
        b += arrow(262, y + 26, 296, y + 26) + text(306, y + 31, a[L], 12.5, 500, INK, 'start', wrapn=62)
        if i < 4: b += arrow(145, y + 54, 145, y + 66)
    return svg(W, H, b, title)

FIGS.update({'ch03-hdd': ch03_hdd, 'ch03-ssd': ch03_ssd, 'ch03-speed': ch03_speed, 'ch03-m2': ch03_m2, 'ch03-layout': ch03_layout, 'ch03-diskmgmt': ch03_diskmgmt, 'ch03-raid': ch03_raid, 'ch03-321': ch03_321, 'ch03-notdetected': ch03_notdetected})

# ---------------------------------------------------------------- Chapter 4 figures
def ch04_ohm(L):
    title = T("Ohm's law and the power formula", 'Lei de Ohm e fórmula da potência', 'Ley de Ohm y fórmula de la potencia')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    def tri(cx, top, a, bl, br, col):
        o = f"<polygon points='{cx},{top} {cx - 130},{top + 200} {cx + 130},{top + 200}' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='2.5'/>"
        o += f"<line x1='{cx - 78}' y1='{top + 120}' x2='{cx + 78}' y2='{top + 120}' stroke='{C[col][1]}' stroke-width='2'/><line x1='{cx}' y1='{top + 120}' x2='{cx}' y2='{top + 200}' stroke='{C[col][1]}' stroke-width='2'/>"
        o += text(cx, top + 95, a, 34, 800, C[col][1]) + text(cx - 50, top + 175, bl, 30, 800, C[col][1]) + text(cx + 50, top + 175, br, 30, 800, C[col][1])
        return o
    b += tri(200, 60, 'V', 'I', 'R', 'blue') + tri(580, 60, 'P', 'V', 'I', 'amber')
    b += text(200, 292, 'V = I × R    I = V ÷ R    R = V ÷ I', 14, 700, INK)
    b += text(580, 292, 'P = V × I    I = P ÷ V    V = P ÷ I', 14, 700, INK)
    b += text(W / 2, 320, T('Cover the value you want: what is left shows how to calculate it.', 'Cubra o valor que você quer: o que sobra mostra a conta.', 'Tapa el valor que buscas: lo que queda muestra el cálculo.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch04_psu(L):
    title = T('Power supply connectors', 'Conectores da fonte', 'Conectores de la fuente')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    def plug(x, y, cols, rows, col, name, sub, pin=14):
        w = cols * pin + 12; h = rows * pin + 12
        o = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='4' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='2'/>"
        for i in range(cols):
            for j in range(rows): o += f"<rect x='{x + 6 + i * pin + 2}' y='{y + 6 + j * pin + 2}' width='{pin - 4}' height='{pin - 4}' rx='2' fill='#1e293b'/>"
        o += text(x + w / 2, y + h + 22, name, 13.5, 800) + text(x + w / 2, y + h + 40, sub, 11.5, 500, MUTED, wrapn=22)
        return o
    b += plug(30, 70, 12, 2, 'slate', T('24-pin ATX', 'ATX 24 pinos', 'ATX 24 pines')[L], T('motherboard', 'placa-mãe', 'placa base')[L])
    b += plug(250, 70, 4, 2, 'amber', T('8-pin EPS', 'EPS 8 pinos', 'EPS 8 pines')[L], 'CPU')
    b += plug(360, 70, 4, 2, 'blue', T('6+2-pin PCIe', 'PCIe 6+2 pinos', 'PCIe 6+2 pines')[L], T('graphics, 150 W', 'vídeo, 150 W', 'gráfica, 150 W')[L])
    b += plug(480, 70, 6, 2, 'violet', '12V-2x6', T('graphics, up to 600 W', 'vídeo, até 600 W', 'gráfica, hasta 600 W')[L], 12)
    b += plug(620, 74, 8, 1, 'teal', 'SATA', T('15 pins: drives', '15 pinos: discos', '15 pines: discos')[L], 14)
    cols = [('#facc15', '+12 V', T('yellow', 'amarelo', 'amarillo')), ('#ef4444', '+5 V', T('red', 'vermelho', 'rojo')), ('#f97316', '+3.3 V', T('orange', 'laranja', 'naranja')), ('#111827', '0 V (GND)', T('black', 'preto', 'negro')), ('#a855f7', '+5 V SB', T('purple: standby', 'roxo: standby', 'morado: standby')), ('#22c55e', 'PS_ON', T('green: turns PSU on', 'verde: liga a fonte', 'verde: enciende la fuente'))]
    for i, (hexc, v, lab) in enumerate(cols):
        x = 40 + i * 120
        b += f"<rect x='{x}' y='230' width='100' height='14' rx='7' fill='{hexc}'/>" + text(x + 50, 268, v, 13.5, 800) + text(x + 50, 286, lab[L], 11.5, 500, MUTED, wrapn=16)
    return svg(W, H, b, title)

def ch04_budget(L):
    title = T('Sizing a PSU: loads plus headroom', 'Dimensionando a fonte: cargas mais folga', 'Dimensionar la fuente: cargas más margen')[L]
    W, H = 780, 300; b = text(W / 2, 28, title, 19, 700)
    parts = [(125, 'blue', 'CPU 125 W'), (300, 'violet', T('GPU 300 W', 'Placa de vídeo 300 W', 'Gráfica 300 W')), (100, 'teal', T('Other 100 W', 'Outros 100 W', 'Otros 100 W')), (210, 'slate', T('Headroom ~40%', 'Folga ~40%', 'Margen ~40%'))]
    x = 40; k = 0.9
    for w, col, lab in parts:
        lb = lab[L] if isinstance(lab, dict) else lab
        b += box(x, 70, w * k, 70, col, 4) + text(x + w * k / 2, 110, lb, 12.5, 700, wrapn=14)
        x += w * k
    b += f"<line x1='{40 + 750 * k}' y1='56' x2='{40 + 750 * k}' y2='160' stroke='{C['rose'][1]}' stroke-width='3' stroke-dasharray='6 4'/>" + text(40 + 750 * k, 180, T('750 W PSU', 'Fonte de 750 W', 'Fuente de 750 W')[L], 14, 800, C['rose'][1])
    b += text(W / 2, 230, T('525 W load × 1.4 ≈ 735 W → next standard size: 750 W (ATX 3.1, 80 PLUS Gold)', 'Carga de 525 W × 1,4 ≈ 735 W → próximo tamanho padrão: 750 W (ATX 3.1, 80 PLUS Gold)', 'Carga de 525 W × 1,4 ≈ 735 W → siguiente tamaño estándar: 750 W (ATX 3.1, 80 PLUS Gold)')[L], 14, 700)
    b += text(W / 2, 262, T('PSUs run most efficiently, coolest and quietest at about 40–60% load.', 'Fontes são mais eficientes, frias e silenciosas com cerca de 40–60% de carga.', 'Las fuentes son más eficientes, frías y silenciosas a un 40–60 % de carga.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch04_ups(L):
    title = T('Three UPS designs', 'Três tipos de nobreak (UPS)', 'Tres tipos de SAI (UPS)')[L]
    W, H = 780, 420; b = text(W / 2, 28, title, 19, 700)
    rows = [(T('Standby', 'Standby (offline)', 'En espera (offline)'), 'slate', [T('Wall', 'Tomada', 'Red'), T('Switch', 'Chave', 'Conmutador'), T('Load', 'Carga', 'Carga')], T('Battery joins only when power fails (ms switch)', 'A bateria só entra quando a energia cai (troca em ms)', 'La batería solo entra si falla la red (cambio en ms)')),
            (T('Line-interactive', 'Interativo', 'Interactivo'), 'amber', [T('Wall', 'Tomada', 'Red'), 'AVR', T('Load', 'Carga', 'Carga')], T('AVR fixes sags and brownouts without the battery', 'O AVR corrige quedas e subtensões sem usar a bateria', 'El AVR corrige caídas y bajadas sin usar la batería')),
            (T('Online (double conversion)', 'Online (dupla conversão)', 'Online (doble conversión)'), 'green', [T('Wall', 'Tomada', 'Red'), 'AC→DC', 'DC→AC', T('Load', 'Carga', 'Carga')], T('Load always runs from the inverter: zero transfer time', 'A carga sempre roda pelo inversor: tempo de troca zero', 'La carga siempre funciona desde el inversor: transferencia cero'))]
    for i, (n, col, chain, note) in enumerate(rows):
        y = 56 + i * 122
        b += text(30, y + 14, n[L], 15, 800, C[col][1], 'start')
        x = 30
        for j, c in enumerate(chain):
            lb = c[L] if isinstance(c, dict) else c
            b += box(x, y + 26, 120, 46, col if j not in (0, len(chain) - 1) else 'slate', 6) + text(x + 60, y + 54, lb, 13, 700)
            if j < len(chain) - 1: b += arrow(x + 122, y + 49, x + 150, y + 49)
            x += 152
        b += box(x + 10, y + 26, 90, 46, 'teal', 6) + text(x + 55, y + 54, T('Battery', 'Bateria', 'Batería')[L], 13, 700)
        b += text(30, y + 98, note[L], 12.5, 500, MUTED, 'start')
    return svg(W, H, b, title)

def ch04_thermal(L):
    title = T('The thermal path', 'O caminho do calor', 'El recorrido del calor')[L]
    W, H = 780, 250; b = text(W / 2, 28, title, 19, 700)
    st = [('rose', T('CPU die', 'Die da CPU', 'Chip de la CPU')), ('amber', T('Heat spreader', 'Dissipador integrado (IHS)', 'Difusor de calor (IHS)')), ('violet', T('Thermal paste', 'Pasta térmica', 'Pasta térmica')), ('blue', T('Heatsink / cold plate', 'Dissipador / cold plate', 'Disipador / bloque')), ('teal', T('Fans', 'Ventoinhas', 'Ventiladores')), ('slate', T('Room air', 'Ar do ambiente', 'Aire de la sala'))]
    for i, (col, lab) in enumerate(st):
        x = 20 + i * 126
        b += box(x, 70, 110, 90, col) + text(x + 55, 120, lab[L], 13, 700, wrapn=14)
        if i < 5: b += arrow(x + 112, 115, x + 124, 115)
    b += text(W / 2, 200, T('Each step must pass heat on. A gap anywhere (no paste, dust, dead fan) makes the CPU throttle.', 'Cada etapa precisa passar o calor adiante. Uma falha em qualquer ponto (sem pasta, poeira, fan parado) faz a CPU reduzir a velocidade.', 'Cada paso debe pasar el calor. Un fallo en cualquier punto (sin pasta, polvo, ventilador parado) hace que la CPU baje su velocidad.')[L], 12.5, 600, MUTED, wrapn=100)
    return svg(W, H, b, title)

def ch04_airflow(L):
    title = T('Case airflow: front in, rear and top out', 'Fluxo de ar: entra pela frente, sai por trás e por cima', 'Flujo de aire: entra por delante, sale por detrás y arriba')[L]
    W, H = 780, 440; b = text(W / 2, 28, title, 19, 700)
    b += f"<rect x='220' y='100' width='340' height='290' rx='10' fill='#f8fafc' stroke='#475569' stroke-width='2.5'/>"
    b += box(260, 140, 170, 130, 'slate', 6) + text(345, 210, T('Motherboard', 'Placa-mãe', 'Placa base')[L], 13, 700)
    b += box(250, 320, 280, 50, 'slate', 6) + text(390, 350, T('PSU (own airflow)', 'Fonte (fluxo próprio)', 'Fuente (flujo propio)')[L], 12, 600)
    for y in (150, 230):
        b += f"<circle cx='545' cy='{y + 20}' r='22' fill='{C['blue'][0]}' stroke='{C['blue'][1]}' stroke-width='2'/>"
        b += f"<line x1='690' y1='{y + 20}' x2='580' y2='{y + 20}' stroke='{C['blue'][1]}' stroke-width='4' marker-end='url(#ar)'/>"
    b += text(640, 132, T('cool air IN (filtered)', 'ar frio ENTRA (com filtro)', 'aire frío ENTRA (con filtro)')[L], 12.5, 700, C['blue'][1], wrapn=18)
    b += f"<circle cx='236' cy='170' r='22' fill='{C['rose'][0]}' stroke='{C['rose'][1]}' stroke-width='2'/>" + f"<line x1='205' y1='170' x2='110' y2='170' stroke='{C['rose'][1]}' stroke-width='4' marker-end='url(#ar)'/>"
    b += text(110, 205, T('warm air OUT (rear)', 'ar quente SAI (trás)', 'aire caliente SALE (detrás)')[L], 12.5, 700, C['rose'][1], wrapn=16)
    b += f"<circle cx='340' cy='112' r='20' fill='{C['rose'][0]}' stroke='{C['rose'][1]}' stroke-width='2'/>" + f"<line x1='340' y1='88' x2='340' y2='52' stroke='{C['rose'][1]}' stroke-width='4' marker-end='url(#ar)'/>"
    b += text(358, 70, T('warm air OUT (top)', 'ar quente SAI (topo)', 'aire caliente SALE (arriba)')[L], 12.5, 700, C['rose'][1], 'start')
    b += text(640, 300, T('FRONT', 'FRENTE', 'FRONTAL')[L], 12, 800, MUTED) + text(150, 300, T('REAR', 'TRASEIRA', 'TRASERA')[L], 12, 800, MUTED)
    b += text(W / 2, 425, T('Slightly more intake than exhaust = positive pressure: less dust inside.', 'Um pouco mais de entrada que de saída = pressão positiva: menos poeira dentro.', 'Algo más de entrada que de salida = presión positiva: menos polvo dentro.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch04_build(L):
    title = T('Build order', 'Ordem de montagem', 'Orden de montaje')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    st = [T('Check parts and standoffs', 'Confira peças e espaçadores', 'Revisa piezas y separadores'), T('CPU, RAM, M.2 on the board (outside the case)', 'CPU, RAM e M.2 na placa (fora do gabinete)', 'CPU, RAM y M.2 en la placa (fuera del gabinete)'), T('Cooler', 'Cooler', 'Disipador'), T('Board into case', 'Placa no gabinete', 'Placa en el gabinete'), T('PSU', 'Fonte', 'Fuente'), T('24-pin + 8-pin EPS', '24 pinos + EPS 8 pinos', '24 pines + EPS 8 pines'), T('Front panel, USB, audio', 'Painel frontal, USB, áudio', 'Panel frontal, USB, audio'), T('Fans and pump', 'Ventoinhas e bomba', 'Ventiladores y bomba'), T('Drives', 'Discos', 'Discos'), T('Graphics card last', 'Placa de vídeo por último', 'Gráfica al final'), T('Cable management', 'Organize os cabos', 'Ordena los cables'), T('First boot and burn-in', 'Primeiro boot e testes', 'Primer arranque y pruebas')]
    cols = ['slate', 'blue', 'blue', 'teal', 'amber', 'amber', 'violet', 'violet', 'green', 'rose', 'slate', 'green']
    for i, (s_, col) in enumerate(zip(st, cols)):
        r, c = divmod(i, 6); x = 18 + c * 126; y = 60 + r * 130
        b += box(x, y, 112, 104, col) + text(x + 18, y + 24, str(i + 1), 16, 800, C[col][1]) + text(x + 56, y + 52, s_[L], 12, 600, INK, wrapn=15)
        if c < 5: b += arrow(x + 113, y + 52, x + 124, y + 52)
    return svg(W, H, b, title)

def ch04_nopower(L):
    title = T('No power at all? Work from the wall inward', 'Nenhum sinal de energia? Vá da tomada para dentro', '¿Ni rastro de energía? Ve de la pared hacia dentro')[L]
    W, H = 780, 300; b = text(W / 2, 28, title, 19, 700)
    st = [('slate', T('Outlet works?', 'Tomada funciona?', '¿Funciona el enchufe?')), ('slate', T('Cable and PSU switch', 'Cabo e chave da fonte', 'Cable e interruptor')), ('amber', T('Bypass strip / UPS', 'Tire filtro / nobreak', 'Quita regleta / SAI')), ('amber', T('Front button: jump PWR_SW', 'Botão: faça ponte no PWR_SW', 'Botón: puentea PWR_SW')), ('blue', T('Standby LED on board?', 'LED de standby na placa?', '¿LED de standby en la placa?')), ('violet', T('PSU tester / swap PSU', 'Testador / troque a fonte', 'Probador / cambia la fuente')), ('rose', T('Minimal config: find the short', 'Configuração mínima: ache o curto', 'Configuración mínima: busca el corto'))]
    for i, (col, lab) in enumerate(st):
        x = 16 + i * 109
        b += box(x, 80, 98, 120, col) + text(x + 49, 106, str(i + 1), 16, 800, C[col][1]) + text(x + 49, 140, lab[L], 12, 600, INK, wrapn=13)
        if i < 6: b += arrow(x + 99, 140, x + 107, 140)
    b += text(W / 2, 250, T('Unplug before touching anything inside. Burning smell or smoke: unplug and do not power on again.', 'Tire da tomada antes de mexer dentro. Cheiro de queimado ou fumaça: desligue e não ligue de novo.', 'Desenchufa antes de tocar el interior. Olor a quemado o humo: desenchufa y no vuelvas a encender.')[L], 12.5, 700, C['rose'][1], wrapn=95)
    return svg(W, H, b, title)

FIGS.update({'ch04-ohm': ch04_ohm, 'ch04-psu': ch04_psu, 'ch04-budget': ch04_budget, 'ch04-ups': ch04_ups, 'ch04-thermal': ch04_thermal, 'ch04-airflow': ch04_airflow, 'ch04-build': ch04_build, 'ch04-nopower': ch04_nopower})

# ---------------------------------------------------------------- Chapter 5 figures
def ch05_panels(L):
    title = T('How LCD and OLED make light', 'Como LCD e OLED produzem luz', 'Cómo producen la luz LCD y OLED')[L]
    W, H = 780, 340; b = text(W / 2, 28, title, 19, 700)
    def stack(x, name, layers):
        o = text(x + 140, 64, name, 16, 800)
        for i, (lab, col) in enumerate(layers):
            y = 80 + i * 44
            o += box(x, y, 280, 36, col, 4) + text(x + 140, y + 23, lab[L] if isinstance(lab, dict) else lab, 12.5, 700)
        return o
    b += stack(40, 'LCD', [(T('Glass + anti-glare coating', 'Vidro + antirreflexo', 'Cristal + antirreflejo'), 'slate'), (T('Color filters (R, G, B)', 'Filtros de cor (R, G, B)', 'Filtros de color (R, G, B)'), 'violet'), (T('Liquid crystals (open/close)', 'Cristais líquidos (abrem/fecham)', 'Cristales líquidos (abren/cierran)'), 'teal'), (T('Polarizers', 'Polarizadores', 'Polarizadores'), 'slate'), (T('LED backlight (always on)', 'Luz de fundo LED (sempre acesa)', 'Retroiluminación LED (siempre encendida)'), 'amber')])
    b += stack(460, 'OLED', [(T('Glass + coating', 'Vidro + revestimento', 'Cristal + recubrimiento'), 'slate'), (T('Each pixel emits its own light', 'Cada pixel emite a própria luz', 'Cada píxel emite su propia luz'), 'rose'), (T('Thin-film transistors', 'Transistores de filme fino', 'Transistores de película fina'), 'slate')])
    b += text(600, 245, T('Black pixel = off: perfect black', 'Pixel preto = apagado: preto perfeito', 'Píxel negro = apagado: negro perfecto')[L], 13, 700, C['green'][1])
    b += text(600, 268, T('Static images can burn in', 'Imagens estáticas podem marcar', 'Las imágenes fijas pueden marcarse')[L], 13, 700, C['rose'][1])
    b += text(180, 318, T('Mini-LED: the backlight is split into many dimming zones', 'Mini-LED: a luz de fundo é dividida em muitas zonas', 'Mini-LED: la retroiluminación se divide en muchas zonas')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch05_resolutions(L):
    title = T('Common resolutions, to scale', 'Resoluções comuns, em escala', 'Resoluciones habituales, a escala')[L]
    W, H = 780, 360; b = text(W / 2, 28, title, 19, 700)
    k = 0.07; x0, y0 = 40, 50
    rs = [('8K 7680×4320', 7680, 4320, 'slate'), ('4K 3840×2160', 3840, 2160, 'blue'), ('QHD 2560×1440', 2560, 1440, 'teal'), ('FHD 1920×1080', 1920, 1080, 'amber'), ('HD 1280×720', 1280, 720, 'rose')]
    for n, w, h, col in rs:
        f, s2 = C[col]
        b += f"<rect x='{x0}' y='{y0}' width='{w * k}' height='{h * k}' fill='{f}' stroke='{s2}' stroke-width='2' opacity='.85'/>" + text(x0 + 8, y0 + h * k - 8, n, 12, 700, s2, 'start')
    b += text(720, 80, T('4K has 4× the pixels of Full HD', '4K tem 4× os pixels do Full HD', '4K tiene 4× los píxeles de Full HD')[L], 13, 700, INK, 'end', wrapn=20)
    b += text(720, 140, T('8K has 16×', '8K tem 16×', '8K tiene 16×')[L], 13, 700, INK, 'end')
    return svg(W, H, b, title)

def ch05_video(L):
    title = T('Video connectors', 'Conectores de vídeo', 'Conectores de vídeo')[L]
    W, H = 780, 300; b = text(W / 2, 28, title, 19, 700)
    def shape(x, kind, col):
        f, s2 = C[col]
        if kind == 'hdmi': return f"<path d='M{x} 80 h110 v26 l-14 14 h-82 l-14 -14 z' fill='{f}' stroke='{s2}' stroke-width='2.5'/>"
        if kind == 'dp': return f"<path d='M{x} 80 h110 v40 h-96 l-14 -14 z' fill='{f}' stroke='{s2}' stroke-width='2.5'/>"
        if kind == 'usbc': return f"<rect x='{x + 20}' y='88' width='70' height='26' rx='13' fill='{f}' stroke='{s2}' stroke-width='2.5'/>"
        if kind == 'dvi': return f"<path d='M{x} 80 h110 v40 h-110 z' fill='{f}' stroke='{s2}' stroke-width='2.5'/>" + ''.join(f"<circle cx='{x + 14 + i * 10}' cy='{92 + j * 10}' r='2.2' fill='{s2}'/>" for i in range(8) for j in range(3))
        if kind == 'vga': return f"<path d='M{x} 80 h110 l-10 40 h-90 z' fill='{f}' stroke='{s2}' stroke-width='2.5'/>" + ''.join(f"<circle cx='{x + 22 + i * 16}' cy='{90 + j * 10}' r='2.6' fill='{s2}'/>" for i in range(5) for j in range(3))
    items = [('hdmi', 'blue', 'HDMI', T('TVs, projectors; audio, CEC, eARC', 'TVs, projetores; áudio, CEC, eARC', 'TV, proyectores; audio, CEC, eARC')), ('dp', 'teal', 'DisplayPort', T('PC monitors; MST daisy-chain; latch', 'Monitores de PC; MST; trava', 'Monitores de PC; MST; pestillo')), ('usbc', 'violet', 'USB-C / TB', T('DP Alt Mode, Thunderbolt, charging', 'DP Alt Mode, Thunderbolt, carga', 'DP Alt Mode, Thunderbolt, carga')), ('dvi', 'slate', 'DVI', T('Legacy digital; no audio', 'Digital legado; sem áudio', 'Digital heredado; sin audio')), ('vga', 'amber', 'VGA', T('Analog; blurry at high res.', 'Analógico; borrado em alta res.', 'Analógico; borroso en alta res.'))]
    for i, (k, col, n, d) in enumerate(items):
        x = 30 + i * 150
        b += shape(x, k, col) + text(x + 55, 160, n, 15, 800) + text(x + 55, 184, d[L], 12, 500, MUTED, wrapn=20)
    b += text(W / 2, 280, T('Adapters are one-way: DisplayPort-to-HDMI works from a DP output, not the reverse.', 'Adaptadores são de mão única: DP para HDMI funciona a partir de uma saída DP, não o contrário.', 'Los adaptadores son de un solo sentido: DP a HDMI funciona desde una salida DP, no al revés.')[L], 12.5, 700, C['rose'][1])
    return svg(W, H, b, title)

def ch05_usb(L):
    title = T('USB connectors', 'Conectores USB', 'Conectores USB')[L]
    W, H = 780, 250; b = text(W / 2, 28, title, 19, 700)
    def c(x, kind):
        if kind == 'A': return f"<rect x='{x + 15}' y='70' width='90' height='36' rx='3' fill='#dbeafe' stroke='#1d4ed8' stroke-width='2.5'/><rect x='{x + 25}' y='78' width='70' height='12' fill='#1d4ed8'/>"
        if kind == 'B': return f"<path d='M{x + 30} 64 h60 v40 l-10 10 h-40 l-10 -10 z' fill='#ccfbf1' stroke='#0f766e' stroke-width='2.5'/>"
        if kind == 'micro': return f"<path d='M{x + 25} 80 h70 l-8 16 h-54 z' fill='#fef3c7' stroke='#b45309' stroke-width='2.5'/>"
        if kind == 'C': return f"<rect x='{x + 25}' y='76' width='70' height='26' rx='13' fill='#ede9fe' stroke='#6d28d9' stroke-width='2.5'/><rect x='{x + 37}' y='86' width='46' height='6' rx='3' fill='#6d28d9'/>"
        if kind == 'L': return f"<rect x='{x + 30}' y='76' width='60' height='22' rx='11' fill='#f1f5f9' stroke='#475569' stroke-width='2.5'/>"
    items = [('A', 'Type-A', T('PCs, chargers, hubs', 'PCs, carregadores, hubs', 'PC, cargadores, hubs')), ('B', 'Type-B', T('printers, docks', 'impressoras, docks', 'impresoras, docks')), ('micro', 'Micro-B', T('older phones, accessories', 'celulares antigos, acessórios', 'móviles antiguos, accesorios')), ('C', 'Type-C', T('reversible; laptops, phones, monitors', 'reversível; notebooks, celulares, monitores', 'reversible; portátiles, móviles, monitores')), ('L', 'Lightning', T('older iPhones (before iPhone 15)', 'iPhones antigos (antes do 15)', 'iPhone antiguos (antes del 15)'))]
    for i, (k, n, d) in enumerate(items):
        x = 25 + i * 150
        b += c(x, k) + text(x + 60, 150, n, 15, 800) + text(x + 60, 174, d[L], 12, 500, MUTED, wrapn=20)
    return svg(W, H, b, title)

def ch05_usbc(L):
    title = T('One USB-C shape, many possible features', 'Um formato USB-C, muitos recursos possíveis', 'Una forma USB-C, muchas funciones posibles')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    b += f"<rect x='300' y='130' width='180' height='60' rx='30' fill='#ede9fe' stroke='#6d28d9' stroke-width='3'/>" + text(390, 167, 'USB-C', 18, 800, C['violet'][1])
    feats = [(80, 70, 'blue', T('Data: 480 Mb/s … 80 Gb/s', 'Dados: 480 Mb/s … 80 Gb/s', 'Datos: 480 Mb/s … 80 Gb/s'), 'USB 10/20/40/80Gbps'), (560, 70, 'teal', T('Video: DisplayPort Alt Mode', 'Vídeo: DisplayPort Alt Mode', 'Vídeo: DisplayPort Alt Mode'), T('icon: D-shape', 'ícone: D', 'icono: D')), (80, 230, 'amber', T('Power: USB PD up to 240 W', 'Energia: USB PD até 240 W', 'Energía: USB PD hasta 240 W'), T('icon: plug / battery', 'ícone: tomada / bateria', 'icono: enchufe / batería')), (560, 230, 'rose', 'Thunderbolt 4 / 5', T('icon: lightning bolt', 'ícone: raio', 'icono: rayo'))]
    for x, y, col, a, sub in feats:
        b += box(x, y - 10, 200, 76, col, 8) + text(x + 100, y + 12, a[L] if isinstance(a, dict) else a, 12.5, 700, wrapn=24) + text(x + 100, y + 54, sub[L] if isinstance(sub, dict) else sub, 11.5, 500, MUTED)
        ex = x + 200 if x < 300 else x; b += f"<line x1='{ex}' y1='{y + 28}' x2='{300 if x < 300 else 480}' y2='160' stroke='{LINE}' stroke-width='1.5' stroke-dasharray='4 3'/>"
    b += text(W / 2, 320, T('The cable must support the feature too: many charging cables are USB 2.0 only.', 'O cabo também precisa suportar: muitos cabos de carga são só USB 2.0.', 'El cable también debe admitirlo: muchos cables de carga son solo USB 2.0.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch05_dock(L):
    title = T('A docked desk: one cable to the laptop', 'Mesa com dock: um cabo até o notebook', 'Puesto con dock: un cable al portátil')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    b += box(40, 200, 150, 80, 'slate') + text(115, 245, T('Laptop', 'Notebook', 'Portátil')[L], 15, 800)
    b += box(300, 210, 170, 60, 'violet') + text(385, 245, T('Dock', 'Dock', 'Dock')[L], 15, 800)
    b += f"<line x1='192' y1='240' x2='298' y2='240' stroke='{C['violet'][1]}' stroke-width='5'/>" + text(245, 230, T('USB-C / TB', 'USB-C / TB', 'USB-C / TB')[L], 11.5, 700, C['violet'][1])
    b += text(245, 302, T('power + video + data', 'energia + vídeo + dados', 'energía + vídeo + datos')[L], 10.5, 600, MUTED)
    for i, x in enumerate((250, 490)):
        b += box(x, 56, 200, 110, 'blue') + text(x + 100, 116, T('Monitor', 'Monitor', 'Monitor')[L] + f' {i + 1}', 14, 700)
        b += f"<line x1='{x + 100}' y1='168' x2='385' y2='208' stroke='{C['blue'][1]}' stroke-width='2.5'/>"
    for i, lab in enumerate([T('Ethernet', 'Rede', 'Red'), T('Keyboard + mouse', 'Teclado + mouse', 'Teclado + ratón'), T('Headset', 'Headset', 'Auriculares'), T('Power adapter', 'Fonte', 'Alimentación')]):
        y = 196 + i * 30
        b += box(560, y, 180, 26, 'teal', 4) + text(650, y + 18, lab[L], 12, 600) + f"<line x1='472' y1='240' x2='558' y2='{y + 13}' stroke='{LINE}' stroke-width='1.5'/>"
    return svg(W, H, b, title)

def ch05_nosignal(L):
    title = T('"No signal" on an external display', '"Sem sinal" no monitor externo', '"Sin señal" en la pantalla externa')[L]
    W, H = 780, 290; b = text(W / 2, 28, title, 19, 700)
    st = [('slate', T('Monitor input source', 'Entrada do monitor', 'Entrada del monitor')), ('slate', T('Reseat or swap cable', 'Reencaixe ou troque o cabo', 'Reconecta o cambia el cable')), ('amber', T('Right port? GPU / video USB-C', 'Porta certa? GPU / USB-C com vídeo', '¿Puerto correcto? GPU / USB-C con vídeo')), ('blue', T('Win+P, Detect', 'Win+P, Detectar', 'Win+P, Detectar')), ('teal', 'Win+Ctrl+\nShift+B'), ('violet', T('Driver and dock firmware', 'Driver e firmware do dock', 'Controlador y firmware del dock')), ('rose', T('Test another monitor', 'Teste outro monitor', 'Prueba otro monitor'))]
    for i, (col, lab) in enumerate(st):
        x = 16 + i * 109
        b += box(x, 70, 98, 130, col) + text(x + 49, 96, str(i + 1), 16, 800, C[col][1]) + text(x + 49, 132, lab[L] if isinstance(lab, dict) else lab, 12, 600, INK, wrapn=12)
        if i < 6: b += arrow(x + 99, 135, x + 107, 135)
    b += text(W / 2, 250, T('Most "broken monitor" tickets end at step 1, 2 or 3.', 'A maioria dos chamados de "monitor quebrado" termina no passo 1, 2 ou 3.', 'La mayoría de las incidencias de "monitor roto" acaban en el paso 1, 2 o 3.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)

FIGS.update({'ch05-panels': ch05_panels, 'ch05-resolutions': ch05_resolutions, 'ch05-video': ch05_video, 'ch05-usb': ch05_usb, 'ch05-usbc': ch05_usbc, 'ch05-dock': ch05_dock, 'ch05-nosignal': ch05_nosignal})

# ---------------------------------------------------------------- Chapter 6 figures
def ch06_inside(L):
    title = T('Inside a business laptop (bottom cover removed)', 'Por dentro de um notebook corporativo (sem a tampa inferior)', 'Dentro de un portátil de empresa (sin la tapa inferior)')[L]
    W, H = 780, 400; b = text(W / 2, 28, title, 19, 700)
    b += f"<rect x='40' y='50' width='700' height='330' rx='22' fill='#f8fafc' stroke='#475569' stroke-width='2.5'/>"
    parts = [(60, 220, 660, 140, 'amber', T('Battery (disconnect first)', 'Bateria (desconecte primeiro)', 'Batería (desconéctala primero)')),
             (60, 70, 180, 130, 'slate', T('Fan + heat pipe', 'Ventoinha + heat pipe', 'Ventilador + heat pipe')),
             (255, 70, 140, 130, 'blue', T('CPU (soldered)', 'CPU (soldada)', 'CPU (soldada)')),
             (410, 70, 120, 60, 'teal', 'SODIMM'), (410, 140, 120, 60, 'teal', 'SODIMM'),
             (545, 70, 175, 50, 'violet', 'M.2 SSD 2280'), (545, 130, 80, 70, 'rose', 'Wi-Fi'), (635, 130, 85, 70, 'green', T('USB-C / DC-in board', 'Placa USB-C / energia', 'Placa USB-C / carga'))]
    for x, y, w, h, col, lab in parts:
        b += box(x, y, w, h, col, 6) + text(x + w / 2, y + h / 2 + 5, lab[L] if isinstance(lab, dict) else lab, 12.5, 700, wrapn=18 if w < 200 else 40)
    return svg(W, H, b, title)

def ch06_workflow(L):
    title = T('Safe laptop repair workflow', 'Fluxo seguro de reparo de notebook', 'Flujo seguro de reparación de portátiles')[L]
    W, H = 780, 300; b = text(W / 2, 28, title, 19, 700)
    st = [('slate', T('Service manual + backup', 'Manual de serviço + backup', 'Manual de servicio + copia')), ('amber', T('Power off, unplug, disconnect battery', 'Desligue, tire da tomada, desconecte a bateria', 'Apaga, desenchufa, desconecta la batería')), ('blue', T('ESD + plastic tools', 'ESD + ferramentas plásticas', 'ESD + herramientas de plástico')), ('teal', T('Screw map + photos', 'Mapa de parafusos + fotos', 'Mapa de tornillos + fotos')), ('violet', T('Open ZIF latch, then cable', 'Abra a trava ZIF, depois o cabo', 'Abre el cierre ZIF y luego el cable')), ('green', T('Reassemble, route cables', 'Remonte, passe os cabos', 'Vuelve a montar, guía los cables')), ('rose', T('Test everything, document', 'Teste tudo, documente', 'Prueba todo, documenta'))]
    for i, (col, lab) in enumerate(st):
        x = 16 + i * 109
        b += box(x, 70, 98, 150, col) + text(x + 49, 96, str(i + 1), 16, 800, C[col][1]) + text(x + 49, 134, lab[L], 12, 600, INK, wrapn=13)
        if i < 6: b += arrow(x + 99, 145, x + 107, 145)
    return svg(W, H, b, title)

def ch06_battery(L):
    title = T('Battery health over charge cycles (illustrative)', 'Saúde da bateria ao longo dos ciclos (ilustrativo)', 'Salud de la batería según los ciclos (ilustrativo)')[L]
    W, H = 780, 360; b = text(W / 2, 28, title, 19, 700)
    x0, y0, x1, y1 = 80, 60, 740, 300
    b += f"<line x1='{x0}' y1='{y1}' x2='{x1}' y2='{y1}' stroke='{LINE}' stroke-width='1.5'/><line x1='{x0}' y1='{y0}' x2='{x0}' y2='{y1}' stroke='{LINE}' stroke-width='1.5'/>"
    for v in (100, 90, 80, 70, 60):
        y = y1 - (v - 50) / 50 * (y1 - y0); b += text(x0 - 8, y + 4, f'{v}%', 11.5, 600, MUTED, 'end') + f"<line x1='{x0}' y1='{y}' x2='{x1}' y2='{y}' stroke='#e2e8f0'/>"
    for c in (0, 250, 500, 750, 1000):
        x = x0 + c / 1000 * (x1 - x0); b += text(x, y1 + 18, str(c), 11.5, 600, MUTED)
    b += text((x0 + x1) / 2, y1 + 40, T('charge cycles', 'ciclos de carga', 'ciclos de carga')[L], 12.5, 600, MUTED)
    def curve(pts, col, lab, ly):
        d = ' '.join(f"{'M' if i == 0 else 'L'}{x0 + c / 1000 * (x1 - x0)},{y1 - (v - 50) / 50 * (y1 - y0)}" for i, (c, v) in enumerate(pts))
        return f"<path d='{d}' fill='none' stroke='{C[col][1]}' stroke-width='3.5'/>" + text(x1 - 4, ly, lab[L], 12.5, 700, C[col][1], 'end')
    b += curve([(0, 100), (250, 95), (500, 90), (750, 86), (1000, 82)], 'green', T('cool, kept at 20–80%', 'fria, mantida entre 20–80%', 'fresca, entre 20–80 %'), 118)
    b += curve([(0, 100), (250, 91), (500, 82), (750, 73), (1000, 65)], 'rose', T('hot, kept at 100%', 'quente, sempre em 100%', 'caliente, siempre al 100 %'), 258)
    b += f"<line x1='{x0}' y1='{y1 - 30 / 50 * (y1 - y0)}' x2='{x1}' y2='{y1 - 30 / 50 * (y1 - y0)}' stroke='{C['amber'][1]}' stroke-dasharray='6 4' stroke-width='2'/>" + text(x0 + 6, y1 - 30 / 50 * (y1 - y0) - 6, T('80%: common "replace soon" point', '80%: ponto comum de "trocar em breve"', '80 %: punto habitual de "cambiar pronto"')[L], 11.5, 700, C['amber'][1], 'start')
    return svg(W, H, b, title)

def ch06_sleep(L):
    title = T('Power states', 'Estados de energia', 'Estados de energía')[L]
    W, H = 780, 270; b = text(W / 2, 28, title, 19, 700)
    st = [('green', T('On (S0)', 'Ligado (S0)', 'Encendido (S0)'), T('full power', 'energia total', 'energía total')), ('teal', 'Modern Standby', T('screen off, can stay connected', 'tela desligada, pode ficar conectado', 'pantalla apagada, puede seguir conectado')), ('blue', T('Sleep (S3)', 'Suspensão (S3)', 'Suspensión (S3)'), T('RAM powered', 'RAM alimentada', 'RAM alimentada')), ('violet', T('Hibernate (S4)', 'Hibernação (S4)', 'Hibernación (S4)'), T('RAM saved to disk', 'RAM salva no disco', 'RAM guardada en disco')), ('slate', T('Shut down (S5)', 'Desligado (S5)', 'Apagado (S5)'), T('Fast Startup saves kernel', 'Inicialização rápida salva o kernel', 'Inicio rápido guarda el kernel'))]
    for i, (col, n, d) in enumerate(st):
        x = 20 + i * 150; hgt = 150 - i * 22
        b += box(x, 210 - hgt, 136, hgt, col) + text(x + 68, 230, n[L] if isinstance(n, dict) else n, 13, 800) + text(x + 68, 252, d[L], 11, 500, MUTED, wrapn=20)
    b += text(80, 52, T('power use', 'consumo', 'consumo')[L], 12, 700, MUTED, 'start')
    return svg(W, H + 20, b, title)

def ch06_wireless(L):
    title = T('Wireless on a phone: range and typical use', 'Sem fio no celular: alcance e uso típico', 'Inalámbrico en el móvil: alcance y uso típico')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    rows = [('rose', 'NFC', T('~4 cm', '~4 cm', '~4 cm'), T('payments, badges, pairing', 'pagamentos, crachás, pareamento', 'pagos, tarjetas de acceso, emparejamiento'), 60), ('amber', 'UWB', T('~10–50 m, precise', '~10–50 m, preciso', '~10–50 m, preciso'), T('finding devices, car keys', 'localizar objetos, chaves de carro', 'localizar objetos, llaves de coche'), 150), ('blue', 'Bluetooth', T('~10 m+', '~10 m+', '~10 m+'), T('headsets, watches, cars', 'fones, relógios, carros', 'auriculares, relojes, coches'), 190), ('teal', 'Wi-Fi', T('~30–50 m indoors', '~30–50 m em ambiente interno', '~30–50 m en interiores'), T('most data, Wi-Fi Calling', 'a maioria dos dados, Wi-Fi Calling', 'la mayoría de datos, llamadas Wi-Fi'), 260), ('violet', T('Cellular 4G/5G', 'Celular 4G/5G', 'Móvil 4G/5G'), T('kilometers', 'quilômetros', 'kilómetros'), T('voice, data, hotspot', 'voz, dados, hotspot', 'voz, datos, punto de acceso'), 360), ('green', 'GPS / GNSS', T('satellites', 'satélites', 'satélites'), T('location (receive only)', 'localização (só recebe)', 'ubicación (solo recibe)'), 395)]
    for i, (col, n, rng, use, w) in enumerate(rows):
        y = 52 + i * 44
        b += text(140, y + 23, n[L] if isinstance(n, dict) else n, 13.5, 800, INK, 'end') + f"<rect x='150' y='{y + 6}' width='{w}' height='24' rx='5' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='2'/>"
        b += text(158, y + 23, rng[L], 11.5, 700, C[col][1], 'start') + text(560, y + 23, use[L], 11.5, 500, MUTED, 'start')
    return svg(W, H, b, title)

def ch06_mdm(L):
    title = T('Getting a device under management', 'Como um aparelho passa a ser gerenciado', 'Cómo un dispositivo pasa a estar gestionado')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    b += box(30, 60, 330, 120, 'blue') + text(195, 86, T('Company-owned', 'Da empresa', 'De la empresa')[L], 15, 800, C['blue'][1]) + text(195, 116, T('Apple Business Manager, Android zero-touch, Knox: enrolls itself at first power-on, full management, re-enrolls after reset', 'Apple Business Manager, zero-touch Android, Knox: se registra ao ligar, gerenciamento total, volta a se registrar após reset', 'Apple Business Manager, zero-touch Android, Knox: se inscribe al encender, gestión completa, se reinscribe tras restablecer')[L], 12, 500, INK, wrapn=44)
    b += box(420, 60, 330, 120, 'teal') + text(585, 86, T('Personal (BYOD)', 'Pessoal (BYOD)', 'Personal (BYOD)')[L], 15, 800, C['teal'][1]) + text(585, 116, T('Android work profile, Apple User Enrollment, or app protection (MAM): only work data is managed and wiped', 'Perfil de trabalho Android, User Enrollment da Apple ou proteção de apps (MAM): só os dados de trabalho são gerenciados e apagados', 'Perfil de trabajo Android, User Enrollment de Apple o protección de aplicaciones (MAM): solo se gestionan y borran los datos de trabajo')[L], 12, 500, INK, wrapn=44)
    b += arrow(195, 182, 360, 230) + arrow(585, 182, 420, 230)
    b += box(200, 230, 380, 70, 'violet') + text(390, 258, T('MDM policies + compliance', 'Políticas MDM + conformidade', 'Políticas MDM + cumplimiento')[L], 14, 800) + text(390, 282, T('lock, encryption, OS version, apps, Wi-Fi/VPN, wipe', 'bloqueio, criptografia, versão do SO, apps, Wi-Fi/VPN, apagar', 'bloqueo, cifrado, versión de SO, apps, Wi-Fi/VPN, borrado')[L], 11.5, 500, MUTED)
    b += text(W / 2, 322, T('Conditional access lets only compliant devices reach company email and files.', 'O acesso condicional só libera e-mail e arquivos para aparelhos em conformidade.', 'El acceso condicional solo permite el correo y archivos a dispositivos que cumplen.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch06_charging(L):
    title = T('"It won\'t charge" / "battery dies fast"', '"Não carrega" / "a bateria acaba rápido"', '"No carga" / "la batería dura poco"')[L]
    W, H = 780, 290; b = text(W / 2, 28, title, 19, 700)
    st = [('slate', T('Charge limit or setting?', 'Limite de carga ativado?', '¿Límite de carga activado?')), ('amber', T('Port: lint, damage, moisture', 'Porta: sujeira, dano, umidade', 'Puerto: pelusa, daño, humedad')), ('blue', T('Known-good charger + cable (enough W)', 'Carregador e cabo bons (W suficiente)', 'Cargador y cable buenos (W suficientes)')), ('teal', T('Battery health report', 'Relatório de saúde da bateria', 'Informe de salud de la batería')), ('violet', T('Background apps, signal, brightness', 'Apps em segundo plano, sinal, brilho', 'Apps en segundo plano, señal, brillo')), ('rose', T('Replace battery or charging board', 'Troque bateria ou placa de carga', 'Cambia batería o placa de carga'))]
    for i, (col, lab) in enumerate(st):
        x = 20 + i * 126
        b += box(x, 70, 112, 140, col) + text(x + 56, 96, str(i + 1), 16, 800, C[col][1]) + text(x + 56, 132, lab[L], 12, 600, INK, wrapn=15)
        if i < 5: b += arrow(x + 113, 140, x + 124, 140)
    b += text(W / 2, 256, T('Swollen battery at any step: stop, power off, remove safely, recycle.', 'Bateria estufada em qualquer passo: pare, desligue, retire com segurança, recicle.', 'Batería hinchada en cualquier paso: para, apaga, retírala con seguridad, recicla.')[L], 13, 700, C['rose'][1])
    return svg(W, H, b, title)

FIGS.update({'ch06-inside': ch06_inside, 'ch06-workflow': ch06_workflow, 'ch06-battery': ch06_battery, 'ch06-sleep': ch06_sleep, 'ch06-wireless': ch06_wireless, 'ch06-mdm': ch06_mdm, 'ch06-charging': ch06_charging})

# ---------------------------------------------------------------- Chapter 7 figures
def ch07_types(L):
    title = T('Which printer for which job?', 'Qual impressora para qual trabalho?', '¿Qué impresora para cada trabajo?')[L]
    W, H = 780, 300; b = text(W / 2, 28, title, 19, 700)
    it = [('blue', T('Laser', 'Laser', 'Láser'), T('office volume, sharp text', 'volume de escritório, texto nítido', 'volumen de oficina, texto nítido')), ('violet', T('Inkjet', 'Jato de tinta', 'Inyección de tinta'), T('color, photos, ink tanks', 'cor, fotos, tanques de tinta', 'color, fotos, depósitos de tinta')), ('amber', T('Thermal', 'Térmica', 'Térmica'), T('receipts, labels, tickets', 'cupons, etiquetas, ingressos', 'tiques, etiquetas, entradas')), ('slate', T('Impact', 'Matricial', 'Matricial'), T('multipart forms', 'formulários com cópias', 'formularios con copias')), ('green', '3D', T('prototypes, parts', 'protótipos, peças', 'prototipos, piezas'))]
    for i, (col, n, d) in enumerate(it):
        x = 20 + i * 150
        b += box(x, 70, 136, 170, col) + text(x + 68, 122, n[L] if isinstance(n, dict) else n, 17, 800, C[col][1], wrapn=11) + text(x + 68, 170, d[L], 12.5, 600, INK, wrapn=16)
    return svg(W, H, b, title)

def ch07_laser(L):
    title = T('The laser printing process', 'O processo de impressão a laser', 'El proceso de impresión láser')[L]
    W, H = 780, 460; b = text(W / 2, 28, title, 19, 700)
    cx, cy, r = 390, 248, 70
    b += f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#dcfce7' stroke='#15803d' stroke-width='3'/>" + text(cx, cy + 6, T('Drum', 'Cilindro', 'Tambor')[L], 16, 800, '#15803d')
    import math
    st = [(T('1 Processing', '1 Processamento', '1 Procesamiento'), T('page image in memory', 'imagem da página na memória', 'imagen de la página en memoria'), 'slate'), (T('2 Charging', '2 Carga', '2 Carga'), T('drum gets uniform charge', 'cilindro recebe carga uniforme', 'el tambor recibe carga uniforme'), 'blue'), (T('3 Exposing', '3 Exposição', '3 Exposición'), T('laser writes the image', 'o laser escreve a imagem', 'el láser escribe la imagen'), 'rose'), (T('4 Developing', '4 Revelação', '4 Revelado'), T('toner sticks to image', 'o toner gruda na imagem', 'el tóner se adhiere a la imagen'), 'violet'), (T('5 Transferring', '5 Transferência', '5 Transferencia'), T('toner moves to paper', 'o toner passa ao papel', 'el tóner pasa al papel'), 'teal'), (T('6 Fusing', '6 Fusão', '6 Fusión'), T('heat + pressure ~200 °C', 'calor + pressão ~200 °C', 'calor + presión ~200 °C'), 'amber'), (T('7 Cleaning', '7 Limpeza', '7 Limpieza'), T('blade removes leftovers', 'lâmina remove o resto', 'la cuchilla retira restos'), 'green')]
    for i, (n, d, col) in enumerate(st):
        a = -math.pi / 2 + i * 2 * math.pi / 7
        x = cx + 255 * math.cos(a); y = cy + 165 * math.sin(a)
        b += box(x - 95, y - 32, 190, 64, col, 8) + text(x, y - 6, n[L], 14, 800, C[col][1]) + text(x, y + 16, d[L], 11.5, 500, INK, wrapn=28)
        x2 = cx + (r + 6) * math.cos(a); y2 = cy + (r + 6) * math.sin(a)
        b += f"<line x1='{cx + 160 * math.cos(a)}' y1='{cy + 110 * math.sin(a)}' x2='{x2}' y2='{y2}' stroke='{LINE}' stroke-width='1.5' stroke-dasharray='4 3'/>"
    return svg(W, H, b, title)

def ch07_network(L):
    title = T('Three ways to deliver print jobs', 'Três formas de entregar trabalhos de impressão', 'Tres formas de enviar trabajos de impresión')[L]
    W, H = 780, 380; b = text(W / 2, 28, title, 19, 700)
    rows = [(T('Direct IP', 'IP direto', 'IP directo'), [('slate', 'PC'), ('blue', T('Printer\n(9100 / IPP)', 'Impressora\n(9100 / IPP)', 'Impresora\n(9100 / IPP)'))], T('simple; drivers on every PC', 'simples; driver em cada PC', 'sencillo; controlador en cada PC')),
            (T('Print server', 'Servidor de impressão', 'Servidor de impresión'), [('slate', 'PC'), ('violet', T('Print server\n(queues, drivers, GPO)', 'Servidor\n(filas, drivers, GPO)', 'Servidor\n(colas, controladores, GPO)')), ('blue', T('Printer', 'Impressora', 'Impresora'))], T('central control, quotas, pull printing', 'controle central, cotas, impressão segura', 'control central, cuotas, impresión segura')),
            (T('Cloud', 'Nuvem', 'Nube'), [('slate', T('PC anywhere', 'PC em qualquer lugar', 'PC en cualquier lugar')), ('teal', 'Universal Print'), ('blue', T('Printer', 'Impressora', 'Impresora'))], T('no on-premises server or VPN', 'sem servidor local nem VPN', 'sin servidor local ni VPN'))]
    for i, (n, chain, note) in enumerate(rows):
        y = 60 + i * 105
        b += text(30, y + 36, n[L], 14, 800, INK, 'start')
        x = 190
        for j, (col, lab) in enumerate(chain):
            b += box(x, y, 150, 62, col, 6) + text(x + 75, y + 28, lab[L] if isinstance(lab, dict) else lab, 12, 700, wrapn=30)
            if j < len(chain) - 1: b += arrow(x + 152, y + 31, x + 178, y + 31)
            x += 180
        b += text(190, y + 82, note[L], 12, 500, MUTED, 'start')
    return svg(W, H, b, title)

def ch07_pull(L):
    title = T('Secure pull printing', 'Impressão segura (pull printing)', 'Impresión segura (pull printing)')[L]
    W, H = 780, 260; b = text(W / 2, 28, title, 19, 700)
    st = [('slate', T('User prints', 'Usuário imprime', 'El usuario imprime')), ('violet', T('Job held on server', 'Trabalho retido no servidor', 'Trabajo retenido en el servidor')), ('amber', T('Badge / PIN at any printer', 'Crachá / PIN em qualquer impressora', 'Tarjeta / PIN en cualquier impresora')), ('green', T('Job released and printed', 'Trabalho liberado e impresso', 'Trabajo liberado e impreso')), ('rose', T('Unclaimed jobs deleted (e.g. 24 h)', 'Não retirados são apagados (ex.: 24 h)', 'Los no recogidos se borran (p. ej. 24 h)'))]
    for i, (col, lab) in enumerate(st):
        x = 20 + i * 150
        b += box(x, 80, 132, 110, col) + text(x + 66, 128, lab[L], 13, 700, INK, wrapn=15)
        if i < 4: b += arrow(x + 134, 135, x + 148, 135)
    b += text(W / 2, 232, T('No confidential pages left in trays, and far fewer wasted prints.', 'Nada de páginas confidenciais esquecidas na bandeja, e muito menos desperdício.', 'Ninguna página confidencial olvidada en la bandeja y mucho menos desperdicio.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)

def ch07_quality(L):
    title = T('Laser print defects and their usual causes', 'Defeitos de impressão laser e causas comuns', 'Defectos de impresión láser y sus causas habituales')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    def page(x, kind):
        o = f"<rect x='{x}' y='56' width='110' height='150' fill='#fff' stroke='#475569' stroke-width='2'/>"
        for j in range(6): o += f"<rect x='{x + 14}' y='{72 + j * 20}' width='{82 if j % 2 == 0 else 64}' height='7' fill='{'#cbd5e1' if kind == 'faded' else '#334155'}'/>"
        if kind == 'streak': o += f"<rect x='{x + 52}' y='56' width='4' height='150' fill='#111827'/>"
        if kind == 'repeat':
            for j in range(3): o += f"<circle cx='{x + 30}' cy='{80 + j * 50}' r='5' fill='#111827'/>"
        if kind == 'smear': o += f"<rect x='{x + 14}' y='112' width='90' height='20' fill='#64748b' opacity='.5'/>"
        if kind == 'ghost':
            for j in range(2): o += f"<rect x='{x + 22}' y='{152 + j * 20}' width='70' height='7' fill='#94a3b8' opacity='.6'/>"
        return o
    items = [('faded', T('Faded', 'Desbotado', 'Desvaído'), T('toner low or toner save', 'toner baixo ou economia', 'tóner bajo o ahorro')), ('streak', T('Vertical line', 'Linha vertical', 'Línea vertical'), T('scratched drum, blade', 'cilindro riscado, lâmina', 'tambor rayado, cuchilla')), ('repeat', T('Repeating marks', 'Marcas repetidas', 'Marcas repetidas'), T('roller/drum: measure gap', 'rolo/cilindro: meça a distância', 'rodillo/tambor: mide la distancia')), ('smear', T('Smears / rubs off', 'Borra / sai ao esfregar', 'Mancha / se borra')), ('ghost', T('Ghost image', 'Imagem fantasma', 'Imagen fantasma'), T('drum or fuser', 'cilindro ou fusor', 'tambor o fusor'))]
    items[3] = ('smear', T('Smears / rubs off', 'Borra / sai ao esfregar', 'Mancha / se borra'), T('fuser or paper setting', 'fusor ou tipo de papel', 'fusor o tipo de papel'))
    for i, (k, n, d) in enumerate(items):
        x = 30 + i * 148
        b += page(x, k) + text(x + 55, 232, n[L], 13.5, 800) + text(x + 55, 254, d[L], 11.5, 500, MUTED, wrapn=18)
    return svg(W, H, b, title)

FIGS.update({'ch07-types': ch07_types, 'ch07-laser': ch07_laser, 'ch07-network': ch07_network, 'ch07-pull': ch07_pull, 'ch07-quality': ch07_quality})

# ---------------------------------------------------------------- Chapter 8 figures
def ch08_deploy(L):
    title = T('Choosing how to install Windows', 'Escolhendo como instalar o Windows', 'Cómo elegir la forma de instalar Windows')[L]
    W, H = 780, 330; b = text(W / 2, 28, title, 19, 700)
    it = [('slate', T('Clean install', 'Instalação limpa', 'Instalación limpia'), T('1 PC, fresh start, broken system', '1 PC, recomeço, sistema quebrado', '1 PC, empezar de cero, sistema roto')), ('blue', T('In-place upgrade', 'Atualização in-place', 'Actualización en el sitio'), T('keep apps and files; also repairs', 'mantém apps e arquivos; também repara', 'conserva apps y archivos; también repara')), ('violet', T('Image + PXE / MECM', 'Imagem + PXE / MECM', 'Imagen + PXE / MECM'), T('many PCs on the office network', 'muitos PCs na rede do escritório', 'muchos PC en la red de la oficina')), ('teal', 'Windows Autopilot', T('cloud: user unboxes, Intune configures', 'nuvem: usuário desembala, Intune configura', 'nube: el usuario desembala, Intune configura')), ('amber', T('Unattended file', 'Arquivo de resposta', 'Archivo de respuesta'), T('autounattend.xml answers setup', 'autounattend.xml responde ao setup', 'autounattend.xml responde al programa'))]
    for i, (col, n, d) in enumerate(it):
        x = 20 + i * 150
        b += box(x, 70, 136, 200, col) + text(x + 68, 118, n[L] if isinstance(n, dict) else n, 14, 800, C[col][1], wrapn=14) + text(x + 68, 180, d[L], 12, 500, INK, wrapn=16)
    return svg(W, H, b, title)

def ch08_tools(L):
    title = T('Windows tools by job', 'Ferramentas do Windows por tarefa', 'Herramientas de Windows por tarea')[L]
    W, H = 780, 380; b = text(W / 2, 28, title, 19, 700)
    grp = [('blue', T('What happened?', 'O que aconteceu?', '¿Qué pasó?'), ['eventvwr.msc', 'perfmon /rel', 'msinfo32']), ('teal', T('What is slow?', 'O que está lento?', '¿Qué va lento?'), [T('Task Manager', 'Gerenciador de Tarefas', 'Administrador de tareas'), 'resmon', 'perfmon']), ('violet', T('Hardware and disks', 'Hardware e discos', 'Hardware y discos'), ['devmgmt.msc', 'diskmgmt.msc', 'dxdiag']), ('amber', T('Startup and services', 'Inicialização e serviços', 'Inicio y servicios'), ['services.msc', 'msconfig', 'taskschd.msc']), ('rose', T('Users and policy', 'Usuários e políticas', 'Usuarios y directivas'), ['lusrmgr.msc', 'gpedit.msc', 'secpol.msc']), ('slate', T('Deep settings', 'Configurações profundas', 'Ajustes avanzados'), ['regedit', 'certmgr.msc', 'compmgmt.msc'])]
    for i, (col, n, tools) in enumerate(grp):
        r, c = divmod(i, 3); x = 30 + c * 245; y = 56 + r * 158
        b += box(x, y, 225, 140, col) + text(x + 112, y + 28, n[L], 14, 800, C[col][1])
        for j, t in enumerate(tools):
            b += text(x + 112, y + 62 + j * 24, t[L] if isinstance(t, dict) else t, 13, 600, INK, mono=not isinstance(t, dict))
    return svg(W, H, b, title)

def ch08_join(L):
    title = T('Where accounts live: workgroup, domain, Entra ID', 'Onde ficam as contas: grupo de trabalho, domínio, Entra ID', 'Dónde están las cuentas: grupo de trabajo, dominio, Entra ID')[L]
    W, H = 780, 340; b = text(W / 2, 28, title, 19, 700)
    # workgroup
    b += text(130, 64, T('Workgroup', 'Grupo de trabalho', 'Grupo de trabajo')[L], 15, 800)
    for i in range(3): b += box(40 + i * 62, 90, 54, 44, 'slate', 4) + text(67 + i * 62, 117, 'PC', 12, 700)
    b += text(130, 160, T('accounts on each PC', 'contas em cada PC', 'cuentas en cada PC')[L], 12, 500, MUTED)
    # domain
    b += text(390, 64, T('AD domain', 'Domínio AD', 'Dominio AD')[L], 15, 800)
    b += box(330, 84, 120, 50, 'blue', 6) + text(390, 114, T('Domain controller', 'Controlador de domínio', 'Controlador de dominio')[L], 11.5, 700, wrapn=14)
    for i in range(3):
        b += box(300 + i * 62, 180, 54, 44, 'slate', 4) + text(327 + i * 62, 207, 'PC', 12, 700) + f"<line x1='{327 + i * 62}' y1='178' x2='390' y2='136' stroke='{C['blue'][1]}' stroke-width='2'/>"
    b += text(390, 250, T('Group Policy, on-premises', 'Política de Grupo, local', 'Directiva de grupo, local')[L], 12, 500, MUTED)
    # entra
    b += text(650, 64, 'Microsoft Entra ID', 15, 800)
    b += f"<ellipse cx='650' cy='112' rx='80' ry='30' fill='{C['teal'][0]}' stroke='{C['teal'][1]}' stroke-width='2'/>" + text(650, 117, T('Cloud + Intune', 'Nuvem + Intune', 'Nube + Intune')[L], 12.5, 700)
    for i in range(3):
        b += box(560 + i * 62, 180, 54, 44, 'slate', 4) + text(587 + i * 62, 207, 'PC', 12, 700) + f"<line x1='{587 + i * 62}' y1='178' x2='650' y2='142' stroke='{C['teal'][1]}' stroke-width='2' stroke-dasharray='5 4'/>"
    b += text(650, 250, T('anywhere with internet', 'em qualquer lugar com internet', 'desde cualquier lugar con internet')[L], 12, 500, MUTED)
    b += text(W / 2, 310, T('Hybrid join = domain-joined and registered in Entra ID at the same time.', 'Ingresso híbrido = no domínio e registrado no Entra ID ao mesmo tempo.', 'Unión híbrida = unido al dominio y registrado en Entra ID a la vez.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch08_recovery(L):
    title = T('Recovery options, lightest first', 'Opções de recuperação, da mais leve à mais pesada', 'Opciones de recuperación, de la más ligera a la más fuerte')[L]
    W, H = 780, 300; b = text(W / 2, 28, title, 19, 700)
    st = [('green', T('Roll back driver / uninstall update', 'Reverter driver / desinstalar atualização', 'Revertir controlador / desinstalar actualización')), ('teal', 'Safe Mode'), ('blue', T('System Restore', 'Restauração do Sistema', 'Restaurar sistema')), ('violet', T('Startup Repair', 'Reparo de Inicialização', 'Reparación de inicio')), ('amber', T('In-place repair upgrade', 'Reparo por atualização in-place', 'Reparación con actualización')), ('rose', T('Reset this PC', 'Restaurar o PC', 'Restablecer este PC'))]
    for i, (col, lab) in enumerate(st):
        x = 20 + i * 126; hgt = 120 + i * 16
        b += box(x, 230 - hgt, 112, hgt, col) + text(x + 56, 230 - hgt + 30, str(i + 1), 16, 800, C[col][1]) + text(x + 56, 230 - hgt + 62, lab[L] if isinstance(lab, dict) else lab, 12, 600, INK, wrapn=14)
    b += text(W / 2, 266, T('Each step removes more of the user\'s setup. Back up data before the last two.', 'Cada passo apaga mais da configuração do usuário. Faça backup antes dos dois últimos.', 'Cada paso borra más de la configuración del usuario. Haz copia antes de los dos últimos.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

FIGS.update({'ch08-deploy': ch08_deploy, 'ch08-tools': ch08_tools, 'ch08-join': ch08_join, 'ch08-recovery': ch08_recovery})

# ---------------------------------------------------------------- Chapter 9 figures
def _term(x, y, w, h, title, lines, color='#0f172a'):
    b = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='{color}' stroke='#334155' stroke-width='2'/>"
    b += f"<rect x='{x}' y='{y}' width='{w}' height='26' rx='10' fill='#1e293b'/><rect x='{x}' y='{y + 16}' width='{w}' height='10' fill='#1e293b'/>"
    b += ''.join(f"<circle cx='{x + 14 + i * 14}' cy='{y + 13}' r='4.5' fill='{c}'/>" for i, c in enumerate(['#f87171', '#fbbf24', '#4ade80']))
    b += text(x + w / 2, y + 18, title, 12, 700, '#e2e8f0')
    for i, (ln, col) in enumerate(lines):
        b += text(x + 12, y + 50 + i * 20, ln, 12, 500, col, anchor='start', mono=True)
    return b

def ch09_shells(L):
    title = T('Three shells a technician uses', 'Três shells que um técnico usa', 'Tres shells que usa un técnico')[L]
    W, H = 800, 330; b = text(W / 2, 28, title, 19, 700)
    G, Y, Wt = '#86efac', '#fde68a', '#e2e8f0'
    b += _term(16, 48, 248, 200, 'Command Prompt', [('C:\\Users\\ana>ipconfig', G), ('IPv4 Address: 10.0.0.25', Wt), ('Default Gateway: 10.0.0.1', Wt), ('', Wt), ('C:\\Users\\ana>dir /a', G), ('  12 File(s)  4,210 bytes', Wt)])
    b += _term(276, 48, 248, 200, 'PowerShell 7 (pwsh)', [('PS C:\\> Get-Service |', G), ('>> Where Status -eq', G), ('>>   Stopped', G), ('Status  Name', Y), ('------  ----', Y), ('Stopped Spooler', Wt)], '#012456')
    b += _term(536, 48, 248, 200, 'Bash (Linux, macOS, WSL)', [('ana@srv:~$ ls -l', G), ('-rw-r--r-- 1 ana report.txt', Wt), ('ana@srv:~$ df -h /', G), ('Size Used Avail Use%', Y), ('50G  31G  19G   62%', Wt)])
    notes = [T('Text in, text out. Classic commands, batch files (.bat, .cmd).', 'Entra texto, sai texto. Comandos clássicos, arquivos em lote (.bat, .cmd).', 'Entra texto, sale texto. Comandos clásicos, archivos por lotes (.bat, .cmd).'),
             T('Objects through a pipeline. Cmdlets Verb-Noun, scripts (.ps1).', 'Objetos passando por um pipeline. Cmdlets Verbo-Substantivo, scripts (.ps1).', 'Objetos por una canalización. Cmdlets Verbo-Sustantivo, scripts (.ps1).'),
             T('Text streams and small tools. Scripts (.sh). Chapter 10.', 'Fluxos de texto e ferramentas pequenas. Scripts (.sh). Capítulo 10.', 'Flujos de texto y herramientas pequeñas. Scripts (.sh). Capítulo 10.')]
    for i, n in enumerate(notes): b += text(140 + i * 260, 272, n[L], 12.5, 600, MUTED, wrapn=34)
    return svg(W, H, b, title)

def ch09_path(L):
    title = T('Absolute and relative paths', 'Caminhos absolutos e relativos', 'Rutas absolutas y relativas')[L]
    W, H = 780, 340; b = text(W / 2, 28, title, 19, 700)
    nodes = [(40, 60, 'C:\\', 'slate'), (90, 110, 'Users', 'slate'), (140, 160, 'ana', 'blue'), (190, 210, 'Documents', 'teal'), (190, 260, 'Downloads', 'slate'), (90, 300, 'Windows', 'slate')]
    for x, y, lab, col in nodes: b += box(x, y - 20, 130, 32, col, 6) + text(x + 65, y + 1, lab, 13, 700)
    for (x1, y1), (x2, y2) in [((60, 72), (90, 104)), ((110, 122), (140, 154)), ((160, 172), (190, 204)), ((160, 172), (190, 254)), ((60, 72), (90, 294))]:
        b += f"<path d='M{x1} {y1} V{y2 - 4} H{x2}' fill='none' stroke='{LINE}' stroke-width='2'/>"
    b += box(380, 60, 380, 92, 'blue', 8)
    b += text(570, 84, T('Absolute: starts at the root', 'Absoluto: começa na raiz', 'Absoluta: empieza en la raíz')[L], 14, 800, C['blue'][1])
    b += text(570, 112, 'C:\\Users\\ana\\Documents', 14, 600, INK, mono=True) + text(570, 136, T('works from anywhere', 'funciona de qualquer lugar', 'funciona desde cualquier lugar')[L], 12, 500, MUTED)
    b += box(380, 172, 380, 120, 'teal', 8)
    b += text(570, 196, T('Relative: starts where you are', 'Relativo: começa onde você está', 'Relativa: empieza donde estás')[L], 14, 800, C['teal'][1])
    b += text(570, 222, T('You are in  C:\\Users\\ana\\Documents', 'Você está em  C:\\Users\\ana\\Documents', 'Estás en  C:\\Users\\ana\\Documents')[L], 12, 500, MUTED)
    b += text(570, 248, 'cd ..\\Downloads', 14, 600, INK, mono=True) + text(570, 274, T('.. = one level up   . = here', '.. = um nível acima   . = aqui', '.. = un nivel arriba   . = aquí')[L], 12, 600, MUTED)
    b += text(570, 318, T('Spaces in a path? Use quotes: cd "Program Files"', 'Espaços no caminho? Use aspas: cd "Program Files"', '¿Espacios en la ruta? Usa comillas: cd "Program Files"')[L], 12, 600, MUTED)
    return svg(W, H, b, title)

def ch09_pipeline(L):
    title = T('The PowerShell pipeline passes objects, not text', 'O pipeline do PowerShell passa objetos, não texto', 'La canalización de PowerShell pasa objetos, no texto')[L]
    W, H = 800, 300; b = text(W / 2, 28, title, 19, 700)
    st = [('blue', 'Get-Service', T('all services (objects)', 'todos os serviços (objetos)', 'todos los servicios (objetos)')),
          ('teal', 'Where-Object', T('keep Status -eq Stopped', 'mantém Status -eq Stopped', 'deja Status -eq Stopped')),
          ('violet', 'Sort-Object', T('order by Name', 'ordena por Name', 'ordena por Name')),
          ('amber', 'Select-Object', T('only Name, StartType', 'só Name, StartType', 'solo Name, StartType')),
          ('green', 'Export-Csv', T('save a report file', 'salva um relatório', 'guarda un informe'))]
    for i, (col, cmd, d) in enumerate(st):
        x = 14 + i * 157
        b += box(x, 66, 140, 110, col) + text(x + 70, 100, cmd, 13.5, 800, C[col][1], mono=True) + text(x + 70, 130, d[L], 12, 600, INK, wrapn=18)
        if i < 4: b += arrow(x + 140, 121, x + 157, 121)
    for i, n in enumerate([120, 7, 7, 7, 1]):
        x = 14 + i * 157 + 70
        b += text(x, 200, f"{n} " + (T('objects', 'objetos', 'objetos')[L] if i < 4 else T('file', 'arquivo', 'archivo')[L]), 12, 700, MUTED)
    b += box(60, 222, 680, 56, 'slate', 8)
    b += text(400, 246, "Get-Service | Where-Object Status -eq 'Stopped' | Sort-Object Name |", 12.5, 600, INK, mono=True)
    b += text(400, 266, "Select-Object Name, StartType | Export-Csv stopped.csv -NoTypeInformation", 12.5, 600, INK, mono=True)
    return svg(W, H, b, title)

def ch09_netflow(L):
    title = T('Network commands in troubleshooting order', 'Comandos de rede na ordem do diagnóstico', 'Comandos de red en el orden del diagnóstico')[L]
    W, H = 800, 410; b = text(W / 2, 28, title, 19, 700)
    rows = [('ipconfig /all', T('Do I have a valid IP, mask, gateway and DNS? 169.254.x.x = no DHCP.', 'Tenho IP, máscara, gateway e DNS válidos? 169.254.x.x = sem DHCP.', '¿Tengo IP, máscara, puerta de enlace y DNS válidos? 169.254.x.x = sin DHCP.'), 'blue'),
            ('ping 127.0.0.1', T('Is the TCP/IP stack on this PC working?', 'A pilha TCP/IP deste PC funciona?', '¿Funciona la pila TCP/IP de este PC?'), 'slate'),
            ('ping 10.0.0.1', T('Can I reach my default gateway (the local network)?', 'Alcanço meu gateway padrão (a rede local)?', '¿Llego a mi puerta de enlace (la red local)?'), 'teal'),
            ('ping 8.8.8.8', T('Can I reach the internet by IP address?', 'Alcanço a internet pelo endereço IP?', '¿Llego a internet por dirección IP?'), 'violet'),
            ('nslookup example.com', T('Do names resolve? IP works but names fail = DNS.', 'Os nomes resolvem? IP funciona e nome não = DNS.', '¿Se resuelven los nombres? IP sí y nombres no = DNS.'), 'amber'),
            ('tracert / pathping', T('Where along the path do packets stop or get lost?', 'Em que ponto do caminho os pacotes param ou se perdem?', '¿En qué punto del camino se detienen o pierden los paquetes?'), 'rose'),
            ('Test-NetConnection -Port 443', T('Is a specific service port open on the server?', 'Uma porta de serviço específica está aberta no servidor?', '¿Está abierto un puerto de servicio concreto en el servidor?'), 'green')]
    for i, (cmd, d, col) in enumerate(rows):
        y = 50 + i * 46
        b += box(20, y, 270, 36, col, 6) + text(155, y + 23, cmd, 13, 700, C[col][1], mono=True)
        b += text(306, y + 23, d[L], 13, 500, INK, anchor='start')
        if i < 6: b += arrow(155, y + 36, 155, y + 46)
    b += text(W / 2, 396, T('Stop at the first step that fails: that is the layer to fix.', 'Pare no primeiro passo que falhar: essa é a camada a consertar.', 'Detente en el primer paso que falle: esa es la capa que hay que arreglar.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)

def ch09_script(L):
    title = T('Safe automation: from idea to fleet', 'Automação segura: da ideia à frota', 'Automatización segura: de la idea a la flota')[L]
    W, H = 800, 290; b = text(W / 2, 28, title, 19, 700)
    st = [('blue', T('Write', 'Escrever', 'Escribir'), T('small steps, comments, variables at the top', 'passos pequenos, comentários, variáveis no topo', 'pasos pequeños, comentarios, variables arriba')),
          ('teal', T('Test', 'Testar', 'Probar'), T('lab VM first, -WhatIf, one test PC', 'VM de teste primeiro, -WhatIf, um PC de teste', 'VM de pruebas primero, -WhatIf, un PC de prueba')),
          ('violet', T('Review', 'Revisar', 'Revisar'), T('peer review, sign the script, store in Git', 'revisão por colega, assinar o script, guardar no Git', 'revisión por un compañero, firmar el script, guardarlo en Git')),
          ('amber', T('Deploy', 'Implantar', 'Implementar'), T('pilot group, then everyone (Intune, Task Scheduler)', 'grupo piloto, depois todos (Intune, Agendador)', 'grupo piloto, luego todos (Intune, Programador)')),
          ('green', T('Log', 'Registrar', 'Registrar'), T('log what changed, check results, keep a rollback', 'registre o que mudou, confira, tenha como desfazer', 'registra qué cambió, revisa, ten cómo deshacer'))]
    for i, (col, h, d) in enumerate(st):
        x = 14 + i * 157
        b += box(x, 60, 140, 150, col) + text(x + 70, 92, f"{i + 1}. {h[L]}", 15, 800, C[col][1]) + text(x + 70, 124, d[L], 12, 500, INK, wrapn=18)
        if i < 4: b += arrow(x + 140, 135, x + 157, 135)
    b += text(W / 2, 246, T('A script repeats mistakes as fast as it repeats good work.', 'Um script repete erros tão rápido quanto repete acertos.', 'Un script repite errores tan rápido como repite aciertos.')[L], 14, 700, C['rose'][1])
    b += text(W / 2, 270, T('Never run code you don\'t understand, especially as administrator.', 'Nunca rode código que você não entende, ainda mais como administrador.', 'Nunca ejecutes código que no entiendes, menos aún como administrador.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

FIGS.update({'ch09-shells': ch09_shells, 'ch09-path': ch09_path, 'ch09-pipeline': ch09_pipeline, 'ch09-netflow': ch09_netflow, 'ch09-script': ch09_script})

# ---------------------------------------------------------------- Chapter 10 figures
def ch10_mac(L):
    title = T('macOS tools a technician uses', 'Ferramentas do macOS que um técnico usa', 'Herramientas de macOS que usa un técnico')[L]
    W, H = 800, 360; b = text(W / 2, 28, title, 19, 700)
    items = [('blue', 'System Settings', T('accounts, network, privacy, updates', 'contas, rede, privacidade, atualizações', 'cuentas, red, privacidad, actualizaciones')),
             ('teal', 'Finder', T('files, drives, network shares', 'arquivos, discos, compartilhamentos', 'archivos, discos, recursos compartidos')),
             ('violet', 'Spotlight (Cmd+Space)', T('find and open anything', 'achar e abrir qualquer coisa', 'buscar y abrir cualquier cosa')),
             ('amber', 'Activity Monitor', T('CPU, memory, energy, disk, network', 'CPU, memória, energia, disco, rede', 'CPU, memoria, energía, disco, red')),
             ('rose', T('Force Quit (Opt+Cmd+Esc)', 'Forçar Encerrar (Opt+Cmd+Esc)', 'Forzar salida (Opt+Cmd+Esc)'), T('close a frozen app', 'fechar um app travado', 'cerrar una app colgada')),
             ('green', 'Disk Utility', T('First Aid, erase, APFS volumes', 'Primeiros Socorros, apagar, volumes APFS', 'Primeros auxilios, borrar, volúmenes APFS')),
             ('slate', 'Keychain Access', T('saved passwords and certificates', 'senhas e certificados salvos', 'contraseñas y certificados guardados')),
             ('blue', 'Time Machine', T('automatic hourly backups', 'backups automáticos a cada hora', 'copias automáticas cada hora')),
             ('teal', 'Terminal', T('zsh shell, same commands as Linux', 'shell zsh, mesmos comandos do Linux', 'shell zsh, mismos comandos que Linux')),
             ('violet', 'Console', T('system logs and crash reports', 'logs do sistema e relatórios de falha', 'registros y informes de fallos')),
             ('amber', 'FileVault', T('full-disk encryption', 'criptografia do disco', 'cifrado del disco')),
             ('rose', T('macOS Recovery', 'Recuperação do macOS', 'Recuperación de macOS'), T('reinstall, restore, Startup Security', 'reinstalar, restaurar, Segurança de Inicialização', 'reinstalar, restaurar, Seguridad de arranque'))]
    for i, (col, h, d) in enumerate(items):
        r, c = divmod(i, 3); x = 20 + c * 256; y = 50 + r * 74
        hh = h if isinstance(h, str) else h[L]
        b += box(x, y, 244, 64, col, 8) + text(x + 122, y + 26, hh, 13.5, 800, C[col][1]) + text(x + 122, y + 48, d[L], 11.5, 500, INK)
    return svg(W, H, b, title)

def ch10_fhs(L):
    title = T('The Linux directory tree: everything starts at /', 'A árvore de diretórios do Linux: tudo começa em /', 'El árbol de directorios de Linux: todo empieza en /')[L]
    W, H = 800, 400; b = text(W / 2, 28, title, 19, 700)
    b += box(360, 46, 80, 34, 'slate', 6) + text(400, 69, '/', 18, 800)
    dirs = [('/etc', T('configuration files', 'arquivos de configuração', 'archivos de configuración'), 'blue'),
            ('/home', T('users\' personal folders', 'pastas pessoais dos usuários', 'carpetas personales de los usuarios'), 'teal'),
            ('/root', T('home of the root user', 'pasta do usuário root', 'carpeta del usuario root'), 'rose'),
            ('/var', T('changing data; /var/log = logs', 'dados variáveis; /var/log = logs', 'datos variables; /var/log = registros'), 'amber'),
            ('/usr', T('installed programs and libraries', 'programas e bibliotecas instalados', 'programas y bibliotecas instalados'), 'violet'),
            ('/bin /sbin', T('essential commands', 'comandos essenciais', 'comandos esenciales'), 'green'),
            ('/boot', T('kernel and bootloader files', 'kernel e arquivos de boot', 'kernel y archivos de arranque'), 'slate'),
            ('/dev', T('devices as files (/dev/sda)', 'dispositivos como arquivos (/dev/sda)', 'dispositivos como archivos (/dev/sda)'), 'blue'),
            ('/tmp', T('temporary files, cleared often', 'arquivos temporários', 'archivos temporales'), 'teal'),
            ('/mnt /media', T('mounted drives and USB sticks', 'discos montados e pendrives', 'discos montados y memorias USB'), 'amber'),
            ('/opt', T('optional third-party software', 'software opcional de terceiros', 'software opcional de terceros'), 'violet'),
            ('/proc', T('live kernel and process info', 'informações do kernel e processos', 'información del kernel y procesos'), 'green')]
    for i, (d, desc, col) in enumerate(dirs):
        c, r = divmod(i, 6); x = 40 + c * 380; y = 100 + r * 48
        b += f"<path d='M400 80 V92 H{x + 60} V{y}' fill='none' stroke='{LINE}' stroke-width='1.5'/>" if r == 0 else ''
        b += box(x, y, 120, 36, col, 6) + text(x + 60, y + 23, d, 13, 800, C[col][1], mono=True) + text(x + 132, y + 23, desc[L], 12.5, 500, INK, anchor='start')
    b += text(W / 2, 392, T('No drive letters: other disks are mounted as folders inside this one tree.', 'Sem letras de unidade: outros discos são montados como pastas dentro desta árvore.', 'Sin letras de unidad: los otros discos se montan como carpetas dentro de este árbol.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch10_perms(L):
    title = T('Reading Linux permissions', 'Lendo permissões do Linux', 'Cómo leer los permisos de Linux')[L]
    W, H = 800, 330; b = text(W / 2, 28, title, 19, 700)
    b += text(W / 2, 74, '-rwxr-x---  1  ana  finance  4096  report.sh', 20, 700, INK, mono=True)
    segs = [(137, 10, 'slate', T('type', 'tipo', 'tipo'), T('- file, d dir, l link', '- arquivo, d pasta, l link', '- archivo, d carpeta, l enlace')),
            (149, 34, 'blue', T('owner (u)', 'dono (u)', 'propietario (u)'), 'rwx = 4+2+1 = 7'),
            (185, 34, 'teal', T('group (g)', 'grupo (g)', 'grupo (g)'), 'r-x = 4+0+1 = 5'),
            (221, 34, 'amber', T('others (o)', 'outros (o)', 'otros (o)'), '--- = 0')]
    for x, w, col, lab, val in segs:
        b += f"<rect x='{x}' y='84' width='{w}' height='8' rx='3' fill='{C[col][1]}'/>"
    for i, (x, w, col, lab, val) in enumerate(segs):
        bx = 40 + i * 185
        b += f"<line x1='{x + w / 2}' y1='92' x2='{bx + 85}' y2='128' stroke='{C[col][1]}' stroke-width='2'/>"
        b += box(bx, 128, 170, 70, col, 8) + text(bx + 85, 154, lab[L], 14, 800, C[col][1]) + text(bx + 85, 180, val if isinstance(val, str) else val[L], 12.5, 600, INK, mono=isinstance(val, str))
    b += box(40, 216, 720, 92, 'slate', 8)
    b += text(400, 242, T('r = read (4)   w = write (2)   x = execute / enter a directory (1)', 'r = ler (4)   w = gravar (2)   x = executar / entrar na pasta (1)', 'r = leer (4)   w = escribir (2)   x = ejecutar / entrar en la carpeta (1)')[L], 14, 700, INK)
    b += text(400, 268, 'chmod 750 report.sh      chmod u+x,o-r report.sh      chown ana:finance report.sh', 13, 600, INK, mono=True)
    b += text(400, 292, T('Common: 644 files, 755 programs and folders, 600 private keys', 'Comuns: 644 arquivos, 755 programas e pastas, 600 chaves privadas', 'Habituales: 644 archivos, 755 programas y carpetas, 600 claves privadas')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch10_packages(L):
    title = T('Installing software on Linux with a package manager', 'Instalando software no Linux com um gerenciador de pacotes', 'Instalar software en Linux con un gestor de paquetes')[L]
    W, H = 800, 300; b = text(W / 2, 28, title, 19, 700)
    b += box(20, 70, 200, 120, 'violet') + text(120, 100, T('Repositories', 'Repositórios', 'Repositorios')[L], 15, 800, C['violet'][1]) + text(120, 130, T('signed packages from the distribution', 'pacotes assinados da distribuição', 'paquetes firmados de la distribución')[L], 12, 500, INK, wrapn=22)
    b += arrow(220, 130, 290, 130)
    b += box(290, 60, 220, 140, 'blue') + text(400, 88, T('Package manager', 'Gerenciador de pacotes', 'Gestor de paquetes')[L], 15, 800, C['blue'][1])
    b += text(400, 116, 'sudo apt update', 13, 600, INK, mono=True) + text(400, 138, 'sudo apt install nginx', 13, 600, INK, mono=True) + text(400, 160, 'sudo dnf install nginx', 13, 600, INK, mono=True) + text(400, 184, T('resolves dependencies', 'resolve dependências', 'resuelve dependencias')[L], 12, 500, MUTED)
    b += arrow(510, 130, 580, 130)
    b += box(580, 70, 200, 120, 'green') + text(680, 100, T('Your system', 'Seu sistema', 'Tu sistema')[L], 15, 800, C['green'][1]) + text(680, 130, T('programs, libraries, services, updates', 'programas, bibliotecas, serviços, atualizações', 'programas, bibliotecas, servicios, actualizaciones')[L], 12, 500, INK, wrapn=22)
    rows = [('Debian, Ubuntu, Mint', 'apt  (.deb)'), ('RHEL, Fedora, Rocky, Alma', 'dnf  (.rpm)'), ('openSUSE', 'zypper  (.rpm)'), ('Arch', 'pacman'), (T('Any distro', 'Qualquer distro', 'Cualquier distro')[L], 'snap / flatpak')]
    for i, (d, m) in enumerate(rows):
        x = 20 + i * 154
        b += text(x + 72, 232, d, 11.5, 700, INK, wrapn=18) + text(x + 72, 270, m, 12, 600, C['blue'][1], mono=True)
    return svg(W, H, b, title)

def ch10_boot(L):
    title = T('How Linux starts', 'Como o Linux inicia', 'Cómo arranca Linux')[L]
    W, H = 800, 250; b = text(W / 2, 28, title, 19, 700)
    st = [('slate', 'UEFI', T('firmware, Secure Boot', 'firmware, Secure Boot', 'firmware, Secure Boot')),
          ('blue', 'GRUB', T('bootloader: pick a kernel', 'carregador: escolhe o kernel', 'cargador: elige el kernel')),
          ('violet', 'Kernel', T('drivers, mounts the root /', 'drivers, monta a raiz /', 'controladores, monta la raíz /')),
          ('teal', 'systemd', T('PID 1: starts services', 'PID 1: inicia serviços', 'PID 1: inicia servicios')),
          ('green', T('Login', 'Login', 'Inicio de sesión'), T('graphical or text target', 'modo gráfico ou texto', 'modo gráfico o texto'))]
    for i, (col, h, d) in enumerate(st):
        x = 14 + i * 157; hh = h if isinstance(h, str) else h[L]
        b += box(x, 60, 140, 110, col) + text(x + 70, 94, hh, 16, 800, C[col][1]) + text(x + 70, 124, d[L], 12, 500, INK, wrapn=18)
        if i < 4: b += arrow(x + 140, 115, x + 157, 115)
    b += text(W / 2, 206, 'systemctl status sshd     journalctl -b -p err     sudo systemctl enable --now nginx', 12.5, 600, INK, mono=True)
    b += text(W / 2, 232, T('Logs of every step: journalctl. Services: systemctl.', 'Logs de cada etapa: journalctl. Serviços: systemctl.', 'Registros de cada paso: journalctl. Servicios: systemctl.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

FIGS.update({'ch10-mac': ch10_mac, 'ch10-fhs': ch10_fhs, 'ch10-perms': ch10_perms, 'ch10-packages': ch10_packages, 'ch10-boot': ch10_boot})

# ---------------------------------------------------------------- Chapter 11 figures
def ch11_hyper(L):
    title = T('Type 1 and Type 2 hypervisors', 'Hipervisores Tipo 1 e Tipo 2', 'Hipervisores de tipo 1 y tipo 2')[L]
    W, H = 800, 360; b = text(W / 2, 28, title, 19, 700)
    def stack(x, layers, head):
        out = text(x + 165, 62, head, 15, 800)
        y = 80
        for col, lab in layers:
            if isinstance(lab, list):
                n = len(lab); w = (330 - (n - 1) * 8) / n
                for i, l2 in enumerate(lab): out += box(x + i * (w + 8), y, w, 46, col, 6) + text(x + i * (w + 8) + w / 2, y + 28, l2, 12, 700, wrapn=12)
            else:
                two = len(lab) > 44
                out += box(x, y, 330, 46, col, 6) + text(x + 165, y + (21 if two else 28), lab, 12 if two else 13, 700, wrapn=46)
            y += 54
        return out
    vm = T('VM', 'VM', 'VM')[L]
    b += stack(30, [('teal', [vm + ' 1', vm + ' 2', vm + ' 3']), ('blue', T('Hypervisor (Hyper-V, ESXi, Proxmox, KVM)', 'Hipervisor (Hyper-V, ESXi, Proxmox, KVM)', 'Hipervisor (Hyper-V, ESXi, Proxmox, KVM)')[L]), ('slate', T('Hardware', 'Hardware', 'Hardware')[L])], T('Type 1: bare metal', 'Tipo 1: bare metal', 'Tipo 1: bare metal')[L])
    b += stack(440, [('teal', [vm + ' 1', vm + ' 2']), ('violet', T('Hypervisor app (VirtualBox, VMware Workstation, Parallels, UTM)', 'App hipervisor (VirtualBox, VMware Workstation, Parallels, UTM)', 'App hipervisor (VirtualBox, VMware Workstation, Parallels, UTM)')[L]), ('blue', T('Host OS (Windows, macOS, Linux)', 'SO hospedeiro (Windows, macOS, Linux)', 'SO anfitrión (Windows, macOS, Linux)')[L]), ('slate', T('Hardware', 'Hardware', 'Hardware')[L])], T('Type 2: hosted', 'Tipo 2: hospedado', 'Tipo 2: alojado')[L])
    b += text(195, 260, T('Servers and data centers: fast, efficient', 'Servidores e data centers: rápido, eficiente', 'Servidores y centros de datos: rápido, eficiente')[L], 12.5, 600, MUTED)
    b += text(605, 316, T('Desktops and labs: easy, runs beside your apps', 'Desktops e laboratórios: fácil, roda junto aos seus apps', 'Escritorios y laboratorios: fácil, junto a tus apps')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch11_vnet(L):
    title = T('Virtual network modes', 'Modos de rede virtual', 'Modos de red virtual')[L]
    W, H = 800, 230; b = text(W / 2, 28, title, 19, 700)
    modes = [('blue', 'NAT', T('VM shares the host\'s IP to reach the internet; outsiders can\'t reach the VM. Default and safest for labs.', 'A VM usa o IP do hospedeiro para sair à internet; ninguém de fora alcança a VM. Padrão e mais seguro para laboratórios.', 'La VM usa la IP del anfitrión para salir a internet; nadie de fuera llega a la VM. Predeterminado y más seguro para laboratorios.')),
             ('teal', T('Bridged (External)', 'Bridge (Externa)', 'Puente (Externa)'), T('VM joins the real network with its own IP from DHCP, like another PC on the LAN.', 'A VM entra na rede real com IP próprio do DHCP, como mais um PC na LAN.', 'La VM entra en la red real con su propia IP del DHCP, como otro PC de la LAN.')),
             ('amber', T('Host-only / Internal', 'Somente hospedeiro / Interna', 'Solo anfitrión / Interna'), T('VMs talk to each other (and maybe the host) only. Isolated: perfect for malware and attack labs.', 'As VMs só falam entre si (e talvez com o hospedeiro). Isoladas: perfeitas para laboratórios de malware e ataques.', 'Las VM solo hablan entre sí (y quizá con el anfitrión). Aisladas: perfectas para laboratorios de malware y ataques.'))]
    for i, (col, h, d) in enumerate(modes):
        x = 20 + i * 258
        b += box(x, 50, 240, 140, col) + text(x + 120, 80, h if isinstance(h, str) else h[L], 16, 800, C[col][1]) + text(x + 120, 110, d[L], 12.5, 500, INK, wrapn=30)
    b += text(W / 2, 214, T('Pick the mode on purpose: an infected test VM must never be bridged to the office network.', 'Escolha o modo de propósito: uma VM de teste infectada nunca deve estar em bridge com a rede do escritório.', 'Elige el modo a propósito: una VM de pruebas infectada nunca debe estar en puente con la red de la oficina.')[L], 12.5, 700, C['rose'][1])
    return svg(W, H, b, title)

def ch11_models(L):
    title = T('Who manages what: on-premises, IaaS, PaaS, SaaS', 'Quem gerencia o quê: local, IaaS, PaaS, SaaS', 'Quién gestiona qué: local, IaaS, PaaS, SaaS')[L]
    W, H = 800, 420; b = text(W / 2, 28, title, 19, 700)
    layers = [T('Data and users', 'Dados e usuários', 'Datos y usuarios'), T('Application', 'Aplicação', 'Aplicación'), T('Runtime and middleware', 'Runtime e middleware', 'Runtime y middleware'), T('Operating system', 'Sistema operacional', 'Sistema operativo'), T('Virtualization', 'Virtualização', 'Virtualización'), T('Servers, storage', 'Servidores, armazenamento', 'Servidores, almacenamiento'), T('Network, data center', 'Rede, data center', 'Red, centro de datos')]
    cols = [(T('On-premises', 'Local', 'Local'), 7), ('IaaS', 4), ('PaaS', 2), ('SaaS', 1)]
    for c, (name, you) in enumerate(cols):
        x = 40 + c * 186
        b += text(x + 85, 62, name if isinstance(name, str) else name[L], 15, 800)
        for r, lay in enumerate(layers):
            mine = r < you if c else True
            col = 'blue' if mine else 'slate'
            if c == 3 and r == 0: col = 'amber'
            b += box(x, 74 + r * 42, 170, 36, col, 5) + text(x + 85, 97 + r * 42, lay[L], 11.5, 600, INK if mine else MUTED)
    b += box(150, 384, 18, 16, 'blue', 3) + text(176, 397, T('you manage', 'você gerencia', 'gestionas tú')[L], 12.5, 600, INK, anchor='start')
    b += box(330, 384, 18, 16, 'slate', 3) + text(356, 397, T('provider manages', 'o provedor gerencia', 'gestiona el proveedor')[L], 12.5, 600, INK, anchor='start')
    b += box(530, 384, 18, 16, 'amber', 3) + text(556, 397, T('always yours: data, accounts', 'sempre seu: dados, contas', 'siempre tuyo: datos, cuentas')[L], 12.5, 600, INK, anchor='start')
    return svg(W, H, b, title)

def ch11_deploy(L):
    title = T('Cloud deployment models', 'Modelos de implantação de nuvem', 'Modelos de implementación de nube')[L]
    W, H = 800, 230; b = text(W / 2, 28, title, 19, 700)
    m = [('blue', T('Public', 'Pública', 'Pública'), T('Shared provider infrastructure (Azure, AWS, Google Cloud). Pay as you go, huge scale.', 'Infraestrutura compartilhada do provedor (Azure, AWS, Google Cloud). Paga pelo uso, escala enorme.', 'Infraestructura compartida del proveedor (Azure, AWS, Google Cloud). Pago por uso, escala enorme.')),
         ('violet', T('Private', 'Privada', 'Privada'), T('Dedicated to one organization, in its data center or hosted. More control, more cost.', 'Dedicada a uma organização, no data center dela ou hospedada. Mais controle, mais custo.', 'Dedicada a una organización, en su centro de datos o alojada. Más control, más coste.')),
         ('teal', T('Hybrid', 'Híbrida', 'Híbrida'), T('Private and public connected, workloads move between them. The most common in companies.', 'Privada e pública conectadas, cargas se movem entre elas. A mais comum nas empresas.', 'Privada y pública conectadas, las cargas se mueven entre ellas. La más común en empresas.')),
         ('amber', T('Community', 'Comunitária', 'Comunitaria'), T('Shared by organizations with the same needs, such as government agencies or hospitals.', 'Compartilhada por organizações com as mesmas necessidades, como órgãos públicos ou hospitais.', 'Compartida por organizaciones con las mismas necesidades, como organismos públicos u hospitales.'))]
    for i, (col, h, d) in enumerate(m):
        x = 14 + i * 196
        b += box(x, 50, 182, 160, col) + text(x + 91, 80, h[L], 16, 800, C[col][1]) + text(x + 91, 110, d[L], 12, 500, INK, wrapn=22)
    return svg(W, H, b, title)

def ch11_elastic(L):
    title = T('Rapid elasticity: capacity follows demand', 'Elasticidade rápida: a capacidade acompanha a demanda', 'Elasticidad rápida: la capacidad sigue a la demanda')[L]
    W, H = 800, 300; b = text(W / 2, 30, title, 19, 700)
    x0, y0, w, h = 70, 250, 680, 196
    b += f"<line x1='{x0}' y1='{y0}' x2='{x0 + w}' y2='{y0}' stroke='{LINE}' stroke-width='2'/><line x1='{x0}' y1='{y0}' x2='{x0}' y2='{y0 - h}' stroke='{LINE}' stroke-width='2'/>"
    import math
    pts = [(x0 + i * w / 60, y0 - 30 - 120 * max(0, math.sin(i / 60 * math.pi * 2 - 0.6)) ** 2 - 20 * math.sin(i / 3)) for i in range(61)]
    b += "<polyline fill='none' stroke='" + C['rose'][1] + "' stroke-width='3' points='" + ' '.join(f"{x:.0f},{y:.0f}" for x, y in pts) + "'/>"
    cap = []
    for x, y in pts:
        lvl = math.ceil((y0 - y + 8) / 30) * 30
        cap.append((x, y0 - lvl))
    d = f"M{cap[0][0]:.0f},{cap[0][1]:.0f}" + ''.join(f" H{x:.0f} V{y:.0f}" for x, y in cap[1:])
    b += f"<path d='{d}' fill='none' stroke='{C['blue'][1]}' stroke-width='2.5' stroke-dasharray='6 4'/>"
    b += f"<line x1='{x0}' y1='{y0 - 186}' x2='{x0 + w}' y2='{y0 - 186}' stroke='{C['amber'][1]}' stroke-width='2' stroke-dasharray='3 4'/>"
    b += text(x0 + w - 4, y0 - 192, T('fixed servers sized for the peak: idle most of the time', 'servidores fixos para o pico: ociosos quase sempre', 'servidores fijos para el pico: ociosos casi siempre')[L], 12, 700, C['amber'][1], anchor='end')
    b += box(90, 266, 16, 12, 'rose', 2) + text(112, 277, T('demand (users)', 'demanda (usuários)', 'demanda (usuarios)')[L], 12, 600, INK, anchor='start')
    b += box(300, 266, 16, 12, 'blue', 2) + text(322, 277, T('cloud capacity (auto scaling)', 'capacidade na nuvem (escala automática)', 'capacidad en la nube (escalado automático)')[L], 12, 600, INK, anchor='start')
    b += text(x0 + w, 277, T('time →', 'tempo →', 'tiempo →')[L], 12, 600, MUTED, anchor='end')
    return svg(W, H, b, title)

FIGS.update({'ch11-hyper': ch11_hyper, 'ch11-vnet': ch11_vnet, 'ch11-models': ch11_models, 'ch11-deploy': ch11_deploy, 'ch11-elastic': ch11_elastic})

# ---------------------------------------------------------------- Chapter 12 figures
def ch12_layers(L):
    title = T('Network layers: OSI and TCP/IP', 'Camadas de rede: OSI e TCP/IP', 'Capas de red: OSI y TCP/IP')[L]
    W, H = 800, 440; b = text(W / 2, 28, title, 19, 700)
    rows = [('7', T('Application', 'Aplicação', 'Aplicación'), 'HTTP, DNS, SMTP, RDP', 'violet'),
            ('6', T('Presentation', 'Apresentação', 'Presentación'), T('encryption, formats', 'criptografia, formatos', 'cifrado, formatos'), 'violet'),
            ('5', T('Session', 'Sessão', 'Sesión'), T('opens and closes sessions', 'abre e fecha sessões', 'abre y cierra sesiones'), 'violet'),
            ('4', T('Transport', 'Transporte', 'Transporte'), 'TCP, UDP, ports', 'blue'),
            ('3', T('Network', 'Rede', 'Red'), T('IP addresses, routers', 'endereços IP, roteadores', 'direcciones IP, routers'), 'teal'),
            ('2', T('Data link', 'Enlace', 'Enlace de datos'), T('MAC addresses, switches, Wi-Fi', 'endereços MAC, switches, Wi-Fi', 'direcciones MAC, switches, wifi'), 'amber'),
            ('1', T('Physical', 'Física', 'Física'), T('cables, radio, signals', 'cabos, rádio, sinais', 'cables, radio, señales'), 'rose')]
    for i, (n, name, ex, col) in enumerate(rows):
        y = 50 + i * 50
        b += box(20, y, 300, 42, col, 6) + text(42, y + 27, n, 16, 800, C[col][1]) + text(70, y + 27, name[L], 14, 800, INK, anchor='start')
        b += text(340, y + 27, ex if isinstance(ex, str) else ex[L], 13, 500, INK, anchor='start')
    tcp = [(50, 150, T('Application', 'Aplicação', 'Aplicación'), 'violet'), (200, 50, T('Transport', 'Transporte', 'Transporte'), 'blue'), (250, 50, T('Internet', 'Internet', 'Internet'), 'teal'), (300, 100, T('Link', 'Enlace', 'Enlace'), 'amber')]
    b += text(690, 44, 'TCP/IP', 15, 800)
    for y, h, name, col in tcp:
        b += box(600, y, 180, h - 8, col, 6) + text(690, y + (h - 8) / 2 + 5, name[L], 14, 800, C[col][1])
    b += text(W / 2, 420, T('Troubleshoot from the bottom up: cable and signal, then addressing, then the application.', 'Diagnostique de baixo para cima: cabo e sinal, depois endereçamento, depois a aplicação.', 'Diagnostica de abajo arriba: cable y señal, luego direccionamiento, luego la aplicación.')[L], 13, 700, MUTED)
    return svg(W, H, b, title)

def ch12_ports(L):
    title = T('Ports every technician should know', 'Portas que todo técnico deve saber', 'Puertos que todo técnico debe conocer')[L]
    W, H = 800, 400; b = text(W / 2, 28, title, 19, 700)
    P = [('20/21', 'FTP', 'TCP', 'slate'), ('22', 'SSH, SFTP', 'TCP', 'green'), ('23', 'Telnet', 'TCP', 'rose'), ('25', 'SMTP', 'TCP', 'blue'),
         ('53', 'DNS', 'TCP/UDP', 'teal'), ('67/68', 'DHCP', 'UDP', 'teal'), ('80', 'HTTP', 'TCP', 'blue'), ('110', 'POP3', 'TCP', 'blue'),
         ('137-139', 'NetBIOS', 'TCP/UDP', 'slate'), ('143', 'IMAP', 'TCP', 'blue'), ('161/162', 'SNMP', 'UDP', 'amber'), ('389', 'LDAP', 'TCP/UDP', 'violet'),
         ('443', 'HTTPS', 'TCP', 'green'), ('445', 'SMB/CIFS', 'TCP', 'violet'), ('3389', 'RDP', 'TCP', 'amber'), ('587', T('SMTP send', 'SMTP envio', 'SMTP envío'), 'TCP', 'blue')]
    for i, (port, name, proto, col) in enumerate(P):
        r, c = divmod(i, 4); x = 20 + c * 192; y = 50 + r * 80
        b += box(x, y, 180, 70, col, 8) + text(x + 90, y + 30, port, 20, 800, C[col][1]) + text(x + 90, y + 52, (name if isinstance(name, str) else name[L]) + ' · ' + proto, 12.5, 600, INK)
    b += text(W / 2, 384, T('Green = encrypted. Telnet, FTP, HTTP and POP3/IMAP without TLS send passwords in clear text.', 'Verde = criptografado. Telnet, FTP, HTTP e POP3/IMAP sem TLS mandam senhas em texto puro.', 'Verde = cifrado. Telnet, FTP, HTTP y POP3/IMAP sin TLS envían contraseñas en texto claro.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch12_ipv4(L):
    title = T('An IPv4 address and its subnet mask', 'Um endereço IPv4 e sua máscara de sub-rede', 'Una dirección IPv4 y su máscara de subred')[L]
    W, H = 800, 400; b = text(W / 2, 28, title, 19, 700)
    octs = ['192', '168', '1', '25']
    for i, o in enumerate(octs):
        x = 110 + i * 150; col = 'blue' if i < 3 else 'green'
        b += box(x, 50, 120, 50, col, 8) + text(x + 60, 83, o, 24, 800, C[col][1])
        b += text(x + 60, 122, format(int(o), '08b'), 13, 600, MUTED, mono=True)
        if i < 3: b += text(x + 135, 83, '.', 28, 800)
    b += text(305, 150, T('network: 192.168.1.0', 'rede: 192.168.1.0', 'red: 192.168.1.0')[L], 14, 800, C['blue'][1]) + text(620, 150, T('host: .25', 'host: .25', 'host: .25')[L], 14, 800, C['green'][1])
    b += text(W / 2, 182, T('Mask 255.255.255.0  =  /24  →  254 usable addresses (.1 to .254), .255 = broadcast', 'Máscara 255.255.255.0  =  /24  →  254 endereços úteis (.1 a .254), .255 = broadcast', 'Máscara 255.255.255.0  =  /24  →  254 direcciones útiles (.1 a .254), .255 = difusión')[L], 14, 700, INK)
    rows = [(T('Private (RFC 1918)', 'Privados (RFC 1918)', 'Privadas (RFC 1918)'), '10.0.0.0/8 · 172.16.0.0/12 · 192.168.0.0/16', 'teal'),
            ('APIPA', T('169.254.x.x = no DHCP answer', '169.254.x.x = DHCP não respondeu', '169.254.x.x = el DHCP no respondió'), 'rose'),
            ('Loopback', T('127.0.0.1 = this computer', '127.0.0.1 = este computador', '127.0.0.1 = esta computadora'), 'slate'),
            ('IPv6', T('2001:db8::25 · fe80:: = link-local', '2001:db8::25 · fe80:: = link-local', '2001:db8::25 · fe80:: = de vínculo local'), 'violet')]
    for i, (h, d, col) in enumerate(rows):
        y = 206 + i * 46
        b += box(40, y, 230, 38, col, 6) + text(155, y + 24, h if isinstance(h, str) else h[L], 13.5, 800, C[col][1]) + text(290, y + 24, d if isinstance(d, str) else d[L], 13, 600, INK, anchor='start', mono=isinstance(d, str))
    return svg(W, H, b, title)

def ch12_soho(L):
    title = T('A typical small office network', 'Uma rede típica de escritório pequeno', 'Una red típica de oficina pequeña')[L]
    W, H = 800, 380; b = text(W / 2, 28, title, 19, 700)
    def node(x, y, w, col, h1, h2):
        return box(x, y, w, 58, col, 8) + text(x + w / 2, y + 25, h1, 13.5, 800, C[col][1]) + text(x + w / 2, y + 45, h2, 11.5, 500, INK)
    b += node(20, 150, 120, 'slate', 'ISP', T('fiber, cable, DSL', 'fibra, cabo, DSL', 'fibra, cable, DSL')[L])
    b += node(170, 150, 130, 'violet', T('ONT / modem', 'ONT / modem', 'ONT / módem')[L], T('public IP', 'IP público', 'IP pública')[L])
    b += node(330, 150, 150, 'rose', T('Router + firewall', 'Roteador + firewall', 'Router + firewall')[L], 'NAT · DHCP · DNS')
    b += node(520, 70, 130, 'blue', 'Switch PoE', T('wired devices', 'dispositivos cabeados', 'dispositivos cableados')[L])
    b += node(520, 240, 130, 'teal', T('Access point', 'Ponto de acesso', 'Punto de acceso')[L], 'Wi-Fi 6/7 · WPA3')
    for x1, y1, x2, y2 in [(140, 179, 170, 179), (300, 179, 330, 179), (480, 170, 520, 99), (480, 190, 520, 269), (585, 128, 585, 240)]:
        b += f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{LINE}' stroke-width='3'/>"
    for i, d in enumerate([T('PCs', 'PCs', 'PC'), T('printer', 'impressora', 'impresora'), T('IP phones', 'telefones IP', 'teléfonos IP'), T('cameras', 'câmeras', 'cámaras')]):
        b += box(680, 40 + i * 36, 100, 30, 'blue', 5) + text(730, 60 + i * 36, d[L], 12, 600)
        b += f"<line x1='650' y1='99' x2='680' y2='{55 + i * 36}' stroke='{LINE}' stroke-width='1.5'/>"
    for i, d in enumerate([T('laptops', 'notebooks', 'portátiles'), T('phones', 'celulares', 'móviles'), T('guest Wi-Fi', 'Wi-Fi visitantes', 'wifi invitados')]):
        b += box(680, 222 + i * 36, 100, 30, 'teal', 5) + text(730, 242 + i * 36, d[L], 12, 600)
        b += f"<line x1='650' y1='269' x2='680' y2='{237 + i * 36}' stroke='{LINE}' stroke-width='1.5'/>"
    b += text(W / 2, 350, T('Inside: private addresses from DHCP (192.168.1.x). Outside: one public address shared through NAT.', 'Dentro: endereços privados do DHCP (192.168.1.x). Fora: um endereço público compartilhado via NAT.', 'Dentro: direcciones privadas del DHCP (192.168.1.x). Fuera: una dirección pública compartida mediante NAT.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch12_wifi(L):
    title = T('Wi-Fi standards and bands', 'Padrões e faixas de Wi-Fi', 'Estándares y bandas de wifi')[L]
    W, H = 800, 360; b = text(W / 2, 28, title, 19, 700)
    hdr = [T('Standard', 'Padrão', 'Estándar'), T('Name', 'Nome', 'Nombre'), T('Bands', 'Faixas', 'Bandas'), T('Max (theory)', 'Máx. (teórico)', 'Máx. (teórico)')]
    xs = [40, 220, 360, 580]
    for x, h in zip(xs, hdr): b += text(x, 60, h[L], 13.5, 800, MUTED, anchor='start')
    rows = [('802.11b/g', '—', '2.4 GHz', '11 / 54 Mbps', 'slate'), ('802.11a', '—', '5 GHz', '54 Mbps', 'slate'), ('802.11n', 'Wi-Fi 4', '2.4 + 5 GHz', '600 Mbps', 'blue'),
            ('802.11ac', 'Wi-Fi 5', '5 GHz', '~3.5–6.9 Gbps', 'teal'), ('802.11ax', 'Wi-Fi 6 / 6E', '2.4 + 5 (+6 GHz)', '9.6 Gbps', 'violet'), ('802.11be', 'Wi-Fi 7', '2.4 + 5 + 6 GHz', '~46 Gbps', 'green')]
    for i, (st, nm, bd, sp, col) in enumerate(rows):
        y = 74 + i * 38
        b += f"<rect x='28' y='{y}' width='744' height='32' rx='6' fill='{C[col][0]}' stroke='{C[col][1]}'/>"
        for x, v in zip(xs, (st, nm, bd, sp)): b += text(x, y + 21, v, 13.5, 700 if x == 40 else 600, INK, anchor='start')
    b += text(W / 2, 316, T('2.4 GHz: longer range, more interference, only 3 non-overlapping channels (1, 6, 11).', '2,4 GHz: mais alcance, mais interferência, só 3 canais sem sobreposição (1, 6, 11).', '2,4 GHz: más alcance, más interferencias, solo 3 canales sin solapamiento (1, 6, 11).')[L], 12.5, 600, MUTED)
    b += text(W / 2, 338, T('5 and 6 GHz: much faster and less crowded, shorter range through walls.', '5 e 6 GHz: bem mais rápidos e menos congestionados, menor alcance através de paredes.', '5 y 6 GHz: mucho más rápidos y menos saturados, menor alcance a través de paredes.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch12_cables(L):
    title = T('Network cables and connectors', 'Cabos e conectores de rede', 'Cables y conectores de red')[L]
    W, H = 800, 380; b = text(W / 2, 28, title, 19, 700)
    cols568b = ['#f8b26a', '#f97316', '#86efac', '#2563eb', '#bfdbfe', '#16a34a', '#d6d3d1', '#78350f']
    names = ['W-O', 'O', 'W-G', 'Bl', 'W-Bl', 'G', 'W-Br', 'Br']
    b += text(160, 62, 'T568B (RJ45)', 15, 800)
    for i, (c, n) in enumerate(zip(cols568b, names)):
        x = 50 + i * 28
        b += f"<rect x='{x}' y='74' width='22' height='90' rx='3' fill='{c}' stroke='#475569'/>" + text(x + 11, 182, str(i + 1), 12, 700) + text(x + 11, 200, n, 9.5, 600, MUTED)
    b += text(160, 226, T('Same standard on both ends = straight-through', 'Mesmo padrão nas duas pontas = direto', 'Mismo estándar en ambos extremos = directo')[L], 12, 600, MUTED, wrapn=34)
    rows = [('Cat 5e', '1 Gbps · 100 m', 'slate'), ('Cat 6', T('1 Gbps 100 m · 10 Gbps 55 m', '1 Gbps 100 m · 10 Gbps 55 m', '1 Gbps 100 m · 10 Gbps 55 m'), 'blue'), ('Cat 6a', '10 Gbps · 100 m', 'teal'),
            (T('Coax RG-6 (F-type)', 'Coaxial RG-6 (tipo F)', 'Coaxial RG-6 (tipo F)'), T('cable internet, TV', 'internet a cabo, TV', 'internet por cable, TV'), 'amber'),
            (T('Fiber multimode', 'Fibra multimodo', 'Fibra multimodo'), T('LC/SC/ST · buildings, hundreds of m', 'LC/SC/ST · prédios, centenas de m', 'LC/SC/ST · edificios, cientos de m'), 'violet'),
            (T('Fiber single-mode', 'Fibra monomodo', 'Fibra monomodo'), T('LC/SC · kilometers, ISPs', 'LC/SC · quilômetros, provedores', 'LC/SC · kilómetros, proveedores'), 'green'),
            (T('Plenum / direct burial', 'Plenum / enterramento direto', 'Plenum / enterramiento directo'), T('fire-safe ceilings / underground', 'forros com segurança contra fogo / subterrâneo', 'techos ignífugos / subterráneo'), 'rose')]
    for i, (h, d, col) in enumerate(rows):
        y = 52 + i * 44
        hh = h if isinstance(h, str) else h[L]; dd = d if isinstance(d, str) else d[L]
        b += box(330, y, 190, 36, col, 6) + text(425, y + 23, hh, 12.5, 800, C[col][1]) + text(532, y + 23, dd, 12, 500, INK, anchor='start')
    return svg(W, H, b, title)

def ch12_dns(L):
    title = T('How a name becomes an IP address (DNS)', 'Como um nome vira endereço IP (DNS)', 'Cómo un nombre se convierte en una dirección IP (DNS)')[L]
    W, H = 800, 300; b = text(W / 2, 28, title, 19, 700)
    st = [('blue', T('PC', 'PC', 'PC'), T('cache? hosts file?', 'cache? arquivo hosts?', '¿caché? ¿archivo hosts?')),
          ('teal', T('Resolver', 'Resolvedor', 'Resolutor'), T('router or company DNS (from DHCP)', 'roteador ou DNS da empresa (do DHCP)', 'router o DNS de la empresa (del DHCP)')),
          ('violet', T('Root', 'Raiz', 'Raíz'), T('who handles .com?', 'quem cuida do .com?', '¿quién lleva .com?')),
          ('amber', 'TLD .com', T('who handles example.com?', 'quem cuida do example.com?', '¿quién lleva example.com?')),
          ('green', T('Authoritative', 'Autoritativo', 'Autoritativo'), 'A 93.184.215.14')]
    for i, (col, h, d) in enumerate(st):
        x = 14 + i * 157
        b += box(x, 60, 140, 110, col) + text(x + 70, 92, h if isinstance(h, str) else h[L], 15, 800, C[col][1]) + text(x + 70, 122, d if isinstance(d, str) else d[L], 12, 500, INK, wrapn=18)
        if i < 4: b += arrow(x + 140, 115, x + 157, 115)
    b += text(W / 2, 206, T('Records: A (IPv4) · AAAA (IPv6) · CNAME (alias) · MX (mail) · TXT (SPF, DKIM, DMARC) · PTR (reverse)', 'Registros: A (IPv4) · AAAA (IPv6) · CNAME (apelido) · MX (e-mail) · TXT (SPF, DKIM, DMARC) · PTR (reverso)', 'Registros: A (IPv4) · AAAA (IPv6) · CNAME (alias) · MX (correo) · TXT (SPF, DKIM, DMARC) · PTR (inverso)')[L], 13, 700, INK)
    b += text(W / 2, 236, T('Answers are cached for their TTL, which is why changes take time and why ipconfig /flushdns helps.', 'As respostas ficam em cache pelo TTL; por isso mudanças demoram e o ipconfig /flushdns ajuda.', 'Las respuestas se guardan en caché según su TTL; por eso los cambios tardan y ipconfig /flushdns ayuda.')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

def ch12_dhcp(L):
    title = T('DHCP in four messages (DORA)', 'DHCP em quatro mensagens (DORA)', 'DHCP en cuatro mensajes (DORA)')[L]
    W, H = 800, 300; b = text(W / 2, 28, title, 19, 700)
    b += box(40, 50, 160, 200, 'blue') + text(120, 80, T('New PC', 'PC novo', 'PC nuevo')[L], 15, 800, C['blue'][1]) + text(120, 104, T('no address yet', 'ainda sem endereço', 'aún sin dirección')[L], 12, 500, INK)
    b += box(600, 50, 160, 200, 'teal') + text(680, 80, T('DHCP server', 'Servidor DHCP', 'Servidor DHCP')[L], 15, 800, C['teal'][1]) + text(680, 104, T('router or Windows Server', 'roteador ou Windows Server', 'router o Windows Server')[L], 12, 500, INK, wrapn=20)
    msgs = [(T('1 Discover (broadcast)', '1 Discover (broadcast)', '1 Discover (difusión)'), 1), (T('2 Offer: 192.168.1.25', '2 Offer: 192.168.1.25', '2 Offer: 192.168.1.25'), -1), (T('3 Request: I take .25', '3 Request: quero o .25', '3 Request: me quedo con .25'), 1), (T('4 Ack: mask, gateway, DNS, lease 24 h', '4 Ack: máscara, gateway, DNS, concessão 24 h', '4 Ack: máscara, puerta de enlace, DNS, concesión 24 h'), -1)]
    for i, (m, d) in enumerate(msgs):
        y = 130 + i * 30
        b += arrow(205, y, 595, y) if d > 0 else arrow(595, y, 205, y)
        b += text(400, y - 6, m[L], 12.5, 700, INK)
    b += text(W / 2, 280, T('Scope = address pool · exclusions = addresses kept out · reservation = always the same IP for one MAC', 'Escopo = faixa de endereços · exclusões = endereços fora da faixa · reserva = sempre o mesmo IP para um MAC', 'Ámbito = rango de direcciones · exclusiones = direcciones apartadas · reserva = siempre la misma IP para una MAC')[L], 12.5, 600, MUTED)
    return svg(W, H, b, title)

FIGS.update({'ch12-layers': ch12_layers, 'ch12-ports': ch12_ports, 'ch12-ipv4': ch12_ipv4, 'ch12-soho': ch12_soho, 'ch12-wifi': ch12_wifi, 'ch12-cables': ch12_cables, 'ch12-dns': ch12_dns, 'ch12-dhcp': ch12_dhcp})

# ---------------------------------------------------------------- Chapter 13 figures
def ch13_cia(L):
    title = T('What security protects: the CIA triad', 'O que a segurança protege: a tríade CIA', 'Lo que protege la seguridad: la tríada CIA')[L]
    W, H = 800, 400; b = text(W / 2, 28, title, 19, 700)
    b += f"<polygon points='400,92 190,280 610,280' fill='{C['slate'][0]}' stroke='{C['slate'][1]}' stroke-width='2'/>"
    nodes = [(400, 70, 'blue', T('Confidentiality', 'Confidencialidade', 'Confidencialidad'), T('only the right people can read it: encryption, permissions, MFA', 'só as pessoas certas leem: criptografia, permissões, MFA', 'solo las personas correctas lo leen: cifrado, permisos, MFA')),
             (190, 280, 'teal', T('Integrity', 'Integridade', 'Integridad'), T('nobody changed it: hashes, signatures, change control', 'ninguém alterou: hashes, assinaturas, controle de mudanças', 'nadie lo cambió: hashes, firmas, control de cambios')),
             (610, 280, 'amber', T('Availability', 'Disponibilidade', 'Disponibilidad'), T('it works when needed: backups, redundancy, patching', 'funciona quando precisa: backups, redundância, atualizações', 'funciona cuando hace falta: copias, redundancia, parches'))]
    for x, y, col, h, d in nodes:
        b += box(x - 105, y - 22, 210, 44, col, 22) + text(x, y + 6, h[L], 15, 800, C[col][1])
    b += text(520, 64, nodes[0][4][L], 12, 600, INK, anchor='start', wrapn=32)
    b += text(190, 324, nodes[1][4][L], 12, 600, INK, wrapn=32)
    b += text(610, 324, nodes[2][4][L], 12, 600, INK, wrapn=32)
    b += text(400, 210, 'CIA', 22, 800, MUTED)
    b += text(400, 384, T('AAA: authentication · authorization · accounting', 'AAA: autenticação · autorização · registro', 'AAA: autenticación · autorización · registro')[L], 13, 800, C['violet'][1])
    return svg(W, H, b, title)

def ch13_mfa(L):
    title = T('Multifactor authentication: two different kinds of proof', 'Autenticação multifator: duas provas de tipos diferentes', 'Autenticación multifactor: dos pruebas de distinto tipo')[L]
    W, H = 800, 330; b = text(W / 2, 28, title, 19, 700)
    f = [('blue', T('Something you know', 'Algo que você sabe', 'Algo que sabes'), T('password, PIN, passphrase', 'senha, PIN, frase-senha', 'contraseña, PIN, frase')),
         ('teal', T('Something you have', 'Algo que você tem', 'Algo que tienes'), T('authenticator app, security key, smart card, phone', 'app autenticador, chave de segurança, cartão, celular', 'app autenticadora, llave de seguridad, tarjeta, móvil')),
         ('violet', T('Something you are', 'Algo que você é', 'Algo que eres'), T('fingerprint, face, iris', 'digital, rosto, íris', 'huella, rostro, iris')),
         ('amber', T('Somewhere / something you do', 'Onde você está / algo que você faz', 'Dónde estás / algo que haces'), T('location, typing pattern', 'localização, padrão de digitação', 'ubicación, forma de teclear'))]
    for i, (col, h, d) in enumerate(f):
        x = 14 + i * 196
        b += box(x, 50, 182, 140, col) + text(x + 91, 84, h[L], 14, 800, C[col][1], wrapn=20) + text(x + 91, 124, d[L], 12, 500, INK, wrapn=22)
    rows = [(T('Strongest', 'Mais forte', 'Más fuerte'), T('passkeys and FIDO2 security keys (phishing-resistant)', 'chaves-senha (passkeys) e chaves FIDO2 (resistentes a phishing)', 'llaves de acceso (passkeys) y llaves FIDO2 (resistentes al phishing)'), 'green'),
            (T('Good', 'Bom', 'Bueno'), T('authenticator app with number matching, TOTP codes, hardware tokens', 'app autenticador com correspondência de número, códigos TOTP, tokens físicos', 'app autenticadora con coincidencia de números, códigos TOTP, tokens físicos'), 'blue'),
            (T('Weakest', 'Mais fraco', 'Más débil'), T('SMS, voice call, email codes (SIM swap, interception)', 'SMS, ligação, código por e-mail (troca de chip, interceptação)', 'SMS, llamada, código por correo (duplicado de SIM, interceptación)'), 'rose')]
    for i, (h, d, col) in enumerate(rows):
        y = 208 + i * 38
        b += box(40, y, 140, 30, col, 6) + text(110, y + 20, h[L], 13, 800, C[col][1]) + text(196, y + 20, d[L], 12.5, 600, INK, anchor='start')
    return svg(W, H, b, title)

def ch13_malware(L):
    title = T('Types of malware', 'Tipos de malware', 'Tipos de malware')[L]
    W, H = 800, 400; b = text(W / 2, 28, title, 19, 700)
    m = [('rose', T('Ransomware', 'Ransomware', 'Ransomware'), T('encrypts files, demands payment', 'criptografa arquivos, pede resgate', 'cifra archivos, pide rescate')),
         ('amber', T('Trojan', 'Cavalo de Troia', 'Troyano'), T('looks useful, hides malware', 'parece útil, esconde malware', 'parece útil, esconde malware')),
         ('violet', 'Rootkit', T('hides deep in the OS or firmware', 'se esconde no SO ou firmware', 'se oculta en el SO o firmware')),
         ('blue', T('Virus', 'Vírus', 'Virus'), T('attaches to files and spreads when run', 'se anexa a arquivos e se espalha ao rodar', 'se une a archivos y se propaga al ejecutarse')),
         ('teal', 'Worm', T('spreads by itself over networks', 'se espalha sozinho pela rede', 'se propaga solo por la red')),
         ('slate', 'Spyware', T('watches activity, steals data', 'observa a atividade, rouba dados', 'vigila la actividad, roba datos')),
         ('amber', 'Keylogger', T('records keystrokes and passwords', 'registra teclas e senhas', 'registra teclas y contraseñas')),
         ('green', T('Cryptominer', 'Minerador', 'Minero'), T('steals CPU/GPU to mine coins', 'rouba CPU/GPU para minerar', 'roba CPU/GPU para minar')),
         ('rose', 'Stalkerware', T('secretly tracks a person', 'rastreia uma pessoa em segredo', 'rastrea a una persona en secreto')),
         ('violet', T('Boot sector virus', 'Vírus de setor de boot', 'Virus del sector de arranque'), T('infects startup code', 'infecta o código de inicialização', 'infecta el código de arranque')),
         ('blue', T('Fileless', 'Sem arquivo', 'Sin archivos'), T('runs in memory using built-in tools', 'roda na memória com ferramentas do sistema', 'funciona en memoria con herramientas del sistema')),
         ('slate', 'Adware / PUP', T('ads, toolbars, unwanted bundles', 'anúncios, barras, programas indesejados', 'anuncios, barras, programas no deseados'))]
    for i, (col, h, d) in enumerate(m):
        r, c = divmod(i, 3); x = 20 + c * 256; y = 50 + r * 84
        b += box(x, y, 244, 74, col, 8) + text(x + 122, y + 28, h if isinstance(h, str) else h[L], 14.5, 800, C[col][1]) + text(x + 122, y + 52, d[L], 12, 500, INK, wrapn=34)
    return svg(W, H, b, title)

def ch13_removal(L):
    title = T('The 7-step malware removal process', 'O processo de remoção de malware em 7 passos', 'El proceso de eliminación de malware en 7 pasos')[L]
    W, H = 800, 400; b = text(W / 2, 28, title, 19, 700)
    st = [T('Investigate and verify the symptoms', 'Investigue e confirme os sintomas', 'Investiga y confirma los síntomas'),
          T('Quarantine the infected system (disconnect it)', 'Isole o sistema infectado (desconecte)', 'Aísla el sistema infectado (desconéctalo)'),
          T('Disable System Restore (Windows Home)', 'Desative a Restauração do Sistema (Windows Home)', 'Desactiva Restaurar sistema (Windows Home)'),
          T('Remediate: update tools, scan and remove (safe mode, WinRE, offline scan)', 'Corrija: atualize as ferramentas, verifique e remova (modo seguro, WinRE, verificação offline)', 'Corrige: actualiza las herramientas, analiza y elimina (modo seguro, WinRE, análisis sin conexión)'),
          T('Schedule scans and run updates', 'Agende verificações e rode as atualizações', 'Programa análisis y ejecuta las actualizaciones'),
          T('Enable System Restore and create a restore point', 'Ative a Restauração e crie um ponto de restauração', 'Activa Restaurar sistema y crea un punto de restauración'),
          T('Educate the end user', 'Oriente o usuário', 'Forma al usuario')]
    cols = ['blue', 'rose', 'amber', 'violet', 'teal', 'green', 'slate']
    for i, (s_, col) in enumerate(zip(st, cols)):
        y = 48 + i * 48
        b += f"<circle cx='60' cy='{y + 20}' r='18' fill='{C[col][1]}'/>" + text(60, y + 26, str(i + 1), 16, 800, '#fff')
        b += box(90, y, 680, 40, col, 8) + text(106, y + 26, s_[L], 14, 700, INK, anchor='start')
    b += text(W / 2, 392, T('Badly infected or rootkit? Back up data, wipe and reinstall from known-good media.', 'Infecção grave ou rootkit? Faça backup dos dados, apague e reinstale de mídia confiável.', '¿Infección grave o rootkit? Copia los datos, borra y reinstala desde un medio de confianza.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch13_phish(L):
    title = T('Anatomy of a phishing email', 'Anatomia de um e-mail de phishing', 'Anatomía de un correo de phishing')[L]
    W, H = 800, 420; b = text(W / 2, 28, title, 19, 700)
    b += box(30, 50, 470, 350, 'slate', 10)
    lines = [(T('From: "Microsoft 365" <security@micros0ft-support.co>', 'De: "Microsoft 365" <security@micros0ft-support.co>', 'De: "Microsoft 365" <security@micros0ft-support.co>'), 1),
             (T('Subject: URGENT: Your mailbox will be deleted today', 'Assunto: URGENTE: sua caixa será excluída hoje', 'Asunto: URGENTE: tu buzón se eliminará hoy'), 2),
             (T('Dear user,', 'Prezado usuário,', 'Estimado usuario:'), 0),
             (T('We detected unusual sign-in activity. Verify your', 'Detectamos um acesso incomum. Confirme sua', 'Detectamos un inicio de sesión inusual. Verifica tu'), 0),
             (T('password within 2 hours or lose all your email.', 'senha em 2 horas ou perderá todos os e-mails.', 'contraseña en 2 horas o perderás todo tu correo.'), 3),
             (T('[ Verify account ] → hxxp://m365-verify.top/login', '[ Confirmar conta ] → hxxp://m365-verify.top/login', '[ Verificar cuenta ] → hxxp://m365-verify.top/login'), 4),
             (T('Attachment: Invoice_2026.pdf.html', 'Anexo: Fatura_2026.pdf.html', 'Adjunto: Factura_2026.pdf.html'), 5)]
    for i, (t_, flag) in enumerate(lines):
        y = 82 + i * 42
        b += text(48, y, t_[L], 12.5, 700 if flag else 500, C['rose'][1] if flag else INK, anchor='start')
    marks = [(1, T('Look-alike sender domain (0 instead of o)', 'Domínio do remetente parecido (0 no lugar de o)', 'Dominio del remitente parecido (0 en lugar de o)')),
             (2, T('Urgency and fear', 'Urgência e medo', 'Urgencia y miedo')),
             (3, T('Generic greeting, a threat, a deadline', 'Saudação genérica, ameaça, prazo', 'Saludo genérico, amenaza, plazo')),
             (4, T('Link text and real address don\'t match; hover first', 'O texto e o endereço real do link não batem; passe o mouse antes', 'El texto y la dirección real del enlace no coinciden; pasa el ratón antes')),
             (5, T('Double extension: a web page pretending to be a PDF', 'Extensão dupla: uma página web fingindo ser PDF', 'Doble extensión: una página web que finge ser un PDF'))]
    for i, (n, t_) in enumerate(marks):
        y = 70 + i * 66
        b += f"<circle cx='530' cy='{y + 14}' r='13' fill='{C['rose'][1]}'/>" + text(530, y + 19, str(n), 13, 800, '#fff')
        b += text(552, y + 18, t_[L], 12.5, 600, INK, anchor='start', wrapn=30)
    b += text(W / 2, 414, T('When in doubt: don\'t click, report it, and verify through a known phone number or the real website.', 'Na dúvida: não clique, denuncie e confirme por um telefone conhecido ou pelo site verdadeiro.', 'Ante la duda: no hagas clic, repórtalo y verifica por un teléfono conocido o el sitio real.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)

def ch13_layers(L):
    title = T('Defense in depth: layers that back each other up', 'Defesa em profundidade: camadas que se protegem', 'Defensa en profundidad: capas que se respaldan')[L]
    W, H = 800, 380; b = text(W / 2, 28, title, 19, 700)
    layers = [('slate', T('Policies, training, physical security', 'Políticas, treinamento, segurança física', 'Políticas, formación, seguridad física')),
              ('violet', T('Identity: MFA, least privilege, conditional access', 'Identidade: MFA, menor privilégio, acesso condicional', 'Identidad: MFA, mínimo privilegio, acceso condicional')),
              ('blue', T('Network: firewall, segmentation, secure Wi-Fi, filtering', 'Rede: firewall, segmentação, Wi-Fi seguro, filtragem', 'Red: firewall, segmentación, wifi seguro, filtrado')),
              ('teal', T('Device: updates, EDR/antivirus, encryption, MDM', 'Dispositivo: atualizações, EDR/antivírus, criptografia, MDM', 'Dispositivo: actualizaciones, EDR/antivirus, cifrado, MDM')),
              ('amber', T('Application: patching, safe browser, app control', 'Aplicação: correções, navegador seguro, controle de apps', 'Aplicación: parches, navegador seguro, control de apps')),
              ('green', T('Data: backups, permissions, DLP, encryption', 'Dados: backups, permissões, DLP, criptografia', 'Datos: copias, permisos, DLP, cifrado'))]
    for i, (col, t_) in enumerate(layers):
        inset = i * 34
        b += f"<rect x='{40 + inset}' y='{50 + i * 26}' width='{720 - 2 * inset}' height='{310 - i * 40}' rx='14' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='2'/>"
        b += text(400, 70 + i * 26, t_[L], 13, 700, C[col][1])
    b += text(400, 255, T('your data', 'seus dados', 'tus datos')[L], 18, 800, INK)
    return svg(W, H, b, title)

FIGS.update({'ch13-cia': ch13_cia, 'ch13-mfa': ch13_mfa, 'ch13-malware': ch13_malware, 'ch13-removal': ch13_removal, 'ch13-phish': ch13_phish, 'ch13-layers': ch13_layers})

# ---------------------------------------------------------------- Chapter 14 figures
def ch14_method(L):
    title = T('A troubleshooting method in six steps', 'Um método de diagnóstico em seis passos', 'Un método de diagnóstico en seis pasos')[L]
    W, H = 800, 480; b = text(W / 2, 28, title, 19, 700)
    st = [('blue', T('Identify the problem', 'Identifique o problema', 'Identifica el problema'), T('ask, reproduce, check logs, back up first', 'pergunte, reproduza, veja logs, faça backup antes', 'pregunta, reproduce, mira registros, copia antes')),
          ('violet', T('Establish a theory', 'Formule uma teoria', 'Formula una teoría'), T('obvious causes first; research if needed', 'causas óbvias primeiro; pesquise se precisar', 'causas obvias primero; investiga si hace falta')),
          ('amber', T('Test the theory', 'Teste a teoria', 'Prueba la teoría'), T('confirmed → plan; not confirmed → new theory or escalate', 'confirmada → plano; não → nova teoria ou escale', 'confirmada → plan; no → nueva teoría o escala')),
          ('teal', T('Plan and implement', 'Planeje e implemente', 'Planifica e implementa'), T('consider impact, follow change policy', 'considere o impacto, siga a política de mudanças', 'ten en cuenta el impacto, sigue la política de cambios')),
          ('green', T('Verify and prevent', 'Verifique e previna', 'Verifica y previene'), T('full functionality; stop it happening again', 'funcionamento completo; evite que se repita', 'funcionamiento completo; evita que se repita')),
          ('slate', T('Document', 'Documente', 'Documenta'), T('findings, actions, outcome, lessons', 'descobertas, ações, resultado, lições', 'hallazgos, acciones, resultado, lecciones'))]
    import math
    cx, cy, R = 400, 258, 176
    for i, (col, h, d) in enumerate(st):
        a = -math.pi / 2 + i * 2 * math.pi / 6
        x, y = cx + 262 * math.cos(a), cy + R * math.sin(a)
        b += box(x - 120, y - 34, 240, 68, col, 12)
        b += f"<circle cx='{x - 120}' cy='{y - 34}' r='14' fill='{C[col][1]}'/>" + text(x - 120, y - 29, str(i + 1), 13, 800, '#fff')
        b += text(x, y - 8, h[L], 14.5, 800, C[col][1]) + text(x, y + 14, d[L], 11.5, 500, INK, wrapn=38)
    b += f"<circle cx='{cx}' cy='{cy}' r='52' fill='none' stroke='{LINE}' stroke-width='3' stroke-dasharray='8 6'/>"
    b += text(cx, cy - 2, T('repeat if', 'repita se', 'repite si')[L], 12, 700, MUTED) + text(cx, cy + 16, T('not fixed', 'não resolver', 'no se arregla')[L], 12, 700, MUTED)
    return svg(W, H, b, title)

def ch14_noboot(L):
    title = T('"It won\'t start": find the stage where it stops', '"Não liga": descubra em que etapa ele para', '"No arranca": encuentra la etapa en la que se detiene')[L]
    W, H = 800, 470; b = text(W / 2, 28, title, 19, 700)
    rows = [('rose', T('No power at all: no lights, no fans', 'Sem energia: sem luzes, sem ventoinhas', 'Sin corriente: ni luces ni ventiladores'), T('outlet and surge protector · PSU switch and cable · PSU (tester) · front-panel button · laptop: charger, battery', 'tomada e filtro de linha · chave e cabo da fonte · fonte (testador) · botão do painel · notebook: carregador, bateria', 'enchufe y regleta · interruptor y cable de la fuente · fuente (comprobador) · botón frontal · portátil: cargador, batería')),
            ('amber', T('Fans spin, no picture, no POST', 'Ventoinhas giram, sem imagem, sem POST', 'Giran los ventiladores, sin imagen, sin POST'), T('beep codes or debug LEDs · reseat RAM (one stick) · monitor cable and input · GPU and its power · clear CMOS · CPU power connector', 'bipes ou LEDs de diagnóstico · reencaixe a RAM (um pente) · cabo e entrada do monitor · GPU e sua alimentação · limpe o CMOS · conector de energia da CPU', 'pitidos o LED de diagnóstico · recoloca la RAM (un módulo) · cable y entrada del monitor · GPU y su alimentación · borra la CMOS · conector de la CPU')),
            ('violet', T('POST passes, no operating system', 'Passa no POST, sem sistema operacional', 'Pasa el POST, sin sistema operativo'), T('"no boot device": boot order, drive detected in UEFI · cables · Secure Boot/mode · repair boot files (WinRE)', '"no boot device": ordem de boot, disco detectado no UEFI · cabos · Secure Boot/modo · reparar arquivos de boot (WinRE)', '"no boot device": orden de arranque, disco detectado en UEFI · cables · Secure Boot/modo · reparar arranque (WinRE)')),
            ('blue', T('OS starts, then crashes or freezes', 'O SO inicia, depois trava ou reinicia', 'El SO arranca y luego se cuelga o reinicia'), T('stop code · recent driver or update · heat · RAM test · disk health (SMART) · safe mode', 'código de parada · driver ou atualização recente · calor · teste de RAM · saúde do disco (SMART) · modo de segurança', 'código de detención · controlador o actualización reciente · calor · prueba de RAM · salud del disco (SMART) · modo seguro'))]
    for i, (col, h, d) in enumerate(rows):
        y = 52 + i * 102
        b += box(30, y, 740, 86, col, 10) + text(50, y + 30, f"{i + 1}. " + h[L], 15.5, 800, C[col][1], anchor='start') + text(50, y + 58, d[L], 12.5, 500, INK, anchor='start', wrapn=110)
        if i < 3: b += arrow(400, y + 86, 400, y + 102)
    return svg(W, H, b, title)

def ch14_psu(L):
    title = T('Power supply voltages and how to test them', 'Tensões da fonte e como testá-las', 'Tensiones de la fuente y cómo probarlas')[L]
    W, H = 800, 320; b = text(W / 2, 28, title, 19, 700)
    rails = [('#E2B100', '+12 V', T('yellow · CPU, GPU, fans, drives', 'amarelo · CPU, GPU, ventoinhas, discos', 'amarillo · CPU, GPU, ventiladores, discos'), '11.40–12.60 V'),
             ('#D63B3B', '+5 V', T('red · USB, some drive logic', 'vermelho · USB, lógica de alguns discos', 'rojo · USB, lógica de algunos discos'), '4.75–5.25 V'),
             ('#F08A24', '+3.3 V', T('orange · chipset, RAM, M.2', 'laranja · chipset, RAM, M.2', 'naranja · chipset, RAM, M.2'), '3.14–3.47 V'),
             ('#7A4FB5', '+5 VSB', T('purple · standby (wake, USB charging)', 'roxo · standby (despertar, carga USB)', 'morado · reposo (encendido, carga USB)'), '4.75–5.25 V'),
             ('#3B8C3B', 'PS_ON', T('green · grounding it turns the PSU on', 'verde · aterrá-lo liga a fonte', 'verde · ponerlo a tierra enciende la fuente'), ''),
             ('#222', 'GND', T('black · ground', 'preto · terra', 'negro · tierra'), '0 V')]
    for i, (col, v, d, rng) in enumerate(rails):
        y = 52 + i * 42
        b += f"<rect x='30' y='{y}' width='26' height='30' rx='5' fill='{col}'/>" + text(70, y + 21, v, 15, 800, INK, anchor='start', mono=True)
        b += text(150, y + 21, d[L], 12.5, 600, INK, anchor='start') + text(440, y + 21, rng, 12.5, 700, MUTED, anchor='start', mono=True)
    b += box(560, 52, 220, 250, 'teal', 10)
    tips = T('±5% is the usual tolerance|Use a PSU tester or a multimeter (DC volts)|Check wattage covers CPU + GPU with headroom|Never open a PSU: capacitors hold a dangerous charge',
             '±5% é a tolerância usual|Use testador de fonte ou multímetro (V CC)|A potência deve cobrir CPU + GPU com folga|Nunca abra a fonte: capacitores guardam carga perigosa',
             '±5 % es la tolerancia habitual|Usa comprobador de fuentes o multímetro (V CC)|La potencia debe cubrir CPU + GPU con margen|Nunca abras la fuente: los condensadores guardan carga peligrosa')[L].split('|')
    for i, t_ in enumerate(tips):
        b += text(576, 82 + i * 58, '• ' + t_, 12.5, 600, INK, anchor='start', wrapn=30)
    return svg(W, H, b, title)

def ch14_symptoms(L):
    title = T('Symptom → most likely component', 'Sintoma → componente mais provável', 'Síntoma → componente más probable')[L]
    W, H = 800, 430; b = text(W / 2, 28, title, 19, 700)
    rows = [(T('Shuts down under load, fans loud', 'Desliga sob carga, ventoinhas altas', 'Se apaga con carga, ventiladores fuertes'), T('cooling: dust, fan, thermal paste', 'refrigeração: pó, ventoinha, pasta térmica', 'refrigeración: polvo, ventilador, pasta térmica'), 'rose'),
            (T('Random reboots, no pattern', 'Reinícios aleatórios, sem padrão', 'Reinicios aleatorios, sin patrón'), T('power supply, RAM, overheating', 'fonte, RAM, superaquecimento', 'fuente, RAM, sobrecalentamiento'), 'amber'),
            (T('Blue screen / kernel panic', 'Tela azul / kernel panic', 'Pantalla azul / kernel panic'), T('driver, RAM, storage, update', 'driver, RAM, armazenamento, atualização', 'controlador, RAM, almacenamiento, actualización'), 'blue'),
            (T('Clock and settings reset at boot', 'Relógio e ajustes zeram no boot', 'Reloj y ajustes se reinician al arrancar'), T('CMOS battery (CR2032)', 'bateria do CMOS (CR2032)', 'pila CMOS (CR2032)'), 'violet'),
            (T('Clicking or grinding, very slow files', 'Cliques ou ruído, arquivos muito lentos', 'Chasquidos o roces, archivos muy lentos'), T('failing hard drive: back up now', 'disco rígido falhando: backup já', 'disco duro fallando: copia ya'), 'rose'),
            (T('Artifacts, stripes on screen', 'Artefatos, listras na tela', 'Artefactos, rayas en pantalla'), T('GPU, its driver or overheating', 'GPU, seu driver ou superaquecimento', 'GPU, su controlador o sobrecalentamiento'), 'teal'),
            (T('Burning smell, smoke', 'Cheiro de queimado, fumaça', 'Olor a quemado, humo'), T('power off and unplug immediately', 'desligue e tire da tomada já', 'apaga y desenchufa de inmediato'), 'rose'),
            (T('Bulging case, trackpad lifts', 'Gabinete estufado, touchpad levantando', 'Carcasa abombada, el touchpad se levanta'), T('swollen battery: stop using, replace safely', 'bateria inchada: pare de usar, troque com segurança', 'batería hinchada: deja de usarla, sustitúyela con cuidado'), 'amber')]
    for i, (sym, cause, col) in enumerate(rows):
        y = 50 + i * 46
        b += box(20, y, 360, 38, 'slate', 8) + text(36, y + 24, sym[L], 13, 700, INK, anchor='start')
        b += arrow(384, y + 19, 416, y + 19)
        b += box(420, y, 360, 38, col, 8) + text(436, y + 24, cause[L], 13, 700, C[col][1], anchor='start')
    return svg(W, H, b, title)

def ch14_raid(L):
    title = T('When a drive in a RAID array fails', 'Quando um disco de um arranjo RAID falha', 'Cuando falla un disco de un RAID')[L]
    W, H = 800, 330; b = text(W / 2, 28, title, 19, 700)
    arr = [('RAID 0', 2, T('array lost: restore from backup', 'arranjo perdido: restaure do backup', 'RAID perdido: restaura la copia'), 'rose'),
           ('RAID 1', 2, T('degraded: replace drive, rebuild', 'degradado: troque o disco, reconstrua', 'degradado: cambia el disco, reconstruye'), 'amber'),
           ('RAID 5', 3, T('degraded: one more failure = data loss', 'degradado: mais uma falha = perda de dados', 'degradado: otro fallo = pérdida de datos'), 'amber'),
           ('RAID 10', 4, T('degraded: survives if the mirror partner is healthy', 'degradado: resiste se o par espelhado estiver bom', 'degradado: resiste si su espejo está sano'), 'amber')]
    for i, (n, k, d, col) in enumerate(arr):
        x = 20 + i * 196
        b += box(x, 50, 184, 230, col, 10) + text(x + 92, 80, n, 16, 800, C[col][1])
        for j in range(k):
            dx = x + 92 - (k * 38) / 2 + j * 38 + 4
            failed = j == 0
            b += f"<rect x='{dx}' y='100' width='30' height='60' rx='5' fill='{'#fff' if not failed else C['rose'][0]}' stroke='{C['rose'][1] if failed else INK}' stroke-width='2'/>"
            if failed: b += f"<line x1='{dx}' y1='100' x2='{dx + 30}' y2='160' stroke='{C['rose'][1]}' stroke-width='3'/><line x1='{dx + 30}' y1='100' x2='{dx}' y2='160' stroke='{C['rose'][1]}' stroke-width='3'/>"
        b += text(x + 92, 196, d[L], 12.5, 700, INK, wrapn=24)
    b += text(W / 2, 306, T('RAID is not a backup. Replace failed drives quickly and watch the rebuild; keep backups regardless.', 'RAID não é backup. Troque discos com falha logo e acompanhe a reconstrução; mantenha backups de qualquer forma.', 'RAID no es una copia de seguridad. Cambia pronto los discos fallidos y vigila la reconstrucción; mantén copias igualmente.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

FIGS.update({'ch14-method': ch14_method, 'ch14-noboot': ch14_noboot, 'ch14-psu': ch14_psu, 'ch14-symptoms': ch14_symptoms, 'ch14-raid': ch14_raid})

# ---------------------------------------------------------------- Chapter 15 figures
def ch15_ladder(L):
    title = T('Windows repair options: start small, escalate only as needed', 'Reparar o Windows: comece pequeno e avance só se precisar', 'Reparar Windows: empieza por lo pequeño y avanza solo si hace falta')[L]
    W, H = 800, 470; b = text(W / 2, 28, title, 18, 700)
    st = [('green', T('Restart; close the app; check for updates', 'Reinicie; feche o app; procure atualizações', 'Reinicia; cierra la app; busca actualizaciones'), T('fixes more than anyone admits', 'resolve mais do que se admite', 'arregla más de lo que se admite')),
          ('teal', T('Repair or reinstall the application; roll back a driver', 'Repare ou reinstale o app; reverta um driver', 'Repara o reinstala la app; revierte un controlador'), T('targets one component', 'mira um componente', 'apunta a un componente')),
          ('blue', T('Safe mode, clean boot, SFC and DISM', 'Modo de segurança, inicialização limpa, SFC e DISM', 'Modo seguro, inicio limpio, SFC y DISM'), T('isolate third-party causes, repair system files', 'isola causas de terceiros, repara arquivos do sistema', 'aísla causas de terceros, repara archivos del sistema')),
          ('violet', T('Uninstall an update; System Restore', 'Desinstale uma atualização; Restauração do Sistema', 'Desinstala una actualización; Restaurar sistema'), T('undo a recent change; files kept', 'desfaz uma mudança recente; arquivos mantidos', 'deshace un cambio reciente; conserva archivos')),
          ('amber', T('Startup Repair, bootrec / bcdboot (WinRE)', 'Reparo de Inicialização, bootrec / bcdboot (WinRE)', 'Reparación de inicio, bootrec / bcdboot (WinRE)'), T('when Windows will not start', 'quando o Windows não inicia', 'cuando Windows no arranca')),
          ('rose', T('Reset this PC (keep files or remove everything)', 'Restaurar o PC (manter arquivos ou remover tudo)', 'Restablecer este PC (conservar archivos o quitar todo)'), T('reinstalls Windows; apps must be reinstalled', 'reinstala o Windows; apps precisam ser reinstalados', 'reinstala Windows; hay que reinstalar las apps')),
          ('slate', T('Reimage from a standard image / Autopilot', 'Reinstalar a imagem padrão / Autopilot', 'Restaurar la imagen estándar / Autopilot'), T('fastest known-good state in organizations', 'estado conhecido mais rápido nas empresas', 'estado conocido más rápido en las empresas'))]
    for i, (col, h, d) in enumerate(st):
        y = 50 + i * 58; w = 400 + i * 38; x = (W - w) / 2 + 20
        b += box(x, y, w, 48, col, 10) + text(W / 2 + 20, y + 21, h[L], 14, 800, C[col][1]) + text(W / 2 + 20, y + 39, d[L], 11.5, 500, INK)
    b += text(48, 60, T('less', 'menos', 'menos')[L], 12, 700, MUTED) + text(48, 76, T('disruptive', 'invasivo', 'invasivo')[L], 12, 700, MUTED)
    b += text(48, 438, T('more', 'mais', 'más')[L], 12, 700, MUTED) + text(48, 454, T('disruptive', 'invasivo', 'invasivo')[L], 12, 700, MUTED)
    b += arrow(48, 86, 48, 420)
    return svg(W, H, b, title)

def ch15_winre(L):
    title = T('Windows Recovery Environment (WinRE): what each tool does', 'Ambiente de Recuperação do Windows (WinRE): o que cada ferramenta faz', 'Entorno de recuperación de Windows (WinRE): qué hace cada herramienta')[L]
    W, H = 800, 420; b = text(W / 2, 28, title, 18, 700)
    tools = [('blue', T('Startup Repair', 'Reparo de Inicialização', 'Reparación de inicio'), T('fixes boot problems automatically', 'corrige problemas de boot automaticamente', 'corrige automáticamente problemas de arranque')),
             ('violet', T('Uninstall Updates', 'Desinstalar Atualizações', 'Desinstalar actualizaciones'), T('removes the latest quality or feature update', 'remove a última atualização de qualidade ou de recursos', 'quita la última actualización de calidad o de características')),
             ('teal', T('System Restore', 'Restauração do Sistema', 'Restaurar sistema'), T('returns system files, drivers and registry to a restore point', 'volta arquivos do sistema, drivers e registro a um ponto', 'devuelve archivos del sistema, controladores y registro a un punto')),
             ('amber', T('Startup Settings', 'Configurações de Inicialização', 'Configuración de inicio'), T('safe mode, safe mode with networking, low-resolution video, disable driver signature enforcement', 'modo de segurança, com rede, vídeo de baixa resolução, desativar a imposição de assinatura de driver', 'modo seguro, con funciones de red, vídeo de baja resolución, deshabilitar uso obligatorio de controladores firmados')),
             ('slate', T('Command Prompt', 'Prompt de Comando', 'Símbolo del sistema'), T('bootrec, bcdboot, chkdsk, sfc /offbootdir, diskpart, copy files out', 'bootrec, bcdboot, chkdsk, sfc /offbootdir, diskpart, copiar arquivos', 'bootrec, bcdboot, chkdsk, sfc /offbootdir, diskpart, copiar archivos')),
             ('green', T('System Image Recovery', 'Recuperação de Imagem do Sistema', 'Recuperación de imagen del sistema'), T('restores a full image backup', 'restaura um backup de imagem completa', 'restaura una copia de imagen completa')),
             ('rose', T('Reset this PC', 'Restaurar o PC', 'Restablecer este PC'), T('reinstalls Windows (cloud download or local)', 'reinstala o Windows (download na nuvem ou local)', 'reinstala Windows (descarga en la nube o local)')),
             ('blue', T('UEFI Firmware Settings', 'Configurações de Firmware UEFI', 'Configuración de firmware UEFI'), T('restarts into the firmware setup', 'reinicia na configuração do firmware', 'reinicia en la configuración del firmware'))]
    for i, (col, h, d) in enumerate(tools):
        r, c = divmod(i, 2); x = 20 + c * 386; y = 50 + r * 82
        b += box(x, y, 374, 72, col, 10) + text(x + 16, y + 26, h[L], 14.5, 800, C[col][1], anchor='start') + text(x + 16, y + 48, d[L], 11.5, 500, INK, anchor='start', wrapn=60)
    b += text(W / 2, 390, T('Reach it: Shift + Restart, Settings → System → Recovery, two failed boots in a row, or boot from install media.', 'Como chegar: Shift + Reiniciar, Configurações → Sistema → Recuperação, duas falhas de boot seguidas, ou boot pela mídia de instalação.', 'Cómo llegar: Mayús + Reiniciar, Configuración → Sistema → Recuperación, dos arranques fallidos seguidos, o arrancar desde el medio de instalación.')[L], 12, 700, MUTED, wrapn=105)
    return svg(W, H, b, title)

def ch15_slow(L):
    title = T('"My computer is slow": where to look', '"Meu computador está lento": onde procurar', '"Mi ordenador va lento": dónde mirar')[L]
    W, H = 800, 380; b = text(W / 2, 28, title, 19, 700)
    cards = [('blue', 'CPU', T('a process at 100%? updates, antivirus scan, indexing, malware, throttling', 'processo a 100%? atualizações, verificação, indexação, malware, estrangulamento', '¿un proceso al 100 %? actualizaciones, análisis, indexación, malware, limitación')),
             ('violet', T('Memory', 'Memória', 'Memoria'), T('too many browser tabs and apps; memory leak; too little RAM', 'abas e apps demais; vazamento de memória; pouca RAM', 'demasiadas pestañas y apps; fuga de memoria; poca RAM')),
             ('amber', T('Disk', 'Disco', 'Disco'), T('100% active time; nearly full; failing drive; HDD instead of SSD', '100% de tempo ativo; quase cheio; disco falhando; HD em vez de SSD', '100 % de tiempo activo; casi lleno; disco que falla; HDD en vez de SSD')),
             ('teal', T('Network', 'Rede', 'Red'), T('sync clients, backups, updates; slow Wi-Fi; DNS', 'clientes de sincronização, backups, atualizações; Wi-Fi lento; DNS', 'clientes de sincronización, copias, actualizaciones; wifi lenta; DNS')),
             ('green', T('Startup', 'Inicialização', 'Inicio'), T('too many startup apps and services', 'apps e serviços demais na inicialização', 'demasiadas apps y servicios al inicio')),
             ('rose', T('Power and heat', 'Energia e calor', 'Energía y calor'), T('battery saver, power mode, overheating', 'economia de bateria, modo de energia, superaquecimento', 'ahorro de batería, modo de energía, sobrecalentamiento'))]
    for i, (col, h, d) in enumerate(cards):
        r, c = divmod(i, 3); x = 20 + c * 256; y = 50 + r * 140
        b += box(x, y, 244, 128, col, 10) + text(x + 122, y + 32, h if isinstance(h, str) else h[L], 16, 800, C[col][1]) + text(x + 122, y + 62, d[L], 12, 500, INK, wrapn=32)
    b += text(W / 2, 360, T('Tools: Task Manager (Processes, Performance, Startup apps), Resource Monitor, Performance Monitor, Reliability Monitor', 'Ferramentas: Gerenciador de Tarefas (Processos, Desempenho, Apps de inicialização), Monitor de Recursos, Monitor de Desempenho, Monitor de Confiabilidade', 'Herramientas: Administrador de tareas (Procesos, Rendimiento, Aplicaciones de arranque), Monitor de recursos, Monitor de rendimiento, Monitor de confiabilidad')[L], 11.5, 700, MUTED, wrapn=120)
    return svg(W, H, b, title)

def ch15_mobile(L):
    title = T('Fixing a misbehaving mobile app, step by step', 'Consertando um app de celular com problema, passo a passo', 'Arreglar una app móvil que falla, paso a paso')[L]
    W, H = 800, 300; b = text(W / 2, 28, title, 19, 700)
    st = [('green', T('Force close and reopen', 'Forçar fechamento e reabrir', 'Forzar cierre y reabrir')),
          ('teal', T('Restart the device', 'Reiniciar o aparelho', 'Reiniciar el dispositivo')),
          ('blue', T('Update the app and the OS', 'Atualizar app e sistema', 'Actualizar app y sistema')),
          ('violet', T('Check permissions, storage, network', 'Ver permissões, armazenamento, rede', 'Revisar permisos, almacenamiento, red')),
          ('amber', T('Clear cache (Android) / offload app (iOS)', 'Limpar cache (Android) / descarregar app (iOS)', 'Borrar caché (Android) / descargar app (iOS)')),
          ('rose', T('Reinstall the app', 'Reinstalar o app', 'Reinstalar la app')),
          ('slate', T('Back up, then factory reset (last resort)', 'Backup, depois restaurar de fábrica (último recurso)', 'Copia y luego restablecer de fábrica (último recurso)'))]
    for i, (col, h) in enumerate(st):
        x = 14 + i * 112
        b += box(x, 70, 102, 150, col, 10)
        b += f"<circle cx='{x + 51}' cy='100' r='16' fill='{C[col][1]}'/>" + text(x + 51, 106, str(i + 1), 15, 800, '#fff')
        b += text(x + 51, 140, h[L], 12, 700, INK, wrapn=14)
        if i < 6: b += arrow(x + 102, 145, x + 112, 145)
    b += text(W / 2, 262, T('Also check: the service itself is down? low storage? date and time correct? VPN or content filter in the way?', 'Veja também: o serviço está fora do ar? pouco armazenamento? data e hora certas? VPN ou filtro de conteúdo atrapalhando?', 'Revisa también: ¿el servicio está caído? ¿poco almacenamiento? ¿fecha y hora correctas? ¿una VPN o un filtro de contenido estorba?')[L], 12.5, 700, MUTED, wrapn=110)
    return svg(W, H, b, title)

def ch15_compromised(L):
    title = T('Signs that a browser or phone may be compromised', 'Sinais de que um navegador ou celular pode estar comprometido', 'Señales de que un navegador o un móvil pueden estar comprometidos')[L]
    W, H = 800, 360; b = text(W / 2, 28, title, 19, 700)
    left = T('Browser|Home page or search engine changed|Redirects to unexpected sites|Pop-ups and fake virus alerts|Unknown extensions or toolbars|Certificate warnings on known sites|Unexpected proxy settings',
             'Navegador|Página inicial ou buscador alterados|Redirecionamentos para sites inesperados|Pop-ups e falsos alertas de vírus|Extensões ou barras desconhecidas|Avisos de certificado em sites conhecidos|Configurações de proxy inesperadas',
             'Navegador|Página de inicio o buscador cambiados|Redirecciones a sitios inesperados|Ventanas emergentes y falsas alertas de virus|Extensiones o barras desconocidas|Avisos de certificado en sitios conocidos|Configuración de proxy inesperada')[L].split('|')
    right = T('Phone or tablet|High data use, battery drains fast|Unknown apps or profiles installed|Ads appearing outside apps|Texts or calls the user didn\'t make|Account sign-ins from unknown places|Device runs hot when idle',
              'Celular ou tablet|Uso alto de dados, bateria acaba rápido|Apps ou perfis desconhecidos instalados|Anúncios aparecendo fora dos apps|Mensagens ou ligações que o usuário não fez|Logins na conta de lugares desconhecidos|Aparelho esquenta parado',
              'Móvil o tableta|Mucho consumo de datos, la batería se agota|Apps o perfiles desconocidos instalados|Anuncios fuera de las apps|Mensajes o llamadas que el usuario no hizo|Inicios de sesión desde lugares desconocidos|El dispositivo se calienta en reposo')[L].split('|')
    for k, (items, col) in enumerate([(left, 'blue'), (right, 'violet')]):
        x = 20 + k * 390
        b += box(x, 50, 370, 290, col, 12) + text(x + 185, 82, items[0], 16, 800, C[col][1])
        for i, it in enumerate(items[1:]):
            b += text(x + 22, 120 + i * 38, '• ' + it, 13, 600, INK, anchor='start')
    return svg(W, H, b, title)

FIGS.update({'ch15-ladder': ch15_ladder, 'ch15-winre': ch15_winre, 'ch15-slow': ch15_slow, 'ch15-mobile': ch15_mobile, 'ch15-compromised': ch15_compromised})

# ---------------------------------------------------------------- Chapter 16 figures
def ch16_tiers(L):
    title = T('Support tiers: who handles what', 'Níveis de suporte: quem cuida de quê', 'Niveles de soporte: quién se ocupa de qué')[L]
    W, H = 800, 400; b = text(W / 2, 28, title, 19, 700)
    tiers = [('green', T('Tier 0: self-service', 'Nível 0: autoatendimento', 'Nivel 0: autoservicio'), T('knowledge base, portal, password reset, chatbot', 'base de conhecimento, portal, redefinir senha, chatbot', 'base de conocimiento, portal, restablecer contraseña, chatbot')),
             ('teal', T('Tier 1: service desk', 'Nível 1: central de serviços', 'Nivel 1: centro de servicios'), T('log every ticket, known fixes, accounts, first diagnosis', 'registra todo chamado, soluções conhecidas, contas, primeiro diagnóstico', 'registra cada incidencia, soluciones conocidas, cuentas, primer diagnóstico')),
             ('blue', T('Tier 2: desktop and field support', 'Nível 2: suporte de campo e desktop', 'Nivel 2: soporte de campo y puesto'), T('deeper troubleshooting, hardware, on-site visits, imaging', 'diagnóstico mais profundo, hardware, visitas, imagens', 'diagnóstico más profundo, hardware, visitas, imágenes')),
             ('violet', T('Tier 3: specialists and engineers', 'Nível 3: especialistas e engenheiros', 'Nivel 3: especialistas e ingenieros'), T('servers, network, security, cloud, applications', 'servidores, rede, segurança, nuvem, aplicações', 'servidores, red, seguridad, nube, aplicaciones')),
             ('slate', T('Vendors and manufacturers', 'Fornecedores e fabricantes', 'Proveedores y fabricantes'), T('warranty, bugs, product support', 'garantia, bugs, suporte do produto', 'garantía, errores, soporte del producto'))]
    for i, (col, h, d) in enumerate(tiers):
        y = 50 + i * 66; w = 480 + i * 60; x = (W - w) / 2
        b += box(x, y, w, 56, col, 10) + text(W / 2, y + 23, h[L], 15, 800, C[col][1]) + text(W / 2, y + 44, d[L], 12, 500, INK)
    b += text(W / 2, 392, T('Escalate with full notes so the next person never starts from zero.', 'Escale com anotações completas para a próxima pessoa nunca começar do zero.', 'Escala con notas completas para que la siguiente persona nunca empiece de cero.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch16_priority(L):
    title = T('Priority = impact × urgency', 'Prioridade = impacto × urgência', 'Prioridad = impacto × urgencia')[L]
    W, H = 800, 380; b = text(W / 2, 28, title, 19, 700)
    imp = T('High impact|many users or a critical service|Medium impact|a team or department|Low impact|one user', 'Impacto alto|muitos usuários ou serviço crítico|Impacto médio|uma equipe ou setor|Impacto baixo|um usuário', 'Impacto alto|muchos usuarios o servicio crítico|Impacto medio|un equipo o departamento|Impacto bajo|un usuario')[L].split('|')
    urg = T('High urgency|work stopped|Medium urgency|workaround exists|Low urgency|can wait', 'Urgência alta|trabalho parado|Urgência média|há alternativa|Urgência baixa|pode esperar', 'Urgencia alta|trabajo parado|Urgencia media|hay alternativa|Urgencia baja|puede esperar')[L].split('|')
    grid = [['P1', 'P2', 'P3'], ['P2', 'P3', 'P4'], ['P3', 'P4', 'P4']]
    cols = {'P1': 'rose', 'P2': 'amber', 'P3': 'blue', 'P4': 'green'}
    for j in range(3):
        x = 250 + j * 140
        b += text(x + 65, 62, urg[j * 2], 13, 800, INK) + text(x + 65, 80, urg[j * 2 + 1], 11.5, 500, MUTED)
    for i in range(3):
        y = 96 + i * 70
        b += text(30, y + 30, imp[i * 2], 13, 800, INK, anchor='start') + text(30, y + 48, imp[i * 2 + 1], 11.5, 500, MUTED, anchor='start')
        for j in range(3):
            pr = grid[i][j]; x = 250 + j * 140
            b += box(x, y, 130, 60, cols[pr], 8) + text(x + 65, y + 38, pr, 20, 800, C[cols[pr]][1])
    sla = T('P1 critical: respond 15 min, update hourly|P2 high: respond 1 h|P3 medium: respond 4 h|P4 low: respond 1 business day', 'P1 crítica: resposta 15 min, atualização a cada hora|P2 alta: resposta 1 h|P3 média: resposta 4 h|P4 baixa: resposta 1 dia útil', 'P1 crítica: respuesta 15 min, actualización cada hora|P2 alta: respuesta 1 h|P3 media: respuesta 4 h|P4 baja: respuesta 1 día laborable')[L].split('|')
    for i, t_ in enumerate(sla):
        b += text(40 + (i % 2) * 380, 330 + (i // 2) * 22, '• ' + t_, 12, 600, INK, anchor='start')
    b += text(W / 2, 374, T('Example targets; every organization sets its own in its SLA.', 'Metas de exemplo; cada organização define as suas no SLA.', 'Objetivos de ejemplo; cada organización fija los suyos en su SLA.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)

def ch16_ticket(L):
    title = T('The life of a ticket', 'A vida de um chamado', 'La vida de una incidencia')[L]
    W, H = 800, 300; b = text(W / 2, 28, title, 19, 700)
    st = [('slate', T('New', 'Novo', 'Nueva'), T('logged with user, device, category, impact', 'registrado com usuário, aparelho, categoria, impacto', 'registrada con usuario, equipo, categoría, impacto')),
          ('blue', T('Assigned', 'Atribuído', 'Asignada'), T('priority set; owner chosen', 'prioridade definida; responsável escolhido', 'prioridad fijada; responsable elegido')),
          ('violet', T('In progress', 'Em andamento', 'En curso'), T('troubleshoot; notes as you go', 'diagnóstico; anotações durante', 'diagnóstico; notas sobre la marcha')),
          ('amber', T('Pending', 'Pendente', 'Pendiente'), T('waiting on user, vendor, parts or change', 'aguardando usuário, fornecedor, peças ou mudança', 'esperando al usuario, proveedor, piezas o cambio')),
          ('green', T('Resolved', 'Resolvido', 'Resuelta'), T('fix applied; user confirms', 'correção aplicada; usuário confirma', 'solución aplicada; el usuario confirma')),
          ('teal', T('Closed', 'Fechado', 'Cerrada'), T('documented; survey; KB updated', 'documentado; pesquisa; base atualizada', 'documentada; encuesta; base actualizada'))]
    for i, (col, h, d) in enumerate(st):
        x = 14 + i * 130
        b += box(x, 70, 118, 150, col, 10) + text(x + 59, 104, h[L], 15, 800, C[col][1]) + text(x + 59, 136, d[L], 11.5, 500, INK, wrapn=16)
        if i < 5: b += arrow(x + 118, 145, x + 130, 145)
    b += text(W / 2, 260, T('A ticket can go back from Resolved to In progress if the user says it is not fixed.', 'Um chamado pode voltar de Resolvido para Em andamento se o usuário disser que não foi resolvido.', 'Una incidencia puede volver de Resuelta a En curso si el usuario dice que no está arreglada.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch16_change(L):
    title = T('Change management: no surprises', 'Gestão de mudanças: sem surpresas', 'Gestión de cambios: sin sorpresas')[L]
    W, H = 800, 330; b = text(W / 2, 28, title, 19, 700)
    st = [('blue', T('Request', 'Solicitação', 'Solicitud'), T('purpose, scope, affected systems, date and time', 'objetivo, escopo, sistemas afetados, data e hora', 'objetivo, alcance, sistemas afectados, fecha y hora')),
          ('violet', T('Risk analysis', 'Análise de risco', 'Análisis de riesgos'), T('impact and likelihood; risk level', 'impacto e probabilidade; nível de risco', 'impacto y probabilidad; nivel de riesgo')),
          ('amber', T('Test', 'Teste', 'Prueba'), T('try it in a sandbox or on a pilot group', 'teste em sandbox ou num grupo piloto', 'pruébalo en un entorno aislado o un grupo piloto')),
          ('rose', T('Approve (CAB)', 'Aprovar (CAB)', 'Aprobar (CAB)'), T('change advisory board signs off; users notified', 'comitê de mudanças aprova; usuários avisados', 'el comité de cambios aprueba; se avisa a los usuarios')),
          ('teal', T('Implement', 'Implementar', 'Implementar'), T('in the window, with a backout plan ready', 'na janela, com plano de reversão pronto', 'en la ventana, con un plan de vuelta atrás listo')),
          ('green', T('Review and document', 'Revisar e documentar', 'Revisar y documentar'), T('did it work? update records and diagrams', 'funcionou? atualize registros e diagramas', '¿funcionó? actualiza registros y diagramas'))]
    for i, (col, h, d) in enumerate(st):
        r, c = divmod(i, 3); x = 20 + c * 256; y = 50 + r * 130
        b += box(x, y, 236, 110, col, 10)
        b += f"<circle cx='{x + 24}' cy='{y + 26}' r='14' fill='{C[col][1]}'/>" + text(x + 24, y + 31, str(i + 1), 13, 800, '#fff')
        b += text(x + 46, y + 31, h[L], 14.5, 800, C[col][1], anchor='start') + text(x + 118, y + 64, d[L], 12, 500, INK, wrapn=32)
        if c < 2: b += arrow(x + 236, y + 55, x + 256, y + 55)
    b += text(W / 2, 318, T('Standard (pre-approved), normal and emergency changes follow different paths.', 'Mudanças padrão (pré-aprovadas), normais e emergenciais seguem caminhos diferentes.', 'Los cambios estándar (preaprobados), normales y de emergencia siguen caminos distintos.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch16_remote(L):
    title = T('Remote access tools and how to keep them safe', 'Ferramentas de acesso remoto e como mantê-las seguras', 'Herramientas de acceso remoto y cómo mantenerlas seguras')[L]
    W, H = 800, 400; b = text(W / 2, 28, title, 19, 700)
    rows = [('RDP', T('full Windows desktop (TCP 3389)', 'área de trabalho completa do Windows (TCP 3389)', 'escritorio completo de Windows (TCP 3389)'), T('only via VPN or gateway, NLA, MFA', 'só por VPN ou gateway, NLA, MFA', 'solo por VPN o pasarela, NLA, MFA')),
            ('SSH', T('command line on Linux, network devices (TCP 22)', 'linha de comando em Linux e equipamentos (TCP 22)', 'línea de comandos en Linux y equipos de red (TCP 22)'), T('keys instead of passwords', 'chaves em vez de senhas', 'claves en lugar de contraseñas')),
            ('VNC', T('screen sharing, cross-platform', 'compartilhamento de tela, multiplataforma', 'compartir pantalla, multiplataforma'), T('encrypt it or tunnel it; strong password', 'criptografe ou use túnel; senha forte', 'cífralo o túnelo; contraseña fuerte')),
            ('VPN', T('puts the device on the company network', 'coloca o aparelho na rede da empresa', 'coloca el equipo en la red de la empresa'), T('MFA; only what the role needs', 'MFA; só o que a função precisa', 'MFA; solo lo que el puesto necesita')),
            ('RMM', T('manage, patch and script many endpoints', 'gerenciar, atualizar e rodar scripts em muitos endpoints', 'gestionar, parchear y ejecutar scripts en muchos equipos'), T('protect the console: it controls everything', 'proteja o console: ele controla tudo', 'protege la consola: lo controla todo')),
            (T('Screen sharing', 'Compart. de tela', 'Compartir pantalla')[L], T('Quick Assist, Teams, vendor tools', 'Assistência Rápida, Teams, ferramentas do fornecedor', 'Asistencia rápida, Teams, herramientas del proveedor'), T('user consent; verify who is calling', 'consentimento do usuário; confirme quem liga', 'consentimiento del usuario; verifica quién llama'))]
    b += text(30, 64, T('Tool', 'Ferramenta', 'Herramienta')[L], 12.5, 800, MUTED, anchor='start') + text(160, 64, T('What it does', 'O que faz', 'Qué hace')[L], 12.5, 800, MUTED, anchor='start') + text(476, 64, T('Keep it safe', 'Segurança', 'Seguridad')[L], 12.5, 800, MUTED, anchor='start')
    cl = ['blue', 'slate', 'violet', 'teal', 'amber', 'green']
    for i, (n, d, sfe) in enumerate(rows):
        y = 76 + i * 50
        b += box(20, y, 760, 42, cl[i], 8) + text(32, y + 27, n if isinstance(n, str) else n[L], 12.5, 800, C[cl[i]][1], anchor='start')
        b += text(160, y + 27, d[L], 11.5, 600, INK, anchor='start') + text(476, y + 27, sfe[L], 11.5, 600, INK, anchor='start')
    b += text(W / 2, 390, T('Scammers use the same tools: never let an unexpected caller connect to your computer.', 'Golpistas usam as mesmas ferramentas: nunca deixe quem ligou sem aviso se conectar ao seu computador.', 'Los estafadores usan las mismas herramientas: nunca dejes que alguien que llama sin aviso se conecte a tu equipo.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch16_incident(L):
    title = T('Security incident response', 'Resposta a incidentes de segurança', 'Respuesta a incidentes de seguridad')[L]
    W, H = 800, 300; b = text(W / 2, 28, title, 19, 700)
    st = [('slate', T('Prepare', 'Preparar', 'Preparar'), T('plan, contacts, tools, backups', 'plano, contatos, ferramentas, backups', 'plan, contactos, herramientas, copias')),
          ('blue', T('Detect and analyze', 'Detectar e analisar', 'Detectar y analizar'), T('what happened? how big? report it', 'o que houve? qual o tamanho? reporte', '¿qué pasó? ¿qué alcance? notifícalo')),
          ('rose', T('Contain', 'Conter', 'Contener'), T('isolate devices, disable accounts', 'isolar aparelhos, desativar contas', 'aislar equipos, desactivar cuentas')),
          ('amber', T('Eradicate', 'Erradicar', 'Erradicar'), T('remove malware and the way in', 'remover o malware e a porta de entrada', 'eliminar el malware y la vía de entrada')),
          ('teal', T('Recover', 'Recuperar', 'Recuperar'), T('restore, monitor closely', 'restaurar, monitorar de perto', 'restaurar, vigilar de cerca')),
          ('green', T('Lessons learned', 'Lições aprendidas', 'Lecciones aprendidas'), T('what to change so it does not recur', 'o que mudar para não se repetir', 'qué cambiar para que no se repita'))]
    for i, (col, h, d) in enumerate(st):
        x = 14 + i * 130
        b += box(x, 70, 118, 140, col, 10) + text(x + 59, 104, h[L], 14, 800, C[col][1], wrapn=14) + text(x + 59, 150, d[L], 11.5, 500, INK, wrapn=16)
        if i < 5: b += arrow(x + 118, 140, x + 130, 140)
    b += text(W / 2, 250, T('First responder: identify, report, preserve evidence (chain of custody), document everything.', 'Primeiro a responder: identificar, reportar, preservar evidências (cadeia de custódia), documentar tudo.', 'Primer interviniente: identificar, notificar, preservar pruebas (cadena de custodia), documentarlo todo.')[L], 12.5, 700, MUTED, wrapn=110)
    return svg(W, H, b, title)

FIGS.update({'ch16-tiers': ch16_tiers, 'ch16-priority': ch16_priority, 'ch16-ticket': ch16_ticket, 'ch16-change': ch16_change, 'ch16-remote': ch16_remote, 'ch16-incident': ch16_incident})

# ---------------------------------------------------------------- Chapter 17 figures
def ch17_lifecycle(L):
    title = T('The IT asset life cycle', 'O ciclo de vida dos ativos de TI', 'El ciclo de vida de los activos de TI')[L]
    W, H = 800, 480; b = text(W / 2, 28, title, 19, 700)
    import math
    st = [('blue', T('Plan and procure', 'Planejar e comprar', 'Planificar y comprar'), T('standards, quotes, approval, purchase order', 'padrões, cotações, aprovação, pedido de compra', 'estándares, presupuestos, aprobación, pedido')),
          ('violet', T('Receive and tag', 'Receber e etiquetar', 'Recibir y etiquetar'), T('asset tag, serial, record in the inventory', 'etiqueta de patrimônio, série, registro no inventário', 'etiqueta de inventario, serie, alta en el inventario')),
          ('teal', T('Deploy', 'Implantar', 'Desplegar'), T('image or Autopilot, assign to a user', 'imagem ou Autopilot, atribuir a um usuário', 'imagen o Autopilot, asignar a un usuario')),
          ('green', T('Operate and maintain', 'Operar e manter', 'Operar y mantener'), T('patches, repairs, warranty, moves', 'atualizações, reparos, garantia, mudanças', 'parches, reparaciones, garantía, traslados')),
          ('amber', T('Retire', 'Aposentar', 'Retirar'), T('end of life or lease; recover from the user', 'fim de vida ou de leasing; recolher do usuário', 'fin de vida o de renting; recoger del usuario')),
          ('rose', T('Sanitize and dispose', 'Sanitizar e descartar', 'Borrar y eliminar'), T('wipe or destroy data; certificate; recycle', 'apagar ou destruir dados; certificado; reciclar', 'borrar o destruir datos; certificado; reciclar'))]
    cx, cy = 400, 258
    for i, (col, h, d) in enumerate(st):
        a = -math.pi / 2 + i * 2 * math.pi / 6
        x, y = cx + 262 * math.cos(a), cy + 176 * math.sin(a)
        b += box(x - 120, y - 34, 240, 68, col, 12)
        b += f"<circle cx='{x - 120}' cy='{y - 34}' r='14' fill='{C[col][1]}'/>" + text(x - 120, y - 29, str(i + 1), 13, 800, '#fff')
        b += text(x, y - 8, h[L], 14.5, 800, C[col][1]) + text(x, y + 14, d[L], 11.5, 500, INK, wrapn=38)
    b += text(cx, cy - 6, T('inventory /', 'inventário /', 'inventario /')[L], 13, 800, MUTED) + text(cx, cy + 12, 'CMDB', 13, 800, MUTED)
    return svg(W, H, b, title)

def ch17_power(L):
    title = T('Power problems and what protects against them', 'Problemas de energia e o que protege contra eles', 'Problemas eléctricos y qué protege contra ellos')[L]
    W, H = 800, 400; b = text(W / 2, 28, title, 19, 700)
    rows = [(T('Spike / surge', 'Pico / surto', 'Pico / sobretensión'), T('very short high voltage (lightning, switching)', 'tensão alta muito breve (raio, manobras)', 'tensión alta muy breve (rayo, conmutaciones)'), T('surge suppressor, UPS', 'protetor contra surtos, nobreak', 'protector contra sobretensiones, SAI'), 'rose'),
            (T('Sag / brownout', 'Afundamento / subtensão', 'Hueco / subtensión'), T('voltage drops below normal', 'tensão cai abaixo do normal', 'la tensión baja de lo normal'), T('line-interactive or online UPS', 'nobreak interativo ou online', 'SAI interactivo u online'), 'amber'),
            (T('Blackout', 'Apagão', 'Apagón'), T('power lost completely', 'perda total de energia', 'pérdida total de corriente'), T('UPS for minutes, generator for hours', 'nobreak por minutos, gerador por horas', 'SAI para minutos, generador para horas'), 'slate'),
            (T('Noise', 'Ruído', 'Ruido'), T('electrical interference on the line', 'interferência elétrica na linha', 'interferencias eléctricas en la línea'), T('line conditioner, online UPS', 'condicionador de linha, nobreak online', 'acondicionador de línea, SAI online'), 'violet')]
    b += text(30, 64, T('Problem', 'Problema', 'Problema')[L], 12.5, 800, MUTED, anchor='start') + text(210, 64, T('What happens', 'O que acontece', 'Qué ocurre')[L], 12.5, 800, MUTED, anchor='start') + text(520, 64, T('Protection', 'Proteção', 'Protección')[L], 12.5, 800, MUTED, anchor='start')
    for i, (p_, d, pr, col) in enumerate(rows):
        y = 76 + i * 52
        b += box(20, y, 760, 44, col, 8) + text(32, y + 28, p_[L], 13.5, 800, C[col][1], anchor='start') + text(210, y + 28, d[L], 12, 600, INK, anchor='start') + text(520, y + 28, pr[L], 12, 700, INK, anchor='start')
    ups = [(T('Standby (offline)', 'Standby (offline)', 'En espera (offline)'), T('switches to battery when power fails; cheapest', 'passa para a bateria na falha; mais barato', 'pasa a batería si falla la red; el más barato')),
           (T('Line-interactive', 'Interativo', 'Interactivo'), T('also corrects sags and swells without battery', 'também corrige afundamentos sem usar bateria', 'también corrige huecos sin usar batería')),
           (T('Online (double conversion)', 'Online (dupla conversão)', 'Online (doble conversión)'), T('always runs from the inverter; cleanest power', 'sempre pelo inversor; energia mais limpa', 'siempre desde el inversor; la corriente más limpia'))]
    b += text(30, 306, T('UPS types', 'Tipos de nobreak', 'Tipos de SAI')[L], 13, 800, INK, anchor='start')
    for i, (h, d) in enumerate(ups):
        x = 20 + i * 256
        b += box(x, 316, 244, 70, 'teal', 8) + text(x + 122, 340, h[L], 13, 800, C['teal'][1]) + text(x + 122, 362, d[L], 11.5, 500, INK, wrapn=36)
    return svg(W, H, b, title)

def ch17_safety(L):
    title = T('Personal safety on the job', 'Segurança pessoal no trabalho', 'Seguridad personal en el trabajo')[L]
    W, H = 800, 380; b = text(W / 2, 28, title, 19, 700)
    cards = [('rose', T('Electrical', 'Elétrica', 'Eléctrica'), T('unplug first; never open PSUs or CRTs; grounded equipment', 'tire da tomada antes; nunca abra fontes ou CRTs; equipamento aterrado', 'desenchufa primero; nunca abras fuentes ni CRT; equipos con toma de tierra')),
             ('blue', 'ESD', T('wrist strap, mat, antistatic bags; hold boards by the edges', 'pulseira, manta, sacos antiestáticos; segure placas pelas bordas', 'pulsera, alfombrilla, bolsas antiestáticas; sujeta las placas por los bordes')),
             ('amber', T('Fire', 'Incêndio', 'Incendio'), T('Class C (electrical): CO2 or clean agent; never water', 'Classe C (elétrico): CO2 ou agente limpo; nunca água', 'Clase eléctrica: CO2 o agente limpio; nunca agua')),
             ('violet', T('Lifting', 'Levantamento', 'Levantar peso'), T('bend knees, straight back, get help or a cart for heavy loads', 'dobre os joelhos, costas retas, peça ajuda ou carrinho', 'dobla las rodillas, espalda recta, pide ayuda o un carro')),
             ('teal', T('Eyes and lungs', 'Olhos e pulmões', 'Ojos y pulmones'), T('safety glasses; mask for toner and dust', 'óculos de proteção; máscara para toner e poeira', 'gafas de seguridad; mascarilla para tóner y polvo')),
             ('green', T('Workspace', 'Local de trabalho', 'Lugar de trabajo'), T('cables taped or covered; no jewelry near circuits; ladders', 'cabos presos ou cobertos; sem joias perto de circuitos; escadas', 'cables sujetos o cubiertos; sin joyas cerca de circuitos; escaleras'))]
    for i, (col, h, d) in enumerate(cards):
        r, c = divmod(i, 3); x = 20 + c * 256; y = 50 + r * 150
        b += box(x, y, 244, 138, col, 10) + text(x + 122, y + 32, h if isinstance(h, str) else h[L], 16, 800, C[col][1]) + text(x + 122, y + 64, d[L], 12, 500, INK, wrapn=32)
    b += text(W / 2, 362, T('Follow local regulations and the organization\'s safety policy; report hazards and injuries.', 'Siga as normas locais e a política de segurança da organização; informe riscos e acidentes.', 'Sigue la normativa local y la política de seguridad de la organización; informa de riesgos y accidentes.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch17_disposal(L):
    title = T('Disposing of IT waste responsibly', 'Descarte responsável de resíduos de TI', 'Eliminar los residuos de TI de forma responsable')[L]
    W, H = 800, 360; b = text(W / 2, 28, title, 19, 700)
    rows = [('amber', T('Batteries', 'Baterias', 'Baterías'), T('never in the trash; tape terminals; battery recycling point; swollen ones in a fire-safe container', 'nunca no lixo comum; isole os polos com fita; ponto de coleta; estufadas em recipiente à prova de fogo', 'nunca a la basura; aísla los bornes con cinta; punto de reciclaje; las hinchadas en un contenedor ignífugo')),
            ('slate', T('Toner and ink', 'Toner e tinta', 'Tóner y tinta'), T('return programs or recyclers; clean spills with a toner vacuum, not a normal one', 'programas de devolução ou recicladores; limpe vazamentos com aspirador de toner', 'programas de devolución o recicladores; limpia derrames con aspiradora de tóner')),
            ('teal', T('E-waste', 'Lixo eletrônico', 'Residuos electrónicos'), T('certified e-waste recyclers; wipe or destroy data first', 'recicladores certificados; apague ou destrua os dados antes', 'recicladores certificados; borra o destruye antes los datos')),
            ('violet', T('CRTs and old monitors', 'CRTs e monitores antigos', 'CRT y monitores antiguos'), T('contain lead; hazardous waste handling', 'contêm chumbo; resíduo perigoso', 'contienen plomo; tratamiento como residuo peligroso')),
            ('blue', T('Chemicals and cleaners', 'Produtos químicos e de limpeza', 'Productos químicos y de limpieza'), T('read the safety data sheet (SDS) for handling, spills and disposal', 'leia a ficha de segurança (FDS/SDS) sobre manuseio, vazamentos e descarte', 'lee la ficha de datos de seguridad (FDS/SDS) sobre manipulación, derrames y eliminación'))]
    for i, (col, h, d) in enumerate(rows):
        y = 50 + i * 60
        b += box(20, y, 760, 52, col, 8) + text(32, y + 31, h[L], 12.5, 800, C[col][1], anchor='start') + text(268, y + 31, d[L], 12, 600, INK, anchor='start', wrapn=80)
    return svg(W, H, b, title)

def ch17_licenses(L):
    title = T('Software licenses at a glance', 'Licenças de software num relance', 'Licencias de software de un vistazo')[L]
    W, H = 800, 380; b = text(W / 2, 28, title, 19, 700)
    rows = [('blue', T('Perpetual', 'Perpétua', 'Perpetua'), T('pay once, use that version indefinitely; updates may cost extra', 'paga uma vez, usa a versão para sempre; atualizações podem custar à parte', 'pagas una vez y usas esa versión indefinidamente; las actualizaciones pueden costar aparte')),
            ('violet', T('Subscription', 'Assinatura', 'Suscripción'), T('pay monthly or yearly; stops working if not renewed', 'paga por mês ou ano; para de funcionar se não renovar', 'pagas al mes o al año; deja de funcionar si no renuevas')),
            ('teal', T('Per user / per device', 'Por usuário / por dispositivo', 'Por usuario / por dispositivo'), T('who or what may run it; count installs against licenses', 'quem ou o que pode usar; compare instalações e licenças', 'quién o qué puede usarlo; compara instalaciones con licencias')),
            ('amber', T('Personal vs. corporate', 'Pessoal x corporativa', 'Personal frente a empresarial'), T('home or student licenses usually forbid business use', 'licenças domésticas ou de estudante costumam proibir uso comercial', 'las licencias domésticas o de estudiante suelen prohibir el uso empresarial')),
            ('green', T('Open source', 'Código aberto', 'Código abierto'), T('source available; follow the license terms (GPL, MIT, Apache)', 'código disponível; siga os termos (GPL, MIT, Apache)', 'código disponible; respeta los términos (GPL, MIT, Apache)')),
            ('slate', 'EULA / DRM', T('the agreement you accept; technical limits on copying and use', 'o contrato que você aceita; limites técnicos de cópia e uso', 'el contrato que aceptas; límites técnicos de copia y uso'))]
    for i, (col, h, d) in enumerate(rows):
        y = 50 + i * 52
        b += box(20, y, 760, 44, col, 8) + text(34, y + 28, h if isinstance(h, str) else h[L], 13.5, 800, C[col][1], anchor='start') + text(250, y + 28, d[L], 12, 600, INK, anchor='start')
    return svg(W, H, b, title)

def ch17_data(L):
    title = T('Regulated data: handle with extra care', 'Dados regulados: cuidado redobrado', 'Datos regulados: máximo cuidado')[L]
    W, H = 800, 330; b = text(W / 2, 28, title, 19, 700)
    cards = [('blue', 'PII', T('names with ID numbers, addresses, birth dates: anything that identifies a person', 'nomes com documentos, endereços, datas de nascimento: o que identifica uma pessoa', 'nombres con documentos, direcciones, fechas de nacimiento: lo que identifica a alguien')),
             ('rose', 'PHI', T('health records, diagnoses, insurance details', 'prontuários, diagnósticos, dados de convênio', 'historias clínicas, diagnósticos, datos del seguro')),
             ('amber', 'PCI', T('payment card numbers, CVV codes, cardholder data', 'números de cartão, CVV, dados do titular', 'números de tarjeta, CVV, datos del titular')),
             ('violet', T('Government', 'Governo', 'Gobierno')[L], T('passports, tax and social security numbers, classified data', 'passaportes, CPF/NIS, dados sigilosos', 'pasaportes, números fiscales y de seguridad social, datos clasificados'))]
    for i, (col, h, d) in enumerate(cards):
        x = 20 + i * 192
        b += box(x, 50, 180, 170, col, 10) + text(x + 90, 86, h, 20, 800, C[col][1]) + text(x + 90, 120, d[L], 12, 500, INK, wrapn=24)
    b += text(W / 2, 252, T('Laws and standards: GDPR (EU), LGPD (Brazil), HIPAA (US health), PCI DSS (cards), and national privacy laws.', 'Leis e normas: GDPR (UE), LGPD (Brasil), HIPAA (saúde, EUA), PCI DSS (cartões) e leis nacionais de privacidade.', 'Leyes y normas: RGPD (UE), LGPD (Brasil), HIPAA (salud, EE. UU.), PCI DSS (tarjetas) y leyes nacionales de privacidad.')[L], 12.5, 700, INK, wrapn=110)
    b += text(W / 2, 294, T('Collect only what is needed, encrypt it, limit access, keep it only as long as required.', 'Colete só o necessário, criptografe, limite o acesso, guarde só pelo tempo exigido.', 'Recoge solo lo necesario, cífralo, limita el acceso, consérvalo solo el tiempo exigido.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

FIGS.update({'ch17-lifecycle': ch17_lifecycle, 'ch17-power': ch17_power, 'ch17-safety': ch17_safety, 'ch17-disposal': ch17_disposal, 'ch17-licenses': ch17_licenses, 'ch17-data': ch17_data})

# ---------------------------------------------------------------- Chapter 18 figures
def ch18_domains(L):
    title = T('What the A+ exams cover (V15 domain weights)', 'O que as provas A+ cobram (pesos dos domínios V15)', 'Qué cubren los exámenes A+ (peso de los dominios V15)')[L]
    W, H = 800, 430; b = text(W / 2, 28, title, 19, 700)
    c1 = [(T('Mobile devices', 'Dispositivos móveis', 'Dispositivos móviles'), 13, '6'), (T('Networking', 'Redes', 'Redes'), 23, '12'), (T('Hardware', 'Hardware', 'Hardware'), 25, '2–5, 7'), (T('Virtualization and cloud', 'Virtualização e nuvem', 'Virtualización y nube'), 11, '11'), (T('Hardware and network troubleshooting', 'Diagnóstico de hardware e rede', 'Diagnóstico de hardware y red'), 28, '12, 14')]
    c2 = [(T('Operating systems', 'Sistemas operacionais', 'Sistemas operativos'), 28, '8–10'), (T('Security', 'Segurança', 'Seguridad'), 28, '13'), (T('Software troubleshooting', 'Diagnóstico de software', 'Diagnóstico de software'), 23, '15'), (T('Operational procedures', 'Procedimentos operacionais', 'Procedimientos operativos'), 21, '16–17')]
    for k, (rows, head, col) in enumerate([(c1, T('Core 1 (220-1201) · pass 675', 'Core 1 (220-1201) · aprovação 675', 'Core 1 (220-1201) · aprobado 675'), 'blue'), (c2, T('Core 2 (220-1202) · pass 700', 'Core 2 (220-1202) · aprovação 700', 'Core 2 (220-1202) · aprobado 700'), 'violet')]):
        y0 = 56 + k * 200
        b += text(30, y0 + 4, head[L], 14.5, 800, C[col][1], anchor='start')
        for i, (n, pct, chs) in enumerate(rows):
            y = y0 + 16 + i * 34
            b += text(30, y + 19, n[L], 12.5, 600, INK, anchor='start')
            b += f"<rect x='300' y='{y + 4}' width='{pct * 13}' height='22' rx='4' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.5'/>"
            b += text(306 + pct * 13, y + 20, f"{pct}%", 12.5, 800, C[col][1], anchor='start')
            b += text(780, y + 19, T('ch ', 'cap. ', 'cap. ')[L] + chs, 11.5, 600, MUTED, anchor='end')
    b += text(W / 2, 420, T('Each exam: up to 90 questions in 90 minutes; scale 100–900; both exams from the same version.', 'Cada prova: até 90 questões em 90 minutos; escala de 100 a 900; as duas provas da mesma versão.', 'Cada examen: hasta 90 preguntas en 90 minutos; escala de 100 a 900; ambos de la misma versión.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)

def ch18_path(L):
    title = T('Where A+ can lead', 'Para onde o A+ pode levar', 'Adónde puede llevar A+')[L]
    W, H = 800, 420; b = text(W / 2, 28, title, 19, 700)
    b += box(300, 46, 200, 56, 'green', 12) + text(400, 70, 'CompTIA A+', 16, 800, C['green'][1]) + text(400, 90, T('help desk · desktop support', 'help desk · suporte técnico', 'soporte · técnico de puesto')[L], 11.5, 600, INK)
    tracks = [('blue', T('Networking', 'Redes', 'Redes'), 'Network+ · CCNA', T('network technician, NOC, network engineer', 'técnico de redes, NOC, engenheiro de redes', 'técnico de redes, NOC, ingeniero de redes')),
              ('rose', T('Security', 'Segurança', 'Seguridad'), 'Security+ · CySA+', T('SOC analyst, security engineer', 'analista de SOC, engenheiro de segurança', 'analista SOC, ingeniero de seguridad')),
              ('teal', T('Cloud', 'Nuvem', 'Nube'), 'Azure · AWS · Cloud+', T('cloud administrator, cloud engineer', 'administrador de nuvem, engenheiro de nuvem', 'administrador cloud, ingeniero cloud')),
              ('violet', T('Systems and endpoints', 'Sistemas e endpoints', 'Sistemas y equipos'), 'Microsoft · Linux+', T('systems administrator, endpoint engineer', 'administrador de sistemas, engenheiro de endpoints', 'administrador de sistemas, ingeniero de puestos')),
              ('amber', T('Service management', 'Gestão de serviços', 'Gestión de servicios'), 'ITIL · Project+', T('service desk lead, IT manager', 'líder da central, gerente de TI', 'responsable del centro, gerente de TI'))]
    for i, (col, h, certs, roles) in enumerate(tracks):
        x = 14 + i * 156
        b += arrow(400, 102, x + 72, 150)
        b += box(x, 152, 144, 200, col, 10) + text(x + 72, 180, h[L], 14, 800, C[col][1], wrapn=16) + text(x + 72, 226, certs, 12, 700, INK, wrapn=18) + text(x + 72, 280, roles[L], 11.5, 500, MUTED, wrapn=18)
    b += text(W / 2, 390, T('Pick one direction after a year or so of real support work; experience counts as much as certificates.', 'Escolha uma direção depois de cerca de um ano de suporte real; experiência conta tanto quanto certificados.', 'Elige una dirección tras un año más o menos de soporte real; la experiencia cuenta tanto como los certificados.')[L], 12.5, 700, MUTED, wrapn=110)
    return svg(W, H, b, title)

def ch18_plan(L):
    title = T('A 12-week study plan for both exams', 'Um plano de estudo de 12 semanas para as duas provas', 'Un plan de estudio de 12 semanas para ambos exámenes')[L]
    W, H = 800, 360; b = text(W / 2, 28, title, 19, 700)
    weeks = [('blue', '1–2', T('Hardware, mobile (ch 1–7)', 'Hardware, móveis (cap. 1–7)', 'Hardware, móviles (cap. 1–7)')),
             ('teal', '3', T('Networking (ch 12)', 'Redes (cap. 12)', 'Redes (cap. 12)')),
             ('violet', '4', T('Virtualization, cloud (ch 11)', 'Virtualização, nuvem (cap. 11)', 'Virtualización, nube (cap. 11)')),
             ('amber', '5', T('Troubleshooting (ch 14) + Core 1 practice exams', 'Diagnóstico (cap. 14) + simulados Core 1', 'Diagnóstico (cap. 14) + simulacros Core 1')),
             ('rose', '6', T('Review weak areas; sit Core 1', 'Revise pontos fracos; faça a Core 1', 'Repasa puntos débiles; haz el Core 1')),
             ('blue', '7–8', T('Windows, CLI, macOS, Linux (ch 8–10)', 'Windows, CLI, macOS, Linux (cap. 8–10)', 'Windows, CLI, macOS, Linux (cap. 8–10)')),
             ('rose', '9', T('Security (ch 13)', 'Segurança (cap. 13)', 'Seguridad (cap. 13)')),
             ('teal', '10', T('Software troubleshooting (ch 15)', 'Diagnóstico de software (cap. 15)', 'Diagnóstico de software (cap. 15)')),
             ('green', '11', T('Operational procedures (ch 16–17) + Core 2 practice', 'Procedimentos (cap. 16–17) + simulados Core 2', 'Procedimientos (cap. 16–17) + simulacros Core 2')),
             ('violet', '12', T('Review weak areas; sit Core 2', 'Revise pontos fracos; faça a Core 2', 'Repasa puntos débiles; haz el Core 2'))]
    for i, (col, wk, d) in enumerate(weeks):
        r, c = divmod(i, 5); x = 14 + c * 156; y = 52 + r * 130
        b += box(x, y, 146, 116, col, 10) + text(x + 73, y + 30, T('Week ', 'Semana ', 'Semana ')[L] + wk, 14, 800, C[col][1]) + text(x + 73, y + 60, d[L], 11.5, 600, INK, wrapn=20)
    b += text(W / 2, 334, T('Daily: 45–90 minutes reading and listening, one lab, 20 review questions, 10 flashcards.', 'Todo dia: 45–90 minutos de leitura e áudio, um laboratório, 20 questões, 10 flashcards.', 'Cada día: 45–90 minutos de lectura y audio, un laboratorio, 20 preguntas, 10 tarjetas.')[L], 12.5, 700, MUTED)
    return svg(W, H, b, title)

def ch18_star(L):
    title = T('Answering interview questions with STAR', 'Respondendo a entrevistas com o método STAR', 'Responder en entrevistas con el método STAR')[L]
    W, H = 800, 300; b = text(W / 2, 28, title, 19, 700)
    st = [('blue', 'S', T('Situation', 'Situação', 'Situación'), T('where, when, who: set the scene in one or two sentences', 'onde, quando, quem: contexto em uma ou duas frases', 'dónde, cuándo, quién: el contexto en una o dos frases')),
          ('violet', 'T', T('Task', 'Tarefa', 'Tarea'), T('what you had to achieve or fix', 'o que você precisava conseguir ou resolver', 'qué tenías que conseguir o resolver')),
          ('amber', 'A', T('Action', 'Ação', 'Acción'), T('the steps you took (your method, not the team\'s)', 'os passos que você deu (seu método, não o da equipe)', 'los pasos que diste (tu método, no el del equipo)')),
          ('green', 'R', T('Result', 'Resultado', 'Resultado'), T('the outcome, with numbers if possible, and what you learned', 'o resultado, com números se possível, e o que aprendeu', 'el resultado, con cifras si puedes, y lo que aprendiste'))]
    for i, (col, letter, h, d) in enumerate(st):
        x = 20 + i * 192
        b += box(x, 56, 180, 196, col, 12)
        b += f"<circle cx='{x + 90}' cy='98' r='26' fill='{C[col][1]}'/>" + text(x + 90, 108, letter, 26, 800, '#fff')
        b += text(x + 90, 152, h[L], 15, 800, C[col][1]) + text(x + 90, 182, d[L], 12, 500, INK, wrapn=24)
    b += text(W / 2, 282, T('Prepare five STAR stories: a hard problem, an upset user, a mistake you fixed, teamwork, learning something fast.', 'Prepare cinco histórias STAR: um problema difícil, um usuário irritado, um erro que você corrigiu, trabalho em equipe, aprender algo rápido.', 'Prepara cinco historias STAR: un problema difícil, un usuario enfadado, un error que corregiste, trabajo en equipo, aprender algo rápido.')[L], 12, 700, MUTED, wrapn=118)
    return svg(W, H, b, title)

def ch18_pbq(L):
    title = T('Question types you will meet', 'Tipos de questão que você vai encontrar', 'Tipos de pregunta que encontrarás')[L]
    W, H = 800, 330; b = text(W / 2, 28, title, 19, 700)
    cards = [('blue', T('Single answer', 'Resposta única', 'Respuesta única'), T('choose the best option; watch for words like BEST, FIRST, MOST likely', 'escolha a melhor opção; atenção a MELHOR, PRIMEIRO, MAIS provável', 'elige la mejor opción; atención a MEJOR, PRIMERO, MÁS probable')),
             ('violet', T('Multiple response', 'Múltipla resposta', 'Respuesta múltiple'), T('"Choose two": all must be right to score', '"Escolha duas": todas precisam estar certas', '"Elige dos": todas deben ser correctas')),
             ('teal', T('Drag and drop', 'Arrastar e soltar', 'Arrastrar y soltar'), T('match ports, order steps, place devices', 'ligar portas, ordenar passos, posicionar aparelhos', 'relacionar puertos, ordenar pasos, colocar equipos')),
             ('amber', T('Performance-based (PBQ)', 'Baseadas em desempenho (PBQ)', 'Basadas en el desempeño (PBQ)'), T('simulations: configure a router, run commands, fix a setting', 'simulações: configurar roteador, rodar comandos, corrigir ajustes', 'simulaciones: configurar un router, ejecutar comandos, corregir ajustes'))]
    for i, (col, h, d) in enumerate(cards):
        x = 20 + i * 192
        b += box(x, 56, 180, 190, col, 12) + text(x + 90, 92, h[L], 14.5, 800, C[col][1], wrapn=18) + text(x + 90, 150, d[L], 12, 500, INK, wrapn=24)
    b += text(W / 2, 286, T('PBQs usually come first. Flag them, answer the quick questions, then come back with the time you saved.', 'As PBQs costumam vir primeiro. Marque-as, responda às rápidas e volte com o tempo que sobrou.', 'Las PBQ suelen ir primero. Márcalas, responde las rápidas y vuelve con el tiempo que te sobre.')[L], 12.5, 700, MUTED, wrapn=110)
    return svg(W, H, b, title)

FIGS.update({'ch18-domains': ch18_domains, 'ch18-path': ch18_path, 'ch18-plan': ch18_plan, 'ch18-star': ch18_star, 'ch18-pbq': ch18_pbq})

# Volume 2 figures live in their own file and share these helpers
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures_v2.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures_v3.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures_v4.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures_v5.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures_v6.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures_v7.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures_v1b.py'), encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures_hw.py'), encoding='utf-8').read())

if __name__ == '__main__':
    for L in ('en', 'pt', 'es'):
        os.makedirs(os.path.join(OUT, L), exist_ok=True)
        for k, f in FIGS.items():
            open(os.path.join(OUT, L, k + '.svg'), 'w').write(f(L))
    print(f'{len(FIGS)} figures × 3 languages → {OUT}')
