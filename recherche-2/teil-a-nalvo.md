# Recherche Teil A – Referenzseiten für Nalvo

Stand: 15.12.2026. Screenshots mit Playwright (Chromium headless, deviceScaleFactor 1): erster Bildschirm 1440×900, ganzseitig 1440 breit (höchstens 8000 px), Handy 390×844. Alle Bilder liegen in `nalvo/`.

**Zur Methode:**
- Die Auszeichnungen habe ich auf den Awwwards-Projektseiten geprüft (über WebFetch, weil Awwwards direkte Abrufe mit Cloudflare blockt).
- Technik und Motion stammen aus zwei Quellen: aus dem, was im Browser geladen wurde (Skripte, Fonts, globale Objekte wie `gsap`, `ScrollTrigger`, `barba`, `swup`, Lenis-Klassen am `<html>`), und aus Vergleichen von Bildern, die ich beim Scrollen gemacht habe. Hover und Cursor konnte ich headless nicht wirklich ansehen. Alles dazu ist als **Vermutung** markiert.
- Bei Seiten mit Scroll-Hijacking oder Pinning (Realevate, Likova, Belgrade Arbor, ERA) zeigt ein normaler Ganzseiten-Screenshot nur Leerflächen. Für diese Seiten ist die „full“-Datei deshalb eine Folge von 8–9 Bildschirmen, die beim echten Scrollen aufgenommen und untereinandergesetzt wurden. Wiederholungen darin zeigen also den Scroll-Ablauf und nicht das Layout.

**Nicht verwendbar (geprüft und verworfen):**
- Heron AI (SOTD 12.10.2026): Cloudflare-Bot-Schutz
- Cleo AI (SOTD 23.05.2026): headless nur Fehler 500
- Cyera AI Guardian (SOTD 11.11.2026, Active Theory): „Browser not supported“, weil WebGL headless fehlt
- Gather AI und Ethiack: gingen nicht in die Auswahl (thematisch zu weit weg oder Cookie-Wand)

**Zu den Voice-KI-Seiten:** Für ElevenLabs, Hume und Sesame habe ich **keine Awwwards-, FWA- oder CSSDA-Auszeichnung der Website selbst** gefunden. Sie sind trotzdem dabei, weil sie die direkte Branche (Voice-KI) abdecken und gestalterisch klar auf diesem Niveau liegen. Die Einstufung steht jeweils dabei.

---

## 1. Cerebrium – Echtzeit-KI-Infrastruktur (Voice Agents)

![Desktop](nalvo/cerebrium-desktop.jpg)
[Ganzseitig](nalvo/cerebrium-full.jpg) · [Handy](nalvo/cerebrium-mobile.jpg)

- **URL:** https://cerebrium.ai/
- **Auszeichnung:** Awwwards Site of the Day am 10.09.2026 (7,39/10), dazu Developer Award (7,5; Animation 8,2). Team um Louis Paquet / KOKI-KIKO / Domaine Public. Awwwards nennt als Tags GSAP, Three.js und Cinema 4D.
- **Bildsprache:**
  - Hero: ein gerendertes 3D-Objekt aus magenta-violetten Bändern (C4D-Look), über dessen Kante ein weißer Lichtreflex läuft. Im Standbild ist dieser Reflex mitten in der Bewegung eingefroren.
  - Der Hintergrund ist fast schwarz und hat ein feines Rauschen/Korn mit wenigen leuchtenden Partikeln.
  - Weiter unten wird die Seite hell (Weiß bzw. sehr helles Blaugrau). Dort zeigen Produktkarten echte UI: Kaltstart-Balken, Weltkarte mit GPU-Regionen, Terminal, Linienchart.
  - Farbgradierung: Tiefblau (#172B76) und Magenta (#902177), Pink als Akzent.
- **Typografie:**
  - H1 in ABC Favorit, Light 300, ca. 86 px, Laufweite −2,5 %. Ein Wort ist pink eingefärbt.
  - Fließtext in Suisse Int’l. Navigation, Buttons und Labels durchgehend in Suisse Int’l Mono, Versalien, 14 px.
  - Der Kontrast zwischen leichter, großer Grotesk und kleiner Mono-Schrift erzeugt den „Ingenieur-Luxus“.
- **Motion:**
  - Im Netzwerk gefunden: GSAP, Lenis (Smooth Scroll), Swup (Seitenübergänge ohne Neuladen), Lottie, ein `<canvas>` (WebGL, vermutlich das Band-Objekt).
  - Die „Why Cerebrium“-Sektion ist gepinnt: Links steht eine Liste, deren aktiver Punkt hervorgehoben wird, rechts laufen die Karten durch. Das ist aus dem Ganzseiten-Bild abgeleitet.
  - Pinke Quadrate, die wie ein Pixel-Raster erscheinen, verbinden die Sektionen.
  - Ein eigener Cursor ist als Vermutung markiert (`cursor`-Klasse im DOM).
- **Signature-Moment:** Das leuchtende 3D-Band im Hero. Der Lichtreflex wandert vermutlich in einer Schleife über das Band.
- **Seitenübergänge:** Swup ist geladen, also gibt es weiche Übergänge zwischen Unterseiten. Gesehen habe ich sie nicht.
- **Was es teuer macht:**
  - Ein einziges, wirklich gut gerendertes Objekt statt vieler Effekte.
  - Konsequent eine Mono-Schrift für alles Technische.
  - Der Wechsel von dunklem Hero zu hellen, sachlichen Produktflächen.
  - Echte Produktdaten (Sekundenwerte, Regionen) statt Floskeln.
- **Risiken:** Pink auf Schwarz wirkt schnell „Gaming“. Die Mono-Versalien in der Navigation sind für Nicht-Techniker schwerer lesbar. Der Akamai-Banner oben stört die Komposition.

## 2. ElevenLabs – Voice-KI-Plattform

![Desktop](nalvo/elevenlabs-desktop.jpg)
[Ganzseitig](nalvo/elevenlabs-full.jpg) · [Handy](nalvo/elevenlabs-mobile.jpg)

- **URL:** https://elevenlabs.io/
- **Auszeichnung:** Keine Website-Auszeichnung gefunden. Das Produkt ElevenAgents ist Webby-Winner 2026 („Best Use of AI Voice & Conversational Interface“), das ist ein Produkt-Award und kein Design-Award. Ich stufe die Seite als Branchen-Benchmark auf hohem Niveau ein.
- **Bildsprache:**
  - Das Zentrum bilden „Stimm-Orbs“: unscharfe, körnige Farbkugeln, jede Stimme hat eine eigene Farbe (Orange, Violett, Braun, Opal). Darin sitzt ein Play-Button.
  - Weiter unten stehen große Bildkacheln mit weichen Verläufen (Orange, Blau, Nebel) und Fotos realer Partner.
  - Sehr helles, warmes Off-White (#FDFCFC), keine harten Schatten.
- **Typografie:**
  - H1 in Waldenburg Light 300, nur 44 px, also bewusst klein und ruhig.
  - Fließtext in Inter 15–18 px, Code in Geist Mono.
  - Der Luxus entsteht über Weißraum und nicht über Größe.
- **Motion:**
  - Ein horizontales Karussell der Orbs mit Fokus-Skalierung: Die mittlere Kugel ist größer, die Ränder sind blass.
  - Tabs (Creative/Agents/API) wechseln den Inhalt.
  - 3 `<canvas>` (vermutlich animierte Orbs oder Shader).
  - Weder GSAP noch Lenis gefunden. Die Seite wirkt eher wie eine Produkt-UI mit Mikroanimationen als wie inszeniertes Scrollen.
- **Signature-Moment:** Man klickt auf einen Orb und hört die Stimme. Der Hörbeweis steht direkt im ersten Bildschirm. Die Abspielfunktion habe ich nicht getestet.
- **Seitenübergänge:** Nicht erkennbar (Next.js, normale Navigation).
- **Was es teuer macht:**
  - Die Stimme bekommt eine visuelle Gestalt, also ein abstraktes, aber eigenes Bildsystem für etwas Unsichtbares.
  - Echte Produktscreens im Abschnitt „Two platforms“.
  - Sehr disziplinierte Raster und Abstände.
- **Risiken:** Die Seite ist sehr lang und dicht (Logo-Wand, viele Kacheln). Promo-Banner oben. Wenig Emotion jenseits der Orbs. Die Orbs selbst sind inzwischen ein verbreitetes Muster in der Voice-KI.

## 3. Hume AI – Voice-KI mit Emotionsmessung

![Desktop](nalvo/hume-desktop.jpg)
[Ganzseitig](nalvo/hume-full.jpg) · [Handy](nalvo/hume-mobile.jpg)

- **URL:** https://www.hume.ai/
- **Auszeichnung:** Für die Website selbst nichts gefunden. Ein früheres Hume-Projekt („The Emotional Sound Experience“ mit Hello Monday/DEPT) war 2022 bei den Webbys People’s Voice. Ich stufe die Seite als Branchen-Benchmark ein (Serif-Editorial-Ansatz).
- **Bildsprache:**
  - Dunkler Hero (#1B1918-artiges Anthrazit) mit einer Pixel- bzw. Punktraster-Weltkarte. Darin sitzen kreisförmige „Fokuslinsen“ mit Labels wie „TRIUMPH“, die vermutlich animiert sind.
  - Darunter Produkt-UI als Tabelle: Frage → Antwort-Chips in Pastell (Frustration, Spanish, Yes/No).
  - Im weiteren Verlauf warme Fotos von Menschen am Telefon, über die UI-Chips gelegt sind („Tone: Warm“, „Expression“, „Context“).
- **Typografie:**
  - H1 in Martina Plantijn (Serif) Light, 58 px, Laufweite −1 px, zentriert.
  - UI in Inter, Labels in PP Fraktion Mono.
  - Die Serife gibt der KI ein wissenschaftlich-humanistisches Gesicht.
- **Motion:**
  - Die H1 ist per Buchstaben gesplittet. Das DOM zeigt jeden Buchstaben einzeln, also gibt es eine Buchstaben-Reveal-Animation.
  - 4 `<canvas>` (Pixelkarte, Waveform). Ein eigener Cursor ist als Vermutung markiert.
  - GSAP habe ich nicht nachweisen können.
- **Signature-Moment:** Das Foto eines Menschen am Telefon mit live eingeblendeten Analyse-Chips. So wird sichtbar, was die KI „hört“.
- **Seitenübergänge:** Nicht erkennbar.
- **Was es teuer macht:** Die Serife ist in der KI-Branche ungewöhnlich. Dazu Daten in Pastell auf ruhigem Grund, echte Fotos mit warmer, leicht gelblicher Lichtstimmung und sehr saubere Karten mit dünnen Linien.
- **Risiken:** Cookie- und Privacy-Overlay im ersten Bildschirm. Hero-Text und Produktvorschau konkurrieren miteinander. Die Pixelkarte ist eher Dekor als Aussage.

## 4. Aspen Search – Boutique Executive Search (Premium-Dienstleistung)

![Desktop](nalvo/aspen-desktop.jpg)
[Ganzseitig](nalvo/aspen-full.jpg) · [Handy](nalvo/aspen-mobile.jpg)

- **URL:** https://www.aspensearch.com/
- **Auszeichnung:** Awwwards Site of the Day am 15.09.2026 (7,48/10), Dev Award 7,32 (Accessibility 7,4). Laut Awwwards von Edoardo Lunardi, Elliott Mangham und Louis Saville, gebaut mit Three.js, Next.js und Sanity.
- **Bildsprache:**
  - Keine Fotos im Hero. Großflächige Halbton- bzw. Punktraster-Flächen, in denen sich eine Form abzeichnet (Logo-Ausschnitt, später Porträts).
  - Ein striktes Kachelraster mit sichtbaren 1-px-Linien.
  - Farben: Weiß, Anthrazit (#232323), Hellgrau und ein einziges Mintgrün als Akzent. Liniengrafiken (Kugeln, Torus) für die Fachbereiche.
- **Typografie:**
  - H1 „Aspen“ in Suisse Int’l 450, ca. 180 px, Laufweite −4 %.
  - Riesige Versalien-Statements („PLACING WINNERS.“, „CONNECTING TOP-TIER TALENT“) neben 14-px-Mono-Labels (Suisse Int’l Mono).
  - Dazu eine Live-Uhrzeit „10:47 AM LA“ im Header.
- **Motion:**
  - Lenis ist aktiv und es gibt 2 `<canvas>`. Vermutlich reagieren die Halbton-Bilder auf Maus und Scroll.
  - Awwwards nennt als Elemente Theme-Toggle (Hell/Dunkel), Intro, Konfetti und Karussell mit Modal.
  - Die Testimonials laufen als Slider mit Pfeilen.
- **Signature-Moment:** Das Halbton-Raster, das sich zu Bildern verdichtet. Das ist ein grafischer Code für „wir finden das Signal im Rauschen“.
- **Seitenübergänge:** Es ist eine Single-Page-Seite, also keine Übergänge.
- **Was es teuer macht:**
  - Selbstbewusste, sehr große Typografie und harte Zahlen ($1M–5M, 500+, 19+) in Farbblöcken.
  - Ein Raster, das wie ein gedrucktes Editorial wirkt.
  - Kaum Farbe, dafür eine einzige mutige Akzentfarbe.
  - Sehr wenig Text pro Kachel.
- **Risiken:** Halbton-Flächen sind auf Handys schwer lesbar und treiben eventuell den Akku hoch. Die Optik ist sehr „US-Tech-Recruiting“. Ohne Fotos fehlt Wärme.

## 5. Realevate – Immobilien-Investmentagentur

![Desktop](nalvo/realevate-desktop.jpg)
[Ganzseitig, Scroll-Folge](nalvo/realevate-full.jpg) · [Handy](nalvo/realevate-mobile.jpg)

- **URL:** https://realevate.agency/
- **Auszeichnung:** Awwwards Site of the Day am 27.09.2026 (7,22/10), Dev Award 7,27. Von Or Halevi mit MAKETHECUT. Tags: GSAP, Node.js, Fullscreen, Microinteractions.
- **Bildsprache:**
  - Viel Weiß und Navy (#1F2B5E).
  - Im Zentrum ein kleines quadratisches Bildfenster (Balkon mit Meerblick) über einer endlos laufenden Wortmarke „Elevating Life“.
  - Danach vier hohe Kategorie-Karten in satten Volltonfarben (Navy, Waldgrün, Aubergine, Schwarz) mit vertikalem Titel und Foto-Fuß.
  - Die Bilder wirken teils KI-generiert bzw. Stock (Vermutung: Balkonszene).
- **Typografie:**
  - Monument Extended für Logo und Labels in Versalien mit weiter Laufweite. Google Sans für Text.
  - Roslindale Display ist geladen, gesehen habe ich sie nicht.
  - Die Laufschrift ist riesig (ca. 220 px).
- **Motion:**
  - GSAP, ScrollTrigger und SplitText sind nachgewiesen.
  - **Endlos-Scroll-Schleife:** Beim Weiterscrollen wechseln Hero und Kategorie-Karten im Kreis (in der Scroll-Folge sichtbar).
  - Die Laufschrift bewegt sich horizontal, das Bildfenster bleibt fest.
  - Laut Awwwards gibt es Seitenübergänge und einen Loader.
- **Signature-Moment:** Das feste Bildfenster, durch das die Laufschrift läuft. Es wirkt wie ein Guckloch in die Immobilie.
- **Seitenübergänge:** Laut Awwwards „scroll-to-next-page“ und animierte Link-Übergänge. Nicht selbst durchgeklickt.
- **Was es teuer macht:** Extrem reduzierte Startseite mit genau einem Angebot („Starting from 100,000 €“), Volltonkarten wie Buchrücken und ein klarer Markenname in Breitschrift.
- **Risiken:** Endlos-Scroll und Hijacking widersprechen der Erwartung. Auf dem Handy erscheint „Please rotate your device“ im DOM, Querformat wird also nicht unterstützt. Wenig Inhalt und niedrige Usability-Note (6,88).

## 6. Casa Momo – Boutique-Apartments in Graz

![Desktop](nalvo/casamomo-desktop.jpg)
[Ganzseitig](nalvo/casamomo-full.jpg) · [Handy](nalvo/casamomo-mobile.jpg)

- **URL:** https://www.casamomo.at/
- **Auszeichnung:** Awwwards Site of the Day am 02.12.2026 (7,61/10), nominiert für die Business & Services Honors. Von Lucas Roßmann, gebaut in Framer. Die Seite ist aus dem deutschsprachigen Raum.
- **Bildsprache:**
  - Hero-Video in Nachtstimmung: warmes Lampenlicht, Pflanzenschatten an der Wand, Teppich-Textur. Das wirkt filmisch und dunkel.
  - Darunter ein tiefes Olivschwarz (#0E1201) mit cremefarbenem Text (#FFF0CA).
  - Die Apartment-Fotos sind warm gradiert (Holz, Terrakotta, Petrol), mit Tageslicht und echten Interieurs, keine Renderings.
  - Zum Schluss ein Gastgeber-Porträt („Hi, I’m Moritz“).
- **Typografie:**
  - „CASA“ und „MOMO“ in EL PACRE (Display-Serif mit Charakter), 180 px, diagonal in die Ecken gesetzt.
  - Lay Grotesk für Text und Navigation, 72 px für Sektionstitel.
  - Ein Manifest-Absatz ist rechtsbündig mit Einzug gesetzt.
- **Motion:**
  - Lenis (Smooth Scroll) und Framer-Animationen.
  - Die Hero-Ecken-Typo bleibt vermutlich stehen, während das Video weiterläuft.
  - Parallax laut Awwwards-Tags.
  - Kein GSAP, also bewusst ruhig.
- **Signature-Moment:** Das Hero-Video mit der Schreibtischlampe. Es zeigt Atmosphäre statt Grundriss, man spürt „Ankommen“.
- **Seitenübergänge:** Nicht erkennbar (Framer-Standard).
- **Was es teuer macht:** Echte, gut gegradete Fotografie, warme Farbwelt und wenig Text. Eine einzige Display-Schrift setzt die Markenstimme. Der persönliche Gastgeber am Ende macht die Seite menschlich.
- **Risiken:** Dunkler Hero mit cremefarbener Schrift über einem bewegten Video, an hellen Stellen leidet der Kontrast. Das H1 ist versteckt (16 px, nur für SEO). Die Seite ist auf Englisch, obwohl der Betrieb in Graz sitzt.

## 7. ERA Residence – Mediterrane Residenzen, Estepona

![Desktop](nalvo/era-desktop.jpg)
[Ganzseitig, Scroll-Folge](nalvo/era-full.jpg) · [Handy](nalvo/era-mobile.jpg)

- **URL:** https://www.era-residence.com/
- **Auszeichnung:** Awwwards Site of the Day am 31.08.2026 (7,61/10), danach **Site of the Month August 2026**, Dev Award 7,31. Von The First The Last. Gebaut mit Webflow und GSAP.
- **Bildsprache:**
  - Intro auf tiefem Bordeaux mit einer riesigen, kaum sichtbaren Schreibschrift als Wasserzeichen und einem feinen Rahmen mit abgeschrägten Ecken.
  - Danach ein sonniges Architektur-Rendering bzw. Video (Pool, Bougainvillea, Palmen) mit kräftigem Himmelblau.
  - Später pudriges Hellblau (#B5CEDB) und freigestellte Bougainvillea-Zweige, die ins Bild ragen.
- **Typografie:**
  - Drei Schriften: Ambroise (schmale Didone-Versalien, bis 173 px), Sloop Script (Schreibschrift, 108 px, z. B. „Estepona“) und Maison Neue Extended (10 px, Versalien, Labels).
  - Dazu Text auf Kreisbahn („Three reasons to choose ERA“, „Era Residence“ als rotierendes Siegel).
- **Motion:**
  - Nachgewiesen: GSAP, ScrollTrigger, SplitText, Lenis, Barba.js (Seitenübergänge) und Lottie. Es gibt 8 Videos.
  - Beim Scrollen fährt die Kamera vom Logo-Hero in die Poolszene hinein. Das ist in der Scroll-Folge zu sehen und vermutlich scroll-gesteuertes Video.
  - Danach eine **Bogen-Maske**: Ein Torbogen in Hellblau schiebt sich über das Bild und öffnet die nächste Sektion.
  - Gepinnte Kapitel („Real-Life Location“, „Built to Stay“) mit kleinem Bild-Slider.
- **Signature-Moment:** Der Torbogen als Übergang. Er nimmt eine Architekturform der Anlage auf und macht sie zum Scroll-Element.
- **Seitenübergänge:** Barba.js ist geladen, es gibt also inszenierte Übergänge zwischen Seiten. Nicht durchgeklickt.
- **Was es teuer macht:**
  - Typografie wie bei einem Parfum- oder Hotelmagazin.
  - Ein formales Motiv (Bogen), das sich durch die Seite zieht.
  - Lange Ruhephasen (fast leerer Intro-Bildschirm) und hochwertige Renderings mit Lichtstimmung „goldene Stunde“.
- **Risiken:** Das Intro ist ein langer, fast leerer Bildschirm (in einer normalen Ganzseiten-Aufnahme bleibt dort nur Bordeaux). Das Cookie-Panel liegt dauerhaft rechts. Die 10-px-Labels sind schwer lesbar. Schreibschrift kippt schnell ins Kitschige.

## 8. Belgrade Arbor – Wohn- und Geschäftskomplex, Belgrad

![Desktop](nalvo/belgradearbor-desktop.jpg)
[Ganzseitig, Scroll-Folge](nalvo/belgradearbor-full.jpg) · [Handy](nalvo/belgradearbor-mobile.jpg)

- **URL:** https://belgradearbor.rs/en
- **Auszeichnung:** Awwwards Site of the Day am 17.10.2026 (7,22/10), Dev Award 7,33 (Animationen 8,0). Von Square43 Studio. Gebaut mit Next.js, GSAP und Three.js.
- **Bildsprache:**
  - Hero als **Bleistift-Architekturskizze** auf cremefarbenem Papier (mit Bemaßungen und Menschen), aus der die Fassade herausgeprägt ist (Relief-Effekt).
  - Beim Scrollen wird die Skizze zum fotorealistischen Rendering mit Abendhimmel.
  - Danach tiefes Waldgrün (#2E3A26) mit Blattschatten.
  - Interieur-Bilder in organisch geschnittenen Masken, die die baumartigen Fassadenöffnungen aufnehmen.
  - Akzent: Neongelb (#E7FD55) bei kleinen Labels.
- **Typografie:**
  - Editorial Old (Serif) Light 300 in 56 px für Fließtext-Statements und 151 px für den Titel.
  - Work Sans für Labels und Navigation in Versalien.
  - Die schwebende Pillen-Navigation ist zentriert (Menu, Logo, Inquire).
- **Motion:**
  - Lenis, 2 `<canvas>` (WebGL) und 7 Videos.
  - Text erscheint Wort für Wort mit Unschärfe, zu sehen an „A NEW CHAPTER IN PRESTIGIOUS LIVING“, das halb unscharf eingeblendet ist.
  - Bildmasken verschieben sich beim Scrollen gegeneinander (Parallax).
  - Laut Awwwards gibt es eine 3D-Erkundung („Explore in 3D“), ein Intro und Filter.
- **Signature-Moment:** Der Übergang von der Skizze zum gebauten Haus. Er erzählt die Idee vom Entwurf bis zur Wirklichkeit.
- **Seitenübergänge:** Laut Awwwards „Transitions“, nicht selbst geprüft.
- **Was es teuer macht:**
  - Die Masken leiten sich aus der Architektur ab, sind also eine eigene Formsprache und keine runden Ecken von der Stange.
  - Eine Serif in Light-Schnitt als Erzählstimme.
  - Eine Farbwelt aus dem Material (Papier, Laub, Messing).
- **Risiken:**
  - Lange gepinnte Strecken mit fast leeren grünen Bildschirmen (in der Scroll-Folge sichtbar), die Geduld kosten.
  - Der Awwwards-Badge klebt im Bild.
  - Der Blur-Text ist im Übergang zeitweise unlesbar.

## 9. Stellar Management – Immobilienunternehmen, New York

![Desktop](nalvo/stellar-desktop.jpg)
[Ganzseitig](nalvo/stellar-full.jpg) · [Handy](nalvo/stellar-mobile.jpg)

- **URL:** https://www.stellarmanagement.com
- **Auszeichnung:** Awwwards Honorable Mention am 30.10.2026. Von Bigly Studio, SilverCreative und anderen. Gebaut mit Nuxt.js und GSAP.
- **Bildsprache:**
  - Hero-Video mit einer Bewohnerin in Altbauwohnung, Morgenlicht und Tasse Tee, also natürliche, leicht entsättigte Wärme.
  - Danach viel Weiß, eine Luftaufnahme von Manhattan, Fassaden aus Untersicht mit Baumkronen und ein Porträt einer Bewohnerin auf der Vortreppe.
  - Kleine Fotos stehen *inline im Satz* („From historic [Bild] blocks to new developments …“).
- **Typografie:**
  - General Sans Variable 500, 81 px, Laufweite −4 %, eng gesetzt.
  - Einzelne Wörter sind in Playfair Display *Italic* hervorgehoben („find *home*“, „*historic*“, „*spaces*“, „*backyard*“).
  - Diese Mischung aus Grotesk und kursiver Serif zieht sich konsequent durch.
- **Motion:**
  - GSAP, ScrollTrigger und Lenis sind nachgewiesen. Ein eigener Cursor ist als Vermutung markiert.
  - Laut Awwwards gibt es eine horizontale Galerie, eine interaktive 3D-Karte, einen Preloader und eine Menü-Animation.
  - „Featured properties“ ist eine gepinnte Karte über einem Vollbild-Foto mit Zähler 02/03.
  - Die Kennzahlen stehen in einem 3×2-Raster mit dünnen Trennlinien.
- **Signature-Moment:** Die Bilder im Satz. Fotos werden wie Wörter behandelt, das verbindet Aussage und Beweis.
- **Seitenübergänge:** Nicht geprüft.
- **Was es teuer macht:** Echte Menschen in echten Wohnungen, die Kursiv-Akzente wie eine Stimme, Zahlen mit viel Luft und eine Karte mit Vorschau-Video direkt im Hero („The way we work“).
- **Risiken:** Große weiße Leerstrecken zwischen den Sektionen (vermutlich Scroll-Animationen, die erst im Viewport auslösen). Das Hero-Foto ist sehr „Stock-Lifestyle“. Bei Kursiv-Akzenten droht Inflation.

## 10. LIKOVA – Business-Center der Klasse A

![Desktop](nalvo/likova-desktop.jpg)
[Ganzseitig, Scroll-Folge](nalvo/likova-full.jpg) · [Handy](nalvo/likova-mobile.jpg)

- **URL:** https://likova.space
- **Auszeichnung:** Awwwards Site of the Day am 19.08.2026 (7,33/10), Dev Award 7,41 (Animationen 8,2). Von Vide Infra. Gebaut mit Three.js und WebGL.
- **Bildsprache:**
  - Ein einziges, sehr hochwertiges Architektur-Rendering zur blauen Stunde: Lamellenfassade warm beleuchtet, Himmel kühles Blau-Violett, Menschen und Autos in Bewegungsunschärfe.
  - Farbgradierung: Navy (#070B20) gegen warmes Fassadenlicht.
- **Typografie:**
  - TT Norms Pro. Wortmarke „LIKOVA“ in 143 px mit sehr weiter Laufweite.
  - Kleine Versalien-Labels in 14 px, 60 % Deckkraft.
  - Ein großes, dünn gerahmtes „A“ (Klasse A) erscheint als typografisches Siegel.
- **Motion:**
  - Three.js ist geladen, dazu 1 `<canvas>` und 4 Videos.
  - Scroll-Hijacking: Beim Scrollen fährt die Kamera vom Gebäude-Totale heran, das Gebäude wächst. Gleichzeitig schrumpft der weiße Logo-Block und wandert in den Header (Scroll-Folge).
  - Texte blenden ein und aus.
- **Signature-Moment:** Das Logo-Feld, das sich in die Navigation zurückzieht, während das Gebäude den Bildschirm übernimmt.
- **Seitenübergänge:** Nicht geprüft.
- **Was es teuer macht:** Ein Motiv in voller Qualität und langsamer Kamerafahrt statt vieler Bilder. Klare Spannung zwischen kalt und warm. Fast keine Worte.
- **Risiken:** 8 Scroll-Schritte für eine einzige Aussage. Die Cookie-Box steht dauerhaft im Bild. Ohne WebGL bleibt nur ein Standbild. Die Methode „Rendering-Kamerafahrt“ hängt an teurem 3D-Material.

### Zusatz (nicht gezählt): Sesame – Voice-KI-Assistent

[Desktop](nalvo/sesame-desktop.jpg) · [Ganzseitig](nalvo/sesame-full.jpg) · [Handy](nalvo/sesame-mobile.jpg)

- https://www.sesame.com/
- Keine Auszeichnung gefunden.
- Die Startseite besteht zurzeit nur aus einem einzigen Foto (Bewegungsunschärfe, kühles Hellblau, Fotografen-Credit „Image by Osamu Yokonami“), einem Satz, einem Button und dem Footer. Die Wortmarke steht in Serif-Versalien, der Text in ABC Diatype 16 px.
- Lehrreich als Extremform von Zurückhaltung: Eine Voice-KI zeigt keine Technik, sondern ein Gefühl (Nähe, Bewegung) und nennt den Fotografen wie in einem Magazin.
- Für Nalvo zu wenig Information, als Haltung aber interessant.

---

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
