/* v11 TechQuest Course: the textbook is the core of the course.
   Syllabus (outcomes, schedule, grading, certificate rules), 19 units (one per chapter of Volume 1):
   full chapter reader with figures and a Listen mode, 30 review questions with answers, a topic practice quiz,
   matching hands-on labs and app lessons, progress and a gradebook.
   Chapters are loaded from book/vol1/<lang>/chNN.json (made by book/tools/app_book.py). */
(function () {
  const TL = window.TQ_L;
  let VOL = 'vol1';
  const T = {
    course: TL(`Course|Curso|Curso`),
    title: TL(`IT Support Specialist|Especialista em Suporte de TI|Especialista en Soporte de TI`),
    sub: TL(`Volume 1 · IT Foundations and Support · prepares for CompTIA A+ Core 1 (220-1201) and Core 2 (220-1202)|Volume 1 · Fundamentos de TI e Suporte · prepara para CompTIA A+ Core 1 (220-1201) e Core 2 (220-1202)|Volumen 1 · Fundamentos de TI y Soporte · prepara para CompTIA A+ Core 1 (220-1201) y Core 2 (220-1202)`),
    intro: TL(`A complete course, from how a computer works to your first IT job. Each unit is a full textbook chapter you can read or listen to, with figures, real cases, hands-on labs, review questions and a graded quiz.|Um curso completo, de como o computador funciona até o seu primeiro emprego em TI. Cada unidade é um capítulo inteiro do livro, para ler ou ouvir, com figuras, casos reais, laboratórios práticos, questões de revisão e um quiz com nota.|Un curso completo, desde cómo funciona una computadora hasta tu primer empleo en TI. Cada unidad es un capítulo completo del libro, para leer o escuchar, con figuras, casos reales, laboratorios prácticos, preguntas de repaso y un cuestionario con nota.`),
    units: TL(`chapters|capítulos|capítulos`), hours: TL(`hours of reading|horas de leitura|horas de lectura`), labs: TL(`hands-on labs|laboratórios práticos|laboratorios prácticos`), exams: TL(`practice exams|simulados|exámenes de práctica`),
    yourProg: TL(`Your progress|Seu progresso|Tu progreso`), grade: TL(`Current grade|Nota atual|Nota actual`), unitsDone: TL(`units complete|unidades concluídas|unidades completadas`),
    contNext: TL(`Continue|Continuar|Continuar`), start: TL(`Start unit 1|Começar a unidade 1|Empezar la unidad 1`),
    outcomesH: TL(`What you will be able to do|O que você vai saber fazer|Lo que podrás hacer`),
    outcomes: [
      TL(`Identify, install, upgrade and troubleshoot PC, laptop, mobile and printer hardware.|Identificar, instalar, atualizar e diagnosticar hardware de PCs, notebooks, celulares e impressoras.|Identificar, instalar, actualizar y diagnosticar hardware de PC, portátiles, móviles e impresoras.`),
      TL(`Install, configure, secure and repair Windows 11, and support macOS and Linux users.|Instalar, configurar, proteger e reparar o Windows 11, e dar suporte a usuários de macOS e Linux.|Instalar, configurar, proteger y reparar Windows 11, y dar soporte a usuarios de macOS y Linux.`),
      TL(`Use the command line and PowerShell to diagnose problems and automate routine work.|Usar a linha de comando e o PowerShell para diagnosticar problemas e automatizar tarefas.|Usar la línea de comandos y PowerShell para diagnosticar problemas y automatizar tareas.`),
      TL(`Set up and troubleshoot small networks, Wi-Fi, IP addressing and DNS.|Montar e diagnosticar redes pequenas, Wi-Fi, endereçamento IP e DNS.|Montar y diagnosticar redes pequeñas, Wi-Fi, direccionamiento IP y DNS.`),
      TL(`Protect endpoints and users: accounts, MFA, encryption, malware removal and safe practices.|Proteger dispositivos e usuários: contas, MFA, criptografia, remoção de malware e boas práticas.|Proteger dispositivos y usuarios: cuentas, MFA, cifrado, eliminación de malware y buenas prácticas.`),
      TL(`Explain virtualization and cloud services and create virtual machines.|Explicar virtualização e serviços de nuvem e criar máquinas virtuais.|Explicar la virtualización y los servicios en la nube y crear máquinas virtuales.`),
      TL(`Work a service desk: tickets, documentation, change management, safety and customer care.|Trabalhar numa central de serviços: chamados, documentação, gestão de mudanças, segurança e atendimento.|Trabajar en una mesa de servicio: tickets, documentación, gestión de cambios, seguridad y atención al cliente.`),
      TL(`Sit the CompTIA A+ Core 1 and Core 2 exams with confidence and apply for help desk and desktop support jobs.|Fazer as provas CompTIA A+ Core 1 e Core 2 com confiança e se candidatar a vagas de help desk e suporte.|Presentar los exámenes CompTIA A+ Core 1 y Core 2 con confianza y postularte a empleos de mesa de ayuda y soporte.`)],
    howH: TL(`How each unit works|Como cada unidade funciona|Cómo funciona cada unidad`),
    how: [
      TL(`Read or listen: the full chapter, with figures, real cases, exam tips and "Try it" exercises.|Ler ou ouvir: o capítulo inteiro, com figuras, casos reais, dicas de prova e exercícios "Mão na massa".|Leer o escuchar: el capítulo completo, con figuras, casos reales, consejos de examen y ejercicios "Manos a la obra".`),
      TL(`Review: 30 questions. Answer in your head or on paper, then check the model answer.|Revisão: 30 questões. Responda de cabeça ou no papel e confira a resposta modelo.|Repaso: 30 preguntas. Responde mentalmente o en papel y revisa la respuesta modelo.`),
      TL(`Quiz: exam-style multiple-choice questions on the unit, with an explanation for every option. Pass with 70%.|Quiz: questões de múltipla escolha no estilo da prova, com explicação de cada opção. Aprovação com 70%.|Cuestionario: preguntas de opción múltiple estilo examen, con explicación de cada opción. Se aprueba con 70%.`),
      TL(`Practice: hands-on labs and short app lessons on the same topics.|Prática: laboratórios e lições curtas do app sobre os mesmos temas.|Práctica: laboratorios y lecciones cortas de la app sobre los mismos temas.`)],
    schedH: TL(`Suggested 12-week schedule|Cronograma sugerido de 12 semanas|Calendario sugerido de 12 semanas`),
    schedP: TL(`About 6–8 hours a week. Go faster or slower as you like; your progress is saved on this device.|Cerca de 6–8 horas por semana. Vá mais rápido ou mais devagar; seu progresso fica salvo neste aparelho.|Unas 6–8 horas por semana. Ve más rápido o más lento; tu progreso se guarda en este dispositivo.`),
    week: TL(`Week|Semana|Semana`), finalWeek: TL(`Final review and both practice exams|Revisão final e os dois simulados|Repaso final y los dos exámenes de práctica`),
    gradingH: TL(`Grading|Avaliação|Evaluación`),
    gRead: TL(`Reading (each chapter read to the end)|Leitura (cada capítulo lido até o fim)|Lectura (cada capítulo leído hasta el final)`),
    gRev: TL(`Review questions (marked "I got it")|Questões de revisão (marcadas "Acertei")|Preguntas de repaso (marcadas "Acerté")`),
    gQuiz: TL(`Unit quizzes (best score)|Quizzes das unidades (melhor nota)|Cuestionarios de las unidades (mejor nota)`),
    gLab: TL(`Hands-on labs|Laboratórios práticos|Laboratorios prácticos`),
    gExam: TL(`A+ practice exams (best Core 1 and Core 2)|Simulados A+ (melhor Core 1 e Core 2)|Exámenes de práctica A+ (mejor Core 1 y Core 2)`),
    certH: TL(`Course certificate|Certificado do curso|Certificado del curso`),
    certP: TL(`Complete all 19 units and pass both A+ practice exams (Core 1: 675, Core 2: 700 on the 100–900 scale) to earn the TechQuest IT Support Specialist certificate. It shows what you studied; the official A+ certification is awarded by CompTIA after you pass its exams at a test center or online.|Conclua as 19 unidades e passe nos dois simulados A+ (Core 1: 675, Core 2: 700 na escala de 100–900) para ganhar o certificado TechQuest Especialista em Suporte de TI. Ele mostra o que você estudou; a certificação oficial A+ é dada pela CompTIA depois que você passa nas provas dela, num centro de testes ou online.|Completa las 19 unidades y aprueba los dos exámenes de práctica A+ (Core 1: 675, Core 2: 700 en la escala de 100–900) para obtener el certificado TechQuest Especialista en Soporte de TI. Muestra lo que estudiaste; la certificación oficial A+ la otorga CompTIA cuando apruebas sus exámenes en un centro de pruebas o en línea.`),
    examsBtn: TL(`Open the A+ practice exams|Abrir os simulados A+|Abrir los exámenes de práctica A+`), best: TL(`best|melhor|mejor`), notYet: TL(`not taken yet|ainda não feito|aún no presentado`),
    unitsH: TL(`Chapters|Capítulos|Capítulos`), unit: TL(`Chapter|Capítulo|Capítulo`), min: TL(`min|min|min`),
    writing: TL(`Coming soon|Em breve|Próximamente`), soon: TL(`This chapter is coming soon.|Este capítulo estará disponível em breve.|Este capítulo estará disponible próximamente.`),
    gbH: TL(`Gradebook|Boletim|Calificaciones`), read: TL(`Read|Leitura|Lectura`), review: TL(`Review|Revisão|Repaso`), quiz: TL(`Quiz|Quiz|Cuestionario`), practice: TL(`Practice|Prática|Práctica`), status: TL(`Status|Situação|Estado`),
    done: TL(`Complete|Concluída|Completada`), inprog: TL(`In progress|Em andamento|En curso`), todo: TL(`Not started|Não iniciada|Sin empezar`),
    libraryH: TL(`TechQuest Library|Biblioteca TechQuest|Biblioteca TechQuest`), libraryP: TL(`This course is Volume 1 of the TechQuest Library. The library also includes Networking, Security, Cloud, Linux and Virtualization, Modern Device Management, IT Service Management and Operations, and Architecture, Delivery and Project Leadership.|Este curso é o Volume 1 da Biblioteca TechQuest. A biblioteca também inclui Redes, Segurança, Nuvem, Linux e Virtualização, Gerenciamento Moderno de Dispositivos, Gestão de Serviços de TI e Operações, e Arquitetura, Entrega e Liderança de Projetos.|Este curso es el Volumen 1 de la Biblioteca TechQuest. La biblioteca también incluye Redes, Seguridad, Nube, Linux y Virtualización, Gestión Moderna de Dispositivos, Gestión de Servicios de TI y Operaciones, y Arquitectura, Entrega y Liderazgo de Proyectos.`),
    // unit page
    tabRead: TL(`Read & listen|Ler e ouvir|Leer y escuchar`), tabRev: TL(`Review questions|Questões de revisão|Preguntas de repaso`), tabQuiz: TL(`Quiz|Quiz|Cuestionario`), tabPrac: TL(`Labs & lessons|Laboratórios e lições|Laboratorios y lecciones`),
    listen: TL(`Listen|Ouvir|Escuchar`), pause: TL(`Pause|Pausar|Pausar`), contents: TL(`Sections|Seções|Índice`), size: TL(`Text size|Tamanho do texto|Tamaño del texto`), speed: TL(`Speed|Velocidade|Velocidad`),
    listenHint: TL(`Listening starts at the part of the page you are looking at. Tap a paragraph to start there.|A leitura começa na parte da página que você está vendo. Toque num parágrafo para começar dali.|La lectura empieza en la parte de la página que estás viendo. Toca un párrafo para empezar ahí.`),
    loading: TL(`Opening the chapter…|Abrindo o capítulo…|Abriendo el capítulo…`),
    offline: TL(`The textbook opens on the TechQuest website. Connect to the internet and open techquest.jameslesesnects.workers.dev (chapters you have opened before also work offline).|O livro abre no site do TechQuest. Conecte-se à internet e abra techquest.jameslesesnects.workers.dev (capítulos já abertos também funcionam offline).|El libro se abre en el sitio de TechQuest. Conéctate a internet y abre techquest.jameslesesnects.workers.dev (los capítulos que ya abriste también funcionan sin conexión).`),
    otherLang: TL(`This chapter isn't available in your language yet, so it opens in English.|Este capítulo ainda não está no seu idioma, então abre em inglês.|Este capítulo aún no está en tu idioma, así que se abre en inglés.`),
    endRead: TL(`End of the chapter. Next: check yourself with the review questions.|Fim do capítulo. A seguir: teste-se com as questões de revisão.|Fin del capítulo. Siguiente: ponte a prueba con las preguntas de repaso.`),
    revP: TL(`Answer each question in your head or on paper first. Then show the model answer and mark yourself honestly.|Responda cada questão de cabeça ou no papel primeiro. Depois mostre a resposta modelo e marque-se com honestidade.|Responde cada pregunta mentalmente o en papel primero. Luego muestra la respuesta modelo y califícate con honestidad.`),
    show: TL(`Show answer|Mostrar resposta|Mostrar respuesta`), got: TL(`I got it|Acertei|Acerté`), miss: TL(`Review again|Revisar de novo|Repasar otra vez`), answer: TL(`Answer|Resposta|Respuesta`),
    revScore: TL(`marked "I got it"|marcadas "Acertei"|marcadas "Acerté"`), revAgain: TL(`Show only the ones to review|Mostrar só as que preciso revisar|Mostrar solo las que debo repasar`), revAll: TL(`Show all|Mostrar todas|Mostrar todas`),
    quizP: TL(`Exam-style questions on this unit's topics. Each option has an explanation. Pass mark: 70%.|Questões no estilo da prova sobre os temas desta unidade. Cada opção tem explicação. Nota mínima: 70%.|Preguntas estilo examen sobre los temas de esta unidad. Cada opción tiene explicación. Nota mínima: 70%.`),
    quizStart: TL(`Start the quiz|Começar o quiz|Empezar el cuestionario`), qOf: TL(`of|de|de`), next: TL(`Next|Próxima|Siguiente`), finish: TL(`See my result|Ver meu resultado|Ver mi resultado`),
    right: TL(`Correct.|Certo.|Correcto.`), wrong: TL(`Not quite.|Quase.|Casi.`), passed: TL(`Passed!|Aprovado!|¡Aprobado!`), failed: TL(`Not yet: review the chapter sections you missed and try again.|Ainda não: revise as seções do capítulo que você errou e tente de novo.|Aún no: repasa las secciones del capítulo que fallaste e inténtalo otra vez.`),
    again: TL(`Try again with new questions|Tentar de novo com outras questões|Intentar otra vez con otras preguntas`), bestScore: TL(`Best score|Melhor nota|Mejor nota`),
    labsH: TL(`Hands-on labs|Laboratórios práticos|Laboratorios prácticos`), lessonsH: TL(`Short app lessons on this unit (video, cards and mini-quiz)|Lições curtas do app sobre esta unidade (vídeo, cartões e mini-quiz)|Lecciones cortas de la app sobre esta unidad (video, tarjetas y mini-cuestionario)`),
    checklist: TL(`To complete this chapter|Para concluir este capítulo|Para completar este capítulo`),
    ckRead: TL(`Read or listen to the chapter to the end|Ler ou ouvir o capítulo até o fim|Leer o escuchar el capítulo hasta el final`), ckRev: TL(`Go through all review questions (70% "I got it")|Passar por todas as questões de revisão (70% "Acertei")|Repasar todas las preguntas (70% "Acerté")`), ckQuiz: TL(`Pass the unit quiz (70%)|Passar no quiz da unidade (70%)|Aprobar el cuestionario de la unidad (70%)`),
    unitDone: TL(`Unit complete!|Unidade concluída!|¡Unidad completada!`), nextUnit: TL(`Next unit|Próxima unidade|Siguiente unidad`), prevUnit: TL(`Previous unit|Unidade anterior|Unidad anterior`),
    fullCh: TL(`Full textbook chapter|Capítulo completo do livro|Capítulo completo del libro`),
  };

  // Unit map: app lessons, labs and question-bank filters for each chapter of Volume 1
  const UNITS1 = [
    { mods: ['hw1', 'hw2', 'st1'], labs: ['code'], doms: ['tp:1', 'tp:2', 'c1:3'], kw: /cpu|processor|ram|memory|binary|bit|byte|input|output|storage|motherboard|firmware|computer/i },
    { mods: ['hw2', 'hw10', 'hw4'], labs: ['drive', 'rma'], doms: ['c1:3', 'c1:5'], kw: /motherboard|cpu|processor|ram|ddr|dimm|memory|bios|uefi|socket|chipset|pcie|xmp|ecc|tpm|cache/i },
    { mods: ['st2', 'st5', 'hw12', 'st3'], labs: ['drive'], doms: ['c1:3', 'c1:5'], kw: /ssd|hdd|nvme|sata|m\.2|raid|drive|disk|partition|storage|smart|backup|gpt|mbr/i },
    { mods: ['hw8', 'hw5'], labs: ['rma'], doms: ['c1:3', 'c1:5', 'c2:4'], kw: /power|psu|watt|volt|ups|surge|cool|thermal|fan|heat|build|esd|overheat/i },
    { mods: ['hw3', 'hw9'], labs: ['drive'], doms: ['c1:3', 'c1:5'], kw: /monitor|display|hdmi|displayport|usb|thunderbolt|port|cable|connector|projector|keyboard|mouse|bluetooth|kvm|webcam|resolution/i },
    { mods: ['hw7', 'hw13', 'hd3'], labs: ['phone', 'mdm'], doms: ['c1:1', 'c1:5', 'c2:3'], kw: /laptop|mobile|phone|tablet|battery|android|ios|iphone|mdm|sim|bluetooth|nfc|touch|sync|hotspot/i },
    { mods: ['hw6', 'hw11', 'prn1'], labs: ['printer', 'drive'], doms: ['c1:3', 'c1:5'], kw: /print|toner|laser|inkjet|thermal|fuser|spool|scanner|duplex|tray|drum/i },
    { mods: ['os1', 'os2', 'osw', 'os5', 'os6'], labs: ['win'], doms: ['c2:1', 'c2:3'], kw: /windows|edition|install|upgrade|control panel|settings|task manager|registry|user account|bitlocker|update|recovery|boot|domain|workgroup|ntfs/i },
    { mods: ['cd1', 'os6', 'lx3'], labs: ['linux', 'code'], doms: ['c2:1', 'c2:4'], kw: /command|cmd|powershell|ipconfig|ping|chkdsk|sfc|dism|gpupdate|robocopy|script|netstat|tracert|nslookup|\.ps1|\.bat/i },
    { mods: ['os3', 'os4', 'os7', 'sup5'], labs: ['mac', 'linux', 'sandbox'], doms: ['c2:1'], kw: /macos|mac |linux|finder|time machine|filevault|terminal|sudo|chmod|apt|grep|ls |keychain|spotlight|ext4|apfs/i },
    { mods: ['cl1', 'cl2', 'cl9', 'vz1'], labs: ['vm', 'azure', 'cloudops'], doms: ['c1:4'], kw: /virtual|hypervisor|vm |cloud|saas|paas|iaas|container|vdi|sandbox|elastic|tenant/i },
    { mods: ['net1', 'net2', 'net3', 'net7', 'net17'], labs: ['net', 'soho', 'ntool'], doms: ['c1:2'], kw: /network|ip|dns|dhcp|router|switch|wi-?fi|wireless|port|tcp|udp|subnet|gateway|ethernet|vlan|802\.11|nat/i },
    { mods: ['sec1', 'sec2', 'sec8', 'sec10', 'sec6'], labs: ['crypto', 'logs', 'entra'], doms: ['c2:2'], kw: /malware|virus|ransomware|phishing|password|mfa|encrypt|firewall|antivirus|defender|bitlocker|social engineering|permission|uac|secure/i },
    { mods: ['hd1', 'hd2', 'hw12'], labs: ['desk', 'rma'], doms: ['c1:5'], kw: /troubleshoot|symptom|beep|post|no power|overheat|noise|crash|dead|failure|intermittent|smart|diagnos/i },
    { mods: ['hd3', 'os5', 'sec8'], labs: ['win', 'phone'], doms: ['c2:3'], kw: /troubleshoot|slow|crash|bsod|boot|app|malware|update|profile|safe mode|restore|mobile|freez|error/i },
    { mods: ['job1', 'job2', 'job3', 'hd4', 'itsm1'], labs: ['desk', 'itsm'], doms: ['c2:4'], kw: /ticket|document|change|customer|communicat|incident|sla|knowledge|escalat|professional/i },
    { mods: ['itam1', 'sup4', 'srv9', 'sec9'], labs: ['rma', 'itsm'], doms: ['c2:4'], kw: /asset|licens|eula|disposal|recycl|safety|esd|msds|sds|environment|privacy|pii|backup|policy|ups/i },
    { mods: ['job4', 'job5', 'job6'], labs: ['desk'], doms: ['c1:1', 'c1:2', 'c1:3', 'c1:4', 'c1:5', 'c2:1', 'c2:2', 'c2:3', 'c2:4'], kw: /./ },
    { mods: ['os8', 'os1', 'os3', 'os4'], labs: ['linux', 'win', 'mac'], doms: ['c2:1'], kw: /unix|linux|kernel|distribution|distro|windows|macos|mac os|ios|android|chromeos|ms-dos|dos|end of life|eol|end of support|legacy|lifecycle|version|bsd|posix/i },
  ];
  const TITLES1 = [
    `How a computer works|Como um computador funciona|Cómo funciona un ordenador`, `Motherboards, processors and memory|Placas-mãe, processadores e memória|Placas base, procesadores y memoria`, `Storage|Armazenamento|Almacenamiento`, `Power, cooling and building a PC|Energia, refrigeração e montagem de PC|Energía, refrigeración y montaje de PC`, `Displays, peripherals and ports|Monitores, periféricos e portas|Pantallas, periféricos y puertos`, `Laptops and mobile devices|Notebooks e dispositivos móveis|Portátiles y dispositivos móviles`, `Printers and multifunction devices|Impressoras e multifuncionais|Impresoras y multifunción`, `Windows 11|Windows 11|Windows 11`, `Command line and PowerShell|Linha de comando e PowerShell|Línea de comandos y PowerShell`, `macOS and Linux|macOS e Linux|macOS y Linux`, `Virtualization and cloud basics|Virtualização e noções de nuvem|Virtualización y nociones de nube`, `Networking essentials|Fundamentos de redes|Fundamentos de redes`, `Endpoint security|Segurança de dispositivos|Seguridad de dispositivos`, `Troubleshooting method and hardware|Método de diagnóstico e hardware|Método de diagnóstico y hardware`, `Software, OS and mobile troubleshooting|Diagnóstico de software, SO e celulares|Diagnóstico de software, SO y móviles`, `The service desk|A central de serviços|La mesa de servicio`, `Assets, licensing, safety and environment|Ativos, licenças, segurança e meio ambiente|Activos, licencias, seguridad y medio ambiente`, `Your career and the A+ exams|Sua carreira e as provas A+|Tu carrera y los exámenes A+`, `Operating systems through history|Sistemas operacionais ao longo da história|Los sistemas operativos a través de la historia`].map(TL);
  const SCHED = [[1, 2], [3], [4, 5], [6, 7], [8], [9], [10, 11], [12], [13], [14, 15], [16, 17], [18, 19]];
  const PASSMARK = { c1: 675, c2: 700 };

  // ---------- Volume 2: Networking (Network+ N10-009 and CCNA) ----------
  const NP = ['n:1', 'n:2', 'n:3', 'n:4', 'n:5'], CC = ['ccna:1', 'ccna:2', 'ccna:3', 'ccna:4', 'ccna:5', 'ccna:6'];
  const UNITS2 = [
    { mods: ['net8', 'net1'], labs: ['net'], doms: ['n:1', 'ccna:1'], kw: /osi|model|packet|encapsul|layer|switch|router|topolog/i },
    { mods: ['net7'], labs: ['ntool'], doms: ['n:1', 'n:5', 'ccna:1'], kw: /cable|fiber|fiber|copper|utp|connector|rj-?45|sfp|transceiver|duplex|crc|poe/i },
    { mods: ['net1', 'net9'], labs: ['net'], doms: ['n:2', 'ccna:2'], kw: /ethernet|mac|switch|frame|flood|arp|cam/i },
    { mods: [], labs: ['ios'], doms: ['ccna:1', 'ccna:4'], kw: /ios|cli|enable|running|startup|show |config|console|ssh/i },
    { mods: ['net2', 'net6'], labs: ['net'], doms: ['n:1', 'ccna:1'], kw: /ipv4|subnet|mask|cidr|private|broadcast|\/\d\d/i },
    { mods: ['net2', 'net21', 'net11'], labs: ['net'], doms: ['n:1', 'ccna:1'], kw: /ipv6|eui|slaac|link-local|::/i },
    { mods: ['srv1'], labs: ['net'], doms: ['n:3', 'ccna:4'], kw: /dhcp|dns|ntp|record|lease|relay/i },
    { mods: ['net18', 'net9'], labs: ['ios'], doms: ['n:2', 'ccna:2'], kw: /vlan|trunk|802\.1q|native|svi|inter-vlan/i },
    { mods: ['net9'], labs: ['ios'], doms: ['n:2', 'ccna:2'], kw: /spanning|stp|rstp|root|portfast|bpdu|etherchannel|lacp/i },
    { mods: ['net13', 'net4'], labs: ['soho'], doms: ['n:2', 'ccna:2'], kw: /wi-?fi|wireless|802\.11|wpa|ssid|channel|wlc|antenna/i },
    { mods: ['net10'], labs: ['ios'], doms: ['n:2', 'ccna:3'], kw: /route|routing|static|default|gateway|longest|administrative/i },
    { mods: ['net19', 'net10'], labs: ['ios'], doms: ['ccna:3', 'n:2'], kw: /ospf|eigrp|bgp|dynamic|link-state|area|cost|neighbor/i },
    { mods: ['fw1'], labs: ['soho'], doms: ['ccna:3', 'ccna:4', 'n:2'], kw: /hsrp|vrrp|fhrp|nat|pat|qos|dscp|redundan/i },
    { mods: ['fw1'], labs: ['ios', 'crypto'], doms: ['ccna:5', 'n:4'], kw: /acl|access list|aaa|radius|tacacs|port security|snooping|802\.1x|ssh|arp/i },
    { mods: ['net21', 'net3', 'net12'], labs: ['sandbox'], doms: ['n:1', 'n:4', 'ccna:5'], kw: /vpn|ipsec|wan|sd-wan|mpls|sase|tunnel|gre/i },
    { mods: ['net14', 'net20'], labs: ['logs'], doms: ['n:3', 'ccna:4'], kw: /snmp|syslog|netflow|monitor|baseline|cdp|lldp|availab/i },
    { mods: ['ai6', 'ai5'], labs: ['code'], doms: ['ccna:6'], kw: /automat|api|rest|json|ansible|controller|sdn|yang|python|terraform/i },
    { mods: ['net16', 'hd1'], labs: ['ntool', 'net'], doms: ['n:5', 'ccna:1'], kw: /troubleshoot|ping|traceroute|tracert|nslookup|tool|symptom/i },
    { mods: [], labs: ['desk'], doms: NP.concat(CC), kw: /./ },
  ];
  const TITLES2 = [
    `How Networks Work: Models, Devices and the Life of a Packet|Como as redes funcionam: modelos, dispositivos e a vida de um pacote|Cómo funcionan las redes: modelos, dispositivos y la vida de un paquete`,
    `The Physical Layer: Copper, Fiber, Connectors and Interface Problems|A camada física: cobre, fibra, conectores e problemas de interface|La capa física: cobre, fibra, conectores y problemas de interfaz`,
    `Ethernet and How Switches Work|Ethernet e como os switches funcionam|Ethernet y cómo funcionan los switches`,
    `Working in Cisco IOS: the CLI, Device Setup and Documentation|Trabalhando no Cisco IOS: a CLI, a configuração de dispositivos e a documentação|Trabajar en Cisco IOS: la CLI, la configuración de dispositivos y la documentación`,
    `IPv4 Addressing and Subnetting|Endereçamento IPv4 e sub-redes|Direccionamiento IPv4 y subredes`,
    `IPv6 Addressing|Endereçamento IPv6|Direccionamiento IPv6`,
    `DHCP, DNS and NTP|DHCP, DNS e NTP|DHCP, DNS y NTP`,
    `VLANs, Trunks and Inter-VLAN Routing|VLANs, troncos e roteamento entre VLANs|VLAN, troncales y enrutamiento entre VLAN`,
    `Spanning Tree and EtherChannel|Spanning Tree e EtherChannel|Spanning Tree y EtherChannel`,
    `Wireless Networks|Redes sem fio|Redes inalámbricas`,
    `Routing Tables and Static Routing|Tabelas de roteamento e roteamento estático|Tablas de enrutamiento y enrutamiento estático`,
    `OSPF and Dynamic Routing|OSPF e roteamento dinâmico|OSPF y enrutamiento dinámico`,
    `First-Hop Redundancy, NAT and QoS|Redundância de primeiro salto, NAT e QoS|Redundancia de primer salto, NAT y QoS`,
    `Network Security: AAA, ACLs and Layer 2 Protections|Segurança de redes: AAA, ACLs e proteções de camada 2|Seguridad de redes: AAA, ACL y protecciones de capa 2`,
    `VPNs, WAN, SD-WAN, SASE and Cloud Connectivity|VPNs, WAN, SD-WAN, SASE e conectividade com a nuvem|VPN, WAN, SD-WAN, SASE y conectividad con la nube`,
    `Network Operations and Monitoring|Operação e monitoramento de redes|Operación y supervisión de redes`,
    `Network Automation, Programmability and AI|Automação, programabilidade e IA em redes|Automatización, programabilidad e IA en redes`,
    `Network Troubleshooting Methodology and Tools|Metodologia e ferramentas de solução de problemas de rede|Metodología y herramientas de solución de problemas de red`,
    `Exam Preparation and Networking Careers|Preparação para as provas e carreiras em redes|Preparación para los exámenes y carreras en redes`,
  ].map(TL);
  // ---------- Volume 3: Security (Security+ SY0-801) ----------
  const SP = ['sec:1', 'sec:2', 'sec:3', 'sec:4', 'sec:5'];
  const UNITS3 = [
    { mods: ['sec6', 'sec9'], labs: ['desk'], doms: ['sec:1'], kw: /cia|confidential|integrity|availab|control|zero trust|aaa|physical|honey|change|repudiat/i },
    { mods: ['sec11'], labs: ['crypto'], doms: ['sec:1'], kw: /crypt|cipher|aes|rsa|hash|salt|signature|certificate|pki|tls|key|tpm|hsm/i },
    { mods: ['sec17', 'sec15'], labs: ['desk'], doms: ['sec:2'], kw: /threat|actor|phish|social|vector|pretext|vishing|smishing|impersonat|bec/i },
    { mods: ['sec8'], labs: ['sandbox', 'logs'], doms: ['sec:2'], kw: /malware|ransom|trojan|worm|rootkit|keylog|indicator|ioc|attack/i },
    { mods: ['sec14', 'sec18'], labs: ['linux'], doms: ['sec:2'], kw: /vulnerab|injection|xss|overflow|zero-day|supply chain|misconfig|cve/i },
    { mods: ['sec17', 'ai6'], labs: ['code'], doms: ['sec:2'], kw: /\bai\b|prompt|model|llm|deepfake|poison|agent/i },
    { mods: ['sec18'], labs: ['sandbox'], doms: ['sec:3'], kw: /cloud|hybrid|on-prem|virtual|container|iot|ots?\b|ics|scada|serverless|architecture/i },
    { mods: ['fw1', 'sec6'], labs: ['net'], doms: ['sec:3'], kw: /firewall|ids|ips|vpn|nac|segment|proxy|waf|zone|802\.1x/i },
    { mods: ['sec11', 'sec18'], labs: ['crypto'], doms: ['sec:3'], kw: /data|classif|dlp|sovereign|mask|token|encrypt|at rest|in transit/i },
    { mods: [], labs: ['drive'], doms: ['sec:3'], kw: /resilien|backup|recover|redundan|rto|rpo|failover|site|power|ups/i },
    { mods: ['sec10'], labs: ['linux'], doms: ['sec:4'], kw: /harden|baseline|secure config|asset|inventory|mobile|mdm|wireless|disposal/i },
    { mods: ['sec14'], labs: ['linux'], doms: ['sec:4'], kw: /scan|cvss|patch|vulnerab|penetration|bug bounty|remediat/i },
    { mods: ['sec13'], labs: ['logs'], doms: ['sec:4'], kw: /log|siem|alert|monitor|edr|xdr|netflow|tune|false positive/i },
    { mods: ['sec12', 'sec6'], labs: ['entra'], doms: ['sec:4'], kw: /identity|access|mfa|sso|federat|saml|oauth|password|privileg|pam|rbac/i },
    { mods: ['ai6'], labs: ['code'], doms: ['sec:4', 'sec:1'], kw: /automat|orchestrat|soar|script|change|playbook|runbook/i },
    { mods: ['sec7'], labs: ['logs'], doms: ['sec:4'], kw: /incident|forensic|evidence|chain of custody|contain|eradicat|lessons/i },
    { mods: ['sec16'], labs: ['itsm'], doms: ['sec:5'], kw: /governance|policy|risk|vendor|third-party|register|appetite|sla|contract/i },
    { mods: ['sec16', 'sec15', 'sec7'], labs: ['desk'], doms: ['sec:5'], kw: /complian|privacy|gdpr|lgpd|audit|assessment|awareness|training|phishing simulation/i },
    { mods: [], labs: ['desk'], doms: SP, kw: /./ },
  ];
  const TITLES3 = [
    `Security Fundamentals|Fundamentos de segurança|Fundamentos de seguridad`,
    `Cryptography and PKI|Criptografia e PKI|Criptografía y PKI`,
    `Threat Actors, Threat Vectors and Social Engineering|Agentes de ameaça, vetores de ameaça e engenharia social|Actores de amenazas, vectores de amenaza e ingeniería social`,
    `Malware and Indicators of Malicious Activity|Malware e indicadores de atividade maliciosa|Malware e indicadores de actividad maliciosa`,
    `Vulnerabilities: Applications, Systems, Web, Cloud and the Supply Chain|Vulnerabilidades: aplicações, sistemas, web, nuvem e cadeia de suprimentos|Vulnerabilidades: aplicaciones, sistemas, web, nube y cadena de suministro`,
    `AI Security Risks|Riscos de segurança da IA|Riesgos de seguridad de la IA`,
    `Architecture Models: Cloud, Hybrid, On-Premises, IoT and OT|Modelos de arquitetura: nuvem, híbrido, local, IoT e OT|Modelos de arquitectura: nube, híbrido, local, IoT y OT`,
    `Securing Enterprise Infrastructure|Protegendo a infraestrutura corporativa|Proteger la infraestructura empresarial`,
    `Data Protection|Proteção de dados|Protección de datos`,
    `Resilience and Recovery|Resiliência e recuperação|Resiliencia y recuperación`,
    `Hardening Computing Resources and Asset Management|Hardening de recursos computacionais e gestão de ativos|Bastionado de recursos informáticos y gestión de activos`,
    `Vulnerability Management|Gestão de vulnerabilidades|Gestión de vulnerabilidades`,
    `Security Monitoring, Logging and Alerting|Monitoramento, registro e alertas de segurança|Monitorización, registro y alertas de seguridad`,
    `Identity and Access Management|Gestão de identidades e acessos|Gestión de identidades y accesos`,
    `Automation, Orchestration and Change Management|Automação, orquestração e gestão de mudanças|Automatización, orquestación y gestión de cambios`,
    `Incident Response and Investigations|Resposta a incidentes e investigações|Respuesta a incidentes e investigaciones`,
    `Governance, Risk Management and Third-Party Risk|Governança, gestão de riscos e riscos de terceiros|Gobernanza, gestión de riesgos y riesgos de terceros`,
    `Compliance, Privacy, Audits and Security Awareness|Conformidade, privacidade, auditorias e conscientização|Cumplimiento, privacidad, auditorías y concienciación`,
    `Exam Preparation and Security Careers|Preparação para a prova e carreiras em segurança|Preparación para el examen y carreras en seguridad`,
  ].map(TL);
  // ---------- Volume 4: Cloud, Linux and Virtualization (Cloud+ CV0-004, Linux+ XK0-006, AZ-900) ----------
  const CP = ['cld:1', 'cld:2', 'cld:3', 'cld:4', 'cld:5', 'cld:6'], LP = ['lnx:1', 'lnx:2', 'lnx:3', 'lnx:4', 'lnx:5'];
  const UNITS4 = [
    { mods: ['cl1', 'cl2'], labs: ['vm', 'linux'], doms: ['cld:1'], kw: /cloud|virtual|linux|hypervisor|datacenter|elastic/i },
    { mods: ['cl3', 'cl9'], labs: ['vm'], doms: ['cld:1', 'cld:2'], kw: /hypervisor|virtual machine|\bvm\b|snapshot|vswitch|template|clone|passthrough/i },
    { mods: ['cl8', 'cl11'], labs: ['linux', 'code'], doms: ['cld:1', 'lnx:4'], kw: /container|docker|podman|image|kubernetes|pod|registry|orchestrat/i },
    { mods: ['cl2', 'cl9', 'az1'], labs: ['azure'], doms: ['cld:1'], kw: /iaas|paas|saas|public|private|hybrid|multi-cloud|shared responsibility|serverless/i },
    { mods: ['os4', 'lx1'], labs: ['linux'], doms: ['lnx:1'], kw: /distribut|boot|grub|kernel|shell|bash|fhs|directory|terminal/i },
    { mods: ['lx1'], labs: ['linux', 'drive'], doms: ['lnx:1'], kw: /partition|lvm|filesystem|mount|fstab|ext4|xfs|raid|swap|disk/i },
    { mods: ['lx1', 'srv4'], labs: ['linux'], doms: ['lnx:1', 'lnx:2'], kw: /package|dnf|apt|rpm|systemd|service|process|unit|journal|cron|timer/i },
    { mods: ['lx2'], labs: ['linux'], doms: ['lnx:2', 'lnx:3'], kw: /user|group|permission|chmod|chown|sudo|umask|acl|passwd/i },
    { mods: ['srv4', 'lx2'], labs: ['linux', 'net'], doms: ['lnx:1', 'lnx:2'], kw: /network|ip addr|route|dns|ssh|nmcli|interface|resolv|remote/i },
    { mods: ['lx2'], labs: ['linux', 'crypto'], doms: ['lnx:3'], kw: /harden|selinux|apparmor|firewall|ssh key|audit|pam|integrity/i },
    { mods: ['lx3'], labs: ['linux', 'code'], doms: ['lnx:4'], kw: /script|bash|python|ansible|git|automat|variable|loop|regex/i },
    { mods: ['az2', 'cl12'], labs: ['azure', 'net'], doms: ['cld:1', 'cld:2'], kw: /vpc|vnet|subnet|peering|load balanc|cdn|storage|object|block|file share|tier/i },
    { mods: ['cl10', 'cl3'], labs: ['azure', 'cloudops'], doms: ['cld:2'], kw: /deploy|migrat|iac|terraform|template|provision|instance|image/i },
    { mods: ['az1', 'az2'], labs: ['azure'], doms: ['cld:1'], kw: /azure|region|availability zone|subscription|resource group|entra|vnet|blob/i },
    { mods: ['az1', 'cl9'], labs: ['azure'], doms: ['cld:3'], kw: /policy|lock|tag|cost|pricing|tco|advisor|monitor|support|governance/i },
    { mods: ['cl12'], labs: ['cloudops'], doms: ['cld:3'], kw: /monitor|scal|backup|lifecycle|cost|alert|metric|log|patch/i },
    { mods: ['cl12', 'az1'], labs: ['cloudops', 'entra'], doms: ['cld:4'], kw: /security|iam|identity|encrypt|key vault|secret|compliance|vulnerab|waf/i },
    { mods: ['cl11'], labs: ['code', 'cloudops'], doms: ['cld:5', 'lnx:4'], kw: /devops|ci\/cd|pipeline|git|branch|build|release|artifact/i },
    { mods: ['lx4', 'cl12'], labs: ['linux', 'logs', 'cloudops'], doms: ['cld:6', 'lnx:5'], kw: /troubleshoot|error|fail|log|latency|permission denied|disk full|outage/i },
    { mods: [], labs: ['linux', 'azure'], doms: CP.concat(LP), kw: /./ },
  ];
  const TITLES4 = [
    `The Big Picture: Virtualization, Cloud and Linux|O panorama: virtualização, nuvem e Linux|El panorama: virtualización, nube y Linux`,
    `Virtualization: Hypervisors, Virtual Machines and Virtual Networking|Virtualização: hipervisores, máquinas virtuais e redes virtuais|Virtualización: hipervisores, máquinas virtuales y redes virtuales`,
    `Containers and Kubernetes Fundamentals|Fundamentos de contêineres e Kubernetes|Fundamentos de contenedores y Kubernetes`,
    `Cloud Concepts and Models|Conceitos e modelos de nuvem|Conceptos y modelos de nube`,
    `Linux Essentials|Fundamentos do Linux|Fundamentos de Linux`,
    `Files, Storage and Filesystems|Arquivos, armazenamento e sistemas de arquivos|Archivos, almacenamiento y sistemas de archivos`,
    `Packages, Services, Processes and systemd|Pacotes, serviços, processos e systemd|Paquetes, servicios, procesos y systemd`,
    `Users, Groups, Permissions and Access Control|Usuários, grupos, permissões e controle de acesso|Usuarios, grupos, permisos y control de acceso`,
    `Linux Networking and Remote Access|Rede no Linux e acesso remoto|Redes en Linux y acceso remoto`,
    `Linux Security|Segurança no Linux|Seguridad en Linux`,
    `Scripting, Automation and Configuration Management|Scripts, automação e gerenciamento de configuração|Scripts, automatización y gestión de la configuración`,
    `Cloud Networking and Storage|Rede e armazenamento na nuvem|Redes y almacenamiento en la nube`,
    `Deploying to the Cloud|Implantando na nuvem|Desplegar en la nube`,
    `Azure Architecture and Core Services|Arquitetura e serviços principais do Azure|Arquitectura y servicios principales de Azure`,
    `Azure Management, Governance and Cost|Gerenciamento, governança e custos do Azure|Administración, gobernanza y costes de Azure`,
    `Cloud Operations|Operações na nuvem|Operaciones en la nube`,
    `Cloud Security|Segurança na nuvem|Seguridad en la nube`,
    `DevOps and CI/CD|DevOps e CI/CD|DevOps y CI/CD`,
    `Troubleshooting Linux and Cloud Systems|Solução de problemas em Linux e na nuvem|Resolución de problemas en Linux y en la nube`,
    `Exam Preparation and Cloud Careers|Preparação para as provas e carreiras em nuvem|Preparación de exámenes y carreras en la nube`,
  ].map(TL);
  const MP = ['md:1', 'md:2', 'md:3', 'md:4', 'md:5'], SP3 = ['sc3:1', 'sc3:2', 'sc3:3', 'sc3:4'];
  const UNITS5 = [
    { mods: ['ep1', 'en1'], labs: ['mdm', 'entra'], doms: ['md:1', 'sc3:1'], kw: /intune|entra|mdm|mam|enroll|autopilot|compliance|zero trust|byod|wipe|retire/i },
    { mods: ['en1'], labs: ['entra'], doms: ['sc3:1'], kw: /tenant|user|group|dynamic|role|administrative unit|licen|domain|guest/i },
    { mods: ['en1', 'en2'], labs: ['entra'], doms: ['sc3:1'], kw: /hybrid|connect sync|cloud sync|password hash|pass-through|seamless|ad fs|federat/i },
    { mods: ['en2'], labs: ['entra'], doms: ['sc3:2', 'md:1'], kw: /mfa|multifactor|passwordless|passkey|fido|hello|sspr|authenticator|temporary access/i },
    { mods: ['en2', 'en3'], labs: ['entra'], doms: ['sc3:2'], kw: /conditional access|risk|id protection|session|continuous access|global secure access|named location/i },
    { mods: ['ep1'], labs: ['mdm'], doms: ['md:1'], kw: /join|register|enroll|enrollment|company portal|restriction|hybrid join|dsregcmd/i },
    { mods: ['ep5', 'ep1'], labs: ['mdm'], doms: ['md:2'], kw: /autopilot|enrollment status|esp|windows 365|cloud pc|upgrade|pre-provision|self-deploy/i },
    { mods: ['ep1', 'ep2'], labs: ['mdm'], doms: ['md:2'], kw: /profile|settings catalog|admx|filter|scope tag|configuration|baseline/i },
    { mods: ['ep4'], labs: ['mdm', 'crypto'], doms: ['md:1', 'md:3'], kw: /compliance|bitlocker|defender|firewall|attack surface|laps|privilege|antivirus|encrypt/i },
    { mods: ['ep3'], labs: ['mdm'], doms: ['md:3'], kw: /update ring|feature update|quality update|autopatch|hotpatch|delivery optimization|patch/i },
    { mods: ['ep2'], labs: ['mdm'], doms: ['md:4'], kw: /win32|app protection|app configuration|microsoft 365 apps|store|deploy app|mam/i },
    { mods: ['ap1'], labs: ['apple', 'mac', 'phone'], doms: ['md:2'], kw: /ios|ipados|macos|apple account|filevault|secure enclave|activation lock|recovery/i },
    { mods: ['ap1'], labs: ['apple', 'mdm'], doms: ['md:1', 'md:2'], kw: /apple business|automated device enrollment|ade|supervis|declarative|platform sso|apps and books/i },
    { mods: ['ap1'], labs: ['apple', 'mac', 'phone'], doms: ['md:2'], kw: /troubleshoot|diagnos|backup|startup|recovery|network|update|restore/i },
    { mods: ['ep1'], labs: ['mdm', 'phone'], doms: ['md:1', 'md:2'], kw: /android|work profile|fully managed|dedicated|zero-touch|knox|managed google play|kiosk/i },
    { mods: ['en3'], labs: ['entra'], doms: ['sc3:3'], kw: /managed identit|service principal|app registration|enterprise app|consent|application proxy|cloud apps/i },
    { mods: ['en3'], labs: ['entra'], doms: ['sc3:4'], kw: /entitlement|access package|access review|pim|privileged|emergency|external|guest|b2b/i },
    { mods: ['ep5'], labs: ['mdm', 'logs'], doms: ['md:5', 'sc3:4'], kw: /log|kql|graph|powershell|endpoint analytics|remediation|report|workbook|monitor/i },
    { mods: ['ep1', 'en2'], labs: ['mdm', 'entra', 'logs'], doms: ['md:5', 'sc3:2'], kw: /troubleshoot|error|fail|sign-in log|conflict|not applying|stuck/i },
    { mods: [], labs: ['mdm', 'entra', 'apple'], doms: MP.concat(SP3), kw: /./ },
  ];
  const TITLES5 = [
    `The Big Picture: Modern Device and Identity Management|O panorama: gerenciamento moderno de dispositivos e identidades|El panorama: gestión moderna de dispositivos e identidades`,
    `Microsoft Entra ID: Tenants, Users, Groups and Roles|Microsoft Entra ID: locatários, usuários, grupos e funções|Microsoft Entra ID: inquilinos, usuarios, grupos y roles`,
    `Hybrid Identity|Identidade híbrida|Identidad híbrida`,
    `Authentication: MFA, Passwordless and Self-Service|Autenticação: MFA, sem senha e autoatendimento|Autenticación: MFA, sin contraseña y autoservicio`,
    `Conditional Access, ID Protection and Global Secure Access|Acesso Condicional, ID Protection e Global Secure Access|Acceso condicional, ID Protection y Global Secure Access`,
    `Joining and Enrolling Devices|Ingresso e registro de dispositivos|Unión e inscripción de dispositivos`,
    `Deploying Windows: Autopilot and Windows 365|Implantando o Windows: Autopilot e Windows 365|Implementar Windows: Autopilot y Windows 365`,
    `Configuring Devices with Intune|Configurando dispositivos com o Intune|Configurar dispositivos con Intune`,
    `Compliance and Endpoint Security|Conformidade e segurança de endpoints|Cumplimiento y seguridad de puntos de conexión`,
    `Updates for Every Platform|Atualizações para todas as plataformas|Actualizaciones para todas las plataformas`,
    `Apps: Deployment, Protection and Configuration|Apps: implantação, proteção e configuração|Apps: implementación, protección y configuración`,
    `Apple Platforms for IT|Plataformas Apple para TI|Plataformas Apple para TI`,
    `Deploying Apple Devices|Implantando dispositivos Apple|Implementar dispositivos Apple`,
    `Supporting and Troubleshooting Apple Devices|Suporte e solução de problemas em dispositivos Apple|Soporte y resolución de problemas de dispositivos Apple`,
    `Android Enterprise and Specialty Devices|Android Enterprise e dispositivos especiais|Android Enterprise y dispositivos especiales`,
    `Workload Identities and Enterprise Apps|Identidades de carga de trabalho e aplicativos empresariais|Identidades de carga de trabajo y aplicaciones empresariales`,
    `Identity Governance|Governança de identidades|Gobernanza de identidades`,
    `Monitoring, Automation and Reporting|Monitoramento, automação e relatórios|Supervisión, automatización e informes`,
    `Troubleshooting Devices and Identity|Solução de problemas em dispositivos e identidades|Resolución de problemas de dispositivos e identidades`,
    `Exam Preparation and Modern Workplace Careers|Preparação para as provas e carreiras em modern workplace|Preparación de exámenes y carreras en modern workplace`,
  ].map(TL);
  const IP = ['itil:1', 'itil:2', 'itil:3', 'itil:4'];
  const UNITS6 = [
    { mods: ['itsm1', 'hd1'], labs: ['itsm', 'desk'], doms: ['itil:1'], kw: /service management|itil|operations|service desk|framework|cobit|20000/i },
    { mods: ['itsm1'], labs: ['itsm'], doms: ['itil:1'], kw: /value|outcome|output|cost|risk|utility|warranty|customer|user|sponsor|product|offering|relationship/i },
    { mods: ['itsm1', 'itsm2'], labs: ['itsm'], doms: ['itil:2'], kw: /value system|guiding principle|governance|continual improvement|start where|holistic|iterativ/i },
    { mods: ['itsm2'], labs: ['itsm'], doms: ['itil:2'], kw: /dimension|lifecycle|discover|design|acquire|build|transition|operate|deliver|value stream/i },
    { mods: ['ai5', 'ai6'], labs: ['itsm', 'code'], doms: ['itil:4'], kw: /\bai\b|automation|chatbot|machine learning|agent|aiops|generative/i },
    { mods: ['hd1', 'hd2', 'itsm1'], labs: ['desk', 'itsm'], doms: ['itil:3'], kw: /service desk|request|catalog|ticket|channel|self-service|fulfill/i },
    { mods: ['hd4', 'itsm1'], labs: ['itsm', 'desk'], doms: ['itil:3'], kw: /incident|priority|impact|urgency|major incident|escalat|swarm/i },
    { mods: ['itsm2', 'hd3'], labs: ['itsm'], doms: ['itil:3'], kw: /problem|root cause|known error|workaround|knowledge|article/i },
    { mods: ['itsm2'], labs: ['itsm', 'code'], doms: ['itil:3'], kw: /change|cab|standard change|normal change|emergency change|release|deploy/i },
    { mods: ['itsm2'], labs: ['itsm'], doms: ['itil:3'], kw: /service level|sla|ola|xla|relationship|experience|satisfaction|customer/i },
    { mods: ['itam1', 'itsm2'], labs: ['itsm', 'rma'], doms: ['itil:3'], kw: /configuration|cmdb|\bci\b|asset|licen|inventory|disposal/i },
    { mods: ['ops1'], labs: ['logs', 'net'], doms: ['itil:3'], kw: /monitor|event|alert|threshold|observab|log|metric|dashboard/i },
    { mods: ['ops1', 'cl12'], labs: ['cloudops', 'logs'], doms: ['itil:3'], kw: /availability|capacity|continuity|disaster|backup|slo|error budget|resilien/i },
    { mods: ['sec1', 'itim1'], labs: ['itsm'], doms: ['itil:3'], kw: /supplier|vendor|contract|security|risk|compliance|audit/i },
    { mods: ['prn1'], labs: ['printer'], doms: ['itil:3'], kw: /printer|print|toner|queue|driver|universal print|managed print|fleet/i },
    { mods: ['sup4', 'sup5', 'itam1'], labs: ['rma', 'desk'], doms: ['itil:3'], kw: /onboard|offboard|imac|field|refresh|repair|rma|logistics|lifecycle/i },
    { mods: ['itsm2', 'hd4'], labs: ['itsm', 'code'], doms: ['itil:4'], kw: /tool|platform|workflow|integration|api|automation|portal|glpi/i },
    { mods: ['itsm2'], labs: ['itsm'], doms: ['itil:4'], kw: /measure|metric|kpi|report|improvement|register|baseline|survey/i },
    { mods: ['job1', 'job2', 'job3'], labs: ['desk', 'itsm'], doms: ['itil:3', 'itil:4'], kw: /team|shift|on-call|handover|communicat|status page|stakeholder|culture/i },
    { mods: [], labs: ['itsm', 'desk'], doms: IP, kw: /./ },
  ];
  const TITLES6 = [
    `The Big Picture: IT Service Management and Operations|O panorama: gestão de serviços de TI e operações|El panorama: gestión de servicios de TI y operaciones`,
    `Value, Products and Services|Valor, produtos e serviços|Valor, productos y servicios`,
    `The ITIL Value System and Guiding Principles|O sistema de valor do ITIL e os princípios orientadores|El sistema de valor de ITIL y los principios guía`,
    `The Four Dimensions and the Product and Service Lifecycle|As quatro dimensões e o ciclo de vida de produtos e serviços|Las cuatro dimensiones y el ciclo de vida de productos y servicios`,
    `AI and Automation in Service Management|IA e automação no gerenciamento de serviços|IA y automatización en la gestión de servicios`,
    `The Service Desk and Service Requests|A central de serviços e as requisições|La mesa de servicio y las solicitudes de servicio`,
    `Incident Management and Major Incidents|Gestão de incidentes e incidentes graves|Gestión de incidentes e incidentes mayores`,
    `Problem and Knowledge Management|Gestão de problemas e do conhecimento|Gestión de problemas y del conocimiento`,
    `Change Enablement, Release and Deployment|Habilitação de mudanças, liberação e implantação|Habilitación de cambios, versiones e implementación`,
    `Service Levels, Relationships and Experience|Níveis de serviço, relacionamentos e experiência|Niveles de servicio, relaciones y experiencia`,
    `Configuration and IT Asset Management|Gestão de configuração e de ativos de TI|Gestión de la configuración y de activos de TI`,
    `Monitoring and Event Management|Monitoramento e gestão de eventos|Supervisión y gestión de eventos`,
    `Availability, Capacity and Continuity|Disponibilidade, capacidade e continuidade|Disponibilidad, capacidad y continuidad`,
    `Suppliers, Security and Risk in Operations|Fornecedores, segurança e risco nas operações|Proveedores, seguridad y riesgo en las operaciones`,
    `Printers and Print Fleet Management|Impressoras e gestão do parque de impressão|Impresoras y gestión del parque de impresión`,
    `The End-User Device Lifecycle and Field Services|O ciclo de vida dos dispositivos dos usuários e o atendimento de campo|El ciclo de vida de los dispositivos de usuario y los servicios de campo`,
    `ITSM Tools, Workflows and Integrations|Ferramentas de ITSM, fluxos de trabalho e integrações|Herramientas de ITSM, flujos de trabajo e integraciones`,
    `Measurement, Reporting and Continual Improvement|Medição, relatórios e melhoria contínua|Medición, informes y mejora continua`,
    `Running IT Operations: Teams, On-Call and Communication|Operando a TI: equipes, plantão e comunicação|Operar la TI: equipos, guardias y comunicación`,
    `Exam Preparation and IT Service Management Careers|Preparação para a prova e carreiras em gestão de serviços de TI|Preparación del examen y carreras en gestión de servicios de TI`,
  ].map(TL);
  const PJ = ['pjp:1', 'pjp:2', 'pjp:3', 'pjp:4'];
  const UNITS7 = [
    { mods: ['pm1', 'pm2'], labs: ['itsm', 'code'], doms: ['pjp:1', 'psm:1', 'arc:1'], kw: /project|program|portfolio|architect|agile|deliver|lead/i },
    { mods: ['pm1', 'itim1'], labs: ['itsm'], doms: ['pjp:1', 'pjp:4'], kw: /project|program|portfolio|operation|pmo|governance|temporary/i },
    { mods: ['pm1', 'pm2'], labs: ['itsm'], doms: ['pjp:1', 'psm:1'], kw: /agile|predictive|waterfall|hybrid|scrum|kanban|iterat|approach|methodolog/i },
    { mods: ['pm1', 'itim1'], labs: ['itsm'], doms: ['pjp:2', 'pjp:3'], kw: /charter|business case|stakeholder|kickoff|raci|sponsor|roi|initiat/i },
    { mods: ['pm1'], labs: ['itsm', 'code'], doms: ['pjp:1', 'pjp:2', 'pjp:3'], kw: /scope|wbs|schedule|critical path|float|gantt|estimat|requirement/i },
    { mods: ['pm1', 'itim1'], labs: ['itsm'], doms: ['pjp:1', 'pjp:3'], kw: /budget|cost|resource|vendor|rfq|rfp|rfi|sow|contract|ev\b|cpi|spi/i },
    { mods: ['pm1'], labs: ['itsm'], doms: ['pjp:1', 'pjp:3'], kw: /risk|issue|quality|transfer|mitigat|register|test/i },
    { mods: ['pm1', 'itsm2'], labs: ['itsm'], doms: ['pjp:1', 'pjp:2', 'pjp:4'], kw: /communicat|channel|change request|change control|conflict|meeting|stakeholder/i },
    { mods: ['pm1'], labs: ['itsm'], doms: ['pjp:2', 'pjp:3'], kw: /phase gate|closing|lessons|status|monitor|accept|burndown|report/i },
    { mods: ['pm2'], labs: ['itsm'], doms: ['psm:1', 'psm:2'], kw: /scrum|sprint|product owner|scrum master|developer|increment|backlog|pillar|value/i },
    { mods: ['pm2'], labs: ['itsm', 'code'], doms: ['psm:2', 'psm:3'], kw: /backlog|sprint|done|team|scal|stakeholder|estimat/i },
    { mods: ['pm2', 'itsm2'], labs: ['cloudops', 'code'], doms: ['psm:3', 'pjp:4'], kw: /kanban|lean|flow|ci\/cd|deploy|staging|devops|environment/i },
    { mods: ['pm2'], labs: ['itsm'], doms: ['psm:3', 'pjp:2'], kw: /product|requirement|stakeholder|value|business case|backlog/i },
    { mods: ['cl3'], labs: ['cloudops'], doms: ['arc:1'], kw: /architect|decision|quality attribute|capabilit|non-functional/i },
    { mods: ['itim1'], labs: ['itsm'], doms: ['arc:1'], kw: /togaf|adm|enterprise|capabilit|architect/i },
    { mods: ['cl3', 'az1', 'az2'], labs: ['cloudops'], doms: ['arc:2'], kw: /cloud|availability zone|well-architected|microservice|rehost|migrat|pillar/i },
    { mods: ['sec1', 'cl4'], labs: ['cloudops', 'code'], doms: ['arc:3', 'pjp:4'], kw: /zero trust|api|gateway|data|lgpd|pci|integrat|security/i },
    { mods: ['itim1', 'sec1'], labs: ['itsm'], doms: ['pjp:4'], kw: /governance|compliance|lgpd|pci|steering|portfolio|privacy/i },
    { mods: ['job1', 'job2', 'job3'], labs: ['itsm', 'desk'], doms: ['pjp:1', 'psm:3'], kw: /conflict|lead|team|change|stakeholder|communicat/i },
    { mods: [], labs: ['itsm', 'code'], doms: PJ.concat(['psm:1', 'psm:2', 'psm:3', 'arc:1', 'arc:2', 'arc:3']), kw: /./ },
  ];
  const TITLES7 = [
    `The Big Picture: Architecture, Delivery and Project Leadership|O panorama: arquitetura, entrega e liderança de projetos|El panorama: arquitectura, entrega y liderazgo de proyectos`,
    `Projects, Programs, Portfolios and Operations|Projetos, programas, portfólios e operações|Proyectos, programas, portafolios y operaciones`,
    `Delivery Approaches: Predictive, Agile and Hybrid|Abordagens de entrega: preditiva, ágil e híbrida|Enfoques de entrega: predictivo, ágil e híbrido`,
    `Starting a Project: Business Case, Charter and Stakeholders|Iniciando um projeto: caso de negócio, termo de abertura e partes interessadas|Iniciar un proyecto: caso de negocio, acta de constitución e interesados`,
    `Planning Scope and Schedule|Planejamento do escopo e do cronograma|Planificación del alcance y del cronograma`,
    `Resources, Budget and Procurement|Recursos, orçamento e aquisições|Recursos, presupuesto y adquisiciones`,
    `Risk, Issues and Quality|Riscos, problemas e qualidade|Riesgos, incidentes y calidad`,
    `Communication and Change Control|Comunicação e controle de mudanças|Comunicación y control de cambios`,
    `Executing, Monitoring and Closing Projects|Execução, monitoramento e encerramento de projetos|Ejecución, seguimiento y cierre de proyectos`,
    `Scrum: The Framework|Scrum: o framework|Scrum: el marco de trabajo`,
    `Scrum in Practice: Backlogs, Estimation and Scaling|Scrum na prática: backlogs, estimativas e escala|Scrum en la práctica: backlogs, estimación y escalado`,
    `Kanban, Lean and DevOps Delivery|Kanban, Lean e entrega com DevOps|Kanban, Lean y entrega con DevOps`,
    `Product Management and Requirements|Gestão de produtos e requisitos|Gestión de productos y requisitos`,
    `Architecture Fundamentals|Fundamentos de arquitetura|Fundamentos de arquitectura`,
    `Enterprise Architecture and TOGAF|Arquitetura corporativa e TOGAF|Arquitectura empresarial y TOGAF`,
    `Solution and Cloud Architecture|Arquitetura de soluções e de nuvem|Arquitectura de soluciones y de nube`,
    `Security, Data and Integration Architecture|Arquitetura de segurança, dados e integração|Arquitectura de seguridad, datos e integración`,
    `IT Governance, Compliance and Portfolio Decisions|Governança de TI, conformidade e decisões de portfólio|Gobierno de TI, cumplimiento y decisiones de portafolio`,
    `Leading People and Change|Liderando pessoas e mudanças|Liderar personas y cambios`,
    `Exam Preparation and Delivery and Architecture Careers|Preparação para as provas e carreiras em entrega e arquitetura|Preparación de exámenes y carreras en entrega y arquitectura`,
  ].map(TL);
  // Volumes the reader can open: id, route of its home page, chapter route prefix, label
  const VOLLIST = [
    { v: 'vol1', home: 'course', pfx: 'ch-', l: TL(`Volume 1 · IT Foundations and Support|Volume 1 · Fundamentos e Suporte de TI|Volumen 1 · Fundamentos y Soporte de TI`), units: UNITS1, titles: TITLES1 },
    { v: 'vol2', home: 'vol2', pfx: 'v2ch-', l: TL(`Volume 2 · Networking|Volume 2 · Redes|Volumen 2 · Redes`), units: UNITS2, titles: TITLES2 },
    { v: 'vol3', home: 'vol3', pfx: 'v3ch-', l: TL(`Volume 3 · Security|Volume 3 · Segurança|Volumen 3 · Seguridad`), units: UNITS3, titles: TITLES3 },
    { v: 'vol4', home: 'vol4', pfx: 'v4ch-', l: TL(`Volume 4 · Cloud, Linux and Virtualization|Volume 4 · Nuvem, Linux e Virtualização|Volumen 4 · Nube, Linux y Virtualización`), units: UNITS4, titles: TITLES4 },
    { v: 'vol5', home: 'vol5', pfx: 'v5ch-', l: TL(`Volume 5 · Modern Device Management|Volume 5 · Gerenciamento Moderno de Dispositivos|Volumen 5 · Gestión Moderna de Dispositivos`), units: UNITS5, titles: TITLES5 },
    { v: 'vol6', home: 'vol6', pfx: 'v6ch-', l: TL(`Volume 6 · IT Service Management and Operations|Volume 6 · Gestão de Serviços de TI e Operações|Volumen 6 · Gestión de Servicios de TI y Operaciones`), units: UNITS6, titles: TITLES6 },
    { v: 'vol7', home: 'vol7', pfx: 'v7ch-', l: TL(`Volume 7 · Architecture, Delivery and Project Leadership|Volume 7 · Arquitetura, Entrega e Liderança de Projetos|Volumen 7 · Arquitectura, Entrega y Liderazgo de Proyectos`), units: UNITS7, titles: TITLES7 },
  ];
  let UNITS = UNITS1, TITLES = TITLES1;
  const IDXV = {};
  const VC = () => VOLLIST.find(x => x.v === VOL) || VOLLIST[0];
  const PFX = () => VC().pfx, HOMEGO = () => VC().home;
  function useVol(v) { VOL = VOLLIST.some(x => x.v === v) ? v : 'vol1'; UNITS = VC().units; TITLES = VC().titles; IDX = IDXV[VOL] = IDXV[VOL] || {}; }
  function volSel(A) {
    return `<label class="cr-vol">${UIC('book', 16)}<span class="sr">${A.t(TL('Volume|Volume|Volumen'))}</span><select class="cr-volsel">${VOLLIST.map(x => `<option value="${x.home}" ${x.v === VOL ? 'selected' : ''}>${A.esc(A.t(x.l))}</option>`).join('')}</select></label>`;
  }
  function bindVol($app, A) { const s = $app.querySelector('.cr-volsel'); if (s) s.onchange = () => { stopListen(); A.go(s.value); }; }


  // ---------- state ----------
  const st = A => { const S = A.S; S.course = S.course || {}; S.course[VOL] = S.course[VOL] || {}; return S.course[VOL]; };
  const us = (A, n) => { const c = st(A); c[n] = c[n] || { read: 0, rv: {}, q: 0 }; return c[n]; };
  const revPct = (u, total) => total ? Math.round(Object.values(u.rv || {}).filter(v => v === 1).length / total * 100) : 0;
  const revSeen = (u, total) => total ? Object.keys(u.rv || {}).length >= total : false;
  let IDX = {}; // lang -> index.json (of the open volume)
  const chap = (lang, n) => (IDX[lang] && IDX[lang].chapters.find(c => c.n === n)) || null;
  const avail = (A, n) => !!(chap(A.S.lang, n) || chap('en', n));
  function unitDone(A, n) { const u = us(A, n); const c = chap(A.S.lang, n) || chap('en', n); if (!c) return false; return u.read >= 90 && revSeen(u, c.rq) && revPct(u, c.rq) >= 70 && (u.q >= 70 || !pool(n).length); }
  function unitState(A, n) { const u = us(A, n); if (unitDone(A, n)) return 'done'; return (u.read > 2 || Object.keys(u.rv || {}).length || u.q) ? 'inprog' : 'todo'; }
  const labOk = (A, id) => !!(A.S.lab && A.S.lab[id]);
  function bestExam(A, c) { return (A.S.exams || []).filter(e => e.c === c && e.n >= 20).reduce((m, e) => Math.max(m, e.s), 0); }
  function grade(A) {
    const ns = UNITS.map((_, i) => i + 1);
    const rd = ns.reduce((s, n) => s + Math.min(100, us(A, n).read), 0) / ns.length;
    const rv = ns.reduce((s, n) => { const c = chap(A.S.lang, n) || chap('en', n); return s + (c ? revPct(us(A, n), c.rq) : 0); }, 0) / ns.length;
    const qz = ns.reduce((s, n) => s + (us(A, n).q || 0), 0) / ns.length;
    const allLabs = [...new Set(UNITS.flatMap(u => u.labs))]; const lb = allLabs.filter(id => labOk(A, id)).length / allLabs.length * 100;
    const ex = ['c1', 'c2'].reduce((s, c) => { const b = bestExam(A, c); return s + (b ? Math.max(0, Math.min(100, (b - 100) / 8)) : 0); }, 0) / 2;
    const parts = [[rd, 10], [rv, 20], [qz, 30], [lb, 15], [ex, 25]];
    return { total: Math.round(parts.reduce((s, [v, w]) => s + v * w / 100, 0)), rd: Math.round(rd), rv: Math.round(rv), qz: Math.round(qz), lb: Math.round(lb), ex: Math.round(ex) };
  }

  // ---------- data loading ----------
  const cache = {};
  function getJSON(path) {
    if (cache[path]) return cache[path];
    if (location.protocol === 'file:') return Promise.reject(new Error('offline file'));
    const p = fetch(path, { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
    p.catch(() => delete cache[path]); cache[path] = p; return p;
  }
  function loadIndex(lang) { return Promise.all([lang, 'en'].filter((v, i, a) => a.indexOf(v) === i).map(l => getJSON(`book/${VOL}/${l}/index.json`).then(d => { IDX[l] = d; }).catch(() => {}))); }

  const ring = (p, s) => { s = s || 34; const r = s / 2 - 4, c = 2 * Math.PI * r; return `<svg class="cr-ring" width="${s}" height="${s}" viewBox="0 0 ${s} ${s}" aria-hidden="true"><circle cx="${s / 2}" cy="${s / 2}" r="${r}" fill="none" stroke="rgba(148,163,184,.3)" stroke-width="4"/><circle cx="${s / 2}" cy="${s / 2}" r="${r}" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-dasharray="${(c * p / 100).toFixed(1)} ${c.toFixed(1)}" transform="rotate(-90 ${s / 2} ${s / 2})"/></svg>`; };
  const unitPct = (A, n) => { const u = us(A, n); const c = chap(A.S.lang, n) || chap('en', n); if (!c) return 0; return Math.round((Math.min(100, u.read) + (revSeen(u, c.rq) ? revPct(u, c.rq) : 0) + Math.min(100, u.q || 0)) / 3); };

  // ---------- course home (syllabus) ----------
  function home($app, A, vol) {
    useVol(vol); const t = A.t;
    $app.innerHTML = `<div class="wrap cr"><p class="muted sk-t">${t(T.loading)}</p><div class="sk" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div></div>`;
    loadIndex(A.S.lang).then(() => (VOL === 'vol1' ? drawHome : drawHome2)($app, A));
  }
  function drawHome($app, A) {
    const t = A.t, esc = A.esc, lang = A.S.lang;
    const ix = IDX[lang] || IDX.en; const ready = UNITS.map((_, i) => !ix || avail(A, i + 1));
    const mins = UNITS.reduce((s, _, i) => { const c = chap(lang, i + 1) || chap('en', i + 1); return s + (c ? c.min : 35); }, 0);
    const labs = [...new Set(UNITS.flatMap(u => u.labs))];
    const done = UNITS.filter((_, i) => unitDone(A, i + 1)).length; const g = grade(A);
    const nextN = (UNITS.findIndex((_, i) => ready[i] && !unitDone(A, i + 1)) + 1) || 1;
    const offline = !ix;
    const ex = c => { const b = bestExam(A, c); return b ? `${t(T.best)} <b>${b}</b> / ${PASSMARK[c]}` : t(T.notYet); };
    $app.innerHTML = `<div class="wrap cr">
      <div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.u('home')}</button> › <span>${t(T.course)}</span></div>
      <div class="cr-hero"><div class="cr-hero-t">${volSel(A)}<span class="cr-kicker">${t(T.course)}</span><h1>${t(T.title)}</h1><p class="cr-sub">${t(T.sub)}</p><p>${t(T.intro)}</p>
        <div class="cr-stats"><span><b>${UNITS.length}</b> ${t(T.units)}</span><span><b>${Math.round(mins / 60)}</b> ${t(T.hours)}</span><span><b>${labs.length}</b> ${t(T.labs)}</span><span><b>2</b> ${t(T.exams)}</span></div></div>
        <div class="cr-prog"><h3>${t(T.yourProg)}</h3><div class="cr-big">${ring(Math.round(done / UNITS.length * 100), 92)}<div><b>${done}/${UNITS.length}</b><small>${t(T.unitsDone)}</small></div></div>
          <p>${t(T.grade)}: <b>${g.total}%</b></p><button class="btn cr-cont" data-go="${PFX()}${nextN}">${done || Object.keys(st(A)).length ? t(T.contNext) + ': ' + t(T.unit) + ' ' + nextN : t(T.start)} →</button><button class="btn ghost cr-book" data-go="read-${VOL}">${UIC('book', 16)} ${t(TL('Read as a book · Audiobook|Ler como livro · Audiolivro|Leer como libro · Audiolibro'))}</button></div></div>
      ${offline ? `<div class="fb bad">${t(T.offline)}</div>` : ''}
      <h2>${t(T.unitsH)}</h2>
      <div class="cr-units">${UNITS.map((u, i) => { const n = i + 1; const c = chap(lang, n) || chap('en', n); const s = unitState(A, n); return ready[i]
        ? `<button class="cr-unit ${s}" data-go="${PFX()}${n}"><span class="cr-n">${n}</span><span class="cr-ut"><b>${esc(c ? c.title : t(TITLES[i]))}</b><small>${c ? c.min + ' ' + t(T.min) + ' · ' : ''}${c ? c.rq : 30} ${t(T.tabRev).toLowerCase()} · ${u.labs.length} ${t(T.labs)}</small></span><span class="cr-st ${s}">${s === 'done' ? UIC('check', 16) + ' ' + t(T.done) : s === 'inprog' ? ring(unitPct(A, n), 26) : ''}</span></button>`
        : `<div class="cr-unit locked"><span class="cr-n">${n}</span><span class="cr-ut"><b>${esc(t(TITLES[i]))}</b><small>${t(T.writing)}</small></span><span class="cr-st">◷</span></div>`; }).join('')}</div>
      <div class="cr-cols">
        <div class="panel"><h3>${t(T.outcomesH)}</h3><ul class="cr-list">${T.outcomes.map(o => `<li>${t(o)}</li>`).join('')}</ul></div>
        <div class="panel"><h3>${t(T.howH)}</h3><ol class="cr-list">${T.how.map(o => `<li>${t(o)}</li>`).join('')}</ol></div>
      </div>
      <div class="panel"><h3>${t(T.schedH)}</h3><p class="muted">${t(T.schedP)}</p><div class="cr-weeks">${SCHED.map((w, i) => `<div class="cr-week"><b>${t(T.week)} ${i + 1}</b><span>${w.map(n => `<button class="linkbtn" data-go="${PFX()}${n}">${n}. ${esc(t(TITLES[n - 1]))}</button>`).join('<br>')}</span></div>`).join('')}<div class="cr-week"><b>${t(T.week)} 13</b><span>${t(T.finalWeek)}</span></div></div></div>
      <div class="cr-cols">
        <div class="panel"><h3>${t(T.gradingH)}</h3><table class="cr-tbl"><tbody>
          <tr><td>${t(T.gRead)}</td><td>10%</td><td>${g.rd}%</td></tr><tr><td>${t(T.gRev)}</td><td>20%</td><td>${g.rv}%</td></tr><tr><td>${t(T.gQuiz)}</td><td>30%</td><td>${g.qz}%</td></tr><tr><td>${t(T.gLab)}</td><td>15%</td><td>${g.lb}%</td></tr><tr><td>${t(T.gExam)}</td><td>25%</td><td>${g.ex}%</td></tr>
          <tr class="tot"><td>${t(T.grade)}</td><td>100%</td><td><b>${g.total}%</b></td></tr></tbody></table></div>
        <div class="panel"><h3>${t(T.certH)}</h3><p>${t(T.certP)}</p><p>Core 1: ${ex('c1')}<br>Core 2: ${ex('c2')}</p><button class="btn ghost" data-go="coverage">${t(T.examsBtn)} →</button></div>
      </div>
      <div class="panel"><h3>${t(T.gbH)}</h3><div class="cr-scroll" tabindex="0"><table class="cr-tbl cr-gb"><thead><tr><th>${t(T.unit)}</th><th>${t(T.read)}</th><th>${t(T.review)}</th><th>${t(T.quiz)}</th><th>${t(T.labs)}</th><th>${t(T.status)}</th></tr></thead><tbody>
        ${UNITS.map((un, i) => { const n = i + 1; const u = us(A, n); const c = chap(lang, n) || chap('en', n); const s = unitState(A, n); return `<tr><td>${n}. ${esc(t(TITLES[i]))}</td><td>${c ? Math.min(100, u.read) + '%' : '–'}</td><td>${c && Object.keys(u.rv || {}).length ? revPct(u, c.rq) + '%' : '–'}</td><td>${u.q ? u.q + '%' : '–'}</td><td>${un.labs.filter(id => labOk(A, id)).length}/${un.labs.length}</td><td>${c ? t(T[s]) : t(T.writing)}</td></tr>`; }).join('')}</tbody></table></div></div>
      <div class="panel"><h3>${t(T.libraryH)}</h3><p>${t(T.libraryP)}</p><button class="btn ghost" data-go="library">${t(T.libraryH)} →</button></div>
    </div>`;
    A.bindGo($app); bindVol($app, A);
  }


  // ---------- Volume 2+ home (table of contents and progress) ----------
  function drawHome2($app, A) {
    const t = A.t, esc = A.esc, lang = A.S.lang;
    const ix = IDX[lang] || IDX.en; const ready = UNITS.map((_, i) => !!ix && avail(A, i + 1));
    const nReady = ready.filter(Boolean).length;
    const mins = UNITS.reduce((s, _, i) => { const c = chap(lang, i + 1) || chap('en', i + 1); return s + (c ? c.min : 0); }, 0);
    const done = UNITS.filter((_, i) => unitDone(A, i + 1)).length;
    const nextN = (UNITS.findIndex((_, i) => ready[i] && !unitDone(A, i + 1)) + 1) || 1;
    const qn = UNITS.reduce((s, _, i) => s + ((chap(lang, i + 1) || chap('en', i + 1) || { rq: 0 }).rq), 0);
    $app.innerHTML = `<div class="wrap cr">
      <div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.u('home')}</button> › <button data-go="library">${t(T.libraryH)}</button> › <span>${esc(t(VC().l))}</span></div>
      <div class="cr-hero"><div class="cr-hero-t">${volSel(A)}<span class="cr-kicker">${t(T.libraryH)}</span><h1>${esc(ix ? ix.title : t(VC().l))}</h1><p class="cr-sub">${esc(ix ? ix.sub : '')}</p>
        <p>${t(TL(`Every chapter opens here to read or listen to, with its figures, review questions with model answers, a practice quiz and matching labs.|Cada capítulo abre aqui para ler ou ouvir, com figuras, questões de revisão com respostas modelo, um quiz de prática e laboratórios relacionados.|Cada capítulo se abre aquí para leer o escuchar, con sus figuras, preguntas de repaso con respuestas modelo, un cuestionario de práctica y laboratorios relacionados.`))}</p>
        <div class="cr-stats"><span><b>${nReady}</b> ${t(TL('chapters|capítulos|capítulos'))}</span><span><b>${Math.round(mins / 60)}</b> ${t(T.hours)}</span><span><b>${qn}</b> ${t(T.tabRev).toLowerCase()}</span></div></div>
        <div class="cr-prog"><h3>${t(T.yourProg)}</h3><div class="cr-big">${ring(Math.round(done / UNITS.length * 100), 92)}<div><b>${done}/${UNITS.length}</b><small>${t(T.unitsDone)}</small></div></div>
          <button class="btn cr-cont" data-go="${PFX()}${nextN}">${done || Object.keys(st(A)).length ? t(T.contNext) + ': ' + t(T.unit) + ' ' + nextN : t(T.start)} →</button><button class="btn ghost cr-book" data-go="read-${VOL}">${UIC('book', 16)} ${t(TL('Read as a book · Audiobook|Ler como livro · Audiolivro|Leer como libro · Audiolibro'))}</button></div></div>
      ${!ix ? `<div class="fb bad">${t(T.offline)}</div>` : ''}
      <h2>${t(TL('Chapters|Capítulos|Capítulos'))}</h2>
      <div class="cr-units">${UNITS.map((u, i) => { const n = i + 1; const c = chap(lang, n) || chap('en', n); const s = unitState(A, n); return ready[i]
        ? `<button class="cr-unit ${s}" data-go="${PFX()}${n}"><span class="cr-n">${n}</span><span class="cr-ut"><b>${esc(c.title)}</b><small>${c.min} ${t(T.min)} · ${c.rq} ${t(T.tabRev).toLowerCase()}</small></span><span class="cr-st ${s}">${s === 'done' ? UIC('check', 16) + ' ' + t(T.done) : s === 'inprog' ? ring(unitPct(A, n), 30) : '→'}</span></button>`
        : `<div class="cr-unit locked"><span class="cr-n">${n}</span><span class="cr-ut"><b>${esc(t(TITLES[i]))}</b><small>${t(T.writing)}</small></span><span class="cr-st">◷</span></div>`; }).join('')}</div>
      <div class="panel"><h3>${t(T.libraryH)}</h3><p>${t(TL('Switch volumes with the menu at the top of this page or of any chapter.|Troque de volume pelo menu no alto desta página ou de qualquer capítulo.|Cambia de volumen con el menú en la parte superior de esta página o de cualquier capítulo.'))}</p><button class="btn ghost" data-go="library">${t(T.libraryH)} →</button></div>
    </div>`;
    A.bindGo($app); bindVol($app, A);
  }

  // ---------- unit page ----------
  let reading = null; // active listen session
  function stopListen() { if (reading) { reading.stop(); reading = null; } }
  window.addEventListener('hashchange', () => stopListen());

  function unit($app, A, n, tab, vol) {
    stopListen(); useVol(vol);
    const t = A.t; tab = tab || 'read';
    if (!UNITS[n - 1]) { A.go(HOMEGO()); return; }
    $app.innerHTML = `<div class="wrap cr"><p class="muted sk-t">${t(T.loading)}</p><div class="sk" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div></div>`;
    loadIndex(A.S.lang).then(() => {
      const lang = A.S.lang; const useLang = chap(lang, n) ? lang : (chap('en', n) ? 'en' : null);
      if (!useLang) { drawUnit($app, A, n, tab, null, lang, !(IDX[lang] || IDX.en)); return; }
      getJSON(`book/${VOL}/${useLang}/ch${String(n).padStart(2, '0')}.json`).then(d => {
        // only a failed download means "offline"; a problem while drawing the chapter is reported as what it is
        try { drawUnit($app, A, n, tab, d, useLang); } catch (err) { try { console.error(err); } catch (e) {} $app.innerHTML = `<div class="wrap cr"><div class="fb bad">${A.t(['Something went wrong while opening this chapter. Please reload the page; if it happens again, use Report a problem in Settings.', 'Algo deu errado ao abrir este capítulo. Recarregue a página; se acontecer de novo, use Relatar um problema em Configurações.', 'Algo salió mal al abrir este capítulo. Recarga la página; si vuelve a ocurrir, usa Informar de un problema en Configuración.'])}</div><p><button class="btn ghost" data-go="${HOMEGO()}">${A.t(['Back', 'Voltar', 'Volver'])}</button></p></div>`; A.bindGo && A.bindGo($app); }
      }, () => drawUnit($app, A, n, tab, null, lang, true));
    });
  }

  function drawUnit($app, A, n, tab, d, useLang, failed) {
    const t = A.t, esc = A.esc; const u = us(A, n); const un = UNITS[n - 1];
    const head = `<div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.u('home')}</button> › <button data-go="${HOMEGO()}">${VOL === 'vol1' ? t(T.course) : esc(t(VC().l))}</button> › <span>${t(T.unit)} ${n}</span></div>${volSel(A)}`;
    if (!d) {
      $app.innerHTML = `<div class="wrap cr">${head}<h1><span class="cr-n big">${n}</span> ${esc(t(TITLES[n - 1]))}</h1><div class="panel">${failed ? t(T.offline) : t(T.soon)}</div>${pracHtml(A, n)}<p class="row">${n > 1 ? `<button class="btn ghost" data-go="${PFX()}${n - 1}">← ${t(T.prevUnit)}</button>` : ''}<button class="btn ghost" data-go="course">${t(T.course)}</button></p></div>`;
      A.bindGo($app); bindVol($app, A); return;
    }
    const c = chap(useLang, n);
    const short = TQX.on('look'); const tabs = [['read', short ? TL('Read|Ler|Leer') : T.tabRead], ['rev', short ? TL('Review|Revisão|Repaso') : T.tabRev], ['quiz', short ? TL('Quiz|Quiz|Quiz') : T.tabQuiz], ['prac', short ? TL('Labs|Prática|Práctica') : T.tabPrac]];
    const ok = { read: u.read >= 90, rev: revSeen(u, d.rq.length) && revPct(u, d.rq.length) >= 70, quiz: (u.q || 0) >= 70, prac: un.labs.every(id => labOk(A, id)) };
    $app.innerHTML = `<div class="wrap cr cr-unitpage">${head}
      <div class="cr-uhead"><span class="cr-n big">${n}</span><div><span class="cr-kicker">${t(T.unit)} ${n} · ${c ? c.min + ' ' + t(T.min) : ''}</span><h1>${esc(d.title)}</h1></div></div>
      ${useLang !== A.S.lang ? `<div class="fb">${t(T.otherLang)}</div>` : ''}
      <div class="steps cr-tabs" role="tablist">${tabs.map(([k, l]) => `<button role="tab" data-tab="${k}" class="${tab === k ? 'on' : ''} ${ok[k] ? 'ok' : ''}" aria-selected="${tab === k}">${t(l)}${k === 'rev' && !short ? ` (${d.rq.length})` : ''}${ok[k] ? ' ✓' : ''}</button>`).join('')}</div>
      <div class="cr-check"><b>${t(T.checklist)}:</b> <span class="${ok.read ? 'ok' : ''}">${ok.read ? '✓' : '○'} ${t(T.ckRead)}</span> <span class="${ok.rev ? 'ok' : ''}">${ok.rev ? '✓' : '○'} ${t(T.ckRev)}</span> <span class="${ok.quiz ? 'ok' : ''}">${ok.quiz ? '✓' : '○'} ${t(T.ckQuiz)}</span></div>
      <div id="cr-stage"></div>
      <div class="row cr-unav">${n > 1 ? `<button class="btn ghost" data-go="${PFX()}${n - 1}">← ${t(T.prevUnit)}</button>` : ''}<span class="spacer"></span>${n < UNITS.length ? `<button class="btn ghost" data-go="${PFX()}${n + 1}">${t(T.nextUnit)} →</button>` : ''}</div></div>`;
    $app.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => { stopListen(); history.replaceState(null, '', '#' + PFX() + n + (b.dataset.tab === 'read' ? '' : '-' + b.dataset.tab)); drawUnit($app, A, n, b.dataset.tab, d, useLang); window.scrollTo({ top: 0 }); });
    const stage = $app.querySelector('#cr-stage');
    if (tab === 'read') readTab(stage, A, n, d, useLang);
    else if (tab === 'rev') revTab(stage, A, n, d, useLang);
    else if (tab === 'quiz') quizTab(stage, A, n);
    else stage.innerHTML = pracHtml(A, n);
    A.bindGo($app); bindVol($app, A);
  }

  function markDoneMaybe(A, n) {
    const c = st(A); const was = c['done' + n];
    if (!was && unitDone(A, n)) { c['done' + n] = 1; A.save(); A.addXP && A.addXP(50); A.play && A.play('win'); A.confetti && A.confetti(); A.toast && A.toast('🎓 ' + A.t(T.unitDone)); const cc = chap(A.S.lang, n) || chap('en', n); if (window.V13 && cc) setTimeout(() => V13.offer('chapter', cc.title, VOL === 'vol1' ? A.t(T.title) : A.t(VC().l)), 1500); }
  }

  // ----- Read & listen -----
  function readTab(stage, A, n, d, lang) {
    const t = A.t, esc = A.esc; const u = us(A, n);
    const lsGet = (k, d) => { try { return +(localStorage.getItem(k) || d) || d; } catch (e) { return d; } };
    let fs = lsGet('tq-read-fs', 100); let rate = lsGet('tq-read-rate', 1);
    const secs = (chap(lang, n) || { sec: [] }).sec;
    stage.innerHTML = `<div class="cr-bar"><button class="btn small cr-listen" aria-pressed="false">${UIC('sound', 16)} ${t(T.listen)}</button>
        <label class="cr-sel"><span class="sr">${t(T.contents)}</span><select class="cr-toc"><option value="">${t(T.contents)}</option>${secs.map(s => `<option value="${esc(s.id)}">${esc(s.t)}</option>`).join('')}</select></label>
        <span class="spacer"></span><button class="btn small ghost cr-rate" title="${t(T.speed)}">${rate}×</button><button class="btn small ghost cr-fs" data-d="-10" aria-label="${t(T.size)} −">A−</button><button class="btn small ghost cr-fs" data-d="10" aria-label="${t(T.size)} +">A+</button>
        <div class="cr-readbar" aria-hidden="true"><i style="width:${Math.min(100, u.read)}%"></i></div></div>
      ${BOOKMUSIC.button(A, 'cr-bgm', true)}
      <p class="muted cr-hint">${t(T.listenHint)}</p>
      <article class="bk-read" lang="${lang}" style="font-size:${fs}%">${d.html}</article>
      <div class="panel cr-end"><p>${t(T.endRead)}</p><button class="btn" data-tab2="rev">${t(T.tabRev)} →</button></div>`;
    BOOKMUSIC.bind(stage, A);
    const art = stage.querySelector('.bk-read'); const bar = stage.querySelector('.cr-readbar i');
    art.querySelectorAll('h2,h3').forEach(h => h.style.scrollMarginTop = 'calc(var(--tbh, 62px) + 70px)');
    art.querySelectorAll('a[href^="http"]').forEach(a => { a.target = '_blank'; a.rel = 'noopener noreferrer'; });
    stage.querySelectorAll('.cr-fs').forEach(b => b.onclick = () => { fs = Math.max(80, Math.min(150, fs + +b.dataset.d)); art.style.fontSize = fs + '%'; try { localStorage.setItem('tq-read-fs', fs); } catch (e) {} });
    stage.querySelector('.cr-rate').onclick = e => { const R = [0.85, 1, 1.15, 1.3, 1.5]; rate = R[(R.indexOf(rate) + 1) % R.length]; e.target.textContent = rate + '×'; try { localStorage.setItem('tq-read-rate', rate); } catch (er) {} if (reading && reading.file) FX.audioEl().playbackRate = rate; else if (reading) { const at = reading.at(); stopListen(); listen(at); } };
    stage.querySelector('.cr-toc').onchange = e => { const el = e.target.value && art.querySelector('#' + CSS.escape(e.target.value)); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); e.target.value = ''; };
    stage.querySelector('[data-tab2]').onclick = () => { const b = document.querySelector('[data-tab="rev"]'); if (b) b.click(); };
    // reading progress: furthest point scrolled
    let saveT = 0;
    const onScroll = () => {
      if (!art.isConnected) { window.removeEventListener('scroll', onScroll); return; }
      const r = art.getBoundingClientRect(); const p = Math.max(0, Math.min(100, Math.round((window.innerHeight - r.top) / r.height * 100)));
      if (p > u.read) { u.read = p; bar.style.width = p + '%'; clearTimeout(saveT); saveT = setTimeout(() => { A.save(); markDoneMaybe(A, n); }, 800); }
    };
    window.addEventListener('scroll', onScroll, { passive: true }); setTimeout(onScroll, 300);
    // Listen: speak the chapter block by block, highlighting and following along
    // Blocks read aloud: tagged by the book export (data-a), or found by tag name for older files
    const tagged = art.querySelectorAll('[data-a]');
    const blocks = tagged.length ? [...tagged] : [...art.querySelectorAll('h1,h2,h3,h4,p,li,figcaption,.box-h,td,th')].filter(el => !el.closest('svg') && !(el.tagName === 'LI' && el.querySelector('p')) && !(el.tagName === 'P' && el.closest('td,th')) && el.textContent.trim().length > 1);
    const byKey = {}; blocks.forEach((el, i) => { el.dataset.bi = i; if (el.dataset.a) byKey[el.dataset.a] = i; });
    const btn = stage.querySelector('.cr-listen');
    let startAt = -1;
    const clean = s => s.replace(/\s+/g, ' ').replace(/→/g, ', ').replace(/[•·]/g, ', ').trim();
    function firstVisible() { for (let i = 0; i < blocks.length; i++) { const r = blocks[i].getBoundingClientRect(); if (r.bottom > 80) return i; } return 0; }
    function setBtn(on) { BOOKMUSIC.narrating(on); btn.classList.toggle('on', on); btn.setAttribute('aria-pressed', on); btn.innerHTML = on ? `❚❚ ${t(T.pause)}` : `${UIC('sound', 16)} ${t(T.listen)}`; }
    function hl(bi) { const cur = art.querySelector('.cr-hl'); const el = blocks[bi]; if (!el || cur === el) return; if (cur) cur.classList.remove('cr-hl'); el.classList.add('cr-hl'); const r = el.getBoundingClientRect(); if (r.top < 70 || r.bottom > window.innerHeight - 40) el.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
    const unhl = () => art.querySelectorAll('.cr-hl').forEach(e => e.classList.remove('cr-hl'));

    // --- Recorded audiobook (pre-made MP3 + timings): free, works on every phone ---
    const base = `book/${VOL}/${lang}/audio/ch${String(n).padStart(2, '0')}`;
    let marks = null; // [[blockIndex, startSeconds], ...]
    const fmt = x => { x = Math.max(0, Math.floor(x || 0)); return Math.floor(x / 60) + ':' + String(x % 60).padStart(2, '0'); };
    if (tagged.length && /^https?:$/.test(location.protocol)) getJSON(base + '.json').then(j => {
      if (!art.isConnected || !j || !j.m) return;
      marks = j.m.map(([k, s0]) => [byKey[k], s0]).filter(x => x[0] !== undefined).sort((a, b) => a[1] - b[1]);
      const bar = document.createElement('div'); bar.className = 'cr-player';
      bar.innerHTML = `<input type="range" min="0" max="${Math.round(j.dur)}" value="0" step="1" aria-label="${t(TL('Position|Posição|Posición'))}"><span class="cr-time">0:00 / ${fmt(j.dur)}</span><button class="btn small ghost cr-b15" aria-label="−15 s">↺15</button><button class="btn small ghost cr-f15" aria-label="+15 s">15↻</button>`;
      // phones: the player docks at the bottom of the screen, so it must sit outside the blurred toolbar (a blur would anchor it to the toolbar)
      if (window.matchMedia && matchMedia('(max-width:760px)').matches) { bar.classList.add('dock'); stage.querySelector('.cr-bar').after(bar); } else stage.querySelector('.cr-readbar').before(bar);
      stage.querySelector('.cr-hint').textContent = t(TL('Recorded audiobook: listening starts where you are reading. Tap a paragraph to jump there. Keeps playing with the screen off.|Audiolivro gravado: a leitura começa onde você está lendo. Toque num parágrafo para pular até ele. Continua tocando com a tela desligada.|Audiolibro grabado: la lectura empieza donde estás leyendo. Toca un párrafo para saltar a él. Sigue sonando con la pantalla apagada.'));
      const range = bar.querySelector('input'), tm = bar.querySelector('.cr-time');
      range.oninput = () => { const el = FX.audioEl(); if (reading && reading.file) el.currentTime = +range.value; else startFile(+range.value); };
      bar.querySelector('.cr-b15').onclick = () => { const el = FX.audioEl(); if (reading && reading.file) el.currentTime = Math.max(0, el.currentTime - 15); };
      bar.querySelector('.cr-f15').onclick = () => { const el = FX.audioEl(); if (reading && reading.file) el.currentTime = Math.min(j.dur, el.currentTime + 15); };
      stage._tick = cur => { range.value = Math.floor(cur); tm.textContent = fmt(cur) + ' / ' + fmt(j.dur); };
    }).catch(() => {});
    const markAt = sec => { let lo = 0, hi = marks.length - 1, ans = 0; while (lo <= hi) { const mid = (lo + hi) >> 1; if (marks[mid][1] <= sec + 0.05) { ans = mid; lo = mid + 1; } else hi = mid - 1; } return marks[ans]; };
    const startOf = bi => { let best = null; for (const m of marks) { if (m[0] >= bi) { best = m; break; } } return best ? best[1] : 0; };
    function startFile(at) {
      const el = FX.audioEl(); FX.stopSpeech();
      const url = base + '.mp3';
      if (!el.src || !el.src.endsWith(url)) el.src = url;
      try { el.preservesPitch = true; } catch (e) {}
      el.playbackRate = rate;
      const seek = () => { try { el.currentTime = at; } catch (e) {} };
      if (el.readyState >= 1) seek(); else el.addEventListener('loadedmetadata', seek, { once: true });
      el.ontimeupdate = () => { const cur = el.currentTime; if (window.V13 && Math.floor(cur) % 5 === 0) V13.audioPos(base, cur); const m = markAt(cur); if (m) hl(m[0]); stage._tick && stage._tick(cur); const p = Math.round(m ? (m[0] + 1) / blocks.length * 100 : 0); if (p > u.read) { u.read = p; bar.style.width = p + '%'; } };
      el.onended = () => { unhl(); setBtn(false); reading = null; u.read = 100; A.save(); markDoneMaybe(A, n); };
      el.onerror = () => { if (reading && reading.file) { reading = null; marks = null; setBtn(false); listen(firstVisible()); } };
      const pr = el.play(); if (pr && pr.catch) pr.catch(() => { setBtn(false); reading = null; });
      setBtn(true);
      try { if ('mediaSession' in navigator) { navigator.mediaSession.metadata = new MediaMetadata({ title: d.title, artist: 'TechQuest', album: VOL === 'vol1' ? t(T.title) : t(VC().l) }); navigator.mediaSession.setActionHandler('play', () => el.play()); navigator.mediaSession.setActionHandler('pause', () => el.pause()); navigator.mediaSession.setActionHandler('seekbackward', () => { el.currentTime -= 15; }); navigator.mediaSession.setActionHandler('seekforward', () => { el.currentTime += 15; }); } } catch (e) {}
      reading = { file: true, stop: () => { el.pause(); A.save(); unhl(); setBtn(false); }, at: () => { const m = markAt(el.currentTime); return m ? m[0] : 0; } };
    }

    // --- Device voice (fallback when the chapter has no recording yet) ---
    function listen(from) {
      if (marks) { const el = FX.audioEl(); const m = el.src && el.src.endsWith(base + '.mp3') && el.currentTime > 1 ? markAt(el.currentTime) : null; if (m && Math.abs(m[0] - from) < 8) { startFile(el.currentTime); return; } const sv = window.V13 ? V13.audioPos(base) : 0; const ms = sv > 1 ? markAt(sv) : null; startFile(ms && Math.abs(ms[0] - from) < 8 ? sv : startOf(from)); return; }
      const list = [], map = [];
      for (let i = from; i < blocks.length; i++) { const tag = blocks[i].tagName; let txt = clean(blocks[i].textContent); if (/^H[1-4]$/.test(tag) && !/[.!?:]$/.test(txt)) txt += '.'; FX.sentences(txt).forEach(sn => { list.push(sn); map.push(i); }); }
      if (!list.length) return;
      let cur = from; setBtn(true);
      const h = FX.speakList(list, lang, { rate,
        onsentence: k => { cur = map[k]; hl(cur); },
        onend: () => { unhl(); setBtn(false); reading = null; u.read = 100; A.save(); markDoneMaybe(A, n); },
        onfail: () => { setBtn(false); reading = null; btn.insertAdjacentHTML('afterend', `<span class="fb bad cr-novoice">${navigator.onLine === false ? t(TL(`You're offline. The narration streams from the internet, so connect and try again. You can keep reading meanwhile.|Você está offline. A narração vem da internet; conecte-se e tente de novo. Enquanto isso, continue lendo.|Estás sin conexión. La narración llega por internet; conéctate y vuelve a intentarlo. Mientras tanto, sigue leyendo.`)) : t(TL(`Sound isn't available on this device. Check the volume and the silent switch, then try again.|O som não está disponível neste aparelho. Confira o volume e o modo silencioso e tente de novo.|El sonido no está disponible en este dispositivo. Revisa el volumen y el modo silencio y vuelve a intentarlo.`))}</span>`); } });
      reading = { stop: () => { h && h.stop && h.stop(); FX.stopSpeech(); unhl(); setBtn(false); }, at: () => cur };
    }
    blocks.forEach((el, i) => el.addEventListener('click', ev => { if (ev.target.closest('a,button')) return; startAt = i; if (reading) { if (reading.file && marks) FX.audioEl().currentTime = startOf(i); else { stopListen(); listen(i); } } }));
    btn.onclick = () => { if (reading) { stopListen(); return; } const nv = stage.querySelector('.cr-novoice'); if (nv) nv.remove(); listen(startAt >= 0 ? startAt : firstVisible()); startAt = -1; };
    if (window.V13) try { V13.reader(stage, art, { vol: VOL, lang, n, min: (chap(lang, n) || {}).min }); } catch (e) { try { console.error(e); } catch (e2) {} }
  }

  // ----- Review questions -----
  function revTab(stage, A, n, d, lang) {
    const t = A.t; const u = us(A, n); let only = false;
    function draw() {
      const total = d.rq.length; const got = Object.values(u.rv).filter(v => v === 1).length;
      stage.innerHTML = `<p>${t(T.revP)}</p><div class="cr-revtop"><b>${got}/${total}</b> ${t(T.revScore)} <div class="progress" style="flex:1"><i style="width:${Math.round(got / total * 100)}%"></i></div><button class="btn small ghost cr-only">${only ? t(T.revAll) : t(T.revAgain)}</button></div>
        <ol class="cr-rq" lang="${lang}">${d.rq.map((q, i) => (only && u.rv[i] === 1) ? '' : `<li class="cr-q ${u.rv[i] === 1 ? 'good' : u.rv[i] === 0 ? 'bad' : ''}" value="${i + 1}"><div class="cr-qq">${q.q}</div>
          <div class="cr-qa" ${u.rv[i] === undefined ? 'hidden' : ''}><b>${t(T.answer)}:</b> ${q.a}</div>
          <div class="row">${u.rv[i] === undefined ? `<button class="btn small ghost cr-show" data-i="${i}">${t(T.show)}</button>` : ''}<button class="btn small cr-mk" data-i="${i}" data-v="1" ${u.rv[i] === undefined ? 'hidden' : ''}>✓ ${t(T.got)}</button><button class="btn small ghost cr-mk" data-i="${i}" data-v="0" ${u.rv[i] === undefined ? 'hidden' : ''}>↺ ${t(T.miss)}</button></div></li>`).join('')}</ol>`;
      stage.querySelector('.cr-only').onclick = () => { only = !only; draw(); };
      stage.querySelectorAll('.cr-show').forEach(b => b.onclick = () => { const li = b.closest('li'); li.querySelector('.cr-qa').hidden = false; li.querySelectorAll('.cr-mk').forEach(x => x.hidden = false); b.remove(); });
      stage.querySelectorAll('.cr-mk').forEach(b => b.onclick = () => { const i = +b.dataset.i; u.rv[i] = +b.dataset.v; A.save(); A.play && A.play(u.rv[i] ? 'ok' : 'click'); const li = b.closest('li'); li.classList.toggle('good', u.rv[i] === 1); li.classList.toggle('bad', u.rv[i] === 0); const got2 = Object.values(u.rv).filter(v => v === 1).length; stage.querySelector('.cr-revtop b').textContent = got2 + '/' + total; stage.querySelector('.cr-revtop .progress i').style.width = Math.round(got2 / total * 100) + '%'; markDoneMaybe(A, n); });
    }
    draw();
  }

  // ----- Unit quiz (from the exam-level question bank) -----
  function pool(n) {
    const un = UNITS[n - 1]; const B = (window.V9DATA && V9DATA.BANK) || [];
    const inDom = B.filter(q => un.doms.includes(q.dom));
    const txt = q => [q.q && q.q[0], ...(q.o || []).map(o => o && o[0])].join(' ');
    const hit = inDom.filter(q => un.kw.test(txt(q)));
    return hit.length >= 12 ? hit : hit.concat(inDom.filter(q => !hit.includes(q)));
  }
  function quizTab(stage, A, n) {
    const t = A.t; const u = us(A, n); const P = pool(n);
    const N = Math.min(12, P.length);
    stage.innerHTML = `<div class="panel"><p>${t(T.quizP)}</p><p>${N} ${t(TL(`questions|questões|preguntas`))}${u.q ? ` · ${t(T.bestScore)}: <b>${u.q}%</b>` : ''}</p><button class="btn cr-qs">${t(T.quizStart)}</button></div>`;
    stage.querySelector('.cr-qs').onclick = () => run();
    function run() {
      const qs = A.shuffle(P.slice()).slice(0, N).map(q => ({ q, order: A.shuffle(q.o.map((_, k) => k)) }));
      let i = 0, score = 0;
      function draw() {
        const { q, order } = qs[i];
        stage.innerHTML = `<div class="quiz"><div class="qtop"><span>${i + 1} ${t(T.qOf)} ${qs.length}</span><span>${score} ✓</span></div><div class="progress" style="height:8px;margin-bottom:14px"><i style="width:${Math.round(i / qs.length * 100)}%"></i></div>
          <div class="q" id="crq">${A.t(q.q)}</div><div class="opts" role="radiogroup" aria-labelledby="crq">${order.map((k, j) => `<button role="radio" aria-checked="false" data-k="${k}"><span class="L">${'ABCDEF'[j]}</span><span>${A.t(q.o[k])}</span></button>`).join('')}</div><div class="cr-fb"></div></div>`;
        stage.querySelectorAll('.opts button').forEach(b => b.onclick = () => {
          const k = +b.dataset.k; const good = k === q.a; if (good) score++;
          stage.querySelectorAll('.opts button').forEach(x => { x.disabled = true; const kk = +x.dataset.k; if (kk === q.a) x.classList.add('right'); else if (kk === k) x.classList.add('wrong'); });
          b.setAttribute('aria-checked', 'true'); A.play && A.play(good ? 'ok' : 'bad'); V9.qhook && V9.qhook(A, q, good);
          stage.querySelector('.cr-fb').innerHTML = `<div class="fb ${good ? 'good' : 'bad'}"><b>${t(good ? T.right : T.wrong)}</b> ${A.t(q.why ? q.why[k] : q.e)}${!good && q.why ? `<br><b>✓ ${A.t(q.o[q.a])}:</b> ${A.t(q.why[q.a])}` : ''}</div><p><button class="btn cr-nx">${i < qs.length - 1 ? t(T.next) : t(T.finish)} →</button></p>`;
          const nx = stage.querySelector('.cr-nx'); nx.focus(); nx.onclick = () => { if (i < qs.length - 1) { i++; draw(); } else end(); };
        });
      }
      function end() {
        const pct = Math.round(score / qs.length * 100); const pass = pct >= 70;
        if (pct > (u.q || 0)) { u.q = pct; A.save(); }
        if (pass) { A.play && A.play('win'); A.confetti && A.confetti(); } else A.play && A.play('bad');
        stage.innerHTML = `<div class="panel cr-qres"><div class="ex-score ${pass ? 'good' : 'bad'}"><b>${pct}%</b><small>${score}/${qs.length}</small></div><p><b>${t(pass ? T.passed : T.failed)}</b></p><p>${t(T.bestScore)}: <b>${u.q}%</b></p><p class="row"><button class="btn ghost cr-again">${t(T.again)}</button></p></div>`;
        stage.querySelector('.cr-again').onclick = run; markDoneMaybe(A, n);
      }
      draw();
    }
  }

  // ----- Labs & lessons -----
  function pracHtml(A, n) {
    const t = A.t, esc = A.esc; const un = UNITS[n - 1]; const LABS = (window.V9 && V9.LABS) || {};
    const labs = un.labs.filter(id => LABS[id]); const mods = un.mods.map(id => A.findMod(id)).filter(Boolean);
    return `<div class="panel"><h3>${t(T.labsH)}</h3><div class="cr-links">${labs.map(id => `<button class="cr-link ${labOk(A, id) ? 'ok' : ''}" data-go="lab-${id}"><b>${esc(t(LABS[id].t))}</b><small>${esc(t(LABS[id].d))}</small><span>${labOk(A, id) ? '✓' : '→'}</span></button>`).join('')}</div></div>
      <div class="panel"><h3>${t(T.lessonsH)}</h3><div class="cr-links">${mods.map(({ m }) => `<button class="cr-link ${A.isDone(m.id) ? 'ok' : ''}" data-go="m-${m.id}"><b>${m.icon || ''} ${esc(t(m.title))}</b>${m.sub ? `<small>${esc(t(m.sub))}</small>` : ''}<span>${A.isDone(m.id) ? '✓' : '→'}</span></button>`).join('')}</div></div>`;
  }

  // ---------- lesson → chapter link ----------
  function lessonLink(modId, t) {
    const i = UNITS1.findIndex(u => u.mods.includes(modId)); if (i < 0) return '';
    return `<button class="cr-lesson-link" data-go="ch-${i + 1}">${UIC('book', 18)}<span><b>${t(T.fullCh)}</b><small>${t(T.unit)} ${i + 1}: ${t(TITLES1[i])}</small></span><span>→</span></button>`;
  }

  window.V11 = { T, UNITS: UNITS1, VOLLIST, home, unit, lessonLink, grade, unitDone, stopListen, _idx: () => IDX };
})();
