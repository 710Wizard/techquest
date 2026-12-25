const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844}});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console '+m.text())});
const R=[];const ok=(x,m)=>R.push((x?'PASS ':'FAIL ')+m);
await p.goto('file://'+require('path').resolve(__dirname,'../dist/index.html'));await p.evaluate(()=>{localStorage.clear();sessionStorage.clear()});await p.reload();await p.waitForTimeout(400);
ok(await p.isVisible('.sp-cover'),'cover shows');await p.screenshot({path:'/tmp/t/cover.png'});
// quick start (24 Dec 2026): one tap on the cover opens the app; the books are on the Library page
await p.click('.sp-cover');await p.waitForTimeout(700);ok(!(await p.$('.splash')),'one tap opens the app');
await p.evaluate(()=>{const t=document.querySelector('.tour');if(t)t.remove();window.__TQ.S.tour=1;window.__TQ.api.save();location.hash='library'});await p.waitForTimeout(700);
if(await p.$('.onb'))await p.click('.onb-skip');
ok(/IT Foundations/.test(await p.textContent('#app'))&&/Architecture/.test(await p.textContent('#app')),'library shows the 7 books');await p.screenshot({path:'/tmp/t/book.png',fullPage:true});
await p.evaluate(()=>location.hash='toolkit');await p.waitForTimeout(300);ok((await p.$$('.tk-item')).length>=14,'runbooks '+(await p.$$('.tk-item')).length);
await p.fill('.tk-q','printer');await p.waitForTimeout(200);const vis=await p.$$eval('.tk-body > [data-q]',n=>n.filter(x=>!x.hidden).length);ok(vis>=1&&vis<5,'search filters '+vis);
for(const t of ['cs','pt','tp','rs','tl']){await p.evaluate(t=>location.hash='tk-'+t,t);await p.waitForTimeout(200);ok((await p.textContent('.tk-body')).length>100,'tab '+t);}
await p.screenshot({path:'/tmp/t/toolkit.png'});
await p.evaluate(()=>location.hash='lab');await p.waitForTimeout(300);// lab hub (21 Dec 2026): grouped sections with search and category chips
ok(!!(await p.$('.lab-cards .arc[data-go="lab-code"]')),'code lab listed');ok((await p.$$('.lab-cards .arc')).length===29,'29 labs');
await p.evaluate(()=>location.hash='lab-code');await p.waitForTimeout(300);await p.click('.cl-c[data-c="gb"]');await p.waitForTimeout(200);
await p.click('.cl-lang [data-l="js"]');await p.waitForTimeout(200);
await p.click('.cl-chk');await p.waitForTimeout(800);ok(/Not yet|Ainda|Todavía/.test(await p.textContent('.fbx')),'starter fails');
await p.fill('.cl-ed','function toGb(b){ return Math.round(b/1024**3*100)/100; }\nconsole.log(toGb(1000000000000));');
await p.click('.cl-run');await p.waitForTimeout(800);ok(/931.32/.test(await p.textContent('.cl-out')),'run output: '+(await p.textContent('.cl-out')));
await p.click('.cl-chk');await p.waitForTimeout(800);ok(/All checks|Todos/.test(await p.textContent('.fbx')),'solution passes');
await p.fill('.cl-ed','while(true){}');await p.click('.cl-run');await p.waitForTimeout(9500);ok(/too long|tempo demais|demasiado/.test(await p.textContent('.cl-out')),'timeout handled');
await p.screenshot({path:'/tmp/t/codelab.png'});
await p.evaluate(()=>location.hash='library');await p.waitForTimeout(300);ok(!!(await p.$('[data-go="toolkit"]')),'library links to the toolkit');
await p.evaluate(()=>location.hash='start');await p.waitForTimeout(500);ok(await p.isVisible('.sp-choose'),'#start reopens the chooser');ok((await p.$$('.sp-tile')).length===3,'3 tiles');await p.click('.sp-go');await p.waitForTimeout(700);ok(!(await p.$('.splash')),'app tile closes');
const w=await p.evaluate(()=>document.documentElement.scrollWidth);ok(w<=392,'no h-scroll '+w);
console.log(R.join('\n'));const bad=errs.filter(x=>!/ERR_TUNNEL|ERR_NAME|fonts/.test(x));console.log('errors',bad);if(R.some(x=>x.startsWith('FAIL'))||bad.length)process.exitCode=1;await b.close();})();
