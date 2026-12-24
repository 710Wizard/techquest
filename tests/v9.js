const { chromium } = require('playwright');
/* v9 tests: welcome questions, path + Continue card, settings switches, every Lab solved end to end,
   coverage + exam-level bank, fix-it library, careers, community filters and moderation.
   Usage: node tests/v9.js [en|pt|es] (after python3 build.py) */
(async () => {
  const lang = process.argv[2] || 'en';
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, hasTouch: true });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  const r = []; const ok = (c, m) => { r.push(!!c); console.log((c ? '✓ ' : '✗ ') + m); };
  const url = 'file://' + __dirname + '/../dist/' + (process.env.TQ_FILE || 'index.html');
  const hash = async h => { await p.evaluate(h => { location.hash = '#' + h; }, h); await p.waitForTimeout(250); };
  const S = () => p.evaluate(() => window.__TQ.S);

  // --- welcome flow with the real splash
  await p.goto(url); await p.waitForTimeout(500);
  // quick start (24 Dec 2026): one tap opens Today; the name goes in Settings and the welcome questions open from "Personalize"
  await p.click(`.splash [data-cl="${lang}"]`).catch(() => {}); await p.click('.sp-cover'); await p.waitForTimeout(700);
  await p.$eval(`[data-l="${lang}"]`, e => e.click()); await hash('prefs'); await p.fill('.namebox input', 'Bia'); await hash('home');
  await p.evaluate(() => { const t = document.querySelector('.tour'); if (t) t.remove(); window.__TQ.S.tour = 1; window.__TQ.api.save(); }); await p.$eval('.t2-pers', e => e.click()); await p.waitForTimeout(400);
  ok(await p.isVisible('.onb'), 'welcome questions open from Personalize on Today');
  await p.click('.onb [data-v="teen"]'); await p.click('.onb [data-v="job"]'); await p.click('.onb [data-v="do"]'); await p.waitForTimeout(400);
  let s = await S();
  ok(s.onb && s.onb.goal === 'job' && s.onb.style === 'do' && s.name === 'Bia', 'answers saved, name kept');
  ok(!(await p.$('.onb')), 'welcome closes');
  ok(await p.isVisible('.t2-main'), 'big Continue button on Today');
  const first = await p.getAttribute('.t2-main', 'data-go');
  ok(/^m-(hd|job)/.test(first), 'job goal starts on the help-desk / career path (' + first + ')');
  ok(s.mode === 'explorer', 'age 12–15 gets the Basics level');
  ok(await p.evaluate(() => !window.V9.pathMods(window.__TQ.api).some(x => window.V9.isAdv(x.m.id))), 'Basics path leaves out the 16+ lessons');
  await p.evaluate(() => { window.__TQ.S.mode = 'pro'; }); ok(await p.evaluate(() => window.V9.pathMods(window.__TQ.api).length === window.__TQ.api.MODS.length), 'Full level (16+) path includes every lesson');
  await p.evaluate(() => { window.__TQ.S.mode = 'explorer'; });
  await hash('s-network'); ok((await p.$$('.mitem .adv-tag')).length >= 3, '16+ lessons are tagged in their section and still open'); await hash('home');
  ok((await p.$$('.td-plan > *')).length >= 3, "Today's plan shows a lesson, a review and a lab");
  ok(await p.isVisible('#bnav [data-go="lab"]'), 'Lab in the bottom menu');
  await p.reload(); await p.waitForTimeout(500);
  ok(!(await p.$('.onb')), 'welcome questions are not asked twice');
  await p.evaluate(() => { const s = document.querySelector('.splash'); if (s) s.remove(); });

  // --- settings switches
  for (const [cls, key] of [['st-dark', 'dark'], ['st-calm', 'calm'], ['st-lite', 'lite'], ['st-listen', 'listen']]) {
    await hash('prefs'); await p.evaluate(() => { const d = document.querySelector('details.settings, .settings'); if (d && 'open' in d) d.open = true; });
    const was = !!(await S())[key]; // the Modern preview build starts in dark mode
    await p.evaluate(c => document.querySelector('.' + c).click(), cls); await p.waitForTimeout(150);
    ok((await S())[key] === !was && await p.evaluate(([k, v]) => document.body.classList.contains(k === 'calm' ? 'calm' : k) === v, [key, !was]), 'switch works: ' + key);
    await p.evaluate(c => document.querySelector('.' + c).click(), cls); await p.waitForTimeout(100);
  }

  // --- Lab home
  await hash('lab'); ok((await p.$$('.arc')).length === 29, 'Lab shows 29 labs');

  // --- Network builder: solve all 5 missions through the UI
  await hash('lab-net');
  const setDev = async (id, f) => { await p.click(`[data-d="${id}"]`); for (const [k, v] of Object.entries(f)) { if (k === 'cable' || k === 'dhcp') { const c = await p.isChecked('.ne-' + k); if (c !== v) await p.click('.ne-' + k); } else await p.fill('.ne-' + k, v); } await p.click('.ne-ok'); };
  const checkNext = async () => { await p.click('.lab-check'); await p.waitForTimeout(100); const good = !!(await p.$('.fbx .fb.good')); if (good) { await p.click('.lab-next'); await p.waitForTimeout(100); } return good; };
  await p.click('.lab-check'); ok(await p.$('.fbx .fb.bad'), 'net: unsolved mission is not accepted');
  await p.selectOption('.np-f', 'pc3'); await p.selectOption('.np-t', 'prn'); await p.click('.np-go');
  ok(await p.$('.net-out.no'), 'net: ping fails across different networks');
  await setDev('pc3', { ip: '192.168.1.30' }); ok(await checkNext(), 'net mission 1 solved (fix IP)');
  await setDev('pc2', { cable: true }); ok(await checkNext(), 'net mission 2 solved (plug cable, DHCP)');
  await setDev('pc1', { gw: '192.168.1.1' }); ok(await checkNext(), 'net mission 3 solved (gateway)');
  await setDev('pc1', { ip: '192.168.1.20' }); ok(await checkNext(), 'net mission 4 solved (IP conflict)');
  await setDev('pc3', { ip: '192.168.1.33', mask: '255.255.255.0', gw: '192.168.1.1' }); ok(await checkNext(), 'net mission 5 solved (manual setup)');
  ok((await S()).lab.net === 1, 'net lab recorded as complete');

  // --- SQL lab
  await hash('lab-sql');
  const Q = ['select * from produtos', 'SELECT nome, preco FROM produtos WHERE preco > 200', 'select nome from produtos where estoque = 0', 'SELECT nome, preco FROM produtos ORDER BY preco LIMIT 3', "SELECT COUNT(*) FROM produtos WHERE categoria = 'redes'", 'SELECT categoria, COUNT(*) FROM produtos GROUP BY categoria', 'SELECT nome FROM cidades WHERE populacao_milhoes > 2.3 ORDER BY populacao_milhoes DESC'];
  await p.fill('.sql-in', 'selec oops'); await p.click('.sql-run'); ok(await p.$('.lab-body .fb.bad'), 'sql: bad query gives a friendly error');
  let sqlOK = true; for (const q of Q) { await p.fill('.sql-in', q); await p.click('.sql-run'); await p.waitForTimeout(60); if (!(await checkNext())) { sqlOK = false; console.log('  failed:', q); break; } }
  ok(sqlOK, 'sql: all 7 missions solved'); ok((await S()).lab.sql === 1, 'sql lab recorded');
  ok(await p.evaluate(() => { const q = window.V9.sql; return q("select avg(preco) from produtos where categoria='redes'")[0]['avg(preco)'] === 139 && q("select nome from produtos where nome like 'M%' or preco >= 1400").length === 3 && q('select max(estoque), min(preco) from produtos')[0]['max(estoque)'] === 100; }), 'sql engine: AVG, LIKE, OR, MAX/MIN');

  // --- Windows break-fix
  await hash('lab-win');
  await p.click('[data-end="0"]'); ok(await p.$('.win .fb.bad'), 'win: ending a Windows process is refused');
  await p.click('.win-t tr.hotp [data-end]'); ok(await checkNext(), 'win mission 1 solved (end runaway process)');
  await p.click('[data-tab="dm"]'); await p.click('[data-dm="1"]'); ok(await checkNext(), 'win mission 2 solved (update driver)');
  await p.click('[data-tab="su"]'); ok(/4 min/.test(await p.textContent('.boot')), 'win: start-up time shows almost 5 minutes');
  await p.click('[data-su="0"]'); ok(await p.$(".win .fb.bad") && await p.$('[data-su="0"][aria-checked="false"]'), 'win: turning the antivirus off warns and shows its status'); await p.click('[data-su="0"]');
  for (const i of [3, 4, 5]) await p.click(`[data-su="${i}"]`); ok(/1 min/.test(await p.textContent('.boot')), 'win: start-up time drops to about 1 minute'); ok(await checkNext(), 'win mission 3 solved (startup apps)');
  await p.click('[data-tab="ev"]'); await p.click('[data-act="ignore"]'); await p.click('.lab-check'); ok(await p.$('.fbx .fb.bad'), 'win: wrong decision not accepted');
  await p.click('[data-act="disk"]'); ok(await checkNext(), 'win mission 4 solved (failing disk)'); ok((await S()).lab.win === 1, 'win lab recorded');

  // --- Help-desk shift: perfect run in the right order
  await hash('lab-desk');
  const TK = { 101: 0, 102: 1, 105: 1, 103: 2, 104: 3 };
  for (const id of [101, 102, 105, 103, 104]) {
    await p.click(`[data-t="${id}"]`); await p.click(`[data-p="${TK[id]}"]`);
    const right = await p.evaluate(id => { const t = window.V9.DESK.find(x => x.id === id); return { a: t.oa.findIndex(i => t.acts[i][1]), n: t.on.findIndex(i => t.notes[i][1]) }; }, id);
    await p.click(`[data-a="${right.a}"]`); await p.click(`[data-n="${right.n}"]`);
    await p.click('.dk-ok'); await p.waitForTimeout(80);
  }
  ok(/20\/20/.test(await p.textContent('.lab-stage h3')), 'desk: perfect shift scores 20/20 with every SLA met'); ok((await S()).lab.desk === 1, 'desk lab recorded');
  await p.click('.dk-again'); for (const id of [104, 103, 105, 102, 101]) { await p.click(`[data-t="${id}"]`); await p.click('[data-p="3"]'); await p.click('[data-a="0"]'); await p.click('[data-n="0"]'); await p.click('.dk-ok'); }
  ok(/missed|estourado|incumplido/.test(await p.textContent('.lab-stage')), 'desk: doing P1 last misses its SLA');

  ok(await p.evaluate(() => window.V9.DESK.every(t => [t.acts, t.notes].every(o => { const L = o.map(x => window.__TQ.api.t(x[0]).length); const okI = o.findIndex(x => x[1]); return L.some((l, i) => i !== okI && l > L[okI]); }))), 'desk: the longest option is never the only clue (a wrong one is always longer)');
  // --- Linux terminal
  await hash('lab-linux');
  const cmds = ['pwd', 'ls -l', 'cd Documents', 'cat notes.txt', 'mkdir backup', 'cp notes.txt backup/', 'grep copies notes.txt', 'cd ..', 'chmod +x hello.sh', 'ping 192.168.1.1'];
  for (const c of cmds) { await p.fill('.term input', c); await p.keyboard.press('Enter'); await p.waitForTimeout(c.startsWith('ping') ? 900 : 120); }
  await p.waitForTimeout(600);
  ok((await S()).lab.linux === 1, 'linux: all 10 terminal missions solved');

  // --- top-bar back button (v9.4)
  await hash('s-network'); await hash('m-net1'); await hash('lab'); await p.click('.tb-back'); await p.waitForTimeout(150); ok((await p.evaluate(() => location.hash)) === '#m-net1', 'top-bar back goes to the previous screen');
  await p.click('.tb-back'); await p.waitForTimeout(150); ok((await p.evaluate(() => location.hash)) === '#s-network', 'back again goes one more step');
  await hash('home'); ok(!(await p.$('.tb-back')), 'no back button on home');

  // --- Drives & printers lab (v9.3)
  await hash('lab-drive');
  const term = async c => { await p.click('[data-tab="term"]'); await p.fill('.dr-ti', c); await p.press('.dr-ti', 'Enter'); await p.waitForTimeout(60); };
  await p.selectOption('.dr-l', 'H:'); await p.fill('.dr-p', '\\\\fs01\\hr'); await p.click('.dr-r'); await p.click('.dr-go');
  ok(!(await checkNext()), 'drive: mapping without "reconnect at sign-in" is not accepted');
  await p.click('[data-dc="H"]'); await p.selectOption('.dr-l', 'H:'); await p.fill('.dr-p', '\\\\fs01\\hr'); await p.click('.dr-go'); ok(await checkNext(), 'drive mission 1 solved (map H: with reconnect)');
  await term('ping fs-old'); ok(/could not find host/.test(await p.textContent('.dr-out')), 'drive: ping to the retired server fails');
  await term('net use S: \\\\fs01\\public /persistent:yes'); ok(/\b85\b/.test(await p.textContent('.dr-out')), 'drive: letter in use gives system error 85');
  await term('net use S: /delete'); await term('net use S: \\\\fs01\\public /persistent:yes'); await term('net use'); ok(/OK\s+S:/.test(await p.textContent('.dr-out')), 'drive: net use lists the new mapping');
  ok(await checkNext(), 'drive mission 2 solved (remap S: with net use)');
  await p.click('.pr-scan'); ok((await p.$$('[data-addp]')).length === 1, 'printers: Add device finds only the lobby printer');
  await p.fill('.pr-in', '192.168.1.99'); await p.click('.pr-go'); ok(await p.$('.win .fb.bad'), 'printers: wrong IP finds no printer');
  await p.fill('.pr-in', '192.168.1.50'); await p.click('.pr-go'); ok(await checkNext(), 'drive mission 3 solved (printer by IP)');
  await term('Add-Printer -ConnectionName \\\\ps01\\Finance-Printer'); await p.click('[data-tab="pr"]'); await p.click('[data-def="Finance-Printer (ps01)"]'); ok(await checkNext(), 'drive mission 4 solved (print server + default)');
  await p.selectOption('.dr-l', 'F:'); await p.fill('.dr-p', '\\\\fs01\\finance'); await p.click('.dr-go'); ok(/5/.test(await p.textContent('.win .fb.bad')), 'drive: finance share gives access denied');
  await p.click('[data-ch="admin"]'); ok(!(await checkNext()), 'drive: mapping with an admin account is not accepted');
  await p.click('[data-ch="mgr"]'); ok(await checkNext(), 'drive mission 5 solved (escalate for approval)'); ok((await S()).lab.drive === 1, 'drive lab recorded');

  // --- Warranty & RMA lab (v9.3)
  await hash('lab-rma');
  await p.fill('.dr-ti', 'wmic bios get serialnumber'); await p.press('.dr-ti', 'Enter'); await p.waitForTimeout(60);
  const ser = (await p.textContent('.dr-out')).match(/NT[0-9A-Z]{7}/)[0]; ok(ser === 'NT7XK2P93', 'rma: wmic shows the serial number');
  await p.fill('.dr-ti', 'Get-CimInstance Win32_BIOS | Select SerialNumber'); await p.press('.dr-ti', 'Enter'); ok((await p.textContent('.dr-out')).split(ser).length === 3, 'rma: PowerShell shows it too');
  await p.click('[data-tab="port"]'); await p.fill('.rm-ser', 'NT7XK2P9'); await p.click('.rm-look'); ok(await p.$('.win .fb.bad'), 'rma: a mistyped serial is not found');
  await p.fill('.rm-ser', ser.toLowerCase()); await p.click('.rm-look'); ok(await checkNext(), 'rma mission 1 solved (serial + warranty lookup)');
  await p.click('[data-tab="diag"]'); await p.click('.rm-diag'); ok(/2000-0131/.test(await p.textContent('.win-t')), 'rma: diagnostics show the battery error code');
  await p.click('[data-tab="port"]'); await p.selectOption('.rm-part', 'battery'); await p.fill('.rm-code', '2000-0131'); for (const k of ['t1', 't2', 't4']) await p.check(`[data-t="${k}"]`); await p.selectOption('.rm-svc', 'onsite'); await p.click('.rm-send');
  ok(/void|cancelar|anular/.test(await p.textContent('.win .fb.bad')), 'rma: opening the laptop yourself is flagged');
  await p.uncheck('[data-t="t4"]'); await p.click('.rm-send'); ok(/RMA-58213/.test(await p.textContent('.win')), 'rma: case approved with an RMA number'); ok(await checkNext(), 'rma mission 2 solved (case form)');
  await p.selectOption('.rm-st', 'rep'); await p.fill('.rm-note', 'Battery swap, case RMA-58213'); await p.click('.rm-save'); ok(await checkNext(), 'rma mission 3 solved (inventory updated)');
  await p.fill('.rm-ser', 'NT3QL81'); await p.click('.rm-look'); ok(/2025-06-30/.test(await p.textContent('.win')), 'rma: second laptop shows expired warranty');
  await p.click('[data-ch="quote"]'); ok(await checkNext(), 'rma mission 4 solved (out of warranty decision)'); ok((await S()).lab.rma === 1, 'rma lab recorded');

  // --- Router & switch CLI lab (v9.5)
  await hash('lab-ios');
  const ios = async c => { await p.fill('.ios-in', c); await p.press('.ios-in', 'Enter'); await p.waitForTimeout(25); };
  const iosOut = () => p.textContent('.ios-out');
  await ios('conf t'); ok(/Invalid input/.test(await iosOut()), 'ios: config mode needs enable first');
  for (const c of ['en', 'conf t', 'host SW1']) await ios(c); ok(/SW1\(config\)#/.test(await p.textContent('.ios-pr')), 'ios: prompt shows the new hostname'); ok(await checkNext(), 'ios mission 1 solved (hostname)');
  for (const c of ['vlan 10', 'name sales', 'exit', 'vlan 20', 'name hr', 'end', 'sh vlan br']) await ios(c); ok(/10\s+SALES/.test(await iosOut()), 'ios: show vlan brief lists the new VLANs'); ok(await checkNext(), 'ios mission 2 solved (VLANs)');
  for (const c of ['conf t', 'int f0/1', 'sw mode acc', 'sw acc vlan 10', 'int fa0/2', 'switchport mode access', 'switchport access vlan 20', 'end']) await ios(c); ok(await checkNext(), 'ios mission 3 solved (access ports)');
  for (const c of ['conf t', 'int g0/1', 'switchport mode trunk', 'end']) await ios(c); ok(await checkNext(), 'ios mission 4 solved (trunk)');
  ok(await p.$('[data-dev="r"].on'), 'ios: router tab opens for the router missions');
  for (const c of ['en', 'conf t', 'hostname R1', 'int g0/0', 'ip add 203.0.113.2 255.255.255.252']) await ios(c);
  await p.click('.lab-check'); ok(/no shutdown/.test(await p.textContent('.fbx')), 'ios: a shut-down port gets a specific hint'); await ios('no shut'); ok(await checkNext(), 'ios mission 5 solved (router uplink)');
  for (const c of ['int g0/1.10', 'encapsulation dot1q 10', 'ip address 192.168.10.1 255.255.255.0', 'int g0/1.20', 'enc dot1q 20', 'ip add 192.168.20.1 255.255.255.0', 'int g0/1', 'no shut', 'do ping 192.168.20.10']) await ios(c);
  ok(/!!!!!/.test(await iosOut()), 'ios: ping through router-on-a-stick succeeds'); ok(await checkNext(), 'ios mission 6 solved (router on a stick)');
  for (const c of ['exit', 'ip route 0.0.0.0 0.0.0.0 203.0.113.1', 'do sh ip route']) await ios(c); ok(/Gateway of last resort is 203\.0\.113\.1/.test(await iosOut()), 'ios: show ip route shows the default route'); ok(await checkNext(), 'ios mission 7 solved (default route)');
  await ios('end'); await ios('copy run start'); await p.click('[data-dev="r"]'); await ios('end'); await ios('wr'); await p.click('[data-dev="r"]'); ok(await checkNext(), 'ios mission 8 solved (save both)');
  for (const c of ['conf t', 'router ospf 1', 'network 192.168.10.0 0.0.0.255 area 0', 'network 192.168.20.0 0.0.0.255 area 0', 'end']) await ios(c); ok(await checkNext(), 'ios mission 9 solved (OSPF)');
  for (const c of ['conf t', 'access-list 10 deny 192.168.20.0 0.0.0.255', 'int g0/0', 'ip access-group 10 out']) await ios(c); await p.click('.lab-check'); ok(/deny any/.test(await p.textContent('.fbx')), 'ios: missing permit any explains the implicit deny');
  await ios('access-list 10 permit any'); ok(await checkNext(), 'ios mission 10 solved (ACL)'); ok((await S()).lab.ios === 1, 'ios lab recorded');

  // --- Virtual machine lab (v9.6)
  await hash('lab-vm');
  const vmc = async c => { await p.fill('.vm-in', c); await p.press('.vm-in', 'Enter'); await p.waitForTimeout(25); };
  const newVm = async (n, iso, cpu, ram, disk, tpm) => { await p.click('[data-tab="nw"]'); await p.fill('.nv-name', n); await p.selectOption('.nv-iso', iso); await p.selectOption('.nv-cpu', cpu); await p.selectOption('.nv-ram', ram); await p.selectOption('.nv-disk', disk); if (tpm) await p.check('.nv-tpm'); await p.click('.nv-go'); };
  await newVm('web01', 'ubs', '2', '2', '25'); ok(await checkNext(), 'vm mission 1 solved (create VM)');
  await p.click('.vm-start'); ok(/VT-x/.test(await p.textContent('.win .fb.bad')), 'vm: starting fails while VT-x is off');
  await p.click('[data-tab="fw"]'); await p.click('.fw-vt'); await p.click('.fw-save'); await p.click('[data-sel="web01"]'); await p.click('.vm-start'); ok(await checkNext(), 'vm mission 2 solved (enable VT-x, install)');
  await newVm('pc01', 'w11', '2', '4', '64'); await p.click('.vm-start'); ok(/TPM/.test(await p.textContent('.win .fb.bad')), 'vm: Windows 11 refuses to install without TPM');
  await p.click('[data-sub="set"]'); await p.check('.vs-tpm'); await p.click('.vs-save'); await p.click('.vm-start'); ok(await checkNext(), 'vm mission 3 solved (Windows 11 requirements)');
  await p.click('[data-sub="con"]'); await vmc('ipconfig'); ok(/10\.0\.2\.15/.test(await p.textContent('.vm-out')), 'vm: plain NAT gives the shared 10.0.2.15 address');
  for (const n of ['web01', 'pc01']) { await p.click(`[data-sel="${n}"]`); await p.click('[data-sub="set"]'); await p.selectOption('.vs-net', 'natnet'); await p.click('.vs-save'); }
  await p.click('[data-sel="pc01"]'); await p.click('[data-sub="con"]'); await vmc('ping 10.0.2.4'); ok(/Received = 4/.test(await p.textContent('.vm-out')), 'vm: pc01 pings web01 on the NAT Network'); ok(await checkNext(), 'vm mission 4 solved (NAT Network)');
  await p.click('.vs-snap'); await p.click('.vs-risky'); ok(/web01 (won't boot|não inicia|no arranca)/.test(await p.textContent('.win')), 'vm: the test update breaks web01'); await p.click('[data-rs="0"]'); ok(await checkNext(), 'vm mission 5 solved (snapshot restore)');
  await p.click('[data-sub="con"]'); await vmc('apt install nginx'); ok(/sudo/.test(await p.textContent('.vm-out')), 'vm: installing without sudo is refused');
  await vmc('sudo apt install nginx'); await p.click('[data-sel="pc01"]'); await p.click('[data-sub="con"]'); await vmc('curl http://10.0.2.4'); ok(/Welcome to nginx/.test(await p.textContent('.vm-out')), 'vm: pc01 loads the web page'); ok(await checkNext(), 'vm mission 6 solved (web server)');
  ok(await p.$eval('.vs-ram', e => e.disabled), 'vm: memory is locked while the VM runs'); await p.click('.vm-stop'); await p.click('[data-sub="set"]'); await p.selectOption('.vs-ram', '4'); await p.click('.vs-save'); await p.click('.vm-start'); ok(await checkNext(), 'vm mission 7 solved (resize safely)'); ok((await S()).lab.vm === 1, 'vm lab recorded');

  // --- Home & small-office router lab (v9.7)
  await hash('lab-soho');
  const so = s2 => p.click(`[data-tab="${s2}"]`);
  await p.fill('.so-adm', 'admin123'); await p.click('.so-asave'); ok(await p.$('.win .fb.bad'), 'soho: weak admin password refused');
  await p.fill('.so-adm', 'Laranja-Azul-Chuva-27'); await p.click('.so-asave'); ok(await checkNext(), 'soho mission 1 solved (admin password)');
  await p.fill('.so-ssid', 'CasaSilva'); await p.selectOption('.so-sec', 'wpa3'); await p.fill('.so-pass', 'quatro-gatos-no-telhado'); await p.click('.so-wsave');
  ok(await p.evaluate(() => !window.V9._soho.online('pr')), 'soho: WPA3-only drops the old WPA2 printer'); await p.selectOption('.so-sec', 'wpa23'); await p.click('.so-wsave'); ok(await checkNext(), 'soho mission 2 solved (WPA2/WPA3 transition)');
  await p.selectOption('.so-ch', '6'); await p.selectOption('.so-w', '20'); await p.click('.so-wsave'); ok(await checkNext(), 'soho mission 3 solved (channel 6, 20 MHz)');
  await p.check('.so-gon'); await p.fill('.so-gssid', 'CasaSilva-Visitas'); await p.fill('.so-gpass', 'cafe-com-pao-2026'); await p.check('.so-giso'); await p.click('.so-gsave'); ok(await checkNext(), 'soho mission 4 solved (isolated guest network)');
  await p.selectOption('.so-rdev', 'pr'); await p.fill('.so-rip', '192.168.0.1'); await p.click('.so-radd'); ok(await p.$('.win .fb.bad'), 'soho: reserving the router IP is refused');
  await p.fill('.so-rip', '192.168.0.50'); await p.click('.so-radd'); ok(await checkNext(), 'soho mission 5 solved (DHCP reservation)');
  await p.fill('.so-fn', 'Minecraft'); await p.fill('.so-fe', '25565'); await p.fill('.so-fip', '192.168.0.70'); await p.fill('.so-fi', '25565'); await p.click('.so-fadd'); await p.click('[data-ch="risk"]'); ok(await checkNext(), 'soho mission 6 solved (port forward + risk)');
  await p.click('.so-fw'); await so('sec'); await p.uncheck('.so-wps'); await p.uncheck('.so-upnp'); await p.click('.so-ssave'); ok(await checkNext(), 'soho mission 7 solved (firmware, WPS, UPnP)');
  await p.click('[data-rm="1,1"]'); ok(await p.evaluate(() => window.V9._soho.cov().some(d => d < -67)), 'soho: a hallway AP leaves a weak room');
  await p.click('[data-rm="2,1"]'); await p.selectOption('.so-bh', 'wired'); await p.selectOption('.so-pw', 'poe'); await p.check('.so-same'); ok(await checkNext(), 'soho mission 8 solved (wired PoE access point, roaming)');
  await p.click('.so-test'); ok(/resolve/.test(await p.textContent('.win .fb')), 'soho: internet test points to DNS');
  await so('sec'); await p.check('[data-al="lt"]'); await p.selectOption('.so-dns', 'auto'); await p.click('.so-ssave'); ok(await checkNext(), 'soho mission 9 solved (MAC filter + DNS tickets)'); ok((await S()).lab.soho === 1, 'soho lab recorded');

  // --- Network troubleshooting tools lab (v9.7)
  await hash('lab-ntool');
  const nt = async c => { await p.fill('.nt-in', c); await p.press('.nt-in', 'Enter'); await p.waitForTimeout(20); };
  await nt('ipconfig'); ok(/169\.254/.test(await p.textContent('.nt-out')), 'ntool: APIPA address shown'); await nt('ipconfig /renew'); ok(await checkNext(), 'ntool mission 1 solved (renew)');
  await p.click('[data-ans="dns"]'); await p.click('.lab-check'); ok(/nslookup/.test(await p.textContent('.fbx')), 'ntool: must investigate before answering');
  await nt('nslookup intranet.local'); ok(await checkNext(), 'ntool mission 2 solved (DNS)');
  await nt('tracert 10.50.0.10'); await p.click('[data-ans="h3"]'); ok(await checkNext(), 'ntool mission 3 solved (tracert hop)');
  await nt('netstat -ano'); await nt('tasklist /fi "pid eq 7312"'); ok(/svch0st/.test(await p.textContent('.nt-out')), 'ntool: tasklist names the PID'); await p.fill('.nt-txt', 'svch0st.exe'); ok(await checkNext(), 'ntool mission 4 solved (netstat + tasklist)');
  await nt('ping 192.168.10.20'); await nt('arp -a'); await p.fill('.nt-txt', '3c-2a-f4-11-22-33'); ok(await checkNext(), 'ntool mission 5 solved (arp)');
  await p.click('[data-ans="toner"]'); ok(await checkNext(), 'ntool mission 6 solved (toner)'); ok((await S()).lab.ntool === 1, 'ntool lab recorded');

  // --- Network pathway part 2 + Network+ (v9.7)
  ok(await p.evaluate(() => ['net11', 'net12', 'net13', 'net14', 'net15', 'net16'].every(id => { const x = window.__TQ.api.findMod(id); return x && x.s.id === 'network' && x.m.quiz.length === 5 && (window.TQ_RW[id].n || []).length; })), 'six new network lessons with Network+ tags');
  ok(await p.evaluate(() => window.V9.PATHS.find(x => x.id === 'network').items.every(i => i.s === 'c')), 'Network pathway fully covered');
  ok(await p.evaluate(() => { const A = window.__TQ.api; return Object.values(window.V9.examPools(A, 'n')).every(l => new Set(l.map(o => o.q)).size >= 25); }), 'every Network+ domain has 25+ questions to draw from');
  ok(await p.evaluate(() => { const A = window.__TQ.api; const q = window.V9.examBuild(A, 'n', 90); return q.length === 90 && new Set(q.map(o => o.q)).size === 90; }), 'full Network+ exam: 90 unique questions');

  // --- Network pathway part 1 lessons (v9.5)
  ok(await p.evaluate(() => ['net8', 'net9', 'net10'].every(id => { const x = window.__TQ.api.findMod(id); return x && x.s.id === 'network' && x.m.quiz.length === 5; })), 'three new network lessons with quizzes');
  ok(await p.evaluate(() => ['net9', 'net10'].every(window.V9.isAdv) && !window.V9.isAdv('net8')), 'switching and routing lessons are 16+');
  ok(await p.evaluate(() => { const it = window.V9.PATHS.find(x => x.id === 'network').items; const hit = ['net8', 'net9', 'net10', 'lab-ios'].map(id => it.filter(i => i.ids.includes(id))); return hit.every(h => h.length && h.every(i => i.s === 'c')); }), 'Network pathway: OSI, CLI, routing and STP covered');
  ok(await p.evaluate(() => window.V9DATA.BANK.filter(q => q.dom.startsWith('n:')).length >= 15), 'network exam-level questions added');

  // --- new IT Support lessons (v9.3)
  ok(await p.evaluate(() => ['sup1', 'sup2', 'sup3', 'sup4', 'sup5', 'sup6'].every(id => { const x = window.__TQ.api.findMod(id); return x && x.m.quiz.length === 5 && x.m.lesson.length >= 4 && (window.TQ_RW[id].ap || []).length; })), 'six IT Support lessons with quizzes and A+ tags');
  ok(await p.evaluate(() => ['sup2', 'sup3', 'sup4'].every(window.V9.isAdv) && !window.V9.isAdv('sup1')), 'deeper support lessons are marked 16+');
  ok(await p.evaluate(() => window.V9.PATHS.find(x => x.id === 'support').items.filter(i => i.s === 'm').length === 0), 'IT Support pathway has no missing topics');

  // --- coverage, bank, weak spots
  await hash('coverage');
  ok(await p.evaluate(() => { const c = {}; window.V9DATA.BANK.forEach(q => { c[q.dom] = (c[q.dom] || 0) + 1; if (q.why.length !== q.o.length) c.bad = 1; }); const ap = Object.keys(c).filter(k => /^(tp|c1|c2):/.test(k)); return !c.bad && ap.length === 15 && ap.every(k => c[k] >= 2); }), 'exam-level bank covers all 15 domains, every option explained');
  const NDOM = await p.evaluate(() => ['tp', 'c1', 'c2', 'n'].concat(Object.keys(CERTMAP).filter(k => CERTMAP[k].exam)).reduce((s, k) => s + CERTMAP[k].d.length, 0)); ok((await p.$$('.cov')).length === NDOM, `coverage lists all ${NDOM} exam domains (Tech+, A+, Network+ and the newer exams)`); ok(!(await p.$('.cov.gap')), 'no exam domain is without lessons');
  await p.evaluate(() => document.querySelectorAll('details.fold').forEach(d => { d.open = true; })); // coverage panels fold since 23 Dec
  await p.click('.bank-go'); await p.waitForTimeout(150);
  ok(await p.isVisible('.bank-tag'), 'exam-level question shows its exam tag and level');
  await p.click('.bank-box .opts button'); await p.waitForTimeout(100);
  ok((await p.$$('.whyall li')).length === 4, 'every option gets its own explanation');
  s = await S(); ok(Object.keys(s.qstat).some(k => k.startsWith('bank:')), 'answer counted in on-device stats');
  await p.evaluate(() => { const S = window.__TQ.S; S.qstat.net2 = [1, 5]; window.__TQ.api.save(); }); await hash('home'); await hash('coverage');
  ok(await p.$('.weak-i[data-go="m-net2"]'), 'weak spot appears after low quiz results');
  ok((await p.$$('.facts li')).length >= 10, 'fact registry shown with check dates');

  // --- timed A+ practice exams (v9.3)
  ok(await p.evaluate(() => { const A = window.__TQ.api; return ['c1', 'c2'].every(c => { const q = window.V9.examBuild(A, c, 90); const d = {}; q.forEach(o => d[o.dom] = (d[o.dom] || 0) + 1); const w = CERTMAP[c].d.map(x => x[1]); return q.length === 90 && new Set(q.map(o => o.q)).size === 90 && w.every((x, i) => Math.abs((d[i + 1] || 0) - 90 * x / 100) <= 1); }); }), 'full exams: 90 unique questions, weighted by domain');
  ok(await p.evaluate(() => { const A = window.__TQ.api; return ['c1', 'c2'].every(c => Object.values(window.V9.examPools(A, c)).every(l => l.length >= 30)); }), 'every A+ domain has at least 30 questions to draw from');
  await p.$eval('.ex-go[data-core="c1"][data-n="20"]',b=>{const s=document.querySelector(".ex-pick"),c=b.closest(".ex-core");if(s&&c){const i=[...document.querySelectorAll(".ex-panel .ex-core")].indexOf(c);s.value=i;s.dispatchEvent(new Event("change"))}b.click()}); await p.waitForTimeout(150);
  ok(/\d\d:\d\d/.test(await p.textContent('.ex-clock')), 'exam: clock is running');
  await p.click('.ex-body .opts button'); ok(!(await p.$('.ex-body .fb')), 'exam: no feedback before submitting');
  await p.click('.ex-flag'); ok(await p.$('.ex-grid button.fl.ans'), 'exam: question marked answered and flagged');
  await p.click('.ex-next'); await p.click('.ex-prev'); ok(await p.$('.ex-body .opts button.picked'), 'exam: answer kept when going back');
  await p.click('.ex-sub2'); ok(/19/.test(await p.textContent('.ex-confirm')), 'exam: warns about 19 unanswered questions');
  await p.click('.ex-yes'); await p.waitForTimeout(150);
  ok(await p.$('.ex-score') && (await p.$$('.ex-res .cov')).length === 5, 'exam: scaled score and 5 Core 1 domains in the result');
  ok((await p.$$('.ex-w')).length >= 19, 'exam: mistakes listed for review');
  s = await S(); ok(s.exams && s.exams.length === 1 && s.exams[0].c === 'c1' && s.exams[0].n === 20, 'exam result saved on the device');
  await p.click('.ex-back'); await p.waitForTimeout(150); ok(/220-1201 · 1?\d\/20/.test(await p.textContent('.ex-panel')), 'coverage shows the last exam result');
  ok(await p.evaluate(() => new Promise(r => { const A = window.__TQ.api; const el = document.querySelector('#app') || document.body; const real = Date.now; window.V9.examRun(el, A, 'c2', 20); Date.now = () => real() + 21 * 60 * 1000; setTimeout(() => { Date.now = real; r(/⏰/.test(document.body.textContent)); }, 1300); })), 'exam: submits by itself when time runs out');
  await hash('home');

  // --- fix-it library and careers
  await hash('symptoms'); const all = (await p.$$('.sy')).length; await p.fill('.sy-q', lang === 'en' ? 'printer' : 'impres'); await p.waitForTimeout(100);
  const some = (await p.$$('.sy')).length; ok(all >= 24 && some > 0 && some < all, `fix-it library searches (${some} of ${all})`);
  await hash('careers'); ok((await p.$$('.job')).length === 6 && (await p.$$('.tree-s')).length === 3, 'careers: jobs and certificate tree');
  ok((await p.$$('.job [data-go]')).length >= 12, 'careers link to lessons');

  // --- pathways
  await hash('paths'); ok((await p.$$('.pw-card')).length === 7, 'pathways page lists 7 career pathways');
  ok(await p.evaluate(() => window.V9.PATHS.every(x => x.items.every(i => i.s === 'c' || i.lk) && x.items.flatMap(i => i.ids).every(id => id.startsWith('lab-') || id.startsWith('play-') || id === 'coverage' || window.__TQ.api.findMod(id)))), 'every pathway topic links to a lesson or a free official course');
  await hash('path-network'); ok((await p.$$('.pw-i.s-c')).length >= 19, 'network pathway topics all covered');
  await p.click('.pw-pick'); ok((await S()).path === 'network', 'learner can choose a pathway');
  await hash('home'); const pgo = await p.getAttribute('.td-step[data-step="l"]', 'data-to'); // the main button may offer an unfinished lab first; the lesson step follows the path ok(await p.evaluate(g => window.V9.pathModsFor(window.__TQ.api, 'network').some(x => 'm-' + x.m.id === g), pgo), 'Continue follows the chosen pathway (' + pgo + ')');
  await p.evaluate(() => { delete window.__TQ.S.path; window.__TQ.api.save(); });

  // --- community
  await hash('community');
  const seeds = (await p.$$('.cm-list .cm-post')).length; ok(seeds === 8, 'community shows answered questions');
  await p.fill('.cm-q', lang === 'en' ? 'password' : lang === 'pt' ? 'senha' : 'contraseña'); await p.waitForTimeout(150);
  ok((await p.$$('.cm-sg')).length > 0, 'typing a question suggests existing answers first');
  await p.click('.cm-ask');
  const send = async (t) => { await p.fill('.cm-text', t); await p.click('.cm-form button'); await p.waitForTimeout(120); };
  await send('My number is 11 98765-4321 call me please'); ok(await p.$('.cm-form .fb.bad'), 'phone number is blocked');
  await send('write to me at ana@email.com about routers'); ok(await p.$('.cm-form .fb.bad'), 'email is blocked');
  await send('add me on whatsapp to talk about wifi'); ok(await p.$('.cm-form .fb.bad'), 'moving to private chat apps is blocked');
  await send('you are an idiot and your router is bad'); ok(await p.$('.cm-form .fb.bad'), 'unkind words are blocked');
  await send('Why does my PC with IP 192.168.1.10 not reach 192.168.2.50?'); await p.waitForTimeout(150);
  ok(await p.$('.cm-post.pend') && (await p.$$('.cm-list .cm-post')).length === seeds, 'a clean question (with IP addresses) is sent but hidden until approved');
  await p.evaluate(() => { document.querySelector('.cm-mod').open = true; }); await p.fill('.cm-ans', 'They are in different networks. Check the mask.'); await p.click('.cm-ok'); await p.waitForTimeout(150);
  ok((await p.$$('.cm-list .cm-post')).length === seeds + 1, 'after moderator approval the question appears with its answer');
  await p.click('.cm-list .cm-post summary'); await p.click('.cm-rep'); ok(await p.evaluate(() => JSON.parse(localStorage.getItem('tq-community-reports')).length === 1), 'report button records a report');

  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  console.log(`${r.filter(Boolean).length}/${r.length} passed (${lang})`); await b.close(); process.exit(r.every(Boolean) ? 0 : 1);
})();
