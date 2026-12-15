# RECHERCHE-2: Award-Seiten als Maßstab (15.12.2026)

Zwei Subagents haben je 10 ausgezeichnete Seiten angesehen (Screenshots Desktop, ganzseitig, Handy; die Bilder liegen nur lokal in `recherche-2/nalvo/` und `recherche-2/tessaro/`, sie sind fremdes Material und deshalb nicht im öffentlichen Repository). Vollständige Analysen:

- [Teil A: KI-Telefonie, PropTech, Premium-Dienstleistung (Bezug Nalvo)](recherche-2/teil-a-nalvo.md)
- [Teil B: Design-Studios und Einzel-Designer (Bezug Tessaro)](recherche-2/teil-b-tessaro.md)

## Was daraus umgesetzt wurde

- Nalvo: ein eigenes Bild für die unsichtbare Stimme aus der Maklerwelt (Schaufenster am Abend, Telefon klingelt) statt Orbs und Wellenformen; genau ein inszenierter Scroll-Moment (Erzählung „Ein Anruf, vom Klingeln bis zur Notiz“); Fenster und Grundriss als Leitmotiv; zwei Schriftstimmen (Grotesk + Mono nur für Systemdetails); echte Produktoberflächen mit Musterdaten.
- Tessaro: eine einzige Material- und Lichtwelt (Modellbau, Streiflicht) mit einem Farbereignis (der orange Stein); das 3×3-Logo als Ordnungssystem der Seite; Riesenwörter als Kapitelmarken; Inhalte legen sich beim Scrollen wie Steine; eigene Regie fürs Handy. Keine der zehn Studio-Seiten nennt Preise, deshalb bekommen die festen Pakete eine eigene Bühne.
- Gemieden (beide): Loader mit Zähler, Cursor-Blobs, Scroll-Hijacking, lila Verläufe, Logo-Wände, erfundene Zahlen, grauer Text mit zu wenig Kontrast. Signatur-Effekte anderer Seiten (Igloo, Immersive Garden) wurden bewusst nicht nachgebaut.

## Übertragbare Muster für Nalvo

Alle Muster sind als Prinzip formuliert. Code, Texte, Bilder und die konkreten Signatur-Effekte der Vorlagen werden nicht übernommen.

1. **Ein eigenes Bildsystem für die unsichtbare Stimme.** Voice-KI hat kein Bild, die besten Seiten erfinden eins (Orbs, Analyse-Chips, Halbton-Signal). Nalvo braucht ein *eigenes*, wiedererkennbares Motiv für „Anruf angenommen“ oder „E-Mail beantwortet“. Ein Beispiel wäre eine ruhige Gesprächslinie, die zu einem Exposé-Termin wird, also aus der Maklerwelt abgeleitet und nicht aus Sci-Fi.
2. **Hörbeweis im ersten oder zweiten Bildschirm.** Eine kurze, echte deutsche Beispielaufnahme eines Interessenten-Anrufs (abspielbar, mit mitlaufendem Transkript), statt den Ton nur zu behaupten. Abgeleitet von ElevenLabs und Hume.
3. **Echte Menschen in echtem Kontext mit Daten-Overlay.** Ein Foto einer Maklerin bzw. eines Interessenten am Telefon, darüber wenige, sachliche Overlays (z. B. „Objekt: 3-Zi., Prenzlauer Berg · Besichtigung Do 17:00 · Qualifiziert“). Abgeleitet von Hume und Stellar. Die Fotografie muss eigens produziert und warm gradiert sein.
4. **Zwei Schriftstimmen.** Eine ruhige Grotesk (Light/Regular, große Grade, Laufweite leicht negativ) für Aussagen und eine Mono in kleinen Versalien für alles Systemische (Uhrzeiten, Status, Kennzahlen). Optional sparsam eine Serif-Kursive als „menschliche“ Akzentstimme, höchstens ein Wort pro Bildschirm.
5. **Weißraum statt Größe im Hero.** Bei ElevenLabs ist die H1 nur 44 px, bei Sesame 16 px, und beide wirken teuer. Nalvo kann mit einer kurzen Aussage, viel Luft und *einem* starken Bild arbeiten, statt drei Claims und vier Buttons zu stapeln.
6. **Ein architektonisches Leitmotiv als Formsprache.** ERA (Bogen) und Belgrade Arbor (organische Masken) leiten Masken und Übergänge aus ihrem Gegenstand ab. Für Nalvo könnte das Motiv aus der Immobilienwelt stammen (Fenster-Ausschnitt, Grundriss-Linie, Türspalt). Es sollte durchgehend für Bildausschnitte und Sektionsübergänge verwendet werden, als eigene Form und nicht kopiert.
7. **Echte Produkt-UI statt Illustration.** Cerebrium, ElevenLabs und Hume zeigen reale Oberflächen und echte Zahlen. Nalvo sollte echte Ansichten zeigen: Anruf-Protokoll, qualifizierter Lead, E-Mail-Entwurf, Kalendereintrag. Die Ansichten sollten nachgebaut und reduziert sein, in hoher Auflösung und mit plausiblen deutschen Beispieldaten.
8. **Harte Kennzahlen in ruhigem Raster.** Große Ziffern mit viel Luft und dünnen Trennlinien (Aspen, Stellar), aber nur belegbare Werte (z. B. Antwortzeit, Erreichbarkeit 24/7, Anteil beantworteter Anrufe). Keine erfundenen Zahlen.
9. **Ein inszenierter Moment, der Rest ruhig.** Alle guten Beispiele haben *einen* Signatur-Moment und sonst zurückhaltende Motion (Fade-up, Wort-Reveal, sanftes Parallax). Für Nalvo könnte das ein gepinnter Abschnitt sein, in dem ein eingehender Anruf Schritt für Schritt zum gebuchten Besichtigungstermin wird. Technisch reichen GSAP mit ScrollTrigger und Lenis, eine WebGL-Pflicht gibt es nicht.
10. **Volltonflächen in wenigen, warmen Tönen mit einem Akzent.** Gegen das übliche Lila-Neon: zum Beispiel Off-White, tiefes Grün- oder Blauschwarz, ein Materialton (Sand, Messing) und *ein* klarer Akzent. Abgeleitet von Casa Momo, Aspen und Belgrade Arbor.
11. **Fotografie mit Lichtstimmung statt Stock.** Abendlicht, Lampenlicht und echte Räume (Casa Momo, Stellar). Für Nalvo bedeutet das echte Maklerbüros, Besichtigungen und Handys in echten Händen, konsistent gradiert und mit Fotografen-Credit als Qualitätssignal.
12. **Weiche Seitenübergänge und persönlicher Abschluss.** Kurze Übergänge zwischen Unterseiten (wie bei ERA/Cerebrium per Barba bzw. Swup, oder View Transitions) und am Ende ein echtes Gesicht mit Namen (Casa Momo: „Hi, I’m Moritz“). Für Nalvo wäre das das Gründerteam mit direktem Kontakt, was Vertrauen schafft, gerade bei KI.

## Klischees, die wir meiden

- **Lila-blau-pinke Neonverläufe, leuchtende Orbs, Glas-Blobs.** Das ist Standard der KI-Branche und mit ElevenLabs verwechselbar.
- **Gehirn-, Roboter-, Chip- und Netzwerk-Grafiken, Partikel-Plexus, „Matrix“-Raster** ohne Aussage (auch Hume nutzt seine Pixelkarte nur als Dekor).
- **Generische Waveform-Animationen** als einziger Beleg für „Voice“.
- **Stock-Lifestyle-Fotos** (Frau mit Kaffeetasse am Fenster, Handshake vor Glasfassade, Schlüsselübergabe) und sichtbar KI-generierte Immobilienbilder (wie vermutlich bei Realevate).
- **Scroll-Hijacking und Endlosschleifen** (Realevate, Likova): Makler wollen schnell sehen, was es kostet und wie es funktioniert.
- **Lange leere Pin-Strecken und Intro-Bildschirme ohne Inhalt** (ERA, Belgrade Arbor), Preloader mit Prozentzahl.
- **Schreibschrift, Goldfolien-Luxus, Didone-Versalien** als Immobilien-Pathos, das passt nicht zu einem B2B-Werkzeug.
- **Mono-Versalien überall.** Wirkt für Nicht-Entwickler kühl und schwer lesbar, deshalb nur für Systemdetails verwenden.
- **Logo-Wände ohne Kontext, erfundene Kennzahlen, Claims wie „revolutionär“ oder „nächste Generation“.**
- **Dauerhafte Cookie-Boxen und Promo-Banner über dem Hero.** Consent muss sauber, DSGVO-konform und unaufdringlich gelöst sein.
- **Eigene Cursor, Magnet-Buttons und Blur-Text-Reveals als Selbstzweck.** Sie schaden der Barrierefreiheit (bei fast allen Beispielen liegt die Accessibility-Note der Jury nur bei 6,4–7,0).

## Übertragbare Muster für Tessaro

Nur Prinzipien; keine Texte, Bilder, Codes oder Signatur-Effekte der Vorbilder übernehmen.

1. **Ein Material, eine Lichtstimmung.** Jede starke Seite hat genau eine Materialwelt (Gips, Schnee, Kunststoff, Holz). Für Tessaro bietet sich die *Tessera* selbst an: z. B. Stein, Glas oder Keramik in einem einzigen Licht-Setting (Streiflicht, eine Farbtemperatur). Wichtig: **nicht** das Igloo-Motiv „Licht aus Fugen“ und nicht Immersive Gardens Relief nachbauen, sondern eigene Eigenschaften des Mosaiksteins finden (Bruchkante, Glasur, Unregelmäßigkeit der Handarbeit).
2. **Das Logo als System statt als Bild.** Das 3×3-Raster ist das Ordnungsprinzip für Layout, Navigation, Loader und Projektraster. Ähnlich macht es Obys mit der Klammer als festem Sucher, nur eben mit Tessaros eigenem Motiv. Ein Stein kann z. B. für „aktuelles Projekt“ stehen.
3. **Graustufen plus ein Farbereignis.** Projekte grundsätzlich entsättigt oder ruhig, nur das fokussierte zeigt Farbe (Obys, Aristide). Für ein Ein-Personen-Studio heißt das: wenige, dafür gut fotografierte Arbeiten.
4. **Hausschrift-Gefühl mit zwei Schriften.** Eine charaktervolle Display-Schrift (schmale Grotesk oder Antiqua) für wenige große Momente, eine neutrale für alles andere (Locomotive, Immersive, Exo Ape). Lizenzierte Schrift statt Systemfont, dazu konsequente Größenstufen.
5. **Riesenwörter als Kapitelmarken.** Kapitel nicht mit kleinen Überschriften markieren, sondern mit einem einzigen sehr großen Wort, das angeschnitten sein darf (Rauno, Locomotive). Für Tessaro deutsch und knapp.
6. **Scroll baut etwas auf.** Inhalte „entstehen“ beim Scrollen statt nur einzublenden (Igloo, Immersive). Übertragbar als *Legen*: Steine finden ihren Platz und bilden am Ende eine Fläche. Eigene Choreografie, kurz halten (max. 1–2 Bildschirme), Abkürzung für Eilige.
7. **Arbeiten als Index-Liste plus wenige große Fälle.** Startseite: 3–5 Projekte groß, danach eine schlichte Liste mit Kunde, Branche, Jahr und Leistung (Locomotive, 14islands). Für einen Einzelunternehmer ehrlicher als eine aufgeblähte Logo-Wand.
8. **Shared-Element-Übergang ins Projekt.** Das angeklickte Bild wird zum Hero der Projektseite (Obys). Bei Tessaro könnte ein Stein des Rasters zur Projektfläche wachsen. Das wirkt teuer und spart Ladeblenden.
9. **Status statt Werbesprache.** „Available Dec. 2026“, Ortszeit, Ort (Aristide, Obys, Locomotive): kleine, sachliche Angaben schaffen Präsenz. Für Tessaro: Verfügbarkeit ab Monat X, Standort in Deutschland, direkter Kontakt.
10. **Prozess knapp, Preise klar, beides als Differenzierung.** Keine der Referenzen nennt Preise. Für einen deutschen Einzelunternehmer kann ein „ab …“-Rahmen bzw. ein Paket und ein 3–4-Schritte-Prozess ein echter Vorteil sein, gestaltet im selben Raster-System. Das ist eine Lücke der Vorbilder und keine Übernahme.
11. **Mobil ist eigene Regie.** Eigener Bildausschnitt bzw. eigene Szene im Hochformat statt verkleinertem Desktop (basement, Exo Ape, Immersive). 3D mobil vereinfachen oder als Standbild bzw. Video ausliefern.
12. **Optionale Sinnesebenen.** Ton nur auf Wunsch (Immersive: „Sound off“), Bewegung respektiert `prefers-reduced-motion`. Das wirkt souverän statt aufdringlich.

## Klischees, die wir meiden

- **Loader mit 0–100-Zähler** vor jedem Inhalt. Ein verbreiteter Standard (hier bei Lusion und Immersive Garden) und bei Lusion und Immersive im Test ein echtes Hindernis. Wenn ein Intro, dann unter 1,5 s und überspringbar.
- **Custom-Cursor-Blob und runde „Scroll“/„View“-Buttons, die dem Mauszeiger folgen.** Award-Standard, für Kunden eines Einzelstudios eher Barriere.
- **„PLAY REEL“ in Riesenbuchstaben.** Ohne starkes Bewegtbildmaterial leer.
- **Logo-Wand „Trusted by“** mit 30+ Marken. Passt nicht zu einem Einzelunternehmer und wirkt schnell gemietet.
- **Generische 3D-Objekte** (glänzende Kugeln, Blobs, schwebende Steckteile), nur weil 3D „premium“ wirkt. Material nur, wenn es aus der Marke kommt (bei Tessaro: der Mosaikstein).
- **Wireframe-to-Render-Aufbau und Text-Scramble/Glitch**, die gerade sehr verbreitet sind (basement, Igloo, Aristide). Als eigene Signatur zu nah an den Vorbildern.
- **Englische Floskeln wie „Digital-first“, „cool shit that performs“ oder „unlock potential“.** Für Tessaro klare deutsche Sätze.
- **Desktop-only-Erlebnis mit „Bitte am Desktop ansehen“.** Für ein Studio, das Kundenseiten verkauft, ein falsches Signal.
- **Unendliches Scrolljacking bzw. virtueller Scroll ohne Fortschrittsanzeige.** Wenn eigenes Scrollen, dann mit sichtbarer Position (wie Raunos Minimap, aber in eigener Form) und funktionierender Tastatur- und Touch-Bedienung.
- **Graue Low-Contrast-Texte** (Immersive, 14islands-Labels). Sieht edel aus, scheitert aber an der Lesbarkeit (WCAG).

