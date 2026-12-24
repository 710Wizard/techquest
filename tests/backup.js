const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},acceptDownloads:true});await c.addInitScript(()=>{window.__TQ_NOSPLASH=1});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));let n=0,f=0;const ok=(c,m)=>{n++;if(!c)f++;console.log((c?'✓ ':'✗ ')+m)};
await p.goto('file://'+process.cwd()+'/dist/index.html');await p.evaluate(()=>{window.__tqWipe=1;localStorage.setItem('techquest-v1',JSON.stringify({lang:'en',name:'Rafa Lima',onb:{age:'teen',goal:'job',style:'read'},done:{hw1:{best:5}},xp:340}))});await p.reload();await p.waitForTimeout(500);
// private feedback
await p.evaluate(()=>location.hash='m-sec11');await p.waitForTimeout(400);await p.click('[data-step="learn"]');await p.waitForTimeout(200);
ok(!!(await p.$('.cf-open')),'"This was confusing" link on lessons');await p.click('.cf-open');ok(await p.$eval('.cf-k .on',e=>e.dataset.k)==='exp','defaults to the explanation on Learn');
await p.click('[data-k="lang"]');await p.fill('.cf-n','The CRL vs OCSP part went too fast.');await p.click('.cf-s');ok(/only|device/i.test(await p.textContent('.cf')),'confirms it stays on this device');
const cf=await p.evaluate(()=>window.__TQ.S.confused.sec11[0]);ok(cf.kind==='lang'&&/OCSP/.test(cf.note)&&cf.step==='learn','note saved with kind, step and text');
let net=0;p.on('request',r=>{if(!/^(file|data|blob):/.test(r.url())&&!/fonts\.(googleapis|gstatic)\.com/.test(r.url()))net++;});
// settings: backup + notes
await p.evaluate(()=>location.hash='prefs');await p.waitForTimeout(500);ok(!!(await p.$('.bk-panel')),'backup panel in settings');ok(/1/.test(await p.textContent('.bk-panel')),'shows 1 saved note');
const [d1]=await Promise.all([p.waitForEvent('download'),p.click('.fb-dl')]);const txt=fs.readFileSync(await d1.path(),'utf8');ok(/sec11/.test(txt)&&/OCSP/.test(txt)&&/Cryptography/.test(txt),'notes export as .txt with lesson title');
const [d2]=await Promise.all([p.waitForEvent('download'),p.click('.bk-dl')]);ok(/^techquest-progress-\d{4}-\d\d-\d\d\.json$/.test(d2.suggestedFilename()),'backup filename '+d2.suggestedFilename());const bpath=await d2.path();const bj=JSON.parse(fs.readFileSync(bpath,'utf8'));ok(bj.app==='TechQuest'&&bj.state.xp===340&&bj.state.name==='Rafa Lima','backup holds the full state');
// wipe, then restore
await p.evaluate(()=>{window.__tqWipe=1;localStorage.setItem('techquest-v1',JSON.stringify({lang:'en',name:'Someone',done:{},xp:0,onb:{age:'teen',goal:'job',style:'read'}}))});await p.reload();await p.waitForTimeout(500);await p.evaluate(()=>location.hash='prefs');await p.waitForTimeout(300);
fs.writeFileSync('/tmp/bad.json','{"hello":1}');await p.setInputFiles('.bk-in','/tmp/bad.json');await p.waitForTimeout(200);ok(/isn't a TechQuest/.test(await p.textContent('.bk-msg')),'rejects a non-TechQuest file');
await p.setInputFiles('.bk-in',bpath);await p.waitForTimeout(200);ok(/Rafa Lima/.test(await p.textContent('.bk-msg'))&&/1 lessons/.test(await p.textContent('.bk-msg')),'previews the backup before restoring');
await Promise.all([p.waitForNavigation(),p.click('.bk-yes')]);await p.waitForTimeout(500);ok(await p.evaluate(()=>window.__TQ.S.xp===340&&window.__TQ.S.name==='Rafa Lima'&&!!window.__TQ.S.confused.sec11),'restore brings back progress and notes');
// certificate id and offline check
const cc=await p.evaluate(()=>[V9.certCheckCode('Rafa Lima','TQ-ABCD-2345','2026-11-29'),V9.certCheckCode('  rafa   LIMA ','tq-abcd-2345','2026-11-29'),V9.certCheckCode('Rafa Lima','TQ-ABCD-2345','2026-11-30')]);ok(cc[0]===cc[1]&&cc[0]!==cc[2]&&/^[A-Z2-9]{6}$/.test(cc[0]),'check code: stable, case/space tolerant, date-sensitive');
await p.evaluate(()=>{const S=window.__TQ.S;S.certV1=true;});await p.evaluate(()=>location.hash='certificate');await p.waitForTimeout(400);
ok(!!(await p.$('.cert-id')),'certificate shows ID, date and check code');const id=await p.evaluate(()=>[window.__TQ.S.certId,window.__TQ.S.certDate]);ok(/^TQ-[A-Z2-9]{4}-[A-Z2-9]{4}$/.test(id[0]),'ID format '+id[0]);
const code=await p.evaluate(()=>document.querySelectorAll('.cert-id b')[2].textContent);
await p.click('[data-go="verify"]');await p.waitForTimeout(300);ok(/only on this device/.test(await p.textContent('.lead')),'verify page states the check is local');
await p.fill('.vf-n','Rafa Lima');await p.fill('.vf-i',id[0]);await p.fill('.vf-d',id[1]);await p.fill('.vf-c',code);await p.click('.vf-go');ok(/Match/.test(await p.textContent('.vf-out')),'genuine details match');
await p.fill('.vf-n','Rafael Lima');await p.click('.vf-go');ok(/No match/.test(await p.textContent('.vf-out')),'edited name does not match');
await p.evaluate(()=>location.hash='certificate');await p.waitForTimeout(300);ok(await p.evaluate(i=>window.__TQ.S.certId===i,id[0]),'ID stays the same on revisit');
ok(net===0,'no network requests during feedback/backup/verify ('+net+')');
ok(errs.length===0,'no page errors '+errs.join(';'));console.log(`${n-f}/${n} passed`);await b.close();})();
