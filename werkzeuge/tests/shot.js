// usage: node shot.js baseUrl outDir path1,path2 widths [theme]
const { chromium } = require('playwright');
(async () => {
  const [base, out, paths, widths, theme] = process.argv.slice(2);
  const fs = require('fs'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const report = [];
  for (const w of widths.split(',').map(Number)) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1, colorScheme: theme || 'light', reducedMotion: 'reduce' });
    const pg = await ctx.newPage();
    const errs = []; pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); pg.on('pageerror', e => errs.push(String(e)));
    for (const p of paths.split(',')) {
      await pg.goto(base + p, { waitUntil: 'networkidle' });
      await pg.waitForTimeout(300);
      const ov = await pg.evaluate(() => {
        const W = document.documentElement.clientWidth; const bad = [];
        document.querySelectorAll('body *').forEach(el => { const r = el.getBoundingClientRect(); if (r.width && (r.right > W + 1 || r.left < -1)) { const cs = getComputedStyle(el); if (cs.position !== 'fixed' && !el.closest('.hp') && !el.closest('[hidden]') && !el.closest('.closing-waves')) bad.push(el.tagName + '.' + el.className + ' ' + Math.round(r.left) + '-' + Math.round(r.right)); } });
        return { sw: document.documentElement.scrollWidth, W, bad: bad.slice(0, 5) };
      });
      const name = (p.replace(/\//g, '_') || 'home') + '-' + w + '.png';
      await pg.screenshot({ path: out + '/' + name, fullPage: true });
      report.push(`${w} ${p || '/'} sw=${ov.sw}/${ov.W} ${ov.bad.length ? 'OVERFLOW ' + ov.bad.join(' | ') : ''} ${errs.length ? 'ERR ' + errs.join(' | ') : ''}`);
      errs.length = 0;
    }
    await ctx.close();
  }
  await b.close();
  console.log(report.join('\n'));
})();
