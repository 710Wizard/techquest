"""Write vol1/<lang>/appD.md (trilingual glossary) from tools/glossary_vol1.py."""
import os, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from glossary_vol1 import G
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD = {
 'en': ('# Trilingual Glossary {#appD}', 'Key terms from this volume with their Portuguese and Spanish equivalents, a short definition and the chapter where each is explained. The same glossary appears in the Portuguese and Spanish editions, so you can study or work in any of the three languages.', 'PT', 'ES', 'ch.'),
 'pt': ('# Glossário trilíngue {#appD}', 'Os termos-chave deste volume com os equivalentes em inglês e espanhol, uma definição curta e o capítulo em que cada um é explicado. O mesmo glossário aparece nas edições em inglês e espanhol, para você estudar ou trabalhar em qualquer dos três idiomas.', 'EN', 'ES', 'cap.'),
 'es': ('# Glosario trilingüe {#appD}', 'Los términos clave de este volumen con sus equivalentes en inglés y portugués, una definición breve y el capítulo en el que se explica cada uno. El mismo glosario aparece en las ediciones en inglés y portugués, para que puedas estudiar o trabajar en cualquiera de los tres idiomas.', 'EN', 'PT', 'cap.'),
}
IDX = {'en': 0, 'pt': 1, 'es': 2}
def key(s): return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
for lang, (h, intro, a, b, chl) in HEAD.items():
    i = IDX[lang]; others = [x for x in ('en', 'pt', 'es') if x != lang]
    rows = sorted(G, key=lambda g: key(g[i]))
    out = [h, '', intro, '']
    letter = None
    for g in rows:
        L = key(g[i])[0].upper()
        if L != letter:
            letter = L; out += [f'## {L}', '']
        o1, o2 = g[IDX[others[0]]], g[IDX[others[1]]]
        out.append(f"**{g[i]}** · {a}: *{o1}* · {b}: *{o2}*  \n{g[3 + i]} ({chl} {g[6]})\n")
    open(os.path.join(ROOT, 'vol1', lang, 'appD.md'), 'w').write('\n'.join(out) + '\n')
    print(lang, len(rows), 'terms')
