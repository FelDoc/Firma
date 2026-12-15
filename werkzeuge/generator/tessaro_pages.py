"""Tessaro-Unterseiten (Leistungen, Pakete, Portfolio, Über mich, Kontakt) in der Welt „Modellbau auf der Studio-Bühne“.
Jede Seite beginnt mit einem Seitenkopf aus Riesenwort und eigenem Modellfoto, abwechselnd auf dem hellen Tisch
(phead--table) und auf der dunklen Bühne (phead--stage). Aussehen: assets/pages.css. Texte in Ich-Form."""
import json, os
from tessaro_shell import I, page, CTA, closing, stones, pic, ROOT
from tessaro_home import STYLES, PLANS_DATA, browser, sample, SERVICE_STONES

PAGES_CSS = '\n  <link rel="stylesheet" href="../assets/pages.css">'

# Alt-Texte der Fotos (eine Quelle für alle Seiten)
with open(os.path.join(ROOT, 'werkzeuge', 'bilder-quelle', 'tessaro', 'BILDER.json')) as _f:
    ALT = {b['name']: b.get('alt', '') for b in json.load(_f)['bilder']}


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items) + '</ul>'


def phead(word, claim, lead, img, variant='table', extra='', mobile=None):
    """Seitenkopf: Riesenwort (h1) mit Satz, eigenes Modellfoto.
    variant 'table' = heller Modellbautisch, Foto rechts; 'stage' = dunkle Bühne, Foto als Bühnenbild."""
    sizes = '100vw' if variant == 'stage' else '(min-width: 1024px) 52vw, 100vw'
    media = pic(img, ALT.get(img, ''), sizes, 'phead-img', eager=True, mobile=mobile)
    return f'''    <section class="phead phead--{variant}" aria-labelledby="t">
      <div class="phead-media">{media}</div>
      <div class="wrap phead-grid">
        <h1 id="t"><span class="phead-word" data-enter style="--e:1">{word}</span><span class="sr-only">: </span><span class="phead-claim" data-enter style="--e:2">{claim}</span></h1>
        <p class="lead" data-enter style="--e:3">{lead}</p>{extra}
      </div>
    </section>'''


def page_index(items, label='Auf dieser Seite'):
    """Sprungmarken im Seitenkopf (Stein-Zeichen statt Nummern)."""
    links = ''.join(f'<li><a href="#{a}">{stones(on, (), cls="pi-glyph")}<span>{t}</span>{I["arrow"]}</a></li>' for a, t, on in items)
    return f'''
        <nav class="ph-index" aria-label="{label}" data-enter style="--e:4"><ul>{links}</ul></nav>'''


# ---------------- Leistungen ----------------
details = [
    ('webdesign', 'Webdesign', 'Ein Design, das zu Ihrer Marke passt.', 'Ich gestalte keine Vorlage, sondern Ihre Website. Farben, Schriften und Bildsprache stimme ich auf Ihr Unternehmen und Ihre Zielgruppe ab, im Entwurf zur Abstimmung vor der Umsetzung.',
     ['Individuelles Layout statt Baukasten', 'Auswahl aus sechs Design-Stilen als Ausgangspunkt', 'Entwurf zur Abstimmung vor der Umsetzung', 'Optimiert für Smartphone, Tablet und Desktop'], *SERVICE_STONES['webdesign'], 'detail-werkzeug'),
    ('entwicklung', 'Entwicklung', 'Technisch sauber umgesetzt.', 'Ich setze Ihr Design für Smartphone, Tablet und Desktop um, mit kurzen Ladezeiten und Inhalten, die sich einfach pflegen lassen.',
     ['Responsive Umsetzung für alle Geräte', 'Kurze Ladezeiten und saubere Struktur', 'Kontaktformulare und Terminbuchung', 'Einfache Pflege von Inhalten'], *SERVICE_STONES['entwicklung'], 'detail-geraete'),
    ('seo', 'SEO & Sichtbarkeit', 'Gefunden werden, wo Kunden suchen.', 'Ich richte Seitentitel, Beschreibungen und Struktur so ein, dass Google Ihre Seite auslesen kann, und lege Ihr Google-Unternehmensprofil an.',
     ['Technische SEO-Grundoptimierung', 'Seitentitel, Beschreibungen und Struktur', 'Google-Unternehmensprofil einrichten', 'Einbindung von Google Maps und Bewertungen'], *SERVICE_STONES['seo'], 'detail-klotzstapel'),
    ('hosting', 'Hosting & Pflege', 'Updates, Backups und Änderungen in einer Hand.', 'Auch nach dem Livegang bleibe ich Ihr Ansprechpartner. Updates, Sicherheit, Backups und kleine Änderungen übernehme ich für Sie, für 49 € im Monat, monatlich kündbar.',
     ['Hosting auf Servern in Deutschland', 'Regelmäßige Updates und Backups', 'SSL-Zertifikat inklusive', 'Kleine Textänderungen auf Zuruf'], *SERVICE_STONES['hosting'], 'detail-server'),
]
# Jede Leistung als Exponat: Modellfoto, Riesenziffer, das T entsteht Stein für Stein.
# Bei Hosting & Pflege ist es vollständig, mit dem einzigen orangenen Stein der Seite.
det = '\n'.join(f'''        <article class="exhibit" id="{a}" aria-labelledby="{a}-t">
          <div class="ex-media">{pic(img, '', '(min-width: 1024px) 46vw, 100vw', 'ex-img')}</div>
          <div class="ex-body">
            <div class="ex-mark"><span class="ex-num" aria-hidden="true">0{n}</span>{stones(on, orr, cls='d-glyph')}</div>
            <h2 id="{a}-t">{t}</h2>
            <p class="sub">{sub}</p>
            <p class="body">{body}</p>
            <h3 class="sr-only">Das ist enthalten</h3>
            {checks(items)}
          </div>
        </article>''' for n, (a, t, sub, body, items, on, orr, img) in enumerate(details, 1))

idx = page_index([(a, t, tuple(on) + tuple(orr)) for a, t, sub, body, items, on, orr, img in details])

extras = [
    ((0, 1, 3, 4, 8), 'Logo & Branding', 'Logo, Farben und Schriften als einheitliches Erscheinungsbild für Ihren Auftritt.'),
    ((0, 1, 2, 3, 6), 'Texte für Ihre Website', 'Verständliche Texte, die Ihre Leistungen klar erklären und auch für Google funktionieren.'),
    ((2, 3, 4, 5), 'Relaunch', 'Ihre bestehende Website modernisieren: Die Inhalte bleiben, der Auftritt wird neu.'),
]
ext = '\n'.join(f'''          <li class="block">{stones(on, (), cls='block-glyph')}<h3>{t}</h3><p>{d}</p></li>''' for on, t, d in extras)

LEISTUNGEN = phead('Leistungen', 'Was zu einer guten Website gehört', 'Design, Technik, Sichtbarkeit und Pflege übernehme ich selbst, von der ersten Skizze bis zur laufenden Betreuung.',
                   'buehne-kante', 'stage', idx) + f'''

    <section class="section exhibits-section" aria-label="Die vier Leistungen">
      <div class="wrap exhibits">
{det}
      </div>
    </section>

    <section class="section blocks-section" aria-labelledby="extra-title">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="extra-title">Auf Wunsch noch mehr</h2>
          <p>Einzeln buchbar oder als Teil Ihres Pakets. Der Preis steht im Angebot, bevor ich anfange.</p>
        </div>
        <ul class="blocks">
{ext}
        </ul>
      </div>
    </section>

{closing('Was soll Ihre Website können?', img='buehne-stein')}'''

page('leistungen', 'Leistungen: Webdesign, Entwicklung, SEO, Hosting',
     'Webdesign, Entwicklung, SEO und Hosting & Pflege im Detail, mit allem, was enthalten ist. Dazu Logo & Branding, Texte und Relaunch als Zusatzleistungen.',
     LEISTUNGEN, active='leistungen', extra_head=PAGES_CSS)


# ---------------- Pakete ----------------
def plan_cards():
    out = []
    for (pid, name, tag, price, items, dur, feat), img in zip(PLANS_DATA, ['paket-start', 'paket-business', 'paket-premium']):
        lis = ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items)
        # „ab“ kleiner setzen, der Betrag bleibt die Riesenziffer
        amount = f'<span class="from">ab</span> {price[3:]}' if price.startswith('ab ') else price
        badge = '<p class="badge"><span class="stone" aria-hidden="true"></span>Meine Empfehlung</p>' if feat else ''
        btn = 'btn" data-primary="' if feat else 'btn btn-quiet'
        out.append(f'''          <article class="pcard{' featured' if feat else ''}" aria-labelledby="plan-{pid}">
            <div class="pcard-media">{pic(img, ALT.get(img, ''), '(min-width: 1024px) 30vw, 100vw', 'pcard-img')}</div>
            <div class="pcard-body">
              <div class="plan-top"><h2 id="plan-{pid}">{name}</h2>{badge}</div>
              <p class="tagline">{tag}</p>
              <p class="pcard-price"><b>{amount}</b><small>einmalig, netto</small></p>
              <ul class="plan-list">{lis}</ul>
              <p class="duration">{I['clock']}<span>{dur}</span></p>
              <a class="{btn}" href="{{P}}kontakt/?paket={pid}">{name} anfragen {I['arrow']}</a>
            </div>
          </article>''')
    return '\n'.join(out)


faq = [
    ('Wie lange dauert es, bis meine Website online ist?', 'Beim Start-Paket rund 2 Wochen, bei Business etwa 3 bis 4 Wochen. Premium hängt vom Umfang ab. Einen verbindlichen Zeitplan erhalten Sie nach dem Erstgespräch.'),
    ('Was muss ich selbst liefern?', 'Idealerweise Ihr Logo, Bilder und Informationen zu Ihrem Angebot. Fehlt etwas, helfe ich mit Texten oder Branding.'),
    ('Kann ich die Website später selbst bearbeiten?', 'Ja. Auf Wunsch zeige ich Ihnen, wie Sie Texte und Bilder selbst ändern. Oder ich übernehme das im Paket Hosting & Pflege.'),
    ('Gibt es versteckte Kosten?', 'Nein. Sie erhalten vorab ein festes Angebot. Laufende Kosten entstehen nur für Hosting und Pflege, wenn Sie das möchten. Wünsche außerhalb des Angebots rechne ich nur nach Absprache ab.'),
    ('Wem gehört die fertige Website?', 'Mit der vollständigen Zahlung erhalten Sie das zeitlich und räumlich unbeschränkte Recht, Ihre Website für eigene Zwecke zu nutzen und zu ändern (<a href="../agb/">AGB</a> § 7).'),
    ('Was passiert, wenn ich ein Projekt abbreche?', 'Sie können bis zur Abnahme jederzeit kündigen. Berechnet werden nur die bis dahin erbrachten Leistungen; ist die Anzahlung höher, erhalten Sie den Rest zurück (<a href="../agb/">AGB</a> § 6).'),
    ('Kann ich Hosting & Pflege kündigen und die Website behalten?', 'Ja. Hosting & Pflege ist mit einer Frist von einem Monat zum Monatsende kündbar. Auf Wunsch erhalten Sie danach die Website-Dateien, zum Beispiel für einen anderen Hoster (<a href="../agb/">AGB</a> § 8).'),
]
faq_html = '\n'.join(f'          <div><dt>{q}</dt><dd>{a}</dd></div>' for q, a in faq)
care_items = ['Hosting in Deutschland', 'Updates', 'Backups', 'SSL-Zertifikat', 'Kleine Änderungen']
care_list = ''.join(f'<li>{stones((0, 1, 2, 4, 7)[:k + 1], (), cls="care-glyph")}<span>{t}</span></li>' for k, t in enumerate(care_items))

PAKETE = phead('Pakete', 'Pakete mit festen Preisen', 'Wählen Sie das Paket, das zu Ihrem Vorhaben passt. Jedes Projekt startet mit einem kostenlosen Erstgespräch und einem festen Angebot.',
               'detail-klotzstapel', 'table') + f'''

    <section class="section plans-section" aria-label="Pakete">
      <div class="wrap">
        <div class="pcards">
{plan_cards()}
        </div>
        <p class="fine">Alle Preise netto zzgl. gesetzlicher Umsatzsteuer. Das Angebot richtet sich ausschließlich an Unternehmer. Es gelten die <a href="{{P}}agb/">AGB</a>.</p>
      </div>
    </section>

    <section class="care-bar" id="pflege" aria-labelledby="pflege-title">
      <div class="wrap care-grid">
        <div class="care-head"><h2 id="pflege-title">Hosting & Pflege</h2><p>Für jede Website, auch nachträglich. Monatlich kündbar.</p></div>
        <ul class="care-list">{care_list}</ul>
        <p class="care-price"><b>49 €</b><small>pro Monat, netto</small></p>
      </div>
    </section>

    <section class="section faq-section" aria-labelledby="faq-title">
      <div class="wrap faq-grid">
        <h2 id="faq-title">Gut zu wissen</h2>
        <dl class="faq">
{faq_html}
        </dl>
      </div>
    </section>

{closing('Unsicher, welches Paket passt?', img='buehne-hero')}'''

page('pakete', 'Pakete & Preise',
     'Website-Pakete mit festen Preisen: Start 890 €, Business 1.990 €, Premium ab 3.490 €, Hosting & Pflege 49 € im Monat. Alle Preise netto, nur für Unternehmer.',
     PAKETE, active='pakete', extra_head=PAGES_CSS)


# ---------------- Portfolio ----------------
# Die sechs Stile als Exponate: Karton-Modell als Foto, daneben die Browser-Vorschau mit Musterdaten und ein Musterblatt.
# Schrift, Ecken und Farben entsprechen den Stil-Definitionen in style.css (.sv[data-style]) und den Farbfeldern des
# Stil-Wählers in main.js.
SPEC = {
    'minimal': ('instrument', 'Instrument Sans', 'leicht gerundet', ['#FFFFFF', '#3355FF', '#F1F5F9', '#0F172A'], 'stil-minimal'),
    'bold': ('bricolage-caps', 'Bricolage Grotesque, Versalien', 'eckig', ['#FF8A3D', '#0F172A', '#0F172A', '#0F172A'], 'stil-bold'),
    'dark': ('bricolage', 'Bricolage Grotesque', 'gerundet', ['#0B1020', '#22D3EE', '#1E293B', '#E2E8F0'], 'stil-darktech'),
    'editorial': ('fraunces', 'Fraunces', 'eckig', ['#F6F1E9', '#9A3412', '#E7DFD3', '#1C1917'], 'stil-editorial'),
    'playful': ('bricolage', 'Bricolage Grotesque', 'stark gerundet', ['#EEF2FF', '#7C3AED', '#C7D2FE', '#1E1B4B'], 'stil-verspielt'),
    'luxury': ('fraunces-i', 'Fraunces kursiv', 'fast eckig', ['#111111', '#C8A96A', '#262320', '#F5F0E6'], 'stil-luxus'),
}


def spec(sid, fit):
    fk, font, corners, colors, _ = SPEC[sid]
    # Farben ohne Wiederholung (Bold & Laut nutzt Ink dreimal)
    uniq = list(dict.fromkeys(colors))
    sw = ''.join(f'<span><i style="background:{c}"></i><small>{c}</small></span>' for c in uniq)
    return f'''<dl class="sr-spec">
                <div><dt>Ideal für</dt><dd>{fit}</dd></div>
                <div><dt>Schrift</dt><dd class="sr-font f-{fk}">{font}</dd></div>
                <div><dt>Ecken</dt><dd>{corners}</dd></div>
                <div><dt>Beispielpalette</dt><dd><span class="palette">{sw}</span></dd></div>
              </dl>'''


rows = '\n'.join(f'''          <li class="style-ex" id="stil-{sid}">
            <div class="se-head">
              <span class="se-num" aria-hidden="true">0{n}</span>
              <h3>{name}</h3>
              <p class="sr-desc">{d}</p>
            </div>
            <div class="se-model">{pic(SPEC[sid][4], ALT.get(SPEC[sid][4], ''), '(min-width: 1024px) 30vw, (min-width: 640px) 40vw, 80vw', 'se-img')}</div>
            <div class="se-preview">
              {browser(sample(sid, h, s, full=True))}
              {spec(sid, fit)}
            </div>
          </li>''' for n, (sid, name, fit, dot, h, s, d) in enumerate(STYLES, 1))

style_nav = '''
        <nav class="style-nav" aria-label="Stile auf dieser Seite" data-enter style="--e:4"><ul>''' + ''.join(
    f'<li><a href="#stil-{sid}"><span class="dot" style="background:{dot}" aria-hidden="true"></span><span>{name}</span></a></li>' for sid, name, fit, dot, h, s, d in STYLES) + '</ul></nav>'

PORTFOLIO = phead('Portfolio', 'Sechs Stile als Ausgangspunkt', 'Ich gestalte jede Website einzeln. Hier sehen Sie die sechs Design-Richtungen, mit denen ich in den Entwurf starte. Im Projekt kombiniere ich sie mit Ihren Farben, Ihrem Logo und Ihren Inhalten.',
                  'buehne-stein', 'stage', style_nav) + f'''

    <section class="section styles-section" aria-labelledby="stile-title">
      <div class="wrap">
        <h2 id="stile-title" class="sr-only">Die sechs Design-Stile</h2>
        <ul class="style-exhibits">
{rows}
        </ul>
      </div>
    </section>

    <section class="section next-section" aria-labelledby="ref-title">
      <div class="wrap">
        <div class="projects-next">
          <div class="pn-plinth" aria-hidden="true">{stones((0, 1, 4), (2,), cls='pn-glyph')}</div>
          <div class="pn-text">
            <h2 id="ref-title">Erste Kundenprojekte folgen</h2>
            <p>Tessaro ist neu. Sobald die ersten Websites online sind und die Kunden zustimmen, zeige ich sie hier mit Ausgangslage, Umsetzung und Ergebnis.</p>
          </div>
        </div>
        <!--
          Vorbereitete Projektkarten. Zum Einblenden diesen Kommentar entfernen,
          Screenshot unter assets/projekte/ ablegen und Texte ersetzen.
          Nur mit Zustimmung des Kunden veröffentlichen (siehe AGB § 11).
          Die Karten nutzen dasselbe Aussehen wie die Stil-Exponate oben (assets/pages.css, .style-ex).
          Den Abschnitt „Erste Kundenprojekte folgen“ darüber dann entfernen oder umbenennen.

        <ul class="style-exhibits projects">
          <li class="style-ex">
            <div class="se-head">
              <span class="se-num" aria-hidden="true">01</span>
              <h3>KUNDENNAME</h3>
              <p class="sr-desc">Ausgangslage, was umgesetzt wurde, Ergebnis in zwei Sätzen.</p>
            </div>
            <div class="se-preview">
              <div class="browser">
                <div class="browser-bar" aria-hidden="true"><div class="dots"><i></i><i></i><i></i></div><div class="url">kunde-domain.de</div></div>
                <img src="../assets/projekte/projekt-1.webp" alt="Startseite der Website von KUNDENNAME" width="1200" height="788" loading="lazy">
              </div>
              <dl class="sr-spec"><div><dt>Branche</dt><dd>BRANCHE</dd></div><div><dt>Paket</dt><dd>Business</dd></div></dl>
            </div>
          </li>
          <li class="style-ex">
            ... zweite Projektkarte wie oben ...
          </li>
        </ul>
        -->
      </div>
    </section>

{closing('Welcher Stil passt zu Ihrem Unternehmen?', img='buehne-hero')}'''

page('portfolio', 'Portfolio: sechs Design-Stile',
     'Die sechs Design-Stile von Tessaro als Website-Vorschau: Minimal & Clean, Bold & Laut, Dark Tech, Editorial, Verspielt und Luxus. Erste Kundenprojekte folgen.',
     PORTFOLIO, active='portfolio', extra_head=PAGES_CSS)


# ---------------- Über mich (Ordner bleibt ueber-uns/) ----------------
SAME = ' class="same"'
word = ''.join(f'<span{SAME if i < 4 else ""}>{c}</span>' for i, c in enumerate('tessera'))
values = [
    ((4,), 'Persönlich', 'Ein fester Ansprechpartner statt Ticketsystem.'),
    ((1, 4), 'Ehrlich', 'Feste Preise und klare Empfehlungen, auch wenn eine davon „weniger“ lautet.'),
    ((1, 4, 7), 'Modern', 'Aktuelles Design und Technik nach heutigem Stand, auf kurze Ladezeiten ausgelegt.'),
    ((0, 1, 2, 4, 7), 'Durchdacht', 'Jedes Element auf der Seite hat eine Aufgabe, keines steht nur zur Zierde.'),
]
# Werte als Steine: mit jedem Wert liegt ein Stein mehr, beim letzten ist das T vollständig
vals = '\n'.join(f'          <li class="value-stone">{stones(on, (), cls="vs-glyph")}<h3>{t}</h3><p>{d}</p></li>' for on, t, d in values)

UEBER = phead('Über mich', 'Ein Ansprechpartner, vom ersten Gespräch bis nach dem Livegang', 'Hinter Tessaro stehe ich, Felix Docter, mit Sitz in Bessenbach. Sie bekommen eine klare Beratung und feste Preise.',
              'paket-start', 'table') + f'''

    <section class="section founder-section" aria-labelledby="founder-title">
      <div class="wrap founder">
        <div class="portrait">
          <!-- Gründerfoto: Datei als assets/felix-docter.webp (Hochformat 4:5, mind. 800 × 1000 px) ablegen
               und die folgende Zeile einkommentieren. Das Werkzeugfoto darunter wird dann verdeckt.
          <img src="../assets/felix-docter.webp" alt="Felix Docter, Gründer von Tessaro" width="800" height="1000" loading="lazy">
          -->
          {pic('detail-werkzeug', ALT.get('detail-werkzeug', ''), '(min-width: 1024px) 34vw, 100vw', 'portrait-img')}
        </div>
        <div class="founder-text">
          <h2 id="founder-title">Felix Docter</h2>
          <p>Ich gestalte und entwickle individuelle Websites für Unternehmen. Bei mir sprechen Sie vom Erstgespräch bis zur Pflege nach dem Livegang mit derselben Person.</p>
          <!-- [TODO: Persönlicher Text von Felix (2–3 Sätze), z. B.: warum Tessaro gegründet wurde,
               was an typischen Websites stört und was Tessaro besser machen will.
               Hier als <p>…</p> einfügen.] -->
          <ul class="facts">
            <li>Sitz in Bessenbach</li>
            <li>Antwort werktags in 24 Stunden</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section stage-dark name-section" aria-labelledby="name-title">
      <div class="wrap name-story">
        <p class="word" aria-hidden="true">{word}</p>
        <h2 id="name-title" class="mega-2">Woher der Name kommt</h2>
        <div class="name-text">
          <p>Der Name Tessaro kommt von „tessera“, dem lateinischen Wort für Mosaikstein.</p>
          <p>Ich arbeite Detail für Detail: Schrift, Text, Foto und Ladezeit sind einzelne Steine, die zusammen Ihre Website ergeben. Deshalb besteht auch das Zeichen von Tessaro aus neun Steinen, fünf davon bilden ein T.</p>
        </div>
      </div>
    </section>

    <section class="section values-section" aria-labelledby="werte-title">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="werte-title">Wofür Tessaro steht</h2>
        </div>
        <ul class="value-stones">
{vals}
        </ul>
      </div>
    </section>

{closing('Lernen wir uns kennen.', img='buehne-stein')}'''

page('ueber-uns', 'Über mich',
     'Tessaro ist die Webdesign-Agentur von Felix Docter in Bessenbach. Der Name kommt von tessera, dem lateinischen Wort für Mosaikstein.',
     UEBER, active='ueber-uns', extra_head=PAGES_CSS)


# ---------------- Kontakt ----------------
KONTAKT = phead('Kontakt', 'Worum geht es bei Ihnen?', 'Das Erstgespräch ist kostenlos und unverbindlich. Ich melde mich werktags innerhalb von 24 Stunden.',
                'buehne-hero', 'stage') + f'''

    <section class="section contact-section" aria-label="Anfrage">
      <div class="wrap contact">
        <div class="form-panel">
          <form id="contact-form" action="../kontakt.php" method="post" novalidate>
            <h2 class="form-title">Projektanfrage</h2>
            <div class="field-row">
              <div class="field">
                <label for="c-name">Name</label>
                <input id="c-name" name="name" type="text" autocomplete="name" required maxlength="80" aria-describedby="c-name-error">
                <p class="field-error" id="c-name-error" hidden></p>
              </div>
              <div class="field">
                <label for="c-company">Unternehmen <span class="optional">(optional)</span></label>
                <input id="c-company" name="company" type="text" autocomplete="organization" maxlength="120" aria-describedby="c-company-error">
                <p class="field-error" id="c-company-error" hidden></p>
              </div>
            </div>
            <div class="field-row">
              <div class="field">
                <label for="c-email">E-Mail</label>
                <input id="c-email" name="email" type="email" autocomplete="email" required maxlength="120" aria-describedby="c-email-error">
                <p class="field-error" id="c-email-error" hidden></p>
              </div>
              <div class="field">
                <label for="c-phone">Telefon <span class="optional">(optional)</span></label>
                <input id="c-phone" name="phone" type="tel" autocomplete="tel" maxlength="40">
              </div>
            </div>
            <div class="field">
              <label for="c-package">Paket</label>
              <select id="c-package" name="package">
                <option>Noch unsicher</option>
                <option>Start</option>
                <option>Business</option>
                <option>Premium</option>
              </select>
            </div>
            <div class="field">
              <label for="c-message">Nachricht</label>
              <textarea id="c-message" name="message" required maxlength="3000" rows="6" placeholder="Was macht Ihr Unternehmen, was soll die Website leisten, gibt es schon eine?" aria-describedby="c-message-error"></textarea>
              <p class="field-error" id="c-message-error" hidden></p>
            </div>
            <div class="hp" aria-hidden="true">
              <label for="c-website">Website</label>
              <input id="c-website" name="website" type="text" tabindex="-1" autocomplete="off">
            </div>
            <input type="hidden" name="ts" id="c-ts" value="">
            <div class="form-checks">
              <label class="check" for="c-business">
                <input id="c-business" name="business" type="checkbox" value="1" required aria-describedby="c-business-error">
                <span>Ich frage als Unternehmer im Sinne von § 14 BGB an (gewerblich oder freiberuflich), nicht als Verbraucher.</span>
              </label>
              <p class="field-error" id="c-business-error" hidden></p>
              <label class="check" for="c-consent">
                <input id="c-consent" name="consent" type="checkbox" value="1" required aria-describedby="c-consent-error">
                <span>Ich habe die <a href="../datenschutz/">Datenschutzhinweise</a> zur Kenntnis genommen. Meine Angaben werden nur zur Bearbeitung meiner Anfrage verwendet.</span>
              </label>
              <p class="field-error" id="c-consent-error" hidden></p>
            </div>
            <div class="btn-row form-actions"><button class="btn btn-lg" id="c-submit" type="submit">Anfrage senden {I['arrow']}</button></div>
            <p class="form-msg" id="c-msg" role="status" aria-live="polite"></p>
          </form>
          <div class="form-success" id="contact-success" tabindex="-1" hidden>
            {stones((0, 1, 2, 4, 7), (), cls='success-glyph')}
            <h2>Vielen Dank für Ihre Anfrage.</h2>
            <p>Ich melde mich werktags innerhalb von 24 Stunden. Eine Eingangsbestätigung ist unterwegs in Ihr Postfach.</p>
            <a class="text-link" href="../portfolio/"><span>Bis dahin: Design-Stile ansehen</span>{I['arrow']}</a>
          </div>
          <!-- Rückmeldung ohne JavaScript (kontakt.php leitet auf #gesendet bzw. #fehler um) -->
          <p class="nojs-msg" id="gesendet" tabindex="-1"><strong>Vielen Dank für Ihre Anfrage.</strong> Ich melde mich werktags innerhalb von 24 Stunden.</p>
          <p class="nojs-msg is-error" id="fehler" tabindex="-1"><strong>Die Anfrage wurde nicht gesendet.</strong> Bitte füllen Sie alle Pflichtfelder aus, setzen Sie beide Häkchen und senden Sie das Formular erneut, oder schreiben Sie mir direkt an <a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a>.</p>
        </div>
        <div class="side">
          <div class="side-block">
            <h2>Direkter Draht</h2>
            <ul class="contact-list">
              <li><span class="ic">{I['mail']}</span><span><small>E-Mail</small><a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a></span></li>
              <li><span class="ic">{I['phone']}</span><span><small>Telefon</small><a href="tel:+491605006190">+49 160 5006190</a></span></li>
              <li><span class="ic">{I['pin']}</span><span><small>Standort</small><b>Bessenbach</b></span></li>
            </ul>
          </div>
          <div class="side-block">
            <h2>So geht es weiter</h2>
            <ol class="next-steps">
              <li><span class="steps" aria-hidden="true"><i></i><i></i><i></i></span><span><b>Ich melde mich</b><span>werktags innerhalb von 24 Stunden, und wir vereinbaren einen Termin.</span></span></li>
              <li><span class="steps" aria-hidden="true"><i></i><i></i><i></i></span><span><b>Erstgespräch</b><span>Wir klären Ziele, Umfang und Stil. Kostenlos und unverbindlich.</span></span></li>
              <li><span class="steps" aria-hidden="true"><i></i><i></i><i></i></span><span><b>Festes Angebot</b><span>Sie erhalten ein Angebot mit festem Preis und Zeitplan.</span></span></li>
            </ol>
          </div>
        </div>
      </div>
    </section>'''

page('kontakt', 'Kontakt: Erstgespräch anfragen',
     'Fragen Sie ein kostenloses, unverbindliches Erstgespräch an. Tessaro antwortet werktags innerhalb von 24 Stunden und schickt danach ein festes Angebot.',
     KONTAKT, extra_head=PAGES_CSS)
