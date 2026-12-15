/* Tessaro – Hero-Bühne: neun Modellbau-Steine (three.js, selbst gehostet).
   Quelle für tessaro/assets/stage.js. Bauen: siehe werkzeuge/stage/LIESMICH.md.
   Ablauf: Die Steine liegen verstreut auf dem Tisch, fügen sich zum Logo (3×3, T aus fünf Steinen)
   und ordnen sich beim Scrollen zur Skizze einer Website um. Klick/Antippen wechselt Logo ↔ Website.
   Ersatz ohne WebGL oder bei reduzierter Bewegung: das Foto in .stage-fallback bleibt stehen. */
import { WebGLRenderer, Scene, PerspectiveCamera, Mesh, MeshStandardMaterial, PlaneGeometry, DirectionalLight, HemisphereLight,
  PCFShadowMap, Color, CanvasTexture, RepeatWrapping, SRGBColorSpace, ACESFilmicToneMapping, Vector3, ShadowMaterial } from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';

const root = document.querySelector('[data-stage3d]');
const canvas = root && root.querySelector('canvas');
const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function css(name, fb) { const v = getComputedStyle(document.documentElement).getPropertyValue(name).trim(); return v || fb; }

/* Feine Porenstruktur von Hartschaum als Rauheits- und Bump-Textur */
function foamTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d'); const d = g.createImageData(256, 256);
  for (let i = 0; i < d.data.length; i += 4) { const n = 200 + Math.random() * 55 - (Math.random() < .04 ? 90 : 0); d.data[i] = d.data[i + 1] = d.data[i + 2] = n; d.data[i + 3] = 255; }
  g.putImageData(d, 0, 0);
  const t = new CanvasTexture(c); t.wrapS = t.wrapT = RepeatWrapping; t.repeat.set(2, 2); return t;
}

/* Lagen: [x, z, Breite, Tiefe, Höhe] in Tisch-Einheiten */
const S = 1, G = 0.14, U = S + G;
const LOGO = [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => [((i % 3) - 1) * U, (Math.floor(i / 3) - 1) * U, S, S, 0.62]);
const WEB = [
  [0, -2.05, 4.3, 0.34, 0.22],     // 0 Navigation
  [-1.0, -1.25, 2.3, 0.86, 0.5],   // 1 Überschrift
  [-1.55, -0.42, 1.2, 0.36, 0.34], // 2 Button (orange)
  [1.05, -0.84, 1.75, 1.6, 0.74],  // 3 Bild
  [-1.45, 0.62, 1.2, 1.0, 0.42],   // 4 Karte
  [0, 0.62, 1.2, 1.0, 0.42],       // 5 Karte
  [1.45, 0.62, 1.2, 1.0, 0.42],    // 6 Karte
  [0, 1.55, 4.3, 0.5, 0.28],       // 7 Band
  [0, 2.2, 4.3, 0.36, 0.18],       // 8 Fuß
];
// Logo: obere Reihe blau mit Orange oben rechts, mittlere Spalte blau, übrige grau
const COLOR = ['blue', 'blue', 'orange', 'grey', 'blue', 'grey', 'grey', 'blue', 'grey'];

function init() {
  let renderer;
  try { renderer = new WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' }); }
  catch (e) { return; }
  const glc = renderer.getContext();
  const dbg = glc.getExtension('WEBGL_debug_renderer_info');
  const rname = dbg ? String(glc.getParameter(dbg.UNMASKED_RENDERER_WEBGL)) : '';
  // ?gl=1 erzwingt die Szene (nur für Screenshots in Testumgebungen)
  if (!/[?&]gl=1/.test(location.search) && /swiftshader|llvmpipe|software|basic render/i.test(rname) || (navigator.connection && navigator.connection.saveData)) { renderer.dispose(); return; }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = PCFShadowMap;
  renderer.outputColorSpace = SRGBColorSpace; renderer.toneMapping = ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;

  const scene = new Scene();
  const camera = new PerspectiveCamera(30, 1, 0.1, 100);
  const look = new Vector3(0, 0, 0.1);

  const hemi = new HemisphereLight(0xffffff, 0x8a8f99, 1.1); scene.add(hemi);
  const sun = new DirectionalLight(0xfff4e8, 3.2);
  sun.position.set(-6, 5.2, -3.5); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 6; sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02;
  Object.assign(sun.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5, near: 1, far: 20 });
  scene.add(sun);

  const ground = new Mesh(new PlaneGeometry(40, 40), new ShadowMaterial({ opacity: 0.22 }));
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);

  const foam = foamTexture();
  const mats = {};
  const paint = () => {
    const pal = { blue: css('--stone-blue', '#3355FF'), orange: css('--stone-orange', '#FF8A3D'), grey: css('--stone-grey', '#E2E6EE') };
    for (const k in pal) {
      if (!mats[k]) mats[k] = new MeshStandardMaterial({ roughness: 0.92, metalness: 0, roughnessMap: foam, bumpMap: foam, bumpScale: 0.6 });
      mats[k].color.set(pal[k]);
    }
    ground.material.opacity = document.documentElement.matches('[data-mode="dark"]') || (!document.documentElement.matches('[data-mode="light"]') && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 0.5 : 0.22;
  };
  paint();

  const geo = new RoundedBoxGeometry(1, 1, 1, 5, 0.06);
  const rnd = (a, b) => a + Math.random() * (b - a);
  const blocks = COLOR.map((c, i) => {
    const m = new Mesh(geo, mats[c]); m.castShadow = true; m.receiveShadow = true; scene.add(m);
    const ang = rnd(0, Math.PI * 2), r = rnd(2.4, 4.2);
    return { m, i, scatter: [Math.cos(ang) * r, Math.sin(ang) * r * 0.7, rnd(0.6, 1), rnd(0.6, 1), rnd(0.35, 0.6), rnd(-1.2, 1.2)], delay: i * 0.07 + rnd(0, 0.18) };
  });

  // Zustand: a = Ankunft (0→1, einmalig), w = Website-Anteil (0→1, aus Scrollen oder Klick)
  let a = 0, w = 0, wTarget = 0, toggled = false, t0 = performance.now();
  const ease = x => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
  const lerp = (x, y, t) => x + (y - x) * t;

  const place = () => {
    for (const b of blocks) {
      const s = b.scatter, L = LOGO[b.i], Wb = WEB[b.i];
      const ta = ease(Math.min(1, Math.max(0, (a - b.delay) / (1 - 0.35))));
      const tw = ease(Math.min(1, Math.max(0, w * 1.25 - b.i * 0.03)));
      const x = lerp(lerp(s[0], L[0], ta), Wb[0], tw), z = lerp(lerp(s[1], L[1], ta), Wb[1], tw);
      const sx = lerp(lerp(s[2], L[2], ta), Wb[2], tw), sz = lerp(lerp(s[3], L[3], ta), Wb[3], tw), sy = lerp(lerp(s[4], L[4], ta), Wb[4], tw);
      const hop = Math.sin(ta * Math.PI) * 0.9 + Math.sin(tw * Math.PI) * 0.5;
      b.m.position.set(x, sy / 2 + hop, z);
      b.m.scale.set(sx, sy, sz);
      b.m.rotation.y = lerp(s[5], 0, ta) + Math.sin(tw * Math.PI) * 0.25 * (b.i % 2 ? 1 : -1);
    }
  };

  let W = 0, H = 0, baseX = 3;
  const resize = () => {
    const r = root.getBoundingClientRect(); W = r.width; H = r.height;
    renderer.setSize(W, H, false); camera.aspect = W / H;
    const narrow = W / H < 0.9;
    camera.fov = narrow ? 36 : 33;
    // Breit: Steine rechts neben der Schrift (Blickpunkt links von der Mitte)
    look.set(narrow ? 0 : -2.7 * Math.min(1.25, (W / H) / 1.6), 0, narrow ? 0.2 : 0.9);
    baseX = narrow ? 2.0 : 3.0 + look.x;
    camera.position.set(baseX, narrow ? 11.5 : 10.5, narrow ? 9.8 : 9.4);
    camera.lookAt(look); camera.updateProjectionMatrix();
    // Breit: Steine an die Textspalte binden (etwa drei Viertel der Inhaltsbreite), sonst rutschen sie auf sehr
    // breiten Bildschirmen unter die Überschrift. Verschiebung als View-Offset, die Perspektive bleibt gleich.
    camera.clearViewOffset();
    const copy = !narrow && root.closest('section') && root.closest('section').querySelector('.hs-copy');
    camera.zoom = 1; camera.updateProjectionMatrix();
    if (copy) {
      const xs = LOGO.map(q => q[0]), zs = LOGO.map(q => q[1]);
      const mx = (Math.min(...xs) + Math.max(...xs)) / 2, mz = zs.reduce((t, v) => t + v, 0) / zs.length;
      const measure = () => {
        camera.updateMatrixWorld();
        const sx = v => (v.project(camera).x + 1) / 2 * W;
        // Bildschirm-Ausdehnung aller acht Ecken des Quaders um die Steine (Perspektive und Höhe eingerechnet)
        let left = Infinity, right = -Infinity;
        for (const X of [Math.min(...xs) - 0.6, Math.max(...xs) + 0.6]) for (const Y of [0, 1.2]) for (const Z of [Math.min(...zs) - 0.6, Math.max(...zs) + 0.6]) {
          const v = sx(new Vector3(X, Y, Z)); left = Math.min(left, v); right = Math.max(right, v);
        }
        return { now: sx(new Vector3(mx, 0.5, mz)), left, right };
      };
      const cr = copy.getBoundingClientRect();
      const h1 = copy.querySelector('h1');
      // tatsächliches Ende der Schrift (nicht die Breite des Überschriften-Kastens)
      let textRight = cr.left + cr.width * 0.5;
      if (h1) { const rg = document.createRange(); rg.selectNodeContents(h1); textRight = rg.getBoundingClientRect().right; }
      textRight -= r.left;
      let m = measure();
      const room = W - 16 - (textRight + 32);
      if (m.right - m.left > room && room > 0) { camera.zoom = Math.max(0.6, room / (m.right - m.left)); camera.updateProjectionMatrix(); m = measure(); }
      // Ziel: etwa drei Viertel der Inhaltsbreite, aber nie über der Überschrift und nie über den rechten Rand hinaus
      let target = Math.max(cr.left - r.left + cr.width * 0.76, textRight + 32 + (m.now - m.left));
      target = Math.min(target, W - 16 - (m.right - m.now));
      camera.setViewOffset(W, H, m.now - target, 0, W, H);
    }
  };

  // Maus: Kamera folgt leicht
  let px = 0, py = 0, cx = 0, cy = 0;
  root.addEventListener('pointermove', e => { const r = root.getBoundingClientRect(); px = (e.clientX - r.left) / r.width - 0.5; py = (e.clientY - r.top) / r.height - 0.5; });
  root.addEventListener('pointerleave', () => { px = py = 0; });
  const btn = root.querySelector('.hs-toggle');
  const toggle = () => { toggled = !toggled; if (btn) btn.setAttribute('aria-pressed', String(toggled)); };
  root.addEventListener('click', toggle);
  root.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); } });


  let running = false, visible = true, raf = 0, dead = false, io = null;
  const stop = () => { dead = true; running = false; if (raf) cancelAnimationFrame(raf); raf = 0; if (io) io.disconnect(); root.classList.remove('is-live'); if (btn) btn.hidden = true; };
  let lastKey = '';
  let slow = 0, last = 0, frames = 0;
  const frame = now => {
    raf = 0; if (!running) return;
    if (!/[?&]gl=1/.test(location.search) && last && frames < 40) { frames++; if (now - last > 50) slow++; if (slow > 10) { stop(); return; } }
    last = now;
    const t = (now - t0) / 1000;
    a = Math.min(1.35, t / 2.2);
    // Scrollen verändert die Szene nicht (Wunsch des Inhabers 15.12.2026); Wechsel nur über den Knopf
    wTarget = toggled ? 1 : 0;
    w += (wTarget - w) * 0.08;
    cx += (px - cx) * 0.05; cy += (py - cy) * 0.05;
    camera.position.x += (cx * 1.4 + baseX - camera.position.x) * 0.08;
    camera.lookAt(look.x + cx * 0.3, look.y, look.z + cy * 0.3);
    const key = [a.toFixed(3), w.toFixed(4), camera.position.x.toFixed(3), cx.toFixed(3), cy.toFixed(3)].join('|');
    if (key !== lastKey) { lastKey = key; place(); renderer.render(scene, camera); }
    raf = requestAnimationFrame(frame);
  };
  const sync = () => { if (dead) return; const go = visible && !document.hidden; if (go && !running) { running = true; if (!raf) raf = requestAnimationFrame(frame); } if (!go) running = false; };

  resize(); place();
  io = new IntersectionObserver(en => { visible = en[0].isIntersecting; sync(); }); io.observe(root);
  document.addEventListener('visibilitychange', sync);
  let to; window.addEventListener('resize', () => { clearTimeout(to); to = setTimeout(resize, 120); });
  // Hell/Dunkel folgt
  new MutationObserver(() => { paint(); lastKey = ''; }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-mode'] });
  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', paint);
  renderer.compile(scene, camera);
  root.classList.add('is-live');
  if (btn) { btn.hidden = false; btn.setAttribute('aria-pressed', 'false'); }
  sync();
}

if (root && canvas && !reduce && !window.Capacitor) init();
