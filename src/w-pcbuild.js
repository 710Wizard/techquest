/* TechQuest widget: Build a PC (assembly simulator with boot animation) */
(function () {
  const L = {
    inst: ["Follow the steps: pick the right part from the parts box, then click the glowing spot where it goes. When everything is connected, press the power button!", "Siga os passos: escolha a peça certa na caixa de peças e clique no lugar que está brilhando. Quando tudo estiver ligado, aperte o botão de ligar!", "Sigue los pasos: elige la pieza correcta de la caja de piezas y haz clic en el lugar que brilla. ¡Cuando todo esté conectado, presiona el botón de encendido!"],
    step: ["Step", "Passo", "Paso"], of: ["of", "de", "de"],
    box: ["📦 Parts box", "📦 Caixa de peças", "📦 Caja de piezas"],
    pickFirst: ["Pick a part from the parts box first.", "Escolha uma peça na caixa primeiro.", "Primero elige una pieza de la caja."],
    noPart: ["No part needed for this step: just click the glowing spot.", "Este passo não precisa de peça: só clique no lugar que brilha.", "Este paso no necesita pieza: solo haz clic en el lugar que brilla."],
    notHere: ["Not there! Look for the glowing yellow spot.", "Aí não! Procure o lugar amarelo brilhando.", "¡Ahí no! Busca el lugar amarillo que brilla."],
    rotate: ["↻ Rotate CPU", "↻ Girar CPU", "↻ Girar CPU"],
    angle: ["CPU angle", "Ângulo da CPU", "Ángulo de la CPU"],
    misaligned: ["The pins don't line up! Rotate the CPU until the gold triangle ▲ is in the top-left corner, like the socket.", "Os pinos não se encaixam! Gire a CPU até o triângulo dourado ▲ ficar no canto de cima à esquerda, igual ao soquete.", "¡Los pines no coinciden! Gira la CPU hasta que el triángulo dorado ▲ quede arriba a la izquierda, como el zócalo."],
    pasteQ: ["How much thermal paste?", "Quanta pasta térmica?", "¿Cuánta pasta térmica?"],
    paste: [["A tiny speck", "Um pinguinho minúsculo", "Una motita diminuta"], ["A pea-sized drop", "Uma gota do tamanho de uma ervilha", "Una gota del tamaño de un guisante"], ["The whole tube!", "O tubo inteiro!", "¡El tubo entero!"]],
    pasteBad: [["Too little: the CPU won't get enough contact with the cooler and may overheat.", "Pouco demais: a CPU não encosta direito no cooler e pode esquentar demais.", "Muy poco: la CPU no hará buen contacto con el disipador y puede sobrecalentarse."], null, ["Way too much! It will squish out and make a mess. A small drop spreads by itself.", "Demais! Vai vazar e fazer sujeira. Uma gota pequena se espalha sozinha.", "¡Demasiado! Se saldrá y ensuciará todo. Una gota pequeña se extiende sola."]],
    ramWrong: ["Check the motherboard manual! With 2 RAM sticks, use slots A2 and B2 (the 2nd and 4th) for dual-channel speed.", "Confira o manual da placa-mãe! Com 2 pentes de RAM, use os slots A2 e B2 (o 2º e o 4º) para ter dual-channel.", "¡Revisa el manual de la placa! Con 2 módulos de RAM, usa las ranuras A2 y B2 (la 2ª y la 4ª) para tener doble canal."],
    ramOne: ["One stick in! Now the second one.", "Um pente encaixado! Agora o segundo.", "¡Un módulo puesto! Ahora el segundo."],
    wrongPart: ["That's the {p}. Right now we need something else. Read the step again!", "Isso é: {p}. Agora precisamos de outra peça. Leia o passo de novo!", "Eso es: {p}. Ahora necesitamos otra pieza. ¡Lee el paso otra vez!"],
    power: ["⏻ Power", "⏻ Ligar", "⏻ Encender"],
    early: ["🔧 Troubleshooting: ", "🔧 Diagnóstico: ", "🔧 Diagnóstico: "],
    built: ["🎉 It works! You built a computer from scratch.", "🎉 Funcionou! Você montou um computador do zero.", "🎉 ¡Funciona! Armaste una computadora desde cero."],
    parts: {
      cpu: ["@cpu CPU (processor)", "@cpu CPU (processador)", "@cpu CPU (procesador)"],
      paste: ["@paste Thermal paste", "@paste Pasta térmica", "@paste Pasta térmica"],
      cooler: ["@fan CPU cooler", "@fan Cooler da CPU", "@fan Disipador de CPU"],
      ram: ["@ram 2× RAM sticks (16 GB each)", "@ram 2 pentes de RAM (16 GB cada)", "@ram 2 módulos de RAM (16 GB c/u)"],
      ssd: ["@nvme M.2 NVMe SSD", "@nvme SSD M.2 NVMe", "@nvme SSD M.2 NVMe"],
      psu: ["@psu Power supply (PSU)", "@psu Fonte (PSU)", "@psu Fuente de poder (PSU)"],
      gpu: ["@gpu Graphics card (GPU)", "@gpu Placa de vídeo (GPU)", "@gpu Tarjeta gráfica (GPU)"],
      c24: ["🔌 24-pin motherboard cable", "🔌 Cabo de 24 pinos da placa-mãe", "🔌 Cable de 24 pines de la placa"],
      c8: ["🔌 8-pin CPU power cable", "🔌 Cabo de 8 pinos da CPU", "🔌 Cable de 8 pines de la CPU"],
      cg: ["🔌 PCIe GPU power cable", "🔌 Cabo PCIe da placa de vídeo", "🔌 Cable PCIe de la GPU"],
      fp: ["🔘 Front-panel cables (power button)", "🔘 Cabos do painel frontal (botão ligar)", "🔘 Cables del panel frontal (botón)"],
      per: ["🖥️ Monitor, keyboard & mouse", "🖥️ Monitor, teclado e mouse", "🖥️ Monitor, teclado y mouse"],
    },
    steps: [
      [["Safety first! Touch the metal case to discharge static electricity (or wear an anti-static wrist strap).", "Segurança primeiro! Toque no metal do gabinete para descarregar a eletricidade estática (ou use uma pulseira antiestática).", "¡Seguridad primero! Toca el metal del gabinete para descargar la electricidad estática (o usa una pulsera antiestática)."], ["Static shocks can damage tiny chips, even if you can't feel them.", "Choques de estática podem estragar chips minúsculos, mesmo que você não sinta.", "Las descargas de estática pueden dañar chips diminutos, aunque no las sientas."]],
      [["Put the CPU into the socket on the motherboard.", "Coloque a CPU no soquete da placa-mãe.", "Coloca la CPU en el zócalo de la placa base."], ["Never force a CPU! It only fits one way. Line up the triangle and it drops right in.", "Nunca force a CPU! Ela só encaixa de um jeito. Alinhe o triângulo e ela cai certinho.", "¡Nunca fuerces la CPU! Solo entra de una forma. Alinea el triángulo y entra sola."]],
      [["Add thermal paste on top of the CPU.", "Coloque pasta térmica em cima da CPU.", "Pon pasta térmica sobre la CPU."], ["Paste fills microscopic gaps so heat moves from the CPU to the cooler.", "A pasta preenche espaços microscópicos para o calor passar da CPU para o cooler.", "La pasta llena huecos microscópicos para que el calor pase de la CPU al disipador."]],
      [["Mount the CPU cooler on top of the CPU.", "Instale o cooler em cima da CPU.", "Monta el disipador sobre la CPU."], ["Without a cooler, a CPU would overheat in seconds.", "Sem cooler, a CPU superaqueceria em segundos.", "Sin disipador, la CPU se sobrecalentaría en segundos."]],
      [["Install the 2 RAM sticks in the correct slots. (Tip: the manual says A2 and B2.)", "Instale os 2 pentes de RAM nos slots certos. (Dica: o manual diz A2 e B2.)", "Instala los 2 módulos de RAM en las ranuras correctas. (Pista: el manual dice A2 y B2.)"], ["Press until the clips click. Using matching slots gives dual-channel: double the memory lanes!", "Aperte até as travas fazerem clique. Usar os slots certos ativa o dual-channel: o dobro de pistas de memória!", "Presiona hasta que los seguros hagan clic. Usar las ranuras correctas activa el doble canal: ¡el doble de carriles de memoria!"]],
      [["Install the M.2 SSD into the M.2 slot.", "Instale o SSD M.2 no slot M.2.", "Instala el SSD M.2 en la ranura M.2."], ["This is where the operating system and your files will live.", "É aqui que vão morar o sistema operacional e seus arquivos.", "Aquí vivirán el sistema operativo y tus archivos."]],
      [["Now place the motherboard into the case, onto the little standoffs.", "Agora coloque a placa-mãe no gabinete, em cima dos espaçadores.", "Ahora coloca la placa base en el gabinete, sobre los separadores."], ["Standoffs keep the board from touching the metal case, which could short-circuit it.", "Os espaçadores evitam que a placa encoste no metal do gabinete, o que poderia causar curto-circuito.", "Los separadores evitan que la placa toque el metal del gabinete, lo que causaría un cortocircuito."]],
      [["Install the power supply (PSU) in its bay at the bottom of the case.", "Instale a fonte (PSU) no espaço dela, embaixo no gabinete.", "Instala la fuente de poder (PSU) en su lugar, abajo en el gabinete."], ["The PSU turns wall electricity into safe power for every part.", "A fonte transforma a energia da tomada em energia segura para cada peça.", "La fuente convierte la electricidad del enchufe en energía segura para cada pieza."]],
      [["Install the graphics card in the long PCIe x16 slot.", "Instale a placa de vídeo no slot PCIe x16 comprido.", "Instala la tarjeta gráfica en la ranura larga PCIe x16."], ["The top PCIe x16 slot is the fastest one for a GPU.", "O slot PCIe x16 de cima é o mais rápido para a GPU.", "La ranura PCIe x16 de arriba es la más rápida para la GPU."]],
      [["Connect the big 24-pin cable from the PSU to the motherboard.", "Ligue o cabo grande de 24 pinos da fonte na placa-mãe.", "Conecta el cable grande de 24 pines de la fuente a la placa base."], ["This is the main power for the motherboard.", "Essa é a energia principal da placa-mãe.", "Es la energía principal de la placa base."]],
      [["Connect the 8-pin CPU power cable (top-left corner of the board).", "Ligue o cabo de 8 pinos da CPU (canto de cima à esquerda da placa).", "Conecta el cable de 8 pines de la CPU (esquina superior izquierda de la placa)."], ["The CPU gets its own extra power cable.", "A CPU recebe um cabo de energia só para ela.", "La CPU recibe su propio cable de energía extra."]],
      [["Connect the PCIe power cable to the graphics card.", "Ligue o cabo PCIe na placa de vídeo.", "Conecta el cable PCIe a la tarjeta gráfica."], ["Powerful GPUs need more power than the slot can give.", "GPUs potentes precisam de mais energia do que o slot fornece.", "Las GPUs potentes necesitan más energía de la que da la ranura."]],
      [["Connect the front-panel cables (power button and lights) to the header at the bottom of the board.", "Ligue os cabos do painel frontal (botão e luzes) no conector embaixo da placa.", "Conecta los cables del panel frontal (botón y luces) al conector de abajo de la placa."], ["Without these, pressing the case's power button does nothing!", "Sem eles, apertar o botão do gabinete não faz nada!", "¡Sin ellos, presionar el botón del gabinete no hace nada!"]],
      [["Plug the monitor into the graphics card and the keyboard and mouse into USB (back of the case).", "Ligue o monitor na placa de vídeo e o teclado e mouse no USB (atrás do gabinete).", "Conecta el monitor a la tarjeta gráfica y el teclado y mouse al USB (atrás del gabinete)."], ["Plug the monitor into the GPU, not the motherboard, to use the graphics card.", "Ligue o monitor na GPU, não na placa-mãe, para usar a placa de vídeo.", "Conecta el monitor a la GPU, no a la placa base, para usar la tarjeta gráfica."]],
      [["Everything is connected. Press the power button on the case! ⏻", "Tudo conectado. Aperte o botão de ligar do gabinete! ⏻", "Todo conectado. ¡Presiona el botón de encendido del gabinete! ⏻"], ["", "", ""]],
    ],
    trouble: [
      ["nothing happens. There's no power supply yet!", "nada acontece. Ainda não tem fonte!", "no pasa nada. ¡Todavía no hay fuente de poder!"],
      ["nothing happens. The motherboard has no 24-pin power.", "nada acontece. A placa-mãe está sem o cabo de 24 pinos.", "no pasa nada. La placa base no tiene el cable de 24 pines."],
      ["the fans twitch and stop. The CPU has no 8-pin power.", "as ventoinhas mexem e param. A CPU está sem o cabo de 8 pinos.", "los ventiladores se mueven y paran. La CPU no tiene el cable de 8 pines."],
      ["the PC beeps: the graphics card has no power cable.", "o PC apita: a placa de vídeo está sem cabo de energia.", "la PC pita: la tarjeta gráfica no tiene cable de energía."],
      ["pressing the case button does nothing. The front-panel cables aren't connected.", "apertar o botão do gabinete não faz nada. Os cabos do painel frontal não estão ligados.", "presionar el botón del gabinete no hace nada. Los cables del panel frontal no están conectados."],
      ["the fans spin but the screen stays black. Connect the monitor!", "as ventoinhas giram mas a tela fica preta. Ligue o monitor!", "los ventiladores giran pero la pantalla queda negra. ¡Conecta el monitor!"],
    ],
    boot: ["TechQuest UEFI firmware v2.7", "POST check…", "CPU: 8 cores @ 3.6 GHz ✓", "RAM: 32 GB dual-channel ✓", "Storage: 1 TB NVMe SSD ✓", "GPU: detected ✓", "Booting operating system…"],
    time: ["⏱ Time", "⏱ Tempo", "⏱ Tiempo"], bestT: ["Best", "Melhor", "Mejor"], newBest: ["🏅 New best time!", "🏅 Novo recorde!", "🏅 ¡Nuevo récord!"], again: ["⚡ Speed challenge: build it again faster!", "⚡ Desafio de velocidade: monte de novo mais rápido!", "⚡ Desafío de velocidad: ¡ármala otra vez más rápido!"],
    hello: ["Hello! I'm your new computer 👋", "Olá! Eu sou seu novo computador 👋", "¡Hola! Soy tu nueva computadora 👋"],
  };

  const STEPS = [
    { part: null, target: 'case' }, { part: 'cpu', target: 'socket' }, { part: 'paste', choice: true }, { part: 'cooler', target: 'socket' },
    { part: 'ram', target: 'ram' }, { part: 'ssd', target: 'm2' }, { part: null, target: 'standoffs' }, { part: 'psu', target: 'psubay' },
    { part: 'gpu', target: 'pcie' }, { part: 'c24', target: 'atx24' }, { part: 'c8', target: 'eps8' }, { part: 'cg', target: 'gpupow' },
    { part: 'fp', target: 'fpanel' }, { part: 'per', target: 'io' }, { part: null, target: 'pwr' },
  ];
  const STEP_OF = { psu: 7, c24: 9, c8: 10, cg: 11, fp: 12, per: 13 };

  const fmt = ms => { const s = Math.floor(ms / 1000); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };
  function pcbuild(el, a, ctx) {
    const { t, esc } = ctx;
    const S = { t0: 0, i: 0, sel: null, rot: [90, 180, 270][Math.floor(Math.random() * 3)], ram: [], inCase: false, booting: false, bootLines: 0, desktop: false };
    const tray = ['cpu', 'paste', 'cooler', 'ram', 'ssd', 'psu', 'gpu', 'c24', 'c8', 'cg', 'fp', 'per'].sort(() => Math.random() - 0.5);
    const used = {};
    const has = k => STEPS.findIndex(s => s.part === k) < S.i;
    el.innerHTML = `<p class="inst">${t(L.inst)}</p><div class="pcb-wrap"><div class="pcb-scene"></div><div class="pcb-side"><div class="pcb-step"></div><div class="pcb-extra"></div><div class="pcb-msg"></div><h4>${t(L.box)}</h4><div class="pcb-tray"></div></div></div>`;
    const $scene = el.querySelector('.pcb-scene'), $step = el.querySelector('.pcb-step'), $extra = el.querySelector('.pcb-extra'), $msg = el.querySelector('.pcb-msg'), $tray = el.querySelector('.pcb-tray');
    const msg = (txt, good) => { $msg.innerHTML = txt ? `<div class="fb ${good ? 'good' : 'bad'}">${txt}</div>` : ''; };

    // geometry
    const MB = () => S.inCase ? [375, 45] : [40, 110];
    const R = (x, y, w, h) => { const [ox, oy] = MB(); return [ox + x, oy + y, w, h]; };
    const TG = () => ({
      case: [330, 15, 310, 390], socket: R(70, 30, 60, 60), m2: R(38, 124, 106, 24), standoffs: [375, 45, 220, 260], psubay: [345, 335, 160, 60],
      pcie: R(14, 160, 184, 32), atx24: R(194, 34, 24, 72), eps8: R(18, 0, 48, 22), gpupow: R(186, 154, 32, 20), fpanel: R(162, 238, 56, 20), io: R(-4, 6, 22, 90), pwr: [598, 24, 34, 34],
    });
    const RAMX = i => R(150 + i * 15, 18, 10, 104);

    function scene() {
      const [ox, oy] = MB(); const st = STEPS[S.i] || {};
      const g = (x, y, w, h, f, extra) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" ${extra || ''}/>`;
      const r = (x, y, w, h, f, extra) => g(ox + x, oy + y, w, h, f, extra);
      let s = `<svg viewBox="0 0 660 420" class="pcb ${S.booting || S.desktop ? 'on' : ''}" role="img">`;
      s += `<rect x="0" y="395" width="330" height="25" fill="#C8B597"/><rect x="0" y="392" width="330" height="5" fill="#A8956F"/>`;
      // case
      s += g(330, 15, 310, 390, '#2B3245', 'rx="14" stroke="#8790AA" stroke-width="4"') + g(345, 30, 280, 300, '#1E2333', 'rx="6"');
      [[385, 55], [585, 55], [385, 295], [585, 295], [485, 175]].forEach(([x, y]) => { s += `<circle cx="${x}" cy="${y}" r="4" fill="#C9A227"/>`; });
      s += `<rect x="345" y="335" width="160" height="60" rx="6" fill="none" stroke="#8790AA" stroke-dasharray="5 5"/>`;
      s += `<circle cx="615" cy="41" r="11" fill="${S.booting || S.desktop ? '#7CF2B0' : '#555B6E'}" stroke="#AAB" stroke-width="2"/><text x="615" y="46" text-anchor="middle" font-size="13" fill="#fff">⏻</text>`;
      s += `<g class="spin" style="transform-origin:575px 365px"><circle cx="575" cy="365" r="25" fill="#3A4157" stroke="#666E88"/><path d="M575 341 q10 24 0 24 q-10 0 0 -24 M599 365 q-24 10 -24 0 q0 -10 24 0 M575 389 q-10 -24 0 -24 q10 0 0 24 M551 365 q24 -10 24 0 q0 10 -24 0" fill="#6D7690"/></g>`;
      // PSU
      if (has('psu')) { s += g(345, 335, 160, 60, '#4B5060', 'rx="6"') + `<g class="spin" style="transform-origin:425px 365px"><circle cx="425" cy="365" r="22" fill="#2E323D"/><path d="M425 345 v40 M405 365 h40" stroke="#555" stroke-width="4"/></g><text x="480" y="390" font-size="10" fill="#ddd" text-anchor="middle">PSU</text>`; }
      // monitor on bench after board moves
      if (S.inCase) {
        s += g(30, 80, 270, 180, '#1A1E2B', 'rx="10"') + g(150, 260, 30, 40, '#3A3F4E') + g(110, 298, 110, 8, '#3A3F4E', 'rx="3"') + g(40, 92, 250, 155, '#05070D', 'rx="4"');
        s += g(60, 340, 170, 30, '#E8EBF4', 'rx="6" stroke="#B5BCCF"') + `<ellipse cx="270" cy="356" rx="16" ry="20" fill="#E8EBF4" stroke="#B5BCCF"/>`;
        if (S.booting) { L.boot.slice(0, S.bootLines).forEach((ln, k) => { s += `<text x="50" y="${110 + k * 18}" font-family="monospace" font-size="11" fill="#7CF2B0">${esc(ln)}</text>`; }); }
        if (S.desktop) {
          s += `<defs><linearGradient id="dsk" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#5B5BF7"/><stop offset="1" stop-color="#22B8CF"/></linearGradient></defs>` + g(40, 92, 250, 155, 'url(#dsk)', 'rx="4"') + g(40, 230, 250, 17, 'rgba(0,0,0,.35)');
          s += `<text x="52" y="243" font-size="10" fill="#fff">▦  🌐  📁  ⚙️</text><text x="280" y="243" font-size="9" fill="#fff" text-anchor="end">12:00</text>`;
          ['📁', '🌐', '🎮'].forEach((ic, k) => { s += `<text x="${56}" y="${118 + k * 30}" font-size="17">${ic}</text>`; });
          s += g(100, 115, 170, 80, '#fff', 'rx="6"') + g(100, 115, 170, 16, '#E1E5F2', 'rx="6"') + `<text x="185" y="160" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D2242">${esc(t(L.hello))}</text><text x="185" y="180" text-anchor="middle" font-size="16">🎉</text>`;
        }
        if (has('per')) s += `<path d="M300 170 C 330 170, 340 110, ${ox + 6} ${oy + 50}" stroke="#222" stroke-width="5" fill="none"/><path d="M200 340 C 260 330, 330 330, ${ox + 6} ${oy + 80}" stroke="#555" stroke-width="3" fill="none"/>`;
      }
      // motherboard
      s += r(0, 0, 220, 260, '#2F8A5F', 'rx="6"') + r(0, 8, 14, 86, '#9AA4B5') + r(22, 4, 40, 12, '#111') + r(70, 30, 60, 60, '#C9CDD6', 'rx="3"') + r(76, 36, 48, 48, '#AEB4C0');
      s += `<path d="M${ox + 72} ${oy + 32} l10 0 l-10 10 z" fill="#C9A227"/>`;
      ['A1', 'A2', 'B1', 'B2'].forEach((lb, k) => { s += r(150 + k * 15, 20, 8, 100, '#1B1B1B') + `<text x="${ox + 154 + k * 15}" y="${oy + 132}" font-size="7" fill="#fff" text-anchor="middle">${lb}</text>`; });
      s += r(200, 38, 12, 64, '#111') + r(40, 128, 102, 12, '#1F2A22') + `<text x="${ox + 44}" y="${oy + 137}" font-size="8" fill="#9FD">M.2</text>` + r(20, 172, 172, 12, '#111') + `<text x="${ox + 24}" y="${oy + 196}" font-size="8" fill="#cfe">PCIe x16</text>` + r(168, 242, 44, 10, '#111');
      if (has('cpu')) s += r(78, 38, 44, 44, '#B0BEC5', 'rx="3"') + `<path d="M${ox + 79} ${oy + 39} l8 0 l-8 8 z" fill="#C9A227"/><text x="${ox + 100}" y="${oy + 64}" font-size="11" text-anchor="middle" font-weight="800" fill="#455">CPU</text>`;
      if (has('paste')) s += `<circle cx="${ox + 100}" cy="${oy + 60}" r="6" fill="#ECEFF4" stroke="#BBB"/>`;
      if (has('cooler')) s += `<circle cx="${ox + 100}" cy="${oy + 60}" r="40" fill="#78909C" stroke="#546E7A" stroke-width="3"/><g class="spin" style="transform-origin:${ox + 100}px ${oy + 60}px"><path d="M${ox + 100} ${oy + 26} q14 34 0 34 q-14 0 0 -34 M${ox + 134} ${oy + 60} q-34 14 -34 0 q0 -14 34 0 M${ox + 100} ${oy + 94} q-14 -34 0 -34 q14 0 0 34 M${ox + 66} ${oy + 60} q34 -14 34 0 q0 14 -34 0" fill="#B0BEC5"/></g>`;
      S.ram.forEach(k => { s += r(150 + k * 15, 18, 9, 104, '#4C6EF5', 'rx="2"'); });
      if (has('ssd')) s += r(40, 127, 102, 14, '#263238', 'rx="2"') + `<text x="${ox + 92}" y="${oy + 137}" font-size="8" fill="#fff" text-anchor="middle">NVMe 1TB</text>`;
      if (has('gpu')) s += r(10, 162, 206, 50, '#37474F', 'rx="6"') + `<g class="spin" style="transform-origin:${ox + 70}px ${oy + 187}px"><circle cx="${ox + 70}" cy="${oy + 187}" r="18" fill="#263238"/><path d="M${ox + 70} ${oy + 171} v32 M${ox + 54} ${oy + 187} h32" stroke="#607D8B" stroke-width="4"/></g><g class="spin" style="transform-origin:${ox + 150}px ${oy + 187}px"><circle cx="${ox + 150}" cy="${oy + 187}" r="18" fill="#263238"/><path d="M${ox + 150} ${oy + 171} v32 M${ox + 134} ${oy + 187} h32" stroke="#607D8B" stroke-width="4"/></g>` + r(190, 158, 16, 8, '#111');
      // cables
      const cab = (x2, y2, col) => `<path d="M425 340 C 425 300, ${x2} ${y2 + 60}, ${x2} ${y2}" stroke="${col}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
      if (has('c24')) s += cab(ox + 206, oy + 70, '#F2A30F');
      if (has('c8')) s += `<path d="M430 340 C 330 330, ${ox - 20} ${oy - 10}, ${ox + 42} ${oy + 10}" stroke="#E0464B" stroke-width="4" fill="none"/>`;
      if (has('cg')) s += cab(ox + 198, oy + 162, '#8B5CF6');
      if (has('fp')) s += `<path d="M610 60 C 640 300, ${ox + 230} ${oy + 270}, ${ox + 190} ${oy + 247}" stroke="#22B8CF" stroke-width="3" fill="none"/>`;
      // targets
      if (st.target && !S.booting && !S.desktop) {
        if (st.target === 'ram') [0, 1, 2, 3].forEach(k => { if (!S.ram.includes(k)) { const [x, y, w, h] = RAMX(k); s += `<rect class="tgt" data-t="ram" data-slot="${k}" x="${x}" y="${y}" width="${w}" height="${h}" rx="2"/>`; } });
        else { const [x, y, w, h] = TG()[st.target]; s += `<rect class="tgt" data-t="${st.target}" x="${x}" y="${y}" width="${w}" height="${h}" rx="6"/>`; }
      }
      s += `<rect class="pwrhit" x="598" y="24" width="34" height="34" fill="transparent" style="cursor:pointer"/>`;
      return s + '</svg>';
    }

    function render() {
      const st = STEPS[S.i];
      $scene.innerHTML = scene();
      if (st) {
        $step.innerHTML = `<div class="pg">${t(L.step)} ${S.i + 1} ${t(L.of)} ${STEPS.length} · <span class="pcb-time">${t(L.time)} ${fmt(S.t0 ? Date.now() - S.t0 : 0)}</span>${ctx.best && ctx.best('time') ? ` · ${t(L.bestT)} ${fmt(ctx.best('time'))}` : ''}</div><div class="progress" style="height:8px;margin:4px 0 10px"><i style="width:${Math.round(S.i / STEPS.length * 100)}%"></i></div><b>${t(L.steps[S.i][0])}</b>`;
      } else $step.innerHTML = '';
      el.querySelector('.pcb-side h4').style.display = st ? '' : 'none'; $tray.style.display = st ? '' : 'none';
      // extras
      $extra.innerHTML = '';
      if (st && st.part === 'cpu' && S.sel === 'cpu') $extra.innerHTML = `<div class="row" style="margin:8px 0"><button class="btn small ghost rot">${t(L.rotate)}</button><span>${t(L.angle)}: <b>${S.rot}°</b> <span style="display:inline-block;transform:rotate(${S.rot}deg)">▲</span></span></div>`;
      if (st && st.choice && S.sel === 'paste') $extra.innerHTML = `<p style="margin:8px 0 4px"><b>${t(L.pasteQ)}</b></p><div class="seg">${L.paste.map((p, k) => `<button data-p="${k}">${t(p)}</button>`).join('')}</div>`;
      $tray.innerHTML = tray.filter(k => !used[k]).map(k => `<button class="${S.sel === k ? 'on' : ''}" data-k="${k}">${window.TQ_EMO ? TQ_EMO(t(L.parts[k]), 22) : t(L.parts[k])}</button>`).join('') || '✅';
      // events
      $tray.querySelectorAll('button[data-k]').forEach(b => b.onclick = () => {
        const k = b.dataset.k; const st2 = STEPS[S.i];
        if (!st2) return;
        if (st2.part !== k) { S.sel = null; render(); msg(t(L.wrongPart).replace('{p}', t(L.parts[k]).replace(/^\S+\s/, ''))); return; }
        S.sel = k; msg(''); render();
      });
      const rb = $extra.querySelector('.rot'); if (rb) rb.onclick = () => { S.rot = (S.rot + 90) % 360; render(); };
      $extra.querySelectorAll('[data-p]').forEach(b => b.onclick = () => { const k = +b.dataset.p; if (k !== 1) { msg(t(L.pasteBad[k])); return; } advance(); });
      $scene.querySelectorAll('.tgt').forEach(z => z.addEventListener('click', ev => { ev.stopPropagation(); hit(z); }));
      const svg = $scene.querySelector('svg');
      svg.addEventListener('click', ev => { if (ev.target.classList.contains('pwrhit')) { pressPower(); return; } if (!ev.target.classList.contains('tgt') && STEPS[S.i] && STEPS[S.i].target) msg(t(L.notHere)); });
    }
    function hit(z) {
      const st = STEPS[S.i]; if (!st) return;
      if (st.part && S.sel !== st.part) { msg(st.part ? t(L.pickFirst) : ''); return; }
      if (st.part === 'cpu' && S.rot !== 0) { msg(t(L.misaligned)); return; }
      if (st.target === 'ram') {
        const k = +z.dataset.slot; if (k !== 1 && k !== 3) { msg(t(L.ramWrong)); return; }
        S.ram.push(k); if (S.ram.length < 2) { render(); msg(t(L.ramOne), true); return; }
      }
      if (st.target === 'pwr') { pressPower(); return; }
      if (st.target === 'standoffs') S.inCase = true;
      advance();
    }
    function advance() {
      if (!S.t0) S.t0 = Date.now();
      const st = STEPS[S.i]; if (st.part) used[st.part] = true;
      const why = t(L.steps[S.i][1]);
      S.i++; S.sel = null; render(); if (why) msg('✅ ' + why, true);
    }
    function pressPower() {
      if (S.booting || S.desktop) return;
      if (!S.inCase) { msg(t(L.notHere)); return; }
      if (S.i < STEPS.length - 1) {
        const missing = ['psu', 'c24', 'c8', 'cg', 'fp', 'per'].findIndex(k => STEP_OF[k] >= S.i);
        const idx = missing < 0 ? 5 : missing;
        msg(t(L.early) + t(L.trouble[idx])); return;
      }
      S.i = STEPS.length; S.booting = true; S.bootLines = 0; msg(''); render();
      const tick = () => { if (!document.body.contains(el)) return; S.bootLines++; if (S.bootLines <= L.boot.length) { render(); setTimeout(tick, 450); } else { S.booting = false; S.desktop = true; render(); const ms = Date.now() - (S.t0 || Date.now()); const nb = ctx.best ? ctx.best('time', ms) : false; msg(`${t(L.built)}<br>${t(L.time)}: <b>${fmt(ms)}</b>${nb ? ' · ' + t(L.newBest) : ''}<br><button class="btn small pcb-again" style="margin-top:8px">${t(L.again)}</button>`, true); const ag = el.querySelector('.pcb-again'); if (ag) ag.onclick = () => pcbuild(el, a, ctx); ctx.done(); } };
      setTimeout(tick, 500);
    }
    const tick = setInterval(() => { if (!document.body.contains(el) || S.desktop) { clearInterval(tick); return; } const e = el.querySelector('.pcb-time'); if (e && S.t0) e.textContent = `${t(L.time)} ${fmt(Date.now() - S.t0)}`; }, 1000);
    render();
  }
  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { pcbuild: L });
  window.WIDGETS = Object.assign(window.WIDGETS || {}, { pcbuild });
})();
