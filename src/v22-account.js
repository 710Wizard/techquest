/* v19 Account (optional): sign in with Google or Facebook to keep the same progress on every device. The app works fully without it.
   Server side: worker/auth.js. Nothing is shown unless the server says that a provider is set up; test pages without a server show a demo. */
(function () {
  const TL = window.TQ_L, UIC = window.UIC, OWNER = 'tq-owner';
  const T = {
    h: TL('Account|Conta|Cuenta'), p: TL('Sign in to keep your progress on every device. It is optional: you can learn without an account.|Entre para manter seu progresso em todos os aparelhos. É opcional: você pode aprender sem conta.|Inicia sesión para mantener tu progreso en todos tus dispositivos. Es opcional: puedes aprender sin cuenta.'),
    age: TL('I am 16 or older and I agree to the privacy policy.|Tenho 16 anos ou mais e concordo com a política de privacidade.|Tengo 16 años o más y acepto la política de privacidad.'), read: TL('Read the policy|Ler a política|Leer la política'),
    google: TL('Continue with Google|Continuar com o Google|Continuar con Google'), facebook: TL('Continue with Facebook|Continuar com o Facebook|Continuar con Facebook'),
    need: TL('Check the box above to continue.|Marque a caixa acima para continuar.|Marca la casilla de arriba para continuar.'),
    keep: TL('We store only your first name and your progress. We never see your password or email, and we never post anything.|Guardamos só o seu primeiro nome e o seu progresso. Nunca vemos sua senha nem seu e-mail, e nunca publicamos nada.|Guardamos solo tu nombre y tu progreso. Nunca vemos tu contraseña ni tu correo, y nunca publicamos nada.'),
    demo: TL('This is a demo of the screen. Real sign-in needs the test site with its own server.|Isto é uma demonstração da tela. A entrada de verdade precisa do site de teste com servidor próprio.|Esto es una demostración de la pantalla. El inicio de sesión real necesita el sitio de prueba con su propio servidor.'),
    as: TL('Signed in with|Você entrou com|Sesión iniciada con'), saved: TL('Progress saved to your account.|Progresso salvo na sua conta.|Progreso guardado en tu cuenta.'), saveBad: TL('Could not reach your account. Your progress is still saved on this device.|Não foi possível acessar sua conta. Seu progresso continua salvo neste aparelho.|No se pudo acceder a tu cuenta. Tu progreso sigue guardado en este dispositivo.'),
    now: TL('Save now|Salvar agora|Guardar ahora'), out: TL('Sign out|Sair|Cerrar sesión'), del: TL('Delete account|Excluir conta|Eliminar cuenta'), sure: TL('Tap again: this deletes your account and its saved progress|Toque de novo: isto exclui sua conta e o progresso salvo nela|Toca otra vez: esto elimina tu cuenta y el progreso guardado en ella'), gone: TL('Account deleted. The progress on this device was kept.|Conta excluída. O progresso neste aparelho foi mantido.|Cuenta eliminada. El progreso de este dispositivo se conservó.'),
    ok: TL('You are signed in.|Você entrou.|Has iniciado sesión.'), cancel: TL('Sign-in was canceled.|A entrada foi cancelada.|Se canceló el inicio de sesión.'), fail: TL('Sign-in did not work. Please try again.|Não foi possível entrar. Tente de novo.|No se pudo iniciar sesión. Inténtalo de nuevo.'), menu: TL('Sign in|Entrar|Iniciar sesión'),
  };
  const LOGO = {
    google: '<svg width="20" height="20" viewBox="0 0 48 48" aria-hidden="true"><path fill="#4285F4" d="M45.1 24.5c0-1.6-.1-3.1-.4-4.5H24v8.5h11.8c-.5 2.8-2.100 5.100-4.400 6.700v5.500h7.100c4.200-3.800 6.600-9.500 6.600-16.200z"/><path fill="#34A853" d="M24 46c5.900 0 10.900-2 14.500-5.300l-7.100-5.500c-2 1.300-4.500 2.100-7.400 2.100-5.700 0-10.600-3.900-12.300-9.100H4.300v5.700C8 41.100 15.400 46 24 46z"/><path fill="#FBBC05" d="M11.700 28.200a13.200 13.200 0 0 1 0-8.400v-5.700H4.300a22 22 0 0 0 0 19.800z"/><path fill="#EA4335" d="M24 10.700c3.200 0 6.100 1.100 8.400 3.300l6.300-6.300C34.900 4.200 29.900 2 24 2 15.400 2 8 6.900 4.300 14.100l7.400 5.700C13.400 14.600 18.300 10.700 24 10.700z"/></svg>',
    facebook: '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M24 12a12 12 0 1 0-13.900 11.900v-8.400H7.100V12h3V9.400c0-3 1.800-4.700 4.500-4.700 1.300 0 2.700.2 2.700.2v3h-1.500c-1.500 0-2 .9-2 1.900V12h3.400l-.5 3.500h-2.800v8.400A12 12 0 0 0 24 12z"/></svg>',
  };
  const NAME = { google: 'Google', facebook: 'Facebook' };
  let on = [], me = null, demo = false, note = null, sent = '';
  const api = async (p, o) => { const r = await fetch('api/' + p, { cache: 'no-store', ...o }); if (!r.ok) throw new Error(r.status); return r.json(); };
  const own = v => { try { if (v === undefined) return localStorage.getItem(OWNER) || ''; if (v) localStorage.setItem(OWNER, v); else localStorage.removeItem(OWNER); } catch (e) {} return ''; };
  async function push(A, last) { const t = JSON.stringify(A.S); if (!me || t === sent) return; await api('progress', { method: 'PUT', body: t, keepalive: !!last && t.length < 60000 }); sent = t; }
  async function pull(A) {
    const raw = await api('progress'), o = raw && window.TQ_SAFE.clean(raw), who = own();
    // this device was used by another account: load this person's progress instead of mixing two people
    if (who && who !== me.key) { own(me.key); const S = o || { lang: A.S.lang, done: {}, tour: 1 }; me = null; /* so nothing of the last person is sent while the page closes */ Object.keys(A.S).forEach(k => delete A.S[k]); Object.assign(A.S, S); try { localStorage.setItem('techquest-v1', JSON.stringify(S)); Object.keys(localStorage).filter(k => /^tq-(rd-(vol|all)|pos-)/.test(k)).forEach(k => localStorage.removeItem(k)); } catch (e) {} location.reload(); return; }
    own(me.key); if (o) { V18.join(A.S, o); } if (!A.S.name && me.name) A.S.name = me.name; A.save(); await push(A); A.rerender();
  }
  function panel(root, A) {
    if (!root || !(on.length || demo)) return; const t = A.t, esc = A.esc; const msg = note ? `<div class="fb ${note[0] ? 'good' : 'bad'}">${t(note[1])}</div>` : '';
    root.innerHTML = me ? `<div class="panel ac"><h3>${UIC('users', 18)} ${t(T.h)}</h3><p><b>${esc(me.name || '')}</b><br><span class="muted">${t(T.as)} ${NAME[me.provider]}</span></p><p class="row"><button class="btn small ac-now">${t(T.now)}</button><button class="btn small ghost ac-out">${t(T.out)}</button><button class="btn small ghost ac-del">${t(T.del)}</button></p><div class="ac-msg" aria-live="polite">${msg}</div></div>`
      : `<div class="panel ac"><h3>${UIC('users', 18)} ${t(T.h)}</h3><p>${t(T.p)}</p><label class="ac-age"><input type="checkbox"><span>${t(T.age)} <a href="privacy.html" target="_blank" rel="noopener">${t(T.read)}</a></span></label>
        <div class="ac-btns">${(demo ? ['google', 'facebook'] : on).map(p => `<button type="button" class="ac-b ac-${p}" data-p="${p}">${LOGO[p]}<span>${t(T[p])}</span></button>`).join('')}</div><div class="ac-msg" aria-live="polite">${msg}</div><p class="muted ac-keep">${t(T.keep)}</p></div>`;
    note = null; const q = s => root.querySelector(s), say = (ok, x) => { q('.ac-msg').innerHTML = `<div class="fb ${ok ? 'good' : 'bad'}">${t(x)}</div>`; };
    if (!me) { root.querySelectorAll('.ac-b').forEach(b => b.onclick = () => { if (!q('.ac-age input').checked) { say(0, T.need); q('.ac-age input').focus(); return; } if (demo) { say(1, T.demo); return; } A.save(); location.href = 'api/auth/start?age=1&p=' + b.dataset.p; }); return; }
    q('.ac-now').onclick = () => { sent = ''; push(A).then(() => say(1, T.saved), () => say(0, T.saveBad)); };
    q('.ac-out').onclick = async () => { try { await push(A).catch(() => {}); await api('auth/logout', { method: 'POST' }); me = null; panel(root, A); } catch (e) { say(0, T.saveBad); } };
    let armed = false; q('.ac-del').onclick = async e => { if (!armed) { armed = true; e.target.textContent = t(T.sure); return; } try { await api('me', { method: 'DELETE' }); me = null; own(null); note = [1, T.gone]; panel(root, A); } catch (er) { say(0, T.saveBad); } };
  }
  async function start(A, health) {
    on = (health && health.login) || []; demo = !on.length && !!window.TQ_PREVIEW;
    const back = window.__tqLogin; if (back && T[back] && ['ok', 'cancel', 'fail'].includes(back)) note = [back === 'ok', T[back]];
    if (on.length) { try { me = (await api('me')).user; } catch (e) {} }
    panel(document.querySelector('.ac-slot'), A); if (on.length || demo) A.renderTop();
    if (me) pull(A).catch(() => {});
    document.addEventListener('visibilitychange', () => { if (document.hidden && me) push(A, true).catch(() => {}); });
  }
  window.VACC = { start, panel, T, shown: () => !!(on.length || demo), me: () => me };
})();
