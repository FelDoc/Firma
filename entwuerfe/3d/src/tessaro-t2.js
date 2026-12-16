/* Tessaro Entwurf T2 „Bühne mit Licht“
   Die neun Steine schweben leicht versetzt über der Platte in einem Lichtkegel (Spotlicht, Billboard-Nebel, Staub).
   Die Formation neigt sich zur Maus, der Stein unter dem Zeiger hebt sich. Beim Scrollen oder per Klick/Knopf senkt sich
   der orange Stein auf die Platte und zieht wie ein Plotterkopf den Bauplan einer Website (feine blaue Linien).
   Reduzierte Bewegung: ruhendes Bild mit fertigem Bauplan, keine Mausreaktion. */
import {
  Scene, PerspectiveCamera, Mesh, Group, SpotLight, HemisphereLight, Vector3, Vector2, PlaneGeometry, ShadowMaterial,
  MeshStandardMaterial, CanvasTexture, SRGBColorSpace, NeutralToneMapping, Sprite, SpriteMaterial,
  DoubleSide, CustomBlending, SrcAlphaFactor, OneFactor, ZeroFactor, BufferGeometry, CylinderGeometry, Float32BufferAttribute, ShaderMaterial, Color, Points, PointsMaterial, Raycaster,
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

const S = 1, G = 0.16, U = S + G, HL = 0.6;
const PW = 5.6, PD = 4.6, PT = 0.1;
const COLOR = ['blue', 'blue', 'orange', 'grey', 'blue', 'grey', 'grey', 'blue', 'grey'];
const ORANGE = 2;
const ZOFF = -0.25; // Formation etwas nach hinten, damit der Bauplan vorn sichtbar bleibt

/* ---------- Bauplan: Striche in Zeichenreihenfolge (x, z auf der Platte) ---------- */
const rect = (x0, z0, x1, z1) => [[x0, z0], [x1, z0], [x1, z1], [x0, z1], [x0, z0]];
const PLAN = [
  { w: 0.02, pts: rect(-2.45, -1.95, 2.45, 1.95) },                 // Seitenrahmen
  { w: 0.014, pts: [[-2.45, -1.5], [2.45, -1.5]] },                 // Kopfzeile
  { w: 0.014, pts: rect(-2.25, -1.8, -1.95, -1.62) },               // Logo
  { w: 0.014, pts: [[0.95, -1.71], [1.25, -1.71]] },                // Navigation
  { w: 0.014, pts: [[1.4, -1.71], [1.7, -1.71]] },
  { w: 0.014, pts: [[1.85, -1.71], [2.25, -1.71]] },
  { w: 0.014, pts: rect(-2.25, -1.25, -0.3, -0.88) },               // Überschrift
  { w: 0.014, pts: rect(-2.25, -0.76, -0.75, -0.42) },
  { w: 0.011, pts: [[-2.25, -0.2], [-0.5, -0.2]] },                 // Text
  { w: 0.011, pts: [[-2.25, -0.02], [-0.8, -0.02]] },
  { w: 0.011, pts: [[-2.25, 0.16], [-1.1, 0.16]] },
  { w: 0.014, pts: rect(-2.25, 0.46, -1.35, 0.76) },                // Knopf
  { w: 0.014, pts: rect(0.05, -1.25, 2.25, 0.76) },                 // Bildfläche
  { w: 0.009, pts: [[0.05, -1.25], [2.25, 0.76]] },
  { w: 0.009, pts: [[0.05, 0.76], [2.25, -1.25]] },
  { w: 0.014, pts: rect(-2.25, 1.05, -0.8, 1.72) },                 // drei Karten
  { w: 0.014, pts: rect(-0.68, 1.05, 0.68, 1.72) },
  { w: 0.014, pts: rect(0.8, 1.05, 2.25, 1.72) },
  { w: 0.008, dash: 1, pts: [[-2.45, 2.18], [2.45, 2.18]] },        // Maßkette unten
  { w: 0.008, pts: [[-2.45, 2.08], [-2.45, 2.28]] },
  { w: 0.008, pts: [[2.45, 2.08], [2.45, 2.28]] },
  { w: 0.008, dash: 1, pts: [[2.68, -1.95], [2.68, 1.95]] },        // Maßkette rechts
  { w: 0.008, pts: [[2.58, -1.95], [2.78, -1.95]] },
  { w: 0.008, pts: [[2.58, 1.95], [2.78, 1.95]] },
];

function buildPlan() {
  // Pfad des Plotterkopfs: Striche und Leerfahrten, normiert auf 0..1
  const path = []; let L = 0, prev = null;
  for (const s of PLAN) {
    const p0 = s.pts[0];
    if (prev) { const d = Math.hypot(p0[0] - prev[0], p0[1] - prev[1]); path.push({ a: prev, b: p0, l0: L, l: d * 0.6, draw: false }); L += d * 0.6; }
    for (let i = 1; i < s.pts.length; i++) {
      const a = s.pts[i - 1], b = s.pts[i], d = Math.hypot(b[0] - a[0], b[1] - a[1]);
      path.push({ a, b, l0: L, l: d, draw: true, w: s.w, dash: s.dash || 0 }); L += d;
    }
    prev = s.pts[s.pts.length - 1];
  }
  const pos = [], u = [], dist = [], dash = [], idx = [];
  let n = 0;
  for (const seg of path) {
    if (!seg.draw) continue;
    const [ax, az] = seg.a, [bx, bz] = seg.b;
    const dx = bx - ax, dz = bz - az, len = Math.hypot(dx, dz), nx = -dz / len * seg.w / 2, nz = dx / len * seg.w / 2;
    // kleine Verlängerung, damit Ecken geschlossen sind
    const ex = dx / len * seg.w / 2, ez = dz / len * seg.w / 2;
    const v = [[ax - ex + nx, az - ez + nz], [ax - ex - nx, az - ez - nz], [bx + ex - nx, bz + ez - nz], [bx + ex + nx, bz + ez + nz]];
    const uu = [seg.l0, seg.l0, seg.l0 + seg.l, seg.l0 + seg.l];
    const dd = [0, 0, len, len];
    for (let k = 0; k < 4; k++) { pos.push(v[k][0], 0, v[k][1]); u.push(uu[k] / L); dist.push(dd[k]); dash.push(seg.dash); }
    idx.push(n, n + 1, n + 2, n, n + 2, n + 3); n += 4;
  }
  const g = new BufferGeometry();
  g.setAttribute('position', new Float32BufferAttribute(pos, 3));
  g.setAttribute('u', new Float32BufferAttribute(u, 1));
  g.setAttribute('dist', new Float32BufferAttribute(dist, 1));
  g.setAttribute('dash', new Float32BufferAttribute(dash, 1));
  g.setIndex(idx);
  const mat = new ShaderMaterial({
    uniforms: { progress: { value: 0 }, color: { value: new Color('#3355FF') }, opacity: { value: 1 } },
    vertexShader: `attribute float u; attribute float dist; attribute float dash; varying float vU; varying float vD; varying float vDash;
      void main(){ vU = u; vD = dist; vDash = dash; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform float progress; uniform vec3 color; uniform float opacity; varying float vU; varying float vD; varying float vDash;
      void main(){ if (vU > progress) discard; if (vDash > 0.5 && fract(vD * 7.0) > 0.55) discard;
        gl_FragColor = vec4(color, opacity);
        #include <colorspace_fragment>
      }`,
    transparent: true, depthWrite: false, side: DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
  });
  const mesh = new Mesh(g, mat); mesh.position.y = 0.002; mesh.renderOrder = 2;
  const at = q => { // Lage des Kopfs bei Fortschritt q
    const l = q * L;
    for (const s of path) if (l <= s.l0 + s.l + 1e-6) { const t = s.l ? clamp01((l - s.l0) / s.l) : 1; return { x: s.a[0] + (s.b[0] - s.a[0]) * t, z: s.a[1] + (s.b[1] - s.a[1]) * t, draw: s.draw, t, dx: s.b[0] - s.a[0], dz: s.b[1] - s.a[1] }; }
    const s = path[path.length - 1]; return { x: s.b[0], z: s.b[1], draw: true, t: 1, dx: 0, dz: 0 };
  };
  return { mesh, mat, at, start: path[0].a };
}

/* Weicher, leicht wolkiger Nebel für die Lichtkegel-Billboards */
function fogTexture() {
  const N = 256, c = document.createElement('canvas'); c.width = c.height = N;
  const g = c.getContext('2d');
  const gr = g.createRadialGradient(N / 2, N / 2, 0, N / 2, N / 2, N / 2);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.35, 'rgba(255,255,255,.55)'); gr.addColorStop(0.7, 'rgba(255,255,255,.14)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, N, N);
  g.globalCompositeOperation = 'destination-out';
  let s = 3; const r = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  for (let k = 0; k < 90; k++) { const x = r() * N, y = r() * N, rad = 10 + r() * 40; const q = g.createRadialGradient(x, y, 0, x, y, rad); q.addColorStop(0, `rgba(0,0,0,${0.12 + r() * 0.18})`); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(x - rad, y - rad, rad * 2, rad * 2); }
  const t = new CanvasTexture(c); return t;
}

function plateTexture(dark) {
  const W = 1024, H = Math.round(W * PD / PW);
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const g = c.getContext('2d');
  g.fillStyle = dark ? '#1C2028' : '#F2F1ED'; g.fillRect(0, 0, W, H);
  let s = 19; const r = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  for (let k = 0; k < 2400; k++) {
    g.strokeStyle = dark ? `rgba(255,255,255,${0.01 + r() * 0.018})` : `rgba(80,70,55,${0.012 + r() * 0.022})`;
    g.lineWidth = 0.6 + r(); const x = r() * W, y = r() * H, a = r() * Math.PI, l = 3 + r() * 9;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke();
  }
  // Millimeterraster, sehr fein
  const px = W / PW;
  g.strokeStyle = dark ? 'rgba(232,235,242,.035)' : 'rgba(15,23,42,.045)'; g.lineWidth = 1;
  for (let x = 0; x <= PW; x += 0.2) { g.beginPath(); g.moveTo(x * px, 0); g.lineTo(x * px, H); g.stroke(); }
  for (let z = 0; z <= PD; z += 0.2) { g.beginPath(); g.moveTo(0, z * px); g.lineTo(W, z * px); g.stroke(); }
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.anisotropy = 8; return t;
}

function init() {
  const renderer = makeRenderer(canvas);
  if (!renderer) return;
  let loop = null;
  renderer.toneMapping = NeutralToneMapping;
  const scene = new Scene();
  scene.environment = studioEnvironment(renderer);
  const camera = new PerspectiveCamera(30, 1, 0.1, 100);

  const hemi = new HemisphereLight(0xffffff, 0x8a8f99, 0.5); scene.add(hemi);
  const spot = new SpotLight(0xfff2e2, 6, 0, 0.36, 0.8, 0);
  spot.position.set(1.4, 10, -1.9); spot.target.position.set(0, 0, ZOFF * 0.5);
  spot.castShadow = true; spot.shadow.mapSize.set(1024, 1024); spot.shadow.radius = 3;
  spot.shadow.bias = -0.0002; spot.shadow.normalBias = 0.02; spot.shadow.camera.near = 5; spot.shadow.camera.far = 14;
  scene.add(spot, spot.target);

  const table = new Mesh(new PlaneGeometry(40, 40), new ShadowMaterial({ opacity: 0.18 }));
  table.rotation.x = -Math.PI / 2; table.position.y = -PT; table.receiveShadow = true; scene.add(table);
  const plateMat = new MeshStandardMaterial({ roughness: 0.96, metalness: 0, envMapIntensity: 0.4 });
  const plate = new Mesh(new RoundedBoxGeometry(PW, PT, PD, 2, 0.02), plateMat);
  plate.position.y = -PT / 2; plate.receiveShadow = true; plate.castShadow = true; scene.add(plate);
  const plateShadow = contactShadow(PW * 0.6, PD * 0.6); plateShadow.position.y = -PT + 0.002; scene.add(plateShadow);

  const plan = buildPlan(); scene.add(plan.mesh);

  /* Steine: schwebend, leicht versetzt (Welle diagonal durch das Raster) */
  const foam = foamTexture(256, 9); foam.repeat.set(1.2, 1.2);
  const geo = new RoundedBoxGeometry(1, 1, 1, 4, 0.075);
  const formation = new Group(); formation.position.z = ZOFF; scene.add(formation);
  const stones = COLOR.map((c, i) => {
    const mat = foamMaterial(foam, 0xffffff);
    const mesh = new Mesh(geo, mat); mesh.castShadow = true; mesh.receiveShadow = true; mesh.scale.set(S, HL, S);
    mesh.userData.i = i;
    const grp = new Group(); grp.add(mesh); formation.add(grp);
    const cs = contactShadow(1, 1); scene.add(cs);
    const col = i % 3, row = Math.floor(i / 3);
    const h = Math.sin(i * 12.9898) * 43758.5453; const jit = h - Math.floor(h);
    return {
      i, c, mesh, grp, mat, cs,
      bx: (col - 1) * U + (jit - 0.5) * 0.06, bz: (row - 1) * U + ((jit * 7) % 1 - 0.5) * 0.06,
      by: 0.92 + (col + (2 - row)) * 0.08 + jit * 0.1, ry: (jit - 0.5) * 0.08, ph: jit * 6.28,
      lift: { x: 0, v: 0 },
    };
  });

  /* Lichtkegel als Billboard-Nebel und Staub */
  const fogTex = fogTexture();
  // Licht addieren, ohne die Deckkraft der Zeichenfläche zu erhöhen (Hintergrund bleibt sichtbar)
  const addLight = { blending: CustomBlending, blendSrc: SrcAlphaFactor, blendDst: OneFactor, blendSrcAlpha: ZeroFactor, blendDstAlpha: OneFactor };
  const beam = new Group(); scene.add(beam);
  const apex = spot.position.clone(), foot = new Vector3(0, 0.1, ZOFF * 0.5);
  const sprites = [];
  for (let k = 0; k < 11; k++) {
    const t = 0.12 + (k / 10) * 0.86;
    const m = new SpriteMaterial({ map: fogTex, transparent: true, depthWrite: false, ...addLight, color: 0xfff0dc, opacity: 0.05 });
    const sp = new Sprite(m);
    const p = apex.clone().lerp(foot, t); sp.position.copy(p);
    const rad = Math.tan(0.36) * apex.distanceTo(p) * 1.25 + 0.2;
    sp.scale.set(rad * 2, rad * 2.3, 1); sp.material.rotation = k * 1.7;
    sp.userData = { t, rad }; sp.renderOrder = 3; beam.add(sp); sprites.push(sp);
  }
  // Kegelkörper: hell zur Mitte, weich zu den Rändern und zum Boden (additiv, nur Dunkelmodus)
  const coneH = apex.distanceTo(foot), coneR = Math.tan(0.36) * coneH * 1.05;
  const coneGeo = new CylinderGeometry(0.08, coneR, coneH, 48, 12, true); coneGeo.translate(0, -coneH / 2, 0);
  const cone = new Mesh(coneGeo, new ShaderMaterial({
    uniforms: { strength: { value: 0.12 }, len: { value: coneH } },
    vertexShader: `varying vec3 vN; varying vec3 vV; varying float vH; uniform float len;
      void main(){ vec4 mv = modelViewMatrix * vec4(position, 1.0); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); vH = -position.y / len; gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `varying vec3 vN; varying vec3 vV; varying float vH; uniform float strength;
      void main(){ float f = pow(abs(dot(normalize(vN), normalize(vV))), 2.2); float h = smoothstep(0.0, 0.22, vH) * (1.0 - smoothstep(0.45, 0.98, vH));
        gl_FragColor = vec4(vec3(1.0, 0.94, 0.86) * f * h * strength, 1.0); }`,
    transparent: true, depthWrite: false, side: DoubleSide, ...addLight,
  }));
  cone.position.copy(apex); cone.lookAt(foot); cone.rotateX(-Math.PI / 2); cone.renderOrder = 3; scene.add(cone);
  const NM = 140, mp = new Float32Array(NM * 3), seeds = [];
  for (let k = 0; k < NM; k++) { const a = Math.random() * 6.283, t = 0.15 + Math.random() * 0.8, r = Math.sqrt(Math.random()); seeds.push({ a, t, r, s: 0.02 + Math.random() * 0.05 }); }
  const motesGeo = new BufferGeometry(); motesGeo.setAttribute('position', new Float32BufferAttribute(mp, 3));
  const motes = new Points(motesGeo, new PointsMaterial({ color: 0xffe9cc, size: 2.0, sizeAttenuation: false, transparent: true, opacity: 0.5, depthWrite: false, ...addLight }));
  motes.renderOrder = 4; scene.add(motes);
  const placeMotes = t => {
    for (let k = 0; k < NM; k++) {
      const s = seeds[k]; const tt = ((s.t + t * s.s * 0.12) % 0.85) + 0.12;
      const p = apex.clone().lerp(foot, tt); const rad = Math.tan(0.36) * apex.distanceTo(p) * 0.85 * s.r;
      mp[k * 3] = p.x + Math.cos(s.a + t * 0.05) * rad; mp[k * 3 + 1] = p.y; mp[k * 3 + 2] = p.z + Math.sin(s.a + t * 0.05) * rad;
    }
    motesGeo.attributes.position.needsUpdate = true;
  };

  /* Farben und Stimmung je Modus */
  let dark = false;
  setupTheme(d => {
    dark = d;
    const pal = { blue: '#3355FF', orange: '#FF8A3D', grey: d ? '#3A3F4B' : '#E2E6EE' };
    for (const s of stones) s.mat.color.set(pal[s.c]);
    if (plateMat.map) plateMat.map.dispose();
    plateMat.map = plateTexture(d); plateMat.needsUpdate = true;
    plan.mat.uniforms.color.value.set(d ? '#7F95FF' : '#3355FF');
    hemi.intensity = d ? 0.05 : 0.55;
    scene.environmentIntensity = d ? 0.07 : 0.32;
    spot.intensity = d ? 7.5 : 3.6; spot.shadow.intensity = d ? 0.55 : 0.5;
    table.material.opacity = d ? 0.5 : 0.16;
    plateShadow.material.opacity = d ? 0.7 : 0.25;
    for (const sp of sprites) { sp.material.color.set(d ? 0xfff0dc : 0xffffff); sp.material.opacity = d ? 0.085 * (0.5 + 0.5 * (1 - sp.userData.t)) : 0.04 * (1 - sp.userData.t * 0.6); sp.material.needsUpdate = true; }
    motes.visible = d; beam.visible = d; cone.visible = d;
    loop && loop.kick();
  });

  /* Kamera */
  const look = new Vector3(0, 0.5, 0.05);
  const POSE = { az: -0.36, pol: 1.04, r: 15 };
  const fitPts = [];
  for (const x of [-PW / 2, PW / 2]) for (const z of [-PD / 2, PD / 2]) for (const y of [-PT, 0]) fitPts.push(new Vector3(x, y, z));
  for (const s of stones) for (const sx of [-0.6, 0.6]) for (const sz of [-0.6, 0.6]) fitPts.push(new Vector3(s.bx + sx, s.by + HL + 0.45, s.bz + ZOFF + sz));
  let W = 1, H = 1, fit = null;
  const setPose = (ox = 0, oy = 0) => {
    const az = POSE.az + ox, pol = POSE.pol + oy;
    camera.position.set(look.x + POSE.r * Math.sin(pol) * Math.sin(az), look.y + POSE.r * Math.cos(pol), look.z + POSE.r * Math.sin(pol) * Math.cos(az));
    camera.lookAt(look); camera.updateMatrixWorld();
  };
  const resize = () => {
    W = hero.clientWidth; H = hero.clientHeight;
    renderer.setSize(W, H, false); camera.aspect = W / H;
    const r = rectIn(box, canvas);
    const wide = W >= 1024, bh = 64;
    const x0 = wide ? r.x + 8 : r.x, x1 = wide ? W - 20 : r.x + r.w;
    const y0 = wide ? 40 : r.y + 4, y1 = wide ? H - 28 - bh : r.y + r.h - bh;
    setPose(); fit = fitToBox(camera, fitPts, W, H, { x: x0, y: y0, w: x1 - x0, h: y1 - y0 });
    dirty = true; loop && loop.kick();
  };

  /* Zustand */
  let dirty = true, progress = 0, clickGoal = 0, scrollGoal = 0, pen = { x: 0, v: 0 }, idleAt = 0, amp = reduceMotion ? 0 : 1;
  const tilt = { x: 0, vx: 0, z: 0, vz: 0 }; let px = 0, py = 0, hovered = -1, pointerIn = false;
  const ray = new Raycaster(), ndc = new Vector2();
  const goal = () => Math.max(clickGoal, scrollGoal);
  const syncBtn = () => {
    if (!btn) return; const on = goal() >= 0.999;
    if (btn.getAttribute('aria-pressed') !== String(on)) { btn.setAttribute('aria-pressed', String(on)); btn.textContent = on ? 'Bauplan wegwischen' : 'Bauplan zeichnen'; }
  };

  const toggle = () => {
    clickGoal = goal() >= 0.999 ? 0 : 1; if (clickGoal === 0) scrollGoal = 0;
    syncBtn();
    announce(clickGoal ? 'Der orange Stein zeichnet den Bauplan einer Website auf die Platte.' : 'Der Bauplan wird entfernt.');
    if (reduceMotion) progress = clickGoal;
    idleAt = now; dirty = true; loop.kick();
  };
  if (btn) { btn.hidden = false; btn.addEventListener('click', e => { e.stopPropagation(); toggle(); }); }
  box.addEventListener('click', e => { if (e.target !== btn) toggle(); });
  hero.addEventListener('click', e => { if (hovered >= 0 && !box.contains(e.target) && !e.target.closest('a,button')) toggle(); });
  if (!reduceMotion) {
    hero.addEventListener('pointermove', e => {
      const r = hero.getBoundingClientRect();
      px = (e.clientX - r.left) / r.width - 0.5; py = (e.clientY - r.top) / r.height - 0.5;
      ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
      pointerIn = e.pointerType === 'mouse'; idleAt = now; loop.kick();
    });
    hero.addEventListener('pointerleave', () => { px = py = 0; pointerIn = false; hovered = -1; hero.style.cursor = ''; loop.kick(); });
    const onScroll = () => { const p = clamp01(window.scrollY / (hero.offsetHeight * 0.4)); if (p > scrollGoal || clickGoal === 0) scrollGoal = p; syncBtn(); idleAt = now; loop.kick(); };
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  let now = 0, t0 = -1;
  const meshes = stones.map(s => s.mesh);
  const step = (dt, t, final = true) => {
    now = t; if (t0 < 0) { t0 = t; idleAt = t; }
    let busy = false;
    // Ruhe nach längerer Untätigkeit: Schweben klingt aus, die Schleife hält an
    const idle = t - idleAt > 14;
    const ampT = reduceMotion ? 0 : (idle ? 0 : 1);
    amp += (ampT - amp) * Math.min(1, dt * 1.2);
    if (Math.abs(amp - ampT) > 0.002) busy = true;
    if (amp > 0.002) busy = true;

    // Zeichnen: erst senkt sich der orange Stein, dann zieht er die Linien mit gleichmäßigem Tempo
    const gl = goal();
    const want = Math.abs(gl - progress) > 0.0005 ? 1 : 0;
    if (reduceMotion) { pen.x = 0; progress = clickGoal || scrollGoal ? 1 : 0; }
    else {
      pen.v += (-38 * (pen.x - want) - 11 * pen.v) * dt; pen.x += pen.v * dt;
      if (want && pen.x > 0.92) {
        const sp = gl > progress ? 1 / 4.6 : 1 / 1.6;
        progress += Math.sign(gl - progress) * Math.min(Math.abs(gl - progress), sp * dt);
      }
      if (want || Math.abs(pen.x) > 0.001 || Math.abs(pen.v) > 0.001) busy = true;
    }
    plan.mat.uniforms.progress.value = progress <= 0.0005 ? -1 : progress;

    // Hover: Stein unter dem Zeiger
    if (pointerIn && !reduceMotion) {
      ray.setFromCamera(ndc, camera);
      const hit = ray.intersectObjects(meshes, false)[0];
      const h = hit ? hit.object.userData.i : -1;
      if (h !== hovered) { hovered = h; hero.style.cursor = h >= 0 ? 'pointer' : ''; }
    }
    // Neigung der Formation zum Zeiger (während des Zeichnens ruhig)
    const tx = pen.x > 0.05 ? 0 : py * 0.12, tz = pen.x > 0.05 ? 0 : -px * 0.14;
    tilt.vx += (-30 * (tilt.x - tx) - 10 * tilt.vx) * dt; tilt.x += tilt.vx * dt;
    tilt.vz += (-30 * (tilt.z - tz) - 10 * tilt.vz) * dt; tilt.z += tilt.vz * dt;
    if (Math.abs(tilt.x - tx) + Math.abs(tilt.z - tz) + Math.abs(tilt.vx) + Math.abs(tilt.vz) > 0.0005) busy = true;
    formation.rotation.set(tilt.x, 0, tilt.z);

    const head = plan.at(clamp01(progress));
    for (const s of stones) {
      const lt = s.i === hovered && !(s.i === ORANGE && pen.x > 0.05) ? 0.36 : 0;
      s.lift.v += (-120 * (s.lift.x - lt) - 16 * s.lift.v) * dt; s.lift.x += s.lift.v * dt;
      if (Math.abs(s.lift.x - lt) + Math.abs(s.lift.v) > 0.0008) busy = true;
      const bob = Math.sin(t * 0.85 + s.ph) * 0.045 * amp;
      let x = s.bx, y = s.by + bob + s.lift.x, z = s.bz, ry = s.ry + Math.sin(t * 0.5 + s.ph) * 0.02 * amp, rx = 0, rz = 0;
      if (s.i === ORANGE) {
        // Plotterkopf: hinab zur Feder, entlang der Linien, bei Leerfahrten leicht angehoben
        const e = ease.inOutCubic(clamp01(pen.x));
        const hy = head.draw ? 0.05 : 0.05 + Math.sin(Math.PI * head.t) * 0.28;
        const hx = head.x, hz = head.z - ZOFF;
        x += (hx - x) * e; z += (hz - z) * e; y += (hy - y) * e;
        const sc = 1 - 0.5 * e; s.mesh.scale.set(S * sc, HL * (1 - 0.35 * e), S * sc);
        const len = Math.hypot(head.dx, head.dz) || 1;
        rx = (head.dz / len) * 0.12 * e * (head.draw ? 1 : 0.4); rz = -(head.dx / len) * 0.12 * e * (head.draw ? 1 : 0.4);
      }
      s.grp.position.set(x, y, z); s.grp.rotation.set(rx, ry, rz);
      s.mesh.position.y = s.mesh.scale.y / 2;
      // Kontaktschatten: weich und weit, da die Steine schweben
      const wp = s.grp.getWorldPosition(new Vector3());
      const hgt = clamp01(wp.y / 1.6);
      s.cs.position.set(wp.x - 0.03, 0.004, wp.z + 0.06);
      const k = s.mesh.scale.x * (1.6 + hgt * 1.6); s.cs.scale.set(k, k, 1);
      s.cs.material.opacity = (dark ? 0.85 : 0.5) * (1 - hgt * 0.55);
    }
    if (final && dark && motes.visible) placeMotes(t);
    for (let k = 0; k < sprites.length; k++) sprites[k].material.rotation = k * 1.7 + t * 0.015 * amp * (k % 2 ? 1 : -1);

    if ((busy || dirty) && final) {
      setPose(-px * 0.03 * (reduceMotion ? 0 : 1), py * 0.02 * (reduceMotion ? 0 : 1));
      applyFit(camera, W, H, fit);
      renderer.render(scene, camera); dirty = false;
    }
    return busy;
  };

  loop = makeLoop(hero, renderer, step);
  loop.onResize = resize;
  resize();
  let to; window.addEventListener('resize', () => { clearTimeout(to); to = setTimeout(resize, 100); });
  if (document.fonts) document.fonts.ready.then(resize);
  if (reduceMotion || qs.get('plan') === '1') { clickGoal = 1; progress = reduceMotion ? 1 : 0; if (btn) { btn.textContent = 'Bauplan wegwischen'; btn.setAttribute('aria-pressed', 'true'); } }
  placeMotes(0);
  renderer.compile(scene, camera);
  hero.classList.add('is-live');
  window.__stage = { toggle, get progress() { return progress; } };
  loop.kick();
}

init();
