/* TechQuest widget: Create a Windows workgroup and share a folder */
(function () {
  const L = {
    inst: ["A small accounting office has 3 Windows PCs and no server. Connect them in a workgroup called OFFICE so they can share files. Switch between the PCs with the tabs.", "Um pequeno escritório de contabilidade tem 3 PCs com Windows e nenhum servidor. Junte todos num grupo de trabalho chamado OFFICE para compartilhar arquivos. Troque de PC pelas abas.", "Una pequeña oficina contable tiene 3 PCs con Windows y ningún servidor. Únelas en un grupo de trabajo llamado OFFICE para compartir archivos. Cambia de PC con las pestañas."],
    m: [
      ["Rename YOUR PC to a friendly name (no spaces, up to 15 characters, e.g. ANA-PC)", "Renomeie o SEU PC com um nome amigável (sem espaços, até 15 caracteres, ex: ANA-PC)", "Cambia el nombre de TU PC a uno amigable (sin espacios, hasta 15 caracteres, ej: ANA-PC)"],
      ["Put all 3 PCs in the same workgroup: OFFICE (Apply & restart each one)", "Coloque os 3 PCs no mesmo grupo de trabalho: OFFICE (Aplicar e reiniciar em cada um)", "Pon las 3 PCs en el mismo grupo de trabajo: OFFICE (Aplicar y reiniciar en cada una)"],
      ["On every PC: network profile Private + Network discovery ON + File sharing ON", "Em todos os PCs: perfil de rede Privada + Descoberta de rede LIGADA + Compartilhamento LIGADO", "En todas las PCs: perfil de red Privada + Detección de redes ACTIVADA + Uso compartido ACTIVADO"],
      ["Share the Reports folder on YOUR PC with Read-only permission", "Compartilhe a pasta Reports no SEU PC com permissão somente Leitura", "Comparte la carpeta Reports en TU PC con permiso de solo Lectura"],
      ["On Bruno's PC, open Network and see all 3 computers", "No PC do Bruno, abra Rede e veja os 3 computadores", "En la PC de Bruno, abre Red y mira las 3 computadoras"],
      ["On Bruno's PC, open \\\\YOUR-PC-NAME\\Reports in File Explorer", "No PC do Bruno, abra \\\\NOME-DO-SEU-PC\\Reports no Explorador", "En la PC de Bruno, abre \\\\NOMBRE-DE-TU-PC\\Reports en el Explorador"],
    ],
    pcs: [["💻 Your PC", "💻 Seu PC", "💻 Tu PC"], ["🖥️ Bruno's PC", "🖥️ PC do Bruno", "🖥️ PC de Bruno"], ["🖥️ Caio's PC", "🖥️ PC do Caio", "🖥️ PC de Caio"]],
    sys: ["⚙️ Settings › System › About", "⚙️ Configurações › Sistema › Sobre", "⚙️ Configuración › Sistema › Información"],
    name: ["Computer name", "Nome do computador", "Nombre del equipo"], wg: ["Workgroup", "Grupo de trabalho", "Grupo de trabajo"],
    prof: ["Network profile", "Perfil de rede", "Perfil de red"], pub: ["Public", "Pública", "Pública"], priv: ["Private", "Privada", "Privada"],
    disc: ["Network discovery", "Descoberta de rede", "Detección de redes"], share: ["File and printer sharing", "Compartilhamento de arquivos e impressoras", "Uso compartido de archivos e impresoras"],
    apply: ["Apply & restart", "Aplicar e reiniciar", "Aplicar y reiniciar"], restarting: ["Restarting…", "Reiniciando…", "Reiniciando…"],
    applied: ["Saved. The PC restarted with the new settings.", "Salvo. O PC reiniciou com as novas configurações.", "Guardado. La PC se reinició con la nueva configuración."],
    badName: ["Computer names: 1–15 characters, only letters, numbers and hyphens (-), not only numbers.", "Nomes de computador: 1–15 caracteres, só letras, números e hífen (-), não só números.", "Nombres de equipo: 1–15 caracteres, solo letras, números y guiones (-), no solo números."],
    dupName: ["Another PC already uses that name. Every computer needs a unique name!", "Outro PC já usa esse nome. Cada computador precisa de um nome único!", "Otra PC ya usa ese nombre. ¡Cada equipo necesita un nombre único!"],
    badWg: ["Workgroup names: letters, numbers and hyphens, up to 15 characters.", "Nomes de grupo: letras, números e hífen, até 15 caracteres.", "Nombres de grupo: letras, números y guiones, hasta 15 caracteres."],
    pubTip: ["Public hides this PC from others, which is safest for cafés and airports. Use Private only on your trusted home network.", "Pública esconde este PC dos outros, o mais seguro em cafés e aeroportos. Use Privada só na sua rede de casa confiável.", "Pública oculta esta PC de los demás, lo más seguro en cafés y aeropuertos. Usa Privada solo en tu red de casa de confianza."],
    folder: ["Reports folder › Properties › Sharing", "Pasta Reports › Propriedades › Compartilhamento", "Carpeta Reports › Propiedades › Compartir"],
    shareOn: ["Share this folder", "Compartilhar esta pasta", "Compartir esta carpeta"], perm: ["Permission for Everyone", "Permissão para Todos", "Permiso para Todos"],
    read: ["Read", "Leitura", "Lectura"], rw: ["Read / Write", "Leitura / Gravação", "Lectura / Escritura"],
    rwTip: ["With Read/Write anyone on the network could change or delete the monthly reports. Give the least access needed: Read.", "Com Leitura/Gravação qualquer um na rede poderia mudar ou apagar os relatórios do mês. Dê o mínimo de acesso: Leitura.", "Con Lectura/Escritura cualquiera en la red podría cambiar o borrar los informes del mes. Da el mínimo acceso: Lectura."],
    sharePath: ["Network path", "Caminho de rede", "Ruta de red"],
    explorer: ["📂 File Explorer", "📂 Explorador de Arquivos", "📂 Explorador de archivos"], network: ["🌐 Network", "🌐 Rede", "🌐 Red"], open: ["Open", "Abrir", "Abrir"],
    netEmpty: ["Only computers in the same workgroup, with a Private network and Network discovery ON, show up here.", "Só aparecem aqui computadores do mesmo grupo de trabalho, com rede Privada e Descoberta de rede LIGADA.", "Aquí solo aparecen equipos del mismo grupo de trabajo, con red Privada y Detección de redes ACTIVADA."],
    noDisc: ["Network discovery is turned off on this PC. Turn it on in its settings.", "A descoberta de rede está desligada neste PC. Ligue nas configurações.", "La detección de redes está desactivada en esta PC. Actívala en su configuración."],
    notFound: ["Windows can't access this path. Check the computer name, the share name, and that file sharing is ON.", "O Windows não consegue acessar esse caminho. Confira o nome do computador, o nome do compartilhamento e se o compartilhamento está LIGADO.", "Windows no puede acceder a esta ruta. Revisa el nombre del equipo, el del recurso y que el uso compartido esté ACTIVADO."],
    readonly: ["(Read-only: Bruno can open but not delete your files 👍)", "(Somente leitura: o Bruno abre, mas não apaga seus arquivos 👍)", "(Solo lectura: Bruno puede abrir pero no borrar tus archivos 👍)"],
    me: ["(this PC)", "(este PC)", "(este equipo)"],
    allDone: ["Workgroup ready: the office PCs can share files.", "Grupo de trabalho pronto: os PCs do escritório podem compartilhar arquivos.", "Grupo de trabajo listo: las PCs de la oficina pueden compartir archivos."],
  };
  const DEF = ['DESKTOP-7F3K2QA', 'DESKTOP-BRUNO1', 'DESKTOP-CAIO22'];

  function workgroup(el, a, ctx) {
    const { t, esc } = ctx;
    const mk = (name, wg, prof, disc, share) => ({ name, wg, prof, disc, share });
    const applied = [mk(DEF[0], 'WORKGROUP', 'pub', false, false), mk(DEF[1], 'HOME', 'pub', false, false), mk(DEF[2], 'WORKGROUP', 'priv', true, true)];
    const form = applied.map(x => Object.assign({}, x));
    const S = { tab: 0, restarting: -1, shared: false, perm: 'read', sawNet: false, opened: false, path: '', netShown: false, exMsg: '', files: false };
    const visible = (from, to) => applied[from].wg === applied[to].wg && [from, to].every(i => applied[i].prof === 'priv' && applied[i].disc);
    const done = () => [applied[0].name !== DEF[0], applied.every(x => x.wg === 'OFFICE'), applied.every(x => x.prof === 'priv' && x.disc && x.share), S.shared && S.perm === 'read', S.sawNet, S.opened];
    let fired = false;
    el.innerHTML = `<p class="inst">${t(L.inst)}</p><ul class="missions"></ul><div class="pctabs"></div><div class="pcview"></div>`;
    const $ = s => el.querySelector(s);
    function missions() {
      const d = done(); const cur = d.indexOf(false);
      $('.missions').innerHTML = L.m.map((m, i) => `<li class="${d[i] ? 'ok' : i === cur ? 'cur' : ''}"><span class="ck">${d[i] ? '✅' : i === cur ? '👉' : '⬜'}</span><span>${esc(t(m))}</span></li>`).join('');
      if (cur < 0 && !fired) { fired = true; ctx.toast(t(L.allDone)); ctx.done(); }
    }
    function settings(i) {
      const f = form[i];
      if (S.restarting === i) return `<div class="win"><div class="wt">${t(L.sys)}</div><div class="wb" style="text-align:center;padding:40px"><div style="font-size:2rem" class="blink">⏳</div><b>${t(L.restarting)}</b></div></div>`;
      return `<div class="win"><div class="wt"><span>${t(L.sys)}</span><span class="mono">${esc(applied[i].name)}</span></div><div class="wb">
        <div class="field"><label>${t(L.name)}</label><input class="f-name mono" value="${esc(f.name)}" maxlength="20" autocomplete="off"></div>
        <div class="field"><label>${t(L.wg)}</label><input class="f-wg mono" value="${esc(f.wg)}" maxlength="20" autocomplete="off"></div>
        <div class="field"><label>${t(L.prof)}</label><div class="seg f-prof"><button data-v="pub" class="${f.prof === 'pub' ? 'on' : ''}">🔒 ${t(L.pub)}</button><button data-v="priv" class="${f.prof === 'priv' ? 'on' : ''}">🏠 ${t(L.priv)}</button></div><small>${t(L.pubTip)}</small></div>
        <p><span class="sw f-disc ${f.disc ? 'on' : ''}"><i></i>${t(L.disc)}</span></p><p><span class="sw f-share ${f.share ? 'on' : ''}"><i></i>${t(L.share)}</span></p>
        <button class="btn small f-apply">🔄 ${t(L.apply)}</button><div class="fm"></div></div></div>`;
    }
    function sharePane() {
      return `<div class="win"><div class="wt">${t(L.folder)}</div><div class="wb"><p><span class="sw sh-on ${S.shared ? 'on' : ''}"><i></i>${t(L.shareOn)}</span></p>${S.shared ? `<div class="field"><label>${t(L.perm)}</label><div class="seg sh-perm"><button data-v="read" class="${S.perm === 'read' ? 'on' : ''}">👀 ${t(L.read)}</button><button data-v="rw" class="${S.perm === 'rw' ? 'on' : ''}">✏️ ${t(L.rw)}</button></div></div>${S.perm === 'rw' ? `<div class="fb bad">${t(L.rwTip)}</div>` : ''}<p>${t(L.sharePath)}: <code>\\\\${esc(applied[0].name)}\\Reports</code></p>` : ''}<div class="filelist"><div><b>📄</b>math.docx</div><div><b>📊</b>science.pptx</div><div><b>🖼️</b>map.png</div></div></div></div>`;
    }
    function explorer() {
      let body = '';
      if (S.netShown) {
        if (!(applied[1].prof === 'priv' && applied[1].disc)) body = `<div class="fb bad">${t(L.noDisc)}</div>`;
        else { const list = [0, 1, 2].filter(j => j === 1 || visible(1, j)); body = `<div class="filelist">${list.map(j => `<div><b>🖥️</b><span class="mono">${esc(applied[j].name)}</span>${j === 1 ? `<br><small>${t(L.me)}</small>` : ''}</div>`).join('')}</div>${list.length < 3 ? `<p style="color:var(--muted)">💡 ${t(L.netEmpty)}</p>` : ''}`; }
      }
      if (S.exMsg) body += S.exMsg;
      return `<div class="win"><div class="wt">${t(L.explorer)}</div><div class="wb"><div class="row" style="margin-bottom:10px"><button class="btn small ghost ex-net">${t(L.network)}</button></div><div class="row"><input class="ex-path mono search" style="margin:0;flex:1" placeholder="\\\\PC-NAME\\Reports" value="${esc(S.path)}" autocomplete="off" spellcheck="false"><button class="btn small ex-go">${t(L.open)}</button></div><div style="margin-top:10px">${body}</div></div></div>`;
    }
    function draw() {
      $('.pctabs').innerHTML = L.pcs.map((p, i) => `<button data-i="${i}" class="${S.tab === i ? 'on' : ''}">${t(p)} <span class="mono" style="font-size:.75rem;color:var(--muted)">${esc(applied[i].name)}</span></button>`).join('');
      $('.pctabs').querySelectorAll('button').forEach(b => b.onclick = () => { S.tab = +b.dataset.i; draw(); });
      const i = S.tab;
      $('.pcview').innerHTML = `<div class="cols2"><div>${settings(i)}</div><div>${i === 0 ? sharePane() : i === 1 ? explorer() : `<div class="win"><div class="wt">🖥️</div><div class="wb"><p>${esc(t(L.pcs[2]))}</p></div></div>`}</div></div>`;
      bind(i); missions();
    }
    function bind(i) {
      const v = $('.pcview'); const f = form[i];
      const nm = v.querySelector('.f-name'); if (!nm) { bindRight(); return; }
      nm.oninput = () => f.name = nm.value.trim().toUpperCase();
      const wg = v.querySelector('.f-wg'); wg.oninput = () => f.wg = wg.value.trim().toUpperCase();
      v.querySelectorAll('.f-prof button').forEach(b => b.onclick = () => { f.prof = b.dataset.v; draw(); });
      v.querySelector('.f-disc').onclick = () => { f.disc = !f.disc; draw(); };
      v.querySelector('.f-share').onclick = () => { f.share = !f.share; draw(); };
      v.querySelector('.f-apply').onclick = () => {
        const fm = v.querySelector('.fm');
        if (!/^[A-Z0-9-]{1,15}$/.test(f.name) || /^\d+$/.test(f.name)) { fm.innerHTML = `<div class="fb bad">${t(L.badName)}</div>`; return; }
        if (applied.some((x, j) => j !== i && x.name === f.name)) { fm.innerHTML = `<div class="fb bad">${t(L.dupName)}</div>`; return; }
        if (!/^[A-Z0-9-]{1,15}$/.test(f.wg)) { fm.innerHTML = `<div class="fb bad">${t(L.badWg)}</div>`; return; }
        S.restarting = i; draw();
        setTimeout(() => { if (!document.body.contains(el)) return; Object.assign(applied[i], f); S.restarting = -1; S.netShown = false; draw(); ctx.toast(t(L.applied)); }, 1100);
      };
      bindRight();
    }
    function bindRight() {
      const v = $('.pcview');
      const so = v.querySelector('.sh-on'); if (so) so.onclick = () => { S.shared = !S.shared; draw(); };
      v.querySelectorAll('.sh-perm button').forEach(b => b.onclick = () => { S.perm = b.dataset.v; draw(); });
      const en = v.querySelector('.ex-net'); if (en) en.onclick = () => { S.netShown = true; S.exMsg = ''; if (applied[1].prof === 'priv' && applied[1].disc && [0, 2].every(j => visible(1, j))) S.sawNet = true; draw(); };
      const go = v.querySelector('.ex-go'), p = v.querySelector('.ex-path');
      if (go) {
        const open = () => {
          S.path = p.value.trim(); S.netShown = false;
          const m = /^\\\\([^\\]+)\\([^\\]+)\\?$/.exec(S.path);
          const ok = m && m[1].toUpperCase() === applied[0].name && m[2].toLowerCase() === 'reports' && S.shared && applied[0].share && applied[1].share && applied[0].prof === 'priv';
          if (ok) { S.opened = true; S.exMsg = `<div class="filelist"><div><b>📄</b>math.docx</div><div><b>📊</b>science.pptx</div><div><b>🖼️</b>map.png</div></div>${S.perm === 'read' ? `<p style="color:var(--muted)">${t(L.readonly)}</p>` : ''}`; }
          else S.exMsg = `<div class="fb bad">${t(L.notFound)}</div>`;
          draw();
        };
        go.onclick = open; p.onkeydown = e => { if (e.key === 'Enter') open(); };
      }
    }
    draw();
  }
  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { workgroup: L });
  window.WIDGETS = Object.assign(window.WIDGETS || {}, { workgroup });
})();
