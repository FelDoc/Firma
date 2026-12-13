# Erzeugt sitemap.xml und robots.txt für beide Websites aus den vorhandenen Seiten.
import os
from domain import DOMAIN, url

ROOT = os.environ.get('PROJEKT_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

for site in DOMAIN:
    out = os.path.join(ROOT, site)
    slugs = sorted(d for d in os.listdir(out) if os.path.isfile(os.path.join(out, d, 'index.html')) and d not in ('api',))
    entries = [url(site)] + [url(site, s) for s in slugs]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += ''.join(f'  <url><loc>{u}</loc></url>\n' for u in entries) + '</urlset>\n'
    with open(os.path.join(out, 'sitemap.xml'), 'w') as f:
        f.write(xml)
    with open(os.path.join(out, 'robots.txt'), 'w') as f:
        f.write(f'User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /stats/\n\nSitemap: {DOMAIN[site]}sitemap.xml\n')
