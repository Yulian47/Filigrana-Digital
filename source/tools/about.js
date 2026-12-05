  /* ── «Om oss»: лічильники цифр при появі у вікні ── */
  (function () {
    var els = [].slice.call(document.querySelectorAll('[data-count]')); if (!els.length) return;
    var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    function run(el) {
      var to = parseInt(el.getAttribute('data-count'), 10); if (!to) return;
      if (reduce) { el.textContent = to; return; }
      var t0 = performance.now(), dur = 1300;
      (function tick(t) { var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3); el.textContent = Math.round(to * e); if (k < 1) requestAnimationFrame(tick); })(t0);
    }
    if (!('IntersectionObserver' in window)) return;
    els.forEach(function (el) { if (el.getAttribute('data-count')) el.textContent = '0'; });
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { run(e.target); io.unobserve(e.target); } }); }, { threshold: .6 });
    els.forEach(function (el) { io.observe(el); });
  })();
