/* Batch 1 (Dec 5, 2026): report/suggest dialog, Entra lab, Apple lab, lessons en1-en3, ep5, ap1, MD-102 and SC-300 practice exams.
   node tests/batch1.js [en|pt|es] */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>{window.__TQ_NOSPLASH=1});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));let n=0,f=0;const ok=(c,m)=>{n++;if(!c)f++;console.log((c?'✓ ':'✗ ')+m)};
const LG=process.argv[2]||'en';
await p.goto('file://'+process.cwd()+'/dist/'+(process.env.TQ_FILE||'index.html'));await p.evaluate(l=>localStorage.setItem('techquest-v1',JSON.stringify({lang:l,name:'Rafa',onb:{age:'adult',goal:'job',style:'read'},done:{},xp:120})),LG);await p.reload();await p.waitForTimeout(500);
const check=async()=>{await p.click('.lab-check');await p.waitForTimeout(50);return !!(await p.$('.fbx .fb.good'))};const next=async()=>{await p.click('.lab-next');await p.waitForTimeout(50)};const fbx=async()=>{await p.click('.lab-check');await p.waitForTimeout(50);return p.textContent('.fbx')};
const shot=async(name)=>{if(process.env.SHOT)await p.screenshot({path:`/tmp/${name}.png`,fullPage:!!process.env.FULL});};
// fill a formLab mission: spec = {k: value | [values] (multi) | {order:[...]} | {text:'..'}}
const fill=async spec=>{for(const k in spec){const v=spec[k];
  if(Array.isArray(v)){for(const box of await p.$$(`[data-mf="${k}"]`)){const val=await box.getAttribute('value');const want=v.includes(val);if((await box.isChecked())!==want)await box.click();}}
  else if(v&&v.order){for(let i=0;i<v.order.length;i++)await p.selectOption(`[data-of="${k}"][data-i="${i}"]`,v.order[i]);}
  else if(v&&v.text!=null){await p.fill(`[data-tf="${k}"]`,v.text);}
  else await p.selectOption(`[data-sf="${k}"]`,v);}
  await p.click('.fl-save');await p.waitForTimeout(40);};
const need=async k=>{await p.click(`[data-need="${k}"]`);await p.waitForTimeout(40)};
// ---------- REPORT DIALOG
await p.evaluate(()=>location.hash='lab-entra');await p.waitForTimeout(400);
ok(!!(await p.$('.lab-rep')),'lab shows a report link');await p.click('.lab-rep');await p.waitForTimeout(100);
ok(await p.isVisible('.rp-ov'),'report dialog opens from a lab');ok(/lab-entra/.test(await p.textContent('.rp-a')),'dialog includes the page automatically');
ok(!/@/.test(await p.textContent('.rp-box')),'no email address shown or collected');
await p.click('[data-rk="idea"]');ok(await p.getAttribute('[data-rk="idea"]','aria-pressed')==='true','can switch to Suggest an idea');
await p.fill('.rp-t','The PIM mission could show the approval step');await p.click('.rp-copy');await p.waitForTimeout(100);
await p.keyboard.press('Escape');await p.waitForTimeout(80);ok(!(await p.$('.rp-ov')),'Escape closes the dialog');
// ---------- ENTRA LAB
await fill({rule:'title',lic:'group'});ok(/Account Executive/.test(await fbx()),'entra m1: jobTitle rule explained');
await fill({rule:'dept',lic:'each'});ok(!(await check()),'entra m1: per-user licensing refused');
await fill({lic:'group'});await shot('en1');ok(await check(),'entra m1 solved');await next();
await fill({how:'mail',use:'once',life:'8h',deliver:'manager'});ok(/personal|pessoais|personales/i.test(await fbx()),'entra m2: emailing a password refused');
await fill({how:'tap',life:'30d'});ok(!(await check()),'entra m2: 30-day pass refused');
await fill({life:'8h'});ok(await check(),'entra m2 solved');await next();
await fill({role:'global',scope:'au',type:'eligible'});ok(/Global/.test(await fbx()),'entra m3: Global Admin refused');
await fill({role:'helpdesk',scope:'au',type:'active'});ok(!(await check()),'entra m3: permanent assignment refused');
await fill({type:'eligible'});ok(await check(),'entra m3 solved');await next();
await fill({users:'allx',grant:'mfa',state:'on'});ok(/report|relatório|informe/i.test(await fbx()),'entra m4: must view report-only impact first');
await need('report');ok(/svc-scanner/.test(await p.textContent('.fl-out')),'report-only impact shows the service account');
await fill({users:'all'});ok(/admins/i.test(await fbx()),'entra m4: no break-glass exclusion refused');
await fill({users:'allx'});await shot('en4');ok(await check(),'entra m4 solved');await next();
await need('detail');await fill({verdict:'dismiss',acts:['revoke','reset','mfa'],pol:'risk'});ok(!(await check()),'entra m5: dismissing risk refused');
await fill({verdict:'comp',acts:['reset']});ok(/token/i.test(await fbx()),'entra m5: password reset alone refused');
await fill({acts:['revoke','reset','mfa','delete']});ok(/evidence|evidências|evidencia/i.test(await fbx()),'entra m5: deleting the account refused');
await fill({acts:['revoke','reset','mfa']});ok(await check(),'entra m5 solved');await next();
await fill({guest:'share',app:'ent'});ok(!(await check()),'entra m6: shared login refused');
await fill({guest:'pkg',app:'reg'});ok(/registrations|registros/i.test(await fbx()),'entra m6: app registration for vendor app refused');
await fill({app:'ent'});ok(await check(),'entra m6 solved');await next();
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.entra)),'entra lab done');
// ---------- APPLE LAB
await p.evaluate(()=>location.hash='lab-apple');await p.waitForTimeout(400);
await fill({steps:{order:['key','apns','add','token','default']},acct:'managed'});ok(!(await check()),'apple m1: wrong order refused');
await fill({steps:{order:['apns','key','add','token','default']},acct:'personal'});ok(/year|ano|año/i.test(await fbx()),'apple m1: personal Apple Account refused');
await fill({acct:'managed'});ok(await check(),'apple m1 solved');await next();
await fill({ipad:'auto',mac:'auto',byod:'user'});ok(/personal card|cartão pessoal|tarjeta personal/i.test(await fbx()),'apple m2: retail Mac will not appear');
await fill({mac:'cfg',byod:'cfg'});ok(!(await check()),'apple m2: adding a personal iPhone refused');
await fill({byod:'user'});ok(await check(),'apple m2 solved');await next();
await fill({sup:'yes',lock:'yes',sso:'psso',panes:['siri','screen','appearance','location']});ok(/Location|Localiza/i.test(await fbx()),'apple m3: skipping Location Services refused');
await fill({panes:['siri','screen','appearance']});await shot('ap3');ok(await check(),'apple m3 solved');await next();
await fill({buy:'ab',ipad:'user',byod:'user'});ok(!(await check()),'apple m4: user licenses on shared iPads refused');
await fill({ipad:'device'});ok(await check(),'apple m4 solved');await next();
await fill({lost:{order:['erase','lostmode','locate']},act:'bypass',rts:'rts'});ok(!(await check()),'apple m5: erasing first refused');
await fill({lost:{order:['lostmode','locate','erase']},act:'ask'});ok(/password|senha|contraseña/i.test(await fbx()),'apple m5: asking for a password refused');
await fill({act:'bypass'});ok(await check(),'apple m5 solved');await next();
await fill({how:'email',after:'comp'});ok(!(await check()),'apple m6: email-only update refused');
await fill({how:'ddm'});ok(await check(),'apple m6 solved');await next();
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.apple)),'apple lab done');
// ---------- LESSONS
const ids=['en1','en2','en3','ep5','ap1'];
const info=await p.evaluate(ids=>ids.map(id=>{let r=[id,null];COURSE.sections.forEach(s=>s.modules.forEach(m=>{if(m.id===id)r=[id,s.id,m.quiz.length,!!VIDEOS[id],m.lesson.length]}));return r}),ids);
for(const [id,sec,q,v,l] of info)ok(sec==='cloud'&&q===5&&v&&l>=5,`${id} in Cloud section, 5 questions, video, ${l} cards`);
ok(await p.evaluate(()=>COURSE.sections.find(s=>s.id==='cloud').modules.map(m=>m.id).join().includes('ep4,en1,en2,en3,ep5,ap1')),'order ep4 → en1 → en2 → en3 → ep5 → ap1');
for(const id of ids){await p.evaluate(id=>location.hash='m-'+id,id);await p.waitForTimeout(250);const t=await p.innerText('body');ok(t.length>300&&!/undefined|\[object/.test(t),`${id} renders (${LG})`);}
ok(await p.evaluate(()=>!JSON.stringify(COURSE).includes('Apple Business Manager"')),'no stale Apple Business Manager-only naming');
// lesson report link
await p.evaluate(()=>location.hash='m-en2');await p.waitForTimeout(300);const cr=await p.$('.cf-rep');ok(!!cr,'lesson shows Report a problem');if(cr){await cr.click();await p.waitForTimeout(100);ok(/m-en2/.test(await p.textContent('.rp-a')),'lesson report includes the lesson id');await p.click('.rp-x');}
// ---------- PRACTICE EXAMS
await p.evaluate(()=>location.hash='coverage');await p.waitForTimeout(400);
const ex=await p.evaluate(()=>[...document.querySelectorAll('.ex-core b')].map(x=>x.textContent));
ok(ex.some(x=>/MD-102/.test(x))&&ex.some(x=>/SC-300/.test(x)),'MD-102 and SC-300 practice exams listed');
const pool=await p.evaluate(()=>{const A=window.__TQ.api;return [V9.examPools?Object.values(V9.examPools(A,'md')).reduce((s,l)=>s+l.length,0):0,Object.values(V9.examPools(A,'sc3')).reduce((s,l)=>s+l.length,0)]});
ok(pool[0]>=40&&pool[1]>=40,`question pools: MD-102 ${pool[0]}, SC-300 ${pool[1]}`);
await p.$eval('.ex-go[data-core="sc3"][data-n="20"]',b=>{const s=document.querySelector(".ex-pick"),c=b.closest(".ex-core");if(s&&c){const i=[...document.querySelectorAll(".ex-panel .ex-core")].indexOf(c);s.value=i;s.dispatchEvent(new Event("change"))}b.click()});await p.waitForTimeout(200);ok(/SC-300|Identity/.test(await p.textContent('.ex-top')),'SC-300 exam starts');
for(let i=0;i<20;i++){await p.click('.opts button');if(await p.$('.ex-next'))await p.click('.ex-next');}
await p.click('.ex-sub2');await p.waitForTimeout(100);const yes=await p.$('.ex-yes');if(yes)await yes.click();await p.waitForTimeout(150);
const sc=await p.textContent('.ex-score');ok(/700/.test(sc),'Microsoft pass mark 700 shown');const num=+((sc.match(/\d+/)||[0])[0]);ok(num>=1&&num<=1000,`score on 1–1000 scale (${num})`);
console.log(`\n${n-f}/${n} passed`+(errs.length?'\nERRORS:\n'+errs.join('\n'):''));await b.close();process.exit(f||errs.length?1:0);})();
