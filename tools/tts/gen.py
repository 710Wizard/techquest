"""Make narration with Kokoro (open-source TTS, Apache-2.0) through kokoro-onnx. Runs in GitHub Actions.
Usage: python3 tools/tts/gen.py book/en/05      -> out/web/book/vol1/en/audio/ch05.mp3 + ch05.json (timings)
       python3 tools/tts/gen.py book/vol2/en/05 -> out/web/book/vol2/en/audio/ch05.mp3 + ch05.json
       python3 tools/tts/gen.py vid/pt/0/160    -> out/web/audio/vid/pt/<hash>.mp3 for 160 missing lines
Needs: kokoro-v1.0.onnx and voices-v1.0.bin in tools/tts/models, espeak-ng, ffmpeg."""
import hashlib, json, os, re, subprocess, sys, tempfile, time
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'out')
VOL = 'vol1'
VOICE = {'en': ('af_heart', 'en-us'), 'pt': ('pf_dora', 'pt-br'), 'es': ('ef_dora', 'es')}
PLUS = {'en': ' plus ', 'pt': ' mais ', 'es': ' más '}
SR = 24000
M = os.path.join(ROOT, 'tools', 'tts', 'models')
kok = Kokoro(os.path.join(M, 'kokoro-v1.0.onnx'), os.path.join(M, 'voices-v1.0.bin'))


def prep(t, lang):
    t = re.sub(r'(?<=\w)\+(?=\w)', PLUS[lang], t)      # Win+X -> Win plus X
    t = re.sub(r'\b[01]{6,}\b', lambda m: ' '.join(m.group()), t)   # 01000001 is read digit by digit
    t = re.sub(r'(?<=[^\W\d]) x (?=[^\W\d])', ' versus ', t) if lang != 'en' else t   # Hardware x software
    t = t.replace('`', '').replace('*', '').replace('#', ' ')
    t = re.sub(r'\s+', ' ', t).strip()
    return t


def sentences(t):
    parts = re.split(r'(?<=[.!?;:])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ¿¡"“(0-9])', t)
    out, cur = [], ''
    for p in parts:                                    # keep pieces at a size Kokoro handles well
        if cur and len(cur) + len(p) > 300:
            out.append(cur); cur = p
        else:
            cur = (cur + ' ' + p).strip()
    if cur:
        out.append(cur)
    return out


def synth(text, lang):
    voice, lc = VOICE[lang]
    chunks = []
    for s in sentences(prep(text, lang)):
        try:
            a, sr = kok.create(s, voice=voice, speed=1.0, lang=lc)
        except Exception as e:                         # never stop a whole chapter for one odd sentence
            print('  skip:', s[:60], e, file=sys.stderr)
            continue
        chunks.append(a.astype(np.float32)); chunks.append(np.zeros(int(0.22 * SR), np.float32))
    return np.concatenate(chunks) if chunks else np.zeros(int(0.3 * SR), np.float32)


def to_mp3(audio, path, kbps=48):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix='.wav') as w:
        sf.write(w.name, audio, SR)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', w.name, '-ac', '1', '-ar', '24000', '-codec:a', 'libmp3lame', '-b:a', f'{kbps}k', path], check=True)


def book(lang, n, vol=VOL):
    sp = os.path.join(ROOT, 'web', 'book', vol, lang, 'speech', f'ch{n}.json')
    raw = open(sp, 'rb').read(); segs = json.loads(raw)
    t0 = time.time(); pieces, marks, pos = [], [], 0.0
    for i, s in enumerate(segs):
        a = synth(s['t'], lang)
        marks.append([s['k'], round(pos, 2)])
        gap = np.zeros(int((0.55 if s.get('h') else 0.35) * SR), np.float32)
        pieces += [a, gap]; pos += (len(a) + len(gap)) / SR
        if i % 25 == 0:
            print(f'  {lang} ch{n}: {i}/{len(segs)} segments, {pos/60:.1f} min audio, {time.time()-t0:.0f}s', flush=True)
    audio = np.concatenate(pieces)
    od = os.path.join(OUT, 'web', 'book', vol, lang, 'audio')
    to_mp3(audio, os.path.join(od, f'ch{n}.mp3'), 48)
    json.dump({'src': hashlib.sha1(raw).hexdigest()[:12], 'dur': round(len(audio) / SR, 2), 'voice': VOICE[lang][0], 'm': marks},
              open(os.path.join(od, f'ch{n}.json'), 'w'), separators=(',', ':'))
    print(f'{vol} {lang} ch{n}: {len(audio)/SR/60:.1f} min in {time.time()-t0:.0f}s (x{(len(audio)/SR)/(time.time()-t0):.1f} real time)')


def vid(lang, start, count):
    lines = json.load(open(os.path.join(ROOT, 'tools', 'tts', 'lines.json')))[lang]
    missing = [h for h in sorted(lines) if not os.path.exists(os.path.join(ROOT, 'web', 'audio', 'vid', lang, h + '.mp3'))]
    t0 = time.time()
    for h in missing[start:start + count]:
        to_mp3(synth(lines[h], lang), os.path.join(OUT, 'web', 'audio', 'vid', lang, h + '.mp3'), 40)
    print(f'{lang} video lines {start}..{start+count}: done in {time.time()-t0:.0f}s')


if __name__ == '__main__':
    kind, lang, *rest = sys.argv[1].split('/')
    if kind == 'book':
        if lang.startswith('vol'):                    # book/vol2/en/05
            book(rest[0], rest[1], lang)
        else:                                          # book/en/05 (Volume 1)
            book(lang, rest[0])
    else:
        vid(lang, int(rest[0]), int(rest[1]))
