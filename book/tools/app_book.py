"""Make the in-app course files from the built book.
Input:  book/build/app/<vol>-<lang>.json (from build_book.py) and book/<vol>/<lang>/chNN.md
Output: web/book/<vol>/<lang>/index.json   chapter list (title, words, minutes, sections)
        web/book/<vol>/<lang>/chNN.json    {n, title, html, rq:[{q,a}]}
The review questions are taken out of the chapter HTML and given separately, so the app can quiz on them.
Usage: python3 tools/app_book.py vol1"""
import hashlib, html as H, json, os, re, sys
from bs4 import BeautifulSoup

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


SPEAK = ('h1', 'h2', 'h3', 'h4', 'p', 'li', 'figcaption', 'tr')


def tts_text(t):
    t = re.sub(r'\s+', ' ', t).strip()
    t = t.replace('→', ', ').replace('·', ',').replace('×', ' x ').replace('…', '...')
    t = re.sub(r'\s+,', ',', t)
    return t


def tag_speech(body):
    """Mark every block that is read aloud with data-a="k", and return (html, [{k, t}]) in reading order."""
    soup = BeautifulSoup(body, 'lxml')
    segs, k = [], 0
    for el in soup.find_all(True):
        name = el.name
        is_boxh = name == 'div' and 'box-h' in (el.get('class') or [])
        if name not in SPEAK and not is_boxh:
            continue
        if el.find_parent('svg') or el.find_parent('pre') or el.find_parent(class_='practice'):
            continue
        if name == 'li' and el.find('p'):
            continue
        if name == 'p' and el.find_parent(['td', 'th', 'figcaption']):
            continue
        if name == 'tr':
            cells = [tts_text(c.get_text(' ')) for c in el.find_all(['td', 'th'])]
            txt = ', '.join(c for c in cells if c)
        else:
            txt = tts_text(el.get_text(' '))
        if len(txt) < 2:
            continue
        if name in ('h1', 'h2', 'h3', 'h4') or is_boxh:
            if not re.search(r'[.!?:]$', txt):
                txt += ':' if re.search(r'\b(to|a|para|de)$', txt) else '.'
        el['data-a'] = str(k)
        segs.append({'k': k, 't': txt, 'h': 1 if (name in ('h1', 'h2', 'h3') or is_boxh) else 0})
        k += 1
    out = soup.body.decode_contents() if soup.body else str(soup)
    return out, segs


def sections(body):
    out = []
    for tag, t in re.findall(r'(<section\b[^>]*\blevel2\b[^>]*>)\s*<h2\b[^>]*>(.*?)</h2>', body, re.S):
        m = re.search(r'\bid="([^"]+)"', tag)
        if m:
            out.append({'id': m.group(1), 't': H.unescape(re.sub('<[^>]+>', '', t)).strip()})
    return out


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
            body, segs = tag_speech(body)
            secs = [s for s in sections(body)]
            sp = json.dumps(segs, ensure_ascii=False, separators=(',', ':'))
            os.makedirs(os.path.join(od, 'speech'), exist_ok=True)
            open(os.path.join(od, 'speech', f'ch{n:02d}.json'), 'w').write(sp)
            json.dump({'n': n, 'title': c['title'], 'html': body, 'rq': rq}, open(os.path.join(od, f'ch{n:02d}.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
            idx.append({'n': n, 'title': c['title'], 'words': c['words'], 'min': max(5, round(c['words'] / 200)), 'rq': len(rq), 'sec': secs})
        apps = []
        for c in d.get('apps', []):  # appendices: read in the book reader (device voice; not in the recorded audiobook)
            a = c['n']
            body, segs = tag_speech(c['html'])
            json.dump({'n': a, 'title': c['title'], 'html': body, 'rq': []}, open(os.path.join(od, f'app{a}.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
            apps.append({'n': a, 'title': c['title'], 'words': c['words'], 'min': max(3, round(c['words'] / 200)), 'sec': sections(body)})
        json.dump({'vol': vol, 'lang': lang, 'title': meta['title'][lang], 'sub': meta['subtitle'][lang], 'series': (meta.get('series') or {}).get(lang, ''), 'volume': (meta.get('volume') or {}).get(lang, ''), 'edition': (meta.get('edition') or {}).get(lang, ''), 'legal': (meta.get('legal') or {}).get(lang, ''), 'planned': len([c for c in meta['chapters'] if 'appendix' not in c]), 'chapters': idx, 'apps': apps}, open(os.path.join(od, 'index.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
        print(f'{vol} {lang}: {len(idx)} chapters, {sum(len(open(os.path.join(od, f)).read()) for f in os.listdir(od) if f.endswith('.json')) // 1024} KB')


if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else 'vol1')
