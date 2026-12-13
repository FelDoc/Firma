from tessaro_shell import I, page, CTA, closing, stones
from tessaro_home import STYLES, browser, sample, plans, CARE, SERVICE_STONES


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{I["check"]}<span>{t}</span></li>' for t in items) + '</ul>'


def hero(kicker, h1, lead, extra=''):
    return f'''    <section class="page-hero" aria-labelledby="t">
      <div class="wrap">
        <h1 id="t" data-enter style="--e:1">{h1}</h1>
        <p class="lead" data-enter style="--e:2">{lead}</p>{extra}
      </div>
    </section>'''


# ---------------- Leistungen ----------------
details = [
    ('webdesign', '01', 'Webdesign', 'Ein Design, das zu Ihrer Marke passt.', 'Ich gestalte keine Vorlage, sondern Ihre Website. Farben, Schriften und Bildsprache werden auf Ihr Unternehmen und Ihre Zielgruppe abgestimmt, damit Besucher sofort verstehen, wofür Sie stehen.',
     ['Individuelles Layout statt Baukasten', 'Auswahl aus sechs Design-Stilen als Ausgangspunkt', 'Entwurf zur Abstimmung vor der Umsetzung', 'Optimiert für Smartphone, Tablet und Desktop'], *SERVICE_STONES['webdesign']),
    ('entwicklung', '02', 'Entwicklung', 'Technisch sauber umgesetzt.', 'Ich setze Ihr Design technisch sauber um. Kurze Ladezeiten, klare Struktur und moderne Technik sorgen dafür, dass Ihre Website im Alltag einfach funktioniert.',
     ['Responsive Umsetzung für alle Geräte', 'Kurze Ladezeiten und saubere Struktur', 'Kontaktformulare und Terminbuchung', 'Einfache Pflege von Inhalten'], *SERVICE_STONES['entwicklung']),
    ('seo', '03', 'SEO & Sichtbarkeit', 'Gefunden werden, wo Kunden suchen.', 'Eine Website hilft nur, wenn Kunden sie finden. Ich lege das technische Fundament, damit Google Ihre Seite versteht und Ihre Kunden Sie in der Region finden.',
     ['Technische SEO-Grundoptimierung', 'Seitentitel, Beschreibungen und Struktur', 'Google-Unternehmensprofil einrichten', 'Einbindung von Google Maps und Bewertungen'], *SERVICE_STONES['seo']),
    ('hosting', '04', 'Hosting & Pflege', 'Updates, Backups und Änderungen in einer Hand.', 'Auch nach dem Livegang bleibe ich Ihr Ansprechpartner. Updates, Sicherheit, Backups und kleine Änderungen übernehme ich für Sie, für 49 € im Monat, monatlich kündbar.',
     ['Hosting auf Servern in Deutschland', 'Regelmäßige Updates und Backups', 'SSL-Zertifikat inklusive', 'Kleine Textänderungen auf Zuruf'], *SERVICE_STONES['hosting']),
]
det = '\n'.join(f'''        <article class="detail" id="{a}" aria-labelledby="{a}-t">
          <div class="num">{n}{stones(on, orr)}</div>
          <div>
            <h2 id="{a}-t">{t}</h2>
            <p class="sub">{sub}</p>
            <p class="body">{body}</p>
          </div>
          <div class="included">
            <h3>Das ist enthalten</h3>
            {checks(items)}
          </div>
        </article>''' for a, n, t, sub, body, items, on, orr in details)

LEISTUNGEN = hero('Leistungen', 'Was zu einer guten Website gehört', 'Von der ersten Skizze bis zur laufenden Betreuung: Bei Tessaro bekommen Sie Design, Technik und Sichtbarkeit aus einer Hand, mit einem festen Ansprechpartner.') + f'''

    <section class="section flush" aria-label="Die vier Leistungen">
      <div class="wrap">
{det}
      </div>
    </section>

    <section class="section alt" aria-labelledby="extra-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="extra-title">Auf Wunsch noch mehr</h2>
          <p>Einzeln buchbar oder als Teil Ihres Pakets. Der Preis steht im Angebot, bevor ich anfange.</p>
        </div>
        <div class="extras">
          <article class="extra">{stones((0, 1, 3, 4, 8), ())}<h3>Logo & Branding</h3><p>Logo, Farben und Schriften als einheitliches Erscheinungsbild, für Website, Visitenkarte und Briefpapier.</p></article>
          <article class="extra">{stones((0, 1, 2, 3, 6), ())}<h3>Texte für Ihre Website</h3><p>Verständliche Texte, die Ihre Leistungen klar erklären und auch für Google funktionieren.</p></article>
          <article class="extra">{stones((2, 3, 4, 5), ())}<h3>Relaunch</h3><p>Ihre bestehende Website modernisieren: Die Inhalte bleiben, der Auftritt wird neu.</p></article>
        </div>
      </div>
    </section>

{closing('Was soll Ihre Website können?')}'''

page('leistungen', 'Leistungen: Webdesign, Entwicklung, SEO, Hosting',
     'Webdesign, Entwicklung, SEO und Hosting & Pflege im Detail, mit allem, was enthalten ist. Dazu Logo & Branding, Texte und Relaunch als Zusatzleistungen.',
     LEISTUNGEN, active='leistungen')


# ---------------- Pakete ----------------
PAKETE = hero('Pakete & Preise', 'Klare Pakete. Keine Überraschungen.', 'Wählen Sie das Paket, das zu Ihrem Vorhaben passt. Jedes Projekt startet mit einem kostenlosen Erstgespräch und einem festen Angebot.') + f'''

    <section class="section flush" aria-label="Pakete">
      <div class="wrap">
        <div class="plans">
{plans('h2')}
        </div>
{CARE.replace('<h3>Hosting', '<h2 class="care-title">Hosting').replace('Pflege</h3>', 'Pflege</h2>')}
      </div>
    </section>

    <section class="section alt" aria-labelledby="faq-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="faq-title">Gut zu wissen</h2>
        </div>
        <dl class="faq">
          <div><dt>Wie lange dauert es, bis meine Website online ist?</dt><dd>Beim Start-Paket rund 2 Wochen, bei Business etwa 3 bis 4 Wochen. Premium hängt vom Umfang ab. Einen verbindlichen Zeitplan erhalten Sie nach dem Erstgespräch.</dd></div>
          <div><dt>Was muss ich selbst liefern?</dt><dd>Idealerweise Ihr Logo, Bilder und Informationen zu Ihrem Angebot. Fehlt etwas, helfe ich mit Texten, Bildauswahl oder Branding.</dd></div>
          <div><dt>Kann ich die Website später selbst bearbeiten?</dt><dd>Ja. Auf Wunsch zeige ich Ihnen, wie Sie Texte und Bilder selbst ändern. Oder ich übernehme das im Paket Hosting & Pflege.</dd></div>
          <div><dt>Gibt es versteckte Kosten?</dt><dd>Nein. Sie erhalten vorab ein festes Angebot. Laufende Kosten entstehen nur für Hosting und Pflege, wenn Sie das möchten.</dd></div>
          <div><dt>Wem gehört die fertige Website?</dt><dd>Mit der vollständigen Zahlung erhalten Sie das zeitlich und räumlich unbeschränkte Recht, Ihre Website für eigene Zwecke zu nutzen und zu ändern (<a href="../agb/">AGB</a> § 7).</dd></div>
          <div><dt>Was passiert, wenn ich ein Projekt abbreche?</dt><dd>Sie können bis zur Abnahme jederzeit kündigen. Berechnet werden nur die bis dahin erbrachten Leistungen; ist die Anzahlung höher, erhalten Sie den Rest zurück (<a href="../agb/">AGB</a> § 6).</dd></div>
          <div><dt>Kann ich Hosting & Pflege kündigen und die Website behalten?</dt><dd>Ja. Hosting & Pflege ist mit einer Frist von einem Monat zum Monatsende kündbar. Auf Wunsch erhalten Sie danach die Website-Dateien, zum Beispiel für einen anderen Hoster (<a href="../agb/">AGB</a> § 8).</dd></div>
        </dl>
      </div>
    </section>

{closing('Unsicher, welches Paket passt?')}'''

page('pakete', 'Pakete & Preise',
     'Website-Pakete mit festen Preisen: Start 890 €, Business 1.990 €, Premium ab 3.490 €, Hosting & Pflege 49 € im Monat. Alle Preise netto, nur für Unternehmer.',
     PAKETE, active='pakete')


# ---------------- Portfolio ----------------
gal = '\n'.join(f'''          <figure>
            {browser(sample(sid, h, s, full=True))}
            <figcaption>
              <div class="meta"><h3>{name}</h3><span class="fit">Ideal für: {fit}</span></div>
              <p class="desc">{d}</p>
            </figcaption>
          </figure>''' for sid, name, fit, dot, h, s, d in STYLES)

PORTFOLIO = hero('Portfolio', 'Ein Look für jede Marke', 'Jede Website von Tessaro ist ein Unikat. Hier sehen Sie die sechs Design-Richtungen, mit denen ich in den Entwurf starte. Im Projekt kombiniere ich sie mit Ihren Farben, Ihrem Logo und Ihren Inhalten.') + f'''

    <section class="section flush" aria-labelledby="stile-title">
      <div class="wrap">
        <h2 id="stile-title" class="sr-only">Die sechs Design-Stile</h2>
        <div class="gallery">
{gal}
        </div>
      </div>
    </section>

    <section class="section alt" aria-labelledby="ref-title">
      <div class="wrap">
        <div class="empty-state">
          {stones((0, 1, 4), (2,))}
          <div>
            <h2 id="ref-title">Erste Kundenprojekte folgen</h2>
            <p>Tessaro ist neu. Sobald die ersten Websites online sind und die Kunden zustimmen, zeige ich sie hier mit Ausgangslage, Umsetzung und Ergebnis.</p>
          </div>
          <a class="btn" href="../kontakt/">{CTA} {I['arrow']}</a>
        </div>
        <!--
          Vorbereitete Projektkarten. Zum Einblenden diesen Kommentar entfernen,
          Screenshot unter assets/projekte/ ablegen und Texte ersetzen.
          Nur mit Zustimmung des Kunden veröffentlichen (siehe AGB § 11).

        <div class="gallery" style="margin-top:48px">
          <figure>
            <div class="browser">
              <div class="browser-bar" aria-hidden="true"><div class="dots"><i></i><i></i><i></i></div><div class="url">kunde-domain.de</div></div>
              <img src="../assets/projekte/projekt-1.webp" alt="Startseite der Website von KUNDENNAME" width="1200" height="788" loading="lazy">
            </div>
            <figcaption>
              <div class="meta"><h3>KUNDENNAME</h3><span class="fit">BRANCHE · Paket Business</span></div>
              <p class="desc">Ausgangslage, was umgesetzt wurde, Ergebnis in zwei Sätzen.</p>
            </figcaption>
          </figure>
          <figure>
            ... zweite Projektkarte wie oben ...
          </figure>
        </div>
        -->
      </div>
    </section>

{closing('Welcher Stil passt zu Ihrem Unternehmen?')}'''

page('portfolio', 'Portfolio: sechs Design-Stile',
     'Die sechs Design-Stile von Tessaro als Website-Vorschau: Minimal & Clean, Bold & Laut, Dark Tech, Editorial, Verspielt und Luxus. Erste Kundenprojekte folgen.',
     PORTFOLIO, active='portfolio')


# ---------------- Über mich (Ordner bleibt ueber-uns/) ----------------
UEBER = hero('Über mich', 'Ein Ansprechpartner, vom ersten Gespräch bis nach dem Livegang', 'Tessaro ist die Webdesign-Agentur von Felix Docter in Bessenbach: moderne Websites, klare Beratung und feste Preise.') + f'''

    <section class="section flush" aria-labelledby="founder-title">
      <div class="wrap founder">
        <div class="portrait">
          <!-- Gründerfoto: Datei als assets/felix-docter.webp (Hochformat 4:5, mind. 800 × 1000 px) ablegen
               und die folgende Zeile einkommentieren. Das Mosaik darunter wird dann verdeckt.
          <img src="../assets/felix-docter.webp" alt="Felix Docter, Gründer von Tessaro" width="800" height="1000" loading="lazy">
          -->
          <div class="grid9" aria-hidden="true"><i class="b"></i><i class="b"></i><i class="o"></i><i></i><i class="b"></i><i></i><i></i><i class="b"></i><i></i></div>
        </div>
        <div>
          <h2 id="founder-title">Felix Docter</h2>
          <p>Tessaro ist die Webdesign-Agentur von Felix Docter in Bessenbach. Bei Tessaro sprechen Sie vom Erstgespräch bis zur Pflege nach dem Livegang mit derselben Person, ohne Ticketsystem und ohne Weiterreichen.</p>
          <!-- Persönlicher Text von Felix (2–3 Sätze), z. B.: warum Tessaro gegründet wurde,
               was an typischen Websites stört und was Tessaro besser machen will.
               Hier als <p>…</p> einfügen. -->
          <ul class="facts">
            <li>Sitz in Bessenbach</li>
            <li>Fester Ansprechpartner</li>
            <li>Antwort werktags in 24 Stunden</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section alt" aria-labelledby="name-title">
      <div class="wrap name-story">
        <p class="word" aria-hidden="true"><span>tess</span>era<small>lateinisch: der Mosaikstein</small></p>
        <div>
          <h2 id="name-title">Woher der Name kommt</h2>
          <p>Der Name Tessaro kommt von „tessera“, dem lateinischen Wort für Mosaikstein.</p>
          <p>Genau so arbeite ich: Jedes Detail ist ein Stein, die Schrift, der Text, das Foto, die Ladezeit. Erst zusammen ergibt sich das Bild, Ihre Website. Deshalb besteht auch das Zeichen von Tessaro aus neun Steinen, fünf davon bilden ein T.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="werte-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="werte-title">Wofür Tessaro steht</h2>
        </div>
        <div class="values">
          <article class="value">{stones((4,), ())}<h3>Persönlich</h3><p>Ein fester Ansprechpartner statt Ticketsystem.</p></article>
          <article class="value">{stones((0, 1, 2, 4, 7), ())}<h3>Ehrlich</h3><p>Feste Preise und klare Empfehlungen, auch wenn die mal „weniger“ lautet.</p></article>
          <article class="value">{stones((0, 1, 4, 7), (2,))}<h3>Modern</h3><p>Aktuelles Design und Technik nach heutigem Stand, auf kurze Ladezeiten ausgelegt.</p></article>
          <article class="value">{stones((0, 1, 2, 3, 4, 5, 6, 7), (8,))}<h3>Durchdacht</h3><p>Jedes Element hat einen Zweck: Ihre Besucher zu Kunden zu machen.</p></article>
        </div>
      </div>
    </section>

{closing('Lernen wir uns kennen.')}'''

page('ueber-uns', 'Über mich',
     'Tessaro ist die Webdesign-Agentur von Felix Docter in Bessenbach. Der Name kommt von tessera, dem lateinischen Wort für Mosaikstein.',
     UEBER, active='ueber-uns')


# ---------------- Kontakt ----------------
KONTAKT = hero('Kontakt', 'Erzählen Sie mir von Ihrem Projekt', 'Kostenloses Erstgespräch, unverbindlich und auf Augenhöhe. Ich melde mich werktags innerhalb von 24 Stunden.') + f'''

    <section class="section flush" aria-label="Anfrage">
      <div class="wrap contact">
        <div class="panel">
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
            <div class="btn-row form-actions"><button class="btn" id="c-submit" type="submit">Anfrage senden {I['arrow']}</button></div>
            <p class="form-msg" id="c-msg" role="status" aria-live="polite"></p>
          </form>
          <div class="form-success" id="contact-success" tabindex="-1" hidden>
            {stones((0, 1, 4, 7), (2,), cls='', label=None).replace('<svg ', '<svg width="56" height="56" ')}
            <h2>Vielen Dank für Ihre Anfrage.</h2>
            <p>Ich melde mich werktags innerhalb von 24 Stunden. Eine Eingangsbestätigung ist unterwegs in Ihr Postfach.</p>
          </div>
        </div>
        <div class="side">
          <div class="panel">
            <h2>Direkter Draht</h2>
            <ul class="contact-list">
              <li><span class="ic">{I['mail']}</span><span><small>E-Mail</small><a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a></span></li>
              <li><span class="ic">{I['phone']}</span><span><small>Telefon</small><a href="tel:+491605006190">+49 160 5006190</a></span></li>
              <li><span class="ic">{I['pin']}</span><span><small>Standort</small>Bessenbach</span></li>
            </ul>
          </div>
          <div class="panel">
            <h2>So geht es weiter</h2>
            <ol class="next-steps">
              <li><span><b>Ich melde mich</b><span>werktags innerhalb von 24 Stunden, und wir vereinbaren einen Termin.</span></span></li>
              <li><span><b>Erstgespräch</b><span>Wir klären Ziele, Umfang und Stil. Kostenlos und unverbindlich.</span></span></li>
              <li><span><b>Festes Angebot</b><span>Sie erhalten ein Angebot mit festem Preis und Zeitplan.</span></span></li>
            </ol>
          </div>
        </div>
      </div>
    </section>'''

page('kontakt', 'Kontakt: Erstgespräch anfragen',
     'Fragen Sie ein kostenloses, unverbindliches Erstgespräch an. Tessaro antwortet werktags innerhalb von 24 Stunden und schickt danach ein festes Angebot.',
     KONTAKT)
