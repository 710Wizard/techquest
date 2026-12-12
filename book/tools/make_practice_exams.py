"""Write vol1/<lang>/appE.md: A+ Core 1 and Core 2 practice exams built from the app's original question bank,
with an answer key that explains every option. Options are shuffled with a fixed seed so editions match."""
import json, os, random, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bank = json.loads(subprocess.check_output(['node', os.path.join(ROOT, 'tools', 'export_bank.js')]))
IDX = {'en': 0, 'pt': 1, 'es': 2}
DOM = {
 'c1:1': ('Mobile devices', 'Dispositivos móveis', 'Dispositivos móviles', '6'),
 'c1:2': ('Networking', 'Redes', 'Redes', '12'),
 'c1:3': ('Hardware', 'Hardware', 'Hardware', '2–5, 7'),
 'c1:4': ('Virtualization and cloud', 'Virtualização e nuvem', 'Virtualización y nube', '11'),
 'c1:5': ('Hardware and network troubleshooting', 'Diagnóstico de hardware e rede', 'Diagnóstico de hardware y red', '12, 14'),
 'c2:1': ('Operating systems', 'Sistemas operacionais', 'Sistemas operativos', '8–10'),
 'c2:2': ('Security', 'Segurança', 'Seguridad', '13'),
 'c2:3': ('Software troubleshooting', 'Diagnóstico de software', 'Diagnóstico de software', '15'),
 'c2:4': ('Operational procedures', 'Procedimentos operacionais', 'Procedimientos operativos', '16, 17'),
}
TXT = {
 'en': dict(title='# Practice Exams {#appE}', intro='Two practice exams in the style of the A+ Core 1 and Core 2 exams, written for this course (they are not real exam questions). Each has one best answer per question. Set a timer for about one minute per question, write your answers down, then check them with the answer key, which explains why each option is right or wrong. Score 85% or more before you book the real exam. Performance-based tasks are practiced in the chapter labs and the TechQuest app.',
            c1='## Core 1 practice exam ({n} questions)', c2='## Core 2 practice exam ({n} questions)', key='## Answer key', k1='### Core 1', k2='### Core 2', dom='Domain', ch='ch.', ans='Answer'),
 'pt': dict(title='# Simulados {#appE}', intro='Dois simulados no estilo das provas A+ Core 1 e Core 2, escritos para este curso (não são questões reais da prova). Cada questão tem uma única melhor resposta. Marque cerca de um minuto por questão, anote suas respostas e confira no gabarito, que explica por que cada opção está certa ou errada. Tire 85% ou mais antes de agendar a prova real. As tarefas baseadas em desempenho são praticadas nos laboratórios dos capítulos e no app TechQuest.',
            c1='## Simulado Core 1 ({n} questões)', c2='## Simulado Core 2 ({n} questões)', key='## Gabarito', k1='### Core 1', k2='### Core 2', dom='Domínio', ch='cap.', ans='Resposta'),
 'es': dict(title='# Simulacros de examen {#appE}', intro='Dos simulacros al estilo de los exámenes A+ Core 1 y Core 2, escritos para este curso (no son preguntas reales del examen). Cada pregunta tiene una única mejor respuesta. Calcula alrededor de un minuto por pregunta, apunta tus respuestas y compruébalas con la clave de respuestas, que explica por qué cada opción es correcta o incorrecta. Saca un 85 % o más antes de reservar el examen real. Las tareas basadas en el desempeño se practican en los laboratorios de los capítulos y en la app TechQuest.',
            c1='## Simulacro Core 1 ({n} preguntas)', c2='## Simulacro Core 2 ({n} preguntas)', key='## Clave de respuestas', k1='### Core 1', k2='### Core 2', dom='Dominio', ch='cap.', ans='Respuesta'),
}
LET = 'ABCD'
def exam(prefix):
    qs = [q for q in bank if q['dom'].startswith(prefix)]
    rnd = random.Random(prefix)
    rnd.shuffle(qs)
    out = []
    for q in qs:
        order = list(range(len(q['o']))); rnd.shuffle(order)
        out.append((q, order, order.index(0)))
    return out
EX = {'c1': exam('c1:'), 'c2': exam('c2:')}
for lang, i in IDX.items():
    t = TXT[lang]; md = [t['title'], '', t['intro'], '']
    for key, head in (('c1', t['c1']), ('c2', t['c2'])):
        md += [head.format(n=len(EX[key])), '']
        for n, (q, order, right) in enumerate(EX[key], 1):
            md.append(f"**{n}.** {q['q'].split('|')[i]}\n")
            md += [f"{LET[j]}. {q['o'][o].split('|')[i]}  " for j, o in enumerate(order)]
            md.append('')
    md += [t['key'], '']
    for key, head in (('c1', t['k1']), ('c2', t['k2'])):
        md += [head, '']
        for n, (q, order, right) in enumerate(EX[key], 1):
            d = DOM[q['dom']]
            GENERIC = ('Not the best fit for this case.', 'Unrelated.', 'Not related.')
            parts = [(j, q['why'][o]) for j, o in enumerate(order) if o == 0 or q['why'][o].split('|')[0] not in GENERIC]
            parts.sort(key=lambda x: x[0] != right)  # the explanation of the right answer first
            expl = ' '.join(f"{LET[j]}: {w.split('|')[i]}" for j, w in parts)
            md.append(f"**{n}. {LET[right]}** · {t['dom']}: {d[i]} ({t['ch']} {d[3]}). {expl}\n")
    open(os.path.join(ROOT, 'vol1', lang, 'appE.md'), 'w').write('\n'.join(md) + '\n')
    print(lang, len(EX['c1']), len(EX['c2']))
