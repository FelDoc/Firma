# Firma

Websites von zwei Unternehmen von Felix Docter, als statische Seiten mit kleinen PHP-Skripten für den späteren Betrieb bei ALL-INKL:

- **Ruftakt** (`nalvo/`): KI-Telefonie und E-Mail-Automatisierung für Immobilienmakler
- **Tessaro** (`tessaro/`): Websites für Unternehmen

Die HTML-Seiten werden mit `PYTHONDONTWRITEBYTECODE=1 python3 werkzeuge/generator/erzeugen.py` erzeugt. Details zur Arbeitsweise stehen in `UEBERGABE.md`.

## Vorab-Version auf GitHub Pages

Bis zum Umzug auf die eigenen Domains sind beide Websites hier erreichbar (nicht für Suchmaschinen freigegeben):

- https://feldoc.github.io/Firma/nalvo/
- https://feldoc.github.io/Firma/tessaro/

Jeder Push auf `main` baut mit `werkzeuge/pages-bauen.py` eine statische Kopie ohne PHP, Statistik und Formularversand und veröffentlicht sie über `.github/workflows/pages.yml`.
