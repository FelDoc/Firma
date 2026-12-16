# Rechtliche Prüfliste: Nalvo und Tessaro

Stand: 12.12.2026. Diese Liste zeigt für jeden der 19 Punkte, was auf beiden Websites umgesetzt ist und was noch
bei Ihnen liegt.

**Wichtig:** Das hier ist eine sorgfältige technische und inhaltliche Umsetzung nach bestem Wissen, aber keine
Rechtsberatung. Eine „vollständige“ rechtliche Absicherung kann niemand ohne anwaltliche Prüfung zusagen.
Lassen Sie Impressum, Datenschutzerklärungen, AGB und die Seiten „Cookies und Speicher“ und „Barrierefreiheit“
vor dem Livegang von einer Anwältin oder einem Anwalt für IT- bzw. Medienrecht prüfen (siehe Abschnitt „Was Sie noch tun müssen“).

Zeichen: ✅ umgesetzt · 🟡 umgesetzt, aber etwas ist noch von Ihnen zu tun · ⚠️ Restrisiko, bitte prüfen lassen

| # | Punkt | Stand |
|---|---|---|
| 1 | Datenschutzerklärung | 🟡 |
| 2 | AGB | 🟡 |
| 3 | Cookie-Richtlinie | ✅ |
| 4 | Cookie-Einwilligung | ✅ (kein Banner nötig, siehe unten) ⚠️ |
| 5 | Erstattung und Zustimmung | ✅ |
| 6 | Nur notwendige Daten | ✅ |
| 7 | Besucherstatistik | ✅ ⚠️ |
| 8 | Inhalte von Drittanbietern | ✅ |
| 9 | Barrierefreiheit | ✅ |
| 10 | Alt-Texte | ✅ |
| 11 | Farbkontrast | ✅ |
| 12 | Tastaturbedienbare Formulare | ✅ |
| 13 | Klare Button-Beschriftungen | ✅ |
| 14 | Keine erfundenen Bewertungen | ✅ |
| 15 | Keine unbelegten Aussagen | 🟡 |
| 16 | Unternehmensangaben | 🟡 |
| 17 | Bildrechte | ✅ |
| 18 | Geltendes Recht | 🟡 ⚠️ |
| 19 | Weitere Risiken | 🟡 ⚠️ |
| 20 | GitHub Pages (Vorab-Version) | 🟡 ⚠️ |

---

## 1. Datenschutzerklärung (beide Seiten: `/datenschutz/`)
- Vollständig nach Art. 13 DSGVO: Verantwortlicher, Hosting bei ALL-INKL mit Logfiles, TLS, Terminbuchung bzw. Kontaktformular,
  E-Mail-Postfach bei Apple iCloud mit Drittlandhinweis, Sprechtest (Nalvo), lokaler Speicher, eigene Besucherstatistik,
  Apps, Kunden- und Vertragsdaten, Empfänger, Rechte, Widerspruch, Beschwerderecht, keine automatisierten Entscheidungen.
- Neu: Abschnitt „Eigene Besucherstatistik“, Intro-Eintrag „tessaro-intro“ (Tessaro), Unternehmer-Bestätigung in den Formularen,
  Verweis auf „Cookies und Speicher“.
- **Von Ihnen:** Speicherdauer der Server-Logfiles bei ALL-INKL erfragen und eintragen (Kommentar im Generator).
  Vertrag zur Auftragsverarbeitung (AVV) mit ALL-INKL abschließen; die Datenschutzerklärung sagt, dass er besteht.
  Wechseln Sie zu Postfächern bei ALL-INKL ohne Weiterleitung zu iCloud, muss der iCloud-Absatz angepasst werden.

## 2. AGB (beide Seiten: `/agb/`)
- Vorhanden für Unternehmer (B2B): Vertragsschluss, Leistungen, Mitwirkung, Vergütung, Laufzeit, Nutzungsrechte, Haftung,
  Datenschutz und AVV (Nalvo), KI-Besonderheiten (Nalvo), Abnahme und Gewährleistung (Tessaro), Schlussbestimmungen.
- Neu: Hinweis, dass kein Widerrufsrecht besteht (nur Unternehmer); Kündigungs- und Erstattungsregeln (siehe Punkt 5).
- **Von Ihnen:** Anwaltliche Prüfung. Bei Tessaro optional feste Korrekturschleifen und Stundensatz (§ 3, Vorschlag als Kommentar).

## 3. Cookie-Richtlinie (beide Seiten: neue Seite `/cookies/`)
- Seite „Cookies und Speicher“: listet jeden Eintrag, den die Website auf dem Gerät ablegt, mit Speicherort, Zweck und Dauer
  (Hell/Dunkel-Wahl, Fenstername, Intro-Merker bei Tessaro, Statistik-Abschaltung, Offline-Speicher der App-Funktion).
- Erklärt die Besucherstatistik, enthält den Schalter zum Abschalten, zeigt, wie man Einträge löscht, und dass keine Drittinhalte geladen werden.
- Verlinkt im Footer und im Handy-Menü jeder Seite.

## 4. Cookie-Einwilligung
- Beide Websites setzen **keine Cookies** und laden nichts von Drittanbietern. Die Einträge im Browser speichern nur, was der
  Besucher selbst wählt oder was die Darstellung braucht. Dafür ist nach § 25 Abs. 2 Nr. 2 TDDDG keine Einwilligung nötig.
  Deshalb gibt es bewusst **kein Cookie-Banner**. Ein Banner ohne Anlass würde nichts absichern, aber Besucher abschrecken.
- ⚠️ Zwei Punkte sollte Ihr Anwalt kurz bestätigen: der Intro-Merker „tessaro-intro“ und der Offline-Speicher (Service Worker),
  der beim Besuch automatisch angelegt wird. Beide sind als „für die Darstellung erforderlich“ begründet. Wer hier strenger ist,
  kann den Service Worker erst nach Klick auf „Als App installieren“ registrieren lassen; das ist eine kleine Änderung in `main.js`.
- Sobald später ein Dienst mit Cookies oder Drittanbieter-Inhalten dazukommt (z. B. Google Analytics, Google Maps, YouTube,
  Calendly, Facebook-Pixel), ist **vor** dem Einbau ein Einwilligungsbanner nötig.

## 5. Erstattung und Zustimmung
- Beide Angebote richten sich nur an Unternehmer, ein gesetzliches Widerrufsrecht besteht nicht (in den AGB jeweils § 2 genannt).
- **Neu: Pflicht-Häkchen „Ich buche/frage als Unternehmer im Sinne von § 14 BGB an“** in der Nalvo-Terminbuchung und im Tessaro-Formular.
  Es wird im Browser und auf dem Server geprüft (ohne Häkchen keine Buchung/Anfrage) und in der Mail an Sie vermerkt.
- **Tessaro (AGB § 6 Abs. 4–6, § 8 Abs. 3):** Kündigung bis zur Abnahme jederzeit (§ 648 BGB). Berechnet werden nur die
  erbrachten Leistungen; eine zu hohe Anzahlung wird binnen 14 Tagen erstattet. Hinweis: Damit verzichten Sie auf die
  gesetzliche Pauschale von 5 % der Vergütung für den nicht erbrachten Teil (§ 648 Satz 3 BGB). Wenn Sie sie behalten möchten,
  lässt sich der Satz anpassen. Vorausbezahlte Pflege-Entgelte werden nach Vertragsende anteilig erstattet.
  Dazu eine neue Frage auf der Pakete-Seite: „Was passiert, wenn ich ein Projekt abbreche?“.
- **Nalvo (AGB § 6 Abs. 5, § 7 Abs. 5):** Vorausbezahlte Monatsentgelte werden nach Vertragsende anteilig erstattet; bei
  Kündigung vor Abschluss der Einrichtung wird nur der erbrachte Teil der Einrichtungspauschale berechnet.
- Zustimmung zur Datenverarbeitung: Häkchen „Datenschutzhinweise zur Kenntnis genommen“ in beiden Formularen (besteht schon).

## 6. Nur notwendige Daten
- Formulare fragen nur ab, was gebraucht wird: Pflicht sind Name, E-Mail, Nachricht bzw. Termin; Telefon, Unternehmen (Tessaro) und Nachricht (Nalvo) sind freiwillig.
- Nalvo-Buchungen werden 90 Tage nach dem Termin automatisch gelöscht. Spam-Schutz ohne Captcha und ohne Drittanbieter
  (verstecktes Feld, Mindestzeit; bei Tessaro ein nicht rückrechenbarer IP-Hash für höchstens eine Stunde).
- Keine Konten, keine Newsletter, keine Profile, keine Weitergabe.

## 7. Besucherstatistik (Ihre Wahl: cookielos, selbst gehostet)
- Eigenes Skript auf Ihrem Server: `stats/hit.php` zählt Seitenaufrufe je Tag, Herkunfts-Domain und Gerätetyp.
  Keine Cookies, keine IP-Adressen, keine Kennung, nichts auf dem Gerät. Bots und Vorschauprogramme werden nicht gezählt.
- Nicht gezählt wird bei „Do Not Track“ oder „Global Privacy Control“, in den Apps, in der claude.ai-Vorschau und wenn der
  Besucher die Statistik auf der Seite „Cookies und Speicher“ abschaltet (Widerspruch nach Art. 21 DSGVO).
- Auswertung unter `https://nalvo.de/stats/` bzw. `https://tessaro.de/stats/`, geschützt mit Passwort, ohne Cookie.
  Zahlen werden nach 14 Monaten gelöscht. Einstellungen und Daten sind über den Browser gesperrt (in Apache getestet).
- Passwort gesetzt (13.12.2026, je Website ein eigenes, 24 Zeichen). Ändern: `'password'` in `*/stats/config.php`, Datei neu hochladen.
- ⚠️ Ob eine cookielose Zählung ganz ohne Einwilligung zulässig ist, beurteilen Behörden und Gerichte nicht einheitlich. Diese Lösung
  liegt am datensparsamsten Ende (keine Kennung, keine IP, keine Drittanbieter, Widerspruch möglich). Wer jedes Risiko ausschließen will,
  verzichtet auf die Statistik und nutzt nur die anonyme Zugriffsstatistik im ALL-INKL-Kundenbereich.

## 8. Inhalte von Drittanbietern
- Keine. Schriften liegen auf dem eigenen Server, keine Google Fonts, keine Karten, Videos, Social-Media-Knöpfe, Chat-Widgets,
  Buchungstools oder Werbung. Links auf andere Websites (z. B. Aufsichtsbehörde) sind einfache Links.
- Regel für später: Jeder neue eingebettete Dienst braucht vorher eine Prüfung (AVV, Datenschutzerklärung, ggf. Einwilligung).

## 9. Barrierefreiheit (beide Seiten: neue Seite `/barrierefreiheit/`)
- Automatische Prüfung mit axe-core (WCAG 2.2 AA und Best Practices) auf allen 23 Seiten, bei 1440 und 390 Pixel, hell und dunkel:
  **keine Verstöße**. Dabei gefunden und behoben: fehlender Name des mobilen Buttons „Termin“ (Nalvo), Tagesknöpfe der
  Terminwahl, drei Kontraste knapp unter 4,5 : 1, doppelt benannte Bereiche auf den Rechtsseiten.
- Erklärung zur Barrierefreiheit mit umgesetzten Punkten, bekannten Einschränkungen, Prüfmethode und Kontakt für Barrieren.
- Das Barrierefreiheitsstärkungsgesetz (BFSG) betrifft Angebote für Verbraucher; die Erklärung ist freiwillig (siehe Punkt 18).

## 10. Alt-Texte
- Alle Bilder und Grafiken haben Textalternativen oder sind als dekorativ markiert (axe: keine Verstöße). Die Partikel-Grafik
  von Tessaro und die nachgebauten Programmansichten von Nalvo haben eine Textbeschreibung.

## 11. Farbkontrast
- Alle Texte mindestens 4,5 : 1 (große Schrift 3 : 1), in hellem und dunklem Design (axe: keine Verstöße).

## 12. Tastaturbedienbare Formulare
- Alle Felder haben sichtbare Beschriftungen, Pflichtfelder sind markiert, Fehler stehen am Feld und werden vorgelesen,
  der Fokus springt zum ersten Fehler. Skip-Link, sichtbarer Fokus, Tap-Ziele mindestens 44 Pixel (ausgenommen Links im Fließtext, WCAG 2.5.8). Mit Tastatur getestet.

## 13. Klare Button-Beschriftungen
- Knöpfe sagen, was passiert („Termin buchen“, „Anfrage senden“, „Statistik für diesen Browser abschalten“), Symbolknöpfe haben
  Beschriftungen für Screenreader. „Termin verbindlich buchen“ wurde schon früher korrigiert, weil es „unverbindlich“ widersprach.

## 14. Keine erfundenen Bewertungen
- Es gibt keine Kundenstimmen, Sterne, Kundenlogos, Fallstudien oder Zahlen auf beiden Seiten. Beispielansichten tragen den
  Hinweis „Beispiel mit Musterdaten“ und nutzen die erkennbar erfundene Firma „Muster Immobilien“. Tessaro zeigt statt Referenzen
  „Erste Kundenprojekte folgen“.
- Regel für später: Bewertungen nur echt, mit Einwilligung der Kunden, und mit Hinweis, ob und wie sie geprüft wurden (§ 5b UWG).

## 15. Keine unbelegten Aussagen
- Geändert: „Beliebt“ beim Business-Paket → „Meine Empfehlung“ (Meinung statt Tatsachenbehauptung, es gibt noch keine Kunden).
  „Rechtlich sauber eingesetzt“ (Nalvo-Startseite) → „So setzt Nalvo die gesetzlichen Vorgaben um“; „Rechtssicher eingesetzt“
  (Ablauf) → „Gesetzliche Vorgaben im Gespräch“. Pauschales „schnell, sicher und zuverlässig“ (Tessaro) entschärft.
  Früher schon: Sprechtest verspricht nicht mehr die echte Nalvo-Stimme; onOffice-Anbindung als „geplant“ bezeichnet.
- **Von Ihnen:** Diese Aussagen müssen im Betrieb stimmen, sonst werden sie zum Risiko:
  - Nalvo: „nimmt Ihre Anrufe rund um die Uhr an“, „meldet sich offen als KI-Assistent“, „Aufzeichnung nur mit Einwilligung“,
    „Nalvo schickt nichts ohne Ihre Freigabe“, „Diese Regeln sind fest eingebaut“.
  - Tessaro: „Antwort werktags innerhalb von 24 Stunden“, „Hosting in Deutschland“, die Lieferzeiten der Pakete.

## 16. Unternehmensangaben (Impressum, beide Seiten)
- Vollständig nach § 5 DDG: Name, Rechtsform, Anschrift, Telefon, E-Mail, Verantwortlicher nach § 18 Abs. 2 MStV,
  Zielgruppe Unternehmer, keine Teilnahme an Verbraucherschlichtung. Mit dem Skript `werkzeuge/live-schalten.py` wird die sichtbare E-Mail auf kontakt@… umgestellt.
- **Von Ihnen:** USt-IdNr. nach Erteilung einkommentieren; „(in Anmeldung)“ entfernen, sobald das Gewerbe angemeldet ist;
  bei Kleinunternehmerregelung den Satz in den Nalvo-AGB tauschen (Kommentar vorhanden).

## 17. Bildrechte
- Keine fremden Fotos oder Bilder. Alle Grafiken, Logos, Symbole, Vorschauen und Store-Screenshots sind eigene Gestaltungen.
  Schriften: Newsreader, Geist, Geist Mono (Nalvo) sowie Bricolage Grotesque, Instrument Sans, Fraunces (Tessaro) unter SIL Open Font License 1.1, Lizenztexte liegen bei den Schriften.
  Im Impressum beider Seiten unter „Schriftarten und Grafiken“ vermerkt.
- Regel für später: Für Gründerfoto und Kundenprojekte nur eigene oder lizenzierte Bilder; Kundenprojekte nur mit Zustimmung (AGB).

## 18. Geltendes Recht (Deutschland/EU), kurz eingeordnet
| Gesetz | Bedeutung hier | Stand |
|---|---|---|
| DDG § 5, MStV § 18 | Impressum | ✅ |
| DSGVO, BDSG | Datenschutzerklärung, Rechtsgrundlagen, Rechte, AVV | ✅, AVV mit ALL-INKL 🟡 |
| TDDDG § 25 | Zugriff auf Endgeräte, Cookies | ✅ ⚠️ (siehe Punkt 4) |
| BGB §§ 13/14, 305 ff., 312 ff. | Nur Unternehmer, AGB-Recht, kein Widerruf | ✅ (Häkchen), Anwalt 🟡 |
| UWG (§§ 5, 5a, 5b) | Keine Irreführung, keine falschen Bewertungen | ✅ (siehe 14, 15) |
| PAngV | Gilt für Preise gegenüber Verbrauchern; Tessaro nennt Nettopreise nur für Unternehmer | ✅ |
| BFSG | Barrierefreiheit für Verbraucher-Dienste; B2B und Kleinstunternehmen in der Regel nicht erfasst | ✅ freiwillige Erklärung ⚠️ |
| EU-KI-Verordnung Art. 50 | KI-Hinweis zu Beginn jedes Nalvo-Gesprächs | 🟡 muss im Produkt umgesetzt sein |
| § 201 StGB | Gesprächsaufzeichnung nur mit Einwilligung | 🟡 muss im Produkt umgesetzt sein |
| UrhG, MarkenG | Bilder, Schriften, Namen | ✅ Bilder/Schriften, Marken 🟡 (siehe 19) |

## 19. Weitere Risiken und was Sie noch tun müssen
1. **Anwaltliche Prüfung** aller Rechtstexte (Impressum, Datenschutz, AGB, Cookies und Speicher, Barrierefreiheit) und der
   Store-Datenschutzangaben. Bei Nalvo besonders: KI-Verordnung, AVV-Vorlage für Ihre Makler-Kunden, Aufzeichnung.
2. **Markenrecherche „Nalvo“ und „Tessaro“** beim DPMA (register.dpma.de) und EUIPO (euipo.europa.eu/eSearch), am besten vor dem
   Domainkauf. Eine ältere gleich- oder ähnlich lautende Marke in derselben Branche kann zu Abmahnung und Umbenennung führen.
   Diese Recherche konnte ich von hier aus nicht durchführen.
3. **AVV mit ALL-INKL** abschließen; für Nalvo zusätzlich mit allen Diensten, die Anrufe und E-Mails verarbeiten (Telefonie-, KI- und Sprachanbieter),
   und eine **AVV-Vorlage für Ihre Kunden** (Sie verarbeiten deren Anrufer-Daten im Auftrag).
4. **Gewerbeanmeldung, Steuernummer, USt-IdNr.**, danach Impressum aktualisieren.
5. **Berufs- bzw. IT-Haftpflichtversicherung** prüfen (Fehler in Kundenwebsites, Ausfall der KI-Telefonie). Die Haftungsbegrenzung in den AGB ersetzt sie nicht.
6. **Logfile-Speicherdauer** bei ALL-INKL erfragen (Punkt 1). Das Statistik-Passwort ist gesetzt.
7. **Aussagen im Betrieb einhalten** (Punkt 15), besonders Antwortzeit, KI-Hinweis, Freigaben und Aufzeichnung.
8. **Neue Funktionen vorab prüfen:** Jede eingebettete Karte, jedes Video, Formular-Tool, Analytics oder Werbung kann Datenschutzerklärung,
   Cookie-Seite und eine Einwilligung erfordern.
9. **Rechtstexte aktuell halten:** Bei Gesetzesänderungen oder neuen Leistungen anpassen und das „Stand“-Datum ändern.
10. **App-Stores:** Datenschutzangaben (Apple „App Privacy“, Google „Datensicherheit“) müssen zur App passen: keine Analyse, keine Werbung;
    die Statistik ist in den Apps nicht enthalten. Support- und Datenschutz-URL eintragen.

## 20. GitHub Pages (Vorab-Version)

Seit dem 15.12.2026 sind beide Websites vor dem Umzug zu ALL-INKL als Vorab-Version öffentlich erreichbar:
https://feldoc.github.io/Firma/nalvo/ und https://feldoc.github.io/Firma/tessaro/ (aus dem öffentlichen Repository
github.com/FelDoc/Firma, gebaut mit `werkzeuge/pages-bauen.py`).

- **Hoster in den USA:** GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA (Tochter von Microsoft).
  GitHub speichert beim Aufruf IP-Adresse, Zeitpunkt und aufgerufene Seite in Server-Logs. Ein eigener Vertrag zur
  Auftragsverarbeitung mit GitHub besteht nicht. ⚠️ Zu klären, ob für Pages einer nötig bzw. möglich ist.
- **Datenschutzerklärung:** In der Pages-Kopie erscheint unter „2. Hosting und Server-Logfiles“ ein zusätzlicher Absatz
  (Rechtsgrundlage Art. 6 Abs. 1 lit. f DSGVO, Drittlandübermittlung auf Grundlage des EU-US Data Privacy Framework,
  Link auf die Datenschutzerklärung von GitHub). Auf nalvo.de/tessaro.de ist er ausgeblendet. ⚠️ Bitte prüfen lassen:
  ob GitHub Inc. von der DPF-Zertifizierung (über Microsoft) umfasst ist, ob die Rolle (Verantwortlicher oder
  Auftragsverarbeiter) richtig beschrieben ist und ob der Absatz so genügt.
- **Nicht indexiert:** jede Seite hat `noindex, nofollow`, `robots.txt` mit `Disallow: /`; canonical zeigt auf nalvo.de bzw. tessaro.de.
- **Abgeschaltet:** Besucherstatistik, Terminbuchung (nur Beispieltermine, keine Speicherung), Versand des Tessaro-Formulars
  (sichtbarer Hinweis auf E-Mail und Telefon), Service Worker. Es werden keine Daten der Besucher von uns gespeichert.
- **Impressum, Datenschutz, AGB, Cookies, Barrierefreiheit** sind in der Vorab-Version vollständig erreichbar.
- Offen: Das Impressum nennt noch keine Steuernummer/USt-IdNr. (Punkt 16); die Vorab-Version ist trotzdem ein öffentliches
  geschäftliches Angebot. Bei Zweifeln die Vorab-Version bis zur Prüfung abschalten (Repository → Settings → Pages).

## 21. Nalvo: Inhaltsänderungen bei der Neugestaltung der Unterseiten (15.12.2026)
Die Rechtsseiten von Nalvo wurden neu gestaltet (Seitenkopf mit Foto, Inhaltsverzeichnis, Datenblatt mit „Stand“ und Zahl der
Abschnitte). Der Wortlaut blieb gleich, mit diesen Ausnahmen:
- **Impressum, Abschnitt „Schriftarten und Grafiken“** heißt jetzt „Schriftarten, Bilder und Bibliotheken“ und nennt:
  Schriften Archivo und Geist Mono (SIL OFL 1.1, statt Newsreader/Geist); die Fotos sind KI-generiert (Figma, Werkzeug
  „generate_image“), zeigen keine Personen, Herkunft je Bild im Bildnachweis (`BILDNACHWEIS.md`); Grafiken und
  Programmansichten sind eigene Gestaltungen; Bibliotheken GSAP (Standard „No Charge“ License) und Lenis (MIT), selbst gehostet.
  Der frühere Satz „es werden keine fremden Fotos oder Bilder verwendet“ ist entfallen, weil er mit den KI-Bildern nicht mehr stimmt.
  ⚠️ Bitte prüfen lassen: ob die Angabe zu KI-Bildern so genügt (Kennzeichnung, Nutzungsbedingungen von Figma) und ob der
  Bildnachweis öffentlich verlinkt werden sollte.
- **Datenschutz, Abschnitt 10 „Schriftarten“**: ergänzt um den Satz „Auch die Skripte für Bewegungen (GSAP, Lenis) und alle
  Bilder laden wir von unserem eigenen Server. Dabei werden keine Daten an Dritte übermittelt.“ Sinngemäß stand das bereits in
  Abschnitt 7 („keine Inhalte oder Skripte von Servern Dritter“); die Ergänzung nennt die neuen Bibliotheken ausdrücklich.
- Punkt 17 (Bildrechte) ist damit für Nalvo überholt: Es gibt jetzt KI-generierte Fotos (Liste in `BILDNACHWEIS.md`).
- Der versteckte Absatz zur Vorab-Version auf GitHub Pages (`pages-only`, Punkt 20) ist unverändert erhalten.

## 22. Tessaro: Inhaltsänderungen bei der Neugestaltung der Unterseiten (15.12.2026)
Die Rechtsseiten von Tessaro wurden neu gestaltet (Seitenkopf auf Karton, Inhaltsverzeichnis, Lesespalte). Der Wortlaut blieb
gleich, mit diesen Ausnahmen:
- **Impressum, Abschnitt „Schriftarten und Grafiken“** heißt jetzt „Schriftarten, Bilder und Bibliotheken“ und nennt:
  Schriften Funnel Display und Funnel Sans (SIL OFL 1.1), in den Vorschauen der Design-Stile zusätzlich Bricolage Grotesque,
  Instrument Sans und Fraunces (SIL OFL 1.1); die Fotos von Modellen, Steinen und Materialien sind KI-generiert (Figma, Funktion
  „generate_image“) und zeigen keine Personen; Grafiken und Website-Vorschauen sind eigene Gestaltungen; Bibliotheken three.js (MIT),
  GSAP (Standard „No Charge“ License) und Lenis (MIT); Schriften, Bibliotheken und Bilder kommen vom eigenen Server.
  Der frühere Satz „es werden keine fremden Fotos oder Bilder verwendet“ lautet jetzt „es werden keine fremden Fotos verwendet“,
  weil es KI-Bilder gibt. Die vollständige Bildliste steht nur im Projekt (`BILDNACHWEIS.md`, Hinweis als HTML-Kommentar).
  ⚠️ Bitte prüfen lassen: ob die Angabe zu KI-Bildern so genügt (Kennzeichnung, Nutzungsbedingungen von Figma).
- **Datenschutz, Abschnitt 5** und **Cookies und Speicher**: Der Eintrag „tessaro-intro“ (Sitzungsspeicher) ist entfallen, weil es
  das Intro und das Partikel-Logo nicht mehr gibt; der Absatz bzw. die Zeile wurde entfernt. Damit entfällt auch das Restrisiko
  „Intro-Merker“ aus Punkt 4. Der Satz zu Schriften, Skripten und Bildern vom eigenen Server wurde in der Datenschutzerklärung
  nicht ergänzt, weil Abschnitt 5 („Es werden keine Inhalte oder Skripte von Servern Dritter geladen“) und Abschnitt 6
  („Schriftarten … von unserem eigenen Server“) das sinngemäß schon sagen.
- **Barrierefreiheit, „Bekannte Einschränkungen“**: statt Partikel-Logo und Intro jetzt „Die 3D-Szene mit den neun Steinen auf der
  Startseite und die Website-Vorschauen sind Grafiken …“ und „Die 3D-Szene entfällt bei ‚Bewegung reduzieren‘; dann zeigt die
  Startseite stattdessen ein Foto.“ (Der Knopf „Intro überspringen“ existiert nicht mehr.)
- Der versteckte Absatz zur Vorab-Version auf GitHub Pages (`pages-only`, Punkt 20) ist unverändert erhalten.
- **Nachtrag Audit (15.12.2026)**:
  - **Barrierefreiheit, „Was umgesetzt ist“**: Die Zusage „Knöpfe und Links sind mindestens 44 × 44 Pixel groß“ stimmte für Links im
    Fließtext nicht (z. B. „AGB“ in den Pakete-Fragen, Links in den Rechtstexten, etwa 20 px hoch). Sie lautet jetzt: „Knöpfe, Formularfelder
    und die Links in Navigation, Menü und Fußzeile sind mindestens 44 × 44 Pixel groß und klar beschriftet. Links im Fließtext sind unterstrichen
    und so groß wie der umgebende Text.“ Links im Fließtext sind nach WCAG 2.2, Erfolgskriterium 2.5.8 (Zielgröße, Minimum), ausdrücklich
    ausgenommen („Inline“); die Seiten mussten dafür nicht geändert werden. Die Kontrast-Zusage heißt jetzt „mindestens 4,5 : 1 (große Schrift 3 : 1),
    in hellem und dunklem Design, auch über Fotos“. Dafür wurde der Seitenabschluss umgebaut: Der Text steht nicht mehr auf dem Foto
    (vorher an den hellsten Stellen etwa 3,6 : 1), sondern links auf der dunklen Bühne, das Foto rechts daneben.
  - **Impressum, Bildnachweis**: „(Figma, Funktion „generate_image“)“ heißt jetzt „mit dem KI-Bildwerkzeug von Figma erzeugt“; der genaue
    Werkzeugname steht weiter in `BILDNACHWEIS.md`.
  - **Pakete, Frage „Gibt es versteckte Kosten?“**: Der Satz „Wünsche außerhalb des Angebots rechne ich nur nach Absprache ab.“ ist entfallen,
    weil der Stundensatz noch offen ist (AGB § 3, TODO). Die Kündigung der Pflege steht überall gleich wie in AGB § 8: „mit einem Monat Frist zum Monatsende“.
- **Nachtrag Audit Nalvo (15.12.2026)**:
  - **Barrierefreiheit, „Was umgesetzt ist“**: Die Zusage „Knöpfe und Links sind mindestens 44 × 44 Pixel groß“ stimmte nicht ganz.
    Korrigiert wurden die Seiten: Die Fußzeilen-Links „Ablauf“ und „AGB“ waren schmaler als 44 px (jetzt mindestens 44 × 44 px), die
    Kontrollkästchen der Terminbuchung sind jetzt 24 px groß und über ihre ganze, mindestens 44 px hohe Beschriftung anklickbar.
    Links im Fließtext (Rechtstexte, Hinweise) bleiben so hoch wie die Textzeile; das erlaubt WCAG 2.2, Erfolgskriterium 2.5.8 („Inline“).
    Die Zusage lautet deshalb jetzt präziser: „Knöpfe, Formularfelder und die Links in Menü und Fußzeile sind mindestens 44 × 44 Pixel groß
    und klar beschriftet; Kontrollkästchen lassen sich über ihre ganze Beschriftung anklicken. Links im Fließtext sind unterstrichen und so
    hoch wie die Textzeile.“ (Alle Links im Fließtext sind unterstrichen, gemessen auf allen 11 Seiten bei 1440 und 390 px.)
  - **Kontrast-Zusage** („mindestens 4,5 : 1, in hellem und dunklem Design“) bleibt unverändert. Dafür wurden die Seiten korrigiert: Am Handy
    wird das Startbild unter der Überschrift vollständig zur Nachtfläche (vorher lagen Lichtreflexe unter der weißen Schrift), auf dem Desktop
    ist der Verlauf hinter der Überschrift dichter. Gemessen an den hellsten Bildpunkten unter jeder Textzeile (Startseite, Seitenabschlüsse,
    Sprechtest-Kopf; 320, 390 und 1440 px, hell und dunkel) ist der schlechteste Wert 5,3 : 1; axe-core meldet auf allen Nalvo-Seiten keine Verstöße.
  - **Impressum, Bildnachweis**: „(Figma, Werkzeug „generate_image“)“ heißt jetzt „mit dem KI-Bildwerkzeug von Figma erzeugt“; der genaue
    Werkzeugname steht weiter in `BILDNACHWEIS.md`.

## 23. Namens- und Domainwechsel (15.12.2026)

- `nalvo.de` ist vergeben; die Website dort gehört der Firma „nalvo IT Solutions“ (IT-Branche). Neben der Domain besteht damit
  ein Risiko der Verwechslung im geschäftlichen Verkehr (§§ 5, 15 MarkenG). Der Inhaber sucht einen neuen Namen; Vorschläge
  mit Domainprüfung in `NAMENSVORSCHLAEGE.md`. Für den gewählten Namen bitte Punkt 19 Nr. 2 (Markenrecherche) vor dem Domainkauf.
- `tessaro.de` ist vergeben (private Familien-Website). Vorgesehen ist eine andere Domain bei gleichem Namen (z. B. tessaro-studio.de).
  Bitte prüfen, ob der Name „Tessaro“ als Unternehmenskennzeichen trotzdem unbedenklich ist.
- Bei der Umstellung ändert `werkzeuge/marke-umbenennen.py` den Namen und die Domain auch in Impressum, Datenschutzerklärung,
  AGB, Cookie-Hinweis und Barrierefreiheitserklärung (nur Name und Adressen, kein anderer Inhalt). Nach der Umstellung bitte
  diese Seiten einmal gegenlesen. Die technischen Speicher-Einträge heißen weiter `nalvo-theme` und `nalvo-stats-off`;
  die Datenschutzerklärung nennt sie unter diesen Namen und bleibt damit korrekt.
- **Stand 15.12.2026 abends:** Umgestellt auf **Ruftakt** (ruftakt.de) und **tessaro-studio.de**. Bitte Markenrecherche für „Ruftakt“ und die geänderten Rechtsseiten gegenlesen (nur Name und Adressen wurden ersetzt).

## 24. KI-Telefonassistent (Vapi), angelegt am 16.12.2026

Technik und Einrichtung: `werkzeuge/telefon/ANLEITUNG.md`. Noch ohne Rufnummer, also noch nicht erreichbar.
- **Auftragsverarbeiter:** Vapi (USA), OpenAI (Sprachmodell gpt-4.1, USA), Microsoft Azure (Sprachausgabe), Deepgram (Spracherkennung, USA).
  Vor dem Betrieb AVVs abschließen und die Übermittlung in die USA (DPF/Standardvertragsklauseln) prüfen; Datenschutzerklärung von Ruftakt
  und der Maklerbüros, die Ruftakt einsetzen, um den Telefonassistenten ergänzen.
- **Transparenz:** Der Assistent nennt sich im ersten Satz „digitaler Assistent … künstliche Intelligenz“ (KI-Verordnung Art. 50 Abs. 1).
  Bitte prüfen, ob zusätzlich ein Hinweis auf die Verarbeitung (Link/Ansage zur Datenschutzerklärung) nötig ist.
- **Aufzeichnung:** Vapi zeichnet standardmäßig auf; laut Anleitung Schritt 1 wird das im Dashboard ausgeschaltet. Es entsteht ein
  Text-Transkript, das per E-Mail an das Büro geht (`nalvo/api/anruf.php`) und bei Vapi gespeichert wird. Speicherdauer bei Vapi festlegen.
- **Weiterleitung:** Dringende Anrufe werden an eine Mobilnummer durchgestellt (derzeit die des Inhabers).

## 25. E-Mail-Automatisierung (Postfach-Auswertung), angelegt am 16.12.2026

Technik und Einrichtung: `werkzeuge/postfach/ANLEITUNG.md`, Programm `nalvo/api/postfach.php`. Noch nicht in Betrieb.
- **Verarbeitung von E-Mails Dritter:** Das Programm liest eingehende E-Mails (Interessenten, Mieter, Eigentümer) automatisiert aus,
  ordnet sie zu und zieht Name, Telefonnummer, Objektnummer, Adresse und Terminwünsche heraus. Bitte prüfen, ob die Rechtsgrundlage
  (Art. 6 Abs. 1 lit. b/f DSGVO) ausreicht und ob die Datenschutzerklärung (Ruftakt bzw. der Maklerbüros, die das einsetzen) einen
  Hinweis auf die automatisierte Vorsortierung braucht. Es gibt keine automatisierte Entscheidung: Ein Mensch prüft und sendet jeden Entwurf.
- **Speicherung:** Auf dem Webspace nur Hashwerte der Message-IDs und Ordner-/UID-Nummern mit Datum (`api/data/postfach-stand.php`,
  Löschung nach 60 Tagen), keine Inhalte. Das Postfach-Passwort (App-Passwort) liegt in `api/postfach-config.php` auf dem Server.
- **Entwürfe und Übersicht:** Entwürfe liegen im eigenen Postfach (z. B. iCloud). Die Übersicht geht per E-Mail an den Inhaber und
  enthält Absender, Betreff und erkannte Telefonnummern/Adressen, keine Mailtexte.
- **Keine Weitergabe:** keine externen Dienste, keine KI-Anbieter. Beim Einsatz für Kunden (Maklerbüros) wäre Ruftakt
  Auftragsverarbeiter: AVV mit dem jeweiligen Büro nötig, Hoster (ALL-INKL) als Unterauftragsverarbeiter nennen.
