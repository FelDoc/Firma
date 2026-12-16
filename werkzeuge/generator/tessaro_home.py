from tessaro_shell import I, page, CTA, closing, stones, pic

STYLES = [
    ('minimal', 'Minimal & Clean', 'Beratung, Kanzleien, Praxen', '#FFFFFF', 'Weniger ist mehr.', 'Viel Weißraum und klare Typografie, dazu ein einziger ruhiger Akzent.', 'Ruhig aufgebaut, damit Ihre Inhalte und Leistungen im Vordergrund stehen.'),
    ('bold', 'Bold & Laut', 'Events, Fitness, Gastro', '#FF8A3D', 'Laut. Klar. Mutig.', 'Kräftige Farben, große Schrift und harte Kanten für Angebote, die auffallen sollen.', 'Starke Kontraste und plakative Typografie, gut für Events und Aktionen.'),
    ('dark', 'Dark Tech', 'Software, KI, IT', '#0B1020', 'Die Zukunft ist dunkel.', 'Dunkler Hintergrund mit leuchtenden Akzenten, wie man es von Software kennt.', 'Passt zu Software, KI und IT, wo Besucher dunkle Oberflächen gewohnt sind.'),
    ('editorial', 'Editorial', 'Handwerk, Manufakturen', '#F6F1E9', 'Geschichten, schön erzählt.', 'Serifenschrift und warme Papiertöne, gesetzt wie ein Magazin.', 'Für Betriebe, die ihre Arbeit in Ruhe und mit Bildern zeigen wollen.'),
    ('playful', 'Verspielt', 'Coaches, Apps, Kitas', '#C7D2FE', 'Schön, dass Sie da sind.', 'Weiche Formen, runde Ecken und helle Farben in freundlichem Ton.', 'Für Angebote, bei denen der persönliche Kontakt zählt.'),
    ('luxury', 'Luxus', 'Immobilien, Hotels, Schmuck', '#111111', 'Exklusivität beginnt hier.', 'Schwarz, Gold und elegante Kursivschrift, ruhig gesetzt.', 'Zurückhaltend gesetzt, mit Gold als einzigem Akzent.'),
]


def browser(inner, url='ihre-marke.de'):
    return f'''<div class="browser">
            <div class="browser-bar" aria-hidden="true"><div class="dots"><i></i><i></i><i></i></div><div class="url">{I['lock']}{url}</div><span class="browser-note">Beispiel mit Musterdaten</span></div>
            {inner}
          </div>'''


# Inhalt der Beispiel-Website: in allen sechs Stilen derselbe, nur das Aussehen wechselt
SAMPLE_ITEMS = [('Beratung', 'Persönlich vor Ort oder per Video.'), ('Planung', 'Klare Schritte und feste Termine.'), ('Umsetzung', 'Alles aus einer Hand.')]
SAMPLE_FOOT = '\n                <div class="sv-foot"><span>Mo–Fr 9–18 Uhr</span><span>Musterstraße 1 · 12345 Musterstadt</span></div>'


def sample(style, headline, sub, ids=False, full=False):
    """full=True (Portfolio): zusätzlich eine Fußzeile, damit die Vorschau wie eine ganze Seite wirkt."""
    hid = ' id="sv-h"' if ids else ''
    pid = ' id="sv-p"' if ids else ''
    svid = ' id="sv-preview"' if ids else ''
    items = ''.join(f'<div><b>{t}</b><span>{d}</span></div>' for t, d in SAMPLE_ITEMS)
    foot = SAMPLE_FOOT if full else ''
    return f'''<div class="sv"{svid} data-style="{style}">
              <div class="sv-inner">
                <div class="sv-nav"><span class="sv-logo">ihre marke</span><span class="sv-links"><span>Start</span><span>Leistungen</span><span>Kontakt</span></span></div>
                <div class="sv-top">
                  <div class="sv-hero"><p class="sv-h"{hid}>{headline}</p><p{pid}>{sub}</p><span class="sv-btn">Termin anfragen</span></div>
                  <div class="sv-art" aria-hidden="true"><i></i><i></i><i></i></div>
                </div>
                <div class="sv-sec"><p class="sv-label">Leistungen</p><div class="sv-items">{items}</div></div>{foot}
              </div>
            </div>'''


PLANS_DATA = [
    ('start', 'Start', 'Der professionelle Einstieg.', '890 €', ['One-Pager, gestaltet im Wunsch-Stil', 'Mobil optimiert', 'Kontaktformular', 'Impressum & Datenschutzseite'], 'Fertig in ca. 2 Wochen', False),
    ('business', 'Business', 'Für Unternehmen, die wachsen wollen.', '1.990 €', ['Bis zu 6 Unterseiten', 'Eigenes Design für jede Unterseite', 'SEO-Grundoptimierung', 'Google Maps & Bewertungen', 'Terminbuchung oder Anfrageformular'], 'Fertig in ca. 3–4&nbsp;Wochen', True),
    ('premium', 'Premium', 'Der große Auftritt, rundum betreut.', 'ab 3.490 €', ['Umfangreiche Website', 'Animationen & Extras', 'Erweitertes SEO', 'Texterstellung', 'Hosting & Pflege für 12 Monate'], 'Zeitplan nach Umfang', False),
]


SERVICE_STONES = {'webdesign': ((0, 1, 2), ()), 'entwicklung': ((0, 1, 2, 4), ()), 'seo': ((0, 1, 2, 4, 7), ()), 'hosting': ((0, 1, 4, 7), (2,))}


def plans(h='h3'):
    out = []
    for pid, name, tag, price, items, dur, feat in PLANS_DATA:
        lis = ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items)
        badge = '<span class="badge">Meine Empfehlung</span>' if feat else ''
        out.append(f'''          <article class="plan{' featured' if feat else ''}" aria-labelledby="plan-{pid}">
            {badge}
            <{h} id="plan-{pid}">{name}</{h}>
            <p class="tagline">{tag}</p>
            <p class="price"><b>{price}</b><small>einmalig, netto</small></p>
            <ul>{lis}</ul>
            <div class="spacer"></div>
            <p class="duration">{dur}</p>
            <a class="btn" href="{{P}}kontakt/?paket={pid}" aria-label="{name} anfragen">{name} anfragen</a>
          </article>''')
    return '\n'.join(out)


CARE = '''        <div class="care" id="pflege">
          <div><h3>Hosting & Pflege</h3><p>Für jede Website, auch nachträglich. Kündbar mit einem Monat Frist zum Monatsende.</p></div>
          <ul><li>Hosting in Deutschland</li><li>Updates</li><li>Backups</li><li>SSL-Zertifikat</li><li>Kleine Änderungen</li></ul>
          <p class="price"><b>49 €</b><small>pro Monat, netto</small></p>
        </div>
        <p class="fine">Alle Preise netto zzgl. gesetzlicher Umsatzsteuer. Das Angebot richtet sich ausschließlich an Unternehmer. Es gelten die <a href="{P}agb/">AGB</a>.</p>'''

if __name__ == '__main__':
    tiles = [('nav-t', '<b></b><span></span><span></span><span></span><em></em>'), ('head-t', '<span></span><span></span><span></span><em></em>'), ('img-t', ''),
             ('card-t', '<b></b><span></span><span></span>'), ('card-t', '<b></b><span></span><span></span>'), ('card-t', '<b></b><span></span><span></span>'), ('strip-t', '<span></span><em></em>')]
    mosaic = ''.join(f'<div class="tile {c}" style="--i:{i}">{h}</div>' for i, (c, h) in enumerate(tiles))

    chips = '\n'.join(f"""            <button class="style-chip" type="button" aria-pressed="{'true' if i == 0 else 'false'}" aria-controls="sv-preview"><span class="dot" style="background:{dot}" aria-hidden="true"></span><span class="sc-name">{name}</span><span class="sc-fit">{fit}</span></button>""" for i, (sid, name, fit, dot, h, s, d) in enumerate(STYLES))

    services = [
        # Steine wie auf /leistungen/: Das T entsteht Stein für Stein, bei Hosting & Pflege ist es das Logo
        ('Webdesign', 'Individuelle Gestaltung, abgestimmt auf Ihre Marke und Zielgruppe.', SERVICE_STONES['webdesign'], 'webdesign'),
        ('Entwicklung', 'Schnelle, responsive Websites für Smartphone, Tablet und Desktop.', SERVICE_STONES['entwicklung'], 'entwicklung'),
        ('SEO & Sichtbarkeit', 'Seitentitel, Beschreibungen und Struktur, die Google auslesen kann.', SERVICE_STONES['seo'], 'seo'),
        ('Hosting & Pflege', 'Updates, Sicherheit, Backups und kleine Änderungen.', SERVICE_STONES['hosting'], 'hosting'),
    ]
    svc = '\n'.join(f"""          <li>
            <a class="svc" href="leistungen/#{a}">
              {stones(on[0], (), cls='glyph')}
              <h3>{t}</h3>
              <p>{d}</p>
              <span class="svc-more" aria-hidden="true">{I['arrow']}</span>
            </a>
          </li>""" for t, d, on, a in services)

    s0 = STYLES[0]
    strip = '\n'.join(f"""          <li{' class="featured"' if feat else ''}><a href="pakete/#{anchor}"><span class="ps-name">{name}</span><span class="ps-note">{note}{'<span class="badge">Meine Empfehlung</span>' if feat else ''}</span><b class="ps-price">{price}</b><span class="ps-unit">{unit}</span></a></li>"""
                      for name, price, unit, note, anchor, feat in [
                          ('Start', '890 €', 'einmalig', 'One-Pager, fertig in ca. 2 Wochen', 'plan-start', False),
                          ('Business', '1.990 €', 'einmalig', 'Bis zu 6 Unterseiten, ca. 3–4&nbsp;Wochen', 'plan-business', True),
                          ('Premium', 'ab 3.490 €', 'einmalig', 'Umfangreiche Website, 12 Monate Pflege inklusive', 'plan-premium', False),
                          ('Hosting & Pflege', '49 €', 'pro Monat', 'Kündbar mit einem Monat Frist zum Monatsende', 'pflege', False)])
    svc_cards = '\n'.join(f'''          <li>
            <a class="svc-card" href="leistungen/#{a}">
              {pic(img, '', '(min-width: 1024px) 25vw, (min-width: 640px) 50vw, 100vw', 'svc-img')}
              <span class="svc-plinth">
                {stones(on[0], (), cls='glyph')}
                <h3>{t}</h3>
                <p>{d}</p>
              </span>
            </a>
          </li>''' for (t, d, on, a), img in zip(services, ['detail-werkzeug', 'detail-geraete', 'detail-klotzstapel', 'detail-server']))

    pk = []
    for (pid, name, tag, price, items, dur, feat), img in zip(PLANS_DATA, ['paket-start', 'paket-business', 'paket-premium']):
        badge = '<span class="badge">Meine Empfehlung</span>' if feat else ''
        # wie auf /pakete/: „ab“ klein, der Betrag bleibt groß
        price = f'<span class="from">ab</span> {price[3:]}' if price.startswith('ab ') else price
        pk.append(f'''          <li class="pk{' featured' if feat else ''}">
            <a href="pakete/#plan-{pid}">
              {pic(img, '', '(min-width: 1024px) 30vw, 100vw', 'pk-img')}
              <span class="pk-body"><span class="pk-name">{name}{badge}</span><b class="pk-price">{price}</b><span class="pk-note">{tag} {dur}.</span></span>
            </a>
          </li>''')
    pk_items = '\n'.join(pk)

    # Standbild der 3D-Szene (Logo-Zustand), hell und dunkel; steht, bis die Szene läuft, und bei reduzierter Bewegung
    STAGE_ALT = 'Neun Modellbau-Steine auf einer Kartonplatte bilden das Tessaro-Logo: ein blaues T mit einem orangen Stein oben rechts, daneben graue Steine.'
    MAIN = f'''    <section class="hero-stage" aria-labelledby="hero-title">
      <div class="hs-scene" data-stage3d>
        <div class="stage-fallback">{pic('szene-logo', STAGE_ALT, '(min-width: 1024px) 40vw, 100vw', 'sf-hell', eager=True)}{pic('szene-logo-dunkel', STAGE_ALT, '(min-width: 1024px) 40vw, 100vw', 'sf-dunkel')}</div>
        <canvas aria-hidden="true"></canvas>
        <button class="hs-toggle" type="button" hidden>Steine zu einer Website bauen</button>
      </div>
      <p class="sr-only" aria-live="polite" data-live></p>
      <div class="wrap hs-copy">
        <h1 id="hero-title" class="mega" data-enter style="--e:1">Websites, <span class="nowrap">Stein für Stein</span> gebaut</h1>
        <p class="lead" data-enter style="--e:2">Tessaro ist die Webdesign-Agentur von Felix Docter in Bessenbach. Ich gestalte und entwickle individuelle Websites für Unternehmen und kümmere mich aus einer Hand auch um SEO-Grundlagen, Hosting und Pflege.</p>
        <div class="btn-row" data-enter style="--e:3">
          <a class="btn btn-lg" href="kontakt/">{CTA} {I['arrow']}</a>
          <a class="text-link" href="#stile"><span>Design-Stile ansehen</span>{I['arrow']}</a>
        </div>
        <dl class="hero-facts" data-enter style="--e:4">
          <div><dt>Websites</dt><dd>ab 890 € netto</dd></div>
          <div><dt>Erstgespräch</dt><dd>kostenlos</dd></div>
          <div><dt>Antwort</dt><dd>werktags in 24 Stunden</dd></div>
        </dl>
      </div>
    </section>

    <section class="section svc-section" aria-labelledby="leistungen-title">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="leistungen-title">Was ich für Ihre Website übernehme</h2>
          <p>Ein fester Ansprechpartner für Gestaltung, Technik und Betrieb, vom ersten Entwurf bis zur Pflege.</p>
          <a class="text-link" href="leistungen/"><span>Alle Leistungen im Detail</span>{I['arrow']}</a>
        </div>
        <ul class="svc-cards">
{svc_cards}
        </ul>
        <div class="svc-dots" aria-hidden="true"><i class="is-on"></i><i></i><i></i><i></i></div>
      </div>
    </section>

    <section class="section stage-dark" id="stile" aria-labelledby="stile-title">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="stile-title" class="mega-2">Welcher Stil passt zu Ihnen?</h2>
          <p>Dieselbe Beispiel-Website in sechs Stilen. Klicken Sie sich durch und sehen Sie, wie unterschiedlich eine Seite wirken kann.</p>
        </div>
        <div class="picker" id="style-picker">
          <div class="style-chips" role="group" aria-label="Design-Stil wählen">
{chips}
          </div>
          <div class="picker-stage">
            {browser(sample(s0[0], s0[4], s0[5], ids=True))}
            <div class="style-info" aria-live="polite">
              <p class="count" id="si-count">Stil 1 von 6</p>
              <h3 id="si-name">{s0[1]}</h3>
              <p class="si-desc" id="si-desc">{s0[6]}</p>
              <dl><dt>Ideal für</dt><dd id="si-fit">{s0[2]}</dd></dl>
              <div class="swatches" id="si-swatches" aria-hidden="true"><i style="background:#FFFFFF"></i><i style="background:#3355FF"></i><i style="background:#F1F5F9"></i><i style="background:#0F172A"></i></div>
              <a class="text-link" href="portfolio/"><span>Alle Stile im Überblick</span>{I['arrow']}</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section process-section" aria-labelledby="ablauf-title">
      <div class="wrap process-grid">
        <div class="process-head">
          <h2 id="ablauf-title">In vier Schritten online</h2>
          <p>Sie wissen bei jedem Schritt, was als Nächstes passiert und was es kostet.</p>
        </div>
        <ol class="process" data-process>
          <li style="--n:1"><span class="num">01</span><div class="step-body"><span class="steps" aria-hidden="true"><i></i><i></i><i></i><i></i></span><h3>Erstgespräch</h3><p>Ich lerne Ihr Unternehmen, Ihre Ziele und Ihre Kunden kennen. Kostenlos und unverbindlich.</p></div></li>
          <li style="--n:2"><span class="num">02</span><div class="step-body"><span class="steps" aria-hidden="true"><i></i><i></i><i></i><i></i></span><h3>Design-Entwurf</h3><p>Sie wählen den Stil, ich gestalte den ersten Entwurf und stimme ihn mit Ihnen ab.</p></div></li>
          <li style="--n:3"><span class="num">03</span><div class="step-body"><span class="steps" aria-hidden="true"><i></i><i></i><i></i><i></i></span><h3>Umsetzung</h3><p>Entwicklung, Einbau Ihrer Texte und Bilder, Feinschliff, jeweils mit Ihrem Feedback.</p></div></li>
          <li style="--n:4"><span class="num">04</span><div class="step-body"><span class="steps" aria-hidden="true"><i></i><i></i><i></i><i></i></span><h3>Livegang</h3><p>Ihre Website geht online. Auf Wunsch übernehme ich danach Hosting und Pflege.</p></div></li>
        </ol>
      </div>
    </section>

    <section class="section pk-section" aria-labelledby="pakete-title">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="pakete-title">Klare Pakete, feste Preise</h2>
          <p>Jedes Projekt startet mit einem kostenlosen Erstgespräch und einem festen Angebot.</p>
          <a class="text-link" href="pakete/"><span>Alle Pakete im Vergleich</span>{I['arrow']}</a>
        </div>
        <ul class="pk-list">
{pk_items}
        </ul>
        <a class="pk-care" href="pakete/#pflege"><span>Hosting &amp; Pflege</span><span>Für jede Website, auch nachträglich. Kündbar mit einem Monat Frist zum Monatsende.</span><b>49 € <small>pro Monat</small></b></a>
        <p class="fine">Alle Preise netto zzgl. gesetzlicher Umsatzsteuer. Das Angebot richtet sich ausschließlich an Unternehmer.</p>
      </div>
    </section>

{closing('Erzählen Sie mir von Ihrem Projekt.', img='buehne-hero', pos='80% 55%')}'''

    page('', 'Webdesign-Agentur: Websites, die wirken · Tessaro',
         'Webdesign von Felix Docter aus Bessenbach: individuelle Websites für Unternehmen, SEO, Hosting und Pflege aus einer Hand. Ab 890 € netto, Erstgespräch kostenlos.',
         MAIN, body_class='home', extra_head='\n  <link rel="stylesheet" href="assets/home.min.css">',
         extra_scripts="""
  <script>(function(){try{if(matchMedia('(prefers-reduced-motion: reduce)').matches||window.Capacitor)return;var c=document.createElement('canvas'),g=c.getContext('webgl');if(!g)return;var d=g.getExtension('WEBGL_debug_renderer_info');if(!/[?&]gl=1/.test(location.search)&&d&&/swiftshader|llvmpipe|software|basic render/i.test(g.getParameter(d.UNMASKED_RENDERER_WEBGL)))return;if(navigator.connection&&navigator.connection.saveData)return;var go=function(){import('./assets/stage.js');};if('requestIdleCallback' in window)requestIdleCallback(go,{timeout:1500});else setTimeout(go,600);}catch(e){}})();</script>""")
