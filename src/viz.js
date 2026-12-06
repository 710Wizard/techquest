/* TechQuest lesson illustrations (inline SVG). Each takes t() for translations. */
(function () {
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  function wrap(str, max) { const words = String(str).split(' '); const out = []; let cur = ''; words.forEach(w => { if (cur && (cur + ' ' + w).length > max) { out.push(cur); cur = w; } else cur = cur ? cur + ' ' + w : w; }); if (cur) out.push(cur); return out.slice(0, 3); }
  function flow(items, t, w) {
    const n = items.length, bw = w || 128, gap = 26, H = 120, W = n * bw + (n - 1) * gap + 20;
    let s = `<svg viewBox="0 0 ${W} ${H}" width="${W}" role="img">`;
    items.forEach((it, i) => {
      const x = 10 + i * (bw + gap);
      s += `<rect x="${x}" y="14" width="${bw}" height="92" rx="16" fill="${it[2]}" opacity=".16"/><rect x="${x}" y="14" width="${bw}" height="92" rx="16" fill="none" stroke="${it[2]}" stroke-width="2.5"/>`;
      const lines = wrap(t(it[1]), Math.floor(bw / 8.2)); const y0 = lines.length > 1 ? 76 : 84;
      s += `<text x="${x + bw / 2}" y="${lines.length > 1 ? 46 : 52}" text-anchor="middle" font-size="28">${it[0]}</text><text text-anchor="middle" font-size="13" font-weight="800" fill="#1D2242">${lines.map((l, k) => `<tspan x="${x + bw / 2}" y="${y0 + k * 16}">${esc(l)}</tspan>`).join('')}</text>`;
      if (i < n - 1) s += `<path d="M${x + bw + 4} 60 l${gap - 10} 0" stroke="#8A93B8" stroke-width="3" marker-end="url(#ah)"/>`;
    });
    return s + `<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="5" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8z" fill="#8A93B8"/></marker></defs></svg>`;
  }
  window.VIZ = {
    mascot: () => `<svg viewBox="0 0 220 240" class="mascot" role="img" aria-label="Bit the robot"><ellipse cx="110" cy="226" rx="70" ry="10" fill="#D7DDF0"/><line x1="110" y1="20" x2="110" y2="44" stroke="#5B5BF7" stroke-width="6" stroke-linecap="round"/><circle cx="110" cy="16" r="10" fill="#FFB020"/><rect x="30" y="44" width="160" height="120" rx="34" fill="#5B5BF7"/><rect x="48" y="62" width="124" height="84" rx="22" fill="#0F1426"/><circle cx="86" cy="100" r="12" fill="#7CF2B0"/><circle cx="134" cy="100" r="12" fill="#7CF2B0"/><path d="M90 126 q20 14 40 0" stroke="#7CF2B0" stroke-width="5" fill="none" stroke-linecap="round"/><rect x="18" y="86" width="14" height="36" rx="7" fill="#3F3FD1"/><rect x="188" y="86" width="14" height="36" rx="7" fill="#3F3FD1"/><rect x="66" y="168" width="88" height="46" rx="16" fill="#22B8CF"/><text x="110" y="198" text-anchor="middle" font-family="monospace" font-weight="900" font-size="18" fill="#fff">0101</text></svg>`,
    layers: t => {
      const L = [["📱", ["Apps (games, browser, music)", "Apps (jogos, navegador, música)", "Apps (juegos, navegador, música)"], "#22B8CF"], ["🧭", ["Operating System (Windows, macOS, Linux)", "Sistema Operacional (Windows, macOS, Linux)", "Sistema Operativo (Windows, macOS, Linux)"], "#5B5BF7"], ["⚙️", ["Kernel + Drivers", "Kernel + Drivers", "Kernel + Controladores"], "#8B5CF6"], ["🔌", ["Firmware (BIOS / UEFI)", "Firmware (BIOS / UEFI)", "Firmware (BIOS / UEFI)"], "#F2A30F"], ["🖥️", ["Hardware (CPU, RAM, storage)", "Hardware (CPU, RAM, armazenamento)", "Hardware (CPU, RAM, almacenamiento)"], "#16A36A"]];
      let s = '<svg viewBox="0 0 460 300" width="460" role="img">';
      L.forEach((l, i) => { const y = 8 + i * 58, inset = i * 10; s += `<rect x="${10 + inset}" y="${y}" width="${440 - inset * 2}" height="50" rx="12" fill="${l[2]}"/><text x="${32 + inset}" y="${y + 33}" font-size="22">${l[0]}</text><text x="${66 + inset}" y="${y + 31}" font-size="15" font-weight="800" fill="#fff">${esc(t(l[1]))}</text>`; });
      return s + '</svg>';
    },
    boot: t => flow([["⚡", ["Power on", "Ligar", "Encender"], "#F2A30F"], ["🔍", ["Firmware POST check", "Firmware testa (POST)", "Firmware revisa (POST)"], "#E0464B"], ["🧭", ["Boot loader", "Carregador de boot", "Cargador de arranque"], "#8B5CF6"], ["⚙️", ["OS kernel loads", "Kernel do SO carrega", "Carga el kernel"], "#5B5BF7"], ["🙂", ["Login screen", "Tela de login", "Pantalla de inicio"], "#16A36A"]], t, 120),
    ml: t => flow([["📊", ["Data (examples)", "Dados (exemplos)", "Datos (ejemplos)"], "#22B8CF"], ["🏋️", ["Training", "Treino", "Entrenamiento"], "#8B5CF6"], ["🧠", ["Model", "Modelo", "Modelo"], "#5B5BF7"], ["🔮", ["Prediction", "Previsão", "Predicción"], "#16A36A"]], t, 130),
    web: t => flow([["⌨️", ["You type a name", "Você digita o nome", "Escribes el nombre"], "#22B8CF"], ["📒", ["DNS finds the IP", "DNS acha o IP", "DNS halla la IP"], "#F2A30F"], ["📦", ["Packets travel", "Pacotes viajam", "Paquetes viajan"], "#8B5CF6"], ["🖥️", ["Server answers", "Servidor responde", "Servidor responde"], "#5B5BF7"], ["🌐", ["Page appears", "Página aparece", "Aparece la página"], "#16A36A"]], t, 120),
    script: t => flow([["📝", ["Write commands in a file", "Escreva comandos num arquivo", "Escribe comandos en un archivo"], "#22B8CF"], ["💾", ["Save (.bat .ps1 .sh)", "Salve (.bat .ps1 .sh)", "Guarda (.bat .ps1 .sh)"], "#F2A30F"], ["▶️", ["Run it", "Execute", "Ejecútalo"], "#5B5BF7"], ["🤖", ["Computer does it all", "O PC faz tudo", "La PC lo hace todo"], "#16A36A"]], t, 140),
    network: t => {
      const lab = (x, y, s) => `<text x="${x}" y="${y}" text-anchor="middle" font-size="13" font-weight="800" fill="#1D2242">${esc(t(s))}</text>`;
      return `<svg viewBox="0 0 560 230" width="560" role="img"><defs>${window.TQ_ICON_DEFS || ""}</defs>
      <g stroke="#8A93B8" stroke-width="3" fill="none"><path d="M90 50 L230 115"/><path d="M90 115 L230 115" stroke-dasharray="6 6"/><path d="M90 180 L230 115" stroke-dasharray="6 6"/><path d="M290 115 L380 115"/><path d="M470 115 L510 115"/></g>
      <text x="60" y="58" font-size="30" text-anchor="middle">💻</text>${lab(60, 80, ["Laptop", "Notebook", "Portátil"])}
      <text x="60" y="123" font-size="30" text-anchor="middle">📱</text>${lab(60, 145, ["Phone (Wi-Fi)", "Celular (Wi-Fi)", "Celular (Wi-Fi)"])}
      <text x="60" y="188" font-size="30" text-anchor="middle">🎮</text>${lab(60, 210, ["Console (Wi-Fi)", "Videogame (Wi-Fi)", "Consola (Wi-Fi)"])}
      <rect x="226" y="88" width="68" height="54" rx="12" fill="#E0E7FF" stroke="#5B5BF7" stroke-width="2"/>${window.TQ_ICONG ? `<g transform="translate(260 115)">${TQ_ICONG('@router', 46)}</g>` : '<text x="260" y="124" font-size="26" text-anchor="middle">📶</text>'}${lab(260, 165, ["Router", "Roteador", "Router"])}${lab(260, 182, ["192.168.1.1", "192.168.1.1", "192.168.1.1"])}
      <ellipse cx="425" cy="115" rx="48" ry="34" fill="#22B8CF" opacity=".25" stroke="#22B8CF" stroke-width="2.5"/><text x="425" y="124" font-size="28" text-anchor="middle">🌍</text>${lab(425, 170, ["Internet", "Internet", "Internet"])}
      <text x="530" y="124" font-size="28" text-anchor="middle">🖥️</text>${lab(530, 150, ["Server", "Servidor", "Servidor"])}
      ${lab(150, 22, ["Home network (LAN)", "Rede de casa (LAN)", "Red de casa (LAN)"])}<rect x="14" y="30" width="300" height="190" rx="18" fill="none" stroke="#C5CCE5" stroke-width="2" stroke-dasharray="4 6"/>
      </svg>`;
    },
    r321: t => {
      const box = (x, em, a, b, c) => `<rect x="${x}" y="10" width="170" height="160" rx="18" fill="${c}" opacity=".14"/><rect x="${x}" y="10" width="170" height="160" rx="18" fill="none" stroke="${c}" stroke-width="3"/><text x="${x + 85}" y="62" font-size="44" text-anchor="middle" font-weight="900" fill="${c}">${em}</text><text x="${x + 85}" y="100" font-size="15" text-anchor="middle" font-weight="900" fill="#1D2242">${esc(t(a))}</text>${b.includes('@') ? `<g transform="translate(${x + 85} 128)">${b.split(' ').map((p, i, arr) => `<g transform="translate(${(i - (arr.length - 1) / 2) * 40} 0)">${window.TQ_ISICON && TQ_ISICON(p) ? TQ_ICONG(p, 34) : `<text text-anchor="middle" dominant-baseline="central" font-size="24">${p}</text>`}</g>`).join('')}</g>` : `<text x="${x + 85}" y="130" font-size="24" text-anchor="middle">${b}</text>`}`;
      return `<svg viewBox="0 0 560 180" width="560" role="img"><defs>${window.TQ_ICON_DEFS || ""}</defs>${box(10, '3', ["copies of your data", "cópias dos dados", "copias de tus datos"], '📄📄📄', '#5B5BF7')}${box(195, '2', ["different storage types", "tipos de armazenamento", "tipos de almacenamiento"], '@ssd @extdrive', '#F2A30F')}${box(380, '1', ["copy off-site / cloud", "cópia fora de casa / nuvem", "copia fuera / en la nube"], '☁️', '#16A36A')}</svg>`;
    },
    cloudModels: t => {
      const rows = [["Apps", "Apps", "Apps"], ["Data", "Dados", "Datos"], ["Runtime", "Runtime", "Runtime"], ["Operating system", "Sistema operacional", "Sistema operativo"], ["Servers & storage", "Servidores e armaz.", "Servidores y almac."], ["Network & building", "Rede e prédio", "Red y edificio"]];
      const cols = [["On-premises", "Local (on-prem)", "Local (on-prem)"], ["IaaS", "IaaS", "IaaS"], ["PaaS", "PaaS", "PaaS"], ["SaaS", "SaaS", "SaaS"]];
      const you = [6, 4, 2, 0]; // how many top rows YOU manage (IaaS: you still patch the OS)
      let s = '<svg viewBox="0 0 560 290" width="560" role="img">';
      cols.forEach((c, ci) => { const x = 10 + ci * 138; s += `<text x="${x + 62}" y="20" text-anchor="middle" font-size="14" font-weight="900" fill="#1D2242">${esc(t(c))}</text>`; rows.forEach((r, ri) => { const mine = ri < you[ci]; s += `<rect x="${x}" y="${30 + ri * 38}" width="124" height="32" rx="8" fill="${mine ? '#5B5BF7' : '#D8DEF0'}"/><text x="${x + 62}" y="${51 + ri * 38}" text-anchor="middle" font-size="11.5" font-weight="800" fill="${mine ? '#fff' : '#4A5275'}">${esc(t(r))}</text>`; }); });
      s += `<rect x="120" y="270" width="14" height="14" rx="3" fill="#5B5BF7"/><text x="140" y="282" font-size="13" font-weight="700">${esc(t(["You manage", "Você gerencia", "Tú gestionas"]))}</text><rect x="300" y="270" width="14" height="14" rx="3" fill="#D8DEF0"/><text x="320" y="282" font-size="13" font-weight="700">${esc(t(["Cloud provider manages", "O provedor gerencia", "El proveedor gestiona"]))}</text>`;
      return s + '</svg>';
    },
    chainviz: t => {
      let s = '<svg viewBox="0 0 560 130" width="560" role="img">';
      [0, 1, 2].forEach(i => { const x = 10 + i * 190; s += `<rect x="${x}" y="15" width="150" height="100" rx="14" fill="#EEF0FF" stroke="#5B5BF7" stroke-width="3"/><text x="${x + 75}" y="42" text-anchor="middle" font-weight="900" font-size="15">${esc(t(["Block", "Bloco", "Bloque"]))} ${i + 1}</text><text x="${x + 75}" y="66" text-anchor="middle" font-size="12">📄 ${esc(t(["data", "dados", "datos"]))}</text><text x="${x + 75}" y="86" text-anchor="middle" font-size="12" font-family="monospace">#${['00a3', '00f1', '0072'][i]}…</text><text x="${x + 75}" y="104" text-anchor="middle" font-size="11" fill="#5B6385">prev #${['0000', '00a3', '00f1'][i]}…</text>`; if (i < 2) s += `<text x="${x + 170}" y="72" text-anchor="middle" font-size="26">🔗</text>`; });
      return s + '</svg>';
    },
  };
})();
