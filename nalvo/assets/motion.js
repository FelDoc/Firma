/* Nalvo – Bewegung: weiches Scrollen (Lenis), angeheftete Erzählung und Grundriss-Linie (GSAP ScrollTrigger).
   Alles optional: Ohne Skript oder bei reduzierter Bewegung steht der Inhalt vollständig da. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var gsap = window.gsap, ST = window.ScrollTrigger;
  var story = document.querySelector('[data-story]');

  /* Erzählung: welcher Schritt ist aktiv */
  var setStep = function (n) {
    if (!story) return;
    var stage = story.querySelector('[data-stage]');
    if (stage) stage.setAttribute('data-stage', String(n));
    story.querySelectorAll('.story-steps li').forEach(function (li) { li.classList.toggle('is-active', li.getAttribute('data-step') === String(n)); });
    if (n >= 2 && window.nalvoPlay) window.nalvoPlay();
  };

  if (reduce || !gsap || !ST) {
    // Ohne Bibliotheken: Schritte über IntersectionObserver
    if (story && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (en) {
        en.forEach(function (e) { if (e.isIntersecting) setStep(+e.target.getAttribute('data-step')); });
      }, { rootMargin: '-45% 0px -45% 0px' });
      story.querySelectorAll('.story-steps li').forEach(function (li) { io.observe(li); });
    }
    return;
  }

  gsap.registerPlugin(ST);

  /* Weiches Scrollen, an ScrollTrigger gekoppelt. Anker-Links laufen über Lenis. */
  if (window.Lenis && !window.Capacitor) {
    var lenis = new window.Lenis({ lerp: 0.11, wheelMultiplier: 0.9, anchors: { offset: -88 } });
    lenis.on('scroll', ST.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
    window.nalvoLenis = lenis;
    // Menü offen: Scrollen anhalten
    var menu = document.getElementById('mobile-menu');
    if (menu && 'MutationObserver' in window) new MutationObserver(function () { menu.hidden ? lenis.start() : lenis.stop(); }).observe(menu, { attributes: true, attributeFilter: ['hidden'] });
  }

  /* Erzählung */
  if (story) {
    story.querySelectorAll('.story-steps li').forEach(function (li) {
      ST.create({ trigger: li, start: 'top 58%', end: 'bottom 58%', onToggle: function (self) { if (self.isActive) setStep(+li.getAttribute('data-step')); } });
    });
    setStep(1);
  }

  /* Grundriss: die Route des Anrufs zeichnet sich beim Scrollen */
  var route = document.querySelector('.plan-route');
  if (route && route.getTotalLength) {
    var len = route.getTotalLength();
    gsap.set(route, { strokeDasharray: len, strokeDashoffset: len });
    gsap.to(route, { strokeDashoffset: 0, ease: 'none', scrollTrigger: { trigger: '[data-plan]', start: 'top 75%', end: 'bottom 60%', scrub: 0.6 } });
    gsap.from('.plan-pins circle', { scale: 0, transformOrigin: '50% 50%', stagger: 0.2, duration: 0.5, ease: 'back.out(2)', scrollTrigger: { trigger: '[data-plan]', start: 'top 65%' } });
    gsap.from('.room', { y: 16, opacity: 0, stagger: 0.12, duration: 0.8, ease: 'power3.out', scrollTrigger: { trigger: '[data-plan]', start: 'top 70%' } });
  }

  /* Bilder: ruhiges Aufdecken von unten, einmalig */
  gsap.utils.toArray('.xp-photo picture, .faq-img, .ln-media').forEach(function (el) {
    gsap.fromTo(el, { clipPath: 'inset(12% 0 0 0)' }, { clipPath: 'inset(0% 0 0 0)', duration: 1.2, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 85%' } });
  });
  /* Hero-Bild zieht beim Wegscrollen leicht zurück */
  var heroImg = document.querySelector('.hn-media');
  if (heroImg) gsap.to(heroImg, { yPercent: 12, scale: 1.04, ease: 'none', scrollTrigger: { trigger: '.hero-night', start: 'top top', end: 'bottom top', scrub: true } });
})();
