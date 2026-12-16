/* R1 „Schallbögen“: das Ruftakt-Logo als plastisches Objekt. Beim Klingeln (1 s Ton, 4 s Pause) laufen Schallbögen
   als echte 3D-Ringe aus dem Logo hinaus, nach drei Rufen nimmt Ruftakt ab: die drei Bögen des Logos treten hervor
   und atmen ruhig. Leichte Parallaxe über Maus oder Neigung. */
import * as THREE from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { boot, RING, PICKUP, ringState, span, easeOut, easeInOut, lerp, contactShadowTexture } from './ruftakt-common.js';

const S = 1 / 16; // SVG-Einheit → Welt
const P = (x, y) => new THREE.Vector2((x - 32) * S, (32 - y) * S);
const ARC_C = P(34.05, 32);
const ARC_R = [7 * S, 14 * S, 21 * S];
const ARC_HALF = THREE.MathUtils.degToRad(50.5);
const TUBE = 2 * S;
const LOOP = 32, BACK = 29.2;

/* Ringbogen mit veränderlichem Radius und Rohr: Positionen und Normalen werden je Bild neu gesetzt (wenige hundert Punkte) */
const SEG_T = 72, SEG_R = 10;
function arcTube(half) {
  const g = new THREE.BufferGeometry();
  const n = (SEG_T + 1) * (SEG_R + 1);
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3).setUsage(THREE.DynamicDrawUsage));
  g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(n * 3), 3).setUsage(THREE.DynamicDrawUsage));
  const idx = [];
  for (let i = 0; i < SEG_T; i++) for (let j = 0; j < SEG_R; j++) {
    const a = i * (SEG_R + 1) + j, b = (i + 1) * (SEG_R + 1) + j;
    idx.push(a, b, a + 1, b, b + 1, a + 1);
  }
  g.setIndex(idx);
  g.userData.half = half;
  setArcTube(g, 1, 0.05);
  return g;
}
function setArcTube(g, R, r) {
  const pos = g.attributes.position.array, nor = g.attributes.normal.array, half = g.userData.half;
  let k = 0;
  for (let i = 0; i <= SEG_T; i++) {
    const u = -half + (i / SEG_T) * half * 2, cu = Math.cos(u), su = Math.sin(u);
    // Enden laufen spitz zu: weiche Bogenenden statt harter Schnitt
    const taper = Math.sin(Math.PI * i / SEG_T) ** 0.35;
    const rr = r * taper;
    for (let j = 0; j <= SEG_R; j++) {
      const v = (j / SEG_R) * Math.PI * 2, cv = Math.cos(v), sv = Math.sin(v);
      pos[k] = (R + rr * cv) * cu; pos[k + 1] = (R + rr * cv) * su; pos[k + 2] = rr * sv;
      nor[k] = cv * cu; nor[k + 1] = cv * su; nor[k + 2] = sv;
      k += 3;
    }
  }
  g.attributes.position.needsUpdate = true; g.attributes.normal.needsUpdate = true;
  g.computeBoundingSphere();
}

boot((ctx) => {
  const { scene, renderer } = ctx;
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;

  const navy = new THREE.Color('#0F2A44');
  const teal = new THREE.Color('#14B8A6');
  const white = new THREE.Color('#FFFFFF');
  const arcRest = new THREE.Color('#2B4A69');
  const arcOn = [white.clone(), white.clone().lerp(navy, 0.3), white.clone().lerp(navy, 0.6)];

  const obj = new THREE.Group(); scene.add(obj);
  const tileGroup = new THREE.Group(); obj.add(tileGroup);

  // Kachel: abgerundetes Quadrat wie das App-Symbol, weich gefaste Kanten
  const bev = 0.08, depth = 0.34;
  const rr = (w, r) => {
    const s = new THREE.Shape(), h = w / 2;
    s.moveTo(-h + r, -h); s.lineTo(h - r, -h); s.quadraticCurveTo(h, -h, h, -h + r); s.lineTo(h, h - r); s.quadraticCurveTo(h, h, h - r, h);
    s.lineTo(-h + r, h); s.quadraticCurveTo(-h, h, -h, h - r); s.lineTo(-h, -h + r); s.quadraticCurveTo(-h, -h, -h + r, -h);
    return s;
  };
  const tileGeo = new THREE.ExtrudeGeometry(rr(4 - 2 * bev, 1 - bev), { depth, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 5, curveSegments: 14 });
  tileGeo.translate(0, 0, -depth / 2);
  const tileMat = new THREE.MeshStandardMaterial({ color: navy, roughness: 0.62, metalness: 0 });
  const tile = new THREE.Mesh(tileGeo, tileMat); tile.castShadow = true; tile.receiveShadow = true;
  tileGroup.add(tile);
  const front = depth / 2 + bev;

  // Haus: plastisch aus der Kachel gehoben
  const hs = new THREE.Shape([P(10, 34), P(21, 24), P(32, 34), P(32, 47), P(10, 47)]);
  const hb = 0.045;
  const houseGeo = new THREE.ExtrudeGeometry(hs, { depth: 0.34, bevelEnabled: true, bevelThickness: hb, bevelSize: hb * 0.8, bevelSegments: 4 });
  const houseMat = new THREE.MeshStandardMaterial({ color: new THREE.Color('#12A898'), roughness: 0.56, metalness: 0, emissive: teal, emissiveIntensity: 0 });
  const house = new THREE.Mesh(houseGeo, houseMat); house.position.z = front - 0.02 + hb; house.castShadow = true; house.receiveShadow = true;
  tileGroup.add(house);

  // Die drei Bögen des Logos (runde Enden wie im SVG)
  const arcs = ARC_R.map((r, i) => {
    const g = new THREE.Group();
    const mat = new THREE.MeshStandardMaterial({ color: arcRest.clone(), roughness: 0.42, metalness: 0, emissive: white, emissiveIntensity: 0 });
    const tor = new THREE.Mesh(new THREE.TorusGeometry(r, TUBE, 14, 56, ARC_HALF * 2), mat); tor.rotation.z = -ARC_HALF;
    tor.castShadow = true;
    g.add(tor);
    for (const a of [-ARC_HALF, ARC_HALF]) {
      const cap = new THREE.Mesh(new THREE.SphereGeometry(TUBE, 14, 10), mat);
      cap.position.set(Math.cos(a) * r, Math.sin(a) * r, 0); cap.castShadow = true; g.add(cap);
    }
    g.position.set(ARC_C.x, ARC_C.y, front);
    tileGroup.add(g);
    return { g, mat, i };
  });

  // Schallringe beim Klingeln: Ringbögen, die aus dem Logo in den Raum laufen
  const ringMat = () => new THREE.MeshStandardMaterial({ color: teal, roughness: 0.35, metalness: 0, emissive: teal, emissiveIntensity: 0.3, transparent: true, opacity: 0, depthWrite: false });
  const RHALF = THREE.MathUtils.degToRad(58);
  const waves = [];
  for (let k = 0; k < RING.count * 3; k++) {
    const m = new THREE.Mesh(arcTube(RHALF), ringMat()); m.visible = false; m.renderOrder = 2;
    m.position.set(ARC_C.x, ARC_C.y, front + 0.05);
    tileGroup.add(m); waves.push(m);
  }
  const ringLife = 2.6;

  // Licht am Haus: pulsiert mit dem Ton, nach dem Abnehmen ruhig
  const glow = new THREE.PointLight(teal, 0, 3.2, 1.6); glow.position.set(ARC_C.x - 0.2, ARC_C.y - 0.2, front + 0.9); tileGroup.add(glow);

  // Boden: weicher Kontaktschatten + Schattenfänger
  const groundY = -2.55;
  const shadowCatcher = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.ShadowMaterial({ opacity: 0.14 }));
  shadowCatcher.rotation.x = -Math.PI / 2; shadowCatcher.position.y = groundY; shadowCatcher.receiveShadow = true;
  const contact = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#0A1A2B', alphaMap: contactShadowTexture(), transparent: true, depthWrite: false, opacity: 0.3 }));
  contact.rotation.x = -Math.PI / 2; contact.position.set(0.5, groundY + 0.002, -0.3); contact.scale.set(5.0, 1.7, 1); scene.add(contact);

  // Licht: Lampe links oben vorn (warm), Himmel/Boden, Kante von hinten rechts
  const hemi = new THREE.HemisphereLight('#FFFFFF', '#D8D2C6', 0.6); scene.add(hemi);
  // Lampe als Spot: weicher Lichtkegel, dadurch ein Verlauf über die Kachel statt flacher Fläche
  const key = new THREE.SpotLight('#FFF1E0', 2.4, 0, 0.42, 1, 0); key.position.set(-6.5, 7.5, 9); key.target.position.set(-0.6, 0.6, 0);
  key.castShadow = true; key.shadow.mapSize.set(1024, 1024); key.shadow.camera.near = 4; key.shadow.camera.far = 24;
  key.shadow.radius = 4; key.shadow.bias = -0.0004; key.shadow.normalBias = 0.02; scene.add(key, key.target);
  const rim = new THREE.DirectionalLight('#FFFFFF', 0.8); rim.position.set(6, 3, -5); scene.add(rim);

  obj.rotation.y = -0.5;

  function setTheme(dark) {
    tileMat.color.set(dark ? '#143656' : '#0F2A44');
    scene.environmentIntensity = dark ? 0.4 : 0.42;
    hemi.color.set(dark ? '#5B7BA0' : '#FFFFFF'); hemi.groundColor.set(dark ? '#0A1A2B' : '#D8D2C6'); hemi.intensity = dark ? 0.55 : 0.6;
    key.color.set(dark ? '#F5D3AC' : '#FFF1E0'); key.intensity = dark ? 4.2 : 2.3;
    rim.color.set(dark ? '#5EEAD4' : '#FFFFFF'); rim.intensity = dark ? 1.4 : 0.8;
    shadowCatcher.material.opacity = dark ? 0.22 : 0.08;
    contact.material.color.set(dark ? '#02080F' : '#0A1A2B'); contact.material.opacity = dark ? 0.5 : 0.2;
    ctx.glowBoost = dark ? 1.7 : 1;
    waves.forEach((m) => { m.material.emissiveIntensity = dark ? 0.9 : 0.45; });
    renderer.toneMappingExposure = dark ? 1.08 : 1;
  }

  function update(t) {
    const rs = ringState(t);
    const pick = easeInOut(span(t, PICKUP, PICKUP + 1.2)) * (1 - easeInOut(span(t, BACK, BACK + 1.8)));
    // ruhiges Schweben und Parallaxe
    obj.position.y = Math.sin(t * 0.8) * 0.04;
    obj.rotation.y = -0.5 + ctx.pointer.x * 0.12;
    obj.rotation.x = ctx.pointer.y * 0.05;

    // Schallringe
    let w = 0;
    for (let k = 0; k < RING.count; k++) for (let j = 0; j < 3; j++) {
      const m = waves[w++];
      const age = t - (RING.first + k * RING.period + j * 0.3);
      if (age < 0 || age > ringLife) { m.visible = false; continue; }
      const p = age / ringLife, e = easeOut(p);
      const r = lerp(ARC_R[0], 3.5, e);
      const tube = lerp(0.13, 0.035, e);
      m.visible = true;
      setArcTube(m.geometry, r, tube);
      m.material.opacity = Math.pow(1 - p, 1.6) * Math.min(1, age / 0.12);
      m.position.z = front + 0.05 + e * 0.9;
    }

    // Logo-Bögen: gedämpft während des Klingelns, nach dem Abnehmen nacheinander hell, dann atmend
    arcs.forEach(({ g, mat, i }) => {
      const a = easeOut(span(t, PICKUP + i * 0.22, PICKUP + i * 0.22 + 0.9)) * (1 - easeInOut(span(t, BACK, BACK + 1.8)));
      const breathe = Math.sin((t - PICKUP) * (Math.PI * 2 / 4.4) - i * 0.75);
      mat.color.copy(arcRest).lerp(arcOn[i], a);
      mat.emissiveIntensity = a * (0.06 + 0.06 * (breathe * 0.5 + 0.5)) * (ctx.glowBoost || 1);
      const sc = 1 + a * 0.028 * breathe;
      g.scale.set(sc, sc, 1);
      g.position.z = front + a * 0.07;
    });

    // Haus und Licht
    houseMat.emissiveIntensity = (rs.tone * 0.22 + pick * 0.05) * (ctx.glowBoost || 1);
    glow.intensity = (rs.tone * 2.2 + pick * 0.7) * (ctx.glowBoost || 1);
  }

  function frame(v) {
    const fov = 26, tanH = Math.tan(THREE.MathUtils.degToRad(fov / 2)), asp = v.w / v.h;
    if (v.desktop) {
      const dist = Math.max(3.9 / tanH, 3.6 / (tanH * asp * 0.5));
      return { fov, position: new THREE.Vector3(0.6, 2.6, dist), target: new THREE.Vector3(0.45, -0.35, 0), cx: 0.74, cy: 0.5 };
    }
    const dist = Math.max(3.0 / tanH, 3.15 / (tanH * asp));
    return { fov, position: new THREE.Vector3(0.6, 2.2, dist), target: new THREE.Vector3(0.2, -0.15, 0) };
  }

  return { update, setTheme, frame, still: PICKUP + 3.2, loop: LOOP };
});
