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


# ---------------------------------------------------------------- Chapter 2: projects, programs, portfolios and operations
def v7_ch02_ppo(L):
    title = T('Portfolio, programs, projects and operations', 'Portfólio, programas, projetos e operações', 'Portafolio, programas, proyectos y operaciones')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 56, 860, 300, 'violet', 14) + text(48, 82, T('PORTFOLIO: all the change work, chosen and funded to meet strategy', 'PORTFÓLIO: todo o trabalho de mudança, escolhido e financiado para cumprir a estratégia', 'PORTAFOLIO: todo el trabajo de cambio, elegido y financiado para cumplir la estrategia')[L], 13, 800, C['violet'][1], anchor='start')
    b += box(54, 100, 470, 236, 'blue', 12) + text(70, 126, T('PROGRAM: related projects managed together for shared benefits', 'PROGRAMA: projetos relacionados geridos juntos por benefícios comuns', 'PROGRAMA: proyectos relacionados gestionados juntos por beneficios comunes')[L], 11, 800, C['blue'][1], anchor='start')
    for i, (n) in enumerate([T('Project A\nnew core banking', 'Projeto A\nnovo core bancário', 'Proyecto A\nnuevo core bancario'), T('Project B\ndata migration', 'Projeto B\nmigração de dados', 'Proyecto B\nmigración de datos'), T('Project C\nstaff training', 'Projeto C\ntreinamento', 'Proyecto C\nformación')]):
        x = 74 + i * 150
        b += box(x, 150, 136, 90, 'green', 10) + text(x + 68, 186, n[L], 11, 800, C['green'][1])
    b += text(289, 286, T('one program manager · one set of benefits', 'um gerente de programa · um conjunto de benefícios', 'un gerente de programa · un conjunto de beneficios')[L], 10, 700, INK)
    b += box(544, 100, 160, 110, 'green', 10) + text(624, 146, T('Standalone\nproject D\nnew intranet', 'Projeto avulso D\nnova intranet', 'Proyecto aislado D\nnueva intranet')[L], 11, 800, C['green'][1])
    b += box(720, 100, 150, 110, 'slate', 10) + text(795, 146, T('Product team\nmobile app', 'Time de produto\naplicativo', 'Equipo de producto\napp móvil')[L], 11, 800, C['slate'][1])
    b += box(544, 226, 326, 110, 'amber', 10) + text(707, 260, T('Initiatives waiting', 'Iniciativas aguardando', 'Iniciativas en espera')[L], 12, 800, C['amber'][1]) + text(707, 290, T('scored, ranked, funded when\ncapacity allows', 'pontuadas, priorizadas e financiadas\nquando houver capacidade', 'puntuadas, priorizadas y financiadas\ncuando haya capacidad')[L], 10, 700, INK)
    b += arrow(460, 356, 460, 380)
    b += box(30, 380, 860, 44, 'rose', 10) + text(460, 407, T('OPERATIONS: run and support everything that has been delivered (Volume 6)', 'OPERAÇÕES: operar e dar suporte a tudo o que foi entregue (Volume 6)', 'OPERACIONES: operar y dar soporte a todo lo entregado (Volumen 6)')[L], 12, 800, C['rose'][1])
    return svg(W, H, b, title)


def v7_ch02_struct(L):
    title = T('Organizational structures and the project manager\'s authority', 'Estruturas organizacionais e a autoridade do gerente de projeto', 'Estructuras organizativas y la autoridad del gerente de proyecto')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('Functional', 'Funcional', 'Funcional'), T('people stay in their departments; the functional manager controls work and budget; PM authority: low', 'as pessoas ficam nos seus departamentos; o gerente funcional controla trabalho e orçamento; autoridade do GP: baixa', 'las personas siguen en sus departamentos; el gerente funcional controla trabajo y presupuesto; autoridad del GP: baja')),
            ('blue', T('Weak matrix', 'Matriz fraca', 'Matriz débil'), T('a project coordinator or expeditor organizes work; functional managers decide', 'um coordenador ou facilitador organiza o trabalho; os gerentes funcionais decidem', 'un coordinador o facilitador organiza el trabajo; deciden los gerentes funcionales')),
            ('violet', T('Balanced matrix', 'Matriz equilibrada', 'Matriz equilibrada'), T('the PM and functional managers share authority; people report to both', 'o GP e os gerentes funcionais dividem a autoridade; as pessoas respondem aos dois', 'el GP y los gerentes funcionales comparten autoridad; las personas responden a ambos')),
            ('amber', T('Strong matrix', 'Matriz forte', 'Matriz fuerte'), T('the PM is full-time with most authority over the project and its budget', 'o GP é dedicado e tem a maior parte da autoridade sobre o projeto e o orçamento', 'el GP es a tiempo completo y tiene la mayor autoridad sobre el proyecto y el presupuesto')),
            ('green', T('Projectized', 'Projetizada', 'Proyectizada'), T('teams are organized around projects; the PM has full authority; people move on when it ends', 'as equipes se organizam em torno dos projetos; o GP tem autoridade total; as pessoas saem ao final', 'los equipos se organizan en torno a proyectos; el GP tiene autoridad total; las personas salen al terminar'))]
    b = _rows6(b, rows, L, y0=52, step=62)
    b += text(W / 2, 380, T('Authority of the project manager grows from top to bottom.', 'A autoridade do gerente de projeto cresce de cima para baixo.', 'La autoridad del gerente de proyecto crece de arriba abajo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch02_pmo(L):
    title = T('Three kinds of PMO', 'Três tipos de PMO', 'Tres tipos de PMO')[L]
    W, H = 920, 300; b = text(W / 2, 30, title, 19, 700)
    items = [('green', T('Supportive', 'De suporte', 'De apoyo'), T('templates, training,\nlessons learned;\nlow control', 'modelos, treinamento,\nlições aprendidas;\npouco controle', 'plantillas, formación,\nlecciones aprendidas;\npoco control')),
             ('amber', T('Controlling', 'De controle', 'De control'), T('requires methods, reviews\nand reporting; checks\ncompliance; medium control', 'exige métodos, revisões\ne relatórios; verifica a\nconformidade; controle médio', 'exige métodos, revisiones\ne informes; comprueba el\ncumplimiento; control medio')),
             ('rose', T('Directive', 'Diretiva', 'Directiva'), T('manages projects directly;\nproject managers report\nto the PMO; high control', 'gerencia os projetos\ndiretamente; os GPs\nrespondem ao PMO; alto controle', 'gestiona los proyectos\ndirectamente; los GP\nresponden a la PMO; alto control'))]
    b = _grid6(b, items, L, hh=170, dy=96)
    b += text(W / 2, 270, T('Many organizations also have an enterprise PMO that supports portfolio decisions.', 'Muitas organizações também têm um PMO corporativo que apoia as decisões de portfólio.', 'Muchas organizaciones tienen además una PMO corporativa que apoya las decisiones de portafolio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch02_triangle(L):
    title = T('The project constraints', 'As restrições do projeto', 'Las restricciones del proyecto')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += '<polygon points="460,70 230,350 690,350" fill="%s" stroke="%s" stroke-width="3"/>' % (C['blue'][0], C['blue'][1])
    b += text(460, 56, T('Scope', 'Escopo', 'Alcance')[L], 16, 800, C['blue'][1])
    b += text(200, 378, T('Time (schedule)', 'Prazo (cronograma)', 'Plazo (cronograma)')[L], 16, 800, C['blue'][1])
    b += text(720, 378, T('Cost (budget)', 'Custo (orçamento)', 'Costo (presupuesto)')[L], 16, 800, C['blue'][1])
    b += text(460, 260, T('Quality', 'Qualidade', 'Calidad')[L], 16, 800, C['green'][1]) + text(460, 284, T('depends on all three', 'depende dos três', 'depende de los tres')[L], 11, 700, INK)
    b += box(720, 80, 180, 170, 'amber', 10) + text(810, 104, T('Also limited', 'Também limitados', 'También limitados')[L], 12, 800, C['amber'][1]) + text(810, 160, T('resources\nrisk\nrequirements\nregulations\nenvironment', 'recursos\nrisco\nrequisitos\nnormas\nambiente', 'recursos\nriesgo\nrequisitos\nnormativa\nentorno')[L], 11, 700, INK)
    b += box(20, 80, 190, 170, 'rose', 10) + text(115, 104, T('Change one…', 'Mude um…', 'Cambie uno…')[L], 12, 800, C['rose'][1]) + text(115, 160, T('more scope needs\nmore time or cost,\nor quality suffers', 'mais escopo exige\nmais prazo ou custo,\nou a qualidade sofre', 'más alcance exige\nmás plazo o costo,\no sufre la calidad')[L], 11, 700, INK)
    b += text(W / 2, 408, T('The sponsor decides which constraint is fixed and which can flex.', 'O patrocinador decide qual restrição é fixa e qual pode variar.', 'El patrocinador decide qué restricción es fija y cuál puede variar.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch02_life(L):
    title = T('The project life cycle, and what comes after', 'O ciclo de vida do projeto, e o que vem depois', 'El ciclo de vida del proyecto y lo que viene después')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Discovery', 'Descoberta', 'Descubrimiento'), T('idea, need,\nfeasibility,\nbusiness case', 'ideia, necessidade,\nviabilidade, caso\nde negócio', 'idea, necesidad,\nviabilidad, caso\nde negocio')),
             ('violet', T('Initiation', 'Iniciação', 'Inicio'), T('charter, sponsor,\nstakeholders,\nkickoff', 'termo de abertura,\npatrocinador, partes\ninteressadas, kickoff', 'acta, patrocinador,\ninteresados,\nkickoff')),
             ('blue', T('Planning', 'Planejamento', 'Planificación'), T('scope, schedule,\nbudget, risks,\ncommunication', 'escopo, cronograma,\norçamento, riscos,\ncomunicação', 'alcance, cronograma,\npresupuesto, riesgos,\ncomunicación')),
             ('green', T('Execution', 'Execução', 'Ejecución'), T('build, test,\nmonitor and\ncontrol', 'construir, testar,\nmonitorar e\ncontrolar', 'construir, probar,\nseguir y\ncontrolar')),
             ('amber', T('Closing', 'Encerramento', 'Cierre'), T('acceptance,\nlessons learned,\nrelease people', 'aceite, lições\naprendidas, liberar\nas pessoas', 'aceptación,\nlecciones aprendidas,\nliberar personas')),
             ('rose', T('Operations', 'Operações', 'Operaciones'), T('run, support\nand measure\nbenefits', 'operar, dar suporte\ne medir os\nbenefícios', 'operar, dar soporte\ny medir los\nbeneficios'))]
    b = _flow6(b, steps, L, h=190)
    b += text(W / 2, 290, T('Monitoring and controlling run alongside planning and execution, not only at the end.', 'Monitoramento e controle acontecem junto com o planejamento e a execução, não só no final.', 'El seguimiento y el control acompañan a la planificación y la ejecución, no solo al final.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v7-ch02-ppo': v7_ch02_ppo, 'v7-ch02-struct': v7_ch02_struct, 'v7-ch02-pmo': v7_ch02_pmo, 'v7-ch02-triangle': v7_ch02_triangle, 'v7-ch02-life': v7_ch02_life})
