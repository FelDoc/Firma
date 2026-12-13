const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
for (const [name, base] of [['nalvo','http://127.0.0.1:8811/'],['tessaro','http://127.0.0.1:8812/']]) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });
  await ctx.addInitScript(() => {
    window.__calls = [];
    const rec = (n) => (a) => { window.__calls.push(n + ' ' + JSON.stringify(a || {})); return Promise.resolve(); };
    window.Capacitor = { getPlatform: () => 'ios', Plugins: { StatusBar: { setStyle: rec('StatusBar.setStyle') }, SplashScreen: { hide: rec('SplashScreen.hide') }, App: { addListener: rec('App.addListener'), exitApp: rec('exit') } } };
  });
  const p = await ctx.newPage(); const bad = []; const errs = [];
  p.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url()); });
  p.on('pageerror', e => errs.push(String(e)));
  const seen = new Set(), queue = [base + 'index.html'];
  while (queue.length) { const u = queue.shift(); if (seen.has(u)) continue; seen.add(u);
    await p.goto(u, { waitUntil: 'networkidle' });
    const links = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map(a => a.href).filter(h => h.startsWith(location.origin)));
    for (const l of links) { const x = l.split('#')[0].split('?')[0]; if (!seen.has(x) && x.endsWith('.html')) queue.push(x); if (!x.endsWith('.html') && !x.match(/\.(png|svg|txt)$/)) bad.push('Link ohne index.html: ' + l + ' auf ' + u); }
  }
  await p.goto(base + 'index.html', { waitUntil: 'networkidle' });
  const before = await p.evaluate(() => window.__calls.slice());
  await p.click('[data-mode-toggle]'); await p.waitForTimeout(100);
  const after = await p.evaluate(() => window.__calls.slice(-1)[0]);
  const native = await p.evaluate(() => [document.documentElement.className, getComputedStyle(document.querySelector('.site-header')).paddingTop, !!document.querySelector('a[href*="app/"]'), !!document.querySelector('link[rel=manifest]'), navigator.serviceWorker.controller]);
  console.log(`== ${name}: ${seen.size} Seiten, Fehler-Antworten/Links: ${bad.length ? '\n  ' + [...new Set(bad)].join('\n  ') : 'keine'}, JS-Fehler: ${errs.length ? errs : 0}`);
  console.log('  Start-Aufrufe:', before.join(' | '));
  console.log('  Nach Dunkel-Schalter:', after);
  console.log('  Klassen:', native[0], '| App-Links:', native[2], '| Manifest:', native[3], '| Service Worker:', native[4]);
  await ctx.close(); }
await b.close(); })();
