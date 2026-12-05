  /* ── Вибір клієнта: пакет + підтримка + додаткові послуги. Зберігається між сторінками (localStorage) ── */
  var SELKEY = 'fg-sel', MAINS = ['redesign', 'redesignplus', 'start', 'growth', 'complete', 'shop', 'rstarter', 'rbusiness', 'rpremium'], SUPS = ['basic', 'standard', 'premium'], EXTS = ['xa1', 'xa2', 'xa3', 'xa4', 'xa5', 'xa6', 'xa7'];
  var TS = I18N[lang] || I18N.en, PK = TS.pk;
  var isRent = function (id) { return /^r(starter|business|premium)$/.test(id); };
  var fmt = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + (lang === 'no' ? ' kr' : ' NOK'); };
  var esc = function (s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); };
  function selGet() {
    var o = null; try { o = JSON.parse(localStorage.getItem(SELKEY) || 'null'); } catch (e) {}
    o = o && typeof o === 'object' ? o : {};
    return { pkg: MAINS.indexOf(o.pkg) > -1 ? o.pkg : '', sup: SUPS.indexOf(o.sup) > -1 ? o.sup : '', ext: (o.ext || []).filter(function (x) { return EXTS.indexOf(x) > -1; }) };
  }
  function selSave(s) { try { localStorage.setItem(SELKEY, JSON.stringify(s)); } catch (e) {} }
  var sel = selGet();
  if (sel.pkg && isRent(sel.pkg)) sel.sup = '';
  try {                                        // вибір з адреси: ?pkg=growth&support=standard&extra=xa1
    var qs = new URLSearchParams(location.search), chg = false, pp = qs.get('pkg'), sp = qs.get('support'), ex = qs.get('extra');
    if (MAINS.indexOf(pp) > -1) { sel.pkg = pp; if (isRent(pp)) sel.sup = ''; chg = true; }
    if (SUPS.indexOf(sp) > -1 && !(sel.pkg && isRent(sel.pkg))) { sel.sup = sp; chg = true; }
    if (EXTS.indexOf(ex) > -1 && sel.ext.indexOf(ex) < 0) { sel.ext.push(ex); chg = true; }
    if (chg) { selSave(sel); if (history.replaceState) history.replaceState(null, '', location.pathname); }
  } catch (e) {}
  var priceOf = function (d) { return d.rent ? fmt(d.mo) + ' ' + TS.sumPerMo : (d.p ? (d.fr ? TS.pFrom + ' ' : '') + fmt(d.p) : (d.mo ? fmt(d.mo) + ' ' + TS.sumPerMo : TS.xqb)); };
  function totals() {
    var m = sel.pkg ? PK[sel.pkg] : null, one = '', mon = 0;
    if (m && !m.rent) one = priceOf(m);
    if (m && m.rent) mon = m.mo; else if (sel.sup) mon = TS.sup[sel.sup].mo;
    return { one: one, mon: mon };
  }

  /* — сторінка пакетів: кнопки перемикають вибір, нижня панель показує підсумок — */
  (function () {
    var bar = document.getElementById('selbar'); if (!bar) return;
    var $ = function (id) { return document.getElementById(id); };
    var triggers = [].slice.call(document.querySelectorAll('[data-sel],[data-sup],[data-ext]'));
    var lab = function (el) { return el.querySelector('span[data-i18n]') || el; };
    triggers.forEach(function (el) { el.dataset.l = lab(el).textContent; });
    function refresh() {
      var rentSel = !!(sel.pkg && isRent(sel.pkg));
      triggers.forEach(function (el) {
        var on = el.hasAttribute('data-sel') ? sel.pkg === el.dataset.sel : (el.hasAttribute('data-sup') ? sel.sup === el.dataset.sup : sel.ext.indexOf(el.dataset.ext) > -1);
        var dis = el.hasAttribute('data-sup') && rentSel;
        el.classList.toggle('on', on && !dis); el.classList.toggle('dis', dis);
        el.setAttribute('role', 'button'); el.setAttribute('aria-pressed', on && !dis ? 'true' : 'false'); if (dis) el.setAttribute('aria-disabled', 'true'); else el.removeAttribute('aria-disabled');
        if (!el.hasAttribute('data-keep')) lab(el).textContent = dis ? TS.inclRent : (on ? '✓ ' + TS.selOn : el.dataset.l);
      });
      var parts = [];
      if (sel.pkg) parts.push(PK[sel.pkg].n);
      if (sel.sup && !rentSel) parts.push(TS.sup[sel.sup].n);
      if (sel.ext.length) parts.push(sel.ext.length + ' ' + TS.sbExt);
      bar.hidden = !parts.length;
      $('sb-items').textContent = parts.join(' + ');
      var t = totals(), tx = [];
      if (t.one) tx.push(fmt0(t.one)); if (t.mon) tx.push(fmt(t.mon) + ' ' + TS.sumPerMo);
      $('sb-tot').textContent = tx.join(' · ');
    }
    function fmt0(x) { return x; }
    triggers.forEach(function (el) {
      el.addEventListener('click', function (e) {
        e.preventDefault(); if (el.classList.contains('dis')) return;
        if (el.hasAttribute('data-sel')) { var id = el.dataset.sel; sel.pkg = sel.pkg === id ? '' : id; if (sel.pkg && isRent(sel.pkg)) sel.sup = ''; }
        else if (el.hasAttribute('data-sup')) { sel.sup = sel.sup === el.dataset.sup ? '' : el.dataset.sup; }
        else { var i = sel.ext.indexOf(el.dataset.ext); if (i > -1) sel.ext.splice(i, 1); else sel.ext.push(el.dataset.ext); }
        selSave(sel); refresh();
      });
    });
    $('sb-clear').addEventListener('click', function () { sel = { pkg: '', sup: '', ext: [] }; selSave(sel); refresh(); });
    refresh();
    if (sel.pkg && isRent(sel.pkg)) setTimeout(function () { var b = $('md-rent'); if (b) b.click(); }, 0);
  })();

  /* ── Форма запиту ── */
  var W3KEY = '@@W3KEY@@';                       // Web3Forms access key (для GitHub Pages); порожньо = власний /send.php (хостинг з PHP)
  var FORM_ENDPOINT = W3KEY ? 'https://api.web3forms.com/submit' : '/send.php';              // напр. 'https://formspree.io/f/xxxxxxxx' — якщо порожньо, запит відкривається як лист (mailto)
  var FORM_EMAIL = 'post@filigranadigital.no';
  (function () {
    var f = document.getElementById('rf'); if (!f) return;
    var $ = function (id) { return document.getElementById(id); };
    var desc = $('rf-desc'), count = $('rf-count'), status = $('rf-status'), msg = $('rf-msg'), nextEl = $('rf-next'), send = $('rf-send'), planEl = $('rf-plan'), lastText = '';
    var tr = function (k) { return TS[k] || k; };

    function renderPlan() {
      var main = sel.pkg ? PK[sel.pkg] : null, rentSel = !!(sel.pkg && isRent(sel.pkg)), sup = sel.sup && !rentSel ? TS.sup[sel.sup] : null, exts = sel.ext.map(function (id) { return TS.ext[id]; });
      if (!main && !sup && !exts.length) { planEl.hidden = true; planEl.innerHTML = ''; return; }
      var h = '<p class="pl-lbl">' + esc(tr('sumT')) + '</p>';
      if (main) {
        h += '<div class="pl-head"><b>' + esc(main.n) + '</b><span>' + esc(priceOf(main)) + '</span></div>';
        if (main.rent) h += '<p class="pl-note">' + esc(tr('rnMin')) + ' · ' + esc(tr('inclRent')) + '</p>'; else if (main.p) h += '<p class="pl-note">' + esc(tr('sumHalf')) + '</p>';
        h += '<ul>' + main.items.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>';
      }
      if (sup) h += '<div class="pl-sub"><p class="pl-lbl">' + esc(tr('plSup')) + '</p><div class="pl-line"><b>' + esc(sup.n) + '</b><span>' + esc(fmt(sup.mo) + ' ' + tr('sumPerMo')) + '</span></div></div>';
      if (exts.length) h += '<div class="pl-sub"><p class="pl-lbl">' + esc(tr('plExt')) + '</p>' + exts.map(function (x) { return '<div class="pl-line"><b>' + esc(x.n) + '</b><span>' + esc(x.p) + '</span></div>'; }).join('') + '</div>';
      var t = totals();
      if (t.one || t.mon) h += '<div class="pl-tot">' + (t.one ? '<div><span>' + esc(tr('sumOne')) + '</span><b>' + esc(t.one) + '</b></div>' : '') + (t.mon ? '<div><span>' + esc(tr('sumMon')) + '</span><b>' + esc(fmt(t.mon)) + '</b></div>' : '') + '</div>';
      h += '<div class="pl-act"><a class="ghost pl-chg" href="' + esc(f.getAttribute('data-change')) + '"><span>' + esc(tr('plChg')) + '</span> <span aria-hidden="true">→</span></a><button type="button" class="ghost pl-clr" id="pl-clr">' + esc(tr('plClr')) + '</button></div>';
      planEl.innerHTML = h; planEl.hidden = false;
      var cb = $('pl-clr'); if (cb) cb.addEventListener('click', function () { sel = { pkg: '', sup: '', ext: [] }; selSave(sel); renderPlan(); });
    }
    renderPlan();
    (function () { var m = sel.pkg ? (sel.pkg === 'redesign' ? 'redesign' : (isRent(sel.pkg) ? 'rent' : 'new')) : ''; var c = m && $('rf-n-' + m); if (c) c.checked = true; })();

    desc.addEventListener('input', function () { count.textContent = desc.value.length + ' / 600'; });
    function setErr(id, key, input) { var el = $(id); el.textContent = key ? tr(key) : ''; if (input) { if (key) input.setAttribute('aria-invalid', 'true'); else input.removeAttribute('aria-invalid'); } }
    function validate() {
      var bad = null, name = $('rf-name'), mail = $('rf-email'), cons = $('rf-consent');
      setErr('e-name', name.value.trim() ? '' : 'eReq', name); if (!name.value.trim()) bad = bad || name;
      var okMail = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail.value.trim());
      setErr('e-email', mail.value.trim() ? (okMail ? '' : 'eMail') : 'eReq', mail); if (!okMail) bad = bad || mail;
      setErr('e-desc', desc.value.trim() ? '' : 'eReq', desc); if (!desc.value.trim()) bad = bad || desc;
      setErr('e-cons', cons.checked ? '' : 'eCons'); if (!cons.checked) bad = bad || cons;
      if (bad) bad.focus();
      return !bad;
    }
    function build() {
      var lines = [], main = sel.pkg ? PK[sel.pkg] : null, rentSel = !!(sel.pkg && isRent(sel.pkg)), sup = sel.sup && !rentSel ? TS.sup[sel.sup] : null, exts = sel.ext.map(function (id) { return TS.ext[id]; });
      if (main) lines.push(tr('sPkg') + ': ' + main.n + ' — ' + priceOf(main) + (main.rent ? ', ' + tr('rnMin') : (main.p ? ' (' + tr('sumHalf') + ')' : '')));
      if (sup) lines.push(tr('plSup') + ': ' + sup.n + ' — ' + fmt(sup.mo) + ' ' + tr('sumPerMo'));
      if (exts.length) lines.push(tr('plExt') + ': ' + exts.map(function (x) { return x.n + ' (' + x.p + ')'; }).join(', '));
      var t = totals(); if (t.one) lines.push(tr('sumOne') + ': ' + t.one); if (t.mon) lines.push(tr('sumMon') + ': ' + fmt(t.mon));
      if (lines.length) lines.push('');
      var needs = [].map.call(f.querySelectorAll('input[name=need]:checked'), function (c) { return c.nextElementSibling.textContent; });
      if (needs.length) lines.push(tr('sWhat') + ': ' + needs.join(', '));
      if ($('rf-site').value.trim()) lines.push(tr('sSite') + ': ' + $('rf-site').value.trim());
      lines.push(tr('sDesc') + ':', desc.value.trim(), '', tr('sName') + ': ' + $('rf-name').value.trim(), tr('sEmail') + ': ' + $('rf-email').value.trim());
      if ($('rf-phone').value.trim()) lines.push(tr('sPhone') + ': ' + $('rf-phone').value.trim());
      if ($('rf-comp').value.trim()) lines.push(tr('sComp') + ': ' + $('rf-comp').value.trim());
      return { subject: tr('sSubj') + ' — ' + $('rf-name').value.trim(), body: lines.join('\n'), data: { package: sel.pkg, support: sel.sup, extras: sel.ext, description: desc.value.trim(), name: $('rf-name').value.trim(), email: $('rf-email').value.trim(), phone: $('rf-phone').value.trim(), company: $('rf-comp').value.trim(), needs: [].map.call(f.querySelectorAll('input[name=need]:checked'), function (c) { return c.value; }), site: $('rf-site').value.trim(), language: lang } };
    }
    function show(key, kind) { status.hidden = false; status.dataset.kind = kind || ''; msg.textContent = tr(key); if (nextEl) nextEl.hidden = key !== 'mOk'; status.scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' }); }
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if ($('rf-hp').value) return;
      if (!validate()) return;
      var out = build(); lastText = out.subject + '\n\n' + out.body;
      if (FORM_ENDPOINT) {
        send.disabled = true; show('mSending');
        fetch(FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(W3KEY ? { access_key: W3KEY, subject: out.subject, from_name: out.data.name, name: out.data.name, email: out.data.email, message: out.body, botcheck: '' } : Object.assign({ subject: out.subject, body: out.body }, out.data)) })
          .then(function (res) { if (!res.ok) throw 0; return res.json().catch(function () { return { success: true }; }); }).then(function (j) { if (j && j.success === false) throw 0; show('mOk'); (window.dataLayer = window.dataLayer || []).push({ event: 'generate_lead', lead_type: 'contact', package: sel.pkg || '(none)', language: lang }); f.reset(); count.textContent = '0 / 600'; sel = { pkg: '', sup: '', ext: [] }; selSave(sel); renderPlan(); })
          .catch(function () { show('mErr', 'error'); })
          .then(function () { send.disabled = false; });
      } else { show('mErr', 'error'); }
    });
    f.addEventListener('input', function (ev) { var t = ev.target; if (t.getAttribute && t.getAttribute('aria-invalid') && t.value.trim()) { t.removeAttribute('aria-invalid'); var er = $('e-' + (t.id || '').replace('rf-', '')); if (er) er.textContent = ''; } });
    f.addEventListener('change', function (ev) { if (ev.target.id === 'rf-consent') $('e-cons').textContent = ''; });
  })();

