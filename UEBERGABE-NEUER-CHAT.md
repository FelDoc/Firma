# Übergabe an einen neuen Chat (Stand 16.12.2026 spätabends)

Dieses Dokument ist der Einstieg; alles Nötige liegt im Repository **FelDoc/Firma, Zweig `main`**. Kurzregeln lädt Claude Code automatisch
aus `CLAUDE.md`. Danach bei Bedarf: `UEBERGABE.md` (Arbeitsweise Abschnitte 3–9, Verlauf Punkte 1–25), `DESIGN.md` (Designsystem),
`PROJEKT-BRIEF.md` (Fakten, Textregeln), `RECHTLICHE-PRUEFLISTE.md` (für den Anwalt, Punkte 1–25), `audits/`, `BILDNACHWEIS.md`.
Startnachricht für einen neuen Chat: `STARTNACHRICHT.txt`.

## 1. Stand in sechs Sätzen

Zwei statische Firmen-Websites von Felix Docter: **Ruftakt** (früher „Nalvo“; KI-Telefonie und E-Mail-Automatisierung für Immobilienmakler;
Ordner und technische Kennungen heißen weiter `nalvo`) in der Welt „Abendbüro mit Exposé“, und **Tessaro** (Webdesign-Studio, Ich-Form) in der
Welt „Modellbau auf der Studio-Bühne“. Beide sind gestaltet, in fünf Feinschliff-Runden und mehreren Prüfungen poliert und haben seit heute je eine
3D-Szene im Startbereich (Ruftakt: Tischtelefon „R3“, Tessaro: „Baukasten T1“, vom Inhaber aus fünf Entwürfen gewählt).
Die Domains ruftakt.de und tessaro-studio.de sind frei, aber **noch nicht bestellt**; live ist nur die Vorab-Version auf GitHub Pages.
Für Ruftakt sind zusätzlich ein **KI-Telefonassistent** (Vapi, getestet per Simulation, noch ohne Telefonnummer) und eine
**E-Mail-Automatisierung** (PHP/IMAP, getestet mit lokalem Testpostfach, noch ohne echtes Postfach) gebaut.
Hell ist Standard; der Demo-Modus der Terminbuchung ist an, `werkzeuge/live-schalten.py` wurde nie ausgeführt.

## 2. Adressen

| Was | Wo |
|---|---|
| Repository (öffentlich) | https://github.com/FelDoc/Firma – Zweig `main` (veröffentlicht automatisch auf Pages); Arbeitszweige `claude/…` nur für Zwischenstände |
| Vorab-Version | https://feldoc.github.io/Firma/nalvo/ und https://feldoc.github.io/Firma/tessaro/ (noindex) |
| claude.ai-Vorschau Ruftakt | https://claude.ai/artifact/45jZ8FDUp8v8wCkoiTbAwR (Slug 18f49da6-4ff7-416f-8dfa-ccfe721e6428, Version 1797455410-1d70) |
| claude.ai-Vorschau Tessaro | https://claude.ai/artifact/GRNV3HogNP7onj6iSLyMrm (Slug 7ce02b86-6949-42fd-a124-2a1b9b92d866, Version 1797455412-7544) |
| claude.ai App-Vorschau | https://claude.ai/artifact/QRnDXsam2X4Rbp4xtWhK1q (Slug bdb7e7b1-b3d1-4a9c-916b-9558bacd1ee8, Version 1797455516-9a22, mit 3D-Startbereichen als Standbild) |
| claude.ai 3D-Entwürfe | https://claude.ai/artifact/GaZsBic7bYZcVDB547TLM9 (Slug 7e28e0d4-84b2-414c-90c1-51b137f4d78c; fünf Prototypen, Quelle `entwuerfe/3d/`) |
| Figma | https://www.figma.com/design/uZRZZAjIWWbFd1bRjuKnSI (Entwürfe, Bilder, Variablen, Komponenten; Stand vor der Umbenennung) |
| Vapi (Telefonassistent) | Assistent `822c5d3c-c4a1-4a74-9fc1-75d7efe8d66e`, Werkzeuge `b0d94796-…` (Durchstellen an +49 160 5006190) und `82098727-…` (Ende), Simulationen Ordner `ruftakt/demo`; Konnektor „Vapi MCP“ |

Die claude.ai-Seiten gehören dem Inhaber und sind privat. Versionen vor jedem Hochladen mit `get_artifact` prüfen (die Zahlen oben können
veraltet sein), dann `python3 werkzeuge/vorschau-bauen.py` und nur geänderte Dateien mit `publish_files` hochladen.

## 3. Arbeitsweise (Kurzfassung; Details `UEBERGABE.md` Abschnitt 3 und `CLAUDE.md`)

- HTML nur über `werkzeuge/generator/*.py`; bauen mit `NODE_MODULES=<node_modules mit esbuild> PYTHONDONTWRITEBYTECODE=1 python3 werkzeuge/generator/erzeugen.py`.
  Das minifiziert CSS/JS (`werkzeuge/minifizieren.py`, Stand in `werkzeuge/min-stand.json`), erzeugt Seiten, `sw.js`, Sitemap und setzt `?v=`-Inhaltsstempel
  (`generator/versionen.py`). Ohne esbuild bricht es ab, sobald eine CSS/JS-Quelle geändert wurde.
- CSS/JS-Quellen direkt in `*/assets/` (`style.css`, `home.css`, `pages.css`, `main.js`, `motion.js`); eingebunden werden die `.min`-Fassungen.
- Typografie-Filter `typo()` in `nalvo_shell.py`/`tessaro_shell.py` setzt geschützte Leerzeichen und Striche im sichtbaren Text (nicht auf Rechtsseiten).
- Bilder: `pic()` aus `werkzeuge/generator/bilder.py`, Dateien `*/assets/img/<name>-<breite>.avif/.webp`, Quellen und Prompts in
  `werkzeuge/bilder-quelle/<marke>/BILDER.json`, neue Bilder in `BILDNACHWEIS.md`.
- **3D-Szenen** (three.js 0.187, nur mit echter Grafik im Leerlauf geladen; `?gl=1` erzwingt sie in Test-Browsern mit Software-Grafik):
  Tessaro `werkzeuge/stage/stage-src.js` → `sh werkzeuge/stage/build.sh` → `tessaro/assets/stage.js`;
  Ruftakt `werkzeuge/stage/ruftakt-stage-src.js` → `sh werkzeuge/stage/build-ruftakt.sh` → `nalvo/assets/stage.js`, Standbilder mit `ruftakt-standbild.mjs`.
  Beide brauchen `NODE_MODULES` mit `three@0.187` und `esbuild`. Standbilder sind Rückfall und erstes Bild (deckungsgleich mit der Szene).
- Telefonassistent: Systemanweisung `werkzeuge/telefon/prompt.md` ist die Quelle; Änderungen dort und per Vapi `update_assistant` übertragen,
  danach die drei Simulationen laufen lassen (`run_simulations`, Transport `vapi.webchat`). Anleitung `werkzeuge/telefon/ANLEITUNG.md`.
- E-Mail-Automatisierung: `nalvo/api/postfach.php` + `postfach-lib.php`, Vorlage `postfach-config.beispiel.php`, Anleitung `werkzeuge/postfach/ANLEITUNG.md`,
  Test `python3 werkzeuge/tests/postfach-test.py <ordner>` (richtet Dovecot lokal ein; vorher `apt-get install -y dovecot-imapd`).
- Livegang: `werkzeuge/upload-bauen.py` (Pakete), `werkzeuge/live-pruefen.py https://<domain>/` (Prüfung nach Upload), `HOSTING-ALL-INKL.md`.
- Nach jedem Arbeitsschritt mit expliziten Pfaden committen und auf `main` pushen; danach Vorschauen und diese Datei nachführen.

## 4. Verbindliche Grenzen

- `werkzeuge/live-schalten.py` nie ausführen (erst nach Anlage der Postfächer und auf ausdrücklichen Wunsch).
- Nie öffnen, ausgeben oder committen: `*/stats/config.php`. Nie ins Repository: `*/stats/data/`, `nalvo/api/data/bookings.php`,
  `nalvo/api/anruf-geheimnis.php`, `nalvo/api/postfach-config.php`, `nalvo/api/data/postfach-stand.php`, `upload/`, `vorschau*/` (alle in `.gitignore`).
- Passwörter und Schlüssel nie im Chat erfragen; der Inhaber trägt sie selbst in die Dateien ein.
- Nichts erfinden; Rechtsseiten inhaltlich nicht ändern (Prüfung mit dem Textvergleich unten); KI-Bilder nie als Team, Kunden oder Felix ausgeben.
- Kostenpflichtiges nicht buchen; kostenlose Alternative suchen oder weglassen (Wunsch des Inhabers).

## 5. Prüfstand (16.12.2026 abends)

| Prüfung | Ergebnis |
|---|---|
| axe-core (`werkzeuge/tests/a11y.js`) | 0 Verstöße auf allen 23 Seiten, 1440/390, hell/dunkel |
| Funktionen (`functest.js`) | Terminbuchung inkl. 409 bei Doppelbuchung, Kontaktformular, Hell/Dunkel, Menü/Escape, Skip-Link – bestanden |
| Links (`links.js`) / Offline (`pwatest.js`) | 1.051 Links ohne Fehler / Offline-Seiten beider Websites erreichbar |
| Überlauf | keiner auf 23 Seiten bei 1440/1024/768/390/320 hell/dunkel; Geräte iPhone/Pixel/iPad hoch und quer, Zoom 200 % |
| Lighthouse (`audits/lighthouse.md`) | Desktop 100, mobil 98–100 (Rest nur fehlende Kompression des lokalen Servers); Ruftakt-Startseite mit 3D mobil 99 |
| Rechtstexte | Sichtbarer Text aller Rechtsseiten wortgleich zum Stand vom 15.12. (bis auf Name/Domain) |
| Apache 2.4 + PHP 8.3 | Upload-Pakete beider Websites: `live-pruefen.py` 221 bzw. 216 Prüfungen bestanden |
| Telefonassistent | 3 Simulationen × 3 Läufe: alle inhaltlichen Kriterien bestanden (KI-Hinweis im Chat-Test nicht messbar, steht fest im ersten Satz) |
| E-Mail-Automatisierung | 13 Test-Mails, alle Prüfungen bestanden (Kategorien, Entwürfe, Threading, ungelesen bleibt, keine Dubletten, 403 ohne Schlüssel) |
| Nicht testbar hier | echte Grafikhardware für 3D, Safari/echte Geräte, echter Anruf, echtes Postfach, Android/iOS-Build |

## 6. Offene Punkte

- **Sicherheitsprüfung (16.12.2026):** Pull Request https://github.com/FelDoc/Firma/pull/1 (Branch `claude/relaxed-albattani-slo60t`) behebt die Funde eines Red-Team-Tests (Formulare, CSRF, Kalender-Flutung, CSP/HSTS, Apps). Details in `UEBERGABE.md`, Verlauf Punkt 29. Bis zum Merge gelten diese Fixes nicht auf `main`.

**Vom Inhaber:**
- Domains ruftakt.de und tessaro-studio.de bestellen, Markenrecherche „Ruftakt“ (DPMA/EUIPO), ALL-INKL einrichten (`HOSTING-ALL-INKL.md`).
- Telefon: im Vapi-Dashboard **Aufzeichnung ausschalten** (Pflicht, ging über die Schnittstelle nicht), Telefonnummer besorgen (kostenlose Vapi-Nummer
  ist US und nur eingehend; deutsche Nummer über Telnyx/Twilio/DIDWW kostet), Server-URL + Geheimnis setzen (`werkzeuge/telefon/ANLEITUNG.md`).
  Test-Anruf auf +49 160 5006190 oder 06022 812185 erst mit importierter Nummer möglich.
- E-Mail: App-spezifisches iCloud-Passwort erzeugen und selbst in `nalvo/api/postfach-config.php` eintragen, Cronjob bei ALL-INKL (`werkzeuge/postfach/ANLEITUNG.md`).
- Anwaltliche Prüfung (`RECHTLICHE-PRUEFLISTE.md`, neu: 23 Namenswechsel, 24 Telefonassistent, 25 E-Mail-Automatisierung).
- Eigene Fotos (Porträt, Büro, Kundenprojekte). Freie CC0-Fotos aus dem Internet wurden geprüft und verworfen (kaum Treffer, Flickr-„CC0“ mit
  Lizenzwäsche, Commons fast nur historisches Material); KI-Bilder bleiben bis dahin.
- Bitte die 3D-Szenen einmal auf echter Hardware (Rechner, Handy) ansehen; im Test lief nur Software-Grafik.

**Technisch offen:**
- In den Apps läuft keine 3D-Szene (Standbild); App-Vorschau und Store-Bilder sind auf dem Stand mit 3D-Startbereich.
- Druckansicht: Fußzeile bleibt ungeteilt; bei sehr vollen Seiten (Ruftakt Start, Datenschutz) steht sie allein auf der letzten Seite.
- Figma-Datei ist auf dem Stand vor Umbenennung und 3D. Aktualisierung ist vorbereitet (`werkzeuge/figma/ANLEITUNG.md`, rund 6 Aufrufe),
  scheiterte am 17.12. am Aufruflimit des Figma-Starter-Tarifs.
- Kaufschriften als Option (`DESIGN.md` Abschnitt 4); Gate-Befunde „Hausregeln“ nur auf ausdrücklichen Wunsch (`audits/gate.md`).
- E-Mail-Sortierung ist regelbasiert (keine KI); Outlook-Konten brauchen evtl. OAuth.

## 7. Umgebung für Claude Code in der Cloud (Einrichtung nach dem Klonen)

```bash
mkdir -p "$SCRATCH/nm" && cd "$SCRATCH/nm" && npm init -y >/dev/null && npm i esbuild three@0.187 axe-core@4
```
(`$SCRATCH` = Scratchpad-Ordner der Sitzung; danach überall `NODE_MODULES=$SCRATCH/nm/node_modules` und `AXE=$SCRATCH/nm/node_modules/axe-core/axe.min.js`.)

- Websites starten: `cd nalvo && php -S 127.0.0.1:8803` und `cd tessaro && php -d sendmail_path=$PWD/../werkzeuge/tests/fakesendmail.sh -S 127.0.0.1:8804`.
  Live-Test der Terminbuchung nur in einer Kopie mit `demo: false` auf Port 8805 (`functest.js` erwartet sie), nie im echten `nalvo/api/data/`.
- Playwright ist vorinstalliert; immer `chromium.launch({ args: ['--no-proxy-server'] })` (sonst blockiert der Proxy localhost), für 3D zusätzlich
  `'--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'` und `?gl=1`. Die Tests warten Animationen ab (Hell/Dunkel 500 ms, Menü 400 ms).
- Textvergleich der Rechtsseiten: alten Stand per `git worktree add <ordner> <commit>` auf 8813/8814 starten und den sichtbaren `main`-Text vergleichen.
- Apache-Test der Upload-Pakete: `apt-get install -y apache2 libapache2-mod-php`, vHost mit `AllowOverride All` und SSL (snakeoil), Pakete nach `/srv` kopieren
  (Apache darf den Scratchpad nicht lesen), dann `NO_PROXY=127.0.0.1 python3 werkzeuge/live-pruefen.py https://127.0.0.1:<port>/ --unsicher`.
- Lighthouse: `npm i lighthouse` im Scratchpad, `CHROME_PATH` = Chromium unter `/opt/pw-browsers/`, Flags `--headless=new --no-sandbox --no-proxy-server`, nie parallel messen.
- Testreste löschen: `werkzeuge/tests/mails.log`, `*/stats/data/2026-*.php` (nicht die `.htaccess`, nie `config.php`).
- Freie Bilddienste (Openverse, Wikimedia) drosseln die geteilte IP der Cloud stark; Wikimedia nur mit langsamen Abfragen.
- GitHub: Pages-Einstellungen kann nur der Inhaber ändern; Läufe mit `gh api repos/FelDoc/Firma/actions/runs` prüfen.
- Nicht im Repository: `*/stats/config.php` und `recherche-2/*/` (aus dem alten Übergabe-ZIP ergänzen, falls gebraucht).
