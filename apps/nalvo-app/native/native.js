/* Nur in der App: Statusleiste passend zu Hell/Dunkel, Android-Zurück-Taste, Startbildschirm ausblenden. */
(function () {
  'use strict';
  var C = window.Capacitor;
  if (!C) return;
  var P = C.Plugins || {};
  var root = document.documentElement;
  var platform = C.getPlatform ? C.getPlatform() : '';
  root.classList.add('native', 'native-' + platform);

  var isDark = function () {
    var m = root.getAttribute('data-mode');
    if (m === 'dark' || m === 'light') return m === 'dark';
    return !!(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
  };
  var syncBars = function () {
    if (!P.StatusBar) return;
    // DARK = helle Schrift für dunklen Hintergrund
    P.StatusBar.setStyle({ style: isDark() ? 'DARK' : 'LIGHT' }).catch(function () {});
  };
  syncBars();
  new MutationObserver(syncBars).observe(root, { attributes: true, attributeFilter: ['data-mode'] });
  if (window.matchMedia) {
    var mq = window.matchMedia('(prefers-color-scheme: dark)');
    if (mq.addEventListener) mq.addEventListener('change', syncBars);
  }

  if (P.App && P.App.addListener) {
    P.App.addListener('backButton', function (e) {
      var menu = document.getElementById('mobile-menu');
      if (menu && !menu.hidden) { var close = document.getElementById('menu-close'); if (close) close.click(); return; }
      if (e && e.canGoBack) window.history.back();
      else if (P.App.minimizeApp) P.App.minimizeApp().catch(function () { P.App.exitApp(); });
      else P.App.exitApp();
    });
  }

  var hide = function () { if (P.SplashScreen) P.SplashScreen.hide({ fadeOutDuration: 200 }).catch(function () {}); };
  if (document.readyState === 'complete') hide(); else window.addEventListener('load', hide);
})();
