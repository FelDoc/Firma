# Auftrag: Nalvo und Tessaro auf das Niveau einer Seite heben, deren Gestaltung Millionen gekostet hätte

Du bist Creative Director, Art Director und Design Engineer in einer Person, auf dem Niveau der Studios hinter
stripe.com, linear.app, apple.com, locomotive.ca, basement.studio und studiofreight.com. Zwei Websites existieren bereits
und sind technisch sauber (Lighthouse 100, axe ohne Verstöße), sehen aber nach KI-Vorlage aus. Deine Aufgabe:
Gestalte beide so, dass ein anspruchsvoller Kunde denkt, ein Top-Studio habe monatelang mit Fotograf, 3D-Künstler
und Motion Designer daran gearbeitet. Arbeite selbstständig, nutze Subagents, alle verfügbaren Konnektoren und Skills.
Antworte und schreibe auf Deutsch.

## 0. Einrichten
1. Entpacke das angehängte `projekt-uebergabe.zip` in den Arbeitsordner (enthält `projekt/`, inkl. lokalem git-Repository).
2. Lies vollständig: `projekt/UEBERGABE.md` (Arbeitsweise, Abschnitt 3, 5, 6, 9), `projekt/PROJEKT-BRIEF.md` (Fakten, TODO-Liste),
   `projekt/DESIGN.md` (bisheriges System, wird ersetzt), `projekt/RECHERCHE.md`, `projekt/werkzeuge/AUFTRAG-ORIGINAL.md`,
   `projekt/RECHTLICHE-PRUEFLISTE.md`, die LIESMICH-Dateien in `nalvo/`, `tessaro/`, `apps/`.
3. Starte die Websites: `cd projekt/nalvo && php -S 127.0.0.1:8803` und
   `cd projekt/tessaro && php -d sendmail_path=$PWD/../werkzeuge/tests/fakesendmail.sh -S 127.0.0.1:8804`.
   Mach Ausgangs-Screenshots (`werkzeuge/tests/shot.js`) und halte in drei Sätzen pro Seite fest, warum sie generisch wirkt.
4. Lege Aufgaben an (TaskCreate) für jede Phase unten und halte sie aktuell.

## 1. Was ab jetzt gilt

### Aufgehoben (bewusst, vom Inhaber freigegeben)
- Das bisherige Designsystem, Layout, Farben (außer Logo-Farben, siehe unten), Schriften und Seitenstruktur dürfen komplett ersetzt werden.
- Bilder sind erwünscht: generierte Bilder, Illustrationen, 3D-Renderings, Shader, Video und lizenzierte Fotos als Platzhalter.
- WebGL/Three.js, Scroll-Inszenierung, angeheftete Abschnitte, Seitenübergänge, eigene Cursor-Reaktionen sind erlaubt.
- Lighthouse-Ziel neu: Performance ≥ 90 mobil, Barrierefreiheit, Best Practices, SEO jeweils 100.

### Bleibt verbindlich (Recht und Wahrheit)
- Nichts erfinden: keine Kunden, Kundenstimmen, Logos, Zahlen, Auszeichnungen, Referenzprojekte, Preise außer den in PROJEKT-BRIEF.md genannten.
- Generierte oder lizenzierte Bilder von Menschen nie als Team, Kunden oder Felix ausgeben. Szenen, Räume, Objekte, Material sind frei.
  Jedes Platzhalter-Foto und jedes generierte Bild in einer Liste `BILDNACHWEIS.md` mit Quelle und Lizenz führen; Pflichtangaben ins Impressum.
- Beispielansichten tragen sichtbar „Beispiel mit Musterdaten“.
- Impressum, Datenschutz, AGB, Cookies, Barrierefreiheit: Inhalte nicht ändern (nur Gestaltung). Neue Funktionen, die Daten
  verarbeiten, in der Datenschutzerklärung ergänzen und in der Liste für den Anwalt vermerken.
- Zur Laufzeit nichts von fremden Servern laden (DSGVO): Schriften, GSAP, Lenis, three.js, Videos, Bilder selbst hosten.
- Kein Cookie-Banner nötig, solange keine Cookies oder Drittanbieter dazukommen.
- Logos (Nalvo-Zeichen, Tessaro-3×3-Steine) und Markennamen bleiben; ihre Farben bleiben Markenfarben, die Seitenpalette darf sich ändern.
- Texte: Sie-Form, Nalvo „wir“, Tessaro „ich“, keine Ausrufezeichen, keine Floskeln, mit dem Skill „unslop“ prüfen.
- Funktionen müssen weiter laufen: Gesprächsdemo, Postfach-Vorschau, Anrufprotokoll, Sprechtest, Terminbuchung (API-Vertrag in
  AUFTRAG-ORIGINAL.md, Demo-Modus bleibt an), Stil-Wähler, Kontaktformular, Hell/Dunkel, PWA, Apps, Statistik.
- Arbeitsweise: HTML nur über `werkzeuge/generator/` und `PYTHONDONTWRITEBYTECODE=1 python3 werkzeuge/generator/erzeugen.py`;
  CSS/JS direkt. Nach jedem Arbeitsschritt `git commit`.
- `live-schalten.py` nicht ausführen (nur auf ausdrücklichen Wunsch). Öffentliche Vorab-Version nur über GitHub Pages, siehe Abschnitt 3a. `*/stats/config.php` nicht öffnen, ausgeben, ändern oder committen.

## 2. Werkzeuge: erst erfassen, dann nutzen
Liste alle Skills, Plugins, Subagent-Typen und MCP-Konnektoren auf (ToolSearch für zurückgestellte Tools) und schreibe in
`WERKZEUGE.md`, welches Werkzeug du wofür nutzt. Mindestens:
- **Skill „impeccable“**: `context` ausführen, für jede Marke `reference/new-work.md` + `new-work-world.md` befolgen,
  `concept-seed` würfeln lassen (gegen das Naheliegende), Entscheidungsseite mit Entwurfsbildern (`serve-question`), später
  `overdrive`, `delight`, `typeset`, `animate`, `polish`, `critique`. Telemetrie bleibt aus (`impeccable telemetry off`).
- **Skill „design-taste-frontend“**: `assets.tar.gz` entpacken, `references/` lesen (layout-v4, sections, moments, effects-usage,
  scenes, photos, motion, copy). Nutze `photos.mjs search` für lizenzierte Platzhalter-Fotos, `moments.mjs` für Award-Momente,
  `assets/effects`, `assets/scenes`, `assets/objects` für WebGL, `icons.mjs` für echte Symbole, und am Ende `gate.mjs` als Abnahme.
  Wo die Hausregeln des Skills dem Recht oben widersprechen (Impressum mit voller Adresse, Telefonnummer), gilt das Recht.
- **Figma-Konnektor**: Skills „figma-use“ bzw. „figma-generate-design“ zuerst laden. `create_new_file` („Nalvo & Tessaro – Neugestaltung“),
  `create_session`, dann `generate_image` (Entwürfe, Hero-Bilder, Szenen), `generate_vector_illustration`, `create_shader`,
  `use_figma` für Designsystem (Variablen, Textstile, Komponenten) und Entwurfsseiten, `export_video` wo sinnvoll, `get_screenshot` zum Prüfen.
- **Higgsfield**: Ist nur der Lese-Konnektor verbunden, kann er nichts erzeugen. Dann den Inhaber einmal darauf hinweisen
  (https://higgsfield.ai/mcp?tab=claude) und ohne Video weitermachen; Filme notfalls aus Shader/WebGL als echtes Rendering.
- **Canva** und andere Marketing-Konnektoren nur, wenn verbunden; sonst ohne sie.
- **Skills für Feinarbeit**: „web-animation-design“, „make-interfaces-feel-better“, „emil-design-engineering“, „unslop“,
  „seo-audit“, audit-suite („audit-as-design-eng“, „audit-as-a11y-eng“, „audit-as-perf-eng“, „audit-as-frontend-eng“, „audit-as-ux-eng“).
- **Playwright/Chromium** (vorinstalliert) für Screenshots, Lighthouse (`npm i lighthouse` im Scratchpad, `CHROME_PATH` auf das
  vorinstallierte Chromium), axe-core.

## 3. Phasen

### Phase A: Recherche auf Award-Niveau (Subagents parallel)
- Agent 1: 10 Award-Seiten (Awwwards SOTD/SOTM, FWA, Godly) aus KI-Telefonie, PropTech, Premium-Dienstleistung analysieren.
- Agent 2: 10 Award-Seiten von Design-Studios und Einzel-Designern analysieren.
- Je Seite: Screenshots (erster Bildschirm, ganzseitig, Handy), Bildsprache, Typografie, Motion, Signature-Moment,
  Seitenübergänge, was es „teuer“ wirken lässt. Ergebnis: `RECHERCHE-2.md` mit konkreten, übertragbaren Mustern.
  Nichts kopieren (Code, Texte, Bilder, Signatur-Effekte).

### Phase B: Drei Welten je Marke als Bildentwürfe – STOPP für die Entscheidung des Inhabers
- Mit „impeccable“ (`concept-seed`) und eigener Ableitung je Marke drei klar verschiedene Welten: Moodboard, Bildsprache,
  Schriftpaar, Farbsystem, Signature-Erlebnis, Motion-Idee, Risiko.
- Pro Welt einen Entwurf der Startseite als hochaufgelöstes Bild (Desktop 1440 × 3000 und Handy 390 × 2400) mit echten Texten
  aus PROJEKT-BRIEF.md, erzeugt über Figma `generate_image` (oder impeccable-Entwürfe), abgelegt in der Figma-Datei und in
  `entwuerfe/`. Dazu die Entscheidungsseite von impeccable oder die Bilder direkt im Chat zeigen.
- **Hier anhalten** und den Inhaber wählen lassen (AskUserQuestion oder Entscheidungsseite): je Marke eine Welt, optional mit
  Änderungswunsch. Alles Weitere läuft danach selbstständig.

### Phase C: Designsystem und Bildwelt (nach der Wahl)
- `DESIGN.md` neu schreiben: Welt, Raster, Typo-Skala, Farben (WCAG AA geprüft), Abstände, Radien, Schatten, Motion-Tokens,
  Komponenten mit allen Zuständen. Dasselbe als Variablen und Komponenten in Figma.
- Schriften: die stärksten selbst hostbaren (OFL) wählen; zusätzlich 2–3 Kaufschriften vorschlagen (Klim, Grilli Type,
  Pangram Pangram, Dinamo) mit Preis, damit der Inhaber später tauschen kann.
- Bildwelt je Marke (Subagent je Marke, parallel): 15–25 Bilder in einheitlichem Look (gleiche Lichtstimmung, Farbgradierung,
  Brennweite), Hero-Visual, Abschnittsbilder, Texturen, ggf. Vektor-Illustrationen. Nalvo: Maklerwelt ohne Personen als Kunden
  (Büro am Abend, Telefon, Wohnungen, Schlüssel, Exposé-Papier). Tessaro: Material und Handwerk (Glas- und Keramik-Mosaik,
  Setzkasten, Papier, Arbeitsplatz). Streng auswählen: alles, was erkennbar nach KI aussieht (Hände, Text in Bildern,
  Plastik-Haut, Symmetrie-Kitsch), verwerfen und neu erzeugen. Als AVIF/WebP in mehreren Größen mit festen Maßen ausliefern.
- Je ein Signature-Erlebnis in WebGL/Three.js (selbst gehostet), mit ruhiger Ersatzdarstellung für `prefers-reduced-motion`
  und schwache Geräte:
  - Tessaro: physisch gerenderte Glas-/Keramik-Steine, die sich beim Scrollen zu Logo und Website fügen (Licht, Schatten, Tiefe),
    ersetzt das bisherige Partikel-Logo und das Intro.
  - Nalvo: räumliche Schallwelle aus dem Logo bzw. ein gerenderter Raum, in dem das Telefon klingelt und Nalvo übernimmt;
    darf auf den Sprechtest reagieren.

### Phase D: Bauen (Subagents mit klar getrennten Dateien)
- Du baust selbst: Grundgerüst, Tokens, Kopf, Fuß, Startseite je Marke (die teuerste Seite muss von dir sein).
- Danach je Marke ein Agent für die Unterseiten, ein Agent für Motion (GSAP + Lenis, View Transitions zwischen Seiten,
  angeheftete Erzähl-Abschnitte, z. B. ein Anruf vom Klingeln bis zur Notiz über drei Bildschirme), ein Agent für Rechtsseiten,
  Formulare und Barrierefreiheit. Jeder Agent bekommt: Ziel, genau die Dateien, die er ändern darf, Abnahmekriterien,
  Hinweis auf DESIGN.md und die gewählten Entwürfe. Parallel laufende Agents nie an derselben Datei; CSS ggf. in
  Teildateien je Bereich aufteilen. Du prüfst jedes Ergebnis gegen den Entwurf und korrigierst Abweichungen.
- Jeder Abschnitt hat ein eigenes Bild oder Erlebnis; kein Abschnittsmuster wiederholt sich zweimal hintereinander.
  Ein starker Hauptbutton pro Bildschirm. Mobil ist genauso gestaltet wie Desktop (360, 390, 768, 1024, 1440, 1920).

### Phase E: Prüfen, bis es ohne Einschränkung vorzeigbar ist (Schleifen)
1. Screenshots aller Seiten bei 1920/1440/1024/768/390/320, hell und dunkel; selbst ansehen und neben den Entwurf und neben
   zwei Award-Referenzen legen. Alles, was billiger wirkt als der Entwurf, nachbessern.
2. Parallele Audits als Subagents (nur Befunde, du setzt um): Design/Art Direction, Barrierefreiheit (Tastatur, Fokus,
   Screenreader, axe), Performance (Lighthouse jede Seite mobil/Desktop, Bildgewichte, WebGL-Last), Frontend-Code (tote Regeln,
   Fehler, Konsole), UX und Texte (unslop, Fakten gegen PROJEKT-BRIEF.md).
3. `gate.mjs` von design-taste-frontend bis `GATE: PASS`; begründete Ausnahmen in `.taste-skill/waivers.json`.
4. Funktionstests: `werkzeuge/tests/formtest.js`, `functest.js`, `links.js`, `a11y.js` (Nalvo-Kopie mit `demo: false` auf 8805).
   Testreste (mails.log, stats/data/*.php, Buchungen) danach löschen.
5. Konsole ohne Fehler und Warnungen.

### Phase F: Abschluss
- OG-Bilder, App-Icons, Startbildschirme, Store- und PWA-Screenshots neu erzeugen (`werkzeuge/grafik/`, Apps mit Node 24:
  Tarball von nodejs.org in den Scratchpad, `npm ci`, `npm run icons`, `npm run build:vorschau`, `storeshots.js`).
- Upload-ZIPs in `upload/` neu packen, `UEBERGABE.md`, LIESMICH-Dateien, `RECHTLICHE-PRUEFLISTE.md` (neue Bilder, neue
  Bibliotheken, Datenschutz-Ergänzungen) und `BILDNACHWEIS.md` aktualisieren.
- claude.ai-Vorschauen aktualisieren (Slugs in UEBERGABE.md, Abschnitt 5): `python3 werkzeuge/vorschau-bauen.py`, dann
  `list_files` + `publish_files` mit aktueller `base_version`, nur geänderte Dateien, veraltete mit `remove` entfernen.
- Neues Übergabe-ZIP (ohne vorschau*, node_modules, __pycache__, upload/*).

## 3a. GitHub-Repository „firma“ und Vorab-Veröffentlichung (vom Inhaber ausdrücklich erlaubt)
- Du darfst das GitHub-Repository **„firma“** anlegen. Nutze dafür das Werkzeug `offer_new_repository` (Name `firma`);
  der Inhaber bestätigt es im Formular. Empfehlung im Formular: **privat**. Sobald es existiert, das lokale git-Repository
  aus dem ZIP (mit seinem Verlauf) als `origin` anbinden und pushen; regelmäßig nach jeder Phase pushen.
- Vor dem ersten Push prüfen, dass **nie** im Repository landen: `*/stats/config.php` (Passwörter), `*/stats/data/`,
  `nalvo/api/data/bookings.php`, `upload/`, `vorschau*/`, `node_modules/`, `__pycache__/`, Testreste. Die `.gitignore` deckt das ab;
  mit `git ls-files` kontrollieren. Keine Schlüssel oder Tokens committen.
- **Vorzeitig live schalten heißt hier:** beide Websites schon vor dem Umzug zu ALL-INKL öffentlich über **GitHub Pages**
  aus dem Repository „firma“ erreichbar machen, z. B. `https://<konto>.github.io/firma/nalvo/` und `.../firma/tessaro/`.
  Umsetzung: Skript `werkzeuge/pages-bauen.py` baut aus `nalvo/` und `tessaro/` eine statische Kopie (ohne PHP, `api/`, `stats/`,
  `.htaccess`, LIESMICH), ein GitHub-Actions-Workflow `.github/workflows/pages.yml` veröffentlicht sie bei jedem Push auf `main`.
  In der Pages-Kopie:
  - Demo-Modus bleibt an (Terminbuchung zeigt Beispieltermine), das Tessaro-Formular sendet nicht und sagt das sichtbar,
    mit Hinweis auf E-Mail und Telefon.
  - Statistik aus (`<meta name="stats" content="off">` wie in `werkzeuge/vorschau-bauen.py`), keine Aufrufe auf PHP-Dateien,
    keine 404-Fehler in der Konsole.
  - `<meta name="robots" content="noindex, nofollow">` und eine `robots.txt` mit `Disallow: /`, damit die Vorab-Version nicht
    vor den echten Domains in Suchmaschinen landet. canonical-Links zeigen weiter auf nalvo.de und tessaro.de.
  - Impressum, Datenschutz und AGB sind auch dort vollständig erreichbar (öffentliche Seite braucht Impressum).
  - Service Worker nur, wenn er unter `/firma/nalvo/` bzw. `/firma/tessaro/` korrekt funktioniert, sonst in der Pages-Kopie weglassen.
- GitHub Pages aus einem **privaten** Repository braucht ein kostenpflichtiges GitHub-Konto (Pro/Team). Ist das nicht vorhanden,
  dem Inhaber das kurz sagen und fragen, ob das Repository öffentlich sein darf. Dann gilt umso mehr: nichts Geheimes im Repository.
- **Nicht** ausführen: `werkzeuge/live-schalten.py` (stellt den Demo-Modus ab und braucht die Postfächer bei ALL-INKL).
  „Live“ bedeutet nur die öffentliche Vorab-Version auf GitHub Pages. Die Datenschutzerklärung nennt ALL-INKL als Hoster;
  für die Pages-Version einen kurzen Absatz zu GitHub Pages (Hoster GitHub, USA, Logfiles) ergänzen und in die Liste für den Anwalt aufnehmen.
- Nach jeder Phase: pushen, Workflow-Lauf prüfen (`gh run list`, `gh run view`), die Pages-Adressen mit Playwright aufrufen
  (Screenshots, Konsole, Links) und die Adressen im Bericht nennen.

## 4. Abschlussbericht an den Inhaber
- Gewählte Welten und 6–8 Designentscheidungen
- Vorher/Nachher-Screenshots (Startseiten, Desktop und Handy)
- Lighthouse-Tabelle aller Seiten, axe-Ergebnis, Gate-Ergebnis
- Liste aller generierten und lizenzierten Bilder mit Quelle (BILDNACHWEIS.md) und was durch echte Fotos ersetzt werden sollte
  (vor allem ein professionelles Porträt von Felix)
- Alle offenen `[TODO]` und alles, was der Anwalt prüfen soll
- Adressen der Vorab-Version auf GitHub Pages und des Repositorys „firma“
- Befehl zum lokalen Starten, Empfehlung fürs Deployment (ALL-INKL laut HOSTING-ALL-INKL.md)

Frage nur in Phase B nach (Wahl der Welten) oder wenn eine Entscheidung rechtlich oder inhaltlich wirklich beim Inhaber liegt.
Hör erst auf, wenn du die Seiten ohne Einschränkung neben die Referenz-Studios stellen würdest.
