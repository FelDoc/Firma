# Ruftakt-Startseite, Welt „Abendbüro mit Exposé“ (siehe DESIGN.md)
from nalvo_shell import I, page, CTA, pic

LOGO_SMALL = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#0F2A44"/><path d="M10 34 L21 24 L32 34 V47 H10 Z" fill="#14B8A6"/><path d="M38.5 26.6 A7 7 0 0 1 38.5 37.4" fill="none" stroke="#FFF" stroke-width="5" stroke-linecap="round"/><path d="M43 21.3 A14 14 0 0 1 43 42.7" fill="none" stroke="#FFF" stroke-width="5" stroke-linecap="round" opacity=".7"/></svg>'

# Grundriss als Linienzeichnung (viewBox 600 × 400). Räume: 1 links oben, 2 rechts oben, 3 links unten, 4 rechts unten.
# Raster (home.css, .plan-rooms): Trennwand oben bei x 260, unten bei x 340, Zwischenwand bei y 230.
PLAN = '''<svg class="plan-svg" viewBox="0 0 600 400" aria-hidden="true" focusable="false">
  <g class="plan-walls">
    <path d="M10 10 H590 V390 H10 Z"/>
    <path d="M260 10 V140 M260 188 V230"/>
    <path d="M10 230 H280 M328 230 H590"/>
    <path d="M340 230 V300 M340 348 V390"/>
  </g>
  <g class="plan-windows">
    <path class="pw-gap" d="M70 10 H190 M400 10 H520 M590 70 V170"/>
    <path d="M70 10 H190 M400 10 H520 M590 70 V170"/>
  </g>
  <g class="plan-doors">
    <path d="M260 140 A48 48 0 0 1 308 188"/>
    <path d="M280 230 A48 48 0 0 0 328 278"/>
    <path d="M340 300 A48 48 0 0 0 292 348"/>
  </g>
  <path class="plan-route" d="M64 190 C 150 190, 205 164, 260 164 S 318 176, 318 200 C 318 250, 300 300, 250 324 C 290 324, 310 324, 340 324 S 430 352, 505 352"/>
  <g class="plan-pins">
    <circle cx="64" cy="190" r="7"/><circle cx="318" cy="200" r="7"/><circle cx="250" cy="324" r="7"/><circle cx="505" cy="352" r="7"/>
  </g>
  <g class="plan-nums">
    <text x="64" y="190">1</text><text x="318" y="200">2</text><text x="250" y="324">3</text><text x="505" y="352">4</text>
  </g>
</svg>'''

CLOSING_TEXT = 'Im Beratungstermin klären wir, welche Anrufe Ruftakt übernehmen soll und wie es in die Abläufe Ihres Büros passt. Kostenlos und unverbindlich.'


def closing(title, img, text=CLOSING_TEXT, mobile=None):
    """Abschluss am Abend: je Seite eigene Überschrift, eigener Satz und eigenes Abendfoto (Gestaltung in style.css)."""
    return f'''    <section class="closing-night" aria-labelledby="closing-title">
      <div class="cn-media">{pic(img, '', '(max-width: 720px) 280vw, (max-width: 1023px) 160vw, 100vw', 'cn-img', mobile=mobile)}</div>
      <div class="wrap cn-grid">
        <h2 id="closing-title">{title}</h2>
        <div class="cn-side">
          <p>{text}</p>
          <ul class="meta-list">
            <li>45 Minuten</li>
            <li>Per Telefon oder Video</li>
            <li>Mit Felix Docter</li>
          </ul>
          <a class="btn btn-lg" href="{{P}}termin/">{CTA} {I['arrow']}</a>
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

# Leistungen als Objektdaten eines Exposés
SERVICES = [
    ('telefonie', 'Telefon', 'Anrufe annehmen',
     'Ruftakt meldet sich mit Ihrem Firmennamen, sagt offen, dass ein KI-Assistent spricht, und erfasst Name, Objekt und Rückrufnummer.'),
    ('e-mail', 'Postfach', 'E-Mails sortieren',
     'Eingehende Mails bekommen ein Thema und einen Antwortentwurf. Routinefälle beantwortet Ruftakt automatisch, wenn Sie das freigegeben haben.'),
    ('telefonie', 'Regeln', 'Dringendes durchstellen',
     'Anrufer mit dringenden Anliegen verbindet Ruftakt direkt mit einem Mitarbeiter. Welche Anliegen als dringend gelten, legen wir bei der Einrichtung gemeinsam mit Ihnen fest.'),
    ('crm', 'System', 'Notizen ins CRM',
     'Gesprächsnotizen, Kontakte und Termine landen in Ihrem Kundenverwaltungssystem. Der erste Anschluss ist für onOffice enterprise geplant.'),
]
service_rows = '\n'.join(f'''            <li>
              <a class="xp-row" href="leistungen/#{a}">
                <span class="xp-key">{k}</span>
                <h3>{t}</h3>
                <p>{d}</p>
                <span class="xp-go" aria-hidden="true">{I['arrow']}</span>
              </a>
            </li>''' for a, k, t, d in SERVICES)

STEPS = [
    ('Der Anruf kommt an', 'Ruftakt meldet sich mit Ihrem Firmennamen und sagt offen, dass ein KI-Assistent spricht.'),
    ('Das Anliegen wird erfasst', 'Ruftakt hält Name, Objekt oder Thema und Rückrufnummer fest und beantwortet Standardfragen direkt.'),
    ('Termin, Nachricht oder Durchstellen', 'Ruftakt trägt einen Termin ein, hinterlegt eine Nachricht oder stellt den Anruf zu Ihnen durch.'),
    ('Die Notiz kommt bei Ihnen an', 'Sie erhalten sie per E-Mail, mit der geplanten CRM-Anbindung auch direkt im System.'),
]
step_items = '\n'.join(f'''          <li class="room room-{i}"><span class="room-no">{i}</span><h3>{t}</h3><p>{d}</p></li>''' for i, (t, d) in enumerate(STEPS, 1))

# Hero: 3D-Szene „Telefon“ (nalvo/assets/stage.js, Quelle werkzeuge/stage/ruftakt-stage-src.js). Sofort sichtbar ist das Standbild
# derselben Szene (hell/dunkel, breit/schmal); die Szene blendet nur auf geeigneten Geräten darüber (Inline-Skript unten).
STILL_ALT = 'Dunkelblaues Tischtelefon auf einem Eichentisch, der Hörer ist abgehoben, davor liegt eine Gesprächsnotiz (3D-Darstellung).'
STILL_SIZES = '(min-width: 1024px) 55vw, 100vw'
MAIN = f'''    <section class="hero-night" aria-labelledby="hero-title" data-hero>
      <div class="hn-media" data-phone3d>
        <div class="hn-still hn-day">{pic('ruftakt-szene', STILL_ALT, STILL_SIZES, 'hn-img', eager=True, mobile='ruftakt-szene-schmal', mq='(max-width: 1023px)')}</div>
        <div class="hn-still hn-nightimg">{pic('ruftakt-szene-dunkel', STILL_ALT, STILL_SIZES, 'hn-img', mobile='ruftakt-szene-schmal-dunkel', mq='(max-width: 1023px)')}</div>
        <canvas class="hn-gl" aria-hidden="true"></canvas>
      </div>
      <div class="wrap hn-content">
        <h1 id="hero-title" data-enter style="--e:1">KI-Telefonie für <span class="nowrap">Immobilienmakler</span></h1>
        <p class="lead" data-enter style="--e:2">Ruftakt nimmt Ihre Anrufe rund um die Uhr an, trägt Besichtigungen ein und sortiert Ihr Postfach, auch während Sie selbst beim Kunden sind.</p>
        <div class="btn-row" data-enter style="--e:3">
          <a class="btn btn-lg" href="termin/">{CTA} {I['arrow']}</a>
          <a class="text-link" href="sprechtest/"><span>Beispielsätze anhören</span>{I['arrow']}</a>
        </div>
        <ul class="hero-facts" data-enter style="--e:4">
          <li>Meldet sich offen als KI-Assistent</li>
          <li>Aufzeichnung nur mit Einwilligung</li>
          <li>Ihre Rufnummer bleibt</li>
        </ul>
      </div>
      <div class="hn-foot" data-enter style="--e:5">
        <button class="hn-pause" type="button" data-phone3d-pause hidden aria-pressed="false" aria-label="Animation anhalten" title="Animation anhalten"><svg class="i-pause" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6.5" y="5" width="3.6" height="14" rx="1"/><rect x="13.9" y="5" width="3.6" height="14" rx="1"/></svg><svg class="i-play" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.6v12.8a1 1 0 0 0 1.5.86l10.4-6.4a1 1 0 0 0 0-1.72L9.5 4.74A1 1 0 0 0 8 5.6z"/></svg></button>
        <a class="hn-scroll" href="#anruf"><span>Ein Anruf, vom Klingeln bis zur Notiz</span>{I['arrow']}</a>
      </div>
    </section>

    <section class="story" id="anruf" aria-labelledby="story-title" data-story>
      <div class="wrap story-grid">
        <div class="story-text">
          <h2 id="story-title">Ein Anruf, vom Klingeln bis zur Notiz</h2>
          <ol class="story-steps">
            <li data-step="1">
              <span class="story-time">16:42</span>
              <h3>Es klingelt. Sie sind gerade in einer Besichtigung.</h3>
              <p>Ihre Rufnummer bleibt. Über eine Rufumleitung bei Ihrem Telefonanbieter nimmt Ruftakt den Anruf an, rund um die Uhr.</p>
            </li>
            <li data-step="2">
              <span class="story-time">16:42</span>
              <h3>Ruftakt meldet sich mit Ihrem Firmennamen.</h3>
              <p>Es sagt offen, dass ein KI-Assistent spricht, erfasst Name, Objekt und Rückrufnummer und beantwortet Standardfragen aus Ihrer Wissensbasis.</p>
            </li>
            <li data-step="3">
              <span class="story-time">16:44</span>
              <h3>Der Termin steht, die Notiz liegt bereit.</h3>
              <p>Besichtigungen und Rückrufe landen direkt im Kalender, die Gesprächsnotiz kommt per E-Mail zu Ihnen. Dringendes stellt Ruftakt nach Ihren Regeln sofort durch.</p>
            </li>
          </ol>
        </div>
        <div class="story-stage" data-stage="1" role="img" aria-label="Beispiel mit Musterdaten: Ein Anruf von Anna Berger kommt um 16:42 Uhr an, Ruftakt schlägt im Gespräch eine Besichtigung am Donnerstag um 17:30 Uhr vor und legt danach eine Gesprächsnotiz mit dem eingetragenen Termin an.">
          <div class="st-ring" aria-hidden="true">
            <span class="st-pulse"></span>
            <span class="st-label">Eingehender Anruf</span>
            <b>Anna Berger</b>
            <span class="st-sub">Mobil · 16:42</span>
            <span class="st-take">Ruftakt nimmt an</span>
            <span class="st-sample">Beispiel mit Musterdaten</span>
          </div>
          <div class="protocol" data-play aria-hidden="true">
            <div class="pr-head">
              <span class="pr-title">{LOGO_SMALL}Anrufe heute</span>
              <span class="pr-note">Beispiel mit Musterdaten</span>
              <span class="pr-live"><span class="live-dot"></span>Gespräch läuft <span class="timer" data-timer>00:00</span></span>
            </div>
            <div class="pr-body">
              <ol class="pr-calls">
{call_items}
              </ol>
              <div class="pr-convo">
                <div class="pr-caller"><b>Anna Berger</b><span>Mobil · Besichtigung</span></div>
                <div class="pr-line ai step-in" style="--d:.4"><span class="who">Ruftakt</span><p>Guten Tag, hier spricht der KI-Assistent von Muster Immobilien. Wie kann ich Ihnen helfen?</p></div>
                <div class="pr-line step-in" style="--d:1.6"><span class="who">Anruferin</span><p>Ich interessiere mich für die 3-Zimmer-Wohnung in der Gartenstraße. Kann ich sie diese Woche noch ansehen?</p></div>
                <div class="pr-sys step-in" style="--d:2.9">{I['search']}Ruftakt prüft freie Besichtigungstermine</div>
                <div class="pr-line ai step-in" style="--d:4"><span class="who">Ruftakt</span><p>Gern. Am Donnerstag um 17:30 Uhr ist noch ein Termin frei. Passt Ihnen das?</p></div>
                <div class="pr-line step-in" style="--d:5.3"><span class="who">Anruferin</span><p>Ja, Donnerstag um halb sechs passt gut.</p></div>
              </div>
            </div>
          </div>
          <div class="st-note" aria-hidden="true">
            <div class="sn-head"><span>Gesprächsnotiz</span><span class="sn-tag">Beispiel mit Musterdaten</span></div>
            <dl class="sn-data">
              <div><dt>Kontakt</dt><dd>Anna Berger</dd></div>
              <div><dt>Rückruf</dt><dd>Mobilnummer erfasst</dd></div>
              <div><dt>Objekt</dt><dd>3-Zimmer-Wohnung, Gartenstraße</dd></div>
              <div><dt>Anliegen</dt><dd>Besichtigung diese Woche</dd></div>
              <div class="sn-hl"><dt>Termin</dt><dd>Donnerstag, 17:30 Uhr · eingetragen</dd></div>
              <div><dt>Zugestellt</dt><dd>per E-Mail an Sie, 16:44</dd></div>
            </dl>
          </div>
        </div>
      </div>
    </section>

    <section class="expose" aria-labelledby="leistungen-title">
      <div class="wrap xp-grid">
        <figure class="xp-photo">
          {pic('raum-altbau-wohnzimmer', 'Leeres Altbau-Wohnzimmer mit Fischgrätparkett und hohem Fenster im Nachmittagslicht.', '(min-width: 1024px) 55vw, 170vw', 'xp-img')}
          <figcaption>Telefon und Postfach laufen weiter, während Sie im Termin sind.</figcaption>
        </figure>
        <div class="xp-body">
          <h2 id="leistungen-title">Was Ruftakt in Ihrem Büro übernimmt</h2>
          <p class="xp-intro">Sie bekommen fertige Notizen statt verpasster Anrufe.</p>
          <ul class="xp-list">
{service_rows}
          </ul>
          <a class="text-link" href="leistungen/"><span>Alle Leistungen im Detail</span>{I['arrow']}</a>
        </div>
      </div>
    </section>

    <section class="plan-section" aria-labelledby="ablauf-title">
      <div class="wrap">
        <div class="plan-head">
          <h2 id="ablauf-title">Ein Anruf in vier Schritten</h2>
          <p>Der Weg eines Anrufs durch Ihr Büro, Raum für Raum.</p>
          <a class="text-link" href="ablauf/"><span>Ablauf im Detail</span>{I['arrow']}</a>
        </div>
        <div class="plan" data-plan>
          {PLAN}
          <ol class="plan-rooms">
{step_items}
          </ol>
        </div>
      </div>
    </section>

    <section class="law-night" aria-labelledby="recht-title">
      <div class="ln-media">{pic('buero-telefon-nah', '', '(min-width: 1024px) 70vw, 100vw', 'ln-img')}</div>
      <div class="wrap ln-grid">
        <div class="law-head">
          <h2 id="recht-title">So setzt Ruftakt die gesetzlichen Vorgaben um</h2>
          <p>Wer bei Ihnen anruft, weiß, mit wem er spricht. Die Daten Ihrer Anrufer verarbeiten wir nur in Ihrem Auftrag.</p>
        </div>
        <dl class="law-list">
          <div><dt><span class="law-ref">Art. 50 EU-KI-Verordnung</span>KI-Hinweis zu Beginn</dt><dd>Ruftakt sagt zu Beginn jedes Gesprächs, dass ein KI-Assistent spricht. Der Hinweis ist fest eingebaut.</dd></div>
          <div><dt><span class="law-ref">Art. 28 DSGVO</span>Auftragsverarbeitung</dt><dd>Wir verarbeiten die Daten Ihrer Anrufer als Auftragsverarbeiter auf Grundlage eines Vertrags nach Art. 28 DSGVO.</dd></div>
          <div><dt><span class="law-ref">Einwilligung</span>Aufzeichnung nur mit Zustimmung</dt><dd>Gespräche werden nur aufgezeichnet, wenn der Anrufer vorher ausdrücklich eingewilligt hat.</dd></div>
        </dl>
      </div>
    </section>

    <section class="section faq-section" id="fragen" aria-labelledby="fragen-title">
      <div class="wrap faq-grid">
        <div class="faq-head">
          <h2 id="fragen-title">Häufige Fragen</h2>
          <p>Ihre Frage ist nicht dabei? Im Beratungstermin ist Zeit dafür.</p>
          {pic('schluesselbrett', '', '(min-width: 1024px) 40vw, 100vw', 'faq-img')}
        </div>
        <dl class="faq">
          <div><dt>Merken Anrufer, dass sie mit einer KI sprechen?</dt><dd>Ja. Ruftakt sagt zu Beginn jedes Gesprächs, dass ein KI-Assistent spricht. Das schreibt Art. 50 der EU-KI-Verordnung vor, deshalb lässt sich der Hinweis nicht abschalten.</dd></div>
          <div><dt>Was passiert bei dringenden Anliegen?</dt><dd>Ruftakt stellt den Anruf direkt an einen Mitarbeiter durch. Welche Anliegen als dringend gelten und wer sie bekommt, legen wir bei der Einrichtung gemeinsam fest.</dd></div>
          <div><dt>Muss ich meine Telefonnummer ändern?</dt><dd>Nein. Ihre Nummer bleibt. Bei Ihrem Telefonanbieter wird eine Rufumleitung eingerichtet, damit Ruftakt die Anrufe annehmen kann.</dd></div>
          <div><dt>Werden die Gespräche aufgezeichnet?</dt><dd>Nur wenn Sie das beauftragen und der Anrufer vorher ausdrücklich einwilligt. Ohne Aufzeichnung hält Ruftakt das Anliegen als strukturierte Notiz fest.</dd></div>
          <div><dt>Mit welchem CRM arbeitet Ruftakt zusammen?</dt><dd>Der erste Anschluss ist für onOffice enterprise geplant. Unabhängig davon bekommen Sie jede Gesprächsnotiz und jeden Termin per E-Mail.</dd></div>
          <div><dt>Was kostet Ruftakt?</dt><dd>Das hängt davon ab, welche Anrufe und E-Mails Ruftakt übernehmen soll. In der Regel gibt es eine einmalige Einrichtung und eine monatliche Grundgebühr, gegebenenfalls dazu nutzungsabhängige Entgelte wie Gesprächsminuten. Nach dem kostenlosen Beratungstermin erhalten Sie ein festes Angebot.</dd></div>
        </dl>
      </div>
    </section>

{closing('Sprechen wir über Ihre Anrufe.', 'abend-strasse', mobile='hero-abend-hoch')}'''

from nalvo_mail import section as mail_section
MAIN = MAIN.replace('    <section class="plan-section"', mail_section(LOGO_SMALL) + '\n\n    <section class="plan-section"', 1)
assert 'id="postfach"' in MAIN

page('', 'KI-Telefonie für Immobilienmakler',
     'Ruftakt nimmt Anrufe an, erfasst Name, Objekt und Rückrufnummer, trägt Besichtigungen ein und sortiert E-Mails – für Immobilienmakler und Dienstleister.',
     MAIN, body_class='home',
     extra_head='\n  <link rel="stylesheet" href="assets/home.min.css">',
     # 3D-Szene nur mit echter WebGL-Grafik (keine Software-Grafik außer ?gl=1), ohne reduzierte Bewegung, ohne Datensparmodus, nicht in der App;
     # geladen im Leerlauf, damit sie das Standbild (LCP) nicht verzögert
     extra_scripts="""
  <script>(function(){try{if(matchMedia('(prefers-reduced-motion: reduce)').matches||window.Capacitor)return;var c=document.createElement('canvas'),g=c.getContext('webgl2')||c.getContext('webgl');if(!g)return;var d=g.getExtension('WEBGL_debug_renderer_info');if(!/[?&]gl=1/.test(location.search)&&d&&/swiftshader|llvmpipe|software|basic render/i.test(g.getParameter(d.UNMASKED_RENDERER_WEBGL)))return;if(navigator.connection&&navigator.connection.saveData)return;var go=function(){import('./assets/stage.js');};if('requestIdleCallback' in window)requestIdleCallback(go,{timeout:1500});else setTimeout(go,600);}catch(e){}})();</script>""")
