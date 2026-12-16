import re
from nalvo_shell import page
from nalvo_pages import sub_hero, datasheet, HEAD_CSS


def _slug(text):
    t = re.sub(r'<[^>]+>', '', text).lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss'), ('§', '')):
        t = t.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def _toc(body):
    """Vergibt Anker an die Abschnittsüberschriften (vorhandene bleiben) und baut daraus das Inhaltsverzeichnis.
    Der Text der Rechtsseiten bleibt unverändert."""
    items, used = [], set(re.findall(r'id="([^"]+)"', body))

    def add(m):
        attrs, label = m.group(1), m.group(2)
        hid = re.search(r'id="([^"]+)"', attrs)
        if hid:
            hid = hid.group(1)
        else:
            hid = _slug(label) or 'abschnitt'
            while hid in used:
                hid += '-2'
            used.add(hid)
            attrs += f' id="{hid}"'
        plain = re.sub(r'<[^>]+>', '', label)
        num = re.match(r'^(§\s*\d+|\d+\.)\s+(.*)$', plain)
        if num:
            entry = f'<span class="toc-no">{num.group(1).rstrip(".")}</span>{num.group(2)}'
        else:
            entry = plain
        items.append(f'<li><a href="#{hid}">{entry}</a></li>')
        return f'<h2{attrs}>{label}</h2>'

    # Überschriften in HTML-Kommentaren (z. B. vorgemerkte USt-IdNr.) bleiben unberührt
    parts = re.split(r'(<!--.*?-->)', body, flags=re.S)
    body = ''.join(x if x.startswith('<!--') else re.sub(r'<h2([^>]*)>(.*?)</h2>', add, x) for x in parts)
    return body, '\n'.join('              ' + i for i in items)


# Seitenkopf je Rechtsseite: ruhiges Motiv (dekorativ), Datenblatt mit Stand und Zahl der Abschnitte
PHOTOS = {'impressum': 'raum-hauseingang', 'datenschutz': 'detail-tuerklinke', 'agb': 'raum-schlafzimmer',
          'cookies': 'raum-fensterbank-hof', 'barrierefreiheit': 'raum-flur'}


def legal(slug, title, desc, h1, body):
    body, toc = _toc(body)
    n = toc.count('<li>')
    sheet = datasheet([('Stand', 'Dezember 2026'), ('Abschnitte', str(n))])
    main = sub_hero(h1, '', PHOTOS[slug], '', sheet, variant='calm') + f'''
    <section class="legal-section">
      <div class="wrap legal-grid">
        <nav class="legal-toc" aria-label="Inhalt dieser Seite">
          <p class="toc-title">Inhalt</p>
          <ol>
{toc}
          </ol>
        </nav>
        <div class="legal">
{body}
        </div>
      </div>
    </section>'''
    page(slug, title, desc, main, extra_head=HEAD_CSS)


legal('impressum', 'Impressum', 'Impressum von Ruftakt nach § 5 DDG: Inhaber Felix Docter, Anschrift in Bessenbach, Telefon und E-Mail, Verantwortlicher nach § 18 MStV und Zielgruppe.', 'Impressum', '''
          <h2>Angaben gemäß § 5 DDG</h2>
          <address>
            <p>Ruftakt<br>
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
          Bei Kleinunternehmerregelung ohne USt-IdNr. bleibt der Abschnitt weg. Die Steuernummer gehört nicht ins Impressum. -->

          <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
          <p>Felix Docter, Anschrift wie oben</p>

          <h2>Zielgruppe</h2>
          <p>Unser Angebot richtet sich ausschließlich an Unternehmer im Sinne von § 14 BGB, nicht an Verbraucher.</p>

          <h2>Verbraucherstreitbeilegung</h2>
          <p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>

          <h2>Haftung für Links</h2>
          <p>Unsere Website enthält gegebenenfalls Links zu Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Für diese Inhalte ist der jeweilige Anbieter verantwortlich. Werden uns Rechtsverletzungen bekannt, entfernen wir solche Links umgehend.</p>

          <h2>Schriftarten, Bilder und Bibliotheken</h2>
          <p>Schriftarten: Archivo und Geist Mono, jeweils lizenziert unter der SIL Open Font License 1.1.</p>
          <p>Bilder: Die Fotos auf dieser Website sind mit dem KI-Bildwerkzeug von Figma erzeugt und zeigen keine Personen. Herkunft und Werkzeug jedes Bildes halten wir in einem Bildnachweis fest. Alle Grafiken, Symbole und nachgebauten Programmansichten sind eigene Gestaltungen von Ruftakt.</p>
          <p>Bibliotheken: Für Bewegungen und weiches Scrollen nutzen wir GSAP (Standard „No Charge“ License) und Lenis (MIT-Lizenz). Beide liegen auf unserem eigenen Server.</p>

          <p class="stand">Stand: Dezember 2026</p>''')


legal('datenschutz', 'Datenschutzerklärung', 'Datenschutzerklärung von Ruftakt: welche Daten bei Website, Terminbuchung, Sprechtest und KI-Telefonie verarbeitet werden.', 'Datenschutzerklärung', '''
          <p>Mit dieser Datenschutzerklärung informieren wir Sie nach Art. 13 und 14 DSGVO darüber, welche personenbezogenen Daten wir beim Besuch dieser Website und bei der Zusammenarbeit mit uns verarbeiten, zu welchem Zweck und auf welcher Rechtsgrundlage.</p>

          <h2>1. Verantwortlicher</h2>
          <p>Ruftakt, Inhaber Felix Docter<br>
          Haidstraße 5, 63856 Bessenbach, Deutschland<br>
          Telefon: <a href="tel:+491605006190">+49 160 5006190</a><br>
          E-Mail: <a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a></p>
          <p>Ein Datenschutzbeauftragter ist nicht benannt, da die gesetzlichen Voraussetzungen (§ 38 BDSG) nicht vorliegen.</p>

          <h2>2. Hosting und Server-Logfiles</h2>
          <p>Diese Website wird bei ALL-INKL.COM – Neue Medien Münnich, Inhaber René Münnich, Hauptstraße 68, 02742 Friedersdorf, Deutschland, betrieben. Die Server stehen in Deutschland. Mit dem Hoster haben wir einen Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO geschlossen.</p>
          <p>Beim Aufruf der Website verarbeitet der Hoster automatisch Daten, die Ihr Browser übermittelt: IP-Adresse, Datum und Uhrzeit des Abrufs, aufgerufene Seite, übertragene Datenmenge, Referrer-URL, Browsertyp und Betriebssystem. Diese Daten sind technisch erforderlich, um die Website auszuliefern und ihre Sicherheit zu gewährleisten, etwa zur Abwehr von Angriffen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; unser berechtigtes Interesse liegt im sicheren und stabilen Betrieb der Website. Die Logfiles werden gelöscht, sobald sie für diesen Zweck nicht mehr erforderlich sind, sofern sie nicht zur Aufklärung eines konkreten Sicherheitsvorfalls benötigt werden.</p>
          <!-- Speicherdauer der Logfiles bei ALL-INKL erfragen und hier konkret nennen (z. B. „nach 7 Tagen“). -->
          <!-- pages-only:start (nur in der Vorab-Version auf GitHub Pages sichtbar; werkzeuge/pages-bauen.py entfernt dort das hidden) -->
          <div class="pages-only" hidden>
            <p><strong>Vorab-Version auf GitHub Pages:</strong> Abweichend von den Angaben oben wird die Vorab-Version dieser Website, die Sie gerade unter feldoc.github.io aufrufen, bei GitHub Pages gehostet, einem Dienst der GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Beim Aufruf verarbeitet GitHub technische Daten wie Ihre IP-Adresse, Datum und Uhrzeit sowie die aufgerufene Seite in Server-Logfiles, um die Seiten auszuliefern und vor Angriffen zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; unser berechtigtes Interesse liegt darin, die Website schon vor dem Umzug zu unserem Hoster in Deutschland zeigen zu können. Dabei können Daten in die USA übermittelt werden. GitHub ist nach dem EU-US Data Privacy Framework zertifiziert; die Übermittlung stützt sich auf den Angemessenheitsbeschluss der EU-Kommission (Art. 45 DSGVO). Die Vorab-Version enthält keine Besucherstatistik, keine Terminbuchung mit Speicherung und kein sendendes Formular. Näheres finden Sie in der <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>.</p>
          </div>
          <!-- pages-only:end -->

          <h2>3. SSL-/TLS-Verschlüsselung</h2>
          <p>Diese Website nutzt aus Sicherheitsgründen eine SSL-/TLS-Verschlüsselung. Eine verschlüsselte Verbindung erkennen Sie an „https://“ in der Adresszeile Ihres Browsers.</p>

          <h2>4. Terminbuchung über unsere Website</h2>
          <p>Wenn Sie über das Formular einen Beratungstermin buchen, verarbeiten wir Ihren Namen, Ihre E-Mail-Adresse, den gewählten Termin und das Thema. Freiwillig können Sie Ihre Telefonnummer und eine Nachricht angeben. Die Angaben werden in einer Datei auf dem Server unseres Hosters gespeichert und per E-Mail an uns übermittelt; Sie erhalten eine Bestätigung mit Kalenderdatei (.ics) an Ihre E-Mail-Adresse. Anderen Besuchern zeigen wir nur an, dass ein Zeitfenster belegt ist, nicht von wem.</p>
          <p>Zweck ist die Vereinbarung und Durchführung des Gesprächs. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (vorvertragliche Maßnahmen auf Ihre Anfrage). Ohne Name, E-Mail-Adresse und Terminwahl können wir die Buchung nicht durchführen. Mit einem Häkchen bestätigen Sie außerdem, dass Sie als Unternehmer handeln; diese Angabe speichern wir zusammen mit der Buchung, weil sich unser Angebot nur an Unternehmer richtet.</p>
          <p>Die Buchungsdaten werden 90 Tage nach dem Termin automatisch gelöscht. Kommt ein Vertrag zustande, gelten die Fristen aus Abschnitt 8.</p>
          <p>Buchungsbenachrichtigungen empfangen wir in unserem E-Mail-Postfach und tragen Termine in unseren Kalender ein. Beide Dienste werden von Apple Distribution International Ltd., Hollyhill Industrial Estate, Hollyhill, Cork, Irland (iCloud), bereitgestellt. Dabei kann eine Übermittlung in die USA nicht ausgeschlossen werden; diese erfolgt auf Grundlage des Angemessenheitsbeschlusses der EU-Kommission (EU-US Data Privacy Framework, Art. 45 DSGVO) bzw. der EU-Standardvertragsklauseln (Art. 46 DSGVO).</p>
          <p>Das Formular enthält ein für Menschen unsichtbares Feld und eine Zeitprüfung zur Abwehr automatisierter Spam-Einträge. Dafür werden keine zusätzlichen personenbezogenen Daten erhoben.</p>

          <h2>5. Kontakt per E-Mail oder Telefon</h2>
          <p>Wenn Sie uns per E-Mail oder Telefon kontaktieren, verarbeiten wir Ihre Angaben (z. B. Name, Kontaktdaten, Inhalt der Anfrage), um Ihr Anliegen zu bearbeiten. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, wenn Ihre Anfrage auf einen Vertrag zielt, sonst Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an der Beantwortung von Anfragen). Wir löschen die Daten, sobald die Anfrage abschließend bearbeitet ist und keine Aufbewahrungspflichten entgegenstehen.</p>

          <h2 id="sprechtest">6. Sprechtest</h2>
          <p>Der Sprechtest nutzt die Vorlesefunktion Ihres Browsers (Web Speech API). Wir speichern den eingegebenen Text nicht und erhalten ihn auch nicht. Je nach Browser und gewählter Stimme kann der Text zur Sprachausgabe an den Browser-Hersteller übermittelt werden, etwa bei als „Online“ oder „Google“ gekennzeichneten Stimmen. Darauf haben wir keinen Einfluss; Sie können stattdessen eine lokale Stimme Ihres Geräts wählen.</p>

          <h2>7. Cookies, lokaler Speicher und Besucherstatistik</h2>
          <p>Wir setzen keine Cookies, keine Marketing-Tools und keine Dienste von Drittanbietern ein. Es werden keine Inhalte oder Skripte von Servern Dritter geladen. Für die Reichweitenmessung nutzen wir eine eigene Statistik ohne Cookies (siehe unten). Ein Einwilligungsbanner verwenden wir deshalb nicht. Eine Übersicht aller Einträge, die diese Website auf Ihrem Gerät ablegt, finden Sie unter <a href="../cookies/">Cookies und Speicher</a>.</p>
          <p>Wenn Sie über den Schalter in der Kopfzeile zwischen hellem und dunklem Design wechseln, speichern wir Ihre Auswahl im lokalen Speicher Ihres Browsers (Eintrag „nalvo-theme“). Die Angabe verlässt Ihr Gerät nicht und dient nur dazu, Ihre gewünschte Darstellung beizubehalten. Dieser Zugriff auf Ihr Endgerät ist nach § 25 Abs. 2 Nr. 2 TDDDG ohne Einwilligung zulässig, da er für den von Ihnen ausdrücklich gewünschten Dienst unbedingt erforderlich ist. Sie können den Eintrag jederzeit über die Browsereinstellungen löschen.</p>
          <p>Zusätzlich merkt sich der Browser die Auswahl für die Dauer des geöffneten Fensters im Fensternamen (window.name), damit sie auch beim Wechsel zwischen den Seiten erhalten bleibt, wenn der lokale Speicher gesperrt ist. Auch diese Angabe verlässt Ihr Gerät nicht.</p>
          <p>Damit die Website als App installiert und ohne Internet genutzt werden kann, legt Ihr Browser beim Besuch eine Kopie der Seiten, Schriften und Bilder dieser Website im Speicher Ihres Geräts ab (Service Worker und Cache-Speicher). Dabei werden keine personenbezogenen Daten gespeichert; Formular- und Buchungsangaben sind ausgenommen und werden immer direkt übertragen. Auch dieser Zugriff ist für den von Ihnen gewünschten Dienst unbedingt erforderlich (§ 25 Abs. 2 Nr. 2 TDDDG). Sie können den Speicher in den Einstellungen Ihres Browsers löschen oder die App wie jede andere App entfernen.</p>
          <h3 id="statistik">Eigene Besucherstatistik</h3>
          <p>Um zu erfahren, welche Seiten wie oft aufgerufen werden, zählen wir Seitenaufrufe mit einem eigenen Skript auf dem Server unseres Hosters. Dabei übermittelt Ihr Browser die aufgerufene Seite und, wenn Sie über einen Link auf einer anderen Website zu uns kommen, deren Domainnamen (zum Beispiel „google.de“). Aus der Browserkennung wird nur abgeleitet, ob es sich um ein Mobilgerät handelt; sie wird nicht gespeichert.</p>
          <p>Gespeichert werden ausschließlich Summen je Tag: die Zahl der Aufrufe je Seite, je Herkunfts-Domain und je Gerätetyp. Wir speichern keine IP-Adressen, setzen keine Cookies, vergeben keine Kennung und legen dafür nichts auf Ihrem Gerät ab. Einzelne Besucher lassen sich weder unterscheiden noch wiedererkennen. Die kurzzeitige Verarbeitung Ihrer IP-Adresse beim Abruf übernimmt wie bei jedem Seitenabruf der Hoster (Abschnitt 2); Drittanbieter sind nicht beteiligt.</p>
          <p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; unser berechtigtes Interesse liegt darin, das Angebot bedarfsgerecht zu gestalten. Die Zahlen werden nach 14 Monaten gelöscht. Sendet Ihr Browser „Do Not Track“ oder „Global Privacy Control“, wird nicht gezählt. Sie können der Zählung außerdem jederzeit widersprechen, indem Sie sie unter <a href="../cookies/#statistik">Cookies und Speicher</a> für Ihren Browser abschalten (Art. 21 DSGVO). Diese Entscheidung speichert Ihr Browser im lokalen Speicher (Eintrag „nalvo-stats-off“). In unseren Apps für iOS und Android ist die Statistik nicht enthalten.</p>
          <p><strong>Apps für iOS und Android:</strong> Wenn Sie unsere App aus dem App Store oder von Google Play nutzen, gelten diese Hinweise entsprechend. Die App enthält die Inhalte dieser Website und lädt sie direkt von Ihrem Gerät. Mit unserem Server verbindet sie sich nur, wenn Sie einen Termin buchen; dabei werden die gleichen Daten verarbeitet wie auf der Website. Die App enthält keine Werbung, kein Tracking und keine Analyse-Tools und fragt keine Berechtigungen wie Standort, Kamera oder Kontakte ab. Beim Herunterladen und Aktualisieren der App verarbeiten Apple (Apple Distribution International Ltd., Irland) bzw. Google (Google Ireland Limited, Irland) Daten in eigener Verantwortung nach ihren Datenschutzbestimmungen.</p>

          <h2>8. Kunden- und Vertragsdaten</h2>
          <p>Wenn Sie Kunde werden, verarbeiten wir die zur Vertragsdurchführung erforderlichen Daten (z. B. Firma, Ansprechpartner, Anschrift, Kontaktdaten, Rechnungs- und Zahlungsdaten). Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO. Rechnungs- und Buchungsbelege bewahren wir nach den handels- und steuerrechtlichen Vorgaben (§ 257 HGB, § 147 AO) bis zu acht bzw. zehn Jahre auf; Rechtsgrundlage dafür ist Art. 6 Abs. 1 lit. c DSGVO.</p>

          <h2>9. Daten von Anrufern und E-Mail-Absendern unserer Kunden</h2>
          <p>Wenn Sie einen Betrieb anrufen oder ihm schreiben, der Ruftakt einsetzt, verarbeiten wir Ihre Angaben (z. B. Telefonnummer, Name, Anliegen, Gesprächsinhalt, Terminwunsch) ausschließlich im Auftrag und nach Weisung dieses Betriebs. Verantwortlicher im Sinne der DSGVO ist dann dieser Betrieb, nicht Ruftakt. Wir handeln als Auftragsverarbeiter auf Grundlage eines Vertrags nach Art. 28 DSGVO. Informationen zur Verarbeitung und zu Ihren Rechten erhalten Sie beim jeweiligen Betrieb; an uns gerichtete Anfragen leiten wir dorthin weiter.</p>
          <p>Der KI-Assistent gibt sich zu Beginn jedes Gesprächs als KI zu erkennen (Art. 50 Abs. 1 KI-Verordnung). Gespräche werden nur aufgezeichnet, wenn der Anrufer zuvor ausdrücklich eingewilligt hat.</p>

          <h2>10. Schriftarten</h2>
          <p>Die verwendeten Schriftarten werden von unserem eigenen Server geladen. Es findet keine Verbindung zu Servern von Google oder anderen Drittanbietern statt.</p>
          <p>Auch die Skripte für Bewegungen (GSAP, Lenis) und alle Bilder laden wir von unserem eigenen Server. Dabei werden keine Daten an Dritte übermittelt.</p>

          <h2>11. Empfänger Ihrer Daten</h2>
          <p>Wir geben Ihre Daten nur weiter, soweit dies für die genannten Zwecke erforderlich ist: an unseren Hoster, unseren E-Mail- und Kalenderanbieter, gegebenenfalls an unseren Steuerberater sowie an Behörden, wenn wir gesetzlich dazu verpflichtet sind. Ein Verkauf von Daten findet nicht statt.</p>

          <h2>12. Ihre Rechte</h2>
          <p>Sie haben gegenüber uns folgende Rechte hinsichtlich Ihrer personenbezogenen Daten:</p>
          <ul>
            <li>Auskunft (Art. 15 DSGVO)</li>
            <li>Berichtigung (Art. 16 DSGVO)</li>
            <li>Löschung (Art. 17 DSGVO)</li>
            <li>Einschränkung der Verarbeitung (Art. 18 DSGVO)</li>
            <li>Datenübertragbarkeit (Art. 20 DSGVO)</li>
            <li>Widerruf erteilter Einwilligungen mit Wirkung für die Zukunft (Art. 7 Abs. 3 DSGVO)</li>
          </ul>
          <p><strong>Widerspruchsrecht (Art. 21 DSGVO):</strong> Soweit wir Daten auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO verarbeiten, können Sie aus Gründen, die sich aus Ihrer besonderen Situation ergeben, jederzeit widersprechen. Wir verarbeiten die Daten dann nicht mehr, es sei denn, wir können zwingende schutzwürdige Gründe nachweisen.</p>
          <p>Für die Ausübung Ihrer Rechte genügt eine formlose Nachricht an die oben genannten Kontaktdaten.</p>

          <h2>13. Beschwerderecht bei einer Aufsichtsbehörde</h2>
          <p>Sie haben das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren. Für uns zuständig ist das Bayerische Landesamt für Datenschutzaufsicht (BayLDA), Promenade 18, 91522 Ansbach, <a href="https://www.lda.bayern.de" rel="noopener">www.lda.bayern.de</a>.</p>

          <h2>14. Automatisierte Entscheidungen</h2>
          <p>Eine automatisierte Entscheidungsfindung einschließlich Profiling im Sinne von Art. 22 DSGVO findet nicht statt.</p>

          <p class="stand">Stand: Dezember 2026</p>''')


legal('agb', 'Allgemeine Geschäftsbedingungen', 'Allgemeine Geschäftsbedingungen von Ruftakt für Verträge mit Unternehmern über KI-Telefonie, E-Mail-Automatisierung und CRM-Anbindung.', 'Allgemeine Geschäftsbedingungen', '''
          <p>Ruftakt, Inhaber Felix Docter, Haidstraße 5, 63856 Bessenbach (nachfolgend „Ruftakt“)</p>

          <h2>§ 1 Geltungsbereich</h2>
          <p>(1) Diese AGB gelten für alle Verträge über Leistungen von Ruftakt, insbesondere KI-Telefonie, E-Mail-Automatisierung und deren Anbindung an Systeme des Kunden (z. B. CRM).</p>
          <p>(2) Ruftakt schließt Verträge ausschließlich mit Unternehmern im Sinne von § 14 BGB, juristischen Personen des öffentlichen Rechts und öffentlich-rechtlichen Sondervermögen. Verträge mit Verbrauchern werden nicht geschlossen.</p>
          <p>(3) Abweichende oder ergänzende Bedingungen des Kunden werden nicht Vertragsbestandteil, auch wenn Ruftakt ihnen nicht ausdrücklich widerspricht. Individuelle Vereinbarungen im Angebot haben Vorrang vor diesen AGB.</p>

          <h2>§ 2 Vertragsschluss</h2>
          <p>(1) Die Darstellung der Leistungen auf der Website ist kein bindendes Angebot. Ein über die Website gebuchter Beratungstermin ist unverbindlich und kostenlos.</p>
          <p>(2) Der Vertrag kommt zustande, wenn der Kunde ein Angebot von Ruftakt in Textform (z. B. per E-Mail) annimmt oder Ruftakt einen Auftrag des Kunden in Textform bestätigt.</p>
          <p>(3) Ein gesetzliches Widerrufsrecht besteht nicht, da sich das Angebot ausschließlich an Unternehmer richtet. Bei Online-Buchung eines Beratungstermins bestätigt der Kunde, als Unternehmer zu handeln.</p>

          <h2>§ 3 Leistungen</h2>
          <p>(1) Art und Umfang der Leistungen ergeben sich aus dem jeweiligen Angebot. Dazu gehören in der Regel die Einrichtung des KI-Assistenten (Begrüßung, Wissensbasis, Gesprächsabläufe, Weiterleitungsregeln), der laufende Betrieb sowie die vereinbarten Anbindungen.</p>
          <p>(2) Ruftakt setzt für die Leistungserbringung Dienste Dritter ein, etwa für Telefonie, Spracherkennung, Sprachausgabe und Sprachmodelle. Ruftakt bemüht sich um eine hohe Verfügbarkeit. Eine bestimmte Verfügbarkeit ist nur geschuldet, wenn sie im Angebot ausdrücklich vereinbart ist. Ausfälle bei Telekommunikationsnetzen oder Drittanbietern, die Ruftakt nicht zu vertreten hat, sowie angekündigte Wartungsarbeiten gelten nicht als Leistungsmangel.</p>
          <p>(3) Ruftakt darf die eingesetzte Technik und Drittanbieter wechseln, soweit der vereinbarte Leistungsumfang dadurch nicht wesentlich beeinträchtigt wird und datenschutzrechtliche Vorgaben eingehalten werden.</p>

          <h2>§ 4 Besonderheiten beim Einsatz künstlicher Intelligenz</h2>
          <p>(1) Der KI-Assistent arbeitet auf Basis statistischer Sprachmodelle. Trotz sorgfältiger Einrichtung kann er Anliegen falsch verstehen oder unzutreffende Antworten geben. Ruftakt schuldet keine fehlerfreie Gesprächsführung. Der Kunde prüft die übermittelten Gesprächszusammenfassungen und Termine in angemessener Weise.</p>
          <p>(2) Der KI-Assistent erteilt keine verbindlichen Zusagen, Preisangebote oder Rechts-, Steuer- oder Finanzauskünfte im Namen des Kunden, sofern dies nicht ausdrücklich vereinbart und vom Kunden freigegeben ist.</p>
          <p>(3) Der KI-Assistent gibt sich gegenüber Anrufern zu Beginn jedes Gesprächs als KI zu erkennen (Art. 50 Abs. 1 KI-Verordnung). Der Kunde wird nicht verlangen, diesen Hinweis zu entfernen.</p>
          <p>(4) Gespräche werden nur aufgezeichnet oder wörtlich gespeichert, wenn der Kunde dies beauftragt und der Anrufer vorher ausdrücklich eingewilligt hat (§ 201 StGB, Art. 6 DSGVO).</p>

          <h2>§ 5 Mitwirkungspflichten des Kunden</h2>
          <p>(1) Der Kunde stellt alle für die Einrichtung erforderlichen Informationen, Zugänge und Freigaben rechtzeitig bereit, insbesondere Inhalte für die Wissensbasis, Öffnungszeiten, Ansprechpartner sowie die Rufumleitung bei seinem Telefonanbieter.</p>
          <p>(2) Der Kunde ist für die Richtigkeit der von ihm gelieferten Inhalte verantwortlich und stellt sicher, dass er zu deren Nutzung berechtigt ist.</p>
          <p>(3) Der Kunde informiert seine Anrufer und Kontakte in seiner eigenen Datenschutzerklärung über den Einsatz von Ruftakt (Art. 13 DSGVO).</p>
          <p>(4) Verzögerungen, die auf fehlender oder verspäteter Mitwirkung beruhen, verlängern vereinbarte Fristen angemessen.</p>

          <h2>§ 6 Vergütung und Zahlung</h2>
          <p>(1) Die Vergütung ergibt sich aus dem Angebot, in der Regel bestehend aus einer einmaligen Einrichtungspauschale und einer monatlichen Grundgebühr, gegebenenfalls zuzüglich nutzungsabhängiger Entgelte (z. B. Gesprächsminuten).</p>
          <!-- Bei Kleinunternehmerregelung den folgenden Satz ersetzen durch: „Gemäß § 19 UStG wird keine Umsatzsteuer berechnet.“ -->
          <p>(2) Alle Preise verstehen sich netto zuzüglich der gesetzlichen Umsatzsteuer.</p>
          <p>(3) Die Einrichtungspauschale ist mit Vertragsschluss fällig, monatliche Entgelte jeweils im Voraus. Rechnungen sind innerhalb von 14 Tagen ohne Abzug zu zahlen.</p>
          <p>(4) Gerät der Kunde mit einer Zahlung mehr als 30 Tage in Verzug, darf Ruftakt die Leistungen nach vorheriger Ankündigung in Textform mit einer Frist von 7 Tagen vorübergehend einstellen. Die Pflicht zur Zahlung der Grundgebühr bleibt bestehen.</p>
          <p>(5) Im Voraus gezahlte Entgelte für Zeiträume nach Vertragsende erstattet Ruftakt anteilig innerhalb von 14 Tagen nach Vertragsende.</p>

          <h2>§ 7 Laufzeit und Kündigung</h2>
          <p>(1) Laufzeit und Kündigungsfristen ergeben sich aus dem Angebot. Ist nichts vereinbart, läuft der Vertrag auf unbestimmte Zeit und kann von beiden Seiten mit einer Frist von einem Monat zum Monatsende gekündigt werden.</p>
          <p>(2) Das Recht zur außerordentlichen Kündigung aus wichtigem Grund bleibt unberührt.</p>
          <p>(3) Kündigungen bedürfen der Textform.</p>
          <p>(4) Nach Vertragsende stellt Ruftakt dem Kunden auf Wunsch die bei Ruftakt gespeicherten Daten des Kunden in einem gängigen Format zur Verfügung und löscht sie anschließend gemäß dem Auftragsverarbeitungsvertrag.</p>
          <p>(5) Kündigt der Kunde, bevor die Einrichtung abgeschlossen ist, berechnet Ruftakt die bis dahin erbrachten Einrichtungsleistungen anteilig nach der vereinbarten Einrichtungspauschale. Einen darüber hinaus bereits gezahlten Betrag erstattet Ruftakt innerhalb von 14 Tagen.</p>

          <h2>§ 8 Datenschutz und Auftragsverarbeitung</h2>
          <p>(1) Soweit Ruftakt personenbezogene Daten im Auftrag des Kunden verarbeitet (z. B. Daten von Anrufern), ist der Kunde Verantwortlicher und Ruftakt Auftragsverarbeiter. Die Parteien schließen hierzu vor Beginn der Verarbeitung einen Vertrag nach Art. 28 DSGVO, der auch die eingesetzten Unterauftragsverarbeiter benennt.</p>
          <p>(2) Ruftakt trifft angemessene technische und organisatorische Maßnahmen zum Schutz der Daten (Art. 32 DSGVO).</p>

          <h2>§ 9 Vertraulichkeit</h2>
          <p>Beide Parteien behandeln alle nicht öffentlich bekannten Informationen der anderen Partei, die sie im Rahmen der Zusammenarbeit erhalten, vertraulich. Diese Pflicht gilt über das Vertragsende hinaus.</p>

          <h2>§ 10 Nutzungsrechte</h2>
          <p>(1) Der Kunde erhält für die Vertragsdauer ein einfaches, nicht übertragbares Recht, die vereinbarten Leistungen für eigene geschäftliche Zwecke zu nutzen.</p>
          <p>(2) Von Ruftakt entwickelte Konfigurationen, Gesprächsabläufe, Vorlagen und Software bleiben im Eigentum von Ruftakt. Inhalte und Daten des Kunden verbleiben beim Kunden.</p>

          <h2>§ 11 Haftung</h2>
          <p>(1) Ruftakt haftet unbeschränkt bei Vorsatz und grober Fahrlässigkeit, bei Verletzung des Lebens, des Körpers oder der Gesundheit, nach dem Produkthaftungsgesetz sowie im Umfang einer übernommenen Garantie.</p>
          <p>(2) Bei leicht fahrlässiger Verletzung einer wesentlichen Vertragspflicht, deren Erfüllung die ordnungsgemäße Durchführung des Vertrags überhaupt erst ermöglicht und auf deren Einhaltung der Kunde regelmäßig vertrauen darf, ist die Haftung auf den vertragstypischen, vorhersehbaren Schaden begrenzt. Im Übrigen ist die Haftung für leichte Fahrlässigkeit ausgeschlossen.</p>
          <p>(3) Für den Verlust von Daten haftet Ruftakt nur in dem Umfang, der bei ordnungsgemäßer Datensicherung durch den Kunden entstanden wäre.</p>
          <p>(4) Die Haftungsbeschränkungen gelten auch zugunsten von Erfüllungsgehilfen von Ruftakt.</p>

          <h2>§ 12 Referenznennung</h2>
          <p>Ruftakt darf den Kunden nur mit dessen vorheriger Zustimmung als Referenz nennen. Die Zustimmung kann jederzeit mit Wirkung für die Zukunft widerrufen werden.</p>

          <h2>§ 13 Änderungen dieser AGB</h2>
          <p>Ruftakt kann diese AGB für laufende Verträge mit Wirkung für die Zukunft ändern, soweit dies aus sachlichem Grund (z. B. Gesetzesänderungen) erforderlich ist und der Kunde nicht unangemessen benachteiligt wird. Änderungen werden mindestens sechs Wochen vor Inkrafttreten in Textform mitgeteilt. Widerspricht der Kunde nicht innerhalb dieser Frist, gelten sie als angenommen; auf diese Folge weist Ruftakt in der Mitteilung gesondert hin. Im Fall des Widerspruchs kann jede Partei den Vertrag zum Inkrafttreten der Änderung kündigen.</p>

          <h2>§ 14 Schlussbestimmungen</h2>
          <p>(1) Es gilt das Recht der Bundesrepublik Deutschland unter Ausschluss des UN-Kaufrechts.</p>
          <p>(2) Ist der Kunde Kaufmann, juristische Person des öffentlichen Rechts oder öffentlich-rechtliches Sondervermögen, ist ausschließlicher Gerichtsstand für alle Streitigkeiten aus diesem Vertrag der Sitz von Ruftakt.</p>
          <p>(3) Sollte eine Bestimmung dieser AGB unwirksam sein, bleibt die Wirksamkeit der übrigen Bestimmungen unberührt. An die Stelle der unwirksamen Bestimmung tritt die gesetzliche Regelung.</p>

          <p class="stand">Stand: Dezember 2026</p>''')


legal('cookies', 'Cookies und Speicher', 'Welche Einträge die Website von Ruftakt auf Ihrem Gerät ablegt: keine Cookies, keine Drittanbieter, eine eigene anonyme Besucherstatistik zum Abschalten.', 'Cookies und Speicher', '''
          <p>Diese Website setzt keine Cookies. Hier steht vollständig, was sie trotzdem auf Ihrem Gerät ablegt, warum, und wie Sie es löschen.</p>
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
              <h3>nalvo-theme</h3>
              <dl><div><dt>Speicherort</dt><dd>Lokaler Speicher (localStorage)</dd></div><div><dt>Zweck</dt><dd>Merkt sich Ihre Wahl zwischen hellem und dunklem Design. Wird erst angelegt, wenn Sie den Schalter in der Kopfzeile benutzen.</dd></div><div><dt>Dauer</dt><dd>Bis Sie den Eintrag löschen</dd></div></dl>
            </div>
            <div class="store-item">
              <h3>nalvo-theme (Fenstername)</h3>
              <dl><div><dt>Speicherort</dt><dd>Fenstername (window.name)</dd></div><div><dt>Zweck</dt><dd>Wie oben, damit die Wahl beim Seitenwechsel erhalten bleibt, falls der lokale Speicher gesperrt ist.</dd></div><div><dt>Dauer</dt><dd>Bis Sie das Fenster schließen</dd></div></dl>
            </div>
            <div class="store-item">
              <h3>nalvo-stats-off</h3>
              <dl><div><dt>Speicherort</dt><dd>Lokaler Speicher (localStorage)</dd></div><div><dt>Zweck</dt><dd>Nur wenn Sie die Besucherstatistik unten abschalten: merkt sich diese Entscheidung.</dd></div><div><dt>Dauer</dt><dd>Bis Sie die Statistik wieder einschalten oder den Eintrag löschen</dd></div></dl>
            </div>
            <div class="store-item">
              <h3>Cache „nalvo-1“</h3>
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

legal('barrierefreiheit', 'Barrierefreiheit', 'Erklärung zur Barrierefreiheit der Website von Ruftakt: was umgesetzt ist, bekannte Einschränkungen und wie Sie eine Barriere melden.', 'Barrierefreiheit', '''
          <p>Wir möchten, dass alle Menschen diese Website nutzen können. Sie wurde nach den Web Content Accessibility Guidelines (WCAG) 2.2, Stufe AA, gestaltet und auf dieser Grundlage geprüft.</p>

          <h2>Was umgesetzt ist</h2>
          <ul><li>Alle Funktionen lassen sich mit der Tastatur bedienen; der Fokus ist immer sichtbar.</li><li>Ein Link „Zum Inhalt springen“ am Seitenanfang überspringt die Navigation.</li><li>Texte haben einen Kontrast von mindestens 4,5 : 1, in hellem und dunklem Design.</li><li>Bilder und Grafiken haben Textalternativen; rein dekorative Elemente werden von Screenreadern übergangen.</li><li>Formularfelder haben sichtbare Beschriftungen; Fehler werden direkt am Feld beschrieben und vorgelesen.</li><li>Knöpfe, Formularfelder und die Links in Menü und Fußzeile sind mindestens 44 × 44 Pixel groß und klar beschriftet; Kontrollkästchen lassen sich über ihre ganze Beschriftung anklicken. Links im Fließtext sind unterstrichen und so hoch wie die Textzeile.</li><li>Die Seiten funktionieren ab 320 Pixel Breite und bei 200 % Vergrößerung ohne seitliches Scrollen.</li><li>Bewegungen und Animationen entfallen, wenn Ihr Gerät „Bewegung reduzieren“ eingestellt hat.</li></ul>

          <h2>Bekannte Einschränkungen</h2>
          <ul><li>Die nachgebauten Programmansichten (Anruf-Fenster, Postfach, Anrufprotokoll) sind Beispiele. Ihr Inhalt ist auch als Text verfügbar; die Ansichten zeigen keine echten Daten.</li><li>Der Sprechtest nutzt die Vorlesefunktion Ihres Browsers. Welche Stimmen verfügbar sind und wie sie klingen, hängt vom Gerät ab.</li><li>Die Terminauswahl ist mit Tastatur und Screenreader bedienbar; alternativ können Sie einen Termin per E-Mail oder Telefon vereinbaren.</li></ul>

          <h2>Wie geprüft wurde</h2>
          <p>Selbstbewertung im Dezember 2026: automatisierte Prüfung aller Seiten mit dem Werkzeug axe-core in hellem und dunklem Design, ergänzt um Tests mit der Tastatur, bei 320 bis 1440 Pixel Breite und mit der Einstellung „Bewegung reduzieren“. Eine Prüfung durch eine externe Stelle hat nicht stattgefunden.</p>

          <h2>Rechtlicher Rahmen</h2>
          <p>Das Barrierefreiheitsstärkungsgesetz (BFSG) gilt für bestimmte Produkte und Dienstleistungen für Verbraucher. Unser Angebot richtet sich ausschließlich an Unternehmer. Diese Erklärung geben wir freiwillig ab.</p>

          <h2>Barriere melden</h2>
          <p>Ist Ihnen eine Barriere aufgefallen oder brauchen Sie Informationen in einer anderen Form? Schreiben Sie an <a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a> oder rufen Sie an: <a href="tel:+491605006190">+49 160 5006190</a>. Wir antworten so schnell wie möglich und beheben die Barriere, wenn es uns möglich ist.</p>

          <p class="stand">Stand: Dezember 2026</p>''')
