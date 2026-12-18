# TechQuest Library, Volume 4 (Cloud, Linux and Virtualization) figures.
# Executed inside tools/figures.py after figures_v3.py, so it shares T, box, text, arrow, svg, C, INK, MUTED, LINE, FIGS, _node, _line.


# ---------------------------------------------------------------- Chapter 1: the big picture
def v4_ch01_timeline(L):
    title = T('From one server per application to the cloud', 'De um servidor por aplicação até a nuvem', 'De un servidor por aplicación a la nube')[L]
    W, H = 920, 370; b = text(W / 2, 30, title, 19, 700)
    ev = [('1967', 'slate', T('IBM mainframes run\nvirtual machines', 'Mainframes IBM rodam\nmáquinas virtuais', 'Mainframes de IBM\nejecutan máquinas virtuales')),
          ('1991', 'green', T('Linus Torvalds\nreleases Linux', 'Linus Torvalds\nlança o Linux', 'Linus Torvalds\npublica Linux')),
          ('1999', 'blue', T('Virtualization\non x86 PCs', 'Virtualização\nem PCs x86', 'Virtualización\nen PC x86')),
          ('2006', 'amber', T('Rentable servers and\nstorage by the hour', 'Servidores e armazenamento\nalugados por hora', 'Servidores y almacenamiento\nde alquiler por horas')),
          ('2007', 'teal', T('KVM hypervisor\nbuilt into Linux', 'Hipervisor KVM\ndentro do Linux', 'Hipervisor KVM\ndentro de Linux')),
          ('2010', 'blue', T('Microsoft Azure\ngoes live', 'Microsoft Azure\nentra em operação', 'Microsoft Azure\nentra en servicio')),
          ('2013', 'violet', T('Docker makes\ncontainers easy', 'Docker facilita\nos contêineres', 'Docker facilita\nlos contenedores')),
          ('2015', 'rose', T('Kubernetes 1.0\norchestrates them', 'Kubernetes 1.0\norquestra todos', 'Kubernetes 1.0\nlos orquesta'))]
    y0 = 200; b += f"<line x1='40' y1='{y0}' x2='{W - 40}' y2='{y0}' stroke='{LINE}' stroke-width='4'/>"
    step = (W - 160) / (len(ev) - 1)
    for i, (yr, c, d) in enumerate(ev):
        x = 80 + i * step; up = i % 2 == 0; y = y0 - 130 if up else y0 + 34
        b += f"<circle cx='{x}' cy='{y0}' r='9' fill='{C[c][1]}'/>" + f"<line x1='{x}' y1='{y0 + (-9 if up else 9)}' x2='{x}' y2='{y + (96 if up else 0)}' stroke='{C[c][1]}' stroke-width='2'/>"
        b += box(x - 56, y, 112, 96, c, 10) + text(x, y + 26, yr, 16, 800, C[c][1]) + text(x, y + 50, d[L], 10, 700, INK)
    b += text(W / 2, 355, T('Each step shares hardware more efficiently and makes capacity easier to get.', 'Cada etapa compartilha o hardware com mais eficiência e torna a capacidade mais fácil de obter.', 'Cada paso comparte mejor el hardware y hace más fácil obtener capacidad.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch01_stack(L):
    title = T('Bare metal, virtual machines and containers', 'Bare metal, máquinas virtuais e contêineres', 'Bare metal, máquinas virtuales y contenedores')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    cols = [(30, T('Bare metal', 'Bare metal', 'Bare metal'), T('One OS, one main job', 'Um SO, uma função principal', 'Un SO, una función principal')),
            (330, T('Virtual machines', 'Máquinas virtuais', 'Máquinas virtuales'), T('Each VM has its own OS and kernel', 'Cada VM tem seu próprio SO e kernel', 'Cada VM tiene su propio SO y kernel')),
            (630, T('Containers', 'Contêineres', 'Contenedores'), T('Apps share the host kernel', 'Os apps compartilham o kernel do host', 'Las apps comparten el kernel del host'))]
    hw = T('Physical server: CPU, RAM, disks, network', 'Servidor físico: CPU, RAM, discos, rede', 'Servidor físico: CPU, RAM, discos, red')
    for x, n, d in cols:
        b += text(x + 130, 70, n[L], 15, 800, INK) + text(x + 130, 90, d[L], 11, 700, MUTED)
        b += box(x, 400, 260, 44, 'slate', 8) + text(x + 130, 427, hw[L], 10, 800, INK)
    # bare metal
    b += box(30, 344, 260, 48, 'green', 8) + text(160, 373, T('Operating system (Linux or Windows)', 'Sistema operacional (Linux ou Windows)', 'Sistema operativo (Linux o Windows)')[L], 11, 800, C['green'][1])
    b += box(30, 116, 260, 220, 'blue', 8) + text(160, 220, T('Application', 'Aplicação', 'Aplicación')[L], 14, 800, C['blue'][1]) + text(160, 244, T('(the server sits mostly idle)', '(o servidor fica quase sempre ocioso)', '(el servidor pasa casi todo el tiempo ocioso)')[L], 10, 700, MUTED, wrapn=30)
    # VMs
    b += box(330, 344, 260, 48, 'violet', 8) + text(460, 373, T('Hypervisor', 'Hipervisor', 'Hipervisor')[L], 13, 800, C['violet'][1])
    for i in range(3):
        x = 334 + i * 86
        b += box(x, 260, 80, 76, 'green', 6) + text(x + 40, 292, T('Guest OS', 'SO\nconvidado', 'SO\ninvitado')[L], 10, 800, C['green'][1]) 
        b += box(x, 116, 80, 136, 'blue', 6) + text(x + 40, 182, 'App ' + 'ABC'[i], 12, 800, C['blue'][1])
    # containers
    b += box(630, 344, 260, 48, 'green', 8) + text(760, 365, T('Host OS (Linux kernel)', 'SO do host (kernel Linux)', 'SO del host (kernel Linux)')[L], 11, 800, C['green'][1]) + text(760, 382, T('+ container runtime', '+ runtime de contêineres', '+ runtime de contenedores')[L], 10, 700, MUTED)
    for i in range(4):
        x = 634 + i * 64
        b += box(x, 260, 58, 76, 'amber', 6) + text(x + 29, 290, T('libs', 'bibl.', 'bibl.')[L], 10, 800, C['amber'][1]) + text(x + 29, 306, T('only', 'só', 'solo')[L], 9, 700, MUTED)
        b += box(x, 116, 58, 136, 'blue', 6) + text(x + 29, 182, 'App ' + 'ABCD'[i], 11, 800, C['blue'][1])
    b += text(W / 2, 462, T('In the cloud, all three often stack: containers run inside VMs, which run on the provider\'s hypervisor.', 'Na nuvem, os três costumam se empilhar: contêineres rodam dentro de VMs, que rodam no hipervisor do provedor.', 'En la nube, los tres suelen apilarse: los contenedores corren dentro de VM, que corren en el hipervisor del proveedor.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch01_nist(L):
    title = T('What makes something "cloud": five essential characteristics', 'O que torna algo "nuvem": cinco características essenciais', 'Qué hace que algo sea "nube": cinco características esenciales')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    it = [('blue', T('On-demand self-service', 'Autoatendimento sob demanda', 'Autoservicio bajo demanda'), T('You create a server yourself in minutes, with no ticket to the provider', 'Você cria um servidor sozinho em minutos, sem chamado ao provedor', 'Creas un servidor tú mismo en minutos, sin pedirlo al proveedor')),
          ('teal', T('Broad network access', 'Amplo acesso pela rede', 'Amplio acceso por la red'), T('Reach it over the network from laptops, phones, scripts and APIs', 'Acesso pela rede a partir de notebooks, celulares, scripts e APIs', 'Acceso por la red desde portátiles, móviles, scripts y API')),
          ('violet', T('Resource pooling', 'Pool de recursos', 'Agrupación de recursos'), T('Many customers share large pools of hardware, kept separate by software', 'Muitos clientes compartilham grandes pools de hardware, separados por software', 'Muchos clientes comparten grandes grupos de hardware, separados por software')),
          ('amber', T('Rapid elasticity', 'Elasticidade rápida', 'Elasticidad rápida'), T('Capacity grows and shrinks with demand, often automatically', 'A capacidade cresce e diminui com a demanda, muitas vezes automaticamente', 'La capacidad crece y se reduce con la demanda, a menudo sola')),
          ('green', T('Measured service', 'Serviço medido', 'Servicio medido'), T('Use is metered, so you pay for what you consume and can see it', 'O uso é medido: você paga pelo que consome e consegue ver isso', 'El uso se mide: pagas lo que consumes y puedes verlo'))]
    for i, (c, n, d) in enumerate(it):
        x = 30 + i * 176
        b += box(x, 70, 164, 250, c, 12) + f"<circle cx='{x + 82}' cy='112' r='24' fill='{C[c][1]}'/>" + text(x + 82, 120, str(i + 1), 20, 800, '#fff')
        b += text(x + 82, 166, n[L], 13, 800, C[c][1], wrapn=18) + text(x + 82, 222, d[L], 11, 700, INK, wrapn=22)
    b += text(W / 2, 352, T('Based on the NIST definition of cloud computing (SP 800-145). Remove any one and it is "just hosting".', 'Baseado na definição de computação em nuvem do NIST (SP 800-145). Sem qualquer uma delas, é "só hospedagem".', 'Basado en la definición de computación en la nube del NIST (SP 800-145). Sin cualquiera de ellas, es "solo hosting".')[L], 12, 700, MUTED)
    b += text(W / 2, 378, T('Service models: IaaS · PaaS · SaaS     Deployment models: public · private · hybrid · community (+ multi-cloud)', 'Modelos de serviço: IaaS · PaaS · SaaS     Modelos de implantação: pública · privada · híbrida · comunitária (+ multinuvem)', 'Modelos de servicio: IaaS · PaaS · SaaS     Modelos de implementación: pública · privada · híbrida · comunitaria (+ multinube)')[L], 11, 800, INK)
    return svg(W, H, b, title)


def v4_ch01_shared(L):
    title = T('Who manages what: the shared responsibility model', 'Quem gerencia o quê: o modelo de responsabilidade compartilhada', 'Quién gestiona qué: el modelo de responsabilidad compartida')[L]
    W, H = 900, 500; b = text(W / 2, 30, title, 19, 700)
    layers = [T('Data and access', 'Dados e acessos', 'Datos y accesos'), T('Application', 'Aplicação', 'Aplicación'), T('Runtime and middleware', 'Runtime e middleware', 'Runtime y middleware'),
              T('Operating system', 'Sistema operacional', 'Sistema operativo'), T('Virtualization', 'Virtualização', 'Virtualización'), T('Servers and storage', 'Servidores e armazenamento', 'Servidores y almacenamiento'),
              T('Network', 'Rede', 'Red'), T('Datacenter and power', 'Datacenter e energia', 'Centro de datos y energía')]
    cols = [(T('On-premises', 'Local (on-premises)', 'Local (on-premises)'), 8), ('IaaS', 4), ('PaaS', 2), ('SaaS', 1)]
    x0, cw, y0, rh = 200, 170, 60, 44
    for j, (n, k) in enumerate(cols):
        b += text(x0 + j * cw + cw / 2, y0 + 10, n if isinstance(n, str) else n[L], 14, 800, INK)
    for i, ly in enumerate(layers):
        y = y0 + 26 + i * rh
        b += text(188, y + 27, ly[L], 11, 800, INK, anchor='end')
        for j, (n, k) in enumerate(cols):
            you = i < k
            c = 'blue' if you else 'slate'
            b += f"<rect x='{x0 + j * cw + 4}' y='{y + 3}' width='{cw - 8}' height='{rh - 6}' rx='6' fill='{C[c][0]}' stroke='{C[c][1]}' stroke-opacity='0.5'/>"
            b += text(x0 + j * cw + cw / 2, y + 27, (T('You', 'Você', 'Tú') if you else T('Provider', 'Provedor', 'Proveedor'))[L], 11, 800, C[c][1])
    b += text(W / 2, 470, T('Data, identities and access are always yours, in every model. The provider never takes those off your hands.', 'Dados, identidades e acessos são sempre seus, em qualquer modelo. O provedor nunca assume isso por você.', 'Los datos, las identidades y los accesos son siempre tuyos, en cualquier modelo. El proveedor nunca se hace cargo de eso.')[L], 12, 800, C['rose'][1])
    b += text(W / 2, 490, T('Simplified: exact splits vary by service; always read the provider\'s documentation.', 'Simplificado: a divisão exata varia por serviço; leia sempre a documentação do provedor.', 'Simplificado: el reparto exacto varía según el servicio; lee siempre la documentación del proveedor.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch01_exams(L):
    title = T('Three exams, one volume', 'Três provas, um volume', 'Tres exámenes, un volumen')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    ex = [('blue', 'Microsoft AZ-900', T('Azure Fundamentals', 'Azure Fundamentals', 'Azure Fundamentals'), T('Concepts, few commands', 'Conceitos, poucos comandos', 'Conceptos, pocos comandos'),
           [T('Cloud concepts 25–30%', 'Conceitos de nuvem 25–30%', 'Conceptos de nube 25–30%'), T('Azure architecture and services 35–40%', 'Arquitetura e serviços do Azure 35–40%', 'Arquitectura y servicios de Azure 35–40%'), T('Management and governance 30–35%', 'Gerenciamento e governança 30–35%', 'Administración y gobernanza 30–35%')], T('Chapters 1, 4, 12–15', 'Capítulos 1, 4, 12–15', 'Capítulos 1, 4, 12–15')),
          ('teal', 'CompTIA Linux+ XK0-006', T('Hands-on Linux', 'Linux na prática', 'Linux práctico'), T('Up to 90 questions · 90 min · 720', 'Até 90 questões · 90 min · 720', 'Hasta 90 preguntas · 90 min · 720'),
           [T('System management 23%', 'Gerenciamento do sistema 23%', 'Administración del sistema 23%'), T('Services and users 20%', 'Serviços e usuários 20%', 'Servicios y usuarios 20%'), T('Security 18%', 'Segurança 18%', 'Seguridad 18%'), T('Automation and scripting 17%', 'Automação e scripts 17%', 'Automatización y scripts 17%'), T('Troubleshooting 22%', 'Solução de problemas 22%', 'Solución de problemas 22%')], T('Chapters 2, 3, 5–11, 18, 19', 'Capítulos 2, 3, 5–11, 18, 19', 'Capítulos 2, 3, 5–11, 18, 19')),
          ('violet', 'CompTIA Cloud+ CV0-004', T('Vendor-neutral cloud', 'Nuvem neutra (multifornecedor)', 'Nube neutral (multiproveedor)'), T('Up to 90 questions · 90 min · 750', 'Até 90 questões · 90 min · 750', 'Hasta 90 preguntas · 90 min · 750'),
           [T('Architecture 23%', 'Arquitetura 23%', 'Arquitectura 23%'), T('Deployment 19%', 'Implantação 19%', 'Implementación 19%'), T('Operations 17%', 'Operações 17%', 'Operaciones 17%'), T('Security 19%', 'Segurança 19%', 'Seguridad 19%'), T('DevOps fundamentals 10%', 'Fundamentos de DevOps 10%', 'Fundamentos de DevOps 10%'), T('Troubleshooting 12%', 'Solução de problemas 12%', 'Solución de problemas 12%')], T('Chapters 1–4, 12, 13, 16–19', 'Capítulos 1–4, 12, 13, 16–19', 'Capítulos 1–4, 12, 13, 16–19'))]
    for i, (c, n, s, f, doms, ch) in enumerate(ex):
        x = 30 + i * 296
        b += box(x, 60, 276, 370, c, 12) + text(x + 138, 90, n, 14, 800, C[c][1]) + text(x + 138, 110, s[L], 12, 700, INK) + text(x + 138, 130, f[L], 10, 700, MUTED)
        for k, d in enumerate(doms):
            b += box(x + 14, 148 + k * 38, 248, 30, 'slate', 6) + text(x + 138, 168 + k * 38, d[L], 10, 800, INK)
        b += text(x + 138, 410, ch[L], 11, 800, C[c][1])
        if i == 0:
            for k, d in enumerate([T('Pass mark 700 (scale 1–1000)', 'Nota mínima 700 (escala 1–1000)', 'Nota mínima 700 (escala 1–1000)'), T('Skills measured: 20 July 2026', 'Habilidades medidas: 20 jul. 2026', 'Habilidades medidas: 20 jul. 2026'), T('Free practice test on Microsoft Learn', 'Simulado grátis no Microsoft Learn', 'Simulacro gratis en Microsoft Learn')]):
                b += text(x + 138, 290 + k * 26, d[L], 11, 700, MUTED)
    b += text(W / 2, 455, T('Suggested order: AZ-900 → Linux+ → Cloud+. Chapter 20 has a study plan for each.', 'Ordem sugerida: AZ-900 → Linux+ → Cloud+. O Capítulo 20 traz um plano de estudo para cada uma.', 'Orden sugerido: AZ-900 → Linux+ → Cloud+. El capítulo 20 trae un plan de estudio para cada uno.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v4-ch01-timeline': v4_ch01_timeline, 'v4-ch01-stack': v4_ch01_stack, 'v4-ch01-nist': v4_ch01_nist, 'v4-ch01-shared': v4_ch01_shared, 'v4-ch01-exams': v4_ch01_exams})
