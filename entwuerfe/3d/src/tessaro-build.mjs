// Baut entwuerfe/3d/tessaro-t1.html und tessaro-t2.html (alles inline: CSS, Schriften, gebündeltes three.js).
// Aufruf: NODE_MODULES=<node_modules mit three 0.187 und esbuild> node entwuerfe/3d/src/tessaro-build.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { gzipSync } from 'node:zlib';

const here = dirname(fileURLToPath(import.meta.url));
const nm = process.env.NODE_MODULES;
if (!nm) { console.error('NODE_MODULES fehlt'); process.exit(1); }
const require = createRequire(join(nm, 'x.js'));
const esbuild = require('esbuild');
const fonts = join(here, '../../../tessaro/assets/fonts');
const b64 = f => 'data:font/woff2;base64,' + readFileSync(join(fonts, f)).toString('base64');

const css = esbuild.transformSync(
  readFileSync(join(here, 'tessaro-page.css'), 'utf8')
    .replace('{{FONT_DISPLAY}}', b64('funnel-display-latin-wght-normal.woff2'))
    .replace('{{FONT_SANS}}', b64('funnel-sans-latin-wght-normal.woff2')),
  { loader: 'css', minify: true }).code;
const tpl = readFileSync(join(here, 'tessaro-page.html'), 'utf8');

const pages = [
  { id: 't1', title: 'Tessaro – Entwurf T1 „Baukasten“', toggle: 'Zwischen Logo und Website wechseln',
    desc: 'Entwurf der Hero-Szene: Steine fallen auf die Kartonplatte und bauen sich zur Website-Maquette um.' },
  { id: 't2', title: 'Tessaro – Entwurf T2 „Bühne mit Licht“', toggle: 'Bauplan zeichnen',
    desc: 'Entwurf der Hero-Szene: Steine schweben im Lichtkegel, der orange Stein zeichnet den Bauplan.' },
];
for (const p of pages.filter(q => !process.env.ONLY || q.id === process.env.ONLY)) {
  const r = esbuild.buildSync({
    entryPoints: [join(here, `tessaro-${p.id}.js`)], bundle: true, minify: true, format: 'iife', write: false,
    target: ['es2020'], legalComments: 'none', nodePaths: [nm],
  });
  const js = r.outputFiles[0].text.replace(/<\/script/gi, '<\\/script');
  const html = tpl
    .replace('{{TITLE}}', p.title).replace('{{DESC}}', p.desc).replace('{{DRAFT}}', p.id).replace('{{TOGGLE}}', p.toggle)
    .replace('{{CSS}}', () => css).replace('{{JS}}', () => '/* three.js 0.187 (MIT, © 2010–2025 three.js authors) */' + js);
  const out = join(here, `../tessaro-${p.id}.html`);
  writeFileSync(out, html);
  console.log(`tessaro-${p.id}.html  ${(html.length / 1024).toFixed(0)} KB, gzip ${(gzipSync(html).length / 1024).toFixed(0)} KB`);
}
