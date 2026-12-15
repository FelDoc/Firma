"""Baut die öffentliche Vorab-Version beider Websites für GitHub Pages nach pages-build/:
  pages-build/index.html   -> schlichte Einstiegsseite mit Links auf beide Websites (noindex)
  pages-build/robots.txt   -> Disallow: /
  pages-build/nalvo/, pages-build/tessaro/ -> statische Kopien der Websites

In der Kopie:
  - keine PHP-Dateien, kein api/, kein stats/, keine .htaccess, LIESMICH.md, sitemap.xml, robots.txt, sw.js
  - jede HTML-Seite: <meta name="robots" content="noindex, nofollow">, <meta name="stats" content="off">
    (wie in vorschau-bauen.py; main.js zählt dann nichts), canonical und og:url bleiben auf den echten Domains
  - assets/pages-hinweis.js wird eingebunden: verhindert die Anmeldung des Service Workers (der Cache würde
    die oft wechselnde Vorab-Version veraltet zeigen) und fängt Formulare ab, die sonst an eine PHP-Datei senden
  - Formulare mit PHP-Ziel: action="#", Senden-Knopf ohne JavaScript gesperrt, sichtbarer Hinweis über dem Knopf
  - Ruftakt: assets/config.js wird auf demo: true gezwungen (Beispieltermine, keine Buchung)
  - Blöcke zwischen <!-- pages-only:start --> und <!-- pages-only:end --> werden sichtbar (hidden entfernt),
    z. B. der Absatz zu GitHub Pages in der Datenschutzerklärung

Das Skript arbeitet generisch über alle Dateien und muss nach Design-Änderungen nicht angepasst werden.
Aufruf aus dem Projektordner: python3 werkzeuge/pages-bauen.py"""
import html, os, re, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'pages-build')
SITES = ['nalvo', 'tessaro']
TELEFON = '+49 160 5006190'

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'werkzeuge', 'generator'))
from domain import KONTAKT  # noqa: E402

IGNORE = shutil.ignore_patterns('api', 'stats', 'kontakt-daten', '.htaccess', 'LIESMICH.md', 'sitemap.xml', 'robots.txt',
                                '*.php', 'sw.js', '.DS_Store', '__pycache__')

HINWEIS_JS = r'''/* Nur in der Vorab-Version auf GitHub Pages (erzeugt von werkzeuge/pages-bauen.py). */
(function () {
  // Kein Service Worker in der Vorab-Version: Anmeldung abschalten, ältere Anmeldungen entfernen
  try {
    if ('serviceWorker' in navigator) {
      var sw = navigator.serviceWorker;
      sw.register = function () { return Promise.reject(new Error('In der Vorab-Version abgeschaltet')); };
      if (sw.getRegistrations) sw.getRegistrations().then(function (rs) { rs.forEach(function (r) { r.unregister(); }); }).catch(function () {});
    }
  } catch (e) {}
  var TEXT = __TEXT__;
  // Formulare, die auf der echten Website an eine PHP-Datei senden, senden hier nicht
  document.addEventListener('submit', function (ev) {
    var form = ev.target;
    if (!form || !form.hasAttribute || !form.hasAttribute('data-pages-vorschau')) return;
    ev.preventDefault();
    ev.stopImmediatePropagation();
    var box = form.querySelector('[role="status"], [aria-live]') || form.querySelector('.pages-hinweis');
    if (box) {
      box.textContent = TEXT;
      box.hidden = false;
      if (box.classList) box.classList.add('error');
    }
    // Der feste Hinweis über dem Knopf weicht der Meldung, damit der Text nicht doppelt dasteht
    var fest = form.querySelector('.pages-hinweis');
    if (fest && fest !== box) fest.hidden = true;
  }, true);
  document.addEventListener('DOMContentLoaded', function () {
    var forms = document.querySelectorAll('form[data-pages-vorschau]');
    for (var i = 0; i < forms.length; i++) {
      var btns = forms[i].querySelectorAll('[data-pages-gesperrt]');
      for (var j = 0; j < btns.length; j++) { btns[j].disabled = false; btns[j].removeAttribute('data-pages-gesperrt'); }
    }
  });
})();
'''

INDEX_HTML = '''<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>Vorab-Version: Ruftakt und Tessaro</title>
  <style>
    body { font: 17px/1.6 system-ui, -apple-system, "Segoe UI", sans-serif; margin: 0; padding: 12vh 24px; color: #1b1f24; background: #f6f6f3; }
    main { max-width: 34rem; margin: 0 auto; }
    h1 { font-size: 1.6rem; line-height: 1.25; margin: 0 0 .75rem; }
    ul { list-style: none; padding: 0; margin: 1.5rem 0; }
    li { margin: .6rem 0; }
    a { color: #0b4f8a; font-weight: 600; }
    p { color: #4a5058; }
    @media (prefers-color-scheme: dark) { body { background: #15181c; color: #eef0f2; } a { color: #8cc4ff; } p { color: #b4bac2; } }
  </style>
</head>
<body>
  <main>
    <h1>Vorab-Version zweier Websites</h1>
    <p>Diese Seiten sind eine Vorschau vor dem Umzug auf die eigenen Domains. Formulare senden hier nicht, die Terminbuchung zeigt Beispieltermine.</p>
    <ul>
      <li><a href="nalvo/">Ruftakt – KI-Telefonie für Immobilienmakler</a></li>
      <li><a href="tessaro/">Tessaro – Websites für Unternehmen</a></li>
    </ul>
    <p>Impressum: <a href="nalvo/impressum/">Ruftakt</a> · <a href="tessaro/impressum/">Tessaro</a></p>
  </main>
</body>
</html>
'''


def rel_asset(html_path, site_root):
    return os.path.relpath(os.path.join(site_root, 'assets', 'pages-hinweis.js'), os.path.dirname(html_path)).replace(os.sep, '/')


def patch_form(m, hinweis_html):
    form = m.group(0)
    start = re.match(r'<form\b[^>]*>', form)
    tag = start.group(0)
    if not re.search(r'action="[^"]*\.php', tag):
        return form
    tag2 = re.sub(r'action="[^"]*"', 'action="#"', tag)
    tag2 = tag2[:-1] + ' data-pages-vorschau>'
    form = tag2 + form[len(tag):]
    # Senden-Knopf ohne JavaScript sperren (pages-hinweis.js gibt ihn wieder frei)
    form = re.sub(r'<button\b([^>]*\btype="submit"[^>]*)>', lambda b: '<button' + b.group(1) + ' disabled data-pages-gesperrt>', form)
    # Sichtbaren Hinweis über dem Senden-Knopf einfügen (vor dessen umgebendem Element, falls vorhanden)
    pos = form.find('type="submit"')
    if pos < 0:
        return form.replace('</form>', hinweis_html + '</form>')
    btn = form.rfind('<button', 0, pos)
    div = form.rfind('<div', 0, btn)
    close = form.rfind('</', 0, btn)
    at = div if (div > len(tag2) and div > close and form.count('<div', div, btn) == 1) else btn
    return form[:at] + hinweis_html + form[at:]


def process_html(path, site, site_root):
    s = open(path, encoding='utf-8').read()
    # robots: vorhandenes Meta ersetzen, sonst einfügen
    robots = '<meta name="robots" content="noindex, nofollow">'
    if re.search(r'<meta\s+name="robots"[^>]*>', s):
        s = re.sub(r'<meta\s+name="robots"[^>]*>', robots, s)
    else:
        s = s.replace('</title>', '</title>\n  ' + robots, 1)
    # Statistik aus (wie vorschau-bauen.py)
    if not re.search(r'<meta\s+name="stats"', s):
        s = s.replace('</title>', '</title>\n  <meta name="stats" content="off">', 1)
    # Hinweis-Skript vor allen anderen Skripten laden (nicht defer, damit es vor main.js greift)
    s = s.replace('</title>', '</title>\n  <script src="' + rel_asset(path, site_root) + '"></script>', 1)
    # Nur-Pages-Blöcke sichtbar machen
    s = re.sub(r'(<!-- pages-only:start.*?-->)(.*?)(<!-- pages-only:end -->)',
               lambda m: m.group(1) + re.sub(r'(<[a-z][^>]*?)\s+hidden(?=[\s>])', r'\1', m.group(2)) + m.group(3), s, flags=re.S)
    # Formulare mit PHP-Ziel
    hinweis = ('<p class="form-msg pages-hinweis" style="margin:0 0 1rem">' + html.escape(hinweis_text(site)) + '</p>')
    s = re.sub(r'<form\b.*?</form>', lambda m: patch_form(m, hinweis), s, flags=re.S)
    open(path, 'w', encoding='utf-8').write(s)


def hinweis_text(site):
    return ('Dies ist eine Vorschau. Das Formular sendet hier nicht. Bitte schreiben Sie an '
            + KONTAKT[site] + ' oder rufen Sie an: ' + TELEFON)


def build_site(site):
    src, dst = os.path.join(ROOT, site), os.path.join(OUT, site)
    shutil.copytree(src, dst, ignore=IGNORE)
    os.makedirs(os.path.join(dst, 'assets'), exist_ok=True)
    js = HINWEIS_JS.replace('__TEXT__', '"' + hinweis_text(site).replace('\\', '\\\\').replace('"', '\\"') + '"')
    open(os.path.join(dst, 'assets', 'pages-hinweis.js'), 'w', encoding='utf-8').write(js)
    n = 0
    for d, _, files in os.walk(dst):
        for f in files:
            if f.endswith('.html'):
                process_html(os.path.join(d, f), site, dst)
                n += 1
    cfg = os.path.join(dst, 'assets', 'config.js')
    if os.path.exists(cfg):
        c = open(cfg, encoding='utf-8').read()
        c2 = re.sub(r'\bdemo\s*:\s*(true|false)', 'demo: true', c)
        if c2 != c:
            open(cfg, 'w', encoding='utf-8').write(c2)
        if 'demo: true' not in c2:
            sys.exit('Fehler: ' + cfg + ' enthält keinen Schalter demo')
    print(f'pages-build/{site}: {n} HTML-Seiten')


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    for site in SITES:
        build_site(site)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(INDEX_HTML)
    open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8').write('User-agent: *\nDisallow: /\n')
    open(os.path.join(OUT, '.nojekyll'), 'w').close()
    # Kontrolle: nichts Serverseitiges in der Kopie
    for d, dirs, files in os.walk(OUT):
        for f in files:
            if f.endswith('.php') or f == '.htaccess':
                sys.exit('Fehler: ' + os.path.join(d, f) + ' gehört nicht in pages-build')
    print('pages-build erstellt')


if __name__ == '__main__':
    main()
