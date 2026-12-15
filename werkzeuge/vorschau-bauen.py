"""Baut die Ordner für die claude.ai-Vorschauen neu:
  vorschau/nalvo, vorschau/tessaro  -> Website-Vorschauen (Links zeigen auf .../index.html)
  vorschau-app/                     -> App-Vorschau (Handy-Rahmen + Store-Entwurf) mit den App-Paketen
Vorher für die App-Vorschau in apps/nalvo-app und apps/tessaro-app "npm run build:vorschau" ausführen.
Aufruf aus dem Projektordner: python3 werkzeuge/vorschau-bauen.py"""
import glob, os, re, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SEARCH = {
    'nalvo': 'Vorschau der Website von Ruftakt, einem KI-Telefonassistenten für Immobilienmakler. Startseite mit gesetztem Gesprächsprotokoll und Postfach-Vorschau, Leistungen mit Anrufprotokoll, Ablauf als Zeitleiste, Sprechtest, Terminbuchung und App-Installation. Papierton, Serifenschrift, Navy und Teal, helle und dunkle Ansicht.',
    'tessaro': 'Vorschau der Website der Webdesign-Agentur Tessaro. Startseite mit Partikel-Logo, sichtbarem Spaltenraster und Design-Stil-Wähler, Leistungen, Pakete mit Preisen, Portfolio mit sechs Stilen, Über mich, Kontaktformular und App-Installation. Weiß, Mosaik-Blau und ein orangefarbener Stein.',
}

def fix(m):
    v = m.group(2)
    if re.match(r'(https?:|mailto:|tel:|#|data:)', v):
        return m.group(0)
    path, hsh = (v.split('#', 1) + [''])[:2]
    path, q = (path.split('?', 1) + [''])[:2]
    if path.endswith('/'):
        path += 'index.html'
    return m.group(1) + path + ('?' + q if q else '') + ('#' + hsh if hsh else '') + '"'

for site in ['nalvo', 'tessaro']:
    out = os.path.join(ROOT, 'vorschau', site)
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(os.path.join(ROOT, site), out, ignore=shutil.ignore_patterns('api', 'stats', 'kontakt-daten', '.htaccess', 'LIESMICH.md', 'robots.txt', '*.php', 'sw.js', 'screenshot-*', 'sitemap.xml', '*.avif'))
    for f in glob.glob(out + '/**/*.html', recursive=True):
        s = open(f).read()
        s = re.sub(r'(<a [^>]*?href=")([^"]*)"', fix, s)
        s = re.sub(r'<source[^>]*type="image/avif"[^>]*>', '', s)  # AVIF kann die Vorschau nicht prüfen: nur WebP ausliefern
        s = s.replace('</title>', '</title>\n  <meta name="stats" content="off">', 1)  # keine Statistik in der Vorschau
        if f == os.path.join(out, 'index.html'):
            s = s.replace('</title>', '</title>\n  <meta name="claude:search" content="' + SEARCH[site] + '">', 1)
        open(f, 'w').write(s)
    print('vorschau/' + site + ' erstellt')

app = os.path.join(ROOT, 'vorschau-app')
shutil.rmtree(app, ignore_errors=True)
shutil.copytree(os.path.join(ROOT, 'werkzeuge', 'app-vorschau'), app)
for site in ['nalvo', 'tessaro']:
    www = os.path.join(ROOT, 'apps', site + '-app', 'www')
    if not os.path.isdir(www):
        print('Hinweis: ' + www + ' fehlt, erst "npm run build:vorschau" im App-Ordner ausführen')
        continue
    shutil.copytree(www, os.path.join(app, site), ignore=shutil.ignore_patterns('*.txt', '*.avif'))
    for f in glob.glob(os.path.join(app, site) + '/**/*.html', recursive=True):
        h = open(f).read()
        open(f, 'w').write(re.sub(r'<source[^>]*type="image/avif"[^>]*>', '', h))
print('vorschau-app erstellt')
