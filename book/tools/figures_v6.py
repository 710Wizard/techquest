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
