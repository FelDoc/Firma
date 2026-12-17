# Übergabe: Nalvo und Tessaro (Websites, Web-Apps, Store-Apps)

Stand: 15.12.2026 (Neugestaltung 2). Dieses Dokument enthält alles, was ein neuer Chat zum Weiterarbeiten braucht.
Für einen neuen Chat zuerst `UEBERGABE-NEUER-CHAT.md` lesen. Lies danach `werkzeuge/AUFTRAG-ORIGINAL.md` (verbindliche Regeln), `DESIGN.md` (Designsystem seit der Neugestaltung), `PROJEKT-BRIEF.md` (Fakten) und die LIESMICH-Dateien.

## 1. Kurzfassung

Zwei fertige, statische Firmen-Websites für **Felix Docter** (Einzelunternehmen in Anmeldung, Bessenbach):

- **Nalvo**: KI-Telefonie und E-Mail-Automatisierung für Immobilienmakler. Hauptaktion „Beratungstermin buchen“.
- **Tessaro**: Webdesign-Agentur. Hauptaktion „Erstgespräch anfragen“.

Beide sind zusätzlich **installierbare Web-Apps (PWA)** und als **Capacitor-Projekte für App Store und Google Play** vorbereitet.
Alles ist mit Playwright geprüft (1440/1024/768/390/320 px, Hell/Dunkel, Links, Formulare), Barrierefreiheit mit axe-core ohne Verstöße.
Lighthouse lag vor der Design-Überarbeitung bei 99–100 und wurde danach nicht erneut gemessen.

Stand der Arbeit (Details in Abschnitt 7):
- Design-Prüfung beider Seiten durchgeführt und umgesetzt (Tessaro: Partikel-Logo wird zur Website-Skizze, kürzeres Intro, Ich-Form, echte Stil-Vorschauen; Nalvo: Terminbuchung Tag → Uhrzeit, mobiler Buchungsbutton, ehrlicher Sprechtest).
- Rechtliche Absicherung nach 19 Punkten: `RECHTLICHE-PRUEFLISTE.md` (Cookie-Seite, Barrierefreiheit, Erstattung, Unternehmer-Häkchen, cookielose Statistik mit gesetztem Passwort).
- Store- und PWA-Screenshots sind auf dem aktuellen Stand.
**Noch nicht live**: Eingestellt für **https://nalvo.de/** und **https://tessaro.de/** bei **ALL-INKL** (Anleitung `HOSTING-ALL-INKL.md`). Noch im Demo-Modus, bis die Postfächer `termine@nalvo.de` und `anfrage@tessaro.de` angelegt sind; dann `python3 werkzeuge/live-schalten.py`.

## 2. Ordner

```
Projekt/
├── UEBERGABE.md              dieses Dokument
├── DESIGN.md                 Designsystem beider Websites (Richtungen, Tokens, Typografie, Komponenten), verbindlich
├── PROJEKT-BRIEF.md          alle Fakten aus dem Projekt, Liste fehlender Inhalte [TODO]
├── RECHERCHE.md              Analyse von Referenz-Websites
├── PLAN.md                   ursprünglicher Plan (überholt, nur Verlauf)
├── HOSTING-ALL-INKL.md       Domain, SSL, Upload, Postfächer, Live-Schalten
├── RECHTLICHE-PRUEFLISTE.md  19 Rechtspunkte: was umgesetzt ist, was Felix noch tun muss
├── upload/                   fertige ZIPs zum Hochladen; neu packen: im Website-Ordner `zip -qr -X ../upload/<site>-upload.zip . -x LIESMICH.md`
├── nalvo/                    Website Nalvo (hochladbar), LIESMICH.md darin
│   ├── api/                  PHP-Terminbuchung: slots.php, book.php, config.php, lib.php, data/
│   ├── app/                  Seite „Als App installieren“ (PWA)
│   ├── manifest.webmanifest, sw.js   PWA
│   └── assets/               style.css, main.js, config.js, fonts/, Icons, og-image.png
├── tessaro/                  Website Tessaro (hochladbar), kontakt.php, LIESMICH.md darin
├── apps/                     Store-Apps (Capacitor 9), LIESMICH-APPS.md, STORE-TEXTE.md
│   ├── nalvo-app/, tessaro-app/   je ios/ (Xcode, SPM) und android/ (Gradle)
│   └── store/                fertige Store-Screenshots und Play-Grafik
├── werkzeuge/
│   ├── AUFTRAG-ORIGINAL.md   ursprünglicher Auftrag mit allen Regeln
│   ├── generator/            Python-Skripte, die alle HTML-Seiten erzeugen (erzeugen.py)
│   ├── grafik/               Playwright-Skripte für OG-Bilder, Icons, App-Ressourcen, Store-Screenshots
│   ├── tests/                Playwright-Testskripte (Screenshots, Links, Formulare, Überlauf)
│   ├── app-vorschau/         Quellseite der App-Vorschau (Handy-Rahmen + Store-Entwurf)
│   ├── statistik/            Quelle der cookielosen Besucherstatistik (hit.php, index.php), kopiert nach */stats/
│   ├── vorschau-bauen.py     baut die Ordner für die claude.ai-Vorschauen
│   └── live-schalten.py      Demo aus, Absender auf die Domains (--demo = zurück)
└── alte-versionen/           Ausgangsmaterial, NICHT verändern
```

## 3. So wird gearbeitet (wichtig)

### HTML nur über die Generatoren ändern
- Alle `index.html` beider Websites werden von `werkzeuge/generator/*.py` erzeugt. Wer eine HTML-Datei direkt ändert, verliert die Änderung beim nächsten Erzeugen.
- Ablauf: Generator-Datei ändern, dann vom Projektordner aus
  `python3 werkzeuge/generator/erzeugen.py`. Die Ausgabe landet in `nalvo/` und `tessaro/`. Der Pfad kommt aus dem Ort der Skripte, alternativ aus der Umgebungsvariable `PROJEKT_ROOT`.
- Zuordnung:
  - Kopf, Fuß und Menü: `nalvo_shell.py` bzw. `tessaro_shell.py` (Funktion `page()`)
  - Nalvo-Startseite: `nalvo_home.py`; die Postfach-Vorschau aus `nalvo_mail.py` wird dort eingesetzt
  - Nalvo-Unterseiten: `nalvo_pages.py`; das Anrufprotokoll aus `nalvo_calls.py` wird in die Leistungsseite eingesetzt
  - Rechtstexte: `nalvo_legal.py` bzw. `tessaro_legal.py`
  - Tessaro: `tessaro_home.py` und `tessaro_pages.py`
  - Tessaro-Abschluss je Seite: `closing('Überschrift')` aus `tessaro_shell.py`. Tessaro spricht in Ich-Form (Felix), Rechtstexte bleiben bei „wir“.
  - `domain.py`: `KONTAKT` = sichtbare E-Mail-Adresse (`page()` ersetzt damit `felixdocter@icloud.com` beim Schreiben); `live-schalten.py` stellt auf kontakt@… um.
  - `domain.py`: die Live-Adressen (einzige Stelle). Daraus canonical, `og:url`, `og:image` in `page()` und `seo_dateien.py` (`sitemap.xml`, `robots.txt`)
  - `app_pages.py` erzeugt die Seiten `/app/`, `manifest.webmanifest` und `sw.js` (Liste `PRECACHE` automatisch) und hängt das CSS der App-Seite an
- **`assets/style.css` und `assets/main.js` werden NICHT erzeugt**, sie werden direkt bearbeitet. Alle Stile (auch Postfach, Anrufprotokoll und App-Seite) stehen nur in `style.css`; die Generatoren hängen kein CSS mehr an. Tokens und Regeln: `DESIGN.md`.
- **Minifizierung**: Die Seiten binden `*.min.css` und `*.min.js` ein (style, home, pages, main, motion, Nalvo hero-gl). Erzeugt von `werkzeuge/minifizieren.py` mit esbuild, Stand der Quellen in `werkzeuge/min-stand.json`. `erzeugen.py` ruft es zuerst auf: mit esbuild (`NODE_MODULES=<pfad zu node_modules>` oder `ESBUILD=<pfad>`) wird neu minifiziert, ohne esbuild nur geprüft (Abbruch, wenn eine Quelle geändert wurde). `config.js` bleibt unminifiziert, weil `live-schalten.py` und `pages-bauen.py` sie per Muster ändern.

### Technische Eigenheiten
- **Hell/Dunkel** über das Attribut `data-mode` auf `<html>` (nicht `data-theme`, weil der claude.ai-Viewer `data-theme` selbst setzt und die Wahl überschrieb). Gemerkt in localStorage (`nalvo-theme`, `tessaro-theme`), zusätzlich in `window.name`, falls localStorage gesperrt ist. Das Kopf-Skript in `page()` setzt den Modus vor dem ersten Zeichnen.
- In beiden `style.css` steht `[hidden] { display: none !important; }`. Nicht entfernen, sonst werden Demo-Hinweise und Erfolgsmeldungen fälschlich angezeigt.
- Tessaro-Partikel: `Field` in `particles.js` (Canvas 2D). Zwei Formen aus denselben Partikeln: `LOGO` (3×3 Steine) und `WEB` (Website-Skizze, Rechtecke in Einheiten 40×30). Hero: Logo steht, ordnet sich dann zur Website um (`morph`); Maus schiebt Partikel weg, Klick wechselt Logo/Website (`toggle`). Intro ca. 3,5 s: Logo, Zoom in den mittleren Stein, blaue Blende, Überblenden. Farben aus `--blue`, `--orange`, `--stone`, `--text`, `--line-strong`, folgt Hell/Dunkel. Pausiert außerhalb des Sichtfelds und in Hintergrund-Tabs.
- Nalvo: Das Gesprächsprotokoll im Hero nutzt `.protocol`/`.pr-*`, Postfach und Anrufprotokoll `.app`/`.mail-*`. Die App-Installationsseite verwendet `pwa-*`. Unterseiten-Muster: `.page-hero`/`.ph-grid`, `.module`, `.tl` (Ablauf), `.console` (Sprechtest), `.booker` (Termin), `.legal-grid` (Rechtsseiten).
- Tessaro: Raster-Linien `.hero::before`/`.page-hero::before`, Leistungsverzeichnis `.svc-list`, Stil-Wähler `.picker`, Stil-Vorschauen `.sv[data-style]` (jeder Stil mit eigener Komposition, nur per CSS).
- **Bedienbare Vorschauen** (Postfach auf der Nalvo-Startseite `#postfach`, Anrufprotokoll auf der Leistungsseite `#anrufe`) teilen sich die Funktion `initInbox` in `nalvo/assets/main.js`, angesprochen über Datenattribute:
  - `data-inbox` am Fenster, optional `data-pace` (Millisekunden pro Animationsschritt)
  - `li[data-status][data-id][data-arrive]` in der Liste, `.mail-filter[data-filter]` mit `[data-count]`
  - `[data-view]` für die Detailansicht, `data-typing0` für den ersten Tipptext
  - `[data-step]` mit optionalem `data-typing` für die Reihenfolge der Ankunfts-Animation
  - `[data-approve]` mit `data-to`, `data-label`, `data-done` und optional `data-keep-actions`
  - `[data-edit]`, `[data-draft]`, `[data-why]`
  - Der neueste Eintrag spielt beim ersten Sichtbarwerden einmal ab. Bei `prefers-reduced-motion` ist sofort alles sichtbar.
- **Service Worker** (`sw.js`): Seiten zuerst aus dem Netz, Dateien zuerst aus dem Speicher. `api/` und `.php` sind ausgenommen. Nach jeder Änderung an der Live-Website `VERSION` hochzählen. Solange nichts live ist, bleibt `nalvo-1` bzw. `tessaro-1`. In Capacitor (`window.Capacitor`) wird er nicht registriert.
- **Nalvo-Terminbuchung**: Der API-Vertrag ist unverändert (siehe Auftrag). `assets/config.js` hat `demo: true`; vor dem Livegang auf `false` setzen. In `api/config.php` stehen Zeiten, gesperrte Tage, Empfänger, `from_email` und `app_origins` (CORS für die Apps). Gespeichert wird in `api/data/bookings.php` mit Dateisperre, Mails haben einen `.ics`-Anhang.
- **Tessaro-Formular**: `kontakt.php` prüft die Eingaben, nutzt ein verstecktes Feld gegen Spam und begrenzt die Anfragen pro Stunde. Es schickt eine Mail an Felix und eine Bestätigung an den Absender. Mit JavaScript antwortet es als JSON, ohne JavaScript per Weiterleitung. Einstellungen oben in der Datei.
- Die Links auf den Websites sind relativ (`../leistungen/`). Für die claude.ai-Vorschau und die Apps werden sie auf `.../index.html` umgeschrieben, weil dort Ordner-Adressen nicht aufgelöst werden. Das erledigen `vorschau-bauen.py` bzw. `apps/*/scripts/build-web.mjs`.

### Apps (Capacitor 9)
- Braucht **Node 24 oder neuer**. In der Cloud-Umgebung war nur Node 22 installiert; Node 24 wurde als Tarball von nodejs.org in einen Arbeitsordner geladen und per `PATH` vorangestellt.
- `npm run build` (nutzt `website` aus `app.config.json`, also nalvo.de/tessaro.de live; erst nach dem Livegang) bzw. `npm run build:vorschau` (ignoriert die Domain: Nalvo im Demo-Modus, Tessaro-Formular ohne Versand), danach jeweils `cap sync`.
- `build-web.mjs` kopiert `../../nalvo` bzw. `../../tessaro` nach `www/`. Dabei entfernt es `app/`, `api/`, PHP-Dateien, `sw.js` und das Manifest, schreibt die Links um, bindet `assets/app.css` und `assets/native.js` ein und stellt `config.js` bzw. das Formularziel auf die Domain um.
- `native.js`: Statusleiste folgt Hell/Dunkel, Android-Zurück-Taste, Startbildschirm ausblenden. `app.css`: Abstände für Notch und Home-Leiste.
- Bundle-IDs `de.felixdocter.nalvo` / `de.felixdocter.tessaro` (noch zu bestätigen). iOS nur iPhone, Deutsch, `ITSAppUsesNonExemptEncryption = false`, mindestens iOS 16. Android mindestens API 26, Zielversion 37, nur INTERNET.
- Icons und Startbildschirme: `npm run icons` (aus `resources/`), Quellen erzeugt mit `werkzeuge/grafik/appres.js`.
- Store-Screenshots in `apps/store/<app>/ios-6.9/` (1320×2868) und `android/` (1080×2160), erzeugt mit `node werkzeuge/grafik/storeshots.js` aus den App-Paketen (vorher `npm run build:vorschau`, `apps/*-app/www` auf 8811/8812 ausliefern; Pfade relativ zum Projekt). Nalvo: Start, Anrufe, Sprechtest, Termin (mit gewähltem Termin), Postfach; Tessaro: Start, Stile, Pakete, Kontakt. Die App-Vorschau nutzt verkleinerte JPEGs davon in `werkzeuge/app-vorschau/img/` (440 × 956). Texte in `apps/STORE-TEXTE.md`.
- Android ließ sich in der Cloud-Umgebung nicht kompilieren (dl.google.com gesperrt), iOS braucht einen Mac. Beides wurde nicht auf Geräten getestet.

## 4. Testen

Playwright und Chromium sind in der Cloud-Umgebung vorinstalliert. Lighthouse lief über `npm i -g lighthouse` mit `CHROME_PATH=/opt/pw-browsers/chromium-*/real/chrome-linux64/chrome`.

```bash
cd nalvo && php -S 127.0.0.1:8803
```

```bash
cd tessaro && php -d sendmail_path=$PWD/../werkzeuge/tests/fakesendmail.sh -S 127.0.0.1:8804
```

- `tests/shot.js <url> <ordner> "pfad1/,pfad2/" 1440,390,320`: ganzseitige Screenshots plus Überlauf-Prüfung
- `tests/links.js`: alle Links und Dateien beider Websites (erwartet 8803 und 8804)
- `tests/functest.js`: Terminbuchung live (8805 = Kopie von nalvo mit `demo: false`), Tessaro-Formular, Hell/Dunkel, Menü
- `tests/pwatest.js` (Service Worker, offline, installierbar), `mailtest.js`, `calltest.js`, `keeptest.js`, `apptest.js` (App-Paket mit nachgestelltem Capacitor)
- `tests/split.py` und `strip.py` zerlegen lange Screenshots zum Ansehen
- `tests/a11y.js`: axe-core auf allen Seiten (axe-core außerhalb des Projekts installieren, Pfad per `AXE=`)
- `tests/formtest.js`: beide Formulare live mit Unternehmer-Häkchen und Statistik-Schalter (8805 = nalvo-Kopie mit `demo: false`, 8804 mit fakesendmail)
- Store-Screenshots: `node werkzeuge/grafik/storeshots.js` (App-Pakete auf 8811/8812), PWA-Screenshots: `node werkzeuge/grafik/icons.js --nur-screenshots` (8803/8804)
- Sicherheits-Header (CSP mit Hashes der Inline-Skripte, HSTS, COOP) und die https/ohne-www-Weiterleitung in `nalvo/.htaccess` und `tessaro/.htaccess` schreibt `werkzeuge/generator/sicherheit_header.py` bei jedem `erzeugen.py`-Lauf zwischen `# BEGIN …`/`# END …`; diese Bereiche nicht von Hand ändern. Neues Inline-Skript = nach `erzeugen.py` automatisch erlaubt.
- `.htaccess`-Regeln lassen sich nur in echtem Apache prüfen (`apt-get install apache2`, eigener vHost mit `AllowOverride All`); `php -S` ignoriert sie.
- Einige ältere Skripte enthalten feste Ports oder Pfade. Vor dem Einsatz prüfen.

## 5. claude.ai-Vorschauen (privat, gehören dem Nutzer)

| Titel | Link | Slug | Version zuletzt |
|---|---|---|---|
| Nalvo – Website-Vorschau | https://claude.ai/artifact/45jZ8FDUp8v8wCkoiTbAwR | 18f49da6-4ff7-416f-8dfa-ccfe721e6428 | 1797455410-1d70 |
| Tessaro – Website-Vorschau | https://claude.ai/artifact/GRNV3HogNP7onj6iSLyMrm | 7ce02b86-6949-42fd-a124-2a1b9b92d866 | 1797455412-7544 |
| App-Vorschau: Nalvo und Tessaro | https://claude.ai/artifact/QRnDXsam2X4Rbp4xtWhK1q | bdb7e7b1-b3d1-4a9c-916b-9558bacd1ee8 | 1797455516-9a22 |

Aktualisieren:
1. `python3 werkzeuge/vorschau-bauen.py` (für die App-Vorschau vorher in beiden App-Ordnern `npm run build:vorschau`).
2. Aktuelle Version mit `get_artifact` holen.
3. Geänderte Dateien mit `publish_files` (slug, base_version) hochladen: `vorschau/nalvo/*` bzw. `vorschau/tessaro/*` bzw. `vorschau-app/*`. AVIF-Dateien lässt `vorschau-bauen.py` weg (claude.ai kann AVIF nicht prüfen), die Seiten nutzen dort WebP.

In der Vorschau funktionieren PHP, Mailversand und Service Worker nicht; das ist bekannt und erwartet.

## 5a. Vorab-Version auf GitHub Pages

- **Adressen:** https://feldoc.github.io/Firma/ (Einstieg), https://feldoc.github.io/Firma/nalvo/, https://feldoc.github.io/Firma/tessaro/.
  Repository: https://github.com/FelDoc/Firma (öffentlich, Zweig `main`; zusätzlich `claude/determined-goodall-3obmkz`).
- **Einmalig einschalten (nur im Browser):** github.com/FelDoc/Firma → Settings → Pages → Source „GitHub Actions“. Weder das
  `GITHUB_TOKEN` des Workflows noch die Cloud-Umgebung von Claude dürfen das (Stand 15.12.2026 noch offen). Danach Actions → Pages → „Run workflow“.
- **Ablauf:** Jeder Push auf `main` startet `.github/workflows/pages.yml`: `python3 werkzeuge/pages-bauen.py` baut `pages-build/`
  (gitignored), danach Upload und Veröffentlichung über GitHub Actions. Manuell: Actions → Pages → „Run workflow“.
- **`werkzeuge/pages-bauen.py`** (nur Standardbibliothek, leert `pages-build/` jedes Mal, arbeitet generisch über alle Dateien):
  lässt PHP, `api/`, `stats/`, `.htaccess`, `LIESMICH.md`, `sitemap.xml`, `robots.txt` und `sw.js` weg; setzt in jede Seite
  `noindex, nofollow` und `<meta name="stats" content="off">`; bindet `assets/pages-hinweis.js` ein (verhindert den Service Worker,
  fängt Formulare mit PHP-Ziel ab); Formulare mit PHP-Ziel bekommen `action="#"`, einen gesperrten Knopf ohne JavaScript und einen
  sichtbaren Hinweis auf E-Mail und Telefon; erzwingt `demo: true` in `nalvo/assets/config.js`; macht Blöcke zwischen
  `<!-- pages-only:start -->` und `<!-- pages-only:end -->` sichtbar (Absatz zu GitHub Pages in beiden Datenschutzerklärungen,
  Quelle `nalvo_legal.py`/`tessaro_legal.py`, auf der echten Website `hidden`). canonical und `og:url` bleiben auf den Domains.
- **Testen:** `python3 werkzeuge/pages-bauen.py`, dann einen Ordner mit Unterordner `Firma` als Symlink auf `pages-build`
  per `python3 -m http.server` ausliefern und alle Seiten unter `/Firma/` aufrufen (keine 404, keine Konsolenfehler).
- Abschalten: Repository → Settings → Pages → Quelle entfernen, oder den Workflow löschen.

## 6. Offene Punkte (vom Nutzer zu liefern oder zu entscheiden)

Vollständige Liste mit Begründungen: `RECHTLICHE-PRUEFLISTE.md` (Punkte 18/19) und `HOSTING-ALL-INKL.md`.

1. **Hosting**: Domains nalvo.de und tessaro.de bestellen (Verfügbarkeit nicht geprüft), SSL aktivieren, Ordner hochladen (`upload/*-upload.zip`), AVV mit ALL-INKL.
2. **Live schalten** erst, wenn die vier Postfächer existieren: `kontakt@nalvo.de`, `termine@nalvo.de`, `kontakt@tessaro.de`, `anfrage@tessaro.de`. Dann `python3 werkzeuge/live-schalten.py` (Demo aus, Absender/Empfänger und sichtbare Adresse auf kontakt@…). Wunsch des Nutzers: nicht vorher.
3. **Anwaltliche Prüfung** aller Rechtstexte inkl. Cookie- und Barrierefreiheitsseite, Store-Datenschutzangaben; Restrisiken Statistik ohne Einwilligung, Intro-Merker, Service Worker (Prüfliste Punkt 4/7).
4. **Markenrecherche** „Nalvo“ und „Tessaro“ (DPMA, EUIPO) – von hier aus nicht möglich.
5. **AVVs** (ALL-INKL, Dienste hinter Nalvo, Vorlage für Nalvo-Kunden), **Gewerbeanmeldung, USt-IdNr.** (Impressum-Kommentar), **Haftpflichtversicherung**.
6. **Datenschutz**: Speicherdauer der Logfiles bei ALL-INKL eintragen; iCloud-Absatz anpassen, falls die neuen Postfächer nicht zu iCloud weiterleiten.
7. **Tessaro**: Gründerfoto (`assets/felix-docter.webp`), persönlicher Text, echte Referenzprojekte (alle als Kommentar vorbereitet), optional Korrekturschleifen/Stundensatz in den AGB (§ 3); Anzahlungsregel verzichtet auf die 5-%-Pauschale (§ 648 BGB), änderbar.
8. **Nalvo**: keine Preise auf der Website; onOffice-Texte von „geplant“ umstellen, wenn fertig; Aussagen wie „rund um die Uhr“ müssen im Betrieb stimmen.
9. **Apps**: Bundle-IDs bestätigen, Apple- und Google-Konto, geschlossener Google-Test (12 Tester, 14 Tage), Keystore sicher aufbewahren; `npm run build` erst nach dem Livegang.
10. **Statistik-Passwörter** sind gesetzt (in `*/stats/config.php`, nicht hier notiert). Nicht in Chats oder Dateien wiederholen.

## 7. Verlauf der Wünsche (chronologisch)

1. Beide Websites nach Auftrag gebaut (ein früherer Durchlauf hatte Nalvo und die Tessaro-Startseite schon begonnen). Dazu Tessaro-Unterseiten, Rechtsseiten, `kontakt.php`, OG-Bilder, Icons, LIESMICH-Dateien, Tests.
2. ZIPs zum Herunterladen.
3. Web-Vorschau auf claude.ai.
4. Tessaro-Hero-Überschrift größer (bis 104 px, Tablet bis 88 px); Hell/Dunkel bleibt beim Seitenwechsel erhalten (Wechsel auf `data-mode` und `window.name`).
5. „Handy-App“: als PWA umgesetzt, mit App-Seite, Manifest, Service Worker, Icons und Datenschutz-Ergänzung.
6. App-Store-Version mit Capacitor vorbereitet, inklusive CORS in PHP, Store-Texten, Screenshots und Anleitung.
7. App-Vorschau mit Handy-Rahmen und Store-Entwurf.
8. Nalvo: Postfach-Vorschau der E-Mail-Automatisierung auf der Startseite.
9. Nalvo: Anrufprotokoll der KI-Telefonie auf der Leistungsseite; gemeinsames Skript `initInbox`.
10. Übergabe an einen neuen Chat (dieses Dokument).
11. Tessaro: großes Partikel-Logo im Hero (`tessaro/assets/particles.js`, nur Startseite) und Intro beim ersten Besuch (Logo allein, dann Zoom in den mittleren Stein, Website erscheint). Einmal pro Sitzung (`sessionStorage` `tessaro-intro`), überspringbar (Knopf, Klick, Escape), Knopf „Intro abspielen“, aus bei reduzierter Bewegung und in der App (`window.Capacitor`). Markup in `tessaro_home.py` (`INTRO_HEAD`, `INTRO_LAYER`), `page()` hat dafür den Parameter `body_start`. CSS-Block „Partikel-Logo (Hero) und Intro“ in `tessaro/assets/style.css`; Sicherheitsnetz: die Intro-Ebene blendet sich per CSS nach 12 s selbst aus, falls JavaScript fehlt.
12. Intro langsamer: Zusammensetzen ca. 2 s (spring 0.028, damp 0.9), Logo steht bis 3,4 s (`HOLD`), Zoom 2 s (`ZOOM`), Website ab ca. 4,5 s sichtbar; Hero-Logo ebenfalls ruhiger (spring 0.026). Werte in `tessaro/assets/particles.js`.
13. Einfliegen ruhiger: statt Federphysik zeitgesteuertes Einfliegen (`Field.arrive(now, dauer, streuung)`, weich beschleunigt und abgebremst, versetzt, leicht im Bogen). Start als locker verteilte Wolke auf dem Bildschirm. Intro: Einfliegen 2,4 s + bis 0,9 s Versatz, `HOLD` 4,5 s, `ZOOM` 2 s (Ende nach ca. 6,5 s); Hero: 2,2 s + 0,8 s. Sicherheitsnetz der Intro-Ebene nach 12 s.

14. Hosting-fertig für nalvo.de und tessaro.de bei ALL-INKL: `domain.py`, canonical/`og:url`/absolutes `og:image`, `sitemap.xml` und `robots.txt` (`seo_dateien.py`), Hoster in den Datenschutzerklärungen, `.htaccess` mit Umleitung auf https ohne www (in Apache 2.4 getestet), `website` in `apps/*/app.config.json`, `HOSTING-ALL-INKL.md`, `werkzeuge/live-schalten.py`, Upload-ZIPs in `upload/`. Postfächer kann Claude nicht anlegen (kein Zugang zum KAS); deshalb bleibt der Demo-Modus an. `tests/links.js` prüft jetzt auch die canonical-Links.

15. Design-Prüfung beider Websites (Gutachten Nalvo 25/36, Tessaro 24/36, Messlauf ohne Fehler). Danach Tessaro überarbeitet: Hero-Partikel werden vom Logo zur Website-Skizze, Intro auf ca. 3,5 s ohne Flimmern (blaue Blende), echte Inhalte in den Stil-Vorschauen und im Portfolio, Kicker-Zeilen entfernt, Ich-Form, „Über mich“, Preis-Kurzübersicht auf der Startseite, „Eigenes Design für jede Unterseite“, Premium-Karte ausgerichtet, Business im Dunkelmodus in Blau, 49 € in Textfarbe, einheitliche Stein-Icons, Abschluss je Seite, zwei belegte FAQ (AGB § 7, § 8), Unternehmen optional, Formular wartet Mindestzeit still ab, Tap-Ziele 44 px, App-Link nur noch im Footer unten. Kontaktadresse zentral (`KONTAKT`), `live-schalten.py` stellt zusätzlich auf kontakt@nalvo.de / kontakt@tessaro.de um (auch Empfänger). Nalvo siehe Punkt 16.
16. Nalvo nach der Design-Prüfung überarbeitet: Terminbuchung erst Tag, dann Uhrzeit (Tagesleiste `.daybtn`, Uhrzeiten `.slot`), gewählter Termin auf Touch sichtbar (Hover nur bei `hover: hover`), Handy-Leiste „Weiter zu Ihren Angaben“ (`#pick-bar`), Button „Termin buchen“ immer aktiv mit Hinweis, Bestätigungskarte `#b-done` statt Textzeile, Angaben „45 Minuten · per Telefon oder Video · mit Felix Docter“ (45 Min. aus `api/config.php`), Telefon-Hinweis im Formular; API-Vertrag unverändert, live mit PHP getestet (Buchung, 2 Mails, belegt, 409). Kopfzeile mobil mit Button „Termin“, Hell/Dunkel bis 360 px im Menü. Hero kompakter, Gespräch startet erst bei Sichtbarkeit. Kicker entfernt, Startseite zeigt die vier Schritte wie /ablauf/, Sprechtest heißt „typische Sätze anhören“ und sagt offen, dass die Stimme vom Gerät kommt (auch Store-Werbetext angepasst), Vorlagen sprechen für „Muster Immobilien“. Nachgebaute Knöpfe ohne Klick-Optik, Leistungskarten per Subgrid auf einer Höhe, Häkchen statt Strahlen-Symbol, „Zur Liste“ im Postfach auf dem Handy, Filter und Fußlinks 44 px, „Beantwortet“-Etikett mit mehr Kontrast, Abstände kleiner. PWA-Screenshots siehe Punkt 18.
17. Store-Screenshots beider Apps neu erzeugt (18 Bilder, iPhone 6,9" und Android), Skript `storeshots.js` auf Projektpfade umgestellt, Nalvo-Bilder 2-anrufe und 5-postfach jetzt im Skript; Store-Entwurf in der App-Vorschau aktualisiert.
18. PWA-Screenshots (`*/assets/screenshot-narrow.png` 780 × 1688, `screenshot-wide.png` 1440 × 900) neu erzeugt mit `node werkzeuge/grafik/icons.js --nur-screenshots` (Websites auf 8803/8804; ohne Schalter entstehen zusätzlich die App-Symbole). Skript auf Projektpfade umgestellt.
19. Rechtliche Absicherung (19 Punkte, siehe `RECHTLICHE-PRUEFLISTE.md`): cookielose Besucherstatistik (`*/stats/`, Generator `stats_dateien.py`, Opt-out auf `/cookies/`, DNT/GPC, nicht in App und Vorschau), neue Seiten `/cookies/` und `/barrierefreiheit/`, Datenschutz ergänzt (Statistik, Intro-Merker, Unternehmer-Häkchen), AGB: kein Widerruf (B2B), Tessaro Kündigung bis Abnahme nach § 648 BGB mit Abrechnung nur erbrachter Leistungen und Erstattung, Nalvo Erstattung vorausbezahlter Entgelte und Einrichtung; Pflicht-Häkchen „als Unternehmer“ in beiden Formularen (Server prüft `business`), „Beliebt“ → „Meine Empfehlung“, „rechtssicher/rechtlich sauber“ entschärft, Impressum Bildnachweis, axe-core auf 23 Seiten ohne Verstöße (u. a. Name des mobilen „Termin“-Buttons behoben). Felix muss: Anwalt, Markenrecherche, AVVs, Gewerbe/USt-IdNr., Versicherung.
20. Statistik-Passwörter gesetzt (je Website ein eigenes, zufällig, 24 Zeichen) in `*/stats/config.php`; die Passwörter stehen nur dort, nicht in dieser Datei. Login mit richtigem und falschem Passwort getestet.

21. **Neugestaltung beider Websites auf Agentur-Niveau** (13.12.2026). Grundlage: `PROJEKT-BRIEF.md`, `RECHERCHE.md`, `DESIGN.md`.
    - Nalvo „Gesprächsnotiz“: Newsreader + Geist + Geist Mono, Papierton, Navy als Primärfarbe, Teal nur als Signal. Hero mit gesetztem Gesprächsprotokoll (Zeilen werden aufgedeckt, Gesprächsdauer zählt), Leistungen als Verzeichnis, Ablauf als Linie, Rechtsband, Fragen zweispaltig, Abschluss mit Schallbögen. Unterseiten mit Zeitleiste (Ablauf), Sprechpult, Buchungsmodul mit Schrittleiste, Rechtsseiten mit Inhaltsverzeichnis.
    - Tessaro „Setzkasten“: Bricolage Grotesque + Instrument Sans, sichtbare 12-Spalten-Linien, Leistungsverzeichnis mit Stein-Index, Stil-Wähler als Musterbuch, jeder der sechs Stile mit eigener Komposition, Preise als Liste, dunkles Abschlussband. Pakete-Seite mit bündigen Spalten (Subgrid), Portfolio als Stil-Liste mit Musterblatt, „Über mich“ mit tessera-Setzkasten.
    - Strukturierte Daten (`ProfessionalService`) auf beiden Startseiten, neue OG-Bilder, Header-Button leise, solange der Hero-Button sichtbar ist, Partikel-Schleife hält im Ruhezustand an, Hero-Eintritt nur per CSS, kleinere Service-Worker-Vorladeliste, Kompression in `.htaccess`.
    - Fünf unabhängige Audits (Design, Barrierefreiheit, Performance, Code, UX/Text) umgesetzt; Texte nach unslop überarbeitet und mit dem Brief abgeglichen (z. B. CRM überall „geplant“, Angebot erst nach dem Erstgespräch, Wortlaut nur mit Einwilligung).
    - App-Pakete, Icons, Startbildschirme, Store- und PWA-Screenshots und App-Vorschau neu erzeugt.

22. **Nächster Schritt vorbereitet** (15.12.2026): Auftrag für eine zweite, deutlich mutigere Neugestaltung mit Bildwelt, WebGL und Motion in `werkzeuge/PROMPT-NEUGESTALTUNG-2.md`, Startnachricht in `STARTNACHRICHT.txt`. Der Inhaber hat die gestalterischen Vorgaben dafür aufgehoben; rechtliche und inhaltliche Regeln gelten weiter.

23. **Neugestaltung 2** (15.12.2026, Auftrag `werkzeuge/PROMPT-NEUGESTALTUNG-2.md`). Details: `DESIGN.md`, `RECHERCHE-2.md`, `WERKZEUGE.md`, `BILDNACHWEIS.md`, `audits/`.
    - Phase B: je Marke drei Welten als Bildentwürfe (Figma, `entwuerfe/`); gewählt Nalvo A+B „Abendbüro mit Exposé“, Tessaro A+C „Modellbau auf der Studio-Bühne“.
    - Bildwelt: 41 KI-generierte Fotos (Figma generate_image), AVIF/WebP in mehreren Breiten unter `*/assets/img/`, Quellen und Prompts in `werkzeuge/bilder-quelle/`. Einbinden über `pic()` aus `werkzeuge/generator/bilder.py`.
    - Nalvo: Archivo + Geist Mono; Hero-Foto mit WebGL-Klingeln (`assets/hero-gl.js`), angeheftete Erzählung „Ein Anruf, vom Klingeln bis zur Notiz“ (drei Zustände, Gesprächsdemo in Stufe 2), Leistungen als Exposé-Datenblatt, Ablauf als Grundriss, Abend-Bänder; Unterseiten mit Seitenkopf `.sh` (day/calm/night), Datenblatt `.ds`, `pages.css`.
    - Tessaro: Funnel Display + Funnel Sans; 3D-Bühne `assets/stage.js` (three.js, Quelle `werkzeuge/stage/stage-src.js`, bauen mit `NODE_MODULES=… sh werkzeuge/stage/build.sh`) ersetzt Partikel-Logo und Intro (`particles.js` und `tessaro-intro` entfallen); Riesenwörter, dunkle Studio-Bühnen, Pakete mit Modellfotos; `pages.css`.
    - Bewegung: `motion.js` lädt Lenis und GSAP/ScrollTrigger (`assets/vendor/`) nur auf Seiten mit Animation und nie bei reduzierter Bewegung; Seitenwechsel mit View Transitions. WebGL läuft nur mit Grafikbeschleunigung (Software-Renderer und Datensparmodus bekommen das Foto), pausiert außerhalb des Sichtfelds, bricht auf langsamen Geräten ab; `?gl=1` erzwingt die Szene für Test-Screenshots.
    - Hell ist Standard, Dunkel nur nach eigener Wahl über den Schalter (Wunsch des Inhabers).
    - Audits (Design/UX, Barrierefreiheit, Performance, Code) umgesetzt; axe-core ohne Verstöße auf allen Seiten, Lighthouse mobil 95–100, Desktop 100, A11y/Best Practices/SEO 100.
    - Rechtsseiten: nur die in `RECHTLICHE-PRUEFLISTE.md` (Punkte 20–22 ff.) genannten Änderungen (Schriften, Bilder, Bibliotheken, GitHub-Pages-Absatz, Intro-Eintrag entfernt, Präzisierung Barrierefreiheit).
    - Vorab-Version öffentlich über GitHub Pages: https://feldoc.github.io/Firma/nalvo/ und https://feldoc.github.io/Firma/tessaro/ (noindex, Demo-Modus, Formular sendet nicht). Repository https://github.com/FelDoc/Firma (öffentlich), Workflow `.github/workflows/pages.yml`, Skript `werkzeuge/pages-bauen.py`. Jeder Push auf `main` veröffentlicht neu.
    - Figma: Datei „Nalvo & Tessaro – Neugestaltung“ mit Entwürfen, Variablen (Hell; Dunkelwerte als Gruppe, weil der Tarif nur einen Modus erlaubt), Textstilen und Komponenten.


24. **Folgearbeiten** (15.12.2026, neuer Chat): CSS/JS minifiziert (`werkzeuge/minifizieren.py`); Livegang vorbereitet
    (`upload-bauen.py`, `live-pruefen.py`, `.htaccess` mit AVIF und Schutz-Headern); nalvo.de und tessaro.de vergeben, daher
    **Nalvo heißt jetzt Ruftakt** (ruftakt.de) und Tessaro läuft unter tessaro-studio.de (`marke-umbenennen.py`, `NAMENSVORSCHLAEGE.md`).
    Ruftakt startet hell auch im Hero (Tagesfoto `hero-tag`, Abendfoto nur im Dunkelmodus). Tessaro: Bühne ändert sich beim Scrollen
    nicht mehr, Karten/Bilder fahren ohne Drehung ein (Schrift blieb sonst schief gerastert), Überschriften etwas weiter gesperrt
    (vorher bis −0,065 em, Buchstaben berührten sich).
    Nachbesserung: Funnel Display hat sehr schmale Vorbreiten (runde Buchstaben ~0,03 em je Seite); Überschriften jetzt höchstens
    −0,02 em, große Schriftstufe 7,9 vw (max. 144 px); die 3D-Steine richten sich am Ende der Überschrift aus und zoomen bei Bedarf heraus.
    CSS/JS tragen einen Inhalts-Stempel (`?v=…`, `werkzeuge/generator/versionen.py`), der Service Worker leert seinen Speicher bei jeder neuen Fassung.
    Design-Review (25 Befunde, `/tmp`-Screenshots nicht im Repo) umgesetzt: Tessaro u. a. weicher Pakete-Kopf, Abschlusslinien nur neben
    dem Text, Stein-Zeichen einheitlich, Portfolio-Platzhalter durch Modellfoto ersetzt, Kennzahlen mobil einspaltig, Karten-Titel gleich hoch;
    Ruftakt u. a. Erzählung bei reduzierter Bewegung ohne Leerraum, Notiz im Dunkelmodus gedämpft, Grundriss auf gemeinsamem Raster,
    Termin-Tagesleiste 4 Spalten, FAQ-Fragen im H3-Stil, Abschluss mit gemeinsamer Kante. Bindestrich-Vorsilben (KI-, E-) brechen nicht mehr um.
    Feinschliff Runde 2: einheitliche Abstände und Zeilenlängen, Hover/Fokus/Active-Zustände, ruhige Einblendungen, Dunkelmodus-Details,
    `prefers-color-scheme`-Doppelblöcke entfernt (das Kopf-Skript setzt den Modus immer; ohne Skript ist hell Standard), passende `sizes`.

    Lighthouse-Runde (audits/lighthouse.md), Textredaktion (15 Stellen), Qualitätsrunde 3: Ruftakt-Hero 721–1023 px wie mobil, Grundriss auf
    Weiß mit nummerierten Stationen, Tageslichtfotos im Dunkelmodus gedämpft; Tessaro-Ablauf als Zeilen mit mitlaufender Überschrift,
    Leistungskarten mobil als Wischreihe, Bildausschnitte (Pakete, Abschlüsse) korrigiert.
    Feinschliff Runde 4 (16.12.2026): Bewegung und Mikrointeraktionen nach „web-animation-design“ (Druck-Feedback, Menü blendet ein/aus,
    Hell/Dunkel per View Transition, Terminauswahl ohne Neuaufbau, Stil-Wähler ohne Höhensprung); App-Seiten mit glaubwürdigem
    Startbildschirm (eigenes Symbol, keine fremden Apps); CRM-Abschnitt mit Schlüsselbrett statt Küche; App-Abschluss eigenes Foto.
    `werkzeuge/tests/functest.js` wartet jetzt die Animationen ab (Hell/Dunkel 500 ms, Menü 400 ms).
    Feinschliff Runde 5: Typografie-Filter `typo()` in beiden Shells (geschützte Leerzeichen, Striche; nicht auf Rechtsseiten), Hover nur
    bei Maus, Schriftgrößen in rem, Safe Areas, Querformat, Windows-Kontrastmodus, Druckansicht, Meta-Beschreibungen je Seite.
25. **KI-Telefonassistent und E-Mail-Automatisierung** (16.12.2026): Vapi-Assistent (`werkzeuge/telefon/`), `nalvo/api/anruf.php`,
    Postfach-Automatisierung (`nalvo/api/postfach*.php`, `werkzeuge/postfach/`). Details in `UEBERGABE-NEUER-CHAT.md` 4b/4c.
    **Ruftakt-Hero in 3D** (16.12.2026): Der Inhaber hat aus den Entwürfen (`entwuerfe/3d/`) „R3 Telefon“ gewählt. Eingebaut als Modul
    `nalvo/assets/stage.js` (Quelle `werkzeuge/stage/ruftakt-stage-src.js`, bauen `sh werkzeuge/stage/build-ruftakt.sh`, three r187, ca. 150 KB gzip),
    geladen vom Inline-Skript der Startseite im Leerlauf, nur mit echter WebGL-Grafik (keine Software-Grafik außer `?gl=1`), ohne reduzierte
    Bewegung, ohne Datensparmodus, nicht in der App; bricht bei zu langsamer Bildrate ab. Sofort sichtbar (LCP) ist ein Standbild derselben
    Szene (`ruftakt-szene[-dunkel]`, `ruftakt-szene-schmal[-dunkel]`, gerendert mit `node werkzeuge/stage/ruftakt-standbild.mjs` aus derselben
    Kamera); die Szene rechnet den `object-fit: cover`-Ausschnitt nach, blendet deckungsgleich darüber und beginnt dort, wo das Standbild steht
    (Hörer gehoben, Notiz draußen), legt auf und klingelt dann neu. Pause-Knopf (WCAG 2.2.2), Hell/Dunkel live. Tages-/Abendfoto im Hero und
    `hero-gl.js` entfallen (`hero-tag*` gelöscht; `hero-abend` bleibt fürs Vorschaubild, `hero-abend-hoch` für den Abschluss).
    `stage.js` ist bei beiden Websites vom Service-Worker-Precache ausgenommen. Tessaro: „T1 Baukasten“ (`werkzeuge/stage/stage-src.js`).
26. **Übergabe an neuen Chat** (16.12.2026 abends): `UEBERGABE-NEUER-CHAT.md` vollständig neu gefasst; neuer Chat startet mit `STARTNACHRICHT.txt`
    und liest alles aus dem Repository (`CLAUDE.md` wird automatisch geladen).
27. **Druckansicht und App-Vorschau** (16.12.2026 spätabends): Druck-CSS beider Websites: Fußzeile ungeteilt (Ruftakt kompakt,
    Leistungen/Barrierefreiheit je eine Seite kürzer), Tessaro ohne „Als App installieren“ im Druck, Leistungsseite einspaltig ohne
    Abschneiden. App-Vorschau-Bilder aus den aktuellen Store-Screenshots (3D-Startbereiche), Startbildschirm der Vorschau „ruftakt“ in
    Archivo/Funnel Display; `storeshots.js` startet Chromium mit `--no-proxy-server`. Prüfung: PDFs aller 23 Seiten mit Playwright.
28. **Figma-Aktualisierung vorbereitet** (17.12.2026): `werkzeuge/figma/` (Skript für Umbenennung Nalvo→Ruftakt und Farbvariablen
    aus dem CSS, Seitenansichten mit `ansichten.js`, Anleitung). Nicht ausgeführt: Figma-Konnektor im Starter-Tarif nach wenigen Aufrufen am Limit.
29. **Sicherheitsprüfung** (15./16.12.2026): Red-Team-Test gegen lokale Kopien (PHP-Server und Apache mit `.htaccess`), danach behoben:
    Host-Header gelangte als Argument an sendmail (`nalvo_from_email`); Kontaktformular verschickte Angreifertext an beliebige Adressen
    (Bestätigungsmails jetzt ohne Name/Nachricht); CSRF über fremde Seiten (`book.php` nur JSON, fremde Origins abgelehnt);
    Kalender ließ sich zubuchen (ein offener Termin pro E-Mail, `max_per_net_per_day` pro Netz – bewusst keine Grenze für alle zusammen, die ließe sich zum Aussperren missbrauchen –, IPv6 pro /64, HMAC statt Datum);
    Tessaro-Limit lag im geteilten Temp-Ordner (jetzt `tessaro/kontakt-daten/`, schlägt geschlossen fehl);
    Buchungsspeicher wird atomar ersetzt; `stats/data/` sperrt `stats/.htaccess` (Ordner bleibt außerhalb des Repositorys); Statistik: Origin Pflicht, Sperre nach 10 Fehlversuchen pro Netz; Tessaro-Bestätigung höchstens einmal pro Tag und Adresse; CSP/HSTS/COOP,
    Sperrliste für versteckte Dateien/Sicherungen, Weiterleitung nur für die eigene Domain; Service Worker cacht keine
    `no-store`-Antworten und kein `/stats/`; Apps: `allowBackup=false`, `@capacitor/cli` 9.2 (tar-Lücke). Offen (bewusst): Anti-Spam-Zeit
    `elapsed` kommt vom Browser; `css-what` in `@capacitor/assets` (nur Entwicklung, kein Fix verfügbar); Actions nicht per SHA gepinnt.
    Nachtrag 16.12.: Telefonassistent (`anruf.php`: Rufnummer gefiltert, nur Texte übernommen, Host für Absender gefiltert) und
    E-Mail-Automatisierung (Absenderadresse robust gegen kodierte Zeilenumbrüche, kein Entwurf ohne gültigen Absender) geprüft;
    keine IMAP-Injection, keine fremden Kopfzeilen in Entwürfen, kein Absturz durch präparierte Mails. Entwürfe gehen an Reply-To,
    falls gesetzt (wie in jedem Mailprogramm): Empfänger vor dem Senden kurz prüfen.
## 8. Stil- und Textregeln in Kürze

Tessaro spricht in Ich-Form (Felix), Nalvo in Wir-Form; Rechtstexte beider Seiten in Wir-Form. Keine Kicker-Zeilen über Überschriften. Keine Aussagen wie „rechtssicher“ oder „beliebt“ ohne Beleg. Sie-Form, keine Ausrufezeichen, keine Werbefloskeln („nahtlos“, „revolutionär“, „next level“ u. ä.), nichts erfinden (keine Kunden, Bewertungen, Zahlen, Preise außer den genannten). Beispieldaten in Vorschauen tragen den Hinweis „Beispiel mit Musterdaten“; Musterfirma „Muster Immobilien“. Schriften nur lokal, keine externen Skripte. Tap-Ziele mindestens 44 px, Kontrast mindestens 4,5:1, sichtbarer Fokus, Skip-Link. Kein seitliches Scrollen bis 320 px. Bewegung nur dezent und aus bei `prefers-reduced-motion`.

## 9. Hinweise für den nächsten Chat (Arbeitsumgebung)

- **Node 24** wird für die Apps gebraucht; in der Cloud-Umgebung ist nur Node 22 da. Tarball von nodejs.org in den Arbeitsordner laden und per `PATH` voranstellen, dann in den App-Ordnern `npm ci`. `node_modules` liegt nicht im ZIP.
- **Grafiken:** OG-Bilder `node werkzeuge/grafik/render-og.js` (Vorlagen `nalvo.html`, `tessaro.html`), App-Icons/Startbildschirme `node werkzeuge/grafik/appres.js` und danach `npm run icons` in den App-Ordnern. `render.js` ist überholt.
- **Schriften beschneiden:** Newsreader ist auf wght 380–480 und opsz 16–72 reduziert (fonttools `instancer`), deshalb im CSS `font-weight: 380 480`. Schwerere Gewichte für die Serife gibt es nicht.
- **git:** Der Projektordner ist ein lokales git-Repository mit dem Verlauf der Neugestaltung (`git log`).
- **Python-Zwischendateien**: Generator mit `PYTHONDONTWRITEBYTECODE=1 python3 werkzeuge/generator/erzeugen.py` aufrufen. Löschbefehle mit Variablen wurden vom Sicherheitscheck blockiert.
- **Testreste**: `mailtest.js`/`calltest.js`/`apptest.js` legen `shots/` an, Formulartests schreiben `werkzeuge/tests/mails.log`. Beides vor dem Packen aus dem Projekt nehmen. Testbuchungen nie im echten `nalvo/api/data/` machen, sondern in einer Kopie.
- **Statistik zählt keine Test-Browser**: Playwright meldet sich als „HeadlessChrome“ und wird bewusst ignoriert; für Tests eine normale `userAgent` setzen. `stats/config.php` wird vom Generator nie überschrieben.
- **Vorschauen**: Nur geänderte Dateien hochladen (`publish_files` mit aktueller `base_version`, vorher `get_artifact`/`list_files`). Die App-Vorschau nutzt verkleinerte Store-JPEGs aus `werkzeuge/app-vorschau/img/`.
- **ZIPs**: Upload-Pakete `cd <site> && zip -qr -X ../upload/<site>-upload.zip . -x LIESMICH.md`; Übergabe-ZIP vom Ordner über `projekt/` aus, ohne `vorschau*`, `node_modules`, `__pycache__`, `upload/*`. Die ZIPs enthalten die Statistik-Passwörter.
- **Design-Skill**: Für Design-Arbeit war der Skill „impeccable“ geladen (Kontext-Skript mit `sh` aufrufen; Telemetrie wurde abgeschaltet). Kicker/Eyebrows über Überschriften sind auf beiden Seiten bewusst entfernt.
