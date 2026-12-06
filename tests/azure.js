const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>{window.__TQ_NOSPLASH=1});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));let n=0,f=0;const ok=(c,m)=>{n++;if(!c)f++;console.log((c?'✓ ':'✗ ')+m)};
const LG=process.env.LG||'en';
await p.goto('file://'+process.cwd()+'/dist/index.html');await p.evaluate(l=>localStorage.setItem('techquest-v1',JSON.stringify({lang:l,name:'Rafa',onb:{age:'teen',goal:'job',style:'read'},done:{},xp:120})),LG);await p.reload();await p.waitForTimeout(500);
await p.evaluate(()=>location.hash='lab-azure');await p.waitForTimeout(500);
const check=async()=>{await p.click('.lab-check');await p.waitForTimeout(80);return !!(await p.$('.fbx .fb.good'))};const next=async()=>{await p.click('.lab-next');await p.waitForTimeout(80)};const why=()=>p.textContent('.fbx');const bad=()=>p.textContent('.win .fb.bad');
// M1
await p.fill('.rg-n','rg-sales-prod');await p.selectOption('.rg-r','eastus');await p.fill('.rg-t','dept=Sales\nenv=prod');await p.click('.rg-go');ok(!(await check()),'East US refused');ok(/Brazil South/.test(await why()),'why: Brazil South');
await p.selectOption('.rg-r','brazilsouth');await p.fill('.rg-t','dept=Sales');await p.click('.rg-go');ok(!(await check()),'missing tag refused');
await p.fill('.rg-t','dept=Sales\nenv=prod');await p.click('.rg-go');ok(await check(),'m1 solved');await next();
// M2
await p.fill('.vn-s','10.10.0.0/16');await p.fill('.vn-w','10.10.1.0/24');await p.fill('.vn-d','10.10.2.0/24');await p.click('.vn-go');ok(!(await check()),'office overlap refused');ok(/10\.10\.0\.0\/16/.test(await why()),'why: overlap');
await p.fill('.vn-s','10.20.0.0/16');await p.fill('.vn-w','10.20.1.5/24');await p.fill('.vn-d','10.20.2.0/24');await p.click('.vn-go');ok(!(await check()),'unaligned refused');
await p.fill('.vn-w','10.30.1.0/24');await p.click('.vn-go');ok(!(await check()),'subnet outside space refused');
await p.fill('.vn-w','10.20.0.0/23');await p.fill('.vn-d','10.20.1.0/24');await p.click('.vn-go');ok(!(await check()),'overlapping subnets refused');
await p.fill('.vn-w','10.20.1.0/24');await p.fill('.vn-d','10.20.2.0/24');await p.click('.vn-go');ok(await check(),'m2 solved');await next();
// M3
await p.click('.vm-go');ok(!(await check()),'defaults refused');ok(/bots|robôs/.test(await why()),'why: public IP');
await p.selectOption('.vm-p','none');await p.click('.vm-go');ok(/Public inbound|Portas públicas|puertos públicos/i.test(await bad()),'ports without IP refused');
await p.selectOption('.vm-p','none');await p.selectOption('.vm-o','none');await p.click('.vm-go');ok(!(await check()),'D4s refused');
await p.selectOption('.vm-s','b2s');await p.selectOption('.vm-p','none');await p.selectOption('.vm-o','none');await p.selectOption('.vm-a','set');await p.click('.vm-go');ok(!(await check()),'availability set refused');
await p.selectOption('.vm-a','zone');await p.selectOption('.vm-s','b2s');await p.selectOption('.vm-p','none');await p.selectOption('.vm-o','none');await p.selectOption('.vm-i','ubuntu');await p.selectOption('.vm-b','web');await p.click('.vm-go');ok(await check(),'m3 solved');await next();
// M4
ok(!!(await p.$('.az-r.risk')),'leftover RDP rule highlighted');ok(!(await check()),'RDP rule refused');
await p.fill('.ns-p','100');await p.fill('.ns-n','x');await p.fill('.ns-s','Any');await p.fill('.ns-o','443');await p.click('.ns-go');ok(/priority|prioridade|prioridad/i.test(await bad()),'duplicate priority refused');
await p.click('[data-rdel="temp-rdp-vendor"]');
await p.fill('.ns-p','200');await p.fill('.ns-n','allow-https');await p.fill('.ns-s','Internet');await p.fill('.ns-o','443');await p.click('.ns-go');ok(!(await check()),'443 from Internet refused');
await p.click('[data-rdel="allow-https"]');await p.fill('.ns-p','200');await p.fill('.ns-n','allow-https-office');await p.fill('.ns-s','10.10.0.0/16');await p.fill('.ns-o','443');await p.click('.ns-go');ok(await check(),'m4 solved');await next();
// M5
await p.fill('.st-n','St-Sales');await p.click('.st-go');ok(/lowercase|minúsculas/.test(await bad()),'bad name refused');
await p.fill('.st-n','storage');await p.click('.st-go');ok(/unique|únicos/.test(await bad()),'taken name refused');
await p.fill('.st-n','stsalesinvoices01');await p.fill('.st-c','30');await p.fill('.st-a','180');await p.click('.st-go');ok(!(await check()),'LRS refused');ok(/GRS/.test(await why()),'why: geo');
await p.selectOption('.st-r','gzrs');await p.selectOption('.st-t','hot');await p.click('.st-go');ok(!(await check()),'public access refused');
await p.selectOption('.st-r','gzrs');await p.selectOption('.st-t','hot');await p.selectOption('.st-x','priv');await p.click('.st-go');ok(await check(),'m5 solved');await next();
// M6
await p.fill('.bu-a','500');await p.fill('.bu-p','80');await p.fill('.bu-m','it-team@contoso.example');await p.click('.bu-go');await p.click('.lk-go');ok(!(await check()),'read-only lock refused');ok(/restart|reiniciar/.test(await why()),'why: read-only');
await p.selectOption('.lk-t','delete');await p.click('.lk-go');await p.check('.po-r[value="eastus"]');await p.check('.po-r[value="brazilsouth"]');await p.click('.po-go');ok(!(await check()),'East US in policy refused');
await p.uncheck('.po-r[value="eastus"]');await p.check('.po-r[value="brazilsoutheast"]');await p.click('.po-go');
await p.screenshot({path:'/tmp/azure_gov.png'});ok(await check(),'m6 solved');await next();
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.azure)),'lab marked done');
ok(errs.length===0,'no page errors '+errs.join(';'));console.log(`${n-f}/${n} passed`);await b.close();})();
