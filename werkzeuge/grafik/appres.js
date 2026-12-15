const { chromium } = require('playwright');
const NSYM = `<path d="M10 34 L21 24 L32 34 V47 H10 Z" fill="#14B8A6"/><path d="M38.5 26.6 A7 7 0 0 1 38.5 37.4" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round"/><path d="M43 21.3 A14 14 0 0 1 43 42.7" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round" opacity=".7"/><path d="M47.5 15.9 A21 21 0 0 1 47.5 48.1" fill="none" stroke="#FFF" stroke-width="4" stroke-linecap="round" opacity=".4"/>`;
const TSYM = `<rect x="0" y="0" width="8" height="8" rx="1.6" fill="#3355FF"/><rect x="11" y="0" width="8" height="8" rx="1.6" fill="#3355FF"/><rect x="22" y="0" width="8" height="8" rx="1.6" fill="#FF8A3D"/><rect x="0" y="11" width="8" height="8" rx="1.6" fill="#2A3757"/><rect x="11" y="11" width="8" height="8" rx="1.6" fill="#3355FF"/><rect x="22" y="11" width="8" height="8" rx="1.6" fill="#2A3757"/><rect x="0" y="22" width="8" height="8" rx="1.6" fill="#2A3757"/><rect x="11" y="22" width="8" height="8" rx="1.6" fill="#3355FF"/><rect x="22" y="22" width="8" height="8" rx="1.6" fill="#2A3757"/>`;
// Symbol in einem Quadrat 0..100 platzieren: scale = Anteil der Kantenlänge
const nalvo = (bg, scale) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100%" height="100%">${bg ? `<rect width="100" height="100" fill="${bg}"/>` : ''}<g transform="translate(50 50) scale(${scale / 64 * 100 / 100 * 1.0}) translate(-30 -32)">${NSYM}</g></svg>`;
const tessaro = (bg, scale) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100%" height="100%">${bg ? `<rect width="100" height="100" fill="${bg}"/>` : ''}<g transform="translate(50 50) scale(${scale / 30}) translate(-15 -15)">${TSYM}</g></svg>`;
const splash = (sym, word, bg, font) => `<div style="width:2732px;height:2732px;background:${bg};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:90px"><div style="width:520px;height:520px">${sym}</div><div style="font-family:${font};color:#fff;font-size:200px;font-weight:${font === "G" ? 600 : 750};letter-spacing:-.045em;line-height:1">${word}</div></div>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  // Wortmarken in den Markenschriften (aus dem Projekt gelesen): Ruftakt Geist, Tessaro Bricolage Grotesque
  const fs = require('fs'), path = require('path'), ROOT = path.resolve(__dirname, '..', '..');
  const b64 = (p) => fs.readFileSync(path.join(ROOT, p)).toString('base64');
  const fonts = `<style>@font-face{font-family:J;src:url(data:font/woff2;base64,${b64('nalvo/assets/fonts/archivo-latin-standard-normal.woff2')}) format('woff2');font-weight:100 900}@font-face{font-family:G;src:url(data:font/woff2;base64,${b64('tessaro/assets/fonts/funnel-display-latin-wght-normal.woff2')}) format('woff2');font-weight:300 800}</style>`;
  const shot = async (html, size, out, transparent) => { await p.setViewportSize({ width: size, height: size }); await p.setContent(fonts + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150); await p.screenshot({ path: out, omitBackground: !!transparent }); };
  for (const [s, mk, bg, word, font] of [['nalvo', nalvo, '#0F2A44', 'ruftakt', 'J'], ['tessaro', tessaro, '#0F172A', 'tessaro', 'G']]) {
    const R = path.join(ROOT, 'apps', s + '-app', 'resources') + '/';
    const full = s === 'nalvo' ? 74 : 62, fg = s === 'nalvo' ? 50 : 40;
    await shot(mk(bg, full), 1024, R + 'icon-only.png');
    await shot(mk(null, fg), 1024, R + 'icon-foreground.png', true);
    await shot(`<div style="width:1024px;height:1024px;background:${bg}"></div>`, 1024, R + 'icon-background.png');
    await shot(splash(mk(null, 100), word, bg, font), 2732, R + 'splash.png');
    await shot(splash(mk(null, 100), word, bg, font), 2732, R + 'splash-dark.png');
  }
  await b.close();
})();
