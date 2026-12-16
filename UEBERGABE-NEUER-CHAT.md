# Übergabe an einen neuen Chat (Stand 16.12.2026, nach Umbenennung und drei Qualitätsrunden)

Dieses Dokument ist der Einstieg. Regeln und Arbeitsweise in Kurzform stehen in `CLAUDE.md` (lädt Claude Code automatisch); die Startnachricht für einen neuen Chat steht in `STARTNACHRICHT.txt`. Danach in dieser Reihenfolge lesen: `UEBERGABE.md` (Arbeitsweise, Abschnitte 3–9, Verlauf Punkt 23),
`DESIGN.md` (gültiges Designsystem), `PROJEKT-BRIEF.md` (Fakten, Textregeln, TODO-Liste), `RECHTLICHE-PRUEFLISTE.md`,
`werkzeuge/AUFTRAG-ORIGINAL.md` (Grundregeln), bei Bedarf `audits/` und `BILDNACHWEIS.md`.

## 1. Stand in fünf Sätzen

> **Namenswechsel am 15.12.2026:** Nalvo heißt jetzt **Ruftakt** (Domain `ruftakt.de`), Tessaro läuft unter `tessaro-studio.de`, weil nalvo.de und tessaro.de vergeben sind (`NAMENSVORSCHLAEGE.md`). Ordner, Dateinamen und technische Kennungen heißen weiter `nalvo`. Ältere Abschnitte und Dokumente sagen noch „Nalvo“; gemeint ist Ruftakt.

Zwei statische Firmen-Websites von Felix Docter, Nalvo (KI-Telefonie für Makler) und Tessaro (Webdesign-Studio), sind am 15.12.2026
vollständig neu gestaltet: Nalvo in der Welt „Abendbüro mit Exposé“, Tessaro in der Welt „Modellbau auf der Studio-Bühne“ (Wahl des Inhabers aus je drei Entwürfen).
Alle Phasen des Auftrags `werkzeuge/PROMPT-NEUGESTALTUNG-2.md` sind abgearbeitet: Recherche, Entwürfe, Bildwelt (41 KI-Fotos), Designsystem, Bau, Audits, Tests, Apps, Vorschauen.
Die Vorab-Version ist öffentlich auf GitHub Pages, die echten Domains (nalvo.de, tessaro.de bei ALL-INKL) sind noch nicht eingerichtet.
Hell ist der Standard, Dunkel nur nach eigener Wahl über den Schalter (Wunsch des Inhabers).
Der Demo-Modus bei Nalvo ist an; `werkzeuge/live-schalten.py` wurde nicht ausgeführt.

## 2. Adressen

| Was | Wo |
|---|---|
| Repository (öffentlich) | https://github.com/FelDoc/Firma, Zweig `main` (Pages) und `claude/determined-goodall-3obmkz` |
| Vorab-Version Nalvo | https://feldoc.github.io/Firma/nalvo/ |
| Vorab-Version Tessaro | https://feldoc.github.io/Firma/tessaro/ |
| claude.ai-Vorschau Ruftakt (vorher Nalvo) | https://claude.ai/artifact/45jZ8FDUp8v8wCkoiTbAwR (Slug 18f49da6-4ff7-416f-8dfa-ccfe721e6428, Version 1797447909-72af) |
| claude.ai-Vorschau Tessaro | https://claude.ai/artifact/GRNV3HogNP7onj6iSLyMrm (Slug 7ce02b86-6949-42fd-a124-2a1b9b92d866, Version 1797447911-d5d3) |
| claude.ai App-Vorschau | https://claude.ai/artifact/QRnDXsam2X4Rbp4xtWhK1q (Slug bdb7e7b1-b3d1-4a9c-916b-9558bacd1ee8, Version 1797406763-7b07) |
| Figma | https://www.figma.com/design/uZRZZAjIWWbFd1bRjuKnSI („Nalvo & Tessaro – Neugestaltung“: Entwürfe, Bilder, Variablen, Textstile, Komponenten) |

Die claude.ai-Vorschauen gehören dem Inhaber. Nach Änderungen nur geänderte Dateien hochladen (`python3 werkzeuge/vorschau-bauen.py`,
dann `list_files` + `publish_files` mit aktueller Version; Versionen vorher mit `get_artifact` prüfen, die Zahlen oben können veraltet sein).

## 3. Arbeitsweise (Kurzfassung, Details in UEBERGABE.md Abschnitt 3)

- HTML nur über `werkzeuge/generator/*.py`, danach `cd werkzeuge/generator && PYTHONDONTWRITEBYTECODE=1 python3 erzeugen.py`. CSS/JS in `*/assets/` direkt (lesbare Quellen); eingebunden werden die `*.min.css`/`*.min.js`, die `werkzeuge/minifizieren.py` mit esbuild erzeugt. `erzeugen.py` ruft das Skript selbst auf; ohne esbuild (`NODE_MODULES=<pfad>`) bricht es ab, sobald eine Quelle geändert wurde.
- CSS je Website: `style.css` (System, Kopf, Fuß, Bausteine), `home.css` (nur Startseite), `pages.css` (Unterseiten). JS: `main.js` (Funktionen), `motion.js` (lädt Lenis/GSAP aus `assets/vendor/` nur bei Bedarf).
- Bilder: `pic(name, alt, sizes, cls, eager, mobile)` aus `werkzeuge/generator/bilder.py`; Dateien `*/assets/img/<name>-<breite>.avif/.webp`; Quellen, Alt-Texte, Prompts in `werkzeuge/bilder-quelle/<marke>/BILDER.json`. Neue Bilder in `BILDNACHWEIS.md` eintragen.
- Tessaro-3D: Quelle `werkzeuge/stage/stage-src.js`, bauen mit `NODE_MODULES=<pfad zu node_modules mit three und esbuild> sh werkzeuge/stage/build.sh` → `tessaro/assets/stage.js`.
- Nalvo-WebGL: `nalvo/assets/hero-gl.js` (Telefonposition über `data-phone` am Hero).
- WebGL läuft nur mit Grafikbeschleunigung; in Test-Browsern (Software-Renderer) erscheint das Ersatzfoto. Für Screenshots mit Szene `?gl=1` an die Startseiten-Adresse hängen.
- Nach jedem Arbeitsschritt committen; Push auf `main` veröffentlicht automatisch die Vorab-Version (`.github/workflows/pages.yml`, Build `werkzeuge/pages-bauen.py`).
- Commits mit expliziten Pfaden; `*/stats/config.php`, `*/stats/data/`, `nalvo/api/data/bookings.php`, `upload/`, `vorschau*/` sind ignoriert und dürfen nie ins Repository (es ist öffentlich).

## 4. Verbindliche Grenzen

- `werkzeuge/live-schalten.py` nie ausführen (erst nach Anlage der vier Postfächer und auf ausdrücklichen Wunsch).
- `*/stats/config.php` nie öffnen, ausgeben, ändern oder committen.
- Nichts erfinden (keine Kunden, Zahlen, Preise außer den genannten, keine Bewertungen); Beispielansichten sichtbar „Beispiel mit Musterdaten“.
- Rechtsseiten inhaltlich nicht ändern; nötige Änderungen in `RECHTLICHE-PRUEFLISTE.md` für den Anwalt vermerken.
- Zur Laufzeit nichts von fremden Servern laden; Sie-Form, keine Ausrufezeichen, Nalvo „wir“, Tessaro „ich“, Rechtstexte „wir“.
- KI-Bilder nie als Team, Kunden oder Felix ausgeben.

## 4a. Neu seit 15.12.2026 abends (Details UEBERGABE.md, Verlauf Punkt 24)

- Nalvo heißt **Ruftakt** (ruftakt.de), Tessaro läuft unter **tessaro-studio.de**; beide Domains am 16.12. frei, noch nicht bestellt.
- CSS/JS minifiziert und mit Inhalts-Stempel (`?v=`); Werkzeuge `minifizieren.py`, `generator/versionen.py`, `upload-bauen.py`, `live-pruefen.py`, `marke-umbenennen.py`.
- Ruftakt startet hell auch im Hero (Tagesfoto); Tessaro-Bühne ruhig beim Scrollen, Überschriften nicht mehr zu eng.
- Design-Review (25 Befunde), Feinschliff-Runden 1–5 (zuletzt deutsche Typografie, Geräte hoch/quer, Kontrastmodus, Druck, Meta je Seite), Lighthouse-Runde, Textredaktion, Abschlussprüfung (230 Aufnahmen).
- Freie CC0-Fotos geprüft und verworfen (Begründung unten in Abschnitt 6).

## 4b. KI-Telefonassistent (16.12.2026)

In Vapi angelegt: Assistent „Ruftakt Makler-Assistent (Demo)“ (`822c5d3c-c4a1-4a74-9fc1-75d7efe8d66e`), Werkzeuge Durchstellen
(an +49 160 5006190) und Gesprächsende, drei Testfälle (Ordner `ruftakt/demo`). Systemanweisung als Quelle: `werkzeuge/telefon/prompt.md`
(bei Änderungen dort pflegen und per `update_assistant` übertragen). Gesprächsnotiz per E-Mail: `nalvo/api/anruf.php`
(Geheimnis-Datei `nalvo/api/anruf-geheimnis.php`, nie im Repository). **Offen:** Telefonnummer (kostenlose Vapi-Nummer = US, nur
eingehend; deutsche Nummer über Telnyx/Twilio/DIDWW kostet), Aufzeichnung im Dashboard ausschalten, Server-URL setzen. Alles in
`werkzeuge/telefon/ANLEITUNG.md`. Test-Anruf auf das Handy erst mit importierter Nummer möglich.

## 4c. E-Mail-Automatisierung (16.12.2026)

`nalvo/api/postfach.php` (+ `postfach-lib.php`): liest ein Postfach per IMAP (eigener Client, keine PHP-Erweiterung nötig), sortiert neue
Mails regelbasiert nach Thema (Besichtigung, Verkauf/Bewertung, Mieter, Rückruf, Termin, Unterlagen, Sonstiges, Newsletter, Abwesenheit),
erkennt Dringendes (Fähnchen), zieht Telefon/Objekt/Adresse/Terminwünsche heraus, legt Antwortentwürfe im Entwürfe-Ordner ab
(nie automatisch senden) und schickt eine Übersicht per Mail. Einrichtung: `werkzeuge/postfach/ANLEITUNG.md` – in
`nalvo/api/postfach-config.php` (aus der Vorlage, nie im Repository) nur E-Mail, App-Passwort und Cron-Schlüssel eintragen; der
IMAP-Server folgt aus der Domain. Test: `python3 werkzeuge/tests/postfach-test.py <ordner>` (lokaler Dovecot, 13 Test-Mails,
alle Prüfungen bestanden). Gegen iCloud noch nicht getestet (App-Passwort fehlt). Rechtliches: Prüfliste Punkt 25.

## 4d. 3D-Startbereiche (16.12.2026)

Fünf Entwürfe (Übersicht: claude.ai-Seite „3D-Header: Entwürfe zur Auswahl“, Slug 7e28e0d4-84b2-414c-90c1-51b137f4d78c; Prototypen in
`entwuerfe/3d/`). Gewählt und eingebaut: **Ruftakt R3 „Telefon“** (`werkzeuge/stage/ruftakt-stage-src.js`, bauen mit
`werkzeuge/stage/build-ruftakt.sh` → `nalvo/assets/stage.js`, Standbilder `ruftakt-szene*` mit `ruftakt-standbild.mjs`) und **Tessaro T1
„Baukasten“** (`werkzeuge/stage/stage-src.js`, `build.sh` → `tessaro/assets/stage.js`, Standbilder `szene-logo*`). Beide laden nur mit echter
Grafik im Leerlauf, Standbild als Rückfall und für reduzierte Bewegung; Ruftakt mit Pause-Knopf. Das Tagesfoto `hero-tag` und `hero-gl.js` sind entfallen.

## 5. Prüfstand am Ende (Details in `audits/`)

| Prüfung | Ergebnis |
|---|---|
| axe-core | 0 Verstöße auf allen 23 Seiten (1440/390, hell/dunkel, mit/ohne reduzierte Bewegung) |
| Lighthouse | mobil 97–100, Desktop 100; Barrierefreiheit, Best Practices, SEO überall 100 (`audits/lighthouse.md`) |
| Funktionen | Terminbuchung (Demo und live in Kopie), 409 bei Doppelbuchung, Postfach, Anrufprotokoll, Sprechtest, Stil-Wähler, Kontaktformular, Unternehmer-Häkchen (Browser und Server), Statistik-Schalter, Hell/Dunkel, Menü, Skip-Link, 1.051 Links – alles bestanden |
| GitHub Pages | alle 23 Seiten ohne 404 und ohne Konsolenfehler, noindex, robots Disallow |
| Gate design-taste-frontend | nicht bestanden: 53 offene Befunde je Website nach 2 Runden; Begründung und Gruppen in `audits/gate.md` |
| Nicht testbar hier | echte Geräte, Safari, Android-Build (dl.google.com gesperrt), iOS-Build (Mac nötig) |

## 6. Offene Punkte

- **Sicherheitsprüfung (16.12.2026):** Pull Request https://github.com/FelDoc/Firma/pull/1 (Branch `claude/relaxed-albattani-slo60t`) behebt die Funde eines Red-Team-Tests (Formulare, CSRF, Kalender-Flutung, CSP/HSTS, Apps). Details in `UEBERGABE.md`, Verlauf Punkt 26. Bis zum Merge gelten diese Fixes nicht auf `main`.

**Vom Inhaber zu liefern oder zu entscheiden** (vollständig: `PROJEKT-BRIEF.md` „Fehlende Inhalte“, `RECHTLICHE-PRUEFLISTE.md`):
- Umgestellt auf **Ruftakt** (`ruftakt.de`) und `tessaro-studio.de`. Offen: beide Domains bestellen (am 15.12.2026 frei) und Markenrecherche „Ruftakt“/„Tessaro“ (DPMA/EUIPO).
- Danach Domains bestellen, ALL-INKL einrichten, vier Postfächer anlegen, dann erst `live-schalten.py`. Pakete: `werkzeuge/upload-bauen.py`, Prüfung nach dem Upload: `werkzeuge/live-pruefen.py https://<domain>/`.
- Anwaltliche Prüfung (neu: Punkte 20–22 ff. der Prüfliste: GitHub Pages/DPF, Impressum „Schriftarten, Bilder und Bibliotheken“, entfallener Intro-Eintrag, Präzisierung Barrierefreiheit, ob der Bildnachweis verlinkt sein muss).
- **Freie Fotos aus dem Internet geprüft und verworfen (15./16.12.2026):** Wunsch war „keine urheberrechtlich geschützten Bilder“, also nur CC0/gemeinfrei.
  Ergebnis: Openverse (StockSnap, Wikimedia) liefert kaum Treffer; Flickr-„CC0“ enthielt Agentur-Renderings (Lizenzwäsche, rechtlich unsicher);
  Wikimedia Commons liefert unter CC0/gemeinfrei für Innenräume fast nur historisches Material (Gemälde, alte S/W-Fotos). Unsplash/Pexels sind
  nicht CC0. Die KI-Bilder bleiben deshalb, bis eigene Fotos kommen (dazu ein Fotograf vor Ort oder eigene Aufnahmen; Liste unten).
  Werkzeuge der Suche (nur lokal, nicht im Repo): Openverse-API und Commons-API mit Filter haswbstatement:P275=Q6938433.
- Echte Fotos statt KI-Platzhalter: vor allem ein Porträt von Felix (Tessaro „Über mich“), das eigene Büro (Nalvo-Hero), echte Kundenprojekte.
- Markenrecherche, AVVs, Gewerbe/USt-IdNr., Versicherung, Nalvo-Preise, onOffice-Status, Bundle-IDs und Store-Konten.

**Technisch möglich, noch nicht gemacht:**
- `stage.js` ist 532 KB (134 KB gzip) und wird nur auf Geräten mit Grafikbeschleunigung im Leerlauf geladen.
- Kaufschriften als Option (Vorschläge mit Preisen in `DESIGN.md` Abschnitt 4).
- Figma: Dunkelmodus nur als Variablengruppe, weil der Tarif einen Modus erlaubt.
- Higgsfield ist nur lesend verbunden (für Videos den vollen Konnektor einrichten: https://higgsfield.ai/mcp?tab=claude).
- Gate-Befunde der Gruppe „Hausregeln“ nur auf ausdrücklichen Wunsch angehen (würde die gewählten Entwürfe verändern).

## 7. Umgebung (für Claude Code in der Cloud)

- Websites starten: `cd nalvo && php -S 127.0.0.1:8803` und `cd tessaro && php -d sendmail_path=$PWD/../werkzeuge/tests/fakesendmail.sh -S 127.0.0.1:8804`. Nach einem Neustart der Umgebung laufen sie nicht mehr, dann neu starten.
- Live-Test der Terminbuchung nur in einer Kopie mit `demo: false` (Port 8805), nie im echten `nalvo/api/data/`. Das Tessaro-Formular sperrt nach 5 Anfragen pro Stunde (Sperrdatei `/tmp/tessaro-kontakt-*.json`).
- Testreste danach löschen: `werkzeuge/tests/mails.log`, `*/stats/data/2026-*.php` (nicht die `.htaccess`, nie `config.php`).
- Node 24 für die Apps als Tarball von nodejs.org in den Scratchpad laden und per PATH voranstellen; Bibliotheken (three, esbuild, Lighthouse, axe-core) per npm im Scratchpad.
- Lighthouse: `CHROME_PATH=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`, `--chrome-flags="--headless=new --no-sandbox"`; nicht parallel zu anderen schweren Läufen messen.
- GitHub: Pages-Einstellungen sind über den Proxy gesperrt (nur der Inhaber kann sie ändern); Workflow-Läufe mit `gh api repos/FelDoc/Firma/actions/runs` prüfen.
- Das Übergabe-ZIP enthält keinen `.git`-Ordner; der Verlauf liegt auf GitHub. Für einen neuen Chat am einfachsten das Repository klonen und den lokalen Ordner `recherche-2/*/` (Screenshots fremder Seiten, nur lokal) aus dem ZIP ergänzen.
