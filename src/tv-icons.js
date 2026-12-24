/* Beta v1.2 video art: every emoji used in TechQuest TV scenes is drawn as an original line icon
   on a soft tile (24 x 24 grid, stroke only), so the videos look like clean explainer diagrams.
   TVICON(grapheme, size) returns SVG markup centered on 0,0, or null if the grapheme is not an emoji.
   TVTEXT(str) tidies emoji out of captions and labels drawn as SVG text. */
(function () {
  const U = (window.UIC && UIC.P) || {};
  // Extra line icons for the videos (original drawings)
  const P = Object.assign({}, U, {
    laptop: '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
    monitor: '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16v4"/>',
    phone: '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    box: '<path d="M3.5 7.5 12 3l8.5 4.5v9L12 21l-8.5-4.5z"/><path d="M3.5 7.5 12 12l8.5-4.5M12 12v9"/><path d="m7.8 5.2 8.5 4.6"/>',
    file: '<path d="M6 2.5h8l5 5v14H6z"/><path d="M14 2.5v5h5M9 12.5h7M9 16h7"/>',
    plug: '<path d="M9 2.5v5M15 2.5v5"/><path d="M6.5 7.5h11V11a5.5 5.5 0 0 1-11 0z"/><path d="M12 16.5v5"/>',
    unlock: '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8.5 10.5V7a3.5 3.5 0 0 1 6.8-1.2"/>',
    globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.5 3.8 5.5 3.8 9s-1.2 6.5-3.8 9c-2.6-2.5-3.8-5.5-3.8-9S9.4 5.5 12 3z"/>',
    bolt: '<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6z"/>',
    printer: '<path d="M7 8V3h10v5"/><rect x="3" y="8" width="18" height="8" rx="2"/><path d="M7 13h10v8H7z"/>',
    ban: '<circle cx="12" cy="12" r="9"/><path d="m5.6 5.6 12.8 12.8"/>',
    wall: '<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 9.3h18M3 14.7h18M9 4v5.3M15 4v5.3M6 9.3v5.4M12 9.3v5.4M18 9.3v5.4M9 14.7V20M15 14.7V20"/>',
    mail: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/>',
    key: '<circle cx="7.5" cy="15.5" r="4"/><path d="m10.5 12.5 9-9M16 7l2.5 2.5M14 9l2 2"/>',
    hash: '<path d="M4 9h16M4 15h16M10 4 8 20M16 4l-2 16"/>',
    search: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/>',
    toolbox: '<rect x="3" y="8" width="18" height="12" rx="2"/><path d="M9 8V5.5h6V8M3 13h18M10 13v2h4v-2"/>',
    building: '<path d="M4 21V4h10v17M14 9h6v12"/><path d="M2.5 21h19M7.5 8h3M7.5 12h3M7.5 16h3M17 13h0M17 17h0"/>',
    clipboard: '<rect x="5" y="4" width="14" height="17.5" rx="2"/><path d="M9 4V2.5h6V4M8.5 10h7M8.5 14h7M8.5 18h4"/>',
    penguin: '<path d="M12 2.5c-2.6 0-4 2.2-4 5 0 1.7-.6 2.8-1.6 4.3C5 13.9 4.5 16 5.2 18c.8 2.2 3.6 3.5 6.8 3.5s6-1.3 6.8-3.5c.7-2-.2-4.1-1.6-6.2-1-1.5-1.2-2.6-1.2-4.3 0-2.8-1.4-5-4-5z"/><path d="M9.3 13.5c.5 2.5 1.4 4 2.7 4s2.2-1.5 2.7-4"/><circle cx="10.5" cy="7" r=".6" fill="currentColor"/><circle cx="13.5" cy="7" r=".6" fill="currentColor"/><path d="m11 9 1 .8 1-.8"/>',
    edit: '<path d="M4 20h4L19.5 8.5a2.1 2.1 0 0 0-3-3L5 17v3z"/><path d="m14.5 7.5 3 3"/>',
    keyboard: '<rect x="2.5" y="6" width="19" height="12" rx="2"/><path d="M6 10h0M9 10h0M12 10h0M15 10h0M18 10h0M6 14h0M18 14h0M9 14h6"/>',
    robot: '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4.5V8M9.5 12.5h0M14.5 12.5h0M9.5 16h5M3 12.5v3M21 12.5v3"/><circle cx="12" cy="3.5" r="1"/>',
    refresh: '<path d="M20 11a8 8 0 0 0-14.3-4.9L4 8"/><path d="M4 3.5V8h4.5"/><path d="M4 13a8 8 0 0 0 14.3 4.9L20 16"/><path d="M20 20.5V16h-4.5"/>',
    warn: '<path d="M12 3.5 2.5 20h19z"/><path d="M12 10v4.5M12 17.5h0"/>',
    bulb: '<path d="M9 17.5h6M10 21h4"/><path d="M8.5 14.5c-1.8-1.3-3-3.3-3-5.5a6.5 6.5 0 0 1 13 0c0 2.2-1.2 4.2-3 5.5v3h-7z"/>',
    door: '<path d="M6 21V3h12v18M3.5 21h17"/><circle cx="15" cy="12" r=".9" fill="currentColor"/>',
    receipt: '<path d="M5 2.5h14v19l-2.3-1.5-2.4 1.5-2.3-1.5-2.3 1.5-2.4-1.5L5 21.5z"/><path d="M8.5 7.5h7M8.5 11h7M8.5 14.5h4"/>',
    virus: '<circle cx="12" cy="12" r="5"/><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.9 2.9M15.5 15.5l2.9 2.9M5.6 18.4l2.9-2.9M15.5 8.5l2.9-2.9"/>',
    idcard: '<rect x="2.5" y="5" width="19" height="14" rx="2"/><circle cx="8.5" cy="11" r="2.2"/><path d="M5.5 16c.6-1.6 1.7-2.4 3-2.4s2.4.8 3 2.4M14 10h4.5M14 13.5h4.5"/>',
    puzzle: '<path d="M4 7.5h4a2 2 0 1 1 4 0h4v4a2 2 0 1 1 0 4V20H4v-4.5a2 2 0 1 0 0-4z"/>',
    wrench: '<path d="M14.5 4a5 5 0 0 0-5.7 6.6L3 16.4a1.9 1.9 0 0 0 2.7 2.7l5.8-5.8A5 5 0 0 0 18 7.5l-3 3-3-.5-.5-3 3-3z"/>',
    battery: '<rect x="2.5" y="7" width="17" height="10" rx="2"/><path d="M22 10.5v3M6 10.5v3M9.5 10.5v3"/>',
    apple: '<path d="M12 7.5c-1.5-1-4-1.3-5.6.3C4.5 9.7 4.8 13.6 6.5 16.8 7.7 19 9.2 20.6 10.7 20c.6-.2 1-.4 1.3-.4s.7.2 1.3.4c1.5.6 3-1 4.2-3.2 1.7-3.2 2-7.1.1-9-1.6-1.6-4.1-1.3-5.6-.3z"/><path d="M12 7.5c0-2 .8-3.7 2.8-4.5"/>',
    smile: '<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5c.9 1.3 2.1 2 3.5 2s2.6-.7 3.5-2M9 9.5h0M15 9.5h0"/>',
    timer: '<circle cx="12" cy="13.5" r="7.5"/><path d="M12 13.5V9.5M9.5 2.5h5M12 2.5V6M18.5 6.5l1.5-1.5"/>',
    cabinet: '<rect x="4.5" y="3" width="15" height="18" rx="1.5"/><path d="M4.5 12h15M10 7.5h4M10 16.5h4"/>',
    person: '<circle cx="12" cy="8" r="4"/><path d="M4.5 21a7.5 7.5 0 0 1 15 0"/>',
    dev: '<circle cx="12" cy="6.5" r="3.2"/><path d="M6 14.5a6 6 0 0 1 12 0"/><rect x="5" y="15" width="14" height="6" rx="1"/>',
    spy: '<path d="M4 10h16M7.5 10l1.3-5.5h6.4L16.5 10"/><circle cx="8.5" cy="15.5" r="2.7"/><circle cx="15.5" cy="15.5" r="2.7"/><path d="M11.2 15.5h1.6"/>',
    handset: '<path d="M5 3.5h3.5l1.7 4.5-2.2 1.4a11 11 0 0 0 6.6 6.6l1.4-2.2 4.5 1.7V19a2 2 0 0 1-2 2A16.5 16.5 0 0 1 3 5.5a2 2 0 0 1 2-2z"/>',
    hand: '<path d="M8 13V5.5a1.5 1.5 0 0 1 3 0V11M11 10V4a1.5 1.5 0 0 1 3 0v7M14 10.5V5.5a1.5 1.5 0 0 1 3 0V14c0 4-2.5 7-6.5 7-2.6 0-4.2-1.4-5.5-3.6L3.3 14.5a1.5 1.5 0 0 1 2.6-1.5L8 16"/>',
    siren: '<path d="M6 18v-6a6 6 0 0 1 12 0v6"/><path d="M3.5 21h17v-3h-17zM12 2.5V4M4.5 5l1 1M19.5 5l-1 1"/>',
    shuffle: '<path d="M3 7h3.5c4.5 0 6.5 10 11 10H21M3 17h3.5c1.6 0 2.8-1.2 3.8-2.8M14 9.8C15 8.2 16.2 7 17.5 7H21M18.5 4.5 21 7l-2.5 2.5M18.5 14.5 21 17l-2.5 2.5"/>',
    mouse: '<rect x="6.5" y="3" width="11" height="18" rx="5.5"/><path d="M12 7v3.5"/>',
    video: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m10 9.5 4.5 2.5-4.5 2.5z"/>',
    camera: '<path d="M3 8h4l1.5-2.5h7L17 8h4v11H3z"/><circle cx="12" cy="13" r="3.5"/>',
    compass: '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    map: '<path d="M3 6l6-2.5 6 2.5 6-2.5v14.5l-6 2.5-6-2.5-6 2.5z"/><path d="M9 3.5v14.5M15 6v14.5"/>',
    burst: '<path d="m12 2.5 1.8 5.2 5.2-2-2.4 5 4.9 2.6-5.3 1.4 1 5.5-4.7-3.2L8 20.6l.6-5.6L3.4 13l5-2.3-2.1-5 5.2 1.9z"/>',
    hook: '<path d="M15 2.5V14a5.5 5.5 0 0 1-11 0v-1.5l3.5 2.5"/><circle cx="15" cy="2.5" r="1"/>',
    trash: '<path d="M4 6.5h16M9.5 6.5V4h5v2.5M6 6.5l1 14.5h10l1-14.5M10 10.5v6.5M14 10.5v6.5"/>',
    cat: '<path d="M5 20v-8.5L4 4l4.5 3.5h7L20 4l-1 7.5V20z"/><path d="M9.5 12.5h0M14.5 12.5h0M11 16h2"/>',
    dog: '<path d="M7 8.5C7 6 9 4.5 12 4.5S17 6 17 8.5V15c0 3-2.2 5.5-5 5.5S7 18 7 15z"/><path d="M7 8.5 3.5 6v6.5L7 13M17 8.5 20.5 6v6.5L17 13"/><path d="M10 11h0M14 11h0M11 15.5h2"/>',
    bug: '<rect x="7" y="7" width="10" height="13" rx="5"/><path d="M12 7v13M9 4.5l1.5 2.5M15 4.5 13.5 7M3.5 10.5H7M3.5 15H7M17 10.5h3.5M17 15h3.5"/>',
    extinguisher: '<path d="M9 8.5h5a2 2 0 0 1 2 2V21H7V10.5a2 2 0 0 1 2-2z"/><path d="M11.5 8.5V5.5M9 4h5l3-1.5"/>',
    mic: '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.5 21h7"/>',
    buoy: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="m5.6 5.6 3.6 3.6M14.8 14.8l3.6 3.6M18.4 5.6l-3.6 3.6M9.2 14.8l-3.6 3.6"/>',
    coin: '<circle cx="12" cy="12" r="9"/><path d="M14.8 9c-.5-1-1.5-1.5-2.8-1.5-1.7 0-2.8.9-2.8 2.1 0 2.9 5.8 1.6 5.8 4.6 0 1.3-1.2 2.3-3 2.3-1.4 0-2.5-.6-3-1.6M12 5.5v2M12 16.5v2"/>',
    bank: '<path d="M3 9.5 12 4l9 5.5M4.5 9.5h15M3 20.5h18M6 12v6M10 12v6M14 12v6M18 12v6"/>',
    card: '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 9.5h19M6 15h4"/>',
    heartbreak: '<path d="M12 20.5 4.2 12.7a4.8 4.8 0 0 1 6.8-6.8l1 1 1-1a4.8 4.8 0 0 1 6.8 6.8z"/><path d="m12 7-1.5 4 3 2-1.5 3.5"/>',
    pickaxe: '<path d="M3.5 8C7.5 4 13.5 3 19 4.5 15 4.8 11.5 6.2 8.5 8.5"/><path d="m10.5 9.5 10 11"/>',
    undo: '<path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>',
    calc: '<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M8 6.5h8v3H8zM8.5 13.5h0M12 13.5h0M15.5 13.5h0M8.5 17h0M12 17h0M15.5 17h0"/>',
    drop: '<path d="M12 3c3.5 4.2 6 7.5 6 10.5a6 6 0 0 1-12 0C6 10.5 8.5 7.2 12 3z"/>',
    save: '<path d="M4 3.5h12.5l4 4v13H4z"/><path d="M8 3.5v5h7v-5M7.5 20.5v-6h9v6"/>',
    disc: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.5"/>',
    scales: '<path d="M12 3.5v17M7 20.5h10M4.5 7h15"/><path d="m4.5 7-2.5 6a3 3 0 0 0 5 0zM19.5 7 17 13a3 3 0 0 0 5 0z"/>',
    dish: '<path d="M5 19.5a9 9 0 0 1 0-12.7L17.7 19.5a9 9 0 0 1-12.7 0z"/><path d="m11.5 13 4-4M14.5 3.5a6 6 0 0 1 6 6M14.5 7a2.5 2.5 0 0 1 2.5 2.5"/>',
    pulse: '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
    up: '<path d="M12 20V4M6 10l6-6 6 6"/>',
    down: '<path d="M12 4v16M6 14l6 6 6-6"/>',
    left: '<path d="M20 12H4M10 6l-6 6 6 6"/>',
    right: '<path d="M4 12h16M14 6l6 6-6 6"/>',
    moon: '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/>',
    eye: '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    stop: '<path d="M8.3 3h7.4L21 8.3v7.4L15.7 21H8.3L3 15.7V8.3z"/><path d="M8 12h8"/>',
    store: '<path d="M3.5 9.5 5 4h14l1.5 5.5M3.5 9.5a2.8 2.8 0 0 0 5.5 0 2.8 2.8 0 0 0 5.5 0 2.8 2.8 0 0 0 5.5 0M5 11.5V20h14v-8.5M10 20v-5h4v5"/>',
    question: '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7v.5M12 17h0"/>',
    cup: '<path d="M4 8h12v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 10h1.5a2.5 2.5 0 0 1 0 5H16M8 3.5v2M12 3.5v2"/>',
    utensils: '<path d="M6 3v6a2 2 0 0 0 4 0V3M8 3v18M17 21V3c-2 1.2-3 3.5-3 7v3h3"/>',
    upload: '<path d="M12 15V3M7 7.5l5-5 5 5"/><path d="M4 17v3h16v-3"/>',
    bell: '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>',
    car: '<path d="M4 16.5V12l2-5h12l2 5v4.5z"/><path d="M4 12h16M7 16.5v2.5M17 16.5v2.5"/><circle cx="7.5" cy="14.2" r=".6" fill="currentColor"/><circle cx="16.5" cy="14.2" r=".6" fill="currentColor"/>',
    palette: '<path d="M12 3a9 9 0 0 0 0 18c1.4 0 2-1 1.5-2-.6-1.2.2-2.5 1.5-2.5H18a3 3 0 0 0 3-3C21 7 17 3 12 3z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10.5" cy="7" r="1"/><circle cx="15" cy="7.5" r="1"/>',
    leaf: '<path d="M5 19c0-8 5-13 14-14 0 9-5 14-12 14z"/><path d="M5 19c3-4 6-6.5 9-8"/>',
    umbrella: '<path d="M3 12a9 9 0 0 1 18 0z"/><path d="M12 12v6.5a2 2 0 0 1-4 0"/>',
    plane: '<path d="M10.5 3.5c0-1 .7-1.5 1.5-1.5s1.5.5 1.5 1.5V9l7.5 4.5v2l-7.5-2.5v4.5l2.5 2v1.5L12 20l-4 1v-1.5l2.5-2V13L3 15.5v-2L10.5 9z"/>',
    calendar: '<rect x="3.5" y="5" width="17" height="16" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    ballot: '<path d="M4 13h16v8H4zM8 13V4h8v9"/><path d="m10 8.5 1.5 1.5 3-3"/>',
    grad: '<path d="M2 9.5 12 5l10 4.5-10 4.5z"/><path d="M6 11.5V16c3.5 2.5 8.5 2.5 12 0v-4.5M22 9.5V15"/>',
    thermo: '<path d="M10 14.5V5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z"/><path d="M12 9v7"/>',
    wind: '<path d="M3 8h11a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M3 16h7"/>',
    scissors: '<circle cx="6" cy="6.5" r="2.5"/><circle cx="6" cy="17.5" r="2.5"/><path d="M8 8 20 18M8 16 20 6"/>',
    traffic: '<rect x="8" y="2.5" width="8" height="19" rx="3"/><circle cx="12" cy="7" r="1.5"/><circle cx="12" cy="12" r="1.5"/><circle cx="12" cy="17" r="1.5"/>',
    wave: '<path d="M2.5 12c2-3 4-3 6 0s4 3 6 0 4-3 6 0"/>',
    ruler: '<rect x="2.5" y="8" width="19" height="8" rx="1"/><path d="M6.5 8v3.5M10 8v2M13.5 8v3.5M17 8v2"/>',
    ghost: '<path d="M5 21V10a7 7 0 0 1 14 0v11l-2.3-1.8-2.4 1.8-2.3-1.8-2.3 1.8-2.4-1.8z"/><path d="M9.5 10.5h0M14.5 10.5h0"/>',
    copy: '<rect x="8" y="8" width="12.5" height="12.5" rx="2"/><path d="M16 8V5a1.5 1.5 0 0 0-1.5-1.5h-9A1.5 1.5 0 0 0 4 5v9a1.5 1.5 0 0 0 1.5 1.5H8"/>',
    factory: '<path d="M3 21V10l5 3V10l5 3V10l5 3V4h3v17z"/>',
    bandage: '<path d="M4.6 14.1 14.1 4.6a3.5 3.5 0 0 1 5 5l-9.5 9.5a3.5 3.5 0 0 1-5-5z"/><path d="M10.5 10.5h0M13.5 13.5h0M13.5 10.5h0M10.5 13.5h0"/>',
    snow: '<path d="M12 2.5v19M3.8 7.2l16.4 9.6M3.8 16.8l16.4-9.6M9.5 4.5 12 7l2.5-2.5M9.5 19.5 12 17l2.5 2.5"/>',
    gift: '<rect x="3.5" y="8" width="17" height="4" rx="1"/><path d="M5 12v8.5h14V12M12 8v12.5M12 8c-1-3-5-4-5-1.5S10 8 12 8zM12 8c1-3 5-4 5-1.5S14 8 12 8z"/>',
    image: '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="8.5" cy="9.5" r="1.8"/><path d="m3.5 18 5.5-5.5 4 4 2.5-2.5 5 5"/>',
    fish: '<path d="M2.5 12c3-4.5 8-6 12.5-3.5L21 5v14l-6-3.5C10.5 18 5.5 16.5 2.5 12z"/><path d="M7.5 11h0"/>',
    octopus: '<path d="M6 12a6 6 0 1 1 12 0v2c0 2 1.5 3 3 3M6 14c0 2-1.5 3-3 3M9 15.5V20M15 15.5V20M12 15.5V21"/><path d="M10 10h0M14 10h0"/>',
    snake: '<path d="M4 18c0-3 3-3 5-3h6c2 0 3-1 3-3s-1-3-3-3H9C7 9 6 8 6 6.5S7.5 4 9.5 4H17"/><path d="M17 4h2.5M18.5 3l1 1-1 1"/>',
    horse: '<path d="M7 21v-6l-3-2 3-8 6-2 3 3v4l4 3v2h-3l-3-2-2 3v5"/><path d="M10 7h0"/>',
    cow: '<path d="M6 7.5C4 7.5 3 6 3 4.5M18 7.5c2 0 3-1.5 3-3"/><path d="M6.5 7h11l-.5 6c0 4-2.2 7.5-5 7.5S7 17 7 13z"/><path d="M10 16.5h0M14 16.5h0M10 11h0M14 11h0"/>',
    bird: '<path d="M3 13c2.5 4.5 8 6.5 12.5 4.5 3-1.4 4.5-4 4.5-7.5V7.5L22 6l-3-1a4 4 0 0 0-7 2.5V11c-3 0-6.5 0-9 2z"/><path d="M16.5 7h0"/>',
    whale: '<path d="M3 11c0 5 4 8 10 8 4 0 7-2.5 7.5-6.5l1.5-2-2.5-.5C19 8 17 7 14.5 7 9 7 6 10.5 3 11z"/><path d="M3 11 2 7.5 4.5 9M15 11h0"/>',
    sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/>',
    star5: '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
  });
  const C = { def: '#7DD3FC', ok: '#4ADE80', bad: '#F87171', warn: '#FBBF24', vio: '#C4B5FD', gold: '#FACC15', silver: '#CBD5E1', bronze: '#FB923C', pink: '#F9A8D4', teal: '#5EEAD4' };
  // emoji → [icon, color]
  const M = {
    '✅': ['check', 'ok'], '✔️': ['check', 'ok'], '❌': ['x', 'bad'], '✖️': ['x', 'bad'], '💻': ['laptop'], '📦': ['box', 'warn'], '📄': ['file'], '📃': ['file'], '📜': ['file', 'warn'], '📱': ['phone'], '📲': ['phone'],
    '🔌': ['plug', 'warn'], '🔒': ['lock', 'ok'], '🔐': ['lock', 'ok'], '🔓': ['unlock', 'warn'], '🖥️': ['monitor'], '🌐': ['globe'], '🌍': ['globe'], '🌎': ['globe'], '🛡️': ['shield', 'ok'],
    '⚡': ['bolt', 'warn'], '🖨️': ['printer'], '🚫': ['ban', 'bad'], '⛔': ['ban', 'bad'], '🙅': ['ban', 'bad'], '🧱': ['wall', 'bronze'], '📁': ['folder', 'warn'], '📂': ['folder', 'warn'], '✉️': ['mail'], '📨': ['mail'], '📤': ['upload'],
    '🎮': ['arcade', 'vio'], '🕹️': ['arcade', 'vio'], '☁️': ['cloud'], '📶': ['wifi'], '🔑': ['key', 'warn'], '🗝️': ['key', 'warn'], '🔢': ['hash'], '💬': ['chat'], '🗣️': ['chat'], '💭': ['chat', 'vio'], '🔍': ['search'], '🔎': ['search'], '🔦': ['search'],
    '🧰': ['toolbox', 'bad'], '🏠': ['home'], '🏘️': ['home'], '🏚️': ['home', 'silver'], '🚩': ['flag', 'bad'], '🏢': ['building'], '🏙️': ['building'], '🏭': ['factory'], '📋': ['clipboard'], '🐧': ['penguin', 'silver'], '📒': ['book', 'warn'], '📘': ['book'], '📖': ['bookOpen'], '📚': ['book', 'vio'],
    '📝': ['edit'], '✏️': ['edit'], '✍️': ['edit'], '⭐': ['star5', 'gold'], '🌟': ['star5', 'gold'], '✨': ['spark', 'gold'], '🎉': ['spark', 'gold'], '⌨️': ['keyboard'], '🎵': ['music', 'pink'], '🎸': ['music', 'pink'], '🎤': ['mic', 'pink'], '🎙️': ['mic', 'pink'],
    '🤖': ['robot', 'teal'], '📊': ['chart'], '📈': ['chart', 'ok'], '🔄': ['refresh'], '🔁': ['refresh'], '♻️': ['refresh', 'ok'], '⚠️': ['warn', 'warn'], '🚧': ['warn', 'warn'], '💡': ['bulb', 'gold'], '🚪': ['door'], '🤝': ['users', 'teal'], '👥': ['users'],
    '🧾': ['receipt'], '🔵': ['dot:#3B82F6'], '🟦': ['sq:#3B82F6'], '🟠': ['dot:#F97316'], '🔴': ['dot:#EF4444'], '🟢': ['dot:#22C55E'], '🟣': ['dot:#A855F7'], '⚙️': ['gear', 'silver'], '🦠': ['virus', 'bad'], '🪪': ['idcard'], '🎫': ['tag', 'vio'], '🧠': ['brain', 'pink'],
    '🏷️': ['tag', 'warn'], '🧩': ['puzzle', 'vio'], '🔥': ['flame', 'bronze'], '🛠️': ['wrench', 'silver'], '🔧': ['wrench', 'silver'], '🪛': ['wrench', 'silver'], '🔋': ['battery', 'ok'], '🪟': ['window'], '🙂': ['smile', 'gold'], '😊': ['smile', 'gold'], '😎': ['smile', 'gold'], '🤪': ['smile', 'gold'],
    '⏱️': ['timer'], '⏱': ['timer'], '⏰': ['timer'], '⏳': ['timer'], '🕰️': ['clock'], '🕐': ['clock'], '🗂️': ['cabinet'], '🗄️': ['cabinet'], '🗃️': ['cabinet'], '🧑‍💻': ['dev'], '👩‍💻': ['dev'], '👨‍💻': ['dev'], '👩🏽‍💻': ['dev'],
    '🕵️': ['spy', 'silver'], '🦹': ['spy', 'bad'], '🕶️': ['sun', 'gold'], '☀️': ['sun', 'gold'], '☎️': ['handset'], '📞': ['handset'], '🎧': ['headset'], '🧪': ['lab', 'teal'], '👆': ['hand'], '✋': ['hand'], '🖐️': ['hand'], '🔗': ['chain'], '🧵': ['chain'],
    '🚨': ['siren', 'bad'], '🔀': ['shuffle'], '🖱️': ['mouse'], '📺': ['video'], '🎬': ['video'], '📽️': ['video'], '🎥': ['video'], '▶️': ['play'], '🧭': ['compass'], '🗺️': ['map'], '🍏': ['apple', 'ok'], '🍎': ['apple', 'bad'],
    '💥': ['burst', 'bad'], '🧒': ['person'], '👧': ['person'], '👦': ['person'], '🧑': ['person'], '👩': ['person'], '👤': ['person'], '🙋': ['person'], '🧑‍🏫': ['person'], '👩‍🏫': ['person'], '🧑‍🚀': ['person'], '🎭': ['person', 'vio'],
    '🎣': ['hook', 'bad'], '🗑️': ['trash'], '🐱': ['cat'], '🐈': ['cat'], '🐶': ['dog'], '🧯': ['extinguisher', 'bad'], '🛟': ['buoy', 'bronze'], '💰': ['coin', 'gold'], '💸': ['coin', 'gold'], '🪙': ['coin', 'gold'], '🏛️': ['bank'], '🏦': ['bank'],
    '💳': ['card'], '👛': ['card'], '💔': ['heartbreak', 'bad'], '⛏️': ['pickaxe', 'silver'], '↩️': ['undo'], '⏪': ['undo'], '💼': ['briefcase'], '🧮': ['calc'], '💧': ['drop'], '🌊': ['wave'], '〰️': ['wave'], '💾': ['save'], '💿': ['disc'],
    '🐍': ['snake', 'ok'], '🐙': ['octopus', 'vio'], '⚖️': ['scales'], '🛰️': ['dish'], '📡': ['dish'], '🩺': ['pulse', 'ok'], '⬆️': ['up'], '⬇️': ['down'], '⬅️': ['left'], '➡️': ['right'], '❄️': ['snow'], '🔊': ['sound'], '👂': ['sound'], '📯': ['sound'],
    '💤': ['moon', 'vio'], '👀': ['eye'], '👁️': ['eye'], '🛑': ['stop', 'bad'], '🏪': ['store'], '🤔': ['question'], '❓': ['question'], '🧐': ['question'], '☕': ['cup', 'bronze'], '🍳': ['utensils'], '🍽️': ['utensils'], '🍕': ['utensils', 'bronze'], '🥪': ['utensils', 'bronze'],
    '🔔': ['bell', 'gold'], '🏆': ['trophy', 'gold'], '🥇': ['award', 'gold'], '🥈': ['award', 'silver'], '🥉': ['award', 'bronze'], '🎓': ['grad'], '💪': ['bolt', 'warn'], '🚗': ['car'], '🚌': ['car'], '🎨': ['palette', 'pink'], '🌱': ['leaf', 'ok'], '🌿': ['leaf', 'ok'], '🌳': ['leaf', 'ok'],
    '☂️': ['umbrella'], '☔': ['umbrella'], '✈️': ['plane'], '📅': ['calendar'], '🗓️': ['calendar'], '🗳️': ['ballot'], '🌡️': ['thermo', 'bad'], '💨': ['wind'], '🔤': ['txt:Abc'], '🆓': ['txt:FREE'], '🆕': ['txt:NEW'], '🎯': ['target', 'bad'], '✂️': ['scissors'], '🚦': ['traffic'],
    '📏': ['ruler'], '🃏': ['tag', 'vio'], '👻': ['ghost', 'silver'], '🪞': ['copy'], '🧼': ['spark', 'teal'], '🧽': ['spark', 'teal'], '🩹': ['bandage', 'bronze'], '💉': ['bandage', 'bronze'], '🕳️': ['disc', 'silver'], '🐞': ['bug', 'bad'], '🐳': ['whale'], '🐮': ['cow'], '🐴': ['horse'], '🐦': ['bird'],
    '📇': ['idcard'], '🎁': ['gift', 'pink'], '🖼️': ['image'], '📸': ['camera'], '🌧️': ['umbrella'], '🚀': ['rocket'], '🧀': ['utensils', 'gold'], '🌮': ['utensils', 'bronze'], '🐢': ['timer', 'silver'], '🎈': ['spark'], '1️⃣': ['txt:1'], '7️⃣': ['txt:7'],
  };
  const SEG = (typeof Intl !== 'undefined' && Intl.Segmenter) ? new Intl.Segmenter('en', { granularity: 'grapheme' }) : null;
  const graphemes = s => SEG ? Array.from(SEG.segment(s), g => g.segment) : Array.from(s);
  const isEmo = s => /\p{Extended_Pictographic}|\u20E3|\p{Regional_Indicator}/u.test(s);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let uid = 0;
  function tile(inner, sz, col) {
    const w = sz * 1.5, r = (w / 2).toFixed(1), g = 'tvt' + (++uid);
    return `<defs><linearGradient id="${g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${col}" stop-opacity=".26"/><stop offset="1" stop-color="${col}" stop-opacity=".10"/></linearGradient></defs>` +
      `<rect x="-${r}" y="-${r}" width="${w.toFixed(1)}" height="${w.toFixed(1)}" rx="${(w * .28).toFixed(1)}" fill="url(#${g})" stroke="${col}" stroke-opacity=".55" stroke-width="1.5"/>` + inner;
  }
  // Simple flat flags (national flags are public domain); other countries get a neutral flag tile
  function FLAG(cc, sz) {
    const w = sz * 1.3, h = sz * .9, x = -w / 2, y = -h / 2, f = v => v.toFixed(1);
    const frame = `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" rx="${f(sz * .08)}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/>`;
    if (cc === 'BR') return `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" rx="${f(sz * .08)}" fill="#169B62"/><path d="M0 ${f(y + h * .1)} L${f(w * .42)} 0 L0 ${f(-y - h * .1)} L${f(-w * .42)} 0z" fill="#FEDF00"/><circle r="${f(h * .24)}" fill="#012169"/><path d="M${f(-h * .23)} ${f(-h * .03)}q${f(h * .23)} -${f(h * .08)} ${f(h * .46)} ${f(h * .08)}" stroke="#fff" stroke-width="${f(sz * .035)}" fill="none"/>` + frame;
    if (cc === 'US') { let st = ''; for (let i = 0; i < 7; i++) st += `<rect x="${f(x)}" y="${f(y + i * h / 6.5)}" width="${f(w)}" height="${f(h / 13)}" fill="#B22234"/>`; return `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" fill="#fff"/>${st}<rect x="${f(x)}" y="${f(y)}" width="${f(w * .42)}" height="${f(h * .54)}" fill="#3C3B6E"/>` + frame; }
    return tile(`<g transform="translate(${f(-sz * .41)} ${f(-sz * .41)}) scale(${(sz * .82 / 24).toFixed(3)})" fill="none" stroke="${C.def}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${P.flag}</g><text y="${f(sz * .62)}" text-anchor="middle" font-size="${f(sz * .3)}" font-weight="800" fill="${C.def}">${cc}</text>`, sz, C.def);
  }
  // Returns SVG for one grapheme centered on 0,0 (size ≈ font size of the emoji it replaces)
  window.TVICON = function (gph, sz) {
    if (!isEmo(gph)) return null;
    if (/\p{Regional_Indicator}/u.test(gph)) { const cc = Array.from(gph).map(c => String.fromCharCode(c.codePointAt(0) - 0x1F1E6 + 65)).join(''); return FLAG(cc, sz); }
    const m = M[gph] || M[gph.replace(/️/g, '')] || M[gph + '️'] || ['spark'];
    const nm = m[0], col = C[m[1] || 'def'] || C.def;
    if (nm.startsWith('flag:')) return FLAG(nm.slice(5), sz);
    if (nm.startsWith('dot:')) return `<circle r="${(sz * .42).toFixed(1)}" fill="${nm.slice(4)}" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>`;
    if (nm.startsWith('sq:')) return `<rect x="-${(sz * .42).toFixed(1)}" y="-${(sz * .42).toFixed(1)}" width="${(sz * .84).toFixed(1)}" height="${(sz * .84).toFixed(1)}" rx="${(sz * .12).toFixed(1)}" fill="${nm.slice(3)}" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>`;
    if (nm.startsWith('txt:')) { const tx = nm.slice(4); return tile(`<text x="0" y="0" text-anchor="middle" dominant-baseline="central" font-size="${(sz * (tx.length > 2 ? .38 : .62)).toFixed(1)}" font-weight="800" fill="${col}">${esc(tx)}</text>`, sz, col); }
    const s = sz * .82 / 24, o = -12 * s;
    return tile(`<g transform="translate(${o.toFixed(1)} ${o.toFixed(1)}) scale(${s.toFixed(3)})" fill="none" stroke="${col}" stroke-width="${(1.9 * Math.max(1, 20 / sz) ** .3).toFixed(2)}" stroke-linecap="round" stroke-linejoin="round">${P[nm] || P.spark}</g>`, sz, col);
  };
  // Standalone inline SVG for an emoji grapheme in the app's UI (not the dark video stage): theme-aware colors,
  // default strokes use currentColor so the icon matches the surrounding text.
  const UC = { def: 'currentColor', ok: '#16A34A', bad: '#DC2626', warn: '#D97706', vio: '#7C3AED', gold: '#CA8A04', silver: '#64748B', bronze: '#C2410C', pink: '#DB2777', teal: '#0D9488' };
  window.TVSVG = function (gph, px) {
    if (!isEmo(gph)) return null; px = Math.round(px || 18);
    const open = vb => `<svg class="emi" width="${px}" height="${px}" viewBox="${vb}" aria-hidden="true" focusable="false">`;
    if (/\p{Regional_Indicator}/u.test(gph)) { const cc = Array.from(gph).map(c => String.fromCharCode(c.codePointAt(0) - 0x1F1E6 + 65)).join(''); return open('-14 -14 28 28') + FLAG(cc, 20) + '</svg>'; }
    const m = M[gph] || M[gph.replace(/\uFE0F/g, '')] || M[gph + '\uFE0F'] || ['spark'];
    const nm = m[0], col = UC[m[1] || 'def'] || UC.def;
    if (nm.startsWith('flag:')) return open('-14 -14 28 28') + FLAG(nm.slice(5), 20) + '</svg>';
    if (nm.startsWith('dot:')) return open('-12 -12 24 24') + `<circle r="9" fill="${nm.slice(4)}"/></svg>`;
    if (nm.startsWith('sq:')) return open('-12 -12 24 24') + `<rect x="-9" y="-9" width="18" height="18" rx="3" fill="${nm.slice(3)}"/></svg>`;
    if (nm.startsWith('txt:')) { const tx = nm.slice(4); return open('-12 -12 24 24') + `<text x="0" y="0" text-anchor="middle" dominant-baseline="central" font-size="${tx.length > 2 ? 9 : 15}" font-weight="800" fill="${col}">${esc(tx)}</text></svg>`; }
    return open('0 0 24 24').replace('<svg ', `<svg fill="none" stroke="${col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" `) + (P[nm] || P.spark) + '</svg>';
  };
  window.TVICON.split = graphemes;
  window.TVICON.isEmo = isEmo;
  // Text drawn inside videos: keep arrows and ticks as plain symbols, drop the rest of the emoji
  const TXT = { '✅': '✓', '✔️': '✓', '❌': '✗', '⬅️': '←', '➡️': '→', '⬇': '↓', '⬇️': '↓', '⬆️': '↑', '⭐': '★', '🌟': '★', '🐱': 'cat', '🐶': 'dog', '🐦': 'bird', '⏱': '', '⏱️': '' };
  window.TVTEXT = function (s) {
    if (typeof s !== 'string' || !isEmo(s)) return s;
    let out = graphemes(s).map(g => isEmo(g) ? (TXT[g] !== undefined ? TXT[g] : TXT[g.replace(/️/g, '')] !== undefined ? TXT[g.replace(/️/g, '')] : '') : g).join('');
    out = out.replace(/[ \t]{2,}/g, ' ').replace(/^\s*[=:·]\s*/, '').replace(/\s+([.,!?])/g, '$1').trim();
    return out;
  };
})();
