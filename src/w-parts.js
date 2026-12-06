/* Beta 1.2 widget: PC & server parts builder (compatibility mode). Original TechQuest content.
   Pick parts for a goal and the checker explains every rule: CPU socket vs motherboard, RAM type and slots, ECC,
   M.2 vs SATA, drive bays and SATA ports, integrated graphics, PSU wattage with headroom, GPU length and cooler
   height vs case, quiet parts, redundant power for servers, and the budget in R$. Prices are rounded samples. */
(function () {
  const L = {
    intro: ["Pick a goal, choose parts, and fix every warning before you buy. Prices are rounded sample prices in reais (R$); real prices change.", "Escolha um objetivo, escolha as peças e corrija todo aviso antes de comprar. Os preços são exemplos arredondados em reais (R$); os reais mudam.", "Elige un objetivo, elige las piezas y corrige cada aviso antes de comprar. Los precios son ejemplos redondeados en reales (R$); los reales cambian."],
    goal: ["Goal", "Objetivo", "Objetivo"], budget: ["Budget", "Orçamento", "Presupuesto"], total: ["Total", "Total", "Total"], est: ["Estimated power draw", "Consumo estimado", "Consumo estimado"],
    cats: { cpu: ["Processor (CPU)", "Processador (CPU)", "Procesador (CPU)"], mb: ["Motherboard", "Placa-mãe", "Placa base"], ram: ["Memory (RAM)", "Memória (RAM)", "Memoria (RAM)"], ssd: ["Boot drive", "Disco do sistema", "Disco del sistema"], hdd: ["Data hard drives (4 TB each)", "HDs de dados (4 TB cada)", "Discos de datos (4 TB cada uno)"], gpu: ["Graphics card", "Placa de vídeo", "Tarjeta gráfica"], cool: ["CPU cooler", "Cooler do processador", "Disipador de CPU"], case: ["Case", "Gabinete", "Gabinete"], psu: ["Power supply", "Fonte", "Fuente"] },
    pick: ["choose…", "escolha…", "elige…"], none: ["none", "nenhuma", "ninguna"], check: ["Check build", "Conferir montagem", "Revisar armado"], ok: ["Ready to order! Every part is compatible and the build fits the goal.", "Pronto para comprar! Todas as peças são compatíveis e a montagem atende ao objetivo.", "¡Listo para comprar! Todas las piezas son compatibles y el armado cumple el objetivo."],
    fix: ["Fix the red items first.", "Corrija primeiro os itens em vermelho.", "Corrige primero los puntos en rojo."], done: ["Builds done", "Montagens feitas", "Armados hechos"],
    goals: {
      school: [["Budget front-desk PC", "PC econômico para a recepção", "PC económica para recepción"], ["Web, documents and video calls. No gaming. Spend as little as possible.", "Web, documentos e videochamadas. Sem jogos. Gaste o mínimo possível.", "Web, documentos y videollamadas. Sin juegos. Gasta lo mínimo posible."]],
      gaming: [["Gaming PC", "PC gamer", "PC gamer"], ["Modern games at 1080p/1440p: a real graphics card, 16 GB+ of DDR5 and a fast NVMe SSD.", "Jogos modernos em 1080p/1440p: placa de vídeo de verdade, 16 GB+ de DDR5 e SSD NVMe rápido.", "Juegos modernos en 1080p/1440p: tarjeta gráfica de verdad, 16 GB+ de DDR5 y un SSD NVMe rápido."]],
      office: [["Quiet office PC", "PC de escritório silencioso", "PC de oficina silenciosa"], ["Spreadsheets all day in a quiet room: 16 GB RAM, an SSD, no graphics card, quiet cooler and an efficient, quiet power supply.", "Planilhas o dia todo numa sala silenciosa: 16 GB de RAM, SSD, sem placa de vídeo, cooler silencioso e fonte eficiente e silenciosa.", "Hojas de cálculo todo el día en una sala silenciosa: 16 GB de RAM, SSD, sin tarjeta gráfica, disipador silencioso y fuente eficiente y silenciosa."]],
      server: [["Small-office file server", "Servidor de arquivos para escritório", "Servidor de archivos para oficina"], ["Runs 24/7 with 4 data drives: ECC memory, a server board with a BMC, a boot SSD and redundant power supplies.", "Roda 24/7 com 4 discos de dados: memória ECC, placa de servidor com BMC, SSD de boot e fontes redundantes.", "Funciona 24/7 con 4 discos de datos: memoria ECC, placa de servidor con BMC, SSD de arranque y fuentes redundantes."]],
    },
  };
  const BUDGET = { school: 2500, gaming: 8000, office: 4000, server: 15000 };
  const P = {
    cpu: [
      { id: 'i3', n: 'Intel Core i3-14100 (LGA1700, 4 cores, graphics, box cooler)', sock: 'LGA1700', w: 60, igpu: 1, box: 1, $: 900 },
      { id: 'i5f', n: 'Intel Core i5-14400F (LGA1700, 10 cores, NO graphics, box cooler)', sock: 'LGA1700', w: 65, igpu: 0, box: 1, $: 1100 },
      { id: 'r5g', n: 'AMD Ryzen 5 8600G (AM5, 6 cores, Radeon graphics, box cooler)', sock: 'AM5', w: 65, igpu: 1, box: 1, $: 1300 },
      { id: 'r7', n: 'AMD Ryzen 7 9700X (AM5, 8 cores, basic graphics, no cooler)', sock: 'AM5', w: 65, igpu: 1, box: 0, $: 2300 },
      { id: 'u5', n: 'Intel Core Ultra 5 245K (LGA1851, 14 cores, graphics, no cooler)', sock: 'LGA1851', w: 125, igpu: 1, box: 0, $: 1900 },
      { id: 'epyc', n: 'AMD EPYC 4344P (AM5, 8 cores, server CPU, ECC, no cooler)', sock: 'AM5', w: 65, igpu: 0, box: 0, ecc: 1, srv: 1, $: 2500 },
    ],
    mb: [
      { id: 'h610', n: 'H610M DDR4 (LGA1700, DDR4, 2 RAM slots, 1× M.2, 4× SATA)', sock: 'LGA1700', ram: 'DDR4', slots: 2, m2: 1, sata: 4, $: 550 },
      { id: 'b760', n: 'B760M DDR5 (LGA1700, DDR5, 4 RAM slots, 2× M.2, 4× SATA)', sock: 'LGA1700', ram: 'DDR5', slots: 4, m2: 2, sata: 4, $: 1000 },
      { id: 'b650', n: 'B650M (AM5, DDR5, 4 RAM slots, 2× M.2, 4× SATA)', sock: 'AM5', ram: 'DDR5', slots: 4, m2: 2, sata: 4, $: 1100 },
      { id: 'b860', n: 'B860M (LGA1851, DDR5, 4 RAM slots, 2× M.2, 4× SATA)', sock: 'LGA1851', ram: 'DDR5', slots: 4, m2: 2, sata: 4, $: 1200 },
      { id: 'srvmb', n: 'B650D4U server board (AM5, DDR5 ECC, BMC/IPMI, 4 slots, 2× M.2, 8× SATA)', sock: 'AM5', ram: 'DDR5', slots: 4, m2: 2, sata: 8, ecc: 1, bmc: 1, igpuOut: 1, $: 3200 },
    ],
    ram: [
      { id: 'd4x1', n: '8 GB DDR4-3200 (1 stick)', type: 'DDR4', gb: 8, sticks: 1, $: 150 },
      { id: 'd4', n: '16 GB DDR4-3200 (2 × 8 GB)', type: 'DDR4', gb: 16, sticks: 2, $: 300 },
      { id: 'd5', n: '16 GB DDR5-5600 (2 × 8 GB)', type: 'DDR5', gb: 16, sticks: 2, $: 450 },
      { id: 'd5x', n: '32 GB DDR5-6000 (2 × 16 GB)', type: 'DDR5', gb: 32, sticks: 2, $: 900 },
      { id: 'ecc', n: '32 GB DDR5-4800 ECC (2 × 16 GB)', type: 'DDR5', gb: 32, sticks: 2, ecc: 1, $: 1500 },
    ],
    ssd: [
      { id: 'sata', n: 'SSD SATA 2.5" 480 GB', bus: 'sata', $: 200 },
      { id: 'nv5', n: 'SSD NVMe M.2 500 GB (PCIe 3.0)', bus: 'm2', $: 250 },
      { id: 'nv1', n: 'SSD NVMe M.2 1 TB (PCIe 4.0)', bus: 'm2', fast: 1, $: 450 },
    ],
    gpu: [
      { id: 'none', n: '—', w: 0, len: 0, rec: 0, $: 0 },
      { id: '5060', n: 'GeForce RTX 5060 8 GB (240 mm, 145 W, 550 W PSU recommended)', w: 145, len: 240, rec: 550, $: 2400 },
      { id: '9070', n: 'Radeon RX 9070 XT 16 GB (330 mm, 304 W, 750 W PSU recommended)', w: 304, len: 330, rec: 750, $: 5000 },
    ],
    cool: [
      { id: 'box', n: 'Box cooler (only if the CPU includes one)', h: 55, $: 0 },
      { id: 'lp', n: 'Low-profile cooler (47 mm)', h: 47, $: 180 },
      { id: 'tq', n: 'Quiet tower cooler (155 mm, 18 dB)', h: 155, quiet: 1, $: 250 },
      { id: 'big', n: 'Big tower cooler (168 mm)', h: 168, $: 400 },
    ],
    case: [
      { id: 'mini', n: 'Compact mATX (GPU ≤ 280 mm, cooler ≤ 150 mm, 2 × 3.5" bays)', gpu: 280, cool: 150, bays: 2, $: 300 },
      { id: 'mid', n: 'Mid tower (GPU ≤ 360 mm, cooler ≤ 165 mm, 2 × 3.5" bays)', gpu: 360, cool: 165, bays: 2, $: 450 },
      { id: 'quiet', n: 'Silent mid tower, sound-dampened (GPU ≤ 320 mm, cooler ≤ 160 mm, 3 × 3.5" bays)', gpu: 320, cool: 160, bays: 3, quiet: 1, $: 700 },
      { id: 'srvc', n: 'Server tower, 8 hot-swap bays, redundant PSU cage (GPU ≤ 300 mm, cooler ≤ 160 mm)', gpu: 300, cool: 160, bays: 8, rps: 1, $: 1400 },
    ],
    psu: [
      { id: 'p400', n: '400 W 80 PLUS Bronze', w: 400, $: 250 },
      { id: 'p550', n: '550 W 80 PLUS Bronze', w: 550, $: 350 },
      { id: 'p650', n: '650 W 80 PLUS Gold, semi-passive (fan stops at low load)', w: 650, quiet: 1, gold: 1, $: 550 },
      { id: 'p850', n: '850 W 80 PLUS Gold', w: 850, gold: 1, $: 800 },
      { id: 'prd', n: 'Redundant 2 × 550 W 80 PLUS Platinum (server cage only)', w: 550, red: 1, gold: 1, $: 2200 },
    ],
  };
  const T = (en, pt, es) => [en, pt, es];
  const brl = n => 'R$ ' + Math.round(n).toLocaleString('pt-BR');
  function rules(g, s) {
    const f = (c, id) => P[c].find(x => x.id === s[c]);
    const cpu = f('cpu'), mb = f('mb'), ram = f('ram'), ssd = f('ssd'), gpu = f('gpu') || P.gpu[0], cool = f('cool'), cs = f('case'), psu = f('psu'), hdd = +s.hdd || 0;
    const R = []; const add = (ok, txt) => R.push([!!ok, txt]);
    const miss = ['cpu', 'mb', 'ram', 'ssd', 'cool', 'case', 'psu'].filter(c => !s[c]);
    if (miss.length) add(false, T(`Choose a part in every category (missing: ${miss.length}).`, `Escolha uma peça em cada categoria (faltam: ${miss.length}).`, `Elige una pieza en cada categoría (faltan: ${miss.length}).`));
    if (cpu && mb) add(cpu.sock === mb.sock, cpu.sock === mb.sock ? T(`CPU socket ${cpu.sock} matches the motherboard.`, `O soquete ${cpu.sock} da CPU combina com a placa-mãe.`, `El zócalo ${cpu.sock} de la CPU coincide con la placa base.`) : T(`The CPU is ${cpu.sock} but the board is ${mb.sock}: it physically won't fit.`, `A CPU é ${cpu.sock}, mas a placa é ${mb.sock}: não encaixa fisicamente.`, `La CPU es ${cpu.sock}, pero la placa es ${mb.sock}: no encaja físicamente.`));
    if (ram && mb) {
      add(ram.type === mb.ram, ram.type === mb.ram ? T(`${ram.type} memory matches the board.`, `A memória ${ram.type} combina com a placa.`, `La memoria ${ram.type} coincide con la placa.`) : T(`The board takes ${mb.ram}, not ${ram.type}. The notch is in a different place, so it won't go in.`, `A placa usa ${mb.ram}, não ${ram.type}. O chanfro fica em outro lugar, então não entra.`, `La placa usa ${mb.ram}, no ${ram.type}. La muesca está en otro lugar, así que no entra.`));
      add(ram.sticks <= mb.slots, ram.sticks <= mb.slots ? T(`${ram.sticks} stick(s) fit in ${mb.slots} slots.`, `${ram.sticks} pente(s) cabem em ${mb.slots} slots.`, `${ram.sticks} módulo(s) caben en ${mb.slots} ranuras.`) : T(`Too many sticks for the slots.`, `Pentes demais para os slots.`, `Demasiados módulos para las ranuras.`));
      if (ram.sticks === 1) add(true, T(`Note: one stick runs in single channel. Two sticks (dual channel) are noticeably faster for integrated graphics.`, `Atenção: um pente roda em canal simples. Dois pentes (dual channel) são bem mais rápidos para o vídeo integrado.`, `Nota: un módulo funciona en canal simple. Dos módulos (doble canal) son bastante más rápidos para los gráficos integrados.`));
      if (ram.ecc) add(!!(mb.ecc && cpu && cpu.ecc), mb.ecc && cpu && cpu.ecc ? T(`ECC memory is supported by both CPU and board.`, `A memória ECC é suportada pela CPU e pela placa.`, `La memoria ECC la soportan la CPU y la placa.`) : T(`ECC only works when the CPU and the board both support it. Use the server CPU and server board.`, `ECC só funciona quando a CPU e a placa suportam. Use a CPU e a placa de servidor.`, `ECC solo funciona si la CPU y la placa lo soportan. Usa la CPU y la placa de servidor.`));
    }
    if (ssd && mb) { const sataUsed = (ssd.bus === 'sata' ? 1 : 0) + hdd; if (ssd.bus === 'm2') add(mb.m2 >= 1, T(`The NVMe SSD goes in an M.2 slot on the board.`, `O SSD NVMe vai num slot M.2 da placa.`, `El SSD NVMe va en una ranura M.2 de la placa.`)); add(sataUsed <= mb.sata, sataUsed <= mb.sata ? T(`SATA ports: ${sataUsed} used of ${mb.sata}.`, `Portas SATA: ${sataUsed} usadas de ${mb.sata}.`, `Puertos SATA: ${sataUsed} usados de ${mb.sata}.`) : T(`${sataUsed} SATA drives but only ${mb.sata} SATA ports on the board.`, `${sataUsed} discos SATA, mas só ${mb.sata} portas SATA na placa.`, `${sataUsed} discos SATA, pero solo ${mb.sata} puertos SATA en la placa.`)); }
    if (cs && hdd) add(hdd <= cs.bays, hdd <= cs.bays ? T(`${hdd} hard drive(s) fit in ${cs.bays} bays.`, `${hdd} HD(s) cabem em ${cs.bays} baias.`, `${hdd} disco(s) caben en ${cs.bays} bahías.`) : T(`${hdd} hard drives but the case has only ${cs.bays} 3.5" bays.`, `${hdd} HDs, mas o gabinete só tem ${cs.bays} baias de 3,5".`, `${hdd} discos, pero el gabinete solo tiene ${cs.bays} bahías de 3,5".`));
    if (cpu && gpu) { const video = gpu.id !== 'none' || cpu.igpu || (mb && mb.igpuOut); add(video, video ? T(`There is a video output.`, `Há saída de vídeo.`, `Hay salida de video.`) : T(`${cpu.n.split(' (')[0]} has no integrated graphics and there's no graphics card: the PC would boot to a black screen.`, `${cpu.n.split(' (')[0]} não tem vídeo integrado e não há placa de vídeo: o PC liga com tela preta.`, `${cpu.n.split(' (')[0]} no tiene gráficos integrados y no hay tarjeta gráfica: la PC arrancaría con pantalla negra.`)); }
    if (cpu && cool) add(cool.id !== 'box' || cpu.box, cool.id !== 'box' || cpu.box ? T(`The CPU has a cooler.`, `A CPU tem cooler.`, `La CPU tiene disipador.`) : T(`This CPU doesn't come with a cooler. Buy one.`, `Esta CPU não vem com cooler. Compre um.`, `Esta CPU no trae disipador. Compra uno.`));
    if (cpu && cool && cool.id === 'lp' && cpu.w > 65) add(false, T(`A low-profile cooler can't handle a ${cpu.w} W CPU.`, `Um cooler low-profile não dá conta de uma CPU de ${cpu.w} W.`, `Un disipador de perfil bajo no aguanta una CPU de ${cpu.w} W.`));
    if (cool && cs) add(cool.h <= cs.cool, cool.h <= cs.cool ? T(`Cooler height ${cool.h} mm fits (case max ${cs.cool} mm).`, `Altura do cooler ${cool.h} mm cabe (máx. do gabinete ${cs.cool} mm).`, `Altura del disipador ${cool.h} mm cabe (máx. del gabinete ${cs.cool} mm).`) : T(`The ${cool.h} mm cooler is taller than the case allows (${cs.cool} mm): the side panel won't close.`, `O cooler de ${cool.h} mm é mais alto que o gabinete permite (${cs.cool} mm): a tampa não fecha.`, `El disipador de ${cool.h} mm es más alto de lo que admite el gabinete (${cs.cool} mm): la tapa no cierra.`));
    if (gpu.id !== 'none' && cs) add(gpu.len <= cs.gpu, gpu.len <= cs.gpu ? T(`Graphics card ${gpu.len} mm fits (case max ${cs.gpu} mm).`, `Placa de vídeo de ${gpu.len} mm cabe (máx. ${cs.gpu} mm).`, `Tarjeta de ${gpu.len} mm cabe (máx. ${cs.gpu} mm).`) : T(`The ${gpu.len} mm card is longer than the case allows (${cs.gpu} mm).`, `A placa de ${gpu.len} mm é maior que o gabinete permite (${cs.gpu} mm).`, `La tarjeta de ${gpu.len} mm es más larga de lo que admite el gabinete (${cs.gpu} mm).`));
    const draw = (cpu ? cpu.w : 0) + gpu.w + 60 + hdd * 8;
    if (psu) {
      const need = Math.max(Math.ceil(draw * 1.3 / 10) * 10, gpu.rec || 0);
      add(psu.w >= need, psu.w >= need ? T(`${psu.w} W covers about ${draw} W plus 30% headroom (${need} W needed).`, `${psu.w} W cobre cerca de ${draw} W mais 30% de folga (precisa de ${need} W).`, `${psu.w} W cubre unos ${draw} W más 30% de margen (necesita ${need} W).`) : T(`The PSU is too small: about ${draw} W draw needs ${need} W with headroom${gpu.rec ? ' and the card maker recommends ' + gpu.rec + ' W' : ''}.`, `A fonte é pequena: cerca de ${draw} W de consumo pedem ${need} W com folga${gpu.rec ? ' e o fabricante da placa recomenda ' + gpu.rec + ' W' : ''}.`, `La fuente es pequeña: unos ${draw} W de consumo necesitan ${need} W con margen${gpu.rec ? ' y el fabricante de la tarjeta recomienda ' + gpu.rec + ' W' : ''}.`));
      if (psu.red) add(cs && cs.rps, cs && cs.rps ? T(`The redundant PSU fits the server case's PSU cage.`, `A fonte redundante cabe no compartimento do gabinete de servidor.`, `La fuente redundante cabe en el compartimento del gabinete de servidor.`) : T(`A redundant PSU needs a case with a redundant power cage.`, `Uma fonte redundante precisa de gabinete com compartimento para fonte redundante.`, `Una fuente redundante necesita un gabinete con compartimento para fuente redundante.`));
    }
    // goal rules
    if (g === 'gaming') { add(gpu.id !== 'none', gpu.id !== 'none' ? T(`Gaming: a dedicated graphics card is in the build.`, `Jogos: há placa de vídeo dedicada.`, `Juegos: hay tarjeta gráfica dedicada.`) : T(`Gaming needs a dedicated graphics card.`, `Jogos precisam de placa de vídeo dedicada.`, `Los juegos necesitan tarjeta gráfica dedicada.`)); add(ram && ram.type === 'DDR5' && ram.gb >= 16, T(`Gaming: 16 GB or more of DDR5.`, `Jogos: 16 GB ou mais de DDR5.`, `Juegos: 16 GB o más de DDR5.`)); add(ssd && ssd.bus === 'm2', T(`Gaming: a fast NVMe SSD for load times.`, `Jogos: SSD NVMe rápido para carregar.`, `Juegos: SSD NVMe rápido para cargar.`)); }
    if (g === 'office') { add(gpu.id === 'none', gpu.id === 'none' ? T(`Office: no graphics card (less noise, less power).`, `Escritório: sem placa de vídeo (menos ruído e consumo).`, `Oficina: sin tarjeta gráfica (menos ruido y consumo).`) : T(`An office PC doesn't need a graphics card: it adds noise, heat and cost.`, `PC de escritório não precisa de placa de vídeo: traz ruído, calor e custo.`, `Una PC de oficina no necesita tarjeta gráfica: suma ruido, calor y costo.`)); add(ram && ram.gb >= 16, T(`Office: at least 16 GB RAM.`, `Escritório: pelo menos 16 GB de RAM.`, `Oficina: al menos 16 GB de RAM.`)); add(psu && psu.quiet && ((cool && cool.quiet) || (cs && cs.quiet)), psu && psu.quiet && ((cool && cool.quiet) || (cs && cs.quiet)) ? T(`Quiet: semi-passive Gold PSU plus a quiet cooler or a sound-dampened case.`, `Silencioso: fonte Gold semipassiva mais cooler silencioso ou gabinete com isolamento.`, `Silencioso: fuente Gold semipasiva más disipador silencioso o gabinete insonorizado.`) : T(`Not quiet yet: choose the semi-passive Gold PSU and a quiet cooler or a sound-dampened case.`, `Ainda não é silencioso: escolha a fonte Gold semipassiva e um cooler silencioso ou gabinete com isolamento.`, `Aún no es silenciosa: elige la fuente Gold semipasiva y un disipador silencioso o un gabinete insonorizado.`)); }
    if (g === 'server') { add(ram && ram.ecc, T(`Server: ECC memory corrects bit errors on a machine that never stops.`, `Servidor: memória ECC corrige erros de bit numa máquina que nunca desliga.`, `Servidor: la memoria ECC corrige errores de bit en una máquina que nunca se apaga.`)); add(mb && mb.bmc, T(`Server: a board with a BMC for out-of-band management.`, `Servidor: placa com BMC para gerenciamento fora de banda.`, `Servidor: placa con BMC para gestión fuera de banda.`)); add(psu && psu.red, T(`Server: redundant power supplies.`, `Servidor: fontes redundantes.`, `Servidor: fuentes redundantes.`)); add(hdd >= 4, T(`Server: 4 data drives (for RAID 5 or RAID 10).`, `Servidor: 4 discos de dados (para RAID 5 ou RAID 10).`, `Servidor: 4 discos de datos (para RAID 5 o RAID 10).`)); }
    if (g === 'school') add(gpu.id === 'none', gpu.id === 'none' ? T(`Front desk: integrated graphics are enough.`, `Recepção: vídeo integrado basta.`, `Recepción: los gráficos integrados bastan.`) : T(`A front-desk PC doesn't need a graphics card; spend that money elsewhere.`, `Um PC de recepção não precisa de placa de vídeo; use esse dinheiro em outra coisa.`, `Una PC de recepción no necesita tarjeta gráfica; usa ese dinero en otra cosa.`));
    const tot = ['cpu', 'mb', 'ram', 'ssd', 'gpu', 'cool', 'case', 'psu'].reduce((n, c) => { const x = f(c); return n + (x ? x.$ : 0); }, 0) + hdd * 750;
    add(tot <= BUDGET[g], tot <= BUDGET[g] ? T(`Total ${brl(tot)} is within the ${brl(BUDGET[g])} budget.`, `Total ${brl(tot)} dentro do orçamento de ${brl(BUDGET[g])}.`, `Total ${brl(tot)} dentro del presupuesto de ${brl(BUDGET[g])}.`) : T(`Total ${brl(tot)} is over the ${brl(BUDGET[g])} budget.`, `Total ${brl(tot)} passa do orçamento de ${brl(BUDGET[g])}.`, `Total ${brl(tot)} supera el presupuesto de ${brl(BUDGET[g])}.`));
    return { R, tot, draw, ok: R.every(r => r[0]) };
  }
  function parts(el, a, ctx) {
    const { t, esc } = ctx;
    let g = 'school'; const sel = {}; const done = {}; let cleared = false;
    const blank = () => ({ hdd: 0, gpu: 'none' });
    Object.keys(BUDGET).forEach(k => { sel[k] = blank(); });
    const render = () => {
      const s = sel[g]; const r = rules(g, s);
      const opt = (c) => `<label class="pb-l"><span>${t(L.cats[c])}</span><select data-c="${c}"><option value="">${t(L.pick)}</option>${P[c].map(x => `<option value="${x.id}" ${s[c] === x.id ? 'selected' : ''}>${esc(x.id === 'none' ? t(L.none) : x.n)}${x.$ ? ' · ' + brl(x.$) : ''}</option>`).join('')}</select></label>`;
      el.innerHTML = `<p class="inst">${t(L.intro)}</p>
        <div class="seg pb-goals">${Object.keys(BUDGET).map(k => `<button data-g="${k}" class="${k === g ? 'on' : ''}">${done[k] ? UIC('check', 14) + ' ' : ''}${esc(t(L.goals[k][0]))}</button>`).join('')}</div>
        <p class="pb-desc"><b>${esc(t(L.goals[g][0]))}</b> · ${t(L.budget)} <b>${brl(BUDGET[g])}</b><br><small>${esc(t(L.goals[g][1]))}</small></p>
        <div class="pb-grid">${['cpu', 'mb', 'ram', 'ssd'].map(opt).join('')}<label class="pb-l"><span>${t(L.cats.hdd)}</span><select data-c="hdd">${[0, 1, 2, 3, 4, 5, 6].map(n => `<option value="${n}" ${+s.hdd === n ? 'selected' : ''}>${n}${n ? ' · ' + brl(n * 750) : ''}</option>`).join('')}</select></label>${['gpu', 'cool', 'case', 'psu'].map(opt).join('')}</div>
        <div class="pb-sum"><span>${t(L.total)} <b>${brl(r.tot)}</b> / ${brl(BUDGET[g])}</span><span>${t(L.est)} <b>${r.draw} W</b></span></div>
        <ul class="pb-rules">${r.R.map(([ok, txt]) => `<li class="${ok ? 'ok' : 'bad'}">${UIC(ok ? 'check' : 'x', 14)} <span>${esc(t(txt))}</span></li>`).join('')}</ul>
        <p class="row"><button class="btn pb-go">${t(L.check)}</button></p><div class="pb-msg" aria-live="polite"></div>
        <p class="muted"><small>${t(L.done)}: ${Object.keys(done).length} / 4</small></p>`;
      el.querySelectorAll('[data-g]').forEach(b => b.onclick = () => { g = b.dataset.g; ctx.play && ctx.play('pop'); render(); });
      el.querySelectorAll('select[data-c]').forEach(sl => sl.onchange = () => { s[sl.dataset.c] = sl.dataset.c === 'hdd' ? +sl.value : sl.value; render(); });
      el.querySelector('.pb-go').onclick = () => {
        const rr = rules(g, s); const m = el.querySelector('.pb-msg');
        if (rr.ok) { done[g] = 1; render(); el.querySelector('.pb-msg').innerHTML = `<div class="fb good">${t(L.ok)}</div>`; ctx.play && ctx.play('ok'); if (!cleared) { cleared = true; ctx.done && ctx.done(); } }
        else { m.innerHTML = `<div class="fb bad">${t(L.fix)}</div>`; ctx.play && ctx.play('bad'); }
      };
    };
    render();
  }
  window.TQ_PARTS = { rules, P, BUDGET };
  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { parts: L });
  window.WIDGETS = Object.assign(window.WIDGETS || {}, { parts });
})();
