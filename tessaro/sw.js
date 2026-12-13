/* Tessaro – Service Worker: macht die Website offline nutzbar und installierbar.
   Nach Änderungen an der Website VERSION erhöhen, damit alle Geräte die neuen Dateien laden. */
const VERSION = 'tessaro-1';
const PRECACHE = [
  "./",
  "agb/",
  "app/",
  "assets/apple-touch-icon.png",
  "assets/favicon.svg",
  "assets/fonts/bricolage-grotesque-latin-opsz-normal.woff2",
  "assets/fonts/fraunces-latin-wght-italic.woff2",
  "assets/fonts/fraunces-latin-wght-normal.woff2",
  "assets/fonts/instrument-sans-latin-wght-normal.woff2",
  "assets/fonts/inter-latin-wght-normal.woff2",
  "assets/fonts/space-grotesk-latin-wght-normal.woff2",
  "assets/icon-192.png",
  "assets/icon-512.png",
  "assets/icon-maskable-512.png",
  "assets/logo.svg",
  "assets/main.js",
  "assets/particles.js",
  "assets/style.css",
  "barrierefreiheit/",
  "cookies/",
  "datenschutz/",
  "impressum/",
  "kontakt/",
  "leistungen/",
  "manifest.webmanifest",
  "pakete/",
  "portfolio/",
  "ueber-uns/"
];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(VERSION).then((cache) => cache.addAll(PRECACHE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  // Buchung und Formular immer live, nie aus dem Speicher
  if (url.pathname.includes('/api/') || url.pathname.endsWith('.php')) return;

  if (req.mode === 'navigate') {
    // Seiten: zuerst aus dem Netz (immer aktuell), ohne Verbindung aus dem Speicher
    event.respondWith(
      fetch(req)
        .then((res) => {
          if (res.ok) { const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); }
          return res;
        })
        .catch(() => caches.match(req, { ignoreSearch: true }).then((hit) => hit || caches.match(new URL('./', self.location).href)))
    );
    return;
  }

  // Dateien (CSS, JS, Schriften, Bilder): sofort aus dem Speicher, im Hintergrund aktualisieren
  event.respondWith(
    caches.match(req).then((hit) => {
      const net = fetch(req).then((res) => {
        if (res.ok) { const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); }
        return res;
      }).catch(() => hit);
      return hit || net;
    })
  );
});
