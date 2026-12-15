// Kopiert die Website in den App-Ordner www/ und passt sie für die App an.
// Aufruf: node scripts/build-web.mjs            (für die Store-Version, Domain muss gesetzt sein)
//         node scripts/build-web.mjs --vorschau (zum Ausprobieren ohne Domain: Ruftakt im Demo-Modus,
//                                                Tessaro-Formular ohne Versand)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const cfg = JSON.parse(fs.readFileSync(path.join(root, 'app.config.json'), 'utf8'));
const preview = process.argv.includes('--vorschau');
const src = path.resolve(root, cfg.websiteFolder);
const out = path.join(root, 'www');

// Vorschau: Domain bewusst ignorieren (Ruftakt im Demo-Modus, Tessaro-Formular ohne Versand)
let website = preview ? '' : (cfg.website || '').trim();
if (website && !/^https:\/\/[^/]+/.test(website)) fail('"website" in app.config.json muss mit https:// beginnen, z. B. "https://www.ihre-domain.de/".');
if (website && !website.endsWith('/')) website += '/';
if (!website && !preview) fail('In app.config.json fehlt "website" (die Adresse der Live-Website mit HTTPS). Zum Ausprobieren ohne Domain: npm run build:vorschau');
if (!fs.existsSync(path.join(src, 'index.html'))) fail(`Website nicht gefunden: ${src}`);

// Diese Dateien gehören nur auf den Webserver, nicht in die App
const skip = (rel) =>
  rel === 'app' || rel.startsWith('app' + path.sep) ||
  rel === 'api' || rel.startsWith('api' + path.sep) ||
  rel === 'stats' || rel.startsWith('stats' + path.sep) ||
  /\.(php|md)$/.test(rel) || ['.htaccess', 'robots.txt', 'sitemap.xml', 'sw.js', 'manifest.webmanifest'].includes(rel) ||
  /^assets[\\/](screenshot-|og-image)/.test(rel);

fs.rmSync(out, { recursive: true, force: true });
copyDir(src, out, '');
fs.mkdirSync(path.join(out, 'assets'), { recursive: true });
fs.copyFileSync(path.join(root, 'native', 'app.css'), path.join(out, 'assets', 'app.css'));
fs.copyFileSync(path.join(root, 'native', 'native.js'), path.join(out, 'assets', 'native.js'));

let pages = 0;
for (const file of walk(out).filter((f) => f.endsWith('.html'))) {
  let html = fs.readFileSync(file, 'utf8');
  // Ordner-Links auf index.html zeigen lassen (der App-Server liefert keine Ordner-Startseiten)
  html = html.replace(/(<a\s[^>]*?href=")([^"]*)"/g, (m, pre, href) => {
    if (/^(https?:|mailto:|tel:|#|data:)/.test(href)) return m;
    let [p, hash = ''] = href.split('#');
    let [p2, query = ''] = p.split('?');
    if (p2 === '' ) return m;
    if (p2.endsWith('/')) p2 += 'index.html';
    return pre + p2 + (query ? '?' + query : '') + (hash ? '#' + hash : '') + '"';
  });
  // Installations-Hinweise der Web-App entfernen (die App ist schon installiert)
  html = html.replace(/\s*<li><a href="[^"]*app\/index\.html">Als App installieren<\/a><\/li>/g, '');
  html = html.replace(/<a href="[^"]*app\/index\.html">App<\/a>/g, '');
  html = html.replace(/ · <a href="[^"]*app\/index\.html">Als App installieren<\/a>/g, '');
  html = html.replace(/\s*<link rel="manifest"[^>]*>/, '');
  html = html.replace(/\s*<meta name="(mobile-web-app-capable|apple-mobile-web-app-[a-z-]+)"[^>]*>/g, '');
  // App-Stil und App-Skript einbinden
  html = html.replace(/(<link rel="stylesheet" href="((?:\.\.\/)*)assets\/style\.css">)/,
    (m, link, up) => `${link}\n  <link rel="stylesheet" href="${up}assets/app.css">\n  <script src="${up}assets/native.js" defer></script>`);
  // Formular von Tessaro an die Live-Website senden
  if (cfg.brand === 'tessaro') {
    html = html.replace(/action="(?:\.\.\/)*kontakt\.php"/, `action="${website ? website + 'kontakt.php' : '../kontakt.php'}"`);
  }
  fs.writeFileSync(file, html);
  pages++;
}

// Ruftakt: Terminbuchung über die Live-Website
if (cfg.brand === 'nalvo') {
  const conf = path.join(out, 'assets', 'config.js');
  let js = fs.readFileSync(conf, 'utf8');
  js = js.replace(/^(\s*)apiBase:\s*"[^"]*"/m, (m, ind) => `${ind}apiBase: "${website ? website + 'api/' : '../api/'}"`);
  js = js.replace(/^(\s*)demo:\s*(true|false)(\s*,?)\s*$/m, (m, ind, v, comma) => `${ind}demo: ${website ? 'false' : 'true'}${comma}`);
  fs.writeFileSync(conf, js);
}

console.log(`www/ erstellt: ${pages} Seiten aus ${path.relative(root, src)}` + (website ? `, Server: ${website}` : ' (Vorschau ohne Server)'));

function copyDir(from, to, rel) {
  fs.mkdirSync(to, { recursive: true });
  for (const entry of fs.readdirSync(from, { withFileTypes: true })) {
    const r = path.join(rel, entry.name);
    if (skip(r)) continue;
    const a = path.join(from, entry.name), b = path.join(to, entry.name);
    if (entry.isDirectory()) copyDir(a, b, r);
    else fs.copyFileSync(a, b);
  }
}
function walk(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const p = path.join(dir, e.name);
    return e.isDirectory() ? walk(p) : [p];
  });
}
function fail(msg) { console.error('Fehler: ' + msg); process.exit(1); }
