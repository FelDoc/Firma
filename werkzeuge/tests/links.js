const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage(); const bad = []; let n = 0;
for (const base of ['http://127.0.0.1:8803/', 'http://127.0.0.1:8804/']) {
  const seen = new Set(), queue = [base];
  while (queue.length) { const u = queue.shift(); if (seen.has(u)) continue; seen.add(u);
    const r = await p.goto(u, { waitUntil: 'domcontentloaded' }); if (r.status() !== 200) { bad.push(u + ' ' + r.status()); continue; }
    const links = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map(a => ({ h: a.getAttribute('href'), abs: a.href })));
    const ids = await p.evaluate(() => [...document.querySelectorAll('[id]')].map(e => e.id));
    for (const { h, abs } of links) { n++;
      if (h === '#' || h === '') { bad.push(u + ' leerer Link'); continue; }
      if (/^(mailto|tel):/.test(h)) continue;
      if (!abs.startsWith(base)) { bad.push(u + ' extern: ' + h); continue; }
      const [path, hash] = abs.split('#');
      if (path === u.split('#')[0] && hash && !ids.includes(hash)) bad.push(u + ' Anker fehlt: #' + hash);
      if (hash && path !== u.split('#')[0]) { const r2 = await (await b.newPage()); await r2.goto(path); const ok = await r2.evaluate(h => !!document.getElementById(h), hash); if (!ok) bad.push(u + ' Anker fehlt: ' + h); await r2.close(); }
      if (!seen.has(path) && !path.match(/\.(png|svg|php|woff2|txt)$/)) queue.push(path);
      if (path.match(/\.(png|svg|txt)$/)) { const rr = await p.request.get(path); if (rr.status() !== 200) bad.push(u + ' ' + h + ' ' + rr.status()); }
    }
    // assets in head
    const assets = await p.evaluate(() => [...document.querySelectorAll('link[href],script[src],meta[property="og:image"]')].map(e => new URL(e.getAttribute('href') || e.getAttribute('src') || e.getAttribute('content'), location.href).href));
    const live = { 'http://127.0.0.1:8803/': 'https://ruftakt.de/', 'http://127.0.0.1:8804/': 'https://tessaro-studio.de/' }[base];
    const canon = await p.evaluate(() => document.querySelector('link[rel=canonical]')?.getAttribute('href'));
    if (canon !== u.split(/[#?]/)[0].replace(base, live)) bad.push(u + ' canonical falsch: ' + canon);
    for (let a of assets) { a = a.replace(live, base); const rr = await p.request.get(a); if (rr.status() !== 200) bad.push(u + ' Asset ' + a + ' ' + rr.status()); }
  }
  console.log(base, 'Seiten:', seen.size);
}
console.log('Links geprüft:', n); console.log(bad.length ? bad.join('\n') : 'Keine Fehler'); await b.close(); })();
