  /* ── Прогрів наступної сторінки при наведенні/дотику (економить час переходу) ── */
  (function () {
    var c = navigator.connection; if (c && (c.saveData || /2g/.test(c.effectiveType || ''))) return;
    var done = {}, L = document.createElement('link'); if (!L.relList || !L.relList.supports || !L.relList.supports('prefetch')) return;
    function go(e) {
      var a = e.target.closest && e.target.closest('a[href]'); if (!a || a.target === '_blank' || a.origin !== location.origin) return;
      var u = a.pathname; if (done[u] || u === location.pathname || !/\.html$|\/$/.test(u) || /send\.php|brief|aksept/.test(u)) return; done[u] = 1;
      var l = document.createElement('link'); l.rel = 'prefetch'; l.href = u; l.as = 'document'; document.head.appendChild(l);
    }
    document.addEventListener('pointerover', function (e) { if (e.pointerType === 'mouse') go(e); }, { passive: true });
    document.addEventListener('touchstart', go, { passive: true });
  })();
