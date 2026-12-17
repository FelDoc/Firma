"""Erzeugt alle HTML-Seiten beider Websites neu (plus App-Seiten, manifest.webmanifest und sw.js).
Aufruf aus dem Projektordner:  python3 werkzeuge/generator/erzeugen.py
style.css und main.js werden NICHT erzeugt, die werden direkt bearbeitet; vorher läuft werkzeuge/minifizieren.py
(erzeugt *.min.css/*.min.js mit esbuild oder prüft ohne esbuild, ob sie aktuell sind)."""
import os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
runpy.run_path(os.path.join(os.path.dirname(here), 'minifizieren.py'), run_name='__main__')
for name in ['nalvo_home', 'nalvo_pages', 'nalvo_legal', 'tessaro_home', 'tessaro_pages', 'tessaro_legal', 'app_pages', 'seo_dateien', 'stats_dateien']:
    runpy.run_path(os.path.join(here, name + '.py'), run_name='__main__')
runpy.run_path(os.path.join(here, 'versionen.py'), run_name='__main__')
# Zuletzt: CSP-Hashes aus den fertigen Seiten (versionen.py ändert noch Inline-Skripte)
runpy.run_path(os.path.join(here, 'sicherheit_header.py'), run_name='__main__')
print('Alle Seiten erzeugt.')
