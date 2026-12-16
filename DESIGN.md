# DESIGN.md: Nalvo und Tessaro (Neugestaltung 2)

Stand: 15.12.2026. Ersetzt das System vom 13.12.2026 („Gesprächsnotiz“ / „Setzkasten“). Fakten: `PROJEKT-BRIEF.md`, Produktwahrheit: `PRODUCT.md`,
Recherche: `RECHERCHE.md` und `recherche-2/`. Entwürfe der Wahl: `entwuerfe/` (Figma-Datei „Nalvo & Tessaro – Neugestaltung“).
Wer an den Seiten arbeitet, liest diese Datei zuerst.

## 0. Entscheidung des Inhabers (Phase B)

Je Marke wurden drei Welten als Bildentwurf gezeigt (impeccable `concept-seed`, Seeds Nalvo `seed:ec491b45d78627b6`, Tessaro Lauf `82a42c10…`).
Gewählt wurde jeweils eine **Kombination**:

| Marke | Gewählt | Lesart |
|---|---|---|
| Nalvo | A „Schaufenster am Abend“ + B „Exposé“ | Die Seite öffnet zur blauen Stunde im beleuchteten Maklerbüro, das Telefon klingelt, Nalvo nimmt ab. Darunter spricht die Seite die Sprache eines Exposés: Raumfotos leerer Wohnungen, Grundriss-Linien, Datenblätter. |
| Tessaro | A „Modellbau“ + C „Studio-Standard“ | Material und Licht vom Architektur-Modellbautisch (Hartschaum, Karton, Streiflicht), Maßstab und Technik eines Award-Studios: sehr große Schrift, echte 3D-Szene, dunkle Bühnen-Abschnitte. |

## 1. Gemeinsame Regeln

- **Recht und Wahrheit** (unverändert): nichts erfinden, Beispielansichten tragen sichtbar „Beispiel mit Musterdaten“, keine Menschen in generierten Bildern,
  jedes Bild in `BILDNACHWEIS.md`, Rechtsseiten inhaltlich unverändert, nichts von fremden Servern.
- **Ein Hauptbutton pro Bildschirm.** Zweitaktion ist ein Textlink.
- **Kein Abschnittsmuster zweimal hintereinander.** Jeder Abschnitt hat ein eigenes Bild oder Erlebnis.
- **Bilder**: `pic()` aus `werkzeuge/generator/bilder.py` (AVIF + WebP, mehrere Breiten, feste Maße, `loading="lazy"` außer Hero). Quellen in
  `werkzeuge/bilder-quelle/<marke>/` mit `BILDER.json` (Alt-Texte, Prompt). Dekorative Bilder `alt=""`.
- **Bewegung**: Lenis (weiches Scrollen) + GSAP ScrollTrigger in `assets/motion.js`, selbst gehostet in `assets/vendor/`. Alles Inhaltliche ist ohne
  Skript sichtbar. `prefers-reduced-motion`: kein Lenis, keine Scroll-Animationen, keine WebGL-Szene, Fotos als Ersatz.
- **WebGL**: nur je ein Signature-Moment pro Website, pausiert außerhalb des Sichtfelds und im Hintergrund-Tab, Pixelverhältnis begrenzt.
- **Barrierefreiheit**: WCAG 2.2 AA, Kontrast ≥ 4,5 : 1 (auch Text auf Fotos, dafür Verläufe als Abdunkelung), Fokus sichtbar (auf dunklen
  Flächen helle Fokusfarbe), Tap-Ziele ≥ 44 px, kein seitliches Scrollen ab 320 px.
- **Texte**: Sie-Form, keine Ausrufezeichen, Nalvo „wir“, Tessaro „ich“, Rechtstexte „wir“; mit „unslop“ geprüft.

## 2. Nalvo: „Abendbüro mit Exposé“

**These:** Nalvo ist das Büro, das abends noch ans Telefon geht. Statt KI-Dashboard (Kategorie-Standard) zeigt die Seite einen Ort und ein Dokument,
die jeder Makler kennt: das eigene Schaufenster nach Feierabend und das Exposé.

### Farbe (Strategie: Committed, Navy trägt Hero, Rechtsband, Abschluss und Fuß)
| Token | Hell | Dunkel | Rolle |
|---|---|---|---|
| `--night` | #0A1A2B | #0A1A2B | Abendflächen (Hero, Rechtsband, Abschluss, Fuß) |
| `--night-ink` / `--night-muted` | #EEF1F4 / #A9B8C7 | gleich | Text auf Abend (15,5 : 1 / 8,7 : 1) |
| `--lamp` | #F2C38B | gleich | Wolfram-Licht: Rechtsverweise, Fokus auf Abend (10,8 : 1) |
| `--paper` | #F3F4F1 | #0A1A2B | Exposé-Tag: Grund |
| `--surface` | #FFFFFF | #11253B | Datenblätter, Fenster |
| `--ink` | #0F2A44 | #ECEEE8 | Text |
| `--muted` | #4F5F6F | #A3B2C0 | Nebentext (≥ 6 : 1) |
| `--primary` | #14B8A6 | #2DD4BF | Hauptbutton, Text darauf Navy #0F2A44 (5,9 : 1 / 7,9 : 1) |
| `--link` | #0F766E | #5EEAD4 | Links (5,0 : 1 auf Papier) |
| `--signal` | #14B8A6 | #2DD4BF | Live-Punkte, Grundriss-Route |

Markenfarben Navy #0F2A44 und Teal #14B8A6 bleiben im Logo unverändert.

### Schrift
- **Archivo** (variabel, wght 100–900, wdth 62–125 %, OFL) für alles Gesetzte. Überschriften schmal (`font-stretch` 72–88 %), Gewicht 620–660,
  Laufweite −0,02 bis −0,035 em: das wirkt wie Schaufensterbeschriftung und Exposé-Titel. Fließtext 100 % Breite, 400.
- **Geist Mono** nur für Uhrzeiten, Daten, Etiketten („16:42“, „Art. 50 EU-KI-Verordnung“).
- Skala: Display `clamp(46px, 8vw, 128px)`, H1 `clamp(42px, 6vw, 92px)`, H2 `clamp(34px, 4.6vw, 68px)`, H3 `clamp(23px, 2vw, 28px)`, Lead
  `clamp(18px, 1.5vw, 21px)`, Text 17 px, Klein 15 px, Mono 13 px.
- Kaufschriften zum späteren Tausch: siehe Abschnitt 4.

### Komponenten und Muster
- **Hero** `.hero-night`: 3D-Szene „Telefon“ (Entwurf R3, vom Inhaber gewählt): reduziertes Navy-Tischtelefon auf Eiche im Lampenlicht,
  klingelt im deutschen Rhythmus (1 s Ton, 4 s Pause) mit flachen Teal-Schallringen; nach drei Rufen hebt sich der Hörer, die Anzeige zeigt
  „Ruftakt“, eine Gesprächsnotiz („Beispiel mit Musterdaten“) gleitet heraus. Modul `nalvo/assets/stage.js` (Quelle
  `werkzeuge/stage/ruftakt-stage-src.js`), nur auf geeigneten Geräten (echte WebGL-Grafik, keine reduzierte Bewegung, kein Datensparmodus,
  nicht in der App), Abbruch bei zu langsamer Bildrate, zeichnet nur sichtbar. Text links, Szene rechts in `[data-phone3d]`, die erst hinter
  der Textspalte beginnt (`--hn-text` = 6,1 × Display-Größe ≈ Breite der H1) und links per Maske ausläuft: die Szene liegt nie über der Schrift.
  Bis 1023 px steht sie als eigene Fläche über dem Text. Hintergrund hell Papier mit weichem Licht, dunkel Navy-Verlauf; Kopfzeile darüber
  hell dunkel, dunkel hell. Standbild derselben Szene (`ruftakt-szene*`, hell/dunkel, breit 7 : 10 / schmal 8 : 5) ist sofort sichtbar (LCP,
  Rückfall, reduzierte Bewegung); die Szene rechnet dessen `object-fit: cover`-Ausschnitt nach und überblendet deckungsgleich (1,2 s).
  Rechts unten Pause-Knopf (nur solange die Szene läuft, `aria-pressed`) und Sprung zur Erzählung, beide auf ruhigem Grund.
  Kopfzeile liegt transparent darüber (`body.home`). Kontrast: Text auf Papier bzw. Navy, nie auf Holz (Fließtext ≥ 6 : 1).
- **Erzählung** `.story`: „Ein Anruf, vom Klingeln bis zur Notiz“. Ab 1024 px angeheftete Bühne mit drei Zuständen (`data-stage` 1 Klingeln,
  2 Gespräch = Gesprächsdemo, 3 Gesprächsnotiz als Exposé-Datenblatt). Darunter nacheinander.
- **Exposé** `.expose`: Raumfoto links (angeheftet), Leistungen als Objektdaten (`.xp-row`: Schlüssel in Mono, Titel, Satz, Pfeil-Knopf).
- **Postfach** `#postfach`: interaktive Vorschau (unverändert in Funktion).
- **Grundriss** `.plan`: Ablauf in vier Räumen, die Route des Anrufs zeichnet sich beim Scrollen.
- **Abend-Bänder** `.law-night`, `.closing-night`: Navy mit Foto, Text immer auf abgedunkelter Fläche.
- **Unterseiten**: Seitenkopf mit eigenem Foto (Exposé-Tag), Datenblatt-Raster für Fakten, Abschluss am Abend.
- Radien: 4 px für Fotos (Papierabzug), 10–16 px für Programmfenster, Pillen nur für Etiketten. Schatten nur unter Fenstern.

### Bewegung (`--ease-out: cubic-bezier(.16,1,.3,1)`)
Hero-Eintritt einmal (CSS `data-enter`), Bilder decken sich von unten auf (`clip-path`, 1,2 s), Erzählung wechselt Zustand mit 0,6 s Überblendung,
Grundriss-Route an Scrollposition gekoppelt, Hero-Szene zieht beim Wegscrollen um 12 % zurück; die Szene selbst bewegt sich nur
mit der Maus (leichte Parallaxe) und lässt sich anhalten.

## 3. Tessaro: „Modellbau auf der Studio-Bühne“

**These:** Eine Website wird gebaut wie ein Architekturmodell: Stein für Stein, unter echtem Licht. Statt Glas-Blob und Laufband (Studio-Standard)
zeigt die Seite das Logo als neun Modellbau-Steine, die sich vor den Augen des Besuchers zur Website fügen.

### Farbe (Strategie: Restrained auf dem Tisch, Drenched auf der Bühne)
| Token | Hell | Dunkel | Rolle |
|---|---|---|---|
| `--ground` / `--ground-2` | #F3F2EF / #E9E8E4 | #0B0C10 / #14161C | Modellbautisch |
| `--table` / `--table-2` | #E9E8E4 / #DEDDD8 | #101217 / #171A20 | Hero-Licht |
| `--studio` / `--studio-2` | #0B0C10 / #14161C | gleich | Bühne: Stil-Wähler, Pflege-Leiste, Abschluss, Fuß |
| `--text` / `--muted` | #0F172A / #475569 | #E8EBF2 / #9AA3B5 | Text |
| `--primary` | #3355FF | #3355FF | Hauptbutton (weiße Schrift 5,4 : 1) |
| `--stone-blue/orange/grey` | #3355FF / #FF8A3D / #E2E6EE | grau #3A3F4B | Steine der 3D-Szene und Icons |

Orange nur am Logo-Stein (3D-Szene, Logo), höchstens ein Akzent pro Seite.

### Schrift
- **Funnel Display** (OFL, 300–800) für Überschriften, Gewicht 500–560, Laufweite −0,04 bis −0,055 em. Riesenwörter `--fs-mega: clamp(52px, 8.4vw, 152px)`.
- **Funnel Sans** (OFL) für Text.
- Bricolage Grotesque, Instrument Sans und Fraunces nur noch innerhalb der Stil-Vorschauen (dort stehen sie für andere Stile).

### Komponenten und Muster
- **Hero** `.hero-stage`: 3D-Bühne „Baukasten“ (Entwurf T1, vom Inhaber gewählt 16.12.2026) `stage.js` (Quelle
  `werkzeuge/stage/stage-src.js`, gebaut mit `werkzeuge/stage/build.sh`, esbuild, three.js 0.187 MIT). Neun Schaumstoff-Steine
  fallen nacheinander federnd auf eine Kartonplatte (Schneidraster, Passmarken) und rasten im Logo ein. Klick auf die Bühne
  oder Knopf „Steine zu einer Website bauen“ / „Zurück zum Logo“ baut sie zur Website-Maquette um (Überschrift, Bild, Knopf
  in Orange, Fußband); die Kamera fährt dabei in die Draufsicht. Ansage für Bildschirmleser über `[data-live]`.
  Scrollen verändert die Szene nicht (Wunsch des Inhabers, 15.12.2026).
  Ausrichtung: breit (ab 1024 px) rechts neben dem gemessenen Textende der H1 (+40 px) bis kurz vor den rechten Rand,
  über Zoom und View-Offset eingepasst; schmal oben über dem Text. Die Steine stehen nie über der Überschrift, auch bei 1920 px.
  Laden nur mit echter Grafik (nicht Software-Rendering außer `?gl=1`, nicht bei reduzierter Bewegung, Datensparmodus oder
  in der App), Abbruch bei zu langsamer Bildrate, Zeichnen nur bei Sichtbarkeit und Bewegung, Hell/Dunkel live.
  Ersatz: Standbild der Szene im Logo-Zustand `szene-logo` / `szene-logo-dunkel` (freigestellt, AVIF/WebP), liegt in
  derselben Fläche und blendet in 1 s zur laufenden Szene über.
- **Leistungen** `.svc-cards`: vier Modellfotos mit Sockel (Stein-Icon, Titel, Satz).
- **Stil-Wähler** `#stile` auf `.stage-dark` mit Riesenwort-Überschrift (`.mega-2`).
- **Ablauf**: Riesenziffern 01–04, Steine legen sich.
- **Pakete** `.pk-list`: Modellfoto je Paket, großer Preis, „Meine Empfehlung“ als Rahmen in Blau; Pflege als dunkle Leiste.
- **Abschluss** `closing(title, img)`: dunkle Bühne mit Foto, Riesenwort.
- Radien 14 px (Karten), 8 px (Felder, Buttons). Schatten groß und weich nur beim Anheben (Hover).

### Bewegung
Steine: fallen ab 0,45 s im Abstand von 0,17 s (Spalte für Spalte, Orange zuletzt) mit Federkontakt (Stauchen, Einrasten);
Umbau zur Maquette je Stein 1,15 s versetzt um 0,1 s, Kamera 2,1 s (Sinus), nur per Klick oder Knopf; Karten legen sich beim Erscheinen (y 48 px, ±1,2° Drehung,
versetzt 0,09 s); Riesenwörter fahren 18 % ein. Hover: Karte hebt sich 6 px, Foto skaliert 1,04 in 1,2 s.

## 4. Schriften zum Kaufen (optional, später tauschbar)

| Marke | Vorschlag | Anbieter | Preis Web (ca., Stand 2026, bitte vor Kauf prüfen) |
|---|---|---|---|
| Nalvo | Söhne + Söhne Schmal | Klim Type Foundry | ab ca. 160–250 € je Schnitt, Pakete teurer |
| Nalvo | GT America (Condensed + Mono) | Grilli Type | Web-Lizenz ab ca. 200–400 € je Familie |
| Tessaro | Neue Montreal / PP Mori | Pangram Pangram | Web ab ca. 40–60 € je Schnitt, Familie ca. 200–300 € |
| Tessaro | ABC Diatype / ABC Favorit | Dinamo | Web ab ca. 100–200 € je Schnitt |

Tausch: Datei nach `assets/fonts/`, `@font-face` und `--serif`/`--sans` bzw. `--head`/`--body` in `style.css` ändern, Vorladen in `*_shell.py`.
