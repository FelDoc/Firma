# Gemeinsamer Rahmen aller Tessaro-Seiten (nur zum Erzeugen der statischen HTML-Dateien).
import os
import re
from domain import url as site_url, KONTAKT

ROOT = os.environ.get('PROJEKT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(ROOT, 'tessaro')
CTA = 'Erstgespräch anfragen'
from bilder import make_pic
pic = make_pic(OUT)

# Strukturierte Daten (nur Startseite). Angaben wie im Impressum.
JSONLD = '''
  <script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Tessaro","slogan":"Websites, die wirken","description":"Webdesign-Agentur von Felix Docter in Bessenbach: Design, Entwicklung, SEO-Grundlagen, Hosting und Pflege aus einer Hand.","url":"https://tessaro-studio.de/","logo":"https://tessaro-studio.de/assets/icon-512.png","image":"https://tessaro-studio.de/assets/og-image.png","email":"felixdocter@icloud.com","telephone":"+49 160 5006190","founder":{"@type":"Person","name":"Felix Docter"},"address":{"@type":"PostalAddress","streetAddress":"Haidstraße 5","postalCode":"63856","addressLocality":"Bessenbach","addressCountry":"DE"},"areaServed":"DE","knowsLanguage":"de","priceRange":"ab 890 € netto"}</script>'''

I = {
 'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 'lock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
}

POS = [(0, 0), (11, 0), (22, 0), (0, 11), (11, 11), (22, 11), (0, 22), (11, 22), (22, 22)]


def stones(on=(), orange=(), cls='', label=None):
    """3×3-Steine als SVG. on/orange: Indizes 0–8; Rest grau."""
    parts = []
    for i, (x, y) in enumerate(POS):
        c = 'or' if i in orange else ('on' if i in on else 'st')
        parts.append(f'<rect class="{c}" x="{x}" y="{y}" width="8" height="8" rx="1.6"/>')
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 30 30" {aria}>' + ''.join(parts) + '</svg>'


LOGO = ('<svg class="logo-mark" viewBox="0 0 30 30" aria-hidden="true" focusable="false">'
        '<rect x="0" y="0" width="8" height="8" rx="1.6" fill="#3355FF"/><rect x="11" y="0" width="8" height="8" rx="1.6" fill="#3355FF"/>'
        '<rect x="22" y="0" width="8" height="8" rx="1.6" fill="#FF8A3D"/><rect class="st" x="0" y="11" width="8" height="8" rx="1.6" fill="#E2E6EE"/>'
        '<rect x="11" y="11" width="8" height="8" rx="1.6" fill="#3355FF"/><rect class="st" x="22" y="11" width="8" height="8" rx="1.6" fill="#E2E6EE"/>'
        '<rect class="st" x="0" y="22" width="8" height="8" rx="1.6" fill="#E2E6EE"/><rect x="11" y="22" width="8" height="8" rx="1.6" fill="#3355FF"/>'
        '<rect class="st" x="22" y="22" width="8" height="8" rx="1.6" fill="#E2E6EE"/></svg>')

THEME_BTN = '''<button class="icon-btn theme-toggle" type="button" data-mode-toggle aria-pressed="false" aria-label="Dunkles Design einschalten" title="Dunkles Design einschalten">
          <svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
          <svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
        </button>'''

NAV = [('leistungen/', 'Leistungen', 'leistungen'), ('pakete/', 'Pakete', 'pakete'), ('portfolio/', 'Stile', 'portfolio'), ('ueber-uns/', 'Über mich', 'ueber-uns')]

# Abschlusssatz je Seite: Fakten bleiben gleich (Erstgespräch kostenlos, Antwort werktags in 24 Stunden, festes Angebot)
CLOSING_TEXT = 'Das Erstgespräch ist kostenlos und unverbindlich. Ich antworte werktags innerhalb von 24 Stunden. Nach dem Gespräch erhalten Sie ein festes Angebot.'


def closing(title='Erzählen Sie mir von Ihrem Projekt.', img='buehne-hero', text=CLOSING_TEXT, pos='50% 50%'):
    """Abschluss jeder Seite mit seitenbezogener Überschrift und eigenem Bühnenbild.
    Das Foto steht ab 1024 px rechts neben dem Text und läuft nach links in die Bühne aus; Text liegt nie auf dem Foto.
    img=None: statt Foto liegen die neun Steine als Zeichnung im Licht. pos: Bildausschnitt (object-position)."""
    if img:
        media = '<div class="closing-media" aria-hidden="true" style="--pos:' + pos + '">' + pic(img, '', '(min-width: 1024px) 52vw, 100vw', 'closing-img') + '</div>'
        cls = 'closing'
    else:
        media = '<div class="closing-media closing-stones" aria-hidden="true">' + stones((0, 1, 4, 7), (2,), cls='cs-glyph') + '</div>'
        cls = 'closing closing--stones'
    return f'''    <section class="{cls}" aria-labelledby="closing-title">
      {media}
      <div class="wrap closing-grid">
        <h2 id="closing-title">{title}</h2>
        <div class="closing-side">
          <p>{text}</p>
          <a class="btn btn-lg" href="{{P}}kontakt/">{CTA} {I['arrow']}</a>
          <ul class="closing-meta">
            <li><a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a></li>
            <li><a href="tel:+491605006190">+49 160 5006190</a></li>
          </ul>
        </div>
      </div>
    </section>'''


CLOSING = closing()


# Deutsche Typografie im sichtbaren Text: geschützte Leerzeichen zwischen Zahl und Einheit, in Abkürzungen und vor §-Nummern.
# Wirkt nur auf Textknoten (nicht auf Attribute, Skripte, Styles) und nicht auf Rechtsseiten (deren Texte bleiben unverändert).
LEGAL_SLUGS = {'impressum', 'datenschutz', 'agb', 'cookies', 'barrierefreiheit'}
_NB = '\u00a0'
_TYPO = [
    (re.compile(r'(\d) (€|Euro|Stunden|Wochen|Woche|Monate|Monat|Minuten|Tage|Uhr|Unterseiten|Seiten|Jahre|px)\b|(\d) (€)'), lambda m: (m.group(1) or m.group(3)) + _NB + (m.group(2) or m.group(4))),
    (re.compile(r'\b(ca|Nr|Abs|Art)\. (?=\d)'), lambda m: m.group(1) + '.' + _NB),
    (re.compile(r'\b(z|d|u)\. ?(B|h|a)\.'), lambda m: m.group(1) + '.\u202f' + m.group(2) + '.'),
    (re.compile(r'(§§?) (?=\d)'), lambda m: m.group(1) + _NB),
    (re.compile(r'(?<=\d)-(?=\d+\s?(Uhr|Wochen|Tage|Stunden|€))'), lambda m: '–'),
    # Spannen wie „3–4 Wochen“ nicht am Strich umbrechen (Wortverbinder um den Bis-Strich)
    (re.compile(r'(?<=\d)–(?=\d)'), lambda m: '\u2060–\u2060'),
]


def typo(html):
    out, skip = [], False
    for part in re.split(r'(<[^>]+>)', html):
        if part.startswith('<'):
            low = part[:8].lower()
            if low.startswith('<script') or low.startswith('<style'):
                skip = True
            elif low.startswith('</scrip') or low.startswith('</style'):
                skip = False
            out.append(part)
        elif skip or not part.strip():
            out.append(part)
        else:
            for rx, fn in _TYPO:
                part = rx.sub(fn, part)
            out.append(part)
    return ''.join(out)


def page(slug, title, desc, main, active=None, extra_head='', body_start='', body_class='', extra_scripts=''):
    p = '' if slug == '' else '../'
    home = './' if slug == '' else '../'
    nav = '\n'.join(f'        <a href="{p}{h}"{" aria-current=\"page\"" if active == k else ""}>{t}</a>' for h, t, k in NAV)
    mnav = '\n'.join(f'      <a href="{p}{h}"{" aria-current=\"page\"" if active == k else ""}>{t}{I["arrow"].replace("<svg ", "<svg width=\"22\" height=\"22\" ")}</a>' for h, t, k in NAV)
    full_title = title if slug == '' else f'{title} · Tessaro'
    cur_cta = ' aria-current="page"' if slug == 'kontakt' else ''
    body_attr = f' class="{body_class}"' if body_class else ''
    canonical = site_url('tessaro', slug)
    og_image = site_url('tessaro') + 'assets/og-image.png'
    html = f'''<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{full_title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#F3F2EF" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#F3F2EF" media="(prefers-color-scheme: dark)">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="de_DE">
  <meta property="og:site_name" content="Tessaro">
  <meta property="og:title" content="{full_title}">
  <meta property="og:description" content="{desc}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
  <link rel="manifest" href="{p}manifest.webmanifest">
  <meta name="mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-title" content="Tessaro">
  <meta name="apple-mobile-web-app-status-bar-style" content="default">
  <link rel="preload" href="{p}assets/fonts/funnel-display-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{p}assets/fonts/funnel-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <style>@view-transition{{navigation:auto}}</style>
  <link rel="stylesheet" href="{p}assets/style.min.css">{extra_head}{JSONLD if slug == '' else ''}
  <script>document.documentElement.classList.add('js');(function(){{var t=null;try{{t=localStorage.getItem('tessaro-theme');}}catch(e){{}}if(!t){{var m=/(?:^|;)tessaro-theme=(dark|light)/.exec(window.name||'');if(m)t=m[1];}}document.documentElement.setAttribute('data-mode',t==='dark'?'dark':'light');}})();</script>
  <script src="{p}assets/main.min.js" defer></script>
  <script src="{p}assets/motion.min.js" defer></script>
</head>
<body{body_attr}>{body_start}
  <a class="skip" href="#inhalt">Zum Inhalt springen</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{home}" aria-label="Tessaro, zur Startseite">{LOGO}<span>tessaro</span></a>
      <nav class="nav" aria-label="Hauptnavigation">
{nav}
      </nav>
      <div class="header-actions">
        {THEME_BTN}
        <a class="btn btn-sm header-cta" href="{p}kontakt/"{cur_cta}><span class="cta-long">{CTA}</span><span class="cta-short">Erstgespräch</span></a>
        <button class="icon-btn menu-btn" id="menu-open" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Menü öffnen">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
        </button>
      </div>
    </div>
  </header>
  <div class="mobile-menu" id="mobile-menu" role="dialog" aria-modal="true" aria-label="Menü" hidden>
    <div class="mm-top">
      <a class="brand" href="{home}" aria-label="Tessaro, zur Startseite">{LOGO}<span>tessaro</span></a>
      <span class="mm-theme">{THEME_BTN}</span>
      <button class="icon-btn" id="menu-close" type="button" aria-label="Menü schließen">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>
      </button>
    </div>
    <nav aria-label="Hauptnavigation mobil">
{mnav}
    </nav>
    <a class="btn" href="{p}kontakt/">{CTA}</a>
    <div class="mm-legal"><a href="{p}impressum/">Impressum</a><a href="{p}datenschutz/">Datenschutz</a><a href="{p}agb/">AGB</a><a href="{p}cookies/">Cookies</a><a href="{p}barrierefreiheit/">Barrierefreiheit</a></div>
  </div>

  <main id="inhalt" tabindex="-1">
{(main if slug in LEGAL_SLUGS else typo(main)).replace('{P}', p)}
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-about">
          <a class="brand" href="{home}" aria-label="Tessaro, zur Startseite">{LOGO}<span>tessaro</span></a>
          <p class="slogan">Websites, die wirken</p>
          <p>Webdesign-Agentur von Felix Docter in Bessenbach. Design, Entwicklung, SEO, Hosting und Pflege aus einer Hand.</p>
        </div>
        <nav class="footer-col" aria-label="Tessaro">
          <h2>Tessaro</h2>
          <ul>
            <li><a href="{p}leistungen/">Leistungen</a></li>
            <li><a href="{p}pakete/">Pakete</a></li>
            <li><a href="{p}portfolio/">Stile</a></li>
            <li><a href="{p}ueber-uns/">Über mich</a></li>
          </ul>
        </nav>
        <div class="footer-col">
          <h2>Kontakt</h2>
          <ul>
            <li><a href="{p}kontakt/">{CTA}</a></li>
            <li><a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a></li>
            <li><a href="tel:+491605006190">+49 160 5006190</a></li>
          </ul>
        </div>
        <nav class="footer-col" aria-label="Rechtliches">
          <h2>Rechtliches</h2>
          <ul>
            <li><a href="{p}impressum/">Impressum</a></li>
            <li><a href="{p}datenschutz/">Datenschutz</a></li>
            <li><a href="{p}agb/">AGB</a></li>
            <li><a href="{p}cookies/">Cookies und Speicher</a></li>
            <li><a href="{p}barrierefreiheit/">Barrierefreiheit</a></li>
          </ul>
        </nav>
      </div>
      <div class="footer-bottom">
        <p>© <span id="year">2026</span> Tessaro · Felix Docter, Bessenbach</p>
        <p>Alle Preise netto zzgl. USt. · Angebot nur für Unternehmer (§&nbsp;14&nbsp;BGB)</p>
        <p><a href="{p}app/">Als App installieren</a></p>
      </div>
    </div>
  </footer>{extra_scripts}
</body>
</html>
'''
    d = OUT if slug == '' else os.path.join(OUT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w') as f:
        f.write(html.replace('felixdocter@icloud.com', KONTAKT['tessaro']))
