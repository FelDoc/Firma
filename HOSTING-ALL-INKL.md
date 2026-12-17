# Ruftakt und Tessaro bei ALL-INKL online stellen

Stand: 15.12.2026.

> **Umgestellt am 15.12.2026**: Die ursprünglichen Domains `nalvo.de` (Firma „nalvo IT Solutions“) und `tessaro.de` (private
> Familien-Website) waren vergeben. Nalvo heißt jetzt **Ruftakt** (`ruftakt.de`), Tessaro behält den Namen und bekommt
> `tessaro-studio.de` (Begründung: `NAMENSVORSCHLAEGE.md`). Beide Domains waren am 15.12.2026 frei, aber noch nicht bestellt:
> bitte bald sichern. Die Ordner heißen weiter `nalvo/` und `tessaro/`.

Beide Websites sind für **https://ruftakt.de/** und **https://tessaro-studio.de/** fertig eingestellt:
canonical-Links, `og:url`, `og:image`, `sitemap.xml`, `robots.txt`, Hoster in der Datenschutzerklärung,
Umleitung auf https und auf die Adresse ohne www (`.htaccess`), Domain in den Apps (`apps/*/app.config.json`).

Noch **im Demo-Modus**: Die Ruftakt-Terminbuchung zeigt Beispieltermine. Live geschaltet wird erst, wenn die
Postfächer angelegt sind (Schritt 4).

Die Menünamen im ALL-INKL-Kundenbereich (KAS) können sich ändern. Wenn etwas anders heißt, hilft die
Suche im KAS oder der ALL-INKL-Support.

## 0. Name und Domain festlegen (erledigt am 15.12.2026)

1. Namen bzw. Domain aussuchen (`NAMENSVORSCHLAEGE.md`), vor der Bestellung eine Markenrecherche (DPMA/EUIPO, Klassen 9, 35, 38, 42)
   machen lassen und die Domain sofort sichern (z. B. direkt bei ALL-INKL, Schritt 1).
2. Im Projektordner erst die Vorschau, dann die Umstellung:

```bash
python3 werkzeuge/marke-umbenennen.py nalvo --name NEUERNAME --domain neuername.de
```

```bash
python3 werkzeuge/marke-umbenennen.py nalvo --name NEUERNAME --domain neuername.de --ausfuehren
```

   Für Tessaro bei gleichem Namen nur die Domain, z. B. `python3 werkzeuge/marke-umbenennen.py tessaro --domain tessaro-studio.de --ausfuehren`.
3. Danach og-image, PWA-Screenshots und App-Grafiken neu rendern (`werkzeuge/grafik/`), prüfen, committen.
   Die geänderten Namen in Impressum, Datenschutz und AGB gehören zur anwaltlichen Prüfung.

## 1. Domains und Paket

1. Ein ALL-INKL-Paket mit PHP und E-Mail (z. B. „ALL-INKL Private“ oder größer) und die beiden Domains
   `ruftakt.de` und `tessaro-studio.de` bestellen. Ob die Domains noch frei sind, zeigt die Domainabfrage bei ALL-INKL.
   Liegen sie schon bei einem anderen Anbieter, einen Umzug (KK-Antrag mit Auth-Code) beauftragen.
2. Im **KAS** (kas.all-inkl.com) unter **Domain** beide Domains bearbeiten:
   - **Ziel/Pfad**: `ruftakt.de` → Ordner `/nalvo/`, `tessaro-studio.de` → Ordner `/tessaro/`
   - **PHP-Version**: 8.2 oder neuer
   - `www.ruftakt.de` bzw. `www.tessaro-studio.de` müssen auf denselben Ordner zeigen (bei ALL-INKL meist automatisch).
3. **SSL**: Bei beiden Domains unter **SSL-Schutz** ein kostenloses Let's-Encrypt-Zertifikat aktivieren,
   **für die Domain und für www**. Ein paar Minuten warten, bis `https://ruftakt.de` im Browser ein Schloss zeigt.
   **Wichtig:** Erst danach hochladen. Die `.htaccess` leitet sofort auf https um; ohne Zertifikat zeigt der Browser einen Fehler.
4. **Vertrag zur Auftragsverarbeitung** (Art. 28 DSGVO) mit ALL-INKL abschließen. ALL-INKL bietet ihn online im
   Kunden- bzw. Mitgliederbereich an. Die Datenschutzerklärungen sagen bereits, dass er besteht.

## 2. Hochladen

Am einfachsten mit den fertigen Paketen aus `upload/`. Sie entstehen mit

```bash
python3 werkzeuge/upload-bauen.py
```

(ohne lesbare CSS/JS-Quellen und ohne Testdaten, mit `.htaccess` und `stats/config.php`; das Skript warnt, solange Demo-Modus
und private Kontaktadresse aktiv sind). Nach `live-schalten.py` die Pakete neu bauen.

| Datei | Inhalt | Ziel auf dem Server |
|---|---|---|
| `upload/nalvo-upload.zip` | Inhalt von `nalvo/` | Ordner `/nalvo/` |
| `upload/tessaro-upload.zip` | Inhalt von `tessaro/` | Ordner `/tessaro/` |

1. Im KAS unter **FTP** die Zugangsdaten nachsehen oder einen FTP-Benutzer anlegen (Server ist z. B. `wXXXXXXX.kasserver.com`).
2. ZIP auf dem eigenen Rechner entpacken und den **Inhalt** mit FileZilla in den Zielordner hochladen.
   Versteckte Dateien mit hochladen (alle `.htaccess`, auch in `api/`, `api/data/`, `stats/`, `stats/data/` und bei Tessaro `kontakt-daten/`).
   In FileZilla: **Server → Versteckte Dateien anzeigen**.
3. Bei Ruftakt muss `api/data/` für PHP beschreibbar sein (dort entstehen `bookings.php`, `bookings.php.lock` und kurz `bookings.php.tmp`), bei Tessaro ebenso `kontakt-daten/` (Spam-Limit; ist der Ordner nicht beschreibbar, nimmt das Formular aus Sicherheitsgründen nichts an), bei beiden `stats/data/`. Bei ALL-INKL ist das normalerweise schon so;
   sonst per FileZilla Rechte 755 setzen.

## 2a. Statistik-Passwort

Ist in `nalvo/stats/config.php` und `tessaro/stats/config.php` gesetzt (je Website ein eigenes) und wird mit hochgeladen.
Die Auswertung steht unter `https://ruftakt.de/stats/` bzw. `https://tessaro-studio.de/stats/`. Zum Ändern `'password'` anpassen
(mindestens 12 Zeichen) und die Datei neu hochladen.

## 3. Prüfen

Automatisch (Umleitungen, alle Seiten und Dateien, gesperrte Dateien, Header, AVIF, Komprimierung):

```bash
python3 werkzeuge/live-pruefen.py https://ruftakt.de/
```

```bash
python3 werkzeuge/live-pruefen.py https://tessaro-studio.de/
```

Am 15.12.2026 mit beiden Paketen in einem lokalen Apache 2.4 mit PHP 8.3 und https getestet: 221 bzw. 216 Prüfungen bestanden.

Von Hand:

- `http://www.ruftakt.de/termin/` muss auf `https://ruftakt.de/termin/` springen (ebenso bei Tessaro).
- `https://ruftakt.de/sitemap.xml` und `https://tessaro-studio.de/sitemap.xml` öffnen sich.
- `https://ruftakt.de/LIESMICH.md` muss gesperrt sein (Fehler 403).
- Optional: beide Domains in der **Google Search Console** anmelden und die Sitemap einreichen.

## 4. Postfächer anlegen und live schalten

Im KAS unter **E-Mail** anlegen (als Postfach oder als Weiterleitung an `felixdocter@icloud.com`):

| Adresse | Wofür |
|---|---|
| `kontakt@ruftakt.de` | Sichtbare Kontaktadresse von Ruftakt (auch Impressum) und Empfänger der Buchungen |
| `termine@ruftakt.de` | Absender der Terminbestätigungen von Ruftakt |
| `kontakt@tessaro-studio.de` | Sichtbare Kontaktadresse von Tessaro (auch Impressum) und Empfänger der Anfragen |
| `anfrage@tessaro-studio.de` | Absender der Eingangsbestätigungen von Tessaro |

Die Absenderadresse muss bei ALL-INKL existieren, sonst landen die Mails im Spam oder werden abgewiesen.
Antworten von Kunden auf diese Mails gehen an die Adresse bzw. Weiterleitung, die Sie hier anlegen.

Dann im Projektordner:

```bash
python3 werkzeuge/live-schalten.py
```

Das stellt `nalvo/assets/config.js` auf `demo: false`, trägt Absender und Empfänger in `nalvo/api/config.php`
und `tessaro/kontakt.php` ein, ersetzt die sichtbare Adresse auf allen Seiten (auch im Impressum) durch
`kontakt@ruftakt.de` bzw. `kontakt@tessaro-studio.de` und erzeugt die Seiten neu. Danach beide Ordner komplett neu hochladen und testen:

- Auf `https://ruftakt.de/termin/` einen Termin buchen. Bestätigung mit Kalenderdatei an Sie und den Kunden, Termin danach belegt.
- Auf `https://tessaro-studio.de/kontakt/` eine Anfrage senden. Mail an Sie und Eingangsbestätigung an den Absender.

Zurück in den Demo-Modus: `python3 werkzeuge/live-schalten.py --demo`.

## 5. Noch offen

- **Speicherdauer der Logfiles** bei ALL-INKL erfragen und in beiden Datenschutzerklärungen konkret nennen
  (Kommentar in `werkzeuge/generator/nalvo_legal.py` bzw. `tessaro_legal.py`, danach `erzeugen.py`).
- **Datenschutzerklärungen**: Sie nennen Apple iCloud Mail als Postfach. Liegen die neuen Postfächer bei ALL-INKL
  (ohne Weiterleitung zu iCloud), diesen Satz anpassen lassen.
- **Service Worker**: Nach jeder späteren Änderung an der Live-Website in `sw.js` die `VERSION` hochzählen.
- **Domain oder Name ändern**: `werkzeuge/marke-umbenennen.py` (Schritt 0) erledigt alle Stellen und erzeugt die Seiten neu.
