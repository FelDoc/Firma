# DESIGN.md: Nalvo und Tessaro

Stand: 13.12.2026. Gemeinsame Grundlage für alle Arbeiten an beiden Websites. Fakten stehen in `PROJEKT-BRIEF.md`,
die Analyse der Referenzseiten in `RECHERCHE.md`. Verbindliche Regeln: `werkzeuge/AUFTRAG-ORIGINAL.md`.
Wer an den Seiten arbeitet, liest diese Datei zuerst und hält sich daran.

## 1. Recherche in einem Absatz

Die guten Seiten der Branche (Synthflow, Parloa, Linear, Propstack) halten ein einziges Abschnittsmuster durch:
Überschrift links, ein erklärender Satz rechts, darunter das echte Produkt. Sie zeigen glaubwürdige Daten in der
Sprache der Kundschaft statt Symbolbildern, und sie haben genau einen starken Button. Die guten Studios
(Locomotive, Studio Freight, Rauno) zeigen Können durch Ordnung: ein sichtbares Raster, große Typografie zwischen
Haarlinien, eine einzige Akzentfarbe, ein starker Moment pro Seite. Gemieden werden: lila Verläufe, Leuchtkugeln,
Frau mit Headset, Zahlenbänder ohne Beleg, Logo-Wände, sechs gleiche Icon-Kacheln, überladene erste Bildschirme.

## 2. Richtungen und Wahl

### Nalvo

| | A „Gesprächsnotiz“ | B „Leitstelle“ | C „Exposé“ |
|---|---|---|---|
| Moodboard | Telefonnotizblock und Maklerakte: helles, leicht graues Papier, Navy-Tinte, Haarlinien, Uhrzeiten am Rand, gesprochene Sätze wie ein gesetztes Protokoll | Dunkle Leitstelle in der Nacht: Navy fast schwarz, leuchtendes Teal, Wellenformen, Statusanzeigen | Hochglanz-Exposé: große Raumfotos, viel Weiß, dünne Versalien |
| Schriftpaar | Newsreader (Serife mit optischer Größe) + Geist, Zeiten und Daten in Geist Mono | Geist + Geist Mono | Cormorant + Inter |
| Farbe | Off-White #F4F5F1, Navy #0F2A44, Teal nur als Signal | Navy #07131F, Teal #2DD4BF | Weiß, Graphit, Gold |
| Prägende Idee | Das Telefonat wird als gesetztes Gesprächsprotokoll gezeigt: Sprecher in Mono am Rand, gesprochene Sätze in der Serife | Live-Dashboard mit pulsierender Wellenform | Vollbild-Fotos von Wohnungen |
| Urteil | **gewählt** | KI-Klischee, wirkt technisch und kühl auf Makler | keine echten Fotos vorhanden, Stockfotos verboten |

**Warum A:** Makler arbeiten mit Exposés, Akten und Gesprächsnotizen, nicht mit Dashboards. Eine ruhige, gesetzte
Seite auf Papierton wirkt wie ein verlässliches Büro und nicht wie ein KI-Start-up. Das Gesprächsprotokoll zeigt
das Produkt selbst als stärkstes Bild und bleibt bei den Fakten, ohne Stockfotos oder erfundene Zahlen.

### Tessaro

| | A „Setzkasten“ | B „Atelier“ | C „Nachtstudio“ |
|---|---|---|---|
| Moodboard | Schweizer Raster, Setzkasten und Mosaikfuge: weiße Fläche, feine Spaltenlinien, große Grotesk, das 3×3-Logo als Maßeinheit | Skizzenbuch: warmes Papier, Serife, Bleistiftlinien | Dunkle Bühne, WebGL, eigener Cursor |
| Schriftpaar | Bricolage Grotesque (Display) + Instrument Sans (Text) | Fraunces + Inter | Space Grotesk + JetBrains Mono |
| Farbe | Weiß und Nebel #F4F5F8, Ink #0F172A, Mosaik-Blau #3355FF für Aktionen, genau ein orangener Stein pro Seite | Creme, Braun, Blau | Schwarz, Neonblau |
| Prägende Idee | Das Raster ist sichtbar und selbst die Marke: Partikel-Logo setzt sich zur Website-Skizze zusammen, der Stil-Wähler ist ein Musterbuch | Handgezeichnete Prozess-Skizzen | Effekte und Szenen |
| Urteil | **gewählt** | zu nah an Nalvo, verkauft kein präzises Handwerk | Technik als Selbstzweck, schreckt kleine Firmen ab |

**Warum A:** Tessaro heißt Mosaikstein, und das Logo ist bereits ein Raster: Wenn das Raster die Seite ordnet, wird
der Name sichtbar, ohne erklärt zu werden. Die Kundschaft sind kleine Unternehmen, die eine klare, verlässliche
Website wollen, und genau das beweist eine präzise, ruhige Seite mit einem einzigen starken Moment. Bricolage
Grotesque hat mehr Charakter als die üblichen Groteskschriften und bleibt trotzdem sachlich.

## 3. Gemeinsame Regeln

- Ein Abschnittsmuster pro Website, überall gleich: Überschrift links (7 von 12 Spalten), Satz und Textlink rechts
  (Klasse `.sec-head`), darunter der Inhalt. Auf dem Handy untereinander.
- 12-Spalten-Raster, Spaltenabstand 24 px, Inhaltsbreite 1240 px, Seitenrand `clamp(20px, 4vw, 56px)`.
- Ein Hauptbutton pro Bildschirm; die Zweitaktion ist ein Textlink oder ein leiser Button.
- Keine Kicker-Zeilen über Überschriften, keine Abschnittsnummern außer bei echten Reihenfolgen (Ablauf).
- Keine gleichen Icon-Kacheln als Gestaltungsidee: Leistungen sind Verzeichnisse zwischen Haarlinien, mit echtem
  Ausschnitt (Nalvo) oder Stein-Index (Tessaro).
- Keine Verläufe, kein Glas-Effekt, keine farbigen Leuchtschatten, keine Seitenbalken an Karten.
- Bewegung: Hero erscheint einmal (`data-enter`), sonst nur Hover und die genannten Momente. Nichts blendet beim
  Scrollen ein. Bei `prefers-reduced-motion` steht alles still und ist sofort sichtbar.
- Texte: Sie-Form, keine Ausrufezeichen, keine Floskeln, nichts erfinden. Nalvo „wir“, Tessaro „ich“,
  Rechtstexte „wir“. Beispielansichten tragen sichtbar „Beispiel mit Musterdaten“.
- Platzhalter für fehlende Inhalte nie sichtbar auf der Seite (Auftrag), sondern als HTML-Kommentar
  `<!-- [TODO: …] -->` im Generator und in `PROJEKT-BRIEF.md`.

## 4. Nalvo: System

### Typografie
| Stufe | Schrift | Größe | Zeilenhöhe | Laufweite |
|---|---|---|---|---|
| Display (Hero-H1, Abschluss) | Newsreader 400 | `clamp(44px, 6.9vw, 100px)` | .98 | −.028em |
| H1 Unterseite | Newsreader 400 | `clamp(42px, 5.6vw, 80px)` | 1.02 | −.024em |
| H2 | Newsreader 420 | `clamp(34px, 4.2vw, 60px)` | 1.06 | −.018em |
| H3 | Newsreader 420 | `clamp(23px, 2vw, 28px)` | 1.18 | −.01em |
| Lead | Geist 400 | `clamp(18px, 1.5vw, 21px)` | 1.55 | 0 |
| Text | Geist 400 | 17 px | 1.6 | 0 |
| Klein | Geist | 15 px | 1.5 | 0 |
| Daten, Zeiten, Etiketten | Geist Mono | 12.5–13 px | 1.4 | .01–.04em |

`text-wrap: balance` für Überschriften (Hero-H1 `wrap`, damit „Immobilienmakler“ ganz bleibt), `pretty` für Text,
`tabular-nums` für alle Zeiten. UI-Texte in Programmansichten bleiben in Geist.

### Farben
| Token | Hell | Dunkel | Verwendung |
|---|---|---|---|
| `--paper` | #F4F5F1 | #0B1A29 | Seitengrund |
| `--paper-2` | #EBEDE6 | #0E2134 | Wechselflächen, Footer |
| `--surface` | #FFFFFF | #11253B | Programmfenster, Felder |
| `--ink` | #0F2A44 | #ECEEE8 | Text (13,4 : 1 / 15,0 : 1) |
| `--muted` | #4F5F6F | #A3B2C0 | Nebentext (6,0 : 1 / 8,1 : 1) |
| `--primary` | #0F2A44 | #ECEEE8 | Hauptbutton (Primärfarbe Navy) |
| `--link` | #0F766E | #5EEAD4 | Links, Textlinks (5,0 : 1 / 11,9 : 1) |
| `--signal` | #14B8A6 | #2DD4BF | Akzent Teal: Punkte, Live, Schallbögen. Nie für Text auf Hell |
| `--band` | #0F2A44 | #071321 | Rechtsband |

### Abstände, Radien, Schatten
- Abstände: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128 px (`--s1` bis `--s10`). Abschnitte `clamp(80px, 10vw, 144px)`.
- Radien: 6 px (Etiketten, kleine Knöpfe), 10 px (Buttons, Felder, kleine Karten), 16 px (Programmfenster, Panels).
- Schatten: `--shadow-1` (kleine Ausschnitte), `--shadow-2` (Programmfenster). Sonst Haarlinien.

### Bewegung
`--t-fast` 140 ms (Hover), `--t-ui` 240 ms (Zustände), `--t-enter` 700 ms (Eintritt). Easing `--ease-out`
`cubic-bezier(.16, 1, .3, 1)`. Momente: Gesprächsprotokoll im Hero (Zeilen erscheinen nacheinander, Gesprächsdauer
zählt), Postfach-Vorschau (bedienbar). Schallbögen im Abschluss pulsieren ruhig.

### Komponenten (Klassen)
- Button `.btn` (Navy), `.btn-quiet` (Umriss), `.btn-sm`, `.btn-lg`; Zustände hover (hebt 1 px), active (drückt),
  focus-visible (2 px Teal-Ring), `[disabled]`, Laden `.is-loading` oder `[aria-busy="true"]`.
- Textlink `.text-link` mit Pfeil und gezeichneter Unterstreichung.
- Felder: `input`, `select`, `textarea` mit 48 px Höhe, Fehler `[aria-invalid="true"]` + `.field-error`.
- Abschnittskopf `.sec-head`, Leistungsverzeichnis `.svc-list`, Ablauf `.flow`, Rechtsband `.law`, Fragen `.faq-grid`,
  Abschluss `.closing`, Programmfenster `.protocol` und `.app`, Ausschnitt `.mini`, Etikett `.tag`.
- Navigation: helle Kopfzeile, Haarlinie ab dem ersten Scrollen, Unterstreichung bei Hover und aktueller Seite.
- Footer: Wechselfläche, Spaltenköpfe in Mono-Versalien.

## 5. Tessaro: System

### Typografie
| Stufe | Schrift | Größe | Zeilenhöhe | Laufweite |
|---|---|---|---|---|
| Display (Hero-H1, Abschluss) | Bricolage Grotesque 600 | `clamp(48px, 7.4vw, 108px)` | .92 | −.038em |
| H1 Unterseite | Bricolage Grotesque 600 | `clamp(44px, 6vw, 88px)` | .96 | −.04em |
| H2 | Bricolage Grotesque 600 | `clamp(36px, 4.6vw, 64px)` | 1 | −.035em |
| H3 | Bricolage Grotesque 600 | `clamp(22px, 1.9vw, 27px)` | 1.15 | −.02em |
| Lead | Instrument Sans 400 | `clamp(18px, 1.5vw, 21px)` | 1.5 | 0 |
| Text | Instrument Sans 400 | 17 px | 1.6 | 0 |
| Index, Preise | Bricolage Grotesque, `tabular-nums` | | | |

### Farben
| Token | Hell | Dunkel | Verwendung |
|---|---|---|---|
| `--ground` | #FFFFFF | #0B0F1A | Seitengrund |
| `--ground-2` | #F4F5F8 (Nebel) | #111726 | Wechselflächen |
| `--surface` | #FFFFFF | #151C2C | Karten, Felder |
| `--ink` | #0F172A | #E8EBF2 | Text (17,9 : 1) |
| `--muted` | #475569 | #9AA3B5 | Nebentext (6,9 : 1 auf Nebel / 7,5 : 1) |
| `--primary` | #3355FF | #3355FF | Buttons, aktive Zustände (weißer Text 5,4 : 1) |
| `--link` | #2A44E8 | #8DA0FF | Links (6,8 : 1 / 7,8 : 1) |
| `--orange` | #FF8A3D | #FF8A3D | Akzent: genau ein Stein pro Seite (Logo ausgenommen), nie Text |
| `--stone` | #E2E6EE | #242C3E | graue Steine im Logo und Mosaik |

### Raster und Maß
Das Logo hat Steine 8 und Fugen 3. Daraus: Spaltenlinien im Hero und Footer als feine Haarlinien, Mosaik-Marker aus
drei Steinen an Abschnittsanfängen statt Kicker-Text (nur als Ornament, `aria-hidden`).

### Abstände, Radien, Schatten
Gleiches 4/8-System wie Nalvo. Radien 4 px (Steine, Etiketten), 8 px (Buttons, Felder), 14 px (Browserrahmen,
Karten). Schatten nur für Browserrahmen der Vorschauen.

### Bewegung
Gleiche Dauern und Easings wie Nalvo. Momente: Partikel-Logo setzt sich zur Website-Skizze zusammen (Startseite,
einmal), Stil-Wähler wechselt die Beispiel-Website (Klick). Steine im Mosaik-Marker heben sich bei Hover.

## 6. Prüfen

Jede Änderung: `PYTHONDONTWRITEBYTECODE=1 python3 werkzeuge/generator/erzeugen.py`, dann Screenshots bei
1440, 1024, 768, 390 und 320 px in Hell und Dunkel (`werkzeuge/tests/shot.js`), kein seitliches Scrollen,
keine Konsolenfehler, axe ohne Verstöße, Lighthouse ≥ 95 in allen Kategorien.
