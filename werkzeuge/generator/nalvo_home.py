from nalvo_shell import I, page, CTA

LOGO_SMALL = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#0F2A44"/><path d="M10 34 L21 24 L32 34 V47 H10 Z" fill="#14B8A6"/><path d="M38.5 26.6 A7 7 0 0 1 38.5 37.4" fill="none" stroke="#FFF" stroke-width="5" stroke-linecap="round"/><path d="M43 21.3 A14 14 0 0 1 43 42.7" fill="none" stroke="#FFF" stroke-width="5" stroke-linecap="round" opacity=".7"/></svg>'

# Drei Schallbögen aus dem Logo, als ruhiges Zeichen im Abschluss
WAVES = '<svg class="closing-waves" viewBox="0 0 64 64" aria-hidden="true"><path d="M20 22.6 A13 13 0 0 1 20 41.4" /><path d="M30 14.3 A24 24 0 0 1 30 49.7" /><path d="M40 6 A35 35 0 0 1 40 58" /></svg>'

CLOSING = '''    <section class="closing" aria-labelledby="closing-title">
      <div class="wrap closing-grid">
        <h2 id="closing-title">Sprechen wir über Ihre <span class="nowrap">Anrufe.''' + WAVES + '''</span></h2>
        <div class="closing-side">
          <p>Im Beratungstermin klären wir, welche Anrufe Nalvo übernehmen soll und wie es in die Abläufe Ihres Büros passt. Kostenlos und unverbindlich.</p>
          <ul class="meta-list">
            <li>45 Minuten</li>
            <li>Per Telefon oder Video</li>
            <li>Mit Felix Docter</li>
          </ul>
          <a class="btn btn-lg" href="{P}termin/">''' + CTA + ' ' + I['arrow'] + '''</a>
        </div>
      </div>
    </section>'''

calls = [
    ('16:42', 'Anna Berger', 'Besichtigung · 3-Zimmer-Wohnung', 'live'),
    ('15:58', 'Thomas Keller', 'Exposé angefordert · Einfamilienhaus', ''),
    ('14:20', 'Miriam Sommer', 'Dringend · an Sie durchgestellt', 'urgent'),
    ('12:05', 'Jonas Weber', 'Rückruf erbeten · Gewerbefläche', ''),
    ('10:31', 'Lena Hoffmann', 'Besichtigung eingetragen · Mi 10:00', ''),
    ('09:12', 'Peter Schulz', 'Frage zu Unterlagen beantwortet', ''),
]
call_items = '\n'.join(f'''                  <li class="pr-call{' is-live' if s == 'live' else ''}{' is-urgent' if s == 'urgent' else ''}"><time>{t}</time><span><b>{n}</b><small>{d}</small></span></li>''' for t, n, d, s in calls)

# Leistungen als Verzeichnis: Titel, Satz, kleiner Ausschnitt der Oberfläche
SERVICES = [
    ('telefonie', 'Anrufe annehmen',
     'Nalvo meldet sich mit Ihrem Firmennamen, sagt offen, dass ein KI-Assistent spricht, und erfasst Name, Objekt und Rückrufnummer.',
     f'''<div class="mini">
                <div class="mini-row"><span class="mini-icon ring">{I['phone']}</span><span><b>Eingehender Anruf</b><small>Nalvo nimmt an</small></span><span class="tag teal">00:04</span></div>
                <div class="field-line"><span>Name</span>Thomas Keller</div>
                <div class="field-line"><span>Objekt</span>Einfamilienhaus, Waldweg</div>
                <div class="field-line"><span>Rückruf</span>Heute ab 18 Uhr</div>
              </div>'''),
    ('e-mail', 'E-Mails sortieren',
     'Eingehende Mails bekommen ein Thema und einen Antwortentwurf. Routinefälle beantwortet Nalvo automatisch, wenn Sie das freigegeben haben.',
     '''<div class="mini">
                <div class="inbox-row"><b>Exposé-Anfrage Gartenstraße</b><small>Antwort mit Exposé verschickt</small><span class="tag teal">Erledigt</span></div>
                <div class="inbox-row"><b>Frage zur Nebenkostenabrechnung</b><small>Antwortentwurf liegt bereit</small><span class="tag warn">Freigabe</span></div>
                <div class="inbox-row"><b>Besichtigung verschieben</b><small>Neuer Termin vorgeschlagen</small><span class="tag">Termin</span></div>
              </div>'''),
    ('telefonie', 'Dringendes durchstellen',
     'Was nicht warten kann, verbindet Nalvo direkt mit einem Mitarbeiter. Welche Anliegen als dringend gelten, legen wir bei der Einrichtung gemeinsam mit Ihnen fest.',
     f'''<div class="mini">
                <div class="mini-row"><span class="mini-icon">{I['phone']}</span><span><b>Miriam Sommer</b><small>Wasserschaden im Mietobjekt</small></span><span class="tag warn">Dringend</span></div>
                <div class="mini-row"><span class="mini-icon navy">{I['forward']}</span><span><b>Wird durchgestellt</b><small>an Ihr Mobiltelefon</small></span></div>
              </div>'''),
    ('crm', 'Notizen ins CRM',
     'Gesprächsnotizen, Kontakte und Termine landen in Ihrem Kundenverwaltungssystem. Der erste Anschluss ist für onOffice enterprise geplant.',
     f'''<div class="mini">
                <div class="crm-head"><span class="mini-icon">{I['note']}</span>Gesprächsnotiz<span class="tag">CRM</span></div>
                <div class="field-line"><span>Kontakt</span>Anna Berger</div>
                <div class="field-line"><span>Anliegen</span>Besichtigung, 3-Zimmer-Wohnung</div>
                <div class="field-line"><span>Termin</span>Donnerstag, 17:30 Uhr</div>
              </div>'''),
]
service_rows = '\n'.join(f'''          <li>
            <a class="svc" href="leistungen/#{a}">
              <h3>{t}</h3>
              <p>{d}</p>
              <span class="svc-more" aria-hidden="true">{I['arrow']}</span>
              <div class="svc-visual" aria-hidden="true">
              {v}
              </div>
            </a>
          </li>''' for a, t, d, v in SERVICES)

MAIN = f'''    <section class="hero" aria-labelledby="hero-title">
      <div class="wrap hero-grid">
        <h1 id="hero-title" data-enter style="--e:1">KI-Telefonie für <span class="nowrap">Immobilienmakler</span></h1>
        <div class="hero-side">
          <p class="lead" data-enter style="--e:2">Nalvo nimmt Ihre Anrufe rund um die Uhr an, trägt Besichtigungen ein und sortiert Ihr Postfach, auch während Sie selbst bei einer Besichtigung sind.</p>
          <div class="btn-row" data-enter style="--e:3">
            <a class="btn" href="termin/">{CTA} {I['arrow']}</a>
            <a class="text-link" href="sprechtest/"><span>Beispielsätze anhören</span>{I['arrow']}</a>
          </div>
        </div>
        <ul class="hero-facts" data-enter style="--e:4">
          <li>Meldet sich offen als KI-Assistent</li>
          <li>Aufzeichnung nur mit Einwilligung</li>
          <li>Ihre Rufnummer bleibt</li>
        </ul>
      </div>

      <div class="wrap">
        <div class="protocol" data-play data-enter style="--e:5" role="img" aria-label="Beispielansicht mit Musterdaten: links die Anrufe von heute, rechts ein laufendes Gespräch, in dem Nalvo einer Anruferin eine Besichtigung am Donnerstag um 17:30 Uhr vorschlägt.">
          <div class="pr-head" aria-hidden="true">
            <span class="pr-title">{LOGO_SMALL}Anrufe heute</span>
            <span class="pr-note">Beispiel mit Musterdaten</span>
            <span class="pr-live"><span class="live-dot"></span>Gespräch läuft <span class="timer" data-timer>01:12</span></span>
          </div>
          <div class="pr-body" aria-hidden="true">
            <ol class="pr-calls">
{call_items}
            </ol>
            <div class="pr-convo">
              <div class="pr-caller"><b>Anna Berger</b><span>Mobil · Besichtigung</span></div>
              <div class="pr-line ai step-in" style="--d:.4"><span class="who">Nalvo</span><p>Guten Tag, hier spricht der KI-Assistent von Muster Immobilien. Wie kann ich Ihnen helfen?</p></div>
              <div class="pr-line step-in" style="--d:1.6"><span class="who">Anruferin</span><p>Ich interessiere mich für die 3-Zimmer-Wohnung in der Gartenstraße. Kann ich sie diese Woche noch ansehen?</p></div>
              <div class="pr-sys step-in" style="--d:2.9">{I['search']}Nalvo prüft freie Besichtigungstermine</div>
              <div class="pr-line ai step-in" style="--d:4"><span class="who">Nalvo</span><p>Gern. Am Donnerstag um 17:30 Uhr ist noch ein Termin frei. Passt Ihnen das?</p></div>
              <div class="pr-line step-in" style="--d:5.3"><span class="who">Anruferin</span><p>Ja, Donnerstag um halb sechs passt gut.</p></div>
              <div class="proposal step-in" style="--d:6.4">
                <div class="cal"><span>Do</span><b>17:30</b></div>
                <div class="proposal-text"><strong>Besichtigung, 3-Zimmer-Wohnung</strong><small>Anna Berger · Rückrufnummer erfasst</small></div>
                <div class="proposal-actions"><span class="btn btn-sm">Termin eintragen</span><span class="btn btn-sm btn-quiet">Notiz ansehen</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="leistungen-title">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="leistungen-title">Was Nalvo in Ihrem Büro übernimmt</h2>
          <p>Telefon und Postfach laufen weiter, während Sie im Termin sind. Sie bekommen fertige Notizen statt verpasster Anrufe.</p>
          <a class="text-link" href="leistungen/"><span>Alle Leistungen im Detail</span>{I['arrow']}</a>
        </div>
        <ul class="svc-list">
{service_rows}
        </ul>
        <p class="svc-note">Ausschnitte: Beispiel mit Musterdaten</p>
      </div>
    </section>

    <section class="section alt" aria-labelledby="ablauf-title">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="ablauf-title">Ein Anruf in vier Schritten</h2>
          <p>Vom Klingeln bis zur fertigen Notiz in Ihrem System.</p>
          <a class="text-link" href="ablauf/"><span>Ablauf im Detail</span>{I['arrow']}</a>
        </div>
        <ol class="flow">
          <li><span class="flow-no">1</span><h3>Der Anruf kommt an</h3><p>Nalvo meldet sich mit Ihrem Firmennamen und sagt offen, dass ein KI-Assistent spricht.</p></li>
          <li><span class="flow-no">2</span><h3>Das Anliegen wird erfasst</h3><p>Name, Objekt oder Thema und Rückrufnummer werden festgehalten. Standardfragen beantwortet Nalvo direkt.</p></li>
          <li><span class="flow-no">3</span><h3>Termin, Nachricht oder Durchstellen</h3><p>Ein Termin wird eingetragen, eine Nachricht hinterlegt oder der Anruf an Sie durchgestellt.</p></li>
          <li><span class="flow-no">4</span><h3>Die Notiz kommt bei Ihnen an</h3><p>Die Notiz kommt per E-Mail an Sie, mit der geplanten CRM-Anbindung direkt ins System.</p></li>
        </ol>
      </div>
    </section>

    <section class="section band" aria-labelledby="recht-title">
      <div class="wrap law">
        <div class="law-head">
          <h2 id="recht-title">So setzt Nalvo die gesetzlichen Vorgaben um</h2>
          <p>Wer bei Ihnen anruft, weiß, mit wem er spricht. Die Daten Ihrer Anrufer verarbeiten wir nur in Ihrem Auftrag.</p>
        </div>
        <dl class="law-list">
          <div><dt><span class="law-ref">Art. 50 EU-KI-Verordnung</span>KI-Hinweis zu Beginn</dt><dd>Nalvo sagt zu Beginn jedes Gesprächs, dass ein KI-Assistent spricht. Der Hinweis ist fest eingebaut.</dd></div>
          <div><dt><span class="law-ref">Art. 28 DSGVO</span>Auftragsverarbeitung</dt><dd>Wir verarbeiten die Daten Ihrer Anrufer als Auftragsverarbeiter auf Grundlage eines Vertrags nach Art. 28 DSGVO.</dd></div>
          <div><dt><span class="law-ref">Einwilligung</span>Aufzeichnung nur mit Zustimmung</dt><dd>Gespräche werden nur aufgezeichnet, wenn der Anrufer vorher ausdrücklich eingewilligt hat.</dd></div>
        </dl>
      </div>
    </section>

    <section class="section" id="fragen" aria-labelledby="fragen-title">
      <div class="wrap faq-grid">
        <div class="faq-head">
          <h2 id="fragen-title">Häufige Fragen</h2>
          <p>Ihre Frage ist nicht dabei? Im Beratungstermin ist Zeit dafür.</p>
        </div>
        <dl class="faq">
          <div><dt>Merken Anrufer, dass sie mit einer KI sprechen?</dt><dd>Ja. Nalvo sagt zu Beginn jedes Gesprächs, dass ein KI-Assistent spricht. Das schreibt Art. 50 der EU-KI-Verordnung vor, deshalb lässt sich der Hinweis nicht abschalten.</dd></div>
          <div><dt>Was passiert bei dringenden Anliegen?</dt><dd>Nalvo stellt den Anruf direkt an einen Mitarbeiter durch. Welche Anliegen als dringend gelten und wer sie bekommt, legen wir bei der Einrichtung gemeinsam fest.</dd></div>
          <div><dt>Muss ich meine Telefonnummer ändern?</dt><dd>Nein. Ihre Nummer bleibt. Bei Ihrem Telefonanbieter wird eine Rufumleitung eingerichtet, damit Nalvo die Anrufe annehmen kann.</dd></div>
          <div><dt>Werden die Gespräche aufgezeichnet?</dt><dd>Nur wenn Sie das beauftragen und der Anrufer vorher ausdrücklich einwilligt. Ohne Aufzeichnung hält Nalvo das Anliegen als strukturierte Notiz fest.</dd></div>
          <div><dt>Mit welchem CRM arbeitet Nalvo zusammen?</dt><dd>Der erste Anschluss ist für onOffice enterprise geplant. Unabhängig davon bekommen Sie jede Gesprächsnotiz und jeden Termin per E-Mail.</dd></div>
          <div><dt>Was kostet Nalvo?</dt><dd>Das hängt davon ab, welche Anrufe und E-Mails Nalvo übernehmen soll. In der Regel gibt es eine einmalige Einrichtung und eine monatliche Grundgebühr, gegebenenfalls dazu nutzungsabhängige Entgelte wie Gesprächsminuten. Nach dem kostenlosen Beratungstermin erhalten Sie ein festes Angebot.</dd></div>
        </dl>
      </div>
    </section>

{CLOSING}'''

from nalvo_mail import section as mail_section
MAIN = MAIN.replace('    <section class="section alt" aria-labelledby="ablauf-title">',
                    mail_section(LOGO_SMALL) + '\n\n    <section class="section alt" aria-labelledby="ablauf-title">', 1)
assert 'id="postfach"' in MAIN

page('', 'Nalvo · KI-Telefonie für Immobilienmakler',
     'Nalvo nimmt Anrufe an, erfasst Name, Objekt und Rückrufnummer, trägt Besichtigungen ein und sortiert E-Mails. Für Immobilienmakler und Dienstleister mit viel Anrufaufkommen.',
     MAIN)
