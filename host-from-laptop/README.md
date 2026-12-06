# Host TechQuest from your laptop

1. Put this folder anywhere (it contains `techquest-site` with the app).
2. Double-click the file for your computer:
   - **Windows:** `start-server-windows.bat` (needs free Python from python.org; tick "Add to PATH")
   - **Mac:** `start-server-mac.command` (first time: right-click › Open)
   - **Linux:** run `sh start-server-linux.sh`
3. Your browser opens **http://localhost:8080**. Others on the **same Wi-Fi** use the "home Wi-Fi" address the window shows (like `http://192.168.1.23:8080`).

**Good to know**
- The site is only online while your laptop is on, awake and the window is open.
- Installing as an app and offline mode need `localhost` or `https://`. On the plain `http://192.168…` address TechQuest works, but can't be installed.
- Allow the firewall prompt for **Private networks only**, never Public.

## Let people outside your home use it (free)

Use a free **Cloudflare Quick Tunnel** (no account needed, good for testing and demos):

1. Install `cloudflared` (free): https://github.com/cloudflare/cloudflared/releases (Windows: `winget install Cloudflare.cloudflared`, Mac: `brew install cloudflared`)
2. Start the server above, then in a second terminal run:
   ```
   cloudflared tunnel --url http://localhost:8080
   ```
3. It prints a link like `https://random-words.trycloudflare.com`. Share it. It works with HTTPS, so people can even install the app. The link changes every time and stops when you close it.

For a permanent public site that stays up when your laptop is off, use the free GitHub Pages setup in the main README (recommended). Keep editing on your laptop, then upload: GitHub serves the public copy.

## No server at all

Double-click `techquest-site/TechQuest-offline.html`. It runs in any browser with no internet, which is perfect for school PCs or a USB stick.
