"""List the audio that still has to be made (for the GitHub Actions matrix).
Book chapters: web/book/vol1/<lang>/speech/chNN.json -> audio/chNN.mp3 + chNN.json (skipped when up to date).
Lesson videos: tools/tts/lines.json -> web/audio/vid/<lang>/<hash>.mp3 (skipped when the file exists).
Prints  matrix=[...]  for $GITHUB_OUTPUT."""
import hashlib, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VOL = 'vol1'
LANGS = ('en', 'pt', 'es')
CHUNK = 160


def src_hash(path):
    return hashlib.sha1(open(path, 'rb').read()).hexdigest()[:12]


def plan():
    jobs = []
    for lang in LANGS:
        sp = os.path.join(ROOT, 'web', 'book', VOL, lang, 'speech')
        if os.path.isdir(sp):
            for f in sorted(os.listdir(sp)):
                n = f[2:4]
                marks = os.path.join(ROOT, 'web', 'book', VOL, lang, 'audio', f'ch{n}.json')
                try:
                    ok = json.load(open(marks)).get('src') == src_hash(os.path.join(sp, f))
                except Exception:
                    ok = False
                if not ok:
                    jobs.append(f'book/{lang}/{n}')
    lines = json.load(open(os.path.join(ROOT, 'tools', 'tts', 'lines.json')))
    for lang in LANGS:
        missing = [h for h in sorted(lines.get(lang, {})) if not os.path.exists(os.path.join(ROOT, 'web', 'audio', 'vid', lang, h + '.mp3'))]
        for i in range(0, len(missing), CHUNK):
            jobs.append(f'vid/{lang}/{i}/{CHUNK}')
    return jobs


if __name__ == '__main__':
    j = plan()
    print('matrix=' + json.dumps(j))
    print(f'{len(j)} jobs', file=sys.stderr)
