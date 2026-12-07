# Chuleta de puertos, protocolos y estándares {#appB}

Una referencia única para los números y estándares que más aparecen en los exámenes y en el trabajo. Los números de capítulo indican dónde se explica cada tema.

## Puertos y protocolos (capítulo 12)

| Puerto | Protocolo | Transporte | Finalidad | Alternativa segura |
|---|---|---|---|---|
| 20, 21 | FTP | TCP | Transferencia de archivos (20 datos, 21 control) | SFTP (22) o FTPS (989/990) |
| 22 | SSH | TCP | Shell remoto seguro; también SFTP y SCP | — |
| 23 | Telnet | TCP | Terminal remoto sin cifrar (heredado) | SSH (22) |
| 25 | SMTP | TCP | Correo entre servidores | SMTP con STARTTLS; 587 para el envío desde el cliente, 465 con TLS implícito |
| 53 | DNS | UDP y TCP | Resolución de nombres | DNS sobre HTTPS/TLS (443/853) |
| 67, 68 | DHCP | UDP | Configuración IP automática (67 servidor, 68 cliente) | — |
| 80 | HTTP | TCP | Web | HTTPS (443) |
| 110 | POP3 | TCP | Descargar el correo | POP3S (995) |
| 123 | NTP | UDP | Sincronización de la hora | — |
| 137–139 | NetBIOS/NetBT | TCP y UDP | Nombres y sesiones heredados de Windows | SMB por el 445; desactívalo cuando sea posible |
| 143 | IMAP | TCP | Acceder al correo en el servidor | IMAPS (993) |
| 161, 162 | SNMP | UDP | Supervisión de equipos (162 traps) | SNMPv3 |
| 389 | LDAP | TCP y UDP | Consultas de directorio | LDAPS (636) |
| 443 | HTTPS | TCP (y UDP en HTTP/3) | Web segura | — |
| 445 | SMB/CIFS | TCP | Archivos e impresoras compartidos de Windows | SMB 3 con cifrado |
| 514 | Syslog | UDP | Recogida de registros | Syslog sobre TLS (6514) |
| 3389 | RDP | TCP y UDP | Escritorio remoto | Úsalo por VPN o pasarela, con NLA y MFA |
| 5060, 5061 | SIP | TCP y UDP | Señalización de llamadas VoIP (5061 con TLS) | — |
| 3306 | MySQL | TCP | Base de datos | — |
| 1433 | Microsoft SQL Server | TCP | Base de datos | — |
| 5985, 5986 | WinRM | TCP | Comunicación remota de PowerShell (5986 HTTPS) | — |
| 8080 | HTTP alternativo | TCP | Proxies y aplicaciones web | — |

**Trucos para recordar**: SSH es el 22 y SFTP va con él; Telnet 23 es el vecino inseguro. Correo: el 25 envía, el 110 (POP) y el 143 (IMAP) reciben; con TLS pasan a ser 587/465, 995 y 993. El DNS 53 es el único común que usa UDP y TCP a diario. RDP 3389 es el puerto de cuatro cifras que usa casi cualquier pregunta.

## Rangos IPv4 privados y especiales (capítulo 12)

| Rango | Uso |
|---|---|
| 10.0.0.0/8 | Privado |
| 172.16.0.0/12 (172.16.0.0–172.31.255.255) | Privado |
| 192.168.0.0/16 | Privado |
| 169.254.0.0/16 | APIPA / vínculo local (sin respuesta del DHCP) |
| 127.0.0.0/8 | Bucle invertido (127.0.0.1) |

Máscaras habituales: /8 = 255.0.0.0; /16 = 255.255.0.0; /24 = 255.255.255.0 (254 hosts); /25 = 255.255.255.128 (126 hosts); /26 = 255.255.255.192 (62 hosts); /27 = 255.255.255.224 (30 hosts); /30 = 255.255.255.252 (2 hosts). Hosts utilizables = 2^(bits de host) − 2.

IPv6: `::1` bucle invertido; `fe80::/10` vínculo local; unicast global suele empezar por 2 o 3; `::` sustituye una secuencia de grupos de ceros.

## Estándares wifi (capítulo 12)

| Estándar | Nombre | Bandas | Notas |
|---|---|---|---|
| 802.11n | Wi-Fi 4 | 2,4 y 5 GHz | MIMO |
| 802.11ac | Wi-Fi 5 | 5 GHz | MU-MIMO, canales más anchos |
| 802.11ax | Wi-Fi 6 / 6E | 2,4, 5 (y 6 GHz en 6E) | OFDMA, mejor en zonas concurridas |
| 802.11be | Wi-Fi 7 | 2,4, 5 y 6 GHz | Operación multienlace, canales de 320 MHz |

Canales de 2,4 GHz que no se solapan: **1, 6, 11**. Seguridad: **WPA3** (SAE) recomendado; WPA2-AES aceptable; WEP y WPA (TKIP) rotos. El modo Enterprise usa **802.1X y RADIUS**. Desactiva **WPS**.

## Cables y conectores (capítulos 5 y 12)

| Cable | Velocidad y distancia |
|---|---|
| Cat 5e | 1 Gbps, 100 m |
| Cat 6 | 1 Gbps a 100 m; 10 Gbps hasta 55 m |
| Cat 6a | 10 Gbps, 100 m |
| Cat 8 | 25/40 Gbps, 30 m |
| Fibra multimodo | Cientos de metros |
| Fibra monomodo | Kilómetros |
| Coaxial RG-6 | Internet por cable y TV (conector F) |

Orden de colores T568B: blanco-naranja, naranja, blanco-verde, azul, blanco-azul, verde, blanco-marrón, marrón. (T568A intercambia los pares naranja y verde.) Conectores: RJ45 (Ethernet), RJ11 (teléfono/DSL), tipo F (coaxial), LC, SC, ST (fibra). Cable plenum para los espacios de circulación de aire.

## Power over Ethernet (capítulo 12)

| Estándar | Nombre | Potencia en el puerto del switch |
|---|---|---|
| 802.3af | PoE | unos 15,4 W |
| 802.3at | PoE+ | unos 30 W |
| 802.3bt | PoE++ | unos 60–100 W |

## Conexiones de vídeo y periféricos (capítulo 5)

| Interfaz | Notas |
|---|---|
| HDMI | Vídeo y audio; pantallas de consumo y televisores |
| DisplayPort | Vídeo y audio; monitores de ordenador; encadenamiento (MST) |
| USB-C | Datos, energía (USB Power Delivery hasta 240 W) y vídeo (DisplayPort Alt Mode); Thunderbolt y USB4 usan el mismo conector |
| DVI, VGA | Vídeo heredado (VGA es analógico) |
| USB 2.0 / 3.x / USB4 | 480 Mbps / 5–20 Gbps / 40–80 Gbps |
| Thunderbolt 3/4/5 | 40 Gbps (TB3/TB4), hasta 80–120 Gbps (TB5) |

## Niveles de RAID (capítulo 3)

| Nivel | Mínimo de discos | Resiste | Notas |
|---|---|---|---|
| RAID 0 | 2 | Ningún fallo | Bandas: velocidad, sin redundancia |
| RAID 1 | 2 | Un disco | Espejo |
| RAID 5 | 3 | Un disco | Bandas con paridad |
| RAID 6 | 4 | Dos discos | Doble paridad |
| RAID 10 | 4 | Uno por pareja en espejo | Espejos en bandas |

## Líneas de la fuente (capítulo 14)

+12 V (amarillo), +5 V (rojo), +3,3 V (naranja), +5 V en reposo (morado), PS_ON (verde), tierra (negro); tolerancia de aproximadamente ±5 %.

## Memoria y almacenamiento (capítulos 2 y 3)

DDR4 y DDR5 no son intercambiables (muesca distinta). SO-DIMM en los portátiles. Doble canal: módulos iguales en las ranuras que indica el manual. Interfaces de SSD: SATA (unos 600 MB/s), NVMe sobre PCIe (varios GB/s); M.2 es un formato que puede llevar cualquiera de las dos.
