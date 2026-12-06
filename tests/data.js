const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>{window.__TQ_NOSPLASH=1});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));let n=0,f=0;const ok=(c,m)=>{n++;if(!c)f++;console.log((c?'✓ ':'✗ ')+m)};
const LG=process.env.LG||'en';
await p.goto('file://'+process.cwd()+'/dist/index.html');await p.evaluate(l=>localStorage.setItem('techquest-v1',JSON.stringify({lang:l,name:'Rafa',onb:{age:'teen',goal:'job',style:'read'},done:{},xp:120})),LG);await p.reload();await p.waitForTimeout(500);
await p.evaluate(()=>location.hash='lab-sheet');await p.waitForTimeout(500);
const check=async()=>{await p.click('.lab-check');await p.waitForTimeout(80);const g=!!(await p.$('.fbx .fb.good'));return g};
const next=async()=>{await p.click('.lab-next');await p.waitForTimeout(80)};
const why=()=>p.textContent('.fbx');
// M1
await p.selectOption('.so-k','hrs');await p.selectOption('.so-d','desc');await p.check('[name="so-x"][value="one"]');await p.click('.so-go');ok(/selection|seleção|selección/i.test(await p.textContent('.win .fb.bad')),'sort one column refused');
ok(!(await check()),'m1 not solved before sort');
await p.selectOption('.so-k','hrs');await p.selectOption('.so-d','desc');await p.click('.so-go');
const first=await p.evaluate(()=>V9._sheet.st.rows[0].id);ok(first==='T-1010','text value sorts to top when descending');
const second=await p.evaluate(()=>V9._sheet.st.rows[1].id);ok(second==='T-1005','largest number next');
ok(await check(),'m1 solved');await next();
// M2
await p.selectOption('.fi-c','net');ok(!(await check()),'one filter is not enough');ok(/2|Site|Unidade|Sede/.test(await why()),'why mentions both');
await p.selectOption('.fi-s','rec');const vis=await p.$$eval('.xs tr',r=>r.length-2);ok(vis===2,'2 rows visible');ok(/2 (of|de) 15/.test(await p.textContent('.xs-st')),'status bar 2 of 15');
ok(await check(),'m2 solved');await next();
// M3
ok(!(await check()),'m3 not solved with filters on');ok(/filt/i.test(await why()),'why: filters');
await p.click('.fi-x');ok(!(await check()),'still duplicates');ok(/T-1007/.test(await why()),'why: duplicate');
await p.click('.dp-go');ok(/14/.test(await p.textContent('.win .fb.good')),'1 duplicate removed, 14 remain');
ok(!(await check()),'still text number');
const ti=await p.evaluate(()=>V9._sheet.st.rows.findIndex(r=>r.id==='T-1010'));await p.click(`[data-ed="${ti}"]`);await p.fill('.ed-v','2,5 h');await p.click('.xs-fb button');ok(!!(await p.$('.win .fb.bad')),'text again refused');
await p.click(`[data-ed="${ti}"]`);await p.fill('.ed-v','2,5');await p.click('.xs-fb button');
ok(await p.evaluate(()=>V9._sheet.st.rows.every(r=>typeof r.hrs==='number')),'all numbers');ok(await check(),'m3 solved');await next();
// M4
const fx=async(k,v)=>{await p.fill(`.fx-in[data-k="${k}"]`,v);await p.press(`.fx-in[data-k="${k}"]`,'Enter');await p.waitForTimeout(60)};
await fx('tot','38');ok(/text|texto/i.test((await check(),await why())),'typed text flagged');
await fx('tot','=38');await fx('avg','=AVERAGE(F2:F15)');await fx('net','=COUNTIF(C2:C15,"Network")');ok(!(await check()),'typed number refused');ok(/typed|digitado|escrito/.test(await why()),'why: typed');
await fx('tot','=SUM(F2:F14)');ok(!(await check()),'short range refused');ok(/2 (to|a) 15/.test(await why()),'why: range');
await fx('tot','=SOMA(F2:F15)');await fx('avg','=MÉDIA(F2:F15)');await fx('net','=CONT.SE(C2:C15;"Rede")');ok(await check(),'m4 solved with Portuguese names');
const es=await p.evaluate(()=>[V9._sheet.evalFx('=SUMA(F2:F15)').v,V9._sheet.evalFx('=PROMEDIO(F2:F15)').v.toFixed(3),V9._sheet.evalFx('=CONTAR.SI(C2:C15;"Red")').v,V9._sheet.evalFx('=SUMIF(C2:C15,"Network",F2:F15)').v,V9._sheet.evalFx('=COUNTIF(D2:D15,"Recife")').v,V9._sheet.evalFx('=XYZ(F2:F15)').err,V9._sheet.evalFx('=COUNTIF(F2:F15,">4")').v]);
ok(JSON.stringify(es)==='[38,"2.714",4,19,4,"#NAME?",3]','engine: Spanish names, SUMIF, sites, unknown fn, operators '+JSON.stringify(es));
await next();
// M5
await p.selectOption('.pv-r','cat');await p.selectOption('.pv-v','hrs');
await p.click('[data-ans="net"]');ok(!(await check()),'Sum refused');ok(/Average|Média|Promedio/.test(await why()),'why: average');
await p.selectOption('.pv-a','avg');await p.click('[data-ans="acc"]');ok(!(await check()),'wrong answer refused');
await p.click('[data-ans="net"]');const pv=await p.evaluate(()=>V9._sheet.pivot().map(x=>x[0]+':'+x[1].toFixed(2)).join(' '));ok(pv==='acc:0.67 hw:3.13 net:4.75 sw:1.50','pivot averages '+pv);
ok(await check(),'m5 solved');await next();
// M6
await p.selectOption('.ch-t','pie');await p.click('.ch-go');ok(!(await check()),'pie refused');ok(/whole|todo/.test(await why()),'why: parts of a whole');
await p.selectOption('.ch-t','col');await p.click('.ch-go');ok(!(await check()),'unsorted refused');
await p.check('.ch-s');await p.fill('.ch-ti','Chart Title');await p.click('.ch-go');ok(!(await check()),'default title refused');
await p.fill('.ch-ti',LG==='en'?'Network tickets take the longest to fix':'Chamados de rede demoram mais');await p.click('.ch-go');ok(!!(await p.$('.xs-ch svg rect')),'bars drawn');
await p.screenshot({path:'/tmp/sheet_chart.png'});
ok(await check(),'m6 solved');await next();
ok(await p.evaluate(()=>!!(window.__TQ&&window.__TQ.S.lab&&window.__TQ.S.lab.sheet)),'lab marked done');
ok(errs.length===0,'no page errors '+errs.join(';'));console.log(`${n-f}/${n} passed`);await b.close();})();
