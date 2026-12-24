/* Beta 1.2: your data, on your device.
   1) Progress backup FILE (download a .json, restore it on another browser or after clearing data).
   2) Certificate ID + check code, with an offline "verify" page. It is honest about what it proves: the check runs on this
      device only and shows that name, ID and date belong together as TechQuest printed them. It is not an online registry.
   3) Private "this was confusing" notes per lesson: saved only in this browser, exportable as a text file, never sent anywhere. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9 = window.V9 || {};
  const KEY = 'techquest-v1';
  const L = {
    bkT: TL(`Backup file|Arquivo de backup|Archivo de respaldo`),
    bkTxt: TL(`Save all your progress as a file, then restore it on another phone or computer, or after clearing the browser. The file stays with you; nothing is uploaded.|Salve todo o seu progresso num arquivo e restaure em outro celular ou computador, ou depois de limpar o navegador. O arquivo fica com você; nada é enviado.|Guarda todo tu progreso en un archivo y restáuralo en otro teléfono o computadora, o después de borrar el navegador. El archivo se queda contigo; no se sube nada.`),
    dl: TL(`Download backup|Baixar backup|Descargar respaldo`), rs: TL(`Restore from file|Restaurar de arquivo|Restaurar desde archivo`),
    bad: TL(`That file isn't a TechQuest backup.|Esse arquivo não é um backup do TechQuest.|Ese archivo no es un respaldo de TechQuest.`),
    ask: TL(`Replace the progress on this device with the backup?|Substituir o progresso deste aparelho pelo backup?|¿Reemplazar el progreso de este dispositivo con el respaldo?`),
    yes: TL(`Yes, restore|Sim, restaurar|Sí, restaurar`), no: TL(`Cancel|Cancelar|Cancelar`),
    from: TL(`Backup from|Backup de|Respaldo del`), lessons: TL(`lessons done|lições feitas|lecciones hechas`),
    saved: TL(`Backup downloaded. Keep it somewhere safe, like your email or cloud drive.|Backup baixado. Guarde num lugar seguro, como seu e-mail ou nuvem.|Respaldo descargado. Guárdalo en un lugar seguro, como tu correo o tu nube.`),
    dlFail: TL(`This view can't save files. Open TechQuest in your browser or the installed app to download it.|Esta tela não consegue salvar arquivos. Abra o TechQuest no navegador ou no app instalado para baixar.|Esta vista no puede guardar archivos. Abre TechQuest en tu navegador o en la app instalada para descargarlo.`),
    fbT: TL(`Your lesson feedback|Seu feedback das lições|Tus comentarios de las lecciones`),
    fbTxt: TL(`Notes you left with "This was confusing". They are stored only on this device and never sent anywhere.|Notas que você deixou em "Isto ficou confuso". Ficam só neste aparelho e nunca são enviadas.|Notas que dejaste con "Esto fue confuso". Se guardan solo en este dispositivo y nunca se envían.`),
    fbNone: TL(`No notes yet.|Nenhuma nota ainda.|Aún no hay notas.`), fbDl: TL(`Download notes (.txt)|Baixar notas (.txt)|Descargar notas (.txt)`), fbClr: TL(`Delete all notes|Apagar todas as notas|Borrar todas las notas`), fbSure: TL(`Tap again to delete|Toque de novo para apagar|Toca otra vez para borrar`),
    rp: TL(`Report a problem|Relatar um problema|Reportar un problema`), rpBtn: TL(`Report a problem or suggest an idea|Relatar um problema ou sugerir uma ideia|Reportar un problema o sugerir una idea`), rpIdea: TL(`Suggest an idea|Sugerir uma ideia|Sugerir una idea`), rpIdeaSubj: TL(`suggestion|sugestão|sugerencia`),
    rpType: TL(`What is it?|O que é?|¿Qué es?`), rpWrite: TL(`Describe it in a few lines|Descreva em poucas linhas|Descríbelo en pocas líneas`), rpAuto: TL(`Added automatically (no personal data)|Incluído automaticamente (sem dados pessoais)|Agregado automáticamente (sin datos personales)`),
    rpEmail: TL(`Send by email|Enviar por e-mail|Enviar por correo`), rpShare: TL(`Share…|Compartilhar…|Compartir…`), rpCopy: TL(`Copy text|Copiar texto|Copiar texto`), rpCopied: TL(`Copied. Paste it in a message to the TechQuest team.|Copiado. Cole numa mensagem para a equipe do TechQuest.|Copiado. Pégalo en un mensaje al equipo de TechQuest.`), rpClose: TL(`Close|Fechar|Cerrar`), rpNoMail: TL(`Email reporting isn't set up yet: share or copy the report and send it to the person who gave you TechQuest.|O envio por e-mail ainda não foi configurado: compartilhe ou copie o relato e mande para quem te indicou o TechQuest.|El envío por correo aún no está configurado: comparte o copia el reporte y envíalo a quien te recomendó TechQuest.`), rpMail: TL(`Email these notes to the TechQuest team|Enviar estas notas por e-mail à equipe do TechQuest|Enviar estas notas por correo al equipo de TechQuest`),
    rpTxt: TL(`Opens your email app with a draft you can read and edit. Nothing is sent until you press Send. Please don't include passwords or other people's personal data.|Abre o seu app de e-mail com um rascunho que você pode ler e editar. Nada é enviado até você apertar Enviar. Não inclua senhas nem dados pessoais de outras pessoas.|Abre tu app de correo con un borrador que puedes leer y editar. No se envía nada hasta que pulses Enviar. No incluyas contraseñas ni datos personales de otras personas.`),
    rpSubj: TL(`problem report|relato de problema|reporte de problema`), rpDesc: TL(`What happened? What did you expect? (Write below)|O que aconteceu? O que você esperava? (Escreva abaixo)|¿Qué pasó? ¿Qué esperabas? (Escribe abajo)`),
    rpPage: TL(`Page|Página|Página`), rpLang: TL(`Language|Idioma|Idioma`), rpDev: TL(`Device|Aparelho|Dispositivo`),
    conf: TL(`This was confusing|Isto ficou confuso|Esto fue confuso`), what: TL(`What was confusing?|O que ficou confuso?|¿Qué fue confuso?`),
    kinds: { exp: TL(`The explanation|A explicação|La explicación`), act: TL(`An activity|Uma atividade|Una actividad`), quiz: TL(`A quiz question|Uma pergunta do quiz|Una pregunta del quiz`), vid: TL(`The video|O vídeo|El video`), lang: TL(`The wording or translation|O texto ou a tradução|La redacción o la traducción`), other: TL(`Something else|Outra coisa|Otra cosa`) },
    note: TL(`Optional: what tripped you up? (stays on this device)|Opcional: o que te confundiu? (fica neste aparelho)|Opcional: ¿qué te confundió? (se queda en este dispositivo)`), keep: TL(`Save note|Salvar nota|Guardar nota`),
    thx: TL(`Saved on this device only. You'll find it in Settings → Your lesson feedback, ready to download and share if you choose.|Salvo só neste aparelho. Ela fica em Configurações → Seu feedback das lições, pronta para baixar e compartilhar se você quiser.|Guardado solo en este dispositivo. Está en Ajustes → Tus comentarios de las lecciones, lista para descargar y compartir si quieres.`),
    noted: TL(`notes on this lesson|notas nesta lição|notas en esta lección`),
    idL: TL(`Certificate ID|ID do certificado|ID del certificado`), codeL: TL(`Check code|Código de conferência|Código de verificación`), issued: TL(`Issued|Emitido em|Emitido el`),
    vT: TL(`Check a TechQuest certificate|Conferir um certificado do TechQuest|Verificar un certificado de TechQuest`),
    vTxt: TL(`Type the details printed on the certificate. The check runs only on this device: it confirms the name, ID, date and check code belong together as TechQuest printed them, so nothing was typed in wrong or edited. TechQuest has no accounts or server, so it can't prove who earned the certificate. Ask the person to show you the app or their final exam score if you need more.|Digite os dados impressos no certificado. A conferência roda só neste aparelho: confirma que nome, ID, data e código combinam como o TechQuest imprimiu, ou seja, nada foi digitado errado ou editado. O TechQuest não tem contas nem servidor, então não prova quem conquistou o certificado. Se precisar de mais, peça para a pessoa mostrar o app ou a nota do exame final.|Escribe los datos impresos en el certificado. La verificación se hace solo en este dispositivo: confirma que nombre, ID, fecha y código coinciden como TechQuest los imprimió, es decir, que nada se escribió mal ni se editó. TechQuest no tiene cuentas ni servidor, así que no puede probar quién obtuvo el certificado. Si necesitas más, pide a la persona que te muestre la app o su nota del examen final.`),
    vName: TL(`Name on the certificate|Nome no certificado|Nombre en el certificado`), vDate: TL(`Issue date (YYYY-MM-DD)|Data de emissão (AAAA-MM-DD)|Fecha de emisión (AAAA-MM-DD)`), vGo: TL(`Check|Conferir|Verificar`),
    vOk: TL(`Match. These details are consistent with a certificate printed by TechQuest. Remember: this is an offline consistency check, not an online registry.|Confere. Esses dados são consistentes com um certificado impresso pelo TechQuest. Lembre: é uma conferência offline de consistência, não um registro online.|Coincide. Estos datos son coherentes con un certificado impreso por TechQuest. Recuerda: es una verificación de coherencia sin conexión, no un registro en línea.`),
    vBad: TL(`No match. Check each field for typos (the name must be exactly as printed). If it still doesn't match, the certificate may have been edited.|Não confere. Revise cada campo (o nome precisa estar exatamente como impresso). Se continuar sem conferir, o certificado pode ter sido editado.|No coincide. Revisa cada campo (el nombre debe estar exactamente como está impreso). Si sigue sin coincidir, el certificado pudo haber sido editado.`),
    vLink: TL(`How to check this certificate|Como conferir este certificado|Cómo verificar este certificado`), vHow: TL(`Open TechQuest → Certificate → "Check a certificate" and type the name, ID, date and check code. The check works offline.|Abra o TechQuest → Certificado → "Conferir um certificado" e digite nome, ID, data e código. Funciona offline.|Abre TechQuest → Certificado → "Verificar un certificado" y escribe nombre, ID, fecha y código. Funciona sin conexión.`),
    vOpen: TL(`Check a certificate|Conferir um certificado|Verificar un certificado`),
  };
  const t = (A, x) => A.t(x);
  const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
  // Inside the Claude artifact viewer, plain downloads are blocked, so use its downloads capability when it is there.
  let DL = null; try { if (window.claude && typeof window.claude.use === 'function') window.claude.use('downloads').then(d => { DL = d; }).catch(() => {}); } catch (e) {}
  async function saveFile(name, text, type) {
    if (DL) { try { await DL.save({ filename: name, data: text }); return 'saved'; } catch (e) { return e && e.code === 'declined' ? 'declined' : 'failed'; } }
    const blob = new Blob([text], { type: type || 'application/json' }); const url = URL.createObjectURL(blob);
    const a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 4000); return 'saved';
  }

  // ---------- 1) backup file
  // Contact for "Report a problem" / "Email these notes". Leave empty to hide both buttons.
  const CONTACT = '', APPV = 'Beta 1.4 (2026-12-14)';
  const dev = () => { const u = navigator.userAgent || ''; const os = /Android/.test(u) ? 'Android' : /iPhone|iPad/.test(u) ? 'iOS/iPadOS' : /Mac OS X/.test(u) ? 'macOS' : /Windows/.test(u) ? 'Windows' : /CrOS/.test(u) ? 'ChromeOS' : /Linux/.test(u) ? 'Linux' : '?'; const br = /Edg\//.test(u) ? 'Edge' : /Chrome\//.test(u) ? 'Chrome' : /Firefox\//.test(u) ? 'Firefox' : /Safari\//.test(u) ? 'Safari' : '?'; return `${os} · ${br} · ${window.innerWidth}x${window.innerHeight}`; };
  const mailto = (subject, body) => `mailto:${CONTACT}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body.length > 1800 ? body.slice(0, 1800) + '\n[...]' : body)}`;
  function reportLink(A, page) {
    const S = A.S; const body = `${t(A, L.rpDesc)}\n\n\n---\nTechQuest ${APPV}\n${t(A, L.rpPage)}: ${page || location.hash || '#home'}\n${t(A, L.rpLang)}: ${S.lang}\n${t(A, L.rpDev)}: ${dev()}`;
    return mailto(`TechQuest: ${t(A, L.rpSubj)}`, body);
  }
  function reportText(A, kind, text, page) {
    const S = A.S; return `${kind === 'idea' ? t(A, L.rpIdea) : t(A, L.rp)}\n\n${text || ''}\n\n---\nTechQuest ${APPV}\n${t(A, L.rpPage)}: ${page || location.hash || '#home'}\n${t(A, L.rpLang)}: ${S.lang}\n${t(A, L.rpDev)}: ${dev()}`;
  }
  function reportDialog(A, page) {
    const prev = document.activeElement; let kind = 'bug';
    const ov = document.createElement('div'); ov.className = 'rp-ov'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true'); ov.setAttribute('aria-label', t(A, L.rpBtn));
    const pg = page || location.hash || '#home';
    ov.innerHTML = `<div class="panel rp-box"><h3>${UIC('chat', 18)} ${t(A, L.rpBtn)}</h3><p class="rp-k"><b>${t(A, L.rpType)}</b> <button class="chip-btn on" data-rk="bug" aria-pressed="true">${t(A, L.rp)}</button><button class="chip-btn" data-rk="idea" aria-pressed="false">${t(A, L.rpIdea)}</button></p>
      <label>${t(A, L.rpWrite)}<textarea class="search rp-t" rows="4" maxlength="1200"></textarea></label>
      <p class="muted rp-a"><small>${t(A, L.rpAuto)}: TechQuest ${APPV} · ${A.esc(pg)} · ${A.esc(A.S.lang)} · ${A.esc(dev())}</small></p>
      <p class="muted" style="font-size:.85rem">${t(A, CONTACT ? L.rpTxt : L.rpNoMail)}</p>
      <p class="row">${CONTACT ? `<a class="btn small rp-mail" href="#">${t(A, L.rpEmail)}</a>` : ''}${navigator.share ? `<button class="btn small ${CONTACT ? 'ghost' : ''} rp-share">${t(A, L.rpShare)}</button>` : ''}<button class="btn small ghost rp-copy">${t(A, L.rpCopy)}</button><button class="btn small ghost rp-x">${t(A, L.rpClose)}</button></p><div class="rp-msg" aria-live="polite"></div></div>`;
    document.body.appendChild(ov);
    const q = s => ov.querySelector(s); const close = () => { ov.remove(); document.removeEventListener('keydown', esc); prev && prev.focus && prev.focus(); };
    const esc = e => { if (e.key === 'Escape') close(); }; document.addEventListener('keydown', esc);
    ov.onclick = e => { if (e.target === ov) close(); };
    ov.querySelectorAll('[data-rk]').forEach(b => b.onclick = () => { kind = b.dataset.rk; ov.querySelectorAll('[data-rk]').forEach(z => { z.classList.toggle('on', z === b); z.setAttribute('aria-pressed', String(z === b)); }); });
    const body = () => reportText(A, kind, q('.rp-t').value.trim(), pg);
    const subj = () => `TechQuest: ${t(A, kind === 'idea' ? L.rpIdeaSubj : L.rpSubj)}`;
    if (q('.rp-mail')) q('.rp-mail').onclick = e => { e.preventDefault(); location.href = mailto(subj(), body()); };
    if (q('.rp-share')) q('.rp-share').onclick = async () => { try { await navigator.share({ title: subj(), text: body() }); } catch (er) {} };
    q('.rp-copy').onclick = async () => { let ok = false; try { await navigator.clipboard.writeText(body()); ok = true; } catch (er) { const ta = q('.rp-t'); const old = ta.value; ta.value = body(); ta.select(); try { ok = document.execCommand('copy'); } catch (e2) {} ta.value = old; } q('.rp-msg').innerHTML = ok ? `<div class="fb good">${t(A, L.rpCopied)}</div>` : ''; };
    q('.rp-x').onclick = close; setTimeout(() => q('.rp-t').focus(), 30);
    return ov;
  }
  function backupPanel(A) {
    const n = Object.keys(A.S.confused || {}).reduce((k, id) => k + A.S.confused[id].length, 0);
    return `<div class="panel bk-panel"><h3>${UIC('download', 18)} ${t(A, L.bkT)}</h3><p>${t(A, L.bkTxt)}</p><p class="row"><button class="btn small bk-dl">${t(A, L.dl)}</button><label class="btn small ghost bk-rs" tabindex="0">${t(A, L.rs)}<input type="file" accept=".json,application/json" class="bk-in" hidden></label></p><div class="bk-msg" aria-live="polite"></div>
      <h3 style="margin-top:16px">${t(A, L.fbT)}</h3><p>${t(A, L.fbTxt)}</p><p class="row"><button class="btn small ghost rp-open">${UIC('chat', 16)} ${t(A, L.rpBtn)}</button></p>${n ? `<p><b>${n}</b> ${t(A, ['notes saved', 'notas salvas', 'notas guardadas'])}</p><p class="row"><button class="btn small ghost fb-dl">${t(A, L.fbDl)}</button><button class="btn small ghost fb-clr">${t(A, L.fbClr)}</button></p>` : `<p class="muted">${t(A, L.fbNone)}</p>`}</div>`;
  }
  function bindBackup(root, A, rerender) {
    const q = s => root.querySelector(s); const msg = q('.bk-msg'); if (!msg) return;
    q('.bk-dl').onclick = async () => { const r = await saveFile(`techquest-progress-${today()}.json`, JSON.stringify({ app: 'TechQuest', kind: 'progress-backup', v: 1, exported: new Date().toISOString(), state: A.S }, null, 1)); msg.innerHTML = r === 'saved' ? `<div class="fb good">${t(A, L.saved)}</div>` : r === 'failed' ? `<div class="fb bad">${t(A, L.dlFail)}</div>` : ''; };
    const lab = q('.bk-rs'); lab.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); q('.bk-in').click(); } };
    q('.bk-in').onchange = e => {
      const f = e.target.files && e.target.files[0]; if (!f) return;
      const r = new FileReader(); r.onload = () => {
        let d = null; try { d = JSON.parse(r.result); } catch (er) {}
        const st = d && d.app === 'TechQuest' && d.state && typeof d.state === 'object' && d.state.done && typeof d.state.done === 'object' && window.TQ_SAFE ? TQ_SAFE.clean(d.state) : null;
        if (!st) { msg.innerHTML = `<div class="fb bad">${t(A, L.bad)}</div>`; A.play('bad'); return; }
        const when = d.exported ? new Date(d.exported).toLocaleDateString() : '?';
        msg.innerHTML = `<div class="fb">${t(A, L.from)} ${A.esc(when)} · ${A.esc(st.name || '')} · ${Object.keys(st.done).length} ${t(A, L.lessons)}<br><b>${t(A, L.ask)}</b><p class="row" style="margin-top:8px"><button class="btn small bk-yes">${t(A, L.yes)}</button><button class="btn small ghost bk-no">${t(A, L.no)}</button></p></div>`;
        q('.bk-yes').onclick = () => { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (er) {} window.__tqWipe = 1; location.reload(); };
        q('.bk-no').onclick = () => { msg.innerHTML = ''; e.target.value = ''; };
      }; r.readAsText(f);
    };
    const ro = q('.rp-open'); if (ro) ro.onclick = () => reportDialog(A, '#settings');
    const fd = q('.fb-dl'); if (fd) fd.onclick = () => saveFile(`techquest-feedback-${today()}.txt`, feedbackText(A), 'text/plain');
    const fc = q('.fb-clr'); if (fc) { let armed = false; fc.onclick = () => { if (!armed) { armed = true; fc.textContent = t(A, L.fbSure); return; } A.S.confused = {}; A.save(); rerender && rerender(); }; }
  }

  // ---------- 2) certificate ID and offline check code
  // cyrb53-style 53-bit hash: small, deterministic, offline. Good for catching typos and casual edits; not a signature.
  function h53(str, seed = 0x7e57) { let a = 0xdeadbeef ^ seed, b = 0x41c6ce57 ^ seed; for (let i = 0; i < str.length; i++) { const c = str.charCodeAt(i); a = Math.imul(a ^ c, 2654435761); b = Math.imul(b ^ c, 1597334677); } a = Math.imul(a ^ (a >>> 16), 2246822507) ^ Math.imul(b ^ (b >>> 13), 3266489909); b = Math.imul(b ^ (b >>> 16), 2246822507) ^ Math.imul(a ^ (a >>> 13), 3266489909); return 4294967296 * (2097151 & b) + (a >>> 0); }
  const B32 = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  const enc = (n, len) => { let s = ''; for (let i = 0; i < len; i++) { s += B32[n % 32]; n = Math.floor(n / 32); } return s; };
  const normName = s => String(s || '').normalize('NFC').trim().replace(/\s+/g, ' ').toLowerCase();
  const checkCode = (name, id, date) => enc(h53(`TQ1|${normName(name)}|${String(id).trim().toUpperCase()}|${String(date).trim()}`), 6);
  function ensureCert(A) {
    const S = A.S; if (S.certId && S.certDate) return;
    let r = ''; try { const u = new Uint32Array(2); crypto.getRandomValues(u); r = enc(u[0], 4) + enc(u[1], 4); } catch (e) { r = enc(Math.floor(Math.random() * 2 ** 40), 8); }
    S.certId = `TQ-${r.slice(0, 4)}-${r.slice(4, 8)}`; S.certDate = today(); A.save();
  }
  function certIdHtml(A) {
    ensureCert(A); const S = A.S; const nm = S.name || '';
    return `<div class="cert-id"><span>${t(A, L.idL)}: <b class="mono">${S.certId}</b></span><span>${t(A, L.issued)}: <b class="mono">${S.certDate}</b></span><span>${t(A, L.codeL)}: <b class="mono">${checkCode(nm, S.certId, S.certDate)}</b></span><small>${t(A, L.vHow)}</small></div>`;
  }
  function verifyView($app, A) {
    $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="certificate">${A.t(['← Certificate', '← Certificado', '← Certificado'])}</button></div><h1>${UIC('award', 26)} ${t(A, L.vT)}</h1><p class="lead">${t(A, L.vTxt)}</p>
      <div class="panel vf"><div class="field"><label>${t(A, L.vName)}</label><input class="search vf-n" autocomplete="off"></div><div class="field"><label>${t(A, L.idL)}</label><input class="search mono vf-i" placeholder="TQ-XXXX-XXXX" autocomplete="off" autocapitalize="characters" spellcheck="false"></div>
      <div class="field"><label>${t(A, L.vDate)}</label><input class="search mono vf-d" placeholder="2026-11-29" autocomplete="off" inputmode="numeric"></div><div class="field"><label>${t(A, L.codeL)}</label><input class="search mono vf-c" placeholder="ABC123" autocomplete="off" autocapitalize="characters" spellcheck="false"></div>
      <button class="btn vf-go">${t(A, L.vGo)}</button><div class="vf-out" aria-live="polite"></div></div></div>`;
    const q = s => $app.querySelector(s);
    q('.vf-go').onclick = () => { const ok = checkCode(q('.vf-n').value, q('.vf-i').value, q('.vf-d').value) === q('.vf-c').value.trim().toUpperCase() && /^TQ-[A-Z2-9]{4}-[A-Z2-9]{4}$/i.test(q('.vf-i').value.trim()); q('.vf-out').innerHTML = `<div class="fb ${ok ? 'good' : 'bad'}" style="margin-top:12px">${t(A, ok ? L.vOk : L.vBad)}</div>`; A.play(ok ? 'ok' : 'bad'); };
  }

  // ---------- 3) private "this was confusing" notes
  function feedbackText(A) {
    const S = A.S; const out = [`TechQuest lesson feedback · ${today()} · ${S.lang}`, `Private notes saved on one device. Shared only if the learner chooses to send this file.`, ''];
    Object.keys(S.confused || {}).forEach(id => { const x = A.findMod(id); (S.confused[id] || []).forEach(n => out.push(`[${n.at}] ${id} · ${x ? A.t(x.m.title) : id} · ${n.step} · ${n.kind}${n.note ? `\n    ${n.note.replace(/\n/g, ' ')}` : ''}`)); });
    return out.join('\n');
  }
  function confusedBox(stage, A, m, step) {
    if (!stage || !m) return;
    const S = A.S; S.confused = S.confused || {}; const mine = S.confused[m.id] || [];
    const wrap = document.createElement('div'); wrap.className = 'cf';
    const closed = () => `<button class="link-btn cf-open">${UIC('chat', 15)} ${t(A, L.conf)}</button>${mine.length ? ` <small class="muted">· ${mine.length} ${t(A, L.noted)}</small>` : ''} <span class="muted">·</span> <button class="link-btn cf-rep">${t(A, L.rp)}</button>`;
    wrap.innerHTML = closed(); stage.after(wrap);
    const def = { watch: 'vid', learn: 'exp', practice: 'act', quiz: 'quiz' }[step] || 'other';
    const open = () => {
      wrap.innerHTML = `<div class="panel cf-p"><b>${t(A, L.what)}</b><div class="cf-k">${Object.keys(L.kinds).map(k => `<button class="chip-btn ${k === def ? 'on' : ''}" data-k="${k}" aria-pressed="${k === def}">${t(A, L.kinds[k])}</button>`).join('')}</div><textarea class="search cf-n" rows="2" maxlength="500" placeholder="${A.esc(t(A, L.note))}"></textarea><p class="row"><button class="btn small cf-s">${t(A, L.keep)}</button><button class="btn small ghost cf-x">${t(A, L.no)}</button></p></div>`;
      let kind = def;
      wrap.querySelectorAll('[data-k]').forEach(b => b.onclick = () => { kind = b.dataset.k; wrap.querySelectorAll('[data-k]').forEach(z => { z.classList.toggle('on', z === b); z.setAttribute('aria-pressed', String(z === b)); }); });
      wrap.querySelector('.cf-x').onclick = () => { wrap.innerHTML = closed(); wrap.querySelector('.cf-open').onclick = open; bindRep(); };
      wrap.querySelector('.cf-s').onclick = () => { const note = wrap.querySelector('.cf-n').value.trim().slice(0, 500); (S.confused[m.id] = S.confused[m.id] || []).push({ at: new Date().toISOString().slice(0, 16).replace('T', ' '), step, kind, note }); A.save(); wrap.innerHTML = `<div class="fb good">${t(A, L.thx)}</div>`; };
    };
    const bindRep = () => { const r = wrap.querySelector('.cf-rep'); if (r) r.onclick = () => reportDialog(A, '#m-' + m.id + ' · ' + step); };
    wrap.querySelector('.cf-open').onclick = open; bindRep();
  }

  Object.assign(V9, { backupPanel, bindBackup, certIdHtml, verifyView, confusedBox, certCheckCode: checkCode, feedbackText, reportLink, reportDialog, CONTACT });
})();
