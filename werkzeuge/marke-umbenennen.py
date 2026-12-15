"""Stellt eine Marke auf einen neuen sichtbaren Namen und/oder eine neue Domain um.

Hintergrund (15.12.2026): nalvo.de und tessaro.de sind von Dritten belegt. Siehe NAMENSVORSCHLAEGE.md.

Aufruf aus dem Projektordner (ohne --ausfuehren nur Vorschau, es wird nichts geändert):
  python3 werkzeuge/marke-umbenennen.py nalvo --name Neuername --domain neuername.de
  python3 werkzeuge/marke-umbenennen.py tessaro --domain neue-domain.de
Ausgeführt am 15.12.2026: Nalvo -> Ruftakt (ruftakt.de), tessaro.de -> tessaro-studio.de. ALT unten ist seitdem der neue Stand.
  ... --ausfuehren

Was geändert wird:
  - sichtbarer Name als ganzes Wort (Nalvo -> Neu, NALVO -> NEU) in Generatoren, Skripten, PHP-Texten, Logos (aria-label),
    App-Einstellungen und Doku
  - Domain (nalvo.de -> neu.de, auch in E-Mail-Adressen wie kontakt@nalvo.de) in denselben Dateien
Was bewusst bleibt: technische Kennungen in Kleinschreibung (Ordner nalvo/, CSS-Klassen, localStorage-Schlüssel,
Cache-Namen, Dateinamen wie nalvo_home.py, App-ID de.felixdocter.nalvo). Sie sind für Besucher unsichtbar.
Rechtsseiten: Der Name in Impressum, Datenschutz und AGB ändert sich mit; das ist keine inhaltliche Änderung,
gehört aber zur anwaltlichen Prüfung (RECHTLICHE-PRUEFLISTE.md).

Danach (macht das Skript mit --ausfuehren selbst): Minifizierung + alle Seiten neu erzeugen.
Danach von Hand: og-image, PWA-Screenshots und App-Grafiken neu rendern (werkzeuge/grafik/, siehe UEBERGABE.md Abschnitt 4),
claude.ai-Vorschau neu bauen, Postfächer in HOSTING-ALL-INKL.md stimmen dann automatisch."""
import argparse, glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Stand nach der Umstellung vom 15.12.2026 (vorher Nalvo/nalvo.de und tessaro.de)
ALT = {'nalvo': ('Ruftakt', 'ruftakt.de'), 'tessaro': ('Tessaro', 'tessaro-studio.de')}


def dateien(marke):
    muster = [
        'werkzeuge/generator/*.py', 'werkzeuge/live-schalten.py', 'werkzeuge/pages-bauen.py', 'werkzeuge/vorschau-bauen.py',
        'werkzeuge/grafik/*.js', 'werkzeuge/grafik/*.html', 'werkzeuge/tests/*.js', 'werkzeuge/app-vorschau/*',
        f'{marke}/assets/*.js', f'{marke}/assets/*.css', f'{marke}/assets/*.svg', f'{marke}/.htaccess', f'{marke}/LIESMICH.md',
        f'{marke}/api/*.php', f'{marke}/*.php', f'apps/{marke}-app/app.config.json', f'apps/{marke}-app/capacitor.config.json', f'apps/{marke}-app/package.json',
        f'apps/{marke}-app/resources/*.json', f'apps/{marke}-app/scripts/*.mjs', f'apps/{marke}-app/android/app/src/main/res/values/strings.xml',
        f'apps/{marke}-app/ios/App/App/Info.plist', 'werkzeuge/*.py',
        'apps/*.md', 'HOSTING-ALL-INKL.md', 'README.md',
    ]
    out = set()
    for m in muster:
        for f in glob.glob(os.path.join(ROOT, m)):
            if os.path.isfile(f) and '.min.' not in f and not f.endswith('stats/config.php'):
                out.add(f)
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('marke', choices=ALT)
    ap.add_argument('--name')
    ap.add_argument('--domain')
    ap.add_argument('--ausfuehren', action='store_true')
    a = ap.parse_args()
    alt_name, alt_domain = ALT[a.marke]
    regeln = []
    if a.domain:
        if not re.fullmatch(r'[a-z0-9-]+(\.[a-z0-9-]+)+', a.domain):
            sys.exit('Domain bitte ohne https:// und ohne Schrägstrich, z. B. ruftakt.de')
        regeln.append((re.compile(re.escape(alt_domain)), a.domain))
    if a.name:
        regeln.append((re.compile(r'\b' + alt_name + r'\b'), a.name))
        regeln.append((re.compile(r'\b' + alt_name.upper() + r'\b'), a.name.upper()))
        # Wortmarke in Kleinschreibung (Kopf, Fuß, OG-Bild): nur als eigener Text zwischen Tags
        regeln.append((re.compile(r'(>|</svg>)' + alt_name.lower() + r'<'), lambda m: m.group(1) + a.name.lower() + '<'))
    if not regeln:
        sys.exit('Bitte --name und/oder --domain angeben.')
    summe = 0
    for f in dateien(a.marke):
        text = open(f, encoding='utf-8', errors='surrogateescape').read()
        neu, n = text, 0
        for rx, ers in regeln:
            neu, k = rx.subn(ers, neu)
            n += k
        if n:
            summe += n
            print(f'{n:4}  {os.path.relpath(f, ROOT)}')
            if a.ausfuehren:
                open(f, 'w', encoding='utf-8', errors='surrogateescape').write(neu)
    print(f'{summe} Stellen.' + ('' if a.ausfuehren else ' Vorschau, nichts geändert. Mit --ausfuehren umstellen.'))
    if a.ausfuehren:
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        subprocess.run([sys.executable, os.path.join(ROOT, 'werkzeuge', 'generator', 'erzeugen.py')], check=True, env=env)
        print('Fertig. Jetzt og-image, Screenshots und App-Grafiken neu rendern (werkzeuge/grafik/) und alles prüfen.')


if __name__ == '__main__':
    main()
