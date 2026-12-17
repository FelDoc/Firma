# Kopiert die eigene, cookielose Besucherstatistik (werkzeuge/statistik/) nach nalvo/stats/ und tessaro/stats/.
# config.php wird nur angelegt, wenn sie fehlt, damit ein eingetragenes Passwort nie überschrieben wird.
import os, shutil

ROOT = os.environ.get('PROJEKT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'werkzeuge', 'statistik')

CONFIG = '''<?php
/* Einstellungen der Besucherstatistik ({name}). Diese Datei ist über den Browser nicht abrufbar. */
return [
    'site' => '{name}',
    // Passwort für die Auswertung unter /stats/ (mindestens 12 Zeichen). Leer = Auswertung gesperrt.
    'password' => '',
    // Wie viele Monate die (anonymen) Zahlen aufbewahrt werden.
    'retention_months' => 14,
];
'''

DENY = '''<IfModule mod_authz_core.c>
  Require all denied
</IfModule>
<IfModule !mod_authz_core.c>
  Order allow,deny
  Deny from all
</IfModule>
'''

HTACCESS = '''# Besucherstatistik: nur hit.php (Zählen) und index.php (Auswertung mit Passwort) sind erreichbar.
Options -Indexes
<FilesMatch "^config\\.php$">
''' + '\n'.join('  ' + l for l in DENY.strip().splitlines()) + '''
</FilesMatch>
<IfModule mod_headers.c>
  Header set X-Robots-Tag "noindex, nofollow"
</IfModule>
# Datenordner sperren, auch wenn data/.htaccess (nicht im Repository) beim Hochladen fehlt
<IfModule mod_alias.c>
  RedirectMatch 404 "/stats/data(/|$)"
</IfModule>
'''

for site, name in [('nalvo', 'Ruftakt'), ('tessaro', 'Tessaro')]:
    out = os.path.join(ROOT, site, 'stats')
    os.makedirs(os.path.join(out, 'data'), exist_ok=True)
    for f in ['hit.php', 'index.php']:
        shutil.copyfile(os.path.join(SRC, f), os.path.join(out, f))
    cfg = os.path.join(out, 'config.php')
    if not os.path.exists(cfg):
        with open(cfg, 'w') as fh:
            fh.write(CONFIG.replace('{name}', name))
    with open(os.path.join(out, '.htaccess'), 'w') as fh:
        fh.write(HTACCESS)
    with open(os.path.join(out, 'data', '.htaccess'), 'w') as fh:
        fh.write('# Statistikdaten: kein Zugriff über den Browser\n' + DENY)
