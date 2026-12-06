/* v9.5 exam-level question bank, part 4: Network Technician part 1 (OSI/TCP-IP, switching, routing, device CLI).
   Tagged with CompTIA Network+ N10-009 domains (n:1 concepts, n:2 implementation, n:3 operations, n:4 security, n:5 troubleshooting)
   and aligned with CCNA 200-301 v2.0. Original questions; correct option first, shuffled at runtime. */
(function () {
  const L = window.TQ_L;
  const Q = (dom, lv, q, o) => ({ dom, lv, q: L(q), o: o.map(x => L(x[0])), why: o.map(x => L(x[1])), a: 0, e: L(o[0][1]) });
  const B = [
    Q('n:1', 1, `A user's laptop has a link light but no IP address. Using the OSI model, which layer have you already confirmed works?|O notebook do usuário tem luz de link, mas não tem IP. Pelo modelo OSI, qual camada você já confirmou que funciona?|La laptop del usuario tiene luz de enlace pero no tiene IP. Según el modelo OSI, ¿qué capa ya confirmaste que funciona?`, [
      [`Layer 1 (Physical)|Camada 1 (Física)|Capa 1 (Física)`, `A link light means the cable and signal are fine.|Luz de link quer dizer que cabo e sinal estão bons.|La luz de enlace significa que el cable y la señal están bien.`],
      [`Layer 3 (Network)|Camada 3 (Rede)|Capa 3 (Red)`, `No IP address means layer 3 is NOT working yet.|Sem IP, a camada 3 ainda NÃO funciona.|Sin IP, la capa 3 aún NO funciona.`],
      [`Layer 7 (Application)|Camada 7 (Aplicação)|Capa 7 (Aplicación)`, `Apps can't work without an IP.|Apps não funcionam sem IP.|Las apps no funcionan sin IP.`],
      [`Layer 4 (Transport)|Camada 4 (Transporte)|Capa 4 (Transporte)`, `Transport needs layer 3 first.|O transporte precisa da camada 3 antes.|El transporte necesita la capa 3 antes.`]]),
    Q('n:1', 2, `Which header does a router read to decide where to send a packet?|Qual cabeçalho o roteador lê para decidir para onde mandar um pacote?|¿Qué encabezado lee el router para decidir adónde enviar un paquete?`, [
      [`The destination IP address (layer 3)|O IP de destino (camada 3)|La IP de destino (capa 3)`, `Routers work at layer 3.|Roteadores trabalham na camada 3.|Los routers trabajan en capa 3.`],
      [`The destination MAC address|O MAC de destino|La MAC de destino`, `That's what switches use (layer 2).|Isso é o que switches usam (camada 2).|Eso usan los switches (capa 2).`],
      [`The TCP port|A porta TCP|El puerto TCP`, `Ports pick the app, not the path.|Portas escolhem o app, não o caminho.|Los puertos eligen la app, no el camino.`],
      [`The cable color|A cor do cabo|El color del cable`, `Not a header.|Não é cabeçalho.|No es un encabezado.`]]),
    Q('n:1', 2, `Put the data units in order from the application down to the wire.|Coloque as unidades de dados em ordem, do aplicativo até o cabo.|Ordena las unidades de datos desde la aplicación hasta el cable.`, [
      [`Data → segment → packet → frame → bits|Dados → segmento → pacote → quadro → bits|Datos → segmento → paquete → trama → bits`, `Each layer adds its own header.|Cada camada adiciona seu cabeçalho.|Cada capa agrega su encabezado.`],
      [`Frame → packet → segment → bits|Quadro → pacote → segmento → bits|Trama → paquete → segmento → bits`, `That's upside down.|Está de cabeça para baixo.|Está al revés.`],
      [`Bits → frame → packet → data|Bits → quadro → pacote → dados|Bits → trama → paquete → datos`, `That's the receiver's direction.|Essa é a direção de quem recebe.|Esa es la dirección de quien recibe.`],
      [`Packet → data → frame → segment|Pacote → dados → quadro → segmento|Paquete → datos → trama → segmento`, `Mixed up.|Embaralhado.|Mezclado.`]]),
    Q('n:2', 2, `Two switches are connected by two cables. What stops a broadcast storm?|Dois switches estão ligados por dois cabos. O que impede uma tempestade de broadcast?|Dos switches están conectados con dos cables. ¿Qué evita una tormenta de broadcast?`, [
      [`Spanning tree blocking one of the links|O spanning tree bloqueando um dos links|Spanning tree bloqueando uno de los enlaces`, `One path forwards; the other waits as backup.|Um caminho encaminha; o outro espera como reserva.|Un camino reenvía; el otro espera como respaldo.`],
      [`DHCP|DHCP|DHCP`, `DHCP hands out addresses, not loop protection.|DHCP entrega endereços, não protege contra loop.|DHCP entrega direcciones, no protege de bucles.`],
      [`A longer cable|Um cabo mais longo|Un cable más largo`, `Length doesn't matter.|O comprimento não importa.|La longitud no importa.`],
      [`Turning off the VLANs|Desligar as VLANs|Apagar las VLAN`, `Loops still happen.|Loops acontecem do mesmo jeito.|Los bucles siguen ocurriendo.`]]),
    Q('n:2', 3, `Switch A has bridge priority 32768 and MAC ...0A. Switch B has priority 24576 and MAC ...FF. Which becomes the root bridge?|O switch A tem prioridade 32768 e MAC ...0A. O switch B tem prioridade 24576 e MAC ...FF. Qual vira root bridge?|El switch A tiene prioridad 32768 y MAC ...0A. El switch B tiene prioridad 24576 y MAC ...FF. ¿Cuál será el root bridge?`, [
      [`Switch B: lower priority wins before MAC is compared|Switch B: a menor prioridade vence antes de comparar o MAC|Switch B: la menor prioridad gana antes de comparar la MAC`, `Bridge ID = priority first, then MAC.|Bridge ID = prioridade primeiro, depois MAC.|Bridge ID = prioridad primero, luego MAC.`],
      [`Switch A: lower MAC|Switch A: MAC menor|Switch A: MAC menor`, `MAC only breaks a priority tie.|O MAC só desempata a prioridade.|La MAC solo desempata la prioridad.`],
      [`Both share the root role|Os dois dividem a raiz|Ambos comparten la raíz`, `There is one root per tree.|Há uma raiz por árvore.|Hay una raíz por árbol.`],
      [`Whichever was powered on first|O que ligou primeiro|El que se encendió primero`, `Boot order doesn't decide.|A ordem de ligar não decide.|El orden de encendido no decide.`]]),
    Q('n:2', 2, `A PC on an access port in VLAN 10 can't reach a PC in VLAN 20 on the same switch. Why?|Um PC na VLAN 10 não alcança um PC na VLAN 20 no mesmo switch. Por quê?|Una PC en la VLAN 10 no llega a una PC en la VLAN 20 en el mismo switch. ¿Por qué?`, [
      [`Different VLANs need a router or layer-3 switch to talk|VLANs diferentes precisam de roteador ou switch camada 3 para conversar|VLAN distintas necesitan un router o switch capa 3 para hablar`, `Each VLAN is a separate network.|Cada VLAN é uma rede separada.|Cada VLAN es una red separada.`],
      [`The cables are too short|Os cabos são curtos demais|Los cables son muy cortos`, `Not related.|Sem relação.|Sin relación.`],
      [`DNS is down|O DNS caiu|El DNS cayó`, `They can't even reach each other by IP.|Nem por IP eles se alcançam.|Ni por IP se alcanzan.`],
      [`The switch is out of MAC addresses|O switch ficou sem MACs|El switch se quedó sin MAC`, `Not a thing that happens here.|Não é isso.|No es eso.`]]),
    Q('n:2', 3, `An EtherChannel won't form between two switches. One side uses "mode active", the other "mode desirable". Fix?|Um EtherChannel não sobe entre dois switches. Um lado usa "mode active", o outro "mode desirable". Solução?|Un EtherChannel no se forma entre dos switches. Un lado usa "mode active" y el otro "mode desirable". ¿Solución?`, [
      [`Use LACP on both sides (active/active or active/passive)|Usar LACP nos dois lados (active/active ou active/passive)|Usar LACP en ambos lados (active/active o active/passive)`, `active is LACP; desirable is PAgP. They don't talk to each other.|active é LACP; desirable é PAgP. Eles não conversam.|active es LACP; desirable es PAgP. No se entienden.`],
      [`Unplug one cable|Desligar um cabo|Desconectar un cable`, `Doesn't fix the protocol mismatch.|Não resolve a diferença de protocolo.|No arregla la diferencia de protocolo.`],
      [`Disable spanning tree|Desligar o spanning tree|Apagar spanning tree`, `Dangerous and unrelated.|Perigoso e sem relação.|Peligroso y sin relación.`],
      [`Change the hostname|Mudar o hostname|Cambiar el hostname`, `Unrelated.|Sem relação.|Sin relación.`]]),
    Q('n:2', 2, `Which feature should be enabled on switch ports that connect only to PCs, so they start forwarding immediately?|Qual recurso ligar nas portas que só conectam PCs, para encaminharem na hora?|¿Qué función activar en puertos que solo conectan PC, para que reenvíen de inmediato?`, [
      [`PortFast (with BPDU guard)|PortFast (com BPDU guard)|PortFast (con BPDU guard)`, `Skips the waiting states; BPDU guard protects against plugged-in switches.|Pula os estados de espera; o BPDU guard protege contra switches ligados ali.|Salta los estados de espera; BPDU guard protege contra switches conectados.`],
      [`Trunk mode|Modo trunk|Modo troncal`, `Trunks are for switch-to-switch links.|Trunk é para ligar switches.|Las troncales son entre switches.`],
      [`OSPF|OSPF|OSPF`, `That's a routing protocol.|É protocolo de roteamento.|Es un protocolo de enrutamiento.`],
      [`Root primary|Root primary|Root primary`, `That sets the root bridge.|Isso define a root bridge.|Eso define el root bridge.`]]),
    Q('n:2', 2, `A router has routes 10.0.0.0/8, 10.1.0.0/16 and 0.0.0.0/0. Where does a packet to 10.1.7.7 go?|O roteador tem rotas 10.0.0.0/8, 10.1.0.0/16 e 0.0.0.0/0. Para onde vai um pacote para 10.1.7.7?|El router tiene rutas 10.0.0.0/8, 10.1.0.0/16 y 0.0.0.0/0. ¿Adónde va un paquete a 10.1.7.7?`, [
      [`10.1.0.0/16, the longest matching prefix|10.1.0.0/16, o prefixo mais longo que serve|10.1.0.0/16, el prefijo más largo que coincide`, `More specific beats less specific.|Mais específica vence a menos específica.|Más específica gana a menos específica.`],
      [`10.0.0.0/8|10.0.0.0/8|10.0.0.0/8`, `Matches, but /16 is more specific.|Serve, mas a /16 é mais específica.|Coincide, pero la /16 es más específica.`],
      [`0.0.0.0/0|0.0.0.0/0|0.0.0.0/0`, `Only used when nothing else matches.|Só usada quando nada mais serve.|Solo se usa si nada más coincide.`],
      [`It is dropped|É descartado|Se descarta`, `Several routes match.|Várias rotas servem.|Varias rutas coinciden.`]]),
    Q('n:2', 3, `OSPF and a static route both know 192.168.50.0/24. Which one goes into the routing table by default?|O OSPF e uma rota estática conhecem 192.168.50.0/24. Qual entra na tabela por padrão?|OSPF y una ruta estática conocen 192.168.50.0/24. ¿Cuál entra en la tabla por defecto?`, [
      [`The static route (distance 1 beats OSPF's 110)|A estática (distância 1 vence os 110 do OSPF)|La estática (distancia 1 gana a 110 de OSPF)`, `Lower administrative distance is more trusted.|Distância menor é mais confiável.|Menor distancia es más confiable.`],
      [`The OSPF route|A rota OSPF|La ruta OSPF`, `110 is higher than 1.|110 é maior que 1.|110 es mayor que 1.`],
      [`Both, alternating|As duas, alternando|Ambas, alternando`, `Different sources don't load-share.|Fontes diferentes não dividem carga.|Fuentes distintas no reparten carga.`],
      [`Neither|Nenhuma|Ninguna`, `One will be installed.|Uma será instalada.|Una se instalará.`]]),
    Q('n:3', 2, `You configured a router perfectly, then the power went out. After reboot everything is gone. What was missed?|Você configurou o roteador e caiu a energia. Depois de religar, sumiu tudo. O que faltou?|Configuraste el router y se cortó la luz. Al reiniciar, todo desapareció. ¿Qué faltó?`, [
      [`Saving with copy running-config startup-config|Salvar com copy running-config startup-config|Guardar con copy running-config startup-config`, `The running config lives in RAM.|O running-config fica na RAM.|El running-config vive en la RAM.`],
      [`Turning on OSPF|Ligar o OSPF|Activar OSPF`, `OSPF doesn't save configs.|O OSPF não salva configurações.|OSPF no guarda configuraciones.`],
      [`A longer password|Uma senha maior|Una contraseña más larga`, `Unrelated.|Sem relação.|Sin relación.`],
      [`Using show ip route|Usar show ip route|Usar show ip route`, `Show commands only display.|Comandos show só mostram.|Los comandos show solo muestran.`]]),
    Q('n:3', 2, `Which commands help you check if a network diagram matches the real cabling?|Quais comandos ajudam a conferir se o diagrama bate com o cabeamento real?|¿Qué comandos ayudan a revisar si el diagrama coincide con el cableado real?`, [
      [`show cdp neighbors / show lldp neighbors|show cdp neighbors / show lldp neighbors|show cdp neighbors / show lldp neighbors`, `They list each neighbor's name, model and port.|Listam nome, modelo e porta de cada vizinho.|Listan nombre, modelo y puerto de cada vecino.`],
      [`show clock|show clock|show clock`, `Shows the time.|Mostra a hora.|Muestra la hora.`],
      [`ping 8.8.8.8|ping 8.8.8.8|ping 8.8.8.8`, `Tests reachability, not physical neighbors.|Testa alcance, não vizinhos físicos.|Prueba alcance, no vecinos físicos.`],
      [`erase startup-config|erase startup-config|erase startup-config`, `That deletes the saved config!|Isso apaga a configuração salva!|¡Eso borra la configuración guardada!`]]),
    Q('n:4', 3, `Standard ACL: "access-list 5 deny 10.1.1.0 0.0.0.255" is the only line, applied to an interface. What happens to traffic from 10.2.2.2?|ACL padrão: "access-list 5 deny 10.1.1.0 0.0.0.255" é a única linha, aplicada numa interface. O que acontece com tráfego de 10.2.2.2?|ACL estándar: "access-list 5 deny 10.1.1.0 0.0.0.255" es la única línea, aplicada a una interfaz. ¿Qué pasa con el tráfico de 10.2.2.2?`, [
      [`It is blocked by the implicit "deny any" at the end|É bloqueado pelo "deny any" implícito no fim|Se bloquea por el "deny any" implícito al final`, `Add "permit any" if other traffic should pass.|Adicione "permit any" se o resto deve passar.|Agrega "permit any" si el resto debe pasar.`],
      [`It is allowed because it isn't 10.1.1.x|É permitido porque não é 10.1.1.x|Se permite porque no es 10.1.1.x`, `Every ACL ends with a hidden deny.|Toda ACL termina com um deny escondido.|Toda ACL termina con un deny oculto.`],
      [`The ACL is ignored|A ACL é ignorada|La ACL se ignora`, `It's applied, so it's used.|Ela está aplicada, então é usada.|Está aplicada, así que se usa.`],
      [`It is sent to the ISP|Vai para o provedor|Va al proveedor`, `ACLs filter, they don't route.|ACLs filtram, não roteiam.|Las ACL filtran, no enrutan.`]]),
    Q('n:5', 2, `show ip interface brief shows Gi0/1 "administratively down / down". What is the fix?|show ip interface brief mostra Gi0/1 "administratively down / down". Qual a solução?|show ip interface brief muestra Gi0/1 "administratively down / down". ¿Cuál es la solución?`, [
      [`Enter the interface and type no shutdown|Entrar na interface e digitar no shutdown|Entrar a la interfaz y escribir no shutdown`, `"Administratively down" means someone (or the default) shut it.|"Administratively down" quer dizer que foi desligada (ou veio assim).|"Administratively down" significa que se apagó (o vino así).`],
      [`Replace the cable first|Trocar o cabo primeiro|Cambiar el cable primero`, `A bad cable shows "down/down", not "administratively down".|Cabo ruim mostra "down/down", não "administratively down".|Un cable malo muestra "down/down", no "administratively down".`],
      [`Reload the router|Reiniciar o roteador|Reiniciar el router`, `It will still be shut down.|Continuará desligada.|Seguirá apagada.`],
      [`Change the IP to DHCP|Mudar o IP para DHCP|Cambiar la IP a DHCP`, `The port is off, IP doesn't matter yet.|A porta está desligada, IP ainda não importa.|El puerto está apagado, la IP aún no importa.`]]),
    Q('n:5', 3, `Users in VLAN 20 lost their gateway after a change; VLAN 10 works. The router uses subinterfaces. What do you check first?|Usuários da VLAN 20 perderam o gateway depois de uma mudança; a VLAN 10 funciona. O roteador usa subinterfaces. O que conferir primeiro?|Los usuarios de la VLAN 20 perdieron la puerta de enlace tras un cambio; la VLAN 10 funciona. El router usa subinterfaces. ¿Qué revisas primero?`, [
      [`The trunk's allowed VLAN list and the Gi0/1.20 encapsulation dot1Q 20|A lista de VLANs permitidas no trunk e o encapsulation dot1Q 20 da Gi0/1.20|La lista de VLAN permitidas en la troncal y el encapsulation dot1Q 20 de Gi0/1.20`, `Only one VLAN broke, so look at what is VLAN-specific.|Só uma VLAN quebrou, então veja o que é específico dela.|Solo una VLAN falló, así que mira lo específico de ella.`],
      [`The ISP connection|A conexão com o provedor|La conexión al proveedor`, `VLAN 10 still works, so the ISP is fine.|A VLAN 10 funciona, então o provedor está bem.|La VLAN 10 funciona, así que el proveedor está bien.`],
      [`The router's power supply|A fonte do roteador|La fuente del router`, `The router is up for VLAN 10.|O roteador funciona para a VLAN 10.|El router funciona para la VLAN 10.`],
      [`Every PC's network card|A placa de rede de todos os PCs|La tarjeta de red de todas las PC`, `A whole VLAN failing at once points to the network.|Uma VLAN inteira falhando aponta para a rede.|Una VLAN entera fallando apunta a la red.`]]),
  ];
  window.V9DATA.BANK.push(...B);
})();
