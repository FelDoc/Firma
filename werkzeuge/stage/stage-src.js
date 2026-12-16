/* Tessaro – Hero-Bühne „Baukasten“ (Entwurf T1, vom Inhaber gewählt; three.js 0.187, MIT, selbst gehostet).
   Quelle für tessaro/assets/stage.js. Bauen: NODE_MODULES=<node_modules mit three und esbuild> sh werkzeuge/stage/build.sh
   Ablauf: Neun Schaumstoff-Steine fallen nacheinander auf eine Kartonplatte (Kontaktfeder: Stauchen, kleiner Hüpfer,
   Einrasten ins Logo-Raster). Klick oder Knopf: Die Steine bauen sich zu einer kleinen Website-Maquette um, die Kamera
   fährt dabei sanft in die Draufsicht. Scrollen verändert die Szene nicht (Wunsch des Inhabers, 15.12.2026).
   Geladen wird nur mit echter Grafik (tessaro_home.py prüft vorab; hier noch einmal): kein Software-Rendering außer ?gl=1,
   keine reduzierte Bewegung, kein Datensparmodus, nicht in der App. Ersatz: Standbild in .stage-fallback (szene-logo). */
import {
  WebGLRenderer, PCFShadowMap, SRGBColorSpace, NeutralToneMapping, CanvasTexture, RepeatWrapping, LinearFilter,
  Scene, PerspectiveCamera, Mesh, Group, DirectionalLight, HemisphereLight, Vector3, PlaneGeometry, ShadowMaterial,
  MeshStandardMaterial, MeshBasicMaterial, PMREMGenerator,
} from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

const root = document.querySelector('[data-stage3d]');
const canvas = root && root.querySelector('canvas');
const GL1 = /[?&]gl=1/.test(location.search);
const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const isDark = () => document.documentElement.getAttribute('data-mode') === 'dark';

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
const LABEL = ['Steine zu einer Website bauen', 'Zurück zum Logo'];
const SAY = ['Die Steine bilden jetzt das Tessaro-Logo.', 'Die Steine bilden jetzt die Skizze einer Website.'];

const clamp01 = t => (t < 0 ? 0 : t > 1 ? 1 : t);
const inOutCubic = t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const inOutSine = t => -(Math.cos(Math.PI * t) - 1) / 2;
function rand(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

/* ---------- Schaumstoff: feine Poren, leicht wolkig, als Rauheit und Bump ---------- */
function foamTexture(size, seed) {
  const c = document.createElement('canvas'); c.width = c.height = size;
  const g = c.getContext('2d'), r = rand(seed);
  const d = g.createImageData(size, size);
  for (let i = 0; i < d.data.length; i += 4) { d.data[i] = d.data[i + 1] = d.data[i + 2] = 214 + (r() - 0.5) * 26; d.data[i + 3] = 255; }
  g.putImageData(d, 0, 0);
  // Poren: kleine dunkle Punkte, nahtlos (an den Rändern versetzt wiederholt)
  for (let k = 0; k < size * 7; k++) {
    const x = r() * size, y = r() * size, rad = 0.5 + r() * r() * 1.8;
    g.fillStyle = `rgba(60,60,60,${0.18 + r() * 0.35})`;
    for (const ox of [-size, 0, size]) for (const oy of [-size, 0, size]) {
      if (x + ox < -3 || x + ox > size + 3 || y + oy < -3 || y + oy > size + 3) continue;
      g.beginPath(); g.arc(x + ox, y + oy, rad, 0, Math.PI * 2); g.fill();
    }
  }
  const t = new CanvasTexture(c); t.wrapS = t.wrapT = RepeatWrapping; t.anisotropy = 4; return t;
}

/* ---------- Kontaktschatten: weicher Fleck unter jedem Stein ---------- */
let blobTex = null;
function contactShadow(w, d) {
  if (!blobTex) {
    const c = document.createElement('canvas'); c.width = c.height = 128;
    const g = c.getContext('2d');
    g.filter = 'blur(14px)'; g.fillStyle = '#000';
    g.beginPath(); g.roundRect ? g.roundRect(30, 30, 68, 68, 12) : g.rect(30, 30, 68, 68); g.fill();
    blobTex = new CanvasTexture(c); blobTex.minFilter = LinearFilter;
  }
  const m = new Mesh(new PlaneGeometry(1, 1), new MeshBasicMaterial({ color: 0, alphaMap: blobTex, transparent: true, depthWrite: false, opacity: 0.5 }));
  m.rotation.x = -Math.PI / 2; m.scale.set(w * 1.9, d * 1.9, 1); m.renderOrder = 1;
  return m;
}

/* ---------- Kartonplatte mit Fasern, Schneidraster und Passmarken ---------- */
function plateTexture(dark) {
  const W = 1024, H = Math.round(W * PD / PW);
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const g = c.getContext('2d'), r = rand(11);
  g.fillStyle = dark ? '#242832' : '#F1F0EC'; g.fillRect(0, 0, W, H);
  for (let k = 0; k < 2600; k++) {
    g.strokeStyle = dark ? `rgba(255,255,255,${0.012 + r() * 0.02})` : `rgba(80,70,55,${0.015 + r() * 0.025})`;
    g.lineWidth = 0.6 + r(); const x = r() * W, y = r() * H, a = r() * Math.PI, l = 3 + r() * 9;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke();
  }
  const px = W / PW, cx = W / 2, cz = H / 2;
  g.strokeStyle = dark ? 'rgba(232,235,242,.07)' : 'rgba(15,23,42,.1)'; g.lineWidth = 1.5;
  for (let k = -5; k <= 5; k += 2) {
    const x = cx + (k * U / 2) * px, z = cz + (k * U / 2) * px;
    g.beginPath(); g.moveTo(x, 18); g.lineTo(x, H - 18); g.stroke();
    g.beginPath(); g.moveTo(18, z); g.lineTo(W - 18, z); g.stroke();
  }
  g.strokeStyle = dark ? 'rgba(141,160,255,.5)' : 'rgba(51,85,255,.55)'; g.lineWidth = 2;
  for (const [x, y] of [[30, 30], [W - 30, 30], [30, H - 30], [W - 30, H - 30]]) {
    g.beginPath(); g.moveTo(x - 16, y); g.lineTo(x + 16, y); g.moveTo(x, y - 16); g.lineTo(x, y + 16); g.stroke();
  }
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.anisotropy = 8; return t;
}

/* ---------- Kamera in ein Zielrechteck einpassen (Zoom und View-Offset, Perspektive bleibt gleich) ---------- */
const _v = new Vector3();
function fitToBox(camera, points, W, H, box) {
  camera.zoom = 1; camera.clearViewOffset(); camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
  for (const p of points) {
    _v.copy(p).project(camera);
    const x = _v.x * W / 2, y = -_v.y * H / 2;
    minX = Math.min(minX, x); maxX = Math.max(maxX, x); minY = Math.min(minY, y); maxY = Math.max(maxY, y);
  }
  const s = Math.min(box.w / (maxX - minX), box.h / (maxY - minY));
  return { zoom: s, ox: s * (minX + maxX) / 2 - (box.x + box.w / 2 - W / 2), oy: s * (minY + maxY) / 2 - (box.y + box.h / 2 - H / 2) };
}

function init() {
  let renderer;
  try { renderer = new WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' }); }
  catch (e) { return; }
  const glc = renderer.getContext();
  const dbg = glc.getExtension('WEBGL_debug_renderer_info');
  const rname = dbg ? String(glc.getParameter(dbg.UNMASKED_RENDERER_WEBGL)) : '';
  // ?gl=1 erzwingt die Szene (nur für Screenshots in Testumgebungen)
  if ((!GL1 && /swiftshader|llvmpipe|software|basic render/i.test(rname)) || (navigator.connection && navigator.connection.saveData)) { renderer.dispose(); return; }
  let dpr = Math.min(window.devicePixelRatio || 1, 1.75);
  renderer.setPixelRatio(dpr);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = PCFShadowMap;
  renderer.outputColorSpace = SRGBColorSpace; renderer.toneMapping = NeutralToneMapping; renderer.toneMappingExposure = 1;

  const scene = new Scene();
  // Weiches Studio-Umgebungslicht (RoomEnvironment, ohne Ladevorgang)
  const pm = new PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; pm.dispose();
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
  const plateShadow = contactShadow(PW * 0.62, PD * 0.62); plateShadow.position.y = -PT + 0.002; scene.add(plateShadow);

  /* Steine */
  const foam = foamTexture(256, 5); foam.repeat.set(1.2, 1.2);
  const geo = new RoundedBoxGeometry(1, 1, 1, 4, 0.075);
  const stones = COLOR.map((c, i) => {
    const mat = new MeshStandardMaterial({ roughness: 0.88, metalness: 0, roughnessMap: foam, bumpMap: foam, bumpScale: 0.35, envMapIntensity: 0.55 });
    const mesh = new Mesh(geo, mat); mesh.castShadow = true; mesh.receiveShadow = true;
    const grp = new Group(); grp.add(mesh); scene.add(grp);
    const cs = contactShadow(1, 1); scene.add(cs);
    const k = ORDER.indexOf(i);
    const rnd = (a, b) => a + ((Math.sin(i * 91.7 + b * 13.1) + 1) / 2) * (b - a);
    return {
      i, c, k, mesh, grp, mat, cs,
      t0: 0.45 + k * 0.17,                                      // Abwurfzeit
      y: 2.3 + rnd(0, 0.5), vy: 0,                              // Unterkante über der Platte
      dx: rnd(-0.1, 0.1), vx: 0, dz: rnd(-0.1, 0.1), vz: 0,     // Versatz zum Rasterplatz
      rx: rnd(-0.16, 0.16), wx: 0, rz: rnd(-0.16, 0.16), wz: 0, // Neigung
      landed: false, morphT: 0, morphFrom: 0, morphStart: -1, morphDir: 0, fade: null, rest: false,
    };
  });

  /* Hell/Dunkel: Farben, Platte und Schatten folgen dem Schalter live */
  let dark = false, shadowA = 0.5, loop = null;
  const paint = () => {
    dark = isDark();
    const pal = { blue: '#3355FF', orange: '#FF8A3D', grey: dark ? '#3A3F4B' : '#E2E6EE' };
    for (const s of stones) s.mat.color.set(pal[s.c]);
    if (plateMat.map) plateMat.map.dispose();
    plateMat.map = plateTexture(dark); plateMat.needsUpdate = true;
    table.material.opacity = dark ? 0.38 : 0.2;
    plateShadow.material.opacity = dark ? 0.6 : 0.28;
    hemi.intensity = dark ? 0.2 : 0.3;
    key.intensity = dark ? 3.8 : 3.6;
    scene.environmentIntensity = dark ? 0.2 : 0.26;
    shadowA = dark ? 0.75 : 0.5;
    dirty = true; loop && loop.kick();
  };

  /* Kamera: zwei Ansichten, jeweils in die Bühnenfläche neben der Überschrift eingepasst */
  const POSE = [
    { az: 0.5, pol: 0.92, r: 15, look: new Vector3(0, 0, 0.05) },  // Logo
    { az: 0.2, pol: 0.62, r: 15, look: new Vector3(0, 0, 0.1) },   // Maquette (fast Draufsicht)
  ];
  const fitPts = [];
  for (const x of [-PW / 2, PW / 2]) for (const z of [-PD / 2, PD / 2]) for (const y of [-PT, 0]) fitPts.push(new Vector3(x, y, z));
  for (const L of [LOGO, MAQ]) for (const p of L) for (const sx of [-1, 1]) for (const sz of [-1, 1]) fitPts.push(new Vector3(p.x + sx * p.w / 2, p.h + 0.15, p.z + sz * p.d / 2));
  const fits = [null, null];
  const section = root.closest('section');
  const copy = section && section.querySelector('.hs-copy');
  const h1 = copy && copy.querySelector('h1');
  const btn = root.querySelector('.hs-toggle');
  const live = section && section.querySelector('[data-live]');
  let W = 1, H = 1;
  const setPose = (p, ox = 0, oy = 0) => {
    const az = p.az + ox, pol = p.pol + oy;
    camera.position.set(p.look.x + p.r * Math.sin(pol) * Math.sin(az), p.look.y + p.r * Math.cos(pol), p.look.z + p.r * Math.sin(pol) * Math.cos(az));
    camera.lookAt(p.look); camera.updateMatrixWorld();
  };
  const resize = () => {
    const r = root.getBoundingClientRect(); W = r.width; H = r.height;
    renderer.setSize(W, H, false); camera.aspect = W / H;
    const tb = btn && btn.getBoundingClientRect();
    const btnTop = tb && tb.height ? tb.top - r.top : H - 72;
    const cr = copy ? copy.getBoundingClientRect() : { left: r.left + 20, right: r.right - 20 };
    let box;
    if (window.innerWidth >= 1024 && h1) {
      // Breit: rechts neben dem tatsächlichen Ende der Überschrift (nicht dem Kasten), nie darüber, auch bei 1920 px
      const rg = document.createRange(); rg.selectNodeContents(h1);
      const x0 = rg.getBoundingClientRect().right - r.left + 40;
      const x1 = W - Math.max(24, (r.right - cr.right) * 0.4);
      box = { x: x0, y: 32, w: Math.max(40, x1 - x0), h: Math.max(40, btnTop - 20 - 32) };
    } else {
      // Schmal: Bühne oben über dem Text, unten Platz für den Knopf
      const g = cr.left - r.left;
      box = { x: g, y: 12, w: W - 2 * g, h: Math.max(40, btnTop - 20 - 12) };
    }
    for (const k of [0, 1]) { setPose(POSE[k]); fits[k] = fitToBox(camera, fitPts, W, H, box); }
    dirty = true; loop && loop.kick();
  };

  /* Zustand */
  let mode = 0, camT = 0, camFrom = 0, camStart = -1;     // 0 Logo, 1 Maquette
  let dirty = true, tStart = -1, now = 0;
  let px = 0, py = 0; const cam = { x: 0, vx: 0, y: 0, vy: 0 };

  const toggle = () => {
    mode = mode ? 0 : 1;
    if (btn) btn.textContent = LABEL[mode];
    if (live) live.textContent = SAY[mode];
    for (const s of stones) {
      s.morphFrom = s.morphT; s.morphStart = now + (mode ? s.k : 8 - s.k) * 0.1; s.morphDir = mode;
      s.landed = true; s.rest = false; s.y = Math.max(s.y, 0); s.dx = s.dz = s.rx = s.rz = 0;
    }
    camFrom = camT; camStart = now;
    dirty = true; loop.kick();
  };
  // Klick auf die Bühne oder den Knopf (der Klick des Knopfs steigt zur Bühne auf); Scrollen ändert nichts
  root.addEventListener('click', toggle);
  root.addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse') return;
    const r = root.getBoundingClientRect(); px = (e.clientX - r.left) / r.width - 0.5; py = (e.clientY - r.top) / r.height - 0.5; loop.kick();
  });
  root.addEventListener('pointerleave', () => { px = py = 0; loop.kick(); });

  const SUB = 1 / 480;
  const physics = (s, dt) => {
    // Fall mit Schwerkraft, Kontakt als weiche Feder (Schaumstoff gibt nach und federt gedämpft zurück)
    for (let t = 0; t < dt; t += SUB) {
      const h = Math.min(SUB, dt - t);
      let a = -24;
      if (s.y < 0) { a += -5200 * s.y - 62 * s.vy; s.landed = true; }
      s.vy += a * h; s.y += s.vy * h;
      if (s.landed) {
        // Einrasten: Versatz und Neigung federn auf das Raster zurück (leichtes Überschwingen)
        s.vx += (-140 * s.dx - 15 * s.vx) * h; s.dx += s.vx * h; s.vz += (-140 * s.dz - 15 * s.vz) * h; s.dz += s.vz * h;
        s.wx += (-320 * s.rx - 16 * s.wx) * h; s.rx += s.wx * h; s.wz += (-320 * s.rz - 16 * s.wz) * h; s.rz += s.wz * h;
      }
    }
  };
  const settled = s => s.landed && Math.abs(s.vy) < 0.01 && Math.abs(s.y + 24 / 5200) < 0.003 && Math.abs(s.vx) + Math.abs(s.vz) + Math.abs(s.wx) + Math.abs(s.wz) < 0.004 && Math.abs(s.dx) + Math.abs(s.dz) + Math.abs(s.rx) + Math.abs(s.rz) < 0.003;

  const place = () => {
    for (const s of stones) {
      // Umbau in drei Takten: anheben (und Form ändern), in eigener Flughöhe verschieben, absetzen
      const A = LOGO[s.i], B = MAQ[s.i], T = s.morphT;
      const m = inOutCubic(clamp01((T - 0.18) / 0.64)), f = inOutCubic(clamp01((T - 0.08) / 0.5));
      const x = A.x + (B.x - A.x) * m + s.dx, z = A.z + (B.z - A.z) * m + s.dz;
      const w = A.w + (B.w - A.w) * f, d = A.d + (B.d - A.d) * f, hh = A.h + (B.h - A.h) * f;
      const lift = inOutSine(clamp01(T / 0.22)) * inOutSine(clamp01((1 - T) / 0.22)) * (0.6 + (s.k % 3) * 0.42);
      // Stauchen beim Aufprall: Höhe gibt nach, Grundfläche wölbt sich leicht
      const sq = clamp01(1 + Math.min(0, s.y) / hh), bulge = 1 + (1 - sq) * 0.35;
      const yb = Math.max(0, s.y) + lift;
      s.grp.position.set(x, yb, z);
      s.grp.rotation.set(s.rx, Math.sin(Math.PI * T) * (s.morphDir ? 0.12 : -0.12), s.rz);
      s.mesh.scale.set(w * bulge, hh * sq, d * bulge);
      s.mesh.position.y = hh * sq / 2;
      const up = clamp01(yb / 3.2);
      s.cs.position.set(x, 0.003, z);
      s.cs.scale.set(w * (1.7 + up * 1.4), d * (1.7 + up * 1.4), 1);
      s.cs.material.opacity = shadowA * (1 - up) * (s.grp.visible ? 1 : 0);
      s.mat.opacity = s.fade == null ? 1 : s.fade;
    }
    // Kamera zwischen den Ansichten, Maus neigt nur sehr leicht
    const c = inOutCubic(camT), pa = POSE[0], pb = POSE[1];
    setPose({ az: pa.az + (pb.az - pa.az) * c, pol: pa.pol + (pb.pol - pa.pol) * c, r: pa.r, look: pa.look.clone().lerp(pb.look, c) }, cam.x * 0.07, cam.y * 0.05);
    const fa = fits[0], fb = fits[1];
    camera.zoom = fa.zoom + (fb.zoom - fa.zoom) * c;
    camera.setViewOffset(W, H, fa.ox + (fb.ox - fa.ox) * c, fa.oy + (fb.oy - fa.oy) * c, W, H);
    camera.updateProjectionMatrix();
  };

  const step = (dt, t, final) => {
    now = t; if (tStart < 0) tStart = t;
    const el = t - tStart;
    let busy = false;
    for (const s of stones) {
      if (el < s.t0) { s.grp.visible = false; busy = true; continue; }
      if (!s.grp.visible) { s.grp.visible = true; s.fade = 0; s.mat.transparent = true; s.mat.needsUpdate = true; }
      if (s.fade != null) { s.fade = Math.min(1, s.fade + dt / 0.22); if (s.fade >= 1) { s.fade = null; s.mat.transparent = false; s.mat.opacity = 1; s.mat.needsUpdate = true; } busy = true; }
      if (s.morphStart >= 0) {
        const p = clamp01((t - s.morphStart) / 1.15);
        s.morphT = s.morphFrom + (s.morphDir - s.morphFrom) * p;
        if (p >= 1) { s.morphStart = -1; s.vy = -2.6; s.y = 0; s.rest = false; } // Landung: kurz einfedern
        busy = true;
      }
      if (s.rest) continue;
      physics(s, dt);
      if (!settled(s)) busy = true; else { s.y = s.vy = s.vx = s.vz = s.wx = s.wz = s.dx = s.dz = s.rx = s.rz = 0; s.rest = true; dirty = true; }
    }
    if (camStart >= 0) { const p = clamp01((t - camStart) / 2.1); camT = camFrom + (mode - camFrom) * inOutSine(p); if (p >= 1) camStart = -1; busy = true; }
    // Mausneigung als gedämpfte Feder
    cam.vx += (-60 * (cam.x - px) - 14 * cam.vx) * dt; cam.x += cam.vx * dt;
    cam.vy += (-60 * (cam.y - py) - 14 * cam.vy) * dt; cam.y += cam.vy * dt;
    if (Math.abs(cam.x - px) + Math.abs(cam.y - py) + Math.abs(cam.vx) + Math.abs(cam.vy) > 0.0006) busy = true;
    if ((busy || dirty) && final) { place(); renderer.render(scene, camera); dirty = false; }
    return busy;
  };

  /* Schleife: zeichnet nur bei Sichtbarkeit und solange sich etwas bewegt; bricht bei zu langsamer Grafik ab */
  let running = false, raf = 0, visible = true, last = 0, wake = true, dead = false, io = null;
  let acc = 0, n = 0, checked = 0, slow = 0;
  const halt = () => { running = false; if (raf) cancelAnimationFrame(raf); raf = 0; };
  const stop = () => { dead = true; halt(); if (io) io.disconnect(); root.classList.remove('is-live'); if (btn) btn.hidden = true; };
  const frame = time => {
    raf = 0;
    if (!running) return;
    if (last) {
      const gap = time - last;
      // Ersatzbild statt ruckelnder Szene: mehr als 10 von 40 Bildern über 50 ms
      if (!GL1 && checked < 40) { checked++; if (gap > 50 && ++slow > 10) { stop(); return; } }
      acc += gap; n++;
      // dauerhaft langsame Bilder: Pixelverhältnis senken
      if (n === 45) { if (acc / n > 26 && dpr > 1 && !GL1) { dpr = Math.max(1, dpr - 0.375); renderer.setPixelRatio(dpr); resize(); } acc = 0; n = 0; }
    }
    // lange Bilder in Teilschritte zerlegen: Tempo bleibt echt, Federn bleiben stabil
    const dt = last ? Math.min((time - last) / 1000, 0.25) : 1 / 60;
    last = time;
    const ns = Math.max(1, Math.ceil(dt * 60));
    let busy = false;
    for (let i = 0; i < ns; i++) busy = step(dt / ns, time / 1000 - (ns - 1 - i) * dt / ns, i === ns - 1) || busy;
    if (busy || wake) { wake = false; raf = requestAnimationFrame(frame); }
    else { running = false; last = 0; }
  };
  loop = {
    kick() { wake = true; if (!dead && visible && !document.hidden && !running) { running = true; last = 0; raf = requestAnimationFrame(frame); } },
  };
  io = new IntersectionObserver(en => { visible = en[0].isIntersecting; if (visible) loop.kick(); else halt(); });
  io.observe(root);
  document.addEventListener('visibilitychange', () => { if (document.hidden) halt(); else loop.kick(); });
  new MutationObserver(paint).observe(document.documentElement, { attributes: true, attributeFilter: ['data-mode'] });

  paint();
  if (btn) { btn.hidden = false; btn.textContent = LABEL[0]; }
  resize();
  let to; window.addEventListener('resize', () => { clearTimeout(to); to = setTimeout(resize, 120); });
  if (document.fonts) document.fonts.ready.then(resize);
  place();
  renderer.compile(scene, camera);
  root.classList.add('is-live');
  loop.kick();
}

if (root && canvas && !reduce && !window.Capacitor) init();
