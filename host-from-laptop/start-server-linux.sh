#!/bin/sh
# TechQuest: host the site from this Linux computer.  Run:  sh start-server-linux.sh   (Ctrl+C to stop)
cd "$(dirname "$0")/techquest-site" || exit 1
PORT=8080
IP=$(hostname -I 2>/dev/null | awk '{print $1}')
echo ""
echo "  TechQuest is running"
echo "  On this computer:   http://localhost:$PORT"
[ -n "$IP" ] && echo "  On your home Wi-Fi: http://$IP:$PORT"
echo "  Press Ctrl+C to stop."
echo ""
command -v python3 >/dev/null 2>&1 || { echo "Install python3 first, e.g.: sudo apt install python3"; exit 1; }
( sleep 1; xdg-open "http://localhost:$PORT" >/dev/null 2>&1 ) &
exec python3 -m http.server "$PORT"
