# Tessaro – Website: Upload und offene Punkte


Neu seit 15.12.2026 (Neugestaltung 2): `assets/stage.js` (3D-Bühne der Startseite, gebaut aus `werkzeuge/stage/stage-src.js`), `assets/motion.js` + `assets/vendor/` (Lenis, GSAP), `assets/img/` (Fotos als AVIF/WebP), `assets/home.css` und `assets/pages.css`. Partikel-Logo und Intro sind entfallen.
Statische Website (HTML, CSS, JavaScript) plus `kontakt.php` für das Anfrageformular.
Läuft auf jedem normalen Webhosting mit Apache und PHP 8 (z. B. IONOS, All-Inkl).

**Eingestellt für https://tessaro-studio.de/ bei ALL-INKL.** Die Schritt-für-Schritt-Anleitung (Domain, SSL, Upload, Postfächer, Live-Schalten) steht in `HOSTING-ALL-INKL.md` im Projektordner.
Keine Datenbank, keine externen Skripte, keine Cookies, Schriften liegen in `assets/fonts/`.

## Inhalt

| Pfad | Zweck |
|---|---|
| `index.html` | Startseite mit Design-Stil-Wähler (6 Stile) |
| `leistungen/`, `pakete/`, `portfolio/`, `ueber-uns/`, `kontakt/` | Unterseiten |
| `impressum/`, `datenschutz/`, `agb/` | Rechtstexte |
| `kontakt.php` | **Versand des Anfrageformulars** (Einstellungen oben in der Datei) |
| `assets/style.css`, `assets/main.js` | Gestaltung und Funktionen (Menü, Hell/Dunkel, Stil-Wähler, Formular) |
| `assets/fonts/` | Funnel Display (Überschriften), Funnel Sans (Text); Bricolage Grotesque, Instrument Sans und Fraunces nur in den Stil-Vorschauen; OFL-Lizenztexte liegen bei |
| `.htaccess` | Zugriffsschutz, Zwischenspeicherung, Umleitung auf https ohne www |
| `sitemap.xml`, `robots.txt` | Für Suchmaschinen (werden vom Generator erzeugt) |

## Upload per FTP

1. Im Hosting-Kundenbereich die Domain auf einen Ordner zeigen lassen (z. B. `/tessaro`).
2. Mit einem FTP-Programm (z. B. FileZilla) anmelden. Zugangsdaten stehen im Kundenbereich unter „FTP“ / „SFTP“.
3. Den **Inhalt** dieses Ordners `tessaro/` in den Zielordner hochladen, also `index.html`, `kontakt.php`, `assets/` usw.
   Versteckte Dateien (`.htaccess`) mit hochladen; in FileZilla unter „Server → Versteckte Dateien anzeigen“.
   Diese `LIESMICH.md` muss nicht hoch (sie wäre ohnehin gesperrt).
4. **Vor dem Upload** das SSL-Zertifikat (Let's Encrypt) für `tessaro-studio.de` und `www.tessaro-studio.de` aktivieren. Die `.htaccess` leitet bereits auf `https://tessaro-studio.de/` um (auch von www); ohne Zertifikat zeigt der Browser sonst einen Fehler.
5. Die Seiten funktionieren im Hauptverzeichnis und in einem Unterordner, alle Links sind relativ.

## E-Mail-Adresse einstellen

Oben in `kontakt.php`:

- `owner_email`: wer die Anfragen bekommt (aktuell `felixdocter@icloud.com`).
- `from_email`: Absenderadresse. Sie sollte zur Domain gehören (z. B. `anfrage@ihre-domain.de`), sonst landen Mails im Spam. Leer = `noreply@<Domain>`.
- `min_elapsed_ms`, `max_per_hour`: Spam-Schutz (Mindestzeit bis zum Absenden, Anfragen pro Stunde und Verbindung).

Die direkt angezeigte E-Mail-Adresse und Telefonnummer stehen in den HTML-Dateien (Kopf-, Fußzeile, Kontaktseite).

Was beim Absenden passiert: Prüfung aller Pflichtfelder (Name, Unternehmen, E-Mail, Nachricht, Datenschutz-Häkchen), verstecktes Feld gegen Bots, Mail an Felix (Antworten gehen direkt an den Absender) und eine Eingangsbestätigung an den Absender. Funktioniert auch ohne JavaScript (Weiterleitung zurück auf `kontakt/?gesendet=1`).
Über die Pakete-Buttons wird das Paket vorausgewählt (`kontakt/?paket=business`).

**Nach dem Upload testen:** einmal selbst eine Anfrage schicken. Kommt keine Mail an, beim Hoster prüfen, ob PHP `mail()` erlaubt ist, und `from_email` auf eine Adresse der eigenen Domain setzen.

Einen „Demo-Modus“ gibt es bei Tessaro nicht: Das Formular sendet immer echt, sobald `kontakt.php` auf dem Server liegt.

## Besucherstatistik (ohne Cookies)

`stats/` zählt Seitenaufrufe pro Tag, Herkunfts-Domain und Gerätetyp, ohne Cookies, ohne IP-Adressen und ohne Kennung.
Auswertung: `https://tessaro-studio.de/stats/` mit dem Passwort aus `stats/config.php` (gesetzt; zum Ändern dort eintragen, mindestens 12 Zeichen).
`stats/config.php` und `stats/data/` sind über den Browser gesperrt; `config.php` wird beim Neuerzeugen nie überschrieben.
Die Dateien `hit.php` und `index.php` kommen aus `werkzeuge/statistik/`. Besucher können die Zählung auf der Seite `cookies/` abschalten;
bei „Do Not Track“ oder „Global Privacy Control“ wird nicht gezählt. Einzelheiten und Restrisiko: `RECHTLICHE-PRUEFLISTE.md`, Punkt 7.

Neue Seiten: `cookies/` (Cookies und Speicher, mit Schalter für die Statistik) und `barrierefreiheit/` (Erklärung zur Barrierefreiheit).
Beide Formulare verlangen ein Häkchen „als Unternehmer“ (wird auch auf dem Server geprüft).

## App (Home-Bildschirm)

Die Website ist eine installierbare Web-App (PWA). Besucher legen sie auf iPhone und Android auf den Home-Bildschirm; sie startet dann mit eigenem Symbol, ohne Browserleiste und funktioniert auch offline. Kein App Store, keine Zusatzkosten.

| Datei | Zweck |
|---|---|
| `manifest.webmanifest` | Name, Farben, Symbole und Schnellzugriffe der App |
| `sw.js` | Service Worker: speichert Seiten, Schriften und Bilder für die Offline-Nutzung. Das Kontaktformular (`kontakt.php`) läuft immer live und wird nie gespeichert. |
| `app/` | Seite „Als App installieren“ mit Button (Android/Chrome) und Anleitung fürs iPhone; verlinkt in Fußzeile und Handy-Menü |
| `assets/icon-192.png`, `icon-512.png`, `icon-maskable-512.png` | App-Symbole (das maskierbare für runde Android-Symbole) |
| `assets/screenshot-narrow.png`, `screenshot-wide.png` | Vorschaubilder im Installationsfenster von Android/Chrome |

**Wichtig:**
- Die App-Funktion braucht **HTTPS** (SSL-Zertifikat aktivieren). Ohne HTTPS bleibt es eine normale Website.
- **Nach jeder Änderung an der Website** in `sw.js` die Zeile `const VERSION = 'tessaro-1';` hochzählen (`tessaro-2`, `tessaro-3` …). Dann laden alle installierten Apps beim nächsten Öffnen die neuen Dateien. Seiten selbst werden ohnehin zuerst aus dem Netz geladen, CSS, JavaScript und Bilder erst nach der Versionsänderung sicher neu.
- Neue Unterseiten oder Bilder in die Liste `PRECACHE` in `sw.js` aufnehmen, wenn sie auch offline verfügbar sein sollen.
- Der Installations-Button erscheint nur in Browsern, die das anbieten (Chrome, Edge, Samsung Internet), und nur auf der echten Website mit HTTPS. Auf dem iPhone geht es immer über Safari → Teilen → „Zum Home-Bildschirm“.
- Die Datenschutzerklärung erwähnt den Offline-Speicher bereits.

Eine App für Apple App Store oder Google Play ist das nicht. Wenn Sie das später möchten, lässt sich die Website mit Capacitor verpacken. Dafür braucht es ein Apple-Entwicklerkonto (99 $ pro Jahr), ein Google-Play-Konto (einmalig 25 $) und einen Mac mit Xcode. Apple lehnt reine Website-Hüllen ohne eigene Funktionen außerdem oft ab (Richtlinie 4.2).

## Geprüft

- Screenshots bei 1440, 1024, 768, 390 und 320 px: kein seitliches Scrollen, nichts überlappt.
- Alle internen Links und Anker funktionieren, kein `href="#"`.
- Kontaktformular mit PHP getestet: Pflichtfelder mit Fehlermeldung am Feld, Paket aus der Adresse, beide E-Mails werden erzeugt, Erfolgsmeldung.
- Stil-Wähler mit Maus und Pfeiltasten.
- Lighthouse (lokal, 15.12.2026 nach der Neugestaltung 2): Barrierefreiheit, Best Practices, SEO auf allen Seiten 100, Leistung mobil 95–100, Desktop 100 (Details `audits/lighthouse.md`).
- axe-core (WCAG 2.2 AA): keine Verstöße auf allen Seiten, hell und dunkel, 1440 und 390 px. Designsystem: `DESIGN.md` im Projektordner.
- App: von Chrome als installierbar erkannt, Service Worker aktiv, Unterseiten offline erreichbar.
- Hell- und Dunkelmodus (bleibt beim Seitenwechsel erhalten), Tastaturbedienung (Skip-Link, sichtbarer Fokus), `prefers-reduced-motion`.

## Offene Punkte (von Ihnen zu liefern oder zu entscheiden)

1. **USt-IdNr.:** Im Impressum als HTML-Kommentar vorbereitet (`impressum/index.html`). Nach Erteilung einkommentieren.
2. **Gründerfoto:** Platz auf `ueber-uns/` ist vorbereitet. Foto als `assets/felix-docter.webp` ablegen (Hochformat 4:5, mindestens 800 × 1000 px) und die `<img>`-Zeile im Kommentar einkommentieren. Ohne Foto zeigt die Seite das T-Mosaik.
3. **Persönlicher Text von Felix:** Als Kommentar auf `ueber-uns/` vorgemerkt (2–3 Sätze: warum Tessaro, was besser laufen soll). Bewusst nicht erfunden.
4. **Referenzprojekte:** Es gibt noch keine Kundenprojekte. `portfolio/` zeigt die sechs Design-Stile und „Erste Kundenprojekte folgen“. Vorbereitete Projektkarten stehen als HTML-Kommentar in `portfolio/index.html`.
5. **Hoster:** ALL-INKL steht in der Datenschutzerklärung. Offen: Speicherdauer der Logfiles bei ALL-INKL erfragen und eintragen (Kommentar im Generator `tessaro_legal.py`), Vertrag zur Auftragsverarbeitung mit ALL-INKL abschließen.
6. **AGB:** Anzahl der Korrekturschleifen und Stundensatz stehen jetzt „laut Angebot“. Wenn Sie feste Werte möchten, ist ein Vorschlag als Kommentar in `agb/index.html` (§ 3).
7. **Anwaltliche Prüfung:** Impressum, Datenschutzerklärung und AGB von einem Anwalt prüfen lassen.
8. **Domain:** erledigt (`https://tessaro-studio.de/`: canonical, `og:url`, `og:image`, `sitemap.xml`, `robots.txt`). Absender `anfrage@tessaro-studio.de` wird mit `python3 werkzeuge/live-schalten.py` eingetragen, sobald das Postfach existiert (siehe `HOSTING-ALL-INKL.md`).

## Hinweis zur Pflege

Alle HTML-Seiten werden aus `werkzeuge/generator/` erzeugt (`python3 werkzeuge/generator/erzeugen.py`). Änderungen an Texten, Menü oder Fußzeile bitte dort vornehmen, nicht direkt im HTML, sonst gehen sie beim nächsten Erzeugen verloren.
Preise stehen auf der Startseite und auf `pakete/` (dort auch in der FAQ) und im Text unter Leistungen → Hosting & Pflege (49 €).
