# TechQuest — Beta v1.2

**A free, interactive IT career course for learners aged 14 and up, in English, Português and Español.**
Hardware and firmware, Windows/macOS/Linux, storage and backups, networking, cybersecurity, cloud, AI and machine learning, crypto and blockchain, command line and coding, and IT help desk troubleshooting.

**12 sections · 152 modules (about 46 hours of lessons, about 75 hours to master with reviews, labs and practice exams) · 152 animated videos · 760 quiz questions + 471 exam-level questions · spaced review and mastery · timed practice exams for A+, Network+, Security+, Cloud+, CCNA, Linux+, MD-102, SC-300 and ITIL Foundation · 28 labs (including a free-play network/security/VM sandbox) plus 60+ hands-on challenges**.

**Beta v1.2 batch 4: IT service management, operations and projects (Dec 5, 2026):**
- **New lessons:** itsm1 ITIL (Version 5, released Feb 12, 2026, and ITIL 4): service, value, four dimensions, guiding principles, incident/problem/request/change, priority matrix, major incidents; itsm2 service delivery: SLA/OLA/contracts, availability math, watermelon effect, standard/normal/emergency changes, CAB, CMDB, knowledge, continual improvement, GLPI; ops1 IT infrastructure management and monitoring (ITIM): availability/performance/capacity, agents vs agentless, thresholds, golden signals, event correlation, runbooks, on-call, capacity forecasts, Zabbix/Prometheus/Grafana, AIOps; itim1 IT investment management: GAO ITIM (GAO-04-394G) select/control/evaluate and the five maturity stages, business cases, CapEx/OpEx, TCO, ROI, chargeback/showback; itam1 IT asset management: lifecycle, asset register, SAM and true-ups, SaaS, audits, ISO/IEC 19770, NIST SP 800-88 disposal, Brazil's Law 12.305/2010; prn1 printer fleet management: 9100/IPP/LPD, print servers, Universal Print, universal/IPP class drivers, SNMP toner and counters, managed print (outsourcing), secure release, scan-to-email/folder, printer hardening, PrintNightmare, spooler fixes; pm1 IT project management: charter, triple constraint, RACI, WBS, Gantt, critical path, risk register, change control, RAG, waterfall/agile/hybrid; pm2 Scrum (2020 Scrum Guide, 2025 Expansion Pack) and Kanban.
- **New lab:** IT operations desk (9 missions: classify tickets, impact × urgency, major incident, change types and backout plans, alert tuning and correlation, printer fleet, leaver laptop lifecycle, investment board, Sprint Planning).
- **New timed practice exam:** ITIL Foundation-style (40-question format, pass 65% = 26/40; PeopleCert doesn't publish topic weights, so the four areas are TechQuest's grouping), from `src/v9-bank11.js` (33 questions) plus mapped lesson quizzes.
- Test: `tests/batch4.js [en|pt|es]` (61 checks per language).

**Beta v1.2 batch 3: CCNA, Network+, Linux+, virtualization and the Sandbox (Dec 5, 2026):**
- **Sandbox test environment** (`src/v9-sandbox.js`, Labs → Sandbox): a simulated company network with an internet host (ext01), firewall/router (fw01: ufw routed rules + dnsmasq), LAN (ws01, hv01 KVM hypervisor, db01) and DMZ (web01). Real-style commands: ip, ping, traceroute, dig/nslookup, curl, ss, nmap (-sV), ssh/exit, systemctl/journalctl, cat/tail/grep/sed -i, netplan apply, sudo ufw route …, virsh (list, start/shutdown/reboot, dominfo, setvcpus --config, snapshot-create-as/list/revert), virt-clone. 8 guided tasks and 7 break/fix incidents (website down, wrong gateway, DNS record, 502 database VM down, SSH brute force, defaced site, slow site). Phone-friendly command chips and tappable network map.
- **New lessons:** net18 Layer 2 security (port security, DHCP snooping, DAI, 802.1X, BPDU Guard, VLAN hopping); net19 OSPF, administrative distance, HSRP/VRRP, BGP; net20 WLC/CAPWAP, controller-based networking, REST/JSON, Ansible, agentic AI and prompts, syslog, SNMPv3; net21 spine-leaf, VXLAN, SD-WAN, SASE/SSE, DNSSEC/DoH/DoT, NTP/PTP, IPAM, honeypots, captive portals, site surveys, EUI-64/SLAAC; vz1 virtualization in depth; lx1–lx4 Linux system management (systemd, apt/dnf, LVM), security (sudo, umask, SSH, SELinux/AppArmor, firewalld), automation (pipes, awk/sed, scripts, cron/timers, Podman, Git, Ansible) and troubleshooting.
- **New timed practice exams:** Cisco CCNA 200-301 on the v2.0 topics (first test date Feb 3, 2027; 25/25/20/20/10; scored 300–1000 with 825 shown as an estimate, because Cisco doesn't publish the pass mark) and CompTIA Linux+ XK0-006 (23/20/18/17/22; pass 720), from `src/v9-bank10.js` (82 questions) plus mapped lesson quizzes.
- Test: `tests/batch3.js [en|pt|es]` (81 checks per language).

**Beta v1.2 batch 2: Security+ and Cloud+ (Dec 5, 2026):**
- **New lessons:** sec16 governance, risk and compliance (risk register, ALE, BIA/RTO/RPO, policies vs standards, third-party risk and SBOM, data roles, legal hold, NIST CSF 2.0); sec17 threat actors, social engineering (pretexting, BEC, watering hole) and AI-enabled threats (deepfakes, data poisoning); sec18 application, data and cloud security (OWASP, SQLi/XSS/CSRF, SAST/DAST, DLP, tokenization, CSPM, CASB, SASE); cl10 migration strategies, IaC, storage tiers, blue-green/canary; cl11 Git, CI/CD, containers, Kubernetes, Ansible, GitOps; cl12 autoscaling, observability, FinOps, backups/DR, cloud troubleshooting.
- **New labs:** Security desk (6 missions: ALE, BIA, vendor vetting, BEC triage, SQL injection, DLP) and Cloud operations console (7 missions: migration, IaC plan review, CI/CD, CrashLoopBackOff, autoscaling, cost, 403).
- **New timed practice exams:** CompTIA Security+ SY0-801 (launched Nov 17, 2026; 16/24/19/27/14; pass 750) and Cloud+ CV0-004 (23/19/17/19/10/12; pass 750) on the 100–900 scale, from `src/v9-bank9.js` (77 questions) plus mapped lesson quizzes.
- Test: `tests/batch2.js [en|pt|es]` (69 checks per language).

**Beta v1.2 batch 1: modern management (Dec 5, 2026):**
- **Report a problem / Suggest an idea** dialog in Settings, under every lesson step and in every lab. It adds the page, language, app version and device type automatically (no personal data) and offers Share and Copy. "Send by email" appears once `CONTACT` is set in `src/v9-backup.js` (left empty on purpose until a dedicated address exists).
- **New lessons:** en1 Entra ID (users, dynamic groups, administrative units, P1/P2, roles, PIM); en2 sign-in security (passkeys, number matching, TAP, SSPR, Conditional Access roll-out, ID Protection, Global Secure Access); en3 hybrid identity, enterprise apps vs app registrations, managed identities, B2B, access packages, access reviews, lifecycle workflows; ep5 Autopilot in depth (classic vs device preparation, pre-provisioning, Windows Hello for Business, LAPS, EPM, Remote Help, Autopatch, co-management, scope tags); ap1 Apple at work (Apple Business, APNs, ADE, User Enrollment, Platform SSO, Apps and Books, DDM, Lost Mode, Activation Lock bypass, Return to Service, Shared iPad).
- **New labs** built on a reusable admin-console lab engine (`src/v9-formlab.js`): Microsoft Entra admin center (6 missions) and Apple Business + Intune (6 missions).
- **New timed practice exams:** Microsoft MD-102 and SC-300, weighted by the current skills outlines, scored on Microsoft's 1–1000 scale (pass 700), from a new bank (`src/v9-bank8.js`, 44 questions) plus lesson quizzes mapped with `RW.ex`. The exam engine and coverage page are now data-driven (`CERTMAP[x].exam`).
- Apple Business Manager references renamed to Apple Business (rename on Apr 14, 2026). Privacy page: optional-email section; Portuguese and Spanish age range fixed to 14+.
- Test: `tests/batch1.js [en|pt|es]` (62 checks per language).

**Beta v1.2 security labs and skills record (Nov 30, 2026):**
- **Hashing and encryption lab** (`src/v9-lab15.js`): a hand-written SHA-256 (passes the NIST test vectors) shows the avalanche effect; verify a download against the vendor's published hash (and hash a real file from the device, read locally); find leaked unsalted password hashes in an attacker's common-password list and pick salt + Argon2id/bcrypt; decrypt a message with the key that came by phone, not the one in a suspicious reply; match jobs to hashing, symmetric, asymmetric or "only encoding" (Base64).
- **Log-triage lab** (`src/v9-lab16.js`): 53 lines of sign-in, firewall and Windows Security logs (real event IDs 4624, 4625, 4720, 4728, 4740; RFC 5737 documentation IPs) with source filter and search. Find password guessing followed by a successful logon, an impossible-travel sign-in (without flagging approved travel), the backdoor admin account; sort six alerts into incident / informational / IT operations; write the first incident note (severity, accounts, contain first, preserve evidence).
- **Printable skills record** (`src/v9-skills.js`, `#skills`, linked from Progress, Pathways and the certificate page): lessons finished, labs completed, pathway progress, final exam, badges and up to 5 portfolio lines, built only from data on the device. The learner chooses whether their name appears. Print / Save as PDF, or download a standalone .html copy (no scripts) where printing is blocked. The footer says plainly that it is not a vendor certification.
- Small-phone fix: at 360 px the top bar no longer pushes the ES button off screen, and the home card no longer causes sideways scrolling.
- Test: `tests/seclab.js [en|pt|es]` (57 checks per language).

**Beta v1.2 AI build (Nov 30, 2026):**
- **Machine learning lab** (`src/v9-lab13.js`, runs offline, no libraries): label 8 help-desk tickets, choose an honest train/test split, train a k-nearest-neighbor spam filter on a 2-feature scatter plot (k = 1 overfits at 100% train / 60% test, k = 31 underfits at 50%, best test 90%), diagnose vendor models, read a confusion matrix (accuracy, recall, false positive), fix bias from unbalanced data (per-class recall and per-office checks), and tell classification, regression and clustering apart.
- **AI assistant lab** (`src/v9-lab14.js`, no real AI is called): build a prompt with a 6-part rubric (role, context, task, format, example, limits), look up statements in offline docs to catch a made-up cmdlet, a fake citation and a false claim, redact personal data and pick the company-approved tool, review an AI-drafted reply before sending, defend an AI agent against prompt injection (data not orders, human approval, least privilege, logging), and decide when not to use AI.
- **New lessons ai5–ai9** (`src/content/19-j-ai.js`): how LLMs work (tokens, training vs inference, context window, retrieval, hallucinations); AI agents and automation (CCNA v1.1 obj. 6.4 and CCNA v2.0 from Feb 3, 2027); AI for IT work (scripts with -WhatIf, log summaries, ticket triage); responsible AI and the LGPD (Art. 20, encarregado; PL 2338/2023 passed the Senate Dec 10, 2024 and still awaits the Chamber as of Nov 2026); AI careers and free courses (Microsoft Learn AI-901 path, Cisco Introduction to Modern AI, Google Skills Introduction to Generative AI, IBM SkillsBuild; Google AI Essentials is paid, so not linked).
- AI-900 references updated to AI-901 (AI-900 retired Jun 30, 2026). New dated facts: pl2338 (recheck every 3 months), ai901, ccna2, gaie. Pathways gain LLM, careers, prompts, LGPD, machine learning, AI automation and AI-in-network-operations items (all 7 still 100%).
- Test: `tests/ai.js [en|pt|es]` (58 checks per language).

**Beta v1.2 devices build (Nov 30, 2026):**
- **Phone & iPad lab** (`src/v9-lab10.js`, A+ Core 1 Mobile devices): staff Wi-Fi and Bluetooth pairing (pairing mode first), choosing Automated Device Enrollment for company iPhones vs a work profile / User Enrollment for personal phones, eSIM and a protected hotspot, passcode/Face ID/Auto-Lock/backup, a lost company phone (locate → Lost Mode → erase, in order) vs a stolen personal phone (retire work data only), and seven real mobile tickets (swollen battery, background battery drain, password change breaking mail, no service, full storage, Apple Pencil, cracked screen).
- **Mac lab** (`src/v9-lab11.js`, macOS 27 Golden Gate): a Standard user with FileVault and the recovery key escrowed to MDM, exFAT vs FAT32/APFS and First Aid, encrypted Time Machine and restoring yesterday's file, Activity Monitor (kernel_task and WindowServer are not the culprit), Terminal (`sw_vers`, `ipconfig getifaddr en0`, `profiles status -type enrollment`), macOS Recovery on Apple silicon (power button, reinstall before erase) and adding a printer with IPP/AirPrint.
- **Printer troubleshooting lab** (`src/v9-lab12.js`): 2026 driver choices (Microsoft IPP class driver for Mopria printers, a universal driver for a mixed fleet, never driver download sites), DHCP reservation vs static IP outside the scope, sharing from a print server, clearing a stuck Print Spooler, the safe paper-jam order, laser defects (faded, smearing = fuser, repeating marks = drum, ghosting, sealing tape) and scan to email/folder with least-privilege accounts.
- **New lesson hw13** Mobile hardware at the bench (`src/content/19-i-mobile.js`): safe laptop part replacement, LCD/OLED/mini-LED and the flashlight test, USB-C vs Thunderbolt/USB4 docks vs port replicators, NFC and accessory pairing.
- Version facts refreshed: iOS/iPadOS 27 and macOS 27 Golden Gate (Sep 14, 2026), Android 17 (Jun 16, 2026).
- Test: `tests/devices.js [en|pt|es]` (62 checks per language).

**Beta v1.2 pathway-gaps build (all 7 career pathways now 100% covered):**
- **Security** (5 lessons, `src/content/19-f-security.js`, written from the public Security+ V8 / SY0-801 outline launched Nov 17, 2026): Cryptography at work (AES vs RSA/ECC, hashing and salted slow password hashes, signatures, PKI, the 200/100/47-day TLS certificate schedule); Identity & access, the three A's (factors, RBAC/ABAC/DAC/MAC, RADIUS vs TACACS+, SAML/OAuth/OIDC); Logs, alerts & SIEM basics (key Windows event IDs, correlation, triage, a SIEM timeline to triage); Vulnerabilities & patch management (CVE, CVSS 4.0 bands, CISA KEV, credentialed scans, compensating controls, rescan to validate); Building a security culture (report rate, callback verification, deepfake voice, AUP, tailgating).
- **Data** (2 lessons, `src/content/19-g-data.js`, + **Spreadsheet & pivot table lab** `src/v9-lab8.js`): tidy tables, sorting and filtering safely, SUM/AVERAGE/COUNTIF/SUMIF/XLOOKUP with Portuguese and Spanish names, pivot tables and choosing the right chart. The lab is a working mini spreadsheet: sort (text sorts above numbers), two filters, remove duplicates, fix a number stored as text, real formulas in English/Portuguese/Spanish with comma or semicolon, a pivot table and a chart.
- **Azure basics** (2 lessons, `src/content/19-h-azure.js`, checked against the AZ-900 outline as of July 20, 2026, + **Azure portal lab** `src/v9-lab9.js`): regions, zones, region pairs, the management hierarchy, ARM/IaC/Arc, RBAC vs Policy, locks, tags, cost and monitoring tools; VMs and what they need, VNets/NSGs/peering/VPN Gateway/ExpressRoute/private endpoints, storage tiers, redundancy and data-moving tools. The lab: resource group in Brazil South with tags, a VNet that doesn't overlap the office (real CIDR math), a private VM via Bastion, NSG rules (delete a leftover RDP-to-Any rule), a storage account with geo-redundancy, lifecycle tiers and a private endpoint, then a budget alert, a Delete lock and an allowed-locations policy.
- **No emoji, adult examples:** `src/emoji-clean.js` removes leftover emoji from every screen (text, SVG text and attributes, including content added later) and turns emoji-only pictures into matching line icons; inputs are never touched. Pathway pages use line icons. Kid-era analogies were rewritten for the workplace in all three languages (TechQuest Logistics instead of "TechQuest School" in the device-management lab, an office workgroup, a work inbox in Inbox Detective, office badges for SSO, contracts for RAID, and more).
- **Your data, on your device** (`src/v9-backup.js`): download a progress **backup file** and restore it on another device; a **certificate ID and check code** with an offline "Check a certificate" page that says plainly what it can and can't prove; and private **"This was confusing"** notes on every lesson, saved only in the browser and downloadable as a text file. Nothing is sent anywhere (see `web/privacy.html`).
- Tests: `tests/beta12.js`, `tests/data.js`, `tests/azure.js`, `tests/backup.js`.

**Beta v1.2 Server & Endpoint build:**
- **New unit 7, Server Administration** (srv1 moved in, plus 8 new lessons): Windows Server & Active Directory; Group Policy, DNS, DHCP & file shares; Linux server administration; Storage networks (NAS, SAN, iSCSI, Fibre Channel, MPIO); Out-of-band management (BMC, iDRAC, iLO, IPMI, Redfish, KVM); Server hardening; Monitoring, logs & performance; Licensing, lifecycle & safe disposal (NIST SP 800-88 Rev. 2).
- **4 new endpoint lessons in Cloud** (checked against the MD-102 skills outline effective Oct 27, 2026): Enrollment, compliance & configuration; Deploying apps with Intune; Update management (rings, Autopatch, hotpatch, Delivery Optimization, Apple and Android updates); Endpoint security & remote actions.
- **Server room lab** (`src/v9-lab6.js`, 10 missions): rack a 2U server on rails, A/B power, data vs management cabling, iDRAC address and password, RAID 1 for the OS and a data array sized to a target, least-functionality roles, an authorized DHCP scope, DNS A and CNAME records, and a Finance share with share + NTFS permissions checked by effective access.
- **Intune & Autopilot lab** (`src/v9-lab7.js`, 10 missions): hardware-hash import with a group tag, deployment profile on a device group, Enrollment Status Page, compliance, Wi-Fi profile, a Win32 app (silent command, detection rule, Required), an update ring, BitLocker escrow with key rotation, Apple ADE and Android work profile, retire vs wipe.
- **PC & Server Parts Builder** (`src/w-parts.js`, Arcade and hw10): four goals (budget front-desk PC, gaming PC, quiet office PC, file server) with live checks for socket, RAM type and slots, ECC, M.2 vs SATA, bays and ports, video output, PSU wattage with 30% headroom, GPU length, cooler height, quiet parts, redundant power, and the budget in R$.
- Pathway coverage: Systems & Server Admin 63% → 100%; Endpoint & Cloud Admin 55% → 95% (Azure basics still partly covered). Tests: `tests/beta12.js` (77 checks).

**Beta v1.2 video redraw:** every TechQuest TV scene now uses one set of original line icons (`src/tv-icons.js`) on soft tiles instead of emoji, with a dark slate background and a faint grid instead of stars. Emoji left in on-screen text are tidied (✓, ✗, arrows), and the lesson videos built from the content kit use a new explainer layout: icon on the left, a wrapped headline on the right and related icons as chips. The port-number scene now names each service (HTTPS, SSH, DNS, SMTP).

**Beta v1.2 (professional redesign):** the Modern design is now the default in every build (Classic stays one switch away in Settings), and dark mode follows the device. Emoji in the interface were replaced by one clean line-icon set (`src/ui-icons.js`), the world map by a unit grid with progress and hours, emoji avatars by colour-and-initials profile badges, and confetti and mascots by calm result screens. Ranks now follow a real career ladder (Trainee → Help Desk Tier 1 → Technician → Specialist → Administrator → Engineer → Architect), and badges, onboarding, arcade game names and celebrations use professional wording. Kid-style examples were rewritten for learners aged 14 and up (workplace scenarios, "report it to IT", a Windows 10 end-of-support fact check), in English, Portuguese and Spanish.

**v9.8.2 (graphics and accuracy audit):** every video scene (291), diagram, activity and lab was rendered and reviewed.
- New original hardware/network icon set (`src/content/00-icons.js`, use `'@name'` in place of an emoji): CPU, RAM, SSD, M.2 NVMe, HDD, external drive, USB stick, GPU, PSU, fan, thermal paste, motherboard, modem, router, switch, access point, server, NAS, RAID, desktop, phone, tablet, printer. Videos, label boards, packet maps, scenario cards, calculators, sort buckets, the PC-build parts box, the detective clues, the router widget, the network lab, the Fix-it library and the history pages now show real devices instead of look-alike emoji (no more floppy disk for an SSD, game controller for a GPU, parcel for a modem, satellite dish for a router or brain for the OS).
- "Explore the inside of a PC" now shows a realistic open case (ATX board, graphics card, PSU in its shroud, drive cage, front fan) with clickable parts.
- The motherboard video scene uses the real board drawing; the PC-build video shows each real part in order.
- Fixes: IaaS diagram (you also manage the operating system), "macOS + Linux = Unix" scene (macOS is certified Unix, Linux is Unix-like), download timer rounding (1.6 s showed as 2 s), Windows break-fix Task Manager row layout, SQL lab now explains its Portuguese table names in English and Spanish, detective clue names translated to Portuguese and Spanish, and lesson-video captions no longer cut words in half ("S.M.A.R.T." showed as "A S").

**v9.8.1:** the two motherboard activities ("label the motherboard" in Inside the computer, "plug in the cables" in Build a PC, and the Motherboard Map arcade game) now use a real-looking ATX board drawn in SVG (`src/content/16-z-mobo.js`): CPU socket, 4 DIMM slots, 24-pin ATX and 8-pin CPU power, M.2 heatsink, PCIe x16/x1 slots, chipset, SATA ports, CMOS battery, rear I/O, front-panel and fan headers. The label widget accepts `ar`/`mw`/`cls` so drop spots stay on the parts at every screen size. Labels now name real board parts (the PSU and case fan were never on the motherboard).

**New in v9.8: full A+ objective coverage and spaced-review mastery.**
- 15 new original lessons (`src/content/18-k-aplus1.js`, `18-k2-aplus1b.js`, `18-l-aplus2.js`, `18-l2-aplus2b.js`, `18-l3-aplus2c.js`), all in en/pt/es with a deep dive, activity, video, 5-question quiz, typed question, glossary words and A+ domain tags:
  - Hardware: cables and connectors (UTP/STP, plenum, single-mode/multimode fiber, USB versions, Thunderbolt, DVI); memory, CPUs and motherboards (DDR4/DDR5, dual-channel, page file, x86/x64/ARM, VT-x/AMD-V, ATX/ITX, firmware passwords, HSM, sound and capture cards); printers and scanners deep dive (PCL/PostScript, secured print, audit logs, scan-to, ADF, maintenance kits, print defects, finishers); hardware troubleshooting (BSOD/pinwheel/kernel panic, smoke, shutdowns, capacitors, S.M.A.R.T., boot device not found, input source, dead pixels/burn-in, backlight, digitizer, damaged ports).
  - Drives, RAID and partitions (rpm, RAID 0/1/5/6/10, GPT/MBR, NTFS/ReFS/exFAT, diskpart, multiboot). 16+ level.
  - Ports, protocols and network devices (POP3, NetBIOS, LDAP…, managed/unmanaged switches, SDN, UTM, AAA, IoT, SCADA, RFID, static addressing, slow/intermittent Wi-Fi, authentication failures).
  - Cloud models and virtual desktops (public/private/hybrid/community, multitenancy, egress costs, VDI, legacy apps in VMs).
  - Installing and repairing Windows (clean vs in-place, Reset this PC, Safe Mode, WinRE, sfc, DISM); Windows power tools (Performance Monitor, msconfig, Disk Cleanup/Storage Sense, certmgr, robocopy, winver, whoami, indexing, accessibility, metered connections, profiles, time drift, services); macOS and Linux for techs (Apple Account, Mission Control, gestures, nano/vim, /etc files, Samba, rollout impact, identity sync and licenses). 16+ level.
  - Security: malware and attacks field guide; physical security, access control (ACLs, IAM, PAM/just-in-time, OUs, inheritance) and data destruction; hardening Windows and browsers (BitLocker To Go, EFS, lockout, AutoRun, content filters, secure DNS).
  - Help desk: fixing phones and spotting infected devices (the 7 malware-removal steps); professional procedures (change types, incident reports, order of volatility, NDA, retention, grounding, script risks). 16+ level.
- 107 new exam-level questions (`src/v9-bank6.js`, `src/v9-bank7.js`): every A+ domain now has 20+ bank questions, plus 35–130 lesson-quiz questions each in the timed exams.
- `node tools/content-audit.js`: A+ Core 1 210/210 and Core 2 272/272 topics taught (was 70% and 66%).
- 🧠 Spaced review and mastery (`src/v9-review.js`, route `#review`): every passed lesson comes back for a 5-question review (3 lesson questions + 2 exam-bank questions) on day 1, day 3 and day 10. Pass 4 of 5 three times and the lesson is mastered. Forgiving rules: late reviews are never punished, a failed review keeps its step and returns tomorrow, and lessons finished before v9.8 join the schedule spread over a week. Home shows a "Reviews due today" card; the review, coverage and pathway pages show mastered / learning / new by section and mastery %.
- 📜 Certificate rule: every lesson finished, 90%+ of lessons mastered, every lab done, and 80%+ on one full 90-question A+ practice exam. Certificates earned under the old rule are kept.
- Tests: `node tests/review.js en|pt|es` (39 checks) uses a fake clock to prove the day 1/3/10 schedule, the forgiving rules and the certificate gate.

**New in v9.7: Network Technician pathway complete (100%) and Network+ practice exams.**
- 🏠 *Home & small-office router* lab (`src/v9-lab5.js`): a practice router admin page with a floor plan and nine missions. They cover the admin password, a WPA2/WPA3 transition that keeps an old printer online, picking the least crowded of channels 1/6/11 at 20 MHz, an isolated guest network, a DHCP reservation, port forwarding plus a question on its risk, firmware/WPS/UPnP, and placing a wired PoE access point with the same SSID for roaming. A last mission has two tickets at once: a MAC filter blocking a new laptop and a wrong manual DNS server.
- 🧰 *Network troubleshooting tools* lab: a practice Command Prompt with six tickets (`ipconfig /renew`, `nslookup`, `tracert`, `netstat -ano` + `tasklist`, `arp -a`, and choosing the toner and probe).
- Six new lessons (`src/content/18-jb-network2.js`):
  - Internet connections, WAN & network types (fiber/ONT, cable, DSL, 4G/5G FWA, WISP, satellite, PAN…WAN/SAN, VPN, MPLS, SD-WAN, demarc)
  - Wi-Fi deep dive (bands, 1/6/11, Wi-Fi 7, dBm, APs, mesh and backhaul, roaming, site surveys, WPA3-Enterprise/802.1X/RADIUS, rogue APs and evil twins)
  - IPv6 (shortening, address types, SLAAC/DHCPv6, NDP, dual stack). 16+ level.
  - Monitoring & services (SNMPv3, syslog severities, flow data, packet capture, baselines, NTP, DNS record types, DHCP scopes/reservations/relay, IPAM). 16+ level.
  - VoIP (SIP/RTP, codecs, PBX and SIP trunks, PoE phones, voice VLAN, latency/jitter/loss, QoS DSCP EF, one-way audio). 16+ level.
  - Troubleshooting commands and hardware tools (cable tester, toner, punchdown, loopback, TDR/OTDR, 100 m limit, duplex mismatch, port flapping).
- Network+ N10-009 is now on the Coverage page and in the timed exams (pass mark 720). Network lessons carry `TQ_RW[id].n` domain tags, and 15 more Network+ exam-level questions are in `src/v9-bank5.js`. Every Network+ domain has 27+ questions to draw from.
- `tools/content-audit.js` + `tools/exam-terms.js`: checks which A+ objective topics the lessons mention.

**New in v9.6: 💻 Virtual machines lab.** A practice hypervisor (it works like VirtualBox, Hyper-V or VMware) with a host resource bar, a VM list, a new-VM wizard, a UEFI firmware screen, and per-VM console, settings and snapshots. It has seven auto-checked missions:
1. Create an Ubuntu Server VM.
2. Fix "VT-x/AMD-V not available" in the host firmware and install the OS.
3. Meet the Windows 11 requirements (2 CPUs, 4 GB, 64 GB, vTPM + Secure Boot).
4. Choose the right virtual network (NAT vs NAT Network vs bridged vs internal vs host-only) and prove it with ping.
5. Snapshot, break and roll back.
6. Install nginx with apt and open it from the Windows VM with curl.
7. Add memory safely: shut down first.

The Linux console supports `ip a`, `ping`, `apt`, `systemctl`, `curl`, `free -h` and `df -h`. The Windows console supports `ipconfig`, `ping`, `curl` and `systeminfo`.

**New in v9.5: Network Technician pathway, part 1** (taught to CCNA 200-301 v2.0, live from 3 Feb 2027).
- 🧭 *Router & switch command line* lab: an IOS-style simulator with a live topology (ISP, R1, SW1, two PCs). Ten auto-checked missions: enable/configure terminal, hostname, VLANs, access ports and PortFast, a trunk, router interfaces and `no shutdown`, router-on-a-stick subinterfaces, a default route, saving with `copy running-config startup-config`, plus ⭐ OSPF and a ⭐ standard ACL. Short forms work (`en`, `conf t`, `int g0/1`, `sh ip int br`, `wr`), along with `?` help, `do`, command history, `show vlan brief`, `show interfaces trunk`, `show ip route`, `show cdp neighbors` and `show access-lists`. A failed check explains what is still missing.
- New lessons:
  - *The OSI & TCP/IP models*: layers, encapsulation, bottom-up troubleshooting.
  - *Switching: MAC tables, VLANs, spanning tree & EtherChannel*: MAC learning and flooding, 802.1Q trunks, SVIs, CDP/LLDP, PoE, Rapid PVST+, PortFast/BPDU guard, LACP. 16+ level.
  - *Routing basics*: routing table, longest-prefix match, administrative distance, static/default/floating routes, IPv6 static routes, OSPFv2/v3, HSRP/VRRP. 16+ level.
- 15 Network+-tagged exam-level questions (CERTMAP now includes Network+ N10-009). Network pathway coverage went from 53% to 82%.
- Dark-mode fixes: deep-dive boxes, "Try it now" boxes, badges and icon tiles are now readable in dark mode in both designs. New `tests/contrast.js` scans for light-on-light text.

**New in v9.4: Modern 3D design (preview).** A second look for the whole app, switchable in Settings → "✨ Modern 3D design": built-in system fonts (no Google Fonts download, so it looks the same offline), a calm slate/blue palette, glossy 3D icon tiles, layered card depth with a gentle tilt on desktop, glass top bar and floating dock with line icons, and 3D map platforms. Light and dark both work. It lives in `src/theme-modern.css` (active only with `body.modern`) and `src/theme.js`. `build.py` now also writes `dist/index-modern.html`, the same app opening in Modern + dark. The live build still opens in Classic. High-contrast mode turns the Modern layer off. Test: `node tests/theme.js`. Any test can run against the preview with `TQ_FILE=index-modern.html`.

**New in v9.3: IT Support pathway complete.** Six new lessons in the Help desk section: mapping network drives and adding printers (UNC paths, `net use`, `New-PSDrive`, `Add-Printer`, printers by IP), installing software and permissions (winget, apt, App Store, NTFS vs share permissions, `chmod`), remote access and tech-support scams (Quick Assist, RDP, SSH, SFTP), warranty, asset tags and vendor RMAs, supporting Mac and Linux desktops, and BYOD (app protection, work profiles, selective wipe; partly adapted from Microsoft Learn, CC BY 4.0). Two new labs: 🗂️ *Drives & printers* (Explorer, printer settings and a PowerShell window) and 🏷️ *Warranty & RMA desk* (find the serial with `wmic`/PowerShell, a practice vendor portal, diagnostics, case form, asset inventory). New ⏱️ *timed A+ practice exams* on the Coverage page: Core 1 or Core 2, 20 / 45 / 90 questions with a clock, flag-for-review, no answers until you submit, questions weighted by the official domain percentages, a per-domain result, a review of every mistake with a link to the lesson, and an *estimated* scaled score (pass marks 675 and 700). 40 new exam-level questions for the thinnest domains (now 206 Core 1 and 259 Core 2 questions to draw from). The 16+ level now also includes the software/permissions, remote access and warranty lessons.

**New in v9.2: Career pathways.** Seven pathways (Tech Foundations, IT Support Technician, Network Technician, Systems & Server Admin, Endpoint & Cloud Admin, Security Starter, Data & Coding). Each is a checklist of the topics the official programs teach (CompTIA objectives, Google IT Support course topics, Cisco NetAcad career paths, Microsoft Learn skills), marked covered / partial / missing. Missing topics link to a free official course until TechQuest teaches them. Choosing a pathway makes the home Continue button follow it. The checklists in `src/v9-paths.js` are the content roadmap.

**New in v9.1:**
- **Two levels by age:** *Basics* for ages 12–15 (the core path; 16 advanced lessons are tagged "16+" and left off the path but still open) and *Full* for 16+ (every lesson, job-ready and exam-level). Set by the welcome questions or in Settings.
- **3 new 16+ lessons:** Servers & server roles, Firewalls & network security (rules, DMZ, VPN, IDS/IPS, segmentation), Redundancy & business continuity (single points of failure, failover, hot/warm/cold sites, BCP, DRP, RTO, RPO, 3-2-1).
- Exam-level bank grown to 58 questions covering all 15 Tech+ and A+ domains; glossary grown to 172 terms (PT/ES entries keep the English term).
- Help-desk shift lab: wrong answers are no longer always the shortest. Dark mode fixed on every screen. The hosted single file no longer carries the website's download link.

**New in v9 (Nov 2026):**
- **Easier start:** 3 welcome questions (age, goal, how you like to learn) build a personal path; a big *Continue* button, a trail of the next stops and a forgiving weekly goal sit at the top of the home screen.
- **🧪 Lab tab** (works offline): Network builder (IP, mask, gateway, cable, DHCP, ping), Linux terminal missions, SQL lab with a small built-in engine, Windows break-fix (Task Manager, Startup apps, Device Manager, Event Viewer) and a Help-desk shift simulator with an SLA clock.
- **Settings:** dark mode, less motion, Lite mode for slow phones (suggested automatically on low-memory devices) and Listen mode.
- **Data:** exam coverage by domain with a personal weak-spots list, 20 exam-level questions that explain every option, a searchable fix-it library (26 symptom → cause → fix entries), a jobs / free programs / certificate-tree page, and a fact registry with check dates (`node tests/freshness.js`).
- **💬 Ask the community** in demo mode: nickname only, personal-info and unkind-word filters, every post held for an adult moderator, no private messages, report button. See `docs/COMMUNITY-MODERATION.md`, `docs/COMMUNITY-SETUP.md` and `docs/PRIVACY.md`.
- Not included yet: a real Linux virtual machine (v86) and a Python lab (Pyodide). Both need files that must be downloaded and bundled; the terminal lab uses the built-in practice shell for now.

Tests: `node tests/v9.js en|pt|es`, `node tests/name.js`, plus the earlier suites.

**New in v8 (Nov 2026):** a 💼 *Career* section (talking to customers, tickets & SLAs with a help-desk queue lab, documentation & change management, résumé & LinkedIn, interview practice with STAR, first jobs in Brazil: Jovem Aprendiz, estágio, CIEE, Escola do Trabalhador 4.0, SENAI/SENAC), and 15 new modules: Windows 11 toolbox, subnetting, printers, laptops/phones/eSIM, modern defenses (passkeys, Zero Trust, XDR, DLP), power & safe repair, RAID, cables/Wi-Fi/VLANs, managing computers at work (AD, Group Policy, Entra ID, Intune, Autopilot), incident response & LGPD, AI at the help desk (prompt injection), containers & serverless, Python & APIs, Git & GitHub portfolio, and a Code.org-adapted Explorers lesson on algorithms. Every module now ends with a 🚀 *Next step* card linking free official courses, with an "Updated for" tag. Fact updates: Windows 10 end of support, Apple's year-based names (iOS 26 / macOS Tahoe 26), passkeys first.

**Content licensing:** lessons marked "Adapted from Microsoft Learn" are adapted from Microsoft Learn content under CC BY 4.0. The Explorers lesson "Think like a coder" is adapted from Code.org curriculum ideas under CC BY-NC-SA 4.0 and is shared under the same license. All other lessons are original TechQuest text that teaches the official exam objectives in our own words; we link to (and don't copy) other providers' free courses.

Every module goes 🎬 Watch → 📖 Learn → 🎮 Practice → ✅ Quiz. Each Learn step has a **🔎 How it really works** card (an everyday comparison, step-by-step explanation, real example, common mistake and pro tip) with a hands-on **🧪 Try it now!** in the middle: drag-and-drop building, robot coding puzzles, logic gates, pixel art ↔ binary, a packet delivery map, find-the-red-flags, typed answers and fill-in-the-code. Every quiz includes a typed-answer question too. The **TechQuest TV** player shows animated scenes with captions and spoken narration in all three languages, and every lesson has **Read aloud** (with a silent read-along mode if the device has no voices).

Every module ends with a **🌍 Real world** card: a history moment, a real statistic with its source, and the CompTIA **Tech+ (FC0-U71)** and **A+ (220-1201/1202)** exam topics it matches. The **🏅 Cert Map** shows every exam domain, your progress and a Tech+-style practice test, plus an "older A+ book" updater. The **⏳ Time Machine** is a tech-history timeline with an ordering game.

Labs include:
- building a PC
- setting up a home network and a Windows workgroup
- a cloud admin center
- launching a web server
- encryption
- a phishing inbox
- an HTML/CSS editor
- a SQL query builder (Data & databases)
- 8 "Choose your move" real-life scenarios (phishing, café Wi-Fi, backups, AI homework, help desk calls, lost laptops, crypto scams, Windows trouble)
- 6 slider challenges (download time, phone storage, Wi-Fi signal, password cracking time, cloud autoscaling, AI training)
- practice terminals for CMD, PowerShell and Bash
- Quiz Battle, a Final Challenge and a certificate

**It plays like a game.** A start screen lets each player pick an avatar and a hero name. You earn XP for everything you do, level up from 🐣 Rookie to 🏆 Tech Legend (with a celebration), and collect 24 badges in the 🏆 Trophy room. The 🕹️ **Arcade** has 21 quick games (Robot Coder, Logic Lab, Pixel Decoder, PC Builder, Motherboard Map, Packet Run, Phish Hunter, SQL Detective, Hash Hacker, Web Page Maker and more), and every first win gives +10 XP. On phones and tablets a bottom tab bar (Home · Arcade · Trophies · Certs · Battle) keeps everything one thumb-tap away.

**Sound and touch.** Every tap, right answer, wrong answer, coin, badge and level-up has its own sound effect, plus an optional chiptune music loop (🎵 button in the top bar). Phones and tablets only allow sound after a first tap, so the START button turns sound on; on iPhone it plays even with the silent switch on. Short vibrations add feel on Android. Everything works with a finger: drag-and-drop labels work with a finger drag *or* tap-then-tap, buttons are at least 28–30 px, and pages never scroll sideways. If you hear nothing, open ⚙️ Settings → **Test sound**, which also tells you why (sound off, device muted, or a browser that blocks audio).

No accounts and no tracking. Progress is saved only on each person's device.

---

## 1. Try it on your computer (no internet needed)

1. Install **Python 3** (free): https://www.python.org/downloads/ (Windows: tick "Add python.exe to PATH").
2. In this folder run: `python build.py` (Mac/Linux: `python3 build.py`).
3. Open `dist/index.html` by double-clicking it.

The finished installable website is built to `dist-web/techquest-site/`.

## 2. Publish it free on the internet with GitHub Pages

1. Create a free account at **https://github.com/signup** (an adult should create it; GitHub requires users to be 13+).
2. Click **+ › New repository**. Name it `techquest`, choose **Public**, then **Create repository**.
3. Click **uploading an existing file** and drag in **everything in this folder**, including the hidden `.github` folder:
   - Mac: press `Cmd+Shift+.` in Finder to show hidden files.
   - Windows: View › Show › Hidden items.

   Then click **Commit changes**.

   *Tip: if the browser won't upload the `.github` folder, install the free **GitHub Desktop** app and use "Add existing repository" › Publish.*
4. Go to **Settings › Pages › Build and deployment › Source**, choose **GitHub Actions**.
5. Open the **Actions** tab. "Deploy website" runs automatically, about 1 minute. Your site is at **https://YOUR-USERNAME.github.io/techquest/**.

Every time you upload changed files, the site rebuilds and updates by itself. The **Test** workflow also re-runs the automatic test in all three languages. A ✅ means everything still works.

## 3. Get apps for every device (free)

| Device | How | Cost |
|---|---|---|
| iPhone / iPad | Open the site in Safari › Share › **Add to Home Screen** | Free |
| Android phones/tablets | Site › Chrome menu › **Install app**, or the APK below | Free |
| Chromebook | Site › install icon in the address bar, or the APK | Free |
| Windows / Mac / Linux | Site › install icon in Chrome/Edge, or the installers below | Free |
| Microsoft Store | Paste your site link at **pwabuilder.com** › Windows package › submit in Partner Center | Free for individuals |
| Google Play | APK/AAB through Play Console (14-day closed test with 12 testers for new accounts) | $25 one time |
| Apple App Store | Needs a Mac and the Apple Developer Program | $99/year |

**Installers built by GitHub for free:** open **Actions › Build apps › Run workflow**. In about 15–25 minutes you get:
- **Windows** `.msi`/`.exe`, **macOS** `.dmg`, **Linux** `.AppImage`/`.deb`, made with [Tauri](https://tauri.app). They're small and fast, and are also published on the **Releases** page.
- **Android** `app-debug.apk`, made with [Capacitor](https://capacitorjs.com). Download it from the run's **Artifacts**.

Because these apps aren't code-signed (signing costs money):
- **Windows** shows "Windows protected your PC". Click *More info › Run anyway*.
- **macOS** says it can't verify the app. Right-click › *Open*, or System Settings › Privacy & Security › *Open Anyway*.
- **Android** asks to allow *Install unknown apps* for your browser or file manager.

> These app builds run on GitHub's machines. If a build fails (tool versions change over time), open the failed step's log. The website and the installable web app don't depend on them.

## 4. Host it from your laptop

See [`host-from-laptop/README.md`](host-from-laptop/README.md). There are double-click start files for Windows, Mac and Linux, plus a free Cloudflare quick tunnel to share it outside your home.

## 5. Make changes

| What | Where |
|---|---|
| Lessons, quizzes, activities | `src/content/*.js` (each text is `["English", "Português", "Español"]`) |
| Videos (TechQuest TV scenes) | `src/content/12-videos-*.js` (scene helpers in `00-video-helpers.js`, player in `src/player.js`) |
| Extra quiz questions | `src/content/13-quiz-more.js` (first option is the right one; the app shuffles) |
| Data & databases module | `src/content/14-database.js` |
| Scenarios and slider challenges | `src/content/15-hands-on.js` (widgets in `src/w-more.js`) |
| How-it-works cards, Try-its, typed quiz questions | `src/content/17-deep-*.js` (widgets in `src/w-play.js`) |
| Real world cards, exam domains, sources | `src/content/16-realworld.js` (check facts once a year) |
| Cert Map and Time Machine pages | `src/pages.js` |
| Interface words, glossary | `src/ui.js` |
| Labs and simulators | `src/w-*.js`, `src/widgets.js`, `src/term.js` |
| Look and feel | `src/style.css` |
| App icon, privacy page, offline support | `web/` |

After editing: run `python build.py`, open `dist/index.html` to check, and run the test (below). Then upload. When you change `index.html` for an already-installed app, also bump `VERSION` in `web/sw.js` (`techquest-v6` › `v7`).

**Privacy:** before publishing, put your contact email in `web/privacy.html`.

## 6. Test

```
python build.py
npm install --no-save playwright@1
npx playwright install chromium
node tests/e2e.js en      # also: pt, es
node tests/features.js    # save codes, teacher hub, modes, accessibility, phone layout
node tests/player.js      # TechQuest TV and read-aloud (uses a fake voice, so it works anywhere)
node tests/pages.js       # Cert Map, practice test, old-book cards, Time Machine
node tests/game.js        # start screen, sound unlock, arcade, badges, level-up, touch taps and finger drag (iPhone)
node tests/beta12.js      # Beta 1.2 units, pathway coverage, server/parts labs
node tests/data.js        # spreadsheet lab and formula engine
node tests/azure.js       # Azure portal lab
node tests/backup.js      # backup file, certificate check code, private lesson notes
node tests/devices.js     # phone & iPad, Mac and printer labs
node tests/ai.js          # machine learning lab, AI assistant lab, lessons ai5-ai9
node tests/seclab.js      # hashing & encryption lab, log-triage lab, skills record
node tests/batch1.js      # report dialog, Entra and Apple labs, modern-management lessons, MD-102/SC-300 exams
node tests/batch2.js      # Security desk and Cloud ops labs, sec16-18 and cl10-12, Security+/Cloud+ exams
node tests/batch3.js      # Sandbox tasks and incidents, net18-21, vz1, lx1-4, CCNA/Linux+ exams
node tests/batch4.js      # IT operations lab, ITSM/ITIM/asset/printer/project/Scrum lessons, ITIL exam
```
The end-to-end test plays through every module, video, lab and quiz, then wins every Arcade game, then the Final Challenge and certificate. It prints `REPORT all good` when everything works. The others print `N/N passed`.

## Project map

```
src/          app source (content, labs, terminal simulator, styles)
web/          icons, manifest, service worker, privacy page
build.py      builds dist/ (single file) and dist-web/ (installable site)
tests/        automated tests (end-to-end, features, player, pages)
docs/         translation review sheet, teacher notes
host-from-laptop/   local server scripts and tunnel guide
src-tauri/    desktop app wrapper (Windows/macOS/Linux)
capacitor.config.json   Android app wrapper
.github/workflows/      free automatic deploy, test and app builds
```

© 2026 the owner of TechQuest. All rights reserved (see `LICENSE`). Teachers and schools are welcome to use the TechQuest site and app with their classes.
