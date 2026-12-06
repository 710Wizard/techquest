/* TechQuest practice terminal: a safe simulation of CMD, PowerShell and Bash.
   Nothing here touches the real computer. */
(function () {
  const TODAY = new Date();
  const pad = n => String(n).padStart(2, '0');
  const usDate = `${pad(TODAY.getMonth() + 1)}/${pad(TODAY.getDate())}/${TODAY.getFullYear()}`;
  const timeStr = `${pad(TODAY.getHours())}:${pad(TODAY.getMinutes())}`;

  function dir(c) { return { d: true, c: c || {} }; }
  function file(txt, x) { return { d: false, txt: txt || '', x: !!x }; }

  function makeFS(win) {
    const home = {
      Documents: dir({ 'notes.txt': file('Remember: back up your files!\nThe 3-2-1 rule: 3 copies, 2 types of storage, 1 off-site.'), 'report.txt': file('Monthly IT report\nTickets closed: 128\nAverage fix time: 2.7 h\nNext: replace 3 old switches\n') }),
      Pictures: dir({ 'cat.png': file('(picture data)'), 'vacation.jpg': file('(picture data)') }),
      Games: dir({}),
      'readme.txt': file('Welcome to the TechQuest practice terminal!\nEverything here is a safe simulation.'),
    };
    if (win) {
      home['hello.bat'] = file('@echo off\nrem My first batch script\necho Hello from my first batch script!\necho Today is %DATE%\nmkdir MyProject\necho Folder MyProject created.');
      home['hello.ps1'] = file('# My first PowerShell script\n$name = "Explorer"\nWrite-Host "Hello, $name!"\n$total = 5 + 7\nWrite-Host "5 + 7 = $total"\n1..3 | ForEach-Object { Write-Host "Counting: $_" }');
      home['backup.ps1'] = file('# Copy my notes into a Backup folder\nNew-Item -Name Backup -ItemType Directory\nCopy-Item Documents\\notes.txt Backup\\notes.txt\nWrite-Host "Backup complete!"');
      return dir({ Users: dir({ Student: dir(home) }), Windows: dir({ System32: dir({}) }), 'Program Files': dir({}) });
    }
    home['hello.sh'] = file('#!/bin/bash\n# My first Bash script\nNAME="Explorer"\necho "Hello, $NAME!"\nfor i in 1 2 3; do echo "Counting: $i"; done\nmkdir -p backup\ncp readme.txt backup/\necho "Backup done!"');
    return dir({ home: dir({ student: dir(home) }), etc: dir({ hostname: file('techquest') }), bin: dir({}), tmp: dir({}), var: dir({ log: dir({}) }) });
  }

  // Split a line at the top level on a separator, respecting quotes
  function splitTop(line, seps) {
    const out = []; let cur = ''; let q = null;
    for (let i = 0; i < line.length; i++) {
      const ch = line[i];
      if (q) { if (ch === q) q = null; cur += ch; continue; }
      if (ch === '"' || ch === "'") { q = ch; cur += ch; continue; }
      const sep = seps.find(s => line.startsWith(s, i));
      if (sep) { out.push(cur); cur = ''; i += sep.length - 1; continue; }
      cur += ch;
    }
    out.push(cur);
    return out.map(s => s.trim()).filter(Boolean);
  }
  // Find an output redirect (> or >>) outside quotes
  function splitRedirect(line) {
    let q = null;
    for (let i = 0; i < line.length; i++) {
      const ch = line[i];
      if (q) { if (ch === q) q = null; continue; }
      if (ch === '"' || ch === "'") { q = ch; continue; }
      if (ch === '>') {
        const app = line[i + 1] === '>';
        const target = line.slice(i + (app ? 2 : 1)).trim().replace(/^["']|["']$/g, '');
        if (!target) return null;
        return { cmd: line.slice(0, i).trim(), file: target, append: app };
      }
    }
    return null;
  }
  // Tokenize into arguments. expand(str, quoteChar) returns the expanded text.
  function tokenize(line, expand) {
    const args = []; let cur = ''; let q = null; let has = false; let seg = '';
    const flush = () => { if (seg) { cur += expand ? expand(seg, q) : seg; seg = ''; } };
    for (let i = 0; i < line.length; i++) {
      const ch = line[i];
      if (q) {
        if (ch === q) { flush(); q = null; } else seg += ch;
        continue;
      }
      if (ch === '"' || ch === "'") { flush(); q = ch; has = true; continue; }
      if (/\s/.test(ch)) { flush(); if (cur || has) args.push(cur); cur = ''; has = false; continue; }
      seg += ch;
    }
    flush();
    if (cur || has) args.push(cur);
    return args;
  }

  // Tiny expression evaluator (numbers, strings, + - * / and parentheses)
  function evalExpr(src, getVar, interp) {
    const s = src.trim(); let i = 0; const toks = [];
    while (i < s.length) {
      const ch = s[i];
      if (/\s/.test(ch)) { i++; continue; }
      if (/\d/.test(ch)) { let j = i; while (j < s.length && /[\d.]/.test(s[j])) j++; toks.push({ v: parseFloat(s.slice(i, j)) }); i = j; continue; }
      if (ch === '"' || ch === "'") { const j = s.indexOf(ch, i + 1); if (j < 0) throw new Error('quote'); const raw = s.slice(i + 1, j); toks.push({ v: ch === '"' ? interp(raw) : raw }); i = j + 1; continue; }
      if (ch === '$') { const m = /^\$([A-Za-z_]\w*)/.exec(s.slice(i)); if (!m) throw new Error('var'); const v = getVar(m[1]); toks.push({ v: v === undefined ? '' : v }); i += m[0].length; continue; }
      if ('+-*/%()'.includes(ch)) { toks.push({ o: ch }); i++; continue; }
      throw new Error('bad');
    }
    let p = 0;
    const peek = () => toks[p];
    function factor() {
      const t = toks[p++];
      if (!t) throw new Error('end');
      if (t.o === '(') { const v = expr(); if (!toks[p] || toks[p].o !== ')') throw new Error('paren'); p++; return v; }
      if (t.o === '-') return -factor();
      if (t.o) throw new Error('op');
      return t.v;
    }
    function term() {
      let v = factor();
      while (peek() && '*/%'.includes(peek().o || 'x')) {
        const o = toks[p++].o; const r = factor();
        if (o === '*') v = (typeof v === 'string') ? v.repeat(Math.max(0, Math.min(50, r))) : v * r;
        else if (o === '/') v = v / r; else v = v % r;
      }
      return v;
    }
    function expr() {
      let v = term();
      while (peek() && (peek().o === '+' || peek().o === '-')) {
        const o = toks[p++].o; const r = term();
        if (o === '+') v = (typeof v === 'string' || typeof r === 'string') ? String(v) + String(r) : v + r; else v = v - r;
      }
      return v;
    }
    const v = expr();
    if (p < toks.length) throw new Error('extra');
    return v;
  }
  const fmtNum = v => (typeof v === 'number' && !Number.isInteger(v)) ? String(Math.round(v * 1000) / 1000) : String(v);
  function fakeIP(host) { let h = 7; for (const c of host) h = (h * 31 + c.charCodeAt(0)) >>> 0; return `${93 + (h % 100)}.${(h >> 8) % 255}.${(h >> 16) % 255}.${1 + (h >> 24) % 250}`; }
  function compare(a, op, b) {
    const n = x => (typeof x === 'string' && x.trim() !== '' && !isNaN(x)) ? parseFloat(x) : x;
    a = n(a); b = n(b);
    switch (op.toLowerCase()) {
      case '-gt': return a > b; case '-lt': return a < b; case '-ge': return a >= b; case '-le': return a <= b;
      case '-eq': case '==': case '=': return a == b; case '-ne': case '!=': return a != b;
    }
    return false;
  }

  window.Terminal = function (host, shell, opts) {
    opts = opts || {};
    const win = shell !== 'bash';
    const ci = win; // case-insensitive file names on Windows
    const fs = makeFS(win);
    const HOME = win ? ['Users', 'Student'] : ['home', 'student'];
    let cwd = HOME.slice();
    const vars = win ? { username: 'Student', computername: 'TECHQUEST-PC', date: usDate, time: timeStr, os: 'Windows_NT' } : { USER: 'student', HOME: '/home/student', SHELL: '/bin/bash', HOSTNAME: 'techquest' };
    const hist = []; let hIdx = 0;
    let installed = {};
    let hostName = opts.host || 'techquest';
    let out = [];

    // ---------- file system helpers
    const keyIn = (node, name) => { if (!node || !node.d) return null; if (name in node.c) return name; if (ci) { const k = Object.keys(node.c).find(k => k.toLowerCase() === name.toLowerCase()); if (k) return k; } return null; };
    function resolve(p) {
      if (p === undefined || p === '') return cwd.slice();
      p = p.replace(/\\/g, '/');
      let segs;
      if (/^[a-zA-Z]:/.test(p)) { segs = []; p = p.slice(2); }
      else if (p.startsWith('/')) segs = [];
      else if (p === '~' || p.startsWith('~/')) { segs = HOME.slice(); p = p.slice(1); }
      else segs = cwd.slice();
      for (const part of p.split('/')) {
        if (!part || part === '.') continue;
        if (part === '..') { segs.pop(); continue; }
        segs.push(part);
      }
      return segs;
    }
    function nodeAt(segs) { let n = fs; const real = []; for (const s of segs) { const k = keyIn(n, s); if (k === null) return null; n = n.c[k]; real.push(k); } return { n, real }; }
    function parentOf(segs) { const r = nodeAt(segs.slice(0, -1)); return r && r.n.d ? r.n : null; }
    const fmtPath = segs => win ? 'C:\\' + segs.join('\\') : '/' + segs.join('/');
    function shortPath() { if (win) return fmtPath(cwd); const h = HOME.join('/'); const c = cwd.join('/'); return c === h ? '~' : c.startsWith(h + '/') ? '~/' + c.slice(h.length + 1) : '/' + c; }
    function prompt() { return shell === 'cmd' ? fmtPath(cwd) + '>' : shell === 'ps' ? 'PS ' + fmtPath(cwd) + '>' : 'student@' + hostName + ':' + shortPath() + '$'; }
    const p = (s, c) => out.push({ t: s, c: c || '' });
    const err = s => p(s, 'err');
    const tipUnknown = () => p('(Practice terminal: type "help" to see the commands you can try here.)', 'dim');

    function mk(path, isDir, txt, append) {
      const segs = resolve(path); const name = segs[segs.length - 1];
      const par = parentOf(segs);
      if (!par || !name) return 'nopath';
      const k = keyIn(par, name);
      if (k !== null) {
        if (isDir) return 'exists';
        const f = par.c[k];
        if (f.d) return 'isdir';
        if (txt !== undefined) f.txt = append ? (f.txt ? f.txt + '\n' : '') + txt : txt;
        return 'ok';
      }
      par.c[name] = isDir ? dir({}) : file(txt || '');
      return 'ok';
    }
    function rmPath(path, recursive) {
      const segs = resolve(path); const r = nodeAt(segs); if (!r || !segs.length) return 'nopath';
      if (r.n.d && Object.keys(r.n.c).length && !recursive) return 'notempty';
      const par = parentOf(r.real); delete par.c[r.real[r.real.length - 1]];
      if ((cwd.join('/') + '/').toLowerCase().startsWith((r.real.join('/') + '/').toLowerCase())) cwd = r.real.slice(0, -1);
      return 'ok';
    }
    function copyPath(a, b, move) {
      const s = nodeAt(resolve(a)); if (!s) return 'nopath';
      let dst = resolve(b); const dn = nodeAt(dst);
      if (dn && dn.n.d) dst = dn.real.concat(s.real[s.real.length - 1]);
      const par = parentOf(dst); if (!par) return 'nopath';
      par.c[dst[dst.length - 1]] = JSON.parse(JSON.stringify(s.n));
      if (move) { const sp = parentOf(s.real); delete sp.c[s.real[s.real.length - 1]]; }
      return 'ok';
    }
    function catFile(path) { const r = nodeAt(resolve(path)); if (!r) return null; if (r.n.d) return { dir: true }; return { txt: r.n.txt }; }
    function treeLines(n, pre) { const ks = Object.keys(n.c).filter(k => n.c[k].d); const lines = []; ks.forEach((k, i) => { const last = i === ks.length - 1; lines.push(pre + (last ? '└───' : '├───') + k); lines.push(...treeLines(n.c[k], pre + (last ? '    ' : '│   '))); }); return lines; }
    function sizeOf(f) { return f.d ? 0 : (f.txt.length || 0); }

    function pingOut(host, n) {
      const ip = /^\d+\.\d+\.\d+\.\d+$/.test(host) ? host : fakeIP(host.toLowerCase());
      const times = Array.from({ length: n }, (_, i) => 8 + ((host.length * 7 + i * 13) % 30));
      if (shell === 'bash') {
        p(`PING ${host} (${ip}) 56(84) bytes of data.`);
        times.forEach((t, i) => p(`64 bytes from ${ip}: icmp_seq=${i + 1} ttl=56 time=${t}.${i} ms`));
        p(`\n--- ${host} ping statistics ---\n${n} packets transmitted, ${n} received, 0% packet loss`);
      } else if (shell === 'ps' && !opts._pingRaw) {
        p('Source        Destination     Address        Latency(ms)');
        times.forEach(t => p(`TECHQUEST-PC  ${host.padEnd(15)} ${ip.padEnd(14)} ${t}`));
      } else {
        p(`Pinging ${host} [${ip}] with 32 bytes of data:`);
        times.forEach(t => p(`Reply from ${ip}: bytes=32 time=${t}ms TTL=56`));
        p(`\nPing statistics for ${ip}:\n    Packets: Sent = ${n}, Received = ${n}, Lost = 0 (0% loss)`);
      }
    }
    function ipconfigOut() {
      p('Windows IP Configuration\n\nWireless LAN adapter Wi-Fi:\n\n   IPv4 Address. . . . . . . . . . . : 192.168.1.23\n   Subnet Mask . . . . . . . . . . . : 255.255.255.0\n   Default Gateway . . . . . . . . . : 192.168.1.1');
    }
    function runScript(path) {
      const f = catFile(path);
      if (!f || f.dir) return false;
      const lines = f.txt.split('\n');
      for (const raw of lines) {
        const l = raw.trim();
        if (!l || l.startsWith('#') || /^@?echo off$/i.test(l) || /^rem(\s|$)/i.test(l) || l.startsWith('::')) continue;
        execLine(l, true);
      }
      return true;
    }

    // ---------- CMD
    function cmdExec(line) {
      line = line.replace(/%([A-Za-z_]\w*)%/g, (m, v) => vars[v.toLowerCase()] !== undefined ? vars[v.toLowerCase()] : m);
      const a = tokenize(line); const c = (a[0] || '').toLowerCase(); const arg = a.slice(1).filter(x => !/^\/[a-z?]$/i.test(x));
      if (/^cd\.\.$/i.test(line)) return cmdExec('cd ..');
      switch (c) {
        case 'help': p('Commands you can practice here:\n  DIR      list files and folders      CD       change folder\n  MKDIR    make a folder               TYPE     show a text file\n  ECHO     print text (> saves to file) DEL      delete a file\n  RMDIR    remove a folder             COPY     copy a file\n  MOVE     move a file                 REN      rename\n  CLS      clear the screen            TREE     folder tree\n  IPCONFIG network info                PING     test a connection\n  NSLOOKUP look up a name (DNS)        WHOAMI   who am I?\n  HOSTNAME computer name               SYSTEMINFO  computer details\n  TASKLIST running programs            SET      variables\n  DATE /T  TIME /T  VER  EXIT\n  Run a script: type its name, for example  hello.bat'); return;
        case 'dir': {
          const r = nodeAt(resolve(arg[0])); if (!r || !r.n.d) { err('File Not Found'); return; }
          p(' Volume in drive C is TECHQUEST\n Directory of ' + fmtPath(r.real) + '\n');
          let fc = 0, dc = 0, bytes = 0;
          Object.keys(r.n.c).forEach(k => { const f = r.n.c[k]; if (f.d) { dc++; p(`${usDate}  ${timeStr}    <DIR>          ${k}`); } else { fc++; bytes += sizeOf(f); p(`${usDate}  ${timeStr}    ${String(sizeOf(f)).padStart(14)} ${k}`); } });
          p(`               ${fc} File(s)  ${bytes} bytes\n               ${dc} Dir(s)`); return;
        }
        case 'cd': case 'chdir': {
          if (!arg.length) { p(fmtPath(cwd)); return; }
          const r = nodeAt(resolve(arg.join(' '))); if (!r || !r.n.d) { err('The system cannot find the path specified.'); return; }
          cwd = r.real; return;
        }
        case 'mkdir': case 'md': { if (!arg[0]) { err('The syntax of the command is incorrect.'); return; } const s = mk(arg[0], true); if (s === 'exists') err(`A subdirectory or file ${arg[0]} already exists.`); else if (s !== 'ok') err('The system cannot find the path specified.'); return; }
        case 'type': { const f = catFile(arg[0] || ''); if (!f || f.dir) err('The system cannot find the file specified.'); else p(f.txt); return; }
        case 'echo': { const t = line.replace(/^echo\s?/i, ''); if (/^(on|off)$/i.test(t)) return; p(t || 'ECHO is on.'); return; }
        case 'del': case 'erase': { const r = nodeAt(resolve(arg[0] || '')); if (!r || r.n.d) { err('Could Not Find ' + fmtPath(resolve(arg[0] || ''))); return; } rmPath(arg[0]); return; }
        case 'rmdir': case 'rd': { const s = rmPath(arg[0] || '', /\/s/i.test(line)); if (s === 'notempty') err('The directory is not empty.'); else if (s !== 'ok') err('The system cannot find the file specified.'); return; }
        case 'copy': case 'move': { if (arg.length < 2) { err('The syntax of the command is incorrect.'); return; } const s = copyPath(arg[0], arg[1], c === 'move'); if (s !== 'ok') err('The system cannot find the file specified.'); else p(`        1 file(s) ${c === 'move' ? 'moved' : 'copied'}.`); return; }
        case 'ren': case 'rename': { const r = nodeAt(resolve(arg[0] || '')); if (!r || !arg[1]) { err('The system cannot find the file specified.'); return; } const par = parentOf(r.real); par.c[arg[1]] = r.n; delete par.c[r.real[r.real.length - 1]]; return; }
        case 'cls': out = [{ clear: true }]; return;
        case 'tree': { p('Folder PATH listing\n' + fmtPath(cwd)); const r = nodeAt(cwd); p(treeLines(r.n, '').join('\n') || 'No subfolders exist'); return; }
        case 'ipconfig': ipconfigOut(); return;
        case 'ping': { const h = arg.find(x => !/^-/.test(x) && !/^\d+$/.test(x)); if (!h) { err('Usage: ping hostname'); return; } pingOut(h, 4); return; }
        case 'nslookup': { const h = arg[0]; if (!h) { err('Usage: nslookup name'); return; } p(`Server:  router.home\nAddress:  192.168.1.1\n\nNon-authoritative answer:\nName:    ${h}\nAddress:  ${fakeIP(h.toLowerCase())}`); return; }
        case 'whoami': p('techquest-pc\\student'); return;
        case 'hostname': p('TECHQUEST-PC'); return;
        case 'ver': p('Microsoft Windows (TechQuest practice terminal)'); return;
        case 'systeminfo': p('Host Name:                 TECHQUEST-PC\nOS Name:                   Microsoft Windows 11 (practice)\nSystem Manufacturer:       TechQuest Labs\nProcessor(s):              1 Processor(s) Installed. 8 cores @ 3.2 GHz\nBIOS Version:              UEFI 2.7 (practice)\nTotal Physical Memory:     16,384 MB\nAvailable Physical Memory: 9,870 MB\nNetwork Card(s):           Wi-Fi  IP address: 192.168.1.23'); return;
        case 'tasklist': p('Image Name                     PID   Mem Usage\n========================= ======== ============\nexplorer.exe                  4120    98,304 K\nbrowser.exe                   5532   412,876 K\nmusicplayer.exe               6011    65,220 K\ncmd.exe                       7788     4,512 K'); return;
        case 'set': {
          const rest = line.replace(/^set\s*/i, '');
          if (!rest) { Object.keys(vars).forEach(k => p(`${k.toUpperCase()}=${vars[k]}`)); return; }
          const m = /^([A-Za-z_]\w*)=(.*)$/.exec(rest); if (!m) { const k = rest.toLowerCase(); if (vars[k] !== undefined) p(`${rest.toUpperCase()}=${vars[k]}`); else err('Environment variable ' + rest + ' not defined'); return; }
          vars[m[1].toLowerCase()] = m[2]; return;
        }
        case 'date': p('The current date is: ' + usDate); return;
        case 'time': p('The current time is: ' + timeStr); return;
        case 'pause': p('Press any key to continue . . .'); return;
        case 'exit': p('(In a real terminal, this would close the window.)', 'dim'); return;
        case 'notepad': p('(Notepad would open here. In this practice terminal, use: echo text > file.txt)', 'dim'); return;
        case 'powershell': case 'pwsh': p('(This would start PowerShell. Try the PowerShell module to practice it!)', 'dim'); return;
        case 'ls': case 'pwd': case 'cat': err(`'${a[0]}' is not recognized as an internal or external command,\noperable program or batch file.`); p(c === 'ls' ? '(Tip: in CMD the command is DIR. "ls" is for Bash and PowerShell.)' : c === 'cat' ? '(Tip: in CMD use TYPE to show a file.)' : '(Tip: in CMD just type CD to see where you are.)', 'dim'); return;
      }
      // scripts
      let scr = a[0] || '';
      if (!/\.(bat|cmd)$/i.test(scr) && catFile(scr + '.bat')) scr += '.bat';
      if (/\.(bat|cmd)$/i.test(scr) && runScript(scr)) return;
      err(`'${a[0]}' is not recognized as an internal or external command,\noperable program or batch file.`); tipUnknown();
    }

    // ---------- PowerShell
    const PSA = { ls: 'get-childitem', dir: 'get-childitem', gci: 'get-childitem', cd: 'set-location', sl: 'set-location', chdir: 'set-location', pwd: 'get-location', gl: 'get-location', cat: 'get-content', type: 'get-content', gc: 'get-content', echo: 'write-output', write: 'write-output', mkdir: 'mkdir', md: 'mkdir', ni: 'new-item', rm: 'remove-item', del: 'remove-item', ri: 'remove-item', erase: 'remove-item', rmdir: 'remove-item', cp: 'copy-item', copy: 'copy-item', cpi: 'copy-item', mv: 'move-item', move: 'move-item', mi: 'move-item', ren: 'rename-item', rni: 'rename-item', cls: 'clear-host', clear: 'clear-host', ps: 'get-process', gps: 'get-process', help: 'get-help', man: 'get-help', gcm: 'get-command', history: 'get-history', h: 'get-history' };
    const psVar = n => { const v = vars[n.toLowerCase()]; return v; };
    const psInterp = s => s.replace(/\$\(([^()]*(?:\([^()]*\)[^()]*)*)\)/g, (m, e) => { try { return fmtNum(psValue(e)); } catch (er) { return ''; } }).replace(/\$([A-Za-z_]\w*)/g, (m, n) => { const v = psVar(n); return v === undefined ? '' : fmtNum(v); });
    function psValue(expr) { return evalExpr(expr, psVar, psInterp); }
    function psParams(args) {
      const named = {}; const pos = [];
      for (let i = 0; i < args.length; i++) { const x = args[i]; if (/^-[A-Za-z]+$/.test(x) && !/^-\d/.test(x)) { const k = x.slice(1).toLowerCase(); const nx = args[i + 1]; if (nx !== undefined && !/^-[A-Za-z]+$/.test(nx)) { named[k] = nx; i++; } else named[k] = true; } else pos.push(x); }
      return { named, pos };
    }
    function psExec(line) {
      line = line.trim();
      // assignment
      let m = /^\$([A-Za-z_]\w*)\s*=\s*(.+)$/.exec(line);
      if (m) { try { vars[m[1].toLowerCase()] = psValue(m[2]); } catch (e) { err('ParserError: I could not understand the value after "=". Try a number like 5 or text in quotes like "Ana".'); } return; }
      // if / else
      m = /^if\s*\(\s*(.+?)\s+(-gt|-lt|-ge|-le|-eq|-ne)\s+(.+?)\s*\)\s*\{(.*?)\}\s*(?:else\s*\{(.*)\})?\s*$/i.exec(line);
      if (m) { try { const ok = compare(psValue(m[1]), m[2], psValue(m[3])); const blk = ok ? m[4] : (m[5] || ''); splitTop(blk, [';']).forEach(s => psExec(s)); } catch (e) { err('ParserError: check your if statement, e.g. if ($x -gt 3) { "Big" } else { "Small" }'); } return; }
      // foreach ($i in 1..3) { }
      m = /^foreach\s*\(\s*\$(\w+)\s+in\s+(\d+)\.\.(\d+)\s*\)\s*\{(.*)\}\s*$/i.exec(line);
      if (m) { loopRange(+m[2], +m[3], i => { vars[m[1].toLowerCase()] = i; splitTop(m[4], [';']).forEach(s => psExec(s)); }); return; }
      // pipeline
      if (splitTop(line, ['|']).length > 1) {
        const parts = splitTop(line, ['|']);
        const r = /^(\d+)\.\.(\d+)$/.exec(parts[0]);
        const fe = /^(foreach-object|%|foreach)\s*\{(.*)\}$/i.exec(parts[1]);
        if (r && fe) { loopRange(+r[1], +r[2], i => { vars['_'] = i; splitTop(fe[2], [';']).forEach(s => psExec(s)); }); return; }
        const first = PSA[(parts[0].split(/\s+/)[0] || '').toLowerCase()] || parts[0].split(/\s+/)[0].toLowerCase();
        if (first === 'get-childitem' && /^measure-object$/i.test(parts[1])) { const r2 = nodeAt(cwd); p('Count    : ' + Object.keys(r2.n.c).length); return; }
        if (first === 'get-process' && /^sort-object/i.test(parts[1])) { psExec('Get-Process'); return; }
        p('(This practice terminal understands pipelines like:  1..5 | ForEach-Object { $_ * 2 })', 'dim'); return;
      }
      // range
      m = /^(\d+)\.\.(\d+)$/.exec(line); if (m) { loopRange(+m[1], +m[2], i => p(String(i))); return; }
      // bare expression
      if (/^[\d"'(\-$]/.test(line) && !/^\.[\\/]/.test(line)) {
        if (/^\$psversiontable$/i.test(line)) { p('Name                           Value\n----                           -----\nPSVersion                      7.4 (practice)\nPSEdition                      Core\nOS                             Microsoft Windows (practice)'); return; }
        try { const v = psValue(line); p(fmtNum(v)); } catch (e) { err('ParserError: Unexpected token. Check your quotes and math symbols.'); }
        return;
      }
      const a = tokenize(line, (s, q) => q === '"' ? psInterp(s) : (q === "'" ? s : psInterp(s)));
      const raw = (a[0] || '').toLowerCase();
      const c = PSA[raw] || raw;
      const { named, pos } = psParams(a.slice(1));
      const pathArg = named.path || named.literalpath || pos[0];
      switch (c) {
        case 'get-help': p('Cmdlets you can practice here (aliases in brackets):\n  Get-ChildItem   [ls, dir]   list files and folders\n  Set-Location    [cd]        change folder\n  Get-Location    [pwd]       where am I?\n  New-Item        [ni, mkdir] make a file or folder\n  Get-Content     [cat]       show a file\n  Set-Content / Add-Content   write to a file\n  Remove-Item     [rm, del]   delete\n  Copy-Item [cp]  Move-Item [mv]  Rename-Item [ren]\n  Write-Host / Write-Output [echo]  print text\n  Get-Date  Get-Process [ps]  Get-Command  Clear-Host [cls]\n  Test-Connection  ipconfig  whoami  hostname  Get-ComputerInfo\n  Variables: $name = "Ana"   Math: 5 * 3   Loops: 1..5 | ForEach-Object { $_ }\n  If: if ($x -gt 3) { "Big" } else { "Small" }\n  Run a script: .\\hello.ps1'); return;
        case 'get-childitem': {
          const r = nodeAt(resolve(pathArg)); if (!r || !r.n.d) { err(`Get-ChildItem: Cannot find path '${fmtPath(resolve(pathArg))}' because it does not exist.`); return; }
          p(`\n    Directory: ${fmtPath(r.real)}\n\nMode                 LastWriteTime         Length Name\n----                 -------------         ------ ----`);
          Object.keys(r.n.c).forEach(k => { const f = r.n.c[k]; p(`${f.d ? 'd----' : '-a---'}          ${usDate}  ${timeStr}  ${f.d ? '              ' : String(sizeOf(f)).padStart(14)} ${k}`); });
          return;
        }
        case 'set-location': { if (!pathArg) { cwd = HOME.slice(); return; } const r = nodeAt(resolve(a.slice(1).join(' '))); if (!r || !r.n.d) { err(`Set-Location: Cannot find path '${fmtPath(resolve(pathArg))}' because it does not exist.`); return; } cwd = r.real; return; }
        case 'get-location': p('\nPath\n----\n' + fmtPath(cwd)); return;
        case 'mkdir': case 'new-item': {
          const name = named.name ? (pathArg && named.path ? named.path + '/' + named.name : named.name) : pathArg;
          if (!name) { err('New-Item: Please give a name, for example: New-Item -Name Projects -ItemType Directory'); return; }
          const isDir = c === 'mkdir' || /^dir/i.test(String(named.itemtype || named.type || ''));
          const s = mk(name, isDir, named.value === true ? '' : named.value);
          if (s === 'exists') { err(`New-Item: An item with the specified name ${fmtPath(resolve(name))} already exists.`); return; }
          if (s !== 'ok') { err(`New-Item: Could not find a part of the path '${fmtPath(resolve(name))}'.`); return; }
          const segs = resolve(name);
          p(`\n    Directory: ${fmtPath(segs.slice(0, -1))}\n\nMode                 LastWriteTime         Length Name\n----                 -------------         ------ ----\n${isDir ? 'd----' : '-a---'}          ${usDate}  ${timeStr}                ${segs[segs.length - 1]}`);
          return;
        }
        case 'get-content': { const f = catFile(pathArg || ''); if (!f || f.dir) err(`Get-Content: Cannot find path '${fmtPath(resolve(pathArg || ''))}' because it does not exist.`); else p(f.txt); return; }
        case 'set-content': case 'add-content': { const val = named.value !== undefined ? named.value : pos[1]; if (!pathArg || val === undefined) { err(`${a[0]}: Use it like: ${a[0]} notes.txt "my text"`); return; } const s = mk(pathArg, false, String(val), c === 'add-content'); if (s !== 'ok') err(`${a[0]}: Could not find a part of the path.`); return; }
        case 'remove-item': { const s = rmPath(pathArg || '', !!named.recurse); if (s === 'notempty') err(`Remove-Item: The folder is not empty. Add -Recurse to delete it and everything inside.`); else if (s !== 'ok') err(`Remove-Item: Cannot find path '${fmtPath(resolve(pathArg || ''))}' because it does not exist.`); return; }
        case 'copy-item': case 'move-item': { const dst = named.destination || pos[1]; const src = named.path || pos[0]; if (!src || !dst) { err(`${a[0]}: Use it like: ${a[0]} notes.txt Backup`); return; } const s = copyPath(src, dst, c === 'move-item'); if (s !== 'ok') err(`${a[0]}: Cannot find path '${fmtPath(resolve(src))}' because it does not exist.`); return; }
        case 'rename-item': { const r = nodeAt(resolve(pathArg || '')); const nn = named.newname || pos[1]; if (!r || !nn) { err('Rename-Item: Use it like: Rename-Item old.txt new.txt'); return; } const par = parentOf(r.real); par.c[nn] = r.n; delete par.c[r.real[r.real.length - 1]]; return; }
        case 'write-host': case 'write-output': { const txt = a.slice(1).filter(x => !/^-(foregroundcolor|nonewline)$/i.test(x)).join(' '); p(txt); return; }
        case 'clear-host': out = [{ clear: true }]; return;
        case 'get-date': p(TODAY.toString().split(' (')[0]); return;
        case 'get-process': p(' NPM(K)    PM(M)      WS(M)     CPU(s)      Id ProcessName\n ------    -----      -----     ------      -- -----------\n     45   120.50     140.20      12.31    4120 explorer\n     88   402.10     380.75      95.02    5532 browser\n     22    60.33      64.10       3.40    6011 musicplayer\n     30    70.12      80.44       1.25    7790 pwsh'); return;
        case 'get-command': p('CommandType     Name\n-----------     ----\nCmdlet          Get-ChildItem\nCmdlet          Set-Location\nCmdlet          Get-Content\nCmdlet          New-Item\nCmdlet          Remove-Item\nCmdlet          Copy-Item\nCmdlet          Write-Host\nCmdlet          Get-Date\nCmdlet          Get-Process\nCmdlet          Test-Connection\n(…and thousands more in real PowerShell!)'); return;
        case 'get-history': hist.forEach((h, i) => p(`${String(i + 1).padStart(4)} ${h}`)); return;
        case 'test-connection': { const h = named.computername || named.targetname || pos[0]; if (!h) { err('Test-Connection: Use it like: Test-Connection example.com'); return; } pingOut(h, Math.min(+(named.count || 4) || 4, 6)); return; }
        case 'ping': { opts._pingRaw = true; const h = pos.find(x => !/^\d+$/.test(x)); if (h) pingOut(h, 4); opts._pingRaw = false; return; }
        case 'ipconfig': ipconfigOut(); return;
        case 'whoami': p('techquest-pc\\student'); return;
        case 'hostname': p('TECHQUEST-PC'); return;
        case 'get-computerinfo': p('WindowsProductName : Windows 11 (practice)\nCsProcessors       : 8-core CPU @ 3.2 GHz\nCsTotalPhysicalMemory : 17179869184 (16 GB)\nBiosFirmwareType   : Uefi\nOsArchitecture     : 64-bit'); return;
        case 'exit': p('(In a real terminal, this would close the window.)', 'dim'); return;
      }
      // scripts
      if (/\.ps1$/i.test(a[0] || '')) {
        if (!/^\.[\\/]/.test(a[0]) && !/^[a-z]:/i.test(a[0])) { err(`${a[0]}: The term '${a[0]}' is not recognized… Did you mean .\\${a[0]} ?`); p('(PowerShell needs .\\ in front of a script name to run it from the current folder. Safety feature!)', 'dim'); return; }
        if (runScript(a[0])) return;
        err(`The term '${a[0]}' is not recognized. The script file was not found.`); return;
      }
      err(`${a[0]}: The term '${a[0]}' is not recognized as a name of a cmdlet, function, script file, or executable program.`); tipUnknown();
    }

    function loopRange(a, b, fn) { const step = a <= b ? 1 : -1; let n = 0; for (let i = a; step > 0 ? i <= b : i >= b; i += step) { fn(i); if (++n > 100) { p('(Stopped after 100 items.)', 'dim'); break; } } }

    // ---------- Bash
    const bashExpand = (s, q) => q === "'" ? s : s.replace(/\$\(\((.+?)\)\)/g, (m, e) => { try { return fmtNum(evalExpr(e.replace(/\$?([A-Za-z_]\w*)/g, (mm, n) => vars[n] !== undefined ? vars[n] : '0'), () => 0, x => x)); } catch (er) { return '0'; } }).replace(/\$\{?([A-Za-z_]\w*)\}?/g, (m, n) => vars[n] !== undefined ? vars[n] : '');
    const MAN = { ls: 'ls - list directory contents', cd: 'cd - change the current directory', pwd: 'pwd - print name of current/working directory', mkdir: 'mkdir - make directories', touch: 'touch - create an empty file', cat: 'cat - print files on the screen', rm: 'rm - remove files or directories (careful: there is no recycle bin!)', cp: 'cp - copy files', mv: 'mv - move (rename) files', echo: 'echo - display a line of text', chmod: 'chmod - change file permissions, e.g. chmod +x script.sh', sudo: 'sudo - run a command as the administrator (superuser)', ping: 'ping - send packets to test a network connection', grep: 'grep - print lines that match a pattern', apt: 'apt - install and update software packages' };
    function bashExec(line) {
      line = line.trim();
      let m = /^for\s+(\w+)\s+in\s+(.+?)\s*;\s*do\s+(.+?)\s*;?\s*done$/.exec(line);
      if (m) {
        let items = m[2].trim(); const br = /^\{(\d+)\.\.(\d+)\}$/.exec(items);
        const list = br ? (() => { const l = []; loopRange(+br[1], +br[2], i => l.push(String(i))); return l; })() : tokenize(items, bashExpand);
        list.slice(0, 100).forEach(it => { vars[m[1]] = it; splitTop(m[3], [';']).forEach(s => bashExec(s)); });
        return;
      }
      m = /^if\s+\[\s+(.+?)\s+(-gt|-lt|-ge|-le|-eq|-ne|==|=|!=)\s+(.+?)\s+\]\s*;\s*then\s+(.+?)\s*;\s*(?:else\s+(.+?)\s*;\s*)?fi$/.exec(line);
      if (m) { const A = tokenize(m[1], bashExpand)[0] || ''; const B = tokenize(m[3], bashExpand)[0] || ''; const blk = compare(A, m[2], B) ? m[4] : (m[5] || ''); splitTop(blk, [';']).forEach(s => bashExec(s)); return; }
      const parts = splitTop(line, ['&&', ';']);
      if (parts.length > 1) { parts.forEach(s => bashExec(s)); return; }
      m = /^(?:export\s+)?([A-Za-z_]\w*)=(.*)$/.exec(line);
      if (m) { const v = tokenize(m[2], bashExpand); vars[m[1]] = v.join(' '); return; }
      line = line.replace(/\$\(\((.+?)\)\)/g, (mm, e) => { try { return fmtNum(evalExpr(e.replace(/\$?([A-Za-z_]\w*)/g, (x, n) => vars[n] !== undefined ? vars[n] : '0'), () => 0, x => x)); } catch (er) { return '0'; } });
      const a = tokenize(line, bashExpand);
      let c = a[0] || ''; let args = a.slice(1);
      let sudo = false;
      if (c === 'sudo') { sudo = true; c = args[0] || ''; args = args.slice(1); if (!c) { err('usage: sudo command'); return; } p('[sudo] password for student: (practice mode, no password needed)', 'dim'); }
      const flags = args.filter(x => /^-/.test(x)).join('');
      const files = args.filter(x => !/^-/.test(x));
      if (opts.ext && opts.ext(c, args, { sudo, line, p, err, mk, catFile, nodeAt, resolve, setHost: h => { hostName = h; }, host: () => hostName, vars, installed })) return;
      switch (c) {
        case 'help': p('Commands you can practice here:\n  ls [-l] [-a]   list files         cd folder   change folder\n  pwd            where am I?        mkdir name  make a folder\n  touch name     make empty file    cat file    show a file\n  echo text      print (> saves)    rm [-r]     delete\n  cp a b  mv a b  grep word file    clear  history\n  whoami  hostname  date  uname -a  df -h  free -h\n  ping host  ip a  man command  chmod +x file  ./script.sh\n  sudo apt update   sudo apt install cowsay\n  Variables: NAME="Ana" then echo $NAME     Math: echo $((5*3))\n  Loops: for i in 1 2 3; do echo $i; done'); return;
        case 'ls': {
          const r = nodeAt(resolve(files[0])); if (!r) { err(`ls: cannot access '${files[0]}': No such file or directory`); return; }
          if (!r.n.d) { p(files[0]); return; }
          let ks = Object.keys(r.n.c); if (/a/.test(flags)) ks = ['.', '..'].concat(ks, ['.bashrc']);
          if (/l/.test(flags)) { p('total ' + ks.length * 4); ks.forEach(k => { const f = r.n.c[k] || { d: true }; p(`${f.d ? 'drwxr-xr-x' : (f.x ? '-rwxr-xr-x' : '-rw-r--r--')} 1 student student ${String(f.d ? 4096 : sizeOf(f)).padStart(5)} ${TODAY.toDateString().slice(4, 10)} ${timeStr} ${k}`); }); }
          else p(ks.join('  ') || '');
          return;
        }
        case 'cd': { if (!files[0] || files[0] === '~') { cwd = HOME.slice(); return; } const r = nodeAt(resolve(files[0])); if (!r) { err(`bash: cd: ${files[0]}: No such file or directory`); return; } if (!r.n.d) { err(`bash: cd: ${files[0]}: Not a directory`); return; } cwd = r.real; return; }
        case 'pwd': p(fmtPath(cwd)); return;
        case 'mkdir': { if (!files.length) { err('mkdir: missing operand'); return; } files.forEach(f => { const s = mk(f, true); if (s === 'exists' && !/p/.test(flags)) err(`mkdir: cannot create directory '${f}': File exists`); else if (s === 'nopath') err(`mkdir: cannot create directory '${f}': No such file or directory`); }); return; }
        case 'touch': { if (!files.length) { err('touch: missing file operand'); return; } files.forEach(f => { const r = nodeAt(resolve(f)); if (!r) mk(f, false, ''); }); return; }
        case 'cat': { if (!files.length) { err('cat: missing file (try: cat readme.txt)'); return; } files.forEach(f => { const x = catFile(f); if (!x) err(`cat: ${f}: No such file or directory`); else if (x.dir) err(`cat: ${f}: Is a directory`); else p(x.txt); }); return; }
        case 'echo': p(files.join(' ')); return;
        case 'rm': case 'rmdir': { if (!files.length) { err(`${c}: missing operand`); return; } files.forEach(f => { const r = nodeAt(resolve(f)); if (!r) { err(`${c}: cannot remove '${f}': No such file or directory`); return; } if (r.n.d && c === 'rm' && !/r/i.test(flags)) { err(`rm: cannot remove '${f}': Is a directory (use rm -r)`); return; } const s = rmPath(f, c === 'rm'); if (s === 'notempty') err(`rmdir: failed to remove '${f}': Directory not empty`); }); return; }
        case 'cp': case 'mv': { if (files.length < 2) { err(`${c}: missing destination file operand`); return; } const r = nodeAt(resolve(files[0])); if (r && r.n.d && c === 'cp' && !/r/i.test(flags)) { err(`cp: -r not specified; omitting directory '${files[0]}'`); return; } const s = copyPath(files[0], files[1], c === 'mv'); if (s !== 'ok') err(`${c}: cannot stat '${files[0]}': No such file or directory`); return; }
        case 'grep': { const pat = files[0]; const fl = files.slice(1); if (!pat || !fl.length) { err('Usage: grep word file'); return; } fl.forEach(f => { const x = catFile(f); if (!x || x.dir) { err(`grep: ${f}: No such file or directory`); return; } x.txt.split('\n').filter(l => /i/.test(flags) ? l.toLowerCase().includes(pat.toLowerCase()) : l.includes(pat)).forEach(l => p(l)); }); return; }
        case 'clear': out = [{ clear: true }]; return;
        case 'whoami': p(sudo ? 'root' : 'student'); return;
        case 'hostname': p('techquest'); return;
        case 'date': p(TODAY.toString().split(' (')[0]); return;
        case 'uname': p(/a/.test(flags) ? 'Linux techquest 6.8.0-practice #1 SMP x86_64 GNU/Linux' : 'Linux'); return;
        case 'df': p('Filesystem      Size  Used Avail Use% Mounted on\n/dev/nvme0n1p2  476G  112G  340G  25% /\n/dev/nvme0n1p1  511M  6.1M  505M   2% /boot/efi'); return;
        case 'free': p('               total        used        free      shared  buff/cache   available\nMem:            15Gi       5.2Gi       6.1Gi       310Mi       4.1Gi        10Gi\nSwap:          2.0Gi          0B       2.0Gi'); return;
        case 'ping': { const h = files.find(x => !/^\d+$/.test(x)); if (!h) { err('ping: usage error: Destination address required'); return; } const n = /c/.test(flags) ? Math.min(+files.find(x => /^\d+$/.test(x)) || 4, 6) : 4; pingOut(h, n); if (!/c/.test(flags)) p('(Stopped after 4. On a real Linux computer, ping keeps going until you press Ctrl+C.)', 'dim'); return; }
        case 'ip': case 'ifconfig': p('2: wlan0: <BROADCAST,MULTICAST,UP> mtu 1500\n    link/ether 3c:52:82:1a:2b:3c\n    inet 192.168.1.42/24 brd 192.168.1.255 scope global wlan0'); return;
        case 'man': { const t = files[0]; if (!t) { err('What manual page do you want? (try: man ls)'); return; } p(MAN[t] ? 'NAME\n       ' + MAN[t] + '\n\n(Real man pages are much longer. Press q to quit them.)' : `No manual entry for ${t}`); return; }
        case 'history': hist.forEach((h, i) => p(`${String(i + 1).padStart(5)}  ${h}`)); return;
        case 'chmod': { const f = files[1]; const r = f && nodeAt(resolve(f)); if (!r) { err(`chmod: cannot access '${f || ''}': No such file or directory`); return; } if (/\+x/.test(args[0] || '') || /^7/.test(args[0] || '')) r.n.x = true; return; }
        case 'nano': case 'vim': case 'vi': p(`(The ${c} text editor would open here. In this practice terminal use: echo "text" > file.txt)`, 'dim'); return;
        case 'apt': case 'apt-get': {
          const sub = files[0];
          if (!sudo && (sub === 'install' || sub === 'update' || sub === 'upgrade')) { err('E: Could not open lock file - are you root?'); p('(Installing software needs admin power. Try again with sudo in front!)', 'dim'); return; }
          if (sub === 'update') { p('Hit:1 http://archive.example.org stable InRelease\nReading package lists... Done\nAll packages are up to date.'); return; }
          if (sub === 'upgrade') { p('Reading package lists... Done\nCalculating upgrade... Done\n0 upgraded, 0 newly installed.'); return; }
          if (sub === 'install') { const pk = files[1]; if (!pk) { err('E: Please name a package, e.g. sudo apt install cowsay'); return; } p(`Reading package lists... Done\nThe following NEW packages will be installed:\n  ${pk}\nUnpacking ${pk} ...\nSetting up ${pk} ... Done`); installed[pk] = true; return; }
          err('Try: sudo apt update   or   sudo apt install cowsay'); return;
        }
        case 'cowsay': { if (!installed.cowsay) { err('bash: cowsay: command not found'); p('(Install it first: sudo apt install cowsay)', 'dim'); return; } const msg = files.join(' ') || 'Moo!'; p(' ' + '_'.repeat(msg.length + 2) + '\n< ' + msg + ' >\n ' + '-'.repeat(msg.length + 2) + '\n        \\   ^__^\n         \\  (oo)\\_______\n            (__)\\       )\\/\\\n                ||----w |\n                ||     ||'); return; }
        case 'bash': case 'sh': { if (!files[0]) { p('(You are already in bash!)', 'dim'); return; } if (!runScript(files[0])) err(`bash: ${files[0]}: No such file or directory`); return; }
        case 'exit': p('(In a real terminal, this would close the window.)', 'dim'); return;
        case 'dir': case 'cls': case 'type': case 'ipconfig': err(`bash: ${c}: command not found`); p(c === 'cls' ? '(Tip: in Bash use "clear".)' : c === 'dir' ? '(Tip: in Bash use "ls".)' : c === 'type' ? '(Tip: in Bash use "cat" to show a file.)' : '(Tip: in Bash try "ip a".)', 'dim'); return;
      }
      if (/^\.\//.test(c) || c.startsWith('/')) {
        const r = nodeAt(resolve(c)); if (!r) { err(`bash: ${c}: No such file or directory`); return; }
        if (!r.n.x) { err(`bash: ${c}: Permission denied`); p(`(Make it executable first: chmod +x ${c.replace(/^\.\//, '')})`, 'dim'); return; }
        runScript(c); return;
      }
      if (catFile(c) && /\.sh$/.test(c)) { err(`bash: ${c}: command not found`); p(`(To run a script in this folder, type ./${c})`, 'dim'); return; }
      err(`bash: ${c}: command not found`); tipUnknown();
    }

    // ---------- shared execution
    function execLine(line, fromScript) {
      const red = splitRedirect(line);
      if (red && !/^(if|for|foreach)\b/i.test(line)) {
        const saved = out; out = [];
        runShell(red.cmd);
        const text = out.filter(o => !o.clear && o.c !== 'err' && o.c !== 'dim').map(o => o.t).join('\n');
        const errs = out.filter(o => o.c === 'err');
        out = saved; errs.forEach(e => out.push(e));
        const s = mk(red.file, false, text, red.append);
        if (s !== 'ok') err(shell === 'bash' ? `bash: ${red.file}: No such file or directory` : 'The system cannot find the path specified.');
        return;
      }
      runShell(line);
    }
    function runShell(line) { if (shell === 'cmd') cmdExec(line); else if (shell === 'ps') psExec(line); else bashExec(line); }

    // ---------- UI
    const titles = { cmd: 'Command Prompt (practice)', ps: 'Windows PowerShell (practice)', bash: 'Terminal: bash (practice)' };
    host.innerHTML = `<div class="term ${shell}"><div class="bar"><i></i><i></i><i></i><span>${titles[shell]}</span></div><div class="out" aria-live="polite"></div><div class="in"><span class="pr"></span><input type="text" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="command"></div></div>`;
    const $out = host.querySelector('.out'), $in = host.querySelector('input'), $pr = host.querySelector('.in .pr');
    $in.placeholder = opts.placeholder || '';
    const esc = s => String(s).replace(/[&<>]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[ch]));
    function write(items) { items.forEach(o => { if (o.clear) { $out.innerHTML = ''; return; } const d = document.createElement('div'); if (o.c) d.className = o.c; if (o.html) d.innerHTML = o.html; else d.textContent = o.t; $out.appendChild(d); }); $out.scrollTop = $out.scrollHeight; }
    function refreshPrompt() { $pr.textContent = prompt(); }
    const banner = { cmd: 'Microsoft Windows (TechQuest practice terminal)\nType HELP to see the commands you can practice.', ps: 'Windows PowerShell (TechQuest practice terminal)\nType Get-Help to see what you can practice.', bash: 'Welcome to the TechQuest Linux practice terminal!\nType help to see what you can practice.' };
    write([{ t: banner[shell], c: 'dim' }, { t: '' }]);
    refreshPrompt();
    const api = {
      run(line) {
        out = [];
        write([{ html: `<span class="pr">${esc(prompt())}</span> ${esc(line)}` }]);
        if (line.trim()) { hist.push(line); hIdx = hist.length; try { execLine(line.trim()); } catch (e) { err('Oops, something went wrong with that command. Try another one!'); } }
        write(out); refreshPrompt();
        if (opts.onCommand) opts.onCommand(line.trim(), api);
      },
      print(t, c) { write([{ t, c }]); },
      exists(path) { return !!nodeAt(resolve(path.startsWith('~') || path.startsWith('/') ? path : '~/' + path)); },
      existsRel(path) { const segs = HOME.concat(path.split('/').filter(Boolean)); return !!nodeAt(segs); },
      cwdName() { return cwd[cwd.length - 1] || ''; },
      atHome() { return cwd.join('/') === HOME.join('/'); },
      vars, focus() { $in.focus({ preventScroll: true }); }, setInput(v) { $in.value = v; $in.focus({ preventScroll: true }); }
    };
    $in.addEventListener('keydown', e => {
      if (e.key === 'Enter') { const v = $in.value; $in.value = ''; api.run(v); }
      else if (e.key === 'ArrowUp') { if (hIdx > 0) { hIdx--; $in.value = hist[hIdx]; } e.preventDefault(); }
      else if (e.key === 'ArrowDown') { if (hIdx < hist.length) { hIdx++; $in.value = hist[hIdx] || ''; } e.preventDefault(); }
      else if (e.key === 'l' && e.ctrlKey) { $out.innerHTML = ''; e.preventDefault(); }
    });
    host.querySelector('.term').addEventListener('click', () => { if (!window.getSelection().toString()) $in.focus({ preventScroll: true }); });
    return api;
  };
})();
