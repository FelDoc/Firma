"""Erzeugt werkzeuge/figma/aktualisieren.js aus den CSS-Tokens beider Websites.

Das Skript wird mit dem Figma-Konnektor (use_figma) in der Datei uZRZZAjIWWbFd1bRjuKnSI ausgeführt.
Es benennt Nalvo -> Ruftakt um (Variablensammlung, Textstile, Komponenten, Rahmen, Texte auf der
Komponentenseite), setzt alle Farbvariablen `farbe/<name>` und `farbe-dunkel/<name>` auf die Werte aus
`*/assets/style.css` (hell = :root, dunkel = :root[data-mode="dark"]) und markiert die Seite
„Entwürfe Phase B“ als Archiv. Aufruf: python3 werkzeuge/figma/skript-bauen.py
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def block(css, sel):
    m = re.search(re.escape(sel) + r'\s*\{(.*?)\n\}', css, re.S)
    return m.group(1) if m else ''

def farben(text):
    out = {}
    for name, val in re.findall(r'--([a-z0-9-]+):\s*([^;]+);', text):
        val = val.strip()
        m = re.fullmatch(r'#([0-9A-Fa-f]{6})', val)
        if m:
            h = m.group(1); out[name] = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)] + [1]
            continue
        m = re.fullmatch(r'rgba\((\d+),\s*(\d+),\s*(\d+),\s*([.\d]+)\)', val)
        if m:
            out[name] = [int(m.group(i)) / 255 for i in (1, 2, 3)] + [float(m.group(4))]
    return out

tokens = {}
for marke, ordner in (('Ruftakt', 'nalvo'), ('Tessaro', 'tessaro')):
    css = open(os.path.join(ROOT, ordner, 'assets', 'style.css')).read()
    hell = farben(block(css, ':root'))
    dunkel = dict(hell); dunkel.update(farben(block(css, ':root[data-mode="dark"]')))
    tokens[marke] = {'farbe': hell, 'farbe-dunkel': dunkel}

js = open(os.path.join(ROOT, 'werkzeuge', 'figma', 'aktualisieren.vorlage.js')).read()
js = js.replace('/*TOKENS*/null', json.dumps(tokens, separators=(',', ':')))
open(os.path.join(ROOT, 'werkzeuge', 'figma', 'aktualisieren.js'), 'w').write(js)
print('aktualisieren.js erzeugt,', len(js), 'Zeichen')
