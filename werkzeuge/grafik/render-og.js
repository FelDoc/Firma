// Rendert die OG-Bilder beider Websites aus nalvo.html und tessaro.html (Pfade relativ zum Projekt).
const { chromium } = require('playwright');
const path = require('path');
const root = path.resolve(__dirname, '..', '..');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
for (const site of ['nalvo', 'tessaro']) {
  await p.goto('file://' + path.join(__dirname, site + '.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: path.join(root, site, 'assets', 'og-image.png') }); }
await b.close(); })();
