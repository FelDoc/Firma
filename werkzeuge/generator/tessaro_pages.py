from tessaro_shell import I, page, CTA, closing, stones
from tessaro_home import STYLES, PLANS_DATA, browser, sample, SERVICE_STONES


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items) + '</ul>'


def hero(h1, lead, extra=''):
    """Seitenkopf aller Unterseiten: Überschrift links, Satz rechts, feine Spaltenlinien wie im Hero der Startseite."""
    return f'''    <section class="page-hero" aria-labelledby="t">
      <div class="wrap ph-grid">
        <h1 id="t" data-enter style="--e:1">{h1}</h1>
        <p class="lead" data-enter style="--e:2">{lead}</p>{extra}
      </div>
    </section>'''


def page_index(items):
    """Sprungmarken unter dem Seitenkopf (Stein-Index statt Nummern)."""
    links = ''.join(f'<li><a href="#{a}">{stones(on, (), cls="pi-glyph")}<span>{t}</span>{I["arrow"]}</a></li>' for a, t, on in items)
    return f'''
        <nav class="ph-index" aria-label="Auf dieser Seite" data-enter style="--e:3"><ul>{links}</ul></nav>'''


# ---------------- Leistungen ----------------
details = [
    ('webdesign', 'Webdesign', 'Ein Design, das zu Ihrer Marke passt.', 'Ich gestalte keine Vorlage, sondern Ihre Website. Farben, Schriften und Bildsprache stimme ich auf Ihr Unternehmen und Ihre Zielgruppe ab, im Entwurf zur Abstimmung vor der Umsetzung.',
     ['Individuelles Layout statt Baukasten', 'Auswahl aus sechs Design-Stilen als Ausgangspunkt', 'Entwurf zur Abstimmung vor der Umsetzung', 'Optimiert für Smartphone, Tablet und Desktop'], *SERVICE_STONES['webdesign']),
    ('entwicklung', 'Entwicklung', 'Technisch sauber umgesetzt.', 'Ich setze Ihr Design für Smartphone, Tablet und Desktop um, mit kurzen Ladezeiten und Inhalten, die sich einfach pflegen lassen.',
     ['Responsive Umsetzung für alle Geräte', 'Kurze Ladezeiten und saubere Struktur', 'Kontaktformulare und Terminbuchung', 'Einfache Pflege von Inhalten'], *SERVICE_STONES['entwicklung']),
    ('seo', 'SEO & Sichtbarkeit', 'Gefunden werden, wo Kunden suchen.', 'Ich richte Seitentitel, Beschreibungen und Struktur so ein, dass Google Ihre Seite auslesen kann, und lege Ihr Google-Unternehmensprofil an.',
     ['Technische SEO-Grundoptimierung', 'Seitentitel, Beschreibungen und Struktur', 'Google-Unternehmensprofil einrichten', 'Einbindung von Google Maps und Bewertungen'], *SERVICE_STONES['seo']),
    ('hosting', 'Hosting & Pflege', 'Updates, Backups und Änderungen in einer Hand.', 'Auch nach dem Livegang bleibe ich Ihr Ansprechpartner. Updates, Sicherheit, Backups und kleine Änderungen übernehme ich für Sie, für 49 € im Monat, monatlich kündbar.',
     ['Hosting auf Servern in Deutschland', 'Regelmäßige Updates und Backups', 'SSL-Zertifikat inklusive', 'Kleine Textänderungen auf Zuruf'], *SERVICE_STONES['hosting']),
]
# Das T entsteht Stein für Stein; bei Hosting & Pflege ist es vollständig, mit dem einzigen orangenen Stein der Seite.
det = '\n'.join(f'''        <article class="detail" id="{a}" aria-labelledby="{a}-t">
          {stones(on, orr, cls='d-glyph')}
          <div class="d-main">
            <h2 id="{a}-t">{t}</h2>
            <p class="sub">{sub}</p>
            <p class="body">{body}</p>
          </div>
          <div class="included">
            <h3 class="sr-only">Das ist enthalten</h3>
            {checks(items)}
          </div>
        </article>''' for a, t, sub, body, items, on, orr in details)

idx = page_index([(a, t, tuple(on) + tuple(orr)) for a, t, sub, body, items, on, orr in details])

extras = [
    ((0, 1, 3, 4, 8), 'Logo & Branding', 'Logo, Farben und Schriften als einheitliches Erscheinungsbild für Ihren Auftritt.'),
    ((0, 1, 2, 3, 6), 'Texte für Ihre Website', 'Verständliche Texte, die Ihre Leistungen klar erklären und auch für Google funktionieren.'),
    ((2, 3, 4, 5), 'Relaunch', 'Ihre bestehende Website modernisieren: Die Inhalte bleiben, der Auftritt wird neu.'),
]
ext = '\n'.join(f'''          <li class="extra">{stones(on, (), cls='glyph')}<h3>{t}</h3><p>{d}</p></li>''' for on, t, d in extras)

LEISTUNGEN = hero('Was zu einer guten Website gehört', 'Design, Technik, Sichtbarkeit und Pflege übernehme ich selbst, von der ersten Skizze bis zur laufenden Betreuung.', idx) + f'''

    <section class="section flush" aria-label="Die vier Leistungen">
      <div class="wrap details">
{det}
      </div>
    </section>

    <section class="section alt" aria-labelledby="extra-title">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="extra-title">Auf Wunsch noch mehr</h2>
          <p>Einzeln buchbar oder als Teil Ihres Pakets. Der Preis steht im Angebot, bevor ich anfange.</p>
        </div>
        <ul class="extra-list">
{ext}
        </ul>
      </div>
    </section>

{closing('Was soll Ihre Website können?')}'''

page('leistungen', 'Leistungen: Webdesign, Entwicklung, SEO, Hosting',
     'Webdesign, Entwicklung, SEO und Hosting & Pflege im Detail, mit allem, was enthalten ist. Dazu Logo & Branding, Texte und Relaunch als Zusatzleistungen.',
     LEISTUNGEN, active='leistungen')


# ---------------- Pakete ----------------
def plan_cards():
    out = []
    for pid, name, tag, price, items, dur, feat in PLANS_DATA:
        lis = ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items)
        # „ab“ kleiner setzen, der Betrag bleibt die große Zahl
        amount = f'<span class="from">ab</span> {price[3:]}' if price.startswith('ab ') else price
        badge = '<p class="badge"><span class="stone" aria-hidden="true"></span>Meine Empfehlung</p>' if feat else ''
        btn = 'btn' if feat else 'btn btn-quiet'
        out.append(f'''          <article class="plan{' featured' if feat else ''}" aria-labelledby="plan-{pid}">
            <div class="plan-top"><h2 id="plan-{pid}">{name}</h2>{badge}</div>
            <p class="tagline">{tag}</p>
            <p class="price"><b>{amount}</b><small>einmalig, netto</small></p>
            <ul class="plan-list">{lis}</ul>
            <p class="duration">{I['clock']}<span>{dur}</span></p>
            <a class="{btn}" href="{{P}}kontakt/?paket={pid}">{name} anfragen {I['arrow']}</a>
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

PAKETE = hero('Pakete mit festen Preisen', 'Wählen Sie das Paket, das zu Ihrem Vorhaben passt. Jedes Projekt startet mit einem kostenlosen Erstgespräch und einem festen Angebot.') + f'''

    <section class="section flush" aria-label="Pakete">
      <div class="wrap">
        <div class="plans">
{plan_cards()}
        </div>
        <div class="care" id="pflege">
          <div class="care-head"><h2 class="care-title">Hosting & Pflege</h2><p>Für jede Website, auch nachträglich. Monatlich kündbar.</p></div>
          <ul class="care-list"><li>Hosting in Deutschland</li><li>Updates</li><li>Backups</li><li>SSL-Zertifikat</li><li>Kleine Änderungen</li></ul>
          <p class="price"><b>49 €</b><small>pro Monat, netto</small></p>
        </div>
        <p class="fine">Alle Preise netto zzgl. gesetzlicher Umsatzsteuer. Das Angebot richtet sich ausschließlich an Unternehmer. Es gelten die <a href="{{P}}agb/">AGB</a>.</p>
      </div>
    </section>

    <section class="section alt" aria-labelledby="faq-title">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="faq-title">Gut zu wissen</h2>
        </div>
        <dl class="faq">
{faq_html}
        </dl>
      </div>
    </section>

{closing('Unsicher, welches Paket passt?')}'''

page('pakete', 'Pakete & Preise',
     'Website-Pakete mit festen Preisen: Start 890 €, Business 1.990 €, Premium ab 3.490 €, Hosting & Pflege 49 € im Monat. Alle Preise netto, nur für Unternehmer.',
     PAKETE, active='pakete')


# ---------------- Portfolio ----------------
# Die sechs Stile als große typografische Liste zwischen Haarlinien, jeder mit großer Browser-Vorschau
# und einem Musterblatt. Schrift, Ecken und Farben entsprechen den Stil-Definitionen in style.css (.sv[data-style])
# und den Farbfeldern des Stil-Wählers in main.js.
SPEC = {
    'minimal': ('instrument', 'Instrument Sans', 'leicht gerundet', ['#FFFFFF', '#3355FF', '#F1F5F9', '#0F172A']),
    'bold': ('bricolage-caps', 'Bricolage Grotesque, Versalien', 'eckig', ['#FF8A3D', '#0F172A', '#0F172A', '#0F172A']),
    'dark': ('bricolage', 'Bricolage Grotesque', 'gerundet', ['#0B1020', '#22D3EE', '#1E293B', '#E2E8F0']),
    'editorial': ('fraunces', 'Fraunces', 'eckig', ['#F6F1E9', '#9A3412', '#E7DFD3', '#1C1917']),
    'playful': ('bricolage', 'Bricolage Grotesque', 'stark gerundet', ['#EEF2FF', '#7C3AED', '#C7D2FE', '#1E1B4B']),
    'luxury': ('fraunces-i', 'Fraunces kursiv', 'fast eckig', ['#111111', '#C8A96A', '#262320', '#F5F0E6']),
}


def spec(sid, fit):
    fk, font, corners, colors = SPEC[sid]
    # Farben ohne Wiederholung (Bold & Laut nutzt Ink dreimal)
    uniq = list(dict.fromkeys(colors))
    sw = ''.join(f'<span><i style="background:{c}"></i><small>{c}</small></span>' for c in uniq)
    return f'''<dl class="sr-spec">
                <div><dt>Ideal für</dt><dd>{fit}</dd></div>
                <div><dt>Schrift</dt><dd class="sr-font f-{fk}">{font}</dd></div>
                <div><dt>Ecken</dt><dd>{corners}</dd></div>
                <div><dt>Beispielpalette</dt><dd><span class="palette">{sw}</span></dd></div>
              </dl>'''


rows = '\n'.join(f'''          <li class="style-row" id="stil-{sid}">
            <div class="sr-head">
              <h3>{name}</h3>
              <p class="sr-desc">{d}</p>
            </div>
            <div class="sr-body">
              {browser(sample(sid, h, s, full=True))}
              <div class="sr-side">
              {spec(sid, fit)}
              </div>
            </div>
          </li>''' for sid, name, fit, dot, h, s, d in STYLES)

PORTFOLIO = hero('Sechs Stile als Ausgangspunkt', 'Ich gestalte jede Website einzeln. Hier sehen Sie die sechs Design-Richtungen, mit denen ich in den Entwurf starte. Im Projekt kombiniere ich sie mit Ihren Farben, Ihrem Logo und Ihren Inhalten.') + f'''

    <section class="section flush" aria-labelledby="stile-title">
      <div class="wrap">
        <h2 id="stile-title" class="sr-only">Die sechs Design-Stile</h2>
        <ul class="style-list">
{rows}
        </ul>
      </div>
    </section>

    <section class="section alt" aria-labelledby="ref-title">
      <div class="wrap">
        <div class="projects-next">
          {stones((0, 1, 4), (2,), cls='pn-glyph')}
          <h2 id="ref-title">Erste Kundenprojekte folgen</h2>
          <div class="pn-side">
            <p>Tessaro ist neu. Sobald die ersten Websites online sind und die Kunden zustimmen, zeige ich sie hier mit Ausgangslage, Umsetzung und Ergebnis.</p>
          </div>
        </div>
        <!--
          Vorbereitete Projektkarten. Zum Einblenden diesen Kommentar entfernen,
          Screenshot unter assets/projekte/ ablegen und Texte ersetzen.
          Nur mit Zustimmung des Kunden veröffentlichen (siehe AGB § 11).
          Die Karten nutzen dieselbe Liste wie die Stile oben.

        <ul class="style-list projects">
          <li class="style-row">
            <div class="sr-head">
              <h3>KUNDENNAME</h3>
              <p class="sr-desc">Ausgangslage, was umgesetzt wurde, Ergebnis in zwei Sätzen.</p>
            </div>
            <div class="sr-body">
              <div class="browser">
                <div class="browser-bar" aria-hidden="true"><div class="dots"><i></i><i></i><i></i></div><div class="url">kunde-domain.de</div></div>
                <img src="../assets/projekte/projekt-1.webp" alt="Startseite der Website von KUNDENNAME" width="1200" height="788" loading="lazy">
              </div>
              <div class="sr-side">
                <dl class="sr-spec"><div><dt>Branche</dt><dd>BRANCHE</dd></div><div><dt>Paket</dt><dd>Business</dd></div></dl>
              </div>
            </div>
          </li>
          <li class="style-row">
            ... zweite Projektkarte wie oben ...
          </li>
        </ul>
        -->
      </div>
    </section>

{closing('Welcher Stil passt zu Ihrem Unternehmen?')}'''

page('portfolio', 'Portfolio: sechs Design-Stile',
     'Die sechs Design-Stile von Tessaro als Website-Vorschau: Minimal & Clean, Bold & Laut, Dark Tech, Editorial, Verspielt und Luxus. Erste Kundenprojekte folgen.',
     PORTFOLIO, active='portfolio')


# ---------------- Über mich (Ordner bleibt ueber-uns/) ----------------
SAME = ' class="same"'
word = ''.join(f'<span{SAME if i < 4 else ""}>{c}</span>' for i, c in enumerate('tessera'))
values = [
    ((4,), 'Persönlich', 'Ein fester Ansprechpartner statt Ticketsystem.'),
    ((1, 4), 'Ehrlich', 'Feste Preise und klare Empfehlungen, auch wenn eine davon „weniger“ lautet.'),
    ((1, 4, 7), 'Modern', 'Aktuelles Design und Technik nach heutigem Stand, auf kurze Ladezeiten ausgelegt.'),
    ((0, 1, 2, 4, 7), 'Durchdacht', 'Jedes Element auf der Seite hat eine Aufgabe, keines steht nur zur Zierde.'),
]
vals = '\n'.join(f'          <li>{stones(on, (), cls="glyph")}<h3>{t}</h3><p>{d}</p></li>' for on, t, d in values)

UEBER = hero('Ein Ansprechpartner, vom ersten Gespräch bis nach dem Livegang', 'Hinter Tessaro stehe ich, Felix Docter, mit Sitz in Bessenbach. Sie bekommen eine klare Beratung und feste Preise.') + f'''

    <section class="section flush" aria-labelledby="founder-title">
      <div class="wrap founder">
        <div class="portrait">
          <!-- Gründerfoto: Datei als assets/felix-docter.webp (Hochformat 4:5, mind. 800 × 1000 px) ablegen
               und die folgende Zeile einkommentieren. Das Mosaik darunter wird dann verdeckt.
          <img src="../assets/felix-docter.webp" alt="Felix Docter, Gründer von Tessaro" width="800" height="1000" loading="lazy">
          -->
          <div class="grid9" aria-hidden="true"><i class="b"></i><i class="b"></i><i class="o"></i><i></i><i class="b"></i><i></i><i></i><i class="b"></i><i></i></div>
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

    <section class="section alt" aria-labelledby="name-title">
      <div class="wrap name-story">
        <p class="word" aria-hidden="true">{word}</p>
        <h2 id="name-title">Woher der Name kommt</h2>
        <div class="name-text">
          <p>Der Name Tessaro kommt von „tessera“, dem lateinischen Wort für Mosaikstein.</p>
          <p>Ich arbeite Detail für Detail: Schrift, Text, Foto und Ladezeit sind einzelne Steine, die zusammen Ihre Website ergeben. Deshalb besteht auch das Zeichen von Tessaro aus neun Steinen, fünf davon bilden ein T.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="werte-title">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="werte-title">Wofür Tessaro steht</h2>
        </div>
        <ul class="values">
{vals}
        </ul>
      </div>
    </section>

{closing('Lernen wir uns kennen.')}'''

page('ueber-uns', 'Über mich',
     'Tessaro ist die Webdesign-Agentur von Felix Docter in Bessenbach. Der Name kommt von tessera, dem lateinischen Wort für Mosaikstein.',
     UEBER, active='ueber-uns')


# ---------------- Kontakt ----------------
KONTAKT = hero('Worum geht es bei Ihnen?', 'Das Erstgespräch ist kostenlos und unverbindlich. Ich melde mich werktags innerhalb von 24 Stunden.') + f'''

    <section class="section flush" aria-label="Anfrage">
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
     KONTAKT)
