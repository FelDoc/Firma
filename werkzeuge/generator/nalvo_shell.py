# Gemeinsamer Rahmen aller Ruftakt-Seiten (nur zum Erzeugen der statischen HTML-Dateien).
import os
from domain import url as site_url, KONTAKT

ROOT = os.environ.get('PROJEKT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(ROOT, 'nalvo')

I = {
 'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10" opacity=".25"/><path d="m7.5 12.5 3 3 6-6.5"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
 'forward': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 3h6v6M21 3l-7 7"/><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 'db': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14c0 1.7 4 3 9 3s9-1.3 9-3V5"/><path d="M3 12c0 1.7 4 3 9 3s9-1.3 9-3"/></svg>',
 'cal': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
 'shield': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
 'info': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/></svg>',
 'search': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>',
 'note': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></svg>',
 'user': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
}

LOGO = '''<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect width="64" height="64" rx="16" fill="#0F2A44"/><path d="M10 34 L21 24 L32 34 V47 H10 Z" fill="#14B8A6"/><path d="M38.5 26.6 A7 7 0 0 1 38.5 37.4" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round"/><path d="M43 21.3 A14 14 0 0 1 43 42.7" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round" opacity=".7"/><path d="M47.5 15.9 A21 21 0 0 1 47.5 48.1" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round" opacity=".4"/></svg>'''

THEME_BTN = '''<button class="icon-btn theme-toggle" type="button" data-mode-toggle aria-pressed="false" aria-label="Dunkles Design einschalten" title="Dunkles Design einschalten">
        <svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
        <svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
      </button>'''

CTA = 'Beratungstermin buchen'

# Titel „Seite · Ruftakt“ und Beschreibung (120–160 Zeichen) der App-Seite
META_APP = ('Als App installieren',
            'Ruftakt als App auf dem Home-Bildschirm von iPhone, iPad und Android installieren: Schritt für Schritt erklärt, Leistungen und Rechtstexte auch offline.')

# Strukturierte Daten (nur Startseite). Angaben wie im Impressum.
JSONLD = '''
  <script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Ruftakt","description":"KI-Telefonie und E-Mail-Automatisierung für Immobilienmakler und Dienstleister.","url":"https://ruftakt.de/","logo":"https://ruftakt.de/assets/icon-512.png","image":"https://ruftakt.de/assets/og-image.png","email":"felixdocter@icloud.com","telephone":"+49 160 5006190","founder":{"@type":"Person","name":"Felix Docter"},"address":{"@type":"PostalAddress","streetAddress":"Haidstraße 5","postalCode":"63856","addressLocality":"Bessenbach","addressCountry":"DE"},"areaServed":"DE","knowsLanguage":"de"}</script>'''

NAV = [('leistungen/', 'Leistungen', 'leistungen'), ('ablauf/', 'Ablauf', 'ablauf'), ('sprechtest/', 'Sprechtest', 'sprechtest'), ('#fragen', 'Fragen', 'fragen')]


from bilder import make_pic
pic = make_pic(OUT)

import re
# Kurze Vorsilben mit Bindestrich („KI-Assistent“, „E-Mail“, „3-Zimmer“) dürfen nicht am Zeilenende stehen bleiben:
# im Fließtext (nicht in Attributen, Skripten, Titeln, Auswahllisten oder SVG) als nicht umbrechender Block setzen.
# Rechtsseiten bleiben unberührt.
_LEGAL = {'impressum', 'datenschutz', 'agb', 'cookies', 'barrierefreiheit'}
_HY = re.compile(r'(?<![\w\-])((?:[A-ZÄÖÜ0-9]{1,3}-)+[A-Za-zÄÖÜäöüß]+)')
_SKIP = ('script', 'style', 'title', 'textarea', 'option', 'svg', 'head')

def keep_hyphens(html):
    out, skip = [], []
    for part in re.split(r'(<[^>]*>)', html):
        if part.startswith('<'):
            m = re.match(r'<(/?)([a-zA-Z][\w-]*)', part)
            if m and m.group(2).lower() in _SKIP:
                if m.group(1): 
                    if skip: skip.pop()
                elif not part.endswith('/>'): skip.append(m.group(2).lower())
            out.append(part)
        elif skip or not part.strip():
            out.append(part)
        else:
            part = typo(part)
            out.append(_HY.sub(r'<span class="nowrap">\1</span>', part) if '-' in part else part)
    return ''.join(out)


# Deutsche Typografie im sichtbaren Text: Zahl und Einheit, Paragraf, Artikel, Abkürzungen und Telefonnummern
# brechen nicht um (geschütztes Leerzeichen, in Abkürzungen schmal). Nur Textknoten, Rechtsseiten bleiben unberührt.
_TYPO = [
    (re.compile(r'\b([zdu])\. ?([BhaÄ])\.'), r'\1.&#8239;\2.'),
    (re.compile(r'(§|\bArt\.|\bAbs\.|\bNr\.|\bca\.) (\d)'), r'\1&nbsp;\2'),
    (re.compile(r'(\d) (Uhr|min|Min\.|Minuten|Sekunden|Tage?n?|m²|Quadratmeter|Zeichen|€|%|BGB|DSGVO|DDG)(?![\w-])'), r'\1&nbsp;\2'),
    (re.compile(r'(\+49) (\d+) (\d+)'), r'\1&nbsp;\2&nbsp;\3'),
    (re.compile(r'(\d)\s?[-–]\s?(\d+(?:&nbsp;| )Uhr)'), r'\1–\2'),
    (re.compile(r'(?<=\S) - (?=\S)'), ' – '),
    (re.compile(r'\.\.\.'), '…'),
]

def typo(text):
    for rx, rep in _TYPO:
        text = rx.sub(rep, text)
    return text

def page(slug, title, desc, main, active=None, extra_head='', extra_scripts='', body_class=''):
    """slug: '' für Startseite, sonst Ordnername."""
    p = '' if slug == '' else '../'
    home = './' if slug == '' else '../'
    def href(h):
        if h.startswith('#'):
            return h if slug == '' else '../' + h
        return p + h
    nav = '\n'.join(
        f'        <a href="{href(h)}"{" aria-current=\"page\"" if active == k else ""}>{t}</a>' for h, t, k in NAV)
    mnav = '\n'.join(f'        <a href="{href(h)}">{t}</a>' for h, t, k in NAV)
    # Die App-Seite kommt aus dem gemeinsamen Generator app_pages.py; Titel und Beschreibung hier im Ruftakt-Schema
    if slug == 'app':
        title, desc = META_APP
    full_title = f'{title} · Ruftakt'
    cur_cta = ' aria-current="page"' if slug == 'termin' else ''
    body_attr = f' class="{body_class}"' if body_class else ''
    canonical = site_url('nalvo', slug)
    og_image = site_url('nalvo') + 'assets/og-image.png'
    html = f'''<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{full_title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#F3F4F1" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0A1A2B" media="(prefers-color-scheme: dark)">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="de_DE">
  <meta property="og:site_name" content="Ruftakt">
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
  <meta name="apple-mobile-web-app-title" content="Ruftakt">
  <meta name="apple-mobile-web-app-status-bar-style" content="default">
  <link rel="preload" href="{p}assets/fonts/archivo-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{p}assets/fonts/geist-mono-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <style>@view-transition{{navigation:auto}}</style>
  <link rel="stylesheet" href="{p}assets/style.min.css">{extra_head}{JSONLD if slug == '' else ''}
  <script>document.documentElement.classList.add('js');(function(){{var t=null;try{{t=localStorage.getItem('nalvo-theme');}}catch(e){{}}if(!t){{var m=/(?:^|;)nalvo-theme=(dark|light)/.exec(window.name||'');if(m)t=m[1];}}document.documentElement.setAttribute('data-mode',t==='dark'?'dark':'light');}})();</script>
  <script src="{p}assets/main.min.js" defer></script>
  <script src="{p}assets/motion.min.js" defer></script>
</head>
<body{body_attr}>
  <a class="skip" href="#inhalt">Zum Inhalt springen</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{home}" aria-label="Ruftakt, zur Startseite">{LOGO}<span>ruftakt</span></a>
      <nav class="nav" aria-label="Hauptnavigation">
{nav}
      </nav>
      <div class="header-actions">
        {THEME_BTN}
        <a class="btn small header-cta" href="{p}termin/"{cur_cta}><span class="cta-long">{CTA}</span><span class="cta-short">Termin</span></a>
        <button class="icon-btn menu-btn" id="menu-open" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Menü öffnen">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
        </button>
      </div>
    </div>
  </header>
  <div class="mobile-menu" id="mobile-menu" role="dialog" aria-modal="true" aria-label="Menü" hidden>
    <div class="mm-top">
      <a class="brand" href="{home}" aria-label="Ruftakt, zur Startseite">{LOGO}<span>ruftakt</span></a>
      <span class="mm-theme">{THEME_BTN}</span>
      <button class="icon-btn" id="menu-close" type="button" aria-label="Menü schließen">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>
      </button>
    </div>
    <nav aria-label="Hauptnavigation mobil">
{mnav}
    </nav>
    <a class="btn" href="{p}termin/">{CTA}</a>
    <div class="mm-legal"><a href="{p}impressum/">Impressum</a><a href="{p}datenschutz/">Datenschutz</a><a href="{p}agb/">AGB</a><a href="{p}cookies/">Cookies</a><a href="{p}barrierefreiheit/">Barrierefreiheit</a><a href="{p}app/">App</a></div>
  </div>

  <main id="inhalt" tabindex="-1">
{main.replace('{P}', p).replace('{HOME}', home)}
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-about">
          <a class="brand" href="{home}" aria-label="Ruftakt, zur Startseite">{LOGO}<span>ruftakt</span></a>
          <p>KI-Telefonie und E-Mail-Automatisierung für Immobilienmakler und Dienstleister.</p>
        </div>
        <nav class="footer-col" aria-label="Ruftakt">
          <h2>Ruftakt</h2>
          <ul>
            <li><a href="{p}leistungen/">Leistungen</a></li>
            <li><a href="{p}ablauf/">Ablauf</a></li>
            <li><a href="{p}sprechtest/">Sprechtest</a></li>
            <li><a href="{href('#fragen')}">Fragen</a></li>
          </ul>
        </nav>
        <div class="footer-col">
          <h2>Kontakt</h2>
          <ul>
            <li><a href="{p}termin/">{CTA}</a></li>
            <li><a href="tel:+491605006190">+49&nbsp;160&nbsp;5006190</a></li>
            <li><a href="mailto:felixdocter@icloud.com">felixdocter@icloud.com</a></li>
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
        <p>© <span id="year">2026</span> Ruftakt · Felix Docter, Bessenbach</p>
        <p>Angebot ausschließlich für Unternehmer (§&nbsp;14&nbsp;BGB)</p>
        <p><a href="{p}app/">Als App installieren</a></p>
      </div>
    </div>
  </footer>{extra_scripts}
</body>
</html>
'''
    d = OUT if slug == '' else os.path.join(OUT, slug)
    os.makedirs(d, exist_ok=True)
    if slug not in _LEGAL:
        html = keep_hyphens(html)
    with open(os.path.join(d, 'index.html'), 'w') as f:
        f.write(html.replace('felixdocter@icloud.com', KONTAKT['nalvo']))
