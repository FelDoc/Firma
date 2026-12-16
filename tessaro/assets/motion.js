/* Tessaro – Bewegung: weiches Scrollen (Lenis) und gelegte Steine (GSAP ScrollTrigger).
   Optional: Ohne Skript oder bei reduzierter Bewegung steht alles sofort da.
   Die Bibliotheken (assets/vendor/) lädt diese Datei selbst nach, und nur auf Seiten mit Animationszielen:
   Rechtstexte, Kontakt, App-Seite und reduzierte Bewegung laden 0 KB davon. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var TARGETS = '.svc-cards, .pk-list, .process, .pcards, .tri, .svc-half, .style-ex, .style-row, .word, .care-price, .mega-2, .closing h2, .extras, .values-line';
  if (reduce || !document.querySelector(TARGETS)) return;
  var me = document.currentScript && document.currentScript.src;
  var base = me ? me.replace(/motion(\.min)?\.js(\?.*)?$/, 'vendor/') : 'assets/vendor/';
  var files = ['lenis.min.js', 'gsap.min.js', 'ScrollTrigger.min.js'], left = files.length;
  files.forEach(function (f) {
    var s = document.createElement('script');
    s.src = base + f; s.async = false;
    s.onload = s.onerror = function () { if (--left === 0) run(); };
    document.head.appendChild(s);
  });
  function run() {
  var gsap = window.gsap, ST = window.ScrollTrigger;
  if (!gsap || !ST) return;
  gsap.registerPlugin(ST);
  if (window.Lenis && !window.Capacitor) {
    var lenis = new window.Lenis({ lerp: 0.11, wheelMultiplier: 0.9, anchors: { offset: -88 } });
    lenis.on('scroll', ST.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
    var menu = document.getElementById('mobile-menu');
    if (menu && 'MutationObserver' in window) new MutationObserver(function () { menu.hidden ? lenis.start() : lenis.stop(); }).observe(menu, { attributes: true, attributeFilter: ['hidden'] });
  }
  /* Karten legen sich wie Steine: von unten, versetzt (ohne Drehung, damit Schrift scharf bleibt) */
  ['.svc-cards > li', '.pk-list > li', '.process > li', '.pcards > .pcard', '.tri > .tri-item', '.extras > li', '.values-line > li', '.style-row > li'].forEach(function (sel) {
    var items = gsap.utils.toArray(sel);
    if (!items.length) return;
    gsap.from(items, { y: 32, opacity: 0, duration: 0.9, ease: 'power3.out', stagger: 0.09, clearProps: 'transform',
      scrollTrigger: { trigger: items[0].parentNode, start: 'top 80%' } });
  });
  /* Unterseiten: Exponate werden auf den Tisch gestellt (Foto hebt sich aus der Fläche, Text folgt) */
  gsap.utils.toArray('.svc-half, .style-ex').forEach(function (ex) {
    var media = ex.querySelector('.svc-visual, .se-model');
    var body = ex.querySelectorAll('.svc-half-body, .se-head, .se-preview');
    var tl = gsap.timeline({ scrollTrigger: { trigger: ex, start: 'top 78%' } });
    if (media) tl.from(media, { y: 32, opacity: 0, duration: 0.9, ease: 'power3.out', clearProps: 'transform' });
    if (body.length) tl.from(body, { y: 24, opacity: 0, duration: 0.9, ease: 'power3.out', stagger: 0.09, clearProps: 'transform' }, 0.12);
  });
  /* Steine im Wort „tessera“ legen sich nacheinander (ohne Überschwingen, damit es ruhig bleibt) */
  var letters = gsap.utils.toArray('.word span');
  if (letters.length) gsap.from(letters, { y: -24, opacity: 0, duration: 0.8, ease: 'power3.out', stagger: 0.07, clearProps: 'transform', scrollTrigger: { trigger: letters[0].parentNode, start: 'top 82%' } });
  /* Riesenziffer der Pflege-Leiste */
  gsap.utils.toArray('.care-price b').forEach(function (b) {
    gsap.from(b, { yPercent: 18, opacity: 0, duration: 1.1, ease: 'power3.out', clearProps: 'transform', scrollTrigger: { trigger: b, start: 'top 88%' } });
  });
  /* Riesenwörter fahren ein */
  gsap.utils.toArray('.mega-2, .closing h2').forEach(function (h) {
    gsap.from(h, { yPercent: 18, opacity: 0, duration: 1.1, ease: 'power3.out', clearProps: 'transform', scrollTrigger: { trigger: h, start: 'top 85%' } });
  });
  }
})();
