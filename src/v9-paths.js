/* v9.2 Career pathways. Each pathway is a checklist of the topics official programs teach
   (CompTIA objectives, Google IT Support course topics, Cisco NetAcad career paths, Microsoft Learn skills),
   mapped to TechQuest lessons. Status: c = covered, p = partial, m = missing (links to a free official course meanwhile).
   Topic names only: no content copied from those programs. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const L = V9.L;
  const T = {
    title: TL(`Career pathways|Trilhas de carreira|Rutas de carrera`),
    intro: TL(`Pick the job you want. Each pathway lists every topic the official courses and exams expect, and shows what TechQuest teaches today.|Escolha o emprego que você quer. Cada trilha lista todos os assuntos que os cursos e provas oficiais pedem e mostra o que o TechQuest já ensina.|Elige el empleo que quieres. Cada ruta lista todos los temas que piden los cursos y exámenes oficiales y muestra lo que TechQuest ya enseña.`),
    covered: TL(`covered in TechQuest|coberto no TechQuest|cubierto en TechQuest`), you: TL(`your progress|seu progresso|tu progreso`), prepares: TL(`Prepares for|Prepara para|Prepara para`), jobs: TL(`Jobs|Empregos|Empleos`),
    choose: TL(`Make this my path|Usar como minha trilha|Usar como mi ruta`), mine: TL(`My path|Minha trilha|Mi ruta`), clear: TL(`Stop following this path|Deixar de seguir esta trilha|Dejar de seguir esta ruta`),
    st: { c: TL(`In TechQuest|No TechQuest|En TechQuest`), p: TL(`Partly in TechQuest|Parte no TechQuest|En parte en TechQuest`), m: TL(`Coming soon. Learn it free here:|Em breve. Aprenda grátis aqui:|Pronto. Apréndelo gratis aquí:`) },
    alsoFree: TL(`Also learn free:|Aprenda grátis também:|Aprende gratis también:`), honest: TL(`We show what's missing on purpose, so you always know where to learn it for free.|Mostramos o que falta de propósito, para você sempre saber onde aprender de graça.|Mostramos lo que falta a propósito, para que siempre sepas dónde aprenderlo gratis.`),
    hours: TL(`hours|horas|horas`), lessons: TL(`lessons|lições|lecciones`), set: TL(`Your path is set. The Continue button now follows it.|Trilha definida. O botão Continuar agora segue ela.|Ruta definida. El botón Continuar ahora la sigue.`),
  };
  const NETACAD = 'https://www.netacad.com/';
  const MSL = 'https://learn.microsoft.com/training/';
  const LINKS = {
    ccstIT: [`Cisco NetAcad: IT Support career path (free)|Cisco NetAcad: trilha IT Support (grátis)|Cisco NetAcad: ruta IT Support (gratis)`, NETACAD],
    netTech: [`Cisco NetAcad: Network Technician career path (free)|Cisco NetAcad: trilha Network Technician (grátis)|Cisco NetAcad: ruta Network Technician (gratis)`, NETACAD],
    pt: [`Cisco Packet Tracer (free network simulator)|Cisco Packet Tracer (simulador grátis)|Cisco Packet Tracer (simulador gratis)`, 'https://www.netacad.com/cisco-packet-tracer'],
    messer: [`Professor Messer: free A+ / Network+ videos|Professor Messer: vídeos grátis de A+ / Network+|Professor Messer: videos gratis de A+ / Network+`, 'https://www.professormesser.com/'],
    md102: [`Microsoft Learn: MD-102 Endpoint Administrator (free)|Microsoft Learn: MD-102 (grátis)|Microsoft Learn: MD-102 (gratis)`, 'https://learn.microsoft.com/credentials/certifications/modern-desktop/'],
    secp8: [`CompTIA: Security+ V8 (SY0-801) exam objectives (free PDF)|CompTIA: objetivos da Security+ V8 (SY0-801) (PDF grátis)|CompTIA: objetivos de Security+ V8 (SY0-801) (PDF gratis)`, 'https://www.comptia.org/en-us/certifications/security/v8/'],
    owasp10: [`OWASP Top 10 (free)|OWASP Top 10 (grátis)|OWASP Top 10 (gratis)`, 'https://owasp.org/www-project-top-ten/'],
    cloudp: [`CompTIA: Cloud+ (CV0-004) exam objectives (free PDF)|CompTIA: objetivos da Cloud+ (CV0-004) (PDF grátis)|CompTIA: objetivos de Cloud+ (CV0-004) (PDF gratis)`, 'https://www.comptia.org/en-us/certifications/cloud/'],
    az900: [`Microsoft Learn: AZ-900 Azure Fundamentals (free)|Microsoft Learn: AZ-900 (grátis)|Microsoft Learn: AZ-900 (gratis)`, 'https://learn.microsoft.com/credentials/certifications/azure-fundamentals/'],
    winsrv: [`Microsoft Learn: Windows Server training (free)|Microsoft Learn: Windows Server (grátis)|Microsoft Learn: Windows Server (gratis)`, MSL + 'browse/?products=windows-server'],
    linux: [`Linux Foundation: free intro courses|Linux Foundation: cursos introdutórios grátis|Linux Foundation: cursos introductorios gratis`, 'https://training.linuxfoundation.org/resources/?_sft_content_type=free-course'],
    linuxEss: [`Cisco NetAcad: Linux Essentials (free)|Cisco NetAcad: Linux Essentials (grátis)|Cisco NetAcad: Linux Essentials (gratis)`, NETACAD],
    cyber: [`Cisco NetAcad: Junior Cybersecurity Analyst path (free)|Cisco NetAcad: trilha Junior Cybersecurity Analyst (grátis)|Cisco NetAcad: ruta Junior Cybersecurity Analyst (gratis)`, NETACAD],
    sc900: [`Microsoft Learn: SC-900 (free)|Microsoft Learn: SC-900 (grátis)|Microsoft Learn: SC-900 (gratis)`, 'https://learn.microsoft.com/credentials/certifications/security-compliance-and-identity-fundamentals/'],
    data: [`Cisco NetAcad: Data Analytics Essentials (free)|Cisco NetAcad: Data Analytics Essentials (grátis)|Cisco NetAcad: Data Analytics Essentials (gratis)`, NETACAD],
    python: [`Cisco NetAcad: Python Essentials 1 (free)|Cisco NetAcad: Python Essentials 1 (grátis)|Cisco NetAcad: Python Essentials 1 (gratis)`, 'https://www.netacad.com/courses/python-essentials-1'],
    excel: [`Microsoft Learn: Excel and data basics (free)|Microsoft Learn: Excel e noções de dados (grátis)|Microsoft Learn: Excel y bases de datos (gratis)`, MSL + 'browse/?terms=excel'],
    apple: [`Apple Training: Apple Device Support (free)|Apple Training: Apple Device Support (grátis)|Apple Training: Apple Device Support (gratis)`, 'https://training.apple.com/'],
    win: [`Microsoft Learn: Windows client training (free)|Microsoft Learn: Windows (grátis)|Microsoft Learn: Windows (gratis)`, MSL + 'windows/'],
  };
  // [topic, status, [module ids or 'lab-x'], linkKey]
  const P = [
    { id: 'found', ic: 'path', color: '#16A34A', h: 12,
      t: `Tech Foundations|Fundamentos de Tecnologia|Fundamentos de Tecnología`,
      d: `Start here. How computers, networks, software, data and security work.|Comece aqui. Como funcionam computadores, redes, software, dados e segurança.|Empieza aquí. Cómo funcionan las computadoras, redes, software, datos y seguridad.`,
      certs: 'CompTIA Tech+ (FC0-U71) · Cisco CCST (first steps)', jobs: `Any first tech role; school projects|Qualquer primeiro emprego em TI; projetos da escola|Cualquier primer empleo en TI; proyectos escolares`,
      items: [
        [`How a computer works: input, processing, output, storage|Como o computador funciona: entrada, processamento, saída, armazenamento|Cómo funciona una computadora: entrada, procesamiento, salida, almacenamiento`, 'c', ['hw1']],
        [`Computer parts|Peças do computador|Piezas de la computadora`, 'c', ['hw2']],
        [`Ports and peripherals|Portas e periféricos|Puertos y periféricos`, 'c', ['hw3', 'hw6']],
        [`Bits, bytes and binary|Bits, bytes e binário|Bits, bytes y binario`, 'c', ['st1']],
        [`Operating systems|Sistemas operacionais|Sistemas operativos`, 'c', ['os1']],
        [`Applications, software types and licenses|Aplicativos, tipos de software e licenças|Aplicaciones, tipos de software y licencias`, 'c', ['os1', 'sup2'], 'messer'],
        [`Networks and the internet|Redes e internet|Redes e internet`, 'c', ['net1', 'net2', 'net3']],
        [`Cloud basics|Noções de nuvem|Bases de la nube`, 'c', ['cl1', 'cl2']],
        [`Data and databases|Dados e bancos de dados|Datos y bases de datos`, 'c', ['st4', 'lab-sql']],
        [`Coding basics|Noções de programação|Bases de programación`, 'c', ['cdx', 'cd5']],
        [`Security basics|Noções de segurança|Bases de seguridad`, 'c', ['sec1', 'sec2', 'sec3']],
        [`AI basics|Noções de IA|Bases de IA`, 'c', ['ai1', 'ai2', 'ai3']],
        [`How large language models work|Como funcionam os grandes modelos de linguagem|Cómo funcionan los grandes modelos de lenguaje`, 'c', ['ai5']],
        [`AI careers and free certifications|Carreiras em IA e certificações grátis|Carreras en IA y certificaciones gratis`, 'c', ['ai9']],
        [`The troubleshooting method|O método de diagnóstico|El método de diagnóstico`, 'c', ['hd1']],
      ] },
    { id: 'support', ic: 'headset', color: '#2563EB', h: 100,
      t: `IT Support Technician|Técnico de Suporte de TI|Técnico de Soporte de TI`,
      d: `Fix computers, phones, printers and accounts, and help people. The most common first tech job.|Conserte computadores, celulares, impressoras e contas, e ajude pessoas. O primeiro emprego mais comum em TI.|Repara computadoras, teléfonos, impresoras y cuentas, y ayuda a personas. El primer empleo más común en TI.`,
      certs: 'CompTIA A+ (220-1201/1202) · Cisco CCST IT Support · Google IT Support topics', jobs: `Help desk, desktop support, field technician|Help desk, suporte de desktop, técnico de campo|Mesa de ayuda, soporte de escritorio, técnico de campo`,
      items: [
        [`Troubleshooting method|Método de diagnóstico|Método de diagnóstico`, 'c', ['hd1', 'hd2']],
        [`Customer service and communication|Atendimento e comunicação|Atención al cliente y comunicación`, 'c', ['job1']],
        [`Tickets, SLAs and documentation|Chamados, SLAs e documentação|Tickets, SLA y documentación`, 'c', ['job2', 'job3', 'lab-desk', 'itsm1', 'itsm2', 'lab-itsm']],
        [`Building and upgrading a PC|Montar e fazer upgrade de PC|Armar y mejorar una PC`, 'c', ['hw2', 'hw5']],
        [`BIOS / UEFI and boot problems|BIOS / UEFI e problemas de inicialização|BIOS / UEFI y problemas de arranque`, 'c', ['hw4']],
        [`Power, cooling, safety and ESD|Energia, resfriamento, segurança e ESD|Energía, enfriamiento, seguridad y ESD`, 'c', ['hw8']],
        [`Printers: types, setup and repair|Impressoras: tipos, instalação e reparo|Impresoras: tipos, instalación y reparación`, 'c', ['hw6', 'lab-printer', 'prn1']],
        [`Laptops and mobile devices|Notebooks e celulares|Laptops y celulares`, 'c', ['hw7', 'hw13', 'lab-phone']],
        [`Storage and file systems|Armazenamento e sistemas de arquivos|Almacenamiento y sistemas de archivos`, 'c', ['st2', 'st5']],
        [`Windows tools and settings|Ferramentas e configurações do Windows|Herramientas y ajustes de Windows`, 'c', ['os2', 'osw', 'lab-win']],
        [`macOS support|Suporte a macOS|Soporte de macOS`, 'c', ['os3', 'sup5', 'lab-mac'], 'apple'],
        [`Linux desktop support|Suporte a Linux desktop|Soporte de Linux de escritorio`, 'c', ['os4', 'sup5', 'lab-linux'], 'linuxEss'],
        [`Command line: CMD, PowerShell, Bash|Linha de comando: CMD, PowerShell, Bash|Línea de comandos: CMD, PowerShell, Bash`, 'c', ['cd1', 'cd2', 'cd3', 'cd4']],
        [`Users, groups and permissions (Windows and Linux)|Usuários, grupos e permissões (Windows e Linux)|Usuarios, grupos y permisos (Windows y Linux)`, 'c', ['sup2', 'cl7', 'os4'], 'win'],
        [`Installing software and package managers|Instalar programas e gerenciadores de pacotes|Instalar programas y gestores de paquetes`, 'c', ['sup2'], 'win'],
        [`Mapping network drives and adding printers|Mapear unidades de rede e adicionar impressoras|Mapear unidades de red y agregar impresoras`, 'c', ['sup1', 'lab-drive'], 'messer'],
        [`Home and small-office network and Wi-Fi setup|Rede doméstica / pequeno escritório e Wi-Fi|Red de hogar / pequeña oficina y Wi-Fi`, 'c', ['net4', 'net7', 'net13', 'lab-soho', 'lab-net']],
        [`Malware removal and security settings|Remoção de malware e configurações de segurança|Eliminar malware y ajustes de seguridad`, 'c', ['sec2', 'sec7']],
        [`Backups and recovery|Backup e recuperação|Respaldo y recuperación`, 'c', ['st3', 'bc1']],
        [`Remote access: Remote Desktop, SSH, remote assistance|Acesso remoto: Área de Trabalho Remota, SSH, assistência remota|Acceso remoto: Escritorio remoto, SSH, asistencia remota`, 'c', ['sup3', 'fw1'], 'messer'],
        [`BYOD and mobile device management|BYOD e gestão de dispositivos móveis|BYOD y gestión de dispositivos móviles`, 'c', ['sup6', 'hw7', 'cl4', 'lab-phone'], 'md102'],
        [`Warranty checks, asset tags and vendor RMAs|Garantia, patrimônio e RMA com fabricantes|Garantía, etiquetas de activo y RMA con fabricantes`, 'c', ['sup4', 'lab-rma', 'job3', 'itam1'], 'messer'],
        [`Scripting basics|Noções de scripts|Bases de scripts`, 'c', ['cd6']],
        [`IT project management, Scrum and Kanban|Gerenciamento de projetos de TI, Scrum e Kanban|Gestión de proyectos de TI, Scrum y Kanban`, 'c', ['pm1', 'pm2', 'itim1', 'lab-itsm']],
        [`AI at the help desk: prompts, checks, private data|IA no suporte: prompts, verificação, dados privados|IA en el soporte: prompts, verificación, datos privados`, 'c', ['ai4', 'ai7', 'lab-prompt']],
        [`Exam-style simulations and full timed practice exams|Simulações estilo prova e simulados completos cronometrados|Simulaciones tipo examen y exámenes completos cronometrados`, 'c', ['coverage', 'lab-drive', 'lab-rma', 'lab-desk'], 'messer'],
      ] },
    { id: 'network', ic: 'network', color: '#0891B2', h: 120,
      t: `Network Technician|Técnico de Redes|Técnico de Redes`,
      d: `Connect offices: cables, switches, routers, Wi-Fi, addressing and fixing outages.|Conecte escritórios: cabos, switches, roteadores, Wi-Fi, endereçamento e quedas.|Conecta oficinas: cables, switches, routers, Wi-Fi, direccionamiento y caídas.`,
      certs: 'CompTIA Network+ (N10-009) · Cisco CCST Networking · CCNA (200-301)', jobs: `Network support, NOC technician, junior network admin|Suporte de redes, técnico de NOC, admin de redes júnior|Soporte de redes, técnico NOC, admin de redes júnior`,
      items: [
        [`OSI and TCP/IP models|Modelos OSI e TCP/IP|Modelos OSI y TCP/IP`, 'c', ['net8'], 'netTech'],
        [`Ethernet, MAC addresses and how switches work|Ethernet, endereços MAC e como switches funcionam|Ethernet, direcciones MAC y cómo funcionan los switches`, 'c', ['net1', 'net9'], 'netTech'],
        [`IP addressing and DNS|Endereçamento IP e DNS|Direccionamiento IP y DNS`, 'c', ['net2']],
        [`Subnetting|Sub-redes|Subredes`, 'c', ['net6']],
        [`IPv6|IPv6|IPv6`, 'c', ['net2', 'net6', 'net11', 'net21'], 'netTech'],
        [`Ports and protocols|Portas e protocolos|Puertos y protocolos`, 'c', ['net7', 'srv1']],
        [`Cables, connectors and tools|Cabos, conectores e ferramentas|Cables, conectores y herramientas`, 'c', ['net7']],
        [`Wi-Fi standards and security|Padrões e segurança de Wi-Fi|Estándares y seguridad Wi-Fi`, 'c', ['net7', 'net13', 'net4', 'lab-soho']],
        [`VLANs and trunks|VLANs e trunks|VLAN y troncales`, 'c', ['net7', 'net9', 'lab-ios', 'net18'], 'pt'],
        [`Configuring switches and routers (command line)|Configurar switches e roteadores (linha de comando)|Configurar switches y routers (línea de comandos)`, 'c', ['lab-ios'], 'pt'],
        [`Routing: static routes, default gateway, OSPF basics|Roteamento: rotas estáticas, gateway padrão, noções de OSPF|Enrutamiento: rutas estáticas, puerta de enlace, bases de OSPF`, 'c', ['net10', 'lab-ios', 'net19'], 'netTech'],
        [`Spanning tree and link aggregation|Spanning tree e agregação de links|Spanning tree y agregación de enlaces`, 'c', ['net9'], 'netTech'],
        [`Modern design: spine-leaf, VXLAN, SD-WAN, SASE, DNSSEC, NTP/PTP|Desenho moderno: spine-leaf, VXLAN, SD-WAN, SASE, DNSSEC, NTP/PTP|Diseño moderno: spine-leaf, VXLAN, SD-WAN, SASE, DNSSEC, NTP/PTP`, 'c', ['net21', 'sec18']],
        [`Network services: DHCP, DNS, NAT|Serviços de rede: DHCP, DNS, NAT|Servicios de red: DHCP, DNS, NAT`, 'c', ['srv1', 'fw1']],
        [`Firewalls, access lists and VPN|Firewalls, listas de acesso e VPN|Firewalls, listas de acceso y VPN`, 'c', ['fw1', 'lab-ios', 'lab-sandbox'], 'netTech'],
        [`Network monitoring: SNMP, syslog, flow data|Monitoramento: SNMP, syslog, fluxos|Monitoreo: SNMP, syslog, flujos`, 'c', ['net14', 'net20'], 'messer'],
        [`Telephony: VoIP, SIP, PoE phones|Telefonia: VoIP, SIP, telefones PoE|Telefonía: VoIP, SIP, teléfonos PoE`, 'c', ['net15'], 'messer'],
        [`Internet connection types (fiber, cable, 4G/5G, satellite)|Tipos de conexão (fibra, cabo, 4G/5G, satélite)|Tipos de conexión (fibra, cable, 4G/5G, satélite)`, 'c', ['net3', 'net12'], 'messer'],
        [`Network troubleshooting and tools|Diagnóstico de rede e ferramentas|Diagnóstico de red y herramientas`, 'c', ['net16', 'lab-ntool', 'hd1', 'lab-net', 'lab-sandbox'], 'netTech'],
        [`Network documentation and diagrams|Documentação e diagramas de rede|Documentación y diagramas de red`, 'c', ['job3']],
        [`AI in network operations (CCNA 6.4, v2.0 agentic AI)|IA nas operações de rede (CCNA 6.4, IA agêntica da v2.0)|IA en las operaciones de red (CCNA 6.4, IA agéntica de v2.0)`, 'c', ['ai6', 'ai5', 'net20']],
      ] },
    { id: 'server', ic: 'rack', color: '#7C3AED', h: 100,
      t: `Systems & Server Admin|Administração de Sistemas e Servidores|Administración de Sistemas y Servidores`,
      d: `Run the servers a company depends on: Windows Server, Linux, storage, backups and uptime.|Cuide dos servidores da empresa: Windows Server, Linux, armazenamento, backup e disponibilidade.|Maneja los servidores de la empresa: Windows Server, Linux, almacenamiento, respaldos y disponibilidad.`,
      certs: 'CompTIA Server+ · CompTIA Linux+ · Google IT Support (system administration topics)', jobs: `Junior sysadmin, data center technician|Sysadmin júnior, técnico de data center|Sysadmin júnior, técnico de data center`,
      items: [
        [`Server hardware, racks and power|Hardware de servidor, racks e energia|Hardware de servidor, racks y energía`, 'c', ['srv1', 'hw8', 'lab-srv', 'play-parts']],
        [`Server roles (DHCP, DNS, file, print, web, mail)|Funções de servidor (DHCP, DNS, arquivos, impressão, web, e-mail)|Roles de servidor (DHCP, DNS, archivos, impresión, web, correo)`, 'c', ['srv1', 'srv3', 'lab-srv']],
        [`Directory services: Active Directory and LDAP|Serviços de diretório: Active Directory e LDAP|Servicios de directorio: Active Directory y LDAP`, 'c', ['srv2', 'cl7'], 'winsrv'],
        [`Windows Server administration|Administração do Windows Server|Administración de Windows Server`, 'c', ['srv2', 'srv3', 'lab-srv'], 'winsrv'],
        [`Linux administration: users, permissions, packages, services, logs|Administração Linux: usuários, permissões, pacotes, serviços, logs|Administración Linux: usuarios, permisos, paquetes, servicios, registros`, 'c', ['srv4', 'os4', 'cd4', 'lab-linux', 'lx1', 'lx2', 'lx3', 'lx4', 'lab-sandbox'], 'linux'],
        [`Virtualization and containers|Virtualização e contêineres|Virtualización y contenedores`, 'c', ['cl3', 'cl8', 'lab-vm', 'vz1', 'lab-sandbox']],
        [`RAID, NAS, SAN and iSCSI|RAID, NAS, SAN e iSCSI|RAID, NAS, SAN e iSCSI`, 'c', ['st5', 'srv5', 'lab-srv'], 'messer'],
        [`Backups, redundancy and disaster recovery|Backup, redundância e recuperação de desastres|Respaldos, redundancia y recuperación ante desastres`, 'c', ['st3', 'bc1']],
        [`Remote management: iDRAC/iLO, KVM, SSH|Gerenciamento remoto: iDRAC/iLO, KVM, SSH|Gestión remota: iDRAC/iLO, KVM, SSH`, 'c', ['srv6', 'srv4', 'lab-srv'], 'messer'],
        [`Server security and hardening|Segurança e endurecimento de servidores|Seguridad y endurecimiento de servidores`, 'c', ['srv7', 'fw1', 'sec6'], 'linux'],
        [`Monitoring, logs and performance|Monitoramento, logs e desempenho|Monitoreo, registros y rendimiento`, 'c', ['srv8', 'ops1'], 'linux'],
        [`Licensing, asset lifecycle and safe disposal|Licenciamento, ciclo de vida e descarte seguro|Licencias, ciclo de vida y desecho seguro`, 'c', ['srv9', 'sup4', 'job3', 'hw8', 'itam1'], 'messer'],
      ] },
    { id: 'endpoint', ic: 'devices', color: '#0EA5E9', h: 80,
      t: `Endpoint & Cloud Admin (Microsoft 365)|Admin de Endpoints e Nuvem (Microsoft 365)|Admin de Endpoints y Nube (Microsoft 365)`,
      d: `Set up and manage company laptops and phones from the cloud with Entra ID, Intune and Autopilot.|Prepare e gerencie notebooks e celulares da empresa pela nuvem com Entra ID, Intune e Autopilot.|Prepara y gestiona laptops y teléfonos de la empresa desde la nube con Entra ID, Intune y Autopilot.`,
      certs: 'Microsoft MD-102 · Microsoft AZ-900', jobs: `Desktop / endpoint support, Microsoft 365 support|Suporte de desktop / endpoint, suporte Microsoft 365|Soporte de escritorio / endpoint, soporte Microsoft 365`,
      items: [
        [`Cloud concepts and service models|Conceitos de nuvem e modelos de serviço|Conceptos de nube y modelos de servicio`, 'c', ['cl1', 'cl2']],
        [`Identity: Entra ID, MFA, passkeys, Conditional Access|Identidade: Entra ID, MFA, passkeys, Acesso Condicional|Identidad: Entra ID, MFA, passkeys, Acceso condicional`, 'c', ['cl7', 'sec6', 'en1', 'en2', 'lab-entra']],
        [`Enrolling devices in Intune (Windows, iPhone, Android, Mac)|Cadastrar dispositivos no Intune (Windows, iPhone, Android, Mac)|Inscribir equipos en Intune (Windows, iPhone, Android, Mac)`, 'c', ['ep1', 'cl5', 'lab-mdm', 'lab-phone', 'lab-mac'], 'md102'],
        [`Deploying Windows with Autopilot, step by step|Implantar o Windows com Autopilot, passo a passo|Desplegar Windows con Autopilot, paso a paso`, 'c', ['cl7', 'ep1', 'ep5', 'lab-mdm'], 'md102'],
        [`Compliance and configuration profiles|Políticas de conformidade e perfis de configuração|Directivas de cumplimiento y perfiles de configuración`, 'c', ['ep1', 'cl7', 'lab-mdm'], 'md102'],
        [`Deploying and protecting apps|Implantar e proteger apps|Desplegar y proteger apps`, 'c', ['ep2', 'lab-mdm'], 'md102'],
        [`Windows Update management|Gestão do Windows Update|Gestión de Windows Update`, 'c', ['ep3', 'lab-mdm'], 'md102'],
        [`BitLocker and endpoint protection|BitLocker e proteção de endpoints|BitLocker y protección de endpoints`, 'c', ['ep4', 'osw', 'ep5', 'lab-mdm'], 'md102'],
        [`Azure basics: virtual machines, storage, networking|Noções de Azure: VMs, armazenamento, redes|Bases de Azure: VM, almacenamiento, redes`, 'c', ['az1', 'az2', 'cl3', 'lab-azure', 'lab-vm']],
        [`Containers and serverless|Contêineres e serverless|Contenedores y serverless`, 'c', ['cl8']],
        [`Cloud migration, IaC, DevOps and cloud operations|Migração, IaC, DevOps e operações na nuvem|Migración, IaC, DevOps y operaciones en la nube`, 'c', ['cl10', 'cl11', 'cl12', 'lab-cloudops'], 'cloudp'],
        [`Entra apps, guests, hybrid identity and governance|Apps do Entra, convidados, identidade híbrida e governança|Apps de Entra, invitados, identidad híbrida y gobernanza`, 'c', ['en3', 'lab-entra']],
        [`Apple devices at work: Apple Business, ADE, DDM|Aparelhos Apple no trabalho: Apple Business, ADE, DDM|Equipos Apple en el trabajo: Apple Business, ADE, DDM`, 'c', ['ap1', 'os3', 'lab-apple', 'lab-phone', 'lab-mac']],
      ] },
    { id: 'security', ic: 'shield', color: '#DC2626', h: 70,
      t: `Security Starter|Iniciante em Segurança|Iniciación en Seguridad`,
      d: `Protect people and companies: threats, identity, network defense and incident response.|Proteja pessoas e empresas: ameaças, identidade, defesa de rede e resposta a incidentes.|Protege a personas y empresas: amenazas, identidad, defensa de red y respuesta a incidentes.`,
      certs: 'Microsoft SC-900 · Cisco CCST Cybersecurity · CompTIA Security+ V8 (SY0-801)', jobs: `Junior security analyst, SOC tier 1, IT support with security focus|Analista de segurança júnior, SOC nível 1, suporte com foco em segurança|Analista de seguridad júnior, SOC nivel 1, soporte con enfoque en seguridad`,
      items: [
        [`Threats: malware, phishing, social engineering|Ameaças: malware, phishing, engenharia social|Amenazas: malware, phishing, ingeniería social`, 'c', ['sec2', 'sec5', 'sec17']],
        [`Passwords, MFA and passkeys|Senhas, MFA e passkeys|Contraseñas, MFA y passkeys`, 'c', ['sec1', 'sec6']],
        [`Encryption and hashing|Criptografia e hash|Cifrado y hash`, 'c', ['sec4', 'sec11', 'lab-crypto']],
        [`The three A's: authentication, authorization, accounting|Os três As: autenticação, autorização, registro|Las tres A: autenticación, autorización, registro`, 'c', ['sec12', 'sec6']],
        [`Zero Trust and least privilege|Zero Trust e menor privilégio|Zero Trust y mínimo privilegio`, 'c', ['sec6']],
        [`Firewalls and network defense|Firewalls e defesa de rede|Firewalls y defensa de red`, 'c', ['fw1']],
        [`Incident response and privacy law|Resposta a incidentes e leis de privacidade|Respuesta a incidentes y leyes de privacidad`, 'c', ['sec7']],
        [`Security culture and user training|Cultura de segurança e treinamento|Cultura de seguridad y capacitación`, 'c', ['sec3', 'sec15']],
        [`Logs, alerts and SIEM basics|Logs, alertas e noções de SIEM|Registros, alertas y bases de SIEM`, 'c', ['sec13', 'lab-logs']],
        [`Vulnerabilities and patching|Vulnerabilidades e atualizações|Vulnerabilidades y parches`, 'c', ['sec14']],
        [`Governance, risk, vendors and business continuity|Governança, risco, fornecedores e continuidade|Gobernanza, riesgo, proveedores y continuidad`, 'c', ['sec16', 'lab-risk'], 'secp8'],
        [`Application, data and cloud security (OWASP, DLP)|Segurança de aplicações, dados e nuvem (OWASP, DLP)|Seguridad de aplicaciones, datos y nube (OWASP, DLP)`, 'c', ['sec18', 'lab-risk'], 'owasp10'],
        [`AI security and prompt injection|Segurança de IA e prompt injection|Seguridad de IA y prompt injection`, 'c', ['ai4', 'ai6', 'lab-prompt']],
        [`Responsible AI and privacy law (LGPD)|IA responsável e lei de privacidade (LGPD)|IA responsable y ley de privacidad (LGPD)`, 'c', ['ai8']],
      ] },
    { id: 'data', ic: 'chart', color: '#CA8A04', h: 60,
      t: `Data & Coding|Dados e Programação|Datos y Programación`,
      d: `Write code, automate tasks and turn data into answers.|Escreva código, automatize tarefas e transforme dados em respostas.|Escribe código, automatiza tareas y convierte datos en respuestas.`,
      certs: 'Cisco Python Essentials · Cisco Data Analytics Essentials · Tech+ software and data domains', jobs: `Junior data analyst, automation helper, junior developer|Analista de dados júnior, automação, desenvolvedor júnior|Analista de datos júnior, automatización, desarrollador júnior`,
      items: [
        [`Logic and algorithms|Lógica e algoritmos|Lógica y algoritmos`, 'c', ['cdx']],
        [`Variables, conditions and loops|Variáveis, condições e repetições|Variables, condiciones y bucles`, 'c', ['cd5']],
        [`Scripts that automate tasks|Scripts que automatizam tarefas|Scripts que automatizan tareas`, 'c', ['cd6']],
        [`Python and APIs|Python e APIs|Python y API`, 'c', ['cd8']],
        [`Git and GitHub|Git e GitHub|Git y GitHub`, 'c', ['cd9']],
        [`HTML and CSS|HTML e CSS|HTML y CSS`, 'c', ['cd7']],
        [`SQL and databases|SQL e bancos de dados|SQL y bases de datos`, 'c', ['st4', 'lab-sql']],
        [`Spreadsheets: sort, filter, formulas|Planilhas: ordenar, filtrar, fórmulas|Hojas de cálculo: ordenar, filtrar, fórmulas`, 'c', ['xl1', 'lab-sheet']],
        [`Analyzing data: summaries, pivot tables, charts|Análise de dados: resumos, tabelas dinâmicas, gráficos|Análisis de datos: resúmenes, tablas dinámicas, gráficos`, 'c', ['xl2', 'lab-sheet']],
        [`Machine learning: labels, training and testing, bias|Machine learning: rótulos, treino e teste, viés|Machine learning: etiquetas, entrenamiento y prueba, sesgo`, 'c', ['ai2', 'lab-ml']],
        [`AI for scripts, logs and automation|IA para scripts, logs e automação|IA para scripts, registros y automatización`, 'c', ['ai7', 'ai6']],
      ] },
  ].map(p => Object.assign(p, { t: TL(p.t), d: TL(p.d), jobs: TL(p.jobs), items: p.items.map(([t, s, ids, lk]) => ({ t: TL(t), s, ids, lk })) }));

  const W = { c: 1, p: 0.5, m: 0 };
  const covPct = p => Math.round(p.items.reduce((n, i) => n + W[i.s], 0) / p.items.length * 100);
  const modsOf = (A, p) => { const seen = new Set(); const out = []; p.items.forEach(i => i.ids.forEach(id => { if (seen.has(id)) return; const x = A.findMod(id); if (x) { seen.add(id); out.push(x); } })); return out; };
  const progPct = (A, p) => { const m = modsOf(A, p); return m.length ? Math.round(m.filter(x => A.isDone(x.m.id)).length / m.length * 100) : 0; };
  const LIC = { net: 'network', linux: 'terminal', sql: 'database', win: 'window', desk: 'headset', drive: 'folder', rma: 'tag', ios: 'router', vm: 'server', soho: 'wifi', ntool: 'gear', srv: 'rack', mdm: 'devices', sheet: 'table', azure: 'cloud', phone: 'devices', mac: 'window', printer: 'printer', ml: 'ai', prompt: 'chat', crypto: 'lock', logs: 'shield', entra: 'users', apple: 'devices', risk: 'shield', cloudops: 'cloud', sandbox: 'rack', itsm: 'headset' };
  const linkTo = (A, id) => { if (id.startsWith('lab-')) { const lab = V9.LABS[id.slice(4)]; return lab ? `<button class="pw-l" data-go="${id}">${UIC(LIC[id.slice(4)] || 'lab', 16)} ${A.esc(A.t(lab.t))}</button>` : ''; } if (id === 'play-parts') return `<button class="pw-l" data-go="play-parts">${UIC('arcade', 16)} ${A.esc(A.t(['PC & Server Parts Builder', 'Montador de Peças de PC e Servidor', 'Armador de Piezas de PC y Servidor']))}</button>`; if (id === 'coverage') return `<button class="pw-l" data-go="coverage">${UIC('target', 16)} ${A.esc(A.t(L.bankT))}</button>`; const x = A.findMod(id); return x ? `<button class="pw-l ${A.isDone(id) ? 'done' : ''}" data-go="m-${id}">${UIC(A.isDone(id) ? 'check' : 'book', 16)} ${A.esc(A.t(x.m.title))}</button>` : ''; };
  const ext = (A, k) => { const l = LINKS[k]; return l ? `<a class="pw-x" href="${l[1]}" target="_blank" rel="noopener">${UIC('download', 14)} ${A.esc(A.t(TL(l[0])))}</a>` : ''; };

  function paths($app, A) {
    const S = A.S;
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.t(L.home)}</button></div><h1>${A.t(T.title)}</h1><p class="lead">${A.t(T.intro)}</p>${V9.skillsLink ? `<p>${V9.skillsLink(A)}</p>` : ''}
      <div class="pw-grid">${P.map(p => { const cv = covPct(p), pg = progPct(A, p); return `<button class="pw-card ${S.path === p.id ? 'mine' : ''}" data-go="path-${p.id}" style="--pc:${p.color}"><span class="pw-ic">${UIC(p.ic, 26)}</span><b>${A.esc(A.t(p.t))}</b><small>${A.esc(A.t(p.d))}</small><span class="pw-cert">${UIC('award', 14)} ${A.esc(p.certs)}</span><span class="pw-bars"><span>${cv}% ${A.t(T.covered)}</span><span class="progress" style="height:6px"><i style="width:${cv}%"></i></span><span>${pg}% ${A.t(T.you)}</span><span class="progress" style="height:6px"><i style="width:${pg}%;background:var(--good)"></i></span>${V9.revPct ? (mp => `<span class="pw-mast">${mp}% ${A.t(V9.REV.R.mastered).toLowerCase()}</span><span class="progress" style="height:6px"><i style="width:${mp}%;background:#C9A227"></i></span>`)(V9.revPct(A, modsOf(A, p))) : ''}</span>${S.path === p.id ? `<span class="pw-mine">${A.t(T.mine)}</span>` : ''}</button>`; }).join('')}</div>
      <p class="muted" style="margin-top:14px">${A.t(T.honest)}</p></div>`;
  }
  function pathView($app, A, id) {
    const S = A.S; const p = P.find(x => x.id === id); if (!p) { A.go('paths'); return; }
    const cv = covPct(p), mods = modsOf(A, p);
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="paths">${A.t(L.back)}</button></div>
      <div class="pw-head" style="--pc:${p.color}"><span class="pw-ic">${UIC(p.ic, 30)}</span><div><h1>${A.esc(A.t(p.t))}</h1><p>${A.esc(A.t(p.d))}</p><p><b>${UIC('award', 15)} ${A.t(T.prepares)}:</b> ${A.esc(p.certs)}<br><b>${UIC('briefcase', 15)} ${A.t(T.jobs)}:</b> ${A.esc(A.t(p.jobs))}</p>
      <p><b>${cv}%</b> ${A.t(T.covered)} · ${mods.length} ${A.t(T.lessons)}${V9.revPct ? ` · <b class="pw-mastp">${V9.revPct(A, mods)}%</b> ${A.t(V9.REV.R.mastered).toLowerCase()}` : ''}</p>
      ${S.path === p.id ? `<button class="btn ghost small pw-clear">${A.t(T.clear)}</button>` : `<button class="btn pw-pick">${A.t(T.choose)}</button>`}</div></div>
      <ol class="pw-list">${p.items.map(i => `<li class="pw-i s-${i.s}"><div class="pw-t"><b>${A.esc(A.t(i.t))}</b><small class="pw-st">${UIC(i.s === 'c' ? 'check' : i.s === 'p' ? 'target' : 'clock', 13)} ${A.t(T.st[i.s])}</small></div><div class="pw-ls">${i.ids.map(x => linkTo(A, x)).join('')}${i.s !== 'c' && i.lk ? `${i.s === 'p' ? `<small class="muted">${A.t(T.alsoFree)}</small>` : ''}${ext(A, i.lk)}` : ''}</div></li>`).join('')}</ol></div>`;
    const pk = $app.querySelector('.pw-pick'); if (pk) pk.onclick = () => { S.path = p.id; A.save(); A.toast(A.t(T.set)); A.play('ok'); pathView($app, A, id); A.bindGo($app); };
    const cl = $app.querySelector('.pw-clear'); if (cl) cl.onclick = () => { delete S.path; A.save(); pathView($app, A, id); A.bindGo($app); };
  }
  Object.assign(V9, { PATHS: P, paths, pathView, pathModsFor: (A, id) => { const p = P.find(x => x.id === id); return p ? modsOf(A, p) : null; }, covPct });
})();
