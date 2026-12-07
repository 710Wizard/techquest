# Command Reference {#appC}

The commands technicians use most, grouped by system and task. Chapter numbers show where each is explained in context. Run administrative commands from an elevated prompt (Windows) or with `sudo` (Linux and macOS), and only when you understand what they will do.

## Windows Command Prompt (Chapter 9)

| Command | What it does |
|---|---|
| `help`, `command /?` | Show help for commands |
| `cd`, `dir`, `md`, `rd` | Change directory, list files, make and remove directories |
| `copy`, `xcopy`, `robocopy` | Copy files; robocopy is robust for large or repeated copies (`/mir` mirrors a folder, including deletions) |
| `del`, `move`, `ren` | Delete, move and rename files |
| `cls`, `exit` | Clear the screen, close the prompt |
| `hostname`, `whoami` | Show the computer name and the signed-in user (`whoami /groups` for groups) |
| `ver`, `winver` | Show the Windows version |
| `systeminfo` | OS version, install date, boot time, memory, updates |
| `tasklist`, `taskkill /im name.exe /f` | List processes, end a process |
| `shutdown /r /t 0`, `shutdown /s` | Restart now, shut down |
| `chkdsk C: /f` (`/r`) | Check and repair the file system (and find bad sectors) |
| `sfc /scannow` | Check and repair protected system files |
| `DISM /Online /Cleanup-Image /RestoreHealth` | Repair the Windows component store |
| `format`, `diskpart` | Format a volume; manage disks and partitions (careful) |
| `gpupdate /force`, `gpresult /r` | Apply Group Policy now; show applied policies |
| `net user`, `net localgroup` | Manage local users and groups |
| `net use Z: \\server\share` | Map a network drive (`net use Z: /delete` to remove) |
| `net share`, `net view` | List shares; list computers or shares on the network |
| `bootrec /fixmbr`, `/fixboot`, `/rebuildbcd`; `bcdboot C:\Windows` | Repair boot records and boot files (from WinRE) |
| `powercfg /batteryreport`, `powercfg /energy` | Battery health report; power efficiency report |
| `manage-bde -status` | BitLocker status |
| `winget install`, `winget upgrade --all` | Install and update applications from the command line |

## Windows networking commands (Chapters 9 and 12)

| Command | What it does |
|---|---|
| `ipconfig /all` | Full IP configuration: address, mask, gateway, DNS, DHCP server, MAC |
| `ipconfig /release`, `/renew` | Release and request a DHCP address |
| `ipconfig /flushdns`, `/displaydns` | Clear and show the DNS cache |
| `ping host` (`-t` continuous, `-n 10` count) | Test reachability and latency |
| `tracert host` | Show the route (hops) to a destination |
| `pathping host` | Route plus packet loss at each hop |
| `nslookup name` (`-type=mx`) | Query DNS records |
| `netstat -ano` | Connections and listening ports, with process IDs |
| `arp -a` | IP-to-MAC table of the local network |
| `route print` | Routing table |
| `netsh wlan show interfaces`, `netsh wlan show profiles` | Wi-Fi status and saved networks |
| `netsh winsock reset`, `netsh int ip reset` | Reset the network stack (restart afterward) |
| `w32tm /query /status`, `w32tm /resync` | Check and resync the clock |

## PowerShell (Chapter 9)

| Command | What it does |
|---|---|
| `Get-Help name -Examples`, `Get-Command *word*` | Help and discovery |
| `Get-ChildItem`, `Set-Location`, `Copy-Item`, `Remove-Item` | Files and folders (aliases: `ls`/`dir`, `cd`, `cp`, `rm`) |
| `Get-Process`, `Stop-Process -Name app` | Processes |
| `Get-Service`, `Restart-Service Spooler` | Services |
| `Get-EventLog` / `Get-WinEvent -LogName System -MaxEvents 20` | Event logs |
| `Get-ComputerInfo`, `Get-CimInstance Win32_BIOS` | System and hardware information |
| `Get-PhysicalDisk`, `Get-Volume` | Disk health and volumes |
| `Get-NetIPConfiguration`, `Test-NetConnection host -Port 443` | IP settings; test a specific port |
| `Resolve-DnsName name -Type MX` | DNS lookups |
| `Get-LocalUser`, `New-LocalUser`, `Add-LocalGroupMember` | Local accounts |
| `Get-ADUser name`, `Unlock-ADAccount name` | Active Directory (with the AD module) |
| `Get-ExecutionPolicy`, `Set-ExecutionPolicy RemoteSigned` | Script execution policy |
| `Where-Object`, `Sort-Object`, `Select-Object`, `Export-Csv` | After a pipe (\|): filter, sort, choose properties and export the output of any command |

## Linux and macOS (Chapter 10)

| Command | What it does |
|---|---|
| `pwd`, `ls -la`, `cd` | Where am I, list files including hidden ones, change directory |
| `cp`, `mv`, `rm`, `mkdir`, `rmdir` | Copy, move/rename, delete, create and remove directories |
| `cat`, `less`, `head`, `tail -f` | Read files; follow a log as it grows |
| `nano`, `vi` | Edit text files |
| `grep pattern file`, `find / -name file` | Search inside files; find files |
| `chmod 750 file`, `chown user:group file` | Change permissions and ownership |
| `sudo command`, `su -` | Run as administrator (root) |
| `ps aux`, `top`/`htop`, `kill PID` | Processes |
| `df -h`, `du -sh dir`, `free -h` | Disk space, folder size, memory |
| `ip addr`, `ip route`, `ping`, `traceroute`, `dig`, `ss -tuln` | Network configuration and tests |
| `apt update && apt upgrade`, `dnf install pkg` | Package management (Debian/Ubuntu, Fedora/RHEL) |
| `systemctl status service`, `systemctl restart service` | Services |
| `journalctl -u service`, `dmesg` | Logs; kernel and hardware messages |
| `man command` | Manual pages |
| macOS: `sw_vers`, `diskutil list`, `networksetup -getinfo Wi-Fi`, `softwareupdate -l` | macOS version, disks, network, updates |

## Network device basics (Chapter 12)

| Command (typical Cisco IOS) | What it does |
|---|---|
| `enable`, `configure terminal` | Privileged mode, configuration mode |
| `show ip interface brief` | Interfaces, addresses and status |
| `show running-config` | Current configuration |
| `show mac address-table` | Which MAC addresses are on which switch ports |
| `ping`, `traceroute` | Connectivity tests from the device |
| `copy running-config startup-config` | Save the configuration |
