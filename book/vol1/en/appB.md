# Ports, Protocols and Standards Cheat Sheet {#appB}

A one-stop reference for the numbers and standards that appear most often on the exams and at work. Chapter numbers show where each topic is explained.

## Ports and protocols (Chapter 12)

| Port | Protocol | Transport | Purpose | Secure alternative |
|---|---|---|---|---|
| 20, 21 | FTP | TCP | File transfer (20 data, 21 control) | SFTP (22) or FTPS (989/990) |
| 22 | SSH | TCP | Secure remote shell; also SFTP and SCP | — |
| 23 | Telnet | TCP | Unencrypted remote terminal (legacy) | SSH (22) |
| 25 | SMTP | TCP | Mail between servers | SMTP with STARTTLS; 587 for client submission, 465 implicit TLS |
| 53 | DNS | UDP and TCP | Name resolution | DNS over HTTPS/TLS (443/853) |
| 67, 68 | DHCP | UDP | Automatic IP configuration (67 server, 68 client) | — |
| 80 | HTTP | TCP | Web | HTTPS (443) |
| 110 | POP3 | TCP | Download mail | POP3S (995) |
| 123 | NTP | UDP | Time synchronization | — |
| 137–139 | NetBIOS/NetBT | TCP and UDP | Legacy Windows naming and sessions | SMB over 445; disable where possible |
| 143 | IMAP | TCP | Access mail on the server | IMAPS (993) |
| 161, 162 | SNMP | UDP | Device monitoring (162 traps) | SNMPv3 |
| 389 | LDAP | TCP and UDP | Directory queries | LDAPS (636) |
| 443 | HTTPS | TCP (and UDP for HTTP/3) | Secure web | — |
| 445 | SMB/CIFS | TCP | Windows file and printer sharing | SMB 3 with encryption |
| 514 | Syslog | UDP | Log collection | Syslog over TLS (6514) |
| 3389 | RDP | TCP and UDP | Remote Desktop | Use via VPN or gateway, with NLA and MFA |
| 5060, 5061 | SIP | TCP and UDP | VoIP call signaling (5061 with TLS) | — |
| 3306 | MySQL | TCP | Database | — |
| 1433 | Microsoft SQL Server | TCP | Database | — |
| 5985, 5986 | WinRM | TCP | PowerShell remoting (5986 HTTPS) | — |
| 8080 | HTTP alternate | TCP | Proxies and web applications | — |

**Memory aids**: SSH is 22 and SFTP rides on it; Telnet 23 is the insecure neighbor. Mail: 25 sends, 110 (POP) and 143 (IMAP) receive; add TLS and they become 587/465, 995 and 993. DNS 53 is the only common one using both UDP and TCP routinely. RDP 3389 is the one four-digit port almost every question uses.

## Private and special IPv4 ranges (Chapter 12)

| Range | Use |
|---|---|
| 10.0.0.0/8 | Private |
| 172.16.0.0/12 (172.16.0.0–172.31.255.255) | Private |
| 192.168.0.0/16 | Private |
| 169.254.0.0/16 | APIPA / link-local (no DHCP response) |
| 127.0.0.0/8 | Loopback (127.0.0.1) |

Common masks: /8 = 255.0.0.0; /16 = 255.255.0.0; /24 = 255.255.255.0 (254 hosts); /25 = 255.255.255.128 (126 hosts); /26 = 255.255.255.192 (62 hosts); /27 = 255.255.255.224 (30 hosts); /30 = 255.255.255.252 (2 hosts). Usable hosts = 2^(host bits) − 2.

IPv6: `::1` loopback; `fe80::/10` link-local; global unicast usually starts with 2 or 3; `::` replaces one run of zero groups.

## Wi-Fi standards (Chapter 12)

| Standard | Name | Bands | Notes |
|---|---|---|---|
| 802.11n | Wi-Fi 4 | 2.4 and 5 GHz | MIMO |
| 802.11ac | Wi-Fi 5 | 5 GHz | MU-MIMO, wider channels |
| 802.11ax | Wi-Fi 6 / 6E | 2.4, 5 (and 6 GHz for 6E) | OFDMA, better in crowded areas |
| 802.11be | Wi-Fi 7 | 2.4, 5 and 6 GHz | Multi-link operation, 320 MHz channels |

2.4 GHz non-overlapping channels: **1, 6, 11**. Security: **WPA3** (SAE) recommended; WPA2-AES acceptable; WEP and WPA (TKIP) broken. Enterprise mode uses **802.1X and RADIUS**. Disable **WPS**.

## Cables and connectors (Chapters 5 and 12)

| Cable | Speed and distance |
|---|---|
| Cat 5e | 1 Gbps, 100 m |
| Cat 6 | 1 Gbps at 100 m; 10 Gbps up to 55 m |
| Cat 6a | 10 Gbps, 100 m |
| Cat 8 | 25/40 Gbps, 30 m |
| Multimode fiber | Hundreds of meters |
| Single-mode fiber | Kilometers |
| RG-6 coaxial | Cable internet and TV (F connector) |

T568B pin order: white-orange, orange, white-green, blue, white-blue, green, white-brown, brown. (T568A swaps the orange and green pairs.) Connectors: RJ45 (Ethernet), RJ11 (phone/DSL), F-type (coax), LC, SC, ST (fiber). Plenum cable for air-handling spaces.

## Power over Ethernet (Chapter 12)

| Standard | Name | Power at the switch port |
|---|---|---|
| 802.3af | PoE | about 15.4 W |
| 802.3at | PoE+ | about 30 W |
| 802.3bt | PoE++ | about 60–100 W |

## Video and peripheral connections (Chapter 5)

| Interface | Notes |
|---|---|
| HDMI | Video and audio; consumer displays and TVs |
| DisplayPort | Video and audio; computer monitors; daisy-chaining (MST) |
| USB-C | Data, power (USB Power Delivery up to 240 W) and video (DisplayPort Alt Mode); Thunderbolt and USB4 use the same connector |
| DVI, VGA | Legacy video (VGA is analog) |
| USB 2.0 / 3.x / USB4 | 480 Mbps / 5–20 Gbps / 40–80 Gbps |
| Thunderbolt 3/4/5 | 40 Gbps (TB3/TB4), up to 80–120 Gbps (TB5) |

## RAID levels (Chapter 3)

| Level | Minimum drives | Survives | Notes |
|---|---|---|---|
| RAID 0 | 2 | No drive failure | Striping: speed, no redundancy |
| RAID 1 | 2 | One drive | Mirroring |
| RAID 5 | 3 | One drive | Striping with parity |
| RAID 6 | 4 | Two drives | Double parity |
| RAID 10 | 4 | One per mirror pair | Striped mirrors |

## Power supply rails (Chapter 14)

+12 V (yellow), +5 V (red), +3.3 V (orange), +5 V standby (purple), PS_ON (green), ground (black); tolerance about ±5%.

## Memory and storage (Chapters 2 and 3)

DDR4 and DDR5 are not interchangeable (different notch). SO-DIMM for laptops. Dual channel: matched modules in the slots the manual specifies. SSD interfaces: SATA (about 600 MB/s), NVMe over PCIe (several GB/s), M.2 is a form factor that can carry either.
