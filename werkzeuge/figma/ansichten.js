// Aktuelle Seitenansichten für die Figma-Seite „Aktueller Stand“ (PNG, höchstens 4096 px je Kante, wie Figma sie annimmt).
// Vorher: (cd nalvo && php -S 127.0.0.1:8803) und (cd tessaro && php -S 127.0.0.1:8804).
// Aufruf aus dem Projektordner: node werkzeuge/figma/ansichten.js  ->  vorschau-figma/<marke>-<seite>-<ansicht>.png
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const OUT = path.resolve(__dirname, '..', '..', 'vorschau-figma');
const SITES = { ruftakt: [8803, ['', 'leistungen/', 'ablauf/', 'sprechtest/', 'termin/']],
                tessaro: [8804, ['', 'leistungen/', 'pakete/', 'portfolio/', 'kontakt/']] };
const VIEWS = [['desktop', 1440, 900, false], ['desktop-dunkel', 1440, 900, true], ['handy', 390, 844, false]];
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch({ args: ['--no-proxy-server'] });
  for (const [marke, [port, seiten]] of Object.entries(SITES)) {
    for (const seite of seiten) {
      for (const [ansicht, w, h, dunkel] of VIEWS) {
        if (dunkel && seite !== '') continue;               // Dunkel nur für die Startseite
        const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, reducedMotion: 'reduce', colorScheme: dunkel ? 'dark' : 'light' });
        await ctx.addInitScript((d) => { try { localStorage.setItem('nalvo-theme', d); localStorage.setItem('tessaro-theme', d); sessionStorage.setItem('tessaro-intro', '1'); } catch (e) {} }, dunkel ? 'dark' : 'light');
        const p = await ctx.newPage();
        await p.goto(`http://127.0.0.1:${port}/${seite}`, { waitUntil: 'networkidle' });
        // träge Bilder und Eintrittsanimationen auslösen
        await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } window.scrollTo(0, 0); });
        await p.waitForTimeout(600);
        const name = `${marke}-${(seite.replace(/\//g, '') || 'start')}-${ansicht}`;
        const voll = await p.evaluate(() => document.documentElement.scrollHeight);
        // Figma nimmt höchstens 4096 px: lange Seiten in Abschnitte teilen
        const teile = Math.ceil(voll / 4000);
        for (let i = 0; i < teile; i++) {
          const y = i * 4000, hoehe = Math.min(4000, voll - y);
          await p.screenshot({ path: path.join(OUT, `${name}${teile > 1 ? '-' + (i + 1) : ''}.png`), fullPage: true, clip: { x: 0, y, width: w, height: hoehe } });
        }
        await ctx.close();
      }
    }
  }
  await b.close();
  console.log(fs.readdirSync(OUT).length + ' Bilder in ' + OUT);
})();
