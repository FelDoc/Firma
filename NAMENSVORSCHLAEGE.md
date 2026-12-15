# Neuer Name für Nalvo, neue Domain für Tessaro

**Entscheidung des Inhabers (15.12.2026): Ruftakt (ruftakt.de) und tessaro-studio.de. Umgestellt am selben Tag.**

Stand: 15.12.2026. Domain-Abfragen über die offiziellen Register (DENIC für .de, Verisign für .com).
„Frei“ heißt: am 15.12.2026 nicht registriert. Das kann sich jederzeit ändern, deshalb die gewählte Domain bald sichern.

## Warum

- **nalvo.de** ist registriert und zeigt die Website von „nalvo IT Solutions“, also eine IT-Firma mit demselben Namen.
  Neben der Domain spricht auch die Verwechslungsgefahr für einen neuen Namen. Abgewandelte Formen wie
  „Nalvio“ oder „Nalveo“ (beide .de frei) sind deshalb nicht empfohlen.
- **tessaro.de** ist registriert (Familien-Website „Familie Tessaro“, seit mindestens 2018, bei IONOS). Tessaro ist ein
  Familienname; den Studionamen behalten und eine andere Domain wählen ist möglich (unten).

## Vorschläge für Nalvo

Geprüft: .de und .com frei, und eine kurze Websuche fand keine Firma, die den Namen für Telefonie oder
Immobiliendienste nutzt. Eine Markenrecherche (DPMA, EUIPO; Klassen 9, 35, 38, 42) ersetzt das nicht.

| Name | .de | .com | Gedanke | Einschätzung |
|---|---|---|---|---|
| **Ruftakt** | frei | frei | Anrufe werden im Takt angenommen, nichts bleibt liegen | **Empfehlung**: kurz, eigenständig, als Marke eher eintragbar als ein reines Sachwort |
| Anrufkontor | frei | frei | „Kontor“ passt zur Welt „Abendbüro mit Exposé“ | gut lesbar, etwas lang |
| Zweitleitung | frei | frei | die zweite Leitung, die abnimmt, wenn das Büro besetzt ist | sehr verständlich, als Wort aber beschreibend (schwerer als Marke zu schützen) |
| Maklerruf | frei | frei | sagt sofort, worum es geht | beschreibend, als Wortmarke kaum schützbar |
| Ankerruf | frei | frei | verlässlicher Anlaufpunkt | eigenständig, Bezug zur Telefonie weniger direkt |
| Merkruf | frei | frei | ein Anruf, den sich jemand merkt und notiert | eigenständig, ungewohnt |
| Telkora | frei | vergeben | Kunstwort im Klang von Nalvo | Logo und Klang ändern sich kaum; .com nicht verfügbar |
| Leitora | frei | vergeben | Kunstwort aus „Leitung“ | wie Telkora |

Nicht verfügbar (.de vergeben), damit niemand doppelt sucht: Rufwerk, Anrufwerk, Sprechwerk, Rufkontor, Vorzimmer,
Rufdesk, Objektruf, Maklerstimme, Rufbereit, Rufzeit, Anrufbar, Telvo, Telano, Kalvo, Valno, Nolva, Sekretaria.

## Domain für Tessaro (Name bleibt)

| Domain | .de |
|---|---|
| **tessaro-studio.de** | frei (Empfehlung: passt zu „Webdesign-Studio“; auch tessaro-studio.com frei) |
| studio-tessaro.de | frei |
| tessaro-webdesign.de | frei |
| tessaro-design.de | frei |

Hinweis: Weil Tessaro ein Familienname ist, ist ein Konflikt mit der Familien-Website unwahrscheinlich. Die Markenrecherche
gilt trotzdem auch für Tessaro.

## Umstellen

Wenn Name und Domain feststehen (siehe auch `HOSTING-ALL-INKL.md`, Schritt 0):

```bash
python3 werkzeuge/marke-umbenennen.py nalvo --name Ruftakt --domain ruftakt.de --ausfuehren
```

```bash
python3 werkzeuge/marke-umbenennen.py tessaro --domain tessaro-studio.de --ausfuehren
```

Getestet am 15.12.2026 an einer Kopie: danach steht der alte Name auf keiner Seite mehr. Es bleiben nur technische
Kennungen (Ordner `nalvo/`, Speicher-Einträge `nalvo-theme`/`nalvo-stats-off`, die die Datenschutzerklärung korrekt nennt).
Logo und Icons enthalten keinen Schriftzug; og-image, PWA-Screenshots und Store-Grafiken müssen neu gerendert werden.
