/* Tessaro – Bewegung: weiches Scrollen (Lenis) und gelegte Steine (GSAP ScrollTrigger).
   Optional: Ohne Skript oder bei reduzierter Bewegung steht alles sofort da. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var gsap = window.gsap, ST = window.ScrollTrigger;
  if (reduce || !gsap || !ST) return;
  gsap.registerPlugin(ST);
  if (window.Lenis && !window.Capacitor) {
    var lenis = new window.Lenis({ lerp: 0.11, wheelMultiplier: 0.9, anchors: { offset: -88 } });
    lenis.on('scroll', ST.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
    var menu = document.getElementById('mobile-menu');
    if (menu && 'MutationObserver' in window) new MutationObserver(function () { menu.hidden ? lenis.start() : lenis.stop(); }).observe(menu, { attributes: true, attributeFilter: ['hidden'] });
  }
  /* Karten legen sich wie Steine: kurz anheben, setzen, versetzt */
  ['.svc-cards > li', '.pk-list > li', '.process > li'].forEach(function (sel) {
    var items = gsap.utils.toArray(sel);
    if (!items.length) return;
    gsap.from(items, { y: 48, rotate: function (i) { return i % 2 ? 1.2 : -1.2; }, opacity: 0, duration: 0.9, ease: 'power3.out', stagger: 0.09,
      scrollTrigger: { trigger: items[0].parentNode, start: 'top 80%' } });
  });
  /* Riesenwörter fahren ein */
  gsap.utils.toArray('.mega-2, .closing h2').forEach(function (h) {
    gsap.from(h, { yPercent: 18, opacity: 0, duration: 1.1, ease: 'power3.out', scrollTrigger: { trigger: h, start: 'top 85%' } });
  });
})();
