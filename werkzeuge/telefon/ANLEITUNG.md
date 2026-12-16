# Ruftakt KI-Telefonassistent – Einrichtung

Stand: 16.12.2026. Der Assistent ist in Vapi angelegt und getestet. Es fehlt nur noch eine Telefonnummer.

## Was schon fertig ist

| Teil | Wo | ID / Datei |
|---|---|---|
| Assistent „Ruftakt Makler-Assistent (Demo)“ | Vapi → Assistants | `822c5d3c-c4a1-4a74-9fc1-75d7efe8d66e` |
| Werkzeug „dringend_durchstellen“ (Weiterleitung an +49 160 5006190) | Vapi → Tools | `b0d94796-d25c-468f-93d9-2d6956c1812a` |
| Werkzeug „gespraech_beenden“ | Vapi → Tools | `82098727-d06b-4287-a02f-99f1d806bdb8` |
| Systemanweisung (Quelle, bei Änderungen hier pflegen und in Vapi einfügen) | Repository | `werkzeuge/telefon/prompt.md` |
| Testfälle (Besichtigung, Wasserschaden, Drängler) | Vapi → Simulations, Ordner `ruftakt/demo` | 3 Simulationen |
| Gesprächsnotiz per E-Mail nach jedem Anruf | Website | `nalvo/api/anruf.php` |

Einstellungen: Deutsch (Spracherkennung Deepgram nova-3 `de`, Stimme Azure `de-DE-KatjaNeural`), Sprachmodell OpenAI gpt-4.1
(Temperatur 0,3), meldet sich als KI, erfindet keine Objekte/Preise/Termine, nimmt Name, bestätigte Rückrufnummer, Objekt,
Anliegen, Terminwunsch und Rückrufzeit auf, stellt nur Dringendes durch.

## Schritt 1 – Pflicht: Aufzeichnung ausschalten (1 Minute)

Vapi zeichnet Gespräche standardmäßig auf. Die Website und der Assistent sagen „keine Aufzeichnung“. Das Werkzeug, mit dem
der Assistent angelegt wurde, kann diese Einstellung nicht setzen, deshalb einmal von Hand:

Vapi-Dashboard → Assistants → „Ruftakt Makler-Assistent (Demo)“ → Reiter **Advanced** (bzw. „Artifacts“) →
**Recording** ausschalten → **Publish**. Dort zusätzlich, falls angeboten: „End Call Message“ =
„Vielen Dank für Ihren Anruf. Auf Wiederhören.“, „Max Duration“ = 600 s, „Silence Timeout“ = 30 s.

## Schritt 2 – Die Nummer eintragen

Es gibt zwei Wege. Beide enden damit, dass unter Vapi → Phone Numbers eine Nummer steht, bei der als Assistent
„Ruftakt Makler-Assistent (Demo)“ ausgewählt ist.

**A) Kostenlos, nur zum Ausprobieren:** Vapi → Phone Numbers → „Create Phone Number“ → kostenlose Vapi-Nummer.
Das ist eine US-Nummer und nimmt nur eingehende Anrufe an. Anrufe aus Deutschland dorthin kosten Auslandsgebühren beim eigenen Anbieter.

**B) Für den echten Betrieb (deutsche Nummer, kostenpflichtig beim Anbieter):** Eine deutsche Rufnummer bei Telnyx, Twilio
oder DIDWW besorgen (Ortsnummer in DE erfordert dort einen Adressnachweis) und in Vapi → Phone Numbers → „Import“ eintragen.
Danach Assistent auswählen. Mit so einer Nummer kann Vapi auch selbst anrufen (Test-Anruf, siehe unten).

**Rufumleitung:** Damit Anrufer die eigene Büronummer behalten, beim eigenen Telefonanbieter eine Rufumleitung auf die neue
Nummer einrichten, z. B. „bei Nichtmelden nach 20 Sekunden“ oder „bei besetzt“. Beim Handy geht das meist per Code:
`**61*<neue Nummer>#` (bei Nichtmelden), `**67*<neue Nummer>#` (bei besetzt), Rücknahme mit `##61#` bzw. `##67#`.

## Schritt 3 – Gesprächsnotiz per E-Mail aktivieren (wenn ruftakt.de online ist)

1. Ein Geheimnis erzeugen (mind. 24 Zeichen), z. B. am Rechner: `python3 -c "import secrets;print(secrets.token_urlsafe(32))"`.
2. Datei `nalvo/api/anruf-geheimnis.php` anlegen mit dem Inhalt `<?php return 'DAS-GEHEIMNIS';` und mit hochladen
   (sie ist in `.gitignore` und `.htaccess` gesperrt, kommt also nie ins öffentliche Repository und ist von außen nicht abrufbar).
3. Vapi → Assistant → **Server URL**: `https://ruftakt.de/api/anruf.php`, Feld **Secret** (bzw. Header `X-Vapi-Secret`): dasselbe Geheimnis.
   Unter „Server Messages“ muss `end-of-call-report` angehakt sein.
4. Nach jedem Anruf kommt eine Mail an `owner_email` aus `nalvo/api/config.php` mit Zeit, Dauer, Rufnummer, ob durchgestellt
   wurde, und dem Gesprächsverlauf als Text (keine Tonaufnahme).

## Test-Anruf

- **Ohne Nummer:** Im Vapi-Dashboard beim Assistenten oben „Talk“ (Web-Anruf im Browser, Mikrofon) – kostet nur Vapi-Guthaben.
- **Mit Nummer A:** die Vapi-Nummer anrufen.
- **Mit Nummer B:** Vapi kann den Test-Anruf selbst auf das Handy +49 160 5006190 (oder 06022 812185) starten:
  Vapi → Calls → „Create Call“ → Assistent und eigene Nummer wählen, Kundennummer eintragen. Oder Claude in einem neuen Chat
  darum bitten („Test-Anruf über Vapi auf meine Handynummer“) – das Werkzeug `create_call` ist vorhanden.

## Für ein echtes Maklerbüro anpassen

In `werkzeuge/telefon/prompt.md` die Rolle (Büroname statt „Demo-Büro von Ruftakt“), die Begrüßung (`firstMessage`) und
das Durchstell-Ziel im Werkzeug „dringend_durchstellen“ ändern. Die Sätze „Es gibt keine echten Objekte …“ nur entfernen,
wenn eine echte Objektliste angebunden ist. Danach die Testfälle in Vapi erneut laufen lassen.

## Rechtliches (siehe RECHTLICHE-PRUEFLISTE.md, Punkt 24)

Vapi, OpenAI, Microsoft (Azure Sprachausgabe) und Deepgram verarbeiten die Gesprächsinhalte, teils in den USA.
Vor dem echten Betrieb: AVVs, Datenschutzerklärung, Hinweis zu Beginn des Gesprächs (ist im Begrüßungssatz enthalten).
