"""Baut die Upload-Pakete für ALL-INKL: upload/nalvo-upload.zip und upload/tessaro-upload.zip (Ordner upload/ ist ignoriert).

Aufruf aus dem Projektordner:  python3 werkzeuge/upload-bauen.py
Inhalt: der jeweilige Website-Ordner, inklusive der versteckten .htaccess-Dateien und stats/config.php (Statistik-Passwort).
Nicht im Paket: lesbare CSS/JS-Quellen, zu denen es eine .min-Fassung gibt (eingebunden sind nur die .min-Dateien),
Testdaten (stats/data/*.php, api/data/bookings.php samt .lock/.tmp, Postfach-Stand, kontakt-daten/limit.php), .DS_Store, __pycache__.
Das Skript ändert nichts an den Website-Ordnern; es bricht ab, wenn die .min-Dateien veraltet sind,
und warnt, wenn Ruftakt noch im Demo-Modus ist oder die Kontaktadresse noch nicht umgestellt wurde."""
import os, re, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'upload')


def weglassen(site, rel):
    name = os.path.basename(rel)
    if name in ('.DS_Store',) or '__pycache__' in rel:
        return True
    if re.fullmatch(r'stats/data/[^/]+\.php', rel) or re.fullmatch(r'api/data/(bookings\.php(\.lock|\.tmp)?|postfach-stand\.php(\.tmp)?|postfach\.lock)', rel) or rel == 'kontakt-daten/limit.php':
        return True
    stamm, endung = os.path.splitext(rel)
    if endung in ('.css', '.js') and not stamm.endswith('.min') and os.path.isfile(os.path.join(ROOT, site, stamm + '.min' + endung)):
        return True
    return False


def main():
    # Minifizierung prüfen (ohne esbuild nur Prüfung, mit esbuild neu erzeugt)
    subprocess.run([sys.executable, os.path.join(ROOT, 'werkzeuge', 'minifizieren.py')], check=True)
    os.makedirs(OUT, exist_ok=True)
    hinweise = []
    cfg = open(os.path.join(ROOT, 'nalvo', 'assets', 'config.js'), encoding='utf-8').read()
    if re.search(r'^\s*demo:\s*true', cfg, re.M):
        hinweise.append('Ruftakt ist im Demo-Modus (Beispieltermine). Live erst nach den Postfächern: werkzeuge/live-schalten.py')
    if 'icloud.com' in open(os.path.join(ROOT, 'werkzeuge', 'generator', 'domain.py'), encoding='utf-8').read():
        hinweise.append('Sichtbare Kontaktadresse ist noch die private Adresse (ändert werkzeuge/live-schalten.py).')
    for site in ('nalvo', 'tessaro'):
        if not os.path.isfile(os.path.join(ROOT, site, 'stats', 'config.php')):
            hinweise.append(f'{site}/stats/config.php fehlt: Statistik-Auswertung ohne Passwort nicht nutzbar.')
        ziel = os.path.join(OUT, f'{site}-upload.zip')
        n = 0
        with zipfile.ZipFile(ziel, 'w', zipfile.ZIP_DEFLATED) as z:
            for wurzel, ordner, dateien in os.walk(os.path.join(ROOT, site)):
                ordner[:] = [o for o in ordner if o != '__pycache__']
                for d in sorted(dateien):
                    pfad = os.path.join(wurzel, d)
                    rel = os.path.relpath(pfad, os.path.join(ROOT, site)).replace(os.sep, '/')
                    if weglassen(site, rel):
                        continue
                    z.write(pfad, rel)
                    n += 1
        print(f'{os.path.relpath(ziel, ROOT)}: {n} Dateien, {os.path.getsize(ziel) // 1024} KB')
    for h in hinweise:
        print('Hinweis:', h)


if __name__ == '__main__':
    main()
