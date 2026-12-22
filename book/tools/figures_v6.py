# TechQuest Library, Volume 6 (IT Service Management and Operations) figures.
# Executed inside tools/figures.py after figures_v5.py, so it shares T, box, text, arrow, svg, C, INK, MUTED, LINE, FIGS.


def _t6(v, L):
    return v if isinstance(v, str) else v[L]


def _rows6(b, rows, L, y0=52, step=62):
    for i, (col, n, d) in enumerate(rows):
        y = y0 + i * step; nn, dd = _t6(n, L), _t6(d, L)
        ind = 40 if nn.startswith('   ') else 0
        b += box(30 + ind, y, 860 - ind, 54, col, 8) + text(46 + ind, y + 23, nn.strip(), 13, 800, C[col][1], anchor='start') + text(46 + ind, y + 43, dd.strip(), 10, 700, INK, anchor='start')
    return b


def _grid6(b, items, L, y0=60, hh=150, ty=34, dy=80):
    for i, (col, n, d) in enumerate(items):
        r, c = divmod(i, 3)
        x = 30 + c * 296; y = y0 + r * (hh + 20)
        b += box(x, y, 268, hh, col, 12) + text(x + 134, y + ty, _t6(n, L), 13, 800, C[col][1], wrapn=30) + text(x + 134, y + dy, _t6(d, L), 11, 700, INK)
    return b


def _flow6(b, steps, L, y=60, h=200, ty=92, dy=146):
    n = len(steps); w = (860 - 16 * (n - 1)) / n
    for i, (col, nm, d) in enumerate(steps):
        x = 30 + i * (w + 16)
        b += box(x, y, w, h, col, 12) + text(x + w / 2, y + ty - 60, _t6(nm, L), 14, 800, C[col][1], wrapn=18) + text(x + w / 2, y + dy - 60, _t6(d, L), 10, 700, INK)
        if i < n - 1:
            b += arrow(x + w, y + h / 2, x + w + 16, y + h / 2)
    return b


# ---------------------------------------------------------------- Chapter 1: the big picture
def v6_ch01_what(L):
    title = T('What IT service management connects', 'O que a gestão de serviços de TI conecta', 'Qué conecta la gestión de servicios de TI')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 250, 210, 'green', 12) + text(155, 92, T('Customers and users', 'Clientes e usuários', 'Clientes y usuarios')[L], 14, 800, C['green'][1])
    b += text(155, 150, T('need outcomes:\nsell, treat patients,\nteach, pay staff;\nask for help\nand report problems', 'precisam de resultados:\nvender, atender pacientes,\nensinar, pagar a equipe;\npedem ajuda e\nrelatam problemas', 'necesitan resultados:\nvender, atender pacientes,\nenseñar, pagar al personal;\npiden ayuda y\ninforman problemas')[L], 11, 700, INK)
    b += arrow(280, 165, 335, 165)
    b += box(335, 60, 250, 210, 'blue', 12) + text(460, 92, T('Services', 'Serviços', 'Servicios')[L], 14, 800, C['blue'][1])
    b += text(460, 150, T('email, a laptop ready\non day one, payroll,\nthe store\'s checkout,\nWi-Fi in every room', 'e-mail, um notebook pronto\nno primeiro dia, folha de\npagamento, o caixa da loja,\nWi-Fi em todas as salas', 'correo, un portátil listo\nel primer día, nóminas,\nla caja de la tienda,\nwifi en todas las salas')[L], 11, 700, INK)
    b += arrow(640, 165, 585, 165)
    b += box(640, 60, 250, 210, 'violet', 12) + text(765, 92, T('The provider', 'O provedor', 'El proveedor')[L], 14, 800, C['violet'][1])
    b += text(765, 150, T('service desk, operations,\nengineering, field\nsupport, suppliers\nand partners', 'central de serviços,\noperações, engenharia,\nsuporte de campo,\nfornecedores e parceiros', 'mesa de servicio,\noperaciones, ingeniería,\nsoporte de campo,\nproveedores y socios')[L], 11, 700, INK)
    b += box(30, 296, 860, 100, 'amber', 12) + text(W / 2, 326, T('What holds it together', 'O que mantém tudo junto', 'Qué lo mantiene unido')[L], 13, 800, C['amber'][1])
    b += text(W / 2, 352, T('agreed ways of working (practices), clear roles, good information (tickets, configuration,\nknowledge), tools and automation, and a habit of improving a little every week', 'formas de trabalho combinadas (práticas), papéis claros, boa informação (chamados, configuração,\nconhecimento), ferramentas e automação, e o hábito de melhorar um pouco toda semana', 'formas de trabajo acordadas (prácticas), roles claros, buena información (tickets, configuración,\nconocimiento), herramientas y automatización, y el hábito de mejorar un poco cada semana')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch01_types(L):
    title = T('Five kinds of work every service team handles', 'Cinco tipos de trabalho que toda equipe de serviços trata', 'Cinco tipos de trabajo que maneja todo equipo de servicios')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('Event', 'Evento', 'Evento'), T('a change of state that monitoring notices: "disk 85% full on the file server"', 'uma mudança de estado que o monitoramento nota: "disco 85% cheio no servidor de arquivos"', 'un cambio de estado que detecta la supervisión: "disco al 85 % en el servidor de archivos"')),
            ('rose', T('Incident', 'Incidente', 'Incidente'), T('an unplanned interruption or loss of quality: "nobody in the shop can print receipts"', 'uma interrupção não planejada ou perda de qualidade: "ninguém na loja consegue imprimir recibos"', 'una interrupción no planificada o pérdida de calidad: "nadie en la tienda puede imprimir recibos"')),
            ('amber', T('Problem', 'Problema', 'Problema'), T('the cause, or possible cause, of one or more incidents: "the print server driver crashes"', 'a causa, ou possível causa, de um ou mais incidentes: "o driver do servidor de impressão trava"', 'la causa, o posible causa, de uno o más incidentes: "el controlador del servidor de impresión falla"')),
            ('green', T('Service request', 'Requisição de serviço', 'Solicitud de servicio'), T('a normal, expected ask: "a new starter needs a laptop and an email account"', 'um pedido normal e esperado: "um novo funcionário precisa de notebook e e-mail"', 'una petición normal y esperada: "una nueva incorporación necesita portátil y correo"')),
            ('blue', T('Change', 'Mudança', 'Cambio'), T('adding, modifying or removing something that could affect services: "replace the print server"', 'acrescentar, alterar ou remover algo que pode afetar serviços: "trocar o servidor de impressão"', 'añadir, modificar o quitar algo que puede afectar a los servicios: "sustituir el servidor de impresión"'))]
    b = _rows6(b, rows, L)
    b += text(W / 2, 370, T('Each kind has its own goal, priority rules and owner: mixing them up is the most common ticket mistake.', 'Cada tipo tem objetivo, regras de prioridade e dono próprios: misturá-los é o erro mais comum nos chamados.', 'Cada tipo tiene su objetivo, reglas de prioridad y dueño: mezclarlos es el error más común en los tickets.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch01_history(L):
    title = T('How ITIL evolved', 'Como o ITIL evoluiu', 'Cómo evolucionó ITIL')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    pts = [('slate', 'late 1980s', T('UK government\npublishes the first\nIT management\nbooks', 'o governo britânico\npublica os primeiros\nlivros de gestão\nde TI', 'el gobierno británico\npublica los primeros\nlibros de gestión\nde TI')),
           ('blue', '2000–2001', T('ITIL v2: service\nsupport and service\ndelivery', 'ITIL v2: suporte\ne entrega de\nserviços', 'ITIL v2: soporte\ny entrega de\nservicios')),
           ('violet', '2007 / 2011', T('ITIL v3: the five-\nstage service\nlifecycle', 'ITIL v3: o ciclo\nde vida de serviço\nem cinco fases', 'ITIL v3: el ciclo\nde vida del servicio\nen cinco fases')),
           ('green', '2019', T('ITIL 4: service\nvalue system and\n34 practices', 'ITIL 4: sistema de\nvalor de serviço e\n34 práticas', 'ITIL 4: sistema de\nvalor del servicio\ny 34 prácticas')),
           ('amber', '2026', T('ITIL (Version 5):\nproducts and services,\nan 8-activity lifecycle\nand AI guidance', 'ITIL (Version 5):\nprodutos e serviços,\nciclo de vida de 8\natividades e IA', 'ITIL (Version 5):\nproductos y servicios,\nciclo de vida de 8\nactividades e IA'))]
    b += f'<line x1="40" y1="200" x2="880" y2="200" stroke="{LINE}" stroke-width="4"/>'
    for i, (col, yr, d) in enumerate(pts):
        x = 110 + i * 175
        b += f'<circle cx="{x}" cy="200" r="12" fill="{C[col][0]}" stroke="{C[col][1]}" stroke-width="3"/>'
        b += text(x, 170, yr, 14, 800, C[col][1])
        b += box(x - 80, 226, 160, 120, col, 10) + text(x, 256, d[L], 10, 700, INK)
    b += text(W / 2, 90, T('Owned by PeopleCert since it bought AXELOS in 2021; ITIL 4 certificates stay valid under Version 5.', 'Da PeopleCert desde que ela comprou a AXELOS em 2021; os certificados ITIL 4 continuam válidos na Version 5.', 'De PeopleCert desde que compró AXELOS en 2021; los certificados ITIL 4 siguen siendo válidos con Version 5.')[L], 11, 700, MUTED)
    b += text(W / 2, 380, T('Each version kept the best ideas of the last one: it is an evolution, not a restart.', 'Cada versão manteve as melhores ideias da anterior: é evolução, não recomeço.', 'Cada versión conservó las mejores ideas de la anterior: es una evolución, no un reinicio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch01_frameworks(L):
    title = T('ITIL and its neighbours', 'O ITIL e os seus vizinhos', 'ITIL y sus vecinos')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', 'ITIL (Version 5)', T('guidance for managing digital\nproducts and services:\nvalue, practices, lifecycle', 'orientação para gerenciar\nprodutos e serviços digitais:\nvalor, práticas, ciclo de vida', 'orientación para gestionar\nproductos y servicios digitales:\nvalor, prácticas, ciclo de vida')),
             ('violet', 'ISO/IEC 20000-1', T('a certifiable standard: what\na service management system\nmust do (2018 edition)', 'uma norma certificável: o que\num sistema de gestão de\nserviços deve fazer (2018)', 'una norma certificable: qué\ndebe hacer un sistema de\ngestión de servicios (2018)')),
             ('slate', 'COBIT 7', T('ISACA\'s framework for\ngoverning information and\ntechnology (released 2026)', 'o framework da ISACA para\ngovernar informação e\ntecnologia (lançado em 2026)', 'el marco de ISACA para\ngobernar la información y\nla tecnología (2026)')),
             ('green', T('DevOps and SRE', 'DevOps e SRE', 'DevOps y SRE'), T('fast, safe delivery; reliability\nwith SLOs, error budgets\nand automation', 'entrega rápida e segura;\nconfiabilidade com SLOs,\norçamento de erro e automação', 'entrega rápida y segura;\nfiabilidad con SLO,\npresupuestos de error y automatización')),
             ('amber', T('Lean and Agile', 'Lean e Ágil', 'Lean y Agile'), T('remove waste, work in\nsmall steps, use feedback\n(Scrum, Kanban)', 'tirar desperdício, trabalhar\nem passos curtos, usar\nfeedback (Scrum, Kanban)', 'quitar desperdicio, trabajar\nen pasos cortos, usar\nretroalimentación (Scrum, Kanban)')),
             ('rose', 'SIAM', T('service integration and\nmanagement: coordinating\nmany suppliers as one', 'integração e gestão de\nserviços: coordenar muitos\nfornecedores como um só', 'integración y gestión de\nservicios: coordinar muchos\nproveedores como uno solo'))]
    b = _grid6(b, items, L)
    b += text(W / 2, 404, T('They complement each other: most organizations borrow from several.', 'Eles se complementam: a maioria das organizações usa um pouco de vários.', 'Se complementan: la mayoría de las organizaciones toma un poco de varios.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch01_ops(L):
    title = T('IT operations: keeping services running', 'Operações de TI: mantendo os serviços funcionando', 'Operaciones de TI: mantener los servicios en marcha')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Monitoring and events', 'Monitoramento e eventos', 'Supervisión y eventos'), T('see problems before\nusers do (chapter 12)', 'ver os problemas antes\ndos usuários (capítulo 12)', 'ver los problemas antes\nque los usuarios (capítulo 12)')),
             ('green', T('Availability and capacity', 'Disponibilidade e capacidade', 'Disponibilidad y capacidad'), T('enough resources, few\noutages, quick recovery\n(chapter 13)', 'recursos suficientes, poucas\nquedas, recuperação rápida\n(capítulo 13)', 'recursos suficientes, pocas\ncaídas, recuperación rápida\n(capítulo 13)')),
             ('violet', T('Continuity and backup', 'Continuidade e backup', 'Continuidad y copias'), T('keep working through\ndisasters; tested\nrestores (chapter 13)', 'continuar trabalhando em\ndesastres; restaurações\ntestadas (capítulo 13)', 'seguir trabajando en\ndesastres; restauraciones\nprobadas (capítulo 13)')),
             ('amber', T('Assets and configuration', 'Ativos e configuração', 'Activos y configuración'), T('know what you have,\nwho owns it and how it\nconnects (chapter 11)', 'saber o que você tem,\nde quem é e como se\nliga (capítulo 11)', 'saber qué tiene, de\nquién es y cómo se\nconecta (capítulo 11)')),
             ('slate', T('Devices and printers', 'Dispositivos e impressoras', 'Dispositivos e impresoras'), T('laptops, phones and print\nfleets from purchase to\ndisposal (chapters 15-16)', 'notebooks, celulares e\nimpressoras da compra ao\ndescarte (capítulos 15-16)', 'portátiles, móviles e\nimpresoras de la compra a\nla retirada (capítulos 15-16)')),
             ('rose', T('Suppliers and security', 'Fornecedores e segurança', 'Proveedores y seguridad'), T('contracts that support\nservices; secure, audited\noperations (chapter 14)', 'contratos que sustentam\nos serviços; operação segura\ne auditada (capítulo 14)', 'contratos que sostienen\nlos servicios; operación\nsegura y auditada (capítulo 14)'))]
    b = _grid6(b, items, L)
    b += text(W / 2, 404, T('Service management decides what good looks like; operations makes it happen every day.', 'A gestão de serviços decide como é o bom; as operações fazem acontecer todo dia.', 'La gestión de servicios decide cómo es lo bueno; las operaciones lo hacen realidad cada día.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch01-what': v6_ch01_what, 'v6-ch01-types': v6_ch01_types, 'v6-ch01-history': v6_ch01_history, 'v6-ch01-frameworks': v6_ch01_frameworks, 'v6-ch01-ops': v6_ch01_ops})


# ---------------------------------------------------------------- Chapter 2: value, products and services
def v6_ch02_value(L):
    title = T('What value means to a service consumer', 'O que valor significa para quem consome um serviço', 'Qué significa el valor para quien consume un servicio')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('green', T('Outcomes supported', 'Resultados apoiados', 'Resultados facilitados'), T('what the consumer wants to\nachieve: register for classes\nfrom a phone in two minutes', 'o que o consumidor quer\nalcançar: fazer matrícula pelo\ncelular em dois minutos', 'lo que el consumidor quiere\nconseguir: matricularse desde\nel móvil en dos minutos')),
             ('blue', T('Costs removed', 'Custos removidos', 'Costes eliminados'), T('no queues at the office,\nno printed forms, fewer\nstaff hours at peak', 'sem filas na secretaria,\nsem formulários impressos,\nmenos horas de equipe no pico', 'sin colas en secretaría,\nsin formularios impresos,\nmenos horas de personal')),
             ('violet', T('Risks removed', 'Riscos removidos', 'Riesgos eliminados'), T('lost paper forms,\ntyping errors, missed\ndeadlines', 'formulários perdidos,\nerros de digitação,\nprazos perdidos', 'formularios perdidos,\nerrores al teclear,\nplazos incumplidos')),
             ('amber', T('Costs imposed', 'Custos impostos', 'Costes impuestos'), T('a subscription, a phone\nwith data, time to learn\nthe app', 'uma assinatura, celular\ncom internet, tempo para\naprender o app', 'una suscripción, un móvil\ncon datos, tiempo para\naprender la app')),
             ('rose', T('Risks imposed', 'Riscos impostos', 'Riesgos impuestos'), T('outage on the last day,\npersonal data exposed,\ndependence on one supplier', 'queda no último dia,\ndados pessoais expostos,\ndependência de um fornecedor', 'caída el último día,\ndatos personales expuestos,\ndependencia de un proveedor')),
             ('slate', T('The consumer decides', 'Quem consome decide', 'Quien consume decide'), T('value exists when outcomes\nare worth more than the\ncosts and risks that remain', 'há valor quando os resultados\nvalem mais que os custos\ne riscos que sobram', 'hay valor cuando los resultados\nvalen más que los costes\ny riesgos que quedan'))]
    b = _grid6(b, items, L)
    b += text(W / 2, 404, T('Value is always judged by the people who receive the service, not by the provider.', 'O valor é sempre julgado por quem recebe o serviço, não pelo provedor.', 'El valor siempre lo juzga quien recibe el servicio, no el proveedor.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch02_uw(L):
    title = T('Utility and warranty', 'Utilidade e garantia', 'Utilidad y garantía')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 400, 230, 'green', 12) + text(230, 92, T('Utility: fit for purpose', 'Utilidade: adequado ao propósito', 'Utilidad: apto para el propósito')[L], 15, 800, C['green'][1])
    b += text(230, 150, T('what the service does\n\nfeatures that support the outcome\nor remove a constraint:\n"students can enrol, pay and\nsee their timetable"', 'o que o serviço faz\n\nfuncionalidades que apoiam o\nresultado ou removem uma restrição:\n"alunos fazem matrícula, pagam\ne veem a grade"', 'lo que hace el servicio\n\nfunciones que apoyan el resultado\no quitan una restricción:\n"los estudiantes se matriculan,\npagan y ven su horario"')[L], 11, 700, INK)
    b += text(W / 2, 180, '+', 34, 800, MUTED)
    b += box(490, 60, 400, 230, 'blue', 12) + text(690, 92, T('Warranty: fit for use', 'Garantia: adequado ao uso', 'Garantía: apto para el uso')[L], 15, 800, C['blue'][1])
    b += text(690, 150, T('how well it does it\n\navailability, capacity, security,\ncontinuity and performance that\nmeet the agreed levels:\n"works for 8,000 students at once"', 'o quão bem ele faz\n\ndisponibilidade, capacidade,\nsegurança, continuidade e desempenho\nnos níveis combinados:\n"funciona com 8.000 alunos ao mesmo tempo"', 'lo bien que lo hace\n\ndisponibilidad, capacidad, seguridad,\ncontinuidad y rendimiento en\nlos niveles acordados:\n"funciona con 8000 estudiantes a la vez"')[L], 11, 700, INK)
    b += box(30, 310, 860, 70, 'amber', 12) + text(W / 2, 340, T('Both are needed: a service with great features that fails on enrolment day creates no value,', 'Os dois são necessários: um serviço cheio de funções que cai no dia da matrícula não cria valor,', 'Hacen falta ambas: un servicio con grandes funciones que cae el día de la matrícula no crea valor,')[L], 11, 700, INK)
    b += text(W / 2, 360, T('and a very reliable service that does the wrong thing creates none either.', 'e um serviço muito confiável que faz a coisa errada também não cria.', 'y un servicio muy fiable que hace lo equivocado tampoco lo crea.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch02_offer(L):
    title = T('From resources to a service offering', 'Dos recursos a uma oferta de serviço', 'De los recursos a una oferta de servicio')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 250, 250, 'slate', 12) + text(155, 90, T('Resources', 'Recursos', 'Recursos')[L], 14, 800, C['slate'][1])
    b += text(155, 160, T('people, software,\nservers, network,\ndata, suppliers,\nbudget', 'pessoas, software,\nservidores, rede,\ndados, fornecedores,\norçamento', 'personas, software,\nservidores, red,\ndatos, proveedores,\npresupuesto')[L], 11, 700, INK)
    b += arrow(280, 185, 330, 185)
    b += box(330, 60, 250, 250, 'violet', 12) + text(455, 90, T('Product', 'Produto', 'Producto')[L], 14, 800, C['violet'][1])
    b += text(455, 160, T('resources configured\nto offer value:\n"the student\nmobile platform"', 'recursos configurados\npara oferecer valor:\n"a plataforma móvel\ndo aluno"', 'recursos configurados\npara ofrecer valor:\n"la plataforma móvil\ndel estudiante"')[L], 11, 700, INK)
    b += arrow(580, 185, 630, 185)
    b += box(630, 60, 260, 250, 'blue', 12) + text(760, 90, T('Service offering', 'Oferta de serviço', 'Oferta de servicio')[L], 14, 800, C['blue'][1])
    b += text(760, 130, T('for a target group:', 'para um público-alvo:', 'para un público objetivo:')[L], 11, 700, MUTED)
    b += text(760, 160, T('goods (ownership passes:\na loaned tablet kept by graduates)', 'bens (a posse passa:\num tablet que o formando fica)', 'bienes (la propiedad pasa:\nuna tableta que se queda el graduado)')[L], 10, 700, INK)
    b += text(760, 210, T('access to resources\n(an account on the platform)', 'acesso a recursos\n(uma conta na plataforma)', 'acceso a recursos\n(una cuenta en la plataforma)')[L], 10, 700, INK)
    b += text(760, 255, T('service actions (help desk,\nresetting access, training)', 'ações de serviço (suporte,\nredefinir acesso, treinamento)', 'acciones de servicio (soporte,\nrestablecer acceso, formación)')[L], 10, 700, INK)
    b += box(30, 330, 860, 70, 'green', 12) + text(W / 2, 358, T('One product can support several offerings: "students", "staff" and "visiting researchers"', 'Um produto pode sustentar várias ofertas: "alunos", "funcionários" e "pesquisadores visitantes"', 'Un producto puede sostener varias ofertas: "estudiantes", "personal" e "investigadores visitantes"')[L], 11, 700, INK)
    b += text(W / 2, 378, T('get different access, support hours and prices from the same platform.', 'recebem acessos, horários de suporte e preços diferentes da mesma plataforma.', 'reciben accesos, horarios de soporte y precios distintos de la misma plataforma.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch02_roles(L):
    title = T('Who is who in a service relationship', 'Quem é quem em uma relação de serviço', 'Quién es quién en una relación de servicio')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Service provider', 'Provedor de serviço', 'Proveedor de servicio'), T('the organization that provides the service: an internal IT team or an external company', 'a organização que fornece o serviço: uma equipe interna de TI ou uma empresa externa', 'la organización que presta el servicio: un equipo interno de TI o una empresa externa')),
            ('green', T('Service consumer', 'Consumidor de serviço', 'Consumidor de servicio'), T('the organization that receives it; inside it, three roles:', 'a organização que o recebe; dentro dela, três papéis:', 'la organización que lo recibe; dentro de ella, tres papeles:')),
            ('green', T('   Customer', '   Cliente', '   Cliente'), T('   defines requirements and is responsible for the outcomes: the dean of students', '   define requisitos e responde pelos resultados: a pró-reitoria de graduação', '   define requisitos y responde de los resultados: el vicerrectorado de estudiantes')),
            ('green', T('   User', '   Usuário', '   Usuario'), T('   uses the service: students and the enrolment office staff', '   usa o serviço: os alunos e a equipe da secretaria', '   usa el servicio: los estudiantes y el personal de secretaría')),
            ('green', T('   Sponsor', '   Patrocinador', '   Patrocinador'), T('   authorizes the budget: the university\'s finance director', '   autoriza o orçamento: o diretor financeiro da universidade', '   autoriza el presupuesto: el director financiero de la universidad')),
            ('slate', T('Other stakeholders', 'Outras partes interessadas', 'Otras partes interesadas'), T('suppliers, regulators, parents, the community, employees of the provider', 'fornecedores, reguladores, pais, a comunidade, os funcionários do provedor', 'proveedores, reguladores, familias, la comunidad, los empleados del proveedor'))]
    b = _rows6(b, rows, L)
    return svg(W, H, b, title)


def v6_ch02_journey(L):
    title = T('The service relationship and the user journey', 'A relação de serviço e a jornada do usuário', 'La relación de servicio y el recorrido del usuario')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Explore', 'Explorar', 'Explorar'), T('learn the service\nexists and what\nit offers', 'saber que o serviço\nexiste e o que\nele oferece', 'saber que el servicio\nexiste y qué\nofrece')),
             ('blue', T('Engage', 'Engajar', 'Implicarse'), T('agree what is\nneeded: an order,\nan agreement', 'combinar o que é\npreciso: um pedido,\num acordo', 'acordar lo que se\nnecesita: un pedido,\nun acuerdo')),
             ('violet', T('Onboard', 'Integrar', 'Incorporarse'), T('get access,\nsettings and\ntraining', 'receber acesso,\nconfigurações e\ntreinamento', 'recibir acceso,\najustes y\nformación')),
             ('green', T('Use and get help', 'Usar e pedir ajuda', 'Usar y pedir ayuda'), T('daily use, requests,\nincidents, feedback\n(service actions)', 'uso diário, pedidos,\nincidentes, feedback\n(ações de serviço)', 'uso diario, peticiones,\nincidentes, opiniones\n(acciones de servicio)')),
             ('amber', T('Offboard', 'Desligar', 'Salir'), T('leave cleanly:\naccess removed,\ndata returned', 'sair sem pendências:\nacesso removido,\ndados devolvidos', 'salir limpiamente:\nacceso retirado,\ndatos devueltos'))]
    b = _flow6(b, steps, L)
    b += box(30, 288, 860, 104, 'rose', 12) + text(W / 2, 316, T('Service provision + service consumption + service relationship management', 'Fornecimento do serviço + consumo do serviço + gestão do relacionamento', 'Prestación del servicio + consumo del servicio + gestión de la relación')[L], 13, 800, C['rose'][1])
    b += text(W / 2, 346, T('Each touchpoint is an interaction. The sum of interactions is the experience: one bad step,\nsuch as a lost onboarding email, can spoil the whole journey.', 'Cada ponto de contato é uma interação. A soma das interações é a experiência: um passo ruim,\ncomo um e-mail de boas-vindas perdido, pode estragar a jornada inteira.', 'Cada punto de contacto es una interacción. La suma de interacciones es la experiencia: un mal paso,\ncomo un correo de bienvenida perdido, puede estropear todo el recorrido.')[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v6-ch02-value': v6_ch02_value, 'v6-ch02-uw': v6_ch02_uw, 'v6-ch02-offer': v6_ch02_offer, 'v6-ch02-roles': v6_ch02_roles, 'v6-ch02-journey': v6_ch02_journey})


# ---------------------------------------------------------------- Chapter 3: value system and guiding principles
def v6_ch03_vs(L):
    title = T('The ITIL value system', 'O sistema de valor do ITIL', 'El sistema de valor de ITIL')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 150, 140, 120, 'slate', 12) + text(100, 190, T('Opportunity\nand demand', 'Oportunidade\ne demanda', 'Oportunidad\ny demanda')[L], 13, 800, C['slate'][1])
    b += arrow(170, 210, 200, 210)
    b += box(200, 56, 520, 312, 'blue', 14)
    b += box(220, 76, 480, 46, 'violet', 8) + text(460, 104, T('Guiding principles', 'Princípios orientadores', 'Principios guía')[L], 13, 800, C['violet'][1])
    b += box(220, 132, 480, 46, 'slate', 8) + text(460, 160, T('Governance', 'Governança', 'Gobierno')[L], 13, 800, C['slate'][1])
    b += box(220, 188, 480, 66, 'green', 8) + text(460, 212, T('Value chain: the 8 lifecycle activities', 'Cadeia de valor: as 8 atividades do ciclo de vida', 'Cadena de valor: las 8 actividades del ciclo de vida')[L], 13, 800, C['green'][1])
    b += text(460, 236, T('discover · design · acquire · build · transition · operate · deliver · support', 'descobrir · desenhar · adquirir · construir · transição · operar · entregar · suportar', 'descubrir · diseñar · adquirir · construir · transición · operar · entregar · soporte')[L], 10, 700, INK)
    b += box(220, 264, 480, 46, 'amber', 8) + text(460, 292, T('Practices (34)', 'Práticas (34)', 'Prácticas (34)')[L], 13, 800, C['amber'][1])
    b += box(220, 316, 480, 40, 'rose', 8) + text(460, 341, T('Continual improvement', 'Melhoria contínua', 'Mejora continua')[L], 13, 800, C['rose'][1])
    b += arrow(720, 210, 750, 210)
    b += box(750, 150, 140, 120, 'green', 12) + text(820, 200, T('Value', 'Valor', 'Valor')[L], 15, 800, C['green'][1])
    b += text(W / 2, 400, T('The components work as one system: none of them creates value on its own.', 'Os componentes funcionam como um sistema: nenhum deles cria valor sozinho.', 'Los componentes funcionan como un sistema: ninguno crea valor por sí solo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch03_principles(L):
    title = T('The seven guiding principles', 'Os sete princípios orientadores', 'Los siete principios guía')[L]
    W, H = 920, 500; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('1  Focus on value', '1  Foque no valor', '1  Enfocarse en el valor'), T('everything should link back to value for stakeholders; know who the consumer is and what they value', 'tudo deve se ligar ao valor para as partes interessadas; saiba quem é o consumidor e o que ele valoriza', 'todo debe enlazar con el valor para las partes interesadas; sepa quién es el consumidor y qué valora')),
            ('blue', T('2  Start where you are', '2  Comece de onde você está', '2  Empezar donde se está'), T('look at what exists and works before building anew; observe directly, measure honestly', 'veja o que existe e funciona antes de construir do zero; observe diretamente, meça com honestidade', 'mire lo que existe y funciona antes de construir de nuevo; observe directamente, mida con honestidad')),
            ('violet', T('3  Progress iteratively with feedback', '3  Progrida iterativamente com feedback', '3  Avanzar de forma iterativa con retroalimentación'), T('small, manageable steps; collect feedback at each one and adjust', 'passos pequenos e gerenciáveis; colete feedback em cada um e ajuste', 'pasos pequeños y manejables; recoja opiniones en cada uno y ajuste')),
            ('amber', T('4  Collaborate and promote visibility', '4  Colabore e promova a visibilidade', '4  Colaborar y promover la visibilidad'), T('involve the right people; make work, decisions and problems visible', 'envolva as pessoas certas; torne visíveis o trabalho, as decisões e os problemas', 'implique a las personas adecuadas; haga visibles el trabajo, las decisiones y los problemas')),
            ('slate', T('5  Think and work holistically', '5  Pense e trabalhe de forma holística', '5  Pensar y trabajar de forma holística'), T('no part works alone; consider the whole system and all four dimensions', 'nenhuma parte funciona sozinha; considere o sistema inteiro e as quatro dimensões', 'ninguna parte funciona sola; considere todo el sistema y las cuatro dimensiones')),
            ('rose', T('6  Keep it simple and practical', '6  Mantenha simples e prático', '6  Mantenerlo simple y práctico'), T('use the fewest steps that achieve the objective; remove what adds no value', 'use o mínimo de passos que alcança o objetivo; tire o que não agrega valor', 'use los mínimos pasos que logran el objetivo; quite lo que no aporta valor')),
            ('green', T('7  Optimize and automate', '7  Otimize e automatize', '7  Optimizar y automatizar'), T('first simplify and improve the work, then automate it; keep people for what needs judgement', 'primeiro simplifique e melhore o trabalho, depois automatize; deixe as pessoas para o que exige julgamento', 'primero simplifique y mejore el trabajo, luego automatice; deje a las personas lo que requiere criterio'))]
    b = _rows6(b, rows, L, y0=50, step=62)
    return svg(W, H, b, title)


def v6_ch03_gov(L):
    title = T('Governance: evaluate, direct, monitor', 'Governança: avaliar, dirigir, monitorar', 'Gobierno: evaluar, dirigir, supervisar')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [('violet', T('Evaluate', 'Avaliar', 'Evaluar'), T('the organization, its\nstrategy, portfolio and\nrelationships, as\nneeds change', 'a organização, sua\nestratégia, portfólio e\nrelações, conforme as\nnecessidades mudam', 'la organización, su\nestrategia, cartera y\nrelaciones, según\ncambian las necesidades')),
             ('blue', T('Direct', 'Dirigir', 'Dirigir'), T('assign responsibility\nfor strategy and\npolicies; set\nrisk appetite', 'atribuir responsabilidade\npela estratégia e\npolíticas; definir\no apetite a risco', 'asignar responsabilidad\nde la estrategia y\npolíticas; fijar el\napetito de riesgo')),
             ('green', T('Monitor', 'Monitorar', 'Supervisar'), T('performance and\ncompliance against\nthe strategy and\npolicies', 'desempenho e\nconformidade frente\nà estratégia e\nàs políticas', 'rendimiento y\ncumplimiento frente\na la estrategia y\nlas políticas'))]
    b = _flow6(b, steps, L, h=180)
    b += box(30, 268, 860, 110, 'amber', 12) + text(W / 2, 296, T('Governing body vs management', 'Órgão de governança x gestão', 'Órgano de gobierno frente a gestión')[L], 13, 800, C['amber'][1])
    b += text(W / 2, 326, T('The governing body (board, owners, council) is accountable and sets direction.\nManagement plans and runs the work within that direction and reports back.\nIn a small company the same people may do both, but the two activities are different.', 'O órgão de governança (conselho, donos, diretoria) responde e define a direção.\nA gestão planeja e executa o trabalho dentro dessa direção e presta contas.\nEm uma empresa pequena, as mesmas pessoas podem fazer os dois, mas as atividades são diferentes.', 'El órgano de gobierno (consejo, propietarios, junta) rinde cuentas y fija la dirección.\nLa gestión planifica y ejecuta el trabajo dentro de esa dirección e informa.\nEn una empresa pequeña las mismas personas pueden hacer ambas cosas, pero son actividades distintas.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch03_practices(L):
    title = T('The 34 practices in two groups', 'As 34 práticas em dois grupos', 'Las 34 prácticas en dos grupos')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    ps = T('availability · business analysis · capacity and performance · change enablement\ndeployment · incident · information security · infrastructure and platform\nIT asset · monitoring and event · problem · release · service catalog\nservice configuration · service continuity · service design · service desk\nservice financial · service level · service request · service validation and testing\nsoftware development and management',
           'disponibilidade · análise de negócio · capacidade e desempenho · habilitação de mudanças\nimplantação · incidentes · segurança da informação · infraestrutura e plataforma\nativos de TI · monitoramento e eventos · problemas · liberação · catálogo de serviços\nconfiguração de serviço · continuidade de serviço · desenho de serviço · central de serviços\nfinanças de serviço · nível de serviço · requisições de serviço · validação e teste\ndesenvolvimento e gestão de software',
           'disponibilidad · análisis de negocio · capacidad y rendimiento · habilitación de cambios\nimplementación · incidentes · seguridad de la información · infraestructura y plataforma\nactivos de TI · supervisión y eventos · problemas · versiones · catálogo de servicios\nconfiguración del servicio · continuidad del servicio · diseño del servicio · mesa de servicio\nfinanzas del servicio · nivel de servicio · solicitudes de servicio · validación y pruebas\ndesarrollo y gestión de software')[L]
    gs = T('architecture · continual improvement · knowledge · measurement and reporting\norganizational change · portfolio · project · relationship\nrisk · strategy · supplier · workforce and talent',
           'arquitetura · melhoria contínua · conhecimento · medição e relatórios\nmudança organizacional · portfólio · projetos · relacionamento\nrisco · estratégia · fornecedores · força de trabalho e talentos',
           'arquitectura · mejora continua · conocimiento · medición e informes\ncambio organizativo · cartera · proyectos · relaciones\nriesgos · estrategia · proveedores · personal y talento')[L]
    b += box(30, 56, 860, 176, 'blue', 12) + text(W / 2, 84, T('Product and service management practices (22)', 'Práticas de gestão de produtos e serviços (22)', 'Prácticas de gestión de productos y servicios (22)')[L], 14, 800, C['blue'][1])
    b += text(W / 2, 116, ps, 12, 700, INK)
    b += box(30, 246, 860, 116, 'green', 12) + text(W / 2, 274, T('General management practices (12)', 'Práticas de gestão geral (12)', 'Prácticas de gestión general (12)')[L], 14, 800, C['green'][1])
    b += text(W / 2, 306, gs, 12, 700, INK)
    b += text(W / 2, 386, T('Most official names add "management" (incident management). A practice is a set of resources for a type of work, not a department or a single process.', 'A maioria dos nomes oficiais leva "gestão" (gestão de incidentes). Uma prática é um conjunto de recursos para um tipo de trabalho, não um departamento nem um único processo.', 'La mayoría de los nombres oficiales llevan "gestión" (gestión de incidentes). Una práctica es un conjunto de recursos para un tipo de trabajo, no un departamento ni un único proceso.')[L], 10, 700, MUTED, wrapn=130)
    return svg(W, H, b, title)


def v6_ch03_ci(L):
    title = T('The continual improvement model', 'O modelo de melhoria contínua', 'El modelo de mejora continua')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('violet', T('1 What is the vision?', '1 Qual é a visão?', '1 ¿Cuál es la visión?'), T('link to goals', 'ligar aos objetivos', 'enlazar con objetivos')),
             ('blue', T('2 Where are we now?', '2 Onde estamos agora?', '2 ¿Dónde estamos?'), T('baseline', 'linha de base', 'línea base')),
             ('slate', T('3 Where do we want to be?', '3 Onde queremos estar?', '3 ¿Dónde queremos estar?'), T('measurable target', 'meta mensurável', 'objetivo medible')),
             ('amber', T('4 How do we get there?', '4 Como chegamos lá?', '4 ¿Cómo llegamos?'), T('plan, small steps', 'plano, passos curtos', 'plan, pasos cortos'))]
    b = _flow6(b, steps, L, y=56, h=130, ty=96, dy=146)
    steps2 = [('green', T('5 Take action', '5 Agir', '5 Actuar'), T('do it, iteratively', 'fazer, iterativamente', 'hacerlo, iterativamente')),
              ('rose', T('6 Did we get there?', '6 Chegamos lá?', '6 ¿Llegamos?'), T('measure vs target', 'medir x meta', 'medir frente al objetivo')),
              ('violet', T('7 How do we keep the momentum going?', '7 Como manter o ritmo?', '7 ¿Cómo mantener el impulso?'), T('embed, share, repeat', 'consolidar, divulgar, repetir', 'consolidar, difundir, repetir'))]
    b = _flow6(b, steps2, L, y=206, h=130, ty=96, dy=146)
    b += text(W / 2, 370, T('Steps can loop back: if the measures in step 6 miss the target, return to step 4 or even step 2.', 'Os passos podem voltar: se as medidas do passo 6 não atingirem a meta, volte ao passo 4 ou até ao 2.', 'Los pasos pueden volver atrás: si las medidas del paso 6 no alcanzan el objetivo, vuelva al paso 4 o incluso al 2.')[L], 11, 700, MUTED)
    b += text(W / 2, 394, T('Ideas are kept in a continual improvement register and prioritized by value and effort.', 'As ideias ficam em um registro de melhoria contínua e são priorizadas por valor e esforço.', 'Las ideas se guardan en un registro de mejora continua y se priorizan por valor y esfuerzo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch03-vs': v6_ch03_vs, 'v6-ch03-principles': v6_ch03_principles, 'v6-ch03-gov': v6_ch03_gov, 'v6-ch03-practices': v6_ch03_practices, 'v6-ch03-ci': v6_ch03_ci})


# ---------------------------------------------------------------- Chapter 4: four dimensions and lifecycle
def v6_ch04_dims(L):
    title = T('The four dimensions of product and service management', 'As quatro dimensões da gestão de produtos e serviços', 'Las cuatro dimensiones de la gestión de productos y servicios')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    q = [('violet', 30, 56, T('Organizations and people', 'Organizações e pessoas', 'Organizaciones y personas'), T('structure, roles, skills, culture,\nleadership, and how people\nwork with AI', 'estrutura, papéis, habilidades,\ncultura, liderança, e como as\npessoas trabalham com IA', 'estructura, roles, competencias,\ncultura, liderazgo, y cómo trabajan\nlas personas con la IA')),
         ('blue', 470, 56, T('Information and technology', 'Informação e tecnologia', 'Información y tecnología'), T('the information and knowledge\nneeded, and the technology\nthat stores and uses it', 'a informação e o conhecimento\nnecessários, e a tecnologia\nque os guarda e usa', 'la información y el conocimiento\nnecesarios, y la tecnología\nque los guarda y usa')),
         ('amber', 30, 216, T('Partners and suppliers', 'Parceiros e fornecedores', 'Socios y proveedores'), T('other organizations involved:\ncontracts, integration, and what\nto do in-house or buy', 'outras organizações envolvidas:\ncontratos, integração, e o que\nfazer em casa ou comprar', 'otras organizaciones implicadas:\ncontratos, integración, y qué\nhacer en casa o comprar')),
         ('green', 470, 216, T('Value streams and processes', 'Fluxos de valor e processos', 'Flujos de valor y procesos'), T('how the parts work together:\nthe steps, handoffs and\nactivities that create value', 'como as partes trabalham juntas:\nos passos, repasses e\natividades que criam valor', 'cómo trabajan juntas las partes:\nlos pasos, traspasos y\nactividades que crean valor'))]
    for col, x, y, n, d in q:
        b += box(x, y, 420, 144, col, 12) + text(x + 210, y + 32, n[L], 14, 800, C[col][1]) + text(x + 210, y + 72, d[L], 11, 700, INK)
    b += f'<circle cx="460" cy="216" r="50" fill="#fff" stroke="{LINE}" stroke-width="3"/>' + text(460, 210, T('Value', 'Valor', 'Valor')[L], 13, 800, INK) + text(460, 228, T('for all', 'para todos', 'para todos')[L], 10, 700, MUTED)
    b += box(30, 378, 860, 46, 'slate', 10) + text(W / 2, 406, T('External factors around all four: political, economic, social, technological, legal, environmental (PESTLE)', 'Fatores externos em volta das quatro: políticos, econômicos, sociais, tecnológicos, legais, ambientais (PESTLE)', 'Factores externos alrededor de las cuatro: políticos, económicos, sociales, tecnológicos, legales, ambientales (PESTLE)')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch04_pestle(L):
    title = T('External factors (PESTLE) in IT services', 'Fatores externos (PESTLE) nos serviços de TI', 'Factores externos (PESTLE) en los servicios de TI')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('violet', T('Political', 'Políticos', 'Políticos'), T('government policy, public\nprocurement rules, trade\nand export controls', 'políticas de governo, regras\nde compras públicas, controles\nde comércio e exportação', 'políticas de gobierno, normas\nde contratación pública, controles\nde comercio y exportación')),
             ('blue', T('Economic', 'Econômicos', 'Económicos'), T('exchange rates for cloud bills\nin dollars, budgets, interest\nrates, labour costs', 'câmbio nas faturas de nuvem\nem dólar, orçamentos, juros,\ncusto da mão de obra', 'tipo de cambio en facturas de\nnube en dólares, presupuestos,\ntipos de interés, costes laborales')),
             ('green', T('Social', 'Sociais', 'Sociales'), T('user expectations, remote\nwork, digital skills,\naccessibility, trust', 'expectativas dos usuários,\ntrabalho remoto, habilidades\ndigitais, acessibilidade, confiança', 'expectativas de los usuarios,\nteletrabajo, competencias\ndigitales, accesibilidad, confianza')),
             ('amber', T('Technological', 'Tecnológicos', 'Tecnológicos'), T('AI, cloud, new devices,\nend of support for\nolder systems', 'IA, nuvem, novos dispositivos,\nfim do suporte de\nsistemas antigos', 'IA, nube, nuevos dispositivos,\nfin del soporte de\nsistemas antiguos')),
             ('rose', T('Legal', 'Legais', 'Legales'), T('data protection laws (LGPD,\nGDPR), labour law, contracts,\nsector regulators', 'leis de proteção de dados\n(LGPD, GDPR), leis trabalhistas,\ncontratos, reguladores', 'leyes de protección de datos\n(RGPD, LGPD), derecho laboral,\ncontratos, reguladores')),
             ('slate', T('Environmental', 'Ambientais', 'Ambientales'), T('energy use, e-waste,\nclimate risks to data\ncentres, reporting', 'consumo de energia, lixo\neletrônico, riscos climáticos\naos data centers, relatórios', 'consumo de energía, residuos\nelectrónicos, riesgos climáticos\npara centros de datos, informes'))]
    b = _grid6(b, items, L)
    b += text(W / 2, 404, T('The organization can rarely control these factors, but it must design and run services with them in mind.', 'A organização raramente controla esses fatores, mas precisa desenhar e operar os serviços pensando neles.', 'La organización rara vez controla estos factores, pero debe diseñar y operar los servicios teniéndolos en cuenta.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch04_lifecycle(L):
    title = T('The ITIL product and service lifecycle', 'O ciclo de vida de produtos e serviços do ITIL', 'El ciclo de vida de productos y servicios de ITIL')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    acts = [('violet', T('Discover', 'Descobrir', 'Descubrir'), T('needs, opportunities,\nroadmap', 'necessidades,\noportunidades, roadmap', 'necesidades,\noportunidades, hoja de ruta')),
            ('blue', T('Design', 'Desenhar', 'Diseñar'), T('product, service,\nexperience', 'produto, serviço,\nexperiência', 'producto, servicio,\nexperiencia')),
            ('slate', T('Acquire', 'Adquirir', 'Adquirir'), T('buy, rent, hire,\nallocate resources', 'comprar, alugar,\ncontratar, alocar', 'comprar, alquilar,\ncontratar, asignar')),
            ('amber', T('Build', 'Construir', 'Construir'), T('develop, configure,\nintegrate, test', 'desenvolver,\nconfigurar, integrar, testar', 'desarrollar,\nconfigurar, integrar, probar')),
            ('green', T('Transition', 'Transição', 'Transición'), T('move into live use\nsafely', 'levar ao uso real\ncom segurança', 'pasar al uso real\ncon seguridad')),
            ('blue', T('Operate', 'Operar', 'Operar'), T('keep the technology\nrunning', 'manter a tecnologia\nfuncionando', 'mantener la tecnología\nfuncionando')),
            ('violet', T('Deliver', 'Entregar', 'Entregar'), T('make the service\navailable to users', 'disponibilizar o\nserviço aos usuários', 'poner el servicio\na disposición de usuarios')),
            ('rose', T('Support', 'Suportar', 'Soporte'), T('help users,\nfix issues', 'ajudar os usuários,\nresolver problemas', 'ayudar a los usuarios,\nresolver problemas'))]
    for i, (col, n, d) in enumerate(acts):
        r, c = divmod(i, 4)
        x = 30 + c * 220; y = 56 + r * 150
        b += box(x, y, 200, 126, col, 12) + text(x + 100, y + 36, n[L], 15, 800, C[col][1]) + text(x + 100, y + 72, d[L], 11, 700, INK)
        if c < 3:
            b += arrow(x + 200, y + 63, x + 220, y + 63)
    b += box(30, 362, 860, 72, 'green', 12) + text(W / 2, 390, T('Not a fixed sequence: activities repeat and overlap. A small fix may go straight from support to build', 'Não é uma sequência fixa: as atividades se repetem e se sobrepõem. Uma correção pequena pode ir direto de suportar para construir', 'No es una secuencia fija: las actividades se repiten y se solapan. Una corrección pequeña puede ir directa de soporte a construir')[L], 11, 700, INK)
    b += text(W / 2, 412, T('and transition; feedback from operate and support feeds discover. Practices supply the capabilities.', 'e transição; o feedback de operar e suportar alimenta descobrir. As práticas fornecem as capacidades.', 'y transición; lo aprendido en operar y soporte alimenta descubrir. Las prácticas aportan las capacidades.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch04_compare(L):
    title = T('From the ITIL 4 value chain to the Version 5 lifecycle', 'Da cadeia de valor do ITIL 4 ao ciclo de vida da Version 5', 'De la cadena de valor de ITIL 4 al ciclo de vida de Version 5')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('Plan  →  Discover (and governance)', 'Planejar  →  Descobrir (e governança)', 'Planificar  →  Descubrir (y gobierno)'), T('direction and roadmaps now start from consumer needs and opportunities', 'direção e roadmaps agora partem das necessidades dos consumidores e das oportunidades', 'la dirección y las hojas de ruta parten ahora de las necesidades y las oportunidades')),
            ('blue', T('Engage  →  across all activities', 'Engajar  →  em todas as atividades', 'Implicar  →  en todas las actividades'), T('working with stakeholders is part of every activity and of the service relationship model', 'trabalhar com as partes interessadas faz parte de toda atividade e do modelo de relação de serviço', 'trabajar con las partes interesadas forma parte de cada actividad y del modelo de relación de servicio')),
            ('violet', T('Design and transition  →  Design + Transition', 'Desenho e transição  →  Desenhar + Transição', 'Diseño y transición  →  Diseñar + Transición'), T('one combined activity split into two separate ones', 'uma atividade combinada dividida em duas separadas', 'una actividad combinada dividida en dos separadas')),
            ('amber', T('Obtain/build  →  Acquire + Build', 'Obter/construir  →  Adquirir + Construir', 'Obtener/construir  →  Adquirir + Construir'), T('getting resources and building solutions are now distinct', 'obter recursos e construir soluções agora são distintos', 'obtener recursos y construir soluciones son ahora distintos')),
            ('green', T('Deliver and support  →  Operate + Deliver + Support', 'Entregar e suportar  →  Operar + Entregar + Suportar', 'Entregar y soporte  →  Operar + Entregar + Soporte'), T('running technology, providing the service and helping users are separated', 'operar a tecnologia, fornecer o serviço e ajudar os usuários ficam separados', 'operar la tecnología, prestar el servicio y ayudar a los usuarios se separan')),
            ('rose', T('Improve  →  continual improvement component', 'Melhorar  →  componente de melhoria contínua', 'Mejorar  →  componente de mejora continua'), T('improvement runs through the whole value system, not one activity', 'a melhoria atravessa todo o sistema de valor, não uma atividade só', 'la mejora atraviesa todo el sistema de valor, no una sola actividad'))]
    b = _rows6(b, rows, L)
    return svg(W, H, b, title)


def v6_ch04_stream(L):
    title = T('A value stream: "new employee ready on day one"', 'Um fluxo de valor: "novo funcionário pronto no primeiro dia"', 'Un flujo de valor: "nuevo empleado listo el primer día"')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('violet', T('HR confirms hire', 'RH confirma', 'RR. HH. confirma'), T('work 10 min\nwait 2 days', 'trabalho 10 min\nespera 2 dias', 'trabajo 10 min\nespera 2 días')),
             ('blue', T('Request created', 'Pedido criado', 'Petición creada'), T('work 15 min\nwait 1 day', 'trabalho 15 min\nespera 1 dia', 'trabajo 15 min\nespera 1 día')),
             ('slate', T('Laptop assigned', 'Notebook alocado', 'Portátil asignado'), T('work 20 min\nwait 3 days', 'trabalho 20 min\nespera 3 dias', 'trabajo 20 min\nespera 3 días')),
             ('amber', T('Accounts and apps', 'Contas e apps', 'Cuentas y apps'), T('work 40 min\nwait 1 day', 'trabalho 40 min\nespera 1 dia', 'trabajo 40 min\nespera 1 día')),
             ('green', T('Handover and training', 'Entrega e treino', 'Entrega y formación'), T('work 30 min\nwait 0', 'trabalho 30 min\nespera 0', 'trabajo 30 min\nespera 0'))]
    b = _flow6(b, steps, L, h=170, ty=96, dy=150)
    b += box(30, 252, 860, 150, 'rose', 12) + text(W / 2, 280, T('Flow efficiency = work time / total time', 'Eficiência de fluxo = tempo de trabalho / tempo total', 'Eficiencia de flujo = tiempo de trabajo / tiempo total')[L], 13, 800, C['rose'][1])
    b += text(W / 2, 314, T('about 2 hours of work spread over 7 days of waiting: less than 2% of the time adds value.\nThe lifecycle activities involved: deliver (the request), acquire (the laptop), support (training).\nShortening the waits, not working faster, is where the improvement is.', 'cerca de 2 horas de trabalho espalhadas por 7 dias de espera: menos de 2% do tempo agrega valor.\nAtividades do ciclo de vida envolvidas: entregar (o pedido), adquirir (o notebook), suportar (treino).\nEncurtar as esperas, e não trabalhar mais rápido, é onde está a melhoria.', 'unas 2 horas de trabajo repartidas en 7 días de espera: menos del 2 % del tiempo aporta valor.\nActividades del ciclo de vida implicadas: entregar (la petición), adquirir (el portátil), soporte (formación).\nAcortar las esperas, no trabajar más rápido, es donde está la mejora.')[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v6-ch04-dims': v6_ch04_dims, 'v6-ch04-pestle': v6_ch04_pestle, 'v6-ch04-lifecycle': v6_ch04_lifecycle, 'v6-ch04-compare': v6_ch04_compare, 'v6-ch04-stream': v6_ch04_stream})


# ---------------------------------------------------------------- Chapter 5: AI and automation
def v6_ch05_spectrum(L):
    title = T('From simple automation to AI agents', 'Da automação simples aos agentes de IA', 'De la automatización simple a los agentes de IA')[L]
    W, H = 920, 350; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Scripts and rules', 'Scripts e regras', 'Scripts y reglas'), T('"if the disk is 90%\nfull, clean temp files"\npredictable, testable', '"se o disco estiver 90%\ncheio, limpe os temporários"\nprevisível, testável', '"si el disco está al 90 %,\nlimpia los temporales"\npredecible, comprobable')),
             ('blue', T('Workflow and orchestration', 'Fluxos e orquestração', 'Flujos y orquestación'), T('approvals, routing,\naccount creation across\nseveral systems', 'aprovações, roteamento,\ncriação de contas em\nvários sistemas', 'aprobaciones, enrutado,\ncreación de cuentas en\nvarios sistemas')),
             ('violet', T('Machine learning', 'Aprendizado de máquina', 'Aprendizaje automático'), T('learns patterns from data:\npredicts category, spots\nunusual behaviour', 'aprende padrões dos dados:\nprevê categoria, percebe\ncomportamento incomum', 'aprende patrones de datos:\npredice la categoría,\ndetecta lo inusual')),
             ('amber', T('Generative AI', 'IA generativa', 'IA generativa'), T('writes and summarizes:\ndrafts answers, articles,\nupdates; can be wrong', 'escreve e resume:\nrascunhos de respostas,\nartigos; pode errar', 'escribe y resume:\nborradores de respuestas,\nartículos; puede equivocarse')),
             ('rose', T('AI agents', 'Agentes de IA', 'Agentes de IA'), T('plan and take actions\nwith tools, within\nlimits set by people', 'planejam e executam ações\ncom ferramentas, dentro\nde limites definidos', 'planifican y ejecutan\nacciones con herramientas,\ndentro de límites fijados'))]
    b = _flow6(b, steps, L, h=160)
    b += box(30, 238, 860, 90, 'green', 12) + text(W / 2, 266, T('Moving right: more flexible and powerful, but less predictable', 'Indo para a direita: mais flexível e poderoso, mas menos previsível', 'Hacia la derecha: más flexible y potente, pero menos predecible')[L], 13, 800, C['green'][1])
    b += text(W / 2, 296, T('so the need for good data, testing, monitoring and human oversight grows too.', 'por isso cresce também a necessidade de bons dados, testes, monitoramento e supervisão humana.', 'por eso crece también la necesidad de buenos datos, pruebas, supervisión técnica y control humano.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch05_six(L):
    title = T('The ITIL AI capability model: six capabilities', 'O modelo de capacidades de IA do ITIL: seis capacidades', 'El modelo de capacidades de IA de ITIL: seis capacidades')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('amber', T('Creation', 'Criação', 'Creación'), T('produces new content:\ndraft replies, ticket\nsummaries, knowledge articles', 'produz conteúdo novo:\nrascunhos de respostas,\nresumos, artigos', 'produce contenido nuevo:\nborradores de respuestas,\nresúmenes, artículos')),
             ('blue', T('Curation', 'Curadoria', 'Curación'), T('selects, groups and filters:\ncorrelating alerts, finding\nduplicates and similar tickets', 'seleciona, agrupa e filtra:\ncorrelaciona alertas, acha\nduplicados e chamados parecidos', 'selecciona, agrupa y filtra:\ncorrelaciona alertas, encuentra\nduplicados y tickets parecidos')),
             ('green', T('Clarification', 'Clarificação', 'Clarificación'), T('explains and simplifies:\ntechnical logs into plain\nupdates for managers', 'explica e simplifica:\nlogs técnicos em textos\nsimples para gestores', 'explica y simplifica:\nregistros técnicos en textos\nsencillos para directivos')),
             ('violet', T('Cognition', 'Cognição', 'Cognición'), T('analyses, predicts, recommends:\npriority, likely cause,\ncapacity forecasts', 'analisa, prevê, recomenda:\nprioridade, causa provável,\nprevisão de capacidade', 'analiza, predice, recomienda:\nprioridad, causa probable,\nprevisión de capacidad')),
             ('rose', T('Communication', 'Comunicação', 'Comunicación'), T('interacts with people:\nvirtual agents, status\nmessages, translation', 'interage com pessoas:\nagentes virtuais, mensagens\nde status, tradução', 'interactúa con personas:\nagentes virtuales, mensajes\nde estado, traducción')),
             ('slate', T('Coordination', 'Coordenação', 'Coordinación'), T('orchestrates work:\nassigning tickets, triggering\nrunbooks, agents acting', 'orquestra o trabalho:\natribui chamados, dispara\nrunbooks, agentes agindo', 'orquesta el trabajo:\nasigna tickets, lanza\nrunbooks, agentes que actúan'))]
    b = _grid6(b, items, L)
    b += text(W / 2, 404, T('Each capability brings different risks, so each needs its own level of testing and human oversight.', 'Cada capacidade traz riscos diferentes, então cada uma precisa do seu próprio nível de teste e supervisão humana.', 'Cada capacidad trae riesgos distintos, así que cada una necesita su propio nivel de pruebas y control humano.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch05_life(L):
    title = T('AI across the product and service lifecycle', 'IA ao longo do ciclo de vida de produtos e serviços', 'La IA a lo largo del ciclo de vida de productos y servicios')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    acts = [('violet', T('Discover', 'Descobrir', 'Descubrir'), T('find themes in\nfeedback and tickets', 'achar temas em\nfeedback e chamados', 'hallar temas en\nopiniones y tickets')),
            ('blue', T('Design', 'Desenhar', 'Diseñar'), T('draft journeys,\nrequirements, tests', 'rascunhar jornadas,\nrequisitos, testes', 'borradores de recorridos,\nrequisitos, pruebas')),
            ('slate', T('Acquire', 'Adquirir', 'Adquirir'), T('compare offers,\nreview contracts', 'comparar propostas,\nrevisar contratos', 'comparar ofertas,\nrevisar contratos')),
            ('amber', T('Build', 'Construir', 'Construir'), T('code assistants,\ntest generation', 'assistentes de código,\ngerar testes', 'asistentes de código,\ngenerar pruebas')),
            ('green', T('Transition', 'Transição', 'Transición'), T('assess change risk,\nwrite release notes', 'avaliar risco de mudança,\nescrever notas', 'evaluar riesgo de cambios,\nnotas de versión')),
            ('blue', T('Operate', 'Operar', 'Operar'), T('correlate alerts,\npredict failures', 'correlacionar alertas,\nprever falhas', 'correlacionar alertas,\npredecir fallos')),
            ('violet', T('Deliver', 'Entregar', 'Entregar'), T('fulfil standard\nrequests automatically', 'atender pedidos padrão\nautomaticamente', 'atender peticiones\nestándar solas')),
            ('rose', T('Support', 'Suportar', 'Soporte'), T('virtual agents,\nsummaries, suggestions', 'agentes virtuais,\nresumos, sugestões', 'agentes virtuales,\nresúmenes, sugerencias'))]
    for i, (col, n, d) in enumerate(acts):
        r, c = divmod(i, 4)
        x = 30 + c * 220; y = 56 + r * 150
        b += box(x, y, 200, 130, col, 12) + text(x + 100, y + 36, n[L], 15, 800, C[col][1]) + text(x + 100, y + 76, d[L], 11, 700, INK)
    b += text(W / 2, 362, T('In every activity, AI supports people; accountability for the outcome stays with people.', 'Em toda atividade, a IA apoia as pessoas; a responsabilidade pelo resultado continua com as pessoas.', 'En cada actividad, la IA apoya a las personas; la responsabilidad del resultado sigue siendo de las personas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch05_oversight(L):
    title = T('Levels of human oversight', 'Níveis de supervisão humana', 'Niveles de control humano')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('1  Human does, AI assists', '1  A pessoa faz, a IA ajuda', '1  La persona hace, la IA ayuda'), T('AI finds similar tickets or drafts text; the agent decides what to use', 'a IA acha chamados parecidos ou rascunha textos; o atendente decide o que usar', 'la IA encuentra tickets parecidos o redacta borradores; el agente decide qué usar')),
            ('blue', T('2  AI suggests, human approves', '2  A IA sugere, a pessoa aprova', '2  La IA sugiere, la persona aprueba'), T('AI proposes category and priority; nothing happens until a person accepts', 'a IA propõe categoria e prioridade; nada acontece até uma pessoa aceitar', 'la IA propone categoría y prioridad; no pasa nada hasta que una persona acepta')),
            ('amber', T('3  AI acts, human reviews', '3  A IA age, a pessoa revisa', '3  La IA actúa, la persona revisa'), T('AI resets passwords or routes tickets; people check samples and can reverse', 'a IA redefine senhas ou encaminha chamados; pessoas conferem amostras e podem reverter', 'la IA restablece contraseñas o enruta tickets; las personas revisan muestras y pueden deshacer')),
            ('rose', T('4  AI acts within limits', '4  A IA age dentro de limites', '4  La IA actúa dentro de límites'), T('AI restarts a failed service at night under strict rules, logs everything, escalates outside them', 'a IA reinicia um serviço à noite sob regras estritas, registra tudo e escala fora delas', 'la IA reinicia un servicio de noche con reglas estrictas, lo registra todo y escala fuera de ellas')),
            ('slate', T('Choose by impact and reversibility', 'Escolha pelo impacto e reversibilidade', 'Elija según impacto y reversibilidad'), T('the higher the harm and the harder to undo, the closer a person must be to the decision', 'quanto maior o dano e mais difícil desfazer, mais perto da decisão uma pessoa precisa estar', 'cuanto mayor el daño y más difícil de deshacer, más cerca de la decisión debe estar una persona'))]
    b = _rows6(b, rows, L)
    return svg(W, H, b, title)


def v6_ch05_risks(L):
    title = T('AI risks and controls in service management', 'Riscos e controles da IA na gestão de serviços', 'Riesgos y controles de la IA en la gestión de servicios')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('rose', T('Wrong answers', 'Respostas erradas', 'Respuestas erróneas'), T('confident but false output\ncontrol: grounding in curated\nknowledge, testing, feedback', 'saída confiante, mas falsa\ncontrole: base em conhecimento\ncurado, testes, feedback', 'salida segura pero falsa\ncontrol: base en conocimiento\ncurado, pruebas, opiniones')),
             ('violet', T('Data leakage', 'Vazamento de dados', 'Fuga de datos'), T('personal or secret data sent\nto a tool; control: approved\ntools, data rules, masking', 'dados pessoais ou secretos\nenviados a uma ferramenta;\ncontrole: ferramentas aprovadas', 'datos personales o secretos\nenviados a una herramienta;\ncontrol: herramientas aprobadas')),
             ('amber', T('Bias and unfairness', 'Viés e injustiça', 'Sesgo e injusticia'), T('some users served worse\ncontrol: diverse test data,\nmonitoring by group', 'alguns usuários mais mal\natendidos; controle: dados de\nteste diversos, monitorar grupos', 'algunos usuarios peor atendidos\ncontrol: datos de prueba\ndiversos, seguimiento por grupo')),
             ('blue', T('Manipulation', 'Manipulação', 'Manipulación'), T('prompt injection and misuse\ncontrol: limited permissions,\ninput checks, logging', 'injeção de prompt e mau uso\ncontrole: permissões limitadas,\nchecagem de entradas, logs', 'inyección de prompts y mal uso\ncontrol: permisos limitados,\ncomprobar entradas, registros')),
             ('slate', T('Over-reliance', 'Dependência excessiva', 'Dependencia excesiva'), T('people stop checking and\nlose skills; control: review\nsamples, keep skills in use', 'as pessoas param de conferir\ne perdem habilidade; controle:\nrevisar amostras, praticar', 'la gente deja de comprobar\ny pierde destreza; control:\nrevisar muestras, practicar')),
             ('green', T('Cost and energy', 'Custo e energia', 'Coste y energía'), T('usage-based bills and power\nuse grow fast; control: limits,\nright-sized models, measuring', 'faturas por uso e energia\ncrescem rápido; controle:\nlimites, modelos adequados', 'facturas por uso y energía\ncrecen rápido; control:\nlímites, modelos adecuados'))]
    b = _grid6(b, items, L)
    b += text(W / 2, 404, T('Keep a register of AI use cases with an owner, risk level, oversight level and measures for each.', 'Mantenha um registro de casos de uso de IA com dono, nível de risco, nível de supervisão e medidas para cada um.', 'Mantenga un registro de casos de uso de IA con responsable, nivel de riesgo, nivel de control y medidas para cada uno.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch05-spectrum': v6_ch05_spectrum, 'v6-ch05-six': v6_ch05_six, 'v6-ch05-life': v6_ch05_life, 'v6-ch05-oversight': v6_ch05_oversight, 'v6-ch05-risks': v6_ch05_risks})


# ---------------------------------------------------------------- Chapter 6: service desk and service requests
def v6_ch06_desk(L):
    title = T('The service desk: one point of contact, many channels', 'A central de serviços: um ponto de contato, muitos canais', 'La mesa de servicio: un punto de contacto, muchos canales')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    ch = [T('Phone', 'Telefone', 'Teléfono'), T('Chat and messaging', 'Chat e mensagens', 'Chat y mensajería'), T('Portal and self-service', 'Portal e autoatendimento', 'Portal y autoservicio'), T('Email', 'E-mail', 'Correo'), T('Walk-up desk', 'Atendimento presencial', 'Atención presencial'), T('Virtual agent', 'Agente virtual', 'Agente virtual')]
    for i, c in enumerate(ch):
        y = 60 + i * 52
        b += box(30, y, 200, 42, 'slate', 8) + text(130, y + 26, c[L], 11, 800, C['slate'][1])
        b += arrow(230, y + 21, 300, 210)
    b += box(300, 120, 300, 180, 'blue', 14) + text(450, 160, T('Service desk', 'Central de serviços', 'Mesa de servicio')[L], 16, 800, C['blue'][1])
    b += text(450, 200, T('listen, log, classify,\nsolve what it can,\nroute the rest, keep\nusers informed', 'ouvir, registrar, classificar,\nresolver o que puder,\nencaminhar o resto, manter\nos usuários informados', 'escuchar, registrar, clasificar,\nresolver lo que pueda,\nderivar el resto, mantener\ninformados a los usuarios')[L], 11, 700, INK)
    outs = [('green', T('Resolved on first contact', 'Resolvido no primeiro contato', 'Resuelto en el primer contacto')), ('violet', T('Request fulfilled', 'Pedido atendido', 'Petición atendida')), ('amber', T('Escalated with full context', 'Escalado com contexto completo', 'Escalado con todo el contexto')), ('rose', T('Feedback for improvement', 'Feedback para melhoria', 'Información para mejorar'))]
    for i, (col, o) in enumerate(outs):
        y = 80 + i * 70
        b += arrow(600, 210, 650, y + 26) + box(650, y, 240, 52, col, 8) + text(770, y + 31, o[L], 11, 800, C[col][1])
    b += text(W / 2, 392, T('Users should get the same quality whichever channel they choose, without repeating themselves.', 'Os usuários devem ter a mesma qualidade em qualquer canal, sem repetir a história.', 'Los usuarios deben recibir la misma calidad en cualquier canal, sin repetir su historia.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch06_models(L):
    title = T('Ways to organize support', 'Formas de organizar o suporte', 'Formas de organizar el soporte')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    items = [('slate', T('Tiered (escalation)', 'Em níveis (escalonamento)', 'Por niveles (escalado)'), T('tier 1 → tier 2 → tier 3\nclear roles, easy to staff;\nhandoffs add delay and\nlose information', 'nível 1 → nível 2 → nível 3\npapéis claros, fácil de montar;\nrepasses trazem demora e\nperda de informação', 'nivel 1 → nivel 2 → nivel 3\nroles claros, fácil de dotar;\nlos traspasos añaden retraso\ny pierden información')),
             ('green', T('Shift left', 'Shift left', 'Shift left'), T('move solutions closer to\nthe user: knowledge for tier 1,\nself-service and automation\nfor simple needs', 'levar as soluções para perto\ndo usuário: conhecimento no\nnível 1, autoatendimento e\nautomação para o simples', 'acercar las soluciones al\nusuario: conocimiento en el\nnivel 1, autoservicio y\nautomatización para lo simple')),
             ('violet', T('Swarming', 'Swarming', 'Swarming'), T('the right people work on a\nhard ticket together, at once;\nno queue-to-queue passing;\nexperts learn and teach', 'as pessoas certas trabalham\njuntas num chamado difícil;\nsem passar de fila em fila;\nespecialistas aprendem e ensinam', 'las personas adecuadas trabajan\njuntas en un ticket difícil;\nsin pasar de cola en cola;\nlos expertos aprenden y enseñan'))]
    for i, (col, n, d) in enumerate(items):
        x = 30 + i * 296
        b += box(x, 60, 268, 170, col, 12) + text(x + 134, 92, n[L], 14, 800, C[col][1]) + text(x + 134, 140, d[L], 11, 700, INK)
    b += box(30, 246, 860, 64, 'blue', 12) + text(W / 2, 274, T('Most desks mix them: tiers for routine work, shift left for common needs, swarming for hard or major issues.', 'A maioria das centrais combina os três: níveis para a rotina, shift left para o comum, swarming para o difícil.', 'La mayoría de las mesas los combinan: niveles para la rutina, shift left para lo común, swarming para lo difícil.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch06_types(L):
    title = T('Kinds of service request', 'Tipos de requisição de serviço', 'Tipos de solicitud de servicio')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Something to be provided', 'Algo a ser fornecido', 'Algo que proporcionar'), T('a laptop, a headset,\na new phone line,\na software install', 'um notebook, um fone,\numa linha nova,\numa instalação de software', 'un portátil, unos cascos,\nuna línea nueva,\nuna instalación de software')),
             ('violet', T('Access', 'Acesso', 'Acceso'), T('to a shared folder,\nan application, a building,\na distribution list', 'a uma pasta compartilhada,\numa aplicação, um prédio,\numa lista de e-mail', 'a una carpeta compartida,\nuna aplicación, un edificio,\nuna lista de distribución')),
             ('green', T('Information', 'Informação', 'Información'), T('"how do I share my\ncalendar?" "what is the\nVPN address?"', '"como compartilho minha\nagenda?" "qual é o\nendereço da VPN?"', '"¿cómo comparto mi\ncalendario?" "¿cuál es la\ndirección de la VPN?"')),
             ('amber', T('Standard action', 'Ação padrão', 'Acción estándar'), T('password reset, restore a\ndeleted file, move a desk,\nreplace a toner', 'redefinir senha, restaurar\narquivo apagado, mudar de\nmesa, trocar o toner', 'restablecer contraseña,\nrestaurar un archivo, mover\nun puesto, cambiar el tóner')),
             ('rose', T('Feedback', 'Feedback', 'Opiniones'), T('complaints, compliments\nand suggestions, handled\nand answered', 'reclamações, elogios\ne sugestões, tratados\ne respondidos', 'quejas, felicitaciones\ny sugerencias, tratadas\ny respondidas')),
             ('slate', T('Not a request', 'Não é requisição', 'No es una solicitud'), T('"it stopped working" is an\nincident; "add a new server"\nis a change', '"parou de funcionar" é um\nincidente; "acrescentar um\nservidor" é uma mudança', '"ha dejado de funcionar" es un\nincidente; "añadir un\nservidor" es un cambio'))]
    b = _grid6(b, items, L)
    b += text(W / 2, 404, T('Every request type in the catalogue should have a known fulfilment path, a target time and an owner.', 'Todo tipo de pedido no catálogo deve ter um caminho de atendimento conhecido, um prazo e um dono.', 'Todo tipo de petición del catálogo debe tener una vía de atención conocida, un plazo y un responsable.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch06_flow(L):
    title = T('How a service request flows', 'Como uma requisição de serviço flui', 'Cómo fluye una solicitud de servicio')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Submit', 'Enviar', 'Enviar'), T('from the catalogue,\nwith only the fields\nthat are needed', 'pelo catálogo,\nsó com os campos\nnecessários', 'desde el catálogo,\nsolo con los campos\nnecesarios')),
             ('violet', T('Check and approve', 'Conferir e aprovar', 'Comprobar y aprobar'), T('automatic checks;\napproval only where\nit adds control', 'checagens automáticas;\naprovação só onde\nagrega controle', 'comprobaciones automáticas;\naprobación solo donde\naporta control')),
             ('amber', T('Fulfil', 'Atender', 'Atender'), T('follow the request\nmodel; automate\nstandard steps', 'seguir o modelo\ndo pedido; automatizar\nos passos padrão', 'seguir el modelo\nde la petición;\nautomatizar lo estándar')),
             ('green', T('Confirm and close', 'Confirmar e fechar', 'Confirmar y cerrar'), T('user confirms it\nworks; ask for\nquick feedback', 'usuário confirma que\nfunciona; pedir um\nfeedback rápido', 'el usuario confirma que\nfunciona; pedir una\nvaloración rápida'))]
    b = _flow6(b, steps, L)
    b += box(30, 288, 860, 110, 'slate', 12) + text(W / 2, 316, T('Throughout: keep the user informed', 'Durante todo o caminho: manter o usuário informado', 'Durante todo el camino: mantener informado al usuario')[L], 13, 800, C['slate'][1])
    b += text(W / 2, 346, T('tell them what happens next and when; update them if it will be late; never close a request\nthey are still waiting for. Most dissatisfaction comes from silence, not from the time taken.', 'diga o que acontece em seguida e quando; avise se vai atrasar; nunca feche um pedido\nque ele ainda está esperando. A maior parte da insatisfação vem do silêncio, não do tempo.', 'dígale qué pasa después y cuándo; avísele si se va a retrasar; nunca cierre una petición\nque aún está esperando. La mayor parte del descontento viene del silencio, no del tiempo.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch06_metrics(L):
    title = T('Useful service desk measures', 'Medidas úteis para a central de serviços', 'Medidas útiles para la mesa de servicio')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Speed of answer', 'Tempo de atendimento', 'Tiempo de respuesta'), T('how long users wait to\nreach a person, by channel;\nalso the abandon rate', 'quanto tempo os usuários\nesperam por uma pessoa, por\ncanal; e a taxa de abandono', 'cuánto esperan los usuarios\npara hablar con alguien, por\ncanal; y la tasa de abandono')),
             ('green', T('First contact resolution', 'Resolução no primeiro contato', 'Resolución en el primer contacto'), T('share solved in the first\ncontact, without transfers\nor call-backs', 'parcela resolvida no primeiro\ncontato, sem transferências\nnem retornos', 'parte resuelta en el primer\ncontacto, sin transferencias\nni devoluciones de llamada')),
             ('violet', T('Time to fulfil', 'Tempo de atendimento do pedido', 'Tiempo de atención'), T('per request type, against\nthe promised time; watch\nthe slowest, not only the mean', 'por tipo de pedido, contra o\nprazo prometido; olhe os mais\nlentos, não só a média', 'por tipo de petición, frente al\nplazo prometido; mire los más\nlentos, no solo la media')),
             ('amber', T('Backlog and age', 'Fila e idade', 'Pendientes y antigüedad'), T('how much is open and how\nold it is; growing backlog\nmeans demand > capacity', 'quanto está aberto e há\nquanto tempo; fila crescendo\nsignifica demanda > capacidade', 'cuánto está abierto y desde\ncuándo; si crece, la demanda\nsupera a la capacidad')),
             ('rose', T('Satisfaction and effort', 'Satisfação e esforço', 'Satisfacción y esfuerzo'), T('short surveys after contact:\nhow satisfied, and how easy\nit was to get help', 'pesquisas curtas após o contato:\no quão satisfeito, e o quão\nfácil foi conseguir ajuda', 'encuestas breves tras el contacto:\nqué satisfecho está y qué\nfácil fue conseguir ayuda')),
             ('slate', T('Repeat contacts', 'Contatos repetidos', 'Contactos repetidos'), T('users coming back about\nthe same issue: a sign it\nwasn\'t really solved', 'usuários voltando pelo\nmesmo assunto: sinal de que\nnão foi resolvido de verdade', 'usuarios que vuelven por\nel mismo asunto: señal de que\nno se resolvió de verdad'))]
    b = _grid6(b, items, L)
    b += text(W / 2, 404, T('Never manage by one number: short calls can mean good service or rushed agents.', 'Nunca gerencie por um número só: ligações curtas podem ser bom serviço ou atendentes apressados.', 'Nunca gestione por una sola cifra: llamadas cortas pueden ser buen servicio o agentes con prisa.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch06-desk': v6_ch06_desk, 'v6-ch06-models': v6_ch06_models, 'v6-ch06-types': v6_ch06_types, 'v6-ch06-flow': v6_ch06_flow, 'v6-ch06-metrics': v6_ch06_metrics})


# ---------------------------------------------------------------- Chapter 7: incident management
def v6_ch07_flow(L):
    title = T('The life of an incident', 'A vida de um incidente', 'La vida de un incidente')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Detect and log', 'Detectar e registrar', 'Detectar y registrar'), T('user, monitoring\nor staff; one\nrecord', 'usuário, monitora-\nmento ou equipe;\num registro', 'usuario, supervisión\no personal; un\nregistro')),
             ('blue', T('Categorize and prioritize', 'Categorizar e priorizar', 'Categorizar y priorizar'), T('what is affected;\nimpact × urgency', 'o que foi afetado;\nimpacto × urgência', 'qué está afectado;\nimpacto × urgencia')),
             ('violet', T('Diagnose', 'Diagnosticar', 'Diagnosticar'), T('known errors,\nknowledge, logs;\nescalate or swarm', 'erros conhecidos,\nconhecimento, logs;\nescalar ou swarm', 'errores conocidos,\nconocimiento, registros;\nescalar o swarm')),
             ('amber', T('Resolve and recover', 'Resolver e recuperar', 'Resolver y recuperar'), T('fix or workaround;\nservice back to\nnormal', 'correção ou contorno;\nserviço de volta\nao normal', 'corrección o solución\nalternativa; servicio\nnormal de nuevo')),
             ('green', T('Confirm and close', 'Confirmar e fechar', 'Confirmar y cerrar'), T('user confirms;\nrecord cause and\nfix; link problem', 'usuário confirma;\nregistrar causa e\ncorreção; ligar problema', 'el usuario confirma;\nanotar causa y\ncorrección; enlazar problema'))]
    b = _flow6(b, steps, L, h=180)
    b += box(30, 268, 860, 110, 'rose', 12) + text(W / 2, 296, T('At every step: communicate', 'Em todos os passos: comunicar', 'En cada paso: comunicar')[L], 13, 800, C['rose'][1])
    b += text(W / 2, 326, T('tell affected users what is known, what is being done and when the next update comes.\nThe goal is to restore normal service quickly, not to find the root cause: that is problem management.', 'diga aos usuários afetados o que se sabe, o que está sendo feito e quando vem a próxima atualização.\nO objetivo é restaurar o serviço rápido, não achar a causa raiz: isso é gestão de problemas.', 'diga a los usuarios afectados qué se sabe, qué se está haciendo y cuándo llega la próxima actualización.\nEl objetivo es restablecer rápido el servicio, no hallar la causa raíz: eso es la gestión de problemas.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch07_matrix(L):
    title = T('Priority from impact and urgency', 'Prioridade a partir de impacto e urgência', 'Prioridad a partir del impacto y la urgencia')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    imp = [T('High impact\nmany users or a\ncritical service', 'Impacto alto\nmuitos usuários ou\nserviço crítico', 'Impacto alto\nmuchos usuarios o un\nservicio crítico'), T('Medium impact\na team or site', 'Impacto médio\numa equipe ou local', 'Impacto medio\nun equipo o una sede'), T('Low impact\none user', 'Impacto baixo\num usuário', 'Impacto bajo\nun usuario')]
    urg = [T('High urgency\nwork stopped now', 'Urgência alta\ntrabalho parado agora', 'Urgencia alta\ntrabajo parado ya'), T('Medium urgency\nslowed down', 'Urgência média\ntrabalho mais lento', 'Urgencia media\ntrabajo más lento'), T('Low urgency\ncan wait', 'Urgência baixa\npode esperar', 'Urgencia baja\npuede esperar')]
    P = [['1', '2', '3'], ['2', '3', '4'], ['3', '4', '5']]
    cols = {'1': 'rose', '2': 'amber', '3': 'violet', '4': 'blue', '5': 'green'}
    tgt = {'1': T('restore 4 h', 'restaurar 4 h', 'restablecer 4 h'), '2': T('8 h', '8 h', '8 h'), '3': T('1 day', '1 dia', '1 día'), '4': T('3 days', '3 dias', '3 días'), '5': T('5 days', '5 dias', '5 días')}
    for j, u in enumerate(urg):
        b += text(330 + j * 200, 70, u[L], 11, 800, INK)
    for i, im in enumerate(imp):
        y = 110 + i * 90
        b += text(130, y + 30, im[L], 11, 800, INK)
        for j in range(3):
            p = P[i][j]; x = 240 + j * 200
            b += box(x, y, 180, 76, cols[p], 10) + text(x + 90, y + 34, 'P' + p, 20, 800, C[cols[p]][1]) + text(x + 90, y + 58, tgt[p][L], 11, 700, INK)
    b += text(W / 2, 400, T('Example targets only: each organization agrees its own matrix and times with its customers.', 'Prazos só de exemplo: cada organização combina sua matriz e seus prazos com os clientes.', 'Plazos solo de ejemplo: cada organización acuerda su matriz y sus plazos con sus clientes.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch07_escalate(L):
    title = T('Two kinds of escalation', 'Dois tipos de escalonamento', 'Dos tipos de escalado')[L]
    W, H = 920, 360; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 60, 420, 220, 'blue', 12) + text(240, 92, T('Functional escalation', 'Escalonamento funcional', 'Escalado funcional')[L], 15, 800, C['blue'][1])
    b += text(240, 150, T('to people with more\nknowledge or access:\nservice desk → network team\n→ supplier\n\n"who can fix this?"', 'para quem tem mais\nconhecimento ou acesso:\ncentral → equipe de redes\n→ fornecedor\n\n"quem consegue resolver?"', 'hacia quien tiene más\nconocimiento o acceso:\nmesa → equipo de redes\n→ proveedor\n\n"¿quién puede arreglarlo?"')[L], 11, 700, INK)
    b += box(470, 60, 420, 220, 'amber', 12) + text(680, 92, T('Hierarchical escalation', 'Escalonamento hierárquico', 'Escalado jerárquico')[L], 15, 800, C['amber'][1])
    b += text(680, 150, T('to managers with more\nauthority: more people,\nmoney, supplier pressure,\ndecisions on risk\n\n"who can decide this?"', 'para gestores com mais\nautoridade: mais pessoas,\ndinheiro, pressão no fornecedor,\ndecisões sobre risco\n\n"quem pode decidir?"', 'hacia directivos con más\nautoridad: más personas,\ndinero, presión al proveedor,\ndecisiones sobre riesgos\n\n"¿quién puede decidirlo?"')[L], 11, 700, INK)
    b += text(W / 2, 316, T('Agree in advance when each kind happens, for example when half the target time has passed.', 'Combine antes quando cada tipo acontece, por exemplo quando metade do prazo já passou.', 'Acuerde de antemano cuándo ocurre cada tipo, por ejemplo cuando ha pasado la mitad del plazo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch07_roles(L):
    title = T('Roles in a major incident', 'Papéis em um incidente grave', 'Roles en un incidente mayor')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', T('Incident manager (commander)', 'Gerente do incidente (comandante)', 'Responsable del incidente (comandante)'), T('leads, decides, keeps everyone focused; does not do the technical work', 'lidera, decide, mantém todos focados; não faz o trabalho técnico', 'dirige, decide y mantiene a todos centrados; no hace el trabajo técnico')),
            ('blue', T('Technical lead', 'Líder técnico', 'Responsable técnico'), T('coordinates diagnosis and fixes; asks for the specialists needed', 'coordena o diagnóstico e as correções; chama os especialistas necessários', 'coordina el diagnóstico y las correcciones; llama a los especialistas necesarios')),
            ('green', T('Communications lead', 'Líder de comunicação', 'Responsable de comunicación'), T('updates users, managers and the status page on a fixed schedule', 'atualiza usuários, gestores e a página de status em horários fixos', 'actualiza a usuarios, directivos y la página de estado con un ritmo fijo')),
            ('violet', T('Scribe', 'Escriba', 'Escriba'), T('keeps the timeline: what was seen, decided and done, and when', 'mantém a linha do tempo: o que foi visto, decidido e feito, e quando', 'lleva la cronología: qué se vio, se decidió y se hizo, y cuándo')),
            ('amber', T('Specialists and suppliers', 'Especialistas e fornecedores', 'Especialistas y proveedores'), T('join when needed, leave when not; report findings to the technical lead', 'entram quando necessários, saem quando não; relatam ao líder técnico', 'entran cuando hacen falta y salen cuando no; informan al responsable técnico')),
            ('slate', T('Business contact', 'Contato do negócio', 'Contacto de negocio'), T('explains business impact and helps decide trade-offs and workarounds', 'explica o impacto no negócio e ajuda a decidir trocas e contornos', 'explica el impacto en el negocio y ayuda a decidir compromisos y alternativas'))]
    b = _rows6(b, rows, L)
    return svg(W, H, b, title)


def v6_ch07_timeline(L):
    title = T('A major incident timeline', 'A linha do tempo de um incidente grave', 'La cronología de un incidente mayor')[L]
    W, H = 920, 320; b = text(W / 2, 30, title, 19, 700)
    pts = [('slate', '05:12', T('monitoring\nalert', 'alerta do\nmonitoramento', 'alerta de\nsupervisión')),
           ('rose', '05:20', T('declared\nmajor', 'declarado\ngrave', 'declarado\nmayor')),
           ('green', '05:30', T('first status\nupdate', 'primeira\natualização', 'primera\nactualización')),
           ('violet', '06:10', T('workaround:\nmanual check-in', 'contorno:\ncheck-in manual', 'alternativa:\ncheck-in manual')),
           ('amber', '07:05', T('fix deployed', 'correção\nimplantada', 'corrección\nimplementada')),
           ('blue', '07:40', T('confirmed and\nclosed; review\nbooked', 'confirmado e\nfechado; revisão\nagendada', 'confirmado y\ncerrado; revisión\nprogramada'))]
    b += f'<line x1="50" y1="120" x2="870" y2="120" stroke="{LINE}" stroke-width="4"/>'
    for i, (col, t, d) in enumerate(pts):
        x = 90 + i * 148
        b += f'<circle cx="{x}" cy="120" r="11" fill="{C[col][0]}" stroke="{C[col][1]}" stroke-width="3"/>'
        b += text(x, 92, t, 14, 800, C[col][1]) + text(x, 158, d[L], 10, 700, INK)
    b += box(30, 220, 860, 80, 'green', 12) + text(W / 2, 248, T('Measures from the timeline: time to detect, to declare, to first update, to workaround, to restore.', 'Medidas da linha do tempo: tempo para detectar, declarar, primeira atualização, contorno, restaurar.', 'Medidas de la cronología: tiempo hasta detectar, declarar, primera actualización, alternativa, restablecer.')[L], 11, 700, INK)
    b += text(W / 2, 274, T('Updates every 30 minutes, even when the only news is "still working on it".', 'Atualizações a cada 30 minutos, mesmo quando a única novidade é "ainda trabalhando".', 'Actualizaciones cada 30 minutos, aunque la única novedad sea "seguimos trabajando".')[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v6-ch07-flow': v6_ch07_flow, 'v6-ch07-matrix': v6_ch07_matrix, 'v6-ch07-escalate': v6_ch07_escalate, 'v6-ch07-roles': v6_ch07_roles, 'v6-ch07-timeline': v6_ch07_timeline})


# ---------------------------------------------------------------- Chapter 8: problem and knowledge management
def v6_ch08_phases(L):
    title = T('Three phases of problem management', 'Três fases da gestão de problemas', 'Tres fases de la gestión de problemas')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Problem identification', 'Identificação de problemas', 'Identificación de problemas'), T('trends and repeats,\nmajor incident reviews,\nsuppliers, testing,\nrisk and monitoring data', 'tendências e repetições,\nrevisões de incidentes\ngraves, fornecedores,\ntestes, dados de risco', 'tendencias y repeticiones,\nrevisiones de incidentes\nmayores, proveedores,\npruebas, datos de riesgo')),
             ('violet', T('Problem control', 'Controle de problemas', 'Control de problemas'), T('prioritize by risk,\nanalyse causes,\ndocument workarounds\nand known errors', 'priorizar pelo risco,\nanalisar causas,\ndocumentar contornos\ne erros conhecidos', 'priorizar por riesgo,\nanalizar causas,\ndocumentar alternativas\ny errores conocidos')),
             ('green', T('Error control', 'Controle de erros', 'Control de errores'), T('find and propose a\npermanent fix; raise a\nchange; reassess known\nerrors over time', 'achar e propor uma\ncorreção definitiva;\nabrir mudança; reavaliar\nerros conhecidos', 'encontrar y proponer una\ncorrección definitiva;\nabrir un cambio; revisar\nlos errores conocidos'))]
    b = _flow6(b, steps, L, h=190)
    b += box(30, 270, 860, 108, 'amber', 12) + text(W / 2, 298, T('Reactive and proactive', 'Reativa e proativa', 'Reactiva y proactiva')[L], 13, 800, C['amber'][1])
    b += text(W / 2, 328, T('reactive: starts from incidents that already happened;\nproactive: finds weaknesses before they cause incidents (trends, warnings, design reviews, supplier advisories).', 'reativa: parte de incidentes que já aconteceram;\nproativa: encontra fraquezas antes que causem incidentes (tendências, alertas, revisões, avisos de fornecedores).', 'reactiva: parte de incidentes que ya ocurrieron;\nproactiva: encuentra debilidades antes de que causen incidentes (tendencias, avisos, revisiones de diseño, boletines de proveedores).')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch08_fishbone(L):
    title = T('A cause-and-effect (fishbone) diagram', 'Um diagrama de causa e efeito (espinha de peixe)', 'Un diagrama de causa y efecto (espina de pescado)')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    b += f'<line x1="60" y1="220" x2="700" y2="220" stroke="{INK}" stroke-width="4"/>'
    b += box(700, 180, 190, 80, 'rose', 10) + text(795, 212, T('Wi-Fi drops\nevery afternoon', 'Wi-Fi cai\ntoda tarde', 'El wifi cae\ncada tarde')[L], 12, 800, C['rose'][1])
    bones = [(160, T('People', 'Pessoas', 'Personas'), T('more staff after lunch;\nphones on Wi-Fi', 'mais gente após o almoço;\ncelulares no Wi-Fi', 'más gente tras comer;\nmóviles en el wifi'), 'violet', -1),
             (380, T('Technology', 'Tecnologia', 'Tecnología'), T('2.4 GHz band only;\nold access points', 'só banda de 2,4 GHz;\npontos de acesso antigos', 'solo banda de 2,4 GHz;\npuntos de acceso antiguos'), 'blue', -1),
             (600, T('Environment', 'Ambiente', 'Entorno'), T('microwave ovens next\nto the call centre', 'micro-ondas ao lado\nda central', 'microondas junto al\ncentro de llamadas'), 'amber', -1),
             (160, T('Process', 'Processo', 'Proceso'), T('tickets closed after\nrestarting the AP', 'chamados fechados após\nreiniciar o AP', 'tickets cerrados tras\nreiniciar el AP'), 'slate', 1),
             (380, T('Suppliers', 'Fornecedores', 'Proveedores'), T('ISP link checked\nand fine', 'link da operadora\nverificado: ok', 'enlace del operador\ncomprobado: bien'), 'green', 1),
             (600, T('Information', 'Informação', 'Información'), T('no record of the\ndaily pattern', 'nenhum registro do\npadrão diário', 'ningún registro del\npatrón diario'), 'rose', 1)]
    for x, n, d, col, side in bones:
        y = 220 + side * 120
        b += f'<line x1="{x}" y1="{y}" x2="{x + 80}" y2="220" stroke="{C[col][1]}" stroke-width="3"/>'
        ty = y - 36 if side < 0 else y + 4
        b += box(x - 90, ty, 200, 66, col, 8) + text(x + 10, ty + 20, n[L], 12, 800, C[col][1]) + text(x + 10, ty + 40, d[L], 10, 700, INK)
    b += text(W / 2, 446, T('Group possible causes by category, then test each one with data. Brainstormed causes are ideas, not findings.', 'Agrupe as causas possíveis por categoria e teste cada uma com dados. Causas levantadas são ideias, não conclusões.', 'Agrupe las causas posibles por categoría y compruebe cada una con datos. Las causas aportadas son ideas, no conclusiones.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch08_pareto(L):
    title = T('Pareto analysis: a few causes, most incidents', 'Análise de Pareto: poucas causas, a maioria dos incidentes', 'Análisis de Pareto: pocas causas, la mayoría de los incidentes')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    data = [(T('Wi-Fi drops', 'Wi-Fi cai', 'Caídas wifi'), 140), (T('Password', 'Senha', 'Contraseña'), 90), (T('Printer', 'Impressora', 'Impresora'), 60), (T('VPN', 'VPN', 'VPN'), 35), (T('Email', 'E-mail', 'Correo'), 20), (T('Other', 'Outros', 'Otros'), 15)]
    total = sum(v for _, v in data); x0, y0, hmax = 90, 330, 250; bw = 110; cum = 0; pts = []
    b += f'<line x1="{x0}" y1="{y0}" x2="{x0 + 6 * 125}" y2="{y0}" stroke="{INK}" stroke-width="2"/>'
    for i, (n, v) in enumerate(data):
        x = x0 + 10 + i * 125; h = hmax * v / data[0][1]
        b += f'<rect x="{x}" y="{y0 - h}" width="{bw}" height="{h}" fill="{C["blue"][0]}" stroke="{C["blue"][1]}" stroke-width="2"/>'
        b += text(x + bw / 2, y0 - h - 8, str(v), 11, 800, INK) + text(x + bw / 2, y0 + 20, n[L], 11, 700, INK)
        cum += v; pts.append((x + bw / 2, y0 - hmax * cum / total))
    y80 = y0 - hmax * 0.8
    b += f'<line x1="{x0}" y1="{y80}" x2="{x0 + 750}" y2="{y80}" stroke="{C["rose"][1]}" stroke-width="1.5" stroke-dasharray="6 5"/>' + text(x0 + 760, y80 + 4, '80%', 11, 800, C['rose'][1], anchor='start') + text(x0 + 760, y0 - hmax + 4, '100%', 11, 800, C['rose'][1], anchor='start')
    b += '<polyline fill="none" stroke="' + C['rose'][1] + '" stroke-width="3" points="' + ' '.join(f'{px},{py}' for px, py in pts) + '"/>'
    for px, py in pts:
        b += f'<circle cx="{px}" cy="{py}" r="5" fill="{C["rose"][1]}"/>'
    b += text(W / 2, 376, T('Bars: incidents per category. Line: cumulative share. The first three categories cause 80% of incidents.', 'Barras: incidentes por categoria. Linha: participação acumulada. As três primeiras categorias causam 80% dos incidentes.', 'Barras: incidentes por categoría. Línea: porcentaje acumulado. Las tres primeras categorías causan el 80 % de los incidentes.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch08_dikw(L):
    title = T('From data to wisdom', 'Dos dados à sabedoria', 'De los datos a la sabiduría')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('Data', 'Dados', 'Datos'), T('facts without context: "AP-07, 14:32, 0 clients"', 'fatos sem contexto: "AP-07, 14:32, 0 clientes"', 'hechos sin contexto: "AP-07, 14:32, 0 clientes"')),
            ('blue', T('Information', 'Informação', 'Información'), T('data with context: "the call centre access point loses all clients every afternoon"', 'dados com contexto: "o ponto de acesso da central perde todos os clientes toda tarde"', 'datos con contexto: "el punto de acceso del centro de llamadas pierde todos los clientes cada tarde"')),
            ('violet', T('Knowledge', 'Conhecimento', 'Conocimiento'), T('understanding and experience: "microwaves interfere with 2.4 GHz; move users to 5 GHz"', 'entendimento e experiência: "micro-ondas interferem em 2,4 GHz; passe os usuários para 5 GHz"', 'comprensión y experiencia: "los microondas interfieren en 2,4 GHz; pase a los usuarios a 5 GHz"')),
            ('green', T('Wisdom', 'Sabedoria', 'Sabiduría'), T('judgement to decide well: "plan Wi-Fi with the building layout before every office move"', 'julgamento para decidir bem: "planejar o Wi-Fi com a planta antes de toda mudança de escritório"', 'criterio para decidir bien: "planificar el wifi con el plano antes de cada traslado de oficina"'))]
    for i, (col, n, d) in enumerate(rows):
        y = 56 + i * 76; ind = (3 - i) * 30
        b += box(30 + ind, y, 860 - 2 * ind, 66, col, 10) + text(W / 2, y + 26, n[L], 13, 800, C[col][1]) + text(W / 2, y + 48, d[L], 10, 700, INK)
    b += text(W / 2, 366, T('Knowledge management helps information become knowledge that people can find and use when they need it.', 'A gestão do conhecimento ajuda a informação a virar conhecimento que as pessoas encontram e usam quando precisam.', 'La gestión del conocimiento ayuda a que la información se convierta en conocimiento que se encuentra y usa cuando hace falta.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch08_kcs(L):
    title = T('Knowledge in the flow of work', 'Conhecimento no fluxo de trabalho', 'El conocimiento en el flujo de trabajo')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Search first', 'Buscar primeiro', 'Buscar primero'), T('look for an article\nusing the user\'s words', 'procurar um artigo\ncom as palavras do usuário', 'buscar un artículo\ncon las palabras del usuario')),
             ('green', T('Reuse', 'Reutilizar', 'Reutilizar'), T('if found, use it and\nlink it to the ticket', 'se achar, usar e\nligar ao chamado', 'si existe, usarlo y\nenlazarlo al ticket')),
             ('amber', T('Improve', 'Melhorar', 'Mejorar'), T('if it is wrong or\nunclear, fix it now', 'se estiver errado ou\nconfuso, corrigir já', 'si está mal o es\nconfuso, corregirlo ya')),
             ('violet', T('Capture', 'Registrar', 'Capturar'), T('if missing, write a\nshort new article', 'se faltar, escrever\num artigo curto', 'si falta, escribir\nun artículo breve'))]
    b = _flow6(b, steps, L, h=170)
    b += box(30, 250, 860, 128, 'slate', 12) + text(W / 2, 278, T('Good articles', 'Bons artigos', 'Buenos artículos')[L], 13, 800, C['slate'][1])
    b += text(W / 2, 308, T('one issue per article; the symptom in the user\'s words as the title; environment; steps that work;\nan owner and a review date; "was this helpful?" feedback. Usage, not volume, shows value.\nThis way of working is often called knowledge-centred service (KCS).', 'um assunto por artigo; o sintoma nas palavras do usuário como título; ambiente; passos que funcionam;\num dono e uma data de revisão; feedback de "isto ajudou?". O uso, não o volume, mostra o valor.\nEssa forma de trabalhar costuma ser chamada de serviço centrado no conhecimento (KCS).', 'un asunto por artículo; el síntoma con las palabras del usuario como título; entorno; pasos que funcionan;\nun responsable y una fecha de revisión; opinión de "¿le ha servido?". El uso, no el volumen, muestra el valor.\nEsta forma de trabajar suele llamarse servicio centrado en el conocimiento (KCS).')[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v6-ch08-phases': v6_ch08_phases, 'v6-ch08-fishbone': v6_ch08_fishbone, 'v6-ch08-pareto': v6_ch08_pareto, 'v6-ch08-dikw': v6_ch08_dikw, 'v6-ch08-kcs': v6_ch08_kcs})


# ---------------------------------------------------------------- Chapter 9: change, release, deployment
def v6_ch09_types(L):
    title = T('Three types of change', 'Três tipos de mudança', 'Tres tipos de cambio')[L]
    W, H = 920, 340; b = text(W / 2, 30, title, 19, 700)
    items = [('green', T('Standard', 'Padrão', 'Estándar'), T('low risk, well understood,\nfully documented;\npre-authorized: no\nfurther approval each time\n\nadd a user to a group,\nmonthly patch to test PCs', 'baixo risco, bem conhecida,\ntoda documentada;\npré-autorizada: sem nova\naprovação a cada vez\n\nincluir usuário num grupo,\npatch mensal em PCs de teste', 'bajo riesgo, bien conocido,\ntotalmente documentado;\nautorizado de antemano: sin\nnueva aprobación cada vez\n\nañadir un usuario a un grupo,\nparche mensual en PC de prueba')),
             ('blue', T('Normal', 'Normal', 'Normal'), T('assessed and authorized\nbefore it happens, by an\nauthority that matches\nits risk\n\nnew database version,\nfirewall rule change', 'avaliada e autorizada\nantes de acontecer, por uma\nautoridade proporcional\nao risco\n\nnova versão de banco,\nmudança de regra de firewall', 'evaluado y autorizado\nantes de ocurrir, por una\nautoridad acorde con\nsu riesgo\n\nnueva versión de base de datos,\ncambio de regla de cortafuegos')),
             ('rose', T('Emergency', 'Emergencial', 'De emergencia'), T('must happen as soon as\npossible (an incident or\nsecurity threat); fast,\nlighter process, but still\nrecorded and reviewed\n\npatch an exploited flaw', 'precisa acontecer o quanto\nantes (incidente ou ameaça\nde segurança); processo\nrápido e leve, mas registrado\ne revisado\n\ncorrigir falha explorada', 'debe ocurrir cuanto antes\n(un incidente o una amenaza\nde seguridad); proceso rápido\ny ligero, pero registrado\ny revisado\n\nparchear un fallo explotado'))]
    for i, (col, n, d) in enumerate(items):
        x = 30 + i * 296
        b += box(x, 60, 268, 230, col, 12) + text(x + 134, 92, n[L], 16, 800, C[col][1]) + text(x + 134, 140, d[L], 11, 700, INK)
    b += text(W / 2, 318, T('A healthy mix has many standard changes and few emergencies.', 'Uma combinação saudável tem muitas mudanças padrão e poucas emergenciais.', 'Una mezcla sana tiene muchos cambios estándar y pocas emergencias.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch09_authority(L):
    title = T('Matching change authority to risk', 'Autoridade de mudança proporcional ao risco', 'Autoridad de cambio acorde con el riesgo')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('Standard change', 'Mudança padrão', 'Cambio estándar'), T('pre-authorized model: the team just does it and records it', 'modelo pré-autorizado: a equipe faz e registra', 'modelo autorizado de antemano: el equipo lo hace y lo registra')),
            ('blue', T('Low risk', 'Risco baixo', 'Riesgo bajo'), T('peer review or automated checks in the pipeline', 'revisão por um colega ou verificações automáticas no pipeline', 'revisión por un compañero o comprobaciones automáticas en el pipeline')),
            ('amber', T('Medium risk', 'Risco médio', 'Riesgo medio'), T('team lead or service owner approves', 'o líder da equipe ou o dono do serviço aprova', 'aprueba el jefe del equipo o el responsable del servicio')),
            ('rose', T('High risk', 'Risco alto', 'Riesgo alto'), T('review by the people affected (a change board, if one exists), business sign-off', 'revisão pelas pessoas afetadas (um comitê, se existir), aceite do negócio', 'revisión por los afectados (un comité, si existe), aprobación del negocio')),
            ('slate', T('Emergency', 'Emergencial', 'Emergencia'), T('a small, named group decides fast; full record and review afterwards', 'um grupo pequeno e nomeado decide rápido; registro e revisão depois', 'un grupo pequeño y nombrado decide rápido; registro y revisión después'))]
    b = _rows6(b, rows, L)
    b += text(W / 2, 376, T('Decide as close to the work as is safe. Most changes should never need a meeting.', 'Decida o mais perto do trabalho que for seguro. A maioria das mudanças nunca deveria precisar de reunião.', 'Decida lo más cerca del trabajo que sea seguro. La mayoría de los cambios nunca deberían necesitar una reunión.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch09_schedule(L):
    title = T('The change schedule', 'O calendário de mudanças', 'El calendario de cambios')[L]
    W, H = 920, 346; b = text(W / 2, 30, title, 19, 700)
    days = [T('Mon', 'Seg', 'Lun'), T('Tue', 'Ter', 'Mar'), T('Wed', 'Qua', 'Mié'), T('Thu', 'Qui', 'Jue'), T('Fri', 'Sex', 'Vie'), T('Sat', 'Sáb', 'Sáb'), T('Sun', 'Dom', 'Dom')]
    for i, d in enumerate(days):
        x = 60 + i * 120
        b += text(x + 55, 70, d[L], 12, 800, INK)
        b += f'<rect x="{x}" y="82" width="110" height="190" fill="#fff" stroke="{LINE}" stroke-width="2" rx="6"/>'
    ev = [(0, 0, 'blue', T('DB patch\n22:00', 'patch BD\n22h', 'parche BD\n22:00')), (1, 1, 'green', T('std: user\ngroups', 'padrão:\ngrupos', 'estándar:\ngrupos')), (2, 0, 'amber', T('firewall\nrule', 'regra de\nfirewall', 'regla de\ncortafuegos')), (2, 1, 'amber', T('firewall\nclash!', 'conflito de\nfirewall!', '¡choque de\ncortafuegos!')), (5, 0, 'violet', T('app\nrelease', 'liberação\ndo app', 'versión\nde la app'))]
    for d, slot, col, t in ev:
        x = 64 + d * 120; y = 92 + slot * 60
        b += box(x, y, 102, 50, col, 6) + text(x + 51, y + 20, t[L], 10, 800, C[col][1])
    b += f'<rect x="{60 + 4 * 120}" y="82" width="110" height="190" fill="{C["rose"][0]}" opacity="0.6" stroke="{C["rose"][1]}" stroke-width="2" rx="6"/>' + text(60 + 4 * 120 + 55, 180, T('FREEZE\nmonth-end\nbilling', 'CONGELA-\nMENTO\nfechamento', 'CONGELA-\nCIÓN\ncierre de mes')[L], 11, 800, C['rose'][1])
    b += text(W / 2, 306, T('One shared calendar shows planned changes, clashes on the same service, and freeze periods.', 'Um calendário compartilhado mostra as mudanças planejadas, os conflitos no mesmo serviço e os períodos de congelamento.', 'Un calendario compartido muestra los cambios previstos, los choques en el mismo servicio y los periodos de congelación.')[L], 11, 700, MUTED)
    b += text(W / 2, 330, T('Users and the service desk should see it too, so they know what might cause trouble.', 'Usuários e a central de serviços também devem vê-lo, para saber o que pode causar problema.', 'Los usuarios y la mesa de servicio también deben verlo, para saber qué podría causar problemas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch09_relvsdep(L):
    title = T('Deployment and release are different', 'Implantação e liberação são diferentes', 'Implementación y publicación son distintas')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    steps = [('amber', T('Build and test', 'Construir e testar', 'Construir y probar'), T('code, configuration,\ndocumentation,\ntraining', 'código, configuração,\ndocumentação,\ntreinamento', 'código, configuración,\ndocumentación,\nformación')),
             ('blue', T('Deploy', 'Implantar', 'Implementar'), T('move components to\nthe live environment\n(may be hidden)', 'mover componentes ao\nambiente de produção\n(pode ficar oculto)', 'mover componentes al\nentorno de producción\n(puede estar oculto)')),
             ('violet', T('Release', 'Liberar', 'Publicar'), T('make the new feature\navailable to users,\nall or some', 'disponibilizar a nova\nfunção aos usuários,\ntodos ou alguns', 'poner la nueva función\na disposición de todos\no algunos usuarios')),
             ('green', T('Early life support', 'Suporte inicial', 'Soporte inicial'), T('watch closely, extra\nhelp, quick fixes,\nthen normal support', 'acompanhar de perto,\najuda extra, correções\nrápidas, depois o normal', 'vigilancia estrecha,\nayuda extra, correcciones\nrápidas, luego lo normal'))]
    b = _flow6(b, steps, L, h=170)
    b += box(30, 250, 860, 108, 'slate', 12) + text(W / 2, 278, T('Why separate them?', 'Por que separar?', '¿Por qué separarlas?')[L], 13, 800, C['slate'][1])
    b += text(W / 2, 306, T('code can be deployed on Tuesday night and released to users on Thursday with a feature flag,\nwhen support is ready and marketing is live. If something goes wrong, switch the feature off\ninstead of rolling back the deployment.', 'o código pode ser implantado na terça à noite e liberado aos usuários na quinta com um feature flag,\nquando o suporte estiver pronto e o marketing no ar. Se algo der errado, desligue a função\nem vez de desfazer a implantação.', 'el código puede implementarse el martes por la noche y publicarse el jueves con un interruptor de funciones,\ncuando el soporte esté listo y el marketing en marcha. Si algo falla, se apaga la función\nen lugar de revertir la implementación.')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch09_strategies(L):
    title = T('Ways to deploy and release', 'Formas de implantar e liberar', 'Formas de implementar y publicar')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('rose', T('Big bang', 'Big bang', 'Big bang'), T('everyone at once;\nsimple, but every\nproblem hits everybody', 'todos de uma vez;\nsimples, mas todo\nproblema atinge todos', 'todos a la vez;\nsencillo, pero cada\nproblema afecta a todos')),
             ('blue', T('Phased', 'Em fases', 'Por fases'), T('site by site or group\nby group; learn and\nadjust between phases', 'local por local ou grupo\npor grupo; aprender e\najustar entre as fases', 'sede a sede o grupo\na grupo; aprender y\najustar entre fases')),
             ('amber', T('Canary', 'Canário', 'Canario'), T('a small share of users\nfirst (say 5%); watch\nerrors, then widen', 'uma pequena parte dos\nusuários primeiro (5%);\nobservar erros, ampliar', 'una pequeña parte de\nlos usuarios primero (5 %);\nvigilar errores, ampliar')),
             ('green', T('Blue-green', 'Azul-verde', 'Azul-verde'), T('two identical environments;\nswitch traffic to the new\none, switch back if needed', 'dois ambientes idênticos;\npassar o tráfego para o novo,\nvoltar se preciso', 'dos entornos idénticos;\npasar el tráfico al nuevo,\nvolver si hace falta')),
             ('violet', T('Feature flags', 'Feature flags', 'Interruptores de funciones'), T('code is deployed but off;\nturn features on for\nchosen users', 'código implantado, mas\ndesligado; ligar a função\npara usuários escolhidos', 'código implementado pero\napagado; encender la función\npara usuarios elegidos')),
             ('slate', T('Back-out plan', 'Plano de reversão', 'Plan de marcha atrás'), T('always: how to undo,\nhow long it takes, and\nwho decides to use it', 'sempre: como desfazer,\nquanto tempo leva e\nquem decide usá-lo', 'siempre: cómo deshacer,\ncuánto tarda y\nquién decide usarlo'))]
    b = _grid6(b, items, L)
    b += text(W / 2, 404, T('Smaller, reversible steps reduce the risk of each change: one reason frequent releases can be safer.', 'Passos menores e reversíveis reduzem o risco de cada mudança: um motivo pelo qual liberações frequentes podem ser mais seguras.', 'Pasos más pequeños y reversibles reducen el riesgo de cada cambio: una razón por la que publicar a menudo puede ser más seguro.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch09-types': v6_ch09_types, 'v6-ch09-authority': v6_ch09_authority, 'v6-ch09-schedule': v6_ch09_schedule, 'v6-ch09-relvsdep': v6_ch09_relvsdep, 'v6-ch09-strategies': v6_ch09_strategies})


# ---------------------------------------------------------------- Chapter 10: service levels, relationships, experience
def v6_ch10_stack(L):
    title = T('Agreements behind a service', 'Os acordos por trás de um serviço', 'Los acuerdos detrás de un servicio')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(250, 56, 420, 70, 'green', 12) + text(460, 84, T('Customer', 'Cliente', 'Cliente')[L], 14, 800, C['green'][1]) + text(460, 108, T('terminal operations director', 'diretor de operações do terminal', 'director de operaciones de la terminal')[L], 11, 700, INK)
    b += arrow(460, 126, 460, 150) + text(560, 142, T('SLA: service level agreement', 'SLA: acordo de nível de serviço', 'SLA: acuerdo de nivel de servicio')[L], 11, 800, C['green'][1], anchor='start')
    b += box(250, 150, 420, 70, 'blue', 12) + text(460, 178, T('IT service provider', 'Provedor de serviços de TI', 'Proveedor de servicios de TI')[L], 14, 800, C['blue'][1]) + text(460, 202, T('the terminal management service', 'o serviço de gestão do terminal', 'el servicio de gestión de la terminal')[L], 11, 700, INK)
    b += arrow(360, 220, 200, 270) + arrow(560, 220, 720, 270)
    b += text(200, 252, T('OLAs', 'OLAs', 'OLA')[L], 12, 800, C['violet'][1]) + text(720, 252, T('underpinning contracts', 'contratos de apoio', 'contratos de soporte')[L], 12, 800, C['amber'][1])
    b += box(30, 270, 340, 90, 'violet', 12) + text(200, 296, T('Internal teams', 'Equipes internas', 'Equipos internos')[L], 13, 800, C['violet'][1]) + text(200, 324, T('network, database, service desk:\noperational level agreements', 'redes, banco de dados, central:\nacordos de nível operacional', 'redes, bases de datos, mesa:\nacuerdos de nivel operativo')[L], 10, 700, INK)
    b += box(550, 270, 340, 90, 'amber', 12) + text(720, 296, T('External suppliers', 'Fornecedores externos', 'Proveedores externos')[L], 13, 800, C['amber'][1]) + text(720, 324, T('cloud, telecom link, software\nvendor: contracts with their own targets', 'nuvem, link, fabricante de software:\ncontratos com metas próprias', 'nube, enlace, fabricante de software:\ncontratos con objetivos propios')[L], 10, 700, INK)
    b += text(W / 2, 386, T('The SLA can only be met if the agreements behind it support it.', 'O SLA só pode ser cumprido se os acordos por trás dele o sustentarem.', 'El SLA solo puede cumplirse si los acuerdos que lo respaldan lo sostienen.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch10_types(L):
    title = T('Ways to structure SLAs', 'Formas de estruturar SLAs', 'Formas de estructurar los SLA')[L]
    W, H = 920, 340; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Service-based', 'Baseado no serviço', 'Basado en el servicio'), T('one SLA per service,\nthe same for every\ncustomer: "email for\nall departments"', 'um SLA por serviço,\nigual para todos os\nclientes: "e-mail para\ntodos os setores"', 'un SLA por servicio,\nigual para todos los\nclientes: "correo para\ntodos los departamentos"')),
             ('green', T('Customer-based', 'Baseado no cliente', 'Basado en el cliente'), T('one SLA per customer\ngroup, covering all the\nservices it uses: "all IT\nservices for Finance"', 'um SLA por grupo de\nclientes, com todos os\nserviços que usa: "todos\nos serviços do Financeiro"', 'un SLA por grupo de\nclientes, con todos los\nservicios que usa: "todos\nlos servicios de Finanzas"')),
             ('violet', T('Multi-level', 'Multinível', 'Multinivel'), T('corporate terms for\neveryone, plus customer\nand service levels with\nspecific targets', 'termos corporativos\npara todos, mais níveis\npor cliente e por serviço\ncom metas específicas', 'términos corporativos\npara todos, más niveles\npor cliente y por servicio\ncon objetivos concretos'))]
    for i, (col, n, d) in enumerate(items):
        x = 30 + i * 296
        b += box(x, 60, 268, 200, col, 12) + text(x + 134, 92, n[L], 15, 800, C[col][1]) + text(x + 134, 150, d[L], 11, 700, INK)
    b += text(W / 2, 300, T('Choose the structure that keeps agreements simple and close to how customers think.', 'Escolha a estrutura que mantém os acordos simples e perto de como os clientes pensam.', 'Elija la estructura que mantenga los acuerdos sencillos y cerca de cómo piensan los clientes.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch10_melon(L):
    title = T('The watermelon effect', 'O efeito melancia', 'El efecto sandía')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += f'<ellipse cx="230" cy="200" rx="170" ry="120" fill="{C["green"][0]}" stroke="{C["green"][1]}" stroke-width="10"/>'
    b += f'<ellipse cx="230" cy="200" rx="140" ry="92" fill="{C["rose"][0]}" stroke="{C["rose"][1]}" stroke-width="3"/>'
    for dx, dy in [(-60, -20), (0, 30), (50, -30), (-20, 60), (80, 30), (-90, 30)]:
        b += f'<ellipse cx="{230 + dx}" cy="{200 + dy}" rx="6" ry="10" fill="{INK}"/>'
    b += box(450, 70, 440, 110, 'green', 12) + text(670, 98, T('Outside: green reports', 'Por fora: relatórios verdes', 'Por fuera: informes verdes')[L], 13, 800, C['green'][1])
    b += text(670, 128, T('availability 99.6% (target 99.5%)\n96% of incidents within target', 'disponibilidade 99,6% (meta 99,5%)\n96% dos incidentes no prazo', 'disponibilidad 99,6 % (objetivo 99,5 %)\n96 % de los incidentes en plazo')[L], 11, 700, INK)
    b += box(450, 200, 440, 130, 'rose', 12) + text(670, 228, T('Inside: red experience', 'Por dentro: experiência vermelha', 'Por dentro: experiencia roja')[L], 13, 800, C['rose'][1])
    b += text(670, 262, T('three outages at shift change cost\n40 truck slots; users rate IT 2.1 of 5;\nnobody measures what they care about', 'três quedas na troca de turno custaram\n40 janelas de caminhão; nota da TI 2,1 de 5;\nninguém mede o que importa para eles', 'tres caídas en el cambio de turno costaron\n40 turnos de camión; nota de TI 2,1 de 5;\nnadie mide lo que les importa')[L], 11, 700, INK)
    b += text(W / 2, 376, T('Fix: measure outcomes and experience, and talk to customers regularly, not only to the dashboard.', 'Correção: medir resultados e experiência, e conversar com os clientes com frequência, não só com o painel.', 'Solución: medir resultados y experiencia, y hablar con los clientes con regularidad, no solo con el panel.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch10_grid(L):
    title = T('Mapping stakeholders by influence and interest', 'Mapeando partes interessadas por influência e interesse', 'Mapa de partes interesadas por influencia e interés')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    q = [('amber', 150, 60, T('Keep satisfied', 'Manter satisfeito', 'Mantener satisfecho'), T('high influence, low interest:\nCFO, regulator', 'muita influência, pouco interesse:\ndiretor financeiro, regulador', 'mucha influencia, poco interés:\ndirector financiero, regulador')),
         ('rose', 530, 60, T('Manage closely', 'Gerenciar de perto', 'Gestionar de cerca'), T('high influence, high interest:\noperations director, key customer', 'muita influência, muito interesse:\ndiretor de operações, cliente-chave', 'mucha influencia, mucho interés:\ndirector de operaciones, cliente clave')),
         ('slate', 150, 220, T('Monitor', 'Acompanhar', 'Vigilar'), T('low influence, low interest:\nvisitors, occasional users', 'pouca influência, pouco interesse:\nvisitantes, usuários ocasionais', 'poca influencia, poco interés:\nvisitantes, usuarios ocasionales')),
         ('green', 530, 220, T('Keep informed', 'Manter informado', 'Mantener informado'), T('low influence, high interest:\nshift supervisors, truck drivers', 'pouca influência, muito interesse:\nsupervisores de turno, motoristas', 'poca influencia, mucho interés:\nsupervisores de turno, camioneros'))]
    for col, x, y, n, d in q:
        b += box(x, y, 340, 140, col, 12) + text(x + 170, y + 40, n[L], 14, 800, C[col][1]) + text(x + 170, y + 80, d[L], 11, 700, INK)
    b += arrow(120, 370, 120, 70) + text(60, 220, T('influence', 'influência', 'influencia')[L], 12, 800, MUTED)
    b += arrow(150, 384, 880, 384) + text(W / 2 + 60, 406, T('interest', 'interesse', 'interés')[L], 12, 800, MUTED)
    return svg(W, H, b, title)


def v6_ch10_review(L):
    title = T('A useful service review', 'Uma revisão de serviço útil', 'Una revisión de servicio útil')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Look back', 'Olhar para trás', 'Mirar atrás'), T('outcomes, targets,\nexperience, major\nincidents, feedback', 'resultados, metas,\nexperiência, incidentes\ngraves, feedback', 'resultados, objetivos,\nexperiencia, incidentes\nmayores, opiniones')),
             ('violet', T('Look ahead', 'Olhar para a frente', 'Mirar adelante'), T('business plans,\nchanges, peaks,\nnew needs', 'planos do negócio,\nmudanças, picos,\nnovas necessidades', 'planes del negocio,\ncambios, picos,\nnuevas necesidades')),
             ('amber', T('Agree actions', 'Combinar ações', 'Acordar acciones'), T('improvements with\nowners and dates,\non both sides', 'melhorias com\ndonos e datas,\nnos dois lados', 'mejoras con\nresponsables y fechas,\nen ambos lados')),
             ('green', T('Adjust the agreement', 'Ajustar o acordo', 'Ajustar el acuerdo'), T('change targets or\nmeasures when needs\nhave changed', 'mudar metas ou\nmedidas quando as\nnecessidades mudaram', 'cambiar objetivos o\nmedidas cuando cambian\nlas necesidades'))]
    b = _flow6(b, steps, L, h=170)
    b += box(30, 250, 860, 100, 'slate', 12) + text(W / 2, 278, T('A conversation, not a report reading', 'Uma conversa, não uma leitura de relatório', 'Una conversación, no la lectura de un informe')[L], 13, 800, C['slate'][1])
    b += text(W / 2, 306, T('send the numbers in advance; spend the meeting on what they mean, what customers felt,\nand what each side will do. Invite users who live with the service, not only managers.', 'envie os números antes; use a reunião para o que eles significam, o que os clientes sentiram\ne o que cada lado vai fazer. Convide usuários que vivem o serviço, não só gestores.', 'envíe las cifras antes; dedique la reunión a qué significan, qué sintieron los clientes\ny qué hará cada parte. Invite a usuarios que viven el servicio, no solo a directivos.')[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v6-ch10-stack': v6_ch10_stack, 'v6-ch10-types': v6_ch10_types, 'v6-ch10-melon': v6_ch10_melon, 'v6-ch10-grid': v6_ch10_grid, 'v6-ch10-review': v6_ch10_review})


# ---------------------------------------------------------------- Chapter 11: configuration and IT asset management
def v6_ch11_map(L):
    title = T('A service and the configuration items behind it', 'Um serviço e os itens de configuração por trás dele', 'Un servicio y los elementos de configuración que lo respaldan')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    b += box(310, 50, 300, 56, 'green', 12) + text(460, 74, T('Service: mobile banking', 'Serviço: banco no celular', 'Servicio: banca móvil')[L], 13, 800, C['green'][1]) + text(460, 94, T('for 300,000 members', 'para 300 mil cooperados', 'para 300 000 socios')[L], 10, 700, INK)
    apps = [(120, T('Mobile app', 'App móvel', 'App móvil')), (460, T('API gateway', 'Gateway de API', 'Pasarela de API')), (800, T('Core banking', 'Sistema central', 'Sistema central'))]
    for x, n in apps:
        b += arrow(460, 106, x, 150) + box(x - 110, 150, 220, 48, 'blue', 10) + text(x, 179, n[L], 12, 800, C['blue'][1])
    infra = [(80, 'violet', T('App store\nlisting', 'Publicação\nna loja', 'Publicación\nen la tienda'), 120), (250, 'violet', T('2 web servers\n(VMs)', '2 servidores\nweb (VMs)', '2 servidores\nweb (VM)'), 460), (420, 'violet', T('TLS\ncertificate', 'Certificado\nTLS', 'Certificado\nTLS'), 460),
             (590, 'violet', T('Database\ncluster', 'Cluster de\nbanco de dados', 'Clúster de\nbase de datos'), 800), (760, 'amber', T('Payment\nnetwork link', 'Link da rede\nde pagamentos', 'Enlace de la red\nde pagos'), 800)]
    for x, col, n, px in infra:
        b += arrow(px, 198, x + 70, 250) + box(x, 250, 140, 70, col, 10) + text(x + 70, 280, n[L], 11, 800, C[col][1])
    b += arrow(320, 320, 460, 370) + arrow(660, 320, 460, 370)
    b += box(300, 370, 320, 50, 'slate', 10) + text(460, 400, T('Virtualization host cluster', 'Cluster de hosts de virtualização', 'Clúster de hosts de virtualización')[L], 12, 800, C['slate'][1])
    b += text(W / 2, 446, T('Arrows show "depends on". If the host cluster fails, which services are affected? The map answers.', 'As setas indicam "depende de". Se o cluster de hosts falhar, quais serviços são afetados? O mapa responde.', 'Las flechas indican «depende de». Si falla el clúster de hosts, ¿qué servicios se ven afectados? El mapa responde.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch11_two(L):
    title = T('Configuration management and asset management', 'Gestão de configuração e gestão de ativos', 'Gestión de la configuración y gestión de activos')[L]
    W, H = 920, 350; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 56, 420, 200, 'blue', 12) + text(240, 86, T('Service configuration management', 'Gestão de configuração de serviços', 'Gestión de la configuración del servicio')[L], 13, 800, C['blue'][1], wrapn=34)
    b += text(240, 128, T('question: how is the service built\nand what depends on what?\n\nitems: anything that must be\ncontrolled to deliver a service\n\ndata: relationships, versions,\nsettings, owners', 'pergunta: como o serviço é montado\ne o que depende de quê?\n\nitens: tudo o que precisa ser\ncontrolado para entregar um serviço\n\ndados: relacionamentos, versões,\nconfigurações, donos', 'pregunta: ¿cómo está construido el servicio\ny qué depende de qué?\n\nelementos: todo lo que debe\ncontrolarse para prestar un servicio\n\ndatos: relaciones, versiones,\nconfiguraciones, responsables')[L], 11, 700, INK)
    b += box(470, 56, 420, 200, 'amber', 12) + text(680, 86, T('IT asset management', 'Gestão de ativos de TI', 'Gestión de activos de TI')[L], 13, 800, C['amber'][1])
    b += text(680, 128, T('question: what do we own, what does it\ncost and is it used and licensed?\n\nitems: anything of financial value\nthat helps deliver a service\n\ndata: cost, contracts, licences,\nwarranty, location, lifecycle', 'pergunta: o que temos, quanto custa\ne está sendo usado e licenciado?\n\nitens: tudo com valor financeiro\nque ajuda a entregar um serviço\n\ndados: custo, contratos, licenças,\ngarantia, localização, ciclo de vida', 'pregunta: ¿qué tenemos, cuánto cuesta\ny se usa y está licenciado?\n\nelementos: todo lo que tiene valor\neconómico y ayuda a prestar un servicio\n\ndatos: coste, contratos, licencias,\ngarantía, ubicación, ciclo de vida')[L], 11, 700, INK)
    b += box(250, 274, 420, 54, 'green', 10) + text(460, 298, T('Overlap: a server is both a CI and an asset', 'Interseção: um servidor é CI e também ativo', 'Intersección: un servidor es CI y también activo')[L], 12, 800, C['green'][1]) + text(460, 318, T('share one record or link the two', 'compartilhe um registro ou ligue os dois', 'comparta un registro o vincule los dos')[L], 10, 700, INK)
    return svg(W, H, b, title)


def v6_ch11_sources(L):
    title = T('Where configuration data comes from', 'De onde vêm os dados de configuração', 'De dónde vienen los datos de configuración')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    src = [('blue', T('Discovery tools', 'Ferramentas de descoberta', 'Herramientas de descubrimiento')), ('violet', T('Cloud and virtualization APIs', 'APIs de nuvem e virtualização', 'API de nube y virtualización')), ('green', T('Device management (MDM)', 'Gestão de dispositivos (MDM)', 'Gestión de dispositivos (MDM)')),
           ('amber', T('Purchasing and contracts', 'Compras e contratos', 'Compras y contratos')), ('rose', T('Change records and pipelines', 'Registros de mudança e pipelines', 'Registros de cambio y pipelines'))]
    for i, (col, n) in enumerate(src):
        y = 56 + i * 62
        b += box(30, y, 300, 50, col, 10) + text(180, y + 30, n[L], 11, 800, C[col][1], wrapn=34) + arrow(330, y + 25, 480, 200)
    b += box(480, 130, 220, 140, 'slate', 12) + text(590, 170, T('Reconcile', 'Reconciliar', 'Conciliar')[L], 14, 800, C['slate'][1]) + text(590, 216, T('match records,\nchoose the trusted\nsource per field,\nflag differences', 'cruzar registros,\nescolher a fonte\nconfiável de cada campo,\nsinalizar diferenças', 'cruzar registros,\nelegir la fuente\nfiable de cada campo,\nseñalar diferencias')[L], 10, 700, INK)
    b += arrow(700, 200, 740, 200) + box(740, 130, 150, 140, 'green', 12) + text(815, 180, T('CMDB', 'CMDB', 'CMDB')[L], 15, 800, C['green'][1]) + text(815, 220, T('trusted,\nused data', 'dados\nconfiáveis e\nusados', 'datos\nfiables y\nusados')[L], 10, 700, INK)
    b += text(W / 2, 380, T('Automate collection; keep people for decisions, relationships and exceptions.', 'Automatize a coleta; deixe as pessoas para decisões, relacionamentos e exceções.', 'Automatice la recogida; deje a las personas para decisiones, relaciones y excepciones.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch11_life(L):
    title = T('The lifecycle of an IT asset', 'O ciclo de vida de um ativo de TI', 'El ciclo de vida de un activo de TI')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Plan', 'Planejar', 'Planificar'), T('need, budget,\nstandards', 'necessidade,\norçamento,\npadrões', 'necesidad,\npresupuesto,\nestándares')),
             ('blue', T('Acquire', 'Adquirir', 'Adquirir'), T('buy, lease or\nsubscribe; record\nat arrival', 'comprar, alugar\nou assinar; registrar\nna chegada', 'comprar, alquilar\no suscribir; registrar\nal llegar')),
             ('violet', T('Deploy', 'Implantar', 'Desplegar'), T('assign to a\nperson, place\nor service', 'atribuir a uma\npessoa, local\nou serviço', 'asignar a una\npersona, lugar\no servicio')),
             ('green', T('Operate', 'Operar', 'Operar'), T('use, maintain,\nmove, patch,\ncheck use', 'usar, manter,\nmover, atualizar,\nverificar uso', 'usar, mantener,\nmover, parchear,\ncomprobar uso')),
             ('amber', T('Retire', 'Desativar', 'Retirar'), T('remove from\nservice, reclaim\nlicences', 'tirar de\nserviço, recuperar\nlicenças', 'sacar de\nservicio, recuperar\nlicencias')),
             ('rose', T('Dispose', 'Descartar', 'Desechar'), T('wipe data,\nresell, recycle,\nkeep evidence', 'apagar dados,\nrevender, reciclar,\nguardar evidências', 'borrar datos,\nrevender, reciclar,\nguardar pruebas'))]
    b = _flow6(b, steps, L, h=180)
    b += text(W / 2, 290, T('Each stage updates the record: an asset nobody tracks is still a cost, a risk and sometimes a data leak.', 'Cada etapa atualiza o registro: um ativo que ninguém acompanha continua sendo custo, risco e às vezes vazamento de dados.', 'Cada etapa actualiza el registro: un activo sin seguimiento sigue siendo coste, riesgo y a veces una fuga de datos.')[L], 11, 700, MUTED, wrapn=120)
    return svg(W, H, b, title)


def v6_ch11_sam(L):
    title = T('A software licence position', 'A posição de licenciamento de um software', 'La posición de licencias de un software')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Entitlements: what you have the right to use', 'Direitos: o que você tem direito de usar', 'Derechos: lo que tiene derecho a usar'), T('purchase records, contracts, subscriptions, licence terms (per user, per device, per core)', 'registros de compra, contratos, assinaturas, termos de licença (por usuário, por dispositivo, por núcleo)', 'registros de compra, contratos, suscripciones, términos de licencia (por usuario, por dispositivo, por núcleo)')),
            ('violet', T('Consumption: what is installed or used', 'Consumo: o que está instalado ou em uso', 'Consumo: lo que está instalado o en uso'), T('discovery, cloud portals, sign-in logs, virtualization data, applying the licence rules', 'descoberta, portais de nuvem, registros de acesso, dados de virtualização, aplicando as regras da licença', 'descubrimiento, portales de nube, registros de inicio de sesión, datos de virtualización, aplicando las reglas')),
            ('rose', T('Shortfall: more used than owned', 'Déficit: mais usado do que adquirido', 'Déficit: más uso que derechos'), T('audit risk and unbudgeted cost: buy, remove or switch', 'risco em auditoria e custo não orçado: comprar, remover ou trocar', 'riesgo de auditoría y coste no presupuestado: comprar, retirar o cambiar')),
            ('amber', T('Surplus: more owned than used', 'Sobra: mais adquirido do que usado', 'Excedente: más derechos que uso'), T('waste: reassign, reduce at renewal, cancel unused subscriptions', 'desperdício: realocar, reduzir na renovação, cancelar assinaturas sem uso', 'desperdicio: reasignar, reducir en la renovación, cancelar suscripciones sin uso'))]
    b = _rows6(b, rows, L, y0=56, step=72)
    b += text(W / 2, 360, T('Effective licence position = entitlements minus consumption, product by product.', 'Posição efetiva de licenças = direitos menos consumo, produto a produto.', 'Posición efectiva de licencias = derechos menos consumo, producto a producto.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch11-map': v6_ch11_map, 'v6-ch11-two': v6_ch11_two, 'v6-ch11-sources': v6_ch11_sources, 'v6-ch11-life': v6_ch11_life, 'v6-ch11-sam': v6_ch11_sam})


# ---------------------------------------------------------------- Chapter 12: monitoring and event management
def v6_ch12_types(L):
    title = T('Three kinds of event', 'Três tipos de evento', 'Tres tipos de evento')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Informational', 'Informativo', 'Informativo'), T('normal operation:\nbackup finished,\nuser signed in,\njob started', 'operação normal:\nbackup concluído,\nusuário entrou,\nrotina iniciada', 'funcionamiento normal:\ncopia terminada,\nusuario conectado,\ntarea iniciada')),
             ('amber', T('Warning', 'Aviso', 'Advertencia'), T('unusual but not yet\nfailing: disk 85% full,\nresponse time rising,\ncertificate expires in 14 days', 'incomum, mas ainda sem\nfalha: disco 85% cheio,\ntempo de resposta subindo,\ncertificado vence em 14 dias', 'inusual pero aún sin\nfallo: disco al 85 %,\ntiempo de respuesta subiendo,\ncertificado caduca en 14 días')),
             ('rose', T('Exception', 'Exceção', 'Excepción'), T('something is wrong:\nservice down, link lost,\nerror rate above limit,\nunauthorized access', 'algo está errado:\nserviço fora, link caído,\ntaxa de erro acima do limite,\nacesso não autorizado', 'algo va mal:\nservicio caído, enlace perdido,\ntasa de errores sobre el límite,\nacceso no autorizado'))]
    b = _grid6(b, items, L, hh=180, dy=96)
    b += text(W / 2, 286, T('Only some events need action, and only some of those are incidents.', 'Só alguns eventos exigem ação, e só alguns desses são incidentes.', 'Solo algunos eventos requieren acción, y solo algunos de ellos son incidentes.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch12_flow(L):
    title = T('From signal to action', 'Do sinal à ação', 'De la señal a la acción')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Detect', 'Detectar', 'Detectar'), T('agents, probes,\nlogs, metrics,\ntraces, synthetic\ntests', 'agentes, sondas,\nlogs, métricas,\nrastros, testes\nsintéticos', 'agentes, sondas,\nregistros, métricas,\ntrazas, pruebas\nsintéticas')),
             ('slate', T('Filter', 'Filtrar', 'Filtrar'), T('drop noise,\nremove\nduplicates', 'descartar ruído,\nremover\nduplicados', 'descartar ruido,\neliminar\nduplicados')),
             ('violet', T('Correlate', 'Correlacionar', 'Correlacionar'), T('group related\nevents; find the\ncause using the\nservice map', 'agrupar eventos\nrelacionados; achar\na causa com o\nmapa de serviços', 'agrupar eventos\nrelacionados; hallar\nla causa con el\nmapa de servicios')),
             ('amber', T('Decide', 'Decidir', 'Decidir'), T('ignore, record,\nauto-fix, raise an\nincident or a\nrequest', 'ignorar, registrar,\ncorrigir sozinho,\nabrir incidente\nou solicitação', 'ignorar, registrar,\ncorregir solo,\nabrir incidente\no solicitud')),
             ('green', T('Respond and review', 'Responder e revisar', 'Responder y revisar'), T('act, close,\nthen tune the\nrules that\nmisfired', 'agir, fechar,\ne ajustar as\nregras que\nfalharam', 'actuar, cerrar\ny ajustar las\nreglas que\nfallaron'))]
    b = _flow6(b, steps, L, h=200)
    b += text(W / 2, 300, T('The goal is not more alerts: it is the right people knowing the right things in time.', 'O objetivo não é ter mais alertas: é as pessoas certas saberem as coisas certas a tempo.', 'El objetivo no es tener más alertas: es que las personas adecuadas sepan lo adecuado a tiempo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch12_layers(L):
    title = T('What to monitor, from the user down', 'O que monitorar, do usuário para baixo', 'Qué supervisar, del usuario hacia abajo')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('Business outcomes', 'Resultados do negócio', 'Resultados del negocio'), T('units produced per hour, orders taken, payments completed', 'unidades produzidas por hora, pedidos recebidos, pagamentos concluídos', 'unidades producidas por hora, pedidos recibidos, pagos completados')),
            ('blue', T('   User experience', '   Experiência do usuário', '   Experiencia del usuario'), T('synthetic transactions, real-user timing, error pages seen', 'transações sintéticas, tempos de usuários reais, páginas de erro vistas', 'transacciones sintéticas, tiempos de usuarios reales, páginas de error vistas')),
            ('violet', T('   Applications', '   Aplicações', '   Aplicaciones'), T('latency, traffic, errors, saturation; logs and traces', 'latência, tráfego, erros, saturação; logs e rastros', 'latencia, tráfico, errores, saturación; registros y trazas')),
            ('amber', T('   Platforms and data', '   Plataformas e dados', '   Plataformas y datos'), T('databases, queues, containers, backups, certificates', 'bancos de dados, filas, contêineres, backups, certificados', 'bases de datos, colas, contenedores, copias, certificados')),
            ('slate', T('   Infrastructure and facilities', '   Infraestrutura e instalações', '   Infraestructura e instalaciones'), T('CPU, memory, disk, network links, power, cooling, printers', 'CPU, memória, disco, links de rede, energia, refrigeração, impressoras', 'CPU, memoria, disco, enlaces de red, energía, refrigeración, impresoras'))]
    b = _rows6(b, rows, L, y0=52, step=62)
    b += text(W / 2, 382, T('Start from the top: if users and outcomes are fine, a busy CPU may not need anyone at 3 a.m.', 'Comece pelo topo: se usuários e resultados estão bem, uma CPU ocupada pode não precisar de ninguém às 3h.', 'Empiece por arriba: si usuarios y resultados están bien, una CPU ocupada quizá no necesite a nadie a las 3:00.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch12_funnel(L):
    title = T('Turning noise into signal', 'Transformando ruído em sinal', 'Convertir el ruido en señal')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    lv = [('slate', 860, T('4,000 events a day', '4.000 eventos por dia', '4000 eventos al día'), T('everything the tools report', 'tudo o que as ferramentas informam', 'todo lo que informan las herramientas')),
          ('blue', 680, T('600 after filtering', '600 depois de filtrar', '600 tras filtrar'), T('duplicates and informational events removed', 'duplicados e eventos informativos removidos', 'duplicados e informativos eliminados')),
          ('violet', 500, T('60 correlated alerts', '60 alertas correlacionados', '60 alertas correlacionadas')), ('amber', 340, T('12 need a person', '12 exigem uma pessoa', '12 requieren una persona')), ('rose', 200, T('3 incidents', '3 incidentes', '3 incidentes'))]
    for i, item in enumerate(lv):
        col, w, n = item[0], item[1], item[2]
        y = 56 + i * 62; x = 460 - w / 2
        b += box(x, y, w, 52, col, 10)
        if len(item) > 3:
            b += text(460, y + 22, n[L], 13, 800, C[col][1]) + text(460, y + 41, item[3][L], 10, 700, INK)
        else:
            b += text(460, y + 31, n[L], 13, 800, C[col][1])
    b += text(W / 2, 382, T('Every alert that wakes someone should be real, urgent and need a human decision.', 'Todo alerta que acorda alguém deve ser real, urgente e exigir uma decisão humana.', 'Toda alerta que despierta a alguien debe ser real, urgente y requerir una decisión humana.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch12_obs(L):
    title = T('Monitoring and observability', 'Monitoramento e observabilidade', 'Supervisión y observabilidad')[L]
    W, H = 920, 360; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Metrics', 'Métricas', 'Métricas'), T('numbers over time:\nresponse time, error\nrate, queue length.\nCheap, good for\ntrends and alerts', 'números ao longo do tempo:\ntempo de resposta, taxa\nde erro, tamanho da fila.\nBaratas, boas para\ntendências e alertas', 'números en el tiempo:\ntiempo de respuesta,\ntasa de error, cola.\nBaratas, buenas para\ntendencias y alertas')),
             ('violet', T('Logs', 'Logs', 'Registros'), T('time-stamped records\nof what happened, with\ndetail. Good for\ninvestigation; can be\nlarge and noisy', 'registros com data e hora\ndo que aconteceu, com\ndetalhes. Bons para\ninvestigar; podem ser\ngrandes e ruidosos', 'registros con fecha y hora\nde lo ocurrido, con\ndetalle. Buenos para\ninvestigar; pueden ser\ngrandes y ruidosos')),
             ('green', T('Traces', 'Rastros', 'Trazas'), T('the path of one request\nthrough many services,\nwith time spent in each.\nFind where slowness\nor errors start', 'o caminho de uma requisição\npor vários serviços, com\no tempo gasto em cada um.\nMostram onde começam\nlentidão ou erros', 'el recorrido de una petición\npor varios servicios, con\nel tiempo en cada uno.\nMuestran dónde empiezan\nla lentitud o los errores'))]
    b = _grid6(b, items, L, hh=200, dy=100)
    b += text(W / 2, 300, T('Monitoring watches for known failure conditions.', 'O monitoramento vigia condições de falha conhecidas.', 'La supervisión vigila condiciones de fallo conocidas.')[L], 12, 800, INK)
    b += text(W / 2, 324, T('Observability lets you ask new questions about failures nobody predicted.', 'A observabilidade permite fazer perguntas novas sobre falhas que ninguém previu.', 'La observabilidad permite hacer preguntas nuevas sobre fallos que nadie previó.')[L], 12, 800, INK)
    return svg(W, H, b, title)


FIGS.update({'v6-ch12-types': v6_ch12_types, 'v6-ch12-flow': v6_ch12_flow, 'v6-ch12-layers': v6_ch12_layers, 'v6-ch12-funnel': v6_ch12_funnel, 'v6-ch12-obs': v6_ch12_obs})


# ---------------------------------------------------------------- Chapter 13: availability, capacity and continuity
def v6_ch13_chain(L):
    title = T('Availability in series and in parallel', 'Disponibilidade em série e em paralelo', 'Disponibilidad en serie y en paralelo')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += text(40, 66, T('In series: every part must work', 'Em série: todas as partes precisam funcionar', 'En serie: todas las partes deben funcionar')[L], 13, 800, C['rose'][1], anchor='start')
    for i, (n, a) in enumerate([(T('Link', 'Link', 'Enlace'), '99.5%'), (T('Firewall', 'Firewall', 'Cortafuegos'), '99.9%'), (T('Web server', 'Servidor web', 'Servidor web'), '99.0%'), (T('Database', 'Banco de dados', 'Base de datos'), '99.8%')]):
        x = 40 + i * 190
        b += box(x, 82, 160, 56, 'rose', 10) + text(x + 80, 106, n[L], 12, 800, C['rose'][1]) + text(x + 80, 126, {'en': a, 'pt': a.replace('.', ','), 'es': a.replace('.', ',').replace('%', ' %')}[L], 11, 700, INK)
        if i < 3:
            b += arrow(x + 160, 110, x + 190, 110)
    b += text(820, 116, {'en': '≈ 98.2%', 'pt': '≈ 98,2%', 'es': '≈ 98,2 %'}[L], 15, 800, C['rose'][1])
    b += text(40, 186, T('In parallel: one of two is enough', 'Em paralelo: basta uma de duas', 'En paralelo: basta una de dos')[L], 13, 800, C['green'][1], anchor='start')
    b += box(40, 214, 160, 50, 'green', 10) + text(120, 244, T('Web server A 99.0%', 'Servidor A 99,0%', 'Servidor A 99,0 %')[L], 11, 800, C['green'][1])
    b += box(40, 280, 160, 50, 'green', 10) + text(120, 310, T('Web server B 99.0%', 'Servidor B 99,0%', 'Servidor B 99,0 %')[L], 11, 800, C['green'][1])
    b += arrow(200, 239, 300, 270) + arrow(200, 305, 300, 275)
    b += box(300, 240, 300, 64, 'slate', 10) + text(450, 266, T('Both down at once: 1% × 1%', 'As duas fora juntas: 1% × 1%', 'Ambos caídos a la vez: 1 % × 1 %')[L], 12, 800, C['slate'][1]) + text(450, 288, T('= 0.01% → 99.99% for the pair', '= 0,01% → 99,99% para o par', '= 0,01 % → 99,99 % para el par')[L], 11, 700, INK)
    b += text(640, 250, T('Remove single points of failure\nwhere the chain is weakest,\nbut watch shared causes:\npower, network, a bad change.', 'Elimine pontos únicos de falha\nonde a corrente é mais fraca,\nmas cuidado com causas comuns:\nenergia, rede, uma mudança ruim.', 'Elimine puntos únicos de fallo\ndonde la cadena es más débil,\npero cuidado con causas comunes:\nenergía, red, un cambio erróneo.')[L], 11, 700, MUTED, anchor='start')
    b += text(W / 2, 376, T('A chain is weaker than its weakest link; redundancy makes the weak link strong.', 'Uma corrente é mais fraca que seu elo mais fraco; a redundância fortalece o elo fraco.', 'Una cadena es más débil que su eslabón más débil; la redundancia lo fortalece.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch13_mtbf(L):
    title = T('Measuring availability over time', 'Medindo a disponibilidade ao longo do tempo', 'Medir la disponibilidad a lo largo del tiempo')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    segs = [(40, 260, 'green'), (260, 320, 'rose'), (320, 640, 'green'), (640, 690, 'rose'), (690, 880, 'green')]
    for x1, x2, col in segs:
        b += f'<rect x="{x1}" y="90" width="{x2 - x1}" height="40" fill="{C[col][0]}" stroke="{C[col][1]}" stroke-width="2"/>'
    b += text(150, 115, T('working', 'funcionando', 'funcionando')[L], 11, 800, C['green'][1]) + text(480, 115, T('working', 'funcionando', 'funcionando')[L], 11, 800, C['green'][1]) + text(785, 115, T('working', 'funcionando', 'funcionando')[L], 11, 800, C['green'][1])
    b += text(290, 80, T('down', 'fora', 'caído')[L], 11, 800, C['rose'][1]) + text(665, 80, T('down', 'fora', 'caído')[L], 11, 800, C['rose'][1])
    b += arrow(260, 150, 320, 150) + arrow(320, 150, 260, 150) + text(290, 172, 'MTRS', 12, 800, C['rose'][1])
    b += arrow(320, 150, 640, 150) + arrow(640, 150, 320, 150) + text(480, 172, 'MTBF', 12, 800, C['green'][1])
    rows = [('green', 'MTBF', T('mean time between failures: how reliable (longer is better)', 'tempo médio entre falhas: quão confiável (maior é melhor)', 'tiempo medio entre fallos: cuán fiable (más es mejor)')),
            ('rose', 'MTRS', T('mean time to restore service: how quickly you recover (shorter is better)', 'tempo médio para restaurar o serviço: quão rápido se recupera (menor é melhor)', 'tiempo medio de restauración del servicio: cuán rápido se recupera (menos es mejor)')),
            ('blue', T('Availability', 'Disponibilidade', 'Disponibilidad'), T('(agreed time − downtime) ÷ agreed time, or about MTBF ÷ (MTBF + MTRS)', '(tempo acordado − tempo fora) ÷ tempo acordado, ou cerca de MTBF ÷ (MTBF + MTRS)', '(tiempo acordado − caída) ÷ tiempo acordado, o aprox. MTBF ÷ (MTBF + MTRS)'))]
    for i, (col, n, d) in enumerate(rows):
        y = 200 + i * 40
        b += text(60, y + 14, _t6(n, L), 12, 800, C[col][1], anchor='start') + text(200, y + 14, d[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v6_ch13_cap(L):
    title = T('Three levels of capacity', 'Três níveis de capacidade', 'Tres niveles de capacidad')[L]
    W, H = 920, 360; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('Business capacity', 'Capacidade do negócio', 'Capacidad del negocio'), T('future demand in business terms: passengers on Círio morning, new routes, fare changes, events', 'demanda futura em termos de negócio: passageiros na manhã do Círio, novas linhas, mudanças de tarifa, eventos', 'demanda futura en términos del negocio: pasajeros la mañana del Círio, nuevas líneas, cambios de tarifa, eventos')),
            ('blue', T('   Service capacity', '   Capacidade do serviço', '   Capacidad del servicio'), T('what each service must handle: card taps per minute, top-ups per hour, response time under load', 'o que cada serviço precisa aguentar: validações por minuto, recargas por hora, tempo de resposta sob carga', 'lo que debe soportar cada servicio: validaciones por minuto, recargas por hora, respuesta bajo carga')),
            ('violet', T('   Component capacity', '   Capacidade dos componentes', '   Capacidad de los componentes'), T('servers, database, network links, cloud quotas, licences: utilization, limits, scaling', 'servidores, banco de dados, links, cotas de nuvem, licenças: utilização, limites, escalabilidade', 'servidores, base de datos, enlaces, cuotas de nube, licencias: uso, límites, escalado'))]
    b = _rows6(b, rows, L, y0=56, step=72)
    b += box(30, 278, 860, 60, 'amber', 10) + text(460, 302, T('Translate down, report up', 'Traduza para baixo, relate para cima', 'Traducir hacia abajo, informar hacia arriba')[L], 13, 800, C['amber'][1]) + text(460, 324, T('business forecasts become component plans; component limits are explained as business risks', 'previsões do negócio viram planos de componentes; limites de componentes são explicados como riscos de negócio', 'las previsiones del negocio se convierten en planes de componentes; los límites se explican como riesgos de negocio')[L], 10, 700, INK)
    return svg(W, H, b, title)


def v6_ch13_rto(L):
    title = T('Recovery objectives on a timeline', 'Objetivos de recuperação numa linha do tempo', 'Objetivos de recuperación en una línea de tiempo')[L]
    W, H = 920, 340; b = text(W / 2, 30, title, 19, 700)
    b += arrow(40, 150, 890, 150)
    b += f'<line x1="300" y1="80" x2="300" y2="200" stroke="{C["rose"][1]}" stroke-width="4"/>' + text(300, 72, T('Disaster', 'Desastre', 'Desastre')[L], 13, 800, C['rose'][1])
    b += f'<line x1="140" y1="110" x2="140" y2="190" stroke="{C["blue"][1]}" stroke-width="3"/>' + text(140, 102, T('last good copy', 'última cópia boa', 'última copia buena')[L], 11, 800, C['blue'][1])
    b += f'<line x1="620" y1="110" x2="620" y2="190" stroke="{C["green"][1]}" stroke-width="3"/>' + text(620, 102, T('service restored', 'serviço restaurado', 'servicio restaurado')[L], 11, 800, C['green'][1])
    b += f'<line x1="800" y1="110" x2="800" y2="190" stroke="{C["amber"][1]}" stroke-width="3" stroke-dasharray="6 4"/>' + text(800, 102, T('limit of tolerance', 'limite tolerável', 'límite tolerable')[L], 11, 800, C['amber'][1])
    b += text(220, 176, 'RPO', 14, 800, C['blue'][1]) + text(460, 176, 'RTO', 14, 800, C['green'][1]) + text(550, 222, 'MTPD', 14, 800, C['amber'][1])
    b += f'<line x1="300" y1="208" x2="800" y2="208" stroke="{C["amber"][1]}" stroke-width="2"/>'
    rows = [('blue', 'RPO', T('recovery point objective: how much data you can afford to lose', 'objetivo de ponto de recuperação: quantos dados você pode se dar ao luxo de perder', 'objetivo de punto de recuperación: cuántos datos puede permitirse perder')),
            ('green', 'RTO', T('recovery time objective: how quickly the service must be back', 'objetivo de tempo de recuperação: em quanto tempo o serviço precisa voltar', 'objetivo de tiempo de recuperación: en cuánto tiempo debe volver el servicio')),
            ('amber', 'MTPD', T('maximum tolerable period of disruption: after this, the damage is unacceptable', 'período máximo tolerável de interrupção: depois disso, o dano é inaceitável', 'periodo máximo tolerable de interrupción: después, el daño es inaceptable'))]
    for i, (col, n, d) in enumerate(rows):
        y = 246 + i * 28
        b += text(60, y + 10, n, 12, 800, C[col][1], anchor='start') + text(140, y + 10, d[L], 11, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v6_ch13_tests(L):
    title = T('Ways to test a continuity plan', 'Formas de testar um plano de continuidade', 'Formas de probar un plan de continuidad')[L]
    W, H = 920, 392; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('Document review', 'Revisão do documento', 'Revisión del documento'), T('is the plan current? contacts, suppliers, systems, priorities', 'o plano está atual? contatos, fornecedores, sistemas, prioridades', '¿está al día el plan? contactos, proveedores, sistemas, prioridades')),
            ('blue', T('Tabletop exercise', 'Exercício de mesa', 'Ejercicio de mesa'), T('people talk through a scenario: who decides, who calls whom, what is missing', 'as pessoas percorrem um cenário: quem decide, quem liga para quem, o que falta', 'las personas recorren un escenario: quién decide, quién llama a quién, qué falta')),
            ('violet', T('Component recovery test', 'Teste de recuperação de componente', 'Prueba de recuperación de componente'), T('restore a database from backup, rebuild a server, check the data and the time taken', 'restaurar um banco de dados do backup, recriar um servidor, conferir os dados e o tempo gasto', 'restaurar una base de datos desde copia, reconstruir un servidor, comprobar datos y tiempo')),
            ('amber', T('Simulation', 'Simulação', 'Simulación'), T('run a realistic scenario with the teams, often unannounced, without touching production', 'executar um cenário realista com as equipes, muitas vezes sem aviso, sem mexer na produção', 'ejecutar un escenario realista con los equipos, a menudo sin aviso, sin tocar producción')),
            ('rose', T('Full failover', 'Failover completo', 'Conmutación completa'), T('move live service to the recovery site, run it there, then move back', 'levar o serviço real para o site de recuperação, operar lá e depois voltar', 'llevar el servicio real al sitio de recuperación, operarlo allí y volver'))]
    b = _rows6(b, rows, L, y0=52, step=60)
    b += text(W / 2, 372, T('Cost, realism and risk rise down the list. An untested plan is a hope, not a plan.', 'Custo, realismo e risco crescem descendo a lista. Um plano não testado é uma esperança, não um plano.', 'El coste, el realismo y el riesgo crecen al bajar. Un plan no probado es una esperanza, no un plan.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch13-chain': v6_ch13_chain, 'v6-ch13-mtbf': v6_ch13_mtbf, 'v6-ch13-cap': v6_ch13_cap, 'v6-ch13-rto': v6_ch13_rto, 'v6-ch13-tests': v6_ch13_tests})


# ---------------------------------------------------------------- Chapter 14: suppliers, security and risk
def v6_ch14_types(L):
    title = T('Not all suppliers need the same attention', 'Nem todo fornecedor precisa da mesma atenção', 'No todos los proveedores necesitan la misma atención')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    q = [('amber', 150, 56, T('Tactical', 'Tático', 'Táctico'), T('important to some services;\nmanage performance closely:\nprint fleet, field support', 'importante para alguns serviços;\ngerir o desempenho de perto:\nimpressão, suporte de campo', 'importante para algunos servicios;\ngestionar el rendimiento de cerca:\nimpresión, soporte de campo')),
         ('rose', 530, 56, T('Strategic', 'Estratégico', 'Estratégico'), T('critical and hard to replace;\npartnership, senior contact,\nexit plan: cloud, core software', 'crítico e difícil de substituir;\nparceria, contato sênior,\nplano de saída: nuvem, sistema central', 'crítico y difícil de sustituir;\nalianza, contacto directivo,\nplan de salida: nube, sistema central')),
         ('slate', 150, 216, T('Commodity', 'Commodity', 'Básico'), T('many alternatives, low impact;\nbuy simply, on price:\ncables, toner, office supplies', 'muitas alternativas, pouco impacto;\ncomprar de forma simples, por preço:\ncabos, toner, material de escritório', 'muchas alternativas, poco impacto;\ncomprar fácil, por precio:\ncables, tóner, material de oficina')),
         ('blue', 530, 216, T('Operational', 'Operacional', 'Operativo'), T('specific need, few options;\nsecure supply and contracts:\nlicences, specialist repairs', 'necessidade específica, poucas opções;\ngarantir fornecimento e contratos:\nlicenças, reparos especializados', 'necesidad específica, pocas opciones;\nasegurar suministro y contratos:\nlicencias, reparaciones especiales'))]
    for col, x, y, n, d in q:
        b += box(x, y, 340, 140, col, 12) + text(x + 170, y + 34, n[L], 14, 800, C[col][1]) + text(x + 170, y + 76, d[L], 11, 700, INK)
    b += arrow(120, 370, 120, 66) + text(70, 210, T('impact', 'impacto', 'impacto')[L], 12, 800, MUTED)
    b += arrow(150, 384, 880, 384) + text(W / 2 + 60, 408, T('supply risk and difficulty of replacing', 'risco de fornecimento e dificuldade de substituir', 'riesgo de suministro y dificultad de sustituir')[L], 12, 800, MUTED)
    return svg(W, H, b, title)


def v6_ch14_life(L):
    title = T('The supplier lifecycle', 'O ciclo de vida do fornecedor', 'El ciclo de vida del proveedor')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Plan', 'Planejar', 'Planificar'), T('needs, strategy,\nmake or buy,\nrisks', 'necessidades,\nestratégia, fazer\nou comprar, riscos', 'necesidades,\nestrategia, hacer\no comprar, riesgos')),
             ('blue', T('Select', 'Selecionar', 'Seleccionar'), T('requirements,\nsecurity checks,\nreferences', 'requisitos,\nverificações de\nsegurança, referências', 'requisitos,\ncontroles de\nseguridad, referencias')),
             ('violet', T('Contract', 'Contratar', 'Contratar'), T('targets, data\nprotection, audit\nrights, exit terms', 'metas, proteção\nde dados, direito\nde auditoria, saída', 'objetivos, protección\nde datos, derecho\nde auditoría, salida')),
             ('green', T('Onboard and manage', 'Integrar e gerir', 'Incorporar y gestionar'), T('access, contacts,\nreviews, scorecards,\nrelationship', 'acessos, contatos,\nrevisões, indicadores,\nrelacionamento', 'accesos, contactos,\nrevisiones, cuadros\nde mando, relación')),
             ('amber', T('Renew or exit', 'Renovar ou sair', 'Renovar o salir'), T('re-tender, transfer\ndata, remove\naccess', 'nova concorrência,\ntransferir dados,\nremover acessos', 'nueva licitación,\ntransferir datos,\nretirar accesos'))]
    b = _flow6(b, steps, L, h=200)
    b += text(W / 2, 300, T('Plan the exit when you sign: data return, transition help and access removal.', 'Planeje a saída ao assinar: devolução de dados, apoio na transição e remoção de acessos.', 'Planifique la salida al firmar: devolución de datos, ayuda en la transición y retirada de accesos.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch14_cia(L):
    title = T('What information security protects', 'O que a segurança da informação protege', 'Qué protege la seguridad de la información')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Confidentiality', 'Confidencialidade', 'Confidencialidad'), T('only authorized people\nsee the information:\naccess control, encryption,\nleast privilege', 'só pessoas autorizadas\nveem a informação:\ncontrole de acesso,\ncriptografia, menor privilégio', 'solo las personas autorizadas\nven la información:\ncontrol de acceso,\ncifrado, mínimo privilegio')),
             ('green', T('Integrity', 'Integridade', 'Integridad'), T('information is accurate\nand complete; changes are\nauthorized and traceable:\nlogs, checks, backups', 'a informação é correta\ne completa; as mudanças são\nautorizadas e rastreáveis:\nlogs, verificações, backups', 'la información es exacta\ny completa; los cambios están\nautorizados y son trazables:\nregistros, controles, copias')),
             ('amber', T('Availability', 'Disponibilidade', 'Disponibilidad'), T('information and services\nare there when needed:\nresilience, backups,\nprotection from ransomware', 'informação e serviços\nestão lá quando necessário:\nresiliência, backups,\nproteção contra ransomware', 'la información y los servicios\nestán cuando se necesitan:\nresiliencia, copias,\nprotección contra ransomware'))]
    b = _grid6(b, items, L, hh=190, dy=96)
    b += box(30, 274, 860, 80, 'slate', 10) + text(460, 300, T('Balance prevention, detection and correction', 'Equilibre prevenção, detecção e correção', 'Equilibre prevención, detección y corrección')[L], 13, 800, C['slate'][1])
    b += text(460, 328, T('no control stops everything: assume something will get through, notice it fast and recover well', 'nenhum controle impede tudo: suponha que algo vai passar, perceba rápido e recupere bem', 'ningún control lo detiene todo: suponga que algo pasará, detéctelo rápido y recupérese bien')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v6_ch14_ir(L):
    title = T('Responding to a security incident', 'Respondendo a um incidente de segurança', 'Responder a un incidente de seguridad')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Prepare', 'Preparar', 'Preparar'), T('plan, roles,\ncontacts, tools,\nexercises', 'plano, papéis,\ncontatos,\nferramentas, exercícios', 'plan, roles,\ncontactos,\nherramientas, ejercicios')),
             ('blue', T('Detect and analyse', 'Detectar e analisar', 'Detectar y analizar'), T('alerts, reports,\nscope, severity,\nevidence', 'alertas, relatos,\nescopo, gravidade,\nevidências', 'alertas, avisos,\nalcance, gravedad,\npruebas')),
             ('rose', T('Contain', 'Conter', 'Contener'), T('isolate devices,\nblock accounts,\ncut supplier access', 'isolar equipamentos,\nbloquear contas,\ncortar acesso\ndo fornecedor', 'aislar equipos,\nbloquear cuentas,\ncortar el acceso\ndel proveedor')),
             ('amber', T('Eradicate and recover', 'Erradicar e recuperar', 'Erradicar y recuperar'), T('remove the cause,\nrestore from clean\nbackups, monitor', 'remover a causa,\nrestaurar de backups\nlimpos, monitorar', 'eliminar la causa,\nrestaurar desde copias\nlimpias, vigilar')),
             ('green', T('Learn', 'Aprender', 'Aprender'), T('review, notify\n(LGPD), improve\ncontrols', 'revisar, notificar\n(LGPD), melhorar\ncontroles', 'revisar, notificar\n(LGPD), mejorar\ncontroles'))]
    b = _flow6(b, steps, L, h=200)
    b += text(W / 2, 300, T('Security incidents follow incident management, with extra care for evidence, legal duties and communication.', 'Incidentes de segurança seguem a gestão de incidentes, com cuidado extra com evidências, obrigações legais e comunicação.', 'Los incidentes de seguridad siguen la gestión de incidentes, con cuidado extra con pruebas, deberes legales y comunicación.')[L], 11, 700, MUTED, wrapn=120)
    return svg(W, H, b, title)


def v6_ch14_heat(L):
    title = T('A simple risk matrix', 'Uma matriz de risco simples', 'Una matriz de riesgo sencilla')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    x0, y0, s = 150, 60, 62
    for li in range(5):
        for im in range(5):
            score = (li + 1) * (im + 1)
            col = 'rose' if score >= 15 else 'amber' if score >= 8 else 'green'
            x = x0 + im * s; y = y0 + (4 - li) * s
            b += f'<rect x="{x}" y="{y}" width="{s - 4}" height="{s - 4}" rx="6" fill="{C[col][0]}" stroke="{C[col][1]}" stroke-width="2"/>' + text(x + (s - 4) / 2, y + 36, str(score), 13, 800, C[col][1])
    b += text(x0 + 2.5 * s, y0 + 5 * s + 22, T('impact 1 → 5', 'impacto 1 → 5', 'impacto 1 → 5')[L], 12, 800, MUTED)
    b += text(100, y0 + 2.5 * s, T('likelihood', 'probabilidade', 'probabilidad')[L], 12, 800, MUTED)
    b += text(100, y0 + 2.5 * s + 18, '1 → 5', 12, 800, MUTED)
    rows = [('slate', T('Avoid', 'Evitar', 'Evitar'), T('stop the activity: retire the old system', 'parar a atividade: desativar o sistema antigo', 'detener la actividad: retirar el sistema antiguo')),
            ('green', T('Reduce', 'Reduzir', 'Reducir'), T('add controls: MFA, a second link, training', 'acrescentar controles: MFA, segundo link, treinamento', 'añadir controles: MFA, segundo enlace, formación')),
            ('blue', T('Transfer or share', 'Transferir ou compartilhar', 'Transferir o compartir'), T('insurance, a supplier contract', 'seguro, contrato com fornecedor', 'seguro, contrato con un proveedor')),
            ('amber', T('Accept', 'Aceitar', 'Aceptar'), T('within appetite, with an owner who agrees and monitors', 'dentro do apetite, com um dono que concorda e acompanha', 'dentro del apetito, con un responsable que acepta y vigila'))]
    for i, (col, n, d) in enumerate(rows):
        y = 70 + i * 74
        b += box(500, y, 390, 64, col, 10) + text(516, y + 26, n[L], 13, 800, C[col][1], anchor='start') + text(516, y + 48, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


FIGS.update({'v6-ch14-types': v6_ch14_types, 'v6-ch14-life': v6_ch14_life, 'v6-ch14-cia': v6_ch14_cia, 'v6-ch14-ir': v6_ch14_ir, 'v6-ch14-heat': v6_ch14_heat})


# ---------------------------------------------------------------- Chapter 15: printers and print fleet
def v6_ch15_types(L):
    title = T('Kinds of printing device', 'Tipos de equipamento de impressão', 'Tipos de equipo de impresión')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Laser printer', 'Impressora a laser', 'Impresora láser'), T('fast, low cost per page,\ngood for offices;\ntoner and drum', 'rápida, baixo custo por\npágina, boa para escritórios;\ntoner e cilindro', 'rápida, bajo coste por\npágina, buena para oficinas;\ntóner y tambor')),
             ('violet', T('Multifunction (MFP)', 'Multifuncional (MFP)', 'Multifunción (MFP)'), T('print, copy, scan, fax;\nhas storage and a network\nstack: manage like a PC', 'imprime, copia, digitaliza;\ntem armazenamento e rede:\ngerencie como um PC', 'imprime, copia, escanea;\ntiene almacenamiento y red:\ngestiónela como un PC')),
             ('green', T('Inkjet', 'Jato de tinta', 'Inyección de tinta'), T('good colour, low energy;\nbusiness models with ink\ntanks; can dry if unused', 'boas cores, pouca energia;\nmodelos com tanque de tinta;\npode secar se não usar', 'buen color, poca energía;\nmodelos con depósito de\ntinta; se seca sin uso')),
             ('amber', T('Thermal and label', 'Térmica e de etiquetas', 'Térmica y de etiquetas'), T('receipts, labels, wristbands,\nshipping; heat instead\nof ink; ribbons, rolls', 'cupons, etiquetas, pulseiras,\nenvios; calor no lugar\nda tinta; fitas, bobinas', 'tiques, etiquetas, pulseras,\nenvíos; calor en lugar\nde tinta; cintas, rollos')),
             ('rose', T('Large format', 'Grande formato', 'Gran formato'), T('plans, posters, maps;\nspecialist media\nand support', 'plantas, cartazes, mapas;\nmídias e suporte\nespecializados', 'planos, carteles, mapas;\nsoportes y asistencia\nespecializados')),
             ('slate', T('Personal desktop', 'Pessoal de mesa', 'Personal de escritorio'), T('convenient, but the\nhighest cost per page and\nhardest to manage', 'prática, mas com o maior\ncusto por página e a\nmais difícil de gerir', 'cómoda, pero con el mayor\ncoste por página y la\nmás difícil de gestionar'))]
    b = _grid6(b, items, L, hh=150, dy=84)
    b += text(W / 2, 404, T('Fewer models and fewer devices make support, supplies and security simpler.', 'Menos modelos e menos equipamentos simplificam suporte, suprimentos e segurança.', 'Menos modelos y menos equipos simplifican el soporte, los consumibles y la seguridad.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch15_paths(L):
    title = T('Ways a print job reaches paper', 'Caminhos de um trabalho de impressão até o papel', 'Caminos de un trabajo de impresión hasta el papel')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Direct IP', 'IP direto', 'IP directo'), T('each computer sends straight to the printer; simple, but drivers and settings live on every device', 'cada computador envia direto para a impressora; simples, mas drivers e ajustes ficam em cada máquina', 'cada equipo envía directamente a la impresora; sencillo, pero controladores y ajustes están en cada equipo')),
            ('violet', T('Print server', 'Servidor de impressão', 'Servidor de impresión'), T('queues on a central server; one place for drivers, permissions and logs; the server must stay up', 'filas num servidor central; um só lugar para drivers, permissões e logs; o servidor precisa ficar no ar', 'colas en un servidor central; un solo lugar para controladores, permisos y registros; debe estar activo')),
            ('green', T('Cloud print', 'Impressão na nuvem', 'Impresión en la nube'), T('a cloud service holds the queues; no local server; needs connectivity and identity integration', 'um serviço de nuvem guarda as filas; sem servidor local; exige conectividade e integração de identidade', 'un servicio en la nube guarda las colas; sin servidor local; requiere conectividad e integración de identidad')),
            ('amber', T('Pull (follow-me) printing', 'Impressão segura (pull)', 'Impresión segura (pull)'), T('jobs wait until the user signs in at any device with a badge or PIN, then print', 'os trabalhos esperam até o usuário se identificar em qualquer equipamento com crachá ou PIN', 'los trabajos esperan hasta que el usuario se identifica en cualquier equipo con tarjeta o PIN')),
            ('slate', T('Driverless (IPP Everywhere, Mopria, AirPrint)', 'Sem driver (IPP Everywhere, Mopria, AirPrint)', 'Sin controlador (IPP Everywhere, Mopria, AirPrint)'), T('standard protocol lets laptops and phones print without vendor drivers', 'protocolo padrão permite imprimir de notebooks e celulares sem drivers do fabricante', 'un protocolo estándar permite imprimir desde portátiles y móviles sin controladores del fabricante'))]
    b = _rows6(b, rows, L, y0=52, step=62)
    return svg(W, H, b, title)


def v6_ch15_pull(L):
    title = T('Pull printing: nothing waits on the tray', 'Impressão segura: nada fica esperando na bandeja', 'Impresión segura: nada espera en la bandeja')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Print', 'Imprimir', 'Imprimir'), T('user sends the\njob to one\nsecure queue', 'usuário envia\npara uma fila\nsegura única', 'el usuario envía\na una cola\nsegura única')),
             ('violet', T('Hold', 'Reter', 'Retener'), T('job waits,\nencrypted, for\na set time', 'trabalho espera,\ncriptografado, por\num tempo definido', 'el trabajo espera,\ncifrado, un\ntiempo fijado')),
             ('amber', T('Identify', 'Identificar', 'Identificarse'), T('badge, PIN or\nphone at any\nfleet device', 'crachá, PIN ou\ncelular em qualquer\nequipamento', 'tarjeta, PIN o\nmóvil en cualquier\nequipo')),
             ('green', T('Release', 'Liberar', 'Liberar'), T('chosen jobs\nprint while\nthe user waits', 'trabalhos escolhidos\nsaem com o\nusuário presente', 'los trabajos elegidos\nsalen con el\nusuario delante')),
             ('slate', T('Expire', 'Expirar', 'Caducar'), T('unreleased jobs\nare deleted:\nless waste', 'trabalhos não\nliberados são\napagados: menos\ndesperdício', 'los no liberados\nse borran:\nmenos desperdicio'))]
    b = _flow6(b, steps, L, h=200)
    b += text(W / 2, 300, T('Confidential pages are never left on a tray, and forgotten jobs are never printed.', 'Páginas confidenciais nunca ficam na bandeja, e trabalhos esquecidos nunca são impressos.', 'Las páginas confidenciales nunca quedan en la bandeja y los trabajos olvidados nunca se imprimen.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch15_mps(L):
    title = T('What a managed print contract usually covers', 'O que um contrato de impressão gerenciada costuma cobrir', 'Qué suele cubrir un contrato de impresión gestionada')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Devices', 'Equipamentos', 'Equipos'), T('supply, install,\nreplace at end of\nlife; agreed models', 'fornecer, instalar,\nsubstituir no fim\nda vida; modelos\nacordados', 'suministrar, instalar,\nsustituir al final\nde su vida; modelos\nacordados')),
             ('green', T('Supplies', 'Suprimentos', 'Consumibles'), T('toner, drums, parts;\nautomatic reorder\nfrom device alerts', 'toner, cilindros,\npeças; reposição\nautomática pelos\nalertas', 'tóner, tambores,\npiezas; reposición\nautomática por\nalertas')),
             ('amber', T('Service', 'Serviço', 'Servicio'), T('repairs, response and\nfix times, preventive\nmaintenance', 'reparos, tempos de\natendimento e solução,\nmanutenção preventiva', 'reparaciones, tiempos\nde respuesta y solución,\nmantenimiento preventivo')),
             ('violet', T('Software and security', 'Software e segurança', 'Software y seguridad'), T('print management,\nfirmware updates,\ndisk wiping', 'gestão de impressão,\natualização de\nfirmware, apagamento\nde disco', 'gestión de impresión,\nactualización de\nfirmware, borrado\nde disco')),
             ('rose', T('Price', 'Preço', 'Precio'), T('cost per page (mono,\ncolour), minimum\nvolume, extras', 'custo por página\n(mono, cor), volume\nmínimo, extras', 'coste por página\n(mono, color), volumen\nmínimo, extras')),
             ('slate', T('Reporting and exit', 'Relatórios e saída', 'Informes y salida'), T('usage, SLA reports,\ndata return and\ndevice removal', 'uso, relatórios de\nSLA, devolução de\ndados e retirada', 'uso, informes de\nSLA, devolución de\ndatos y retirada'))]
    b = _grid6(b, items, L, hh=150, dy=84)
    b += text(W / 2, 416, T('Read the exclusions: paper, staples, misuse, moves and colour pages are often extra.', 'Leia as exclusões: papel, grampos, mau uso, mudanças e páginas coloridas costumam ser cobrados à parte.', 'Lea las exclusiones: papel, grapas, mal uso, traslados y páginas en color suelen cobrarse aparte.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch15_sec(L):
    title = T('Securing a printer', 'Protegendo uma impressora', 'Proteger una impresora')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', T('Admin access', 'Acesso administrativo', 'Acceso de administración'), T('change default passwords; restrict the web console to IT networks; named admin accounts', 'trocar as senhas padrão; restringir o console web às redes da TI; contas de administrador nominais', 'cambiar las contraseñas por defecto; limitar la consola web a redes de TI; cuentas nominativas')),
            ('amber', T('Firmware and services', 'Firmware e serviços', 'Firmware y servicios'), T('update firmware through change enablement; disable unused protocols (old SNMP, FTP, Telnet)', 'atualizar o firmware pela habilitação de mudanças; desligar protocolos sem uso (SNMP antigo, FTP, Telnet)', 'actualizar el firmware mediante cambios; desactivar protocolos sin uso (SNMP antiguo, FTP, Telnet)')),
            ('blue', T('Network', 'Rede', 'Red'), T('separate printer network segment; encrypted printing (IPPS) and secure scan destinations', 'segmento de rede separado; impressão criptografada (IPPS) e destinos de digitalização seguros', 'segmento de red separado; impresión cifrada (IPPS) y destinos de escaneo seguros')),
            ('violet', T('Data on the device', 'Dados no equipamento', 'Datos en el equipo'), T('encrypt storage; wipe it with evidence before repair, return or sale', 'criptografar o armazenamento; apagá-lo com evidência antes de reparo, devolução ou venda', 'cifrar el almacenamiento; borrarlo con pruebas antes de reparar, devolver o vender')),
            ('green', T('Documents', 'Documentos', 'Documentos'), T('pull printing; scan-to-email limited to internal addresses; logs kept per LGPD', 'impressão segura (pull); digitalizar para e-mail só para endereços internos; logs conforme a LGPD', 'impresión segura (pull); escanear a correo solo a direcciones internas; registros según la LGPD'))]
    b = _rows6(b, rows, L, y0=52, step=66)
    b += text(W / 2, 400, T('A networked MFP is a computer with a scanner attached: manage it like one.', 'Uma multifuncional em rede é um computador com um scanner: gerencie como tal.', 'Una multifunción en red es un ordenador con un escáner: gestiónela como tal.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch15-types': v6_ch15_types, 'v6-ch15-paths': v6_ch15_paths, 'v6-ch15-pull': v6_ch15_pull, 'v6-ch15-mps': v6_ch15_mps, 'v6-ch15-sec': v6_ch15_sec})


# ---------------------------------------------------------------- Chapter 16: end-user devices and field services
def v6_ch16_life(L):
    title = T('The end-user device lifecycle', 'O ciclo de vida dos dispositivos dos usuários', 'El ciclo de vida de los dispositivos de usuario')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    import math
    steps = [('slate', T('Plan', 'Planejar', 'Planificar'), T('personas,\nstandards', 'perfis,\npadrões', 'perfiles,\nestándares')),
             ('blue', T('Procure', 'Adquirir', 'Adquirir'), T('catalogue,\nlead times', 'catálogo,\nprazos', 'catálogo,\nplazos')),
             ('violet', T('Provision', 'Provisionar', 'Aprovisionar'), T('zero-touch\nenrolment', 'registro\nautomático', 'registro\nautomático')),
             ('green', T('Deploy', 'Entregar', 'Entregar'), T('handover,\ndata, training', 'entrega,\ndados, orientação', 'entrega,\ndatos, formación')),
             ('amber', T('Support', 'Suportar', 'Dar soporte'), T('incidents,\nrepairs, warranty', 'incidentes,\nreparos, garantia', 'incidentes,\nreparaciones, garantía')),
             ('rose', T('Refresh', 'Renovar', 'Renovar'), T('by health,\nnot only age', 'pela saúde,\nnão só idade', 'por salud,\nno solo edad')),
             ('slate', T('Retire', 'Desativar', 'Retirar'), T('wipe, reuse,\nrecycle', 'apagar, reusar,\nreciclar', 'borrar, reutilizar,\nreciclar'))]
    cx, cy, rr = 460, 250, 160
    n = len(steps)
    pts = []
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        pts.append((cx + rr * 1.55 * math.cos(a), cy + rr * math.sin(a)))
    for i, (col, nm, d) in enumerate(steps):
        x, y = pts[i]
        b += box(x - 85, y - 40, 170, 80, col, 12) + text(x, y - 12, nm[L], 13, 800, C[col][1]) + text(x, y + 10, d[L], 10, 700, INK)
    for i in range(n):
        x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1; dist = math.hypot(dx, dy)
        ux, uy = dx / dist, dy / dist
        b += arrow(x1 + ux * 95, y1 + uy * 48, x2 - ux * 95, y2 - uy * 48)
    b += text(cx, cy - 6, T('Records follow the device', 'O registro acompanha o dispositivo', 'El registro sigue al dispositivo')[L], 12, 800, MUTED)
    b += text(cx, cy + 14, T('asset, user, warranty, health', 'ativo, usuário, garantia, saúde', 'activo, usuario, garantía, salud')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch16_personas(L):
    title = T('Device personas: match the kit to the work', 'Perfis de dispositivo: o equipamento certo para cada trabalho', 'Perfiles de dispositivo: el equipo adecuado para cada trabajo')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Office worker', 'Escritório', 'Oficina'), T('standard laptop, dock,\nmonitor, headset;\nmostly cloud apps', 'notebook padrão, dock,\nmonitor, headset;\nmais apps em nuvem', 'portátil estándar, base,\nmonitor, auriculares;\nsobre todo apps en la nube')),
             ('green', T('Field worker', 'Campo', 'Campo'), T('rugged tablet or phone,\noffline apps, long\nbattery, mobile data', 'tablet ou celular robusto,\napps offline, bateria\nlonga, dados móveis', 'tableta o móvil robusto,\napps sin conexión, batería\nlarga, datos móviles')),
             ('violet', T('Power user', 'Usuário avançado', 'Usuario avanzado'), T('more memory and GPU:\nengineering, data,\ndesign, video', 'mais memória e GPU:\nengenharia, dados,\ndesign, vídeo', 'más memoria y GPU:\ningeniería, datos,\ndiseño, vídeo')),
             ('amber', T('Shared or kiosk', 'Compartilhado ou quiosque', 'Compartido o quiosco'), T('locked-down device,\nquick sign-in, no\nlocal data', 'dispositivo travado,\nlogin rápido, sem\ndados locais', 'dispositivo bloqueado,\ninicio rápido, sin\ndatos locales')),
             ('rose', T('Front-line retail', 'Linha de frente', 'Primera línea'), T('handheld scanner or\nshared phone per shift;\nsingle-app mode', 'coletor ou celular\ncompartilhado por turno;\nmodo de app único', 'lector o móvil\ncompartido por turno;\nmodo de una sola app')),
             ('slate', T('Contractor or BYOD', 'Prestador ou BYOD', 'Contratista o BYOD'), T('own device with app\nprotection or virtual\ndesktop', 'aparelho próprio com\nproteção de apps ou\ndesktop virtual', 'dispositivo propio con\nprotección de apps o\nescritorio virtual'))]
    b = _grid6(b, items, L, hh=150, dy=84)
    b += text(W / 2, 404, T('A few personas, each with a standard bundle, make buying, building and supporting predictable.', 'Poucos perfis, cada um com um pacote padrão, tornam previsíveis a compra, a montagem e o suporte.', 'Pocos perfiles, cada uno con un paquete estándar, hacen previsibles la compra, la preparación y el soporte.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch16_dispatch(L):
    title = T('Remote first, then the right visit', 'Remoto primeiro, depois a visita certa', 'Remoto primero, después la visita adecuada')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Diagnose remotely', 'Diagnosticar remoto', 'Diagnosticar en remoto'), T('remote tools,\nhealth data,\nguided checks', 'ferramentas remotas,\ndados de saúde,\ntestes guiados', 'herramientas remotas,\ndatos de salud,\npruebas guiadas')),
             ('green', T('Fix or swap', 'Corrigir ou trocar', 'Corregir o cambiar'), T('remote fix, or\nswap from the\nlocal spare pool', 'correção remota,\nou troca pelo\nestoque local', 'corrección remota,\no cambio desde\nla reserva local')),
             ('violet', T('Plan the visit', 'Planejar a visita', 'Planificar la visita'), T('skills, parts,\naccess, user\navailability', 'habilidades, peças,\nacesso, usuário\ndisponível', 'habilidades, piezas,\nacceso, usuario\ndisponible')),
             ('amber', T('Route and dispatch', 'Rotear e despachar', 'Enrutar y despachar'), T('group nearby jobs,\nmobile work order,\nETA to the user', 'agrupar chamados\npróximos, ordem no\ncelular, previsão', 'agrupar avisos\ncercanos, orden en\nel móvil, hora prevista')),
             ('slate', T('Fix and close', 'Corrigir e fechar', 'Reparar y cerrar'), T('confirm with user,\nupdate asset\nand knowledge', 'confirmar com o\nusuário, atualizar\nativo e conhecimento', 'confirmar con el\nusuario, actualizar\nactivo y conocimiento'))]
    b = _flow6(b, steps, L, h=200)
    b += text(W / 2, 300, T('The most expensive visit is the second one: arrive with the right part and the right skills.', 'A visita mais cara é a segunda: chegue com a peça certa e as habilidades certas.', 'La visita más cara es la segunda: llegue con la pieza y las habilidades adecuadas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch16_tiers(L):
    title = T('Support models by location', 'Modelos de suporte por localidade', 'Modelos de soporte por ubicación')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('Head office or large site', 'Sede ou unidade grande', 'Sede o centro grande'), T('walk-up tech bar, on-site technicians, spare pool, same-day swaps', 'balcão de atendimento presencial, técnicos no local, estoque de reserva, troca no mesmo dia', 'mostrador presencial, técnicos en el sitio, reserva de equipos, cambios el mismo día')),
            ('blue', T('Regional site', 'Unidade regional', 'Centro regional'), T('scheduled visits, small spare pool, local key user, next-day repair', 'visitas programadas, pequeno estoque, usuário-chave local, reparo no dia seguinte', 'visitas programadas, pequeña reserva, usuario clave local, reparación al día siguiente')),
            ('amber', T('Remote site', 'Unidade remota', 'Centro remoto'), T('swap by courier, rugged devices, offline-capable apps, satellite or 4G backup link', 'troca por transportadora, equipamentos robustos, apps offline, link reserva por satélite ou 4G', 'cambio por mensajería, equipos robustos, apps sin conexión, enlace de respaldo satélite o 4G')),
            ('violet', T('Home worker', 'Trabalho em casa', 'Teletrabajo'), T('remote support, advance replacement by courier, self-service guides', 'suporte remoto, troca antecipada por transportadora, guias de autoatendimento', 'soporte remoto, sustitución anticipada por mensajería, guías de autoservicio')),
            ('slate', T('Partner or smart hands', 'Parceiro local', 'Socio local'), T('contracted local technicians follow your runbooks for simple tasks', 'técnicos locais contratados seguem seus runbooks em tarefas simples', 'técnicos locales contratados siguen sus runbooks en tareas sencillas'))]
    b = _rows6(b, rows, L, y0=52, step=62)
    return svg(W, H, b, title)


def v6_ch16_dex(L):
    title = T('Measuring the device experience', 'Medindo a experiência com os dispositivos', 'Medir la experiencia con los dispositivos')[L]
    W, H = 920, 424; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Performance', 'Desempenho', 'Rendimiento'), T('boot and sign-in time,\napp start time,\nCPU and memory pressure', 'tempo de inicialização\ne login, abertura de apps,\npressão de CPU e memória', 'tiempo de arranque e\ninicio de sesión, apertura\nde apps, presión de CPU')),
             ('rose', T('Reliability', 'Confiabilidade', 'Fiabilidad'), T('crashes, app hangs,\nblue screens,\nunexpected restarts', 'travamentos, apps\ncongelados, telas azuis,\nreinícios inesperados', 'bloqueos, apps\ncolgadas, pantallas azules,\nreinicios inesperados')),
             ('green', T('Hardware health', 'Saúde do hardware', 'Salud del hardware'), T('battery capacity,\ndisk health and space,\nage, warranty', 'capacidade da bateria,\nsaúde e espaço do disco,\nidade, garantia', 'capacidad de batería,\nsalud y espacio del disco,\nedad, garantía')),
             ('amber', T('Connectivity', 'Conectividade', 'Conectividad'), T('Wi-Fi quality,\nVPN drops,\ncall quality', 'qualidade do Wi-Fi,\nquedas de VPN,\nqualidade das chamadas', 'calidad del wifi,\ncaídas de VPN,\ncalidad de llamadas')),
             ('violet', T('Compliance', 'Conformidade', 'Cumplimiento'), T('patches, encryption,\nprotection active,\nsupported OS', 'atualizações, criptografia,\nproteção ativa,\nsistema suportado', 'parches, cifrado,\nprotección activa,\nsistema con soporte')),
             ('slate', T('Sentiment', 'Percepção', 'Percepción'), T('short surveys, tickets\nper device, what\nusers say', 'pesquisas curtas,\nchamados por aparelho,\no que os usuários dizem', 'encuestas breves,\ntickets por equipo,\nlo que dicen los usuarios'))]
    b = _grid6(b, items, L, hh=150, dy=84)
    b += text(W / 2, 408, T('Fix problems before users call: the best ticket is the one nobody had to open.', 'Corrija problemas antes que os usuários liguem: o melhor chamado é o que ninguém precisou abrir.', 'Corrija los problemas antes de que llamen los usuarios: el mejor ticket es el que nadie tuvo que abrir.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch16-life': v6_ch16_life, 'v6-ch16-personas': v6_ch16_personas, 'v6-ch16-dispatch': v6_ch16_dispatch, 'v6-ch16-tiers': v6_ch16_tiers, 'v6-ch16-dex': v6_ch16_dex})


# ---------------------------------------------------------------- Chapter 17: ITSM tools, workflows and integrations
def v6_ch17_caps(L):
    title = T('What an ITSM platform usually provides', 'O que uma plataforma de ITSM costuma oferecer', 'Qué suele ofrecer una plataforma de ITSM')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Records and workflow', 'Registros e fluxos', 'Registros y flujos'), T('incidents, requests,\nproblems, changes;\nstates, rules, approvals', 'incidentes, solicitações,\nproblemas, mudanças;\nestados, regras, aprovações', 'incidentes, solicitudes,\nproblemas, cambios;\nestados, reglas, aprobaciones')),
             ('green', T('Portal and catalogue', 'Portal e catálogo', 'Portal y catálogo'), T('self-service, request\nforms, status, chat\nand virtual agent', 'autoatendimento,\nformulários, status,\nchat e agente virtual', 'autoservicio,\nformularios, estado,\nchat y agente virtual')),
             ('violet', T('Knowledge', 'Conhecimento', 'Conocimiento'), T('articles, search,\nfeedback, linked\nto tickets', 'artigos, busca,\navaliação, ligados\naos chamados', 'artículos, búsqueda,\nvaloración, ligados\na los tickets')),
             ('amber', T('CMDB and assets', 'CMDB e ativos', 'CMDB y activos'), T('CIs, relationships,\nlicences, discovery\nconnectors', 'ICs, relacionamentos,\nlicenças, conectores\nde descoberta', 'CI, relaciones,\nlicencias, conectores\nde descubrimiento')),
             ('rose', T('SLAs and reporting', 'SLAs e relatórios', 'SLA e informes'), T('timers, targets,\ndashboards,\nanalytics', 'cronômetros, metas,\npainéis,\nanálises', 'temporizadores,\nobjetivos, paneles,\nanálisis')),
             ('slate', T('Automation and APIs', 'Automação e APIs', 'Automatización y API'), T('rules, scripts,\nintegrations,\nAI assistance', 'regras, scripts,\nintegrações,\nassistência de IA', 'reglas, scripts,\nintegraciones,\nasistencia de IA'))]
    b = _grid6(b, items, L, hh=150, dy=84)
    b += text(W / 2, 404, T('Start from the practices and value streams you need, then match features, not the other way round.', 'Comece pelas práticas e cadeias de valor de que precisa e depois compare funcionalidades, não o contrário.', 'Empiece por las prácticas y flujos de valor que necesita y luego compare funciones, no al revés.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch17_states(L):
    title = T('A simple incident workflow', 'Um fluxo simples de incidente', 'Un flujo sencillo de incidente')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    pos = {'new': (90, 110), 'assigned': (260, 110), 'progress': (450, 110), 'resolved': (650, 110), 'closed': (830, 110), 'hold': (450, 260), 'reopened': (650, 260)}
    lab = {'new': T('New', 'Novo', 'Nuevo'), 'assigned': T('Assigned', 'Atribuído', 'Asignado'), 'progress': T('In progress', 'Em andamento', 'En curso'), 'resolved': T('Resolved', 'Resolvido', 'Resuelto'), 'closed': T('Closed', 'Fechado', 'Cerrado'), 'hold': T('On hold', 'Em espera', 'En espera'), 'reopened': T('Reopened', 'Reaberto', 'Reabierto')}
    col = {'new': 'slate', 'assigned': 'blue', 'progress': 'violet', 'resolved': 'green', 'closed': 'slate', 'hold': 'amber', 'reopened': 'rose'}
    for k, (x, y) in pos.items():
        b += box(x - 70, y - 26, 140, 52, col[k], 12) + text(x, y + 6, lab[k][L], 13, 800, C[col[k]][1])
    for a, c in [('new', 'assigned'), ('assigned', 'progress'), ('progress', 'resolved'), ('resolved', 'closed')]:
        (x1, y1), (x2, y2) = pos[a], pos[c]
        b += arrow(x1 + 70, y1, x2 - 70, y2)
    b += arrow(430, 136, 430, 234) + arrow(470, 234, 470, 136)
    b += arrow(650, 136, 650, 234) + arrow(580, 260, 520, 145)
    b += text(W / 2, 330, T('Each transition can trigger rules: notify the user, start or pause the SLA clock, ask for confirmation.', 'Cada transição pode disparar regras: avisar o usuário, iniciar ou pausar o relógio do SLA, pedir confirmação.', 'Cada transición puede activar reglas: avisar al usuario, iniciar o pausar el reloj del SLA, pedir confirmación.')[L], 11, 700, MUTED, wrapn=120)
    b += text(W / 2, 352, T('Keep states few and meaningful; every extra state is a place for tickets to get lost.', 'Mantenha poucos estados e com significado; cada estado a mais é um lugar onde chamados se perdem.', 'Mantenga pocos estados y con sentido; cada estado extra es un lugar donde se pierden tickets.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch17_hub(L):
    title = T('The ITSM platform as an integration hub', 'A plataforma de ITSM como centro de integrações', 'La plataforma de ITSM como centro de integraciones')[L]
    W, H = 920, 496; b = text(W / 2, 30, title, 19, 700)
    import math
    cx, cy = 460, 250
    b += box(cx - 110, cy - 40, 220, 80, 'blue', 14) + text(cx, cy - 6, T('ITSM platform', 'Plataforma de ITSM', 'Plataforma de ITSM')[L], 15, 800, C['blue'][1]) + text(cx, cy + 18, T('records, workflow, data', 'registros, fluxos, dados', 'registros, flujos, datos')[L], 11, 700, INK)
    spokes = [('rose', T('Monitoring', 'Monitoramento', 'Supervisión'), T('alerts → incidents', 'alertas → incidentes', 'alertas → incidentes')),
              ('amber', T('Discovery and MDM', 'Descoberta e MDM', 'Descubrimiento y MDM'), T('devices → CMDB', 'dispositivos → CMDB', 'dispositivos → CMDB')),
              ('green', T('HR system', 'Sistema de RH', 'Sistema de RR. HH.'), T('joiners, movers, leavers', 'admissões, mudanças, saídas', 'altas, cambios, bajas')),
              ('violet', T('Identity', 'Identidade', 'Identidad'), T('accounts, groups, access', 'contas, grupos, acessos', 'cuentas, grupos, accesos')),
              ('blue', T('DevOps pipelines', 'Pipelines DevOps', 'Pipelines DevOps'), T('deployments → changes', 'implantações → mudanças', 'despliegues → cambios')),
              ('slate', T('Chat and email', 'Chat e e-mail', 'Chat y correo'), T('conversations → tickets', 'conversas → chamados', 'conversaciones → tickets')),
              ('amber', T('Suppliers', 'Fornecedores', 'Proveedores'), T('ticket exchange', 'troca de chamados', 'intercambio de tickets')),
              ('green', T('Finance and purchasing', 'Financeiro e compras', 'Finanzas y compras'), T('orders, costs, invoices', 'pedidos, custos, faturas', 'pedidos, costes, facturas'))]
    for i, (col, n, d) in enumerate(spokes):
        a = -math.pi / 2 + 2 * math.pi * i / len(spokes)
        x, y = cx + 340 * math.cos(a), cy + 170 * math.sin(a)
        b += box(x - 105, y - 30, 210, 60, col, 10) + text(x, y - 6, n[L], 12, 800, C[col][1]) + text(x, y + 14, d[L], 10, 700, INK)
        sx, sy = cx + 112 * math.cos(a), cy + 42 * math.sin(a)
        ex, ey = x - 100 * math.cos(a), y - 30 * math.sin(a)
        b += f'<line x1="{sx:.0f}" y1="{sy:.0f}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{LINE}" stroke-width="2"/>'
    b += text(W / 2, 482, T('One trusted source per piece of data; the platform connects, it does not copy everything.', 'Uma fonte confiável para cada dado; a plataforma conecta, não copia tudo.', 'Una fuente fiable para cada dato; la plataforma conecta, no lo copia todo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch17_auto(L):
    title = T('Levels of automation in a workflow', 'Níveis de automação num fluxo', 'Niveles de automatización en un flujo')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('Manual', 'Manual', 'Manual'), T('people do every step; the tool only records it', 'as pessoas fazem cada passo; a ferramenta só registra', 'las personas hacen cada paso; la herramienta solo lo registra')),
            ('blue', T('   Assisted', '   Assistido', '   Asistido'), T('the tool suggests: category, assignment group, knowledge article, draft reply', 'a ferramenta sugere: categoria, grupo, artigo de conhecimento, rascunho de resposta', 'la herramienta sugiere: categoría, grupo, artículo, borrador de respuesta')),
            ('violet', T('   Partly automated', '   Parcialmente automatizado', '   Parcialmente automatizado'), T('routine steps run alone; people approve and handle exceptions', 'passos de rotina rodam sozinhos; pessoas aprovam e tratam exceções', 'los pasos rutinarios se ejecutan solos; las personas aprueban y tratan excepciones')),
            ('green', T('   Fully automated', '   Totalmente automatizado', '   Totalmente automatizado'), T('end to end without people: password reset, standard access, licence assignment', 'de ponta a ponta sem pessoas: troca de senha, acessos padrão, atribuição de licença', 'de extremo a extremo sin personas: cambio de contraseña, accesos estándar, licencias')),
            ('amber', T('Always', 'Sempre', 'Siempre'), T('simplify first, log every automated action, measure, and keep a human route for exceptions', 'simplifique antes, registre cada ação automática, meça, e mantenha um caminho humano para exceções', 'simplifique antes, registre cada acción automática, mida y mantenga una vía humana para excepciones'))]
    b = _rows6(b, rows, L, y0=52, step=62)
    return svg(W, H, b, title)


def v6_ch17_select(L):
    title = T('Choosing and implementing a tool', 'Escolhendo e implantando uma ferramenta', 'Elegir e implantar una herramienta')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Understand', 'Entender', 'Entender'), T('value streams,\npractices, pain\npoints, data', 'cadeias de valor,\npráticas, dores,\ndados', 'flujos de valor,\nprácticas, puntos\nde dolor, datos')),
             ('blue', T('Require', 'Requisitar', 'Requerir'), T('must-haves,\nintegrations,\nLGPD, budget', 'obrigatórios,\nintegrações,\nLGPD, orçamento', 'imprescindibles,\nintegraciones,\nLGPD, presupuesto')),
             ('violet', T('Try', 'Experimentar', 'Probar'), T('demos with\nyour scenarios,\npilot, references', 'demonstrações com\nseus cenários,\npiloto, referências', 'demostraciones con\nsus escenarios,\npiloto, referencias')),
             ('green', T('Configure', 'Configurar', 'Configurar'), T('adopt standard\nfeatures; adapt\nonly with reason', 'adotar recursos\npadrão; adaptar\nsó com motivo', 'adoptar funciones\nestándar; adaptar\nsolo con motivo')),
             ('amber', T('Migrate and launch', 'Migrar e lançar', 'Migrar y lanzar'), T('clean data,\nphased roll-out,\ntraining, measure', 'dados limpos,\nimplantação em fases,\ntreinamento, medição', 'datos limpios,\ndespliegue por fases,\nformación, medición'))]
    b = _flow6(b, steps, L, h=200)
    b += text(W / 2, 300, T('A tool amplifies the way you work: fix the process first, or you will automate the mess.', 'Uma ferramenta amplifica o seu jeito de trabalhar: corrija o processo antes, ou vai automatizar a bagunça.', 'Una herramienta amplifica su forma de trabajar: corrija el proceso antes o automatizará el desorden.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch17-caps': v6_ch17_caps, 'v6-ch17-states': v6_ch17_states, 'v6-ch17-hub': v6_ch17_hub, 'v6-ch17-auto': v6_ch17_auto, 'v6-ch17-select': v6_ch17_select})


# ---------------------------------------------------------------- Chapter 18: measurement, reporting and continual improvement
def v6_ch18_tree(L):
    title = T('From goals to measures', 'Dos objetivos às medidas', 'De los objetivos a las medidas')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(260, 52, 400, 60, 'green', 12) + text(460, 76, T('Goal', 'Objetivo', 'Objetivo')[L], 12, 800, C['green'][1]) + text(460, 98, T('members get authorizations quickly and reliably', 'beneficiários recebem autorizações com rapidez e confiança', 'los asegurados reciben autorizaciones rápidas y fiables')[L], 11, 700, INK)
    csfs = [(170, T('Authorization service\nis available', 'O serviço de autorização\nestá disponível', 'El servicio de autorización\nestá disponible')), (460, T('Problems are fixed\nat the cause', 'Problemas são resolvidos\nna causa', 'Los problemas se resuelven\nen su causa')), (750, T('Users get help\nfirst time', 'Usuários recebem ajuda\nna primeira vez', 'Los usuarios reciben ayuda\na la primera'))]
    for x, n in csfs:
        b += arrow(460, 112, x, 150) + box(x - 130, 150, 260, 66, 'blue', 10) + text(x, 168, T('Critical success factor', 'Fator crítico de sucesso', 'Factor crítico de éxito')[L], 10, 800, C['blue'][1]) + text(x, 190, n[L], 11, 700, INK)
    kpis = [(170, T('KPI: availability in\nclinic hours ≥ 99.8%', 'KPI: disponibilidade no\nhorário das clínicas ≥ 99,8%', 'KPI: disponibilidad en\nhorario de clínicas ≥ 99,8 %')), (460, T('KPI: repeat incidents\ndown 30% this year', 'KPI: incidentes repetidos\n30% menores no ano', 'KPI: incidentes repetidos\n30 % menos este año')), (750, T('KPI: fixed at first contact\nand still fixed after 7 days', 'KPI: resolvido no primeiro\ncontato e ainda resolvido em 7 dias', 'KPI: resuelto en el primer\ncontacto y aún resuelto a 7 días'))]
    for x, n in kpis:
        b += arrow(x, 216, x, 246) + box(x - 130, 246, 260, 66, 'violet', 10) + text(x, 270, n[L], 11, 800, C['violet'][1])
    mets = [(170, T('minutes down, synthetic\ntests, clinic calendar', 'minutos fora, testes\nsintéticos, agenda das clínicas', 'minutos caídos, pruebas\nsintéticas, horario de clínicas')), (460, T('incidents linked\nto known problems', 'incidentes ligados a\nproblemas conhecidos', 'incidentes vinculados a\nproblemas conocidos')), (750, T('tickets, contacts,\nreopens within 7 days', 'chamados, contatos,\nreaberturas em 7 dias', 'tickets, contactos,\nreaperturas en 7 días'))]
    for x, n in mets:
        b += arrow(x, 312, x, 340) + box(x - 130, 340, 260, 56, 'slate', 10) + text(x, 360, T('Metrics', 'Métricas', 'Métricas')[L], 10, 800, C['slate'][1]) + text(x, 380, n[L], 10, 700, INK)
    b += text(W / 2, 418, T('Every measure should trace back to a goal someone cares about.', 'Toda medida deve levar de volta a um objetivo que importa para alguém.', 'Toda medida debe remontar a un objetivo que le importa a alguien.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch18_types(L):
    title = T('Kinds of measure, and why you need several', 'Tipos de medida, e por que você precisa de vários', 'Tipos de medida y por qué necesita varios')[L]
    W, H = 920, 424; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Output', 'Saída', 'Salida'), T('what was produced:\ntickets closed,\nchanges deployed', 'o que foi produzido:\nchamados fechados,\nmudanças implantadas', 'lo que se produjo:\ntickets cerrados,\ncambios desplegados')),
             ('green', T('Outcome', 'Resultado', 'Resultado'), T('what changed for users:\nbookings completed,\ntime saved', 'o que mudou para os usuários:\nautorizações concluídas,\ntempo economizado', 'qué cambió para los usuarios:\nautorizaciones completadas,\ntiempo ahorrado')),
             ('violet', T('Experience', 'Experiência', 'Experiencia'), T('how it felt:\nsatisfaction, effort,\ncomments', 'como foi a sensação:\nsatisfação, esforço,\ncomentários', 'cómo se sintió:\nsatisfacción, esfuerzo,\ncomentarios')),
             ('amber', T('Leading', 'Antecedente', 'Adelantado'), T('predicts the future:\nbacklog growth,\npatch age, disk trend', 'prevê o futuro:\ncrescimento do backlog,\nidade dos patches, tendência', 'anticipa el futuro:\ncrecimiento del backlog,\nedad de parches, tendencia')),
             ('rose', T('Lagging', 'Consequente', 'Retrasado'), T('confirms the past:\noutages last month,\nSLA met last quarter', 'confirma o passado:\nquedas no mês passado,\nSLA do último trimestre', 'confirma el pasado:\ncaídas del mes pasado,\nSLA del último trimestre')),
             ('slate', T('Efficiency vs effectiveness', 'Eficiência e eficácia', 'Eficiencia y eficacia'), T('doing things cheaply\nvs doing the right\nthings well', 'fazer as coisas com\npouco custo vs fazer bem\nas coisas certas', 'hacer las cosas con\npoco coste frente a hacer\nbien lo correcto'))]
    b = _grid6(b, items, L, hh=150, dy=84)
    b += text(W / 2, 408, T('A balanced set stops one number from being improved at the expense of everything else.', 'Um conjunto equilibrado impede que um número melhore à custa de todo o resto.', 'Un conjunto equilibrado evita que un número mejore a costa de todo lo demás.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch18_xmr(L):
    title = T('Reading variation with a control chart', 'Lendo a variação com um gráfico de controle', 'Leer la variación con un gráfico de control')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    vals = [212, 198, 225, 205, 219, 201, 230, 214, 208, 276, 222, 236, 239, 241, 244, 238, 247, 243]
    x0, y0, w, h = 60, 70, 700, 250
    lo, hi = 150, 290
    def Y(v): return y0 + h - (v - lo) / (hi - lo) * h
    mean, ucl, lcl = 212.4, 260.3, 164.6
    for v, col, lab in [(ucl, 'rose', T('upper limit', 'limite superior', 'límite superior')), (mean, 'blue', T('mean', 'média', 'media')), (lcl, 'rose', T('lower limit', 'limite inferior', 'límite inferior'))]:
        b += f'<line x1="{x0}" y1="{Y(v):.0f}" x2="{x0 + w}" y2="{Y(v):.0f}" stroke="{C[col][1]}" stroke-width="2" stroke-dasharray="6 4"/>' + text(x0 + w + 4, Y(v) + 4, lab[L], 10, 800, C[col][1], anchor='start')
    pts = []
    for i, v in enumerate(vals):
        x = x0 + 20 + i * (w - 40) / (len(vals) - 1); pts.append((x, Y(v)))
    b += '<polyline points="' + ' '.join(f'{x:.0f},{y:.0f}' for x, y in pts) + f'" fill="none" stroke="{INK}" stroke-width="2"/>'
    for i, (x, y) in enumerate(pts):
        col = C['rose'][1] if i == 9 else C['amber'][1] if i >= 10 else C['slate'][1]
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="{col}"/>'
    b += text(pts[9][0], pts[9][1] - 14, T('special cause', 'causa especial', 'causa especial')[L], 11, 800, C['rose'][1])
    b += text((pts[12][0] + pts[16][0]) / 2, Y(228), T('a run above the mean: the process changed', 'uma sequência acima da média: o processo mudou', 'una racha sobre la media: el proceso cambió')[L], 11, 800, C['amber'][1])
    b += text(W / 2, 350, T('Points inside the limits are normal noise: don\'t react to each one.', 'Pontos dentro dos limites são ruído normal: não reaja a cada um.', 'Los puntos dentro de los límites son ruido normal: no reaccione a cada uno.')[L], 12, 800, INK)
    b += text(W / 2, 374, T('React to signals: points outside the limits, or long runs on one side.', 'Reaja aos sinais: pontos fora dos limites ou longas sequências de um lado.', 'Reaccione a las señales: puntos fuera de los límites o rachas largas de un lado.')[L], 12, 800, INK)
    return svg(W, H, b, title)


def v6_ch18_audience(L):
    title = T('Reports for different audiences', 'Relatórios para públicos diferentes', 'Informes para públicos distintos')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    rows = [('green', T('Board and executives', 'Diretoria e executivos', 'Consejo y dirección'), T('quarterly, one page: outcomes, risks, trends, decisions needed', 'trimestral, uma página: resultados, riscos, tendências, decisões necessárias', 'trimestral, una página: resultados, riesgos, tendencias, decisiones necesarias')),
            ('blue', T('Customers and service owners', 'Clientes e donos de serviço', 'Clientes y responsables de servicio'), T('monthly service review: agreed targets, experience, actions (chapter 10)', 'revisão mensal: metas acordadas, experiência, ações (capítulo 10)', 'revisión mensual: objetivos acordados, experiencia, acciones (capítulo 10)')),
            ('violet', T('Practice owners and managers', 'Donos de práticas e gestores', 'Responsables de prácticas y gestores'), T('weekly: flow, backlog, bottlenecks, improvement progress', 'semanal: fluxo, backlog, gargalos, andamento das melhorias', 'semanal: flujo, backlog, cuellos de botella, avance de mejoras')),
            ('amber', T('Teams', 'Equipes', 'Equipos'), T('live dashboards: queues, ageing tickets, on-call alerts', 'painéis ao vivo: filas, chamados envelhecendo, alertas do plantão', 'paneles en vivo: colas, tickets envejecidos, alertas de guardia')),
            ('slate', T('Users', 'Usuários', 'Usuarios'), T('service status page, planned changes, "you said, we did"', 'página de status, mudanças previstas, "vocês pediram, nós fizemos"', 'página de estado, cambios previstos, «nos lo pidieron, lo hicimos»'))]
    b = _rows6(b, rows, L, y0=52, step=62)
    return svg(W, H, b, title)


def v6_ch18_register(L):
    title = T('Running a continual improvement register', 'Mantendo um registro de melhoria contínua', 'Gestionar un registro de mejora continua')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Capture', 'Registrar', 'Recoger'), T('ideas from anyone:\nreviews, incidents,\nusers, data', 'ideias de qualquer um:\nrevisões, incidentes,\nusuários, dados', 'ideas de cualquiera:\nrevisiones, incidentes,\nusuarios, datos')),
             ('blue', T('Assess', 'Avaliar', 'Evaluar'), T('value, effort, risk,\nlink to goals,\nowner', 'valor, esforço, risco,\nligação aos objetivos,\ndono', 'valor, esfuerzo, riesgo,\nvínculo con objetivos,\nresponsable')),
             ('violet', T('Prioritize', 'Priorizar', 'Priorizar'), T('small, valuable\nitems first; limit\nwork in progress', 'itens pequenos e\nvaliosos primeiro;\npouco trabalho\nem paralelo', 'elementos pequeños\ny valiosos primero;\nlimitar el trabajo en curso')),
             ('green', T('Act', 'Agir', 'Actuar'), T('iterate, change\nsafely, communicate', 'iterar, mudar com\nsegurança, comunicar', 'iterar, cambiar\ncon seguridad, comunicar')),
             ('amber', T('Check and close', 'Verificar e fechar', 'Comprobar y cerrar'), T('did it work?\nshare the result;\nkeep the gain', 'funcionou?\ncompartilhar o resultado;\nmanter o ganho', '¿funcionó?\ncompartir el resultado;\nmantener la mejora'))]
    b = _flow6(b, steps, L, h=200)
    b += text(W / 2, 300, T('Many small improvements, finished and measured, beat a few big plans that never end.', 'Muitas melhorias pequenas, concluídas e medidas, valem mais que poucos grandes planos que nunca terminam.', 'Muchas mejoras pequeñas, terminadas y medidas, valen más que pocos grandes planes que nunca acaban.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v6-ch18-tree': v6_ch18_tree, 'v6-ch18-types': v6_ch18_types, 'v6-ch18-xmr': v6_ch18_xmr, 'v6-ch18-audience': v6_ch18_audience, 'v6-ch18-register': v6_ch18_register})


# ---------------------------------------------------------------- Chapter 19: teams, on-call and communication
def v6_ch19_teams(L):
    title = T('Ways to organize operations teams', 'Formas de organizar as equipes de operações', 'Formas de organizar los equipos de operaciones')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('slate', T('Technology towers', 'Torres de tecnologia', 'Torres tecnológicas'), T('network, servers, database:\ndeep skills, but many\nhandovers per incident', 'rede, servidores, banco:\nconhecimento profundo, mas\nmuitos repasses por incidente', 'red, servidores, base de datos:\nconocimiento profundo, pero\nmuchos traspasos por incidente')),
             ('blue', T('Service or product teams', 'Equipes por serviço ou produto', 'Equipos por servicio o producto'), T('one team builds and runs\na service end to end;\nclear ownership', 'uma equipe constrói e opera\num serviço de ponta a ponta;\ndono claro', 'un equipo construye y opera\nun servicio de extremo a\nextremo; responsable claro')),
             ('green', T('Platform team', 'Equipe de plataforma', 'Equipo de plataforma'), T('shared tools and\ninfrastructure offered\nas self-service', 'ferramentas e infraestrutura\ncompartilhadas, oferecidas\ncomo autoatendimento', 'herramientas e infraestructura\ncompartidas, ofrecidas\ncomo autoservicio')),
             ('violet', T('Site reliability (SRE)', 'Confiabilidade de sites (SRE)', 'Fiabilidad de sitios (SRE)'), T('engineers who improve\nreliability with code,\nSLOs and automation', 'engenheiros que melhoram\na confiabilidade com código,\nSLOs e automação', 'ingenieros que mejoran\nla fiabilidad con código,\nSLO y automatización')),
             ('amber', T('Operations centres', 'Centros de operações', 'Centros de operaciones'), T('NOC and SOC watch\nevents around the clock\nand coordinate response', 'NOC e SOC vigiam os\neventos 24 horas e\ncoordenam a resposta', 'el NOC y el SOC vigilan\nlos eventos las 24 horas\ny coordinan la respuesta')),
             ('rose', T('Follow the sun', 'Siga o sol', 'Seguir al sol'), T('teams in different time\nzones hand work over\ninstead of night shifts', 'equipes em fusos diferentes\nrepassam o trabalho em vez\nde turnos noturnos', 'equipos en husos distintos\nse pasan el trabajo en lugar\nde hacer turnos de noche'))]
    b = _grid6(b, items, L, hh=150, dy=84)
    b += text(W / 2, 404, T('Most organizations mix these; what matters is clear ownership and few handovers for each service.', 'A maioria das organizações mistura esses modelos; o que importa é dono claro e poucos repasses por serviço.', 'La mayoría de las organizaciones los combina; lo que importa es un responsable claro y pocos traspasos por servicio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch19_oncall(L):
    title = T('A humane on-call arrangement', 'Um plantão humano', 'Una guardia humana')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Rota', 'Escala', 'Turnos'), T('enough people (often six or more), primary and secondary, fair rotation, swaps allowed', 'gente suficiente (muitas vezes seis ou mais), primário e secundário, rodízio justo, trocas permitidas', 'suficientes personas (a menudo seis o más), principal y secundario, rotación justa, cambios permitidos')),
            ('violet', T('Alerts', 'Alertas', 'Alertas'), T('only actionable pages; each with a runbook; review noisy alerts weekly (chapter 12)', 'só acionamentos que exigem ação; cada um com runbook; revisar alertas ruidosos toda semana (capítulo 12)', 'solo avisos accionables; cada uno con runbook; revisar las alertas ruidosas cada semana (capítulo 12)')),
            ('amber', T('Escalation', 'Escalonamento', 'Escalado'), T('clear path if the primary does not answer; who to call for what; when to declare a major incident', 'caminho claro se o primário não responder; quem chamar para quê; quando declarar incidente grave', 'vía clara si el principal no responde; a quién llamar para qué; cuándo declarar un incidente mayor')),
            ('green', T('Rest and pay', 'Descanso e pagamento', 'Descanso y pago'), T('time off after night calls; standby paid under labour rules (sobreaviso in Brazil)', 'folga depois de chamados noturnos; sobreaviso pago conforme a legislação trabalhista', 'descanso tras llamadas nocturnas; disponibilidad pagada según la normativa laboral (sobreaviso en Brasil)')),
            ('slate', T('Handover and learning', 'Passagem e aprendizado', 'Traspaso y aprendizaje'), T('weekly handover, review of pages, fixes for repeat causes, training before joining', 'passagem semanal, revisão dos acionamentos, correção das causas repetidas, treinamento antes de entrar', 'traspaso semanal, revisión de avisos, corrección de causas repetidas, formación antes de entrar'))]
    b = _rows6(b, rows, L, y0=52, step=66)
    b += text(W / 2, 400, T('On-call should be sustainable: if people dread it, the system needs fixing, not the people.', 'O plantão deve ser sustentável: se as pessoas o temem, é o sistema que precisa de conserto, não as pessoas.', 'La guardia debe ser sostenible: si la gente la teme, hay que arreglar el sistema, no a las personas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch19_handover(L):
    title = T('A good shift handover', 'Uma boa passagem de turno', 'Un buen traspaso de turno')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Prepare', 'Preparar', 'Preparar'), T('update tickets,\nnote what is\nin progress', 'atualizar chamados,\nanotar o que está\nem andamento', 'actualizar tickets,\nanotar lo que está\nen curso')),
             ('blue', T('Review', 'Revisar', 'Revisar'), T('open incidents,\nmonitoring status,\nchanges tonight', 'incidentes abertos,\nstatus do\nmonitoramento,\nmudanças da noite', 'incidentes abiertos,\nestado de la\nsupervisión,\ncambios de la noche')),
             ('amber', T('Warn', 'Alertar', 'Avisar'), T('known risks,\nwatch items,\nwho to call', 'riscos conhecidos,\npontos de atenção,\nquem chamar', 'riesgos conocidos,\npuntos a vigilar,\na quién llamar')),
             ('violet', T('Confirm', 'Confirmar', 'Confirmar'), T('the next shift\nrepeats back and\naccepts ownership', 'o turno seguinte\nrepete e assume\na responsabilidade', 'el turno siguiente\nrepite y asume\nla responsabilidad')),
             ('green', T('Record', 'Registrar', 'Registrar'), T('handover note in\nthe tool, linked\nto tickets', 'nota de passagem\nna ferramenta, ligada\naos chamados', 'nota de traspaso\nen la herramienta,\nvinculada a tickets'))]
    b = _flow6(b, steps, L, h=200)
    b += text(W / 2, 300, T('Incidents get lost between shifts more often than inside them.', 'Os incidentes se perdem mais entre os turnos do que dentro deles.', 'Los incidentes se pierden más entre turnos que dentro de ellos.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch19_roles(L):
    title = T('Roles in a major incident', 'Papéis num incidente grave', 'Roles en un incidente mayor')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    b += box(330, 52, 260, 70, 'rose', 12) + text(460, 80, T('Incident commander', 'Coordenador do incidente', 'Responsable del incidente')[L], 14, 800, C['rose'][1]) + text(460, 104, T('leads, decides, keeps time', 'lidera, decide, controla o tempo', 'dirige, decide, controla el tiempo')[L], 11, 700, INK)
    kids = [(140, 'blue', T('Technical lead', 'Líder técnico', 'Líder técnico'), T('coordinates the fix;\nassigns experts', 'coordena a correção;\ndistribui os especialistas', 'coordina la solución;\nasigna a los expertos')),
            (360, 'green', T('Communications lead', 'Líder de comunicação', 'Responsable de comunicación'), T('updates users, managers,\nstatus page, on time', 'atualiza usuários, gestores\ne página de status no prazo', 'informa a usuarios, directivos\ny página de estado a tiempo')),
            (580, 'amber', T('Scribe', 'Escriba', 'Relator'), T('timeline, decisions,\nactions, for the review', 'linha do tempo, decisões,\nações, para a revisão', 'cronología, decisiones,\nacciones, para la revisión')),
            (800, 'violet', T('Supplier liaison', 'Contato com fornecedor', 'Enlace con proveedor'), T('works with suppliers\nand escalates', 'trabalha com os\nfornecedores e escala', 'trabaja con proveedores\ny escala'))]
    for x, col, n, d in kids:
        b += arrow(460, 122, x, 170) + box(x - 100, 170, 200, 86, col, 10) + text(x, 196, n[L], 12, 800, C[col][1], wrapn=22) + text(x, 230, d[L], 10, 700, INK)
    b += box(40, 286, 840, 60, 'slate', 10) + text(460, 310, T('Subject matter experts', 'Especialistas', 'Especialistas')[L], 12, 800, C['slate'][1]) + text(460, 332, T('network, database, application, security: they fix; they do not also run the call or write updates', 'rede, banco, aplicação, segurança: eles corrigem; não conduzem a chamada nem escrevem as atualizações', 'red, base de datos, aplicación, seguridad: ellos reparan; no dirigen la llamada ni escriben las actualizaciones')[L], 10, 700, INK)
    b += text(W / 2, 376, T('In a small incident one person may hold several roles; in a big one, separate them.', 'Num incidente pequeno, uma pessoa pode acumular papéis; num grande, separe-os.', 'En un incidente pequeño una persona puede tener varios roles; en uno grande, sepárelos.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch19_comms(L):
    title = T('Who hears what, how and when', 'Quem fica sabendo do quê, como e quando', 'Quién se entera de qué, cómo y cuándo')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', T('Responders', 'Quem está respondendo', 'Quienes responden'), T('incident channel or bridge call: continuous, technical, focused', 'canal do incidente ou ponte: contínuo, técnico, focado', 'canal del incidente o puente: continuo, técnico, centrado')),
            ('amber', T('Service desk', 'Central de serviços', 'Mesa de servicio'), T('short brief and script for callers; known error; updates as they change', 'resumo curto e roteiro para quem liga; erro conhecido; atualizações a cada mudança', 'resumen breve y guion para quien llama; error conocido; novedades al cambiar')),
            ('blue', T('Users and customers', 'Usuários e clientes', 'Usuarios y clientes'), T('status page, app banner, email: impact, workaround, next update time', 'página de status, aviso no app, e-mail: impacto, contorno, próxima atualização', 'página de estado, aviso en la app, correo: impacto, alternativa, próxima novedad')),
            ('violet', T('Managers and executives', 'Gestores e executivos', 'Directivos'), T('regular summary: business impact, ETA if known, decisions needed', 'resumo regular: impacto no negócio, previsão se houver, decisões necessárias', 'resumen periódico: impacto en el negocio, previsión si la hay, decisiones necesarias')),
            ('slate', T('Regulators and partners', 'Reguladores e parceiros', 'Reguladores y socios'), T('when required by law or contract, through the agreed channel and owner', 'quando exigido por lei ou contrato, pelo canal e responsável combinados', 'cuando lo exija la ley o el contrato, por el canal y responsable acordados'))]
    b = _rows6(b, rows, L, y0=52, step=62)
    return svg(W, H, b, title)


FIGS.update({'v6-ch19-teams': v6_ch19_teams, 'v6-ch19-oncall': v6_ch19_oncall, 'v6-ch19-handover': v6_ch19_handover, 'v6-ch19-roles': v6_ch19_roles, 'v6-ch19-comms': v6_ch19_comms})


# ---------------------------------------------------------------- Chapter 20: exam preparation and careers
def v6_ch20_scheme(L):
    title = T('The ITIL (Version 5) qualification path', 'O caminho de certificação do ITIL (versão 5)', 'La ruta de certificación de ITIL (versión 5)')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(330, 52, 260, 62, 'blue', 12) + text(460, 78, T('ITIL Foundation', 'ITIL Foundation', 'ITIL Foundation')[L], 14, 800, C['blue'][1]) + text(460, 100, T('entry point (ITIL 4 Foundation also accepted)', 'porta de entrada (ITIL 4 Foundation também vale)', 'punto de entrada (también vale ITIL 4 Foundation)')[L], 10, 700, INK)
    des = [(150, 'green', T('Practice Manager', 'Practice Manager', 'Practice Manager'), T('one Practice Manager\nmodule of your choice\n+ Transformation', 'um módulo Practice\nManager à escolha\n+ Transformation', 'un módulo Practice\nManager a elegir\n+ Transformation')),
           (460, 'violet', T('Managing Professional', 'Managing Professional', 'Managing Professional'), T('Product, Service,\nExperience\n+ Transformation', 'Product, Service,\nExperience\n+ Transformation', 'Product, Service,\nExperience\n+ Transformation')),
           (770, 'amber', T('Strategic Leader', 'Strategic Leader', 'Strategic Leader'), T('Strategy\n+ Transformation', 'Strategy\n+ Transformation', 'Strategy\n+ Transformation'))]
    for x, col, n, d in des:
        b += arrow(460, 114, x, 160) + box(x - 130, 160, 260, 110, col, 12) + text(x, 186, n[L], 14, 800, C[col][1]) + text(x, 222, d[L], 11, 700, INK)
        b += arrow(x, 270, 460, 316)
    b += box(330, 316, 260, 56, 'rose', 12) + text(460, 340, T('ITIL Master', 'ITIL Master', 'ITIL Master')[L], 14, 800, C['rose'][1]) + text(460, 360, T('all three designations', 'as três designações', 'las tres designaciones')[L], 10, 700, INK)
    b += box(640, 316, 250, 56, 'slate', 12) + text(765, 340, T('AI Governance', 'AI Governance', 'AI Governance')[L], 13, 800, C['slate'][1]) + text(765, 360, T('extension module', 'módulo de extensão', 'módulo de extensión')[L], 10, 700, INK)
    b += text(W / 2, 410, T('Check the current scheme and exam rules with PeopleCert or an accredited training organization.', 'Confira o esquema e as regras atuais com a PeopleCert ou um centro de treinamento credenciado.', 'Compruebe el esquema y las reglas actuales con PeopleCert o un centro de formación acreditado.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch20_plan(L):
    title = T('A study plan for the Foundation exam', 'Um plano de estudos para a prova Foundation', 'Un plan de estudio para el examen Foundation')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Map', 'Mapear', 'Mapear'), T('read the official\nsyllabus; list\nthe topics', 'ler o programa\noficial; listar\nos temas', 'leer el programa\noficial; listar\nlos temas')),
             ('blue', T('Learn', 'Aprender', 'Aprender'), T('one topic a day;\nexplain it in\nyour own words', 'um tema por dia;\nexplicar com\nsuas palavras', 'un tema al día;\nexplicarlo con\nsus palabras')),
             ('violet', T('Practise', 'Praticar', 'Practicar'), T('flashcards and\nshort quizzes,\nevery day', 'flashcards e\nquestionários curtos,\ntodos os dias', 'tarjetas y\ncuestionarios breves,\ncada día')),
             ('amber', T('Mock exams', 'Simulados', 'Simulacros'), T('timed, closed book;\nscore by topic', 'cronometrados, sem\nconsulta; nota\npor tema', 'cronometrados, sin\nconsulta; nota\npor tema')),
             ('green', T('Close gaps', 'Fechar lacunas', 'Cerrar brechas'), T('revisit weak topics,\nthen another\nmock', 'rever os temas\nfracos, depois\noutro simulado', 'repasar los temas\ndébiles y hacer\notro simulacro'))]
    b = _flow6(b, steps, L, h=200)
    b += text(W / 2, 300, T('Short daily sessions beat one long night before the exam.', 'Sessões curtas todos os dias valem mais que uma noite longa antes da prova.', 'Sesiones cortas cada día valen más que una noche larga antes del examen.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch20_tips(L):
    title = T('Exam technique for multiple-choice questions', 'Técnica de prova para questões de múltipla escolha', 'Técnica de examen para preguntas de opción múltiple')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Read twice', 'Leia duas vezes', 'Lea dos veces'), T('find the question:\nwhat exactly is it\nasking?', 'encontre a pergunta:\no que exatamente\nela pede?', 'encuentre la pregunta:\n¿qué pide\nexactamente?')),
             ('rose', T('Watch the small words', 'Atenção às palavras pequenas', 'Atención a las palabras pequeñas'), T('NOT, BEST, MOST,\nFIRST, PRIMARY change\nthe answer', 'NÃO, MELHOR, MAIS,\nPRIMEIRO, PRINCIPAL\nmudam a resposta', 'NO, MEJOR, MÁS,\nPRIMERO, PRINCIPAL\ncambian la respuesta')),
             ('green', T('Eliminate', 'Elimine', 'Descarte'), T('cross out wrong\noptions; choose\namong the rest', 'risque as opções\nerradas; escolha\nentre as restantes', 'tache las opciones\nerróneas; elija\nentre las demás')),
             ('violet', T('Think ITIL', 'Pense como o ITIL', 'Piense como ITIL'), T('answer by the\nguidance, not by\nhow your job works', 'responda pela\norientação, não pelo\nque faz no trabalho', 'responda según la\nguía, no según su\ntrabajo actual')),
             ('amber', T('Pace yourself', 'Controle o tempo', 'Controle el tiempo'), T('about 1.5 minutes\na question; flag and\nmove on', 'cerca de 1,5 minuto\npor questão; marque\ne siga em frente', 'unos 1,5 minutos\npor pregunta; marque\ny siga')),
             ('slate', T('Answer everything', 'Responda tudo', 'Responda todo'), T('a blank is always\nwrong; review flags\nat the end', 'em branco é sempre\nerrado; reveja as\nmarcadas no fim', 'en blanco siempre\nes error; revise las\nmarcadas al final'))]
    b = _grid6(b, items, L, hh=150, dy=84)
    b += text(W / 2, 404, T('Rest the night before: a tired brain misreads NOT.', 'Descanse na véspera: um cérebro cansado lê errado o NÃO.', 'Descanse la noche anterior: un cerebro cansado lee mal el NO.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch20_paths(L):
    title = T('Career paths in IT service management', 'Carreiras em gestão de serviços de TI', 'Carreras en gestión de servicios de TI')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('Service desk and support', 'Central de serviços e suporte', 'Mesa de servicio y soporte'), T('analyst → senior → team lead → service desk manager; field and end-user services', 'analista → sênior → líder de equipe → gerente da central; atendimento de campo e ao usuário', 'analista → sénior → jefe de equipo → gerente de la mesa; campo y servicios al usuario')),
            ('violet', T('Practice specialists', 'Especialistas em práticas', 'Especialistas en prácticas'), T('incident, problem, change, configuration, asset and licence, service level, supplier', 'incidentes, problemas, mudanças, configuração, ativos e licenças, nível de serviço, fornecedores', 'incidentes, problemas, cambios, configuración, activos y licencias, nivel de servicio, proveedores')),
            ('green', T('Engineering and reliability', 'Engenharia e confiabilidade', 'Ingeniería y fiabilidad'), T('operations engineer → SRE or platform engineer → reliability lead', 'engenheiro de operações → SRE ou engenheiro de plataforma → líder de confiabilidade', 'ingeniero de operaciones → SRE o ingeniero de plataforma → líder de fiabilidad')),
            ('amber', T('Tools, data and automation', 'Ferramentas, dados e automação', 'Herramientas, datos y automatización'), T('ITSM platform administrator or developer, reporting analyst, automation and AI specialist', 'administrador ou desenvolvedor da plataforma de ITSM, analista de relatórios, especialista em automação e IA', 'administrador o desarrollador de la plataforma de ITSM, analista de informes, especialista en automatización e IA')),
            ('rose', T('Leadership and business', 'Liderança e negócio', 'Liderazgo y negocio'), T('service owner, relationship manager, operations manager, head of IT services, CIO', 'dono de serviço, gerente de relacionamento, gerente de operações, chefe de serviços de TI, CIO', 'responsable de servicio, gestor de relaciones, gerente de operaciones, jefe de servicios de TI, CIO'))]
    b = _rows6(b, rows, L, y0=52, step=66)
    b += text(W / 2, 400, T('Paths cross: many leaders started on the service desk.', 'Os caminhos se cruzam: muitos líderes começaram na central de serviços.', 'Los caminos se cruzan: muchos líderes empezaron en la mesa de servicio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v6_ch20_skills(L):
    title = T('Skills that grow an ITSM career', 'Habilidades que fazem crescer uma carreira em ITSM', 'Habilidades que hacen crecer una carrera en ITSM')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    items = [('blue', T('Technical', 'Técnicas', 'Técnicas'), T('networks, cloud, devices,\nsecurity: Volumes 1–5', 'redes, nuvem, dispositivos,\nsegurança: Volumes 1 a 5', 'redes, nube, dispositivos,\nseguridad: Volúmenes 1 a 5')),
             ('violet', T('Service management', 'Gestão de serviços', 'Gestión de servicios'), T('practices, value streams,\nITIL, ISO/IEC 20000', 'práticas, cadeias de valor,\nITIL, ISO/IEC 20000', 'prácticas, flujos de valor,\nITIL, ISO/IEC 20000')),
             ('green', T('Communication', 'Comunicação', 'Comunicación'), T('clear writing, listening,\nexplaining to non-experts', 'escrita clara, escuta,\nexplicar a leigos', 'escritura clara, escucha,\nexplicar a no expertos')),
             ('amber', T('Data and analysis', 'Dados e análise', 'Datos y análisis'), T('measures, variation,\nreports, a little Python', 'medidas, variação,\nrelatórios, um pouco de Python', 'medidas, variación,\ninformes, algo de Python')),
             ('rose', T('Business sense', 'Visão de negócio', 'Visión de negocio'), T('value, cost, risk,\ncustomers, priorities', 'valor, custo, risco,\nclientes, prioridades', 'valor, coste, riesgo,\nclientes, prioridades')),
             ('slate', T('AI literacy', 'Letramento em IA', 'Alfabetización en IA'), T('using AI tools well,\nand knowing their limits', 'usar bem as ferramentas\nde IA e conhecer os limites', 'usar bien las herramientas\nde IA y conocer sus límites'))]
    b = _grid6(b, items, L, hh=130, dy=76)
    b += text(W / 2, 360, T('Deep in one area, broad enough to work with all the others.', 'Profundo numa área, amplo o bastante para trabalhar com todas as outras.', 'Profundo en un área y lo bastante amplio para trabajar con todas las demás.')[L], 12, 800, INK)
    return svg(W, H, b, title)


FIGS.update({'v6-ch20-scheme': v6_ch20_scheme, 'v6-ch20-plan': v6_ch20_plan, 'v6-ch20-tips': v6_ch20_tips, 'v6-ch20-paths': v6_ch20_paths, 'v6-ch20-skills': v6_ch20_skills})
