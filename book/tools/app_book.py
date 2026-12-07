"""Make the in-app course files from the built book.
Input:  book/build/app/<vol>-<lang>.json (from build_book.py) and book/<vol>/<lang>/chNN.md
Output: web/book/<vol>/<lang>/index.json   chapter list (title, words, minutes, sections)
        web/book/<vol>/<lang>/chNN.json    {n, title, html, rq:[{q,a}]}
The review questions are taken out of the chapter HTML and given separately, so the app can quiz on them.
Usage: python3 tools/app_book.py vol1"""
import html as H, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(ROOT), 'web', 'book')


def inline(md):
    s = H.escape(md, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', s)
    return s


def review(md):
    """Return [(question, answer)] from the last numbered list before the answers box, and the answers box."""
    m = re.search(r'\n::: \{\.answers\}\n(.*?)\n:::', md, re.S)
    if not m:
        return []
    answers = re.findall(r'^(\d+)\.\s+(.+)$', m.group(1), re.M)
    before = md[:m.start()]
    h = [x for x in re.finditer(r'^## .+$', before, re.M)][-1]
    qs = re.findall(r'^(\d+)\.\s+(.+)$', before[h.end():], re.M)
    amap = {int(n): a for n, a in answers}
    return [{'q': inline(q), 'a': inline(amap.get(int(n), ''))} for n, q in qs]


def div_end(body, start):
    """Index just after the </div> that closes the <div> starting at start."""
    depth = 0
    for m in re.finditer(r'<div\b|</div>', body[start:]):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0:
            return start + m.end()
    return len(body)


def strip_review(body):
    """Remove the review questions section (its heading, the question list and the answers box). Keep what follows."""
    a = body.find('<div class="box answers">')
    if a < 0:
        return body
    s = body.rfind('<section id=', 0, a)
    return body[:s] + '<section class="level2">' + body[div_end(body, a):]


def sections(body):
    return [{'id': i, 't': H.unescape(re.sub('<[^>]+>', '', t))} for i, t in re.findall(r'<section id="([^"]+)" class="level2">\s*<h2>(.*?)</h2>', body, re.S)]


def run(vol):
    for lang in ('en', 'pt', 'es'):
        src = os.path.join(ROOT, 'build', 'app', f'{vol}-{lang}.json')
        if not os.path.exists(src):
            continue
        d = json.load(open(src))
        meta = json.load(open(os.path.join(ROOT, vol, 'book.json')))
        od = os.path.join(OUT, vol, lang)
        os.makedirs(od, exist_ok=True)
        idx = []
        for c in d['chapters']:
            n = c['n']
            md = open(os.path.join(ROOT, vol, lang, f'ch{n:02d}.md')).read()
            rq = review(md)
            body = strip_review(c['html'])
            secs = [s for s in sections(body)]
            json.dump({'n': n, 'title': c['title'], 'html': body, 'rq': rq}, open(os.path.join(od, f'ch{n:02d}.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
            idx.append({'n': n, 'title': c['title'], 'words': c['words'], 'min': max(5, round(c['words'] / 200)), 'rq': len(rq), 'sec': secs})
        json.dump({'vol': vol, 'lang': lang, 'title': meta['title'][lang], 'sub': meta['subtitle'][lang], 'planned': len(meta['chapters']), 'chapters': idx}, open(os.path.join(od, 'index.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
        print(f'{vol} {lang}: {len(idx)} chapters, {sum(len(open(os.path.join(od, f)).read()) for f in os.listdir(od)) // 1024} KB')


if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else 'vol1')
