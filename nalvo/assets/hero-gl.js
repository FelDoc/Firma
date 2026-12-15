/* Ruftakt – Hero: Licht und Schall über der Bildplatte (WebGL, ohne Bibliothek).
   Das Telefon im Schaufenster klingelt im deutschen Rhythmus (1 s Ton, 4 s Pause), nach drei Rufen
   nimmt Ruftakt ab: aus dem Klingeln werden die drei Schallbögen des Logos, die ruhig atmen.
   Position des Telefons im Bild: data-phone="x,y" (0–1) an .hero-night, sonst Standardwert.
   Aus bei reduzierter Bewegung, ohne WebGL, im Hintergrund-Tab und außerhalb des Sichtfelds. */
(function () {
  'use strict';
  var hero = document.querySelector('[data-hero]');
  var canvas = hero && hero.querySelector('[data-gl]');
  if (!canvas || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var gl = canvas.getContext('webgl', { premultipliedAlpha: true, alpha: true, antialias: false, powerPreference: 'low-power' });
  if (!gl) return;
  // Schwache Geräte: Software-Rendering (SwiftShader, llvmpipe) oder Datensparmodus → Foto bleibt allein
  var dbg = gl.getExtension('WEBGL_debug_renderer_info');
  var rname = dbg ? String(gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL)) : '';
  // ?gl=1 erzwingt die Szene (nur für Screenshots in Testumgebungen)
  if (!/[?&]gl=1/.test(location.search) && /swiftshader|llvmpipe|software|basic render/i.test(rname) || (navigator.connection && navigator.connection.saveData)) return;

  var VS = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
  var FS = [
    'precision mediump float;',
    'uniform vec2 uRes;uniform vec2 uPhone;uniform float uT;uniform float uPick;uniform float uScale;',
    'float ring(float d,float r,float w){float x=(d-r)/w;return exp(-x*x);}',
    'void main(){',
    ' vec2 px=gl_FragCoord.xy; px.y=uRes.y-px.y;',
    ' vec2 v=(px-uPhone)/uScale; float d=length(v);',
    ' vec3 teal=vec3(.17,.83,.75); vec3 lamp=vec3(.95,.76,.55);',
    ' float a=0.;',
    // Klingeln: in den ersten 1,0 s jedes 5-s-Zyklus laufen Ringe nach außen
    ' float c=mod(uT,5.);',
    ' for(int i=0;i<4;i++){float s=c-float(i)*.28; if(s>0.&&s<2.6){float r=s*.34; a+=ring(d,r,.012+s*.01)*(1.-s/2.6)*.9*(1.-uPick);} }',
    // Abgenommen: drei Bögen nach rechts, wie im Logo, atmend
    ' float ang=atan(v.y,v.x); float side=smoothstep(.95,.55,abs(ang));',
    ' for(int j=1;j<4;j++){float fj=float(j); float r=fj*.085+.02*sin(uT*2.2-fj*.9); a+=ring(d,r,.011)*side*(1.15-fj*.25)*uPick;}',
    // Licht am Telefon
    ' float glow=exp(-d*d*90.)*(.55+.25*sin(uT*3.))+exp(-d*d*6.)*.12;',
    ' vec3 col=mix(teal,lamp,smoothstep(.0,.6,d))*a+teal*glow;',
    ' float al=clamp(a*.75+glow*.6,0.,1.);',
    ' gl_FragColor=vec4(col*al,al);',
    '}'
  ].join('\n');

  var sh = function (type, src) { var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return gl.getShaderParameter(s, gl.COMPILE_STATUS) ? s : null; };
  var vs = sh(gl.VERTEX_SHADER, VS), fs = sh(gl.FRAGMENT_SHADER, FS);
  if (!vs || !fs) return;
  var prog = gl.createProgram(); gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
  gl.useProgram(prog);
  var buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  var loc = gl.getAttribLocation(prog, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  var U = {}; ['uRes', 'uPhone', 'uT', 'uPick', 'uScale'].forEach(function (n) { U[n] = gl.getUniformLocation(prog, n); });
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

  // Heller Modus zeigt das Tagesfoto (.hn-day), Dunkelmodus das Abendfoto (.hn-nightimg); Position je Foto
  var isDay = function () { var d = hero.querySelector('.hn-day'); return !!(d && getComputedStyle(d).display !== 'none'); };
  var img = null;
  var phone = function () {
    var narrow = window.matchMedia('(max-width: 720px)').matches;
    var key = 'data-phone' + (isDay() ? '-day' : '') + (narrow ? '-mobile' : '');
    var raw = hero.getAttribute(key) || (narrow ? '0.5,0.5' : '0.7,0.6');
    return raw.split(',').map(Number);
  };
  var dpr = 1, W = 0, H = 0, P = [0, 0];
  var resize = function () {
    dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    img = hero.querySelector(isDay() ? '.hn-day img' : '.hn-nightimg img') || hero.querySelector('.hn-media img');
    // Fläche des Bildes messen (mobil ist sie niedriger als der ganze Hero), sonst werden die Ringe gestaucht
    var r = canvas.getBoundingClientRect(); W = r.width; H = r.height;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    gl.viewport(0, 0, canvas.width, canvas.height);
    // Bildkoordinate des Telefons auf die Fläche abbilden (object-fit: cover, object-position aus CSS)
    var iw = (img && img.naturalWidth) || 1600, ih = (img && img.naturalHeight) || 1000;
    var s = Math.max(W / iw, H / ih), dw = iw * s, dh = ih * s;
    var pos = img ? getComputedStyle(img).objectPosition.split(' ').map(function (v) { return parseFloat(v) / 100; }) : [0.5, 0.5];
    var ox = (W - dw) * (isNaN(pos[0]) ? .5 : pos[0]), oy = (H - dh) * (isNaN(pos[1]) ? .5 : pos[1]);
    var ph = phone();
    P = [(ox + ph[0] * dw) * dpr, (oy + ph[1] * dh) * dpr];
  };

  var t0 = performance.now(), running = false, visible = true, raf = 0, pick = 0, dead = false, io = null;
  var slow = 0, last = 0, frames = 0;
  var frame = function (now) {
    raf = 0;
    if (!running) return;
    // Bricht ab, wenn das Gerät zu langsam zeichnet (mehr als 10 von 40 Bildern über 50 ms)
    if (!/[?&]gl=1/.test(location.search) && last && frames < 40) { frames++; if (now - last > 50) slow++; if (slow > 10) { dead = true; running = false; canvas.classList.remove('is-on'); if (io) io.disconnect(); return; } }
    last = now;
    var t = (now - t0) / 1000;
    // Nach drei Rufen (15 s) nimmt Ruftakt ab
    var target = t > 14.6 ? 1 : 0; pick += (target - pick) * 0.04;
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniform2f(U.uRes, canvas.width, canvas.height);
    gl.uniform2f(U.uPhone, P[0], P[1]);
    gl.uniform1f(U.uT, t); gl.uniform1f(U.uPick, pick);
    gl.uniform1f(U.uScale, Math.min(canvas.width, canvas.height) * 0.9);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    raf = requestAnimationFrame(frame);
  };
  var sync = function () {
    if (dead) return;
    var should = visible && !document.hidden;
    if (should && !running) { running = true; if (!raf) raf = requestAnimationFrame(frame); }
    if (!should) running = false;
  };
  var go = function () {
    resize(); canvas.classList.add('is-on');
    io = new IntersectionObserver(function (en) { visible = en[0].isIntersecting; sync(); }); io.observe(hero);
    document.addEventListener('visibilitychange', sync);
    var to; window.addEventListener('resize', function () { clearTimeout(to); to = setTimeout(resize, 120); });
    // Hell/Dunkel gewechselt: anderes Foto, andere Telefonposition (nach dem Laden des Fotos neu messen)
    new MutationObserver(function () {
      resize(); if (img && !img.complete) img.addEventListener('load', resize, { once: true });
    }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-mode'] });
    sync();
  };
  img = hero.querySelector(isDay() ? '.hn-day img' : '.hn-nightimg img');
  if (img && !img.complete) img.addEventListener('load', go, { once: true }); else go();
})();
