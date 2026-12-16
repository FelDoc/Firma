/* Ruftakt – Hero-Szene „Telefon“ (Entwurf R3, vom Inhaber gewählt): ein reduziertes Tischtelefon (Navy, matt, Teal-Kontrollleuchte)
   auf einer Eichenplatte im Lampenlicht. Es klingelt im deutschen Rhythmus (1 s Ton, 4 s Pause) mit flachen Schallringen auf dem Holz;
   nach drei Rufen hebt sich der Hörer, die Anzeige zeigt „Ruftakt“, und aus der Vorderkante gleitet eine Gesprächsnotiz.
   Quelle für nalvo/assets/stage.js (bauen: sh werkzeuge/stage/build-ruftakt.sh), übernommen aus entwuerfe/3d/src/ruftakt-r3.js
   und ruftakt-common.js. Geladen wird das Modul vom Inline-Skript der Startseite (nalvo_home.py), nur auf geeigneten Geräten.

   Standbild und Szene decken sich: Das Standbild (nalvo/assets/img/ruftakt-szene-*) ist mit derselben Kamera gerendert
   (werkzeuge/stage/ruftakt-standbild.mjs) und liegt mit object-fit: cover in der Fläche [data-phone3d]. Die Szene rechnet denselben
   Ausschnitt nach (setViewOffset), blendet darüber ein und setzt nach dem Klingeln dort fort, wo das Standbild steht.
   Testhilfen: ?gl=1 erzwingt die Szene auch mit Software-Grafik, ?t=16.6 friert sie bei 16,6 s ein, ?still=wide|narrow rendert
   den Ausschnitt eines Standbilds (nur für ruftakt-standbild.mjs). */
import {
  WebGLRenderer, Scene, PerspectiveCamera, PMREMGenerator, Color, Group, Mesh, MeshStandardMaterial, MeshBasicMaterial, Shape,
  ExtrudeGeometry, SphereGeometry, PointLight, BufferGeometry, Vector3, Matrix4, CatmullRomCurve3, TubeGeometry, RingGeometry,
  BoxGeometry, PlaneGeometry, HemisphereLight, SpotLight, DirectionalLight, CanvasTexture, RepeatWrapping, SRGBColorSpace,
  NoColorSpace, NeutralToneMapping, PCFShadowMap, MathUtils,
} from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';

const root = document.querySelector('[data-phone3d]');
const canvas = root && root.querySelector('canvas');
const hero = root && root.closest('section');
const params = new URLSearchParams(location.search);
const FORCE = params.get('gl') === '1';
const STILL = params.get('still');
const FROZEN = params.has('t') ? parseFloat(params.get('t')) : null;

/* ---------- Zeit ---------- */
const clamp01 = (x) => Math.min(1, Math.max(0, x));
const lerp = (a, b, t) => a + (b - a) * t;
const easeOut = (t) => 1 - Math.pow(1 - clamp01(t), 3);
const easeInOut = (t) => { t = clamp01(t); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
const span = (t, a, b) => clamp01((t - a) / (b - a));
const RING = { first: 0.8, period: 5, tone: 1, count: 3 };
const PICKUP = RING.first + (RING.count - 1) * RING.period + RING.tone + 0.8; // 12,6 s
const LOOP = 32, BACK = 28.6;
// Das Standbild zeigt t = 16,6 s (Hörer gehoben, Notiz draußen). Die Szene beginnt bei 26 s im selben Zustand, legt dann auf
// und klingelt ab 32,8 s (= 0,8 s der nächsten Runde) neu.
const STILL_T = PICKUP + 4, START_T = 26;
function ringState(t) {
  const out = { tone: 0, since: -1 };
  for (let k = 0; k < RING.count; k++) { const s = t - (RING.first + k * RING.period); if (s >= 0) out.since = s; }
  if (out.since >= 0 && out.since < RING.tone) { const s = out.since; out.tone = Math.min(1, s / 0.08) * (s > RING.tone - 0.2 ? (RING.tone - s) / 0.2 : 1); }
  return out;
}

/* ---------- Bildausschnitte (gleich für Standbild und Szene) ----------
   wide: ab 1024 px, Fläche rechts neben dem Text; narrow: darunter, Fläche über dem Text. aspect = Seitenverhältnis des Standbilds. */
const VIEWS = {
  wide: { aspect: 0.7, fov: 24, dir: [0.42, 0.62, 0.78], dist: 17.5, target: [0.05, 0.05, 0.55] },
  narrow: { aspect: 1.6, fov: 24, dir: [0.42, 0.62, 0.78], dist: 14, target: [0.15, 0.25, 0.55] },
};

/* ---------- Texturen ---------- */
function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.anisotropy = 4;
  return t;
}
function contactShadowTexture(size = 256) {
  const c = document.createElement('canvas'); c.width = c.height = size;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(size / 2, size / 2, 0, size / 2, size / 2, size / 2);
  grd.addColorStop(0, '#fff'); grd.addColorStop(0.35, 'rgb(140,140,140)'); grd.addColorStop(0.7, 'rgb(36,36,36)'); grd.addColorStop(1, '#000');
  g.fillStyle = '#000'; g.fillRect(0, 0, size, size); g.fillStyle = grd; g.fillRect(0, 0, size, size);
  const tex = new CanvasTexture(c); tex.colorSpace = NoColorSpace;
  return tex;
}
/* Eichenmaserung, prozedural (keine Bilddatei) */
function oak(g, w, h) {
  const grd = g.createLinearGradient(0, 0, w, 0);
  grd.addColorStop(0, '#C4A27A'); grd.addColorStop(0.5, '#CCAB84'); grd.addColorStop(1, '#BF9C73');
  g.fillStyle = grd; g.fillRect(0, 0, w, h);
  let seed = 7; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  for (let i = 0; i < 260; i++) {
    const y0 = rnd() * h, amp = 3 + rnd() * 10, fr = 0.002 + rnd() * 0.004, ph = rnd() * 6.28;
    const dark = rnd() < 0.55;
    g.strokeStyle = dark ? `rgba(105,75,45,${0.05 + rnd() * 0.12})` : `rgba(238,214,180,${0.04 + rnd() * 0.08})`;
    g.lineWidth = 0.6 + rnd() * 2.2;
    g.beginPath();
    for (let x = 0; x <= w; x += 16) { const y = y0 + Math.sin(x * fr + ph) * amp + Math.sin(x * fr * 3.1 + ph) * amp * 0.25; x ? g.lineTo(x, y) : g.moveTo(x, y); }
    g.stroke();
  }
  for (let i = 0; i < 420; i++) { g.fillStyle = `rgba(236,200,150,${0.05 + rnd() * 0.08})`; g.fillRect(rnd() * w, rnd() * h, 6 + rnd() * 24, 1 + rnd() * 1.6); }
}
/* Gesprächsnotiz: Inhalt aus der Beispielnotiz der Startseite, sichtbar als Musterdaten gekennzeichnet */
function drawNote(g, w, h) {
  g.fillStyle = '#FFFFFF'; g.fillRect(0, 0, w, h);
  g.fillStyle = '#14B8A6'; g.fillRect(0, 0, 10, h);
  g.fillStyle = '#0F2A44'; g.font = '600 54px Archivo, system-ui, sans-serif';
  try { g.fontStretch = 'condensed'; } catch (e) { /* ältere Browser */ }
  g.fillText('Gesprächsnotiz', 52, 84);
  try { g.fontStretch = 'normal'; } catch (e) { /* ältere Browser */ }
  g.font = '500 21px "Geist Mono", ui-monospace, monospace';
  const tag = 'Beispiel mit Musterdaten'; const tw = g.measureText(tag).width;
  g.fillStyle = 'rgba(20,184,166,.14)'; g.beginPath(); if (g.roundRect) g.roundRect(w - tw - 76, 50, tw + 36, 44, 22); else g.rect(w - tw - 76, 50, tw + 36, 44); g.fill();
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
/* Die Website hat Archivo und Geist Mono schon; für die Leinwand-Texturen müssen sie geladen sein */
function fontsReady() {
  if (!document.fonts) return Promise.resolve();
  const load = Promise.all([document.fonts.load('600 54px Archivo'), document.fonts.load('400 22px "Geist Mono"')]).catch(() => {});
  return Promise.race([load, new Promise((r) => setTimeout(r, 2500))]);
}

/* ---------- Szene ---------- */
function build(renderer, scene) {
  const W = 2.5, FRONT_H = 0.2, BACK_H = 0.62, DEPTH = 2.0;
  const SLOPE = Math.atan((BACK_H - FRONT_H) / DEPTH);
  const pmrem = new PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  pmrem.dispose();
  const teal = new Color('#14B8A6');
  const navy = new Color('#0F2A44');

  // Eichenplatte
  const woodTex = canvasTex(1024, 1024, oak); woodTex.wrapS = woodTex.wrapT = RepeatWrapping; woodTex.repeat.set(1, 1); // nicht gekachelt: keine Naht im Holz
  const board = new Mesh(new RoundedBoxGeometry(7.4, 0.24, 6.4, 3, 0.06), new MeshStandardMaterial({ map: woodTex, roughness: 0.58, metalness: 0 }));
  board.position.set(1.95, -0.12, -0.2); board.receiveShadow = true; board.castShadow = true; scene.add(board);

  const phone = new Group(); scene.add(phone);
  phone.rotation.y = -0.38;

  // Gehäuse: Keil mit gerundeten Kanten (Profil seitlich, in der Breite extrudiert)
  const prof = new Shape();
  const r = 0.09;
  prof.moveTo(-DEPTH / 2 + r, 0);
  prof.lineTo(DEPTH / 2 - r, 0);
  prof.quadraticCurveTo(DEPTH / 2, 0, DEPTH / 2, r);
  prof.lineTo(DEPTH / 2, BACK_H - r);
  prof.quadraticCurveTo(DEPTH / 2, BACK_H, DEPTH / 2 - r * 1.2, BACK_H - r * 0.25);
  prof.lineTo(-DEPTH / 2 + r * 0.8, FRONT_H + r * 0.15);
  prof.quadraticCurveTo(-DEPTH / 2, FRONT_H, -DEPTH / 2, FRONT_H - r);
  prof.lineTo(-DEPTH / 2, r);
  prof.quadraticCurveTo(-DEPTH / 2, 0, -DEPTH / 2 + r, 0);
  const bev = 0.06;
  const bodyGeo = new ExtrudeGeometry(prof, { depth: W - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 4, curveSegments: 8 });
  bodyGeo.rotateY(Math.PI / 2);
  bodyGeo.translate(-(W - 2 * bev) / 2, 0, 0);
  const body = new Mesh(bodyGeo, new MeshStandardMaterial({ color: navy, roughness: 0.66, metalness: 0 })); body.castShadow = true; body.receiveShadow = true;
  phone.add(body);

  // Bedienfläche auf der Schräge
  const deck = new Group();
  deck.position.set(0, (FRONT_H + BACK_H) / 2 + bev, 0); deck.rotation.x = SLOPE; phone.add(deck);
  const keyMat = new MeshStandardMaterial({ color: '#1C3D60', roughness: 0.55 });
  const keyGeo = new RoundedBoxGeometry(0.24, 0.06, 0.17, 2, 0.025);
  for (let row = 0; row < 4; row++) for (let col = 0; col < 3; col++) {
    const k = new Mesh(keyGeo, keyMat); k.position.set(0.32 + col * 0.31, 0.02, -0.02 + row * 0.23); k.castShadow = true; k.receiveShadow = true; deck.add(k);
  }
  // Anzeige (dunkles Glas) mit ruhigem Schein nach dem Abnehmen
  const screenMat = new MeshStandardMaterial({ color: '#0A1826', roughness: 0.22, metalness: 0, emissive: '#FFFFFF', emissiveIntensity: 0 });
  const screen = new Mesh(new RoundedBoxGeometry(0.92, 0.03, 0.36, 2, 0.012), screenMat);
  screen.position.set(0.63, 0.005, -0.62); deck.add(screen);
  // Kontrollleuchte
  const ledMat = new MeshStandardMaterial({ color: '#0E4F49', emissive: teal, emissiveIntensity: 0, roughness: 0.3 });
  const led = new Mesh(new SphereGeometry(0.045, 20, 12), ledMat); led.scale.y = 0.55; led.position.set(1.0, 0.02, -0.86); deck.add(led);
  const ledLight = new PointLight(teal, 0, 1.4, 2); ledLight.position.set(1.0, 0.18, -0.8); deck.add(ledLight);
  // Mulde für den Hörer
  const cradle = new Mesh(new RoundedBoxGeometry(0.78, 0.03, 1.95, 2, 0.012), new MeshStandardMaterial({ color: '#0B2238', roughness: 0.8 }));
  cradle.position.set(-0.68, 0.0, 0.0); deck.add(cradle);

  // Hörer
  const hand = new Group(); deck.add(hand);
  const handMat = new MeshStandardMaterial({ color: '#12314F', roughness: 0.6 });
  const bar = new Mesh(new RoundedBoxGeometry(0.34, 0.16, 1.7, 3, 0.07), handMat); bar.position.set(0, 0.2, 0);
  const ear = new Mesh(new RoundedBoxGeometry(0.56, 0.22, 0.5, 3, 0.09), handMat); ear.position.set(0, 0.13, -0.74);
  const mouth = ear.clone(); mouth.position.z = 0.74;
  [bar, ear, mouth].forEach((m) => { m.castShadow = true; m.receiveShadow = true; hand.add(m); });
  hand.position.set(-0.68, 0.0, 0);

  // Spiralkabel: Helix entlang eines Bogens vom Hörer zur Gehäuseseite (neu gebaut nur, wenn sich der Hörer bewegt)
  const cord = new Mesh(new BufferGeometry(), new MeshStandardMaterial({ color: '#0E2740', roughness: 0.55 })); cord.castShadow = true; phone.add(cord);
  const vA = new Vector3(), vB = new Vector3(), inv = new Matrix4();
  let cordFor = -1;
  function buildCord(lift) {
    if (Math.abs(lift - cordFor) < 0.004) return;
    cordFor = lift;
    phone.updateMatrixWorld(true);
    inv.copy(phone.matrixWorld).invert();
    vA.set(-0.94, 0.1, 0.86); hand.localToWorld(vA); vA.applyMatrix4(inv);
    vB.set(-W / 2 - 0.02, 0.16, 0.45);
    const base = new CatmullRomCurve3([
      vA.clone(), new Vector3(vA.x - 0.25, vA.y - 0.15, vA.z + 0.35), new Vector3(-W / 2 - 0.55, 0.06, 0.95),
      new Vector3(-W / 2 - 0.42, 0.06, 0.55), vB.clone(),
    ]);
    const N = 520, turns = 34, rad = 0.04;
    const frames = base.computeFrenetFrames(N, false);
    const pts = [];
    for (let i = 0; i <= N; i++) {
      const u = i / N, p = base.getPointAt(u), a = u * turns * Math.PI * 2;
      const fade = Math.min(1, u * 14, (1 - u) * 14);
      pts.push(p.add(frames.normals[i].clone().multiplyScalar(Math.cos(a) * rad * fade)).add(frames.binormals[i].clone().multiplyScalar(Math.sin(a) * rad * fade)));
    }
    cord.geometry.dispose();
    cord.geometry = new TubeGeometry(new CatmullRomCurve3(pts), N * 2, 0.014, 5, false);
  }

  // Schallringe flach auf dem Holz
  const ringGeos = [0.955, 0.965, 0.974, 0.981, 0.987].map((i) => new RingGeometry(i, 1, 96));
  const ripples = [];
  for (let k = 0; k < RING.count * 3; k++) {
    const m = new Mesh(ringGeos[0], new MeshBasicMaterial({ color: teal, transparent: true, opacity: 0, depthWrite: false }));
    m.rotation.x = -Math.PI / 2; m.position.set(0, 0.004, 0); m.renderOrder = 1; m.visible = false; scene.add(m); ripples.push(m);
  }

  // Gesprächsnotiz, gleitet aus der Vorderkante
  const CW = 1.6, CD = 1.03;
  const cardTop = new MeshStandardMaterial({ roughness: 0.82 });
  const cardSide = new MeshStandardMaterial({ color: '#EDEDE8', roughness: 0.9 });
  const card = new Mesh(new BoxGeometry(CW, 0.014, CD), [cardSide, cardSide, cardTop, cardSide, cardSide, cardSide]);
  card.castShadow = true; card.receiveShadow = true; card.visible = false; phone.add(card);

  // Kontaktschatten unter dem Telefon
  const contact = new Mesh(new PlaneGeometry(1, 1), new MeshBasicMaterial({ color: '#2A1A0C', alphaMap: contactShadowTexture(), transparent: true, depthWrite: false, opacity: 0.4 }));
  contact.rotation.x = -Math.PI / 2; contact.position.y = 0.002; contact.scale.set(W * 1.45, DEPTH * 1.5, 1); phone.add(contact);

  // Licht: Schreibtischlampe links hinten (warm, weicher Kegel), Raum
  const hemi = new HemisphereLight('#FFFFFF', '#B89A78', 0.6); scene.add(hemi);
  const lamp = new SpotLight('#FFE2BE', 60, 0, 0.62, 0.95, 1.6); lamp.position.set(-3.6, 5.2, -2.2); lamp.target.position.set(0.3, 0, 0.5);
  lamp.castShadow = true; lamp.shadow.mapSize.set(2048, 2048); lamp.shadow.camera.near = 2; lamp.shadow.camera.far = 16;
  lamp.shadow.radius = 3; lamp.shadow.bias = -0.0003; lamp.shadow.normalBias = 0.015; scene.add(lamp, lamp.target);
  const fill = new DirectionalLight('#FFFFFF', 0.6); fill.position.set(5, 4, 6); scene.add(fill);

  const ready = fontsReady().then(() => {
    cardTop.map = canvasTex(1024, Math.round(1024 * CD / CW), drawNote); cardTop.needsUpdate = true;
    screenMat.emissiveMap = canvasTex(512, 192, (g, w, h) => {
      g.fillStyle = '#000'; g.fillRect(0, 0, w, h);
      g.strokeStyle = '#2DD4BF'; g.lineCap = 'round';
      [[22, 1], [40, 0.7], [58, 0.4]].forEach(([rad, a]) => { g.globalAlpha = a; g.lineWidth = 7; g.beginPath(); g.arc(70, h / 2, rad, -0.9, 0.9); g.stroke(); });
      g.globalAlpha = 1; g.fillStyle = '#CFF7F1'; g.font = '500 40px "Geist Mono", ui-monospace, monospace'; g.fillText('Ruftakt', 160, h / 2 + 14);
    });
    screenMat.needsUpdate = true;
  });

  let glow = 1;
  function setTheme(dark) {
    scene.environmentIntensity = dark ? 0.12 : 0.4;
    hemi.color.set(dark ? '#4F6E92' : '#FFFFFF'); hemi.groundColor.set(dark ? '#140D08' : '#B89A78'); hemi.intensity = dark ? 0.28 : 0.65;
    lamp.color.set(dark ? '#F2C28C' : '#FFF0DC'); lamp.intensity = dark ? 90 : 48;
    fill.intensity = dark ? 0.12 : 0.55;
    contact.material.opacity = dark ? 0.6 : 0.38;
    glow = dark ? 1.6 : 1;
  }

  const wp = new Vector3();
  function update(t, pointer) {
    const rs = ringState(t);
    const back = easeInOut(span(t, BACK, BACK + 1.8));
    const lift = easeInOut(span(t, PICKUP, PICKUP + 1.1)) * (1 - back);
    const out = easeOut(span(t, PICKUP + 0.7, PICKUP + 2.5)) * (1 - easeInOut(span(t, BACK - 0.4, BACK + 1.2)));
    phone.rotation.y = -0.38 + pointer.x * 0.08;
    scene.rotation.x = pointer.y * 0.02;

    hand.position.y = lift * 0.32;
    hand.rotation.set(-lift * 0.07, 0, lift * 0.1);
    buildCord(lift);

    const l = Math.max(rs.tone, lift * (0.75 + 0.1 * Math.sin(t * 1.6)));
    ledMat.emissiveIntensity = l * 2.4 * glow;
    ledLight.intensity = l * 0.9 * glow;
    screenMat.emissiveIntensity = lift * 0.9;

    phone.updateMatrixWorld();
    wp.set(0, 0, 0).applyMatrix4(phone.matrixWorld);
    let w = 0;
    for (let k = 0; k < RING.count; k++) for (let j = 0; j < 3; j++) {
      const m = ripples[w++];
      const age = t - (RING.first + k * RING.period + j * 0.32), life = 2.4;
      if (age < 0 || age > life) { m.material.opacity = 0; m.visible = false; continue; }
      m.visible = true;
      const e = easeOut(age / life), rr = lerp(1.7, 3.0, e);
      m.scale.set(rr, rr, rr * 0.78); m.position.set(wp.x, 0.004, wp.z);
      m.rotation.z = -phone.rotation.y;
      m.material.opacity = 0.7 * Math.pow(1 - age / life, 1.4) * Math.min(1, age / 0.1);
      m.geometry = ringGeos[Math.min(4, Math.floor(e * 5))];
    }

    card.visible = out > 0.001 && !!cardTop.map;
    if (card.visible) {
      card.position.set(lerp(0.35, 0.55, out), 0.01, lerp(0.45, DEPTH / 2 + CD / 2 + 0.2, out));
      card.rotation.y = lerp(0, 0.16, out);
    }
  }

  return { update, setTheme, ready };
}

/* ---------- Start ---------- */
function init() {
  let renderer;
  try { renderer = new WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' }); }
  catch (e) { return; }
  const glc = renderer.getContext();
  const dbg = glc.getExtension('WEBGL_debug_renderer_info');
  const rname = dbg ? String(glc.getParameter(dbg.UNMASKED_RENDERER_WEBGL)) : '';
  if ((!FORCE && /swiftshader|llvmpipe|software|basic render/i.test(rname)) || (navigator.connection && navigator.connection.saveData)) { renderer.dispose(); return; }
  renderer.outputColorSpace = SRGBColorSpace;
  renderer.toneMapping = NeutralToneMapping;
  renderer.toneMappingExposure = 1;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = PCFShadowMap;
  renderer.setClearColor(0x000000, 0);

  const scene = new Scene();
  const camera = new PerspectiveCamera(24, 1, 0.1, 100);
  const s = build(renderer, scene);
  const docEl = document.documentElement;
  const isDark = () => docEl.getAttribute('data-mode') === 'dark';
  const btn = hero && hero.querySelector('[data-phone3d-pause]');
  const wideMq = window.matchMedia('(min-width: 1024px)');
  let dpr = STILL ? 1 : Math.min(window.devicePixelRatio || 1, 1.5);

  // Ausschnitt: Standbild liegt mit object-fit: cover in der Fläche; die Szene rechnet dasselbe Rechteck nach
  const objPos = () => {
    const img = root.querySelector('.hn-still img');
    const v = img ? getComputedStyle(img).objectPosition.split(' ') : [];
    const p = (x) => (/%$/.test(x || '') ? parseFloat(x) / 100 : 0.5);
    return { x: p(v[0]), y: p(v[1]) };
  };
  function layout() {
    const Wd = Math.max(1, root.clientWidth), Hd = Math.max(1, root.clientHeight);
    const view = VIEWS[STILL || (wideMq.matches ? 'wide' : 'narrow')] || VIEWS.wide;
    renderer.setPixelRatio(dpr);
    renderer.setSize(Wd, Hd, false);
    let dw, dh;
    if (STILL) { dw = Wd; dh = Hd; } else if (Wd / Hd > view.aspect) { dw = Wd; dh = Wd / view.aspect; } else { dh = Hd; dw = Hd * view.aspect; }
    const pos = objPos();
    const dx = (Wd - dw) * pos.x;
    const dy = (Hd - dh) * pos.y;
    camera.fov = view.fov; camera.zoom = 1;
    const tg = new Vector3(...view.target);
    camera.position.set(...view.dir).normalize().multiplyScalar(view.dist).add(tg);
    camera.lookAt(tg);
    camera.setViewOffset(dw, dh, -dx, -dy, Wd, Hd);
    camera.updateProjectionMatrix();
    // Abstand zum Text: die Fläche [data-phone3d] beginnt erst hinter der Textspalte (home.css, --hn-left = Ende der H1),
    // die Szene kann also nie über der Schrift liegen; nach links läuft sie über eine Maske aus.
  }

  // Parallaxe: Maus, geglättet
  const pointer = { x: 0, y: 0 }, target = { x: 0, y: 0 };
  if (!STILL) window.addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse') return;
    target.x = (e.clientX / window.innerWidth) * 2 - 1;
    target.y = (e.clientY / window.innerHeight) * 2 - 1;
  }, { passive: true });

  let t = FROZEN !== null ? FROZEN : START_T;
  let raf = 0, last = 0, visible = true, paused = false, dead = false, shown = false, io = null;
  function draw(dt) {
    pointer.x += (target.x - pointer.x) * Math.min(1, dt * 2.4);
    pointer.y += (target.y - pointer.y) * Math.min(1, dt * 2.4);
    s.update(t, pointer);
    renderer.render(scene, camera);
    if (!shown) {
      shown = true;
      root.classList.add('is-live');
      if (btn && FROZEN === null) btn.hidden = false;
    }
  }
  const running = () => !dead && visible && !paused && !document.hidden && FROZEN === null;
  // Leistung: Bricht die Bildrate am Anfang ein, endet die Szene und das Standbild bleibt (wie hero-gl.js / Tessaro-Bühne)
  let slow = 0, count = 0;
  function stop() {
    dead = true; if (raf) cancelAnimationFrame(raf); raf = 0; if (io) io.disconnect();
    root.classList.remove('is-live'); if (btn) btn.hidden = true;
    setTimeout(() => renderer.dispose(), 1500);
  }
  function tick(now) {
    raf = 0;
    if (!running()) return;
    const dt = last ? Math.min(0.05, (now - last) / 1000) : 1 / 60;
    if (!FORCE && last && count < 60) { count++; if (now - last > 50) slow++; if (slow > 10) { stop(); return; } }
    last = now;
    t += dt; if (t > LOOP) t -= LOOP;
    draw(dt);
    raf = requestAnimationFrame(tick);
  }
  function kick() { if (!raf && running()) { last = 0; raf = requestAnimationFrame(tick); } }
  const renderOnce = () => { if (!dead) draw(1 / 60); };

  if (btn) {
    btn.setAttribute('aria-pressed', 'false');
    btn.addEventListener('click', () => {
      paused = !paused;
      btn.setAttribute('aria-pressed', String(paused));
      btn.classList.toggle('is-paused', paused);
      kick();
    });
  }
  // Hell/Dunkel folgt dem Schalter der Website
  new MutationObserver(() => { s.setTheme(isDark()); if (!running()) renderOnce(); }).observe(docEl, { attributes: true, attributeFilter: ['data-mode'] });
  document.addEventListener('visibilitychange', kick);
  let to = 0;
  const relayout = () => { clearTimeout(to); to = setTimeout(() => { layout(); if (!running()) renderOnce(); }, 80); };
  window.addEventListener('resize', relayout);
  wideMq.addEventListener('change', relayout);

  s.ready.then(() => {
    if (STILL) s.setTheme(params.get('mode') === 'dark'); else s.setTheme(isDark());
    layout();
    renderer.compile(scene, camera);
    renderOnce();
    if (STILL || FROZEN !== null) { window.__ruftaktReady = true; return; }
    io = new IntersectionObserver((es) => { visible = es[0].isIntersecting; kick(); }, { threshold: 0 });
    io.observe(root);
    kick();
    window.__ruftaktReady = true;
  });
}

if (root && canvas && (STILL || (!window.matchMedia('(prefers-reduced-motion: reduce)').matches && !window.Capacitor))) init();
