# Erzeugt <picture>-Elemente aus assets/img/<name>-<breite>.avif/.webp (beide Websites)
import os


def make_pic(OUT):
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
    return pic
