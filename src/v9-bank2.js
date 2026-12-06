/* v9.1 exam-level question bank, part 2: covers every Tech+ (tp) and A+ (c1, c2) domain.
   Original questions. Each option has its own "why". Correct option is listed first and shuffled at runtime. */
(function () {
  const L = window.TQ_L;
  const Q = (dom, lv, q, o) => ({ dom, lv, q: L(q), o: o.map(x => L(x[0])), why: o.map(x => L(x[1])), a: 0, e: L(o[0][1]) });
  const B = [
    // ---------- Tech+ 1: IT concepts & terminology
    Q('tp:1', 1, `Which is an example of OUTPUT?|Qual é um exemplo de SAÍDA?|¿Cuál es un ejemplo de SALIDA?`, [
      [`A printer printing a page|Uma impressora imprimindo uma página|Una impresora imprimiendo una página`, `Output is information the computer gives back to you.|Saída é a informação que o computador devolve a você.|La salida es la información que la computadora te devuelve.`],
      [`Typing on a keyboard|Digitar no teclado|Escribir en el teclado`, `Typing sends data in: that's input.|Digitar manda dados para dentro: é entrada.|Escribir envía datos hacia adentro: es entrada.`],
      [`Saving to an SSD|Salvar num SSD|Guardar en un SSD`, `Saving is storage.|Salvar é armazenamento.|Guardar es almacenamiento.`],
      [`The CPU adding numbers|A CPU somando números|La CPU sumando números`, `Calculating is processing.|Calcular é processamento.|Calcular es procesamiento.`]]),
    Q('tp:1', 2, `A file is 3,000 MB. About how big is it in GB?|Um arquivo tem 3.000 MB. Quanto é, aproximadamente, em GB?|Un archivo pesa 3.000 MB. ¿Cuánto es aproximadamente en GB?`, [
      [`3 GB`, `About 1,000 MB make 1 GB.|Cerca de 1.000 MB formam 1 GB.|Unos 1.000 MB forman 1 GB.`],
      [`30 GB`, `That would be ten times too big.|Seria dez vezes maior.|Sería diez veces más grande.`],
      [`0.3 GB`, `That would be about 300 MB.|Seriam uns 300 MB.|Serían unos 300 MB.`],
      [`3,000 GB|3.000 GB|3.000 GB`, `That is 3 TB.|Isso é 3 TB.|Eso es 3 TB.`]]),
    Q('tp:1', 3, `An internet plan is 200 Mbps. About how many megabytes per second can it download at best?|Um plano de internet é de 200 Mbps. Quantos megabytes por segundo, no máximo, ele baixa?|Un plan de internet es de 200 Mbps. ¿Cuántos megabytes por segundo puede bajar como máximo?`, [
      [`25 MB/s`, `Divide bits by 8: 200 ÷ 8 = 25 megabytes per second.|Divida bits por 8: 200 ÷ 8 = 25 megabytes por segundo.|Divide bits entre 8: 200 ÷ 8 = 25 megabytes por segundo.`],
      [`200 MB/s`, `That confuses bits (b) with bytes (B).|Isso confunde bits (b) com bytes (B).|Eso confunde bits (b) con bytes (B).`],
      [`1,600 MB/s|1.600 MB/s|1.600 MB/s`, `That multiplies by 8 instead of dividing.|Isso multiplica por 8 em vez de dividir.|Eso multiplica por 8 en vez de dividir.`],
      [`2 MB/s`, `Far too small.|Pequeno demais.|Demasiado pequeño.`]]),
    // ---------- Tech+ 2: Infrastructure
    Q('tp:2', 1, `Which device connects a home network to the internet?|Qual aparelho liga a rede de casa à internet?|¿Qué equipo conecta la red de casa a internet?`, [
      [`Router|Roteador|Router`, `A router moves traffic between networks, like your home and the internet.|O roteador passa o tráfego entre redes, como sua casa e a internet.|El router mueve el tráfico entre redes, como tu casa e internet.`],
      [`Monitor|Monitor|Monitor`, `A monitor only shows pictures.|O monitor só mostra imagens.|El monitor solo muestra imágenes.`],
      [`Keyboard|Teclado|Teclado`, `A keyboard is an input device.|O teclado é dispositivo de entrada.|El teclado es un dispositivo de entrada.`],
      [`Speaker|Caixa de som|Parlante`, `A speaker plays sound.|A caixa de som toca áudio.|El parlante reproduce sonido.`]]),
    Q('tp:2', 2, `Which storage is fastest for starting Windows?|Qual armazenamento é mais rápido para iniciar o Windows?|¿Qué almacenamiento es más rápido para arrancar Windows?`, [
      [`NVMe SSD|SSD NVMe|SSD NVMe`, `NVMe SSDs use the PCIe bus and have no moving parts.|SSDs NVMe usam o barramento PCIe e não têm partes móveis.|Los SSD NVMe usan el bus PCIe y no tienen partes móviles.`],
      [`Hard disk drive (HDD)|Disco rígido (HD)|Disco duro (HDD)`, `Spinning disks are much slower.|Discos que giram são bem mais lentos.|Los discos que giran son mucho más lentos.`],
      [`DVD|DVD|DVD`, `Optical discs are very slow.|Discos ópticos são muito lentos.|Los discos ópticos son muy lentos.`],
      [`USB 2.0 flash drive|Pendrive USB 2.0|Memoria USB 2.0`, `USB 2.0 is limited to about 480 Mbps.|O USB 2.0 é limitado a cerca de 480 Mbps.|USB 2.0 se limita a unos 480 Mbps.`]]),
    Q('tp:2', 3, `A small office wants every PC to reach the same shared files and printer. What is the core network device that connects the PCs by cable?|Um escritório quer que todos os PCs acessem os mesmos arquivos e impressora. Qual aparelho central liga os PCs por cabo?|Una oficina quiere que todas las PC lleguen a los mismos archivos e impresora. ¿Qué equipo central conecta las PC por cable?`, [
      [`A switch|Um switch|Un switch`, `A switch connects devices on the same local network.|O switch liga aparelhos na mesma rede local.|El switch conecta equipos en la misma red local.`],
      [`A modem only|Só um modem|Solo un módem`, `A modem connects to the provider, not between many PCs.|O modem liga ao provedor, não vários PCs entre si.|El módem conecta con el proveedor, no entre muchas PC.`],
      [`A projector|Um projetor|Un proyector`, `A projector shows images.|O projetor mostra imagens.|El proyector muestra imágenes.`],
      [`A UPS|Um nobreak|Un UPS`, `A UPS gives battery power.|O nobreak dá energia de bateria.|El UPS da energía de batería.`]]),
    // ---------- Tech+ 3: Applications & software
    Q('tp:3', 1, `Which is SaaS (software as a service)?|Qual é SaaS (software como serviço)?|¿Cuál es SaaS (software como servicio)?`, [
      [`Using Gmail or Outlook in a web browser|Usar Gmail ou Outlook no navegador|Usar Gmail u Outlook en el navegador`, `The provider runs the whole app; you just use it online.|O provedor roda o app inteiro; você só usa online.|El proveedor corre toda la app; tú solo la usas en línea.`],
      [`Renting a virtual server to install your own app|Alugar um servidor virtual para instalar seu app|Alquilar un servidor virtual para instalar tu app`, `That is IaaS.|Isso é IaaS.|Eso es IaaS.`],
      [`Buying a laptop|Comprar um notebook|Comprar una laptop`, `That is hardware.|Isso é hardware.|Eso es hardware.`],
      [`Installing a game from a DVD|Instalar um jogo de um DVD|Instalar un juego desde un DVD`, `That is locally installed software.|É software instalado localmente.|Es software instalado localmente.`]]),
    Q('tp:3', 2, `A free app asks for access to your contacts, microphone and location just to show a flashlight. What should you do?|Um app grátis de lanterna pede acesso a contatos, microfone e localização. O que fazer?|Una app gratis de linterna pide acceso a contactos, micrófono y ubicación. ¿Qué haces?`, [
      [`Deny the permissions or don't install it|Negar as permissões ou não instalar|Negar los permisos o no instalarla`, `A flashlight needs none of those; it may be collecting your data.|Uma lanterna não precisa disso; pode estar coletando seus dados.|Una linterna no necesita nada de eso; puede estar recogiendo tus datos.`],
      [`Allow everything so it works|Permitir tudo para funcionar|Permitir todo para que funcione`, `That gives away private data for no reason.|Isso entrega dados privados sem motivo.|Eso entrega datos privados sin motivo.`],
      [`Restart the phone|Reiniciar o celular|Reiniciar el teléfono`, `Restarting does not change the permissions.|Reiniciar não muda as permissões.|Reiniciar no cambia los permisos.`],
      [`Share the app with friends|Compartilhar com os amigos|Compartirla con amigos`, `That spreads the risk.|Isso espalha o risco.|Eso propaga el riesgo.`]]),
    Q('tp:3', 3, `Which license lets anyone see and change the source code?|Qual licença permite a todos ver e mudar o código-fonte?|¿Qué licencia permite a todos ver y cambiar el código fuente?`, [
      [`Open source|Código aberto|Código abierto`, `Open-source licenses share the code (for example Linux or LibreOffice).|Licenças de código aberto compartilham o código (como Linux ou LibreOffice).|Las licencias de código abierto comparten el código (como Linux o LibreOffice).`],
      [`Proprietary|Proprietária|Propietaria`, `The owner keeps the code closed.|O dono mantém o código fechado.|El dueño mantiene el código cerrado.`],
      [`Single-user license|Licença de um usuário|Licencia de un usuario`, `It limits who may use it, not who sees the code.|Limita quem usa, não quem vê o código.|Limita quién lo usa, no quién ve el código.`],
      [`Trial version|Versão de teste|Versión de prueba`, `A trial only limits time or features.|O teste só limita tempo ou recursos.|La prueba solo limita tiempo o funciones.`]]),
    // ---------- Tech+ 4: Software development
    Q('tp:4', 1, `What does a loop do in a program?|O que uma repetição (loop) faz num programa?|¿Qué hace un bucle en un programa?`, [
      [`Repeats instructions|Repete instruções|Repite instrucciones`, `A loop runs the same steps many times.|O loop executa os mesmos passos várias vezes.|El bucle ejecuta los mismos pasos muchas veces.`],
      [`Stores one value|Guarda um valor|Guarda un valor`, `That's a variable.|Isso é uma variável.|Eso es una variable.`],
      [`Makes a yes/no decision|Toma uma decisão sim/não|Toma una decisión sí/no`, `That's a condition (if).|Isso é uma condição (if).|Eso es una condición (if).`],
      [`Draws the screen|Desenha a tela|Dibuja la pantalla`, `That's the user interface.|Isso é a interface.|Eso es la interfaz.`]]),
    Q('tp:4', 2, `Which data type fits a person's age, like 15?|Qual tipo de dado serve para a idade, como 15?|¿Qué tipo de dato sirve para una edad, como 15?`, [
      [`Integer|Inteiro|Entero`, `Whole numbers are integers.|Números inteiros são do tipo inteiro.|Los números enteros son de tipo entero.`],
      [`Boolean|Booleano|Booleano`, `Booleans hold only true or false.|Booleano só guarda verdadeiro ou falso.|El booleano solo guarda verdadero o falso.`],
      [`String|Texto (string)|Texto (string)`, `A string is text; you couldn't do maths with it directly.|String é texto; não dá para fazer conta direto.|Un string es texto; no puedes hacer cuentas directo.`],
      [`Float with letters|Decimal com letras|Decimal con letras`, `Floats hold decimals, never letters.|Decimais guardam frações, nunca letras.|Los decimales guardan fracciones, nunca letras.`]]),
    Q('tp:4', 3, `Which language is compiled into a program before it runs, rather than read line by line?|Qual linguagem é compilada antes de rodar, em vez de lida linha a linha?|¿Qué lenguaje se compila antes de ejecutarse, en vez de leerse línea por línea?`, [
      [`C++|C++|C++`, `C++ is compiled into machine code first.|C++ é compilado em código de máquina antes.|C++ se compila a código de máquina primero.`],
      [`Python|Python|Python`, `Python is usually interpreted.|O Python geralmente é interpretado.|Python normalmente es interpretado.`],
      [`Bash scripts|Scripts Bash|Scripts Bash`, `Shell scripts are interpreted.|Scripts de shell são interpretados.|Los scripts de shell son interpretados.`],
      [`HTML|HTML|HTML`, `HTML is a markup language, not compiled.|HTML é linguagem de marcação, não compilada.|HTML es un lenguaje de marcado, no compilado.`]]),
    // ---------- Tech+ 5: Data & databases
    Q('tp:5', 1, `In a database table, what is one row?|Numa tabela de banco de dados, o que é uma linha?|En una tabla de base de datos, ¿qué es una fila?`, [
      [`One record, like one customer|Um registro, como um cliente|Un registro, como un cliente`, `Each row holds all the fields about one item.|Cada linha guarda todos os campos de um item.|Cada fila guarda todos los campos de un elemento.`],
      [`One field for every customer|Um campo para todos os clientes|Un campo para todos los clientes`, `That's a column.|Isso é uma coluna.|Eso es una columna.`],
      [`The whole database|O banco inteiro|La base completa`, `A database holds many tables.|O banco guarda várias tabelas.|La base guarda muchas tablas.`],
      [`A backup|Um backup|Un respaldo`, `Not related.|Não tem relação.|No tiene relación.`]]),
    Q('tp:5', 2, `Which SQL keyword filters rows?|Qual palavra do SQL filtra linhas?|¿Qué palabra de SQL filtra filas?`, [
      [`WHERE`, `WHERE keeps only rows that match a condition.|WHERE mantém só as linhas que atendem à condição.|WHERE deja solo las filas que cumplen la condición.`],
      [`ORDER BY`, `ORDER BY sorts; it doesn't filter.|ORDER BY ordena; não filtra.|ORDER BY ordena; no filtra.`],
      [`SELECT`, `SELECT picks columns.|SELECT escolhe colunas.|SELECT elige columnas.`],
      [`FROM`, `FROM names the table.|FROM indica a tabela.|FROM indica la tabla.`]]),
    Q('tp:5', 3, `What does a primary key do?|O que faz uma chave primária?|¿Qué hace una clave primaria?`, [
      [`Uniquely identifies each row|Identifica cada linha de forma única|Identifica cada fila de forma única`, `No two rows can share the same primary key.|Duas linhas não podem ter a mesma chave primária.|Dos filas no pueden tener la misma clave primaria.`],
      [`Encrypts the table|Criptografa a tabela|Cifra la tabla`, `Keys in databases are not passwords.|Chaves de banco não são senhas.|Las claves de la base no son contraseñas.`],
      [`Sorts the table alphabetically|Ordena a tabela alfabeticamente|Ordena la tabla alfabéticamente`, `Sorting is done with ORDER BY.|Ordenar é com ORDER BY.|Ordenar se hace con ORDER BY.`],
      [`Deletes duplicates automatically|Apaga duplicados automaticamente|Borra duplicados automáticamente`, `It prevents duplicate keys; it doesn't clean data.|Impede chaves duplicadas; não limpa dados.|Impide claves duplicadas; no limpia datos.`]]),
    // ---------- Tech+ 6: Security
    Q('tp:6', 1, `Which password is strongest?|Qual senha é mais forte?|¿Qué contraseña es más fuerte?`, [
      [`purple-river-tiger-42-cloud|roxo-rio-tigre-42-nuvem|morado-rio-tigre-42-nube`, `Long passphrases are hard to guess and easy to remember.|Frases longas são difíceis de adivinhar e fáceis de lembrar.|Las frases largas son difíciles de adivinar y fáciles de recordar.`],
      [`123456`, `It's the most common password in the world.|É a senha mais comum do mundo.|Es la contraseña más común del mundo.`],
      [`Your pet's name|O nome do seu bicho|El nombre de tu mascota`, `People can find it on social media.|Dá para achar nas redes sociais.|Se encuentra en redes sociales.`],
      [`Password1|Senha1|Clave1`, `Simple patterns are guessed in seconds.|Padrões simples são adivinhados em segundos.|Los patrones simples se adivinan en segundos.`]]),
    Q('tp:6', 2, `What makes MFA stronger than a password alone?|O que torna o MFA mais forte que só senha?|¿Qué hace al MFA más fuerte que solo contraseña?`, [
      [`It needs two different kinds of proof|Exige dois tipos diferentes de prova|Exige dos tipos distintos de prueba`, `Something you know + something you have or are.|Algo que você sabe + algo que tem ou é.|Algo que sabes + algo que tienes o eres.`],
      [`It uses a longer password|Usa uma senha mais longa|Usa una contraseña más larga`, `Length alone is still one factor.|Só o tamanho continua sendo um fator.|La longitud sola sigue siendo un factor.`],
      [`It changes your password daily|Troca a senha todo dia|Cambia la contraseña cada día`, `That's not what MFA means.|Isso não é MFA.|Eso no es MFA.`],
      [`It hides the login page|Esconde a página de login|Oculta la página de inicio`, `Hiding doesn't add a factor.|Esconder não adiciona fator.|Ocultar no agrega un factor.`]]),
    Q('tp:6', 3, `What does encryption protect?|O que a criptografia protege?|¿Qué protege el cifrado?`, [
      [`Confidentiality: only the right people can read the data|Confidencialidade: só as pessoas certas leem os dados|Confidencialidad: solo las personas correctas leen los datos`, `Encrypted data is unreadable without the key.|Dado criptografado não se lê sem a chave.|Los datos cifrados no se leen sin la clave.`],
      [`Speed of the network|Velocidade da rede|Velocidad de la red`, `Encryption doesn't speed things up.|Criptografia não acelera nada.|El cifrado no acelera nada.`],
      [`Battery life|Duração da bateria|Duración de la batería`, `Not related.|Não tem relação.|No tiene relación.`],
      [`Screen brightness|Brilho da tela|Brillo de pantalla`, `Not related.|Não tem relação.|No tiene relación.`]]),
    // ---------- A+ Core 1, domain 1: Mobile devices
    Q('c1:1', 1, `A phone won't connect to earbuds that used to work. What should you try first?|O celular não conecta mais nos fones que funcionavam. O que tentar primeiro?|El teléfono ya no conecta con los audífonos que funcionaban. ¿Qué pruebas primero?`, [
      [`Turn Bluetooth off and on, then forget and pair the earbuds again|Desligar e ligar o Bluetooth, depois esquecer e parear de novo|Apagar y encender Bluetooth, luego olvidar y emparejar de nuevo`, `Re-pairing fixes most Bluetooth problems.|Parear de novo resolve a maioria dos problemas de Bluetooth.|Volver a emparejar arregla la mayoría de problemas de Bluetooth.`],
      [`Factory-reset the phone|Restaurar o celular de fábrica|Restablecer el teléfono de fábrica`, `Far too drastic for a first step.|Drástico demais como primeiro passo.|Demasiado drástico como primer paso.`],
      [`Replace the battery|Trocar a bateria|Cambiar la batería`, `The battery is unrelated to pairing.|A bateria não tem relação com parear.|La batería no tiene relación con emparejar.`],
      [`Turn on airplane mode forever|Ligar o modo avião para sempre|Activar el modo avión para siempre`, `That turns radios off.|Isso desliga os rádios.|Eso apaga los radios.`]]),
    Q('c1:1', 2, `A company wants to wipe a lost work phone remotely. What does it need?|A empresa quer apagar à distância um celular de trabalho perdido. Do que precisa?|La empresa quiere borrar a distancia un teléfono de trabajo perdido. ¿Qué necesita?`, [
      [`The phone enrolled in MDM (like Intune)|O celular cadastrado num MDM (como o Intune)|El teléfono inscrito en un MDM (como Intune)`, `MDM can lock and wipe enrolled devices.|O MDM bloqueia e apaga aparelhos cadastrados.|El MDM bloquea y borra equipos inscritos.`],
      [`The phone's charger|O carregador do celular|El cargador del teléfono`, `You can't wipe with a charger.|Carregador não apaga nada.|Un cargador no borra nada.`],
      [`A new SIM card|Um chip novo|Una SIM nueva`, `A SIM doesn't control the data.|O chip não controla os dados.|La SIM no controla los datos.`],
      [`Nothing, it's impossible|Nada, é impossível|Nada, es imposible`, `It's possible with MDM or Find My.|É possível com MDM ou Encontrar meu dispositivo.|Es posible con MDM o Encontrar mi dispositivo.`]]),
    Q('c1:1', 3, `A laptop screen is very dim but you can see a faint image with a flashlight. Likely cause?|A tela do notebook está muito escura, mas com uma lanterna dá para ver a imagem fraca. Causa provável?|La pantalla de la laptop está muy oscura, pero con una linterna se ve una imagen tenue. ¿Causa probable?`, [
      [`The backlight has failed|A luz de fundo queimou|La retroiluminación falló`, `The LCD still makes the image but nothing lights it.|O LCD ainda forma a imagem, mas nada a ilumina.|El LCD aún forma la imagen pero nada la ilumina.`],
      [`The keyboard is broken|O teclado quebrou|El teclado se rompió`, `Not related to the picture.|Não tem relação com a imagem.|No tiene relación con la imagen.`],
      [`The Wi-Fi card is bad|A placa de Wi-Fi está ruim|La tarjeta Wi-Fi está mala`, `Wi-Fi has no effect on brightness.|Wi-Fi não afeta o brilho.|El Wi-Fi no afecta el brillo.`],
      [`The hard drive is full|O disco está cheio|El disco está lleno`, `A full disk doesn't dim the screen.|Disco cheio não escurece a tela.|Un disco lleno no oscurece la pantalla.`]]),
    // ---------- A+ Core 1, domain 3: Hardware
    Q('c1:3', 1, `Which part keeps settings like date and time when the PC is off?|Qual peça guarda data e hora com o PC desligado?|¿Qué pieza guarda fecha y hora con la PC apagada?`, [
      [`The CMOS battery|A bateria do CMOS|La batería CMOS`, `A small coin battery powers the clock.|Uma bateria tipo moeda alimenta o relógio.|Una pequeña batería tipo moneda alimenta el reloj.`],
      [`RAM|RAM|RAM`, `RAM forgets everything when power is off.|A RAM esquece tudo sem energia.|La RAM olvida todo sin energía.`],
      [`The GPU|A placa de vídeo|La GPU`, `The GPU makes images.|A GPU gera imagens.|La GPU genera imágenes.`],
      [`The power supply|A fonte|La fuente`, `It doesn't keep settings when unplugged.|Ela não guarda configurações desligada.|No guarda ajustes desenchufada.`]]),
    Q('c1:3', 2, `Which connector powers a modern graphics card from the power supply?|Qual conector alimenta uma placa de vídeo moderna a partir da fonte?|¿Qué conector alimenta una tarjeta gráfica moderna desde la fuente?`, [
      [`PCIe power (6/8-pin or 12V-2x6)|Energia PCIe (6/8 pinos ou 12V-2x6)|Energía PCIe (6/8 pines o 12V-2x6)`, `Graphics cards need extra PCIe power cables.|Placas de vídeo precisam de cabos PCIe extras.|Las tarjetas gráficas necesitan cables PCIe extra.`],
      [`SATA data|SATA de dados|SATA de datos`, `SATA data carries data, not power.|SATA de dados leva dados, não energia.|SATA de datos lleva datos, no energía.`],
      [`USB-A|USB-A|USB-A`, `USB-A is an external port.|USB-A é porta externa.|USB-A es un puerto externo.`],
      [`HDMI|HDMI|HDMI`, `HDMI carries video out of the card.|HDMI leva o vídeo para fora da placa.|HDMI lleva el video fuera de la tarjeta.`]]),
    Q('c1:3', 2, `What does ECC memory do?|O que a memória ECC faz?|¿Qué hace la memoria ECC?`, [
      [`Detects and fixes small memory errors|Detecta e corrige pequenos erros de memória|Detecta y corrige pequeños errores de memoria`, `That's why servers use it.|Por isso servidores usam.|Por eso la usan los servidores.`],
      [`Makes games run faster|Deixa jogos mais rápidos|Hace que los juegos vayan más rápido`, `ECC is about reliability, not speed.|ECC é confiabilidade, não velocidade.|ECC es confiabilidad, no velocidad.`],
      [`Stores files when the PC is off|Guarda arquivos com o PC desligado|Guarda archivos con la PC apagada`, `RAM is volatile, ECC or not.|A RAM é volátil, com ou sem ECC.|La RAM es volátil, con o sin ECC.`],
      [`Cools the CPU|Esfria a CPU|Enfría la CPU`, `Coolers do that.|Isso é com o cooler.|Eso lo hace el disipador.`]]),
    Q('c1:3', 3, `A user needs to upgrade a desktop's RAM. What must you check first?|Um usuário quer aumentar a RAM do desktop. O que conferir primeiro?|Un usuario quiere ampliar la RAM del escritorio. ¿Qué revisas primero?`, [
      [`The memory type and slots the motherboard supports (for example DDR4 vs DDR5)|O tipo de memória e os slots que a placa-mãe aceita (por exemplo DDR4 ou DDR5)|El tipo de memoria y las ranuras que acepta la placa (por ejemplo DDR4 o DDR5)`, `DDR generations don't fit each other's slots.|Gerações DDR não encaixam no slot uma da outra.|Las generaciones DDR no encajan en las ranuras de otras.`],
      [`The monitor size|O tamanho do monitor|El tamaño del monitor`, `Not related to RAM.|Não tem relação com RAM.|No tiene relación con la RAM.`],
      [`The mouse brand|A marca do mouse|La marca del mouse`, `Not related.|Não tem relação.|No tiene relación.`],
      [`The Wi-Fi password|A senha do Wi-Fi|La contraseña Wi-Fi`, `Not related.|Não tem relação.|No tiene relación.`]]),
    // ---------- A+ Core 1, domain 4: Virtualization & cloud
    Q('c1:4', 1, `What is a virtual machine?|O que é uma máquina virtual?|¿Qué es una máquina virtual?`, [
      [`A computer made in software that runs inside a real computer|Um computador feito em software que roda dentro de um real|Una computadora hecha en software que corre dentro de una real`, `A hypervisor shares the real hardware among VMs.|Um hipervisor divide o hardware real entre as VMs.|Un hipervisor reparte el hardware real entre las VM.`],
      [`A very fast laptop|Um notebook muito rápido|Una laptop muy rápida`, `That's still physical.|Continua físico.|Sigue siendo físico.`],
      [`A video game console|Um videogame|Una consola de videojuegos`, `Not a VM.|Não é VM.|No es una VM.`],
      [`A broken computer|Um computador quebrado|Una computadora rota`, `Not what "virtual" means.|Não é isso que "virtual" significa.|No es lo que significa "virtual".`]]),
    Q('c1:4', 2, `Which cloud model gives you a ready app and the provider manages everything else?|Qual modelo de nuvem dá um app pronto e o provedor cuida de todo o resto?|¿Qué modelo de nube te da una app lista y el proveedor maneja todo lo demás?`, [
      [`SaaS|SaaS|SaaS`, `Software as a service: just sign in and use it.|Software como serviço: é só entrar e usar.|Software como servicio: solo entra y úsalo.`],
      [`IaaS|IaaS|IaaS`, `With IaaS you manage the OS and apps yourself.|No IaaS você cuida do sistema e apps.|En IaaS gestionas el sistema y las apps.`],
      [`PaaS|PaaS|PaaS`, `PaaS gives a platform for you to build your own app.|PaaS dá uma plataforma para criar seu app.|PaaS da una plataforma para crear tu app.`],
      [`On-premises|Local (on-premises)|Local (on-premises)`, `That's your own hardware, not cloud.|É seu hardware, não nuvem.|Es tu hardware, no nube.`]]),
    Q('c1:4', 3, `Which cloud trait lets a website add servers automatically when traffic spikes?|Qual característica da nuvem deixa um site adicionar servidores sozinho num pico de acesso?|¿Qué característica de la nube permite a un sitio sumar servidores solo en un pico de tráfico?`, [
      [`Rapid elasticity|Elasticidade rápida|Elasticidad rápida`, `Resources grow and shrink with demand.|Recursos crescem e diminuem com a demanda.|Los recursos crecen y bajan con la demanda.`],
      [`Shared folders|Pastas compartilhadas|Carpetas compartidas`, `Not a scaling feature.|Não é recurso de escala.|No es una función de escala.`],
      [`Single tenancy only|Só um inquilino|Solo un inquilino`, `Tenancy is about sharing, not growing.|Inquilinato é sobre compartilhar, não crescer.|La tenencia es sobre compartir, no crecer.`],
      [`Offline mode|Modo offline|Modo sin conexión`, `Not related.|Não tem relação.|No tiene relación.`]]),
    // ---------- A+ Core 1, domain 5: Hardware & network troubleshooting
    Q('c1:5', 1, `What is the first step of the troubleshooting method?|Qual é o primeiro passo do método de diagnóstico?|¿Cuál es el primer paso del método de diagnóstico?`, [
      [`Identify the problem|Identificar o problema|Identificar el problema`, `Ask questions, gather information and back up data before changing anything.|Pergunte, colete informações e faça backup antes de mudar algo.|Pregunta, reúne información y respalda antes de cambiar nada.`],
      [`Replace the motherboard|Trocar a placa-mãe|Cambiar la placa base`, `Never start by replacing parts.|Nunca comece trocando peças.|Nunca empieces cambiando piezas.`],
      [`Document the findings|Documentar o resultado|Documentar los hallazgos`, `That is the last step.|Esse é o último passo.|Ese es el último paso.`],
      [`Establish a plan of action|Montar um plano de ação|Establecer un plan de acción`, `That comes after testing a theory.|Isso vem depois de testar uma teoria.|Eso viene después de probar una teoría.`]]),
    Q('c1:5', 2, `Users report slow network in the afternoons only. Best tool to see which device is using the bandwidth?|Usuários reclamam de rede lenta só à tarde. Melhor ferramenta para ver qual aparelho usa a banda?|Los usuarios reportan red lenta solo en las tardes. ¿Mejor herramienta para ver qué equipo usa el ancho de banda?`, [
      [`The router or switch traffic monitor|O monitor de tráfego do roteador ou switch|El monitor de tráfico del router o switch`, `It shows usage per device over time.|Mostra o uso por aparelho ao longo do tempo.|Muestra el uso por equipo a lo largo del tiempo.`],
      [`A cable crimper|Um alicate de crimpar|Una crimpadora`, `That builds cables.|Isso monta cabos.|Eso arma cables.`],
      [`A multimeter on the outlet|Um multímetro na tomada|Un multímetro en el enchufe`, `Power is not the issue here.|Energia não é o problema aqui.|La energía no es el problema aquí.`],
      [`Disk Management|Gerenciamento de Disco|Administración de discos`, `It manages drives, not network.|Gerencia discos, não rede.|Gestiona discos, no red.`]]),
    Q('c1:5', 3, `A new cable run to a desk gives no link light. The cable tester shows pins 1 and 2 swapped with 3 and 6 at one end. What happened?|Um cabo novo até uma mesa não dá luz de link. O testador mostra pinos 1 e 2 trocados com 3 e 6 numa ponta. O que houve?|Un cable nuevo a un escritorio no da luz de enlace. El probador muestra los pines 1 y 2 cambiados con 3 y 6 en un extremo. ¿Qué pasó?`, [
      [`The ends were crimped with different standards (T568A vs T568B)|As pontas foram crimpadas com padrões diferentes (T568A e T568B)|Los extremos se crimparon con estándares distintos (T568A y T568B)`, `Re-crimp so both ends use the same standard.|Refaça para as duas pontas usarem o mesmo padrão.|Vuelve a crimpar para que ambos extremos usen el mismo estándar.`],
      [`The switch has no Wi-Fi|O switch não tem Wi-Fi|El switch no tiene Wi-Fi`, `Wi-Fi is unrelated to a cable link.|Wi-Fi não tem relação com link de cabo.|El Wi-Fi no tiene relación con el enlace del cable.`],
      [`DNS is down|O DNS caiu|El DNS cayó`, `DNS can't stop a link light.|DNS não apaga a luz de link.|El DNS no apaga la luz de enlace.`],
      [`The PC needs more RAM|O PC precisa de mais RAM|La PC necesita más RAM`, `Not related.|Não tem relação.|No tiene relación.`]]),
    // ---------- A+ Core 2, domain 1: Operating systems (more)
    Q('c2:1', 2, `Which Windows file system supports permissions and BitLocker on the system drive?|Qual sistema de arquivos do Windows suporta permissões e BitLocker no disco do sistema?|¿Qué sistema de archivos de Windows admite permisos y BitLocker en el disco del sistema?`, [
      [`NTFS|NTFS|NTFS`, `NTFS supports permissions, encryption and large files.|NTFS suporta permissões, criptografia e arquivos grandes.|NTFS admite permisos, cifrado y archivos grandes.`],
      [`FAT32|FAT32|FAT32`, `No permissions and a 4 GB file limit.|Sem permissões e limite de 4 GB por arquivo.|Sin permisos y con límite de 4 GB por archivo.`],
      [`exFAT|exFAT|exFAT`, `Good for USB sticks, but no NTFS permissions.|Bom para pendrive, mas sem permissões do NTFS.|Bueno para USB, pero sin permisos NTFS.`],
      [`ext4|ext4|ext4`, `ext4 is a Linux file system.|ext4 é do Linux.|ext4 es de Linux.`]]),
    Q('c2:1', 3, `Which Linux command changes who owns a file?|Qual comando do Linux muda o dono de um arquivo?|¿Qué comando de Linux cambia el dueño de un archivo?`, [
      [`chown|chown|chown`, `chown = change owner.|chown = mudar dono.|chown = cambiar dueño.`],
      [`chmod|chmod|chmod`, `chmod changes permissions, not the owner.|chmod muda permissões, não o dono.|chmod cambia permisos, no el dueño.`],
      [`grep|grep|grep`, `grep searches text.|grep procura texto.|grep busca texto.`],
      [`ls|ls|ls`, `ls lists files.|ls lista arquivos.|ls lista archivos.`]]),
    // ---------- A+ Core 2, domain 3: Software troubleshooting
    Q('c2:3', 1, `An app crashes right after a Windows update. What can you try first?|Um app trava logo após uma atualização do Windows. O que tentar primeiro?|Una app se cierra justo tras una actualización de Windows. ¿Qué pruebas primero?`, [
      [`Update or repair the app, then check if the update can be rolled back|Atualizar ou reparar o app e ver se dá para desfazer a atualização|Actualizar o reparar la app y ver si se puede revertir la actualización`, `Start with the least drastic fix.|Comece pela solução menos drástica.|Empieza por el arreglo menos drástico.`],
      [`Reinstall Windows|Reinstalar o Windows|Reinstalar Windows`, `Far too drastic for a first step.|Drástico demais como primeiro passo.|Demasiado drástico como primer paso.`],
      [`Buy a new PC|Comprar outro PC|Comprar otra PC`, `The hardware is fine.|O hardware está bom.|El hardware está bien.`],
      [`Disable the antivirus forever|Desligar o antivírus para sempre|Desactivar el antivirus para siempre`, `That adds a big risk.|Isso cria um risco grande.|Eso agrega un gran riesgo.`]]),
    Q('c2:3', 2, `A browser opens, but every page shows a certificate warning, even big trusted sites. What should you check first?|O navegador abre, mas todo site mostra aviso de certificado, até sites grandes. O que conferir primeiro?|El navegador abre, pero cada página muestra aviso de certificado, incluso sitios grandes. ¿Qué revisas primero?`, [
      [`The PC's date and time|A data e hora do PC|La fecha y hora de la PC`, `A wrong clock makes valid certificates look expired.|Relógio errado faz certificados válidos parecerem vencidos.|Un reloj incorrecto hace que certificados válidos parezcan vencidos.`],
      [`The monitor cable|O cabo do monitor|El cable del monitor`, `Not related.|Não tem relação.|No tiene relación.`],
      [`The printer driver|O driver da impressora|El controlador de la impresora`, `Not related.|Não tem relação.|No tiene relación.`],
      [`The keyboard layout|O layout do teclado|La distribución del teclado`, `Not related.|Não tem relação.|No tiene relación.`]]),
    Q('c2:3', 3, `After a bad driver install, Windows won't start normally. Which option helps you get in to undo it?|Depois de instalar um driver ruim, o Windows não inicia. Qual opção ajuda a entrar para desfazer?|Tras instalar un controlador malo, Windows no arranca. ¿Qué opción ayuda a entrar para deshacerlo?`, [
      [`Safe Mode from the Windows Recovery Environment|Modo de Segurança pelo Ambiente de Recuperação do Windows|Modo seguro desde el Entorno de Recuperación de Windows`, `Safe Mode loads only basic drivers so you can roll back.|O Modo de Segurança carrega só drivers básicos para você desfazer.|El modo seguro carga solo controladores básicos para revertir.`],
      [`Unplug the keyboard|Tirar o teclado|Desconectar el teclado`, `Not related.|Não tem relação.|No tiene relación.`],
      [`Change the wallpaper|Trocar o papel de parede|Cambiar el fondo`, `You can't even reach the desktop.|Você nem chega à área de trabalho.|Ni siquiera llegas al escritorio.`],
      [`Format the drive right away|Formatar o disco na hora|Formatear el disco de inmediato`, `That destroys data; try recovery first.|Isso apaga os dados; tente recuperar antes.|Eso borra datos; intenta recuperar primero.`]]),
    // ---------- more A+ Core 2 domain 2 and 4
    Q('c2:2', 1, `Someone you don't know calls saying they're from IT and asks for your password. This is…|Alguém que você não conhece liga dizendo ser da TI e pede sua senha. Isso é…|Alguien que no conoces llama diciendo ser de TI y pide tu contraseña. Esto es…`, [
      [`Social engineering (vishing)|Engenharia social (vishing)|Ingeniería social (vishing)`, `Real IT never asks for your password.|A TI de verdade nunca pede sua senha.|El TI real nunca pide tu contraseña.`],
      [`A normal procedure|Um procedimento normal|Un procedimiento normal`, `Passwords are never shared.|Senhas nunca são compartilhadas.|Las contraseñas nunca se comparten.`],
      [`A hardware failure|Uma falha de hardware|Una falla de hardware`, `It's a person tricking you.|É uma pessoa te enganando.|Es una persona engañándote.`],
      [`A software update|Uma atualização|Una actualización`, `Updates don't call you.|Atualizações não ligam para você.|Las actualizaciones no te llaman.`]]),
    Q('c2:4', 3, `You're asked to dispose of old hard drives with customer data. Best practice?|Pedem para descartar HDs antigos com dados de clientes. Melhor prática?|Te piden desechar discos viejos con datos de clientes. ¿Mejor práctica?`, [
      [`Securely wipe or physically destroy them and keep a certificate of destruction|Apagar com segurança ou destruir fisicamente e guardar o certificado de destruição|Borrar de forma segura o destruir físicamente y guardar el certificado de destrucción`, `Data must be unrecoverable, with proof.|Os dados não podem ser recuperados, e há prova.|Los datos no deben poder recuperarse, y queda prueba.`],
      [`Delete the files and donate them|Apagar os arquivos e doar|Borrar los archivos y donarlos`, `Deleted files can be recovered.|Arquivos apagados podem ser recuperados.|Los archivos borrados se pueden recuperar.`],
      [`Do a quick format and sell them|Formatar rápido e vender|Formatear rápido y venderlos`, `A quick format leaves the data there.|Formatação rápida deixa os dados lá.|El formato rápido deja los datos ahí.`],
      [`Throw them in the trash|Jogar no lixo|Tirarlos a la basura`, `Anyone could recover the data.|Qualquer um poderia recuperar.|Cualquiera podría recuperarlos.`]]),
  ];
  window.V9DATA.BANK.push(...B);
})();
