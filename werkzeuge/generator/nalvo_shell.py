# Gemeinsamer Rahmen aller Nalvo-Seiten (nur zum Erzeugen der statischen HTML-Dateien).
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

# Strukturierte Daten (nur Startseite). Angaben wie im Impressum.
JSONLD = '''
  <script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Nalvo","description":"KI-Telefonie und E-Mail-Automatisierung für Immobilienmakler und Dienstleister.","url":"https://nalvo.de/","logo":"https://nalvo.de/assets/icon-512.png","image":"https://nalvo.de/assets/og-image.png","email":"felixdocter@icloud.com","telephone":"+49 160 5006190","founder":{"@type":"Person","name":"Felix Docter"},"address":{"@type":"PostalAddress","streetAddress":"Haidstraße 5","postalCode":"63856","addressLocality":"Bessenbach","addressCountry":"DE"},"areaServed":"DE","knowsLanguage":"de"}</script>'''

NAV = [('leistungen/', 'Leistungen', 'leistungen'), ('ablauf/', 'Ablauf', 'ablauf'), ('sprechtest/', 'Sprechtest', 'sprechtest'), ('#fragen', 'Fragen', 'fragen')]


def pic(name, alt='', sizes='100vw', cls='', eager=False, mobile=None, mq='(max-width: 720px)'):
    """<picture> aus assets/img/<name>-<breite>.avif/.webp. Feste Maße aus der größten Datei.
    mobile: optional anderes Motiv (Hochformat) für schmale Bildschirme."""
    import glob, re
    imgdir = os.path.join(OUT, 'assets', 'img')
    def sets(n):
        out = {}
        for ext in ('avif', 'webp'):
            fs = []
            for f in glob.glob(os.path.join(imgdir, n + '-*.' + ext)):
                m = re.match(re.escape(n) + r'-(\d+)\.' + ext + '$', os.path.basename(f))
                if m: fs.append((int(m.group(1)), os.path.basename(f)))
            out[ext] = sorted(fs)
        return out
    def dims(n, s):
        if not s['webp']: return (1600, 1000)
        try:
            from PIL import Image
            with Image.open(os.path.join(imgdir, s['webp'][-1][1])) as im: return im.size
        except Exception: return (1600, 1000)
    s = sets(name)
    if not s['webp']:
        return f'<div class="img-missing {cls}" data-img="{name}" role="img" aria-label="{alt}"></div>' if alt else f'<div class="img-missing {cls}" data-img="{name}" aria-hidden="true"></div>'
    w, h = dims(name, s)
    srcset = lambda l: ', '.join(f'{{P}}assets/img/{f} {wd}w' for wd, f in l)
    src = []
    if mobile:
        ms = sets(mobile)
        if ms['webp']:
            if ms['avif']: src.append(f'<source media="{mq}" type="image/avif" srcset="{srcset(ms["avif"])}" sizes="100vw">')
            src.append(f'<source media="{mq}" type="image/webp" srcset="{srcset(ms["webp"])}" sizes="100vw">')
    if s['avif']: src.append(f'<source type="image/avif" srcset="{srcset(s["avif"])}" sizes="{sizes}">')
    src.append(f'<source type="image/webp" srcset="{srcset(s["webp"])}" sizes="{sizes}">')
    mid = s['webp'][min(1, len(s['webp']) - 1)][1]
    load = 'fetchpriority="high" loading="eager" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    alt_attr = alt.replace('"', '&quot;')
    return f'<picture class="{cls}">' + ''.join(src) + f'<img src="{{P}}assets/img/{mid}" alt="{alt_attr}" width="{w}" height="{h}" {load}></picture>'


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
    full_title = title if slug == '' else f'{title} · Nalvo'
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
  <meta property="og:site_name" content="Nalvo">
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
  <meta name="apple-mobile-web-app-title" content="Nalvo">
  <meta name="apple-mobile-web-app-status-bar-style" content="default">
  <link rel="preload" href="{p}assets/fonts/archivo-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{p}assets/fonts/geist-mono-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <script>document.documentElement.classList.add('js');(function(){{var t=null;try{{t=localStorage.getItem('nalvo-theme');}}catch(e){{}}if(!t){{var m=/(?:^|;)nalvo-theme=(dark|light)/.exec(window.name||'');if(m)t=m[1];}}if(t==='dark'||t==='light')document.documentElement.setAttribute('data-mode',t);}})();</script>
  <link rel="stylesheet" href="{p}assets/style.css">{extra_head}{JSONLD if slug == '' else ''}
  <script src="{p}assets/main.js" defer></script>
  <script src="{p}assets/vendor/lenis.min.js" defer></script>
  <script src="{p}assets/vendor/gsap.min.js" defer></script>
  <script src="{p}assets/vendor/ScrollTrigger.min.js" defer></script>
  <script src="{p}assets/motion.js" defer></script>
</head>
<body{body_attr}>
  <a class="skip" href="#inhalt">Zum Inhalt springen</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{home}" aria-label="Nalvo, zur Startseite">{LOGO}<span>nalvo</span></a>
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
      <a class="brand" href="{home}" aria-label="Nalvo, zur Startseite">{LOGO}<span>nalvo</span></a>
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
          <a class="brand" href="{home}" aria-label="Nalvo, zur Startseite">{LOGO}<span>nalvo</span></a>
          <p>KI-Telefonie und E-Mail-Automatisierung für Immobilienmakler und Dienstleister.</p>
        </div>
        <nav class="footer-col" aria-label="Nalvo">
          <h2>Nalvo</h2>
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
            <li><a href="tel:+491605006190">+49 160 5006190</a></li>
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
        <p>© <span id="year">2026</span> Nalvo · Felix Docter, Bessenbach</p>
        <p>Angebot ausschließlich für Unternehmer (§ 14 BGB)</p>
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
        f.write(html.replace('felixdocter@icloud.com', KONTAKT['nalvo']))
