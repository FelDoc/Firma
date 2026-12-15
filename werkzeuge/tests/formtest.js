// Formulare im echten Modus inkl. Pflicht-Häkchen „als Unternehmer“ und Statistik-Schalter.
// Vorbereitung: Kopie von nalvo/ mit demo: false in assets/config.js auf 127.0.0.1:8805 (php -d sendmail_path=.../fakesendmail.sh -S),
// tessaro/ auf 127.0.0.1:8804 mit demselben sendmail_path. Danach werkzeuge/tests/mails.log aus dem Projekt entfernen.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:390,height:844} }); const errs=[]; p.on('pageerror',e=>errs.push(String(e)));
// Ruftakt live
await p.goto('http://127.0.0.1:8805/termin/', { waitUntil:'networkidle' }); await p.waitForTimeout(3300);
await p.locator('.slot:not([disabled])').first().click();
await p.fill('#b-name','Test Firma'); await p.fill('#b-email','firma@example.com'); await p.check('#b-consent');
await p.click('#b-submit'); await p.waitForTimeout(300);
console.log('Ruftakt ohne Häkchen:', (await p.textContent('#b-business-error')).trim(), '| Fokus', await p.evaluate(()=>document.activeElement.id));
await p.check('#b-business'); await p.click('#b-submit'); await p.waitForSelector('#b-done:not([hidden])',{timeout:5000});
console.log('Ruftakt mit Häkchen:', (await p.textContent('#b-done-title')).trim());
const r = await p.evaluate(async () => { const res = await fetch('../api/book.php',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({slot:'2026-12-15_09:00',name:'Ohne',email:'o@example.com',consent:true,website:'',elapsed:5000,topic:'Erstgespräch'})}); return res.status + ' ' + await res.text(); });
console.log('Ruftakt API ohne business:', r);
// Tessaro
await p.goto('http://127.0.0.1:8804/kontakt/', { waitUntil:'networkidle' });
await p.fill('#c-name','Test Person'); await p.fill('#c-email','t@example.org'); await p.fill('#c-message','Wir brauchen eine neue Website.'); await p.check('#c-consent');
await p.click('#c-submit'); await p.waitForTimeout(300);
console.log('Tessaro ohne Häkchen:', (await p.textContent('#c-business-error')).trim());
await p.check('#c-business'); await p.click('#c-submit'); await p.waitForSelector('#contact-success:not([hidden])',{timeout:8000});
console.log('Tessaro mit Häkchen: Erfolg sichtbar');
const r2 = await p.evaluate(async () => { const fd=new FormData(); fd.set('name','Ohne'); fd.set('email','o@example.org'); fd.set('message','Test ohne Häkchen hier'); fd.set('consent','1'); fd.set('elapsed','9000'); const res=await fetch('../kontakt.php',{method:'POST',body:fd,headers:{Accept:'application/json'}}); return res.status+' '+await res.text(); });
console.log('Tessaro PHP ohne business:', r2);
// Statistik-Schalter
await p.goto('http://127.0.0.1:8804/cookies/', { waitUntil:'networkidle' });
const before = (await p.textContent('#stats-status')).trim(); await p.click('#stats-toggle');
console.log('Schalter:', before, '->', (await p.textContent('#stats-status')).trim(), '| localStorage', await p.evaluate(()=>localStorage.getItem('tessaro-stats-off')));
console.log('JS-Fehler:', errs.length);
await b.close(); })();
