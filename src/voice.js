/* TechQuest Voice check: finds out why read-aloud / video narration is silent on a device and says how to fix it. */
(function () {
  const L = {
    title: ["🗣️ Sound & voice check", "🗣️ Teste de som e voz", "🗣️ Prueba de sonido y voz"],
    intro: ["Let's find out why you can't hear the voice. Tap the two tests.", "Vamos descobrir por que você não ouve a voz. Toque nos dois testes.", "Descubramos por qué no oyes la voz. Toca las dos pruebas."],
    t1: ["1. Sound test", "1. Teste de som", "1. Prueba de sonido"], t1b: ["🔔 Play a jingle", "🔔 Tocar uma musiquinha", "🔔 Tocar una melodía"],
    heard: ["Did you hear it?", "Você ouviu?", "¿La oíste?"], yes: ["👍 Yes", "👍 Sim", "👍 Sí"], no: ["👎 No", "👎 Não", "👎 No"],
    sndNo: ["No sound at all: turn the volume up (side buttons), turn off Silent/Do Not Disturb, check Bluetooth headphones, and make sure 🔊 Sound effects is on in Settings.", "Nenhum som: aumente o volume (botões laterais), desligue o modo Silencioso/Não perturbe, confira fones Bluetooth e veja se 🔊 Efeitos sonoros está ligado nas Configurações.", "Ningún sonido: sube el volumen (botones laterales), quita el modo Silencio/No molestar, revisa audífonos Bluetooth y que 🔊 Efectos de sonido esté activado en Ajustes."],
    sndYes: ["✅ Sound works.", "✅ O som funciona.", "✅ El sonido funciona."],
    t2: ["2. Voice test", "2. Teste de voz", "2. Prueba de voz"], t2b: ["🗣️ Say hello", "🗣️ Dizer olá", "🗣️ Decir hola"],
    hello: ["Hi! I am Bit, your TechQuest robot. If you can hear me, the voice works!", "Oi! Eu sou o Bit, o robô do TechQuest. Se você me ouve, a voz funciona!", "¡Hola! Soy Bit, el robot de TechQuest. ¡Si me oyes, la voz funciona!"],
    trying: ["Talking… (trying every voice on this device)", "Falando… (testando cada voz deste aparelho)", "Hablando… (probando cada voz de este dispositivo)"],
    vOk: ["✅ The voice works! Read aloud and video narration will talk.", "✅ A voz funciona! A leitura em voz alta e a narração dos vídeos vão falar.", "✅ ¡La voz funciona! La lectura en voz alta y la narración de los videos hablarán."],
    vNo: ["❌ The voice did not start here.", "❌ A voz não começou aqui.", "❌ La voz no empezó aquí."],
    facts: ["What this device says", "O que este aparelho informa", "Lo que dice este dispositivo"],
    fApi: ["Text-to-speech in this browser", "Leitura de texto neste navegador", "Lectura de texto en este navegador"],
    fVoices: ["Voices installed (all languages)", "Vozes instaladas (todos os idiomas)", "Voces instaladas (todos los idiomas)"],
    fLang: ["Voices for", "Vozes em", "Voces en"],
    fFrame: ["Opened inside another app's viewer", "Aberto dentro do visualizador de outro app", "Abierto dentro del visor de otra app"],
    ys: ["yes", "sim", "sí"], ns: ["no", "não", "no"],
    fix: ["How to fix it", "Como resolver", "Cómo solucionarlo"],
    aViewer: ["📲 This viewer can't talk. Open TechQuest in a normal browser: Chrome (Android, Windows, Chromebook) or Safari (iPhone, iPad, Mac), using your TechQuest web link, or install the app from there. Everything else keeps your progress with a save code (⚙️ Settings).", "📲 Este visualizador não fala. Abra o TechQuest num navegador normal: Chrome (Android, Windows, Chromebook) ou Safari (iPhone, iPad, Mac), pelo link do TechQuest na web, ou instale o app por lá. Leve seu progresso com um código de salvamento (⚙️ Configurações).", "📲 Este visor no habla. Abre TechQuest en un navegador normal: Chrome (Android, Windows, Chromebook) o Safari (iPhone, iPad, Mac), con tu enlace web de TechQuest, o instala la app desde ahí. Lleva tu progreso con un código de guardado (⚙️ Ajustes)."],
    aNoLang: ["🗂️ There is no voice for this language yet. Add one (free):", "🗂️ Ainda não há voz para este idioma. Adicione uma (grátis):", "🗂️ Todavía no hay voz para este idioma. Agrega una (gratis):"],
    how: [
      ["🤖 Android: Settings → System → Languages → Text-to-speech output → Speech Services by Google → ⚙️ → Install voice data → pick the language.", "🤖 Android: Configurações → Sistema → Idiomas → Saída de conversão de texto em voz → Serviços de voz do Google → ⚙️ → Instalar dados de voz → escolha o idioma.", "🤖 Android: Ajustes → Sistema → Idiomas → Salida de texto a voz → Servicios de voz de Google → ⚙️ → Instalar datos de voz → elige el idioma."],
      ["🍎 iPhone / iPad: Settings → Accessibility → Spoken Content → Voices → pick the language → download a voice.", "🍎 iPhone / iPad: Ajustes → Acessibilidade → Conteúdo Falado → Vozes → escolha o idioma → baixe uma voz.", "🍎 iPhone / iPad: Ajustes → Accesibilidad → Contenido leído → Voces → elige el idioma → descarga una voz."],
      ["🪟 Windows: Settings → Time & language → Speech → Add voices. Then restart the browser.", "🪟 Windows: Configurações → Hora e idioma → Fala → Adicionar vozes. Depois reinicie o navegador.", "🪟 Windows: Configuración → Hora e idioma → Voz → Agregar voces. Luego reinicia el navegador."],
      ["💻 Mac: System Settings → Accessibility → Spoken Content → System voice → Manage Voices.", "💻 Mac: Ajustes do Sistema → Acessibilidade → Conteúdo Falado → Voz do sistema → Gerenciar vozes.", "💻 Mac: Ajustes del Sistema → Accesibilidad → Contenido leído → Voz del sistema → Gestionar voces."],
      ["🐧 Linux: install speech-dispatcher and espeak-ng (sudo apt install speech-dispatcher espeak-ng), or use Chrome, which has online voices.", "🐧 Linux: instale speech-dispatcher e espeak-ng (sudo apt install speech-dispatcher espeak-ng), ou use o Chrome, que tem vozes online.", "🐧 Linux: instala speech-dispatcher y espeak-ng (sudo apt install speech-dispatcher espeak-ng), o usa Chrome, que tiene voces en línea."],
    ],
    aGen: ["🔊 Also check: volume up, Silent mode off (iPhone), Bluetooth headphones connected or off, and try another browser.", "🔊 Confira também: volume alto, modo Silencioso desligado (iPhone), fones Bluetooth conectados ou desligados, e tente outro navegador.", "🔊 Revisa también: volumen alto, modo Silencio apagado (iPhone), audífonos Bluetooth conectados o apagados, y prueba otro navegador."],
    still: ["Until then, videos play with music and subtitles, and Read along shows each sentence for you.", "Enquanto isso, os vídeos tocam com música e legendas, e o Acompanhar mostra cada frase para você.", "Mientras tanto, los videos suenan con música y subtítulos, y Seguir la lectura te muestra cada frase."],
    close: ["Close", "Fechar", "Cerrar"], btn: ["Voice check", "Testar a voz", "Probar la voz"],
  };
  const LN = { en: 'English', pt: 'Português (Brasil)', es: 'Español' };
  function open(A) {
    const t = A.t, lang = A.S.lang || 'en'; FX.unlock();
    const d = document.createElement('div'); d.className = 'vc-wrap'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', t(L.title));
    let voiceRes = null, sndRes = null;
    const draw = () => {
      const I = FX.voiceInfo(lang);
      const row = (k, v, good) => `<div class="vc-f"><span>${k}</span><b class="${good ? 'g' : 'r'}">${v}</b></div>`;
      const viewerBad = !I.api || I.total === 0 || I.webview || (I.frame && voiceRes === false);
      const advice = [];
      if (voiceRes !== true) {
        if (viewerBad) advice.push(`<p>${t(L.aViewer)}</p>`);
        if (I.api && I.total > 0 && I.forLang === 0) advice.push(`<p>${t(L.aNoLang)}</p>`);
        advice.push(`<ul class="vc-how">${L.how.map((h, i) => { const mine = (i === 0 && I.android) || (i === 1 && I.ios); return `<li class="${mine ? 'mine' : ''}">${t(h)}</li>`; }).join('')}</ul><p>${t(L.aGen)}</p><p class="vc-still">${t(L.still)}</p>`);
      }
      d.innerHTML = `<div class="vc-card"><button class="vc-x" aria-label="${t(L.close)}">✕</button><h2>${t(L.title)}</h2><p>${t(L.intro)}</p>
        <div class="vc-step"><b>${t(L.t1)}</b><button class="btn vc-snd">${t(L.t1b)}</button>${sndRes === 'ask' ? `<div class="vc-ask">${t(L.heard)} <button class="btn small vc-y">${t(L.yes)}</button><button class="btn small ghost vc-n">${t(L.no)}</button></div>` : ''}${sndRes === 'yes' ? `<div class="fb good">${t(L.sndYes)}</div>` : ''}${sndRes === 'no' ? `<div class="fb bad">${t(L.sndNo)}</div>` : ''}</div>
        <div class="vc-step"><b>${t(L.t2)}</b><button class="btn vc-vo" ${I.api ? '' : 'disabled'}>${t(L.t2b)}</button><div class="vc-vr" aria-live="polite">${voiceRes === 'wait' ? `<div class="fb">${t(L.trying)}</div>` : voiceRes === true ? `<div class="fb good">${t(L.vOk)}</div>` : voiceRes === false || !I.api ? `<div class="fb bad">${t(L.vNo)}</div>` : ''}</div></div>
        <details class="vc-facts" ${voiceRes === false ? 'open' : ''}><summary>${t(L.facts)}</summary>${row(t(L.fApi), I.api ? t(L.ys) : t(L.ns), I.api)}${row(t(L.fVoices), I.total, I.total > 0)}${row(t(L.fLang) + ' ' + LN[lang], I.forLang + (I.names.length ? ' · ' + A.esc(I.names.join(', ')) : ''), I.forLang > 0)}${row(t(L.fFrame), I.frame || I.webview ? t(L.ys) : t(L.ns), !(I.frame || I.webview))}</details>
        ${voiceRes === true || voiceRes === null && sndRes === null ? '' : `<h3>${t(L.fix)}</h3>${advice.join('')}`}
        <div class="row"><button class="btn ghost vc-c">${t(L.close)}</button></div></div>`;
      const close = () => { FX.stopSpeech(); d.remove(); };
      d.querySelector('.vc-x').onclick = close; d.querySelector('.vc-c').onclick = close; d.onclick = e => { if (e.target === d) close(); };
      d.querySelector('.vc-snd').onclick = () => { FX.unlock(); FX.setSound(true); FX.play('win'); FX.setSound(A.S.sound !== false); sndRes = 'ask'; draw(); };
      const y = d.querySelector('.vc-y'), n = d.querySelector('.vc-n'); if (y) y.onclick = () => { sndRes = 'yes'; draw(); }; if (n) n.onclick = () => { sndRes = 'no'; draw(); };
      const vo = d.querySelector('.vc-vo');
      if (vo) vo.onclick = () => { FX.unlock(); voiceRes = 'wait'; FX.speakList(FX.sentences(t(L.hello)), lang, { onsentence: () => { if (voiceRes !== true) { voiceRes = true; draw(); } }, onend: () => { if (voiceRes !== true) { voiceRes = true; draw(); } }, onfail: () => { voiceRes = false; draw(); } }); draw(); };
    };
    draw(); document.body.appendChild(d);
  }
  window.VOICECHECK = { open, L };
  window.TQ_STRINGS = Object.assign(window.TQ_STRINGS || {}, { voice: L });
})();
