/* Tessaro – Partikel-Logo, das zur Website wird, und Intro beim ersten Besuch
   ------------------------------------------------------------------------
   Rund 1.800 Partikel, gezeichnet mit Canvas 2D. Sie bilden zwei Formen:
   - das Mosaik-Logo (3 × 3 Steine, ein T aus fünf Steinen),
   - die Skizze einer Website (Navigation, Überschrift, Button, Bild aus vier Steinen, drei Karten).
   Hero: Das Logo steht, dann ordnen sich die Partikel zur Website um. Die Maus schiebt Partikel weg,
   ein Klick oder Antippen wirbelt sie auf und wechselt zwischen Logo und Website.
   Intro (einmal pro Besuch, ca. 3,5 s): Logo setzt sich zusammen, Zoom in den mittleren Stein,
   der Bildschirm wird blau und blendet zur Website über. Danach verwandelt sich das Hero-Logo in die Website.
   Bei „Bewegung reduzieren“: kein Intro, die Website-Skizze steht still.
   Wird nur auf der Startseite geladen. Keine Bibliothek, keine externen Dateien. */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  var small = window.innerWidth < 640;

  var palette = function () {
    var cs = getComputedStyle(root);
    var g = function (n, d) { return cs.getPropertyValue(n).trim() || d; };
    return [g('--blue', '#3355FF'), g('--orange', '#FF8A3D'), g('--stone', '#E2E6EE'), g('--text', '#0F172A'), g('--line-strong', '#CBD3E1')];
  };

  // ---------- Formen (Rechtecke mit runden Ecken: x, y, b, h, Farbe 0 blau / 1 orange / 2 hellgrau / 3 Textfarbe / 4 mittelgrau, Radius) ----------
  var LOGO = { w: 30, h: 30, rects: [] };
  [[0, 0, 0], [11, 0, 0], [22, 0, 1], [0, 11, 2], [11, 11, 0], [22, 11, 2], [0, 22, 2], [11, 22, 0], [22, 22, 2]]
    .forEach(function (s) { LOGO.rects.push([s[0], s[1], 8, 8, s[2], 1.6]); });
  var WEB = { w: 40, h: 30, rects: [
    [1.2, 1, 1.1, 1.1, 4, .55], [2.9, 1, 1.1, 1.1, 4, .55], [4.6, 1, 1.1, 1.1, 4, .55], [10, .8, 20, 1.5, 2, .75],
    [2, 4.4, 4.2, 1.5, 0, .5], [24.5, 4.75, 3.2, .8, 4, .4], [29.2, 4.75, 3.2, .8, 4, .4], [33.9, 4.75, 3.2, .8, 4, .4],
    [2, 8.2, 19.5, 2.3, 3, .6], [2, 11.5, 14, 2.3, 3, .6],
    [2, 15.4, 18, .9, 4, .45], [2, 17, 13, .9, 4, .45],
    [2, 19.6, 7.4, 2.4, 0, .7],
    [25, 8.2, 6.3, 6.3, 0, 1.2], [32, 8.2, 6.3, 6.3, 2, 1.2], [25, 15.2, 6.3, 6.3, 2, 1.2], [32, 15.2, 6.3, 6.3, 0, 1.2],
    [2, 24.4, 11, 4.8, 2, .9], [14.5, 24.4, 11, 4.8, 2, .9], [27, 24.4, 11.3, 4.8, 2, .9],
    [3.2, 25.6, 2, 2, 0, .5], [15.7, 25.6, 2, 2, 0, .5], [28.2, 25.6, 2, 2, 0, .5]
  ] };

  var DRAW_ORDER = [2, 4, 3, 0, 1];
  var inside = function (r, x, y) {
    var R = r[5], cx = Math.min(Math.max(x, r[0] + R), r[0] + r[2] - R), cy = Math.min(Math.max(y, r[1] + R), r[1] + r[3] - R);
    return (x - cx) * (x - cx) + (y - cy) * (y - cy) <= R * R;
  };
  var gridPoints = function (shape, step) {
    var pts = [];
    shape.rects.forEach(function (r, ri) {
      var nx = Math.max(1, Math.round(r[2] / step)), ny = Math.max(1, Math.round(r[3] / step));
      var sx = r[2] / nx, sy = r[3] / ny;
      for (var j = 0; j < ny; j++) for (var i = 0; i < nx; i++) {
        var x = r[0] + (i + .5) * sx, y = r[1] + (j + .5) * sy;
        if (!inside(r, x, y)) continue;
        var covered = false;
        for (var q = ri + 1; q < shape.rects.length; q++) if (inside(shape.rects[q], x, y)) { covered = true; break; }
        if (!covered) pts.push([x, y, r[4]]);
      }
    });
    return pts;
  };
  // Genau n Punkte, gleichmäßig verteilt, von oben nach unten sortiert (so wandern Nachbarn gemeinsam)
  var shapePoints = function (shape, n) {
    var area = 0;
    shape.rects.forEach(function (r) { area += r[2] * r[3]; });
    var step = Math.sqrt(area / n), pts = gridPoints(shape, step);
    for (var k = 0; k < 6 && Math.abs(pts.length - n) > n * 0.02; k++) { step *= Math.sqrt(pts.length / n); pts = gridPoints(shape, step); }
    while (pts.length > n) { step *= 1.01; pts = gridPoints(shape, step); } // nie zu viele: keine Löcher
    for (var m = 0; pts.length < n; m++) pts.push(pts[(m * 7919) % pts.length]); // Rest deckungsgleich doppeln
    pts.sort(function (a, b) { return (a[1] - b[1]) || (a[0] - b[0]); });
    return { pts: pts, step: step };
  };

  function Field(canvas, opt) {
    this.c = canvas; this.ctx = canvas.getContext('2d'); this.o = opt;
    var n = this.n = opt.count;
    this.shapes = {};
    var names = opt.shapes || ['logo'];
    for (var s = 0; s < names.length; s++) {
      var def = names[s] === 'web' ? WEB : LOGO, sp = shapePoints(def, n);
      var ux = new Float32Array(n), uy = new Float32Array(n), role = new Uint8Array(n);
      for (var i = 0; i < n; i++) { ux[i] = sp.pts[i][0]; uy[i] = sp.pts[i][1]; role[i] = sp.pts[i][2]; }
      this.shapes[names[s]] = { def: def, ux: ux, uy: uy, role: role, step: sp.step };
    }
    this.x = new Float32Array(n); this.y = new Float32Array(n); this.vx = new Float32Array(n); this.vy = new Float32Array(n);
    this.sx = new Float32Array(n); this.sy = new Float32Array(n); this.dl = new Float32Array(n); this.cv = new Float32Array(n);
    this.tx = new Float32Array(n); this.ty = new Float32Array(n); this.ph = new Float32Array(n); this.q = new Float32Array(n);
    this.role = new Uint8Array(n); this.from = new Uint8Array(n);
    this.arr = null; this.colors = palette(); this.zoom = 1; this.pointer = null; this.breath = !reduce;
    this.use(names[0]);
    this.role.set(this.cur.role);
    this.layout();
  }
  Field.prototype.use = function (name) {
    this.name = name; this.cur = this.shapes[name];
    for (var i = 0; i < this.n; i++) this.ph[i] = (this.cur.ux[i] + this.cur.uy[i]) * 0.22;
    this.targets();
  };
  Field.prototype.layout = function () {
    var w = this.c.clientWidth, h = this.c.clientHeight, dpr = Math.min(window.devicePixelRatio || 1, 2);
    if (!w || !h) return false;
    this.w = w; this.h = h; this.dpr = dpr;
    this.c.width = Math.round(w * dpr); this.c.height = Math.round(h * dpr);
    // gemeinsamer Maßstab: die breiteste Form füllt den Anteil "scale" der Fläche
    var mw = 30, mh = 30;
    for (var k in this.shapes) { mw = Math.max(mw, this.shapes[k].def.w); mh = Math.max(mh, this.shapes[k].def.h); }
    this.k = Math.min(w / mw, h / mh) * this.o.scale;
    this.L = 30 * this.k;
    this.targets();
    return true;
  };
  Field.prototype.targets = function () {
    if (!this.k) return;
    var c = this.cur, d = c.def, k = this.k, ox = (this.w - d.w * k) / 2, oy = (this.h - d.h * k) / 2;
    for (var i = 0; i < this.n; i++) { this.tx[i] = ox + c.ux[i] * k; this.ty[i] = oy + c.uy[i] * k; }
    this.size = Math.max(1.3, c.step * k * 0.78);
  };
  Field.prototype.scatter = function () {
    var R = Math.max(this.w, this.h);
    for (var i = 0; i < this.n; i++) {
      var a = Math.random() * 6.283, r = (0.12 + Math.sqrt(Math.random()) * 0.62) * R;
      this.x[i] = this.w / 2 + Math.cos(a) * r; this.y[i] = this.h / 2 + Math.sin(a) * r;
      this.vx[i] = 0; this.vy[i] = 0;
    }
  };
  Field.prototype.settle = function () {
    this.arr = null;
    for (var i = 0; i < this.n; i++) { this.x[i] = this.tx[i]; this.y[i] = this.ty[i]; this.vx[i] = 0; this.vy[i] = 0; }
    this.role.set(this.cur.role);
  };
  // Zeitgesteuertes Umordnen: weich beschleunigt und abgebremst, leicht versetzt und im Bogen
  Field.prototype.arrive = function (now, dur, spread, bend) {
    this.arr = { t0: now, dur: dur, end: now + dur + spread };
    this.from.set(this.role);
    for (var i = 0; i < this.n; i++) {
      this.sx[i] = this.x[i]; this.sy[i] = this.y[i];
      this.dl[i] = Math.random() * spread; this.cv[i] = (Math.random() - 0.5) * (bend == null ? 0.5 : bend);
      this.vx[i] = 0; this.vy[i] = 0; this.q[i] = 0;
    }
  };
  Field.prototype.morph = function (name, now, dur, spread) {
    this.use(name);
    this.arrive(now, dur, spread, 0.2);
  };
  // Klick: Partikel wirbeln auf und finden federnd in die andere Form
  Field.prototype.toggle = function (px, py) {
    this.arr = null;
    this.use(this.name === 'web' && this.shapes.logo ? 'logo' : (this.shapes.web ? 'web' : this.name));
    this.role.set(this.cur.role);
    var f = this.k * 1.4;
    for (var i = 0; i < this.n; i++) {
      var dx = this.x[i] - px, dy = this.y[i] - py, d = Math.sqrt(dx * dx + dy * dy) || 1, s = f * (0.5 + Math.random());
      this.vx[i] += dx / d * s + (Math.random() - 0.5) * f * 0.6;
      this.vy[i] += dy / d * s + (Math.random() - 0.5) * f * 0.6;
    }
  };
  Field.prototype.update = function (now) {
    var o = this.o, k = this.k, p = this.pointer;
    var R = this.L * 0.17, R2 = R * R, F = o.push * k * 0.5;
    var amp = this.breath ? k * 0.05 : 0, t = now * 0.0016;
    var a = this.arr;
    if (a && now >= a.end) { this.arr = a = null; this.role.set(this.cur.role); }
    if (a) {
      for (var j = 0; j < this.n; j++) {
        var q = (now - a.t0 - this.dl[j]) / a.dur;
        q = q < 0 ? 0 : (q > 1 ? 1 : q);
        var e = q < 0.5 ? 4 * q * q * q : 1 - Math.pow(-2 * q + 2, 3) / 2;
        this.q[j] = e; this.role[j] = e < 0.5 ? this.from[j] : this.cur.role[j];
        var gx = this.tx[j], gy = this.ty[j];
        if (amp) { var w2 = Math.sin(t - this.ph[j]); gx += w2 * amp; gy += w2 * amp; }
        var ddx = gx - this.sx[j], ddy = gy - this.sy[j], bend = Math.sin(Math.PI * e) * this.cv[j];
        this.x[j] = this.sx[j] + ddx * e - ddy * bend;
        this.y[j] = this.sy[j] + ddy * e + ddx * bend;
      }
      return;
    }
    for (var i = 0; i < this.n; i++) {
      var tx = this.tx[i], ty = this.ty[i];
      if (amp) { var wv = Math.sin(t - this.ph[i]); tx += wv * amp; ty += wv * amp; }
      var x = this.x[i], y = this.y[i];
      var ax = (tx - x) * o.spring, ay = (ty - y) * o.spring;
      if (p) {
        var dx = x - p.x, dy = y - p.y, d2 = dx * dx + dy * dy;
        if (d2 < R2 && d2 > 0.01) { var d = Math.sqrt(d2), f = (1 - d / R) * F; ax += dx / d * f; ay += dy / d * f; }
      }
      var vx = (this.vx[i] + ax) * o.damp, vy = (this.vy[i] + ay) * o.damp;
      this.vx[i] = vx; this.vy[i] = vy; this.x[i] = x + vx; this.y[i] = y + vy;
    }
  };
  // Ruhe erreicht: alle Partikel stehen (für das Anhalten der Schleife)
  Field.prototype.calm = function () {
    for (var i = 0; i < this.n; i++) if (Math.abs(this.vx[i]) > 0.01 || Math.abs(this.vy[i]) > 0.01 || Math.abs(this.x[i] - this.tx[i]) > 0.05 || Math.abs(this.y[i] - this.ty[i]) > 0.05) return false;
    return true;
  };
  Field.prototype.draw = function (cover) {
    var ctx = this.ctx, d = this.dpr, z = this.zoom, cx = this.w / 2, cy = this.h / 2;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, this.c.width, this.c.height);
    ctx.setTransform(d * z, 0, 0, d * z, d * cx * (1 - z), d * cy * (1 - z));
    var s = this.size, h = s / 2;
    for (var o = 0; o < DRAW_ORDER.length; o++) { // helle Flächen zuerst, Akzente obenauf
      var r = DRAW_ORDER[o];
      ctx.fillStyle = this.colors[r];
      ctx.beginPath();
      for (var i = 0; i < this.n; i++) if (this.role[i] === r) ctx.rect(this.x[i] - h, this.y[i] - h, s, s);
      ctx.fill();
    }
    if (cover) { // Intro-Ende: Fläche deckend blau füllen, damit nie Text und Kacheln gemischt zu sehen sind
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.globalAlpha = cover; ctx.fillStyle = this.colors[0]; ctx.fillRect(0, 0, this.c.width, this.c.height); ctx.globalAlpha = 1;
    }
  };

  // ---------- gemeinsame Animationsschleife ----------
  var tasks = [], running = false;
  var frame = function (now) {
    var keep = false;
    for (var i = tasks.length - 1; i >= 0; i--) { if (tasks[i](now) === false) tasks.splice(i, 1); else keep = true; }
    running = keep;
    if (keep) window.requestAnimationFrame(frame);
  };
  var schedule = function (fn) {
    tasks.push(fn);
    if (!running) { running = true; window.requestAnimationFrame(frame); }
  };

  // ---------- Hero ----------
  var stage = document.querySelector('[data-particles]');
  var hero = null, heroVisible = true, heroActive = false, heroLoop = false, heroMorphAt = 0, heroIdleAt = 0;
  var startHeroLoop = function () {
    if (reduce || !hero) return;
    // Nach 6 s ohne Bewegung oder Zeiger hört das „Atmen“ auf; stehen alle Partikel, hält die Schleife an (spart Rechenzeit)
    heroIdleAt = performance.now() + 6000; hero.breath = true;
    if (heroLoop) return;
    heroLoop = true;
    schedule(function (now) {
      if (!heroVisible || document.hidden || !heroActive) { heroLoop = false; return false; }
      if (heroMorphAt && now >= heroMorphAt) { heroMorphAt = 0; hero.morph('web', now, 1400, 400); heroIdleAt = now + 6000; }
      hero.update(now); hero.draw();
      if (!heroMorphAt && !hero.arr && !hero.pointer && now > heroIdleAt) {
        hero.breath = false;
        if (hero.calm()) { heroLoop = false; return false; }
      }
      return true;
    });
  };
  // Logo steht sofort, kurz danach ordnen sich die Partikel zur Website (startet erst, wenn sichtbar)
  var heroAssemble = function (delay) {
    if (!hero) return;
    heroActive = true;
    if (reduce) { hero.use('web'); hero.settle(); hero.draw(); return; }
    hero.use('logo'); hero.settle(); hero.draw();
    heroMorphAt = 0;
    var arm = function () { heroMorphAt = performance.now() + (delay || 700); startHeroLoop(); };
    if (heroVisible) arm(); else heroPending = arm;
  };
  var heroPending = null;
  if (stage) {
    var canvas = stage.querySelector('canvas');
    if (canvas && canvas.getContext) {
      hero = new Field(canvas, { count: small ? 1000 : 1800, scale: 0.94, spring: 0.03, damp: 0.88, push: 1, shapes: ['logo', 'web'] });
      stage.classList.add('ready');
      var local = function (e) { var r = canvas.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; };
      if (!reduce) {
        canvas.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') { hero.pointer = local(e); startHeroLoop(); } });
        canvas.addEventListener('pointerleave', function () { hero.pointer = null; });
        canvas.addEventListener('pointerdown', function (e) { var q = local(e); heroMorphAt = 0; hero.toggle(q.x, q.y); startHeroLoop(); });
      }
      if ('IntersectionObserver' in window) {
        heroVisible = false;
        new IntersectionObserver(function (en) {
          heroVisible = en[0].isIntersecting;
          if (heroVisible && heroPending) { var f = heroPending; heroPending = null; f(); }
          if (heroVisible) startHeroLoop();
        }, { threshold: 0.35 }).observe(canvas);
      }
      document.addEventListener('visibilitychange', function () { if (!document.hidden) startHeroLoop(); });
      if (!root.classList.contains('intro')) heroAssemble(900);
    }
  }

  // ---------- Intro ----------
  var layer = document.getElementById('intro-layer');
  var introRunning = false;
  var runIntro = function () {
    if (!layer || introRunning || reduce) { if (layer) root.classList.remove('intro'); heroAssemble(900); return; }
    introRunning = true;
    try { sessionStorage.setItem('tessaro-intro', '1'); } catch (e) {}
    root.classList.add('intro');
    // Während des Intros ist die Seite darunter nicht erreichbar (Tab bleibt auf „Intro überspringen“)
    var under = document.querySelectorAll('body > header, body > main, body > footer, body > .skip');
    under.forEach(function (el) { el.inert = true; });
    layer.style.animation = 'none'; layer.style.opacity = '1'; layer.style.visibility = 'visible';
    var oldOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    if (hero) { heroActive = false; heroMorphAt = 0; hero.ctx.setTransform(1, 0, 0, 1, 0, 0); hero.ctx.clearRect(0, 0, hero.c.width, hero.c.height); }
    var f = new Field(layer.querySelector('canvas'), { count: small ? 1100 : 2400, scale: small ? 0.66 : 0.5, spring: 0.028, damp: 0.9, push: 0 });
    f.breath = true;
    f.scatter();
    f.arrive(performance.now(), 1300, 500);
    // Zeitplan: Zusammensetzen bis ca. 1,8 s, Logo steht bis 2,3 s, Zoom 1 s, Überblenden 0,4 s
    var t0 = performance.now(), HOLD = 2300, ZOOM = 1000, FADE = 400, fadeAt = 0, skip = false;
    var finish = function () {
      root.classList.remove('intro');
      under.forEach(function (el) { el.inert = false; });
      layer.style.opacity = ''; layer.style.visibility = '';
      document.body.style.overflow = oldOverflow;
      introRunning = false;
      document.removeEventListener('keydown', onKey);
      var btn = document.getElementById('intro-skip');
      if (btn && document.activeElement === btn) { var main = document.getElementById('inhalt'); if (main) main.focus({ preventScroll: true }); }
    };
    var doSkip = function () {
      if (skip) return;
      skip = true;
      if (performance.now() - t0 < HOLD) { t0 = performance.now() - HOLD; ZOOM = 450; }
    };
    var onKey = function (e) { if (e.key === 'Escape') doSkip(); };
    document.addEventListener('keydown', onKey);
    layer.onclick = doSkip;
    schedule(function (now) {
      if (fadeAt) {
        var fp = Math.min(1, (now - fadeAt) / FADE);
        layer.style.opacity = String(1 - fp * fp * (3 - 2 * fp));
        if (fp >= 1) { finish(); return false; }
        return true;
      }
      var el = now - t0;
      f.update(now);
      if (el > HOLD) {
        var p = Math.min(1, (el - HOLD) / ZOOM);
        f.zoom = Math.pow(40, Math.pow(p, 2.2));
        var cover = p < 0.6 ? 0 : Math.min(1, (p - 0.6) / 0.35);
        f.draw(cover);
        if (p >= 1) { fadeAt = now; heroAssemble(450); }
        return true;
      }
      f.draw();
      return true;
    });
  };

  if (root.classList.contains('intro')) runIntro();
  var replay = document.getElementById('intro-replay');
  if (replay) {
    if (reduce || !layer) replay.hidden = true;
    replay.addEventListener('click', function () {
      if (introRunning) return;
      window.scrollTo(0, 0); runIntro();
      var sk = document.getElementById('intro-skip'); if (sk && introRunning) sk.focus({ preventScroll: true });
    });
  }

  // ---------- Farben bei Hell/Dunkel, Größe bei Fensteränderung ----------
  var recolor = function () {
    if (!hero) return;
    hero.colors = palette();
    if (reduce || !heroLoop) hero.draw();
  };
  new MutationObserver(recolor).observe(root, { attributes: true, attributeFilter: ['data-mode'] });
  if (window.matchMedia) {
    var mq = window.matchMedia('(prefers-color-scheme: dark)');
    if (mq.addEventListener) mq.addEventListener('change', recolor);
  }
  var rt = 0;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(function () {
      if (!hero) return;
      if (hero.layout() && heroActive) { hero.settle(); hero.draw(); startHeroLoop(); }
    }, 120);
  });
})();
