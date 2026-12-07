# Referência de comandos {#appC}

Os comandos que os técnicos mais usam, agrupados por sistema e tarefa. Os números de capítulo mostram onde cada um é explicado no contexto. Rode comandos administrativos num prompt elevado (Windows) ou com `sudo` (Linux e macOS), e só quando entender o que vão fazer.

## Prompt de Comando do Windows (capítulo 9)

| Comando | O que faz |
|---|---|
| `help`, `comando /?` | Mostra a ajuda dos comandos |
| `cd`, `dir`, `md`, `rd` | Muda de pasta, lista arquivos, cria e remove pastas |
| `copy`, `xcopy`, `robocopy` | Copia arquivos; o robocopy é robusto para cópias grandes ou repetidas (`/mir` espelha uma pasta, inclusive exclusões) |
| `del`, `move`, `ren` | Apaga, move e renomeia arquivos |
| `cls`, `exit` | Limpa a tela, fecha o prompt |
| `hostname`, `whoami` | Mostra o nome do computador e o usuário conectado (`whoami /groups` para os grupos) |
| `ver`, `winver` | Mostra a versão do Windows |
| `systeminfo` | Versão do sistema, data de instalação, hora do boot, memória, atualizações |
| `tasklist`, `taskkill /im nome.exe /f` | Lista processos, encerra um processo |
| `shutdown /r /t 0`, `shutdown /s` | Reinicia agora, desliga |
| `chkdsk C: /f` (`/r`) | Verifica e repara o sistema de arquivos (e procura setores defeituosos) |
| `sfc /scannow` | Verifica e repara os arquivos protegidos do sistema |
| `DISM /Online /Cleanup-Image /RestoreHealth` | Repara o repositório de componentes do Windows |
| `format`, `diskpart` | Formata um volume; gerencia discos e partições (cuidado) |
| `gpupdate /force`, `gpresult /r` | Aplica a Política de Grupo agora; mostra as políticas aplicadas |
| `net user`, `net localgroup` | Gerencia usuários e grupos locais |
| `net use Z: \\servidor\compartilhamento` | Mapeia uma unidade de rede (`net use Z: /delete` para remover) |
| `net share`, `net view` | Lista compartilhamentos; lista computadores ou compartilhamentos na rede |
| `bootrec /fixmbr`, `/fixboot`, `/rebuildbcd`; `bcdboot C:\Windows` | Repara registros e arquivos de inicialização (pelo WinRE) |
| `powercfg /batteryreport`, `powercfg /energy` | Relatório de saúde da bateria; relatório de eficiência energética |
| `manage-bde -status` | Estado do BitLocker |
| `winget install`, `winget upgrade --all` | Instala e atualiza aplicativos pela linha de comando |

## Comandos de rede do Windows (capítulos 9 e 12)

| Comando | O que faz |
|---|---|
| `ipconfig /all` | Configuração IP completa: endereço, máscara, gateway, DNS, servidor DHCP, MAC |
| `ipconfig /release`, `/renew` | Libera e pede um endereço DHCP |
| `ipconfig /flushdns`, `/displaydns` | Limpa e mostra o cache de DNS |
| `ping host` (`-t` contínuo, `-n 10` quantidade) | Testa alcance e latência |
| `tracert host` | Mostra a rota (saltos) até o destino |
| `pathping host` | Rota mais perda de pacotes em cada salto |
| `nslookup nome` (`-type=mx`) | Consulta registros DNS |
| `netstat -ano` | Conexões e portas em escuta, com IDs dos processos |
| `arp -a` | Tabela IP-MAC da rede local |
| `route print` | Tabela de roteamento |
| `netsh wlan show interfaces`, `netsh wlan show profiles` | Estado do Wi-Fi e redes salvas |
| `netsh winsock reset`, `netsh int ip reset` | Redefine a pilha de rede (reinicie depois) |
| `w32tm /query /status`, `w32tm /resync` | Verifica e ressincroniza o relógio |

## PowerShell (capítulo 9)

| Comando | O que faz |
|---|---|
| `Get-Help nome -Examples`, `Get-Command *palavra*` | Ajuda e descoberta |
| `Get-ChildItem`, `Set-Location`, `Copy-Item`, `Remove-Item` | Arquivos e pastas (atalhos: `ls`/`dir`, `cd`, `cp`, `rm`) |
| `Get-Process`, `Stop-Process -Name app` | Processos |
| `Get-Service`, `Restart-Service Spooler` | Serviços |
| `Get-WinEvent -LogName System -MaxEvents 20` | Logs de eventos |
| `Get-ComputerInfo`, `Get-CimInstance Win32_BIOS` | Informações do sistema e do hardware |
| `Get-PhysicalDisk`, `Get-Volume` | Saúde dos discos e volumes |
| `Get-NetIPConfiguration`, `Test-NetConnection host -Port 443` | Configuração IP; testa uma porta específica |
| `Resolve-DnsName nome -Type MX` | Consultas DNS |
| `Get-LocalUser`, `New-LocalUser`, `Add-LocalGroupMember` | Contas locais |
| `Get-ADUser nome`, `Unlock-ADAccount nome` | Active Directory (com o módulo do AD) |
| `Get-ExecutionPolicy`, `Set-ExecutionPolicy RemoteSigned` | Política de execução de scripts |
| `Where-Object`, `Sort-Object`, `Select-Object`, `Export-Csv` | Depois de um pipe (\|): filtrar, ordenar, escolher propriedades e exportar a saída de qualquer comando |

## Linux e macOS (capítulo 10)

| Comando | O que faz |
|---|---|
| `pwd`, `ls -la`, `cd` | Onde estou, lista arquivos inclusive ocultos, muda de pasta |
| `cp`, `mv`, `rm`, `mkdir`, `rmdir` | Copia, move/renomeia, apaga, cria e remove pastas |
| `cat`, `less`, `head`, `tail -f` | Lê arquivos; acompanha um log enquanto cresce |
| `nano`, `vi` | Edita arquivos de texto |
| `grep padrão arquivo`, `find / -name arquivo` | Procura dentro de arquivos; encontra arquivos |
| `chmod 750 arquivo`, `chown usuário:grupo arquivo` | Muda permissões e proprietário |
| `sudo comando`, `su -` | Executa como administrador (root) |
| `ps aux`, `top`/`htop`, `kill PID` | Processos |
| `df -h`, `du -sh pasta`, `free -h` | Espaço em disco, tamanho de pasta, memória |
| `ip addr`, `ip route`, `ping`, `traceroute`, `dig`, `ss -tuln` | Configuração e testes de rede |
| `apt update && apt upgrade`, `dnf install pacote` | Gerenciamento de pacotes (Debian/Ubuntu, Fedora/RHEL) |
| `systemctl status serviço`, `systemctl restart serviço` | Serviços |
| `journalctl -u serviço`, `dmesg` | Logs; mensagens do kernel e do hardware |
| `man comando` | Páginas de manual |
| macOS: `sw_vers`, `diskutil list`, `networksetup -getinfo Wi-Fi`, `softwareupdate -l` | Versão do macOS, discos, rede, atualizações |

## Básico de equipamentos de rede (capítulo 12)

| Comando (Cisco IOS típico) | O que faz |
|---|---|
| `enable`, `configure terminal` | Modo privilegiado, modo de configuração |
| `show ip interface brief` | Interfaces, endereços e estado |
| `show running-config` | Configuração atual |
| `show mac address-table` | Quais endereços MAC estão em quais portas do switch |
| `ping`, `traceroute` | Testes de conectividade a partir do equipamento |
| `copy running-config startup-config` | Salva a configuração |
