# Teil B – Referenzanalyse für Tessaro

Recherche: 10 ausgezeichnete Websites von Studios und Einzel-Designern/-Entwicklern, Schwerpunkt Material, Licht, 3D und Typografie.
Stand: 15.12.2026.

## Methode und Einschränkungen

- Screenshots mit Playwright/Chromium (headless, `chromium.launch()` ohne Optionen), deviceScaleFactor 1, JPEG q70. Desktop 1440×900, Handy 390×844 (iPhone-User-Agent, Touch).
- Wartezeit vor dem ersten Screenshot 9–35 s, weil viele Seiten Loader haben. Danach wurde in 300-px-Schritten bis ca. 8000 px gescrollt.
- **„full“-Bilder:** Seiten mit echter Dokumenthöhe sind als normaler Ganzseiten-Screenshot gespeichert. Bei virtuellem Scroll (Dokumenthöhe = Fensterhöhe), horizontalem Scroll und WebGL-Inhalten, die im Ganzseiten-Screenshot leer bleiben, besteht „full“ aus 9 aneinandergereihten Fenster-Screenshots im Abstand von 900 px Scrollweg. Fixierte Elemente (Logo, Menü) tauchen dort mehrfach auf. Gestitcht: Lusion, Igloo, Immersive Garden, Obys, Aristide, Rauno, 14islands.
- Bibliotheken: Ich habe die geladenen Skripte heruntergeladen und nach Signaturen durchsucht (z. B. `WebGLRenderer`, `ScrollTrigger`, `GreenSock`, Lenis, Barba), außerdem Dateinamen der Assets (.glb, .drc, .ktx2, .exr). Treffer sind Indizien und kein Beweis. Mit „Vermutung“ markierte Punkte habe ich nicht weiter geprüft.
- Seitenübergänge: Ich habe je Seite einen internen Link geklickt und 0,35 s, 1,25 s und 4,25 s danach fotografiert.
- Headless-Chromium rendert WebGL per Software. Manche Effekte erscheinen dadurch langsamer oder gröber als auf echter Hardware.
- Auszeichnungen habe ich über Awwwards-Seiten bzw. Websuche geprüft. Bei mehreren Seiten galt eine Auszeichnung einer **früheren Version** der Website; das ist jeweils vermerkt.

Geprüft und verworfen: activetheory.net („Your browser is not supported“ im Headless-Browser), resn.co.nz (Scrollen bewegt die Seite nicht, Inhalte kaum erfassbar), dennissnellenberg.com (erst 502, dann ohne CSS geladen), cuberto.com (lädt sauber, ist aber eine generische Agentur-Startseite ohne Material- oder Lichtthema), darkroom.engineering und joffreyspitzer.com (ohne nachweisbare Auszeichnung der aktuellen Seite).

---

## 1. Locomotive

![Desktop](tessaro/locomotive-desktop.jpg)
[Ganzseitig](tessaro/locomotive-full.jpg) · [Mobil](tessaro/locomotive-mobile.jpg)

- **URL:** https://locomotive.ca/en
- **Auszeichnung:** Awwwards Agency of the Year in mehreren Jahren (u. a. 2020 und 2022 laut Winners-Seiten). Ihre eigene Website war Site of the Month im Juni 2019, allerdings in einer früheren Version. Ob die aktuelle Version ausgezeichnet ist, habe ich nicht geprüft.
- **Bildsprache:** Video-Hero, fast monochrom eingefärbt: Gesichter in tiefem Rot bzw. kaltem Cyan, mit Rasterpunkt- bzw. LED-Struktur über dem Bild. Weiter unten ein 3D-Goldring (`ring.compressed.glb`, Draco) auf Schwarz, warm und hart ausgeleuchtet. Teammitglieder erscheinen als geriggte 3D-Figuren (`nath-rigged.compressed.glb`) vor schwarzem Hintergrund. Der Rest ist Weißraum.
- **Typografie:** Zwei Schriften: eine schmale, hohe Hausschrift („LocomotiveNew“) für Headlines und Projektnamen, Helvetica Now Display für den Fließtext. Die Projektliste besteht aus riesigen, zentrierten Namen zwischen Haarlinien. Im Text stecken Piktogramme wie Pfeile, Sterne und Boxen mit „OPS | DES | DEV“. Vermutung: Das sind eigene Glyphen in der Hausschrift, denn die Textextraktion liefert an diesen Stellen Emoji-Codepunkte.
- **Motion und Technik:** Lenis (`html.lenis`), GSAP (dazu ScrollTrigger- und SplitText-Signaturen), three.js mit Draco, Barba-Signatur. Ein unscharfer, verdoppelter „Motion-Blur“-Schriftzug im Header taucht beim Scrollen auf (sichtbar im Ganzseitenbild).
- **Signature-Moment:** Der Wechsel von schwerem Bewegtbild-Hero zu weißem Editorial-Layout mit einem einzigen glänzenden 3D-Objekt („The dynasty“, 2018–2024).
- **Seitenübergang:** Wechsel auf /work ohne sichtbare Überblendung, schon nach 0,35 s fertig. Die Arbeitsseite ist eine reine Textliste mit Kunde, Branche und Ort.
- **Warum es teuer wirkt:** Hausschrift mit eigenen Zeichen, strenge Haarlinien-Raster, sehr wenige und dafür hochwertige Bildmomente. Dazu viel Persönlichkeit: Store mit Merch, Kultur-Reisen nach Jamaika und Samaná, Artikel.
- **Arbeiten/Preise/Prozess:** 5 Featured-Projekte als Namensliste plus „All Work“. Prozess nur als Satz („From strategy to deployment and maintenance“). Keine Preise.
- **Mobil:** Eigenes Hochformat-Video (anderes Motiv, kaltes Cyan statt Rot), Headline in Kupfer/Braun unten links, Menü als Textlink.

## 2. basement.studio

![Desktop](tessaro/basement-desktop.jpg)
[Ganzseitig](tessaro/basement-full.jpg) · [Mobil](tessaro/basement-mobile.jpg)

- **URL:** https://basement.studio
- **Auszeichnung:** Laut basement-eigener Services-Seite Awwwards SOTD und Developer Award (25.04.2025) sowie FWA SOTD (29.03.2025) für „basement.studio 2025“. Ich habe das über die Websuche gefunden, nicht direkt auf Awwwards.
- **Bildsprache:** Ein begehbares 3D-Studio (Büro, Treppe, Arcade-Automat, Basketballkorb, Hund, Regale mit Objekten). Es ist in dunkles, warmes Licht getaucht, mit Holz, Spotlights und gerichteten Lichtflächen am Boden. Geladen werden u. a. `office.glb`, `godrays.glb`, `outdoor.glb` (Draco, KTX2). Im ersten Zustand ist die Szene als weißes **Wireframe** auf Schwarz zu sehen, mit pixeligen Partikeln, und baut sich dann texturiert auf. Vermutung: Das ist gleichzeitig Ladezustand und Stilmittel.
- **Typografie:** Geist und Geist Mono, dazu eine Display-Grotesk für Wortmarke und Footer-Riesenschrift („BSMNT.26“). Headlines in großer, enger Grotesk, Weiß auf Schwarz.
- **Motion und Technik:** Next.js (Turbopack), React Three Fiber, three.js, postprocessing, framer-motion, Mux-Video. Unten ein Schalter „HUMAN / MACHINE“, oben „Online (n)“ und „Press [/] to chat“.
- **Signature-Moment:** Die Navigation steuert die 3D-Kamera. Ein Klick auf „Showcase“ fährt im Studio an ein beleuchtetes Regal mit Kundenobjekten.
- **Seitenübergang:** Kamerafahrt in der durchgehenden 3D-Szene. Das Wireframe wird während der Fahrt zu Material.
- **Warum es teuer wirkt:** Ein eigenes, glaubwürdig ausgeleuchtetes Gebäude als Marke. Die vielen kleinen Details (Hund, Arcade, Neon) wirken gesammelt und nicht wie aus einer Bibliothek.
- **Arbeiten/Preise/Prozess:** Logo-Wand mit 36 Kunden, 4 große Featured-Projekte (Bild links, Kurztext und Leistungs-Tags rechts), 4 Leistungsbereiche mit Unter-Tags. Keine Preise.
- **Mobil:** Die 3D-Szene bleibt, im Hochformat neu kadriert (Arcade und Korb im Bild), darunter die Headline. Der HUMAN/MACHINE-Schalter schwebt unten.

## 3. Lusion

![Desktop](tessaro/lusion-desktop.jpg)
[Ganzseitig (Scroll-Sequenz)](tessaro/lusion-full.jpg) · [Mobil](tessaro/lusion-mobile.jpg)

- **URL:** https://lusion.co
- **Auszeichnung:** Awwwards Site of the Year 2023 und Developer Site of the Year 2023 (für „Lusion v3“).
- **Bildsprache:** Echtzeit-3D: verkeilte Kreuz-Steckteile in glänzendem Schwarz, mattem Weiß und Kobaltblau, studioartig ausgeleuchtet (Matcap `matcap.exr`). Hintergrund kühles Off-White mit Lavendelstich. Projektbilder sind farbige Renderings und Fotos in abgerundeten Karten.
- **Typografie:** Aeonik (Regular und Medium, auch kursiv), dazu IBM Plex Mono und eine eigene „LusionMono“ für Labels wie „CONCEPT • WEB • DESIGN…“. Projekttitel sind im DOM vierfach je Buchstabe angelegt. Vermutung: Damit rollen die Buchstaben einzeln durch.
- **Motion und Technik:** Astro, three.js (Signatur) mit postprocessing, eigener virtueller Scroll (Dokumenthöhe = Fensterhöhe). Der Loader zählt von 0 bis 100 und setzt dabei aus weißen Kacheln ein „L“ zusammen. Ein blaues 3D-Band zieht sich durch die Sektionen, „PLAY REEL“ ist in Riesenschrift über ein Video gesetzt.
- **Signature-Moment:** Der Hero als lebendes Produktfoto: physikalisch wirkende Teile, die auf Maus und Scroll reagieren (Vermutung zur Interaktion, im Standbild nicht prüfbar).
- **Seitenübergang:** Beim Klick auf „About“ kippt die Seite perspektivisch; die Ecken laufen diagonal aus.
- **Warum es teuer wirkt:** Materialqualität (Glanzkanten, weiche Schatten), wenige Farben, viel ruhiger Rand um die 3D-Bühne.
- **Arbeiten/Preise/Prozess:** „Featured Work“ als 2-Spalten-Raster großer Karten mit Disziplin-Tags. „Our approach“ als Link. Keine Preise.
- **Mobil:** Dieselbe 3D-Szene im Hochformat, Headline oben, „SCROLL TO EXPLORE“ unten. Die Seite wirkt mobil vollwertig.

## 4. Igloo Inc.

![Desktop](tessaro/igloo-desktop.jpg)
[Ganzseitig (Scroll-Sequenz)](tessaro/igloo-full.jpg) · [Mobil](tessaro/igloo-mobile.jpg)

- **URL:** https://www.igloo.inc
- **Auszeichnung:** Awwwards Site of the Year 2024 und Developer Site of the Year 2024.
- **Hinweis:** Das ist kein Design-Studio, sondern die Website eines Unternehmens (Mutterfirma von Pudgy Penguins). Wer sie gebaut hat, habe ich nicht geprüft. Aufgenommen, weil sie auf der Kandidatenliste stand und thematisch am nächsten an Tessaro liegt: Steine, Fugen, Licht.
- **Bildsprache:** Monochromes Blaugrau, Nebel, Schneelandschaft. Ein Iglu aus einzelnen Blöcken mit rauer Schnee- und Eis-Oberfläche. **Licht dringt aus den Fugen zwischen den Blöcken.** Dazu Draht-Netze und Partikel als Konstruktionslinien.
- **Typografie:** Keine per CSS geladenen Webfonts erkennbar (`document.fonts` leer). Auf dem Handy sieht man Text als kleine pixelige Blöcke, die sich auflösen. Vermutung: Der Text wird im Canvas oder als Scramble-Animation gerendert.
- **Motion und Technik:** three.js, GSAP mit ScrollTrigger, Draco-Geometrien (`igloo.drc`, `igloo_cage.drc`, `igloo_outline.drc`, `mountain.drc`, `intro_particles.drc`), postprocessing. Der erste Bildschirm ist nur Nebel. Der Scroll baut die Szene auf: Lichtpunkt, dann Kuppel-Wireframe, Drahtnetz, Blöcke und zuletzt Terrain (gut zu sehen in der Sequenz).
- **Signature-Moment:** Das Bauwerk entsteht Stein für Stein durch Scrollen.
- **Seitenübergang:** Nicht getestet. Die Seite hatte im Headless-Browser keine anklickbaren internen Links im ersten Bildschirm.
- **Warum es teuer wirkt:** Eine einzige, extrem gut ausgeleuchtete Materialwelt, völlig ohne UI-Lärm. Das Tempo wird ganz dem Nutzer überlassen.
- **Arbeiten/Preise/Prozess:** Entfällt, da Unternehmensseite.
- **Mobil:** Fertige Iglu-Szene im Hochformat mit Bergen, Texte in kleinen Blöcken an den Rändern.

## 5. Immersive Garden

![Desktop](tessaro/immersive-desktop.jpg)
[Ganzseitig (Scroll-Sequenz)](tessaro/immersive-full.jpg) · [Mobil](tessaro/immersive-mobile.jpg)

- **URL:** https://immersive-g.com
- **Auszeichnung:** Awwwards SOTD (07.01.2025), Site of the Month Januar 2025, Developer Award. Studio of the Year 2024.
- **Bildsprache:** Helles Grau-Weiß, ein **Gips- bzw. Stuck-Relief** (Vögel, Blüten, Zweige) mit weichem Streiflicht, aus dem Texte und Projekte auftauchen. Projektbilder (Louis Vuitton, Cartier, Dior) sind farbig, wirken aber in der grauen Reliefwelt fast wie Fenster.
- **Typografie:** Eine schmale, klassische Antiqua („PSTimes“) in moderater Größe, dazu Helvetica Neue für UI. Die Wortmarke ist in Versalien gesperrt, mit Monogramm-Wappen. Approach-Text in grauen Abstufungen, die beim Scrollen dunkler werden (Vermutung: wortweises Einfärben).
- **Motion und Technik:** GSAP mit ScrollTrigger und SplitText, Lenis, Lottie, Draco und postprocessing (three.js nur schwach signiert). „Click to enable sound“ als optionale Klangebene. Der Loader zählt bis 100, der Einstieg ist sehr langsam: Die Reliefs „wachsen“ erst nach etlichen Scroll-Schritten ins Bild.
- **Signature-Moment:** Das Relief als lebendige Oberfläche. Licht und Tiefe geben einer flachen grauen Fläche Materialität.
- **Seitenübergang:** Nach dem Klick auf „/projects/“ blieb der Loader im Headless-Browser stehen. Nicht beurteilbar.
- **Warum es teuer wirkt:** Zurückhaltung: Antiqua, Grau, Stille, optionaler Ton. Luxuskunden zeigen sich über Sätze („Explore our collaboration with Louis Vuitton…“) statt über Logo-Wände.
- **Arbeiten/Preise/Prozess:** Projekte als einzelne erzählende Sätze mit Bild. „See all projects“ unten links dauerhaft sichtbar. Keine Preise.
- **Mobil:** Das Relief füllt den Hintergrund, Wortmarke und Claim in der Mitte, „See all projects“ und Sound-Schalter „Off“ unten. Wirkt eigenständig gestaltet.

## 6. Obys

![Desktop](tessaro/obys-desktop.jpg)
[Ganzseitig (Scroll-Sequenz)](tessaro/obys-full.jpg) · [Mobil](tessaro/obys-mobile.jpg)

- **URL:** https://obys.agency
- **Auszeichnung:** Awwwards SOTD am 04.05.2026 (Score 7,46) mit Developer Award (7,98).
- **Bildsprache:** Eine endlose vertikale Säule aus Projektbildern im Zentrum, fast alle entsättigt grau. Das Bild in einer schwarzen „Klammer“-Form in der Mitte wird farbig (z. B. „Source Unknown“ in Rotbraun). Motive: Skulptur, Architektur, Papier, Mode.
- **Typografie:** Eigene „Obys“-Schrift, Logo riesig oben links. Sonst sehr klein gesetzter Grotesk-Text, Projektliste links in Grauabstufung, aktives Projekt schwarz. Kategorien und Leistungen auf derselben Linie wie die Klammer.
- **Motion und Technik:** Ein einziges eigenes JS-Bundle mit WebGL/GLSL, keine bekannte Bibliothek erkennbar. Eigener Wheel-Scroll (Dokumenthöhe = Fensterhöhe). Ansichtsumschalter „Vertical, Horizontal, Grid“. Uhrzeit „CET 7:42 PM“ im Header.
- **Signature-Moment:** Die Klammer als fester Sucher, durch den die Arbeiten laufen. Die Liste ist zugleich Index und Navigation.
- **Seitenübergang:** Das gewählte Projektbild wächst aus der Säule zum Hero der Projektseite (Shared-Element-Übergang), die Klammer bleibt kurz stehen.
- **Warum es teuer wirkt:** Disziplin. Die Arbeiten sind das einzige Bildmaterial, alles in Graustufen, ein einziges Farbereignis.
- **Arbeiten/Preise/Prozess:** Arbeiten sind die Startseite: 19 Projekte mit Nummer, Branche und Leistung. Prozess nur als ein Satz („Each project becomes a case study…“). Keine Preise.
- **Mobil:** Gleiches Prinzip, die Säule füllt die Breite, die Klammer bleibt in der Mitte.

## 7. Aristide Benoist

![Desktop](tessaro/aristide-desktop.jpg)
[Ganzseitig (Scroll-Sequenz)](tessaro/aristide-full.jpg) · [Mobil](tessaro/aristide-mobile.jpg)

- **URL:** https://aristidebenoist.com
- **Auszeichnung:** Awwwards Independent of the Year 2023. Seine Portfolio-Versionen waren u. a. SOTD (11.10.2017) und Site of the Month (Juni 2021). Laut About-Seite insgesamt 38 SOTD, 5 SOTM, 33 Developer Awards, 31 FWA of the Day. Ob die aktuelle Version selbst ausgezeichnet ist, habe ich nicht geprüft.
- **Bildsprache:** Anthrazit (#161616-artig). Projekte erscheinen als Reihe schmaler senkrechter Bildstreifen, entsättigt; ein Streifen wird farbig (Vermutung: beim Hover bzw. in Fokusposition). Dazu Mode-, Film- und Landschaftsfotos.
- **Typografie:** Eine extrem schmale, hohe Versal-Grotesk („TNY“) in Salbeigrau für Logo und Riesenzeichen. Sonst winzige Versal-Labels. Auf Mobil und About eine Zeichenfolge („ESY68 33098L“), die sich beim Laden aus zerhackten Glyphen zusammensetzt (Scramble).
- **Motion und Technik:** Ein einziges eigenes JS-Bundle mit WebGL, keine bekannte Bibliothek erkennbar. Der vertikale Scroll schiebt den Streifen horizontal. Oben eine Strichskala als Fortschrittsanzeige.
- **Signature-Moment:** Der Bildstreifen-„Kamm“, der beim Scrollen durch die Fläche gleitet.
- **Seitenübergang:** About legt sich als Overlay mit Glyph-Glitch über die Seite und zeigt Kunden- und Award-Tabellen.
- **Warum es teuer wirkt:** Eine einzige Bewegungsidee, präzise umgesetzt, viel leere Fläche. Statusangabe „Available Dec. 2026“ statt Verkaufssprache.
- **Arbeiten/Preise/Prozess:** Projekte mit Datum, Typ, Rolle, Kunde (z. B. MGM Studios). Kundenliste A–Z, Award-Zähler. Keine Preise.
- **Mobil:** Bewusst reduziert: „Visit on a desktop for a full portfolio“, nur Typo, Bio und Kontakt.

## 8. Exo Ape

![Desktop](tessaro/exoape-desktop.jpg)
[Ganzseitig](tessaro/exoape-full.jpg) · [Mobil](tessaro/exoape-mobile.jpg)

- **URL:** https://www.exoape.com
- **Auszeichnung:** Awwwards SOTD (23.05.2022) und Site of the Month Mai 2022. Laut Codrops-Artikel (02/2026) erhielt die v2 mehrere SOTD bei Awwwards, FWA und im GSAP-Showcase. Welche Version gerade online ist, habe ich nicht eindeutig geprüft.
- **Bildsprache:** Fotografie statt 3D: Venedig zur blauen Stunde (Kuppel, Lagune), warm beleuchtete Architektur und Interieurs, Porträts. Farbgradierung kühles Blau mit warmen Lichtinseln.
- **Typografie:** Lausanne in drei Schnitten (300/400/500). Riesige Headline „Digital / Design / Experience“ in Weiß über das Foto gelegt, Zeilen versetzt einlaufend. Die Logo-Wortmarke mischt Grotesk und Kursiv-Antiqua.
- **Motion und Technik:** GSAP, ScrollTrigger, SplitText. Eigenes Cursor-Element (DOM-Klasse mit „cursor“), runder „Scroll“-Button. „Play Reel“ als Titelpaar, das ein Video in der Mitte aufzieht. Arbeiten sind versetzt angeordnet und laufen mit Parallax ein (Vermutung zur Parallax).
- **Signature-Moment:** Der Fotohero mit wachsender Riesentypografie, die beim Scrollen ins nächste Bild übergeht.
- **Seitenübergang:** Eine diagonal angeschnittene Fläche schiebt das neue Bild über die alte Seite. Ziel ist ein Vollbild-Slider („Fluid Glass – Bespoke Glass Systems“, Zähler 01/14).
- **Warum es teuer wirkt:** Teure Fotografie mit echtem Licht und echten Orten. Ruhige, große Typo und konsequent weiche Easing-Bewegung.
- **Arbeiten/Preise/Prozess:** Featured Projects locker versetzt, „Browse all work“, „In the media“-Sektion, „Our Story“. Keine Preise.
- **Mobil:** Eigenes Hochformatfoto (Terrasse mit Kuppel), Headline groß unten links, Scroll-Pfeil. Gut adaptiert.

## 9. 14islands

![Desktop](tessaro/14islands-desktop.jpg)
[Ganzseitig (Scroll-Sequenz)](tessaro/14islands-full.jpg) · [Mobil](tessaro/14islands-mobile.jpg)

- **URL:** https://www.14islands.com
- **Auszeichnung:** Awwwards SOTD (29.06.2020) und Developer Award, für eine frühere Version. Mehrere Kundenprojekte sind ausgezeichnet (z. B. Cartier Yearbook, Blobmixer).
- **Bildsprache:** Helles Hellgrau. Ein Video-Hero mit weich ausgefransten, „aquarellierten“ Kanten. Arbeiten zeigen editoriale Fotografie mit Licht und Material (Stein, Stoff, Tageslicht) und gerenderte Geräte.
- **Typografie:** Aften Screen für Headlines (freundlich, leicht humanistisch), Benton Sans für Labels. Beim Laden wirkt die Hero-Headline wellig verzerrt (WebGL-Text oder Shader auf Text, Vermutung) und beruhigt sich dann.
- **Motion und Technik:** Next.js, Lenis, three.js mit React Three Fiber und r3f-scroll-rig (DOM-synchronisiertes WebGL), framer-motion, Sanity als CMS.
- **Signature-Moment:** Bilder und Video im Raster sind als WebGL-Flächen eingebunden, die beim Scrollen weich verformt einlaufen (Vermutung aus scroll-rig und Ladeverhalten).
- **Seitenübergang:** Schwarzblende; danach erscheint der neue Inhalt mit unscharfen Bildern, die scharf werden.
- **Warum es teuer wirkt:** Sehr gute Projektfotografie im einheitlichen Raster. Typografisch leise.
- **Arbeiten/Preise/Prozess:** Großes 2-Spalten-Raster (Kunde – Branche), danach eine lange Textliste weiterer Kunden. Services als eigene Seite. Keine Preise.
- **Mobil:** Headline unten, darüber ein 3×n-Raster kleiner Projektbilder als Collage.

## 10. Rauno Freiberg

![Desktop](tessaro/rauno-desktop.jpg)
[Ganzseitig (Scroll-Sequenz)](tessaro/rauno-full.jpg) · [Mobil](tessaro/rauno-mobile.jpg)

- **URL:** https://rauno.me
- **Auszeichnung:** Awwwards Honorable Mention (01.09.2025, „Portfolio 2025“) und Website Design Awards SOTD (05.01.2026, 9,1/10). Das ist die schwächste Auszeichnungsstufe in dieser Liste; aufgenommen wegen der Typografie.
- **Bildsprache:** Keine Fotos auf der Startseite. Weiße Karten auf Hellgrau, ein gelber und ein oranger Vollkreis, ein blauer Pixel-Handcursor, handschriftliche „Field Notes“ in Rot.
- **Typografie:** Eine Grotesk (intern „X“ benannt), riesig. Die Bio steht als eingerückter Flattersatz, Kapitelwörter („DD“, „Craft“, „Projects“) sind so groß, dass sie an den Kartenkanten abgeschnitten werden. Zum Schluss ein Manifest aus kurzen Imperativen auf Gelb.
- **Motion und Technik:** Next.js, framer-motion. Horizontales Scrollen durch die Kartenstrecke, oben eine Minimap aus Strichen mit Rahmen für den aktuellen Bereich. Fadenkreuz als Cursor-Markierung.
- **Signature-Moment:** Die Minimap plus Riesenwörter, die als Kapitelmarken zwischen den Karten durchlaufen.
- **Seitenübergang:** /craft: Ein Raster von Karten, deren unscharfe Platzhalter nacheinander scharfe Bilder und Videos werden (Blur-up).
- **Warum es teuer wirkt:** Interaktionsdetails (Rauno ist Design Engineer bei Vercel). Die Seite ist sparsam, aber jedes Element reagiert präzise.
- **Arbeiten/Preise/Prozess:** Projekte und Experimente als Karten mit Monat und Jahr. Keine Preise, kein Prozess, nur Haltung („Make it fast. Make it beautiful…“).
- **Mobil:** Nur die Bio-Karte mittig mit dem gelben Kreis, Minimap oben.

---

## Querschnitt (Beobachtungen)

- **Preise** nennt keine der 10 Seiten. **Prozess** steht höchstens als ein Satz oder als eigene Seite („Our approach“, Services). Verkauft wird über Arbeiten, Kunden und Haltung.
- **Arbeiten:** Drei Muster: (a) reine Namensliste (Locomotive, Obys, 14islands-Ende), (b) wenige große Karten mit Tags (basement, Lusion, 14islands), (c) erzählende Einzelsätze (Immersive Garden).
- **Technik:** Bei Studios mit 3D-Fokus dominiert three.js (Locomotive, basement, Lusion, Igloo, 14islands), dazu GSAP+ScrollTrigger, Lenis und Draco-komprimierte Modelle. Obys und Aristide setzen auf eigene, kleine WebGL-Bundles ohne Frameworks.
- **Loader:** 4 von 10 zeigen einen deutlichen Lade- oder Intro-Zustand (Lusion und Immersive Garden mit Zähler bis 100, Igloo mit Nebel-Intro, basement mit Wireframe-Aufbau). Bei Lusion und Immersive Garden dauert der Weg bis zum ersten Inhalt im Headless-Browser deutlich über 20 s.
- **Mobil:** Die besten Seiten liefern ein eigenes Hochformat-Motiv (Locomotive, basement, Exo Ape, Immersive). Aristide verweist bewusst auf den Desktop.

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

## Quellen zu Auszeichnungen

- Awwwards SOTY 2024 (Igloo Inc): https://www.awwwards.com/annual-awards-2024/site-of-the-year
- Awwwards SOTY 2023 (Lusion v3): https://awwwards.com/annual-awards-2023/site-of-the-year
- Awwwards Studio of the Year 2024 (Immersive Garden): https://www.awwwards.com/annual-awards-2024/studio-of-the-year · Website: https://www.awwwards.com/sites/immersive-garden-website
- Locomotive SOTM Juni 2019: https://awwwards.com/locomotive-by-locomotive-wins-site-of-the-month-june-a-case-study.html · Agency of the Year: https://www.awwwards.com/annual-awards-2020, https://www.awwwards.com/annual-awards-2022/
- basement.studio 2025 (laut eigener Services-Seite): https://basement.studio/services
- Obys SOTD 2026: https://www.awwwards.com/sites/obys-2
- Aristide Benoist: https://www.awwwards.com/sites/aristide-benoist-portfolio · https://awwwards.com/aristide-benoist-portfolio-2021-wins-site-of-the-month-june-2021.html · https://awwwards.com/annual-awards-2023/independent-of-the-year
- Exo Ape: https://www.awwwards.com/sites/exo-ape · https://awwwards.com/exo-ape-wins-site-of-the-month-may-2022.html · https://tympanus.net/codrops/2026/02/09/exo-ape-crafting-unforgettable-digital-journeys/
- 14islands: https://www.awwwards.com/sites/14islands
- Rauno Freiberg: https://www.awwwards.com/sites/portfolio-2025 · https://websitedesignawards.com/site/rauno-freiberg
