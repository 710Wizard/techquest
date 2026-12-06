/* Beta 1.2 batch 3: TechQuest Sandbox, a practice environment for networking, security and virtual machines (original, offline).
   A small simulated company network: internet host ext01, firewall/router fw01 (ufw + dnsmasq), LAN (ws01 your PC, hv01 KVM
   hypervisor, db01 PostgreSQL VM) and DMZ (web01 nginx VM). Real-style commands: ip, ping, traceroute, dig/nslookup, curl, ss, nmap,
   ssh, systemctl, journalctl, cat/tail/grep/sed, netplan, ufw route, virsh (list, start, shutdown, snapshots, setvcpus), virt-clone.
   Free play + 8 guided tasks + 7 break/fix incidents. Command output is in English, like real systems; everything else is trilingual. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const UIC = window.UIC || (() => '');
  const clone = o => JSON.parse(JSON.stringify(o));
  const NETS = { lan: '10.0.10.1', dmz: '10.0.20.1', wan: '203.0.113.1' };
  const netOf = ip => ip.startsWith('10.0.10.') ? 'lan' : ip.startsWith('10.0.20.') ? 'dmz' : 'wan';
  const FWIF = { '10.0.10.1': 'lan', '10.0.20.1': 'dmz', '198.51.100.2': 'wan' };
  const isIp = s => /^\d{1,3}(\.\d{1,3}){3}$/.test(s);
  const INDEX = '<h1>TechQuest Store</h1>\nOrders today: 1,284 (live from db01)';
  const DEFACED = '<h1>HACKED by xX_n0b0dy_Xx</h1>\nyour security is a joke';
  const AUTH = (n, x) => { const L = []; for (let i = 0; i < n; i++) L.push(`Dec  5 ${String(3 + (i >> 4)).padStart(2, '0')}:${String((i * 7) % 60).padStart(2, '0')}:${String((i * 13) % 60).padStart(2, '0')} web01 sshd[${4100 + i}]: Failed password for ${['root', 'admin', 'ubuntu', 'oracle'][i % 4]} from 203.0.113.66 port ${40000 + i * 37} ssh2`); L.splice(2, 0, 'Dec  5 08:12:44 web01 sshd[3990]: Accepted publickey for tech from 10.0.10.50 port 51022 ssh2: ED25519 SHA256:k3Q…'); if (x) L.push('Dec  5 22:41:09 web01 sshd[9120]: Accepted password for deploy from 203.0.113.66 port 48812 ssh2'); return L.join('\n') + '\n'; };
  const HOSTS0 = '10.0.10.1 fw01\n10.0.10.5 hv01\n10.0.10.20 db01\n10.0.10.50 ws01\n10.0.20.10 web01\n10.0.20.10 www.techquest.lab\n203.0.113.10 ext01\n';
  const NETPLAN = gw => `network:\n  version: 2\n  ethernets:\n    ens18:\n      addresses: [10.0.10.50/24]\n      routes:\n        - to: default\n          via: ${gw}\n      nameservers:\n        addresses: [10.0.10.1]\n`;
  const svc = (ports, en) => ({ ports, on: en !== false, en: en !== false });
  function world() {
    const w = {
      cur: 'ws01', stack: [], demand: 0.6, ev: {},
      hosts: {
        ext01: { ip: '203.0.113.10', gw: '203.0.113.1', dns: '1.1.1.1', up: true, os: 'Debian 12 (cloud VM on the internet)', svcs: { ssh: svc([22]) }, vcpu: 1, mem: 1 },
        cf: { ip: '1.1.1.1', gw: '', up: true, hidden: true, svcs: { dns: svc([53]), https: svc([443]) } },
        fw01: { ip: '10.0.10.1', gw: '198.51.100.1', dns: '127.0.0.1', up: true, vm: true, os: 'Ubuntu 24.04 LTS (firewall/router)', svcs: { ssh: svc([22]), dnsmasq: svc([53]) }, vcpu: 2, mem: 2 },
        ws01: { ip: '10.0.10.50', gw: '10.0.10.1', dns: '10.0.10.1', up: true, os: 'Ubuntu 24.04 LTS (your workstation)', svcs: {}, vcpu: 8, mem: 16 },
        hv01: { ip: '10.0.10.5', gw: '10.0.10.1', dns: '10.0.10.1', up: true, os: 'Ubuntu 24.04 LTS + KVM/libvirt (hypervisor)', svcs: { ssh: svc([22]), libvirtd: svc([]) }, vcpu: 32, mem: 128 },
        db01: { ip: '10.0.10.20', gw: '10.0.10.1', dns: '10.0.10.1', up: true, vm: true, os: 'Ubuntu 24.04 LTS (database VM)', svcs: { ssh: svc([22]), postgresql: svc([5432]) }, vcpu: 4, mem: 8 },
        web01: { ip: '10.0.20.10', gw: '10.0.20.1', dns: '10.0.20.1', up: true, vm: true, os: 'Ubuntu 24.04 LTS (web VM)', svcs: { ssh: svc([22]), nginx: svc([80, 443]) }, vcpu: 2, mem: 4 },
      },
      files: { fw01: { '/etc/dnsmasq.hosts': HOSTS0 }, ws01: { '/etc/netplan/01-lan.yaml': NETPLAN('10.0.10.1') }, web01: { '/var/www/html/index.html': INDEX, '/var/log/auth.log': AUTH(14) }, db01: {}, hv01: {}, ext01: {} },
      rules: [
        { act: 'allow', from: 'any', to: '10.0.20.10', port: 80, proto: 'tcp' }, { act: 'allow', from: 'any', to: '10.0.20.10', port: 443, proto: 'tcp' },
        { act: 'allow', from: 'any', to: '10.0.20.10', port: 22, proto: 'tcp' }, { act: 'allow', from: '10.0.20.0/24', to: '10.0.10.20', port: 5432, proto: 'tcp' },
        { act: 'allow', from: '10.0.10.0/24', to: 'any' }],
      snaps: {}, pend: {}, dns: {},
    };
    loadDns(w);
    ['web01', 'db01'].forEach(v => { w.snaps[v] = [{ name: 'nightly-0300', at: '2026-12-05 03:00:01', h: clone(w.hosts[v]), f: clone(w.files[v]) }]; });
    return w;
  }
  function loadDns(w) { w.dns = {}; (w.files.fw01['/etc/dnsmasq.hosts'] || '').split('\n').forEach(l => { const [ip, n] = l.trim().split(/\s+/); if (ip && n) w.dns[n] = ip; }); }
  const hostByIp = (w, ip) => { if (FWIF[ip]) return 'fw01'; return Object.keys(w.hosts).find(k => w.hosts[k].ip === ip) || null; };
  const inCidr = (ip, s) => s === 'any' || (s.endsWith('/24') ? ip.startsWith(s.split('/')[0].split('.').slice(0, 3).join('.') + '.') : ip === s.replace(/\/32$/, ''));
  function fwAllows(w, src, dst, port, proto) {
    for (const r of w.rules) {
      if (!inCidr(src, r.from) || !inCidr(dst, r.to)) continue;
      if (r.port != null) { if (proto === 'icmp' || r.port !== port) continue; if (r.proto && r.proto !== proto) continue; } else if (r.proto && r.proto !== proto) continue;
      return r.act === 'allow';
    }
    return false;
  }
  // result: ok | closed | filtered | down | nogw | noroute
  function reach(w, from, dst, port, proto) {
    proto = proto || 'tcp'; const h = w.hosts[from]; if (!h || !h.up) return 'down'; const fw = w.hosts.fw01;
    let dip = dst; const sn = from === 'fw01' ? (FWIF[dst] || netOf(dst)) : netOf(h.ip); const srcIp = from === 'fw01' ? '10.0.10.1' : h.ip;
    if (dst === '198.51.100.2' && from !== 'fw01') { if (!fw.up) return 'filtered'; if (proto === 'tcp' && [80, 443, 22].includes(port)) dip = '10.0.20.10'; else return 'filtered'; }
    else if (sn === 'wan' && netOf(dst) !== 'wan') return 'noroute';
    const dk = hostByIp(w, dip); const dn = FWIF[dip] || netOf(dip);
    const viaFw = from !== 'fw01' && (sn !== dn);
    if (viaFw && sn !== 'wan') { if (h.gw !== NETS[sn]) return 'nogw'; if (!fw.up) return 'nogw'; }
    if (dk === 'fw01' && from !== 'fw01') {
      if (!fw.up) return 'filtered';
      const allowIn = sn === 'lan' ? ['icmp', 22, 53] : sn === 'dmz' ? ['icmp', 53] : [];
      if (!allowIn.includes(proto === 'icmp' ? 'icmp' : port)) return 'filtered';
      if (proto === 'icmp') return 'ok'; const s = Object.values(fw.svcs).find(s => s.ports.includes(port)); return s && s.on ? 'ok' : 'closed';
    }
    if (!dk) return 'filtered';
    const d = w.hosts[dk];
    if (viaFw && from !== 'fw01') {
      if (sn === 'wan' && dn === 'lan') return 'filtered';
      if (!fwAllows(w, srcIp, dip, port, proto)) return 'filtered';
      if (dn !== 'wan' && d.up && d.gw !== NETS[dn]) return 'filtered';
    }
    if (!d.up) return 'down';
    if (proto === 'icmp') return 'ok';
    const s = Object.values(d.svcs).find(s => s.ports.includes(port)); return s && s.on ? 'ok' : 'closed';
  }
  function resolve(w, from, name) {
    if (isIp(name)) return { ip: name }; if (name === 'localhost') return { ip: w.hosts[from].ip };
    const h = w.hosts[from];
    if (netOf(h.ip) === 'wan') { const pub = { 'www.techquest.lab': '198.51.100.2', 'techquest.lab': '198.51.100.2', 'one.one.one.one': '1.1.1.1' }; return pub[name] ? { ip: pub[name], srv: '1.1.1.1' } : { err: 'nx' }; }
    if (from === 'fw01') { const ip = w.dns[name] || w.dns[name.replace(/\.techquest\.lab$/, '')]; return ip ? { ip, srv: '127.0.0.1' } : { err: 'nx' }; }
    const r = reach(w, from, h.dns, 53, 'udp'); if (r !== 'ok') return { err: 'timeout', srv: h.dns };
    const ip = w.dns[name] || w.dns[name.replace(/\.techquest\.lab$/, '')]; return ip ? { ip, srv: h.dns } : { err: 'nx', srv: h.dns };
  }
  const webHosts = w => ['web01', 'web02'].filter(k => w.hosts[k] && w.hosts[k].up && w.hosts[k].svcs.nginx && w.hosts[k].svcs.nginx.on);
  const totalV = w => webHosts(w).reduce((s, k) => s + w.hosts[k].vcpu, 0);
  const loadOf = (w, k) => { const t = totalV(w); return t && webHosts(w).includes(k) ? w.demand * w.hosts[k].vcpu / t : 0.02; };
  const slow = w => w.demand > totalV(w);
  function http(w, from, url, head) {
    const m = /^(?:(https?):\/\/)?([^\/:\s]+)(\/\S*)?$/.exec(url || ''); if (!m) return { out: 'curl: (3) URL using bad/illegal format or missing URL' };
    const scheme = m[1] || 'http', name = m[2], port = scheme === 'https' ? 443 : 80; const r = resolve(w, from, name);
    if (r.err) return { out: `curl: (6) Could not resolve host: ${name}` };
    const rc = reach(w, from, r.ip, port);
    if (rc === 'closed') return { out: `curl: (7) Failed to connect to ${name} port ${port} after 2 ms: Couldn't connect to server` };
    if (rc !== 'ok') return { out: `curl: (28) Failed to connect to ${name} port ${port} after 10002 ms: Timeout was reached` };
    let dk = hostByIp(w, r.ip === '198.51.100.2' ? '10.0.20.10' : r.ip); const d = w.hosts[dk];
    if (!d.svcs.nginx && !d.svcs.https) return { out: `curl: (52) Empty reply from server` };
    if (dk === 'cf') return { out: 'HTTP/2 200\nserver: cloudflare\n\n<!doctype html><title>1.1.1.1</title>', code: 200 };
    if (scheme === 'http') return { out: `HTTP/1.1 301 Moved Permanently\nServer: nginx/1.24.0 (Ubuntu)\nLocation: https://${name}/`, code: 301 };
    const sl = slow(w) && (dk === 'web01' || dk === 'web02'); const t = sl ? '9.84' : '0.08';
    const dbOk = reach(w, dk, '10.0.10.20', 5432) === 'ok';
    if (!dbOk) return { out: `HTTP/1.1 502 Bad Gateway\nServer: nginx/1.24.0 (Ubuntu)\n` + (head ? '' : `\n<h1>502 Bad Gateway</h1> upstream app: could not connect to database 10.0.10.20:5432`) + `\n(total time ${t} s)`, code: 502 };
    const body = (w.files[dk]['/var/www/html/index.html'] || '').replace(/<[^>]+>/g, '');
    return { out: `HTTP/1.1 200 OK\nServer: nginx/1.24.0 (Ubuntu)\nContent-Type: text/html\n` + (head ? '' : `\n${body}`) + `\n(total time ${t} s)`, code: 200, body, slow: sl };
  }
  const siteOk = (w, from) => { const r = http(w, from, 'https://www.techquest.lab'); return r.code === 200 && !r.slow && r.body.indexOf('TechQuest Store') >= 0; };
  const sshLocked = w => reach(w, 'ext01', '198.51.100.2', 22) !== 'ok' && reach(w, 'ws01', '10.0.20.10', 22) === 'ok' && reach(w, 'ext01', '198.51.100.2', 443) === 'ok';

  // ---------------- commands
  const PORTS = [[22, 'ssh', 'OpenSSH 9.6p1 Ubuntu 3ubuntu13'], [53, 'domain', 'dnsmasq 2.90'], [80, 'http', 'nginx 1.24.0 (Ubuntu)'], [443, 'https', 'nginx 1.24.0 (Ubuntu)'], [445, 'microsoft-ds', ''], [3389, 'ms-wbt-server', ''], [5432, 'postgresql', 'PostgreSQL DB 16.4']];
  const ifaces = (w, k) => { const h = w.hosts[k]; const mac = i => `52:54:00:${(k.charCodeAt(0) * 7 % 255).toString(16).padStart(2, '0')}:${(k.charCodeAt(2) * 3 % 255).toString(16).padStart(2, '0')}:0${i}`;
    const one = (n, dev, ip, i) => `${n}: ${dev}: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 state UP\n    link/ether ${mac(i)} brd ff:ff:ff:ff:ff:ff\n    inet ${ip}/24 brd ${ip.split('.').slice(0, 3).join('.')}.255 scope global ${dev}`;
    const lo = '1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 state UNKNOWN\n    inet 127.0.0.1/8 scope host lo';
    if (k === 'fw01') return [lo, one(2, 'ens18', '10.0.10.1', 1), one(3, 'ens19', '10.0.20.1', 2), one(4, 'ens20', '198.51.100.2', 3)].join('\n');
    if (k === 'hv01') return [lo, one(2, 'br0', h.ip, 1), '3: virbr0: <BROADCAST,MULTICAST,UP> mtu 1500\n    inet 192.168.122.1/24 scope global virbr0', ...Object.keys(w.hosts).filter(v => w.hosts[v].vm && w.hosts[v].up).map((v, i) => `${5 + i}: vnet${i}: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0   # ${v}`)].join('\n');
    return [lo, one(2, 'ens18', h.ip, 1)].join('\n'); };
  const routes = (w, k) => { const h = w.hosts[k]; if (k === 'fw01') return 'default via 198.51.100.1 dev ens20 proto static\n10.0.10.0/24 dev ens18 proto kernel scope link src 10.0.10.1\n10.0.20.0/24 dev ens19 proto kernel scope link src 10.0.20.1\n198.51.100.0/24 dev ens20 proto kernel scope link src 198.51.100.2';
    const n = h.ip.split('.').slice(0, 3).join('.') + '.0/24'; return `default via ${h.gw} dev ${k === 'hv01' ? 'br0' : 'ens18'} proto static\n${n} dev ${k === 'hv01' ? 'br0' : 'ens18'} proto kernel scope link src ${h.ip}`; };
  const svcName = s => ({ sshd: 'ssh', 'nginx.service': 'nginx', 'ssh.service': 'ssh', postgres: 'postgresql', 'postgresql.service': 'postgresql', 'dnsmasq.service': 'dnsmasq' }[s] || s);
  const status = (k, name, s) => `● ${name}.service - ${{ nginx: 'A high performance web server and a reverse proxy server', ssh: 'OpenBSD Secure Shell server', postgresql: 'PostgreSQL RDBMS', dnsmasq: 'dnsmasq - A lightweight DHCP and caching DNS server', libvirtd: 'libvirt legacy monolithic daemon' }[name] || name}\n     Loaded: loaded (/usr/lib/systemd/system/${name}.service; ${s.en ? 'enabled' : 'disabled'}; preset: enabled)\n     Active: ${s.on ? 'active (running) since Sat 2026-12-05 08:02:11 -03' : 'inactive (dead)'}` + (s.on ? `\n   Main PID: ${1000 + name.length * 37}` : '');
  const vms = w => Object.keys(w.hosts).filter(k => w.hosts[k].vm);
  const portScan = (w, from, ip, sv) => { const res = PORTS.map(([p, n, v]) => [p, n, v, reach(w, from, ip, p)]); const vis = res.filter(r => r[3] === 'ok' || r[3] === 'closed'); const up = vis.length || reach(w, from, ip, 0, 'icmp') === 'ok'; return { up, vis, filt: res.length - vis.length }; };

  function run(w, line, A) {
    const out = []; const p = s => out.push(s); const raw = line.trim(); if (!raw) return '';
    let sudo = false; let toks = raw.split(/\s+/); if (toks[0] === 'sudo') { sudo = true; toks = toks.slice(1); }
    const c = toks[0], a = toks.slice(1); const k = w.cur, h = w.hosts[k]; const need = () => { p(`${c}: permission denied (are you root?). Try again with sudo.`); return out.join('\n'); };
    const files = w.files[k] || (w.files[k] = {});
    switch (c) {
      case 'help': p(HELP); break;
      case 'clear': return '\u0000clear';
      case 'hostname': p(k); break;
      case 'whoami': p(sudo ? 'root' : 'tech'); break;
      case 'cat': { const f = a[0]; if (f === '/etc/os-release') p(`PRETTY_NAME="${h.os}"`); else if (f === '/etc/hostname') p(k); else if (f === '/etc/resolv.conf') p(`nameserver ${h.dns}\nsearch techquest.lab`); else if (files[f] != null) { p(files[f].replace(/\n$/, '')); if (f === '/var/log/auth.log') w.ev.authlog = 1; } else p(`cat: ${f || ''}: No such file or directory`); break; }
      case 'tail': case 'head': { const nI = a.indexOf('-n'); const n = nI >= 0 ? +a[nI + 1] : 10; const f = a.filter((x, i) => x !== '-n' && i !== nI + 1 && x !== '-f').pop(); if (files[f] == null) { p(`${c}: cannot open '${f}' for reading: No such file or directory`); break; } const L = files[f].replace(/\n$/, '').split('\n'); p((c === 'tail' ? L.slice(-n) : L.slice(0, n)).join('\n')); if (f === '/var/log/auth.log') w.ev.authlog = 1; break; }
      case 'grep': { const rest = a.filter(x => !/^-/.test(x)); const ci = a.includes('-i'); const cnt = a.includes('-c'); const pat = (rest[0] || '').replace(/^["']|["']$/g, ''); const f = rest[rest.length - 1]; if (files[f] == null) { p(`grep: ${f}: No such file or directory`); break; } const L = files[f].split('\n').filter(l => l && (ci ? l.toLowerCase().includes(pat.toLowerCase()) : l.includes(pat))); p(cnt ? String(L.length) : L.join('\n')); if (f === '/var/log/auth.log') w.ev.authlog = 1; break; }
      case 'ls': { const d = (a.filter(x => !/^-/.test(x))[0] || '/').replace(/\/$/, ''); const L = Object.keys(files).filter(f => f.startsWith(d + '/')).map(f => f.slice(d.length + 1).split('/')[0]); p([...new Set(L)].join('  ') || ''); break; }
      case 'sed': { const ex = /^'?s([\/|#])(.+?)\1(.*?)\1(g?)'?$/.exec((a.find(x => /^'?s[\/|#]/.test(x)) || '')); const f = a[a.length - 1]; if (!a.includes('-i') || !ex) { p('sed: this sandbox supports in-place edits: sed -i \'s/old/new/\' FILE'); break; } if (files[f] == null) { p(`sed: can't read ${f}: No such file or directory`); break; } if (f.startsWith('/etc') && !sudo) { p(`sed: couldn't open temporary file ${f.replace(/[^\/]+$/, '')}sedX1a2b3: Permission denied`); break; } files[f] = files[f].split(ex[2]).join(ex[3]); break; }
      case 'ip': { const sub = a[0] || ''; if (/^a/.test(sub)) { p(ifaces(w, k)); if (k === 'ws01') w.ev.ipa = 1; } else if (/^r/.test(sub)) { if (a[1] === 'replace' || a[1] === 'add' || a[1] === 'change') { if (!sudo) return need(); const v = a.indexOf('via'); if (a[2] !== 'default' || v < 0) { p('Error: this sandbox supports: ip route replace default via GATEWAY'); break; } h.gw = a[v + 1]; } else { p(routes(w, k)); if (k === 'ws01') w.ev.ipr = 1; } } else p('Usage: ip addr | ip route [replace default via GATEWAY]'); break; }
      case 'netplan': { if (a[0] !== 'apply') { p('Usage: netplan apply'); break; } if (!sudo) return need(); const f = files['/etc/netplan/01-lan.yaml']; const m = f && /via:\s*([\d.]+)/.exec(f); if (m) h.gw = m[1]; break; }
      case 'ping': { const cI = a.indexOf('-c'); const cj = a.find(x => /^-c\d+$/.test(x)); const n = Math.min(cj ? +cj.slice(2) : cI >= 0 ? +a[cI + 1] || 4 : 4, 6); const t = a.filter((x, i) => !/^-/.test(x) && i !== cI + 1)[0]; if (!t) { p('ping: usage error: Destination address required'); break; } const r = resolve(w, k, t); if (r.err) { p(`ping: ${t}: ${r.err === 'nx' ? 'Name or service not known' : 'Temporary failure in name resolution'}`); break; } const rc = reach(w, k, r.ip, 0, 'icmp'); p(`PING ${t} (${r.ip}) 56(84) bytes of data.`);
        if (rc === 'ok') { for (let i = 1; i <= n; i++) p(`64 bytes from ${r.ip}: icmp_seq=${i} ttl=${netOf(r.ip) === netOf(h.ip) ? 64 : 63} time=${(0.3 + i * 0.07).toFixed(2)} ms`); p(`\n--- ${t} ping statistics ---\n${n} packets transmitted, ${n} received, 0% packet loss`); if (!isIp(t) && k === 'ws01' && /web01/.test(t)) w.ev.pingname = 1; }
        else if (rc === 'nogw' || rc === 'noroute') { p(`From ${h.ip} icmp_seq=1 Destination Host Unreachable`); p(`\n--- ${t} ping statistics ---\n${n} packets transmitted, 0 received, +${n} errors, 100% packet loss`); }
        else p(`\n--- ${t} ping statistics ---\n${n} packets transmitted, 0 received, 100% packet loss`); break; }
      case 'traceroute': case 'tracepath': { const t = a[0]; const r = t && resolve(w, k, t); if (!r || r.err) { p(`${t || ''}: Name or service not known`); break; } p(`traceroute to ${t} (${r.ip}), 30 hops max`); const cross = netOf(r.ip) !== netOf(h.ip) && k !== 'fw01'; const rc = reach(w, k, r.ip, 0, 'icmp');
        if (cross) { if (h.gw !== NETS[netOf(h.ip)] && netOf(h.ip) !== 'wan') { p(' 1  * * *\n 2  * * *\n 3  * * *   (no reply: check your default gateway)'); break; } p(` 1  ${netOf(h.ip) === 'wan' ? '203.0.113.1' : h.gw}  0.41 ms`); if (netOf(h.ip) === 'wan') p(' 2  198.51.100.1  6.12 ms'); }
        p(rc === 'ok' ? ` ${cross ? (netOf(h.ip) === 'wan' ? 3 : 2) : 1}  ${r.ip}  0.92 ms` : ` ${cross ? 2 : 1}  * * *\n ${cross ? 3 : 2}  * * *`); break; }
      case 'dig': case 'nslookup': case 'host': { const t = a.filter(x => !/^[-+@]/.test(x))[0]; if (!t) { p(`Usage: ${c} NAME`); break; } const r = resolve(w, k, t);
        if (r.err === 'timeout') p(c === 'dig' ? `;; communications error to ${r.srv}#53: timed out\n;; no servers could be reached` : `;; connection timed out; no servers could be reached`);
        else if (r.err) p(c === 'dig' ? `;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN\n;; SERVER: ${r.srv}#53` : `** server can't find ${t}: NXDOMAIN`);
        else p(c === 'dig' ? `;; ->>HEADER<<- opcode: QUERY, status: NOERROR\n;; ANSWER SECTION:\n${t}.\t\t300\tIN\tA\t${r.ip}\n\n;; SERVER: ${r.srv}#53` : c === 'host' ? `${t} has address ${r.ip}` : `Server:\t\t${r.srv}\nAddress:\t${r.srv}#53\n\nName:\t${t}\nAddress: ${r.ip}`); break; }
      case 'curl': case 'wget': { const head = a.includes('-I') || a.includes('--head'); const u = a.filter(x => !/^-/.test(x))[0]; const r = http(w, k, u, head); p(r.out); break; }
      case 'ss': case 'netstat': { const L = Object.keys(h.svcs).filter(n => h.svcs[n].on).flatMap(n => h.svcs[n].ports.map(pt => `LISTEN 0      ${n === 'nginx' ? 511 : 128}    0.0.0.0:${pt}`.padEnd(34) + `0.0.0.0:*    users:(("${n === 'ssh' ? 'sshd' : n}",pid=${900 + pt % 97},fd=3))`)); p('State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process\n' + (L.join('\n') || '(no listening TCP sockets)')); break; }
      case 'nmap': { const sv = a.includes('-sV') || a.includes('-A'); const t = a.filter(x => !/^-/.test(x))[0]; if (!t) { p('Usage: nmap [-sV] TARGET   (an IP, a name or a /24 network)'); break; } p('Starting Nmap 7.94SVN ( https://nmap.org )');
        let targets = [];
        if (/\/24$/.test(t)) { const pre = t.split('/')[0].split('.').slice(0, 3).join('.') + '.'; targets = [...new Set(Object.keys(FWIF).filter(ip => ip.startsWith(pre)).concat(Object.values(w.hosts).filter(x => !x.hidden && x.ip.startsWith(pre)).map(x => x.ip)))].map(ip => ({ ip, name: Object.keys(w.dns).find(n => w.dns[n] === ip && !n.includes('.')) })); }
        else { const r = resolve(w, k, t); if (r.err) { p(`Failed to resolve "${t}".\nWARNING: No targets were specified, so 0 hosts scanned.`); break; } targets = [{ ip: r.ip, name: isIp(t) ? null : t }]; }
        let upN = 0; targets.forEach(T => { const s = portScan(w, k, T.ip, sv); if (!s.up) return; upN++; p(`\nNmap scan report for ${T.name ? `${T.name} (${T.ip})` : T.ip}\nHost is up (0.00${Math.floor(30 + T.ip.length * 3)}s latency).`); if (s.filt) p(`Not shown: ${s.filt + 993} filtered tcp ports (no-response)`); else p('Not shown: 993 closed tcp ports (reset)');
          if (s.vis.length) { p(`PORT     STATE  SERVICE${sv ? '       VERSION' : ''}`); s.vis.forEach(([pt, n, v, st]) => p(`${(pt + '/tcp').padEnd(9)}${(st === 'ok' ? 'open' : 'closed').padEnd(7)}${sv ? n.padEnd(14) + (st === 'ok' ? v : '') : n}`)); } });
        p(`\nNmap done: ${targets.length} IP address${targets.length > 1 ? 'es' : ''} (${upN} host${upN === 1 ? '' : 's'} up) scanned in ${(2 + targets.length * 1.7).toFixed(2)} seconds`);
        if (k === 'ws01' && upN && targets.some(T => netOf(T.ip) === 'dmz')) w.ev.nmapin = 1; if (k === 'ext01' && upN) w.ev.nmapout = 1; break; }
      case 'ssh': { const t = (a.filter(x => !/^-/.test(x))[0] || '').replace(/^.*@/, ''); if (!t) { p('usage: ssh [user@]hostname'); break; } if (t === k) { p('(you are already on ' + k + ')'); break; } const r = resolve(w, k, t); if (r.err) { p(`ssh: Could not resolve hostname ${t}: ${r.err === 'nx' ? 'Name or service not known' : 'Temporary failure in name resolution'}`); break; } const rc = reach(w, k, r.ip, 22);
        if (rc === 'closed') { p(`ssh: connect to host ${t} port 22: Connection refused`); break; } if (rc !== 'ok') { p(`ssh: connect to host ${t} port 22: ${rc === 'nogw' || rc === 'noroute' ? 'No route to host' : 'Connection timed out'}`); break; }
        if (k === 'ext01') { p(`tech@${t}: Permission denied (publickey).\n# Your outside test host has no key for this server, but port 22 answered: anyone on the internet can try to log in.`); w.ev.sshout = 1; break; }
        const dk = r.ip === '198.51.100.2' ? 'web01' : hostByIp(w, r.ip); w.stack.push(k); w.cur = dk; p(`Welcome to ${w.hosts[dk].os}\nLast login: Sat Dec  5 08:12:44 2026 from ${h.ip}`); break; }
      case 'exit': case 'logout': if (w.stack.length) { p(`logout\nConnection to ${k} closed.`); w.cur = w.stack.pop(); } else p('(this is your own workstation: nothing to exit)'); break;
      case 'systemctl': { const act = a[0], n = svcName(a[1] || ''); if (act === 'list-units' || !act) { p(Object.keys(h.svcs).map(x => `${(x + '.service').padEnd(20)} loaded ${h.svcs[x].on ? 'active   running' : 'inactive dead   '}`).join('\n') || '(no services)'); break; } const s = h.svcs[n]; if (!s) { p(`Unit ${a[1] || ''}.service could not be found.`); break; }
        if (act === 'status' || act === 'is-active' || act === 'is-enabled') { p(act === 'status' ? status(k, n, s) : act === 'is-active' ? (s.on ? 'active' : 'inactive') : (s.en ? 'enabled' : 'disabled')); break; }
        if (!['start', 'stop', 'restart', 'reload', 'enable', 'disable'].includes(act)) { p(`Unknown command verb ${act}.`); break; }
        if (!sudo) { p(`Failed to ${act} ${n}.service: Access denied\nSee system logs and 'systemctl status ${n}.service' for details.`); break; }
        if (act === 'start' || act === 'restart' || act === 'reload') s.on = true; if (act === 'stop') s.on = false; if (act === 'enable') { s.en = true; if (a.includes('--now')) s.on = true; p(`Created symlink /etc/systemd/system/multi-user.target.wants/${n}.service → /usr/lib/systemd/system/${n}.service.`); } if (act === 'disable') { s.en = false; p(`Removed "/etc/systemd/system/multi-user.target.wants/${n}.service".`); }
        if (n === 'dnsmasq' && k === 'fw01' && s.on) loadDns(w); w.ev.svc = 1; break; }
      case 'journalctl': { const n = svcName(a[a.indexOf('-u') + 1] || ''); const s = h.svcs[n]; if (!s) { p('-- No entries --'); break; } p(s.on ? `Dec 05 08:02:11 ${k} systemd[1]: Started ${n}.service.` : `Dec 05 21:58:03 ${k} systemd[1]: Stopping ${n}.service...\nDec 05 21:58:03 ${k} systemd[1]: ${n}.service: Deactivated successfully.\nDec 05 21:58:03 ${k} systemd[1]: Stopped ${n}.service.` + (s.en ? '' : `\nDec 05 21:58:09 ${k} systemd[1]: Reloading (someone ran: systemctl disable ${n}).`)); break; }
      case 'uptime': { const l = loadOf(w, k); p(` 22:44:31 up 6 days,  3:02,  1 user,  load average: ${l.toFixed(2)}, ${(l * 0.96).toFixed(2)}, ${(l * 0.9).toFixed(2)}`); break; }
      case 'top': case 'htop': case 'nproc': case 'lscpu': case 'free': { const l = loadOf(w, k); if (c === 'nproc') { p(String(h.vcpu)); break; } if (c === 'free') { p(`               total        used        free\nMem:           ${h.mem}Gi       ${(h.mem * 0.41).toFixed(1)}Gi       ${(h.mem * 0.59).toFixed(1)}Gi`); break; } if (c === 'lscpu') { p(`CPU(s):        ${h.vcpu}\nModel name:    ${h.vm ? 'QEMU Virtual CPU version 2.5+' : 'AMD EPYC 7313P 16-Core Processor'}\nHypervisor vendor: ${h.vm ? 'KVM' : '(none)'}\nVirtualization type: ${h.vm ? 'full' : '(none)'}`); break; }
        p(`top - 22:44:31 up 6 days, load average: ${l.toFixed(2)}\n%Cpu(s): ${Math.min(99.7, l / h.vcpu * 100).toFixed(1)} us   (${h.vcpu} vCPU)\nMiB Mem : ${h.mem * 1024} total\n    PID USER   %CPU COMMAND\n${h.svcs.nginx && h.svcs.nginx.on ? `   1201 www-data ${Math.min(99.7 * h.vcpu, l * 100).toFixed(1).padStart(5)} nginx: worker process\n` : ''}    812 root     0.3 systemd-journald`); break; }
      case 'ufw': { if (k !== 'fw01') { p('ufw is managed on the firewall (fw01). Try: ssh fw01'); break; } if (!sudo) { p('ERROR: You need to be root to run this script'); break; } out.push(ufw(w, a)); break; }
      case 'virsh': { if (k !== 'hv01') { p(`Command 'virsh' not found here. VMs are managed on the hypervisor: ssh hv01`); break; } out.push(virsh(w, a)); break; }
      case 'virt-clone': { if (k !== 'hv01') { p(`Command 'virt-clone' not found here. Try on the hypervisor: ssh hv01`); break; } const o = a[a.indexOf('--original') + 1], n = a[a.indexOf('--name') + 1]; if (a.indexOf('--original') < 0 || a.indexOf('--name') < 0) { p('usage: virt-clone --original VM --name NEW --auto-clone'); break; } if (!w.hosts[o] || !w.hosts[o].vm) { p(`ERROR    Domain '${o}' was not found.`); break; } if (w.hosts[n]) { p(`ERROR    Domain '${n}' already exists.`); break; } if (w.hosts[o].up) { p(`ERROR    Domain with devices to clone must be paused or shutoff.`); break; } if (n !== 'web02') { p(`# In this sandbox, clone web01 as web02 (the DHCP reservation for web02 is 10.0.20.11).`); break; }
        w.hosts.web02 = Object.assign(clone(w.hosts[o]), { ip: '10.0.20.11', up: false }); w.files.web02 = clone(w.files[o]); p(`Allocating 'web02.qcow2'              | 20 GB  00:00:07\n\nClone 'web02' created successfully.`); break; }
      case 'shutdown': case 'reboot': case 'poweroff': p(`# Shut VMs down from the hypervisor instead: ssh hv01, then virsh shutdown ${k}`); break;
      case 'history': p((w.hist || []).map((x, i) => `${String(i + 1).padStart(5)}  ${x}`).join('\n')); break;
      case 'passwd': case 'apt': case 'nano': case 'vi': case 'vim': p(`# Not available in this sandbox. Use: cat, grep, tail, sed -i 's/old/new/' FILE`); break;
      default: p(`${c}: command not found   (type help)`);
    }
    return out.join('\n');
  }
  function ufw(w, a) {
    const fmt = r => `${(r.to === 'any' ? 'Anywhere' : r.to) + (r.port ? ` ${r.port}/${r.proto || 'tcp'}` : '')}`.padEnd(26) + (r.act.toUpperCase() + ' FWD').padEnd(12) + (r.from === 'any' ? 'Anywhere' : r.from);
    if (a[0] === 'status') return `Status: active\nDefault: deny (incoming), allow (outgoing), deny (routed)\n\n     To                        Action      From\n     --                        ------      ----\n` + w.rules.map((r, i) => `[${String(i + 1).padStart(2)}] ${fmt(r)}`).join('\n');
    if (a[0] === 'reload') return 'Firewall reloaded';
    if (a[0] !== 'route') return (/^(allow|deny|reject|limit)$/.test(a[0]) ? 'Rule added\nRule added (v6)\n# Note: plain "ufw allow/deny" rules protect fw01 itself. Traffic passing THROUGH the firewall to other servers uses "ufw route".' : 'Usage: ufw status numbered | ufw route [insert N] allow|deny [proto tcp] [from X] [to Y] [port N] | ufw route delete N');
    const b = a.slice(1);
    if (b[0] === 'delete') { const n = +b[1]; if (!(n >= 1 && n <= w.rules.length)) return `ERROR: Could not find rule '${b[1] || ''}'`; const r = w.rules.splice(n - 1, 1)[0]; return `Deleting:\n route ${r.act} from ${r.from} to ${r.to}${r.port ? ' port ' + r.port : ''}\nRule deleted`; }
    let pos = w.rules.length; let i = 0; if (b[0] === 'insert') { pos = Math.max(0, Math.min(w.rules.length, (+b[1] || 1) - 1)); i = 2; }
    const act = b[i]; if (!/^(allow|deny|reject)$/.test(act || '')) return 'ERROR: Wrong number of arguments';
    const r = { act: act === 'reject' ? 'deny' : act, from: 'any', to: 'any' }; for (let j = i + 1; j < b.length; j++) { const x = b[j], y = b[j + 1]; if (x === 'from') { r.from = y; j++; } else if (x === 'to') { r.to = y; j++; } else if (x === 'port') { r.port = +y; r.proto = r.proto || 'tcp'; j++; } else if (x === 'proto') { r.proto = y; j++; } else if (/^\d+(\/tcp|\/udp)?$/.test(x)) { r.port = parseInt(x); r.proto = x.includes('udp') ? 'udp' : 'tcp'; } else if (x === 'in' || x === 'out' || x === 'on') { j += x === 'on' ? 1 : 0; } else return `ERROR: Invalid token '${x}'`; }
    ['from', 'to'].forEach(z => { if (r[z] === 'anywhere' || r[z] === 'Anywhere') r[z] = 'any'; });
    if (![r.from, r.to].every(v => v === 'any' || /^\d{1,3}(\.\d{1,3}){3}(\/(24|32))?$/.test(v))) return 'ERROR: Bad source or destination address (use an IP like 10.0.20.10 or a network like 10.0.10.0/24)';
    w.rules.splice(pos, 0, r); return pos < w.rules.length - 1 ? 'Rule inserted' : 'Rule added';
  }
  function virsh(w, a) {
    const vm = a[1]; const V = vm && w.hosts[vm] && w.hosts[vm].vm ? w.hosts[vm] : null; const nf = () => `error: failed to get domain '${vm || ''}'`;
    switch (a[0]) {
      case 'list': { const L = vms(w).filter(v => a.includes('--all') || w.hosts[v].up); return ' Id   Name    State\n-----------------------------\n' + L.map((v, i) => ` ${w.hosts[v].up ? String(i + 1).padEnd(4) : '-   '} ${v.padEnd(7)} ${w.hosts[v].up ? 'running' : 'shut off'}`).join('\n'); }
      case 'start': { if (!V) return nf(); if (V.up) return 'error: Failed to start domain \'' + vm + '\'\nerror: Requested operation is not valid: domain is already running'; const pd = w.pend[vm]; if (pd) { Object.assign(V, pd); delete w.pend[vm]; } V.up = true; Object.values(V.svcs).forEach(s => { s.on = s.en; }); return `Domain '${vm}' started`; }
      case 'shutdown': case 'destroy': { if (!V) return nf(); if (!V.up) return `error: Requested operation is not valid: domain is not running`; V.up = false; return a[0] === 'destroy' ? `Domain '${vm}' destroyed` : `Domain '${vm}' is being shutdown` + (vm === 'fw01' ? '\n# Careful: fw01 routes and filters ALL traffic between LAN, DMZ and the internet.' : ''); }
      case 'reboot': { if (!V) return nf(); if (!V.up) return 'error: domain is not running'; Object.values(V.svcs).forEach(s => { s.on = s.en; }); return `Domain '${vm}' is being rebooted` + (w.pend[vm] ? '\n# Note: a guest reboot keeps the same VM process; --config changes apply after shutdown + start.' : ''); }
      case 'dominfo': { if (!V) return nf(); return `Name:           ${vm}\nState:          ${V.up ? 'running' : 'shut off'}\nCPU(s):         ${V.vcpu}\nMax memory:     ${V.mem * 1048576} KiB\nAutostart:      enable\nPersistent:     yes` + (w.pend[vm] ? `\n# Pending at next start: ${Object.entries(w.pend[vm]).map(([x, y]) => x + '=' + y).join(', ')}` : ''); }
      case 'setvcpus': case 'setmem': case 'setmaxmem': { if (!V) return nf(); const n = parseInt(a[2]); if (!(n > 0) || n > 16) return 'error: invalid argument'; const key = a[0] === 'setvcpus' ? 'vcpu' : 'mem'; if (!a.includes('--config') && V.up) return a[0] === 'setvcpus' ? `error: requested vcpus is greater than max allowable vcpus for the live domain: ${n} > ${V.vcpu}\n# Add --config: the change is saved and applies at the next start.` : 'error: cannot set memory higher than max memory of a running domain. Use --config.'; if (!V.up) { V[key] = n; return ''; } (w.pend[vm] = w.pend[vm] || {})[key] = n; return `# Saved to ${vm}'s configuration. It applies after: virsh shutdown ${vm} && virsh start ${vm}`; }
      case 'snapshot-create-as': { if (!V) return nf(); const n = a[2] || ('snap-' + Date.now() % 10000); (w.snaps[vm] = w.snaps[vm] || []).push({ name: n, at: '2026-12-05 22:4' + (w.snaps[vm].length % 10) + ':00', h: clone(V), f: clone(w.files[vm] || {}) }); if (vm === 'web01') w.ev.snap = 1; return `Domain snapshot ${n} created`; }
      case 'snapshot-list': { if (!V) return nf(); return ' Name             Creation Time               State\n---------------------------------------------------------\n' + (w.snaps[vm] || []).map(s => ` ${s.name.padEnd(16)} ${s.at} -0300   ${s.h.up ? 'running' : 'shutoff'}`).join('\n'); }
      case 'snapshot-revert': { if (!V) return nf(); const n = a[2] === '--snapshotname' ? a[3] : a[2]; const s = (w.snaps[vm] || []).find(x => x.name === n); if (!s) return `error: Domain snapshot not found: no domain snapshot with matching name '${n || ''}'`; w.hosts[vm] = clone(s.h); w.files[vm] = clone(s.f); return `# ${vm} reverted to '${n}'. Anything changed after ${s.at} on this VM is gone.`; }
      case 'snapshot-delete': { if (!V) return nf(); const L = w.snaps[vm] || []; const i = L.findIndex(x => x.name === a[2]); if (i < 0) return 'error: snapshot not found'; L.splice(i, 1); return `Domain snapshot ${a[2]} deleted`; }
      default: return 'Usage: virsh list --all | start VM | shutdown VM | destroy VM | reboot VM | dominfo VM | setvcpus VM N --config | setmem VM NG --config | snapshot-create-as VM NAME | snapshot-list VM | snapshot-revert VM NAME';
    }
  }
  const HELP = `Network:   ip a · ip route · ping HOST · traceroute HOST · dig NAME · nslookup NAME · curl https://NAME · ss -tlnp
Security:  nmap [-sV] TARGET · sudo ufw status numbered · sudo ufw route [insert N] allow|deny from X to Y port N · sudo ufw route delete N
           tail -n 20 /var/log/auth.log · grep "Failed" /var/log/auth.log
Servers:   ssh HOST · exit · systemctl status|start|stop|restart|enable SERVICE (use sudo to change) · journalctl -u SERVICE
           cat FILE · sudo sed -i 's/old/new/' FILE · uptime · top · nproc · free
           sudo netplan apply · sudo ip route replace default via GATEWAY
VMs (hv01): virsh list --all · virsh start|shutdown|reboot|dominfo VM · virsh setvcpus VM N --config
           virsh snapshot-create-as VM NAME · virsh snapshot-list VM · virsh snapshot-revert VM NAME
           virt-clone --original web01 --name web02 --auto-clone
Hosts:     ext01 (internet) · fw01 10.0.10.1 / 10.0.20.1 / 198.51.100.2 · ws01 10.0.10.50 (you) · hv01 10.0.10.5 · db01 10.0.10.20 · web01 10.0.20.10
Website:   https://www.techquest.lab (public IP 198.51.100.2, forwarded to web01)`;

  // ---------------- tasks & incidents
  const TASKS = [
    { id: 'ipa', t: `Find your workstation's IP address and default gateway.|Descubra o IP e o gateway padrão da sua estação.|Descubre la IP y la puerta de enlace de tu estación.`, h: 'ip a · ip route', ok: w => w.ev.ipa && w.ev.ipr },
    { id: 'ping', t: `Ping the web server by name (web01).|Faça ping no servidor web pelo nome (web01).|Haz ping al servidor web por nombre (web01).`, h: 'ping web01', ok: w => w.ev.pingname },
    { id: 'scan', t: `From inside, scan the DMZ (10.0.20.0/24) and list web01's open ports.|De dentro, varra a DMZ (10.0.20.0/24) e veja as portas abertas do web01.|Desde adentro, escanea la DMZ (10.0.20.0/24) y mira los puertos abiertos de web01.`, h: 'nmap 10.0.20.0/24', ok: w => w.ev.nmapin },
    { id: 'out', t: `Become the attacker: from ext01 on the internet, scan www.techquest.lab.|Seja o atacante: do ext01 na internet, varra www.techquest.lab.|Sé el atacante: desde ext01 en internet, escanea www.techquest.lab.`, h: 'ssh ext01 → nmap www.techquest.lab', ok: w => w.ev.nmapout },
    { id: 'log', t: `Read web01's SSH log and find who keeps trying to log in.|Leia o log de SSH do web01 e descubra quem fica tentando entrar.|Lee el registro SSH de web01 y descubre quién intenta entrar.`, h: 'ssh web01 → grep Failed /var/log/auth.log', ok: w => w.ev.authlog },
    { id: 'lock', t: `Close SSH to web01 from the internet, keep it open from the LAN, and keep the website up.|Feche o SSH do web01 para a internet, mantenha aberto para a LAN e o site no ar.|Cierra SSH a web01 desde internet, mantenlo abierto desde la LAN y el sitio arriba.`, h: 'ssh fw01 → sudo ufw status numbered → sudo ufw route delete 3', ok: w => sshLocked(w) },
    { id: 'snap', t: `Before changing a VM, take a snapshot of web01 on the hypervisor.|Antes de mexer numa VM, tire um snapshot do web01 no hipervisor.|Antes de cambiar una VM, toma un snapshot de web01 en el hipervisor.`, h: 'ssh hv01 → virsh snapshot-create-as web01 before-change', ok: w => w.ev.snap },
    { id: 'clone', t: `Scale out: clone web01 into web02, start both, and check https://10.0.20.11 answers.|Escale: clone o web01 como web02, ligue os dois e confira se https://10.0.20.11 responde.|Escala: clona web01 como web02, enciende ambos y comprueba que https://10.0.20.11 responde.`, h: 'virsh shutdown web01 → virt-clone --original web01 --name web02 --auto-clone → virsh start web01 → virsh start web02', ok: w => w.hosts.web02 && w.hosts.web02.up && w.hosts.web01.up && reach(w, 'ws01', '10.0.20.11', 443) === 'ok' },
  ];
  const INC = [
    { id: 'down', t: `Website down|Site fora do ar|Sitio caído`, tk: `Ticket #4812: "The store website gives an error since last night." Start from your workstation.|Chamado #4812: "O site da loja dá erro desde ontem à noite." Comece pela sua estação.|Ticket #4812: "El sitio de la tienda da error desde anoche." Empieza desde tu estación.`,
      ap: w => { const s = w.hosts.web01.svcs.nginx; s.on = false; s.en = false; }, ok: w => siteOk(w, 'ws01') && w.hosts.web01.svcs.nginx.en,
      hint: `curl → "Couldn't connect" means nothing is listening. ssh web01, systemctl status nginx. Start it AND enable it, or it dies at the next reboot.|curl → "Couldn't connect" quer dizer que nada está escutando. ssh web01, systemctl status nginx. Inicie E habilite, senão morre no próximo reboot.|curl → "Couldn't connect" significa que nada está escuchando. ssh web01, systemctl status nginx. Inícialo Y habilítalo, o muere en el próximo reinicio.`,
      les: `Connection refused = the host answered but no service was listening. "disabled" meant it would stay down after every reboot: always check both.|Conexão recusada = o host respondeu mas nenhum serviço escutava. "disabled" significava que ficaria parado após todo reboot: confira sempre os dois.|Conexión rechazada = el host respondió pero ningún servicio escuchaba. "disabled" significaba que seguiría caído tras cada reinicio: revisa siempre ambos.` },
    { id: 'gw', t: `Nothing works from my PC|Nada funciona no meu PC|Nada funciona en mi PC`, tk: `Ticket #4813: "After an update, my PC can't open the website or anything outside, but the database server answers." You are on that PC (ws01).|Chamado #4813: "Depois de uma atualização, meu PC não abre o site nem nada fora, mas o servidor de banco responde." Você está nesse PC (ws01).|Ticket #4813: "Tras una actualización, mi PC no abre el sitio ni nada afuera, pero el servidor de base de datos responde." Estás en esa PC (ws01).`,
      ap: w => { w.hosts.ws01.gw = '10.0.10.254'; w.files.ws01['/etc/netplan/01-lan.yaml'] = NETPLAN('10.0.10.254'); }, ok: w => w.hosts.ws01.gw === '10.0.10.1' && /via: 10\.0\.10\.1\n/.test(w.files.ws01['/etc/netplan/01-lan.yaml']) && siteOk(w, 'ws01'),
      hint: `Same-subnet hosts work, other subnets don't: suspect the default gateway. ip route; cat /etc/netplan/01-lan.yaml; fix it with sudo sed -i, then sudo netplan apply.|Hosts da mesma sub-rede funcionam, outras não: suspeite do gateway padrão. ip route; cat /etc/netplan/01-lan.yaml; corrija com sudo sed -i e depois sudo netplan apply.|Los hosts de la misma subred funcionan, otras no: sospecha de la puerta de enlace. ip route; cat /etc/netplan/01-lan.yaml; corrige con sudo sed -i y luego sudo netplan apply.`,
      les: `A wrong gateway breaks only traffic leaving the subnet. "ip route replace" fixes it until the next reboot; fixing the netplan file makes it permanent.|Um gateway errado quebra só o tráfego que sai da sub-rede. "ip route replace" resolve até o próximo reboot; corrigir o arquivo do netplan deixa permanente.|Una puerta de enlace incorrecta rompe solo el tráfico que sale de la subred. "ip route replace" lo arregla hasta el próximo reinicio; corregir el archivo de netplan lo hace permanente.` },
    { id: 'dns', t: `Name fails, IP works|Nome falha, IP funciona|El nombre falla, la IP funciona`, tk: `Ticket #4814: "https://www.techquest.lab times out, but a colleague says https://10.0.20.10 works."|Chamado #4814: "https://www.techquest.lab dá timeout, mas um colega diz que https://10.0.20.10 funciona."|Ticket #4814: "https://www.techquest.lab da tiempo de espera, pero un colega dice que https://10.0.20.10 funciona."`,
      ap: w => { w.files.fw01['/etc/dnsmasq.hosts'] = HOSTS0.replace('10.0.20.10 www.techquest.lab', '10.0.20.99 www.techquest.lab'); loadDns(w); }, ok: w => { const r = resolve(w, 'ws01', 'www.techquest.lab'); return r.ip === '10.0.20.10' && siteOk(w, 'ws01'); },
      hint: `dig www.techquest.lab shows which IP DNS returns. The DNS server is dnsmasq on fw01: fix /etc/dnsmasq.hosts with sudo sed -i, then sudo systemctl restart dnsmasq.|dig www.techquest.lab mostra o IP que o DNS devolve. O DNS é o dnsmasq no fw01: corrija /etc/dnsmasq.hosts com sudo sed -i e depois sudo systemctl restart dnsmasq.|dig www.techquest.lab muestra la IP que devuelve el DNS. El DNS es dnsmasq en fw01: corrige /etc/dnsmasq.hosts con sudo sed -i y luego sudo systemctl restart dnsmasq.`,
      les: `"IP works, name doesn't" is DNS almost every time. Editing the file wasn't enough: the service only reads it when it restarts.|"IP funciona, nome não" é DNS quase sempre. Editar o arquivo não bastou: o serviço só lê quando reinicia.|"La IP funciona, el nombre no" es DNS casi siempre. Editar el archivo no bastó: el servicio solo lo lee al reiniciar.` },
    { id: 'db', t: `502 Bad Gateway|502 Bad Gateway|502 Bad Gateway`, tk: `Ticket #4815: "The website opens but shows 502 Bad Gateway." Monitoring also shows a VM missing.|Chamado #4815: "O site abre mas mostra 502 Bad Gateway." O monitoramento também mostra uma VM sumida.|Ticket #4815: "El sitio abre pero muestra 502 Bad Gateway." El monitoreo también muestra una VM faltante.`,
      ap: w => { w.hosts.db01.up = false; }, ok: w => w.hosts.db01.up && siteOk(w, 'ws01'),
      hint: `curl shows the app can't reach the database 10.0.10.20. ping db01 fails. ssh hv01; virsh list --all; virsh start db01.|O curl mostra que o app não alcança o banco 10.0.10.20. ping db01 falha. ssh hv01; virsh list --all; virsh start db01.|curl muestra que la app no llega a la base 10.0.10.20. ping db01 falla. ssh hv01; virsh list --all; virsh start db01.`,
      les: `502 means the web server is fine but something behind it (here, the database VM) is not. Follow the chain one hop at a time.|502 significa que o servidor web está bem, mas algo atrás dele (aqui, a VM do banco) não. Siga a corrente um salto por vez.|502 significa que el servidor web está bien pero algo detrás (aquí, la VM de la base) no. Sigue la cadena un salto a la vez.` },
    { id: 'brute', t: `SSH brute force|Força bruta no SSH|Fuerza bruta en SSH`, tk: `Security alert: thousands of failed SSH logins on web01 from the internet, and one SUCCESSFUL password login for "deploy". Stop the exposure without taking the website down.|Alerta de segurança: milhares de logins SSH falhos no web01 vindos da internet, e um login com senha BEM-SUCEDIDO de "deploy". Pare a exposição sem derrubar o site.|Alerta de seguridad: miles de inicios SSH fallidos en web01 desde internet, y un inicio con contraseña EXITOSO de "deploy". Detén la exposición sin tumbar el sitio.`,
      ap: w => { w.files.web01['/var/log/auth.log'] = AUTH(40, true); }, ok: w => sshLocked(w),
      hint: `grep Failed /var/log/auth.log and grep Accepted show the source. On fw01: sudo ufw status numbered shows rule 3 lets anyone reach port 22. Delete it (LAN keeps access through rule 5) and test again from ext01.|grep Failed /var/log/auth.log e grep Accepted mostram a origem. No fw01: sudo ufw status numbered mostra que a regra 3 libera a porta 22 para qualquer um. Apague (a LAN continua com acesso pela regra 5) e teste de novo do ext01.|grep Failed /var/log/auth.log y grep Accepted muestran el origen. En fw01: sudo ufw status numbered muestra que la regla 3 abre el puerto 22 a cualquiera. Bórrala (la LAN sigue con acceso por la regla 5) y prueba otra vez desde ext01.`,
      les: `Management ports should never face the internet. Next steps in real life: treat "deploy" as compromised (incident response), disable password logins, and keep SSH reachable only from the LAN or a VPN.|Portas de gerência nunca devem ficar expostas à internet. Na vida real, próximos passos: tratar "deploy" como comprometido (resposta a incidentes), desativar login por senha e deixar SSH só pela LAN ou VPN.|Los puertos de administración nunca deben dar a internet. En la vida real, siguientes pasos: tratar "deploy" como comprometido (respuesta a incidentes), desactivar el inicio con contraseña y dejar SSH solo desde la LAN o una VPN.` },
    { id: 'deface', t: `Defaced website|Site pichado|Sitio desfigurado`, tk: `Ticket #4816: "Our homepage says HACKED!" The nightly 03:00 snapshot of web01 was taken before the change.|Chamado #4816: "Nossa página inicial diz HACKED!" O snapshot das 03:00 do web01 foi tirado antes da mudança.|Ticket #4816: "¡Nuestra página dice HACKED!" El snapshot de las 03:00 de web01 se tomó antes del cambio.`,
      ap: w => { w.files.web01['/var/www/html/index.html'] = DEFACED; }, ok: w => siteOk(w, 'ws01'),
      hint: `Confirm with curl. Optional but smart: snapshot the hacked state as evidence first. Then ssh hv01; virsh snapshot-list web01; virsh snapshot-revert web01 nightly-0300.|Confirme com curl. Opcional mas esperto: tire antes um snapshot do estado invadido como evidência. Depois ssh hv01; virsh snapshot-list web01; virsh snapshot-revert web01 nightly-0300.|Confirma con curl. Opcional pero inteligente: toma antes un snapshot del estado atacado como evidencia. Luego ssh hv01; virsh snapshot-list web01; virsh snapshot-revert web01 nightly-0300.`,
      les: `Reverting restores service fast, but the hole the attacker used is still there. Keep evidence, find the entry point, patch it. Snapshots are not backups: they live on the same storage.|Reverter volta o serviço rápido, mas o buraco que o atacante usou continua lá. Guarde evidências, ache a porta de entrada e corrija. Snapshots não são backup: ficam no mesmo armazenamento.|Revertir devuelve el servicio rápido, pero el agujero que usó el atacante sigue ahí. Guarda evidencias, encuentra la entrada y corrígela. Los snapshots no son respaldos: viven en el mismo almacenamiento.` },
    { id: 'slow', t: `Website very slow|Site muito lento|Sitio muy lento`, tk: `Ticket #4817: "Since the sale started, every page takes about 10 seconds."|Chamado #4817: "Desde que a promoção começou, cada página leva uns 10 segundos."|Ticket #4817: "Desde que empezó la promoción, cada página tarda unos 10 segundos."`,
      ap: w => { w.hosts.web01.vcpu = 1; w.demand = 1.9; w.snaps.web01.forEach(s => { s.h.vcpu = 1; }); }, ok: w => siteOk(w, 'ws01'),
      hint: `ssh web01; uptime and nproc: load is far above the CPU count. Scale up (virsh setvcpus web01 2 --config, then shutdown + start) or scale out (clone to web02 and start both).|ssh web01; uptime e nproc: a carga está bem acima do número de CPUs. Escale para cima (virsh setvcpus web01 2 --config, depois shutdown + start) ou para fora (clone para web02 e ligue os dois).|ssh web01; uptime y nproc: la carga está muy por encima de las CPU. Escala hacia arriba (virsh setvcpus web01 2 --config, luego shutdown + start) o hacia afuera (clona a web02 y enciende ambos).`,
      les: `Load average above the number of vCPUs means work is queuing. A --config change needs a full power cycle; a guest reboot isn't enough. Scaling out also adds redundancy.|Carga média acima do número de vCPUs significa trabalho na fila. Uma mudança com --config precisa de desligar e ligar; reboot do convidado não basta. Escalar para fora também traz redundância.|Una carga media por encima del número de vCPU significa trabajo en cola. Un cambio con --config necesita apagar y encender; reiniciar el invitado no basta. Escalar hacia afuera también da redundancia.` },
  ];

  // ---------------- UI
  const UI = { t: TL(`Sandbox: network, security and VM test lab|Sandbox: laboratório de teste de rede, segurança e VMs|Sandbox: laboratorio de pruebas de red, seguridad y VMs`),
    d: TL(`A safe practice company network you can break and fix: a firewall, a LAN, a DMZ web server, a hypervisor with VMs and an attacker on the internet. Real commands, guided tasks and 7 incidents.|Uma rede de empresa de treino que você pode quebrar e consertar: firewall, LAN, servidor web na DMZ, hipervisor com VMs e um atacante na internet. Comandos reais, tarefas guiadas e 7 incidentes.|Una red de empresa de práctica que puedes romper y arreglar: firewall, LAN, servidor web en la DMZ, hipervisor con VMs y un atacante en internet. Comandos reales, tareas guiadas y 7 incidentes.`),
    tasks: TL(`Guided tasks|Tarefas guiadas|Tareas guiadas`), inc: TL(`Incidents (break/fix)|Incidentes (quebra e conserta)|Incidentes (romper y arreglar)`), start: TL(`Start|Começar|Empezar`), active: TL(`Active incident|Incidente ativo|Incidente activo`), solved: TL(`Solved|Resolvido|Resuelto`), give: TL(`Stop and reset|Parar e reiniciar|Detener y reiniciar`), hint: TL(`Hint|Dica|Pista`), reset: TL(`Reset the whole network|Reiniciar a rede toda|Reiniciar toda la red`), run: TL(`Run|Executar|Ejecutar`),
    intro: TL(`You are tech on ws01. Type help for commands. Tap a server to SSH to it. Nothing here touches a real network.|Você é tech no ws01. Digite help para ver os comandos. Toque num servidor para entrar por SSH. Nada aqui mexe numa rede real.|Eres tech en ws01. Escribe help para ver los comandos. Toca un servidor para entrar por SSH. Nada aquí toca una red real.`),
    done: TL(`All guided tasks done. Keep practicing with the incidents.|Todas as tarefas guiadas feitas. Continue treinando com os incidentes.|Todas las tareas guiadas hechas. Sigue practicando con los incidentes.`), why: TL(`What you learned|O que você aprendeu|Lo que aprendiste`),
    lan: 'LAN 10.0.10.0/24', dmz: 'DMZ 10.0.20.0/24', inet: TL(`Internet|Internet|Internet`) };
  V9.LABS.sandbox = { ic: '', t: UI.t, d: UI.d, run($app, A, lab) {
    const S = A.S; S.sbx = S.sbx || { t: {}, i: {} };
    let w = world(); w.hist = []; let inc = null, solvedNow = null, panel = 'tasks', hi = -1;
    const el = V9._lab.shell($app, A, lab, ''); let log = [{ p: null, o: A.t(UI.intro) }];
    const dot = k => { const h = w.hosts[k]; if (!h) return ''; const bad = !h.up; const warn = !bad && Object.values(h.svcs).some(s => !s.on && s.en !== undefined && s.ports.length); return `<i class="sbx-d ${bad ? 'bad' : warn ? 'warn' : 'ok'}"></i>`; };
    const node = (k, ip) => w.hosts[k] ? `<button class="sbx-n${w.cur === k ? ' cur' : ''}" data-h="${k}">${dot(k)}<b>${k}</b><small>${ip}</small></button>` : '';
    const draw = () => {
      const pr = `tech@${w.cur}:~$`;
      el.innerHTML = `<div class="sbx-map"><div class="sbx-z"><small>${A.t(UI.inet)}</small>${node('ext01', '203.0.113.10')}</div><div class="sbx-z fw">${node('fw01', '.1 / 198.51.100.2')}</div><div class="sbx-z"><small>${UI.lan}</small>${node('ws01', '.50')}${node('hv01', '.5')}${node('db01', '.20')}</div><div class="sbx-z"><small>${UI.dmz}</small>${node('web01', '.10')}${node('web02', '.11')}</div></div>
        ${inc ? `<div class="sbx-inc"><b>${A.t(UI.active)}: ${A.esc(A.t(TL(inc.t)))}</b><p>${A.esc(A.t(TL(inc.tk)))}</p><div class="row"><button class="btn small ghost sbx-ih">${A.t(UI.hint)}</button><button class="btn small ghost sbx-stop">${A.t(UI.give)}</button></div><p class="lab-hint sbx-ihx" hidden>💡 ${A.esc(A.t(TL(inc.hint)))}</p></div>` : ''}
        ${solvedNow ? `<div class="fb good sbx-ok"><b>${A.t(UI.solved)}: ${A.esc(A.t(TL(solvedNow.t)))}</b><br>${A.t(UI.why)}: ${A.esc(A.t(TL(solvedNow.les)))}</div>` : ''}
        <div class="term sbx-term"><div class="bar"><i></i><i></i><i></i><span>${pr}</span></div><div class="out sbx-out">${log.map(l => (l.p ? `<span class="pr">${A.esc(l.p)}</span> ${A.esc(l.c)}\n` : '') + (l.o ? `<span class="sbx-o">${A.esc(l.o)}</span>\n` : '')).join('')}</div>
        <form class="sbx-f"><label class="pr" for="sbx-in">${pr}</label><input id="sbx-in" class="sbx-in" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="go" aria-label="command"><button class="btn small sbx-go">${A.t(UI.run)}</button></form></div>
        <div class="sbx-chips">${['help', 'ip a', 'ip route', 'ping web01', 'curl https://www.techquest.lab', 'nmap 10.0.20.0/24', 'ssh fw01', 'ssh hv01', 'ssh web01', 'ssh ext01', 'exit'].map(c => `<button class="chip sbx-c" data-c="${c}">${c}</button>`).join('')}</div>
        <div class="seg sbx-seg"><button class="${panel === 'tasks' ? 'on' : ''}" data-p="tasks">${A.t(UI.tasks)} (${TASKS.filter(t => S.sbx.t[t.id]).length}/${TASKS.length})</button><button class="${panel === 'inc' ? 'on' : ''}" data-p="inc">${A.t(UI.inc)} (${INC.filter(t => S.sbx.i[t.id]).length}/${INC.length})</button></div>
        <div class="sbx-panel">${panel === 'tasks' ? `<ol class="sbx-list">${TASKS.map(t => `<li class="${S.sbx.t[t.id] ? 'done' : ''}" data-t="${t.id}"><span>${S.sbx.t[t.id] ? '✅' : '⬜'}</span><div>${A.esc(A.t(TL(t.t)))}<details><summary>${A.t(UI.hint)}</summary><code>${A.esc(t.h)}</code></details></div></li>`).join('')}</ol>${TASKS.every(t => S.sbx.t[t.id]) ? `<p class="fb good">${A.t(UI.done)}</p>` : ''}`
        : `<ul class="sbx-list">${INC.map(x => `<li class="${S.sbx.i[x.id] ? 'done' : ''}"><span>${S.sbx.i[x.id] ? '✅' : '🎫'}</span><div><b>${A.esc(A.t(TL(x.t)))}</b><br><small>${A.esc(A.t(TL(x.tk)))}</small></div><button class="btn small sbx-start" data-i="${x.id}">${A.t(UI.start)}</button></li>`).join('')}</ul>`}
        <p><button class="btn small ghost sbx-reset">${A.t(UI.reset)}</button></p></div>`;
      const out = el.querySelector('.sbx-out'); out.scrollTop = out.scrollHeight; const inp = el.querySelector('.sbx-in');
      el.querySelector('.sbx-f').onsubmit = e => { e.preventDefault(); exec(inp.value); };
      inp.onkeydown = e => { if (e.key === 'ArrowUp' || e.key === 'ArrowDown') { const H = w.hist; if (!H.length) return; hi = e.key === 'ArrowUp' ? (hi < 0 ? H.length - 1 : Math.max(0, hi - 1)) : Math.min(H.length, hi + 1); inp.value = H[hi] || ''; e.preventDefault(); } };
      el.querySelectorAll('.sbx-c').forEach(b => b.onclick = () => { inp.value = b.dataset.c; inp.focus(); });
      el.querySelectorAll('.sbx-n').forEach(b => b.onclick = () => { inp.value = b.dataset.h === w.cur ? 'hostname' : (w.cur !== 'ws01' && b.dataset.h !== w.cur ? 'exit' : 'ssh ' + b.dataset.h); inp.focus(); });
      el.querySelectorAll('.sbx-seg button').forEach(b => b.onclick = () => { panel = b.dataset.p; draw(); });
      el.querySelectorAll('.sbx-start').forEach(b => b.onclick = () => { const x = INC.find(i => i.id === b.dataset.i); w = world(); w.hist = []; x.ap(w); inc = x; solvedNow = null; log = [{ o: `# ${A.t(TL(x.tk))}` }]; draw(); el.querySelector('.sbx-term').scrollIntoView({ block: 'nearest' }); });
      const ih = el.querySelector('.sbx-ih'); if (ih) ih.onclick = () => { el.querySelector('.sbx-ihx').hidden = false; };
      const st = el.querySelector('.sbx-stop'); if (st) st.onclick = () => { inc = null; w = world(); w.hist = []; log = [{ o: A.t(UI.intro) }]; draw(); };
      el.querySelector('.sbx-reset').onclick = () => { inc = null; solvedNow = null; w = world(); w.hist = []; log = [{ o: A.t(UI.intro) }]; draw(); };
    };
    const exec = line => {
      line = (line || '').trim(); if (!line) return; const pr = `tech@${w.cur}:~$`; w.hist.push(line); hi = -1; let o = '';
      try { o = run(w, line, A); } catch (e) { o = 'error: ' + e.message; }
      if (o === '\u0000clear') log = []; else { log.push({ p: pr, c: line, o }); if (log.length > 80) log = log.slice(-80); }
      const allBefore = TASKS.every(t => S.sbx.t[t.id]); let gained = false; TASKS.forEach(t => { if (!S.sbx.t[t.id] && t.ok(w)) { S.sbx.t[t.id] = 1; gained = true; log.push({ o: `✔ ${A.t(TL(t.t))}` }); } });
      if (inc && inc.ok(w)) { S.sbx.i[inc.id] = 1; solvedNow = inc; inc = null; gained = true; A.play && A.play('ok'); }
      if (gained) { A.save(); if (!allBefore && TASKS.every(t => S.sbx.t[t.id])) V9._lab.finish(A, 'sandbox'); }
      draw(); const ni = el.querySelector('.sbx-in'); if (ni && !('ontouchstart' in window)) ni.focus();
    };
    draw();
  } };
  V9.sandbox = { world, run, reach, resolve, http, siteOk, sshLocked, TASKS, INC };
})();
