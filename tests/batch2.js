/* Batch 2 (Dec 5, 2026): Security+ SY0-801 and Cloud+ CV0-004. Security desk lab, cloud operations lab, lessons sec16-sec18 and
   cl10-cl12, practice exams. node tests/batch2.js [en|pt|es] */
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
// ---------- SECURITY DESK LAB
await p.evaluate(()=>location.hash='lab-risk');await p.waitForTimeout(400);
ok(!!(await p.$('.lab-rep')),'risk lab shows a report link');
await fill({ale:'8',treat:'mit'});ok(/SLE/.test(await fbx()),'risk m1: single loss mistaken for ALE explained');
await fill({ale:'24',treat:'acc'});ok(!(await check()),'risk m1: accepting a R$ 24,000 risk refused');
await fill({treat:'mit'});await shot('rk1');ok(await check(),'risk m1 solved');await next();
await fill({rto:'1h',rpo:'1h',bk:'hourly',site:'warm'});ok(!(await check()),'risk m2: RTO/RPO mix-up refused');
await fill({rto:'24h',bk:'nightly'});ok(/24/.test(await fbx()),'risk m2: nightly backup breaks 1-hour RPO');
await fill({bk:'hourly',site:'hot'});ok(!(await check()),'risk m2: rejected hot site refused');
await fill({site:'warm'});ok(await check(),'risk m2 solved');await next();
await fill({cls:'conf',chk:['quest','dpa','rta','sso','trust']});ok(!(await check()),'risk m3: "they are big" refused');
await fill({chk:['quest','dpa','rta']});ok(!(await check()),'risk m3: missing SSO/MFA refused');
await fill({chk:['quest','dpa','rta','sso']});ok(await check(),'risk m3 solved');await next();
await fill({verdict:'bec',act:'call',fix:'dmarc'});ok(!(await check()),'risk m4: headers must be opened first');
await need('hdr');ok(/dmarc=fail/.test(await p.textContent('.fl-out')),'risk m4: headers show DMARC fail');
await fill({act:'reply'});ok(/Reply-To/.test(await fbx()),'risk m4: replying to the attacker refused');
await fill({act:'call'});await shot('rk4');ok(await check(),'risk m4 solved');await next();
await need('log');await need('code');ok(/OR 1=1/.test(await p.innerText('.fl-need')),'risk m5: WAF log shows the injection');
await fill({atk:'sqli',fix:'waf',test:'dast'});ok(!(await check()),'risk m5: WAF-only fix refused');
await fill({fix:'param'});ok(await check(),'risk m5 solved');await next();
await fill({mode:'audit',next:'ask',card:'token'});ok(!(await check()),'risk m6: staying in audit mode refused');
await fill({mode:'block',card:'mask'});ok(!(await check()),'risk m6: masking instead of tokenization refused');
await fill({card:'token'});ok(await check(),'risk m6 solved');ok(await wide(),'risk lab fits 390 px');await next();
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.risk)),'risk lab done');
// ---------- CLOUD OPS LAB
await p.evaluate(()=>location.hash='lab-cloudops');await p.waitForTimeout(400);
await fill({f:'rehost',s:'rehost',h:'repurch',x:'retire'});ok(/10/.test(await fbx()),'cloud m1: rehosting the DB keeps the patch work');
await fill({s:'replat',h:'rehost'});ok(!(await check()),'cloud m1: rehosting unsupported helpdesk refused');
await fill({h:'repurch'});ok(await check(),'cloud m1 solved');await next();
await need('plan');ok(/destroy/.test(await p.textContent('.fl-out')),'cloud m2: plan shows destroy');
await fill({dec:'apply',guard:['lock','review']});ok(!(await check()),'cloud m2: applying a destroy refused');
await fill({dec:'stop',guard:['lock','review','secret']});ok(!(await check()),'cloud m2: secrets in IaC refused');
await fill({guard:['lock','review']});ok(await check(),'cloud m2 solved');await next();
await fill({stages:{order:['build','push','test','scan','deploy']},rel:'canary'});ok(!(await check()),'cloud m3: pushing untested image refused');
await fill({stages:{order:['build','test','scan','push','deploy']},rel:'big'});ok(!(await check()),'cloud m3: big-bang Friday release refused');
await fill({rel:'canary'});ok(await check(),'cloud m3 solved');await next();
await need('pods');await need('logs');ok(/DB_PASSWORD/.test(await p.innerText('.fl-need:nth-of-type(2)').catch(()=>p.innerText('body'))),'cloud m4: log names the missing variable');
await fill({cause:'secret',fix:'bake'});ok(!(await check()),'cloud m4: password in the image refused');
await fill({fix:'ref'});await shot('co4');ok(await check(),'cloud m4 solved');await next();
await fill({dir:'out',rule:'r10',alert:'slo'});ok(!(await check()),'cloud m5: runaway scaling rule refused');
await fill({rule:'r70',alert:'cpu50'});ok(/fatigue|fadiga|fatiga/i.test(await fbx()),'cloud m5: CPU alert flood explained');
await fill({alert:'slo'});ok(await check(),'cloud m5 solved');await next();
await need('cost');await fill({untag:'stop',prod:'spot',batch:'spot',dev:'sched'});ok(!(await check()),'cloud m6: spot for production refused');
await fill({prod:'res'});ok(await check(),'cloud m6 solved');await next();
await need('log');await fill({role:'owner',scope:'cont',how:'mi'});ok(!(await check()),'cloud m7: Owner refused');
await fill({role:'reader',scope:'sub'});ok(!(await check()),'cloud m7: subscription scope refused');
await fill({scope:'cont',how:'key'});ok(!(await check()),'cloud m7: account key refused');
await fill({how:'mi'});ok(await check(),'cloud m7 solved');ok(await wide(),'cloud lab fits 390 px');await next();
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.cloudops)),'cloudops lab done');
// ---------- LESSONS
const ids=[['sec16','security'],['sec17','security'],['sec18','security'],['cl10','cloud'],['cl11','cloud'],['cl12','cloud']];
const info=await p.evaluate(ids=>ids.map(([id])=>{let r=[id,null];COURSE.sections.forEach(s=>s.modules.forEach(m=>{if(m.id===id)r=[id,s.id,m.quiz.length,!!VIDEOS[id],m.lesson.length]}));return r}),ids);
info.forEach(([id,sec,q,v,l],i)=>ok(sec===ids[i][1]&&q===5&&v&&l>=3,`${id} in ${ids[i][1]}, 5 questions, video, ${l} cards`));
ok(await p.evaluate(()=>COURSE.sections.find(s=>s.id==='cloud').modules.map(m=>m.id).join().includes('cl9,az1,az2,cl10,cl11,cl12')),'order cl9 → az1 → az2 → cl10 → cl11 → cl12');
for(const [id] of ids){await p.evaluate(id=>location.hash='m-'+id,id);await p.waitForTimeout(250);const t=await p.innerText('body');ok(t.length>300&&!/undefined|\[object/.test(t),`${id} renders (${LG})`);}
// ---------- PRACTICE EXAMS
await p.evaluate(()=>location.hash='coverage');await p.waitForTimeout(400);
const ex=await p.evaluate(()=>[...document.querySelectorAll('.ex-core b')].map(x=>x.textContent));
ok(ex.some(x=>/SY0-801/.test(x))&&ex.some(x=>/CV0-004/.test(x)),'Security+ SY0-801 and Cloud+ CV0-004 practice exams listed');
const pool=await p.evaluate(()=>{const A=window.__TQ.api;return ['sec','cld'].map(k=>Object.values(V9.examPools(A,k)).reduce((s,l)=>s+l.length,0))});
ok(pool[0]>=60&&pool[1]>=45,`question pools: SY0-801 ${pool[0]}, CV0-004 ${pool[1]}`);
const doms=await p.evaluate(()=>{const A=window.__TQ.api;return ['sec','cld'].map(k=>Object.values(V9.examPools(A,k)).filter(l=>l.length>=4).length)});
ok(doms[0]===5&&doms[1]===6,`every domain has at least 4 questions (sec ${doms[0]}/5, cld ${doms[1]}/6)`);
for(const k of ['sec','cld']){
  await p.evaluate(()=>location.hash='home');await p.waitForTimeout(200);await p.evaluate(()=>location.hash='coverage');await p.waitForTimeout(300);
  await p.$eval(`.ex-go[data-core="${k}"][data-n="20"]`,b=>{const s=document.querySelector(".ex-pick"),c=b.closest(".ex-core");if(s&&c){const i=[...document.querySelectorAll(".ex-panel .ex-core")].indexOf(c);s.value=i;s.dispatchEvent(new Event("change"))}b.click()});await p.waitForTimeout(200);ok(/SY0-801|CV0-004|Security\+|Cloud\+/.test(await p.textContent('.ex-top')),`${k} exam starts`);
  for(let i=0;i<20;i++){await p.click('.opts button');if(await p.$('.ex-next'))await p.click('.ex-next');}
  await p.click('.ex-sub2');await p.waitForTimeout(100);const yes=await p.$('.ex-yes');if(yes)await yes.click();await p.waitForTimeout(150);
  const sc=await p.textContent('.ex-score');ok(/750/.test(sc),`${k}: CompTIA pass mark 750 shown`);const num=+((sc.match(/\d+/)||[0])[0]);ok(num>=100&&num<=900,`${k}: score on 100–900 scale (${num})`);
}
console.log(`\n${n-f}/${n} passed`+(errs.length?'\nERRORS:\n'+errs.join('\n'):''));await b.close();process.exit(f||errs.length?1:0);})();
