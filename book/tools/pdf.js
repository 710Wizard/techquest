// Render book/build/<vol>-<lang>.html to a print-ready 7x10 in PDF: full-bleed cover + body with running footer and page numbers.
// Also saves the cover as PNG for the EPUB. Needs qpdf to join cover and body.
const {chromium} = require(process.env.PW || 'playwright'); const path = require('path'); const {execFileSync} = require('child_process');
(async () => {
  const [vol, ...langs] = process.argv.slice(2); const B = path.join(__dirname, '..', 'build'); const b = await chromium.launch();
  for (const lang of langs.length ? langs : ['en', 'pt', 'es']) {
    const src = 'file://' + path.join(B, `${vol}-${lang}.html`); const out = path.join(B, `TechQuest-${vol.replace('vol', 'Vol')}-${lang.toUpperCase()}.pdf`);
    // cover
    const c = await b.newPage({ viewport: { width: 672, height: 960 }, deviceScaleFactor: 2 }); await c.goto(src);
    await c.evaluate(() => { document.body.style.margin = '0'; const s = document.querySelector('.cover'); Object.assign(s.style, { height: '10in', width: '7in', borderRadius: '0', breakAfter: 'auto' }); [...document.body.children].forEach(e => { if (e !== s) e.remove(); }); });
    await c.pdf({ path: out + '.cover', width: '7in', height: '10in', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 }, pageRanges: '1' });
    await (await c.$('.cover')).screenshot({ path: path.join(B, `cover-${vol}-${lang}.png`) });
    // body
    const p = await b.newPage(); await p.goto(src); await p.waitForTimeout(300); const title = await p.title();
    await p.evaluate(() => document.querySelector('.cover').remove());
    await p.pdf({ path: out + '.body', width: '7in', height: '10in', printBackground: true,
      margin: { top: '0.7in', bottom: '0.8in', left: '0.72in', right: '0.72in' }, displayHeaderFooter: true, headerTemplate: '<span></span>',
      footerTemplate: `<div style="font-family:'Fira Sans',sans-serif;font-size:7.5pt;color:#64748b;width:100%;padding:0 0.72in;display:flex;justify-content:space-between"><span>TechQuest · ${title}</span><span class="pageNumber"></span></div>` });
    execFileSync('qpdf', ['--empty', '--pages', out + '.cover', out + '.body', '--', out]);
    require('fs').unlinkSync(out + '.cover'); require('fs').unlinkSync(out + '.body');
    console.log('pdf', lang, path.basename(out));
  }
  await b.close();
})();
