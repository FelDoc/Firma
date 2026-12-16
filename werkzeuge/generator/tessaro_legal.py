import re
from tessaro_shell import page, pic, I

PAGES_CSS = '\n  <link rel="stylesheet" href="../assets/pages.min.css">'


def _slug(text, used):
    """Sprungmarke aus der Überschrift: „§ 6 Vergütung und Zahlung“ -> „p6-verguetung-und-zahlung“."""
    t = re.sub(r'<[^>]+>', '', text).lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss'), ('§', 'p')):
        t = t.replace(a, b)
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:48].strip('-') or 'abschnitt'
    s, n = t, 2
    while s in used:
        s, n = f'{t}-{n}', n + 1
    used.add(s)
    return s


def sections(body):
    """Nur Layout: teilt den Rechtstext an jeder Überschrift h2 in Abschnitte und baut daraus das Inhaltsverzeichnis.
    Der Text selbst bleibt unverändert; HTML-Kommentare werden vorher geschützt, weil sie Beispiel-Überschriften enthalten.
    Überschriften ohne id bekommen eine Sprungmarke; vorhandene ids (z. B. #statistik) bleiben."""
    keep = []
    def protect(m):
        keep.append(m.group(0))
        return f'\x00{len(keep) - 1}\x00'
    body = re.sub(r'<!--.*?-->', protect, body, flags=re.S)
    stand = ''
    m = re.search(r'\n\s*(<p class="stand">.*?</p>)\s*$', body, flags=re.S)
    if m:
        stand, body = m.group(1), body[:m.start()]
    used = set(re.findall(r'\bid="([^"]+)"', body))
    out, toc = [], []
    for chunk in re.split(r'\n(?=[ \t]*<h2[ >])', body):
        if not chunk.strip():
            continue
        h = re.match(r'\s*<h2( id="([^"]+)")?>(.*?)</h2>(.*)$', chunk, flags=re.S)
        if h:
            hid = h.group(2) or _slug(h.group(3), used)
            toc.append((hid, h.group(3)))
            out.append(f'''          <section class="lsec" aria-labelledby="{hid}">
            <h2 id="{hid}">{h.group(3)}</h2>{h.group(4).rstrip()}
          </section>''')
        else:
            out.append(f'''          <div class="lsec lsec-intro">{chunk.rstrip()}
          </div>''')
    html = '\n'.join(out) + (f'\n          <div class="lsec lsec-end">{stand}</div>' if stand else '')
    html = re.sub('\x00(\\d+)\x00', lambda m: keep[int(m.group(1))], html)
    return html, toc


def legal(slug, title, desc, h1, lead, body):
    text, toc = sections(body)
    items = ''.join(f'<li><a href="#{a}">{t}</a></li>' for a, t in toc)
    main = f'''    <section class="phead phead--paper" aria-labelledby="t">
      <div class="phead-media" aria-hidden="true">{pic('textur-karton', '', '100vw', 'phead-img', eager=True)}</div>
      <div class="wrap phead-grid">
        <h1 id="t"><span class="phead-word" data-enter style="--e:1">{h1}<span class="stone" aria-hidden="true"></span></span></h1>
        <p class="lead" data-enter style="--e:2">{lead}</p>
      </div>
    </section>
    <section class="section legal-section">
      <div class="wrap legal-layout">
        <details class="toc" data-toc>
          <summary>Inhalt dieser Seite</summary>
          <nav aria-label="Inhalt dieser Seite"><ol>{items}</ol></nav>
        </details>
        <script>if(matchMedia('(min-width: 1024px)').matches)document.currentScript.previousElementSibling.open=true</script>
        <div class="legal">
{text}
        </div>
      </div>
    </section>'''
    page(slug, title, desc, main, extra_head=PAGES_CSS)


legal('impressum', 'Impressum', 'Impressum von Tessaro, Inhaber Felix Docter, Bessenbach: Anbieter, Kontakt, Umsatzsteuer, Verantwortlicher nach § 18 MStV und Haftung für Links nach § 5 DDG.', 'Impressum',
      'Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG).', '''
          <h2>Anbieter</h2>
          <address>
            <p>Tessaro<br>
            Inhaber: Felix Docter, Einzelunternehmen (in Anmeldung)<br>
            Haidstraße 5<br>
            63856 Bessenbach<br>
            Deutschland</p>
          </address>

          <h2>Kontakt</h2>
          <p>Telefon: <a href="tel:+491605006190">+49 160 5006190</a><br>
          E-Mail: <a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a></p>

          <!-- USt-IdNr.: Sobald vom Bundeszentralamt für Steuern erteilt, diesen Abschnitt einkommentieren:
          <h2>Umsatzsteuer</h2>
          <p>Umsatzsteuer-Identifikationsnummer gemäß § 27a UStG: DE XXX XXX XXX</p>
          Die Steuernummer gehört nicht ins Impressum. -->

          <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
          <p>Felix Docter, Anschrift wie oben</p>

          <h2>Zielgruppe</h2>
          <p>Unser Angebot richtet sich ausschließlich an Unternehmer im Sinne von § 14 BGB, nicht an Verbraucher.</p>

          <h2>Verbraucherstreitbeilegung</h2>
          <p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>

          <h2>Haftung für Links</h2>
          <p>Unsere Website enthält gegebenenfalls Links zu Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Für diese Inhalte ist der jeweilige Anbieter verantwortlich. Werden uns Rechtsverletzungen bekannt, entfernen wir solche Links umgehend.</p>

          <h2>Schriftarten, Bilder und Bibliotheken</h2>
          <p>Schriftarten: Funnel Display und Funnel Sans, jeweils lizenziert unter der SIL Open Font License 1.1. In den Vorschauen der Design-Stile zusätzlich Bricolage Grotesque, Instrument Sans und Fraunces, ebenfalls unter der SIL Open Font License 1.1.</p>
          <p>Bilder: Die Fotos von Modellen, Steinen und Materialien auf dieser Website sind mit dem KI-Bildwerkzeug von Figma erzeugt. Sie zeigen keine Personen. Grafiken und Website-Vorschauen sind eigene Gestaltungen von Tessaro; es werden keine fremden Fotos verwendet.</p>
          <p>Bibliotheken: three.js (MIT-Lizenz), GSAP (Standard „No Charge“ License) und Lenis (MIT-Lizenz). Schriften, Bibliotheken und Bilder werden von unserem eigenen Server geladen.</p>
          <!-- Bildnachweis: vollständige Liste aller Bilder mit Werkzeug, Modell und Lizenzhinweis in BILDNACHWEIS.md (Projektordner).
               Werden später fremde Fotos verwendet (z. B. Unsplash), hier Quelle und Urheber nennen. -->

          <p class="stand">Stand: Dezember 2026</p>''')


legal('datenschutz', 'Datenschutzerklärung', 'Datenschutzerklärung von Tessaro: welche Daten beim Besuch, über das Kontaktformular und bei Verträgen verarbeitet werden und welche Rechte Sie haben.', 'Datenschutzerklärung',
      'Welche Daten wir verarbeiten, wofür und auf welcher Rechtsgrundlage, nach Art. 13 DSGVO.', '''
          <h2>1. Verantwortlicher</h2>
          <p>Tessaro, Inhaber Felix Docter, Haidstraße 5, 63856 Bessenbach, Deutschland<br>
          Telefon: <a href="tel:+491605006190">+49 160 5006190</a><br>
          E-Mail: <a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a></p>
          <p>Ein Datenschutzbeauftragter ist nicht benannt, da die gesetzlichen Voraussetzungen (§ 38 BDSG) nicht vorliegen.</p>

          <h2>2. Hosting und Server-Logfiles</h2>
          <p>Diese Website wird bei ALL-INKL.COM – Neue Medien Münnich, Inhaber René Münnich, Hauptstraße 68, 02742 Friedersdorf, Deutschland, betrieben. Die Server stehen in Deutschland. Mit dem Hoster besteht ein Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO.</p>
          <p>Beim Aufruf verarbeitet der Hoster automatisch IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, übertragene Datenmenge, Referrer-URL, Browsertyp und Betriebssystem. Das ist technisch nötig, um die Website auszuliefern und vor Angriffen zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse am sicheren Betrieb). Die Logfiles werden gelöscht, sobald sie für diese Zwecke nicht mehr erforderlich sind, sofern sie nicht zur Aufklärung eines Sicherheitsvorfalls benötigt werden.</p>
          <!-- Speicherdauer der Logfiles beim Hoster erfragen und hier konkret nennen (z. B. „nach 7 Tagen“). -->
          <!-- pages-only:start (nur in der Vorab-Version auf GitHub Pages sichtbar; werkzeuge/pages-bauen.py entfernt dort das hidden) -->
          <div class="pages-only" hidden>
            <p><strong>Vorab-Version auf GitHub Pages:</strong> Abweichend von den Angaben oben wird die Vorab-Version dieser Website, die Sie gerade unter feldoc.github.io aufrufen, bei GitHub Pages gehostet, einem Dienst der GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Beim Aufruf verarbeitet GitHub technische Daten wie Ihre IP-Adresse, Datum und Uhrzeit sowie die aufgerufene Seite in Server-Logfiles, um die Seiten auszuliefern und vor Angriffen zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; unser berechtigtes Interesse liegt darin, die Website schon vor dem Umzug zu unserem Hoster in Deutschland zeigen zu können. Dabei können Daten in die USA übermittelt werden. GitHub ist nach dem EU-US Data Privacy Framework zertifiziert; die Übermittlung stützt sich auf den Angemessenheitsbeschluss der EU-Kommission (Art. 45 DSGVO). Die Vorab-Version enthält keine Besucherstatistik, keine Terminbuchung mit Speicherung und kein sendendes Formular. Näheres finden Sie in der <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>.</p>
          </div>
          <!-- pages-only:end -->

          <h2>3. SSL-/TLS-Verschlüsselung</h2>
          <p>Diese Website nutzt eine SSL-/TLS-Verschlüsselung. Sie erkennen sie an „https://“ in der Adresszeile Ihres Browsers.</p>

          <h2>4. Kontaktformular und E-Mail</h2>
          <p>Wenn Sie uns über das Formular schreiben, verarbeiten wir Name, Unternehmen, E-Mail-Adresse und Ihre Nachricht sowie freiwillig Ihre Telefonnummer und das gewünschte Paket. Bei Kontakt per E-Mail oder Telefon verarbeiten wir die Angaben, die Sie uns mitteilen.</p>
          <p>Zweck ist die Bearbeitung Ihrer Anfrage und gegebenenfalls die Erstellung eines Angebots. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, wenn Ihre Anfrage auf einen Vertrag zielt, sonst Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an der Beantwortung von Anfragen).</p>
          <p>Mit einem Häkchen bestätigen Sie, dass Sie als Unternehmer handeln; diese Angabe senden wir mit Ihrer Anfrage, weil sich unser Angebot nur an Unternehmer richtet. Die Angabe zum Unternehmen ist freiwillig. Das Formular wird von einem Skript auf dem Server unseres Hosters verarbeitet und per E-Mail an unser Postfach gesendet. Sie erhalten eine automatische Eingangsbestätigung an die angegebene Adresse. Unser Postfach liegt bei Apple iCloud Mail (Apple Distribution International Ltd., Hollyhill Industrial Estate, Hollyhill, Cork, Irland). Dabei kann eine Übermittlung in die USA nicht ausgeschlossen werden; diese erfolgt auf Grundlage des Angemessenheitsbeschlusses der EU-Kommission (EU-US Data Privacy Framework, Art. 45 DSGVO) bzw. der EU-Standardvertragsklauseln (Art. 46 DSGVO). Zum Schutz vor Spam speichern wir für höchstens eine Stunde einen nicht rückrechenbaren Hashwert Ihrer IP-Adresse, um die Zahl der Anfragen pro Verbindung zu begrenzen (Art. 6 Abs. 1 lit. f DSGVO).</p>
          <p>Wir löschen die Daten, sobald die Anfrage abschließend bearbeitet ist, spätestens nach 6 Monaten, sofern kein Vertrag zustande kommt und keine Aufbewahrungspflichten bestehen.</p>

          <h2>5. Cookies, lokaler Speicher und Besucherstatistik</h2>
          <p>Wir setzen keine Cookies, keine Marketing-Tools und keine Dienste von Drittanbietern ein. Es werden keine Inhalte oder Skripte von Servern Dritter geladen. Für die Reichweitenmessung nutzen wir eine eigene Statistik ohne Cookies (siehe unten). Ein Einwilligungsbanner verwenden wir deshalb nicht. Eine Übersicht aller Einträge, die diese Website auf Ihrem Gerät ablegt, finden Sie unter <a href="../cookies/">Cookies und Speicher</a>.</p>
          <p>Wenn Sie in der Kopfzeile zwischen hellem und dunklem Design umschalten, speichert Ihr Browser diese Auswahl im lokalen Speicher (localStorage) Ihres Geräts. Die Angabe wird nicht an uns übertragen und dient nur dazu, Ihre Auswahl beim nächsten Besuch beizubehalten. Das ist für den von Ihnen gewünschten Dienst unbedingt erforderlich (§ 25 Abs. 2 Nr. 2 TDDDG). Sie können den Eintrag jederzeit über die Einstellungen Ihres Browsers löschen.</p>
          <p>Zusätzlich merkt sich der Browser die Auswahl für die Dauer des geöffneten Fensters im Fensternamen (window.name), damit sie auch beim Wechsel zwischen den Seiten erhalten bleibt, wenn der lokale Speicher gesperrt ist. Auch diese Angabe verlässt Ihr Gerät nicht.</p>
          <p>Damit die Website als App installiert und ohne Internet genutzt werden kann, legt Ihr Browser beim Besuch eine Kopie der Seiten, Schriften und Bilder dieser Website im Speicher Ihres Geräts ab (Service Worker und Cache-Speicher). Dabei werden keine personenbezogenen Daten gespeichert; Formular- und Buchungsangaben sind ausgenommen und werden immer direkt übertragen. Auch dieser Zugriff ist für den von Ihnen gewünschten Dienst unbedingt erforderlich (§ 25 Abs. 2 Nr. 2 TDDDG). Sie können den Speicher in den Einstellungen Ihres Browsers löschen oder die App wie jede andere App entfernen.</p>
          <h3 id="statistik">Eigene Besucherstatistik</h3>
          <p>Um zu erfahren, welche Seiten wie oft aufgerufen werden, zählen wir Seitenaufrufe mit einem eigenen Skript auf dem Server unseres Hosters. Dabei übermittelt Ihr Browser die aufgerufene Seite und, wenn Sie über einen Link auf einer anderen Website zu uns kommen, deren Domainnamen (zum Beispiel „google.de“). Aus der Browserkennung wird nur abgeleitet, ob es sich um ein Mobilgerät handelt; sie wird nicht gespeichert.</p>
          <p>Gespeichert werden ausschließlich Summen je Tag: die Zahl der Aufrufe je Seite, je Herkunfts-Domain und je Gerätetyp. Wir speichern keine IP-Adressen, setzen keine Cookies, vergeben keine Kennung und legen dafür nichts auf Ihrem Gerät ab. Einzelne Besucher lassen sich weder unterscheiden noch wiedererkennen. Die kurzzeitige Verarbeitung Ihrer IP-Adresse beim Abruf übernimmt wie bei jedem Seitenabruf der Hoster (Abschnitt 2); Drittanbieter sind nicht beteiligt.</p>
          <p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; unser berechtigtes Interesse liegt darin, das Angebot bedarfsgerecht zu gestalten. Die Zahlen werden nach 14 Monaten gelöscht. Sendet Ihr Browser „Do Not Track“ oder „Global Privacy Control“, wird nicht gezählt. Sie können der Zählung außerdem jederzeit widersprechen, indem Sie sie unter <a href="../cookies/#statistik">Cookies und Speicher</a> für Ihren Browser abschalten (Art. 21 DSGVO). Diese Entscheidung speichert Ihr Browser im lokalen Speicher (Eintrag „tessaro-stats-off“). In unseren Apps für iOS und Android ist die Statistik nicht enthalten.</p>
          <p><strong>Apps für iOS und Android:</strong> Wenn Sie unsere App aus dem App Store oder von Google Play nutzen, gelten diese Hinweise entsprechend. Die App enthält die Inhalte dieser Website und lädt sie direkt von Ihrem Gerät. Mit unserem Server verbindet sie sich nur, wenn Sie eine Anfrage senden; dabei werden die gleichen Daten verarbeitet wie auf der Website. Die App enthält keine Werbung, kein Tracking und keine Analyse-Tools und fragt keine Berechtigungen wie Standort, Kamera oder Kontakte ab. Beim Herunterladen und Aktualisieren der App verarbeiten Apple (Apple Distribution International Ltd., Irland) bzw. Google (Google Ireland Limited, Irland) Daten in eigener Verantwortung nach ihren Datenschutzbestimmungen.</p>

          <h2>6. Schriftarten</h2>
          <p>Die verwendeten Schriftarten werden von unserem eigenen Server geladen. Es findet keine Verbindung zu Servern von Google oder anderen Drittanbietern statt.</p>

          <h2>7. Kunden- und Vertragsdaten</h2>
          <p>Wenn Sie Kunde werden, verarbeiten wir die zur Vertragsdurchführung erforderlichen Daten (z. B. Firma, Ansprechpartner, Anschrift, Kontakt-, Rechnungs- und Zahlungsdaten) nach Art. 6 Abs. 1 lit. b DSGVO. Rechnungs- und Buchungsbelege bewahren wir nach § 257 HGB und § 147 AO bis zu acht bzw. zehn Jahre auf (Art. 6 Abs. 1 lit. c DSGVO).</p>

          <h2>8. Hosting und Pflege für Kunden</h2>
          <p>Betreiben wir im Rahmen unseres Pflege-Pakets die Website eines Kunden, verarbeiten wir die Daten von deren Besuchern ausschließlich im Auftrag und nach Weisung des Kunden. Verantwortlicher ist dann der Kunde; wir handeln als Auftragsverarbeiter auf Grundlage eines Vertrags nach Art. 28 DSGVO.</p>

          <h2>9. Empfänger Ihrer Daten</h2>
          <p>Wir geben Ihre Daten nur weiter, soweit es für die genannten Zwecke erforderlich ist: an unseren Hoster, unseren E-Mail-Anbieter, gegebenenfalls an unseren Steuerberater sowie an Behörden, wenn wir gesetzlich dazu verpflichtet sind. Ein Verkauf von Daten findet nicht statt. Eine Übermittlung in Länder außerhalb der EU findet nur statt, wenn ein Angemessenheitsbeschluss der EU-Kommission oder geeignete Garantien (z. B. EU-Standardvertragsklauseln) vorliegen.</p>

          <h2>10. Ihre Rechte</h2>
          <p>Sie haben das Recht auf:</p>
          <ul>
            <li>Auskunft (Art. 15 DSGVO)</li>
            <li>Berichtigung (Art. 16 DSGVO)</li>
            <li>Löschung (Art. 17 DSGVO)</li>
            <li>Einschränkung der Verarbeitung (Art. 18 DSGVO)</li>
            <li>Datenübertragbarkeit (Art. 20 DSGVO)</li>
            <li>Widerruf erteilter Einwilligungen mit Wirkung für die Zukunft (Art. 7 Abs. 3 DSGVO)</li>
          </ul>

          <h2>11. Widerspruchsrecht (Art. 21 DSGVO)</h2>
          <p>Soweit wir Daten auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO verarbeiten, können Sie aus Gründen, die sich aus Ihrer besonderen Situation ergeben, jederzeit widersprechen. Wir verarbeiten die Daten dann nicht mehr, es sei denn, wir können zwingende schutzwürdige Gründe nachweisen. Eine formlose Nachricht an die oben genannten Kontaktdaten genügt.</p>

          <h2>12. Beschwerderecht</h2>
          <p>Sie können sich bei einer Datenschutz-Aufsichtsbehörde beschweren. Für uns zuständig ist das Bayerische Landesamt für Datenschutzaufsicht (BayLDA), Promenade 18, 91522 Ansbach, www.lda.bayern.de.</p>

          <h2>13. Automatisierte Entscheidungen</h2>
          <p>Eine automatisierte Entscheidungsfindung einschließlich Profiling im Sinne von Art. 22 DSGVO findet nicht statt.</p>

          <p class="stand">Stand: Dezember 2026</p>''')


legal('agb', 'Allgemeine Geschäftsbedingungen', 'Allgemeine Geschäftsbedingungen von Tessaro für Verträge mit Unternehmern über Websites, Hosting und Pflege: Vertragsschluss, Abnahme, Vergütung und Haftung.', 'Allgemeine Geschäftsbedingungen',
      'Für Verträge mit Unternehmern über Websites, Hosting und Pflege.', '''
          <h2>§ 1 Geltungsbereich</h2>
          <p>(1) Diese AGB gelten für alle Verträge zwischen Tessaro, Inhaber Felix Docter, Haidstraße 5, 63856 Bessenbach („Tessaro“), und seinen Kunden über die Konzeption, Gestaltung und Umsetzung von Websites sowie über Hosting und Pflege.</p>
          <p>(2) Tessaro schließt Verträge ausschließlich mit Unternehmern im Sinne von § 14 BGB, juristischen Personen des öffentlichen Rechts und öffentlich-rechtlichen Sondervermögen.</p>
          <p>(3) Abweichende Bedingungen des Kunden gelten nicht, auch wenn Tessaro ihnen nicht widerspricht. Individuelle Vereinbarungen im Angebot haben Vorrang.</p>

          <h2>§ 2 Vertragsschluss</h2>
          <p>(1) Die Darstellung der Pakete auf der Website ist kein bindendes Angebot. Eine Anfrage über das Kontaktformular ist unverbindlich.</p>
          <p>(2) Der Vertrag kommt zustande, wenn der Kunde ein Angebot von Tessaro in Textform (z. B. per E-Mail) annimmt.</p>
          <p>(3) Ein gesetzliches Widerrufsrecht besteht nicht, da sich das Angebot ausschließlich an Unternehmer richtet. Bei einer Anfrage über das Kontaktformular bestätigt der Kunde, als Unternehmer zu handeln.</p>

          <h2>§ 3 Leistungsumfang</h2>
          <p>(1) Der Leistungsumfang ergibt sich aus dem Angebot und der dort genannten Paketbeschreibung.</p>
          <p>(2) Die Anzahl der im Preis enthaltenen Korrekturschleifen zum Entwurf ist im Angebot festgelegt. Weitere Änderungen und Leistungen außerhalb des Angebots werden nach vorheriger Abstimmung nach Aufwand zu dem im Angebot genannten Stundensatz berechnet.</p>
          <!-- Optional konkret festlegen, z. B.: „Im Preis enthalten sind zwei Korrekturschleifen. Weitere Änderungen werden mit 80 € netto pro Stunde berechnet.“ -->
          <p>(3) Tessaro richtet Impressum und Datenschutzseite technisch ein. Die rechtliche Prüfung dieser und anderer Inhalte ist nicht geschuldet; Tessaro erbringt keine Rechtsberatung. Für die Rechtmäßigkeit der Inhalte und Rechtstexte seiner Website ist der Kunde verantwortlich.</p>

          <h2>§ 4 Mitwirkung des Kunden</h2>
          <p>(1) Der Kunde liefert die benötigten Inhalte (Texte, Bilder, Logo, Zugangsdaten) rechtzeitig und in geeigneter Form.</p>
          <p>(2) Der Kunde versichert, dass er die Rechte an allen gelieferten Inhalten besitzt und deren Nutzung keine Rechte Dritter verletzt. Er stellt Tessaro von Ansprüchen Dritter wegen solcher Rechtsverletzungen frei, einschließlich angemessener Kosten der Rechtsverteidigung, soweit er die Verletzung zu vertreten hat.</p>
          <p>(3) Verzögert sich die Mitwirkung, verschieben sich vereinbarte Termine angemessen. Ruht ein Projekt aus Gründen, die der Kunde zu vertreten hat, länger als 8 Wochen, darf Tessaro die bis dahin erbrachten Leistungen abrechnen.</p>

          <h2>§ 5 Abnahme</h2>
          <p>(1) Nach Fertigstellung stellt Tessaro die Website zur Abnahme bereit. Der Kunde prüft sie innerhalb von 14 Tagen und erklärt die Abnahme oder teilt wesentliche Mängel in Textform mit.</p>
          <p>(2) Die Website gilt als abgenommen, wenn der Kunde sie nicht innerhalb dieser Frist unter Angabe mindestens eines Mangels verweigert (§ 640 Abs. 2 BGB) oder wenn er sie ohne Vorbehalt veröffentlicht.</p>

          <h2>§ 6 Vergütung und Zahlung</h2>
          <p>(1) Es gelten die im Angebot genannten Preise. Alle Preise verstehen sich netto zuzüglich der gesetzlichen Umsatzsteuer.</p>
          <p>(2) 50 % der Vergütung sind bei Auftragserteilung fällig, 50 % nach Abnahme. Rechnungen sind innerhalb von 14 Tagen ohne Abzug zu zahlen.</p>
          <p>(3) Das Entgelt für Hosting und Pflege ist monatlich im Voraus fällig.</p>
          <p>(4) Der Kunde kann den Vertrag über die Erstellung der Website bis zur Abnahme jederzeit kündigen (§ 648 BGB). Tessaro berechnet dann die bis zur Kündigung erbrachten Leistungen anteilig nach der vereinbarten Vergütung; eine Vergütung für noch nicht erbrachte Leistungen verlangt Tessaro nicht.</p>
          <p>(5) Übersteigt eine bereits gezahlte Anzahlung den Wert der erbrachten Leistungen, erstattet Tessaro den Unterschied innerhalb von 14 Tagen nach Zugang der Abrechnung.</p>
          <p>(6) Das Recht beider Seiten zur Kündigung aus wichtigem Grund bleibt unberührt. Kündigungen bedürfen der Textform.</p>

          <h2>§ 7 Nutzungsrechte</h2>
          <p>(1) Mit vollständiger Zahlung erhält der Kunde an der für ihn erstellten Website das einfache, zeitlich und räumlich unbeschränkte Recht, sie für eigene Zwecke zu nutzen und zu ändern. Bis dahin ist die Nutzung nur widerruflich gestattet.</p>
          <p>(2) Für eingesetzte Fremdbestandteile (z. B. Open-Source-Software, Schriften, lizenzierte Bilder) gelten die jeweiligen Lizenzbedingungen. Tessaro weist den Kunden auf wesentliche Einschränkungen hin.</p>
          <p>(3) Entwürfe, die nicht umgesetzt werden, sowie allgemeine Vorlagen und Werkzeuge von Tessaro verbleiben bei Tessaro.</p>

          <h2>§ 8 Hosting und Pflege</h2>
          <p>(1) Das Pflege-Paket umfasst die im Angebot beschriebenen Leistungen, insbesondere Hosting, technische Updates, Backups, SSL-Zertifikat und kleinere Änderungen im vereinbarten Umfang.</p>
          <p>(2) Es kann von beiden Seiten mit einer Frist von einem Monat zum Monatsende in Textform gekündigt werden. Auf Wunsch übergibt Tessaro nach Vertragsende die Website-Dateien.</p>
          <p>(3) Im Voraus gezahlte Entgelte für Zeiträume nach Vertragsende erstattet Tessaro anteilig innerhalb von 14 Tagen nach Vertragsende.</p>
          <p>(3) Für die Verarbeitung personenbezogener Daten im Auftrag des Kunden schließen die Parteien einen Vertrag nach Art. 28 DSGVO.</p>

          <h2>§ 9 Gewährleistung</h2>
          <p>(1) Tessaro gewährleistet, dass die Website zum Zeitpunkt der Abnahme in den aktuellen Versionen der gängigen Browser (Chrome, Safari, Firefox, Edge) und auf gängigen Mobilgeräten funktioniert. Spätere Änderungen von Browsern oder Drittdiensten sind nicht erfasst.</p>
          <p>(2) Bei Mängeln hat Tessaro zunächst das Recht zur Nacherfüllung. Schlägt diese fehl, kann der Kunde nach den gesetzlichen Vorschriften mindern oder zurücktreten.</p>
          <p>(3) Mängelansprüche verjähren in einem Jahr ab Abnahme. Dies gilt nicht bei Vorsatz, Arglist und für Ansprüche nach § 10 Abs. 1.</p>

          <h2>§ 10 Haftung</h2>
          <p>(1) Tessaro haftet unbeschränkt bei Vorsatz und grober Fahrlässigkeit, bei Verletzung des Lebens, des Körpers oder der Gesundheit, nach dem Produkthaftungsgesetz sowie im Umfang einer übernommenen Garantie.</p>
          <p>(2) Bei leicht fahrlässiger Verletzung einer wesentlichen Vertragspflicht ist die Haftung auf den vertragstypischen, vorhersehbaren Schaden begrenzt. Im Übrigen ist die Haftung für leichte Fahrlässigkeit ausgeschlossen.</p>
          <p>(3) Für Datenverlust haftet Tessaro nur in dem Umfang, der bei ordnungsgemäßer Datensicherung entstanden wäre.</p>

          <h2>§ 11 Referenzen</h2>
          <p>Tessaro darf die erstellte Website mit Namen und Logo des Kunden im eigenen Portfolio zeigen und im Footer einen unauffälligen Hinweis „Website von Tessaro“ setzen. Der Kunde kann beidem jederzeit in Textform widersprechen.</p>

          <h2>§ 12 Schlussbestimmungen</h2>
          <p>(1) Es gilt das Recht der Bundesrepublik Deutschland unter Ausschluss des UN-Kaufrechts.</p>
          <p>(2) Ist der Kunde Kaufmann, juristische Person des öffentlichen Rechts oder öffentlich-rechtliches Sondervermögen, ist ausschließlicher Gerichtsstand der Sitz von Tessaro.</p>
          <p>(3) Sollte eine Bestimmung unwirksam sein, bleibt die Wirksamkeit der übrigen unberührt. Es gilt dann die gesetzliche Regelung.</p>

          <p class="stand">Stand: Dezember 2026</p>''')


legal('cookies', 'Cookies und Speicher', 'Welche Einträge die Website von Tessaro auf Ihrem Gerät ablegt: keine Cookies, keine Drittanbieter, eine eigene anonyme Besucherstatistik zum Abschalten.', 'Cookies und Speicher',
      'Diese Website setzt keine Cookies. Hier steht vollständig, was sie trotzdem auf Ihrem Gerät ablegt, warum, und wie Sie es löschen.', '''
          <h2>Auf einen Blick</h2>
          <ul>
            <li>Diese Website setzt <strong>keine Cookies</strong>.</li>
            <li>Sie lädt <strong>keine Inhalte oder Skripte von Drittanbietern</strong>: keine Google-Schriften, keine Karten, keine Videos, keine Social-Media-Knöpfe, keine Werbung.</li>
            <li>Es gibt <strong>kein Tracking</strong> über Websites hinweg und keine Profile.</li>
            <li>Besucherzahlen ermitteln wir mit einer <strong>eigenen, anonymen Statistik ohne Cookies</strong>, die Sie unten abschalten können.</li>
          </ul>
          <p>Ein Einwilligungsbanner verwenden wir deshalb nicht. Die rechtlichen Einzelheiten stehen in der <a href="../datenschutz/">Datenschutzerklärung</a>.</p>

          <h2>Was auf Ihrem Gerät gespeichert wird</h2>
          <p>Die folgenden Einträge legt Ihr Browser an. Sie verlassen Ihr Gerät nicht und werden nicht an uns übertragen. Sie dienen nur der von Ihnen aufgerufenen Darstellung und Nutzung der Website (§ 25 Abs. 2 Nr. 2 TDDDG).</p>
          <div class="store-list">
            <div class="store-item">
              <h3>tessaro-theme</h3>
              <dl><div><dt>Speicherort</dt><dd>Lokaler Speicher (localStorage)</dd></div><div><dt>Zweck</dt><dd>Merkt sich Ihre Wahl zwischen hellem und dunklem Design. Wird erst angelegt, wenn Sie den Schalter in der Kopfzeile benutzen.</dd></div><div><dt>Dauer</dt><dd>Bis Sie den Eintrag löschen</dd></div></dl>
            </div>
            <div class="store-item">
              <h3>tessaro-theme (Fenstername)</h3>
              <dl><div><dt>Speicherort</dt><dd>Fenstername (window.name)</dd></div><div><dt>Zweck</dt><dd>Wie oben, damit die Wahl beim Seitenwechsel erhalten bleibt, falls der lokale Speicher gesperrt ist.</dd></div><div><dt>Dauer</dt><dd>Bis Sie das Fenster schließen</dd></div></dl>
            </div>
            <div class="store-item">
              <h3>tessaro-stats-off</h3>
              <dl><div><dt>Speicherort</dt><dd>Lokaler Speicher (localStorage)</dd></div><div><dt>Zweck</dt><dd>Nur wenn Sie die Besucherstatistik unten abschalten: merkt sich diese Entscheidung.</dd></div><div><dt>Dauer</dt><dd>Bis Sie die Statistik wieder einschalten oder den Eintrag löschen</dd></div></dl>
            </div>
            <div class="store-item">
              <h3>Cache „tessaro-1“</h3>
              <dl><div><dt>Speicherort</dt><dd>Cache-Speicher (Service Worker)</dd></div><div><dt>Zweck</dt><dd>Kopie der Seiten, Schriften und Bilder dieser Website, damit sie als App installiert und ohne Internet genutzt werden kann. Enthält keine personenbezogenen Daten und keine Formulareingaben.</dd></div><div><dt>Dauer</dt><dd>Bis Sie ihn löschen; bei Aktualisierungen der Website wird er ersetzt</dd></div></dl>
            </div>
          </div>

          <h2 id="statistik">Besucherstatistik</h2>
          <p>Wir zählen, welche Seiten wie oft aufgerufen werden und von welcher Website Besucher kommen (nur der Domainname). Gespeichert werden nur Summen je Tag, keine IP-Adressen und keine Kennungen. Bei „Do Not Track“ oder „Global Privacy Control“ wird nicht gezählt. In den Apps für iOS und Android ist die Statistik nicht enthalten.</p>
          <div class="stats-box">
            <p id="stats-status" role="status" aria-live="polite">Die Einstellung lässt sich nur mit eingeschaltetem JavaScript ändern. Ohne JavaScript wird ohnehin nicht gezählt.</p>
            <button class="btn ghost" type="button" id="stats-toggle">Statistik für diesen Browser abschalten</button>
          </div>

          <h2>Einträge löschen</h2>
          <p>Sie können alle Einträge jederzeit in den Einstellungen Ihres Browsers löschen, meist unter „Datenschutz“ oder „Website-Daten“ beim Eintrag dieser Website. Haben Sie die Website als App installiert, entfernen Sie sie wie jede andere App.</p>

          <h2>Inhalte von Drittanbietern</h2>
          <p>Wir binden keine Inhalte anderer Anbieter ein. Verweise auf andere Websites, etwa auf die Datenschutz-Aufsichtsbehörde, sind einfache Links: Erst wenn Sie einen solchen Link anklicken, verbindet sich Ihr Browser mit der anderen Website. Dort gelten deren Datenschutzbestimmungen.</p>

          <p class="stand">Stand: Dezember 2026</p>''')

legal('barrierefreiheit', 'Barrierefreiheit', 'Erklärung zur Barrierefreiheit der Website von Tessaro: was umgesetzt ist, bekannte Einschränkungen und wie Sie eine Barriere melden.', 'Barrierefreiheit',
      'Was auf dieser Website für die Barrierefreiheit getan wurde, wo es Einschränkungen gibt und wie Sie eine Barriere melden.', '''
          <p>Wir möchten, dass alle Menschen diese Website nutzen können. Sie wurde nach den Web Content Accessibility Guidelines (WCAG) 2.2, Stufe AA, gestaltet und auf dieser Grundlage geprüft.</p>

          <h2>Was umgesetzt ist</h2>
          <ul><li>Alle Funktionen lassen sich mit der Tastatur bedienen; der Fokus ist immer sichtbar.</li><li>Ein Link „Zum Inhalt springen“ am Seitenanfang überspringt die Navigation.</li><li>Texte haben einen Kontrast von mindestens 4,5 : 1 (große Schrift 3 : 1), in hellem und dunklem Design, auch über Fotos.</li><li>Bilder und Grafiken haben Textalternativen; rein dekorative Elemente werden von Screenreadern übergangen.</li><li>Formularfelder haben sichtbare Beschriftungen; Fehler werden direkt am Feld beschrieben und vorgelesen.</li><li>Knöpfe, Formularfelder und die Links in Navigation, Menü und Fußzeile sind mindestens 44 × 44 Pixel groß und klar beschriftet. Links im Fließtext sind unterstrichen und so groß wie der umgebende Text.</li><li>Die Seiten funktionieren ab 320 Pixel Breite und bei 200 % Vergrößerung ohne seitliches Scrollen.</li><li>Bewegungen und Animationen entfallen, wenn Ihr Gerät „Bewegung reduzieren“ eingestellt hat.</li></ul>

          <h2>Bekannte Einschränkungen</h2>
          <ul><li>Die 3D-Szene mit den neun Steinen auf der Startseite und die Website-Vorschauen sind Grafiken. Sie haben eine Textbeschreibung; ihr Inhalt ist für die Nutzung der Website nicht nötig.</li><li>Die 3D-Szene entfällt bei „Bewegung reduzieren“; dann zeigt die Startseite stattdessen ein Foto.</li></ul>

          <h2>Wie geprüft wurde</h2>
          <p>Selbstbewertung im Dezember 2026: automatisierte Prüfung aller Seiten mit dem Werkzeug axe-core in hellem und dunklem Design, ergänzt um Tests mit der Tastatur, bei 320 bis 1440 Pixel Breite und mit der Einstellung „Bewegung reduzieren“. Eine Prüfung durch eine externe Stelle hat nicht stattgefunden.</p>

          <h2>Rechtlicher Rahmen</h2>
          <p>Das Barrierefreiheitsstärkungsgesetz (BFSG) gilt für bestimmte Produkte und Dienstleistungen für Verbraucher. Unser Angebot richtet sich ausschließlich an Unternehmer. Diese Erklärung geben wir freiwillig ab.</p>

          <h2>Barriere melden</h2>
          <p>Ist Ihnen eine Barriere aufgefallen oder brauchen Sie Informationen in einer anderen Form? Schreiben Sie an <a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a> oder rufen Sie an: <a href="tel:+491605006190">+49 160 5006190</a>. Wir antworten so schnell wie möglich und beheben die Barriere, wenn es uns möglich ist.</p>

          <p class="stand">Stand: Dezember 2026</p>''')
