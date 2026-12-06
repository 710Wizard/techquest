const { chromium } = require('playwright');
// Beta 1.2: Server room lab, Intune & Autopilot lab, PC & server parts builder, new Server Administration unit and endpoint lessons.
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, hasTouch: true, colorScheme: 'light' });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  const r = []; const ok = (c, m) => { r.push(!!c); console.log((c ? '✓ ' : '✗ ') + m); };
  await p.goto('file://' + __dirname + '/../dist/' + (process.env.TQ_FILE || 'index.html')); await p.waitForTimeout(600);
  await p.evaluate(() => { const s = document.querySelector('.splash'); if (s) s.remove(); });
  const hash = async h => { await p.evaluate(h => { location.hash = '#' + h; }, h); await p.waitForTimeout(250); };
  const checkNext = async () => { await p.click('.lab-check'); await p.waitForTimeout(100); const good = !!(await p.$('.fbx .fb.good')); if (good) { await p.click('.lab-next'); await p.waitForTimeout(100); } else console.log('   why:', await p.textContent('.fbx')); return good; };
  const S = () => p.evaluate(() => window.__TQ.S);
  const fb = () => p.textContent('.win .fb');

  // --- course structure
  const secs = await p.evaluate(() => COURSE.sections.map(s => s.id + ':' + s.modules.map(m => m.id).join(',')));
  ok(secs.some(x => x === 'servers:srv1,vz1,srv2,srv3,srv4,lx1,lx2,lx3,lx4,srv5,srv6,srv7,srv8,ops1,srv9'), 'Server Administration unit has srv1–srv9 with vz1 and lx1–lx4 in order');
  ok(secs.findIndex(x => x.startsWith('servers:')) === secs.findIndex(x => x.startsWith('cloud:')) + 1, 'Server unit comes right after Cloud');
  ok(secs.some(x => x.startsWith('cloud:') && x.includes('cl7,ep1,ep2,ep3,ep4')), 'Endpoint lessons ep1–ep4 follow cl7');
  ok(!secs.some(x => x.startsWith('network:') && /srv1/.test(x)), 'srv1 moved out of the Network unit');
  for (const id of ['srv2', 'srv5', 'srv9', 'ep2', 'ep4']) { await hash('m-' + id); ok(!!(await p.$('[data-step="learn"]')), id + ' opens'); }
  const cov = await p.evaluate(() => Object.fromEntries(V9.PATHS.map(x => [x.id, V9.covPct ? V9.covPct(x) : 0])));
  ok(cov.server === 100, 'Systems & Server Admin pathway is 100% covered'); ok(cov.security === 100, 'Security Starter pathway is 100% covered'); ok(cov.data === 100, 'Data & Coding pathway is 100% covered');
  ok(secs.some(x => x.startsWith('coding:') && x.endsWith('cd7,xl1,xl2')), 'Spreadsheet lessons xl1–xl2 follow cd7');
  ok(secs.some(x => x === 'security:sec1,sec6,sec12,fw1,sec2,sec3,sec15,sec16,sec7,sec13,sec14,sec8,sec17,sec9,sec10,sec18,sec4,sec11,sec5'), 'Security unit order includes sec11–sec18 next to their base lessons');
  for (const id of ['sec11', 'sec12', 'sec13', 'sec14', 'sec15', 'xl1', 'xl2', 'az1', 'az2', 'hw13']) { const m = await p.evaluate(i => { const x = COURSE.sections.flatMap(s => s.modules).find(m => m.id === i); const v = VIDEOS[i]; return x && { q: x.quiz.length, v: v ? (v.scenes || v).length : 0 }; }, id); ok(m && m.q === 5 && m.v >= 3, id + ' has 5 quiz questions and a video'); } ok(cov.endpoint === 100, 'Endpoint & Cloud Admin pathway is 100% covered'); ok(Object.values(cov).every(v => v === 100), 'every pathway is 100% covered'); ok(secs.some(x => x.startsWith('hardware:') && /hw7,hw13/.test(x)), 'Mobile hardware hw13 follows hw7');
  ok(secs.some(x => x.startsWith('cloud:') && /cl9,az1,az2/.test(x)), 'Azure lessons az1–az2 follow cl9');

  // --- Server room lab
  await hash('lab-srv');
  await p.click('[data-u="6"]'); ok(/rails/i.test(await p.textContent('.win .fb.bad')), 'srv: racking without rails is refused');
  await p.click('.rk-rails'); await p.click('[data-u="9"]'); ok(/U10/.test(await p.textContent('.win .fb.bad')), 'srv: a 2U server needs two free units');
  await p.click('[data-u="6"]'); ok(await checkNext(), 'srv mission 1 solved (rack on rails)');
  await p.selectOption('.rk-p1', 'A'); await p.selectOption('.rk-p2', 'A'); await p.click('.lab-check'); ok(/same circuit/.test(await p.textContent('.fbx')), 'srv: both PSUs on one circuit is flagged');
  await p.selectOption('.rk-p2', 'B'); ok(await checkNext(), 'srv mission 2 solved (A/B power)');
  await p.selectOption('.rk-nic1', 'core'); await p.selectOption('.rk-bmcp', 'core'); await p.click('.lab-check'); ok(/production network/.test(await p.textContent('.fbx')), 'srv: iDRAC on production is flagged');
  await p.selectOption('.rk-bmcp', 'mgmt'); ok(await checkNext(), 'srv mission 3 solved (cabling)');
  await p.fill('.bm-ip', '10.10.99.10'); await p.fill('.bm-mask', '255.255.255.0'); await p.fill('.bm-gw', '10.10.99.1'); await p.fill('.bm-pw', 'calvin'); await p.click('.bm-go'); ok(/12 characters/.test(await p.textContent('.win .fb.bad')), 'srv: default/short password refused');
  await p.fill('.bm-pw', 'Rack-Room-Key-2026!'); await p.click('.bm-go'); await p.click('.lab-check'); ok(/conflict/.test(await p.textContent('.fbx')), 'srv: duplicate iDRAC IP is flagged');
  await p.fill('.bm-ip', '10.10.99.20'); await p.click('.bm-go'); ok(await checkNext(), 'srv mission 4 solved (iDRAC network)');
  await p.check('.rd-d[value="s1"]'); await p.check('.rd-d[value="h1"]'); await p.selectOption('.rd-lv', '1'); await p.click('.rd-go'); ok(/mix/.test(await p.textContent('.win .fb.bad')), 'srv: mixing SSD and HDD refused');
  await p.uncheck('.rd-d[value="h1"]'); await p.check('.rd-d[value="s2"]'); await p.click('.rd-go'); ok(await checkNext(), 'srv mission 5 solved (RAID 1 OS)');
  for (const d of ['h1', 'h2', 'h3', 'h4']) await p.check(`.rd-d[value="${d}"]`); await p.selectOption('.rd-lv', '10');
  ok(/4 TB/.test(await p.textContent('.rd-prev')), 'srv: RAID 10 preview shows 4 TB'); await p.click('.rd-go'); await p.click('.lab-check'); ok(/4 TB/.test(await p.textContent('.fbx')), 'srv: RAID 10 is too small for the target');
  await p.click('[data-rdel="1"]'); for (const d of ['h1', 'h2', 'h3', 'h4']) await p.check(`.rd-d[value="${d}"]`); await p.selectOption('.rd-lv', '5'); ok(/6 TB/.test(await p.textContent('.rd-prev')), 'srv: RAID 5 preview shows 6 TB'); await p.click('.rd-go'); ok(await checkNext(), 'srv mission 6 solved (RAID 5 data)');
  for (const r of ['dhcp', 'dns', 'file', 'iis']) await p.check(`.ro-c[value="${r}"]`); await p.click('.ro-go'); await p.click('.lab-check'); ok(/extra role/.test(await p.textContent('.fbx')), 'srv: extra role flagged (least functionality)');
  await p.uncheck('.ro-c[value="iis"]'); await p.click('.ro-go'); ok(await checkNext(), 'srv mission 7 solved (roles)');
  await p.fill('.dh-s', '10.10.20.100'); await p.fill('.dh-e', '10.10.20.199'); await p.fill('.dh-r', '10.10.20.1'); await p.fill('.dh-n', '8.8.8.8'); await p.click('.dh-save'); await p.click('.lab-check'); ok(/006/.test(await p.textContent('.fbx')), 'srv: public DNS in option 006 is flagged');
  await p.fill('.dh-n', '10.10.20.5'); await p.click('.dh-save'); await p.click('.dh-act'); await p.click('.lab-check'); ok(/unauthorized/.test(await p.textContent('.fbx')), 'srv: unauthorized DHCP is flagged');
  await p.click('.dh-auth'); ok(await checkNext(), 'srv mission 8 solved (DHCP scope)');
  await p.selectOption('.dn-t', 'A'); await p.fill('.dn-n', 'fs02'); await p.fill('.dn-v', '10.10.20.5'); await p.click('.dn-add');
  await p.selectOption('.dn-t', 'CNAME'); await p.fill('.dn-n', 'files'); await p.fill('.dn-v', 'fs02.corp.example.com'); await p.click('.dn-add'); await p.click('.dn-look');
  ok(/10\.10\.20\.5/.test(await p.textContent('.dn-out')), 'srv: nslookup files resolves through the alias'); ok(await checkNext(), 'srv mission 9 solved (DNS records)');
  await p.click('.sh-mk'); await p.click('[data-who="bruno"]'); ok(/Read/.test(await p.textContent('.ef-out')), 'srv: default share lets Bruno read');
  await p.click('[data-srm="0"]'); await p.selectOption('.sp-w', 'Authenticated Users'); await p.selectOption('.sp-p', 'Change'); await p.click('.sp-add');
  await p.click('.np-inh'); await p.click('[data-nrm="2"]'); await p.selectOption('.np-w', 'GG-Finance'); await p.selectOption('.np-p', 'Modify'); await p.click('.np-add');
  ok(/No access/.test(await p.textContent('.ef-out')), 'srv: Bruno now has no access'); await p.click('[data-who="ana"]'); ok(/Modify/.test(await p.textContent('.ef-out')), 'srv: Ana gets Change/Modify');
  ok(await checkNext(), 'srv mission 10 solved (share + NTFS)'); ok((await S()).lab.srv === 1, 'srv lab recorded');

  // --- Intune & Autopilot lab
  await hash('lab-mdm');
  await p.selectOption('.ap-f', 'xlsx'); await p.click('.ap-go'); ok(/csv/i.test(await fb()), 'mdm: xlsx import is refused');
  await p.selectOption('.ap-f', 'csv'); await p.click('.ap-go'); await p.click('.lab-check'); ok(/group tag|tag/.test(await p.textContent('.fbx')), 'mdm: missing group tag flagged');
  await p.fill('.ap-t', 'Sales'); await p.click('.ap-go'); ok(await checkNext(), 'mdm mission 1 solved (hash import + tag)');
  await p.selectOption('.pf-m', 'user'); await p.selectOption('.pf-j', 'entra'); await p.fill('.pf-n', 'SALES-%SERIAL%'); await p.selectOption('.pf-g', 'users'); await p.click('.pf-go'); await p.click('.lab-check'); ok(/device groups/.test(await p.textContent('.fbx')), 'mdm: profile on a user group flagged');
  await p.selectOption('.pf-g', 'apdev'); await p.click('.pf-go'); ok(await checkNext(), 'mdm mission 2 solved (deployment profile)');
  await p.check('.es-on'); await p.check('.es-a[value="cp"]'); await p.check('.es-a[value="m365"]'); await p.click('.es-go'); await p.click('.lab-check'); ok(/skip|desktop/.test(await p.textContent('.fbx')), 'mdm: ESP without blocking flagged');
  await p.check('.es-b'); await p.click('.es-go'); ok(await checkNext(), 'mdm mission 3 solved (ESP)');
  await p.check('.cp-bl'); await p.check('.cp-sb'); await p.check('.cp-df'); await p.selectOption('.cp-os', '10.0.26100'); await p.click('.cp-go'); await p.click('.lab-check'); ok(/grace|prazo|plazo/.test(await p.textContent('.fbx')), 'mdm: 30-day grace period flagged');
  await p.fill('.cp-nc', '1'); await p.click('.cp-go'); ok(await checkNext(), 'mdm mission 4 solved (compliance)');
  await p.fill('.wf-s', 'Contoso-Corp'); await p.click('.wf-go'); await p.click('.lab-check'); ok(/Enterprise/.test(await p.textContent('.fbx')), 'mdm: shared Wi-Fi password flagged');
  await p.selectOption('.wf-k', 'ent'); await p.click('.wf-go'); ok(await checkNext(), 'mdm mission 5 solved (Wi-Fi profile)');
  await p.selectOption('.w3-c', 'msi'); await p.selectOption('.w3-i', 'req'); await p.click('.w3-go'); ok(/not detected/.test(await p.textContent('.win-body')), 'mdm: x86 detection rule shows Failed');
  await p.selectOption('.w3-d', 'pf'); await p.click('.w3-go'); ok(/Installed/.test(await p.textContent('.win-body')), 'mdm: correct detection shows Installed'); ok(await checkNext(), 'mdm mission 6 solved (Win32 app)');
  await p.fill('.rg-q', '45'); await p.click('.rg-go'); ok(/0–30/.test(await fb()), 'mdm: quality deferral over 30 refused');
  await p.fill('.rg-q', '7'); await p.fill('.rg-f', '30'); await p.fill('.rg-d', '3'); await p.click('.rg-go'); ok(await checkNext(), 'mdm mission 7 solved (update ring)');
  await p.check('.en-s'); await p.check('.en-e'); await p.check('.en-r'); await p.click('.en-go');
  await p.click('[data-tab="dev"]'); await p.click('[data-dv="wPF3XK2"]'); await p.click('[data-ra="key"]'); ok(/Recovery key/.test(await p.textContent('.dn-out')), 'mdm: recovery key shown'); await p.click('.lab-check'); ok(/Rotate|Gire|Rótala/.test(await p.textContent('.fbx')), 'mdm: unrotated key flagged');
  await p.click('[data-ra="rot"]'); ok(await checkNext(), 'mdm mission 8 solved (BitLocker escrow + rotate)');
  await p.click('[data-ap="adeI"]'); ok(/push certificate/.test(await fb()), 'mdm: ADE before push certificate refused');
  for (const k of ['cert', 'abm', 'adeI', 'adeM']) await p.click(`[data-ap="${k}"]`); await p.click('[data-an="mgp"]'); await p.click('[data-an="wp"]'); ok(await checkNext(), 'mdm mission 9 solved (Apple ADE + Android work profile)');
  await p.click('[data-dv="a0"]'); await p.click('[data-ra="wipe"]'); await p.click('[data-dv="wPF3XK7"]'); await p.click('[data-ra="wipe"]'); await p.click('.lab-check'); ok(/photos/.test(await p.textContent('.fbx')), 'mdm: wiping a personal phone is flagged');
  await p.click('.lab-reset'); await p.waitForTimeout(100); await p.click('[data-dv="a0"]'); await p.click('[data-ra="retire"]'); await p.click('[data-dv="wPF3XK7"]'); await p.click('[data-ra="wipe"]'); ok(await checkNext(), 'mdm mission 10 solved (retire vs wipe)'); ok((await S()).lab.mdm === 1, 'mdm lab recorded');

  // --- PC & server parts builder
  await hash('arcade'); ok(!!(await p.$('[data-go="play-parts"]')), 'parts: arcade tile next to the PC Builder');
  await hash('play-parts');
  const set = async o => { for (const [c, v] of Object.entries(o)) await p.selectOption(`select[data-c="${c}"]`, String(v)); };
  const rulesTxt = () => p.textContent('.pb-rules');
  await set({ cpu: 'i5f', mb: 'b650' }); ok(/won't fit/.test(await rulesTxt()), 'parts: socket mismatch flagged');
  await set({ mb: 'h610', ram: 'd5' }); ok(/takes DDR4/.test(await rulesTxt()), 'parts: DDR5 in a DDR4 board flagged');
  await set({ ram: 'd4', ssd: 'sata', cool: 'box', case: 'mini', psu: 'p400' }); ok(/black screen/.test(await rulesTxt()), 'parts: F-series CPU without a GPU flagged');
  await set({ cpu: 'i3' }); await p.click('.pb-go'); ok(/Ready to order/.test(await p.textContent('.pb-msg')), 'parts: budget school PC passes at R$ 2.500');
  await p.click('[data-g="gaming"]'); await set({ cpu: 'u5', mb: 'b860', ram: 'd5', ssd: 'nv1', gpu: '9070', cool: 'big', case: 'mini', psu: 'p550' });
  const g = await rulesTxt(); ok(/330 mm card/.test(g) && /168 mm cooler/.test(g) && /PSU is too small/.test(g), 'parts: GPU length, cooler height and PSU wattage flagged');
  await set({ cpu: 'i5f', mb: 'b760', gpu: '5060', cool: 'box', case: 'mid', psu: 'p650' }); await p.click('.pb-go'); ok(/Ready to order/.test(await p.textContent('.pb-msg')), 'parts: gaming PC passes');
  await p.click('[data-g="office"]'); await set({ cpu: 'i3', mb: 'b760', ram: 'd5', ssd: 'nv5', cool: 'box', case: 'mid', psu: 'p550' }); ok(/Not quiet yet/.test(await rulesTxt()), 'parts: noisy office build flagged');
  await set({ cool: 'tq', psu: 'p650' }); await p.click('.pb-go'); ok(/Ready to order/.test(await p.textContent('.pb-msg')), 'parts: quiet office PC passes');
  await p.click('[data-g="server"]'); await set({ cpu: 'r7', mb: 'b650', ram: 'ecc', ssd: 'nv5', hdd: 4, cool: 'tq', case: 'mid', psu: 'prd' });
  const sv = await rulesTxt(); ok(/ECC only works/.test(sv) && /only 2 3.5/.test(sv) && /redundant power cage/.test(sv), 'parts: ECC, drive bays and redundant PSU cage flagged');
  await set({ cpu: 'epyc', mb: 'srvmb', case: 'srvc' }); await p.click('.pb-go'); ok(/Ready to order/.test(await p.textContent('.pb-msg')), 'parts: file server passes');
  ok(/4 \/ 4/.test(await p.textContent('.act')), 'parts: all four goals counted');
  ok((await p.evaluate(() => window.__TQ.S.arcade || {})).parts === 1, 'parts: arcade win recorded');

  ok(!errs.length, 'no page errors ' + errs.join(' | '));
  console.log(`${r.filter(Boolean).length}/${r.length} passed`); await b.close(); process.exit(r.every(Boolean) ? 0 : 1);
})();
