/* R3 „Telefon“: ein reduziertes Tischtelefon (Navy, matt, Teal-Kontrollleuchte) auf einer Eichenplatte im Lampenlicht.
   Es klingelt im deutschen Rhythmus (1 s Ton, 4 s Pause) mit flachen Schallringen auf dem Holz; nach drei Rufen hebt
   sich der Hörer leicht, und aus der Vorderkante gleitet eine Gesprächsnotiz. */
import * as THREE from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { boot, RING, PICKUP, ringState, span, easeOut, easeInOut, lerp, contactShadowTexture, canvasTex, drawNote, fontsReady } from './ruftakt-common.js';

const LOOP = 32, BACK = 28.6;
const W = 2.5, FRONT_H = 0.2, BACK_H = 0.62, DEPTH = 2.0;
const SLOPE = Math.atan((BACK_H - FRONT_H) / DEPTH);

/* Eichenmaserung, prozedural (keine Bilddatei) */
function oak(g, w, h) {
  const grd = g.createLinearGradient(0, 0, w, 0);
  grd.addColorStop(0, '#C4A27A'); grd.addColorStop(0.5, '#CCAB84'); grd.addColorStop(1, '#BF9C73');
  g.fillStyle = grd; g.fillRect(0, 0, w, h);
  let seed = 7; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  // Jahresringe als lange, leicht wellige Linien entlang der Plattenlänge
  for (let i = 0; i < 260; i++) {
    const y0 = rnd() * h, amp = 3 + rnd() * 10, fr = 0.002 + rnd() * 0.004, ph = rnd() * 6.28;
    const dark = rnd() < 0.55;
    g.strokeStyle = dark ? `rgba(105,75,45,${0.05 + rnd() * 0.12})` : `rgba(238,214,180,${0.04 + rnd() * 0.08})`;
    g.lineWidth = 0.6 + rnd() * 2.2;
    g.beginPath();
    for (let x = 0; x <= w; x += 16) { const y = y0 + Math.sin(x * fr + ph) * amp + Math.sin(x * fr * 3.1 + ph) * amp * 0.25; x ? g.lineTo(x, y) : g.moveTo(x, y); }
    g.stroke();
  }
  // Markstrahlen (typisch Eiche): kurze helle Flecken
  for (let i = 0; i < 420; i++) {
    g.fillStyle = `rgba(236,200,150,${0.05 + rnd() * 0.08})`;
    g.fillRect(rnd() * w, rnd() * h, 6 + rnd() * 24, 1 + rnd() * 1.6);
  }
}

boot((ctx) => {
  const { scene, renderer } = ctx;
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  const teal = new THREE.Color('#14B8A6');
  const navy = new THREE.Color('#0F2A44');

  // Eichenplatte
  const woodTex = canvasTex(1024, 1024, oak); woodTex.wrapS = woodTex.wrapT = THREE.RepeatWrapping; woodTex.repeat.set(1.4, 1.4);
  const woodMat = new THREE.MeshStandardMaterial({ map: woodTex, roughness: 0.58, metalness: 0 });
  const board = new THREE.Mesh(new RoundedBoxGeometry(7.4, 0.24, 6.4, 3, 0.06), woodMat);
  board.position.set(1.95, -0.12, -0.2); board.receiveShadow = true; board.castShadow = true; scene.add(board);

  const phone = new THREE.Group(); scene.add(phone);
  phone.rotation.y = -0.38;

  // Gehäuse: Keil mit gerundeten Kanten (Profil seitlich, in der Breite extrudiert)
  const prof = new THREE.Shape();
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
  const bodyGeo = new THREE.ExtrudeGeometry(prof, { depth: W - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 4, curveSegments: 8 });
  bodyGeo.rotateY(Math.PI / 2); // Profil-x → Welt −z (vorn = +z)
  bodyGeo.translate(-(W - 2 * bev) / 2, 0, 0);
  const bodyMat = new THREE.MeshStandardMaterial({ color: navy, roughness: 0.66, metalness: 0 });
  const body = new THREE.Mesh(bodyGeo, bodyMat); body.castShadow = true; body.receiveShadow = true;
  phone.add(body);

  // Bedienfläche auf der Schräge
  const deck = new THREE.Group();
  deck.position.set(0, (FRONT_H + BACK_H) / 2 + bev, 0); deck.rotation.x = SLOPE; phone.add(deck);
  const keyMat = new THREE.MeshStandardMaterial({ color: '#1C3D60', roughness: 0.55 });
  const keyGeo = new RoundedBoxGeometry(0.24, 0.06, 0.17, 2, 0.025);
  for (let row = 0; row < 4; row++) for (let col = 0; col < 3; col++) {
    const k = new THREE.Mesh(keyGeo, keyMat); k.position.set(0.32 + col * 0.31, 0.02, -0.02 + row * 0.23); k.castShadow = true; k.receiveShadow = true; deck.add(k);
  }
  // Anzeige (dunkles Glas) mit ruhigem Schein nach dem Abnehmen
  const screenMat = new THREE.MeshStandardMaterial({ color: '#0A1826', roughness: 0.22, metalness: 0, emissive: '#FFFFFF', emissiveMap: null, emissiveIntensity: 0 });
  const screen = new THREE.Mesh(new RoundedBoxGeometry(0.92, 0.03, 0.36, 2, 0.012), screenMat);
  screen.position.set(0.63, 0.005, -0.62); deck.add(screen);
  // Kontrollleuchte
  const ledMat = new THREE.MeshStandardMaterial({ color: '#0E4F49', emissive: teal, emissiveIntensity: 0, roughness: 0.3 });
  const led = new THREE.Mesh(new THREE.SphereGeometry(0.045, 20, 12), ledMat); led.scale.y = 0.55; led.position.set(1.0, 0.02, -0.86); deck.add(led);
  const ledLight = new THREE.PointLight(teal, 0, 1.4, 2); ledLight.position.set(1.0, 0.18, -0.8); deck.add(ledLight);
  // Mulde für den Hörer
  const cradle = new THREE.Mesh(new RoundedBoxGeometry(0.78, 0.03, 1.95, 2, 0.012), new THREE.MeshStandardMaterial({ color: '#0B2238', roughness: 0.8 }));
  cradle.position.set(-0.68, 0.0, 0.0); deck.add(cradle);

  // Hörer
  const hand = new THREE.Group(); deck.add(hand);
  const handMat = new THREE.MeshStandardMaterial({ color: '#12314F', roughness: 0.6 });
  const bar = new THREE.Mesh(new RoundedBoxGeometry(0.34, 0.16, 1.7, 3, 0.07), handMat); bar.position.set(0, 0.2, 0);
  const ear = new THREE.Mesh(new RoundedBoxGeometry(0.56, 0.22, 0.5, 3, 0.09), handMat); ear.position.set(0, 0.13, -0.74);
  const mouth = ear.clone(); mouth.position.z = 0.74;
  [bar, ear, mouth].forEach((m) => { m.castShadow = true; m.receiveShadow = true; hand.add(m); });
  hand.position.set(-0.68, 0.0, 0);

  // Spiralkabel: Helix entlang eines Bogens vom Hörer zur Gehäuseseite
  const cordMat = new THREE.MeshStandardMaterial({ color: '#0E2740', roughness: 0.55 });
  const cord = new THREE.Mesh(new THREE.BufferGeometry(), cordMat); cord.castShadow = true; phone.add(cord);
  const vA = new THREE.Vector3(), vB = new THREE.Vector3();
  let cordFor = -1;
  function buildCord(lift) {
    if (Math.abs(lift - cordFor) < 0.004) return;
    cordFor = lift;
    phone.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(phone.matrixWorld).invert();
    vA.set(-0.94, 0.1, 0.86); hand.localToWorld(vA); vA.applyMatrix4(inv); // linke Seite des Sprechteils
    vB.set(-W / 2 - 0.02, 0.16, 0.45);
    const base = new THREE.CatmullRomCurve3([
      vA.clone(), new THREE.Vector3(vA.x - 0.25, vA.y - 0.15, vA.z + 0.35), new THREE.Vector3(-W / 2 - 0.55, 0.06, 0.95),
      new THREE.Vector3(-W / 2 - 0.42, 0.06, 0.55), vB.clone(),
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
    cord.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), N * 2, 0.014, 5, false);
  }

  // Schallringe flach auf dem Holz
  const ringGeos = [0.955, 0.965, 0.974, 0.981, 0.987].map((i) => new THREE.RingGeometry(i, 1, 96));
  const ripples = [];
  for (let k = 0; k < RING.count * 3; k++) {
    const m = new THREE.Mesh(ringGeos[0], new THREE.MeshBasicMaterial({ color: teal, transparent: true, opacity: 0, depthWrite: false }));
    m.rotation.x = -Math.PI / 2; m.position.set(0, 0.004, 0); m.renderOrder = 1; scene.add(m); ripples.push(m);
  }

  // Gesprächsnotiz, gleitet aus der Vorderkante
  const CW = 1.6, CD = 1.03;
  const cardTop = new THREE.MeshStandardMaterial({ roughness: 0.82 });
  const cardSide = new THREE.MeshStandardMaterial({ color: '#EDEDE8', roughness: 0.9 });
  const card = new THREE.Mesh(new THREE.BoxGeometry(CW, 0.014, CD), [cardSide, cardSide, cardTop, cardSide, cardSide, cardSide]);
  card.castShadow = true; card.receiveShadow = true; card.visible = false; phone.add(card);

  // Kontaktschatten unter dem Telefon
  const contact = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#2A1A0C', alphaMap: contactShadowTexture(), transparent: true, depthWrite: false, opacity: 0.4 }));
  contact.rotation.x = -Math.PI / 2; contact.position.y = 0.002; contact.scale.set(W * 1.45, DEPTH * 1.5, 1); phone.add(contact);

  // Licht: Schreibtischlampe links hinten (warm, weicher Kegel), Raum
  const hemi = new THREE.HemisphereLight('#FFFFFF', '#B89A78', 0.6); scene.add(hemi);
  const lamp = new THREE.SpotLight('#FFE2BE', 60, 0, 0.62, 0.95, 1.6); lamp.position.set(-3.6, 5.2, -2.2); lamp.target.position.set(0.3, 0, 0.5);
  lamp.castShadow = true; lamp.shadow.mapSize.set(2048, 2048); lamp.shadow.camera.near = 2; lamp.shadow.camera.far = 16;
  lamp.shadow.radius = 3; lamp.shadow.bias = -0.0003; lamp.shadow.normalBias = 0.015; scene.add(lamp, lamp.target);
  const fill = new THREE.DirectionalLight('#FFFFFF', 0.6); fill.position.set(5, 4, 6); scene.add(fill);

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

  function setTheme(dark) {
    scene.environmentIntensity = dark ? 0.12 : 0.4;
    hemi.color.set(dark ? '#4F6E92' : '#FFFFFF'); hemi.groundColor.set(dark ? '#140D08' : '#B89A78'); hemi.intensity = dark ? 0.28 : 0.65;
    lamp.color.set(dark ? '#F2C28C' : '#FFF0DC'); lamp.intensity = dark ? 90 : 48;
    fill.intensity = dark ? 0.12 : 0.55;
    contact.material.opacity = dark ? 0.6 : 0.38;
    ctx.glow = dark ? 1.6 : 1;
    renderer.toneMappingExposure = dark ? 1.0 : 1.0;
  }

  const wp = new THREE.Vector3();
  function update(t) {
    const rs = ringState(t);
    const back = easeInOut(span(t, BACK, BACK + 1.8));
    const lift = easeInOut(span(t, PICKUP, PICKUP + 1.1)) * (1 - back);
    const out = easeOut(span(t, PICKUP + 0.7, PICKUP + 2.5)) * (1 - easeInOut(span(t, BACK - 0.4, BACK + 1.2)));
    phone.rotation.y = -0.38 + ctx.pointer.x * 0.08;
    scene.rotation.x = ctx.pointer.y * 0.02;

    // Hörer hebt sich leicht und neigt sich zur Seite
    hand.position.y = lift * 0.32;
    hand.rotation.set(-lift * 0.07, 0, lift * 0.1);
    buildCord(lift);

    // Kontrollleuchte: an während des Tons, nach dem Abnehmen ruhig an
    const led = Math.max(rs.tone, lift * (0.75 + 0.1 * Math.sin(t * 1.6)));
    ledMat.emissiveIntensity = led * 2.4 * (ctx.glow || 1);
    ledLight.intensity = led * 0.9 * (ctx.glow || 1);
    screenMat.emissiveIntensity = lift * 0.9;

    // Schallringe um das Telefon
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
      m.geometry = ringGeos[Math.min(4, Math.floor(e * 5))]; // dünner werdender Ring
    }

    // Notiz
    card.visible = out > 0.001 && !!cardTop.map;
    if (card.visible) {
      card.position.set(lerp(0.35, 0.55, out), 0.01, lerp(0.45, DEPTH / 2 + CD / 2 + 0.2, out));
      card.rotation.y = lerp(0, 0.16, out);
    }
  }

  function frame(v) {
    const fov = 24, tanH = Math.tan(THREE.MathUtils.degToRad(fov / 2)), asp = v.w / v.h;
    const dir = new THREE.Vector3(0.42, 0.62, 0.78).normalize();
    if (v.desktop) {
      const dist = Math.max(2.7 / tanH, 3.0 / (tanH * asp * 0.5));
      return { fov, position: dir.multiplyScalar(dist).add(new THREE.Vector3(0.2, 0.3, 0.6)), target: new THREE.Vector3(0.2, 0.3, 0.6), cx: 0.75, cy: 0.5 };
    }
    const dist = Math.max(2.4 / tanH, 2.75 / (tanH * asp));
    return { fov, position: dir.multiplyScalar(dist).add(new THREE.Vector3(0.1, 0.3, 0.6)), target: new THREE.Vector3(0.1, 0.3, 0.6) };
  }

  return { update, setTheme, frame, still: PICKUP + 4, loop: LOOP, ready };
});
