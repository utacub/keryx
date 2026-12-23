/* UTAC Keryx · service worker. GPL-3.0-or-later.
   The manifest has its own absolute id (/keryx/): with a relative id every app on utacub.github.io shared the id https://utacub.github.io/, so the system mixed up the installed apps.
   Keeps the app working without a connection once it has been opened.
   The page is fetched from the network first, so a new version is used as soon as there is a connection;
   without one, the copy saved here is served. Voice downloads and other sites are not touched.
   0.7.0: the word-prediction dictionaries (lex/<lang>.json) are saved here the first time they are fetched.
   0.7.2: the install step skips the browser's HTTP cache, and each online visit refreshes both saved copies of the page.
   0.8.0: requests to ElevenLabs (api.elevenlabs.io) are another site and are not touched; recordings and prepared audio live in IndexedDB. */
const VERSION = 'keryx-0.8.3';
const CORE = ['./', './index.html', './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png', './icons/maskable-192.png', './icons/maskable-512.png', './icons/apple-touch-icon.png', './icons/tutorial.jpg', './icons/tutorial-es.jpg'];

self.addEventListener('install', event => {
  event.waitUntil(caches.open(VERSION).then(cache => cache.addAll(CORE.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', event => {
  event.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('keryx-') && k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (req.mode === 'navigate') {
    event.respondWith(fetch(req).then(res => {
      const isApp = url.pathname.endsWith('/') || url.pathname.endsWith('/index.html');
      if (res.ok && isApp) { const a = res.clone(), b = res.clone(); caches.open(VERSION).then(c => Promise.all([c.put('./index.html', a), c.put('./', b)])); }
      return res;
    }).catch(() => caches.match(req, { ignoreSearch: true }).then(hit => hit || caches.match('./index.html'))));
    return;
  }
  if (url.pathname.includes('/lex/')) {
    event.respondWith(caches.match(req, { ignoreSearch: true }).then(hit => hit || fetch(req).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(VERSION).then(c => c.put(req, copy)); }
      return res;
    })));
    return;
  }
  event.respondWith(caches.match(req, { ignoreSearch: true }).then(hit => hit || fetch(req)));
});
