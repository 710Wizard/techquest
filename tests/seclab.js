/* Hashing & encryption lab, log-triage lab and the printable skills record. node tests/seclab.js [en|pt|es] */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},acceptDownloads:true});await c.addInitScript(()=>{window.__TQ_NOSPLASH=1});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));let n=0,f=0;const ok=(c,m)=>{n++;if(!c)f++;console.log((c?'✓ ':'✗ ')+m)};
const LG=process.argv[2]||'en';
await p.goto('file://'+process.cwd()+'/dist/'+(process.env.TQ_FILE||'index.html'));await p.evaluate(l=>localStorage.setItem('techquest-v1',JSON.stringify({lang:l,name:'Rafa Lima',onb:{age:'adult',goal:'job',style:'read'},done:{},xp:120})),LG);await p.reload();await p.waitForTimeout(500);
const check=async()=>{await p.click('.lab-check');await p.waitForTimeout(60);return !!(await p.$('.fbx .fb.good'))};const next=async()=>{await p.click('.lab-next');await p.waitForTimeout(60)};const fbx=async()=>{await p.click('.lab-check');await p.waitForTimeout(60);return p.textContent('.fbx')};
const shot=async(name)=>{if(process.env.SHOT)await p.screenshot({path:`/tmp/${name}.png`});};
// ---------- SHA-256 test vectors (FIPS 180-4 / NIST)
const v=await p.evaluate(()=>[V9.sha256(''),V9.sha256('abc'),V9.sha256('abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq'),V9.sha256('a'.repeat(1000)).length,V9.sha256('é')]);
ok(v[0]==='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855','SHA-256("")');
ok(v[1]==='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad','SHA-256("abc")');
ok(v[2]==='248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1','SHA-256 two-block vector');
ok(v[3]===64,'long input hashes to 64 hex chars');ok(v[4]==='4a99557e4033c3539de2eb65472017cad5f9557f7a0625a09f1c3f6e2ba69c4c','SHA-256 of UTF-8 text (é)');
// ---------- CRYPTO LAB
await p.evaluate(()=>location.hash='lab-crypto');await p.waitForTimeout(400);
await p.click('.cr-go');await p.selectOption('.cr-ava','one');await p.click('.cr-ago');ok(/both|duas|dos/i.test(await fbx()),'needs both messages hashed');
await p.fill('.cr-in','Pay R$ 900 to Ana Souza');await p.click('.cr-go');ok(/\d+\/64/.test(await p.textContent('.win')),'comparison shows changed characters');
ok(!(await check()),'"only one character changes" refused');await p.selectOption('.cr-ava','all');await p.click('.cr-ago');await shot('cr1');ok(await check(),'crypto m1 solved');await next();
await p.click('[data-fh="mirror"]');await p.selectOption('.cr-pick','mirror');await p.click('.cr-pgo');ok(/all three|três|tres/i.test(await fbx()),'must hash all three first');
await p.click('[data-fh="vendor"]');await p.click('[data-fh="mail"]');ok(await p.$$eval('.cr-fh.ok',x=>x.length)===1,'exactly one copy matches the vendor hash');
ok(!(await check()),'tampered mirror refused');await p.selectOption('.cr-pick','vendor');await p.click('.cr-pgo');await shot('cr2');ok(await check(),'crypto m2 solved');await next();
for(const u of ['ana','carla'])await p.click(`[data-fl="${u}"]`);await p.selectOption('.cr-fix','salt');await p.click('.cr-xgo');ok(/1/.test(await fbx()),'missing davi (same hash as ana) refused');
await p.click('[data-fl="davi"]');await p.selectOption('.cr-fix','enc');await p.click('.cr-xgo');ok(/key|chave|clave/i.test(await fbx()),'encrypting passwords refused');
await p.selectOption('.cr-fix','b64');await p.click('.cr-xgo');ok(/Base64/i.test(await fbx()),'Base64 refused');
await p.selectOption('.cr-fix','salt');await p.click('.cr-xgo');ok(await check(),'crypto m3 solved');await next();
await p.fill('.cr-k','admin123');await p.click('.cr-dec');ok(await p.isVisible('.fb.bad.mono'),'wrong key gives unreadable output');
await p.fill('.cr-k','Laranja-42-Ponte');await p.click('.cr-dec');ok(/TQ-GUEST-7731/.test(await p.textContent('.cr-plain')),'right key decrypts the message');
await p.fill('.cr-code','tq-guest-7731');await p.click('.cr-cgo');await shot('cr4');ok(await check(),'crypto m4 solved');await next();
const kind={k1:'hash',k2:'hash',k3:'sym',k4:'asym',k5:'asym',k6:'enc'};for(const k in kind)await p.selectOption(`[data-kind="${k}"]`,k==='k6'?'sym':kind[k]);await p.click('.cr-ygo');ok(!(await check()),'Base64 as encryption refused');
await p.selectOption('[data-kind="k6"]','enc');await p.click('.cr-ygo');ok(await check(),'crypto m5 solved');await next();
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.crypto)),'crypto lab done');
// ---------- LOG LAB
await p.evaluate(()=>location.hash='lab-logs');await p.waitForTimeout(400);
const tot=await p.evaluate(()=>V9._logs.LOG.length);ok(tot>=50,`log has ${tot} lines`);
await p.fill('.lt-q','4625');await p.waitForTimeout(80);ok(/Showing 33|Mostrando 33/.test(await p.textContent('.lt-n')),'search 4625 shows 33 lines');
ok(await p.evaluate(()=>document.activeElement&&document.activeElement.classList.contains('lt-q')),'search box keeps focus while typing');
await p.fill('.lt-ip','10.10.4.31');await p.click('.lt-igo');ok(/IP/.test(await fbx()),'internal IP refused');
await p.fill('.lt-ip','203.0.113.77');await p.click('.lt-igo');ok(!(await check()),'needs the success line');
await p.fill('.lt-q','203.0.113.77');await p.waitForTimeout(60);await p.selectOption('.lt-src','win');await p.click('[data-ln="w-succ"]');await shot('lg1');ok(await check(),'logs m1 solved');await next();
await p.fill('.lt-q','');await p.selectOption('.lt-src','signin');await p.click('[data-ln="s-lis"]');await p.click('[data-ln="s-fra"]');ok(/Lisbon|Lisboa/.test(await fbx()),'approved Lisbon travel must not be flagged');
await p.click('[data-ln="s-lis"]');ok(await check(),'logs m2 solved');await next();
await p.selectOption('.lt-src','');await p.fill('.lt-q','svc-backup2');await p.waitForTimeout(60);await p.click('[data-ln="w-4720"]');ok(!(await check()),'needs both persistence lines');
await p.click('[data-ln="w-4728"]');ok(await check(),'logs m3 solved');await next();
const al={a1:'inc',a2:'info',a3:'inc',a4:'ops',a5:'ops',a6:'info'};for(const k in al)await p.selectOption(`[data-al="${k}"]`,k==='a2'?'inc':al[k]);await p.click('.lt-ago');ok(!(await check()),'blocked scan as incident refused');
await p.selectOption('[data-al="a2"]','info');await p.click('.lt-ago');ok(await check(),'logs m4 solved');await next();
await p.selectOption('.lt-sev','high');for(const a of ['ana.souza','joao.lima','svc-backup2'])await p.check(`[data-acc="${a}"]`);await p.selectOption('.lt-act','wipe');await p.check('.lt-keep');await p.click('.lt-ngo');ok(/evidence|evidências|evidencia/i.test(await fbx()),'deleting logs refused');
await p.selectOption('.lt-act','contain');await p.uncheck('.lt-keep');await p.click('.lt-ngo');ok(/export/i.test(await fbx()),'must preserve evidence');
await p.check('.lt-keep');await p.check('[data-acc="pedro.alves"]');await p.click('.lt-ngo');ok(!(await check()),'locked-out pedro is not an affected account');
await p.uncheck('[data-acc="pedro.alves"]');await p.click('.lt-ngo');await shot('lg5');ok(await check(),'logs m5 solved');await next();
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.logs)),'logs lab done');
// ---------- pathways list the new labs
ok(await p.evaluate(()=>{const s=V9.PATHS.find(x=>x.id==='security');return JSON.stringify(s.items).includes('lab-crypto')&&JSON.stringify(s.items).includes('lab-logs')}),'security pathway links both labs');
// ---------- SKILLS RECORD
await p.evaluate(()=>{const S=window.__TQ.S;S.done=S.done||{};['hw1','net1','sec11'].forEach(id=>S.done[id]={passed:true,best:100});S.final={best:84,passed:true};window.__TQ.api.save();});
await p.evaluate(()=>location.hash='trophies');await p.waitForTimeout(300);ok(!!(await p.$('.skr-open')),'trophies page links to the skills record');
await p.click('.skr-open');await p.waitForTimeout(300);ok(await p.evaluate(()=>location.hash==='#skills'),'opens #skills');
const txt=await p.innerText('.skr-page');ok(/Rafa Lima/.test(txt),'name shown by default');ok(/84%/.test(txt),'final exam score shown');
const LT=await p.evaluate(()=>Object.keys(V9.LABS).length);ok(new RegExp('2 / '+LT).test(txt.replace(/\s+/g,' ')),'labs count 2 / '+LT);ok(/Hashing|Hash e|Hash y/.test(txt)&&/SOC/.test(txt),'completed labs listed');
const MT=await p.evaluate(()=>window.__TQ.api.MODS.length);ok(new RegExp('3 / '+MT).test(txt.replace(/\s+/g,' ')),'lessons 3 / '+MT);ok((await p.$$('.skr-bar')).length===7,'7 pathway bars');
await p.uncheck('.skr-nm');await p.waitForTimeout(150);ok(!/Rafa Lima/.test(await p.innerText('.skr-page')),'name can be hidden');
await p.fill('.skr-p[data-i="0"]','Found a password-guessing attack in a day of logs');await p.press('.skr-p[data-i="0"]','Tab');await p.waitForTimeout(150);
ok(/password-guessing attack/.test(await p.innerText('.skr-page')),'portfolio line on the record');
ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('techquest-v1')).portfolio[0].includes('password-guessing')),'portfolio saved on device');
ok(/CompTIA/.test(await p.innerText('.skr-f')),'honest footer: not a vendor certification');
const [dl]=await Promise.all([p.waitForEvent('download',{timeout:5000}).catch(()=>null),p.click('.skr-dl')]);
ok(dl&&/techquest-skills-record-\d{4}-\d\d-\d\d\.html/.test(dl.suggestedFilename()),'downloads a standalone .html copy');
if(dl){const fs=require('fs');const pth=await dl.path();const h=fs.readFileSync(pth,'utf8');ok(/<!DOCTYPE html>/.test(h)&&/password-guessing/.test(h)&&!/<script/i.test(h),'downloaded copy is self-contained, no scripts');}
await p.setViewportSize({width:360,height:800});await p.waitForTimeout(150);ok(await p.evaluate(()=>document.documentElement.scrollWidth<=361),'no sideways scroll at 360 px');await shot('skr');
await p.evaluate(()=>location.hash='paths');await p.waitForTimeout(250);ok(!!(await p.$('.skr-open')),'pathways page links to the skills record');
console.log(`\n${n-f}/${n} passed`+(errs.length?'\nERRORS:\n'+errs.join('\n'):''));await b.close();process.exit(f||errs.length?1:0);})();
