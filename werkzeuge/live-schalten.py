"""Schaltet beide Websites vom Demo- in den Live-Modus.
Erst ausführen, wenn die Postfächer bei ALL-INKL angelegt sind (siehe HOSTING-ALL-INKL.md):
  kontakt@ruftakt.de, termine@ruftakt.de, kontakt@tessaro-studio.de, anfrage@tessaro-studio.de
Aufruf aus dem Projektordner:  python3 werkzeuge/live-schalten.py
Rückgängig:                     python3 werkzeuge/live-schalten.py --demo

Ändert:
  nalvo/assets/config.js        demo: false, contactEmail = kontakt@ruftakt.de
  nalvo/api/config.php          from_email = termine@ruftakt.de, owner_email = kontakt@ruftakt.de
  tessaro/kontakt.php           from_email = anfrage@tessaro-studio.de, owner_email = kontakt@tessaro-studio.de
  werkzeuge/generator/domain.py KONTAKT = kontakt@… (sichtbare Adresse auf allen Seiten und im Impressum)
und erzeugt danach alle HTML-Seiten neu. Danach beide Website-Ordner komplett neu hochladen."""
import os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
demo = '--demo' in sys.argv
ALT = 'felixdocter@icloud.com'
KONTAKT = {'nalvo': 'kontakt@ruftakt.de', 'tessaro': 'kontakt@tessaro-studio.de'}
ABSENDER = {'nalvo/api/config.php': 'termine@ruftakt.de', 'tessaro/kontakt.php': 'anfrage@tessaro-studio.de'}
EMPFAENGER = {'nalvo/api/config.php': KONTAKT['nalvo'], 'tessaro/kontakt.php': KONTAKT['tessaro']}


def ersetze(rel, muster, neu):
    pfad = os.path.join(ROOT, rel)
    alt = open(pfad, encoding='utf-8').read()
    text, n = re.subn(muster, neu, alt, count=1, flags=re.M)
    if n != 1:
        sys.exit(f'Abbruch: in {rel} wurde die erwartete Zeile nicht gefunden. Bitte die Datei prüfen.')
    open(pfad, 'w', encoding='utf-8').write(text)
    print(('geändert: ' if text != alt else 'schon so: ') + rel)


ersetze('nalvo/assets/config.js', r'^(\s*demo:\s*)(true|false)(?=\s*,?\s*$)', r'\g<1>' + ('true' if demo else 'false'))
ersetze('nalvo/assets/config.js', r'^(\s*contactEmail:\s*)"[^"]*"', r'\g<1>"' + (ALT if demo else KONTAKT['nalvo']) + '"')
for rel, adresse in ABSENDER.items():
    ersetze(rel, r"^(\s*'from_email'\s*=>\s*)'[^']*'", r"\g<1>'" + ('' if demo else adresse) + "'")
for rel, adresse in EMPFAENGER.items():
    ersetze(rel, r"^(\s*'owner_email'\s*=>\s*)'[^']*'", r"\g<1>'" + (ALT if demo else adresse) + "'")
for site, adresse in KONTAKT.items():
    ersetze('werkzeuge/generator/domain.py', r"^(\s*'" + site + r"':\s*)'[^']*@[^']*'", r"\g<1>'" + (ALT if demo else adresse) + "'")

env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
subprocess.run([sys.executable, os.path.join(ROOT, 'werkzeuge', 'generator', 'erzeugen.py')], check=True, env=env)
print('Demo-Modus ist wieder an.' if demo else 'Live-Modus ist an. Jetzt beide Ordner hochladen und je eine Testbuchung bzw. Testanfrage schicken.')
