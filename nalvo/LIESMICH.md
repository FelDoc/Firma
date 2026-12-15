# Ruftakt – Website: Upload und offene Punkte

Neu seit 15.12.2026 (Neugestaltung 2): `assets/hero-gl.js` (Licht und Schallringe über dem Hero-Foto, WebGL), `assets/motion.js` + `assets/vendor/` (Lenis, GSAP), `assets/img/` (Fotos als AVIF/WebP), `assets/home.css` und `assets/pages.css`, Schriften Archivo und Geist Mono.

Statische Website (HTML, CSS, JavaScript) plus eine kleine PHP-Terminbuchung in `api/`.
Läuft auf jedem normalen Webhosting mit Apache und PHP 8 (z. B. IONOS, All-Inkl).

**Eingestellt für https://ruftakt.de/ bei ALL-INKL.** Die Schritt-für-Schritt-Anleitung (Domain, SSL, Upload, Postfächer, Live-Schalten) steht in `HOSTING-ALL-INKL.md` im Projektordner.
Keine Datenbank, keine externen Skripte, keine Cookies, Schriften liegen in `assets/fonts/`.

## Inhalt

| Pfad | Zweck |
|---|---|
| `index.html` | Startseite |
| `leistungen/`, `ablauf/`, `sprechtest/`, `termin/` | Unterseiten |
| `impressum/`, `datenschutz/`, `agb/` | Rechtstexte |
| `assets/style.css`, `assets/main.js` | Gestaltung und Funktionen (Menü, Hell/Dunkel, Gesprächsanimation, Postfach-Vorschau, Sprechtest, Terminbuchung) |
| `assets/config.js` | **Einstellungen der Website** (Demo-Modus, Kontakt-E-Mail) |
| `api/config.php` | **Einstellungen der Terminbuchung** (Uhrzeiten, gesperrte Tage, Empfänger) |
| `api/slots.php`, `api/book.php` | Freie Termine liefern, Termin buchen (API-Vertrag wie bisher) |
| `api/data/` | Speicher der Buchungen (wird automatisch angelegt, über den Browser gesperrt) |
| `.htaccess`, `api/.htaccess`, `api/data/.htaccess` | Zugriffsschutz, Zwischenspeicherung, Umleitung auf https ohne www |
| `sitemap.xml`, `robots.txt` | Für Suchmaschinen (werden vom Generator erzeugt) |

## Upload per FTP

1. Im Hosting-Kundenbereich die Domain auf einen Ordner zeigen lassen (z. B. `/nalvo`).
2. Mit einem FTP-Programm (z. B. FileZilla) anmelden. Zugangsdaten stehen im Kundenbereich unter „FTP“ / „SFTP“.
3. Den **Inhalt** dieses Ordners `nalvo/` in den Zielordner hochladen, also `index.html`, `assets/`, `api/` usw.
   Versteckte Dateien (`.htaccess`) mit hochladen; in FileZilla unter „Server → Versteckte Dateien anzeigen“.
   Diese `LIESMICH.md` muss nicht hoch (sie wäre ohnehin gesperrt).
4. Schreibrechte: Der Ordner `api/data/` muss für PHP beschreibbar sein (meist automatisch; sonst per FTP-Programm Rechte 755 oder 775 setzen).
5. **Vor dem Upload** das SSL-Zertifikat (Let's Encrypt) für `ruftakt.de` und `www.ruftakt.de` aktivieren. Die `.htaccess` leitet bereits auf `https://ruftakt.de/` um (auch von www); ohne Zertifikat zeigt der Browser sonst einen Fehler.
6. Die Seiten funktionieren im Hauptverzeichnis und in einem Unterordner, alle Links sind relativ.

## Demo-Modus ausschalten (wichtig vor dem Livegang)

In `assets/config.js`:

```js
window.NALVO_CONFIG = {
  contactEmail: "felixdocter@icloud.com",
  apiBase: "../api/",
  demo: false   // true = Beispieltermine, nichts wird gespeichert
};
```

- `demo: true` zeigt Beispieltermine und den Hinweis „Vorschau: Die Termine sind Beispiele …“. Es wird nichts gespeichert, es gehen keine E-Mails raus.
- Ablauf für Besucher: erst Tag, dann Uhrzeit wählen, Daten eintragen, „Termin buchen“. Danach ersetzt eine Bestätigungskarte das Formular. Die Angaben „45 Minuten · per Telefon oder Video · mit Felix Docter“ stehen im Generator (`werkzeuge/generator/nalvo_pages.py`); ändern Sie `duration_minutes` in `api/config.php`, dort und in `assets/main.js` (Text „45 Minuten“) mit anpassen.
- `demo: false` lädt die Termine aus `api/slots.php` und bucht über `api/book.php`.

## E-Mail-Adresse und Terminbuchung einstellen

- **Kontakt-E-Mail auf der Terminseite:** `contactEmail` in `assets/config.js`.
- **Empfänger der Buchungen, Absender, Uhrzeiten, Wochentage, gesperrte Tage, Themen:** `api/config.php` (kommentiert).
  - `owner_email`: wer die Buchungsbenachrichtigung bekommt.
  - `from_email`: Absenderadresse. Sie sollte zur Domain gehören (z. B. `termine@ihre-domain.de`), sonst landen Mails im Spam. Leer = `noreply@<Domain>`.
  - `times`, `weekdays`, `duration_minutes`, `days_ahead`, `min_notice_hours`.
  - `blocked_dates` (Urlaub, Feiertage) und `blocked_slots` (einzelne Termine).
- Nach einer Buchung bekommen Kunde **und** Felix eine E-Mail mit `.ics`-Kalenderdatei (öffnet sich direkt im Apple-Kalender). Der Termin ist danach belegt; wird er gleichzeitig zweimal gebucht, erhält der zweite Versuch die Meldung „gerade vergeben“ (Status 409).
- Buchungen werden 90 Tage nach dem Termin automatisch gelöscht (`retention_days`, passt zur Datenschutzerklärung).
- **E-Mail-Versand testen:** Nach dem Upload einmal selbst einen Termin buchen. Kommt keine Mail an, beim Hoster prüfen, ob PHP `mail()` erlaubt ist, und `from_email` auf eine Adresse der eigenen Domain setzen.

Den Termin wieder freigeben: in `api/data/bookings.php` (per FTP herunterladen) den Eintrag mit dem Schlüssel `JJJJ-MM-TT_HH:MM` löschen und die Datei wieder hochladen.

## Postfach-Vorschau (Startseite)

Der Abschnitt „So sortiert Ruftakt Ihr Postfach“ zeigt die E-Mail-Automatisierung an sechs Beispiel-Mails mit Musterdaten. Besucher können filtern, Mails öffnen, Entwürfe bearbeiten und freigeben; es wird dabei nichts gesendet oder gespeichert. Die Beispiel-Mails stehen direkt in `index.html` im Abschnitt `id="postfach"` und lassen sich dort anpassen.

## Besucherstatistik (ohne Cookies)

`stats/` zählt Seitenaufrufe pro Tag, Herkunfts-Domain und Gerätetyp, ohne Cookies, ohne IP-Adressen und ohne Kennung.
Auswertung: `https://ruftakt.de/stats/` mit dem Passwort aus `stats/config.php` (gesetzt; zum Ändern dort eintragen, mindestens 12 Zeichen).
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
| `sw.js` | Service Worker: speichert Seiten, Schriften und Bilder für die Offline-Nutzung. Die Terminbuchung (`api/`) läuft immer live und wird nie gespeichert. |
| `app/` | Seite „Als App installieren“ mit Button (Android/Chrome) und Anleitung fürs iPhone; verlinkt in Fußzeile und Handy-Menü |
| `assets/icon-192.png`, `icon-512.png`, `icon-maskable-512.png` | App-Symbole (das maskierbare für runde Android-Symbole) |
| `assets/screenshot-narrow.png`, `screenshot-wide.png` | Vorschaubilder im Installationsfenster von Android/Chrome |

**Wichtig:**
- Die App-Funktion braucht **HTTPS** (SSL-Zertifikat aktivieren). Ohne HTTPS bleibt es eine normale Website.
- **Nach jeder Änderung an der Website** in `sw.js` die Zeile `const VERSION = 'nalvo-1';` hochzählen (`nalvo-2`, `nalvo-3` …). Dann laden alle installierten Apps beim nächsten Öffnen die neuen Dateien. Seiten selbst werden ohnehin zuerst aus dem Netz geladen, CSS, JavaScript und Bilder erst nach der Versionsänderung sicher neu.
- Neue Unterseiten oder Bilder in die Liste `PRECACHE` in `sw.js` aufnehmen, wenn sie auch offline verfügbar sein sollen.
- Der Installations-Button erscheint nur in Browsern, die das anbieten (Chrome, Edge, Samsung Internet), und nur auf der echten Website mit HTTPS. Auf dem iPhone geht es immer über Safari → Teilen → „Zum Home-Bildschirm“.
- Die Datenschutzerklärung erwähnt den Offline-Speicher bereits.

Eine App für Apple App Store oder Google Play ist das nicht. Wenn Sie das später möchten, lässt sich die Website mit Capacitor verpacken. Dafür braucht es ein Apple-Entwicklerkonto (99 $ pro Jahr), ein Google-Play-Konto (einmalig 25 $) und einen Mac mit Xcode. Apple lehnt reine Website-Hüllen ohne eigene Funktionen außerdem oft ab (Richtlinie 4.2).

## Geprüft

- Screenshots bei 1440, 1024, 768, 390 und 320 px: kein seitliches Scrollen, nichts überlappt.
- Alle internen Links und Anker funktionieren, kein `href="#"`.
- Terminbuchung im Live-Modus mit PHP getestet: Buchung, Bestätigungsmails (Kunde und Felix, mit `.ics`), Slot danach belegt, Doppelbuchung → 409, Pflichtfelder, Honeypot.
- Sprechtest: Vorlagen, Vorlesen/Stopp, beste deutsche Stimme wird vorgewählt (Natural/Online/Premium/Google bevorzugt).
- Lighthouse (lokal, 13.12.2026 nach der Neugestaltung): auf allen 11 Seiten mobil und Desktop Performance, Barrierefreiheit, Best Practices und SEO je 100.
- axe-core (WCAG 2.2 AA): keine Verstöße auf allen Seiten, hell und dunkel, 1440 und 390 px. Designsystem: `DESIGN.md` im Projektordner.
- App: von Chrome als installierbar erkannt, Service Worker aktiv, Unterseiten offline erreichbar.
- Hell- und Dunkelmodus (bleibt beim Seitenwechsel erhalten), Tastaturbedienung (Skip-Link, sichtbarer Fokus), `prefers-reduced-motion`.

## Offene Punkte (von Ihnen zu liefern oder zu entscheiden)

1. **USt-IdNr.:** Im Impressum als HTML-Kommentar vorbereitet (`impressum/index.html`, Abschnitt „Umsatzsteuer“). Nach Erteilung einkommentieren.
2. **Hoster:** ALL-INKL steht in der Datenschutzerklärung. Offen: Speicherdauer der Logfiles bei ALL-INKL erfragen und eintragen (Kommentar im Generator `nalvo_legal.py`), Vertrag zur Auftragsverarbeitung mit ALL-INKL abschließen.
3. **Anwaltliche Prüfung:** Impressum, Datenschutzerklärung und AGB von einem Anwalt prüfen lassen, insbesondere die Teile zur KI-Telefonie (Art. 50 EU-KI-Verordnung, Auftragsverarbeitung nach Art. 28 DSGVO, Aufzeichnung nur mit Einwilligung) und zum Sprechtest.
4. **Domain:** erledigt (`https://ruftakt.de/`: canonical, `og:url`, `og:image`, `sitemap.xml`, `robots.txt`). Live schalten, sobald die Postfächer angelegt sind: `python3 werkzeuge/live-schalten.py` (siehe `HOSTING-ALL-INKL.md`).
5. **onOffice:** Auf der Website als „geplant“ formuliert. Wenn die Anbindung fertig ist, Texte auf Start- und Leistungsseite anpassen.
6. **Preise:** Auf der Website stehen bewusst keine Preise (es gab keine). FAQ „Was kostet Ruftakt?“ verweist auf das Angebot nach dem Beratungstermin.
7. **Kundenstimmen, Referenzen, Zahlen:** Gibt es noch nicht und wurden nicht erfunden. Wenn echte vorhanden sind, kann ein Abschnitt ergänzt werden.

## Hinweis zur Pflege

Alle HTML-Seiten werden aus `werkzeuge/generator/` erzeugt (`python3 werkzeuge/generator/erzeugen.py`). Änderungen an Texten, Menü oder Fußzeile bitte dort vornehmen, nicht direkt im HTML, sonst gehen sie beim nächsten Erzeugen verloren.
