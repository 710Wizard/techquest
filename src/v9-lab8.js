/* Beta 1.2 Lab: Spreadsheet & pivot table (an original TechQuest practice sheet, not Excel's or Google Sheets' UI or text).
   A help desk ticket export to sort, filter and clean, then real formulas (English, Portuguese or Spanish names, comma or
   semicolon separators), a pivot table and a chart. Teaches the Data pathway's two spreadsheet topics hands-on. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const LABS = V9.LABS; const { shell, missions } = V9._lab;
  const X = {
    tSort: TL(`Sort & filter|Ordenar e filtrar|Ordenar y filtrar`), tClean: TL(`Data tools|Ferramentas de dados|Herramientas de datos`), tFx: TL(`Formulas|Fórmulas|Fórmulas`), tPv: TL(`PivotTable|Tabela dinâmica|Tabla dinámica`), tCh: TL(`Chart|Gráfico|Gráfico`),
    hd: { id: TL(`Ticket|Chamado|Ticket`), date: TL(`Date|Data|Fecha`), cat: TL(`Category|Categoria|Categoría`), site: TL(`Site|Unidade|Sede`), pri: TL(`Priority|Prioridade|Prioridad`), hrs: TL(`Hours|Horas|Horas`) },
    cat: { hw: TL(`Hardware|Hardware|Hardware`), net: TL(`Network|Rede|Red`), sw: TL(`Software|Software|Software`), acc: TL(`Access|Acesso|Acceso`) },
    site: { sp: TL(`São Paulo|São Paulo|São Paulo`), rec: TL(`Recife|Recife|Recife`), rem: TL(`Remote|Remoto|Remoto`) },
    sortBy: TL(`Sort by|Ordenar por|Ordenar por`), order: TL(`Order|Ordem|Criterio`), asc: TL(`Smallest to largest (A to Z)|Do menor para o maior (A a Z)|De menor a mayor (A a Z)`), desc: TL(`Largest to smallest (Z to A)|Do maior para o menor (Z a A)|De mayor a menor (Z a A)`),
    expand: TL(`Expand the selection (sort the whole table)|Expandir a seleção (ordenar a tabela inteira)|Ampliar la selección (ordenar toda la tabla)`), only: TL(`Continue with the current selection (this column only)|Continuar com a seleção atual (só esta coluna)|Continuar con la selección actual (solo esta columna)`), sortGo: TL(`Sort|Ordenar|Ordenar`),
    filt: TL(`Filter|Filtro|Filtro`), all: TL(`(All)|(Tudo)|(Todo)`), clear: TL(`Clear filters|Limpar filtros|Borrar filtros`), found: TL(`of|de|de`), recs: TL(`records found|registros encontrados|registros encontrados`),
    dup: TL(`Remove duplicates|Remover duplicatas|Quitar duplicados`), edit: TL(`Tap an Hours cell to edit it, then press Enter.|Toque numa célula de Horas para editar e aperte Enter.|Toca una celda de Horas para editarla y pulsa Enter.`), enter: TL(`Enter|Enter|Enter`), txtWarn: TL(`Number stored as text|Número armazenado como texto|Número almacenado como texto`),
    fxHint: TL(`Type a formula in each yellow cell and press Enter. English, Portuguese or Spanish function names work, with commas or semicolons.|Digite uma fórmula em cada célula amarela e aperte Enter. Nomes de função em inglês, português ou espanhol funcionam, com vírgula ou ponto e vírgula.|Escribe una fórmula en cada celda amarilla y pulsa Enter. Funcionan nombres de función en inglés, portugués o español, con comas o punto y coma.`),
    lTot: TL(`Total hours|Total de horas|Total de horas`), lAvg: TL(`Average hours per ticket|Média de horas por chamado|Promedio de horas por ticket`), lNet: TL(`Number of Network tickets|Número de chamados de Rede|Número de tickets de Red`),
    pvRows: TL(`Rows|Linhas|Filas`), pvVal: TL(`Values|Valores|Valores`), pvAgg: TL(`Summarize values by|Resumir valores por|Resumir valores por`), none: TL(`(choose a field)|(escolha um campo)|(elige un campo)`),
    sum: TL(`Sum|Soma|Suma`), cnt: TL(`Count|Contagem|Cuenta`), avg: TL(`Average|Média|Promedio`), of: TL(`of|de|de`), grand: TL(`Grand total|Total geral|Total general`),
    ask: TL(`Which category takes the longest to fix, on average?|Qual categoria demora mais para resolver, em média?|¿Qué categoría tarda más en resolverse, en promedio?`),
    chType: TL(`Chart type|Tipo de gráfico|Tipo de gráfico`), col: TL(`Clustered column|Colunas agrupadas|Columnas agrupadas`), line: TL(`Line|Linha|Líneas`), pie: TL(`Pie|Pizza|Circular`), sortBars: TL(`Sort bars largest to smallest|Ordenar barras da maior para a menor|Ordenar barras de mayor a menor`), chTitle: TL(`Chart title|Título do gráfico|Título del gráfico`), chGo: TL(`Insert chart|Inserir gráfico|Insertar gráfico`), noPv: TL(`Build the pivot table first: the chart uses it.|Monte a tabela dinâmica primeiro: o gráfico usa ela.|Arma primero la tabla dinámica: el gráfico la usa.`),
    data: TL(`Source data: Tickets!A1:F15 (14 tickets)|Dados de origem: Chamados!A1:F15 (14 chamados)|Datos de origen: Tickets!A1:F15 (14 tickets)`),
  };
  const COLS = ['id', 'date', 'cat', 'site', 'pri', 'hrs']; const LET = 'ABCDEF';
  const BASE = [
    ['T-1001', 2, 'hw', 'sp', 'P3', 3], ['T-1002', 2, 'net', 'rec', 'P2', 5], ['T-1003', 3, 'acc', 'rem', 'P3', 0.5], ['T-1004', 3, 'sw', 'sp', 'P4', 1.5],
    ['T-1005', 4, 'net', 'sp', 'P1', 6], ['T-1006', 5, 'hw', 'rec', 'P3', 4], ['T-1007', 5, 'acc', 'sp', 'P3', 0.5], ['T-1008', 6, 'sw', 'rem', 'P3', 2],
    ['T-1009', 9, 'net', 'rem', 'P2', 3.5], ['T-1010', 10, 'hw', 'sp', 'P4', '2,5 h'], ['T-1007', 5, 'acc', 'sp', 'P3', 0.5], ['T-1011', 10, 'acc', 'rec', 'P2', 1],
    ['T-1012', 11, 'sw', 'sp', 'P3', 1], ['T-1013', 12, 'net', 'rec', 'P2', 4.5], ['T-1014', 13, 'hw', 'rem', 'P3', 3],
  ].map(([id, d, cat, site, pri, hrs]) => ({ id, date: d, cat, site, pri, hrs }));
  const fresh = () => ({ rows: BASE.map(r => Object.assign({}, r)), f: { cat: '', site: '' }, sorted: 0, filtered: 0, so: { k: 'hrs', d: 'asc' }, edit: null, fx: { tot: '', avg: '', net: '' }, pv: { rows: '', val: '', agg: 'sum' }, ans: '', ch: null });
  const isNum = v => typeof v === 'number';

  // ---------- a small, honest formula engine (one-column ranges, the functions taught in xl1)
  const FN = { SUM: 'sum', SOMA: 'sum', SUMA: 'sum', AVERAGE: 'avg', MEDIA: 'avg', PROMEDIO: 'avg', MIN: 'min', MINIMO: 'min', MAX: 'max', MAXIMO: 'max', COUNT: 'count', 'CONT.NUM': 'count', CONTAR: 'count', COUNTA: 'counta', 'CONT.VALORES': 'counta', CONTARA: 'counta', COUNTIF: 'countif', 'CONT.SE': 'countif', 'CONTAR.SI': 'countif', SUMIF: 'sumif', SOMASE: 'sumif', 'SUMAR.SI': 'sumif', AVERAGEIF: 'avgif', MEDIASE: 'avgif', 'PROMEDIO.SI': 'avgif' };
  const deacc = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '');
  function splitArgs(s) { const out = []; let cur = '', q = false; for (const ch of s) { if (ch === '"') q = !q; if (!q && (ch === ',' || ch === ';')) { out.push(cur.trim()); cur = ''; } else cur += ch; } out.push(cur.trim()); return out; }
  function evalFx(st, src) {
    const s = String(src || '').trim(); if (!s) return null;
    if (s[0] !== '=') return { err: 'text' };
    const m = s.slice(1).trim().match(/^([A-Za-zÀ-ÿ.]+)\s*\((.*)\)$/);
    if (!m) return /^=\s*[\d.,]+\s*$/.test(s) ? { v: +s.slice(1).replace(',', '.'), typed: 1 } : { err: '#NAME?' };
    const fn = FN[deacc(m[1]).toUpperCase()]; if (!fn) return { err: '#NAME?' };
    const args = splitArgs(m[2]);
    const cell = (c, r) => { if (r === 1) return A_HEAD(c); const row = st.rows[r - 2]; return row ? row[COLS[LET.indexOf(c)]] : ''; };
    const range = a => { const g = String(a).toUpperCase().replace(/\$/g, '').match(/^([A-F])(\d+)(?::([A-F])(\d+))?$/); if (!g) return null; const c = g[1], c2 = g[3] || c, r1 = +g[2], r2 = +(g[4] || g[2]); if (c2 !== c) return null; const v = []; for (let r = Math.min(r1, r2); r <= Math.max(r1, r2); r++) v.push(cell(c, r)); return v; };
    const crit = a => { const t = String(a).trim(); const q = t.match(/^"(.*)"$/); const raw = q ? q[1] : (range(t) ? String(range(t)[0]) : t); const op = raw.match(/^(>=|<=|<>|>|<|=)?(.*)$/); const o = op[1] || '='; const val = op[2].trim(); const n = parseFloat(val.replace(',', '.'));
      return v => { const vs = typeof v === 'string' && CATS[v] ? Object.values(CATS[v]) : [v]; if (!isNaN(n) && /^[\d.,\s]+$/.test(val)) { if (!isNum(v)) return o === '<>'; return { '=': v === n, '<>': v !== n, '>': v > n, '<': v < n, '>=': v >= n, '<=': v <= n }[o]; } const hit = vs.some(x => deacc(x).toLowerCase() === deacc(val).toLowerCase()); return o === '<>' ? !hit : o === '=' ? hit : false; }; };
    const nums = v => v.filter(isNum);
    if (['sum', 'avg', 'min', 'max', 'count', 'counta'].includes(fn)) {
      let vals = []; for (const a of args) { const r = range(a); if (!r) return { err: '#VALUE!' }; vals = vals.concat(r); }
      const n = nums(vals);
      if (fn === 'sum') return { v: n.reduce((a, b) => a + b, 0), fn };
      if (fn === 'avg') return n.length ? { v: n.reduce((a, b) => a + b, 0) / n.length, fn } : { err: '#DIV/0!' };
      if (fn === 'min') return { v: n.length ? Math.min(...n) : 0, fn }; if (fn === 'max') return { v: n.length ? Math.max(...n) : 0, fn };
      if (fn === 'count') return { v: n.length, fn }; return { v: vals.filter(x => x !== '' && x != null).length, fn };
    }
    const r = range(args[0]); if (!r || args.length < 2) return { err: '#VALUE!' }; const ok = crit(args[1]);
    if (fn === 'countif') return { v: r.filter(ok).length, fn };
    const sr = args[2] ? range(args[2]) : r; if (!sr) return { err: '#VALUE!' };
    const pick = sr.filter((v, i) => ok(r[i]) && isNum(v));
    if (fn === 'sumif') return { v: pick.reduce((a, b) => a + b, 0), fn };
    return pick.length ? { v: pick.reduce((a, b) => a + b, 0) / pick.length, fn } : { err: '#DIV/0!' };
  }
  const CATS = {}; [X.cat, X.site].forEach(map => Object.keys(map).forEach(k => { CATS[k] = { en: map[k][0], pt: map[k][1], es: map[k][2] }; }));
  const A_HEAD = c => X.hd[COLS[LET.indexOf(c)]][0];
  const TOT = 38, AVG = 38 / 14;

  function pivot(st) {
    const p = st.pv; if (!p.rows || !p.val) return null;
    const groups = {}; st.rows.forEach(r => { const g = r[p.rows]; (groups[g] = groups[g] || []).push(r[p.val]); });
    const agg = v => { const n = v.filter(isNum); if (p.agg === 'cnt' || p.val === 'id') return v.filter(x => x !== '').length; if (p.agg === 'sum') return n.reduce((a, b) => a + b, 0); return n.length ? n.reduce((a, b) => a + b, 0) / n.length : 0; };
    const out = Object.keys(groups).sort().map(k => [k, agg(groups[k])]); const all = st.rows.map(r => r[p.val]); out.total = agg(all); return out;
  }
  const SOL = [
    st => { st.rows.sort((a, b) => (isNum(a.hrs) ? 1 : 0) - (isNum(b.hrs) ? 1 : 0) || (isNum(a.hrs) && isNum(b.hrs) ? b.hrs - a.hrs : 0)); st.sorted = 1; },
    st => { st.f = { cat: 'net', site: 'rec' }; st.filtered = 1; },
    st => { st.f = { cat: '', site: '' }; const seen = new Set(); st.rows = st.rows.filter(r => !seen.has(r.id) && seen.add(r.id)); st.rows.forEach(r => { if (!isNum(r.hrs)) r.hrs = 2.5; }); },
    st => { st.fx = { tot: '=SUM(F2:F15)', avg: '=AVERAGE(F2:F15)', net: '=COUNTIF(C2:C15,"Network")' }; },
    st => { st.pv = { rows: 'cat', val: 'hrs', agg: 'avg' }; st.ans = 'net'; },
    st => { st.ch = { type: 'col', sort: 1, title: 'Network tickets take the longest' }; },
  ];

  LABS.sheet = { ic: '📊', t: TL(`Spreadsheet & pivot table|Planilha e tabela dinâmica|Hoja de cálculo y tabla dinámica`), d: TL(`Clean a help desk ticket export, write real formulas, build a pivot table and pick the chart that answers your manager's question.|Limpe uma exportação de chamados, escreva fórmulas de verdade, monte uma tabela dinâmica e escolha o gráfico que responde à gestora.|Limpia una exportación de tickets, escribe fórmulas reales, arma una tabla dinámica y elige el gráfico que responde a tu gerente.`),
    run($app, A, lab) {
      let st = fresh(), tab = 'sort', msg = null;
      const reset = k => { st = fresh(); for (let j = 0; j < k; j++) SOL[j](st); msg = null; };
      const fmt = v => isNum(v) ? (Math.round(v * 1000) / 1000).toLocaleString(A.t(['en-US', 'pt-BR', 'es-ES']), { maximumFractionDigits: 3 }) : v;
      const res = k => evalFx(st, st.fx[k]);
      const hasDup = () => new Set(st.rows.map(r => r.id)).size !== st.rows.length;
      const textNums = () => st.rows.filter(r => !isNum(r.hrs)).length;
      const M = [
        { t: TL(`Carla, the help desk manager, exported two weeks of tickets. Start by finding the slowest tickets: sort the whole table by Hours, largest first.|A Carla, gestora do suporte, exportou duas semanas de chamados. Comece achando os mais demorados: ordene a tabela inteira por Horas, do maior para o menor.|Carla, la gerente de soporte, exportó dos semanas de tickets. Empieza por los más lentos: ordena toda la tabla por Horas, de mayor a menor.`),
          hint: TL(`Sort by Hours, Largest to smallest, and keep "Expand the selection" so each row stays together.|Ordenar por Horas, Do maior para o menor, mantendo "Expandir a seleção" para cada linha ficar junta.|Ordena por Horas, De mayor a menor, con "Ampliar la selección" para que cada fila siga junta.`),
          check: () => !!st.sorted, why: () => TL(`The table isn't sorted by Hours from largest to smallest yet.|A tabela ainda não está ordenada por Horas do maior para o menor.|La tabla aún no está ordenada por Horas de mayor a menor.`),
          win: TL(`T-1005 (6 hours) is the slowest number. But look at the very top: T-1010 says "2,5 h". Excel puts text above numbers when sorting largest to smallest, a sign that cell isn't a real number. You'll fix it soon.|O T-1005 (6 horas) é o maior número. Mas veja o topo: o T-1010 diz "2,5 h". O Excel coloca texto acima dos números ao ordenar do maior para o menor, sinal de que a célula não é um número de verdade. Você vai corrigir já já.|T-1005 (6 horas) es el número mayor. Pero mira arriba: T-1010 dice "2,5 h". Excel pone el texto encima de los números al ordenar de mayor a menor, señal de que esa celda no es un número real. Lo arreglarás pronto.`) },
        { t: TL(`Carla asks: "Which Network tickets came from the Recife office?" Use filters to show only those rows.|A Carla pergunta: "Quais chamados de Rede vieram da unidade Recife?" Use filtros para mostrar só essas linhas.|Carla pregunta: "¿Qué tickets de Red vinieron de la sede de Recife?" Usa filtros para mostrar solo esas filas.`),
          hint: TL(`Two filters at once: Category = Network and Site = Recife.|Dois filtros juntos: Categoria = Rede e Unidade = Recife.|Dos filtros a la vez: Categoría = Red y Sede = Recife.`),
          check: () => !!st.filtered, why: () => TL(`Both filters are needed: Category and Site.|Os dois filtros são necessários: Categoria e Unidade.|Se necesitan ambos filtros: Categoría y Sede.`),
          win: TL(`2 of 15 records found: T-1002 and T-1013. The other rows are only hidden, not deleted, and a SUM below would still count them.|2 de 15 registros encontrados: T-1002 e T-1013. As outras linhas só estão ocultas, não apagadas, e uma SOMA ainda contaria todas.|2 de 15 registros encontrados: T-1002 y T-1013. Las demás filas solo están ocultas, no borradas, y una SUMA aún las contaría.`) },
        { t: TL(`Before calculating anything, clean the data: clear the filters, remove the ticket that was exported twice, and fix the Hours cell stored as text.|Antes de calcular, limpe os dados: limpe os filtros, remova o chamado exportado duas vezes e corrija a célula de Horas guardada como texto.|Antes de calcular, limpia los datos: borra los filtros, quita el ticket exportado dos veces y corrige la celda de Horas guardada como texto.`),
          hint: TL(`Clear filters, then Remove duplicates. T-1010's hours are "2,5 h": tap the cell and type 2.5 (or 2,5).|Limpar filtros, depois Remover duplicatas. As horas do T-1010 estão "2,5 h": toque na célula e digite 2,5.|Borrar filtros, luego Quitar duplicados. Las horas de T-1010 son "2,5 h": toca la celda y escribe 2,5.`),
          check: () => !st.f.cat && !st.f.site && !hasDup() && !textNums(),
          why: () => st.f.cat || st.f.site ? TL(`Filters are still on. Clear them so you see every row.|Os filtros continuam ligados. Limpe para ver todas as linhas.|Los filtros siguen activos. Bórralos para ver todas las filas.`) : hasDup() ? TL(`T-1007 is still listed twice, so it would be counted twice.|O T-1007 continua aparecendo duas vezes e seria contado em dobro.|T-1007 sigue apareciendo dos veces y se contaría doble.`) : TL(`One Hours cell is still text, so SUM would skip it.|Uma célula de Horas ainda é texto, então a SOMA pularia ela.|Una celda de Horas sigue siendo texto, así que SUMA la saltaría.`),
          win: TL(`14 clean tickets, every hour a real number. Clean data first is the habit that separates trusted analysts from the rest.|14 chamados limpos, toda hora é número de verdade. Limpar primeiro é o hábito que separa analistas confiáveis dos demais.|14 tickets limpios, cada hora es un número real. Limpiar primero es el hábito que distingue a los analistas confiables.`) },
        { t: TL(`Fill Carla's summary with formulas (no typed results): total hours, average hours per ticket, and how many tickets are Network.|Preencha o resumo da Carla com fórmulas (nada de resultado digitado): total de horas, média de horas por chamado e quantos chamados são de Rede.|Llena el resumen de Carla con fórmulas (nada de resultados escritos): total de horas, promedio de horas por ticket y cuántos tickets son de Red.`),
          hint: TL(`Hours are in F2:F15 and categories in C2:C15. Try =SUM(F2:F15), =AVERAGE(F2:F15) and =COUNTIF(C2:C15,"Network"). In Portuguese: =SOMA, =MÉDIA, =CONT.SE(C2:C15;"Rede").|As horas estão em F2:F15 e as categorias em C2:C15. Tente =SOMA(F2:F15), =MÉDIA(F2:F15) e =CONT.SE(C2:C15;"Rede").|Las horas están en F2:F15 y las categorías en C2:C15. Prueba =SUMA(F2:F15), =PROMEDIO(F2:F15) y =CONTAR.SI(C2:C15;"Red").`),
          check: () => { const a = res('tot'), b = res('avg'), c = res('net'); return !!(a && b && c && a.fn && b.fn && c.fn && Math.abs(a.v - TOT) < 0.001 && Math.abs(b.v - AVG) < 0.01 && c.v === 4); },
          why: () => { for (const [k, want, lab] of [['tot', TOT, X.lTot], ['avg', AVG, X.lAvg], ['net', 4, X.lNet]]) { const r = res(k); if (!r) return TL([`"${lab[0]}" is empty.`, `"${lab[1]}" está vazio.`, `"${lab[2]}" está vacío.`]); if (r.err === 'text') return TL([`"${lab[0]}" is text. Formulas start with =.`, `"${lab[1]}" é texto. Fórmulas começam com =.`, `"${lab[2]}" es texto. Las fórmulas empiezan con =.`]); if (r.err) return TL([`"${lab[0]}" shows ${r.err}. Check the function name and the range.`, `"${lab[1]}" mostra ${r.err}. Confira o nome da função e o intervalo.`, `"${lab[2]}" muestra ${r.err}. Revisa el nombre de la función y el rango.`]); if (r.typed) return TL([`"${lab[0]}" is a typed number. Use a function so it updates when the data changes.`, `"${lab[1]}" é um número digitado. Use uma função para atualizar quando os dados mudarem.`, `"${lab[2]}" es un número escrito. Usa una función para que se actualice cuando cambien los datos.`]); if (Math.abs(r.v - want) > (k === 'avg' ? 0.01 : 0.001)) return TL([`"${lab[0]}" gives ${fmt(r.v)}. Does the range cover rows 2 to 15, and the right column?`, `"${lab[1]}" dá ${fmt(r.v)}. O intervalo cobre as linhas 2 a 15, na coluna certa?`, `"${lab[2]}" da ${fmt(r.v)}. ¿El rango cubre las filas 2 a 15, en la columna correcta?`]); } return ''; },
          win: TL(`38 hours, about 2.7 hours per ticket, 4 Network tickets. Change any hour in the table and all three update by themselves.|38 horas, cerca de 2,7 horas por chamado, 4 chamados de Rede. Mude qualquer hora na tabela e os três se atualizam sozinhos.|38 horas, unas 2,7 horas por ticket, 4 tickets de Red. Cambia cualquier hora en la tabla y los tres se actualizan solos.`) },
        { t: TL(`Now the real question: which category takes the longest to fix? Build a pivot table that answers it, then answer Carla.|Agora a pergunta de verdade: qual categoria demora mais para resolver? Monte uma tabela dinâmica que responda e depois responda à Carla.|Ahora la pregunta real: ¿qué categoría tarda más en resolverse? Arma una tabla dinámica que lo responda y luego responde a Carla.`),
          hint: TL(`Rows: Category. Values: Hours. Summarize by Average, because the question is about typical time, not total time.|Linhas: Categoria. Valores: Horas. Resumir por Média, porque a pergunta é sobre o tempo típico, não o total.|Filas: Categoría. Valores: Horas. Resumir por Promedio, porque la pregunta es sobre el tiempo típico, no el total.`),
          check: () => st.pv.rows === 'cat' && st.pv.val === 'hrs' && st.pv.agg === 'avg' && st.ans === 'net',
          why: () => { const p = st.pv; if (p.rows !== 'cat') return TL(`Put Category in Rows: those are the groups to compare.|Coloque Categoria em Linhas: são os grupos a comparar.|Pon Categoría en Filas: son los grupos a comparar.`); if (p.val !== 'hrs') return TL(`Values must be Hours: that's the measure.|Valores precisa ser Horas: essa é a medida.|Valores debe ser Horas: esa es la medida.`); if (p.agg !== 'avg') return TL(`Sum and Count answer "how much in total" and "how many". "How long, typically" needs Average.|Soma e Contagem respondem "quanto no total" e "quantos". "Quanto tempo, em geral" pede Média.|Suma y Cuenta responden "cuánto en total" y "cuántos". "Cuánto tiempo, normalmente" pide Promedio.`); return TL(`Read the pivot again: which row has the biggest average?|Leia de novo a dinâmica: qual linha tem a maior média?|Lee de nuevo la tabla: ¿qué fila tiene el mayor promedio?`); },
          win: TL(`Network averages 4.75 hours, Hardware 3.13, Software 1.5 and Access 0.67. Access tickets are quick; Network ones eat the time.|Rede tem média de 4,75 horas, Hardware 3,13, Software 1,5 e Acesso 0,67. Chamados de Acesso são rápidos; os de Rede consomem o tempo.|Red promedia 4,75 horas, Hardware 3,13, Software 1,5 y Acceso 0,67. Los tickets de Acceso son rápidos; los de Red se comen el tiempo.`) },
        { t: TL(`Put it on a chart for Carla's meeting: pick the right chart type, sort the bars, and give it a title that states the finding.|Coloque num gráfico para a reunião da Carla: escolha o tipo certo, ordene as barras e dê um título que diga a conclusão.|Ponlo en un gráfico para la reunión de Carla: elige el tipo correcto, ordena las barras y dale un título que diga el hallazgo.`),
          hint: TL(`Comparing categories = columns. Sort largest to smallest. Title: something like "Network tickets take the longest to fix".|Comparar categorias = colunas. Ordene do maior para o menor. Título: algo como "Chamados de rede são os mais demorados".|Comparar categorías = columnas. Ordena de mayor a menor. Título: algo como "Los tickets de red son los que más tardan".`),
          check: () => { const c = st.ch; return !!c && c.type === 'col' && c.sort && c.title.trim().length >= 10 && !/^(chart title|título do gráfico|título del gráfico|average of hours|média de horas|promedio de horas)$/i.test(c.title.trim()); },
          why: () => { const c = st.ch; if (!c) return TL(`Insert a chart first.|Insira um gráfico primeiro.|Inserta un gráfico primero.`); if (c.type === 'pie') return TL(`Averages aren't parts of a whole, so pie slices mean nothing here.|Médias não são partes de um todo, então as fatias não significam nada aqui.|Los promedios no son partes de un todo, así que las porciones no significan nada aquí.`); if (c.type === 'line') return TL(`A line suggests change over time, but categories have no time order.|Uma linha sugere mudança no tempo, mas categorias não têm ordem no tempo.|Una línea sugiere cambio en el tiempo, pero las categorías no tienen orden temporal.`); if (!c.sort) return TL(`Sort the bars so the biggest is first; readers see the answer instantly.|Ordene as barras para a maior vir primeiro; quem lê vê a resposta na hora.|Ordena las barras para que la mayor vaya primero; se ve la respuesta al instante.`); return TL(`Write a title that tells the finding in a short sentence (10+ characters), not a default label.|Escreva um título que diga a conclusão numa frase curta (10+ caracteres), não um rótulo padrão.|Escribe un título que diga el hallazgo en una frase corta (10+ caracteres), no una etiqueta predeterminada.`); },
          win: TL(`That's a slide a manager can act on in five seconds. Next step in real life: add a recommendation, like network troubleshooting training for two technicians.|Esse é um slide em que a gestora age em cinco segundos. Próximo passo na vida real: acrescentar uma recomendação, como treinar dois técnicos em redes.|Es una diapositiva sobre la que una gerente actúa en cinco segundos. Siguiente paso en la vida real: añadir una recomendación, como capacitar a dos técnicos en redes.`) },
      ];
      const TABS = ['sort', 'sort', 'clean', 'fx', 'pivot', 'chart'];
      M.forEach((m, k) => { m.setup = force => { if (force || !M.slice(0, k).every(x => x.check())) reset(k); tab = TABS[k]; st.edit = null; msg = null; }; });
      const el = shell($app, A, lab, '');
      missions(el, A, 'sheet', M, (body) => {
        const say = (ok, t) => { msg = [ok, t]; A.play(ok ? 'ok' : 'bad'); };
        const sel = (cls, opts, cur) => `<select class="${cls}">${opts.map(([v, l]) => `<option value="${v}" ${String(v) === String(cur) ? 'selected' : ''}>${A.esc(typeof l === 'string' ? l : A.t(l))}</option>`).join('')}</select>`;
        const show = (k, v) => k === 'cat' ? A.t(X.cat[v]) : k === 'site' ? A.t(X.site[v]) : k === 'date' ? A.t([`11/${String(v).padStart(2, '0')}`, `${String(v).padStart(2, '0')}/11`, `${String(v).padStart(2, '0')}/11`]) : k === 'hrs' ? fmt(v) : v;
        const visible = r => (!st.f.cat || r.cat === st.f.cat) && (!st.f.site || r.site === st.f.site);
        const grid = () => {
          const vis = st.rows.filter(visible).length;
          return `<div class="xs-wrap"><table class="xs"><tr><th class="xs-c"></th>${[...LET].map(c => `<th class="xs-c">${c}</th>`).join('')}</tr>
            <tr><th class="xs-r">1</th>${COLS.map(k => `<td class="xs-h">${A.t(k === 'pri' ? ['Pri.', 'Pri.', 'Pri.'] : X.hd[k])}${(k === 'cat' && st.f.cat) || (k === 'site' && st.f.site) ? ` ${UIC('target', 11)}` : ''}</td>`).join('')}</tr>
            ${st.rows.map((r, i) => visible(r) ? `<tr><th class="xs-r">${i + 2}</th>${COLS.map(k => { const v = r[k]; const tn = k === 'hrs' && !isNum(v); return `<td class="${k === 'hrs' || k === 'date' ? 'xs-n' : ''} ${tn ? 'xs-tn' : ''} ${st.edit === i && k === 'hrs' ? 'xs-on' : ''}" ${k === 'hrs' && tab === 'clean' ? `data-ed="${i}" role="button" tabindex="0"` : ''} ${tn ? `title="${A.esc(A.t(X.txtWarn))}"` : ''}>${A.esc(String(show(k, v)))}</td>`; }).join('')}</tr>` : '').join('')}
          </table></div><div class="xs-st">${vis} ${A.t(X.found)} ${st.rows.length} ${A.t(X.recs)}</div>`;
        };
        const paint = () => {
          let h = '';
          if (tab === 'sort') {
            h = `<div class="dr-form xs-bar"><label>${A.t(X.sortBy)} ${sel('so-k', COLS.map(k => [k, X.hd[k]]), st.so.k)}</label><label>${A.t(X.order)} ${sel('so-d', [['asc', X.asc], ['desc', X.desc]], st.so.d)}</label><label class="row"><input type="radio" name="so-x" value="all" checked> ${A.t(X.expand)}</label><label class="row"><input type="radio" name="so-x" value="one"> ${A.t(X.only)}</label><button class="btn small so-go">${A.t(X.sortGo)}</button></div>
              <div class="dr-form xs-bar"><b>${A.t(X.filt)}</b><label>${A.t(X.hd.cat)} ${sel('fi-c', [['', X.all]].concat(Object.keys(X.cat).map(k => [k, X.cat[k]])), st.f.cat)}</label><label>${A.t(X.hd.site)} ${sel('fi-s', [['', X.all]].concat(Object.keys(X.site).map(k => [k, X.site[k]])), st.f.site)}</label><button class="btn small ghost fi-x">${A.t(X.clear)}</button></div>${grid()}`;
          }
          if (tab === 'clean') {
            const r = st.edit != null ? st.rows[st.edit] : null;
            h = `<div class="dr-form xs-bar"><p class="row"><button class="btn small ghost fi-x">${A.t(X.clear)}</button><button class="btn small dp-go">${A.t(X.dup)}</button></p><small>${A.t(X.edit)}</small>
              ${r ? `<form class="row xs-fb"><span class="mono">F${st.edit + 2}</span><input class="ed-v mono" value="${A.esc(String(r.hrs))}" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="F${st.edit + 2}"><button class="btn small">${A.t(X.enter)}</button></form>` : ''}</div>${grid()}`;
          }
          if (tab === 'fx') {
            const row = (k, lab, cellRef) => { const r = res(k); const out = !r ? '' : r.err === 'text' ? A.esc(st.fx[k]) : r.err ? `<b class="xs-err">${r.err}</b>` : fmt(r.v); return `<div class="xs-fxr"><div class="xs-fxl"><span class="mono xs-ref">${cellRef}</span> ${A.t(lab)}<b class="xs-out">${out}</b></div><form class="fx-f row" data-k="${k}"><input class="fx-in mono" data-k="${k}" value="${A.esc(st.fx[k])}" placeholder="=" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="${A.esc(A.t(lab))}"><button class="btn small">${A.t(X.enter)}</button></form></div>`; };
            h = `<div class="dr-form xs-bar"><small>${A.t(X.fxHint)}</small>${row('tot', X.lTot, 'H2')}${row('avg', X.lAvg, 'H3')}${row('net', X.lNet, 'H4')}</div>${grid()}`;
          }
          if (tab === 'pivot' || tab === 'chart') {
            const pv = pivot(st); const p = st.pv;
            const vName = p.val ? `${A.t(p.val === 'id' ? X.cnt : X[p.agg])} ${A.t(X.of)} ${A.t(X.hd[p.val])}` : '';
            const pvTable = pv ? `<table class="win-t xs-pv"><tr><th>${A.t(X.hd[p.rows])}</th><th>${A.esc(vName)}</th></tr>${pv.map(([g, v]) => `<tr class="${st.ans === g && tab === 'pivot' ? 'hot' : ''}"><td>${A.esc(String(show(p.rows, g)))}</td><td class="xs-n">${fmt(v)}</td></tr>`).join('')}<tr class="xs-gt"><td>${A.t(X.grand)}</td><td class="xs-n">${fmt(pv.total)}</td></tr></table>` : '';
            if (tab === 'pivot') {
              h = `<p class="xs-src">${UIC('table', 14)} ${A.t(X.data)}</p><div class="dr-form xs-bar"><label>${A.t(X.pvRows)} ${sel('pv-r', [['', X.none], ['cat', X.hd.cat], ['site', X.hd.site], ['pri', X.hd.pri]], p.rows)}</label><label>${A.t(X.pvVal)} ${sel('pv-v', [['', X.none], ['id', X.hd.id], ['hrs', X.hd.hrs]], p.val)}</label><label>${A.t(X.pvAgg)} ${sel('pv-a', [['sum', X.sum], ['cnt', X.cnt], ['avg', X.avg]], p.agg)}</label></div>${pvTable}
                ${pv && p.rows === 'cat' ? `<div class="dr-form"><b>${A.t(X.ask)}</b><p class="row">${Object.keys(X.cat).map(k => `<button class="btn small ${st.ans === k ? '' : 'ghost'}" data-ans="${k}">${A.t(X.cat[k])}</button>`).join('')}</p></div>` : ''}`;
            } else {
              const c = st.ch || { type: 'col', sort: 0, title: '' };
              h = `<p class="xs-src">${UIC('table', 14)} ${A.t(X.data)}</p>${pvTable}<div class="dr-form xs-bar"><label>${A.t(X.chType)} ${sel('ch-t', [['col', X.col], ['line', X.line], ['pie', X.pie]], c.type)}</label><label class="row"><input type="checkbox" class="ch-s" ${c.sort ? 'checked' : ''}> ${A.t(X.sortBars)}</label><label class="wide">${A.t(X.chTitle)} <input class="ch-ti" value="${A.esc(c.title)}" placeholder="${A.esc(A.t(X.chTitle))}" autocomplete="off"></label><button class="btn small ch-go">${A.t(X.chGo)}</button></div>${st.ch && pv ? chart(pv, st.ch) : ''}`;
            }
          }
          const tabs = [['sort', X.tSort], ['clean', X.tClean], ['fx', X.tFx], ['pivot', X.tPv], ['chart', X.tCh]];
          body.innerHTML = `<div class="win"><div class="win-bar">${UIC('table', 16)} tickets-nov.xlsx <small>(practice copy)</small></div><div class="win-tabs">${tabs.map(([k, t]) => `<button data-tab="${k}" class="${tab === k ? 'on' : ''}">${A.t(t)}</button>`).join('')}</div><div class="win-body">${h}${msg ? `<div class="fb ${msg[0] ? 'good' : 'bad'}">${A.t(msg[1])}</div>` : ''}</div></div>`;
          const q = s => body.querySelector(s); const all = (s, f) => body.querySelectorAll(s).forEach(f); const v = s => q(s).value;
          all('[data-tab]', b => b.onclick = () => { tab = b.dataset.tab; st.edit = null; msg = null; paint(); });
          if (q('.so-go')) q('.so-go').onclick = () => {
            const k = v('.so-k'), d = v('.so-d'), x = (q('[name="so-x"]:checked') || {}).value; st.so = { k, d };
            if (x === 'one') { say(0, TL(`Sorting only one column would move the values away from their tickets, and every row would be wrong. Choose "Expand the selection".|Ordenar só uma coluna tiraria os valores dos seus chamados, e todas as linhas ficariam erradas. Escolha "Expandir a seleção".|Ordenar solo una columna separaría los valores de sus tickets, y todas las filas quedarían mal. Elige "Ampliar la selección".`)); return paint(); }
            const rank = val => isNum(val) ? 0 : 1; // numbers before text when ascending (text before numbers when descending)
            st.rows.sort((a, b) => { const A1 = a[k], B1 = b[k]; const r = rank(A1) - rank(B1); if (r) return d === 'asc' ? r : -r; const c = isNum(A1) ? A1 - B1 : String(k === 'cat' ? X.cat[A1][0] : k === 'site' ? X.site[A1][0] : A1).localeCompare(String(k === 'cat' ? X.cat[B1][0] : k === 'site' ? X.site[B1][0] : B1)); return d === 'asc' ? c : -c; });
            if (k === 'hrs' && d === 'desc') st.sorted = 1;
            say(1, TL(`Sorted.|Ordenado.|Ordenado.`)); paint();
          };
          const applyF = () => { st.f = { cat: v('.fi-c'), site: v('.fi-s') }; if (st.f.cat === 'net' && st.f.site === 'rec') st.filtered = 1; msg = null; paint(); };
          if (q('.fi-c')) { q('.fi-c').onchange = applyF; q('.fi-s').onchange = applyF; }
          all('.fi-x', b => b.onclick = () => { st.f = { cat: '', site: '' }; say(1, TL(`Filters cleared: every row is visible.|Filtros limpos: todas as linhas aparecem.|Filtros borrados: todas las filas se ven.`)); paint(); });
          if (q('.dp-go')) q('.dp-go').onclick = () => { const seen = new Set(); const before = st.rows.length; st.rows = st.rows.filter(r => { const key = COLS.map(c => r[c]).join('|'); if (seen.has(key)) return false; seen.add(key); return true; }); const n = before - st.rows.length; say(n > 0, n ? TL([`${n} duplicate row removed; ${st.rows.length} unique rows remain.`, `${n} linha duplicada removida; ficam ${st.rows.length} linhas únicas.`, `${n} fila duplicada eliminada; quedan ${st.rows.length} filas únicas.`]) : TL(`No duplicates found.|Nenhuma duplicata encontrada.|No se encontraron duplicados.`)); st.edit = null; paint(); };
          all('[data-ed]', c => { const go = () => { st.edit = +c.dataset.ed; msg = null; paint(); const i = body.querySelector('.ed-v'); if (i) { i.focus(); i.select(); } }; c.onclick = go; c.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } }; });
          if (q('.xs-fb')) q('.xs-fb').onsubmit = e => { e.preventDefault(); const raw = v('.ed-v').trim(); const n = /^\d+([.,]\d+)?$/.test(raw) ? parseFloat(raw.replace(',', '.')) : null; const r = st.rows[st.edit]; if (n == null) { r.hrs = raw; say(0, TL(`That's still text. Type only the number, like 2.5 or 2,5.|Isso ainda é texto. Digite só o número, como 2,5.|Eso sigue siendo texto. Escribe solo el número, como 2,5.`)); } else { r.hrs = n; st.edit = null; say(1, TL(`Now it's a real number (right-aligned).|Agora é um número de verdade (alinhado à direita).|Ahora es un número real (alineado a la derecha).`)); } paint(); };
          all('.fx-f', f => f.onsubmit = e => { e.preventDefault(); const k = f.dataset.k; st.fx[k] = f.querySelector('.fx-in').value.trim(); msg = null; paint(); const nx = body.querySelector(`.fx-in[data-k="${k === 'tot' ? 'avg' : k === 'avg' ? 'net' : 'net'}"]`); if (nx && k !== 'net') nx.focus(); });
          const pvSet = () => { st.pv = { rows: v('.pv-r'), val: v('.pv-v'), agg: v('.pv-a') }; if (st.pv.rows !== 'cat') st.ans = ''; msg = null; paint(); };
          if (q('.pv-r')) { q('.pv-r').onchange = pvSet; q('.pv-v').onchange = pvSet; q('.pv-a').onchange = pvSet; }
          all('[data-ans]', b => b.onclick = () => { st.ans = b.dataset.ans; msg = null; paint(); });
          if (q('.ch-go')) q('.ch-go').onclick = () => { if (!pivot(st)) { say(0, X.noPv); return paint(); } st.ch = { type: v('.ch-t'), sort: q('.ch-s').checked ? 1 : 0, title: q('.ch-ti').value }; msg = null; paint(); };
        };
        paint();
      });
      // chart drawn from the pivot (bars, a line or a pie), themed with the app's CSS variables
      function chart(pv, c) {
        let d = pv.slice(); if (c.sort) d.sort((a, b) => b[1] - a[1]);
        const W = 320, H = 190, max = Math.max(...d.map(x => x[1])) || 1, bw = 260 / d.length;
        const lab = g => A.esc(String(st.pv.rows === 'cat' ? A.t(X.cat[g]) : st.pv.rows === 'site' ? A.t(X.site[g]) : g));
        let g = '';
        if (c.type === 'pie') {
          const tot = d.reduce((a, x) => a + x[1], 0) || 1; let a0 = -Math.PI / 2; const cols = ['var(--brand)', 'var(--accent)', 'var(--warn)', 'var(--good)', 'var(--bad)'];
          d.forEach(([k, v], i) => { const a1 = a0 + v / tot * Math.PI * 2; const big = a1 - a0 > Math.PI ? 1 : 0; g += `<path d="M110 105 L${110 + 70 * Math.cos(a0)} ${105 + 70 * Math.sin(a0)} A70 70 0 ${big} 1 ${110 + 70 * Math.cos(a1)} ${105 + 70 * Math.sin(a1)}Z" fill="${cols[i % 5]}" stroke="var(--card)" stroke-width="2"/><rect x="200" y="${50 + i * 22}" width="12" height="12" rx="2" fill="${cols[i % 5]}"/><text x="218" y="${60 + i * 22}" class="xs-ax">${lab(k)}</text>`; a0 = a1; });
        } else {
          g += `<line x1="40" y1="160" x2="305" y2="160" stroke="var(--line)"/>`;
          const pts = d.map(([k, v], i) => [45 + i * bw + bw / 2, 160 - v / max * 120]);
          d.forEach(([k, v], i) => { const [x, y] = pts[i]; if (c.type === 'col') g += `<rect x="${x - bw * 0.32}" y="${y}" width="${bw * 0.64}" height="${160 - y}" rx="3" fill="${i === 0 && c.sort ? 'var(--brand)' : 'var(--muted)'}" opacity="${i === 0 && c.sort ? 1 : 0.55}"/>`; g += `<text x="${x}" y="${y - 5}" text-anchor="middle" class="xs-ax">${fmt(v)}</text><text x="${x}" y="176" text-anchor="middle" class="xs-ax">${lab(k)}</text>`; });
          if (c.type === 'line') g += `<polyline points="${pts.map(p => p.join(',')).join(' ')}" fill="none" stroke="var(--brand)" stroke-width="3"/>` + pts.map(([x, y]) => `<circle cx="${x}" cy="${y}" r="4" fill="var(--brand)"/>`).join('');
        }
        return `<figure class="xs-ch"><figcaption>${A.esc(c.title || A.t(X.chTitle))}</figcaption><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${A.esc(c.title)}">${g}</svg></figure>`;
      }
      V9._sheet = { get st() { return st; }, evalFx: s => evalFx(st, s), pivot: () => pivot(st) };
    } };
})();
