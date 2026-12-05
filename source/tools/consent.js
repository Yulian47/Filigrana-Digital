  /* ── Згода на cookies + аналітика (GA4 лише після згоди) ── */
  (function () {
    var GTM = '@@GTM@@', KEY = 'fg-consent';
    var L = document.documentElement.lang === 'nb' ? 'no' : 'en';
    var T = { no: { t: 'Vi bryr oss om personvernet ditt', d: 'Vi bruker nødvendig lagring for at siden skal fungere. Med ditt samtykke bruker vi også anonym statistikk for å forbedre siden. Du kan endre valget når som helst.', more: 'Les cookie-erklæringen', ok: 'Godta alle', no: 'Kun nødvendige', set: 'Tilpass', save: 'Lagre valg', nT: 'Nødvendige', nD: 'Språk, tema og valgt pakke. Lagres kun på din enhet.', aT: 'Statistikk', aD: 'Anonym bruksstatistikk (Google Analytics) som hjelper oss å forbedre siden.', link: 'Cookie-innstillinger', pg: 'cookies.html' },
             en: { t: 'We care about your privacy', d: 'We use necessary storage to make the site work. With your consent we also use anonymous statistics to improve it. You can change your choice at any time.', more: 'Read the cookie policy', ok: 'Accept all', no: 'Necessary only', set: 'Customize', save: 'Save choices', nT: 'Necessary', nD: 'Language, theme and selected package. Stored on your device only.', aT: 'Statistics', aD: 'Anonymous usage statistics (Google Analytics) that help us improve the site.', link: 'Cookie settings', pg: 'cookies.html' } }[L];
    var loaded = false;
    function get() { try { return JSON.parse(localStorage.getItem(KEY)); } catch (e) { return null; } }
    function put(a) { try { localStorage.setItem(KEY, JSON.stringify({ a: a, t: Date.now() })); } catch (e) {} }
    function gt() { window.dataLayer = window.dataLayer || []; window.dataLayer.push(arguments); }
    window.dataLayer = window.dataLayer || [];
    gt('consent', 'default', { analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', wait_for_update: 500 });   // Consent Mode v2: alt avslått til samtykke er gitt
    function load() {
      if (loaded || !GTM) return; loaded = true;
      gt('consent', 'update', { analytics_storage: 'granted' });
      window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
      var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM; document.head.appendChild(s);
    }
    function revoke() {
      if (!GTM) return; if (loaded) gt('consent', 'update', { analytics_storage: 'denied' });
      document.cookie.split(';').forEach(function (c) { var n = c.split('=')[0].trim(); if (/^_ga/.test(n)) document.cookie = n + '=;expires=Thu,01 Jan 1970 00:00:00 GMT;path=/;domain=' + location.hostname.replace(/^www\./, '.'); });
    }
    function apply(a) { if (a) load(); else revoke(); }
    var box;
    function close() { if (box) { box.remove(); box = null; } }
    function show(open) {
      close(); var c = get(), a = !!(c && c.a);
      box = document.createElement('div'); box.className = 'ck' + (open ? ' open' : ''); box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', T.t);
      box.innerHTML = '<h2>' + T.t + '</h2><p>' + T.d + ' <a href="' + T.pg + '">' + T.more + '</a></p>' +
        '<div class="ck-opts"><div class="ck-opt"><div><b>' + T.nT + '</b><span>' + T.nD + '</span></div><label class="ck-sw"><input type="checkbox" checked disabled aria-label="' + T.nT + '"><i></i></label></div>' +
        '<div class="ck-opt"><div><b>' + T.aT + '</b><span>' + T.aD + '</span></div><label class="ck-sw"><input type="checkbox" id="ck-a"' + (a ? ' checked' : '') + ' aria-label="' + T.aT + '"><i></i></label></div></div>' +
        '<div class="ck-row"><button type="button" class="btn" data-k="ok">' + T.ok + '</button><button type="button" class="ghost" data-k="no">' + T.no + '</button><button type="button" class="ghost" data-k="set">' + (open ? T.save : T.set) + '</button></div>';
      box.addEventListener('click', function (e) {
        var k = e.target.getAttribute && e.target.getAttribute('data-k'); if (!k) return;
        if (k === 'set' && !box.classList.contains('open')) { box.classList.add('open'); e.target.textContent = T.save; return; }
        var v = k === 'ok' ? true : k === 'no' ? false : box.querySelector('#ck-a').checked;
        put(v); apply(v); close();
      });
      document.body.appendChild(box);
    }
    var c0 = get(); if (c0) apply(!!c0.a); else show(false);
    var ft = document.querySelector('.ft-bottom > span'); if (ft) { var b = document.createElement('button'); b.type = 'button'; b.className = 'ck-set'; b.textContent = T.link; b.addEventListener('click', function () { show(true); }); var w = document.createElement('span'); w.appendChild(document.createTextNode(' · ')); w.appendChild(b); ft.appendChild(w); }
  })();
