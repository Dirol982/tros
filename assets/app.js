(function () {
  var doc = document.documentElement;
  var themeButton = document.querySelector('.theme-toggle');
  var themeMeta = document.querySelector('meta[name="theme-color"]');
  function setTheme(theme, save) {
    var dark = theme === 'dark';
    doc.dataset.theme = dark ? 'dark' : 'light';
    if (themeMeta) themeMeta.content = dark ? '#121110' : '#f7f5f0';
    if (themeButton) themeButton.setAttribute('aria-pressed', String(dark));
    if (save) {
      try { localStorage.setItem('tros.color-theme', doc.dataset.theme); } catch (_) {}
    }
  }
  if (themeButton) {
    setTheme(doc.dataset.theme, false);
    themeButton.hidden = false;
    themeButton.addEventListener('click', function () {
      setTheme(doc.dataset.theme === 'dark' ? 'light' : 'dark', true);
    });
    window.addEventListener('storage', function (event) {
      if (event.key === 'tros.color-theme') setTheme(event.newValue, false);
    });
  }
  // Android desktop-mode may report a large CSS viewport on a small touch screen.
  // Do not alter page zoom; scale only the type and controls for a verified mismatch.
  function syncPortraitScale() {
    var w = document.documentElement.clientWidth;
    var physical = window.screen && Number(window.screen.width);
    var vv = window.visualViewport;
    var touch = navigator.maxTouchPoints > 0 || matchMedia('(any-pointer: coarse)').matches;
    var portrait = matchMedia('(orientation: portrait)').matches;
    var factor = physical > 260 && physical < 720 ? w / physical : 1;
    if (vv && vv.scale > 0.22 && vv.scale < 0.88) factor = Math.max(factor, 1 / vv.scale);
    if (portrait && touch && w > 760 && factor > 1.2) {
      doc.setAttribute('data-tall-mobile', '');
      doc.style.setProperty('--narrow-scale', Math.min(5, factor).toFixed(3));
    } else {
      doc.removeAttribute('data-tall-mobile');
      doc.style.removeProperty('--narrow-scale');
    }
  }
  syncPortraitScale();
  window.addEventListener('resize', syncPortraitScale, {passive:true});

  // Мобильное меню
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню');
    });
  }

  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape' && nav && btn && nav.classList.contains('open')) { btn.click(); btn.focus(); }
  });
  // Интерактивная схема троса: точки на чертеже ↔ карточки неисправностей
  var spots = document.querySelectorAll('.hotspot');
  var faults = document.querySelectorAll('.fault');
  function activate(id) {
    spots.forEach(function (s) { s.classList.toggle('is-active', s.dataset.part === id); });
    faults.forEach(function (f) {
      var on = f.dataset.part === id;
      f.classList.toggle('is-active', on);
      f.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }
  spots.forEach(function (s) {
    s.addEventListener('click', function () { activate(s.dataset.part); });
    s.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); activate(s.dataset.part); } });
  });
  faults.forEach(function (f) {
    f.addEventListener('click', function () { activate(f.dataset.part); });
    f.addEventListener('mouseenter', function () { activate(f.dataset.part); });
  });
  if (faults.length) activate(faults[0].dataset.part);

})();
