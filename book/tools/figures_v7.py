# TechQuest Library, Volume 7 (Architecture, Delivery and Project Leadership) figures.
# Executed inside tools/figures.py after figures_v6.py, so it shares T, box, text, arrow, svg, C, INK, MUTED, LINE, FIGS
# and the Volume 6 helpers _t6, _rows6, _grid6 and _flow6.


# ---------------------------------------------------------------- Chapter 1: the big picture
def v7_ch01_three(L):
    title = T('Three disciplines, one goal: change that delivers value', 'Três disciplinas, um objetivo: mudanças que entregam valor', 'Tres disciplinas, un objetivo: cambios que entregan valor')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    cs = [(330, 190, 'blue', T('Architecture', 'Arquitetura', 'Arquitectura'), T('WHAT we build and\nhow the parts fit:\nstructure, standards,\ntrade-offs', 'O QUE construímos e\ncomo as partes se encaixam:\nestrutura, padrões,\nescolhas', 'QUÉ construimos y\ncómo encajan las partes:\nestructura, estándares,\ncompromisos')),
          (590, 190, 'green', T('Delivery', 'Entrega', 'Entrega'), T('HOW work flows from\nidea to production:\nprojects, Scrum,\nKanban, DevOps', 'COMO o trabalho flui da\nideia até a produção:\nprojetos, Scrum,\nKanban, DevOps', 'CÓMO fluye el trabajo de\nla idea a producción:\nproyectos, Scrum,\nKanban, DevOps')),
          (460, 300, 'amber', T('Leadership', 'Liderança', 'Liderazgo'), T('WHO decides and\nhow people change:\nsponsors, teams,\nstakeholders', 'QUEM decide e\ncomo as pessoas mudam:\npatrocinadores, equipes,\npartes interessadas', 'QUIÉN decide y\ncómo cambian las personas:\npatrocinadores, equipos,\ninteresados'))]
    for x, y, col, n, d in cs:
        b += f'<circle cx="{x}" cy="{y}" r="132" fill="{C[col][0]}" fill-opacity="0.55" stroke="{C[col][1]}" stroke-width="2.5"/>'
    for (x, y, col, n, d), (dx, dy) in zip(cs, [(-60, -40), (60, -40), (0, 60)]):
        b += text(x + dx, y + dy - 30, n[L], 15, 800, C[col][1]) + text(x + dx, y + dy - 8, d[L], 10, 700, INK)
    b += text(460, 238, T('value', 'valor', 'valor')[L], 13, 800, INK)
    b += text(W / 2, 458, T('Strong in one, weak in the others: good design never shipped, fast delivery of the wrong thing, or nobody following.', 'Forte numa e fraco nas outras: bom desenho nunca entregue, entrega rápida da coisa errada ou ninguém seguindo.', 'Fuerte en una y débil en las otras: buen diseño nunca entregado, entrega rápida de lo equivocado o nadie siguiendo.')[L], 10, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch01_flow(L):
    title = T('From strategy to benefits', 'Da estratégia aos benefícios', 'De la estrategia a los beneficios')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Strategy', 'Estratégia', 'Estrategia'), T('goals and\npriorities', 'metas e\nprioridades', 'metas y\nprioridades')),
             ('violet', T('Portfolio', 'Portfólio', 'Portafolio'), T('choose and fund\nthe right work', 'escolher e financiar\no trabalho certo', 'elegir y financiar\nel trabajo correcto')),
             ('blue', T('Architecture', 'Arquitetura', 'Arquitectura'), T('shape the\nsolution', 'dar forma\nà solução', 'dar forma a\nla solución')),
             ('green', T('Delivery', 'Entrega', 'Entrega'), T('projects and\nproduct teams\nbuild it', 'projetos e times\nde produto\nconstroem', 'proyectos y\nequipos de producto\nlo construyen')),
             ('amber', T('Operations', 'Operações', 'Operaciones'), T('run and support\nit (Volume 6)', 'operar e dar\nsuporte (Volume 6)', 'operarlo y darle\nsoporte (Volumen 6)')),
             ('rose', T('Benefits', 'Benefícios', 'Beneficios'), T('measure value;\nfeed back into\nstrategy', 'medir o valor;\nrealimentar a\nestratégia', 'medir el valor;\nrealimentar la\nestrategia'))]
    b = _flow6(b, steps, L, h=190)
    b += text(W / 2, 290, T('Feedback runs backwards too: what operations and users learn should change the next decisions.', 'O feedback também volta: o que operações e usuários aprendem deve mudar as próximas decisões.', 'La retroalimentación también vuelve: lo que aprenden operaciones y usuarios debe cambiar las próximas decisiones.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch01_roles(L):
    title = T('Who does what in delivery and architecture', 'Quem faz o quê na entrega e na arquitetura', 'Quién hace qué en la entrega y la arquitectura')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    items = [('rose', T('Sponsor', 'Patrocinador', 'Patrocinador'), T('owns the business case,\nfunds the work and\nremoves big obstacles', 'dono do caso de negócio,\nfinancia o trabalho e\nremove grandes obstáculos', 'dueño del caso de negocio,\nfinancia el trabajo y\nelimina grandes obstáculos')),
             ('green', T('Project manager', 'Gerente de projeto', 'Gerente de proyecto'), T('plans and controls scope,\ntime, cost, risk and\ncommunication', 'planeja e controla escopo,\nprazo, custo, risco e\ncomunicação', 'planifica y controla alcance,\nplazo, costo, riesgo y\ncomunicación')),
             ('violet', T('Product Owner', 'Product Owner', 'Product Owner'), T('maximizes product value;\norders the backlog', 'maximiza o valor do\nproduto; ordena o backlog', 'maximiza el valor del\nproducto; ordena el backlog')),
             ('amber', T('Scrum Master / delivery lead', 'Scrum Master / líder de entrega', 'Scrum Master / líder de entrega'), T('helps the team work well\nand removes impediments', 'ajuda a equipe a trabalhar\nbem e remove impedimentos', 'ayuda al equipo a trabajar\nbien y elimina impedimentos')),
             ('blue', T('Architects', 'Arquitetos', 'Arquitectos'), T('enterprise: the whole map;\nsolution: one system;\ntechnical: one domain', 'corporativo: o mapa todo;\nde soluções: um sistema;\ntécnico: um domínio', 'empresarial: el mapa entero;\nde soluciones: un sistema;\ntécnico: un dominio')),
             ('slate', T('Analysts and teams', 'Analistas e equipes', 'Analistas y equipos'), T('business analysts, developers,\ntesters, operations: build,\nverify and run', 'analistas de negócio, devs,\ntestadores, operações:\nconstroem, verificam e operam', 'analistas de negocio, devs,\ntesters, operaciones:\nconstruyen, verifican y operan'))]
    b = _grid6(b, items, L, hh=150, dy=84)
    b += text(W / 2, 400, T('Titles vary between organizations; what matters is that each accountability has a clear owner.', 'Os cargos variam entre organizações; o que importa é que cada responsabilidade tenha um dono claro.', 'Los cargos varían entre organizaciones; lo importante es que cada responsabilidad tenga un dueño claro.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch01_fail(L):
    title = T('Why IT initiatives struggle, and what helps', 'Por que iniciativas de TI fracassam, e o que ajuda', 'Por qué fracasan las iniciativas de TI y qué ayuda')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', T('Unclear goals and benefits', 'Objetivos e benefícios pouco claros', 'Objetivos y beneficios poco claros'), T('→ a business case with measurable outcomes, and a sponsor who owns them', '→ um caso de negócio com resultados mensuráveis e um patrocinador que responde por eles', '→ un caso de negocio con resultados medibles y un patrocinador que responde por ellos')),
            ('amber', T('Uncontrolled scope', 'Escopo sem controle', 'Alcance sin control'), T('→ a clear scope or backlog, change control, and saying "not now" to good ideas', '→ escopo ou backlog claro, controle de mudanças e dizer "agora não" a boas ideias', '→ alcance o backlog claro, control de cambios y decir "ahora no" a buenas ideas')),
            ('violet', T('Complexity found too late', 'Complexidade descoberta tarde demais', 'Complejidad descubierta demasiado tarde'), T('→ early architecture work, prototypes and small, frequent deliveries', '→ arquitetura no início, protótipos e entregas pequenas e frequentes', '→ arquitectura temprana, prototipos y entregas pequeñas y frecuentes')),
            ('blue', T('Operations forgotten', 'Operações esquecidas', 'Operaciones olvidadas'), T('→ support, monitoring and training planned from the start (Volume 6)', '→ suporte, monitoramento e treinamento planejados desde o início (Volume 6)', '→ soporte, monitorización y formación planificados desde el inicio (Volumen 6)')),
            ('green', T('People left behind', 'Pessoas deixadas para trás', 'Personas que se quedan atrás'), T('→ stakeholder engagement, communication and change management', '→ engajamento das partes interessadas, comunicação e gestão da mudança', '→ participación de los interesados, comunicación y gestión del cambio'))]
    b = _rows6(b, rows, L, y0=52, step=66)
    b += text(W / 2, 400, T('Most failures are about decisions and people, not technology.', 'A maioria dos fracassos tem a ver com decisões e pessoas, não com tecnologia.', 'La mayoría de los fracasos tienen que ver con decisiones y personas, no con tecnología.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch01_map(L):
    title = T('A map of Volume 7', 'Um mapa do Volume 7', 'Un mapa del Volumen 7')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    items = [('slate', T('Part I · Foundations', 'Parte I · Fundamentos', 'Parte I · Fundamentos'), T('ch. 1–3: projects, programs,\nportfolios and delivery\napproaches', 'cap. 1–3: projetos, programas,\nportfólios e abordagens\nde entrega', 'cap. 1–3: proyectos, programas,\nportafolios y enfoques\nde entrega')),
             ('green', T('Part II · Project management', 'Parte II · Gestão de projetos', 'Parte II · Gestión de proyectos'), T('ch. 4–9: business case to\nclosing (CompTIA Project+)', 'cap. 4–9: do caso de negócio\nao encerramento (Project+)', 'cap. 4–9: del caso de negocio\nal cierre (Project+)')),
             ('violet', T('Part III · Agile delivery', 'Parte III · Entrega ágil', 'Parte III · Entrega ágil'), T('ch. 10–13: Scrum (PSM I),\nKanban, DevOps, products', 'cap. 10–13: Scrum (PSM I),\nKanban, DevOps, produtos', 'cap. 10–13: Scrum (PSM I),\nKanban, DevOps, productos')),
             ('blue', T('Part IV · Architecture', 'Parte IV · Arquitetura', 'Parte IV · Arquitectura'), T('ch. 14–17: fundamentals,\nTOGAF, solution, cloud,\nsecurity, data, integration', 'cap. 14–17: fundamentos,\nTOGAF, soluções, nuvem,\nsegurança, dados, integração', 'cap. 14–17: fundamentos,\nTOGAF, soluciones, nube,\nseguridad, datos, integración')),
             ('amber', T('Part V · Leadership', 'Parte V · Liderança', 'Parte V · Liderazgo'), T('ch. 18–19: governance,\ncompliance, portfolio,\npeople and change', 'cap. 18–19: governança,\nconformidade, portfólio,\npessoas e mudança', 'cap. 18–19: gobierno,\ncumplimiento, portafolio,\npersonas y cambio')),
             ('rose', T('Exams and careers', 'Provas e carreiras', 'Exámenes y carreras'), T('ch. 20: Project+, PSM I,\narchitecture certifications', 'cap. 20: Project+, PSM I,\ncertificações de arquitetura', 'cap. 20: Project+, PSM I,\ncertificaciones de arquitectura'))]
    b = _grid6(b, items, L, hh=140, dy=78)
    b += text(W / 2, 380, T('Every chapter: a story, figures, labs in Python, practice scenarios and review questions.', 'Todo capítulo: uma história, figuras, laboratórios em Python, cenários de prática e questões de revisão.', 'Cada capítulo: una historia, figuras, laboratorios en Python, escenarios de práctica y preguntas de repaso.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v7-ch01-three': v7_ch01_three, 'v7-ch01-flow': v7_ch01_flow, 'v7-ch01-roles': v7_ch01_roles, 'v7-ch01-fail': v7_ch01_fail, 'v7-ch01-map': v7_ch01_map})
