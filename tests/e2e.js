const { chromium } = require('playwright');
const LANG = process.argv[2] || 'en';
/* TechQuest end-to-end test: completes every module, lab and quiz, then the Final Challenge.
   Usage: node tests/e2e.js en|pt|es   (run python3 build.py first) */
(async () => {
  
  const b = await chromium.launch(); const ctx = await b.newContext({viewport:{width:1200,height:900}});
  await ctx.addInitScript(()=>{window.__TQ_NOSPLASH=1});
  const p = await ctx.newPage();
  const errs=[]; p.on('pageerror', e=>errs.push('PAGEERR '+e.message)); p.on('console', m=>{ if(m.type()==='error' && !/ERR_TUNNEL|fonts/.test(m.text())) errs.push(m.text()); });
  await p.goto(require('url').pathToFileURL(require('path').resolve(__dirname, '../dist/' + (process.env.TQ_FILE || 'index.html'))).href);
  await p.evaluate(l=>{ localStorage.clear(); }, LANG);
  await p.reload(); await p.waitForTimeout(200);
  await p.evaluate(l => { document.body.classList.remove('tb-hid'); const m = document.querySelector('.qs-menu'); if (m && m.hidden) document.querySelector('.qs-btn').click(); document.querySelector(`.qs-menu .langs [data-l="${l}"]`).click(); }, `${LANG}`); await p.waitForTimeout(80); await p.evaluate(()=>{ window.__TQFAST = 1; });
  const li = ['en','pt','es'].indexOf(LANG);
  let mods = await p.evaluate(()=>window.__TQ.MODS.map(x=>x.m.id)); if (process.argv[3]) mods = process.argv[3].split(',');
  const report = [];
  // the app strips emoji on screen (src/emoji-clean.js); compare words only
  const N = s => String(s == null ? '' : s).replace(/\p{Emoji_Presentation}|\p{Extended_Pictographic}\uFE0F?|\p{Regional_Indicator}|\u20E3|\uFE0F|[✓✗→←↑↓↔★]/gu, '').replace(/\s+/g, ' ').replace(/ ([!?.,;:])/g, '$1').trim();
  const T = x => N(Array.isArray(x) ? x[li] : x);
  async function solve(root, a) {
      if (a.type==='sort') {
      for (let k=0;k<a.items.length;k++){
        const txt = N(await p.textContent(`${root} .sortcard`));
        const it = a.items.find(x=>T(x.t).trim()===txt);
        if(!it){ report.push(`sort item not found: ${txt}`); break; }
        await p.click(`${root} [data-b="${it.b}"]`); await p.click(`${root} .nx`);
      }
    } else if (a.type==='match') {
      for (const pr of a.pairs) {
        const L = await p.$$(`${root} .l button`);
        for (const btn of L){ if (N(await btn.textContent())===T(pr[0])) { await btn.click(); break; } }
        const R = await p.$$(`${root} .r button`);
        for (const btn of R){ if (N(await btn.textContent())===T(pr[1])) { await btn.click(); break; } }
      }
    } else if (a.type==='order') {
      const target = a.items.map(T);
      for (let guard=0; guard<60; guard++){
        const cur = (await p.$$eval(`${root} .order .it span:not(.n)`, els=>els.map(e=>e.textContent))).map(N);
        let pos = cur.findIndex((t,i)=>t!==target[i]); if(pos<0) break;
        const from = cur.indexOf(target[pos]);
        await p.click(`${root} [data-up="${from}"]`);
      }
      await p.click(`${root} .ck`);
    } else if (a.type==='terminal') {
      for (const ms of a.missions) {
        await p.fill(`${root} .term input`, ms.hint); await p.press(`${root} .term input`, 'Enter'); await p.waitForTimeout(30);
      }
      const out = await p.textContent(`${root} .term .out`);
      if (/Oops/.test(out)) report.push(`${id} terminal had Oops`);
    } else if (a.type==='hotspot') {
      await p.$$eval(`${root} .zone`, zs=>zs.forEach(z=>z.dispatchEvent(new MouseEvent('click',{bubbles:true}))));
    } else if (a.type==='bits') {
      for (const tg of a.targets) {
        const want = tg.toString(2).padStart(8,'0').split('').map(Number);
        for (let i=0;i<8;i++){ const on = await p.$eval(`${root} .bits button[data-i="${i}"]`, e=>e.classList.contains('on')?1:0); if(on!==want[i]) await p.click(`${root} .bits button[data-i="${i}"]`); }
      }
    } else if (a.type==='password') {
      await p.fill(`${root} input`, 'Purple-Tiger-Eats-42-Tacos!');
    } else if (a.type==='phish') {
      const cl = await p.$$(`${root} .clue`); for (const c of cl.slice(0,5)) await c.click();
    } else if (a.type==='cloud') {
      await p.click(`${root} .launch`); await p.waitForTimeout(1500);
      await p.click(`${root} .op`); await p.click(`${root} .sn`); await p.click(`${root} .sp`); await p.click(`${root} .dl`);
    } else if (a.type==='ml') {
      const truth=[0,1,0,1,0,1,0,1];
      for (let i=0;i<8;i++) await p.click(`${root} .mlcard[data-i="${i}"] [data-l="${truth[i]}"]`);
      await p.click(`${root} .trn`);
    } else if (a.type==='parts') {
      const set = async o => { for (const [c, v] of Object.entries(o)) await p.selectOption(`${root} select[data-c="${c}"]`, String(v)); };
      await set({ cpu: 'i3', mb: 'h610', ram: 'd4', ssd: 'sata', cool: 'box', case: 'mini', psu: 'p400' }); await p.click(`${root} .pb-go`);
    } else if (a.type==='pcbuild') {
      const R = root;
      const tgt = async()=>{ await p.$eval(`${R} .tgt`, e=>e.dispatchEvent(new MouseEvent('click',{bubbles:true}))); };
      const pick = async k => p.click(`${R} .pcb-tray [data-k="${k}"]`);
      await tgt();
      await pick('cpu');
      for (let g=0; g<4; g++){ const ang = await p.textContent(`${R} .pcb-extra b`); if (ang.trim()==='0°') break; await p.click(`${R} .rot`); }
      await tgt();
      await pick('paste'); await p.click(`${R} [data-p="1"]`);
      await pick('cooler'); await tgt();
      await pick('ram');
      for (const sl of [1,3]) await p.$eval(`${R} .tgt[data-slot="${sl}"]`, e=>e.dispatchEvent(new MouseEvent('click',{bubbles:true})));
      await pick('ssd'); await tgt();
      await tgt();
      for (const k of ['psu','gpu','c24','c8','cg','fp','per']) { await pick(k); await tgt(); }
      await p.$eval(`${R} .pwrhit`, e=>e.dispatchEvent(new MouseEvent('click',{bubbles:true})));
      await p.waitForTimeout(4500);
    } else if (a.type==='router') {
      const R = root; const tg = async()=>p.$eval(`${R} .tgt`, e=>e.dispatchEvent(new MouseEvent('click',{bubbles:true})));
      await p.click(`${R} .tr [data-k="cable"]`); await tg();
      await p.click(`${R} .tr [data-k="power"]`); await tg();
      await p.click(`${R} .tr [data-k="cable"]`); await tg();
      await p.fill(`${R} .url`, '192.168.1.1'); await p.click(`${R} .gob`);
      await p.fill(`${R} .lu`, 'admin'); await p.fill(`${R} .lp`, 'admin'); await p.click(`${R} .lg`);
      await p.fill(`${R} .ap`, 'StrongPass123'); await p.click(`${R} .sv-a`);
      await p.fill(`${R} .ss`, 'Casa-Ana'); await p.fill(`${R} .wp`, 'Purple-Tiger-42!'); await p.selectOption(`${R} .sc`, 'WPA3'); await p.click(`${R} .sv-w`);
      await p.click(`${R} .gs`);
      await p.click(`${R} [data-tab="fw"]`); await p.click(`${R} .fwb`); await p.waitForTimeout(2300);
      for (const d of ['phone','tablet','console','laptop']) { await p.click(`${R} .dev[data-d="${d}"]`); await p.click(`${R} .pick [data-n="mine"]`); await p.fill(`${R} .jp`, 'Purple-Tiger-42!'); await p.click(`${R} .jn`); }
      await p.click(`${R} .pingout .pg`);
    } else if (a.type==='workgroup') {
      const R = root; const tab = async i => p.click(`${R} .pctabs [data-i="${i}"]`);
      const cfg = async (i, name) => { await tab(i); if (name) await p.fill(`${R} .f-name`, name); await p.fill(`${R} .f-wg`, 'OFFICE'); if (i<2){ await p.click(`${R} .f-prof [data-v="priv"]`); await p.click(`${R} .f-disc`); await p.click(`${R} .f-share`);} await p.click(`${R} .f-apply`); await p.waitForTimeout(1300); };
      await cfg(0,'ANA-PC'); await cfg(1); await cfg(2);
      await tab(0); await p.click(`${R} .sh-on`);
      await tab(1); await p.click(`${R} .ex-net`); await p.fill(`${R} .ex-path`, '\\\\ANA-PC\\Reports'); await p.click(`${R} .ex-go`);
    } else if (a.type==='mdm') {
      const R = root; const nav = async v => p.click(`${R} nav [data-v="${v}"]`);
      await nav('devs'); await p.click(`${R} [data-en]`); await p.click(`${R} [data-en]`);
      await p.click(`${R} [data-f="iPadOS"]`); await p.click(`${R} [data-ans="2"]`);
      await nav('apps'); await p.selectOption(`${R} [data-app="0"]`,'stud'); await p.selectOption(`${R} [data-app="1"]`,'teach'); await p.selectOption(`${R} [data-app="2"]`,'all'); await p.click(`${R} [data-block]`);
      await nav('pol'); for (const k of ['pin','enc','upd']) await p.click(`${R} [data-p="${k}"]`); await p.selectOption(`${R} .pto`,'all'); await p.click(`${R} .pcr`);
      await nav('devs'); await p.click(`${R} [data-f="all"]`);
      for (let g=0; g<20; g++){ const b = await p.$(`${R} [data-fix]`); if(!b) { const busy = await p.$(`${R} .tag.y`); if(!busy || (await p.$(`${R} [data-lock]`))) break; await p.waitForTimeout(500); continue; } await b.click({ timeout: 3000 }).catch(() => {}); /* the list redraws itself: look the button up again */ await p.waitForTimeout(150); }
      await p.waitForTimeout(1100);
      await p.click(`${R} [data-lock]`);
    } else if (a.type==='detective') {
      const R = root; const D = await p.evaluate(()=>window.TQ_STRINGS.detective.cases.map(c=>({fix:c.fix, note:c.note})));
      for (const c of D) {
        for (const k of [0,1,2,3]) await p.click(`${R} [data-c="${k}"]`);
        await p.click(`${R} [data-f="${c.fix}"]`); await p.click(`${R} .vf`); await p.click(`${R} [data-n="${c.note}"]`); await p.click(`${R} .nxt`);
      }
    } else if (a.type==='webserver') {
      const R = root; const run = async c => { await p.fill(`${R} .term input`, c); await p.press(`${R} .term input`, 'Enter'); };
      await p.click(`${R} .ws-l`); await p.waitForTimeout(1400); await p.click(`${R} [data-p="p22"]`);
      for (const c of ['ssh student@203.0.113.10','sudo apt update','sudo apt install nginx','sudo systemctl start nginx']) await run(c);
      await p.click(`${R} [data-p="p80"]`); await p.click(`${R} .ws-r`);
      await run("echo '<h1>Hello from Ana!</h1>' > index.html"); await run('sudo cp index.html /var/www/html/index.html'); await p.click(`${R} .ws-r`); await run('exit');
    } else if (a.type==='cipher') {
      const R = root; const L = ['en','pt','es'].indexOf(LANG);
      await p.$eval(`${R} .c-key`, e=>{ e.value=3; e.dispatchEvent(new Event('input',{bubbles:true})); });
      const plain = await p.evaluate(l=>window.TQ_STRINGS.cipher.plain[l], L);
      await p.fill(`${R} .c-ans`, plain); await p.click(`${R} .c-chk`); await p.click(`${R} .c-br`);
      for (let k=1;k<=25;k++){ await p.click(`${R} [data-k="${k}"]`); if (await p.$(`${R} .c-m3 .fb.good`)) break; }
    } else if (a.type==='webedit') {
      const R = root;
      await p.fill(`${R} .e-h`, '<h1>Ana</h1><p>I like code</p><ul><li>a</li><li>b</li><li>c</li></ul><a href="https://example.com">x</a><script>alert(1)</script>');
      await p.fill(`${R} .e-c`, 'body { background: lightyellow; } h1 { color: purple; }');
    } else if (a.type==='inbox') {
      const R = root; const A = await p.evaluate(()=>window.TQ_STRINGS.inbox.mails.map(m=>m[3]));
      for (let i=0;i<A.length;i++){ await p.click(`${R} [data-o="${i}"]`); await p.click(`${R} [data-b="${A[i]}"]`); }
    } else if (a.type==='scenario') {
      for (const stp of a.steps) { const k = stp.ch.findIndex(c=>c.ok); await p.click(`${root} .scn-b[data-k="${k}"]`); await p.click(`${root} .fbx .nx`); }
    } else if (a.type==='calc') {
      for (const g of a.goals) {
        await p.evaluate(({root, sol})=>{ for (const [id,v] of Object.entries(sol)) { const inp=document.querySelector(`${root} [data-s="${id}"]`); if(inp.type==='checkbox') inp.checked=!!v; else inp.value=v; inp.dispatchEvent(new Event('input',{bubbles:true})); } }, {root, sol:g.sol});
      }
    } else if (a.type==='query') {
      for (const g of a.goals) {
        const s = g.sol;
        if (s.cols==='*' || Array.isArray(s.cols)) { await p.click(`${root} .q-cols [data-c="*"]`); if (Array.isArray(s.cols)) for (const c of s.cols) await p.click(`${root} .q-cols [data-c="${c}"]`); }
        if ('wf' in s) await p.selectOption(`${root} .q-wf`, s.wf ? { label: s.wf } : { index: 0 });
        if (s.wf) { await p.selectOption(`${root} .q-wo`, { label: s.wo }); await p.selectOption(`${root} .q-wv`, { label: String(T(s.wv)) }); }
        if (s.ob) { await p.selectOption(`${root} .q-ob`, { label: s.ob }); await p.selectOption(`${root} .q-od`, s.od); }
        await p.click(`${root} .q-run`);
      }

    } else if (a.type==='label') {
      for (let k=0;k<a.labels.length;k++){
        const lab = a.labels[k]; const tos=[].concat(lab.to);
        for (const sid of tos) { const chip = await p.$(`${root} .lb-chip[data-l="${k}"]`); if(!chip) break; const spot = await p.$(`${root} .lb-spot[data-s="${sid}"]:not(.ok)`); if(!spot) continue; await chip.click(); await spot.click(); if(!(await p.$(`${root} .lb-chip[data-l="${k}"]`))) break; }
      }
    } else if (a.type==='robot') {
      for (const L of a.levels) {
        for (const k of L.sol.prog) await p.click(`${root} .rb-b[data-k="${k}"]`);
        if (L.reps && L.reps.length>1) await p.selectOption(`${root} .rb-rs`, String(L.sol.rep));
        await p.click(`${root} .rb-run`); await p.waitForFunction(r=>{const b=document.querySelector(r+' .rb-run'); return !b || !b.disabled;}, root, {timeout:10000}); await p.waitForTimeout(30);
        const nx = await p.$(`${root} .rb-next`); if (nx) await nx.click();
      }
    } else if (a.type==='logic') {
      for (const C of a.ch) {
        if (C.need==='on') { if (C.gate==='NOT') await p.click(`${root} [data-sw="A"]`), await p.click(`${root} [data-sw="A"]`); else { await p.click(`${root} [data-sw="A"]`); await p.click(`${root} [data-sw="B"]`); } }
        else if (C.need==='all') { await p.click(`${root} [data-sw="A"]`); await p.click(`${root} [data-sw="B"]`); await p.click(`${root} [data-sw="A"]`); await p.click(`${root} [data-sw="B"]`); }
        else if (C.pick) { const want = ['AND','OR','XOR'].find(g => [[0,0],[0,1],[1,0],[1,1]].every((r,i)=> (g==='AND'?r[0]&r[1]:g==='OR'?r[0]|r[1]:r[0]^r[1])===C.target[i])); for (let g=0; g<4; g++){ const cur = await p.textContent(`${root} .lg-gate text`); if (cur.trim()===want) break; await p.click(`${root} .lg-gate`);} await p.click(`${root} .lg-test`); }
      }
    } else if (a.type==='pixels') {
      for (let i=0;i<(a.minPaint||8);i++) await p.click(`${root} .px[data-p="${i}"]`);
      const cells=[]; a.secret.forEach((r,ri)=>[...r].forEach((c,ci)=>{ if(c==='1') cells.push(ri*8+ci); }));
      for (const c of cells) await p.click(`${root} .px[data-p="${c}"]`);
    } else if (a.type==='packet') {
      const N=a.edges; const down=(a.down||[]).map(e=>e.join('|'));
      const bfs=(from,to)=>{ const q=[[from]]; const seen=new Set([from]); while(q.length){ const path=q.shift(); const x=path[path.length-1]; if(x===to) return path; for(const [u,v] of N){ const y=u===x?v:v===x?u:null; if(!y||seen.has(y)||down.includes(u+'|'+v)||down.includes(v+'|'+u)) continue; seen.add(y); q.push(path.concat(y)); } } };
      if (a.dns) for (const n of bfs(a.from,a.dns).slice(1)) await p.$eval(`${root} .pk-n[data-n="${n}"]`, e=>e.dispatchEvent(new MouseEvent('click',{bubbles:true})));
      for (const n of bfs(a.from,a.to).slice(1)) await p.$eval(`${root} .pk-n[data-n="${n}"]`, e=>e.dispatchEvent(new MouseEvent('click',{bubbles:true})));
      if (a.parts) for (let i=0;i<a.parts.length;i++) await p.click(`${root} .pk-p[data-i="${i}"]`);
    } else if (a.type==='flags') {
      for (let i=0;i<a.parts.length;i++) if (a.parts[i].flag) await p.click(`${root} .fl-p[data-f="${i}"]`);
    } else if (a.type==='type') {
      for (const q of a.qs) { const ans=[].concat(q.ans||[]).find(x=>typeof x==='string') || T(q.show); await p.fill(`${root} .ty-in`, ans); await p.press(`${root} .ty-in`, 'Enter'); await p.waitForTimeout(20); }
    } else if (a.type==='fill') {
      for (let ti=0; ti<a.tasks.length; ti++) { const tk=a.tasks[ti]; const ins = await p.$$(`${root} .fl-in`); for (let k=0;k<ins.length;k++){ const acc=[].concat(tk.ans[k]); const v=acc.find(x=>typeof x==='string') || 'moo'; await ins[k].fill(v); } await p.click(`${root} .fi-run`); const nx = await p.$(`${root} .fi-next`); if (nx) await nx.click(); }
    } else if (a.type==='chain') {
      await p.fill(`${root} textarea[data-i="0"]`, 'Ana pays Bruno 500 coins');
      for (const i of [0,1,2]) await p.click(`${root} [data-m="${i}"]`);
    }
  }
  for (const id of mods) {
    if (process.env.TQ_V) console.log('MOD', id);
    await p.evaluate(id=>location.hash='m-'+id, id); await p.waitForTimeout(120);
    const m = await p.evaluate(id=>JSON.parse(JSON.stringify(window.__TQ.MODS.find(x=>x.m.id===id).m)), id);
    const T = x => Array.isArray(x) ? x[li] : x;
    // watch step opens first, then lesson cards
    if (!(await p.$('.tv'))) throw new Error('No TechQuest TV player on '+id);
    await p.click('.tl');
    for (let i=0;i<m.lesson.length;i++){
      if (m.lesson[i].try) { await solve('.try-b', m.lesson[i].try); await p.waitForTimeout(40); if (!(await p.$('.try.done'))) { report.push(`${id} lesson try ${i} (${m.lesson[i].try.type}) NOT completed`); await p.screenshot({path: require('path').join(__dirname, `fail_${id}_try.png`), fullPage:true}); } }
      if (i < m.lesson.length-1) await p.click('.nx');
    }
    if (!(await p.$('.go2'))) { await p.screenshot({path: require('path').join(__dirname, `fail_${id}_nogo2.png`), fullPage:true}); throw new Error('no .go2 on '+id+' card '+(await p.textContent('.pg'))); }
    await p.click('.go2');
    await p.waitForTimeout(100);
    const acts = m.act ? (Array.isArray(m.act)?m.act:[m.act]) : [];
    for (let ai=0; ai<acts.length; ai++) {
      const a = acts[ai]; const root = `[data-a="${ai}"]`;
      await solve(root, a);
      await p.waitForTimeout(60);
      const done = await p.$(`${root} .donemsg .fb`);
      if (!done) { report.push(`${id} act ${ai} (${a.type}) NOT completed`); await p.screenshot({path: require('path').join(__dirname, `fail_${id}_${ai}.png`), fullPage:true}); }
    }
    // quiz
    if (acts.length) await p.click('.tq');
    const qs = m.tq ? m.quiz.slice(0,2).concat(m.tq, m.quiz.slice(2)) : m.quiz;
    for (let q=0;q<qs.length;q++){ if (qs[q].ty==='type') { const ans=[].concat(qs[q].ans).find(x=>typeof x==='string'); await p.fill('.tq-in', ans); await p.press('.tq-in','Enter'); } else await p.click(`.opts button[data-k="${qs[q].a}"]`); await p.click('.fbx .nx'); }
    const res = await p.textContent('.result');
    if (!new RegExp(qs.length + " / " + qs.length).test(res)) report.push(`${id} quiz result unexpected: ${res.slice(0,80)}`);
  }
  // arcade: every game must load and be winnable (skipped when a module list is given)
  if (!process.argv[3]) {
    const gids = await p.evaluate(()=>window.GAME.GAMES.filter(g=>g.mod).map(g=>g.id));
    for (const gid of gids) {
      await p.evaluate(g=>location.hash='play-'+g, gid); await p.waitForTimeout(120);
      const a = await p.evaluate(g=>JSON.parse(JSON.stringify(window.GAME.cfgFor(window.__TQ, g))), gid);
      if (!(await p.$('.game-stage .body'))) { report.push(`arcade ${gid} did not open`); continue; }
      await solve('.game-stage', a); await p.waitForTimeout(80);
      if (!(await p.$('.game-stage .donemsg .fb'))) { report.push(`arcade ${gid} (${a.type}) NOT completed`); await p.screenshot({path: require('path').join(__dirname, `fail_arcade_${gid}.png`), fullPage:true}); }
    }
    const ar = await p.evaluate(()=>Object.keys(window.__TQ.S.arcade||{}).length);
    if (ar !== gids.length) report.push(`arcade wins ${ar}/${gids.length}`);
  }
  // final
  await p.evaluate(()=>location.hash='final'); await p.waitForTimeout(100);
  await p.click('.sf');
  // answer correctly: in test mode (__TQFAST) the app marks the right option with data-ok
  for (let q=0;q<15;q++){ if (await p.$('.opts button[data-ok]')) await p.click('.opts button[data-ok]'); else { await p.fill('.tq-in', 'x'); await p.click('.tq-f button'); } await p.click('.fbx .nx'); }
  await p.click('[data-go="certificate"]'); await p.waitForTimeout(200);
  // v9.8: the certificate also needs mastery (day 1/3/10 reviews), every lab and 80% on a full A+ exam
  if (await p.$('.cert')) report.push('certificate shown before mastery, labs and exam');
  if ((await p.$$('.cert-req li')).length !== 4) report.push('certificate checklist missing');
  await p.evaluate(()=>{ const A=window.__TQ.api,S=A.S; A.MODS.forEach(x=>{ S.rev[x.m.id]={s:3,due:9e15,last:Date.now(),n:3}; }); S.lab=S.lab||{}; Object.keys(window.V9.LABS).forEach(k=>S.lab[k]=1); S.exams=(S.exams||[]).concat([{c:'c1',n:90,r:80,s:811,d:'2026-12-01'}]); });
  await p.evaluate(()=>location.hash='home'); await p.waitForTimeout(100); await p.evaluate(()=>location.hash='certificate'); await p.waitForTimeout(200);
  const cert = await p.$('.cert'); if(!cert) report.push('certificate not shown');
  await p.screenshot({path: require('path').join(__dirname, `cert_${LANG}.png`), fullPage:true});
  await p.evaluate(()=>location.hash='home'); await p.waitForTimeout(150);
  await p.screenshot({path: require('path').join(__dirname, `home_${LANG}.png`), fullPage:true});
  const st = await p.evaluate(()=>window.__TQ.S);
  console.log(LANG, 'xp', st.xp, 'done', Object.keys(st.done).length, 'final', JSON.stringify(st.final));
  console.log('REPORT', report.length ? report.join('\n') : 'all good');
  if (report.length || errs.length) process.exitCode = 1;
  console.log('ERRORS', errs);
  await b.close();
})();
