/* TechQuest service worker: makes the app work offline. Bump VERSION when you publish an update. */
const VERSION = 'techquest-beta-1-5';
const AUDIO = 'techquest-audio-1', BOOKS = 'tq-books-1'; // BOOKS: filled by the app itself (src/v18-next.js)
const CORE = [/*JS*/'./', './index.html', './manifest.webmanifest', './privacy.html', './lab/', './lab/runner.js', './icons/icon-192.png', './icons/icon-512.png', './icons/maskable-512.png', './icons/apple-touch-icon.png', './icons/favicon-32.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION && k !== AUDIO && k !== BOOKS).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const req = e.request; if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Google Fonts: cache as they are used, so they work offline next time
  if (/fonts\.(googleapis|gstatic)\.com$/.test(url.hostname)) {
    e.respondWith(caches.open(VERSION).then(c => c.match(req).then(hit => hit || fetch(req).then(res => { c.put(req, res.clone()); return res; }).catch(() => new Response('', { status: 200, headers: { 'Content-Type': url.hostname.includes('googleapis') ? 'text/css' : 'font/woff2' } })))));
    return;
  }
  if (url.origin !== location.origin) return;
  if (url.pathname.startsWith('/api/') && url.pathname !== '/api/tts') return; // accounts and sync always go to the server
  // Pages: try network first (gets updates), fall back to cache when offline
  if (req.mode === 'navigate') {
    // cache each page under its own address (the app and the /lab/ page are different pages)
    // the app, the /lab/ page and other pages (privacy, offline download) are each cached under their own address
    const isLab = /\/lab\/?(index\.html)?$/.test(url.pathname); const isApp = !isLab && /\/(index\.html)?$/.test(url.pathname);
    const keyUrl = isLab ? './lab/' : isApp ? './index.html' : url.pathname;
    e.respondWith(fetch(req).then(res => { if (res.ok) { const copy = res.clone(); caches.open(VERSION).then(c => c.put(keyUrl, copy)); } return res; }).catch(() => caches.match(keyUrl).then(hit => hit || caches.match('./index.html'))));
    return;
  }
  // Voice clips: keep the ones already heard so they also play offline
  if (url.pathname === '/api/tts') {
    e.respondWith(caches.open(AUDIO).then(c => c.match(req).then(hit => hit || fetch(req).then(res => { if (res.ok) { const copy = res.clone(); c.put(req, copy); } return res; }))));
    return;
  }
  if (url.pathname.endsWith('/book-versions.json')) return; // always the latest list
  if (url.pathname.startsWith('/api/') || url.pathname.endsWith('.mp3')) return; // audio streams straight from the network
  // Book chapters: newest version when online (chapters get revised), saved copy when offline
  if (url.pathname.includes('/book/')) {
    e.respondWith(fetch(req).catch(() => caches.open(BOOKS).then(c => c.match(req)).then(hit => hit || Response.error())));
    return;
  }
  e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(res => { if (res.ok) { const copy = res.clone(); caches.open(VERSION).then(c => c.put(req, copy)); } return res; })));
});
