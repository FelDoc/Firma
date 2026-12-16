/* Tessaro Entwurf T1 „Baukasten“
   Neun Schaumstoff-Steine fallen nacheinander auf eine Kartonplatte (eigene Kontaktfeder: Stauchen, kleiner Hüpfer,
   Einrasten ins Logo-Raster). Klick oder Knopf: Die Steine bauen sich zu einer kleinen Website-Maquette um,
   die Kamera fährt dabei sanft in die Draufsicht. Reduzierte Bewegung: ruhendes Bild, Wechsel ohne Animation. */
import {
  Scene, PerspectiveCamera, Mesh, Group, DirectionalLight, HemisphereLight, Vector3, PlaneGeometry, ShadowMaterial,
  MeshStandardMaterial, CanvasTexture, SRGBColorSpace, NeutralToneMapping,
} from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {
  qs, reduceMotion, setupTheme, makeRenderer, studioEnvironment, foamTexture, foamMaterial, contactShadow,
  fitToBox, applyFit, makeLoop, ease, clamp01, rectIn, announce,
} from './tessaro-common.js';

const hero = document.querySelector('.hero');
const canvas = hero.querySelector('.hero-gl');
const box = hero.querySelector('[data-stage-box]');
const btn = hero.querySelector('.stage-toggle');

/* ---------- Maße (Tisch-Einheiten) ---------- */
const S = 1, G = 0.14, U = S + G, HL = 0.62;            // Stein, Fuge, Raster, Steinhöhe im Logo
const PW = 4.9, PD = 4.3, PT = 0.12;                    // Kartonplatte
// Logo: obere Reihe blau mit Orange oben rechts, mittlere Spalte blau, übrige grau
const COLOR = ['blue', 'blue', 'orange', 'grey', 'blue', 'grey', 'grey', 'blue', 'grey'];
const LOGO = COLOR.map((c, i) => ({ x: ((i % 3) - 1) * U, z: (Math.floor(i / 3) - 1) * U, w: S, d: S, h: HL }));
// Maquette einer Website (Blick von vorn: oben = hinten). Farben bleiben je Stein erhalten.
const MAQ = [
  { x: -0.95, z: -0.86, w: 2.3, d: 0.42, h: 0.26 },  // 0 blau  Überschrift, Zeile 1
  { x: -1.2, z: -0.30, w: 1.8, d: 0.42, h: 0.26 },   // 1 blau  Überschrift, Zeile 2
  { x: -1.55, z: 0.98, w: 1.1, d: 0.38, h: 0.2 },    // 2 orange Knopf
  { x: 0, z: -1.6, w: 4.3, d: 0.3, h: 0.12 },        // 3 grau  Kopfzeile
  { x: 1.25, z: -0.36, w: 1.75, d: 1.62, h: 0.44 },  // 4 blau  Bildfläche
  { x: -1.1, z: 0.24, w: 2.1, d: 0.16, h: 0.08 },    // 5 grau  Textzeile
  { x: -1.3, z: 0.52, w: 1.7, d: 0.16, h: 0.08 },    // 6 grau  Textzeile
  { x: 0, z: 1.62, w: 4.3, d: 0.36, h: 0.14 },       // 7 blau  Fußband
  { x: 1.25, z: 0.74, w: 1.75, d: 0.16, h: 0.08 },   // 8 grau  Bildzeile
];
const ORDER = [6, 3, 0, 7, 4, 1, 8, 5, 2];               // Spalte für Spalte, der orange Stein zuletzt

function plateTexture(dark) {
  const W = 1024, H = Math.round(W * PD / PW);
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const g = c.getContext('2d');
  g.fillStyle = dark ? '#242832' : '#F1F0EC'; g.fillRect(0, 0, W, H);
  // Kartonfasern
  let s = 11; const r = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  for (let k = 0; k < 2600; k++) {
    g.strokeStyle = dark ? `rgba(255,255,255,${0.012 + r() * 0.02})` : `rgba(80,70,55,${0.015 + r() * 0.025})`;
    g.lineWidth = 0.6 + r(); const x = r() * W, y = r() * H, a = r() * Math.PI, l = 3 + r() * 9;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke();
  }
  // Schneidraster im Logo-Maß und Passmarken
  const px = W / PW, cx = W / 2, cz = H / 2;
  g.strokeStyle = dark ? 'rgba(232,235,242,.07)' : 'rgba(15,23,42,.1)'; g.lineWidth = 1.5;
  for (let k = -6; k <= 6; k++) {
    const x = cx + (k * U / 2) * px, z = cz + (k * U / 2) * px;
    if (k % 2 === 0) continue;
    g.beginPath(); g.moveTo(x, 18); g.lineTo(x, H - 18); g.stroke();
    g.beginPath(); g.moveTo(18, z); g.lineTo(W - 18, z); g.stroke();
  }
  g.strokeStyle = dark ? 'rgba(141,160,255,.5)' : 'rgba(51,85,255,.55)'; g.lineWidth = 2;
  const m = 30, L = 16;
  for (const [x, y] of [[m, m], [W - m, m], [m, H - m], [W - m, H - m]]) {
    g.beginPath(); g.moveTo(x - L, y); g.lineTo(x + L, y); g.moveTo(x, y - L); g.lineTo(x, y + L); g.stroke();
  }
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.anisotropy = 8; return t;
}

function init() {
  const renderer = makeRenderer(canvas);
  if (!renderer) return;
  let loop = null;
  renderer.toneMapping = NeutralToneMapping; renderer.toneMappingExposure = 1.0;
  const scene = new Scene();
  scene.environment = studioEnvironment(renderer);
  scene.environmentIntensity = 0.26;
  const camera = new PerspectiveCamera(28, 1, 0.1, 100);

  /* Studio-Licht: Hauptlicht schräg von hinten links (weicher Schatten nach vorn rechts), Himmel/Boden-Fülllicht */
  const hemi = new HemisphereLight(0xffffff, 0x80858f, 0.3); scene.add(hemi);
  const key = new DirectionalLight(0xfffaf4, 3.6);
  key.position.set(-4.6, 6.2, 3.4); key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 7; key.shadow.blurSamples = 16;
  key.shadow.bias = -0.0003; key.shadow.normalBias = 0.02;
  Object.assign(key.shadow.camera, { left: -4.5, right: 4.5, top: 4.5, bottom: -4.5, near: 2, far: 20 });
  scene.add(key);
  const rim = new DirectionalLight(0xdfe6ff, 0.55); rim.position.set(5, 3.5, -5); scene.add(rim);

  /* Tisch (nur Schatten) und Kartonplatte */
  const table = new Mesh(new PlaneGeometry(40, 40), new ShadowMaterial({ opacity: 0.2 }));
  table.rotation.x = -Math.PI / 2; table.position.y = -PT; table.receiveShadow = true; scene.add(table);
  const plateMat = new MeshStandardMaterial({ roughness: 0.95, metalness: 0, envMapIntensity: 0.4 });
  const plate = new Mesh(new RoundedBoxGeometry(PW, PT, PD, 2, 0.025), plateMat);
  plate.position.y = -PT / 2; plate.receiveShadow = true; plate.castShadow = true; scene.add(plate);
  const plateShadow = contactShadow(PW * 0.62, PD * 0.62); plateShadow.position.y = -PT + 0.002; plateShadow.material.opacity = 0.28; scene.add(plateShadow);

  /* Steine */
  const foam = foamTexture(256, 5);
  foam.repeat.set(1.2, 1.2);
  const geo = new RoundedBoxGeometry(1, 1, 1, 4, 0.075);
  const stones = COLOR.map((c, i) => {
    const mat = foamMaterial(foam, 0xffffff);
    const mesh = new Mesh(geo, mat); mesh.castShadow = true; mesh.receiveShadow = true;
    const grp = new Group(); grp.add(mesh); scene.add(grp);
    const cs = contactShadow(1, 1); scene.add(cs);
    const k = ORDER.indexOf(i);
    const rnd = (a, b) => a + ((Math.sin(i * 91.7 + b * 13.1) + 1) / 2) * (b - a);
    return {
      i, c, mesh, grp, mat, cs,
      t0: 0.45 + k * 0.17,                       // Abwurfzeit
      y: 2.3 + rnd(0, 0.5), vy: 0,               // Unterkante über der Platte
      dx: rnd(-0.1, 0.1), vx: 0, dz: rnd(-0.1, 0.1), vz: 0, // Versatz zum Rasterplatz
      rx: rnd(-0.16, 0.16), wx: 0, rz: rnd(-0.16, 0.16), wz: 0, // Neigung
      landed: false, morphFrom: 0, morphT: 0,
    };
  });

  /* Farben je Modus */
  const isDark = setupTheme(dark => {
    const pal = { blue: '#3355FF', orange: '#FF8A3D', grey: dark ? '#3A3F4B' : '#E2E6EE' };
    for (const s of stones) s.mat.color.set(pal[s.c]);
    if (plateMat.map) plateMat.map.dispose();
    plateMat.map = plateTexture(dark); plateMat.color.set(0xffffff); plateMat.needsUpdate = true;
    table.material.opacity = dark ? 0.38 : 0.2;
    plateShadow.material.opacity = dark ? 0.6 : 0.28;
    hemi.intensity = dark ? 0.2 : 0.3;
    key.intensity = dark ? 3.8 : 3.6;
    scene.environmentIntensity = dark ? 0.2 : 0.26;
    for (const s of stones) s.cs.material.opacity = dark ? 0.75 : 0.5;
    loop && loop.kick();
  });

  /* Kamera: zwei Ansichten, jeweils in die Bühnenfläche eingepasst */
  const POSE = {
    logo: { az: 0.5, pol: 0.92, r: 15, look: new Vector3(0, 0, 0.05) },
    maq: { az: 0.2, pol: 0.62, r: 15, look: new Vector3(0, 0, 0.1) },
  };
  const fitPts = [];
  for (const x of [-PW / 2, PW / 2]) for (const z of [-PD / 2, PD / 2]) for (const y of [-PT, 0]) fitPts.push(new Vector3(x, y, z));
  for (const L of [LOGO, MAQ]) for (const p of L) for (const sx of [-1, 1]) for (const sz of [-1, 1]) fitPts.push(new Vector3(p.x + sx * p.w / 2, p.h + 0.15, p.z + sz * p.d / 2));
  const fits = { logo: null, maq: null };
  let W = 1, H = 1;
  const setPose = (p, ox = 0, oy = 0) => {
    const az = p.az + ox, pol = p.pol + oy;
    camera.position.set(p.look.x + p.r * Math.sin(pol) * Math.sin(az), p.look.y + p.r * Math.cos(pol), p.look.z + p.r * Math.sin(pol) * Math.cos(az));
    camera.lookAt(p.look); camera.updateMatrixWorld();
  };
  const resize = () => {
    W = hero.clientWidth; H = hero.clientHeight;
    renderer.setSize(W, H, false);
    camera.aspect = W / H;
    const r = rectIn(box, canvas);
    const wide = W >= 1024, bh = 64;
    const x0 = wide ? r.x + 8 : r.x, x1 = wide ? W - 20 : r.x + r.w;
    const y0 = wide ? 28 : r.y + 4, y1 = wide ? H - 28 - bh : r.y + r.h - bh;
    const target = { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
    for (const k of ['logo', 'maq']) { setPose(POSE[k]); fits[k] = fitToBox(camera, fitPts, W, H, target); }
    dirty = true; loop && loop.kick();
  };

  /* Zustand */
  let mode = 0, camT = 0, camFrom = 0, camStart = -1;     // 0 Logo, 1 Maquette
  let dirty = true, tStart = -1, now = 0;
  let px = 0, py = 0; const cam = { x: 0, vx: 0, y: 0, vy: 0 };

  const toggle = () => {
    mode = mode ? 0 : 1;
    if (btn) btn.setAttribute('aria-pressed', String(!!mode));
    announce(mode ? 'Die Steine bilden jetzt die Skizze einer Website.' : 'Die Steine bilden jetzt das Tessaro-Logo.');
    for (const s of stones) {
      const k = ORDER.indexOf(s.i);
      s.morphFrom = s.morphT; s.morphStart = now + (mode ? k : 8 - k) * 0.1; s.morphDir = mode;
      s.landed = true; s.y = Math.max(s.y, 0); s.dx = s.dz = s.rx = s.rz = 0;
    }
    camFrom = camT; camStart = now;
    if (reduceMotion) { for (const s of stones) { s.morphT = mode; s.morphStart = -1; } camT = mode; camStart = -1; }
    dirty = true; loop.kick();
  };
  if (btn) { btn.hidden = false; btn.addEventListener('click', e => { e.stopPropagation(); toggle(); }); }
  box.addEventListener('click', e => { if (e.target === btn) return; toggle(); });
  if (!reduceMotion) {
    hero.addEventListener('pointermove', e => {
      if (e.pointerType !== 'mouse') return;
      const r = hero.getBoundingClientRect(); px = (e.clientX - r.left) / r.width - 0.5; py = (e.clientY - r.top) / r.height - 0.5; loop.kick();
    });
    hero.addEventListener('pointerleave', () => { px = py = 0; loop.kick(); });
  }

  const SUB = 1 / 480;
  const physics = (s, dt) => {
    // Fall mit Schwerkraft, Kontakt als weiche Feder (Schaumstoff gibt nach und federt gedämpft zurück)
    for (let t = 0; t < dt; t += SUB) {
      const h = Math.min(SUB, dt - t);
      let a = -24;
      if (s.y < 0) { a += -5200 * s.y - 62 * s.vy; if (!s.landed) s.landed = true; }
      s.vy += a * h; s.y += s.vy * h;
      if (s.landed) {
        // Einrasten: Versatz und Neigung federn auf das Raster zurück (leichtes Überschwingen)
        const ax = -140 * s.dx - 15 * s.vx, az = -140 * s.dz - 15 * s.vz;
        s.vx += ax * h; s.dx += s.vx * h; s.vz += az * h; s.dz += s.vz * h;
        const bx = -320 * s.rx - 16 * s.wx, bz = -320 * s.rz - 16 * s.wz;
        s.wx += bx * h; s.rx += s.wx * h; s.wz += bz * h; s.rz += s.wz * h;
      }
    }
  };
  const settled = s => s.landed && Math.abs(s.vy) < 0.01 && Math.abs(s.y + 24 / 5200) < 0.003 && Math.abs(s.vx) + Math.abs(s.vz) + Math.abs(s.wx) + Math.abs(s.wz) < 0.004 && Math.abs(s.dx) + Math.abs(s.dz) + Math.abs(s.rx) + Math.abs(s.rz) < 0.003;

  const place = () => {
    for (const s of stones) {
      // Umbau in drei Takten: anheben (und Form ändern), in eigener Flughöhe verschieben, absetzen
      const A = LOGO[s.i], B = MAQ[s.i], T = s.morphT, k = ORDER.indexOf(s.i);
      const m = ease.inOutCubic(clamp01((T - 0.18) / 0.64));
      const f = ease.inOutCubic(clamp01((T - 0.08) / 0.5));
      const x = A.x + (B.x - A.x) * m + s.dx, z = A.z + (B.z - A.z) * m + s.dz;
      const w = A.w + (B.w - A.w) * f, d = A.d + (B.d - A.d) * f, hh = A.h + (B.h - A.h) * f;
      const lift = ease.inOutSine(clamp01(T / 0.22)) * ease.inOutSine(clamp01((1 - T) / 0.22)) * (0.6 + (k % 3) * 0.42);
      // Stauchen beim Aufprall: Höhe gibt nach, Grundfläche wölbt sich leicht
      const pen = Math.min(0, s.y), sq = clamp01(1 + pen / hh * 1.0), bulge = 1 + (1 - sq) * 0.35;
      const yb = Math.max(0, s.y) + lift;
      s.grp.position.set(x, yb, z);
      s.grp.rotation.set(s.rx, Math.sin(Math.PI * s.morphT) * (s.morphDir ? 0.12 : -0.12), s.rz);
      s.mesh.scale.set(w * bulge, hh * sq, d * bulge);
      s.mesh.position.y = hh * sq / 2;
      const up = clamp01(yb / 3.2);
      s.cs.position.set(x, 0.003, z);
      s.cs.scale.set(w * (1.7 + up * 1.4), d * (1.7 + up * 1.4), 1);
      s.cs.material.opacity = (isDark() ? 0.75 : 0.5) * (1 - up) * (s.grp.visible ? 1 : 0);
      s.mesh.material.opacity = s.fade == null ? 1 : s.fade;
    }
    // Kamera zwischen den Ansichten, Maus neigt nur sehr leicht
    const c = ease.inOutCubic(camT);
    const pa = POSE.logo, pb = POSE.maq;
    const pose = { az: pa.az + (pb.az - pa.az) * c, pol: pa.pol + (pb.pol - pa.pol) * c, r: pa.r, look: pa.look.clone().lerp(pb.look, c) };
    setPose(pose, cam.x * 0.07, cam.y * 0.05);
    const fa = fits.logo, fb = fits.maq;
    applyFit(camera, W, H, { zoom: fa.zoom + (fb.zoom - fa.zoom) * c, ox: fa.ox + (fb.ox - fa.ox) * c, oy: fa.oy + (fb.oy - fa.oy) * c });
  };

  const step = (dt, t, final = true) => {
    now = t; if (tStart < 0) tStart = t;
    const el = t - tStart;
    let busy = false;
    for (const s of stones) {
      if (reduceMotion) { s.y = 0; s.vy = 0; s.dx = s.dz = s.rx = s.rz = 0; s.landed = true; s.grp.visible = true; s.fade = null; continue; }
      if (el < s.t0) { s.grp.visible = false; busy = true; continue; }
      if (!s.grp.visible) { s.grp.visible = true; s.fade = 0; s.mat.transparent = true; s.mat.needsUpdate = true; }
      if (s.fade != null) { s.fade = Math.min(1, s.fade + dt / 0.22); if (s.fade >= 1) { s.fade = null; s.mat.transparent = false; s.mat.opacity = 1; s.mat.needsUpdate = true; } busy = true; }
      if (s.morphStart != null && s.morphStart >= 0) {
        const p = clamp01((t - s.morphStart) / 1.15), dir = s.morphDir;
        s.morphT = s.morphFrom + ((dir ? 1 : 0) - s.morphFrom) * p;
        if (p >= 1) { s.morphStart = -1; s.vy = -2.6; s.y = 0; s.rest = false; } // Landung: kurz einfedern
        busy = true;
      }
      if (s.rest) continue;
      physics(s, dt);
      if (!settled(s)) busy = true; else { s.y = 0; s.vy = 0; s.vx = s.vz = s.wx = s.wz = 0; s.dx = s.dz = s.rx = s.rz = 0; s.rest = true; dirty = true; }
    }
    if (camStart >= 0) { const p = clamp01((t - camStart) / 2.1); camT = camFrom + (mode - camFrom) * ease.inOutSine(p); if (p >= 1) camStart = -1; busy = true; }
    // Mausneigung als gedämpfte Feder
    const tx = px, ty = py;
    cam.vx += (-60 * (cam.x - tx) - 14 * cam.vx) * dt; cam.x += cam.vx * dt;
    cam.vy += (-60 * (cam.y - ty) - 14 * cam.vy) * dt; cam.y += cam.vy * dt;
    if (Math.abs(cam.x - tx) + Math.abs(cam.y - ty) + Math.abs(cam.vx) + Math.abs(cam.vy) > 0.0006) busy = true;
    if ((busy || dirty) && final) { place(); renderer.render(scene, camera); dirty = false; }
    return busy;
  };

  loop = makeLoop(hero, renderer, step);
  loop.onResize = resize;
  resize();
  let to; window.addEventListener('resize', () => { clearTimeout(to); to = setTimeout(resize, 100); });
  if (document.fonts) document.fonts.ready.then(resize);
  renderer.compile(scene, camera);
  hero.classList.add('is-live');
  btn && btn.setAttribute('aria-pressed', 'false');
  if (qs.get('state') === 'maq') toggle();
  window.__stage = { toggle, get mode() { return mode; } };
  loop.kick();
}

init();
