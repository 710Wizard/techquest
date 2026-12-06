/* v9.8.1 A real-looking ATX motherboard (top view, rear I/O on the left), drawn in SVG for the
   "label the motherboard" and "plug in the cables" activities. Proportions follow a standard 244 × 305 mm ATX board.
   No silkscreen names on purpose, so learners recognize parts by their shape. */
(function () {
  const pins = (x, y, cols, rows, dx, dy, w, h, fill) => { let s = ''; for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) s += `<rect x="${x + c * dx}" y="${y + r * dy}" width="${w}" height="${h}" rx=".4" fill="${fill}"/>`; return s; };
  const fins = (x, y, w, h, n, vertical) => { let s = ''; for (let i = 1; i < n; i++) { if (vertical) { const xx = x + i * w / n; s += `<line x1="${xx}" y1="${y + 1}" x2="${xx}" y2="${y + h - 1}"/>`; } else { const yy = y + i * h / n; s += `<line x1="${x + 1}" y1="${yy}" x2="${x + w - 1}" y2="${yy}"/>`; } } return s; };
  const caps = pts => pts.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r || 2.6}" fill="url(#mbCap)" stroke="#0b0f14" stroke-width=".4"/><circle cx="${x}" cy="${y}" r="${(r || 2.6) * .45}" fill="none" stroke="#6b7280" stroke-width=".35"/>`).join('');
  const holes = [[10, 10], [150, 6.5], [10, 156], [168, 166], [234, 156], [10, 296], [177, 297]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="4.2" fill="#c8ced6"/><circle cx="${x}" cy="${y}" r="2.2" fill="#0b0f14"/>`).join('');
  const dimm = x => `<rect x="${x}" y="20" width="6.5" height="128" rx="1" fill="#2b323c" stroke="#56606d" stroke-width=".5"/><rect x="${x + 2.4}" y="23" width="1.7" height="122" fill="#0d1116"/><rect x="${x - .5}" y="14" width="7.5" height="7" rx="1" fill="#cfd6de"/><rect x="${x - .5}" y="147" width="7.5" height="7" rx="1" fill="#cfd6de"/>`;
  const sata = y => `<rect x="219" y="${y}" width="17" height="10" rx="1" fill="#14191f" stroke="#7b8592" stroke-width=".6"/><path d="M222 ${y + 3} h9 v4 h-9 z" fill="#2c343e"/><path d="M231 ${y + 3} h3 v2 h-3 z" fill="#2c343e"/>`;

  const svg = `<svg class="mobo-svg" viewBox="0 0 244 305" preserveAspectRatio="none" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="mbPcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d2733"/><stop offset="1" stop-color="#121a22"/></linearGradient>
    <linearGradient id="mbMetal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9dee4"/><stop offset=".45" stop-color="#8e98a4"/><stop offset="1" stop-color="#5d6672"/></linearGradient>
    <linearGradient id="mbSink" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5562"/><stop offset="1" stop-color="#262e38"/></linearGradient>
    <radialGradient id="mbCap" cx=".35" cy=".35" r=".8"><stop offset="0" stop-color="#e5e7eb"/><stop offset="1" stop-color="#6b7280"/></radialGradient>
    <radialGradient id="mbBat" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#f3f4f6"/><stop offset=".6" stop-color="#a3acb7"/><stop offset="1" stop-color="#6b7480"/></radialGradient>
    <pattern id="mbGrid" width="2.4" height="2.4" patternUnits="userSpaceOnUse"><circle cx="1.2" cy="1.2" r=".55" fill="#c9a24a"/></pattern>
  </defs>
  <rect x="0" y="0" width="244" height="305" rx="5" fill="url(#mbPcb)"/>
  <g stroke="#2f4a55" stroke-width=".7" fill="none" opacity=".75">
    <path d="M60 104 V140 H140 V176"/><path d="M130 100 L150 120 H200"/><path d="M40 120 V230 H90"/><path d="M200 160 V185"/><path d="M95 104 V112 H175"/><path d="M60 230 H160 L170 240"/><path d="M190 240 V280 H120"/><path d="M14 130 H22 V280"/>
  </g>
  ${holes}
  <!-- rear I/O shield -->
  <rect x="2" y="8" width="26" height="114" rx="2" fill="url(#mbMetal)" stroke="#3b4350" stroke-width=".6"/>
  <g fill="#1f262f">${[18, 32, 46, 60, 74, 88, 102].map(y => `<rect x="7" y="${y}" width="16" height="8" rx="1"/>`).join('')}</g>
  <!-- VRM heatsinks -->
  <rect x="32" y="28" width="26" height="86" rx="2" fill="url(#mbSink)" stroke="#11161c" stroke-width=".6"/>
  <g stroke="#7a8794" stroke-width=".45">${fins(32, 28, 26, 86, 12, false)}</g>
  <rect x="62" y="14" width="78" height="20" rx="2" fill="url(#mbSink)" stroke="#11161c" stroke-width=".6"/>
  <g stroke="#7a8794" stroke-width=".45">${fins(62, 14, 78, 20, 16, true)}</g>
  ${caps([[64, 40], [64, 47], [64, 54], [64, 61], [64, 68], [64, 75], [64, 82], [64, 89]])}
  <!-- 8-pin CPU power (EPS) -->
  <rect x="36" y="3" width="21" height="9" rx="1" fill="#0d1116" stroke="#8b95a1" stroke-width=".6"/>${pins(38, 4.6, 4, 2, 4.7, 3.6, 3, 2.4, '#d4b24c')}
  <!-- CPU fan header -->
  <rect x="146" y="31" width="9" height="4" rx=".6" fill="#f2f4f6"/>${pins(147.2, 32, 4, 1, 1.9, 0, 1, 2, '#9aa3ad')}
  <!-- CPU socket with retention frame and lever -->
  <rect x="71" y="41" width="60" height="60" rx="2.5" fill="url(#mbMetal)" stroke="#2b323c" stroke-width=".7"/>
  <rect x="77" y="47" width="48" height="48" rx="1" fill="#1a1e24"/>
  <rect x="79" y="49" width="44" height="44" fill="url(#mbGrid)" opacity=".9"/>
  <rect x="94" y="64" width="14" height="14" fill="#1a1e24"/>
  <path d="M133 43 V100 M133 43 h4" stroke="#c6cdd5" stroke-width="1.6" fill="none" stroke-linecap="round"/>
  <!-- RAM slots (4 × DIMM) -->
  ${[158, 168, 178, 188].map(dimm).join('')}
  <!-- 24-pin ATX main power -->
  <rect x="219" y="46" width="17" height="80" rx="1.5" fill="#0d1116" stroke="#8b95a1" stroke-width=".7"/>${pins(221.8, 48.5, 2, 12, 6.2, 6.4, 5, 4.6, '#2b323c')}
  <g fill="#d4b24c">${pins(223.5, 50, 2, 12, 6.2, 6.4, 1.6, 1.6, '#d4b24c')}</g>
  <!-- M.2 slot with heatsink -->
  <rect x="56" y="116" width="98" height="15" rx="2" fill="url(#mbMetal)" stroke="#2b323c" stroke-width=".6"/>
  <g stroke="#6b7480" stroke-width=".5">${[70, 80, 90, 100, 110, 120, 130, 140].map(x => `<line x1="${x}" y1="118" x2="${x - 6}" y2="129"/>`).join('')}</g>
  <circle cx="159" cy="123.5" r="2.3" fill="#c8ced6" stroke="#4b5563" stroke-width=".5"/><path d="M157.6 123.5 h2.8" stroke="#4b5563" stroke-width=".5"/>
  <!-- PCIe ×16 (steel-reinforced) -->
  <rect x="24" y="146" width="154" height="11" rx="1" fill="#c3cad2" stroke="#6b7480" stroke-width=".6"/>
  <rect x="26" y="148.2" width="150" height="6.6" rx=".6" fill="#10151a"/><rect x="58" y="148.2" width="1.8" height="6.6" fill="#c3cad2"/>
  <rect x="178" y="144" width="6" height="15" rx="1" fill="#e5e7eb"/>
  <!-- PCIe ×1 and a second ×16-size slot -->
  <rect x="24" y="174" width="34" height="8" rx="1" fill="#2b323c" stroke="#56606d" stroke-width=".5"/><rect x="26" y="176.5" width="30" height="3" fill="#0d1116"/>
  <rect x="24" y="200" width="154" height="9" rx="1" fill="#2b323c" stroke="#56606d" stroke-width=".5"/><rect x="26" y="202.5" width="150" height="4" fill="#0d1116"/><rect x="58" y="202.5" width="1.6" height="4" fill="#2b323c"/>
  <!-- chipset heatsink -->
  <rect x="168" y="182" width="46" height="46" rx="4" fill="url(#mbSink)" stroke="#11161c" stroke-width=".7"/>
  <rect x="176" y="190" width="30" height="30" rx="3" fill="none" stroke="#8b97a5" stroke-width=".8"/><circle cx="191" cy="205" r="6" fill="none" stroke="#8b97a5" stroke-width=".8"/>
  <!-- SATA ports (right edge) -->
  ${[194, 207, 220, 233].map(sata).join('')}
  <!-- CMOS battery -->
  <circle cx="120" cy="252" r="12" fill="url(#mbBat)" stroke="#4b5563" stroke-width=".8"/><circle cx="120" cy="252" r="8.5" fill="none" stroke="#7b8592" stroke-width=".5"/>
  <path d="M117 252 h6 M120 249 v6" stroke="#4b5563" stroke-width=".9"/>
  <!-- audio section -->
  <path d="M4 226 H50 V300" stroke="#c9a24a" stroke-width=".6" fill="none" stroke-dasharray="2 1.5" opacity=".7"/>
  <rect x="14" y="246" width="12" height="12" rx="1" fill="#0d1116"/>
  ${caps([[34, 240, 3], [42, 240, 3], [34, 270, 3], [42, 270, 3], [12, 284, 2.4], [22, 284, 2.4]])}
  <!-- small chips -->
  <rect x="140" y="236" width="14" height="14" rx="1" fill="#0d1116"/><rect x="74" y="234" width="10" height="10" rx="1" fill="#0d1116"/><rect x="200" y="262" width="12" height="8" rx="1" fill="#0d1116"/>
  <!-- bottom-edge headers: front panel, USB -->
  <rect x="150" y="289" width="20" height="9" rx=".8" fill="#0d1116" stroke="#8b95a1" stroke-width=".5"/>${pins(151.6, 290.4, 5, 2, 3.7, 3.7, 2, 2, '#d4b24c')}
  <rect x="186" y="289" width="18" height="9" rx=".8" fill="#0d1116" stroke="#8b95a1" stroke-width=".5"/>${pins(187.6, 290.4, 5, 2, 3.2, 3.7, 1.8, 2, '#d4b24c')}
  <rect x="64" y="289" width="18" height="9" rx=".8" fill="#0d1116" stroke="#8b95a1" stroke-width=".5"/>${pins(65.6, 290.4, 5, 2, 3.2, 3.7, 1.8, 2, '#d4b24c')}
</svg>`;
  window.TQ_MOBO = svg;
})();
