import re, html as H
ns = {'H': H}
exec(open('/home/user/scratch/tools/about_page.py', encoding='utf-8').read(), ns)
a = ns['ABOUT']['no']; P = ns['PERSON']
SRC = '/home/user/filigrana/site2/no/om-oss.html'
h = open(SRC, encoding='utf-8').read()
i = h.index('<main id="main">') + len('<main id="main">'); j = h.index('</main>')
OUT = '/home/user/filigrana/variants/no/om-oss-%s.html'
e = lambda s: H.escape(s, quote=False)

chips = ''.join('<li>%s</li>' % e(c) for c in a['chips'])
btns = '<a class="btn" href="kontakt.html">%s</a><a class="ghost" href="pakker.html"><span>%s</span> <span aria-hidden="true">→</span></a>' % (e(a['cta1']), e(a['cta2']))
soc = ''.join('<li><a href="%s" target="_blank" rel="noopener me">%s</a></li>' % (u, n) for n, u in (('Facebook', P['facebook']), ('Instagram', P['instagram'])) if u)
bio = ''.join('<p>%s</p>' % e(t) for t in a['peBio'])
avatar = '<span class="oz-mono" aria-hidden="true">%s</span>' % P['name'][:1]
det = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(k), ('<a href="mailto:%s">%s</a>' % (v, v)) if '@' in v else (('<a href="tel:+4746369563">%s</a>' % v) if v.startswith('+47') else e(v))) for k, v in a['det'])
stats = ''.join('<li><b>%s%s</b><span>%s</span></li>' % (v, (' <small>%s</small>' % u) if u else '', e(t)) for v, u, t in a['stats'])
prs = [(t, p) for _, t, p in a['pr']]
steps = a['fl']

CSS = '''<style>
.oz-mono{display:grid;place-items:center;width:96px;height:96px;border-radius:50%;background:linear-gradient(140deg,var(--accent),var(--spark));color:var(--bg);font-size:44px;font-weight:500;flex:none}
.oz-chips{list-style:none;display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:18px 0 22px}.oz-chips li{padding:6px 14px;border-radius:99px;border:1px solid color-mix(in srgb,var(--accent) 45%,transparent);font-size:14px}
.oz-btns{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.oz-soc{list-style:none;display:flex;gap:10px;padding:0;margin:14px 0 0}.oz-soc a{display:inline-block;padding:8px 16px;border-radius:99px;border:1px solid color-mix(in srgb,var(--accent) 50%,transparent);color:var(--fg);text-decoration:none;font-size:14px;font-weight:500}
.oz-card{padding:clamp(22px,3vw,34px);border-radius:28px;border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);background:color-mix(in srgb,var(--bg) 78%,transparent);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.oz-card h3{margin:0 0 6px;font-weight:500;font-size:20px}.oz-card p{margin:0 0 10px;color:var(--muted);line-height:1.55}
.oz-dl{margin:0;display:grid}.oz-dl div{display:flex;justify-content:space-between;gap:14px;padding:12px 0;border-bottom:1px solid color-mix(in srgb,var(--fg) 12%,transparent)}.oz-dl dt{color:var(--muted)}.oz-dl dd{margin:0;font-weight:500;text-align:right}.oz-dl a{color:var(--accent);text-decoration:none}
.oz-h2{font-weight:400;font-size:clamp(28px,3.4vw,44px);letter-spacing:-.02em;margin:0 0 22px}
.oz-sec{margin-top:clamp(48px,7vw,96px)}
/* A */
.oA-hero{display:grid;grid-template-columns:1.25fr 1fr;gap:clamp(24px,4vw,64px);align-items:start}
.oA-person{display:flex;flex-direction:column;gap:14px}.oA-person .top{display:flex;gap:18px;align-items:center}.oA-person h2{margin:0;font-weight:400;font-size:30px;letter-spacing:-.01em}.oA-person .role{margin:2px 0 0;color:var(--spark);font-weight:600;font-size:14px;letter-spacing:.04em}
.oA-stats{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:0;padding:0;margin:clamp(34px,5vw,64px) 0 0;border-top:1px solid color-mix(in srgb,var(--fg) 14%,transparent);border-bottom:1px solid color-mix(in srgb,var(--fg) 14%,transparent)}.oA-stats li{padding:22px 18px;border-right:1px solid color-mix(in srgb,var(--fg) 14%,transparent)}.oA-stats li:last-child{border-right:0}.oA-stats b{display:block;font-weight:400;font-size:clamp(28px,3.4vw,44px);letter-spacing:-.02em;color:var(--accent)}.oA-stats small{font-size:16px}.oA-stats span{color:var(--muted);font-size:14px}
.oA-pr{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.oA-steps{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;padding:0;margin:0;counter-reset:s}.oA-steps li{counter-increment:s;padding-top:16px;border-top:2px solid var(--accent)}.oA-steps li::before{content:"0" counter(s);display:block;font-size:13px;font-weight:700;letter-spacing:.1em;color:var(--spark);margin-bottom:6px}.oA-steps b{display:block;font-weight:500;font-size:19px;margin-bottom:4px}.oA-steps span{color:var(--muted);font-size:15px}
.oA-end{display:grid;grid-template-columns:1.2fr 1fr;gap:clamp(24px,4vw,64px);align-items:center}
/* B */
.oB{display:grid;grid-template-columns:300px 1fr;gap:clamp(28px,5vw,80px);align-items:start}
.oB aside{position:sticky;top:110px;display:grid;gap:18px}
.oB-sec{padding:clamp(28px,4vw,52px) 0;border-top:1px solid color-mix(in srgb,var(--fg) 14%,transparent)}.oB-sec:first-of-type{border-top:0;padding-top:0}
.oB-sec .n{font-size:13px;font-weight:700;letter-spacing:.12em;color:var(--spark)}
.oB-sec h2{margin:6px 0 16px;font-weight:400;font-size:clamp(28px,3.4vw,46px);letter-spacing:-.02em}
.oB-sec p{color:var(--muted);font-size:18px;line-height:1.65;max-width:62ch;margin:0 0 12px}
.oB-list{list-style:none;padding:0;margin:0;display:grid;gap:14px;max-width:62ch}.oB-list li{padding-left:18px;position:relative;line-height:1.55}.oB-list li::before{content:"";position:absolute;left:0;top:.6em;width:7px;height:7px;background:var(--accent);clip-path:polygon(50% 0,100% 100%,0 100%);transform:rotate(90deg)}.oB-list b{font-weight:600}.oB-list span{color:var(--muted)}
.oB-lead{font-size:clamp(22px,2.4vw,30px)!important;line-height:1.4!important;color:var(--fg)!important;letter-spacing:-.01em}
/* C */
.oC{display:grid;grid-template-columns:repeat(12,1fr);gap:16px;margin-top:26px}
.oC>*{min-width:0}.c7{grid-column:span 7}.c5{grid-column:span 5}.c4{grid-column:span 4}.c3{grid-column:span 3}.c6{grid-column:span 6}.c8{grid-column:span 8}.c12{grid-column:span 12}
.oC .oz-card.c7{display:flex;flex-direction:column;justify-content:center}
.oC .oz-card.acc{background:linear-gradient(150deg,color-mix(in srgb,var(--accent) 16%,var(--bg)),color-mix(in srgb,var(--spark) 10%,var(--bg)))}
.oC-stat b{display:block;font-weight:400;font-size:clamp(34px,4vw,54px);letter-spacing:-.03em;color:var(--accent)}.oC-stat span{color:var(--muted);font-size:15px}
.oC ol{margin:0;padding:0;list-style:none;display:grid;gap:12px;counter-reset:q}.oC ol li{counter-increment:q;display:flex;gap:12px}.oC ol li::before{content:counter(q);flex:none;display:grid;place-items:center;width:28px;height:28px;border-radius:50%;border:2px solid var(--accent);color:var(--accent);font-size:13px;font-weight:700}.oC ol b{display:block;font-weight:500}.oC ol span{color:var(--muted);font-size:15px}
.oC ul.t{list-style:none;display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:8px 0 0}.oC ul.t li{padding:6px 12px;border-radius:99px;border:1px solid color-mix(in srgb,var(--accent) 40%,transparent);font-size:14px}
.oC ul.v{list-style:none;padding:0;margin:0;display:grid;gap:10px}.oC ul.v li{display:grid;gap:2px}.oC ul.v b{font-weight:500}.oC ul.v span{color:var(--muted);font-size:15px}
@media(max-width:900px){.oA-hero,.oA-end,.oB{grid-template-columns:1fr}.oA-stats{grid-template-columns:repeat(2,1fr)}.oA-stats li:nth-child(2){border-right:0}.oA-stats li:nth-child(-n+2){border-bottom:1px solid color-mix(in srgb,var(--fg) 14%,transparent)}.oA-pr{grid-template-columns:1fr}.oA-steps{grid-template-columns:1fr 1fr}.oB aside{position:static}.oC>*{grid-column:span 12!important}.oC-stats{grid-column:span 6!important}}
</style>'''

person_block = '<div class="oA-person oz-card"><div class="top">%s<div><h2>%s</h2><p class="role">%s</p></div></div>%s<ul class="oz-soc">%s</ul></div>' % (avatar, P['name'], e(a['peRole']), bio, soc)
contact_card = '<div class="oz-card acc"><p class="label">%s</p><h3 style="font-size:28px;font-weight:400;letter-spacing:-.01em;margin:0 0 8px">%s</h3><p>%s</p><div class="oz-btns" style="margin:14px 0 18px"><a class="btn" href="kontakt.html">%s</a></div><dl class="oz-dl">%s</dl></div>' % (e(a['ctL']), e(a['ctT']), e(a['ctP']), e(a['ctB']), det)

VAR = {}
VAR['A'] = ('<section class="s page-first" data-form="drift"><div class="wrap">'
  '<div class="oA-hero"><div><p class="label">%s</p><h1 class="display" style="font-size:clamp(40px,5.2vw,72px)">%s<span class="ab-hl">%s</span>%s</h1><p class="lead">%s</p><ul class="oz-chips">%s</ul><div class="oz-btns">%s</div></div>%s</div>'
  '<ul class="oA-stats">%s</ul>'
  '<div class="oz-sec"><h2 class="oz-h2">%s</h2><div class="oA-pr">%s</div></div>'
  '<div class="oz-sec"><h2 class="oz-h2">%s</h2><ol class="oA-steps">%s</ol></div>'
  '<div class="oz-sec oA-end"><div><p class="label">%s</p><h2 class="oz-h2" style="margin-bottom:10px">%s</h2><p class="lead">%s</p><ul class="oz-chips">%s</ul></div>%s</div>'
  '</div></section>') % (e(a['label']), e(a['h1a']), e(a['h1b']), e(a['h1c']), e(a['lead']), chips, btns, person_block, stats, e(a['prT']),
    ''.join('<div class="oz-card"><h3>%s</h3><p>%s</p></div>' % (e(t), e(p)) for t, p in prs), e(a['flT']), ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for t, p in steps),
    e(a['arL']), e(a['arT']), e(a['arP']), ''.join('<li>%s</li>' % e(c) for c in a['ar']), contact_card)

VAR['B'] = ('<section class="s page-first" data-form="drift"><div class="wrap"><div class="oB">'
  '<aside><div class="oz-card"><div style="display:flex;gap:14px;align-items:center;margin-bottom:12px">%s<div><b style="font-weight:500;font-size:20px">%s</b><br><span style="color:var(--spark);font-size:13px;font-weight:600">%s</span></div></div><dl class="oz-dl">%s</dl><div class="oz-btns" style="margin-top:16px"><a class="btn" href="kontakt.html">%s</a></div></div></aside>'
  '<div><p class="label">%s</p><h1 class="display" style="font-size:clamp(38px,5vw,68px);margin-bottom:26px">%s<span class="ab-hl">%s</span>%s</h1>'
  '<div class="oB-sec"><span class="n">01</span><h2>Hvem vi er</h2><p class="oB-lead">%s</p>%s</div>'
  '<div class="oB-sec"><span class="n">02</span><h2>%s</h2><ul class="oB-list">%s</ul></div>'
  '<div class="oB-sec"><span class="n">03</span><h2>%s</h2><ul class="oB-list">%s</ul></div>'
  '<div class="oB-sec"><span class="n">04</span><h2>Verdier og teknologi</h2><ul class="oB-list">%s</ul><p style="margin-top:18px">%s</p></div>'
  '<div class="oB-sec"><span class="n">05</span><h2>%s</h2><p>%s</p></div>'
  '</div></div></div></section>') % (avatar.replace('96px', '64px'), P['name'], e(a['peRole']), det, e(a['cta1']), e(a['label']), e(a['h1a']), e(a['h1b']), e(a['h1c']), e(a['lead']), bio,
    e(a['prT']), ''.join('<li><b>%s.</b> <span>%s</span></li>' % (e(t), e(p)) for t, p in prs), e(a['flT']), ''.join('<li><b>%s.</b> <span>%s</span></li>' % (e(t), e(p)) for t, p in steps),
    ''.join('<li><b>%s.</b> <span>%s</span></li>' % (e(t), e(p)) for t, p in a['va']), e(' · '.join(a['te'])), e(a['arT']), e(a['arP']))

VAR['C'] = ('<section class="s page-first" data-form="drift"><div class="wrap"><p class="label">%s</p><h1 class="display" style="font-size:clamp(34px,4.4vw,60px)">%s<span class="ab-hl">%s</span>%s</h1>'
  '<div class="oC">'
  '<div class="oz-card acc c7"><p class="lead" style="margin:0 0 6px">%s</p><ul class="oz-chips">%s</ul><div class="oz-btns">%s</div></div>'
  '<div class="c5">%s</div>'
  '%s'
  '<div class="oz-card c8"><h3 style="font-size:24px">%s</h3><ol>%s</ol></div>'
  '<div class="oz-card c4"><h3 style="font-size:24px">%s</h3><ul class="v">%s</ul></div>'
  '<div class="oz-card c4"><h3 style="font-size:24px">%s</h3><ul class="v">%s</ul></div>'
  '<div class="oz-card c4"><h3 style="font-size:24px">%s</h3><ul class="t">%s</ul></div>'
  '<div class="oz-card c4"><h3 style="font-size:24px">%s</h3><p>%s</p></div>'
  '<div class="c12">%s</div>'
  '</div></div></section>') % (e(a['label']), e(a['h1a']), e(a['h1b']), e(a['h1c']), e(a['lead']), chips, btns, person_block,
    ''.join('<div class="oz-card oC-stat c3 oC-stats"><b>%s%s</b><span>%s</span></div>' % (v, (' <small style="font-size:18px">%s</small>' % u) if u else '', e(t)) for v, u, t in a['stats']),
    e(a['flT']), ''.join('<li><div><b>%s</b><span>%s</span></div></li>' % (e(t), e(p)) for t, p in steps),
    e(a['prT']), ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for t, p in prs[:3]), e(a['vaT']), ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for t, p in a['va']),
    e(a['teT']), ''.join('<li>%s</li>' % e(t) for t in a['te']), e(a['arT']), e(a['arP']), contact_card)

for k, v in VAR.items():
    out = h[:i] + '\n' + v + '\n' + h[j:]
    out = out.replace('</head>', CSS + '</head>', 1).replace('<title>', '<title>[Om oss variant %s] ' % k, 1)
    open(OUT % k, 'w', encoding='utf-8').write(out)
print('ok')
