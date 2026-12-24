/* Beta v1.2 interface icon set: original outline icons on a 24 × 24 grid, drawn with currentColor.
   UIC('home') returns an inline SVG; UIC('home', 18) sets the size. Section icons: UIC.sec(sectionId). */
(function () {
  const P = {
    menu: '<path d="M4 7h16M4 12h16M4 17h16"/>',
    search: '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    home: '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20h5v-6h4v6h5V9.5"/>',
    lab: '<path d="M9 3h6"/><path d="M10 3v6.5L4.6 18.2A2 2 0 0 0 6.3 21h11.4a2 2 0 0 0 1.7-2.8L14 9.5V3"/><path d="M7.5 15h9"/>',
    arcade: '<rect x="2.5" y="7" width="19" height="11" rx="5.5"/><path d="M7.5 10.5v4M5.5 12.5h4"/><circle cx="15.5" cy="11.5" r=".9" fill="currentColor"/><circle cx="17.8" cy="13.8" r=".9" fill="currentColor"/>',
    trophy: '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4"/><path d="M12 13v4M8.5 20.5h7M9.5 17h5"/>',
    award: '<circle cx="12" cy="9" r="5.5"/><path d="m8.6 13.4-1.6 7.1 5-2.5 5 2.5-1.6-7.1"/>',
    book: '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>',
    bookOpen: '<path d="M2.5 5.5C5 4 8.5 4 12 6c3.5-2 7-2 9.5-.5V19c-2.5-1.5-6-1.5-9.5.5-3.5-2-7-2-9.5-.5z"/><path d="M12 6v13.5"/>',
    swords: '<path d="m14.5 17.5 6-6V5.5h-6l-6 6"/><path d="m13 19-6-6M16 16l-4.5 4.5M8 13l-4.5 4.5M5.5 15.5l3 3M3.5 20.5l1.5-1.5"/>',
    flag: '<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>',
    sound: '<path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/>',
    mute: '<path d="M11 5 6 9H3v6h3l5 4z"/><path d="m16 9.5 5 5M21 9.5l-5 5"/>',
    music: '<path d="M9 18V5l11-2v13"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
    star: '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    flame: '<path d="M12 22c4 0 7-2.8 7-6.8 0-3.6-2.6-6.2-4.2-8.7-.6 2-1.8 3.3-3.1 3.8.3-3.1-1-6.1-3.7-8.3.2 3.5-1.8 5.9-3.4 8C3.6 11.8 5 14.3 5 15.2 5 19.2 8 22 12 22z"/>',
    download: '<path d="M12 3v12M7 10.5l5 5 5-5"/><path d="M4 17v3h16v-3"/>',
    play: '<circle cx="12" cy="12" r="9.5"/><path d="m10 8.5 5.5 3.5-5.5 3.5z" fill="currentColor"/>',
    practice: '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
    quiz: '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="m8 12.3 2.8 2.7L16.5 9"/>',
    rack: '<rect x="5" y="2.5" width="14" height="19" rx="1.5"/><path d="M5 8.5h14M5 14.5h14"/><path d="M8 5.5h0M8 11.5h0M8 17.5h0M12 5.5h4M12 11.5h4M12 17.5h4"/>',
    table: '<rect x="3" y="3.5" width="18" height="17" rx="2"/><path d="M3 9h18M3 14.5h18M9.5 9v11.5M15 9v11.5"/>',
    printer: '<path d="M7 9V3.5h10V9"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v6.5H7z"/><path d="M17.5 12h.01"/>',
    devices: '<rect x="2.5" y="4" width="13" height="10" rx="1.5"/><path d="M1.5 17h11"/><rect x="15.5" y="8" width="6.5" height="12" rx="1.5"/><path d="M18 17.5h1.5"/>',
    x: '<path d="M6 6l12 12M18 6 6 18"/>',
    check: '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    lock: '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/>',
    gear: '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 0 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.6 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 0 1 0-4h.1a1.7 1.7 0 0 0 1.6-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 0 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 0 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    path: '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.5"/>',
    target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/>',
    brain: '<path d="M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5.2A3 3 0 0 0 6 17a3 3 0 0 0 6 1V5a2.5 2.5 0 0 0-3-1z"/><path d="M15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5.2A3 3 0 0 1 18 17a3 3 0 0 1-6 1"/>',
    chart: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    users: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.8a3.5 3.5 0 0 1 0 6.4M18.5 14.5A6.5 6.5 0 0 1 21.5 20"/>',
    briefcase: '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
    chat: '<path d="M4 5h16v11H9l-5 4z"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    spark: '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    terminal: '<rect x="2.5" y="4" width="19" height="16" rx="2.5"/><path d="m7 9.5 3 2.5-3 2.5M12.5 15h4.5"/>',
    folder: '<path d="M3 6.5A1.5 1.5 0 0 1 4.5 5h4.6l2 2.5h8.4A1.5 1.5 0 0 1 21 9v9.5a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5z"/>',
    tag: '<path d="M3 12.6V4.5A1.5 1.5 0 0 1 4.5 3h8.1l8.4 8.4a1.5 1.5 0 0 1 0 2.1l-7.5 7.5a1.5 1.5 0 0 1-2.1 0z"/><circle cx="8" cy="8" r="1.6"/>',
    server: '<rect x="3.5" y="3.5" width="17" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="17" height="7" rx="1.5"/><path d="M7 7h.01M7 17h.01M11 7h6M11 17h6"/>',
    wifi: '<path d="M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9.5 9.5 0 0 1 13 0M8.8 16a4.8 4.8 0 0 1 6.4 0"/><circle cx="12" cy="19.2" r="1.1" fill="currentColor"/>',
    router: '<rect x="2.5" y="13" width="19" height="7" rx="2"/><path d="M6.5 16.5h.01M9.5 16.5h.01M12.5 16.5h.01M7 13l-1.5-6M17 13l1.5-6"/><path d="M14.5 8.5a3.5 3.5 0 0 1 0-5M17 10a7 7 0 0 0 0-8" transform="translate(-3 0)"/>',
    // section icons
    cpu: '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 2.5v3M15 2.5v3M9 18.5v3M15 18.5v3M2.5 9h3M2.5 15h3M18.5 9h3M18.5 15h3"/>',
    window: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/><circle cx="6.5" cy="6.5" r=".8" fill="currentColor"/><circle cx="9" cy="6.5" r=".8" fill="currentColor"/>',
    database: '<ellipse cx="12" cy="5.5" rx="7.5" ry="2.8"/><path d="M4.5 5.5v13c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8v-13"/><path d="M4.5 12c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8"/>',
    network: '<rect x="9" y="2.5" width="6" height="5" rx="1"/><rect x="2.5" y="16.5" width="6" height="5" rx="1"/><rect x="15.5" y="16.5" width="6" height="5" rx="1"/><path d="M12 7.5v4.5M5.5 16.5V12h13v4.5"/>',
    shield: '<path d="M12 3 4.5 6v5.5c0 4.6 3.1 8.3 7.5 9.5 4.4-1.2 7.5-4.9 7.5-9.5V6z"/><path d="m8.8 12.2 2.3 2.3 4.2-4.4"/>',
    cloud: '<path d="M7 18.5h10.5a4 4 0 0 0 .6-8 6 6 0 0 0-11.5 1.6A3.3 3.3 0 0 0 7 18.5z"/>',
    ai: '<rect x="5" y="5" width="14" height="14" rx="3"/><path d="M9.5 15 11.5 9h1l2 6M10.2 13h3.6"/><path d="M9 2.5v2.5M15 2.5v2.5M9 19v2.5M15 19v2.5M2.5 9H5M2.5 15H5M19 9h2.5M19 15h2.5"/>',
    chain: '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3A4 4 0 0 0 11 18.7l1-1"/>',
    code: '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.5 4.5l-3 15"/>',
    headset: '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13.5" width="4" height="6" rx="1.5"/><rect x="17" y="13.5" width="4" height="6" rx="1.5"/><path d="M19 19.5c0 1.2-1.5 2-4 2h-2"/>',
    rocket: '<path d="M12 15.5 8.5 12C10 6.5 14 3 20.5 3.5 21 10 17.5 14 12 15.5z"/><path d="M8.5 12H5l2.5-3.5H11M12 15.5V19l3.5-2.5V13"/><path d="M6 16.5c-1.5.5-2.5 2.5-2.5 4 1.5 0 3.5-1 4-2.5"/>',
  };
  const SEC = { hardware: 'cpu', os: 'window', storage: 'database', network: 'network', security: 'shield', cloud: 'cloud', ai: 'ai', crypto: 'chain', coding: 'code', helpdesk: 'headset', career: 'briefcase', servers: 'server' };
  const UIC = (n, s) => `<svg class="uic" width="${s || 20}" height="${s || 20}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${P[n] || P.spark}</svg>`;
  UIC.sec = (id, s) => UIC(SEC[id] || 'spark', s);
  UIC.has = n => !!P[n];
  // Brand mark: a terminal prompt in a rounded square (replaces the cartoon robot in the top bar and start screen)
  UIC.logo = (s) => `<svg class="tq-logo" width="${s || 34}" height="${s || 34}" viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="tqLg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3B82F6"/><stop offset="1" stop-color="#1E3A8A"/></linearGradient></defs><rect width="40" height="40" rx="11" fill="url(#tqLg)"/><path d="m11 14 6 6-6 6" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M20 27h9" stroke="#5EEAD4" stroke-width="3" stroke-linecap="round"/></svg>`;
  // Profile avatars: color + initials (no cartoon animals). Old emoji avatars map to a color.
  const AVC = { a1: ['#2563EB', '#1E3A8A'], a2: ['#0EA5E9', '#0369A1'], a3: ['#14B8A6', '#0F766E'], a4: ['#22C55E', '#15803D'], a5: ['#84CC16', '#4D7C0F'], a6: ['#F59E0B', '#B45309'], a7: ['#F97316', '#C2410C'], a8: ['#EF4444', '#B91C1C'], a9: ['#EC4899', '#BE185D'], a10: ['#A855F7', '#7E22CE'], a11: ['#6366F1', '#4338CA'], a12: ['#64748B', '#334155'] };
  const OLD = ['🤖', '🦊', '🐼', '🐱', '🐸', '🦄', '🐧', '👾', '🦖', '🐙', '🦉', '🚀'];
  UIC.avKeys = Object.keys(AVC);
  UIC.avGrad = k => { const [c1, c2] = AVC[UIC.avKey(k)]; return `linear-gradient(145deg,${c1},${c2})`; };
  UIC.avKey = a => { a = String(a || '').split(':')[0]; return AVC[a] ? a : (OLD.indexOf(a) >= 0 ? 'a' + (OLD.indexOf(a) + 1) : 'a1'); };
  UIC.initials = name => { const w = String(name || '').trim().split(/\s+/).filter(Boolean); if (!w.length) return ''; return (w[0][0] + (w.length > 1 ? w[w.length - 1][0] : '')).toUpperCase(); };
  UIC.avatar = (a, name, s) => { const [c1, c2] = AVC[UIC.avKey(a)]; const fp = UIC.avParts ? UIC.avParts(a) : {}; if (fp.f) { const px = s || 36; return `<span class="tq-av tq-avf" style="width:${px}px;height:${px}px;background:linear-gradient(145deg,${c1},${c2})" aria-hidden="true">${UIC.avFace(fp.f, fp.t, px)}</span>`; } const ini = UIC.initials(name); const px = s || 36; return `<span class="tq-av" style="width:${px}px;height:${px}px;font-size:${Math.round(px * .4)}px;background:linear-gradient(145deg,${c1},${c2})" aria-hidden="true">${ini || `<svg width="${Math.round(px * .58)}" height="${Math.round(px * .58)}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="8.5" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>`}</span>`; };
  // v17 character avatars: original line-art faces drawn on the profile color. Stored as "a3:face" or "a3:face:tone" in S.avatar.
  const SKIN = ['#FBE3CF', '#F3CFA6', '#E5B48A', '#C68B5C', '#A0653D', '#764628', '#4B2E1E'];
  const Y = '#FFD54A', YS = '#B7791F', K = '#1F2937';
  const yel = `<circle cx="24" cy="25" r="16" fill="${Y}" stroke="${YS}" stroke-width="1.4"/>`;
  const eyes = (y = 22) => `<ellipse cx="18.5" cy="${y}" rx="2" ry="2.6" fill="${K}"/><ellipse cx="29.5" cy="${y}" rx="2" ry="2.6" fill="${K}"/>`;
  const body = (c, extra = '') => `<path d="M9 48c1-9 7-13 15-13s14 4 15 13z" fill="${c}"/>${extra}`;
  const head = t => `<path d="M21 28h6v7.5q-3 1.5-6 0z" fill="${t}"/><path d="M21 30.5q3 1.6 6 0" fill="none" stroke="#000" stroke-opacity=".12" stroke-width="1.2"/><circle cx="24" cy="22" r="9" fill="${t}"/>`;
  const pface = (glasses) => `<circle cx="20.6" cy="22.4" r="1.15" fill="${K}"/><circle cx="27.4" cy="22.4" r="1.15" fill="${K}"/><path d="M21.3 26.3q2.7 1.6 5.4 0" fill="none" stroke="${K}" stroke-width="1.2" stroke-linecap="round"/>${glasses ? `<g fill="none" stroke="${K}" stroke-width="1.1"><circle cx="20.6" cy="22.4" r="2.7"/><circle cx="27.4" cy="22.4" r="2.7"/><path d="M23.3 22.4h1.4"/></g>` : ''}`;
  const FACES = {
    // ---- fun ----
    grin: () => yel + eyes() + `<path d="M15.5 27.5h17q-1 7.5-8.5 7.5t-8.5-7.5z" fill="#fff" stroke="${K}" stroke-width="1.3" stroke-linejoin="round"/><path d="M16 30.5h16" stroke="${K}" stroke-width=".9"/>`,
    wink: () => yel + `<ellipse cx="18.5" cy="22" rx="2" ry="2.6" fill="${K}"/><path d="M27 22.5q2.5-2.4 5 0" fill="none" stroke="${K}" stroke-width="1.6" stroke-linecap="round"/><path d="M17 29q7 6 14 0" fill="none" stroke="${K}" stroke-width="1.7" stroke-linecap="round"/><circle cx="15" cy="27" r="2" fill="#F87171" opacity=".45"/><circle cx="33" cy="27" r="2" fill="#F87171" opacity=".45"/>`,
    shades: () => yel + `<path d="M12 20.5h24" stroke="${K}" stroke-width="1.5"/><path d="M13 20.5h9.5q0 6-4.8 6T13 20.5zM25.5 20.5H35q0 6-4.8 6t-4.7-6z" fill="${K}"/><path d="M15 21.5l2.5 0" stroke="#fff" stroke-width="1" opacity=".6"/><path d="M19 31q5 2.6 10-1" fill="none" stroke="${K}" stroke-width="1.7" stroke-linecap="round"/>`,
    tongue: () => yel + eyes(21.5) + `<path d="M16 28h16q-1.5 6-8 6t-8-6z" fill="#7F1D1D"/><path d="M20.5 31.5q3.5-1.5 7 0v3.5q0 3.5-3.5 3.5t-3.5-3.5z" fill="#F472B6" stroke="#BE185D" stroke-width=".8"/>`,
    lol: () => yel + `<path d="M15.5 22q3-3 6 0M26.5 22q3-3 6 0" fill="none" stroke="${K}" stroke-width="1.7" stroke-linecap="round"/><path d="M15 26.5h18q-1 8.5-9 8.5t-9-8.5z" fill="#7F1D1D"/><path d="M16 26.5h16v2.2H16z" fill="#fff"/><path d="M11.5 23.5q-2.5 4 0 5.5 2.5-1.5 0-5.5zM36.5 23.5q-2.5 4 0 5.5 2.5-1.5 0-5.5z" fill="#60A5FA"/>`,
    party: () => yel + eyes(24) + `<path d="M18 30q6 5 12 0" fill="none" stroke="${K}" stroke-width="1.7" stroke-linecap="round"/><path d="M18 13.5L24 4.5l6 9z" fill="#A855F7" stroke="#6B21A8" stroke-width="1"/><path d="M20 10.5h8M22 7.5h4" stroke="#FDE047" stroke-width="1.5"/><circle cx="24" cy="4.5" r="1.8" fill="#F472B6"/><circle cx="9" cy="12" r="1.3" fill="#FDE047"/><circle cx="40" cy="15" r="1.3" fill="#22D3EE"/><rect x="38" y="6" width="2.4" height="2.4" fill="#F472B6" transform="rotate(25 39 7)"/>`,
    nerd: () => yel + `<g fill="#fff" stroke="${K}" stroke-width="1.5"><circle cx="18.5" cy="22" r="4.6"/><circle cx="29.5" cy="22" r="4.6"/></g><path d="M23.1 22h1.8M9 21l4.9 1M39 21l-4.9 1" stroke="${K}" stroke-width="1.5"/><circle cx="18.5" cy="22.5" r="1.7" fill="${K}"/><circle cx="29.5" cy="22.5" r="1.7" fill="${K}"/><path d="M18 29.5q6 4.5 12 0" fill="none" stroke="${K}" stroke-width="1.7" stroke-linecap="round"/><path d="M22 30.9h4v3h-4z" fill="#fff" stroke="${K}" stroke-width=".9"/>`,
    robot: () => `<path d="M24 5v5" stroke="#CBD5E1" stroke-width="2"/><circle cx="24" cy="4.5" r="2.4" fill="#F87171"/><rect x="10" y="10" width="28" height="25" rx="7" fill="#E2E8F0" stroke="#64748B" stroke-width="1.4"/><rect x="7" y="19" width="3" height="8" rx="1.5" fill="#94A3B8"/><rect x="38" y="19" width="3" height="8" rx="1.5" fill="#94A3B8"/><rect x="14.5" y="16" width="8" height="7" rx="2" fill="#0F172A"/><rect x="25.5" y="16" width="8" height="7" rx="2" fill="#0F172A"/><circle cx="18.5" cy="19.5" r="2" fill="#22D3EE"/><circle cx="29.5" cy="19.5" r="2" fill="#22D3EE"/><rect x="16" y="27" width="16" height="4" rx="2" fill="#0F172A"/><path d="M20 27v4M24 27v4M28 27v4" stroke="#22D3EE" stroke-width="1"/>` + body('#94A3B8'),
    alien: () => `<path d="M24 6c9 0 14 6 14 14 0 9-8 17-14 17S10 29 10 20c0-8 5-14 14-14z" fill="#86EFAC" stroke="#15803D" stroke-width="1.4"/><path d="M14 19.5q4-1.5 7.5 3.5-1 4.5-4.5 3.5t-3-7zM34 19.5q-4-1.5-7.5 3.5 1 4.5 4.5 3.5t3-7z" fill="#0F172A"/><circle cx="17.5" cy="21.5" r="1" fill="#fff"/><circle cx="30.5" cy="21.5" r="1" fill="#fff"/><path d="M21.5 31q2.5 1.2 5 0" fill="none" stroke="#14532D" stroke-width="1.4" stroke-linecap="round"/>`,
    ghost: () => `<path d="M11 40V22a13 13 0 0 1 26 0v18l-4.3-3.5-4.4 3.5-4.3-3.5-4.3 3.5-4.4-3.5z" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.4" stroke-linejoin="round"/><ellipse cx="19.5" cy="21" rx="2.3" ry="3.2" fill="${K}"/><ellipse cx="28.5" cy="21" rx="2.3" ry="3.2" fill="${K}"/><ellipse cx="24" cy="29" rx="2.6" ry="3.2" fill="${K}"/><circle cx="16" cy="26" r="1.8" fill="#F9A8D4" opacity=".7"/><circle cx="32" cy="26" r="1.8" fill="#F9A8D4" opacity=".7"/>`,
    cat: () => `<path d="M10 10l7 6M38 10l-7 6" stroke="none"/><path d="M10 9l8.5 6.5L13 22zM38 9l-8.5 6.5L35 22z" fill="#FB923C" stroke="#C2410C" stroke-width="1.3" stroke-linejoin="round"/><path d="M12.5 13l3 3-2 3zM35.5 13l-3 3 2 3z" fill="#FBCFE8"/><ellipse cx="24" cy="26" rx="14" ry="12" fill="#FB923C" stroke="#C2410C" stroke-width="1.3"/><ellipse cx="18.5" cy="24" rx="2" ry="2.8" fill="#14532D"/><ellipse cx="29.5" cy="24" rx="2" ry="2.8" fill="#14532D"/><path d="M22.5 28.5h3L24 30z" fill="#F472B6"/><path d="M24 30q-1.5 2.5-3.5 1.5M24 30q1.5 2.5 3.5 1.5M8 27l7 .5M8 31l7-1M40 27l-7 .5M40 31l-7-1" fill="none" stroke="#7C2D12" stroke-width="1" stroke-linecap="round"/>`,
    dino: () => `<path d="M14 13l3-5 3 4 4-5 4 5 3-4 3 5" fill="#16A34A" stroke="#14532D" stroke-width="1" stroke-linejoin="round"/><ellipse cx="24" cy="24" rx="15" ry="13" fill="#4ADE80" stroke="#15803D" stroke-width="1.4"/><circle cx="18" cy="20" r="3.2" fill="#fff"/><circle cx="30" cy="20" r="3.2" fill="#fff"/><circle cx="18.6" cy="20.4" r="1.6" fill="${K}"/><circle cx="30.6" cy="20.4" r="1.6" fill="${K}"/><path d="M13.5 27q10.5 8 21 0" fill="#fff" stroke="#14532D" stroke-width="1.4"/><path d="M17 28.5l1.5 2 1.5-1.4 1.5 1.8 1.5-1.4 1.5 1.8 1.5-1.4 1.5 1.8 1.5-1.4 1.5 2" fill="none" stroke="#14532D" stroke-width=".9"/><circle cx="21" cy="25" r=".8" fill="#14532D"/><circle cx="27" cy="25" r=".8" fill="#14532D"/>`,
    // ---- serious ----
    short: t => body('#1E293B') + head(t) + `<path d="M15 21q0-9.5 9-9.5t9 9.5q-2.5-4.5-9-4.5t-9 4.5z" fill="#2B1E16"/>` + pface(),
    long: t => `<path d="M13.5 22q0-11 10.5-11t10.5 11v13h-21z" fill="#5A3A22"/>` + body('#0F766E') + head(t) + `<path d="M15 21.5q1-8.5 9-8.5t9 8.5q-4-1-6.5-5-4 4.5-11.5 5z" fill="#5A3A22"/>` + pface(),
    curly: t => body('#7C2D12') + head(t) + `<g fill="#1F1A17"><circle cx="16" cy="17" r="3.4"/><circle cx="19.5" cy="13.5" r="3.4"/><circle cx="24" cy="12.2" r="3.4"/><circle cx="28.5" cy="13.5" r="3.4"/><circle cx="32" cy="17" r="3.4"/><circle cx="14.8" cy="21" r="2.6"/><circle cx="33.2" cy="21" r="2.6"/></g>` + pface(),
    bun: t => body('#4338CA') + `<circle cx="24" cy="10" r="4.4" fill="#6B4A2E"/>` + head(t) + `<path d="M15 21q0-9 9-9t9 9q-3-5-9-5t-9 5z" fill="#6B4A2E"/>` + pface(),
    braids: t => `<path d="M14.5 22v15q0 2 2 2t2-2V24zM33.5 22v15q0 2-2 2t-2-2V24z" fill="#1F1A17"/><path d="M14.6 27h3.8M14.6 31h3.8M14.6 35h3.8M29.6 27h3.8M29.6 31h3.8M29.6 35h3.8" stroke="#3F3A36" stroke-width=".8"/>` + body('#BE185D') + head(t) + `<path d="M15 21.5q0-9.5 9-9.5t9 9.5q-4.5-2.5-9-6-4.5 3.5-9 6z" fill="#1F1A17"/>` + pface(),
    beard: t => body('#334155') + head(t) + `<path d="M15 21q0-9.5 9-9.5t9 9.5q-2.5-4.5-9-4.5t-9 4.5z" fill="#3B2A20"/><path d="M15.2 23q.3 8.8 8.8 8.8t8.8-8.8q-1.5 3-3.5 3.3-1.8-1.5-5.3-1.5t-5.3 1.5q-2-.3-3.5-3.3z" fill="#3B2A20"/><circle cx="20.6" cy="22" r="1.15" fill="${K}"/><circle cx="27.4" cy="22" r="1.15" fill="${K}"/><path d="M22 27.3q2 1 4 0" fill="none" stroke="#F3E8DD" stroke-width="1" stroke-linecap="round"/>`,
    scarf: t => body('#0E7490') + `<path d="M12.5 24q0-13.5 11.5-13.5T35.5 24q0 9-4 12.5-3.5 2.5-7.5 2.5t-7.5-2.5q-4-3.5-4-12.5z" fill="#7C3AED"/><path d="M16.5 23q0-7.8 7.5-7.8t7.5 7.8-7.5 9.3-7.5-9.3z" fill="${t}"/>` + pface(),
    glasses: t => body('#475569', `<path d="M21 35l3 4 3-4" fill="#fff"/>`) + head(t) + `<path d="M15 20.5q.5-9 9-9t9 9l-1.5-.3q-1-5.2-7.5-5.2-4.5 0-9 5.5z" fill="#111827"/>` + pface(true),
    headset: t => body('#2563EB') + head(t) + `<path d="M15 21q0-9.5 9-9.5t9 9.5q-2.5-4.5-9-4.5t-9 4.5z" fill="#2B1E16"/><path d="M13.5 23a10.5 10.5 0 0 1 21 0" fill="none" stroke="#111827" stroke-width="2"/><rect x="11.5" y="20.5" width="4" height="7" rx="2" fill="#111827"/><rect x="32.5" y="20.5" width="4" height="7" rx="2" fill="#111827"/><path d="M14 27q1 5 7.5 5" fill="none" stroke="#111827" stroke-width="1.5"/><circle cx="22" cy="32" r="1.6" fill="#111827"/>` + pface(),
    hardhat: t => body('#EA580C', `<path d="M13 40h22M12 44h24" stroke="#FDE047" stroke-width="1.8"/>`) + head(t) + `<path d="M13.5 19.5q0-9.5 10.5-9.5t10.5 9.5z" fill="#FACC15" stroke="#A16207" stroke-width="1"/><path d="M11 19.5h26v2.6H11z" fill="#EAB308" stroke="#A16207" stroke-width="1"/><path d="M24 10v9.5" stroke="#A16207" stroke-width="1.2"/>` + pface(),
    hoodie: t => `<path d="M9 48c1-9 6-13 15-13s14 4 15 13z" fill="#1F2937"/><path d="M12 25q0-15 12-15t12 15q0 9-4 11H16q-4-2-4-11z" fill="#374151"/><circle cx="24" cy="23" r="8.6" fill="${t}"/><path d="M16 21q.5-8 8-8t8 8q-3-3.5-8-3.5t-8 3.5z" fill="#111827"/><path d="M21 37v6M27 37v6" stroke="#9CA3AF" stroke-width="1.2" stroke-linecap="round"/><path d="M20.5 40.5l2-1.5-2-1.5M25 41h3" fill="none" stroke="#22D3EE" stroke-width="1"/><circle cx="20.6" cy="23.4" r="1.15" fill="${K}"/><circle cx="27.4" cy="23.4" r="1.15" fill="${K}"/><path d="M21.3 27.3q2.7 1.6 5.4 0" fill="none" stroke="${K}" stroke-width="1.2" stroke-linecap="round"/>`,
    tie: t => body('#1E3A8A', `<path d="M19.5 35l4.5 4 4.5-4z" fill="#fff"/><path d="M24 38.5l-1.6 1.8 1.6 7.7 1.6-7.7z" fill="#DC2626"/>`) + head(t) + `<path d="M15 21.5q0-10 9.5-10 8.5 0 8.5 9-3.5-3.5-12-4-3.5 1-6 5z" fill="#4B5563"/>` + pface(),
    afro: t => body('#B45309') + `<circle cx="24" cy="17.5" r="13" fill="#1F1712"/>` + head(t) + `<path d="M15.2 20q.6-6 8.8-6t8.8 6q-3.5-2-8.8-2t-8.8 2z" fill="#1F1712"/>` + pface(),
    locs: t => body('#15803D') + `<g stroke="#2A1D15" stroke-width="3" stroke-linecap="round"><path d="M15 18v19M18 15.5v22M30 15.5v22M33 18v19"/></g>` + head(t) + `<path d="M15 21q0-10 9-10t9 10q-3-5-9-5t-9 5z" fill="#2A1D15"/><path d="M19 13.5v3M22.5 12.5v3M25.5 12.5v3M29 13.5v3" stroke="#3D2A1E" stroke-width="1"/>` + pface(),
    fade: t => body('#DC2626') + head(t) + `<path d="M15.4 20.5v-8q0-2 2-2h13.2q2 0 2 2v8q-3-3.6-8.6-3.6t-8.6 3.6z" fill="#1A1410"/><path d="M15.4 17.5q.2 2.5.6 3.6M32.6 17.5q-.2 2.5-.6 3.6" stroke="#6B5444" stroke-width="1.6"/>` + pface(),
    puffs: t => body('#7C3AED') + `<circle cx="13.5" cy="11.5" r="5.2" fill="#1F1712"/><circle cx="34.5" cy="11.5" r="5.2" fill="#1F1712"/>` + head(t) + `<path d="M15 21q0-9.5 9-9.5t9 9.5q-3-5-9-5t-9 5z" fill="#1F1712"/>` + pface(),
    bangs: t => `<path d="M14 22q0-11 10-11t10 11v9.5H14z" fill="#111111"/>` + body('#DB2777') + head(t) + `<path d="M15 19.6q0-8.6 9-8.6t9 8.6z" fill="#111111"/>` + pface(),
    sidepart: t => body('#0F766E') + head(t) + `<path d="M15 21q-.6-9.8 9-9.8t9 9.8q-1.4-4.2-3.6-5.6-5.4 2.2-14.4 5.6z" fill="#111111"/><path d="M28.5 12.2q.8 1.8.9 3.2" stroke="#3F3F46" stroke-width=".9"/>` + pface(),
    wavy: t => `<path d="M13.5 22q0-11 10.5-11t10.5 11q1.2 3-.4 5.6 1.6 3 0 6 1 2-1 3.6H15.4q-2-1.6-1-3.6-1.6-3 0-6-1.6-2.6-.9-5.6z" fill="#3A2416"/>` + body('#F59E0B') + head(t) + `<path d="M15 21.5q1-8.5 9-8.5t9 8.5q-4-1-6.5-5-4 4.5-11.5 5z" fill="#3A2416"/><circle cx="15" cy="26" r="1.6" fill="none" stroke="#EAB308" stroke-width="1"/><circle cx="33" cy="26" r="1.6" fill="none" stroke="#EAB308" stroke-width="1"/>` + pface(),
    goatee: t => body('#16A34A') + head(t) + `<path d="M15 21q0-10 9-10t9 10q-1.6-3-3.4-3.6-1.8 1.4-3.6 0-1.8 1.4-3.6 0-1.8 1.4-3.6 0Q16.6 18 15 21z" fill="#2B1B12"/><circle cx="20.6" cy="22" r="1.15" fill="${K}"/><circle cx="27.4" cy="22" r="1.15" fill="${K}"/><path d="M20.4 26.2q3.6-1.8 7.2 0-3.6 1-7.2 0z" fill="#2B1B12"/><path d="M22 28.2q2 .9 4 0" fill="none" stroke="${K}" stroke-width="1" stroke-linecap="round"/><path d="M22.3 29.6h3.4l-.6 2.4h-2.2z" fill="#2B1B12"/>`,
    turban: t => body('#1D4ED8') + head(t) + `<path d="M15.2 23q.3 8.8 8.8 8.8t8.8-8.8q-1.5 3-3.5 3.3-1.8-1.5-5.3-1.5t-5.3 1.5q-2-.3-3.5-3.3z" fill="#1F1712"/><path d="M14.4 21q-.6-11.5 9.6-11.5T33.6 21q-4.6-3.2-9.6-3.2T14.4 21z" fill="#F97316"/><path d="M16 17q5-6 13-4.5M17.5 19q5-5 12.5-4.8" fill="none" stroke="#C2410C" stroke-width="1"/><circle cx="20.6" cy="22" r="1.15" fill="${K}"/><circle cx="27.4" cy="22" r="1.15" fill="${K}"/><path d="M22 27.3q2 1 4 0" fill="none" stroke="#F3E8DD" stroke-width="1" stroke-linecap="round"/>`,
  };
  UIC.faces = { fun: ['grin', 'wink', 'shades', 'tongue', 'lol', 'party', 'nerd', 'robot', 'alien', 'ghost', 'cat', 'dino'], pro: ['afro', 'bangs', 'wavy', 'fade', 'sidepart', 'goatee', 'locs', 'puffs', 'braids', 'curly', 'scarf', 'turban', 'short', 'long', 'bun', 'beard', 'glasses', 'headset', 'hardhat', 'hoodie', 'tie'] };
  // default skin tone per person, so the grid shows people of many backgrounds (each can be changed)
  UIC.faceTone = { afro: 5, bangs: 1, wavy: 3, fade: 6, sidepart: 1, goatee: 3, locs: 5, puffs: 4, braids: 6, curly: 4, scarf: 3, turban: 4, short: 0, long: 2, bun: 1, beard: 3, glasses: 5, headset: 2, hardhat: 4, hoodie: 1, tie: 6 };
  UIC.skins = SKIN;
  UIC.avParts = a => { const p = String(a || '').split(':'); const f = FACES[p[1]] ? p[1] : ''; const n = parseInt(p[2], 10); return { c: UIC.avKey(p[0]), f, t: Math.min(SKIN.length - 1, Math.max(0, isNaN(n) ? (UIC.faceTone[f] ?? 1) : n)) }; };
  UIC.avMake = (c, f, t) => c + (f ? ':' + f + (UIC.faces.pro.includes(f) ? ':' + t : '') : '');
  UIC.avFace = (key, tone, px) => `<svg class="tq-avsvg" width="${px}" height="${px}" viewBox="0 0 48 48" aria-hidden="true">${FACES[key](SKIN[tone == null ? 1 : tone])}</svg>`;
  UIC.P = P;
  window.UIC = UIC;
})();
