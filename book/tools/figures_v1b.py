# Volume 1, Chapter 19: Operating Systems Through History (timelines and family tree)
def _tl_axis(x0, x1, y, y0yr, y1yr, step, sub=None):
    b = f"<line x1='{x0}' y1='{y}' x2='{x1}' y2='{y}' stroke='{LINE}' stroke-width='2'/>"
    X = lambda yr: x0 + (yr - y0yr) / (y1yr - y0yr) * (x1 - x0)
    yr = y0yr
    while yr <= y1yr:
        b += f"<line x1='{X(yr):.1f}' y1='{y - 5}' x2='{X(yr):.1f}' y2='{y + 5}' stroke='{MUTED}'/>" + text(X(yr), y + 20, str(yr), 11, 700, MUTED)
        yr += step
    return b, X


def _pin(X, yr, y, lab, col, up=True, dy=0, wr=None, size=10.5):
    x = X(yr); yy = y - 14 - dy if up else y + 50 + dy
    b = f"<line x1='{x:.1f}' y1='{y}' x2='{x:.1f}' y2='{yy + (8 if up else -10)}' stroke='{C[col][1]}' stroke-width='1.4'/>"
    b += f"<circle cx='{x:.1f}' cy='{y}' r='4.5' fill='{C[col][1]}'/>"
    b += text(x, yy, lab, size, 800, C[col][1], wrapn=wr)
    return b


def ch19_family(L):
    title = T('The operating system family tree', 'A árvore genealógica dos sistemas operacionais', 'El árbol genealógico de los sistemas operativos')[L]
    W, H = 960, 540; b = text(W / 2, 30, title, 19, 700)
    nodes = {
        'multics': (90, 80, 'slate', 'Multics (1969)'), 'unix': (90, 160, 'violet', 'Unix (1969)'),
        'bsd': (250, 220, 'violet', 'BSD (1978)'), 'sysv': (90, 260, 'violet', 'System V (1983)'),
        'solaris': (90, 350, 'violet', 'Solaris · AIX · HP-UX'), 'next': (250, 310, 'violet', 'NeXTSTEP (1989)'),
        'freebsd': (420, 220, 'violet', 'FreeBSD · OpenBSD'), 'macos': (250, 400, 'blue', 'Mac OS X → macOS (2001)'),
        'ios': (250, 480, 'blue', 'iOS · iPadOS · watchOS · tvOS · visionOS'),
        'gnu': (600, 80, 'green', 'GNU tools (1983)'), 'linux': (600, 160, 'green', 'Linux kernel (1991)'),
        'distros': (560, 250, 'green', 'Debian · Red Hat · Ubuntu'),
        'android': (735, 250, 'teal', 'Android (2008)'), 'chrome': (880, 250, 'teal', 'ChromeOS (2011)'), 'alu': (810, 340, 'teal', 'Aluminium OS'),
        'cpm': (440, 330, 'amber', 'CP/M (1974)'), 'dos': (440, 400, 'amber', 'MS-DOS (1981)'), 'w9x': (440, 470, 'amber', 'Windows 1.0 → Me'),
        'nt': (620, 400, 'amber', 'Windows NT (1993)'), 'w11': (620, 480, 'amber', 'XP → 7 → 10 → 11'),
    }
    edges = [('multics', 'unix'), ('unix', 'bsd'), ('unix', 'sysv'), ('sysv', 'solaris'), ('bsd', 'next'), ('bsd', 'freebsd'), ('next', 'macos'), ('macos', 'ios'), ('gnu', 'linux'), ('linux', 'distros'), ('linux', 'android'), ('android', 'alu'), ('chrome', 'alu'), ('linux', 'chrome'), ('cpm', 'dos'), ('dos', 'w9x'), ('nt', 'w11'), ('w9x', 'w11')]
    for a, c in edges:
        xa, ya = nodes[a][0], nodes[a][1]; xc, yc = nodes[c][0], nodes[c][1]
        b += f"<line x1='{xa}' y1='{ya + 14}' x2='{xc}' y2='{yc - 14}' stroke='{LINE}' stroke-width='2'/>"
    for k, (x, y, col, lab) in nodes.items():
        s = lab if isinstance(lab, str) else lab[L]; w = max(120, min(250, len(s) * 6.6 + 20))
        b += box(x - w / 2, y - 14, w, 28, col, 8) + text(x, y + 4, s, 11, 800, C[col][1])
    b += text(170, 525, T('Unix and Unix-like', 'Unix e similares', 'Unix y similares')[L], 12, 800, C['violet'][1]) + text(600, 525, T('Linux family', 'Família Linux', 'Familia Linux')[L], 12, 800, C['green'][1])
    b += text(470, 300, T('DOS and Windows', 'DOS e Windows', 'DOS y Windows')[L], 12, 800, C['amber'][1])
    return svg(W, H, b, title)


def ch19_windows(L):
    title = T('Windows from 1.0 to today', 'O Windows da versão 1.0 até hoje', 'Windows de la versión 1.0 a hoy')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    ax, X = _tl_axis(50, 880, 230, 1985, 2030, 5); b += ax
    b += text(60, 72, T('Desktop and laptop', 'Desktop e notebook', 'Escritorio y portátil')[L], 12.5, 800, INK, anchor='start') + text(60, 330, T('Server', 'Servidor', 'Servidor')[L], 12.5, 800, INK, anchor='start')
    cl = [(1985, '1.0', 0), (1987, '2.0', 30), (1990, '3.0', 0), (1992, '3.1', 30), (1995, '95', 0), (1998, '98', 30), (2000, 'Me', 60), (2001, 'XP', 0), (2007, 'Vista', 30), (2009, '7', 0), (2012, '8', 30), (2013, '8.1', 60), (2015, '10', 0), (2021, '11', 30), (2026, '11 26H2', 0)]
    for yr, lab, dy in cl:
        b += _pin(X, yr, 230, lab, 'blue', True, dy)
    sv = [(1993, 'NT 3.1', 0), (1996, 'NT 4.0', 30), (2000, '2000', 0), (2003, '2003', 30), (2008, '2008', 0), (2012, '2012', 30), (2016, '2016', 0), (2018, '2019', 30), (2021, '2022', 0), (2024, '2025', 30)]
    for yr, lab, dy in sv:
        b += _pin(X, yr, 230, lab, 'slate', False, dy)
    b += text(W / 2, 450, T('The NT line (1993) replaced the DOS-based line with Windows XP (2001). Windows 10 support ended on 14 October 2025.', 'A linha NT (1993) substituiu a linha baseada no DOS com o Windows XP (2001). O suporte ao Windows 10 terminou em 14 de outubro de 2025.', 'La línea NT (1993) sustituyó a la línea basada en DOS con Windows XP (2001). El soporte de Windows 10 terminó el 14 de octubre de 2025.')[L], 11, 700, MUTED, wrapn=120)
    return svg(W, H, b, title)


def ch19_apple(L):
    title = T('Apple operating systems from 1984 to today', 'Os sistemas da Apple de 1984 até hoje', 'Los sistemas de Apple de 1984 a hoy')[L]
    W, H = 920, 500; b = text(W / 2, 30, title, 19, 700)
    ax, X = _tl_axis(50, 880, 220, 1984, 2028, 4); b += ax
    b += text(60, 66, 'Mac', 12.5, 800, INK, anchor='start') + text(60, 300, 'iPhone · iPad · Watch · TV · Vision', 12.5, 800, INK, anchor='start')
    mac = [(1984, 'System 1', 0), (1991, 'System 7', 30), (1997, 'Mac OS 8', 0), (1999, 'Mac OS 9', 30), (2001, 'Mac OS X 10.0', 60), (2007, '10.5', 0), (2013, 'OS X Mavericks', 30), (2016, 'macOS Sierra', 0), (2020, 'Big Sur (11)', 30), (2025, 'Tahoe (26)', 0), (2026, 'Golden Gate (27)', 60)]
    for yr, lab, dy in mac:
        b += _pin(X, yr, 220, lab, 'blue', True, dy)
    mob = [(2007, 'iPhone OS 1', 0), (2010, 'iOS 4', 30), (2015, 'watchOS · tvOS', 0), (2019, 'iPadOS 13', 30), (2024, 'visionOS', 0), (2026, 'iOS 27', 60)]
    for yr, lab, dy in mob:
        b += _pin(X, yr, 220, lab, 'teal', False, dy)
    cpu = [(1984, 1994, '68k'), (1994, 2006, 'PowerPC'), (2006, 2020, 'Intel'), (2020, 2028, 'Apple silicon')]
    for a, c, lab in cpu:
        b += f"<rect x='{X(a):.1f}' y='420' width='{X(c) - X(a) - 2:.1f}' height='26' rx='6' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text((X(a) + X(c)) / 2, 438, lab, 11, 800, C['amber'][1])
    b += text(W / 2, 474, T('Mac processors: each move came with software that ran old apps (a 68k emulator, then Rosetta and Rosetta 2). macOS 27 runs only on Apple silicon.', 'Processadores do Mac: cada mudança veio com um software que rodava os apps antigos (um emulador 68k, depois Rosetta e Rosetta 2). O macOS 27 roda só em Apple silicon.', 'Procesadores del Mac: cada cambio trajo software que ejecutaba las apps antiguas (un emulador 68k, luego Rosetta y Rosetta 2). macOS 27 solo funciona en Apple silicon.')[L], 11, 700, MUTED, wrapn=120)
    return svg(W, H, b, title)


def ch19_linux(L):
    title = T('Linux: from a hobby project to everywhere', 'Linux: de um projeto pessoal para todo lugar', 'Linux: de un proyecto personal a todas partes')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    ax, X = _tl_axis(50, 880, 220, 1982, 2028, 4); b += ax
    b += text(60, 66, T('Kernel', 'Kernel', 'Kernel')[L], 12.5, 800, INK, anchor='start') + text(60, 300, T('Distributions and products', 'Distribuições e produtos', 'Distribuciones y productos')[L], 12.5, 800, INK, anchor='start')
    k = [(1983, 'GNU', 0), (1991, 'Linux 0.01', 30), (1994, '1.0', 0), (2003, '2.6', 30), (2011, '3.0', 0), (2015, '4.0', 30), (2019, '5.0', 0), (2022, '6.0', 30), (2026, '7.0 → 7.4', 0)]
    for yr, lab, dy in k:
        b += _pin(X, yr, 220, lab, 'green', True, dy)
    d = [(1993, 'Slackware · Debian', 0), (1994, 'Red Hat · SUSE', 30), (2003, 'Fedora · RHEL', 60), (2004, 'Ubuntu', 0), (2008, 'Android', 30), (2011, 'ChromeOS', 60), (2021, 'Rocky · AlmaLinux', 0), (2026, 'Ubuntu 26.04 LTS', 30)]
    for yr, lab, dy in d:
        b += _pin(X, yr, 220, lab, 'teal', False, dy)
    b += text(W / 2, 450, T('Linux runs most cloud servers, every one of the world’s 500 fastest supercomputers and, inside Android, most phones.', 'O Linux roda a maioria dos servidores de nuvem, todos os 500 supercomputadores mais rápidos do mundo e, dentro do Android, a maioria dos celulares.', 'Linux ejecuta la mayoría de los servidores en la nube, los 500 superordenadores más rápidos del mundo y, dentro de Android, la mayoría de los teléfonos.')[L], 11, 700, MUTED, wrapn=120)
    return svg(W, H, b, title)


def ch19_mobile(L):
    title = T('Mobile operating systems: winners and lost platforms', 'Sistemas móveis: vencedores e plataformas extintas', 'Sistemas móviles: ganadores y plataformas desaparecidas')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    x0, x1, y0yr, y1yr = 190, 890, 1996, 2028
    X = lambda yr: x0 + (yr - y0yr) / (y1yr - y0yr) * (x1 - x0)
    for yr in range(1996, 2029, 4):
        b += f"<line x1='{X(yr):.1f}' y1='60' x2='{X(yr):.1f}' y2='380' stroke='{LINE}' stroke-dasharray='3 5'/>" + text(X(yr), 400, str(yr), 11, 700, MUTED)
    rows = [('Palm OS', 1996, 2009, 'slate', ''), ('BlackBerry OS', 1999, 2022, 'slate', ''), ('Symbian', 2000, 2013, 'slate', ''), ('Windows Mobile / Phone', 2000, 2020, 'slate', ''),
            ('iOS (iPhone OS)', 2007, 2028, 'blue', T('today', 'hoje', 'hoy')), ('Android', 2008, 2028, 'green', T('today', 'hoje', 'hoy')), ('HarmonyOS', 2019, 2028, 'rose', T('today, mainly in China', 'hoje, sobretudo na China', 'hoy, sobre todo en China'))]
    for i, (n, a, c, col, note) in enumerate(rows):
        y = 70 + i * 44
        b += text(180, y + 18, n, 12, 800, INK, anchor='end') + f"<rect x='{X(a):.1f}' y='{y}' width='{X(c) - X(a):.1f}' height='26' rx='8' fill='{C[col][0]}' stroke='{C[col][1]}'/>"
        b += text(X(a) + 8, y + 18, f"{a}–{c if c < 2028 else ''}", 10.5, 800, C[col][1], anchor='start')
        if note: b += text(X(c) - 8, y + 18, note[L], 10.5, 800, C[col][1], anchor='end')
    b += text(W / 2, 428, T('Grey bars: platforms that ended. Today almost every smartphone runs iOS or Android.', 'Barras cinza: plataformas que acabaram. Hoje quase todo smartphone roda iOS ou Android.', 'Barras grises: plataformas que terminaron. Hoy casi todos los smartphones usan iOS o Android.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'ch19-family': ch19_family, 'ch19-windows': ch19_windows, 'ch19-apple': ch19_apple, 'ch19-linux': ch19_linux, 'ch19-mobile': ch19_mobile})
