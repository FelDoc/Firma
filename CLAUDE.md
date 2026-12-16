# Projekt Ruftakt & Tessaro – Anweisungen für jeden neuen Chat

Diese Datei lädt Claude Code automatisch. Sie ersetzt das Kopieren von Übergabe-Texten: Der aktuelle Stand steht immer im Repository.

## Zuerst lesen (in dieser Reihenfolge)

1. `UEBERGABE-NEUER-CHAT.md` – Einstieg, aktueller Stand, Adressen, offene Punkte
2. `UEBERGABE.md` – Arbeitsweise (Abschnitte 3–9) und Verlauf (Punkt 23 ff.)
3. `DESIGN.md`, `PROJEKT-BRIEF.md`, `RECHTLICHE-PRUEFLISTE.md`, `werkzeuge/AUFTRAG-ORIGINAL.md`; bei Bedarf `audits/`, `BILDNACHWEIS.md`

## Kurzfassung

- Zwei statische Firmen-Websites von Felix Docter: **Ruftakt** (früher Nalvo; KI-Telefonie für Immobilienmakler; Ordner `nalvo/`,
  Domain ruftakt.de) und **Tessaro** (Webdesign-Studio; Ordner `tessaro/`, Domain tessaro-studio.de). Beide Domains noch nicht bestellt.
- Vorab-Version: https://feldoc.github.io/Firma/ (Push auf `main` veröffentlicht automatisch).
- Sprache: Deutsch. Der Inhaber arbeitet gern ohne Rückfragen; Entscheidungen selbst treffen und begründen.

## Verbindliche Regeln

- `werkzeuge/live-schalten.py` nie ausführen (Demo-Modus bleibt an), außer der Inhaber verlangt es ausdrücklich.
- `*/stats/config.php` nie öffnen, ausgeben, ändern oder committen. Nie ins Repository: `*/stats/data/`, `nalvo/api/data/bookings.php`,
  `upload/`, `vorschau*/` (das Repository ist öffentlich).
- Nichts erfinden (keine Kunden, Zahlen, Preise außer den genannten, keine Bewertungen). Beispielansichten sichtbar „Beispiel mit Musterdaten“.
- Rechtsseiten inhaltlich nicht ändern; nötige Änderungen in `RECHTLICHE-PRUEFLISTE.md` für den Anwalt vermerken.
- Sie-Form, keine Ausrufezeichen; Ruftakt „wir“, Tessaro „ich“. KI-Bilder nie als Team, Kunden oder Felix ausgeben.
- Zur Laufzeit nichts von fremden Servern laden. Fotos aus dem Internet nur mit CC0/gemeinfrei (Suche dazu siehe Übergabe, Abschnitt 6).
- Hell ist Standard, Dunkel nur über den Schalter. Funnel Display (Tessaro) nicht enger als `letter-spacing: -0.02em`.

## Arbeitsweise

- HTML nur über `werkzeuge/generator/*.py`; bauen mit
  `NODE_MODULES=<node_modules mit esbuild> PYTHONDONTWRITEBYTECODE=1 python3 werkzeuge/generator/erzeugen.py`
  (minifiziert CSS/JS und setzt `?v=`-Stempel; ohne esbuild nur Prüfung). CSS/JS-Quellen in `*/assets/` direkt bearbeiten.
- Tessaro-3D: `werkzeuge/stage/stage-src.js`, bauen mit `NODE_MODULES=… sh werkzeuge/stage/build.sh` (three 0.187 + esbuild).
- Testen: `cd nalvo && php -S 127.0.0.1:8803`, `cd tessaro && php -d sendmail_path=$PWD/../werkzeuge/tests/fakesendmail.sh -S 127.0.0.1:8804`;
  Skripte in `werkzeuge/tests/` (functest, links, a11y, pwatest). Playwright mit `chromium.launch({ args: ['--no-proxy-server'] })`.
  Testreste löschen: `werkzeuge/tests/mails.log`, `*/stats/data/2026-*.php`.
- Nach jedem Arbeitsschritt mit expliziten Pfaden committen und auf `main` pushen. Danach die drei claude.ai-Vorschauen
  (Slugs in `UEBERGABE-NEUER-CHAT.md`, Abschnitt 2) mit `python3 werkzeuge/vorschau-bauen.py` und `publish_files` aktualisieren
  (nur geänderte Dateien, Version vorher mit `get_artifact` holen).
- Am Ende jeder Sitzung `UEBERGABE-NEUER-CHAT.md` (Stand, Versionen, offene Punkte) und den Verlauf in `UEBERGABE.md` nachführen –
  dann ist die nächste Übergabe automatisch aktuell.

## Nicht im Repository (bei Bedarf aus dem Übergabe-ZIP)

- `nalvo/stats/config.php`, `tessaro/stats/config.php` (Statistik-Passwörter; nur für den Livegang nötig)
- `recherche-2/nalvo/`, `recherche-2/tessaro/` (Screenshots fremder Seiten, nur Recherche)
