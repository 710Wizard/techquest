# How to publish TechQuest for free

Everything in the `techquest-site` folder is ready to upload. It's a **Progressive Web App (PWA)**: a website that people can install like an app, with its own icon, and that works **offline** after the first visit. No server, database or coding needed.

## What's in the folder

| File | What it is |
|---|---|
| `index.html` | The app |
| `manifest.webmanifest`, `icons/` | Makes it installable with an app icon |
| `sw.js` | Makes it work offline |
| `privacy.html` | Privacy policy in EN / PT / ES (add your contact email first!) |
| `TechQuest-offline.html` | One-file version people can download and double-click, even with no internet (great for school computers and USB sticks) |
| `.nojekyll` | Small helper file for GitHub Pages (leave it in) |

**Contact email:** set the `CONTACT` constant in `src/v9-backup.js` and replace the `[contact email]` placeholders in `privacy.html` and in the app's Report a problem / Email these notes buttons (`src/v9-backup.js`, `CONTACT`).

---

## Option A: GitHub Pages (free, easiest)

Your link will look like `https://YOUR-USERNAME.github.io/techquest/`.

1. Create a free account at **github.com**.
2. Click **+** (top right) → **New repository**. Name it `techquest`, choose **Public**, click **Create repository**.
3. On the new page, click **uploading an existing file**.
4. Open the `techquest-site` folder on your computer, select **everything inside it** (including the `icons` folder), and drag it into the browser. Click **Commit changes**.
   - Tip: `.nojekyll` is a hidden file. On Mac press `Cmd+Shift+.` in Finder to see it; on Windows turn on *View → Hidden items*. If it doesn't upload, the site still works.
5. Go to **Settings** → **Pages**. Under *Build and deployment*, set **Source: Deploy from a branch**, **Branch: main**, folder **/ (root)**, then **Save**.
6. Wait 1–2 minutes and refresh. Your link appears at the top of the Pages screen. Done! 🎉

**Limits:** GitHub Pages has a soft limit of 100 GB of traffic per month. At about 0.5 MB per visit, that's roughly 200,000 visits a month, and returning users load from their offline copy.

## Option B: Cloudflare Pages (free, unlimited traffic)

Your link will look like `https://techquest.pages.dev`.

1. Create a free account at **dash.cloudflare.com** (no credit card needed).
2. Go to **Workers & Pages** → **Create** → **Pages** → **Upload assets** (also called *Direct Upload*). The menu names change sometimes; look for the option to upload files.
3. Name the project `techquest`, then drag in the **contents** of `techquest-site`. Click **Deploy**.

Cloudflare's free plan has no bandwidth cap, so it's the best choice if lots of schools use it.

## Option C: itch.io (free, also lists it in a catalog)

1. Make a free account at **itch.io** → **Upload new project**.
2. **Kind of project:** HTML. **Pricing:** *No payments*.
3. Zip the contents of `techquest-site` and upload the zip. Tick **This file will be played in the browser**.
4. You can also upload `TechQuest-offline.html` as a separate downloadable file.

Note: on itch.io the app runs inside an embedded frame, so the install button and offline mode may not work there. Use it as an extra place to be found, and link to your GitHub or Cloudflare site.

You can use all three at once.

---

## How people "download" it for free

Share your link. From there:

- **iPhone / iPad (Safari):** Share button ⬆️ → **Add to Home Screen**
- **Android (Chrome):** menu ⋮ → **Install app** (or the install banner)
- **Windows / Mac / Chromebook (Chrome or Edge):** click the install icon in the address bar, or the green **📲 Install app** button inside TechQuest
- **No internet / locked-down school PCs:** click **⬇️ Download offline version** at the bottom of the home page, then double-click the file

Every install is free for you and for them. Progress saves on each person's own device.

## Free app stores (optional, later)

| Store | Cost | How |
|---|---|---|
| **Microsoft Store** (Windows) | Free for individual developers | Go to **pwabuilder.com**, paste your site link, and download the Windows package, then submit it in Microsoft Partner Center |
| **Android without Google Play** | Free | PWABuilder can also make an Android package (APK) that you can post on GitHub Releases. Users must allow "install unknown apps", so the PWA install is usually easier |
| **Google Play** | $25 one time (not free) | PWABuilder → Android package → Play Console. New personal accounts must run a 14-day closed test with 12 testers |
| **Apple App Store** | $99 per year (not free) | Needs a Mac and Xcode. For free, iPhone and iPad users can use **Add to Home Screen** instead |

## Publishing an update

1. Replace `index.html` (and `TechQuest-offline.html`) with the new versions.
2. Open `sw.js` and change `techquest-v1` to `techquest-v2` (then v3, and so on) so installed copies pick up the update.
3. Upload again the same way.

## Optional: your own web address

A custom domain (like `techquest.org`) costs about $10–15 a year. It's not required: the free `github.io` or `pages.dev` address works fine. Both GitHub Pages and Cloudflare Pages let you connect a domain later for free.
