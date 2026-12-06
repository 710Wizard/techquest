#!/bin/sh
# TechQuest: host the site from this Mac. Double-click to start (first time: right-click > Open). Close the window to stop.
cd "$(dirname "$0")/techquest-site" || exit 1
PORT=8080
IP=$(ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null)
echo ""
echo "  TechQuest is running"
echo "  On this computer:   http://localhost:$PORT"
[ -n "$IP" ] && echo "  On your home Wi-Fi: http://$IP:$PORT"
echo "  Press Ctrl+C or close this window to stop."
echo ""
if ! command -v python3 >/dev/null 2>&1; then
  echo "  python3 is missing. macOS will offer to install the free Command Line Tools: click Install, then run this again."
  echo "  Or just double-click techquest-site/TechQuest-offline.html."
  python3 --version
  exit 1
fi
( sleep 1; open "http://localhost:$PORT" ) &
exec python3 -m http.server "$PORT"
