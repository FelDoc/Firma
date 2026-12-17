// Figma-Datei uZRZZAjIWWbFd1bRjuKnSI auf den Stand der Websites bringen (erzeugt von skript-bauen.py).
// Läuft auf der ersten Seite (Variablen und Stile sind dateiweit); die Komponentenseite 7:2 wird einmal geladen.
const TOKENS = /*TOKENS*/null;
const geaendert = { variablen: [], umbenannt: [], texte: [], fehlend: [] };
const nalvo = s => s.replace(/Nalvo/g, 'Ruftakt').replace(/nalvo/g, 'ruftakt');

// 1. Variablen: Sammlung umbenennen, Farbwerte aus dem CSS
for (const c of await figma.variables.getLocalVariableCollectionsAsync()) {
  const marke = c.name === 'Nalvo' ? 'Ruftakt' : c.name;
  if (c.name !== marke) { geaendert.umbenannt.push(c.name + ' -> ' + marke); c.name = marke; }
  const t = TOKENS[marke]; if (!t) continue;
  const modus = c.modes[0].modeId;
  for (const id of c.variableIds) {
    const v = await figma.variables.getVariableByIdAsync(id);
    if (!v || v.resolvedType !== 'COLOR') continue;
    const [gruppe, name] = v.name.split('/');
    const wert = t[gruppe] && t[gruppe][name];
    if (!wert) { geaendert.fehlend.push(marke + ':' + v.name); continue; }
    const alt = v.valuesByMode[modus];
    const neu = { r: wert[0], g: wert[1], b: wert[2], a: wert[3] };
    if (alt && 'r' in alt && ['r', 'g', 'b', 'a'].every(k => Math.abs((alt[k] ?? 1) - neu[k]) < 0.003)) continue;
    v.setValueForMode(modus, neu); geaendert.variablen.push(marke + ':' + v.name);
  }
}

// 2. Textstile
for (const s of await figma.getLocalTextStylesAsync()) {
  if (s.name.startsWith('Nalvo/')) { const n = nalvo(s.name); geaendert.umbenannt.push(s.name + ' -> ' + n); s.name = n; }
}

// 3. Komponentenseite: Namen und sichtbare Texte
const seite = await figma.getNodeByIdAsync('7:2');
if (seite && seite.type === 'PAGE') {
  await figma.setCurrentPageAsync(seite);
  for (const n of seite.findAll(n => /Nalvo|nalvo/.test(n.name))) { const neu = nalvo(n.name); geaendert.umbenannt.push(n.name + ' -> ' + neu); n.name = neu; }
  for (const t of seite.findAllWithCriteria({ types: ['TEXT'] })) {
    if (!/Nalvo|nalvo/.test(t.characters)) continue;
    const fonts = t.getRangeAllFontNames(0, t.characters.length);
    for (const f of fonts) await figma.loadFontAsync(f);
    t.characters = nalvo(t.characters); geaendert.texte.push(t.id);
  }
} else geaendert.fehlend.push('Seite 7:2');

// 4. Seitennamen
for (const p of figma.root.children) {
  if (p.name === 'Entwürfe Phase B') { p.name = 'Archiv: Entwürfe Phase B (15.12.2026, vor Umbenennung)'; geaendert.umbenannt.push('Seite Entwürfe Phase B'); }
}
return { anzahl: { variablen: geaendert.variablen.length, umbenannt: geaendert.umbenannt.length, texte: geaendert.texte.length }, ...geaendert };
