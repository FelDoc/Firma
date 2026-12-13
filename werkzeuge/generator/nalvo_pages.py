from nalvo_shell import I, page, CTA
from nalvo_home import CLOSING


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items) + '</ul>'


# ---------------- Leistungen ----------------
LEISTUNGEN = f'''    <section class="page-hero" aria-labelledby="t">
      <div class="wrap">
        <h1 id="t" data-enter style="--e:1">Telefon, Postfach und CRM: was Nalvo übernimmt</h1>
        <p class="lead" data-enter style="--e:2">Drei Bausteine, die einzeln oder zusammen laufen. Wir richten sie gemeinsam mit Ihnen ein: Begrüßung, Wissen über Ihre Objekte, Gesprächsabläufe und Weiterleitungsregeln.</p>
      </div>
    </section>

    <section class="section flush" aria-label="Die drei Bausteine">
      <div class="wrap">
        <div class="feature" id="telefonie">
          <div>
            <h2>KI-Telefonie</h2>
            <p>Nalvo beantwortet eingehende Anrufe rund um die Uhr. Es erfasst Name, Anliegen und Rückrufnummer, beantwortet Standardfragen und trägt Termine ein. Dringende Anliegen gehen direkt an einen Mitarbeiter.</p>
            {checks(["Begrüßung mit Ihrem Firmennamen und offenem KI-Hinweis", "Name, Objekt oder Thema und Rückrufnummer als strukturierte Notiz", "Antworten auf Standardfragen aus Ihrer Wissensbasis", "Besichtigungen und Rückrufe direkt im Kalender", "Durchstellen nach Ihren Regeln, wenn es dringend ist"])}
          </div>
          <div class="feature-visual" aria-hidden="true">
            <div class="mini">
              <div class="mini-row"><span class="mini-icon ring">{I['phone']}</span><span><b>Eingehender Anruf</b><small>Nalvo nimmt an · 00:38</small></span><span class="tag teal">Live</span></div>
              <div class="field-line"><span>Name</span>Jonas Weber</div>
              <div class="field-line"><span>Anliegen</span>Gewerbefläche, Bürohaus am Markt</div>
              <div class="field-line"><span>Rückruf</span>Morgen zwischen 9 und 11 Uhr</div>
              <div class="field-line"><span>Nächster Schritt</span>Rückruf im Kalender eingetragen</div>
              <div class="mini-actions"><span class="mini-btn">Notiz öffnen</span><span class="mini-btn ghost">Anrufer zurückrufen</span></div>
            </div>
          </div>
        </div>

        <div class="feature flip" id="e-mail">
          <div>
            <h2>E-Mail-Automatisierung</h2>
            <p>Eingehende E-Mails werden erkannt, nach Thema sortiert und mit einem Antwortentwurf versehen. Routinefälle lassen sich automatisch beantworten, alles Wichtige bleibt bei Ihnen zur Freigabe.</p>
            {checks(["Sortierung nach Thema, zum Beispiel Exposé, Besichtigung, Mieteranliegen", "Antwortentwurf zu jeder Mail, in Ihrem Ton", "Automatische Antwort nur für Fälle, die Sie freigeben", "Wichtiges bleibt markiert, bis Sie es abschicken"])}
            <p class="feature-link"><a class="text-link" href="../#postfach"><span>Postfach-Vorschau ansehen</span>{I['arrow']}</a></p>
          </div>
          <div class="feature-visual" aria-hidden="true">
            <div class="mini">
              <div class="crm-head"><span class="mini-icon">{I['mail']}</span>Posteingang<span class="tag">Heute</span></div>
              <div class="inbox-row"><b>Exposé-Anfrage Gartenstraße</b><small>Automatisch beantwortet, Exposé angehängt</small><span class="tag teal">Erledigt</span></div>
              <div class="inbox-row"><b>Frage zur Nebenkostenabrechnung</b><small>Antwortentwurf liegt bereit</small><span class="tag warn">Freigabe</span></div>
              <div class="inbox-row"><b>Besichtigung verschieben</b><small>Zwei neue Termine vorgeschlagen</small><span class="tag">Termin</span></div>
              <div class="inbox-row"><b>Kaufpreisangebot Einfamilienhaus</b><small>Wichtig, wartet auf Sie</small><span class="tag warn">Freigabe</span></div>
            </div>
          </div>
        </div>

        <div class="feature" id="crm">
          <div>
            <h2>Anbindung an Ihr CRM</h2>
            <p>Gesprächsnotizen, Kontakte und Termine landen direkt in Ihrem Kundenverwaltungssystem. So müssen Sie nichts abtippen und sehen im CRM, wer angerufen hat und warum.</p>
            {checks(["Neue Kontakte mit Telefonnummer und Anliegen", "Gesprächsnotiz am richtigen Objekt", "Termine im Kalender Ihres Systems", "Zusätzlich jede Notiz per E-Mail an Sie"])}
            <p class="badge-planned"><i aria-hidden="true"></i>Erster Anschluss geplant: onOffice enterprise</p>
          </div>
          <div class="feature-visual" aria-hidden="true">
            <div class="mini">
              <div class="crm-head"><span class="mini-icon">{I['db']}</span>Neuer Eintrag<span class="tag">CRM</span></div>
              <div class="field-line"><span>Kontakt</span>Anna Berger, Mobil</div>
              <div class="field-line"><span>Objekt</span>3-Zimmer-Wohnung, Gartenstraße</div>
              <div class="field-line"><span>Notiz</span>Möchte die Wohnung diese Woche ansehen.</div>
              <div class="field-line"><span>Termin</span>Donnerstag, 17:30 Uhr</div>
              <div class="field-line"><span>Quelle</span>Anruf, angenommen von Nalvo</div>
            </div>
          </div>
        </div>
      </div>
    </section>

{CLOSING}'''

from nalvo_calls import block as calls_block
LEISTUNGEN = LEISTUNGEN.replace('        <div class="feature flip" id="e-mail">', calls_block() + '\n\n        <div class="feature flip" id="e-mail">', 1)
assert 'id="call-app"' in LEISTUNGEN

page('leistungen', 'Leistungen: KI-Telefonie, E-Mail und CRM',
     'KI-Telefonie, E-Mail-Automatisierung und CRM-Anbindung im Detail: was Nalvo bei Anrufen und E-Mails übernimmt und was bei Ihnen zur Freigabe bleibt.',
     LEISTUNGEN, active='leistungen')


# ---------------- Ablauf ----------------
ABLAUF = f'''    <section class="page-hero" aria-labelledby="t">
      <div class="wrap">
        <h1 id="t" data-enter style="--e:1">Was bei einem Anruf passiert</h1>
        <p class="lead" data-enter style="--e:2">Vom Klingeln bis zur Notiz in Ihrem System, Schritt für Schritt am Beispiel einer Besichtigungsanfrage.</p>
      </div>
    </section>

    <section class="section flush" aria-label="Die vier Schritte">
      <div class="wrap">
        <ol class="timeline">
          <li>
            <span class="step-no">01</span>
            <div class="t-text"><h2>Der Anruf kommt an</h2><p>Nalvo meldet sich mit Ihrem Firmennamen, sagt offen, dass ein KI-Assistent spricht, und fragt nach dem Anliegen.</p></div>
            <div class="t-visual" aria-hidden="true"><div class="mini"><div class="msg-row ai full"><span class="who">Nalvo</span><div class="bubble">Guten Tag, hier spricht der KI-Assistent von Muster Immobilien. Worum geht es bei Ihrem Anruf?</div></div></div></div>
          </li>
          <li>
            <span class="step-no">02</span>
            <div class="t-text"><h2>Das Anliegen wird erfasst</h2><p>Name, Objekt oder Thema und Rückrufnummer werden strukturiert festgehalten. Standardfragen beantwortet Nalvo aus der Wissensbasis, die wir mit Ihnen anlegen.</p></div>
            <div class="t-visual" aria-hidden="true"><div class="mini">
              <div class="field-line"><span>Name</span>Anna Berger</div>
              <div class="field-line"><span>Objekt</span>3-Zimmer-Wohnung, Gartenstraße</div>
              <div class="field-line"><span>Rückruf</span>Mobilnummer erfasst</div>
              <div class="field-line"><span>Wunsch</span>Besichtigung diese Woche</div>
            </div></div>
          </li>
          <li>
            <span class="step-no">03</span>
            <div class="t-text"><h2>Der nächste Schritt ist klar</h2><p>Ein Termin wird eingetragen, eine Nachricht hinterlegt oder ein Mitarbeiter angerufen. Was dringend ist und wer erreichbar sein soll, legen Sie fest.</p></div>
            <div class="t-visual" aria-hidden="true"><div class="mini">
              <div class="mini-row"><span class="mini-icon">{I['cal']}</span><span><b>Termin eingetragen</b><small>Donnerstag, 17:30 Uhr</small></span><span class="tag teal">Erledigt</span></div>
              <div class="mini-row"><span class="mini-icon">{I['note']}</span><span><b>Nachricht hinterlegt</b><small>wenn kein Termin gewünscht ist</small></span></div>
              <div class="mini-row"><span class="mini-icon navy">{I['forward']}</span><span><b>Durchstellen</b><small>bei dringenden Anliegen</small></span></div>
            </div></div>
          </li>
          <li>
            <span class="step-no">04</span>
            <div class="t-text"><h2>Ihr System ist aktuell</h2><p>Die Notiz erscheint im CRM und die Bestätigung geht per E-Mail an Sie. Der erste CRM-Anschluss ist für onOffice enterprise geplant.</p></div>
            <div class="t-visual" aria-hidden="true"><div class="mini">
              <div class="crm-head"><span class="mini-icon">{I['mail']}</span>E-Mail an Sie<span class="tag">16:44</span></div>
              <div class="field-line"><span>Betreff</span>Neue Besichtigung: Anna Berger</div>
              <div class="field-line"><span>Termin</span>Donnerstag, 17:30 Uhr</div>
              <div class="field-line"><span>Notiz</span>Im CRM am Objekt gespeichert</div>
            </div></div>
          </li>
        </ol>
      </div>
    </section>

    <section class="section band" aria-labelledby="recht-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="recht-title">Gesetzliche Vorgaben im Gespräch</h2>
          <p>Diese Regeln sind fest eingebaut und gelten bei jedem Gespräch.</p>
        </div>
        <div class="law-grid">
          <div><span class="law-ref">Art. 50 EU-KI-Verordnung</span><h3>Offener KI-Hinweis</h3><p>Der Hinweis auf die KI ist Pflicht und fest eingebaut. Nalvo nennt ihn zu Beginn jedes Gesprächs, bevor es um das Anliegen geht.</p></div>
          <div><span class="law-ref">Art. 28 DSGVO</span><h3>Vertrag zur Auftragsverarbeitung</h3><p>Die Daten Ihrer Anrufer verarbeiten wir als Auftragsverarbeiter auf Grundlage eines Vertrags nach Art. 28 DSGVO. Verantwortlich bleiben Sie.</p></div>
          <div><span class="law-ref">Einwilligung</span><h3>Aufzeichnung nur mit Zustimmung</h3><p>Gespräche werden nur aufgezeichnet, wenn Sie es beauftragen und der Anrufer vorher ausdrücklich eingewilligt hat.</p></div>
        </div>
        <p class="band-note">Informieren Sie Ihre Anrufer in Ihrer eigenen Datenschutzerklärung über den Einsatz von Nalvo. Mehr dazu in unseren <a href="../agb/">AGB</a> und der <a href="../datenschutz/">Datenschutzerklärung</a>.</p>
      </div>
    </section>

{CLOSING}'''

page('ablauf', 'Ablauf: was bei einem Anruf passiert',
     'Schritt für Schritt: wie Nalvo einen Anruf annimmt, das Anliegen erfasst, Termine einträgt oder durchstellt, und welche Rechtsregeln dabei gelten.',
     ABLAUF, active='ablauf')


# ---------------- Sprechtest ----------------
SPRECHTEST = f'''    <section class="page-hero" aria-labelledby="t">
      <div class="wrap">
        <h1 id="t" data-enter style="--e:1">Sprechtest: typische Sätze anhören</h1>
        <p class="lead" data-enter style="--e:2">Schreiben Sie einen Satz oder wählen Sie eine Vorlage. Vorgelesen wird mit einer Stimme Ihres Geräts, nicht mit der Stimme von Nalvo.</p>
      </div>
    </section>

    <section class="section flush" aria-label="Sprechtest">
      <div class="wrap">
        <div class="speech">
          <div class="panel" id="speech-box">
            <div class="field">
              <span class="label" id="tpl-label">Vorlagen</span>
              <div class="chips" role="group" aria-labelledby="tpl-label">
                <button class="chip" type="button" data-text="Guten Tag, Sie sprechen mit dem KI-Assistenten von Muster Immobilien. Worum geht es bei Ihrem Anruf?">Begrüßung</button>
                <button class="chip" type="button" data-text="Vielen Dank. Ich habe den Besichtigungstermin für Donnerstag um 17:30 Uhr eingetragen. Sie erhalten gleich eine Bestätigung per E-Mail.">Terminbestätigung</button>
                <button class="chip" type="button" data-text="Die Wohnung ist noch verfügbar. Ich schicke Ihnen das Exposé per E-Mail. Soll ich Ihnen gleich einen Besichtigungstermin anbieten?">Exposé-Anfrage</button>
              </div>
            </div>
            <div class="field">
              <label for="speech-text">Text zum Vorlesen</label>
              <textarea id="speech-text" maxlength="400" rows="4">Guten Tag, hier ist der KI-Assistent von Muster Immobilien. Ich helfe Ihnen gern weiter. Möchten Sie einen Besichtigungstermin vereinbaren?</textarea>
            </div>
            <div class="field field-last">
              <label for="voice-select">Stimme</label>
              <select id="voice-select"><option value="">Standardstimme des Browsers</option></select>
            </div>
            <div class="speech-controls">
              <button class="btn" id="speak-btn" type="button"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>Vorlesen</button>
              <button class="btn ghost" id="stop-btn" type="button"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="6" width="12" height="12" rx="2"/></svg>Stopp</button>
              <div class="meter" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
            </div>
            <p class="status-line" id="speech-msg" role="status" aria-live="polite"></p>
          </div>
          <div class="panel">
            <h2>Was Sie hier hören</h2>
            <p>Der Sprechtest zeigt, wie typische Sätze aus einem Telefonat klingen. Die Stimme kommt von Ihrem Gerät. Die Stimme, mit der Nalvo am Telefon spricht, hören Sie im Beratungstermin mit dem Thema „Demo der KI-Telefonie“.</p>
            <p>In der echten Anwendung meldet sich Nalvo mit dem Namen Ihrer Firma, führt ein vollständiges Gespräch und übergibt bei Bedarf an einen Mitarbeiter.</p>
            <hr class="divider">
            <h2>Welche Stimme am besten klingt</h2>
            <p>Das hängt vom Browser ab. Am natürlichsten klingen Stimmen mit „Natural“ oder „Online“ im Namen (Microsoft Edge) und „Google Deutsch“ (Chrome). Auf Apple-Geräten lassen sich in den Systemeinstellungen unter Bedienungshilfen „Premium“-Stimmen laden. Die beste verfügbare deutsche Stimme ist automatisch vorgewählt.</p>
            <hr class="divider">
            <p class="small">Ihr Text wird von uns nicht gespeichert. Bei Online-Stimmen kann der Browser-Hersteller den Text zur Sprachausgabe erhalten, siehe <a href="../datenschutz/#sprechtest">Datenschutz</a>.</p>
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
      <div class="wrap">
        <h1 id="t" data-enter style="--e:1">Beratungstermin buchen</h1>
        <p class="lead" data-enter style="--e:2">Wählen Sie Tag und Uhrzeit und tragen Sie Ihre Daten ein. Das Gespräch ist kostenlos und unverbindlich.</p>
        <ul class="meet" data-enter style="--e:3">
          <li>{I['clock']}45 Minuten</li>
          <li>{I['phone']}per Telefon oder Video, wie Sie möchten</li>
          <li>{I['user']}mit Felix Docter</li>
        </ul>
      </div>
    </section>

    <section class="section flush" aria-label="Terminbuchung">
      <div class="wrap">
        <p class="demo-note" id="demo-note" hidden><strong>Vorschau:</strong><span>Die Termine sind Beispiele. Buchungen werden nicht gespeichert und es werden keine E-Mails verschickt.</span></p>
        <script>if (window.NALVO_CONFIG && window.NALVO_CONFIG.demo) document.getElementById('demo-note').hidden = false;</script>
        <div class="book" id="booking-app">
          <div>
            <h2 class="book-step">Tag und Uhrzeit wählen</h2>
            <div class="legend" aria-hidden="true"><span><i></i>frei</span><span><i class="sel"></i>gewählt</span><span><i class="booked"></i>belegt</span></div>
            <div class="days" id="slots" aria-live="polite">
              <p class="note">Termine werden geladen …</p>
            </div>
            <p class="note note-mail">Lieber per E-Mail? Schreiben Sie an <a href="mailto:felixdocter@icloud.com" data-contact-mail>felixdocter@icloud.com</a> oder rufen Sie an: <a href="tel:+491605006190">+49 160 5006190</a>.</p>
          </div>
          <div class="book-side">
          <form class="panel book-form" id="booking-form" novalidate>
            <h2 class="form-title">Ihre Angaben</h2>
            <p class="summary" id="b-summary">Noch kein Termin gewählt.</p>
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
            <button class="btn" type="submit" id="b-submit">Termin buchen</button>
            <p class="form-msg" id="b-msg" role="status" aria-live="polite"></p>
          </form>
          <div class="panel book-done" id="b-done" tabindex="-1" hidden>
            <span class="done-ic">{I['check']}</span>
            <h2 id="b-done-title">Ihr Termin ist gebucht</h2>
            <p class="done-when" id="b-done-when"></p>
            <p id="b-done-text"></p>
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
