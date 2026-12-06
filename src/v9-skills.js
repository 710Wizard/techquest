/* Beta 1.2: Printable skills record (#skills). Built only from the progress stored on this device: lessons finished,
   labs completed, pathway progress, the final exam, badges and up to 5 portfolio lines the learner writes. Nothing is sent
   anywhere. The learner chooses whether their name appears. Print / Save as PDF in a browser; inside the Claude artifact
   viewer (where printing is blocked) it downloads a standalone .html copy through the downloads capability instead. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9;
  const L = {
    title: TL(`Skills record|Registro de habilidades|Registro de habilidades`),
    intro: TL(`A one-page summary of what you've practiced in TechQuest, to attach to a résumé or show in an interview. It's made from the progress saved on this device; nothing is sent anywhere.|Um resumo de uma página do que você praticou no TechQuest, para anexar ao currículo ou mostrar numa entrevista. Ele é feito com o progresso salvo neste aparelho; nada é enviado.|Un resumen de una página de lo que practicaste en TechQuest, para adjuntar al currículum o mostrar en una entrevista. Se hace con el progreso guardado en este equipo; no se envía nada.`),
    showName: TL(`Show my name on the record|Mostrar meu nome no registro|Mostrar mi nombre en el registro`),
    noName: TL(`TechQuest learner|Aluno(a) do TechQuest|Estudiante de TechQuest`),
    port: TL(`Portfolio: what you built or solved|Portfólio: o que você construiu ou resolveu|Portafolio: lo que construiste o resolviste`),
    portHelp: TL(`Up to 5 short lines, in your own words. Saved only on this device.|Até 5 linhas curtas, com suas palavras. Salvas só neste aparelho.|Hasta 5 líneas cortas, con tus palabras. Guardadas solo en este equipo.`),
    ph: [TL(`Example: Found a password-guessing attack in a day of logs and wrote the incident note (TechQuest log-triage lab)|Exemplo: Achei um ataque de tentativa de senha num dia de logs e escrevi a nota do incidente (laboratório de triagem de logs do TechQuest)|Ejemplo: Encontré un ataque de adivinación de contraseñas en un día de registros y escribí la nota del incidente (laboratorio de triaje de registros de TechQuest)`), TL(`Example: Set up a home network with a guest Wi-Fi and WPA3|Exemplo: Montei uma rede doméstica com Wi-Fi de visitantes e WPA3|Ejemplo: Armé una red doméstica con Wi-Fi de invitados y WPA3`)],
    sum: TL(`Summary|Resumo|Resumen`), lessons: TL(`lessons finished|lições concluídas|lecciones terminadas`), labs: TL(`hands-on labs completed|laboratórios práticos concluídos|laboratorios prácticos completados`), exam: TL(`final exam best score|melhor nota na prova final|mejor nota del examen final`),
    paths: TL(`Career pathways|Trilhas de carreira|Rutas profesionales`), labsT: TL(`Labs completed|Laboratórios concluídos|Laboratorios completados`), secs: TL(`Lessons by topic|Lições por tema|Lecciones por tema`), badges: TL(`Badges|Selos|Insignias`),
    none: TL(`None yet.|Nenhum ainda.|Ninguno todavía.`),
    honest: TL(`Self-paced practice record generated on the learner's device by TechQuest, a free learning app. It is not a certification and is not issued or endorsed by CompTIA, Cisco, Microsoft, Google or any other vendor.|Registro de prática no próprio ritmo, gerado no aparelho do aluno pelo TechQuest, um app de estudo grátis. Não é uma certificação e não é emitido nem endossado por CompTIA, Cisco, Microsoft, Google ou outro fabricante.|Registro de práctica a ritmo propio, generado en el equipo del estudiante por TechQuest, una app de estudio gratis. No es una certificación y no es emitido ni respaldado por CompTIA, Cisco, Microsoft, Google ni otro fabricante.`),
    print: TL(`Print / Save as PDF|Imprimir / Salvar em PDF|Imprimir / Guardar como PDF`), dl: TL(`Download as a web page|Baixar como página web|Descargar como página web`),
    dlOk: TL(`Saved. Open the file and use your browser's Print to make a PDF.|Salvo. Abra o arquivo e use Imprimir do navegador para gerar o PDF.|Guardado. Abre el archivo y usa Imprimir del navegador para crear el PDF.`),
    dlFail: TL(`This view can't save files. Open TechQuest in your browser or the installed app.|Esta tela não consegue salvar arquivos. Abra o TechQuest no navegador ou no app instalado.|Esta vista no puede guardar archivos. Abre TechQuest en el navegador o en la app instalada.`),
    date: TL(`Generated|Gerado em|Generado el`), home: TL(`Home|Início|Inicio`), open: TL(`Skills record|Registro de habilidades|Registro de habilidades`),
    openD: TL(`One printable page with your lessons, labs, pathways and portfolio, for your résumé.|Uma página para imprimir com suas lições, laboratórios, trilhas e portfólio, para o currículo.|Una página para imprimir con tus lecciones, laboratorios, rutas y portafolio, para tu currículum.`),
  };
  const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
  let DL = null; try { if (window.claude && typeof window.claude.use === 'function') window.claude.use('downloads').then(d => { DL = d; }).catch(() => {}); } catch (e) {}

  function data(A) {
    const S = A.S; const done = A.MODS.filter(x => A.isDone(x.m.id));
    const labs = Object.keys(V9.LABS).filter(id => S.lab && S.lab[id]).map(id => A.t(V9.LABS[id].t));
    const paths = (V9.PATHS || []).map(p => { const mods = V9.pathModsFor(A, p.id) || []; const n = mods.filter(x => A.isDone(x.m.id)).length; return [A.t(p.t), mods.length ? Math.round(n / mods.length * 100) : 0, n, mods.length]; });
    const secs = A.SECS.map(s => [A.t(s.title), s.modules.filter(m => A.isDone(m.id)).map(m => A.t(m.title)), s.modules.length]).filter(x => x[1].length);
    const badges = (window.GAME && GAME.badges ? GAME.badges(A) : []).filter(b => S.badges && S.badges[b.id]).map(b => [A.t(b.name), S.badges[b.id]]);
    const port = (S.portfolio || []).map(x => String(x || '').trim()).filter(Boolean).slice(0, 5);
    return { name: S.skrName === false ? '' : (S.name || ''), done: done.length, total: A.MODS.length, labs, labTotal: Object.keys(V9.LABS).length, paths, secs, badges, port, exam: S.final && S.final.best ? S.final.best : 0, passed: !!(S.final && S.final.passed) };
  }
  // The record itself: plain, light, print-friendly HTML (also used for the downloaded copy).
  function recordHtml(A, d) {
    const e = A.esc, t = x => e(A.t(x));
    return `<div class="skr-page"><header class="skr-h"><div><p class="skr-k">TechQuest · ${t(L.title)}</p><h2 class="skr-n">${e(d.name || A.t(L.noName))}</h2></div><p class="skr-d">${t(L.date)}: ${today()}</p></header>
      <section><h3>${t(L.sum)}</h3><div class="skr-sum"><p><b>${d.done}</b> / ${d.total} ${t(L.lessons)}</p><p><b>${d.labs.length}</b> / ${d.labTotal} ${t(L.labs)}</p><p><b>${d.exam}%</b> ${t(L.exam)}</p></div></section>
      ${d.port.length ? `<section><h3>${t(L.port)}</h3><ul>${d.port.map(x => `<li>${e(x)}</li>`).join('')}</ul></section>` : ''}
      <section><h3>${t(L.paths)}</h3>${d.paths.map(([n, p, k, m]) => `<div class="skr-bar"><span>${e(n)}</span><i style="--w:${p}%"></i><b>${p}%</b><small>${k}/${m}</small></div>`).join('')}</section>
      <section><h3>${t(L.labsT)}</h3>${d.labs.length ? `<ul class="skr-cols">${d.labs.map(x => `<li>${e(x)}</li>`).join('')}</ul>` : `<p>${t(L.none)}</p>`}</section>
      <section><h3>${t(L.secs)}</h3>${d.secs.length ? d.secs.map(([s, ms, n]) => `<p class="skr-sec"><b>${e(s)}</b> <small>(${ms.length}/${n})</small>: ${ms.map(e).join(' · ')}</p>`).join('') : `<p>${t(L.none)}</p>`}</section>
      ${d.badges.length ? `<section><h3>${t(L.badges)}</h3><p>${d.badges.map(([b, dt]) => `${e(b)} <small>(${e(dt)})</small>`).join(' · ')}</p></section>` : ''}
      <footer class="skr-f">${t(L.honest)}</footer></div>`;
  }
  const CSS = `.skr-page{font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#111827;background:#fff;max-width:780px;margin:0 auto;padding:28px 30px;border:1px solid #E5E7EB;border-radius:14px}.skr-page h3{font-size:.8rem;letter-spacing:.06em;text-transform:uppercase;color:#1D4ED8;margin:18px 0 6px;border-bottom:1px solid #E5E7EB;padding-bottom:3px}.skr-h{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;flex-wrap:wrap;border-bottom:3px solid #1D4ED8;padding-bottom:10px}.skr-k{margin:0;font-weight:700;color:#1D4ED8;font-size:.8rem;letter-spacing:.06em;text-transform:uppercase}.skr-n{margin:2px 0 0;font-size:1.6rem;color:#111827}.skr-d{margin:0;color:#4B5563;font-size:.85rem}.skr-sum{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px}.skr-sum p{margin:0;border:1px solid #E5E7EB;border-radius:10px;padding:8px 10px}.skr-sum b{font-size:1.25rem;color:#111827}.skr-bar{display:grid;grid-template-columns:minmax(120px,1.3fr) 2fr auto auto;gap:8px;align-items:center;margin:4px 0;font-size:.88rem}.skr-bar i{height:9px;border-radius:9px;background:linear-gradient(90deg,#1D4ED8 var(--w),#E5E7EB var(--w))}.skr-bar small{color:#4B5563}.skr-cols{columns:2;column-gap:24px;margin:0;padding-left:18px}.skr-page ul{margin:0;padding-left:18px}.skr-sec{margin:3px 0;font-size:.86rem}.skr-sec small,.skr-page small{color:#4B5563}.skr-f{margin-top:18px;border-top:1px solid #E5E7EB;padding-top:8px;font-size:.75rem;color:#4B5563}@media (max-width:520px){.skr-page{padding:18px 16px}.skr-bar{grid-template-columns:1fr auto;}.skr-bar i{grid-column:1/-1;grid-row:2}.skr-bar small{display:none}.skr-cols{columns:1}}@media print{.skr-page{border:0;padding:0;max-width:none}.skr-page section{break-inside:avoid}}`;

  function skillsView($app, A) {
    const S = A.S; S.portfolio = Array.isArray(S.portfolio) ? S.portfolio : [];
    const paint = () => {
      const d = data(A);
      $app.innerHTML = `<div class="wrap"><div class="crumb noprint"><button data-go="home">${UIC('home', 16)} ${A.t(L.home)}</button> › <span>${A.t(L.title)}</span></div><h1 class="noprint">${A.t(L.title)}</h1><p class="lead noprint">${A.t(L.intro)}</p>
        <div class="panel noprint skr-ctl"><label class="row"><input type="checkbox" class="skr-nm" ${S.skrName === false ? '' : 'checked'}> ${A.t(L.showName)}${S.name ? '' : ` <small class="muted">(${A.esc(A.t(L.noName))})</small>`}</label>
          <p><b>${A.t(L.port)}</b><br><small class="muted">${A.t(L.portHelp)}</small></p>${[0, 1, 2, 3, 4].map(i => `<input class="skr-p" data-i="${i}" maxlength="160" value="${A.esc(S.portfolio[i] || '')}" placeholder="${i < 2 ? A.esc(A.t(L.ph[i])) : ''}" aria-label="${A.esc(A.t(L.port))} ${i + 1}">`).join('')}
          <p class="row"><button class="btn small skr-print">${UIC('download', 16)} ${A.t(L.print)}</button><button class="btn small ghost skr-dl">${A.t(L.dl)}</button></p><p class="skr-msg muted" aria-live="polite"></p></div>
        <style>${CSS}</style>${recordHtml(A, d)}</div>`;
      A.bindGo($app);
      const q = s => $app.querySelector(s);
      q('.skr-nm').onchange = () => { S.skrName = q('.skr-nm').checked; A.save(); paint(); };
      $app.querySelectorAll('.skr-p').forEach(i => i.onchange = () => { S.portfolio[+i.dataset.i] = i.value.slice(0, 160); A.save(); paint(); });
      q('.skr-print').onclick = () => { document.body.classList.add('skrp'); const off = () => { document.body.classList.remove('skrp'); window.removeEventListener('afterprint', off); }; window.addEventListener('afterprint', off); try { window.print(); } catch (e) { off(); } setTimeout(off, 60000); };
      q('.skr-dl').onclick = async () => {
        const html = `<!DOCTYPE html><html lang="${['en', 'pt', 'es'][A.li()]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>TechQuest · ${A.esc(A.t(L.title))}</title><style>body{margin:0;padding:16px;background:#F3F4F6}${CSS}</style></head><body>${recordHtml(A, data(A))}</body></html>`;
        const name = `techquest-skills-record-${today()}.html`; let r = 'saved';
        if (DL) { try { await DL.save({ filename: name, data: html }); } catch (e) { r = e && e.code === 'declined' ? 'declined' : 'failed'; } }
        else { try { const url = URL.createObjectURL(new Blob([html], { type: 'text/html' })); const a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 4000); } catch (e) { r = 'failed'; } }
        const m = q('.skr-msg'); if (m) m.textContent = r === 'saved' ? A.t(L.dlOk) : r === 'failed' ? A.t(L.dlFail) : '';
      };
    };
    paint();
  }
  const link = A => `<button class="btn small ghost skr-open noprint" data-go="skills">${UIC('briefcase', 16)} ${A.t(L.open)}</button>`;
  Object.assign(V9, { skillsView, skillsLink: link, skillsData: data, SKILLS_L: L });
})();
