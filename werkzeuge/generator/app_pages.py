# Erzeugt je Website: Seite /app/, manifest.webmanifest, sw.js (Offline-Cache) und hängt das App-CSS an.
import json, os, glob, importlib

SITES = {
    'nalvo': dict(
        name='Nalvo – KI-Telefonie für Immobilienmakler', short='Nalvo',
        desc='KI-Telefonie und E-Mail-Automatisierung für Immobilienmakler: Leistungen, Ablauf, Sprechtest und Beratungstermin.',
        bg='#F4F5F1', theme='#F4F5F1',
        shortcuts=[('Beratungstermin buchen', 'termin/'), ('Sprechtest', 'sprechtest/')],
        kicker='',
        lead='Legen Sie Nalvo auf den Home-Bildschirm Ihres Smartphones. Die Website startet dann wie eine App: mit eigenem Symbol, ohne Browserleiste und auch ohne Internet.',
        offline='Leistungen, Ablauf, Fragen und Rechtstexte sind auch ohne Internet abrufbar. Für die Terminbuchung braucht die App eine Verbindung.',
        cta=('Beratungstermin buchen', 'termin/'),
    ),
    'tessaro': dict(
        name='Tessaro – Websites, die wirken', short='Tessaro',
        desc='Webdesign-Agentur Tessaro: Leistungen, Pakete, Design-Stile und Erstgespräch.',
        bg='#FFFFFF', theme='#FFFFFF',
        shortcuts=[('Erstgespräch anfragen', 'kontakt/'), ('Pakete', 'pakete/')],
        kicker='',
        lead='Legen Sie Tessaro auf den Home-Bildschirm Ihres Smartphones. Die Website startet dann wie eine App: mit eigenem Symbol, ohne Browserleiste und auch ohne Internet.',
        offline='Leistungen, Pakete, Design-Stile und Rechtstexte sind auch ohne Internet abrufbar. Für eine Anfrage braucht die App eine Verbindung.',
        cta=('Erstgespräch anfragen', 'kontakt/'),
    ),
}

SHARE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M8 7l4-4 4 4"/><path d="M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/></svg>'
PLUS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 8v8M8 12h8"/></svg>'
DOTS = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/></svg>'
DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5"/><path d="M5 20h14"/></svg>'


def app_main(site, c, checks):
    phone_apps = ''.join('<i></i>' for _ in range(19))
    return f'''    <section class="page-hero" aria-labelledby="t">
      <div class="wrap pwa-hero">
        <div>
          {c['kicker']}
          <h1 id="t" data-enter style="--e:1">{c['short']} als App auf Ihrem Smartphone</h1>
          <p class="lead" data-enter style="--e:2">{c['lead']}</p>
          <div class="pwa-install" data-enter style="--e:3">
            <button class="btn" id="install-btn" type="button" hidden>{DL}App installieren</button>
            <p class="pwa-status" id="install-status" role="status" aria-live="polite"></p>
          </div>
        </div>
        <div class="pwa-phone" aria-hidden="true" data-enter style="--e:2">
          <div class="pwa-screen">
            <div class="pwa-time">9:41</div>
            <div class="pwa-grid">{phone_apps[:4 * 7]}<span class="pwa-icon"><img src="../assets/icon-192.png" alt="" width="64" height="64"><b>{c['short']}</b></span>{phone_apps[4 * 7:]}</div>
            <div class="pwa-dock"><i></i><i></i><i></i><i></i></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section flush" aria-labelledby="anleitung-title">
      <div class="wrap">
        <h2 id="anleitung-title" class="sr-only">So installieren Sie die App</h2>
        <div class="pwa-steps">
          <article class="panel pwa-os" id="iphone">
            <h3>iPhone und iPad</h3>
            <p class="pwa-note">in Safari</p>
            <ol>
              <li><span class="pwa-ic">{SHARE}</span><span>Tippen Sie unten in der Leiste auf <b>Teilen</b>.</span></li>
              <li><span class="pwa-ic">{PLUS}</span><span>Wählen Sie <b>Zum Home-Bildschirm</b>. Eventuell müssen Sie dafür in der Liste nach unten wischen.</span></li>
              <li><span class="pwa-ic pwa-ic-logo"><img src="../assets/icon-192.png" alt="" width="28" height="28"></span><span>Tippen Sie auf <b>Hinzufügen</b>. {c['short']} liegt jetzt als Symbol auf Ihrem Home-Bildschirm.</span></li>
            </ol>
          </article>
          <article class="panel pwa-os" id="android">
            <h3>Android</h3>
            <p class="pwa-note">in Chrome, Edge oder Samsung Internet</p>
            <ol>
              <li><span class="pwa-ic">{DL}</span><span>Tippen Sie oben auf dieser Seite auf <b>App installieren</b>, sobald der Button erscheint.</span></li>
              <li><span class="pwa-ic">{DOTS}</span><span>Kein Button zu sehen? Öffnen Sie das Browser-Menü (drei Punkte) und wählen Sie <b>App installieren</b> oder <b>Zum Startbildschirm hinzufügen</b>.</span></li>
              <li><span class="pwa-ic pwa-ic-logo"><img src="../assets/icon-192.png" alt="" width="28" height="28"></span><span>Bestätigen Sie mit <b>Installieren</b>. Die App erscheint auf dem Startbildschirm und in der App-Übersicht.</span></li>
            </ol>
          </article>
          <article class="panel pwa-os">
            <h3>Was die App kann</h3>
            {checks(['Startet vom Home-Bildschirm, ohne Browserleiste', c['offline'], 'Aktualisiert sich automatisch, wenn sich die Website ändert', 'Keine Anmeldung, kein Tracking, keine zusätzlichen Berechtigungen', 'Entfernen wie jede andere App: Symbol gedrückt halten und löschen'])}
          </article>
        </div>
        <p class="pwa-more"><a class="btn ghost" href="../{c['cta'][1]}">{c['cta'][0]}</a></p>
      </div>
    </section>'''


CSS = '''
/* ---------- App-Seite (pwa-) ---------- */
.pwa-hero { display: grid; grid-template-columns: 1.3fr 1fr; gap: clamp(32px, 6vw, 96px); align-items: center; }
.pwa-install { margin-top: 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 20px; }
.pwa-install .btn svg { width: 20px; height: 20px; }
.pwa-status { color: var(--muted); font-size: 15.5px; max-width: 460px; }
.pwa-status:empty { display: none; }
.pwa-phone { justify-self: center; width: min(300px, 78vw); aspect-ratio: 9 / 19; border-radius: 46px; padding: 12px; background: #0B1220; box-shadow: 0 30px 60px -24px rgba(11, 18, 32, .55), inset 0 0 0 2px rgba(255, 255, 255, .08); }
.pwa-screen { position: relative; height: 100%; border-radius: 36px; overflow: hidden; padding: 44px 20px 0; background: linear-gradient(160deg, #24324A, #101827 70%); display: flex; flex-direction: column; }
.pwa-time { position: absolute; top: 14px; left: 30px; color: #fff; font-size: 13px; font-weight: 600; }
.pwa-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px 14px; }
.pwa-grid i, .pwa-dock i { display: block; aspect-ratio: 1; border-radius: 22%; background: rgba(255, 255, 255, .14); }
.pwa-icon { display: grid; justify-items: center; gap: 6px; }
.pwa-icon img { width: 100%; height: auto; border-radius: 22%; box-shadow: 0 0 0 3px rgba(255, 255, 255, .9), 0 8px 18px rgba(0, 0, 0, .35); }
.pwa-icon b { color: #fff; font-size: 11px; font-weight: 600; line-height: 1; }
.pwa-dock { margin: auto -8px 12px; padding: 12px; border-radius: 28px; background: rgba(255, 255, 255, .12); display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; }
.pwa-steps { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; align-items: start; }
.pwa-os h3 { font-size: 22px; }
.pwa-note { margin-top: 4px; color: var(--muted); font-size: 15px; }
.pwa-os ol { list-style: none; padding: 0; margin: 22px 0 0; display: grid; gap: 16px; }
.pwa-os ol li { display: grid; grid-template-columns: 40px minmax(0, 1fr); gap: 14px; align-items: start; font-size: 16px; }
.pwa-ic { width: 40px; height: 40px; border-radius: 12px; display: grid; place-items: center; background: var(--accent-soft); color: var(--accent-ink); }
.pwa-ic svg { width: 20px; height: 20px; }
.pwa-ic-logo { background: none; }
.pwa-ic-logo img { width: 32px; height: 32px; border-radius: 8px; }
.pwa-os .checks { margin-top: 20px; }
.pwa-os .checks li { font-size: 16px; }
.pwa-more { margin-top: 40px; }
@media (max-width: 1023px) {
  .pwa-hero { grid-template-columns: 1fr; }
  .pwa-phone { justify-self: start; width: min(260px, 70vw); }
  .pwa-steps { grid-template-columns: 1fr; }
}
@media (max-width: 640px) {
  .pwa-phone { width: 210px; border-radius: 36px; padding: 9px; }
  .pwa-screen { border-radius: 28px; padding: 36px 14px 0; }
  .pwa-grid { gap: 12px 10px; }
  .pwa-dock { gap: 10px; padding: 9px; border-radius: 22px; }
  .pwa-install .btn, .pwa-more .btn { width: 100%; justify-content: center; }
}
'''

SW = '''/* {brand} – Service Worker: macht die Website offline nutzbar und installierbar.
   Nach Änderungen an der Website VERSION erhöhen, damit alle Geräte die neuen Dateien laden. */
const VERSION = '{brand_l}-1';
const PRECACHE = {precache};

self.addEventListener('install', (event) => {{
  event.waitUntil(caches.open(VERSION).then((cache) => cache.addAll(PRECACHE)).then(() => self.skipWaiting()));
}});

self.addEventListener('activate', (event) => {{
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
}});

self.addEventListener('fetch', (event) => {{
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  // Buchung und Formular immer live, nie aus dem Speicher
  if (url.pathname.includes('/api/') || url.pathname.endsWith('.php')) return;

  if (req.mode === 'navigate') {{
    // Seiten: zuerst aus dem Netz (immer aktuell), ohne Verbindung aus dem Speicher
    event.respondWith(
      fetch(req)
        .then((res) => {{
          if (res.ok) {{ const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); }}
          return res;
        }})
        .catch(() => caches.match(req, {{ ignoreSearch: true }}).then((hit) => hit || caches.match(new URL('./', self.location).href)))
    );
    return;
  }}

  // Dateien (CSS, JS, Schriften, Bilder): sofort aus dem Speicher, im Hintergrund aktualisieren
  event.respondWith(
    caches.match(req).then((hit) => {{
      const net = fetch(req).then((res) => {{
        if (res.ok) {{ const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); }}
        return res;
      }}).catch(() => hit);
      return hit || net;
    }})
  );
}});
'''


def build(site):
    c = SITES[site]
    shell = importlib.import_module(f'{site}_shell')
    pages = importlib.import_module(f'{site}_pages')
    shell.page('app', f'{c["short"]} als App installieren',
               f'{c["short"]} auf dem Home-Bildschirm von iPhone und Android: so installieren Sie die Website als App, auch offline nutzbar.',
               app_main(site, c, pages.checks))
    out = shell.OUT
    manifest = {
        'id': './', 'name': c['name'], 'short_name': c['short'], 'description': c['desc'],
        'lang': 'de', 'dir': 'ltr', 'start_url': './', 'scope': './', 'display': 'standalone',
        'orientation': 'any', 'background_color': c['bg'], 'theme_color': c['theme'],
        'icons': [
            {'src': 'assets/icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
            {'src': 'assets/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
            {'src': 'assets/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
        ],
        'screenshots': [
            {'src': 'assets/screenshot-narrow.png', 'sizes': '780x1688', 'type': 'image/png', 'form_factor': 'narrow', 'label': c['short'] + ' auf dem Smartphone'},
            {'src': 'assets/screenshot-wide.png', 'sizes': '1440x900', 'type': 'image/png', 'form_factor': 'wide', 'label': c['short'] + ' auf dem Desktop'},
        ],
        'shortcuts': [{'name': n, 'url': u, 'icons': [{'src': 'assets/icon-192.png', 'sizes': '192x192'}]} for n, u in c['shortcuts']],
    }
    with open(os.path.join(out, 'manifest.webmanifest'), 'w') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    files = []
    for p in sorted(glob.glob(out + '/**/*', recursive=True)):
        rel = os.path.relpath(p, out)
        if not os.path.isfile(p) or rel.startswith(('api', 'stats')) or rel.endswith(('.php', '.md', '.txt', '.xml', '.htaccess')) or 'screenshot' in rel or 'og-image' in rel or rel == 'sw.js':
            continue
        # Nur das Nötige vorab speichern; Rechtstexte, große Symbole, Fotos und die Schrift der Stil-Vorschauen lädt der Service Worker bei Bedarf
        if rel.split('/')[0] in ('impressum', 'datenschutz', 'agb', 'cookies', 'barrierefreiheit') or any(k in rel for k in ('fraunces', 'icon-512', 'icon-maskable', 'apple-touch', 'OFL')) or rel.endswith(('.jpg', '.jpeg', '.webp', '.avif')):
            continue
        if rel.endswith('index.html'):
            rel = rel[:-len('index.html')] or './'
        files.append(rel)
    files = sorted(set(files), key=lambda r: (r != './', r))
    with open(os.path.join(out, 'sw.js'), 'w') as f:
        f.write(SW.format(brand=c['short'], brand_l=site, precache=json.dumps(files, indent=2)))
    css = os.path.join(out, 'assets/style.css')
    s = open(css).read()
    if '/* ---------- App-Seite (pwa-)' not in s:
        i = s.index('/* Lange Wörter')
        s = s[:i] + CSS.lstrip('\n') + '\n' + s[i:]
        open(css, 'w').write(s)


if __name__ == '__main__':
    for site in SITES:
        build(site)
    print('ok')
