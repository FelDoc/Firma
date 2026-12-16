/* Tessaro – Skripte der Website
   Inhalt: Grundlagen (Jahr, Kopfzeile, Menü, Hell/Dunkel, Einblenden) · Stil-Wähler · Anfrageformular */
(function () {
  'use strict';
  var SCRIPT_SRC = document.currentScript && document.currentScript.src;
  var $ = function (id) { return document.getElementById(id); };
  var root = document.documentElement;
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var y = $('year');
  if (y) y.textContent = String(new Date().getFullYear());

  /* ---------- Zusammenhalten: „E-Mail“, „KI-…“ und „§ 14“ nicht am Bindestrich bzw. nach § umbrechen ----------
     Nur Darstellung: Der Text bleibt gleich, die Stelle bekommt white-space: nowrap (.nowrap in style.css).
     U+2011 scheidet aus, weil Funnel Sans das Zeichen nicht enthält. */
  var keepRe = /(E-Mail(?:-[A-Za-zÄÖÜäöüß]+)?|KI-[A-Za-zÄÖÜäöüß]+|§ \d+[a-z]?)/;
  var mainEl = document.querySelector('main');
  if (mainEl && document.createTreeWalker) {
    var walker = document.createTreeWalker(mainEl, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        var p = n.parentNode;
        if (!p || /^(SCRIPT|STYLE|TEXTAREA|OPTION|TITLE)$/.test(p.nodeName) || (p.classList && p.classList.contains('nowrap'))) return NodeFilter.FILTER_REJECT;
        return keepRe.test(n.nodeValue) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP;
      }
    });
    var hits = [];
    while (walker.nextNode()) hits.push(walker.currentNode);
    hits.forEach(function (n) {
      var frag = document.createDocumentFragment();
      n.nodeValue.split(keepRe).forEach(function (part, i) {
        if (!part) return;
        if (i % 2) { var s = document.createElement('span'); s.className = 'nowrap'; s.textContent = part; frag.appendChild(s); }
        else frag.appendChild(document.createTextNode(part));
      });
      n.parentNode.replaceChild(frag, n);
    });
  }

  /* ---------- Kopfzeile ---------- */
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 8); };
    // Erster Abgleich erst nach dem ersten Bild: scrollY sofort zu lesen erzwingt beim Laden ein Layout (forced reflow)
    requestAnimationFrame(function () { setTimeout(onScroll, 0); });
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- Kopfzeile: Button leise, solange ein anderer Hauptbutton sichtbar ist (ein starker Button pro Bildschirm) ---------- */
  // Hauptbuttons: Hero der Startseite, Abschluss jeder Seite, empfohlenes Paket ([data-primary])
  var headCta = document.querySelector('.header-cta');
  var mainCtas = document.querySelectorAll('.hero-stage .btn-row .btn, .closing .btn, [data-primary]');
  if (headCta && mainCtas.length && 'IntersectionObserver' in window) {
    var visibleCtas = [];
    var ctaObserver = new IntersectionObserver(function (en) {
      en.forEach(function (e) {
        var k = visibleCtas.indexOf(e.target);
        if (e.isIntersecting && k < 0) visibleCtas.push(e.target);
        if (!e.isIntersecting && k > -1) visibleCtas.splice(k, 1);
      });
      headCta.classList.toggle('is-quiet', visibleCtas.length > 0);
    });
    mainCtas.forEach(function (b) { ctaObserver.observe(b); });
  }

  /* ---------- Menü auf dem Handy ---------- */
  var menu = $('mobile-menu'), menuOpen = $('menu-open'), menuClose = $('menu-close');
  if (menu && menuOpen && menuClose) {
    var closeTimer = 0;
    var openMenu = function () {
      clearTimeout(closeTimer);
      menu.classList.remove('is-closing');
      menu.hidden = false;
      menuOpen.setAttribute('aria-expanded', 'true');
      document.body.style.overflow = 'hidden';
      menuClose.focus();
    };
    var closeMenu = function (restoreFocus, instant) {
      if (menu.hidden) return;
      menuOpen.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
      if (restoreFocus !== false) menuOpen.focus();
      // Kurz ausblenden (style.css: .is-closing), dann verbergen; bei reduzierter Bewegung oder Seitenwechsel sofort
      var done = function () { clearTimeout(closeTimer); menu.classList.remove('is-closing'); menu.hidden = true; };
      if (reduceMotion || instant) { done(); return; }
      menu.classList.add('is-closing');
      closeTimer = setTimeout(done, 200);
    };
    menuOpen.addEventListener('click', openMenu);
    menuClose.addEventListener('click', function () { closeMenu(); });
    menu.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('a')) closeMenu(false, true); });
    document.addEventListener('keydown', function (e) {
      if (menu.hidden) return;
      if (e.key === 'Escape') { closeMenu(); return; }
      if (e.key === 'Tab') {
        var f = menu.querySelectorAll('a[href], button:not([disabled])');
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    window.addEventListener('resize', function () { if (!menu.hidden && window.innerWidth > 960) closeMenu(false, true); });
  }

  /* ---------- Hell/Dunkel ---------- */
  var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  var currentTheme = function () {
    var a = root.getAttribute('data-mode');
    if (a === 'dark' || a === 'light') return a;
    return (mq && mq.matches) ? 'dark' : 'light';
  };
  var themeButtons = document.querySelectorAll('[data-mode-toggle]');
  var metaThemes = document.querySelectorAll('meta[name="theme-color"]');
  var syncToggle = function () {
    var dark = currentTheme() === 'dark';
    var text = dark ? 'Helles Design einschalten' : 'Dunkles Design einschalten';
    themeButtons.forEach(function (b) {
      b.setAttribute('aria-pressed', String(dark));
      b.setAttribute('aria-label', text);
      b.title = text;
    });
    metaThemes.forEach(function (m) { m.setAttribute('content', dark ? '#121419' : '#F3F2EF'); });
  };
  themeButtons.forEach(function (b) {
    b.addEventListener('click', function () {
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      // Alle Flächen wechseln im selben Bild: Übergänge kurz aus, sonst blenden manche Farben nach und andere springen
      root.classList.add('mode-switch');
      root.setAttribute('data-mode', next);
      b.setAttribute('data-anim', '');
      requestAnimationFrame(function () { requestAnimationFrame(function () { root.classList.remove('mode-switch'); }); });
      try { localStorage.setItem('tessaro-theme', next); } catch (e) {}
      try { window.name = 'tessaro-theme=' + next; } catch (e) {}
      syncToggle();
    });
  });
  if (mq && mq.addEventListener) mq.addEventListener('change', syncToggle);
  syncToggle();

  /* ---------- Hero erscheint einmal ---------- */
  var start = function () { document.querySelectorAll('[data-enter]').forEach(function (el) { el.classList.add('entered'); }); };
  if (reduceMotion) start();
  else window.requestAnimationFrame(function () { window.requestAnimationFrame(start); });

  /* ---------- Inhaltsverzeichnis (Rechtstexte) und Stil-Leiste (Portfolio): aktueller Abschnitt ---------- */
  // Das Inhaltsverzeichnis kommt zugeklappt; ab 1024 px öffnet es ein Inline-Skript vor dem ersten Zeichnen (kein Layoutsprung).
  var toc = document.querySelector('[data-toc]');
  var spy = function (nav) {
    if (!nav || !('IntersectionObserver' in window)) return;
    var links = Array.prototype.slice.call(nav.querySelectorAll('a[href^="#"]'));
    var targets = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
    var mark = function (id) { links.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === '#' + id); }); };
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) { if (e.isIntersecting) mark(e.target.id); });
    }, { rootMargin: '-20% 0px -70% 0px' });
    targets.forEach(function (t) { if (t) io.observe(t); });
    // Auf dem Handy klappt ein Klick im Inhaltsverzeichnis es wieder zu
    links.forEach(function (a) { a.addEventListener('click', function () { if (toc && nav.closest('[data-toc]') && window.innerWidth < 1024) toc.open = false; }); });
  };
  spy(toc);
  spy(document.querySelector('.style-nav'));

  /* ---------- Stil-Wähler ---------- */
  var picker = $('style-picker');
  if (picker) {
    var STYLES = [
      { id: 'minimal', name: 'Minimal & Clean', fit: 'Beratung, Kanzleien, Praxen', colors: ['#FFFFFF', '#3355FF', '#F1F5F9', '#0F172A'],
        headline: 'Weniger ist mehr.', sub: 'Viel Weißraum und klare Typografie, dazu ein einziger ruhiger Akzent.',
        desc: 'Ruhig aufgebaut, damit Ihre Inhalte und Leistungen im Vordergrund stehen.' },
      { id: 'bold', name: 'Bold & Laut', fit: 'Events, Fitness, Gastro', colors: ['#FF8A3D', '#0F172A', '#0F172A', '#0F172A'],
        headline: 'Laut. Klar. Mutig.', sub: 'Kräftige Farben, große Schrift und harte Kanten für Angebote, die auffallen sollen.',
        desc: 'Starke Kontraste und plakative Typografie, gut für Events und Aktionen.' },
      { id: 'dark', name: 'Dark Tech', fit: 'Software, KI, IT', colors: ['#0B1020', '#22D3EE', '#1E293B', '#E2E8F0'],
        headline: 'Die Zukunft ist dunkel.', sub: 'Dunkler Hintergrund mit leuchtenden Akzenten, wie man es von Software kennt.',
        desc: 'Passt zu Software, KI und IT, wo Besucher dunkle Oberflächen gewohnt sind.' },
      { id: 'editorial', name: 'Editorial', fit: 'Handwerk, Manufakturen', colors: ['#F6F1E9', '#9A3412', '#E7DFD3', '#1C1917'],
        headline: 'Geschichten, schön erzählt.', sub: 'Serifenschrift und warme Papiertöne, gesetzt wie ein Magazin.',
        desc: 'Für Betriebe, die ihre Arbeit in Ruhe und mit Bildern zeigen wollen.' },
      { id: 'playful', name: 'Verspielt', fit: 'Coaches, Apps, Kitas', colors: ['#EEF2FF', '#7C3AED', '#C7D2FE', '#1E1B4B'],
        headline: 'Schön, dass Sie da sind.', sub: 'Weiche Formen, runde Ecken und helle Farben in freundlichem Ton.',
        desc: 'Für Angebote, bei denen der persönliche Kontakt zählt.' },
      { id: 'luxury', name: 'Luxus', fit: 'Immobilien, Hotels, Schmuck', colors: ['#111111', '#C8A96A', '#262320', '#F5F0E6'],
        headline: 'Exklusivität beginnt hier.', sub: 'Schwarz, Gold und elegante Kursivschrift, ruhig gesetzt.',
        desc: 'Zurückhaltend gesetzt, mit Gold als einzigem Akzent.' }
    ];
    var sv = $('sv-preview');
    var info = picker.querySelector('.style-info');
    var chips = picker.querySelectorAll('.style-chip');
    var current = 0;
    // Inhalt eines Stils in eine Vorschau (Original oder Messkopie) schreiben
    var fill = function (svEl, infoEl, s, i) {
      var q = function (box, sel) { return box && box.querySelector(sel); };
      svEl.setAttribute('data-style', s.id);
      q(svEl, '.sv-h').textContent = s.headline;
      q(svEl, '.sv-hero p:not(.sv-h)').textContent = s.sub;
      if (!infoEl) return;
      q(infoEl, '.count').textContent = 'Stil ' + (i + 1) + ' von 6';
      q(infoEl, 'h3').textContent = s.name;
      q(infoEl, '.si-desc').textContent = s.desc;
      q(infoEl, 'dd').textContent = s.fit;
      var sw = q(infoEl, '.swatches').children;
      for (var k = 0; k < sw.length; k++) sw[k].style.backgroundColor = s.colors[k];
    };
    // Höhe für alle sechs Stile reservieren: Beim Wechsel springt nichts darunter (Messung an unsichtbaren Kopien, gleiche Breite)
    var reserve = function () {
      sv.style.minHeight = ''; info.style.minHeight = '';
      var mk = function (el) {
        var c = el.cloneNode(true);
        c.removeAttribute('id'); c.removeAttribute('aria-live');
        Array.prototype.forEach.call(c.querySelectorAll('[id]'), function (n) { n.removeAttribute('id'); });
        c.setAttribute('aria-hidden', 'true');
        c.style.cssText += ';position:absolute;left:0;top:0;visibility:hidden;pointer-events:none;width:' + el.offsetWidth + 'px';
        el.parentNode.appendChild(c);
        return c;
      };
      var svC = mk(sv), infoC = mk(info), hs = 0, hi = 0;
      infoC.style.position = 'absolute';
      STYLES.forEach(function (s, i) {
        fill(svC, infoC, s, i);
        hs = Math.max(hs, Math.ceil(svC.getBoundingClientRect().height)); hi = Math.max(hi, Math.ceil(infoC.getBoundingClientRect().height));
      });
      svC.remove(); infoC.remove();
      sv.style.minHeight = hs + 'px';
      // Ab 1280 px steht die Beschreibung daneben (sticky): dort keine Mindesthöhe nötig
      if (window.innerWidth < 1280) info.style.minHeight = hi + 'px';
    };
    var lastW = 0, rTimer = 0;
    var reserveIfWider = function () {
      var w = picker.offsetWidth;
      if (w === lastW) return;
      lastW = w; reserve();
    };
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(reserveIfWider); else reserveIfWider();
    window.addEventListener('resize', function () { clearTimeout(rTimer); rTimer = setTimeout(reserveIfWider, 120); });

    var set = function (i, focus) {
      if (i === current) { if (focus) chips[i].focus(); return; }
      // Weiche Überblendung: Abzug des alten Stils liegt darüber und blendet aus (nur opacity, style.css .sv-ghost)
      if (!reduceMotion) {
        Array.prototype.forEach.call(sv.parentNode.querySelectorAll('.sv-ghost'), function (g) { g.remove(); });
        var ghost = sv.cloneNode(true);
        ghost.removeAttribute('id');
        Array.prototype.forEach.call(ghost.querySelectorAll('[id]'), function (n) { n.removeAttribute('id'); });
        ghost.setAttribute('aria-hidden', 'true');
        ghost.classList.remove('is-swapped');
        ghost.classList.add('sv-ghost');
        ghost.style.top = sv.offsetTop + 'px';
        ghost.style.width = sv.offsetWidth + 'px';
        ghost.style.height = sv.offsetHeight + 'px';
        var drop = function () { if (ghost.parentNode) ghost.remove(); };
        ghost.addEventListener('animationend', drop);
        setTimeout(drop, 800);
        sv.parentNode.appendChild(ghost);
        sv.classList.remove('is-swapped'); info.classList.remove('is-swapped');
        void info.offsetWidth;
        sv.classList.add('is-swapped'); info.classList.add('is-swapped');
      }
      current = i;
      fill(sv, info, STYLES[i], i);
      chips.forEach(function (c, j) {
        c.setAttribute('aria-pressed', String(i === j));
        if (i === j && focus) c.focus();
      });
    };
    chips.forEach(function (c, i) {
      c.addEventListener('click', function () { set(i); });
      c.addEventListener('keydown', function (e) {
        var n = null;
        if (e.key === 'ArrowRight' || e.key === 'ArrowDown') n = (i + 1) % chips.length;
        if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') n = (i - 1 + chips.length) % chips.length;
        if (n !== null) { e.preventDefault(); set(n, true); }
      });
    });
  }

  /* ---------- Leistungen auf dem Handy: Steine zeigen, welche Karte gerade im Blick ist ---------- */
  var svcRow = document.querySelector('.svc-cards'), svcDots = document.querySelector('.svc-dots');
  if (svcRow && svcDots) {
    var dots = svcDots.children, cards = svcRow.children, dotsRaf = 0;
    var markDot = function () {
      dotsRaf = 0;
      var max = svcRow.scrollWidth - svcRow.clientWidth;
      if (max <= 0) return;
      // Anteil des Weges auf die Kartenzahl abbilden: auch die letzte Karte wird erreicht, obwohl sie nie ganz links steht
      var k = Math.round(svcRow.scrollLeft / max * (cards.length - 1));
      for (var d = 0; d < dots.length; d++) dots[d].classList.toggle('is-on', d === k);
    };
    svcRow.addEventListener('scroll', function () { if (!dotsRaf) dotsRaf = requestAnimationFrame(markDot); }, { passive: true });
  }

  /* ---------- Anfrageformular ---------- */
  var form = $('contact-form');
  if (form) {
    var loadedAt = Date.now();
    var ts = $('c-ts');
    if (ts) ts.value = String(loadedAt);
    var msg = $('c-msg');
    var btn = $('c-submit');
    var setMsg = function (text, kind) { msg.textContent = text; msg.className = 'form-msg' + (kind ? ' ' + kind : ''); };
    var fieldError = function (el, text) {
      var err = $(el.id + '-error');
      if (text) { el.setAttribute('aria-invalid', 'true'); if (err) { err.textContent = text; err.hidden = false; } }
      else { el.removeAttribute('aria-invalid'); if (err) { err.textContent = ''; err.hidden = true; } }
    };
    ['c-name', 'c-company', 'c-email', 'c-message', 'c-business', 'c-consent'].forEach(function (id) {
      var el = $(id);
      el.addEventListener(el.type === 'checkbox' ? 'change' : 'input', function () { fieldError(el, ''); });
    });

    // Paket aus der Adresse übernehmen, z. B. kontakt/?paket=business
    var m = /[?&]paket=([a-z]+)/.exec(window.location.search);
    if (m) {
      var map = { start: 'Start', business: 'Business', premium: 'Premium' };
      if (Object.prototype.hasOwnProperty.call(map, m[1])) $('c-package').value = map[m[1]];
    }
    // Rückmeldung nach Versand ohne JavaScript (kontakt.php leitet hierher zurück)
    if (/[?&]gesendet=1/.test(window.location.search)) showSuccess();
    if (/[?&]fehler=1/.test(window.location.search)) setMsg('Die Anfrage konnte nicht gesendet werden. Bitte schreiben Sie mir direkt eine E-Mail.', 'error');

    function showSuccess() {
      var box = $('contact-success');
      form.hidden = true;
      box.hidden = false;
      // Fokus ohne Sprung, dann ruhig so scrollen, dass die Meldung unter der Kopfzeile steht (scroll-padding-top)
      box.focus({ preventScroll: true });
      var panel = box.closest ? (box.closest('.form-panel') || box) : box;
      if (panel.scrollIntoView) panel.scrollIntoView({ block: 'start', behavior: reduceMotion ? 'auto' : 'smooth' });
    }

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var name = $('c-name'), company = $('c-company'), email = $('c-email'), text = $('c-message'), business = $('c-business'), consent = $('c-consent');
      var bad = null;
      if (name.value.trim().length < 2) { fieldError(name, 'Bitte geben Sie Ihren Namen an (mindestens 2 Zeichen).'); bad = bad || name; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) { fieldError(email, 'Bitte geben Sie eine vollständige E-Mail-Adresse an, zum Beispiel name@firma.de.'); bad = bad || email; }
      if (text.value.trim().length < 10) { fieldError(text, 'Bitte beschreiben Sie Ihr Projekt in ein paar Worten (mindestens 10 Zeichen).'); bad = bad || text; }
      if (!business.checked) { fieldError(business, 'Mein Angebot richtet sich nur an Unternehmer. Bitte bestätigen Sie, dass Sie als Unternehmer anfragen.'); bad = bad || business; }
      if (!consent.checked) { fieldError(consent, 'Bitte setzen Sie das Häkchen bei den Datenschutzhinweisen.'); bad = bad || consent; }
      if (bad) { setMsg('Bitte prüfen Sie die markierten Angaben.', 'error'); bad.focus(); return; }

      btn.disabled = true; btn.setAttribute('aria-busy', 'true');
      setMsg('Anfrage wird gesendet …', '');
      var data = new FormData(form);
      // Spamschutz verlangt mind. 3 s zwischen Laden und Absenden: bei schnellem Ausfüllen still abwarten statt Fehler zu zeigen
      var wait = Math.max(0, 3200 - (Date.now() - loadedAt));
      new Promise(function (res) { setTimeout(res, wait); })
        .then(function () {
          data.set('elapsed', String(Date.now() - loadedAt));
          return fetch(form.getAttribute('action'), { method: 'POST', body: data, headers: { Accept: 'application/json' } });
        })
        .then(function (r) { return r.json().catch(function () { return null; }); })
        .then(function (j) {
          if (j && j.ok) { setMsg('', ''); showSuccess(); }
          else setMsg((j && j.message) || 'Die Anfrage konnte nicht gesendet werden. Bitte versuchen Sie es erneut oder schreiben Sie mir eine E-Mail.', 'error');
        })
        .catch(function () { setMsg('Keine Verbindung zum Server. Bitte versuchen Sie es erneut oder schreiben Sie mir eine E-Mail.', 'error'); })
        .then(function () { btn.disabled = false; btn.setAttribute('aria-busy', 'false'); });
    });
  }
  /* ---------- Eigene Besucherstatistik (ohne Cookies, ohne IP, ohne Kennung) ---------- */
  // Zählt einen Seitenaufruf über stats/hit.php. Nicht in der App, nicht in der Vorschau, nicht bei
  // "Do Not Track" bzw. Global Privacy Control und nicht, wenn die Statistik auf der Seite "Cookies und Speicher" abgeschaltet wurde.
  var STATS_OFF = 'tessaro-stats-off';
  var privacySignal = navigator.doNotTrack === '1' || window.doNotTrack === '1' || navigator.globalPrivacyControl === true;
  var statsOff = function () { try { return localStorage.getItem(STATS_OFF) === '1'; } catch (e) { return false; } };
  (function () {
    try {
      if (!SCRIPT_SRC || !/^https?:$/.test(location.protocol) || window.Capacitor || privacySignal || statsOff()) return;
      var meta = document.querySelector('meta[name="stats"]');
      if (meta && meta.getAttribute('content') === 'off') return;
      var base = new URL('../', SCRIPT_SRC);
      if (base.origin !== location.origin) return;
      var p = location.pathname.indexOf(base.pathname) === 0 ? location.pathname.slice(base.pathname.length) : '';
      p = p.replace(/index\.html$/, '').replace(/\/$/, '');
      var ref = '';
      try { if (document.referrer) { var r = new URL(document.referrer); if (r.host !== location.host) ref = r.hostname; } } catch (e) {}
      var body = JSON.stringify({ p: p, r: ref });
      var url = new URL('stats/hit.php', base).href;
      if (navigator.sendBeacon) navigator.sendBeacon(url, new Blob([body], { type: 'application/json' }));
      else fetch(url, { method: 'POST', body: body, keepalive: true, headers: { 'Content-Type': 'application/json' } }).catch(function () {});
    } catch (e) {}
  })();
  // Schalter auf der Seite "Cookies und Speicher"
  var statsBtn = $('stats-toggle');
  if (statsBtn) {
    var statsMsg = $('stats-status');
    var showStats = function () {
      var off = statsOff();
      statsBtn.textContent = off ? 'Statistik wieder einschalten' : 'Statistik für diesen Browser abschalten';
      statsMsg.textContent = privacySignal
        ? 'Ihr Browser sendet ein Datenschutz-Signal („Do Not Track“ oder „Global Privacy Control“). Ihre Aufrufe werden deshalb nicht gezählt.'
        : (off ? 'Abgeschaltet: Aufrufe aus diesem Browser werden nicht gezählt.' : 'Eingeschaltet: Aufrufe aus diesem Browser werden anonym mitgezählt.');
    };
    statsBtn.addEventListener('click', function () {
      try { if (statsOff()) localStorage.removeItem(STATS_OFF); else localStorage.setItem(STATS_OFF, '1'); } catch (e) {}
      showStats();
    });
    showStats();
  }
  /* ---------- App: Offline-Speicher und Installation ---------- */
  if ('serviceWorker' in navigator && SCRIPT_SRC && /^https?:$/.test(location.protocol) && !window.Capacitor) {
    window.addEventListener('load', function () {
      try { navigator.serviceWorker.register(new URL('../sw.js', SCRIPT_SRC).href).catch(function () {}); } catch (e) {}
    });
  }
  var installBtn = $('install-btn');
  var installStatus = $('install-status');
  var deferredPrompt = null;
  var isStandalone = function () {
    return (window.matchMedia && window.matchMedia('(display-mode: standalone)').matches) || window.navigator.standalone === true;
  };
  var isIOS = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var showInstallState = function () {
    if (!installStatus) return;
    if (isStandalone()) {
      if (installBtn) installBtn.hidden = true;
      installStatus.textContent = 'Sie nutzen die App bereits. Sie finden sie auf Ihrem Home-Bildschirm.';
    } else if (deferredPrompt) {
      installBtn.hidden = false;
      installStatus.textContent = '';
    } else if (isIOS) {
      installStatus.textContent = 'Auf dem iPhone installieren Sie die App über Safari: Teilen und dann „Zum Home-Bildschirm“. Die Schritte stehen unten.';
    } else {
      installStatus.textContent = 'Erscheint kein Button, nutzen Sie das Browser-Menü. Die Schritte stehen unten.';
    }
  };
  window.addEventListener('beforeinstallprompt', function (e) {
    e.preventDefault();
    deferredPrompt = e;
    showInstallState();
  });
  window.addEventListener('appinstalled', function () {
    deferredPrompt = null;
    if (installBtn) installBtn.hidden = true;
    if (installStatus) installStatus.textContent = 'Installiert. Die App liegt jetzt auf Ihrem Home-Bildschirm.';
  });
  if (installBtn) {
    installBtn.addEventListener('click', function () {
      if (!deferredPrompt) return;
      deferredPrompt.prompt();
      deferredPrompt.userChoice.then(function (choice) {
        if (choice && choice.outcome === 'accepted') {
          installBtn.hidden = true;
          installStatus.textContent = 'Wird installiert …';
        }
        deferredPrompt = null;
      }).catch(function () {});
    });
  }
  showInstallState();
})();
