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


# ---------------------------------------------------------------- Chapter 3: delivery approaches
def v7_ch03_waterfall(L):
    title = T('A predictive (waterfall) life cycle', 'Um ciclo de vida preditivo (cascata)', 'Un ciclo de vida predictivo (cascada)')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Requirements', 'Requisitos', 'Requisitos')), ('violet', T('Design', 'Desenho', 'Diseño')), ('blue', T('Build', 'Construção', 'Construcción')),
             ('green', T('Test', 'Testes', 'Pruebas')), ('amber', T('Deploy', 'Implantação', 'Despliegue')), ('rose', T('Operate and maintain', 'Operar e manter', 'Operar y mantener'))]
    for i, (col, n) in enumerate(steps):
        x, y = 30 + i * 140, 56 + i * 46
        b += box(x, y, 170, 44, col, 8) + text(x + 85, y + 27, n[L], 13, 800, C[col][1])
        if i < 5:
            b += f"<path d='M{x + 170},{y + 22} L{x + 196},{y + 22} L{x + 196},{y + 46}' fill='none' stroke='{MUTED}' stroke-width='2.2' marker-end='url(#ar)'/>"
    b += text(700, 110, T('Each phase finishes before the next starts.', 'Cada fase termina antes de a próxima começar.', 'Cada fase termina antes de que empiece la siguiente.')[L], 12, 800, INK, wrapn=30)
    b += text(700, 160, T('Users see working results only near the end.', 'Os usuários só veem resultados funcionando perto do fim.', 'Los usuarios solo ven resultados funcionando cerca del final.')[L], 12, 700, MUTED, wrapn=30)
    b += text(W / 2, 380, T('Strong when requirements are clear and stable; risky when they are uncertain.', 'Forte quando os requisitos são claros e estáveis; arriscado quando são incertos.', 'Fuerte cuando los requisitos son claros y estables; arriesgado cuando son inciertos.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch03_agile(L):
    title = T('An adaptive (agile) life cycle: short cycles, working increments', 'Um ciclo de vida adaptativo (ágil): ciclos curtos, incrementos funcionando', 'Un ciclo de vida adaptativo (ágil): ciclos cortos, incrementos funcionando')[L]
    W, H = 920, 360; b = text(W / 2, 30, title, 19, 700)
    for i in range(4):
        x = 30 + i * 225
        b += box(x, 60, 200, 150, ['blue', 'violet', 'green', 'amber'][i], 12)
        b += text(x + 100, 86, T(f'Iteration {i + 1}', f'Iteração {i + 1}', f'Iteración {i + 1}')[L], 14, 800, C[['blue', 'violet', 'green', 'amber'][i]][1])
        b += text(x + 100, 122, T('plan → build → test\n→ review → adapt', 'planejar → construir →\ntestar → revisar → adaptar', 'planificar → construir →\nprobar → revisar → adaptar')[L], 11, 700, INK)
        for k in range(i + 1):
            b += f"<rect x='{x + 30 + k * 36}' y='166' width='30' height='26' rx='4' fill='#ffffff' stroke='{C['green'][1]}' stroke-width='2'/>"
        if i < 3:
            b += arrow(x + 200, 135, x + 225, 135)
    b += text(W / 2, 236, T('Each iteration ends with a usable increment (white boxes) that users can try.', 'Cada iteração termina com um incremento utilizável (caixas brancas) que os usuários podem testar.', 'Cada iteración termina con un incremento utilizable (cajas blancas) que los usuarios pueden probar.')[L], 12, 800, INK)
    b += text(W / 2, 262, T('Feedback from each review changes the plan for the next one.', 'O feedback de cada revisão muda o plano da próxima.', 'La retroalimentación de cada revisión cambia el plan de la siguiente.')[L], 11.5, 700, MUTED)
    b += f"<path d='M820,290 C700,330 220,330 110,290' fill='none' stroke='{MUTED}' stroke-width='2' stroke-dasharray='6 5' marker-end='url(#ar)'/>"
    b += text(W / 2, 340, T('feedback', 'feedback', 'retroalimentación')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch03_compare(L):
    title = T('Predictive and adaptive approaches compared', 'Abordagens preditiva e adaptativa comparadas', 'Enfoques predictivo y adaptativo comparados')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('Requirements', 'Requisitos', 'Requisitos'), T('predictive: defined early and controlled · adaptive: discovered and reordered as you learn', 'preditiva: definidos cedo e controlados · adaptativa: descobertos e reordenados à medida que se aprende', 'predictivo: definidos pronto y controlados · adaptativo: se descubren y reordenan al aprender')),
            ('blue', T('Planning', 'Planejamento', 'Planificación'), T('predictive: detailed plan up front · adaptive: high-level plan, detail each iteration', 'preditiva: plano detalhado no início · adaptativa: plano geral, detalhes a cada iteração', 'predictivo: plan detallado al inicio · adaptativo: plan general, detalle en cada iteración')),
            ('green', T('Delivery', 'Entrega', 'Entrega'), T('predictive: one release near the end · adaptive: frequent working increments', 'preditiva: uma entrega perto do fim · adaptativa: incrementos funcionando com frequência', 'predictivo: una entrega cerca del final · adaptativo: incrementos funcionando a menudo')),
            ('amber', T('Change', 'Mudanças', 'Cambios'), T('predictive: formal change control · adaptive: expected, handled through the backlog', 'preditiva: controle formal de mudanças · adaptativa: esperadas, tratadas pelo backlog', 'predictivo: control formal de cambios · adaptativo: esperados, gestionados en el backlog')),
            ('violet', T('Customer', 'Cliente', 'Cliente'), T('predictive: involved at the start and at acceptance · adaptive: involved throughout', 'preditiva: participa no início e no aceite · adaptativa: participa o tempo todo', 'predictivo: participa al inicio y en la aceptación · adaptativo: participa todo el tiempo')),
            ('rose', T('Success measured by', 'Sucesso medido por', 'Éxito medido por'), T('predictive: scope, time and cost as planned · adaptive: value delivered and outcomes', 'preditiva: escopo, prazo e custo conforme o plano · adaptativa: valor entregue e resultados', 'predictivo: alcance, plazo y costo según el plan · adaptativo: valor entregado y resultados'))]
    b = _rows6(b, rows, L, y0=50, step=60)
    return svg(W, H, b, title)


def v7_ch03_incr(L):
    title = T('Incremental and iterative: two ideas agile combines', 'Incremental e iterativo: duas ideias que o ágil combina', 'Incremental e iterativo: dos ideas que el ágil combina')[L]
    W, H = 920, 380; b = text(W / 2, 30, title, 19, 700)
    b += text(230, 66, T('Incremental: build it piece by piece', 'Incremental: construir peça por peça', 'Incremental: construir pieza a pieza')[L], 14, 800, C['blue'][1])
    for i in range(3):
        x = 50 + i * 125
        for k in range(i + 1):
            b += f"<rect x='{x}' y='{230 - k * 46}' width='100' height='40' rx='6' fill='{C['blue'][0]}' stroke='{C['blue'][1]}' stroke-width='2'/>"
        b += text(x + 50, 296, T(f'release {i + 1}', f'entrega {i + 1}', f'entrega {i + 1}')[L], 11, 700, MUTED)
    b += text(690, 66, T('Iterative: refine the whole, again and again', 'Iterativo: refinar o todo, de novo e de novo', 'Iterativo: refinar el todo, una y otra vez')[L], 14, 800, C['green'][1])
    for i in range(3):
        x = 520 + i * 135
        b += f"<rect x='{x}' y='140' width='110' height='130' rx='8' fill='{C['green'][0]}' stroke='{C['green'][1]}' stroke-width='2' stroke-dasharray='{['8 6', '3 3', '0'][i]}'/>"
        for k in range(i + 1):
            b += f"<line x1='{x + 15}' y1='{170 + k * 30}' x2='{x + 95}' y2='{170 + k * 30}' stroke='{C['green'][1]}' stroke-width='{2 + i}'/>"
        b += text(x + 55, 296, T(['sketch', 'better', 'finished'][i], ['esboço', 'melhor', 'pronto'][i], ['boceto', 'mejor', 'terminado'][i])[L], 11, 700, MUTED)
    b += text(W / 2, 350, T('Agile delivers small usable increments and improves them with feedback in every iteration.', 'O ágil entrega pequenos incrementos utilizáveis e os melhora com feedback a cada iteração.', 'El ágil entrega pequeños incrementos utilizables y los mejora con retroalimentación en cada iteración.')[L], 12, 800, INK)
    return svg(W, H, b, title)


def v7_ch03_choose(L):
    title = T('Choosing an approach: how much is uncertain?', 'Escolhendo a abordagem: quanto é incerto?', 'Elegir el enfoque: ¿cuánto es incierto?')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    x0, y0, w, h = 150, 60, 520, 340
    zones = [(x0, y0 + h * 0.55, w * 0.45, h * 0.45, 'green', T('Clear\npredictive works well', 'Claro\na preditiva funciona bem', 'Claro\nel predictivo funciona bien')),
             (x0 + w * 0.45, y0 + h * 0.55, w * 0.55, h * 0.45, 'blue', T('Complicated\npredictive or hybrid', 'Complicado\npreditiva ou híbrida', 'Complicado\npredictivo o híbrido')),
             (x0, y0, w * 0.45, h * 0.55, 'blue', T('Complicated\nhybrid', 'Complicado\nhíbrida', 'Complicado\nhíbrido')),
             (x0 + w * 0.45, y0, w * 0.55, h * 0.55, 'violet', T('Complex\nadaptive (agile)', 'Complexo\nadaptativa (ágil)', 'Complejo\nadaptativo (ágil)'))]
    for x, y, ww, hh, col, n in zones:
        b += f"<rect x='{x}' y='{y}' width='{ww}' height='{hh}' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.5'/>" + text(x + ww / 2, y + hh / 2, n[L], 13, 800, C[col][1])
    b += arrow(x0, y0 + h, x0 + w + 20, y0 + h) + arrow(x0, y0 + h, x0, y0 - 16)
    b += text(x0 + w / 2, y0 + h + 30, T('Technology: how well known? (known → new)', 'Tecnologia: quão conhecida? (conhecida → nova)', 'Tecnología: ¿cuán conocida? (conocida → nueva)')[L], 12, 800, INK)
    b += f"<text x='{x0 - 24}' y='{y0 + h / 2}' font-size='12' font-weight='800' fill='{INK}' text-anchor='middle' transform='rotate(-90 {x0 - 24} {y0 + h / 2})' {FONT}>{esc(T('Requirements: how clear? (agreed → unclear)', 'Requisitos: quão claros? (acordados → incertos)', 'Requisitos: ¿cuán claros? (acordados → inciertos)')[L])}</text>"
    b += box(700, 80, 200, 190, 'amber', 10) + text(800, 104, T('Also consider', 'Considere também', 'Considere también')[L], 13, 800, C['amber'][1])
    b += text(800, 140, T('regulation and contracts\ncustomer availability\nteam experience\ncan it be split into\nsmall usable pieces?\norganization culture', 'normas e contratos\ndisponibilidade do cliente\nexperiência da equipe\ndá para dividir em\npartes pequenas e úteis?\ncultura da organização', 'normativa y contratos\ndisponibilidad del cliente\nexperiencia del equipo\n¿se puede dividir en\npartes pequeñas y útiles?\ncultura de la organización')[L], 11, 700, INK)
    b += text(W / 2, 455, T('There is no single best method: choose for the situation, and adjust as you learn.', 'Não há um único melhor método: escolha conforme a situação e ajuste à medida que aprende.', 'No hay un único mejor método: elija según la situación y ajuste a medida que aprende.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v7-ch03-waterfall': v7_ch03_waterfall, 'v7-ch03-agile': v7_ch03_agile, 'v7-ch03-compare': v7_ch03_compare, 'v7-ch03-incr': v7_ch03_incr, 'v7-ch03-choose': v7_ch03_choose})


# ---------------------------------------------------------------- Chapter 4: starting a project
def v7_ch04_start(L):
    title = T('From idea to kickoff', 'Da ideia ao kickoff', 'De la idea al kickoff')[L]
    W, H = 920, 330; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Idea or need', 'Ideia ou necessidade', 'Idea o necesidad'), T('a problem or\nopportunity', 'um problema ou\noportunidade', 'un problema u\noportunidad')),
             ('violet', T('Business case', 'Caso de negócio', 'Caso de negocio'), T('options, costs,\nbenefits, risks', 'opções, custos,\nbenefícios, riscos', 'opciones, costos,\nbeneficios, riesgos')),
             ('blue', T('Approval', 'Aprovação', 'Aprobación'), T('portfolio or\nsponsor decides', 'portfólio ou\npatrocinador decide', 'portafolio o\npatrocinador decide')),
             ('green', T('Charter', 'Termo de abertura', 'Acta'), T('authorizes the\nproject and the PM', 'autoriza o projeto\ne o GP', 'autoriza el\nproyecto y al GP')),
             ('amber', T('Stakeholders', 'Partes interessadas', 'Interesados'), T('identify, analyze,\nplan engagement', 'identificar, analisar,\nplanejar o engajamento', 'identificar, analizar,\nplanificar la implicación')),
             ('rose', T('Kickoff', 'Kickoff', 'Kickoff'), T('align everyone and\nstart the work', 'alinhar todos e\ncomeçar o trabalho', 'alinear a todos y\nempezar el trabajo'))]
    b = _flow6(b, steps, L, h=190)
    b += text(W / 2, 292, T('Initiation answers: why are we doing this, what will we deliver, who decides and who is affected?', 'A iniciação responde: por que fazemos isso, o que vamos entregar, quem decide e quem é afetado?', 'El inicio responde: ¿por qué lo hacemos, qué entregaremos, quién decide y a quién afecta?')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch04_money(L):
    title = T('Financial measures in a business case', 'Medidas financeiras num caso de negócio', 'Medidas financieras en un caso de negocio')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', T('ROI (return on investment)', 'ROI (retorno sobre o investimento)', 'ROI (retorno de la inversión)'), T('(total benefits − total costs) ÷ total costs; higher is better, but ignores timing', '(benefícios totais − custos totais) ÷ custos totais; quanto maior melhor, mas ignora o tempo', '(beneficios totales − costos totales) ÷ costos totales; cuanto mayor mejor, pero ignora el tiempo')),
            ('green', T('Payback period', 'Payback (período de retorno)', 'Periodo de recuperación'), T('how long until cumulative benefits cover the costs; shorter is less risky', 'quanto tempo até os benefícios acumulados cobrirem os custos; mais curto é menos arriscado', 'cuánto tarda en cubrir los costos el beneficio acumulado; más corto es menos arriesgado')),
            ('violet', T('NPV (net present value)', 'VPL (valor presente líquido)', 'VAN (valor actual neto)'), T('future cash flows discounted to today, minus the investment; positive NPV adds value', 'fluxos futuros descontados para hoje, menos o investimento; VPL positivo agrega valor', 'flujos futuros descontados a hoy, menos la inversión; un VAN positivo aporta valor')),
            ('amber', T('IRR (internal rate of return)', 'TIR (taxa interna de retorno)', 'TIR (tasa interna de retorno)'), T('the discount rate at which NPV is zero; compare with the cost of money', 'a taxa de desconto em que o VPL é zero; compare com o custo do dinheiro', 'la tasa de descuento con la que el VAN es cero; compárela con el costo del dinero')),
            ('rose', T('TCO (total cost of ownership)', 'TCO (custo total de propriedade)', 'TCO (costo total de propiedad)'), T('purchase plus running, support, training and exit costs over the whole life', 'compra mais operação, suporte, treinamento e saída ao longo de toda a vida útil', 'compra más operación, soporte, formación y salida durante toda la vida útil'))]
    b = _rows6(b, rows, L, y0=52, step=64)
    b += text(W / 2, 384, T('Non-financial benefits count too: safety, compliance, reputation, customer and employee experience.', 'Benefícios não financeiros também contam: segurança, conformidade, reputação, experiência de clientes e funcionários.', 'Los beneficios no financieros también cuentan: seguridad, cumplimiento, reputación, experiencia de clientes y empleados.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch04_charter(L):
    title = T('What a project charter contains', 'O que um termo de abertura contém', 'Qué contiene un acta de constitución')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    b += f"<rect x='250' y='50' width='420' height='390' rx='8' fill='#ffffff' stroke='{LINE}' stroke-width='2'/>"
    b += f"<rect x='250' y='50' width='420' height='46' rx='8' fill='{C['blue'][0]}' stroke='{C['blue'][1]}' stroke-width='2'/>" + text(460, 79, T('PROJECT CHARTER', 'TERMO DE ABERTURA', 'ACTA DE CONSTITUCIÓN')[L], 15, 800, C['blue'][1])
    items = [T('Name, sponsor and project manager (with authority)', 'Nome, patrocinador e gerente de projeto (com autoridade)', 'Nombre, patrocinador y gerente (con autoridad)'),
             T('Purpose: the problem or opportunity', 'Propósito: o problema ou a oportunidade', 'Propósito: el problema o la oportunidad'),
             T('Measurable objectives and success criteria', 'Objetivos mensuráveis e critérios de sucesso', 'Objetivos medibles y criterios de éxito'),
             T('High-level scope: in and out', 'Escopo geral: o que entra e o que não entra', 'Alcance general: qué entra y qué no'),
             T('Key milestones and summary budget', 'Marcos principais e orçamento resumido', 'Hitos clave y presupuesto resumido'),
             T('Assumptions and constraints', 'Premissas e restrições', 'Supuestos y restricciones'),
             T('High-level risks', 'Riscos gerais', 'Riesgos generales'),
             T('Key stakeholders', 'Principais partes interessadas', 'Interesados clave'),
             T('Approval: sponsor signature and date', 'Aprovação: assinatura do patrocinador e data', 'Aprobación: firma del patrocinador y fecha')]
    for i, it in enumerate(items):
        y = 124 + i * 34
        b += f"<rect x='272' y='{y - 13}' width='16' height='16' rx='3' fill='{C['green'][0]}' stroke='{C['green'][1]}' stroke-width='1.5'/>" + f"<path d='M275,{y - 5} l4,4 l7,-8' fill='none' stroke='{C['green'][1]}' stroke-width='2'/>"
        b += text(300, y, it[L], 12, 700, INK, anchor='start')
    b += text(130, 200, T('Usually\n1 to 3 pages', 'Em geral\n1 a 3 páginas', 'Normalmente\n1 a 3 páginas')[L], 12, 800, MUTED)
    b += text(790, 200, T('Signed by the\nsponsor: the project\nofficially exists', 'Assinado pelo\npatrocinador: o projeto\npassa a existir', 'Firmada por el\npatrocinador: el proyecto\nexiste oficialmente')[L], 12, 800, MUTED)
    return svg(W, H, b, title)


def v7_ch04_grid(L):
    title = T('Stakeholder power/interest grid', 'Matriz de poder e interesse das partes interessadas', 'Matriz de poder e interés de los interesados')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    x0, y0, w, h = 190, 60, 540, 340
    q = [(x0, y0, 'amber', T('Keep satisfied', 'Manter satisfeitos', 'Mantener satisfechos')), (x0 + w / 2, y0, 'rose', T('Manage closely', 'Gerenciar de perto', 'Gestionar de cerca')),
         (x0, y0 + h / 2, 'slate', T('Monitor', 'Monitorar', 'Monitorear')), (x0 + w / 2, y0 + h / 2, 'blue', T('Keep informed', 'Manter informados', 'Mantener informados'))]
    for x, y, col, n in q:
        b += f"<rect x='{x}' y='{y}' width='{w / 2}' height='{h / 2}' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.5'/>" + text(x + w / 4, y + h / 2 - 14, n[L], 14, 800, C[col][1])
    pts = [(5, 4.4, T('Directors', 'Diretores', 'Directores')), (4.0, 4.4, T('Teachers', 'Professores', 'Profesores')), (2, 4, T('Parents', 'Pais', 'Padres')),
           (5, 2, T('Finance', 'Financeiro', 'Finanzas')), (2, 4.6, T('IT support', 'Suporte de TI', 'Soporte TI')), (4.2, 1.2, T('Regulator', 'Regulador', 'Regulador')), (1, 3.6, T('Students', 'Alunos', 'Alumnos'))]
    for pw, it, n in pts:
        x = x0 + (it - 0.5) / 5 * w
        y = y0 + h - (pw - 0.5) / 5 * h
        b += f"<circle cx='{x}' cy='{y}' r='7' fill='{INK}'/>" + text(x + 10, y + 4, n[L], 11.5, 800, INK, anchor='start')
    b += arrow(x0, y0 + h, x0 + w + 20, y0 + h) + arrow(x0, y0 + h, x0, y0 - 16)
    b += text(x0 + w / 2, y0 + h + 30, T('Interest in the project →', 'Interesse no projeto →', 'Interés en el proyecto →')[L], 12, 800, INK)
    b += f"<text x='{x0 - 22}' y='{y0 + h / 2}' font-size='12' font-weight='800' fill='{INK}' text-anchor='middle' transform='rotate(-90 {x0 - 22} {y0 + h / 2})' {FONT}>{esc(T('Power / influence →', 'Poder / influência →', 'Poder / influencia →')[L])}</text>"
    b += text(W / 2, 455, T('Positions change during the project: review the grid at each phase.', 'As posições mudam durante o projeto: revise a matriz a cada fase.', 'Las posiciones cambian durante el proyecto: revise la matriz en cada fase.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch04_kickoff(L):
    title = T('A kickoff meeting agenda', 'Uma pauta de reunião de kickoff', 'Una agenda de reunión de kickoff')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', T('Why (sponsor)', 'Por quê (patrocinador)', 'Por qué (patrocinador)'), T('the problem, the business case and what success looks like', 'o problema, o caso de negócio e como será o sucesso', 'el problema, el caso de negocio y cómo será el éxito')),
            ('blue', T('What', 'O quê', 'Qué'), T('scope in and out, key deliverables and milestones', 'escopo dentro e fora, principais entregas e marcos', 'alcance dentro y fuera, entregables e hitos clave')),
            ('green', T('Who', 'Quem', 'Quién'), T('roles and responsibilities (RACI), decision rights, escalation path', 'papéis e responsabilidades (RACI), direitos de decisão, caminho de escalonamento', 'roles y responsabilidades (RACI), derechos de decisión, vía de escalado')),
            ('violet', T('How', 'Como', 'Cómo'), T('delivery approach, meetings, tools, reporting and communication plan', 'abordagem de entrega, reuniões, ferramentas, relatórios e plano de comunicação', 'enfoque de entrega, reuniones, herramientas, informes y plan de comunicaciones')),
            ('amber', T('Risks and questions', 'Riscos e perguntas', 'Riesgos y preguntas'), T('known risks, assumptions to check, open questions', 'riscos conhecidos, premissas a verificar, perguntas em aberto', 'riesgos conocidos, supuestos a comprobar, preguntas abiertas')),
            ('slate', T('Next steps', 'Próximos passos', 'Próximos pasos'), T('first actions with owners and dates; send notes the same day', 'primeiras ações com responsáveis e datas; envie a ata no mesmo dia', 'primeras acciones con responsables y fechas; envíe el acta el mismo día'))]
    b = _rows6(b, rows, L, y0=50, step=58)
    return svg(W, H, b, title)


FIGS.update({'v7-ch04-start': v7_ch04_start, 'v7-ch04-money': v7_ch04_money, 'v7-ch04-charter': v7_ch04_charter, 'v7-ch04-grid': v7_ch04_grid, 'v7-ch04-kickoff': v7_ch04_kickoff})


# ---------------------------------------------------------------- Chapter 5: scope and schedule
def v7_ch05_reqs(L):
    title = T('Gathering requirements: kinds and techniques', 'Levantamento de requisitos: tipos e técnicas', 'Recogida de requisitos: tipos y técnicas')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('rose', T('Business requirements', 'Requisitos de negócio', 'Requisitos de negocio'), T('why: the outcome the organization needs ("ship 30% more orders a day")', 'por quê: o resultado de que a organização precisa ("expedir 30% mais pedidos por dia")', 'por qué: el resultado que necesita la organización ("enviar un 30% más de pedidos al día")')),
            ('blue', T('Functional requirements', 'Requisitos funcionais', 'Requisitos funcionales'), T('what the solution does ("pickers scan each item before packing")', 'o que a solução faz ("os separadores leem cada item antes de embalar")', 'qué hace la solución ("los preparadores escanean cada artículo antes de empaquetar")')),
            ('violet', T('Non-functional requirements', 'Requisitos não funcionais', 'Requisitos no funcionales'), T('how well: performance, availability, security, usability ("scan answers in under 1 s")', 'quão bem: desempenho, disponibilidade, segurança, usabilidade ("leitura responde em menos de 1 s")', 'cuán bien: rendimiento, disponibilidad, seguridad, usabilidad ("el escaneo responde en menos de 1 s")')),
            ('amber', T('Transition requirements', 'Requisitos de transição', 'Requisitos de transición'), T('what is needed to move from today to the new state: data migration, training, cutover', 'o que é preciso para passar de hoje ao novo estado: migração de dados, treinamento, virada', 'lo necesario para pasar de hoy al nuevo estado: migración de datos, formación, corte')),
            ('green', T('Techniques', 'Técnicas', 'Técnicas'), T('interviews, workshops, observation (job shadowing), surveys, prototypes, document review, focus groups', 'entrevistas, oficinas, observação (acompanhar o trabalho), questionários, protótipos, análise de documentos, grupos focais', 'entrevistas, talleres, observación (acompañar el trabajo), encuestas, prototipos, revisión de documentos, grupos focales'))]
    b = _rows6(b, rows, L, y0=52, step=66)
    b += text(W / 2, 400, T('Good requirements are clear, testable, prioritized and traceable to a business need.', 'Bons requisitos são claros, testáveis, priorizados e rastreáveis até uma necessidade de negócio.', 'Los buenos requisitos son claros, comprobables, priorizados y trazables hasta una necesidad de negocio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch05_wbs(L):
    title = T('A work breakdown structure (WBS)', 'Uma estrutura analítica do projeto (EAP)', 'Una estructura de desglose del trabajo (EDT)')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(330, 50, 260, 46, 'slate', 10) + text(460, 79, T('1 Distribution center IT', '1 TI do centro de distribuição', '1 TI del centro de distribución')[L], 13, 800, C['slate'][1])
    cols = [('blue', T('1.1 Network', '1.1 Rede', '1.1 Red'), [T('1.1.1 Design', '1.1.1 Desenho', '1.1.1 Diseño'), T('1.1.2 Cabling', '1.1.2 Cabeamento', '1.1.2 Cableado'), T('1.1.3 Wi-Fi', '1.1.3 Wi-Fi', '1.1.3 Wifi')]),
            ('violet', T('1.2 Warehouse system', '1.2 Sistema de armazém', '1.2 Sistema de almacén'), [T('1.2.1 Configuration', '1.2.1 Configuração', '1.2.1 Configuración'), T('1.2.2 Data load', '1.2.2 Carga de dados', '1.2.2 Carga de datos'), T('1.2.3 Integration', '1.2.3 Integração', '1.2.3 Integración')]),
            ('green', T('1.3 Devices', '1.3 Dispositivos', '1.3 Dispositivos'), [T('1.3.1 Scanners', '1.3.1 Leitores', '1.3.1 Escáneres'), T('1.3.2 Label printers', '1.3.2 Impressoras de etiqueta', '1.3.2 Impresoras de etiquetas'), T('1.3.3 Workstations', '1.3.3 Estações', '1.3.3 Puestos')]),
            ('amber', T('1.4 People and go-live', '1.4 Pessoas e virada', '1.4 Personas y arranque'), [T('1.4.1 Training', '1.4.1 Treinamento', '1.4.1 Formación'), T('1.4.2 Go-live test', '1.4.2 Teste de virada', '1.4.2 Prueba de arranque'), T('1.4.3 Project management', '1.4.3 Gerência do projeto', '1.4.3 Gestión del proyecto')])]
    for i, (col, n, kids) in enumerate(cols):
        x = 30 + i * 225
        b += f"<path d='M460,96 L460,116 L{x + 100},116 L{x + 100},130' fill='none' stroke='{MUTED}' stroke-width='2'/>"
        b += box(x, 130, 200, 46, col, 10) + text(x + 100, 159, n[L], 12.5, 800, C[col][1])
        for k, kid in enumerate(kids):
            y = 200 + k * 56
            b += f"<path d='M{x + 18},176 L{x + 18},{y + 21} L{x + 30},{y + 21}' fill='none' stroke='{MUTED}' stroke-width='1.6'/>"
            b += f"<rect x='{x + 30}' y='{y}' width='170' height='42' rx='8' fill='#ffffff' stroke='{C[col][1]}' stroke-width='1.6'/>" + text(x + 115, y + 26, kid[L], 11.5, 700, INK)
    b += text(W / 2, 395, T('Deliverables on top, work packages at the bottom. The WBS covers 100% of the scope, and nothing outside it.', 'Entregas em cima, pacotes de trabalho embaixo. A EAP cobre 100% do escopo, e nada fora dele.', 'Entregables arriba, paquetes de trabajo abajo. La EDT cubre el 100% del alcance, y nada fuera de él.')[L], 11.5, 800, INK)
    b += text(W / 2, 416, T('Each work package has an owner, an estimate and a description in the WBS dictionary.', 'Cada pacote de trabalho tem um responsável, uma estimativa e uma descrição no dicionário da EAP.', 'Cada paquete de trabajo tiene un responsable, una estimación y una descripción en el diccionario de la EDT.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch05_deps(L):
    title = T('Four kinds of dependency between tasks', 'Quatro tipos de dependência entre tarefas', 'Cuatro tipos de dependencia entre tareas')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    kinds = [('blue', T('Finish-to-start (FS): most common', 'Término-início (TI/FS): o mais comum', 'Fin-inicio (FC/FS): el más común'), T('install cabling, then install Wi-Fi access points', 'instalar o cabeamento, depois os pontos de acesso', 'instalar el cableado y después los puntos de acceso'), (60, 130), (200, 130)),
             ('green', T('Start-to-start (SS)', 'Início-início (II/SS)', 'Inicio-inicio (CC/SS)'), T('start testing once building has started', 'começar os testes quando a construção começar', 'empezar las pruebas cuando empiece la construcción'), (60, 150), (100, 150)),
             ('violet', T('Finish-to-finish (FF)', 'Término-término (TT/FF)', 'Fin-fin (FF)'), T('documentation finishes when development finishes', 'a documentação termina quando o desenvolvimento termina', 'la documentación termina cuando termina el desarrollo'), (60, 150), (110, 100)),
             ('amber', T('Start-to-finish (SF): rare', 'Início-término (IT/SF): raro', 'Inicio-fin (CF/SF): raro'), T('the old system can stop only when the new one starts', 'o sistema antigo só pode parar quando o novo começar', 'el sistema antiguo solo puede parar cuando empiece el nuevo'), (160, 120), (40, 120))]
    for i, (col, n, ex, (ax, aw), (bx, bw)) in enumerate(kinds):
        y = 56 + i * 88
        b += text(30, y + 14, n[L], 13, 800, C[col][1], anchor='start') + text(30, y + 34, ex[L], 11, 700, MUTED, anchor='start')
        ox = 520
        b += f"<rect x='{ox + ax}' y='{y}' width='{aw}' height='22' rx='4' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.6'/>" + text(ox + ax + aw / 2, y + 15, 'A', 11, 800, C[col][1])
        b += f"<rect x='{ox + bx}' y='{y + 36}' width='{bw}' height='22' rx='4' fill='#ffffff' stroke='{C[col][1]}' stroke-width='1.6'/>" + text(ox + bx + bw / 2, y + 51, 'B', 11, 800, C[col][1])
        if i == 0:
            b += f"<path d='M{ox + ax + aw},{y + 11} L{ox + ax + aw + 10},{y + 11} L{ox + ax + aw + 10},{y + 47} L{ox + bx},{y + 47}' fill='none' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/>"
        elif i == 1:
            b += f"<path d='M{ox + ax},{y + 11} L{ox + ax - 14},{y + 11} L{ox + ax - 14},{y + 47} L{ox + bx},{y + 47}' fill='none' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/>"
        elif i == 2:
            b += f"<path d='M{ox + ax + aw},{y + 11} L{ox + ax + aw + 14},{y + 11} L{ox + ax + aw + 14},{y + 47} L{ox + bx + bw},{y + 47}' fill='none' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/>"
        else:
            b += f"<path d='M{ox + ax},{y + 11} L{ox + ax - 14},{y + 11} L{ox + ax - 14},{y + 47} L{ox + bx + bw},{y + 47}' fill='none' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/>"
    b += text(W / 2, 410, T('Leads overlap tasks (B starts before A finishes); lags add waiting time (concrete must cure for 2 days).', 'Antecipações sobrepõem tarefas (B começa antes de A terminar); esperas acrescentam tempo (o concreto precisa curar 2 dias).', 'Los adelantos solapan tareas (B empieza antes de que termine A); los retrasos añaden espera (el hormigón debe fraguar 2 días).')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch05_cpm(L):
    title = T('Critical path: the longest chain of dependent tasks', 'Caminho crítico: a cadeia mais longa de tarefas dependentes', 'Camino crítico: la cadena más larga de tareas dependientes')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    nodes = {'A': (70, 200, T('A Survey', 'A Vistoria', 'A Visita'), 3), 'B': (200, 200, T('B Design', 'B Desenho', 'B Diseño'), 5), 'D': (200, 330, T('D Cabling', 'D Cabeamento', 'D Cableado'), 8),
             'C': (340, 100, T('C Order', 'C Compra', 'C Pedido'), 10), 'F': (400, 200, T('F WMS config', 'F Config. WMS', 'F Config. WMS'), 15), 'E': (510, 100, T('E Install', 'E Instalação', 'E Instalación'), 4),
             'H': (600, 300, T('H Training', 'H Treinamento', 'H Formación'), 4), 'G': (640, 200, T('G Scanners', 'G Leitores', 'G Escáneres'), 5), 'I': (820, 200, T('I Go-live test', 'I Teste final', 'I Prueba final'), 3)}
    edges = [('A', 'B'), ('A', 'D'), ('B', 'C'), ('B', 'F'), ('C', 'E'), ('D', 'E'), ('E', 'G'), ('F', 'G'), ('F', 'H'), ('G', 'I'), ('H', 'I')]
    crit = {('A', 'B'), ('B', 'F'), ('F', 'G'), ('G', 'I')}
    for a, c in edges:
        x1, y1 = nodes[a][0] + 50, nodes[a][1]
        x2, y2 = nodes[c][0] - 52, nodes[c][1]
        on = (a, c) in crit
        b += f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{C['rose'][1] if on else MUTED}' stroke-width='{3.5 if on else 1.8}' marker-end='url(#ar)'/>"
    critn = {'A', 'B', 'F', 'G', 'I'}
    for k, (x, y, n, d) in nodes.items():
        col = 'rose' if k in critn else 'slate'
        b += f"<rect x='{x - 52}' y='{y - 26}' width='104' height='52' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='{2.5 if k in critn else 1.5}'/>"
        b += text(x, y - 4, n[L], 11.5, 800, C[col][1]) + text(x, y + 14, T(f'{d} days', f'{d} dias', f'{d} días')[L], 10.5, 700, INK)
    b += text(W / 2, 382, T('Critical path A-B-F-G-I = 3 + 5 + 15 + 5 + 3 = 31 days. Any delay on it delays the whole project.', 'Caminho crítico A-B-F-G-I = 3 + 5 + 15 + 5 + 3 = 31 dias. Qualquer atraso nele atrasa o projeto inteiro.', 'Camino crítico A-B-F-G-I = 3 + 5 + 15 + 5 + 3 = 31 días. Cualquier retraso en él retrasa todo el proyecto.')[L], 12, 800, INK)
    b += text(W / 2, 404, T('Tasks off the path have float: cabling (D) could slip 8 days without moving the end date.', 'Tarefas fora do caminho têm folga: o cabeamento (D) pode atrasar 8 dias sem mudar a data final.', 'Las tareas fuera del camino tienen holgura: el cableado (D) puede retrasarse 8 días sin mover la fecha final.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch05_estimate(L):
    title = T('Estimating techniques', 'Técnicas de estimativa', 'Técnicas de estimación')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('slate', T('Analogous (top-down)', 'Análoga (de cima para baixo)', 'Análoga (de arriba abajo)'), T('based on a similar past project; quick, less accurate ("the last DC took 6 weeks")', 'com base num projeto parecido anterior; rápida, menos precisa ("o último CD levou 6 semanas")', 'basada en un proyecto anterior parecido; rápida, menos precisa ("el último CD tardó 6 semanas")')),
            ('blue', T('Parametric', 'Paramétrica', 'Paramétrica'), T('a unit rate times quantity ("120 cable points × 1.5 hours each")', 'uma taxa por unidade vezes a quantidade ("120 pontos de rede × 1,5 hora cada")', 'una tasa por unidad por la cantidad ("120 puntos de red × 1,5 horas cada uno")')),
            ('green', T('Bottom-up', 'De baixo para cima (bottom-up)', 'De abajo arriba (bottom-up)'), T('estimate each work package and add up; slower, most accurate', 'estimar cada pacote de trabalho e somar; mais lenta, mais precisa', 'estimar cada paquete de trabajo y sumar; más lenta, más precisa')),
            ('violet', T('Three-point (PERT)', 'Três pontos (PERT)', 'Tres puntos (PERT)'), T('optimistic, most likely, pessimistic: expected = (O + 4M + P) ÷ 6', 'otimista, mais provável, pessimista: esperado = (O + 4M + P) ÷ 6', 'optimista, más probable, pesimista: esperado = (O + 4M + P) ÷ 6')),
            ('amber', T('Expert judgment and relative sizing', 'Opinião especializada e estimativa relativa', 'Juicio experto y estimación relativa'), T('people who did it before; agile teams use story points and planning poker (chapter 11)', 'quem já fez antes; times ágeis usam pontos de história e planning poker (capítulo 11)', 'quienes ya lo hicieron; los equipos ágiles usan puntos de historia y planning poker (capítulo 11)'))]
    b = _rows6(b, rows, L, y0=52, step=66)
    b += text(W / 2, 400, T('Estimates are ranges, not promises: say how confident you are and update as you learn.', 'Estimativas são faixas, não promessas: diga o quanto você está confiante e atualize à medida que aprende.', 'Las estimaciones son rangos, no promesas: diga cuán seguro está y actualícelas al aprender.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v7-ch05-reqs': v7_ch05_reqs, 'v7-ch05-wbs': v7_ch05_wbs, 'v7-ch05-deps': v7_ch05_deps, 'v7-ch05-cpm': v7_ch05_cpm, 'v7-ch05-estimate': v7_ch05_estimate})


# ---------------------------------------------------------------- Chapter 6: resources, budget and procurement
def v7_ch06_raci(L):
    title = T('A RACI matrix: who does what', 'Uma matriz RACI: quem faz o quê', 'Una matriz RACI: quién hace qué')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    people = [T('Camila (PM)', 'Camila (GP)', 'Camila (GP)'), T('Diego (infra)', 'Diego (infra)', 'Diego (infra)'), T('Larissa (systems)', 'Larissa (sistemas)', 'Larissa (sistemas)'), T('Vendor', 'Fornecedor', 'Proveedor'), T('Clinic ops', 'Operação', 'Operaciones')]
    tasks = [(T('Approve room layout', 'Aprovar o leiaute das salas', 'Aprobar la distribución de las salas'), 'A C R I C'),
             (T('Install video equipment', 'Instalar os equipamentos de vídeo', 'Instalar los equipos de vídeo'), 'I A C R I'),
             (T('Integrate with patient records', 'Integrar com o prontuário', 'Integrar con la historia clínica'), 'A C R R -'),
             (T('Configure network', 'Configurar a rede', 'Configurar la red'), 'A R - C -'),
             (T('Train clinic staff', 'Treinar as equipes', 'Formar al personal'), 'A I C R R')]
    colors = {'R': 'blue', 'A': 'rose', 'C': 'amber', 'I': 'slate'}
    x0, y0, cw, rh = 300, 60, 118, 46
    for j, p in enumerate(people):
        b += text(x0 + j * cw + cw / 2, y0 + 26, p[L], 11.5, 800, INK)
    for i, (tk, roles) in enumerate(tasks):
        y = y0 + 40 + i * rh
        b += f"<rect x='30' y='{y}' width='{x0 - 40 + len(people) * cw}' height='{rh - 6}' rx='6' fill='{'#f8fafc' if i % 2 else '#ffffff'}' stroke='{LINE}' stroke-width='1'/>"
        b += text(44, y + 25, tk[L], 12, 700, INK, anchor='start')
        for j, r in enumerate(roles.split()):
            if r == '-':
                continue
            cx = x0 + j * cw + cw / 2
            b += f"<rect x='{cx - 18}' y='{y + 6}' width='36' height='28' rx='6' fill='{C[colors[r]][0]}' stroke='{C[colors[r]][1]}' stroke-width='1.6'/>" + text(cx, y + 26, r, 14, 800, C[colors[r]][1])
    leg = [('blue', T('R = Responsible: does the work', 'R = Responsável: executa o trabalho', 'R = Responsable: hace el trabajo')),
           ('rose', T('A = Accountable: approves; exactly one per task', 'A = Aprovador: responde pelo resultado; só um por tarefa', 'A = Aprobador: responde del resultado; solo uno por tarea')),
           ('amber', T('C = Consulted: asked before (two-way)', 'C = Consultado: ouvido antes (mão dupla)', 'C = Consultado: se le pregunta antes (doble vía)')),
           ('slate', T('I = Informed: told after (one-way)', 'I = Informado: avisado depois (mão única)', 'I = Informado: se le avisa después (una vía)'))]
    for k, (col, s) in enumerate(leg):
        x = 30 + (k % 2) * 440; y = 350 + (k // 2) * 34
        b += f"<rect x='{x}' y='{y}' width='26' height='22' rx='5' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.6'/>" + text(x + 36, y + 16, s[L], 12, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v7_ch06_budget(L):
    title = T('How a project budget is built', 'Como se monta o orçamento do projeto', 'Cómo se construye el presupuesto del proyecto')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    layers = [('blue', T('Work package estimates (bottom-up)', 'Estimativas dos pacotes de trabalho (bottom-up)', 'Estimaciones de los paquetes de trabajo (bottom-up)'), 1920, 0),
              ('amber', T('+ Contingency reserve: for identified risks ("known unknowns")', '+ Reserva de contingência: para riscos identificados ("incógnitas conhecidas")', '+ Reserva de contingencia: para riesgos identificados ("incógnitas conocidas")'), 160, 1920),
              ('violet', T('+ Management reserve: for unforeseen work ("unknown unknowns")', '+ Reserva gerencial: para o imprevisto ("incógnitas desconhecidas")', '+ Reserva de gestión: para lo imprevisto ("incógnitas desconocidas")'), 104, 2080)]
    sc = 0.13
    base_y = 390
    for i, (col, n, v, start) in enumerate(layers):
        x = 80 + i * 120
        y = base_y - (start + v) * sc
        b += f"<rect x='{x}' y='{y:.1f}' width='96' height='{v * sc:.1f}' rx='4' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.8'/>"
        b += text(x + 48, y - 8, f'{v:,}'.replace(',', '.' if L != 'en' else ','), 12, 800, C[col][1])
        if i:
            b += f"<line x1='{x - 24}' y1='{base_y - start * sc:.1f}' x2='{x}' y2='{base_y - start * sc:.1f}' stroke='{MUTED}' stroke-width='1.2' stroke-dasharray='4 3'/>"
    b += f"<line x1='60' y1='{base_y}' x2='440' y2='{base_y}' stroke='{INK}' stroke-width='1.5'/>"
    for i, (col, n, v, start) in enumerate(layers):
        y = 70 + i * 66
        b += box(470, y, 420, 56, col, 8) + text(486, y + 24, n[L], 11.5, 800, C[col][1], anchor='start', wrapn=58)
    b += text(470, 290, T('Work packages + contingency = cost baseline (2,080)', 'Pacotes + contingência = linha de base de custos (2.080)', 'Paquetes + contingencia = línea base de costos (2.080)')[L], 12.5, 800, INK, anchor='start')
    b += text(470, 314, T('Cost baseline + management reserve = project budget (2,184)', 'Linha de base + reserva gerencial = orçamento do projeto (2.184)', 'Línea base + reserva de gestión = presupuesto del proyecto (2.184)')[L], 12.5, 800, INK, anchor='start')
    b += text(470, 346, T('The PM manages the contingency reserve; using the management reserve needs sponsor approval and a change to the baseline.', 'O GP administra a reserva de contingência; usar a reserva gerencial exige aprovação do patrocinador e mudança da linha de base.', 'El gerente de proyecto administra la reserva de contingencia; usar la reserva de gestión exige aprobación del patrocinador y cambiar la línea base.')[L], 11, 700, MUTED, anchor='start', wrapn=70)
    b += text(250, 418, T('R$ thousands, telemedicine project', 'R$ mil, projeto de telemedicina', 'R$ miles, proyecto de telemedicina')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch06_scurve(L):
    title = T('Time-phased cost baseline (S-curve) and funding limits', 'Linha de base de custos no tempo (curva S) e limites de recursos', 'Línea base de costos en el tiempo (curva S) y límites de financiación')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    cum = [0, 336, 1370, 1625, 1836, 2048, 2080]
    staged = [0, 336, 980, 1430, 1836, 2047, 2080]
    x0, y0, w, h = 110, 350, 560, 270
    sx = lambda m: x0 + m * w / 6
    sy = lambda v: y0 - v * h / 2300
    for v in range(0, 2400, 500):
        b += f"<line x1='{x0}' y1='{sy(v):.1f}' x2='{x0 + w}' y2='{sy(v):.1f}' stroke='{LINE}' stroke-width='1'/>" + text(x0 - 10, sy(v) + 4, f'{v:,}'.replace(',', '.' if L != 'en' else ','), 10.5, 600, MUTED, anchor='end')
    for m in range(7):
        b += text(sx(m), y0 + 20, str(m), 11, 700, MUTED)
    b += text(x0 + w / 2, y0 + 38, T('month', 'mês', 'mes')[L], 11, 700, MUTED)
    fund = f"M{sx(0)},{sy(1450)} H{sx(3)} V{sy(2200)} H{sx(6)}"
    b += f"<path d='{fund}' fill='none' stroke='{C['rose'][1]}' stroke-width='2.5' stroke-dasharray='8 5'/>"
    for series, col, wd in ((cum, 'slate', 2.2), (staged, 'blue', 3.2)):
        d = 'M' + ' L'.join(f'{sx(m):.1f},{sy(v):.1f}' for m, v in enumerate(series))
        b += f"<path d='{d}' fill='none' stroke='{C[col][1]}' stroke-width='{wd}'/>"
        b += ''.join(f"<circle cx='{sx(m):.1f}' cy='{sy(v):.1f}' r='3.5' fill='{C[col][1]}'/>" for m, v in enumerate(series))
    b += f"<circle cx='{sx(3):.1f}' cy='{sy(1625):.1f}' r='9' fill='none' stroke='{C['rose'][1]}' stroke-width='2'/>"
    notes = [('rose', T('Funding limit: money released in two tranches (1,450 by month 3; 2,200 by month 6)', 'Limite de recursos: dinheiro liberado em duas parcelas (1.450 até o mês 3; 2.200 até o mês 6)', 'Límite de financiación: dinero liberado en dos tramos (1.450 hasta el mes 3; 2.200 hasta el mes 6)')),
             ('slate', T('First plan: paying all equipment in month 2 goes over the limit in month 3', 'Primeiro plano: pagar todo o equipamento no mês 2 estoura o limite no mês 3', 'Primer plan: pagar todo el equipo en el mes 2 supera el límite en el mes 3')),
             ('blue', T('Revised plan: staged payments keep the cumulative spend under the limit', 'Plano revisto: pagamentos parcelados mantêm o gasto acumulado abaixo do limite', 'Plan revisado: los pagos escalonados mantienen el gasto acumulado bajo el límite'))]
    for i, (col, s) in enumerate(notes):
        y = 90 + i * 86
        b += box(700, y, 196, 74, col, 8) + text(798, y + 22, s[L], 10.5, 700, INK, wrapn=30)
    b += text(W / 2, 420, T('Burn rate = spend per period. The steep middle of the S is when equipment and contractors are paid.', 'Taxa de consumo (burn rate) = gasto por período. O meio inclinado do S é quando se pagam equipamentos e terceiros.', 'Tasa de consumo (burn rate) = gasto por período. La parte empinada de la S es cuando se pagan equipos y terceros.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch06_procure(L):
    title = T('The procurement process', 'O processo de aquisição', 'El proceso de adquisición')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Make or buy?', 'Fazer ou comprar?', '¿Hacer o comprar?'), T('build in-house, buy, rent or subscribe', 'fazer internamente, comprar, alugar ou assinar', 'hacer internamente, comprar, alquilar o suscribir')),
             ('blue', T('Define the need', 'Definir a necessidade', 'Definir la necesidad'), T('statement of work (SOW), criteria, budget', 'declaração de trabalho (SOW), critérios, orçamento', 'enunciado del trabajo (SOW), criterios, presupuesto')),
             ('violet', T('Ask the market', 'Consultar o mercado', 'Consultar al mercado'), T('RFI to learn, RFQ for a price, RFP for a solution', 'RFI para conhecer, RFQ para preço, RFP para solução', 'RFI para conocer, RFQ para precio, RFP para solución')),
             ('amber', T('Select', 'Selecionar', 'Seleccionar'), T('mandatory criteria, weighted scoring, total cost, references', 'critérios obrigatórios, pontuação ponderada, custo total, referências', 'criterios obligatorios, puntuación ponderada, costo total, referencias')),
             ('green', T('Contract', 'Contratar', 'Contratar'), T('negotiate; sign NDA, MSA, SOW, SLA; issue the PO', 'negociar; assinar NDA, MSA, SOW, SLA; emitir o pedido de compra', 'negociar; firmar NDA, MSA, SOW, SLA; emitir la orden de compra')),
             ('teal', T('Manage and close', 'Gerir e encerrar', 'Gestionar y cerrar'), T('check deliverables, approve invoices, change orders, final acceptance', 'conferir entregas, aprovar faturas, aditivos, aceite final', 'revisar entregables, aprobar facturas, cambios, aceptación final'))]
    n = len(steps); w = (860 - 12 * (n - 1)) / n
    for i, (col, nm, d) in enumerate(steps):
        x = 30 + i * (w + 12)
        b += box(x, 70, w, 230, col, 12) + text(x + w / 2, 100, str(i + 1), 22, 800, C[col][1]) + text(x + w / 2, 132, nm[L], 13, 800, C[col][1], wrapn=14) + text(x + w / 2, 186, d[L], 10.5, 700, INK, wrapn=18)
        if i < n - 1:
            b += arrow(x + w, 185, x + w + 12, 185)
    b += text(W / 2, 340, T('Agree the evaluation criteria and weights before the proposals arrive, and compare the total cost of ownership, not the headline price.', 'Defina os critérios e pesos antes de receber as propostas e compare o custo total de propriedade, não o preço de capa.', 'Defina los criterios y pesos antes de recibir las propuestas y compare el costo total de propiedad, no el precio de portada.')[L], 12, 800, INK, wrapn=110)
    b += text(W / 2, 392, T('In Brazilian public bodies the same steps follow Law 14.133/2021: DFD, ETP, terms of reference and, for common goods and services, the pregão.', 'Em órgãos públicos brasileiros os mesmos passos seguem a Lei 14.133/2021: DFD, ETP, termo de referência e, para bens e serviços comuns, o pregão.', 'En los organismos públicos de Brasil los mismos pasos siguen la Ley 14.133/2021: DFD, ETP, término de referencia y, para bienes y servicios comunes, el pregão.')[L], 11, 700, MUTED, wrapn=120)
    return svg(W, H, b, title)


def v7_ch06_contracts(L):
    title = T('Contract types: who carries the cost risk', 'Tipos de contrato: quem assume o risco de custo', 'Tipos de contrato: quién asume el riesgo de costo')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += f"<defs><linearGradient id='rk' x1='0' x2='1'><stop offset='0' stop-color='{C['rose'][0]}'/><stop offset='1' stop-color='{C['blue'][0]}'/></linearGradient></defs>"
    b += f"<rect x='30' y='60' width='860' height='34' rx='8' fill='url(#rk)' stroke='{LINE}'/>"
    b += text(44, 82, T('← more risk for the seller', '← mais risco para o fornecedor', '← más riesgo para el proveedor')[L], 12, 800, C['rose'][1], anchor='start')
    b += text(876, 82, T('more risk for the buyer →', 'mais risco para o comprador →', 'más riesgo para el comprador →')[L], 12, 800, C['blue'][1], anchor='end')
    cols = [('rose', T('Fixed price', 'Preço fixo', 'Precio fijo'), T('One agreed price for a clearly defined scope. Variants add an incentive fee or an adjustment for inflation.', 'Um preço acordado para um escopo bem definido. Variantes incluem incentivo ou reajuste pela inflação.', 'Un precio acordado para un alcance bien definido. Hay variantes con incentivo o ajuste por inflación.'), T('Best when the work is well understood: installing 12 rooms to a standard design.', 'Melhor quando o trabalho é bem conhecido: montar 12 salas num padrão definido.', 'Mejor cuando el trabajo se conoce bien: montar 12 salas con un diseño estándar.')),
            ('amber', T('Time and materials (T&M)', 'Tempo e material (T&M)', 'Tiempo y materiales (T&M)'), T('Pay an hourly or daily rate plus materials. Add a not-to-exceed cap to limit the total.', 'Paga-se uma taxa por hora ou dia mais materiais. Inclua um teto máximo para limitar o total.', 'Se paga una tarifa por hora o día más materiales. Añada un tope máximo para limitar el total.'), T('Good for uncertain or small work: integration with the patient records system.', 'Bom para trabalho incerto ou pequeno: integração com o prontuário.', 'Bueno para trabajo incierto o pequeño: integración con la historia clínica.')),
            ('blue', T('Cost-reimbursable', 'Custo reembolsável', 'Costo reembolsable'), T('The buyer pays the actual costs plus a fee: fixed fee, incentive fee or award fee.', 'O comprador paga os custos reais mais uma remuneração: fixa, de incentivo ou por desempenho.', 'El comprador paga los costos reales más una remuneración: fija, de incentivo o por desempeño.'), T('Used for research or work whose scope can\'t be defined at the start; needs close cost auditing.', 'Usado em pesquisa ou trabalho cujo escopo não se define no início; exige auditoria de custos.', 'Se usa en investigación o trabajo cuyo alcance no se define al inicio; exige auditoría de costos.'))]
    for i, (col, n, d, e) in enumerate(cols):
        x = 30 + i * 296
        b += box(x, 112, 268, 250, col, 12) + text(x + 134, 144, n[L], 14, 800, C[col][1]) + text(x + 134, 180, d[L], 11, 700, INK, wrapn=36) + text(x + 134, 290, e[L], 10.5, 700, MUTED, wrapn=38)
    b += text(W / 2, 396, T('Whatever the type, the statement of work (SOW) says what will be delivered and how it will be accepted.', 'Seja qual for o tipo, a declaração de trabalho (SOW) diz o que será entregue e como será aceito.', 'Sea cual sea el tipo, el enunciado del trabajo (SOW) dice qué se entrega y cómo se acepta.')[L], 11.5, 800, INK)
    return svg(W, H, b, title)


FIGS.update({'v7-ch06-raci': v7_ch06_raci, 'v7-ch06-budget': v7_ch06_budget, 'v7-ch06-scurve': v7_ch06_scurve, 'v7-ch06-procure': v7_ch06_procure, 'v7-ch06-contracts': v7_ch06_contracts})


# ---------------------------------------------------------------- Chapter 7: risk, issues and quality
def v7_ch07_pimatrix(L):
    title = T('Probability and impact matrix', 'Matriz de probabilidade e impacto', 'Matriz de probabilidad e impacto')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    x0, y0, c = 150, 60, 66
    for i in range(5):          # impact columns 1..5
        for j in range(5):      # probability rows 5..1 top to bottom
            p, imp = 5 - j, i + 1; sc = p * imp
            col = 'rose' if sc >= 12 else 'amber' if sc >= 6 or imp == 5 else 'green'
            b += f"<rect x='{x0 + i * c}' y='{y0 + j * c}' width='{c - 4}' height='{c - 4}' rx='6' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.2'/>" + text(x0 + i * c + c / 2 - 2, y0 + j * c + 20, str(sc), 11, 700, C[col][1])
    for k in range(5):
        b += text(x0 - 14, y0 + k * c + c / 2 + 2, str(5 - k), 12, 800, INK, anchor='end') + text(x0 + k * c + c / 2 - 2, y0 + 5 * c + 16, str(k + 1), 12, 800, INK)
    b += text(x0 + 2.5 * c, y0 + 5 * c + 40, T('Impact →', 'Impacto →', 'Impacto →')[L], 12.5, 800, INK)
    b += f"<text x='{x0 - 50}' y='{y0 + 2.5 * c}' font-size='12.5' font-weight='800' fill='{INK}' text-anchor='middle' {FONT} transform='rotate(-90 {x0 - 50} {y0 + 2.5 * c})'>{esc(T('Probability →', 'Probabilidade →', 'Probabilidad →')[L])}</text>"
    pts = [('R1', 4, 3), ('R2', 3, 5), ('R3', 2, 4), ('R4', 3, 2), ('R5', 2, 3), ('R6', 3, 4)]
    off = {'R6': -14, 'R2': 0, 'R4': 0}
    for rid, p, imp in pts:
        cx = x0 + (imp - 1) * c + c / 2 - 2 + (12 if rid == 'R6' else 0); cy = y0 + (5 - p) * c + c / 2 + 8
        if rid == 'R5':
            cx -= 12
        b += f"<circle cx='{cx}' cy='{cy}' r='13' fill='#ffffff' stroke='{INK}' stroke-width='1.6'/>" + text(cx, cy + 4, rid, 10, 800, INK)
    items = [('R1', T('Weak Wi-Fi in older stores', 'Wi-Fi fraco nas lojas antigas', 'Wifi débil en tiendas antiguas')),
             ('R2', T('Payment certification delayed', 'Certificação de pagamento atrasa', 'Certificación de pagos retrasada')),
             ('R3', T('Lead developer leaves', 'Desenvolvedor líder sai', 'El desarrollador principal se va')),
             ('R4', T('Staff resist new screens', 'Equipe resiste às novas telas', 'El personal rechaza las pantallas')),
             ('R5', T('Card terminals arrive late', 'Maquininhas chegam atrasadas', 'Terminales de tarjeta llegan tarde')),
             ('R6', T('Loyalty points calculated wrong', 'Pontos de fidelidade errados', 'Puntos de fidelidad mal calculados'))]
    for k, (rid, s) in enumerate(items):
        y = 76 + k * 34
        b += f"<circle cx='{530}' cy='{y}' r='12' fill='#ffffff' stroke='{INK}' stroke-width='1.4'/>" + text(530, y + 4, rid, 9.5, 800, INK) + text(552, y + 5, s[L], 12, 700, INK, anchor='start')
    leg = [('rose', T('High (12+): respond now, owner reports weekly', 'Alto (12+): responder já, dono reporta toda semana', 'Alto (12+): responder ya, el dueño informa cada semana')),
           ('amber', T('Medium (6–11, or impact 5): plan a response', 'Médio (6–11, ou impacto 5): planejar resposta', 'Medio (6–11, o impacto 5): planificar respuesta')),
           ('green', T('Low: accept and watch list', 'Baixo: aceitar e lista de observação', 'Bajo: aceptar y lista de vigilancia'))]
    for k, (col, s) in enumerate(leg):
        y = 300 + k * 34
        b += f"<rect x='520' y='{y - 12}' width='22' height='18' rx='4' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(552, y + 2, s[L], 11.5, 700, INK, anchor='start')
    b += text(W / 2, 452, T('Score = probability × impact. A catastrophic impact deserves attention even when the score is low.', 'Pontuação = probabilidade × impacto. Um impacto catastrófico merece atenção mesmo com pontuação baixa.', 'Puntuación = probabilidad × impacto. Un impacto catastrófico merece atención aunque la puntuación sea baja.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch07_responses(L):
    title = T('Risk response strategies', 'Estratégias de resposta a riscos', 'Estrategias de respuesta a riesgos')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    thr = [('Avoid', 'Evitar', 'Evitar', 'Change the plan so the risk can\'t happen', 'Mudar o plano para o risco não acontecer', 'Cambiar el plan para que no pueda ocurrir'),
           ('Mitigate', 'Mitigar', 'Mitigar', 'Lower the probability or the impact', 'Reduzir a probabilidade ou o impacto', 'Reducir la probabilidad o el impacto'),
           ('Transfer', 'Transferir', 'Transferir', 'Pass the impact to a third party: insurance, contract', 'Passar o impacto a terceiros: seguro, contrato', 'Pasar el impacto a un tercero: seguro, contrato'),
           ('Accept', 'Aceitar', 'Aceptar', 'Do nothing now; maybe a contingency plan', 'Nada agora; talvez um plano de contingência', 'Nada ahora; quizá un plan de contingencia')]
    opp = [('Exploit', 'Explorar', 'Explotar', 'Make sure the opportunity happens', 'Garantir que a oportunidade aconteça', 'Asegurar que la oportunidad ocurra'),
           ('Enhance', 'Melhorar', 'Mejorar', 'Raise its probability or benefit', 'Aumentar a probabilidade ou o benefício', 'Aumentar su probabilidad o beneficio'),
           ('Share', 'Compartilhar', 'Compartir', 'Partner with someone better placed to capture it', 'Unir-se a quem tem mais condições de aproveitá-la', 'Asociarse con quien pueda aprovecharla mejor'),
           ('Accept', 'Aceitar', 'Aceptar', 'Take it if it comes, without effort', 'Aproveitar se vier, sem esforço', 'Aprovecharla si llega, sin esfuerzo')]
    LI = {'en': 0, 'pt': 1, 'es': 2}[L]
    for col_i, (hdr, rows, col) in enumerate([(T('Threats (negative risks)', 'Ameaças (riscos negativos)', 'Amenazas (riesgos negativos)'), thr, 'rose'), (T('Opportunities (positive risks)', 'Oportunidades (riscos positivos)', 'Oportunidades (riesgos positivos)'), opp, 'green')]):
        x = 30 + col_i * 450
        b += text(x + 205, 70, hdr[L], 14, 800, C[col][1])
        for k, r in enumerate(rows):
            y = 86 + k * 70
            b += box(x, y, 410, 60, col, 10) + text(x + 16, y + 26, r[LI], 14, 800, C[col][1], anchor='start') + text(x + 16, y + 46, r[3 + LI], 11, 700, INK, anchor='start', wrapn=58)
    b += box(30, 378, 860, 54, 'violet', 10) + text(460, 400, T('Escalate: when the risk is outside the project\'s authority, hand it to the program, portfolio or sponsor, and record who owns it now.', 'Escalar: quando o risco está fora da autoridade do projeto, passe-o ao programa, ao portfólio ou ao patrocinador e registre quem é o dono agora.', 'Escalar: cuando el riesgo está fuera de la autoridad del proyecto, páselo al programa, al portafolio o al patrocinador y registre quién es ahora el dueño.')[L], 11.5, 700, INK, wrapn=120)
    return svg(W, H, b, title)


def v7_ch07_riskissue(L):
    title = T('From risk to issue', 'Do risco ao problema', 'Del riesgo al incidente')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Identify', 'Identificar', 'Identificar'), T('brainstorming, checklists, SWOT, assumptions, lessons learned', 'brainstorming, listas, SWOT, premissas, lições aprendidas', 'lluvia de ideas, listas, DAFO, supuestos, lecciones aprendidas')),
             ('violet', T('Analyze', 'Analisar', 'Analizar'), T('probability, impact, score; EMV for the money', 'probabilidade, impacto, pontuação; VME para o dinheiro', 'probabilidad, impacto, puntuación; VME para el dinero')),
             ('amber', T('Plan responses', 'Planejar respostas', 'Planificar respuestas'), T('strategy, owner, trigger, contingency plan', 'estratégia, dono, gatilho, plano de contingência', 'estrategia, dueño, disparador, plan de contingencia')),
             ('teal', T('Monitor', 'Monitorar', 'Monitorear'), T('review the register, watch triggers, find new risks', 'revisar o registro, observar gatilhos, achar novos riscos', 'revisar el registro, vigilar disparadores, hallar nuevos riesgos'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 220
        b += box(x, 60, 200, 110, col, 12) + text(x + 100, 92, n[L], 14, 800, C[col][1]) + text(x + 100, 122, d[L], 11, 700, INK, wrapn=26)
        if i < 3:
            b += arrow(x + 200, 115, x + 220, 115)
    b += arrow(800, 170, 800, 214)
    b += box(560, 216, 330, 100, 'rose', 12) + text(725, 244, T('Trigger fires: the risk happens', 'O gatilho dispara: o risco acontece', 'Se activa el disparador: el riesgo ocurre')[L], 13, 800, C['rose'][1], wrapn=40) + text(725, 280, T('It is now an issue: log it, assign an owner, act on the contingency plan', 'Agora é um problema: registre, dê um dono, acione o plano de contingência', 'Ahora es un incidente: regístrelo, asigne dueño, active el plan de contingencia')[L], 11, 700, INK, wrapn=48)
    b += box(30, 216, 500, 100, 'slate', 12) + text(280, 244, T('Risk register vs issue log', 'Registro de riscos vs registro de problemas', 'Registro de riesgos vs registro de incidentes')[L], 13, 800, INK) + text(280, 282, T('A risk might happen (future, uncertain). An issue has happened (now, certain). Issues no one foresaw need a workaround.', 'Um risco pode acontecer (futuro, incerto). Um problema já aconteceu (agora, certo). Problemas que ninguém previu exigem uma solução de contorno.', 'Un riesgo puede ocurrir (futuro, incierto). Un incidente ya ocurrió (ahora, seguro). Los incidentes que nadie previó requieren una solución alternativa.')[L], 11, 700, INK, wrapn=72)
    b += text(W / 2, 352, T('Residual risk: what remains after the response. Secondary risk: a new risk created by the response.', 'Risco residual: o que sobra depois da resposta. Risco secundário: um novo risco criado pela resposta.', 'Riesgo residual: lo que queda tras la respuesta. Riesgo secundario: un riesgo nuevo creado por la respuesta.')[L], 12, 800, INK)
    b += text(W / 2, 384, T('Risk appetite: how much risk the organization is willing to take. Tolerance and thresholds turn it into numbers.', 'Apetite a risco: quanto risco a organização aceita correr. Tolerância e limites o transformam em números.', 'Apetito de riesgo: cuánto riesgo está dispuesta a asumir la organización. La tolerancia y los umbrales lo convierten en números.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch07_coq(L):
    title = T('Cost of quality', 'Custo da qualidade', 'Costo de la calidad')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    cols = [('green', T('Cost of conformance', 'Custo da conformidade', 'Costo de conformidad'), T('money spent to avoid failures', 'dinheiro gasto para evitar falhas', 'dinero gastado para evitar fallos'),
             [(T('Prevention', 'Prevenção', 'Prevención'), T('training, standards, design reviews, good tools', 'treinamento, padrões, revisões de projeto, boas ferramentas', 'formación, estándares, revisiones de diseño, buenas herramientas')),
              (T('Appraisal', 'Avaliação', 'Evaluación'), T('testing, inspections, audits', 'testes, inspeções, auditorias', 'pruebas, inspecciones, auditorías'))]),
            ('rose', T('Cost of nonconformance', 'Custo da não conformidade', 'Costo de no conformidad'), T('money lost because of failures', 'dinheiro perdido por causa das falhas', 'dinero perdido por los fallos'),
             [(T('Internal failure', 'Falha interna', 'Fallo interno'), T('found before the customer: rework, scrap, retesting', 'achada antes do cliente: retrabalho, descarte, novo teste', 'hallado antes del cliente: retrabajo, desecho, nuevas pruebas')),
              (T('External failure', 'Falha externa', 'Fallo externo'), T('found by the customer: support calls, refunds, lost reputation', 'achada pelo cliente: chamados, reembolsos, reputação perdida', 'hallado por el cliente: llamadas, reembolsos, reputación perdida'))])]
    for i, (col, h, sub, items) in enumerate(cols):
        x = 30 + i * 450
        b += box(x, 56, 410, 250, col, 14) + text(x + 205, 86, h[L], 15, 800, C[col][1]) + text(x + 205, 108, sub[L], 11.5, 700, MUTED)
        for k, (n, d) in enumerate(items):
            y = 126 + k * 86
            b += f"<rect x='{x + 16}' y='{y}' width='378' height='74' rx='10' fill='#ffffff' stroke='{C[col][1]}' stroke-width='1.2'/>" + text(x + 205, y + 26, n[L], 13, 800, C[col][1]) + text(x + 205, y + 52, d[L], 11, 700, INK, wrapn=56)
    labels = [T('design', 'projeto', 'diseño'), T('build', 'construção', 'construcción'), T('test', 'teste', 'pruebas'), T('customer', 'cliente', 'cliente')]
    vals = [1, 5, 10, 100]; ws = [96, 140, 140, 210]; x = 60
    for k, (lb, v) in enumerate(zip(labels, vals)):
        hh = 26 + k * 8; y = 382 - hh / 2
        b += f"<rect x='{x}' y='{y:.0f}' width='{ws[k]}' height='{hh}' rx='8' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='{1.2 + k * 0.5}'/>" + text(x + ws[k] / 2, 380, f'{lb[L]} ×{v}', 11.5 + k, 800, C['amber'][1])
        if k < 3:
            b += arrow(x + ws[k] + 4, 382, x + ws[k] + 34, 382)
        x += ws[k] + 40
    b += text(W / 2, 330, T('The later a defect is found, the more it costs to fix (illustrative):', 'Quanto mais tarde um defeito é achado, mais caro é corrigi-lo (ilustrativo):', 'Cuanto más tarde se halla un defecto, más cuesta corregirlo (ilustrativo):')[L], 12, 800, INK)
    return svg(W, H, b, title)


def v7_ch07_pareto(L):
    title = T('Pareto chart of checkout defects', 'Gráfico de Pareto dos defeitos no caixa', 'Diagrama de Pareto de los defectos en caja')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    cats = [(46, T('Card declined by mistake', 'Cartão recusado por engano', 'Tarjeta rechazada por error')), (31, T('Loyalty points wrong', 'Pontos errados', 'Puntos erróneos')), (14, T('Tablet loses Wi-Fi', 'Tablet perde Wi-Fi', 'Tableta pierde wifi')), (9, T('Printer jam', 'Impressora trava', 'Impresora atascada')),
            (8, T('Slow after login', 'Lenta após login', 'Lenta tras iniciar')), (5, T('Wrong price', 'Preço errado', 'Precio erróneo')), (4, T('App closes', 'App fecha', 'App se cierra')), (3, T('Typo', 'Erro de digitação', 'Errata'))]
    x0, y0, w, h = 90, 60, 720, 280
    total = sum(c for c, _ in cats); bw = w / len(cats)
    for v in range(0, 50, 10):
        y = y0 + h - v / 50 * h
        b += f"<line x1='{x0}' y1='{y:.1f}' x2='{x0 + w}' y2='{y:.1f}' stroke='{LINE}'/>" + text(x0 - 8, y + 4, str(v), 10.5, 600, MUTED, anchor='end')
    for p in (0, 50, 80, 100):
        y = y0 + h - p / 100 * h
        b += text(x0 + w + 8, y + 4, f'{p}%', 10.5, 600, C['rose'][1], anchor='start')
    y80 = y0 + h - 0.8 * h
    b += f"<line x1='{x0}' y1='{y80:.1f}' x2='{x0 + w}' y2='{y80:.1f}' stroke='{C['rose'][1]}' stroke-dasharray='6 4' stroke-width='1.4'/>"
    run = 0; pts = []
    for i, (c, n) in enumerate(cats):
        x = x0 + i * bw + 8; bh = c / 50 * h
        col = 'blue' if i < 4 else 'slate'
        b += f"<rect x='{x:.1f}' y='{y0 + h - bh:.1f}' width='{bw - 16:.1f}' height='{bh:.1f}' rx='3' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.4'/>" + text(x + (bw - 16) / 2, y0 + h - bh + (16 if bh > 60 else -6), str(c), 11, 800, C[col][1])
        b += text(x + (bw - 16) / 2, y0 + h + 18, n[L], 10, 700, INK, wrapn=13)
        run += c; pts.append((x + (bw - 16) / 2, y0 + h - run / total * h))
    b += f"<path d='M{' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts)}' fill='none' stroke='{C['rose'][1]}' stroke-width='2.5'/>" + ''.join(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='3.5' fill='{C['rose'][1]}'/>" for px, py in pts)
    b += text(W / 2, 426, T('Four of eight causes produce 83% of the defects: fix those first (the "vital few").', 'Quatro das oito causas geram 83% dos defeitos: corrija essas primeiro (os "poucos vitais").', 'Cuatro de ocho causas generan el 83% de los defectos: corrija esas primero (los "pocos vitales").')[L], 12, 800, INK)
    return svg(W, H, b, title)


FIGS.update({'v7-ch07-pimatrix': v7_ch07_pimatrix, 'v7-ch07-responses': v7_ch07_responses, 'v7-ch07-riskissue': v7_ch07_riskissue, 'v7-ch07-coq': v7_ch07_coq, 'v7-ch07-pareto': v7_ch07_pareto})


# ---------------------------------------------------------------- Chapter 8: communication and change control
def v7_ch08_channels(L):
    import math
    title = T('Communication channels grow fast: n × (n − 1) ÷ 2', 'Os canais de comunicação crescem rápido: n × (n − 1) ÷ 2', 'Los canales de comunicación crecen rápido: n × (n − 1) ÷ 2')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    for k, (n, cx) in enumerate([(4, 170), (8, 460), (12, 750)]):
        r = 105; pts = [(cx + r * math.cos(2 * math.pi * i / n - math.pi / 2), 200 + r * math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                b += f"<line x1='{pts[i][0]:.1f}' y1='{pts[i][1]:.1f}' x2='{pts[j][0]:.1f}' y2='{pts[j][1]:.1f}' stroke='{C['blue'][1]}' stroke-width='1' opacity='0.45'/>"
        for x, y in pts:
            b += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='11' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='1.6'/>"
        b += text(cx, 340, T(f'{n} people', f'{n} pessoas', f'{n} personas')[L], 13, 800, INK) + text(cx, 364, T(f'{n * (n - 1) // 2} channels', f'{n * (n - 1) // 2} canais', f'{n * (n - 1) // 2} canales')[L], 15, 800, C['blue'][1])
    b += text(W / 2, 392, T('Doubling the team from 4 to 8 people multiplies the channels by almost five. Plan who talks to whom.', 'Dobrar a equipe de 4 para 8 pessoas multiplica os canais por quase cinco. Planeje quem fala com quem.', 'Duplicar el equipo de 4 a 8 personas multiplica los canales casi por cinco. Planifique quién habla con quién.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch08_commplan(L):
    title = T('A communication management plan (extract)', 'Um plano de gerenciamento das comunicações (trecho)', 'Un plan de gestión de las comunicaciones (extracto)')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    hdr = [T('Audience', 'Público', 'Público'), T('What', 'O quê', 'Qué'), T('How', 'Como', 'Cómo'), T('When', 'Quando', 'Cuándo'), T('Owner', 'Responsável', 'Responsable')]
    rows = [
        (T('Sponsor and steering committee', 'Patrocinador e comitê diretor', 'Patrocinador y comité de dirección'), T('One-page RAG status, decisions needed', 'Status RAG de uma página, decisões', 'Estado RAG de una página, decisiones'), T('Meeting + PDF', 'Reunião + PDF', 'Reunión + PDF'), T('Every 2 weeks', 'A cada 2 semanas', 'Cada 2 semanas'), 'Ana'),
        (T('Project team', 'Equipe do projeto', 'Equipo del proyecto'), T('Progress, blockers, next steps', 'Progresso, bloqueios, próximos passos', 'Avance, bloqueos, próximos pasos'), T('15-min daily call', 'Chamada diária de 15 min', 'Llamada diaria de 15 min'), T('Daily, 9:00 Manaus', 'Diária, 9h Manaus', 'Diaria, 9:00 Manaos'), 'Ana'),
        (T('Vendor team in Seoul', 'Fornecedor em Seul', 'Proveedor en Seúl'), T('Defects, test results, questions', 'Defeitos, resultados de teste, dúvidas', 'Defectos, resultados de pruebas, dudas'), T('Shared tracker + weekly video call', 'Ferramenta compartilhada + vídeo semanal', 'Herramienta compartida + vídeo semanal'), T('Weekly, 20:00 Manaus', 'Semanal, 20h Manaus', 'Semanal, 20:00 Manaos'), 'Carlos'),
        (T('Factory supervisors', 'Supervisores da fábrica', 'Supervisores de fábrica'), T('What changes on the shop floor and when', 'O que muda no chão de fábrica e quando', 'Qué cambia en planta y cuándo'), T('Shift briefing + poster', 'Reunião de turno + cartaz', 'Charla de turno + cartel'), T('Before each phase', 'Antes de cada fase', 'Antes de cada fase'), 'Marcos'),
        (T('All staff', 'Todos os funcionários', 'Todo el personal'), T('Go-live date, training, where to get help', 'Data de entrada, treinamento, onde pedir ajuda', 'Fecha de arranque, formación, dónde pedir ayuda'), T('Intranet page (pull)', 'Página na intranet (pull)', 'Página de intranet (pull)'), T('Updated weekly', 'Atualizada semanalmente', 'Actualizada cada semana'), 'Paula')]
    ws = [180, 200, 180, 140, 120]; x0 = 30; y = 56
    x = x0
    for w, h in zip(ws, hdr):
        b += f"<rect x='{x}' y='{y}' width='{w - 4}' height='34' rx='6' fill='{C['blue'][0]}' stroke='{C['blue'][1]}'/>" + text(x + 10, y + 22, h[L], 12.5, 800, C['blue'][1], anchor='start'); x += w
    for i, r in enumerate(rows):
        y = 96 + i * 64; x = x0
        for k, (w, c) in enumerate(zip(ws, r)):
            s = c if isinstance(c, str) else c[L]
            b += f"<rect x='{x}' y='{y}' width='{w - 4}' height='58' rx='6' fill='{'#f8fafc' if i % 2 else '#ffffff'}' stroke='{LINE}'/>" + text(x + 10, y + 22, s, 11, 800 if k == 0 else 600, INK, anchor='start', wrapn=26 if w > 150 else 18)
            x += w
    b += text(W / 2, 436, T('For each audience: what they need, in which format, how often, and who sends it.', 'Para cada público: o que precisa, em que formato, com que frequência e quem envia.', 'Para cada público: qué necesita, en qué formato, con qué frecuencia y quién lo envía.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch08_methods(L):
    title = T('Communication methods', 'Métodos de comunicação', 'Métodos de comunicación')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    cols = [('violet', T('Interactive', 'Interativa', 'Interactiva'), T('two or more people exchange information in real time', 'duas ou mais pessoas trocam informações em tempo real', 'dos o más personas intercambian información en tiempo real'), T('meetings, video calls, workshops, phone calls, chat', 'reuniões, videochamadas, oficinas, telefonemas, chat', 'reuniones, videollamadas, talleres, llamadas, chat'), T('Best for: decisions, conflicts, bad news, complex topics', 'Melhor para: decisões, conflitos, más notícias, temas complexos', 'Mejor para: decisiones, conflictos, malas noticias, temas complejos')),
            ('blue', T('Push', 'Push (enviar)', 'Push (enviar)'), T('sent to specific people; no guarantee they read it', 'enviada a pessoas específicas; sem garantia de leitura', 'enviada a personas concretas; sin garantía de lectura'), T('email, status reports, memos, notifications', 'e-mail, relatórios de status, memorandos, notificações', 'correo, informes de estado, memorandos, notificaciones'), T('Best for: records, updates people must receive', 'Melhor para: registros, avisos que as pessoas precisam receber', 'Mejor para: registros, avisos que deben recibir')),
            ('teal', T('Pull', 'Pull (buscar)', 'Pull (consultar)'), T('stored for people to look up when they need it', 'guardada para as pessoas consultarem quando precisarem', 'guardada para que la consulten cuando la necesiten'), T('intranet, wiki, dashboards, shared drives, knowledge base', 'intranet, wiki, painéis, pastas compartilhadas, base de conhecimento', 'intranet, wiki, paneles, carpetas compartidas, base de conocimiento'), T('Best for: large audiences, reference material', 'Melhor para: públicos grandes, material de consulta', 'Mejor para: públicos grandes, material de consulta'))]
    for i, (col, n, d, ex, best) in enumerate(cols):
        x = 30 + i * 296
        b += box(x, 56, 268, 250, col, 14) + text(x + 134, 88, n[L], 16, 800, C[col][1]) + text(x + 134, 120, d[L], 11.5, 700, INK, wrapn=36) + text(x + 134, 186, ex[L], 11, 600, MUTED, wrapn=38) + text(x + 134, 262, best[L], 11, 800, C[col][1], wrapn=36)
    b += text(W / 2, 340, T('Synchronous (same time: meetings, calls) or asynchronous (any time: email, chat, recorded video).', 'Síncrona (ao mesmo tempo: reuniões, chamadas) ou assíncrona (a qualquer hora: e-mail, chat, vídeo gravado).', 'Síncrona (a la vez: reuniones, llamadas) o asíncrona (en cualquier momento: correo, chat, vídeo grabado).')[L], 12, 800, INK)
    b += text(W / 2, 370, T('Across time zones, prefer asynchronous updates and keep live meetings short and rare.', 'Com fusos horários diferentes, prefira atualizações assíncronas e reuniões ao vivo curtas e raras.', 'Con husos horarios distintos, prefiera actualizaciones asíncronas y reuniones en directo cortas y escasas.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch08_change(L):
    title = T('The change control process', 'O processo de controle de mudanças', 'El proceso de control de cambios')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    steps = [('slate', T('Request', 'Pedido', 'Solicitud'), T('anyone submits a change request form', 'qualquer pessoa envia um formulário de mudança', 'cualquiera envía un formulario de cambio')),
             ('blue', T('Log', 'Registro', 'Registro'), T('ID, date, requester, description in the change log', 'ID, data, solicitante, descrição no registro de mudanças', 'ID, fecha, solicitante, descripción en el registro de cambios')),
             ('violet', T('Impact analysis', 'Análise de impacto', 'Análisis de impacto'), T('scope, schedule, cost, quality, risk, resources', 'escopo, prazo, custo, qualidade, risco, recursos', 'alcance, plazo, costo, calidad, riesgo, recursos')),
             ('amber', T('Decide', 'Decidir', 'Decidir'), T('PM within limits; above them the change control board', 'GP dentro dos limites; acima deles o comitê de controle de mudanças', 'GP dentro de los límites; por encima, el comité de control de cambios'))]
    for i, (col, n, d) in enumerate(steps):
        x = 30 + i * 222
        b += box(x, 56, 200, 110, col, 12) + text(x + 100, 86, n[L], 14, 800, C[col][1]) + text(x + 100, 116, d[L], 11, 700, INK, wrapn=26)
        if i < 3:
            b += arrow(x + 200, 111, x + 222, 111)
    dec = [('green', T('Approve', 'Aprovar', 'Aprobar'), T('update the baselines and plans, communicate, implement, verify', 'atualizar linhas de base e planos, comunicar, implementar, verificar', 'actualizar líneas base y planes, comunicar, implementar, verificar')),
           ('rose', T('Reject', 'Rejeitar', 'Rechazar'), T('record the reason and tell the requester', 'registrar o motivo e avisar o solicitante', 'registrar el motivo y avisar al solicitante')),
           ('slate', T('Defer', 'Adiar', 'Aplazar'), T('keep it for a later phase or release', 'guardar para uma fase ou versão posterior', 'guardarlo para una fase o versión posterior'))]
    for i, (col, n, d) in enumerate(dec):
        x = 250 + i * 222
        b += box(x, 210, 200, 96, col, 12) + text(x + 100, 238, n[L], 14, 800, C[col][1]) + text(x + 100, 266, d[L], 11, 700, INK, wrapn=26)
        b += f"<path d='M{796},{166} C{796},{190} {x + 100},{186} {x + 100},{206}' fill='none' stroke='{INK}' stroke-width='1.8' marker-end='url(#ar)'/>"
    b += box(30, 210, 200, 96, 'teal', 12) + text(130, 238, T('Emergency change', 'Mudança emergencial', 'Cambio de emergencia')[L], 13, 800, C['teal'][1]) + text(130, 268, T('fast approval by a smaller group, documented afterwards', 'aprovação rápida por um grupo menor, documentada depois', 'aprobación rápida por un grupo reducido, documentada después')[L], 10.5, 700, INK, wrapn=26)
    b += text(W / 2, 346, T('Every change is assessed against the whole plan: a "small" scope change can move the schedule, the budget and the risks.', 'Toda mudança é avaliada contra o plano inteiro: uma mudança "pequena" de escopo pode mexer no prazo, no orçamento e nos riscos.', 'Todo cambio se evalúa frente al plan completo: un cambio "pequeño" de alcance puede mover el plazo, el presupuesto y los riesgos.')[L], 12, 800, INK, wrapn=110)
    b += text(W / 2, 396, T('Uncontrolled changes = scope creep. Changes nobody asked for = gold plating.', 'Mudanças sem controle = scope creep (aumento descontrolado do escopo). Mudanças que ninguém pediu = gold plating.', 'Cambios sin control = scope creep (crecimiento descontrolado del alcance). Cambios que nadie pidió = gold plating.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch08_status(L):
    title = T('A one-page status report', 'Um relatório de status de uma página', 'Un informe de estado de una página')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    b += f"<rect x='120' y='52' width='680' height='398' rx='12' fill='#ffffff' stroke='{LINE}' stroke-width='1.5'/>"
    b += text(140, 84, T('ERP upgrade · status at 14 June', 'Atualização do ERP · status em 14 de junho', 'Actualización del ERP · estado al 14 de junio')[L], 15, 800, INK, anchor='start')
    b += f"<rect x='640' y='66' width='140' height='30' rx='15' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='1.6'/>" + text(710, 86, T('OVERALL: AMBER', 'GERAL: AMARELO', 'GENERAL: ÁMBAR')[L], 11.5, 800, C['amber'][1])
    rows = [('amber', T('Schedule', 'Prazo', 'Plazo'), T('52% done vs 60% planned: scanner integration late', '52% feito vs 60% planejado: integração dos leitores atrasada', '52% hecho vs 60% previsto: integración de lectores retrasada')),
            ('amber', T('Cost', 'Custo', 'Costo'), T('R$ 1,150k spent vs R$ 1,080k planned (+6.5%)', 'R$ 1.150 mil gastos vs R$ 1.080 mil planejados (+6,5%)', 'R$ 1.150 mil gastados vs R$ 1.080 mil previstos (+6,5%)')),
            ('green', T('Scope', 'Escopo', 'Alcance'), T('3 changes approved, 1 rejected, 1 deferred', '3 mudanças aprovadas, 1 rejeitada, 1 adiada', '3 cambios aprobados, 1 rechazado, 1 aplazado')),
            ('amber', T('Risks', 'Riscos', 'Riesgos'), T('2 high: vendor key-user availability; data migration', '2 altos: disponibilidade do usuário-chave do fornecedor; migração de dados', '2 altos: disponibilidad del usuario clave del proveedor; migración de datos'))]
    for i, (col, n, d) in enumerate(rows):
        y = 112 + i * 44
        b += f"<circle cx='152' cy='{y + 14}' r='10' fill='{C[col][1]}'/>" + text(172, y + 19, n[L], 12.5, 800, INK, anchor='start') + text(270, y + 19, d[L], 11.5, 600, INK, anchor='start')
    b += f"<line x1='140' y1='{300}' x2='780' y2='{300}' stroke='{LINE}'/>"
    secs = [(T('Done since last report', 'Feito desde o último relatório', 'Hecho desde el último informe'), T('User acceptance testing started in two production lines', 'Teste de aceitação começou em duas linhas de produção', 'Pruebas de aceptación iniciadas en dos líneas')),
            (T('Next two weeks', 'Próximas duas semanas', 'Próximas dos semanas'), T('Finish scanner integration; data migration rehearsal', 'Concluir a integração dos leitores; ensaio da migração de dados', 'Terminar la integración de lectores; ensayo de la migración')),
            (T('Decision needed from the sponsor', 'Decisão necessária do patrocinador', 'Decisión necesaria del patrocinador'), T('Approve CR-06 (R$ 15k) or keep the 1 August go-live date', 'Aprovar a CR-06 (R$ 15 mil) ou manter a entrada em 1º de agosto', 'Aprobar la CR-06 (R$ 15 mil) o mantener el arranque del 1 de agosto'))]
    for i, (h, d) in enumerate(secs):
        y = 324 + i * 40
        b += text(140, y, h[L], 11.5, 800, C['blue'][1] if i < 2 else C['rose'][1], anchor='start') + text(140, y + 18, d[L], 11.5, 600, INK, anchor='start')
    return svg(W, H, b, title)


FIGS.update({'v7-ch08-channels': v7_ch08_channels, 'v7-ch08-commplan': v7_ch08_commplan, 'v7-ch08-methods': v7_ch08_methods, 'v7-ch08-change': v7_ch08_change, 'v7-ch08-status': v7_ch08_status})


# ---------------------------------------------------------------- Chapter 9: executing, monitoring and closing
def v7_ch09_evm(L):
    title = T('Earned value at month 5', 'Valor agregado no mês 5', 'Valor ganado en el mes 5')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    x0, y0, w, h = 90, 60, 520, 320
    sx = lambda m: x0 + m * w / 10
    sy = lambda v: y0 + h - v / 2500 * h
    for v in range(0, 2600, 500):
        b += f"<line x1='{x0}' y1='{sy(v):.1f}' x2='{x0 + w}' y2='{sy(v):.1f}' stroke='{LINE}'/>" + text(x0 - 8, sy(v) + 4, f'{v:,}'.replace(',', '.' if L != 'en' else ','), 10.5, 600, MUTED, anchor='end')
    for m in range(0, 11):
        b += text(sx(m), y0 + h + 18, str(m), 10.5, 600, MUTED)
    b += text(x0 + w / 2, y0 + h + 38, T('month', 'mês', 'mes')[L], 11, 700, MUTED)
    pv = [0, 90, 220, 420, 700, 1000, 1300, 1580, 1800, 1930, 2000]
    ev = [0, 80, 200, 370, 620, 900]
    ac = [0, 95, 240, 440, 730, 1060]
    eac = [1060, 1356, 1652, 1948, 2152, 2356]
    def line(vals, col, wd, dash='', start=0):
        d = 'M' + ' L'.join(f'{sx(m + start):.1f},{sy(v):.1f}' for m, v in enumerate(vals))
        return f"<path d='{d}' fill='none' stroke='{C[col][1]}' stroke-width='{wd}' {('stroke-dasharray=' + chr(39) + dash + chr(39)) if dash else ''}/>"
    b += line(pv, 'blue', 2.6) + line(ev, 'green', 3) + line(ac, 'rose', 3) + line(eac, 'rose', 2, '6 5', 5)
    b += f"<line x1='{sx(5)}' y1='{y0}' x2='{sx(5)}' y2='{y0 + h}' stroke='{INK}' stroke-dasharray='3 3'/>" + text(sx(5), y0 - 6, T('today', 'hoje', 'hoy')[L], 11, 800, INK)
    b += f"<line x1='{sx(10)}' y1='{sy(2000):.1f}' x2='{sx(10) + 8}' y2='{sy(2000):.1f}' stroke='{C['blue'][1]}' stroke-width='2'/>" + text(sx(10) + 12, sy(2000) + 4, 'BAC 2.000' if L != 'en' else 'BAC 2,000', 11, 800, C['blue'][1], anchor='start')
    b += text(sx(10) + 12, sy(2356) + 4, 'EAC 2.356' if L != 'en' else 'EAC 2,356', 11, 800, C['rose'][1], anchor='start')
    for v, col in ((1000, 'blue'), (900, 'green'), (1060, 'rose')):
        b += f"<circle cx='{sx(5):.1f}' cy='{sy(v):.1f}' r='5' fill='{C[col][1]}'/>"
    leg = [('blue', 'PV', T('planned value: work scheduled', 'valor planejado: trabalho programado', 'valor planificado: trabajo programado'), '1.000' if L != 'en' else '1,000'),
           ('green', 'EV', T('earned value: work actually done', 'valor agregado: trabalho feito', 'valor ganado: trabajo realizado'), '900'),
           ('rose', 'AC', T('actual cost: money spent', 'custo real: dinheiro gasto', 'costo real: dinero gastado'), '1.060' if L != 'en' else '1,060')]
    for i, (col, k, d, v) in enumerate(leg):
        y = 90 + i * 56
        b += f"<rect x='700' y='{y - 16}' width='206' height='50' rx='8' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(712, y + 2, f'{k} = {v}', 13, 800, C[col][1], anchor='start') + text(712, y + 20, d[L], 10, 700, INK, anchor='start', wrapn=40)
    res = [('SV = EV − PV = −100', T('behind schedule', 'atrasado', 'retrasado')), ('CV = EV − AC = −160', T('over budget', 'acima do orçamento', 'por encima del presupuesto')), ('SPI = 0.90 · CPI = 0.85', T('both below 1: bad', 'ambos abaixo de 1: ruim', 'ambos por debajo de 1: mal'))]
    for i, (f, d) in enumerate(res):
        y = 270 + i * 40
        b += text(700, y, f.replace('0.', '0,') if L != 'en' else f, 12, 800, INK, anchor='start') + text(700, y + 16, d[L], 10.5, 700, C['rose'][1], anchor='start')
    b += text(W / 2, 448, T('R$ thousands. The dashed line forecasts the final cost if spending efficiency stays at CPI 0.85.', 'R$ mil. A linha tracejada projeta o custo final se a eficiência dos gastos continuar em CPI 0,85.', 'R$ miles. La línea discontinua proyecta el costo final si la eficiencia del gasto sigue en CPI 0,85.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch09_formulas(L):
    title = T('Earned value formulas', 'Fórmulas do valor agregado', 'Fórmulas del valor ganado')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    rows = [('blue', 'SV = EV − PV', T('Schedule variance', 'Variação de prazo', 'Variación del cronograma'), T('negative = behind schedule', 'negativa = atrasado', 'negativa = retrasado')),
            ('blue', 'SPI = EV ÷ PV', T('Schedule performance index', 'Índice de desempenho de prazo', 'Índice de desempeño del cronograma'), T('below 1 = behind schedule', 'abaixo de 1 = atrasado', 'menor que 1 = retrasado')),
            ('rose', 'CV = EV − AC', T('Cost variance', 'Variação de custo', 'Variación del costo'), T('negative = over budget', 'negativa = acima do orçamento', 'negativa = sobre el presupuesto')),
            ('rose', 'CPI = EV ÷ AC', T('Cost performance index', 'Índice de desempenho de custo', 'Índice de desempeño del costo'), T('below 1 = over budget', 'abaixo de 1 = acima do orçamento', 'menor que 1 = sobre el presupuesto')),
            ('violet', 'EAC = BAC ÷ CPI', T('Estimate at completion', 'Estimativa no término', 'Estimación a la conclusión'), T('forecast of the final cost if efficiency continues', 'previsão do custo final se a eficiência continuar', 'previsión del costo final si la eficiencia continúa')),
            ('violet', 'ETC = EAC − AC', T('Estimate to complete', 'Estimativa para terminar', 'Estimación hasta la conclusión'), T('money still needed', 'dinheiro que ainda falta', 'dinero que aún falta')),
            ('violet', 'VAC = BAC − EAC', T('Variance at completion', 'Variação no término', 'Variación a la conclusión'), T('negative = expected overrun', 'negativa = estouro previsto', 'negativa = sobrecosto previsto')),
            ('amber', 'TCPI = (BAC − EV) ÷ (BAC − AC)', T('To-complete performance index', 'Índice de desempenho para terminar', 'Índice de desempeño hasta concluir'), T('efficiency needed to finish on budget; above 1 = harder', 'eficiência necessária para terminar no orçamento; acima de 1 = mais difícil', 'eficiencia necesaria para terminar en presupuesto; mayor que 1 = más difícil'))]
    for i, (col, f, n, d) in enumerate(rows):
        y = 52 + i * 48
        b += f"<rect x='30' y='{y}' width='860' height='42' rx='8' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.2'/>" + text(46, y + 26, f, 14, 800, C[col][1], anchor='start', mono=True) + text(400, y + 18, n[L], 12, 800, INK, anchor='start') + text(400, y + 34, d[L], 10.5, 600, MUTED, anchor='start')
    b += text(W / 2, 452, T('Memory aid: variances subtract (negative is bad), indexes divide (below 1 is bad). EV always comes first.', 'Para lembrar: variações subtraem (negativo é ruim), índices dividem (abaixo de 1 é ruim). O EV sempre vem primeiro.', 'Para recordar: las variaciones restan (negativo es malo), los índices dividen (menor que 1 es malo). EV siempre va primero.')[L], 11.5, 800, INK)
    return svg(W, H, b, title)


def v7_ch09_cycle(L):
    import math
    title = T('Monitoring and controlling', 'Monitoramento e controle', 'Seguimiento y control')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    steps = [('blue', T('Measure', 'Medir', 'Medir'), T('progress, cost, quality, risks', 'progresso, custo, qualidade, riscos', 'avance, costo, calidad, riesgos')),
             ('violet', T('Compare', 'Comparar', 'Comparar'), T('with the baselines and KPIs', 'com as linhas de base e os KPIs', 'con las líneas base y los KPI')),
             ('amber', T('Analyze', 'Analisar', 'Analizar'), T('variance, trend, root cause, forecast', 'variação, tendência, causa raiz, previsão', 'variación, tendencia, causa raíz, previsión')),
             ('green', T('Act', 'Agir', 'Actuar'), T('corrective or preventive action, change request', 'ação corretiva ou preventiva, pedido de mudança', 'acción correctiva o preventiva, solicitud de cambio'))]
    cx, cy, r = 300, 222, 128
    for i, (col, n, d) in enumerate(steps):
        a = -math.pi / 2 + i * math.pi / 2
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b += box(x - 95, y - 38, 190, 76, col, 12) + text(x, y - 10, n[L], 14, 800, C[col][1]) + text(x, y + 14, d[L], 10.5, 700, INK, wrapn=26)
        a2 = a + math.pi / 4
        ax, ay = cx + (r - 30) * math.cos(a2), cy + (r - 30) * math.sin(a2)
        b += f"<path d='M{ax + 14 * math.sin(a2):.1f},{ay - 14 * math.cos(a2):.1f} L{ax - 14 * math.sin(a2):.1f},{ay + 14 * math.cos(a2):.1f}' stroke='{MUTED}' stroke-width='2.2' marker-end='url(#ar)'/>"
    items = [(T('Corrective action', 'Ação corretiva', 'Acción correctiva'), T('brings future performance back in line with the plan', 'traz o desempenho futuro de volta ao plano', 'devuelve el desempeño futuro al plan')),
             (T('Preventive action', 'Ação preventiva', 'Acción preventiva'), T('reduces the chance of a future problem', 'reduz a chance de um problema futuro', 'reduce la probabilidad de un problema futuro')),
             (T('Defect repair', 'Reparo de defeito', 'Reparación de defectos'), T('fixes a product that doesn\'t meet requirements', 'corrige um produto fora dos requisitos', 'corrige un producto que no cumple los requisitos')),
             (T('Change request', 'Pedido de mudança', 'Solicitud de cambio'), T('when the baseline itself must change', 'quando a própria linha de base precisa mudar', 'cuando la propia línea base debe cambiar'))]
    for i, (n, d) in enumerate(items):
        y = 80 + i * 74
        b += box(560, y, 330, 62, 'slate', 10) + text(576, y + 24, n[L], 12.5, 800, INK, anchor='start') + text(576, y + 44, d[L], 10.5, 600, MUTED, anchor='start', wrapn=52)
    b += text(W / 2, 426, T('Monitoring runs through the whole project, from the first week to the closure report.', 'O monitoramento acompanha todo o projeto, da primeira semana ao relatório de encerramento.', 'El seguimiento acompaña todo el proyecto, desde la primera semana hasta el informe de cierre.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch09_transition(L):
    title = T('Transition to operations', 'Transição para a operação', 'Transición a operaciones')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    phases = [('blue', T('Before go-live', 'Antes da entrada', 'Antes del arranque'), [T('support model agreed', 'modelo de suporte combinado', 'modelo de soporte acordado'), T('runbooks and known errors', 'runbooks e erros conhecidos', 'runbooks y errores conocidos'), T('service desk trained', 'central de serviços treinada', 'centro de servicio formado'), T('monitoring and backups set up', 'monitoramento e backups prontos', 'monitorización y copias listas'), T('go/no-go decision', 'decisão de seguir ou não (go/no-go)', 'decisión go/no-go')]),
              ('amber', T('Go-live and hypercare', 'Entrada e hypercare', 'Arranque e hypercare'), [T('cutover plan with a rollback', 'plano de virada com retorno', 'plan de corte con marcha atrás'), T('project team on call', 'equipe do projeto de plantão', 'equipo del proyecto de guardia'), T('daily review of incidents', 'revisão diária de incidentes', 'revisión diaria de incidentes'), T('2 to 6 weeks of extra support', '2 a 6 semanas de suporte extra', '2 a 6 semanas de soporte extra')]),
              ('green', T('Handover', 'Entrega', 'Traspaso'), [T('exit criteria met', 'critérios de saída cumpridos', 'criterios de salida cumplidos'), T('operations accepts the service', 'a operação aceita o serviço', 'operaciones acepta el servicio'), T('open defects transferred', 'defeitos abertos transferidos', 'defectos abiertos transferidos'), T('benefits owner named', 'dono dos benefícios nomeado', 'dueño de los beneficios nombrado')])]
    for i, (col, n, its) in enumerate(phases):
        x = 30 + i * 296
        b += box(x, 56, 268, 280, col, 14) + text(x + 134, 88, n[L], 15, 800, C[col][1])
        for k, it in enumerate(its):
            b += text(x + 24, 128 + k * 40, '✓ ' + it[L], 11.5, 700, INK, anchor='start', wrapn=34)
        if i < 2:
            b += arrow(x + 268, 196, x + 296, 196)
    b += text(W / 2, 370, T('The project ends; the service goes on. Plan the handover from the start, not in the last week.', 'O projeto termina; o serviço continua. Planeje a entrega desde o início, não na última semana.', 'El proyecto termina; el servicio continúa. Planifique el traspaso desde el inicio, no en la última semana.')[L], 12, 800, INK)
    b += text(W / 2, 398, T('In ITIL terms (Volume 6), this is release and deployment plus service transition.', 'Nos termos do ITIL (Volume 6), isso é liberação e implantação mais transição de serviço.', 'En términos de ITIL (Volumen 6), esto es liberación y despliegue más transición del servicio.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch09_closure(L):
    title = T('Closing a project', 'Encerrando um projeto', 'Cerrar un proyecto')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [('green', T('Final acceptance', 'Aceite final', 'Aceptación final'), T('sponsor signs off the deliverables', 'patrocinador aceita as entregas', 'el patrocinador acepta los entregables')),
             ('blue', T('Close contracts', 'Encerrar contratos', 'Cerrar contratos'), T('final invoices, claims, data returned', 'faturas finais, pendências, dados devolvidos', 'facturas finales, reclamaciones, datos devueltos')),
             ('violet', T('Lessons learned', 'Lições aprendidas', 'Lecciones aprendidas'), T('what to repeat, what to change', 'o que repetir, o que mudar', 'qué repetir, qué cambiar')),
             ('amber', T('Final report', 'Relatório final', 'Informe final'), T('scope, time, cost, quality vs baseline', 'escopo, prazo, custo, qualidade vs linha de base', 'alcance, plazo, costo, calidad vs línea base')),
             ('teal', T('Archive', 'Arquivar', 'Archivar'), T('documents stored per the retention policy', 'documentos guardados conforme a política de retenção', 'documentos guardados según la política de retención')),
             ('rose', T('Release and celebrate', 'Liberar e comemorar', 'Liberar y celebrar'), T('people back to their teams, thanks, recognition', 'pessoas de volta às equipes, agradecimentos, reconhecimento', 'personas de vuelta a sus equipos, agradecimiento, reconocimiento'))]
    n = len(steps); w = (860 - 10 * (n - 1)) / n
    for i, (col, nm, d) in enumerate(steps):
        x = 30 + i * (w + 10)
        b += box(x, 64, w, 200, col, 12) + text(x + w / 2, 94, str(i + 1), 20, 800, C[col][1]) + text(x + w / 2, 124, nm[L], 12.5, 800, C[col][1], wrapn=14) + text(x + w / 2, 182, d[L], 10.5, 700, INK, wrapn=18)
        if i < n - 1:
            b += arrow(x + w, 164, x + w + 10, 164)
    b += text(W / 2, 300, T('Projects that are canceled early still need closure: record why, what was delivered and what was learned.', 'Projetos cancelados antes do fim também precisam de encerramento: registre por quê, o que foi entregue e o que se aprendeu.', 'Los proyectos cancelados antes de tiempo también necesitan cierre: registre por qué, qué se entregó y qué se aprendió.')[L], 12, 800, INK, wrapn=110)
    b += text(W / 2, 360, T('Benefits are usually measured after closure, by the business owner named in the business case.', 'Os benefícios costumam ser medidos depois do encerramento, pelo dono do negócio indicado no caso de negócio.', 'Los beneficios suelen medirse después del cierre, por el dueño del negocio indicado en el caso de negocio.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v7-ch09-evm': v7_ch09_evm, 'v7-ch09-formulas': v7_ch09_formulas, 'v7-ch09-cycle': v7_ch09_cycle, 'v7-ch09-transition': v7_ch09_transition, 'v7-ch09-closure': v7_ch09_closure})


# ---------------------------------------------------------------- Chapter 10: Scrum, the framework
def v7_ch10_framework(L):
    title = T('The Scrum framework in one picture', 'O framework Scrum numa imagem', 'El marco Scrum en una imagen')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    def stack(x, y, n, col, w=110):
        s = ''
        for i in range(n):
            s += f"<rect x='{x}' y='{y + i * 18}' width='{w}' height='14' rx='3' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.2'/>"
        return s
    b += stack(40, 120, 8, 'blue') + text(95, 100, T('Product Backlog', 'Product Backlog', 'Product Backlog')[L], 13, 800, C['blue'][1]) + text(95, 285, T('commitment: Product Goal', 'compromisso: Meta do Produto', 'compromiso: Objetivo del Producto')[L], 10.5, 700, MUTED, wrapn=22)
    b += arrow(156, 170, 200, 170)
    b += box(200, 130, 130, 80, 'violet', 12) + text(265, 162, T('Sprint Planning', 'Planejamento da Sprint', 'Planificación del Sprint')[L], 12.5, 800, C['violet'][1], wrapn=16) + text(265, 192, T('why, what, how', 'por quê, o quê, como', 'por qué, qué, cómo')[L], 10.5, 700, INK)
    b += arrow(330, 170, 370, 170)
    b += stack(370, 130, 4, 'amber', 100) + text(420, 112, T('Sprint Backlog', 'Sprint Backlog', 'Sprint Backlog')[L], 12.5, 800, C['amber'][1]) + text(420, 222, T('commitment: Sprint Goal', 'compromisso: Meta da Sprint', 'compromiso: Objetivo del Sprint')[L], 10.5, 700, MUTED, wrapn=20)
    b += f"<circle cx='580' cy='170' r='86' fill='none' stroke='{C['teal'][1]}' stroke-width='3' stroke-dasharray='10 6'/>"
    b += f"<circle cx='580' cy='98' r='26' fill='{C['teal'][0]}' stroke='{C['teal'][1]}' stroke-width='1.6'/>" + text(580, 96, T('Daily', 'Daily', 'Daily')[L], 10, 800, C['teal'][1]) + text(580, 109, 'Scrum', 10, 800, C['teal'][1])
    b += text(580, 168, T('Sprint', 'Sprint', 'Sprint')[L], 16, 800, C['teal'][1]) + text(580, 190, T('1 month or less', '1 mês ou menos', '1 mes o menos')[L], 11, 700, INK)
    b += arrow(470, 170, 494, 170) + arrow(666, 170, 700, 170)
    b += f"<rect x='700' y='132' width='92' height='76' rx='10' fill='{C['green'][0]}' stroke='{C['green'][1]}' stroke-width='2'/>" + text(746, 166, T('Increment', 'Incremento', 'Incremento')[L], 12.5, 800, C['green'][1]) + text(856, 160, T('commitment: Definition of Done', 'compromisso: Definição de Pronto', 'compromiso: Definición de Terminado')[L], 10.5, 700, MUTED, wrapn=14)
    b += box(560, 300, 160, 64, 'rose', 12) + text(640, 328, T('Sprint Review', 'Revisão da Sprint', 'Revisión del Sprint')[L], 12.5, 800, C['rose'][1]) + text(640, 348, T('inspect the outcome', 'inspecionar o resultado', 'inspeccionar el resultado')[L], 10.5, 700, INK)
    b += box(340, 300, 180, 64, 'slate', 12) + text(430, 328, T('Sprint Retrospective', 'Retrospectiva da Sprint', 'Retrospectiva del Sprint')[L], 12.5, 800, INK) + text(430, 348, T('inspect how we work', 'inspecionar como trabalhamos', 'inspeccionar cómo trabajamos')[L], 10.5, 700, INK)
    b += f"<path d='M746,212 C746,260 700,270 680,296' fill='none' stroke='{MUTED}' stroke-width='2.2' marker-end='url(#ar)'/>" + arrow(560, 332, 522, 332)
    b += f"<path d='M340,332 C220,332 170,300 152,262' fill='none' stroke='{MUTED}' stroke-width='2.2' stroke-dasharray='6 5' marker-end='url(#ar)'/>"
    b += text(220, 352, T('next Sprint starts right away', 'a próxima Sprint começa em seguida', 'el siguiente Sprint empieza enseguida')[L], 10.5, 700, MUTED)
    b += text(W / 2, 410, T('Scrum Team: one Product Owner, one Scrum Master and the Developers, usually 10 people or fewer.', 'Time Scrum: um Product Owner, um Scrum Master e os Developers, em geral 10 pessoas ou menos.', 'Equipo Scrum: un Product Owner, un Scrum Master y los Developers, normalmente 10 personas o menos.')[L], 12, 800, INK)
    return svg(W, H, b, title)


def v7_ch10_team(L):
    title = T('The Scrum Team: three accountabilities', 'O Time Scrum: três responsabilidades', 'El Equipo Scrum: tres responsabilidades')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    cols = [('blue', 'Product Owner', T('one person, not a committee', 'uma pessoa, não um comitê', 'una persona, no un comité'),
             [T('maximizes the value of the product', 'maximiza o valor do produto', 'maximiza el valor del producto'), T('develops and communicates the Product Goal', 'define e comunica a Meta do Produto', 'define y comunica el Objetivo del Producto'), T('creates, orders and explains Product Backlog items', 'cria, ordena e explica os itens do Product Backlog', 'crea, ordena y explica los elementos del Product Backlog'), T('may cancel a Sprint if its goal becomes obsolete', 'pode cancelar uma Sprint se a meta ficar obsoleta', 'puede cancelar un Sprint si su objetivo queda obsoleto')]),
            ('violet', 'Scrum Master', T('a true leader who serves', 'um líder que serve', 'un líder que sirve'),
             [T('accountable for the team\'s effectiveness', 'responde pela eficácia do time', 'responde de la eficacia del equipo'), T('coaches self-management and cross-functionality', 'orienta a autogestão e a multifuncionalidade', 'orienta la autogestión y la multifuncionalidad'), T('removes impediments', 'remove impedimentos', 'elimina impedimentos'), T('helps the organization understand Scrum', 'ajuda a organização a entender o Scrum', 'ayuda a la organización a entender Scrum')]),
            ('green', 'Developers', T('everyone who builds the Increment', 'todos os que constroem o Incremento', 'todos los que construyen el Incremento'),
             [T('create the plan for the Sprint (Sprint Backlog)', 'criam o plano da Sprint (Sprint Backlog)', 'crean el plan del Sprint (Sprint Backlog)'), T('build a usable Increment each Sprint', 'constroem um Incremento utilizável a cada Sprint', 'construyen un Incremento utilizable cada Sprint'), T('meet the Definition of Done', 'cumprem a Definição de Pronto', 'cumplen la Definición de Terminado'), T('adapt their plan daily toward the Sprint Goal', 'adaptam o plano todo dia rumo à Meta da Sprint', 'adaptan su plan cada día hacia el Objetivo del Sprint')])]
    for i, (col, n, sub, its) in enumerate(cols):
        x = 30 + i * 296
        b += box(x, 56, 268, 290, col, 14) + text(x + 134, 88, n, 16, 800, C[col][1]) + text(x + 134, 110, sub[L], 11, 700, MUTED)
        for k, it in enumerate(its):
            b += text(x + 20, 146 + k * 50, '• ' + it[L], 11.5, 700, INK, anchor='start', wrapn=36)
    b += text(W / 2, 378, T('No sub-teams and no hierarchy inside the Scrum Team. It is cross-functional and self-managing: it decides who does what, when and how.', 'Sem subtimes e sem hierarquia dentro do Time Scrum. Ele é multifuncional e autogerenciado: decide quem faz o quê, quando e como.', 'Sin subequipos ni jerarquía dentro del Equipo Scrum. Es multifuncional y autogestionado: decide quién hace qué, cuándo y cómo.')[L], 11.5, 800, INK, wrapn=120)
    return svg(W, H, b, title)


def v7_ch10_events(L):
    title = T('Scrum events and their timeboxes', 'Eventos do Scrum e seus timeboxes', 'Eventos de Scrum y sus timeboxes')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    rows = [('teal', T('Sprint', 'Sprint', 'Sprint')[L], T('1 month or less', '1 mês ou menos', '1 mes o menos')[L], T('container for all the other events; fixed length; a new one starts right after the previous ends', 'contém todos os outros eventos; duração fixa; a próxima começa logo após o fim da anterior', 'contiene todos los demás eventos; duración fija; el siguiente empieza justo al terminar el anterior')[L]),
            ('violet', T('Sprint Planning', 'Planejamento da Sprint', 'Planificación del Sprint')[L], T('max 8 h', 'máx. 8 h', 'máx. 8 h')[L], T('why this Sprint is valuable (Sprint Goal), what can be done, how it will be done', 'por que a Sprint é valiosa (Meta da Sprint), o que pode ser feito e como', 'por qué el Sprint es valioso (Objetivo del Sprint), qué puede hacerse y cómo')[L]),
            ('blue', 'Daily Scrum', T('15 min', '15 min', '15 min')[L], T('Developers inspect progress toward the Sprint Goal and adapt the plan; same time and place each day', 'os Developers inspecionam o progresso rumo à Meta da Sprint e adaptam o plano; mesmo horário e local', 'los Developers inspeccionan el avance hacia el Objetivo del Sprint y adaptan el plan; misma hora y lugar')[L]),
            ('rose', T('Sprint Review', 'Revisão da Sprint', 'Revisión del Sprint')[L], T('max 4 h', 'máx. 4 h', 'máx. 4 h')[L], T('the team and stakeholders inspect the outcome and decide what to do next; a working session, not a presentation', 'time e partes interessadas inspecionam o resultado e decidem os próximos passos; sessão de trabalho, não apresentação', 'equipo e interesados inspeccionan el resultado y deciden los siguientes pasos; sesión de trabajo, no presentación')[L]),
            ('slate', T('Sprint Retrospective', 'Retrospectiva da Sprint', 'Retrospectiva del Sprint')[L], T('max 3 h', 'máx. 3 h', 'máx. 3 h')[L], T('the team inspects how it worked (people, interactions, processes, tools, Definition of Done) and plans improvements', 'o time inspeciona como trabalhou (pessoas, interações, processos, ferramentas, Definição de Pronto) e planeja melhorias', 'el equipo inspecciona cómo trabajó (personas, interacciones, procesos, herramientas, Definición de Terminado) y planifica mejoras')[L])]
    for i, (col, n, tb, d) in enumerate(rows):
        y = 52 + i * 64
        b += f"<rect x='30' y='{y}' width='860' height='56' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.3'/>" + text(46, y + 34, n, 13.5, 800, C[col][1] if col != 'slate' else INK, anchor='start')
        b += f"<rect x='250' y='{y + 14}' width='110' height='28' rx='14' fill='#ffffff' stroke='{C[col][1]}'/>" + text(305, y + 33, tb, 12, 800, INK)
        b += text(378, y + 24, d, 11, 600, INK, anchor='start', wrapn=80)
    b += text(W / 2, 384, T('Timeboxes are for a one-month Sprint; for shorter Sprints the events are usually shorter. The Daily Scrum is always 15 minutes.', 'Os timeboxes valem para uma Sprint de um mês; em Sprints mais curtas os eventos costumam ser mais curtos. A Daily Scrum é sempre de 15 minutos.', 'Los timeboxes son para un Sprint de un mes; en Sprints más cortos los eventos suelen ser más cortos. La Daily Scrum siempre dura 15 minutos.')[L], 11.5, 800, INK, wrapn=120)
    return svg(W, H, b, title)


def v7_ch10_artifacts(L):
    title = T('Artifacts and their commitments', 'Artefatos e seus compromissos', 'Artefactos y sus compromisos')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    cols = [('blue', 'Product Backlog', T('Product Goal', 'Meta do Produto', 'Objetivo del Producto'), T('an ordered, emerging list of what is needed to improve the product; the single source of work', 'lista ordenada e em evolução do que é preciso para melhorar o produto; fonte única de trabalho', 'lista ordenada y emergente de lo necesario para mejorar el producto; fuente única de trabajo'), T('the long-term objective the team plans against', 'o objetivo de longo prazo que orienta o planejamento', 'el objetivo a largo plazo que guía la planificación')),
            ('amber', 'Sprint Backlog', T('Sprint Goal', 'Meta da Sprint', 'Objetivo del Sprint'), T('the Sprint Goal, the items selected and the plan to deliver them; owned by the Developers', 'a Meta da Sprint, os itens escolhidos e o plano para entregá-los; dos Developers', 'el Objetivo del Sprint, los elementos elegidos y el plan para entregarlos; de los Developers'), T('the single objective for the Sprint; gives flexibility on the exact work', 'o único objetivo da Sprint; dá flexibilidade quanto ao trabalho exato', 'el único objetivo del Sprint; da flexibilidad sobre el trabajo exacto')),
            ('green', 'Increment', T('Definition of Done', 'Definição de Pronto', 'Definición de Terminado'), T('a usable step toward the Product Goal; several can be created and released in one Sprint', 'um passo utilizável rumo à Meta do Produto; vários podem ser criados e liberados numa Sprint', 'un paso utilizable hacia el Objetivo del Producto; pueden crearse y liberarse varios en un Sprint'), T('the quality standard work must meet to be part of an Increment', 'o padrão de qualidade que o trabalho precisa cumprir para fazer parte de um Incremento', 'el estándar de calidad que el trabajo debe cumplir para formar parte de un Incremento'))]
    for i, (col, n, c, d, cd) in enumerate(cols):
        x = 30 + i * 296
        b += box(x, 56, 268, 150, col, 14) + text(x + 134, 86, n if L == 'en' or n != 'Increment' else T('Increment', 'Incremento', 'Incremento')[L], 15, 800, C[col][1]) + text(x + 134, 116, d[L], 11, 700, INK, wrapn=38)
        b += arrow(x + 134, 206, x + 134, 232)
        b += f"<rect x='{x}' y='236' width='268' height='110' rx='14' fill='#ffffff' stroke='{C[col][1]}' stroke-width='2' stroke-dasharray='6 4'/>" + text(x + 134, 262, T('commitment', 'compromisso', 'compromiso')[L], 10.5, 700, MUTED) + text(x + 134, 284, c[L], 14, 800, C[col][1]) + text(x + 134, 310, cd[L], 10.5, 700, INK, wrapn=38)
    b += text(W / 2, 384, T('Each artifact has a commitment that gives it focus and lets everyone measure progress.', 'Cada artefato tem um compromisso que lhe dá foco e permite medir o progresso.', 'Cada artefacto tiene un compromiso que le da foco y permite medir el avance.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch10_pillars(L):
    title = T('Empiricism, lean thinking and the Scrum values', 'Empirismo, pensamento lean e os valores do Scrum', 'Empirismo, pensamiento lean y los valores de Scrum')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += f"<path d='M160,130 L460,58 L760,130 Z' fill='{C['violet'][0]}' stroke='{C['violet'][1]}' stroke-width='2'/>" + text(460, 104, T('Empiricism: knowledge comes from experience', 'Empirismo: o conhecimento vem da experiência', 'Empirismo: el conocimiento viene de la experiencia')[L], 13, 800, C['violet'][1]) + text(460, 122, T('+ lean thinking: cut waste, focus on essentials', '+ pensamento lean: cortar desperdício, focar no essencial', '+ pensamiento lean: reducir desperdicio, centrarse en lo esencial')[L], 10.5, 700, INK)
    pillars = [(T('Transparency', 'Transparência', 'Transparencia'), T('the process and the work are visible to those who do it and those who receive it', 'o processo e o trabalho são visíveis para quem faz e para quem recebe', 'el proceso y el trabajo son visibles para quien lo hace y quien lo recibe')),
               (T('Inspection', 'Inspeção', 'Inspección'), T('artifacts and progress are checked often to detect problems', 'artefatos e progresso são verificados com frequência para detectar problemas', 'los artefactos y el avance se revisan a menudo para detectar problemas')),
               (T('Adaptation', 'Adaptação', 'Adaptación'), T('when something drifts outside acceptable limits, adjust as soon as possible', 'quando algo sai dos limites aceitáveis, ajuste o quanto antes', 'cuando algo se desvía de los límites aceptables, ajuste cuanto antes'))]
    for i, (n, d) in enumerate(pillars):
        x = 190 + i * 190
        b += f"<rect x='{x}' y='138' width='160' height='160' rx='6' fill='#ffffff' stroke='{C['violet'][1]}' stroke-width='1.8'/>" + text(x + 80, 168, n[L], 13, 800, C['violet'][1]) + text(x + 80, 196, d[L], 10.5, 700, INK, wrapn=24)
    b += f"<rect x='150' y='300' width='620' height='16' rx='4' fill='{C['violet'][0]}' stroke='{C['violet'][1]}'/>"
    vals = [T('Commitment', 'Compromisso', 'Compromiso'), T('Focus', 'Foco', 'Foco'), T('Openness', 'Abertura', 'Apertura'), T('Respect', 'Respeito', 'Respeto'), T('Courage', 'Coragem', 'Coraje')]
    for i, v in enumerate(vals):
        x = 130 + i * 136
        b += f"<rect x='{x}' y='326' width='124' height='40' rx='20' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='1.4'/>" + text(x + 62, 351, v[L], 12, 800, C['amber'][1])
    b += text(W / 2, 396, T('The five values are the foundation: when the team lives them, the pillars come to life and trust grows.', 'Os cinco valores são a base: quando o time os vive, os pilares ganham vida e a confiança cresce.', 'Los cinco valores son la base: cuando el equipo los vive, los pilares cobran vida y la confianza crece.')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v7-ch10-framework': v7_ch10_framework, 'v7-ch10-team': v7_ch10_team, 'v7-ch10-events': v7_ch10_events, 'v7-ch10-artifacts': v7_ch10_artifacts, 'v7-ch10-pillars': v7_ch10_pillars})


# ---------------------------------------------------------------- Chapter 11: Scrum in practice
def v7_ch11_story(L):
    title = T('Anatomy of a user story', 'Anatomia de uma história de usuário', 'Anatomía de una historia de usuario')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += f"<rect x='30' y='56' width='420' height='200' rx='6' fill='#fffdf3' stroke='{C['amber'][1]}' stroke-width='2'/>"
    b += text(46, 82, 'S2', 12, 800, MUTED, anchor='start') + f"<circle cx='420' cy='78' r='16' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(420, 83, '8', 13, 800, C['amber'][1])
    parts = [(T('As a', 'Como', 'Como')[L], T('cooperative member,', 'associado da cooperativa,', 'socio de la cooperativa,')[L], T('who', 'quem', 'quién')[L]),
             (T('I want', 'quero', 'quiero')[L], T('to pay a bill by scanning its barcode', 'pagar uma conta lendo o código de barras', 'pagar una factura escaneando su código de barras')[L], T('what', 'o quê', 'qué')[L]),
             (T('so that', 'para', 'para')[L], T("I don't need to go to a branch.", 'não precisar ir a uma agência.', 'no tener que ir a una sucursal.')[L], T('why', 'por quê', 'por qué')[L])]
    for i, (k, v, tag) in enumerate(parts):
        y = 120 + i * 44
        b += text(46, y, k, 14, 800, C['amber'][1], anchor='start') + text(124, y, v, 13, 600, INK, anchor='start', wrapn=40)
        b += f"<rect x='462' y='{y - 16}' width='56' height='22' rx='11' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(490, y, tag, 10.5, 800, C['amber'][1])
    b += text(240, 246, T('the card is a promise of a conversation', 'o cartão é a promessa de uma conversa', 'la tarjeta es la promesa de una conversación')[L], 10.5, 700, MUTED)
    b += f"<rect x='540' y='56' width='350' height='200' rx='10' fill='{C['green'][0]}' stroke='{C['green'][1]}' stroke-width='1.6'/>" + text(715, 80, T('Acceptance criteria', 'Critérios de aceitação', 'Criterios de aceptación')[L], 14, 800, C['green'][1])
    ac = [T('Given a valid barcode, when I scan it, then the amount and due date appear.', 'Dado um código válido, quando eu o leio, então aparecem o valor e o vencimento.', 'Dado un código válido, cuando lo escaneo, entonces aparecen el importe y el vencimiento.'),
          T('Given a balance too low, when I confirm, then I see a clear error.', 'Dado saldo insuficiente, quando confirmo, então vejo um erro claro.', 'Dado un saldo insuficiente, cuando confirmo, entonces veo un error claro.'),
          T('A receipt is saved in my history.', 'Um comprovante fica salvo no histórico.', 'Se guarda un comprobante en mi historial.'),
          T('Works without a camera by typing the number.', 'Funciona sem câmera, digitando o número.', 'Funciona sin cámara, tecleando el número.')]
    for i, a in enumerate(ac):
        b += text(556, 108 + i * 38, '✓ ' + a[L], 10.8, 600, INK, anchor='start', wrapn=52)
    inv = [('I', T('Independent', 'Independente', 'Independiente')), ('N', T('Negotiable', 'Negociável', 'Negociable')), ('V', T('Valuable', 'Valiosa', 'Valiosa')),
           ('E', T('Estimable', 'Estimável', 'Estimable')), ('S', T('Small', 'Pequena', 'Pequeña')), ('T', T('Testable', 'Testável', 'Comprobable'))]
    b += text(W / 2, 290, T('A good story is INVEST', 'Uma boa história é INVEST', 'Una buena historia es INVEST')[L], 14, 800, INK)
    for i, (k, n) in enumerate(inv):
        x = 40 + i * 142
        b += box(x, 306, 130, 70, 'violet', 10) + text(x + 65, 336, k, 22, 800, C['violet'][1]) + text(x + 65, 360, n[L], 11.5, 700, INK)
    b += text(W / 2, 410, T('Not every Product Backlog item must be a user story, but every item needs a clear purpose and a way to check it is done.', 'Nem todo item do Product Backlog precisa ser uma história de usuário, mas todo item precisa de um propósito claro e de uma forma de verificar que está pronto.', 'No todo elemento del Product Backlog debe ser una historia de usuario, pero todo elemento necesita un propósito claro y una forma de comprobar que está terminado.')[L], 11, 700, MUTED, wrapn=130)
    return svg(W, H, b, title)


def v7_ch11_backlog(L):
    title = T('A healthy Product Backlog', 'Um Product Backlog saudável', 'Un Product Backlog saludable')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    levels = [(T('small, detailed, estimated: ready for the next 1–2 Sprints', 'pequenos, detalhados e estimados: prontos para as próximas 1–2 Sprints', 'pequeños, detallados y estimados: listos para los próximos 1–2 Sprints'), 'green', 6, 18),
              (T('features: roughly sized, being refined', 'funcionalidades: tamanho aproximado, em refinamento', 'funcionalidades: tamaño aproximado, en refinamiento'), 'amber', 4, 28),
              (T('epics and ideas: large, vague, may never be built', 'épicos e ideias: grandes, vagos, talvez nunca sejam feitos', 'épicas e ideas: grandes, vagas, quizá nunca se construyan'), 'rose', 2, 44)]
    y = 60
    for i, (lab, col, n, hgt) in enumerate(levels):
        for k in range(n):
            w = 180 + i * 70
            x = 250 - w / 2
            b += f"<rect x='{x}' y='{y}' width='{w}' height='{hgt - 4}' rx='4' fill='{C[col][0]}' stroke='{C[col][1]}'/>"
            y += hgt
        b += text(250 + (180 + i * 70) / 2 + 14, y - n * hgt / 2 - 4, lab[L], 11, 700, C[col][1], anchor='start', wrapn=26)
        y += 6
    b += f"<line x1='40' y1='64' x2='40' y2='{y - 10}' stroke='{INK}' stroke-width='2' marker-end='url(#ar)'/>" + text(30, 60, T('higher order', 'mais alto', 'más arriba')[L], 10.5, 800, INK, anchor='start')
    b += text(54, y - 2, T('lower', 'mais baixo', 'más abajo')[L], 10.5, 800, MUTED, anchor='start')
    b += box(600, 60, 290, 230, 'blue', 12) + text(745, 86, T('DEEP', 'DEEP', 'DEEP')[L], 16, 800, C['blue'][1])
    deep = [('D', T('Detailed appropriately: more detail near the top', 'Detalhado na medida certa: mais detalhe no topo', 'Detallado adecuadamente: más detalle arriba')),
            ('E', T('Estimated: sized by the Developers', 'Estimado: dimensionado pelos Developers', 'Estimado: dimensionado por los Developers')),
            ('E', T('Emergent: changes as the team learns', 'Emergente: muda conforme o time aprende', 'Emergente: cambia a medida que el equipo aprende')),
            ('P', T('Prioritized: ordered by the Product Owner', 'Priorizado: ordenado pelo Product Owner', 'Priorizado: ordenado por el Product Owner'))]
    for i, (k, d) in enumerate(deep):
        b += text(622, 126 + i * 42, k, 18, 800, C['blue'][1], anchor='start') + text(648, 120 + i * 42, d[L], 11, 700, INK, anchor='start', wrapn=32)
    b += box(600, 306, 290, 96, 'slate', 12) + text(745, 330, T('Refinement', 'Refinamento', 'Refinamiento')[L], 13.5, 800, INK) + text(745, 352, T('ongoing; usually up to about 10% of the Developers\' time; splits, clarifies and sizes items', 'contínuo; em geral até cerca de 10% do tempo dos Developers; divide, esclarece e dimensiona itens', 'continuo; suele ocupar hasta un 10% del tiempo de los Developers; divide, aclara y dimensiona elementos')[L], 10.5, 700, INK, wrapn=40)
    return svg(W, H, b, title)


def v7_ch11_poker(L):
    title = T('Planning poker with story points', 'Planning poker com story points', 'Planning poker con story points')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    cards = ['0', '1', '2', '3', '5', '8', '13', '20', '40', '100', '?']
    for i, c in enumerate(cards):
        x = 46 + i * 78
        hl = c in ('5', '8', '13')
        b += f"<rect x='{x}' y='56' width='60' height='86' rx='8' fill='{C['blue'][0] if hl else '#ffffff'}' stroke='{C['blue'][1]}' stroke-width='{2 if hl else 1.3}'/>" + text(x + 30, 108, c, 20 if len(c) < 3 else 17, 800, C['blue'][1])
    b += text(W / 2, 164, T('a modified Fibonacci scale: the bigger the item, the less precise the estimate can be', 'uma escala de Fibonacci modificada: quanto maior o item, menos precisa pode ser a estimativa', 'una escala de Fibonacci modificada: cuanto mayor es el elemento, menos precisa puede ser la estimación')[L], 11.5, 700, MUTED)
    steps = [T('The Product Owner explains the item and answers questions', 'O Product Owner explica o item e responde às dúvidas', 'El Product Owner explica el elemento y responde dudas'),
             T('Each Developer picks a card in secret', 'Cada Developer escolhe uma carta em segredo', 'Cada Developer elige una carta en secreto'),
             T('All cards are shown at the same time', 'Todos mostram as cartas ao mesmo tempo', 'Todos muestran las cartas a la vez'),
             T('Highest and lowest explain their reasons', 'O maior e o menor explicam suas razões', 'El más alto y el más bajo explican sus razones'),
             T('Vote again until the estimates converge', 'Votam de novo até as estimativas convergirem', 'Se vota de nuevo hasta que las estimaciones converjan')]
    for i, s in enumerate(steps):
        x = 30 + i * 176
        b += box(x, 190, 160, 110, 'violet', 12) + f"<circle cx='{x + 24}' cy='214' r='14' fill='{C['violet'][1]}'/>" + text(x + 24, 219, str(i + 1), 12.5, 800, '#ffffff') + text(x + 80, 248, s[L], 11, 700, INK, wrapn=22)
        if i < 4:
            b += arrow(x + 160, 245, x + 176, 245)
    b += box(30, 322, 860, 74, 'amber', 12)
    b += text(W / 2, 348, T('Story points are relative: an 8 is roughly four times a 2. They measure size, effort, complexity and uncertainty together, not hours.', 'Story points são relativos: um 8 é cerca de quatro vezes um 2. Medem tamanho, esforço, complexidade e incerteza juntos, não horas.', 'Los story points son relativos: un 8 es más o menos cuatro veces un 2. Miden a la vez tamaño, esfuerzo, complejidad e incertidumbre, no horas.')[L], 11.5, 700, INK, wrapn=120)
    b += text(W / 2, 384, T('Only the people who will do the work estimate it. Points are not comparable between teams.', 'Só quem fará o trabalho o estima. Pontos não são comparáveis entre times.', 'Solo quienes harán el trabajo lo estiman. Los puntos no son comparables entre equipos.')[L], 11.5, 800, C['amber'][1])
    return svg(W, H, b, title)


def v7_ch11_burn(L):
    title = T('Burndown and burnup charts', 'Gráficos burndown e burnup', 'Gráficos burndown y burnup')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    def axes(x0, y0, w, h, xs, ymax, step, xl, yl):
        o = ''
        for v in range(0, ymax + 1, step):
            yy = y0 + h - v / ymax * h
            o += f"<line x1='{x0}' y1='{yy:.1f}' x2='{x0 + w}' y2='{yy:.1f}' stroke='{LINE}'/>" + text(x0 - 6, yy + 4, str(v), 10, 600, MUTED, anchor='end')
        for i in range(xs + 1):
            o += text(x0 + i * w / xs, y0 + h + 16, str(i), 10, 600, MUTED)
        o += text(x0 + w / 2, y0 + h + 34, xl, 10.5, 700, MUTED) + text(x0 - 34, y0 - 10, yl, 10.5, 700, MUTED, anchor='start')
        return o
    def path(pts, x0, y0, w, h, xs, ymax, col, wd=3, dash=''):
        d = 'M' + ' L'.join(f'{x0 + i * w / xs:.1f},{y0 + h - v / ymax * h:.1f}' for i, v in pts)
        da = f"stroke-dasharray='{dash}'" if dash else ''
        return f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{wd}' {da}/>"
    x0, y0, w, h = 80, 80, 320, 240
    b += text(240, 62, T('Sprint burndown: work left in the Sprint', 'Burndown da Sprint: trabalho restante', 'Burndown del Sprint: trabajo restante')[L], 13, 800, INK)
    b += axes(x0, y0, w, h, 10, 40, 10, T('day of the Sprint', 'dia da Sprint', 'día del Sprint')[L], T('points', 'pontos', 'puntos')[L])
    b += path([(0, 40), (10, 0)], x0, y0, w, h, 10, 40, MUTED, 2, '6 5')
    act = [40, 40, 37, 35, 35, 29, 24, 21, 13, 8, 3]
    b += path(list(enumerate(act)), x0, y0, w, h, 10, 40, C['rose'][1])
    b += text(x0 + 6 * w / 10 + 6, y0 + h - 42 / 40 * h * 0.4, T('ideal', 'ideal', 'ideal')[L], 10.5, 700, MUTED, anchor='start')
    b += text(x0 + 3 * w / 10, y0 + h - 37 / 40 * h - 8, T('actual', 'real', 'real')[L], 10.5, 800, C['rose'][1])
    X0 = 520
    b += text(700, 62, T('Release burnup: work done vs total scope', 'Burnup da release: feito x escopo total', 'Burnup de la release: hecho frente a alcance total')[L], 13, 800, INK)
    b += axes(X0, y0, w, h, 10, 200, 50, 'Sprint', T('points', 'pontos', 'puntos')[L])
    done = [0, 20, 38, 62, 82, 99, 121]
    scope = [150, 150, 150, 160, 165, 170, 175]
    b += path(list(enumerate(scope)), X0, y0, w, h, 10, 200, C['blue'][1], 3)
    b += path(list(enumerate(done)), X0, y0, w, h, 10, 200, C['green'][1], 3)
    b += path([(6, 175), (9.6, 193)], X0, y0, w, h, 10, 200, C['blue'][1], 2, '6 5') + path([(6, 121), (9.6, 193)], X0, y0, w, h, 10, 200, C['green'][1], 2, '6 5')
    b += f"<circle cx='{X0 + 9.6 * w / 10:.1f}' cy='{y0 + h - 193 / 200 * h:.1f}' r='6' fill='#ffffff' stroke='{INK}' stroke-width='2'/>"
    b += text(X0 + 2.2 * w / 10, y0 + h - 166 / 200 * h, T('scope', 'escopo', 'alcance')[L], 11, 800, C['blue'][1]) + text(X0 + 3.4 * w / 10, y0 + h - 40 / 200 * h, T('done', 'feito', 'hecho')[L], 11, 800, C['green'][1])
    b += text(X0 + 9.6 * w / 10, y0 + h - 193 / 200 * h - 14, T('forecast', 'previsão', 'previsión')[L], 10.5, 800, INK, anchor='end')
    b += text(W / 2, 398, T('A burnup shows scope changes that a burndown hides. Both are useful practices, but neither is required by Scrum.', 'O burnup mostra as mudanças de escopo que o burndown esconde. Ambos são práticas úteis, mas nenhum é exigido pelo Scrum.', 'El burnup muestra los cambios de alcance que el burndown oculta. Ambos son prácticas útiles, pero Scrum no exige ninguno.')[L], 11.5, 700, MUTED, wrapn=120)
    return svg(W, H, b, title)


def v7_ch11_scaling(L):
    title = T('Scaling Scrum: one product, many teams', 'Escalando o Scrum: um produto, vários times', 'Escalar Scrum: un producto, muchos equipos')[L]
    W, H = 920, 390; b = text(W / 2, 30, title, 19, 700)
    fws = [('blue', 'Nexus', 'Scrum.org', T('3–9 Scrum Teams; a Nexus Integration Team makes sure one integrated Increment is produced each Sprint; Nexus Sprint Planning, Daily Scrum and Review', '3–9 Times Scrum; um Nexus Integration Team garante um Incremento integrado a cada Sprint; eventos Nexus de planejamento, daily e revisão', '3–9 Equipos Scrum; un Nexus Integration Team asegura un Incremento integrado cada Sprint; eventos Nexus de planificación, daily y revisión')),
           ('green', 'LeSS', 'Large-Scale Scrum', T('one Product Owner and one Product Backlog for up to about 8 teams (LeSS Huge for more); keeps Scrum as simple as possible', 'um Product Owner e um Product Backlog para até cerca de 8 times (LeSS Huge para mais); mantém o Scrum o mais simples possível', 'un Product Owner y un Product Backlog para hasta unos 8 equipos (LeSS Huge para más); mantiene Scrum lo más simple posible')),
           ('amber', 'SAFe', 'Scaled Agile Framework', T('Agile Release Trains of about 50–125 people plan together every 8–12 weeks (PI Planning); adds portfolio and governance layers', 'Agile Release Trains de cerca de 50–125 pessoas planejam juntos a cada 8–12 semanas (PI Planning); acrescenta camadas de portfólio e governança', 'Agile Release Trains de unas 50–125 personas planifican juntas cada 8–12 semanas (PI Planning); añade capas de portafolio y gobierno')),
           ('violet', 'Scrum@Scale', 'Scrum Inc.', T('teams of teams linked by a Scrum of Scrums and an Executive Action Team; scales in a fractal way', 'times de times ligados por um Scrum of Scrums e um Executive Action Team; escala de forma fractal', 'equipos de equipos unidos por un Scrum of Scrums y un Executive Action Team; escala de forma fractal'))]
    for i, (col, n, org, d) in enumerate(fws):
        x = 30 + i * 218
        b += box(x, 56, 204, 196, col, 12) + text(x + 102, 84, n, 16, 800, C[col][1]) + text(x + 102, 104, org, 10.5, 700, MUTED) + text(x + 102, 132, d[L], 10.8, 600, INK, wrapn=30)
    b += box(30, 268, 860, 96, 'slate', 12) + text(W / 2, 294, T('What they have in common', 'O que têm em comum', 'Qué tienen en común')[L], 13.5, 800, INK)
    common = T('one product · one Product Backlog · one Product Goal · one integrated Increment each Sprint · shared Definition of Done · manage dependencies between teams · scale only when one team truly isn\'t enough',
               'um produto · um Product Backlog · uma Meta do Produto · um Incremento integrado a cada Sprint · Definição de Pronto compartilhada · gerenciar dependências entre times · escalar só quando um time realmente não basta',
               'un producto · un Product Backlog · un Objetivo del Producto · un Incremento integrado cada Sprint · Definición de Terminado compartida · gestionar dependencias entre equipos · escalar solo cuando un equipo de verdad no basta')
    b += text(W / 2, 322, common[L], 11.5, 700, INK, wrapn=110)
    return svg(W, H, b, title)


FIGS.update({'v7-ch11-story': v7_ch11_story, 'v7-ch11-backlog': v7_ch11_backlog, 'v7-ch11-poker': v7_ch11_poker, 'v7-ch11-burn': v7_ch11_burn, 'v7-ch11-scaling': v7_ch11_scaling})


# ---------------------------------------------------------------- Chapter 12: Kanban, Lean and DevOps
def v7_ch12_board(L):
    title = T('A Kanban board with WIP limits', 'Um quadro Kanban com limites de WIP', 'Un tablero Kanban con límites de WIP')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    cols = [(T('Ready', 'Pronto p/ começar', 'Listo')[L], 8, 6, 'slate'), (T('Analysis', 'Análise', 'Análisis')[L], 3, 2, 'violet'),
            (T('Development', 'Desenvolvimento', 'Desarrollo')[L], 4, 4, 'blue'), (T('Test', 'Teste', 'Prueba')[L], 3, 3, 'amber'),
            (T('Deploy', 'Implantação', 'Despliegue')[L], 2, 1, 'teal'), (T('Done', 'Concluído', 'Hecho')[L], 0, 5, 'green')]
    for i, (n, lim, cnt, col) in enumerate(cols):
        x = 30 + i * 146
        b += f"<rect x='{x}' y='52' width='136' height='300' rx='8' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.4'/>"
        b += text(x + 68, 74, n, 12.5, 800, C[col][1] if col != 'slate' else INK)
        if lim:
            b += f"<rect x='{x + 44}' y='82' width='48' height='20' rx='10' fill='#ffffff' stroke='{C[col][1]}'/>" + text(x + 68, 96, f'WIP {lim}', 10, 800, INK)
        for k in range(min(cnt, 6)):
            y = 112 + k * 38
            blocked = (i == 2 and k == 1)
            old = (i == 2 and k == 0)
            fill = C['rose'][0] if blocked else '#ffffff'
            b += f"<rect x='{x + 12}' y='{y}' width='112' height='30' rx='4' fill='{fill}' stroke='{C['rose'][1] if blocked else LINE}' stroke-width='{1.8 if blocked else 1}'/>"
            b += f"<rect x='{x + 12}' y='{y}' width='5' height='30' fill='{C[col][1]}'/>" + text(x + 22, y + 19, f'T-{120 + i * 7 + k}', 10.5, 700, INK, anchor='start')
            if blocked:
                b += text(x + 118, y + 19, T('blocked', 'bloqueado', 'bloqueado')[L], 9.5, 800, C['rose'][1], anchor='end')
            if old:
                b += f"<circle cx='{x + 112}' cy='{y + 15}' r='9' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(x + 112, y + 19, '9d', 8.5, 800, C['amber'][1])
    for i in range(4):
        x = 30 + (i + 1) * 146
        b += f"<path d='M{x + 40},370 L{x - 34},370' fill='none' stroke='{C['green'][1]}' stroke-width='2' marker-end='url(#ar)'/>"
    b += text(W / 2, 396, T('Work is pulled from the left when there is capacity, never pushed. A column at its limit means: stop starting, start finishing.', 'O trabalho é puxado da esquerda quando há capacidade, nunca empurrado. Coluna no limite significa: pare de começar, comece a terminar.', 'El trabajo se tira desde la izquierda cuando hay capacidad, nunca se empuja. Una columna en su límite significa: deje de empezar, empiece a terminar.')[L], 11.5, 800, INK, wrapn=120)
    b += text(W / 2, 424, T('Card age (9d) and blocked cards make problems visible early.', 'A idade do cartão (9d) e os cartões bloqueados mostram os problemas cedo.', 'La edad de la tarjeta (9d) y las tarjetas bloqueadas muestran pronto los problemas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch12_cfd(L):
    title = T('Reading a cumulative flow diagram', 'Lendo um diagrama de fluxo cumulativo', 'Leer un diagrama de flujo acumulado')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    x0, y0, w, h = 70, 60, 560, 300
    n = 12
    done = [0, 3, 7, 11, 15, 19, 22, 24, 26, 28, 31, 35, 39]
    test = [2, 6, 11, 15, 20, 25, 30, 34, 38, 41, 44, 48, 52]
    dev = [5, 10, 15, 20, 26, 31, 37, 42, 47, 51, 55, 59, 63]
    arr = [9, 15, 20, 26, 32, 37, 43, 48, 53, 58, 63, 67, 72]
    sx = lambda i: x0 + i * w / n
    sy = lambda v: y0 + h - v / 80 * h
    def band(top, bot, col):
        d = 'M' + ' L'.join(f'{sx(i):.1f},{sy(v):.1f}' for i, v in enumerate(top)) + ' L' + ' L'.join(f'{sx(i):.1f},{sy(v):.1f}' for i, v in reversed(list(enumerate(bot)))) + ' Z'
        return f"<path d='{d}' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.6'/>"
    zero = [0] * 13
    b += band(arr, dev, 'violet') + band(dev, test, 'blue') + band(test, done, 'amber') + band(done, zero, 'green')
    for v in range(0, 81, 20):
        b += text(x0 - 8, sy(v) + 4, str(v), 10, 600, MUTED, anchor='end')
    for i in range(0, 13, 2):
        b += text(sx(i), y0 + h + 16, str(i), 10, 600, MUTED)
    b += text(x0 + w / 2, y0 + h + 34, T('week', 'semana', 'semana')[L], 10.5, 700, MUTED) + text(x0 - 40, y0 - 10, T('items', 'itens', 'elementos')[L], 10.5, 700, MUTED, anchor='start')
    b += f"<line x1='{sx(10)}' y1='{sy(58)}' x2='{sx(10)}' y2='{sy(31)}' stroke='{INK}' stroke-width='2' marker-end='url(#ar)'/>" + text(sx(10) + 6, sy(46), 'WIP', 11, 800, INK, anchor='start')
    b += f"<line x1='{sx(4.3)}' y1='{sy(28)}' x2='{sx(9)}' y2='{sy(28)}' stroke='{INK}' stroke-width='2' stroke-dasharray='5 4' marker-end='url(#ar)'/>" + text(sx(6.6), sy(28) - 8, T('≈ cycle time', '≈ tempo de ciclo', '≈ tiempo de ciclo')[L], 11, 800, INK)
    leg = [('violet', T('Analysis', 'Análise', 'Análisis')), ('blue', T('Development', 'Desenvolvimento', 'Desarrollo')), ('amber', T('Test', 'Teste', 'Prueba')), ('green', T('Done', 'Concluído', 'Hecho'))]
    for i, (col, n2) in enumerate(leg):
        b += f"<rect x='660' y='{64 + i * 28}' width='18' height='18' rx='3' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(686, 78 + i * 28, n2[L], 11.5, 700, INK, anchor='start')
    notes = [T('Vertical distance between the top and the Done line = work in progress.', 'Distância vertical entre o topo e a linha de Concluído = trabalho em andamento.', 'Distancia vertical entre la parte superior y la línea de Hecho = trabajo en curso.'),
             T('Horizontal distance = approximate time an item takes to get through.', 'Distância horizontal = tempo aproximado que um item leva para passar.', 'Distancia horizontal = tiempo aproximado que tarda un elemento en pasar.'),
             T('A band that keeps widening (Test, from week 6) shows a bottleneck.', 'Uma faixa que só se alarga (Teste, a partir da semana 6) mostra um gargalo.', 'Una banda que no deja de ensancharse (Prueba, desde la semana 6) muestra un cuello de botella.'),
             T('A flat Done line means nothing is being delivered.', 'Uma linha de Concluído plana significa que nada está sendo entregue.', 'Una línea de Hecho plana significa que no se entrega nada.')]
    for i, t in enumerate(notes):
        b += text(660, 200 + i * 48, '• ' + t[L], 11, 700, INK, anchor='start', wrapn=36)
    return svg(W, H, b, title)


def v7_ch12_vsm(L):
    title = T('A value stream map: from request to production', 'Um mapa do fluxo de valor: do pedido à produção', 'Un mapa del flujo de valor: de la petición a producción')[L]
    W, H = 920, 400; b = text(W / 2, 30, title, 19, 700)
    steps = [(T('Request approved', 'Pedido aprovado', 'Petición aprobada'), 2, 120), (T('Analysis', 'Análise', 'Análisis'), 4, 72), (T('Development', 'Desenvolvimento', 'Desarrollo'), 16, 96),
             (T('Test', 'Teste', 'Prueba'), 6, 120), (T('Change board', 'Comitê de mudanças', 'Comité de cambios'), 1, 168), (T('Deploy', 'Implantação', 'Despliegue'), 3, 0)]
    for i, (n, pt, wt) in enumerate(steps):
        x = 24 + i * 148
        b += box(x, 60, 128, 70, 'blue', 10) + text(x + 64, 92, n[L], 12, 800, C['blue'][1], wrapn=16) + text(x + 64, 120, T(f'work {pt} h', f'trabalho {pt} h', f'trabajo {pt} h')[L], 10.5, 700, INK)
        if wt:
            b += f"<path d='M{x + 104},166 L{x + 148},166 L{x + 126},146 Z' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(x + 126, 186, T(f'wait {wt} h', f'espera {wt} h', f'espera {wt} h')[L], 10.5, 800, C['amber'][1])
            b += arrow(x + 128, 95, x + 148, 95)
    b += f"<path d='M24,220 " + ' '.join(f'L{24 + i * 148 + 128},220 L{24 + i * 148 + 128},244 L{24 + (i + 1) * 148},244 L{24 + (i + 1) * 148},220' for i in range(5)) + f" L{24 + 5 * 148 + 128},220' fill='none' stroke='{INK}' stroke-width='2'/>"
    b += text(W / 2, 270, T('process time (top of the line) vs waiting time (bottom)', 'tempo de processo (em cima) x tempo de espera (embaixo)', 'tiempo de proceso (arriba) frente a tiempo de espera (abajo)')[L], 11, 700, MUTED)
    tot_p = sum(s[1] for s in steps); tot_w = sum(s[2] for s in steps)
    b += box(60, 290, 240, 80, 'blue', 12) + text(180, 318, T('Process time', 'Tempo de processo', 'Tiempo de proceso')[L], 12, 800, C['blue'][1]) + text(180, 350, f'{tot_p} h', 20, 800, INK)
    b += box(340, 290, 240, 80, 'amber', 12) + text(460, 318, T('Lead time', 'Lead time', 'Lead time')[L], 12, 800, C['amber'][1]) + text(460, 350, f'{tot_p + tot_w} h ≈ {round((tot_p + tot_w) / 24)} ' + T('days', 'dias', 'días')[L], 20, 800, INK)
    eff = tot_p / (tot_p + tot_w) * 100
    b += box(620, 290, 240, 80, 'rose', 12) + text(740, 318, T('Flow efficiency', 'Eficiência do fluxo', 'Eficiencia del flujo')[L], 12, 800, C['rose'][1]) + text(740, 350, f'{eff:.0f}%'.replace('.', ','), 20, 800, INK)
    return svg(W, H, b, title)


def v7_ch12_pipeline(L):
    title = T('A deployment pipeline (CI/CD)', 'Um pipeline de implantação (CI/CD)', 'Un pipeline de despliegue (CI/CD)')[L]
    W, H = 920, 444; b = text(W / 2, 30, title, 19, 700)
    st = [('slate', T('Commit to main', 'Commit na main', 'Commit en main'), T('small changes, several times a day', 'mudanças pequenas, várias vezes ao dia', 'cambios pequeños, varias veces al día')),
          ('blue', T('Build', 'Build', 'Build'), T('compile and package once', 'compila e empacota uma vez', 'compila y empaqueta una vez')),
          ('blue', T('Automated tests', 'Testes automatizados', 'Pruebas automatizadas'), T('unit, integration, security scan', 'unidade, integração, varredura de segurança', 'unitarias, integración, análisis de seguridad')),
          ('amber', T('Deploy to staging', 'Implantar em homologação', 'Desplegar en preproducción'), T('same artifact, same scripts', 'mesmo artefato, mesmos scripts', 'mismo artefacto, mismos scripts')),
          ('amber', T('Acceptance tests', 'Testes de aceitação', 'Pruebas de aceptación'), T('automated, plus exploratory', 'automatizados e exploratórios', 'automatizadas y exploratorias')),
          ('green', T('Production', 'Produção', 'Producción'), T('canary or blue/green; feature flags', 'canário ou blue/green; feature flags', 'canario o blue/green; feature flags'))]
    for i, (col, n, d) in enumerate(st):
        x = 22 + i * 149
        b += box(x, 94, 130, 100, col, 12) + text(x + 65, 126, n[L], 12.5, 800, C[col][1] if col != 'slate' else INK, wrapn=16) + text(x + 65, 160, d[L], 10.2, 700, INK, wrapn=20)
        if i < 5:
            b += arrow(x + 130, 144, x + 149, 144)
    b += f"<path d='M{22 + 4 * 149 + 65},194 L{22 + 4 * 149 + 65},218 L{22 + 5 * 149 + 65},218 L{22 + 5 * 149 + 65},196' fill='none' stroke='{INK}' stroke-width='1.6' stroke-dasharray='5 4'/>"
    b += text(22 + 4.5 * 149 + 65, 234, T('approval step?', 'etapa de aprovação?', '¿paso de aprobación?')[L], 10.5, 800, INK)
    b += f"<path d='M{22 + 3 * 149 + 65},92 C{22 + 3 * 149 + 65},70 87,70 87,90' fill='none' stroke='{C['rose'][1]}' stroke-width='2' stroke-dasharray='6 4' marker-end='url(#ar)'/>" + text(310, 60, T('fast feedback: a failure stops the line and goes back to the developer in minutes', 'feedback rápido: uma falha para a linha e volta ao desenvolvedor em minutos', 'retroalimentación rápida: un fallo detiene la línea y vuelve al desarrollador en minutos')[L], 10.5, 800, C['rose'][1])
    rows = [('blue', 'CI', T('Continuous integration: everyone merges small changes into the main branch often; each merge is built and tested automatically.', 'Integração contínua: todos integram pequenas mudanças na branch principal com frequência; cada integração é compilada e testada automaticamente.', 'Integración continua: todos integran cambios pequeños en la rama principal a menudo; cada integración se compila y se prueba automáticamente.')),
            ('amber', 'CD', T('Continuous delivery: every change that passes the pipeline is ready to release; a person decides when to deploy to production.', 'Entrega contínua: toda mudança que passa pelo pipeline está pronta para liberar; uma pessoa decide quando implantar em produção.', 'Entrega continua: todo cambio que supera el pipeline está listo para publicarse; una persona decide cuándo desplegar en producción.')),
            ('green', 'CD', T('Continuous deployment: every change that passes the pipeline goes to production automatically, with no manual step.', 'Implantação contínua: toda mudança que passa pelo pipeline vai para produção automaticamente, sem etapa manual.', 'Despliegue continuo: todo cambio que supera el pipeline pasa a producción automáticamente, sin paso manual.'))]
    for i, (col, k, d) in enumerate(rows):
        y = 260 + i * 58
        b += f"<rect x='30' y='{y}' width='860' height='48' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(66, y + 30, k, 15, 800, C[col][1]) + text(110, y + 29, d[L], 11.5, 700, INK, anchor='start', wrapn=112)
    return svg(W, H, b, title)


def v7_ch12_dora(L):
    title = T('DevOps: the Three Ways and the four key metrics', 'DevOps: os Três Caminhos e as quatro métricas-chave', 'DevOps: las Tres Vías y las cuatro métricas clave')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    ways = [('blue', T('1 · Flow', '1 · Fluxo', '1 · Flujo'), T('fast flow from development to operations to the customer: small batches, limit WIP, automate', 'fluxo rápido do desenvolvimento à operação e ao cliente: lotes pequenos, limite de WIP, automação', 'flujo rápido de desarrollo a operaciones y al cliente: lotes pequeños, límite de WIP, automatización')),
            ('amber', T('2 · Feedback', '2 · Feedback', '2 · Retroalimentación'), T('fast feedback from right to left: monitoring, telemetry, stopping the line when something breaks', 'feedback rápido da direita para a esquerda: monitoramento, telemetria, parar a linha quando algo quebra', 'retroalimentación rápida de derecha a izquierda: monitorización, telemetría, detener la línea cuando algo falla')),
            ('violet', T('3 · Continual learning', '3 · Aprendizado contínuo', '3 · Aprendizaje continuo'), T('experimentation, blameless post-incident reviews, time to improve daily work', 'experimentação, revisões pós-incidente sem culpa, tempo para melhorar o trabalho diário', 'experimentación, revisiones posteriores a incidentes sin culpa, tiempo para mejorar el trabajo diario'))]
    for i, (col, n, d) in enumerate(ways):
        x = 30 + i * 296
        b += box(x, 52, 268, 110, col, 12) + text(x + 134, 80, n[L], 14, 800, C[col][1]) + text(x + 134, 106, d[L], 10.8, 700, INK, wrapn=40)
    b += text(W / 2, 196, T('The four key metrics (DORA)', 'As quatro métricas-chave (DORA)', 'Las cuatro métricas clave (DORA)')[L], 15, 800, INK)
    mets = [('green', T('Throughput', 'Vazão', 'Rendimiento'), [(T('Deployment frequency', 'Frequência de implantação', 'Frecuencia de despliegue'), T('how often you release to production', 'com que frequência você libera para produção', 'con qué frecuencia publica en producción')),
                                                                (T('Lead time for changes', 'Lead time de mudanças', 'Lead time de los cambios'), T('from commit to running in production', 'do commit até rodar em produção', 'del commit a estar en producción'))]),
            ('rose', T('Stability', 'Estabilidade', 'Estabilidad'), [(T('Change failure rate', 'Taxa de falha de mudanças', 'Tasa de fallo de los cambios'), T('% of deployments that cause a failure', '% de implantações que causam falha', '% de despliegues que causan un fallo')),
                                                            (T('Time to restore service', 'Tempo para restaurar o serviço', 'Tiempo para restaurar el servicio'), T('how fast you recover from a failure', 'com que rapidez você se recupera de uma falha', 'con qué rapidez se recupera de un fallo'))])]
    for i, (col, g, ms) in enumerate(mets):
        x = 30 + i * 444
        b += box(x, 212, 416, 168, col, 12) + text(x + 208, 238, g[L], 13.5, 800, C[col][1])
        for k, (m, d) in enumerate(ms):
            y = 258 + k * 58
            b += f"<rect x='{x + 16}' y='{y}' width='384' height='50' rx='8' fill='#ffffff' stroke='{C[col][1]}'/>" + text(x + 30, y + 21, m[L], 12.5, 800, INK, anchor='start') + text(x + 30, y + 40, d[L], 10.8, 700, MUTED, anchor='start')
    b += text(W / 2, 410, T('High performers improve speed and stability together: small, frequent changes are safer than big, rare ones.', 'Os melhores times melhoram velocidade e estabilidade juntas: mudanças pequenas e frequentes são mais seguras do que grandes e raras.', 'Los mejores equipos mejoran velocidad y estabilidad a la vez: los cambios pequeños y frecuentes son más seguros que los grandes y raros.')[L], 11.5, 800, INK, wrapn=120)
    return svg(W, H, b, title)


FIGS.update({'v7-ch12-board': v7_ch12_board, 'v7-ch12-cfd': v7_ch12_cfd, 'v7-ch12-vsm': v7_ch12_vsm, 'v7-ch12-pipeline': v7_ch12_pipeline, 'v7-ch12-dora': v7_ch12_dora})


# ---------------------------------------------------------------- Chapter 13: Product management and requirements
def v7_ch13_vision(L):
    title = T('From product vision to backlog', 'Da visão do produto ao backlog', 'De la visión del producto al backlog')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    lv = [('violet', T('Vision', 'Visão', 'Visión'), T('why the product exists; years', 'por que o produto existe; anos', 'por qué existe el producto; años'), T('"Medicines at home, safely, for every family in Piauí"', '"Remédio em casa, com segurança, para toda família do Piauí"', '"Medicamentos en casa, con seguridad, para todas las familias de Piauí"')),
          ('blue', T('Strategy', 'Estratégia', 'Estrategia'), T('how we will win; 1–2 years', 'como vamos vencer; 1–2 anos', 'cómo vamos a ganar; 1–2 años'), T('fast reorders for chronic patients; pharmacist trust', 'recompra rápida para pacientes crônicos; confiança no farmacêutico', 'recompra rápida para pacientes crónicos; confianza en el farmacéutico')),
          ('teal', T('Goals (OKRs)', 'Metas (OKRs)', 'Metas (OKR)'), T('measurable outcomes; quarter', 'resultados mensuráveis; trimestre', 'resultados medibles; trimestre'), T('O: chronic patients reorder online · KR: 40% of reorders in the app', 'O: crônicos recompram on-line · KR: 40% das recompras no app', 'O: crónicos recompran en línea · KR: 40% de recompras en la app')),
          ('amber', T('Roadmap', 'Roadmap', 'Hoja de ruta'), T('themes over time: now, next, later', 'temas no tempo: agora, depois, mais tarde', 'temas en el tiempo: ahora, después, más adelante'), T('now: repeat orders · next: prescriptions · later: delivery in 60 min', 'agora: recompra · depois: receitas · mais tarde: entrega em 60 min', 'ahora: recompra · después: recetas · más adelante: entrega en 60 min')),
          ('green', 'Product Backlog', T('ordered items; weeks', 'itens ordenados; semanas', 'elementos ordenados; semanas'), T('stories, experiments, fixes', 'histórias, experimentos, correções', 'historias, experimentos, correcciones'))]
    for i, (col, n, d, ex) in enumerate(lv):
        w = 260 + i * 60
        x = 300 - w / 2
        y = 54 + i * 68
        nm = n if isinstance(n, str) else n[L]
        b += f"<rect x='{x}' y='{y}' width='{w}' height='58' rx='8' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.6'/>"
        b += text(300, y + 24, nm, 13.5, 800, C[col][1]) + text(300, y + 44, d[L], 10.5, 700, INK)
        b += text(640, y + 34, ex[L], 10.8, 700, INK, anchor='start', wrapn=38)
        b += f"<line x1='{x + w + 6}' y1='{y + 29}' x2='632' y2='{y + 29}' stroke='{LINE}' stroke-dasharray='3 3'/>"
    b += text(W / 2, 410, T('Each level answers "why" for the level below it. Measure outcomes (behavior, value), not just outputs (features shipped).', 'Cada nível responde ao "por quê" do nível abaixo. Meça resultados (comportamento, valor), não só entregas (funcionalidades lançadas).', 'Cada nivel responde al "por qué" del nivel inferior. Mida resultados (comportamiento, valor), no solo entregables (funcionalidades publicadas).')[L], 11.5, 800, INK, wrapn=120)
    return svg(W, H, b, title)


def v7_ch13_discovery(L):
    title = T('Dual-track: discovery and delivery', 'Duas trilhas: descoberta e entrega', 'Doble vía: descubrimiento y entrega')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 54, 860, 140, 'violet', 14) + text(60, 80, T('Discovery: are we building the right thing?', 'Descoberta: estamos construindo a coisa certa?', 'Descubrimiento: ¿estamos construyendo lo correcto?')[L], 14, 800, C['violet'][1], anchor='start')
    disc = [T('problem interviews', 'entrevistas sobre o problema', 'entrevistas sobre el problema'), T('ideas and assumptions', 'ideias e hipóteses', 'ideas e hipótesis'), T('prototype or MVP', 'protótipo ou MVP', 'prototipo o MVP'), T('test with users / A/B', 'teste com usuários / A/B', 'prueba con usuarios / A/B'), T('validated idea', 'ideia validada', 'idea validada')]
    for i, d in enumerate(disc):
        x = 50 + i * 168
        b += f"<rect x='{x}' y='100' width='148' height='64' rx='10' fill='#ffffff' stroke='{C['violet'][1]}'/>" + text(x + 74, 136, d[L], 11.5, 700, INK, wrapn=20)
        if i < 4:
            b += arrow(x + 148, 132, x + 168, 132)
    b += f"<path d='M{50 + 4 * 168 + 74},166 C{50 + 4 * 168 + 74},205 195,196 195,232' fill='none' stroke='{C['violet'][1]}' stroke-width='2' marker-end='url(#ar)'/>"
    b += text(870, 226, T('only validated ideas enter the Product Backlog', 'só ideias validadas entram no Product Backlog', 'solo las ideas validadas entran en el Product Backlog')[L], 11, 800, C['violet'][1], anchor='end')
    b += box(30, 236, 860, 120, 'green', 14) + text(870, 262, T('Delivery: are we building the thing right?', 'Entrega: estamos construindo do jeito certo?', 'Entrega: ¿lo estamos construyendo bien?')[L], 14, 800, C['green'][1], anchor='end')
    dl = [T('Product Backlog', 'Product Backlog', 'Product Backlog'), T('Sprint', 'Sprint', 'Sprint'), T('Increment in production', 'Incremento em produção', 'Incremento en producción'), T('measure the outcome', 'medir o resultado', 'medir el resultado')]
    for i, d in enumerate(dl):
        x = 110 + i * 200
        b += f"<rect x='{x}' y='282' width='170' height='54' rx='10' fill='#ffffff' stroke='{C['green'][1]}'/>" + text(x + 85, 314, d[L], 11.5, 700, INK, wrapn=22)
        if i < 3:
            b += arrow(x + 170, 309, x + 200, 309)
    b += f"<path d='M{110 + 3 * 200 + 170},309 C890,309 900,120 892,120' fill='none' stroke='{MUTED}' stroke-width='2' stroke-dasharray='5 4' marker-end='url(#ar)'/>"
    b += text(W / 2, 384, T('Build → measure → learn: data from production feeds the next round of discovery.', 'Construir → medir → aprender: os dados da produção alimentam a próxima rodada de descoberta.', 'Construir → medir → aprender: los datos de producción alimentan la siguiente ronda de descubrimiento.')[L], 11.5, 800, INK)
    b += text(W / 2, 406, T('The same team does both, continuously; discovery usually runs a little ahead of delivery.', 'O mesmo time faz as duas coisas, continuamente; a descoberta costuma ir um pouco à frente da entrega.', 'El mismo equipo hace ambas cosas, de forma continua; el descubrimiento suele ir un poco por delante de la entrega.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch13_kano(L):
    title = T('The Kano model', 'O modelo Kano', 'El modelo Kano')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    cx, cy, R = 300, 230, 170
    b += f"<line x1='{cx - R}' y1='{cy}' x2='{cx + R}' y2='{cy}' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/><line x1='{cx}' y1='{cy + R}' x2='{cx}' y2='{cy - R}' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/>"
    b += text(cx + R, cy + 22, T('feature fully present', 'funcionalidade completa', 'funcionalidad completa')[L], 10.5, 700, MUTED, anchor='end') + text(cx - R, cy + 22, T('absent', 'ausente', 'ausente')[L], 10.5, 700, MUTED, anchor='start')
    b += text(cx + 8, cy - R + 4, T('satisfied', 'satisfeito', 'satisfecho')[L], 10.5, 700, MUTED, anchor='start') + text(cx + 8, cy + R, T('dissatisfied', 'insatisfeito', 'insatisfecho')[L], 10.5, 700, MUTED, anchor='start')
    b += f"<path d='M{cx - R + 10},{cy + R - 10} C{cx - 40},{cy + 20} {cx + 60},{cy + 12} {cx + R - 10},{cy + 6}' fill='none' stroke='{C['rose'][1]}' stroke-width='3'/>"
    b += f"<line x1='{cx - R + 10}' y1='{cy + R - 30}' x2='{cx + R - 10}' y2='{cy - R + 30}' stroke='{C['blue'][1]}' stroke-width='3'/>"
    b += f"<path d='M{cx - R + 10},{cy - 6} C{cx - 40},{cy - 12} {cx + 40},{cy - 20} {cx + R - 10},{cy - R + 10}' fill='none' stroke='{C['green'][1]}' stroke-width='3'/>"
    items = [('rose', T('Basic (must-be)', 'Básicas (obrigatórias)', 'Básicas (obligatorias)'), T('expected; their absence causes anger, their presence goes unnoticed', 'esperadas; a ausência irrita, a presença passa despercebida', 'esperadas; su ausencia enfada, su presencia pasa desapercibida'), T('e.g. correct medicine and price', 'ex.: remédio e preço corretos', 'p. ej. medicamento y precio correctos')),
             ('blue', T('Performance', 'Desempenho', 'Desempeño'), T('more is better, in proportion', 'quanto mais, melhor, proporcionalmente', 'cuanto más, mejor, en proporción'), T('e.g. faster delivery', 'ex.: entrega mais rápida', 'p. ej. entrega más rápida')),
             ('green', T('Delighters (attractive)', 'Encantadoras (atrativas)', 'Encantadoras (atractivas)'), T('unexpected; delight when present, not missed when absent', 'inesperadas; encantam quando existem, ninguém sente falta', 'inesperadas; encantan si están, nadie las echa de menos'), T('e.g. reminder when a prescription runs out', 'ex.: lembrete quando a receita vai acabar', 'p. ej. aviso cuando se acaba la receta'))]
    for i, (col, n, d, ex) in enumerate(items):
        y = 70 + i * 104
        b += f"<rect x='520' y='{y}' width='370' height='92' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(536, y + 24, n[L], 13, 800, C[col][1], anchor='start') + text(536, y + 46, d[L], 10.8, 700, INK, anchor='start', wrapn=54) + text(536, y + 80, ex[L], 10.5, 700, MUTED, anchor='start')
    b += text(W / 2, 424, T('Over time, delighters become performance features and then basic expectations.', 'Com o tempo, as encantadoras viram desempenho e depois expectativas básicas.', 'Con el tiempo, las encantadoras pasan a ser de desempeño y después expectativas básicas.')[L], 11.5, 800, INK)
    return svg(W, H, b, title)


def v7_ch13_reqtypes(L):
    title = T('Types of requirements and traceability', 'Tipos de requisitos e rastreabilidade', 'Tipos de requisitos y trazabilidad')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    rows = [('violet', T('Business', 'De negócio', 'De negocio'), T('the organization\'s goals: why', 'as metas da organização: por quê', 'las metas de la organización: por qué'), T('BR-1 online sales reach 15% of revenue in 12 months', 'BR-1 vendas on-line chegam a 15% da receita em 12 meses', 'BR-1 las ventas en línea llegan al 15% de los ingresos en 12 meses')),
            ('blue', T('Stakeholder', 'Das partes interessadas', 'De los interesados'), T('what each group needs', 'do que cada grupo precisa', 'qué necesita cada grupo'), T('SR-1 customers repeat a previous order in two taps', 'SR-1 clientes repetem um pedido anterior em dois toques', 'SR-1 los clientes repiten un pedido anterior en dos toques'))]
    for i, (col, n, d, ex) in enumerate(rows):
        y = 52 + i * 78
        b += f"<rect x='200' y='{y}' width='520' height='64' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.5'/>" + text(216, y + 24, n[L], 13, 800, C[col][1], anchor='start') + text(216, y + 46, d[L], 10.5, 700, INK, anchor='start') + text(704, y + 24, ex[L], 10.2, 700, INK, anchor='end', wrapn=40)
        b += arrow(460, y + 64, 460, y + 78)
    y = 208
    b += f"<rect x='200' y='{y}' width='520' height='146' rx='10' fill='#ffffff' stroke='{C['teal'][1]}' stroke-width='1.5'/>" + text(460, y + 22, T('Solution requirements', 'Requisitos da solução', 'Requisitos de la solución')[L], 13, 800, C['teal'][1])
    b += f"<rect x='214' y='{y + 34}' width='240' height='100' rx='8' fill='{C['teal'][0]}' stroke='{C['teal'][1]}'/>" + text(334, y + 56, T('Functional', 'Funcionais', 'Funcionales')[L], 12.5, 800, C['teal'][1]) + text(334, y + 76, T('what the system does', 'o que o sistema faz', 'qué hace el sistema')[L], 10.5, 700, INK) + text(334, y + 104, T('FR-1 list the last 10 orders', 'FR-1 listar os 10 últimos pedidos', 'FR-1 listar los 10 últimos pedidos')[L], 10.2, 700, INK, wrapn=34)
    b += f"<rect x='466' y='{y + 34}' width='240' height='100' rx='8' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(586, y + 56, T('Non-functional', 'Não funcionais', 'No funcionales')[L], 12.5, 800, C['amber'][1]) + text(586, y + 76, T('how well: quality attributes', 'quão bem: atributos de qualidade', 'qué tan bien: atributos de calidad')[L], 10.5, 700, INK) + text(586, y + 104, T('NFR-1 screens load in < 2 s on 4G', 'NFR-1 telas carregam em < 2 s no 4G', 'NFR-1 las pantallas cargan en < 2 s con 4G')[L], 10.2, 700, INK, wrapn=34)
    b += arrow(460, 354, 460, 370)
    b += f"<rect x='200' y='370' width='520' height='56' rx='10' fill='{C['rose'][0]}' stroke='{C['rose'][1]}' stroke-width='1.5'/>" + text(216, 392, T('Transition', 'De transição', 'De transición')[L], 13, 800, C['rose'][1], anchor='start') + text(216, 412, T('temporary: needed only to move to the new state', 'temporários: só para passar ao novo estado', 'temporales: solo para pasar al nuevo estado')[L], 10.5, 700, INK, anchor='start') + text(704, 404, T('TR-1 train store staff', 'TR-1 treinar a equipe das lojas', 'TR-1 formar al personal de tienda')[L], 10.2, 700, INK, anchor='end')
    b += f"<rect x='748' y='52' width='150' height='374' rx='12' fill='{C['slate'][0]}' stroke='{C['slate'][1]}'/>" + text(823, 80, T('Traceability', 'Rastreabilidade', 'Trazabilidad')[L], 13, 800, INK)
    tr = [T('backward: each requirement links to its source', 'para trás: cada requisito liga-se à sua origem', 'hacia atrás: cada requisito se vincula a su origen'), T('forward: to design, code and tests', 'para a frente: ao design, código e testes', 'hacia delante: al diseño, código y pruebas'), T('shows impact of changes', 'mostra o impacto das mudanças', 'muestra el impacto de los cambios'), T('finds gold plating: features with no requirement', 'encontra gold plating: funcionalidades sem requisito', 'detecta el gold plating: funcionalidades sin requisito')]
    for i, t in enumerate(tr):
        b += text(762, 116 + i * 74, '• ' + t[L], 10.8, 700, INK, anchor='start', wrapn=20)
    b += text(100, 240, T('why', 'por quê', 'por qué')[L], 12, 800, MUTED) + f"<line x1='100' y1='400' x2='100' y2='254' stroke='{MUTED}' stroke-width='2' marker-end='url(#ar)'/>" + text(100, 418, T('how', 'como', 'cómo')[L], 12, 800, MUTED)
    return svg(W, H, b, title)


def v7_ch13_elicit(L):
    title = T('Elicitation techniques', 'Técnicas de elicitação', 'Técnicas de educción')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    tech = [('blue', T('Interviews', 'Entrevistas', 'Entrevistas'), T('depth from one person; open questions', 'profundidade com uma pessoa; perguntas abertas', 'profundidad con una persona; preguntas abiertas')),
            ('violet', T('Workshops', 'Workshops', 'Talleres'), T('many stakeholders agree together; a facilitator', 'várias partes interessadas chegam a acordo; um facilitador', 'varios interesados acuerdan juntos; un facilitador')),
            ('teal', T('Observation', 'Observação', 'Observación'), T('watch real work; finds what people forget to say', 'ver o trabalho real; revela o que as pessoas esquecem de dizer', 'ver el trabajo real; revela lo que la gente olvida decir')),
            ('amber', T('Surveys', 'Questionários', 'Encuestas'), T('many people, quickly; closed questions', 'muitas pessoas, rápido; perguntas fechadas', 'muchas personas, rápido; preguntas cerradas')),
            ('green', T('Document analysis', 'Análise de documentos', 'Análisis de documentos'), T('regulations, manuals, current system', 'normas, manuais, sistema atual', 'normativas, manuales, sistema actual')),
            ('rose', T('Prototyping', 'Prototipagem', 'Prototipado'), T('users react to something they can see', 'usuários reagem a algo que podem ver', 'los usuarios reaccionan a algo que pueden ver')),
            ('slate', T('Focus groups', 'Grupos focais', 'Grupos focales'), T('opinions and attitudes of a target group', 'opiniões e atitudes de um grupo-alvo', 'opiniones y actitudes de un grupo objetivo')),
            ('blue', T('Brainstorming', 'Brainstorming', 'Lluvia de ideas'), T('many ideas fast, judged later', 'muitas ideias rápido, avaliadas depois', 'muchas ideas rápido, valoradas después')),
            ('violet', T('Interface analysis', 'Análise de interfaces', 'Análisis de interfaces'), T('what other systems send and receive', 'o que os outros sistemas enviam e recebem', 'qué envían y reciben otros sistemas'))]
    for i, (col, n, d) in enumerate(tech):
        x = 30 + (i % 3) * 292; y = 54 + (i // 3) * 104
        b += box(x, y, 276, 92, col, 12) + text(x + 138, y + 32, n[L], 13.5, 800, C[col][1] if col != 'slate' else INK) + text(x + 138, y + 58, d[L], 11, 700, INK, wrapn=40)
    b += text(W / 2, 384, T('Combine techniques: people describe what they think they do; observation shows what they actually do.', 'Combine técnicas: as pessoas descrevem o que acham que fazem; a observação mostra o que de fato fazem.', 'Combine técnicas: la gente describe lo que cree que hace; la observación muestra lo que hace de verdad.')[L], 11.5, 800, INK, wrapn=120)
    b += text(W / 2, 410, T('Then analyze, document, validate with stakeholders and manage changes.', 'Depois analise, documente, valide com as partes interessadas e gerencie as mudanças.', 'Después analice, documente, valide con los interesados y gestione los cambios.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v7-ch13-vision': v7_ch13_vision, 'v7-ch13-discovery': v7_ch13_discovery, 'v7-ch13-kano': v7_ch13_kano, 'v7-ch13-reqtypes': v7_ch13_reqtypes, 'v7-ch13-elicit': v7_ch13_elicit})


# ---------------------------------------------------------------- Chapter 14: Architecture fundamentals
def v7_ch14_qa(L):
    title = T('Quality attributes: scenarios and trade-offs', 'Atributos de qualidade: cenários e trade-offs', 'Atributos de calidad: escenarios y compromisos')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    parts = [('slate', T('Source', 'Origem', 'Origen'), T('20,000 tourists', '20.000 turistas', '20.000 turistas')),
             ('blue', T('Stimulus', 'Estímulo', 'Estímulo'), T('search for hotels on New Year\'s Eve', 'buscam hotéis no réveillon', 'buscan hoteles en Nochevieja')),
             ('violet', T('Artifact', 'Artefato', 'Artefacto'), T('search service', 'serviço de busca', 'servicio de búsqueda')),
             ('amber', T('Environment', 'Ambiente', 'Entorno'), T('peak season, normal operation', 'alta temporada, operação normal', 'temporada alta, funcionamiento normal')),
             ('teal', T('Response', 'Resposta', 'Respuesta'), T('results are returned', 'os resultados são devolvidos', 'se devuelven los resultados')),
             ('green', T('Measure', 'Medida', 'Medida'), T('95% in under 1.5 s', '95% em menos de 1,5 s', '95% en menos de 1,5 s'))]
    for i, (col, n, d) in enumerate(parts):
        x = 22 + i * 148
        b += box(x, 56, 134, 100, col, 12) + text(x + 67, 84, n[L], 13, 800, C[col][1] if col != 'slate' else INK) + text(x + 67, 112, d[L], 10.8, 700, INK, wrapn=18)
        if i < 5:
            b += arrow(x + 134, 106, x + 148, 106)
    b += text(W / 2, 182, T('A quality attribute scenario turns "it must be fast" into something you can design and test.', 'Um cenário de atributo de qualidade transforma "precisa ser rápido" em algo que se pode projetar e testar.', 'Un escenario de atributo de calidad convierte "debe ser rápido" en algo que se puede diseñar y probar.')[L], 11.5, 800, INK)
    qa = [T('Performance', 'Desempenho', 'Rendimiento'), T('Availability', 'Disponibilidade', 'Disponibilidad'), T('Scalability', 'Escalabilidade', 'Escalabilidad'), T('Security', 'Segurança', 'Seguridad'),
          T('Maintainability', 'Manutenibilidade', 'Mantenibilidad'), T('Usability', 'Usabilidade', 'Usabilidad'), T('Portability', 'Portabilidade', 'Portabilidad'), T('Interoperability', 'Interoperabilidade', 'Interoperabilidad'),
          T('Testability', 'Testabilidade', 'Capacidad de prueba'), T('Deployability', 'Implantabilidade', 'Desplegabilidad'), T('Observability', 'Observabilidade', 'Observabilidad'), T('Cost', 'Custo', 'Costo')]
    for i, q in enumerate(qa):
        x = 40 + (i % 6) * 142; y = 204 + (i // 6) * 44
        b += f"<rect x='{x}' y='{y}' width='130' height='34' rx='17' fill='{C['blue'][0]}' stroke='{C['blue'][1]}'/>" + text(x + 65, y + 22, q[L], 11, 800, C['blue'][1])
    tr = [(T('more security', 'mais segurança', 'más seguridad'), T('less usability, more latency', 'menos usabilidade, mais latência', 'menos usabilidad, más latencia')),
          (T('more availability (replicas)', 'mais disponibilidade (réplicas)', 'más disponibilidad (réplicas)'), T('more cost, harder consistency', 'mais custo, consistência mais difícil', 'más costo, coherencia más difícil')),
          (T('more scalability (microservices)', 'mais escalabilidade (microsserviços)', 'más escalabilidad (microservicios)'), T('more operational complexity', 'mais complexidade operacional', 'más complejidad operativa'))]
    b += text(W / 2, 322, T('Every architecture decision is a trade-off', 'Toda decisão de arquitetura é um trade-off', 'Toda decisión de arquitectura es un compromiso')[L], 13.5, 800, INK)
    for i, (a, c) in enumerate(tr):
        x = 30 + i * 296
        b += f"<rect x='{x}' y='338' width='280' height='70' rx='10' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(x + 140, 362, '↑ ' + a[L], 11.5, 800, C['green'][1]) + text(x + 140, 390, '↓ ' + c[L], 11.5, 800, C['rose'][1])
    return svg(W, H, b, title)


def v7_ch14_styles(L):
    title = T('Common architecture styles', 'Estilos de arquitetura comuns', 'Estilos de arquitectura habituales')[L]
    W, H = 920, 480; b = text(W / 2, 30, title, 19, 700)
    def cell(x, y, w, h, col, n, d):
        return box(x, y, w, h, col, 12) + text(x + w / 2, y + 22, n, 13, 800, C[col][1]) + text(x + w / 2, y + h - 54, d, 10.5, 700, INK, wrapn=40)
    b += cell(20, 50, 280, 200, 'blue', T('Layered monolith', 'Monolito em camadas', 'Monolito en capas')[L], T('one deployable unit; simple to start; scales and changes as a whole', 'uma única unidade implantável; simples de começar; escala e muda como um todo', 'una sola unidad desplegable; sencillo al empezar; escala y cambia como un todo')[L])
    for i, l in enumerate([T('presentation', 'apresentação', 'presentación'), T('business logic', 'lógica de negócio', 'lógica de negocio'), T('data access', 'acesso a dados', 'acceso a datos')]):
        b += f"<rect x='70' y='{82 + i * 32}' width='180' height='26' rx='4' fill='#ffffff' stroke='{C['blue'][1]}'/>" + text(160, 100 + i * 32, l[L], 10.5, 700, INK)
    b += cell(320, 50, 280, 200, 'teal', T('Modular monolith', 'Monolito modular', 'Monolito modular')[L], T('one deployment, but strong internal module boundaries; a good default', 'uma implantação, mas com fronteiras fortes entre módulos; um bom padrão', 'un despliegue, pero con límites fuertes entre módulos; una buena opción por defecto')[L])
    b += f"<rect x='350' y='80' width='220' height='94' rx='6' fill='#ffffff' stroke='{C['teal'][1]}'/>"
    for i, m in enumerate([T('search', 'busca', 'búsqueda'), T('booking', 'reservas', 'reservas'), T('payments', 'pagamentos', 'pagos'), T('accounts', 'contas', 'cuentas')]):
        x = 360 + (i % 2) * 106; y = 86 + (i // 2) * 42
        b += f"<rect x='{x}' y='{y}' width='96' height='36' rx='6' fill='{C['teal'][0]}' stroke='{C['teal'][1]}'/>" + text(x + 48, y + 23, m[L], 10.5, 800, C['teal'][1])
    b += cell(620, 50, 280, 200, 'violet', T('Microservices', 'Microsserviços', 'Microservicios')[L], T('small services deployed independently, each with its own data; flexible but complex to operate', 'serviços pequenos implantados de forma independente, cada um com seus dados; flexível, mas complexo de operar', 'servicios pequeños desplegados por separado, cada uno con sus datos; flexible pero complejo de operar')[L])
    for i in range(4):
        x = 650 + (i % 2) * 116; y = 82 + (i // 2) * 46
        b += f"<rect x='{x}' y='{y}' width='70' height='34' rx='6' fill='#ffffff' stroke='{C['violet'][1]}'/>" + f"<ellipse cx='{x + 88}' cy='{y + 17}' rx='12' ry='14' fill='{C['violet'][0]}' stroke='{C['violet'][1]}'/>"
        b += text(x + 35, y + 22, ['API', 'svc', 'svc', 'svc'][i], 10.5, 800, C['violet'][1])
    b += cell(20, 266, 430, 180, 'amber', T('Event-driven', 'Orientada a eventos', 'Orientada a eventos')[L], T('producers publish events; consumers react independently; loose coupling, eventual consistency', 'produtores publicam eventos; consumidores reagem de forma independente; baixo acoplamento, consistência eventual', 'los productores publican eventos; los consumidores reaccionan por separado; bajo acoplamiento, coherencia eventual')[L])
    b += f"<rect x='40' y='300' width='100' height='40' rx='6' fill='#ffffff' stroke='{C['amber'][1]}'/>" + text(90, 325, T('booking', 'reservas', 'reservas')[L], 10.5, 800, INK)
    b += f"<rect x='170' y='304' width='120' height='32' rx='16' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(230, 324, T('event broker', 'broker de eventos', 'bróker de eventos')[L], 10.5, 800, C['amber'][1]) + arrow(140, 320, 170, 320)
    for i, c in enumerate([T('e-mail', 'e-mail', 'correo'), T('loyalty', 'fidelidade', 'fidelización'), T('analytics', 'análises', 'analítica')]):
        b += arrow(290, 320, 320, 290 + i * 26) + f"<rect x='320' y='{278 + i * 26}' width='110' height='22' rx='5' fill='#ffffff' stroke='{C['amber'][1]}'/>" + text(375, 293 + i * 26, c[L], 10, 700, INK)
    b += cell(470, 266, 430, 180, 'green', T('Serverless', 'Serverless', 'Serverless')[L], T('functions run on demand; the provider manages servers and scaling; pay per use; watch cold starts and lock-in', 'funções rodam sob demanda; o provedor gerencia servidores e escala; paga-se pelo uso; atenção a cold starts e dependência', 'las funciones se ejecutan bajo demanda; el proveedor gestiona servidores y escala; pago por uso; cuidado con los arranques en frío y la dependencia')[L])
    b += f"<rect x='500' y='300' width='110' height='38' rx='6' fill='#ffffff' stroke='{C['green'][1]}'/>" + text(555, 324, T('photo upload', 'envio de foto', 'subida de foto')[L], 10.5, 700, INK) + arrow(610, 319, 650, 319)
    b += f"<path d='M650,300 L700,300 L715,319 L700,338 L650,338 Z' fill='{C['green'][0]}' stroke='{C['green'][1]}'/>" + text(680, 323, 'λ', 15, 800, C['green'][1]) + arrow(715, 319, 750, 319) + f"<rect x='750' y='300' width='120' height='38' rx='6' fill='#ffffff' stroke='{C['green'][1]}'/>" + text(810, 324, T('thumbnails', 'miniaturas', 'miniaturas')[L], 10.5, 700, INK)
    return svg(W, H, b, title)


def v7_ch14_c4(L):
    title = T('The C4 model: zooming into an architecture', 'O modelo C4: aproximando a arquitetura', 'El modelo C4: acercarse a una arquitectura')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    lv = [('slate', '1 · ' + T('System context', 'Contexto do sistema', 'Contexto del sistema')[L], T('the system as one box, its users and the other systems it talks to', 'o sistema como uma caixa, seus usuários e os outros sistemas com que conversa', 'el sistema como una caja, sus usuarios y los demás sistemas con los que habla')[L], T('for everyone', 'para todos', 'para todos')[L]),
          ('blue', '2 · ' + T('Containers', 'Contêineres', 'Contenedores')[L], T('the deployable parts: web app, mobile app, API, database, queue', 'as partes implantáveis: app web, app móvel, API, banco de dados, fila', 'las partes desplegables: app web, app móvil, API, base de datos, cola')[L], T('architects, developers, ops', 'arquitetos, desenvolvedores, operação', 'arquitectos, desarrolladores, operaciones')[L]),
          ('violet', '3 · ' + T('Components', 'Componentes', 'Componentes')[L], T('the main building blocks inside one container and their responsibilities', 'os principais blocos dentro de um contêiner e suas responsabilidades', 'los bloques principales dentro de un contenedor y sus responsabilidades')[L], T('developers', 'desenvolvedores', 'desarrolladores')[L]),
          ('green', '4 · ' + T('Code', 'Código', 'Código')[L], T('classes and functions; usually generated by tools, rarely drawn by hand', 'classes e funções; em geral geradas por ferramentas, raramente desenhadas à mão', 'clases y funciones; normalmente generadas por herramientas, rara vez dibujadas a mano')[L], T('developers', 'desenvolvedores', 'desarrolladores')[L])]
    for i, (col, n, d, aud) in enumerate(lv):
        x = 30 + i * 30; y = 56 + i * 30; w = 520 - i * 60; h = 330 - i * 60
        b += f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.8'/>" + text(x + 14, y + 22, n, 12.5, 800, C[col][1] if col != 'slate' else INK, anchor='start')
        b += text(600, 80 + i * 86, n, 13, 800, C[col][1] if col != 'slate' else INK, anchor='start') + text(600, 102 + i * 86, d, 10.8, 700, INK, anchor='start', wrapn=46) + text(600, 136 + i * 86, '👁 ' + aud, 10, 700, MUTED, anchor='start')
    b += f"<circle cx='300' cy='290' r='18' fill='#ffffff' stroke='{C['green'][1]}' stroke-width='2'/><line x1='313' y1='303' x2='332' y2='322' stroke='{C['green'][1]}' stroke-width='4'/>"
    b += text(W / 2, 420, T('Like a map app: zoom in only as far as your audience needs. Add a key to every diagram.', 'Como um app de mapas: aproxime só o quanto o público precisa. Ponha uma legenda em todo diagrama.', 'Como una app de mapas: acérquese solo lo que necesite su público. Ponga una leyenda en cada diagrama.')[L], 11.5, 800, INK)
    return svg(W, H, b, title)


def v7_ch14_coupling(L):
    title = T('Coupling and cohesion', 'Acoplamento e coesão', 'Acoplamiento y cohesión')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    def grp(x, n, col, pts):
        o = f"<rect x='{x}' y='70' width='180' height='220' rx='14' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.5'/>" + text(x + 90, 92, n, 12, 800, C[col][1])
        for (px, py, s) in pts:
            o += f"<rect x='{x + px - 22}' y='{py - 12}' width='44' height='24' rx='5' fill='#ffffff' stroke='{C[col][1]}'/>" + text(x + px, py + 4, s, 10, 800, INK)
        return o
    b += text(220, 58, T('Tightly coupled, low cohesion', 'Alto acoplamento, baixa coesão', 'Alto acoplamiento, baja cohesión')[L], 13.5, 800, C['rose'][1])
    A = [(50, 130, 'pay'), (130, 130, 'mail'), (50, 200, 'room'), (130, 200, 'user'), (90, 260, 'tour')]
    B = [(50, 130, 'tour'), (130, 130, 'pay'), (50, 200, 'user'), (130, 200, 'room'), (90, 260, 'mail')]
    b += grp(30, 'A', 'rose', A) + grp(230, 'B', 'rose', B)
    for (p1, p2) in [((30 + 130, 130), (230 + 50, 130)), ((30 + 50, 200), (230 + 130, 200)), ((30 + 130, 200), (230 + 50, 200)), ((30 + 90, 260), (230 + 50, 130)), ((30 + 50, 130), (230 + 130, 130)), ((30 + 130, 130), (230 + 90, 260))]:
        b += f"<line x1='{p1[0]}' y1='{p1[1]}' x2='{p2[0]}' y2='{p2[1]}' stroke='{C['rose'][1]}' stroke-width='1.6'/>"
    b += text(700, 58, T('Loosely coupled, high cohesion', 'Baixo acoplamento, alta coesão', 'Bajo acoplamiento, alta cohesión')[L], 13.5, 800, C['green'][1])
    b += grp(500, T('payments', 'pagamentos', 'pagos')[L], 'green', [(50, 130, 'pay'), (130, 130, 'pay'), (90, 200, 'pay')])
    b += grp(710, T('booking', 'reservas', 'reservas')[L], 'green', [(50, 130, 'room'), (130, 130, 'tour'), (90, 200, 'room')])
    b += f"<line x1='680' y1='180' x2='710' y2='180' stroke='{C['green'][1]}' stroke-width='2.4' marker-end='url(#ar)'/>" + text(695, 172, 'API', 10, 800, C['green'][1])
    notes = [T('Coupling: how much a module depends on others. Low coupling lets you change one part without breaking the rest.', 'Acoplamento: quanto um módulo depende dos outros. Baixo acoplamento permite mudar uma parte sem quebrar o resto.', 'Acoplamiento: cuánto depende un módulo de otros. Un bajo acoplamiento permite cambiar una parte sin romper el resto.'),
             T('Cohesion: how closely the parts of a module belong together. High cohesion: one clear responsibility.', 'Coesão: quanto as partes de um módulo pertencem juntas. Alta coesão: uma responsabilidade clara.', 'Cohesión: cuánto pertenecen juntas las partes de un módulo. Alta cohesión: una responsabilidad clara.'),
             T('Aim for high cohesion inside modules and few, well-defined interfaces between them. Avoid dependency cycles.', 'Busque alta coesão dentro dos módulos e poucas interfaces bem definidas entre eles. Evite ciclos de dependência.', 'Busque alta cohesión dentro de los módulos y pocas interfaces bien definidas entre ellos. Evite los ciclos de dependencia.')]
    for i, t in enumerate(notes):
        b += text(W / 2, 320 + i * 30, t[L], 11.5, 700 if i < 2 else 800, INK)
    return svg(W, H, b, title)


def v7_ch14_adr(L):
    title = T('Architecture decision records and technical debt', 'Registros de decisão de arquitetura e dívida técnica', 'Registros de decisiones de arquitectura y deuda técnica')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += f"<rect x='30' y='54' width='420' height='360' rx='8' fill='#ffffff' stroke='{INK}' stroke-width='1.5'/>" + f"<rect x='30' y='54' width='420' height='34' rx='8' fill='{C['slate'][0]}' stroke='{INK}' stroke-width='1.5'/>"
    b += text(46, 77, 'ADR-007 · ' + T('Keep a modular monolith; extract search', 'Manter monolito modular; extrair a busca', 'Mantener el monolito modular; extraer la búsqueda')[L], 12.5, 800, INK, anchor='start')
    rows = [(T('Status', 'Status', 'Estado'), T('Accepted · 2026-03-10', 'Aceito · 2026-03-10', 'Aceptado · 2026-03-10')),
            (T('Context', 'Contexto', 'Contexto'), T('Search is 80% of peak traffic; team of 9; little experience running distributed systems.', 'A busca é 80% do tráfego de pico; time de 9; pouca experiência com sistemas distribuídos.', 'La búsqueda es el 80% del tráfico punta; equipo de 9; poca experiencia con sistemas distribuidos.')),
            (T('Decision', 'Decisão', 'Decisión'), T('Split the monolith into modules; move only search to a separate, scalable service with a read replica.', 'Dividir o monolito em módulos; levar só a busca para um serviço separado e escalável, com réplica de leitura.', 'Dividir el monolito en módulos; llevar solo la búsqueda a un servicio separado y escalable, con réplica de lectura.')),
            (T('Alternatives', 'Alternativas', 'Alternativas'), T('full microservices (rejected: too complex now); bigger servers (rejected: does not solve peaks).', 'microsserviços completos (rejeitado: complexo demais agora); servidores maiores (rejeitado: não resolve os picos).', 'microservicios completos (rechazado: demasiado complejo ahora); servidores más grandes (rechazado: no resuelve los picos).')),
            (T('Consequences', 'Consequências', 'Consecuencias'), T('+ search scales alone; − two deployments; − search data is eventually consistent (seconds).', '+ a busca escala sozinha; − duas implantações; − dados da busca com consistência eventual (segundos).', '+ la búsqueda escala sola; − dos despliegues; − datos de búsqueda con coherencia eventual (segundos).'))]
    y = 112
    for k, v in rows:
        b += text(46, y, k[L], 11.5, 800, C['blue'][1], anchor='start') + text(150, y, v[L], 10.8, 700, INK, anchor='start', wrapn=44)
        y += 60 if len(v[L]) > 44 else 34
    b += text(675, 70, T('Technical debt quadrant (after Martin Fowler)', 'Quadrante da dívida técnica (segundo Martin Fowler)', 'Cuadrante de la deuda técnica (según Martin Fowler)')[L], 12.5, 800, INK)
    q = [('rose', T('Reckless + deliberate', 'Imprudente + deliberada', 'Imprudente + deliberada'), T('"No time for design."', '"Não dá tempo de projetar."', '"No hay tiempo para diseñar."')),
         ('amber', T('Prudent + deliberate', 'Prudente + deliberada', 'Prudente + deliberada'), T('"Ship now, fix it next quarter, and track it."', '"Lançar agora, corrigir no próximo trimestre e registrar."', '"Publicar ahora, corregir el próximo trimestre y registrarlo."')),
         ('rose', T('Reckless + inadvertent', 'Imprudente + inadvertida', 'Imprudente + inadvertida'), T('"What\'s a module boundary?"', '"O que é fronteira de módulo?"', '"¿Qué es un límite de módulo?"')),
         ('green', T('Prudent + inadvertent', 'Prudente + inadvertida', 'Prudente + inadvertida'), T('"Now we know how we should have done it."', '"Agora sabemos como deveríamos ter feito."', '"Ahora sabemos cómo deberíamos haberlo hecho."'))]
    for i, (col, n, d) in enumerate(q):
        x = 480 + (i % 2) * 200; y = 90 + (i // 2) * 134
        b += box(x, y, 190, 124, col, 10) + text(x + 95, y + 28, n[L], 11.5, 800, C[col][1], wrapn=24) + text(x + 95, y + 74, d[L], 11, 700, INK, wrapn=24)
    b += text(675, 380, T('Record debt in a register, with its cost ("interest") and a plan to repay it.', 'Registre a dívida, com o seu custo ("juros") e um plano para pagá-la.', 'Registre la deuda, con su costo ("intereses") y un plan para pagarla.')[L], 11, 700, MUTED, wrapn=56)
    return svg(W, H, b, title)


FIGS.update({'v7-ch14-qa': v7_ch14_qa, 'v7-ch14-styles': v7_ch14_styles, 'v7-ch14-c4': v7_ch14_c4, 'v7-ch14-coupling': v7_ch14_coupling, 'v7-ch14-adr': v7_ch14_adr})


# ---------------------------------------------------------------- Chapter 15: Enterprise architecture and TOGAF
def v7_ch15_domains(L):
    title = T('Architecture domains: from baseline to target', 'Domínios de arquitetura: da linha de base ao alvo', 'Dominios de arquitectura: de la línea base al objetivo')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    doms = [('violet', T('Business', 'Negócio', 'Negocio'), T('strategy, capabilities, processes, organization', 'estratégia, capacidades, processos, organização', 'estrategia, capacidades, procesos, organización')),
            ('blue', T('Data', 'Dados', 'Datos'), T('information, data entities, ownership, flows', 'informações, entidades de dados, responsáveis, fluxos', 'información, entidades de datos, responsables, flujos')),
            ('teal', T('Application', 'Aplicações', 'Aplicaciones'), T('applications, their functions and integrations', 'aplicações, suas funções e integrações', 'aplicaciones, sus funciones e integraciones')),
            ('amber', T('Technology', 'Tecnologia', 'Tecnología'), T('platforms, networks, cloud, infrastructure', 'plataformas, redes, nuvem, infraestrutura', 'plataformas, redes, nube, infraestructura'))]
    for i, (col, n, d) in enumerate(doms):
        y = 56 + i * 62
        b += f"<rect x='30' y='{y}' width='300' height='54' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.6'/>" + text(46, y + 22, n[L], 13.5, 800, C[col][1], anchor='start') + text(46, y + 42, d[L], 10.5, 700, INK, anchor='start')
    b += text(180, 318, T('Data + Application = information systems', 'Dados + Aplicações = sistemas de informação', 'Datos + Aplicaciones = sistemas de información')[L], 11, 800, MUTED)
    b += f"<rect x='370' y='56' width='150' height='240' rx='12' fill='{C['rose'][0]}' stroke='{C['rose'][1]}' stroke-width='1.6'/>" + text(445, 84, T('Baseline', 'Linha de base', 'Línea base')[L], 13.5, 800, C['rose'][1]) + text(445, 106, T('as is', 'como é', 'situación actual')[L], 11, 700, MUTED)
    for k, t in enumerate([T('140 applications', '140 aplicações', '140 aplicaciones'), T('2 claims systems', '2 sistemas de sinistros', '2 sistemas de siniestros'), T('3 CRMs', '3 CRMs', '3 CRM'), T('fax to providers', 'fax para prestadores', 'fax a prestadores')]):
        b += text(445, 140 + k * 36, t[L], 11, 700, INK)
    for k in range(2):
        x = 545 + k * 110
        b += f"<rect x='{x}' y='86' width='96' height='180' rx='10' fill='#ffffff' stroke='{C['slate'][1]}' stroke-dasharray='5 4'/>" + text(x + 48, 112, T('Transition', 'Transição', 'Transición')[L], 11, 800, INK) + text(x + 48, 130, f'{k + 1}', 14, 800, MUTED)
        b += text(x + 48, 176, [T('one claims system', 'um sistema de sinistros', 'un sistema de siniestros'), T('one CRM; provider API', 'um CRM; API de prestadores', 'un CRM; API de prestadores')][k][L], 10.5, 700, INK, wrapn=14)
    b += f"<rect x='770' y='56' width='130' height='240' rx='12' fill='{C['green'][0]}' stroke='{C['green'][1]}' stroke-width='1.6'/>" + text(835, 84, T('Target', 'Alvo', 'Objetivo')[L], 13.5, 800, C['green'][1]) + text(835, 106, T('to be', 'como será', 'situación futura')[L], 11, 700, MUTED)
    for k, t in enumerate([T('85 applications', '85 aplicações', '85 aplicaciones'), T('one member record', 'um cadastro único', 'un registro único'), T('shared identity', 'identidade única', 'identidad única'), T('digital providers', 'prestadores digitais', 'prestadores digitales')]):
        b += text(835, 140 + k * 36, t[L], 11, 700, INK, wrapn=16)
    for x1, x2 in ((520, 545), (641, 655), (751, 770)):
        b += arrow(x1, 176, x2, 176)
    b += text(635, 318, T('gap analysis → roadmap of work packages and transition architectures', 'análise de lacunas → roadmap de pacotes de trabalho e arquiteturas de transição', 'análisis de brechas → hoja de ruta de paquetes de trabajo y arquitecturas de transición')[L], 11, 800, INK, wrapn=60)
    b += box(30, 350, 870, 70, 'slate', 12) + text(W / 2, 378, T('Enterprise architecture links strategy to change: it shows where we are, where we want to be,', 'A arquitetura corporativa liga a estratégia à mudança: mostra onde estamos, aonde queremos chegar', 'La arquitectura empresarial une la estrategia con el cambio: muestra dónde estamos, adónde queremos llegar')[L], 11.5, 800, INK) + text(W / 2, 400, T('and a realistic path between them, in steps that each deliver value.', 'e um caminho realista entre os dois, em etapas que entregam valor.', 'y un camino realista entre ambos, en pasos que aportan valor.')[L], 11.5, 800, INK)
    return svg(W, H, b, title)


def v7_ch15_adm(L):
    import math
    title = T('The TOGAF Architecture Development Method (ADM)', 'O Método de Desenvolvimento de Arquitetura (ADM) do TOGAF', 'El Método de Desarrollo de Arquitectura (ADM) de TOGAF')[L]
    W, H = 920, 540; b = text(W / 2, 30, title, 19, 700)
    cx, cy, R = 330, 270, 165
    b += f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='none' stroke='{LINE}' stroke-width='10'/>"
    ph = [('A', T('Architecture Vision', 'Visão da Arquitetura', 'Visión de la Arquitectura'), 'violet'), ('B', T('Business Architecture', 'Arquitetura de Negócio', 'Arquitectura de Negocio'), 'violet'),
          ('C', T('Information Systems Architectures', 'Arquiteturas de Sistemas de Informação', 'Arquitecturas de Sistemas de Información'), 'blue'), ('D', T('Technology Architecture', 'Arquitetura de Tecnologia', 'Arquitectura de Tecnología'), 'blue'),
          ('E', T('Opportunities and Solutions', 'Oportunidades e Soluções', 'Oportunidades y Soluciones'), 'teal'), ('F', T('Migration Planning', 'Planejamento da Migração', 'Planificación de la Migración'), 'teal'),
          ('G', T('Implementation Governance', 'Governança da Implementação', 'Gobierno de la Implementación'), 'amber'), ('H', T('Architecture Change Management', 'Gestão de Mudanças da Arquitetura', 'Gestión de Cambios de la Arquitectura'), 'amber')]
    for i, (k, n, col) in enumerate(ph):
        ang = -math.pi / 2 + (i + 0.5) * 2 * math.pi / 8
        x, y = cx + R * math.cos(ang), cy + R * math.sin(ang)
        b += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='36' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='2'/>" + text(x, y + 8, k, 22, 800, C[col][1])
        lx = cx + (R + 54) * math.cos(ang); ly = cy + (R + 54) * math.sin(ang)
        anc = 'start' if math.cos(ang) > 0.2 else ('end' if math.cos(ang) < -0.2 else 'middle')
        b += text(lx, ly + 4, n[L], 10.5, 800, INK, anchor=anc, wrapn=18)
    b += f"<circle cx='{cx}' cy='{cy}' r='62' fill='{C['rose'][0]}' stroke='{C['rose'][1]}' stroke-width='2'/>" + text(cx, cy - 4, T('Requirements', 'Gestão de', 'Gestión de')[L], 11.5, 800, C['rose'][1]) + text(cx, cy + 12, T('Management', 'Requisitos', 'Requisitos')[L], 11.5, 800, C['rose'][1])
    b += f"<rect x='{cx - 70}' y='52' width='140' height='34' rx='17' fill='{C['slate'][0]}' stroke='{C['slate'][1]}'/>" + text(cx, 74, T('Preliminary', 'Preliminar', 'Preliminar')[L], 12, 800, INK)
    b += f"<line x1='{cx}' y1='86' x2='{cx}' y2='{cy - R - 4}' stroke='{INK}' stroke-width='2' marker-end='url(#ar)'/>"
    notes = [('slate', T('Preliminary', 'Preliminar', 'Preliminar'), T('prepare the organization: principles, framework, governance', 'preparar a organização: princípios, framework, governança', 'preparar la organización: principios, marco, gobierno')),
             ('violet', 'A–B', T('scope, stakeholders, vision; business baseline and target', 'escopo, partes interessadas, visão; negócio atual e alvo', 'alcance, interesados, visión; negocio actual y objetivo')),
             ('blue', 'C–D', T('data, application and technology baseline, target and gaps', 'dados, aplicações e tecnologia: atual, alvo e lacunas', 'datos, aplicaciones y tecnología: actual, objetivo y brechas')),
             ('teal', 'E–F', T('group work into projects; roadmap and transition architectures', 'agrupar o trabalho em projetos; roadmap e arquiteturas de transição', 'agrupar el trabajo en proyectos; hoja de ruta y arquitecturas de transición')),
             ('amber', 'G–H', T('make sure projects follow the architecture; manage changes', 'garantir que os projetos sigam a arquitetura; gerenciar mudanças', 'asegurar que los proyectos siguen la arquitectura; gestionar cambios')),
             ('rose', T('Center', 'Centro', 'Centro'), T('requirements are managed throughout every phase', 'os requisitos são gerenciados em todas as fases', 'los requisitos se gestionan en todas las fases'))]
    for i, (col, k, d) in enumerate(notes):
        y = 72 + i * 70
        kk = k if isinstance(k, str) else k[L]
        b += f"<rect x='640' y='{y}' width='260' height='62' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(654, y + 22, kk, 12, 800, C[col][1] if col != 'slate' else INK, anchor='start') + text(654, y + 42, d[L], 10.2, 700, INK, anchor='start', wrapn=44)
    b += text(W / 2, 528, T('The ADM is iterative and is adapted to each organization; phases can be revisited and run at different levels.', 'O ADM é iterativo e adaptado a cada organização; as fases podem ser revisitadas e executadas em níveis diferentes.', 'El ADM es iterativo y se adapta a cada organización; las fases pueden repetirse y aplicarse a distintos niveles.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch15_capmap(L):
    title = T('A business capability map (heat map)', 'Um mapa de capacidades de negócio (mapa de calor)', 'Un mapa de capacidades de negocio (mapa de calor)')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    groups = [(T('Customer', 'Cliente', 'Cliente'), [(T('Sales', 'Vendas', 'Ventas'), 3, 2), (T('Member registration', 'Cadastro de beneficiários', 'Registro de socios'), 3, 2), (T('Member service', 'Atendimento', 'Atención al socio'), 4, 1)]),
              (T('Care', 'Assistência', 'Asistencia'), [(T('Claims processing', 'Processamento de sinistros', 'Tramitación de siniestros'), 2, 3), (T('Provider network', 'Rede de prestadores', 'Red de prestadores'), 2, 2), (T('Authorizations', 'Autorizações', 'Autorizaciones'), 3, 1)]),
              (T('Management', 'Gestão', 'Gestión'), [(T('Analytics', 'Análises', 'Analítica'), 1, 1), (T('Finance', 'Finanças', 'Finanzas'), 4, 1), (T('Regulatory reporting', 'Relatórios regulatórios', 'Informes regulatorios'), 3, 1)]),
              (T('Support', 'Apoio', 'Soporte'), [(T('HR', 'RH', 'RR. HH.'), 4, 1), (T('Internal communication', 'Comunicação interna', 'Comunicación interna'), 3, 1), (T('IT operations', 'Operações de TI', 'Operaciones de TI'), 3, 1)])]
    heat = {1: 'rose', 2: 'amber', 3: 'teal', 4: 'green', 5: 'green'}
    for gi, (g, caps) in enumerate(groups):
        x = 30 + gi * 220
        b += f"<rect x='{x}' y='52' width='208' height='300' rx='12' fill='{C['slate'][0]}' stroke='{C['slate'][1]}'/>" + text(x + 104, 76, g[L], 13.5, 800, INK)
        for ci, (c, mat, apps) in enumerate(caps):
            y = 92 + ci * 84
            col = heat[mat]
            b += f"<rect x='{x + 12}' y='{y}' width='184' height='72' rx='8' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.6'/>" + text(x + 104, y + 26, c[L], 11.5, 800, INK, wrapn=24)
            b += text(x + 22, y + 62, T(f'maturity {mat}', f'maturidade {mat}', f'madurez {mat}')[L], 10, 700, C[col][1], anchor='start') + text(x + 186, y + 62, T(f'{apps} app' + ('s' if apps > 1 else ''), f'{apps} app' + ('s' if apps > 1 else ''), f'{apps} app' + ('s' if apps > 1 else ''))[L], 10, 800, C['rose'][1] if apps > 1 else MUTED, anchor='end')
    leg = [('rose', T('low maturity', 'maturidade baixa', 'madurez baja')), ('amber', T('developing', 'em desenvolvimento', 'en desarrollo')), ('teal', T('adequate', 'adequada', 'adecuada')), ('green', T('strong', 'forte', 'fuerte'))]
    for i, (col, n) in enumerate(leg):
        b += f"<rect x='{60 + i * 170}' y='370' width='18' height='18' rx='3' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(84 + i * 170, 384, n[L], 11, 700, INK, anchor='start')
    b += text(W / 2, 418, T('Capabilities describe WHAT the business does, independent of who does it or which system supports it. Red with several apps = consolidate and improve.', 'As capacidades descrevem O QUE o negócio faz, independentemente de quem faz ou de que sistema apoia. Vermelho com vários apps = consolidar e melhorar.', 'Las capacidades describen QUÉ hace el negocio, con independencia de quién lo hace o qué sistema lo apoya. Rojo con varias apps = consolidar y mejorar.')[L], 11, 700, MUTED, wrapn=130)
    return svg(W, H, b, title)


def v7_ch15_time(L):
    title = T('Application portfolio rationalization: the TIME model', 'Racionalização do portfólio de aplicações: o modelo TIME', 'Racionalización del portafolio de aplicaciones: el modelo TIME')[L]
    W, H = 920, 460; b = text(W / 2, 30, title, 19, 700)
    x0, y0, s = 90, 60, 320
    quads = [(0, 0, 'amber', 'MIGRATE', T('high value, poor quality: move to a better platform', 'alto valor, baixa qualidade: migrar para uma plataforma melhor', 'alto valor, baja calidad: migrar a una plataforma mejor')),
             (1, 0, 'green', 'INVEST', T('high value, good quality: keep improving', 'alto valor, boa qualidade: continuar melhorando', 'alto valor, buena calidad: seguir mejorando')),
             (0, 1, 'rose', 'ELIMINATE', T('low value, poor quality: retire', 'baixo valor, baixa qualidade: aposentar', 'bajo valor, baja calidad: retirar')),
             (1, 1, 'blue', 'TOLERATE', T('low value, good quality: keep, minimal spending', 'baixo valor, boa qualidade: manter com gasto mínimo', 'bajo valor, buena calidad: mantener con gasto mínimo'))]
    for qx, qy, col, n, d in quads:
        x = x0 + qx * s / 2; y = y0 + qy * s / 2
        b += f"<rect x='{x}' y='{y}' width='{s / 2}' height='{s / 2}' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.5'/>" + text(x + 8, y + 20, n, 13, 800, C[col][1], anchor='start')
    b += f"<line x1='{x0}' y1='{y0 + s}' x2='{x0 + s + 10}' y2='{y0 + s}' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/><line x1='{x0}' y1='{y0 + s}' x2='{x0}' y2='{y0 - 10}' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/>"
    b += text(x0 + s / 2, y0 + s + 24, T('technical quality →', 'qualidade técnica →', 'calidad técnica →')[L], 11.5, 800, INK) + f"<text x='{x0 - 22}' y='{y0 + s / 2}' {FONT} font-size='11.5' font-weight='800' fill='{INK}' text-anchor='middle' transform='rotate(-90 {x0 - 22} {y0 + s / 2})'>{T('business value →', 'valor de negócio →', 'valor de negocio →')[L]}</text>"
    apps = [('Claims Pro', 5, 4), ('ClaimNet', 4, 2), ('Member Portal', 4.4, 3.8), ('CadSoc', 3.3, 1), ('Old Intranet', 2, 2), ('BI v1', 2, 4), ('Payroll', 4, 5), ('Fax', 1, 1), ('CRM Vendas', 3.3, 2)]
    for n, v, q in apps:
        px = x0 + (q - 0.5) / 5 * s; py = y0 + s - (v - 0.5) / 5 * s
        b += f"<circle cx='{px:.1f}' cy='{py:.1f}' r='5' fill='{INK}'/>" + (text(px - 8, py + 4, n, 9.5, 700, INK, anchor='end') if q >= 4.8 else text(px + 8, py + 4, n, 9.5, 700, INK, anchor='start'))
    desc = {n: d for _, _, _, n, d in quads}
    rows = [('green', 'INVEST', 'R$ 1.870k'), ('blue', 'TOLERATE', 'R$ 150k'), ('amber', 'MIGRATE', 'R$ 870k'), ('rose', 'ELIMINATE', 'R$ 180k')]
    b += text(690, 70, T('Annual cost by category', 'Custo anual por categoria', 'Costo anual por categoría')[L], 13, 800, INK)
    for i, (col, n, v) in enumerate(rows):
        y = 82 + i * 58
        b += f"<rect x='480' y='{y}' width='420' height='50' rx='8' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(494, y + 21, n, 12, 800, C[col][1], anchor='start') + text(886, y + 21, v if L != 'en' else v.replace('.', ','), 12, 800, INK, anchor='end') + text(494, y + 40, desc[n][L], 10, 700, INK, anchor='start')
    b += text(690, 330, T('Duplicates found: claims (3 apps), member registration, provider network and sales (2 each).', 'Duplicações: sinistros (3 apps), cadastro, rede de prestadores e vendas (2 cada).', 'Duplicaciones: siniestros (3 apps), registro de socios, red de prestadores y ventas (2 cada una).')[L], 11, 700, INK, wrapn=48)
    b += text(W / 2, 440, T('Scores come from business owners (value) and IT (quality). The model guides decisions; it does not replace them.', 'As notas vêm dos donos do negócio (valor) e da TI (qualidade). O modelo orienta as decisões, não as substitui.', 'Las puntuaciones las dan los responsables de negocio (valor) y TI (calidad). El modelo orienta las decisiones, no las sustituye.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch15_governance(L):
    title = T('Architecture governance in practice', 'Governança de arquitetura na prática', 'Gobierno de la arquitectura en la práctica')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(330, 52, 260, 80, 'violet', 14) + text(460, 82, T('Architecture board', 'Comitê de arquitetura', 'Comité de arquitectura')[L], 14, 800, C['violet'][1]) + text(460, 106, T('business and IT leaders; decides and arbitrates', 'líderes de negócio e de TI; decide e arbitra', 'líderes de negocio y TI; decide y arbitra')[L], 10.5, 700, INK)
    items = [('blue', T('Principles and standards', 'Princípios e padrões', 'Principios y estándares'), T('e.g. "reuse before buy before build"; one identity service', 'ex.: "reusar antes de comprar antes de construir"; um serviço de identidade', 'p. ej. "reutilizar antes que comprar antes que construir"; un servicio de identidad')),
             ('teal', T('Compliance reviews', 'Revisões de conformidade', 'Revisiones de cumplimiento'), T('projects are checked at key points against the target architecture', 'os projetos são verificados em pontos-chave em relação à arquitetura alvo', 'los proyectos se revisan en momentos clave frente a la arquitectura objetivo')),
             ('amber', T('Dispensations', 'Dispensas', 'Dispensas'), T('approved, time-limited exceptions, with a plan to comply later', 'exceções aprovadas e com prazo, com plano para se adequar depois', 'excepciones aprobadas y con plazo, con un plan para cumplir más adelante')),
             ('green', T('Architecture contracts', 'Contratos de arquitetura', 'Contratos de arquitectura'), T('agreements between architects and delivery teams on what will be built', 'acordos entre arquitetos e times de entrega sobre o que será construído', 'acuerdos entre arquitectos y equipos de entrega sobre lo que se construirá'))]
    for i, (col, n, d) in enumerate(items):
        x = 30 + i * 220
        b += box(x, 168, 204, 120, col, 12) + text(x + 102, 196, n[L], 12.5, 800, C[col][1], wrapn=22) + text(x + 102, 236, d[L], 10.5, 700, INK, wrapn=28)
        b += f"<line x1='460' y1='132' x2='{x + 102}' y2='166' stroke='{LINE}' stroke-width='1.6'/>"
    b += f"<rect x='30' y='310' width='860' height='96' rx='12' fill='{C['slate'][0]}' stroke='{C['slate'][1]}'/>" + text(W / 2, 334, T('Architecture repository', 'Repositório de arquitetura', 'Repositorio de arquitectura')[L], 13.5, 800, INK)
    rep = [T('baseline and target models', 'modelos atuais e alvo', 'modelos actuales y objetivo'), T('principles and standards', 'princípios e padrões', 'principios y estándares'), T('reference models and building blocks', 'modelos de referência e blocos de construção', 'modelos de referencia y bloques de construcción'), T('decisions, reviews and dispensations', 'decisões, revisões e dispensas', 'decisiones, revisiones y dispensas')]
    for i, r in enumerate(rep):
        b += f"<rect x='{48 + i * 212}' y='348' width='200' height='42' rx='8' fill='#ffffff' stroke='{C['slate'][1]}'/>" + text(148 + i * 212, 374, r[L], 10.5, 700, INK, wrapn=26)
    return svg(W, H, b, title)


FIGS.update({'v7-ch15-domains': v7_ch15_domains, 'v7-ch15-adm': v7_ch15_adm, 'v7-ch15-capmap': v7_ch15_capmap, 'v7-ch15-time': v7_ch15_time, 'v7-ch15-governance': v7_ch15_governance})


# ---------------------------------------------------------------- Chapter 16: Solution and cloud architecture
def v7_ch16_process(L):
    title = T('The solution architecture process', 'O processo de arquitetura de soluções', 'El proceso de arquitectura de soluciones')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    st = [('slate', T('Understand', 'Entender', 'Entender'), T('business goal, requirements, quality scenarios, constraints', 'meta de negócio, requisitos, cenários de qualidade, restrições', 'meta de negocio, requisitos, escenarios de calidad, restricciones')),
          ('blue', T('Options', 'Opções', 'Opciones'), T('reuse, buy, SaaS or build; 2–3 realistic alternatives', 'reusar, comprar, SaaS ou construir; 2–3 alternativas realistas', 'reutilizar, comprar, SaaS o construir; 2–3 alternativas realistas')),
          ('violet', T('Evaluate', 'Avaliar', 'Evaluar'), T('against qualities, cost, risk, time and skills', 'por qualidades, custo, risco, prazo e habilidades', 'según calidades, costo, riesgo, plazo y habilidades')),
          ('teal', T('Design', 'Projetar', 'Diseñar'), T('solution architecture document, diagrams, ADRs', 'documento de arquitetura da solução, diagramas, ADRs', 'documento de arquitectura de la solución, diagramas, ADR')),
          ('amber', T('Review', 'Revisar', 'Revisar'), T('security, operations, architecture board', 'segurança, operação, comitê de arquitetura', 'seguridad, operaciones, comité de arquitectura')),
          ('green', T('Guide delivery', 'Guiar a entrega', 'Guiar la entrega'), T('support the teams, handle changes, hand over to operations', 'apoiar os times, tratar mudanças, entregar à operação', 'apoyar a los equipos, gestionar cambios, traspasar a operaciones'))]
    for i, (col, n, d) in enumerate(st):
        x = 22 + i * 148
        b += box(x, 56, 134, 128, col, 12) + text(x + 67, 84, n[L], 13, 800, C[col][1] if col != 'slate' else INK) + text(x + 67, 114, d[L], 10.5, 700, INK, wrapn=18)
        if i < 5:
            b += arrow(x + 134, 120, x + 148, 120)
    b += text(W / 2, 214, T('What a solution architecture document (SAD) usually contains', 'O que um documento de arquitetura da solução (SAD) costuma conter', 'Qué suele contener un documento de arquitectura de la solución (SAD)')[L], 14, 800, INK)
    sad = [T('context and scope', 'contexto e escopo', 'contexto y alcance'), T('requirements and quality scenarios', 'requisitos e cenários de qualidade', 'requisitos y escenarios de calidad'), T('options considered and decision', 'opções consideradas e decisão', 'opciones consideradas y decisión'), T('context and container diagrams', 'diagramas de contexto e contêineres', 'diagramas de contexto y contenedores'),
           T('data, integration and security', 'dados, integração e segurança', 'datos, integración y seguridad'), T('deployment, HA and DR', 'implantação, alta disponibilidade e DR', 'despliegue, alta disponibilidad y DR'), T('cost estimate', 'estimativa de custo', 'estimación de costos'), T('risks, assumptions, open issues', 'riscos, premissas, pendências', 'riesgos, supuestos, temas abiertos')]
    for i, s in enumerate(sad):
        x = 40 + (i % 4) * 214; y = 232 + (i // 4) * 58
        b += f"<rect x='{x}' y='{y}' width='202' height='48' rx='8' fill='#ffffff' stroke='{C['teal'][1]}'/>" + text(x + 101, y + 29, s[L], 11, 700, INK, wrapn=28)
    b += text(W / 2, 384, T('Keep it short and current: a SAD that is read and updated beats a long one nobody opens.', 'Mantenha-o curto e atualizado: um SAD lido e atualizado vale mais que um longo que ninguém abre.', 'Manténgalo breve y al día: un SAD que se lee y se actualiza vale más que uno largo que nadie abre.')[L], 11.5, 800, INK)
    b += text(W / 2, 408, T('Build vs buy: build only what differentiates the business; buy or subscribe for commodity needs.', 'Construir ou comprar: construa só o que diferencia o negócio; compre ou assine o que é comum.', 'Construir o comprar: construya solo lo que diferencia al negocio; compre o suscríbase a lo que es común.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch16_pillars(L):
    title = T('Well-architected design: six pillars', 'Design bem arquitetado: seis pilares', 'Diseño bien arquitecturado: seis pilares')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    p = [('slate', T('Operational excellence', 'Excelência operacional', 'Excelencia operativa'), T('automate operations, monitor, learn from failures, small reversible changes', 'automatizar a operação, monitorar, aprender com falhas, mudanças pequenas e reversíveis', 'automatizar operaciones, monitorizar, aprender de los fallos, cambios pequeños y reversibles')),
         ('rose', T('Security', 'Segurança', 'Seguridad'), T('identity first, least privilege, encryption, traceability, defense in depth', 'identidade primeiro, menor privilégio, criptografia, rastreabilidade, defesa em profundidade', 'identidad primero, mínimo privilegio, cifrado, trazabilidad, defensa en profundidad')),
         ('blue', T('Reliability', 'Confiabilidade', 'Fiabilidad'), T('redundancy across zones, automatic recovery, tested backups and DR', 'redundância entre zonas, recuperação automática, backups e DR testados', 'redundancia entre zonas, recuperación automática, copias y DR probadas')),
         ('violet', T('Performance efficiency', 'Eficiência de desempenho', 'Eficiencia del rendimiento'), T('right resource types, scale horizontally, caching, measure and adjust', 'tipos certos de recurso, escalar horizontalmente, cache, medir e ajustar', 'tipos de recurso adecuados, escalar horizontalmente, caché, medir y ajustar')),
         ('green', T('Cost optimization', 'Otimização de custos', 'Optimización de costos'), T('pay for what you use, right-size, commit for steady load, tag and review', 'pagar pelo que usa, dimensionar certo, compromisso para carga estável, etiquetar e revisar', 'pagar por lo que se usa, dimensionar bien, compromiso para carga estable, etiquetar y revisar')),
         ('teal', T('Sustainability', 'Sustentabilidade', 'Sostenibilidad'), T('use only what you need, efficient regions and services, less idle capacity', 'usar só o necessário, regiões e serviços eficientes, menos capacidade ociosa', 'usar solo lo necesario, regiones y servicios eficientes, menos capacidad ociosa'))]
    for i, (col, n, d) in enumerate(p):
        x = 30 + (i % 3) * 292; y = 56 + (i // 3) * 140
        b += box(x, y, 276, 124, col, 12) + text(x + 138, y + 30, n[L], 13.5, 800, C[col][1] if col != 'slate' else INK) + text(x + 138, y + 66, d[L], 11, 700, INK, wrapn=38)
    b += text(W / 2, 358, T('The major cloud providers publish well-architected frameworks with these pillars and review questions.', 'Os grandes provedores de nuvem publicam frameworks "bem arquitetados" com estes pilares e perguntas de revisão.', 'Los grandes proveedores de nube publican marcos de "buena arquitectura" con estos pilares y preguntas de revisión.')[L], 11.5, 800, INK)
    b += text(W / 2, 384, T('Pillars trade off against each other: for example, more reliability usually costs more.', 'Os pilares têm trade-offs entre si: por exemplo, mais confiabilidade em geral custa mais.', 'Los pilares implican compromisos entre sí: por ejemplo, más fiabilidad suele costar más.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch16_dr(L):
    title = T('Disaster recovery: RPO, RTO and strategies', 'Recuperação de desastres: RPO, RTO e estratégias', 'Recuperación ante desastres: RPO, RTO y estrategias')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    y = 110
    b += f"<line x1='60' y1='{y}' x2='860' y2='{y}' stroke='{INK}' stroke-width='2.4' marker-end='url(#ar)'/>"
    b += f"<circle cx='200' cy='{y}' r='7' fill='{C['blue'][1]}'/>" + text(200, y - 18, T('last good backup', 'último backup bom', 'última copia buena')[L], 11, 800, C['blue'][1])
    b += f"<path d='M440,{y - 30} L452,{y - 6} L444,{y - 6} L456,{y + 22} L436,{y - 2} L446,{y - 2} Z' fill='{C['rose'][1]}'/>" + text(446, y - 38, T('disaster', 'desastre', 'desastre')[L], 12, 800, C['rose'][1])
    b += f"<circle cx='700' cy='{y}' r='7' fill='{C['green'][1]}'/>" + text(700, y - 18, T('service restored', 'serviço restaurado', 'servicio restaurado')[L], 11, 800, C['green'][1])
    b += f"<rect x='200' y='{y + 16}' width='246' height='30' rx='6' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(323, y + 36, T('RPO: data you can afford to lose', 'RPO: dados que se pode perder', 'RPO: datos que se pueden perder')[L], 11, 800, C['amber'][1])
    b += f"<rect x='446' y='{y + 16}' width='254' height='30' rx='6' fill='{C['violet'][0]}' stroke='{C['violet'][1]}'/>" + text(573, y + 36, T('RTO: time to get back online', 'RTO: tempo para voltar ao ar', 'RTO: tiempo para volver a funcionar')[L], 11, 800, C['violet'][1])
    st = [('slate', T('Backup and restore', 'Backup e restauração', 'Copia y restauración'), T('RPO/RTO: hours to a day', 'RPO/RTO: horas a um dia', 'RPO/RTO: horas a un día'), T('restore from backups into a new environment', 'restaurar os backups num novo ambiente', 'restaurar las copias en un entorno nuevo'), '$'),
          ('blue', T('Pilot light', 'Pilot light', 'Piloto encendido'), T('RPO minutes · RTO hours', 'RPO minutos · RTO horas', 'RPO minutos · RTO horas'), T('data replicated; core services off, started on demand', 'dados replicados; serviços principais desligados, ligados quando preciso', 'datos replicados; servicios principales apagados, se encienden al necesitarlos'), '$$'),
          ('violet', T('Warm standby', 'Warm standby', 'Standby templado'), T('RPO seconds · RTO minutes', 'RPO segundos · RTO minutos', 'RPO segundos · RTO minutos'), T('a smaller copy always running, scaled up on failover', 'uma cópia menor sempre ativa, ampliada no failover', 'una copia más pequeña siempre activa, ampliada al conmutar'), '$$$'),
          ('green', T('Active-active', 'Ativo-ativo', 'Activo-activo'), T('RPO/RTO near zero', 'RPO/RTO perto de zero', 'RPO/RTO casi cero'), T('two or more full sites serving traffic at the same time', 'dois ou mais sites completos atendendo ao mesmo tempo', 'dos o más sitios completos atendiendo a la vez'), '$$$$')]
    for i, (col, n, r, d, c) in enumerate(st):
        x = 30 + i * 218
        b += box(x, 190, 206, 170, col, 12) + text(x + 103, 218, n[L], 13, 800, C[col][1] if col != 'slate' else INK) + text(x + 103, 242, r[L], 11, 800, INK) + text(x + 103, 280, d[L], 10.8, 700, INK, wrapn=28) + text(x + 103, 344, c, 16, 800, C['green'][1])
    b += f"<line x1='40' y1='382' x2='880' y2='382' stroke='{MUTED}' stroke-width='2' marker-end='url(#ar)'/>" + text(W / 2, 402, T('faster recovery, less data loss, higher cost and complexity', 'recuperação mais rápida, menos perda de dados, mais custo e complexidade', 'recuperación más rápida, menos pérdida de datos, más costo y complejidad')[L], 11.5, 800, MUTED)
    b += text(W / 2, 432, T('Choose per workload, from the business impact. A DR plan that has never been tested is only a hope.', 'Escolha por carga de trabalho, a partir do impacto no negócio. Um plano de DR nunca testado é só uma esperança.', 'Elija por carga de trabajo, según el impacto en el negocio. Un plan de DR que nunca se ha probado es solo una esperanza.')[L], 11.5, 800, INK)
    return svg(W, H, b, title)


def v7_ch16_ref(L):
    title = T('A scalable, highly available web architecture', 'Uma arquitetura web escalável e de alta disponibilidade', 'Una arquitectura web escalable y de alta disponibilidad')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    def node(x, y, w, h, col, n, s=''):
        o = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.5'/>" + text(x + w / 2, y + (h / 2 if not s else h / 2 - 4), n, 11.5, 800, C[col][1] if col != 'slate' else INK)
        if s:
            o += text(x + w / 2, y + h / 2 + 12, s, 9.5, 700, INK)
        return o
    b += node(30, 60, 120, 50, 'slate', T('Users', 'Usuários', 'Usuarios')[L], T('web and mobile', 'web e móvel', 'web y móvil')[L])
    b += node(30, 150, 120, 50, 'teal', 'CDN', T('static files, cache', 'arquivos estáticos, cache', 'archivos estáticos, caché')[L])
    b += arrow(90, 110, 90, 150) + arrow(150, 175, 196, 175)
    b += f"<rect x='196' y='54' width='540' height='380' rx='14' fill='none' stroke='{C['amber'][1]}' stroke-width='1.6' stroke-dasharray='7 5'/>" + text(206, 74, T('Region', 'Região', 'Región')[L], 12, 800, C['amber'][1], anchor='start')
    b += node(216, 150, 120, 50, 'blue', T('Load balancer', 'Balanceador', 'Balanceador')[L], T('health checks', 'verificações de saúde', 'comprobaciones de salud')[L])
    for z in range(2):
        zy = 86 + z * 176
        b += f"<rect x='356' y='{zy}' width='366' height='160' rx='10' fill='#fbfbfd' stroke='{LINE}'/>" + text(366, zy + 18, T(f'Availability zone {z + 1}', f'Zona de disponibilidade {z + 1}', f'Zona de disponibilidad {z + 1}')[L], 10.5, 800, MUTED, anchor='start')
        for k in range(2):
            b += node(370 + k * 76, zy + 30, 66, 44, 'blue', 'app')
        b += node(530, zy + 30, 80, 44, 'violet', 'cache')
        b += node(626, zy + 30, 86, 44, 'green', T('database', 'banco', 'base')[L], T('primary', 'primário', 'primaria')[L] if z == 0 else T('standby', 'standby', 'standby')[L])
        b += node(370, zy + 92, 142, 44, 'amber', T('queue workers', 'workers da fila', 'workers de cola')[L])
        b += arrow(336, 175, 370, zy + 52)
    b += f"<line x1='669' y1='160' x2='669' y2='292' stroke='{C['green'][1]}' stroke-width='2' stroke-dasharray='4 3'/>" + text(676, 230, T('sync', 'sincronização', 'sincronización')[L], 9.5, 800, C['green'][1], anchor='start')
    b += text(450, 418, T('autoscaling group across both zones', 'grupo de autoscaling nas duas zonas', 'grupo de autoescalado en ambas zonas')[L], 10.5, 800, C['blue'][1])
    b += node(746, 110, 162, 56, 'amber', T('Message queue', 'Fila de mensagens', 'Cola de mensajes')[L], T('absorbs peaks', 'absorve picos', 'absorbe picos')[L])
    b += node(746, 190, 162, 56, 'slate', T('Object storage', 'Armazenamento de objetos', 'Almacenamiento de objetos')[L], T('files, backups', 'arquivos, backups', 'archivos, copias')[L])
    b += node(746, 270, 162, 56, 'rose', T('Monitoring', 'Monitoramento', 'Monitorización')[L], T('metrics, logs, alerts', 'métricas, logs, alertas', 'métricas, logs, alertas')[L])
    b += node(746, 350, 162, 56, 'teal', T('Backups in', 'Backups em', 'Copias en')[L], T('another region', 'outra região', 'otra región')[L])
    b += text(W / 2, 456, T('Scale out stateless app servers; keep state in managed data services; spread everything across zones.', 'Escale horizontalmente servidores sem estado; guarde o estado em serviços de dados gerenciados; distribua tudo entre zonas.', 'Escale horizontalmente servidores sin estado; guarde el estado en servicios de datos gestionados; reparta todo entre zonas.')[L], 11, 800, INK)
    return svg(W, H, b, title)


def v7_ch16_migrate(L):
    title = T('Cloud migration strategies and the landing zone', 'Estratégias de migração para a nuvem e a landing zone', 'Estrategias de migración a la nube y la landing zone')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    rs = [('rose', T('Retire', 'Aposentar', 'Retirar'), T('switch off what nobody needs', 'desligar o que ninguém usa', 'apagar lo que nadie usa')),
          ('slate', T('Retain', 'Manter', 'Conservar'), T('keep on premises for now', 'manter local por enquanto', 'mantener en local por ahora')),
          ('teal', T('Relocate', 'Realocar', 'Reubicar'), T('move a whole virtualized platform as is', 'mover uma plataforma virtualizada inteira como está', 'mover una plataforma virtualizada entera tal cual')),
          ('blue', T('Rehost', 'Rehospedar', 'Realojar'), T('"lift and shift" to cloud virtual machines', '"lift and shift" para máquinas virtuais na nuvem', '"lift and shift" a máquinas virtuales en la nube')),
          ('violet', T('Replatform', 'Replataformar', 'Replataformar'), T('small changes to use managed services', 'pequenas mudanças para usar serviços gerenciados', 'pequeños cambios para usar servicios gestionados')),
          ('amber', T('Repurchase', 'Recomprar', 'Recomprar'), T('replace with a SaaS product', 'substituir por um produto SaaS', 'sustituir por un producto SaaS')),
          ('green', T('Refactor', 'Refatorar', 'Refactorizar'), T('redesign as cloud-native for new needs', 'reescrever como nativo de nuvem', 'rediseñar como nativo de nube para nuevas necesidades'))]
    for i, (col, n, d) in enumerate(rs):
        y = 54 + i * 46
        b += f"<rect x='30' y='{y}' width='440' height='38' rx='8' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(46, y + 24, n[L], 12.5, 800, C[col][1] if col != 'slate' else INK, anchor='start') + text(176, y + 24, d[L], 10.8, 700, INK, anchor='start')
    b += f"<line x1='482' y1='60' x2='482' y2='372' stroke='{MUTED}' stroke-width='2' marker-end='url(#ar)'/>" + f"<text x='498' y='216' {FONT} font-size='10.5' font-weight='800' fill='{MUTED}' text-anchor='middle' transform='rotate(90 498 216)'>{T('more effort, more cloud benefit', 'mais esforço, mais benefício da nuvem', 'más esfuerzo, más beneficio de la nube')[L]}</text>"
    b += f"<rect x='530' y='54' width='360' height='322' rx='14' fill='{C['blue'][0]}' stroke='{C['blue'][1]}' stroke-width='1.6'/>" + text(710, 80, T('Landing zone: ready before the first workload', 'Landing zone: pronta antes da primeira carga', 'Landing zone: lista antes de la primera carga')[L], 12.5, 800, C['blue'][1])
    lz = [T('accounts or subscriptions per environment and team', 'contas ou assinaturas por ambiente e time', 'cuentas o suscripciones por entorno y equipo'), T('identity: single sign-on, roles, MFA', 'identidade: login único, papéis, MFA', 'identidad: inicio de sesión único, roles, MFA'), T('network: hub, private links, VPN to the factory', 'rede: hub, links privados, VPN para a fábrica', 'red: hub, enlaces privados, VPN a la fábrica'), T('central logging and monitoring', 'logs e monitoramento centrais', 'registros y monitorización centrales'),
          T('guardrails: policies that block unsafe settings', 'guardrails: políticas que bloqueiam configurações inseguras', 'guardarraíles: políticas que bloquean configuraciones inseguras'), T('cost tags and budgets', 'etiquetas de custo e orçamentos', 'etiquetas de costo y presupuestos')]
    for i, t in enumerate(lz):
        b += f"<rect x='546' y='{96 + i * 46}' width='328' height='38' rx='8' fill='#ffffff' stroke='{C['blue'][1]}'/>" + text(710, 120 + i * 46, t[L], 10.8, 700, INK)
    b += text(W / 2, 404, T('Assess each workload, choose its strategy, migrate in waves, and optimize after moving.', 'Avalie cada carga, escolha a estratégia, migre em ondas e otimize depois de mover.', 'Evalúe cada carga, elija su estrategia, migre en oleadas y optimice después de mover.')[L], 11.5, 800, INK)
    b += text(W / 2, 428, T('Names and the number of "Rs" vary between providers; the ideas are the same.', 'Os nomes e o número de "Rs" variam entre provedores; as ideias são as mesmas.', 'Los nombres y el número de "R" varían entre proveedores; las ideas son las mismas.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v7-ch16-process': v7_ch16_process, 'v7-ch16-pillars': v7_ch16_pillars, 'v7-ch16-dr': v7_ch16_dr, 'v7-ch16-ref': v7_ch16_ref, 'v7-ch16-migrate': v7_ch16_migrate})


# ---------------------------------------------------------------- Chapter 17: Security, data and integration architecture
def v7_ch17_zerotrust(L):
    title = T('Zero trust and defense in depth', 'Zero trust e defesa em profundidade', 'Confianza cero y defensa en profundidad')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    layers = [('slate', T('Policies, training, governance', 'Políticas, treinamento, governança', 'Políticas, formación, gobierno')), ('amber', T('Identity and access', 'Identidade e acesso', 'Identidad y acceso')), ('blue', T('Network segmentation', 'Segmentação da rede', 'Segmentación de la red')),
              ('teal', T('Endpoints and workloads', 'Endpoints e cargas', 'Endpoints y cargas')), ('violet', T('Application', 'Aplicação', 'Aplicación')), ('rose', T('Data', 'Dados', 'Datos'))]
    for i, (col, n) in enumerate(layers):
        r = 170 - i * 26
        b += f"<rect x='{220 - r}' y='{230 - r}' width='{2 * r}' height='{2 * r - 20}' rx='{14}' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.6'/>" + text(220, 230 - r + 18, n[L], 11, 800, C[col][1] if col != 'slate' else INK)
    b += text(220, 418, T('Defense in depth: if one layer fails, the next still protects', 'Defesa em profundidade: se uma camada falhar, a próxima ainda protege', 'Defensa en profundidad: si falla una capa, la siguiente sigue protegiendo')[L], 11, 800, INK, wrapn=48)
    b += text(680, 66, T('Zero trust: never trust, always verify', 'Zero trust: nunca confie, sempre verifique', 'Confianza cero: nunca confíe, verifique siempre')[L], 14, 800, INK)
    pr = [('amber', T('Verify explicitly', 'Verificar explicitamente', 'Verificar explícitamente'), T('every request: user, device health, location, risk', 'cada requisição: usuário, saúde do dispositivo, local, risco', 'cada petición: usuario, estado del dispositivo, ubicación, riesgo')),
          ('blue', T('Least privilege', 'Menor privilégio', 'Mínimo privilegio'), T('just enough access, just in time', 'acesso só o necessário, só quando preciso', 'acceso justo y necesario, solo cuando hace falta')),
          ('rose', T('Assume breach', 'Presumir violação', 'Asumir la brecha'), T('segment, encrypt, monitor, limit the blast radius', 'segmentar, criptografar, monitorar, limitar o alcance', 'segmentar, cifrar, monitorizar, limitar el alcance'))]
    for i, (col, n, d) in enumerate(pr):
        y = 84 + i * 62
        b += f"<rect x='470' y='{y}' width='420' height='52' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(486, y + 22, n[L], 12.5, 800, C[col][1], anchor='start') + text(486, y + 41, d[L], 10.5, 700, INK, anchor='start')
    y = 286
    b += f"<rect x='470' y='{y}' width='88' height='56' rx='8' fill='#ffffff' stroke='{INK}'/>" + text(514, y + 24, T('user +', 'usuário +', 'usuario +')[L], 10.5, 800, INK) + text(514, y + 40, T('device', 'dispositivo', 'dispositivo')[L], 10.5, 800, INK)
    b += arrow(558, y + 28, 590, y + 28) + f"<rect x='590' y='{y}' width='150' height='56' rx='8' fill='{C['violet'][0]}' stroke='{C['violet'][1]}'/>" + text(665, y + 24, T('policy engine', 'motor de políticas', 'motor de políticas')[L], 10.5, 800, C['violet'][1]) + text(665, y + 40, T('allow? deny? MFA?', 'permitir? negar? MFA?', '¿permitir? ¿denegar? ¿MFA?')[L], 10, 700, INK)
    b += arrow(740, y + 28, 772, y + 28) + f"<rect x='772' y='{y}' width='118' height='56' rx='8' fill='{C['green'][0]}' stroke='{C['green'][1]}'/>" + text(831, y + 32, T('resource', 'recurso', 'recurso')[L], 11, 800, C['green'][1])
    b += text(680, 372, T('Location on the corporate network grants no trust by itself.', 'Estar na rede corporativa não dá confiança por si só.', 'Estar en la red corporativa no otorga confianza por sí solo.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch17_identity(L):
    title = T('Single sign-on with OpenID Connect and OAuth 2.0', 'Login único com OpenID Connect e OAuth 2.0', 'Inicio de sesión único con OpenID Connect y OAuth 2.0')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    nodes = [(40, 'slate', T('User and browser', 'Usuário e navegador', 'Usuario y navegador')), (270, 'blue', T('Application (client)', 'Aplicação (cliente)', 'Aplicación (cliente)')),
             (500, 'violet', T('Identity provider', 'Provedor de identidade', 'Proveedor de identidad')), (730, 'green', T('API (resource server)', 'API (servidor de recursos)', 'API (servidor de recursos)'))]
    for x, col, n in nodes:
        b += f"<rect x='{x}' y='56' width='160' height='46' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.6'/>" + text(x + 80, 84, n[L], 11.5, 800, C[col][1] if col != 'slate' else INK, wrapn=22)
        b += f"<line x1='{x + 80}' y1='102' x2='{x + 80}' y2='360' stroke='{LINE}' stroke-dasharray='4 4'/>"
    steps = [(120, 350, T('1 open the app', '1 abre o app', '1 abre la app')), (350, 580, T('2 redirect to sign in', '2 redireciona para o login', '2 redirige al inicio de sesión')),
             (120, 580, T('3 user signs in once (password + MFA)', '3 usuário faz login uma vez (senha + MFA)', '3 el usuario inicia sesión una vez (contraseña + MFA)')), (580, 350, T('4 authorization code', '4 código de autorização', '4 código de autorización')),
             (350, 580, T('5 exchange code for tokens', '5 troca o código por tokens', '5 cambia el código por tokens')), (580, 350, T('6 ID token (who) + access token (what)', '6 ID token (quem) + access token (o quê)', '6 token de ID (quién) + token de acceso (qué)')),
             (350, 810, T('7 call API with access token', '7 chama a API com o access token', '7 llama a la API con el token de acceso'))]
    for i, (x1, x2, lab) in enumerate(steps):
        y = 128 + i * 32
        b += f"<line x1='{x1}' y1='{y}' x2='{x2}' y2='{y}' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/>" + text((x1 + x2) / 2, y - 5, lab[L], 10, 700, INK)
    b += box(30, 372, 860, 56, 'amber', 12)
    b += text(W / 2, 394, T('OAuth 2.0 delegates access (authorization); OpenID Connect adds a standard ID token (authentication).', 'O OAuth 2.0 delega acesso (autorização); o OpenID Connect acrescenta um ID token padrão (autenticação).', 'OAuth 2.0 delega el acceso (autorización); OpenID Connect añade un token de ID estándar (autenticación).')[L], 11.5, 800, INK)
    b += text(W / 2, 414, T('The application never sees the password. SAML is an older XML-based standard for the same SSO goal.', 'A aplicação nunca vê a senha. O SAML é um padrão mais antigo, baseado em XML, para o mesmo objetivo de SSO.', 'La aplicación nunca ve la contraseña. SAML es un estándar más antiguo, basado en XML, para el mismo objetivo de SSO.')[L], 10.8, 700, INK)
    return svg(W, H, b, title)


def v7_ch17_data(L):
    title = T('A modern data platform', 'Uma plataforma de dados moderna', 'Una plataforma de datos moderna')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    src = [T('enrollment (OLTP)', 'matrícula (OLTP)', 'matrícula (OLTP)'), T('learning platform', 'plataforma de ensino', 'plataforma de aprendizaje'), T('finance', 'financeiro', 'finanzas'), T('files and logs', 'arquivos e logs', 'archivos y registros')]
    b += text(100, 62, T('Sources', 'Fontes', 'Fuentes')[L], 12.5, 800, INK)
    for i, s in enumerate(src):
        b += f"<rect x='30' y='{74 + i * 50}' width='140' height='40' rx='8' fill='{C['slate'][0]}' stroke='{C['slate'][1]}'/>" + text(100, 98 + i * 50, s[L], 10.5, 700, INK)
        b += arrow(170, 94 + i * 50, 206, 160)
    b += box(206, 120, 130, 80, 'amber', 10) + text(271, 148, T('Ingestion', 'Ingestão', 'Ingesta')[L], 12, 800, C['amber'][1]) + text(271, 170, 'ETL / ELT', 10.5, 700, INK) + text(271, 186, T('streaming', 'streaming', 'streaming')[L], 10.5, 700, INK)
    b += arrow(336, 160, 366, 160)
    zones = [('blue', T('Raw', 'Bruto', 'Bruto'), T('as received', 'como chegou', 'tal como llega')), ('teal', T('Cleaned', 'Limpo', 'Limpio'), T('validated, standardized', 'validado, padronizado', 'validado, normalizado')), ('green', T('Curated', 'Curado', 'Curado'), T('business-ready models', 'modelos prontos para o negócio', 'modelos listos para el negocio'))]
    b += f"<rect x='366' y='66' width='330' height='190' rx='12' fill='#fbfbfd' stroke='{C['blue'][1]}' stroke-width='1.6'/>" + text(531, 86, T('Lake / lakehouse / warehouse', 'Lake / lakehouse / warehouse', 'Lake / lakehouse / warehouse')[L], 12, 800, C['blue'][1])
    for i, (col, n, d) in enumerate(zones):
        x = 380 + i * 106
        b += f"<rect x='{x}' y='104' width='96' height='130' rx='8' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(x + 48, 134, n[L], 12, 800, C[col][1]) + text(x + 48, 170, d[L], 10, 700, INK, wrapn=14)
        if i < 2:
            b += arrow(x + 96, 168, x + 106, 168)
    b += arrow(696, 160, 726, 160)
    use = [T('dashboards and BI', 'painéis e BI', 'paneles y BI'), T('reports to regulators', 'relatórios a reguladores', 'informes a reguladores'), T('data science and AI', 'ciência de dados e IA', 'ciencia de datos e IA'), T('data products and APIs', 'produtos de dados e APIs', 'productos de datos y API')]
    b += text(810, 62, T('Consumers', 'Consumidores', 'Consumidores')[L], 12.5, 800, INK)
    for i, u in enumerate(use):
        b += f"<rect x='726' y='{74 + i * 50}' width='164' height='40' rx='8' fill='{C['violet'][0]}' stroke='{C['violet'][1]}'/>" + text(808, 98 + i * 50, u[L], 10.5, 700, INK)
    b += f"<rect x='30' y='290' width='860' height='64' rx='12' fill='{C['rose'][0]}' stroke='{C['rose'][1]}' stroke-width='1.6'/>" + text(W / 2, 312, T('Governance across everything', 'Governança em tudo', 'Gobierno en todo')[L], 12.5, 800, C['rose'][1])
    b += text(W / 2, 336, T('catalog · lineage · quality rules · master data · access control · masking of personal data · retention', 'catálogo · linhagem · regras de qualidade · dados mestres · controle de acesso · mascaramento de dados pessoais · retenção', 'catálogo · linaje · reglas de calidad · datos maestros · control de acceso · enmascaramiento de datos personales · retención')[L], 11, 700, INK)
    b += text(W / 2, 384, T('OLTP systems run the business (many small transactions); analytical platforms (OLAP) answer questions over large volumes of history.', 'Os sistemas OLTP rodam o negócio (muitas transações pequenas); as plataformas analíticas (OLAP) respondem perguntas sobre grandes volumes de histórico.', 'Los sistemas OLTP hacen funcionar el negocio (muchas transacciones pequeñas); las plataformas analíticas (OLAP) responden preguntas sobre grandes volúmenes de historial.')[L], 11, 700, INK, wrapn=130)
    b += text(W / 2, 418, T('Data mesh: each business domain owns and publishes its data as a product, on a shared self-service platform.', 'Data mesh: cada domínio de negócio é dono dos seus dados e os publica como produto, numa plataforma self-service compartilhada.', 'Data mesh: cada dominio de negocio es dueño de sus datos y los publica como producto, en una plataforma de autoservicio compartida.')[L], 11, 700, MUTED, wrapn=130)
    return svg(W, H, b, title)


def v7_ch17_gov(L):
    title = T('Data governance: roles, quality and lifecycle', 'Governança de dados: papéis, qualidade e ciclo de vida', 'Gobierno de datos: roles, calidad y ciclo de vida')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    roles = [('violet', T('Data owner', 'Dono dos dados', 'Propietario de los datos'), T('business leader accountable for a data domain: who may use it, quality targets', 'líder de negócio responsável por um domínio: quem pode usar, metas de qualidade', 'líder de negocio responsable de un dominio: quién puede usarlo, metas de calidad')),
             ('blue', T('Data steward', 'Curador dos dados', 'Administrador de datos'), T('defines meanings and rules, monitors and fixes quality day to day', 'define significados e regras, acompanha e corrige a qualidade no dia a dia', 'define significados y reglas, vigila y corrige la calidad a diario')),
             ('teal', T('Data custodian', 'Custodiante dos dados', 'Custodio de los datos'), T('IT: stores, protects, backs up and gives access as approved', 'TI: armazena, protege, faz backup e dá acesso conforme aprovado', 'TI: almacena, protege, hace copias y da acceso según lo aprobado')),
             ('slate', T('Data consumer', 'Consumidor dos dados', 'Consumidor de datos'), T('uses data according to the rules and reports problems', 'usa os dados conforme as regras e relata problemas', 'usa los datos según las reglas e informa de problemas'))]
    for i, (col, n, d) in enumerate(roles):
        x = 30 + i * 218
        b += box(x, 52, 206, 112, col, 12) + text(x + 103, 78, n[L], 13, 800, C[col][1] if col != 'slate' else INK) + text(x + 103, 112, d[L], 10.5, 700, INK, wrapn=30)
    b += text(W / 2, 194, T('Data quality dimensions', 'Dimensões da qualidade de dados', 'Dimensiones de la calidad de datos')[L], 13.5, 800, INK)
    dims = [(T('Accuracy', 'Exatidão', 'Exactitud'), T('matches reality', 'corresponde à realidade', 'corresponde a la realidad')), (T('Completeness', 'Completude', 'Completitud'), T('nothing required is missing', 'nada obrigatório falta', 'no falta nada obligatorio')),
            (T('Consistency', 'Consistência', 'Coherencia'), T('same value everywhere', 'mesmo valor em todo lugar', 'mismo valor en todas partes')), (T('Timeliness', 'Atualidade', 'Actualidad'), T('up to date when needed', 'atualizado quando preciso', 'al día cuando se necesita')),
            (T('Validity', 'Validade', 'Validez'), T('follows format and rules', 'segue formato e regras', 'sigue formato y reglas')), (T('Uniqueness', 'Unicidade', 'Unicidad'), T('no duplicates', 'sem duplicatas', 'sin duplicados'))]
    for i, (n, d) in enumerate(dims):
        x = 30 + i * 145
        b += f"<rect x='{x}' y='208' width='136' height='62' rx='10' fill='{C['green'][0]}' stroke='{C['green'][1]}'/>" + text(x + 68, 232, n[L], 11.5, 800, C['green'][1]) + text(x + 68, 254, d[L], 9.8, 700, INK, wrapn=22)
    b += text(W / 2, 302, T('Data lifecycle', 'Ciclo de vida dos dados', 'Ciclo de vida de los datos')[L], 13.5, 800, INK)
    lc = [T('Create / collect', 'Criar / coletar', 'Crear / recoger'), T('Store', 'Armazenar', 'Almacenar'), T('Use', 'Usar', 'Usar'), T('Share', 'Compartilhar', 'Compartir'), T('Archive', 'Arquivar', 'Archivar'), T('Destroy', 'Eliminar', 'Destruir')]
    for i, s in enumerate(lc):
        x = 40 + i * 145
        b += f"<rect x='{x}' y='316' width='120' height='40' rx='20' fill='{C['amber'][0]}' stroke='{C['amber'][1]}'/>" + text(x + 60, 341, s[L], 11, 800, C['amber'][1])
        if i < 5:
            b += arrow(x + 120, 336, x + 145, 336)
    b += text(W / 2, 390, T('Privacy by design (LGPD): collect only what is needed, for a stated purpose, with a legal basis;', 'Privacidade desde a concepção (LGPD): coletar só o necessário, com finalidade declarada e base legal;', 'Privacidad desde el diseño (LGPD): recoger solo lo necesario, con una finalidad declarada y una base legal;')[L], 11, 800, INK)
    b += text(W / 2, 410, T('protect it at every stage, honor data subjects\' rights, and delete it when the purpose ends.', 'proteger em cada etapa, respeitar os direitos dos titulares e eliminar quando a finalidade acabar.', 'protegerlos en cada etapa, respetar los derechos de los titulares y eliminarlos cuando acabe la finalidad.')[L], 11, 800, INK)
    return svg(W, H, b, title)


def v7_ch17_integration(L):
    title = T('Integration styles', 'Estilos de integração', 'Estilos de integración')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    def sysbox(x, y, n, col='slate'):
        return f"<rect x='{x - 34}' y='{y - 14}' width='68' height='28' rx='6' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(x, y + 4, n, 9.5, 800, INK)
    b += box(20, 50, 280, 290, 'rose', 12) + text(160, 74, T('Point-to-point', 'Ponto a ponto', 'Punto a punto')[L], 13.5, 800, C['rose'][1])
    pts = [(70, 120), (250, 120), (70, 200), (250, 200), (70, 280), (250, 280), (160, 160), (160, 240)]
    names = ['LMS', 'ERP', 'CRM', T('library', 'biblioteca', 'biblioteca')[L], T('finance', 'finanças', 'finanzas')[L], 'app', 'BI', 'e-mail']
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if (i + j) % 3 != 0:
                b += f"<line x1='{pts[i][0]}' y1='{pts[i][1]}' x2='{pts[j][0]}' y2='{pts[j][1]}' stroke='{C['rose'][1]}' stroke-width='1' opacity='0.6'/>"
    for (x, y), n in zip(pts, names):
        b += sysbox(x, y, n)
    b += text(160, 320, T('n systems → up to n(n−1)/2 links', 'n sistemas → até n(n−1)/2 ligações', 'n sistemas → hasta n(n−1)/2 enlaces')[L], 10.5, 800, INK)
    b += box(320, 50, 280, 290, 'amber', 12) + text(460, 74, T('Hub / ESB', 'Hub / ESB', 'Hub / ESB')[L], 13.5, 800, C['amber'][1])
    for i, n in enumerate(names):
        import math
        a = i * 2 * math.pi / 8
        x, y = 460 + 105 * math.cos(a), 200 + 95 * math.sin(a)
        b += f"<line x1='460' y1='200' x2='{x:.0f}' y2='{y:.0f}' stroke='{C['amber'][1]}' stroke-width='1.4'/>" + sysbox(x, y, n)
    b += f"<circle cx='460' cy='200' r='40' fill='#ffffff' stroke='{C['amber'][1]}' stroke-width='2'/>" + text(460, 196, T('integration', 'integração', 'integración')[L], 10, 800, C['amber'][1]) + text(460, 210, 'hub', 10, 800, C['amber'][1])
    b += text(460, 320, T('central, but can become a bottleneck', 'central, mas pode virar gargalo', 'central, pero puede ser un cuello de botella')[L], 10.5, 800, INK)
    b += box(620, 50, 280, 290, 'green', 12) + text(760, 74, T('API-led and events', 'APIs e eventos', 'API y eventos')[L], 13.5, 800, C['green'][1])
    lay = [(T('experience APIs', 'APIs de experiência', 'API de experiencia'), 'app · portal'), (T('process APIs', 'APIs de processo', 'API de proceso'), T('enroll student', 'matricular aluno', 'matricular alumno')[L]), (T('system APIs', 'APIs de sistema', 'API de sistema'), 'ERP · LMS · CRM')]
    for i, (n, d) in enumerate(lay):
        y = 92 + i * 56
        b += f"<rect x='640' y='{y}' width='240' height='46' rx='8' fill='#ffffff' stroke='{C['green'][1]}'/>" + text(760, y + 20, n[L], 11, 800, C['green'][1]) + text(760, y + 36, d, 10, 700, INK)
    b += f"<rect x='640' y='264' width='240' height='40' rx='20' fill='{C['violet'][0]}' stroke='{C['violet'][1]}'/>" + text(760, 289, T('event stream: "student enrolled"', 'stream de eventos: "aluno matriculado"', 'flujo de eventos: "alumno matriculado"')[L], 10.5, 800, C['violet'][1])
    b += text(760, 322, T('reusable, governed, loosely coupled', 'reutilizável, governado, pouco acoplado', 'reutilizable, gobernado, poco acoplado')[L], 10.5, 800, INK)
    b += box(20, 356, 880, 76, 'slate', 12)
    b += text(W / 2, 380, T('Synchronous APIs (request/response) when the caller needs an answer now; asynchronous messages and events when it does not.', 'APIs síncronas (requisição/resposta) quando quem chama precisa da resposta agora; mensagens e eventos assíncronos quando não precisa.', 'API síncronas (petición/respuesta) cuando quien llama necesita la respuesta ya; mensajes y eventos asíncronos cuando no.')[L], 11, 800, INK, wrapn=130)
    b += text(W / 2, 416, T('An API gateway handles authentication, rate limits, routing and monitoring for all APIs.', 'Um API gateway cuida da autenticação, dos limites de taxa, do roteamento e do monitoramento de todas as APIs.', 'Un API gateway se encarga de la autenticación, los límites de tasa, el enrutamiento y la monitorización de todas las API.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


FIGS.update({'v7-ch17-zerotrust': v7_ch17_zerotrust, 'v7-ch17-identity': v7_ch17_identity, 'v7-ch17-data': v7_ch17_data, 'v7-ch17-gov': v7_ch17_gov, 'v7-ch17-integration': v7_ch17_integration})


# ---------------------------------------------------------------- Chapter 18: IT governance, compliance and portfolio
def v7_ch18_govmgmt(L):
    title = T('Governance and management of IT', 'Governança e gestão de TI', 'Gobierno y gestión de TI')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += text(110, 70, T('Stakeholder needs', 'Necessidades das partes interessadas', 'Necesidades de los interesados')[L], 11.5, 800, INK, wrapn=18)
    b += f"<rect x='30' y='88' width='160' height='120' rx='10' fill='{C['slate'][0]}' stroke='{C['slate'][1]}'/>"
    for i, t in enumerate([T('value delivery', 'entrega de valor', 'entrega de valor'), T('risk optimization', 'otimização de riscos', 'optimización de riesgos'), T('resource optimization', 'otimização de recursos', 'optimización de recursos')]):
        b += text(110, 118 + i * 34, t[L], 11, 700, INK)
    b += arrow(190, 148, 226, 148)
    b += box(226, 56, 664, 140, 'violet', 14) + text(558, 82, T('Governance: the board and executive committees', 'Governança: o conselho e os comitês executivos', 'Gobierno: el consejo y los comités ejecutivos')[L], 13.5, 800, C['violet'][1])
    for i, (k, d) in enumerate([(T('Evaluate', 'Avaliar', 'Evaluar'), T('options, needs, current and future situation', 'opções, necessidades, situação atual e futura', 'opciones, necesidades, situación actual y futura')), (T('Direct', 'Direcionar', 'Dirigir'), T('set priorities, decide, assign responsibility', 'definir prioridades, decidir, atribuir responsabilidades', 'fijar prioridades, decidir, asignar responsabilidades')), (T('Monitor', 'Monitorar', 'Supervisar'), T('performance and compliance against direction', 'desempenho e conformidade em relação à direção', 'rendimiento y cumplimiento frente a la dirección'))]):
        x = 246 + i * 214
        b += f"<rect x='{x}' y='98' width='200' height='80' rx='10' fill='#ffffff' stroke='{C['violet'][1]}'/>" + text(x + 100, 124, k[L], 13, 800, C['violet'][1]) + text(x + 100, 152, d[L], 10.5, 700, INK, wrapn=28)
    b += f"<line x1='500' y1='196' x2='500' y2='226' stroke='{INK}' stroke-width='2' marker-end='url(#ar)'/>" + text(510, 214, T('direction', 'direção', 'dirección')[L], 10.5, 800, INK, anchor='start')
    b += f"<line x1='620' y1='226' x2='620' y2='196' stroke='{INK}' stroke-width='2' marker-end='url(#ar)'/>" + text(630, 214, T('reports, metrics', 'relatórios, métricas', 'informes, métricas')[L], 10.5, 800, INK, anchor='start')
    b += box(226, 226, 664, 150, 'blue', 14) + text(558, 252, T('Management: the CIO and IT leaders', 'Gestão: o CIO e os líderes de TI', 'Gestión: el CIO y los líderes de TI')[L], 13.5, 800, C['blue'][1])
    for i, (k, d) in enumerate([(T('Plan', 'Planejar', 'Planificar'), T('strategy, portfolio, budget, architecture, risk', 'estratégia, portfólio, orçamento, arquitetura, risco', 'estrategia, portafolio, presupuesto, arquitectura, riesgo')), (T('Build', 'Construir', 'Construir'), T('projects, solutions, changes', 'projetos, soluções, mudanças', 'proyectos, soluciones, cambios')),
                              (T('Run', 'Operar', 'Operar'), T('services, operations, security, continuity', 'serviços, operação, segurança, continuidade', 'servicios, operaciones, seguridad, continuidad')), (T('Monitor', 'Monitorar', 'Supervisar'), T('performance, controls, compliance', 'desempenho, controles, conformidade', 'rendimiento, controles, cumplimiento'))]):
        x = 246 + i * 160
        b += f"<rect x='{x}' y='268' width='148' height='100' rx='10' fill='#ffffff' stroke='{C['blue'][1]}'/>" + text(x + 74, 292, k[L], 13, 800, C['blue'][1]) + text(x + 74, 318, d[L], 10.2, 700, INK, wrapn=24)
    b += text(W / 2, 404, T('Governance decides what and why, and checks results; management decides how and does the work.', 'A governança decide o quê e por quê, e confere os resultados; a gestão decide como e faz o trabalho.', 'El gobierno decide qué y por qué, y comprueba los resultados; la gestión decide cómo y hace el trabajo.')[L], 11.5, 800, INK)
    b += text(W / 2, 426, T('COBIT organizes its objectives this way: one governance domain and four management domains.', 'O COBIT organiza os seus objetivos assim: um domínio de governança e quatro de gestão.', 'COBIT organiza sus objetivos así: un dominio de gobierno y cuatro de gestión.')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch18_portfolio(L):
    title = T('Project portfolio management', 'Gestão do portfólio de projetos', 'Gestión del portafolio de proyectos')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    st = [('slate', T('Ideas and requests', 'Ideias e pedidos', 'Ideas y peticiones'), T('70 requests', '70 pedidos', '70 peticiones')), ('blue', T('Business case', 'Caso de negócio', 'Caso de negocio'), T('costs, benefits, risks', 'custos, benefícios, riscos', 'costos, beneficios, riesgos')),
          ('violet', T('Score and rank', 'Pontuar e ordenar', 'Puntuar y ordenar'), T('strategy fit, value, risk', 'aderência à estratégia, valor, risco', 'encaje estratégico, valor, riesgo')), ('teal', T('Select and balance', 'Selecionar e equilibrar', 'Seleccionar y equilibrar'), T('budget, capacity, mix', 'orçamento, capacidade, mix', 'presupuesto, capacidad, mezcla')),
          ('amber', T('Execute with gates', 'Executar com portões', 'Ejecutar con puertas'), T('continue, change or stop', 'continuar, mudar ou parar', 'continuar, cambiar o parar')), ('green', T('Realize benefits', 'Realizar benefícios', 'Realizar beneficios'), T('measure after delivery', 'medir depois da entrega', 'medir tras la entrega'))]
    for i, (col, n, d) in enumerate(st):
        x = 22 + i * 148; hgt = 116; y = 62
        b += box(x, y, 134, hgt, col, 12) + text(x + 67, y + 34, n[L], 12, 800, C[col][1] if col != 'slate' else INK, wrapn=16) + text(x + 67, y + hgt - 26, d[L], 10.2, 700, INK, wrapn=18)
        if i < 5:
            b += arrow(x + 134, 120, x + 148, 120)
    b += f"<path d='M{22 + 4 * 148 + 67},176 C{22 + 4 * 148 + 67},214 {22 + 2 * 148 + 67},214 {22 + 2 * 148 + 67},174' fill='none' stroke='{C['rose'][1]}' stroke-width='2' stroke-dasharray='5 4' marker-end='url(#ar)'/>" + text(22 + 3 * 148 + 67, 228, T('re-prioritize; stop projects that no longer pay off', 'repriorizar; parar projetos que não compensam mais', 'repriorizar; parar los proyectos que ya no compensan')[L], 10.5, 800, C['rose'][1])
    b += text(W / 2, 262, T('Balance the portfolio', 'Equilibre o portfólio', 'Equilibre el portafolio')[L], 13.5, 800, INK)
    mix = [('slate', T('Run the business', 'Manter o negócio', 'Mantener el negocio'), T('keep services working, comply, replace obsolete systems', 'manter os serviços, cumprir as normas, substituir o obsoleto', 'mantener los servicios, cumplir, sustituir lo obsoleto'), 0.55),
           ('blue', T('Grow the business', 'Crescer o negócio', 'Hacer crecer el negocio'), T('improve and expand what works', 'melhorar e ampliar o que funciona', 'mejorar y ampliar lo que funciona'), 0.3),
           ('violet', T('Transform the business', 'Transformar o negócio', 'Transformar el negocio'), T('new models and bets, higher risk', 'novos modelos e apostas, mais risco', 'nuevos modelos y apuestas, más riesgo'), 0.15)]
    x = 60
    for col, n, d, share in mix:
        w = 800 * share
        b += f"<rect x='{x}' y='278' width='{w}' height='44' fill='{C[col][0]}' stroke='{C[col][1]}' stroke-width='1.5'/>" + text(x + w / 2, 305 if share > 0.2 else 297, f'{n[L]} {share:.0%}', 11.5 if share > 0.2 else 10, 800, C[col][1] if col != 'slate' else INK, wrapn=60 if share > 0.2 else 18)
        b += text(x + w / 2, 342, d[L], 10, 700, INK, wrapn=int(w / 6.2))
        x += w
    b += text(W / 2, 386, T('An illustrative mix: each organization sets its own targets according to strategy and risk appetite.', 'Uma distribuição ilustrativa: cada organização define as suas metas conforme a estratégia e o apetite a risco.', 'Una distribución ilustrativa: cada organización fija sus metas según su estrategia y su apetito de riesgo.')[L], 11, 700, MUTED)
    b += text(W / 2, 410, T('Mandatory work (law, regulation, contracts) is funded first; the rest competes on value.', 'O trabalho obrigatório (leis, normas, contratos) é financiado primeiro; o resto compete pelo valor.', 'El trabajo obligatorio (leyes, normas, contratos) se financia primero; el resto compite por su valor.')[L], 11.5, 800, INK)
    return svg(W, H, b, title)


def v7_ch18_finance(L):
    title = T('Investment measures: NPV, IRR, ROI and payback', 'Medidas de investimento: VPL, TIR, ROI e payback', 'Medidas de inversión: VAN, TIR, ROI y payback')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    flows = [-2400, 500, 900, 900, 900, 900]
    x0, y0, w, h = 80, 70, 420, 260
    zero = y0 + h * 1800 / 4300
    sc = h / 4300
    b += f"<line x1='{x0}' y1='{zero}' x2='{x0 + w}' y2='{zero}' stroke='{INK}' stroke-width='1.4'/>"
    cum = 0
    pts = []
    for t, f in enumerate(flows):
        x = x0 + 20 + t * 68
        col = 'rose' if f < 0 else 'green'
        y = zero - f * sc if f > 0 else zero
        b += f"<rect x='{x}' y='{y:.1f}' width='34' height='{abs(f) * sc:.1f}' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(x + 17, (y - 6) if f > 0 else (zero + abs(f) * sc + 14), f'{f:+,}'.replace(',', '.' if L != 'en' else ','), 10, 800, C[col][1])
        b += text(x + 17, zero - 6 if f < 0 else zero + 16, T(f'year {t}', f'ano {t}', f'año {t}')[L], 9.5, 700, MUTED)
        cum += f
        pts.append((x + 17, zero - cum * sc))
    b += f"<path d='M{' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts)}' fill='none' stroke='{C['blue'][1]}' stroke-width='2.4'/>" + ''.join(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='4' fill='{C['blue'][1]}'/>" for px, py in pts)
    b += text(x0 + w - 10, pts[-1][1] - 10, T('cumulative', 'acumulado', 'acumulado')[L], 10.5, 800, C['blue'][1], anchor='end')
    b += text(x0 + w / 2, y0 + h + 30, T('Self-checkout in 40 stores, R$ thousands', 'Self-checkout em 40 lojas, R$ mil', 'Autoservicio de caja en 40 tiendas, miles de R$')[L], 11.5, 800, INK)
    defs = [('green', T('NPV (net present value)', 'VPL (valor presente líquido)', 'VAN (valor actual neto)'), T('sum of future cash flows discounted at the cost of capital, minus the investment. Positive = creates value. Here: R$ 487k at 12%.', 'soma dos fluxos de caixa futuros descontados ao custo de capital, menos o investimento. Positivo = gera valor. Aqui: R$ 487 mil a 12%.', 'suma de los flujos de caja futuros descontados al costo de capital, menos la inversión. Positivo = crea valor. Aquí: R$ 487.000 al 12%.')),
            ('blue', T('IRR (internal rate of return)', 'TIR (taxa interna de retorno)', 'TIR (tasa interna de retorno)'), T('the discount rate at which NPV = 0. Compare with the cost of capital. Here: 19.3%.', 'a taxa de desconto em que o VPL = 0. Compare com o custo de capital. Aqui: 19,3%.', 'la tasa de descuento con la que la VAN = 0. Compárela con el costo de capital. Aquí: 19,3%.')),
            ('violet', 'ROI', T('(total gains − investment) ÷ investment; simple, but ignores the timing of money. Here: 71%.', '(ganhos totais − investimento) ÷ investimento; simples, mas ignora o momento do dinheiro. Aqui: 71%.', '(ganancias totales − inversión) ÷ inversión; sencillo, pero ignora el momento del dinero. Aquí: 71%.')),
            ('amber', T('Payback period', 'Payback', 'Plazo de recuperación'), T('when the cumulative line crosses zero; ignores what comes after. Here: year 4.', 'quando a linha acumulada cruza o zero; ignora o que vem depois. Aqui: ano 4.', 'cuando la línea acumulada cruza el cero; ignora lo que viene después. Aquí: año 4.'))]
    for i, (col, n, d) in enumerate(defs):
        y = 60 + i * 86
        b += f"<rect x='530' y='{y}' width='370' height='76' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(546, y + 22, n[L] if not isinstance(n, str) else n, 12.5, 800, C[col][1], anchor='start') + text(546, y + 42, d[L], 10.2, 700, INK, anchor='start', wrapn=60)
    b += text(W / 2, 420, T('Use them together, with non-financial value and risk. Benefits must have an owner and be measured after delivery.', 'Use-as juntas, com o valor não financeiro e o risco. Os benefícios precisam de um dono e ser medidos depois da entrega.', 'Úselas juntas, con el valor no financiero y el riesgo. Los beneficios necesitan un responsable y medirse tras la entrega.')[L], 11, 800, INK)
    return svg(W, H, b, title)


def v7_ch18_threelines(L):
    title = T('The three lines model', 'O modelo das três linhas', 'El modelo de las tres líneas')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    b += box(30, 52, 860, 64, 'violet', 12) + text(W / 2, 78, T('Governing body (board, audit committee)', 'Órgão de governança (conselho, comitê de auditoria)', 'Órgano de gobierno (consejo, comité de auditoría)')[L], 13.5, 800, C['violet'][1]) + text(W / 2, 100, T('accountable to stakeholders; sets risk appetite; oversees', 'responde às partes interessadas; define o apetite a risco; supervisiona', 'rinde cuentas a los interesados; fija el apetito de riesgo; supervisa')[L], 11, 700, INK)
    b += f"<rect x='30' y='134' width='560' height='190' rx='12' fill='{C['blue'][0]}' stroke='{C['blue'][1]}' stroke-width='1.6'/>" + text(310, 156, T('Management', 'Gestão', 'Gestión')[L], 13.5, 800, C['blue'][1])
    b += f"<rect x='46' y='168' width='256' height='140' rx='10' fill='#ffffff' stroke='{C['blue'][1]}'/>" + text(174, 192, T('First line', 'Primeira linha', 'Primera línea')[L], 13, 800, C['blue'][1]) + text(174, 236, T('operations, IT, product teams: own and manage risks, run the controls every day', 'operação, TI, times de produto: donos dos riscos, executam os controles todo dia', 'operaciones, TI, equipos de producto: dueños de los riesgos, ejecutan los controles a diario')[L], 10.8, 700, INK, wrapn=34)
    b += f"<rect x='318' y='168' width='256' height='140' rx='10' fill='#ffffff' stroke='{C['blue'][1]}'/>" + text(446, 192, T('Second line', 'Segunda linha', 'Segunda línea')[L], 13, 800, C['blue'][1]) + text(446, 236, T('risk management, compliance, information security: expertise, policies, monitoring and challenge', 'gestão de riscos, conformidade, segurança da informação: conhecimento, políticas, monitoramento e questionamento', 'gestión de riesgos, cumplimiento, seguridad de la información: conocimiento, políticas, seguimiento y cuestionamiento')[L], 10.8, 700, INK, wrapn=34)
    b += f"<rect x='610' y='134' width='280' height='190' rx='12' fill='{C['amber'][0]}' stroke='{C['amber'][1]}' stroke-width='1.6'/>" + text(750, 160, T('Third line: internal audit', 'Terceira linha: auditoria interna', 'Tercera línea: auditoría interna')[L], 13, 800, C['amber'][1]) + text(750, 230, T('independent and objective assurance and advice on governance, risk management and controls; reports to the governing body', 'avaliação e consultoria independentes e objetivas sobre governança, riscos e controles; reporta ao órgão de governança', 'aseguramiento y asesoría independientes y objetivos sobre gobierno, riesgos y controles; informa al órgano de gobierno')[L], 10.8, 700, INK, wrapn=40)
    b += f"<line x1='310' y1='134' x2='310' y2='118' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/><line x1='750' y1='134' x2='750' y2='118' stroke='{INK}' stroke-width='1.6' marker-end='url(#ar)'/>"
    b += box(30, 340, 860, 70, 'slate', 12) + text(W / 2, 366, T('External assurance providers', 'Provedores externos de avaliação', 'Proveedores externos de aseguramiento')[L], 13, 800, INK) + text(W / 2, 390, T('external auditors, certification bodies (ISO 27001, PCI DSS assessors), regulators', 'auditores externos, organismos certificadores (ISO 27001, avaliadores PCI DSS), reguladores', 'auditores externos, organismos de certificación (ISO 27001, evaluadores PCI DSS), reguladores')[L], 11, 700, INK)
    return svg(W, H, b, title)


def v7_ch18_compliance(L):
    title = T('Compliance: from obligation to evidence', 'Conformidade: da obrigação à evidência', 'Cumplimiento: de la obligación a la evidencia')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    src = [('rose', T('Laws and regulations', 'Leis e regulamentações', 'Leyes y normativas'), T('LGPD, sector regulators, tax and accounting rules', 'LGPD, reguladores setoriais, regras fiscais e contábeis', 'LGPD, reguladores sectoriales, normas fiscales y contables')),
           ('amber', T('Contracts and industry standards', 'Contratos e padrões do setor', 'Contratos y estándares del sector'), T('PCI DSS for card payments, customer contracts', 'PCI DSS para pagamentos com cartão, contratos com clientes', 'PCI DSS para pagos con tarjeta, contratos con clientes')),
           ('blue', T('Voluntary frameworks', 'Frameworks voluntários', 'Marcos voluntarios'), T('ISO/IEC 27001 certification, COBIT, NIST CSF', 'certificação ISO/IEC 27001, COBIT, NIST CSF', 'certificación ISO/IEC 27001, COBIT, NIST CSF')),
           ('violet', T('Internal policies', 'Políticas internas', 'Políticas internas'), T('approved by leadership, based on risk appetite', 'aprovadas pela liderança, com base no apetite a risco', 'aprobadas por la dirección, según el apetito de riesgo'))]
    for i, (col, n, d) in enumerate(src):
        y = 54 + i * 62
        b += f"<rect x='30' y='{y}' width='300' height='54' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(44, y + 22, n[L], 12, 800, C[col][1], anchor='start') + text(44, y + 42, d[L], 10, 700, INK, anchor='start')
        b += arrow(330, y + 27, 370, 176)
    cyc = [T('Obligations', 'Obrigações', 'Obligaciones'), T('Risks', 'Riscos', 'Riesgos'), T('Controls', 'Controles', 'Controles'), T('Test and evidence', 'Teste e evidência', 'Prueba y evidencia'), T('Deficiencies and remediation', 'Deficiências e correção', 'Deficiencias y corrección'), T('Report', 'Relatar', 'Informar')]
    import math
    cx, cy, R = 560, 186, 120
    b += f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='none' stroke='{LINE}' stroke-width='8'/>"
    for i, c in enumerate(cyc):
        a = -math.pi / 2 + i * 2 * math.pi / 6
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        b += f"<rect x='{x - 62}' y='{y - 20}' width='124' height='40' rx='10' fill='{C['teal'][0]}' stroke='{C['teal'][1]}'/>" + text(x, y + 4, c[L], 10.5, 800, C['teal'][1], wrapn=18)
    b += text(cx, cy + 4, T('continuous', 'contínuo', 'continuo')[L], 12, 800, MUTED)
    kp = [('green', 'KPI', T('how well we perform: uptime, delivery on time, user satisfaction', 'quão bem desempenhamos: disponibilidade, entregas no prazo, satisfação', 'qué tal rendimos: disponibilidad, entregas a tiempo, satisfacción')),
          ('rose', 'KRI', T('early warning of rising risk: overdue patches, failed backups, overdue access reviews', 'alerta precoce de risco crescente: patches atrasados, backups com falha, revisões de acesso atrasadas', 'alerta temprana de un riesgo creciente: parches atrasados, copias fallidas, revisiones de acceso atrasadas'))]
    for i, (col, k, d) in enumerate(kp):
        y = 330 + i * 52
        b += f"<rect x='30' y='{y}' width='860' height='44' rx='10' fill='{C[col][0]}' stroke='{C[col][1]}'/>" + text(64, y + 28, k, 14, 800, C[col][1]) + text(104, y + 27, d[L], 11, 700, INK, anchor='start')
    b += text(820, 180, T('One control can satisfy', 'Um controle pode atender', 'Un control puede cubrir')[L], 11, 800, INK) + text(820, 198, T('several obligations:', 'várias obrigações:', 'varias obligaciones:')[L], 11, 800, INK) + text(820, 220, T('"test once, comply many"', '"testar uma vez, cumprir várias"', '"probar una vez, cumplir muchas"')[L], 11, 800, C['teal'][1], wrapn=20)
    return svg(W, H, b, title)


FIGS.update({'v7-ch18-govmgmt': v7_ch18_govmgmt, 'v7-ch18-portfolio': v7_ch18_portfolio, 'v7-ch18-finance': v7_ch18_finance, 'v7-ch18-threelines': v7_ch18_threelines, 'v7-ch18-compliance': v7_ch18_compliance})


# ---------------------------------------------------------------- Chapter 19: leading people and change
def v7_ch19_situational(L):
    title = T('Leadership styles: match the style to the person and the task', 'Estilos de liderança: ajuste o estilo à pessoa e à tarefa', 'Estilos de liderazgo: ajuste el estilo a la persona y la tarea')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    x0, y0, w, h = 90, 60, 440, 340
    q = [(0, 0, 'rose', T('Directing', 'Direcionar', 'Dirigir'), T('clear instructions, close follow-up; for someone new to the task but keen', 'instruções claras, acompanhamento próximo; para quem é novo na tarefa, mas está animado', 'instrucciones claras, seguimiento cercano; para quien es nuevo en la tarea, pero está motivado')),
         (1, 0, 'amber', T('Coaching', 'Orientar (coaching)', 'Orientar (coaching)'), T('explain decisions, ask for ideas, encourage; for someone learning who has lost confidence', 'explicar decisões, pedir ideias, encorajar; para quem está aprendendo e perdeu a confiança', 'explicar decisiones, pedir ideas, animar; para quien está aprendiendo y ha perdido confianza')),
         (1, 1, 'blue', T('Supporting', 'Apoiar', 'Apoyar'), T('listen, share decisions, remove obstacles; for someone capable but unsure', 'ouvir, compartilhar decisões, remover obstáculos; para quem é capaz, mas inseguro', 'escuchar, compartir decisiones, quitar obstáculos; para quien es capaz pero inseguro')),
         (0, 1, 'green', T('Delegating', 'Delegar', 'Delegar'), T('agree the goal, then step back; for someone capable and confident', 'combinar o objetivo e se afastar; para quem é capaz e confiante', 'acordar el objetivo y apartarse; para quien es capaz y seguro'))]
    for cx, cy, col, n, d in q:
        x, y = x0 + cx * w / 2, y0 + cy * h / 2
        b += box(x + 4, y + 4, w / 2 - 8, h / 2 - 8, col, 10) + text(x + w / 4, y + 34, n[L], 14, 800, C[col][1]) + text(x + w / 4, y + 70, d[L], 11, 700, INK, wrapn=30)
    b += arrow(x0 - 18, y0 + h, x0 - 18, y0) + arrow(x0, y0 + h + 18, x0 + w, y0 + h + 18)
    b += f"<text x='{x0 - 28}' y='{y0 + h / 2}' font-size='12' font-weight='700' fill='{MUTED}' text-anchor='middle' transform='rotate(-90 {x0 - 28} {y0 + h / 2})' {FONT}>{T('more direction', 'mais direção', 'más dirección')[L]}</text>"
    b += text(x0 + w / 2, y0 + h + 40, T('more support', 'mais apoio', 'más apoyo')[L], 12, 700, MUTED)
    styles = [('violet', T('Servant', 'Servidora', 'De servicio'), T('serves the team first: removes obstacles, grows people', 'serve o time primeiro: remove obstáculos, desenvolve pessoas', 'sirve primero al equipo: quita obstáculos, desarrolla personas')),
              ('teal', T('Transformational', 'Transformacional', 'Transformacional'), T('inspires with a vision, challenges and develops people', 'inspira com uma visão, desafia e desenvolve as pessoas', 'inspira con una visión, desafía y desarrolla a las personas')),
              ('slate', T('Transactional', 'Transacional', 'Transaccional'), T('clear goals, rewards and corrections', 'metas claras, recompensas e correções', 'metas claras, recompensas y correcciones')),
              ('blue', T('Participative', 'Participativa', 'Participativa'), T('decides with the team', 'decide junto com o time', 'decide con el equipo')),
              ('rose', T('Directive', 'Diretiva', 'Directiva'), T('decides alone; useful in a crisis', 'decide sozinho; útil numa crise', 'decide solo; útil en una crisis')),
              ('amber', T('Hands-off', 'Liberal (laissez-faire)', 'Liberal (laissez-faire)'), T('little direction; works only with experts', 'pouca direção; só funciona com especialistas', 'poca dirección; solo funciona con expertos'))]
    b += text(725, 66, T('Other common styles', 'Outros estilos comuns', 'Otros estilos comunes')[L], 13.5, 800, INK)
    for i, (col, n, d) in enumerate(styles):
        y = 80 + i * 60
        b += box(570, y, 320, 52, col, 10) + text(584, y + 21, n[L], 12, 800, C[col][1], anchor='start') + text(584, y + 40, d[L], 10, 700, INK, anchor='start')
    return svg(W, H, b, title)


def v7_ch19_tuckman(L):
    title = T('Stages of team development', 'Estágios de desenvolvimento de equipes', 'Etapas de desarrollo de los equipos')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    st = [('slate', T('Forming', 'Formação', 'Formación'), T('polite, unsure; roles unclear', 'educados, inseguros; papéis pouco claros', 'educados, inseguros; roles poco claros'), T('Leader: set goals, roles and ground rules', 'Líder: defina metas, papéis e regras', 'Líder: fije metas, roles y reglas')),
          ('rose', T('Storming', 'Conflito', 'Conflicto'), T('disagreements about work and ways of working', 'divergências sobre o trabalho e a forma de trabalhar', 'desacuerdos sobre el trabajo y la forma de trabajar'), T('Leader: surface conflict, coach, keep it about the work', 'Líder: traga o conflito à tona, oriente, foque no trabalho', 'Líder: saque el conflicto a la luz, oriente, céntrese en el trabajo')),
          ('amber', T('Norming', 'Normatização', 'Normalización'), T('agreed norms, trust grows', 'normas combinadas, a confiança cresce', 'normas acordadas, crece la confianza'), T('Leader: support, share decisions', 'Líder: apoie, compartilhe decisões', 'Líder: apoye, comparta decisiones')),
          ('green', T('Performing', 'Desempenho', 'Desempeño'), T('autonomous, high output, healthy debate', 'autônomos, alta produção, debate saudável', 'autónomos, alto rendimiento, debate sano'), T('Leader: delegate, develop people', 'Líder: delegue, desenvolva pessoas', 'Líder: delegue, desarrolle personas')),
          ('violet', T('Adjourning', 'Encerramento', 'Disolución'), T('work ends; team disbands or changes', 'o trabalho termina; o time se desfaz ou muda', 'el trabajo termina; el equipo se disuelve o cambia'), T('Leader: recognize, capture lessons', 'Líder: reconheça, registre lições', 'Líder: reconozca, registre lecciones'))]
    xs = [120, 290, 460, 630, 800]
    ys = [190, 230, 150, 85, 140]
    b += f"<line x1='60' y1='250' x2='880' y2='250' stroke='{LINE}' stroke-width='1.5'/>"
    b += f"<text x='40' y='160' font-size='12' font-weight='700' fill='{MUTED}' text-anchor='middle' transform='rotate(-90 40 160)' {FONT}>{T('team performance', 'desempenho do time', 'rendimiento del equipo')[L]}</text>"
    path = 'M60,195 C90,190 100,190 120,190 C200,190 220,232 290,230 C360,228 390,160 460,150 C540,138 570,86 630,85 C700,84 740,95 800,140 C830,162 850,175 880,180'
    b += f"<path d='{path}' fill='none' stroke='{C['blue'][1]}' stroke-width='4'/>"
    for x, y, (col, n, d, l) in zip(xs, ys, st):
        b += f"<circle cx='{x}' cy='{y}' r='8' fill='{C[col][1]}'/>"
        b += box(x - 80, 270, 160, 160, col, 10) + text(x, 296, n[L], 13.5, 800, C[col][1]) + text(x, 324, d[L], 10.5, 700, INK, wrapn=24) + text(x, 380, l[L], 10.5, 800, C[col][1], wrapn=24)
    b += text(W / 2, 62, T('Teams can fall back to storming when members, goals or leaders change', 'Times podem voltar ao conflito quando mudam membros, metas ou líderes', 'Los equipos pueden volver al conflicto cuando cambian miembros, metas o líderes')[L], 11.5, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch19_conflict(L):
    title = T('Five ways to handle conflict', 'Cinco formas de lidar com conflitos', 'Cinco formas de manejar los conflictos')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    x0, y0, w, h = 110, 60, 760, 350
    b += f"<rect x='{x0}' y='{y0}' width='{w}' height='{h}' fill='#ffffff' stroke='{LINE}' stroke-width='1.5'/>"
    b += f"<line x1='{x0 + w / 2}' y1='{y0}' x2='{x0 + w / 2}' y2='{y0 + h}' stroke='{LINE}' stroke-dasharray='5 5'/><line x1='{x0}' y1='{y0 + h / 2}' x2='{x0 + w}' y2='{y0 + h / 2}' stroke='{LINE}' stroke-dasharray='5 5'/>"
    m = [(0.22, 0.2, 'rose', T('Competing', 'Competir', 'Competir'), T('my way: for emergencies, safety and ethics', 'do meu jeito: para emergências, segurança e ética', 'a mi manera: para emergencias, seguridad y ética')),
         (0.78, 0.2, 'green', T('Collaborating', 'Colaborar', 'Colaborar'), T('find a solution that fully meets both needs: important issues, time available', 'achar uma solução que atenda os dois lados: temas importantes, com tempo', 'encontrar una solución que satisfaga a ambos: temas importantes, con tiempo')),
         (0.5, 0.5, 'amber', T('Compromising', 'Ceder em parte (acordo)', 'Transigir (acuerdo)'), T('each side gives something: quick, fair middle ground', 'cada lado cede algo: meio-termo rápido e justo', 'cada parte cede algo: punto medio rápido y justo')),
         (0.22, 0.8, 'slate', T('Avoiding', 'Evitar', 'Evitar'), T('postpone or step away: trivial issues, emotions too high', 'adiar ou se afastar: temas triviais, ânimos exaltados', 'aplazar o apartarse: temas triviales, ánimos exaltados')),
         (0.78, 0.8, 'blue', T('Accommodating', 'Acomodar', 'Complacer'), T('give way: when you are wrong or the relationship matters more', 'ceder: quando você está errado ou a relação importa mais', 'ceder: cuando usted se equivoca o la relación importa más'))]
    for fx, fy, col, n, d in m:
        x, y = x0 + fx * w, y0 + fy * h
        b += box(x - 130, y - 44, 260, 88, col, 12) + text(x, y - 18, n[L], 14, 800, C[col][1]) + text(x, y + 6, d[L], 10.5, 700, INK, wrapn=40)
    b += arrow(x0 - 20, y0 + h, x0 - 20, y0) + arrow(x0, y0 + h + 20, x0 + w, y0 + h + 20)
    b += f"<text x='{x0 - 34}' y='{y0 + h / 2}' font-size='12' font-weight='700' fill='{MUTED}' text-anchor='middle' transform='rotate(-90 {x0 - 34} {y0 + h / 2})' {FONT}>{T('assertiveness: my concerns', 'assertividade: meus interesses', 'asertividad: mis intereses')[L]}</text>"
    b += text(x0 + w / 2, y0 + h + 44, T('cooperativeness: their concerns', 'cooperação: interesses do outro', 'cooperación: intereses del otro')[L], 12, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch19_change(L):
    title = T('Three change models side by side', 'Três modelos de mudança lado a lado', 'Tres modelos de cambio lado a lado')[L]
    W, H = 920, 500; b = text(W / 2, 30, title, 19, 700)
    cols = [(30, 200, 'violet', T('Lewin', 'Lewin', 'Lewin'), T('three phases', 'três fases', 'tres fases')),
            (250, 380, 'blue', T('Kotter', 'Kotter', 'Kotter'), T('eight steps for leaders', 'oito passos para líderes', 'ocho pasos para líderes')),
            (650, 240, 'teal', 'ADKAR', T('five outcomes for each person', 'cinco resultados para cada pessoa', 'cinco resultados para cada persona'))]
    for x, w, col, n, d in cols:
        b += text(x + w / 2, 62, n if isinstance(n, str) else n[L], 15, 800, C[col][1]) + text(x + w / 2, 80, d[L], 11, 700, MUTED)
    lew = [(T('Unfreeze', 'Descongelar', 'Descongelar'), T('create the need for change', 'criar a necessidade de mudar', 'crear la necesidad de cambiar'), 96, 150),
           (T('Change', 'Mudar', 'Cambiar'), T('move to the new way, with support', 'passar para o novo jeito, com apoio', 'pasar a la nueva forma, con apoyo'), 254, 150),
           (T('Refreeze', 'Recongelar', 'Recongelar'), T('make the new way stick', 'fixar o novo jeito', 'consolidar la nueva forma'), 412, 70)]
    for n, d, y, hh in lew:
        b += box(30, y, 200, hh - 8, 'violet', 10) + text(130, y + hh / 2 - 12, n[L], 13, 800, C['violet'][1]) + text(130, y + hh / 2 + 8, d[L], 10.5, 700, INK, wrapn=24)
    kot = [T('Create a sense of urgency', 'Criar senso de urgência', 'Crear sentido de urgencia'), T('Build a guiding coalition', 'Formar uma coalizão de liderança', 'Formar una coalición que guíe'),
           T('Form a vision and strategy', 'Definir visão e estratégia', 'Definir visión y estrategia'), T('Communicate and enlist volunteers', 'Comunicar e engajar voluntários', 'Comunicar y sumar voluntarios'),
           T('Remove barriers to action', 'Remover barreiras à ação', 'Quitar barreras a la acción'), T('Generate short-term wins', 'Gerar vitórias de curto prazo', 'Generar victorias a corto plazo'),
           T('Keep up the momentum', 'Manter o ritmo', 'Mantener el impulso'), T('Anchor it in the culture', 'Ancorar na cultura', 'Anclarlo en la cultura')]
    grp = [(96, 142, 4)] * 4 + [(254, 142, 3)] * 3 + [(412, 62, 1)]
    for i, k in enumerate(kot):
        g0, gh, gn = grp[i]; j = i - (0 if i < 4 else 4 if i < 7 else 7)
        y = g0 + j * gh / gn + (gh / gn - 32) / 2
        b += box(250, y, 380, 32, 'blue', 9) + text(272, y + 21, str(i + 1), 13, 800, C['blue'][1]) + text(292, y + 21, k[L], 12, 700, INK, anchor='start')
    ad = [('A', T('Awareness of why', 'Consciência do porquê', 'Conciencia del porqué')), ('D', T('Desire to take part', 'Desejo de participar', 'Deseo de participar')),
          ('K', T('Knowledge of how', 'Conhecimento de como', 'Conocimiento de cómo')), ('A', T('Ability to do it', 'Habilidade para fazer', 'Habilidad para hacerlo')),
          ('R', T('Reinforcement to sustain it', 'Reforço para sustentar', 'Refuerzo para sostenerlo'))]
    for i, (k, d) in enumerate(ad):
        y = 96 + i * 76
        b += box(650, y, 240, 68, 'teal', 10) + text(682, y + 44, k, 26, 800, C['teal'][1]) + text(710, y + 39, d[L], 11.5, 700, INK, anchor='start', wrapn=22)
    return svg(W, H, b, title)


def v7_ch19_curve(L):
    title = T('The change curve: how people often react', 'A curva da mudança: como as pessoas costumam reagir', 'La curva del cambio: cómo suele reaccionar la gente')[L]
    W, H = 920, 440; b = text(W / 2, 30, title, 19, 700)
    b += f"<line x1='70' y1='270' x2='890' y2='270' stroke='{LINE}' stroke-width='1.5'/>" + arrow(70, 270, 70, 60)
    b += f"<text x='50' y='170' font-size='12' font-weight='700' fill='{MUTED}' text-anchor='middle' transform='rotate(-90 50 170)' {FONT}>{T('morale and performance', 'moral e desempenho', 'moral y rendimiento')[L]}</text>"
    b += text(880, 290, T('time', 'tempo', 'tiempo')[L], 12, 700, MUTED, anchor='end')
    path = 'M70,140 C120,140 140,120 170,130 C230,150 260,240 340,240 C420,240 450,200 520,170 C600,135 680,100 800,80 C840,74 870,72 890,72'
    b += f"<path d='{path}' fill='none' stroke='{C['blue'][1]}' stroke-width='4'/>"
    b += f"<line x1='90' y1='98' x2='90' y2='130' stroke='{C['rose'][1]}' stroke-width='2' marker-end='url(#ar)'/>" + text(90, 92, T('change announced', 'mudança anunciada', 'cambio anunciado')[L], 11, 800, C['rose'][1], anchor='start')
    ph = [(150, 'slate', T('Shock and denial', 'Choque e negação', 'Choque y negación'), T('Inform: explain why, what, when', 'Informe: explique por quê, o quê, quando', 'Informe: explique por qué, qué, cuándo')),
          (330, 'rose', T('Resistance and frustration', 'Resistência e frustração', 'Resistencia y frustración'), T('Listen and support: hear concerns, be honest', 'Ouça e apoie: escute as preocupações, seja honesto', 'Escuche y apoye: oiga las preocupaciones, sea honesto')),
          (530, 'amber', T('Exploration', 'Exploração', 'Exploración'), T('Involve and train: let people try the new way', 'Envolva e treine: deixe as pessoas testarem', 'Involucre y forme: deje que prueben la nueva forma')),
          (730, 'green', T('Commitment', 'Compromisso', 'Compromiso'), T('Celebrate and reinforce: recognize progress', 'Celebre e reforce: reconheça o progresso', 'Celebre y refuerce: reconozca el progreso'))]
    for x, col, n, d in ph:
        b += box(x - 85, 300, 170, 120, col, 10) + text(x, 326, n[L], 12.5, 800, C[col][1], wrapn=20) + text(x, 370, d[L], 10.5, 700, INK, wrapn=24)
    b += text(340, 262, T('the dip: support matters most here', 'o vale: o apoio é mais importante aqui', 'el valle: aquí el apoyo importa más')[L], 11, 800, C['rose'][1])
    return svg(W, H, b, title)


FIGS.update({'v7-ch19-situational': v7_ch19_situational, 'v7-ch19-tuckman': v7_ch19_tuckman, 'v7-ch19-conflict': v7_ch19_conflict, 'v7-ch19-change': v7_ch19_change, 'v7-ch19-curve': v7_ch19_curve})


# ---------------------------------------------------------------- Chapter 20: exams and careers
def v7_ch20_certmap(L):
    title = T('Volume 7 certification map', 'Mapa de certificações do Volume 7', 'Mapa de certificaciones del Volumen 7')[L]
    W, H = 920, 500; b = text(W / 2, 30, title, 19, 700)
    RY = [90, 242, 354]; RH = [146, 106, 106]
    cols = [('blue', T('Project management', 'Gerenciamento de projetos', 'Dirección de proyectos'), [['CompTIA Project+', 'CAPM (PMI)', 'PRINCE2 7 Foundation'], ['PRINCE2 7 Practitioner'], ['PMP (PMI)']]),
            ('green', T('Agile', 'Ágil', 'Ágil'), [['PSM I / PSPO I', 'CSM / CSPO'], ['SAFe', 'PSM II'], ['PMI-ACP', T('agile coach paths', 'trilhas de agile coach', 'rutas de agile coach')]]),
            ('amber', T('Service and governance', 'Serviços e governança', 'Servicios y gobierno'), [['ITIL Foundation', 'COBIT Foundation'], [T('ITIL advanced modules', 'módulos avançados do ITIL', 'módulos avanzados de ITIL')], ['CGEIT (ISACA)']]),
            ('violet', T('Architecture', 'Arquitetura', 'Arquitectura'), [['TOGAF Foundation', T('cloud architect associate', 'arquiteto de nuvem associado', 'arquitecto de nube asociado')], ['TOGAF Practitioner', 'AZ-305 / Google PCA'], [T('AWS SA Professional', 'AWS SA Professional', 'AWS SA Professional')]])]
    lv = [T('Entry', 'Inicial', 'Inicial'), T('Intermediate', 'Intermediário', 'Intermedio'), T('Advanced', 'Avançado', 'Avanzado')]
    x0, cw = 130, 190
    for j, n in enumerate(lv):
        y = RY[j]
        b += f"<rect x='20' y='{y}' width='880' height='{RH[j]}' rx='10' fill='{'#f8fafc' if j % 2 == 0 else '#ffffff'}' stroke='{LINE}'/>" + text(74, y + RH[j] / 2 + 4, n[L], 13, 800, MUTED)
    for i, (col, n, lvls) in enumerate(cols):
        x = x0 + i * cw
        b += text(x + cw / 2 - 5, 74, n[L], 13, 800, C[col][1])
        for j, items in enumerate(lvls):
            y = RY[j]
            for k, it in enumerate(items):
                s = it if isinstance(it, str) else it[L]
                yy = y + (RH[j] - len(items) * 46 + 8) / 2 + k * 46
                b += box(x, yy, cw - 10, 38, col, 9) + text(x + cw / 2 - 5, yy + 24, s, 11.5, 800, C[col][1])
    b += text(W / 2, 486, T('Entry certificates need no experience; advanced ones need years of experience and evidence', 'As certificações iniciais não exigem experiência; as avançadas exigem anos de experiência e comprovação', 'Las certificaciones iniciales no exigen experiencia; las avanzadas exigen años de experiencia y evidencias')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch20_paths(L):
    title = T('Career paths into delivery and architecture', 'Caminhos de carreira para entrega e arquitetura', 'Caminos profesionales hacia entrega y arquitectura')[L]
    W, H = 920, 470; b = text(W / 2, 30, title, 19, 700)
    src = [T('Service desk / support', 'Central de serviços / suporte', 'Centro de servicio / soporte'), T('Developer / tester', 'Desenvolvedor / testador', 'Desarrollador / tester'),
           T('Systems / cloud admin', 'Admin. de sistemas / nuvem', 'Admin. de sistemas / nube'), T('Business user / analyst', 'Usuário de negócio / analista', 'Usuario de negocio / analista')]
    mid = [('blue', T('Project coordinator', 'Coordenador de projetos', 'Coordinador de proyectos')), ('green', T('Scrum Master', 'Scrum Master', 'Scrum Master')),
           ('teal', T('Business analyst', 'Analista de negócios', 'Analista de negocio')), ('violet', T('Solution / cloud architect', 'Arquiteto de soluções / nuvem', 'Arquitecto de soluciones / nube'))]
    top = [('blue', T('Project / program manager', 'Gerente de projetos / programas', 'Gerente de proyectos / programas')), ('green', T('Agile coach / delivery manager', 'Agile coach / gerente de entrega', 'Agile coach / gerente de entrega')),
           ('amber', T('Product owner / product manager', 'Product owner / gerente de produto', 'Product owner / gerente de producto')), ('violet', T('Enterprise architect', 'Arquiteto corporativo', 'Arquitecto empresarial'))]
    b += text(130, 66, T('Start', 'Início', 'Inicio')[L], 13, 800, MUTED) + text(460, 66, T('Next step', 'Próximo passo', 'Siguiente paso')[L], 13, 800, MUTED) + text(790, 66, T('Later', 'Mais tarde', 'Más adelante')[L], 13, 800, MUTED)
    for i, s in enumerate(src):
        y = 84 + i * 92
        b += box(30, y, 200, 60, 'slate', 10) + text(130, y + 36, s[L], 12, 800, INK, wrapn=22)
    for i, (col, s) in enumerate(mid):
        y = 84 + i * 92
        b += box(360, y, 200, 60, col, 10) + text(460, y + 36, s[L], 12, 800, C[col][1], wrapn=22)
    for i, (col, s) in enumerate(top):
        y = 84 + i * 92
        b += box(690, y, 200, 60, col, 10) + text(790, y + 30, s[L], 12, 800, C[col][1], wrapn=20)
    links = [(0, 0), (0, 2), (1, 1), (1, 3), (2, 3), (2, 0), (3, 2)]
    for a, c in links:
        b += arrow(230, 114 + a * 92, 358, 114 + c * 92)
    links2 = [(0, 0), (1, 1), (2, 2), (3, 3), (1, 2)]
    for a, c in links2:
        b += arrow(560, 114 + a * 92, 688, 114 + c * 92)
    b += text(W / 2, 458, T('Paths are not fixed: many people move sideways, and architects and managers often return to hands-on roles', 'Os caminhos não são fixos: muitos mudam de lado, e arquitetos e gestores muitas vezes voltam a papéis práticos', 'Los caminos no son fijos: muchos se mueven de lado, y arquitectos y gestores a menudo vuelven a roles prácticos')[L], 11, 700, MUTED)
    return svg(W, H, b, title)


def v7_ch20_spacing(L):
    title = T('Spaced repetition beats cramming', 'A repetição espaçada vence o estudo de última hora', 'La repetición espaciada gana al estudio de última hora')[L]
    W, H = 920, 430; b = text(W / 2, 30, title, 19, 700)
    x0, y0, w, h = 90, 60, 780, 280
    import math
    b += f"<line x1='{x0}' y1='{y0 + h}' x2='{x0 + w}' y2='{y0 + h}' stroke='{LINE}' stroke-width='1.5'/><line x1='{x0}' y1='{y0}' x2='{x0}' y2='{y0 + h}' stroke='{LINE}' stroke-width='1.5'/>"
    for p in (25, 50, 75, 100):
        y = y0 + h - p / 100 * h
        b += f"<line x1='{x0}' y1='{y}' x2='{x0 + w}' y2='{y}' stroke='{LINE}' stroke-dasharray='3 5'/>" + text(x0 - 8, y + 4, f'{p}%', 10.5, 700, MUTED, anchor='end')
    days = 30
    X = lambda d: x0 + d / days * w
    Y = lambda r: y0 + h - r * h
    pts = ' '.join(f'{X(d / 4):.1f},{Y(math.exp(-(d / 4) / 4)):.1f}' for d in range(0, days * 4 + 1))
    b += f"<polyline points='{pts}' fill='none' stroke='{C['rose'][1]}' stroke-width='3' stroke-dasharray='7 5'/>"
    rev = [0, 1, 3, 7, 14, 30]
    stab = [1.5, 3, 6, 12, 25]
    pts = []
    for i in range(len(rev) - 1):
        a, c = rev[i], rev[i + 1]
        for k in range(0, 41):
            d = a + (c - a) * k / 40
            pts.append(f'{X(d):.1f},{Y(math.exp(-(d - a) / stab[i])):.1f}')
    b += f"<polyline points='{' '.join(pts)}' fill='none' stroke='{C['green'][1]}' stroke-width='3'/>"
    for d in rev[1:-1]:
        b += f"<line x1='{X(d)}' y1='{y0 + h}' x2='{X(d)}' y2='{y0}' stroke='{C['green'][1]}' stroke-opacity='0.35'/>" + text(X(d), y0 + h + 18, T(f'day {d}', f'dia {d}', f'día {d}')[L], 10.5, 800, C['green'][1])
    b += text(X(30), y0 + h + 18, T('day 30', 'dia 30', 'día 30')[L], 10.5, 700, MUTED)
    b += text(x0 + w / 2, y0 + h + 40, T('days after first study', 'dias depois do primeiro estudo', 'días después del primer estudio')[L], 12, 700, MUTED)
    b += f"<text x='40' y='{y0 + h / 2}' font-size='12' font-weight='700' fill='{MUTED}' text-anchor='middle' transform='rotate(-90 40 {y0 + h / 2})' {FONT}>{T('how much you remember', 'quanto você lembra', 'cuánto recuerda')[L]}</text>"
    b += f"<line x1='560' y1='402' x2='600' y2='402' stroke='{C['green'][1]}' stroke-width='3'/>" + text(608, 406, T('review at growing intervals', 'revisões em intervalos crescentes', 'repaso a intervalos crecientes')[L], 11.5, 800, C['green'][1], anchor='start')
    b += f"<line x1='200' y1='402' x2='240' y2='402' stroke='{C['rose'][1]}' stroke-width='3' stroke-dasharray='7 5'/>" + text(248, 406, T('study once, no review', 'estudar uma vez, sem revisão', 'estudiar una vez, sin repaso')[L], 11.5, 800, C['rose'][1], anchor='start')
    return svg(W, H, b, title)


def v7_ch20_scenario(L):
    title = T('Answering scenario questions', 'Respondendo a perguntas de cenário', 'Responder preguntas de escenario')[L]
    W, H = 920, 420; b = text(W / 2, 30, title, 19, 700)
    st = [('blue', T('1. Read the last line', '1. Leia a última linha', '1. Lea la última línea'), T('What exactly is asked: FIRST, NEXT, BEST, MOST likely?', 'O que exatamente se pede: PRIMEIRO, PRÓXIMO, MELHOR, MAIS provável?', '¿Qué se pide exactamente: PRIMERO, SIGUIENTE, MEJOR, MÁS probable?')),
          ('teal', T('2. Find the context', '2. Encontre o contexto', '2. Encuentre el contexto'), T('your role, the phase, the approach (predictive or agile), the constraint', 'o seu papel, a fase, a abordagem (preditiva ou ágil), a restrição', 'su rol, la fase, el enfoque (predictivo o ágil), la restricción')),
          ('amber', T('3. Eliminate', '3. Elimine', '3. Descarte'), T('remove answers that break the rules, skip steps or are out of your role', 'tire respostas que violam regras, pulam etapas ou fogem do seu papel', 'quite respuestas que rompen reglas, saltan pasos o no son de su rol')),
          ('green', T('4. Choose the best', '4. Escolha a melhor', '4. Elija la mejor'), T('often: analyze before acting, talk to people, follow the process', 'muitas vezes: analise antes de agir, converse com as pessoas, siga o processo', 'a menudo: analice antes de actuar, hable con las personas, siga el proceso')),
          ('violet', T('5. Flag and move on', '5. Marque e siga', '5. Marque y siga'), T('do not lose minutes; come back at the end', 'não perca minutos; volte no fim', 'no pierda minutos; vuelva al final'))]
    for i, (col, n, d) in enumerate(st):
        x = 30 + i * 176
        b += box(x, 70, 160, 200, col, 12) + text(x + 80, 100, n[L], 12.5, 800, C[col][1], wrapn=18) + text(x + 80, 150, d[L], 11, 700, INK, wrapn=22)
        if i < 4:
            b += arrow(x + 160, 170, x + 176, 170)
    b += box(30, 290, 860, 110, 'slate', 12) + text(W / 2, 316, T('Watch for traps', 'Cuidado com as armadilhas', 'Cuidado con las trampas')[L], 13, 800, INK)
    tr = T('"escalate to the sponsor" before trying to solve it  ·  "fire the person"  ·  "add more people" to a late project  ·  answers that are true but do not answer the question  ·  absolute words: always, never',
           '"escalar ao patrocinador" antes de tentar resolver  ·  "demitir a pessoa"  ·  "colocar mais gente" num projeto atrasado  ·  respostas verdadeiras que não respondem à pergunta  ·  palavras absolutas: sempre, nunca',
           '"escalar al patrocinador" antes de intentar resolverlo  ·  "despedir a la persona"  ·  "añadir más gente" a un proyecto retrasado  ·  respuestas ciertas que no responden a la pregunta  ·  palabras absolutas: siempre, nunca')
    b += text(W / 2, 346, tr[L], 11.5, 700, INK, wrapn=110)
    return svg(W, H, b, title)


def v7_ch20_tshape(L):
    title = T('T-shaped professional: broad base, deep specialty', 'Profissional em T: base ampla, especialidade profunda', 'Profesional en T: base amplia, especialidad profunda')[L]
    W, H = 920, 450; b = text(W / 2, 30, title, 19, 700)
    br = [T('Communication', 'Comunicação', 'Comunicación'), T('Business and finance', 'Negócio e finanças', 'Negocio y finanzas'), T('Security', 'Segurança', 'Seguridad'),
          T('Cloud and infrastructure', 'Nuvem e infraestrutura', 'Nube e infraestructura'), T('Data', 'Dados', 'Datos'), T('Agile and delivery', 'Ágil e entrega', 'Ágil y entrega'), T('Leading people', 'Liderar pessoas', 'Liderar personas')]
    bw = 860 / len(br)
    for i, s in enumerate(br):
        x = 30 + i * bw
        b += box(x + 3, 60, bw - 6, 70, 'blue', 8) + text(x + bw / 2, 100, s[L], 11.5, 800, C['blue'][1], wrapn=14)
    b += box(370, 140, 180, 220, 'violet', 10)
    dp = [T('Solution architecture', 'Arquitetura de soluções', 'Arquitectura de soluciones'), T('trade-offs and ADRs', 'trade-offs e ADRs', 'compromisos y ADR'), T('cloud design patterns', 'padrões de nuvem', 'patrones de nube'), T('cost and resilience', 'custo e resiliência', 'costo y resiliencia'), T('certification + projects', 'certificação + projetos', 'certificación + proyectos')]
    for i, s in enumerate(dp):
        b += text(460, 172 + i * 38, s[L], 12.5 if i == 0 else 11.5, 800 if i == 0 else 700, C['violet'][1] if i == 0 else INK)
    b += text(160, 200, T('Breadth: enough to talk', 'Amplitude: o suficiente para', 'Amplitud: lo suficiente para')[L], 12, 800, C['blue'][1]) + text(160, 220, T('with every specialist', 'conversar com todo especialista', 'hablar con cada especialista')[L], 12, 800, C['blue'][1])
    b += text(760, 200, T('Depth: where you are', 'Profundidade: onde você', 'Profundidad: donde usted')[L], 12, 800, C['violet'][1]) + text(760, 220, T('the person people call', 'é a pessoa que chamam', 'es a quien llaman')[L], 12, 800, C['violet'][1])
    b += box(30, 380, 860, 54, 'green', 10) + text(W / 2, 404, T('Evidence portfolio: decision records, diagrams, a business case, a postmortem, a demo, certifications', 'Portfólio de evidências: registros de decisão, diagramas, um caso de negócio, um post-mortem, uma demo, certificações', 'Portafolio de evidencias: registros de decisión, diagramas, un caso de negocio, un post mortem, una demo, certificaciones')[L], 12, 800, C['green'][1]) + text(W / 2, 424, T('with confidential data removed', 'sem dados confidenciais', 'sin datos confidenciales')[L], 11, 700, INK)
    return svg(W, H, b, title)


FIGS.update({'v7-ch20-certmap': v7_ch20_certmap, 'v7-ch20-paths': v7_ch20_paths, 'v7-ch20-spacing': v7_ch20_spacing, 'v7-ch20-scenario': v7_ch20_scenario, 'v7-ch20-tshape': v7_ch20_tshape})
