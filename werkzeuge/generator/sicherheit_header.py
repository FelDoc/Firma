# Schreibt die Sicherheits-Header und die Weiterleitung in nalvo/.htaccess und tessaro/.htaccess.
# Ersetzt jeweils nur den Bereich zwischen "# BEGIN <Name>" und "# END <Name>"; der Rest der .htaccess bleibt von Hand gepflegt.
#
# Content-Security-Policy: Die Seiten laden nur eigene Dateien. Inline-Skripte (z. B. das Theme-Skript im <head>) sind
# einzeln per SHA-256-Hash freigegeben. Die Hashes werden hier bei jedem Lauf aus den erzeugten Seiten berechnet,
# damit die Policy nach Änderungen an den Seiten nicht still Skripte blockiert.
# Styles brauchen 'unsafe-inline' (style-Attribute in den Seiten, GSAP setzt style per Skript).
import base64, hashlib, os, re, sys

ROOT = os.environ.get('PROJEKT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from domain import DOMAIN

SKRIPT = re.compile(r'<script(?![^>]*(?<![\w-])src=)([^>]*)>(.*?)</script>', re.S | re.I)


def inline_hashes(site):
    hashes = set()
    for ordner, _, dateien in os.walk(os.path.join(ROOT, site)):
        for d in dateien:
            if not d.endswith('.html'):
                continue
            html = open(os.path.join(ordner, d), encoding='utf-8').read()
            for attrs, code in SKRIPT.findall(html):
                if 'application/ld+json' in attrs or not code.strip():
                    continue  # Datenblöcke werden nicht ausgeführt
                hashes.add("'sha256-" + base64.b64encode(hashlib.sha256(code.encode('utf-8')).digest()).decode() + "'")
    return sorted(hashes)


def csp(site):
    return '; '.join([
        "default-src 'self'",
        "script-src 'self' " + ' '.join(inline_hashes(site)),
        "style-src 'self' 'unsafe-inline'",
        "img-src 'self' data:",
        "font-src 'self'",
        "connect-src 'self'",
        "manifest-src 'self'",
        "worker-src 'self'",
        "media-src 'self'",
        "object-src 'none'",
        "base-uri 'self'",
        "form-action 'self'",
        "frame-ancestors 'self'",
    ])


def header_block(site):
    return f'''  # Nur eigene Dateien laden; erlaubte Inline-Skripte per Hash (siehe werkzeuge/generator/sicherheit_header.py)
  Header always set Content-Security-Policy "{csp(site)}"
  # Browser merken sich für ein Jahr, die Seite nur über HTTPS aufzurufen (nur über HTTPS gesendet; ohne Subdomains)
  Header always set Strict-Transport-Security "max-age=31536000" "expr=%{{HTTPS}} == 'on'"
  Header always set Cross-Origin-Opener-Policy "same-origin"
'''


def redirect_block(site):
    host = DOMAIN[site].split('://', 1)[1].strip('/')
    h = re.escape(host)
    return f'''# Immer auf https und auf die Adresse ohne www umleiten (z. B. http://www.{host}/ -> https://{host}/).
# Nur für die eigene Adresse: Eine fremde Host-Angabe in der Anfrage wird nie in die Weiterleitung übernommen.
# Voraussetzung: SSL-Zertifikat (Let's Encrypt) im ALL-INKL-KAS für {host} UND www.{host} aktiviert.
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteCond %{{HTTP_HOST}} ^(www\\.)?{h}$ [NC]
  RewriteCond %{{HTTPS}} !=on [OR]
  RewriteCond %{{HTTP_HOST}} ^www\\. [NC]
  RewriteRule ^ https://{host}%{{REQUEST_URI}} [L,R=301]
</IfModule>
'''


def ersetze(text, name, inhalt, pfad):
    muster = re.compile(r'(?m)^([ \t]*)# BEGIN ' + re.escape(name) + r'[^\n]*\n.*?^[ \t]*# END ' + re.escape(name) + r'[^\n]*\n', re.S)
    m = muster.search(text)
    if not m:
        sys.exit(f'{pfad}: Bereich "# BEGIN {name}" … "# END {name}" fehlt')
    einzug = m.group(1)
    neu = f'{einzug}# BEGIN {name} (erzeugt von werkzeuge/generator/sicherheit_header.py, nicht von Hand ändern)\n' + inhalt + f'{einzug}# END {name}\n'
    return text[:m.start()] + neu + text[m.end():]


for site in ['nalvo', 'tessaro']:
    pfad = os.path.join(ROOT, site, '.htaccess')
    text = open(pfad, encoding='utf-8').read()
    text = ersetze(text, 'Sicherheits-Header', header_block(site), pfad)
    text = ersetze(text, 'Weiterleitung', redirect_block(site), pfad)
    with open(pfad, 'w', encoding='utf-8') as f:
        f.write(text)
