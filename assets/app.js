(function () {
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
