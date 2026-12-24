/* TechQuest widgets: Caesar cipher lab, live HTML/CSS editor, inbox triage */
(function () {
  const ALPHA = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  const strip = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toUpperCase();
  const caesar = (s, k) => strip(s).replace(/[A-Z]/g, ch => ALPHA[(ALPHA.indexOf(ch) + k + 26) % 26]);
  const missionsHTML = (t, list, d) => { const cur = d.indexOf(false); return list.map((m, i) => `<li class="${d[i] ? 'ok' : i === cur ? 'cur' : ''}"><span class="ck">${d[i] ? '✅' : i === cur ? '👉' : '⬜'}</span><span>${t(m)}</span></li>`).join(''); };

  /* ---------- Caesar cipher ---------- */
  const C = {
    inst: ["Over 2,000 years ago, Julius Caesar hid messages by shifting every letter. Become a code maker, then a code breaker!", "Há mais de 2.000 anos, Júlio César escondia mensagens deslocando cada letra. Seja um criador de códigos e depois um decifrador!", "Hace más de 2.000 años, Julio César ocultaba mensajes desplazando cada letra. ¡Sé creador de códigos y luego descifrador!"],
    m: [["Encrypt the word HELLO with key 3", "Criptografe a palavra HELLO com a chave 3", "Cifra la palabra HELLO con la clave 3"], ["Decrypt Bit's secret message (the key is 3)", "Decifre a mensagem secreta do Bit (a chave é 3)", "Descifra el mensaje secreto de Bit (la clave es 3)"], ["Hacker mode: crack a message with an UNKNOWN key by trying all 25 keys", "Modo hacker: quebre uma mensagem com chave DESCONHECIDA testando as 25 chaves", "Modo hacker: rompe un mensaje con clave DESCONOCIDA probando las 25 claves"]],
    enc: ["🔒 Encrypt", "🔒 Criptografar", "🔒 Cifrar"], msg: ["Your message", "Sua mensagem", "Tu mensaje"], key: ["Key (shift)", "Chave (deslocamento)", "Clave (desplazamiento)"], out: ["Encrypted", "Criptografado", "Cifrado"],
    dec: ["🔓 Decrypt Bit's message", "🔓 Decifre a mensagem do Bit", "🔓 Descifra el mensaje de Bit"], secret: ["Secret message", "Mensagem secreta", "Mensaje secreto"], answer: ["Type the decrypted message", "Digite a mensagem decifrada", "Escribe el mensaje descifrado"], check: ["Check", "Verificar", "Comprobar"],
    tool: ["Decoder ring: shift back by", "Anel decodificador: voltar", "Anillo decodificador: retroceder"],
    wrong: ["Not yet. Shift each letter BACK 3 places (D→A, E→B…).", "Ainda não. Volte cada letra 3 casas (D→A, E→B…).", "Todavía no. Retrocede cada letra 3 lugares (D→A, E→B…)."],
    hack: ["🕵️ Hacker mode", "🕵️ Modo hacker", "🕵️ Modo hacker"], brute: ["Try all 25 keys", "Testar as 25 chaves", "Probar las 25 claves"], whichKey: ["Which key makes it readable?", "Qual chave deixa legível?", "¿Qué clave lo hace legible?"],
    cracked: ["Cracked! A computer tries all 25 keys in a millionth of a second. That's why we use modern encryption like AES: AES-128 has about 340,000,000,000,000,000,000,000,000,000,000,000,000 keys. Even trying a billion billion keys per second would take billions of years!", "Quebrado! Um computador testa as 25 chaves em um milionésimo de segundo. Por isso usamos criptografia moderna como o AES: o AES-128 tem cerca de 340.000.000.000.000.000.000.000.000.000.000.000.000 chaves. Mesmo testando um bilhão de bilhões por segundo levaria bilhões de anos!", "¡Roto! Una computadora prueba las 25 claves en una millonésima de segundo. Por eso usamos cifrado moderno como AES: AES-128 tiene unas 340.000.000.000.000.000.000.000.000.000.000.000.000 claves. ¡Aun probando mil millones de millones por segundo tardaría miles de millones de años!"],
    wrongKey: ["That line is still gibberish. Look for real words!", "Essa linha ainda é sem sentido. Procure palavras de verdade!", "Esa línea sigue sin sentido. ¡Busca palabras reales!"],
    plain: ["TECH IS FUN", "TECNOLOGIA E DEMAIS", "LA TECNOLOGIA ES GENIAL"], plain2: ["NEVER SHARE YOUR PASSWORD", "NUNCA COMPARTILHE SUA SENHA", "NUNCA COMPARTAS TU CLAVE"],
  };
  function cipher(el, a, ctx) {
    const { t, esc } = ctx;
    const k2 = 5 + Math.floor(Math.random() * 15);
    const S = { m1: false, m2: false, m3: false, msg: 'HELLO', key: 1, dshift: 0, showB: false, msg2: '', msg3: '' };
    const sec = caesar(t(C.plain), 3), sec2 = caesar(t(C.plain2), k2);
    let fired = false;
    function draw() {
      const d = [S.m1, S.m2, S.m3];
      el.innerHTML = `<p class="inst">${t(C.inst)}</p><ul class="missions">${missionsHTML(t, C.m, d)}</ul>
        <div class="cols2"><div class="win"><div class="wt">${t(C.enc)}</div><div class="wb"><div class="field"><label>${t(C.msg)}</label><input aria-label="${t(C.msg)}" class="c-msg mono" value="${esc(S.msg)}" maxlength="60" autocomplete="off"></div><div class="field"><label>${t(C.key)}: <b class="c-kv">${S.key}</b></label><input aria-label="${t(C.key)}" class="c-key" type="range" min="1" max="25" value="${S.key}"></div><div class="mono" style="font-size:.8rem;color:var(--muted)">${ALPHA.split('').map(ch => ch).join(' ')}<br>${ALPHA.split('').map((ch, i) => ALPHA[(i + S.key) % 26]).join(' ')}</div><p style="margin-top:8px">${t(C.out)}: <b class="mono c-out" style="font-size:1.2rem">${esc(caesar(S.msg, S.key))}</b></p></div></div>
        <div class="win"><div class="wt">${t(C.dec)}</div><div class="wb"><p>${t(C.secret)}: <b class="mono" style="font-size:1.15rem">${sec}</b></p><div class="field"><label>${t(C.tool)} <b class="c-dsv">${S.dshift}</b></label><input class="c-ds" type="range" min="0" max="25" value="${S.dshift}"></div><p class="mono">→ <span class="c-do">${caesar(sec, -S.dshift)}</span></p><div class="field"><label>${t(C.answer)}</label><input class="c-ans mono" value="${esc(S.msg2)}" autocomplete="off"></div><button class="btn small c-chk">${t(C.check)}</button><div class="c-m2"></div></div></div></div>
        <div class="win" style="margin-top:14px"><div class="wt">${t(C.hack)}</div><div class="wb"><p><b class="mono" style="font-size:1.15rem">${sec2}</b></p>${S.showB ? `<p><b>${t(C.whichKey)}</b></p><div class="netlist">${Array.from({ length: 25 }, (_, i) => i + 1).map(k => `<button data-k="${k}" class="mono"><span>${k}</span><span>${caesar(sec2, -k)}</span></button>`).join('')}</div>` : `<button class="btn small c-br">${t(C.brute)}</button>`}<div class="c-m3">${S.msg3}</div></div></div>`;
      const msg = el.querySelector('.c-msg'), key = el.querySelector('.c-key');
      const upd = () => { S.msg = msg.value; S.key = +key.value; el.querySelector('.c-kv').textContent = S.key; el.querySelector('.c-out').textContent = caesar(S.msg, S.key); if (!S.m1 && strip(S.msg).trim() === 'HELLO' && S.key === 3) { S.m1 = true; ctx.play('ok'); const p = msg.selectionStart; draw(); const n = el.querySelector('.c-msg'); n.focus(); n.setSelectionRange(p, p); } };
      msg.oninput = upd; key.oninput = upd;
      el.querySelector('.c-ds').oninput = e => { S.dshift = +e.target.value; el.querySelector('.c-dsv').textContent = S.dshift; el.querySelector('.c-do').textContent = caesar(sec, -S.dshift); };
      el.querySelector('.c-chk').onclick = () => { S.msg2 = el.querySelector('.c-ans').value; if (strip(S.msg2).replace(/\s+/g, ' ').trim() === strip(t(C.plain))) { S.m2 = true; ctx.play('ok'); draw(); } else { ctx.play('bad'); el.querySelector('.c-m2').innerHTML = `<div class="fb bad">${t(C.wrong)}</div>`; } };
      const brb = el.querySelector('.c-br'); if (brb) brb.onclick = () => { S.showB = true; draw(); };
      el.querySelectorAll('[data-k]').forEach(b => b.onclick = () => { if (+b.dataset.k === k2) { S.m3 = true; S.msg3 = `<div class="fb good">🔓 ${esc(t(C.plain2))}<br><br>${t(C.cracked)}</div>`; ctx.play('win'); } else { S.msg3 = `<div class="fb bad">${t(C.wrongKey)}</div>`; ctx.play('bad'); } draw(); });
      if (S.m1 && S.m2 && S.m3 && !fired) { fired = true; ctx.done(); }
    }
    draw();
  }

  /* ---------- Live HTML/CSS editor ---------- */
  const E = {
    inst: ["Websites are made of HTML (the content) and CSS (the style). Edit the code and watch your page change live!", "Sites são feitos de HTML (o conteúdo) e CSS (o estilo). Edite o código e veja a página mudar na hora!", "Los sitios se hacen con HTML (el contenido) y CSS (el estilo). ¡Edita el código y mira cómo cambia tu página en vivo!"],
    m: [["Change the &lt;h1&gt; heading to your name", "Troque o título &lt;h1&gt; pelo seu nome", "Cambia el título &lt;h1&gt; por tu nombre"], ["Add a paragraph: <code>&lt;p&gt;I like…&lt;/p&gt;</code>", "Adicione um parágrafo: <code>&lt;p&gt;Eu gosto de…&lt;/p&gt;</code>", "Agrega un párrafo: <code>&lt;p&gt;Me gusta…&lt;/p&gt;</code>"], ["Add a list with 3 items: <code>&lt;ul&gt;&lt;li&gt;…&lt;/li&gt;&lt;/ul&gt;</code>", "Adicione uma lista com 3 itens: <code>&lt;ul&gt;&lt;li&gt;…&lt;/li&gt;&lt;/ul&gt;</code>", "Agrega una lista con 3 elementos: <code>&lt;ul&gt;&lt;li&gt;…&lt;/li&gt;&lt;/ul&gt;</code>"], ["Add a link: <code>&lt;a href=\"https://example.com\"&gt;My link&lt;/a&gt;</code>", "Adicione um link: <code>&lt;a href=\"https://example.com\"&gt;Meu link&lt;/a&gt;</code>", "Agrega un enlace: <code>&lt;a href=\"https://example.com\"&gt;Mi enlace&lt;/a&gt;</code>"], ["In the CSS, change the page background color (e.g. <code>background: lightyellow;</code>)", "No CSS, mude a cor de fundo da página (ex: <code>background: lightyellow;</code>)", "En el CSS, cambia el color de fondo de la página (ej: <code>background: lightyellow;</code>)"], ["In the CSS, change the h1 color (e.g. <code>color: purple;</code>)", "No CSS, mude a cor do h1 (ex: <code>color: purple;</code>)", "En el CSS, cambia el color del h1 (ej: <code>color: purple;</code>)"]],
    html: ["HTML (content)", "HTML (conteúdo)", "HTML (contenido)"], css: ["CSS (style)", "CSS (estilo)", "CSS (estilo)"], prev: ["👀 Live preview", "👀 Prévia ao vivo", "👀 Vista previa en vivo"],
    start: ["<h1>My Page</h1>\n", "<h1>Minha Página</h1>\n", "<h1>Mi Página</h1>\n"],
    reset: ["↺ Start over", "↺ Recomeçar", "↺ Empezar de nuevo"],
  };
  const CSS0 = "body {\n  font-family: sans-serif;\n  background: white;\n  padding: 16px;\n}\nh1 {\n  color: black;\n}\n";
  function sanitize(html) {
    const doc = new DOMParser().parseFromString(`<body>${html}</body>`, 'text/html');
    doc.querySelectorAll('script,iframe,object,embed,link,meta,base,form').forEach(x => x.remove());
    doc.querySelectorAll('*').forEach(x => [...x.attributes].forEach(at => { if (/^on/i.test(at.name) || /^\s*javascript:/i.test(at.value)) x.removeAttribute(at.name); }));
    doc.querySelectorAll('a').forEach(x => { x.setAttribute('target', '_blank'); x.setAttribute('rel', 'noopener noreferrer'); });
    return doc.body.innerHTML;
  }
  function webedit(el, a, ctx) {
    const { t, esc } = ctx;
    const S = { html: t(E.start), css: CSS0 };
    let fired = false;
    el.innerHTML = `<p class="inst">${t(E.inst)}</p><ul class="missions"></ul><div class="cols2"><div><div class="field"><label>${t(E.html)}</label><textarea class="e-h mono" rows="10" spellcheck="false" style="font-size:.9rem"></textarea></div><div class="field"><label>${t(E.css)}</label><textarea class="e-c mono" rows="9" spellcheck="false" style="font-size:.9rem"></textarea></div><button class="btn small ghost e-r">${t(E.reset)}</button></div><div><div class="field"><label>${t(E.prev)}</label><div class="e-p" style="border:2px solid var(--line);border-radius:12px;min-height:300px;overflow:auto;background:#fff"></div></div></div></div>`;
    const h = el.querySelector('.e-h'), c = el.querySelector('.e-c'), pv = el.querySelector('.e-p');
    h.value = S.html; c.value = S.css;
    const root = pv.attachShadow ? pv.attachShadow({ mode: 'open' }) : pv;
    const startTitle = new DOMParser().parseFromString(t(E.start), 'text/html').querySelector('h1').textContent.trim();
    function render() {
      S.html = h.value; S.css = c.value;
      const css = S.css.replace(/<\/?style>/gi, '').replace(/@import[^;]*;?/gi, '').replace(/url\s*\(/gi, 'x(').replace(/\b(html|body)\b(?=[^{}]*\{)/g, '.page');
      root.innerHTML = `<style>.page{min-height:280px}${css}</style><div class="page">${sanitize(S.html)}</div>`;
      const page = root.querySelector('.page'); const h1 = page.querySelector('h1');
      const bg = getComputedStyle(page).backgroundColor; const h1c = h1 ? getComputedStyle(h1).color : '';
      const d = [!!h1 && h1.textContent.trim() && h1.textContent.trim() !== startTitle, [...page.querySelectorAll('p')].some(p => p.textContent.trim().length >= 3), [...page.querySelectorAll('ul,ol')].some(l => l.querySelectorAll('li').length >= 3), !!page.querySelector('a[href]'), bg && !/rgba?\(255,\s*255,\s*255(,\s*1)?\)/.test(bg) && bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent', !!h1c && h1c !== 'rgb(0, 0, 0)'];
      el.querySelector('.missions').innerHTML = missionsHTML(t, E.m, d);
      if (d.every(Boolean) && !fired) { fired = true; ctx.play('win'); ctx.done(); }
    }
    h.oninput = render; c.oninput = render;
    el.querySelector('.e-r').onclick = () => { h.value = t(E.start); c.value = CSS0; render(); };
    render();
  }

  /* ---------- Inbox triage ---------- */
  const I = {
    inst: ["Your inbox has 10 new emails. Open each one and decide: Safe, Spam (junk ads) or Phishing (a trick to steal info or money)?", "Sua caixa tem 10 e-mails novos. Abra cada um e decida: Seguro, Spam (propaganda inútil) ou Phishing (golpe para roubar dados ou dinheiro)?", "Tu bandeja tiene 10 correos nuevos. Abre cada uno y decide: Seguro, Spam (publicidad basura) o Phishing (una trampa para robar datos o dinero)."],
    b: [["✅ Safe", "✅ Seguro", "✅ Seguro"], ["📢 Spam", "📢 Spam", "📢 Spam"], ["🎣 Phishing", "🎣 Phishing", "🎣 Phishing"]],
    from: ["From", "De", "De"], score: ["Score", "Pontos", "Puntos"], again: ["Try the wrong ones again", "Tentar de novo os errados", "Reintentar los incorrectos"],
    need: ["Get at least 8 right to finish. Review the wrong ones and try again!", "Acerte pelo menos 8 para terminar. Revise os errados e tente de novo!", "¡Acierta al menos 8 para terminar! Revisa los incorrectos e inténtalo otra vez."],
    great: ["🏆 Inbox cleaned like a pro!", "🏆 Caixa de entrada limpa como profissional!", "🏆 ¡Bandeja limpia como un profesional!"],
    pick: ["👈 Open an email", "👈 Abra um e-mail", "👈 Abre un correo"],
    mails: [
      ['ana.lima@yourcompany.example', ["Timesheets due Friday", "Ponto até sexta-feira", "Horas para el viernes"], ["Hi team, please submit this month's timesheets by Friday 5pm in the HR portal you already use. Thanks! – Ana, HR", "Oi pessoal, enviem o ponto do mês até sexta às 17h no portal de RH que vocês já usam. Obrigada! – Ana, RH", "Hola equipo, envíen las horas del mes antes del viernes a las 17 h en el portal de RR. HH. que ya usan. ¡Gracias! – Ana, RR. HH."], 0, ["Known colleague from the company domain, a normal request, and no link: it points to a tool you already use.", "Colega conhecida do domínio da empresa, pedido normal e sem link: indica uma ferramenta que você já usa.", "Colega conocida del dominio de la empresa, pedido normal y sin enlace: indica una herramienta que ya usas."]],
      ['rewards@employee-giftcards.biz', ["You've earned a $500 gift card!!!", "Você ganhou um vale-presente de R$ 500!!!", "¡¡¡Ganaste una tarjeta de regalo de $500!!!"], ["Congratulations on your work anniversary! Click here and enter your card number to pay the $1 activation fee.", "Parabéns pelo aniversário de empresa! Clique aqui e informe o número do seu cartão para pagar a taxa de ativação de R$ 5.", "¡Felicidades por tu aniversario en la empresa! Haz clic aquí e ingresa el número de tu tarjeta para pagar la tarifa de activación de $1."], 2, ["A reward you never heard of, from an outside domain, asking for card details. Classic phishing.", "Um prêmio de que você nunca ouviu falar, de um domínio de fora, pedindo dados do cartão. Phishing clássico.", "Un premio del que nunca oíste, de un dominio externo, pidiendo datos de tarjeta. Phishing clásico."]],
      ['deals@mega-gadget-store.example', ["Weekend sale: 20% off headphones", "Promoção do fim de semana: 20% em fones", "Oferta de fin de semana: 20% en audífonos"], ["Big sale this weekend only! Unsubscribe at the bottom.", "Grande promoção só neste fim de semana! Cancele a inscrição lá embaixo.", "¡Gran oferta solo este fin de semana! Cancela la suscripción abajo."], 1, ["Unwanted advertising you never signed up for: junk, but it doesn't ask for your info.", "Propaganda que você nunca pediu: lixo, mas não pede seus dados.", "Publicidad que nunca pediste: basura, pero no pide tus datos."]],
      ['security@micr0soft-support.co', ["Your password expires TODAY", "Sua senha expira HOJE", "Tu contraseña vence HOY"], ["Log in at micr0soft-support.co/login within 2 hours or lose your account.", "Entre em micr0soft-support.co/login em até 2 horas ou perca sua conta.", "Inicia sesión en micr0soft-support.co/login en 2 horas o perderás tu cuenta."], 2, ["Fake domain with a zero instead of an \"o\", plus urgency. Phishing!", "Domínio falso com zero no lugar do \"o\" e urgência. Phishing!", "Dominio falso con un cero en vez de \"o\" y urgencia. ¡Phishing!"]],
      ['carlos.mendes@yourcompany.example', ["Team meeting moved to 3pm", "Reunião da equipe passou para 15h", "La reunión del equipo pasó a las 15 h"], ["Hi all, today's team meeting moves to 3pm, same room. See you there. – Carlos", "Oi pessoal, a reunião de hoje passou para as 15h, mesma sala. Até lá. – Carlos", "Hola a todos, la reunión de hoy pasa a las 15 h, misma sala. Nos vemos. – Carlos"], 0, ["Known person, normal message, nothing asked.", "Pessoa conhecida, mensagem normal, não pede nada.", "Persona conocida, mensaje normal, no pide nada."]],
      ['luxury.watches@cheap-brands.example', ["Cheap watches!!! 90% OFF", "Relógios baratos!!! 90% OFF", "¡¡¡Relojes baratos!!! 90% OFF"], ["Best replica watches. Buy now!!!", "Os melhores relógios réplica. Compre já!!!", "Los mejores relojes réplica. ¡¡¡Compra ya!!!"], 1, ["Junk advertising. Don't reply or click, just mark it as spam.", "Propaganda lixo. Não responda nem clique, só marque como spam.", "Publicidad basura. No respondas ni hagas clic, márcalo como spam."]],
      ['delivery-notice@parcel-track-help.xyz', ["Package delivery failed", "Falha na entrega do pacote", "Falló la entrega del paquete"], ["We couldn't deliver your package. Pay a $1.99 fee here to reschedule.", "Não conseguimos entregar seu pacote. Pague uma taxa de R$9,90 aqui para reagendar.", "No pudimos entregar tu paquete. Paga $1,99 aquí para reprogramar."], 2, ["Random domain asking for a small payment. A very common phishing trick!", "Domínio estranho pedindo um pagamento pequeno. Golpe de phishing muito comum!", "Dominio raro pidiendo un pago pequeño. ¡Un truco de phishing muy común!"]],
      ['it@yourcompany.example', ["Maintenance on Saturday", "Manutenção no sábado", "Mantenimiento el sábado"], ["The office Wi-Fi will be down Saturday 8–10am for maintenance. No action needed.", "O Wi-Fi do escritório ficará fora no sábado das 8h às 10h para manutenção. Nenhuma ação necessária.", "La Wi-Fi de la oficina estará caída el sábado de 8 a 10 h por mantenimiento. No necesitas hacer nada."], 0, ["Official company domain and it asks you to do nothing.", "Domínio oficial da empresa e não pede nada.", "Dominio oficial de la empresa y no te pide nada."]],
      ['leo.santos@chatmail.example', ["is this you in the video from the team party??", "é você no vídeo da festa da equipe??", "¿¿eres tú en el video de la fiesta del equipo??"], ["haha look: bit.ly/x9-video-login", "kkk olha: bit.ly/x9-video-login", "jaja mira: bit.ly/x9-video-login"], 2, ["Leo from Sales writing from a personal account that was probably hacked. A short mystery link asking you to log in = phishing. Tell Leo another way, and report it.", "O Leo de Vendas escrevendo de uma conta pessoal que provavelmente foi hackeada. Link curto misterioso pedindo login = phishing. Avise o Leo de outro jeito e denuncie.", "Leo de Ventas escribiendo desde una cuenta personal que probablemente fue hackeada. Enlace corto misterioso que pide iniciar sesión = phishing. Avísale a Leo por otra vía y repórtalo."]],
      ['no-reply@alerts.yourbank.example', ["New sign-in to your account", "Novo login na sua conta", "Nuevo inicio de sesión en tu cuenta"], ["We noticed a new sign-in from Windows, São Paulo. If this was you, you don't need to do anything. If not, open the bank's app and change your password.", "Notamos um novo login no Windows, São Paulo. Se foi você, não precisa fazer nada. Se não, abra o app do banco e troque sua senha.", "Notamos un nuevo inicio de sesión desde Windows, São Paulo. Si fuiste tú, no necesitas hacer nada. Si no, abre la app del banco y cambia tu contraseña."], 0, ["The bank's real domain, no link, and it tells you to use the official app. That's a safe security alert.", "Domínio verdadeiro da empresa, sem link, e manda usar o app oficial. É um alerta de segurança seguro.", "Dominio real de la empresa, sin enlace, y te dice que uses la app oficial. Es una alerta de seguridad segura."]],
    ],
  };
  function inbox(el, a, ctx) {
    const { t, esc } = ctx;
    const ans = I.mails.map(() => null); let open = 0; let fired = false;
    function draw() {
      const right = ans.filter((x, i) => x === I.mails[i][3]).length, answered = ans.filter(x => x !== null).length;
      const m = I.mails[open];
      el.innerHTML = `<p class="inst">${t(I.inst)}</p><div class="cols2"><div class="netlist">${I.mails.map((ml, i) => { const st = ans[i] === null ? '' : ans[i] === ml[3] ? '✅' : '❌'; return `<button data-o="${i}" style="${i === open ? 'border-color:var(--c);' : ''}flex-direction:column;align-items:flex-start;text-align:left"><span style="font-size:.78rem;color:var(--muted)">${esc(ml[0])} ${st}</span><span>${esc(t(ml[1]))}</span></button>`; }).join('')}</div>
        <div><div class="email"><div class="eh"><b>${t(I.from)}:</b> <span class="mono">${esc(m[0])}</span><br><b>${esc(t(m[1]))}</b></div><div class="eb">${esc(t(m[2]))}</div></div>
        <div class="buckets" style="margin-top:10px">${I.b.map((b, k) => `<button data-b="${k}" ${ans[open] !== null ? 'disabled' : ''} style="${ans[open] !== null && k === m[3] ? 'border-color:var(--good)' : ans[open] === k ? 'border-color:var(--bad)' : ''}">${t(b)}</button>`).join('')}</div>
        ${ans[open] !== null ? `<div class="fb ${ans[open] === m[3] ? 'good' : 'bad'}">${ans[open] === m[3] ? '✅' : '❌ ' + t(I.b[m[3]]) + ':'} ${esc(t(m[4]))}</div>` : ''}
        <p style="margin-top:10px;font-weight:800">${t(I.score)}: ${right} / ${I.mails.length}</p>
        ${answered === I.mails.length ? (right >= 8 ? `<div class="fb good">${t(I.great)}</div>` : `<div class="fb bad">${t(I.need)}</div><button class="btn small ib-again">${t(I.again)}</button>`) : ''}</div></div>`;
      el.querySelectorAll('[data-o]').forEach(b => b.onclick = () => { open = +b.dataset.o; draw(); });
      el.querySelectorAll('[data-b]').forEach(b => b.onclick = () => { ans[open] = +b.dataset.b; ctx.play(ans[open] === m[3] ? 'ok' : 'bad'); const nxt = ans.findIndex(x => x === null); draw(); if (nxt >= 0) setTimeout(() => { if (!document.body.contains(el)) return; open = nxt; draw(); }, 1300); });
      const ag = el.querySelector('.ib-again'); if (ag) ag.onclick = () => { ans.forEach((x, i) => { if (x !== I.mails[i][3]) ans[i] = null; }); open = ans.findIndex(x => x === null); draw(); };
      if (answered === I.mails.length && right >= 8 && !fired) { fired = true; ctx.done(); }
    }
    draw();
  }
  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { cipher: C, webedit: E, inbox: I });
  window.WIDGETS = Object.assign(window.WIDGETS || {}, { cipher, webedit, inbox });
})();
