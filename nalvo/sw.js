/* Ruftakt – Service Worker: macht die Website offline nutzbar und installierbar.
   Der Name bleibt fest (die Cookie-Seite nennt ihn). CSS/JS tragen einen Inhalts-Stempel (?v=..., werkzeuge/generator/versionen.py);
   ändert sich etwas, ändert sich diese Datei, und die neue Fassung leert den Speicher beim Installieren und füllt ihn neu. */
const VERSION = 'nalvo-1';
const PRECACHE = [
  "./",
  "ablauf/",
  "agb/",
  "app/",
  "assets/config.js?v=6d304b03",
  "assets/favicon.svg",
  "assets/fonts/archivo-latin-standard-normal.woff2",
  "assets/fonts/geist-mono-latin-wght-normal.woff2",
  "assets/hero-gl.min.js?v=f1145801",
  "assets/home.min.css?v=e8b596d2",
  "assets/icon-192.png",
  "assets/logo.svg",
  "assets/main.min.js?v=de4c796e",
  "assets/motion.min.js?v=a95a7c00",
  "assets/pages.min.css?v=1a167828",
  "assets/style.min.css?v=7d45dcc6",
  "assets/vendor/ScrollTrigger.min.js",
  "assets/vendor/gsap.min.js",
  "assets/vendor/lenis.min.js",
  "barrierefreiheit/",
  "cookies/",
  "datenschutz/",
  "impressum/",
  "leistungen/",
  "manifest.webmanifest",
  "sprechtest/",
  "termin/"
];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.delete(VERSION).then(() => caches.open(VERSION)).then((cache) => cache.addAll(PRECACHE)).then(() => self.skipWaiting()));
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
        // Ohne Verbindung: gespeicherte Seite; sonst Weiterleitung zur Startseite (nicht deren HTML unter fremder Adresse,
        // sonst stimmen die relativen Pfade zu CSS und Bildern nicht)
        .catch(() => caches.match(req, { ignoreSearch: true }).then((hit) => hit || Response.redirect(new URL('./', self.location).href, 302)))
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
