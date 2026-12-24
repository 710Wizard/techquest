/* Batch 3 (Dec 5, 2026): Sandbox test environment (network, security, VMs), CCNA v2.0 / Network+ lessons net18-net21,
   virtualization vz1, Linux+ lessons lx1-lx4, CCNA and Linux+ practice exams. node tests/batch3.js [en|pt|es] */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>{window.__TQ_NOSPLASH=1});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));let n=0,f=0;const ok=(c,m)=>{n++;if(!c)f++;console.log((c?'✓ ':'✗ ')+m)};
const LG=process.argv[2]||'en';
await p.goto('file://'+process.cwd()+'/dist/'+(process.env.TQ_FILE||'index.html'));await p.evaluate(l=>localStorage.setItem('techquest-v1',JSON.stringify({lang:l,name:'Rafa',onb:{age:'adult',goal:'job',style:'read'},done:{},xp:120})),LG);await p.reload();await p.waitForTimeout(500);
const shot=async(name)=>{if(process.env.SHOT)await p.screenshot({path:`/tmp/${name}.png`,fullPage:!!process.env.FULL});};
const sh=async cmd=>{const t0=await p.textContent('.sbx-out');await p.fill('.sbx-in',cmd);await p.press('.sbx-in','Enter');await p.waitForTimeout(30);const t1=await p.textContent('.sbx-out');const i=t1.lastIndexOf('$ '+cmd);return i>=0?t1.slice(i):t1.slice(Math.max(0,t0.length-200))};
const cur=async()=>p.textContent('.sbx-term .bar span');
const S=async()=>p.evaluate(()=>window.__TQ.S.sbx||{t:{},i:{}});
const wide=async()=>p.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+1);
// ---------- SANDBOX
await p.evaluate(()=>location.hash='lab-sandbox');await p.waitForTimeout(400);
ok(!!(await p.$('.sbx-map'))&&(await p.$$('.sbx-n')).length===6,'sandbox shows the network map with 6 hosts');
ok(/ext01[\s\S]*fw01[\s\S]*ws01[\s\S]*hv01[\s\S]*db01[\s\S]*web01/.test(await p.textContent('.sbx-map')),'map: internet, firewall, LAN and DMZ');
ok(/Network:/.test(await sh('help')),'help lists commands');
ok(/10\.0\.10\.50\/24/.test(await sh('ip a')),'ip a shows 10.0.10.50/24');
ok(/default via 10\.0\.10\.1/.test(await sh('ip route')),'ip route shows the gateway');
ok((await S()).t.ipa===1,'task 1 (IP and gateway) ticks');
ok(/0% packet loss/.test(await sh('ping -c 2 web01')),'ping web01 by name works');
ok(/TechQuest Store/.test(await sh('curl https://www.techquest.lab')),'curl reaches the store website');
ok(/443\/tcp\s+open/.test(await sh('nmap 10.0.20.0/24')),'nmap of the DMZ shows 443 open');
await sh('ssh ext01');ok(/ext01/.test(await cur()),'ssh to the internet host');
ok(/22\/tcp\s+open\s+ssh/.test(await sh('nmap -sV www.techquest.lab')),'outside scan finds SSH exposed');
ok(/Permission denied \(publickey\)/.test(await sh('ssh www.techquest.lab')),'outside SSH answers (exposed)');
await sh('exit');ok(/ws01/.test(await cur()),'exit returns to ws01');
await sh('ssh web01');ok(/203\.0\.113\.66/.test(await sh('grep Failed /var/log/auth.log')),'auth.log shows the attacker IP');await sh('exit');
await sh('ssh fw01');ok(/ERROR: You need to be root/.test(await sh('ufw status')),'ufw without sudo refused');
ok(/\[ 3\] 10\.0\.20\.10 22\/tcp/.test(await sh('sudo ufw status numbered')),'rule 3 exposes SSH');
ok(/Rule deleted/.test(await sh('sudo ufw route delete 3')),'delete rule 3');await sh('exit');
ok((await S()).t.lock===1,'task: SSH closed to internet, LAN kept, website up');
await sh('ssh hv01');ok(/web01\s+running/.test(await sh('virsh list --all')),'virsh list on hypervisor');
await sh('virsh snapshot-create-as web01 before-change');ok((await S()).t.snap===1,'snapshot task ticks');
ok(/must be paused or shutoff/.test(await sh('virt-clone --original web01 --name web02 --auto-clone')),'clone of running VM refused (realistic)');
await sh('virsh shutdown web01');await sh('virt-clone --original web01 --name web02 --auto-clone');await sh('virsh start web01');await sh('virsh start web02');await sh('exit');
await sh('curl https://10.0.20.11');
const st=await S();ok(Object.keys(st.t).length===8,`all 8 guided tasks done (${Object.keys(st.t).join(',')})`);
ok(await p.evaluate(()=>!!(window.__TQ.S.lab&&window.__TQ.S.lab.sandbox)),'sandbox lab marked complete');
ok(/web02/.test(await p.textContent('.sbx-map')),'web02 appears on the map');
ok(await wide(),'sandbox fits 390 px');await shot('sbx1');
// incidents
await p.click('.sbx-seg button[data-p="inc"]');await p.waitForTimeout(50);
ok((await p.$$('.sbx-start')).length===7,'7 incidents listed');
const inc=async(id,cmds,label)=>{await p.click(`.sbx-start[data-i="${id}"]`);await p.waitForTimeout(80);ok(!!(await p.$('.sbx-inc')),`${label}: incident starts`);for(const c of cmds)await sh(c);ok(!!(await p.$('.sbx-ok'))&&(await S()).i[id]===1,`${label}: solved`);};
await p.click(`.sbx-start[data-i="dns"]`);await p.waitForTimeout(80);
ok(/10\.0\.20\.99/.test(await sh('dig www.techquest.lab')),'dns incident: dig shows the wrong IP');
await sh('ssh fw01');await sh("sudo sed -i 's/10.0.20.99/10.0.20.10/' /etc/dnsmasq.hosts");await sh('exit');
ok(!(await p.$('.sbx-ok')),'dns: editing the file alone is not enough');
await sh('ssh fw01');await sh('sudo systemctl restart dnsmasq');await sh('exit');ok((await S()).i.dns===1,'dns: solved after restarting dnsmasq');
await p.click('.sbx-seg button[data-p="inc"]');await p.waitForTimeout(30);
await inc('down',['curl https://www.techquest.lab','ssh web01','sudo systemctl start nginx','sudo systemctl enable nginx','exit'],'website down');
await p.click('.sbx-seg button[data-p="inc"]');
await inc('gw',['ping -c 1 db01',"sudo sed -i 's/10.0.10.254/10.0.10.1/' /etc/netplan/01-lan.yaml",'sudo netplan apply'],'wrong gateway');
await p.click('.sbx-seg button[data-p="inc"]');
await inc('db',['ssh hv01','virsh start db01','exit'],'502 database VM');
await p.click('.sbx-seg button[data-p="inc"]');
await inc('brute',['ssh fw01','sudo ufw route insert 3 allow from 10.0.10.0/24 to 10.0.20.10 port 22','sudo ufw route delete 4','exit'],'SSH brute force');
await p.click('.sbx-seg button[data-p="inc"]');
await inc('deface',['ssh hv01','virsh snapshot-revert web01 nightly-0300','exit'],'defaced site');
await p.click('.sbx-seg button[data-p="inc"]');
await p.click(`.sbx-start[data-i="slow"]`);await p.waitForTimeout(60);ok(/9\.84 s/.test(await sh('curl https://www.techquest.lab')),'slow: 9.8 s response');
await sh('ssh hv01');await sh('virsh setvcpus web01 2 --config');await sh('virsh reboot web01');ok(!(await p.$('.sbx-ok')),'slow: guest reboot does not apply --config');
await sh('virsh shutdown web01');await sh('virsh start web01');ok((await S()).i.slow===1,'slow: solved after power cycle');await shot('sbx2');
ok(Object.keys((await S()).i).length===7,'all 7 incidents solved');
// ---------- LESSONS
const ids=[['net18','network'],['net19','network'],['net20','network'],['net21','network'],['vz1','servers'],['lx1','servers'],['lx2','servers'],['lx3','servers'],['lx4','servers']];
const info=await p.evaluate(ids=>ids.map(([id])=>{let r=[id,null];COURSE.sections.forEach(s=>s.modules.forEach(m=>{if(m.id===id)r=[id,s.id,m.quiz.length,!!VIDEOS[id],m.lesson.length]}));return r}),ids);
info.forEach(([id,sec,q,v,l],i)=>ok(sec===ids[i][1]&&q===5&&v&&l>=3,`${id} in ${ids[i][1]}, 5 questions, video, ${l} cards`));
ok(await p.evaluate(()=>COURSE.sections.find(s=>s.id==='servers').modules.map(m=>m.id).join().includes('srv1,vz1')&&COURSE.sections.find(s=>s.id==='servers').modules.map(m=>m.id).join().includes('srv4,lx1,lx2,lx3,lx4')),'server order: srv1 → vz1 … srv4 → lx1 → lx4');
for(const [id] of ids){await p.evaluate(id=>location.hash='m-'+id,id);await p.waitForTimeout(250);const t=await p.innerText('body');ok(t.length>300&&!/undefined|\[object/.test(t),`${id} renders (${LG})`);ok(await wide(),`${id} fits 390 px`);}
// ---------- PRACTICE EXAMS
await p.evaluate(()=>location.hash='coverage');await p.waitForTimeout(400);
const ex=await p.evaluate(()=>[...document.querySelectorAll('.ex-core b')].map(x=>x.textContent));
ok(ex.some(x=>/200-301/.test(x))&&ex.some(x=>/XK0-006/.test(x)),'CCNA 200-301 and Linux+ XK0-006 practice exams listed');
const pool=await p.evaluate(()=>{const A=window.__TQ.api;return ['ccna','lnx'].map(k=>Object.values(V9.examPools(A,k)).reduce((s,l)=>s+l.length,0))});
ok(pool[0]>=80&&pool[1]>=60,`question pools: CCNA ${pool[0]}, Linux+ ${pool[1]}`);
const doms=await p.evaluate(()=>{const A=window.__TQ.api;return ['ccna','lnx'].map(k=>Object.values(V9.examPools(A,k)).filter(l=>l.length>=5).length)});
ok(doms[0]===5&&doms[1]===5,`every domain has at least 5 questions (ccna ${doms[0]}/5, lnx ${doms[1]}/5)`);
for(const [k,pass,lo,hi] of [['ccna',825,300,1000],['lnx',720,100,900]]){
  await p.evaluate(()=>location.hash='home');await p.waitForTimeout(200);await p.evaluate(()=>location.hash='coverage');await p.waitForTimeout(300);
  await p.$eval(`.ex-go[data-core="${k}"][data-n="20"]`,b=>{const s=document.querySelector(".ex-pick"),c=b.closest(".ex-core");if(s&&c){const i=[...document.querySelectorAll(".ex-panel .ex-core")].indexOf(c);s.value=i;s.dispatchEvent(new Event("change"))}b.click()});await p.waitForTimeout(200);ok(/200-301|XK0-006|CCNA|Linux\+/.test(await p.textContent('.ex-top')),`${k} exam starts`);
  for(let i=0;i<20;i++){await p.click('.opts button');if(await p.$('.ex-next'))await p.click('.ex-next');}
  await p.click('.ex-sub2');await p.waitForTimeout(100);const yes=await p.$('.ex-yes');if(yes)await yes.click();await p.waitForTimeout(150);
  const sc=await p.textContent('.ex-score');ok(new RegExp(String(pass)).test(sc),`${k}: pass mark ${pass} shown`);const num=+((sc.match(/\d+/)||[0])[0]);ok(num>=lo&&num<=hi,`${k}: score on ${lo}–${hi} scale (${num})`);
  if(k==='ccna')ok(/825/.test(sc)&&/(estimate|estimativa|estimación)/.test(sc),'ccna: says the pass mark is an estimate');
}
console.log(`\n${n-f}/${n} passed`+(errs.length?'\nERRORS:\n'+errs.join('\n'):''));await b.close();process.exit(f||errs.length?1:0);})();
