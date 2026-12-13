const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const out = 'shots/call'; require('fs').mkdirSync(out, { recursive: true });
const p = await b.newPage({ viewport: { width: 1440, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
await p.goto('http://127.0.0.1:8803/leistungen/', { waitUntil: 'networkidle' });
await p.evaluate(() => document.getElementById('call-app').scrollIntoView({ block: 'start' })); await p.waitForTimeout(500);
const st = () => p.evaluate(() => [document.querySelector('#call-app .mail-list li [data-status-tag]').textContent, [...document.querySelectorAll('#cv-anna [data-step]')].filter(e => !e.hidden).length, (document.querySelector('#call-app .mv-typing') || {}).textContent || '-']);
console.log('Start:', await st()); await p.waitForTimeout(2600); console.log('nach 3 s:', await st()); await p.screenshot({ path: out + '/a-laeuft.png' });
await p.waitForTimeout(6000); console.log('nach 9 s:', await st());
await p.evaluate(() => window.scrollBy(0, -60)); await p.screenshot({ path: out + '/b-fertig.png' });
await p.click('#call-app .mail-filter[data-filter=rueckruf]'); console.log('Rückruf-Filter zeigt:', await p.evaluate(() => [...document.querySelectorAll('#call-app .mail-list li')].filter(l => !l.hidden).map(l => l.dataset.id).join(',')));
await p.click('#cv-jonas [data-approve]'); console.log('Nach Erledigt:', await p.evaluate(() => [...document.querySelectorAll('#call-app [data-count]')].map(c => c.dataset.count + '=' + c.textContent).join(' ')), '|', await p.textContent('#cv-jonas [data-reply-tag]'));
await p.click('#call-app .mail-filter[data-filter=alle]'); await p.click('#call-app li[data-id=miriam] .mail-item'); await p.screenshot({ path: out + '/c-miriam.png' });
// Postfach auf Startseite noch intakt?
await p.goto('http://127.0.0.1:8803/', { waitUntil: 'networkidle' }); await p.evaluate(() => document.getElementById('postfach').scrollIntoView()); await p.waitForTimeout(3600);
console.log('Postfach Startseite:', await p.evaluate(() => [document.querySelector('#mail-app .mail-list li [data-status-tag]').textContent, !document.querySelector('#mv-expose .mv-reply').hidden, !!document.querySelector('#mail-app .mv-typing')]));
await p.click('#mail-app .mail-filter[data-filter=review]'); await p.click('#mv-wasser [data-approve]'); console.log('Postfach Freigabe:', await p.textContent('#mv-wasser [data-reply-tag]'));
const m = await b.newPage({ viewport: { width: 390, height: 844 }, reducedMotion: 'reduce' });
await m.goto('http://127.0.0.1:8803/leistungen/#anrufe', { waitUntil: 'networkidle' }); await m.waitForTimeout(300);
await m.locator('#anrufe').screenshot({ path: out + '/d-handy.png' });
for (const w of [390, 320]) { await m.setViewportSize({ width: w, height: 800 }); await m.waitForTimeout(150); console.log(w, 'scrollWidth', await m.evaluate(() => document.documentElement.scrollWidth)); }
console.log('Fehler:', errs); await b.close(); })();
