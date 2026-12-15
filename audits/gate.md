# Gate von design-taste-frontend (gate.mjs) – Ergebnis

Stand 15.12.2026. Geprüft wurden die Startseiten (`http://127.0.0.1:8803/` Nalvo als „software“, `http://127.0.0.1:8804/` Tessaro als „service“) bei 1440 und 390 px. Das Gate erlaubt 3 Runden und höchstens 5 begründete Ausnahmen je Build.

| | Runde 1 | Runde 2 (Ende) | Ergebnis |
|---|---|---|---|
| Nalvo | 62 FAIL | 53 FAIL | OPEN (Runden verbraucht) |
| Tessaro | 61 FAIL | 53 FAIL | OPEN (Runden verbraucht) |

Ausnahmen (`audits/gate-waivers.json`, je Build dieselben 5): „Beispiel mit Musterdaten“ (Pflicht laut Brief und UWG), Telefonnummer, Straße und Postleitzahl (Pflichtangaben, echte Daten), Hell/Dunkel-Schalter als vermeintlicher Menüknopf (hat aria-pressed, ist kein Menü).

Umgesetzt aus dem Gate: Kontrast Nebentext (jetzt 7,7–8,5 : 1), Kontrast über dem Ersatzfoto, zu klein ausgelieferte Bilder (sizes), abgeschnittene und überlappende Postfach-Texte am Handy, Container ohne Innenabstand (gleiche Kanten), Fokusring der Postfach-Detailansicht, Abschluss-Überschrift kleiner als H1, Scroll-Hinweis an der Inhaltskante.

Bewusst nicht umgesetzt (offen), nach Gruppen:
- Hausregeln des Skills, die der gewählten Welt widersprechen: „jeder Abschnitt genau eine Bildschirmhöhe“ (screen-height, screen-short, section-height, sparse, one-section, neighbour), „Text links, Bild rechts in jedem Split“ und gemeinsame Split-Linien (split-pair, one-sided), „Fotos nie bis an den Rand“ (container-edges, row-lines, flush), feste Abstände zwischen Abschnitten (section-gaps, section-air), Riesenziffern und Riesenwörter größer als H1 (heading-scale, Tessaro), Fußzeilen-Überschriften (one-heading).
- Gewollte Bestandteile, die das Gate falsch liest: WebGL-/3D-Ebene über dem Foto als „Druckraster“ (photo-print), Kopfzeile über dem Hero-Foto (collide, hero-fold), Gesprächsdemo und Abschluss-Animation (scroll-reveal; die Gesprächsdemo ist eine Pflichtfunktion), „Beispielsätze anhören“ als vermeintlicher Platzhalter, H1 „KI-Telefonie für Immobilienmakler“ aus dem Brief (copy-fact), Fokus auf `main` nach dem Skip-Link (focus-ring).
- Ein PASS wäre nur mit einem Umbau auf das Raster des Skills möglich, also mit Aufgabe der vom Inhaber gewählten Entwürfe.
