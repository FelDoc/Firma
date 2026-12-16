const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const out = [];
  // 1) Ruftakt live booking
  { const p = await b.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(String(e)));
    await p.goto('http://127.0.0.1:8805/', { waitUntil: 'networkidle' }); await p.evaluate(() => navigator.serviceWorker.ready); await p.goto('http://127.0.0.1:8805/termin/', { waitUntil: 'networkidle' }); out.push('SW aktiv: ' + await p.evaluate(() => !!navigator.serviceWorker.controller)); await p.waitForTimeout(3300);
    out.push('Ruftakt: Demo-Hinweis sichtbar (live)? ' + await p.locator('text=Die Termine sind Beispiele').isVisible().catch(()=>false));
    const btn = p.locator('.slot:not([disabled])').first(); const key = await btn.getAttribute('data-key'); await btn.click();
    out.push('Ruftakt: Zusammenfassung: ' + (await p.textContent('#b-summary')).trim());
    await p.click('#b-submit'); out.push('Ruftakt: Leer absenden -> ' + (await p.textContent('#b-msg')) + ' | ' + await p.textContent('#b-name-error'));
    await p.fill('#b-name','Test Käufer'); await p.fill('#b-email','kaeufer@example.com'); await p.check('#b-business'); await p.check('#b-consent');
    await p.click('#b-submit'); await p.waitForTimeout(1500);
    out.push('Ruftakt: Nach Buchung -> ' + (await p.textContent('#b-done-title')).trim() + ' | ' + (await p.textContent('#b-done-when')).trim());
    await p.reload({ waitUntil: 'networkidle' }); await p.waitForTimeout(500); await p.click(`.daybtn[data-day="${key.split('_')[0]}"]`);
    out.push('Ruftakt: Slot ' + key + ' nach Reload belegt: ' + await p.locator(`[data-key="${key}"]`).isDisabled());
    const r = await p.evaluate(async (k) => { const res = await fetch('../api/book.php',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({slot:k,name:'Zweiter',email:'z@example.com',consent:true,business:true,website:'',elapsed:5000,topic:'Erstgespräch'})}); return res.status + ' ' + await res.text(); }, key);
    out.push('Ruftakt: Doppelbuchung -> ' + r); out.push('Ruftakt JS-Fehler: ' + errs.length); await p.close(); }
  // 2) Ruftakt demo mode
  { const p = await b.newPage(); await p.goto('http://127.0.0.1:8803/termin/', { waitUntil: 'networkidle' }); await p.waitForTimeout(800);
    out.push('Ruftakt Demo: Hinweis sichtbar ' + await p.locator('text=Die Termine sind Beispiele').isVisible() + ', freie Slots ' + await p.locator('.slot:not([disabled])').count()); await p.close(); }
  // 3) Tessaro contact
  { const p = await b.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(String(e)));
    await p.goto('http://127.0.0.1:8804/kontakt/?paket=business', { waitUntil: 'networkidle' });
    out.push('Tessaro: Paket vorausgewählt: ' + await p.inputValue('#c-package'));
    await p.click('#c-submit'); out.push('Tessaro: Leer -> ' + await p.textContent('#c-msg') + ' | ' + await p.textContent('#c-company-error'));
    await p.fill('#c-name','Erika Test'); await p.fill('#c-company','Test GmbH'); await p.fill('#c-email','erika@example.com'); await p.fill('#c-message','Wir brauchen eine neue Website mit Terminbuchung.'); await p.check('#c-business'); await p.check('#c-consent');
    await p.waitForTimeout(3100); await p.click('#c-submit'); await p.waitForTimeout(1500);
    out.push('Tessaro: Erfolg sichtbar ' + await p.locator('#contact-success').isVisible() + ', Formular versteckt ' + !(await p.locator('#contact-form').isVisible()));
    out.push('Tessaro JS-Fehler: ' + errs.length); await p.close(); }
  // 4) Theme + menu (Wartezeiten: Hell/Dunkel per View Transition, Menü blendet in 180 ms aus)
  for (const base of ['http://127.0.0.1:8803/','http://127.0.0.1:8804/']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
    await p.goto(base, { waitUntil: 'networkidle' });
    await p.click('[data-mode-toggle]'); await p.waitForTimeout(500); const t1 = await p.evaluate(()=>document.documentElement.getAttribute('data-mode'));
    await p.reload(); const t2 = await p.evaluate(()=>document.documentElement.getAttribute('data-mode'));
    await p.click('#menu-open'); const vis = await p.locator('#mobile-menu').isVisible(); const exp = await p.getAttribute('#menu-open','aria-expanded');
    await p.keyboard.press('Escape'); await p.waitForTimeout(400); const closed = !(await p.locator('#mobile-menu').isVisible());
    await p.keyboard.press('Tab'); await p.reload(); await p.keyboard.press('Tab'); const first = await p.evaluate(()=>document.activeElement.textContent.trim());
    out.push(base + ' Theme ' + t1 + '/' + t2 + ', Menü offen ' + vis + ' expanded=' + exp + ', Esc schließt ' + closed + ', erster Tab: ' + first);
    await ctx.close(); }
  await b.close(); console.log(out.join('\n'));
})();
