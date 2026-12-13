from nalvo_shell import I, page, CTA

WAVES = '<svg class="closing-waves" viewBox="0 0 64 64" aria-hidden="true"><path d="M38.5 26.6 A7 7 0 0 1 38.5 37.4" fill="none" stroke="#14B8A6" stroke-width="3" stroke-linecap="round"/><path d="M43 21.3 A14 14 0 0 1 43 42.7" fill="none" stroke="#14B8A6" stroke-width="3" stroke-linecap="round"/><path d="M47.5 15.9 A21 21 0 0 1 47.5 48.1" fill="none" stroke="#14B8A6" stroke-width="3" stroke-linecap="round"/></svg>'

LOGO_SMALL = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#0F2A44"/><path d="M10 34 L21 24 L32 34 V47 H10 Z" fill="#14B8A6"/><path d="M38.5 26.6 A7 7 0 0 1 38.5 37.4" fill="none" stroke="#FFF" stroke-width="5" stroke-linecap="round"/><path d="M43 21.3 A14 14 0 0 1 43 42.7" fill="none" stroke="#FFF" stroke-width="5" stroke-linecap="round" opacity=".7"/></svg>'

CLOSING = '''    <section class="closing" aria-labelledby="closing-title">
      <div class="wrap">
        <div class="closing-box">
          ''' + WAVES + '''
          <div>
            <h2 id="closing-title">Sprechen wir über Ihre Anrufe.</h2>
            <p>Im Beratungstermin klären wir, welche Anrufe Nalvo übernehmen soll und wie es in die Abläufe Ihres Büros passt. Kostenlos und unverbindlich.</p>
          </div>
          <div class="btn-row">
            <a class="btn" href="{P}termin/">''' + CTA + ' ' + I['arrow'] + '''</a>
          </div>
        </div>
      </div>
    </section>'''

calls = [
    ('AB', 'Anna Berger', 'Besichtigung · 3-Zimmer-Wohnung', '16:42', True),
    ('TK', 'Thomas Keller', 'Exposé angefordert · Einfamilienhaus', '15:58', False),
    ('MS', 'Miriam Sommer', 'Dringend · an Sie durchgestellt', '14:20', False),
    ('JW', 'Jonas Weber', 'Rückruf erbeten · Gewerbefläche', '12:05', False),
    ('LH', 'Lena Hoffmann', 'Besichtigung eingetragen · Mi 10:00', '10:31', False),
    ('PS', 'Peter Schulz', 'Frage zu Unterlagen beantwortet', '09:12', False),
]
call_items = '\n'.join(f'''                <li class="call{' active' if a else ''}"><span class="avatar">{i}</span><span><b>{n}</b><small>{d}</small></span><time>{t}</time></li>''' for i, n, d, t, a in calls)

MAIN = f'''    <section class="hero" aria-labelledby="hero-title">
      <div class="wrap">
        <div class="hero-copy">
          <h1 id="hero-title" data-enter style="--e:1">KI-Telefonie für <em>Immobilien&shy;makler</em></h1>
          <p class="lead" data-enter style="--e:2">Nalvo nimmt Ihre Anrufe rund um die Uhr an und sortiert Ihr Postfach. Am Telefon erfasst Nalvo Name, Objekt und Rückrufnummer, trägt Besichtigungen ein und stellt Dringendes zu Ihnen durch. Auch dann, wenn Sie gerade selbst bei einer Besichtigung sind.</p>
          <div class="btn-row" data-enter style="--e:3">
            <a class="btn" href="termin/">{CTA} {I['arrow']}</a>
            <a class="btn ghost" href="sprechtest/">Beispielsätze anhören</a>
          </div>
          <ul class="hero-facts" data-enter style="--e:4">
            <li>{I['check']}Meldet sich offen als KI-Assistent</li>
            <li>{I['check']}Aufzeichnung nur mit Einwilligung</li>
            <li>{I['check']}Für Makler und Dienstleister</li>
          </ul>
        </div>

        <div class="app-stage" data-enter style="--e:5">
          <div class="app" data-play role="img" aria-label="Beispielansicht der Nalvo-Anwendung: links die Anrufe von heute, rechts ein laufendes Gespräch, in dem Nalvo einer Anruferin eine Besichtigung am Donnerstag um 17:30 Uhr vorschlägt.">
            <div class="app-bar" aria-hidden="true">
              <div class="app-dots"><i></i><i></i><i></i></div>
              <div class="app-title">{LOGO_SMALL}Nalvo · Anrufe</div>
              <div class="app-status"><span class="live-dot"></span><span class="long">1 Gespräch läuft</span></div>
            </div>
            <div class="app-body" aria-hidden="true">
              <div class="call-list">
                <h3>Heute <span>6 Anrufe</span></h3>
                <ul>
{call_items}
                </ul>
              </div>
              <div class="convo">
                <div class="convo-head">
                  <span class="avatar">AB</span>
                  <div><b>Anna Berger</b><small>Mobil · <span class="timer">01:12</span> min</small></div>
                  <span class="tag teal"><span class="live-dot"></span>Live</span>
                </div>
                <div class="transcript">
                  <div class="msg-row ai step-in" style="--d:.5"><span class="who">Nalvo</span><div class="bubble">Guten Tag, hier spricht der KI-Assistent von Muster Immobilien. Wie kann ich Ihnen helfen?</div></div>
                  <div class="msg-row caller step-in" style="--d:1.7"><span class="who">Anruferin</span><div class="bubble">Ich interessiere mich für die 3-Zimmer-Wohnung in der Gartenstraße. Kann ich sie diese Woche noch ansehen?</div></div>
                  <div class="sys step-in" style="--d:3">{I['search']}Nalvo prüft freie Besichtigungstermine</div>
                  <div class="msg-row ai step-in" style="--d:4.1"><span class="who">Nalvo</span><div class="bubble">Gern. Am Donnerstag um 17:30 Uhr ist noch ein Termin frei. Passt Ihnen das?</div></div>
                  <div class="msg-row caller step-in" style="--d:5.4"><span class="who">Anruferin</span><div class="bubble">Ja, Donnerstag um halb sechs passt gut.</div></div>
                  <div class="proposal step-in" style="--d:6.5">
                    <div class="proposal-top">
                      <div class="cal"><span>Do</span><b>17:30</b></div>
                      <div><strong>Besichtigung, 3-Zimmer-Wohnung</strong><small>Anna Berger · Rückrufnummer erfasst</small></div>
                    </div>
                    <div class="btn-row"><span class="btn">Termin eintragen</span><span class="btn ghost">Notiz ansehen</span></div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section alt" aria-labelledby="leistungen-title">
      <div class="wrap">
        <div class="section-head split">
          <div>
            <h2 id="leistungen-title">Was Nalvo in Ihrem Büro übernimmt</h2>
            <p>Telefon und Postfach laufen weiter, während Sie im Termin sind. Sie bekommen fertige Notizen statt verpasster Anrufe.</p>
          </div>
          <a class="text-link" href="leistungen/"><span>Alle Leistungen im Detail</span>{I['arrow']}</a>
        </div>
        <div class="cards">
          <a class="card" href="leistungen/#telefonie">
            <div class="visual" aria-hidden="true">
              <div class="mini">
                <div class="mini-row"><span class="mini-icon ring">{I['phone']}</span><span><b>Eingehender Anruf</b><small>Nalvo nimmt an</small></span><span class="tag teal">00:04</span></div>
                <div class="field-line"><span>Name</span>Thomas Keller</div>
                <div class="field-line"><span>Objekt</span>Einfamilienhaus, Waldweg</div>
                <div class="field-line"><span>Rückruf</span>Heute ab 18 Uhr</div>
              </div>
            </div>
            <h3>Anrufe annehmen</h3>
            <p>Nalvo meldet sich mit Ihrem Firmennamen, sagt offen, dass ein KI-Assistent spricht, und erfasst Name, Objekt und Rückrufnummer.</p>
          </a>
          <a class="card" href="leistungen/#e-mail">
            <div class="visual" aria-hidden="true">
              <div class="mini">
                <div class="inbox-row"><b>Exposé-Anfrage Gartenstraße</b><small>Antwort mit Exposé verschickt</small><span class="tag teal">Erledigt</span></div>
                <div class="inbox-row"><b>Frage zur Nebenkostenabrechnung</b><small>Antwortentwurf liegt bereit</small><span class="tag warn">Freigabe</span></div>
                <div class="inbox-row"><b>Besichtigung verschieben</b><small>Neuer Termin vorgeschlagen</small><span class="tag">Termin</span></div>
              </div>
            </div>
            <h3>E-Mails sortieren</h3>
            <p>Eingehende Mails werden nach Thema sortiert und bekommen einen Antwortentwurf. Routinefälle gehen automatisch raus, Wichtiges bleibt zur Freigabe bei Ihnen.</p>
          </a>
          <a class="card" href="leistungen/#telefonie">
            <div class="visual" aria-hidden="true">
              <div class="mini">
                <div class="mini-row"><span class="mini-icon">{I['phone']}</span><span><b>Miriam Sommer</b><small>Wasserschaden im Mietobjekt</small></span><span class="tag warn">Dringend</span></div>
                <div class="mini-row"><span class="mini-icon navy">{I['forward']}</span><span><b>Wird durchgestellt</b><small>an Ihr Mobiltelefon</small></span></div>
                <div class="mini-actions"><span class="mini-btn">Annehmen</span><span class="mini-btn ghost">Später zurückrufen</span></div>
              </div>
            </div>
            <h3>Dringendes durchstellen</h3>
            <p>Was nicht warten kann, verbindet Nalvo direkt mit einem Mitarbeiter. Welche Anliegen als dringend gelten, legen Sie fest.</p>
          </a>
          <a class="card" href="leistungen/#crm">
            <div class="visual" aria-hidden="true">
              <div class="mini">
                <div class="crm-head"><span class="mini-icon">{I['note']}</span>Gesprächsnotiz<span class="tag">CRM</span></div>
                <div class="field-line"><span>Kontakt</span>Anna Berger</div>
                <div class="field-line"><span>Anliegen</span>Besichtigung, 3-Zimmer-Wohnung</div>
                <div class="field-line"><span>Termin</span>Donnerstag, 17:30 Uhr</div>
              </div>
            </div>
            <h3>Notizen ins CRM</h3>
            <p>Gesprächsnotizen, Kontakte und Termine landen in Ihrem Kundenverwaltungssystem. Der erste Anschluss ist für onOffice enterprise geplant.</p>
          </a>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="ablauf-title">
      <div class="wrap">
        <div class="section-head split">
          <div>
            <h2 id="ablauf-title">Ein Anruf in vier Schritten</h2>
            <p>Vom Klingeln bis zur fertigen Notiz in Ihrem System.</p>
          </div>
          <a class="text-link" href="ablauf/"><span>Ablauf im Detail</span>{I['arrow']}</a>
        </div>
        <ol class="steps3 steps4">
          <li><span class="step-no">01</span><h3>Der Anruf kommt an</h3><p>Nalvo meldet sich mit Ihrem Firmennamen und sagt offen, dass ein KI-Assistent spricht.</p></li>
          <li><span class="step-no">02</span><h3>Das Anliegen wird erfasst</h3><p>Name, Objekt oder Thema und Rückrufnummer werden festgehalten. Standardfragen beantwortet Nalvo direkt.</p></li>
          <li><span class="step-no">03</span><h3>Der nächste Schritt ist klar</h3><p>Ein Termin wird eingetragen, eine Nachricht hinterlegt oder der Anruf an Sie durchgestellt.</p></li>
          <li><span class="step-no">04</span><h3>Ihr System ist aktuell</h3><p>Die Notiz kommt per E-Mail an Sie, mit der geplanten CRM-Anbindung direkt ins System.</p></li>
        </ol>
      </div>
    </section>

    <section class="section band" aria-labelledby="recht-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="recht-title">So setzt Nalvo die gesetzlichen Vorgaben um</h2>
          <p>Wer bei Ihnen anruft, weiß, mit wem er spricht. Die Daten Ihrer Anrufer verarbeiten wir nur in Ihrem Auftrag.</p>
        </div>
        <div class="law-grid">
          <div><span class="law-ref">Art. 50 EU-KI-Verordnung</span><h3>KI-Hinweis zu Beginn</h3><p>Nalvo sagt zu Beginn jedes Gesprächs, dass ein KI-Assistent spricht. Der Hinweis ist fest eingebaut.</p></div>
          <div><span class="law-ref">Art. 28 DSGVO</span><h3>Auftragsverarbeitung</h3><p>Wir verarbeiten die Daten Ihrer Anrufer als Auftragsverarbeiter auf Grundlage eines Vertrags nach Art. 28 DSGVO.</p></div>
          <div><span class="law-ref">Einwilligung</span><h3>Aufzeichnung nur mit Zustimmung</h3><p>Gespräche werden nur aufgezeichnet, wenn der Anrufer vorher ausdrücklich eingewilligt hat.</p></div>
        </div>
      </div>
    </section>

    <section class="section" id="fragen" aria-labelledby="fragen-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="fragen-title">Häufige Fragen</h2>
        </div>
        <dl class="faq">
          <div><dt>Merken Anrufer, dass sie mit einer KI sprechen?</dt><dd>Ja. Nalvo sagt zu Beginn jedes Gesprächs, dass ein KI-Assistent spricht. Das schreibt Art. 50 der EU-KI-Verordnung vor, deshalb lässt sich der Hinweis nicht abschalten.</dd></div>
          <div><dt>Was passiert bei dringenden Anliegen?</dt><dd>Nalvo stellt den Anruf direkt an einen Mitarbeiter durch. Welche Anliegen als dringend gelten und wer sie bekommt, legen wir bei der Einrichtung gemeinsam fest.</dd></div>
          <div><dt>Muss ich meine Telefonnummer ändern?</dt><dd>Nein. Ihre Nummer bleibt. Bei Ihrem Telefonanbieter wird eine Rufumleitung eingerichtet, damit Nalvo die Anrufe annehmen kann.</dd></div>
          <div><dt>Werden die Gespräche aufgezeichnet?</dt><dd>Nur wenn Sie das beauftragen und der Anrufer vorher ausdrücklich einwilligt. Ohne Aufzeichnung hält Nalvo das Anliegen als strukturierte Notiz fest.</dd></div>
          <div><dt>Mit welchem CRM arbeitet Nalvo zusammen?</dt><dd>Der erste Anschluss ist für onOffice enterprise geplant. Unabhängig davon bekommen Sie jede Gesprächsnotiz und jeden Termin per E-Mail.</dd></div>
          <div><dt>Was kostet Nalvo?</dt><dd>Das hängt davon ab, welche Anrufe und E-Mails Nalvo übernehmen soll. In der Regel gibt es eine einmalige Einrichtung und eine monatliche Grundgebühr. Nach dem kostenlosen Beratungstermin erhalten Sie ein festes Angebot.</dd></div>
        </dl>
      </div>
    </section>

{CLOSING}'''

from nalvo_mail import section as mail_section
MAIN = MAIN.replace('    <section class="section" aria-labelledby="ablauf-title">',
                    mail_section(LOGO_SMALL) + '\n\n    <section class="section alt" aria-labelledby="ablauf-title">', 1)
assert 'id="postfach"' in MAIN

page('', 'Nalvo · KI-Telefonie für Immobilienmakler',
     'Nalvo nimmt Anrufe an, erfasst Name, Objekt und Rückrufnummer, trägt Besichtigungen ein und sortiert E-Mails. Für Immobilienmakler und Dienstleister mit viel Anrufaufkommen.',
     MAIN)
