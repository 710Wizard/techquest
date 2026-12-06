/* v9.5 Lab: Router & switch command line (an IOS-style simulator, original TechQuest code).
   Topology: ISP ── Gi0/0 [R1] Gi0/1 ── Gi0/1 [SW1] Fa0/1 ── PC-A (Sales, VLAN 10) · Fa0/2 ── PC-B (HR, VLAN 20).
   Missions: hostname, VLANs, access ports, trunk, router interfaces, router-on-a-stick, default route, saving,
   plus ⭐ OSPF and ⭐ a standard ACL. Commands accept IOS-style abbreviations (en, conf t, int g0/1, sh ip int br, wr). */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const LABS = V9.LABS; const { shell, missions } = V9._lab;
  const IOSX = {
    sw: TL(`Switch SW1|Switch SW1|Switch SW1`), r: TL(`Router R1|Roteador R1|Router R1`), help: TL(`Type ? to see the commands you can use here. Tip: short forms work, like "en", "conf t", "int g0/1", "sh ip int br".|Digite ? para ver os comandos possíveis aqui. Dica: formas curtas funcionam, como "en", "conf t", "int g0/1", "sh ip int br".|Escribe ? para ver los comandos que puedes usar aquí. Consejo: funcionan las formas cortas, como "en", "conf t", "int g0/1", "sh ip int br".`),
    quick: TL(`Quick keys|Atalhos|Atajos`),
  };
  // ---------- helpers ----------
  const ipOK = s => /^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/.test(s || '') && s.split('.').every(x => +x <= 255);
  const n32 = s => s.split('.').reduce((a, x) => a * 256 + +x, 0);
  const s32 = n => [24, 16, 8, 0].map(b => (n >>> b) & 255).join('.');
  const maskLen = m => { const n = n32(m); let c = 0; for (let i = 31; i >= 0; i--) { if ((n >>> i) & 1) c++; else break; } return c; };
  const netOf = (ip, m) => s32((n32(ip) & n32(m)) >>> 0);
  const IFN = { g: 'GigabitEthernet', f: 'FastEthernet', v: 'Vlan', l: 'Loopback' };
  function parseIf(str) {
    const m = String(str || '').replace(/\s+/g, '').match(/^(g|gi|gig|giga|gigabit|gigabitethernet|f|fa|fast|fastethernet|v|vl|vla|vlan|lo|loop|loopback)(\d+(?:\/\d+)?)(\.\d+)?$/i);
    if (!m) return null; const k = m[1][0].toLowerCase(); return IFN[k] + m[2] + (m[3] || '');
  }
  const short = n => n.replace('GigabitEthernet', 'Gi').replace('FastEthernet', 'Fa');
  const pad = (s, n) => (s + ' '.repeat(n)).slice(0, Math.max(n, s.length + 1));
  // keyword matching with abbreviations: word must be a prefix of the keyword, at least `min` letters
  const kw = (w, word, min) => !!w && w.length >= (min || 1) && word.startsWith(w.toLowerCase());

  function fresh() {
    const sw = { type: 'sw', host: 'Switch', vlans: { 1: 'default' }, ifs: {}, saved: null };
    for (let i = 1; i <= 8; i++) sw.ifs['FastEthernet0/' + i] = { shut: 0, mode: 'access', vlan: 1, pf: 0, desc: '' };
    sw.ifs['FastEthernet0/1'].pc = 'PC-A'; sw.ifs['FastEthernet0/2'].pc = 'PC-B';
    sw.ifs['GigabitEthernet0/1'] = { shut: 0, mode: 'access', vlan: 1, peer: 'R1', desc: '' };
    sw.ifs['Vlan1'] = { svi: 1, shut: 1, ip: null, mask: null };
    const r = { type: 'r', host: 'Router', ifs: {}, routes: [], ospf: null, acl: {}, saved: null };
    ['GigabitEthernet0/0', 'GigabitEthernet0/1', 'GigabitEthernet0/2'].forEach(n => { r.ifs[n] = { shut: 1, ip: null, mask: null, desc: '' }; });
    r.ifs['GigabitEthernet0/0'].isp = 1; r.ifs['GigabitEthernet0/1'].peer = 'SW1';
    return { sw, r };
  }
  // link state
  function stat(st, d, name) {
    const i = d.ifs[name]; if (!i) return ['down', 'down'];
    if (i.shut) return ['administratively down', 'down'];
    if (d.type === 'r') {
      if (name.includes('.')) { const p = stat(st, d, name.split('.')[0]); return p[0] === 'up' ? ['up', 'up'] : ['down', 'down']; }
      if (i.isp) return ['up', 'up'];
      if (i.peer) return st.sw.ifs['GigabitEthernet0/1'].shut ? ['down', 'down'] : ['up', 'up'];
      return ['down', 'down'];
    }
    if (i.svi) return ['down', 'down'];
    if (i.pc) return ['up', 'up'];
    if (i.peer) return st.r.ifs['GigabitEthernet0/1'].shut ? ['down', 'down'] : ['up', 'up'];
    return ['down', 'down'];
  }
  const up = (st, d, n) => stat(st, d, n)[1] === 'up';
  function subOf(st, vlan) { const r = st.r; return Object.keys(r.ifs).find(n => n.startsWith('GigabitEthernet0/1.') && r.ifs[n].enc === vlan && r.ifs[n].ip); }
  // can traffic from the router reach a PC in a VLAN?
  function reachPc(st, vlan) {
    const n = subOf(st, vlan); if (!n || !up(st, st.r, n)) return false;
    const g = st.sw.ifs['GigabitEthernet0/1']; if (g.mode !== 'trunk' || !up(st, st.sw, 'GigabitEthernet0/1')) return false;
    if (g.allowed && !g.allowed.includes(vlan)) return false;
    const pcPort = vlan === 10 ? 'FastEthernet0/1' : 'FastEthernet0/2'; const p = st.sw.ifs[pcPort];
    return p.mode === 'access' && p.vlan === vlan && up(st, st.sw, pcPort) && !!st.sw.vlans[vlan];
  }
  // ---------- running-config ----------
  function runCfg(d) {
    const L = ['Building configuration...', '', 'Current configuration:', '!', 'version 17.9', '!', 'hostname ' + d.host, '!'];
    if (d.secret) L.push('enable secret 9 $9$' + btoa(d.secret).slice(0, 12), '!');
    if (d.type === 'sw') Object.keys(d.vlans).filter(v => v !== '1').sort((a, b) => a - b).forEach(v => L.push('vlan ' + v, ' name ' + d.vlans[v], '!'));
    Object.keys(d.ifs).sort().forEach(n => {
      const i = d.ifs[n]; L.push('interface ' + n); if (i.desc) L.push(' description ' + i.desc);
      if (d.type === 'sw' && !i.svi) {
        if (i.mode === 'trunk') { L.push(' switchport mode trunk'); if (i.allowed) L.push(' switchport trunk allowed vlan ' + i.allowed.join(',')); }
        else { if (i.vlan !== 1) L.push(' switchport access vlan ' + i.vlan); if (i.modeSet) L.push(' switchport mode access'); }
        if (i.pf) L.push(' spanning-tree portfast');
      }
      if (i.enc) L.push(' encapsulation dot1Q ' + i.enc);
      if (i.ip) L.push(' ip address ' + i.ip + ' ' + i.mask); else if (d.type === 'r' || i.svi) L.push(' no ip address');
      if (i.acl) L.push(' ip access-group ' + i.acl[0] + ' ' + i.acl[1]);
      if (i.shut) L.push(' shutdown'); L.push('!');
    });
    if (d.type === 'r') {
      if (d.ospf) { L.push('router ospf ' + d.ospf.pid); d.ospf.nets.forEach(x => L.push(' network ' + x.join(' ').replace(/ (\S+)$/, ' area $1'))); L.push('!'); }
      d.routes.forEach(x => L.push('ip route ' + x.join(' ')));
      Object.keys(d.acl).forEach(k => d.acl[k].forEach(x => L.push('access-list ' + k + ' ' + x)));
      L.push('!');
    }
    L.push('end'); return L.join('\n');
  }
  const cfgKey = d => runCfg(d).split('\n').slice(3).join('\n');
  // ---------- shows ----------
  function showIpBrief(st, d) {
    const L = ['Interface              IP-Address      OK? Method Status                Protocol'];
    Object.keys(d.ifs).sort().forEach(n => { const i = d.ifs[n]; const [s, p] = stat(st, d, n); L.push(pad(n, 23) + pad(i.ip || 'unassigned', 16) + 'YES ' + pad(i.ip ? 'manual' : 'unset', 7) + pad(s, 22) + p); });
    return L;
  }
  function showVlan(d) {
    const L = ['VLAN Name                             Status    Ports', '---- -------------------------------- --------- -------------------------------'];
    Object.keys(d.vlans).sort((a, b) => a - b).forEach(v => { const ports = Object.keys(d.ifs).filter(n => !d.ifs[n].svi && d.ifs[n].mode !== 'trunk' && String(d.ifs[n].vlan) === v).map(short); L.push(pad(v, 5) + pad(d.vlans[v], 33) + pad('active', 10) + ports.join(', ')); });
    return L;
  }
  function showTrunk(st, d) {
    const t = Object.keys(d.ifs).filter(n => d.ifs[n].mode === 'trunk'); if (!t.length) return [''];
    const L = ['Port        Mode         Encapsulation  Status        Native vlan'];
    t.forEach(n => L.push(pad(short(n), 12) + pad('on', 13) + pad('802.1q', 15) + pad(up(st, d, n) ? 'trunking' : 'not-trunking', 14) + '1'));
    L.push('', 'Port        Vlans allowed on trunk'); t.forEach(n => L.push(pad(short(n), 12) + (d.ifs[n].allowed ? d.ifs[n].allowed.join(',') : '1-4094')));
    return L;
  }
  function showRoute(st, d) {
    const L = ['Codes: L - local, C - connected, S - static, O - OSPF, * - candidate default', ''];
    const def = d.routes.find(x => x[0] === '0.0.0.0' && x[1] === '0.0.0.0');
    L.push(def ? `Gateway of last resort is ${def[2]} to network 0.0.0.0` : 'Gateway of last resort is not set', '');
    if (def) L.push(`S*    0.0.0.0/0 [1/0] via ${def[2]}`);
    Object.keys(d.ifs).sort().forEach(n => { const i = d.ifs[n]; if (i.ip && up(st, d, n)) { L.push(`C     ${netOf(i.ip, i.mask)}/${maskLen(i.mask)} is directly connected, ${n}`, `L     ${i.ip}/32 is directly connected, ${n}`); } });
    d.routes.filter(x => x !== def).forEach(x => L.push(`S     ${x[0]}/${maskLen(x[1])} [${x[3] || 1}/0] via ${x[2]}`));
    return L;
  }
  function ping(st, d, ip) {
    if (!ipOK(ip)) return ['% Unrecognized host or address.'];
    let ok = false;
    if (d.type === 'r') {
      const g0 = d.ifs['GigabitEthernet0/0']; const ispUp = g0.ip === '203.0.113.2' && g0.mask === '255.255.255.252' && up(st, d, 'GigabitEthernet0/0');
      if (ip === '203.0.113.1') ok = ispUp;
      else if (/^192\.168\.10\.\d+$/.test(ip)) ok = ip === '192.168.10.1' ? !!subOf(st, 10) : (ip === '192.168.10.10' && reachPc(st, 10));
      else if (/^192\.168\.20\.\d+$/.test(ip)) ok = ip === '192.168.20.1' ? !!subOf(st, 20) : (ip === '192.168.20.10' && reachPc(st, 20));
      else ok = ispUp && d.routes.some(x => x[0] === '0.0.0.0' && (x[2] === '203.0.113.1' || /^g/i.test(x[2])));
    } else { ok = false; }
    return ['Type escape sequence to abort.', `Sending 5, 100-byte ICMP Echos to ${ip}, timeout is 2 seconds:`, ok ? '!!!!!' : '.....', ok ? 'Success rate is 100 percent (5/5), round-trip min/avg/max = 1/2/4 ms' : 'Success rate is 0 percent (0/5)'];
  }
  function cdp(st, d) {
    const L = ['Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID'];
    if (up(st, st.sw, 'GigabitEthernet0/1') && up(st, st.r, 'GigabitEthernet0/1')) L.push(d.type === 'sw' ? pad(st.r.host, 17) + pad('Gig 0/1', 18) + pad('150', 11) + pad('R I', 12) + pad('ISR4321', 10) + 'Gig 0/1' : pad(st.sw.host, 17) + pad('Gig 0/1', 18) + pad('150', 11) + pad('S I', 12) + pad('C9200L', 10) + 'Gig 0/1');
    L.push('', `Total cdp entries displayed : ${L.length - 1}`); return L;
  }
  // ---------- command interpreter ----------
  const INV = ["% Invalid input detected at '^' marker."]; const INC = ['% Incomplete command.'];
  const HELP = {
    user: ['enable', 'ping <ip>', 'show ip interface brief', 'show version', 'exit'],
    priv: ['configure terminal', 'show running-config', 'show startup-config', 'show ip interface brief', 'show vlan brief', 'show interfaces trunk', 'show ip route', 'show access-lists', 'show cdp neighbors', 'copy running-config startup-config', 'write memory', 'ping <ip>', 'disable', 'exit'],
    cfg: ['hostname <name>', 'interface <name>   (e.g. int g0/1, int g0/1.10)', 'vlan <number>', 'ip route <network> <mask> <next-hop>', 'router ospf <process-id>', 'access-list <1-99> permit|deny <source> [wildcard] | any | host <ip>', 'enable secret <password>', 'do <command>   (run a # command from here)', 'end', 'exit'],
    'cfg-if': ['ip address <ip> <mask>', 'no shutdown', 'shutdown', 'description <text>', 'switchport mode access|trunk', 'switchport access vlan <n>', 'switchport trunk allowed vlan <list>', 'spanning-tree portfast', 'encapsulation dot1q <vlan>', 'ip access-group <acl> in|out', 'do <command>', 'exit', 'end'],
    'cfg-vlan': ['name <text>', 'exit', 'end'],
    'cfg-rtr': ['network <address> <wildcard> area <id>', 'exit', 'end'],
  };
  function prompt(d, t) { return d.host + ({ user: '>', priv: '#', cfg: '(config)#', 'cfg-if': String(t.ctx || '').includes('.') ? '(config-subif)#' : '(config-if)#', 'cfg-vlan': '(config-vlan)#', 'cfg-rtr': '(config-router)#' })[t.mode]; }
  function run(st, d, t, line) {
    const raw = line.trim(); if (!raw) return [];
    if (raw === '?' || raw.endsWith(' ?')) return HELP[t.mode].map(x => '  ' + x);
    const w = raw.split(/\s+/); const a = w[0].toLowerCase(); const lw = w.map(x => x.toLowerCase());
    const toPriv = () => { t.mode = 'priv'; t.ctx = null; };
    // shared: end / exit
    if (t.mode !== 'user' && t.mode !== 'priv' && kw(a, 'end', 3) && w.length === 1) { toPriv(); return []; }
    if (kw(a, 'exit', 2) && w.length === 1) { if (t.mode === 'user' || t.mode === 'priv') { t.mode = 'user'; return ['', d.host + ' con0 is now available', '']; } if (t.mode === 'cfg') { toPriv(); return []; } t.mode = 'cfg'; t.ctx = null; return []; }
    // do <priv command> from config modes
    if (t.mode.startsWith('cfg') && a === 'do') { const save = { mode: t.mode, ctx: t.ctx }; t.mode = 'priv'; const out = run(st, d, t, w.slice(1).join(' ')); if (t.mode === 'priv') { t.mode = save.mode; t.ctx = save.ctx; } return out; }
    if (t.mode === 'user' || t.mode === 'priv') {
      if (kw(a, 'enable', 2)) { t.mode = 'priv'; return []; }
      if (kw(a, 'disable', 4)) { t.mode = 'user'; return []; }
      if (kw(a, 'ping', 2)) return w[1] ? ping(st, d, w[1]) : INC;
      if (kw(a, 'show', 2)) {
        const b = lw[1] || '', c = lw[2] || '', e = lw[3] || '';
        if (kw(b, 'ip', 2) && kw(c, 'interface', 3) && kw(e, 'brief', 2)) return showIpBrief(st, d);
        if (kw(b, 'version', 2)) return [`Cisco IOS XE Software, Version 17.9 (TechQuest practice copy)`, `${d.host} uptime is 1 hour, 4 minutes`, d.type === 'r' ? 'cisco ISR4321 (practice)' : 'cisco C9200L-24T (practice)'];
        if (t.mode === 'user') return INV;
        if (kw(b, 'running-config', 3)) return runCfg(d).split('\n');
        if (kw(b, 'startup-config', 3)) return d.saved ? d.saved.split('\n') : ['startup-config is not present'];
        if (kw(b, 'vlan', 1) && d.type === 'sw') return showVlan(d);
        if (kw(b, 'interfaces', 3) && kw(c, 'trunk', 2)) return showTrunk(st, d);
        if (kw(b, 'ip', 2) && kw(c, 'route', 2)) return d.type === 'r' ? showRoute(st, d) : ['Default gateway is not set'];
        if (kw(b, 'access-lists', 3) && d.type === 'r') { const k = Object.keys(d.acl); return k.length ? k.flatMap(x => ['Standard IP access list ' + x, ...d.acl[x].map((y, i) => `    ${(i + 1) * 10} ${y}`)]) : ['']; }
        if (kw(b, 'cdp', 2) && kw(c, 'neighbors', 2)) return cdp(st, d);
        if (kw(b, 'ip', 2) && kw(c, 'ospf', 2)) return d.ospf ? [` Routing Process "ospf ${d.ospf.pid}"`, ` Networks: ${d.ospf.nets.map(x => x[0] + '/' + x[1] + ' area ' + x[2]).join(', ')}`, ' No neighbors yet: connect another OSPF router to share routes.'] : ['%OSPF: No router process is configured'];
        return INV;
      }
      if (t.mode === 'user') return INV;
      if (kw(a, 'configure', 4) && (!w[1] || kw(lw[1], 'terminal', 1))) { t.mode = 'cfg'; return ['Enter configuration commands, one per line.  End with CNTL/Z.']; }
      if ((kw(a, 'copy', 2) && kw(lw[1], 'running-config', 3) && kw(lw[2], 'startup-config', 3)) || (kw(a, 'write', 2) && (!w[1] || kw(lw[1], 'memory', 1)))) { d.saved = runCfg(d); return a.startsWith('c') ? ['Destination filename [startup-config]?', 'Building configuration...', '[OK]'] : ['Building configuration...', '[OK]']; }
      if (kw(a, 'reload', 3)) return ['% Reload is turned off in this practice lab (it would erase anything you did not save!).'];
      return INV;
    }
    if (t.mode === 'cfg') {
      if (kw(a, 'hostname', 3)) { if (!w[1]) return INC; d.host = w[1].slice(0, 30); return []; }
      if (kw(a, 'interface', 3)) { const n = parseIf(w.slice(1).join('')); if (!n) return w[1] ? INV : INC; if (!d.ifs[n]) { if (d.type === 'r' && /^GigabitEthernet0\/[012]\.\d+$/.test(n)) d.ifs[n] = { shut: 0, ip: null, mask: null, desc: '' }; else if (d.type === 'sw' && /^Vlan\d+$/.test(n)) d.ifs[n] = { svi: 1, shut: 0, ip: null, mask: null }; else return INV; } t.mode = 'cfg-if'; t.ctx = n; return []; }
      if (kw(a, 'vlan', 2) && d.type === 'sw') { const v = +w[1]; if (!(v >= 2 && v <= 4094)) return w[1] ? INV : INC; if (!d.vlans[v]) d.vlans[v] = 'VLAN' + String(v).padStart(4, '0'); t.mode = 'cfg-vlan'; t.ctx = v; return []; }
      if (a === 'no' && kw(lw[1], 'vlan', 2) && d.type === 'sw') { delete d.vlans[+w[2]]; return []; }
      if (kw(a, 'ip', 2) && kw(lw[1], 'route', 3) && d.type === 'r') { const [, , net, m, nh, ad] = w; if (!nh) return INC; if (!ipOK(net) || !ipOK(m) || !(ipOK(nh) || parseIf(nh))) return INV; const x = [net, m, ipOK(nh) ? nh : parseIf(nh)]; if (ad) x.push(ad); d.routes = d.routes.filter(r => !(r[0] === net && r[1] === m && r[2] === x[2])).concat([x]); return []; }
      if (a === 'no' && kw(lw[1], 'ip', 2) && kw(lw[2], 'route', 3) && d.type === 'r') { d.routes = d.routes.filter(r => !(r[0] === w[3] && r[1] === w[4])); return []; }
      if (kw(a, 'router', 3) && kw(lw[1], 'ospf', 2) && d.type === 'r') { const pid = +w[2]; if (!pid) return INC; if (!d.ospf) d.ospf = { pid, nets: [] }; d.ospf.pid = pid; t.mode = 'cfg-rtr'; return []; }
      if (kw(a, 'access-list', 3) && d.type === 'r') {
        const num = +w[1]; const act = lw[2]; if (!(num >= 1 && num <= 99)) return INV; if (!w[2]) return INC; if (!['permit', 'deny'].some(x => kw(act, x, 1))) return INV;
        let src = lw[3]; if (!src) return INC; let rule;
        if (kw(src, 'any', 2)) rule = 'any'; else if (src === 'host') { if (!ipOK(w[4])) return INV; rule = 'host ' + w[4]; } else { if (!ipOK(src)) return INV; rule = w[4] ? (ipOK(w[4]) ? src + ', wildcard bits ' + w[4] : null) : 'host ' + src; if (!rule) return INV; }
        (d.acl[num] = d.acl[num] || []).push((kw(act, 'permit', 1) ? 'permit ' : 'deny   ') + rule); return [];
      }
      if (a === 'no' && kw(lw[1], 'access-list', 3)) { delete d.acl[+w[2]]; return []; }
      if (kw(a, 'enable', 2) && kw(lw[1], 'secret', 2)) { if (!w[2]) return INC; d.secret = w.slice(2).join(' '); return []; }
      return INV;
    }
    if (t.mode === 'cfg-vlan') { if (kw(a, 'name', 2)) { if (!w[1]) return INC; d.vlans[t.ctx] = w[1].toUpperCase().slice(0, 32); return []; } return INV; }
    if (t.mode === 'cfg-rtr') {
      if (kw(a, 'network', 3)) { const [, net, wc, ar, id] = w; if (!id) return INC; if (!ipOK(net) || !ipOK(wc) || !kw((ar || '').toLowerCase(), 'area', 2)) return INV; const area = id === '0.0.0.0' ? '0' : id; if (!d.ospf.nets.some(x => x[0] === net && x[1] === wc)) d.ospf.nets.push([net, wc, area]); return []; }
      if (kw(a, 'router-id', 7)) return ipOK(w[1]) ? [] : INV;
      return INV;
    }
    if (t.mode === 'cfg-if') {
      const i = d.ifs[t.ctx];
      if (a === 'no' && kw(lw[1], 'shutdown', 2)) { i.shut = 0; const [s] = stat(st, d, t.ctx); return [`%LINK-5-CHANGED: Interface ${t.ctx}, changed state to ${s === 'up' ? 'up' : 'down'}`].concat(s === 'up' ? [`%LINEPROTO-5-UPDOWN: Line protocol on Interface ${t.ctx}, changed state to up`] : []); }
      if (kw(a, 'shutdown', 2)) { i.shut = 1; return [`%LINK-5-CHANGED: Interface ${t.ctx}, changed state to administratively down`]; }
      if (kw(a, 'description', 3)) { i.desc = w.slice(1).join(' ').slice(0, 60); return []; }
      if (kw(a, 'ip', 2) && kw(lw[1], 'address', 2)) { if (d.type === 'sw' && !i.svi) return INV; if (!w[3]) return INC; if (!ipOK(w[2]) || !ipOK(w[3]) || maskLen(w[3]) < 8) return INV; if (t.ctx.includes('.') && !i.enc) return ['% Configuring IP routing on a LAN subinterface is only allowed if that', 'subinterface is already configured as part of an IEEE 802.10, IEEE 802.1Q,', 'or ISL vLAN.']; i.ip = w[2]; i.mask = w[3]; return []; }
      if (a === 'no' && kw(lw[1], 'ip', 2) && kw(lw[2], 'address', 2)) { i.ip = i.mask = null; return []; }
      if (kw(a, 'encapsulation', 3) && d.type === 'r' && t.ctx.includes('.')) { if (!kw(lw[1], 'dot1q', 3)) return INV; const v = +w[2]; if (!v) return INC; i.enc = v; return []; }
      if (kw(a, 'ip', 2) && kw(lw[1], 'access-group', 8) && d.type === 'r') { const n = w[2], dir = lw[3]; if (!n || !dir) return INC; if (!['in', 'out'].includes(dir)) return INV; i.acl = [n, dir]; return []; }
      if (d.type === 'sw' && !i.svi) {
        if (kw(a, 'switchport', 2)) {
          const b = lw[1] || '', c = lw[2] || '';
          if (kw(b, 'mode', 2)) { if (kw(c, 'access', 2)) { i.mode = 'access'; i.modeSet = 1; return []; } if (kw(c, 'trunk', 2)) { i.mode = 'trunk'; return [`%LINEPROTO-5-UPDOWN: Line protocol on Interface ${t.ctx}, changed state to up`]; } return c ? INV : INC; }
          if (kw(b, 'access', 2) && kw(c, 'vlan', 2)) { const v = +w[3]; if (!(v >= 1 && v <= 4094)) return w[3] ? INV : INC; const outL = []; if (!d.vlans[v]) { d.vlans[v] = 'VLAN' + String(v).padStart(4, '0'); outL.push(`% Access VLAN does not exist. Creating vlan ${v}`); } i.vlan = v; return outL; }
          if (kw(b, 'trunk', 2) && kw(c, 'allowed', 2) && kw(lw[3] || '', 'vlan', 2)) { const list = (w[4] || '').split(',').map(Number).filter(Boolean); if (!list.length) return INC; i.allowed = list; return []; }
          return INV;
        }
        if (kw(a, 'spanning-tree', 5) && kw(lw[1], 'portfast', 4)) { i.pf = 1; return ['%Warning: portfast should only be enabled on ports connected to a single', ' host. Connecting hubs, concentrators, switches, bridges, etc... to this', ' interface when portfast is enabled, can cause temporary bridging loops.']; }
      }
      // commands from global config still work here (IOS leaves the interface and runs them)
      if (['interface', 'hostname', 'vlan', 'router', 'access-list'].some(x => kw(a, x, 3)) || (kw(a, 'ip', 2) && kw(lw[1], 'route', 3))) { t.mode = 'cfg'; t.ctx = null; return run(st, d, t, raw); }
      return INV;
    }
    return INV;
  }

  // ---------- missions ----------
  const SOL = [
    st => { st.sw.host = 'SW1'; },
    st => { st.sw.vlans[10] = 'SALES'; st.sw.vlans[20] = 'HR'; },
    st => { Object.assign(st.sw.ifs['FastEthernet0/1'], { mode: 'access', modeSet: 1, vlan: 10, pf: 1 }); Object.assign(st.sw.ifs['FastEthernet0/2'], { mode: 'access', modeSet: 1, vlan: 20, pf: 1 }); },
    st => { st.sw.ifs['GigabitEthernet0/1'].mode = 'trunk'; },
    st => { st.r.host = 'R1'; Object.assign(st.r.ifs['GigabitEthernet0/0'], { ip: '203.0.113.2', mask: '255.255.255.252', shut: 0 }); },
    st => { st.r.ifs['GigabitEthernet0/1'].shut = 0; st.r.ifs['GigabitEthernet0/1.10'] = { shut: 0, enc: 10, ip: '192.168.10.1', mask: '255.255.255.0', desc: '' }; st.r.ifs['GigabitEthernet0/1.20'] = { shut: 0, enc: 20, ip: '192.168.20.1', mask: '255.255.255.0', desc: '' }; },
    st => { st.r.routes = [['0.0.0.0', '0.0.0.0', '203.0.113.1']]; },
    st => { st.sw.saved = runCfg(st.sw); st.r.saved = runCfg(st.r); },
    st => { st.r.ospf = { pid: 1, nets: [['192.168.10.0', '0.0.0.255', '0'], ['192.168.20.0', '0.0.0.255', '0']] }; },
  ];
  LABS.ios = { ic: '🧭', t: TL(`Router & switch command line|Linha de comando de roteador e switch|Línea de comandos de router y switch`), d: TL(`Configure a real-style switch and router: VLANs, trunks, IP addresses, a default route, saving, OSPF and an access list.|Configure um switch e um roteador no estilo real: VLANs, trunks, IPs, rota padrão, salvar, OSPF e lista de acesso.|Configura un switch y un router estilo real: VLAN, troncales, IP, ruta por defecto, guardar, OSPF y una lista de acceso.`),
    run($app, A, lab) {
      let st = fresh(), cur = 'sw', term = { sw: { mode: 'user', ctx: null, out: [] }, r: { mode: 'user', ctx: null, out: [] } }; const hist = []; let hi = 0;
      const reset = k => { st = fresh(); for (let j = 0; j < k; j++) SOL[j](st); term = { sw: { mode: 'user', ctx: null, out: [] }, r: { mode: 'user', ctx: null, out: [] } }; };
      const isSw = s => s.sw.host === 'SW1';
      const p = (n, v) => st.sw.ifs[n];
      const M = [
        { t: TL(`Welcome to the branch office! On the switch, go from user mode (>) to privileged mode (#) and then to configuration mode, and name the switch SW1.|Bem-vindo à filial! No switch, vá do modo usuário (>) para o modo privilegiado (#) e depois para o modo de configuração, e dê ao switch o nome SW1.|¡Bienvenido a la sucursal! En el switch, pasa del modo usuario (>) al modo privilegiado (#) y luego al modo de configuración, y nombra el switch SW1.`),
          hint: TL(`enable → configure terminal → hostname SW1 (short: en, conf t, host SW1)|enable → configure terminal → hostname SW1 (curto: en, conf t, host SW1)|enable → configure terminal → hostname SW1 (corto: en, conf t, host SW1)`),
          setup: force => { if (force || !M.slice(0, 0).every(x => (x.keep || x.check)())) reset(0); cur = 'sw'; }, check: () => isSw(st), why: () => TL(`The switch is still called "${st.sw.host}". The prompt should read SW1(config)#.|O switch ainda se chama "${st.sw.host}". O prompt deve mostrar SW1(config)#.|El switch aún se llama "${st.sw.host}". El prompt debe decir SW1(config)#.`) },
        { t: TL(`Create VLAN 10 named SALES and VLAN 20 named HR, so the two teams are on separate networks.|Crie a VLAN 10 com o nome SALES e a VLAN 20 com o nome HR, para separar as duas equipes.|Crea la VLAN 10 llamada SALES y la VLAN 20 llamada HR, para separar los dos equipos.`),
          hint: TL(`In (config)#: vlan 10 → name SALES → exit → vlan 20 → name HR → end → show vlan brief|Em (config)#: vlan 10 → name SALES → exit → vlan 20 → name HR → end → show vlan brief|En (config)#: vlan 10 → name SALES → exit → vlan 20 → name HR → end → show vlan brief`),
          setup: force => { if (force || !M.slice(0, 1).every(x => (x.keep || x.check)())) reset(1); cur = 'sw'; }, check: () => st.sw.vlans[10] === 'SALES' && st.sw.vlans[20] === 'HR', why: () => TL(`show vlan brief should list 10 SALES and 20 HR.|O show vlan brief deve listar 10 SALES e 20 HR.|show vlan brief debe listar 10 SALES y 20 HR.`) },
        { t: TL(`PC-A (Sales) is on port Fa0/1 and PC-B (HR) is on Fa0/2. Make both access ports in the right VLAN. Bonus: turn on PortFast, since a PC is connected.|O PC-A (Vendas) está na porta Fa0/1 e o PC-B (RH) na Fa0/2. Configure as duas como portas de acesso na VLAN certa. Bônus: ligue o PortFast, já que há um PC conectado.|PC-A (Ventas) está en el puerto Fa0/1 y PC-B (RRHH) en Fa0/2. Haz ambos puertos de acceso en la VLAN correcta. Bonus: activa PortFast, ya que hay una PC conectada.`),
          hint: TL(`interface fa0/1 → switchport mode access → switchport access vlan 10 → spanning-tree portfast → then the same on fa0/2 with vlan 20.|interface fa0/1 → switchport mode access → switchport access vlan 10 → spanning-tree portfast → depois o mesmo na fa0/2 com vlan 20.|interface fa0/1 → switchport mode access → switchport access vlan 10 → spanning-tree portfast → luego lo mismo en fa0/2 con vlan 20.`),
          setup: force => { if (force || !M.slice(0, 2).every(x => (x.keep || x.check)())) reset(2); cur = 'sw'; }, check: () => p('FastEthernet0/1').vlan === 10 && p('FastEthernet0/2').vlan === 20 && p('FastEthernet0/1').mode === 'access' && p('FastEthernet0/2').mode === 'access' && !p('FastEthernet0/1').shut && !p('FastEthernet0/2').shut,
          why: () => TL(`Check show vlan brief: Fa0/1 must be under VLAN 10 and Fa0/2 under VLAN 20, and both ports must not be shut down.|Veja o show vlan brief: a Fa0/1 deve estar na VLAN 10 e a Fa0/2 na VLAN 20, e nenhuma pode estar desligada (shutdown).|Revisa show vlan brief: Fa0/1 debe estar en la VLAN 10 y Fa0/2 en la VLAN 20, y ninguno debe estar apagado (shutdown).`) },
        { t: TL(`Port Gi0/1 goes to the router and must carry BOTH VLANs. Make it a trunk.|A porta Gi0/1 vai para o roteador e precisa levar AS DUAS VLANs. Transforme-a em trunk.|El puerto Gi0/1 va al router y debe llevar AMBAS VLAN. Conviértelo en troncal.`),
          hint: TL(`interface g0/1 → switchport mode trunk → end → show interfaces trunk|interface g0/1 → switchport mode trunk → end → show interfaces trunk|interface g0/1 → switchport mode trunk → end → show interfaces trunk`),
          setup: force => { if (force || !M.slice(0, 3).every(x => (x.keep || x.check)())) reset(3); cur = 'sw'; }, check: () => p('GigabitEthernet0/1').mode === 'trunk' && !p('GigabitEthernet0/1').shut && (!p('GigabitEthernet0/1').allowed || [10, 20].every(v => p('GigabitEthernet0/1').allowed.includes(v))),
          why: () => TL(`Gi0/1 is not a trunk yet (or VLAN 10/20 is not allowed on it).|A Gi0/1 ainda não é trunk (ou a VLAN 10/20 não está permitida nela).|Gi0/1 aún no es troncal (o la VLAN 10/20 no está permitida).`), win: TL(`A trunk tags each frame with its VLAN number (802.1Q), so one cable can carry many VLANs.|Um trunk marca cada quadro com o número da VLAN (802.1Q), então um cabo leva várias VLANs.|Una troncal etiqueta cada trama con su número de VLAN (802.1Q), así un cable lleva muchas VLAN.`) },
        { t: TL(`Switch to the router tab. Name it R1 and connect it to the internet provider: Gi0/0 gets 203.0.113.2 with mask 255.255.255.252. Router ports start shut down, so turn it on.|Mude para a aba do roteador. Dê o nome R1 e ligue ao provedor: a Gi0/0 recebe 203.0.113.2 com máscara 255.255.255.252. Portas de roteador começam desligadas, então ligue-a.|Cambia a la pestaña del router. Nómbralo R1 y conéctalo al proveedor: Gi0/0 recibe 203.0.113.2 con máscara 255.255.255.252. Los puertos del router empiezan apagados, así que enciéndelo.`),
          hint: TL(`en → conf t → hostname R1 → int g0/0 → ip address 203.0.113.2 255.255.255.252 → no shutdown → do show ip int brief|en → conf t → hostname R1 → int g0/0 → ip address 203.0.113.2 255.255.255.252 → no shutdown → do show ip int brief|en → conf t → hostname R1 → int g0/0 → ip address 203.0.113.2 255.255.255.252 → no shutdown → do show ip int brief`),
          setup: force => { if (force || !M.slice(0, 4).every(x => (x.keep || x.check)())) reset(4); cur = 'r'; }, check: () => { const g = st.r.ifs['GigabitEthernet0/0']; return st.r.host === 'R1' && g.ip === '203.0.113.2' && g.mask === '255.255.255.252' && !g.shut; },
          why: () => { const g = st.r.ifs['GigabitEthernet0/0']; return st.r.host !== 'R1' ? TL(`The router's name is not R1 yet.|O roteador ainda não se chama R1.|El router aún no se llama R1.`) : g.shut ? TL(`Gi0/0 is still "administratively down": use no shutdown.|A Gi0/0 ainda está "administratively down": use no shutdown.|Gi0/0 sigue "administratively down": usa no shutdown.`) : TL(`Check the IP and mask on Gi0/0 with show ip interface brief.|Confira o IP e a máscara da Gi0/0 com show ip interface brief.|Revisa la IP y la máscara de Gi0/0 con show ip interface brief.`); } },
        { t: TL(`"Router on a stick": one router port serves both VLANs. Turn on Gi0/1, then create subinterface Gi0/1.10 (VLAN 10, 192.168.10.1/24) and Gi0/1.20 (VLAN 20, 192.168.20.1/24). These become each team's default gateway.|"Router on a stick": uma porta do roteador atende as duas VLANs. Ligue a Gi0/1 e crie as subinterfaces Gi0/1.10 (VLAN 10, 192.168.10.1/24) e Gi0/1.20 (VLAN 20, 192.168.20.1/24). Elas viram o gateway padrão de cada equipe.|"Router on a stick": un puerto del router sirve a ambas VLAN. Enciende Gi0/1 y crea las subinterfaces Gi0/1.10 (VLAN 10, 192.168.10.1/24) y Gi0/1.20 (VLAN 20, 192.168.20.1/24). Serán la puerta de enlace de cada equipo.`),
          hint: TL(`int g0/1 → no shut → int g0/1.10 → encapsulation dot1q 10 → ip address 192.168.10.1 255.255.255.0 → int g0/1.20 → encapsulation dot1q 20 → ip address 192.168.20.1 255.255.255.0 → do ping 192.168.10.10|int g0/1 → no shut → int g0/1.10 → encapsulation dot1q 10 → ip address 192.168.10.1 255.255.255.0 → int g0/1.20 → encapsulation dot1q 20 → ip address 192.168.20.1 255.255.255.0 → do ping 192.168.10.10|int g0/1 → no shut → int g0/1.10 → encapsulation dot1q 10 → ip address 192.168.10.1 255.255.255.0 → int g0/1.20 → encapsulation dot1q 20 → ip address 192.168.20.1 255.255.255.0 → do ping 192.168.10.10`),
          setup: force => { if (force || !M.slice(0, 5).every(x => (x.keep || x.check)())) reset(5); cur = 'r'; }, check: () => reachPc(st, 10) && reachPc(st, 20) && st.r.ifs[subOf(st, 10)].ip === '192.168.10.1' && st.r.ifs[subOf(st, 20)].ip === '192.168.20.1',
          why: () => st.r.ifs['GigabitEthernet0/1'].shut ? TL(`Gi0/1 itself is still shut down: subinterfaces can't work until the main port is up.|A própria Gi0/1 ainda está desligada: subinterfaces só funcionam com a porta principal ligada.|Gi0/1 sigue apagado: las subinterfaces no funcionan hasta que el puerto principal esté arriba.`) : TL(`Try do ping 192.168.10.10 and 192.168.20.10. Each subinterface needs encapsulation dot1q <vlan> before its IP address.|Teste do ping 192.168.10.10 e 192.168.20.10. Cada subinterface precisa de encapsulation dot1q <vlan> antes do IP.|Prueba do ping 192.168.10.10 y 192.168.20.10. Cada subinterfaz necesita encapsulation dot1q <vlan> antes de su IP.`),
          win: TL(`Both PCs answer! Traffic between Sales and HR now goes through the router, where you can control it.|Os dois PCs respondem! O tráfego entre Vendas e RH agora passa pelo roteador, onde dá para controlar.|¡Ambas PC responden! El tráfico entre Ventas y RRHH ahora pasa por el router, donde se puede controlar.`) },
        { t: TL(`The router knows its own networks, but not the internet. Add a default route to the provider at 203.0.113.1, then ping 8.8.8.8.|O roteador conhece as próprias redes, mas não a internet. Adicione uma rota padrão para o provedor em 203.0.113.1 e faça ping em 8.8.8.8.|El router conoce sus propias redes, pero no internet. Agrega una ruta por defecto al proveedor en 203.0.113.1 y haz ping a 8.8.8.8.`),
          hint: TL(`In (config)#: ip route 0.0.0.0 0.0.0.0 203.0.113.1 → do show ip route → do ping 8.8.8.8|Em (config)#: ip route 0.0.0.0 0.0.0.0 203.0.113.1 → do show ip route → do ping 8.8.8.8|En (config)#: ip route 0.0.0.0 0.0.0.0 203.0.113.1 → do show ip route → do ping 8.8.8.8`),
          setup: force => { if (force || !M.slice(0, 6).every(x => (x.keep || x.check)())) reset(6); cur = 'r'; }, check: () => st.r.routes.some(x => x[0] === '0.0.0.0' && x[1] === '0.0.0.0' && (x[2] === '203.0.113.1' || x[2] === 'GigabitEthernet0/0')),
          why: () => TL(`show ip route should say "Gateway of last resort is 203.0.113.1".|O show ip route deve dizer "Gateway of last resort is 203.0.113.1".|show ip route debe decir "Gateway of last resort is 203.0.113.1".`), win: TL(`0.0.0.0/0 means "every other address": anything the router doesn't know goes to the provider.|0.0.0.0/0 quer dizer "qualquer outro endereço": o que o roteador não conhece vai para o provedor.|0.0.0.0/0 significa "cualquier otra dirección": lo que el router no conoce va al proveedor.`) },
        { t: TL(`Nothing is saved yet: a power cut would erase all your work! Save the configuration on BOTH the switch and the router.|Nada foi salvo ainda: uma queda de energia apagaria tudo! Salve a configuração no switch E no roteador.|¡Aún no hay nada guardado: un corte de luz borraría todo! Guarda la configuración en el switch Y en el router.`),
          hint: TL(`In # mode on each device: copy running-config startup-config (or the short form: wr). Check with show startup-config.|No modo # de cada aparelho: copy running-config startup-config (ou a forma curta: wr). Confira com show startup-config.|En el modo # de cada equipo: copy running-config startup-config (o la forma corta: wr). Revisa con show startup-config.`),
          setup: force => { if (force || !M.slice(0, 7).every(x => (x.keep || x.check)())) reset(7); cur = 'sw'; }, check: () => st.sw.saved === runCfg(st.sw) && st.r.saved === runCfg(st.r), keep: () => !!st.sw.saved && !!st.r.saved,
          why: () => TL(`${st.sw.saved === runCfg(st.sw) ? '' : 'SW1 is not saved (or changed after saving). '}${st.r.saved === runCfg(st.r) ? '' : 'R1 is not saved (or changed after saving).'}|${st.sw.saved === runCfg(st.sw) ? '' : 'O SW1 não está salvo (ou mudou depois de salvar). '}${st.r.saved === runCfg(st.r) ? '' : 'O R1 não está salvo (ou mudou depois de salvar).'}|${st.sw.saved === runCfg(st.sw) ? '' : 'SW1 no está guardado (o cambió después de guardar). '}${st.r.saved === runCfg(st.r) ? '' : 'R1 no está guardado (o cambió después de guardar).'}`),
          win: TL(`running-config lives in RAM and disappears when power goes off; startup-config is stored and loads at boot.|O running-config fica na RAM e some quando a energia cai; o startup-config fica gravado e carrega ao ligar.|El running-config vive en la RAM y desaparece al cortarse la luz; el startup-config se guarda y carga al arrancar.`) },
        { t: TL(`⭐ Bonus: a second branch will connect soon. Start OSPF process 1 on R1 and advertise both LAN networks in area 0.|⭐ Bônus: outra filial vai se conectar em breve. Inicie o OSPF processo 1 no R1 e anuncie as duas redes locais na área 0.|⭐ Bonus: pronto se conectará otra sucursal. Inicia OSPF proceso 1 en R1 y anuncia ambas redes LAN en el área 0.`),
          hint: TL(`router ospf 1 → network 192.168.10.0 0.0.0.255 area 0 → network 192.168.20.0 0.0.0.255 area 0. OSPF uses a wildcard mask (the opposite of the subnet mask).|router ospf 1 → network 192.168.10.0 0.0.0.255 area 0 → network 192.168.20.0 0.0.0.255 area 0. O OSPF usa máscara curinga (o inverso da máscara de sub-rede).|router ospf 1 → network 192.168.10.0 0.0.0.255 area 0 → network 192.168.20.0 0.0.0.255 area 0. OSPF usa máscara comodín (lo inverso de la máscara de subred).`),
          setup: force => { if (force || !M.slice(0, 8).every(x => (x.keep || x.check)())) reset(8); cur = 'r'; }, check: () => !!st.r.ospf && [10, 20].every(v => st.r.ospf.nets.some(x => x[2] === '0' && ((x[0] === `192.168.${v}.0` && x[1] === '0.0.0.255') || (x[0] === `192.168.${v}.1` && x[1] === '0.0.0.0')))),
          why: () => TL(`show running-config should show router ospf 1 with a network line for 192.168.10.0 and 192.168.20.0, wildcard 0.0.0.255, area 0.|O show running-config deve mostrar router ospf 1 com uma linha network para 192.168.10.0 e 192.168.20.0, curinga 0.0.0.255, área 0.|show running-config debe mostrar router ospf 1 con una línea network para 192.168.10.0 y 192.168.20.0, comodín 0.0.0.255, área 0.`),
          win: TL(`When the other branch's router runs OSPF too, they become neighbors and learn each other's networks automatically: no static routes to type.|Quando o roteador da outra filial também rodar OSPF, eles viram vizinhos e aprendem as redes um do outro automaticamente: sem rotas estáticas.|Cuando el router de la otra sucursal también use OSPF, serán vecinos y aprenderán las redes del otro automáticamente: sin rutas estáticas.`) },
        { t: TL(`⭐ Bonus: the manager wants HR (192.168.20.0/24) blocked from the internet, while Sales keeps working. Write standard access list 10 and apply it outbound on Gi0/0.|⭐ Bônus: o gestor quer bloquear a internet do RH (192.168.20.0/24), e Vendas continua funcionando. Escreva a lista de acesso padrão 10 e aplique na saída da Gi0/0.|⭐ Bonus: el gerente quiere bloquear internet a RRHH (192.168.20.0/24), y Ventas sigue funcionando. Escribe la lista de acceso estándar 10 y aplícala de salida en Gi0/0.`),
          hint: TL(`access-list 10 deny 192.168.20.0 0.0.0.255 → access-list 10 permit any → int g0/0 → ip access-group 10 out. Without "permit any", the hidden "deny any" at the end would block Sales too!|access-list 10 deny 192.168.20.0 0.0.0.255 → access-list 10 permit any → int g0/0 → ip access-group 10 out. Sem o "permit any", o "deny any" escondido no fim bloquearia Vendas também!|access-list 10 deny 192.168.20.0 0.0.0.255 → access-list 10 permit any → int g0/0 → ip access-group 10 out. ¡Sin "permit any", el "deny any" oculto al final bloquearía también a Ventas!`),
          setup: force => { if (force || !M.slice(0, 9).every(x => (x.keep || x.check)())) reset(9); cur = 'r'; }, check: () => { const a = st.r.acl[10] || []; const di = a.findIndex(x => /^deny\s+192\.168\.20\.0, wildcard bits 0\.0\.0\.255$/.test(x)); const pi = a.findIndex(x => /^permit any$/.test(x)); const g = st.r.ifs['GigabitEthernet0/0'].acl; return di >= 0 && pi > di && !!g && g[0] === '10' && g[1] === 'out'; },
          why: () => { const a = st.r.acl[10] || []; return !a.some(x => /permit any/.test(x)) ? TL(`Every access list ends with a hidden "deny any". Add access-list 10 permit any after the deny line.|Toda lista de acesso termina com um "deny any" escondido. Adicione access-list 10 permit any depois da linha deny.|Toda lista de acceso termina con un "deny any" oculto. Agrega access-list 10 permit any después de la línea deny.`) : !st.r.ifs['GigabitEthernet0/0'].acl ? TL(`The list exists but isn't applied: int g0/0 → ip access-group 10 out.|A lista existe mas não foi aplicada: int g0/0 → ip access-group 10 out.|La lista existe pero no está aplicada: int g0/0 → ip access-group 10 out.`) : TL(`Order matters: the deny for 192.168.20.0 0.0.0.255 must come before permit any. Use show access-lists.|A ordem importa: o deny de 192.168.20.0 0.0.0.255 deve vir antes do permit any. Use show access-lists.|El orden importa: el deny de 192.168.20.0 0.0.0.255 debe ir antes de permit any. Usa show access-lists.`); },
          win: TL(`Access lists are read top to bottom and stop at the first match. Standard lists only look at the source address, so they go close to the destination.|Listas de acesso são lidas de cima para baixo e param no primeiro acerto. Listas padrão só olham a origem, então ficam perto do destino.|Las listas de acceso se leen de arriba abajo y se detienen en la primera coincidencia. Las estándar solo miran el origen, así que van cerca del destino.`) },
      ];
      const el = shell($app, A, lab, '');
      missions(el, A, 'ios', M, (body) => {
        const d = () => st[cur]; const tm = () => term[cur];
        const paint = (focus) => {
          const lk = (a, b) => a && b ? 'var(--good)' : '#EF4444';
          const g1 = up(st, st.sw, 'GigabitEthernet0/1') && up(st, st.r, 'GigabitEthernet0/1'), g0 = up(st, st.r, 'GigabitEthernet0/0'), fa1 = up(st, st.sw, 'FastEthernet0/1'), fa2 = up(st, st.sw, 'FastEthernet0/2');
          const topo = `<svg class="ios-topo" viewBox="0 0 360 120" role="img" aria-label="ISP – R1 – SW1 – PC-A, PC-B">
            <line x1="40" y1="60" x2="120" y2="60" stroke="${lk(g0, 1)}" stroke-width="3"/><line x1="160" y1="60" x2="220" y2="60" stroke="${lk(g1, 1)}" stroke-width="3"/>
            <line x1="260" y1="55" x2="320" y2="28" stroke="${lk(fa1, 1)}" stroke-width="3"/><line x1="260" y1="65" x2="320" y2="92" stroke="${lk(fa2, 1)}" stroke-width="3"/>
            <text x="22" y="66" font-size="22">☁️</text><text x="10" y="96" font-size="10" fill="currentColor">ISP</text>
            <rect x="120" y="42" width="40" height="36" rx="8" fill="#2563EB"/><text x="140" y="65" font-size="11" fill="#fff" text-anchor="middle" font-weight="700">${A.esc(st.r.host.slice(0, 6))}</text>
            <rect x="220" y="42" width="40" height="36" rx="6" fill="#0891B2"/><text x="240" y="65" font-size="11" fill="#fff" text-anchor="middle" font-weight="700">${A.esc(st.sw.host.slice(0, 6))}</text>
            <text x="322" y="34" font-size="18">💻</text><text x="300" y="14" font-size="9" fill="currentColor">PC-A · VLAN ${st.sw.ifs['FastEthernet0/1'].vlan}</text>
            <text x="322" y="98" font-size="18">💻</text><text x="300" y="116" font-size="9" fill="currentColor">PC-B · VLAN ${st.sw.ifs['FastEthernet0/2'].vlan}</text>
            <text x="72" y="54" font-size="8" fill="currentColor">Gi0/0</text><text x="166" y="54" font-size="8" fill="currentColor">Gi0/1</text><text x="196" y="54" font-size="8" fill="currentColor">Gi0/1</text><text x="268" y="40" font-size="8" fill="currentColor">Fa0/1</text><text x="268" y="88" font-size="8" fill="currentColor">Fa0/2</text></svg>`;
          const out = tm().out.slice(-300).join('\n');
          body.innerHTML = `${topo}<div class="win-tabs ios-tabs" role="tablist"><button role="tab" data-dev="sw" class="${cur === 'sw' ? 'on' : ''}">🔀 ${A.t(IOSX.sw)}</button><button role="tab" data-dev="r" class="${cur === 'r' ? 'on' : ''}">🧭 ${A.t(IOSX.r)}</button></div>
            <div class="term ios-term"><div class="bar"><i></i><i></i><i></i> ${A.esc(d().host)} · console</div><pre class="dr-out ios-out" aria-live="polite">${A.esc(out)}${out ? '\n' : ''}</pre><form class="dr-tf row"><span class="mono ios-pr">${A.esc(prompt(d(), tm()))}</span><input class="dr-ti mono ios-in" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="command" placeholder="?"></form></div>
            <p class="ios-keys"><small class="muted">${A.t(IOSX.quick)}:</small> ${['?', 'enable', 'conf t', 'end', 'show ip int brief', 'show run'].map(k => `<button class="btn small ghost" data-k="${k}">${k}</button>`).join('')}</p><p class="muted"><small>${A.t(IOSX.help)}</small></p>`;
          const o = body.querySelector('.ios-out'); o.scrollTop = o.scrollHeight;
          body.querySelectorAll('[data-dev]').forEach(b => b.onclick = () => { cur = b.dataset.dev; paint(true); });
          const inp = body.querySelector('.ios-in');
          const exec = v => { const t = tm(); const pr = prompt(d(), t); const r = run(st, d(), t, v); t.out.push(pr + v, ...r); if (t.out.length > 400) t.out = t.out.slice(-400); if (v.trim()) { hist.push(v); hi = hist.length; } paint(true); };
          body.querySelector('.dr-tf').onsubmit = ev => { ev.preventDefault(); exec(inp.value); };
          inp.onkeydown = ev => { if (ev.key === 'ArrowUp') { ev.preventDefault(); if (hi > 0) { hi--; inp.value = hist[hi]; } } else if (ev.key === 'ArrowDown') { ev.preventDefault(); if (hi < hist.length) { hi++; inp.value = hist[hi] || ''; } } };
          body.querySelectorAll('[data-k]').forEach(b => b.onclick = () => { if (b.dataset.k === '?') exec('?'); else { inp.value = b.dataset.k + (b.dataset.k.startsWith('show') ? '' : ' '); inp.focus(); if (b.dataset.k === 'enable' || b.dataset.k === 'end' || b.dataset.k.startsWith('show') || b.dataset.k === 'conf t') exec(b.dataset.k); } });
          if (focus) inp.focus({ preventScroll: true });
        };
        paint(false);
      });
      // test/debug hook
      V9._ios = { get st() { return st; }, run: (dev, line) => run(st, st[dev], term[dev], line), term: () => term, runCfg };
    } };
})();
