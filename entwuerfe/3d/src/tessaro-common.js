/* Tessaro 3D-Entwürfe – gemeinsame Bausteine (three.js 0.187, MIT).
   Renderer, Schaumstoff-Material, Kontaktschatten, Kamera-Einpassung in die Bühnenfläche,
   Zeichnen nur bei Sichtbarkeit und Änderung, Hell/Dunkel, reduzierte Bewegung. */
import {
  WebGLRenderer, PCFShadowMap, SRGBColorSpace, ACESFilmicToneMapping, CanvasTexture, RepeatWrapping,
  MeshStandardMaterial, MeshBasicMaterial, PlaneGeometry, Mesh, Vector3, PMREMGenerator, LinearFilter,
} from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

export const qs = new URLSearchParams(location.search);
export const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches || qs.get('motion') === 'reduce';

/* ---------- Hell/Dunkel: Hell ist Standard, Dunkel nur über den Schalter ---------- */
export function setupTheme(onChange) {
  const html = document.documentElement;
  let mode = 'light';
  try { mode = localStorage.getItem('tessaro-theme') === 'dark' ? 'dark' : 'light'; } catch (e) { /* privat */ }
  if (qs.get('mode') === 'dark' || qs.get('mode') === 'light') mode = qs.get('mode');
  const btn = document.querySelector('[data-mode-toggle]');
  const apply = () => {
    html.dataset.mode = mode;
    if (btn) {
      const dark = mode === 'dark';
      btn.setAttribute('aria-pressed', String(dark));
      const l = dark ? 'Helles Design einschalten' : 'Dunkles Design einschalten';
      btn.setAttribute('aria-label', l); btn.title = l;
    }
    onChange && onChange(mode === 'dark');
  };
  if (btn) btn.addEventListener('click', () => {
    mode = mode === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('tessaro-theme', mode); } catch (e) { /* privat */ }
    apply();
  });
  apply();
  return () => mode === 'dark';
}

/* ---------- Renderer ---------- */
export function makeRenderer(canvas) {
  let renderer;
  try {
    renderer = new WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  } catch (e) { return null; }
  const gl = renderer.getContext();
  const dbg = gl.getExtension('WEBGL_debug_renderer_info');
  const name = dbg ? String(gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL)) : '';
  // Software-Rendering nur mit ?gl=1 (Screenshots in Testumgebungen); sonst ruhiges Ersatzbild
  const soft = /swiftshader|llvmpipe|software|basic render/i.test(name);
  if ((soft && qs.get('gl') !== '1') || (navigator.connection && navigator.connection.saveData)) { renderer.dispose(); return null; }
  renderer.maxDpr = Math.min(window.devicePixelRatio || 1, 1.75);
  renderer.setPixelRatio(renderer.maxDpr);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = PCFShadowMap;
  renderer.outputColorSpace = SRGBColorSpace;
  renderer.toneMapping = ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.0;
  return renderer;
}

/* Weiches Studio-Umgebungslicht (RoomEnvironment, ohne Ladevorgang) */
export function studioEnvironment(renderer) {
  const pm = new PMREMGenerator(renderer);
  const tex = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  pm.dispose();
  return tex;
}

/* ---------- Schaumstoff: feine Poren, leicht wolkig, als Rauheit und Bump ---------- */
function rand(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
export function foamTexture(size = 256, seed = 7) {
  const c = document.createElement('canvas'); c.width = c.height = size;
  const g = c.getContext('2d');
  const r = rand(seed);
  // Grundton mit weicher Wolke
  const d = g.createImageData(size, size);
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
    const i = (y * size + x) * 4;
    const n = 214 + (r() - 0.5) * 26;
    d.data[i] = d.data[i + 1] = d.data[i + 2] = n; d.data[i + 3] = 255;
  }
  g.putImageData(d, 0, 0);
  // Poren: kleine dunkle Punkte, nahtlos (an den Rändern gespiegelt gezeichnet)
  for (let k = 0; k < size * 7; k++) {
    const x = r() * size, y = r() * size, rad = 0.5 + r() * r() * 1.8, a = 0.18 + r() * 0.35;
    g.fillStyle = `rgba(60,60,60,${a})`;
    for (const ox of [-size, 0, size]) for (const oy of [-size, 0, size]) {
      if (x + ox < -3 || x + ox > size + 3 || y + oy < -3 || y + oy > size + 3) continue;
      g.beginPath(); g.arc(x + ox, y + oy, rad, 0, Math.PI * 2); g.fill();
    }
  }
  const t = new CanvasTexture(c);
  t.wrapS = t.wrapT = RepeatWrapping;
  t.anisotropy = 4;
  return t;
}

export function foamMaterial(foam, color) {
  return new MeshStandardMaterial({
    color, roughness: 0.88, metalness: 0, roughnessMap: foam, bumpMap: foam, bumpScale: 0.35, envMapIntensity: 0.55,
  });
}

/* ---------- Kontaktschatten: weicher Fleck unter jedem Stein ---------- */
let blobTex = null;
function blobTexture() {
  if (blobTex) return blobTex;
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const g = c.getContext('2d');
  // abgerundetes Quadrat, stark weichgezeichnet (Stein-Grundriss)
  g.filter = 'blur(14px)';
  g.fillStyle = '#000';
  const p = 30, w = 128 - 2 * p, rr = 12;
  g.beginPath(); g.roundRect ? g.roundRect(p, p, w, w, rr) : g.rect(p, p, w, w); g.fill();
  g.filter = 'none';
  blobTex = new CanvasTexture(c);
  blobTex.minFilter = LinearFilter;
  return blobTex;
}
export function contactShadow(w = 1, d = 1) {
  const m = new Mesh(new PlaneGeometry(1, 1), new MeshBasicMaterial({ color: 0x000000, alphaMap: blobTexture(), transparent: true, depthWrite: false, opacity: 0.5 }));
  m.rotation.x = -Math.PI / 2;
  m.scale.set(w * 1.9, d * 1.9, 1);
  m.renderOrder = 1;
  return m;
}

/* ---------- Kamera in die Bühnenfläche einpassen (Steine nie über der Überschrift) ----------
   points: Weltpunkte, die sichtbar sein müssen. box: Zielrechteck in Pixeln relativ zur Zeichenfläche.
   Liefert { zoom, ox, oy } für camera.zoom und setViewOffset. */
const _v = new Vector3();
export function fitToBox(camera, points, W, H, box) {
  const z0 = camera.zoom; camera.zoom = 1; camera.clearViewOffset(); camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
  for (const p of points) {
    _v.copy(p).project(camera);
    const x = _v.x * W / 2, y = -_v.y * H / 2;
    if (x < minX) minX = x; if (x > maxX) maxX = x; if (y < minY) minY = y; if (y > maxY) maxY = y;
  }
  camera.zoom = z0;
  const s = Math.min(box.w / (maxX - minX), box.h / (maxY - minY));
  const bcx = (minX + maxX) / 2, bcy = (minY + maxY) / 2;
  const tx = box.x + box.w / 2 - W / 2, ty = box.y + box.h / 2 - H / 2;
  return { zoom: s, ox: s * bcx - tx, oy: s * bcy - ty };
}
export function applyFit(camera, W, H, f) {
  camera.zoom = f.zoom;
  camera.setViewOffset(W, H, f.ox, f.oy, W, H);
  camera.updateProjectionMatrix();
}

/* ---------- Schleife: läuft nur bei Sichtbarkeit und solange sich etwas ändert ---------- */
export function makeLoop(root, renderer, step) {
  let running = false, raf = 0, visible = true, last = 0, wake = true;
  // Leistung: bei dauerhaft langsamen Bildern Pixelverhältnis senken (stabile Bildrate)
  let acc = 0, n = 0, dpr = renderer.getPixelRatio();
  const frame = now => {
    raf = 0;
    if (!running) return;
    // lange Bilder in Teilschritte zerlegen: Tempo bleibt echt, Federn bleiben stabil
    const dt = last ? Math.min((now - last) / 1000, 0.25) : 1 / 60;
    if (last) { acc += now - last; n++; }
    last = now;
    if (n === 45) {
      const avg = acc / n; acc = 0; n = 0;
      if (avg > 26 && dpr > 1 && qs.get('gl') !== '1') { dpr = Math.max(1, dpr - 0.375); renderer.setPixelRatio(dpr); api.onResize && api.onResize(); }
    }
    const ns = Math.max(1, Math.ceil(dt / (1 / 60)));
    let busy = false;
    for (let i = 0; i < ns; i++) busy = step(dt / ns, now / 1000 - (ns - 1 - i) * dt / ns, i === ns - 1) || busy;
    if (busy || wake) { wake = false; raf = requestAnimationFrame(frame); }
    else { running = false; last = 0; }
  };
  const api = {
    kick() { wake = true; if (visible && !document.hidden && !running) { running = true; last = 0; raf = requestAnimationFrame(frame); } },
    onResize: null,
  };
  const io = new IntersectionObserver(en => { visible = en[0].isIntersecting; if (visible) api.kick(); else { running = false; if (raf) cancelAnimationFrame(raf); raf = 0; } });
  io.observe(root);
  document.addEventListener('visibilitychange', () => { if (document.hidden) { running = false; if (raf) cancelAnimationFrame(raf); raf = 0; } else api.kick(); });
  return api;
}

/* ---------- Federn ---------- */
// Gedämpfte Feder, halbimplizit integriert (stabil bei großen Schritten)
export function spring(state, target, k, c, dt) {
  const a = -k * (state.x - target) - c * state.v;
  state.v += a * dt; state.x += state.v * dt;
}
export const ease = {
  inOutCubic: t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  outCubic: t => 1 - Math.pow(1 - t, 3),
  inOutSine: t => -(Math.cos(Math.PI * t) - 1) / 2,
};
export const clamp01 = t => (t < 0 ? 0 : t > 1 ? 1 : t);

/* Rechteck eines Elements relativ zur Zeichenfläche */
export function rectIn(el, ref) {
  const a = el.getBoundingClientRect(), b = ref.getBoundingClientRect();
  return { x: a.left - b.left, y: a.top - b.top, w: a.width, h: a.height };
}

/* Szene-Ansage für Bildschirmleser bei Zustandswechsel */
export function announce(text) {
  const el = document.querySelector('[data-live]'); if (el) el.textContent = text;
}
