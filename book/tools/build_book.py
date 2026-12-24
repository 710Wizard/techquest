"""TechQuest Library: one-source book builder.
Source: book/<vol>/<lang>/chNN.md (Pandoc Markdown with fenced divs for callouts) + figures from tools/figures.py.
Outputs in book/build/:
  <vol>-<lang>.html   print HTML (rendered to PDF by tools/pdf.js with Chromium)
  TechQuest-<Vol>-<LANG>.epub
  app/<vol>-<lang>.json   chapter HTML for the app's Read mode
Usage: python3 tools/build_book.py vol1 [en pt es]"""
import json, os, re, subprocess, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, 'build')
LABELS = {
    'en': {'objectives': 'In this chapter you will learn to', 'field': 'In the field', 'exam': 'Exam tip', 'try': 'Try it', 'oops': 'Common mistake', 'terms': 'Key terms', 'answers': 'Answers', 'app': 'Practice in the app', 'contents': 'Contents', 'chapter': 'Chapter', 'figure': 'Figure', 'appendix': 'Appendix'},
    'pt': {'objectives': 'Neste capítulo você vai aprender a', 'field': 'Na prática', 'exam': 'Dica de prova', 'try': 'Mão na massa', 'oops': 'Erro comum', 'terms': 'Termos-chave', 'answers': 'Respostas', 'app': 'Pratique no app', 'contents': 'Sumário', 'chapter': 'Capítulo', 'figure': 'Figura', 'appendix': 'Apêndice'},
    'es': {'objectives': 'En este capítulo aprenderás a', 'field': 'En la práctica', 'exam': 'Consejo de examen', 'try': 'Manos a la obra', 'oops': 'Error común', 'terms': 'Términos clave', 'answers': 'Respuestas', 'app': 'Practica en la app', 'contents': 'Contenido', 'chapter': 'Capítulo', 'figure': 'Figura', 'appendix': 'Apéndice'},
}

def pandoc(md, to, extra=()):
    r = subprocess.run(['pandoc', '-f', 'markdown+fenced_divs+pipe_tables+header_attributes+implicit_figures', '-t', to, '--wrap=none', *extra], input=md, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr)
    return r.stdout

def chapters(vol, lang):
    meta = json.load(open(os.path.join(ROOT, vol, 'book.json')))
    files = [os.path.join(ROOT, vol, lang, c['file']) for c in meta['chapters'] if os.path.exists(os.path.join(ROOT, vol, lang, c['file']))]
    return meta, files

SUMMARY_RE = re.compile(r'^## (Chapter summary|Resumo do capítulo|Resumen del capítulo)\s*$', re.M)

CODE_LINE = re.compile(r'^( {2,})`([^`]+)`[ \t]*$')

def code_lines(md):
    """Lab code is written one command per line as `code` under a list item. Turn each run of such
    lines into a fenced code block so indentation survives and readers can copy it as-is."""
    lines, out, i = md.split('\n'), [], 0
    while i < len(lines):
        m = CODE_LINE.match(lines[i])
        if not m:
            out.append(lines[i]); i += 1; continue
        ind, block = m.group(1), []
        while i < len(lines):
            mm = CODE_LINE.match(lines[i])
            if not mm or mm.group(1) != ind: break
            block.append(mm.group(2)); i += 1
        out += ['', ind + '```', *[ind + b for b in block], ind + '```', '']
    return '\n'.join(out)

def with_practice(md, f):
    """Merge practice/<chNN>.md (extra labs and scenarios) just before the chapter summary."""
    pf = os.path.join(os.path.dirname(f), 'practice', os.path.basename(f))
    if not os.path.exists(pf): return md
    # wrapped in a .practice div: shown in the book and the app, but not narrated (keeps the recorded chapter audio valid)
    extra = '::: {.practice}\n' + code_lines(open(pf).read().strip()) + '\n:::\n\n'
    m = SUMMARY_RE.search(md)
    return md[:m.start()] + extra + md[m.start():] if m else md + '\n\n' + extra

def appendix_of(meta, f):
    for c in meta['chapters']:
        if c['file'] == os.path.basename(f): return c.get('appendix')
    return None

def number_figures(body, lang, chap_no):
    n = [0]
    def rep(m):
        n[0] += 1; return m.group(1) + f"<span class='fig-no'>{LABELS[lang]['figure']} {chap_no}.{n[0]}</span> "
    return re.sub(r'(<figcaption[^>]*>)', rep, body)

def inline_svgs(body, lang):
    figdir = os.path.join(BUILD, 'fig', lang)
    def rep(m):
        p = os.path.join(figdir, os.path.basename(m.group(1)))
        svg = open(p).read() if os.path.exists(p) else f"<p>[missing figure {m.group(1)}]</p>"
        return f"<div class='svgfig' data-fig='{os.path.splitext(os.path.basename(m.group(1)))[0]}'>{svg}</div>"
    return re.sub(r'<img src="fig/([^"]+)"[^>]*/?>', rep, body)

def boxes(body, lang):
    for k in ('objectives', 'field', 'exam', 'try', 'oops', 'terms', 'answers', 'app'):
        body = body.replace(f'<div class="{k}">', f'<div class="box {k}"><div class="box-h">{LABELS[lang][k]}</div>')
    return body

def build(vol, lang):
    meta, files = chapters(vol, lang)
    L = meta['title'][lang]; sub = meta['subtitle'][lang]
    chaps = []
    i = 0
    for f in files:
        md = with_practice(open(f).read(), f); ap = appendix_of(meta, f)
        if not ap: i += 1
        n = ap or i
        body = pandoc(md, 'html5', ['--section-divs'])
        body = boxes(inline_svgs(number_figures(body, lang, n), lang), lang)
        title = re.match(r'#\s+(.+?)(\s*\{.*\})?\n', md).group(1)
        chaps.append({'n': n, 'title': title, 'html': body, 'words': len(re.findall(r'\w+', md)), 'label': (LABELS[lang]['appendix'] if ap else LABELS[lang]['chapter']) + f' {n}'})
    css = open(os.path.join(ROOT, 'tools', 'book.css')).read()
    toc = ''.join(f"<li><span class='toc-n'>{c['n']}</span> {html.escape(c['title'])}</li>" for c in chaps)
    cover = open(os.path.join(ROOT, 'tools', 'cover.html')).read().replace('{{TITLE}}', html.escape(L)).replace('{{SUB}}', html.escape(sub)).replace('{{VOL}}', html.escape(meta['volume'][lang])).replace('{{SERIES}}', html.escape(meta['series'][lang])).replace('{{ED}}', html.escape(meta['edition'][lang]))
    doc = f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{html.escape(L)}</title><style>{css}</style></head><body>
{cover}
<section class="front"><h1 class="toc-h">{LABELS[lang]['contents']}</h1><ol class="toc">{toc}</ol>
<p class="legal">{meta['legal'][lang]}</p></section>
{''.join(f"<article class='chapter' data-ch='{c['n']}'><div class='ch-label'>{c['label']}</div>{c['html']}</article>" for c in chaps)}
</body></html>"""
    os.makedirs(BUILD, exist_ok=True)
    out = os.path.join(BUILD, f'{vol}-{lang}.html'); open(out, 'w').write(doc)
    # app JSON
    os.makedirs(os.path.join(BUILD, 'app'), exist_ok=True)
    json.dump({'vol': vol, 'lang': lang, 'title': L, 'chapters': [{k: c[k] for k in ('n', 'title', 'html', 'words')} for c in chaps if isinstance(c['n'], int)], 'apps': [{k: c[k] for k in ('n', 'title', 'html', 'words')} for c in chaps if not isinstance(c['n'], int)]}, open(os.path.join(BUILD, 'app', f'{vol}-{lang}.json'), 'w'), ensure_ascii=False)
    # EPUB: figures as files, callout labels as headings
    tmp = os.path.join(BUILD, f'epub-{lang}'); os.makedirs(tmp, exist_ok=True)
    mds = []
    for f in files:
        md = with_practice(open(f).read(), f).replace('](fig/', f'](' + os.path.join(BUILD, 'fig', lang) + '/')
        for k in LABELS[lang]:
            md = md.replace(f'::: {{.{k}}}\n', f'::: {{.box .{k}}}\n**{LABELS[lang][k]}**\n\n') if k in ('objectives', 'field', 'exam', 'try', 'oops', 'terms', 'answers', 'app') else md
        mds.append(md)
    md_all = '\n\n'.join(mds)
    epub = os.path.join(BUILD, f"TechQuest-{meta['short']}-{lang.upper()}.epub")
    cover_png = os.path.join(BUILD, f'cover-{vol}-{lang}.png')
    extra = ['-o', epub, '--toc', '--toc-depth=2', '--split-level=1', '-M', f'title={L}', '-M', f'subtitle={sub}', '-M', 'author=TechQuest', '-M', f'lang={lang}', '--css', os.path.join(ROOT, 'tools', 'epub.css')]
    if os.path.exists(cover_png): extra += ['--epub-cover-image', cover_png]
    r = subprocess.run(['pandoc', '-f', 'markdown+fenced_divs+pipe_tables+header_attributes+implicit_figures', '-t', 'epub3', *extra], input=md_all, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr)
    words = sum(c['words'] for c in chaps)
    print(f'{vol} {lang}: {len(chaps)} chapter(s), {words:,} words → {os.path.basename(out)}, {os.path.basename(epub)}')

if __name__ == '__main__':
    vol = sys.argv[1] if len(sys.argv) > 1 else 'vol1'
    for lang in (sys.argv[2:] or ['en', 'pt', 'es']):
        build(vol, lang)
