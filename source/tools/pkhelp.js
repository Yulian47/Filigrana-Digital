  /* ── Pakker: «Hjelp meg å velge» + kalkulator kjøp/leie ── */
  (function () {
    var d = document.getElementById('fd-data'); if (!d) return;
    var D; try { D = JSON.parse(d.textContent); } catch (e) { return; }
    var body = document.getElementById('fd-body'), ans = [];
    function fmt(n) { return Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' '); }
    function pick(a) {
      if (a[0] === 'shop') return 'shop';
      if (a[0] === 'redesign') return a[1] === 'monthly' ? 'rbusiness' : (a[2] === 'visible' ? 'redesign' : 'redesignplus');
      if (a[1] === 'monthly') return {visible: 'rstarter', clear: 'rbusiness', ads: 'rpremium'}[a[2]];
      return {visible: 'start', clear: 'growth', ads: 'complete'}[a[2]];
    }
    function render() {
      body.innerHTML = '';
      if (ans.length < 3) {
        var i = ans.length, h = document.createElement('p'); h.className = 'fd-q'; h.innerHTML = '<span class="fd-n">' + (i + 1) + '/3</span> ' + D.q[i]; body.appendChild(h);
        var w = document.createElement('div'); w.className = 'fd-opts';
        D.o[i].forEach(function (o) { var b = document.createElement('button'); b.type = 'button'; b.textContent = o[1]; b.addEventListener('click', function () { ans.push(o[0]); render(); }); w.appendChild(b); });
        body.appendChild(w);
        if (i) { var back = document.createElement('button'); back.type = 'button'; back.className = 'fd-back'; back.textContent = '←'; back.setAttribute('aria-label', 'Back'); back.addEventListener('click', function () { ans.pop(); render(); }); body.appendChild(back); }
        return;
      }
      var id = pick(ans), r = D.res[id];
      var c = document.createElement('div'); c.className = 'fd-res';
      c.innerHTML = '<span class="fd-rec">' + D.rec + '</span><b>' + r[0] + '</b><p>' + r[1] + '</p>';
      var go = document.createElement('button'); go.type = 'button'; go.className = 'btn'; go.textContent = D.pick;
      go.addEventListener('click', function () {
        if (/^r(starter|business|premium)$/.test(id)) { var t = document.getElementById('md-rent'); if (t) t.click(); }
        else { var tb = document.getElementById('md-buy'); if (tb) tb.click(); }
        setTimeout(function () {
          var el = document.querySelector('[data-sel="' + id + '"]');
          if (el && el.getAttribute('aria-pressed') !== 'true') el.click();
          var tgt = document.getElementById(/^r(starter|business|premium)$/.test(id) ? 'rent-plans' : 'plans'); if (tgt) tgt.scrollIntoView({behavior: 'smooth', block: 'start'});
        }, 80);
      });
      var again = document.createElement('button'); again.type = 'button'; again.className = 'ghost'; again.textContent = D.again; again.addEventListener('click', function () { ans = []; render(); });
      var row = document.createElement('div'); row.className = 'fd-act'; row.appendChild(go); row.appendChild(again); c.appendChild(row); body.appendChild(c);
    }
    render();
    /* kalkulator */
    var P = document.getElementById('k-pair'), S = document.getElementById('k-sup'), Y = document.getElementById('k-year'), O = document.getElementById('k-out');
    if (P && S && Y && O) {
      var BUY = [14900, 24900, 34900], RENT = [499, 990, 1790], SUP = [490, 1490, 3490], C = D.calc;
      function calc() {
        var p = +P.value, s = +S.value, k = Y.checked ? .9 : 1, sup = SUP[s] * k;
        var buy = BUY[p] + sup * 36, rent = RENT[p] * k * 36, u = ' ' + C.unit, diff = Math.abs(buy - rent);
        O.innerHTML = '<div class="calc-card"><h3>' + C.buy + '</h3><p class="calc-big">' + fmt(buy) + u + '</p><p>' + C.buyTxt.replace('%s', fmt(BUY[p]) + u).replace('%s', fmt(sup) + u + '/mnd') + '</p></div>' +
          '<div class="calc-card"><h3>' + C.rent + '</h3><p class="calc-big">' + fmt(rent) + u + '</p><p>' + C.rentTxt.replace('%s', fmt(RENT[p] * k) + u) + '</p></div>' +
          '<p class="calc-diff">' + (rent < buy ? C.diff : C.diffB).replace('%s', fmt(diff) + u) + '</p>';
      }
      [P, S, Y].forEach(function (e) { e.addEventListener('change', calc); }); calc();
    }
  })();
