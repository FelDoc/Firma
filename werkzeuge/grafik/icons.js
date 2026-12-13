// App-Symbole und Screenshots fürs Installationsfenster der Web-App (PWA).
// Aufruf aus dem Projektordner: node werkzeuge/grafik/icons.js            (Symbole und Screenshots)
//                               node werkzeuge/grafik/icons.js --nur-screenshots
// Für die Screenshots müssen nalvo/ auf 127.0.0.1:8803 und tessaro/ auf 127.0.0.1:8804 laufen (php -S).
const { chromium } = require('playwright');
const path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const A = (site, file) => path.join(ROOT, site, 'assets', file);
const nurScreenshots = process.argv.includes('--nur-screenshots');
const N = (pad, r) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="${r}" fill="#0F2A44"/><g transform="translate(32 32) scale(${1 - pad}) translate(-32 -32)"><path d="M10 34 L21 24 L32 34 V47 H10 Z" fill="#14B8A6"/><path d="M38.5 26.6 A7 7 0 0 1 38.5 37.4" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round"/><path d="M43 21.3 A14 14 0 0 1 43 42.7" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round" opacity=".7"/><path d="M47.5 15.9 A21 21 0 0 1 47.5 48.1" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round" opacity=".4"/></g></svg>`;
const stones = `<rect x="0" y="0" width="8" height="8" rx="1.6" fill="#3355FF"/><rect x="11" y="0" width="8" height="8" rx="1.6" fill="#3355FF"/><rect x="22" y="0" width="8" height="8" rx="1.6" fill="#FF8A3D"/><rect x="0" y="11" width="8" height="8" rx="1.6" fill="#2A3757"/><rect x="11" y="11" width="8" height="8" rx="1.6" fill="#3355FF"/><rect x="22" y="11" width="8" height="8" rx="1.6" fill="#2A3757"/><rect x="0" y="22" width="8" height="8" rx="1.6" fill="#2A3757"/><rect x="11" y="22" width="8" height="8" rx="1.6" fill="#3355FF"/><rect x="22" y="22" width="8" height="8" rx="1.6" fill="#2A3757"/>`;
const T = (m, r) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-m} ${-m} ${30 + 2 * m} ${30 + 2 * m}" width="100%" height="100%"><rect x="${-m}" y="${-m}" width="${30 + 2 * m}" height="${30 + 2 * m}" rx="${r}" fill="#0F172A"/>${stones}</svg>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const shot = async (svg, size, out) => { await p.setViewportSize({ width: size, height: size }); await p.setContent(`<body style="margin:0;background:transparent">${svg}</body>`); await p.screenshot({ path: out, omitBackground: true }); };
  if (!nurScreenshots) {
  for (const s of [192, 512]) {
    await shot(N(0, 14), s, A('nalvo', `icon-${s}.png`));
    await shot(T(7, 8), s, A('tessaro', `icon-${s}.png`));
  }
  // maskable: vollflächig, Motiv in der inneren 80-%-Zone
  await shot(N(0.28, 0), 512, A('nalvo', 'icon-maskable-512.png'));
  await shot(T(13, 0), 512, A('tessaro', 'icon-maskable-512.png'));
  }
  // Screenshots fürs Installationsfenster
  for (const [site, port] of [['nalvo', 8803], ['tessaro', 8804]]) {
    const c1 = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, reducedMotion: 'reduce' });
    const q = await c1.newPage(); await q.addInitScript(() => { try { sessionStorage.setItem('tessaro-intro', '1'); } catch (e) {} }); await q.goto(`http://127.0.0.1:${port}/`, { waitUntil: 'networkidle' }); await q.waitForTimeout(400);
    await q.screenshot({ path: A(site, 'screenshot-narrow.png') }); await c1.close();
    const c2 = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
    const w = await c2.newPage(); await w.addInitScript(() => { try { sessionStorage.setItem('tessaro-intro', '1'); } catch (e) {} }); await w.goto(`http://127.0.0.1:${port}/`, { waitUntil: 'networkidle' }); await w.waitForTimeout(400);
    await w.screenshot({ path: A(site, 'screenshot-wide.png') }); await c2.close();
  }
  await b.close();
})();
