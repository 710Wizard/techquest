const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const R=[];const ok=(x,m)=>R.push((x?'PASS ':'FAIL ')+m);
const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>{window.__TQ_NOSPLASH=1});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
const W=ms=>p.waitForTimeout(ms);
await p.goto('http://127.0.0.1:8766/#course');await W(1500);
ok(await p.locator('.cr-unit').count()===18,'18 units listed');
ok(await p.locator('.cr-unit:not(.locked)').count()===8,'8 units open (en)');
await p.screenshot({path:'/tmp/t/c-home.png'});
await p.click('.cr-unit[data-go="ch-5"]');await W(1500);
ok(await p.locator('.bk-read h2').count()>8,'chapter 5 rendered with sections');
ok(await p.locator('.bk-read .svgfig svg').count()>=5,'figures rendered: '+await p.locator('.bk-read .svgfig svg').count());
await p.screenshot({path:'/tmp/t/c-read.png'});
// listen
require('fs').writeFileSync('/tmp/tts.log','');
await p.click('.cr-listen');await W(2500);
ok(await p.locator('.bk-read .cr-hl').count()===1,'listen highlights a paragraph');
const log=require('fs').readFileSync('/tmp/tts.log','utf8');ok(log.length>10,'listen requested audio: '+log.split('\n')[0].slice(0,70));
await p.screenshot({path:'/tmp/t/c-listen.png'});
await p.click('.cr-listen');await W(300);ok(await p.locator('.bk-read .cr-hl').count()===0,'pause stops');
// scroll to end -> read 100
for(let i=0;i<40;i++){await p.mouse.wheel(0,2500);await W(60);} await W(1200);
const rd=await p.evaluate(()=>window.__TQ.api.S.course.vol1[5].read);ok(rd>=90,'reading progress saved '+rd);
// review
await p.click('[data-tab="rev"]');await W(500);
ok(await p.locator('.cr-q').count()===30,'30 review questions');
for(let i=0;i<30;i++){await p.locator('.cr-show').first().click();await p.locator('.cr-mk[data-v="1"]:visible').nth(i).click().catch(()=>{});}
await W(300);const rv=await p.evaluate(()=>Object.keys(window.__TQ.api.S.course.vol1[5].rv).length);ok(rv===30,'review marks saved '+rv);
await p.screenshot({path:'/tmp/t/c-rev.png'});
// quiz
await p.click('[data-tab="quiz"]');await W(400);await p.click('.cr-qs');await W(300);
let n=0;while(await p.locator('.opts button').count() && n<20){const a=await p.evaluate(()=>{return 1});await p.locator('.opts button').first().click();await W(150);await p.click('.cr-nx');await W(150);n++;if(await p.locator('.cr-qres').count())break;}
ok(await p.locator('.cr-qres').count()===1,'quiz finishes after '+n+' questions');
await p.click('[data-tab="prac"]');await W(300);
ok(await p.locator('.cr-link').count()>=3,'labs and lessons linked: '+await p.locator('.cr-link').count());
await p.screenshot({path:'/tmp/t/c-prac.png'});
// lesson link
await p.goto('http://127.0.0.1:8766/#m-hw9');await W(800);ok(await p.locator('.cr-lesson-link').count()===1,'lesson links to chapter');
await p.click('.cr-lesson-link');await W(1200);ok(/#ch-5/.test(p.url()),'lesson link opens unit 5');
// unit not written yet
await p.goto('http://127.0.0.1:8766/#ch-12');await W(1000);ok(/being written|escrito/i.test(await p.textContent('#app')),'unit 12 shows being written');
// spanish unit 8 falls back to english
await p.evaluate(()=>window.__TQ.api.setLang('es'));await p.goto('http://127.0.0.1:8766/#ch-8');await W(1500);
ok(await p.locator('.bk-read h2').count()>3 && /inglés/.test(await p.textContent('#app')),'ES unit 8 opens in English with notice');
await p.goto('http://127.0.0.1:8766/#ch-3');await W(1500);ok(await p.locator('.bk-read[lang="es"]').count()===1,'ES unit 3 in Spanish');
await p.goto('http://127.0.0.1:8766/#course');await W(1200);await p.screenshot({path:'/tmp/t/c-home-es.png',fullPage:true});
const w=await p.evaluate(()=>document.documentElement.scrollWidth);ok(w<=391,'no sideways scroll '+w);
ok(errs.length===0,'no page errors '+errs.join(' ; '));
console.log(R.join('\n'));await b.close();})();
