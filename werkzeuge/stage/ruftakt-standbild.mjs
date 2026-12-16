// Rendert die Standbilder der Ruftakt-Hero-Szene (Rückfall ohne WebGL, bei reduzierter Bewegung und als LCP-Bild) aus
// nalvo/assets/stage.js – mit derselben Kamera wie die Szene (?still=wide|narrow), Zeitpunkt 16,6 s (Hörer gehoben, Notiz draußen),
// transparenter Grund. Ablage: Originale als PNG in werkzeuge/bilder-quelle/nalvo/, AVIF + WebP in nalvo/assets/img/.
// Aufruf (nach build-ruftakt.sh):  node werkzeuge/stage/ruftakt-standbild.mjs
// Braucht Playwright (Chromium) und Python 3 mit Pillow (AVIF/WebP).
import { createRequire } from 'node:module';
import { readFileSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { dirname, join, extname } from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const SRC = join(ROOT, 'werkzeuge', 'bilder-quelle', 'nalvo');
const OUT = join(ROOT, 'nalvo', 'assets', 'img');
const T = '16.6';
// Seitenverhältnisse wie VIEWS in ruftakt-stage-src.js; gerendert wird 1,5-fach und verkleinert
const JOBS = [
  { view: 'wide', name: 'ruftakt-szene', w: 2100, h: 3000, widths: [560, 900, 1400] },
  { view: 'narrow', name: 'ruftakt-szene-schmal', w: 2400, h: 1500, widths: [640, 1024, 1600] },
];
const TYPES = { '.js': 'text/javascript', '.woff2': 'font/woff2', '.html': 'text/html' };

const html = (w, h, mode) => `<!DOCTYPE html><html lang="de" data-mode="${mode}"><head><meta charset="utf-8"><style>
@font-face { font-family: "Archivo"; src: url("/nalvo/assets/fonts/archivo-latin-standard-normal.woff2") format("woff2"); font-weight: 100 900; font-stretch: 62% 125%; }
@font-face { font-family: "Geist Mono"; src: url("/nalvo/assets/fonts/geist-mono-latin-wght-normal.woff2") format("woff2"); font-weight: 100 900; }
html, body { margin: 0; background: transparent; }
.box { position: relative; width: ${w}px; height: ${h}px; }
canvas { display: block; width: 100%; height: 100%; }
</style></head><body><div class="box" data-phone3d><canvas></canvas></div>
<script type="module" src="/nalvo/assets/stage.js"></script></body></html>`;

const b = await chromium.launch({ args: ['--no-proxy-server', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const made = [];
for (const job of JOBS) for (const mode of ['light', 'dark']) {
  const p = await b.newPage({ viewport: { width: job.w, height: job.h }, deviceScaleFactor: 1 });
  p.on('pageerror', (e) => console.error('Fehler:', e.message));
  await p.route('http://standbild.test/**', (route) => {
    const u = new URL(route.request().url());
    if (u.pathname === '/') return route.fulfill({ contentType: 'text/html', body: html(job.w, job.h, mode) });
    const f = join(ROOT, decodeURIComponent(u.pathname));
    if (!f.startsWith(ROOT) || !existsSync(f)) return route.fulfill({ status: 404, body: '' });
    return route.fulfill({ contentType: TYPES[extname(f)] || 'application/octet-stream', body: readFileSync(f) });
  });
  await p.goto(`http://standbild.test/?still=${job.view}&t=${T}&gl=1&mode=${mode}`);
  await p.waitForFunction(() => window.__ruftaktReady, null, { timeout: 120000 });
  await p.waitForTimeout(500);
  const name = job.name + (mode === 'dark' ? '-dunkel' : '');
  const png = join(SRC, name + '.png');
  await p.locator('.box').screenshot({ path: png, omitBackground: true });
  made.push([png, name, job.widths.join(',')]);
  await p.close();
}
await b.close();

// Verkleinern und kodieren (AVIF + WebP, Alphakanal bleibt)
const py = `
import sys
from PIL import Image
png, name, widths, out = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(',')], sys.argv[4]
im = Image.open(png).convert('RGBA')
for w in widths:
    h = round(im.height * w / im.width)
    s = im.resize((w, h), Image.LANCZOS)
    s.save(f'{out}/{name}-{w}.webp', quality=82, method=6)
    s.save(f'{out}/{name}-{w}.avif', quality=60, speed=4)
`;
for (const [png, name, widths] of made) {
  execFileSync('python3', ['-I', '-c', py, png, name, widths, OUT], { stdio: 'inherit' });
  console.log('fertig:', name);
}
