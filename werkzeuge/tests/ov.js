const { chromium } = require('playwright');
(async () => { const [base, paths, w] = process.argv.slice(2); const b = await chromium.launch();
const p = await (await b.newContext({ viewport: { width: +w, height: 800 }, reducedMotion: 'reduce' })).newPage();
for (const path of paths.split(',')) { await p.goto(base + path, { waitUntil: 'networkidle' });
 const r = await p.evaluate(() => { const W = document.documentElement.clientWidth; const out = [];
  document.querySelectorAll('body *').forEach(el => { const r = el.getBoundingClientRect(); if (r.width && r.right > W + 1 && !el.closest('.hp,[hidden]')) { const kids=[...el.children].some(c=>c.getBoundingClientRect().right>W+1); if(!kids) out.push(el.tagName + '.' + el.className + ' [' + (el.textContent||'').trim().slice(0,60) + '] ' + Math.round(r.right)); } });
  return out.slice(0, 8); });
 console.log(w, path, r.join('\n   ')); }
await b.close(); })();
