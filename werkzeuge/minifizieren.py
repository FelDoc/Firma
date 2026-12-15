"""Minifiziert CSS und JavaScript beider Websites.

Quellen (lesbar, werden direkt bearbeitet):   */assets/style.css, home.css, pages.css, main.js, motion.js (+ Ruftakt hero-gl.js)
Ausgabe (wird ausgeliefert und eingebunden):   dieselben Namen mit .min davor, z. B. style.min.css, main.min.js

Aufruf aus dem Projektordner:  python3 werkzeuge/minifizieren.py
esbuild wird gesucht über ESBUILD=<pfad>, NODE_MODULES=<pfad zu node_modules> oder esbuild im PATH.
Ohne esbuild prüft das Skript nur, ob alle .min-Dateien zu ihren Quellen passen (Stand in werkzeuge/min-stand.json),
und bricht mit Fehler ab, wenn eine Quelle geändert wurde. erzeugen.py ruft dieses Skript am Anfang auf.

Nicht minifiziert: config.js (wird von live-schalten.py und pages-bauen.py per Muster geändert), stage.js (baut
werkzeuge/stage/build.sh bereits minifiziert), vendor/ (liegt minifiziert vor)."""
import hashlib, json, os, shutil, subprocess, sys

ROOT = os.environ.get('PROJEKT_ROOT') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAND = os.path.join(ROOT, 'werkzeuge', 'min-stand.json')
DATEIEN = {
    'nalvo': ['style.css', 'home.css', 'pages.css', 'main.js', 'motion.js', 'hero-gl.js'],
    'tessaro': ['style.css', 'home.css', 'pages.css', 'main.js', 'motion.js'],
}


def min_name(name):
    stamm, endung = os.path.splitext(name)
    return stamm + '.min' + endung


def esbuild_pfad():
    kandidaten = [os.environ.get('ESBUILD')]
    if os.environ.get('NODE_MODULES'):
        kandidaten.append(os.path.join(os.environ['NODE_MODULES'], '.bin', 'esbuild'))
    kandidaten.append(shutil.which('esbuild'))
    for k in kandidaten:
        if k and os.path.isfile(k) and os.access(k, os.X_OK):
            return k
    return None


def hash_von(pfad):
    with open(pfad, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def paare():
    for site, namen in DATEIEN.items():
        for n in namen:
            yield site + '/assets/' + n, site + '/assets/' + min_name(n)


def main():
    stand = json.load(open(STAND, encoding='utf-8')) if os.path.isfile(STAND) else {}
    esb = esbuild_pfad()
    if not esb:
        veraltet = [q for q, z in paare()
                    if stand.get(q) != hash_von(os.path.join(ROOT, q)) or not os.path.isfile(os.path.join(ROOT, z))]
        if veraltet:
            sys.exit('Minifizierte Dateien sind veraltet (' + ', '.join(veraltet) + ').\n'
                     'esbuild bereitstellen (npm i esbuild; dann NODE_MODULES=<pfad>/node_modules) und erneut ausführen.')
        print('Minifizierung aktuell (esbuild nicht gefunden, nur geprüft).')
        return
    neu, vorher, nachher = {}, 0, 0
    for q, z in paare():
        quelle, ziel = os.path.join(ROOT, q), os.path.join(ROOT, z)
        # --charset=utf8: Umlaute bleiben lesbar; ohne --format bleiben Skripte klassische Skripte
        # und globale Namen auf oberster Ebene unverändert
        subprocess.run([esb, quelle, '--minify', '--charset=utf8', '--log-level=warning', '--outfile=' + ziel], check=True)
        neu[q] = hash_von(quelle)
        vorher += os.path.getsize(quelle)
        nachher += os.path.getsize(ziel)
    with open(STAND, 'w', encoding='utf-8') as f:
        json.dump(neu, f, indent=2, sort_keys=True)
        f.write('\n')
    print(f'Minifiziert: {len(neu)} Dateien, {vorher // 1024} KB -> {nachher // 1024} KB.')


if __name__ == '__main__':
    main()
