# Ursprünglicher Auftrag (wörtlich übernommen, Stand 11.12.2026)

Diese Regeln gelten weiterhin für alle Änderungen. Spätere Wünsche stehen in `UEBERGABE.md` unter „Verlauf“.

---

# Auftrag: Zwei Firmen-Websites neu bauen (Nalvo und Tessaro)

Du bist Senior-Webentwickler und Designer. Baue in diesem Ordner zwei komplette, statische
Websites neu: `nalvo/` und `tessaro/`. Sie sollen professionell und hochwertig wirken
(Maßstab: figma.com, linear.app, stripe.com) und sofort auf einem normalen Webhosting
(Apache/PHP, z. B. IONOS oder All-Inkl) laufen.

Falls in dieser Umgebung Design-Skills installiert sind (z. B. „design-taste-frontend“,
„impeccable“, „frontend-design“, „web-design-guidelines“), lade und befolge sie.
Bei Widersprüchen gelten aber die Regeln in DIESEM Prompt (echte Firmendaten,
Impressumspflicht, DSGVO).

## Arbeitsweise
1. Im Ordner `alte-versionen/` liegen die letzten Versionen (lies zuerst `HINWEISE.md`):
   - `nalvo-website/`: die bisherige Nalvo-Website. Übernimm alle Texte, Rechtstexte,
     die Sprechtest- und Buchungslogik (assets/main.js, assets/config.js) und den API-Vertrag.
   - `tessaro-entwurf/`: die bisherigen Tessaro-Seiten als Design-Entwürfe. Übernimm Texte,
     Preise, Rechtstexte und den Design-Stil-Wähler (6 Stile), aber nicht den Code
     (Platzhalter wie {{cur.name}} und Inline-Styles neu umsetzen).
   - `logos/`: Logo-SVGs, Farben und Schriften beider Marken.
   Baue die neuen Websites in `nalvo/` und `tessaro/`. `alte-versionen/` nicht verändern.
2. Schreib einen kurzen Plan (Seitenstruktur, Abschnitte, Farben, Schrift) in `PLAN.md`.
3. Baue erst Nalvo komplett, dann Tessaro.
4. Prüfe jede Seite mit Playwright: Screenshots bei 1440, 1024, 768 und 390 px Breite.
   Schau dir die Screenshots an und behebe alles, was überlappt, abgeschnitten ist,
   seitlich scrollt oder unausgewogen wirkt. Prüfe alle Links und Formulare.
5. Zum Schluss: `LIESMICH.md` pro Website mit Upload-Anleitung und offenen Punkten.

## Technische Regeln (beide Websites)
- Reines HTML, CSS, JavaScript. Kein Framework, kein Build-Schritt.
- Jede Unterseite als eigener Ordner mit `index.html` (saubere URLs wie `/leistungen/`).
- Gemeinsame Dateien unter `assets/` (style.css, main.js, fonts/, logo.svg, favicon.svg).
- **Schriften selbst hosten** (woff2 in `assets/fonts/`, z. B. über npm `@fontsource`).
  KEIN Google-Fonts-CDN, kein externes Tracking, keine externen Skripte (DSGVO).
- Schriften: Nalvo **Plus Jakarta Sans**, Tessaro **Space Grotesk** (Überschriften) + **Inter** (Text).
- Responsive bis 320 px, kein seitliches Scrollen, Tap-Ziele mindestens 44 px.
- Barrierefreiheit: sichtbarer Fokus, Skip-Link „Zum Inhalt springen“, Alt-Texte,
  saubere Überschriften-Hierarchie, Kontrast mindestens 4,5:1 für Text.
- Hell- und Dunkelmodus (folgt der Systemeinstellung, Schalter in der Kopfzeile, gemerkt in localStorage).
- Dezente Bewegung: Hero erscheint einmal beim Laden, Hover-Effekte auf Buttons/Karten.
  Alles aus bei `prefers-reduced-motion`. Kein Parallax, keine Karussells.
- Pro Seite: title, meta description, Open-Graph-Tags, Favicon, theme-color.
- Sprache Deutsch (`lang="de"`), Sie-Form, klare und konkrete Texte ohne Werbefloskeln
  („nahtlos“, „revolutionär“, „next level“ usw. verboten), keine Ausrufezeichen.
- **Nichts erfinden:** keine Kundenstimmen, Bewertungen, Kundenlogos, Statistiken,
  Referenzprojekte oder Preise, die hier nicht stehen. Fehlt etwas, lass es weg oder
  markiere es in der LIESMICH als offenen Punkt, nie mit [Platzhaltern] auf der Seite.
- Keine Stockfotos von Personen, die als Team oder Kunden ausgegeben werden.
  Stattdessen nachgebaute Produktoberflächen in HTML/CSS (bei Nalvo) bzw.
  Website-Vorschauen (bei Tessaro).

## Rechtliche Angaben (für beide identisch, im Impressum vollständig nennen)
- Inhaber: Felix Docter, Einzelunternehmen (in Anmeldung)
- Anschrift: Haidstraße 5, 63856 Bessenbach, Deutschland
- Telefon: +49 160 5006190
- E-Mail: felixdocter@icloud.com
- Impressum nach § 5 DDG, Verantwortlich nach § 18 Abs. 2 MStV: Felix Docter.
- USt-IdNr.: noch nicht vorhanden. Im Impressum als HTML-Kommentar vormerken, nicht sichtbar.
- Angebot richtet sich ausschließlich an Unternehmer (§ 14 BGB).
- Keine Teilnahme an Verbraucherschlichtung.
- Datenschutzerklärung und AGB je Website: vorhandene Texte übernehmen und an die
  neuen Funktionen anpassen. Falls keine vorhanden sind, solide Vorlage schreiben und
  in der LIESMICH vermerken: „von einem Anwalt prüfen lassen“.

---

## Website 1: Nalvo (KI-Telefonie und E-Mail-Automatisierung)

**Was Nalvo ist:** Ein KI-Telefonassistent, der Anrufe annimmt, das Anliegen erfasst
(Name, Objekt, Rückrufnummer), Standardfragen beantwortet, Besichtigungstermine einträgt
und dringende Anliegen an einen Mitarbeiter durchstellt. Dazu E-Mail-Automatisierung:
eingehende Mails werden sortiert und bekommen einen Antwortentwurf, Routinefälle
werden automatisch beantwortet, Wichtiges bleibt zur Freigabe.
**Zielgruppe:** Immobilienmakler und Dienstleister mit viel Anrufaufkommen.
**CRM:** Erster Anschluss geplant für onOffice enterprise (als „geplant“ formulieren).
**Recht:** Nalvo sagt zu Beginn jedes Gesprächs, dass ein KI-Assistent spricht
(Art. 50 EU-KI-Verordnung). Auftragsverarbeitung nach Art. 28 DSGVO.
Aufzeichnung nur mit Einwilligung des Anrufers.
**Hauptaktion:** „Beratungstermin buchen“. Überall gleich formuliert.

**Marke:** Navy #0F2A44, Teal #14B8A6, Off-White #F4F5F1.
Teal ist auf hellem Grund als Buttonfarbe zu kontrastarm, für Buttons und Links
ein dunkleres Teal (ca. #0F766E) verwenden, helles Teal nur als Akzent.
Logo-Zeichen (64×64 SVG):
```svg
<svg viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#0F2A44"/>
<path d="M10 34 L21 24 L32 34 V47 H10 Z" fill="#14B8A6"/>
<path d="M38.5 26.6 A7 7 0 0 1 38.5 37.4" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round"/>
<path d="M43 21.3 A14 14 0 0 1 43 42.7" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<path d="M47.5 15.9 A21 21 0 0 1 47.5 48.1" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round" opacity=".4"/></svg>
```
Wortmarke: „nalvo“, kleingeschrieben, fett, enge Laufweite.

**Seiten:**
- `/` Start: Hero mit klarer Überschrift (z. B. „KI-Telefonie für Immobilienmakler“),
  darunter ein großes, nachgebautes App-Fenster: links Liste der heutigen Anrufe,
  rechts ein laufendes Gespräch (Anrufer fragt nach Besichtigung, Nalvo prüft freie
  Termine, schlägt Donnerstag 17:30 vor, Buttons „Termin eintragen“ / „Notiz ansehen“).
  Gesprächsteile erscheinen nacheinander als ruhige Animation.
  Danach: 4 Leistungskarten mit kleinen UI-Ausschnitten (Anruf annehmen, E-Mails sortieren,
  Dringendes durchstellen, Notizen ins CRM), Ablauf in 3 Schritten, Abschnitt Rechtssicherheit,
  FAQ (alle Antworten offen sichtbar), Abschluss mit Button, Footer.
- `/leistungen/` KI-Telefonie, E-Mail-Automatisierung, CRM-Anbindung im Detail.
- `/ablauf/` Was bei einem Anruf Schritt für Schritt passiert, plus Rechtshinweise.
- `/sprechtest/` Textfeld + Vorlagen-Buttons (Begrüßung, Terminbestätigung, Exposé-Anfrage),
  Stimmenauswahl, „Vorlesen“/„Stopp“ über die Web Speech API (speechSynthesis).
  Beste deutsche Stimme automatisch vorwählen (Namen mit Natural/Online/Premium/Google bevorzugen).
- `/termin/` Terminbuchung:
  - Freie Slots als Raster nach Tagen, belegte Slots ausgegraut und nicht klickbar.
  - Formular: Name, E-Mail, Telefon (optional), Thema, Nachricht (optional),
    Datenschutz-Checkbox, Honeypot-Feld gegen Spam.
  - **API-Vertrag beibehalten** (falls `api/` vorhanden ist, nicht kaputt machen):
    `GET ../api/slots.php` → `{ok, days:[{date, slots:[{time, key, status:"free"|"booked"|"past"}]}], topics?}`
    `POST ../api/book.php` (JSON: slot, name, email, phone, topic, message, consent, website, elapsed)
    → `{ok}` oder `{ok:false, message}`, Status 409 wenn der Slot weg ist.
  - `assets/config.js` mit `contactEmail`, `apiBase: "../api/"`, `demo: true|false`.
    Im Demo-Modus Beispielslots anzeigen und deutlich sagen, dass nichts gespeichert wird.
  - Nach Buchung: Bestätigung per E-Mail an Kunde und Felix, Slot danach belegt.
    Falls `api/` fehlt: schreibe `slots.php`, `book.php`, `config.php` neu
    (JSON-Datei als Speicher mit Dateisperre, E-Mail mit .ics-Anhang für den Apple-Kalender,
    Arbeitszeiten und gesperrte Tage in config.php einstellbar).
- `/impressum/`, `/datenschutz/`, `/agb/`.

Navigation: Leistungen, Ablauf, Sprechtest, Fragen (Anker auf der Startseite) +
Button „Beratungstermin buchen“. Auf dem Handy ein Vollbild-Menü.

---

## Website 2: Tessaro (Website-Agentur)

**Was Tessaro ist:** Webdesign-Agentur von Felix Docter. Individuelle Websites statt Baukasten:
Design, Entwicklung, SEO-Grundlagen, Hosting und Pflege aus einer Hand. Kostenloses,
unverbindliches Erstgespräch. Antwort werktags innerhalb von 24 Stunden.
**Name:** von lateinisch „tessera“ = Mosaikstein. Jede Website wird Stein für Stein gebaut.
**Hauptaktion:** „Erstgespräch anfragen“. Überall gleich formuliert.

**Marke:** Ink #0F172A, Mosaik-Blau #3355FF, Akzent Orange #FF8A3D (sparsam!), Nebel #F4F5F8.
Logo-Zeichen: 3×3 Raster aus abgerundeten Quadraten (je 8×8, Abstand 3, Radius 1,6,
viewBox 0 0 30 30). Ein „T“ aus 5 Steinen: obere Reihe alle drei (oben rechts orange,
sonst blau) plus mittlere Spalte darunter in Blau. Die restlichen 4 Steine hellgrau (#E2E6EE).
Wortmarke „tessaro“, kleingeschrieben, Space Grotesk 600, Laufweite −4,5 %.
Slogan: „Websites, die wirken“.

**Seiten:**
- `/` Start: Hero, Leistungen (Webdesign, Entwicklung, SEO & Sichtbarkeit, Hosting & Pflege),
  interaktiver **Design-Stil-Wähler**: dieselbe Beispiel-Website in 6 Stilen per Klick umschalten
  (Minimal & Clean: Beratung, Kanzleien, Praxen / Bold & Laut: Events, Fitness, Gastro /
  Dark Tech: Software, KI, IT / Editorial: Handwerk, Manufakturen / Verspielt: Coaches, Apps,
  Kitas / Luxus: Immobilien, Hotels, Schmuck), Ablauf in 4 Schritten (Erstgespräch,
  Design-Entwurf, Umsetzung, Livegang), Pakete, Abschluss, Footer.
- `/leistungen/` Die vier Leistungen im Detail mit „Das ist enthalten“-Listen, plus Zusatzleistungen
  (Logo & Branding, Texte, Relaunch).
- `/pakete/` Preise (netto zzgl. USt., nur für Unternehmer):
  - Start 890 € einmalig: One-Pager im Wunsch-Stil, mobil optimiert, Kontaktformular,
    Impressum & Datenschutzseite, ca. 2 Wochen
  - Business 1.990 € einmalig (als „beliebt“ markieren): bis zu 6 Unterseiten, individuelles
    Design, SEO-Grundoptimierung, Google Maps & Bewertungen, Terminbuchung oder
    Anfrageformular, ca. 3–4 Wochen
  - Premium ab 3.490 € einmalig: umfangreiche Website, Animationen & Extras, erweitertes SEO,
    Texterstellung, Hosting & Pflege für 12 Monate
  - Hosting & Pflege 49 € / Monat, monatlich kündbar: Hosting in Deutschland, Updates,
    Backups, SSL, kleine Änderungen
  - FAQ: Dauer, was der Kunde liefern muss, selbst bearbeiten, versteckte Kosten (nein, festes Angebot).
- `/portfolio/` Die 6 Design-Stile als große Website-Vorschauen in Browser-Rahmen.
  Es gibt noch KEINE Kundenprojekte, also keine erfundenen Referenzen.
  Statt Platzhalterkarten einen Abschnitt „Erste Kundenprojekte folgen“ und als
  HTML-Kommentar vorbereitete Projektkarten.
- `/ueber-uns/` Felix als Gründer, die Namensgeschichte (tessera), Werte: Persönlich (fester
  Ansprechpartner), Ehrlich (feste Preise, klare Empfehlungen), Modern (aktuelle Technik,
  schnell und sicher), Durchdacht (jedes Element hat einen Zweck). Gründer-Foto: Platz
  vorsehen, aber ohne Foto gut aussehen. Persönlichen Text NICHT erfinden, als
  HTML-Kommentar vormerken.
- `/kontakt/` Anfrageformular: Name, Unternehmen, E-Mail, Telefon (optional),
  Paket-Auswahl (Noch unsicher / Start / Business / Premium), Nachricht, Datenschutz-Checkbox.
  Versand über `kontakt.php` (neu schreiben: Validierung, Honeypot, Mail an Felix und
  Eingangsbestätigung an den Absender). Daneben direkter Kontakt und „So geht es weiter“
  (melden uns → Erstgespräch → festes Angebot).
- `/impressum/`, `/datenschutz/`, `/agb/`.

Tessaro ist selbst das Aushängeschild der Agentur: Die Seite muss sichtbar besser sein
als typische Baukasten-Seiten (saubere Typografie, großzügiger Weißraum, präzises Raster,
ein starker Moment pro Seite, z. B. der Stil-Wähler).

---

## Abschluss
- Alle Links prüfen (keine toten Links, kein `href="#"`).
- Lighthouse oder vergleichbar: Performance, Accessibility und SEO jeweils ≥ 95 anpeilen.
- `LIESMICH.md` je Website: Upload per FTP, wo E-Mail-Adresse und Demo-Modus umgestellt
  werden, welche Inhalte noch fehlen (USt-IdNr., Gründerfoto, persönlicher Text,
  Referenzprojekte, anwaltliche Prüfung der Rechtstexte, Domain für canonical-Links).
- Zum Schluss: kurze Zusammenfassung, was gebaut wurde und was ich noch liefern muss.
