# Technik-Audit: Barrierefreiheit, Performance, Frontend-Code

**Websites**: Nalvo (`nalvo/`, lokal :8803) und Tessaro (`tessaro/`, lokal :8804), je alle Seiten (11 + 12)
**Datum**: 15.12.2026
**Blickwinkel**: Barrierefreiheit, Performance, Frontend
**Grundlage**: `DESIGN.md` Abschnitt 1 (WCAG 2.2 AA, Kontrast ≥ 4,5 : 1 auch auf Fotos, Fokus sichtbar, Tap-Ziele ≥ 44 px, reduzierte Bewegung ohne Lenis, ohne Scroll-Animation und ohne WebGL, WebGL pausiert außerhalb des Sichtfelds)
**Lighthouse-Tabelle**: `audits/lighthouse.md`
**Prüfskripte und Rohdaten**: `/tmp/claude-0/s/726066284380/scratchpad/audit-tech/` (a11y.js, probe.js, keys.js, photocontrast.js, rm.js, deadcss.js, dupcss.py, raf.js, sw.js, cls.js, lh/)

Am Projekt wurde nichts geändert. Neu sind nur diese Datei und `audits/lighthouse.md`.

## Gesamturteil: mit Änderungen freigeben

Die technische Grundlage ist sauber:

- axe-core findet auf 184 Läufen null Verstöße.
- Keine Seite wirft JS- oder Konsolenfehler, es gibt keine 404 und keine doppelten IDs.
- Lighthouse vergibt in A11y, Best Practices und SEO überall 100.
- Die WebGL-Szenen pausieren außerhalb des Sichtfelds.

Zwei Befunde der Stufe Hoch hat kein automatischer Test gefunden:

1. Auf der Tessaro-Startseite ist der Hero im Dunkelmodus ohne laufende 3D-Szene praktisch unlesbar. Das betrifft auch alle Nutzer mit reduzierter Bewegung.
2. Auf derselben Seite gibt es einen unsichtbaren Tab-Stopp ohne Funktion.

| Bereich | Urteil |
|---|---|
| Screenreader-Namen, Landmarken, Live-Regionen | Bestanden |
| Tastatur (Skip-Link, Menü, Stil-Wähler, Postfach, Termin, Formular) | Bedenken (H2) |
| Fokus sichtbar hell/dunkel | Bedenken (H2, M8) |
| Kontrast inkl. Text über Fotos | **Nicht bestanden** (H1, M9) |
| Reduzierte Bewegung | Bestanden im Verhalten, Bedenken bei Ladegewicht (M4) und Hero-Kontrast (H1) |
| Zoom 200 % / Reflow 320 px | Bestanden |
| Performance (Lighthouse) | Bestanden (95–100), Bedenken CLS Tessaro-Rechtsseiten (M1) |
| WebGL-Last | Bedenken (M6, M7) |
| Service Worker / Manifest | Bedenken (M2, M3) |
| CSS/JS-Hygiene | Niedrig (N1–N6) |

---

## Hoch

### H1 · Tessaro-Startseite im Dunkelmodus: weiße Hero-Schrift auf hellem Foto (Kontrast ≈ 1 : 1)

- **Wo**: `tessaro/index.html` `.hero-stage .stage-fallback picture.hs-img` (Generator `werkzeuge/generator/tessaro_home.py`), CSS
  `tessaro/assets/home.css` Z. 10–19. WCAG 1.4.3 / 1.4.11, DESIGN.md §1 „Kontrast ≥ 4,5 : 1 auch Text auf Fotos“.
- **Was**: Ohne laufende Szene steht das helle Foto `tisch-hero-*.avif` (weißer Tisch, weiße Modelle) hinter Text, der im Dunkelmodus hell gesetzt ist.
  Gemessen wurde mit ausgeblendetem Text: der Pixel-Hintergrund unter dem Text gegen die Textfarbe, schlechteste 10 %.

  | Element | 1440 px | 390 px |
  |---|---|---|
  | Headline „Websites, Stein für Stein gebaut“ | 1,00–1,01 : 1 | 1,01 : 1 |
  | Einleitungstext (21 px) | 1,01 : 1 | 1,09 : 1 |
  | Link „Design-Stile ansehen“ | 1,8 : 1 | – |
  | Fakten „ab 890 € netto / kostenlos / werktags in 24 Stunden“ | 1,06–1,9 : 1 | – |

  Screenshot: `/tmp/claude-0/s/726066284380/scratchpad/audit-tech/t-dark-nogl.png`. Mit laufender Szene ist alles in Ordnung: `t-dark-gl.png`.
- **Wen es trifft**:
  - Alle Besucher mit `prefers-reduced-motion`.
  - Geräte ohne WebGL oder mit Software-Renderer.
  - Den Datensparmodus.
  - Die App (`window.Capacitor`).
  - Den Abbruch bei langsamen Geräten.
  - Jeden Dunkelmodus-Besuch, bis `stage.js` per `requestIdleCallback` (bis 1,5 s) plus 134 KB gzip geladen ist.
- **Warum die Tests es nicht sehen**: axe wertet Text auf Bildern als „incomplete“. `werkzeuge/tests/a11y.js` meldet deshalb „keine Verstöße“, und das auch bei `reducedMotion: 'reduce'`.
- **Lösung**: Die Dunkelvariante des Ersatzes muss dunkel sein. Ein Weg genügt:
  1. Ein zweites, dunkles Ersatzfoto (dunkler Studiotisch, gleiche Komposition) über `pic()` erzeugen. Beide `<picture>` in `.stage-fallback` setzen und per CSS umschalten:
     `:root[data-mode="dark"] .hs-img { display:none }`, `:root:not([data-mode="dark"]) .hs-img-dark { display:none }`, dazu die
     `prefers-color-scheme`-Variante wie in Z. 12.
  2. Mindestens eine Abdunkelung im Dunkelmodus:
     `:root[data-mode="dark"] .stage-fallback::after { content:""; position:absolute; inset:0; background: linear-gradient(90deg, rgba(11,15,26,.94) 0 48%, rgba(11,15,26,.7) 68%, rgba(11,15,26,.35)); }`.
     Dazu dieselbe Regel unter `@media (prefers-color-scheme: dark) { :root:not([data-mode="light"]) … }`. Auf dem Handy muss die Abdunkelung vertikal unter dem Textblock liegen.
     Danach `photocontrast.js` erneut laufen lassen. Diese Prüfung gehört als Test nach `werkzeuge/tests/`.

### H2 · Tessaro-Startseite: unsichtbarer und wirkungsloser Tab-Stopp „Zwischen Logo und Website wechseln“

- **Wo**: `tessaro/index.html` `button.hs-toggle`, CSS `tessaro/assets/home.css` Z. 20–21 (`opacity: 0`, sichtbar erst mit `.hs-scene.is-live`). Den Klick wertet `werkzeuge/stage/stage-src.js` aus (`root.addEventListener('click', toggle)`).
- **Was**: Der Knopf ist immer im Tab-Ablauf, direkt nach dem Header-Button. Ohne laufende Szene hat er Deckkraft 0. Der Fokusring liegt zwar außen, der Knopf selbst ist aber unsichtbar. Ein Druck auf den Knopf tut nichts, weil `stage.js` nicht geladen ist.
  Gemessen mit reduzierter Bewegung: `opacity 0`, `focusable: true`. Verstößt gegen WCAG 2.4.7 „Fokus sichtbar“ und 4.1.2 (das Bedienelement verspricht eine Funktion, die es nicht gibt).
- **Lösung**:
  - Im Generator `hidden` an den Button setzen.
  - In `stage-src.js` nach `root.classList.add('is-live')` den Knopf sichtbar schalten: `root.querySelector('.hs-toggle').hidden = false`.
  - Beim Langsam-Abbruch (`slow > 10`) den Knopf wieder auf `hidden` setzen.
  - Zusätzlich den Zustand ansagen: `aria-pressed` im `toggle()` umschalten, damit Screenreader „gedrückt“/„nicht gedrückt“ hören.

---

## Mittel

### M1 · CLS auf den Tessaro-Rechtsseiten (Lighthouse 95, CLS 0,139–0,205)

- **Wo**: `tessaro/{impressum,datenschutz,agb,cookies,barrierefreiheit}/index.html` `<details class="toc" open data-toc>` (Generator
  `werkzeuge/generator/tessaro_legal.py`). Das Zuklappen steht in `tessaro/assets/main.js` Z. 107–108 (`if (max-width:1023px) toc.open = false`).
- **Was**: Das Inhaltsverzeichnis wird geöffnet ausgeliefert. Auf dem Handy klappt `main.js` (defer) es zu, und `div.legal` springt dabei ~320 px nach oben.
  Lighthouse misst auf `/barrierefreiheit/` mobil reproduzierbar CLS 0,139, der eigene PerformanceObserver auf `/impressum/` 0,205. Das Auftreten hängt vom Timing ab.
- **Lösung**:
  - `open` im Generator weglassen. Auf dem Handy ist das Verzeichnis dann von Anfang an zu.
  - Für den Desktop direkt nach dem `</details>` ein Inline-Skript setzen: `<script>if(matchMedia('(min-width:1024px)').matches)document.currentScript.previousElementSibling.open=true</script>`. Es läuft vor dem ersten Paint.
  - Z. 107–108 in `main.js` entfernen.

### M2 · Service Worker: Offline-Ersatz zerschießt Unterseiten

- **Wo**: `nalvo/sw.js` und `tessaro/sw.js`, Navigationszweig `.catch(() => caches.match(req,{ignoreSearch:true}).then(hit => hit || caches.match('./')))`.
- **Was**: Offline liefert der Worker für nicht gespeicherte Seiten das HTML der Startseite unter der Unterseiten-URL aus. Betroffen sind Impressum, Datenschutz, AGB, Cookies, Barrierefreiheit, bei Tessaro auch Kontakt nach dem ersten Besuch nicht. Die relativen Pfade `assets/style.css` werden dann zu `/datenschutz/assets/style.css` aufgelöst.
  Ergebnis: ungestylte Startseite unter dem Titel der falschen Seite und 20 bis 36 `net::ERR_FAILED` in der Konsole (gemessen, `sw.js`-Skript).
  Impressum und Datenschutz sind offline nicht erreichbar.
- **Lösung**:
  - Im `catch` für Navigationen ohne Treffer `Response.redirect(new URL('./', self.location).href, 302)` zurückgeben. Dann stimmt die Basis-URL.
  - Die fünf Rechtsseiten und `kontakt/` (Tessaro) in `PRECACHE` aufnehmen. Sie sind klein.
  - Danach `VERSION` erhöhen.

### M3 · `stage.js` (532 KB roh / 134 KB gzip) im Precache: jeder Besucher lädt three.js

- **Wo**: `tessaro/sw.js` PRECACHE `"assets/stage.js"`, außerdem `bricolage-grotesque…woff2` (78 KB) und `instrument-sans…woff2` (30 KB).
- **Was**: Die Seite selbst lädt `stage.js` nur auf geeigneten Geräten, und zwar ohne reduzierte Bewegung, mit Hardware-WebGL und ohne Datensparmodus. Der Service Worker
  zieht die Datei bei der Installation trotzdem für alle, auch für Handys, Nutzer mit reduzierter Bewegung und Leute im Datensparmodus. Die beiden Schriften braucht nur der Stil-Wähler als Muster.
- **Lösung**: `stage.js` und die beiden Muster-Schriften aus `PRECACHE` streichen. Der Laufzeit-Cache („stale-while-revalidate“) speichert sie beim ersten echten Abruf ohnehin.

### M4 · Animationsbibliotheken auf Seiten ohne Animation und bei reduzierter Bewegung

- **Wo**: Script-Tags im Generator, `werkzeuge/generator/tessaro_shell.py` und `nalvo_shell.py`. Ziel sind `vendor/lenis.min.js` (22 KB), `gsap.min.js` (72 KB) und `ScrollTrigger.min.js` (44 KB).
- **Was**:
  - Tessaro `/kontakt/`, `/impressum/`, `/datenschutz/`, `/agb/`, `/cookies/`, `/barrierefreiheit/` und `/app/` haben **0 ScrollTrigger** (gemessen `ScrollTrigger.getAll().length`). Sie laden trotzdem 116 KB GSAP und ScrollTrigger. Lighthouse meldet dort 80 KB ungenutztes JS.
  - Die Nalvo-Rechts- und App-Seiten nutzen genau einen Trigger.
  - Bei `prefers-reduced-motion` laden alle Seiten alle drei Bibliotheken (und Nalvo zusätzlich `hero-gl.js`), obwohl `motion.js` sofort zurückkehrt.
- **Lösung**:
  - Im Generator die drei Vendor-Tags nur auf Seiten setzen, die Animationsziele haben (Start, Leistungen, Pakete, Portfolio, Über mich; Nalvo Start, Leistungen, Ablauf).
  - Besser noch: `motion.js` lädt die Bibliotheken selbst nach der `reduce`-Prüfung, mit einem kleinen `load(src)`, das ein Script-Element mit `async=false` anhängt. Dann bekommt reduzierte Bewegung 0 KB.

### M5 · Nalvo-Unterseiten laden `home.css` render-blockierend, CSS/JS nicht minifiziert

**Erledigt (15.12.2026)**: `home.css` nur auf der Startseite; CSS und JS werden mit esbuild minifiziert (`werkzeuge/minifizieren.py`), gzip zusammen 78 KB → 61 KB.

- **Wo**: alle Nalvo-Unterseiten `<link rel="stylesheet" href="../assets/home.css">` (Generator `nalvo_shell.py`).
- **Was**: Laut Lighthouse ist `home.css` (17,6 KB) auf den Unterseiten zu 94–100 % ungenutzt. Pro Nalvo-Unterseite blockieren drei CSS-Dateien (~97 KB roh) das Rendern, geschätzt 450 ms mobil.
  Alle CSS-Dateien sowie `main.js` und `motion.js` werden unminifiziert ausgeliefert. Lighthouse meldet das auf allen 46 Läufen.
- **Lösung**:
  - `home.css` nur auf der Startseite einbinden. Die wenigen genutzten Regeln (Postfach-Vorschau auf `/leistungen/`) nach `pages.css` verschieben.
  - Im Build (`werkzeuge/generator/erzeugen.py` oder `pages-bauen.py`) `esbuild --minify` auf `*.css` und `main.js`/`motion.js` anwenden. esbuild liegt bereits für `stage.js` vor.

### M6 · WebGL-Abbruch auf langsamen Geräten ist nicht endgültig

- **Wo**: `nalvo/assets/hero-gl.js` `frame()`/`sync()`, `werkzeuge/stage/stage-src.js` Z. 137 und 151 (→ `tessaro/assets/stage.js`).
- **Was**: Bei `slow > 10` wird `running = false` gesetzt und die Fläche ausgeblendet (`is-on` bzw. `is-live` entfernt). Beim nächsten Sichtbarkeitswechsel startet `sync()` die
  Schleife aber wieder. Jeder Neustart erhöht `frames`. Nach ~29 Ein- und Ausblendungen des Heros ist `frames >= 40`, die Langsam-Prüfung entfällt, und
  die Szene läuft dauerhaft mit voller Bildrate, **unsichtbar**, auf genau den Geräten, die zu schwach waren. Dazu bleiben `IntersectionObserver`, `resize` und
  `visibilitychange` aktiv.
- **Lösung**: `var dead = false;` einführen. Beim Abbruch `dead = true; cancelAnimationFrame(raf); io.disconnect();` ausführen, in `sync()` `if (dead) return;`. In `stage-src.js`
  zusätzlich `renderer.dispose()` aufrufen und den Toggle-Knopf ausblenden (siehe H2).

### M7 · Tessaro-Bühne rendert ohne Pause, auch wenn nichts sich bewegt

- **Wo**: `werkzeuge/stage/stage-src.js` `frame()`.
- **Was**: Solange der Hero sichtbar ist, wird jedes Bild neu gezeichnet: 9 Steine plus Schattenpass, Pixelverhältnis bis 1,75. Gemessen: 380 Draw-Calls in 2 s im Ruhezustand (SwiftShader).
  Außerhalb des Sichtfelds sind es korrekt 0 (gemessen), im Hintergrund-Tab ebenfalls 0 (Code: `visibilitychange`).
- **Lösung**:
  - Nur rendern, wenn etwas sich ändert: `a < 1.35`, `|w - wTarget| > 1e-3`, `|px - cx| + |py - cy| > 1e-3`, Farbwechsel, Resize. Sonst `running = false` setzen und erst bei `pointermove`, `scroll`, `click`, `resize` oder einer Modusänderung wieder anstoßen.
  - Pixelverhältnis auf 1,5 begrenzen, wie bei Nalvo.
- **Gewicht `stage.js`**: 544 288 Byte roh, 136 794 Byte gzip (three.js-Kern; `WebGLRenderer` zieht fast alles mit). Akzeptabel, solange die Datei wie jetzt nach dem LCP und nur auf geeigneten Geräten geladen wird. M3 trotzdem beheben.

### M8 · Nalvo: Fokus in Formularfeldern zu schwach

- **Wo**: `nalvo/assets/style.css` Z. 180 `input:focus-visible, select:focus-visible, textarea:focus-visible { outline: none; border-color: var(--link); box-shadow: 0 0 0 4px var(--signal-soft); }`.
  Betrifft `/termin/` (b-name, b-email, b-phone, b-topic, b-message, Checkboxen) und das Textfeld in `/sprechtest/` (pages.css Z. 236).
- **Was**: Als Fokus bleibt nur ein 1-px-Rand in Teal und ein Schein mit 14 % Deckkraft, der gegen Weiß etwa 1,1 : 1 erreicht. Im hellen Modus ist der Unterschied zum
  Normalzustand (1 px, rgba(15,42,68,.26)) kaum zu sehen. Tessaro nutzt hier einen Outline-Ring und ist in Ordnung.
- **Lösung**: `outline: 2px solid var(--focus); outline-offset: 2px;` statt `outline: none`. Alternativ `box-shadow: 0 0 0 2px var(--surface), 0 0 0 4px var(--focus)`.

### M9 · Tessaro-Startseite mobil (hell): Headline über den Steinen

- **Wo**: `tessaro/index.html` `.hero-stage h1` bei ≤ 720 px. Der Ersatz nutzt das Hochformatfoto `tisch-hero-hoch-*`.
- **Was**: „Stein für Stein“ (52 px, Navy) liegt über blauen und grauen Steinen. Schlechteste 10 %: 1,30 : 1 und 1,75 : 1 (Großtext braucht 3 : 1).
  Screenshot: `/tmp/claude-0/s/726066284380/scratchpad/audit-tech/t-light-390.png`.
  Auf dem Desktop ist nur die kleine Faktenzeile „Websites“ (13 px) über dem Lineal knapp (3,38 : 1).
- **Lösung**: `object-position` des Hochformats so wählen, dass die Steine über dem Textblock liegen. Alternativ unter dem Text einen hellen Verlauf legen:
  `.stage-fallback::after { background: linear-gradient(to top, var(--surface) 0 38%, transparent 62%) }`, nur mobil. Die Faktenzeile auf dem Desktop bekommt einen
  dezenten Hintergrund oder sitzt über dem ruhigen Bereich.

---

## Niedrig

### N1 · `sizes` passt nicht zur Darstellbreite (Bilder zu groß oder zu klein)

| Seite | Bild | geliefert | dargestellt (1440, dpr 1) | `sizes` heute | Vorschlag |
|---|---|---|---|---|---|
| Nalvo `/` | raum-altbau-wohnzimmer | 1024 w | 503 px | `(min-width:1024px) 50vw` | `(min-width:1024px) 35vw` |
| Nalvo `/` | schluesselbrett (FAQ) | **480 w (zu klein)** | 608 px | `(min-width:1024px) 30vw` | `(min-width:1024px) 42vw` |
| Nalvo `/leistungen/` | buero-schreibtisch-abend | 1024 w | 608 px | `50vw` | `42vw` |
| Nalvo Rechtsseiten (5×) | raum-…/detail-… | 800–1024 w | 490 px | `46vw` | `34vw` |
| Tessaro `/kontakt/` | buehne-hero | 1600 w | 979 px | `100vw` | `(min-width:1024px) 68vw, 100vw` |
| Tessaro Rechts- und App-Seiten | textur-karton-512 | 512 w | 1440 px (dpr 3: 1170) | `100vw` | dekorativ: als gekachelte `background-image` statt hochskaliertem `<img>` |

Das AVIF-Gewicht ist überall gering (93–263 KB Bilder je Seite). Mehr als „sauberer machen“ ist hier nicht nötig. Ort: Aufrufe von `pic()` in den Generator-Dateien.

### N2 · Tote CSS-Regeln (Selektoren ohne Treffer auf irgendeiner Seite, hell und dunkel, 1440 und 390, nach JS)

Methode: CSSOM aller Seiten ausgelesen. Klassen, die `main.js` oder `motion.js` erst setzen, und Zustandsselektoren (`:focus-visible`, `[aria-*]`, `.is-*`, `.img-missing`) sind herausgefiltert.
Ohne Treffer bleiben:

- **Nalvo `style.css`**: `.tabular`, `h4`, `.mono`, `.btn-quiet`, `.btn-quiet:hover`, `.btn-sm`, `input:not([type])`, `.sec-head > :only-child`,
  `.sec-head h2:last-child`, `.proposal-actions` (+ `.proposal-actions .btn`), `.mini-btn`, `.mini-btn.ghost`, `.mini-row + .mini-row`, `.mini-icon.navy`,
  `.mini-actions`, `.msg-row.full`, `.section.alt` (+ die `:not(.alt):not(.band)`-Folgeregel), `.protocol span.btn`, `.app span.btn`, `.call-transcript .mv-typing`.
  Das sind Reste der alten Mini-App-Ansichten.
- **Nalvo `pages.css`**: `.ds-title`, `.pult-band .tag.teal`, `.pult-band .msg-row.ai .bubble`.
- **Tessaro `style.css`**: `.mosaic-line`, `.mosaic-line i`, `.mosaic-line i.b`, `.mosaic-line i.o`, `.sv-hero h3`, `.btn.small`, `.label`, `.tabular`, `time`, `h4`.
- **Tessaro `pages.css`**: `.portrait > img`, `.legal address + p`, `.legal ul + ul`.

Lösung: entfernen. Vorher `grep` im Generator, ob ein geplanter Inhalt die Klasse noch braucht. Zusammen mit M5 spart das rund 3–5 KB.

### N3 · Doppelte Regeln

- **Über Dateien hinweg (Tessaro)**: `.stage-dark { --focus; --ground-2; --line; --line-strong; --link; --link-hover … }` und `.stage-dark .mega-2 {…}` stehen
  gleichlautend in `home.css` und `pages.css`. Lösung: einmal nach `style.css`.
- **Innerhalb einer Datei (Selektor zweimal, gleiche Eigenschaften überschrieben)**:
  - Nalvo `style.css`: `h3` (×2), `.hero-facts li` (×2), `@media (max-width:639px) .pr-head` (×2).
  - Nalvo `home.css`: `.st-take`, `.cn-media picture`.
  - Nalvo `pages.css`: `.ds-index a`, `.sh-calm .sh-photo` (1024+), `.crm-text > p:first-child`.
  - Tessaro `style.css`: `h1`, `h3`, `@media (max-width:960px) .header-actions .header-cta`, `.sv-art i`, `.sv-items div`, `.contact-list a`, `.pwa-grid i`, `.pwa-dock i`.
  - Tessaro `home.css`: `.hs-copy .hero-facts` (1024+).
  - Tessaro `pages.css`: `:root[data-mode="dark"] .phead--stage .phead-media::after` (1024+).

  Die späteren Regeln überschreiben die früheren. Lösung: zusammenführen. Vollständige Liste: `dupcss.py` im Skriptordner.

### N4 · Nalvo-Startseite: Gesprächs-Timer läuft unbegrenzt

`nalvo/assets/main.js` `runTimer()` (~Z. 103–112): `setInterval` jede Sekunde ohne Ende. Der Kommentar sagt „höchstens 3 Minuten“, das ist nicht umgesetzt.
Das Element ist `aria-hidden`, für Screenreader also unkritisch. Lösung: `var id = setInterval(…)`, bei `s >= 180` `clearInterval(id)` aufrufen.

### N5 · `theme-color` uneinheitlich

Nalvo: Meta `#F3F4F1` / `#0A1A2B`, Manifest `#F4F5F1`, `main.js` setzt nach dem Umschalten `#F4F5F1` / `#0B1A29`. Tessaro analog prüfen.
Lösung: je Marke ein Wertepaar, im Generator als Konstante.

### N6 · Große PNGs für Vorschau und Installation

`nalvo/assets/og-image.png` 923 KB, `tessaro/assets/og-image.png` 740 KB. Die Manifest-Screenshots sind 0,8–1,5 MB groß.
Lösung: OG-Bild als JPEG (Qualität 82) mit ≤ 150 KB, Screenshots als WebP. Das Manifest erlaubt `image/webp`.

### N7 · `.htaccess`: AVIF fehlt

`nalvo/.htaccess` und `tessaro/.htaccess`: kein `AddType image/avif .avif` und keine Expires-Regel für `image/avif` und `image/jpeg`. Ältere Apache-`mime.types` liefern AVIF als
`application/octet-stream` aus. Ausgerechnet die Hauptbildformate werden ohne Langzeit-Cache ausgeliefert.
Lösung: `AddType image/avif .avif` und `ExpiresByType image/avif "access plus 1 month"` ergänzen.
Hinweis: Die Lighthouse-Hinweise zu Kompression und Cache stammen von `php -S` und gelten so nicht für den Live-Server.

### N8 · Kleine Ziele

Die Checkboxen `#b-business`, `#b-consent` (Nalvo `/termin/`) und `#c-business`, `#c-consent` (Tessaro `/kontakt/`) sind 22 × 22 px. Durch das klickbare Label und den Abstand
ist WCAG 2.5.8 erfüllt, die Vorgabe aus DESIGN.md (44 px) aber nicht. Die „AGB“-Links in der Paketliste (Tessaro `/pakete/`) sind 28–33 × 19–21 px und stehen nicht im Fließtext.
Lösung: Label als Block mit `min-height: 44px` und die Checkbox auf 24 px setzen; `min-height: 44px` und `display: inline-flex` für die AGB-Links.

### N9 · Postfach und Anrufprotokoll: Auswahl ohne Bezug zur Detailansicht

`nalvo/assets/main.js` `initInbox()`: Die Einträge (`button.mail-item`, `aria-current`) haben kein `aria-controls`. Auf dem Handy scrollt die Seite zur Detailansicht,
der Fokus bleibt aber in der Liste. Tastaturnutzer müssen durch die restliche Liste tabben.
Lösung: `aria-controls` auf die Detailansicht setzen. Bei `innerWidth <= 860` den Fokus auf die Überschrift der Detailansicht legen (`tabindex="-1"`). Der Knopf „Zur Liste“ existiert schon.

### N10 · Tessaro `/app/`: Hinweistext über der Karton-Textur knapp

„Erscheint kein Button, nutzen Sie das Browsermenü …“ (15,5 px): schlechteste 10 % bei 3,73 : 1 (1440, hell). Lösung: Fläche hinter dem Hinweis abdunkeln bzw.
aufhellen oder den Text auf eine Karte setzen.

---

## Geprüft und in Ordnung

- **axe-core 4** (WCAG 2.0/2.1/2.2 A/AA + Best Practices) auf allen 23 Seiten, jeweils 1440/390 × hell/dunkel, einmal mit `reducedMotion: 'reduce'` und einmal mit
  `no-preference`: **0 Verstöße**. Siehe H1 zur Grenze dieser Prüfung.
- **JS- und Konsolenfehler**: Alle 23 Seiten wurden bei 1440 (dpr 1) und 390 (dpr 3, Touch) einmal komplett durchgescrollt, die Startseiten zusätzlich mit `?gl=1` und SwiftShader:
  keine `pageerror`, keine Konsolenfehler oder -warnungen (außer der Playwright-Meldung zum blockierten SW und „GPU stall due to ReadPixels“), keine
  HTTP-Fehler.
- **HTML**: keine doppelten IDs (statisch und nach JS). Jede Seite hat genau eine `h1` und keine Sprünge in der Überschriftenfolge. Alle `img` haben `width`/`height` und `alt`. Jede ID-Referenz
  (`aria-labelledby`, `aria-describedby`, `aria-controls`, `for`) zeigt auf ein vorhandenes Element. Alle Formularfelder haben Labels.
- **Tastatur**:
  - Der erste Tab trifft überall den sichtbaren Skip-Link, Enter setzt den Fokus auf `main#inhalt`.
  - Mobiles Menü: `role="dialog"`, `aria-modal`, Fokus springt auf „Schließen“. Die Fokusfalle hält über 25 Tabs, Escape schließt und gibt den Fokus an „Menü öffnen“ zurück.
  - Stil-Wähler: Pfeiltasten in beide Richtungen mit Umlauf, `aria-pressed`, die Live-Region sagt „Stil 3 von 6 …“ an.
  - Terminbuchung: Tag und Uhrzeit per Enter wählbar, `aria-pressed`, Zusammenfassung als Live-Region. Absenden ohne Uhrzeit setzt den Fokus auf die erste freie Uhrzeit mit Meldung.
  - Kontaktformular: Absenden leer setzt den Fokus aufs erste Feld, `aria-invalid` und `aria-describedby` zeigen auf Fehlertexte.
  - Fokusringe auf dunklen Flächen (Hero Nacht, Footer, Stage-dark) sind hell und erreichen ≥ 3 : 1. Ausnahmen: H2 und M8.
- **Screenreader**:
  - Die Erzählung auf der Nalvo-Startseite ist `role="img"` mit vollständiger Beschreibung („Beispiel mit Musterdaten: …“).
  - Die Canvas-Flächen sind `aria-hidden`, das Tessaro-Ersatzfoto hat einen sinnvollen Alt-Text.
  - Live-Regionen: `b-summary`, `b-msg`, `c-msg`, `speech-msg`, `stats-status`, `install-status` und `.style-info`. Die Freigabe im Postfach wird über eine eigene `role="status"` angesagt.
  - Header-Buttons haben passende Namen („Beratungstermin buchen“ bzw. mobil „Termin“).
- **Reduzierte Bewegung** (`reducedMotion: 'reduce'`, Startseiten mit `?gl=1`): kein Lenis, keine WebGL-Szene, `stage.js` wird nicht geladen, kein
  ausgeblendeter Inhalt. Ausnahmen sind gewollt halbtransparente Musterdaten in den Vorschauen und deaktivierte Termin-Slots.
- **Zoom 200 %** (640 × 400 CSS-px, dpr 2) und **320 px**: auf keiner Seite seitliches Scrollen. Der Sticky-Header ist 73 px hoch (≤ 18 % der Höhe), es gibt keine abgeschnittenen Überschriften.
- **WebGL-Last**: Beide Szenen zeichnen außerhalb des Sichtfelds nicht (gemessen: 0 Draw-Calls in 2 s nach dem Scrollen). Sie pausieren über `visibilitychange`, begrenzen das Pixelverhältnis (1,5 / 1,75) und schalten sich bei Software-Rendering und im Datensparmodus ab.
  Heap nach 10 s Laufzeit: ~10 MB.
- **motion.js / Listener**: Alle Listener, Observer und GSAP-Ticker werden einmal beim Seitenaufbau angelegt. Weil es eine statische Website ohne Client-Routing ist,
  sammelt sich nichts an. Es gibt kein Leck. Die Scroll-Listener sind `passive`.
- **Service Worker**: Alle 22 bzw. 24 Precache-Einträge liefern 200, die Installation klappt, `skipWaiting` und `clients.claim` sind gesetzt, alte Caches werden gelöscht, `/api/` und `*.php`
  laufen immer live. Der Laufzeit-Cache wächst nur bis zur Zahl der vorhandenen Dateien. Probleme: M2, M3.
- **Manifest**: `id`, `start_url`, `scope`, Icons 192/512/maskable und Screenshots haben die angegebenen Pixelmaße. Die Shortcuts zeigen auf vorhandene Seiten.
