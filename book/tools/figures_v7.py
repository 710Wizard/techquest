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
             ('amber', T('Stakeholders', 'Partes interessadas', 'Interesados'), T('identify, analyse,\nplan engagement', 'identificar, analisar,\nplanejar o engajamento', 'identificar, analizar,\nplanificar la implicación')),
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
    pts = [(5, 5, T('Directors', 'Diretores', 'Directores')), (3.4, 5, T('Teachers', 'Professores', 'Profesores')), (2, 4, T('Parents', 'Pais', 'Padres')),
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
    b += box(330, 50, 260, 46, 'slate', 10) + text(460, 79, T('1 Distribution centre IT', '1 TI do centro de distribuição', '1 TI del centro de distribución')[L], 13, 800, C['slate'][1])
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
