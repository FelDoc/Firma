/* R2 „Grundriss“: Aus einem flachen Exposé-Blatt steigen die Wände eines weißen Architekturmodells auf
   (Grundriss wie im Abschnitt „Ein Anruf in vier Schritten“ der Startseite). Ein Teal-Lichtpunkt zieht den Weg eines
   Anrufs durch die vier Räume: Klingeln → Gespräch → Termin → Notiz; am Ende hebt sich eine kleine Gesprächsnotiz. */
import * as THREE from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { boot, span, easeOut, easeInOut, lerp, contactShadowTexture, canvasTex, drawNote } from './ruftakt-common.js';

const K = 0.008; // Plan-Einheit (SVG 600 × 400) → Welt
const PZ = 0.42; // Plan liegt etwas vor der Blattmitte, oben bleibt Platz für den Kopf des Exposés
const X = (x) => (x - 300) * K, Z = (y) => (y - 200) * K + PZ;
const SHEET_W = 6, SHEET_D = 4.24, WALL_H = 0.5, SILL_H = 0.13;
const LOOP = 26;

// Wände aus plan-walls, Fensteröffnungen aus plan-windows als niedrige Brüstung
const WALLS = [
  [10, 10, 70, 10, 1], [70, 10, 190, 10, 0], [190, 10, 400, 10, 1], [400, 10, 520, 10, 0], [520, 10, 590, 10, 1],
  [590, 10, 590, 70, 1], [590, 70, 590, 170, 0], [590, 170, 590, 390, 1], [590, 390, 10, 390, 1], [10, 390, 10, 10, 1],
  [260, 10, 260, 140, 1], [260, 188, 260, 230, 1], [10, 230, 280, 230, 1], [328, 230, 590, 230, 1],
  [340, 230, 340, 300, 1], [340, 348, 340, 390, 1],
];
const PINS = [[64, 190], [318, 200], [250, 324], [505, 352]];
const ROUTE = [ // aus plan-route (S-Kurven ausgeschrieben)
  [[64, 190], [150, 190], [205, 164], [260, 164]],
  [[260, 164], [315, 164], [318, 176], [318, 200]],
  [[318, 200], [318, 250], [300, 300], [250, 324]],
  [[250, 324], [290, 324], [310, 324], [340, 324]],
  [[340, 324], [370, 324], [430, 352], [505, 352]],
];
const STOP_SEG = [0, 2, 3, 5]; // Pin i liegt am Ende von Segment STOP_SEG[i]-1

boot((ctx) => {
  const { scene, renderer } = ctx;
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  const teal = new THREE.Color('#14B8A6');
  const model = new THREE.Group(); scene.add(model);
  model.rotation.y = -0.32;

  // Exposé-Blatt mit gedrucktem Grundriss (Wandlinien, Türbögen) und Kopfzeile
  const sheetTex = () => canvasTex(2048, Math.round(2048 * SHEET_D / SHEET_W), (g, w, h) => {
    const u = w / SHEET_W; // Pixel je Welteinheit
    const px = (x) => (X(x) + SHEET_W / 2) * u, pz = (y) => (Z(y) + SHEET_D / 2) * u;
    g.fillStyle = '#FBFBF8'; g.fillRect(0, 0, w, h);
    // Kopf
    g.fillStyle = '#0F2A44';
    g.font = '600 72px Archivo, system-ui, sans-serif';
    try { g.fontStretch = 'condensed'; } catch (e) { /* ältere Browser */ }
    g.fillText('Grundriss', 0.32 * u, 0.42 * u);
    g.fontStretch = 'normal';
    g.font = '400 30px "Geist Mono", ui-monospace, monospace';
    g.fillStyle = '#4F5F6F';
    g.fillText('Ein Anruf in vier Schritten', 0.32 * u, 0.62 * u);
    g.strokeStyle = 'rgba(15,42,68,.18)'; g.lineWidth = 2;
    g.beginPath(); g.moveTo(0.32 * u, 0.74 * u); g.lineTo(w - 0.32 * u, 0.74 * u); g.stroke();
    // gedruckte Grundrisslinien (Fußpunkt der Wände)
    g.strokeStyle = 'rgba(15,42,68,.5)'; g.lineWidth = 6; g.lineCap = 'square';
    for (const [x1, y1, x2, y2] of WALLS) { g.beginPath(); g.moveTo(px(x1), pz(y1)); g.lineTo(px(x2), pz(y2)); g.stroke(); }
    // Türbögen
    g.strokeStyle = 'rgba(15,42,68,.35)'; g.lineWidth = 2.5;
    const arc = (cx, cy, r, a0, a1, ccw) => { g.beginPath(); g.arc(px(cx), pz(cy), r * K * u, a0, a1, ccw); g.stroke(); };
    arc(260, 188, 48, -Math.PI / 2, 0, false);
    arc(328, 230, 48, Math.PI, Math.PI / 2, true);
    arc(340, 348, 48, -Math.PI / 2, -Math.PI, true);
    // Raumnummern
    g.font = '500 26px "Geist Mono", ui-monospace, monospace'; g.fillStyle = 'rgba(15,42,68,.55)';
    [['1', 24, 40], ['2', 274, 40], ['3', 24, 260], ['4', 354, 260]].forEach(([n, x, y]) => g.fillText(n, px(x), pz(y)));
  });
  const paperMat = new THREE.MeshStandardMaterial({ color: '#FFFFFF', roughness: 0.92, metalness: 0 });
  const sheet = new THREE.Mesh(new THREE.BoxGeometry(SHEET_W, 0.03, SHEET_D),
    [paperMat, paperMat, new THREE.MeshStandardMaterial({ map: null, roughness: 0.9 }), paperMat, paperMat, paperMat]);
  sheet.position.y = -0.015; sheet.receiveShadow = true; sheet.castShadow = true; model.add(sheet);

  // Wände: Karton, wachsen von links nach rechts aus dem Blatt
  const wallMat = new THREE.MeshStandardMaterial({ color: '#F6F5F1', roughness: 0.88, metalness: 0 });
  const walls = WALLS.map(([x1, y1, x2, y2, full]) => {
    const outer = x1 === x2 ? (x1 === 10 || x1 === 590) : (y1 === 10 || y1 === 390);
    const th = (outer ? 10 : 7) * K, len = Math.hypot(x2 - x1, y2 - y1) * K + th;
    const hgt = full ? WALL_H : SILL_H;
    const geo = new THREE.BoxGeometry(x1 === x2 ? th : len, hgt, x1 === x2 ? len : th);
    geo.translate(0, hgt / 2, 0);
    const m = new THREE.Mesh(geo, wallMat); m.castShadow = true; m.receiveShadow = true;
    m.position.set(X((x1 + x2) / 2), 0, Z((y1 + y2) / 2));
    m.scale.y = 0.001;
    m.userData.delay = 0.35 + ((x1 + x2) / 2 / 600) * 1.1 + ((y1 + y2) / 2 / 400) * 0.25;
    model.add(m);
    return m;
  });

  // Weg des Anrufs
  const path = new THREE.CurvePath();
  ROUTE.forEach((s) => path.add(new THREE.CubicBezierCurve3(...s.map(([x, y]) => new THREE.Vector3(X(x), 0.012, Z(y))))));
  const lens = path.getCurveLengths(), total = path.getLength();
  const stopU = STOP_SEG.map((n) => (n === 0 ? 0 : lens[n - 1] / total));
  const TUB = 360, RAD = 8;
  const routeMat = new THREE.MeshStandardMaterial({ color: teal, emissive: teal, emissiveIntensity: 0.35, roughness: 0.4, transparent: true });
  const route = new THREE.Mesh(new THREE.TubeGeometry(path, TUB, 0.014, RAD, false), routeMat);
  route.geometry.setDrawRange(0, 0); model.add(route);

  // Pins: kleine Teal-Scheiben an den vier Stationen
  const pinGeo = new THREE.CylinderGeometry(0.075, 0.075, 0.022, 32); pinGeo.translate(0, 0.011, 0);
  const pinMat = new THREE.MeshStandardMaterial({ color: teal, roughness: 0.45, emissive: teal, emissiveIntensity: 0.15 });
  const pins = PINS.map(([x, y]) => { const m = new THREE.Mesh(pinGeo, pinMat); m.position.set(X(x), 0.004, Z(y)); m.scale.setScalar(0.001); m.castShadow = true; model.add(m); return m; });

  // Lichtpunkt (mit echtem Licht, das die Wände in Teal anstrahlt)
  const dot = new THREE.Group(); model.add(dot);
  const dotMesh = new THREE.Mesh(new THREE.SphereGeometry(0.055, 24, 16), new THREE.MeshStandardMaterial({ color: '#E6FFFB', emissive: teal, emissiveIntensity: 2.2, roughness: 0.3 }));
  dot.add(dotMesh);
  const halo = new THREE.Mesh(new THREE.SphereGeometry(0.13, 24, 16), new THREE.MeshBasicMaterial({ color: teal, transparent: true, opacity: 0.18, depthWrite: false }));
  dot.add(halo);
  const dotLight = new THREE.PointLight(teal, 0, 2.2, 1.8); dotLight.position.y = 0.12; dot.add(dotLight);

  // Klingeln: flache Ringe auf dem Boden von Raum 1
  const ripples = [0, 1, 2].map(() => {
    const m = new THREE.Mesh(new THREE.RingGeometry(0.9, 1, 64), new THREE.MeshBasicMaterial({ color: teal, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide }));
    m.rotation.x = -Math.PI / 2; m.position.set(X(PINS[0][0]), 0.006, Z(PINS[0][1])); model.add(m); return m;
  });

  // Gesprächsnotiz (Inhalt aus der Beispielnotiz der Startseite, sichtbar als Musterdaten gekennzeichnet)
  const CARD_W = 2.3, CARD_D = 1.48;
  const noteTex = () => canvasTex(1024, Math.round(1024 * CARD_D / CARD_W), drawNote);
  const cardTopMat = new THREE.MeshStandardMaterial({ roughness: 0.8 });
  const cardSide = new THREE.MeshStandardMaterial({ color: '#EDEDE8', roughness: 0.9 });
  const card = new THREE.Mesh(new THREE.BoxGeometry(CARD_W, 0.018, CARD_D), [cardSide, cardSide, cardTopMat, cardSide, cardSide, cardSide]);
  card.castShadow = true; card.visible = false;
  const cardPivot = new THREE.Group(); cardPivot.add(card); scene.add(cardPivot);

  // Boden: weicher Schatten unter dem Blatt
  const contact = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#0A1A2B', alphaMap: contactShadowTexture(), transparent: true, depthWrite: false, opacity: 0.2 }));
  contact.rotation.x = -Math.PI / 2; contact.position.set(0.25, -0.04, 0.2); contact.scale.set(SHEET_W * 1.3, SHEET_D * 1.4, 1); model.add(contact);

  // Licht: Lampe links oben (Streiflicht für die Wandschatten), Himmel/Boden
  const hemi = new THREE.HemisphereLight('#FFFFFF', '#C9C3B8', 0.4); scene.add(hemi);
  const key = new THREE.SpotLight('#FFF1E0', 2.6, 0, 0.5, 0.9, 0); key.position.set(-7.5, 5.6, 1.5); key.target.position.set(0.3, 0, 0.3);
  key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.camera.near = 4; key.shadow.camera.far = 22;
  key.shadow.radius = 3; key.shadow.bias = -0.0003; key.shadow.normalBias = 0.01; scene.add(key, key.target);

  let fontsDone = false;
  const ready = (document.fonts ? document.fonts.load('600 46px Archivo').then(() => document.fonts.load('400 22px "Geist Mono"')) : Promise.resolve())
    .catch(() => {}).then(() => {
      sheet.material[2].map = sheetTex(); sheet.material[2].needsUpdate = true;
      cardTopMat.map = noteTex(); cardTopMat.needsUpdate = true; fontsDone = true;
    });

  function setTheme(dark) {
    scene.environmentIntensity = dark ? 0.16 : 0.26;
    hemi.color.set(dark ? '#5B7BA0' : '#FFFFFF'); hemi.groundColor.set(dark ? '#0A1A2B' : '#C9C3B8'); hemi.intensity = dark ? 0.35 : 0.42;
    key.color.set(dark ? '#F2DCC2' : '#FFF1E0'); key.intensity = dark ? 2.7 : 3.0;
    contact.material.color.set(dark ? '#02080F' : '#0A1A2B'); contact.material.opacity = dark ? 0.6 : 0.3;
    ctx.glow = dark ? 1.8 : 1;
    renderer.toneMappingExposure = dark ? 1.05 : 1;
  }

  const tmp = new THREE.Vector3();
  const qFlat = new THREE.Quaternion(), qFace = new THREE.Quaternion(), qTilt = new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.PI / 2 - 0.32, 0.12, 0));
  function update(t) {
    model.rotation.y = -0.32 + ctx.pointer.x * 0.06;
    model.rotation.x = ctx.pointer.y * 0.025;
    // Wände (bleiben nach dem ersten Aufbau stehen; Schleife springt hinter den Aufbau)
    walls.forEach((m) => { m.scale.y = Math.max(0.001, easeOut(span(t, m.userData.delay, m.userData.delay + 1.1))); });

    const out = 1 - easeInOut(span(t, 23.2, 24.6)); // Rücklauf vor dem nächsten Anruf
    // Station 1: Klingeln (1 s Ton)
    const t0 = 2.9;
    pins[0].scale.setScalar(Math.max(0.001, easeOut(span(t, t0, t0 + 0.5)) * out));
    ripples.forEach((m, j) => {
      const age = t - (t0 + j * 0.33), life = 1.8;
      if (age < 0 || age > life) { m.material.opacity = 0; return; }
      const e = easeOut(age / life); const r = lerp(0.08, 0.75, e); m.scale.set(r, r, r);
      m.material.opacity = 0.55 * Math.pow(1 - age / life, 1.5) * ctx.glow ** 0.3;
    });
    // Weg: Gespräch → Termin → Notiz
    const legs = [[4.4, 6.4], [8.6, 10.4], [12.0, 13.8]];
    let u = 0;
    legs.forEach(([a, b], i) => { if (t >= a) u = lerp(stopU[i], stopU[i + 1], easeInOut(span(t, a, b))); });
    const drawn = Math.floor(u * TUB) * RAD * 6;
    route.geometry.setDrawRange(0, out > 0.001 ? drawn : 0);
    routeMat.opacity = out;
    for (let i = 1; i < 4; i++) pins[i].scale.setScalar(Math.max(0.001, easeOut(span(t, legs[i - 1][1] - 0.1, legs[i - 1][1] + 0.4)) * out));

    const dotIn = easeOut(span(t, 2.6, 3.0)) * out;
    path.getPointAt(Math.min(0.9999, u), tmp);
    dot.position.set(tmp.x, 0.13 + Math.sin(t * 2.2) * 0.012, tmp.z);
    dot.scale.setScalar(Math.max(0.001, dotIn));
    const talk = t > 6.4 && t < 8.6 ? 0.5 + 0.5 * Math.sin((t - 6.4) * 7) : 0; // Gespräch: ruhiges Pulsieren
    const ringing = t > t0 && t < t0 + 1 ? 1 : 0;
    halo.material.opacity = (0.16 + 0.12 * talk + 0.2 * ringing) * dotIn;
    halo.scale.setScalar(1 + 0.25 * talk + 0.4 * ringing);
    dotLight.intensity = (1.4 + 0.8 * talk + 1.2 * ringing) * dotIn * (ctx.glow || 1);

    // Notiz hebt sich aus Raum 4 und dreht sich dem Betrachter zu
    const c = easeOut(span(t, 13.7, 15.6)) * (1 - easeInOut(span(t, 22.6, 24)));
    card.visible = fontsDone && c > 0.001;
    if (card.visible) {
      model.updateMatrixWorld();
      const base = new THREE.Vector3(X(PINS[3][0]), 0.02, Z(PINS[3][1])).applyMatrix4(model.matrixWorld);
      const top = new THREE.Vector3(X(470), 1.4, Z(110)).applyMatrix4(model.matrixWorld);
      cardPivot.position.lerpVectors(base, top, c);
      cardPivot.position.y += Math.sin(t * 0.9) * 0.02 * c;
      // flach liegend → dem Betrachter zugewandt (leicht nach hinten geneigt)
      qFlat.setFromEuler(new THREE.Euler(0, model.rotation.y, 0));
      qFace.copy(ctx.camera.quaternion).multiply(qTilt);
      cardPivot.quaternion.slerpQuaternions(qFlat, qFace, c);
      card.scale.setScalar(lerp(0.12, 1, c));
    }
  }

  function frame(v) {
    const fov = 24, tanH = Math.tan(THREE.MathUtils.degToRad(fov / 2)), asp = v.w / v.h;
    const dir = new THREE.Vector3(0.18, 0.82, 0.74).normalize();
    if (v.desktop) {
      const dist = Math.max(3.9 / tanH, 4.4 / (tanH * asp * 0.5));
      return { fov, position: dir.multiplyScalar(dist), target: new THREE.Vector3(0.25, 0.1, 0.25), cx: 0.755, cy: 0.5 };
    }
    const dist = Math.max(2.9 / tanH, 3.95 / (tanH * asp));
    return { fov, position: dir.multiplyScalar(dist), target: new THREE.Vector3(0.1, 0.15, 0.3) };
  }

  return { update, setTheme, frame, still: 17, loop: LOOP, loopFrom: 2.4, ready };
});
