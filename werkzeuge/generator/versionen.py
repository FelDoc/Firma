"""Hängt an eingebundene CSS-/JS-Dateien einen Inhalts-Stempel an (z. B. assets/style.min.css?v=3f2a1c9b).
Ändert sich eine Datei, ändert sich die Adresse: Browser und Service Worker laden sie sofort neu, statt eine
zwischengespeicherte alte Fassung zu zeigen (GitHub Pages: 10 Minuten, ALL-INKL laut .htaccess: 1 Tag).
Läuft als letzter Schritt von erzeugen.py über alle HTML-Dateien und sw.js beider Websites."""
import glob, hashlib, os, re

ROOT = os.environ.get('PROJEKT_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# assets/<name>.css|js, auch mit ../ davor, ohne vorhandenes ?v=; vendor/ bleibt außen vor (feste Versionen)
RX = re.compile(r'((?:\.\./|\./)*assets/(?!vendor/)[\w.-]+\.(?:css|js))(\?v=[0-9a-f]+)?(?=["\'])')


def stempel(site_root, rel):
    datei = os.path.join(site_root, 'assets', os.path.basename(rel))
    if not os.path.isfile(datei):
        return None
    return hashlib.sha256(open(datei, 'rb').read()).hexdigest()[:8]


def main():
    for site in ('nalvo', 'tessaro'):
        root = os.path.join(ROOT, site)
        dateien = glob.glob(root + '/**/index.html', recursive=True) + [os.path.join(root, 'sw.js')]
        for f in dateien:
            if not os.path.isfile(f):
                continue
            text = open(f, encoding='utf-8').read()

            def ersetzen(m):
                h = stempel(root, m.group(1))
                return m.group(1) + ('?v=' + h if h else '')
            neu = RX.sub(ersetzen, text)
            if neu != text:
                open(f, 'w', encoding='utf-8').write(neu)


if __name__ == '__main__':
    main()
