const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
for (const [site, base] of [['nalvo','http://127.0.0.1:8803/'],['tessaro','http://127.0.0.1:8804/']]) {
  const ctx = await b.newContext(); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto(base, { waitUntil: 'networkidle' });
  await p.evaluate(() => navigator.serviceWorker.ready); await p.reload({ waitUntil: 'networkidle' });
  const controlled = await p.evaluate(() => !!navigator.serviceWorker.controller);
  const cdp = await ctx.newCDPSession(p);
  const inst = await cdp.send('Page.getInstallabilityErrors');
  const man = await cdp.send('Page.getAppManifest');
  const cached = await p.evaluate(async () => { const ks = await caches.keys(); const c = await caches.open(ks[0]); return ks[0] + ': ' + (await c.keys()).length; });
  await ctx.setOffline(true);
  const off = [];
  for (const path of (site === 'nalvo' ? ['leistungen/', 'sprechtest/', 'app/', 'impressum/'] : ['pakete/', 'portfolio/', 'kontakt/?paket=start', 'app/'])) {
    try { await p.goto(base + path, { waitUntil: 'load' }); off.push(path + ' → ' + (await p.title()).slice(0, 40)); } catch (e) { off.push(path + ' FEHLER ' + e.message.split('\n')[0]); }
  }
  await ctx.setOffline(false);
  console.log(`== ${site}\nSW steuert Seite: ${controlled}\nInstallierbar: ${inst.installabilityErrors.length ? JSON.stringify(inst.installabilityErrors) : 'ja'}\nManifest-Fehler: ${man.errors.length ? JSON.stringify(man.errors) : 'keine'}\nCache ${cached}\nOffline:\n  ${off.join('\n  ')}\nJS-Fehler: ${errs.length}`);
  await ctx.close(); }
await b.close(); })();
