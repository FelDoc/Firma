/* Ruftakt Hero-Entwürfe – gemeinsamer Rahmen für R1–R3.
   Renderer, Bildausschnitt (Desktop: Objekt rechts neben dem Text, Mobil: eigene Bildfläche), Zeit, Parallaxe,
   Hell/Dunkel, reduzierte Bewegung (Standbild), Pause, Zeichnen nur bei Sichtbarkeit.
   Testhilfe: ?t=12.5 friert die Szene bei 12,5 s ein (Screenshots), ?mode=dark startet dunkel. */
import * as THREE from 'three';

export const clamp01 = (x) => Math.min(1, Math.max(0, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const easeOut = (t) => 1 - Math.pow(1 - clamp01(t), 3);
export const easeOutQuint = (t) => 1 - Math.pow(1 - clamp01(t), 5);
export const easeInOut = (t) => { t = clamp01(t); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
export const span = (t, a, b) => clamp01((t - a) / (b - a));

/* Klingeln im deutschen Rhythmus: 1 s Ton, 4 s Pause, drei Rufe, dann nimmt Ruftakt ab. */
export const RING = { first: 0.8, period: 5, tone: 1, count: 3 };
export const PICKUP = RING.first + (RING.count - 1) * RING.period + RING.tone + 0.8; // 12,6 s
export function ringState(t) {
  const out = { tone: 0, index: -1, since: -1 };
  for (let k = 0; k < RING.count; k++) {
    const s = t - (RING.first + k * RING.period);
    if (s >= 0) { out.index = k; out.since = s; }
  }
  if (out.since >= 0 && out.since < RING.tone) {
    // weicher Ton-Hüllverlauf: schnell an, kurz halten, weich aus
    const s = out.since;
    out.tone = Math.min(1, s / 0.08) * (s > RING.tone - 0.2 ? (RING.tone - s) / 0.2 : 1);
  }
  return out;
}

/* Weicher Kontaktschatten als Textur (statt hartem Schattenwurf am Boden) */
export function contactShadowTexture(size = 256, inner = 0.0, falloff = 1.0) {
  const c = document.createElement('canvas'); c.width = c.height = size;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(size / 2, size / 2, size * inner * 0.5, size / 2, size / 2, size / 2 * falloff);
  // alphaMap liest den Grünkanal: weißer Verlauf auf Schwarz
  grd.addColorStop(0, '#fff'); grd.addColorStop(0.35, 'rgb(140,140,140)'); grd.addColorStop(0.7, 'rgb(36,36,36)'); grd.addColorStop(1, '#000');
  g.fillStyle = '#000'; g.fillRect(0, 0, size, size); g.fillStyle = grd; g.fillRect(0, 0, size, size);
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.NoColorSpace;
  return tex;
}

export function boot(build) {
  const canvas = document.querySelector('[data-gl]');
  const wrap = document.querySelector('[data-gl-wrap]');
  const pauseBtn = document.querySelector('[data-pause]');
  const hero = document.querySelector('.hero');
  const toggles = document.querySelectorAll('[data-mode-toggle]');
  const root = document.documentElement;
  const isDark = () => root.getAttribute('data-mode') === 'dark';

  const syncToggle = () => toggles.forEach((b) => {
    const d = isDark();
    b.setAttribute('aria-pressed', String(d));
    b.setAttribute('aria-label', d ? 'Helles Design einschalten' : 'Dunkles Design einschalten');
  });
  syncToggle();

  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const params = new URLSearchParams(location.search);
  const frozenT = params.has('t') ? parseFloat(params.get('t')) : null;

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  } catch (e) {
    hero.classList.add('no-gl');
    toggles.forEach((b) => b.addEventListener('click', () => { root.setAttribute('data-mode', isDark() ? 'light' : 'dark'); syncToggle(); }));
    return;
  }
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.toneMappingExposure = 1;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.setClearColor(0x000000, 0);

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(28, 1, 0.1, 100);
  const ctx = {
    THREE, renderer, scene, camera, dark: isDark(), reduce: reduce.matches,
    pointer: { x: 0, y: 0 }, view: { w: 1, h: 1, desktop: true },
  };
  const s = build(ctx); // { update(t, dt), setTheme(dark), frame(view), still }

  // Bildausschnitt: Desktop ganzflächig, Objekt rechts (setViewOffset), Mobil eigene Fläche
  let maxDpr = Math.min(window.devicePixelRatio || 1, 1.75);
  function layout() {
    const r = wrap.getBoundingClientRect();
    const w = Math.max(1, Math.round(r.width)), h = Math.max(1, Math.round(r.height));
    const desktop = window.matchMedia('(min-width: 1024px)').matches;
    ctx.view = { w, h, desktop };
    renderer.setPixelRatio(maxDpr);
    renderer.setSize(w, h, false);
    // Desktop: die Zeichenfläche beginnt erst rechts vom Text (spart Pixel), projiziert wird aber wie über den ganzen Hero
    const hr = hero.getBoundingClientRect();
    const fullW = desktop ? Math.max(w, Math.round(hr.width)) : w;
    const left = desktop ? Math.round(r.left - hr.left) : 0;
    ctx.view.w = fullW;
    camera.aspect = fullW / h;
    const f = s.frame(ctx.view); // { cx, cy } Zielposition des Objekts in Anteilen der Fläche, fov, position, target
    camera.fov = f.fov;
    camera.position.copy(f.position);
    camera.lookAt(f.target);
    if (f.cx !== undefined) camera.setViewOffset(fullW, h, left - (f.cx - 0.5) * fullW, -(f.cy - 0.5) * h, w, h);
    else camera.clearViewOffset();
    camera.updateProjectionMatrix();
    ctx.basePos = f.position.clone(); ctx.baseTarget = f.target.clone();
  }

  // Parallaxe: Maus und (falls vorhanden) Neigung, geglättet
  const target = { x: 0, y: 0 };
  window.addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse') return;
    target.x = (e.clientX / window.innerWidth) * 2 - 1;
    target.y = (e.clientY / window.innerHeight) * 2 - 1;
  }, { passive: true });
  window.addEventListener('deviceorientation', (e) => {
    if (e.gamma == null) return;
    target.x = Math.max(-1, Math.min(1, e.gamma / 25));
    target.y = Math.max(-1, Math.min(1, (e.beta - 45) / 25));
  }, { passive: true });

  let t = frozenT !== null ? frozenT : 0;
  let last = 0, raf = 0, visible = true, paused = false, shown = false;
  const loopLen = s.loop || 32;
  const stillMode = () => frozenT !== null || ctx.reduce;

  function draw(dt) {
    ctx.pointer.x += (target.x - ctx.pointer.x) * Math.min(1, dt * 2.4);
    ctx.pointer.y += (target.y - ctx.pointer.y) * Math.min(1, dt * 2.4);
    s.update(stillMode() && frozenT === null ? s.still : t, dt);
    renderer.render(scene, camera);
    if (!shown) { shown = true; canvas.classList.add('is-on'); }
  }

  // Leistung: fällt die Bildrate dauerhaft, sinkt das Pixelverhältnis auf 1
  let slow = 0, acc = 0, frames = 0;
  function tick(now) {
    raf = 0;
    if (!running()) return;
    const dt = last ? Math.min(0.05, (now - last) / 1000) : 1 / 60;
    last = now;
    t += dt; if (t > loopLen) t = (s.loopFrom || 0) + (t - loopLen);
    draw(dt);
    acc += dt; frames++;
    if (acc > 2) {
      if (frames / acc < 40 && maxDpr > 1) { slow++; if (slow >= 2) { maxDpr = 1; layout(); } } else slow = 0;
      acc = 0; frames = 0;
    }
    raf = requestAnimationFrame(tick);
  }
  const running = () => visible && !paused && !document.hidden && !stillMode();
  function kick() { if (!raf && running()) { last = 0; raf = requestAnimationFrame(tick); } }
  function renderOnce() { draw(1 / 60); }

  if (pauseBtn && !stillMode()) {
    pauseBtn.hidden = false;
    pauseBtn.addEventListener('click', () => {
      paused = !paused;
      pauseBtn.classList.toggle('is-paused', paused);
      pauseBtn.setAttribute('aria-label', paused ? 'Animation fortsetzen' : 'Animation anhalten');
      kick();
    });
  }
  toggles.forEach((b) => b.addEventListener('click', () => {
    root.setAttribute('data-mode', isDark() ? 'light' : 'dark');
    syncToggle();
    ctx.dark = isDark(); s.setTheme(ctx.dark);
    if (!running()) renderOnce();
  }));
  reduce.addEventListener('change', () => { ctx.reduce = reduce.matches; renderOnce(); kick(); });
  document.addEventListener('visibilitychange', kick);
  new IntersectionObserver((es) => { visible = es[0].isIntersecting; kick(); }, { threshold: 0 }).observe(wrap);
  new ResizeObserver(() => { layout(); if (!running()) renderOnce(); }).observe(wrap);

  const start = () => {
    s.setTheme(ctx.dark);
    layout();
    renderOnce();
    kick();
    window.__ruftaktReady = true;
  };
  if (s.ready) s.ready.then(start); else start();
}

/* Leinwand-Textur (Schriften müssen vorher geladen sein) */
export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  return t;
}

/* Gesprächsnotiz: Inhalt aus der Beispielnotiz der Startseite, sichtbar als Musterdaten gekennzeichnet */
export function drawNote(g, w, h) {
  g.fillStyle = '#FFFFFF'; g.fillRect(0, 0, w, h);
  g.fillStyle = '#14B8A6'; g.fillRect(0, 0, 10, h);
  g.fillStyle = '#0F2A44'; g.font = '600 54px Archivo, system-ui, sans-serif';
  try { g.fontStretch = 'condensed'; } catch (e) { /* ältere Browser */ }
  g.fillText('Gesprächsnotiz', 52, 84);
  g.fontStretch = 'normal';
  g.font = '500 21px "Geist Mono", ui-monospace, monospace';
  const tag = 'Beispiel mit Musterdaten'; const tw = g.measureText(tag).width;
  g.fillStyle = 'rgba(20,184,166,.14)'; g.beginPath(); g.roundRect(w - tw - 76, 50, tw + 36, 44, 22); g.fill();
  g.fillStyle = '#0F766E'; g.fillText(tag, w - tw - 58, 79);
  const rows = [['Kontakt', 'Anna Berger'], ['Objekt', '3-Zimmer-Wohnung, Gartenstraße'], ['Anliegen', 'Besichtigung diese Woche'], ['Termin', 'Donnerstag, 17:30 Uhr · eingetragen']];
  rows.forEach(([k, v], i) => {
    const y = 170 + i * 78;
    g.strokeStyle = 'rgba(15,42,68,.12)'; g.lineWidth = 2; g.beginPath(); g.moveTo(52, y - 44); g.lineTo(w - 40, y - 44); g.stroke();
    if (i === 3) { g.fillStyle = 'rgba(20,184,166,.12)'; g.fillRect(40, y - 42, w - 80, 72); }
    g.fillStyle = '#4F5F6F'; g.font = '400 22px "Geist Mono", ui-monospace, monospace'; g.fillText(k, 52, y);
    g.fillStyle = '#0F2A44'; g.font = (i === 3 ? '600' : '500') + ' 30px Archivo, system-ui, sans-serif'; g.fillText(v, 250, y + 2);
  });
}

/* Schriften für Leinwand-Texturen laden (eingebettete Archivo und Geist Mono) */
export function fontsReady() {
  if (!document.fonts) return Promise.resolve();
  return Promise.all([document.fonts.load('600 46px Archivo'), document.fonts.load('400 22px "Geist Mono"')]).catch(() => {});
}
