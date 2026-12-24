/* Batch 4 (Dec 5, 2026): ITIL/service delivery, infrastructure monitoring, IT investment and asset management, printer fleets,
   project management and Scrum. IT operations lab, 8 lessons, ITIL Foundation-style exam. node tests/batch4.js [en|pt|es] */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>{window.__TQ_NOSPLASH=1});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));let n=0,f=0;const ok=(c,m)=>{n++;if(!c)f++;console.log((c?'✓ ':'✗ ')+m)};
const LG=process.argv[2]||'en';
await p.goto('file://'+process.cwd()+'/dist/'+(process.env.TQ_FILE||'index.html'));await p.evaluate(l=>localStorage.setItem('techquest-v1',JSON.stringify({lang:l,name:'Rafa',onb:{age:'adult',goal:'job',style:'read'},done:{},xp:120})),LG);await p.reload();await p.waitForTimeout(500);
const check=async()=>{await p.click('.lab-check');await p.waitForTimeout(50);return !!(await p.$('.fbx .fb.good'))};const next=async()=>{await p.click('.lab-next');await p.waitForTimeout(50)};const fbx=async()=>{await p.click('.lab-check');await p.waitForTimeout(50);return p.textContent('.fbx')};
const shot=async(name)=>{if(process.env.SHOT)await p.screenshot({path:`/tmp/${name}.png`,fullPage:!!process.env.FULL});};
const fill=async spec=>{for(const k in spec){const v=spec[k];
  if(Array.isArray(v)){for(const box of await p.$$(`[data-mf="${k}"]`)){const val=await box.getAttribute('value');const want=v.includes(val);if((await box.isChecked())!==want)await box.click();}}
  else if(v&&v.order){for(let i=0;i<v.order.length;i++)await p.selectOption(`[data-of="${k}"][data-i="${i}"]`,v.order[i]);}
  else if(v&&v.text!=null){await p.fill(`[data-tf="${k}"]`,v.text);}
  else await p.selectOption(`[data-sf="${k}"]`,v);}
  await p.click('.fl-save');await p.waitForTimeout(40);};
const need=async k=>{await p.click(`[data-need="${k}"]`);await p.waitForTimeout(40)};
const wide=async()=>p.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+1);
// ---------- IT OPERATIONS LAB
await p.evaluate(()=>location.hash='lab-itsm');await p.waitForTimeout(400);
ok(!!(await p.$('.lab-rep')),'itsm lab shows a report link');
await fill({a:'inc',b:'chg',c:'prb',d:'chg'});ok(/catalog|catálogo/i.test(await fbx()),'m1: access request as change explained');
await fill({b:'req',c:'inc'});ok(/find out why|descubra|averigua/i.test(await fbx()),'m1: recurring cause = problem explained');
await fill({c:'prb'});ok(await check(),'m1 solved');await next();
await fill({pos:'p2',hr:'p3',mon:'p4'});ok(!(await check()),'m2: store outage as P2 refused');
await fill({pos:'p1',hr:'p1'});ok(!(await check()),'m2: payroll with workaround as P1 refused');
await fill({hr:'p3'});ok(await check(),'m2 solved');await next();
await fill({ord:{order:['restore','declare','bridge','comms','problem']},upd:'30'});ok(!(await check()),'m3: fixing before organizing refused');
await fill({ord:{order:['declare','bridge','comms','restore','problem']},upd:'end'});ok(!(await check()),'m3: silence until fixed refused');
await fill({upd:'30'});ok(await check(),'m3 solved');await next();
await fill({pw:'std',cve:'nor',dec:'back'});ok(!(await check()),'m4: waiting for CAB on an exploited flaw refused');
await fill({cve:'eme',dec:'ok'});ok(/22:30|22h30/.test(await fbx()),'m4: approving without backout plan refused');
await fill({dec:'back'});ok(await check(),'m4 solved');await next();
await fill({cpu:'dur',disk:'two',cor:'cor',bk:'mute'});ok(!(await check()),'m5: alert log must be opened first');
await need('log');ok(/hv02 heartbeat/.test(await p.innerText('.fl-need')),'m5: alert summary shows the root event');
await fill({cpu:'keep'});ok(!(await check()),'m5: keeping noisy CPU pages refused');
await fill({cpu:'dur'});ok(await check(),'m5 solved');await next();
await need('snmp');await fill({ton:'order',q:'admin',sec:['pwd','telnet','fw','vlan']});ok(/PrintNightmare/.test(await fbx()),'m6: admin rights for drivers refused (PrintNightmare)');
await fill({q:'spool',sec:['pwd','telnet']});ok(!(await check()),'m6: incomplete printer hardening refused');
await fill({sec:['pwd','telnet','fw','vlan']});ok(await check(),'m6 solved');ok(await wide(),'itsm lab fits 390 px');await next();
await fill({ord:{order:['collect','wipe','reg','reimg','assign']},lic:['acct','lic','mail']});ok(!(await check()),'m7: wiping before recording refused');
await fill({ord:{order:['collect','reg','wipe','reimg','assign']},lic:['acct','lic','mail','keep']});ok(!(await check()),'m7: keeping leaver account refused');
await fill({lic:['acct','lic','mail']});ok(await check(),'m7 solved');await next();
await fill({pick:['a','b','c','d'],ctl:'ctl'});ok(!(await check()),'m8: over-budget vanity project refused');
await fill({pick:['a','b','d'],ctl:'done'});ok(!(await check()),'m8: stopping after select refused');
await fill({ctl:'ctl'});ok(await check(),'m8 solved');await next();
await fill({goal:'mon',items:['1','2','3','4'],who:'dev'});ok(!(await check()),'m9: overcommitted Sprint refused');
await fill({items:['1','2','3'],who:'sm'});ok(!(await check()),'m9: Scrum Master assigning work refused');
await fill({who:'dev'});await shot('it9');ok(await check(),'m9 solved');await next();
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.itsm)),'itsm lab done');
// ---------- LESSONS
const ids=[['itsm1','helpdesk'],['itsm2','helpdesk'],['itam1','helpdesk'],['ops1','servers'],['prn1','hardware'],['itim1','career'],['pm1','career'],['pm2','career']];
const info=await p.evaluate(ids=>ids.map(([id])=>{let r=[id,null];COURSE.sections.forEach(s=>s.modules.forEach(m=>{if(m.id===id)r=[id,s.id,m.quiz.length,!!VIDEOS[id],m.lesson.length]}));return r}),ids);
info.forEach(([id,sec,q,v,l],i)=>ok(sec===ids[i][1]&&q===5&&v&&l>=3,`${id} in ${ids[i][1]}, 5 questions, video, ${l} cards`));
ok(await p.evaluate(()=>COURSE.sections.find(s=>s.id==='career').modules.map(m=>m.id).join().includes('job3,itim1,pm1,pm2')),'career order: job3 → itim1 → pm1 → pm2');
for(const [id] of ids){await p.evaluate(id=>location.hash='m-'+id,id);await p.waitForTimeout(250);const t=await p.innerText('body');ok(t.length>300&&!/undefined|\[object/.test(t),`${id} renders (${LG})`);ok(await wide(),`${id} fits 390 px`);}
// ---------- ITIL EXAM
await p.evaluate(()=>location.hash='coverage');await p.waitForTimeout(400);
const ex=await p.evaluate(()=>[...document.querySelectorAll('.ex-core b')].map(x=>x.textContent));
ok(ex.some(x=>/ITIL-F/.test(x)),'ITIL Foundation-style practice exam listed');
const pool=await p.evaluate(()=>{const A=window.__TQ.api;return Object.values(V9.examPools(A,'itil')).map(l=>l.length)});
ok(pool.reduce((a,b)=>a+b,0)>=60&&pool.every(x=>x>=6),`ITIL pool ${pool.join('/')} (every area ≥ 6)`);
await p.$eval(`.ex-go[data-core="itil"][data-n="20"]`,b=>{const s=document.querySelector(".ex-pick"),c=b.closest(".ex-core");if(s&&c){const i=[...document.querySelectorAll(".ex-panel .ex-core")].indexOf(c);s.value=i;s.dispatchEvent(new Event("change"))}b.click()});await p.waitForTimeout(200);ok(/ITIL/.test(await p.textContent('.ex-top')),'itil exam starts');
for(let i=0;i<20;i++){await p.click('.opts button');if(await p.$('.ex-next'))await p.click('.ex-next');}
await p.click('.ex-sub2');await p.waitForTimeout(100);const yes=await p.$('.ex-yes');if(yes)await yes.click();await p.waitForTimeout(150);
const sc=await p.textContent('.ex-score');ok(/65/.test(sc)&&/26/.test(sc),'itil: pass 65% (26 of 40) shown');const num=+((sc.match(/\d+/)||[0])[0]);ok(num>=0&&num<=100,`itil: score on 0–100 scale (${num})`);
console.log(`\n${n-f}/${n} passed`+(errs.length?'\nERRORS:\n'+errs.join('\n'):''));await b.close();process.exit(f||errs.length?1:0);})();
