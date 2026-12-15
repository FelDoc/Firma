# Live-Adressen beider Websites. Nur hier ändern, dann erzeugen.py ausführen.
# Daraus entstehen canonical-Links, og:url/og:image, sitemap.xml und robots.txt.
DOMAIN = {
    'nalvo': 'https://ruftakt.de/',
    'tessaro': 'https://tessaro-studio.de/',
}


def url(site, slug=''):
    return DOMAIN[site] + (slug.strip('/') + '/' if slug else '')

# Sichtbare Kontaktadresse (Kopf, Fuß, Kontaktseite, Impressum). Bis zum Live-Schalten die bisherige Adresse;
# werkzeuge/live-schalten.py stellt sie auf kontakt@<domain> um, sobald die Postfächer bei ALL-INKL existieren.
KONTAKT = {
    'nalvo': 'felixdocter@icloud.com',
    'tessaro': 'felixdocter@icloud.com',
}
