  /* ── Prosjekter: filter (vises kun ved 4+ prosjekter) ── */
  (function () {
    var bar = document.querySelector('.pj-filter'); if (!bar) return;
    var cards = [].slice.call(document.querySelectorAll('.pj-list [data-cat]'));
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-f]'); if (!b) return; var f = b.getAttribute('data-f');
      [].forEach.call(bar.querySelectorAll('button'), function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      cards.forEach(function (c) { c.hidden = !(f === 'all' || c.getAttribute('data-cat') === f); });
    });
  })();
