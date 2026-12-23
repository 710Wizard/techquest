"""Write the in-app equipment gallery: web/book/gallery/<lang>.json.
Each item: id, category, title, the SVG, and where it appears in the books (volume and chapter).
Usage: python3 book/tools/app_gallery.py"""
import glob, json, os, re, runpy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(ROOT), 'web', 'book', 'gallery')
ns = runpy.run_path(os.path.join(ROOT, 'tools', 'figures.py'), run_name='figures_lib')
FIGS, HW = ns['FIGS'], ns['HW']
CATS = {'pc': ('Computers and parts', 'Computadores e peças', 'Ordenadores y piezas'),
        'net': ('Network equipment', 'Equipamentos de rede', 'Equipos de red'),
        'print': ('Printers', 'Impressoras', 'Impresoras'),
        'cable': ('Cables and connectors', 'Cabos e conectores', 'Cables y conectores'),
        'tools': ('Tools', 'Ferramentas', 'Herramientas'),
        'sec': ('Physical security', 'Segurança física', 'Seguridad física')}
where = {}
for p in sorted(glob.glob(os.path.join(ROOT, 'vol*', 'en', 'ch*.md'))):
    vol = p.split(os.sep)[-3]
    n = int(re.search(r'ch(\d+)\.md$', p).group(1))
    for fid in re.findall(r'fig/(hw-[\w-]+)\.svg', open(p, encoding='utf-8').read()):
        where.setdefault(fid, []).append([vol, n])
os.makedirs(OUT, exist_ok=True)
for i, L in enumerate(('en', 'pt', 'es')):
    items = [{'id': fid, 'cat': cat, 'title': title[L], 'svg': FIGS[fid](L), 'where': where.get(fid, [])} for fid, (cat, title) in HW.items()]
    data = {'cats': {k: v[i] for k, v in CATS.items()}, 'items': items}
    json.dump(data, open(os.path.join(OUT, f'{L}.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(f'gallery: {len(HW)} illustrations × 3 languages → {OUT}')
