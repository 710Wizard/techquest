# Referencia de comandos {#appC}

Los comandos que más usan los técnicos, agrupados por sistema y tarea. Los números de capítulo indican dónde se explica cada uno en contexto. Ejecuta los comandos administrativos en un símbolo del sistema elevado (Windows) o con `sudo` (Linux y macOS), y solo cuando entiendas lo que van a hacer.

## Símbolo del sistema de Windows (capítulo 9)

| Comando | Qué hace |
|---|---|
| `help`, `comando /?` | Muestra la ayuda de los comandos |
| `cd`, `dir`, `md`, `rd` | Cambia de carpeta, lista archivos, crea y elimina carpetas |
| `copy`, `xcopy`, `robocopy` | Copia archivos; robocopy es robusto para copias grandes o repetidas (`/mir` refleja una carpeta, incluidos los borrados) |
| `del`, `move`, `ren` | Borra, mueve y renombra archivos |
| `cls`, `exit` | Limpia la pantalla, cierra el símbolo del sistema |
| `hostname`, `whoami` | Muestra el nombre del equipo y el usuario con sesión iniciada (`whoami /groups` para los grupos) |
| `ver`, `winver` | Muestra la versión de Windows |
| `systeminfo` | Versión del sistema, fecha de instalación, hora de arranque, memoria, actualizaciones |
| `tasklist`, `taskkill /im nombre.exe /f` | Lista procesos, finaliza un proceso |
| `shutdown /r /t 0`, `shutdown /s` | Reinicia ahora, apaga |
| `chkdsk C: /f` (`/r`) | Revisa y repara el sistema de archivos (y busca sectores defectuosos) |
| `sfc /scannow` | Revisa y repara los archivos protegidos del sistema |
| `DISM /Online /Cleanup-Image /RestoreHealth` | Repara el almacén de componentes de Windows |
| `format`, `diskpart` | Formatea un volumen; gestiona discos y particiones (con cuidado) |
| `gpupdate /force`, `gpresult /r` | Aplica ya las directivas de grupo; muestra las directivas aplicadas |
| `net user`, `net localgroup` | Gestiona usuarios y grupos locales |
| `net use Z: \\servidor\recurso` | Asigna una unidad de red (`net use Z: /delete` para quitarla) |
| `net share`, `net view` | Lista recursos compartidos; lista equipos o recursos de la red |
| `bootrec /fixmbr`, `/fixboot`, `/rebuildbcd`; `bcdboot C:\Windows` | Repara los registros y archivos de arranque (desde WinRE) |
| `powercfg /batteryreport`, `powercfg /energy` | Informe de salud de la batería; informe de eficiencia energética |
| `manage-bde -status` | Estado de BitLocker |
| `winget install`, `winget upgrade --all` | Instala y actualiza aplicaciones desde la línea de comandos |

## Comandos de red de Windows (capítulos 9 y 12)

| Comando | Qué hace |
|---|---|
| `ipconfig /all` | Configuración IP completa: dirección, máscara, puerta de enlace, DNS, servidor DHCP, MAC |
| `ipconfig /release`, `/renew` | Libera y solicita una dirección DHCP |
| `ipconfig /flushdns`, `/displaydns` | Vacía y muestra la caché DNS |
| `ping host` (`-t` continuo, `-n 10` número) | Comprueba alcance y latencia |
| `tracert host` | Muestra la ruta (saltos) hasta un destino |
| `pathping host` | Ruta más pérdida de paquetes en cada salto |
| `nslookup nombre` (`-type=mx`) | Consulta registros DNS |
| `netstat -ano` | Conexiones y puertos a la escucha, con los ID de proceso |
| `arp -a` | Tabla IP-MAC de la red local |
| `route print` | Tabla de enrutamiento |
| `netsh wlan show interfaces`, `netsh wlan show profiles` | Estado de la wifi y redes guardadas |
| `netsh winsock reset`, `netsh int ip reset` | Restablece la pila de red (reinicia después) |
| `w32tm /query /status`, `w32tm /resync` | Comprueba y vuelve a sincronizar el reloj |

## PowerShell (capítulo 9)

| Comando | Qué hace |
|---|---|
| `Get-Help nombre -Examples`, `Get-Command *palabra*` | Ayuda y descubrimiento |
| `Get-ChildItem`, `Set-Location`, `Copy-Item`, `Remove-Item` | Archivos y carpetas (alias: `ls`/`dir`, `cd`, `cp`, `rm`) |
| `Get-Process`, `Stop-Process -Name app` | Procesos |
| `Get-Service`, `Restart-Service Spooler` | Servicios |
| `Get-WinEvent -LogName System -MaxEvents 20` | Registros de eventos |
| `Get-ComputerInfo`, `Get-CimInstance Win32_BIOS` | Información del sistema y del hardware |
| `Get-PhysicalDisk`, `Get-Volume` | Salud de los discos y volúmenes |
| `Get-NetIPConfiguration`, `Test-NetConnection host -Port 443` | Configuración IP; prueba un puerto concreto |
| `Resolve-DnsName nombre -Type MX` | Consultas DNS |
| `Get-LocalUser`, `New-LocalUser`, `Add-LocalGroupMember` | Cuentas locales |
| `Get-ADUser nombre`, `Unlock-ADAccount nombre` | Active Directory (con el módulo de AD) |
| `Get-ExecutionPolicy`, `Set-ExecutionPolicy RemoteSigned` | Directiva de ejecución de scripts |
| `Where-Object`, `Sort-Object`, `Select-Object`, `Export-Csv` | Tras una barra vertical (\|): filtrar, ordenar, elegir propiedades y exportar la salida de cualquier comando |

## Linux y macOS (capítulo 10)

| Comando | Qué hace |
|---|---|
| `pwd`, `ls -la`, `cd` | Dónde estoy, lista archivos incluidos los ocultos, cambia de carpeta |
| `cp`, `mv`, `rm`, `mkdir`, `rmdir` | Copia, mueve/renombra, borra, crea y elimina carpetas |
| `cat`, `less`, `head`, `tail -f` | Lee archivos; sigue un registro mientras crece |
| `nano`, `vi` | Edita archivos de texto |
| `grep patrón archivo`, `find / -name archivo` | Busca dentro de archivos; encuentra archivos |
| `chmod 750 archivo`, `chown usuario:grupo archivo` | Cambia permisos y propietario |
| `sudo comando`, `su -` | Ejecuta como administrador (root) |
| `ps aux`, `top`/`htop`, `kill PID` | Procesos |
| `df -h`, `du -sh carpeta`, `free -h` | Espacio en disco, tamaño de carpeta, memoria |
| `ip addr`, `ip route`, `ping`, `traceroute`, `dig`, `ss -tuln` | Configuración y pruebas de red |
| `apt update && apt upgrade`, `dnf install paquete` | Gestión de paquetes (Debian/Ubuntu, Fedora/RHEL) |
| `systemctl status servicio`, `systemctl restart servicio` | Servicios |
| `journalctl -u servicio`, `dmesg` | Registros; mensajes del núcleo y del hardware |
| `man comando` | Páginas del manual |
| macOS: `sw_vers`, `diskutil list`, `networksetup -getinfo Wi-Fi`, `softwareupdate -l` | Versión de macOS, discos, red, actualizaciones |

## Lo básico de los equipos de red (capítulo 12)

| Comando (Cisco IOS típico) | Qué hace |
|---|---|
| `enable`, `configure terminal` | Modo privilegiado, modo de configuración |
| `show ip interface brief` | Interfaces, direcciones y estado |
| `show running-config` | Configuración actual |
| `show mac address-table` | Qué direcciones MAC están en qué puertos del switch |
| `ping`, `traceroute` | Pruebas de conectividad desde el equipo |
| `copy running-config startup-config` | Guarda la configuración |
