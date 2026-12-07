# Resumo de portas, protocolos e padrões {#appB}

Uma referência única para os números e padrões que mais aparecem nas provas e no trabalho. Os números de capítulo mostram onde cada tema é explicado.

## Portas e protocolos (capítulo 12)

| Porta | Protocolo | Transporte | Finalidade | Alternativa segura |
|---|---|---|---|---|
| 20, 21 | FTP | TCP | Transferência de arquivos (20 dados, 21 controle) | SFTP (22) ou FTPS (989/990) |
| 22 | SSH | TCP | Shell remoto seguro; também SFTP e SCP | — |
| 23 | Telnet | TCP | Terminal remoto sem criptografia (legado) | SSH (22) |
| 25 | SMTP | TCP | E-mail entre servidores | SMTP com STARTTLS; 587 para envio do cliente, 465 com TLS implícito |
| 53 | DNS | UDP e TCP | Resolução de nomes | DNS sobre HTTPS/TLS (443/853) |
| 67, 68 | DHCP | UDP | Configuração IP automática (67 servidor, 68 cliente) | — |
| 80 | HTTP | TCP | Web | HTTPS (443) |
| 110 | POP3 | TCP | Baixar e-mails | POP3S (995) |
| 123 | NTP | UDP | Sincronização de hora | — |
| 137–139 | NetBIOS/NetBT | TCP e UDP | Nomes e sessões legados do Windows | SMB pela 445; desative quando possível |
| 143 | IMAP | TCP | Acessar o e-mail no servidor | IMAPS (993) |
| 161, 162 | SNMP | UDP | Monitoramento de equipamentos (162 traps) | SNMPv3 |
| 389 | LDAP | TCP e UDP | Consultas a diretório | LDAPS (636) |
| 443 | HTTPS | TCP (e UDP no HTTP/3) | Web segura | — |
| 445 | SMB/CIFS | TCP | Compartilhamento de arquivos e impressoras do Windows | SMB 3 com criptografia |
| 514 | Syslog | UDP | Coleta de logs | Syslog sobre TLS (6514) |
| 3389 | RDP | TCP e UDP | Área de Trabalho Remota | Use por VPN ou gateway, com NLA e MFA |
| 5060, 5061 | SIP | TCP e UDP | Sinalização de chamadas VoIP (5061 com TLS) | — |
| 3306 | MySQL | TCP | Banco de dados | — |
| 1433 | Microsoft SQL Server | TCP | Banco de dados | — |
| 5985, 5986 | WinRM | TCP | Comunicação remota do PowerShell (5986 HTTPS) | — |
| 8080 | HTTP alternativo | TCP | Proxies e aplicações web | — |

**Dicas para memorizar**: o SSH é 22 e o SFTP vai junto; o Telnet 23 é o vizinho inseguro. E-mail: a 25 envia, a 110 (POP) e a 143 (IMAP) recebem; com TLS viram 587/465, 995 e 993. O DNS 53 é o único comum que usa UDP e TCP no dia a dia. O RDP 3389 é a porta de quatro dígitos que quase toda questão usa.

## Faixas IPv4 privadas e especiais (capítulo 12)

| Faixa | Uso |
|---|---|
| 10.0.0.0/8 | Privada |
| 172.16.0.0/12 (172.16.0.0–172.31.255.255) | Privada |
| 192.168.0.0/16 | Privada |
| 169.254.0.0/16 | APIPA / link-local (sem resposta do DHCP) |
| 127.0.0.0/8 | Loopback (127.0.0.1) |

Máscaras comuns: /8 = 255.0.0.0; /16 = 255.255.0.0; /24 = 255.255.255.0 (254 hosts); /25 = 255.255.255.128 (126 hosts); /26 = 255.255.255.192 (62 hosts); /27 = 255.255.255.224 (30 hosts); /30 = 255.255.255.252 (2 hosts). Hosts utilizáveis = 2^(bits de host) − 2.

IPv6: `::1` loopback; `fe80::/10` link-local; unicast global costuma começar com 2 ou 3; `::` substitui uma sequência de grupos de zeros.

## Padrões de Wi-Fi (capítulo 12)

| Padrão | Nome | Faixas | Observações |
|---|---|---|---|
| 802.11n | Wi-Fi 4 | 2,4 e 5 GHz | MIMO |
| 802.11ac | Wi-Fi 5 | 5 GHz | MU-MIMO, canais mais largos |
| 802.11ax | Wi-Fi 6 / 6E | 2,4, 5 (e 6 GHz no 6E) | OFDMA, melhor em ambientes cheios |
| 802.11be | Wi-Fi 7 | 2,4, 5 e 6 GHz | Operação multilink, canais de 320 MHz |

Canais de 2,4 GHz sem sobreposição: **1, 6, 11**. Segurança: **WPA3** (SAE) recomendado; WPA2-AES aceitável; WEP e WPA (TKIP) quebrados. O modo Enterprise usa **802.1X e RADIUS**. Desative o **WPS**.

## Cabos e conectores (capítulos 5 e 12)

| Cabo | Velocidade e distância |
|---|---|
| Cat 5e | 1 Gbps, 100 m |
| Cat 6 | 1 Gbps a 100 m; 10 Gbps até 55 m |
| Cat 6a | 10 Gbps, 100 m |
| Cat 8 | 25/40 Gbps, 30 m |
| Fibra multimodo | Centenas de metros |
| Fibra monomodo | Quilômetros |
| Coaxial RG-6 | Internet a cabo e TV (conector F) |

Ordem dos fios T568B: branco-laranja, laranja, branco-verde, azul, branco-azul, verde, branco-marrom, marrom. (O T568A troca os pares laranja e verde.) Conectores: RJ45 (Ethernet), RJ11 (telefone/DSL), tipo F (coaxial), LC, SC, ST (fibra). Cabo plenum para espaços de circulação de ar.

## Power over Ethernet (capítulo 12)

| Padrão | Nome | Potência na porta do switch |
|---|---|---|
| 802.3af | PoE | cerca de 15,4 W |
| 802.3at | PoE+ | cerca de 30 W |
| 802.3bt | PoE++ | cerca de 60–100 W |

## Conexões de vídeo e periféricos (capítulo 5)

| Interface | Observações |
|---|---|
| HDMI | Vídeo e áudio; telas de consumo e TVs |
| DisplayPort | Vídeo e áudio; monitores de computador; encadeamento (MST) |
| USB-C | Dados, energia (USB Power Delivery até 240 W) e vídeo (DisplayPort Alt Mode); Thunderbolt e USB4 usam o mesmo conector |
| DVI, VGA | Vídeo legado (o VGA é analógico) |
| USB 2.0 / 3.x / USB4 | 480 Mbps / 5–20 Gbps / 40–80 Gbps |
| Thunderbolt 3/4/5 | 40 Gbps (TB3/TB4), até 80–120 Gbps (TB5) |

## Níveis de RAID (capítulo 3)

| Nível | Mínimo de discos | Resiste a | Observações |
|---|---|---|---|
| RAID 0 | 2 | Nenhuma falha | Distribuição: velocidade, sem redundância |
| RAID 1 | 2 | Um disco | Espelhamento |
| RAID 5 | 3 | Um disco | Distribuição com paridade |
| RAID 6 | 4 | Dois discos | Paridade dupla |
| RAID 10 | 4 | Um por par espelhado | Espelhos distribuídos |

## Linhas da fonte (capítulo 14)

+12 V (amarelo), +5 V (vermelho), +3,3 V (laranja), +5 V standby (roxo), PS_ON (verde), terra (preto); tolerância de cerca de ±5%.

## Memória e armazenamento (capítulos 2 e 3)

DDR4 e DDR5 não são intercambiáveis (chanfro diferente). SO-DIMM nos notebooks. Dual channel: módulos iguais nos slots indicados no manual. Interfaces de SSD: SATA (cerca de 600 MB/s), NVMe sobre PCIe (vários GB/s); M.2 é um formato que pode levar qualquer um dos dois.
