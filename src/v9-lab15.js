/* Beta 1.2 Lab: Hashing and encryption at work (original TechQuest lab, fully offline).
   A small hand-written SHA-256 (checked against the standard test vectors in tests/seclab.js) powers: the avalanche effect,
   verifying a download against the vendor's hash, why leaked unsalted password hashes are dangerous, decrypting a message with a
   shared key that came by phone, and choosing hashing vs symmetric vs asymmetric encryption. Supports Security+ SY0-701 obj. 1.4,
   A+ 220-1202 obj. 2.x and Tech+ domain 6. The practice cipher is a teaching tool, not real protection. */
(function () {
  const TL = window.TQ_L; const V9 = window.V9; const LABS = V9.LABS; const { shell, missions } = V9._lab;

  // ---- SHA-256 (FIPS 180-4), bytes in, hex out
  const K = new Uint32Array([0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174, 0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070, 0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2]);
  const ror = (x, n) => (x >>> n) | (x << (32 - n));
  function sha256bytes(msg) {
    const l = msg.length, nb = ((l + 9 + 63) >> 6) << 6, b = new Uint8Array(nb); b.set(msg); b[l] = 0x80;
    const bits = l * 8; const dv = new DataView(b.buffer); dv.setUint32(nb - 4, bits >>> 0); dv.setUint32(nb - 8, Math.floor(bits / 4294967296));
    const H = new Uint32Array([0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]); const w = new Uint32Array(64);
    for (let o = 0; o < nb; o += 64) {
      for (let i = 0; i < 16; i++) w[i] = dv.getUint32(o + i * 4);
      for (let i = 16; i < 64; i++) { const s0 = ror(w[i - 15], 7) ^ ror(w[i - 15], 18) ^ (w[i - 15] >>> 3), s1 = ror(w[i - 2], 17) ^ ror(w[i - 2], 19) ^ (w[i - 2] >>> 10); w[i] = (w[i - 16] + s0 + w[i - 7] + s1) | 0; }
      let [a, bb, c, d, e, f, g, h] = H;
      for (let i = 0; i < 64; i++) { const t1 = (h + (ror(e, 6) ^ ror(e, 11) ^ ror(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + w[i]) | 0, t2 = ((ror(a, 2) ^ ror(a, 13) ^ ror(a, 22)) + ((a & bb) ^ (a & c) ^ (bb & c))) | 0; h = g; g = f; f = e; e = (d + t1) | 0; d = c; c = bb; bb = a; a = (t1 + t2) | 0; }
      H[0] += a; H[1] += bb; H[2] += c; H[3] += d; H[4] += e; H[5] += f; H[6] += g; H[7] += h;
    }
    const out = new Uint8Array(32); const ov = new DataView(out.buffer); H.forEach((x, i) => ov.setUint32(i * 4, x)); return out;
  }
  const hex = u => Array.from(u, x => x.toString(16).padStart(2, '0')).join('');
  const utf8 = s => new TextEncoder().encode(s);
  const sha256 = s => hex(sha256bytes(typeof s === 'string' ? utf8(s) : s));
  // Practice stream cipher: key stream = SHA-256(key:block). Same function encrypts and decrypts.
  const xorKey = (bytes, key) => { const out = new Uint8Array(bytes.length); for (let i = 0; i < bytes.length; i += 32) { const ks = sha256bytes(utf8(key + ':' + (i >> 5))); for (let j = 0; j < 32 && i + j < bytes.length; j++) out[i + j] = bytes[i + j] ^ ks[j]; } return out; };
  const fromHex = h => new Uint8Array((h.match(/../g) || []).map(x => parseInt(x, 16)));
  const decryptText = (ctHex, key) => { const b = xorKey(fromHex(ctHex), key); const s = new TextDecoder('utf-8', { fatal: false }).decode(b); const bad = (s.match(/[^\x20-\x7EÀ-ÿ]/g) || []).length; return bad > 2 ? null : s; };

  const X = {
    hash: TL(`Hash|Hash|Hash`), verify: TL(`Downloads|Downloads|Descargas`), pw: TL(`Passwords|Senhas|Contraseñas`), cipher: TL(`Encrypt|Criptografar|Cifrar`), pick: TL(`Which tool?|Qual ferramenta?|¿Qué herramienta?`),
    choose: TL(`(choose)|(escolha)|(elige)`), save: TL(`Save|Salvar|Guardar`), saved: TL(`Saved.|Salvo.|Guardado.`), go: TL(`Compute SHA-256|Calcular SHA-256|Calcular SHA-256`),
  };
  const P1 = 'Pay R$ 100 to Ana Souza', P2 = 'Pay R$ 900 to Ana Souza';
  const AVA = [['', X.choose], ['all', TL(`About half the characters change: it looks like a totally new hash|Cerca de metade dos caracteres muda: parece um hash totalmente novo|Cambia cerca de la mitad de los caracteres: parece un hash totalmente nuevo`)], ['one', TL(`Only one character of the hash changes|Só um caractere do hash muda|Solo cambia un carácter del hash`)], ['same', TL(`The hash stays the same|O hash continua igual|El hash sigue igual`)]];
  const OFFICIAL = 'TQ-Agent 2.4.1 | signed release build | 41 MB';
  const FILES = [
    ['mirror', TL(`tq-agent-2.4.1.msi from a "fast download" mirror|tq-agent-2.4.1.msi de um espelho de "download rápido"|tq-agent-2.4.1.msi de un espejo de "descarga rápida"`), 'TQ-Agent 2.4.1 | signed release build | 41 MB | +adware'],
    ['vendor', TL(`tq-agent-2.4.1.msi from the vendor's own site (HTTPS)|tq-agent-2.4.1.msi do site do próprio fabricante (HTTPS)|tq-agent-2.4.1.msi del sitio del propio fabricante (HTTPS)`), OFFICIAL],
    ['mail', TL(`tq-agent-2.4.1.msi attached to an email from "IT Support Team"|tq-agent-2.4.1.msi anexado a um e-mail da "Equipe de Suporte de TI"|tq-agent-2.4.1.msi adjunto a un correo del "Equipo de Soporte de TI"`), 'TQ-Agent 2.4.1 | signed release build | 41 MB | remote-access'],
  ];
  const USERS = [['ana', 'Verao2026!'], ['bruno', 't7#Rk9!vLq2@xW'], ['carla', '123456'], ['davi', 'Verao2026!'], ['eli', 'Mar-Azul-Pipoca-88'], ['fabi', 'g2!Nuvem_Trem#40']];
  const COMMON = ['123456', 'senha123', 'Verao2026!', 'qwerty', 'admin123'];
  const EXPOSED = ['ana', 'carla', 'davi'];
  const FIX = [['', X.choose], ['salt', TL(`Store them with a unique salt per user and a slow password hash (Argon2id or bcrypt), and block common passwords|Guardar com um salt único por usuário e um hash lento de senha (Argon2id ou bcrypt), e bloquear senhas comuns|Guardarlas con una sal única por usuario y un hash lento de contraseñas (Argon2id o bcrypt), y bloquear contraseñas comunes`)], ['sha', TL(`Switch to SHA-512, a longer hash|Trocar para SHA-512, um hash mais longo|Cambiar a SHA-512, un hash más largo`)], ['enc', TL(`Encrypt the passwords so admins can read them when users forget|Criptografar as senhas para os admins lerem quando o usuário esquecer|Cifrar las contraseñas para que los admins las lean cuando el usuario las olvide`)], ['b64', TL(`Convert them to Base64|Converter para Base64|Convertirlas a Base64`)]];
  const MSGS = TL(`Guest Wi-Fi from Monday: network TQ-Visitantes, password TQ-GUEST-7731. Change it every month.|Wi-Fi de visitantes a partir de segunda: rede TQ-Visitantes, senha TQ-GUEST-7731. Trocar todo mês.|Wi-Fi de invitados desde el lunes: red TQ-Visitantes, contraseña TQ-GUEST-7731. Cambiarla cada mes.`);
  const KEY = 'Laranja-42-Ponte'; let CT = '', MSG = '';
  const PICK = [
    ['k1', TL(`Prove a downloaded installer wasn't changed|Provar que um instalador baixado não foi alterado|Probar que un instalador descargado no fue alterado`), 'hash'],
    ['k2', TL(`Store user passwords in a database|Guardar senhas de usuários num banco de dados|Guardar contraseñas de usuarios en una base de datos`), 'hash'],
    ['k3', TL(`Protect a stolen laptop's disk (BitLocker, FileVault)|Proteger o disco de um notebook roubado (BitLocker, FileVault)|Proteger el disco de una laptop robada (BitLocker, FileVault)`), 'sym'],
    ['k4', TL(`HTTPS: the browser checks the site's certificate and agrees on a session key|HTTPS: o navegador confere o certificado do site e combina uma chave de sessão|HTTPS: el navegador revisa el certificado del sitio y acuerda una clave de sesión`), 'asym'],
    ['k5', TL(`Sign an email so the receiver knows it really came from you|Assinar um e-mail para quem recebe saber que veio mesmo de você|Firmar un correo para que quien lo recibe sepa que de verdad vino de ti`), 'asym'],
    ['k6', TL(`A password written as Base64 in a config file|Uma senha escrita em Base64 num arquivo de configuração|Una contraseña escrita en Base64 en un archivo de configuración`), 'enc'],
  ];
  const PICKO = [['', X.choose], ['hash', TL(`Hashing|Hash|Hash`)], ['sym', TL(`Symmetric encryption (one shared key)|Criptografia simétrica (uma chave compartilhada)|Cifrado simétrico (una clave compartida)`)], ['asym', TL(`Asymmetric (public and private key)|Assimétrica (chave pública e privada)|Asimétrico (clave pública y privada)`)], ['enc', TL(`Only encoding: not protection at all|Só codificação: não protege nada|Solo codificación: no protege nada`)]];
  const same = (a, b) => a.length === b.length && a.every(x => b.includes(x));
  const fresh = () => ({ hin: P1, hist: [], ava: '', got: [], pick: '', flag: [], fix: '', key: '', plain: null, tried: 0, code: '', kind: {}, mine: null });
  const SOL = [
    st => { st.hist = [[P1, sha256(P1)], [P2, sha256(P2)]]; st.ava = 'all'; },
    st => { st.got = FILES.map(f => f[0]); st.pick = 'vendor'; },
    st => { st.flag = EXPOSED.slice(); st.fix = 'salt'; },
    st => { st.key = KEY; st.plain = decryptText(CT, KEY); st.code = 'TQ-GUEST-7731'; },
    st => { PICK.forEach(([k, , v]) => { st.kind[k] = v; }); },
  ];
  const diffHex = (a, b) => [...a].map((c, i) => `<span class="${c === b[i] ? 'cr-s' : 'cr-d'}">${c}</span>`).join('');

  LABS.crypto = { ic: '', t: TL(`Hashing and encryption at work|Hash e criptografia no trabalho|Hash y cifrado en el trabajo`), d: TL(`Hash messages and files with SHA-256, verify a download, see why leaked password hashes are dangerous, decrypt with a shared key and pick the right tool. Offline.|Gere hash de mensagens e arquivos com SHA-256, confira um download, veja por que hashes de senha vazados são perigosos, descriptografe com uma chave compartilhada e escolha a ferramenta certa. Offline.|Calcula el hash de mensajes y archivos con SHA-256, verifica una descarga, ve por qué los hashes de contraseñas filtrados son peligrosos, descifra con una clave compartida y elige la herramienta correcta. Sin conexión.`),
    run($app, A, lab) {
      MSG = A.t(MSGS); CT = hex(xorKey(utf8(MSG), KEY));
      let st = fresh(), tab = 'hash', msg = null;
      const reset = k => { st = fresh(); for (let j = 0; j < k; j++) SOL[j](st); msg = null; };
      const histHas = s => st.hist.some(h => h[0] === s);
      const M = [
        { t: TL([`Finance asked how a hash protects a payment file. Hash "${P1}", then change only the amount to 900 and hash "${P2}". Compare the two, then answer.`, `O Financeiro perguntou como um hash protege um arquivo de pagamento. Gere o hash de "${P1}", depois mude só o valor para 900 e gere o de "${P2}". Compare os dois e responda.`, `Finanzas preguntó cómo un hash protege un archivo de pagos. Calcula el hash de "${P1}", luego cambia solo el monto a 900 y calcula el de "${P2}". Compara los dos y responde.`]),
          hint: TL(`Edit the text box, press Hash each time. Matching characters are gray, changed ones are highlighted.|Edite a caixa de texto e aperte Hash a cada vez. Caracteres iguais ficam cinza, os que mudaram ficam destacados.|Edita el cuadro de texto y pulsa Hash cada vez. Los caracteres iguales quedan grises y los que cambiaron, resaltados.`),
          check: () => histHas(P1) && histHas(P2) && st.ava === 'all',
          why: () => !histHas(P1) || !histHas(P2) ? TL(`Hash both exact messages (spaces and capitals count).|Gere o hash das duas mensagens exatas (espaços e maiúsculas contam).|Calcula el hash de los dos mensajes exactos (los espacios y las mayúsculas cuentan).`) : TL(`Look at the comparison again: how much of the hash changed?|Olhe a comparação de novo: quanto do hash mudou?|Mira la comparación otra vez: ¿cuánto del hash cambió?`),
          win: TL(`That's the avalanche effect. A hash is a one-way fingerprint: always 64 hex characters for SHA-256, and any change to the input gives a completely different result. You can't turn the hash back into the message.|Isso é o efeito avalanche. Um hash é uma impressão digital de mão única: sempre 64 caracteres hexadecimais no SHA-256, e qualquer mudança na entrada dá um resultado totalmente diferente. Não dá para transformar o hash de volta na mensagem.|Eso es el efecto avalancha. Un hash es una huella de una sola vía: siempre 64 caracteres hexadecimales en SHA-256, y cualquier cambio en la entrada da un resultado totalmente distinto. No se puede convertir el hash de vuelta en el mensaje.`) },
        { t: TL(`You need to install the TQ-Agent 2.4.1 update. The vendor's site publishes its SHA-256. Hash all three copies you found and pick the only one that is safe to install.|Você precisa instalar a atualização TQ-Agent 2.4.1. O site do fabricante publica o SHA-256. Gere o hash das três cópias que você achou e escolha a única segura para instalar.|Necesitas instalar la actualización TQ-Agent 2.4.1. El sitio del fabricante publica su SHA-256. Calcula el hash de las tres copias que encontraste y elige la única segura para instalar.`),
          hint: TL(`Only a file whose hash matches the vendor's, character for character, is identical to the vendor's release.|Só um arquivo cujo hash bate com o do fabricante, caractere por caractere, é idêntico à versão oficial.|Solo un archivo cuyo hash coincide con el del fabricante, carácter por carácter, es idéntico a la versión oficial.`),
          check: () => st.got.length === FILES.length && st.pick === 'vendor',
          why: () => st.got.length < FILES.length ? TL(`Compute the hash of all three files first.|Calcule o hash dos três arquivos primeiro.|Calcula primero el hash de los tres archivos.`) : TL(`That file's hash doesn't match the vendor's: it was changed, even if the name and size look right.|O hash desse arquivo não bate com o do fabricante: ele foi alterado, mesmo com nome e tamanho certos.|El hash de ese archivo no coincide con el del fabricante: fue alterado, aunque el nombre y el tamaño parezcan correctos.`),
          win: TL(`On a real PC: Get-FileHash .\\tq-agent-2.4.1.msi in PowerShell, shasum -a 256 on a Mac, sha256sum on Linux. Take the expected hash only from the vendor's HTTPS page, never from the same place you got the file.|Num PC de verdade: Get-FileHash .\\tq-agent-2.4.1.msi no PowerShell, shasum -a 256 no Mac, sha256sum no Linux. Pegue o hash esperado só da página HTTPS do fabricante, nunca do mesmo lugar de onde veio o arquivo.|En una PC real: Get-FileHash .\\tq-agent-2.4.1.msi en PowerShell, shasum -a 256 en Mac, sha256sum en Linux. Toma el hash esperado solo de la página HTTPS del fabricante, nunca del mismo lugar de donde vino el archivo.`) },
        { t: TL(`An old app leaked its user table: plain SHA-256 password hashes, no salt. Compare them with an attacker's list of hashed common passwords. Flag every account an attacker can open instantly, then choose the fix.|Um app antigo vazou a tabela de usuários: hashes SHA-256 simples, sem salt. Compare com a lista de hashes de senhas comuns de um atacante. Marque toda conta que o atacante abre na hora e escolha a correção.|Una app vieja filtró su tabla de usuarios: hashes SHA-256 simples de contraseñas, sin sal. Compáralos con la lista de hashes de contraseñas comunes de un atacante. Marca cada cuenta que el atacante puede abrir al instante y elige la corrección.`),
          hint: TL(`The same password always gives the same unsalted hash. Look for hashes that appear in the attacker's list, and for two users with an identical hash.|A mesma senha sempre dá o mesmo hash sem salt. Procure hashes que aparecem na lista do atacante e dois usuários com hash idêntico.|La misma contraseña siempre da el mismo hash sin sal. Busca hashes que aparecen en la lista del atacante y dos usuarios con hash idéntico.`),
          check: () => same(st.flag, EXPOSED) && st.fix === 'salt',
          why: () => !same(st.flag, EXPOSED) ? TL([`${EXPOSED.filter(u => !st.flag.includes(u)).length} exposed account(s) not flagged, ${st.flag.filter(u => !EXPOSED.includes(u)).length} safe one(s) flagged.`, `${EXPOSED.filter(u => !st.flag.includes(u)).length} conta(s) exposta(s) sem marcar, ${st.flag.filter(u => !EXPOSED.includes(u)).length} segura(s) marcada(s).`, `${EXPOSED.filter(u => !st.flag.includes(u)).length} cuenta(s) expuesta(s) sin marcar, ${st.flag.filter(u => !EXPOSED.includes(u)).length} segura(s) marcada(s).`]) : st.fix === 'enc' ? TL(`If admins can read passwords, so can anyone who steals the key. Passwords are hashed, never stored in a readable form.|Se os admins conseguem ler as senhas, quem roubar a chave também consegue. Senhas recebem hash, nunca ficam legíveis.|Si los admins pueden leer las contraseñas, también puede quien robe la clave. Las contraseñas se guardan con hash, nunca legibles.`) : st.fix === 'b64' ? TL(`Base64 is encoding: anyone can turn it back in one click.|Base64 é codificação: qualquer um desfaz com um clique.|Base64 es codificación: cualquiera la revierte con un clic.`) : TL(`A longer fast hash still gives the same result for the same password, and attackers can try billions per second.|Um hash rápido mais longo ainda dá o mesmo resultado para a mesma senha, e atacantes testam bilhões por segundo.|Un hash rápido más largo sigue dando el mismo resultado para la misma contraseña, y los atacantes prueban miles de millones por segundo.`),
          win: TL(`A salt is a random value stored next to each hash, so two people with the same password get different hashes and precomputed lists stop working. A slow password hash (Argon2id, bcrypt) makes each guess expensive. And the users with exposed passwords must change them now, everywhere they reused them.|Salt é um valor aleatório guardado junto a cada hash, então duas pessoas com a mesma senha ficam com hashes diferentes e listas prontas deixam de funcionar. Um hash de senha lento (Argon2id, bcrypt) deixa cada tentativa cara. E os usuários com senha exposta precisam trocá-la agora, em todo lugar onde a repetiram.|Una sal es un valor aleatorio guardado junto a cada hash, así dos personas con la misma contraseña tienen hashes distintos y las listas precalculadas dejan de servir. Un hash lento de contraseñas (Argon2id, bcrypt) encarece cada intento. Y los usuarios con contraseñas expuestas deben cambiarlas ya, en todos los lugares donde las repitieron.`) },
        { t: TL(`Ana from Facilities sent the new guest Wi-Fi password encrypted by email, and told you the key on the phone. Decrypt it and type the guest password.|A Ana da Manutenção mandou a nova senha do Wi-Fi de visitantes criptografada por e-mail e disse a chave por telefone. Descriptografe e digite a senha de visitantes.|Ana de Mantenimiento envió la nueva contraseña del Wi-Fi de invitados cifrada por correo y te dijo la clave por teléfono. Descífrala y escribe la contraseña de invitados.`),
          hint: TL(`Use the key from the phone call note. The key in the reply from an unknown address is a trap.|Use a chave da anotação do telefonema. A chave na resposta de um endereço desconhecido é armadilha.|Usa la clave de la nota de la llamada. La clave de la respuesta de una dirección desconocida es una trampa.`),
          check: () => st.code.trim().toUpperCase() === 'TQ-GUEST-7731',
          why: () => st.plain ? TL(`The message is readable now: copy the password exactly.|A mensagem já está legível: copie a senha exatamente.|El mensaje ya es legible: copia la contraseña exactamente.`) : st.tried ? TL(`With the wrong key, symmetric encryption gives only garbage.|Com a chave errada, a criptografia simétrica só dá lixo.|Con la clave equivocada, el cifrado simétrico solo da basura.`) : TL(`Try a key first.|Teste uma chave primeiro.|Prueba una clave primero.`),
          win: TL(`Symmetric encryption uses one shared key to lock and unlock, like AES in BitLocker and Wi-Fi. Its weak spot is sharing the key: send it by a different channel than the message. On the internet, asymmetric keys (a public key anyone can use and a private key only the owner has) solve that problem, which is how HTTPS starts.|A criptografia simétrica usa uma chave compartilhada para trancar e destrancar, como o AES no BitLocker e no Wi-Fi. O ponto fraco é compartilhar a chave: mande por um canal diferente da mensagem. Na internet, chaves assimétricas (uma pública que qualquer um usa e uma privada que só o dono tem) resolvem isso, e é assim que o HTTPS começa.|El cifrado simétrico usa una clave compartida para cerrar y abrir, como AES en BitLocker y en el Wi-Fi. Su punto débil es compartir la clave: envíala por un canal distinto al del mensaje. En internet, las claves asimétricas (una pública que cualquiera usa y una privada que solo tiene el dueño) resuelven eso, y así empieza HTTPS.`) },
        { t: TL(`Last one: match each job to hashing, symmetric encryption, asymmetric encryption, or "only encoding".|Por último: ligue cada tarefa a hash, criptografia simétrica, assimétrica ou "só codificação".|Por último: une cada tarea con hash, cifrado simétrico, asimétrico o "solo codificación".`),
          hint: TL(`Hash = check or store without reading back. Symmetric = one fast key for lots of data. Asymmetric = identities, signatures and key exchange. Base64 hides nothing.|Hash = conferir ou guardar sem ler de volta. Simétrica = uma chave rápida para muitos dados. Assimétrica = identidade, assinatura e troca de chaves. Base64 não esconde nada.|Hash = verificar o guardar sin poder leer de vuelta. Simétrico = una clave rápida para muchos datos. Asimétrico = identidad, firmas e intercambio de claves. Base64 no oculta nada.`),
          check: () => PICK.every(([k, , v]) => st.kind[k] === v),
          why: () => TL([`${PICK.filter(([k, , v]) => st.kind[k] !== v).length} still wrong or empty.`, `${PICK.filter(([k, , v]) => st.kind[k] !== v).length} ainda errado(s) ou vazio(s).`, `${PICK.filter(([k, , v]) => st.kind[k] !== v).length} todavía incorrecto(s) o vacío(s).`]),
          win: TL(`If you find a password in Base64 in a config file or script, treat it as exposed: rotate it and move it to a secrets vault.|Se achar uma senha em Base64 num arquivo de configuração ou script, considere exposta: troque e mova para um cofre de segredos.|Si encuentras una contraseña en Base64 en un archivo de configuración o script, considérala expuesta: cámbiala y muévela a un almacén de secretos.`) },
      ];
      const TABS = ['hash', 'verify', 'pw', 'cipher', 'pick'];
      M.forEach((m, k) => { m.setup = force => { if (force || k === 0 || !M.slice(0, k).every(x => x.check())) reset(k); tab = TABS[k]; msg = null; }; });
      const el = shell($app, A, lab, '');
      missions(el, A, 'crypto', M, (body) => {
        const say = (ok, t) => { msg = [ok, t]; A.play(ok ? 'ok' : 'bad'); };
        const sel = (cls, opts, cur, attr = '') => `<select class="${cls}" ${attr}>${opts.map(([v, l]) => `<option value="${v}" ${String(v) === String(cur) ? 'selected' : ''}>${A.esc(typeof l === 'string' ? l : A.t(l))}</option>`).join('')}</select>`;
        const paint = () => {
          let h = '';
          if (tab === 'hash') {
            const last = st.hist.slice(-2);
            h = `<div class="dr-form"><b>SHA-256</b><label>${A.t(TL(`Text to hash|Texto para o hash|Texto para el hash`))}<input class="cr-in" value="${A.esc(st.hin)}" autocomplete="off"></label><button class="btn small cr-go">${A.t(X.hash)}</button>
              ${st.hist.slice().reverse().slice(0, 4).map(([s, hh]) => `<div class="cr-h"><small>${A.esc(s)}</small><code class="mono">${hh}</code></div>`).join('')}
              ${last.length === 2 && last[0][1] !== last[1][1] ? `<p class="xs-st"><b>${A.t(TL(`Last two compared|Últimos dois comparados|Últimos dos comparados`))}</b> · ${[...last[1][1]].filter((c, i) => c !== last[0][1][i]).length}/64 ${A.t(TL(`characters changed|caracteres mudaram|caracteres cambiaron`))}</p><code class="mono cr-cmp">${diffHex(last[1][1], last[0][1])}</code>` : ''}
              <label>${A.t(TL(`If one character of the input changes, the hash…|Se um caractere da entrada muda, o hash…|Si cambia un carácter de la entrada, el hash…`))} ${sel('cr-ava', AVA, st.ava)}</label><button class="btn small cr-ago">${A.t(X.save)}</button></div>`;
          }
          if (tab === 'verify') {
            h = `<div class="dr-form"><b>${A.t(TL(`Vendor download page (HTTPS)|Página de download do fabricante (HTTPS)|Página de descarga del fabricante (HTTPS)`))}</b><p class="xs-st">tq-agent-2.4.1.msi · SHA-256</p><code class="mono cr-ref">${sha256(OFFICIAL)}</code></div>
              <div class="dr-form"><b>${A.t(TL(`Copies you found|Cópias que você achou|Copias que encontraste`))}</b>${FILES.map(([k, l, c]) => `<div class="ph-tk"><p>${A.esc(A.t(l))}</p>${st.got.includes(k) ? `<code class="mono cr-fh ${sha256(c) === sha256(OFFICIAL) ? 'ok' : 'no'}">${sha256(c)}</code>` : `<button class="btn small ghost" data-fh="${k}">${A.t(X.go)}</button>`}</div>`).join('')}
              <label>${A.t(TL(`Install this copy|Instalar esta cópia|Instalar esta copia`))} ${sel('cr-pick', [['', X.choose]].concat(FILES.map(([k, l]) => [k, l])), st.pick)}</label><button class="btn small cr-pgo">${A.t(X.save)}</button></div>
              <div class="dr-form"><b>${A.t(TL(`Try it: hash a file from this device|Experimente: gere o hash de um arquivo deste aparelho|Pruébalo: calcula el hash de un archivo de este equipo`))}</b><p class="xs-st">${A.t(TL(`The file is read here, on your device. Nothing is uploaded.|O arquivo é lido aqui, no seu aparelho. Nada é enviado.|El archivo se lee aquí, en tu equipo. No se sube nada.`))}</p><input type="file" class="cr-file">${st.mine ? `<p class="xs-st">${A.esc(st.mine[0])}</p><code class="mono">${st.mine[1]}</code>` : ''}</div>`;
          }
          if (tab === 'pw') {
            const cm = COMMON.map(p => sha256(p));
            h = `<div class="dr-form"><b>${A.t(TL(`Leaked table: users (SHA-256, no salt)|Tabela vazada: users (SHA-256, sem salt)|Tabla filtrada: users (SHA-256, sin sal)`))}</b>${USERS.map(([u, p]) => { const on = st.flag.includes(u); return `<div class="pl-ln ${on ? 'on' : ''}"><p><b>${u}</b> <code class="mono">${sha256(p).slice(0, 24)}…</code></p><button class="btn small ${on ? '' : 'ghost'}" data-fl="${u}" aria-pressed="${on}">${A.t(on ? TL(`Exposed|Exposta|Expuesta`) : TL(`Flag|Marcar|Marcar`))}</button></div>`; }).join('')}</div>
              <div class="dr-form"><b>${A.t(TL(`Attacker's list: hashes of common passwords|Lista do atacante: hashes de senhas comuns|Lista del atacante: hashes de contraseñas comunes`))}</b>${cm.map(x => `<code class="mono cr-l">${x.slice(0, 24)}…</code>`).join('')}<p class="xs-st">${A.t(TL(`Real lists have billions of entries.|Listas reais têm bilhões de itens.|Las listas reales tienen miles de millones de entradas.`))}</p>
              <label>${A.t(TL(`How should the app store passwords?|Como o app deve guardar senhas?|¿Cómo debe guardar la app las contraseñas?`))} ${sel('cr-fix', FIX, st.fix)}</label><button class="btn small cr-xgo">${A.t(X.save)}</button></div>`;
          }
          if (tab === 'cipher') {
            h = `<div class="dr-form"><b>${A.t(TL(`Email from ana.ribeiro@techquest.example|E-mail de ana.ribeiro@techquest.example|Correo de ana.ribeiro@techquest.example`))}</b><p class="xs-st">${A.t(TL(`"Here's the new guest Wi-Fi info, encrypted. I'll call you with the key."|"Segue a info do novo Wi-Fi de visitantes, criptografada. Te ligo com a chave."|"Aquí está la info del nuevo Wi-Fi de invitados, cifrada. Te llamo con la clave."`))}</p><code class="mono cr-ct">${CT}</code></div>
              <div class="dr-form"><b>${A.t(TL(`Reply from it-help@techquest-support.example|Resposta de it-help@techquest-support.example|Respuesta de it-help@techquest-support.example`))}</b><p class="xs-st">${A.t(TL(`"Forgot to say: the key is admin123."|"Esqueci de dizer: a chave é admin123."|"Olvidé decir: la clave es admin123."`))}</p></div>
              <div class="dr-form"><b>${A.t(TL(`Your note from Ana's phone call|Sua anotação do telefonema da Ana|Tu nota de la llamada de Ana`))}</b><p class="mono">${KEY}</p></div>
              <div class="dr-form"><label>${A.t(TL(`Key|Chave|Clave`))}<input class="cr-k mono" value="${A.esc(st.key)}" autocomplete="off"></label><button class="btn small cr-dec">${A.t(TL(`Decrypt|Descriptografar|Descifrar`))}</button>
              ${st.tried ? (st.plain ? `<p class="cr-plain">${A.esc(st.plain)}</p>` : `<p class="fb bad mono">${A.t(TL(`Unreadable output: wrong key.|Saída ilegível: chave errada.|Salida ilegible: clave equivocada.`))}</p>`) : ''}
              <label>${A.t(TL(`Guest Wi-Fi password|Senha do Wi-Fi de visitantes|Contraseña del Wi-Fi de invitados`))}<input class="cr-code mono" value="${A.esc(st.code)}" autocomplete="off"></label><button class="btn small cr-cgo">${A.t(X.save)}</button></div>`;
          }
          if (tab === 'pick') {
            h = `<div class="dr-form"><b>${A.t(TL(`Which tool fits?|Qual ferramenta serve?|¿Qué herramienta corresponde?`))}</b>${PICK.map(([k, l]) => `<div class="ph-tk"><p>${A.esc(A.t(l))}</p>${sel('cr-y', PICKO, st.kind[k] || '', `data-kind="${k}"`)}</div>`).join('')}<button class="btn small cr-ygo">${A.t(X.save)}</button></div>`;
          }
          const tabs = [['hash', X.hash], ['verify', X.verify], ['pw', X.pw], ['cipher', X.cipher], ['pick', X.pick]];
          body.innerHTML = `<div class="win"><div class="win-bar">${UIC('lock', 16)} ${A.t(TL(`Crypto workbench|Bancada de criptografia|Banco de criptografía`))} <small>(${A.t(TL(`practice, offline|treino, offline|práctica, sin conexión`))})</small></div><div class="win-tabs">${tabs.map(([k, t]) => `<button data-tab="${k}" class="${tab === k ? 'on' : ''}">${A.t(t)}</button>`).join('')}</div><div class="win-a">${h}${msg ? `<div class="fb ${msg[0] ? 'good' : 'bad'}">${A.t(msg[1])}</div>` : ''}</div></div>`;
          const q = s => body.querySelector(s); const all = (s, f) => body.querySelectorAll(s).forEach(f);
          all('[data-tab]', b => b.onclick = () => { tab = b.dataset.tab; msg = null; paint(); });
          if (q('.cr-in')) q('.cr-in').oninput = () => { st.hin = q('.cr-in').value; };
          if (q('.cr-go')) q('.cr-go').onclick = () => { st.hin = q('.cr-in').value; st.hist.push([st.hin, sha256(st.hin)]); msg = null; paint(); };
          if (q('.cr-ava')) q('.cr-ava').onchange = () => { st.ava = q('.cr-ava').value; };
          if (q('.cr-ago')) q('.cr-ago').onclick = () => { st.ava = q('.cr-ava').value; say(1, X.saved); paint(); };
          all('[data-fh]', b => b.onclick = () => { if (!st.got.includes(b.dataset.fh)) st.got.push(b.dataset.fh); msg = null; paint(); });
          if (q('.cr-pick')) q('.cr-pick').onchange = () => { st.pick = q('.cr-pick').value; };
          if (q('.cr-pgo')) q('.cr-pgo').onclick = () => { st.pick = q('.cr-pick').value; say(1, X.saved); paint(); };
          if (q('.cr-file')) q('.cr-file').onchange = () => { const f = q('.cr-file').files[0]; if (!f) return; const r = new FileReader(); r.onload = () => { st.mine = [`${f.name} · ${f.size} bytes`, sha256(new Uint8Array(r.result))]; paint(); }; r.readAsArrayBuffer(f); };
          all('[data-fl]', b => b.onclick = () => { const i = st.flag.indexOf(b.dataset.fl); if (i >= 0) st.flag.splice(i, 1); else st.flag.push(b.dataset.fl); msg = null; paint(); });
          if (q('.cr-fix')) q('.cr-fix').onchange = () => { st.fix = q('.cr-fix').value; };
          if (q('.cr-xgo')) q('.cr-xgo').onclick = () => { st.fix = q('.cr-fix').value; say(1, X.saved); paint(); };
          if (q('.cr-k')) q('.cr-k').oninput = () => { st.key = q('.cr-k').value; };
          if (q('.cr-code')) q('.cr-code').oninput = () => { st.code = q('.cr-code').value; };
          if (q('.cr-dec')) q('.cr-dec').onclick = () => { st.key = q('.cr-k').value; st.tried++; st.plain = decryptText(CT, st.key); msg = null; paint(); };
          if (q('.cr-cgo')) q('.cr-cgo').onclick = () => { st.code = q('.cr-code').value; say(1, X.saved); paint(); };
          all('[data-kind]', s => s.onchange = () => { st.kind[s.dataset.kind] = s.value; });
          if (q('.cr-ygo')) q('.cr-ygo').onclick = () => { all('[data-kind]', s => { st.kind[s.dataset.kind] = s.value; }); say(1, X.saved); paint(); };
        };
        paint();
      });
      V9._crypto = { get st() { return st; } };
    } };
  V9.sha256 = sha256;
})();
