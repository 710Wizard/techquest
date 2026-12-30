"""Cuts every audiobook chapter into pieces of about two minutes for the site: audio/ch05.mp3 becomes audio/ch05/0.mp3, 1.mp3, …
and the start of each piece is added to audio/ch05.json as "p". The recordings in web/book stay whole; build.py calls this.

Why: Cloudflare's static files are free without a limit, but can't send part of a file, so a long mp3 can't be skipped. With pieces
the player (bookAudio in src/features.js) downloads just the one it needs, and no server code or paid service is involved.

Nothing is encoded again. The narration is constant bit rate, so an mp3 frame is always the same size and the file can be cut between
two frames. The cuts fall in the silence just before a paragraph (tools/tts/gen.py leaves at least 0.4 s there)."""
import glob, json, os, shutil

RATE, SAMPLES, FRAME, KBPS = 24000, 576, 144, 48   # the format gen.py writes: 24 kHz mono, 48 kbit/s, 24 ms per frame
DELAY = 1105                                       # samples of encoder start-up before the first sound
EVERY, LAST, BEFORE = 100, 40, 0.2                 # a new piece at the first paragraph after 100 s; no last piece under 40 s


def frames(b):
    """The file's bytes from the first sound frame on, or None when it isn't in the expected format."""
    i = 0
    if b[:3] == b'ID3': i = 10 + (b[6] << 21 | b[7] << 14 | b[8] << 7 | b[9])
    if b[i:i + 2] not in (b'\xff\xf3', b'\xff\xf2'): return None
    if b.find(b'Info', i, i + 200) > 0: i += 72 * [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160][b[i + 2] >> 4] * 1000 // RATE   # first frame: only a label
    head = b[i:i + 3]; n = (len(b) - i) // FRAME
    if head[2] >> 4 != 6 or (head[2] >> 2 & 3) != 1 or any(b[i + FRAME * q:i + FRAME * q + 2] != head[:2] for q in range(n)): return None
    return b[i:i + n * FRAME]


def cut(mp3, out_dir, j):
    """Writes the pieces and returns their start times, or None when the file has to stay whole."""
    a = frames(open(mp3, 'rb').read())
    if a is None: return None
    n = len(a) // FRAME; at, p = [0], [0]
    for _, s in j['m']:
        if s - p[-1] >= EVERY and j['dur'] - s > LAST:
            f = int(((s - BEFORE) * RATE + DELAY) // SAMPLES)
            if f >= n: break
            at.append(f); p.append(round((f * SAMPLES - DELAY) / RATE, 3))
    if len(p) < 2: return None
    os.makedirs(out_dir, exist_ok=True)
    for k, (x, y) in enumerate(zip(at, at[1:] + [n])):
        with open(os.path.join(out_dir, f'{k}.mp3'), 'wb') as fh: fh.write(a[x * FRAME:y * FRAME])
    return p


def cut_all(src, dst):
    done = whole = made = 0
    for mp3 in sorted(glob.glob(os.path.join(src, '**', 'audio', '*.mp3'), recursive=True)):
        rel = os.path.relpath(mp3, src)[:-4]; js = os.path.join(dst, rel + '.json')
        p = None
        if os.path.exists(js):
            j = json.load(open(js, encoding='utf-8')); p = cut(mp3, os.path.join(dst, rel), j)
        if p: j['p'] = p; json.dump(j, open(js, 'w', encoding='utf-8'), separators=(',', ':'), ensure_ascii=False); done += 1; made += len(p)
        else: shutil.copy(mp3, os.path.join(dst, rel + '.mp3')); whole += 1
    return f'{done} chapters in {made} pieces,', f'{whole} left whole'
