> **Überholt seit 13.12.2026:** Farben, Schriften und Seitenaufbau gelten jetzt laut `DESIGN.md`. Dieser Plan bleibt nur als Verlauf erhalten.

# Plan: Nalvo und Tessaro

Beide Websites: statisches HTML/CSS/JS, jede Unterseite als Ordner mit `index.html`, relative Links
(`../leistungen/`), damit die Seiten im Hauptverzeichnis und in einem Unterordner laufen.
Gemeinsame Dateien in `assets/`. Schriften als woff2 aus `@fontsource-variable` (OFL-Lizenz liegt bei).
Hell/Dunkel nach System, Schalter in der Kopfzeile, gespeichert in `localStorage`.
Bewegung: Hero erscheint einmal, Hover auf Buttons/Karten, sonst Ruhe. Alles aus bei `prefers-reduced-motion`.

## Nalvo (Art: Software, B2B-Dienst für Makler)

**Farben**
| Rolle | Hell | Dunkel |
|---|---|---|
| Hintergrund | Off-White #F4F5F1 | #0A1C2E |
| Fläche (Karten, App-Fenster) | #FFFFFF | #0F2A44 |
| Text | Navy #0F2A44 | #E8EEF3 |
| Text gedämpft | #4B5D70 | #A5B6C6 |
| Button / Link | Teal dunkel #0F766E (Hover #115E59) | Teal #2DD4BF auf Navy-Text |
| Akzent (Flächen, Punkte, Logo) | Teal #14B8A6 | Teal #14B8A6 |

**Schrift:** Plus Jakarta Sans (variabel 200–800). H1 bis 72 px, 760, Laufweite −3 %. Fließtext 17 px.

**Seiten**
- `/` Hero (H1 „KI-Telefonie für Immobilienmakler“, Satz, Hauptbutton + Sprechtest) → großes App-Fenster:
  links „Heute“ mit 6 Anrufen, rechts laufendes Gespräch, das Zeile für Zeile erscheint, Terminvorschlag
  Do 17:30 mit „Termin eintragen“ / „Notiz ansehen“ → 4 Leistungskarten mit UI-Ausschnitt →
  Ablauf in 3 Schritten → Rechtssicherheit (dunkles Navy-Band) → Fragen (alle Antworten offen) →
  Abschluss mit Button → Footer.
- `/leistungen/` KI-Telefonie, E-Mail-Automatisierung, CRM-Anbindung: je Text + Liste + UI-Ausschnitt, abwechselnd.
- `/ablauf/` Anruf in 4 Schritten als Zeitleiste mit Gesprächsausschnitten, dann Rechtshinweise.
- `/sprechtest/` Textfeld, Vorlagen, Stimmenauswahl (beste deutsche Stimme vorgewählt), Vorlesen/Stopp, Pegel-Animation beim Sprechen.
- `/termin/` Slot-Raster nach Tagen + Formular, API-Vertrag wie bisher; neues `api/` (slots.php, book.php, config.php, lib.php, JSON-Speicher mit Sperre, Mails mit .ics).
- `/impressum/`, `/datenschutz/`, `/agb/` aus der alten Website, Platzhalter entfernt.

Navigation: Leistungen · Ablauf · Sprechtest · Fragen + „Beratungstermin buchen“. Handy: Vollbild-Menü.

## Tessaro (Art: Dienstleistung, Webdesign-Agentur)

**Farben**
| Rolle | Hell | Dunkel |
|---|---|---|
| Hintergrund | #FFFFFF, Wechselflächen Nebel #F4F5F8 | #0B1120, Wechselflächen #111A2E |
| Text | Ink #0F172A | #E6EAF2 |
| Text gedämpft | #475569 | #A3AEC2 |
| Button / Link | Mosaik-Blau #3355FF (Hover #2440E0) | Button #3355FF, Link #8DA0FF |
| Akzent sparsam | Orange #FF8A3D (Logo-Stein, eine Markierung pro Seite) | gleich |

**Schrift:** Space Grotesk 600 für Überschriften (−3 % bis −4,5 %), Inter für Text. Fraunces nur in den
Stil-Vorschauen Editorial und Luxus.

**Starker Moment je Seite:** Start: Hero-Mosaik, das sich beim Laden zu einer Website-Vorschau zusammensetzt,
und der Stil-Wähler. Leistungen: Leistungsliste mit Stein-Index. Pakete: Preistabelle mit hervorgehobenem Business.
Portfolio: sechs große Browser-Vorschauen. Über uns: großes T-Mosaik mit Namensgeschichte. Kontakt: Formular + nächste Schritte.

**Seiten**
- `/` Hero → Leistungen (4) → Stil-Wähler (6 Stile) → Ablauf (4 Schritte) → Pakete (3 + Pflege) → Abschluss → Footer.
- `/leistungen/`, `/pakete/` (+ FAQ), `/portfolio/` (6 Vorschauen, „Erste Kundenprojekte folgen“, Projektkarten als Kommentar),
  `/ueber-uns/` (Foto-Platz, Text als Kommentar), `/kontakt/` (Formular → `kontakt.php`), `/impressum/`, `/datenschutz/`, `/agb/`.

Navigation: Leistungen · Pakete · Portfolio · Über uns + „Erstgespräch anfragen“.

## Prüfung
Playwright: jede Seite bei 1440, 1024, 768, 390 (und 320 auf Überlauf), Screenshots ansehen, Links und Formulare
automatisch prüfen, Lighthouse-Werte mit dem vorinstallierten Chromium messen.

## Stand (11.12.2026)
Beide Websites fertig gebaut und geprüft (Screenshots 1440/1024/768/390/320, Links, Formulare, Lighthouse).
Upload-Anleitung und offene Punkte: `nalvo/LIESMICH.md` und `tessaro/LIESMICH.md`.
Design-Skill „design-taste-frontend“ wurde geladen; wo er den Vorgaben widerspricht (vollständige Anschrift und
Telefonnummer im Impressum, keine Stockfotos, mehrseitige Websites statt „ein Abschnitt pro Bildschirm“), gelten die Vorgaben des Auftrags.
