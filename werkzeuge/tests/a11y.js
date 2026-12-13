// Barrierefreiheit: axe-core (WCAG 2.2 AA + Best Practices) auf allen Seiten beider Websites, 1440/390 px, hell/dunkel.
// Vorbereitung (außerhalb des Projekts, z. B. im Arbeitsordner): npm i axe-core@4  und  AXE=/pfad/zu/node_modules/axe-core/axe.min.js
// Websites ausliefern: nalvo auf 127.0.0.1:8803, tessaro auf 127.0.0.1:8804 (php -S). Aufruf: AXE=... node werkzeuge/tests/a11y.js
// Ergebnis am 12.12.2026: keine Verstöße auf allen 23 Seiten.
const { chromium } = require('playwright');
const fs = require('fs');
const AXE = fs.readFileSync(process.env.AXE || require.resolve('axe-core/axe.min.js'), 'utf8');
const SITES = { nalvo: ['http://127.0.0.1:8803/', ['', 'leistungen/', 'ablauf/', 'sprechtest/', 'termin/', 'impressum/', 'datenschutz/', 'agb/', 'cookies/', 'barrierefreiheit/', 'app/']],
  tessaro: ['http://127.0.0.1:8804/', ['', 'leistungen/', 'pakete/', 'portfolio/', 'ueber-uns/', 'kontakt/', 'impressum/', 'datenschutz/', 'agb/', 'cookies/', 'barrierefreiheit/', 'app/']] };
(async () => { const b = await chromium.launch(); const all = {};
  for (const [site, [base, pages]] of Object.entries(SITES)) {
    for (const [w, mode] of [[1440, 'light'], [1440, 'dark'], [390, 'light'], [390, 'dark']]) {
      const ctx = await b.newContext({ viewport: { width: w, height: 900 }, reducedMotion: 'reduce' });
      await ctx.addInitScript(([s, m]) => { localStorage.setItem(s + '-theme', m); sessionStorage.setItem('tessaro-intro', '1'); }, [site, mode]);
      const p = await ctx.newPage();
      for (const pg of pages) {
        await p.goto(base + pg, { waitUntil: 'networkidle' }); await p.waitForTimeout(250);
        await p.addScriptTag({ content: AXE });
        const r = await p.evaluate(async () => { const res = await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] } });
          return res.violations.map(v => ({ id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.slice(0, 4).map(n => n.target.join(' ') + ' | ' + (n.failureSummary || '').split('\n').slice(1, 2).join(' ').slice(0, 140)) , count: v.nodes.length })); });
        for (const v of r) { const k = `${site} ${v.id}`; (all[k] = all[k] || { help: v.help, impact: v.impact, where: new Set(), ex: v.nodes }).where.add(`${pg || '/'}@${w}${mode[0]}`); }
      }
      await ctx.close();
    }
  }
  for (const [k, v] of Object.entries(all)) console.log(`\n## ${k} [${v.impact}] ${v.help}\n  wo: ${[...v.where].slice(0, 10).join(', ')}${v.where.size > 10 ? ' …(' + v.where.size + ')' : ''}\n  ${v.ex.join('\n  ')}`);
  if (!Object.keys(all).length) console.log('Keine Verstöße.');
  await b.close(); })();
