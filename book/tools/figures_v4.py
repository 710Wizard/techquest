# TechQuest Library, Volume 4 (Cloud, Linux and Virtualization) figures.
# Executed inside tools/figures.py after figures_v3.py, so it shares T, box, text, arrow, svg, C, INK, MUTED, LINE, FIGS, _node, _line.


# ---------------------------------------------------------------- Chapter 1: the big picture
def v4_ch01_timeline(L):
    title = T('From one server per application to the cloud', 'De um servidor por aplicação até a nuvem', 'De un servidor por aplicación a la nube')[L]
    W, H = 920, 370; b = text(W / 2, 30, title, 19, 700)
    ev = [('1967', 'slate', T('IBM mainframes run\nvirtual machines', 'Mainframes IBM rodam\nmáquinas virtuais', 'Mainframes de IBM\nejecutan máquinas\nvirtuales')),
          ('1991', 'green', T('Linus Torvalds\nreleases Linux', 'Linus Torvalds\nlança o Linux', 'Linus Torvalds\npublica Linux')),
          ('1999', 'blue', T('Virtualization\non x86 PCs', 'Virtualização\nem PCs x86', 'Virtualización\nen PC x86')),
          ('2006', 'amber', T('Rentable servers\nand storage\nby the hour', 'Servidores e\narmazenamento\nalugados por hora', 'Servidores y\nalmacenamiento de\nalquiler por horas')),
          ('2007', 'teal', T('KVM hypervisor\nbuilt into Linux', 'Hipervisor KVM\ndentro do Linux', 'Hipervisor KVM\ndentro de Linux')),
          ('2010', 'blue', T('Microsoft Azure\ngoes live', 'Microsoft Azure\nentra em operação', 'Microsoft Azure\nentra en servicio')),
          ('2013', 'violet', T('Docker makes\ncontainers easy', 'Docker facilita\nos contêineres', 'Docker facilita\nlos contenedores')),
          ('2015', 'rose', T('Kubernetes 1.0\norchestrates them', 'Kubernetes 1.0\norquestra todos', 'Kubernetes 1.0\nlos orquesta'))]
    y0 = 200; b += f"<line x1='40' y1='{y0}' x2='{W - 40}' y2='{y0}' stroke='{LINE}' stroke-width='4'/>"
    step = (W - 160) / (len(ev) - 1)
    for i, (yr, c, d) in enumerate(ev):
        x = 80 + i * step; up = i % 2 == 0; y = y0 - 130 if up else y0 + 34
        b += f"<circle cx='{x}' cy='{y0}' r='9' fill='{C[c][1]}'/>" + f"<line x1='{x}' y1='{y0 + (-9 if up else 9)}' x2='{x}' y2='{y + (96 if up else 0)}' stroke='{C[c][1]}' stroke-width='2'/>"
        b += box(x - 56, y, 112, 96, c, 10) + text(x, y + 26, yr, 16, 800, C[c][1]) + text(x, y + (46 if d[L].count('\n') > 1 else 50), d[L], 10, 700, INK)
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


# ---------------------------------------------------------------- Chapter 2: virtualization
def v4_ch02_types(L):
    title = T('Type 1 and type 2 hypervisors', 'Hipervisores tipo 1 e tipo 2', 'Hipervisores de tipo 1 y de tipo 2')[L]
    W, H = 900, 450; b = text(W / 2, 30, title, 19, 700)
    hw = T('Physical hardware', 'Hardware físico', 'Hardware físico')
    for x, n, d, ex in [(30, T('Type 1: bare metal', 'Tipo 1: bare metal', 'Tipo 1: bare metal'), T('Runs directly on the hardware', 'Roda direto no hardware', 'Se ejecuta directamente sobre el hardware'), 'KVM · Hyper-V · ESXi · Xen · Proxmox VE'),
                        (470, T('Type 2: hosted', 'Tipo 2: hospedado', 'Tipo 2: alojado'), T('Runs as an app on a normal OS', 'Roda como app num SO comum', 'Se ejecuta como app en un SO normal'), 'VirtualBox · VMware Workstation · UTM · Parallels')]:
        b += text(x + 200, 66, n[L], 16, 800, INK) + text(x + 200, 86, d[L], 11, 700, MUTED)
        b += box(x, 360, 400, 40, 'slate', 8) + text(x + 200, 385, hw[L], 12, 800, INK)
        b += text(x + 200, 425, ex, 11, 800, C['violet'][1])
    b += box(30, 306, 400, 46, 'violet', 8) + text(230, 334, T('Hypervisor', 'Hipervisor', 'Hipervisor')[L], 14, 800, C['violet'][1])
    for i in range(3):
        x = 34 + i * 132
        b += box(x, 110, 128, 188, 'blue', 8) + text(x + 64, 150, 'VM ' + str(i + 1), 13, 800, C['blue'][1]) + box(x + 8, 236, 112, 52, 'green', 6) + text(x + 64, 266, T('Guest OS', 'SO convidado', 'SO invitado')[L], 10, 800, C['green'][1])
    b += box(470, 306, 400, 46, 'green', 8) + text(670, 334, T('Host OS (Windows, macOS, Linux)', 'SO host (Windows, macOS, Linux)', 'SO anfitrión (Windows, macOS, Linux)')[L], 12, 800, C['green'][1])
    b += box(470, 250, 240, 48, 'violet', 8) + text(590, 279, T('Hypervisor app', 'App hipervisor', 'App hipervisor')[L], 12, 800, C['violet'][1])
    b += box(716, 110, 154, 188, 'amber', 8) + text(793, 200, T('Browser, email,\nother apps', 'Navegador, e-mail,\noutros apps', 'Navegador, correo,\notras apps')[L], 11, 800, C['amber'][1])
    for i in range(2):
        x = 474 + i * 118
        b += box(x, 110, 114, 132, 'blue', 8) + text(x + 57, 140, 'VM ' + str(i + 1), 12, 800, C['blue'][1]) + box(x + 7, 186, 100, 46, 'green', 6) + text(x + 57, 213, T('Guest OS', 'SO convidado', 'SO invitado')[L], 10, 800, C['green'][1])
    b += text(230, 446, T('Datacenters and clouds: fast, secure, efficient', 'Datacenters e nuvens: rápido, seguro, eficiente', 'Centros de datos y nubes: rápido, seguro, eficiente')[L], 10, 700, MUTED) + text(670, 446, T('Labs and desktops: easy, but an extra layer', 'Laboratórios e desktops: fácil, mas uma camada a mais', 'Laboratorios y escritorios: fácil, pero una capa más')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch02_assist(L):
    title = T('Hardware that makes virtualization fast', 'O hardware que torna a virtualização rápida', 'El hardware que hace rápida la virtualización')[L]
    W, H = 900, 400; b = text(W / 2, 30, title, 19, 700)
    it = [('blue', T('CPU', 'CPU', 'CPU'), 'Intel VT-x · AMD-V', T('Guest code runs directly on the processor; the CPU traps only sensitive instructions to the hypervisor.', 'O código do convidado roda direto no processador; a CPU só desvia para o hipervisor as instruções sensíveis.', 'El código del invitado corre directamente en el procesador; la CPU solo desvía al hipervisor las instrucciones sensibles.')),
          ('teal', T('Memory', 'Memória', 'Memoria'), 'SLAT: Intel EPT · AMD RVI/NPT', T('The CPU translates guest memory addresses to real ones in hardware, instead of the hypervisor doing it in software.', 'A CPU traduz em hardware os endereços de memória do convidado para os reais, em vez de o hipervisor fazer isso em software.', 'La CPU traduce en hardware las direcciones de memoria del invitado a las reales, en lugar de hacerlo el hipervisor por software.')),
          ('violet', T('Devices', 'Dispositivos', 'Dispositivos'), 'IOMMU: Intel VT-d · AMD-Vi', T('Lets a VM use a real device (passthrough) safely, limiting it to that VM\'s memory.', 'Permite que uma VM use um dispositivo real (passthrough) com segurança, limitando-o à memória dessa VM.', 'Permite que una VM use un dispositivo real (passthrough) con seguridad, limitándolo a la memoria de esa VM.')),
          ('amber', T('Network cards', 'Placas de rede', 'Tarjetas de red'), 'SR-IOV', T('One physical card appears as many virtual functions, each handed straight to a VM.', 'Uma placa física aparece como várias funções virtuais, cada uma entregue direto a uma VM.', 'Una tarjeta física aparece como varias funciones virtuales, cada una entregada directamente a una VM.'))]
    for i, (c, n, tech, d) in enumerate(it):
        x = 30 + i * 214
        b += box(x, 64, 200, 270, c, 12) + text(x + 100, 98, n[L], 16, 800, C[c][1]) + text(x + 100, 124, tech, 10, 800, INK, wrapn=26)
        b += text(x + 100, 176, d[L], 11, 700, INK, wrapn=26)
    b += text(W / 2, 366, T('Check: lscpu (Linux), Task Manager > CPU (Windows). Turn it on in the firmware if it shows as disabled.', 'Confira: lscpu (Linux), Gerenciador de Tarefas > CPU (Windows). Ative no firmware se aparecer desativado.', 'Comprueba: lscpu (Linux), Administrador de tareas > CPU (Windows). Actívalo en el firmware si aparece desactivado.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch02_disks(L):
    title = T('Virtual disks: thin, thick and snapshot chains', 'Discos virtuais: finos, grossos e cadeias de snapshots', 'Discos virtuales: finos, gruesos y cadenas de instantáneas')[L]
    W, H = 900, 430; b = text(W / 2, 30, title, 19, 700)
    b += text(220, 66, T('100 GB virtual disk with 30 GB of data', 'Disco virtual de 100 GB com 30 GB de dados', 'Disco virtual de 100 GB con 30 GB de datos')[L], 12, 800, INK)
    for y, n, used, d in [(84, T('Thin (dynamic)', 'Fino (dinâmico)', 'Fino (dinámico)'), 30, T('Uses 30 GB now and grows as data is written. Saves space; watch for overcommit.', 'Usa 30 GB agora e cresce conforme os dados são gravados. Economiza espaço; cuidado com o excesso de alocação.', 'Usa 30 GB ahora y crece a medida que se escriben datos. Ahorra espacio; vigila la sobreasignación.')),
                          (184, T('Thick (fixed)', 'Grosso (fixo)', 'Grueso (fijo)'), 100, T('Reserves all 100 GB at once. Predictable performance; no risk of running out later.', 'Reserva os 100 GB de uma vez. Desempenho previsível; sem risco de faltar espaço depois.', 'Reserva los 100 GB de una vez. Rendimiento predecible; sin riesgo de quedarse sin espacio después.'))]:
        b += text(40, y + 16, n[L], 13, 800, C['blue'][1], anchor='start')
        b += f"<rect x='40' y='{y + 26}' width='360' height='26' rx='6' fill='#fff' stroke='{LINE}'/>" + f"<rect x='40' y='{y + 26}' width='{360 * used / 100}' height='26' rx='6' fill='{C['blue'][1]}' fill-opacity='0.8'/>"
        b += text(40, y + 74, d[L], 10, 700, MUTED, anchor='start', wrapn=62)
    b += text(670, 66, T('Snapshot chain', 'Cadeia de snapshots', 'Cadena de instantáneas')[L], 12, 800, INK)
    ch = [('slate', T('Base disk (read-only after snapshot)', 'Disco base (só leitura após o snapshot)', 'Disco base (solo lectura tras la instantánea)')), ('amber', T('Snapshot 1: changes since Monday', 'Snapshot 1: mudanças desde segunda', 'Instantánea 1: cambios desde el lunes')), ('rose', T('Snapshot 2: changes since the update', 'Snapshot 2: mudanças desde a atualização', 'Instantánea 2: cambios desde la actualización')), ('green', T('Running VM writes here', 'A VM em execução grava aqui', 'La VM en ejecución escribe aquí'))]
    for i, (c, d) in enumerate(ch):
        y = 84 + i * 52
        b += box(480, y, 380, 40, c, 8) + text(670, y + 25, d[L], 11, 800, C[c][1])
        if i: b += arrow(670, y, 670, y - 10)
    b += box(30, 300, 840, 100, 'rose', 12) + text(450, 330, T('A snapshot is not a backup', 'Snapshot não é backup', 'Una instantánea no es una copia de seguridad')[L], 15, 800, C['rose'][1])
    b += text(450, 356, T('It lives on the same storage and depends on the base disk: lose that storage and you lose both. Long chains slow the VM down.', 'Ele fica no mesmo armazenamento e depende do disco base: perca esse armazenamento e você perde os dois. Cadeias longas deixam a VM lenta.', 'Vive en el mismo almacenamiento y depende del disco base: si pierdes ese almacenamiento, pierdes ambos. Las cadenas largas ralentizan la VM.')[L], 11, 700, INK, wrapn=110)
    b += text(450, 386, T('Use snapshots for hours or days around a change; use real backups, stored elsewhere, for recovery.', 'Use snapshots por horas ou dias em torno de uma mudança; use backups de verdade, guardados em outro lugar, para recuperação.', 'Usa instantáneas durante horas o días alrededor de un cambio; usa copias de seguridad reales, guardadas en otro lugar, para recuperar.')[L], 11, 700, INK, wrapn=110)
    return svg(W, H, b, title)


def v4_ch02_network(L):
    title = T('Virtual network modes', 'Modos de rede virtual', 'Modos de red virtual')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    modes = [('blue', 'NAT', T('VMs share the host\'s address to reach out. Outside devices cannot start connections in. Default in most desktop hypervisors.', 'As VMs compartilham o endereço do host para sair. Dispositivos de fora não iniciam conexões para dentro. Padrão na maioria dos hipervisores de desktop.', 'Las VM comparten la dirección del host para salir. Los equipos de fuera no pueden iniciar conexiones hacia dentro. Predeterminado en la mayoría de hipervisores de escritorio.'), '192.168.122.0/24 → host'),
             ('teal', T('Bridged / external', 'Bridge / externa', 'Puente / externa'), T('VMs join the physical network as if plugged into the same switch, with their own addresses from the LAN.', 'As VMs entram na rede física como se estivessem ligadas no mesmo switch, com endereços próprios da LAN.', 'Las VM se unen a la red física como si estuvieran conectadas al mismo switch, con sus propias direcciones de la LAN.'), 'LAN 198.51.100.0/24'),
             ('violet', T('Host-only / internal', 'Somente host / interna', 'Solo host / interna'), T('VMs and the host talk to each other; no way out to the physical network.', 'As VMs e o host conversam entre si; sem saída para a rede física.', 'Las VM y el host se comunican entre sí; sin salida a la red física.'), T('lab network', 'rede de laboratório', 'red de laboratorio')),
             ('amber', T('Private / isolated', 'Privada / isolada', 'Privada / aislada'), T('Only VMs on the same virtual switch can talk. Even the host is left out.', 'Só as VMs no mesmo switch virtual conversam. Nem o host participa.', 'Solo las VM del mismo switch virtual se comunican. Ni siquiera el host participa.'), T('malware or test lab', 'laboratório de malware ou testes', 'laboratorio de malware o pruebas'))]
    for i, (c, n, d, ex) in enumerate(modes):
        x = 30 + i * 220
        b += box(x, 60, 206, 380, c, 12) + text(x + 103, 90, n if isinstance(n, str) else n[L], 15, 800, C[c][1])
        reach_lan = i < 2; reach_host = i < 3
        b += box(x + 20, 110, 166, 40, 'slate', 8) + text(x + 103, 135, T('Physical LAN / internet', 'LAN física / internet', 'LAN física / internet')[L], 10, 800, INK)
        b += box(x + 20, 180, 76, 40, 'green', 8) + text(x + 58, 205, 'Host', 11, 800, C['green'][1])
        b += box(x + 110, 180, 76, 40, 'blue', 8) + text(x + 148, 205, 'VM', 11, 800, C['blue'][1])
        b += box(x + 110, 236, 76, 34, 'blue', 8) + text(x + 148, 258, 'VM', 11, 800, C['blue'][1])
        b += f"<line x1='{x + 148}' y1='220' x2='{x + 148}' y2='236' stroke='{C[c][1]}' stroke-width='3'/>"
        b += f"<line x1='{x + 96}' y1='200' x2='{x + 110}' y2='200' stroke='{C[c][1] if reach_host else LINE}' stroke-width='3' {'' if reach_host else 'stroke-dasharray=\"4 4\"'}/>"
        b += f"<line x1='{x + 148}' y1='180' x2='{x + 148}' y2='150' stroke='{C[c][1] if reach_lan else LINE}' stroke-width='3' {'' if reach_lan else 'stroke-dasharray=\"4 4\"'}/>"
        if not reach_lan: b += text(x + 162, 170, '✕', 14, 800, C['rose'][1])
        b += text(x + 103, 300, d[L], 10, 700, INK, wrapn=30) + text(x + 103, 424, ex if isinstance(ex, str) else ex[L], 10, 800, MUTED)
    b += text(W / 2, 462, T('Names differ: VirtualBox says host-only; Hyper-V calls its switch types external, internal and private; libvirt calls them NAT, bridge and isolated.', 'Os nomes variam: o VirtualBox diz somente host; o Hyper-V chama os tipos de switch de externo, interno e privado; o libvirt usa NAT, bridge e isolada.', 'Los nombres varían: VirtualBox dice solo host; Hyper-V llama a sus tipos de switch externo, interno y privado; libvirt usa NAT, puente y aislada.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch02_ha(L):
    title = T('Live migration and high availability', 'Migração ao vivo e alta disponibilidade', 'Migración en vivo y alta disponibilidad')[L]
    W, H = 900, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 56, 400, 34, 'blue', 8) + text(230, 79, T('Live migration (planned)', 'Migração ao vivo (planejada)', 'Migración en vivo (planificada)')[L], 13, 800, C['blue'][1])
    b += box(470, 56, 400, 34, 'rose', 8) + text(670, 79, T('High availability restart (unplanned)', 'Reinício por alta disponibilidade (não planejado)', 'Reinicio por alta disponibilidad (no planificado)')[L], 13, 800, C['rose'][1])
    for x0, fail in [(30, False), (470, True)]:
        b += box(x0, 110, 180, 150, 'slate', 10) + text(x0 + 90, 132, 'Host A', 12, 800, INK)
        b += box(x0 + 220, 110, 180, 150, 'slate', 10) + text(x0 + 310, 132, 'Host B', 12, 800, INK)
        b += box(x0, 288, 400, 40, 'teal', 8) + text(x0 + 200, 313, T('Shared storage (or storage copied too)', 'Armazenamento compartilhado (ou copiado também)', 'Almacenamiento compartido (o copiado también)')[L], 11, 800, C['teal'][1])
        if not fail:
            b += box(x0 + 30, 150, 120, 60, 'blue', 8, 2) + text(x0 + 90, 186, 'VM web1', 12, 800, C['blue'][1])
            b += f"<rect x='{x0 + 250}' y='150' width='120' height='60' rx='8' fill='{C['blue'][0]}' stroke='{C['blue'][1]}' stroke-dasharray='6 4' stroke-width='2'/>" + text(x0 + 310, 186, 'VM web1', 12, 800, C['blue'][1])
            b += arrow(x0 + 152, 180, x0 + 246, 180)
            b += text(x0 + 200, 278, T('memory copied while running', 'memória copiada em execução', 'memoria copiada en ejecución')[L], 10, 700, MUTED)
        else:
            b += f"<line x1='{x0 + 10}' y1='120' x2='{x0 + 170}' y2='250' stroke='{C['rose'][1]}' stroke-width='4'/><line x1='{x0 + 170}' y1='120' x2='{x0 + 10}' y2='250' stroke='{C['rose'][1]}' stroke-width='4'/>"
            b += box(x0 + 250, 150, 120, 60, 'green', 8) + text(x0 + 310, 176, 'VM web1', 12, 800, C['green'][1]) + text(x0 + 310, 196, T('restarted', 'reiniciada', 'reiniciada')[L], 10, 700, MUTED)
            b += arrow(x0 + 160, 180, x0 + 246, 180, True)
    b += text(230, 350, T('No downtime: users stay connected.', 'Sem parada: os usuários continuam conectados.', 'Sin interrupción: los usuarios siguen conectados.')[L], 11, 800, INK) + text(230, 370, T('Used for maintenance and load balancing.', 'Usada em manutenções e balanceamento de carga.', 'Se usa en mantenimientos y equilibrio de carga.')[L], 11, 700, MUTED)
    b += text(670, 350, T('Short outage: the VM boots again on a survivor.', 'Parada curta: a VM inicia de novo num host sobrevivente.', 'Corte breve: la VM arranca de nuevo en un host superviviente.')[L], 11, 800, INK) + text(670, 370, T('Needs spare capacity on the other hosts (N+1).', 'Exige capacidade sobrando nos outros hosts (N+1).', 'Exige capacidad libre en los otros hosts (N+1).')[L], 11, 700, MUTED)
    b += text(W / 2, 404, T('Anti-affinity rules keep redundant VMs (web1, web2) on different hosts, so one failure cannot take both.', 'Regras de antiafinidade mantêm VMs redundantes (web1, web2) em hosts diferentes, para que uma falha não derrube as duas.', 'Las reglas de antiafinidad mantienen las VM redundantes (web1, web2) en hosts distintos, para que un fallo no tumbe ambas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v4-ch02-types': v4_ch02_types, 'v4-ch02-assist': v4_ch02_assist, 'v4-ch02-disks': v4_ch02_disks, 'v4-ch02-network': v4_ch02_network, 'v4-ch02-ha': v4_ch02_ha})


# ---------------------------------------------------------------- Chapter 3: containers and Kubernetes
def v4_ch03_layers(L):
    title = T('Image layers and the container\'s writable layer', 'Camadas da imagem e a camada gravável do contêiner', 'Capas de la imagen y la capa escribible del contenedor')[L]
    W, H = 900, 440; b = text(W / 2, 30, title, 19, 700)
    lay = [('slate', 'FROM python:3.13-slim', T('Base OS files and Python (shared by every image built on it)', 'Arquivos do SO base e Python (compartilhados por todas as imagens feitas sobre ela)', 'Archivos del SO base y Python (compartidos por todas las imágenes basadas en ella)')),
           ('blue', 'RUN pip install -r requirements.txt', T('Libraries the app needs', 'Bibliotecas de que o app precisa', 'Bibliotecas que necesita la app')),
           ('teal', 'COPY app.py .', T('Your code: the layer that changes most often', 'Seu código: a camada que mais muda', 'Tu código: la capa que más cambia')),
           ('violet', 'USER appuser · CMD', T('Settings only (metadata, almost no size)', 'Só configurações (metadados, quase sem tamanho)', 'Solo ajustes (metadatos, casi sin tamaño)'))]
    for i, (c, cmd, d) in enumerate(lay):
        y = 330 - i * 62
        b += box(40, y, 520, 52, c, 8) + text(56, y + 22, cmd, 12, 800, C[c][1], anchor='start', mono=True) + text(56, y + 42, d[L], 10, 700, INK, anchor='start')
    b += text(300, 395, T('Image: read-only layers, built in order, cached and reused', 'Imagem: camadas somente leitura, feitas em ordem, guardadas em cache e reutilizadas', 'Imagen: capas de solo lectura, creadas en orden, en caché y reutilizadas')[L], 11, 800, MUTED)
    b += f"<rect x='40' y='80' width='520' height='52' rx='8' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='2' stroke-dasharray='6 4'/>" + text(300, 104, T('Container layer (writable)', 'Camada do contêiner (gravável)', 'Capa del contenedor (escribible)')[L], 13, 800, C['amber'][1]) + text(300, 122, T('Deleted with the container: keep data in volumes', 'Apagada junto com o contêiner: guarde dados em volumes', 'Se borra con el contenedor: guarda los datos en volúmenes')[L], 10, 700, INK)
    tips = [T('Put things that rarely change first, so their cached layers are reused.', 'Coloque primeiro o que raramente muda, para reaproveitar as camadas em cache.', 'Pon primero lo que rara vez cambia, para reutilizar las capas en caché.'),
            T('Use a small base image: less to download and less to attack.', 'Use uma imagem base pequena: menos para baixar e menos para atacar.', 'Usa una imagen base pequeña: menos que descargar y menos que atacar.'),
            T('Multi-stage builds leave compilers out of the final image.', 'Builds multiestágio deixam os compiladores fora da imagem final.', 'Las compilaciones multietapa dejan los compiladores fuera de la imagen final.'),
            T('Never put secrets in a layer: deleting them later does not remove them.', 'Nunca coloque segredos numa camada: apagá-los depois não os remove.', 'Nunca pongas secretos en una capa: borrarlos después no los elimina.'),
            T('Run as a non-root USER.', 'Rode com um USER que não seja root.', 'Ejecuta con un USER que no sea root.')]
    b += box(590, 80, 280, 330, 'green', 12) + text(730, 106, T('Good Dockerfile habits', 'Bons hábitos no Dockerfile', 'Buenos hábitos en el Dockerfile')[L], 13, 800, C['green'][1])
    for i, t in enumerate(tips):
        b += text(606, 140 + i * 56, '• ' + t[L], 11, 700, INK, anchor='start', wrapn=40)
    return svg(W, H, b, title)


def v4_ch03_flow(L):
    title = T('From source code to running container', 'Do código-fonte ao contêiner em execução', 'Del código fuente al contenedor en ejecución')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    st = [('slate', 'Dockerfile', T('instructions + code', 'instruções + código', 'instrucciones + código'), ''),
          ('blue', T('Build', 'Build', 'Compilar'), T('creates an image', 'cria uma imagem', 'crea una imagen'), 'docker build -t shop/web:1.4.2 .'),
          ('violet', T('Registry', 'Registro', 'Registro'), T('stores and shares images', 'guarda e compartilha imagens', 'guarda y comparte imágenes'), 'docker push'),
          ('teal', T('Pull', 'Pull', 'Descargar'), T('any host downloads it', 'qualquer host baixa', 'cualquier host la descarga'), 'docker pull'),
          ('green', T('Run', 'Executar', 'Ejecutar'), T('a container starts', 'um contêiner inicia', 'arranca un contenedor'), 'docker run -d -p 8080:8000')]
    for i, (c, n, d, cmd) in enumerate(st):
        x = 20 + i * 180
        b += box(x, 70, 160, 110, c, 12) + text(x + 80, 108, n if isinstance(n, str) else n[L], 15, 800, C[c][1]) + text(x + 80, 134, d[L], 10, 700, INK, wrapn=22)
        if cmd: b += text(x + 80, 210, cmd, 9, 700, MUTED, mono=True, wrapn=34)
        if i < 4: b += arrow(x + 162, 125, x + 178, 125)
    b += box(20, 250, 880, 60, 'amber', 10)
    b += text(460, 274, T('Tags can move: shop/web:latest may mean a different image tomorrow.', 'Tags podem mudar: shop/web:latest pode ser outra imagem amanhã.', 'Las etiquetas pueden moverse: shop/web:latest puede ser otra imagen mañana.')[L], 12, 800, C['amber'][1])
    b += text(460, 296, T('A digest (sha256:...) always names exactly the same bytes. Pin versions or digests in production.', 'Um digest (sha256:...) sempre identifica exatamente os mesmos bytes. Fixe versões ou digests em produção.', 'Un digest (sha256:...) siempre identifica exactamente los mismos bytes. Fija versiones o digests en producción.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v4_ch03_k8s(L):
    title = T('Kubernetes architecture', 'Arquitetura do Kubernetes', 'Arquitectura de Kubernetes')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    b += f"<rect x='20' y='56' width='300' height='390' rx='14' fill='{C['violet'][0]}' stroke='{C['violet'][1]}' stroke-dasharray='6 5'/>" + text(170, 80, T('Control plane', 'Plano de controle', 'Plano de control')[L], 14, 800, C['violet'][1])
    cp = [('API server', T('front door: every request goes here', 'porta de entrada: todo pedido passa aqui', 'puerta de entrada: toda petición pasa por aquí')),
          ('etcd', T('database of the desired and current state', 'banco de dados do estado desejado e atual', 'base de datos del estado deseado y actual')),
          ('Scheduler', T('chooses a node for each new pod', 'escolhe um nó para cada pod novo', 'elige un nodo para cada pod nuevo')),
          ('Controller manager', T('keeps reality matching the desired state', 'mantém a realidade igual ao estado desejado', 'mantiene la realidad igual al estado deseado'))]
    for i, (n, d) in enumerate(cp):
        y = 96 + i * 84
        b += box(40, y, 260, 70, 'violet', 8) + text(170, y + 28, n, 13, 800, C['violet'][1]) + text(170, y + 50, d[L], 10, 700, INK, wrapn=36)
    b += box(340, 200, 120, 60, 'slate', 8) + text(400, 226, 'kubectl', 12, 800, INK, mono=True) + text(400, 246, T('you', 'você', 'tú')[L], 10, 700, MUTED)
    b += arrow(340, 220, 302, 130)
    for j in range(2):
        x = 490 + j * 215
        b += f"<rect x='{x}' y='56' width='200' height='390' rx='14' fill='{C['teal'][0]}' stroke='{C['teal'][1]}' stroke-dasharray='6 5'/>" + text(x + 100, 80, T('Worker node', 'Nó de trabalho', 'Nodo de trabajo')[L] + f' {j + 1}', 13, 800, C['teal'][1])
        b += box(x + 14, 96, 172, 46, 'teal', 8) + text(x + 100, 116, 'kubelet', 12, 800, C['teal'][1], mono=True) + text(x + 100, 133, T('runs the pods it is given', 'roda os pods que recebe', 'ejecuta los pods que recibe')[L], 9, 700, INK)
        b += box(x + 14, 150, 172, 46, 'teal', 8) + text(x + 100, 170, 'kube-proxy', 12, 800, C['teal'][1], mono=True) + text(x + 100, 187, T('service networking', 'rede dos serviços', 'red de los servicios')[L], 9, 700, INK)
        b += box(x + 14, 204, 172, 46, 'teal', 8) + text(x + 100, 224, 'containerd / CRI-O', 11, 800, C['teal'][1]) + text(x + 100, 241, T('container runtime', 'runtime de contêineres', 'runtime de contenedores')[L], 9, 700, INK)
        for k in range(2 + j):
            y = 266 + k * 58
            b += box(x + 14, y, 172, 48, 'blue', 8) + text(x + 100, y + 22, 'Pod', 12, 800, C['blue'][1]) + text(x + 100, y + 39, T('one or more containers', 'um ou mais contêineres', 'uno o más contenedores')[L], 9, 700, INK)
        b += arrow(302, 124, x + 12, 118)
    b += text(W / 2, 462, T('Managed services (AKS, EKS, GKE) run the control plane for you; you manage the nodes\' workloads.', 'Serviços gerenciados (AKS, EKS, GKE) operam o plano de controle para você; você cuida das cargas nos nós.', 'Los servicios gestionados (AKS, EKS, GKE) operan el plano de control por ti; tú gestionas las cargas en los nodos.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch03_objects(L):
    title = T('Core Kubernetes objects working together', 'Objetos principais do Kubernetes trabalhando juntos', 'Objetos principales de Kubernetes trabajando juntos')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 180, 60, 'slate', 10) + text(120, 86, T('Users', 'Usuários', 'Usuarios')[L], 13, 800, INK) + text(120, 106, 'shop.example.com', 10, 700, MUTED)
    b += box(30, 150, 180, 70, 'amber', 10) + text(120, 178, 'Ingress', 13, 800, C['amber'][1]) + text(120, 200, T('HTTP routing by host and path', 'roteamento HTTP por host e caminho', 'enrutamiento HTTP por host y ruta')[L], 10, 700, INK, wrapn=24)
    b += box(30, 250, 180, 80, 'violet', 10) + text(120, 276, 'Service', 13, 800, C['violet'][1]) + text(120, 296, T('stable name and IP; load-balances to pods with label app=shop-web', 'nome e IP estáveis; balanceia para os pods com o rótulo app=shop-web', 'nombre e IP estables; reparte entre los pods con la etiqueta app=shop-web')[L], 9, 700, INK, wrapn=30)
    b += arrow(120, 120, 120, 148) + arrow(120, 220, 120, 248)
    b += box(260, 60, 380, 60, 'blue', 10) + text(450, 86, 'Deployment shop-web', 13, 800, C['blue'][1]) + text(450, 106, T('desired state: image 1.4.2, 3 replicas, rolling updates', 'estado desejado: imagem 1.4.2, 3 réplicas, atualização gradual', 'estado deseado: imagen 1.4.2, 3 réplicas, actualización gradual')[L], 10, 700, INK)
    b += box(260, 150, 380, 50, 'blue', 10) + text(450, 180, T('ReplicaSet: keeps exactly 3 pods running', 'ReplicaSet: mantém exatamente 3 pods rodando', 'ReplicaSet: mantiene exactamente 3 pods en marcha')[L], 12, 800, C['blue'][1])
    b += arrow(450, 120, 450, 148)
    for i in range(3):
        x = 270 + i * 124
        b += box(x, 250, 112, 80, 'green', 10) + text(x + 56, 280, f'Pod {i + 1}', 12, 800, C['green'][1]) + text(x + 56, 300, 'app=shop-web', 9, 700, MUTED, mono=True)
        b += arrow(450, 200, x + 56, 248)
        b += f"<line x1='{x + 56}' y1='346' x2='{x + 56}' y2='332' stroke='{C['violet'][1]}' stroke-width='1.6' stroke-dasharray='4 4'/>"
    b += f"<polyline points='120,330 120,346 {270 + 2 * 124 + 56},346' fill='none' stroke='{C['violet'][1]}' stroke-width='1.6' stroke-dasharray='4 4'/>"
    side = [('teal', 'ConfigMap', T('settings as files or variables', 'configurações como arquivos ou variáveis', 'ajustes como archivos o variables')),
            ('rose', 'Secret', T('passwords and keys (protect them!)', 'senhas e chaves (proteja-as!)', 'contraseñas y claves (¡protégelas!)')),
            ('slate', 'PersistentVolumeClaim', T('storage that outlives pods', 'armazenamento que sobrevive aos pods', 'almacenamiento que sobrevive a los pods')),
            ('amber', 'HorizontalPodAutoscaler', T('adds or removes replicas by load', 'acrescenta ou remove réplicas pela carga', 'añade o quita réplicas según la carga'))]
    for i, (c, n, d) in enumerate(side):
        y = 60 + i * 70
        b += box(670, y, 230, 60, c, 10) + text(785, y + 26, n, 11, 800, C[c][1] if c != 'slate' else INK) + text(785, y + 45, d[L], 9, 700, INK)
    b += box(30, 364, 870, 70, 'slate', 10)
    b += text(465, 390, T('You declare what you want in YAML (kubectl apply -f). Controllers keep checking and fixing the difference.', 'Você declara o que quer em YAML (kubectl apply -f). Os controladores ficam verificando e corrigindo a diferença.', 'Declaras lo que quieres en YAML (kubectl apply -f). Los controladores comprueban y corrigen la diferencia sin parar.')[L], 12, 800, INK)
    b += text(465, 414, T('Delete a pod and a new one appears; a node fails and its pods are recreated elsewhere.', 'Apague um pod e outro aparece; um nó falha e seus pods são recriados em outro lugar.', 'Borra un pod y aparece otro; falla un nodo y sus pods se recrean en otro sitio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch03_netstore(L):
    title = T('Container networking and storage', 'Rede e armazenamento de contêineres', 'Red y almacenamiento de contenedores')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += text(230, 64, T('Port publishing on a bridge network', 'Publicação de portas numa rede bridge', 'Publicación de puertos en una red puente')[L], 13, 800, INK)
    b += box(30, 80, 400, 250, 'slate', 12) + text(230, 102, T('Host 203.0.113.20', 'Host 203.0.113.20', 'Host 203.0.113.20')[L], 12, 800, INK)
    b += box(60, 120, 340, 40, 'amber', 8) + text(230, 145, T('Host port 8080  →  container port 8000', 'Porta 8080 do host  →  porta 8000 do contêiner', 'Puerto 8080 del host  →  puerto 8000 del contenedor')[L], 11, 800, C['amber'][1])
    b += box(60, 176, 340, 30, 'teal', 8) + text(230, 196, T('bridge network 172.17.0.0/16 (private)', 'rede bridge 172.17.0.0/16 (privada)', 'red puente 172.17.0.0/16 (privada)')[L], 10, 800, C['teal'][1])
    for i, n in enumerate(['web 172.17.0.2', 'db 172.17.0.3']):
        b += box(70 + i * 170, 220, 150, 50, 'blue', 8) + text(145 + i * 170, 250, n, 11, 800, C['blue'][1])
    b += text(230, 300, T('Containers on a user-defined network find each other by name (db).', 'Contêineres numa rede definida pelo usuário se acham pelo nome (db).', 'Los contenedores de una red definida por el usuario se encuentran por nombre (db).')[L], 10, 700, INK, wrapn=60)
    b += text(230, 356, 'docker run -d -p 8080:8000 --network shopnet shop/web:1.4.2', 10, 700, MUTED, mono=True)
    b += text(230, 380, T('host mode: shares the host\'s network directly · none: no network', 'modo host: usa a rede do host diretamente · none: sem rede', 'modo host: usa directamente la red del host · none: sin red')[L], 10, 700, MUTED)
    b += text(690, 64, T('Where data lives', 'Onde ficam os dados', 'Dónde viven los datos')[L], 13, 800, INK)
    st = [('amber', T('Container layer', 'Camada do contêiner', 'Capa del contenedor'), T('Lost when the container is removed. Fine for temporary files only.', 'Perdida quando o contêiner é removido. Só serve para arquivos temporários.', 'Se pierde al eliminar el contenedor. Solo para archivos temporales.')),
          ('green', T('Named volume', 'Volume nomeado', 'Volumen con nombre'), T('Managed by the engine; survives the container. Best for databases.', 'Gerenciado pelo engine; sobrevive ao contêiner. O melhor para bancos de dados.', 'Gestionado por el motor; sobrevive al contenedor. Lo mejor para bases de datos.')),
          ('blue', T('Bind mount', 'Bind mount', 'Montaje bind'), T('A host folder mapped in. Handy for development and config files.', 'Uma pasta do host mapeada para dentro. Prática para desenvolvimento e arquivos de configuração.', 'Una carpeta del host montada dentro. Práctica para desarrollo y archivos de configuración.')),
          ('violet', 'tmpfs', T('In memory only; gone at stop. For sensitive scratch data.', 'Só na memória; some ao parar. Para dados temporários sensíveis.', 'Solo en memoria; desaparece al parar. Para datos temporales sensibles.'))]
    for i, (c, n, d) in enumerate(st):
        y = 80 + i * 80
        b += box(470, y, 430, 68, c, 10) + text(486, y + 26, n if isinstance(n, str) else n[L], 13, 800, C[c][1], anchor='start') + text(486, y + 48, d[L], 10, 700, INK, anchor='start', wrapn=68)
    b += text(685, 420, '-v dbdata:/var/lib/postgresql/data   ·   -v ./conf:/etc/app:ro', 10, 700, MUTED, mono=True)
    return svg(W, H, b, title)


FIGS.update({'v4-ch03-layers': v4_ch03_layers, 'v4-ch03-flow': v4_ch03_flow, 'v4-ch03-k8s': v4_ch03_k8s, 'v4-ch03-objects': v4_ch03_objects, 'v4-ch03-netstore': v4_ch03_netstore})


# ---------------------------------------------------------------- Chapter 4: cloud concepts and models
def v4_ch04_spectrum(L):
    title = T('The "as a service" spectrum: control versus convenience', 'O espectro "como serviço": controle versus conveniência', 'El espectro "como servicio": control frente a comodidad')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    it = [('slate', 'IaaS', T('VMs, disks, networks', 'VMs, discos, redes', 'VM, discos, redes'), T('Lift-and-shift, custom OS needs', 'Migrar como está, SO personalizado', 'Migrar tal cual, SO personalizado')),
          ('blue', 'CaaS', T('Managed containers or Kubernetes', 'Contêineres ou Kubernetes gerenciados', 'Contenedores o Kubernetes gestionados'), T('Containerized apps at scale', 'Apps em contêineres em escala', 'Apps en contenedores a escala')),
          ('teal', 'PaaS', T('App platforms, managed runtimes', 'Plataformas de apps, runtimes gerenciados', 'Plataformas de apps, runtimes gestionados'), T('Web apps and APIs you write', 'Apps web e APIs que você escreve', 'Apps web y API que escribes')),
          ('violet', 'DBaaS', T('Managed databases', 'Bancos de dados gerenciados', 'Bases de datos gestionadas'), T('Data without patching servers', 'Dados sem atualizar servidores', 'Datos sin parchear servidores')),
          ('amber', 'FaaS', T('Functions run on events', 'Funções executadas por eventos', 'Funciones que corren con eventos'), T('Short tasks, spiky or rare load', 'Tarefas curtas, carga irregular ou rara', 'Tareas cortas, carga irregular o rara')),
          ('green', 'SaaS', T('Finished applications', 'Aplicações prontas', 'Aplicaciones terminadas'), T('Email, CRM, office, HR', 'E-mail, CRM, escritório, RH', 'Correo, CRM, ofimática, RR. HH.'))]
    for i, (c, n, d, u) in enumerate(it):
        x = 20 + i * 150
        b += box(x, 90, 140, 200, c, 12) + text(x + 70, 124, n, 18, 800, C[c][1] if c != 'slate' else INK) + text(x + 70, 160, d[L], 11, 800, INK, wrapn=18) + text(x + 70, 226, u[L], 10, 700, MUTED, wrapn=19)
    b += f"<defs><linearGradient id='g4' x1='0' x2='1'><stop offset='0' stop-color='{C['slate'][1]}'/><stop offset='1' stop-color='{C['green'][1]}'/></linearGradient></defs>"
    b += f"<rect x='20' y='310' width='890' height='12' rx='6' fill='url(#g4)'/>"
    b += text(20, 350, T('← More control and flexibility; more for you to manage', '← Mais controle e flexibilidade; mais coisas para você gerenciar', '← Más control y flexibilidad; más cosas que gestionar')[L], 12, 800, INK, anchor='start')
    b += text(910, 350, T('Less to manage; faster to start; less control →', 'Menos para gerenciar; começa mais rápido; menos controle →', 'Menos que gestionar; empiezas antes; menos control →')[L], 12, 800, INK, anchor='end')
    b += text(W / 2, 72, T('Ordered roughly by how much the provider runs for you', 'Ordenado mais ou menos pelo quanto o provedor opera por você', 'Ordenado más o menos por cuánto opera el proveedor por ti')[L], 11, 700, MUTED)
    b += text(W / 2, 395, T('XaaS ("anything as a service"): desktops (DaaS), security, backup, AI and more are sold the same way.', 'XaaS ("qualquer coisa como serviço"): desktops (DaaS), segurança, backup, IA e mais são vendidos do mesmo jeito.', 'XaaS ("cualquier cosa como servicio"): escritorios (DaaS), seguridad, copias, IA y más se venden igual.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch04_deploy(L):
    title = T('Deployment models and how they connect', 'Modelos de implantação e como se conectam', 'Modelos de implementación y cómo se conectan')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 70, 250, 150, 'slate', 12) + text(155, 98, T('On-premises / private cloud', 'Local / nuvem privada', 'Local / nube privada')[L], 13, 800, INK) + text(155, 124, T('Your datacenter or a hosted', 'Seu datacenter ou um ambiente', 'Tu centro de datos o un entorno')[L], 10, 700, MUTED) + text(155, 140, T('environment for you alone', 'hospedado só para você', 'alojado solo para ti')[L], 10, 700, MUTED) + text(155, 180, T('patient records, factory systems', 'prontuários, sistemas de fábrica', 'historias clínicas, sistemas de fábrica')[L], 10, 800, C['slate'][1])
    b += box(640, 70, 250, 150, 'blue', 12) + text(765, 98, T('Public cloud A', 'Nuvem pública A', 'Nube pública A')[L], 13, 800, C['blue'][1]) + text(765, 124, T('shared, self-service, pay per use', 'compartilhada, autoatendimento, paga pelo uso', 'compartida, autoservicio, pago por uso')[L], 10, 700, MUTED) + text(765, 180, T('website, analytics, burst capacity', 'site, análises, capacidade extra', 'web, análisis, capacidad extra')[L], 10, 800, C['blue'][1])
    b += box(640, 260, 250, 110, 'violet', 12) + text(765, 290, T('Public cloud B', 'Nuvem pública B', 'Nube pública B')[L], 13, 800, C['violet'][1]) + text(765, 320, T('a best-of-breed service', 'um serviço melhor da categoria', 'un servicio líder en su categoría')[L], 10, 700, MUTED)
    b += f"<line x1='282' y1='130' x2='638' y2='130' stroke='{C['teal'][1]}' stroke-width='4'/>" + text(460, 116, T('Hybrid: VPN or private circuit', 'Híbrida: VPN ou circuito privado', 'Híbrida: VPN o circuito privado')[L], 11, 800, C['teal'][1]) + text(460, 150, T('one identity, one management plane', 'uma identidade, um plano de gerenciamento', 'una identidad, un plano de gestión')[L], 10, 700, MUTED)
    b += f"<line x1='765' y1='222' x2='765' y2='258' stroke='{C['amber'][1]}' stroke-width='4' stroke-dasharray='8 5'/>" + text(778, 245, T('Multi-cloud', 'Multinuvem', 'Multinube')[L], 11, 800, C['amber'][1], anchor='start')
    b += box(30, 260, 250, 110, 'green', 12) + text(155, 290, T('Community cloud', 'Nuvem comunitária', 'Nube comunitaria')[L], 13, 800, C['green'][1]) + text(155, 316, T('shared by organizations with', 'compartilhada por organizações com', 'compartida por organizaciones con')[L], 10, 700, MUTED) + text(155, 332, T('the same rules (agencies, hospitals)', 'as mesmas regras (órgãos, hospitais)', 'las mismas normas (organismos, hospitales)')[L], 10, 700, MUTED)
    b += box(320, 260, 280, 110, 'rose', 12) + text(460, 290, T('Sovereign cloud', 'Nuvem soberana', 'Nube soberana')[L], 13, 800, C['rose'][1]) + text(460, 316, T('data, operations and support kept', 'dados, operação e suporte mantidos', 'datos, operación y soporte dentro')[L], 10, 700, MUTED) + text(460, 332, T('inside one country or jurisdiction', 'dentro de um país ou jurisdição', 'de un país o jurisdicción')[L], 10, 700, MUTED)
    b += text(W / 2, 410, T('Most organizations end up hybrid, and many multi-cloud, whether planned or not. Plan identity, networking, security and cost across all of them.', 'A maioria das organizações acaba híbrida, e muitas multinuvem, de forma planejada ou não. Planeje identidade, rede, segurança e custos para todas.', 'La mayoría de las organizaciones acaban siendo híbridas, y muchas multinube, lo planeen o no. Planifica identidad, red, seguridad y costos para todas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch04_regions(L):
    title = T('Regions, availability zones and region pairs', 'Regiões, zonas de disponibilidade e pares de regiões', 'Regiones, zonas de disponibilidad y pares de regiones')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    for k, (x, n) in enumerate([(30, T('Region A (primary)', 'Região A (principal)', 'Región A (principal)')), (500, T('Region B (paired, hundreds of km away)', 'Região B (par, a centenas de km)', 'Región B (par, a cientos de km)'))]):
        b += f"<rect x='{x}' y='60' width='390' height='270' rx='14' fill='{C['blue'][0]}' stroke='{C['blue'][1]}' stroke-dasharray='6 5'/>" + text(x + 195, 86, n[L], 13, 800, C['blue'][1])
        for z in range(3):
            zx = x + 16 + z * 124
            b += box(zx, 104, 112, 200, 'teal', 10) + text(zx + 56, 128, T('Zone', 'Zona', 'Zona')[L] + f' {z + 1}', 12, 800, C['teal'][1])
            b += text(zx + 56, 150, T('own power,', 'energia,', 'energía,')[L], 9, 700, MUTED) + text(zx + 56, 164, T('cooling, network', 'refrigeração, rede', 'refrigeración, red')[L], 9, 700, MUTED)
            if k == 0:
                b += box(zx + 14, 184, 84, 40, 'green', 8) + text(zx + 56, 209, 'web' + str(z + 1), 11, 800, C['green'][1])
                if z < 2: b += box(zx + 14, 238, 84, 40, 'violet', 8) + text(zx + 56, 263, 'db' + str(z + 1), 11, 800, C['violet'][1])
            elif z == 0:
                b += box(zx + 14, 210, 84, 50, 'amber', 8) + text(zx + 56, 232, T('backup', 'backup', 'copia')[L], 10, 800, C['amber'][1]) + text(zx + 56, 248, T('copy', 'replicado', 'replicada')[L], 9, 700, MUTED)
    b += arrow(422, 200, 498, 200, True) + text(460, 190, T('replication', 'replicação', 'replicación')[L], 9, 800, MUTED)
    b += text(W / 2, 360, T('Zones protect against a datacenter failure (spread copies across zones). Regions protect against a regional disaster.', 'As zonas protegem contra a falha de um datacenter (espalhe as cópias entre zonas). As regiões protegem contra um desastre regional.', 'Las zonas protegen del fallo de un centro de datos (reparte las copias entre zonas). Las regiones protegen de un desastre regional.')[L], 11, 800, INK)
    b += text(W / 2, 384, T('Choose regions by latency to users, data residency laws, service availability and price.', 'Escolha as regiões pela latência até os usuários, leis de residência de dados, disponibilidade de serviços e preço.', 'Elige las regiones por la latencia hacia los usuarios, las leyes de residencia de datos, la disponibilidad de servicios y el precio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch04_sla(L):
    title = T('Composite SLAs: chains multiply, redundancy adds nines', 'SLAs compostos: cadeias multiplicam, redundância soma noves', 'SLA compuestos: las cadenas multiplican, la redundancia suma nueves')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += text(240, 70, T('In series (all must work)', 'Em série (todos precisam funcionar)', 'En serie (todos deben funcionar)')[L], 13, 800, INK)
    for i, (n, s) in enumerate([('Gateway', '99.95%'), ('Web', '99.95%'), ('DB', '99.99%')]):
        x = 30 + i * 150
        b += box(x, 90, 120, 60, 'blue', 10) + text(x + 60, 115, n, 12, 800, C['blue'][1]) + text(x + 60, 136, s, 11, 700, INK)
        if i < 2: b += arrow(x + 122, 120, x + 148, 120)
    b += text(240, 186, '0.9995 × 0.9995 × 0.9999 = 0.9989', 12, 800, INK, mono=True)
    b += text(240, 210, T('99.89% ≈ 9.6 hours of downtime a year: lower than any single part', '99,89% ≈ 9,6 horas de parada por ano: menor que qualquer parte', '99,89 % ≈ 9,6 horas de caída al año: menos que cualquier parte')[L], 11, 700, C['rose'][1])
    b += text(690, 70, T('In parallel (either can serve)', 'Em paralelo (qualquer um atende)', 'En paralelo (cualquiera puede atender)')[L], 13, 800, INK)
    for i, n in enumerate([T('Region A: 99.89%', 'Região A: 99,89%', 'Región A: 99,89 %'), T('Region B: 99.89%', 'Região B: 99,89%', 'Región B: 99,89 %')]):
        b += box(560, 90 + i * 70, 260, 52, 'teal', 10) + text(690, 121 + i * 70, n[L], 12, 800, C['teal'][1])
    b += text(690, 250, '1 − (0.0011 × 0.0011) = 0.9999988', 12, 800, INK, mono=True)
    b += text(690, 274, T('≈ 1 minute a year, if the failures are independent', '≈ 1 minuto por ano, se as falhas forem independentes', '≈ 1 minuto al año, si los fallos son independientes')[L], 11, 700, C['green'][1])
    rows = [('99%', T('3.65 days', '3,65 dias', '3,65 días')), ('99.9%', T('8.8 hours', '8,8 horas', '8,8 horas')), ('99.95%', T('4.4 hours', '4,4 horas', '4,4 horas')), ('99.99%', T('53 minutes', '53 minutos', '53 minutos')), ('99.999%', T('5 minutes', '5 minutos', '5 minutos'))]
    b += text(W / 2, 318, T('Allowed downtime per year', 'Parada permitida por ano', 'Tiempo de caída permitido al año')[L], 12, 800, INK)
    for i, (p, d) in enumerate(rows):
        x = 40 + i * 172
        b += box(x, 332, 160, 56, 'slate', 8) + text(x + 80, 356, p, 14, 800, INK) + text(x + 80, 377, d[L], 11, 700, MUTED)
    b += text(W / 2, 410, T('An SLA is a promise of credits if missed, not a guarantee of uptime. Design for failure anyway.', 'Um SLA é uma promessa de créditos se não for cumprido, não uma garantia de disponibilidade. Projete pensando na falha mesmo assim.', 'Un SLA es una promesa de créditos si no se cumple, no una garantía de disponibilidad. Diseña pensando en el fallo de todos modos.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch04_pricing(L):
    title = T('Ways to pay for compute', 'Formas de pagar pela computação', 'Formas de pagar el cómputo')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    it = [('blue', T('Pay-as-you-go', 'Pagamento conforme o uso', 'Pago por uso'), T('Per second or hour, no commitment', 'Por segundo ou hora, sem compromisso', 'Por segundo u hora, sin compromiso'), T('Variable or short-lived work, tests, new projects', 'Cargas variáveis ou curtas, testes, projetos novos', 'Cargas variables o cortas, pruebas, proyectos nuevos'), 100),
          ('teal', T('Reservations / savings plans', 'Reservas / planos de economia', 'Reservas / planes de ahorro'), T('Commit for 1 or 3 years for a discount', 'Compromisso de 1 ou 3 anos em troca de desconto', 'Compromiso de 1 o 3 años a cambio de descuento'), T('Steady workloads that run all the time', 'Cargas estáveis que rodam o tempo todo', 'Cargas estables que funcionan siempre'), 62),
          ('amber', T('Spot / preemptible', 'Spot / preemptiva', 'Spot / interrumpible'), T('Spare capacity, deep discount, can be evicted', 'Capacidade sobrando, grande desconto, pode ser retirada', 'Capacidad sobrante, gran descuento, puede retirarse'), T('Batch, rendering, CI jobs that can restart', 'Lotes, renderização, jobs de CI que podem reiniciar', 'Lotes, renderizado, trabajos de CI que pueden reiniciarse'), 20),
          ('violet', T('Bring your own license', 'Traga sua própria licença', 'Trae tu propia licencia'), T('Reuse licenses you already own', 'Reaproveite licenças que já tem', 'Reutiliza licencias que ya tienes'), T('Windows Server, SQL Server with active rights', 'Windows Server, SQL Server com direitos ativos', 'Windows Server, SQL Server con derechos activos'), 0)]
    for i, (c, n, d, u, rel) in enumerate(it):
        x = 20 + i * 225
        b += box(x, 60, 210, 250, c, 12) + text(x + 105, 92, n[L], 14, 800, C[c][1], wrapn=22) + text(x + 105, 140, d[L], 11, 800, INK, wrapn=26) + text(x + 105, 200, u[L], 10, 700, MUTED, wrapn=28)
        if rel:
            b += f"<rect x='{x + 20}' y='262' width='170' height='16' rx='8' fill='#fff' stroke='{LINE}'/><rect x='{x + 20}' y='262' width='{170 * rel / 100}' height='16' rx='8' fill='{C[c][1]}'/>"
            b += text(x + 105, 298, T('relative price (illustrative)', 'preço relativo (ilustrativo)', 'precio relativo (ilustrativo)')[L], 9, 700, MUTED)
        else:
            b += text(x + 105, 276, T('lowers the license part of the bill', 'reduz a parte de licenças da conta', 'reduce la parte de licencias de la factura')[L], 10, 800, C[c][1], wrapn=26)
    b += text(W / 2, 342, T('The bill = what you run × how long × the price model. Rightsizing and switching off idle resources often save more than any discount.', 'A conta = o que você roda × por quanto tempo × o modelo de preço. Ajustar o tamanho e desligar o que está ocioso muitas vezes economiza mais que qualquer desconto.', 'La factura = lo que ejecutas × cuánto tiempo × el modelo de precio. Ajustar el tamaño y apagar lo ocioso suele ahorrar más que cualquier descuento.')[L], 11, 800, INK, wrapn=120)
    b += text(W / 2, 384, T('Also on the bill: storage, data transferred out (egress), public IPs, support plans and licenses.', 'Também na conta: armazenamento, dados transferidos para fora (egress), IPs públicos, planos de suporte e licenças.', 'También en la factura: almacenamiento, datos transferidos fuera (egress), IP públicas, planes de soporte y licencias.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v4-ch04-spectrum': v4_ch04_spectrum, 'v4-ch04-deploy': v4_ch04_deploy, 'v4-ch04-regions': v4_ch04_regions, 'v4-ch04-sla': v4_ch04_sla, 'v4-ch04-pricing': v4_ch04_pricing})


# ---------------------------------------------------------------- Chapter 5: Linux essentials
def v4_ch05_boot(L):
    title = T('How Linux boots', 'Como o Linux inicializa', 'Cómo arranca Linux')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    st = [('slate', T('Firmware', 'Firmware', 'Firmware'), 'UEFI / BIOS', T('tests hardware (POST), finds the boot loader; Secure Boot checks signatures', 'testa o hardware (POST), encontra o carregador; o Secure Boot confere assinaturas', 'prueba el hardware (POST), encuentra el cargador; Secure Boot comprueba firmas')),
          ('amber', T('Boot loader', 'Carregador', 'Cargador'), 'GRUB2', T('shows the menu, loads the kernel and initramfs with parameters', 'mostra o menu, carrega o kernel e o initramfs com parâmetros', 'muestra el menú, carga el kernel y el initramfs con parámetros')),
          ('blue', 'Kernel', 'vmlinuz', T('starts hardware drivers, memory and process management', 'inicia drivers, memória e gerência de processos', 'inicia controladores, memoria y gestión de procesos')),
          ('violet', 'initramfs', T('temporary root', 'raiz temporária', 'raíz temporal'), T('loads drivers needed to find and mount the real root filesystem', 'carrega os drivers para achar e montar a raiz de verdade', 'carga los controladores para encontrar y montar la raíz real')),
          ('green', 'systemd', T('PID 1', 'PID 1', 'PID 1'), T('starts services and reaches the default target', 'inicia os serviços e chega ao target padrão', 'arranca los servicios y llega al target predeterminado'))]
    for i, (c, n, sub, d) in enumerate(st):
        x = 20 + i * 180
        b += box(x, 70, 164, 190, c, 12) + text(x + 82, 102, n if isinstance(n, str) else n[L], 15, 800, C[c][1] if c != 'slate' else INK) + text(x + 82, 124, sub if isinstance(sub, str) else sub[L], 11, 800, MUTED, mono=isinstance(sub, str))
        b += text(x + 82, 160, d[L], 10, 700, INK, wrapn=22)
        if i < 4: b += arrow(x + 166, 165, x + 178, 165)
    tg = [('multi-user.target', T('text logins, servers', 'logins em texto, servidores', 'inicios de sesión en texto, servidores')), ('graphical.target', T('desktop login', 'login gráfico', 'inicio de sesión gráfico')), ('rescue.target', T('single-user repair', 'reparo em modo monousuário', 'reparación monousuario')), ('emergency.target', T('minimal shell', 'shell mínimo', 'shell mínimo'))]
    for i, (t, d) in enumerate(tg):
        x = 20 + i * 225
        b += box(x, 284, 210, 52, 'green', 8) + text(x + 105, 306, t, 11, 800, C['green'][1], mono=True) + text(x + 105, 325, d[L], 10, 700, INK)
    b += text(W / 2, 362, T('Files to know: /boot/grub2/grub.cfg or /boot/grub/grub.cfg (generated), /etc/default/grub (edit this), /proc/cmdline (current kernel parameters)', 'Arquivos: /boot/grub2/grub.cfg ou /boot/grub/grub.cfg (gerado), /etc/default/grub (edite este), /proc/cmdline (parâmetros atuais do kernel)', 'Archivos: /boot/grub2/grub.cfg o /boot/grub/grub.cfg (generado), /etc/default/grub (edita este), /proc/cmdline (parámetros actuales del kernel)')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch05_fhs(L):
    title = T('The Filesystem Hierarchy Standard: where things live', 'O padrão de hierarquia do sistema de arquivos: onde fica cada coisa', 'El estándar de jerarquía del sistema de archivos: dónde está cada cosa')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    b += box(400, 52, 120, 40, 'slate', 10) + text(460, 78, '/', 18, 800, INK, mono=True)
    ds = [('/etc', 'amber', T('configuration files', 'arquivos de configuração', 'archivos de configuración')), ('/home', 'green', T('users\' personal files', 'arquivos pessoais dos usuários', 'archivos personales de los usuarios')), ('/root', 'green', T('root user\'s home', 'pasta pessoal do root', 'carpeta personal de root')),
          ('/var', 'violet', T('variable data: logs, caches, spools, databases', 'dados variáveis: logs, caches, filas, bancos', 'datos variables: registros, cachés, colas, bases')), ('/usr', 'blue', T('installed programs and libraries (/usr/bin, /usr/lib)', 'programas e bibliotecas instalados (/usr/bin, /usr/lib)', 'programas y bibliotecas instalados (/usr/bin, /usr/lib)')), ('/opt', 'blue', T('add-on software from vendors', 'software adicional de fornecedores', 'software adicional de proveedores')),
          ('/boot', 'rose', T('kernel, initramfs, boot loader files', 'kernel, initramfs, arquivos do carregador', 'kernel, initramfs, archivos del cargador')), ('/dev', 'teal', T('device files (disks, terminals)', 'arquivos de dispositivo (discos, terminais)', 'archivos de dispositivo (discos, terminales)')), ('/proc · /sys', 'teal', T('live kernel and process information (virtual)', 'informações ao vivo do kernel e processos (virtuais)', 'información en vivo del kernel y procesos (virtual)')),
          ('/tmp', 'slate', T('temporary files, often cleared at boot', 'arquivos temporários, muitas vezes limpos no boot', 'archivos temporales, a menudo borrados al arrancar')), ('/mnt · /media', 'slate', T('mount points for other filesystems and removable media', 'pontos de montagem para outros sistemas e mídias removíveis', 'puntos de montaje para otros sistemas y medios extraíbles')), ('/srv', 'slate', T('data served by this system (web, FTP)', 'dados servidos pelo sistema (web, FTP)', 'datos que sirve el sistema (web, FTP)'))]
    for i, (n, c, d) in enumerate(ds):
        col, row = i % 3, i // 3
        x, y = 20 + col * 300, 120 + row * 78
        b += f"<line x1='460' y1='92' x2='{x + 140}' y2='{y}' stroke='{LINE}' stroke-width='1'/>" if row == 0 else ''
        b += box(x, y, 280, 66, c, 10) + text(x + 14, y + 26, n, 14, 800, C[c][1] if c != 'slate' else INK, anchor='start', mono=True) + text(x + 14, y + 48, d[L], 10, 700, INK, anchor='start', wrapn=46)
    b += text(W / 2, 450, T('On modern distributions /bin, /sbin and /lib are links into /usr ("usr merge"). Logs: /var/log. Per-user settings: hidden files in each home folder.', 'Nas distribuições modernas, /bin, /sbin e /lib são links para /usr ("usr merge"). Logs: /var/log. Configurações por usuário: arquivos ocultos em cada pasta pessoal.', 'En las distribuciones modernas, /bin, /sbin y /lib son enlaces a /usr ("usr merge"). Registros: /var/log. Ajustes por usuario: archivos ocultos en cada carpeta personal.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch05_streams(L):
    title = T('Standard streams, redirection and pipes', 'Fluxos padrão, redirecionamento e pipes', 'Flujos estándar, redirección y tuberías')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(360, 110, 200, 90, 'blue', 12) + text(460, 150, T('command', 'comando', 'comando')[L], 15, 800, C['blue'][1]) + text(460, 172, 'grep, sort, ls…', 11, 700, MUTED)
    b += box(40, 125, 200, 60, 'slate', 10) + text(140, 150, T('stdin (0)', 'stdin (0)', 'stdin (0)')[L], 13, 800, INK) + text(140, 170, T('keyboard, or < file', 'teclado, ou < arquivo', 'teclado, o < archivo')[L], 10, 700, MUTED)
    b += arrow(242, 155, 358, 155)
    b += box(680, 70, 210, 60, 'green', 10) + text(785, 95, 'stdout (1)', 13, 800, C['green'][1]) + text(785, 115, T('screen, or > file, or | next', 'tela, ou > arquivo, ou | próximo', 'pantalla, o > archivo, o | siguiente')[L], 10, 700, INK)
    b += box(680, 180, 210, 60, 'rose', 10) + text(785, 205, 'stderr (2)', 13, 800, C['rose'][1]) + text(785, 225, T('errors: screen, or 2> file', 'erros: tela, ou 2> arquivo', 'errores: pantalla, o 2> archivo')[L], 10, 700, INK)
    b += arrow(562, 135, 678, 100) + arrow(562, 175, 678, 210)
    rows = [('cmd > out.txt', T('write stdout to a file (replace)', 'grava a stdout num arquivo (substitui)', 'escribe stdout en un archivo (reemplaza)')),
            ('cmd >> out.txt', T('append stdout to a file', 'acrescenta a stdout ao arquivo', 'añade stdout al archivo')),
            ('cmd 2> err.txt', T('write errors to a file', 'grava os erros num arquivo', 'escribe los errores en un archivo')),
            ('cmd > all.txt 2>&1', T('both streams to one file', 'os dois fluxos num arquivo', 'ambos flujos a un archivo')),
            ('cmd < in.txt', T('read input from a file', 'lê a entrada de um arquivo', 'lee la entrada de un archivo')),
            ('cmd1 | cmd2', T('stdout of cmd1 becomes stdin of cmd2', 'a stdout do cmd1 vira a stdin do cmd2', 'la stdout de cmd1 pasa a ser la stdin de cmd2')),
            ('cmd 2>/dev/null', T('discard errors', 'descarta os erros', 'descarta los errores')),
            ('cmd | tee log.txt', T('show and save at the same time', 'mostra e salva ao mesmo tempo', 'muestra y guarda a la vez'))]
    for i, (c, d) in enumerate(rows):
        col, row = i % 2, i // 2
        x, y = 40 + col * 430, 262 + row * 36
        b += text(x, y + 14, c, 12, 800, C['blue'][1], anchor='start', mono=True) + text(x + 190, y + 14, d[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v4_ch05_links(L):
    title = T('Hard links and symbolic links', 'Links físicos e links simbólicos', 'Enlaces duros y enlaces simbólicos')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += text(230, 66, T('Hard link: two names, one inode', 'Link físico: dois nomes, um inode', 'Enlace duro: dos nombres, un inodo')[L], 13, 800, INK)
    b += box(40, 84, 170, 44, 'blue', 8) + text(125, 111, 'notes.txt', 12, 800, C['blue'][1], mono=True)
    b += box(250, 84, 170, 44, 'blue', 8) + text(335, 111, 'hard.txt', 12, 800, C['blue'][1], mono=True)
    b += box(130, 170, 200, 70, 'violet', 10) + text(230, 198, T('inode 1245845', 'inode 1245845', 'inodo 1245845')[L], 12, 800, C['violet'][1]) + text(230, 220, T('data, owner, permissions', 'dados, dono, permissões', 'datos, propietario, permisos')[L], 10, 700, INK)
    b += arrow(125, 128, 200, 168) + arrow(335, 128, 260, 168)
    for i, t in enumerate([T('Delete one name: the data stays until the last name is gone', 'Apague um nome: os dados ficam até o último nome sumir', 'Borra un nombre: los datos siguen hasta que desaparece el último'), T('Same filesystem only; not for directories', 'Só no mesmo sistema de arquivos; não para diretórios', 'Solo en el mismo sistema de archivos; no para directorios'), T('Create: ln notes.txt hard.txt', 'Criar: ln notes.txt hard.txt', 'Crear: ln notes.txt hard.txt')]):
        b += text(230, 272 + i * 24, t[L], 11, 700, INK)
    b += text(690, 66, T('Symbolic link: a pointer to a path', 'Link simbólico: um ponteiro para um caminho', 'Enlace simbólico: un puntero a una ruta')[L], 13, 800, INK)
    b += box(500, 84, 170, 44, 'teal', 8) + text(585, 111, 'soft.txt', 12, 800, C['teal'][1], mono=True)
    b += box(710, 84, 170, 44, 'blue', 8) + text(795, 111, 'notes.txt', 12, 800, C['blue'][1], mono=True)
    b += arrow(672, 106, 708, 106, True)
    b += box(700, 170, 190, 70, 'violet', 10) + text(795, 198, T('inode 1245845', 'inode 1245845', 'inodo 1245845')[L], 12, 800, C['violet'][1]) + text(795, 220, T('the data', 'os dados', 'los datos')[L], 10, 700, INK)
    b += arrow(795, 128, 795, 168)
    for i, t in enumerate([T('Delete the target: the link breaks (dangling)', 'Apague o alvo: o link quebra (fica pendente)', 'Borra el destino: el enlace se rompe (queda colgando)'), T('Works across filesystems and for directories', 'Funciona entre sistemas de arquivos e para diretórios', 'Funciona entre sistemas de archivos y con directorios'), T('Create: ln -s notes.txt soft.txt', 'Criar: ln -s notes.txt soft.txt', 'Crear: ln -s notes.txt soft.txt')]):
        b += text(690, 272 + i * 24, t[L], 11, 700, INK)
    b += text(W / 2, 370, T('ls -li shows inode numbers and link counts; ls -l shows symlinks as name -> target.', 'ls -li mostra números de inode e contagem de links; ls -l mostra symlinks como nome -> alvo.', 'ls -li muestra los números de inodo y el número de enlaces; ls -l muestra los symlinks como nombre -> destino.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch05_licenses(L):
    title = T('Software licenses you will meet on Linux', 'Licenças de software que você vai encontrar no Linux', 'Licencias de software que encontrarás en Linux')[L]
    W, H = 920, 340; b = text(W / 2, 30, title, 19, 700)
    it = [('green', T('Copyleft (free software)', 'Copyleft (software livre)', 'Copyleft (software libre)'), 'GPL · LGPL · AGPL', T('Use, study, change and share freely. If you distribute a changed version, you must share its source under the same license.', 'Use, estude, modifique e compartilhe livremente. Se distribuir uma versão modificada, precisa compartilhar o código sob a mesma licença.', 'Usa, estudia, modifica y comparte libremente. Si distribuyes una versión modificada, debes compartir su código con la misma licencia.'), T('Linux kernel (GPLv2), many GNU tools', 'Kernel Linux (GPLv2), muitas ferramentas GNU', 'Kernel Linux (GPLv2), muchas herramientas GNU')),
          ('blue', T('Permissive open source', 'Código aberto permissivo', 'Código abierto permisivo'), 'MIT · BSD · Apache 2.0', T('Use and change freely, even inside closed products. Keep the copyright notice (Apache adds patent terms).', 'Use e modifique livremente, até dentro de produtos fechados. Mantenha o aviso de copyright (a Apache acrescenta termos de patentes).', 'Usa y modifica libremente, incluso dentro de productos cerrados. Conserva el aviso de copyright (Apache añade términos de patentes).'), T('Kubernetes (Apache), many libraries', 'Kubernetes (Apache), muitas bibliotecas', 'Kubernetes (Apache), muchas bibliotecas')),
          ('amber', T('Proprietary', 'Proprietário', 'Propietario'), T('commercial licenses', 'licenças comerciais', 'licencias comerciales'), T('Source not available; use is limited by the license agreement and often paid per user, core or server.', 'Código não disponível; o uso é limitado pelo contrato de licença e muitas vezes pago por usuário, núcleo ou servidor.', 'Código no disponible; el uso está limitado por el contrato de licencia y a menudo se paga por usuario, núcleo o servidor.'), T('Some drivers, databases, backup agents', 'Alguns drivers, bancos de dados, agentes de backup', 'Algunos controladores, bases de datos, agentes de copias'))]
    for i, (c, n, ex, d, w) in enumerate(it):
        x = 20 + i * 300
        b += box(x, 60, 280, 210, c, 12) + text(x + 140, 92, n[L], 14, 800, C[c][1]) + text(x + 140, 116, ex if isinstance(ex, str) else ex[L], 11, 800, MUTED, mono=isinstance(ex, str))
        b += text(x + 140, 156, d[L], 11, 700, INK, wrapn=38) + text(x + 140, 250, w[L], 10, 800, C[c][1], wrapn=40)
    b += text(W / 2, 302, T('"Free software" is about freedom (to run, study, change, share), not price. "Open source" describes the same practical freedoms.', '"Software livre" fala de liberdade (executar, estudar, modificar, compartilhar), não de preço. "Código aberto" descreve as mesmas liberdades práticas.', '"Software libre" habla de libertad (ejecutar, estudiar, modificar, compartir), no de precio. "Código abierto" describe las mismas libertades prácticas.')[L], 11, 700, INK)
    b += text(W / 2, 324, T('Enterprise distributions are free to download but sell support subscriptions and certifications.', 'Distribuições corporativas são grátis para baixar, mas vendem assinaturas de suporte e certificações.', 'Las distribuciones empresariales se descargan gratis, pero venden suscripciones de soporte y certificaciones.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v4-ch05-boot': v4_ch05_boot, 'v4-ch05-fhs': v4_ch05_fhs, 'v4-ch05-streams': v4_ch05_streams, 'v4-ch05-links': v4_ch05_links, 'v4-ch05-licenses': v4_ch05_licenses})


# ---------------------------------------------------------------- Chapter 6: storage and filesystems
def v4_ch06_layers(L):
    title = T('From disk to directory: the storage stack', 'Do disco ao diretório: a pilha de armazenamento', 'Del disco al directorio: la pila de almacenamiento')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('Block devices', 'Dispositivos de bloco', 'Dispositivos de bloque'), ['/dev/sda', '/dev/nvme0n1', '/dev/vdb']),
            ('amber', T('Partitions', 'Partições', 'Particiones'), ['/dev/sda1', '/dev/nvme0n1p2', '/dev/vdb1']),
            ('violet', T('Optional layers', 'Camadas opcionais', 'Capas opcionales'), ['LUKS', 'LVM', 'RAID (md)']),
            ('blue', T('Filesystems', 'Sistemas de arquivos', 'Sistemas de archivos'), ['ext4', 'xfs', 'btrfs · vfat · swap']),
            ('green', T('Mount points', 'Pontos de montagem', 'Puntos de montaje'), ['/', '/boot/efi', '/srv/data'])]
    for i, (c, n, items) in enumerate(rows):
        y = 330 - i * 68
        b += text(138, y + (27 if len(n[L]) > 17 else 34), n[L], 13 if len(n[L]) <= 17 else 12, 800, C[c][1] if c != 'slate' else INK, anchor='end', wrapn=14 if len(n[L]) > 17 else None)
        for j, it in enumerate(items):
            x = 150 + j * 200
            b += box(x, y + 8, 186, 48, c, 8) + text(x + 93, y + 38, it, 12, 800, C[c][1] if c != 'slate' else INK, mono=True)
    b += box(760, 60, 140, 320, 'teal', 12) + text(830, 90, T('See it', 'Veja', 'Míralo')[L], 13, 800, C['teal'][1])
    for i, cmd in enumerate(['lsblk -f', 'blkid', 'findmnt', 'df -hT', 'pvs · vgs · lvs', 'cat /proc/mdstat', 'swapon --show']):
        b += text(830, 124 + i * 34, cmd, 11, 800, INK, mono=True)
    b += text(W / 2, 414, T('Read it bottom-up: a disk is divided into partitions, which may be encrypted or pooled, then formatted and mounted into the tree.', 'Leia de baixo para cima: um disco é dividido em partições, que podem ser criptografadas ou agrupadas, e depois formatadas e montadas na árvore.', 'Léelo de abajo arriba: un disco se divide en particiones, que pueden cifrarse o agruparse, y luego se formatean y se montan en el árbol.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch06_mbrgpt(L):
    title = T('MBR and GPT partition tables', 'Tabelas de partição MBR e GPT', 'Tablas de particiones MBR y GPT')[L]
    W, H = 920, 350; b = text(W / 2, 30, title, 19, 700)
    b += text(220, 66, 'MBR (msdos)', 15, 800, C['amber'][1]) + text(690, 66, 'GPT', 15, 800, C['blue'][1])
    segs = [(40, 50, 'slate', 'MBR'), (90, 80, 'amber', 'P1'), (170, 80, 'amber', 'P2'), (250, 80, 'amber', 'P3'), (330, 90, 'rose', T('Extended', 'Estendida', 'Extendida'))]
    for x, w, c, n in segs:
        b += f"<rect x='{x}' y='84' width='{w}' height='44' fill='{C[c][0]}' stroke='{C[c][1]}' stroke-width='2'/>" + text(x + w / 2, 111, n if isinstance(n, str) else n[L], 11, 800, C[c][1] if c != 'slate' else INK)
    b += f"<rect x='336' y='134' width='38' height='26' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(355, 152, 'P5', 10, 800, C['amber'][1]) + f"<rect x='378' y='134' width='38' height='26' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(397, 152, 'P6', 10, 800, C['amber'][1])
    mb = [T('Up to 4 primary partitions (or 3 + 1 extended holding logical ones)', 'Até 4 partições primárias (ou 3 + 1 estendida com lógicas)', 'Hasta 4 particiones primarias (o 3 + 1 extendida con lógicas)'), T('Disks up to 2 TiB', 'Discos de até 2 TiB', 'Discos de hasta 2 TiB'), T('One copy of the table, no checksum', 'Uma cópia da tabela, sem soma de verificação', 'Una copia de la tabla, sin suma de comprobación'), T('Legacy BIOS boot', 'Boot BIOS legado', 'Arranque BIOS heredado')]
    gb = [T('128 partitions by default', '128 partições por padrão', '128 particiones por defecto'), T('Disks far beyond 2 TiB', 'Discos muito além de 2 TiB', 'Discos mucho mayores de 2 TiB'), T('Backup table at the end of the disk, with checksums', 'Tabela de reserva no fim do disco, com somas de verificação', 'Tabla de respaldo al final del disco, con sumas de comprobación'), T('Required for UEFI boot; partitions have unique GUIDs', 'Exigida para boot UEFI; partições têm GUIDs únicos', 'Necesaria para el arranque UEFI; las particiones tienen GUID únicos')]
    gsegs = [(500, 50, 'slate', T('prot. MBR', 'MBR prot.', 'MBR prot.')), (550, 50, 'blue', T('header', 'cabeç.', 'cabec.')), (600, 70, 'blue', 'ESP'), (670, 70, 'blue', 'P2'), (740, 60, 'blue', 'P3…'), (800, 80, 'slate', T('backup', 'reserva', 'respaldo'))]
    for x, w, c, n in gsegs:
        b += f"<rect x='{x}' y='84' width='{w}' height='44' fill='{C[c][0]}' stroke='{C[c][1]}' stroke-width='2'/>" + text(x + w / 2, 111, n if isinstance(n, str) else n[L], 10, 800, C[c][1] if c != 'slate' else INK)
    for i, t in enumerate(mb):
        b += text(40, 200 + i * 30, '• ' + t[L], 11, 700, INK, anchor='start')
    for i, t in enumerate(gb):
        b += text(500, 200 + i * 30, '• ' + t[L], 11, 700, INK, anchor='start')
    b += text(W / 2, 330, T('Tools: fdisk (both), gdisk (GPT), parted (both, scriptable), sfdisk (scripts). After changes run partprobe or reboot.', 'Ferramentas: fdisk (ambas), gdisk (GPT), parted (ambas, em script), sfdisk (scripts). Depois das mudanças, rode partprobe ou reinicie.', 'Herramientas: fdisk (ambas), gdisk (GPT), parted (ambas, con scripts), sfdisk (scripts). Tras los cambios, ejecuta partprobe o reinicia.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch06_lvm(L):
    title = T('LVM: pool disks, then carve flexible volumes', 'LVM: junte discos e recorte volumes flexíveis', 'LVM: agrupa discos y crea volúmenes flexibles')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    for i, d in enumerate(['/dev/vdb  50G', '/dev/vdc  50G', T('/dev/vdd  50G (added later)', '/dev/vdd  50G (adicionado)', '/dev/vdd  50G (añadido después)')]):
        x = 60 + i * 280
        b += box(x, 330, 240, 50, 'slate', 8) + text(x + 120, 360, d if isinstance(d, str) else d[L], 12, 800, INK, mono=True)
        b += box(x, 264, 240, 44, 'amber', 8) + text(x + 120, 291, 'PV' + (' (pvcreate)' if i == 0 else ''), 12, 800, C['amber'][1])
        b += arrow(x + 120, 328, x + 120, 310)
    b += f"<rect x='40' y='170' width='840' height='70' rx='12' fill='{C['violet'][0]}' stroke='{C['violet'][1]}' stroke-width='2'/>" + text(460, 200, T('Volume group data_vg: 150G pool (vgcreate, vgextend)', 'Grupo de volumes data_vg: pool de 150G (vgcreate, vgextend)', 'Grupo de volúmenes data_vg: grupo de 150G (vgcreate, vgextend)')[L], 14, 800, C['violet'][1]) + text(460, 224, T('made of physical extents (4 MiB chunks by default)', 'feito de extents físicos (blocos de 4 MiB por padrão)', 'formado por extents físicos (bloques de 4 MiB por defecto)')[L], 10, 700, INK)
    for x in (180, 460, 740): b += arrow(x, 262, x, 242)
    lvs = [(60, 300, 'web_lv  60G → /srv/www'), (380, 260, 'db_lv  50G → /var/lib/db'), (660, 200, T('free  40G', 'livre  40G', 'libre  40G'))]
    for x, w, n in lvs:
        free = not isinstance(n, str)
        b += (f"<rect x='{x}' y='70' width='{w}' height='60' rx='10' fill='#fff' stroke='{LINE}' stroke-dasharray='6 4' stroke-width='2'/>" if free else box(x, 70, w, 60, 'green', 10)) + text(x + w / 2, 105, n if isinstance(n, str) else n[L], 12, 800, MUTED if free else C['green'][1], mono=not free)
    b += text(160, 62, T('Logical volumes (lvcreate)', 'Volumes lógicos (lvcreate)', 'Volúmenes lógicos (lvcreate)')[L], 12, 800, C['green'][1])
    b += text(W / 2, 410, T('Grow online: lvextend -r -L +10G /dev/data_vg/web_lv  (-r also grows the filesystem). Snapshots: lvcreate -s.', 'Crescer com o sistema no ar: lvextend -r -L +10G /dev/data_vg/web_lv  (-r também aumenta o sistema de arquivos). Snapshots: lvcreate -s.', 'Crecer en caliente: lvextend -r -L +10G /dev/data_vg/web_lv  (-r también amplía el sistema de archivos). Instantáneas: lvcreate -s.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch06_fstab(L):
    title = T('Anatomy of an /etc/fstab line', 'Anatomia de uma linha do /etc/fstab', 'Anatomía de una línea de /etc/fstab')[L]
    W, H = 920, 360; b = text(W / 2, 30, title, 19, 700)
    parts = [('UUID=f8cc…d7e2', 'blue', T('What: a UUID or LABEL is stable; /dev/sdX names can change', 'O quê: UUID ou LABEL são estáveis; nomes /dev/sdX podem mudar', 'Qué: un UUID o LABEL es estable; los nombres /dev/sdX pueden cambiar'), 170),
             ('/srv/data', 'green', T('Where: the mount point (must exist)', 'Onde: o ponto de montagem (precisa existir)', 'Dónde: el punto de montaje (debe existir)'), 120),
             ('xfs', 'violet', T('Filesystem type', 'Tipo de sistema de arquivos', 'Tipo de sistema de archivos'), 70),
             ('defaults,noatime,nofail', 'amber', T('Options: noatime, ro, nofail, _netdev, noexec, nosuid…', 'Opções: noatime, ro, nofail, _netdev, noexec, nosuid…', 'Opciones: noatime, ro, nofail, _netdev, noexec, nosuid…'), 230),
             ('0', 'slate', T('dump (legacy, use 0)', 'dump (legado, use 0)', 'dump (heredado, usa 0)'), 40),
             ('2', 'rose', T('fsck order: 1 root, 2 others, 0 never', 'ordem do fsck: 1 raiz, 2 outros, 0 nunca', 'orden de fsck: 1 raíz, 2 otros, 0 nunca'), 40)]
    x = 30
    for i, (t, c, d, w) in enumerate(parts):
        b += box(x, 70, w, 46, c, 8) + text(x + w / 2, 99, t, 11, 800, C[c][1] if c != 'slate' else INK, mono=True)
        yb = 150 + (i % 2) * 70
        b += f"<line x1='{x + w / 2}' y1='118' x2='{x + w / 2}' y2='{yb - 14}' stroke='{LINE}' stroke-width='1.5'/>"
        b += text(x + w / 2, yb, d[L], 11, 700, INK, wrapn=26)
        x += w + 22
    b += box(30, 270, 860, 70, 'rose', 10)
    b += text(460, 296, T('Test before you reboot: sudo findmnt --verify, then sudo mount -a. A bad line can stop the system booting.', 'Teste antes de reiniciar: sudo findmnt --verify, depois sudo mount -a. Uma linha errada pode impedir o boot.', 'Prueba antes de reiniciar: sudo findmnt --verify y luego sudo mount -a. Una línea errónea puede impedir el arranque.')[L], 12, 800, C['rose'][1])
    b += text(460, 320, T('Use nofail for disks that may be missing and _netdev for network filesystems (NFS, SMB).', 'Use nofail para discos que podem faltar e _netdev para sistemas de arquivos de rede (NFS, SMB).', 'Usa nofail para discos que pueden faltar y _netdev para sistemas de archivos de red (NFS, SMB).')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v4_ch06_trouble(L):
    title = T('"No space left on device": find the real cause', '"No space left on device": encontre a causa real', '"No space left on device": encuentra la causa real')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(330, 54, 260, 46, 'rose', 10) + text(460, 82, T('Writes fail: disk full', 'Gravações falham: disco cheio', 'Las escrituras fallan: disco lleno')[L], 13, 800, C['rose'][1])
    br = [(40, 'amber', 'df -h  100%', T('Blocks used up', 'Blocos esgotados', 'Bloques agotados'), [T('du -xsh /var/* | sort -h', 'du -xsh /var/* | sort -h', 'du -xsh /var/* | sort -h'), T('find big files, rotate logs', 'ache arquivos grandes, rotacione logs', 'busca archivos grandes, rota registros'), T('or extend the volume', 'ou aumente o volume', 'o amplía el volumen')]),
          (340, 'violet', T('df -h full, du says less', 'df -h cheio, du diz menos', 'df -h lleno, du dice menos'), T('Deleted but still open', 'Apagado mas ainda aberto', 'Borrado pero aún abierto'), [T('lsof +L1', 'lsof +L1', 'lsof +L1'), T('restart or reload the process', 'reinicie ou recarregue o processo', 'reinicia o recarga el proceso'), T('use copytruncate / logrotate', 'use copytruncate / logrotate', 'usa copytruncate / logrotate')]),
          (640, 'blue', 'df -i  100%', T('Inodes used up', 'Inodes esgotados', 'Inodos agotados'), [T('millions of tiny files', 'milhões de arquivos minúsculos', 'millones de archivos diminutos'), T('find cache or session dirs', 'ache pastas de cache ou sessão', 'busca carpetas de caché o sesiones'), T('clean up; more inodes need mkfs', 'limpe; mais inodes exigem mkfs', 'limpia; más inodos exigen mkfs')])]
    for x, c, cmd, n, steps in br:
        b += arrow(460, 102, x + 120, 128)
        b += box(x, 130, 240, 70, c, 10) + text(x + 120, 158, cmd if isinstance(cmd, str) else cmd[L], 12, 800, C[c][1], mono=isinstance(cmd, str)) + text(x + 120, 182, n[L], 11, 800, INK)
        for k, s in enumerate(steps):
            b += box(x + 10, 216 + k * 52, 220, 42, 'slate', 8) + text(x + 120, 242 + k * 52, s[L], 10, 700, INK, mono=(k == 0 and x != 640))
    b += box(40, 380, 840, 46, 'green', 10) + text(460, 408, T('Also check: filesystem remounted read-only after errors (dmesg, mount | grep ro), and quotas (quota -s).', 'Confira também: sistema remontado como somente leitura após erros (dmesg, mount | grep ro) e cotas (quota -s).', 'Comprueba también: sistema remontado en solo lectura tras errores (dmesg, mount | grep ro) y cuotas (quota -s).')[L], 11, 800, C['green'][1])
    return svg(W, H, b, title)


FIGS.update({'v4-ch06-layers': v4_ch06_layers, 'v4-ch06-mbrgpt': v4_ch06_mbrgpt, 'v4-ch06-lvm': v4_ch06_lvm, 'v4-ch06-fstab': v4_ch06_fstab, 'v4-ch06-trouble': v4_ch06_trouble})


# ---------------------------------------------------------------- Chapter 7: packages, services, processes
def v4_ch07_packages(L):
    title = T('How software gets onto a Linux server', 'Como o software chega a um servidor Linux', 'Cómo llega el software a un servidor Linux')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 240, 120, 'slate', 12) + text(150, 88, T('Repositories', 'Repositórios', 'Repositorios')[L], 14, 800, INK) + text(150, 112, T('distribution, vendor,', 'distribuição, fabricante,', 'distribución, fabricante,')[L], 10, 700, MUTED) + text(150, 128, T('internal mirror', 'espelho interno', 'réplica interna')[L], 10, 700, MUTED) + text(150, 158, T('signed with GPG keys', 'assinados com chaves GPG', 'firmados con claves GPG')[L], 10, 800, C['rose'][1])
    b += box(340, 60, 240, 120, 'blue', 12) + text(460, 88, T('High-level tool', 'Ferramenta de alto nível', 'Herramienta de alto nivel')[L], 14, 800, C['blue'][1]) + text(460, 114, 'apt · dnf · zypper', 12, 800, INK, mono=True) + text(460, 140, T('resolves dependencies,', 'resolve dependências,', 'resuelve dependencias,')[L], 10, 700, MUTED) + text(460, 156, T('downloads, verifies', 'baixa, verifica', 'descarga, verifica')[L], 10, 700, MUTED)
    b += box(650, 60, 240, 120, 'violet', 12) + text(770, 88, T('Low-level tool', 'Ferramenta de baixo nível', 'Herramienta de bajo nivel')[L], 14, 800, C['violet'][1]) + text(770, 114, 'dpkg · rpm', 12, 800, INK, mono=True) + text(770, 140, T('installs one package file,', 'instala um arquivo de pacote,', 'instala un archivo de paquete,')[L], 10, 700, MUTED) + text(770, 156, T('keeps the database', 'mantém o banco de dados', 'mantiene la base de datos')[L], 10, 700, MUTED)
    b += arrow(272, 120, 338, 120) + arrow(582, 120, 648, 120)
    rows = [(T('Task', 'Tarefa', 'Tarea'), 'Debian / Ubuntu', 'RHEL / Rocky / Fedora'),
            (T('Refresh the package lists', 'Atualizar as listas de pacotes', 'Actualizar las listas de paquetes'), 'apt update', T('(automatic) dnf check-update', '(automático) dnf check-update', '(automático) dnf check-update')),
            (T('Install / remove', 'Instalar / remover', 'Instalar / quitar'), 'apt install nginx · apt remove', 'dnf install nginx · dnf remove'),
            (T('Upgrade everything', 'Atualizar tudo', 'Actualizar todo'), 'apt upgrade · apt full-upgrade', 'dnf upgrade'),
            (T('Search / show details', 'Buscar / ver detalhes', 'Buscar / ver detalles'), 'apt search · apt show', 'dnf search · dnf info'),
            (T('Which package owns a file?', 'Qual pacote tem o arquivo?', '¿Qué paquete tiene el archivo?'), 'dpkg -S /usr/bin/tail', 'rpm -qf /usr/bin/tail · dnf provides'),
            (T('List a package\'s files', 'Listar os arquivos de um pacote', 'Listar los archivos de un paquete'), 'dpkg -L coreutils', 'rpm -ql coreutils'),
            (T('Install a local file', 'Instalar um arquivo local', 'Instalar un archivo local'), 'apt install ./app.deb', 'dnf install ./app.rpm'),
            (T('Hold a version', 'Fixar uma versão', 'Fijar una versión'), 'apt-mark hold pkg', 'dnf versionlock add pkg')]
    for i, r in enumerate(rows):
        y = 210 + i * 28
        hdr = i == 0
        if i % 2 == 1: b += f"<rect x='30' y='{y - 18}' width='860' height='28' fill='{C['slate'][0]}'/>"
        for j, (x, cell) in enumerate(zip((40, 300, 610), r)):
            s = cell if isinstance(cell, str) else cell[L]
            b += text(x, y, s, 11 if not hdr else 12, 800 if hdr or j == 0 else 700, INK if j == 0 or hdr else C['blue'][1] if j == 1 else C['violet'][1], anchor='start', mono=(j > 0 and not hdr))
    return svg(W, H, b, title)


def v4_ch07_unit(L):
    title = T('A systemd service unit and its states', 'Uma unidade de serviço do systemd e seus estados', 'Una unidad de servicio de systemd y sus estados')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    lines = [('[Unit]', 'violet', ''), ('Description=Shop API', 'violet', T('shown in status output', 'aparece no status', 'aparece en el estado')), ('After=network-online.target', 'violet', T('start order', 'ordem de partida', 'orden de arranque')), ('Wants=network-online.target', 'violet', T('soft dependency', 'dependência fraca', 'dependencia débil')),
             ('[Service]', 'blue', ''), ('ExecStart=/opt/shop/api --port 8080', 'blue', T('the command', 'o comando', 'el comando')), ('User=shop', 'blue', T('least privilege', 'menor privilégio', 'mínimo privilegio')), ('Restart=on-failure', 'blue', T('self-healing', 'autorrecuperação', 'autorreparación')), ('Environment=APP_ENV=prod', 'blue', ''),
             ('[Install]', 'green', ''), ('WantedBy=multi-user.target', 'green', T('used by enable', 'usado pelo enable', 'lo usa enable'))]
    b += f"<rect x='30' y='56' width='480' height='{len(lines) * 30 + 20}' rx='10' fill='#0f172a'/>"
    for i, (ln, c, note) in enumerate(lines):
        y = 82 + i * 30
        b += text(48, y, ln, 12, 700, '#e2e8f0' if not ln.startswith('[') else C[c][0], anchor='start', mono=True)
        if note: b += text(500, y, '← ' + note[L], 10, 700, C[c][1], anchor='end') if False else text(520, y, note[L], 10, 800, C[c][1], anchor='start')
    b += text(760, 70, T('Two independent questions', 'Duas perguntas independentes', 'Dos preguntas independientes')[L], 13, 800, INK)
    b += box(650, 86, 240, 120, 'green', 10) + text(770, 110, T('Running now?', 'Rodando agora?', '¿En marcha ahora?')[L], 13, 800, C['green'][1]) + text(770, 134, 'active / inactive / failed', 10, 800, INK, mono=True) + text(770, 158, 'systemctl start | stop', 10, 700, MUTED, mono=True) + text(770, 176, 'systemctl restart | reload', 10, 700, MUTED, mono=True)
    b += box(650, 220, 240, 120, 'amber', 10) + text(770, 244, T('Start at boot?', 'Inicia no boot?', '¿Arranca al iniciar?')[L], 13, 800, C['amber'][1]) + text(770, 268, 'enabled / disabled / masked', 10, 800, INK, mono=True) + text(770, 292, 'systemctl enable | disable', 10, 700, MUTED, mono=True) + text(770, 310, 'systemctl enable --now', 10, 700, MUTED, mono=True)
    b += box(30, 400, 860, 40, 'slate', 8) + text(460, 425, T('Vendor units: /usr/lib/systemd/system · your units and overrides: /etc/systemd/system · after editing: systemctl daemon-reload', 'Unidades do fornecedor: /usr/lib/systemd/system · suas unidades e substituições: /etc/systemd/system · depois de editar: systemctl daemon-reload', 'Unidades del proveedor: /usr/lib/systemd/system · tus unidades y modificaciones: /etc/systemd/system · tras editar: systemctl daemon-reload')[L], 10, 800, INK)
    b += box(650, 354, 240, 36, 'rose', 8) + text(770, 377, T('mask = cannot start at all', 'mask = não inicia de jeito nenhum', 'mask = no puede arrancar en absoluto')[L], 10, 800, C['rose'][1])
    return svg(W, H, b, title)


def v4_ch07_proc(L):
    title = T('Process states and common signals', 'Estados de processo e sinais comuns', 'Estados de proceso y señales habituales')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    st = [('R', 'green', T('Running or ready to run', 'Rodando ou pronto para rodar', 'En ejecución o lista para ejecutarse')), ('S', 'blue', T('Sleeping: waiting for an event (most processes)', 'Dormindo: esperando um evento (a maioria)', 'Durmiendo: esperando un evento (la mayoría)')),
          ('D', 'amber', T('Uninterruptible sleep: waiting for disk or network I/O; cannot be killed', 'Sono ininterruptível: esperando E/S de disco ou rede; não pode ser morto', 'Sueño ininterrumpible: espera E/S de disco o red; no se puede matar')), ('T', 'violet', T('Stopped (Ctrl+Z or SIGSTOP)', 'Parado (Ctrl+Z ou SIGSTOP)', 'Detenido (Ctrl+Z o SIGSTOP)')),
          ('Z', 'rose', T('Zombie: finished, waiting for its parent to collect the exit status', 'Zumbi: terminou, esperando o pai recolher o status de saída', 'Zombi: terminó, espera a que su padre recoja el estado de salida'))]
    b += text(230, 64, T('STAT column in ps / S column in top', 'Coluna STAT no ps / coluna S no top', 'Columna STAT en ps / columna S en top')[L], 12, 800, INK)
    for i, (s, c, d) in enumerate(st):
        y = 78 + i * 62
        b += box(30, y, 52, 50, c, 8) + text(56, y + 33, s, 20, 800, C[c][1], mono=True) + text(96, y + 30, d[L], 11, 700, INK, anchor='start', wrapn=46)
    b += text(690, 64, T('Signals (kill -SIGNAL PID)', 'Sinais (kill -SINAL PID)', 'Señales (kill -SEÑAL PID)')[L], 12, 800, INK)
    sg = [('1  SIGHUP', T('reload configuration (many daemons)', 'recarregar a configuração (muitos daemons)', 'recargar la configuración (muchos demonios)')), ('2  SIGINT', T('interrupt (Ctrl+C)', 'interromper (Ctrl+C)', 'interrumpir (Ctrl+C)')), ('9  SIGKILL', T('kill at once; cannot be caught or cleaned up', 'matar na hora; não pode ser tratado', 'matar al instante; no se puede capturar')),
          ('15 SIGTERM', T('please stop (default); lets the program clean up', 'por favor pare (padrão); deixa o programa se limpar', 'por favor, para (predeterminada); deja que el programa limpie')), ('18 SIGCONT', T('continue a stopped process', 'continuar um processo parado', 'continuar un proceso detenido')), ('19 SIGSTOP', T('pause; cannot be caught', 'pausar; não pode ser tratado', 'pausar; no se puede capturar'))]
    for i, (s, d) in enumerate(sg):
        y = 82 + i * 50
        b += box(480, y, 410, 42, 'slate', 8) + text(494, y + 27, s, 12, 800, C['blue'][1], anchor='start', mono=True) + text(624, y + 27, d[L], 10, 700, INK, anchor='start', wrapn=42)
    b += text(W / 2, 410, T('Try SIGTERM first and wait; use SIGKILL only if the process ignores it. A zombie disappears when its parent reaps it or exits.', 'Tente o SIGTERM primeiro e espere; use o SIGKILL só se o processo o ignorar. Um zumbi some quando o pai o recolhe ou termina.', 'Prueba primero SIGTERM y espera; usa SIGKILL solo si el proceso lo ignora. Un zombi desaparece cuando su padre lo recoge o termina.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch07_logs(L):
    title = T('Where Linux logs go', 'Para onde vão os logs do Linux', 'Adónde van los registros de Linux')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    src = [T('Kernel', 'Kernel', 'Kernel'), T('systemd services (stdout/stderr)', 'Serviços do systemd (stdout/stderr)', 'Servicios de systemd (stdout/stderr)'), T('Programs using syslog()', 'Programas que usam syslog()', 'Programas que usan syslog()')]
    for i, s in enumerate(src):
        b += box(30, 70 + i * 70, 230, 54, 'slate', 10) + text(145, 102 + i * 70, s[L], 11, 800, INK, wrapn=26) + arrow(262, 97 + i * 70, 338, 150)
    b += box(340, 100, 230, 100, 'blue', 12) + text(455, 132, 'systemd-journald', 13, 800, C['blue'][1], mono=True) + text(455, 156, T('structured, indexed journal', 'diário estruturado e indexado', 'diario estructurado e indexado')[L], 10, 700, INK) + text(455, 176, '/var/log/journal', 10, 700, MUTED, mono=True)
    b += box(340, 250, 230, 80, 'violet', 12) + text(455, 280, 'rsyslog', 13, 800, C['violet'][1], mono=True) + text(455, 304, T('text files, remote forwarding', 'arquivos de texto, envio remoto', 'archivos de texto, reenvío remoto')[L], 10, 700, INK)
    b += arrow(455, 202, 455, 248)
    b += box(640, 70, 250, 110, 'teal', 12) + text(765, 98, 'journalctl', 13, 800, C['teal'][1], mono=True)
    for i, c in enumerate(['-u nginx --since "1 hour ago"', '-p err -b', '-f']):
        b += text(765, 124 + i * 18, c, 10, 700, INK, mono=True)
    b += arrow(572, 140, 638, 125)
    b += box(640, 210, 250, 110, 'amber', 12) + text(765, 236, '/var/log/*', 13, 800, C['amber'][1], mono=True)
    for i, c in enumerate(['syslog · messages', 'auth.log · secure', T('app logs (nginx/…)', 'logs de apps (nginx/…)', 'registros de apps (nginx/…)')]):
        b += text(765, 262 + i * 18, c if isinstance(c, str) else c[L], 10, 700, INK, mono=isinstance(c, str))
    b += arrow(572, 290, 638, 265)
    b += box(640, 336, 250, 50, 'green', 10) + text(765, 358, 'logrotate', 12, 800, C['green'][1], mono=True) + text(765, 375, T('rotate, compress, delete old', 'rotaciona, comprime, apaga os antigos', 'rota, comprime, borra los antiguos')[L], 10, 700, INK)
    b += arrow(765, 322, 765, 334)
    b += text(W / 2, 408, T('Send logs off the server too (to a SIEM or log service): an attacker who gets root can edit local logs.', 'Envie os logs também para fora do servidor (para um SIEM ou serviço de logs): um atacante que vira root pode editar os logs locais.', 'Envía también los registros fuera del servidor (a un SIEM o servicio de registros): un atacante con root puede editar los registros locales.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch07_sched(L):
    title = T('Scheduling work: cron, systemd timers and at', 'Agendando tarefas: cron, timers do systemd e at', 'Programar tareas: cron, temporizadores de systemd y at')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 420, 180, 'amber', 12) + text(240, 86, 'cron', 15, 800, C['amber'][1], mono=True)
    b += text(240, 118, '30  2  *  *  1-5   /usr/local/bin/backup.sh', 13, 800, INK, mono=True)
    for i, (f, d) in enumerate([('30', T('minute', 'minuto', 'minuto')), ('2', T('hour', 'hora', 'hora')), ('*', T('day of month', 'dia do mês', 'día del mes')), ('*', T('month', 'mês', 'mes')), ('1-5', T('weekday (Mon–Fri)', 'dia da semana (seg–sex)', 'día de la semana (lun–vie)'))]):
        b += text(60 + i * 82, 146, f, 12, 800, C['amber'][1], mono=True) + text(60 + i * 82, 164, d[L], 9, 700, MUTED, wrapn=14)
    b += text(240, 212, T('crontab -e (per user) · /etc/crontab · /etc/cron.d/ · /etc/cron.daily/', 'crontab -e (por usuário) · /etc/crontab · /etc/cron.d/ · /etc/cron.daily/', 'crontab -e (por usuario) · /etc/crontab · /etc/cron.d/ · /etc/cron.daily/')[L], 10, 700, INK)
    b += box(470, 60, 420, 180, 'blue', 12) + text(680, 86, T('systemd timer', 'timer do systemd', 'temporizador de systemd')[L], 15, 800, C['blue'][1])
    for i, ln in enumerate(['[Timer]', 'OnCalendar=Mon..Fri 02:30', 'Persistent=true', 'RandomizedDelaySec=10min']):
        b += text(500, 116 + i * 20, ln, 12, 700, INK, anchor='start', mono=True)
    b += text(680, 212, T('runs a .service of the same name · logs in the journal', 'executa um .service com o mesmo nome · logs no journal', 'ejecuta un .service con el mismo nombre · registros en el journal')[L], 10, 700, INK)
    b += box(30, 262, 420, 80, 'violet', 12) + text(240, 290, 'at  ·  batch', 14, 800, C['violet'][1], mono=True) + text(240, 316, T('once only: echo "reboot" | at 03:00 tomorrow', 'uma vez só: echo "reboot" | at 03:00 tomorrow', 'una sola vez: echo "reboot" | at 03:00 tomorrow')[L], 10, 700, INK, mono=False)
    b += box(470, 262, 420, 80, 'green', 12) + text(680, 288, T('Why timers?', 'Por que timers?', '¿Por qué temporizadores?')[L], 13, 800, C['green'][1]) + text(680, 312, T('missed runs caught up (Persistent), journal logs,', 'execuções perdidas recuperadas (Persistent), logs no journal,', 'ejecuciones perdidas recuperadas (Persistent), registros en el journal,')[L], 10, 700, INK) + text(680, 328, T('dependencies, resource limits, systemctl list-timers', 'dependências, limites de recursos, systemctl list-timers', 'dependencias, límites de recursos, systemctl list-timers')[L], 10, 700, INK)
    b += text(W / 2, 376, T('Test calendar expressions with: systemd-analyze calendar "Mon..Fri 02:30"', 'Teste expressões de calendário com: systemd-analyze calendar "Mon..Fri 02:30"', 'Prueba expresiones de calendario con: systemd-analyze calendar "Mon..Fri 02:30"')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v4-ch07-packages': v4_ch07_packages, 'v4-ch07-unit': v4_ch07_unit, 'v4-ch07-proc': v4_ch07_proc, 'v4-ch07-logs': v4_ch07_logs, 'v4-ch07-sched': v4_ch07_sched})


# ---------- Chapter 8: users, groups, permissions ----------
def v4_ch08_accounts(L):
    title = T('Account files: /etc/passwd, /etc/shadow and /etc/group', 'Arquivos de contas: /etc/passwd, /etc/shadow e /etc/group', 'Archivos de cuentas: /etc/passwd, /etc/shadow y /etc/group')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    rows = [
        ('/etc/passwd', 'blue', 'ana:x:1001:1001:Ana Lima:/home/ana:/bin/bash',
         [('ana', T('user name', 'nome do usuário', 'nombre de usuario')), ('x', T('password is in shadow', 'senha fica no shadow', 'contraseña en shadow')), ('1001', 'UID'), ('1001', T('primary GID', 'GID primário', 'GID primario')), ('Ana Lima', T('comment (GECOS)', 'comentário (GECOS)', 'comentario (GECOS)')), ('/home/ana', T('home directory', 'diretório pessoal', 'directorio personal')), ('/bin/bash', T('login shell', 'shell de login', 'shell de inicio'))],
         T('readable by everyone (644)', 'legível por todos (644)', 'legible por todos (644)')),
        ('/etc/shadow', 'rose', 'ana:$y$j9T$…:20440:1:90:14:7::',
         [('ana', T('user name', 'nome do usuário', 'nombre de usuario')), ('$y$…', T('password hash (! or * = locked)', 'hash da senha (! ou * = bloqueada)', 'hash (! o * = bloqueada)')), ('20440', T('last change (days since 1970)', 'última troca (dias desde 1970)', 'último cambio (días desde 1970)')), ('1', T('min days', 'mín. de dias', 'mín. de días')), ('90', T('max days', 'máx. de dias', 'máx. de días')), ('14', T('warn days', 'dias de aviso', 'días de aviso')), ('7', T('inactive days', 'dias de inatividade', 'días de inactividad'))],
         T('root only (640 or 000) · change with passwd and chage', 'só root (640 ou 000) · mude com passwd e chage', 'solo root (640 o 000) · cambia con passwd y chage')),
        ('/etc/group', 'teal', 'devs:x:2000:ana,bruno',
         [('devs', T('group name', 'nome do grupo', 'nombre del grupo')), ('x', T('password (gshadow)', 'senha (gshadow)', 'contraseña (gshadow)')), ('2000', 'GID'), ('ana,bruno', T('supplementary members', 'membros suplementares', 'miembros suplementarios'))],
         T('a user\'s primary group is set in passwd, not listed here', 'o grupo primário vem do passwd, não aparece aqui', 'el grupo primario viene de passwd, no aparece aquí')),
    ]
    y = 56
    for name, col, line, parts, note in rows:
        b += box(24, y, 872, 124, col, 12)
        b += text(40, y + 26, name, 14, 800, C[col][1], anchor='start', mono=True)
        b += text(880, y + 26, note[L], 10, 700, MUTED, anchor='end')
        b += text(W / 2, y + 56, line, 14, 800, INK, mono=True)
        n = len(parts); step = 840 / n
        for i, (f, d) in enumerate(parts):
            cx = 40 + step * i + step / 2
            b += text(cx, y + 84, f, 11, 800, C[col][1], mono=True)
            b += text(cx, y + 102, d[L] if isinstance(d, dict) else d, 9, 700, INK, wrapn=18)
        y += 136
    return svg(W, H, b, title)


def v4_ch08_perms(L):
    title = T('Reading permissions: symbolic and octal', 'Lendo permissões: simbólica e octal', 'Leer permisos: simbólico y octal')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += text(W / 2, 74, '-rwxr-x---  1  ana  devs  4096  report.sh', 18, 800, INK, mono=True)
    groups = [('-', T('type: - file, d dir, l link', 'tipo: - arquivo, d dir, l link', 'tipo: - archivo, d dir, l enlace'), 'slate', 30, 112),
              ('rwx', T('owner (u) = 4+2+1 = 7', 'dono (u) = 4+2+1 = 7', 'propietario (u) = 4+2+1 = 7'), 'blue', 152, 190),
              ('r-x', T('group (g) = 4+0+1 = 5', 'grupo (g) = 4+0+1 = 5', 'grupo (g) = 4+0+1 = 5'), 'teal', 352, 190),
              ('---', T('others (o) = 0', 'outros (o) = 0', 'otros (o) = 0'), 'amber', 552, 190)]
    for f, d, col, x, w in groups:
        b += box(x, 104, w, 90, col, 10) + text(x + w / 2, 140, f, 22, 800, C[col][1], mono=True) + text(x + w / 2, 168, d[L], 10, 700, INK, wrapn=(16 if w < 150 else 34))
    b += box(752, 104, 138, 90, 'violet', 10) + text(821, 140, '750', 24, 800, C['violet'][1], mono=True) + text(821, 172, T('octal mode', 'modo octal', 'modo octal')[L], 10, 700, INK)
    b += box(30, 214, 420, 186, 'slate', 12) + text(240, 240, T('What r, w and x mean', 'O que r, w e x significam', 'Qué significan r, w y x')[L], 13, 800, INK)
    tbl = [('', T('file', 'arquivo', 'archivo'), T('directory', 'diretório', 'directorio')),
           ('r = 4', T('read contents', 'ler conteúdo', 'leer contenido'), T('list names (ls)', 'listar nomes (ls)', 'listar nombres (ls)')),
           ('w = 2', T('change contents', 'alterar conteúdo', 'cambiar contenido'), T('create, delete, rename', 'criar, apagar, renomear', 'crear, borrar, renombrar')),
           ('x = 1', T('run as program', 'executar', 'ejecutar'), T('enter (cd), reach files', 'entrar (cd), acessar arquivos', 'entrar (cd), acceder')),]
    for i, (k, f, d) in enumerate(tbl):
        yy = 268 + i * 30
        b += text(80, yy, k, 11, 800, C['violet'][1], mono=True) + text(210, yy, f[L] if isinstance(f, dict) else f, 10, 700 if i else 800, INK) + text(360, yy, d[L] if isinstance(d, dict) else d, 10, 700 if i else 800, INK)
    b += box(470, 214, 420, 186, 'green', 12) + text(680, 240, T('Changing them', 'Alterando', 'Cambiarlos')[L], 13, 800, C['green'][1])
    for i, (c, d) in enumerate([('chmod 750 report.sh', T('set exactly', 'definir exatamente', 'fijar exactamente')), ('chmod g+w,o-r notes.txt', T('add / remove bits', 'somar / tirar bits', 'añadir / quitar bits')), ('chmod -R u=rwX,go= dir/', T('X: x for dirs only', 'X: x só para dirs', 'X: x solo para dirs')), ('chown ana:devs report.sh', T('owner and group', 'dono e grupo', 'propietario y grupo')), ('umask 027 → 640 / 750', T('defaults for new files', 'padrão de novos arquivos', 'valores para archivos nuevos'))]):
        yy = 270 + i * 26
        b += text(490, yy, c, 11, 800, INK, anchor='start', mono=True) + text(874, yy, d[L], 9, 700, MUTED, anchor='end')
    return svg(W, H, b, title)


def v4_ch08_special(L):
    title = T('Special permission bits: SUID, SGID and sticky', 'Bits especiais: SUID, SGID e sticky', 'Bits especiales: SUID, SGID y sticky')[L]
    W, H = 920, 360; b = text(W / 2, 30, title, 19, 700)
    cols = [('SUID', '4', 'rose', '-rwsr-xr-x  /usr/bin/passwd', T('On a program: runs with the file owner\'s rights (often root). Audit them: find / -perm -4000', 'Num programa: roda com os direitos do dono do arquivo (muitas vezes root). Audite: find / -perm -4000', 'En un programa: se ejecuta con los derechos del propietario (a menudo root). Audítalos: find / -perm -4000'), 'chmod u+s · chmod 4755'),
            ('SGID', '2', 'teal', 'drwxrws---  /srv/projects', T('On a directory: new files inherit the directory\'s group, so a team shares files. On a program: runs with the file group.', 'Num diretório: arquivos novos herdam o grupo do diretório, e a equipe compartilha. Num programa: roda com o grupo do arquivo.', 'En un directorio: los archivos nuevos heredan su grupo y el equipo comparte. En un programa: se ejecuta con el grupo del archivo.'), 'chmod g+s · chmod 2770'),
            ('sticky', '1', 'amber', 'drwxrwxrwt  /tmp', T('On a shared directory: only a file\'s owner (or root) can delete or rename it, even though everyone can write.', 'Num diretório compartilhado: só o dono do arquivo (ou root) pode apagá-lo ou renomeá-lo, mesmo com todos podendo gravar.', 'En un directorio compartido: solo el propietario (o root) puede borrar o renombrar el archivo, aunque todos escriban.'), 'chmod +t · chmod 1777')]
    for i, (n, o, col, ex, d, cmd) in enumerate(cols):
        x = 24 + i * 296
        b += box(x, 56, 280, 250, col, 12)
        b += text(x + 140, 86, n, 18, 800, C[col][1]) + text(x + 140, 108, T('octal digit', 'dígito octal', 'dígito octal')[L] + ' ' + o, 11, 700, MUTED)
        b += text(x + 140, 140, ex, 11, 800, INK, mono=True)
        b += text(x + 140, 176, d[L], 10, 700, INK, wrapn=40)
        b += text(x + 140, 286, cmd, 11, 800, C[col][1], mono=True)
    b += text(W / 2, 334, T('Capital S: SUID/SGID set without the matching x, usually a mistake. Capital T: sticky set, others have no x.', 'S maiúsculo: SUID/SGID sem o x correspondente, geralmente um erro. T maiúsculo: sticky ligado, outros sem x.', 'S mayúscula: SUID/SGID sin la x correspondiente, normalmente un error. T mayúscula: sticky activo, otros sin x.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch08_sudo(L):
    title = T('sudo: who may run what, as whom', 'sudo: quem pode executar o quê, como quem', 'sudo: quién puede ejecutar qué y como quién')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    b += text(W / 2, 80, '%webops  ALL=(root)  /usr/bin/systemctl restart nginx', 17, 800, INK, mono=True)
    parts = [('%webops', T('who: user, or %group', 'quem: usuário ou %grupo', 'quién: usuario o %grupo'), 'blue', 110),
             ('ALL', T('on which hosts', 'em quais hosts', 'en qué equipos'), 'slate', 290),
             ('(root)', T('run as which user', 'executar como qual usuário', 'ejecutar como qué usuario'), 'violet', 410),
             ('/usr/bin/systemctl restart nginx', T('which commands (full paths)', 'quais comandos (caminhos completos)', 'qué comandos (rutas completas)'), 'green', 680)]
    for f, d, col, cx in parts:
        b += text(cx, 112, f, 12, 800, C[col][1], mono=True) + text(cx, 132, d[L], 10, 700, INK, wrapn=24)
    b += box(30, 162, 420, 186, 'teal', 12) + text(240, 188, T('Good practice', 'Boas práticas', 'Buenas prácticas')[L], 13, 800, C['teal'][1])
    for i, t in enumerate([T('Edit only with visudo (syntax check)', 'Edite só com visudo (verifica a sintaxe)', 'Edita solo con visudo (comprueba la sintaxis)'), T('Drop-in files in /etc/sudoers.d/', 'Arquivos em /etc/sudoers.d/', 'Archivos en /etc/sudoers.d/'), T('Grant groups, not individuals', 'Conceda a grupos, não a pessoas', 'Concede a grupos, no a personas'), T('List exact commands; avoid ALL', 'Liste comandos exatos; evite ALL', 'Lista comandos exactos; evita ALL'), T('sudo -l shows what you may run', 'sudo -l mostra o que você pode executar', 'sudo -l muestra lo que puedes ejecutar'), T('Every use is logged (auth.log / secure)', 'Todo uso fica no log (auth.log / secure)', 'Todo uso queda registrado (auth.log / secure)')]):
        b += text(50, 216 + i * 22, '• ' + t[L], 11, 700, INK, anchor='start')
    b += box(470, 162, 420, 186, 'rose', 12) + text(680, 188, T('Watch out', 'Cuidado', 'Cuidado')[L], 13, 800, C['rose'][1])
    for i, t in enumerate([T('NOPASSWD: anyone at the keyboard is root', 'NOPASSWD: quem estiver no teclado vira root', 'NOPASSWD: quien esté al teclado es root'), T('Editors, less, find, tar can open a shell', 'Editores, less, find, tar abrem um shell', 'Editores, less, find, tar abren una shell'), T('  → use sudoedit for file editing', '  → use sudoedit para editar arquivos', '  → usa sudoedit para editar archivos'), T('Wildcards in commands are easy to abuse', 'Curingas em comandos são fáceis de abusar', 'Los comodines son fáciles de abusar'), T('su - root shares one password: avoid', 'su - root compartilha uma senha: evite', 'su - root comparte una contraseña: evítalo'), T('A broken sudoers file locks everyone out', 'Um sudoers quebrado tranca todo mundo', 'Un sudoers roto deja a todos fuera')]):
        b += text(490, 216 + i * 22, ('• ' if not t[L].startswith('  ') else '') + t[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v4_ch08_acl(L):
    title = T('How Linux decides: owner, ACLs, group, others', 'Como o Linux decide: dono, ACLs, grupo, outros', 'Cómo decide Linux: propietario, ACL, grupo, otros')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [(T('root?', 'root?', '¿root?'), T('allowed (almost always)', 'permitido (quase sempre)', 'permitido (casi siempre)'), 'slate'),
             (T('owner?', 'dono?', '¿propietario?'), T('use owner bits only', 'usa só os bits do dono', 'usa solo los bits del propietario'), 'blue'),
             (T('named user ACL?', 'ACL de usuário?', '¿ACL de usuario?'), T('that entry ∧ mask', 'essa entrada ∧ máscara', 'esa entrada ∧ máscara'), 'violet'),
             (T('in owning or ACL group?', 'no grupo dono ou de ACL?', '¿en grupo propietario o de ACL?'), T('group entries ∧ mask', 'entradas de grupo ∧ máscara', 'entradas de grupo ∧ máscara'), 'teal'),
             (T('everyone else', 'todos os outros', 'todos los demás'), T('use other bits', 'usa os bits de outros', 'usa los bits de otros'), 'amber')]
    for i, (q, a, col) in enumerate(steps):
        y = 58 + i * 64
        b += box(30, y, 230, 48, col, 10) + text(145, y + 29, q[L], 12, 800, C[col][1])
        b += arrow(262, y + 24, 300, y + 24) + text(306, y + 29, a[L], 11, 700, INK, anchor='start')
        if i < 4: b += arrow(145, y + 48, 145, y + 64)
    b += text(145, 400, T('first match wins: checking stops there', 'a primeira correspondência vence', 'gana la primera coincidencia')[L], 10, 700, MUTED)
    b += box(520, 58, 376, 300, 'slate', 12) + text(708, 84, '$ getfacl report.csv', 12, 800, INK, mono=True)
    for i, ln in enumerate(['# owner: ana', '# group: finance', 'user::rw-', 'user:bruno:rw-', 'group::r--', 'group:audit:r--', 'mask::rw-', 'other::---']):
        b += text(550, 116 + i * 22, ln, 12, 700, C['violet'][1] if ':' in ln and not ln.startswith('#') and ('bruno' in ln or 'audit' in ln or 'mask' in ln) else INK, anchor='start', mono=True)
    b += text(708, 300, 'setfacl -m u:bruno:rw report.csv', 11, 800, C['green'][1], mono=True)
    b += text(708, 322, T('ls shows a + : -rw-rw----+', 'o ls mostra um + : -rw-rw----+', 'ls muestra un + : -rw-rw----+')[L], 10, 700, MUTED)
    b += text(708, 342, T('SELinux / AppArmor can still deny after this', 'SELinux / AppArmor ainda podem negar depois', 'SELinux / AppArmor aún pueden denegar después')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v4-ch08-accounts': v4_ch08_accounts, 'v4-ch08-perms': v4_ch08_perms, 'v4-ch08-special': v4_ch08_special, 'v4-ch08-sudo': v4_ch08_sudo, 'v4-ch08-acl': v4_ch08_acl})


# ---------- Chapter 9: Linux networking and remote access ----------
def v4_ch09_ipcmds(L):
    title = T('The ip command and the tools it replaced', 'O comando ip e as ferramentas que ele substituiu', 'El comando ip y las herramientas que sustituyó')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('ip addr', 'ip -br addr · ip addr add 192.0.2.10/24 dev eth0', T('addresses', 'endereços', 'direcciones'), 'ifconfig', 'blue'),
            ('ip link', 'ip link set eth0 up · ip -s link', T('interfaces, state, counters', 'interfaces, estado, contadores', 'interfaces, estado, contadores'), 'ifconfig', 'teal'),
            ('ip route', 'ip route · ip route get 203.0.113.5', T('routing table, default gateway', 'tabela de rotas, gateway padrão', 'tabla de rutas, puerta de enlace'), 'route, netstat -r', 'violet'),
            ('ip neigh', 'ip neigh', T('ARP / neighbor cache', 'cache ARP / vizinhos', 'caché ARP / vecinos'), 'arp', 'amber'),
            ('ss', 'ss -tulpn · ss -tn state established', T('sockets: listening ports, connections', 'sockets: portas em escuta, conexões', 'sockets: puertos a la escucha, conexiones'), 'netstat', 'rose')]
    b += text(110, 64, T('modern', 'atual', 'actual')[L], 11, 800, MUTED) + text(450, 64, T('examples', 'exemplos', 'ejemplos')[L], 11, 800, MUTED) + text(820, 64, T('old tool (net-tools)', 'ferramenta antiga (net-tools)', 'herramienta antigua (net-tools)')[L], 11, 800, MUTED)
    for i, (c, ex, d, old, col) in enumerate(rows):
        y = 76 + i * 62
        b += box(30, y, 160, 50, col, 10) + text(110, y + 31, c, 15, 800, C[col][1], mono=True)
        b += text(210, y + 22, ex, 12, 700, INK, anchor='start', mono=True) + text(210, y + 42, d[L], 10, 700, MUTED, anchor='start')
        b += box(740, y, 160, 50, 'slate', 10) + text(820, y + 31, old, 12, 700, MUTED, mono=True)
    b += text(W / 2, 400, T('Changes made with ip are lost at reboot: make them permanent in NetworkManager, netplan or systemd-networkd.', 'Mudanças feitas com ip somem no reinício: torne-as permanentes no NetworkManager, netplan ou systemd-networkd.', 'Los cambios con ip se pierden al reiniciar: hazlos permanentes en NetworkManager, netplan o systemd-networkd.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v4_ch09_config(L):
    title = T('Who configures the network, and how names are resolved', 'Quem configura a rede e como os nomes são resolvidos', 'Quién configura la red y cómo se resuelven los nombres')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 56, 420, 340, 'blue', 12) + text(240, 82, T('Persistent configuration', 'Configuração persistente', 'Configuración persistente')[L], 14, 800, C['blue'][1])
    items = [('NetworkManager', 'nmcli · nmtui', T('RHEL family, desktops, many servers', 'família RHEL, desktops, muitos servidores', 'familia RHEL, escritorios, muchos servidores')),
             ('netplan', '/etc/netplan/*.yaml', T('Ubuntu: YAML that drives networkd or NetworkManager', 'Ubuntu: YAML que comanda o networkd ou o NetworkManager', 'Ubuntu: YAML que controla networkd o NetworkManager')),
             ('systemd-networkd', '/etc/systemd/network/*.network', T('lightweight, common in cloud images and containers', 'leve, comum em imagens de nuvem e contêineres', 'ligero, habitual en imágenes de nube y contenedores')),
             ('cloud-init', T('first boot', 'primeiro boot', 'primer arranque'), T('cloud VMs: writes the config from metadata', 'VMs de nuvem: grava a config a partir dos metadados', 'VM de nube: escribe la config desde los metadatos'))]
    for i, (n, f, d) in enumerate(items):
        y = 104 + i * 70
        b += box(50, y, 380, 58, 'slate', 10) + text(66, y + 22, n, 13, 800, INK, anchor='start') + text(414, y + 22, f if isinstance(f, str) else f[L], 10, 700, C['blue'][1], anchor='end', mono=isinstance(f, str)) + text(66, y + 44, d[L], 10, 700, MUTED, anchor='start')
    b += box(470, 56, 420, 340, 'teal', 12) + text(680, 82, T('Resolving www.example.com', 'Resolvendo www.example.com', 'Resolver www.example.com')[L], 14, 800, C['teal'][1])
    chain = [(T('application (curl, ssh…)', 'aplicação (curl, ssh…)', 'aplicación (curl, ssh…)'), ''),
             ('/etc/nsswitch.conf', 'hosts: files dns'),
             ('/etc/hosts', T('static entries first', 'entradas fixas primeiro', 'entradas fijas primero')),
             ('systemd-resolved', '127.0.0.53 · resolvectl'),
             (T('DNS server', 'servidor DNS', 'servidor DNS'), '192.168.10.53')]
    for i, (n, d) in enumerate(chain):
        y = 100 + i * 56
        b += box(510, y, 340, 40, 'slate', 10) + text(526, y + 25, n if isinstance(n, str) else n[L], 12, 800, INK, anchor='start', mono=isinstance(n, str) and n.startswith('/')) + text(834, y + 25, d if isinstance(d, str) else d[L], 10, 700, C['teal'][1], anchor='end', mono=isinstance(d, str))
        if i < 4: b += arrow(680, y + 40, 680, y + 56)
    b += text(680, 384, T('/etc/resolv.conf often just points to 127.0.0.53', '/etc/resolv.conf muitas vezes só aponta para 127.0.0.53', '/etc/resolv.conf a menudo solo apunta a 127.0.0.53')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch09_firewall(L):
    title = T('Linux firewalls: front ends over netfilter', 'Firewalls no Linux: interfaces sobre o netfilter', 'Cortafuegos en Linux: interfaces sobre netfilter')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 56, 270, 120, 'blue', 12) + text(165, 84, 'firewalld', 15, 800, C['blue'][1]) + text(165, 108, 'firewall-cmd', 12, 700, INK, mono=True) + text(165, 132, T('zones and services', 'zonas e serviços', 'zonas y servicios')[L], 10, 700, MUTED) + text(165, 152, T('RHEL family, SUSE', 'família RHEL, SUSE', 'familia RHEL, SUSE')[L], 10, 700, MUTED)
    b += box(325, 56, 270, 120, 'teal', 12) + text(460, 84, 'ufw', 15, 800, C['teal'][1]) + text(460, 108, 'ufw allow 22/tcp', 12, 700, INK, mono=True) + text(460, 132, T('simple rules', 'regras simples', 'reglas sencillas')[L], 10, 700, MUTED) + text(460, 152, 'Ubuntu, Debian', 10, 700, MUTED)
    b += box(620, 56, 270, 120, 'slate', 12) + text(755, 84, 'iptables', 15, 800, INK) + text(755, 108, 'iptables -L -n -v', 12, 700, INK, mono=True) + text(755, 132, T('legacy syntax', 'sintaxe legada', 'sintaxis heredada')[L], 10, 700, MUTED) + text(755, 152, T('often iptables-nft now', 'hoje muitas vezes iptables-nft', 'hoy a menudo iptables-nft')[L], 10, 700, MUTED)
    for x in (165, 460, 755): b += arrow(x, 176, x, 206)
    b += box(30, 206, 860, 64, 'violet', 12) + text(W / 2, 232, 'nftables  ·  nft list ruleset', 15, 800, C['violet'][1], mono=False) + text(W / 2, 254, T('tables → chains (input, forward, output) → rules: match, then accept / drop / reject', 'tabelas → chains (input, forward, output) → regras: casar e então accept / drop / reject', 'tablas → cadenas (input, forward, output) → reglas: coincidir y luego accept / drop / reject')[L], 11, 700, INK)
    b += arrow(W / 2, 270, W / 2, 296)
    b += box(30, 296, 860, 56, 'amber', 12) + text(W / 2, 322, T('netfilter in the Linux kernel', 'netfilter no kernel Linux', 'netfilter en el kernel de Linux')[L], 14, 800, C['amber'][1]) + text(W / 2, 342, T('checks every packet against the loaded rules', 'confere cada pacote contra as regras carregadas', 'compara cada paquete con las reglas cargadas')[L], 10, 700, INK)
    b += text(W / 2, 382, T('Use one front end per server. Runtime changes vanish on reload: use --permanent (firewalld) or save the ruleset.', 'Use uma interface por servidor. Mudanças em tempo de execução somem no reload: use --permanent (firewalld) ou salve as regras.', 'Usa una sola interfaz por servidor. Los cambios en caliente se pierden al recargar: usa --permanent (firewalld) o guarda las reglas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch09_ssh(L):
    title = T('SSH key authentication and server hardening', 'Autenticação por chave SSH e fortalecimento do servidor', 'Autenticación por clave SSH y bastionado del servidor')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 56, 300, 200, 'blue', 12) + text(180, 82, T('Your computer', 'Seu computador', 'Tu equipo')[L], 14, 800, C['blue'][1])
    for i, ln in enumerate(['ssh-keygen -t ed25519', '~/.ssh/id_ed25519', '~/.ssh/id_ed25519.pub', '~/.ssh/config']):
        b += text(50, 114 + i * 26, ln, 12, 700, INK, anchor='start', mono=True)
    b += text(180, 226, T('private key: never leaves, passphrase-protected', 'chave privada: nunca sai, protegida por senha', 'clave privada: nunca sale, con frase de paso')[L], 9, 700, C['rose'][1], wrapn=40)
    b += box(590, 56, 300, 200, 'teal', 12) + text(740, 82, T('Server', 'Servidor', 'Servidor')[L], 14, 800, C['teal'][1])
    for i, ln in enumerate(['~/.ssh/authorized_keys', T('(mode 600, dir 700)', '(modo 600, dir 700)', '(modo 600, dir 700)'), '/etc/ssh/sshd_config', 'sshd -t; systemctl reload ssh']):
        b += text(610, 114 + i * 26, ln if isinstance(ln, str) else ln[L], 12, 700, INK, anchor='start', mono=isinstance(ln, str))
    b += arrow(330, 110, 590, 110) + text(460, 102, 'ssh-copy-id user@server', 11, 800, C['violet'][1], mono=True)
    b += arrow(590, 170, 330, 170) + text(460, 162, T('challenge', 'desafio', 'desafío')[L], 10, 700, MUTED)
    b += arrow(330, 200, 590, 200) + text(460, 192, T('signed with private key', 'assinado com a chave privada', 'firmado con la clave privada')[L], 10, 700, MUTED)
    b += box(30, 276, 860, 124, 'green', 12) + text(W / 2, 302, T('sshd_config hardening', 'Fortalecimento do sshd_config', 'Bastionado de sshd_config')[L], 14, 800, C['green'][1])
    opts = ['PermitRootLogin no', 'PasswordAuthentication no', 'PubkeyAuthentication yes', 'AllowGroups sshusers', 'MaxAuthTries 3', 'X11Forwarding no']
    for i, o in enumerate(opts):
        b += text(60 + (i % 3) * 290, 336 + (i // 3) * 30, o, 12, 800, INK, anchor='start', mono=True)
    return svg(W, H, b, title)


def v4_ch09_tunnels(L):
    title = T('SSH port forwarding and jump hosts', 'Encaminhamento de portas e jump hosts com SSH', 'Reenvío de puertos y hosts de salto con SSH')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    rows = [('-L', 'ssh -L 5433:db.corp.example.com:5432 admin@bastion.example.com', T('Local: your port 5433 reaches the database behind the bastion', 'Local: sua porta 5433 alcança o banco atrás do bastion', 'Local: tu puerto 5433 llega a la base de datos tras el bastión'), 'blue'),
            ('-R', 'ssh -R 8080:localhost:3000 user@server.example.com', T('Remote: port 8080 on the server reaches your local app', 'Remoto: a porta 8080 do servidor alcança seu app local', 'Remoto: el puerto 8080 del servidor llega a tu app local'), 'teal'),
            ('-D', 'ssh -D 1080 user@server.example.com', T('Dynamic: a SOCKS proxy through the server', 'Dinâmico: um proxy SOCKS pelo servidor', 'Dinámico: un proxy SOCKS a través del servidor'), 'violet'),
            ('-J', 'ssh -J admin@bastion.example.com admin@10.0.2.15', T('Jump: connect through a bastion in one step', 'Salto: conectar por um bastion num passo só', 'Salto: conectar a través de un bastión en un paso'), 'amber')]
    for i, (f, cmd, d, col) in enumerate(rows):
        y = 56 + i * 86
        b += box(30, y, 90, 70, col, 10) + text(75, y + 44, f, 22, 800, C[col][1], mono=True)
        b += box(136, y, 754, 70, 'slate', 10) + text(156, y + 28, cmd, 13, 800, INK, anchor='start', mono=True) + text(156, y + 52, d[L], 11, 700, MUTED, anchor='start')
    b += text(W / 2, 420, T('Add -N to forward without opening a shell. Servers can limit forwarding with AllowTcpForwarding.', 'Acrescente -N para encaminhar sem abrir um shell. Servidores limitam isso com AllowTcpForwarding.', 'Añade -N para reenviar sin abrir una shell. Los servidores lo limitan con AllowTcpForwarding.')[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v4-ch09-ipcmds': v4_ch09_ipcmds, 'v4-ch09-config': v4_ch09_config, 'v4-ch09-firewall': v4_ch09_firewall, 'v4-ch09-ssh': v4_ch09_ssh, 'v4-ch09-tunnels': v4_ch09_tunnels})


# ---------- Chapter 10: Linux security ----------
def v4_ch10_layers(L):
    title = T('Defense in depth on a Linux server', 'Defesa em profundidade num servidor Linux', 'Defensa en profundidad en un servidor Linux')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    rows = [(T('Baseline', 'Linha de base', 'Línea base'), T('minimal install · patches · unused services off · CIS benchmark', 'instalação mínima · patches · serviços sem uso desligados · CIS', 'instalación mínima · parches · servicios sin uso apagados · CIS'), 'slate'),
            (T('Identity', 'Identidade', 'Identidad'), T('personal accounts · sudo rules · SSH keys · MFA (Ch. 8–9)', 'contas pessoais · regras de sudo · chaves SSH · MFA (Cap. 8–9)', 'cuentas personales · reglas sudo · claves SSH · MFA (cap. 8–9)'), 'blue'),
            (T('Network', 'Rede', 'Red'), T('host firewall · only needed ports · fail2ban (Ch. 9)', 'firewall do host · só as portas necessárias · fail2ban (Cap. 9)', 'cortafuegos · solo los puertos necesarios · fail2ban (cap. 9)'), 'teal'),
            (T('Mandatory access control', 'Controle de acesso obrigatório', 'Control de acceso obligatorio'), T('SELinux or AppArmor confine each service', 'SELinux ou AppArmor confinam cada serviço', 'SELinux o AppArmor confinan cada servicio'), 'violet'),
            (T('Kernel and file system', 'Kernel e sistema de arquivos', 'Kernel y sistema de archivos'), T('sysctl settings · noexec, nosuid, nodev · Secure Boot', 'sysctl · noexec, nosuid, nodev · Secure Boot', 'sysctl · noexec, nosuid, nodev · Secure Boot'), 'amber'),
            (T('Data', 'Dados', 'Datos'), T('LUKS at rest · TLS in transit · GPG for files', 'LUKS em repouso · TLS em trânsito · GPG para arquivos', 'LUKS en reposo · TLS en tránsito · GPG para archivos'), 'green'),
            (T('Detect and respond', 'Detectar e responder', 'Detectar y responder'), T('auditd · AIDE · central logs / SIEM · OpenSCAP scans', 'auditd · AIDE · logs centrais / SIEM · varreduras OpenSCAP', 'auditd · AIDE · registros centrales / SIEM · OpenSCAP'), 'rose')]
    for i, (n, d, col) in enumerate(rows):
        y = 52 + i * 56; x = 30 + i * 10; w = 860 - i * 20
        b += box(x, y, w, 46, col, 10) + text(x + 18, y + 29, n[L], 13, 800, C[col][1], anchor='start') + text(x + w - 18, y + 29, d[L], 11, 700, INK, anchor='end')
    b += text(W / 2, 446, T('Each layer assumes the one above it might fail.', 'Cada camada supõe que a de cima pode falhar.', 'Cada capa supone que la de arriba puede fallar.')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch10_selinux(L):
    title = T('SELinux: labels decide what a confined process may touch', 'SELinux: rótulos decidem o que um processo confinado pode tocar', 'SELinux: las etiquetas deciden qué puede tocar un proceso confinado')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += text(W / 2, 66, 'system_u : object_r : httpd_sys_content_t : s0', 16, 800, INK, mono=True)
    for cx, lab in [(250, T('user', 'usuário', 'usuario')), (370, T('role', 'papel', 'rol')), (520, T('type (what policy uses)', 'tipo (o que a política usa)', 'tipo (lo que usa la política)')), (690, T('level', 'nível', 'nivel'))]:
        b += text(cx, 88, lab[L], 10, 700, MUTED)
    b += box(30, 110, 230, 70, 'blue', 12) + text(145, 138, 'httpd', 14, 800, C['blue'][1]) + text(145, 162, 'httpd_t', 12, 700, INK, mono=True)
    ok = [('/var/www/html/index.html', 'httpd_sys_content_t', 'green', T('allowed', 'permitido', 'permitido'), 120),
          ('/home/ana/site/index.html', 'user_home_t', 'rose', T('denied (AVC)', 'negado (AVC)', 'denegado (AVC)'), 200)]
    for f, t, col, verdict, y in ok:
        b += arrow(260, 145, 500, y + 25)
        b += box(500, y, 390, 56, col, 10) + text(516, y + 22, f, 11, 800, INK, anchor='start', mono=True) + text(516, y + 44, t, 11, 700, C[col][1], anchor='start', mono=True) + text(874, y + 44, verdict[L], 11, 800, C[col][1], anchor='end')
    b += box(30, 280, 420, 140, 'slate', 12) + text(240, 304, T('Check', 'Verificar', 'Comprobar')[L], 13, 800, INK)
    for i, c in enumerate(['getenforce · sestatus', 'ls -Z · ps -eZ', 'ausearch -m AVC -ts recent', 'audit2why < audit.log']):
        b += text(50, 334 + i * 24, c, 12, 700, INK, anchor='start', mono=True)
    b += box(470, 280, 420, 140, 'green', 12) + text(680, 304, T('Fix the label, not the mode', 'Corrija o rótulo, não o modo', 'Corrige la etiqueta, no el modo')[L], 13, 800, C['green'][1])
    for i, c in enumerate(['restorecon -Rv /var/www', 'semanage fcontext -a -t … "/srv/web(/.*)?"', 'semanage port -a -t http_port_t -p tcp 8081', 'setsebool -P httpd_can_network_connect on']):
        b += text(490, 334 + i * 24, c, 11, 700, INK, anchor='start', mono=True)
    return svg(W, H, b, title)


def v4_ch10_audit(L):
    title = T('From kernel event to evidence: the Linux audit system', 'Do evento no kernel à evidência: o sistema de auditoria', 'Del evento en el kernel a la evidencia: el sistema de auditoría')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [(T('kernel audit', 'auditoria do kernel', 'auditoría del kernel'), T('syscalls, file watches', 'syscalls, observação de arquivos', 'syscalls, vigilancia de archivos'), 'slate'),
             ('auditd', T('rules in /etc/audit/rules.d', 'regras em /etc/audit/rules.d', 'reglas en /etc/audit/rules.d'), 'blue'),
             ('/var/log/audit/audit.log', T('root-only, raw records', 'só root, registros brutos', 'solo root, registros en bruto'), 'violet'),
             ('ausearch · aureport', T('find and summarize', 'buscar e resumir', 'buscar y resumir'), 'teal'),
             ('SIEM', T('forward off the server', 'enviar para fora do servidor', 'enviar fuera del servidor'), 'rose')]
    for i, (n, d, col) in enumerate(steps):
        x = 24 + i * 180
        b += box(x, 70, 164, 96, col, 12) + text(x + 82, 106, n if isinstance(n, str) else n[L], 12 if i != 2 else 9, 800, C[col][1], mono=isinstance(n, str) and i in (2, 3)) + text(x + 82, 140, d[L], 10, 700, INK, wrapn=22)
        if i < 4: b += arrow(x + 164, 118, x + 180, 118)
    b += box(30, 196, 860, 170, 'slate', 12) + text(W / 2, 222, T('Example rules and queries', 'Exemplos de regras e consultas', 'Ejemplos de reglas y consultas')[L], 13, 800, INK)
    ex = [('-w /etc/passwd -p wa -k identity', T('watch writes and attribute changes', 'observa gravações e mudanças de atributos', 'vigila escrituras y cambios de atributos')),
          ('-w /etc/sudoers.d/ -p wa -k privilege', T('changes to sudo rules', 'mudanças nas regras de sudo', 'cambios en las reglas de sudo')),
          ('ausearch -k identity -i', T('show matching events, readable', 'mostra os eventos, legíveis', 'muestra los eventos, legibles')),
          ('aureport --auth --summary', T('summary of logins', 'resumo dos logins', 'resumen de inicios de sesión'))]
    for i, (c, d) in enumerate(ex):
        y = 254 + i * 28
        b += text(56, y, c, 12, 800, C['blue'][1], anchor='start', mono=True) + text(864, y, d[L], 10, 700, MUTED, anchor='end')
    b += text(W / 2, 388, T('The -k key ties rules to searches. Load rules with augenrules --load.', 'A chave -k liga regras a buscas. Carregue as regras com augenrules --load.', 'La clave -k une reglas y búsquedas. Carga las reglas con augenrules --load.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch10_crypto(L):
    title = T('Encryption at rest with LUKS, in transit with TLS', 'Criptografia em repouso com LUKS, em trânsito com TLS', 'Cifrado en reposo con LUKS y en tránsito con TLS')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 54, 420, 360, 'violet', 12) + text(240, 80, T('LUKS (at rest)', 'LUKS (em repouso)', 'LUKS (en reposo)')[L], 14, 800, C['violet'][1])
    st = [('/dev/sdb1', T('encrypted partition + LUKS header', 'partição criptografada + cabeçalho LUKS', 'partición cifrada + cabecera LUKS')),
          ('cryptsetup open … data', T('passphrase or key file unlocks', 'senha ou arquivo de chave desbloqueia', 'frase o archivo de clave desbloquea')),
          ('/dev/mapper/data', T('decrypted view (dm-crypt)', 'visão decifrada (dm-crypt)', 'vista descifrada (dm-crypt)')),
          ('mkfs.ext4 · mount', T('normal file system on top', 'sistema de arquivos normal por cima', 'sistema de archivos normal encima')),
          ('/etc/crypttab', T('unlock at boot, then /etc/fstab', 'desbloqueio no boot, depois /etc/fstab', 'desbloqueo al arrancar, luego /etc/fstab'))]
    for i, (c, d) in enumerate(st):
        y = 98 + i * 62
        b += box(50, y, 380, 50, 'slate', 10) + text(240, y + 22, c, 12, 800, INK, mono=True) + text(240, y + 40, d[L], 10, 700, MUTED)
        if i < 4: b += arrow(240, y + 50, 240, y + 62)
    b += box(470, 54, 420, 360, 'teal', 12) + text(680, 80, T('TLS (in transit)', 'TLS (em trânsito)', 'TLS (en tránsito)')[L], 14, 800, C['teal'][1])
    ch = [(T('Root CA', 'CA raiz', 'CA raíz'), T('in the trust store', 'no repositório de confiança', 'en el almacén de confianza')),
          (T('Intermediate CA', 'CA intermediária', 'CA intermedia'), T('sent by the server', 'enviada pelo servidor', 'la envía el servidor')),
          ('www.example.com', T('server certificate: name (SAN), dates, key', 'certificado do servidor: nome (SAN), datas, chave', 'certificado del servidor: nombre (SAN), fechas, clave'))]
    for i, (n, d) in enumerate(ch):
        y = 98 + i * 76
        b += box(510, y, 340, 58, 'slate', 10) + text(680, y + 24, n if isinstance(n, str) else n[L], 13, 800, INK, mono=isinstance(n, str)) + text(680, y + 44, d[L], 10, 700, MUTED)
        if i < 2: b += arrow(680, y + 58, 680, y + 76) + text(690, y + 70, T('signs', 'assina', 'firma')[L], 9, 700, MUTED, anchor='start')
    for i, c in enumerate(['openssl s_client -connect host:443', 'openssl x509 -noout -dates -ext subjectAltName', 'update-ca-certificates · update-ca-trust']):
        b += text(680, 344 + i * 22, c, 10, 700, C['teal'][1], mono=True)
    return svg(W, H, b, title)


def v4_ch10_kernel(L):
    title = T('Kernel and mount hardening settings', 'Configurações de fortalecimento do kernel e das montagens', 'Ajustes de bastionado del kernel y de los montajes')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 54, 520, 350, 'amber', 12) + text(290, 80, T('sysctl (/etc/sysctl.d/*.conf)', 'sysctl (/etc/sysctl.d/*.conf)', 'sysctl (/etc/sysctl.d/*.conf)')[L], 13, 800, C['amber'][1])
    rows = [('kernel.randomize_va_space = 2', T('full ASLR', 'ASLR completo', 'ASLR completo')),
            ('net.ipv4.ip_forward = 0', T('not a router', 'não é roteador', 'no es router')),
            ('net.ipv4.conf.all.accept_redirects = 0', T('ignore ICMP redirects', 'ignorar redirects ICMP', 'ignorar redirects ICMP')),
            ('net.ipv4.conf.all.rp_filter = 1', T('drop spoofed sources', 'descartar origens falsas', 'descartar orígenes falsos')),
            ('net.ipv4.tcp_syncookies = 1', T('resist SYN floods', 'resistir a SYN floods', 'resistir SYN floods')),
            ('kernel.kptr_restrict = 2', T('hide kernel addresses', 'esconder endereços do kernel', 'ocultar direcciones del kernel')),
            ('kernel.dmesg_restrict = 1', T('dmesg for root only', 'dmesg só para root', 'dmesg solo para root')),
            ('fs.suid_dumpable = 0', T('no core dumps from SUID', 'sem core dumps de SUID', 'sin volcados de SUID'))]
    for i, (k, d) in enumerate(rows):
        y = 112 + i * 34
        b += text(48, y, k, 11, 800, INK, anchor='start', mono=True) + text(532, y, d[L], 10, 700, MUTED, anchor='end')
    b += text(290, 392, 'sysctl --system', 11, 800, C['amber'][1], mono=True)
    b += box(570, 54, 320, 350, 'blue', 12) + text(730, 80, T('Mount options (/etc/fstab)', 'Opções de montagem (/etc/fstab)', 'Opciones de montaje (/etc/fstab)')[L], 13, 800, C['blue'][1])
    mo = [('noexec', T('programs cannot run from here', 'programas não rodam daqui', 'no se ejecutan programas')),
          ('nosuid', T('SUID/SGID bits ignored', 'bits SUID/SGID ignorados', 'bits SUID/SGID ignorados')),
          ('nodev', T('device files ignored', 'arquivos de dispositivo ignorados', 'archivos de dispositivo ignorados'))]
    for i, (o, d) in enumerate(mo):
        y = 104 + i * 62
        b += box(590, y, 280, 50, 'slate', 10) + text(606, y + 22, o, 14, 800, C['blue'][1], anchor='start', mono=True) + text(606, y + 40, d[L], 10, 700, INK, anchor='start')
    b += text(730, 312, T('Typical: /tmp, /var/tmp, /dev/shm,', 'Típico: /tmp, /var/tmp, /dev/shm,', 'Típico: /tmp, /var/tmp, /dev/shm,')[L], 10, 700, MUTED)
    b += text(730, 330, T('/home, removable media', '/home, mídias removíveis', '/home, medios extraíbles')[L], 10, 700, MUTED)
    b += text(730, 362, 'findmnt -o TARGET,OPTIONS', 11, 800, C['blue'][1], mono=True)
    return svg(W, H, b, title)


FIGS.update({'v4-ch10-layers': v4_ch10_layers, 'v4-ch10-selinux': v4_ch10_selinux, 'v4-ch10-audit': v4_ch10_audit, 'v4-ch10-crypto': v4_ch10_crypto, 'v4-ch10-kernel': v4_ch10_kernel})


# ---------- Chapter 11: scripting, automation, configuration management ----------
def v4_ch11_script(L):
    title = T('Anatomy of a safe Bash script', 'Anatomia de um script Bash seguro', 'Anatomía de un script Bash seguro')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    lines = [('#!/usr/bin/env bash', T('shebang: which interpreter runs the file', 'shebang: qual interpretador roda o arquivo', 'shebang: qué intérprete ejecuta el archivo'), 'slate'),
             ('set -euo pipefail', T('stop on errors, unset variables, failed pipes', 'para em erros, variáveis não definidas, pipes que falham', 'parar ante errores, variables sin definir, tuberías que fallan'), 'rose'),
             ('LIMIT="${1:-80}"', T('argument with a default value', 'argumento com valor padrão', 'argumento con valor predeterminado'), 'blue'),
             ('log() { echo "$(date +%F) $*"; }', T('function', 'função', 'función'), 'violet'),
             ('for fs in "${MOUNTS[@]}"; do', T('loop over an array, always quote', 'laço sobre um array, sempre com aspas', 'bucle sobre un array, siempre entre comillas'), 'teal'),
             ('  if [[ "$use" -ge "$LIMIT" ]]; then', T('test: numeric comparison', 'teste: comparação numérica', 'prueba: comparación numérica'), 'amber'),
             ('    log "WARN $fs $use%"; status=1', T('remember the problem', 'guarda o problema', 'recuerda el problema'), 'amber'),
             ('  fi', '', 'amber'),
             ('done', '', 'teal'),
             ('exit "$status"', T('0 = success, anything else = failure', '0 = sucesso, outro valor = falha', '0 = éxito, cualquier otro = fallo'), 'green')]
    b += box(30, 52, 860, 386, 'slate', 12)
    for i, (code, note, col) in enumerate(lines):
        y = 84 + i * 36
        ind = (len(code) - len(code.lstrip(' '))) * 8.4
        b += text(56 + ind, y, code.lstrip(' '), 14, 800, C[col][1], anchor='start', mono=True)
        if note: b += text(870, y, note if isinstance(note, str) else note[L], 10, 700, MUTED, anchor='end')
    b += text(W / 2, 458, T('Check before running: bash -n script.sh · shellcheck script.sh', 'Confira antes de rodar: bash -n script.sh · shellcheck script.sh', 'Comprueba antes de ejecutar: bash -n script.sh · shellcheck script.sh')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v4_ch11_tests(L):
    title = T('Bash tests, exit codes and decisions', 'Testes, códigos de saída e decisões no Bash', 'Pruebas, códigos de salida y decisiones en Bash')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    cols = [(T('Files', 'Arquivos', 'Archivos'), 'blue', [('-e path', T('exists', 'existe', 'existe')), ('-f path', T('regular file', 'arquivo comum', 'archivo normal')), ('-d path', T('directory', 'diretório', 'directorio')), ('-r / -w / -x', T('readable / writable / executable', 'legível / gravável / executável', 'legible / escribible / ejecutable')), ('-s path', T('not empty', 'não vazio', 'no vacío'))]),
            (T('Strings', 'Textos', 'Cadenas'), 'teal', [('-z "$s"', T('empty', 'vazio', 'vacía')), ('-n "$s"', T('not empty', 'não vazio', 'no vacía')), ('"$a" == "$b"', T('equal', 'igual', 'igual')), ('"$a" != "$b"', T('different', 'diferente', 'distinta')), ('"$s" =~ ^web', T('regex match', 'casa com regex', 'coincide con regex'))]),
            (T('Numbers', 'Números', 'Números'), 'violet', [('-eq / -ne', '= / ≠'), ('-lt / -le', '< / ≤'), ('-gt / -ge', '> / ≥'), ('(( n > 5 ))', T('arithmetic test', 'teste aritmético', 'prueba aritmética')), ('$(( a + b ))', T('arithmetic value', 'valor aritmético', 'valor aritmético'))])]
    for i, (n, col, rows) in enumerate(cols):
        x = 24 + i * 296
        b += box(x, 54, 280, 230, col, 12) + text(x + 140, 80, n[L], 14, 800, C[col][1])
        for j, (c, d) in enumerate(rows):
            y = 112 + j * 34
            b += text(x + 16, y, c, 12, 800, INK, anchor='start', mono=True) + text(x + 266, y, d if isinstance(d, str) else d[L], 10, 700, MUTED, anchor='end')
    b += box(30, 302, 860, 116, 'green', 12) + text(W / 2, 326, T('Every command returns an exit code in $?', 'Todo comando devolve um código de saída em $?', 'Cada comando devuelve un código de salida en $?')[L], 13, 800, C['green'][1])
    ex = [('grep -q root /etc/passwd && echo found', T('&& runs only if the first succeeded (0)', '&& roda só se o primeiro deu certo (0)', '&& solo se ejecuta si el primero tuvo éxito (0)')),
          ('mkdir /backup || exit 1', T('|| runs only if the first failed (non-zero)', '|| roda só se o primeiro falhou (não zero)', '|| solo se ejecuta si el primero falló (no cero)')),
          ('if systemctl is-active --quiet nginx; then …', T('if tests a command, not only [[ ]]', 'o if testa um comando, não só [[ ]]', 'if prueba un comando, no solo [[ ]]'))]
    for j, (c, d) in enumerate(ex):
        y = 354 + j * 24
        b += text(56, y, c, 12, 800, INK, anchor='start', mono=True) + text(870, y, d[L], 10, 700, MUTED, anchor='end')
    return svg(W, H, b, title)


def v4_ch11_git(L):
    title = T('Git: from your edits to the shared repository', 'Git: das suas edições ao repositório compartilhado', 'Git: de tus cambios al repositorio compartido')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    st = [(T('Working tree', 'Diretório de trabalho', 'Directorio de trabajo'), T('files you edit', 'arquivos que você edita', 'archivos que editas'), 'slate'),
          (T('Staging area', 'Área de preparação', 'Área de preparación'), T('changes chosen for the next commit', 'mudanças escolhidas para o próximo commit', 'cambios elegidos para el próximo commit'), 'amber'),
          (T('Local repository', 'Repositório local', 'Repositorio local'), T('history of commits', 'histórico de commits', 'historial de commits'), 'blue'),
          (T('Remote', 'Remoto', 'Remoto'), T('GitHub, GitLab, Azure Repos', 'GitHub, GitLab, Azure Repos', 'GitHub, GitLab, Azure Repos'), 'teal')]
    for i, (n, d, col) in enumerate(st):
        x = 24 + i * 222
        b += box(x, 60, 200, 90, col, 12) + text(x + 100, 96, n[L], 13, 800, C[col][1]) + text(x + 100, 124, d[L], 10, 700, INK, wrapn=26)
    arrs = [(124, 346, 'git add', 172), (346, 568, 'git commit', 172), (568, 790, 'git push', 172), (790, 124, 'git pull / clone', 240)]
    for x1, x2, lab, y in arrs:
        if x1 < x2:
            b += arrow(x1 + 80, y - 10, x2 - 80, y - 10) + text((x1 + x2) / 2, y + 8, lab, 12, 800, C['violet'][1], mono=True)
        else:
            b += arrow(x1, y, x2, y) + text((x1 + x2) / 2, y + 18, lab, 12, 800, C['violet'][1], mono=True)
    b += box(30, 280, 860, 100, 'slate', 12)
    cmds = [('git status · git diff', T('what changed?', 'o que mudou?', '¿qué cambió?')), ('git log --oneline', T('history', 'histórico', 'historial')),
            ('git switch -c fix-cron', T('new branch for a change', 'novo branch para a mudança', 'nueva rama para un cambio')), ('git merge fix-cron', T('bring it into main', 'trazer para o main', 'llevarla a main')),
            ('.gitignore', T('never commit secrets', 'nunca faça commit de segredos', 'nunca hagas commit de secretos')), ('git revert <commit>', T('undo safely', 'desfazer com segurança', 'deshacer con seguridad'))]
    for i, (c, d) in enumerate(cmds):
        x = 56 + (i % 3) * 286; y = 314 + (i // 3) * 36
        b += text(x, y, c, 12, 800, INK, anchor='start', mono=True) + text(x, y + 16, d[L], 10, 700, MUTED, anchor='start')
    return svg(W, H, b, title)


def v4_ch11_cm(L):
    title = T('Configuration management: describe the state, let the tool converge', 'Gerenciamento de configuração: descreva o estado e deixe a ferramenta convergir', 'Gestión de la configuración: describe el estado y deja que la herramienta converja')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 17, 700)
    b += box(30, 56, 420, 250, 'blue', 12) + text(240, 82, T('Push (agentless)', 'Push (sem agente)', 'Push (sin agente)')[L], 14, 800, C['blue'][1])
    b += box(150, 98, 180, 46, 'slate', 10) + text(240, 126, T('control node: Ansible', 'nó de controle: Ansible', 'nodo de control: Ansible')[L], 11, 800, INK)
    for i in range(3):
        x = 60 + i * 130
        b += arrow(240, 144, x + 55, 206) + box(x, 206, 110, 40, 'slate', 10) + text(x + 55, 231, 'web%d' % (i + 1), 12, 700, INK, mono=True)
    b += text(240, 272, T('connects over SSH when you run it', 'conecta por SSH quando você o executa', 'se conecta por SSH cuando lo ejecutas')[L], 10, 700, MUTED)
    b += text(240, 290, T('no agent to install on servers', 'nenhum agente a instalar nos servidores', 'sin agente que instalar en los servidores')[L], 10, 700, MUTED)
    b += box(470, 56, 420, 250, 'violet', 12) + text(680, 82, T('Pull (agent-based)', 'Pull (com agente)', 'Pull (con agente)')[L], 14, 800, C['violet'][1])
    b += box(590, 98, 180, 46, 'slate', 10) + text(680, 126, T('server: Puppet, Chef, Salt', 'servidor: Puppet, Chef, Salt', 'servidor: Puppet, Chef, Salt')[L], 11, 800, INK)
    for i in range(3):
        x = 500 + i * 130
        b += arrow(x + 55, 206, 680, 144) + box(x, 206, 110, 40, 'slate', 10) + text(x + 55, 231, T('agent', 'agente', 'agente')[L], 12, 700, INK)
    b += text(680, 272, T('agents check in on a schedule', 'agentes consultam num intervalo', 'los agentes consultan cada cierto tiempo')[L], 10, 700, MUTED)
    b += text(680, 290, T('and fix drift automatically', 'e corrigem desvios sozinhos', 'y corrigen las desviaciones solos')[L], 10, 700, MUTED)
    b += box(30, 322, 860, 80, 'green', 12) + text(W / 2, 348, T('Idempotent: running it again changes nothing if the server is already right', 'Idempotente: rodar de novo não muda nada se o servidor já está certo', 'Idempotente: ejecutarlo otra vez no cambia nada si el servidor ya está bien')[L], 13, 800, C['green'][1])
    b += text(W / 2, 376, T('declarative ("nginx installed, port 443 open") instead of a list of commands', 'declarativo ("nginx instalado, porta 443 aberta") em vez de uma lista de comandos', 'declarativo ("nginx instalado, puerto 443 abierto") en lugar de una lista de comandos')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v4_ch11_ansible(L):
    title = T('Ansible building blocks', 'Blocos de construção do Ansible', 'Piezas básicas de Ansible')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 54, 280, 370, 'slate', 12) + text(170, 80, T('Inventory', 'Inventário', 'Inventario')[L], 14, 800, INK)
    inv = ['[web]', 'web1.corp.example.com', 'web2.corp.example.com', '', '[db]', 'db1.corp.example.com', '', '[web:vars]', 'http_port=443']
    for i, ln in enumerate(inv):
        b += text(50, 112 + i * 26, ln, 12, 700, C['blue'][1] if ln.startswith('[') else INK, anchor='start', mono=True)
    b += box(330, 54, 560, 370, 'teal', 12) + text(610, 80, T('Playbook (YAML)', 'Playbook (YAML)', 'Playbook (YAML)')[L], 14, 800, C['teal'][1])
    pb = [('- name: Web servers', T('play', 'play', 'play')), ('  hosts: web', T('which inventory group', 'qual grupo do inventário', 'qué grupo del inventario')), ('  become: true', T('use sudo', 'usar sudo', 'usar sudo')),
          ('  tasks:', ''), ('    - name: Install nginx', T('task', 'tarefa', 'tarea')), ('      ansible.builtin.package:', T('module', 'módulo', 'módulo')),
          ('        name: nginx', ''), ('        state: present', T('desired state', 'estado desejado', 'estado deseado')), ('      notify: restart nginx', T('handler on change', 'handler se mudar', 'handler si cambia'))]
    for i, (ln, d) in enumerate(pb):
        y = 112 + i * 30
        ind = (len(ln) - len(ln.lstrip(' '))) * 7.2
        b += text(350 + ind, y, ln.lstrip(' '), 12, 700, INK, anchor='start', mono=True)
        if d: b += text(874, y, d if isinstance(d, str) else d[L], 10, 700, MUTED, anchor='end')
    b += text(610, 398, 'ansible-playbook -i inventory site.yml --check --diff', 11, 800, C['teal'][1], mono=True)
    b += text(W / 2, 442, T('Roles bundle tasks, templates, variables and handlers for reuse.', 'Roles agrupam tarefas, templates, variáveis e handlers para reutilizar.', 'Los roles agrupan tareas, plantillas, variables y handlers para reutilizarlos.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v4-ch11-script': v4_ch11_script, 'v4-ch11-tests': v4_ch11_tests, 'v4-ch11-git': v4_ch11_git, 'v4-ch11-cm': v4_ch11_cm, 'v4-ch11-ansible': v4_ch11_ansible})


# ---------- Chapter 12: cloud networking and storage ----------
def v4_ch12_vnet(L):
    title = T('A three-tier virtual network', 'Uma rede virtual em três camadas', 'Una red virtual de tres niveles')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 50, 860, 400, 'slate', 14) + text(50, 74, T('Virtual network (VPC / VNet) 10.20.0.0/16 · one region', 'Rede virtual (VPC / VNet) 10.20.0.0/16 · uma região', 'Red virtual (VPC / VNet) 10.20.0.0/16 · una región')[L], 13, 800, INK, anchor='start')
    subs = [(T('Public subnet', 'Sub-rede pública', 'Subred pública'), '10.20.1.0/24', T('load balancer · bastion', 'balanceador · bastion', 'balanceador · bastión'), 'blue', T('0.0.0.0/0 → internet gateway', '0.0.0.0/0 → internet gateway', '0.0.0.0/0 → internet gateway')),
            (T('App subnet (private)', 'Sub-rede de app (privada)', 'Subred de app (privada)'), '10.20.2.0/24', T('web and API servers', 'servidores web e de API', 'servidores web y de API'), 'teal', T('0.0.0.0/0 → NAT gateway', '0.0.0.0/0 → NAT gateway', '0.0.0.0/0 → NAT gateway')),
            (T('Data subnet (private)', 'Sub-rede de dados (privada)', 'Subred de datos (privada)'), '10.20.3.0/24', T('databases · private endpoints', 'bancos de dados · private endpoints', 'bases de datos · private endpoints'), 'violet', T('no internet route', 'sem rota para a internet', 'sin ruta a Internet'))]
    for i, (n, cidr, d, col, rt) in enumerate(subs):
        y = 92 + i * 112
        b += box(60, y, 560, 96, col, 12) + text(80, y + 28, n[L], 13, 800, C[col][1], anchor='start') + text(600, y + 28, cidr, 13, 800, INK, anchor='end', mono=True)
        b += text(80, y + 54, d[L], 11, 700, INK, anchor='start') + text(80, y + 78, T('route table: ', 'tabela de rotas: ', 'tabla de rutas: ')[L] + rt[L], 10, 700, MUTED, anchor='start')
        if i < 2: b += arrow(340, y + 96, 340, y + 112)
    b += box(660, 92, 210, 70, 'amber', 12) + text(765, 122, 'Internet gateway', 12, 800, C['amber'][1]) + text(765, 144, T('in and out, public IPs', 'entrada e saída, IPs públicos', 'entrada y salida, IP públicas')[L], 10, 700, INK)
    b += box(660, 204, 210, 70, 'amber', 12) + text(765, 234, 'NAT gateway', 12, 800, C['amber'][1]) + text(765, 256, T('outbound only', 'só saída', 'solo salida')[L], 10, 700, INK)
    b += arrow(620, 140, 660, 127) + arrow(620, 252, 660, 239)
    b += box(660, 316, 210, 70, 'green', 12) + text(765, 346, T('Peering / VPN', 'Peering / VPN', 'Emparejamiento / VPN')[L], 12, 800, C['green'][1]) + text(765, 368, T('to other networks', 'para outras redes', 'hacia otras redes')[L], 10, 700, INK)
    b += arrow(620, 352, 660, 351)
    b += text(W / 2, 436, T('Spread each tier across availability zones; filter between tiers with security groups.', 'Espalhe cada camada por zonas de disponibilidade; filtre entre camadas com grupos de segurança.', 'Reparte cada nivel entre zonas de disponibilidad; filtra entre niveles con grupos de seguridad.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch12_filter(L):
    title = T('Cloud traffic filters compared', 'Filtros de tráfego na nuvem comparados', 'Filtros de tráfico en la nube comparados')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    hdr = ['', T('Security group (AWS)', 'Security group (AWS)', 'Security group (AWS)'), T('Network ACL (AWS)', 'Network ACL (AWS)', 'Network ACL (AWS)'), T('NSG (Azure)', 'NSG (Azure)', 'NSG (Azure)')]
    rows = [(T('Attached to', 'Ligado a', 'Se asocia a'), T('instance / interface', 'instância / interface', 'instancia / interfaz'), T('subnet', 'sub-rede', 'subred'), T('subnet and/or NIC', 'sub-rede e/ou NIC', 'subred y/o NIC')),
            (T('State', 'Estado', 'Estado'), T('stateful', 'com estado', 'con estado'), T('stateless', 'sem estado', 'sin estado'), T('stateful', 'com estado', 'con estado')),
            (T('Rules', 'Regras', 'Reglas'), T('allow only', 'só permitir', 'solo permitir'), T('allow and deny', 'permitir e negar', 'permitir y denegar'), T('allow and deny', 'permitir e negar', 'permitir y denegar')),
            (T('Order', 'Ordem', 'Orden'), T('all rules checked', 'todas as regras avaliadas', 'se evalúan todas'), T('by number, first match', 'por número, primeira que casa', 'por número, primera coincidencia'), T('by priority, first match', 'por prioridade, primeira que casa', 'por prioridad, primera coincidencia')),
            (T('Return traffic', 'Tráfego de volta', 'Tráfico de vuelta'), T('allowed automatically', 'permitido sozinho', 'permitido solo'), T('needs its own rule', 'precisa de regra própria', 'necesita su propia regla'), T('allowed automatically', 'permitido sozinho', 'permitido solo')),
            (T('Can reference', 'Pode referenciar', 'Puede referenciar'), T('other security groups', 'outros security groups', 'otros security groups'), T('CIDR ranges only', 'só faixas CIDR', 'solo rangos CIDR'), T('service tags, ASGs', 'service tags, ASGs', 'service tags, ASG'))]
    xs = [30, 210, 440, 670]; ws = [170, 220, 220, 220]
    for j, h in enumerate(hdr):
        if j: b += box(xs[j], 52, ws[j], 40, ['', 'blue', 'amber', 'violet'][j], 10) + text(xs[j] + ws[j] / 2, 78, h[L], 12, 800, C[['', 'blue', 'amber', 'violet'][j]][1])
    for i, r in enumerate(rows):
        y = 104 + i * 46
        b += box(30, y, 860, 40, 'slate', 8)
        for j, c in enumerate(r):
            b += text(xs[j] + (12 if j == 0 else ws[j] / 2), y + 25, c[L], 11, 800 if j == 0 else 700, INK, anchor='start' if j == 0 else 'middle')
    b += text(W / 2, 390, T('Defense in depth: subnet filter, then instance filter, then the host firewall (Chapter 9).', 'Defesa em profundidade: filtro da sub-rede, depois da instância, depois o firewall do host (Capítulo 9).', 'Defensa en profundidad: filtro de subred, luego de instancia, luego el cortafuegos del equipo (capítulo 9).')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch12_connect(L):
    title = T('Connecting networks', 'Conectando redes', 'Conectar redes')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 420, 190, 'blue', 12) + text(240, 76, T('Peering is not transitive', 'Peering não é transitivo', 'El emparejamiento no es transitivo')[L], 13, 800, C['blue'][1])
    for x, n in [(60, 'A'), (195, 'B'), (330, 'C')]:
        b += box(x, 110, 90, 50, 'slate', 10) + text(x + 45, 141, n, 16, 800, INK)
    b += arrow(150, 135, 195, 135) + arrow(285, 135, 330, 135)
    b += text(240, 192, T('A↔B and B↔C peered: A cannot reach C', 'A↔B e B↔C com peering: A não alcança C', 'A↔B y B↔C emparejadas: A no llega a C')[L], 11, 700, INK)
    b += text(240, 214, T('fix: peer A↔C, or use a hub with routing', 'solução: peering A↔C, ou um hub com roteamento', 'solución: emparejar A↔C o usar un hub con enrutamiento')[L], 10, 700, MUTED)
    b += box(470, 52, 420, 190, 'teal', 12) + text(680, 76, T('Hub and spoke', 'Hub and spoke', 'Hub and spoke')[L], 13, 800, C['teal'][1])
    b += box(620, 120, 120, 50, 'amber', 10) + text(680, 141, 'hub', 13, 800, C['amber'][1]) + text(680, 158, T('firewall · VPN', 'firewall · VPN', 'cortafuegos · VPN')[L], 9, 700, INK)
    for x, y in [(500, 96), (500, 180), (790, 96), (790, 180)]:
        b += box(x, y, 80, 36, 'slate', 8) + text(x + 40, y + 23, 'spoke', 11, 700, INK)
        b += arrow(x + (80 if x < 600 else 0), y + 18, 620 if x < 600 else 740, 145)
    b += text(680, 232, T('Transit gateway, Virtual WAN, NCC', 'Transit gateway, Virtual WAN, NCC', 'Transit gateway, Virtual WAN, NCC')[L], 10, 700, MUTED)
    opts = [(T('Site-to-site VPN', 'VPN site-to-site', 'VPN de sitio a sitio'), T('IPsec over the internet · quick · variable latency', 'IPsec pela internet · rápida · latência variável', 'IPsec por Internet · rápida · latencia variable'), 'violet'),
            (T('Dedicated link', 'Link dedicado', 'Enlace dedicado'), T('Direct Connect · ExpressRoute · Interconnect: private, predictable', 'Direct Connect · ExpressRoute · Interconnect: privado, previsível', 'Direct Connect · ExpressRoute · Interconnect: privado, predecible'), 'amber'),
            (T('Private endpoint', 'Private endpoint', 'Private endpoint'), T('a PaaS service gets a private IP inside your network', 'um serviço PaaS recebe um IP privado na sua rede', 'un servicio PaaS recibe una IP privada en tu red'), 'green')]
    for i, (n, d, col) in enumerate(opts):
        y = 262 + i * 62
        b += box(30, y, 860, 50, col, 10) + text(50, y + 31, n[L], 13, 800, C[col][1], anchor='start') + text(870, y + 31, d[L], 11, 700, INK, anchor='end')
    b += text(W / 2, 452, T('Plan address ranges so they never overlap: overlapping networks cannot be routed together.', 'Planeje as faixas para que nunca se sobreponham: redes sobrepostas não podem ser roteadas juntas.', 'Planifica los rangos para que nunca se solapen: las redes solapadas no se pueden enrutar juntas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch12_lb(L):
    title = T('Load balancing and global delivery', 'Balanceamento de carga e entrega global', 'Balanceo de carga y entrega global')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 860, 64, 'amber', 12) + text(W / 2, 78, T('Global: DNS-based routing · CDN · global load balancer with WAF', 'Global: roteamento por DNS · CDN · balanceador global com WAF', 'Global: enrutamiento por DNS · CDN · balanceador global con WAF')[L], 13, 800, C['amber'][1])
    b += text(W / 2, 100, 'Route 53 · Traffic Manager · Front Door · CloudFront · Cloud CDN', 11, 700, INK)
    for x, reg in [(30, T('Region 1', 'Região 1', 'Región 1')), (470, T('Region 2', 'Região 2', 'Región 2'))]:
        b += arrow(x + 210, 116, x + 210, 140)
        b += box(x, 140, 420, 236, 'slate', 12) + text(x + 20, 164, reg[L], 12, 800, INK, anchor='start')
        b += box(x + 20, 176, 185, 82, 'blue', 10) + text(x + 112, 200, T('Layer 7 (HTTP)', 'Camada 7 (HTTP)', 'Capa 7 (HTTP)')[L], 12, 800, C['blue'][1]) + text(x + 112, 222, T('paths, hosts, TLS,', 'caminhos, hosts, TLS,', 'rutas, hosts, TLS,')[L], 10, 700, INK) + text(x + 112, 240, T('cookies, WAF', 'cookies, WAF', 'cookies, WAF')[L], 10, 700, INK)
        b += box(x + 215, 176, 185, 82, 'teal', 10) + text(x + 307, 200, T('Layer 4 (TCP/UDP)', 'Camada 4 (TCP/UDP)', 'Capa 4 (TCP/UDP)')[L], 12, 800, C['teal'][1]) + text(x + 307, 222, T('any port, very fast,', 'qualquer porta, muito rápido,', 'cualquier puerto, muy rápido,')[L], 10, 700, INK) + text(x + 307, 240, T('no content inspection', 'sem olhar o conteúdo', 'sin mirar el contenido')[L], 10, 700, INK)
        for k in range(3):
            xx = x + 40 + k * 125
            b += box(xx, 292, 100, 40, 'slate', 8) + text(xx + 50, 317, 'VM %d' % (k + 1), 11, 700, INK)
        b += text(x + 210, 360, T('health probes remove failed instances', 'sondas de saúde tiram instâncias com falha', 'las sondas de estado retiran instancias caídas')[L], 10, 700, MUTED)
    b += text(W / 2, 410, T('Azure: Application Gateway (L7), Load Balancer (L4) · AWS: ALB (L7), NLB (L4)', 'Azure: Application Gateway (L7), Load Balancer (L4) · AWS: ALB (L7), NLB (L4)', 'Azure: Application Gateway (L7), Load Balancer (L4) · AWS: ALB (L7), NLB (L4)')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v4_ch12_storage(L):
    title = T('Cloud storage types, tiers and redundancy', 'Tipos, camadas e redundância do armazenamento na nuvem', 'Tipos, niveles y redundancia del almacenamiento en la nube')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    ty = [(T('Block', 'Bloco', 'Bloque'), T('a disk for one VM', 'um disco para uma VM', 'un disco para una VM'), 'EBS · Managed Disks · Persistent Disk', T('IOPS, throughput, latency', 'IOPS, vazão, latência', 'IOPS, rendimiento, latencia'), 'blue'),
          (T('File', 'Arquivo', 'Archivo'), T('a shared folder (NFS / SMB)', 'uma pasta compartilhada (NFS / SMB)', 'una carpeta compartida (NFS / SMB)'), 'EFS · FSx · Azure Files · Filestore', T('many clients at once', 'vários clientes ao mesmo tempo', 'muchos clientes a la vez'), 'teal'),
          (T('Object', 'Objeto', 'Objeto'), T('files + metadata over HTTPS', 'arquivos + metadados por HTTPS', 'archivos + metadatos por HTTPS'), 'S3 · Blob Storage · Cloud Storage', T('huge scale, cheap, versioning', 'escala enorme, barato, versões', 'escala enorme, barato, versiones'), 'violet')]
    for i, (n, d, ex, p, col) in enumerate(ty):
        x = 24 + i * 296
        b += box(x, 52, 280, 150, col, 12) + text(x + 140, 80, n[L], 15, 800, C[col][1]) + text(x + 140, 106, d[L], 11, 700, INK) + text(x + 140, 132, ex, 10, 700, MUTED) + text(x + 140, 168, p[L], 11, 800, INK)
    b += box(30, 220, 860, 100, 'amber', 12) + text(W / 2, 244, T('Object tiers: pay less to store, more to read', 'Camadas de objetos: pague menos para guardar e mais para ler', 'Niveles de objetos: paga menos por guardar y más por leer')[L], 13, 800, C['amber'][1])
    tiers = [(T('Hot', 'Hot (frequente)', 'Hot (frecuente)'), T('frequent', 'uso frequente', 'uso frecuente')), (T('Cool', 'Cool (esporádica)', 'Cool (esporádico)'), T('30+ days', '30+ dias', '30+ días')), (T('Cold', 'Cold (fria)', 'Cold (frío)'), T('90+ days', '90+ dias', '90+ días')), (T('Archive', 'Archive (arquivo)', 'Archive (archivo)'), T('180+ days, offline, hours to read', '180+ dias, offline, horas para ler', '180+ días, offline, horas para leer'))]
    for i, (n, d) in enumerate(tiers):
        x = 50 + i * 210
        b += box(x, 260, 190, 48, 'slate', 8) + text(x + 95, 280, n[L], 12, 800, INK) + text(x + 95, 298, d[L], 9, 700, MUTED)
        if i < 3: b += arrow(x + 190, 284, x + 210, 284)
    b += box(30, 336, 860, 116, 'green', 12) + text(W / 2, 360, T('Redundancy (Azure names; other clouds have equivalents)', 'Redundância (nomes do Azure; outras nuvens têm equivalentes)', 'Redundancia (nombres de Azure; otras nubes tienen equivalentes)')[L], 13, 800, C['green'][1])
    red = [('LRS', T('3 copies, one data center', '3 cópias, um datacenter', '3 copias, un centro de datos')), ('ZRS', T('across 3 zones', 'em 3 zonas', 'en 3 zonas')), ('GRS', T('+ copy in a paired region', '+ cópia numa região par', '+ copia en una región emparejada')), ('GZRS', T('zones + paired region', 'zonas + região par', 'zonas + región emparejada'))]
    for i, (n, d) in enumerate(red):
        x = 50 + i * 210
        b += text(x + 95, 394, n, 15, 800, INK, mono=True) + text(x + 95, 418, d[L], 10, 700, INK, wrapn=26)
    b += text(W / 2, 444, T('RA- versions also allow reads from the secondary region', 'As versões RA- também permitem ler da região secundária', 'Las versiones RA- también permiten leer de la región secundaria')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v4-ch12-vnet': v4_ch12_vnet, 'v4-ch12-filter': v4_ch12_filter, 'v4-ch12-connect': v4_ch12_connect, 'v4-ch12-lb': v4_ch12_lb, 'v4-ch12-storage': v4_ch12_storage})


# ---------- Chapter 13: deploying to the cloud ----------
def v4_ch13_rs(L):
    title = T('Migration strategies: the seven Rs', 'Estratégias de migração: os sete Rs', 'Estrategias de migración: las siete R')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    rs = [('Retire', T('switch it off', 'desligar', 'apagarlo'), T('no longer needed', 'não é mais necessário', 'ya no se necesita'), 'slate'),
          ('Retain', T('keep it where it is', 'manter onde está', 'dejarlo donde está'), T('not ready, or must stay', 'não está pronto ou precisa ficar', 'no está listo o debe quedarse'), 'slate'),
          ('Rehost', T('lift and shift to VMs', 'levantar e mover para VMs', 'mover tal cual a VM'), T('fastest, few benefits', 'o mais rápido, poucos ganhos', 'lo más rápido, pocas ventajas'), 'blue'),
          ('Relocate', T('move the hypervisor platform', 'mover a plataforma de hipervisor', 'mover la plataforma de hipervisor'), T('e.g. VMware in the cloud', 'ex.: VMware na nuvem', 'p. ej. VMware en la nube'), 'blue'),
          ('Replatform', T('small changes, managed services', 'pequenas mudanças, serviços gerenciados', 'cambios pequeños, servicios gestionados'), T('e.g. database to PaaS', 'ex.: banco para PaaS', 'p. ej. base de datos a PaaS'), 'teal'),
          ('Repurchase', T('replace with SaaS', 'trocar por SaaS', 'sustituir por SaaS'), T('e.g. on-prem email to SaaS', 'ex.: e-mail local para SaaS', 'p. ej. correo local a SaaS'), 'amber'),
          ('Refactor', T('re-architect for the cloud', 'rearquitetar para a nuvem', 'rediseñar para la nube'), T('most effort, most benefit', 'mais esforço, mais ganho', 'más esfuerzo, más ventajas'), 'violet')]
    for i, (n, d, e, col) in enumerate(rs):
        y = 52 + i * 54
        b += box(30, y, 860, 46, col, 10) + text(50, y + 29, n, 14, 800, C[col][1], anchor='start') + text(220, y + 29, d[L], 12, 700, INK, anchor='start') + text(870, y + 29, e[L], 11, 700, MUTED, anchor='end')
    b += arrow(905, 160, 905, 420) + text(W / 2, 448, T('Effort, cost and cloud benefit generally rise from rehost to refactor.', 'Esforço, custo e ganho de nuvem geralmente crescem do rehost ao refactor.', 'El esfuerzo, el coste y la ventaja de la nube suelen crecer de rehost a refactor.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch13_compute(L):
    title = T('Choosing where code runs', 'Escolhendo onde o código roda', 'Elegir dónde se ejecuta el código')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    opts = [(T('Virtual machines', 'Máquinas virtuais', 'Máquinas virtuales'), T('full OS control; you patch everything', 'controle total do SO; você aplica todos os patches', 'control total del SO; tú lo parcheas todo'), T('Azure VMs · EC2 · Compute Engine', 'Azure VMs · EC2 · Compute Engine', 'Azure VMs · EC2 · Compute Engine'), 'blue'),
            (T('Scale sets / groups', 'Scale sets / grupos', 'Scale sets / grupos'), T('identical VMs that scale out and in', 'VMs idênticas que escalam para fora e para dentro', 'VM idénticas que escalan hacia fuera y dentro'), 'VMSS · Auto Scaling groups · MIGs', 'blue'),
            (T('Containers', 'Contêineres', 'Contenedores'), T('portable images on managed Kubernetes', 'imagens portáteis em Kubernetes gerenciado', 'imágenes portables en Kubernetes gestionado'), 'AKS · EKS · GKE · Container Apps · Cloud Run', 'teal'),
            (T('App platforms (PaaS)', 'Plataformas de apps (PaaS)', 'Plataformas de apps (PaaS)'), T('deploy code; platform runs servers', 'publique o código; a plataforma cuida dos servidores', 'despliega código; la plataforma lleva los servidores'), 'App Service · Elastic Beanstalk · App Engine', 'violet'),
            (T('Serverless functions', 'Funções serverless', 'Funciones serverless'), T('run on events, pay per execution', 'rodam por eventos, pagam por execução', 'se ejecutan por eventos, pago por ejecución'), 'Azure Functions · Lambda · Cloud Run functions', 'green')]
    for i, (n, d, ex, col) in enumerate(opts):
        y = 52 + i * 64
        b += box(30 + i * 20, y, 860 - i * 40, 54, col, 10) + text(50 + i * 20, y + 24, n[L], 13, 800, C[col][1], anchor='start') + text(50 + i * 20, y + 44, d[L], 10, 700, INK, anchor='start') + text(870 - i * 20, y + 34, ex if isinstance(ex, str) else ex[L], 10, 700, MUTED, anchor='end')
    b += text(60, 392, T('▲ more control', '▲ mais controle', '▲ más control')[L], 11, 800, C['blue'][1], anchor='start') + text(860, 392, T('less to manage ▼', 'menos a gerenciar ▼', 'menos que gestionar ▼')[L], 11, 800, C['green'][1], anchor='end')
    return svg(W, H, b, title)


def v4_ch13_iac(L):
    title = T('Infrastructure as code workflow', 'Fluxo de infraestrutura como código', 'Flujo de infraestructura como código')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    st = [(T('Write', 'Escrever', 'Escribir'), 'main.tf · main.bicep', 'slate'), (T('Commit + review', 'Commit + revisão', 'Commit + revisión'), T('pull request', 'pull request', 'pull request'), 'blue'),
          (T('Plan', 'Plan', 'Plan'), T('preview the changes', 'prévia das mudanças', 'vista previa de cambios'), 'amber'), (T('Apply', 'Apply', 'Apply'), T('create / update / delete', 'criar / atualizar / apagar', 'crear / actualizar / borrar'), 'teal'),
          (T('State', 'Estado', 'Estado'), T('what was built', 'o que foi construído', 'lo que se construyó'), 'violet')]
    for i, (n, d, col) in enumerate(st):
        x = 24 + i * 180
        b += box(x, 60, 164, 90, col, 12) + text(x + 82, 96, n[L], 13, 800, C[col][1]) + text(x + 82, 124, d if isinstance(d, str) else d[L], 10, 700, INK, mono=isinstance(d, str))
        if i < 4: b += arrow(x + 164, 105, x + 180, 105)
    b += box(30, 176, 420, 196, 'slate', 12) + text(240, 200, T('Declarative tools', 'Ferramentas declarativas', 'Herramientas declarativas')[L], 13, 800, INK)
    for i, t in enumerate(['Terraform · OpenTofu', 'Bicep · ARM templates', 'AWS CloudFormation · CDK', 'Google Infrastructure Manager', T('Pulumi (in a programming language)', 'Pulumi (numa linguagem de programação)', 'Pulumi (en un lenguaje de programación)')]):
        b += text(50, 230 + i * 26, '• ' + (t if isinstance(t, str) else t[L]), 11, 700, INK, anchor='start')
    b += box(470, 176, 420, 196, 'rose', 12) + text(680, 200, T('Rules of thumb', 'Regras práticas', 'Reglas prácticas')[L], 13, 800, C['rose'][1])
    for i, t in enumerate([T('Remote, locked, encrypted state', 'Estado remoto, travado e criptografado', 'Estado remoto, bloqueado y cifrado'), T('No secrets in code; state can hold them', 'Sem segredos no código; o estado pode guardá-los', 'Sin secretos en el código; el estado puede guardarlos'), T('Review every plan before apply', 'Revise todo plan antes do apply', 'Revisa cada plan antes del apply'), T('Modules for reuse, tags everywhere', 'Módulos para reutilizar, tags em tudo', 'Módulos para reutilizar, etiquetas en todo'), T('Change through code, not the console', 'Mude pelo código, não pelo console', 'Cambia mediante el código, no la consola')]):
        b += text(490, 230 + i * 26, '• ' + t[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v4_ch13_deploy(L):
    title = T('Release strategies', 'Estratégias de lançamento', 'Estrategias de despliegue')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    rows = [(T('Rolling', 'Rolling (em ondas)', 'Rolling (por tandas)'), T('replace instances a few at a time', 'troca as instâncias algumas por vez', 'sustituye instancias unas pocas cada vez'), ['v2', 'v2', 'v1', 'v1', 'v1'], 'blue'),
            (T('Blue-green', 'Blue-green', 'Blue-green'), T('switch all traffic to a full new copy', 'muda todo o tráfego para uma cópia nova completa', 'pasa todo el tráfico a una copia nueva completa'), ['v1', 'v1', '|', 'v2', 'v2'], 'teal'),
            (T('Canary', 'Canary', 'Canary'), T('send a small share of traffic to v2, then grow', 'manda uma pequena parte do tráfego para a v2 e cresce', 'envía una pequeña parte del tráfico a v2 y crece'), ['5% v2', '95% v1'], 'amber'),
            (T('Feature flags', 'Feature flags', 'Feature flags'), T('code ships dark; switch features on per user', 'o código vai desligado; ative recursos por usuário', 'el código sale apagado; activa funciones por usuario'), [T('v2 (off)', 'v2 (desligado)', 'v2 (apagado)'), T('on for 10%', 'ligado para 10%', 'activo para 10 %')], 'violet')]
    for i, (n, d, cells, col) in enumerate(rows):
        y = 54 + i * 92
        b += box(30, y, 860, 80, col, 12) + text(50, y + 30, n[L], 14, 800, C[col][1], anchor='start') + text(50, y + 56, d[L], 11, 700, INK, anchor='start')
        if len(cells) == 5:
            for k, c in enumerate(cells):
                if c == '|': continue
                x = 560 + k * 64
                b += box(x, y + 20, 56, 40, 'green' if c == 'v2' else 'slate', 8) + text(x + 28, y + 45, c, 12, 800, INK, mono=True)
            if '|' in cells: b += text(720, y + 45, '⇄', 16, 800, C[col][1])
        else:
            c0 = cells[0] if isinstance(cells[0], str) else cells[0][L]; c1 = cells[1] if isinstance(cells[1], str) else cells[1][L]
            b += box(560, y + 20, 130, 40, 'green', 8) + text(625, y + 45, c0, 11, 800, INK, mono=True)
            b += box(700, y + 20, 170, 40, 'slate', 8) + text(785, y + 45, c1, 11, 800, INK, mono=True)
    b += text(W / 2, 436, T('Every strategy needs health checks, monitoring and a tested rollback.', 'Toda estratégia precisa de checagens de saúde, monitoramento e um rollback testado.', 'Toda estrategia necesita comprobaciones de estado, supervisión y una marcha atrás probada.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch13_phases(L):
    title = T('A migration in phases', 'Uma migração em fases', 'Una migración por fases')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    ph = [(T('Assess', 'Avaliar', 'Evaluar'), T('inventory, dependencies, TCO, 7 Rs', 'inventário, dependências, TCO, 7 Rs', 'inventario, dependencias, TCO, 7 R'), 'slate'),
          (T('Plan', 'Planejar', 'Planificar'), T('landing zone, waves, rollback', 'landing zone, ondas, rollback', 'landing zone, oleadas, marcha atrás'), 'blue'),
          (T('Pilot', 'Piloto', 'Piloto'), T('a low-risk app first', 'um app de baixo risco primeiro', 'primero una app de bajo riesgo'), 'teal'),
          (T('Migrate in waves', 'Migrar em ondas', 'Migrar por oleadas'), T('replicate, test, cut over', 'replicar, testar, virar', 'replicar, probar, cortar'), 'amber'),
          (T('Optimize', 'Otimizar', 'Optimizar'), T('rightsize, decommission old', 'dimensionar, desligar o antigo', 'ajustar tamaños, retirar lo viejo'), 'green')]
    for i, (n, d, col) in enumerate(ph):
        x = 24 + i * 180
        b += box(x, 60, 164, 110, col, 12) + text(x + 82, 96, n[L], 13, 800, C[col][1]) + text(x + 82, 128, d[L], 10, 700, INK, wrapn=22)
        if i < 4: b += arrow(x + 164, 115, x + 180, 115)
    b += box(30, 196, 860, 160, 'amber', 12) + text(W / 2, 220, T('Cut-over weekend for one wave', 'Fim de semana de virada de uma onda', 'Fin de semana de corte de una oleada')[L], 13, 800, C['amber'][1])
    steps = [T('freeze changes', 'congelar mudanças', 'congelar cambios'), T('final sync of data', 'sincronização final dos dados', 'sincronización final de datos'), T('switch DNS / traffic', 'trocar DNS / tráfego', 'cambiar DNS / tráfico'), T('smoke tests', 'testes rápidos', 'pruebas rápidas'), T('go / no-go', 'go / no-go', 'go / no-go')]
    for i, s in enumerate(steps):
        x = 50 + i * 168
        b += box(x, 238, 150, 50, 'slate', 8) + text(x + 75, 268, s[L], 11, 800, INK, wrapn=20)
        if i < 4: b += arrow(x + 150, 263, x + 168, 263)
    b += text(W / 2, 316, T('No-go? Roll back: point DNS at the old system, which was kept running and untouched.', 'No-go? Faça rollback: aponte o DNS para o sistema antigo, mantido rodando e intacto.', '¿No-go? Marcha atrás: apunta el DNS al sistema antiguo, que siguió funcionando intacto.')[L], 11, 700, INK)
    b += text(W / 2, 340, T('Lower DNS TTLs a few days before the cut-over.', 'Reduza os TTLs do DNS alguns dias antes da virada.', 'Baja los TTL del DNS unos días antes del corte.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v4-ch13-rs': v4_ch13_rs, 'v4-ch13-compute': v4_ch13_compute, 'v4-ch13-iac': v4_ch13_iac, 'v4-ch13-deploy': v4_ch13_deploy, 'v4-ch13-phases': v4_ch13_phases})


# ---------- Chapter 14: Azure architecture and core services ----------
def v4_ch14_hierarchy(L):
    title = T('The Azure resource hierarchy', 'A hierarquia de recursos do Azure', 'La jerarquía de recursos de Azure')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    lv = [(T('Tenant root management group', 'Management group raiz do tenant', 'Grupo de administración raíz del tenant'), T('one per Microsoft Entra tenant', 'um por tenant do Microsoft Entra', 'uno por tenant de Microsoft Entra'), 'slate', 1),
          (T('Management groups', 'Management groups', 'Grupos de administración'), T('up to six levels below the root', 'até seis níveis abaixo da raiz', 'hasta seis niveles bajo la raíz'), 'violet', 2),
          (T('Subscriptions', 'Assinaturas', 'Suscripciones'), T('billing and access boundary', 'limite de cobrança e de acesso', 'límite de facturación y de acceso'), 'blue', 3),
          (T('Resource groups', 'Grupos de recursos', 'Grupos de recursos'), T('lifecycle container; not nested', 'contêiner de ciclo de vida; sem aninhar', 'contenedor del ciclo de vida; sin anidar'), 'teal', 4),
          (T('Resources', 'Recursos', 'Recursos'), T('VMs, VNets, storage accounts, databases…', 'VMs, VNets, contas de armazenamento, bancos…', 'VM, VNet, cuentas de almacenamiento, bases de datos…'), 'green', 5)]
    for i, (n, d, col, k) in enumerate(lv):
        y = 54 + i * 78; w = 520 - i * 40; x = 40 + i * 20
        b += box(x, y, w, 62, col, 12) + text(x + 18, y + 26, n[L], 13, 800, C[col][1], anchor='start') + text(x + 18, y + 48, d[L], 10, 700, INK, anchor='start')
        if i < 4: b += arrow(x + 60, y + 62, x + 80, y + 78)
    b += box(620, 54, 270, 374, 'amber', 12) + text(755, 80, T('Inherited downwards', 'Herdado para baixo', 'Se hereda hacia abajo')[L], 13, 800, C['amber'][1])
    for i, t in enumerate([T('Azure Policy assignments', 'Atribuições do Azure Policy', 'Asignaciones de Azure Policy'), T('RBAC role assignments', 'Atribuições de funções RBAC', 'Asignaciones de roles RBAC'), T('Resource locks', 'Bloqueios de recursos', 'Bloqueos de recursos'), T('Budgets (scope)', 'Orçamentos (escopo)', 'Presupuestos (ámbito)')]):
        b += text(640, 116 + i * 28, '• ' + t[L], 11, 700, INK, anchor='start')
    b += text(755, 250, T('Rules', 'Regras', 'Reglas')[L], 13, 800, C['amber'][1])
    for i, t in enumerate([T('a resource is in one group', 'um recurso fica em um grupo', 'un recurso está en un grupo'), T('deleting a group deletes', 'apagar um grupo apaga', 'borrar un grupo borra'), T('  everything in it', '  tudo o que está nele', '  todo lo que contiene'), T('resources can move', 'recursos podem ser movidos', 'los recursos se pueden mover'), T('each child has one parent', 'cada filho tem um pai', 'cada hijo tiene un padre')]):
        b += text(640, 280 + i * 26, ('• ' if not t[L].startswith('  ') else '  ') + t[L].strip(), 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v4_ch14_geo(L):
    title = T('Azure physical infrastructure', 'A infraestrutura física do Azure', 'La infraestructura física de Azure')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 860, 270, 'slate', 14) + text(50, 76, T('Geography (for example Brazil, Europe, United States)', 'Geografia (por exemplo Brasil, Europa, Estados Unidos)', 'Geografía (por ejemplo Brasil, Europa, Estados Unidos)')[L], 12, 800, INK, anchor='start')
    for j, rn in enumerate([T('Region A', 'Região A', 'Región A'), T('Region B (pair)', 'Região B (par)', 'Región B (par)')]):
        x = 50 + j * 430
        b += box(x, 92, 390, 210, 'blue', 12) + text(x + 195, 116, rn[L], 13, 800, C['blue'][1])
        for k in range(3):
            xx = x + 16 + k * 124
            b += box(xx, 132, 110, 120, 'teal', 10) + text(xx + 55, 154, T('Zone %d', 'Zona %d', 'Zona %d')[L] % (k + 1), 12, 800, C['teal'][1])
            for m in range(2):
                b += box(xx + 14, 168 + m * 38, 82, 28, 'slate', 6) + text(xx + 55, 187 + m * 38, T('data center', 'datacenter', 'centro de datos')[L], 9, 700, INK)
        b += text(x + 195, 284, T('own power, cooling, network per zone', 'energia, refrigeração e rede próprias por zona', 'energía, refrigeración y red propias por zona')[L], 10, 700, MUTED)
    b += arrow(440, 196, 480, 196) + arrow(480, 210, 440, 210)
    b += box(30, 336, 420, 66, 'amber', 12) + text(240, 362, T('Region pairs', 'Pares de regiões', 'Pares de regiones')[L], 12, 800, C['amber'][1]) + text(240, 384, T('replication, staggered updates, recovery priority', 'replicação, atualizações escalonadas, prioridade de recuperação', 'replicación, actualizaciones escalonadas, prioridad de recuperación')[L], 10, 700, INK)
    b += box(470, 336, 420, 66, 'violet', 12) + text(680, 362, T('Sovereign regions', 'Regiões soberanas', 'Regiones soberanas')[L], 12, 800, C['violet'][1]) + text(680, 384, T('Azure Government · Azure in China (21Vianet)', 'Azure Government · Azure na China (21Vianet)', 'Azure Government · Azure en China (21Vianet)')[L], 10, 700, INK)
    return svg(W, H, b, title)


def v4_ch14_vm(L):
    title = T('What a VM needs, and how to keep it available', 'Do que uma VM precisa e como mantê-la disponível', 'Lo que necesita una VM y cómo mantenerla disponible')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 400, 360, 'blue', 12) + text(230, 78, T('Resources created with a VM', 'Recursos criados com uma VM', 'Recursos que se crean con una VM')[L], 13, 800, C['blue'][1])
    res = [(T('Size', 'Tamanho', 'Tamaño'), 'Standard_B2s · D4s_v5…'), (T('OS disk + data disks', 'Disco do SO + discos de dados', 'Disco del SO + discos de datos'), T('managed disks', 'discos gerenciados', 'discos administrados')), (T('Network interface (NIC)', 'Interface de rede (NIC)', 'Interfaz de red (NIC)'), T('private IP', 'IP privado', 'IP privada')), (T('Virtual network + subnet', 'Rede virtual + sub-rede', 'Red virtual + subred'), '10.20.2.0/24'), (T('Network security group', 'Grupo de segurança de rede', 'Grupo de seguridad de red'), T('filter rules', 'regras de filtro', 'reglas de filtrado')), (T('Public IP (optional)', 'IP público (opcional)', 'IP pública (opcional)'), T('prefer Bastion', 'prefira o Bastion', 'mejor Bastion'))]
    for i, (n, d) in enumerate(res):
        y = 100 + i * 50
        b += box(50, y, 360, 40, 'slate', 8) + text(66, y + 25, n[L], 11, 800, INK, anchor='start') + text(396, y + 25, d if isinstance(d, str) else d[L], 10, 700, MUTED, anchor='end', mono=isinstance(d, str))
    b += box(450, 52, 440, 360, 'teal', 12) + text(670, 78, T('Availability options', 'Opções de disponibilidade', 'Opciones de disponibilidad')[L], 13, 800, C['teal'][1])
    av = [(T('Single VM', 'VM única', 'VM única'), T('premium SSD disks', 'discos SSD premium', 'discos SSD premium'), '99.9%'),
          (T('Availability set', 'Availability set', 'Conjunto de disponibilidad'), T('up to 3 fault domains, 20 update domains', 'até 3 fault domains, 20 update domains', 'hasta 3 dominios de error y 20 de actualización'), '99.95%'),
          (T('Availability zones', 'Zonas de disponibilidad', 'Zonas de disponibilidad'), T('VMs in two or more zones', 'VMs em duas ou mais zonas', 'VM en dos o más zonas'), '99.99%'),
          (T('Scale set', 'Scale set', 'Scale set'), T('identical VMs, autoscale, zones', 'VMs idênticas, autoescala, zonas', 'VM idénticas, autoescalado, zonas'), T('up to 99.99%', 'até 99,99%', 'hasta 99,99 %'))]
    for i, (n, d, s) in enumerate(av):
        y = 100 + i * 74
        b += box(470, y, 400, 62, 'slate', 10) + text(486, y + 26, n[L], 12, 800, INK, anchor='start') + text(486, y + 48, d[L], 10, 700, MUTED, anchor='start') + text(856, y + 36, s if isinstance(s, str) else s[L], 14, 800, C['teal'][1], anchor='end')
    b += text(670, 402, T('VM uptime SLAs; check the current SLA terms', 'SLAs de disponibilidade de VM; confira os termos atuais', 'SLA de disponibilidad de VM; consulta los términos actuales')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch14_identity(L):
    title = T('Microsoft Entra: identity for Azure and beyond', 'Microsoft Entra: identidade para o Azure e além', 'Microsoft Entra: identidad para Azure y más allá')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += box(330, 52, 260, 90, 'blue', 14) + text(460, 84, 'Microsoft Entra ID', 15, 800, C['blue'][1]) + text(460, 108, T('users · groups · apps · devices', 'usuários · grupos · apps · dispositivos', 'usuarios · grupos · apps · dispositivos')[L], 10, 700, INK) + text(460, 126, T('cloud identity provider', 'provedor de identidade na nuvem', 'proveedor de identidad en la nube')[L], 10, 700, MUTED)
    items = [(30, 52, T('Single sign-on', 'Single sign-on', 'Inicio de sesión único')[L], T('one identity, many apps', 'uma identidade, muitos apps', 'una identidad, muchas apps')[L], 'teal'),
             (30, 152, T('MFA and passwordless', 'MFA e sem senha', 'MFA y sin contraseña')[L], T('Authenticator, passkeys, Hello', 'Authenticator, passkeys, Hello', 'Authenticator, passkeys, Hello')[L], 'teal'),
             (630, 52, 'External ID', T('B2B guests · customer apps', 'convidados B2B · apps de clientes', 'invitados B2B · apps de clientes')[L], 'violet'),
             (630, 152, 'Entra Domain Services', T('managed LDAP, Kerberos, GPO', 'LDAP, Kerberos, GPO gerenciados', 'LDAP, Kerberos y GPO administrados')[L], 'violet')]
    for x, y, n, d, col in items:
        b += box(x, y, 260, 80, col, 12) + text(x + 130, y + 32, n, 13, 800, C[col][1]) + text(x + 130, y + 56, d, 10, 700, INK)
    b += arrow(290, 92, 330, 97) + arrow(290, 192, 330, 120) + arrow(630, 92, 590, 97) + arrow(630, 192, 590, 120)
    b += box(30, 252, 860, 172, 'amber', 12) + text(W / 2, 278, T('Conditional Access: if this, then that', 'Conditional Access: se isto, então aquilo', 'Acceso condicional: si esto, entonces aquello')[L], 13, 800, C['amber'][1])
    cols = [(T('Signals', 'Sinais', 'Señales'), [T('user and group', 'usuário e grupo', 'usuario y grupo'), T('location / IP', 'local / IP', 'ubicación / IP'), T('device state', 'estado do dispositivo', 'estado del dispositivo'), T('app · sign-in risk', 'app · risco do login', 'app · riesgo del inicio')]),
            (T('Decision', 'Decisão', 'Decisión'), [T('allow', 'permitir', 'permitir'), T('require MFA', 'exigir MFA', 'exigir MFA'), T('require compliant device', 'exigir dispositivo em conformidade', 'exigir dispositivo conforme'), T('block', 'bloquear', 'bloquear')]),
            (T('Enforcement', 'Aplicação', 'Aplicación'), [T('access granted', 'acesso concedido', 'acceso concedido'), T('or extra proof', 'ou prova extra', 'o prueba adicional'), T('or denied', 'ou negado', 'o denegado'), ''])]
    for i, (n, rows) in enumerate(cols):
        x = 60 + i * 290
        b += text(x + 110, 306, n[L], 12, 800, INK)
        for j, r in enumerate(rows):
            if r: b += text(x + 110, 330 + j * 22, r[L], 10, 700, INK)
        if i < 2: b += arrow(x + 230, 360, x + 270, 360)
    return svg(W, H, b, title)


def v4_ch14_security(L):
    title = T('Access control, Zero Trust and defense in depth', 'Controle de acesso, Zero Trust e defesa em profundidade', 'Control de acceso, Zero Trust y defensa en profundidad')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 860, 110, 'blue', 12) + text(W / 2, 78, T('Azure RBAC role assignment', 'Atribuição de função do Azure RBAC', 'Asignación de roles de Azure RBAC')[L], 13, 800, C['blue'][1])
    parts = [(T('Security principal', 'Entidade de segurança', 'Entidad de seguridad'), T('user, group, managed identity', 'usuário, grupo, identidade gerenciada', 'usuario, grupo, identidad administrada')), ('+', ''), (T('Role definition', 'Definição de função', 'Definición de rol'), 'Owner · Contributor · Reader'), ('+', ''), (T('Scope', 'Escopo', 'Ámbito'), T('MG, subscription, RG, resource', 'MG, assinatura, RG, recurso', 'MG, suscripción, RG, recurso'))]
    xs = [140, 290, 450, 610, 760]
    for (n, d), x in zip(parts, xs):
        if n == '+': b += text(x, 128, '+', 22, 800, C['blue'][1]); continue
        b += text(x, 112, n[L], 12, 800, INK) + text(x, 136, d if isinstance(d, str) else d[L], 10, 700, MUTED)
    b += box(30, 180, 420, 244, 'teal', 12) + text(240, 206, T('Zero Trust principles', 'Princípios do Zero Trust', 'Principios de Zero Trust')[L], 13, 800, C['teal'][1])
    for i, (n, d) in enumerate([(T('Verify explicitly', 'Verificar explicitamente', 'Verificar explícitamente'), T('check identity, device, location every time', 'conferir identidade, dispositivo e local sempre', 'comprobar identidad, dispositivo y ubicación siempre')), (T('Use least privilege', 'Usar o menor privilégio', 'Usar el mínimo privilegio'), T('just enough, just in time', 'só o necessário, só quando necessário', 'lo justo, solo cuando hace falta')), (T('Assume breach', 'Supor violação', 'Suponer brecha'), T('segment, encrypt, monitor', 'segmentar, criptografar, monitorar', 'segmentar, cifrar, supervisar'))]):
        b += text(50, 246 + i * 58, n[L], 12, 800, INK, anchor='start') + text(50, 268 + i * 58, d[L], 10, 700, MUTED, anchor='start')
    b += box(470, 180, 420, 244, 'slate', 12) + text(680, 206, T('Defense-in-depth layers', 'Camadas da defesa em profundidade', 'Capas de defensa en profundidad')[L], 13, 800, INK)
    layers = [T('Physical security', 'Segurança física', 'Seguridad física'), T('Identity and access', 'Identidade e acesso', 'Identidad y acceso'), T('Perimeter', 'Perímetro', 'Perímetro'), T('Network', 'Rede', 'Red'), T('Compute', 'Computação', 'Proceso'), T('Application', 'Aplicação', 'Aplicación'), T('Data', 'Dados', 'Datos')]
    for i, l in enumerate(layers):
        w = 380 - i * 30; x = 680 - w / 2
        b += box(x, 220 + i * 28, w, 24, ['slate', 'blue', 'amber', 'teal', 'violet', 'green', 'rose'][i], 6) + text(680, 237 + i * 28, l[L], 10, 800, INK)
    return svg(W, H, b, title)


FIGS.update({'v4-ch14-hierarchy': v4_ch14_hierarchy, 'v4-ch14-geo': v4_ch14_geo, 'v4-ch14-vm': v4_ch14_vm, 'v4-ch14-identity': v4_ch14_identity, 'v4-ch14-security': v4_ch14_security})


# ---------- Chapter 15: Azure management, governance and cost ----------
def v4_ch15_cost(L):
    title = T('What drives an Azure bill, and how to lower it', 'O que define a conta do Azure e como reduzi-la', 'Qué determina la factura de Azure y cómo reducirla')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 420, 372, 'rose', 12) + text(240, 78, T('Cost factors', 'Fatores de custo', 'Factores de coste')[L], 13, 800, C['rose'][1])
    fac = [(T('Resource type and size', 'Tipo e tamanho do recurso', 'Tipo y tamaño del recurso'), T('VM series, storage tier, SKU', 'série de VM, camada, SKU', 'serie de VM, nivel, SKU')),
           (T('Consumption', 'Consumo', 'Consumo'), T('hours, GB, transactions, executions', 'horas, GB, transações, execuções', 'horas, GB, transacciones, ejecuciones')),
           (T('Region', 'Região', 'Región'), T('the same service costs differently', 'o mesmo serviço custa diferente', 'el mismo servicio cuesta distinto')),
           (T('Network traffic', 'Tráfego de rede', 'Tráfico de red'), T('data out and between regions is billed', 'saída e entre regiões são cobradas', 'la salida y entre regiones se cobran')),
           (T('Subscription and offer', 'Assinatura e oferta', 'Suscripción y oferta'), T('free, pay-as-you-go, EA, CSP', 'gratuita, pay-as-you-go, EA, CSP', 'gratuita, pago por uso, EA, CSP')),
           (T('Maintenance and sprawl', 'Manutenção e sobras', 'Mantenimiento y restos'), T('orphaned disks, IPs, snapshots', 'discos, IPs e snapshots órfãos', 'discos, IP e instantáneas huérfanos'))]
    for i, (n, d) in enumerate(fac):
        y = 96 + i * 54
        b += box(48, y, 384, 46, 'slate', 8) + text(62, y + 20, n[L], 11, 800, INK, anchor='start') + text(62, y + 37, d[L], 10, 700, MUTED, anchor='start')
    b += box(470, 52, 420, 372, 'green', 12) + text(680, 78, T('Ways to save', 'Formas de economizar', 'Formas de ahorrar')[L], 13, 800, C['green'][1])
    sav = [(T('Right-size and shut down', 'Dimensionar e desligar', 'Ajustar tamaño y apagar'), T('Advisor finds idle resources', 'o Advisor acha recursos ociosos', 'Advisor detecta recursos inactivos')),
           (T('Reservations', 'Reservas', 'Reservas'), T('1 or 3 years for steady workloads', '1 ou 3 anos para cargas estáveis', '1 o 3 años para cargas estables')),
           (T('Savings plans', 'Savings plans', 'Planes de ahorro'), T('hourly commitment, flexible', 'compromisso por hora, flexível', 'compromiso por hora, flexible')),
           (T('Spot VMs', 'VMs spot', 'VM de acceso puntual'), T('spare capacity; can be evicted', 'capacidade ociosa; podem ser removidas', 'capacidad sobrante; pueden desalojarse')),
           (T('Azure Hybrid Benefit', 'Azure Hybrid Benefit', 'Ventaja híbrida de Azure'), T('reuse Windows Server and SQL licenses', 'reusar licenças Windows Server e SQL', 'reutilizar licencias Windows Server y SQL')),
           (T('Budgets and tags', 'Orçamentos e tags', 'Presupuestos y etiquetas'), T('see who spends and get alerts', 'ver quem gasta e receber alertas', 'ver quién gasta y recibir alertas'))]
    for i, (n, d) in enumerate(sav):
        y = 96 + i * 54
        b += box(488, y, 384, 46, 'slate', 8) + text(502, y + 20, n[L], 11, 800, INK, anchor='start') + text(502, y + 37, d[L], 10, 700, MUTED, anchor='start')
    return svg(W, H, b, title)


def v4_ch15_budget(L):
    title = T('Cost Management: budgets, forecasts and alerts', 'Cost Management: orçamentos, previsões e alertas', 'Cost Management: presupuestos, previsiones y alertas')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    x0, y0, w, h = 90, 60, 560, 290
    b += f'<line x1="{x0}" y1="{y0 + h}" x2="{x0 + w}" y2="{y0 + h}" stroke="{INK}" stroke-width="1.5"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + h}" stroke="{INK}" stroke-width="1.5"/>'
    sc = lambda v: y0 + h - v / 1300 * h
    for v in (500, 800, 1000):
        col = {500: C['teal'][1], 800: C['amber'][1], 1000: C['rose'][1]}[v]
        b += f'<line x1="{x0}" y1="{sc(v):.0f}" x2="{x0 + w}" y2="{sc(v):.0f}" stroke="{col}" stroke-dasharray="6 4" stroke-width="1.5"/>'
        b += text(x0 - 8, sc(v) + 4, str(v), 10, 700, col, anchor='end')
    b += text(x0 + 300, sc(1000) - 8, T('budget 1000', 'orçamento 1000', 'presupuesto 1000')[L], 10, 800, C['rose'][1], anchor='end')
    daily = [28, 30, 31, 29, 33, 35, 52, 55, 58, 60]; cum = []; s = 0
    for d in daily: s += d; cum.append(s)
    px = lambda d: x0 + d / 30 * w
    pts = ' '.join(f'{px(i + 1):.0f},{sc(v):.0f}' for i, v in enumerate(cum))
    b += f'<polyline points="{px(0):.0f},{sc(0):.0f} {pts}" fill="none" stroke="{C["blue"][1]}" stroke-width="3"/>'
    b += f'<line x1="{px(10):.0f}" y1="{sc(cum[-1]):.0f}" x2="{px(30):.0f}" y2="{sc(cum[-1] / 10 * 30):.0f}" stroke="{C["blue"][1]}" stroke-dasharray="4 4" stroke-width="2"/>'
    b += text(px(30) - 4, sc(1233) - 8, T('forecast 1233', 'previsão 1233', 'previsión 1233')[L], 10, 800, C['blue'][1], anchor='end')
    b += text(px(10) + 6, sc(cum[-1]) + 18, T('spent 411 by day 10', 'gasto 411 até o dia 10', 'gastado 411 al día 10')[L], 10, 800, INK, anchor='start')
    b += text(x0 + w / 2, y0 + h + 30, T('day of the month (1–30)', 'dia do mês (1–30)', 'día del mes (1–30)')[L], 11, 700, MUTED)
    b += box(680, 60, 210, 290, 'slate', 12) + text(785, 86, T('Alert types', 'Tipos de alerta', 'Tipos de alerta')[L], 13, 800, INK)
    for i, (n, d) in enumerate([(T('Budget: actual', 'Orçamento: real', 'Presupuesto: real'), T('spent passed 50/80/100%', 'gasto passou de 50/80/100%', 'gasto superó 50/80/100 %')), (T('Budget: forecast', 'Orçamento: previsão', 'Presupuesto: previsión'), T('heading over the budget', 'caminhando para estourar', 'camino de superarlo')), (T('Credit', 'Crédito', 'Crédito'), T('Azure credit running low', 'crédito do Azure acabando', 'crédito de Azure agotándose')), (T('Anomaly', 'Anomalia', 'Anomalía'), T('unusual daily spend', 'gasto diário incomum', 'gasto diario inusual'))]):
        b += text(700, 122 + i * 56, n[L], 11, 800, INK, anchor='start') + text(700, 142 + i * 56, d[L], 10, 700, MUTED, anchor='start')
    return svg(W, H, b, title)


def v4_ch15_govern(L):
    title = T('Governance tools: who, what and how', 'Ferramentas de governança: quem, o quê e como', 'Herramientas de gobernanza: quién, qué y cómo')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    cols = [('blue', 'Azure RBAC', T('WHO can do which actions', 'QUEM pode fazer quais ações', 'QUIÉN puede hacer qué acciones'), [T('roles at a scope', 'funções em um escopo', 'roles en un ámbito'), T('Contributor can create a VM…', 'Contributor pode criar uma VM…', 'Contributor puede crear una VM…')]),
            ('violet', 'Azure Policy', T('WHAT may exist, and how', 'O QUE pode existir, e como', 'QUÉ puede existir, y cómo'), [T('…but only in allowed regions', '…mas só em regiões permitidas', '…pero solo en regiones permitidas'), T('deny · audit · modify · deploy', 'deny · audit · modify · deploy', 'deny · audit · modify · deploy')]),
            ('amber', T('Resource locks', 'Bloqueios', 'Bloqueos')[L], T('PROTECT from delete or change', 'PROTEGER de exclusão ou alteração', 'PROTEGER de borrado o cambio'), [T('CanNotDelete · ReadOnly', 'CanNotDelete · ReadOnly', 'CanNotDelete · ReadOnly'), T('apply even to Owners', 'valem até para Owners', 'se aplican incluso a Owner')])]
    for i, (col, n, d, rows) in enumerate(cols):
        x = 30 + i * 290
        b += box(x, 52, 270, 210, col, 12) + text(x + 135, 82, n, 14, 800, C[col][1]) + text(x + 135, 108, d[L], 10, 800, INK)
        for j, r in enumerate(rows):
            b += text(x + 135, 150 + j * 30, r[L], 11, 700, INK)
        b += text(x + 135, 236, T('inherited downwards', 'herdado para baixo', 'se hereda hacia abajo')[L], 10, 700, MUTED)
    b += box(30, 280, 860, 136, 'teal', 12) + text(W / 2, 306, 'Microsoft Purview', 14, 800, C['teal'][1])
    b += text(W / 2, 330, T('data governance, risk and compliance across Azure, Microsoft 365, on-premises and other clouds', 'governança de dados, risco e conformidade no Azure, Microsoft 365, local e outras nuvens', 'gobernanza de datos, riesgo y cumplimiento en Azure, Microsoft 365, local y otras nubes')[L], 11, 700, INK)
    for i, t in enumerate([T('discover and classify data', 'descobrir e classificar dados', 'descubrir y clasificar datos'), T('data map and catalog', 'mapa e catálogo de dados', 'mapa y catálogo de datos'), T('protect sensitive data', 'proteger dados sensíveis', 'proteger datos sensibles'), T('compliance management', 'gestão de conformidade', 'gestión del cumplimiento')]):
        x = 130 + i * 220
        b += box(x - 95, 352, 190, 44, 'slate', 8) + text(x, 379, t[L], 10, 800, INK)
    return svg(W, H, b, title)


def v4_ch15_tools(L):
    title = T('Every tool talks to Azure Resource Manager', 'Toda ferramenta conversa com o Azure Resource Manager', 'Todas las herramientas hablan con Azure Resource Manager')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    tools = [(T('Azure portal', 'Portal do Azure', 'Portal de Azure'), T('web GUI', 'interface web', 'interfaz web')), ('Cloud Shell', T('browser shell, Bash or PowerShell', 'shell no navegador, Bash ou PowerShell', 'shell en el navegador, Bash o PowerShell')), ('Azure CLI', 'az vm create …'), ('Azure PowerShell', 'New-AzVM …'), (T('IaC templates', 'Templates IaC', 'Plantillas IaC'), 'ARM JSON · Bicep · Terraform'), ('SDKs / REST', T('code and pipelines', 'código e pipelines', 'código y canalizaciones'))]
    for i, (n, d) in enumerate(tools):
        x = 30 + (i % 3) * 290; y = 52 + (i // 3) * 74
        b += box(x, y, 270, 62, 'blue', 10) + text(x + 135, y + 26, n if isinstance(n, str) else n[L], 12, 800, C['blue'][1]) + text(x + 135, y + 48, d if isinstance(d, str) else d[L], 10, 700, INK, mono=isinstance(d, str))
    b += arrow(460, 202, 460, 226)
    b += box(30, 228, 860, 70, 'violet', 12) + text(W / 2, 256, 'Azure Resource Manager (ARM)', 14, 800, C['violet'][1]) + text(W / 2, 280, T('authenticates · checks RBAC, Policy and locks · sends the request to the resource provider', 'autentica · verifica RBAC, Policy e bloqueios · envia a requisição ao provedor de recursos', 'autentica · comprueba RBAC, Policy y bloqueos · envía la solicitud al proveedor de recursos')[L], 11, 700, INK)
    b += arrow(300, 298, 250, 322) + arrow(620, 298, 670, 322)
    b += box(30, 324, 420, 86, 'teal', 12) + text(240, 352, T('Azure resources', 'Recursos do Azure', 'Recursos de Azure')[L], 13, 800, C['teal'][1]) + text(240, 378, T('VMs, networks, storage, databases…', 'VMs, redes, armazenamento, bancos…', 'VM, redes, almacenamiento, bases de datos…')[L], 10, 700, INK)
    b += box(470, 324, 420, 86, 'amber', 12) + text(680, 352, T('Azure Arc: resources outside Azure', 'Azure Arc: recursos fora do Azure', 'Azure Arc: recursos fuera de Azure')[L], 13, 800, C['amber'][1]) + text(680, 378, T('servers, Kubernetes, SQL on-premises or in other clouds', 'servidores, Kubernetes, SQL locais ou em outras nuvens', 'servidores, Kubernetes y SQL locales o en otras nubes')[L], 10, 700, INK)
    return svg(W, H, b, title)


def v4_ch15_monitor(L):
    title = T('Monitoring tools in Azure', 'Ferramentas de monitoramento do Azure', 'Herramientas de supervisión de Azure')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 270, 372, 'green', 12) + text(165, 80, 'Azure Advisor', 14, 800, C['green'][1]) + text(165, 102, T('personalized recommendations', 'recomendações personalizadas', 'recomendaciones personalizadas')[L], 10, 700, INK)
    for i, t in enumerate([T('Reliability', 'Confiabilidade', 'Confiabilidad'), T('Security', 'Segurança', 'Seguridad'), T('Performance', 'Desempenho', 'Rendimiento'), T('Cost', 'Custo', 'Coste'), T('Operational excellence', 'Excelência operacional', 'Excelencia operativa')]):
        b += box(50, 124 + i * 56, 230, 44, 'slate', 8) + text(165, 151 + i * 56, t[L], 11, 800, INK)
    b += box(320, 52, 270, 372, 'amber', 12) + text(455, 80, 'Azure Service Health', 14, 800, C['amber'][1])
    for i, (n, d) in enumerate([(T('Azure status', 'Azure status', 'Estado de Azure'), T('global view, all regions', 'visão global, todas as regiões', 'vista global, todas las regiones')), (T('Service health', 'Service health', 'Estado del servicio'), T('the services and regions you use', 'os serviços e regiões que você usa', 'los servicios y regiones que usas')), (T('Resource health', 'Resource health', 'Estado de los recursos'), T('one VM, one database…', 'uma VM, um banco…', 'una VM, una base de datos…'))]):
        w = 230 - i * 30
        b += box(455 - w / 2, 108 + i * 96, w, 80, 'slate', 10) + text(455, 140 + i * 96, n[L], 12, 800, INK) + text(455, 164 + i * 96, d[L], 10, 700, MUTED)
    b += text(455, 404, T('outages, maintenance, advisories', 'interrupções, manutenções, avisos', 'interrupciones, mantenimiento, avisos')[L], 10, 700, INK)
    b += box(610, 52, 280, 372, 'blue', 12) + text(750, 80, 'Azure Monitor', 14, 800, C['blue'][1])
    for i, (n, d) in enumerate([(T('Collect', 'Coletar', 'Recopilar'), T('metrics · logs · traces', 'métricas · logs · traces', 'métricas · registros · trazas')), ('Log Analytics', T('query logs with KQL', 'consultar logs com KQL', 'consultar registros con KQL')), (T('Alerts', 'Alertas', 'Alertas'), T('rule → action group', 'regra → grupo de ações', 'regla → grupo de acciones')), ('Application Insights', T('app performance and failures', 'desempenho e falhas do app', 'rendimiento y errores de la app'))]):
        y = 104 + i * 76
        b += box(630, y, 240, 62, 'slate', 10) + text(750, y + 26, n if isinstance(n, str) else n[L], 12, 800, INK) + text(750, y + 48, d[L], 10, 700, MUTED)
        if i < 3: b += arrow(750, y + 62, 750, y + 76)
    return svg(W, H, b, title)


FIGS.update({'v4-ch15-cost': v4_ch15_cost, 'v4-ch15-budget': v4_ch15_budget, 'v4-ch15-govern': v4_ch15_govern, 'v4-ch15-tools': v4_ch15_tools, 'v4-ch15-monitor': v4_ch15_monitor})


# ---------- Chapter 16: Cloud operations ----------
def v4_ch16_observe(L):
    title = T('Observability: metrics, logs and traces', 'Observabilidade: métricas, logs e traces', 'Observabilidad: métricas, registros y trazas')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    pil = [('blue', T('Metrics', 'Métricas', 'Métricas'), T('numbers over time', 'números ao longo do tempo', 'números a lo largo del tiempo'), T('CPU 82% · 1,250 req/s', 'CPU 82% · 1.250 req/s', 'CPU 82 % · 1.250 sol/s'), T('cheap, fast alerts, trends', 'baratas, alertas rápidos, tendências', 'baratas, alertas rápidas, tendencias')),
           ('violet', T('Logs', 'Logs', 'Registros'), T('timestamped events', 'eventos com data e hora', 'eventos con fecha y hora'), '12:04:31 ERROR db timeout', T('detail: what exactly happened', 'detalhe: o que aconteceu exatamente', 'detalle: qué pasó exactamente')),
           ('teal', T('Traces', 'Traces', 'Trazas'), T('one request across services', 'uma requisição entre serviços', 'una solicitud entre servicios'), 'web 40ms → api 30ms → db 900ms', T('where the time went', 'onde o tempo foi gasto', 'dónde se fue el tiempo'))]
    for i, (col, n, d, ex, use) in enumerate(pil):
        x = 30 + i * 290
        b += box(x, 52, 270, 190, col, 12) + text(x + 135, 82, n[L], 15, 800, C[col][1]) + text(x + 135, 106, d[L], 11, 700, INK)
        b += box(x + 14, 124, 242, 40, 'slate', 8) + text(x + 135, 149, ex if isinstance(ex, str) else ex[L], 10, 700, INK, mono=True)
        b += text(x + 135, 196, use[L], 10, 700, MUTED)
    b += box(30, 260, 860, 156, 'amber', 12) + text(W / 2, 286, T('The four golden signals of a user-facing service', 'Os quatro sinais de ouro de um serviço usado por pessoas', 'Las cuatro señales doradas de un servicio de cara al usuario')[L], 13, 800, C['amber'][1])
    sig = [(T('Latency', 'Latência', 'Latencia'), T('how long requests take', 'quanto as requisições demoram', 'cuánto tardan las solicitudes')), (T('Traffic', 'Tráfego', 'Tráfico'), T('how much demand', 'quanta demanda', 'cuánta demanda')), (T('Errors', 'Erros', 'Errores'), T('how many requests fail', 'quantas requisições falham', 'cuántas solicitudes fallan')), (T('Saturation', 'Saturação', 'Saturación'), T('how full the resources are', 'quão cheios estão os recursos', 'cuán llenos están los recursos'))]
    for i, (n, d) in enumerate(sig):
        x = 50 + i * 210
        b += box(x, 304, 190, 92, 'slate', 10) + text(x + 95, 340, n[L], 13, 800, INK) + text(x + 95, 366, d[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch16_scale(L):
    title = T('Scaling: up, out and automatically', 'Escalonamento: vertical, horizontal e automático', 'Escalado: vertical, horizontal y automático')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 270, 200, 'blue', 12) + text(165, 78, T('Vertical (scale up)', 'Vertical (scale up)', 'Vertical (scale up)')[L], 13, 800, C['blue'][1])
    b += box(70, 104, 60, 60, 'slate', 8) + text(100, 139, '2 vCPU', 10, 800, INK) + arrow(136, 134, 160, 134) + box(166, 94, 100, 80, 'slate', 8) + text(216, 139, '8 vCPU', 11, 800, INK)
    b += text(165, 200, T('bigger machine; often a restart', 'máquina maior; muitas vezes reinicia', 'máquina mayor; a menudo reinicia')[L], 10, 700, INK) + text(165, 222, T('has an upper limit', 'tem um limite máximo', 'tiene un límite superior')[L], 10, 700, MUTED)
    b += box(320, 52, 270, 200, 'teal', 12) + text(455, 78, T('Horizontal (scale out)', 'Horizontal (scale out)', 'Horizontal (scale out)')[L], 13, 800, C['teal'][1])
    for i in range(4):
        b += box(348 + i * 56, 110, 46, 46, 'slate', 8) + text(371 + i * 56, 138, 'VM', 10, 800, INK)
    b += text(455, 200, T('more machines behind a load balancer', 'mais máquinas atrás de um balanceador', 'más máquinas tras un equilibrador')[L], 10, 700, INK) + text(455, 222, T('needs stateless apps', 'exige apps sem estado', 'exige apps sin estado')[L], 10, 700, MUTED)
    b += box(610, 52, 280, 200, 'violet', 12) + text(750, 78, T('Autoscaling triggers', 'Gatilhos de autoescala', 'Disparadores de autoescalado')[L], 13, 800, C['violet'][1])
    for i, t in enumerate([T('metric: CPU > 70% for 5 min', 'métrica: CPU > 70% por 5 min', 'métrica: CPU > 70 % durante 5 min'), T('schedule: 8 VMs at 08:00', 'agenda: 8 VMs às 08:00', 'programa: 8 VM a las 08:00'), T('event: queue > 1,000 messages', 'evento: fila > 1.000 mensagens', 'evento: cola > 1.000 mensajes'), T('limits: min 2, max 10', 'limites: mín. 2, máx. 10', 'límites: mín. 2, máx. 10')]):
        b += text(630, 112 + i * 34, '• ' + t[L], 11, 700, INK, anchor='start')
    b += box(30, 270, 860, 146, 'amber', 12) + text(W / 2, 296, T('A good autoscale policy', 'Uma boa política de autoescala', 'Una buena política de autoescalado')[L], 13, 800, C['amber'][1])
    for i, (n, d) in enumerate([(T('Scale out fast', 'Crescer rápido', 'Crecer rápido'), T('users feel overload at once', 'usuários sentem a sobrecarga na hora', 'la sobrecarga se nota al instante')), (T('Scale in slowly', 'Encolher devagar', 'Reducir despacio'), T('long cooldown avoids flapping', 'cooldown longo evita oscilação', 'un enfriamiento largo evita oscilar')), (T('Leave a gap', 'Deixe uma folga', 'Deja un margen'), T('e.g. out > 70%, in < 40%', 'ex.: crescer > 70%, encolher < 40%', 'p. ej. crecer > 70 %, reducir < 40 %')), (T('Set min and max', 'Defina mín. e máx.', 'Fija mín. y máx.'), T('availability floor, cost ceiling', 'piso de disponibilidade, teto de custo', 'suelo de disponibilidad, techo de coste'))]):
        x = 50 + i * 210
        b += box(x, 314, 190, 84, 'slate', 10) + text(x + 95, 346, n[L], 12, 800, INK) + text(x + 95, 372, d[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch16_patch(L):
    title = T('Keeping systems current: patch in place or replace', 'Manter os sistemas atualizados: corrigir no lugar ou substituir', 'Mantener los sistemas al día: parchear en el sitio o sustituir')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 420, 230, 'blue', 12) + text(240, 78, T('Patch in place (mutable)', 'Corrigir no lugar (mutável)', 'Parchear en el sitio (mutable)')[L], 13, 800, C['blue'][1])
    st = [T('test the patch on a pilot group', 'testar o patch num grupo piloto', 'probar el parche en un grupo piloto'), T('maintenance window, change approved', 'janela de manutenção, mudança aprovada', 'ventana de mantenimiento, cambio aprobado'), T('rolling: a few servers at a time', 'em ondas: poucos servidores por vez', 'por oleadas: pocos servidores a la vez'), T('check health, then the next batch', 'conferir a saúde e seguir para o próximo lote', 'comprobar el estado y pasar al siguiente lote'), T('risk: servers drift apart', 'risco: os servidores ficam diferentes', 'riesgo: los servidores se desvían')]
    for i, t in enumerate(st):
        b += text(50, 112 + i * 34, f'{i + 1}. ' + t[L], 11, 700, INK if i < 4 else C['rose'][1], anchor='start')
    b += box(470, 52, 420, 230, 'teal', 12) + text(680, 78, T('Replace (immutable)', 'Substituir (imutável)', 'Sustituir (inmutable)')[L], 13, 800, C['teal'][1])
    flow = [T('build a new golden image', 'gerar uma nova imagem padrão', 'crear una nueva imagen dorada'), T('scan and test it in a pipeline', 'verificar e testar num pipeline', 'analizarla y probarla en una canalización'), T('deploy new instances', 'implantar instâncias novas', 'implementar instancias nuevas'), T('shift traffic, delete the old ones', 'mover o tráfego, apagar as antigas', 'mover el tráfico, eliminar las antiguas'), T('every server identical', 'todos os servidores idênticos', 'todos los servidores idénticos')]
    for i, t in enumerate(flow):
        b += text(490, 112 + i * 34, f'{i + 1}. ' + t[L], 11, 700, INK if i < 4 else C['green'][1], anchor='start')
    b += box(30, 300, 860, 108, 'slate', 12) + text(W / 2, 326, T('Lifecycle you must track', 'Ciclo de vida que você precisa acompanhar', 'Ciclo de vida que debes seguir')[L], 13, 800, INK)
    for i, (n, d) in enumerate([(T('OS and apps', 'SO e apps', 'SO y apps'), T('security updates', 'atualizações de segurança', 'actualizaciones de seguridad')), (T('Firmware and agents', 'Firmware e agentes', 'Firmware y agentes'), T('hosts, drivers, tools', 'hosts, drivers, ferramentas', 'hosts, controladores, herramientas')), (T('Versions', 'Versões', 'Versiones'), T('runtimes, Kubernetes, DBs', 'runtimes, Kubernetes, bancos', 'runtimes, Kubernetes, BD')), (T('End of life', 'Fim de vida', 'Fin de vida'), T('deprecations and retirements', 'descontinuações e aposentadorias', 'retiradas y fin de soporte'))]):
        x = 50 + i * 210
        b += text(x + 95, 360, n[L], 12, 800, INK) + text(x + 95, 382, d[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch16_backup(L):
    title = T('Backup types and the 3-2-1 rule', 'Tipos de backup e a regra 3-2-1', 'Tipos de copia de seguridad y la regla 3-2-1')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    days = [T('Sun', 'Dom', 'Dom'), T('Mon', 'Seg', 'Lun'), T('Tue', 'Ter', 'Mar'), T('Wed', 'Qua', 'Mié')]
    rows = [(T('Incremental', 'Incremental', 'Incremental'), [('full', 150), ('inc', 30), ('inc', 30), ('inc', 30)], T('restore: full + every incremental', 'restaurar: completo + cada incremental', 'restaurar: completa + cada incremental')),
            (T('Differential', 'Diferencial', 'Diferencial'), [('full', 150), ('diff', 30), ('diff', 60), ('diff', 90)], T('restore: full + the last differential', 'restaurar: completo + o último diferencial', 'restaurar: completa + la última diferencial'))]
    for r, (n, cells, note) in enumerate(rows):
        y = 60 + r * 110
        b += text(40, y + 34, n[L], 13, 800, INK, anchor='start')
        for i, (k, w) in enumerate(cells):
            x = 200 + i * 130
            col = 'blue' if k == 'full' else ('teal' if k == 'inc' else 'violet')
            b += text(x + 55, y, days[i][L], 10, 800, MUTED)
            b += box(x, y + 12, max(26, w * 0.7), 40, col, 8)
            lab = {'full': T('full', 'completo', 'completa'), 'inc': T('changes since yesterday', 'mudanças desde ontem', 'cambios desde ayer'), 'diff': T('since Sunday', 'desde domingo', 'desde el domingo')}[k][L]
            b += text(x, y + 70, lab, 9, 700, INK, anchor='start')
        b += text(740, y + 34, note[L], 10, 800, C['rose'][1], anchor='start', wrapn=24)
    b += box(30, 280, 860, 146, 'green', 12) + text(W / 2, 306, T('3-2-1 (and the extra 1-0)', '3-2-1 (e o 1-0 extra)', '3-2-1 (y el 1-0 adicional)')[L], 13, 800, C['green'][1])
    for i, (n, d) in enumerate([('3', T('copies of the data', 'cópias dos dados', 'copias de los datos')), ('2', T('different media or services', 'mídias ou serviços diferentes', 'soportes o servicios distintos')), ('1', T('copy off-site / other region', 'cópia fora do local / outra região', 'copia fuera del sitio / otra región')), ('1', T('copy immutable or offline', 'cópia imutável ou offline', 'copia inmutable o sin conexión')), ('0', T('errors in restore tests', 'erros nos testes de restauração', 'errores en las pruebas de restauración'))]):
        x = 50 + i * 168
        b += box(x, 324, 150, 84, 'slate', 10) + text(x + 75, 360, n, 22, 800, C['green'][1]) + text(x + 75, 390, d[L], 9, 700, INK, wrapn=22)
    return svg(W, H, b, title)


def v4_ch16_dr(L):
    title = T('Disaster recovery strategies: cost against recovery time', 'Estratégias de recuperação de desastres: custo contra tempo de recuperação', 'Estrategias de recuperación ante desastres: coste frente a tiempo de recuperación')[L]
    W, H = 920, 390; b = text(W / 2, 30, title, 19, 700)
    st = [('slate', T('Backup and restore', 'Backup e restauração', 'Copia y restauración'), T('cold site', 'site frio', 'sitio frío'), T('RTO hours–days', 'RTO horas–dias', 'RTO horas–días'), T('RPO last backup', 'RPO último backup', 'RPO última copia'), '$'),
          ('blue', T('Pilot light', 'Pilot light', 'Piloto encendido'), T('data replicated, servers off', 'dados replicados, servidores desligados', 'datos replicados, servidores apagados'), T('RTO tens of minutes', 'RTO dezenas de minutos', 'RTO decenas de minutos'), T('RPO minutes', 'RPO minutos', 'RPO minutos'), '$$'),
          ('teal', T('Warm standby', 'Warm standby', 'Espera en caliente reducida'), T('warm site, small copy running', 'site morno, cópia pequena rodando', 'sitio templado, copia pequeña en marcha'), T('RTO minutes', 'RTO minutos', 'RTO minutos'), T('RPO seconds–minutes', 'RPO segundos–minutos', 'RPO segundos–minutos'), '$$$'),
          ('violet', T('Active-active', 'Ativo-ativo', 'Activo-activo'), T('hot site, full capacity in both', 'site quente, capacidade total nos dois', 'sitio caliente, capacidad total en ambos'), T('RTO near zero', 'RTO perto de zero', 'RTO casi cero'), T('RPO near zero', 'RPO perto de zero', 'RPO casi cero'), '$$$$')]
    for i, (col, n, d, rto, rpo, cost) in enumerate(st):
        x = 30 + i * 218; hgt = 150 + i * 40; y = 288 - hgt
        b += box(x, y + 40, 200, hgt, col, 12) + text(x + 100, y + 66, n[L], 12, 800, C[col][1]) + text(x + 100, y + 90, d[L], 9, 700, INK, wrapn=30)
        b += text(x + 100, y + 120, rto[L], 10, 800, INK) + text(x + 100, y + 140, rpo[L], 10, 800, INK) + text(x + 100, y + 172, cost, 16, 800, C['rose'][1])
    b += arrow(40, 348, 880, 348) + text(W / 2, 372, T('more cost and complexity → faster recovery, less data lost', 'mais custo e complexidade → recuperação mais rápida, menos dados perdidos', 'más coste y complejidad → recuperación más rápida, menos datos perdidos')[L], 11, 800, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v4-ch16-observe': v4_ch16_observe, 'v4-ch16-scale': v4_ch16_scale, 'v4-ch16-patch': v4_ch16_patch, 'v4-ch16-backup': v4_ch16_backup, 'v4-ch16-dr': v4_ch16_dr})


# ---------- Chapter 17: Cloud security ----------
def v4_ch17_shared(L):
    title = T('Shared responsibility: who secures what', 'Responsabilidade compartilhada: quem protege o quê', 'Responsabilidad compartida: quién protege qué')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    layers = [T('Data and content', 'Dados e conteúdo', 'Datos y contenido'), T('Identities and access', 'Identidades e acesso', 'Identidades y acceso'), T('Applications', 'Aplicações', 'Aplicaciones'), T('Network controls', 'Controles de rede', 'Controles de red'), T('Operating system', 'Sistema operacional', 'Sistema operativo'), T('Virtualization', 'Virtualização', 'Virtualización'), T('Physical hosts, network, data center', 'Hosts físicos, rede, datacenter', 'Hosts físicos, red, centro de datos')]
    # 'c' customer, 's' shared, 'p' provider
    own = {'On-prem': 'ccccccc', 'IaaS': 'cccccpp', 'PaaS': 'ccsspppp'[:7], 'SaaS': 'ccspppp'}
    cols = [(T('On-premises', 'Local', 'Local'), 'On-prem'), ('IaaS', 'IaaS'), ('PaaS', 'PaaS'), ('SaaS', 'SaaS')]
    for i, l in enumerate(layers):
        b += text(30, 92 + i * 46, l[L], 11, 800, INK, anchor='start')
    for j, (n, k) in enumerate(cols):
        x = 300 + j * 150
        b += text(x + 65, 66, n if isinstance(n, str) else n[L], 13, 800, INK)
        for i, c in enumerate(own[k]):
            col = {'c': 'blue', 's': 'violet', 'p': 'green'}[c]
            b += box(x, 74 + i * 46, 130, 36, col, 8) + text(x + 65, 97 + i * 46, {'c': T('customer', 'cliente', 'cliente'), 's': T('shared', 'compartilhado', 'compartido'), 'p': T('provider', 'provedor', 'proveedor')}[c][L], 10, 800, C[col][1])
    b += text(W / 2, 420, T('The customer is always responsible for data, identities, access and how services are configured.', 'O cliente é sempre responsável pelos dados, identidades, acessos e pela configuração dos serviços.', 'El cliente siempre es responsable de los datos, las identidades, el acceso y la configuración de los servicios.')[L], 11, 800, C['rose'][1])
    b += text(W / 2, 444, T('Most cloud breaches are customer misconfigurations, not provider failures.', 'A maioria dos vazamentos na nuvem vem de erros de configuração do cliente, não de falhas do provedor.', 'La mayoría de las brechas en la nube son errores de configuración del cliente, no fallos del proveedor.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch17_iam(L):
    title = T('Cloud IAM: identities, policies and the decision', 'IAM na nuvem: identidades, políticas e a decisão', 'IAM en la nube: identidades, directivas y la decisión')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 270, 372, 'blue', 12) + text(165, 78, T('Who', 'Quem', 'Quién')[L], 13, 800, C['blue'][1])
    for i, (n, d) in enumerate([(T('Users', 'Usuários', 'Usuarios'), T('people, ideally federated (SSO)', 'pessoas, de preferência federadas (SSO)', 'personas, idealmente federadas (SSO)')), (T('Groups', 'Grupos', 'Grupos'), T('assign permissions here', 'atribua permissões aqui', 'asigna permisos aquí')), (T('Roles', 'Funções (roles)', 'Roles'), T('temporary credentials to assume', 'credenciais temporárias para assumir', 'credenciales temporales que se asumen')), (T('Workload identities', 'Identidades de workload', 'Identidades de carga'), T('managed identity, service account', 'identidade gerenciada, conta de serviço', 'identidad administrada, cuenta de servicio'))]):
        y = 96 + i * 80
        b += box(48, y, 234, 66, 'slate', 8) + text(165, y + 26, n[L], 12, 800, INK) + text(165, y + 48, d[L], 9, 700, MUTED)
    b += box(320, 52, 270, 372, 'violet', 12) + text(455, 78, T('Policy statement', 'Declaração da política', 'Instrucción de directiva')[L], 13, 800, C['violet'][1])
    for i, (k, v) in enumerate([('Effect', 'Allow | Deny'), ('Action', 'storage:Get*'), ('Resource', 'bucket/reports/*'), ('Condition', T('IP, MFA, time, tags', 'IP, MFA, horário, tags', 'IP, MFA, hora, etiquetas'))]):
        y = 96 + i * 80
        b += box(338, y, 234, 66, 'slate', 8) + text(455, y + 26, k, 12, 800, INK, mono=True) + text(455, y + 48, v if isinstance(v, str) else v[L], 10, 700, MUTED, mono=isinstance(v, str))
    b += box(610, 52, 280, 372, 'amber', 12) + text(750, 78, T('How a request is decided', 'Como uma requisição é decidida', 'Cómo se decide una solicitud')[L], 13, 800, C['amber'][1])
    steps = [('rose', T('1. Any explicit Deny?', '1. Algum Deny explícito?', '1. ¿Algún Deny explícito?'), T('yes → DENY', 'sim → NEGA', 'sí → DENEGAR')), ('green', T('2. Any Allow matches?', '2. Algum Allow combina?', '2. ¿Coincide algún Allow?'), T('yes → ALLOW', 'sim → PERMITE', 'sí → PERMITIR')), ('slate', T('3. Otherwise', '3. Caso contrário', '3. Si no'), T('→ DENY (implicit)', '→ NEGA (implícito)', '→ DENEGAR (implícito)'))]
    for i, (col, q, a) in enumerate(steps):
        y = 100 + i * 100
        b += box(628, y, 244, 76, col, 10) + text(750, y + 30, q[L], 12, 800, INK) + text(750, y + 54, a[L], 11, 800, C[col][1])
        if i < 2: b += arrow(750, y + 76, 750, y + 100)
    return svg(W, H, b, title)


def v4_ch17_net(L):
    title = T('Layered network security for a cloud application', 'Segurança de rede em camadas para uma aplicação na nuvem', 'Seguridad de red por capas para una aplicación en la nube')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    tiers = [('rose', T('Edge', 'Borda', 'Perímetro'), T('DDoS protection · WAF · CDN · TLS', 'proteção DDoS · WAF · CDN · TLS', 'protección DDoS · WAF · CDN · TLS')),
             ('amber', T('Public subnet', 'Sub-rede pública', 'Subred pública'), T('load balancer only; no VMs with public IPs', 'só o balanceador; nenhuma VM com IP público', 'solo el equilibrador; ninguna VM con IP pública')),
             ('blue', T('App subnet (private)', 'Sub-rede de app (privada)', 'Subred de app (privada)'), T('accepts 443 from the load balancer only', 'aceita 443 só do balanceador', 'acepta 443 solo del equilibrador')),
             ('teal', T('Data subnet (private)', 'Sub-rede de dados (privada)', 'Subred de datos (privada)'), T('database port from the app subnet only; private endpoints', 'porta do banco só da sub-rede de app; endpoints privados', 'puerto de BD solo desde la subred de app; puntos de conexión privados'))]
    for i, (col, n, d) in enumerate(tiers):
        y = 54 + i * 78
        b += box(60 + i * 20, y, 560 - i * 40, 64, col, 12) + text(80 + i * 20, y + 26, n[L], 13, 800, C[col][1], anchor='start') + text(80 + i * 20, y + 48, d[L], 10, 700, INK, anchor='start')
        if i < 3: b += arrow(340, y + 64, 340, y + 78)
    b += box(650, 54, 240, 298, 'violet', 12) + text(770, 80, T('Admin access', 'Acesso administrativo', 'Acceso de administración')[L], 13, 800, C['violet'][1])
    for i, t in enumerate([T('no SSH or RDP from the internet', 'nada de SSH/RDP pela internet', 'sin SSH ni RDP desde internet'), T('bastion or session manager', 'bastion ou gerenciador de sessão', 'bastion o administrador de sesiones'), T('just-in-time, MFA, logged', 'just-in-time, MFA, registrado', 'just-in-time, MFA, registrado'), T('VPN or private link for staff', 'VPN ou link privado para a equipe', 'VPN o enlace privado para el personal')]):
        b += text(668, 118 + i * 40, '• ' + t[L], 10, 700, INK, anchor='start')
    b += box(30, 372, 860, 64, 'slate', 12) + text(W / 2, 398, T('Zero Trust on top: every request authenticated and authorized; micro-segmentation; egress filtered and logged', 'Zero Trust por cima: toda requisição autenticada e autorizada; microssegmentação; saída filtrada e registrada', 'Zero Trust encima: cada solicitud autenticada y autorizada; microsegmentación; salida filtrada y registrada')[L], 11, 800, INK) + text(W / 2, 420, T('flow logs and firewall logs go to the SIEM', 'flow logs e logs do firewall vão para o SIEM', 'los registros de flujo y del firewall van al SIEM')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch17_crypto(L):
    title = T('Protecting data: in transit, at rest and envelope encryption', 'Proteger dados: em trânsito, em repouso e criptografia de envelope', 'Proteger datos: en tránsito, en reposo y cifrado de sobre')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 270, 170, 'blue', 12) + text(165, 78, T('In transit', 'Em trânsito', 'En tránsito')[L], 13, 800, C['blue'][1])
    for i, t in enumerate(['TLS 1.2+ / HTTPS', T('VPN, IPsec, private links', 'VPN, IPsec, links privados', 'VPN, IPsec, enlaces privados'), T('mutual TLS between services', 'TLS mútuo entre serviços', 'TLS mutuo entre servicios')]):
        b += text(48, 114 + i * 32, '• ' + (t if isinstance(t, str) else t[L]), 11, 700, INK, anchor='start')
    b += box(320, 52, 270, 170, 'teal', 12) + text(455, 78, T('At rest', 'Em repouso', 'En reposo')[L], 13, 800, C['teal'][1])
    for i, t in enumerate([T('disks, buckets, databases, backups', 'discos, buckets, bancos, backups', 'discos, buckets, bases de datos, copias'), T('provider-managed keys (default)', 'chaves gerenciadas pelo provedor (padrão)', 'claves del proveedor (predeterminado)'), T('customer-managed keys in a KMS/HSM', 'chaves do cliente num KMS/HSM', 'claves del cliente en un KMS/HSM')]):
        b += text(338, 114 + i * 32, '• ' + t[L], 10, 700, INK, anchor='start')
    b += box(610, 52, 280, 170, 'violet', 12) + text(750, 78, T('In use', 'Em uso', 'En uso')[L], 13, 800, C['violet'][1])
    for i, t in enumerate([T('confidential computing', 'computação confidencial', 'computación confidencial'), T('memory encrypted by the CPU', 'memória criptografada pela CPU', 'memoria cifrada por la CPU'), T('tokenisation, masking', 'tokenização, mascaramento', 'tokenización, enmascaramiento')]):
        b += text(628, 114 + i * 32, '• ' + t[L], 11, 700, INK, anchor='start')
    b += box(30, 240, 860, 186, 'amber', 12) + text(W / 2, 266, T('Envelope encryption', 'Criptografia de envelope', 'Cifrado de sobre')[L], 13, 800, C['amber'][1])
    b += box(60, 290, 160, 60, 'slate', 10) + text(140, 316, T('Data', 'Dados', 'Datos')[L], 12, 800, INK) + text(140, 336, 'customers.csv', 9, 700, MUTED, mono=True)
    b += arrow(220, 320, 300, 320) + text(260, 308, 'DEK', 10, 800, C['amber'][1])
    b += box(300, 290, 170, 60, 'slate', 10) + text(385, 316, T('Encrypted data', 'Dados criptografados', 'Datos cifrados')[L], 11, 800, INK) + text(385, 336, T('stored anywhere', 'guardado em qualquer lugar', 'guardado en cualquier sitio')[L], 9, 700, MUTED)
    b += box(540, 290, 150, 60, 'slate', 10) + text(615, 316, 'DEK', 12, 800, INK) + text(615, 336, T('data key', 'chave de dados', 'clave de datos')[L], 9, 700, MUTED)
    b += arrow(690, 320, 740, 320) + text(715, 308, 'KEK', 10, 800, C['amber'][1])
    b += box(740, 290, 130, 60, 'slate', 10) + text(805, 316, T('Wrapped DEK', 'DEK embrulhada', 'DEK envuelta')[L], 11, 800, INK) + text(805, 336, T('beside the data', 'junto aos dados', 'junto a los datos')[L], 9, 700, MUTED)
    b += text(W / 2, 382, T('The KEK never leaves the KMS. Rotating it re-wraps small DEKs; deleting it makes the data unreadable (crypto-shredding).', 'A KEK nunca sai do KMS. Rotacioná-la reembrulha DEKs pequenas; apagá-la torna os dados ilegíveis (crypto-shredding).', 'La KEK nunca sale del KMS. Rotarla vuelve a envolver DEK pequeñas; borrarla hace ilegibles los datos (crypto-shredding).')[L], 10, 800, INK)
    b += text(W / 2, 404, T('Secrets (passwords, tokens) belong in a secrets manager or vault, never in code.', 'Segredos (senhas, tokens) ficam num gerenciador de segredos ou cofre, nunca no código.', 'Los secretos (contraseñas, tokens) van en un gestor de secretos o almacén, nunca en el código.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch17_ops(L):
    title = T('Security operations in the cloud', 'Operações de segurança na nuvem', 'Operaciones de seguridad en la nube')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    tools = [('blue', 'CSPM', T('finds misconfigurations: public buckets, open ports, no MFA', 'acha erros de configuração: buckets públicos, portas abertas, sem MFA', 'detecta errores de configuración: buckets públicos, puertos abiertos, sin MFA')),
             ('teal', T('Vulnerability management', 'Gestão de vulnerabilidades', 'Gestión de vulnerabilidades'), T('scan images, VMs, dependencies; patch by risk', 'varrer imagens, VMs, dependências; corrigir por risco', 'analizar imágenes, VM, dependencias; parchear por riesgo')),
             ('violet', 'CWPP', T('protects running workloads: VMs, containers, serverless', 'protege workloads em execução: VMs, contêineres, serverless', 'protege cargas en ejecución: VM, contenedores, serverless')),
             ('amber', 'SIEM / SOAR', T('collects logs, correlates, alerts and automates response', 'coleta logs, correlaciona, alerta e automatiza a resposta', 'recopila registros, correlaciona, alerta y automatiza la respuesta'))]
    for i, (col, n, d) in enumerate(tools):
        x = 30 + (i % 2) * 435; y = 52 + (i // 2) * 92
        b += box(x, y, 425, 80, col, 12) + text(x + 212, y + 30, n if isinstance(n, str) else n[L], 13, 800, C[col][1]) + text(x + 212, y + 56, d[L], 10, 700, INK)
    b += box(30, 246, 860, 170, 'rose', 12) + text(W / 2, 272, T('Incident response, adapted to the cloud', 'Resposta a incidentes, adaptada à nuvem', 'Respuesta a incidentes, adaptada a la nube')[L], 13, 800, C['rose'][1])
    ph = [(T('Prepare', 'Preparar', 'Preparar'), T('logging on, runbooks, break-glass', 'logs ligados, runbooks, break-glass', 'registros activos, runbooks, break-glass')), (T('Detect', 'Detectar', 'Detectar'), T('alerts, anomalies, reports', 'alertas, anomalias, relatos', 'alertas, anomalías, avisos')), (T('Contain', 'Conter', 'Contener'), T('revoke keys, isolate with NSG', 'revogar chaves, isolar com NSG', 'revocar claves, aislar con NSG')), (T('Eradicate and recover', 'Erradicar e recuperar', 'Erradicar y recuperar'), T('rebuild from clean images', 'reconstruir de imagens limpas', 'reconstruir desde imágenes limpias')), (T('Learn', 'Aprender', 'Aprender'), T('fix the root cause, add controls', 'corrigir a causa raiz, mais controles', 'corregir la causa raíz, más controles'))]
    for i, (n, d) in enumerate(ph):
        x = 46 + i * 168
        b += box(x, 292, 152, 104, 'slate', 10) + text(x + 76, 324, n[L], 11, 800, INK, wrapn=18) + text(x + 76, 362, d[L], 9, 700, MUTED, wrapn=22)
        if i < 4: b += arrow(x + 152, 344, x + 168, 344)
    return svg(W, H, b, title)


FIGS.update({'v4-ch17-shared': v4_ch17_shared, 'v4-ch17-iam': v4_ch17_iam, 'v4-ch17-net': v4_ch17_net, 'v4-ch17-crypto': v4_ch17_crypto, 'v4-ch17-ops': v4_ch17_ops})


# ---------- Chapter 18: DevOps and CI/CD ----------
def v4_ch18_loop(L):
    title = T('The DevOps loop', 'O ciclo DevOps', 'El ciclo DevOps')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    left = [T('Plan', 'Planejar', 'Planificar'), T('Code', 'Codificar', 'Codificar'), T('Build', 'Construir', 'Compilar'), T('Test', 'Testar', 'Probar')]
    right = [T('Release', 'Liberar', 'Publicar'), T('Deploy', 'Implantar', 'Implementar'), T('Operate', 'Operar', 'Operar'), T('Monitor', 'Monitorar', 'Supervisar')]
    import math
    for side, items, cx, col in [(0, left, 260, 'blue'), (1, right, 660, 'teal')]:
        b += f'<ellipse cx="{cx}" cy="200" rx="190" ry="120" fill="none" stroke="{C[col][1]}" stroke-width="3" opacity=".55"/>'
        for i, it in enumerate(items):
            ang = math.radians(225 - i * 90) if side == 0 else math.radians(135 - i * 90)
            x = cx + 190 * math.cos(ang); y = 200 - 120 * math.sin(ang)
            b += box(x - 62, y - 22, 124, 44, col, 22) + text(x, y + 5, it[L], 12, 800, C[col][1])
    b += text(260, 196, 'Dev', 22, 800, C['blue'][1]) + text(660, 196, 'Ops', 22, 800, C['teal'][1])
    b += text(260, 222, T('ideas → working code', 'ideias → código funcionando', 'ideas → código que funciona')[L], 10, 700, MUTED) + text(660, 222, T('running service → feedback', 'serviço no ar → feedback', 'servicio en marcha → feedback')[L], 10, 700, MUTED)
    b += text(W / 2, 360, T('Small batches, automation, shared ownership and fast feedback in both directions', 'Lotes pequenos, automação, responsabilidade compartilhada e feedback rápido nos dois sentidos', 'Lotes pequeños, automatización, responsabilidad compartida y feedback rápido en ambos sentidos')[L], 11, 800, INK)
    return svg(W, H, b, title)


def v4_ch18_branch(L):
    title = T('Branching strategies', 'Estratégias de branches', 'Estrategias de ramas')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    def line(x1, y1, x2, y2, col): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{C[col][1]}" stroke-width="3"/>'
    def dot(x, y, col): return f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{C[col][1]}" stroke-width="3"/>'
    b += box(30, 52, 420, 340, 'teal', 12) + text(240, 78, T('Trunk-based development', 'Desenvolvimento baseado em trunk', 'Desarrollo basado en trunk')[L], 13, 800, C['teal'][1])
    b += line(60, 200, 420, 200, 'teal') + text(60, 186, 'main', 11, 800, C['teal'][1], anchor='start', mono=True)
    for i, x in enumerate([80, 150, 220, 290, 360, 410]):
        b += dot(x, 200, 'teal')
    for x0, x1 in [(110, 150), (250, 290)]:
        b += f'<path d="M{x0 - 30} 200 Q{x0} 150 {x0 + 5} 150 L{x1 - 15} 150 Q{x1} 150 {x1} 200" fill="none" stroke="{C["blue"][1]}" stroke-width="2.5"/>'
    b += text(240, 136, T('short-lived branches (hours to a day)', 'branches curtos (horas a um dia)', 'ramas de vida corta (horas a un día)')[L], 10, 700, C['blue'][1])
    for i, t in enumerate([T('everyone merges to main daily', 'todos fazem merge em main diariamente', 'todos fusionan a main a diario'), T('feature flags hide unfinished work', 'feature flags escondem o que não está pronto', 'las feature flags ocultan lo inacabado'), T('main is always releasable', 'main está sempre pronto para lançar', 'main siempre se puede publicar'), T('fits continuous delivery', 'combina com entrega contínua', 'encaja con la entrega continua')]):
        b += text(50, 252 + i * 32, '• ' + t[L], 11, 700, INK, anchor='start')
    b += box(470, 52, 420, 340, 'violet', 12) + text(680, 78, T('Long-lived branches (Gitflow-style)', 'Branches de longa duração (estilo Gitflow)', 'Ramas de larga duración (estilo Gitflow)')[L], 13, 800, C['violet'][1])
    rows = [('main', 120, 'violet'), ('develop', 165, 'blue'), ('feature/x', 210, 'amber')]
    for n, y, col in rows:
        b += line(560, y, 870, y, col) + text(490, y + 4, n, 10, 800, C[col][1], anchor='start', mono=True)
    for x in (590, 840): b += dot(x, 120, 'violet')
    for x in (600, 700, 800): b += dot(x, 165, 'blue')
    for x in (620, 660, 740): b += dot(x, 210, 'amber')
    b += line(600, 165, 620, 210, 'amber') + line(740, 210, 800, 165, 'amber') + line(800, 165, 840, 120, 'blue')
    for i, t in enumerate([T('features live for weeks', 'features vivem por semanas', 'las funciones viven semanas'), T('release and hotfix branches', 'branches de release e hotfix', 'ramas de release y hotfix'), T('big, painful merges', 'merges grandes e dolorosos', 'fusiones grandes y dolorosas'), T('suits scheduled releases', 'serve para lançamentos agendados', 'sirve para publicaciones programadas')]):
        b += text(490, 252 + i * 32, '• ' + t[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v4_ch18_pipeline(L):
    title = T('A CI/CD pipeline', 'Um pipeline de CI/CD', 'Una canalización de CI/CD')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    st = [('blue', T('Commit', 'Commit', 'Commit'), T('push or pull request', 'push ou pull request', 'push o pull request')), ('blue', T('Build', 'Build', 'Compilar'), T('compile, lint, image', 'compilar, lint, imagem', 'compilar, lint, imagen')), ('blue', T('Test', 'Testar', 'Probar'), T('unit, integration, security', 'unidade, integração, segurança', 'unitarias, integración, seguridad')), ('teal', T('Artifact', 'Artefato', 'Artefacto'), T('versioned, signed, stored', 'versionado, assinado, guardado', 'versionado, firmado, guardado')), ('teal', T('Staging', 'Homologação', 'Preproducción'), T('deploy and verify', 'implantar e verificar', 'implementar y verificar')), ('violet', T('Production', 'Produção', 'Producción'), T('canary, blue-green', 'canary, blue-green', 'canary, blue-green'))]
    for i, (col, n, d) in enumerate(st):
        x = 24 + i * 148
        b += box(x, 120, 134, 90, col, 12) + text(x + 67, 152, n[L], 13, 800, C[col][1]) + text(x + 67, 178, d[L], 9, 700, INK, wrapn=20)
        if i < 5: b += arrow(x + 134, 165, x + 148, 165)
    b += f'<rect x="20" y="70" width="440" height="160" rx="14" fill="none" stroke="{C["blue"][1]}" stroke-dasharray="6 5" stroke-width="2"/>' + text(240, 92, T('Continuous integration', 'Integração contínua', 'Integración continua')[L], 12, 800, C['blue'][1])
    b += f'<rect x="466" y="70" width="438" height="160" rx="14" fill="none" stroke="{C["teal"][1]}" stroke-dasharray="6 5" stroke-width="2"/>' + text(685, 92, T('Continuous delivery / deployment', 'Entrega / implantação contínua', 'Entrega / implementación continua')[L], 12, 800, C['teal'][1])
    b += box(30, 256, 420, 120, 'amber', 12) + text(240, 282, T('Continuous delivery', 'Entrega contínua', 'Entrega continua')[L], 13, 800, C['amber'][1]) + text(240, 310, T('every change is ready to release;', 'toda mudança fica pronta para lançar;', 'cada cambio queda listo para publicar;')[L], 11, 700, INK) + text(240, 334, T('a person approves the production deploy', 'uma pessoa aprova a implantação em produção', 'una persona aprueba el despliegue a producción')[L], 11, 700, INK)
    b += box(470, 256, 420, 120, 'rose', 12) + text(680, 282, T('Continuous deployment', 'Implantação contínua', 'Implementación continua')[L], 13, 800, C['rose'][1]) + text(680, 310, T('every change that passes all checks', 'toda mudança que passa em todas as verificações', 'cada cambio que supera todas las comprobaciones')[L], 11, 700, INK) + text(680, 334, T('goes to production automatically', 'vai para a produção automaticamente', 'va a producción automáticamente')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v4_ch18_secure(L):
    title = T('Testing and DevSecOps: shift left', 'Testes e DevSecOps: shift left', 'Pruebas y DevSecOps: shift left')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 340, 360, 'blue', 12) + text(200, 78, T('Test pyramid', 'Pirâmide de testes', 'Pirámide de pruebas')[L], 13, 800, C['blue'][1])
    lv = [(T('End-to-end / UI', 'Ponta a ponta / UI', 'Extremo a extremo / UI'), T('few, slow', 'poucos, lentos', 'pocas, lentas'), 'rose', 120), (T('Integration / API', 'Integração / API', 'Integración / API'), T('some', 'alguns', 'algunas'), 'amber', 200), (T('Unit tests', 'Testes de unidade', 'Pruebas unitarias'), T('many, fast, cheap', 'muitos, rápidos, baratos', 'muchas, rápidas, baratas'), 'green', 280)]
    for i, (n, d, col, w) in enumerate(lv):
        y = 110 + i * 88
        b += box(200 - w / 2, y, w, 72, col, 10) + text(200, y + 32, n[L], 11, 800, C[col][1]) + text(200, y + 54, d[L], 10, 700, INK)
    b += text(200, 392, T('plus smoke, load and security tests', 'mais testes de fumaça, carga e segurança', 'más pruebas de humo, carga y seguridad')[L], 10, 700, MUTED)
    b += box(390, 52, 500, 360, 'violet', 12) + text(640, 78, T('Security checks in the pipeline', 'Verificações de segurança no pipeline', 'Comprobaciones de seguridad en la canalización')[L], 13, 800, C['violet'][1])
    chk = [(T('Commit', 'Commit', 'Commit'), T('secret scanning, pre-commit hooks', 'varredura de segredos, hooks de pre-commit', 'análisis de secretos, hooks de pre-commit')), ('SAST', T('static analysis of source code', 'análise estática do código-fonte', 'análisis estático del código fuente')), ('SCA', T('known-vulnerable dependencies, licenses, SBOM', 'dependências vulneráveis, licenças, SBOM', 'dependencias vulnerables, licencias, SBOM')), (T('IaC and image scan', 'Varredura de IaC e imagens', 'Análisis de IaC e imágenes'), T('misconfigurations, OS packages', 'erros de configuração, pacotes do SO', 'errores de configuración, paquetes del SO')), ('DAST', T('attack the running app in staging', 'atacar o app rodando em homologação', 'atacar la app en marcha en preproducción')), (T('Sign and attest', 'Assinar e atestar', 'Firmar y atestar'), T('only signed artifacts may deploy', 'só artefatos assinados podem ser implantados', 'solo se despliegan artefactos firmados'))]
    for i, (n, d) in enumerate(chk):
        y = 98 + i * 50
        b += box(408, y, 464, 42, 'slate', 8) + text(424, y + 26, n if isinstance(n, str) else n[L], 11, 800, INK, anchor='start') + text(860, y + 26, d[L], 10, 700, MUTED, anchor='end')
    return svg(W, H, b, title)


def v4_ch18_gitops(L):
    title = T('GitOps and the DORA metrics', 'GitOps e as métricas DORA', 'GitOps y las métricas DORA')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 860, 160, 'teal', 12) + text(W / 2, 78, T('GitOps: Git is the source of truth; an agent makes the cluster match it', 'GitOps: o Git é a fonte da verdade; um agente faz o cluster ficar igual a ele', 'GitOps: Git es la fuente de verdad; un agente hace que el clúster coincida')[L], 12, 800, C['teal'][1])
    nodes = [(T('Pull request', 'Pull request', 'Pull request'), T('review + approval', 'revisão + aprovação', 'revisión + aprobación')), (T('Git repository', 'Repositório Git', 'Repositorio Git'), T('desired state (YAML)', 'estado desejado (YAML)', 'estado deseado (YAML)')), (T('GitOps agent', 'Agente GitOps', 'Agente GitOps'), T('pulls and reconciles', 'puxa e reconcilia', 'extrae y reconcilia')), (T('Cluster', 'Cluster', 'Clúster'), T('actual state', 'estado real', 'estado real'))]
    for i, (n, d) in enumerate(nodes):
        x = 50 + i * 212
        b += box(x, 102, 190, 84, 'slate', 10) + text(x + 95, 136, n[L], 12, 800, INK) + text(x + 95, 160, d[L], 10, 700, MUTED)
        if i < 3: b += arrow(x + 190, 144, x + 212, 144)
    b += box(30, 230, 860, 176, 'amber', 12) + text(W / 2, 256, T('DORA metrics: speed and stability together', 'Métricas DORA: velocidade e estabilidade juntas', 'Métricas DORA: velocidad y estabilidad juntas')[L], 13, 800, C['amber'][1])
    m = [(T('Deployment frequency', 'Frequência de implantação', 'Frecuencia de despliegue'), T('how often you release', 'com que frequência você lança', 'con qué frecuencia publicas'), 'blue'), (T('Lead time for changes', 'Lead time de mudanças', 'Tiempo de entrega de cambios'), T('commit → running in production', 'commit → rodando em produção', 'commit → funcionando en producción'), 'blue'), (T('Change failure rate', 'Taxa de falha de mudanças', 'Tasa de fallos de cambios'), T('% of deploys causing incidents', '% das implantações que causam incidentes', '% de despliegues que causan incidentes'), 'rose'), (T('Time to restore', 'Tempo para restaurar', 'Tiempo de restauración'), T('how fast service comes back', 'quão rápido o serviço volta', 'qué tan rápido vuelve el servicio'), 'rose')]
    for i, (n, d, col) in enumerate(m):
        x = 50 + i * 212
        b += box(x, 278, 190, 108, col, 10) + text(x + 95, 316, n[L], 11, 800, C[col][1], wrapn=22) + text(x + 95, 356, d[L], 9, 700, INK, wrapn=26)
    return svg(W, H, b, title)


FIGS.update({'v4-ch18-loop': v4_ch18_loop, 'v4-ch18-branch': v4_ch18_branch, 'v4-ch18-pipeline': v4_ch18_pipeline, 'v4-ch18-secure': v4_ch18_secure, 'v4-ch18-gitops': v4_ch18_gitops})


# ---------- Chapter 19: Troubleshooting Linux and cloud ----------
def v4_ch19_method(L):
    title = T('A troubleshooting method that works under pressure', 'Um método de solução de problemas que funciona sob pressão', 'Un método de resolución de problemas que funciona bajo presión')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    st = [(T('Identify the problem', 'Identificar o problema', 'Identificar el problema'), T('symptoms, scope, what changed', 'sintomas, alcance, o que mudou', 'síntomas, alcance, qué cambió')), (T('Theory of probable cause', 'Teoria da causa provável', 'Teoría de la causa probable'), T('obvious first; question assumptions', 'o óbvio primeiro; questione suposições', 'lo obvio primero; cuestiona supuestos')), (T('Test the theory', 'Testar a teoria', 'Probar la teoría'), T('confirmed? if not, new theory', 'confirmou? se não, nova teoria', '¿confirmada? si no, nueva teoría')), (T('Plan and implement', 'Planejar e implementar', 'Planificar e implementar'), T('change control, rollback ready', 'controle de mudança, reversão pronta', 'control de cambios, marcha atrás lista')), (T('Verify', 'Verificar', 'Verificar'), T('full function; prevent recurrence', 'tudo funciona; evitar repetição', 'todo funciona; evitar repetición')), (T('Document', 'Documentar', 'Documentar'), T('findings, actions, outcome', 'achados, ações, resultado', 'hallazgos, acciones, resultado'))]
    for i, (n, d) in enumerate(st):
        x = 24 + i * 148
        col = ['blue', 'violet', 'violet', 'teal', 'green', 'slate'][i]
        b += box(x, 70, 134, 120, col, 12) + text(x + 67, 96, str(i + 1), 18, 800, C[col][1]) + text(x + 67, 126, n[L], 11, 800, INK, wrapn=16) + text(x + 67, 166, d[L], 9, 700, MUTED, wrapn=20)
        if i < 5: b += arrow(x + 134, 130, x + 148, 130)
    b += f'<path d="M 390 196 C 390 240, 250 240, 250 196" fill="none" stroke="{C["violet"][1]}" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ar)"/>'
    b += text(320, 252, T('not confirmed: back to a new theory', 'não confirmou: volte a uma nova teoria', 'no confirmada: vuelve a otra teoría')[L], 10, 800, C['violet'][1])
    b += box(30, 280, 860, 116, 'amber', 12) + text(W / 2, 306, T('Habits that save hours', 'Hábitos que poupam horas', 'Hábitos que ahorran horas')[L], 13, 800, C['amber'][1])
    for i, t in enumerate([T('ask "what changed?" first', 'pergunte primeiro "o que mudou?"', 'pregunta primero "¿qué cambió?"'), T('change one thing at a time', 'mude uma coisa por vez', 'cambia una cosa cada vez'), T('read the exact error message', 'leia a mensagem de erro exata', 'lee el mensaje de error exacto'), T('check the provider status page', 'confira a página de status do provedor', 'revisa la página de estado del proveedor'), T('keep a timeline as you go', 'mantenha uma linha do tempo', 'lleva una cronología'), T('escalate with evidence', 'escale com evidências', 'escala con pruebas')]):
        x = 60 + (i % 3) * 280; y = 340 + (i // 3) * 30
        b += text(x, y, '• ' + t[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v4_ch19_boot(L):
    title = T('Linux boot and service failures: where to look', 'Falhas de boot e de serviços no Linux: onde olhar', 'Fallos de arranque y de servicios en Linux: dónde mirar')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    st = [(T('Firmware', 'Firmware', 'Firmware'), 'UEFI/BIOS', T('boot order, Secure Boot', 'ordem de boot, Secure Boot', 'orden de arranque, Secure Boot')), (T('Boot loader', 'Carregador', 'Cargador'), 'GRUB 2', T('wrong kernel, edit entry', 'kernel errado, editar entrada', 'kernel erróneo, editar entrada')), (T('Kernel + initramfs', 'Kernel + initramfs', 'Kernel + initramfs'), 'dmesg', T('drivers, root disk not found', 'drivers, disco raiz não achado', 'controladores, disco raíz no hallado')), ('systemd', 'systemctl --failed', T('fstab, units, targets', 'fstab, units, targets', 'fstab, unidades, targets')), (T('Service', 'Serviço', 'Servicio'), 'journalctl -u', T('config, port, permissions', 'configuração, porta, permissões', 'configuración, puerto, permisos'))]
    for i, (n, tool, d) in enumerate(st):
        x = 24 + i * 178
        b += box(x, 60, 160, 150, 'blue', 12) + text(x + 80, 92, n if isinstance(n, str) else n[L], 12, 800, C['blue'][1]) + box(x + 12, 108, 136, 34, 'slate', 6) + text(x + 80, 130, tool, 10, 800, INK, mono=True) + text(x + 80, 172, d[L], 9, 700, MUTED, wrapn=20)
        if i < 4: b += arrow(x + 160, 135, x + 178, 135)
    b += box(30, 230, 860, 176, 'teal', 12) + text(W / 2, 256, T('Common service failures and the command that shows them', 'Falhas comuns de serviço e o comando que as mostra', 'Fallos de servicio comunes y el comando que los muestra')[L], 13, 800, C['teal'][1])
    rows = [(T('service will not start', 'serviço não inicia', 'el servicio no arranca'), 'systemctl status nginx; journalctl -xeu nginx'), (T('config syntax error', 'erro de sintaxe na configuração', 'error de sintaxis en la configuración'), 'nginx -t · sshd -t · named-checkconf'), (T('port already in use', 'porta já em uso', 'puerto ya en uso'), 'ss -tlnp · lsof -i :80'), (T('permission or SELinux denial', 'permissão ou negação do SELinux', 'permiso o denegación de SELinux'), 'ls -lZ · ausearch -m avc · getenforce'), (T('disk full, read-only filesystem', 'disco cheio, sistema de arquivos só leitura', 'disco lleno, sistema de archivos de solo lectura'), 'df -h · df -i · dmesg | tail')]
    for i, (n, c) in enumerate(rows):
        y = 282 + i * 24
        b += text(50, y, n[L], 11, 800, INK, anchor='start') + text(870, y, c, 10, 700, C['teal'][1], anchor='end', mono=True)
    return svg(W, H, b, title)


def v4_ch19_net(L):
    title = T('Network troubleshooting, layer by layer', 'Solução de problemas de rede, camada por camada', 'Resolución de problemas de red, capa por capa')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('Link and interface', 'Link e interface', 'Enlace e interfaz'), 'ip link · ip -s link', T('down, errors, wrong VLAN/NIC', 'desligado, erros, VLAN/NIC errada', 'caída, errores, VLAN/NIC errónea')),
            ('blue', T('IP and routing', 'IP e roteamento', 'IP y enrutamiento'), 'ip addr · ip route · ping', T('no address, wrong gateway or route table', 'sem endereço, gateway ou tabela de rotas errada', 'sin dirección, puerta de enlace o tabla de rutas errónea')),
            ('violet', 'DNS', 'dig · nslookup · getent hosts', T('wrong record, private zone, cached', 'registro errado, zona privada, cache', 'registro erróneo, zona privada, caché')),
            ('amber', T('Port and firewall', 'Porta e firewall', 'Puerto y firewall'), 'nc -zv · ss -tlnp · nft list', T('refused = no listener; timeout = dropped', 'recusado = sem listener; timeout = descartado', 'rechazado = sin escucha; tiempo agotado = descartado')),
            ('rose', 'TLS', 'openssl s_client · curl -v', T('name mismatch, expired, missing chain', 'nome não bate, expirado, cadeia faltando', 'nombre no coincide, caducado, falta la cadena')),
            ('teal', T('Application', 'Aplicação', 'Aplicación'), 'curl -I · logs', T('HTTP 4xx/5xx, health probe path', 'HTTP 4xx/5xx, caminho do health probe', 'HTTP 4xx/5xx, ruta de la sonda de estado'))]
    for i, (col, n, cmd, d) in enumerate(rows):
        y = 54 + i * 62
        b += box(30, y, 860, 52, col, 10) + text(48, y + 31, n if isinstance(n, str) else n[L], 12, 800, C[col][1], anchor='start') + text(250, y + 31, cmd, 10, 800, INK, anchor='start', mono=True) + text(872, y + 31, d[L], 10, 700, MUTED, anchor='end')
    b += text(W / 2, 430, T('In the cloud, add: security groups/NSGs, route tables, private endpoint DNS, load balancer health probes', 'Na nuvem, acrescente: grupos de segurança/NSGs, tabelas de rotas, DNS de endpoints privados, health probes do balanceador', 'En la nube, añade: grupos de seguridad/NSG, tablas de rutas, DNS de puntos de conexión privados, sondas del equilibrador')[L], 10, 800, INK)
    return svg(W, H, b, title)


def v4_ch19_perf(L):
    title = T('Performance: utilization, saturation and errors', 'Desempenho: utilização, saturação e erros', 'Rendimiento: utilización, saturación y errores')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    hdr = [T('Resource', 'Recurso', 'Recurso'), T('Utilization', 'Utilização', 'Utilización'), T('Saturation', 'Saturação', 'Saturación'), T('Tools', 'Ferramentas', 'Herramientas')]
    xs = [40, 220, 430, 660]
    for x, h in zip(xs, hdr): b += text(x, 70, h[L], 12, 800, INK, anchor='start')
    rows = [('blue', 'CPU', T('us + sy high', 'us + sy altos', 'us + sy altos'), T('run queue > vCPUs; steal (st)', 'fila > vCPUs; steal (st)', 'cola > vCPU; robo (st)'), 'top · vmstat · mpstat'),
            ('violet', T('Memory', 'Memória', 'Memoria'), T('little "available"', 'pouco "available"', 'poco "available"'), T('swapping (si/so), OOM killer', 'swap (si/so), OOM killer', 'swap (si/so), OOM killer'), 'free -h · vmstat · dmesg'),
            ('amber', T('Disk', 'Disco', 'Disco'), T('%util near 100', '%util perto de 100', '%util cerca de 100'), T('I/O wait (wa), queue, IOPS cap', 'espera de I/O (wa), fila, limite de IOPS', 'espera de E/S (wa), cola, límite de IOPS'), 'iostat -x · iotop · df'),
            ('teal', T('Network', 'Rede', 'Red'), T('throughput near limit', 'vazão perto do limite', 'caudal cerca del límite'), T('drops, retransmits', 'descartes, retransmissões', 'descartes, retransmisiones'), 'ip -s link · ss -s · sar -n')]
    for i, (col, n, u, s, t) in enumerate(rows):
        y = 86 + i * 64
        b += box(30, y, 860, 54, col, 10)
        b += text(xs[0], y + 32, n if isinstance(n, str) else n[L], 12, 800, C[col][1], anchor='start') + text(xs[1], y + 32, u[L], 10, 700, INK, anchor='start') + text(xs[2], y + 32, s[L], 10, 700, INK, anchor='start') + text(xs[3], y + 32, t, 10, 700, INK, anchor='start', mono=True)
    b += text(W / 2, 370, T('Check errors for every resource too: dmesg, SMART, interface error counters, application logs.', 'Confira também os erros de cada recurso: dmesg, SMART, contadores de erro das interfaces, logs da aplicação.', 'Revisa también los errores de cada recurso: dmesg, SMART, contadores de errores de interfaz, registros de la aplicación.')[L], 10, 800, INK)
    b += text(W / 2, 394, T('In the cloud, the limit may be the VM size, disk tier or burst credits, not the hardware.', 'Na nuvem, o limite pode ser o tamanho da VM, a camada do disco ou os créditos de burst, não o hardware.', 'En la nube, el límite puede ser el tamaño de la VM, el nivel del disco o los créditos de ráfaga, no el hardware.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch19_cloud(L):
    title = T('Cloud troubleshooting: control plane and data plane', 'Solução de problemas na nuvem: plano de controle e plano de dados', 'Resolución de problemas en la nube: plano de control y plano de datos')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 420, 362, 'violet', 12) + text(240, 78, T('Control plane: "I cannot create or change it"', 'Plano de controle: "não consigo criar ou mudar"', 'Plano de control: "no puedo crearlo ni cambiarlo"')[L], 12, 800, C['violet'][1])
    cp = [('AuthorizationFailed', T('missing role at that scope', 'falta função naquele escopo', 'falta un rol en ese ámbito')), ('QuotaExceeded', T('vCPU or resource quota reached', 'cota de vCPU ou recurso atingida', 'cuota de vCPU o recurso alcanzada')), ('SkuNotAvailable', T('size not offered in that region/zone', 'tamanho não oferecido na região/zona', 'tamaño no ofrecido en esa región/zona')), ('RequestDisallowedByPolicy', T('a policy denies the setting', 'uma política nega a configuração', 'una directiva deniega el ajuste')), ('ScopeLocked', T('a resource lock blocks the change', 'um bloqueio impede a mudança', 'un bloqueo impide el cambio')), ('InvalidTemplate', T('IaC syntax, dependency, parameter', 'sintaxe, dependência ou parâmetro de IaC', 'sintaxis, dependencia o parámetro de IaC'))]
    for i, (code, d) in enumerate(cp):
        y = 98 + i * 50
        b += box(48, y, 384, 42, 'slate', 8) + text(62, y + 18, code, 10, 800, INK, anchor='start', mono=True) + text(62, y + 34, d[L], 9, 700, MUTED, anchor='start')
    b += text(240, 402, T('read the activity log for the exact error', 'leia o log de atividades para o erro exato', 'lee el registro de actividad para el error exacto')[L], 10, 800, INK)
    b += box(470, 52, 420, 362, 'teal', 12) + text(680, 78, T('Data plane: "it exists but does not work"', 'Plano de dados: "existe mas não funciona"', 'Plano de datos: "existe pero no funciona"')[L], 12, 800, C['teal'][1])
    dp = [(T('Security group / NSG', 'Grupo de segurança / NSG', 'Grupo de seguridad / NSG'), T('effective rules, priority, direction', 'regras efetivas, prioridade, direção', 'reglas efectivas, prioridad, dirección')), (T('Route table', 'Tabela de rotas', 'Tabla de rutas'), T('effective routes, NVA, missing outbound', 'rotas efetivas, NVA, saída faltando', 'rutas efectivas, NVA, salida que falta')), (T('DNS', 'DNS', 'DNS'), T('private endpoint resolves to public IP', 'endpoint privado resolve para IP público', 'el punto privado resuelve a IP pública')), (T('Load balancer', 'Balanceador', 'Equilibrador'), T('health probe failing → no backends', 'health probe falhando → sem backends', 'sonda fallando → sin backends')), (T('Identity at run time', 'Identidade em execução', 'Identidad en ejecución'), T('app identity lacks data access', 'identidade do app sem acesso aos dados', 'la identidad de la app no accede a los datos')), (T('Platform', 'Plataforma', 'Plataforma'), T('Service Health, resource health', 'Service Health, resource health', 'Service Health, estado del recurso'))]
    for i, (n, d) in enumerate(dp):
        y = 98 + i * 50
        b += box(488, y, 384, 42, 'slate', 8) + text(502, y + 18, n[L], 11, 800, INK, anchor='start') + text(502, y + 34, d[L], 9, 700, MUTED, anchor='start')
    b += text(680, 402, T('use the provider\'s connection and flow diagnostics', 'use os diagnósticos de conexão e fluxo do provedor', 'usa los diagnósticos de conexión y flujo del proveedor')[L], 10, 800, INK)
    return svg(W, H, b, title)


FIGS.update({'v4-ch19-method': v4_ch19_method, 'v4-ch19-boot': v4_ch19_boot, 'v4-ch19-net': v4_ch19_net, 'v4-ch19-perf': v4_ch19_perf, 'v4-ch19-cloud': v4_ch19_cloud})


# ---------- Chapter 20: Exam preparation and careers ----------
def v4_ch20_exams(L):
    title = T('The three exams this volume prepares you for', 'As três provas para as quais este volume prepara', 'Los tres exámenes para los que te prepara este volumen')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    ex = [('blue', 'CompTIA Cloud+', 'CV0-004', [T('max. 90 questions, 90 min', 'máx. 90 questões, 90 min', 'máx. 90 preguntas, 90 min'), T('pass: 750 (100–900)', 'aprovação: 750 (100–900)', 'aprobado: 750 (100–900)'), T('multiple choice + PBQs', 'múltipla escolha + PBQs', 'opción múltiple + PBQ'), T('vendor-neutral, 3-year cert', 'neutra, válida 3 anos', 'neutral, válida 3 años')], [('23', T('Architecture', 'Arquitetura', 'Arquitectura')), ('19', T('Deployment', 'Implantação', 'Implementación')), ('17', T('Operations', 'Operações', 'Operaciones')), ('19', T('Security', 'Segurança', 'Seguridad')), ('10', 'DevOps'), ('12', T('Troubleshooting', 'Solução de problemas', 'Resolución de problemas'))]),
          ('teal', 'CompTIA Linux+', 'XK0-006', [T('max. 90 questions, 90 min', 'máx. 90 questões, 90 min', 'máx. 90 preguntas, 90 min'), T('pass: 720 (100–900)', 'aprovação: 720 (100–900)', 'aprobado: 720 (100–900)'), T('multiple choice + PBQs', 'múltipla escolha + PBQs', 'opción múltiple + PBQ'), T('distro-neutral, 3-year cert', 'neutra de distro, válida 3 anos', 'neutral de distro, válida 3 años')], [('23', T('System management', 'Gerência do sistema', 'Gestión del sistema')), ('20', T('Services and users', 'Serviços e usuários', 'Servicios y usuarios')), ('18', T('Security', 'Segurança', 'Seguridad')), ('17', T('Automation, scripting', 'Automação, scripts', 'Automatización, scripts')), ('22', T('Troubleshooting', 'Solução de problemas', 'Resolución de problemas'))]),
          ('violet', 'Microsoft AZ-900', 'Azure Fundamentals', [T('about 40–60 questions, 45 min', 'cerca de 40–60 questões, 45 min', 'unas 40–60 preguntas, 45 min'), T('pass: 700 (1–1000)', 'aprovação: 700 (1–1000)', 'aprobado: 700 (1–1000)'), T('several question formats', 'vários formatos de questão', 'varios formatos de pregunta'), T('fundamentals: does not expire', 'fundamentals: não expira', 'fundamentals: no caduca')], [('25–30', T('Cloud concepts', 'Conceitos de nuvem', 'Conceptos de nube')), ('35–40', T('Architecture, services', 'Arquitetura, serviços', 'Arquitectura, servicios')), ('30–35', T('Management, governance', 'Gerenciamento, governança', 'Administración, gobernanza'))])]
    for i, (col, n, code, facts, doms) in enumerate(ex):
        x = 30 + i * 290
        b += box(x, 52, 270, 362, col, 12) + text(x + 135, 80, n, 14, 800, C[col][1]) + text(x + 135, 102, code, 11, 800, INK, mono=True)
        for j, f in enumerate(facts):
            b += text(x + 18, 130 + j * 22, '• ' + f[L], 10, 700, INK, anchor='start')
        b += text(x + 135, 236, T('Domains (%)', 'Domínios (%)', 'Dominios (%)')[L], 11, 800, C[col][1])
        for j, (p, d) in enumerate(doms):
            y = 256 + j * 24
            b += box(x + 14, y, 242, 20, 'slate', 5) + text(x + 24, y + 14, p, 10, 800, C[col][1], anchor='start') + text(x + 74, y + 14, d if isinstance(d, str) else d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v4_ch20_map(L):
    title = T('Where each exam is covered in this volume', 'Onde cada prova é coberta neste volume', 'Dónde se cubre cada examen en este volumen')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    chs = list(range(1, 21))
    cols = {'Cloud+': ('blue', {1, 2, 3, 4, 12, 13, 16, 17, 18, 19}), 'Linux+': ('teal', {1, 3, 5, 6, 7, 8, 9, 10, 11, 19}), 'AZ-900': ('violet', {4, 12, 14, 15, 17})}
    b += text(110, 70, T('Chapter', 'Capítulo', 'Capítulo')[L], 11, 800, INK, anchor='end')
    for i, c in enumerate(chs):
        x = 128 + i * 38
        b += text(x + 14, 70, str(c), 11, 800, INK)
    for r, (name, (col, s)) in enumerate(cols.items()):
        y = 86 + r * 46
        b += text(110, y + 22, name, 12, 800, C[col][1], anchor='end')
        for i, c in enumerate(chs):
            x = 128 + i * 38
            if c in s: b += box(x, y, 30, 32, col, 6)
            else: b += f'<rect x="{x}" y="{y}" width="30" height="32" rx="6" fill="none" stroke="#CBD5E1" stroke-dasharray="3 3"/>'
    b += box(30, 236, 860, 190, 'slate', 12) + text(W / 2, 262, T('Final chapters to review before each exam', 'Capítulos finais para revisar antes de cada prova', 'Capítulos finales que repasar antes de cada examen')[L], 13, 800, INK)
    tips = [T('Cloud+: 4, 12, 13, 16, 17, 18, 19 and the labs on scaling, backups, IAM and pipelines', 'Cloud+: 4, 12, 13, 16, 17, 18, 19 e os laboratórios de escalonamento, backups, IAM e pipelines', 'Cloud+: 4, 12, 13, 16, 17, 18, 19 y los laboratorios de escalado, copias, IAM y canalizaciones'), T('Linux+: 5 to 11 and 19, typing every command in the labs yourself', 'Linux+: 5 a 11 e 19, digitando você mesmo cada comando dos laboratórios', 'Linux+: 5 a 11 y 19, escribiendo tú cada comando de los laboratorios'), T('AZ-900: 4, 12, 14 and 15, plus the free Microsoft Learn path for AZ-900', 'AZ-900: 4, 12, 14 e 15, mais a trilha gratuita do Microsoft Learn para o AZ-900', 'AZ-900: 4, 12, 14 y 15, más la ruta gratuita de Microsoft Learn para el AZ-900'), T('All three: the review questions and practice scenarios at the end of every chapter', 'As três: as questões de revisão e os cenários de prática no fim de cada capítulo', 'Los tres: las preguntas de repaso y los escenarios de práctica al final de cada capítulo')]
    for i, t in enumerate(tips):
        b += text(56, 300 + i * 32, '• ' + t[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v4_ch20_plan(L):
    title = T('A 12-week study plan', 'Um plano de estudos de 12 semanas', 'Un plan de estudio de 12 semanas')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    ph = [('blue', T('Weeks 1–4', 'Semanas 1–4', 'Semanas 1–4'), T('Learn', 'Aprender', 'Aprender'), [T('read 4–5 chapters a week', 'ler 4–5 capítulos por semana', 'leer 4–5 capítulos por semana'), T('do every lab', 'fazer todos os laboratórios', 'hacer todos los laboratorios'), T('flash cards for terms', 'flashcards dos termos', 'tarjetas con los términos')]),
          ('teal', T('Weeks 5–8', 'Semanas 5–8', 'Semanas 5–8'), T('Practice', 'Praticar', 'Practicar'), [T('home lab or free cloud tier', 'laboratório em casa ou nível gratuito', 'laboratorio en casa o nivel gratuito'), T('review questions per domain', 'questões de revisão por domínio', 'preguntas de repaso por dominio'), T('redo labs without the book', 'refazer laboratórios sem o livro', 'rehacer laboratorios sin el libro')]),
          ('amber', T('Weeks 9–11', 'Semanas 9–11', 'Semanas 9–11'), T('Test', 'Testar', 'Probar'), [T('timed practice exams', 'simulados cronometrados', 'simulacros cronometrados'), T('study weak domains', 'estudar domínios fracos', 'estudiar dominios débiles'), T('PBQ drills', 'treinos de PBQ', 'ejercicios de PBQ')]),
          ('rose', T('Week 12', 'Semana 12', 'Semana 12'), T('Exam', 'Prova', 'Examen'), [T('light review only', 'só revisão leve', 'solo repaso ligero'), T('check ID and test center', 'conferir documento e local', 'comprobar documento y centro'), T('sleep well', 'dormir bem', 'dormir bien')])]
    for i, (col, wk, n, items) in enumerate(ph):
        x = 30 + i * 218
        b += box(x, 56, 200, 230, col, 12) + text(x + 100, 84, wk[L], 12, 800, C[col][1]) + text(x + 100, 110, n[L], 16, 800, INK)
        for j, t in enumerate(items):
            b += text(x + 16, 146 + j * 30, '• ' + t[L], 10, 700, INK, anchor='start')
        if i < 3: b += arrow(x + 200, 170, x + 218, 170)
    b += box(30, 304, 860, 74, 'slate', 12) + text(W / 2, 332, T('Ready when practice exams are consistently 85% or more, and you can explain why each wrong option is wrong.', 'Você está pronto quando os simulados ficam sempre em 85% ou mais e você sabe explicar por que cada alternativa errada está errada.', 'Estás listo cuando los simulacros dan siempre un 85 % o más y sabes explicar por qué cada opción incorrecta lo es.')[L], 11, 800, INK) + text(W / 2, 356, T('About 1 hour a day on weekdays and 3 hours at weekends is enough for most people.', 'Cerca de 1 hora por dia nos dias úteis e 3 horas nos fins de semana basta para a maioria das pessoas.', 'Alrededor de 1 hora al día entre semana y 3 horas los fines de semana basta para la mayoría.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v4_ch20_day(L):
    title = T('Exam day: managing time and question types', 'Dia da prova: gerenciar o tempo e os tipos de questão', 'Día del examen: gestionar el tiempo y los tipos de pregunta')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    x0, w = 50, 820
    segs = [(0.12, 'amber', T('skim PBQs, flag', 'olhar PBQs, marcar', 'ver PBQ, marcar')), (0.55, 'blue', T('multiple choice, ~40 s each', 'múltipla escolha, ~40 s cada', 'opción múltiple, ~40 s cada una')), (0.23, 'teal', T('back to PBQs', 'voltar aos PBQs', 'volver a los PBQ')), (0.10, 'violet', T('review flagged', 'revisar marcadas', 'revisar marcadas'))]
    x = x0
    for frac, col, lab in segs:
        ww = w * frac
        b += box(x, 70, ww - 4, 56, col, 8) + text(x + ww / 2, 103, lab[L], 10, 800, C[col][1], wrapn=int(ww / 7))
        x += ww
    b += text(x0, 146, '0 min', 10, 700, MUTED, anchor='start') + text(x0 + w, 146, '90 min', 10, 700, MUTED, anchor='end')
    b += box(30, 170, 420, 236, 'blue', 12) + text(240, 196, T('Multiple choice', 'Múltipla escolha', 'Opción múltiple')[L], 13, 800, C['blue'][1])
    for i, t in enumerate([T('read the last sentence first: what is asked?', 'leia a última frase primeiro: o que se pede?', 'lee primero la última frase: ¿qué se pregunta?'), T('spot keywords: BEST, FIRST, MOST, LEAST', 'ache as palavras-chave: MELHOR, PRIMEIRO, MAIS', 'busca las claves: MEJOR, PRIMERO, MÁS'), T('eliminate the clearly wrong options', 'elimine as alternativas claramente erradas', 'descarta las opciones claramente erróneas'), T('choose for the scenario, not real life', 'escolha pelo cenário, não pela vida real', 'elige por el escenario, no por tu experiencia'), T('never leave a question blank', 'nunca deixe questão em branco', 'nunca dejes una pregunta en blanco')]):
        b += text(48, 230 + i * 34, '• ' + t[L], 11, 700, INK, anchor='start')
    b += box(470, 170, 420, 236, 'amber', 12) + text(680, 196, T('Performance-based (PBQs)', 'Baseadas em desempenho (PBQs)', 'Basadas en rendimiento (PBQ)')[L], 13, 800, C['amber'][1])
    for i, t in enumerate([T('simulations, drag-and-drop, configure a screen', 'simulações, arrastar e soltar, configurar uma tela', 'simulaciones, arrastrar y soltar, configurar una pantalla'), T('read all instructions and every tab', 'leia todas as instruções e todas as abas', 'lee todas las instrucciones y cada pestaña'), T('check your work before moving on', 'confira o trabalho antes de seguir', 'revisa tu trabajo antes de seguir'), T('do not let one PBQ eat 20 minutes', 'não deixe um PBQ comer 20 minutos', 'no dejes que un PBQ se coma 20 minutos'), T('the labs in this book are your training', 'os laboratórios deste livro são seu treino', 'los laboratorios de este libro son tu entrenamiento')]):
        b += text(488, 230 + i * 34, '• ' + t[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v4_ch20_career(L):
    title = T('Career paths from this volume', 'Caminhos de carreira a partir deste volume', 'Itinerarios profesionales a partir de este volumen')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(330, 54, 260, 64, 'slate', 12) + text(460, 80, T('Help desk / IT support', 'Help desk / suporte de TI', 'Soporte / mesa de ayuda')[L], 12, 800, INK) + text(460, 102, 'A+ · Network+ · Security+', 10, 700, MUTED)
    mid = [('teal', T('Linux administrator', 'Administrador Linux', 'Administrador Linux'), 'Linux+ · RHCSA'), ('blue', T('Cloud support / admin', 'Suporte / admin de nuvem', 'Soporte / admin de nube'), 'Cloud+ · AZ-900 · AZ-104'), ('violet', T('Systems / virtualization', 'Sistemas / virtualização', 'Sistemas / virtualización'), T('hypervisors, storage, backup', 'hipervisores, armazenamento, backup', 'hipervisores, almacenamiento, copias'))]
    for i, (col, n, c) in enumerate(mid):
        x = 40 + i * 290
        b += box(x, 160, 260, 70, col, 12) + text(x + 130, 188, n[L], 12, 800, C[col][1]) + text(x + 130, 212, c if isinstance(c, str) else c[L], 10, 700, INK)
        b += arrow(460, 118, x + 130, 160)
    top = [(T('Cloud engineer', 'Engenheiro de nuvem', 'Ingeniero de nube'), 'AZ-104 · AWS SAA'), (T('DevOps / platform', 'DevOps / plataforma', 'DevOps / plataforma'), 'Terraform · CKA · AZ-400'), (T('SRE', 'SRE', 'SRE'), T('SLOs, automation, on-call', 'SLOs, automação, plantão', 'SLO, automatización, guardias')), (T('Cloud security', 'Segurança em nuvem', 'Seguridad en la nube'), 'AZ-500 · CCSK'), (T('FinOps analyst', 'Analista de FinOps', 'Analista de FinOps'), 'FinOps Practitioner'), (T('Solutions architect', 'Arquiteto de soluções', 'Arquitecto de soluciones'), 'AZ-305 · Volume 7')]
    for i, (n, c) in enumerate(top):
        x = 30 + i * 145
        b += box(x, 290, 135, 84, 'amber', 10) + text(x + 67, 320, n[L], 11, 800, C['amber'][1], wrapn=16) + text(x + 67, 356, c if isinstance(c, str) else c[L], 9, 700, INK, wrapn=20)
    for xm in (170, 460, 750):
        b += arrow(xm, 230, xm, 290)
    b += text(W / 2, 410, T('Certificates open doors; a portfolio of real projects and clear communication get you hired.', 'Certificações abrem portas; um portfólio de projetos reais e boa comunicação fazem você ser contratado.', 'Las certificaciones abren puertas; un portafolio de proyectos reales y una buena comunicación te consiguen el trabajo.')[L], 11, 800, INK)
    return svg(W, H, b, title)


FIGS.update({'v4-ch20-exams': v4_ch20_exams, 'v4-ch20-map': v4_ch20_map, 'v4-ch20-plan': v4_ch20_plan, 'v4-ch20-day': v4_ch20_day, 'v4-ch20-career': v4_ch20_career})
