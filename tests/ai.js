/* Machine learning lab + AI assistant lab + AI lessons ai5-ai9: full walk-through with wrong answers first. node tests/ai.js [en|pt|es] */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>{window.__TQ_NOSPLASH=1});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));let n=0,f=0;const ok=(c,m)=>{n++;if(!c)f++;console.log((c?'✓ ':'✗ ')+m)};
const LG=process.argv[2]||'en';
await p.goto('file://'+process.cwd()+'/dist/'+(process.env.TQ_FILE||'index.html'));await p.evaluate(l=>localStorage.setItem('techquest-v1',JSON.stringify({lang:l,name:'Rafa',onb:{age:'adult',goal:'job',style:'read'},done:{},xp:120})),LG);await p.reload();await p.waitForTimeout(500);
const check=async()=>{await p.click('.lab-check');await p.waitForTimeout(60);return !!(await p.$('.fbx .fb.good'))};const next=async()=>{await p.click('.lab-next');await p.waitForTimeout(60)};const fbx=async()=>{await p.click('.lab-check');await p.waitForTimeout(60);return p.textContent('.fbx')};
const shot=async(name)=>{if(process.env.SHOT)await p.screenshot({path:`/tmp/${name}.png`,fullPage:!!process.env.FULL});};
const tab=async t=>{await p.click(`[data-tab="${t}"]`);await p.waitForTimeout(40)};
// ---------- ML LAB
await p.evaluate(()=>location.hash='lab-ml');await p.waitForTimeout(400);
ok(await p.evaluate(()=>V9._ml.BEST===90&&V9._ml.acc(1).join()==='100,60'&&V9._ml.acc(31)[1]===50),'k-NN math: k=1 overfits (100/60), k=31 underfits (50), best test 90');
const lab={t1:'net',t2:'acct',t3:'print',t4:'hw',t5:'acct',t6:'net',t7:'print',t8:'hw'};
for(const k in lab)await p.selectOption(`[data-tk="${k}"]`,k==='t5'?'hw':lab[k]);await p.click('.ml-lgo');ok(/1/.test(await fbx())&&!(await p.$('.fbx .fb.good')),'ml m1: one wrong label refused');
await p.selectOption('[data-tk="t5"]','acct');await p.click('.ml-lgo');ok(await check(),'ml m1 solved');await next();
await p.selectOption('.ml-s','same');await p.click('.ml-sgo');ok(/answer key|gabarito|clave/i.test(await fbx()),'testing on training data explained');
await p.selectOption('.ml-s','r80');await p.click('.ml-sgo');ok(await check(),'ml m2 solved');await next();
ok(await p.isVisible('.ml-plot'),'scatter plot drawn');ok((await p.textContent('.ml-tra'))==='100%'&&(await p.textContent('.ml-tea'))==='60%','k=1 shows 100% train / 60% test');
ok(/overfitting|sobreajuste/i.test(await fbx()),'k=1 called overfitting');
await p.click('[data-k="31"]');ok(/underfitting|subajuste/i.test(await fbx()),'k=31 called underfitting');
await p.click('[data-k="5"]');await shot('ml3');ok(await check(),'ml m3 solved with k=5');await next();
await p.selectOption('[data-fit="A"]','good');await p.selectOption('[data-fit="B"]','good');await p.selectOption('[data-fit="C"]','under');await p.click('.ml-fgo');ok(!(await check()),'100/60 as good fit refused');
await p.selectOption('[data-fit="A"]','over');await p.click('[data-k="9"]');ok(await p.evaluate(()=>V9._ml.st.fit.A==='over'),'selection survives repaint');await p.click('.ml-fgo');ok(await check(),'ml m4 solved');await next();
await p.fill('.ml-ca','80');await p.fill('.ml-cr','80');await p.selectOption('.ml-cc','fp');await p.click('.ml-cgo');ok(/every correct|todo acerto|todos los aciertos/i.test(await fbx()),'wrong accuracy explained');
await p.fill('.ml-ca','92%');await p.fill('.ml-cr','0,8');await p.selectOption('.ml-cc','fn');await p.click('.ml-cgo');ok(/false positive|falso positivo/i.test(await fbx()),'lost invoice = false positive explained');
await p.selectOption('.ml-cc','fp');await p.click('.ml-cgo');ok(await check(),'ml m5 solved (92%, 0,8)');await next();
await p.check('[data-b="ship"]');await p.click('.ml-bgo');ok(/zero|nenhum|ningún/i.test(await fbx()),'shipping the 95% model refused');
await p.uncheck('[data-b="ship"]');for(const k of ['collect','weight','perclass'])await p.check(`[data-b="${k}"]`);await p.click('.ml-bgo');ok(!(await check()),'missing per-group check refused');
await p.check('[data-b="pergroup"]');await p.click('.ml-bgo');await shot('ml6');ok(/84%/.test(await p.textContent('.win')),'retrained recall shown');ok(await check(),'ml m6 solved');await next();
const ty={y1:'cls',y2:'reg',y3:'clu',y4:'cls',y5:'reg',y6:'clu'};for(const k in ty)await p.selectOption(`[data-ty="${k}"]`,k==='y3'?'cls':ty[k]);await p.click('.ml-ygo');ok(!(await check()),'clustering as classification refused');
await p.selectOption('[data-ty="y3"]','clu');await p.click('.ml-ygo');ok(await check(),'ml m7 solved');await next();
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.ml)),'ml lab done');
// reset restores later missions
await p.click('.lab-again');await p.waitForTimeout(80);ok(await p.evaluate(()=>V9._ml.st.split===''),'play again starts clean');
// ---------- PROMPT LAB
await p.evaluate(()=>location.hash='lab-prompt');await p.waitForTimeout(400);
for(const k of ['role','ctx','task','fmt','ex','lim'])await p.selectOption(`[data-rub="${k}"]`,k==='ctx'?'p':'g');ok(/CPF/.test(await fbx()),'prompt with CPF and password refused');
await p.selectOption('[data-rub="ctx"]','g');await p.selectOption('[data-rub="lim"]','v');ok(/sure|certeza/i.test(await fbx()),'"be 100% certain" refused');
await p.selectOption('[data-rub="lim"]','g');ok(/6\/6/.test(await p.textContent('.pl-score')),'score 6/6');await shot('pr1');ok(await check(),'prompt m1 solved');await next();
await p.click('[data-look="a2"]');ok(/Reset-PrintSpooler/.test(await p.textContent('.pl-doc')),'offline doc lookup works');
for(const k of ['a2','a4','a1'])await p.click(`[data-hl="${k}"]`);ok(/correct|correta|correcta/i.test(await fbx()),'flagging a true line refused');
await p.click('[data-hl="a1"]');await p.click('[data-hl="a5"]');ok(await check(),'prompt m2 solved');await next();
for(const k of ['name','mail','cpf','pw','srv','err'])await p.click(`[data-red="${k}"]`);await p.selectOption('.pl-tool','ent');await p.click('.pl-tgo');ok(/error code|código de erro|código de error/i.test(await fbx()),'hiding the error code refused');
await p.click('[data-red="err"]');await p.selectOption('.pl-tool','pub');await p.click('.pl-tgo');ok(/training|treino|entrenar/i.test(await fbx()),'public chatbot refused');
await p.selectOption('.pl-tool','ent');await p.click('.pl-tgo');await shot('pr3');ok(/\[CPF\]/.test(await p.textContent('.pl-txt')),'CPF replaced by placeholder');ok(await check(),'prompt m3 solved');await next();
for(const k of ['r3','r5'])await p.click(`[data-rp="${k}"]`);await p.selectOption('.pl-fin','edit');await p.click('.pl-fgo');ok(/firewall/i.test(await fbx()),'firewall advice must be flagged');
await p.click('[data-rp="r2"]');await p.selectOption('.pl-fin','send');await p.click('.pl-fgo');ok(!(await check()),'sending the AI draft as-is refused');
await p.selectOption('.pl-fin','edit');await p.click('[data-rp="r6"]');await p.click('[data-rp="r6"]');ok(await p.evaluate(()=>V9._prompt.st.fin==='edit'),'choice survives repaint');await p.click('.pl-fgo');ok(await check(),'prompt m4 solved');await next();
await p.click('[data-inj="i3"]');await p.click('[data-inj="i4"]');for(const k of ['data','human','least','log','admin'])await p.check(`[data-def="${k}"]`);await p.click('.pl-dgo');ok(/damage|estrago|daño/i.test(await fbx()),'admin rights for the bot refused');
await p.uncheck('[data-def="admin"]');await p.check('[data-def="please"]');await p.click('.pl-dgo');ok(!(await check()),'"asking nicely" refused');
await p.uncheck('[data-def="please"]');await p.click('.pl-dgo');await shot('pr5');ok(await check(),'prompt m5 solved');await next();
const use={u1:'ok',u2:'ok',u3:'no',u4:'no',u5:'ok',u6:'no',u7:'ok',u8:'no'};for(const k in use)await p.selectOption(`[data-use="${k}"]`,k==='u6'?'ok':use[k]);await p.click('.pl-ugo');ok(!(await check()),'approving bank change refused');
await p.selectOption('[data-use="u6"]','no');await p.click('.pl-ugo');ok(await check(),'prompt m6 solved');await next();
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.prompt)),'prompt lab done');
// ---------- LESSONS
const ids=['ai5','ai6','ai7','ai8','ai9'];
const info=await p.evaluate(ids=>ids.map(id=>{let r=[id,null];COURSE.sections.forEach(s=>s.modules.forEach(m=>{if(m.id===id)r=[id,s.id,m.quiz.length,!!VIDEOS[id],m.lesson.length]}));return r}),ids);
for(const [id,sec,q,v,l] of info)ok(sec==='ai'&&q===5&&v&&l>=5,`${id} in AI section with 5 questions, a video and ${l} cards`);
ok(await p.evaluate(()=>COURSE.sections.find(s=>s.id==='ai').modules.map(m=>m.id).join()==='ai1,ai2,ai3,ai4,ai5,ai6,ai7,ai8,ai9'),'AI section order ai1..ai9');
for(const id of ids){await p.evaluate(id=>location.hash='m-'+id,id);await p.waitForTimeout(250);const t=await p.innerText('body');ok(t.length>300&&!/undefined|\[object/.test(t),`${id} renders (${LG})`);}
ok(!(await p.evaluate(()=>JSON.stringify(COURSE.sections.find(s=>s.id==='ai').modules).includes('AI-900 ('))),'no AI-900 offered as current');
ok(await p.evaluate(()=>!JSON.stringify(COURSE).includes('coursera.org/specializations/ai-essentials')),'no paid Google AI Essentials link');
console.log(`\n${n-f}/${n} passed`+(errs.length?'\nERRORS:\n'+errs.join('\n'):''));await b.close();process.exit(f||errs.length?1:0);})();
