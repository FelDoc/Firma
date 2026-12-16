# Ruftakt E-Mail-Automatisierung – Einrichtung

Stand: 16.12.2026. Programm: `nalvo/api/postfach.php` (mit `postfach-lib.php`), läuft auf dem eigenen Webspace (ALL-INKL, PHP 8.2+),
ohne Zusatz-Erweiterungen und ohne externe Dienste.

## Was es tut

Alle 15 Minuten (Cronjob) liest das Programm die **ungelesenen** E-Mails der letzten 7 Tage im Posteingang und

1. ordnet jede einer Kategorie zu: Besichtigung/Objektanfrage, Verkauf/Bewertung, Mieter/Hausverwaltung, Rückrufbitte,
   Termin/Absage, Rechnung/Unterlagen, Sonstiges, Newsletter/Werbung, Automatische Antwort;
2. erkennt Dringendes (Wasserschaden, Rohrbruch, Heizungsausfall, Einbruch, „heute noch“ …) und markiert es mit einem Fähnchen;
3. zieht Name, Telefonnummer, Objekt-/Exposé-Nummer, Adresse und Terminwünsche heraus;
4. legt zu jeder beantwortbaren E-Mail einen **Antwortentwurf im Entwürfe-Ordner** ab (Sie-Form, mit Platzhaltern in eckigen
   Klammern wie „[Terminvorschlag]“, die Sie vor dem Senden ausfüllen). **Es wird nie etwas automatisch gesendet.**
5. schickt Ihnen eine kurze Übersicht („Postfach: 3 neue E-Mails, 1 dringend“), aber nur wenn es Neues gibt.

Die Originale bleiben ungelesen. Jede E-Mail wird nur einmal bearbeitet; eigene E-Mails, Newsletter und Abwesenheitsnotizen
bekommen keinen Entwurf.

## Einrichtung in 3 Schritten

**1. App-spezifisches Passwort erzeugen** (das normale Passwort funktioniert bei iCloud und Gmail nicht):
- iCloud: account.apple.com → Anmeldung und Sicherheit → App-spezifische Passwörter → „+“, Name z. B. „Ruftakt Postfach“.
- Gmail: Zwei-Faktor-Authentifizierung einschalten, dann myaccount.google.com → Sicherheit → App-Passwörter.
- GMX/WEB.DE: Einstellungen → POP3/IMAP-Abruf erlauben. Eigene Domain bei ALL-INKL: Passwort des Postfachs aus dem KAS.

**2. Konfiguration anlegen:** `nalvo/api/postfach-config.beispiel.php` kopieren, als `postfach-config.php` in denselben Ordner
auf dem Server legen und nur drei Werte eintragen:
- `'email'` (steht schon drin: felixdocter@icloud.com),
- `'passwort'` (das App-Passwort aus Schritt 1),
- `'schluessel'` (ein langer Zufallswert aus Buchstaben und Ziffern, mindestens 16, besser 32 Zeichen).

Der IMAP-Server wird bei iCloud, Gmail, GMX, WEB.DE, T-Online, Outlook, Yahoo und IONOS automatisch gewählt. Bei einer eigenen
Domain (z. B. info@ruftakt.de) zusätzlich `'imap_host' => 'w0xxxxxx.kasserver.com'` eintragen (Servername steht im KAS).
Die Datei ist über den Browser gesperrt und kommt nicht ins Repository.

**3. Cronjob anlegen:** ALL-INKL-KAS → Tools → Cronjobs → Neuer Cronjob. Als URL
`https://ruftakt.de/api/postfach.php?schluessel=IHR-SCHLUESSEL` eintragen, Intervall alle 15 Minuten.
Ohne oder mit falschem Schlüssel antwortet die Adresse mit 403.

## Testlauf

- Im Browser die Cronjob-Adresse einmal aufrufen. Antwort z. B. `{"ok":true,"neu":2,"dringend":0,"entwuerfe":2,…}`.
  Bei einem Fehler steht dort ein verständlicher Hinweis (z. B. „Anmeldung am Postfach fehlgeschlagen …“).
- Oder per SSH: `php nalvo/api/postfach.php` (gibt eine Protokollzeile aus).
- Danach im Mailprogramm den Ordner „Entwürfe“ öffnen, Entwurf prüfen, Platzhalter ausfüllen, senden.

Zum Ausprobieren ohne echtes Postfach gibt es einen Test mit lokalem Mailserver: `python3 werkzeuge/tests/postfach-test.py`
(braucht root und `apt-get install -y dovecot-imapd`; nutzt nur erfundene Test-Mails an example.com-Adressen).

## Grenzen

- Die Sortierung arbeitet mit festen Regeln (Stichwörter in Betreff und Text), nicht mit KI. Ungewöhnlich formulierte E-Mails
  landen unter „Sonstiges“ oder in einer Nachbarkategorie. Die Übersicht zeigt, was erkannt wurde.
- Die Entwürfe sind Vorlagen. Sie sagen keine Preise, Verfügbarkeiten oder Termine zu; das ergänzen Sie in den Klammern.
- Nur ungelesene E-Mails werden angesehen. Was Sie vor dem nächsten Lauf schon gelesen haben, wird übersprungen.
- Outlook/Hotmail-Konten verlangen teils eine Anmeldung per OAuth; dort funktioniert der Abruf mit App-Passwort eventuell nicht.

## Datenschutz

Das Programm läuft nur auf dem eigenen Webspace und verbindet sich nur mit dem eigenen Postfach. Es gibt keine Daten an
Dritte weiter und nutzt keine KI-Dienste. Auf dem Server wird nur eine Liste verarbeiteter E-Mails gespeichert
(`api/data/postfach-stand.php`, Hashwerte der Message-IDs und Ordnernummern mit Datum, nach 60 Tagen gelöscht), keine Inhalte.
Entwürfe liegen im eigenen Postfach. Die Übersicht enthält Absender, Betreff und erkannte Telefonnummern, aber keine Mailtexte.
Rechtliche Punkte: `RECHTLICHE-PRUEFLISTE.md`, Punkt 25.
