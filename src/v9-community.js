/* v9 "Ask the community": a moderated Q&A space designed for minors.
   DEMO MODE: everything is stored on this device through a small adapter (V9.commStore).
   To go live, replace the adapter with one that talks to a backend (see docs/COMMUNITY-SETUP.md).
   Safety rules built in: nickname only, no links or personal info, every post waits for an adult
   moderator, no private messages, report button on every post. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const L = V9.L;
  const T = {
    demo: TL(`Demo mode: questions you write stay on this device until the community goes online.|Modo demonstração: as perguntas que você escreve ficam neste aparelho até a comunidade entrar no ar.|Modo demostración: las preguntas que escribes se quedan en este equipo hasta que la comunidad esté en línea.`),
    rules: TL(`Community rules|Regras da comunidade|Reglas de la comunidad`),
    rulesL: [TL(`Use a nickname. Never share your full name, phone, address, school or photos.|Use um apelido. Nunca compartilhe nome completo, telefone, endereço, escola ou fotos.|Usa un apodo. Nunca compartas tu nombre completo, teléfono, dirección, escuela ni fotos.`), TL(`Be respectful. No harassment or offensive language.|Seja respeitoso. Sem assédio ou linguagem ofensiva.|Sé respetuoso. Sin acoso ni lenguaje ofensivo.`), TL(`A moderator reads every post before it appears.|Um moderador lê cada mensagem antes de aparecer.|Un moderador lee cada mensaje antes de que aparezca.`), TL(`There are no private messages. If someone asks to talk in private or for your contact details, report the post.|Não existem mensagens privadas. Se alguém pedir para conversar em particular ou pedir seus contatos, denuncie a mensagem.|No hay mensajes privados. Si alguien pide hablar en privado o tus datos de contacto, reporta el mensaje.`)],
    searchPh: TL(`Type your question…|Digite sua pergunta…|Escribe tu pregunta…`), maybe: TL(`Maybe this already answers it:|Talvez isto já responda:|Quizás esto ya lo responde:`),
    ask: TL(`Ask a new question|Fazer uma nova pergunta|Hacer una pregunta nueva`), nick: TL(`Nickname|Apelido|Apodo`), topic: TL(`Topic|Assunto|Tema`), yourQ: TL(`Your question|Sua pergunta|Tu pregunta`), send: TL(`Send to moderator|Enviar ao moderador|Enviar al moderador`),
    sent: TL(`Sent! A moderator will check it before it appears.|Enviado! Um moderador vai conferir antes de aparecer.|¡Enviado! Un moderador lo revisará antes de que aparezca.`), waiting: TL(`⏳ Waiting for a moderator|⏳ Aguardando moderador|⏳ Esperando a un moderador`), mine: TL(`My questions|Minhas perguntas|Mis preguntas`),
    pii: TL(`For your safety, remove personal information (phone, email, CPF, address, links or @names) and try again.|Para sua segurança, tire informações pessoais (telefone, e-mail, CPF, endereço, links ou @nomes) e tente de novo.|Por tu seguridad, quita la información personal (teléfono, correo, documento, dirección, enlaces o @nombres) e inténtalo de nuevo.`),
    bad: TL(`Please rewrite that with kind words.|Por favor, reescreva com palavras gentis.|Por favor, reescríbelo con palabras amables.`), short: TL(`Write a little more so people can help (at least 10 letters).|Escreva um pouco mais para poderem ajudar (pelo menos 10 letras).|Escribe un poco más para que puedan ayudarte (al menos 10 letras).`),
    answers: TL(`Answered questions|Perguntas respondidas|Preguntas respondidas`), report: TL(`🚩 Report|🚩 Denunciar|🚩 Reportar`), reported: TL(`Thank you. A moderator will look at it.|Obrigado. Um moderador vai olhar.|Gracias. Un moderador lo revisará.`), answer: TL(`Answer|Resposta|Respuesta`), all: TL(`All|Todos|Todos`),
    modT: TL(`Moderator view (demo)|Visão do moderador (demonstração)|Vista de moderador (demostración)`), modI: TL(`For moderators only. In the live version this is behind a moderator sign-in.|Somente para moderadores. Na versão online fica atrás de um login de moderador.|Solo para moderadores. En la versión en línea está tras un inicio de sesión de moderador.`), approve: TL(`Approve with answer|Aprovar com resposta|Aprobar con respuesta`), reject: TL(`Reject|Rejeitar|Rechazar`), none: TL(`Nothing waiting.|Nada aguardando.|Nada pendiente.`), modAns: TL(`Write the answer…|Escreva a resposta…|Escribe la respuesta…`),
    lesson: TL(`Lesson|Lição|Lección`), word: TL(`Glossary|Glossário|Glosario`),
  };
  const TOPICS = [['hw', '🔧', TL(`Hardware|Hardware|Hardware`)], ['net', '🌐', TL(`Networks|Redes|Redes`)], ['sec', '🛡️', TL(`Security|Segurança|Seguridad`)], ['code', '💻', TL(`Coding|Programação|Programación`)], ['job', '💼', TL(`Jobs & study|Emprego e estudo|Empleo y estudio`)], ['cert', '🏅', TL(`Certificates|Certificações|Certificaciones`)]];
  const SEED = [
    ['cert', `Which certificate should I do first?|Qual certificado devo fazer primeiro?|¿Qué certificado hago primero?`, `Start with CompTIA Tech+ (TechQuest path 1). It shows you what IT is. If you want a help desk job, go on to CompTIA A+. The "Jobs & next steps" page has the full tree.|Comece pelo CompTIA Tech+ (trilha 1 do TechQuest). Ele mostra o que é TI. Se quer trabalhar em help desk, siga para o CompTIA A+. A página "Empregos e próximos passos" tem a árvore completa.|Empieza por CompTIA Tech+ (ruta 1 de TechQuest). Te muestra qué es TI. Si quieres trabajar en mesa de ayuda, sigue con CompTIA A+. La página "Empleos y próximos pasos" tiene el árbol completo.`],
    ['job', `I have no computer. Can I still learn IT?|Não tenho computador. Dá para aprender TI?|No tengo computadora. ¿Puedo aprender TI?`, `Yes. TechQuest and its labs work on a phone, offline. Many public libraries, schools and community centers have free computers too. For hardware practice, ask a repair shop or a nonprofit if you can help with donated PCs.|Sim. O TechQuest e os laboratórios funcionam no celular, offline. Muitas bibliotecas, escolas e centros comunitários têm computadores grátis. Para praticar hardware, pergunte numa assistência ou ONG se pode ajudar com PCs doados.|Sí. TechQuest y sus laboratorios funcionan en el teléfono, sin internet. Muchas bibliotecas, escuelas y centros comunitarios tienen computadoras gratis. Para practicar hardware, pregunta en un taller u ONG si puedes ayudar con PC donadas.`],
    ['job', `Do I have to pay to become a Jovem Aprendiz?|Preciso pagar para ser Jovem Aprendiz?|¿Tengo que pagar para ser Jovem Aprendiz?`, `No. Applying is always free. If someone asks for a "fee" to give you a job or internship, it is a scam. Use official sites like CIEE.|Não. Candidatar-se é sempre grátis. Se alguém pedir "taxa" para dar emprego ou estágio, é golpe. Use sites oficiais como o CIEE.|No. Postularse siempre es gratis. Si alguien pide una "tarifa" para darte empleo o pasantía, es una estafa. Usa sitios oficiales como CIEE.`],
    ['net', `What does 169.254 in my IP address mean?|O que significa 169.254 no meu endereço IP?|¿Qué significa 169.254 en mi dirección IP?`, `Your device asked for an address and nobody answered, so it gave itself one. Check the cable or Wi-Fi and restart the router. Try mission 2 in the Network builder lab!|Seu aparelho pediu um endereço e ninguém respondeu, então ele se deu um. Confira o cabo ou Wi-Fi e reinicie o roteador. Tente a missão 2 no laboratório Construtor de redes!|Tu equipo pidió una dirección y nadie respondió, así que se dio una. Revisa el cable o Wi-Fi y reinicia el router. ¡Prueba la misión 2 del laboratorio Constructor de redes!`],
    ['sec', `Is it safe to use the same password everywhere?|É seguro usar a mesma senha em tudo?|¿Es seguro usar la misma contraseña en todo?`, `No. If one site leaks it, every account is open. Use a passkey where you can, and a password manager for the rest.|Não. Se um site vazar, todas as contas ficam abertas. Use passkey onde puder e um gerenciador de senhas no resto.|No. Si un sitio la filtra, todas tus cuentas quedan abiertas. Usa passkey donde puedas y un gestor de contraseñas para lo demás.`],
    ['hw', `My old PC is very slow. What is the cheapest upgrade?|Meu PC velho está muito lento. Qual o upgrade mais barato?|Mi PC vieja está muy lenta. ¿Cuál es la mejora más barata?`, `Usually an SSD in place of the old hard drive, then more RAM. First clean the dust and turn off startup apps: that costs nothing.|Geralmente um SSD no lugar do HD antigo, depois mais RAM. Antes, limpe a poeira e desative apps de inicialização: isso não custa nada.|Normalmente un SSD en lugar del disco duro viejo, luego más RAM. Antes, limpia el polvo y desactiva apps de inicio: eso no cuesta nada.`],
    ['code', `Which programming language should I learn first?|Qual linguagem de programação aprender primeiro?|¿Qué lenguaje de programación aprendo primero?`, `Python is a friendly start and is used in IT automation. If you are younger, block coding (Scratch or Code.org) is a fun first step.|Python é um começo amigável e é usado em automação de TI. Se você é mais novo, programar com blocos (Scratch ou Code.org) é um primeiro passo divertido.|Python es un inicio amigable y se usa en automatización de TI. Si eres más joven, programar con bloques (Scratch o Code.org) es un primer paso divertido.`],
    ['cert', `Are the exams free?|As provas são grátis?|¿Los exámenes son gratis?`, `The courses in TechQuest are free, but most certificate exams cost money. Ask your school, a nonprofit or a workforce program about vouchers, and collect the free badges first.|Os cursos do TechQuest são grátis, mas a maioria das provas é paga. Pergunte na escola, numa ONG ou programa de emprego sobre vouchers, e junte os selos grátis antes.|Los cursos de TechQuest son gratis, pero la mayoría de los exámenes cuestan. Pregunta en tu escuela, una ONG o un programa de empleo por vouchers, y junta primero las insignias gratis.`],
  ].map(([tp, q, a], i) => ({ id: 's' + i, tp, q: TL(q), a: TL(a), nick: 'TechQuest', seed: 1 }));

  // ---- safety filters
  const PII = [/[\w.+-]+@[\w-]+\.[\w.]+/, /(https?:\/\/|www\.)\S+/i, /\b[\w-]+\.(com|net|org|br|io|gg|me)\b/i, /@\w{3,}/, /\d{3}\.?\d{3}\.?\d{3}-?\d{2}/, /(\+?\d[\s()-]?){9,}/, /\b(rua|avenida|av\.|travessa|street|avenue|calle|cep)\b[^.]{0,30}\d/i, /\b(whats(app)?|zap|telegram|insta(gram)?|discord|snap(chat)?|tiktok)\b/i];
  const BADW = /\b(idiot[a]?|stupid|dumb|shut up|hate you|kill|burro|burra|idiota|ot[aá]rio|imbecil|cala a boca|merda|porra|caralho|est[uú]pid[oa]|tont[oa]|c[aá]llate|mierda|pendej[oa]|fuck\w*|shit\w*|bitch\w*)\b/i;
  function screen(text) { if (PII.some(r => r.test(text))) return 'pii'; if (BADW.test(text)) return 'bad'; if (text.replace(/\s/g, '').length < 10) return 'short'; return null; }

  // ---- storage adapter (demo: this device). Same four methods a real backend adapter must offer.
  const KEY = 'tq-community-v1';
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return V9._mem || []; } };
  const store = d => { V9._mem = d; try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} };
  const commStore = {
    list: () => SEED.concat(load().filter(p => p.status === 'ok')),
    mine: () => load().filter(p => p.status !== 'ok'),
    submit: p => { const d = load(); d.push(Object.assign({ id: 'u' + Date.now(), status: 'pending' }, p)); store(d); },
    moderate: (id, status, answer) => { const d = load(); const p = d.find(x => x.id === id); if (p) { p.status = status; if (answer) p.a = answer; } store(d.filter(x => x.status !== 'rejected')); },
    report: id => { const d = load(); const k = 'tq-community-reports'; try { const r = JSON.parse(localStorage.getItem(k)) || []; r.push({ id, at: Date.now() }); localStorage.setItem(k, JSON.stringify(r)); } catch (e) {} },
  };

  function community($app, A) {
    const S = A.S; let tp = 'all', q = '', form = false, err = null, mod = false, draft = '';
    const norm = s => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    const txt = v => Array.isArray(v) ? A.t(v) : v;
    const suggest = () => {
      const w = norm(q).split(/\s+/).filter(x => x.length > 2); if (!w.length) return [];
      const hit = s => w.filter(x => norm(s).includes(x)).length;
      const out = [];
      commStore.list().forEach(p => { const h = hit(txt(p.q) + ' ' + txt(p.a)); if (h) out.push([h + 1, `<button class="cm-sg" data-open="${p.id}">💬 ${A.esc(txt(p.q))}</button>`]); });
      A.MODS.forEach(x => { const h = hit(A.t(x.m.title) + ' ' + A.t(x.m.sub)); if (h) out.push([h, `<button class="cm-sg" data-go="m-${x.m.id}">${x.m.icon} ${A.t(T.lesson)}: ${A.esc(A.t(x.m.title))}</button>`]); });
      (window.GLOSSARY || []).forEach(g => { const h = hit(A.t(g[0])); if (h) out.push([h, `<div class="cm-sg word">📖 <b>${A.esc(A.t(g[0]))}</b>: ${A.esc(A.t(g[1]))}</div>`]); });
      V9DATA.SYMPTOMS.forEach(s => { const h = hit(A.t(s.s)); if (h > 1) out.push([h, `<button class="cm-sg" data-go="symptoms">🩺 ${A.esc(A.t(s.s))}</button>`]); });
      return out.sort((a, b) => b[0] - a[0]).slice(0, 5).map(o => o[1]);
    };
    const draw = () => {
      const posts = commStore.list().filter(p => tp === 'all' || p.tp === tp); const mine = commStore.mine(); const sg = suggest();
      $app.innerHTML = `<div class="wrap"><div class="crumb"><button data-go="home">${UIC('home', 16)} ${A.t(L.home)}</button></div><h1>${A.t(L.comm)}</h1><p class="lead">${A.t(L.commIntro)}</p>
        <div class="fb cm-demo">ℹ️ ${A.t(T.demo)}</div>
        <details class="more"><summary>📜 ${A.t(T.rules)}</summary><ul>${T.rulesL.map(r => `<li>${A.t(r)}</li>`).join('')}</ul></details>
        <input class="search cm-q" value="${A.esc(q)}" placeholder="${A.t(T.searchPh)}" aria-label="${A.t(T.yourQ)}">
        <div class="cm-sgs">${sg.length ? `<small>${A.t(T.maybe)}</small>${sg.join('')}` : ''}</div>
        <p><button class="btn cm-ask">✍️ ${A.t(T.ask)}</button></p>
        ${form ? `<form class="panel cm-form"><label>${A.t(T.nick)}<input class="cm-nick" maxlength="16" value="${A.esc((S.commNick || '').slice(0, 16))}" autocomplete="off"></label><label>${A.t(T.topic)}<select class="cm-tp">${TOPICS.map(([k, ic, t]) => `<option value="${k}">${ic} ${A.t(t)}</option>`).join('')}</select></label><label>${A.t(T.yourQ)}<textarea class="cm-text" rows="3" maxlength="300">${A.esc(draft || q)}</textarea></label>${err ? `<div class="fb bad">${A.t(T[err])}</div>` : ''}<button class="btn">${A.t(T.send)}</button></form>` : ''}
        ${mine.length ? `<h3>${A.t(T.mine)}</h3>${mine.map(p => `<div class="cm-post pend"><b>${A.esc(p.q)}</b><small>${A.t(T.waiting)}</small></div>`).join('')}` : ''}
        <h3>${A.t(T.answers)}</h3><div class="seg cm-tps"><button class="${tp === 'all' ? 'on' : ''}" data-tp="all">${A.t(T.all)}</button>${TOPICS.map(([k, ic, t]) => `<button class="${tp === k ? 'on' : ''}" data-tp="${k}">${ic} ${A.t(t)}</button>`).join('')}</div>
        <div class="cm-list">${posts.map(p => `<details class="cm-post" id="cm-${p.id}"><summary><b>${A.esc(txt(p.q))}</b><small>${A.esc(p.nick || '')}</small></summary><p><b>${A.t(T.answer)}:</b> ${A.esc(txt(p.a) || '')}</p><button class="btn small ghost cm-rep" data-rep="${p.id}">${A.t(T.report)}</button></details>`).join('')}</div>
        <details class="more cm-mod" ${mod ? 'open' : ''}><summary>🛡️ ${A.t(T.modT)}</summary><p class="muted">${A.t(T.modI)}</p>${mine.length ? mine.map(p => `<div class="cm-post pend" data-m="${p.id}"><b>${A.esc(p.q)}</b><small>${A.esc(p.nick)} · ${p.tp}</small><textarea class="cm-ans" rows="2" placeholder="${A.t(T.modAns)}"></textarea><div class="row"><button class="btn small cm-ok">${A.t(T.approve)}</button><button class="btn small ghost cm-no">${A.t(T.reject)}</button></div></div>`).join('') : `<p>${A.t(T.none)}</p>`}</details></div>`;
      A.bindGo($app);
      const qi = $app.querySelector('.cm-q'); qi.oninput = () => { q = qi.value; const box = $app.querySelector('.cm-sgs'); const s2 = suggest(); box.innerHTML = s2.length ? `<small>${A.t(T.maybe)}</small>${s2.join('')}` : ''; A.bindGo(box); bindOpen(); };
      const bindOpen = () => $app.querySelectorAll('[data-open]').forEach(b => b.onclick = () => { tp = 'all'; const id = b.dataset.open; draw(); const d = document.getElementById('cm-' + id); if (d) { d.open = true; d.scrollIntoView({ block: 'center' }); } });
      bindOpen();
      $app.querySelector('.cm-ask').onclick = () => { form = !form; err = null; draft = ''; draw(); };
      $app.querySelectorAll('[data-tp]').forEach(b => b.onclick = () => { tp = b.dataset.tp; draw(); });
      $app.querySelectorAll('[data-rep]').forEach(b => b.onclick = () => { commStore.report(b.dataset.rep); A.toast('🚩 ' + A.t(T.reported)); });
      const f = $app.querySelector('.cm-form');
      if (f) f.onsubmit = e => { e.preventDefault(); const text = f.querySelector('.cm-text').value.trim(); const nick = (f.querySelector('.cm-nick').value.trim() || 'Explorer').slice(0, 16); draft = text;
        err = screen(text) || (screen(nick + ' padding text') === 'pii' ? 'pii' : null); if (err) { A.play('bad'); draw(); return; }
        S.commNick = nick; A.save(); commStore.submit({ q: text, nick, tp: f.querySelector('.cm-tp').value }); form = false; q = ''; draft = ''; A.play('ok'); A.toast('✅ ' + A.t(T.sent)); draw(); };
      const md = $app.querySelector('.cm-mod'); md.ontoggle = () => { mod = md.open; };
      $app.querySelectorAll('[data-m]').forEach(box => { const id = box.dataset.m;
        box.querySelector('.cm-ok').onclick = () => { const a = box.querySelector('.cm-ans').value.trim(); if (!a) { box.querySelector('.cm-ans').focus(); return; } commStore.moderate(id, 'ok', a); mod = true; draw(); };
        box.querySelector('.cm-no').onclick = () => { commStore.moderate(id, 'rejected'); mod = true; draw(); }; });
    };
    draw();
  }
  Object.assign(V9, { community, commStore, commScreen: screen });
})();
