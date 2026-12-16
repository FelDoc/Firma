# Lighthouse-Messung (16.12.2026)

Lokal mit `php -S` (Ruftakt :8803, Tessaro :8804), Lighthouse 13.8, Chrome for Testing 158 headless, Standard-Drosselung (mobil: simuliert 4× CPU, langsames 4G; Desktop: Preset `desktop`). Alle 46 Läufe nacheinander, nie parallel. WebGL läuft im Test-Browser nicht, dort steht das Ersatzfoto (gewollt).

Spalte „Leistung gzip“: dieselbe Seite über einen lokalen Proxy gemessen, der Text-Dateien (HTML, CSS, JS, SVG, Manifest) gzip-komprimiert, so wie es die `.htaccess` auf dem echten Server tut. Nur für die Seiten mit Abzug gemessen (– = nicht nötig).

## Ergebnis

| Website | Seite | Gerät | Leistung | Leistung gzip | Barrierefreiheit | Best Practices | SEO | LCP | TBT | CLS |
|---|---|---|---|---|---|---|---|---|---|---|
| Ruftakt | / | mobile | 98 | 100 | 100 | 100 | 100 | 2.1 s | 0 ms | 0 |
| Ruftakt | / | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Ruftakt | /leistungen/ | mobile | 99 | 100 | 100 | 100 | 100 | 1.9 s | 0 ms | 0 |
| Ruftakt | /leistungen/ | desktop | 100 | – | 100 | 100 | 100 | 0.6 s | 0 ms | 0 |
| Ruftakt | /ablauf/ | mobile | 99 | 100 | 100 | 100 | 100 | 2.0 s | 0 ms | 0 |
| Ruftakt | /ablauf/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Ruftakt | /sprechtest/ | mobile | 99 | 100 | 100 | 100 | 100 | 2.1 s | 0 ms | 0 |
| Ruftakt | /sprechtest/ | desktop | 100 | – | 100 | 100 | 100 | 0.5 s | 0 ms | 0 |
| Ruftakt | /termin/ | mobile | 99 | 100 | 100 | 100 | 100 | 1.8 s | 0 ms | 0 |
| Ruftakt | /termin/ | desktop | 100 | – | 100 | 100 | 100 | 0.5 s | 0 ms | 0 |
| Ruftakt | /impressum/ | mobile | 99 | 100 | 100 | 100 | 100 | 1.9 s | 0 ms | 0 |
| Ruftakt | /impressum/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Ruftakt | /datenschutz/ | mobile | 100 | 100 | 100 | 100 | 100 | 1.7 s | 0 ms | 0 |
| Ruftakt | /datenschutz/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Ruftakt | /agb/ | mobile | 99 | 100 | 100 | 100 | 100 | 1.6 s | 0 ms | 0 |
| Ruftakt | /agb/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Ruftakt | /cookies/ | mobile | 98 | 100 | 100 | 100 | 100 | 2.2 s | 0 ms | 0 |
| Ruftakt | /cookies/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Ruftakt | /barrierefreiheit/ | mobile | 100 | 100 | 100 | 100 | 100 | 1.6 s | 0 ms | 0 |
| Ruftakt | /barrierefreiheit/ | desktop | 100 | – | 100 | 100 | 100 | 0.3 s | 0 ms | 0 |
| Ruftakt | /app/ | mobile | 98 | 100 | 100 | 100 | 100 | 2.2 s | 0 ms | 0 |
| Ruftakt | /app/ | desktop | 100 | – | 100 | 100 | 100 | 0.5 s | 0 ms | 0.001 |
| Tessaro | / | mobile | 100 | – | 100 | 100 | 100 | 1.6 s | 0 ms | 0 |
| Tessaro | / | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Tessaro | /leistungen/ | mobile | 100 | – | 100 | 100 | 100 | 1.4 s | 0 ms | 0 |
| Tessaro | /leistungen/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Tessaro | /pakete/ | mobile | 99 | 100 | 100 | 100 | 100 | 1.6 s | 0 ms | 0 |
| Tessaro | /pakete/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Tessaro | /portfolio/ | mobile | 100 | 100 | 100 | 100 | 100 | 1.4 s | 80 ms | 0 |
| Tessaro | /portfolio/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Tessaro | /ueber-uns/ | mobile | 100 | – | 100 | 100 | 100 | 1.4 s | 0 ms | 0 |
| Tessaro | /ueber-uns/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Tessaro | /kontakt/ | mobile | 100 | – | 100 | 100 | 100 | 1.4 s | 0 ms | 0 |
| Tessaro | /kontakt/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Tessaro | /impressum/ | mobile | 100 | – | 100 | 100 | 100 | 1.4 s | 0 ms | 0 |
| Tessaro | /impressum/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Tessaro | /datenschutz/ | mobile | 100 | – | 100 | 100 | 100 | 1.4 s | 0 ms | 0 |
| Tessaro | /datenschutz/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Tessaro | /agb/ | mobile | 100 | – | 100 | 100 | 100 | 1.4 s | 0 ms | 0 |
| Tessaro | /agb/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Tessaro | /cookies/ | mobile | 100 | – | 100 | 100 | 100 | 1.4 s | 0 ms | 0 |
| Tessaro | /cookies/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0 |
| Tessaro | /barrierefreiheit/ | mobile | 100 | – | 100 | 100 | 100 | 1.5 s | 0 ms | 0 |
| Tessaro | /barrierefreiheit/ | desktop | 100 | – | 100 | 100 | 100 | 0.3 s | 0 ms | 0 |
| Tessaro | /app/ | mobile | 100 | – | 100 | 100 | 100 | 1.5 s | 0 ms | 0 |
| Tessaro | /app/ | desktop | 100 | – | 100 | 100 | 100 | 0.4 s | 0 ms | 0.004 |

Vorher (Messung vom selben Tag, vor den Änderungen): Ruftakt mobil 98–100, Tessaro mobil 100 (TBT Startseite Ruftakt 130 ms, Portfolio Tessaro 90 ms), Desktop überall 100; Barrierefreiheit, Best Practices, SEO überall 100.

## Behoben

- **Erzwungenes Layout beim Laden** (Insight „Forced reflow“, Startseite Ruftakt 43 ms, Portfolio Tessaro 62 ms): `main.js` las beim Start sofort `window.scrollY` für die Kopfzeilen-Linie, bei Tessaro direkt nach dem Umbau der Textknoten (`.nowrap`). Erster Abgleich jetzt nach dem ersten Bild (`requestAnimationFrame` + `setTimeout`); beim Neuladen mit wiederhergestellter Scrollposition erscheint die Linie weiterhin (geprüft). Dateien: `nalvo/assets/main.js`, `tessaro/assets/main.js`. Insight jetzt auf keiner Seite mehr.
- **Zu großes Kopffoto auf Ruftakt-Unterseiten am Desktop** (Insight „Improve image delivery“): `sizes` war für das Tag-Kopffoto pauschal `90vw` (passt für Querformate, die den Rahmen per `object-fit: cover` füllen). Der Generator rechnet jetzt aus dem Seitenverhältnis die tatsächlich nötige Breite: `max(46vw, 860px × Breite/Höhe)`. Hochformat Ablauf lädt am Desktop die 800er statt der 1024er Datei (61 → 40 KB), Querformate unverändert. Datei: `werkzeuge/generator/nalvo_pages.py` (`_day_width`).

## Verbleibende Abzüge (begründet)

- **Ruftakt mobil 98–99 lokal, Tessaro Pakete mobil 99** (LCP 1,6–2,2 s, FCP bis 1,6 s; Tessaro schwankt zwischen 99 und 100): Ursache ist allein die fehlende Textkompression des PHP-Testservers. Lantern rechnet die unkomprimierten Stylesheets (`style.min.css` 36 KB + `pages.min.css` 35 KB bzw. `home.min.css` 17 KB) und das HTML voll gegen die Mobilfunk-Bandbreite (Hinweise „Render-blocking requests“, „Document request latency: No compression applied“). Mit gzip-Proxy: alle diese Seiten **100** (LCP 1,0–1,7 s). Auf dem echten Server per `.htaccess` erledigt.
- **Cache-Dauer** („Use efficient cache lifetimes“, alle Seiten): PHP-Testserver setzt keine Cache-Header; auf dem echten Server per `.htaccess` erledigt. Ohne Einfluss auf die Punktzahl.
- **Ungenutztes CSS/JS** (Hinweise ohne Gewicht): gemeinsame Stylesheets für alle Unterseiten, GSAP/ScrollTrigger als Bibliothek. Komprimiert jeweils wenige KB; Aufteilen pro Seite brächte keinen messbaren Gewinn.
- **Bildauslieferung** (Hinweise ohne Gewicht): Ruftakt Rechtsseiten (Desktop) und App-Seite: Lighthouse vergleicht mit der Box, nicht mit der per `object-fit: cover` tatsächlich gezeichneten Fläche (z. B. 454×681-Box, Foto 800×776 wird auf rund 700 px Breite gezeichnet); kleinere Dateien würden unscharf. Ablauf Desktop: zwischen 480er und 800er Variante gibt es keine Zwischengröße. `icon-192.png` auf den App-Seiten (als 28/64-px-Symbol): dieselbe Datei lädt der Browser ohnehin als Manifest-Symbol, ein eigenes kleines Bild spart nur rund 5 KB. Tessaro `textur-schaum-512.webp` (Leistungen, Über uns): stärkere Kompression würde die Struktur der Schaumstoff-Textur sichtbar verändern.
- **TBT Portfolio Tessaro mobil 70–80 ms** (Wert 0,99, Kategorie trotzdem 100): Aufbau der ScrollTrigger-Animationen in `motion.js` unter 4× CPU-Drosselung. Weit unter der Grenze von 200 ms.
- **CLS App-Seite Desktop 0,001–0,004**: minimal, Bewertung 1,0.
