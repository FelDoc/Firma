from nalvo_shell import I, page, CTA
from nalvo_home import CLOSING


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items) + '</ul>'


# ---------------- Leistungen ----------------
def spec(items):
    """Leistungsumfang als Liste zwischen Haarlinien."""
    return '<ul class="spec">' + ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items) + '</ul>'


def module(anchor, title, text, items, visual, extra=''):
    return f'''        <article class="module" id="{anchor}" aria-labelledby="{anchor}-t">
          <h2 id="{anchor}-t">{title}</h2>
          <div class="module-text">
            <p>{text}</p>
            {spec(items)}{extra}
          </div>
          <figure class="module-visual">
            <div aria-hidden="true">{visual}</div>
            <figcaption>Beispiel mit Musterdaten</figcaption>
          </figure>
        </article>'''


MOD_TEL = module('telefonie', 'KI-Telefonie',
    'Nalvo beantwortet eingehende Anrufe rund um die Uhr. Es erfasst Name, Anliegen und Rückrufnummer, beantwortet Standardfragen und trägt Termine ein. Dringende Anliegen gehen direkt an einen Mitarbeiter.',
    ["Begrüßung mit Ihrem Firmennamen und offenem KI-Hinweis", "Name, Objekt oder Thema und Rückrufnummer als strukturierte Notiz", "Antworten auf Standardfragen aus Ihrer Wissensbasis", "Besichtigungen und Rückrufe direkt im Kalender", "Durchstellen nach Ihren Regeln, wenn es dringend ist"],
    f'''<div class="mini">
              <div class="mini-row"><span class="mini-icon ring">{I['phone']}</span><span><b>Eingehender Anruf</b><small>Nalvo nimmt an · 00:38</small></span><span class="tag teal">Live</span></div>
              <div class="field-line"><span>Name</span>Jonas Weber</div>
              <div class="field-line"><span>Anliegen</span>Gewerbefläche, Bürohaus am Markt</div>
              <div class="field-line"><span>Rückruf</span>Morgen zwischen 9 und 11 Uhr</div>
              <div class="field-line"><span>Nächster Schritt</span>Rückruf im Kalender eingetragen</div>
            </div>''',
    f'''
            <p class="module-link"><a class="text-link" href="#anrufe"><span>Ein Tag am Telefon im Beispiel</span>{I['arrow']}</a></p>''')

MOD_MAIL = module('e-mail', 'E-Mail-Automatisierung',
    'Eingehende E-Mails werden erkannt, nach Thema sortiert und mit einem Antwortentwurf versehen. Routinefälle lassen sich automatisch beantworten, alles Wichtige bleibt bei Ihnen zur Freigabe.',
    ["Sortierung nach Thema, zum Beispiel Exposé, Besichtigung, Mieteranliegen", "Antwortentwurf zu jeder Mail, in Ihrem Ton", "Automatische Antwort nur für Fälle, die Sie freigeben", "Wichtiges bleibt markiert, bis Sie es abschicken"],
    f'''<div class="mini">
              <div class="crm-head"><span class="mini-icon">{I['mail']}</span>Posteingang<span class="tag">Heute</span></div>
              <div class="inbox-row"><b>Exposé-Anfrage Gartenstraße</b><small>Automatisch beantwortet, Exposé angehängt</small><span class="tag teal">Erledigt</span></div>
              <div class="inbox-row"><b>Frage zur Nebenkostenabrechnung</b><small>Antwortentwurf liegt bereit</small><span class="tag warn">Freigabe</span></div>
              <div class="inbox-row"><b>Besichtigung verschieben</b><small>Zwei neue Termine vorgeschlagen</small><span class="tag">Termin</span></div>
              <div class="inbox-row"><b>Kaufpreisangebot Einfamilienhaus</b><small>Wichtig, wartet auf Sie</small><span class="tag warn">Freigabe</span></div>
            </div>''',
    f'''
            <p class="module-link"><a class="text-link" href="../#postfach"><span>Postfach-Vorschau auf der Startseite ansehen</span>{I['arrow']}</a></p>''')

MOD_CRM = module('crm', 'Anbindung an Ihr CRM',
    'Gesprächsnotizen, Kontakte und Termine landen direkt in Ihrem Kundenverwaltungssystem. Mit der geplanten Anbindung entfällt das Abtippen, und im CRM steht, wer angerufen hat und warum.',
    ["Neue Kontakte mit Telefonnummer und Anliegen", "Gesprächsnotiz am richtigen Objekt", "Termine im Kalender Ihres Systems", "Zusätzlich jede Notiz per E-Mail an Sie"],
    f'''<div class="mini">
              <div class="crm-head"><span class="mini-icon">{I['db']}</span>Neuer Eintrag<span class="tag">CRM</span></div>
              <div class="field-line"><span>Kontakt</span>Anna Berger, Mobil</div>
              <div class="field-line"><span>Objekt</span>3-Zimmer-Wohnung, Gartenstraße</div>
              <div class="field-line"><span>Notiz</span>Möchte die Wohnung diese Woche ansehen.</div>
              <div class="field-line"><span>Termin</span>Donnerstag, 17:30 Uhr</div>
              <div class="field-line"><span>Quelle</span>Anruf, angenommen von Nalvo</div>
            </div>''',
    '''
            <p class="badge-planned"><i aria-hidden="true"></i>Erster Anschluss geplant: onOffice enterprise</p>''')

INDEX = [('telefonie', 'KI-Telefonie'), ('anrufe', 'Ein Tag am Telefon'), ('e-mail', 'E-Mail-Automatisierung'), ('crm', 'CRM-Anbindung')]
index_links = '\n'.join(f'          <li><a href="#{a}">{t}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg></a></li>' for a, t in INDEX)

LEISTUNGEN = f'''    <section class="page-hero" aria-labelledby="t">
      <div class="wrap ph-grid">
        <h1 id="t" data-enter style="--e:1">Telefon, Postfach und CRM: was Nalvo übernimmt</h1>
        <div class="ph-side" data-enter style="--e:2">
          <p class="lead">Drei Bausteine für Telefon, Postfach und CRM. Wir richten sie gemeinsam mit Ihnen ein: Begrüßung, Wissen über Ihre Objekte, Gesprächsabläufe und Weiterleitungsregeln.</p>
        </div>
        <nav class="ph-index" aria-label="Auf dieser Seite" data-enter style="--e:3">
          <ul>
{index_links}
          </ul>
        </nav>
      </div>
    </section>

    <section class="section flush" aria-label="KI-Telefonie">
      <div class="wrap">
{MOD_TEL}
      </div>
    </section>

{{CALLS}}

    <section class="section" aria-label="E-Mail und CRM">
      <div class="wrap modules">
{MOD_MAIL}
{MOD_CRM}
      </div>
    </section>

{CLOSING}'''

from nalvo_calls import block as calls_block
LEISTUNGEN = LEISTUNGEN.replace('{CALLS}', calls_block(), 1)
assert 'id="call-app"' in LEISTUNGEN

page('leistungen', 'Leistungen: KI-Telefonie, E-Mail und CRM',
     'KI-Telefonie, E-Mail-Automatisierung und CRM-Anbindung im Detail: was Nalvo bei Anrufen und E-Mails übernimmt und was bei Ihnen zur Freigabe bleibt.',
     LEISTUNGEN, active='leistungen')


# ---------------- Ablauf ----------------
def ex_line(t, kind, text):
    """Zeile im Gesprächsausschnitt: Zeit, Sprecher in Mono, gesprochener Satz in der Serife."""
    who = {'ai': 'Nalvo', 'caller': 'Anruferin'}[kind]
    return f'<div class="ex-row {kind}"><time>{t}</time><span class="who">{who}</span><p>{text}</p></div>'


def ex_sys(t, icon, text):
    return f'<div class="ex-row is-sys"><time>{t}</time><span class="ex-sys">{I[icon]}{text}</span></div>'


def ex_card(t, html):
    return f'<div class="ex-row is-card"><time>{t}</time><div class="ex-card">{html}</div></div>'


STEPS = [
    ('Der Anruf kommt an',
     'Nalvo meldet sich mit Ihrem Firmennamen, sagt offen, dass ein KI-Assistent spricht, und fragt nach dem Anliegen.',
     ex_sys('00:00', 'phone', 'Eingehender Anruf, Nalvo nimmt an')
     + ex_line('00:01', 'ai', 'Guten Tag, hier spricht der KI-Assistent von Muster Immobilien. Wie kann ich Ihnen helfen?')),
    ('Das Anliegen wird erfasst',
     'Name, Objekt oder Thema und Rückrufnummer werden strukturiert festgehalten. Standardfragen beantwortet Nalvo aus der Wissensbasis, die wir bei der Einrichtung mit Ihnen anlegen.',
     ex_line('00:09', 'caller', 'Ich interessiere mich für die 3-Zimmer-Wohnung in der Gartenstraße. Kann ich sie diese Woche noch ansehen?')
     + ex_card('00:21', '''<div class="mini">
                  <div class="field-line"><span>Name</span>Anna Berger</div>
                  <div class="field-line"><span>Objekt</span>3-Zimmer-Wohnung, Gartenstraße</div>
                  <div class="field-line"><span>Rückruf</span>Mobilnummer erfasst</div>
                  <div class="field-line"><span>Wunsch</span>Besichtigung diese Woche</div>
                </div>''')),
    ('Termin, Nachricht oder Durchstellen',
     'Ein Termin wird eingetragen, eine Nachricht hinterlegt oder ein Mitarbeiter angerufen. Was dringend ist und wer erreichbar sein soll, legen Sie fest.',
     ex_sys('00:58', 'search', 'Nalvo prüft freie Besichtigungstermine')
     + ex_line('01:04', 'ai', 'Gern. Am Donnerstag um 17:30 Uhr ist noch ein Termin frei. Passt Ihnen das?')
     + ex_line('01:12', 'caller', 'Ja, Donnerstag um halb sechs passt gut.')
     + ex_card('01:15', f'''<div class="proposal">
                  <div class="cal"><span>Do</span><b>17:30</b></div>
                  <div class="proposal-text"><strong>Termin eingetragen</strong><small>Besichtigung, 3-Zimmer-Wohnung · Anna Berger</small></div>
                </div>
                <ul class="ex-alt">
                  <li>{I['note']}<span><b>Nachricht hinterlegt</b> wenn kein Termin gewünscht ist</span></li>
                  <li>{I['forward']}<span><b>Durchstellen</b> bei dringenden Anliegen</span></li>
                </ul>''')),
    ('Die Notiz kommt bei Ihnen an',
     'Die Notiz geht per E-Mail an Sie. Mit der geplanten CRM-Anbindung erscheint sie auch im CRM, zuerst für onOffice enterprise.',
     ex_sys('02:18', 'check', 'Gespräch beendet')
     + ex_card('02:20', f'''<div class="mini">
                  <div class="crm-head"><span class="mini-icon">{I['mail']}</span>E-Mail an Sie<span class="tag">16:44</span></div>
                  <div class="field-line"><span>Betreff</span>Neue Besichtigung: Anna Berger</div>
                  <div class="field-line"><span>Termin</span>Donnerstag, 17:30 Uhr</div>
                  <div class="field-line"><span>Notiz</span>Im Anhang dieser E-Mail</div>
                </div>''')),
]
steps_html = '\n'.join(f'''          <li class="tl-step">
            <div class="tl-text">
              <span class="tl-no" aria-hidden="true">{n}</span>
              <h3>{t}</h3>
              <p>{d}</p>
            </div>
            <div class="tl-ex">
              {ex}
            </div>
          </li>''' for n, (t, d, ex) in enumerate(STEPS, 1))

ABLAUF = f'''    <section class="page-hero" aria-labelledby="t">
      <div class="wrap ph-grid">
        <h1 id="t" data-enter style="--e:1">Was bei einem Anruf passiert</h1>
        <div class="ph-side" data-enter style="--e:2">
          <p class="lead">Vom Klingeln bis zur Notiz in Ihrem System, Schritt für Schritt am Beispiel einer Besichtigungsanfrage.</p>
        </div>
      </div>
    </section>

    <section class="section flush" aria-labelledby="schritte-t">
      <div class="wrap">
        <h2 id="schritte-t" class="sr-only">Die vier Schritte</h2>
        <div class="tl-head">
          <p class="tl-caller"><b>Anna Berger</b><span>Mobil · Besichtigung</span></p>
          <p class="tl-note">Beispiel mit Musterdaten</p>
        </div>
        <ol class="tl">
{steps_html}
        </ol>
      </div>
    </section>

    <section class="section band" aria-labelledby="recht-title">
      <div class="wrap law">
        <div class="law-head">
          <h2 id="recht-title">Gesetzliche Vorgaben im Gespräch</h2>
          <p>Diese Regeln sind fest eingebaut und gelten bei jedem Gespräch.</p>
          <p class="band-note">Informieren Sie Ihre Anrufer in Ihrer eigenen Datenschutzerklärung über den Einsatz von Nalvo. Mehr dazu in unseren <a href="../agb/">AGB</a> und der <a href="../datenschutz/">Datenschutzerklärung</a>.</p>
        </div>
        <dl class="law-list">
          <div><dt><span class="law-ref">Art. 50 EU-KI-Verordnung</span>Offener KI-Hinweis</dt><dd>Der Hinweis auf die KI ist Pflicht und fest eingebaut. Nalvo nennt ihn zu Beginn jedes Gesprächs, bevor es um das Anliegen geht.</dd></div>
          <div><dt><span class="law-ref">Art. 28 DSGVO</span>Vertrag zur Auftragsverarbeitung</dt><dd>Die Daten Ihrer Anrufer verarbeiten wir als Auftragsverarbeiter auf Grundlage eines Vertrags nach Art. 28 DSGVO. Verantwortlich bleiben Sie.</dd></div>
          <div><dt><span class="law-ref">Einwilligung</span>Aufzeichnung nur mit Zustimmung</dt><dd>Gespräche werden nur aufgezeichnet, wenn Sie es beauftragen und der Anrufer vorher ausdrücklich eingewilligt hat.</dd></div>
        </dl>
      </div>
    </section>

{CLOSING}'''

page('ablauf', 'Ablauf: was bei einem Anruf passiert',
     'Schritt für Schritt: wie Nalvo einen Anruf annimmt, das Anliegen erfasst, Termine einträgt oder durchstellt, und welche Rechtsregeln dabei gelten.',
     ABLAUF, active='ablauf')


# ---------------- Sprechtest ----------------
SPRECHTEST = f'''    <section class="page-hero" aria-labelledby="t">
      <div class="wrap ph-grid">
        <h1 id="t" data-enter style="--e:1">Sprechtest: typische Sätze anhören</h1>
        <div class="ph-side" data-enter style="--e:2">
          <p class="lead">Schreiben Sie einen Satz oder wählen Sie eine Vorlage. Vorgelesen wird mit einer Stimme Ihres Geräts, nicht mit der Stimme von Nalvo.</p>
        </div>
      </div>
    </section>

    <section class="section flush" aria-label="Sprechtest">
      <div class="wrap">
        <div class="console" id="speech-box" data-enter style="--e:3">
          <div class="console-bar">
            <span class="console-label" id="tpl-label">Vorlagen</span>
            <div class="chips" role="group" aria-labelledby="tpl-label">
              <button class="chip" type="button" data-text="Guten Tag, hier spricht der KI-Assistent von Muster Immobilien. Wie kann ich Ihnen helfen?">Begrüßung</button>
              <button class="chip" type="button" data-text="Vielen Dank. Ich habe den Besichtigungstermin für Donnerstag um 17:30 Uhr eingetragen. Sie erhalten gleich eine Bestätigung per E-Mail.">Terminbestätigung</button>
              <button class="chip" type="button" data-text="Die Wohnung ist noch verfügbar. Ich schicke Ihnen das Exposé per E-Mail. Soll ich Ihnen gleich einen Besichtigungstermin anbieten?">Exposé-Anfrage</button>
            </div>
          </div>
          <div class="console-text">
            <label class="console-label" for="speech-text">Text zum Vorlesen</label>
            <textarea id="speech-text" maxlength="400" rows="4">Guten Tag, hier spricht der KI-Assistent von Muster Immobilien. Ich helfe Ihnen gern weiter. Möchten Sie einen Besichtigungstermin vereinbaren?</textarea>
          </div>
          <div class="console-foot">
            <div class="console-voice">
              <label class="console-label" for="voice-select">Stimme</label>
              <select id="voice-select"><option value="">Standardstimme des Browsers</option></select>
            </div>
            <div class="speech-controls">
              <button class="btn" id="speak-btn" type="button"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>Text vorlesen</button>
              <button class="btn ghost" id="stop-btn" type="button"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="6" width="12" height="12" rx="2"/></svg>Vorlesen stoppen</button>
              <div class="meter" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
            </div>
          </div>
          <p class="status-line" id="speech-msg" role="status" aria-live="polite"></p>
        </div>

        <div class="notes">
          <div class="note-col">
            <h2>Was Sie hier hören</h2>
            <p>Der Sprechtest zeigt, wie typische Sätze aus einem Telefonat klingen. Wie Nalvo selbst am Telefon klingt, hören Sie im Beratungstermin mit dem Thema „Demo der KI-Telefonie“.</p>
            <p>In der echten Anwendung meldet sich Nalvo mit dem Namen Ihrer Firma, führt ein vollständiges Gespräch und übergibt bei Bedarf an einen Mitarbeiter.</p>
          </div>
          <div class="note-col">
            <h2>Welche Stimme am besten klingt</h2>
            <p>Das hängt vom Browser ab. Am natürlichsten klingen Stimmen mit „Natural“ oder „Online“ im Namen (Microsoft Edge) und „Google Deutsch“ (Chrome). Auf Apple-Geräten lassen sich in den Systemeinstellungen unter Bedienungshilfen „Premium“-Stimmen laden. Die beste verfügbare deutsche Stimme ist automatisch vorgewählt.</p>
          </div>
          <div class="note-col">
            <h2>Ihr Text</h2>
            <p>Ihr Text wird von uns nicht gespeichert. Bei Online-Stimmen kann der Browser-Hersteller den Text zur Sprachausgabe erhalten, siehe <a href="../datenschutz/#sprechtest">Datenschutz</a>.</p>
          </div>
        </div>
      </div>
    </section>

{CLOSING}'''

page('sprechtest', 'Sprechtest: typische Sätze anhören',
     'Typische Sätze aus einem Telefonat mit Nalvo anhören: Text eingeben oder Vorlage wählen, Stimme Ihres Geräts aussuchen und vorlesen lassen.',
     SPRECHTEST, active='sprechtest')


# ---------------- Termin ----------------
TERMIN = f'''    <section class="page-hero" aria-labelledby="t">
      <div class="wrap ph-grid">
        <h1 id="t" data-enter style="--e:1">Beratungstermin buchen</h1>
        <div class="ph-side" data-enter style="--e:2">
          <p class="lead">Wählen Sie Tag und Uhrzeit und tragen Sie Ihre Daten ein. Das Gespräch ist kostenlos und unverbindlich.</p>
          <ul class="meta-list">
            <li>45 Minuten</li>
            <li>Per Telefon oder Video, wie Sie möchten</li>
            <li>Mit Felix Docter</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section flush book-section" aria-label="Terminbuchung">
      <div class="wrap">
        <p class="demo-note" id="demo-note" hidden><strong>Vorschau:</strong><span>Die Termine sind Beispiele. Buchungen werden nicht gespeichert und es werden keine E-Mails verschickt.</span></p>
        <script>if (window.NALVO_CONFIG && window.NALVO_CONFIG.demo) document.getElementById('demo-note').hidden = false;</script>
        <div class="booker" id="booking-app">
          <ol class="book-steps" aria-label="Ablauf der Buchung">
            <li class="bs-day"><span aria-hidden="true">1</span>Tag</li>
            <li class="bs-time"><span aria-hidden="true">2</span>Uhrzeit</li>
            <li class="bs-form"><span aria-hidden="true">3</span>Ihre Angaben</li>
          </ol>
          <div class="book-pick">
            <div class="book-pick-head">
              <h2 class="book-step">Tag und Uhrzeit wählen</h2>
              <div class="legend" aria-hidden="true"><span><i></i>frei</span><span><i class="sel"></i>gewählt</span><span><i class="booked"></i>belegt</span></div>
            </div>
            <div class="days" id="slots" aria-live="polite">
              <p class="note">Termine werden geladen …</p>
            </div>
            <div class="book-info">
              <p>Im Beratungstermin klären wir, welche Anrufe Nalvo übernehmen soll und wie es in die Abläufe Ihres Büros passt. Die Bestätigung mit Kalendereintrag kommt per E-Mail.</p>
              <p class="note note-mail">Lieber per E-Mail? Schreiben Sie an <a href="mailto:felixdocter@icloud.com" data-contact-mail>felixdocter@icloud.com</a> oder rufen Sie an: <a href="tel:+491605006190">+49 160 5006190</a>.</p>
            </div>
          </div>
          <div class="book-side">
          <form class="book-form" id="booking-form" novalidate>
            <h2 class="book-step">Ihre Angaben</h2>
            <p class="summary" id="b-summary">Noch kein Termin gewählt.</p>
            <div class="field-row">
              <div class="field">
                <label for="b-name">Name</label>
                <input id="b-name" name="name" type="text" autocomplete="name" required maxlength="80" aria-describedby="b-name-error">
                <p class="field-error" id="b-name-error" hidden></p>
              </div>
              <div class="field">
                <label for="b-email">E-Mail</label>
                <input id="b-email" name="email" type="email" autocomplete="email" required maxlength="120" aria-describedby="b-email-error">
                <p class="field-error" id="b-email-error" hidden></p>
              </div>
            </div>
            <div class="field-row">
              <div class="field">
                <label for="b-phone">Telefon <span class="optional">(optional)</span></label>
                <input id="b-phone" name="phone" type="tel" autocomplete="tel" maxlength="40" aria-describedby="b-phone-hint">
                <p class="field-hint" id="b-phone-hint">Für ein Telefonat bitte angeben.</p>
              </div>
              <div class="field">
                <label for="b-topic">Thema</label>
                <select id="b-topic" name="topic">
                  <option>Erstgespräch</option>
                  <option>Demo der KI-Telefonie</option>
                  <option>E-Mail-Automatisierung</option>
                  <option>Sonstiges</option>
                </select>
              </div>
            </div>
            <div class="field">
              <label for="b-message">Nachricht <span class="optional">(optional)</span></label>
              <textarea id="b-message" name="message" maxlength="1000" rows="3" placeholder="Zum Beispiel: lieber per Video, oder worum es Ihnen geht."></textarea>
            </div>
            <div class="hp" aria-hidden="true">
              <label for="b-website">Website</label>
              <input id="b-website" name="website" type="text" tabindex="-1" autocomplete="off">
            </div>
            <label class="check" for="b-business">
              <input id="b-business" name="business" type="checkbox" required aria-describedby="b-business-error">
              <span>Ich buche als Unternehmer im Sinne von § 14 BGB (gewerblich oder freiberuflich), nicht als Verbraucher.</span>
            </label>
            <p class="field-error" id="b-business-error" hidden></p>
            <label class="check" for="b-consent">
              <input id="b-consent" name="consent" type="checkbox" required aria-describedby="b-consent-error">
              <span>Ich habe die <a href="../datenschutz/">Datenschutzhinweise</a> zur Kenntnis genommen. Meine Angaben werden nur zur Vereinbarung und Durchführung des Termins verwendet.</span>
            </label>
            <p class="field-error" id="b-consent-error" hidden></p>
            <button class="btn btn-lg" type="submit" id="b-submit">Termin buchen</button>
            <p class="form-msg" id="b-msg" role="status" aria-live="polite"></p>
          </form>
          <div class="book-done" id="b-done" tabindex="-1" hidden>
            <span class="done-ic">{I['check']}</span>
            <h2 id="b-done-title">Ihr Termin ist gebucht</h2>
            <p class="done-when" id="b-done-when"></p>
            <p id="b-done-text"></p>
            <p class="done-next"><a class="text-link" href="../sprechtest/"><span>Bis dahin: typische Sätze anhören</span>{I['arrow']}</a></p>
            <button class="btn ghost" type="button" id="b-again">Weiteren Termin buchen</button>
          </div>
          </div>
        </div>
        <div class="pick-bar" id="pick-bar" hidden><span id="pick-label"></span><a class="btn small" href="#booking-form" id="pick-go">Weiter zu Ihren Angaben</a></div>
      </div>
    </section>'''

page('termin', 'Beratungstermin buchen',
     'Buchen Sie einen kostenlosen Beratungstermin zu Nalvo: freien Termin wählen, Daten eintragen, Bestätigung mit Kalendereintrag per E-Mail erhalten.',
     TERMIN, extra_head='\n  <script src="../assets/config.js"></script>')
