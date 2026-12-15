"""Prüft eine hochgeladene Website von außen (nach dem Upload bei ALL-INKL).

Aufruf:  python3 werkzeuge/live-pruefen.py https://ruftakt.de/
         python3 werkzeuge/live-pruefen.py https://tessaro-studio.de/
Optional --unsicher: Zertifikat nicht prüfen (nur für lokale Tests mit selbst signiertem Zertifikat).

Geprüft wird: Umleitung http -> https und www -> ohne www, alle Seiten aus sitemap.xml und alle dort eingebundenen
CSS-, JS- und Bilddateien (200), gesperrte Dateien (LIESMICH.md, .htaccess, stats/config.php, Datenordner: 403/404),
Schutz-Header, AVIF-Typ, Komprimierung, robots.txt, Service Worker ohne Zwischenspeicher, Demo-Modus.
Ändert nichts und sendet keine Formulare ab."""
import re, ssl, sys, urllib.error, urllib.parse, urllib.request
from html.parser import HTMLParser

args = [a for a in sys.argv[1:] if not a.startswith('--')]
if not args:
    sys.exit(__doc__)
BASE = args[0].rstrip('/') + '/'
CTX = ssl._create_unverified_context() if '--unsicher' in sys.argv else ssl.create_default_context()
fehler, ok = [], 0


class KeineUmleitung(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


roh = urllib.request.build_opener(KeineUmleitung, urllib.request.HTTPSHandler(context=CTX))
normal = urllib.request.build_opener(urllib.request.HTTPSHandler(context=CTX))


def hole(url, opener=normal, headers=None):
    req = urllib.request.Request(url, headers=dict({'User-Agent': 'live-pruefen/1.0'}, **(headers or {})))
    try:
        r = opener.open(req, timeout=20)
        return r.status, r.headers, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, b''
    except Exception as e:
        return 0, {}, str(e).encode()


def pruefe(bed, text):
    global ok
    if bed:
        ok += 1
    else:
        fehler.append(text)
        print('FEHLER', text)


host = urllib.parse.urlparse(BASE).hostname
port = urllib.parse.urlparse(BASE).port
lokal = host in ('127.0.0.1', 'localhost')

# 1. Umleitungen (nur bei echter Domain sinnvoll)
if not lokal:
    for quelle in (f'http://{host}/', f'http://www.{host}/', f'https://www.{host}/'):
        s, h, _ = hole(quelle, roh)
        pruefe(s in (301, 308) and (h.get('Location') or '').startswith(f'https://{host}/'),
               f'{quelle} soll dauerhaft auf https://{host}/ umleiten (Status {s}, Ziel {h.get("Location") if h else None})')

# 2. Seiten aus der Sitemap (Adressen auf die geprüfte Basis umbiegen)
s, h, body = hole(BASE + 'sitemap.xml')
pruefe(s == 200, f'sitemap.xml: Status {s}')
seiten = re.findall(r'<loc>([^<]+)</loc>', body.decode('utf-8', 'replace'))
echte_basis = re.match(r'https?://[^/]+/', seiten[0]).group(0) if seiten else BASE
pruefe(lokal or echte_basis == BASE, f'sitemap.xml nennt {echte_basis}, geprüft wird {BASE} (domain.py prüfen)')
seiten = [BASE + u[len(echte_basis):] for u in seiten] or [BASE]


class Teile(HTMLParser):
    def __init__(self):
        super().__init__(); self.urls = set(); self.canonical = None

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == 'link' and a.get('rel') in ('stylesheet', 'icon', 'manifest', 'apple-touch-icon') and a.get('href'):
            self.urls.add(a['href'])
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical = a.get('href')
        if tag == 'script' and a.get('src'):
            self.urls.add(a['src'])
        if tag in ('img', 'source'):
            for k in ('src', 'srcset'):
                for teil in (a.get(k) or '').split(','):
                    if teil.strip():
                        self.urls.add(teil.strip().split(' ')[0])


dateien = set()
for seite in seiten:
    s, h, body = hole(seite)
    pruefe(s == 200, f'{seite}: Status {s}')
    if s != 200:
        continue
    html = body.decode('utf-8', 'replace')
    t = Teile(); t.feed(html)
    pruefe(lokal or t.canonical == seite, f'{seite}: canonical ist {t.canonical}')
    for u in t.urls:
        dateien.add(urllib.parse.urljoin(seite, u))
    if seite == BASE:
        for k in ('X-Content-Type-Options', 'Referrer-Policy', 'Content-Security-Policy', 'Cross-Origin-Opener-Policy'):
            pruefe(k in h, f'Header {k} fehlt (mod_headers / .htaccess)')
        if BASE.startswith('https://'):
            pruefe('Strict-Transport-Security' in h, 'Header Strict-Transport-Security fehlt (mod_headers / .htaccess)')
        pruefe('X-Powered-By' not in h, 'Header X-Powered-By verrät die PHP-Version')

for d in sorted(dateien):
    if urllib.parse.urlparse(d).hostname != host:
        pruefe(False, f'Datei von fremdem Server eingebunden: {d}')
        continue
    s, h, _ = hole(d)
    pruefe(s == 200, f'{d}: Status {s}')
    if d.endswith('.avif') and s == 200:
        pruefe(h.get('Content-Type', '').startswith('image/avif'), f'{d}: Typ {h.get("Content-Type")} statt image/avif')

# 3. Gesperrtes
for pfad in ('LIESMICH.md', '.htaccess', 'stats/config.php', 'stats/data/', 'api/data/', 'api/data/bookings.php', 'kontakt-daten/', 'kontakt-daten/limit.php', 'assets/img/'):
    s, _, _ = hole(BASE + pfad)
    pruefe(s in (403, 404), f'{pfad} ist erreichbar (Status {s}), muss gesperrt sein')

# 4. Sonstiges
s, h, body = hole(BASE + 'robots.txt')
pruefe(s == 200 and b'Sitemap:' in body, 'robots.txt fehlt oder ohne Sitemap-Zeile')
s, h, _ = hole(BASE + 'sw.js')
pruefe(s == 200 and 'no-cache' in (h.get('Cache-Control') or ''), 'sw.js fehlt oder wird zwischengespeichert')
s, h, _ = hole(BASE + 'assets/style.min.css', headers={'Accept-Encoding': 'gzip'})
pruefe(h.get('Content-Encoding') == 'gzip' if s == 200 else False, 'CSS wird nicht komprimiert ausgeliefert (mod_deflate)')
s, h, body = hole(BASE + 'assets/config.js')
if s == 200:
    if re.search(rb'^\s*demo:\s*true', body, re.M):
        print('HINWEIS Ruftakt läuft im Demo-Modus (Beispieltermine, keine Buchungen).')

print(f'\n{ok} Prüfungen bestanden, {len(fehler)} Fehler, {len(seiten)} Seiten, {len(dateien)} Dateien.')
sys.exit(1 if fehler else 0)
