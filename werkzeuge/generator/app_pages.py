# Erzeugt je Website: Seite /app/, manifest.webmanifest, sw.js (Offline-Cache). CSS der App-Seite: Ruftakt nalvo/assets/pages.css,
# Tessaro tessaro/assets/style.css (jeweils Abschnitt „App-Seite (pwa-)“).
import json, os, glob, importlib

SITES = {
    'nalvo': dict(
        name='Ruftakt – KI-Telefonie für Immobilienmakler', short='Ruftakt',
        desc='KI-Telefonie und E-Mail-Automatisierung für Immobilienmakler: Leistungen, Ablauf, Sprechtest und Beratungstermin.',
        bg='#F4F5F1', theme='#F4F5F1',
        shortcuts=[('Beratungstermin buchen', 'termin/'), ('Sprechtest', 'sprechtest/')],
        kicker='',
        lead='Legen Sie Ruftakt auf den Home-Bildschirm Ihres Smartphones. Die Website startet dann wie eine App: mit eigenem Symbol, ohne Browserleiste und auch ohne Internet.',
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


# Handy-Attrappe: stilisierter Startbildschirm. Eigene Marke als Hintergrund (Farben und Formen des Logos), fremde Apps nur als
# unscharfe Glasflächen ohne Symbol oder Namen; das eigene Symbol liegt auf dem nächsten freien Platz, wie nach dem Hinzufügen.
WALL = {
    # Ruftakt: Abendbüro in Navy, die drei Schallbögen des Logos in Teal, warmes Lampenlicht oben rechts
    'nalvo': '<svg class="pwa-wall" viewBox="0 0 100 210" preserveAspectRatio="xMidYMid slice" focusable="false">'
             '<defs><radialGradient id="pw-lamp" cx="88%" cy="8%" r="60%"><stop offset="0" stop-color="#F2C38B" stop-opacity=".34"/>'
             '<stop offset="1" stop-color="#F2C38B" stop-opacity="0"/></radialGradient></defs>'
             '<rect width="100" height="210" fill="url(#pw-lamp)"/>'
             '<g fill="none" stroke="#2DD4BF" stroke-width="3" stroke-linecap="round"><path d="M-4 150 A28 28 0 0 1 -4 206" opacity=".42"/>'
             '<path d="M-4 122 A56 56 0 0 1 -4 234" opacity=".24"/>'
             '<path d="M-4 94 A84 84 0 0 1 -4 262" opacity=".12"/></g></svg>',
    # Tessaro: die neun Steine des Logos, groß und schräg angeschnitten, auf der dunklen Studio-Bühne
    'tessaro': '<svg class="pwa-wall" viewBox="0 0 100 210" preserveAspectRatio="xMidYMid slice" focusable="false">'
               '<g transform="translate(20 126) rotate(-12)">'
               '<rect x="0" y="0" width="20" height="20" rx="4" fill="#3355FF" opacity=".4"/><rect x="26" y="0" width="20" height="20" rx="4" fill="#3355FF" opacity=".4"/><rect x="52" y="0" width="20" height="20" rx="4" fill="#FF8A3D" opacity=".62"/>'
               '<rect x="0" y="26" width="20" height="20" rx="4" fill="#E2E6EE" opacity=".1"/><rect x="26" y="26" width="20" height="20" rx="4" fill="#3355FF" opacity=".4"/><rect x="52" y="26" width="20" height="20" rx="4" fill="#E2E6EE" opacity=".1"/>'
               '<rect x="0" y="52" width="20" height="20" rx="4" fill="#E2E6EE" opacity=".1"/><rect x="26" y="52" width="20" height="20" rx="4" fill="#3355FF" opacity=".4"/><rect x="52" y="52" width="20" height="20" rx="4" fill="#E2E6EE" opacity=".1"/>'
               '</g></svg>',
}
SIGNAL = '<svg viewBox="0 0 18 12" fill="currentColor" focusable="false"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>'
BATTERY = '<svg viewBox="0 0 27 12" fill="currentColor" focusable="false"><rect x=".6" y=".6" width="22.8" height="10.8" rx="3" fill="none" stroke="currentColor" stroke-width="1.2" opacity=".4"/><rect x="2.4" y="2.4" width="15" height="7.2" rx="1.6"/><rect x="24.6" y="4" width="1.8" height="4" rx=".9" opacity=".4"/></svg>'


def phone(site, c):
    other = '<span class="pwa-app"><i></i><u></u></span>'
    own = f'<span class="pwa-app pwa-own"><img src="../assets/icon-192.png" alt="" width="64" height="64"><b>{c["short"]}</b></span>'
    return f'''<div class="pwa-phone" aria-hidden="true" data-enter style="--e:2">
          <div class="pwa-screen">
            {WALL[site]}
            <div class="pwa-bar"><span class="pwa-time">9:41</span><span class="pwa-island"></span><span class="pwa-sys">{SIGNAL}{BATTERY}</span></div>
            <div class="pwa-grid">{other * 9}{own}</div>
            <div class="pwa-dots"><i></i><i></i><i></i></div>
            <div class="pwa-dock">{'<i></i>' * 4}</div>
            <div class="pwa-home"></div>
          </div>
        </div>'''


def app_main(site, c, checks):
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
        {phone(site, c)}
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



SW = '''/* {brand} – Service Worker: macht die Website offline nutzbar und installierbar.
   Der Name bleibt fest (die Cookie-Seite nennt ihn). CSS/JS tragen einen Inhalts-Stempel (?v=..., werkzeuge/generator/versionen.py);
   ändert sich etwas, ändert sich diese Datei, und die neue Fassung leert den Speicher beim Installieren und füllt ihn neu. */
const VERSION = '{brand_l}-1';
const PRECACHE = {precache};

self.addEventListener('install', (event) => {{
  event.waitUntil(caches.delete(VERSION).then(() => caches.open(VERSION)).then((cache) => cache.addAll(PRECACHE)).then(() => self.skipWaiting()));
}});

self.addEventListener('activate', (event) => {{
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
}});

// Antworten mit "Cache-Control: no-store" nie im Speicher ablegen
const cacheable = (res) => res.ok && !/no-store/i.test(res.headers.get('Cache-Control') || '');

self.addEventListener('fetch', (event) => {{
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  // Buchung, Formular und Statistik immer live, nie aus dem Speicher
  if (url.pathname.includes('/api/') || url.pathname.includes('/stats/') || url.pathname.endsWith('.php')) return;

  if (req.mode === 'navigate') {{
    // Seiten: zuerst aus dem Netz (immer aktuell), ohne Verbindung aus dem Speicher
    event.respondWith(
      fetch(req)
        .then((res) => {{
          // Nur speichern, was gespeichert werden darf; Seiten ohne Suchparameter ablegen, damit der Speicher nicht wächst
          if (cacheable(res)) {{ const copy = res.clone(); caches.open(VERSION).then((c) => c.put(url.origin + url.pathname, copy)); }}
          return res;
        }})
        // Ohne Verbindung: gespeicherte Seite; sonst Weiterleitung zur Startseite (nicht deren HTML unter fremder Adresse,
        // sonst stimmen die relativen Pfade zu CSS und Bildern nicht)
        .catch(() => caches.match(req, {{ ignoreSearch: true }}).then((hit) => hit || Response.redirect(new URL('./', self.location).href, 302)))
    );
    return;
  }}

  // Dateien (CSS, JS, Schriften, Bilder): sofort aus dem Speicher, im Hintergrund aktualisieren
  event.respondWith(
    caches.match(req).then((hit) => {{
      const net = fetch(req).then((res) => {{
        if (cacheable(res)) {{ const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); }}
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
    main, extra_head = app_main(site, c, pages.checks), ''
    if site == 'nalvo':
        # Ruftakt: Seitenkopf mit eigenem Foto (Exposé-Tag), das Handy steht davor; Gestaltung in assets/pages.css
        photo = shell.pic('schluesselbrett', '', '(min-width: 1024px) 46vw, 100vw', 'sh-img', eager=True)
        main = main.replace('<section class="page-hero" aria-labelledby="t">',
                            f'<section class="sh sh-day sh-app" aria-labelledby="t">\n      <figure class="sh-photo">{photo}</figure>', 1)
        # Abschluss wie auf den übrigen Unterseiten statt eines einzelnen leisen Knopfs
        import re
        main = re.sub(r'\n        <p class="pwa-more">.*?</p>', '', main, count=1)
        main += '\n\n' + pages.closing('Sprechen wir über Ihre Anrufe.', 'buero-telefon-nah')
        extra_head = pages.HEAD_CSS
    elif site == 'tessaro':
        # Tessaro: Seitenkopf und Anleitung im Stil der übrigen Unterseiten (assets/pages.css)
        paper = shell.pic('textur-karton', '', '100vw', 'phead-img', eager=True)
        main = main.replace('<section class="page-hero" aria-labelledby="t">',
                            f'<section class="page-hero app-head" aria-labelledby="t">\n      <div class="phead-media" aria-hidden="true">{paper}</div>', 1)
        # Abschluss wie auf den übrigen Unterseiten statt eines einzelnen leisen Knopfs
        import re
        main = re.sub(r'\n        <p class="pwa-more">.*?</p>', '', main, count=1)
        main += '\n\n' + shell.closing('Sprechen wir über Ihre Website.', img='buehne-kante', pos='35% 50%')
        extra_head = pages.PAGES_CSS
    shell.page('app', f'{c["short"]} als App installieren',
               f'{c["short"]} auf dem Home-Bildschirm von iPhone und Android: so installieren Sie die Website als App, auch offline nutzbar.',
               main, extra_head=extra_head)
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
        if not os.path.isfile(p) or rel.startswith(('api', 'stats', 'kontakt-daten')) or rel.endswith(('.php', '.md', '.txt', '.xml', '.htaccess')) or 'screenshot' in rel or 'og-image' in rel or rel == 'sw.js':
            continue
        # Nur das Nötige vorab speichern; große Symbole, Fotos und die Schriften der Stil-Vorschauen lädt der Service Worker bei Bedarf.
        # Die Rechtstexte sind klein und gehören dazu, damit Impressum und Datenschutz auch offline erreichbar sind.
        if any(k in rel for k in ('fraunces', 'icon-512', 'icon-maskable', 'apple-touch', 'OFL')) or rel.endswith(('.jpg', '.jpeg', '.webp', '.avif')):
            continue
        # 3D-Szenen (three.js) beider Websites lädt die Startseite nur auf geeigneten Geräten; Tessaros Muster-Schriften braucht nur der Stil-Wähler
        if rel.endswith('stage.js') or (site == 'tessaro' and any(k in rel for k in ('bricolage', 'instrument'))):
            continue
        # Lesbare CSS/JS-Quellen nicht vorab speichern, ausgeliefert werden die .min-Fassungen (werkzeuge/minifizieren.py)
        stamm, endung = os.path.splitext(p)
        if endung in ('.css', '.js') and not stamm.endswith('.min') and os.path.isfile(stamm + '.min' + endung):
            continue
        if rel.endswith('index.html'):
            rel = rel[:-len('index.html')] or './'
        files.append(rel)
    files = sorted(set(files), key=lambda r: (r != './', r))
    with open(os.path.join(out, 'sw.js'), 'w') as f:
        f.write(SW.format(brand=c['short'], brand_l=site, precache=json.dumps(files, indent=2)))


if __name__ == '__main__':
    for site in SITES:
        build(site)
    print('ok')
