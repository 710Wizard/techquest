/* Beta 1.2 Lab: Machine learning at the help desk (original TechQuest lab, runs fully offline, no libraries).
   Label tickets, split data into training and test sets, train a k-nearest-neighbor spam filter on a 2-feature
   scatter plot, spot overfitting and underfitting, read a confusion matrix, fix bias from unbalanced data, and tell
   classification, regression and clustering apart. Supports CompTIA A+ 220-1202 obj. 4.10, Tech+ and
   CCNA 200-301 v1.1 obj. 6.4 (AI and machine learning in network operations). */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const LABS = V9.LABS; const { shell, missions } = V9._lab;
  const X = {
    data: TL(`Data|Dados|Datos`), train: TL(`Train|Treinar|Entrenar`), ev: TL(`Evaluate|Avaliar|Evaluar`), types: TL(`ML types|Tipos de ML|Tipos de ML`),
    choose: TL(`(choose)|(escolha)|(elige)`), save: TL(`Save|Salvar|Guardar`), saved: TL(`Saved.|Salvo.|Guardado.`),
    spam: TL(`Spam|Spam|Spam`), ham: TL(`Not spam|Não é spam|No es spam`),
    links: TL(`Links in the email|Links no e-mail|Enlaces en el correo`), words: TL(`Money and urgency words|Palavras de dinheiro e urgência|Palabras de dinero y urgencia`),
    trainA: TL(`Training accuracy|Acurácia no treino|Exactitud en entrenamiento`), testA: TL(`Test accuracy|Acurácia no teste|Exactitud en prueba`),
  };
  const CAT = [['', X.choose], ['net', TL(`Network|Rede|Red`)], ['acct', TL(`Account and sign-in|Conta e login|Cuenta e inicio de sesión`)], ['print', TL(`Printing and scanning|Impressão e digitalização|Impresión y escaneo`)], ['hw', TL(`Hardware|Hardware|Hardware`)]];
  const TK = [
    ['t1', TL(`"No website opens and the Wi-Fi icon shows a warning."|"Nenhum site abre e o ícone do Wi-Fi mostra um alerta."|"No abre ningún sitio y el ícono de Wi-Fi muestra una advertencia."`), 'net'],
    ['t2', TL(`"Locked out since this morning's password change."|"Bloqueada desde a troca de senha de hoje cedo."|"Bloqueada desde el cambio de contraseña de esta mañana."`), 'acct'],
    ['t3', TL(`"2nd floor printer says Paper jam in tray 2, but nothing is stuck."|"A impressora do 2º andar diz Atolamento na bandeja 2, mas nada está preso."|"La impresora del 2.º piso dice Atasco en la bandeja 2, pero no hay nada atascado."`), 'print'],
    ['t4', TL(`"Laptop fan is very loud and it shuts down when it gets hot."|"A ventoinha do notebook faz muito barulho e ele desliga quando esquenta."|"El ventilador de la laptop hace mucho ruido y se apaga cuando se calienta."`), 'hw'],
    ['t5', TL(`"The MFA code never arrives on my new phone."|"O código de MFA nunca chega no meu celular novo."|"El código MFA nunca llega a mi teléfono nuevo."`), 'acct'],
    ['t6', TL(`"VPN connects, but the S: shared drive can't be reached."|"A VPN conecta, mas a unidade compartilhada S: não é alcançada."|"La VPN conecta, pero no se llega a la unidad compartida S:."`), 'net'],
    ['t7', TL(`"Scans to email stopped arriving."|"As digitalizações para e-mail pararam de chegar."|"Los escaneos a correo dejaron de llegar."`), 'print'],
    ['t8', TL(`"External monitor flickers when I plug in the dock."|"O monitor externo pisca quando ligo o dock."|"El monitor externo parpadea cuando conecto el dock."`), 'hw'],
  ];
  const SPLIT = [['', X.choose],
    ['same', TL(`Train on all 45 emails, then test on the same 45|Treinar com os 45 e-mails e testar nos mesmos 45|Entrenar con los 45 correos y probar con los mismos 45`)],
    ['r80', TL(`Shuffle, then 35 for training and 10 held out for testing|Embaralhar, depois 35 para treino e 10 guardados para teste|Mezclar, luego 35 para entrenar y 10 reservados para prueba`)],
    ['r20', TL(`Train on 10 and test on 35|Treinar com 10 e testar com 35|Entrenar con 10 y probar con 35`)],
    ['spam', TL(`Train only on the spam emails|Treinar só com os e-mails de spam|Entrenar solo con los correos de spam`)]];
  // [links, money/urgency words, label 1 = spam, test]
  const DATA = [
    [1, 1, 0], [2, 1, 0], [1, 2, 0], [2, 3, 0], [3, 1, 0], [0, 2, 0], [3, 2, 0], [1, 4, 0], [2, 0, 0], [4, 2, 0], [0, 1, 0], [3, 4, 0], [4, 1, 0], [2, 5, 0], [5, 2, 0], [1, 3, 0], [0, 4, 0], [4, 3, 0], [0, 0, 0],
    [8, 8, 1], [7, 9, 1], [9, 7, 1], [8, 6, 1], [6, 8, 1], [9, 9, 1], [7, 7, 1], [8, 9, 1], [6, 7, 1], [9, 6, 1], [7, 5, 1], [5, 8, 1],
    [7.5, 7.5, 0], [2.5, 2, 1], [5.6, 5.4, 0], [5.2, 5.8, 0],
    [7.4, 7.8, 1, 1], [2.4, 2.3, 0, 1], [1, 1.5, 0, 1], [8.5, 8, 1, 1], [3.5, 3, 0, 1], [5.5, 5.8, 1, 1], [6, 4.2, 1, 1], [2, 4, 0, 1], [5.5, 3, 0, 1], [8.6, 6.6, 1, 1],
  ];
  const TR = DATA.filter(d => !d[3]), TE = DATA.filter(d => d[3]);
  const KS = [1, 3, 5, 9, 31];
  const near = (p, k) => TR.map(q => [Math.hypot(q[0] - p[0], q[1] - p[1]), q]).sort((a, b) => a[0] - b[0]).slice(0, k).map(x => x[1]);
  const pred = (p, k) => (near(p, k).reduce((n, q) => n + q[2], 0) * 2 > k ? 1 : 0);
  const acc = (set, k) => Math.round(set.filter(p => pred(p, k) === p[2]).length / set.length * 100);
  const BEST = Math.max(...KS.map(k => acc(TE, k)));
  const NEW = [6.1, 6.3];
  const FIT = [['A', 100, 60, 'over'], ['B', 91, 89, 'good'], ['C', 55, 52, 'under']];
  const FITO = [['', X.choose], ['over', TL(`Overfitting: memorized the training data|Overfitting: decorou os dados de treino|Sobreajuste: memorizó los datos de entrenamiento`)], ['good', TL(`Good fit: ready for a pilot|Bom ajuste: pronto para um piloto|Buen ajuste: listo para un piloto`)], ['under', TL(`Underfitting: too simple to learn the pattern|Underfitting: simples demais para aprender o padrão|Subajuste: demasiado simple para aprender el patrón`)]];
  const BIAS = [
    ['collect', TL(`Collect and label more real incident tickets|Coletar e rotular mais chamados reais de incidente|Recolectar y etiquetar más tickets reales de incidentes`), 1],
    ['weight', TL(`Give the rare class more weight while training|Dar mais peso à classe rara no treino|Dar más peso a la clase rara al entrenar`), 1],
    ['perclass', TL(`Report recall for each class, not only overall accuracy|Medir o recall de cada classe, não só a acurácia geral|Medir el recall de cada clase, no solo la exactitud general`), 1],
    ['pergroup', TL(`Check results per office and per language too|Conferir os resultados por escritório e por idioma também|Revisar los resultados por oficina y por idioma también`), 1],
    ['del', TL(`Remove the 50 incident tickets so the data is cleaner|Apagar os 50 chamados de incidente para os dados ficarem limpos|Borrar los 50 tickets de incidente para que los datos queden limpios`), 0],
    ['ship', TL(`Ship it: 95% accuracy is excellent|Publicar: 95% de acurácia é excelente|Publicarlo: 95% de exactitud es excelente`), 0],
  ];
  const TYP = [
    ['y1', TL(`Route each new ticket to Network, Account, Printing or Hardware|Encaminhar cada chamado novo para Rede, Conta, Impressão ou Hardware|Enviar cada ticket nuevo a Red, Cuenta, Impresión o Hardware`), 'cls'],
    ['y2', TL(`Predict how many hours a ticket will take to close|Prever quantas horas um chamado vai levar para fechar|Predecir cuántas horas tardará un ticket en cerrarse`), 'reg'],
    ['y3', TL(`Group thousands of unlabeled alerts into similar families|Agrupar milhares de alertas sem rótulo em famílias parecidas|Agrupar miles de alertas sin etiqueta en familias parecidas`), 'clu'],
    ['y4', TL(`Decide if an email is phishing or not|Decidir se um e-mail é phishing ou não|Decidir si un correo es phishing o no`), 'cls'],
    ['y5', TL(`Forecast next month's disk usage on the file server|Prever o uso de disco do servidor de arquivos no mês que vem|Pronosticar el uso de disco del servidor de archivos el próximo mes`), 'reg'],
    ['y6', TL(`Find groups of laptops with similar crash patterns, with no labels|Achar grupos de notebooks com padrões de travamento parecidos, sem rótulos|Encontrar grupos de laptops con patrones de fallos parecidos, sin etiquetas`), 'clu'],
  ];
  const TYPO = [['', X.choose], ['cls', TL(`Classification|Classificação|Clasificación`)], ['reg', TL(`Regression|Regressão|Regresión`)], ['clu', TL(`Clustering|Agrupamento (clustering)|Agrupamiento (clustering)`)]];
  const num = s => { const m = String(s || '').replace(',', '.').match(/-?\d+(\.\d+)?/); if (!m) return NaN; const n = +m[0]; return n <= 1 && /\./.test(m[0]) ? n * 100 : n; };
  const fresh = () => ({ lab: {}, split: '', k: 1, fit: {}, cm: { acc: '', rec: '', cell: '' }, bias: { sel: [], done: false }, ty: {} });
  const SOL = [
    st => { TK.forEach(([k, , c]) => { st.lab[k] = c; }); },
    st => { st.split = 'r80'; },
    st => { st.k = 5; },
    st => { FIT.forEach(([k, , , v]) => { st.fit[k] = v; }); },
    st => { st.cm = { acc: '92', rec: '80', cell: 'fp' }; },
    st => { st.bias = { sel: BIAS.filter(b => b[2]).map(b => b[0]), done: true }; },
    st => { TYP.forEach(([k, , v]) => { st.ty[k] = v; }); },
  ];
  const biasOK = b => b.done && BIAS.every(([k, , good]) => !!good === b.sel.includes(k));

  // 2-feature scatter plot of the spam data, drawn as inline SVG
  const plot = (A, st, showTest) => {
    const S = 23, P = 22, px = x => P + x * S, py = y => P + (10 - y) * S, W = P * 2 + S * 10;
    const pt = (d, extra) => d[2] ? `<rect x="${px(d[0]) - 5}" y="${py(d[1]) - 5}" width="10" height="10" fill="#DC2626" ${extra || ''}/>` : `<circle cx="${px(d[0])}" cy="${py(d[1])}" r="5.5" fill="#2563EB" ${extra || ''}/>`;
    let g = `<rect x="${P}" y="${P}" width="${S * 10}" height="${S * 10}" fill="none" stroke="currentColor" stroke-opacity=".25"/>`;
    for (let i = 0; i <= 10; i += 5) g += `<text x="${px(i)}" y="${W - 6}" font-size="10" text-anchor="middle" fill="currentColor">${i}</text><text x="8" y="${py(i) + 3}" font-size="10" text-anchor="middle" fill="currentColor">${i}</text>`;
    TR.forEach(d => { g += pt(d); });
    if (showTest) {
      TE.forEach(d => { const ok = pred(d, st.k) === d[2]; g += `<path d="M${px(d[0])} ${py(d[1]) - 8}l8 8-8 8-8-8z" fill="${d[2] ? '#FCA5A5' : '#93C5FD'}" stroke="${ok ? 'currentColor' : '#F59E0B'}" stroke-width="${ok ? 1 : 3}" ${ok ? '' : 'stroke-dasharray="3 2"'}/>`; });
      near(NEW, st.k).forEach(q => { g += `<line x1="${px(NEW[0])}" y1="${py(NEW[1])}" x2="${px(q[0])}" y2="${py(q[1])}" stroke="currentColor" stroke-opacity=".45" stroke-width="1.2"/>`; });
      const nv = pred(NEW, st.k);
      g += `<circle cx="${px(NEW[0])}" cy="${py(NEW[1])}" r="9" fill="var(--card)" stroke="${nv ? '#DC2626' : '#2563EB'}" stroke-width="3"/><text x="${px(NEW[0])}" y="${py(NEW[1]) + 4}" font-size="11" font-weight="800" text-anchor="middle" fill="currentColor">?</text>`;
    }
    return `<svg class="ml-plot" viewBox="0 0 ${W} ${W}" role="img" aria-label="${A.esc(A.t(X.links))} / ${A.esc(A.t(X.words))}">${g}</svg>
      <p class="xs-st"><b>x</b>: ${A.esc(A.t(X.links))} · <b>y</b>: ${A.esc(A.t(X.words))}</p>
      <p class="ml-leg"><span><i class="ml-sq"></i> ${A.esc(A.t(X.spam))}</span><span><i class="ml-ci"></i> ${A.esc(A.t(X.ham))}</span>${showTest ? `<span><i class="ml-di"></i> ${A.esc(A.t(TL(`Test email (dashed orange = wrong)|E-mail de teste (laranja tracejado = errou)|Correo de prueba (naranja discontinuo = error)`)))}</span>` : ''}</p>`;
  };

  LABS.ml = { ic: '', t: TL(`Machine learning: train a ticket and spam model|Machine learning: treine um modelo de chamados e spam|Machine learning: entrena un modelo de tickets y spam`), d: TL(`Label data, split it, train a nearest-neighbor model, read accuracy and a confusion matrix, catch overfitting and bias. Runs offline.|Rotule dados, separe treino e teste, treine um modelo de vizinho mais próximo, leia acurácia e matriz de confusão, pegue overfitting e viés. Funciona offline.|Etiqueta datos, sepáralos, entrena un modelo de vecino más cercano, lee la exactitud y una matriz de confusión, detecta sobreajuste y sesgo. Funciona sin conexión.`),
    run($app, A, lab) {
      let st = fresh(), tab = 'data', msg = null;
      const reset = k => { st = fresh(); for (let j = 0; j < k; j++) SOL[j](st); msg = null; };
      const M = [
        { t: TL(`TechQuest Logistics wants a model that routes new tickets automatically. First it needs labeled examples: give each of these 8 tickets the right category.|A TechQuest Logistics quer um modelo que encaminhe chamados novos sozinho. Primeiro ele precisa de exemplos rotulados: dê a categoria certa a cada um destes 8 chamados.|TechQuest Logistics quiere un modelo que enrute los tickets nuevos solo. Primero necesita ejemplos etiquetados: da a cada uno de estos 8 tickets la categoría correcta.`),
          hint: TL(`Ask what has to be fixed: Wi-Fi and VPN paths are Network; passwords and MFA are Account; jams and scan-to-email are Printing; fans and docks are Hardware.|Pergunte o que precisa ser consertado: Wi-Fi e caminho da VPN são Rede; senha e MFA são Conta; atolamento e digitalização são Impressão; ventoinha e dock são Hardware.|Pregunta qué hay que arreglar: Wi-Fi y la ruta de la VPN son Red; contraseñas y MFA son Cuenta; atascos y escaneo a correo son Impresión; ventiladores y docks son Hardware.`),
          check: () => TK.every(([k, , c]) => st.lab[k] === c),
          why: () => { const bad = TK.filter(([k, , c]) => st.lab[k] && st.lab[k] !== c).length, miss = TK.filter(([k]) => !st.lab[k]).length; return TL([`${miss} without a label and ${bad} with the wrong one.`, `${miss} sem rótulo e ${bad} com o rótulo errado.`, `${miss} sin etiqueta y ${bad} con la etiqueta equivocada.`]); },
          win: TL(`Labels are the answers a model learns from. If two technicians label the same ticket differently, the model learns the confusion too, so teams write a short labeling guide first.|Os rótulos são as respostas com que o modelo aprende. Se dois técnicos rotulam o mesmo chamado de jeitos diferentes, o modelo aprende a confusão também; por isso as equipes escrevem antes um guia curto de rotulagem.|Las etiquetas son las respuestas de las que aprende el modelo. Si dos técnicos etiquetan distinto el mismo ticket, el modelo aprende la confusión también; por eso los equipos escriben antes una guía corta de etiquetado.`) },
        { t: TL(`Now the spam filter. You have 45 labeled emails. Choose how to split them so you can measure the model honestly.|Agora o filtro de spam. Você tem 45 e-mails rotulados. Escolha como separar para medir o modelo com honestidade.|Ahora el filtro de spam. Tienes 45 correos etiquetados. Elige cómo dividirlos para medir el modelo con honestidad.`),
          hint: TL(`Keep some emails the model never sees during training, picked at random, and test on those.|Guarde alguns e-mails que o modelo nunca vê no treino, escolhidos ao acaso, e teste com eles.|Reserva algunos correos que el modelo nunca ve al entrenar, elegidos al azar, y prueba con esos.`),
          check: () => st.split === 'r80',
          why: () => st.split === 'same' ? TL(`Testing on the training data is like grading a test with the answer key in hand: the score looks perfect and means nothing.|Testar com os dados de treino é como corrigir uma prova com o gabarito na mão: a nota parece perfeita e não diz nada.|Probar con los datos de entrenamiento es como corregir un examen con la clave en la mano: la nota parece perfecta y no dice nada.`) : st.split === 'spam' ? TL(`A model that has never seen a normal email can't learn what "not spam" looks like.|Um modelo que nunca viu um e-mail normal não aprende como é um "não spam".|Un modelo que nunca vio un correo normal no puede aprender cómo es un "no spam".`) : st.split === 'r20' ? TL(`Backwards: most data should go to training. About 70–80% train, 20–30% test is common.|Ao contrário: a maior parte vai para o treino. Uns 70–80% treino e 20–30% teste é comum.|Al revés: la mayoría va a entrenamiento. Lo común es 70–80% entrenamiento y 20–30% prueba.`) : TL(`Choose a split and save it.|Escolha uma divisão e salve.|Elige una división y guárdala.`),
          win: TL(`The held-out test set plays the role of next week's email. Shuffling first keeps one type of email from ending up only in training or only in testing.|O conjunto de teste guardado faz o papel dos e-mails da semana que vem. Embaralhar antes evita que um tipo de e-mail fique só no treino ou só no teste.|El conjunto de prueba reservado hace el papel de los correos de la próxima semana. Mezclar antes evita que un tipo de correo quede solo en entrenamiento o solo en prueba.`) },
        { t: TL(`Train a k-nearest-neighbor model: a new email gets the label most of its k closest training emails have. Try each k and keep the one with the best TEST accuracy.|Treine um modelo de k vizinhos mais próximos: um e-mail novo recebe o rótulo que a maioria dos seus k e-mails de treino mais próximos tem. Teste cada k e fique com o de melhor acurácia no TESTE.|Entrena un modelo de k vecinos más cercanos: un correo nuevo recibe la etiqueta que tiene la mayoría de sus k correos de entrenamiento más cercanos. Prueba cada k y quédate con el de mejor exactitud en PRUEBA.`),
          hint: TL(`k = 1 copies a single neighbor, so one odd email fools it. k = 31 votes with almost everyone, so the bigger class always wins. Look in between.|k = 1 copia um único vizinho, então um e-mail estranho o engana. k = 31 vota com quase todos, então a classe maior sempre ganha. Procure no meio.|k = 1 copia un solo vecino, así que un correo raro lo engaña. k = 31 vota con casi todos, así que la clase mayor siempre gana. Busca en el medio.`),
          check: () => st.split === 'r80' && acc(TE, st.k) === BEST,
          why: () => st.k === 1 ? TL(`100% on training but much lower on test: that's overfitting.|100% no treino e bem menos no teste: isso é overfitting.|100% en entrenamiento y mucho menos en prueba: eso es sobreajuste.`) : st.k === 31 ? TL(`It now says "not spam" for everything, because not-spam is the bigger class: underfitting.|Agora diz "não é spam" para tudo, porque essa é a classe maior: underfitting.|Ahora dice "no es spam" para todo, porque es la clase mayor: subajuste.`) : TL(`Another k scores higher on the test set.|Outro k acerta mais no conjunto de teste.|Otro k acierta más en el conjunto de prueba.`),
          win: TL(`You tuned a setting (a hyperparameter) using held-out data. Real teams keep a third, final test set untouched until the very end, so the tuning itself can't overfit.|Você ajustou uma configuração (um hiperparâmetro) com dados guardados. Equipes reais mantêm um terceiro conjunto de teste final intocado até o fim, para o próprio ajuste não causar overfitting.|Ajustaste una configuración (un hiperparámetro) con datos reservados. Los equipos reales guardan un tercer conjunto de prueba final intacto hasta el final, para que el propio ajuste no sobreajuste.`) },
        { t: TL(`Three vendors sent ticket-routing models with their scores. Diagnose each one.|Três fornecedores mandaram modelos de encaminhamento de chamados com suas notas. Diagnostique cada um.|Tres proveedores enviaron modelos de enrutamiento de tickets con sus puntajes. Diagnostica cada uno.`),
          hint: TL(`Big gap between training and test = overfitting. Both low = underfitting. Both high and close = good fit.|Grande diferença entre treino e teste = overfitting. Os dois baixos = underfitting. Os dois altos e próximos = bom ajuste.|Gran diferencia entre entrenamiento y prueba = sobreajuste. Los dos bajos = subajuste. Los dos altos y cercanos = buen ajuste.`),
          check: () => FIT.every(([k, , , v]) => st.fit[k] === v),
          why: () => TL(`Compare the two numbers on each row: the gap matters as much as the score.|Compare os dois números de cada linha: a diferença importa tanto quanto a nota.|Compara los dos números de cada fila: la diferencia importa tanto como el puntaje.`),
          win: TL(`Always ask a vendor for accuracy on data the model never saw, ideally your own tickets, before you trust a demo.|Sempre peça ao fornecedor a acurácia em dados que o modelo nunca viu, de preferência os seus chamados, antes de confiar numa demonstração.|Pide siempre al proveedor la exactitud con datos que el modelo nunca vio, idealmente tus propios tickets, antes de confiar en una demo.`) },
        { t: TL(`The spam filter was tested on 200 new emails. Read the confusion matrix: type the accuracy and the spam recall (share of real spam that was caught), and pick the cell for "Finance lost a supplier's invoice to the spam folder".|O filtro de spam foi testado com 200 e-mails novos. Leia a matriz de confusão: digite a acurácia e o recall de spam (parte do spam real que foi pego) e escolha a célula de "O Financeiro perdeu a nota de um fornecedor na pasta de spam".|El filtro de spam se probó con 200 correos nuevos. Lee la matriz de confusión: escribe la exactitud y el recall de spam (parte del spam real que se detectó) y elige la celda de "Finanzas perdió la factura de un proveedor en la carpeta de spam".`),
          hint: TL(`Accuracy = (40 + 144) / 200. Recall = 40 / (40 + 10). The lost invoice was really not spam but went to spam.|Acurácia = (40 + 144) / 200. Recall = 40 / (40 + 10). A nota perdida não era spam, mas foi para o spam.|Exactitud = (40 + 144) / 200. Recall = 40 / (40 + 10). La factura perdida no era spam, pero fue a spam.`),
          check: () => num(st.cm.acc) === 92 && num(st.cm.rec) === 80 && st.cm.cell === 'fp',
          why: () => num(st.cm.acc) !== 92 ? TL(`Accuracy counts every correct answer, both kinds, out of all 200.|A acurácia conta todo acerto, dos dois tipos, sobre os 200.|La exactitud cuenta todos los aciertos, de los dos tipos, sobre los 200.`) : num(st.cm.rec) !== 80 ? TL(`Recall only looks at the 50 emails that really were spam.|O recall só olha os 50 e-mails que eram spam de verdade.|El recall solo mira los 50 correos que de verdad eran spam.`) : TL(`A real email sent to spam is a false positive.|Um e-mail legítimo mandado para o spam é um falso positivo.|Un correo legítimo enviado a spam es un falso positivo.`),
          win: TL(`For a spam filter, false positives (real mail lost) usually hurt more than a few missed spam emails, so teams tune for high precision. For a malware detector it's the opposite: missing an attack is worse.|Num filtro de spam, falsos positivos (e-mail legítimo perdido) costumam doer mais que alguns spams que passam, então as equipes ajustam para alta precisão. Num detector de malware é o contrário: deixar um ataque passar é pior.|En un filtro de spam, los falsos positivos (correo legítimo perdido) suelen doler más que algunos spam que pasan, así que se ajusta para alta precisión. En un detector de malware es al revés: dejar pasar un ataque es peor.`) },
        { t: TL(`A "security incident" detector was trained on 1,000 tickets: 950 normal and only 50 incidents, 90% of them from the São Paulo office. It never flags anything, yet reports 95% accuracy. Pick every right fix, then retrain.|Um detector de "incidente de segurança" foi treinado com 1.000 chamados: 950 normais e só 50 incidentes, 90% deles do escritório de São Paulo. Ele nunca alerta nada, mas mostra 95% de acurácia. Escolha todas as correções certas e retreine.|Un detector de "incidente de seguridad" se entrenó con 1.000 tickets: 950 normales y solo 50 incidentes, 90% de ellos de la oficina de São Paulo. Nunca alerta nada, pero muestra 95% de exactitud. Elige todas las correcciones correctas y vuelve a entrenar.`),
          hint: TL(`More real examples of the rare class, extra weight for it, recall per class, and results per group. Never delete the rare class or trust accuracy alone.|Mais exemplos reais da classe rara, peso extra para ela, recall por classe e resultados por grupo. Nunca apague a classe rara nem confie só na acurácia.|Más ejemplos reales de la clase rara, peso extra para ella, recall por clase y resultados por grupo. Nunca borres la clase rara ni confíes solo en la exactitud.`),
          check: () => biasOK(st.bias),
          why: () => { const s = st.bias.sel; if (s.includes('ship')) return TL(`A model that always answers "normal" is 95% accurate here and catches zero incidents.|Um modelo que sempre responde "normal" acerta 95% aqui e não pega nenhum incidente.|Un modelo que siempre responde "normal" acierta 95% aquí y no detecta ningún incidente.`); if (s.includes('del')) return TL(`Deleting the rare class makes the bias total: the model would never learn what an incident looks like.|Apagar a classe rara deixa o viés total: o modelo nunca aprenderia como é um incidente.|Borrar la clase rara hace el sesgo total: el modelo nunca aprendería cómo es un incidente.`); if (!st.bias.done) return TL(`Press Retrain after choosing.|Aperte Retreinar depois de escolher.|Pulsa Reentrenar después de elegir.`); return TL(`Some good fixes are still unchecked.|Ainda há boas correções sem marcar.|Todavía hay buenas correcciones sin marcar.`); },
          win: TL(`Unbalanced data is the most common source of bias at work. The same check protects people: a model trained mostly on one office, language or group of users can quietly fail everyone else.|Dados desbalanceados são a fonte mais comum de viés no trabalho. A mesma verificação protege pessoas: um modelo treinado quase só com um escritório, idioma ou grupo de usuários pode falhar em silêncio com todos os outros.|Los datos desbalanceados son la fuente más común de sesgo en el trabajo. La misma revisión protege a las personas: un modelo entrenado casi solo con una oficina, idioma o grupo de usuarios puede fallar en silencio con todos los demás.`) },
        { t: TL(`Last step: match each IT task to the kind of machine learning that fits it.|Último passo: ligue cada tarefa de TI ao tipo de machine learning que combina com ela.|Último paso: une cada tarea de TI con el tipo de machine learning que le corresponde.`),
          hint: TL(`Classification picks a category. Regression predicts a number. Clustering finds groups when nobody labeled the data.|Classificação escolhe uma categoria. Regressão prevê um número. Agrupamento acha grupos quando ninguém rotulou os dados.|La clasificación elige una categoría. La regresión predice un número. El agrupamiento encuentra grupos cuando nadie etiquetó los datos.`),
          check: () => TYP.every(([k, , v]) => st.ty[k] === v),
          why: () => TL([`${TYP.filter(([k, , v]) => st.ty[k] !== v).length} still wrong or empty.`, `${TYP.filter(([k, , v]) => st.ty[k] !== v).length} ainda errado(s) ou vazio(s).`, `${TYP.filter(([k, , v]) => st.ty[k] !== v).length} todavía incorrecto(s) o vacío(s).`]),
          win: TL(`Classification and regression are supervised learning (they need labels); clustering is unsupervised. Generative AI, like the chat assistants in the next lab, is trained on huge amounts of text to predict what comes next.|Classificação e regressão são aprendizado supervisionado (precisam de rótulos); agrupamento é não supervisionado. A IA generativa, como os assistentes de chat do próximo laboratório, é treinada com enormes quantidades de texto para prever o que vem depois.|La clasificación y la regresión son aprendizaje supervisado (necesitan etiquetas); el agrupamiento es no supervisado. La IA generativa, como los asistentes de chat del próximo laboratorio, se entrena con enormes cantidades de texto para predecir lo que sigue.`) },
      ];
      const TABS = ['data', 'data', 'train', 'train', 'ev', 'ev', 'types'];
      M.forEach((m, k) => { m.setup = force => { if (force || k === 0 || !M.slice(0, k).every(x => x.check())) reset(k); tab = TABS[k]; msg = null; }; });
      const el = shell($app, A, lab, '');
      missions(el, A, 'ml', M, (body) => {
        const say = (ok, t) => { msg = [ok, t]; A.play(ok ? 'ok' : 'bad'); };
        const sel = (cls, opts, cur, attr = '') => `<select class="${cls}" ${attr}>${opts.map(([v, l]) => `<option value="${v}" ${String(v) === String(cur) ? 'selected' : ''}>${A.esc(typeof l === 'string' ? l : A.t(l))}</option>`).join('')}</select>`;
        const inp = (cls, val, ph) => `<input class="${cls} mono" value="${A.esc(val == null ? '' : String(val))}" placeholder="${A.esc(ph || '')}" inputmode="decimal" autocomplete="off">`;
        const paint = () => {
          let h = '';
          if (tab === 'data') {
            h = `<div class="dr-form"><b>${A.t(TL(`Label the tickets|Rotule os chamados|Etiqueta los tickets`))}</b>${TK.map(([k, l]) => `<div class="ph-tk"><p>${A.esc(A.t(l))}</p>${sel('ml-l', CAT, st.lab[k] || '', `data-tk="${k}"`)}</div>`).join('')}<button class="btn small ml-lgo">${A.t(X.save)}</button></div>
              <div class="dr-form"><b>${A.t(TL(`Spam dataset: 45 labeled emails (18 spam, 27 not spam)|Base de spam: 45 e-mails rotulados (18 spam, 27 não spam)|Datos de spam: 45 correos etiquetados (18 spam, 27 no spam)`))}</b><label>${A.t(TL(`How to split the data|Como separar os dados|Cómo dividir los datos`))} ${sel('ml-s', SPLIT, st.split)}</label><button class="btn small ml-sgo">${A.t(X.save)}</button>${st.split === 'r80' ? `<p class="ok-t">${A.t(TL(`35 training emails · 10 test emails held out|35 e-mails de treino · 10 e-mails de teste guardados|35 correos de entrenamiento · 10 correos de prueba reservados`))}</p>` : ''}</div>`;
          }
          if (tab === 'train') {
            if (st.split !== 'r80') h = `<div class="dr-form"><p>${A.t(TL(`Split the data on the Data tab first: you need a test set to measure anything.|Separe os dados na aba Dados primeiro: sem conjunto de teste não dá para medir nada.|Divide primero los datos en la pestaña Datos: sin conjunto de prueba no se puede medir nada.`))}</p></div>`;
            else h = `<div class="dr-form"><b>${A.t(TL(`k-nearest neighbors|k vizinhos mais próximos|k vecinos más cercanos`))}</b><div class="seg ml-k">${KS.map(k => `<button class="${st.k === k ? 'on' : ''}" data-k="${k}">k = ${k}</button>`).join('')}</div>${plot(A, st, true)}
              <table class="win-t ml-t"><tr><th>k</th><th>${A.t(X.trainA)}</th><th>${A.t(X.testA)}</th></tr><tr><td>${st.k}</td><td class="ml-tra">${acc(TR, st.k)}%</td><td class="ml-tea">${acc(TE, st.k)}%</td></tr></table>
              <p class="xs-st">${A.t(TL(`The ? is a brand-new email. Lines show its k nearest neighbors; its ring color is the prediction.|O ? é um e-mail novinho. As linhas mostram seus k vizinhos mais próximos; a cor do anel é a previsão.|El ? es un correo nuevo. Las líneas muestran sus k vecinos más cercanos; el color del anillo es la predicción.`))} ${A.t(pred(NEW, st.k) ? X.spam : X.ham)}.</p></div>
              <div class="dr-form"><b>${A.t(TL(`Vendor models: ticket routing|Modelos de fornecedores: encaminhamento de chamados|Modelos de proveedores: enrutamiento de tickets`))}</b><table class="win-t"><tr><th></th><th>${A.t(X.trainA)}</th><th>${A.t(X.testA)}</th></tr>${FIT.map(([k, a, b]) => `<tr><td><b>${k}</b></td><td>${a}%</td><td>${b}%</td></tr>`).join('')}</table>${FIT.map(([k]) => `<label>${A.t(TL(`Model|Modelo|Modelo`))} ${k} ${sel('ml-f', FITO, st.fit[k] || '', `data-fit="${k}"`)}</label>`).join('')}<button class="btn small ml-fgo">${A.t(X.save)}</button></div>`;
          }
          if (tab === 'ev') {
            const c = st.cm, b = st.bias;
            h = `<div class="dr-form"><b>${A.t(TL(`Confusion matrix: 200 test emails|Matriz de confusão: 200 e-mails de teste|Matriz de confusión: 200 correos de prueba`))}</b><table class="win-t ml-cm"><tr><th></th><th>${A.t(TL(`Predicted spam|Previsto spam|Predicho spam`))}</th><th>${A.t(TL(`Predicted not spam|Previsto não spam|Predicho no spam`))}</th></tr><tr><th>${A.t(TL(`Really spam|Spam de verdade|Spam de verdad`))}</th><td>40 <small>TP</small></td><td>10 <small>FN</small></td></tr><tr><th>${A.t(TL(`Really not spam|Não spam de verdade|No spam de verdad`))}</th><td>6 <small>FP</small></td><td>144 <small>TN</small></td></tr></table>
              <label>${A.t(TL(`Accuracy (%)|Acurácia (%)|Exactitud (%)`))} ${inp('ml-ca', c.acc, '0–100')}</label><label>${A.t(TL(`Spam recall (%)|Recall de spam (%)|Recall de spam (%)`))} ${inp('ml-cr', c.rec, '0–100')}</label><label>${A.t(TL(`"Finance lost a supplier's invoice to spam" is…|"O Financeiro perdeu a nota de um fornecedor no spam" é…|"Finanzas perdió la factura de un proveedor en spam" es…`))} ${sel('ml-cc', [['', X.choose], ['tp', 'TP · true positive'], ['fn', 'FN · false negative'], ['fp', 'FP · false positive'], ['tn', 'TN · true negative']], c.cell)}</label><button class="btn small ml-cgo">${A.t(X.save)}</button></div>
              <div class="dr-form"><b>${A.t(TL(`Incident detector: training data|Detector de incidentes: dados de treino|Detector de incidentes: datos de entrenamiento`))}</b><div class="ml-bars"><span style="--w:95%">${A.t(TL(`Normal|Normal|Normal`))} · 950</span><span class="r" style="--w:5%">${A.t(TL(`Incident|Incidente|Incidente`))} · 50</span></div>
              <p class="mono xs-st">${b.done && biasOK(b) ? A.t(TL(`Retrained: accuracy 93% · incident recall 84% · Recife office recall 81%|Retreinado: acurácia 93% · recall de incidentes 84% · recall do escritório de Recife 81%|Reentrenado: exactitud 93% · recall de incidentes 84% · recall de la oficina de Recife 81%`)) : A.t(TL(`Current model: accuracy 95% · incident recall 0%|Modelo atual: acurácia 95% · recall de incidentes 0%|Modelo actual: exactitud 95% · recall de incidentes 0%`))}</p>
              ${BIAS.map(([k, l]) => `<label class="row"><input type="checkbox" data-b="${k}" ${b.sel.includes(k) ? 'checked' : ''}> ${A.esc(A.t(l))}</label>`).join('')}<button class="btn small ml-bgo">${A.t(TL(`Retrain|Retreinar|Reentrenar`))}</button></div>`;
          }
          if (tab === 'types') {
            h = `<div class="dr-form"><b>${A.t(TL(`Which kind of machine learning?|Que tipo de machine learning?|¿Qué tipo de machine learning?`))}</b>${TYP.map(([k, l]) => `<div class="ph-tk"><p>${A.esc(A.t(l))}</p>${sel('ml-y', TYPO, st.ty[k] || '', `data-ty="${k}"`)}</div>`).join('')}<button class="btn small ml-ygo">${A.t(X.save)}</button></div>`;
          }
          const tabs = [['data', X.data], ['train', X.train], ['ev', X.ev], ['types', X.types]];
          body.innerHTML = `<div class="win"><div class="win-bar">${UIC('ai', 16)} ML Studio <small>(${A.t(TL(`practice, offline|treino, offline|práctica, sin conexión`))})</small></div><div class="win-tabs">${tabs.map(([k, t]) => `<button data-tab="${k}" class="${tab === k ? 'on' : ''}">${A.t(t)}</button>`).join('')}</div><div class="win-a">${h}${msg ? `<div class="fb ${msg[0] ? 'good' : 'bad'}">${A.t(msg[1])}</div>` : ''}</div></div>`;
          const q = s => body.querySelector(s); const all = (s, f) => body.querySelectorAll(s).forEach(f);
          all('[data-tab]', b => b.onclick = () => { tab = b.dataset.tab; msg = null; paint(); });
          if (q('.ml-lgo')) q('.ml-lgo').onclick = () => { all('[data-tk]', s => { st.lab[s.dataset.tk] = s.value; }); say(1, X.saved); paint(); };
          if (q('.ml-sgo')) q('.ml-sgo').onclick = () => { st.split = q('.ml-s').value; say(1, X.saved); paint(); };
          all('[data-k]', b => b.onclick = () => { st.k = +b.dataset.k; msg = null; paint(); });
          if (q('.ml-fgo')) q('.ml-fgo').onclick = () => { all('[data-fit]', s => { st.fit[s.dataset.fit] = s.value; }); say(1, X.saved); paint(); };
          if (q('.ml-cgo')) q('.ml-cgo').onclick = () => { st.cm = { acc: q('.ml-ca').value.trim(), rec: q('.ml-cr').value.trim(), cell: q('.ml-cc').value }; say(1, X.saved); paint(); };
          if (q('.ml-bgo')) q('.ml-bgo').onclick = () => { const s = []; all('[data-b]', c => { if (c.checked) s.push(c.dataset.b); }); st.bias = { sel: s, done: true }; say(biasOK(st.bias), biasOK(st.bias) ? TL(`Retrained with balanced data and per-group checks.|Retreinado com dados balanceados e verificação por grupo.|Reentrenado con datos balanceados y revisión por grupo.`) : TL(`Retrained, but the incident recall is still poor.|Retreinado, mas o recall de incidentes continua ruim.|Reentrenado, pero el recall de incidentes sigue siendo malo.`)); paint(); };
          all('[data-tk]', s => s.onchange = () => { st.lab[s.dataset.tk] = s.value; });
          if (q('.ml-s')) q('.ml-s').onchange = () => { st.split = q('.ml-s').value; };
          all('[data-fit]', s => s.onchange = () => { st.fit[s.dataset.fit] = s.value; });
          if (q('.ml-ca')) { q('.ml-ca').oninput = () => { st.cm.acc = q('.ml-ca').value.trim(); }; q('.ml-cr').oninput = () => { st.cm.rec = q('.ml-cr').value.trim(); }; q('.ml-cc').onchange = () => { st.cm.cell = q('.ml-cc').value; }; }
          all('[data-b]', c => c.onchange = () => { const s = []; all('[data-b]', x => { if (x.checked) s.push(x.dataset.b); }); st.bias = { sel: s, done: false }; });
          all('[data-ty]', s => s.onchange = () => { st.ty[s.dataset.ty] = s.value; });
          if (q('.ml-ygo')) q('.ml-ygo').onclick = () => { all('[data-ty]', s => { st.ty[s.dataset.ty] = s.value; }); say(1, X.saved); paint(); };
        };
        paint();
      });
      V9._ml = { get st() { return st; }, acc: k => [acc(TR, k), acc(TE, k)], BEST, KS };
    } };
})();
