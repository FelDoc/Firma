// Baut die Ruftakt-Hero-Entwürfe R1–R3 zu eigenständigen HTML-Dateien (Bundle und Schriften inline).
// Aufruf: NODE_MODULES=<node_modules mit three 0.187 und esbuild> node entwuerfe/3d/src/build-ruftakt.mjs [r1 r2 r3]
import { readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { gzipSync } from 'node:zlib';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const nm = process.env.NODE_MODULES;
if (!nm) { console.error('NODE_MODULES fehlt'); process.exit(1); }
const require = createRequire(join(nm, 'x.js'));
const esbuild = require('esbuild');
const fonts = join(here, 'fonts'); // Teilmengen der Archivo/Geist Mono aus nalvo/assets/fonts (OFL, Lizenz liegt bei)
const dataUrl = (f) => 'data:font/woff2;base64,' + readFileSync(join(fonts, f)).toString('base64');

const all = {
  r1: { title: 'R1 Schallbögen', label: 'R1 „Schallbögen“' },
  r2: { title: 'R2 Grundriss', label: 'R2 „Grundriss“' },
  r3: { title: 'R3 Telefon', label: 'R3 „Telefon“' },
};
const which = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(all);
const shell = readFileSync(join(here, 'ruftakt-shell.html'), 'utf8');
const archivo = dataUrl('archivo-subset.woff2');
const mono = dataUrl('geist-mono-subset.woff2');

for (const id of which) {
  const res = await esbuild.build({
    entryPoints: [join(here, `ruftakt-${id}.js`)], bundle: true, minify: true, format: 'iife', write: false,
    nodePaths: [nm], target: 'es2020', legalComments: 'none', logLevel: 'warning',
  });
  let js = res.outputFiles[0].text.replace(/<\/script/gi, '<\\/script');
  const html = shell
    .replace('{{TITLE}}', () => all[id].title).replace('{{LABEL}}', () => all[id].label)
    .replace('{{FONT_ARCHIVO}}', () => archivo).replace('{{FONT_MONO}}', () => mono)
    .replace('{{SCRIPT}}', () => '/*! three.js r187, MIT-Lizenz, (c) 2010-2026 three.js authors */\n' + js);
  const out = join(here, '..', `ruftakt-${id}.html`);
  writeFileSync(out, html);
  console.log(`${id}: ${(html.length / 1024).toFixed(0)} KB, gzip ${(gzipSync(html, { level: 9 }).length / 1024).toFixed(1)} KB`);
}
