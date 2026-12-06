/* v9.3 exam-level question bank, part 3: thin A+ domains (Core 1 mobile, virtualization, hardware troubleshooting;
   Core 2 security, software troubleshooting) so the timed practice exams have enough variety.
   Original questions. Correct option is listed first and shuffled at runtime. */
(function () {
  const L = window.TQ_L;
  const Q = (dom, lv, q, o) => ({ dom, lv, q: L(q), o: o.map(x => L(x[0])), why: o.map(x => L(x[1])), a: 0, e: L(o[0][1]) });
  const B = [
    // ---------- Core 1 · 1 Mobile devices
    Q('c1:1', 1, `A laptop's screen is very dim but you can see the image with a flashlight. What failed?|A tela do notebook está muito escura, mas dá para ver a imagem com uma lanterna. O que falhou?|La pantalla de la laptop está muy oscura, pero ves la imagen con una linterna. ¿Qué falló?`, [
      [`The backlight (or its inverter on old LCDs)|A luz de fundo (ou o inversor em LCDs antigos)|La retroiluminación (o el inversor en LCD viejos)`, `The panel draws the picture, but nothing lights it from behind.|O painel desenha a imagem, mas nada ilumina por trás.|El panel dibuja la imagen, pero nada la ilumina por detrás.`],
      [`The GPU|A GPU|La GPU`, `If the GPU failed, there would be no image at all.|Se a GPU falhasse, não haveria imagem.|Si la GPU fallara, no habría imagen.`],
      [`The keyboard|O teclado|El teclado`, `The keyboard doesn't affect the display.|O teclado não afeta a tela.|El teclado no afecta la pantalla.`],
      [`The Wi-Fi card|A placa Wi-Fi|La tarjeta Wi-Fi`, `Wi-Fi has nothing to do with brightness.|O Wi-Fi não tem a ver com brilho.|El Wi-Fi no tiene que ver con el brillo.`]]),
    Q('c1:1', 1, `Which connection lets a phone pay at a card machine by tapping?|Qual conexão permite pagar por aproximação com o celular?|¿Qué conexión permite pagar con el teléfono acercándolo?`, [
      [`NFC|NFC|NFC`, `Near Field Communication works within a few centimeters.|A comunicação por campo próximo funciona a poucos centímetros.|La comunicación de campo cercano funciona a pocos centímetros.`],
      [`Bluetooth|Bluetooth|Bluetooth`, `Bluetooth is for headphones and speakers at longer range.|Bluetooth é para fones e caixas a distância maior.|Bluetooth es para audífonos y parlantes a más distancia.`],
      [`Infrared|Infravermelho|Infrarrojo`, `Infrared is for old remote controls.|Infravermelho é de controles remotos antigos.|El infrarrojo es de controles remotos viejos.`],
      [`Ethernet|Ethernet|Ethernet`, `Ethernet needs a cable.|Ethernet precisa de cabo.|Ethernet necesita cable.`]]),
    Q('c1:1', 2, `A phone's battery is swollen and the back cover is lifting. What should you do?|A bateria do celular estufou e a tampa está levantando. O que fazer?|La batería del teléfono se hinchó y la tapa se levanta. ¿Qué haces?`, [
      [`Stop using and charging it, and replace the battery safely|Parar de usar e carregar, e trocar a bateria com segurança|Dejar de usarlo y cargarlo, y cambiar la batería con seguridad`, `Swollen lithium batteries can catch fire.|Baterias de lítio estufadas podem pegar fogo.|Las baterías de litio hinchadas pueden incendiarse.`],
      [`Press the cover back down with tape|Apertar a tampa e prender com fita|Presionar la tapa y pegarla con cinta`, `Pressure on a swollen battery is dangerous.|Pressionar bateria estufada é perigoso.|Presionar una batería hinchada es peligroso.`],
      [`Charge it overnight to "reset" it|Carregar a noite toda para "resetar"|Cargarlo toda la noche para "resetearla"`, `Charging makes it worse.|Carregar piora.|Cargarla lo empeora.`],
      [`Throw it in the normal trash|Jogar no lixo comum|Tirarla a la basura común`, `Batteries go to proper recycling.|Baterias vão para reciclagem correta.|Las baterías van a reciclaje adecuado.`]]),
    Q('c1:1', 2, `A company wants work email on phones to sync automatically. Which setting matters most?|A empresa quer o e-mail de trabalho sincronizando sozinho no celular. Qual configuração importa mais?|La empresa quiere que el correo del trabajo se sincronice solo en el teléfono. ¿Qué ajuste importa más?`, [
      [`The account type (Exchange/Microsoft 365) and server settings|O tipo de conta (Exchange/Microsoft 365) e o servidor|El tipo de cuenta (Exchange/Microsoft 365) y el servidor`, `The right account type syncs mail, calendar and contacts.|O tipo certo sincroniza e-mail, agenda e contatos.|El tipo correcto sincroniza correo, calendario y contactos.`],
      [`The wallpaper|O papel de parede|El fondo de pantalla`, `Cosmetic only.|Só visual.|Solo visual.`],
      [`Screen brightness|Brilho da tela|Brillo de pantalla`, `Doesn't affect email.|Não afeta o e-mail.|No afecta el correo.`],
      [`The ringtone|O toque|El tono`, `Doesn't affect sync.|Não afeta a sincronização.|No afecta la sincronización.`]]),
    Q('c1:1', 1, `What does a phone's "hotspot" feature do?|O que o "roteador/hotspot" do celular faz?|¿Qué hace la función "hotspot" del teléfono?`, [
      [`Shares the phone's mobile data with other devices over Wi-Fi|Compartilha os dados móveis com outros aparelhos pelo Wi-Fi|Comparte los datos móviles con otros equipos por Wi-Fi`, `Also called tethering.|Também chamado de ancoragem.|También se llama anclaje.`],
      [`Makes the phone warmer|Esquenta o celular|Calienta el teléfono`, `No, though it can use more battery.|Não, mas pode gastar mais bateria.|No, aunque puede gastar más batería.`],
      [`Turns off all radios|Desliga todos os rádios|Apaga todas las radios`, `That's airplane mode.|Isso é o modo avião.|Eso es el modo avión.`],
      [`Finds lost phones|Acha celulares perdidos|Encuentra teléfonos perdidos`, `That's a locate feature.|Isso é o recurso de localizar.|Eso es la función de localizar.`]]),
    Q('c1:1', 2, `A laptop's touchpad stopped working after the user pressed a key with a touchpad icon. Fix?|O touchpad parou depois que o usuário apertou uma tecla com ícone de touchpad. Solução?|El touchpad dejó de funcionar después de que el usuario presionó una tecla con un ícono de touchpad. ¿Solución?`, [
      [`Press the Fn + touchpad key again to turn it back on|Apertar de novo Fn + tecla do touchpad|Presionar otra vez Fn + tecla del touchpad`, `Function keys toggle features on and off.|As teclas de função ligam e desligam recursos.|Las teclas de función activan y desactivan funciones.`],
      [`Replace the motherboard|Trocar a placa-mãe|Cambiar la placa madre`, `Way too much for a toggle.|Exagero para um atalho.|Exagerado para un atajo.`],
      [`Reinstall Windows|Reinstalar o Windows|Reinstalar Windows`, `Try the simple toggle first.|Tente o atalho primeiro.|Prueba el atajo primero.`],
      [`Update the printer driver|Atualizar o driver da impressora|Actualizar el controlador de impresora`, `Unrelated.|Não tem relação.|No tiene relación.`]]),
    Q('c1:1', 1, `What connects a laptop to monitors, network and charging with one cable?|O que conecta o notebook a monitores, rede e carga com um só cabo?|¿Qué conecta la laptop a monitores, red y carga con un solo cable?`, [
      [`A USB-C / Thunderbolt docking station|Uma dock USB-C / Thunderbolt|Una base USB-C / Thunderbolt`, `Docks carry video, data and power over one port.|Docks levam vídeo, dados e energia por uma porta.|Las bases llevan video, datos y energía por un puerto.`],
      [`A VGA cable|Um cabo VGA|Un cable VGA`, `VGA carries only video.|VGA leva só vídeo.|VGA lleva solo video.`],
      [`An HDMI cable|Um cabo HDMI|Un cable HDMI`, `HDMI carries video and audio, not charging and network.|HDMI leva vídeo e áudio, não carga e rede.|HDMI lleva video y audio, no carga ni red.`],
      [`A SATA cable|Um cabo SATA|Un cable SATA`, `SATA connects internal drives.|SATA liga discos internos.|SATA conecta discos internos.`]]),
    Q('c1:1', 3, `A phone shows full Wi-Fi bars but no internet; other phones on the same Wi-Fi work. Best first step?|O celular mostra Wi-Fi cheio, mas sem internet; outros celulares na mesma rede funcionam. Primeiro passo?|El teléfono muestra Wi-Fi lleno pero sin internet; otros teléfonos en la misma red funcionan. ¿Primer paso?`, [
      [`Forget the network and reconnect, and check for a static IP or VPN on that phone|Esquecer a rede e reconectar, e ver se o celular tem IP fixo ou VPN|Olvidar la red y reconectar, y revisar si el teléfono tiene IP fija o VPN`, `The problem is on that one device, so check its settings.|O problema está só nesse aparelho, então veja as configurações dele.|El problema está solo en ese equipo, así que revisa sus ajustes.`],
      [`Restart the company router|Reiniciar o roteador da empresa|Reiniciar el router de la empresa`, `Others work, so the router is fine.|Os outros funcionam, então o roteador está bem.|Los demás funcionan, así que el router está bien.`],
      [`Call the internet provider|Ligar para o provedor|Llamar al proveedor`, `The internet link is working for others.|A internet funciona para os outros.|El internet funciona para los demás.`],
      [`Buy a new phone|Comprar outro celular|Comprar otro teléfono`, `Check settings first.|Veja as configurações antes.|Revisa los ajustes primero.`]]),

    Q('c1:1', 2, `A user's phone storage is full and the camera won't save photos. Best fix?|O armazenamento do celular está cheio e a câmera não salva fotos. Melhor solução?|El almacenamiento del teléfono está lleno y la cámara no guarda fotos. ¿Mejor solución?`, [
      [`Back up photos to the cloud or a PC, then remove them and unused apps|Fazer backup das fotos na nuvem ou no PC e depois apagar fotos e apps sem uso|Respaldar las fotos en la nube o una PC y luego borrar fotos y apps sin uso`, `Free space safely without losing memories.|Libera espaço com segurança sem perder lembranças.|Libera espacio de forma segura sin perder recuerdos.`],
      [`Factory reset the phone|Restaurar de fábrica|Restablecer de fábrica`, `Erases everything; not needed.|Apaga tudo; não precisa.|Borra todo; no hace falta.`],
      [`Replace the camera|Trocar a câmera|Cambiar la cámara`, `The camera works; storage is the problem.|A câmera funciona; o problema é o espaço.|La cámara funciona; el problema es el espacio.`],
      [`Turn on airplane mode|Ligar o modo avião|Activar el modo avión`, `Doesn't free space.|Não libera espaço.|No libera espacio.`]]),
    Q('c1:1', 1, `Which part of a laptop is easiest to upgrade for more speed in most models?|Qual peça do notebook é mais fácil de trocar para ganhar velocidade na maioria dos modelos?|¿Qué pieza de la laptop es más fácil de mejorar para ganar velocidad en la mayoría de modelos?`, [
      [`The storage drive (HDD to SSD), if it isn't soldered|O disco (HD para SSD), se não for soldado|El disco (HDD a SSD), si no está soldado`, `An SSD makes start-up and apps much faster.|Um SSD deixa o início e os apps muito mais rápidos.|Un SSD hace mucho más rápido el arranque y las apps.`],
      [`The CPU|A CPU|El CPU`, `Laptop CPUs are usually soldered.|CPUs de notebook costumam ser soldadas.|Los CPU de laptop suelen estar soldados.`],
      [`The screen hinge|A dobradiça da tela|La bisagra de la pantalla`, `Doesn't change speed.|Não muda a velocidade.|No cambia la velocidad.`],
      [`The keyboard|O teclado|El teclado`, `Doesn't change speed.|Não muda a velocidade.|No cambia la velocidad.`]]),
    Q('c1:1', 2, `Bluetooth headphones won't connect to a new laptop. First step?|O fone Bluetooth não conecta no notebook novo. Primeiro passo?|Los audífonos Bluetooth no se conectan a la laptop nueva. ¿Primer paso?`, [
      [`Put the headphones in pairing mode and pair them in Bluetooth settings|Colocar o fone em modo de pareamento e parear nas configurações de Bluetooth|Poner los audífonos en modo de emparejamiento y emparejarlos en los ajustes Bluetooth`, `New devices must be paired once.|Aparelhos novos precisam ser pareados uma vez.|Los equipos nuevos deben emparejarse una vez.`],
      [`Replace the Wi-Fi card|Trocar a placa Wi-Fi|Cambiar la tarjeta Wi-Fi`, `Too soon to change hardware.|Cedo demais para trocar hardware.|Demasiado pronto para cambiar hardware.`],
      [`Plug in an Ethernet cable|Ligar um cabo de rede|Conectar un cable de red`, `Unrelated to Bluetooth.|Não tem relação com Bluetooth.|No tiene relación con Bluetooth.`],
      [`Reinstall Windows|Reinstalar o Windows|Reinstalar Windows`, `Try pairing first.|Tente parear antes.|Prueba emparejar primero.`]]),
    Q('c1:1', 3, `A company phone was lost on a bus. What should IT do first?|Um celular da empresa foi perdido no ônibus. O que a TI faz primeiro?|Un teléfono de la empresa se perdió en el bus. ¿Qué hace TI primero?`, [
      [`Locate and lock it remotely with MDM, and wipe it if it can't be recovered|Localizar e bloquear remotamente pelo MDM, e apagar se não for recuperado|Localizarlo y bloquearlo a distancia con MDM, y borrarlo si no se recupera`, `Protects company data on the device.|Protege os dados da empresa no aparelho.|Protege los datos de la empresa en el equipo.`],
      [`Wait a week to see if it comes back|Esperar uma semana para ver se aparece|Esperar una semana a ver si aparece`, `Data is at risk the whole time.|Os dados ficam em risco o tempo todo.|Los datos quedan en riesgo todo el tiempo.`],
      [`Post the phone number online|Postar o número na internet|Publicar el número en internet`, `Not a security step.|Não é medida de segurança.|No es una medida de seguridad.`],
      [`Change the Wi-Fi password only|Só trocar a senha do Wi-Fi|Solo cambiar la contraseña Wi-Fi`, `Doesn't protect the phone's data.|Não protege os dados do celular.|No protege los datos del teléfono.`]]),
    // ---------- Core 1 · 4 Virtualization & cloud
    Q('c1:4', 2, `Which hypervisor type runs directly on the server hardware?|Qual tipo de hipervisor roda direto no hardware do servidor?|¿Qué tipo de hipervisor corre directo en el hardware del servidor?`, [
      [`Type 1 (bare metal), like Hyper-V Server or ESXi|Tipo 1 (bare metal), como Hyper-V Server ou ESXi|Tipo 1 (bare metal), como Hyper-V Server o ESXi`, `No host operating system in between.|Sem sistema hospedeiro no meio.|Sin sistema anfitrión en medio.`],
      [`Type 2, like VirtualBox|Tipo 2, como o VirtualBox|Tipo 2, como VirtualBox`, `Type 2 runs as an app on top of Windows, Mac or Linux.|O tipo 2 roda como app no Windows, Mac ou Linux.|El tipo 2 corre como app sobre Windows, Mac o Linux.`],
      [`A web browser|Um navegador|Un navegador`, `Not a hypervisor.|Não é hipervisor.|No es hipervisor.`],
      [`A BIOS update|Uma atualização de BIOS|Una actualización de BIOS`, `Not a hypervisor.|Não é hipervisor.|No es hipervisor.`]]),
    Q('c1:4', 2, `A VM won't start: "virtualization is disabled". Where do you fix it?|A VM não inicia: "virtualização desativada". Onde arrumar?|La VM no arranca: "virtualización desactivada". ¿Dónde lo arreglas?`, [
      [`Enable VT-x / AMD-V in the BIOS/UEFI|Ativar VT-x / AMD-V na BIOS/UEFI|Activar VT-x / AMD-V en la BIOS/UEFI`, `The CPU feature is turned on in firmware.|O recurso da CPU se liga no firmware.|La función del CPU se activa en el firmware.`],
      [`Reinstall the browser|Reinstalar o navegador|Reinstalar el navegador`, `Unrelated.|Sem relação.|Sin relación.`],
      [`Add a second monitor|Colocar outro monitor|Agregar otro monitor`, `Unrelated.|Sem relação.|Sin relación.`],
      [`Turn off the firewall|Desligar o firewall|Apagar el firewall`, `Unrelated and unsafe.|Sem relação e inseguro.|Sin relación e inseguro.`]]),
    Q('c1:4', 1, `Paying monthly to use email and office apps over the internet is which cloud model?|Pagar por mês para usar e-mail e apps de escritório pela internet é qual modelo de nuvem?|Pagar mensual por usar correo y apps de oficina por internet es ¿qué modelo de nube?`, [
      [`SaaS (Software as a Service)|SaaS (Software como Serviço)|SaaS (Software como Servicio)`, `You use finished software; the provider runs everything.|Você usa o software pronto; o provedor cuida de tudo.|Usas el software terminado; el proveedor maneja todo.`],
      [`IaaS|IaaS|IaaS`, `IaaS rents virtual machines and storage.|IaaS aluga máquinas virtuais e armazenamento.|IaaS alquila máquinas virtuales y almacenamiento.`],
      [`PaaS|PaaS|PaaS`, `PaaS is a platform for developers.|PaaS é uma plataforma para desenvolvedores.|PaaS es una plataforma para desarrolladores.`],
      [`On-premises|Local (on-premises)|Local (on-premises)`, `On-premises runs in your own building.|Local roda no seu prédio.|Local corre en tu propio edificio.`]]),
    Q('c1:4', 3, `What does "rapid elasticity" mean in cloud computing?|O que significa "elasticidade rápida" na nuvem?|¿Qué significa "elasticidad rápida" en la nube?`, [
      [`Resources grow or shrink quickly to match demand|Recursos crescem ou diminuem rápido conforme a demanda|Los recursos crecen o se reducen rápido según la demanda`, `Like adding servers on Black Friday and removing them after.|Como pôr servidores na Black Friday e tirar depois.|Como sumar servidores en Black Friday y quitarlos después.`],
      [`Cables are flexible|Os cabos são flexíveis|Los cables son flexibles`, `Not about cables.|Não é sobre cabos.|No es sobre cables.`],
      [`Data is deleted fast|Dados são apagados rápido|Los datos se borran rápido`, `No.|Não.|No.`],
      [`Prices never change|Os preços nunca mudam|Los precios nunca cambian`, `Cloud costs follow usage.|O custo segue o uso.|El costo sigue al uso.`]]),

    // ---------- Core 1 · 5 Hardware & network troubleshooting
    Q('c1:5', 2, `A PC beeps and shows nothing on screen right after power-on. What is happening?|O PC apita e não mostra nada logo ao ligar. O que está acontecendo?|La PC pita y no muestra nada al encender. ¿Qué pasa?`, [
      [`POST found a hardware problem; the beep code points to it (often RAM or video)|O POST achou um problema de hardware; o código de bipes indica qual (muitas vezes RAM ou vídeo)|El POST encontró un problema de hardware; el código de pitidos lo indica (a menudo RAM o video)`, `Look up the beep pattern for that motherboard.|Procure o padrão de bipes dessa placa-mãe.|Busca el patrón de pitidos de esa placa madre.`],
      [`Windows is updating|O Windows está atualizando|Windows se está actualizando`, `Windows hasn't started yet.|O Windows nem começou.|Windows aún no arrancó.`],
      [`The Wi-Fi password changed|A senha do Wi-Fi mudou|Cambió la contraseña del Wi-Fi`, `Unrelated to startup beeps.|Não tem relação com bipes.|No tiene relación con los pitidos.`],
      [`The printer is out of paper|A impressora está sem papel|La impresora no tiene papel`, `Unrelated.|Sem relação.|Sin relación.`]]),
    Q('c1:5', 2, `A desktop shuts off by itself after 10 minutes of gaming. Most likely cause?|O desktop desliga sozinho depois de 10 minutos jogando. Causa provável?|La PC se apaga sola tras 10 minutos de juego. ¿Causa probable?`, [
      [`Overheating: dust, a failed fan or dried thermal paste|Superaquecimento: poeira, ventoinha parada ou pasta térmica seca|Sobrecalentamiento: polvo, ventilador dañado o pasta térmica seca`, `Heavy load + time = heat. Check temperatures and clean.|Carga pesada + tempo = calor. Veja temperaturas e limpe.|Carga pesada + tiempo = calor. Revisa temperaturas y limpia.`],
      [`A bad keyboard|Teclado com defeito|Teclado dañado`, `A keyboard can't shut a PC off.|Teclado não desliga o PC.|Un teclado no apaga la PC.`],
      [`An old wallpaper|Papel de parede antigo|Fondo de pantalla viejo`, `Cosmetic.|Visual.|Visual.`],
      [`Too many browser bookmarks|Favoritos demais no navegador|Demasiados marcadores`, `Not a cause of shutdowns.|Não desliga o PC.|No apaga la PC.`]]),
    Q('c1:5', 2, `Printed pages have a repeating smudge every few centimeters on a laser printer. What do you check?|As páginas da impressora laser têm uma mancha que se repete a cada poucos centímetros. O que verificar?|Las páginas de la impresora láser tienen una mancha que se repite cada pocos centímetros. ¿Qué revisas?`, [
      [`The drum or a roller (the spacing matches its size)|O cilindro ou um rolo (o espaço bate com o tamanho dele)|El tambor o un rodillo (la distancia coincide con su tamaño)`, `A mark that repeats comes from something that rotates.|Marca repetida vem de algo que gira.|Una marca que se repite viene de algo que gira.`],
      [`The Wi-Fi signal|O sinal Wi-Fi|La señal Wi-Fi`, `Network problems don't draw smudges.|Rede não desenha manchas.|La red no dibuja manchas.`],
      [`The printer driver language|O idioma do driver|El idioma del controlador`, `That causes garbage text, not repeating marks.|Isso dá texto estranho, não manchas repetidas.|Eso da texto raro, no manchas repetidas.`],
      [`The paper size setting only|Só o tamanho do papel|Solo el tamaño de papel`, `Doesn't cause smudges.|Não causa manchas.|No causa manchas.`]]),
    Q('c1:5', 2, `Pages from a laser printer smear when you rub them. Which part is failing?|As páginas da impressora laser borram quando você esfrega. Qual peça está falhando?|Las páginas de la impresora láser se corren al frotarlas. ¿Qué pieza falla?`, [
      [`The fuser|O fusor|El fusor`, `The fuser melts toner onto the paper with heat and pressure.|O fusor derrete o toner no papel com calor e pressão.|El fusor derrite el tóner en el papel con calor y presión.`],
      [`The ink cartridge|O cartucho de tinta|El cartucho de tinta`, `Laser printers use toner, not ink.|Laser usa toner, não tinta.|Las láser usan tóner, no tinta.`],
      [`The network cable|O cabo de rede|El cable de red`, `Unrelated to print quality.|Não afeta a qualidade.|No afecta la calidad.`],
      [`The paper tray label|A etiqueta da bandeja|La etiqueta de la bandeja`, `Unrelated.|Sem relação.|Sin relación.`]]),
    Q('c1:5', 2, `A PC shows "No boot device found" after a new SSD was installed. First check?|O PC mostra "Nenhum dispositivo de boot" depois de instalar um SSD novo. Primeira verificação?|La PC muestra "No se encontró dispositivo de arranque" tras instalar un SSD nuevo. ¿Primera revisión?`, [
      [`The boot order in BIOS/UEFI and that the drive is detected|A ordem de boot na BIOS/UEFI e se o disco foi detectado|El orden de arranque en la BIOS/UEFI y que el disco se detecte`, `The PC may be trying the new empty drive first.|O PC pode estar tentando o disco novo e vazio primeiro.|La PC puede estar probando primero el disco nuevo y vacío.`],
      [`Replace the monitor|Trocar o monitor|Cambiar el monitor`, `The monitor shows the message fine.|O monitor mostra a mensagem.|El monitor muestra el mensaje bien.`],
      [`Reset the router|Reiniciar o roteador|Reiniciar el router`, `Booting doesn't need the network.|Iniciar não precisa da rede.|Arrancar no necesita la red.`],
      [`Update the antivirus|Atualizar o antivírus|Actualizar el antivirus`, `Windows hasn't started.|O Windows nem iniciou.|Windows no arrancó.`]]),
    Q('c1:5', 1, `A user's PC has a 169.254.x.x address. What does that tell you?|O PC do usuário tem endereço 169.254.x.x. O que isso indica?|La PC del usuario tiene una dirección 169.254.x.x. ¿Qué indica?`, [
      [`It couldn't reach the DHCP server (APIPA address)|Não alcançou o servidor DHCP (endereço APIPA)|No pudo llegar al servidor DHCP (dirección APIPA)`, `Check the cable, Wi-Fi or the DHCP server.|Confira o cabo, o Wi-Fi ou o servidor DHCP.|Revisa el cable, el Wi-Fi o el servidor DHCP.`],
      [`It's working perfectly|Está funcionando perfeitamente|Funciona perfecto`, `It won't reach the internet with that address.|Não chega à internet com esse endereço.|No llegará a internet con esa dirección.`],
      [`It has a virus|Tem vírus|Tiene virus`, `Not by itself.|Não necessariamente.|No necesariamente.`],
      [`The printer is offline|A impressora está offline|La impresora está desconectada`, `Unrelated.|Sem relação.|Sin relación.`]]),
    Q('c1:5', 2, `Users can reach websites by IP address but not by name. What is broken?|Usuários acessam sites pelo IP, mas não pelo nome. O que está quebrado?|Los usuarios llegan a sitios por IP, pero no por nombre. ¿Qué falla?`, [
      [`DNS|DNS|DNS`, `DNS turns names into IP addresses.|O DNS transforma nomes em IPs.|El DNS convierte nombres en IP.`],
      [`The network cable|O cabo de rede|El cable de red`, `IP traffic works, so the cable is fine.|O tráfego por IP funciona, então o cabo está bom.|El tráfico por IP funciona, así que el cable está bien.`],
      [`The monitor|O monitor|El monitor`, `Unrelated.|Sem relação.|Sin relación.`],
      [`The power supply|A fonte|La fuente`, `The PC is running.|O PC está ligado.|La PC está encendida.`]]),
    Q('c1:5', 3, `A RAID 5 array shows "degraded" and one drive has a red light. Best action?|Um RAID 5 aparece como "degradado" e um disco está com luz vermelha. Melhor ação?|Un RAID 5 aparece "degradado" y un disco tiene luz roja. ¿Mejor acción?`, [
      [`Confirm the backup, replace the failed drive and let the array rebuild|Conferir o backup, trocar o disco com falha e deixar o RAID reconstruir|Confirmar el respaldo, cambiar el disco con falla y dejar que el arreglo se reconstruya`, `RAID 5 survives one failure, but a second failure loses data.|O RAID 5 aguenta uma falha, mas uma segunda perde dados.|RAID 5 aguanta una falla, pero una segunda pierde datos.`],
      [`Ignore it, RAID is a backup|Ignorar, RAID é backup|Ignorarlo, RAID es respaldo`, `RAID is not a backup.|RAID não é backup.|RAID no es respaldo.`],
      [`Pull out a second drive to test|Tirar outro disco para testar|Sacar otro disco para probar`, `That destroys the array.|Isso destrói o RAID.|Eso destruye el arreglo.`],
      [`Format all the drives|Formatar todos os discos|Formatear todos los discos`, `That erases everything.|Isso apaga tudo.|Eso borra todo.`]]),
    Q('c1:5', 1, `Before opening a desktop to replace RAM, you should…|Antes de abrir o desktop para trocar a RAM, você deve…|Antes de abrir la PC para cambiar la RAM, debes…`, [
      [`Shut down, unplug it and use an ESD strap|Desligar, tirar da tomada e usar pulseira antiestática|Apagarla, desenchufarla y usar pulsera antiestática`, `Protects you and the parts.|Protege você e as peças.|Te protege a ti y a las piezas.`],
      [`Leave it running to save time|Deixar ligado para ganhar tempo|Dejarla encendida para ahorrar tiempo`, `Dangerous and can damage parts.|Perigoso e pode estragar peças.|Peligroso y puede dañar piezas.`],
      [`Rub your feet on the carpet|Esfregar os pés no carpete|Frotar los pies en la alfombra`, `That builds static electricity.|Isso gera estática.|Eso genera estática.`],
      [`Spray water to cool it|Borrifar água para esfriar|Rociar agua para enfriar`, `Never.|Nunca.|Nunca.`]]),

    // ---------- Core 2 · 2 Security
    Q('c2:2', 2, `A user gets an MFA push they didn't request, ten times in a row. What should they do?|O usuário recebe dez pedidos de MFA seguidos que não fez. O que fazer?|El usuario recibe diez avisos de MFA seguidos que no pidió. ¿Qué hace?`, [
      [`Deny them and report it: someone has their password|Negar e avisar a TI: alguém tem a senha dele|Rechazarlos y avisar a TI: alguien tiene su contraseña`, `This is "MFA fatigue". Change the password too.|Isso é "fadiga de MFA". Troque a senha também.|Esto es "fatiga de MFA". Cambia la contraseña también.`],
      [`Approve one so they stop|Aprovar um para parar|Aprobar uno para que paren`, `That lets the attacker in.|Isso deixa o atacante entrar.|Eso deja entrar al atacante.`],
      [`Turn off the phone forever|Desligar o celular para sempre|Apagar el teléfono para siempre`, `Doesn't fix the stolen password.|Não resolve a senha roubada.|No arregla la contraseña robada.`],
      [`Ignore it|Ignorar|Ignorarlo`, `It must be reported.|Precisa ser avisado.|Hay que reportarlo.`]]),
    Q('c2:2', 2, `Which Wi-Fi security should a new office access point use?|Qual segurança de Wi-Fi um novo ponto de acesso deve usar?|¿Qué seguridad Wi-Fi debe usar un punto de acceso nuevo?`, [
      [`WPA3 (or WPA2-AES if devices are old)|WPA3 (ou WPA2-AES se os aparelhos forem antigos)|WPA3 (o WPA2-AES si los equipos son viejos)`, `WPA3 is the current standard.|WPA3 é o padrão atual.|WPA3 es el estándar actual.`],
      [`WEP|WEP|WEP`, `WEP can be cracked in minutes.|WEP é quebrado em minutos.|WEP se rompe en minutos.`],
      [`Open network|Rede aberta|Red abierta`, `Anyone could join and listen.|Qualquer um entra e escuta.|Cualquiera entra y escucha.`],
      [`WPA with TKIP|WPA com TKIP|WPA con TKIP`, `Old and weak.|Antigo e fraco.|Viejo y débil.`]]),
    Q('c2:2', 3, `Someone follows an employee through a badge door without scanning. What attack is this?|Alguém entra atrás de um funcionário pela porta de crachá sem passar o seu. Que ataque é esse?|Alguien entra detrás de un empleado por la puerta con tarjeta sin pasar la suya. ¿Qué ataque es?`, [
      [`Tailgating (piggybacking)|Tailgating (carona)|Tailgating (a cuestas)`, `Physical social engineering. Politely ask them to badge in.|Engenharia social física. Peça com educação para usar o crachá.|Ingeniería social física. Pide con amabilidad que pase su tarjeta.`],
      [`Phishing|Phishing|Phishing`, `Phishing uses messages.|Phishing usa mensagens.|El phishing usa mensajes.`],
      [`Ransomware|Ransomware|Ransomware`, `That's malware.|Isso é malware.|Eso es malware.`],
      [`DDoS|DDoS|DDoS`, `That floods a network.|Isso inunda uma rede.|Eso inunda una red.`]]),
    Q('c2:2', 1, `What's the safest way to dispose of an old hard drive with company data?|Qual o jeito mais seguro de descartar um HD antigo com dados da empresa?|¿Cuál es la forma más segura de desechar un disco viejo con datos de la empresa?`, [
      [`Secure wipe or physical destruction, with a certificate|Apagamento seguro ou destruição física, com certificado|Borrado seguro o destrucción física, con certificado`, `Prove the data can't be recovered.|Prove que os dados não voltam.|Demuestra que los datos no se recuperan.`],
      [`Delete the files and empty the recycle bin|Apagar os arquivos e esvaziar a lixeira|Borrar archivos y vaciar la papelera`, `Files can still be recovered.|Os arquivos ainda podem ser recuperados.|Los archivos aún se pueden recuperar.`],
      [`Quick format|Formatação rápida|Formato rápido`, `Data stays on the disk.|Os dados ficam no disco.|Los datos quedan en el disco.`],
      [`Give it to a student|Dar para um aluno|Regalarlo a un estudiante`, `Data leak risk.|Risco de vazamento.|Riesgo de fuga de datos.`]]),

    // ---------- Core 2 · 3 Software troubleshooting
    Q('c2:3', 2, `Windows shows a blue screen (BSOD) right after a new driver was installed. Best fix?|O Windows dá tela azul logo depois de instalar um driver novo. Melhor solução?|Windows muestra pantalla azul justo después de instalar un controlador nuevo. ¿Mejor solución?`, [
      [`Boot into Safe Mode and roll back the driver|Entrar no Modo Seguro e reverter o driver|Entrar en Modo seguro y revertir el controlador`, `Undo the last change first.|Desfaça a última mudança primeiro.|Deshaz el último cambio primero.`],
      [`Replace the CPU|Trocar a CPU|Cambiar el CPU`, `The timing points to the driver.|O momento aponta para o driver.|El momento apunta al controlador.`],
      [`Buy more RAM|Comprar mais RAM|Comprar más RAM`, `Not the cause here.|Não é a causa aqui.|No es la causa aquí.`],
      [`Ignore it|Ignorar|Ignorarlo`, `It will keep crashing.|Vai continuar travando.|Seguirá fallando.`]]),
    Q('c2:3', 2, `An app crashes every time it opens, only for one user. What do you try?|Um app trava toda vez que abre, só para um usuário. O que tentar?|Una app se cierra cada vez que abre, solo para un usuario. ¿Qué pruebas?`, [
      [`Repair or reset the app, or clear its settings in the user's profile|Reparar ou redefinir o app, ou limpar as configurações no perfil do usuário|Reparar o restablecer la app, o borrar sus ajustes en el perfil del usuario`, `Problems for one user often live in that user's profile.|Problema de um usuário costuma estar no perfil dele.|Los problemas de un usuario suelen estar en su perfil.`],
      [`Reinstall Windows on every PC|Reinstalar o Windows em todos os PCs|Reinstalar Windows en todas las PC`, `Way too much.|Exagero.|Exagerado.`],
      [`Replace the monitor|Trocar o monitor|Cambiar el monitor`, `Unrelated.|Sem relação.|Sin relación.`],
      [`Change the Wi-Fi password|Trocar a senha do Wi-Fi|Cambiar la contraseña del Wi-Fi`, `Unrelated.|Sem relação.|Sin relación.`]]),
    Q('c2:3', 2, `The browser keeps opening ads and the home page changed by itself. Likely cause?|O navegador abre anúncios sozinho e a página inicial mudou. Causa provável?|El navegador abre anuncios solo y la página de inicio cambió. ¿Causa probable?`, [
      [`A malicious extension or adware|Uma extensão maliciosa ou adware|Una extensión maliciosa o adware`, `Remove unknown extensions, reset the browser and scan.|Remova extensões desconhecidas, redefina o navegador e escaneie.|Quita extensiones desconocidas, restablece el navegador y escanea.`],
      [`A failing power supply|Fonte com defeito|Fuente con falla`, `Hardware doesn't change home pages.|Hardware não muda página inicial.|El hardware no cambia la página de inicio.`],
      [`Too little disk space|Pouco espaço em disco|Poco espacio en disco`, `Doesn't cause ads.|Não causa anúncios.|No causa anuncios.`],
      [`A loose keyboard cable|Cabo do teclado solto|Cable del teclado suelto`, `Unrelated.|Sem relação.|Sin relación.`]]),
    Q('c2:3', 3, `Which steps follow the malware removal order taught for A+?|Quais passos seguem a ordem de remoção de malware ensinada no A+?|¿Qué pasos siguen el orden de eliminación de malware de A+?`, [
      [`Identify, quarantine, disable System Restore, remediate, schedule scans, enable System Restore, educate|Identificar, isolar, desativar a Restauração, remediar, agendar verificações, reativar a Restauração, orientar|Identificar, aislar, desactivar Restaurar sistema, remediar, programar análisis, reactivar Restaurar, educar`, `Disabling restore points stops malware hiding in them.|Desativar pontos de restauração impede o malware de se esconder neles.|Desactivar los puntos de restauración evita que el malware se esconda ahí.`],
      [`Remediate first, then think|Remediar primeiro, pensar depois|Remediar primero, pensar después`, `Identify and isolate first.|Identifique e isole antes.|Identifica y aísla primero.`],
      [`Educate the user, then unplug the monitor|Orientar o usuário e tirar o monitor|Educar al usuario y desconectar el monitor`, `Wrong order and wrong step.|Ordem e passo errados.|Orden y paso equivocados.`],
      [`Format immediately without a backup|Formatar na hora sem backup|Formatear de inmediato sin respaldo`, `Can destroy needed data.|Pode destruir dados.|Puede destruir datos.`]]),
    Q('c2:3', 1, `Windows is very slow after startup. Which tool shows apps that start with Windows?|O Windows fica muito lento ao iniciar. Qual ferramenta mostra os apps que iniciam com ele?|Windows va muy lento al arrancar. ¿Qué herramienta muestra las apps que arrancan con él?`, [
      [`Task Manager → Startup apps|Gerenciador de Tarefas → Apps de inicialização|Administrador de tareas → Apps de arranque`, `Disable the high-impact apps the user doesn't need.|Desative os de alto impacto que o usuário não precisa.|Desactiva las de alto impacto que no necesita.`],
      [`Disk Management|Gerenciamento de Disco|Administración de discos`, `That manages partitions.|Isso gerencia partições.|Eso gestiona particiones.`],
      [`Paint|Paint|Paint`, `A drawing app.|Um app de desenho.|Una app de dibujo.`],
      [`Calculator|Calculadora|Calculadora`, `Not a system tool.|Não é ferramenta do sistema.|No es herramienta del sistema.`]]),
    Q('c2:3', 2, `A mobile app keeps closing on a phone. First steps?|Um app fecha sozinho no celular. Primeiros passos?|Una app se cierra sola en el teléfono. ¿Primeros pasos?`, [
      [`Force-stop it, update the app and OS, clear the app cache, then reinstall|Forçar a parada, atualizar app e sistema, limpar o cache do app e reinstalar|Forzar detención, actualizar app y sistema, borrar caché de la app y reinstalar`, `Start simple and go step by step.|Comece simples e vá passo a passo.|Empieza simple y avanza paso a paso.`],
      [`Factory reset the phone right away|Restaurar o celular de fábrica na hora|Restablecer el teléfono de fábrica de inmediato`, `Last resort, after a backup.|Último recurso, depois de backup.|Último recurso, tras un respaldo.`],
      [`Replace the screen|Trocar a tela|Cambiar la pantalla`, `Hardware isn't the issue.|O hardware não é o problema.|El hardware no es el problema.`],
      [`Remove the SIM card|Tirar o chip|Quitar la SIM`, `Unrelated.|Sem relação.|Sin relación.`]]),
    Q('c2:3', 2, `After an update, a PC is stuck in a restart loop. Which recovery option helps most?|Depois de uma atualização, o PC fica reiniciando sem parar. Qual opção de recuperação ajuda mais?|Tras una actualización, la PC queda en un ciclo de reinicios. ¿Qué opción de recuperación ayuda más?`, [
      [`Windows Recovery Environment: uninstall the latest update or use System Restore|Ambiente de Recuperação: desinstalar a última atualização ou usar a Restauração do Sistema|Entorno de recuperación: desinstalar la última actualización o usar Restaurar sistema`, `Undo the change that started the loop.|Desfaça a mudança que causou o problema.|Deshaz el cambio que causó el problema.`],
      [`Replace the hard drive immediately|Trocar o HD na hora|Cambiar el disco de inmediato`, `Try software recovery first.|Tente recuperação por software antes.|Prueba la recuperación por software antes.`],
      [`Unplug the router|Tirar o roteador da tomada|Desenchufar el router`, `Unrelated.|Sem relação.|Sin relación.`],
      [`Change the screen resolution|Mudar a resolução|Cambiar la resolución`, `You can't even reach the desktop.|Nem chega à área de trabalho.|Ni siquiera llegas al escritorio.`]]),
    Q('c2:3', 2, `A user says files have strange new extensions and a note asks for payment. What do you do first?|O usuário diz que os arquivos têm extensões estranhas e um aviso pede pagamento. O que fazer primeiro?|El usuario dice que los archivos tienen extensiones raras y una nota pide un pago. ¿Qué haces primero?`, [
      [`Disconnect the PC from the network and report it to security|Desconectar o PC da rede e avisar a segurança|Desconectar la PC de la red y avisar a seguridad`, `This is ransomware. Stop it from spreading.|É ransomware. Impeça que se espalhe.|Es ransomware. Evita que se propague.`],
      [`Pay the ransom quickly|Pagar o resgate rápido|Pagar el rescate rápido`, `No guarantee, and it funds crime.|Sem garantia, e financia o crime.|Sin garantía, y financia el crimen.`],
      [`Rename the files back|Renomear os arquivos de volta|Renombrar los archivos otra vez`, `The data is encrypted; renaming won't help.|Os dados estão criptografados; renomear não ajuda.|Los datos están cifrados; renombrar no ayuda.`],
      [`Keep working and ignore it|Continuar trabalhando e ignorar|Seguir trabajando e ignorarlo`, `It will spread.|Vai se espalhar.|Se propagará.`]]),
    Q('c2:3', 1, `A Windows app says "a required .dll file is missing". Good first fix?|Um app do Windows diz "falta um arquivo .dll". Boa primeira solução?|Una app de Windows dice "falta un archivo .dll". ¿Buena primera solución?`, [
      [`Repair or reinstall the app from the official source|Reparar ou reinstalar o app pela fonte oficial|Reparar o reinstalar la app desde la fuente oficial`, `The installer puts the right files back.|O instalador recoloca os arquivos certos.|El instalador vuelve a poner los archivos correctos.`],
      [`Download the .dll from a random website|Baixar a .dll de um site qualquer|Descargar la .dll de un sitio cualquiera`, `Common way to get malware.|Jeito comum de pegar malware.|Forma común de conseguir malware.`],
      [`Delete the app's folder and hope|Apagar a pasta do app e torcer|Borrar la carpeta de la app y esperar`, `That breaks it more.|Isso piora.|Eso lo empeora.`],
      [`Change the wallpaper|Trocar o papel de parede|Cambiar el fondo`, `Unrelated.|Sem relação.|Sin relación.`]]),

    // ---------- Core 2 · 1 Operating systems
    Q('c2:1', 2, `Which Windows command checks and repairs protected system files?|Qual comando do Windows verifica e repara arquivos protegidos do sistema?|¿Qué comando de Windows revisa y repara archivos protegidos del sistema?`, [
      [`sfc /scannow|sfc /scannow|sfc /scannow`, `System File Checker. DISM can repair the image it uses.|Verificador de Arquivos do Sistema. O DISM repara a imagem que ele usa.|Comprobador de archivos del sistema. DISM repara la imagen que usa.`],
      [`ipconfig /all|ipconfig /all|ipconfig /all`, `Shows network settings.|Mostra configurações de rede.|Muestra ajustes de red.`],
      [`ping|ping|ping`, `Tests a connection.|Testa conexão.|Prueba una conexión.`],
      [`format c:|format c:|format c:`, `Erases the drive!|Apaga o disco!|¡Borra el disco!`]]),
    Q('c2:1', 2, `Which Windows edition is needed to join a company domain and use BitLocker management?|Qual edição do Windows é necessária para entrar no domínio da empresa e gerenciar o BitLocker?|¿Qué edición de Windows se necesita para unirse al dominio de la empresa y gestionar BitLocker?`, [
      [`Pro (or Enterprise/Education)|Pro (ou Enterprise/Education)|Pro (o Enterprise/Education)`, `Home can't join a domain.|A Home não entra em domínio.|Home no se une a un dominio.`],
      [`Home|Home|Home`, `No domain join.|Sem entrada em domínio.|Sin unión a dominio.`],
      [`Any edition in S mode|Qualquer edição no modo S|Cualquier edición en modo S`, `S mode limits apps.|O modo S limita apps.|El modo S limita apps.`],
      [`None|Nenhuma|Ninguna`, `Pro and higher can.|Pro e superiores podem.|Pro y superiores pueden.`]]),
  ];
  window.V9DATA.BANK.push(...B);
})();
