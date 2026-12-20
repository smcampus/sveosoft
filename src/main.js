// Sveosoft: reveal on scroll, pause the hero animation when it is off screen.
(function () {
  document.documentElement.classList.remove('no-js');
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var items = document.querySelectorAll('.rv');
  if (!('IntersectionObserver' in window) || reduce) {
    items.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
    var orbit = document.querySelector('.orbit');
    if (orbit) {
      new IntersectionObserver(function (es) {
        var run = es[0].isIntersecting ? 'running' : 'paused';
        orbit.querySelectorAll('.spin,.cr').forEach(function (el) { el.style.animationPlayState = run; });
      }).observe(orbit);
    }
  }
  // Smart Campus page: the module tiles light up one after another
  var tiles = document.querySelectorAll('.tiles .tile');
  if (tiles.length && !reduce) {
    var t = 0;
    setInterval(function () {
      if (document.hidden) return;
      tiles.forEach(function (el) { el.classList.remove('hl'); });
      tiles[t++ % tiles.length].classList.add('hl');
    }, 1400);
  }
  // close the mobile menu after a tap on a link
  document.querySelectorAll('.mnav .panel a').forEach(function (a) {
    a.addEventListener('click', function () { a.closest('details').open = false; });
  });
})();
