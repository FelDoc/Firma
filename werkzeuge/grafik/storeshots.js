// Store-Screenshots für App Store (iPhone 6,9": 1320 × 2868) und Google Play (1080 × 2160) aus den App-Paketen.
// Vorher in apps/nalvo-app und apps/tessaro-app "npm run build:vorschau" ausführen und die www-Ordner ausliefern:
//   (cd apps/nalvo-app/www && php -S 127.0.0.1:8811) und (cd apps/tessaro-app/www && php -S 127.0.0.1:8812)
// Aufruf aus dem Projektordner: node werkzeuge/grafik/storeshots.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');

// [Dateiname, Seite, Ausschnitt (Pixel von oben oder Selektor, der unter die Kopfzeile gescrollt wird), Aktion vor der Aufnahme]
const SETS = {
  nalvo: { base: 'http://127.0.0.1:8811/', pages: [
    ['1-start', 'index.html', 0],
    ['2-anrufe', 'leistungen/index.html', '#call-app'],
    ['3-sprechtest', 'sprechtest/index.html', 0],
    ['4-termin', 'termin/index.html', '.book-step', async (p) => {
      // einen freien Termin wählen: zeigt den gewählten Zustand und die Leiste "Weiter zu Ihren Angaben"
      await p.locator('.slot:not([disabled])').nth(1).click();
    }],
    ['5-postfach', 'index.html', '#mail-app'],
  ] },
  tessaro: { base: 'http://127.0.0.1:8812/', pages: [
    ['1-start', 'index.html', 0],
    ['2-stile', 'index.html', '#stile'],
    ['3-pakete', 'pakete/index.html', '.pcard.featured'],
    ['4-kontakt', 'kontakt/index.html', '#contact-form'],
  ] },
};

(async () => {
  const b = await chromium.launch({ args: ['--no-proxy-server'] });
  for (const [site, s] of Object.entries(SETS)) {
    for (const [dir, w, h, dsf] of [['ios-6.9', 440, 956, 3], ['android', 360, 720, 3]]) {
      const out = path.join(ROOT, 'apps', 'store', site, dir);
      fs.mkdirSync(out, { recursive: true });
      const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dsf, reducedMotion: 'reduce', hasTouch: true });
      await ctx.addInitScript(() => { window.Capacitor = { getPlatform: () => 'ios', Plugins: {} }; });
      const p = await ctx.newPage();
      const errs = [];
      p.on('pageerror', (e) => errs.push(String(e)));
      for (const [name, page, scroll, action] of s.pages) {
        await p.goto(s.base + page, { waitUntil: 'networkidle' });
        await p.addStyleTag({ content: '#demo-note{display:none!important}' });
        await p.waitForTimeout(400);
        if (typeof scroll === 'number') await p.evaluate((y) => window.scrollTo(0, y), scroll);
        else await p.evaluate((sel) => { const el = document.querySelector(sel); const hh = document.querySelector('.site-header').offsetHeight; window.scrollTo(0, el.getBoundingClientRect().top + scrollY - hh - 16); }, scroll);
        await p.waitForTimeout(300);
        if (action) { await action(p); await p.waitForTimeout(400); }
        await p.screenshot({ path: path.join(out, name + '.png') });
      }
      console.log(`${site}/${dir}: ${s.pages.length} Bilder${errs.length ? ', Fehler: ' + errs.join(' | ') : ''}`);
      await ctx.close();
    }
  }
  // Play-Store-Grafik 1024 × 500 aus dem Vorschaubild der Website
  const p = await b.newPage({ viewport: { width: 1024, height: 500 } });
  for (const site of ['nalvo', 'tessaro']) {
    const img = 'data:image/png;base64,' + fs.readFileSync(path.join(ROOT, site, 'assets', 'og-image.png')).toString('base64');
    await p.setContent(`<body style="margin:0;width:1024px;height:500px;overflow:hidden;background:url(${img}) center/cover"></body>`);
    await p.screenshot({ path: path.join(ROOT, 'apps', 'store', site, 'play-feature-graphic.png') });
  }
  await b.close();
})();
