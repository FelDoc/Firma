# Audit Design, UX und Text: Nalvo und Tessaro

Stand: 15.12.2026 · Prüfer: Design-Engineering, UX, unslop · Grundlage: `DESIGN.md`, `PROJEKT-BRIEF.md`, `PRODUCT.md`, `entwuerfe/`

## Umfang und Methode

- Alle 23 Seiten (Nalvo 11, Tessaro 12) bei 1440 und 390 px, hell und dunkel, also 92 Durchläufe. Je Durchlauf Bildschirmfotos in Schritten von 92 % der Fensterhöhe, Startseiten mit `?gl=1` und Swiftshader, damit die WebGL-Szenen laufen.
  Skripte und Fotos: `/tmp/claude-0/s/726066284380/scratchpad/audit-design/` (`shoot.js`, `flow-*.js`, `contrast.js`, `shots/`, `sheets/`, `flow/`).
- Abläufe von Hand geprüft: Terminbuchung Nalvo am Handy (Tag, Uhrzeit, Handy-Leiste, leeres Absenden, Demo-Bestätigung), Kontaktformular Tessaro am Handy (leeres Absenden, Versand), Handy-Menü, Stil-Wähler.
- Texte aus dem DOM ausgelesen und gegen `PROJEKT-BRIEF.md` und `git log -S` geprüft.

**Das funktioniert schon:** Bei keiner der 92 Ansichten scrollt die Seite seitlich, und es gibt keine Konsolenfehler. Die Formulare zeigen Fehler am Feld, in verständlichem Deutsch, und setzen den Fokus auf das erste fehlerhafte Feld.
Die Terminbuchung am Handy ist vollständig: Die Leiste „Weiter zu Ihren Angaben“ erscheint, die Demo-Bestätigung sagt offen, dass nichts gespeichert wurde.
Preise, Lieferzeiten, Paketinhalte und die Rechtsaussagen (Art. 50 KI-VO, Art. 28 DSGVO, Aufzeichnung nur mit Einwilligung, onOffice „geplant“) stimmen mit dem Brief überein.
Sie-Form ist durchgehalten, es gibt keine Ausrufezeichen und keine sichtbaren Platzhalter. Postfach, Anrufprotokoll, Ablauf und die Stil-Vorschauen tragen „Beispiel mit Musterdaten“.
Die Startseiten-Heros treffen die gewählten Welten: Nalvo kommt nah an Entwurf A heran, bei Tessaro ist der Bühnen-Teil (Entwurf C) gut umgesetzt.

Hinweis: Beim Test des Tessaro-Formulars wurde einmal die lokale `kontakt.php` (PHP 8.3 auf Port 8804) mit „Max Test“ und `max@example.com` aufgerufen. Sie meldete Erfolg. Falls auf dem Rechner ein Mailversand eingerichtet ist, ist eine Testmail rausgegangen.

---

## Hoch

**H1. Nalvo Startseite, 390 px (hell und dunkel): „Was Nalvo in Ihrem Büro übernimmt“ zerfällt.**
Das Raster der `.xp-row` bekommt eine dritte, implizite Spalte. Der Titel steht rechts in einer 160 px breiten Spalte, der Fließtext links in 170 px, mit 2 bis 4 Wörtern pro Zeile (z. B. „Was nicht / warten kann, / verbindet …“). Dieser Abschnitt ist der teuerste Bruch der Startseite.
*Lösung:* `nalvo/assets/home.css` Z. 131 die Plätze fest vergeben statt automatisch platzieren lassen:
`@media (max-width:560px){ .xp-row{grid-template-columns:minmax(0,1fr) 44px} .xp-key{grid-area:1/1/2/3} .xp-row h3{grid-area:2/1/3/2} .xp-go{grid-area:2/2/3/3} .xp-row p{grid-area:3/1/4/3} }`

**H2. Tessaro Startseite, 390 px: Der Hauptbutton liegt nicht im ersten Bildschirm.**
Der erste Bildschirm zeigt oben die Pille „Zwischen Logo und Website wechseln“, ein kleines 3D-Logo mit viel Leerraum, die H1 und 6 Zeilen Einleitung. „Erstgespräch anfragen“ beginnt erst bei etwa 840 px. Nach 5 Sekunden ist also klar, was Tessaro ist, aber nicht, was man tun soll.
*Lösung:* In `tessaro/assets/home.css` (`.hero-stage`/`.hs-scene` unter 720 px) die Bühne auf etwa 34 vh begrenzen und die Pille `.hs-toggle` unter die Szene oder als kleines Symbol in die Szenenecke setzen. Die Einleitung am Handy auf 2 Sätze kürzen (Generator `tessaro_home.py`, z. B. über eine eigene Klasse `.lead-short`).

**H3. Tessaro Leistungen, 1440 und 390 px: Dasselbe Abschnittsmuster viermal hintereinander.**
01 bis 04 sind derselbe Block im Zickzack (Foto, Ziffer, Titel, Untertitel, Satz, Häkchenliste). Danach folgen die Zusatzleistungen als Icon-Karten. Das verstößt gegen „Kein Abschnittsmuster zweimal hintereinander“ (DESIGN.md § 1) und wirkt wie eine Vorlage. Dazu sind die vier Fotos dieselben wie auf der Startseite.
*Lösung:* `.exhibits` in `tessaro/assets/pages.css` und `tessaro_pages.py` aufbrechen. Ein Beispiel: 01 groß mit Bild über die volle Breite, 02 und 03 nebeneinander als Paar, 04 Hosting als dunkle Leiste `.stage-dark`, wie auf /pakete/#pflege. Mindestens zwei neue Modellfotos (Bildquelle `werkzeuge/bilder-quelle/tessaro/`), damit die Seite nicht die Startseite wiederholt.

**H4. Nalvo, alle Seiten, 1440 px: Zwei Hauptbuttons auf demselben Bildschirm.**
Im Hero stehen der volle Teal-Knopf der Kopfzeile und „Beratungstermin buchen“ im Hero nebeneinander. Im Abschlussband passiert dasselbe mit dem Kopfzeilen-Knopf und dem Abschluss-Knopf. Tessaro löst das schon: `.header-cta.is-quiet`, solange Hero oder Abschluss im Bild sind.
*Lösung:* Dieselbe Logik in `nalvo/assets/main.js` übernehmen (IntersectionObserver auf `.hero-night` und `.closing-night`, Klasse `is-quiet` auf den Kopfzeilen-Knopf). In `nalvo/assets/style.css` eine passende Regel für den leisen Knopf im Stil von `.btn.ghost` ergänzen. Auf `/termin/` ist der Knopf schon leise, das kann so bleiben.

**H5. Nalvo Ablauf, 1440 und 390 px: Drei Abendflächen hintereinander.**
`.law-night.law-sub` (Navy mit Treppenhausfoto), danach `.closing-night` (Navy mit Straßenfoto), danach der Navy-Fuß. Zwei Foto-Bänder im selben Muster folgen direkt aufeinander. Die Seite endet als schwarzer Block, in dem die beiden Bänder nicht mehr zu trennen sind.
*Lösung:* In `nalvo_pages.py` (Ablauf) das Rechtsband im Exposé-Tag setzen (Papier, Datenblatt-Raster, Lampenfarbe nur für die Etiketten). Alternativ zwischen Rechtsband und Abschluss einen hellen Abschnitt einfügen, z. B. „Was Sie vorbereiten“ als Datenblatt, wenn das belegbar ist.

**H6. Tessaro Startseite, 1440 px: Die H1 stößt an die Einleitung.**
Die Unterlänge im „g“ von „gebaut“ steht etwa 8 px über der ersten Zeile der Einleitung, weil `line-height` 0,88 und `gap: 22px` in `.hs-copy` zusammenkommen. Das ist der erste Eindruck der Seite und wirkt gequetscht. Bei 390 px ist es ähnlich.
*Lösung:* `tessaro/assets/home.css`: `.hs-copy .mega { margin-bottom: .12em }` oder `.hs-copy { gap: clamp(28px,3vw,40px) }`.

## Mittel

**M1. Tessaro Über mich, alle Breiten: Am Platz für Felix Docter steht das Webdesign-Foto (Cutter und Lineal).**
Dasselbe Bild steht schon als Karte „Webdesign“ auf Startseite und Leistungen. An der Stelle, an der Besucher eine Person erwarten, wirkt es wie ein vergessener Platzhalter. Der Brief sieht für die Zeit ohne Foto das T-Mosaik vor.
*Lösung:* `tessaro_pages.py` `.portrait-img` durch das T-Mosaik als Modellfoto ersetzen (neu erzeugen: 9 Steine, 5 blau als T, Streiflicht) oder die 3D-Szene als Standbild verwenden. Wenn das Gründerfoto da ist, den Kommentar im Generator auflösen.

**M2. Tessaro, mehrere Seiten: Bilder mehrfach verwendet.**
Das SEO-Foto (Steinturm mit Orange) ist Karte auf Startseite und Leistungen und zugleich Hero auf /pakete/. Das Abschlussfoto (Steine auf Sockel) ist auf allen Seiten gleich und zugleich Hero auf /kontakt/. Die vier Leistungsfotos stehen auf Start- und Leistungsseite gleich. Teure Studio-Seiten wiederholen innerhalb von zwei Klicks kein Motiv.
*Lösung:* Pakete-Hero aus den drei Paketmodellen zusammensetzen (Start, Business, Premium nebeneinander auf dem Tisch). Kontakt-Hero als eigenes Motiv (z. B. Briefumschlag aus Karton auf dem Modelltisch). `closing(title, img)` in `tessaro_shell.py` je Seite ein eigenes `img` geben.

**M3. Nalvo und Tessaro, alle Unterseiten: Derselbe Abschluss mit demselben Text und Foto.**
Nalvo zeigt überall „Sprechen wir über Ihre Anrufe.“ mit derselben Straße am Abend. Bei Tessaro wechselt nur die Überschrift, Text und Bild bleiben gleich („Das Erstgespräch ist kostenlos und unverbindlich. Ich antworte werktags …“, sechsmal). Wer drei Seiten liest, sieht dreimal denselben Bildschirm.
*Lösung:* Nalvo: in `nalvo_pages.py` je Seite eine eigene Abschluss-Überschrift und einen eigenen Satz, z. B. Ablauf „Wie klingt das mit Ihren Objekten?“ oder Sprechtest „Hören Sie Nalvo im Beratungstermin“ (Thema „Demo der KI-Telefonie“, belegt). Dazu ein zweites Abendfoto (Schaufenster näher, Lampe). Tessaro: den Satz je Seite anpassen, Fakten bleiben dieselben.

**M4. Nalvo Startseite, 1440 px: Die erste Station der Erzählung hat kein „Beispiel mit Musterdaten“.**
Die Karte „Eingehender Anruf · Anna Berger · Mobil · 16:42“ ist eine Beispielansicht mit Musterperson, trägt aber kein Etikett. Erst Station 2 hat es. Am Handy steht das Etikett unter der Karte.
*Lösung:* In `nalvo_home.py` das Etikett in den gemeinsamen Rahmen der angehefteten Bühne setzen (`.story` Bühne, oben rechts), damit es in allen drei Zuständen sichtbar ist.

**M5. Nalvo Startseite, 1440 px: Das Rechtsband hat eine leere rechte Hälfte.**
Das Foto (Telefon am Abend) steht oben rechts und ist etwa 220 px hoch. Darunter läuft die Liste links weiter, rechts bleiben etwa 500 px Navy ohne Inhalt. Das wirkt unfertig.
*Lösung:* In `nalvo/assets/home.css` `.law-night` als zwei Spalten setzen und das Foto rechts über die volle Höhe anheften (`position: sticky; top: 15vh; aspect-ratio: 4/5`), oder das Foto als Hintergrund rechts mit Verlauf nach links.

**M6. Hell/Dunkel, Nalvo und Tessaro, 1440 px dunkel: Die Abend- und Bühnenabschnitte verlieren ihre Wirkung.**
Im dunklen Modus haben `--paper` und `--night` (Nalvo) denselben Wert #0A1A2B, ebenso `--ground` und `--studio` (Tessaro). Rechtsband, Stil-Wähler, Pflege-Leiste und Abschluss heben sich nicht mehr ab, die Seite wird eine einzige dunkle Fläche. Die hellen Tageslichtfotos (leere Altbauwohnung, Schlüsselbrett, weiße Modelle) springen dagegen grell heraus.
*Lösung:* Im dunklen Modus die Bühnenflächen tiefer setzen (Nalvo `--night` etwa #050E18, Tessaro `--studio` #000000 oder #050608) oder ihnen eine 1 px Lichtkante und einen leichten Verlauf geben. Tageslichtfotos im Dunkelmodus mit `filter: brightness(.86)` dämpfen (`[data-mode=dark] .xp-photo img`, `.svc-cards img`).

**M7. Nalvo Startseite, 390 px: Die H1 liegt auf hellen Lichtreflexen.**
Mit Ersatzfoto steht „Immobilienmakler“ auf nassem Pflaster mit Laternenreflexen (Pixel bis 98 % Helligkeit unter weißer Schrift). Die Einleitung beginnt an der Bildkante. Das ist nicht überall 4,5 : 1, obwohl die Barrierefreiheitserklärung das zusagt.
*Lösung:* `nalvo/assets/home.css` `.hero-night` unter 720 px: den Verlauf unter dem Text bis 55 % Höhe auf mindestens `rgba(10,26,43,.78)` ziehen, oder einen Ausschnitt von `hero-abend-hoch` wählen, bei dem die Schrift auf der Fassade steht.

**M8. Nalvo, alle Seiten, 1440 und 390 px: Wortabstände in den schmalen Überschriften zu eng.**
Archivo mit `font-stretch` 72 % und −0,034 em Laufweite: „Sprechen wir über Ihre Anrufe.“ liest sich bei 390 px fast wie „überIhreAnrufe.“, ebenso „Ein Anruf in vier Schritten“. Schaufensterbeschriftung braucht sichtbare Wortlücken.
*Lösung:* `nalvo/assets/style.css` Z. 117: `h1, h2 { word-spacing: .06em }`, für `.closing-night h2` und `.hero-night h1` 0,08 em.

**M9. Tessaro, 1440 px: Der Knopf „Zwischen Logo und Website wechseln“ sitzt außerhalb des Satzspiegels.**
`.hs-toggle` steht mit `right: var(--gutter)` über die rechte Inhaltskante hinaus (bis x = 1383 statt 1340). Beim Scrollen klebt er direkt unter der Kopfzeile über dem nächsten Abschnitt. Am Handy steht er als Pille über dem Logo.
*Lösung:* `tessaro/assets/home.css` Z. 20/42: am Container ausrichten (`right: max(var(--gutter), calc((100vw - var(--container)) / 2))`) und ausblenden, sobald der Hero zu weniger als 30 % sichtbar ist.

**M10. Tessaro Startseite, 1440 px: Der Hero wirkt ärmer als Entwurf A.**
Im Entwurf A „Modellbau“ steht das Logo auf einem Modellbautisch mit Karton, Mustern und Streiflicht. Umgesetzt sind neun Steine vor einem leeren grauen Verlauf. Material und Ort fehlen. Das ist der Moment, der die Welt erklären soll.
*Lösung:* In `werkzeuge/stage/stage-src.js` eine Tischplatte mit Schneidmatten-Raster (dasselbe Raster wie in den Modellfotos) und eine flache Streiflicht-Schattenkante ergänzen, dazu ein bis zwei unscharfe Karton-Requisiten am Rand. Ersatzfoto `tisch-hero` passend nachziehen.

**M11. Tessaro Leistungen und Über mich, 1440 px: Die Icon-Karten wirken billig.**
„Auf Wunsch noch mehr“ (Logo, Texte, Relaunch) und „Wofür Tessaro steht“ sind weiße Karten mit Mosaik-Symbol und zwei Zeilen Text. Neben den Modellfotos wirkt das wie ein Baukasten-Block. Am Handy steht zwischen Symbol und Titel etwa 80 px Leerraum.
*Lösung:* Zusatzleistungen als schlanke Tabellenzeilen (`.xp-row`-artig: Name, Satz, „im Angebot“), Werte als eine Zeile großer Wörter auf `.stage-dark` mit je einem Satz darunter. Den festen Abstand über `.values-section h3` am Handy entfernen.

**M12. Nalvo Termin, alle Breiten: Die Demo bietet freie Termine am 24. und 25. Dezember an.**
`demoDays()` in `nalvo/assets/main.js` (Z. 296) überspringt nur Wochenenden. Gesperrt sind laut `api/config.php` aber 24. bis 26.12., 31.12., 01.01. und 06.01. Solange die Seite im Demo-Modus öffentlich ist, sieht ein Makler am 15.12. Heiligabend und den ersten Feiertag als „6 frei“.
*Lösung:* In `demoDays()` eine Liste gesperrter Tage (dieselben Daten wie in `config.php`) abfragen, oder `config.js` um `blocked: [...]` ergänzen und beide Stellen daraus lesen.

**M13. Barrierefreiheit, beide Websites: Zwei Zusagen stimmen so nicht.**
„Knöpfe und Links sind mindestens 44 × 44 Pixel groß“: Links im Fließtext (z. B. „AGB“ in den Pakete-Fragen, Links in den Rechtstexten) sind etwa 20 px hoch. „Texte haben einen Kontrast von mindestens 4,5 : 1“: Siehe M7 und N1. Nach PROJEKT-BRIEF darf nichts behauptet werden, was nicht stimmt.
*Lösung:* In `nalvo_legal.py` und `tessaro_legal.py` umformulieren, z. B. „Knöpfe und Bedienelemente sind mindestens 44 × 44 Pixel groß; Links im Fließtext sind unterstrichen.“ Die Kontrast-Zusage erst nach Behebung von M7 und N1 stehen lassen.

**M14. Tessaro Kontakt, 1440 px: Das Formular beginnt unter der Falz.**
Der dunkle Seitenkopf mit Riesenwort „Kontakt“ und 3D-Foto ist etwa 360 px hoch. Vom Formular ist im ersten Bildschirm nur die Überschrift „Projektanfrage“ zu sehen. Wer auf „Erstgespräch anfragen“ geklickt hat, will tippen.
*Lösung:* Auf /kontakt/ `.phead--stage` kompakt setzen (`min-height: auto`, kein Foto, Riesenwort kleiner). Alternativ beim Sprung mit `?paket=` direkt zu `#anfrage` scrollen und das erste Feld fokussieren.

**M15. Tessaro Portfolio, 1440 px: Sechsmal derselbe Abschnitt.**
Nummer und Titel, Browser-Vorschau, Modellfoto, Datenleiste wiederholen sich sechsmal, nur die Seite für das Foto wechselt. Inhaltlich ist das ein Katalog. Trotzdem fehlt ein Rhythmuswechsel, und der Navigationspunkt „Portfolio“ verspricht Projekte, die es noch nicht gibt.
*Lösung:* Nach Stil 3 einen Wechsel einbauen (z. B. Stil 4 bis 6 als Dreierreihe kleinerer Vorschauen auf `.stage-dark`). Den Navigationspunkt auf „Stile“ umbenennen, bis echte Projekte da sind; der Pfad `/portfolio/` kann bleiben (`tessaro_shell.py`).

**M16. Nalvo Leistungen, 390 px: Vor „KI-Telefonie“ stehen zwei Bildschirme Foto.**
Nach dem Sprungmenü folgen das Nachtfenster-Foto (etwa 600 px) und das Schreibtischfoto mit Karte, erst dann die Überschrift. Wer über „01 KI-Telefonie“ springt, landet auf einem Foto ohne Text.
*Lösung:* `nalvo/assets/pages.css` unter 720 px: `.sh` Fotoblock auf `aspect-ratio: 4/3` begrenzen, Überschrift vor das Bild ziehen (`order: -1`), die schwebende Karte unter das Foto statt auf das Foto.

**M17. Tessaro Pakete und Startseite, 1440 px: Abschlusstext auf hellen Steinen.**
Im rechten Textblock des Abschlusses (`#B8C1D4`) liegen Teile von „innerhalb von 24 Stunden, nach dem Gespräch …“ auf den angestrahlten blauen und orangen Steinen des Fotos. Gemessen sind an den hellsten Stellen etwa 3,6 : 1.
*Lösung:* `tessaro/assets/style.css` `.closing`: Foto nach links schieben (`object-position: 30% 50%`) oder den Verlauf rechts auf `rgba(11,12,16,.85)` verstärken; Text auf `--night-ink`-ähnliches #E8EBF2 anheben.

**M18. Unslop, Tessaro Über mich: Werteblock aus Allgemeinplätzen.**
„Modern: Aktuelles Design und Technik nach heutigem Stand“ und „Durchdacht: Jedes Element auf der Seite hat eine Aufgabe, keines steht nur zur Zierde.“ bestehen den Übertragungstest nicht: Sie passen auf jede Agentur. Der zweite Satz ist zudem eine negative Parallelkonstruktion. „Ich arbeite Detail für Detail: Schrift, Text, Foto und Ladezeit sind einzelne Steine …“ trägt die Aussage über eine Metapher. Beide Formulierungen kamen am 13.12. dazu, im Brief stehen nur die vier Wertnamen.
*Lösung:* `tessaro_pages.py`: die Werte mit belegten Fakten füllen, etwa Modern: „Statisches HTML ohne Baukasten, Schriften und Skripte vom eigenen Server, keine Cookies.“ Durchdacht: „Vor der Umsetzung stimme ich einen Entwurf mit Ihnen ab.“ (beides im Brief belegt). Beim Namen reicht der erste Satz plus der Satz zum Zeichen aus neun Steinen.

## Niedrig

**N1. Nalvo Startseite, 1440 px: Ende der Erzählung.**
Nach Station 3 blendet die Gesprächsnotiz aus, während die Bühne noch angeheftet ist. Etwa einen halben Bildschirm lang steht ein leeres Rasterpapier im Fenster.
*Lösung:* `nalvo/assets/motion.js` Zustand 3 bis zum Lösen der Anheftung halten (`end` des ScrollTriggers an das Ende der letzten Station koppeln).

**N2. Nalvo Startseite und Leistungen: Text-Dopplungen.**
In der Hero-Einleitung steht „Besichtigung“ zweimal in einem Satz („trägt Besichtigungen ein … während Sie selbst bei einer Besichtigung sind“). Auf /leistungen/ wiederholt „Drei Bausteine für Telefon, Postfach und CRM“ direkt die H1 „Telefon, Postfach und CRM: was Nalvo übernimmt“, darunter stehen dann vier Sprungpunkte.
*Lösung:* `nalvo_home.py`: „… auch während Sie selbst beim Kunden sind.“ `nalvo_pages.py`: den ersten Satz streichen und mit „Wir richten Telefon, Postfach und CRM-Anbindung gemeinsam mit Ihnen ein: …“ beginnen.

**N3. Tessaro Pakete, Frage „Versteckte Kosten“: Ein Satz ohne Beleg.**
„Wünsche außerhalb des Angebots rechne ich nur nach Absprache ab.“ steht nicht im Brief (am 13.12. hinzugefügt). Er kündigt Zusatzkosten an, deren Grundlage (Stundensatz, Korrekturschleifen) laut Brief noch offen ist (AGB § 3, TODO).
*Lösung:* `tessaro_pages.py`: streichen, bis Felix den Stundensatz festgelegt hat, oder von ihm bestätigen lassen.

**N4. Tessaro, Pflege: Zwei Formulierungen zur Kündigung.**
Startseite und Pakete sagen „Monatlich kündbar.“, die Frage auf /pakete/ sagt „mit einer Frist von einem Monat zum Monatsende“. Beides steht im Brief, wirkt nebeneinander aber widersprüchlich.
*Lösung:* Überall „mit einem Monat Frist zum Monatsende kündbar“ oder kurz „monatlich kündbar (Frist: ein Monat zum Monatsende)“.

**N5. Tessaro, 390 px: Kopfzeilen-Knopf „Anfragen“.**
Laut Brief heißt die Hauptaktion überall „Erstgespräch anfragen“. Nur bei Nalvo ist die Kurzform „Termin“ ausdrücklich vorgesehen.
*Lösung:* `tessaro_shell.py`: „Erstgespräch“ als Kurzform (passt in 44 px Höhe bei 15 px Schrift), oder die Abweichung im Brief festhalten.

**N6. Beide, 390 px: Rechtsseiten mit Silbentrennung in fast jeder Zeile.**
In `.legal` ist `hyphens: auto` ohne Grenzen gesetzt, dazu `overflow-wrap: anywhere`. Ergebnis: „Seitenan-fang“, „Beschrif-tungen“, „ech-ten“, „Ih-res“, „brau-chen“. Das liest sich unruhig.
*Lösung:* `nalvo/assets/pages.css` Z. 390 und `tessaro/assets/pages.css` Z. 346: `hyphenate-limit-chars: 10 4 4; -webkit-hyphenate-limit-before: 4; -webkit-hyphenate-limit-after: 4;` und `overflow-wrap: break-word` statt `anywhere`.

**N7. Beide, 390 px: Der Fuß ist fast zwei Bildschirme lang.**
Alle Linkgruppen stehen untereinander, jeder Link ist eine 44-px-Zeile.
*Lösung:* Fußraster unter 720 px zweispaltig (`grid-template-columns: 1fr 1fr`), Rechtliches über volle Breite als Inline-Liste mit 44 px Zeilenhöhe.

**N8. Nalvo Termin, 390 px: Ein Erklärtext unterbricht den Weg zum Formular.**
Zwischen den Uhrzeiten und „Ihre Angaben“ stehen zwei Absätze („Im Beratungstermin klären wir …“, „Lieber per E-Mail? …“). Die Handy-Leiste fängt das ab, beim Scrollen bleibt es aber ein Bruch.
*Lösung:* Diese Absätze unter 720 px ans Ende der Karte setzen (`order` im Buchungsraster, `nalvo/assets/pages.css`).

**N9. Tessaro, mehrere Seiten: Orange öfter als einmal pro Seite.**
Startseite: Logo-Stein, SEO-Foto, Premium-Foto und der Punkt bei „Meine Empfehlung“. Pakete: Hero-Foto, Premium-Foto, Empfehlungspunkt. Impressum: Quadrat hinter der Überschrift. DESIGN.md erlaubt höchstens einen Akzent pro Seite.
*Lösung:* Punkt bei „Meine Empfehlung“ blau, Premium-Modell ohne orangen Stein neu erzeugen. Orange bleibt so für Logo und Hero-Szene.

**N10. Tessaro Startseite, 1440 px: Leistungskarten mit ungleicher Grundlinie.**
„SEO & Sichtbarkeit“ bricht in zwei Zeilen, die drei anderen Titel nicht. Die Sätze darunter stehen dadurch versetzt.
*Lösung:* `.svc-cards h3 { min-height: 2.1em }` ab 1024 px, oder Titel „SEO“ und Unterzeile „Sichtbarkeit bei Google“.

**N11. Impressum beider Websites: Werkzeugname im Bildnachweis.**
„(Figma, Funktion „generate_image“)“ ist Entwickler-Jargon auf einer Rechtsseite.
*Lösung:* In `*_legal.py` „mit dem KI-Bildwerkzeug von Figma erzeugt“; den genauen Werkzeugnamen nur in `BILDNACHWEIS.md`.

**N12. App-Seiten beider Websites, 1440 px: Schwacher Abschluss.**
Nach den drei Spalten steht ein einzelner leiser Knopf links unten über einem leeren Streifen, dann der Fuß. Alle anderen Seiten enden mit einem Abschlussband.
*Lösung:* Den Knopf in die Spalte „Was die App kann“ als Textlink setzen und den Streifen entfernen (`app_pages.py`), oder den kurzen Abschluss der Marke anhängen.

**N13. Nalvo Startseite, 390 px: Kopfzeile des Postfachs bricht um.**
„Nalvo · Postfach“ und „Beispiel mit Musterdaten“ stehen je zweizeilig nebeneinander.
*Lösung:* Unter 420 px den Titel auf „Postfach“ kürzen oder das Etikett in eine eigene Zeile unter die Kopfzeile setzen (`nalvo_mail.py`, Klasse der Fensterleiste).

---

## Nicht geprüft oder nur teilweise

- Echte Geräte, Safari und iOS-Stimmen: nur Chromium.
- WebGL-Leistung: nur Swiftshader, also ohne Aussagekraft für die Bildrate.
- Tastaturbedienung des Stil-Wählers und Screenreader-Ausgabe: nicht vertieft, das ist ein eigenes Barrierefreiheits-Audit.
