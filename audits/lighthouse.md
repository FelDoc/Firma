# Lighthouse – alle Seiten, mobil und Desktop

Stand: 15.12.2026 · Lighthouse 13.8.0 · Chromium 1243 headless (`--headless=new --no-sandbox`) · simulierte Drosselung
(mobil: Standard-Mobilprofil, Desktop: `--preset=desktop`) · lokal ausgeliefert mit `php -S` (Nalvo :8803, Tessaro :8804) · ein Lauf je Seite und Gerät.

**Wichtig zur Einordnung**

- Headless-Chromium rendert mit SwiftShader. Beide WebGL-Szenen schalten sich dort absichtlich ab (`hero-gl.js`, Inline-Prüfung vor `stage.js`).
  Die Startseiten-Werte enthalten also **weder `stage.js` (532 KB roh / 134 KB gzip) noch die Shader-Last**. Reale Geräte mit GPU laden `stage.js` zusätzlich (per `requestIdleCallback`, nach dem LCP).
- `php -S` komprimiert nicht und setzt keine Cache-Header. Die Hinweise „document-latency“ und „cache-insight“ auf allen 46 Läufen sind Artefakte der
  lokalen Auslieferung; auf ALL-INKL greifen `mod_deflate`/`mod_expires` aus der `.htaccess` (siehe Befund N7 in `audit-technik.md`).
- Rohdaten (JSON): `/tmp/claude-0/s/726066284380/scratchpad/audit-tech/lh/`

## Ergebnis

| Website | Seite | Gerät | Perf | A11y | BP | SEO | LCP s | TBT ms | CLS | FCP s | Gewicht KB |
|---|---|---|---|---|---|---|---|---|---|---|---|
| nalvo | start | mobile | 99 | 100 | 100 | 100 | 2.18 | 0 | 0.000 | 1.35 | 458 |
| nalvo | start | desktop | 100 | 100 | 100 | 100 | 0.52 | 0 | 0.000 | 0.37 | 493 |
| nalvo | leistungen | mobile | 98 | 100 | 100 | 100 | 2.08 | 3 | 0.000 | 1.71 | 506 |
| nalvo | leistungen | desktop | 100 | 100 | 100 | 100 | 0.48 | 0 | 0.000 | 0.46 | 509 |
| nalvo | ablauf | mobile | 98 | 100 | 100 | 100 | 2.16 | 0 | 0.000 | 1.56 | 491 |
| nalvo | ablauf | desktop | 100 | 100 | 100 | 100 | 0.45 | 0 | 0.000 | 0.41 | 491 |
| nalvo | sprechtest | mobile | 99 | 100 | 100 | 100 | 1.88 | 0 | 0.000 | 1.50 | 489 |
| nalvo | sprechtest | desktop | 100 | 100 | 100 | 100 | 0.48 | 0 | 0.000 | 0.40 | 553 |
| nalvo | termin | mobile | 99 | 100 | 100 | 100 | 1.95 | 0 | 0.000 | 1.65 | 445 |
| nalvo | termin | desktop | 100 | 100 | 100 | 100 | 0.38 | 0 | 0.000 | 0.36 | 430 |
| nalvo | impressum | mobile | 99 | 100 | 100 | 100 | 2.03 | 0 | 0.000 | 1.35 | 460 |
| nalvo | impressum | desktop | 100 | 100 | 100 | 100 | 0.50 | 0 | 0.000 | 0.43 | 460 |
| nalvo | datenschutz | mobile | 99 | 100 | 100 | 100 | 1.86 | 0 | 0.000 | 1.56 | 450 |
| nalvo | datenschutz | desktop | 100 | 100 | 100 | 100 | 0.40 | 0 | 0.000 | 0.36 | 450 |
| nalvo | agb | mobile | 99 | 100 | 100 | 100 | 1.71 | 0 | 0.000 | 1.56 | 443 |
| nalvo | agb | desktop | 100 | 100 | 100 | 100 | 0.44 | 0 | 0.000 | 0.42 | 431 |
| nalvo | cookies | mobile | 98 | 100 | 100 | 100 | 2.25 | 0 | 0.000 | 1.50 | 463 |
| nalvo | cookies | desktop | 100 | 100 | 100 | 100 | 0.46 | 0 | 0.000 | 0.36 | 463 |
| nalvo | barrierefreiheit | mobile | 99 | 100 | 100 | 100 | 1.78 | 0 | 0.000 | 1.41 | 441 |
| nalvo | barrierefreiheit | desktop | 100 | 100 | 100 | 100 | 0.42 | 0 | 0.000 | 0.38 | 441 |
| nalvo | app | mobile | 98 | 100 | 100 | 100 | 2.38 | 0 | 0.000 | 1.56 | 473 |
| nalvo | app | desktop | 100 | 100 | 100 | 100 | 0.50 | 0 | 0.001 | 0.41 | 473 |
| tessaro | start | mobile | 100 | 100 | 100 | 100 | 1.65 | 0 | 0.000 | 1.20 | 406 |
| tessaro | start | desktop | 100 | 100 | 100 | 100 | 0.40 | 0 | 0.000 | 0.32 | 379 |
| tessaro | leistungen | mobile | 100 | 100 | 100 | 100 | 1.49 | 0 | 0.000 | 1.41 | 380 |
| tessaro | leistungen | desktop | 100 | 100 | 100 | 100 | 0.43 | 0 | 0.000 | 0.43 | 388 |
| tessaro | pakete | mobile | 100 | 100 | 100 | 100 | 1.58 | 0 | 0.000 | 1.35 | 367 |
| tessaro | pakete | desktop | 100 | 100 | 100 | 100 | 0.42 | 0 | 0.000 | 0.42 | 344 |
| tessaro | portfolio | mobile | 100 | 100 | 100 | 100 | 1.43 | 3 | 0.000 | 1.35 | 547 |
| tessaro | portfolio | desktop | 100 | 100 | 100 | 100 | 0.36 | 0 | 0.000 | 0.36 | 540 |
| tessaro | ueber-uns | mobile | 100 | 100 | 100 | 100 | 1.43 | 0 | 0.000 | 1.35 | 328 |
| tessaro | ueber-uns | desktop | 100 | 100 | 100 | 100 | 0.34 | 0 | 0.000 | 0.32 | 325 |
| tessaro | kontakt | mobile | 100 | 100 | 100 | 100 | 1.49 | 0 | 0.000 | 1.41 | 308 |
| tessaro | kontakt | desktop | 100 | 100 | 100 | 100 | 0.36 | 0 | 0.000 | 0.36 | 319 |
| tessaro | impressum | mobile | 100 | 100 | 100 | 100 | 1.43 | 0 | 0.000 | 1.35 | 308 |
| tessaro | impressum | desktop | 100 | 100 | 100 | 100 | 0.38 | 0 | 0.000 | 0.36 | 308 |
| tessaro | datenschutz | mobile | 100 | 100 | 100 | 100 | 1.49 | 0 | 0.000 | 1.41 | 319 |
| tessaro | datenschutz | desktop | 100 | 100 | 100 | 100 | 0.36 | 0 | 0.000 | 0.36 | 319 |
| tessaro | agb | mobile | 100 | 100 | 100 | 100 | 1.43 | 0 | 0.000 | 1.35 | 315 |
| tessaro | agb | desktop | 100 | 100 | 100 | 100 | 0.38 | 0 | 0.000 | 0.36 | 315 |
| tessaro | cookies | mobile | 100 | 100 | 100 | 100 | 1.43 | 0 | 0.000 | 1.35 | 310 |
| tessaro | cookies | desktop | 100 | 100 | 100 | 100 | 0.40 | 0 | 0.000 | 0.38 | 310 |
| tessaro | barrierefreiheit | mobile | 95 | 100 | 100 | 100 | 1.43 | 0 | 0.139 | 1.35 | 308 |
| tessaro | barrierefreiheit | desktop | 100 | 100 | 100 | 100 | 0.38 | 0 | 0.000 | 0.36 | 308 |
| tessaro | app | mobile | 100 | 100 | 100 | 100 | 1.49 | 0 | 0.000 | 1.41 | 315 |
| tessaro | app | desktop | 100 | 100 | 100 | 100 | 0.38 | 0 | 0.000 | 0.36 | 315 |

Perf = Leistung, A11y = Barrierefreiheit, BP = Best Practices, SEO. LCP/FCP in Sekunden, TBT in ms, Gewicht = übertragene Bytes laut Lighthouse (unkomprimiert).

## Kurzfassung

- **Niedrigster Wert: Tessaro `/barrierefreiheit/` mobil, Leistung 95** – CLS 0,139 (in zwei Wiederholungen bestätigt: 0,94/0,95). Ursache: das
  Inhaltsverzeichnis `<details class="toc" open>` wird erst von `main.js` (defer) auf dem Handy zugeklappt; der Text darunter springt ~320 px nach oben.
  Betrifft alle Tessaro-Rechtsseiten (im eigenen Messlauf auch `/impressum/` mit CLS 0,205); Lighthouse erwischt es zeitabhängig nur auf einer Seite.
- Nalvo mobil 98–99 (LCP 1,7–2,4 s), Tessaro mobil sonst 100 (LCP 1,4–1,7 s). Desktop überall 100.
- Barrierefreiheit, Best Practices und SEO: **100 auf allen 46 Läufen**.
- TBT 0–3 ms überall; CLS sonst 0,000–0,001.
- Wiederkehrende Hinweise (alle 46 Läufe): render-blockierendes CSS (Nalvo-Unterseiten laden 3 Dateien, ~97 KB roh; geschätzt 450–600 ms mobil),
  ungenutztes CSS (Tessaro-Rechtsseiten: 84 % von style.css, 91 % von pages.css), ungenutztes JS (GSAP/ScrollTrigger: 53–80 KB je Seite; auf Tessaro-Kontakt
  und -Rechtsseiten wird ScrollTrigger gar nicht benutzt), nicht minifiziertes CSS/JS (style/home/pages.css, main.js, motion.js).
- `image-delivery-insight` auf 10 Läufen (Nalvo-Rechtsseiten, `/app/`, `/ablauf/` Desktop): `sizes` größer als die tatsächliche Darstellbreite.
