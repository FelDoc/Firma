# Ruftakt-Unterseiten (Leistungen, Ablauf, Sprechtest, Termin), Welt „Abendbüro mit Exposé“ (DESIGN.md, Abschnitt 2).
# Gestaltung in assets/pages.css; Abschluss am Abend (closing-night) und Rechtsband (law-night) stehen in assets/style.css.
from nalvo_shell import I, page, CTA, pic
from nalvo_home import closing

# Seiten-CSS der Unterseiten (home.css lädt nur die Startseite)
HEAD_CSS = '\n  <link rel="stylesheet" href="../assets/pages.min.css">'

# Grundriss-Ecke als Ornament über Fotos (Wand, Tür mit Schwenkbogen, Fenster), ohne Maße
PLAN_CORNER = '''<svg class="plan-corner" viewBox="0 0 220 140" aria-hidden="true" focusable="false"><path class="pc-wall" d="M4 4 V136 H216"/><path class="pc-door" d="M4 52 A44 44 0 0 1 48 96 M4 96 H48"/><path class="pc-win" d="M120 136 H184 M120 130 H184"/></svg>'''


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items) + '</ul>'


def datasheet(rows, cls='', title=''):
    """Exposé-Datenblatt: Schlüssel in Mono links, Wert rechts, Haarlinien, 2-px-Linie oben."""
    head = f'<p class="ds-title">{title}</p>' if title else ''
    body = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'<div class="ds {cls}">{head}<dl>{body}</dl></div>'


def _day_width(img):
    """sizes-Breite des Tag-Kopffotos ab 1024 px: Rahmen 46 % breit und bis 860 px hoch, Foto füllt ihn (cover).
    Benötigte Breite = max(Rahmenbreite, Rahmenhöhe × Seitenverhältnis); Hochformate brauchen so keine 1024er-Datei."""
    import glob, os, re
    from nalvo_shell import OUT
    fs = sorted((int(m.group(1)), f) for f in glob.glob(os.path.join(OUT, 'assets', 'img', img + '-*.webp'))
                if (m := re.match(re.escape(img) + r'-(\d+)\.webp$', os.path.basename(f))))
    if not fs:
        return '90vw'
    from PIL import Image
    with Image.open(fs[-1][1]) as im:
        w, h = im.size
    return f'max(46vw, {round(860 * w / h)}px)'


def sub_hero(h1, lead, img, alt, sheet='', variant='day', extra=''):
    """Seitenkopf mit eigenem Foto. day: Exposé-Tag (Foto rechts randabfallend), calm: Rechtsseiten (ruhiger, niedriger)."""
    plan = PLAN_CORNER if variant == 'day' else ''
    lead = f'\n          <p class="lead" data-enter style="--e:2">{lead}</p>' if lead else ''
    return f'''    <section class="sh sh-{variant}" aria-labelledby="t">
      <figure class="sh-photo">
        {pic(img, alt, '(min-width: 1024px) ' + (_day_width(img) if variant == 'day' else '46vw') + ', 100vw', 'sh-img', eager=True)}{plan}
      </figure>
      <div class="wrap sh-grid">
        <div class="sh-text">
          <h1 id="t" data-enter style="--e:1">{h1}</h1>{lead}{extra}
        </div>
        <div class="sh-sheet" data-enter style="--e:3">{sheet}</div>
      </div>
    </section>'''


# ---------------- Leistungen ----------------
def spec(items):
    """Leistungsumfang als Liste zwischen Haarlinien."""
    return '<ul class="spec">' + ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items) + '</ul>'


MINI_TEL = f'''<div class="mini">
              <div class="mini-row"><span class="mini-icon ring">{I['phone']}</span><span><b>Eingehender Anruf</b><small>Ruftakt nimmt an · 00:38</small></span><span class="tag teal">Live</span></div>
              <div class="field-line"><span>Name</span><span>Jonas Weber</span></div>
              <div class="field-line"><span>Anliegen</span><span>Gewerbefläche, Bürohaus am Markt</span></div>
              <div class="field-line"><span>Rückruf</span><span>Morgen zwischen 9 und 11 Uhr</span></div>
              <div class="field-line"><span>Nächster Schritt</span><span>Rückruf im Kalender eingetragen</span></div>
            </div>'''

MINI_MAIL = f'''<div class="mini">
              <div class="crm-head"><span class="mini-icon">{I['mail']}</span><span class="crm-title">Posteingang</span><span class="tag">Heute</span></div>
              <div class="inbox-row"><b>Exposé-Anfrage Gartenstraße</b><small>Automatisch beantwortet, Exposé angehängt</small><span class="tag teal">Erledigt</span></div>
              <div class="inbox-row"><b>Frage zur Nebenkostenabrechnung</b><small>Antwortentwurf liegt bereit</small><span class="tag warn">Freigabe</span></div>
              <div class="inbox-row"><b>Besichtigung verschieben</b><small>Zwei neue Termine vorgeschlagen</small><span class="tag">Termin</span></div>
              <div class="inbox-row"><b>Kaufpreisangebot Einfamilienhaus</b><small>Wichtig, wartet auf Sie</small><span class="tag warn">Freigabe</span></div>
            </div>'''

MINI_CRM = f'''<div class="mini">
              <div class="crm-head"><span class="mini-icon">{I['db']}</span><span class="crm-title">Neuer Eintrag</span><span class="tag">CRM</span></div>
              <div class="field-line"><span>Kontakt</span><span>Anna Berger, Mobil</span></div>
              <div class="field-line"><span>Objekt</span><span>3-Zimmer-Wohnung, Gartenstraße</span></div>
              <div class="field-line"><span>Notiz</span><span>Möchte die Wohnung diese Woche ansehen.</span></div>
              <div class="field-line"><span>Termin</span><span>Donnerstag, 17:30 Uhr</span></div>
              <div class="field-line"><span>Quelle</span><span>Anruf, angenommen von Ruftakt</span></div>
            </div>'''


def card(mini):
    """Programmausschnitt, der wie ein Zettel auf dem Foto liegt."""
    return f'''<figure class="lv-card">
            <div aria-hidden="true">{mini}</div>
            <figcaption>Beispiel mit Musterdaten</figcaption>
          </figure>'''


TEL_TEXT = 'Ruftakt nimmt eingehende Anrufe rund um die Uhr an. Es erfasst Name, Anliegen und Rückrufnummer, beantwortet Standardfragen und trägt Termine ein. Dringende Anliegen gehen direkt an einen Mitarbeiter.'
TEL_ITEMS = ["Begrüßung mit Ihrem Firmennamen und offenem KI-Hinweis", "Name, Objekt oder Thema und Rückrufnummer als strukturierte Notiz", "Antworten auf Standardfragen aus Ihrer Wissensbasis", "Besichtigungen und Rückrufe direkt im Kalender", "Durchstellen nach Ihren Regeln, wenn es dringend ist"]
MAIL_TEXT = 'Ruftakt erkennt eingehende E-Mails, sortiert sie nach Thema und legt einen Antwortentwurf an. Routinefälle lassen sich automatisch beantworten, alles Wichtige bleibt bei Ihnen zur Freigabe.'
MAIL_ITEMS = ["Sortierung nach Thema, zum Beispiel Exposé, Besichtigung, Mieteranliegen", "Antwortentwurf zu jeder Mail, in Ihrem Ton", "Automatische Antwort nur für Fälle, die Sie freigeben", "Wichtiges bleibt markiert, bis Sie es abschicken"]
CRM_TEXT = 'Gesprächsnotizen, Kontakte und Termine landen direkt in Ihrem Kundenverwaltungssystem. Mit der geplanten Anbindung entfällt das Abtippen, und im CRM steht, wer angerufen hat und warum.'
CRM_ITEMS = ["Neue Kontakte mit Telefonnummer und Anliegen", "Gesprächsnotiz am richtigen Objekt", "Termine im Kalender Ihres Systems", "Zusätzlich jede Notiz per E-Mail an Sie"]

INDEX = [('telefonie', '01', 'KI-Telefonie'), ('anrufe', '02', 'Ein Tag am Telefon'), ('e-mail', '03', 'E-Mail-Automatisierung'), ('crm', '04', 'CRM-Anbindung')]
DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg>'
index_rows = ''.join(f'<li><a href="#{a}"><span class="ds-key">{n}</span><span class="ds-val">{t}</span>{DOWN}</a></li>' for a, n, t in INDEX)
LV_INDEX = f'''<nav class="ds ds-index" aria-label="Auf dieser Seite"><ol>{index_rows}</ol></nav>'''

LEISTUNGEN = f'''{sub_hero('Telefon, Postfach und CRM: was Ruftakt übernimmt',
    'Wir richten Ruftakt gemeinsam mit Ihnen auf Ihr Büro ein: Begrüßung, Wissen über Ihre Objekte, Gesprächsabläufe und Weiterleitungsregeln.',
    'raum-neubau-wohnraum', 'Leerer Neubau-Wohnraum mit bodentiefer Fensterfront zu Baumkronen, hellem Eichendielenboden und Sichtbetondecke.',
    LV_INDEX)}

    <section class="lv lv-tel" id="telefonie" aria-labelledby="telefonie-t">
      <div class="wrap lv-grid">
        <div class="lv-media">
          {pic('buero-schreibtisch-abend', '', '(min-width: 1024px) 80vw, 100vw', 'lv-img')}
          {card(MINI_TEL)}
        </div>
        <div class="lv-text">
          <h2 id="telefonie-t">KI-Telefonie</h2>
          <p>{TEL_TEXT}</p>
          {spec(TEL_ITEMS)}
          <p class="module-link"><a class="text-link" href="#anrufe"><span>Ein Tag am Telefon im Beispiel</span>{I['arrow']}</a></p>
        </div>
      </div>
    </section>

{{CALLS}}

    <section class="lv lv-mail" id="e-mail" aria-labelledby="e-mail-t">
      <div class="wrap lv-grid">
        <div class="lv-text">
          <h2 id="e-mail-t">E-Mail-Automatisierung</h2>
          <p>{MAIL_TEXT}</p>
          {spec(MAIL_ITEMS)}
          <p class="module-link"><a class="text-link" href="../#postfach"><span>Postfach-Vorschau auf der Startseite ansehen</span>{I['arrow']}</a></p>
        </div>
        <div class="lv-media">
          {pic('expose-mappe', '', '(min-width: 1024px) 50vw, 100vw', 'lv-img')}
          {card(MINI_MAIL)}
        </div>
      </div>
    </section>

    <section class="lv-crm" id="crm" aria-labelledby="crm-t">
      <div class="crm-stage">
        {pic('schluesselbrett', 'Hausschlüssel mit leeren Anhängern an Messinghaken auf einer Eichenleiste, daneben ein gerahmtes Hausbild.', '(max-width: 720px) 150vw, 100vw', 'crm-img')}
        <div class="wrap crm-pin">{card(MINI_CRM)}</div>
      </div>
      <div class="wrap crm-grid">
        <h2 id="crm-t">Anbindung an Ihr CRM</h2>
        <div class="crm-text">
          <p>{CRM_TEXT}</p>
          {spec(CRM_ITEMS)}
          <p class="badge-planned"><i aria-hidden="true"></i>Erster Anschluss geplant: onOffice enterprise</p>
        </div>
      </div>
    </section>

{closing('Welche Anrufe soll Ruftakt übernehmen?', 'abend-fenster-innen', 'Das klären wir im Beratungstermin, zusammen mit der Frage, wie Ruftakt in die Abläufe Ihres Büros passt. Kostenlos und unverbindlich.')}'''

from nalvo_calls import block as calls_block
LEISTUNGEN = LEISTUNGEN.replace('{CALLS}', calls_block(), 1)
assert 'id="call-app"' in LEISTUNGEN

page('leistungen', 'Leistungen: KI-Telefonie, E-Mail und CRM',
     'KI-Telefonie, E-Mail-Automatisierung und CRM-Anbindung im Detail: was Ruftakt bei Anrufen und E-Mails übernimmt und was bei Ihnen zur Freigabe bleibt.',
     LEISTUNGEN, active='leistungen', extra_head=HEAD_CSS)


# ---------------- Ablauf ----------------
def ex_line(t, kind, text):
    """Zeile im Gesprächsausschnitt: Zeit, Sprecher in Mono, gesprochener Satz."""
    who = {'ai': 'Ruftakt', 'caller': 'Anruferin'}[kind]
    return f'<div class="ex-row {kind}"><time>{t}</time><span class="who">{who}</span><p>{text}</p></div>'


def ex_sys(t, icon, text):
    return f'<div class="ex-row is-sys"><time>{t}</time><span class="ex-sys">{I[icon]}{text}</span></div>'


def ex_card(t, html):
    return f'<div class="ex-row is-card"><time>{t}</time><div class="ex-card">{html}</div></div>'


STEPS = [
    ('Der Anruf kommt an',
     'Ruftakt meldet sich mit Ihrem Firmennamen, sagt offen, dass ein KI-Assistent spricht, und fragt nach dem Anliegen.',
     ex_sys('00:00', 'phone', 'Eingehender Anruf, Ruftakt nimmt an')
     + ex_line('00:01', 'ai', 'Guten Tag, hier spricht der KI-Assistent von Muster Immobilien. Wie kann ich Ihnen helfen?')),
    ('Das Anliegen wird erfasst',
     'Ruftakt hält Name, Objekt oder Thema und Rückrufnummer strukturiert fest. Standardfragen beantwortet es aus der Wissensbasis, die wir bei der Einrichtung mit Ihnen anlegen.',
     ex_line('00:09', 'caller', 'Ich interessiere mich für die 3-Zimmer-Wohnung in der Gartenstraße. Kann ich sie diese Woche noch ansehen?')
     + ex_card('00:21', '''<div class="mini">
                  <div class="field-line"><span>Name</span><span>Anna Berger</span></div>
                  <div class="field-line"><span>Objekt</span><span>3-Zimmer-Wohnung, Gartenstraße</span></div>
                  <div class="field-line"><span>Rückruf</span><span>Mobilnummer erfasst</span></div>
                  <div class="field-line"><span>Wunsch</span><span>Besichtigung diese Woche</span></div>
                </div>''')),
    ('Termin, Nachricht oder Durchstellen',
     'Ruftakt trägt einen Termin ein, hinterlegt eine Nachricht oder ruft einen Mitarbeiter an. Was dringend ist und wer erreichbar sein soll, legen Sie fest.',
     ex_sys('00:58', 'search', 'Ruftakt prüft freie Besichtigungstermine')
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
                  <div class="crm-head"><span class="mini-icon">{I['mail']}</span><span class="crm-title">E-Mail an Sie</span><span class="tag">16:44</span></div>
                  <div class="field-line"><span>Betreff</span><span>Neue Besichtigung: Anna Berger</span></div>
                  <div class="field-line"><span>Termin</span><span>Donnerstag, 17:30 Uhr</span></div>
                  <div class="field-line"><span>Notiz</span><span>Im Anhang dieser E-Mail</span></div>
                </div>''')),
]
steps_html = '\n'.join(f'''          <li class="tl-step" data-tl-step>
            <span class="tl-pin" aria-hidden="true">{n}</span>
            <div class="tl-text">
              <h3>{t}</h3>
              <p>{d}</p>
            </div>
            <div class="tl-ex">
              {ex}
            </div>
          </li>''' for n, (t, d, ex) in enumerate(STEPS, 1))

AB_SHEET = datasheet([('Beispiel', 'Besichtigungsanfrage'), ('Anruferin', 'Anna Berger, Musterdaten'), ('Gesprächsdauer', '2:18 min'), ('Schritte', '4, vom Klingeln bis zur Notiz')])

ABLAUF = f'''{sub_hero('Was bei einem Anruf passiert',
    'Vom Klingeln bis zur Notiz in Ihrem System, Schritt für Schritt am Beispiel einer Besichtigungsanfrage.',
    'raum-treppenhaus', 'Altbautreppenhaus mit Eichenstufen, gedrechseltem Holzgeländer und hohem Fenster im Tageslicht.',
    AB_SHEET)}

    <section class="tl-section" aria-labelledby="schritte-t">
      <div class="wrap">
        <h2 id="schritte-t" class="sr-only">Die vier Schritte</h2>
        <div class="tl-head">
          <p class="tl-caller"><b>Anna Berger</b><span>Mobil · Besichtigung</span></p>
          <p class="tl-note">Beispiel mit Musterdaten</p>
        </div>
        <div class="tl-wrap" data-tl>
          <span class="tl-route" aria-hidden="true"></span>
          <ol class="tl">
{steps_html}
          </ol>
        </div>
      </div>
    </section>

    <section class="law-day law-sub" aria-labelledby="recht-title">
      <div class="wrap ln-grid">
        <div class="law-head">
          <h2 id="recht-title">Gesetzliche Vorgaben im Gespräch</h2>
          <p>Diese Regeln sind fest eingebaut und gelten bei jedem Gespräch.</p>
          <p class="band-note">Informieren Sie Ihre Anrufer in Ihrer eigenen Datenschutzerklärung über den Einsatz von Ruftakt. Mehr dazu in unseren <a href="../agb/">AGB</a> und der <a href="../datenschutz/">Datenschutzerklärung</a>.</p>
        </div>
        <dl class="law-list">
          <div><dt><span class="law-ref">Art. 50 EU-KI-Verordnung</span>Offener KI-Hinweis</dt><dd>Der Hinweis auf die KI ist Pflicht und fest eingebaut. Ruftakt nennt ihn zu Beginn jedes Gesprächs, bevor es um das Anliegen geht.</dd></div>
          <div><dt><span class="law-ref">Art. 28 DSGVO</span>Vertrag zur Auftragsverarbeitung</dt><dd>Die Daten Ihrer Anrufer verarbeiten wir als Auftragsverarbeiter auf Grundlage eines Vertrags nach Art. 28 DSGVO. Verantwortlich bleiben Sie.</dd></div>
          <div><dt><span class="law-ref">Einwilligung</span>Aufzeichnung nur mit Zustimmung</dt><dd>Gespräche werden nur aufgezeichnet, wenn Sie es beauftragen und der Anrufer vorher ausdrücklich eingewilligt hat.</dd></div>
        </dl>
      </div>
    </section>

{closing('Wie klingt das mit Ihren Objekten?', 'abend-treppenhaus', 'Im Beratungstermin sprechen wir über die Anrufe in Ihrem Büro und darüber, wie Ruftakt in Ihre Abläufe passt. Kostenlos und unverbindlich.')}'''

page('ablauf', 'Ablauf: was bei einem Anruf passiert',
     'Schritt für Schritt: wie Ruftakt einen Anruf annimmt, das Anliegen erfasst, Termine einträgt oder durchstellt, und welche Rechtsregeln dabei gelten.',
     ABLAUF, active='ablauf', extra_head=HEAD_CSS)


# ---------------- Sprechtest ----------------
# Pegel als Schallbögen des Logos: Haus und drei Bögen, die Bögen leuchten beim Vorlesen nacheinander auf
WAVES = '''<svg class="meter" viewBox="7 12 46 40" aria-hidden="true" focusable="false"><path class="mt-house" d="M10 34 L21 24 L32 34 V47 H10 Z"/><path class="mt-arc mt-1" d="M38.5 26.6 A7 7 0 0 1 38.5 37.4"/><path class="mt-arc mt-2" d="M43 21.3 A14 14 0 0 1 43 42.7"/><path class="mt-arc mt-3" d="M47.5 15.9 A21 21 0 0 1 47.5 48.1"/></svg>'''

ST_SHEET = datasheet([('Vorlagen', 'Begrüßung, Terminbestätigung, Exposé-Anfrage'), ('Stimme', 'vom Gerät, nicht die Ruftakt-Stimme'), ('Länge', 'bis 400 Zeichen'), ('Ihr Text', 'wird von uns nicht gespeichert')], 'ds-night')

SPRECHTEST = f'''    <div class="pult-band">
    <section class="sh sh-night" aria-labelledby="t">
      <figure class="sh-photo">
        {pic('abend-fenster-innen', 'Tischtelefon mit türkisfarbenem Licht auf einem Schreibtisch, dahinter das Schaufenster mit leeren Aushängen und eine Straße in der Abenddämmerung.', '(max-width: 720px) 160vw, 100vw', 'sh-img', eager=True)}
      </figure>
      <div class="wrap sh-grid">
        <div class="sh-text">
          <h1 id="t" data-enter style="--e:1">Sprechtest: typische Sätze anhören</h1>
          <p class="lead" data-enter style="--e:2">Schreiben Sie einen Satz oder wählen Sie eine Vorlage. Vorgelesen wird mit einer Stimme Ihres Geräts, nicht mit der Stimme von Ruftakt.</p>
        </div>
        <div class="sh-sheet" data-enter style="--e:3">{ST_SHEET}</div>
      </div>
    </section>

    <section class="pult-section" aria-label="Sprechtest">
      <div class="wrap">
        <div class="console" id="speech-box" data-enter style="--e:4">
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
              {WAVES}
              <button class="btn" id="speak-btn" type="button" data-primary-action><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>Text vorlesen</button>
              <button class="btn ghost" id="stop-btn" type="button"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="6" width="12" height="12" rx="2"/></svg>Vorlesen stoppen</button>
            </div>
          </div>
          <p class="status-line" id="speech-msg" role="status" aria-live="polite"></p>
        </div>
      </div>
    </section>
    </div>

    <section class="notes-section" aria-label="Hinweise zum Sprechtest">
      <div class="wrap notes">
        <div class="note-col">
          <h2>Was Sie hier hören</h2>
          <p>Der Sprechtest zeigt, wie typische Sätze aus einem Telefonat klingen. Wie Ruftakt selbst am Telefon klingt, hören Sie im Beratungstermin mit dem Thema „Demo der KI-Telefonie“.</p>
          <p>In der echten Anwendung meldet sich Ruftakt mit dem Namen Ihrer Firma, führt ein vollständiges Gespräch und übergibt bei Bedarf an einen Mitarbeiter.</p>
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
    </section>

{closing('Hören Sie Ruftakt im Beratungstermin.', 'buero-schreibtisch-abend', 'Wählen Sie bei der Buchung das Thema „Demo der KI-Telefonie“. Dann hören Sie, wie Ruftakt selbst am Telefon klingt. Kostenlos und unverbindlich.')}'''

page('sprechtest', 'Sprechtest: typische Sätze anhören',
     'Typische Sätze aus einem Telefonat mit Ruftakt anhören: Text eingeben oder Vorlage wählen, Stimme Ihres Geräts aussuchen und vorlesen lassen.',
     SPRECHTEST, active='sprechtest', extra_head=HEAD_CSS, body_class='sub-night')


# ---------------- Termin ----------------
TE_SHEET = datasheet([('Dauer', '45 Minuten'), ('Form', 'Per Telefon oder Video, wie Sie möchten'), ('Gespräch', 'Mit Felix Docter'), ('Kosten', 'kostenlos und unverbindlich')])

TERMIN = f'''{sub_hero('Beratungstermin buchen',
    'Wählen Sie Tag und Uhrzeit und tragen Sie Ihre Daten ein. Das Gespräch ist kostenlos und unverbindlich.',
    'raum-loggia', 'Leere Loggia mit Holzdielen, Betonbrüstung und Geländer, Blick über Baumkronen und Dächer einer Stadt.',
    TE_SHEET)}

    <section class="book-section" aria-label="Terminbuchung">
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
            <div class="days" id="slots">
              <p class="note">Termine werden geladen …</p>
            </div>
            <div class="book-info">
              <p>Im Beratungstermin klären wir, welche Anrufe Ruftakt übernehmen soll und wie es in die Abläufe Ihres Büros passt. Die Bestätigung mit Kalendereintrag kommt per E-Mail.</p>
              <p class="note note-mail">Lieber per E-Mail? Schreiben Sie an <a href="mailto:felixdocter@icloud.com" data-contact-mail>felixdocter@icloud.com</a> oder rufen Sie an: <a href="tel:+491605006190">+49 160 5006190</a>.</p>
            </div>
          </div>
          <div class="book-side">
          <form class="book-form" id="booking-form" novalidate>
            <h2 class="book-step">Ihre Angaben</h2>
            <p class="summary" id="b-summary" role="status">Noch kein Termin gewählt.</p>
            <div class="field-row">
              <div class="field">
                <label for="b-name">Name</label>
                <input id="b-name" name="name" type="text" autocomplete="name" autocapitalize="words" enterkeyhint="next" required maxlength="80" aria-describedby="b-name-error">
                <p class="field-error" id="b-name-error" hidden></p>
              </div>
              <div class="field">
                <label for="b-email">E-Mail</label>
                <input id="b-email" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" enterkeyhint="next" required maxlength="120" aria-describedby="b-email-error">
                <p class="field-error" id="b-email-error" hidden></p>
              </div>
            </div>
            <div class="field-row">
              <div class="field">
                <label for="b-phone">Telefon <span class="optional">(optional)</span></label>
                <input id="b-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" enterkeyhint="next" maxlength="40" aria-describedby="b-phone-hint">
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
     'Buchen Sie einen kostenlosen Beratungstermin zu Ruftakt: freien Termin wählen, Daten eintragen, Bestätigung mit Kalendereintrag per E-Mail erhalten.',
     TERMIN, extra_head='\n  <script src="../assets/config.js"></script>' + HEAD_CSS)
