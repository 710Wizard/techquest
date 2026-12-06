@echo off
rem TechQuest: host the site from this Windows laptop. Double-click to start, close the window to stop.
cd /d "%~dp0techquest-site"
echo.
echo  TechQuest is starting...
echo  On this computer:      http://localhost:8080
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4"') do for /f "tokens=*" %%b in ("%%a") do echo  On your home Wi-Fi:    http://%%b:8080
echo  (If Windows asks about the firewall, allow "Private networks" only.)
echo  Press Ctrl+C or close this window to stop.
echo.
where py >nul 2>nul
if %errorlevel%==0 (
  start "" http://localhost:8080
  py -m http.server 8080
  goto :eof
)
where python >nul 2>nul
if %errorlevel%==0 (
  start "" http://localhost:8080
  python -m http.server 8080
  goto :eof
)
echo  Python is not installed. Get it free at https://www.python.org/downloads/
echo  (tick "Add python.exe to PATH" during install), then double-click this file again.
echo  Or simply double-click techquest-site\TechQuest-offline.html to use TechQuest without a server.
pause
