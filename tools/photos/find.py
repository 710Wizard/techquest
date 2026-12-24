#!/usr/bin/env python3
"""Photo finder for TechQuest drawings. Runs in GitHub Actions (Wikimedia limits the build workspace).
For each figure in wanted.json it searches Wikimedia Commons, keeps only freely licensed bitmaps
(CC0, public domain, CC BY, CC BY-SA, Free Art License; never NC or ND), and writes:
  out/candidates.json  title, author, license, links and size for every candidate
  out/thumbs/<fig>/<n>.jpg  a 320 px preview of each, so a person (or Claude) can check for logos and fit
Nothing here changes the app: chosen photos are added to PHOTOS in src/v19-practice.js by hand.
Usage: python3 tools/photos/find.py [max per figure, default 6]"""
import json, os, re, sys, time, html, urllib.parse, urllib.request

UA = 'TechQuestBookBuilder/1.0 (https://github.com/710Wizard/techquest)'
API = 'https://commons.wikimedia.org/w/api.php'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.getcwd(), 'out')
MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
OK = re.compile(r'^(cc0|cc-zero|public domain|pd|cc by(-sa)? ?\d(\.\d)?.*|cc-by(-sa)?-\d.*|free art license|fal|lal)', re.I)
BAD = re.compile(r'\b(nc|nd)\b|non-?commercial|no ?deriv|fair use|copyrighted', re.I)

def get(params, tries=5):
    url = API + '?' + urllib.parse.urlencode(dict(params, format='json', formatversion='2'))
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60) as r:
                return json.load(r)
        except Exception as e:
            if i == tries - 1: raise
            time.sleep(5 * (i + 1))

def text(v):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', v or ''))).strip()

def search(q):
    d = get({'action': 'query', 'generator': 'search', 'gsrnamespace': 6, 'gsrlimit': 20,
             'gsrsearch': f'{q} filetype:bitmap', 'prop': 'imageinfo',
             'iiprop': 'url|size|mime|extmetadata', 'iiurlwidth': 320})
    return (d.get('query') or {}).get('pages') or []

def main():
    wanted = {k: v for k, v in json.load(open(os.path.join(HERE, 'wanted.json'))).items() if not k.startswith('_')}
    os.makedirs(os.path.join(OUT, 'thumbs'), exist_ok=True)
    res = {}
    for fig, qs in wanted.items():
        seen, keep = set(), []
        for q in qs:
            for p in search(q):
                ii = (p.get('imageinfo') or [{}])[0]; md = ii.get('extmetadata') or {}
                lic = text((md.get('LicenseShortName') or {}).get('value'))
                if p['title'] in seen or not OK.match(lic) or BAD.search(lic): continue
                if ii.get('width', 0) < 800 or ii.get('mime') not in ('image/jpeg', 'image/png'): continue
                seen.add(p['title'])
                keep.append({'f': p['title'][5:].replace(' ', '_'), 'a': text((md.get('Artist') or {}).get('value'))[:120],
                             'l': lic, 'u': text((md.get('LicenseUrl') or {}).get('value')),
                             'page': ii.get('descriptionurl'), 'w': ii.get('width'), 'h': ii.get('height'),
                             'desc': text((md.get('ImageDescription') or {}).get('value'))[:200], 'thumb': ii.get('thumburl')})
            time.sleep(1)
        keep = keep[:MAX]
        os.makedirs(os.path.join(OUT, 'thumbs', fig), exist_ok=True)
        for n, c in enumerate(keep):
            try:
                req = urllib.request.Request(c['thumb'], headers={'User-Agent': UA})
                with urllib.request.urlopen(req, timeout=60) as r, open(os.path.join(OUT, 'thumbs', fig, f'{n}.jpg'), 'wb') as f:
                    f.write(r.read())
                c['preview'] = f'thumbs/{fig}/{n}.jpg'
            except Exception as e:
                c['preview'] = None
            time.sleep(0.5)
        res[fig] = keep
        print(fig, len(keep))
    json.dump(res, open(os.path.join(OUT, 'candidates.json'), 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
