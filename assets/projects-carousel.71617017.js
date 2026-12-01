/* Filigrana Digital — 3D project carousel ("pcx").
   Progressive enhancement: without JS the projects render as a plain,
   scrollable list. With JS the list becomes a 3D shelf with swipe/drag,
   keyboard (←/→/Home/End), arrow buttons and a timeline slider. */
(function () {
  'use strict';
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  function init(root) {
    var track = root.querySelector('.pcx-track');
    var slides = [].slice.call(track.children);
    var n = slides.length;
    if (!n) return;
    var prev = root.querySelector('.pcx-arrow.prev');
    var next = root.querySelector('.pcx-arrow.next');
    var range = root.querySelector('.pcx-range');
    var ticks = [].slice.call(root.querySelectorAll('.pcx-ticks li'));
    var live = root.querySelector('.pcx-live');
    var tWord = root.getAttribute('data-t-slide') || 'Project';
    var tOf = root.getAttribute('data-t-of') || 'of';
    var cur = 0;
    var w = 300;

    // Deep link: #project-id opens that project
    if (location.hash) {
      slides.forEach(function (s, k) { if ('#' + s.id === location.hash) cur = k; });
    }

    root.classList.add('is-3d');
    range.max = n;

    function title(k) {
      var h = slides[k].querySelector('h2');
      return h ? h.textContent.trim() : '';
    }

    // Light comes from the upper left, in front of the shelf
    var LX = -0.55, LZ = 0.83;
    function shade(dot) { return Math.max(0, Math.min(0.5, 0.5 - 0.5 * Math.max(dot, 0))).toFixed(3); }
    var tilt = { x: 0, y: 0 };

    function place(pos) {
      w = slides[0].querySelector('.pcx-card').offsetWidth || w;
      // On narrow screens pull the side books in so their spines stay on screen
      var narrow = root.offsetWidth < w * 1.9, k1 = narrow ? 0.5 : 0.64, k2 = narrow ? 0.2 : 0.3;
      slides.forEach(function (s, k) {
        var d = k - pos, ad = Math.abs(d), sg = d < 0 ? -1 : 1, t = Math.min(ad, 1), far = Math.max(ad - 1, 0);
        var x = sg * (t * k1 * w + far * k2 * w);
        var z = -(t * 0.32 * w + far * 0.08 * w);
        var near = 1 - t;
        // Resting pose for the front card: turned a little so its thickness shows
        var ry = -sg * t * 66 + near * (-18 + tilt.x * 14);
        var rx = near * (tilt.y * -8);
        var card = s.querySelector('.pcx-card');
        card.style.transform = 'translate3d(' + x.toFixed(1) + 'px,0,' + z.toFixed(1) + 'px) rotateX(' + rx.toFixed(2) + 'deg) rotateY(' + ry.toFixed(2) + 'deg)';
        card.style.opacity = ad > 3.2 ? '0' : '1';
        var r = ry * Math.PI / 180, sn = Math.sin(r), cs = Math.cos(r);
        card.style.setProperty('--shF', shade(LX * sn + LZ * cs));
        card.style.setProperty('--shL', shade(-LX * cs + LZ * sn));
        card.style.setProperty('--shR', shade(LX * cs - LZ * sn));
        card.style.setProperty('--shT', (0.05 + t * 0.12).toFixed(3));
        card.style.setProperty('--gl', (ry * 0.6).toFixed(1) + 'deg');
        card.style.setProperty('--fl', (0.95 - t * 0.35 - far * 0.15).toFixed(2));
        s.style.zIndex = String(100 - Math.round(ad * 10));
      });
    }

    function sync(announce) {
      slides.forEach(function (s, k) {
        var on = k === cur;
        s.classList.toggle('is-on', on);
        if (on) s.removeAttribute('aria-hidden'); else s.setAttribute('aria-hidden', 'true');
        var info = s.querySelector('.pcx-info');
        if (info) { if (on) info.removeAttribute('inert'); else info.setAttribute('inert', ''); }
      });
      ticks.forEach(function (t, k) { t.classList.toggle('on', k === cur); });
      var a = document.activeElement;
      prev.disabled = cur === 0;
      next.disabled = cur === n - 1;
      // Keep keyboard focus when the focused arrow becomes disabled at either end
      if (a === prev && prev.disabled && n > 1) next.focus();
      if (a === next && next.disabled && n > 1) prev.focus();
      range.value = cur + 1;
      range.style.setProperty('--p', (n > 1 ? cur / (n - 1) * 100 : 0) + '%');
      range.setAttribute('aria-valuetext', tWord + ' ' + (cur + 1) + ' ' + tOf + ' ' + n + ': ' + title(cur));
      if (announce && live) live.textContent = tWord + ' ' + (cur + 1) + ' ' + tOf + ' ' + n + ': ' + title(cur);
      place(cur);
    }

    function go(k, announce) {
      k = Math.max(0, Math.min(n - 1, k));
      var changed = k !== cur;
      cur = k;
      sync(announce !== false && changed);
    }

    prev.addEventListener('click', function () { go(cur - 1); });
    next.addEventListener('click', function () { go(cur + 1); });
    range.addEventListener('input', function () { go(+range.value - 1); });

    root.addEventListener('keydown', function (e) {
      if (e.target === range || (e.target.closest && e.target.closest('input,textarea,select'))) return;
      var k = { ArrowLeft: cur - 1, ArrowRight: cur + 1, Home: 0, End: n - 1 }[e.key];
      if (k === undefined) return;
      e.preventDefault();
      go(k);
    });

    // Swipe / drag
    var down = false, moved = false, x0 = 0, y0 = 0, dx = 0, t0 = 0, pid = null, axis = null;
    track.addEventListener('pointerdown', function (e) {
      if (e.button > 0 || (e.target.closest && e.target.closest('a,button,input,.pcx-info'))) return;
      down = true; moved = false; axis = null; x0 = e.clientX; y0 = e.clientY; dx = 0; t0 = Date.now(); pid = e.pointerId;
    });
    track.addEventListener('pointermove', function (e) {
      if (!down || e.pointerId !== pid) return;
      dx = e.clientX - x0;
      var dy = e.clientY - y0;
      if (!axis && (Math.abs(dx) > 6 || Math.abs(dy) > 6)) axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
      if (axis !== 'x') return;
      if (!moved) { moved = true; track.classList.add('drag'); try { track.setPointerCapture(pid); } catch (err) {} }
      var p = cur - dx / (w * 0.75);
      p = Math.max(-0.35, Math.min(n - 0.65, p));
      place(p);
    });
    function end(e) {
      if (!down || (e && e.pointerId !== pid)) return;
      down = false;
      track.classList.remove('drag');
      if (!moved) return;
      var v = Math.abs(dx) / Math.max(1, Date.now() - t0);
      var steps = Math.round(Math.abs(dx) / (w * 0.75));
      if (steps === 0 && (Math.abs(dx) > 40 || v > 0.4)) steps = 1;
      if (steps) go(cur - (dx < 0 ? -steps : steps)); else place(cur);
    }
    track.addEventListener('pointerup', end);
    track.addEventListener('pointercancel', end);
    track.addEventListener('lostpointercapture', end);

    // Clicking a neighbouring card brings it to the front
    slides.forEach(function (s, k) {
      s.querySelector('.pcx-card').addEventListener('click', function () {
        if (moved) { moved = false; return; }
        if (k !== cur) go(k);
      });
    });

    // Front card leans toward the mouse
    if (!reduce) {
      track.addEventListener('pointermove', function (e) {
        if (down || e.pointerType !== 'mouse') return;
        var c = slides[cur].querySelector('.pcx-card').getBoundingClientRect();
        tilt.x = Math.max(-1, Math.min(1, (e.clientX - (c.left + c.width / 2)) / c.width));
        tilt.y = Math.max(-1, Math.min(1, (e.clientY - (c.top + c.height / 2)) / c.height));
        place(cur);
      });
      track.addEventListener('pointerleave', function () { tilt.x = 0; tilt.y = 0; if (!down) place(cur); });
    }

    // Prevent native image dragging from hijacking the swipe
    track.addEventListener('dragstart', function (e) { e.preventDefault(); });

    var raf = 0;
    addEventListener('resize', function () {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(function () { place(cur); });
    });

    // First paint without animation
    track.classList.add('drag');
    sync(false);
    requestAnimationFrame(function () { requestAnimationFrame(function () { track.classList.remove('drag'); }); });
    if (reduce) root.classList.add('is-reduced');
  }

  function boot() { [].forEach.call(document.querySelectorAll('.pcx'), init); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
