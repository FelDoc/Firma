/* Ruftakt – Skripte der Website
   Inhalt: Grundlagen (Jahr, Kopfzeile, Menü, Hell/Dunkel, Einblenden) · Sprechtest · Terminbuchung
   Die Terminbuchung spricht mit api/slots.php und api/book.php (Einstellungen in assets/config.js). */
(function () {
  'use strict';
  var SCRIPT_SRC = document.currentScript && document.currentScript.src;
  var $ = function (id) { return document.getElementById(id); };
  var root = document.documentElement;
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Jahr im Fußbereich ---------- */
  var y = $('year');
  if (y) y.textContent = String(new Date().getFullYear());

  /* ---------- Kopfzeile: Linie beim Scrollen ---------- */
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 8); };
    // Erster Abgleich erst nach dem ersten Bild: scrollY sofort zu lesen erzwingt beim Laden ein Layout (forced reflow)
    requestAnimationFrame(function () { setTimeout(onScroll, 0); });
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- Kopfzeile: Button leise, solange der Hauptbutton im Hero sichtbar ist (ein starker Button pro Bildschirm) ---------- */
  var headCta = document.querySelector('.header-cta');
  var mainCtas = document.querySelectorAll('.hero-night .btn-row .btn, .closing-night .btn, [data-primary-action]');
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
  var menu = $('mobile-menu');
  var menuOpen = $('menu-open');
  var menuClose = $('menu-close');
  if (menu && menuOpen && menuClose) {
    var openMenu = function () {
      clearTimeout(closeTimer);
      menu.classList.remove('is-closing');
      menu.hidden = false;
      menuOpen.setAttribute('aria-expanded', 'true');
      document.body.style.overflow = 'hidden';
      menuClose.focus();
    };
    var closeTimer = 0;
    var closeMenu = function (restoreFocus) {
      menuOpen.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
      if (restoreFocus !== false) menuOpen.focus();
      // Kurz ausblenden (180 ms, style.css .is-closing), dann verbergen; bei reduzierter Bewegung sofort
      var done = function () { clearTimeout(closeTimer); menu.classList.remove('is-closing'); menu.hidden = true; };
      if (reduceMotion || menu.hidden) { done(); return; }
      menu.classList.add('is-closing');
      closeTimer = setTimeout(done, 200);
    };
    menuOpen.addEventListener('click', openMenu);
    menuClose.addEventListener('click', function () { closeMenu(); });
    menu.addEventListener('click', function (e) {
      if (e.target.closest && e.target.closest('a')) closeMenu(false);
    });
    document.addEventListener('keydown', function (e) {
      if (menu.hidden || menu.classList.contains('is-closing')) return;
      if (e.key === 'Escape') { closeMenu(); return; }
      if (e.key === 'Tab') {
        var f = menu.querySelectorAll('a[href], button:not([disabled])');
        if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    window.addEventListener('resize', function () { if (!menu.hidden && window.innerWidth > 960) closeMenu(false); });
  }

  /* ---------- Hell/Dunkel-Schalter ---------- */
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
    // Browserleiste folgt der Wahl: beide Metas (hell/dunkel) bekommen die gewählte Farbe
    metaThemes.forEach(function (m) { m.setAttribute('content', dark ? '#0B1A29' : '#F4F5F1'); });
  };
  /* Wechsel ruhig überblenden: View Transition (320 ms, style.css .theme-vt). Die Startseite wartet dabei kurz auf das Abendfoto
     des Heros (lädt erst im Dunkelmodus), damit beim ersten Wechsel keine leere Fläche aufblitzt. Ohne View Transitions
     springen alle Farben gleichzeitig um (Übergänge für einen Moment aus), statt einzeln nachzuziehen. */
  var applyTheme = function (next) {
    root.setAttribute('data-mode', next);
    try { localStorage.setItem('nalvo-theme', next); } catch (e) {}
    try { window.name = 'nalvo-theme=' + next; } catch (e) {}
    syncToggle();
  };
  var waitHeroImage = function () {
    var img = document.querySelector('.hn-nightimg img');
    if (!img || root.getAttribute('data-mode') !== 'dark' || (img.complete && img.naturalWidth)) return Promise.resolve();
    return Promise.race([
      (img.decode ? img.decode() : new Promise(function (r) { img.addEventListener('load', r, { once: true }); })).catch(function () {}),
      new Promise(function (r) { setTimeout(r, 700); })
    ]);
  };
  themeButtons.forEach(function (b) {
    b.addEventListener('click', function () {
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      // Symbol dreht sich im neuen Zustand ein (in der Überblendung also schon sichtbar, nicht im eingefrorenen alten Bild)
      var turn = function () { if (reduceMotion) return; b.classList.remove('is-turning'); void b.offsetWidth; b.classList.add('is-turning'); };
      if (!reduceMotion && document.startViewTransition) {
        root.classList.add('theme-vt');
        var vt = document.startViewTransition(function () { applyTheme(next); turn(); return waitHeroImage(); });
        vt.finished.then(function () { root.classList.remove('theme-vt'); }, function () { root.classList.remove('theme-vt'); });
        return;
      }
      root.classList.add('theme-switching');
      applyTheme(next);
      turn();
      requestAnimationFrame(function () { requestAnimationFrame(function () { root.classList.remove('theme-switching'); }); });
    });
    b.addEventListener('animationend', function () { b.classList.remove('is-turning'); });
  });
  if (mq && mq.addEventListener) mq.addEventListener('change', syncToggle);
  syncToggle();

  /* ---------- Hero erscheint einmal, Gespräch läuft nacheinander ab ---------- */
  var start = function () {
    document.querySelectorAll('[data-enter]').forEach(function (el) { el.classList.add('entered'); });
    // Gespräch im App-Fenster erst abspielen, wenn es zu sehen ist (auf dem Handy liegt es unter dem ersten Bildschirm)
    /* Gesprächsdauer zählt hoch, solange die Seite sichtbar ist (höchstens 3 Minuten) */
    var runTimer = function (root) {
      var t = root.querySelector('[data-timer]');
      if (!t) return;
      var s = 0;
      var fmt = function (n) { return (n < 10 ? '0' : '') + n; };
      window.setInterval(function () {
        if (document.hidden) return;
        s += 1; t.textContent = fmt(Math.floor(s / 60)) + ':' + fmt(s % 60);
      }, 1000);
    };
    var app = document.querySelector('[data-play]');
    if (!app) return;
    // In der angehefteten Erzählung (ab 1024 px) startet motion.js das Gespräch bei Schritt 2
    if (!reduceMotion && app.closest('[data-story]') && window.matchMedia('(min-width: 1024px)').matches) {
      window.nalvoPlay = function () { if (!app.classList.contains('play')) { app.classList.add('play'); runTimer(app); } };
      return;
    }
    if (reduceMotion || !('IntersectionObserver' in window)) { app.classList.add('play'); var tt = app.querySelector('[data-timer]'); if (tt) tt.textContent = '01:12'; return; }
    var io = new IntersectionObserver(function (en) {
      if (en[0].isIntersecting) { app.classList.add('play'); io.disconnect(); runTimer(app); }
    }, { threshold: 0.35 });
    io.observe(app);
  };
  if (reduceMotion) start();
  else window.requestAnimationFrame(function () { window.requestAnimationFrame(start); });

  /* ---------- Sprechtest ---------- */
  var speechText = $('speech-text');
  if (speechText) {
    var synth = ('speechSynthesis' in window) ? window.speechSynthesis : null;
    var speechMsg = $('speech-msg');
    var voiceSelect = $('voice-select');
    var speechBox = $('speech-box');
    var deVoices = [];

    var setSpeaking = function (on) { if (speechBox) speechBox.classList.toggle('speaking', !!on); };

    var voiceScore = function (v) {
      var n = (v.name || '').toLowerCase();
      var s = 0;
      if (/natural|neural|online/.test(n)) s += 50;
      if (/premium|enhanced|verbessert/.test(n)) s += 40;
      if (/siri/.test(n)) s += 30;
      if (/google/.test(n)) s += 25;
      if (!v.localService) s += 4;
      if ((v.lang || '').toLowerCase().replace('_', '-') === 'de-de') s += 3;
      if (/espeak|compact|robot/.test(n)) s -= 40;
      return s;
    };

    var loadVoices = function () {
      if (!synth || !synth.getVoices) return;
      var all = synth.getVoices() || [];
      deVoices = all.filter(function (v) { return v.lang && v.lang.toLowerCase().indexOf('de') === 0; })
        .sort(function (a, b) { return voiceScore(b) - voiceScore(a); });
      var current = voiceSelect.value;
      voiceSelect.textContent = '';
      if (!deVoices.length) {
        var o0 = document.createElement('option');
        o0.value = '';
        o0.textContent = 'Standardstimme des Browsers';
        voiceSelect.appendChild(o0);
        return;
      }
      deVoices.forEach(function (v, i) {
        var o = document.createElement('option');
        o.value = v.name;
        o.textContent = v.name + (i === 0 ? ' (empfohlen)' : '');
        voiceSelect.appendChild(o);
      });
      if (current && deVoices.some(function (v) { return v.name === current; })) voiceSelect.value = current;
    };

    if (synth) {
      loadVoices();
      if (synth.addEventListener) synth.addEventListener('voiceschanged', loadVoices);
      else synth.onvoiceschanged = loadVoices;
    } else {
      speechMsg.textContent = 'Dieser Browser unterstützt die Vorlesefunktion nicht. Versuchen Sie es mit Chrome, Edge oder Safari.';
    }

    var sentences = function (text) {
      // Nur an Satzzeichen mit folgendem Leerraum teilen: „17:30 Uhr“ bleibt ein Stück (keine Pause mitten in der Uhrzeit)
      var parts = text.replace(/([.!?;:])\s+/g, '$1\n').split('\n');
      return parts.map(function (p) { return p.trim(); }).filter(Boolean);
    };

    var speak = function () {
      var text = speechText.value.trim();
      if (!text) { speechMsg.textContent = 'Bitte geben Sie zuerst einen Text ein.'; speechText.focus(); return; }
      if (!synth) { speechMsg.textContent = 'Dieser Browser kann nicht vorlesen.'; return; }
      try {
        synth.cancel();
        if (!deVoices.length) loadVoices();
        var voice = deVoices.find(function (v) { return v.name === voiceSelect.value; }) || deVoices[0] || null;
        var parts = sentences(text);
        parts.forEach(function (p, i) {
          var u = new SpeechSynthesisUtterance(p);
          u.lang = voice ? voice.lang : 'de-DE';
          if (voice) u.voice = voice;
          u.rate = 0.93;
          u.pitch = 1.04;
          u.volume = 1;
          if (i === 0) u.onstart = function () { setSpeaking(true); };
          if (i === parts.length - 1) u.onend = function () { speechMsg.textContent = ''; setSpeaking(false); };
          u.onerror = function (ev) {
            setSpeaking(false);
            if (ev && (ev.error === 'interrupted' || ev.error === 'canceled')) return;
            speechMsg.textContent = 'Die Vorlesefunktion ist gerade nicht verfügbar.';
          };
          synth.speak(u);
        });
        speechMsg.textContent = 'Wird vorgelesen mit: ' + (voice ? voice.name : 'Standardstimme');
      } catch (e) {
        setSpeaking(false);
        speechMsg.textContent = 'Die Vorlesefunktion ist gerade nicht verfügbar.';
      }
    };

    $('speak-btn').addEventListener('click', speak);
    $('stop-btn').addEventListener('click', function () {
      if (synth) synth.cancel();
      setSpeaking(false);
      speechMsg.textContent = '';
    });
    document.querySelectorAll('.chip[data-text]').forEach(function (c) {
      c.addEventListener('click', function () {
        speechText.value = c.getAttribute('data-text');
        speak();
      });
    });
    window.addEventListener('pagehide', function () { if (synth) synth.cancel(); });
  }

  /* ---------- Terminbuchung ---------- */
  var app = $('booking-app');
  if (app) {
    var cfg = window.NALVO_CONFIG || {};
    var API = cfg.apiBase || '../api/';
    document.querySelectorAll('[data-contact-mail]').forEach(function (el) {
      if (!cfg.contactEmail) return;
      el.textContent = cfg.contactEmail;
      if (el.tagName === 'A') el.href = 'mailto:' + cfg.contactEmail;
    });

    var DAY = ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'];
    var DAYL = ['Sonntag', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag'];
    var MONL = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'];
    var MON = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez'];
    var DEFAULT_TIMES = ['09:00', '10:00', '11:00', '13:00', '14:00', '15:00', '16:00'];
    var st = { days: [], day: null, selected: null, label: '', demo: !!cfg.demo, loadedAt: Date.now(), busy: false, loaded: false };
    var reduceMotion = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    var pickBar = $('pick-bar'), formInView = false;
    var form = $('booking-form');
    var submitBtn = $('b-submit');
    var slotsEl = $('slots');

    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var isoDate = function (d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); };
    var dateLabel = function (iso) {
      var p = iso.split('-');
      var d = new Date(+p[0], +p[1] - 1, +p[2]);
      return DAY[d.getDay()] + ', ' + d.getDate() + '. ' + MON[d.getMonth()];
    };
    var dateLong = function (iso) {
      var p = iso.split('-');
      var d = new Date(+p[0], +p[1] - 1, +p[2]);
      return DAYL[d.getDay()] + ', ' + d.getDate() + '. ' + MONL[d.getMonth()];
    };
    var setMsg = function (text, kind) {
      var m = $('b-msg');
      m.textContent = text;
      m.className = 'form-msg' + (kind ? ' ' + kind : '');
    };
    var fieldError = function (input, text) {
      var err = $(input.id + '-error');
      if (text) {
        input.setAttribute('aria-invalid', 'true');
        if (err) { err.textContent = text; err.hidden = false; }
      } else {
        input.removeAttribute('aria-invalid');
        if (err) { err.textContent = ''; err.hidden = true; }
      }
    };
    var note = function (text) {
      slotsEl.textContent = '';
      var p = document.createElement('p');
      p.className = 'note';
      p.textContent = text;
      slotsEl.appendChild(p);
    };

    // Beispieldaten nur für die Vorschau ohne Server
    var DEMO_BLOCKED = ['2026-12-24', '2026-12-25', '2026-12-26', '2026-12-31', '2027-01-01', '2027-01-06'];
    var demoDays = function () {
      var out = [];
      var d = new Date();
      d.setHours(0, 0, 0, 0);
      while (out.length < 8) {
        d.setDate(d.getDate() + 1);
        var w = d.getDay();
        if (w === 0 || w === 6) continue;
        var date = isoDate(d);
        // Gesperrte Tage wie in api/config.php (Feiertage, Betriebsruhe)
        if (DEMO_BLOCKED.indexOf(date) > -1) continue;
        var n = out.length;
        out.push({ date: date, slots: DEFAULT_TIMES.map(function (t, j) {
          return { time: t, key: date + '_' + t, status: ((n * 3 + j) % 5 === 1) ? 'booked' : 'free' };
        }) });
      }
      return out;
    };

    var findSlot = function (key) {
      for (var i = 0; i < st.days.length; i++) {
        for (var j = 0; j < st.days[i].slots.length; j++) {
          if (st.days[i].slots[j].key === key) return st.days[i].slots[j];
        }
      }
      return null;
    };

    var updateSummary = function () {
      var s = $('b-summary');
      s.textContent = st.selected ? 'Gewählt: ' + st.label : 'Noch kein Termin gewählt.';
      s.classList.toggle('set', !!st.selected);
      s.classList.remove('is-error');
      submitBtn.disabled = st.busy;
      submitBtn.setAttribute('aria-busy', st.busy ? 'true' : 'false');
      updatePickBar();
    };
    // Handy: Nach der Wahl einer Uhrzeit liegt das Formular weit unten; eine Leiste führt dorthin
    var updatePickBar = function () {
      if (!pickBar) return;
      var show = !!st.selected && !formInView && !form.hidden;
      pickBar.hidden = !show;
      document.body.classList.toggle('has-pick-bar', show);
      if (show) $('pick-label').textContent = st.label;
    };
    if (pickBar && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { formInView = en[0].isIntersecting; updatePickBar(); }, { threshold: 0.15 }).observe(form);
    }
    if (pickBar) {
      $('pick-go').addEventListener('click', function (e) {
        e.preventDefault();
        form.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
        setTimeout(function () { $('b-name').focus({ preventScroll: true }); }, reduceMotion ? 0 : 450);
      });
    }

    var freeCount = function (day) { return day.slots.filter(function (s) { return s.status === 'free'; }).length; };

    // Erst den Tag wählen, dann die Uhrzeit (statt alle Termine auf einmal).
    // Tagesleiste und Uhrzeiten werden nur neu aufgebaut, wenn sich ihr Inhalt ändert; sonst wechselt nur aria-pressed,
    // damit die Auswahl weich übergeht (CSS-Übergänge) statt mit neuen Knöpfen hart umzuspringen.
    var render = function (focusKey, focusDay) {
      var days = st.days.filter(function (day) { return day.slots.some(function (s) { return s.status !== 'past'; }); });
      if (!days.length) { note('Zurzeit sind keine Termine frei. Bitte schreiben Sie eine E-\u2060Mail oder rufen Sie an.'); return; }
      var cur = days.filter(function (d) { return d.date === st.day; })[0];
      if (!cur && st.selected) cur = days.filter(function (d) { return st.selected.indexOf(d.date) === 0; })[0];
      if (!cur) cur = days.filter(function (d) { return freeCount(d) > 0; })[0] || days[0];
      st.day = cur.date;

      var barSig = days.map(function (d) { return d.date + ':' + freeCount(d); }).join('|');
      var bar = slotsEl.querySelector('.daybar');
      if (!bar || bar.getAttribute('data-sig') !== barSig) {
        slotsEl.textContent = '';
        bar = document.createElement('div');
        bar.className = 'daybar';
        bar.setAttribute('role', 'group');
        bar.setAttribute('aria-label', 'Tag wählen');
        bar.setAttribute('data-sig', barSig);
        days.forEach(function (day) {
          var n = freeCount(day);
          var b = document.createElement('button');
          b.type = 'button';
          b.className = 'daybtn';
          b.setAttribute('data-day', day.date);
          b.disabled = !n;
          var p = dateLabel(day.date).split(', ');
          var w = document.createElement('b'); w.textContent = p[0];
          var d = document.createElement('span'); d.textContent = p[1];
          var c = document.createElement('small'); c.textContent = n ? (n === 1 ? '1 frei' : n + ' frei') : 'ausgebucht';
          b.appendChild(w); b.appendChild(d); b.appendChild(c);
          b.setAttribute('title', dateLong(day.date));
          b.addEventListener('click', function () { if (st.day === day.date) return; st.day = day.date; render(null, day.date); });
          bar.appendChild(b);
        });
        slotsEl.appendChild(bar);
      }
      bar.querySelectorAll('.daybtn').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-day') === st.day)); });

      var open = cur.slots.filter(function (s) { return s.status !== 'past'; });
      var boxSig = cur.date + '|' + open.map(function (s) { return s.key + ':' + s.status; }).join(',');
      var box = slotsEl.querySelector('.day');
      if (!box || box.getAttribute('data-sig') !== boxSig) {
        var dayChanged = !!box && box.getAttribute('data-date') !== cur.date;
        if (box) box.remove();
        box = document.createElement('div');
        box.className = 'day' + (dayChanged ? ' day-in' : '');
        box.setAttribute('role', 'group');
        box.setAttribute('data-sig', boxSig);
        box.setAttribute('data-date', cur.date);
        var h = document.createElement('h3');
        h.textContent = dateLong(cur.date);
        h.id = 'day-' + cur.date;
        box.setAttribute('aria-labelledby', h.id);
        box.appendChild(h);
        var row = document.createElement('div');
        row.className = 'times';
        open.forEach(function (s, i) {
          var b = document.createElement('button');
          var free = s.status === 'free';
          b.type = 'button';
          b.className = 'slot';
          b.style.setProperty('--i', i);
          b.textContent = s.time;
          b.setAttribute('data-key', s.key);
          b.disabled = !free;
          b.setAttribute('aria-label', dateLabel(cur.date) + ', ' + s.time + ' Uhr, ' + (free ? 'frei' : 'belegt'));
          if (!free) b.title = 'Bereits belegt';
          b.addEventListener('click', function () {
            st.selected = s.key;
            st.label = dateLabel(cur.date) + ', ' + s.time + '\u00a0Uhr';
            setMsg('', '');
            render(s.key);
            updateSummary();
          });
          row.appendChild(b);
        });
        box.appendChild(row);
        slotsEl.appendChild(box);
      }
      box.querySelectorAll('.slot').forEach(function (b) { b.setAttribute('aria-pressed', String(st.selected === b.getAttribute('data-key'))); });
      var again = focusKey ? slotsEl.querySelector('[data-key="' + CSS.escape(focusKey) + '"]') : (focusDay ? slotsEl.querySelector('[data-day="' + CSS.escape(focusDay) + '"]') : null);
      if (again && document.activeElement !== again) again.focus();
    };

    form.addEventListener('animationend', function (e) { if (e.target === form) form.classList.remove('swap-in'); });
    // Bestätigung statt kleiner Textzeile: Formular wird durch eine Karte ersetzt
    var showDone = function (label, email, demo) {
      form.hidden = true;
      var done = $('b-done');
      $('b-done-title').textContent = demo ? 'Vorschau: So sieht die Bestätigung aus' : 'Ihr Termin ist gebucht';
      $('b-done-when').textContent = label + ' · 45 Minuten';
      // E-\u2060Mail: Wortverbinder nach dem Bindestrich, damit „E-“ nicht allein am Zeilenende steht
      $('b-done-text').textContent = demo
        ? 'Im Vorschau-Modus wurde nichts gespeichert und keine E-\u2060Mail verschickt. Auf der echten Website kommt die Bestätigung mit Kalendereintrag an ' + email + '.'
        : 'Die Bestätigung mit Kalendereintrag kommt per E-\u2060Mail an ' + email + '.';
      done.hidden = false;
      done.focus();
      updatePickBar();
    };
    $('b-again').addEventListener('click', function () {
      $('b-done').hidden = true;
      form.hidden = false;
      if (!reduceMotion) { form.classList.remove('swap-in'); void form.offsetWidth; form.classList.add('swap-in'); }
      setMsg('', '');
      var first = slotsEl.querySelector('.daybtn[aria-pressed="true"]') || slotsEl.querySelector('.daybtn');
      if (first) first.focus();
    });

    var fillTopics = function (topics) {
      if (!Array.isArray(topics) || !topics.length) return;
      var sel = $('b-topic');
      var cur = sel.value;
      sel.textContent = '';
      topics.forEach(function (t) {
        var o = document.createElement('option');
        o.textContent = String(t);
        sel.appendChild(o);
      });
      if (topics.indexOf(cur) >= 0) sel.value = cur;
    };

    var afterLoad = function () {
      st.loaded = true;
      if (st.selected) {
        var s = findSlot(st.selected);
        if (!s || s.status !== 'free') {
          st.selected = null;
          setMsg('Ihr gewählter Termin ist inzwischen vergeben. Bitte wählen Sie einen anderen.', 'error');
        }
      }
      render();
      updateSummary();
    };

    var load = function () {
      if (st.demo) {
        if (!st.days.length) st.days = demoDays();
        $('demo-note').hidden = false;
        afterLoad();
        return Promise.resolve();
      }
      return fetch(API + 'slots.php', { cache: 'no-store', headers: { Accept: 'application/json' } })
        .then(function (r) { return r.json(); })
        .then(function (data) {
          if (!data || !data.ok || !Array.isArray(data.days)) throw new Error('format');
          st.days = data.days;
          fillTopics(data.topics);
          afterLoad();
        })
        .catch(function () {
          if (!st.loaded) note('Die Termine konnten nicht geladen werden. Bitte laden Sie die Seite neu oder schreiben Sie eine E-\u2060Mail.');
        });
    };

    ['b-name', 'b-email', 'b-business', 'b-consent'].forEach(function (id) {
      var el = $(id);
      el.addEventListener(el.type === 'checkbox' ? 'change' : 'input', function () { fieldError(el, ''); });
    });

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (st.busy) return;
      var data = {
        slot: st.selected,
        name: $('b-name').value.trim(),
        email: $('b-email').value.trim(),
        phone: $('b-phone').value.trim(),
        topic: $('b-topic').value,
        message: $('b-message').value.trim(),
        consent: $('b-consent').checked,
        business: $('b-business').checked,
        website: $('b-website').value,
        elapsed: Date.now() - st.loadedAt
      };
      if (!data.slot) {
        setMsg('Bitte wählen Sie zuerst Tag und Uhrzeit.', 'error');
        var sumEl = $('b-summary'); if (sumEl) { sumEl.textContent = 'Bitte wählen Sie zuerst Tag und Uhrzeit.'; sumEl.classList.add('is-error'); }
        var firstFree = slotsEl.querySelector('.slot:not([disabled])');
        if (firstFree) firstFree.focus();
        return;
      }
      var firstBad = null;
      if (data.name.length < 2) { fieldError($('b-name'), 'Bitte geben Sie Ihren Namen an (mindestens 2 Zeichen).'); firstBad = firstBad || $('b-name'); }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) { fieldError($('b-email'), 'Bitte geben Sie eine vollständige E-\u2060Mail-Adresse an, zum Beispiel name@firma.de.'); firstBad = firstBad || $('b-email'); }
      if (!data.business) { fieldError($('b-business'), 'Unser Angebot richtet sich nur an Unternehmer. Bitte bestätigen Sie, dass Sie als Unternehmer buchen.'); firstBad = firstBad || $('b-business'); }
      if (!data.consent) { fieldError($('b-consent'), 'Bitte setzen Sie das Häkchen bei den Datenschutzhinweisen.'); firstBad = firstBad || $('b-consent'); }
      if (firstBad) { setMsg('Bitte prüfen Sie die markierten Angaben.', 'error'); firstBad.focus(); return; }
      var label = st.label;

      if (st.demo) {
        var s = findSlot(data.slot);
        if (s) s.status = 'booked';
        st.selected = null;
        form.reset();
        render();
        updateSummary();
        showDone(label, data.email, true);
        return;
      }

      st.busy = true;
      updateSummary();
      setMsg('Termin wird gebucht …', '');
      fetch(API + 'book.php', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(data)
      })
        .then(function (r) {
          return r.json().catch(function () { return null; }).then(function (j) { return { status: r.status, j: j }; });
        })
        .then(function (res) {
          if (res.j && res.j.ok) {
            st.selected = null;
            form.reset();
            setMsg('', '');
            showDone(label, data.email, false);
          } else {
            if (res.status === 409) st.selected = null;
            setMsg((res.j && res.j.message) || 'Die Buchung hat nicht geklappt. Bitte versuchen Sie es erneut.', 'error');
          }
        })
        .catch(function () {
          setMsg('Keine Verbindung zum Server. Bitte versuchen Sie es erneut oder schreiben Sie eine E-\u2060Mail.', 'error');
        })
        .then(function () {
          st.busy = false;
          return load();
        })
        .then(updateSummary);
    });

    load();
    if (!st.demo) {
      setInterval(function () { if (!document.hidden && !st.busy) load(); }, 60000);
      document.addEventListener('visibilitychange', function () { if (!document.hidden && !st.busy) load(); });
    }
  }
  /* ---------- Bedienbare Vorschauen: Postfach (Startseite) und Anrufprotokoll (Leistungen) ---------- */
  var two = function (n) { return (n < 10 ? '0' : '') + n; };
  var initInbox = function (root) {
    var items = Array.prototype.slice.call(root.querySelectorAll('.mail-list li'));
    var filters = Array.prototype.slice.call(root.querySelectorAll('.mail-filter'));
    var main = root.querySelector('.mail-main');
    var view = function (id) { return root.querySelector('[data-view="' + id + '"]'); };
    // Ansage für Screenreader, wenn eine Antwort freigegeben wurde
    var live = document.createElement('p'); live.className = 'sr-only'; live.setAttribute('role', 'status'); root.appendChild(live);
    var current = items[0] ? items[0].getAttribute('data-id') : null;
    var list = root.querySelector('.mail-list');
    if (main && list) { // Handy: nach dem Öffnen einer Nachricht zurück zur Liste
      var back = document.createElement('button');
      back.type = 'button';
      back.className = 'mail-back';
      back.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 18l-6-6 6-6"/></svg>Zur Liste';
      back.addEventListener('click', function () {
        list.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
        var cur = list.querySelector('.mail-item[aria-current="true"]');
        if (cur) setTimeout(function () { cur.focus({ preventScroll: true }); }, reduceMotion ? 0 : 400);
      });
      main.insertBefore(back, main.firstChild);
    }

    var select = function (id, scroll) {
      current = id;
      items.forEach(function (li) {
        var b = li.querySelector('.mail-item');
        if (li.getAttribute('data-id') === id) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
      });
      root.querySelectorAll('[data-view]').forEach(function (v) { v.hidden = v.getAttribute('data-view') !== id; });
      if (scroll && window.innerWidth <= 860 && main) {
        main.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
        // Handy: Fokus folgt in die Detailansicht, damit Tastaturnutzer nicht durch die restliche Liste müssen
        var view = root.querySelector('[data-view="' + id + '"]');
        if (view) { view.setAttribute('tabindex', '-1'); setTimeout(function () { view.focus({ preventScroll: true }); }, reduceMotion ? 0 : 400); }
      }
    };
    var counts = function () {
      filters.forEach(function (f) {
        var k = f.getAttribute('data-filter');
        var n = k === 'alle' ? items.length : items.filter(function (li) { return li.getAttribute('data-status') === k; }).length;
        var el = f.querySelector('[data-count]'); if (el) el.textContent = String(n);
      });
    };
    var applyFilter = function (f) {
      filters.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-filter') === f)); });
      var firstVisible = null, currentVisible = false;
      items.forEach(function (li) {
        var show = f === 'alle' || li.getAttribute('data-status') === f;
        li.hidden = !show;
        if (show && !firstVisible) firstVisible = li.getAttribute('data-id');
        if (show && li.getAttribute('data-id') === current) currentVisible = true;
      });
      if (!currentVisible && firstVisible) select(firstVisible, false);
    };
    items.forEach(function (li) {
      li.querySelector('.mail-item').addEventListener('click', function () { select(li.getAttribute('data-id'), true); });
    });
    filters.forEach(function (b) { b.addEventListener('click', function () { applyFilter(b.getAttribute('data-filter')); }); });

    root.querySelectorAll('[data-view]').forEach(function (v) {
      var id = v.getAttribute('data-view');
      var approve = v.querySelector('[data-approve]');
      var edit = v.querySelector('[data-edit]');
      var draft = v.querySelector('[data-draft]');
      if (edit && draft) {
        edit.addEventListener('click', function () {
          var on = draft.getAttribute('contenteditable') !== 'true';
          draft.setAttribute('contenteditable', on ? 'true' : 'false');
          if (on) { draft.setAttribute('role', 'textbox'); draft.setAttribute('aria-multiline', 'true'); draft.setAttribute('aria-label', 'Entwurf'); } else { draft.removeAttribute('role'); draft.removeAttribute('aria-multiline'); draft.removeAttribute('aria-label'); }
          edit.setAttribute('aria-pressed', String(on));
          if (!edit.hasAttribute('data-label')) edit.setAttribute('data-label', edit.textContent);
          edit.textContent = on ? 'Bearbeitung beenden' : edit.getAttribute('data-label');
          if (on) draft.focus();
        });
      }
      if (approve) {
        approve.addEventListener('click', function () {
          var now = new Date();
          var tag = v.querySelector('[data-reply-tag]');
          if (tag) { tag.textContent = approve.getAttribute('data-done') + ' ' + two(now.getHours()) + ':' + two(now.getMinutes()); tag.className = 'tag teal'; }
          if (draft) draft.setAttribute('contenteditable', 'false');
          var actions = v.querySelector('.mv-actions');
          // Fokus vor dem Entfernen des Knopfs auf den neuen Status setzen, damit er nicht verloren geht
          if (tag) { tag.setAttribute('tabindex', '-1'); tag.focus({ preventScroll: true }); live.textContent = tag.textContent; }
          if (approve.hasAttribute('data-keep-actions')) approve.remove(); else if (actions) actions.remove();
          var why = v.querySelector('[data-why]'); if (why) why.remove();
          var li = items.filter(function (x) { return x.getAttribute('data-id') === id; })[0];
          if (li) {
            li.setAttribute('data-status', approve.getAttribute('data-to'));
            var st = li.querySelector('[data-status-tag]'); st.textContent = approve.getAttribute('data-label'); st.className = 'tag teal';
          }
          counts();
          var pressed = filters.filter(function (b) { return b.getAttribute('aria-pressed') === 'true'; })[0];
          if (pressed && pressed.getAttribute('data-filter') !== 'alle') {
            applyFilter(pressed.getAttribute('data-filter'));
            // Eintrag ist jetzt ausgefiltert: Fokus auf den nächsten sichtbaren Eintrag
            var next = items.filter(function (x) { return !x.hidden; })[0];
            var nb = next && next.querySelector('.mail-item'); if (nb) nb.focus();
          }
        });
      }
    });

    // Neuester Eintrag kommt an und wird Schritt für Schritt bearbeitet (einmal, sobald sichtbar)
    var first = items[0], fv = first && view(first.getAttribute('data-id'));
    if (!first || !fv || reduceMotion || !('IntersectionObserver' in window)) return;
    var steps = Array.prototype.slice.call(fv.querySelectorAll('[data-step]'));
    var max = steps.reduce(function (m, el) { return Math.max(m, +el.getAttribute('data-step')); }, 0);
    if (!max) return;
    var topic = first.querySelector('[data-topic]'), status = first.querySelector('[data-status-tag]');
    var orig = { text: status.textContent, cls: status.className };
    var typing = document.createElement('p');
    typing.className = 'mv-typing';
    var say = function (t) { typing.innerHTML = '<span class="typing" aria-hidden="true"><i></i><i></i><i></i></span>'; typing.appendChild(document.createTextNode(t)); };
    topic.hidden = true; status.textContent = first.getAttribute('data-arrive') || 'Neu'; status.className = 'tag';
    steps.forEach(function (el) { el.hidden = true; });
    say(fv.getAttribute('data-typing0') || ''); fv.appendChild(typing);
    var reveal = function (k) {
      steps.forEach(function (el) {
        if (+el.getAttribute('data-step') !== k) return;
        el.hidden = false;
        if (el.getAttribute('data-typing')) say(el.getAttribute('data-typing'));
      });
      if (k === 1) topic.hidden = false;
      if (k === max) { typing.remove(); status.textContent = orig.text; status.className = orig.cls; }
      else fv.appendChild(typing);
    };
    var pace = +root.getAttribute('data-pace') || 1200;
    var io = new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting) return;
      io.disconnect();
      for (var k = 1; k <= max; k++) (function (k) { setTimeout(function () { reveal(k); }, 500 + k * pace); })(k);
    }, { threshold: 0.4 });
    io.observe(root);
  };
  document.querySelectorAll('[data-inbox]').forEach(initInbox);

  /* ---------- Eigene Besucherstatistik (ohne Cookies, ohne IP, ohne Kennung) ---------- */
  // Zählt einen Seitenaufruf über stats/hit.php. Nicht in der App, nicht in der Vorschau, nicht bei
  // "Do Not Track" bzw. Global Privacy Control und nicht, wenn die Statistik auf der Seite "Cookies und Speicher" abgeschaltet wurde.
  var STATS_OFF = 'nalvo-stats-off';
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
