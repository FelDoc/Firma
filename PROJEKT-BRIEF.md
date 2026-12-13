# Projekt-Brief: Nalvo und Tessaro

Stand: 13.12.2026. Zusammengestellt aus `UEBERGABE.md`, `werkzeuge/AUFTRAG-ORIGINAL.md`, `PLAN.md`, `RECHTLICHE-PRUEFLISTE.md`,
`HOSTING-ALL-INKL.md`, beiden `LIESMICH.md`, `apps/*.md`, `alte-versionen/` sowie den Generatoren in `werkzeuge/generator/`.
Bei Widersprüchen gilt die neuere Quelle (UEBERGABE-Verlauf > LIESMICH > PLAN > Auftrag); alle Widersprüche stehen am Ende.
Wortlaute in „…“ sind aus den Generatoren übernommen, also aus dem, was auf den Seiten steht.

---

## Teil A: Gemeinsam

### Inhaber und Kontakt (für beide Websites gleich, laut Auftrag)
| Angabe | Wert |
|---|---|
| Inhaber, Rechtsform | Felix Docter, Einzelunternehmen (in Anmeldung) |
| Anschrift | Haidstraße 5, 63856 Bessenbach, Deutschland |
| Telefon | +49 160 5006190 |
| E-Mail | felixdocter@icloud.com (nach dem Livegang sichtbar: kontakt@nalvo.de bzw. kontakt@tessaro.de) |
| Impressum | § 5 DDG; verantwortlich nach § 18 Abs. 2 MStV: Felix Docter |
| USt-IdNr. | noch nicht vorhanden, im Impressum als HTML-Kommentar vorgemerkt |
| Zielgruppe rechtlich | ausschließlich Unternehmer (§ 14 BGB), kein Widerrufsrecht, keine Verbraucherschlichtung |

### Status
- Beide Websites sind fertig gebaut und geprüft, aber **nicht live**. Domains sind noch nicht bestellt (Verfügbarkeit nicht geprüft).
- **Demo-Modus** bei Nalvo: `assets/config.js` `demo: true`. Die Terminbuchung zeigt Beispieltermine, speichert nichts und verschickt keine Mails.
- Tessaro hat keinen Demo-Modus: `kontakt.php` sendet echt, sobald die Datei auf dem Server liegt. Bis zum Live-Schalten ist `from_email` leer (Absender dann `noreply@<Domain>`).
- Live geschaltet wird erst, wenn die vier Postfächer existieren: `kontakt@nalvo.de`, `termine@nalvo.de`, `kontakt@tessaro.de`, `anfrage@tessaro.de`.
  Danach `python3 werkzeuge/live-schalten.py` (Demo aus, Absender/Empfänger, sichtbare Adresse). Wunsch des Nutzers: nicht vorher.
- Zusätzlich: installierbare Web-Apps (PWA, Seite `/app/`) und Capacitor-Projekte für App Store und Google Play (nicht auf Geräten getestet).

### Domains und Hosting
- `https://nalvo.de/` und `https://tessaro.de/` (einzige Stelle: `werkzeuge/generator/domain.py`); daraus canonical, `og:url`, `og:image`, `sitemap.xml`, `robots.txt`.
- Hoster: **ALL-INKL** (Paket mit PHP und E-Mail, PHP 8.2 oder neuer). `nalvo.de` → Ordner `/nalvo/`, `tessaro.de` → `/tessaro/`.
- SSL per Let's Encrypt für Domain und www **vor** dem Upload; `.htaccess` leitet auf https ohne www um.
- Upload-Pakete: `upload/nalvo-upload.zip`, `upload/tessaro-upload.zip` (enthalten die Statistik-Passwörter).
- AVV mit ALL-INKL abschließen (die Datenschutzerklärungen sagen bereits, dass er besteht).

### Verbindliche Text- und Stilregeln
- Sprache Deutsch (`lang="de"`), **Sie-Form**, **keine Ausrufezeichen**.
- Keine Werbefloskeln: verboten u. a. „nahtlos“, „revolutionär“, „next level“; keine unbelegten Aussagen wie „rechtssicher“, „rechtlich sauber“, „beliebt“.
- **Nichts erfinden**: keine Kundenstimmen, Bewertungen, Kundenlogos, Statistiken, Zahlen, Referenzprojekte, Preise außer den genannten.
  Fehlendes weglassen oder in der LIESMICH vermerken, nie als [Platzhalter] auf der Seite.
- Keine Stockfotos von Personen als Team oder Kunden; stattdessen nachgebaute Oberflächen (Nalvo) bzw. Website-Vorschauen (Tessaro).
- **Keine Kicker-Zeilen** (Eyebrows) über Überschriften, auf beiden Seiten bewusst entfernt.
- **Tessaro in Ich-Form** (Felix), **Nalvo in Wir-Form**. **Rechtstexte beider Seiten in Wir-Form.**
- Beispieldaten in Vorschauen tragen den Hinweis **„Beispiel mit Musterdaten“**; Musterfirma **„Muster Immobilien“**.
- Hauptaktion je Website überall gleich formuliert (Nalvo „Beratungstermin buchen“, Tessaro „Erstgespräch anfragen“).
- Bewertungen künftig nur echt, mit Einwilligung und Hinweis zur Prüfung (§ 5b UWG).

### Technische Pflichten
- Statisch: reines HTML, CSS, JavaScript, kein Framework, kein Build-Schritt für die Seiten. Jede Unterseite als Ordner mit `index.html`, relative Links.
- **HTML nur über die Generatoren** ändern (`werkzeuge/generator/*.py`, dann `PYTHONDONTWRITEBYTECODE=1 python3 werkzeuge/generator/erzeugen.py`).
  `assets/style.css` und `assets/main.js` werden direkt bearbeitet.
- **Schriften lokal** (woff2 in `assets/fonts/`, OFL-Lizenzen liegen bei). Kein Google-Fonts-CDN, keine externen Skripte, kein Tracking.
- **Keine Drittanbieter**: keine Karten, Videos, Social-Media-Knöpfe, Chat-Widgets, Buchungstools, Werbung. Jeder neue Dienst braucht vorher Prüfung (AVV, Datenschutz, ggf. Einwilligung).
- **Kein Cookie-Banner nötig**, weil: keine Cookies, keine Drittinhalte; die Browser-Einträge (Hell/Dunkel-Wahl, Fenstername, Statistik-Abschaltung,
  Tessaro-Intro-Merker, Offline-Speicher) dienen nur der gewünschten Darstellung, § 25 Abs. 2 Nr. 2 TDDDG. Restrisiko laut Prüfliste: Intro-Merker und
  Service Worker anwaltlich bestätigen lassen. Kommt ein Dienst mit Cookies dazu (z. B. Analytics, Maps, YouTube), ist **vorher** ein Banner nötig.
- Eigene cookielose Besucherstatistik `*/stats/` (keine Cookies, keine IP, keine Kennung; DNT/GPC respektiert; Abschalten auf `/cookies/`; Löschung nach 14 Monaten; nicht in Apps und Vorschau).
- Hell/Dunkel nach System, Schalter in der Kopfzeile, Attribut `data-mode`, gemerkt in localStorage und `window.name`.
- **Barrierefreiheit**: WCAG 2.2 AA als Ziel; Skip-Link „Zum Inhalt springen“, sichtbarer Fokus, Alt-Texte, saubere Überschriften,
  Kontrast mindestens 4,5:1, Tap-Ziele mindestens 44 px, kein seitliches Scrollen bis 320 px, Bewegung dezent und aus bei `prefers-reduced-motion`.
  axe-core auf 23 Seiten ohne Verstöße. Keine Parallax-Effekte, keine Karussells.
- Pro Seite: title, meta description, Open-Graph-Tags, Favicon, theme-color. Service Worker: nach jeder Live-Änderung `VERSION` hochzählen.
- Formulare: Pflicht-Häkchen „als Unternehmer“ und Datenschutz-Häkchen, im Browser und auf dem Server geprüft; Spam-Schutz ohne Captcha (Honeypot, Mindestzeit, Limit pro Stunde).

---

## Teil B: Nalvo

### Marke und Firma
- Nalvo, Marke von Felix Docter (Einzelunternehmen). KI-Telefonie und E-Mail-Automatisierung. Wir-Form.
- Footer-Satz: „KI-Telefonie und E-Mail-Automatisierung für Immobilienmakler und Dienstleister.“

### Angebot (wörtlich aus `nalvo_pages.py`, Leistungsseite)
**KI-Telefonie**: „Nalvo beantwortet eingehende Anrufe rund um die Uhr. Es erfasst Name, Anliegen und Rückrufnummer, beantwortet Standardfragen und trägt Termine ein. Dringende Anliegen gehen direkt an einen Mitarbeiter.“
- „Begrüßung mit Ihrem Firmennamen und offenem KI-Hinweis“ · „Name, Objekt oder Thema und Rückrufnummer als strukturierte Notiz“ · „Antworten auf Standardfragen aus Ihrer Wissensbasis“ · „Besichtigungen und Rückrufe direkt im Kalender“ · „Durchstellen nach Ihren Regeln, wenn es dringend ist“

**E-Mail-Automatisierung**: „Eingehende E-Mails werden erkannt, nach Thema sortiert und mit einem Antwortentwurf versehen. Routinefälle lassen sich automatisch beantworten, alles Wichtige bleibt bei Ihnen zur Freigabe.“
- „Sortierung nach Thema, zum Beispiel Exposé, Besichtigung, Mieteranliegen“ · „Antwortentwurf zu jeder Mail, in Ihrem Ton“ · „Automatische Antwort nur für Fälle, die Sie freigeben“ · „Wichtiges bleibt markiert, bis Sie es abschicken“

**Anbindung an Ihr CRM**: „Gesprächsnotizen, Kontakte und Termine landen direkt in Ihrem Kundenverwaltungssystem.“
- „Neue Kontakte mit Telefonnummer und Anliegen“ · „Gesprächsnotiz am richtigen Objekt“ · „Termine im Kalender Ihres Systems“ · „Zusätzlich jede Notiz per E-Mail an Sie“
- Badge: „Erster Anschluss geplant: onOffice enterprise“ (immer als **geplant** formulieren).

**Einrichtung**: „Wir richten sie gemeinsam mit Ihnen ein: Begrüßung, Wissen über Ihre Objekte, Gesprächsabläufe und Weiterleitungsregeln.“
**Preise**: keine auf der Website. FAQ: „In der Regel gibt es eine einmalige Einrichtung und eine monatliche Grundgebühr. Nach dem kostenlosen Beratungstermin erhalten Sie ein festes Angebot.“ (AGB § 6: ggf. zzgl. nutzungsabhängiger Entgelte.)

### Zielgruppe
Immobilienmakler und Dienstleister mit viel Anrufaufkommen, ausschließlich Unternehmer (§ 14 BGB).

### Hauptziel (Conversion)
- Button **„Beratungstermin buchen“** (Kopfzeile, Handy-Menü, Hero, Abschluss jeder Seite, Footer). Mobil in der Kopfzeile kurz „Termin“.
- Auf `/termin/`: Absende-Button „Termin buchen“, Handy-Leiste „Weiter zu Ihren Angaben“, Bestätigungskarte „Ihr Termin ist gebucht“.
- Termin: „45 Minuten · per Telefon oder Video, wie Sie möchten · mit Felix Docter“, „kostenlos und unverbindlich“.
- Zweitaktion im Hero: „Beispielsätze anhören“ (→ `/sprechtest/`).

### Seiten
| Pfad | Zweck |
|---|---|
| `/` | Hero „KI-Telefonie für Immobilienmakler“ mit Gesprächsanimation; 4 Leistungskarten; Postfach-Vorschau `#postfach`; „Ein Anruf in vier Schritten“; „So setzt Nalvo die gesetzlichen Vorgaben um“; FAQ `#fragen` (6 Fragen, alle offen); Abschluss „Sprechen wir über Ihre Anrufe.“ |
| `/leistungen/` | KI-Telefonie `#telefonie`, Anrufprotokoll `#anrufe`, E-Mail `#e-mail`, CRM `#crm` |
| `/ablauf/` | Anruf in 4 Schritten als Zeitleiste, dann „Gesetzliche Vorgaben im Gespräch“ |
| `/sprechtest/` | „Sprechtest: typische Sätze anhören“ |
| `/termin/` | Terminbuchung (Tag → Uhrzeit → Formular) |
| `/impressum/`, `/datenschutz/`, `/agb/` | Rechtstexte (AGB § 1–14, Datenschutz Abschnitt 1–14) |
| `/cookies/` | „Cookies und Speicher“ mit Liste der Einträge und Statistik-Schalter |
| `/barrierefreiheit/` | Erklärung zur Barrierefreiheit (freiwillig, BFSG greift für B2B in der Regel nicht) |
| `/app/` | „Nalvo als App installieren“ (PWA, Anleitung Android und iPhone) |
| `/stats/` | passwortgeschützte Auswertung der Statistik (intern) |
| `api/` | `slots.php`, `book.php`, `config.php`, `lib.php`, `data/` (gesperrt) |

Navigation: Leistungen · Ablauf · Sprechtest · Fragen + „Beratungstermin buchen“; Handy: Vollbild-Menü mit Rechtslinks und „App“.

### Interaktive Bausteine (müssen erhalten bleiben)
- **Gesprächsanimation (Hero)**: App-Fenster „Nalvo · Anrufe“, links „Heute · 6 Anrufe“, rechts Gespräch mit Anna Berger (3-Zimmer-Wohnung Gartenstraße), Nalvo prüft Termine,
  schlägt Do 17:30 vor, Karte mit „Termin eintragen“ / „Notiz ansehen“ (ohne Klick-Optik). Startet erst bei Sichtbarkeit.
- **Postfach-Vorschau** (`#postfach`, `nalvo_mail.py`): 6 Beispiel-Mails, Filter Alle / Zur Freigabe / Beantwortet / Aussortiert, Detailansicht „Nalvo hat erkannt“,
  Entwurf bearbeiten und „Freigeben und senden“, Etikett „Beispiel mit Musterdaten“. Nichts wird gesendet oder gespeichert.
- **Anrufprotokoll** (`#anrufe` auf `/leistungen/`, `nalvo_calls.py`): „Ein Tag am Telefon mit Nalvo“, 6 Anrufe, Filter Alle / Termine / Rückruf / Durchgestellt / Erledigt,
  Gesprächsverlauf, erfasste Angaben, Notiz bearbeiten, „Als erledigt markieren“, `data-pace="1000"`. Beide Vorschauen nutzen `initInbox` in `main.js`.
- **Sprechtest**: Vorlagen „Begrüßung“, „Terminbestätigung“, „Exposé-Anfrage“; Textfeld (max. 400 Zeichen); Stimmenauswahl mit automatisch vorgewählter bester deutscher Stimme
  (Natural/Online/Premium/Google bevorzugt); „Vorlesen“/„Stopp“ über Web Speech API; Pegel-Animation. Sagt offen: Stimme vom Gerät, nicht die Nalvo-Stimme.
- **Terminbuchung** (`/termin/`, `api/`):
  - `GET ../api/slots.php` → `{ok, days:[{date, slots:[{time, key, status:"free"|"booked"|"past"}]}], topics?}`
  - `POST ../api/book.php` (JSON: slot, name, email, phone, topic, message, consent, **business**, website, elapsed) → `{ok}` oder `{ok:false, message}`; **409**, wenn der Slot weg ist.
  - `assets/config.js`: `contactEmail`, `apiBase: "../api/"`, `demo: true|false`. Demo-Hinweis: „Vorschau: Die Termine sind Beispiele. Buchungen werden nicht gespeichert …“
  - Formular: Name, E-Mail, Telefon (optional, Hinweis „Für ein Telefonat bitte angeben.“), Thema, Nachricht (optional), Unternehmer-Häkchen, Datenschutz-Häkchen, Honeypot `website`.
  - Nach Buchung: Mail an Kunde und Felix mit `.ics`-Anhang, Slot belegt; Speicher `api/data/bookings.php` mit Dateisperre.
- **Einstellungen `api/config.php`**: Zeitzone Europe/Berlin · Wochentage Mo–Fr · Startzeiten 09:00, 10:00, 11:00, 13:00, 14:00, 15:00, 16:00 · Dauer 45 Min. ·
  14 Tage im Voraus · Mindestvorlauf 12 Std. · gesperrt 24.–26.12.2026, 31.12.2026, 01.01.2027, 06.01.2027 · Themen „Erstgespräch“, „Demo der KI-Telefonie“,
  „E-Mail-Automatisierung“, „Sonstiges“ · `location` leer · Löschung 90 Tage nach Termin · Mindestzeit 3000 ms · max. 5 Buchungen/Std. · CORS für `capacitor://localhost`, `https://localhost`.
  Dauer ändern: `duration_minutes`, `nalvo_pages.py` und Text in `main.js` gemeinsam.

### Tonalität
Wir-Form, sachlich, konkret, ruhig. Beispiel: „Telefon und Postfach laufen weiter, während Sie im Termin sind. Sie bekommen fertige Notizen statt verpasster Anrufe.“
Nalvo selbst spricht in Vorlagen für „Muster Immobilien“, höflich und knapp.

### Markenelemente
- **Logo-Zeichen** (64×64, `rx=16`): Navy-Fläche, Haus in Teal (`M10 34 L21 24 L32 34 V47 H10 Z`), drei weiße Schallbögen (Deckkraft 1 / 0,7 / 0,4, Strich 4).
  Varianten im Logo-Blatt: dunkel (Teal-Fläche, Navy-Zeichen, weiße Wortmarke), gestapelt, Icon auf Teal mit weißer Fläche. Konzept „Stimme & Immobilien“.
- **Wortmarke** „nalvo“, kleingeschrieben, fett (700), enge Laufweite.
- **Farben**: Navy #0F2A44 · Teal #14B8A6 (nur Akzent) · Off-White #F4F5F1 · Buttons/Links Teal dunkel #0F766E (Hover #115E59).
  Hell: Fläche #FFFFFF, Text gedämpft #4B5D70. Dunkel: Hintergrund #0A1C2E, Fläche #0F2A44, Text #E8EEF3, gedämpft #A5B6C6, Button #2DD4BF.
- **Schrift** (seit der Neugestaltung am 13.12.2026, siehe DESIGN.md): Newsreader für Überschriften, Geist für Text, Geist Mono für Zeiten und Daten. Vorher Plus Jakarta Sans.

### Belegbare Alleinstellungsmerkmale (nur aus den Quellen)
- Meldet sich zu Beginn jedes Gesprächs offen als KI-Assistent; Hinweis fest eingebaut, nicht abschaltbar (Art. 50 EU-KI-Verordnung, AGB § 4).
- Aufzeichnung nur, wenn beauftragt und der Anrufer vorher ausdrücklich eingewilligt hat; sonst strukturierte Notiz.
- Telefonnummer bleibt, Rufumleitung beim Telefonanbieter.
- Dringendes wird nach festgelegten Regeln durchgestellt; Wichtiges bei E-Mails bleibt zur Freigabe.
- Jede Gesprächsnotiz und jeder Termin auch per E-Mail, unabhängig vom CRM.
- Auftragsverarbeitung nach Art. 28 DSGVO; festes Angebot nach kostenlosem Beratungstermin.

### Aussagen, die im Betrieb stimmen müssen
„nimmt Ihre Anrufe rund um die Uhr an“ · „meldet sich offen als KI-Assistent“ · „Aufzeichnung nur mit Einwilligung“ · „Nalvo schickt nichts ohne Ihre Freigabe“ (bei dringenden Mails) ·
„Diese Regeln sind fest eingebaut“ · Erstattungsregeln AGB § 6 Abs. 5, § 7 Abs. 5 · Löschung der Buchungen nach 90 Tagen.

---

## Teil C: Tessaro

### Marke und Firma
- Tessaro, Webdesign-Agentur von Felix Docter in Bessenbach. Ich-Form.
- Name von lateinisch „tessera“ = Mosaikstein: „Jede Website wird Stein für Stein gebaut“; das Zeichen hat neun Steine, fünf bilden ein T.
- Slogan „Websites, die wirken“. Hero: „Websites, Stein für Stein gebaut“.

### Angebot
**Leistungen** (`tessaro_pages.py`, „Das ist enthalten“):
| Leistung | Enthalten |
|---|---|
| 01 Webdesign | „Individuelles Layout statt Baukasten“ · „Auswahl aus sechs Design-Stilen als Ausgangspunkt“ · „Entwurf zur Abstimmung vor der Umsetzung“ · „Optimiert für Smartphone, Tablet und Desktop“ |
| 02 Entwicklung | „Responsive Umsetzung für alle Geräte“ · „Kurze Ladezeiten und saubere Struktur“ · „Kontaktformulare und Terminbuchung“ · „Einfache Pflege von Inhalten“ |
| 03 SEO & Sichtbarkeit | „Technische SEO-Grundoptimierung“ · „Seitentitel, Beschreibungen und Struktur“ · „Google-Unternehmensprofil einrichten“ · „Einbindung von Google Maps und Bewertungen“ |
| 04 Hosting & Pflege | „Hosting auf Servern in Deutschland“ · „Regelmäßige Updates und Backups“ · „SSL-Zertifikat inklusive“ · „Kleine Textänderungen auf Zuruf“ |

Zusatzleistungen („Einzeln buchbar oder als Teil Ihres Pakets. Der Preis steht im Angebot, bevor ich anfange.“): **Logo & Branding**, **Texte für Ihre Website**, **Relaunch**.

**Pakete** (alle netto zzgl. USt., nur für Unternehmer; `tessaro_home.py`):
| Paket | Preis | Inhalt | Dauer |
|---|---|---|---|
| Start („Der professionelle Einstieg.“) | 890 € einmalig | „One-Pager, gestaltet im Wunsch-Stil“ · „Mobil optimiert“ · „Kontaktformular“ · „Impressum & Datenschutzseite“ | „Fertig in ca. 2 Wochen“ |
| Business („Für Unternehmen, die wachsen wollen.“), Etikett **„Meine Empfehlung“** | 1.990 € einmalig | „Bis zu 6 Unterseiten“ · „Eigenes Design für jede Unterseite“ · „SEO-Grundoptimierung“ · „Google Maps & Bewertungen“ · „Terminbuchung oder Anfrageformular“ | „Fertig in ca. 3–4 Wochen“ |
| Premium („Der große Auftritt, rundum betreut.“) | ab 3.490 € einmalig | „Umfangreiche Website“ · „Animationen & Extras“ · „Erweitertes SEO“ · „Texterstellung“ · „Hosting & Pflege für 12 Monate“ | „Zeitplan nach Umfang“ |
| Hosting & Pflege („Für jede Website, auch nachträglich.“) | 49 € pro Monat, monatlich kündbar | „Hosting in Deutschland“ · „Updates“ · „Backups“ · „SSL-Zertifikat“ · „Kleine Änderungen“ | – |

Zahlung (AGB § 6): 50 % bei Auftragserteilung, 50 % nach Abnahme; Pflege monatlich im Voraus; Kündigung der Pflege mit einem Monat zum Monatsende (§ 8).
Pakete-FAQ (7 Fragen): Dauer, was liefern, selbst bearbeiten, versteckte Kosten („Nein. Sie erhalten vorab ein festes Angebot.“), Nutzungsrechte (§ 7), Abbruch (§ 6), Pflege kündigen (§ 8).

### Zielgruppe
Unternehmen (ausschließlich Unternehmer, § 14 BGB), die eine individuelle Website statt Baukasten wollen. Branchen laut Stil-Wähler siehe unten.

### Hauptziel (Conversion)
- Button **„Erstgespräch anfragen“** (Kopfzeile, Handy-Menü, Hero, Abschluss jeder Seite, Footer, Portfolio-Leerstand).
- Paket-Buttons „Start anfragen“ / „Business anfragen“ / „Premium anfragen“ → `kontakt/?paket=<id>` (Vorauswahl). Absende-Button „Anfrage senden“.
- Erfolgsmeldung: „Vielen Dank für Ihre Anfrage.“ Zweitaktion im Hero: „Design-Stile ansehen“ (→ `#stile`).

### Seiten
| Pfad | Zweck |
|---|---|
| `/` | Hero mit Partikel-Logo und Intro; Leistungen (4); Stil-Wähler `#stile`; „In vier Schritten online“ (Erstgespräch, Design-Entwurf, Umsetzung, Livegang); Preis-Kurzübersicht; Abschluss |
| `/leistungen/` | Vier Leistungen mit „Das ist enthalten“, Zusatzleistungen; Abschluss „Was soll Ihre Website können?“ |
| `/pakete/` | Pakete, Hosting & Pflege `#pflege`, FAQ „Gut zu wissen“; Abschluss „Unsicher, welches Paket passt?“ |
| `/portfolio/` | Sechs Stile als große Browser-Vorschauen; „Erste Kundenprojekte folgen“; Projektkarten als HTML-Kommentar |
| `/ueber-uns/` | Seitentitel „Über mich“: Felix Docter, Foto-Platz (ohne Foto T-Mosaik), Namensgeschichte, Werte Persönlich/Ehrlich/Modern/Durchdacht |
| `/kontakt/` | Anfrageformular, „Direkter Draht“, „So geht es weiter“ (Ich melde mich → Erstgespräch → Festes Angebot) |
| `/impressum/`, `/datenschutz/`, `/agb/` | Rechtstexte (AGB § 1–12, Datenschutz Abschnitt 1–13) |
| `/cookies/`, `/barrierefreiheit/` | wie bei Nalvo, zusätzlich Eintrag `tessaro-intro` |
| `/app/` | „Tessaro als App installieren“ |
| `/stats/` | passwortgeschützte Statistik (intern) |
| `kontakt.php` | Versand des Formulars |

Navigation: Leistungen · Pakete · Portfolio · Über mich + „Erstgespräch anfragen“. Footer: „Alle Preise netto zzgl. USt. · Angebot nur für Unternehmer (§ 14 BGB)“, App-Link unten.

### Interaktive Bausteine (müssen erhalten bleiben)
- **Partikel-Logo** (`assets/particles.js`, nur Startseite, Canvas 2D, rund 1.800 Partikel): Logo (3×3 Steine) ordnet sich zur Website-Skizze um; Maus schiebt Partikel weg,
  Klick/Antippen wechselt Logo ↔ Website. Pausiert außerhalb des Sichtfelds. Farben aus CSS-Variablen, folgt Hell/Dunkel. SVG-Ersatz ohne JavaScript.
- **Intro** beim ersten Besuch je Sitzung (`sessionStorage` `tessaro-intro`), ca. 3,5 s: Logo, Zoom in den mittleren Stein, blaue Blende, Überblenden.
  Überspringbar (Knopf „Intro überspringen“, Klick, Escape), Knopf „Intro erneut abspielen“; aus bei reduzierter Bewegung, in der App und bei Anker in der Adresse; CSS-Sicherheitsnetz nach 12 s.
- **Stil-Wähler mit 6 Stilen** (dieselbe Beispiel-Website „ihre marke“, per Klick und Pfeiltasten; „Stil 1 von 6“):
  | Stil | Ideal für | Überschrift der Vorschau |
  |---|---|---|
  | Minimal & Clean | Beratung, Kanzleien, Praxen | „Weniger ist mehr.“ |
  | Bold & Laut | Events, Fitness, Gastro | „Laut. Klar. Mutig.“ |
  | Dark Tech | Software, KI, IT | „Die Zukunft ist dunkel.“ |
  | Editorial | Handwerk, Manufakturen | „Geschichten, schön erzählt.“ |
  | Verspielt | Coaches, Apps, Kitas | „Schön, dass Sie da sind.“ |
  | Luxus | Immobilien, Hotels, Schmuck | „Exklusivität beginnt hier.“ |
- **Kontaktformular** (`kontakt.php`): Name (Pflicht, min. 2 Zeichen), Unternehmen (**optional**), E-Mail (Pflicht, gültig), Telefon (optional),
  Paket (Noch unsicher / Start / Business / Premium; ungültig → „Noch unsicher“), Nachricht (Pflicht, 10–3000 Zeichen), Unternehmer-Häkchen `business=1`, Datenschutz-Häkchen `consent=1`,
  Honeypot `website`, Mindestzeit 3000 ms (`elapsed`), max. 5 Anfragen/Std. je Verbindung (IP nur als Tages-Hash). Mail an Felix (Reply-To Absender) plus Eingangsbestätigung
  („Ich melde mich werktags innerhalb von 24 Stunden …“). Mit JavaScript JSON `{ok}` / `{ok:false, message}`, ohne JavaScript Weiterleitung `kontakt/?gesendet=1` bzw. `?fehler=1`.
  CORS für die Apps wie bei Nalvo.

### Tonalität
Ich-Form, persönlich, klar, auf Augenhöhe. Beispiel: „Ich gestalte keine Vorlage, sondern Ihre Website.“ Werte: „Ein fester Ansprechpartner statt Ticketsystem.“,
„Feste Preise und klare Empfehlungen, auch wenn die mal ‚weniger‘ lautet.“ Rechtstexte in Wir-Form.

### Markenelemente
- **Logo-Zeichen**: 3×3 abgerundete Quadrate (je 8×8, Abstand 3, Radius 1,6, viewBox 0 0 30 30). „T“ aus 5 Steinen: obere Reihe (oben rechts Orange, sonst Blau)
  plus mittlere Spalte in Blau; übrige 4 Steine #E2E6EE. Varianten im Logo-Blatt: dunkel (graue Steine #1E293B), App-Icon (weißes T auf Blau, orangener Stein), einfarbig Ink.
- **Wortmarke** „tessaro“, kleingeschrieben, Bricolage Grotesque 600 (vorher Space Grotesk), enge Laufweite.
- **Farben**: Ink #0F172A · Mosaik-Blau #3355FF (Hover #2440E0) · Orange #FF8A3D (sparsam: Logo-Stein, eine Markierung pro Seite) · Nebel #F4F5F8.
  Hell: Hintergrund #FFFFFF, Text gedämpft #475569. Dunkel: Hintergrund #0B1120, Wechselflächen #111A2E, Text #E6EAF2, gedämpft #A3AEC2, Link #8DA0FF.
- **Schriften** (seit der Neugestaltung am 13.12.2026, siehe DESIGN.md): Bricolage Grotesque (Überschriften), Instrument Sans (Text), Fraunces nur in den Stil-Vorschauen Editorial und Luxus. Vorher Space Grotesk und Inter.
- Wiederkehrend: Stein-Icons (T entsteht Stein für Stein), Mosaik-Linie im Abschluss, Browser-Rahmen für Vorschauen.

### Belegbare Alleinstellungsmerkmale
- Individuelle Websites statt Baukasten; Design, Entwicklung, SEO-Grundlagen, Hosting und Pflege aus einer Hand.
- Ein fester Ansprechpartner vom Erstgespräch bis zur Pflege, „ohne Ticketsystem und ohne Weiterreichen“.
- Feste Paketpreise, festes Angebot vorab, keine versteckten Kosten; Erstgespräch kostenlos und unverbindlich.
- Sechs Design-Stile als Ausgangspunkt, auf der Startseite live umschaltbar.
- Nutzungsrecht an der Website nach vollständiger Zahlung (AGB § 7); Website-Dateien nach Ende der Pflege auf Wunsch (§ 8).
- Kündigung bis zur Abnahme, berechnet werden nur erbrachte Leistungen, Rest der Anzahlung wird erstattet (§ 6).
- Die eigene Website ist Aushängeschild: sichtbar besser als typische Baukasten-Seiten (Auftrag).

### Aussagen, die im Betrieb stimmen müssen
„Antwort werktags innerhalb von 24 Stunden“ · „Hosting in Deutschland“ · Lieferzeiten „ca. 2 Wochen“ / „ca. 3–4 Wochen“ · „Sitz in Bessenbach“ · Erstattung binnen 14 Tagen.

---

## Fehlende Inhalte

- `[TODO: Gründerfoto als assets/felix-docter.webp, Hochformat 4:5, mind. 800 × 1000 px]` → Tessaro `/ueber-uns/`, `<img>`-Zeile im Kommentar in `tessaro_pages.py` einkommentieren.
- `[TODO: Persönlicher Text von Felix, 2–3 Sätze: warum Tessaro, was besser laufen soll]` → Tessaro `/ueber-uns/` unter „Felix Docter“ (Kommentar vorhanden).
- `[TODO: Echte Referenzprojekte mit Zustimmung der Kunden (AGB § 11), Screenshot unter assets/projekte/]` → Tessaro `/portfolio/`, kommentierte Projektkarten.
- `[TODO: Echte Kundenstimmen, nur mit Einwilligung und Prüfhinweis (§ 5b UWG)]` → beide Websites; bisher kein Abschnitt vorgesehen.
- `[TODO: Kennzahlen, Kundenlogos, Fallstudien, falls vorhanden]` → beide Websites; bisher bewusst nicht vorhanden.
- `[TODO: USt-IdNr. nach Erteilung]` → Impressum beider Websites, Abschnitt „Umsatzsteuer“ (Kommentar in `*_legal.py`).
- `[TODO: Gewerbeanmeldung abgeschlossen, „(in Anmeldung)“ entfernen]` → Impressum beider Websites.
- `[TODO: Entscheidung Kleinunternehmerregelung]` → Nalvo-AGB § 6 Abs. 2 (Ersatzsatz als Kommentar).
- `[TODO: Speicherdauer der Server-Logfiles bei ALL-INKL]` → Datenschutz beider Websites, Abschnitt 2 (Kommentar im Generator).
- `[TODO: iCloud-Absatz anpassen, falls die neuen Postfächer nicht zu iCloud weiterleiten]` → Datenschutz beider Websites (Nalvo Abschnitt 4).
- `[TODO: AVV mit ALL-INKL abschließen]` → Grundlage der Aussage in beiden Datenschutzerklärungen.
- `[TODO: AVVs mit Telefonie-, KI- und Sprachanbietern; AVV-Vorlage für Makler-Kunden]` → Nalvo AGB § 8, Datenschutz Abschnitt 9.
- `[TODO: Preise Nalvo (Einrichtung, Grundgebühr, ggf. Gesprächsminuten)]` → Nalvo FAQ „Was kostet Nalvo?“, ggf. `/leistungen/`; bisher bewusst keine Preise.
- `[TODO: onOffice-Status; wenn fertig, „geplant“ umstellen]` → Nalvo Startseite (Karte „Notizen ins CRM“, Schritt 04, FAQ), `/leistungen/#crm`, `/ablauf/` Schritt 04, Store-Beschreibung.
- `[TODO: Ort oder Videolink für den Kalendereintrag]` → `nalvo/api/config.php` `location` (derzeit leer, optional).
- `[TODO: Feste Korrekturschleifen und Stundensatz, optional]` → Tessaro-AGB § 3 (Vorschlag als Kommentar).
- `[TODO: Entscheidung 5-%-Pauschale nach § 648 Satz 3 BGB]` → Tessaro-AGB § 6 Abs. 4 (derzeit Verzicht).
- `[TODO: Vier Postfächer anlegen, dann live-schalten.py]` → `nalvo/assets/config.js`, `nalvo/api/config.php`, `tessaro/kontakt.php`, sichtbare Adressen.
- `[TODO: Domains bestellen, Verfügbarkeit prüfen; Markenrecherche „Nalvo“/„Tessaro“ bei DPMA und EUIPO]` → vor Domainkauf.
- `[TODO: Anwaltliche Prüfung aller Rechtstexte inkl. Cookie- und Barrierefreiheitsseite und Store-Datenschutzangaben]` → beide Websites, beide Apps.
- `[TODO: Bundle-IDs bestätigen (de.felixdocter.nalvo / de.felixdocter.tessaro); Support- und Datenschutz-URL in den Stores]` → `apps/`, `apps/STORE-TEXTE.md`.
- `[TODO: Berufs- bzw. IT-Haftpflichtversicherung]` → betrifft Haftungsbegrenzung in beiden AGB.

---

## Widersprüche in den Quellen (aufgelöst nach Rangfolge)

1. Business-Etikett: Auftrag „beliebt“ → gilt „Meine Empfehlung“ (Verlauf 19, Generator).
2. Nalvo-Startseite: Auftrag/PLAN „Ablauf in 3 Schritten“ → gilt 4 Schritte wie `/ablauf/` (Verlauf 16).
3. Nalvo-Abschnitt „Rechtssicherheit“ (Auftrag/PLAN) → gilt „So setzt Nalvo die gesetzlichen Vorgaben um“ (Verlauf 19).
4. Terminbuchung: Auftrag/PLAN „Slot-Raster nach Tagen“ → gilt Tag, dann Uhrzeit (Verlauf 16).
5. API-Vertrag: UEBERGABE „unverändert“, aber `book.php` und Prüfliste verlangen zusätzlich `business` (Pflicht). Gilt: Vertrag plus `business`.
6. Tessaro-Feld Unternehmen: `tessaro/LIESMICH.md` nennt es Pflicht → gilt optional (Verlauf 15, `kontakt.php`, Generator, Prüfliste 6).
7. Intro-Dauer Tessaro: Verlauf 12/13 ca. 6,5 s → gilt ca. 3,5 s (Verlauf 15).
8. Intro-Knopf: UEBERGABE „Intro abspielen“, Generator „Intro erneut abspielen“ (Seitentext maßgeblich).
9. Tessaro-App-Link: UEBERGABE „nur noch im Footer unten“, Generator zeigt „App“ zusätzlich im Handy-Menü.
10. Tessaro-Hero: PLAN „Hero-Mosaik aus Kacheln“ → gilt Partikel-Logo (Verlauf 11–15).
11. Tessaro-Perspektive: Auftrag „melden uns“, PLAN „Über uns“ → gilt Ich-Form, Titel „Über mich“, Pfad bleibt `/ueber-uns/` (Verlauf 15).
12. Pflege: beide LIESMICH sagen, Kopf/Fuß, Beispiel-Mails und Kontaktadresse direkt in den HTML-Dateien ändern → gilt: nur über die Generatoren, Adresse über `domain.py` `KONTAKT`.
13. Lighthouse: LIESMICH nennen 100 bzw. 96–100 → UEBERGABE: nach der Design-Überarbeitung nicht neu gemessen.
14. Apple-Entwicklerkonto: `LIESMICH-APPS.md` 99 € pro Jahr, Website-LIESMICH 99 $ pro Jahr.
15. `STORE-TEXTE.md`: Support-/Datenschutz-URL „offen: Domain“ → Domains stehen fest (nalvo.de, tessaro.de).
16. Store-Beschreibung Nalvo: „hören, wie ein Satz am Telefon klingt“ → Website und Werbetext: Stimme kommt vom Gerät, nicht von Nalvo (Verlauf 16).
17. Paket-Wortlaute: Auftrag „One-Pager im Wunsch-Stil“, „individuelles Design“, „SSL“, Premium ohne Dauer → gilt Generator: „One-Pager, gestaltet im Wunsch-Stil“, „Eigenes Design für jede Unterseite“, „SSL-Zertifikat“, „Zeitplan nach Umfang“.
18. Inhaltstabelle `nalvo/LIESMICH.md` ohne `cookies/`, `barrierefreiheit/`, `app/`, `stats/` (an anderer Stelle der Datei ergänzt).

Weitere Auffälligkeiten (kein Quellenwiderspruch):
- Tessaro-AGB § 8 hat zwei Absätze „(3)“ (`tessaro_legal.py`).
- Das Nalvo-Hero-Fenster zeigt keinen sichtbaren Hinweis „Beispiel mit Musterdaten“ (nur „Beispielansicht“ im Screenreader-Text), Postfach und Anrufprotokoll schon.
- „Demo-Modus“ in UEBERGABE betrifft nur Nalvo; Tessaro sendet nach dem Upload echt.
