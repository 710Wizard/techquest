import glob, os
root = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(root, 'src')
shell = open(os.path.join(src, 'shell.html'), encoding='utf-8').read()
css = open(os.path.join(src, 'style.css'), encoding='utf-8').read() + '\n' + open(os.path.join(src, 'theme-modern.css'), encoding='utf-8').read()
parts = [os.path.join(src, 'v0-flags.js'), os.path.join(src, 'safe.js'), os.path.join(src, 'theme.js'), os.path.join(src, 'ui-icons.js'), os.path.join(src, 'tv-icons.js'), os.path.join(src, 'ui.js')] + sorted(glob.glob(os.path.join(src, 'content', '*.js'))) + [os.path.join(src, f) for f in ('term.js', 'widgets.js')] + sorted(glob.glob(os.path.join(src, 'w-*.js'))) + [os.path.join(src, f) for f in ('features.js', 'player.js', 'teacher.js', 'viz.js', 'pages.js', 'v9-data.js', 'v9-bank2.js', 'v9-bank3.js', 'v9-bank4.js', 'v9-bank5.js', 'v9-bank6.js', 'v9-bank7.js', 'v9-bank8.js', 'v9-bank9.js', 'v9-bank10.js', 'v9-bank11.js', 'v9-bank12.js', 'v9-ux.js', 'v9-lab.js', 'v9-lab2.js', 'v9-lab3.js', 'v9-lab4.js', 'v9-lab5.js', 'v9-lab6.js', 'v9-lab7.js', 'v9-lab8.js', 'v9-lab9.js', 'v9-lab10.js', 'v9-lab11.js', 'v9-lab12.js', 'v9-lab13.js', 'v9-lab14.js', 'v9-lab15.js', 'v9-lab16.js', 'v9-formlab.js', 'v9-lab17.js', 'v9-lab18.js', 'v9-lab19.js', 'v9-lab20.js', 'v9-sandbox.js', 'v9-lab21.js', 'v9-exam.js', 'v9-community.js', 'v9-paths.js', 'v9-review.js', 'v9-backup.js', 'v9-skills.js', 'v10-runner.js', 'v10-hub.js', 'v11-course.js', 'v12-search.js', 'v12-gallery.js', 'v13-plus.js', 'v14-reader.js', 'v15-fold.js', 'v16-today.js', 'v17-music.js', 'v17-tour.js', 'v18-next.js', 'v19-practice.js', 'v22-account.js', 'v20-alive.js', 'v21-art-map.js', 'v21-art.js', 'game.js', 'voice.js', 'emoji-clean.js', 'app.js')]
js = '\n;\n'.join('/*@%s*/\n' % os.path.basename(p) + open(p, encoding='utf-8').read() for p in parts)
# chapters of Volume 1 written in all three languages, counted from the book sources (so a new chapter needs no app code change)
import re as _re
_wr = min(len(glob.glob(os.path.join(root, 'book', 'vol1', l, 'ch[0-9][0-9].md'))) for l in ('en', 'pt', 'es'))
js = _re.sub(r'const WRITTEN = \d+;', 'const WRITTEN = %d;' % _wr, js)
js = js.replace('</script', '<\\/script')
js = "window.TQ_THEME = '__THEME__';\n" + js
full = shell.replace('/*CSS*/', css).replace('/*JS*/', js)
# the single file (also used for the hosted artifact) never shows the website's download link, so it carries no download attribute
out = full.replace('__DL_ATTR__', '')
# the modern-design preview is the same app with the Modern 3D theme switched on by default
modern = out.replace("window.TQ_THEME = '__THEME__'", "window.TQ_THEME = 'modern'")
out = out.replace("window.TQ_THEME = '__THEME__'", "window.TQ_THEME = 'modern'")
full = full.replace("window.TQ_THEME = '__THEME__'", "window.TQ_THEME = 'modern'")
os.makedirs(os.path.join(root, 'dist'), exist_ok=True)
open(os.path.join(root, 'dist', 'index.html'), 'w', encoding='utf-8').write(out)
open(os.path.join(root, 'dist', 'index-modern.html'), 'w', encoding='utf-8').write(modern)
print('built', len(out)//1024, 'KB from', len(parts), 'files')

# ---------- Web/PWA kit (for free hosting) ----------
import shutil
web = os.path.join(root, 'web')
kit = os.path.join(root, 'dist-web', 'techquest-site')
if os.path.isdir(os.path.join(root, 'dist-web')): shutil.rmtree(os.path.join(root, 'dist-web'))
os.makedirs(os.path.join(kit, 'icons'))
head = '''<meta name="theme-color" content="#5B5BF7">
<meta name="description" content="IT career course for ages 16 and up: hardware, operating systems, networking, security, cloud, AI, crypto and coding. English, Português, Español.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icons/favicon-32.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="TechQuest">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<script>if ('serviceWorker' in navigator && location.protocol.startsWith('http')) { window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () {}); });
  // when a new version takes over, offer a reload instead of updating silently
  var hadSW = !!navigator.serviceWorker.controller;
  navigator.serviceWorker.addEventListener('controllerchange', function () {
    if (!hadSW || document.querySelector('.upd')) return;
    var L = (document.documentElement.lang || 'en').slice(0, 2), T = { en: ['TechQuest was updated.', 'Reload'], pt: ['O TechQuest foi atualizado.', 'Recarregar'], es: ['TechQuest se actualizó.', 'Recargar'] }[L] || ['TechQuest was updated.', 'Reload'];
    var d = document.createElement('div'); d.className = 'upd'; d.setAttribute('role', 'status');
    d.innerHTML = '<span>' + T[0] + '</span><button type="button" class="btn small">' + T[1] + '</button><button type="button" class="upd-x" aria-label="Close">×</button>';
    d.querySelector('.btn').onclick = function () { location.reload(); }; d.querySelector('.upd-x').onclick = function () { d.remove(); };
    document.body.appendChild(d);
  }); }</script>
</head>'''
# The website loads a small page first (it paints the start screen at once) and then the app in a few script files. Their names
# change when their content changes, so browsers keep them and later visits download nothing. The single offline file stays whole.
import hashlib, json
# test builds (any Cloudflare branch build except main, or TQ_PREVIEW=1) show the Preview button
branch = os.environ.get('WORKERS_CI_BRANCH', '')
PREVIEW = os.environ.get('TQ_PREVIEW') == '1' or (branch not in ('', 'main'))
site_js = js.replace("window.TQ_THEME = '__THEME__'", "window.TQ_THEME = 'modern'; window.TQ_PREVIEW = %s" % ('true' if PREVIEW else 'false')).replace('__DL_ATTR__', 'download')
os.makedirs(os.path.join(kit, 'js'), exist_ok=True)
pieces, cur_p, size = [], [], 0
for f in _re.split(r'(?=/\*@[\w.-]+\*/\n)', site_js):
    if size > 700000: pieces.append(''.join(cur_p)); cur_p, size = [], 0
    cur_p.append(f); size += len(f)
pieces.append(''.join(cur_p)); names = []
for i, c in enumerate(pieces):
    n = 'js/%d-%s.js' % (i, hashlib.sha256(c.encode()).hexdigest()[:10]); names.append(n)
    open(os.path.join(kit, n), 'w', encoding='utf-8').write(c)
boot = open(os.path.join(src, 'boot.html'), encoding='utf-8').read()
site_html = shell.replace('/*CSS*/', css).replace('<script>\n/*JS*/\n</script>', boot + '\n'.join('<script defer src="%s"></script>' % n for n in names))
assert '/*JS*/' not in site_html
site_html = site_html.replace('</head>', head, 1)
open(os.path.join(kit, 'index.html'), 'w', encoding='utf-8').write(site_html)
for f in ('manifest.webmanifest', 'sw.js', 'privacy.html'):
    shutil.copy(os.path.join(web, f), kit)
for f in os.listdir(os.path.join(web, 'icons')):
    shutil.copy(os.path.join(web, 'icons', f), os.path.join(kit, 'icons'))
open(os.path.join(kit, '.nojekyll'), 'w').write('')
_sw = os.path.join(kit, 'sw.js'); _t = open(_sw, encoding='utf-8').read().replace('/*JS*/', ''.join("'./%s', " % n for n in names)).replace("beta-1-5'", "beta-1-5-%s'" % hashlib.sha256(site_html.encode()).hexdigest()[:8]); open(_sw, 'w', encoding='utf-8').write(_t)
shutil.copy(os.path.join(web, '_headers'), kit)  # Cloudflare security and cache headers
# standalone Lab section (/lab/): its own page plus the shared code runner
os.makedirs(os.path.join(kit, 'lab'), exist_ok=True)
shutil.copy(os.path.join(web, 'lab', 'index.html'), os.path.join(kit, 'lab', 'index.html'))
shutil.copy(os.path.join(src, 'v10-runner.js'), os.path.join(kit, 'lab', 'runner.js'))
# textbook chapters for the in-app course (made by book/tools/app_book.py)
if os.path.isdir(os.path.join(web, 'audio')):
    shutil.copytree(os.path.join(web, 'audio'), os.path.join(kit, 'audio'), dirs_exist_ok=True)
if os.path.isdir(os.path.join(web, 'book')):
    shutil.copytree(os.path.join(web, 'book'), os.path.join(kit, 'book'), dirs_exist_ok=True)
# fingerprints of every chapter: the app saves the books on the device by itself and later fetches only what changed
if os.path.isdir(os.path.join(web, 'book')):
    _v = {}
    for f in sorted(glob.glob(os.path.join(web, 'book', 'vol*', '*', '*.json')) + glob.glob(os.path.join(web, 'book', 'gallery', '*.json'))):
        _v[os.path.relpath(f, os.path.join(web, 'book')).replace(os.sep, '/')] = hashlib.sha256(open(f, 'rb').read()).hexdigest()[:10]
    json.dump(_v, open(os.path.join(kit, 'book-versions.json'), 'w'), separators=(',', ':'))
# single offline file people can download and double-click (no install needed)
shutil.copy(os.path.join(root, 'dist', 'index.html'), os.path.join(kit, 'TechQuest-offline.html'))
# sizes of the audiobook files, for worker/audio.js (jump ahead in a chapter)
import glob, json as _json
_sizes = {'/' + os.path.relpath(f, kit).replace(os.sep, '/'): os.path.getsize(f) for f in sorted(glob.glob(os.path.join(kit, 'book', '**', 'audio', '*.mp3'), recursive=True))}
open(os.path.join(root, 'worker', 'audio-sizes.js'), 'w').write('// written by build.py\nexport default ' + _json.dumps(_sizes, separators=(',', ':')) + ';\n')
shutil.copy(os.path.join(web, 'HOW-TO-PUBLISH-FOR-FREE.md'), os.path.join(root, 'dist-web'))
print('web kit ready:', kit)
