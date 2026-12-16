/* Ruftakt – Bewegung: weiches Scrollen (Lenis), angeheftete Erzählung und Grundriss-Linie (GSAP ScrollTrigger).
   Alles optional: Ohne Skript oder bei reduzierter Bewegung steht der Inhalt vollständig da. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var story = document.querySelector('[data-story]');
  var me = document.currentScript;
  var base = me && me.src ? me.src.replace(/motion(\.min)?\.js(\?.*)?$/, '') : 'assets/';
  var gsap, ST;

  /* Erzählung: welcher Schritt ist aktiv */
  var setStep = function (n) {
    if (!story) return;
    var stage = story.querySelector('[data-stage]');
    if (stage) stage.setAttribute('data-stage', String(n));
    story.querySelectorAll('.story-steps li').forEach(function (li) { li.classList.toggle('is-active', li.getAttribute('data-step') === String(n)); });
    if (n >= 2 && window.nalvoPlay) window.nalvoPlay();
  };

  var fallback = function () {
    // Ohne Bibliotheken: Schritte über IntersectionObserver
    if (story && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (en) {
        en.forEach(function (e) { if (e.isIntersecting) setStep(+e.target.getAttribute('data-step')); });
      }, { rootMargin: '-45% 0px -45% 0px' });
      story.querySelectorAll('.story-steps li').forEach(function (li) { io.observe(li); });
    }
  };
  if (reduce) { fallback(); return; }

  /* Lenis, GSAP und ScrollTrigger erst nach der Prüfung laden: Bei reduzierter Bewegung kommen 0 KB dazu.
     async = false hält die Reihenfolge ein (ScrollTrigger braucht GSAP). */
  var libs = ['vendor/lenis.min.js', 'vendor/gsap.min.js', 'vendor/ScrollTrigger.min.js'], left = libs.length, failed = false;
  libs.forEach(function (src) {
    var el = document.createElement('script');
    el.src = base + src; el.async = false;
    el.onload = el.onerror = function (e) { if (e.type === 'error') failed = true; if (--left === 0) { gsap = window.gsap; ST = window.ScrollTrigger; (failed || !gsap || !ST) ? fallback() : run(); } };
    document.head.appendChild(el);
  });

  function run() {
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
    // Strich und Lücke je eine ganze Länge: sonst setzt sich das Muster aus home.css („2 10“) fort und reißt die Linie mittendrin auf
    gsap.set(route, { strokeDasharray: len + ' ' + len, strokeDashoffset: len });
    gsap.to(route, { strokeDashoffset: 0, ease: 'none', scrollTrigger: { trigger: '[data-plan]', start: 'top 75%', end: 'bottom 60%', scrub: 0.6 } });
    gsap.from('.plan-pins circle', { scale: 0.3, opacity: 0, transformOrigin: '50% 50%', stagger: 0.2, duration: 0.5, ease: 'back.out(1.4)', scrollTrigger: { trigger: '[data-plan]', start: 'top 65%' } });
    gsap.from('.plan-nums text', { opacity: 0, stagger: 0.2, delay: 0.25, duration: 0.4, ease: 'power2.out', scrollTrigger: { trigger: '[data-plan]', start: 'top 65%' } });
    gsap.from('.room', { y: 16, opacity: 0, stagger: 0.12, duration: 0.8, ease: 'power3.out', scrollTrigger: { trigger: '[data-plan]', start: 'top 70%' } });
  }

  /* Bilder: ruhiges Aufdecken von unten, einmalig */
  gsap.utils.toArray('.xp-photo picture, .faq-img, .ln-media').forEach(function (el) {
    gsap.fromTo(el, { clipPath: 'inset(12% 0 0 0)' }, { clipPath: 'inset(0% 0 0 0)', duration: 1.2, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 85%' } });
  });
  /* Unterseiten: Fotos decken sich auf, Seitenkopf zieht beim Wegscrollen zurück, Zeitleiste zeichnet ihre Route */
  gsap.utils.toArray('.lv-media > picture, .crm-stage > picture').forEach(function (el) {
    gsap.fromTo(el, { clipPath: 'inset(12% 0 0 0)' }, { clipPath: 'inset(0% 0 0 0)', duration: 1.2, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 85%' } });
  });
  gsap.utils.toArray('.lv-card').forEach(function (el) {
    gsap.from(el, { y: 32, opacity: 0, duration: 0.9, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 92%' } });
  });
  var shImg = document.querySelector('.sh-photo picture');
  if (shImg) gsap.to(shImg, { yPercent: 8, scale: 1.04, ease: 'none', scrollTrigger: { trigger: '.sh', start: 'top top', end: 'bottom top', scrub: true } });
  var tlRoute = document.querySelector('.tl-route');
  if (tlRoute) {
    gsap.fromTo(tlRoute, { scaleY: 0 }, { scaleY: 1, ease: 'none', scrollTrigger: { trigger: '[data-tl]', start: 'top 70%', end: 'bottom 70%', scrub: 0.6 } });
    gsap.utils.toArray('.tl-pin').forEach(function (pin) {
      gsap.from(pin, { scale: 0.6, opacity: 0, duration: 0.5, ease: 'back.out(1.4)', scrollTrigger: { trigger: pin, start: 'top 72%' } });
    });
  }

  /* Hero-Bild zieht beim Wegscrollen leicht zurück */
  var heroImg = document.querySelector('.hn-media');
  if (heroImg) gsap.to(heroImg, { yPercent: 12, scale: 1.04, ease: 'none', scrollTrigger: { trigger: '.hero-night', start: 'top top', end: 'bottom top', scrub: true } });
  }
})();

/* Rechtsseiten: das Inhaltsverzeichnis zeigt den Abschnitt, der gerade gelesen wird (ohne Bewegung, daher immer aktiv) */
(function () {
  'use strict';
  var toc = document.querySelector('.legal-toc');
  if (!toc || !('IntersectionObserver' in window)) return;
  var links = {};
  toc.querySelectorAll('a[href^="#"]').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
  var heads = Object.keys(links).map(function (id) { return document.getElementById(id); }).filter(Boolean);
  var set = function (id) { Object.keys(links).forEach(function (k) { links[k].classList.toggle('is-current', k === id); }); };
  var io = new IntersectionObserver(function (en) {
    en.forEach(function (e) { if (e.isIntersecting) set(e.target.id); });
  }, { rootMargin: '-15% 0px -70% 0px' });
  heads.forEach(function (h) { io.observe(h); });
})();
