(function () {
  var $ = function (id) { return document.getElementById(id); };

  /* Jahr im Fußbereich */
  var y = $('year');
  if (y) y.textContent = String(new Date().getFullYear());

  /* ---------- Hell/Dunkel-Schalter ---------- */
  var tbtn = $('theme-toggle');
  if (tbtn) {
    var root = document.documentElement;
    var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
    var currentTheme = function () {
      var a = root.getAttribute('data-theme');
      if (a === 'dark' || a === 'light') return a;
      return (mq && mq.matches) ? 'dark' : 'light';
    };
    var syncToggle = function () {
      var dark = currentTheme() === 'dark';
      var text = dark ? 'Helles Design einschalten' : 'Dunkles Design einschalten';
      tbtn.setAttribute('aria-pressed', String(dark));
      tbtn.setAttribute('aria-label', text);
      tbtn.title = text;
    };
    tbtn.addEventListener('click', function () {
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('nalvo-theme', next); } catch (e) {}
      syncToggle();
    });
    if (mq && mq.addEventListener) mq.addEventListener('change', syncToggle);
    syncToggle();
  }

  /* ---------- Sprechtest ---------- */
  var speechText = $('speech-text');
  if (speechText) {
    var synth = ('speechSynthesis' in window) ? window.speechSynthesis : null;
    var speechMsg = $('speech-msg');
    var voiceSelect = $('voice-select');
    var deVoices = [];

    var voiceScore = function (v) {
      var n = (v.name || '').toLowerCase();
      var s = 0;
      if (/natural|neural|online/.test(n)) s += 50;
      if (/premium|enhanced|verbessert/.test(n)) s += 40;
      if (/siri/.test(n)) s += 30;
      if (/google/.test(n)) s += 25;
      if (!v.localService) s += 4;
      if ((v.lang || '').toLowerCase() === 'de-de') s += 3;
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
    }

    var sentences = function (text) {
      var parts = text.match(/[^.!?;:]+[.!?;:]*/g) || [text];
      return parts.map(function (p) { return p.trim(); }).filter(Boolean);
    };

    var speak = function () {
      var text = speechText.value.trim();
      if (!text) { speechMsg.textContent = 'Bitte geben Sie zuerst einen Text ein.'; return; }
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
          if (i === parts.length - 1) u.onend = function () { speechMsg.textContent = ''; };
          u.onerror = function (ev) {
            if (ev && (ev.error === 'interrupted' || ev.error === 'canceled')) return;
            speechMsg.textContent = 'Die Vorlesefunktion ist gerade nicht verfügbar.';
          };
          synth.speak(u);
        });
        speechMsg.textContent = 'Wird vorgelesen mit: ' + (voice ? voice.name : 'Standardstimme');
      } catch (e) {
        speechMsg.textContent = 'Die Vorlesefunktion ist gerade nicht verfügbar.';
      }
    };

    $('speak-btn').addEventListener('click', speak);
    $('stop-btn').addEventListener('click', function () {
      if (synth) synth.cancel();
      speechMsg.textContent = '';
    });
    document.querySelectorAll('.chip').forEach(function (c) {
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
    var mailEl = $('contact-mail');
    if (mailEl && cfg.contactEmail) mailEl.textContent = cfg.contactEmail;

    var DAY = ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'];
    var MON = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez'];
    var DEFAULT_TIMES = ['09:00', '10:00', '11:00', '13:00', '14:00', '15:00', '16:00'];
    var st = { days: [], selected: null, label: '', demo: !!cfg.demo, loadedAt: Date.now(), busy: false, loaded: false };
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
    var setMsg = function (text, kind) {
      var m = $('b-msg');
      m.textContent = text;
      m.className = 'msg' + (kind ? ' ' + kind : '');
    };
    var note = function (text) {
      slotsEl.textContent = '';
      var p = document.createElement('p');
      p.className = 'note';
      p.textContent = text;
      slotsEl.appendChild(p);
    };

    // Beispieldaten nur für die Vorschau ohne Server
    var demoDays = function () {
      var out = [];
      var d = new Date();
      d.setHours(0, 0, 0, 0);
      while (out.length < 8) {
        d.setDate(d.getDate() + 1);
        var w = d.getDay();
        if (w === 0 || w === 6) continue;
        var date = isoDate(d);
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
      $('b-summary').textContent = st.selected ? 'Gewählt: ' + st.label : 'Noch kein Termin gewählt.';
      submitBtn.disabled = !st.selected || st.busy;
    };

    var render = function (focusKey) {
      slotsEl.textContent = '';
      var shown = 0;
      st.days.forEach(function (day) {
        var visible = day.slots.filter(function (s) { return s.status !== 'past'; });
        if (!visible.length) return;
        shown++;
        var box = document.createElement('div');
        box.className = 'day';
        var h = document.createElement('h3');
        h.textContent = dateLabel(day.date);
        box.appendChild(h);
        var row = document.createElement('div');
        row.className = 'times';
        visible.forEach(function (s) {
          var b = document.createElement('button');
          var free = s.status === 'free';
          b.type = 'button';
          b.className = 'slot';
          b.textContent = s.time;
          b.setAttribute('data-key', s.key);
          b.disabled = !free;
          b.setAttribute('aria-pressed', String(st.selected === s.key));
          b.setAttribute('aria-label', dateLabel(day.date) + ', ' + s.time + ' Uhr, ' + (free ? 'frei' : 'belegt'));
          if (!free) b.title = 'Bereits belegt';
          b.addEventListener('click', function () {
            st.selected = s.key;
            st.label = dateLabel(day.date) + ', ' + s.time + ' Uhr';
            setMsg('', '');
            updateSummary();
            render(s.key);
          });
          row.appendChild(b);
        });
        box.appendChild(row);
        slotsEl.appendChild(box);
      });
      if (!shown) note('Zurzeit sind keine Termine frei. Bitte schreiben Sie uns eine E-Mail.');
      if (focusKey) {
        var again = slotsEl.querySelector('[data-key="' + focusKey + '"]');
        if (again) again.focus();
      }
    };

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
          if (!st.loaded) note('Die Termine konnten nicht geladen werden. Bitte laden Sie die Seite neu oder schreiben Sie uns eine E-Mail.');
        });
    };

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
        website: $('b-website').value,
        elapsed: Date.now() - st.loadedAt
      };
      if (!data.slot) { setMsg('Bitte wählen Sie zuerst einen Termin.', 'error'); return; }
      if (data.name.length < 2) { setMsg('Bitte geben Sie Ihren Namen an.', 'error'); $('b-name').focus(); return; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) { setMsg('Bitte geben Sie eine gültige E-Mail-Adresse an.', 'error'); $('b-email').focus(); return; }
      if (!data.consent) { setMsg('Bitte bestätigen Sie die Einwilligung zur Verarbeitung Ihrer Angaben.', 'error'); $('b-consent').focus(); return; }
      var label = st.label;

      if (st.demo) {
        var s = findSlot(data.slot);
        if (s) s.status = 'booked';
        st.selected = null;
        form.reset();
        render();
        updateSummary();
        setMsg('Vorschau: Der Termin am ' + label + ' wäre jetzt gebucht und ist ausgegraut. Auf der echten Website bekommen Kunde und Nalvo jetzt eine E-Mail mit Kalendereintrag.', 'ok');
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
            setMsg('Vielen Dank! Ihr Termin am ' + label + ' ist gebucht. Die Bestätigung kommt per E-Mail.', 'ok');
          } else {
            if (res.status === 409) st.selected = null;
            setMsg((res.j && res.j.message) || 'Die Buchung hat nicht geklappt. Bitte versuchen Sie es erneut.', 'error');
          }
        })
        .catch(function () {
          setMsg('Keine Verbindung zum Server. Bitte versuchen Sie es erneut oder schreiben Sie uns eine E-Mail.', 'error');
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
})();
