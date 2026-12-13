const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto('http://127.0.0.1:8803/leistungen/',{waitUntil:'networkidle'}); await p.click('#call-app li[data-id=miriam] .mail-item'); await p.click('#cv-miriam [data-approve]');
console.log('Anruf: Bearbeiten noch da:', await p.isVisible('#cv-miriam [data-edit]'), '| Hinweis entfernt:', (await p.locator('#cv-miriam [data-why]').count())===0);
await p.goto('http://127.0.0.1:8803/',{waitUntil:'networkidle'}); await p.click('#mail-app li[data-id=wasser] .mail-item'); await p.click('#mv-wasser [data-approve]');
console.log('Mail: Aktionen entfernt:', (await p.locator('#mv-wasser .mv-actions').count())===0); await b.close();})();
