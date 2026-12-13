/* Filigrana Digital: chat-assistent (KI). Ingen avhengigheter. Samtalen lagres kun i sessionStorage. */
(function () {
  'use strict';
  var NB = (document.documentElement.lang || 'nb').slice(0, 2) !== 'en';
  var L = NB ? {
    open: 'Spør KI-assistenten', title: 'Filigrana-assistent', sub: 'KI-assistent · kan gjøre feil',
    hello: 'Hei! Jeg er en KI-assistent. Spør meg om priser, pakker, betaling i 12 deler, SEO eller hvordan vi jobber.',
    ph: 'Skriv spørsmålet ditt …', send: 'Send', close: 'Lukk', note: 'Ikke skriv personopplysninger eller passord her. Svar er veiledende; bindende info står i tilbud og vilkår.',
    err: 'Beklager, assistenten svarer ikke akkurat nå. Skriv til oss på', off: 'Assistenten er midlertidig utilgjengelig. Kontakt oss på',
    rate: 'Du sender litt for raskt. Vent noen sekunder og prøv igjen.', cap: 'Assistenten har nådd dagens grense. Kontakt oss på',
    chips: ['Hva koster en nettside?', 'Hvor lang tid tar det?', 'Kan jeg betale i 12 deler?', 'Hvordan kommer vi i gang?'],
    hint: ['Hei! 👋 Lurer du på noe?', 'Pris, tid eller 12 deler? Spør meg – jeg svarer på sekunder.'], contact: 'kontakt.html', brief: 'Fyll ut brief', briefUrl: '../brief.html?l=no', clear: 'Ny samtale'
  } : {
    open: 'Ask the AI assistant', title: 'Filigrana assistant', sub: 'AI assistant · may make mistakes',
    hello: 'Hi! I am an AI assistant. Ask me about prices, packages, paying in 12 instalments, SEO or how we work.',
    ph: 'Type your question …', send: 'Send', close: 'Close', note: 'Please do not enter personal data or passwords here. Answers are guidance; binding terms are in the offer and terms.',
    err: 'Sorry, the assistant is not responding right now. Email us at', off: 'The assistant is temporarily unavailable. Contact us at',
    rate: 'You are sending a bit too fast. Wait a few seconds and try again.', cap: 'The assistant has reached today\'s limit. Contact us at',
    chips: ['What does a website cost?', 'How long does it take?', 'Can I pay in 12 instalments?', 'How do we get started?'],
    hint: ['Hi! 👋 Wondering about something?', 'Price, timing or instalments? Ask me – I answer in seconds.'], contact: 'contact.html', brief: 'Fill in the brief', briefUrl: '../brief.html?l=en', clear: 'New chat'
  };
  var MAIL = 'post@filigranadigital.no', KEY = 'fg-ai', msgs = [], busy = false;
  try { var s = JSON.parse(sessionStorage.getItem(KEY) || '[]'); if (Array.isArray(s)) msgs = s.slice(-12); } catch (e) {}
  function save() { try { sessionStorage.setItem(KEY, JSON.stringify(msgs.slice(-12))); } catch (e) {} }
  function esc(t) { return String(t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  /* liten, trygg Markdown: **fet**, [tekst](/sti), lister. Kun lenker på samme nettsted. */
  function md(t) {
    var lines = esc(t).split(/\n/), html = '', ul = false;
    lines.forEach(function (ln) {
      var li = /^\s*[-*•]\s+(.*)$/.exec(ln);
      if (li) { if (!ul) { html += '<ul>'; ul = true; } html += '<li>' + inl(li[1]) + '</li>'; return; }
      if (ul) { html += '</ul>'; ul = false; }
      if (ln.trim()) html += '<p>' + inl(ln) + '</p>';
    });
    return html + (ul ? '</ul>' : '');
  }
  function inl(x) {
    return x.replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\[([^\]]+)\]\((\/[^)\s]*|https:\/\/www\.filigranadigital\.no[^)\s]*)\)/g, function (m, a, u) {
      return '<a href="' + u.replace(/&amp;/g, '&') + '">' + a + '</a>';
    });
  }
  var css = '.fgai-btn{position:fixed;right:18px;bottom:18px;z-index:90;width:58px;height:58px;border-radius:50%;border:1.5px solid #62CCD7;background:radial-gradient(70% 70% at 100% 0%,rgba(98,204,215,.35),transparent 70%),linear-gradient(160deg,#0f2a33,#08161c);color:#62CCD7;display:grid;place-items:center;cursor:pointer;box-shadow:0 10px 34px -8px rgba(98,204,215,.7),0 0 0 4px rgba(98,204,215,.12);transition:transform .2s,box-shadow .2s}.fgai-btn:hover{transform:translateY(-2px) scale(1.04)}.fgai-btn:focus-visible,.fgai-x:focus-visible,.fgai-in:focus-visible,.fgai-send:focus-visible,.fgai-chip:focus-visible{outline:3px solid #F2AA42;outline-offset:2px}.fgai-btn svg{width:26px;height:26px}'
  + '.fgai{position:fixed;right:18px;bottom:88px;z-index:91;width:min(392px,calc(100vw - 24px));height:min(580px,calc(100dvh - 110px));display:none;flex-direction:column;border-radius:26px;border:1px solid transparent;color:#d3e0e6;font:400 15px/1.5 Inter,system-ui,sans-serif;'
  + 'background:radial-gradient(60% 40% at 100% 0%,rgba(98,204,215,.26),transparent 70%) padding-box,radial-gradient(55% 40% at 0% 100%,rgba(242,170,66,.16),transparent 70%) padding-box,linear-gradient(160deg,#0f2a33,#08161c 70%) padding-box,linear-gradient(135deg,rgba(98,204,215,.9),rgba(255,255,255,.06) 40%,rgba(242,170,66,.85)) border-box;box-shadow:0 30px 80px -30px rgba(0,0,0,.8),0 0 60px -30px #62CCD7;overflow:hidden}.fgai.on{display:flex}'
  + '.fgai-h{display:flex;align-items:center;gap:10px;padding:14px 14px 12px 18px;border-bottom:1px solid rgba(185,204,212,.16)}.fgai-h b{display:block;color:#f5fafc;font-weight:600;font-size:15px}.fgai-h small{display:block;color:#93a8b3;font-size:12px}.fgai-h div{flex:1}'
  + '.fgai-x{background:none;border:1px solid rgba(185,204,212,.25);color:#c3d4db;border-radius:50%;width:32px;height:32px;cursor:pointer;font-size:16px;line-height:1}.fgai-x:hover{border-color:#62CCD7;color:#62CCD7}'
  + '.fgai-m{flex:1;overflow:auto;padding:14px 16px;display:flex;flex-direction:column;gap:10px;scroll-behavior:smooth}.fgai-b{max-width:88%;padding:10px 13px;border-radius:16px;word-wrap:break-word}.fgai-b p{margin:0 0 6px}.fgai-b p:last-child{margin:0}.fgai-b ul{margin:4px 0 0;padding-left:18px}.fgai-b a{color:#62CCD7;text-decoration:underline;text-underline-offset:3px}'
  + '.fgai-b.a{align-self:flex-start;background:rgba(255,255,255,.07);border:1px solid rgba(98,204,215,.2);border-bottom-left-radius:6px}.fgai-b.u{align-self:flex-end;background:rgba(98,204,215,.22);border:1px solid rgba(98,204,215,.4);color:#f5fafc;border-bottom-right-radius:6px}.fgai-b.e{align-self:flex-start;border:1px solid rgba(242,170,66,.4);background:rgba(242,170,66,.1)}'
  + '.fgai-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:2px}.fgai-chip{border:1px solid rgba(98,204,215,.45);background:rgba(98,204,215,.08);color:#d3e0e6;border-radius:99px;padding:7px 12px;font:inherit;font-size:13.5px;cursor:pointer}.fgai-chip:hover{background:rgba(98,204,215,.2)}'
  + '.fgai-dots{display:inline-flex;gap:4px;padding:4px 0}.fgai-dots i{width:7px;height:7px;border-radius:50%;background:#62CCD7;opacity:.4;animation:fgd 1s infinite}.fgai-dots i:nth-child(2){animation-delay:.15s}.fgai-dots i:nth-child(3){animation-delay:.3s}@keyframes fgd{0%,100%{opacity:.25;transform:translateY(0)}50%{opacity:1;transform:translateY(-3px)}}'
  + '.fgai-f{display:flex;gap:8px;padding:10px 12px 6px;border-top:1px solid rgba(185,204,212,.16)}.fgai-in{flex:1;resize:none;max-height:96px;min-height:42px;border-radius:14px;border:1px solid rgba(185,204,212,.3);background:rgba(4,12,17,.6);color:#f5fafc;padding:10px 12px;font:inherit;font-size:15px}.fgai-in::placeholder{color:#7d939e}'
  + '.fgai-send{border:0;border-radius:14px;padding:0 16px;background:#F2AA42;color:#0E222D;font:700 13px Inter,sans-serif;letter-spacing:.05em;text-transform:uppercase;cursor:pointer}.fgai-send:disabled{opacity:.5;cursor:wait}'
  + '.fgai-n{padding:2px 16px 12px;font-size:11.5px;line-height:1.4;color:#7d939e}.fgai-n button{background:none;border:0;color:#62CCD7;text-decoration:underline;cursor:pointer;font:inherit;padding:0 0 0 6px}'
  + '@media(max-width:520px){.fgai{right:8px;left:8px;width:auto;bottom:80px;border-radius:22px}.fgai-btn{right:12px;bottom:12px}}@media(max-width:900px){body:has(.ck) .fgai-btn{display:none}}@media(prefers-reduced-motion:reduce){.fgai-btn,.fgai-dots i{animation:none;transition:none}}';
  css += '.fgai-btn{width:96px;height:96px;right:6px;bottom:6px;padding:0;border:0;background:none;box-shadow:none;border-radius:50%}.fgai-btn:hover{transform:scale(1.06)}.fgai-btn canvas{width:96px;height:96px;display:block;pointer-events:none}.fgai{bottom:96px}@media(max-width:520px){.fgai-btn{right:2px;bottom:2px}.fgai{bottom:92px}}';
  css += '.fgai-tip{position:fixed;right:96px;bottom:34px;z-index:90;max-width:min(260px,calc(100vw - 130px));padding:11px 30px 11px 14px;border-radius:16px 16px 4px 16px;color:#f5fafc;font:500 14px/1.4 Inter,system-ui,sans-serif;background:radial-gradient(70% 90% at 100% 0%,rgba(98,204,215,.28),transparent 70%) padding-box,linear-gradient(160deg,#0f2a33,#08161c) padding-box,linear-gradient(135deg,rgba(98,204,215,.7),rgba(242,170,66,.5)) border-box;border:1px solid transparent;box-shadow:0 14px 36px -12px rgba(0,0,0,.6);opacity:0;transform:translateY(6px) scale(.97);transition:opacity .35s,transform .35s;pointer-events:none;cursor:pointer}.fgai-tip.on{opacity:1;transform:none;pointer-events:auto}.fgai-tip button{position:absolute;top:4px;right:6px;border:0;background:none;color:#93a8b3;font-size:14px;cursor:pointer;padding:4px;line-height:1}.fgai-tip button:hover{color:#62CCD7}@media(max-width:900px){body:has(.ck) .fgai-tip{display:none}}@media(prefers-reduced-motion:reduce){.fgai-tip{transition:none}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  var btn = document.createElement('button'); btn.type = 'button'; btn.className = 'fgai-btn'; btn.setAttribute('aria-label', L.open); btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-controls', 'fgai');
  btn.innerHTML = '<canvas width="192" height="192" aria-hidden="true"></canvas>';

  /* ── 3D-kule av partikler (viser at assistenten er klar; spinner raskere mens den «tenker») ── */
  var cvs = btn.firstChild, cg = cvs.getContext && cvs.getContext('2d'), RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var LOW = Math.min(innerWidth, screen.width || innerWidth) < 760 || (window.matchMedia && matchMedia('(pointer:coarse)').matches);
  var OP = [], ON = LOW ? 44 : 74, sd = 11, pulse = 0, asm = RM ? 1 : 0, ot = 0, orbT = 0;
  function rn() { sd = (sd * 16807) % 2147483647; return (sd - 1) / 2147483646; }
  for (var oi = 0; oi < ON; oi++) {
    var ou = Math.acos(1 - 2 * (oi + .5) / ON), op = Math.PI * (1 + Math.sqrt(5)) * oi, oa = rn() * 6.283, orr = 34 + rn() * 40;
    OP.push({ u: Math.sin(ou) * Math.cos(op), v: Math.cos(ou), w: Math.sin(ou) * Math.sin(op), sx: 48 + Math.cos(oa) * orr, sy: 48 + Math.sin(oa) * orr, c: oi % 5 === 0 ? 1 : 0, a: rn() * 6.28, d: rn() * .5 });
  }
  function orbFrame(dt) {
    if (!cg) return; var S = 96, K = 2; cg.setTransform(K, 0, 0, K, 0, 0); cg.clearRect(0, 0, S, S);
    ot += dt; if (asm < 1) asm = Math.min(1, asm + dt * .7); pulse *= Math.pow(.02, dt);
    var lt = document.documentElement.getAttribute('data-theme') === 'light', C1 = lt ? '#13727f' : '#62CCD7', C2 = lt ? '#d17f0a' : '#F2AA42', LN = lt ? '19,114,127' : '98,204,215', th = busy, spin = th ? 3.2 : .6, R = 26 * (1 + (th ? .06 * Math.sin(ot * 9) : 0) + pulse * .35), an = ot * spin, ca = Math.cos(an), sa = Math.sin(an), pts = [];
    var gl = cg.createRadialGradient(48, 48, 2, 48, 48, 46), hot = th ? '242,170,66' : LN;
    gl.addColorStop(0, 'rgba(' + hot + ',' + (.3 + pulse * .4) + ')'); gl.addColorStop(.55, 'rgba(' + LN + ',' + (lt ? .1 : .14) + ')'); gl.addColorStop(1, 'rgba(' + LN + ',0)');
    cg.fillStyle = gl; cg.fillRect(0, 0, S, S);
    for (var i = 0; i < ON; i++) {
      var p = OP[i], X = (p.u * ca + p.w * sa) * R, Z = (-p.u * sa + p.w * ca) * R, Y = p.v * R, f = 1 + Z / 160, e = Math.max(0, Math.min(1, asm * 1.5 - p.d)); e = e * e * (3 - 2 * e);
      var x = p.sx + (48 + X * f - p.sx) * e, y = p.sy + (48 + Y * f - p.sy) * e, dz = (Z / R + 1) / 2;
      pts.push([x, y, dz, p.c, p.a, e]);
    }
    cg.lineWidth = .6;
    for (var a = 0; a < ON; a++) for (var b = a + 1; b < ON; b++) {
      var dx = pts[a][0] - pts[b][0], dy = pts[a][1] - pts[b][1], d2 = dx * dx + dy * dy;
      if (d2 < 150) { cg.strokeStyle = 'rgba(' + LN + ',' + ((1 - d2 / 150) * (lt ? .65 : .4) * pts[a][5]) + ')'; cg.beginPath(); cg.moveTo(pts[a][0], pts[a][1]); cg.lineTo(pts[b][0], pts[b][1]); cg.stroke(); }
    }
    for (var k = 0; k < ON; k++) {
      var q = pts[k], sz = 1.5 + 1.9 * q[2], al = ((lt ? .6 : .4) + (lt ? .4 : .6) * q[2]) * (.35 + .65 * q[5]), ra = q[4] + ot * (.8 + q[5]);
      cg.globalAlpha = al; cg.fillStyle = q[3] ? C2 : C1; cg.beginPath();
      for (var v = 0; v < 3; v++) cg.lineTo(q[0] + Math.cos(ra + v * 2.094) * sz, q[1] + Math.sin(ra + v * 2.094) * sz);
      cg.closePath(); cg.fill();
    }
    var tl = -.5, ct = Math.cos(tl), st2 = Math.sin(tl);
    for (var r = 0; r < 20; r++) {
      var ra2 = ot * (th ? 2.2 : .7) + r / 20 * 6.2832, rx = Math.cos(ra2) * R * 1.45, ry = Math.sin(ra2) * R * .42, front = Math.sin(ra2) > 0;
      cg.globalAlpha = asm * (front ? .95 : .35); cg.fillStyle = r % 5 === 0 ? C2 : C1; cg.beginPath();
      cg.arc(48 + rx * ct - ry * st2, 48 + rx * st2 + ry * ct, front ? 1.4 : .9, 0, 6.3); cg.fill();
    }
    cg.globalAlpha = 1;
  }
  var last = 0, raf = 0;
  function loop(now) {
    raf = 0; if (document.hidden) return;
    if (!RM || asm < 1) raf = requestAnimationFrame(loop);
    var gap = busy ? 33 : (LOW ? 56 : 40);   /* begrenset bildefrekvens: ~30 fps, ~18 fps på mobil i hvile */
    if (now - last < gap) return;
    var dt = Math.min(.1, (now - last) / 1000 || .016); last = now; orbFrame(dt);
  }
  function startOrb() { if (!raf) { last = performance.now(); raf = requestAnimationFrame(loop); } }
  if (RM) { orbFrame(.016); } else { startOrb(); document.addEventListener('visibilitychange', function () { if (!document.hidden) startOrb(); }); }
  var box = document.createElement('section'); box.id = 'fgai'; box.className = 'fgai'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', L.title);
  box.innerHTML = '<div class="fgai-h"><div><b>' + L.title + '</b><small>' + L.sub + '</small></div><button type="button" class="fgai-x" aria-label="' + L.close + '">✕</button></div>'
    + '<div class="fgai-m" aria-live="polite"></div>'
    + '<form class="fgai-f"><textarea class="fgai-in" rows="1" maxlength="600" placeholder="' + L.ph + '" aria-label="' + L.ph + '"></textarea><button class="fgai-send" type="submit">' + L.send + '</button></form>'
    + '<p class="fgai-n">' + L.note + '<button type="button" class="fgai-new">' + L.clear + '</button></p>';
  document.body.appendChild(btn); document.body.appendChild(box);
  var list = box.querySelector('.fgai-m'), form = box.querySelector('form'), inp = box.querySelector('.fgai-in'), send = box.querySelector('.fgai-send');
  function bubble(cls, html) { var d = document.createElement('div'); d.className = 'fgai-b ' + cls; d.innerHTML = html; list.appendChild(d); list.scrollTop = list.scrollHeight; return d; }
  function render() {
    list.innerHTML = ''; bubble('a', '<p>' + esc(L.hello) + '</p>');
    msgs.forEach(function (m) { bubble(m.role === 'user' ? 'u' : 'a', m.role === 'user' ? '<p>' + esc(m.content) + '</p>' : md(m.content)); });
    if (!msgs.length) { var c = document.createElement('div'); c.className = 'fgai-chips'; L.chips.forEach(function (q) { var b = document.createElement('button'); b.type = 'button'; b.className = 'fgai-chip'; b.textContent = q; b.onclick = function () { ask(q); }; c.appendChild(b); }); list.appendChild(c); }
  }
  function fail(key) { var m = L[key] || L.err; bubble('e', '<p>' + esc(m) + ' <a href="mailto:' + MAIL + '">' + MAIL + '</a>.</p>'); }
  function push(ev) { try { (window.dataLayer = window.dataLayer || []).push({ event: ev, language: NB ? 'no' : 'en' }); } catch (e) {} }
  function ask(q) {
    q = (q || '').trim(); if (!q || busy) return; busy = true; send.disabled = true; inp.value = '';
    var ch = list.querySelector('.fgai-chips'); if (ch) ch.remove();
    msgs.push({ role: 'user', content: q.slice(0, 600) }); save(); bubble('u', '<p>' + esc(q) + '</p>');
    var wait = bubble('a', '<span class="fgai-dots" aria-label="…"><i></i><i></i><i></i></span>'); push('ai_message');
    var ctl = new AbortController(), to = setTimeout(function () { ctl.abort(); }, 35000);
    fetch('../ai.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, signal: ctl.signal, body: JSON.stringify({ lang: NB ? 'no' : 'en', messages: msgs.slice(-8) }) })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }).then(function (j) { return { s: r.status, j: j }; }); })
      .then(function (x) {
        wait.remove();
        if (x.j && x.j.ok && x.j.reply) { msgs.push({ role: 'assistant', content: x.j.reply }); save(); bubble('a', md(x.j.reply)); }
        else { msgs.pop(); save(); fail(x.j && x.j.err === 'off' ? 'off' : x.j && x.j.err === 'rate' ? 'rate' : x.j && x.j.err === 'cap' ? 'cap' : 'err'); if (x.j && x.j.err === 'rate') { var l = list.lastChild; if (l) l.innerHTML = '<p>' + esc(L.rate) + '</p>'; } }
      }).catch(function () { wait.remove(); msgs.pop(); save(); fail('err'); })
      .then(function () { clearTimeout(to); busy = false; send.disabled = false; inp.focus(); });
  }
  function open(o) {
    box.classList.toggle('on', o); btn.setAttribute('aria-expanded', o ? 'true' : 'false');
    pulse = 1; if (o) tipHide(true); if (RM) orbFrame(.016); if (o) { render(); push('ai_open'); setTimeout(function () { inp.focus(); }, 30); } else btn.focus();
  }

  /* ── liten hilsen ved siden av kulen (vises en gang per økt) ── */
  var tip = document.createElement('div'); tip.className = 'fgai-tip'; tip.setAttribute('role', 'status');
  tip.innerHTML = '<span></span><button type="button" aria-label="' + L.close + '">✕</button>'; document.body.appendChild(tip);
  var tipT = [], TK = 'fg-ai-tip';
  function tipHide(remember) { tip.classList.remove('on'); tipT.forEach(clearTimeout); tipT = []; if (remember) { try { sessionStorage.setItem(TK, '1'); } catch (e) {} } }
  function tipShow(i) { tip.firstChild.textContent = L.hint[i]; tip.classList.add('on'); }
  try { if (!sessionStorage.getItem(TK) && !msgs.length) {
    tipT.push(setTimeout(function () { tipShow(0); }, 3500));
    tipT.push(setTimeout(function () { tip.classList.remove('on'); }, 11000));
    tipT.push(setTimeout(function () { tipShow(1); }, 12500));
    tipT.push(setTimeout(function () { tipHide(true); }, 22000));
  } } catch (e) {}
  tip.querySelector('button').onclick = function (e) { e.stopPropagation(); tipHide(true); };
  tip.onclick = function () { tipHide(true); open(true); };
  btn.onclick = function () { open(!box.classList.contains('on')); };
  box.querySelector('.fgai-x').onclick = function () { open(false); };
  box.querySelector('.fgai-new').onclick = function () { msgs = []; save(); render(); };
  form.onsubmit = function (e) { e.preventDefault(); ask(inp.value); };
  inp.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); ask(inp.value); } });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && box.classList.contains('on')) open(false); });
})();
