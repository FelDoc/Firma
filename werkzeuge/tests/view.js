// node view.js url out.png width height [theme] [scrollY]
const { chromium } = require('playwright');
(async () => { const [u,o,w,h,t,sy]=process.argv.slice(2); const b=await chromium.launch();
const p=await (await b.newContext({viewport:{width:+w,height:+h},colorScheme:t||'light',reducedMotion:'reduce'})).newPage();
await p.goto(u,{waitUntil:'networkidle'}); if(sy) await p.evaluate(y=>window.scrollTo(0,+y),sy); await p.waitForTimeout(400); await p.screenshot({path:o}); await b.close(); })();
