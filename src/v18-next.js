/* v18: offline books, optional sync with a private code, and the Preview panel of test builds. */
(function () {
  const TL = window.TQ_L, UIC = window.UIC; const KEY = 'techquest-v1';

  // ---------- 1) books that are simply there offline. All seven volumes in the person's language are about 3 MB to download, so
  // they are saved quietly in the background: first the book being read, then the rest. book-versions.json lists a fingerprint of
  // every chapter, so later visits fetch only chapters that changed. Saved chapters open at once, online or not.
  const BC = 'tq-books-1', MK = 'tq-off';
  const B = {
    busy: TL('Saving the books for offline reading|Salvando os livros para ler offline|Guardando los libros para leer sin conexión'),
    have: TL('All books are saved for offline reading|Todos os livros estão salvos para ler offline|Todos los libros están guardados para leer sin conexión'),
    note: TL('The recorded audiobook still needs internet.|O audiolivro gravado ainda precisa de internet.|El audiolibro grabado todavía necesita internet.'),
  };
  let saved = {}; try { saved = JSON.parse(localStorage.getItem(MK) || '{}') || {}; } catch (e) {}
  const okStore = () => { try { return !!window.caches && /^https?:$/.test(location.protocol); } catch (e) { return false; } };
  let running = '', state = null; // state = { n, of }
  const paintBooks = () => { const el = document.querySelector('.off-row'); if (el && window.__TQ) offlineRow(el, window.__TQ.api); };
  async function saveBooks(A) {
    const lang = A.S.lang || 'en', net = navigator.connection || {};
    if (!okStore() || running === lang || navigator.onLine === false || net.saveData || /2g/.test(net.effectiveType || '')) return; running = lang;
    try {
      const r = await fetch('book-versions.json', { cache: 'no-cache' }); if (!r.ok) return; const V = await r.json(); const c = await caches.open(BC);
      const have = new Set((await c.keys()).map(k => new URL(k.url).pathname.split('/book/')[1]));
      const at = v => { try { return (JSON.parse(localStorage.getItem(`tq-rd-${v.split('/')[0]}-${lang}`) || '{}') || {}).at || 0; } catch (e) { return 0; } };
      const files = Object.keys(V).filter(f => f.startsWith('vol') ? f.split('/')[1] === lang : f === `gallery/${lang}.json`).sort((a, b) => at(b) - at(a) || (a < b ? -1 : 1));
      const need = files.filter(f => saved[f] !== V[f] || !have.has(f)); state = { n: files.length - need.length, of: files.length }; paintBooks();
      for (const f of need) {
        if ((A.S.lang || 'en') !== lang) return; // language changed: the new language starts its own round
        const q = await fetch('book/' + f, { cache: 'no-cache', priority: 'low' }); if (!q.ok) throw new Error(q.status);
        await c.put('book/' + f, q); saved[f] = V[f]; state.n++; if (state.n % 8 === 0 || state.n === state.of) { try { localStorage.setItem(MK, JSON.stringify(saved)); } catch (e) {} paintBooks(); }
      }
      // ask the browser to keep the files when space runs low (Firefox would show a question, so it is skipped there)
      try { if (navigator.storage && navigator.storage.persist && !/Firefox/.test(navigator.userAgent)) navigator.storage.persist(); } catch (e) {}
    } catch (e) { /* offline or out of space: it goes on at the next visit or when the connection returns */ } finally { try { localStorage.setItem(MK, JSON.stringify(saved)); } catch (e) {} if (running === lang) running = ''; if ((A.S.lang || 'en') !== lang) saveBooks(A); }
  }
  // a chapter as JSON: the saved copy first, then the network
  async function chapter(p) {
    const f = p.replace(/^book\//, '');
    if (okStore() && saved[f]) { try { const hit = await (await caches.open(BC)).match(p); if (hit) return hit.json(); } catch (e) {} }
    try { const r = await fetch(p, { cache: 'no-cache' }); if (!r.ok) throw new Error(r.status); return await r.json(); }
    catch (e) { const hit = okStore() && await caches.match(p); if (!hit) throw e; return hit.json(); }
  }
  function offlineRow(root, A) {
    if (!root || !state) return; const t = A.t, all = state.n >= state.of;
    root.innerHTML = `<span class="${all ? 'off-ok' : 'muted'}">${all ? UIC('check', 16) + ' ' + t(B.have) : t(B.busy) + '… ' + Math.round(state.n / state.of * 100) + '%'}</span>${all ? `<small class="muted">${t(B.note)}</small>` : ''}`;
  }
  function startBooks(A) { setTimeout(() => saveBooks(A), 3500); window.addEventListener('online', () => saveBooks(A)); }

  // ---------- 2) sync: no account and no email. The progress is encrypted on this device with a key made from a private code;
  // the server only stores the locked copy, under an address that is also made from the code.
  const Y = {
    h: TL('Sync between devices|Sincronizar entre aparelhos|Sincronizar entre dispositivos'),
    p: TL('Keep the same progress on your phone and computer. There is no account: you get a private code, and your progress is locked with it before it leaves this device. Keep the code safe, because without it nobody can recover the copy.|Mantenha o mesmo progresso no celular e no computador. Não há conta: você recebe um código particular, e o progresso é trancado com ele antes de sair deste aparelho. Guarde bem o código: sem ele, ninguém recupera a cópia.|Mantén el mismo progreso en el teléfono y la computadora. No hay cuenta: recibes un código privado, y tu progreso se cifra con él antes de salir de este dispositivo. Guarda bien el código: sin él, nadie puede recuperar la copia.'),
    on: TL('Turn on sync|Ativar sincronização|Activar sincronización'), have: TL('I already have a code|Já tenho um código|Ya tengo un código'), join: TL('Connect|Conectar|Conectar'),
    code: TL('Your private code|Seu código particular|Tu código privado'), copy: TL('Copy code|Copiar código|Copiar código'), copied: TL('Copied|Copiado|Copiado'), now: TL('Sync now|Sincronizar agora|Sincronizar ahora'),
    off: TL('Turn off on this device|Desativar neste aparelho|Desactivar en este dispositivo'), del: TL('Delete the online copy|Apagar a cópia online|Borrar la copia en línea'), sure: TL('Tap again to delete|Toque de novo para apagar|Toca otra vez para borrar'),
    ok: TL('Synced|Sincronizado|Sincronizado'), bad: TL('Could not sync. Your progress is still saved on this device.|Não foi possível sincronizar. Seu progresso continua salvo neste aparelho.|No se pudo sincronizar. Tu progreso sigue guardado en este dispositivo.'),
    none: TL('No progress was found for that code. Check it and try again.|Nenhum progresso foi encontrado com esse código. Confira e tente de novo.|No se encontró progreso con ese código. Revísalo e inténtalo de nuevo.'),
  };
  const AL = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  const newCode = () => [...crypto.getRandomValues(new Uint8Array(20))].map(b => AL[b % 32]).join('').replace(/(.{5})(?=.)/g, '$1-');
  const norm = c => String(c || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
  const getCode = () => { try { return localStorage.getItem('tq-sync') || ''; } catch (e) { return ''; } };
  const enc = new TextEncoder();
  const sha = async s => new Uint8Array(await crypto.subtle.digest('SHA-256', enc.encode(s)));
  const idOf = async c => [...await sha('tq-id|' + norm(c))].map(b => b.toString(16).padStart(2, '0')).join('');
  const keyOf = async c => crypto.subtle.importKey('raw', await sha('tq-key|' + norm(c)), 'AES-GCM', false, ['encrypt', 'decrypt']);
  // joining two devices never loses work: finished lessons, badges and best scores from both sides are kept
  function merge(a, b) { // a = this device, b = the other copy
    if (b === undefined || b === null) return a; if (a === undefined || a === null) return b;
    if (typeof a === 'number' && typeof b === 'number') return Math.max(a, b); if (typeof a === 'boolean' && typeof b === 'boolean') return a || b;
    if (Array.isArray(a) && Array.isArray(b)) return a.length >= b.length ? a : b;
    if (typeof a === 'object' && typeof b === 'object') { const o = { ...a }; Object.keys(b).forEach(k => { o[k] = merge(a[k], b[k]); }); return o; }
    return a;
  }
  const WORK = ['done', 'acts', 'xp', 'final', 'best', 'watched', 'badges', 'arcade', 'langs', 'course', 'lab', 'week', 'exams', 'examBest', 'dq', 'certV1', 'certRule2', 'onb', 'tour', 'qstat'];
  function join(S, o) {
    const old = S.rev || {}; WORK.forEach(k => { if (k in o) S[k] = merge(S[k], o[k]); });
    if (o.rev) { S.rev = { ...o.rev }; Object.keys(old).forEach(k => { const r = o.rev[k]; if (!r || (old[k].last || 0) >= (r.last || 0)) S.rev[k] = old[k]; }); }
    if (o.streak && (o.streak.last > (S.streak.last || '') || (o.streak.last === S.streak.last && o.streak.n > S.streak.n))) S.streak = o.streak;
    ['name', 'avatar', 'certId', 'certDate', 'path'].forEach(k => { if (!S[k] && o[k]) S[k] = o[k]; });
  }
  async function pull(code) {
    const r = await fetch('api/sync/' + await idOf(code), { cache: 'no-store' }); if (r.status === 404) return null; if (!r.ok) throw new Error(r.status);
    const d = new Uint8Array(await r.arrayBuffer()); const raw = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: d.slice(0, 12) }, await keyOf(code), d.slice(12)); return window.TQ_SAFE.clean(JSON.parse(new TextDecoder().decode(raw)));
  }
  let sent = '';
  async function push(S, code, last) {
    const txt = JSON.stringify(S); if (txt === sent) return; const iv = crypto.getRandomValues(new Uint8Array(12));
    const c = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, await keyOf(code), enc.encode(txt))); const out = new Uint8Array(12 + c.length); out.set(iv); out.set(c, 12);
    const r = await fetch('api/sync/' + await idOf(code), { method: 'PUT', body: out, keepalive: !!last && out.length < 60000 }); if (!r.ok) throw new Error(r.status); sent = txt;
  }
  async function sync(A, code) { const o = await pull(code); if (o) { join(A.S, o); A.save(); } await push(A.S, code); return !!o; }
  let avail = false;
  function syncPanel(root, A) {
    if (!avail || !root) return; const t = A.t, esc = A.esc; const code = getCode();
    root.innerHTML = `<div class="panel sy-panel"><h3>${UIC('devices', 18)} ${t(Y.h)}</h3><p>${t(Y.p)}</p>${code ? `<p><small>${t(Y.code)}</small><br><b class="mono sy-code">${esc(code)}</b></p><p class="row"><button class="btn small sy-now">${t(Y.now)}</button><button class="btn small ghost sy-cp">${t(Y.copy)}</button><button class="btn small ghost sy-off">${t(Y.off)}</button><button class="btn small ghost sy-del">${t(Y.del)}</button></p>`
      : `<p class="row"><button class="btn small sy-on">${t(Y.on)}</button></p><label>${t(Y.have)}<input class="search mono sy-in" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="ABCDE-FGHJK-LMNPQ-RSTUV"></label><p class="row"><button class="btn small ghost sy-join">${t(Y.join)}</button></p>`}<div class="sy-msg" aria-live="polite"></div></div>`;
    const q = s => root.querySelector(s), msg = (ok, x) => { const m = q('.sy-msg'); if (m) m.innerHTML = `<div class="fb ${ok ? 'good' : 'bad'}">${t(x)}</div>`; };
    const keep = c => { try { if (c) localStorage.setItem('tq-sync', c); else localStorage.removeItem('tq-sync'); } catch (e) {} };
    if (code) {
      q('.sy-now').onclick = () => sync(A, code).then(() => msg(1, Y.ok), () => msg(0, Y.bad));
      q('.sy-cp').onclick = async () => { try { await navigator.clipboard.writeText(code); msg(1, Y.copied); } catch (e) { getSelection().selectAllChildren(q('.sy-code')); } };
      q('.sy-off').onclick = () => { keep(''); syncPanel(root, A); };
      let armed = false; q('.sy-del').onclick = async e => { if (!armed) { armed = true; e.target.textContent = t(Y.sure); return; } try { const r = await fetch('api/sync/' + await idOf(code), { method: 'DELETE' }); if (!r.ok) throw 0; keep(''); syncPanel(root, A); } catch (er) { msg(0, Y.bad); } };
    } else {
      q('.sy-on').onclick = async () => { const c = newCode(); try { await push(A.S, c); keep(c); syncPanel(root, A); } catch (e) { msg(0, Y.bad); } };
      q('.sy-join').onclick = async () => { const c = norm(q('.sy-in').value).replace(/(.{5})(?=.)/g, '$1-'); try { const o = norm(c).length === 20 && await pull(c); if (!o) { msg(0, Y.none); return; } join(A.S, o); A.save(); await push(A.S, c); keep(c); location.reload(); } catch (e) { msg(0, Y.bad); } };
    }
  }
  async function start(A) {
    let h = {}; try { h = await fetch('api/health', { cache: 'no-store' }).then(r => r.ok ? r.json() : {}); avail = !!h.sync && !!(window.crypto && crypto.subtle); } catch (e) {}
    VACC.start(A, h);
    if (!avail) return; const el = document.querySelector('.sy-slot'); if (el) syncPanel(el, A);
    if (getCode()) sync(A, getCode()).then(() => A.renderTop(), () => {});
    document.addEventListener('visibilitychange', () => { const c = getCode(); if (document.hidden && c) push(A.S, c, true).catch(() => {}); });
  }

  // ---------- 3) Preview panel (test builds only)
  const P = { b: TL('Preview|Teste|Prueba'), h: TL('Compare the changes|Compare as mudanças|Compara los cambios'), p: TL('Turn a change off to see how the live site does it today.|Desative uma mudança para ver como o site atual faz hoje.|Desactiva un cambio para ver cómo lo hace hoy el sitio actual.'), again: TL('Start again as a new visitor|Recomeçar como visitante novo|Empezar de nuevo como visitante nuevo'), sure: TL('Tap again: this erases the progress of this test|Toque de novo: isto apaga o progresso deste teste|Toca otra vez: esto borra el progreso de esta prueba'), close: TL('Close|Fechar|Cerrar'),
    home: TL('Simpler Home, Learn and menu|Início, Aprender e menu mais simples|Inicio, Aprender y menú más simples'), start: TL('Quick start|Começo rápido|Inicio rápido'), look: TL('Cleaner visual style|Visual mais limpo|Estilo visual más limpio'), art: TL('Pictures in the lessons|Imagens nas lições|Imágenes en las lecciones'), alive: TL('Question of the day and livelier feedback|Pergunta do dia e respostas mais vivas|Pregunta del día y respuestas más vivas'), motion: TL('Smoother motion and loading|Movimento e carregamento mais suaves|Movimiento y carga más suaves') };
  function preview(A) {
    if (!window.TQ_PREVIEW || document.querySelector('.pv-b')) return;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'pv-b'; b.textContent = A.t(P.b); document.body.appendChild(b);
    b.onclick = () => {
      const d = document.createElement('div'); d.className = 'tour pv'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', A.t(P.h));
      d.innerHTML = `<div class="tour-card"><h2>${A.t(P.h)}</h2><p>${A.t(P.p)}</p>${TQX.IDS.map(k => `<button type="button" class="pv-r" role="switch" aria-checked="${TQX.on(k)}" data-k="${k}"><span>${A.t(P[k])}</span><i class="qs-sw ${TQX.on(k) ? 'on' : ''}"></i></button>`).join('')}<div class="tour-nav"><button type="button" class="btn ghost pv-new">${A.t(P.again)}</button><button type="button" class="btn pv-x">${A.t(P.close)}</button></div></div>`;
      document.body.appendChild(d); const close = () => { d.remove(); b.focus(); }; d.querySelector('.pv-x').onclick = close; d.onclick = e => { if (e.target === d) close(); }; d.onkeydown = e => { if (e.key === 'Escape') close(); };
      d.querySelectorAll('.pv-r').forEach(r => r.onclick = () => { const v = !TQX.on(r.dataset.k); TQX.set(r.dataset.k, v); r.setAttribute('aria-checked', v); r.querySelector('i').classList.toggle('on', v); TQX.paint(); A.rerender(); });
      let armed = false; d.querySelector('.pv-new').onclick = e => { if (!armed) { armed = true; e.target.textContent = A.t(P.sure); return; } try { localStorage.removeItem(KEY); sessionStorage.removeItem('tq-splash'); window.__tqWipe = 1; } catch (er) {} location.reload(); };
      d.querySelector('.pv-r').focus();
    };
  }
  window.V18 = { join, offlineRow, startBooks, saveBooks, chapter, start, preview, syncPanel, _t: { merge, join, newCode, pull, push } };
})();
