import re, html as H
ns = {'H': H}
exec(open('/home/user/scratch/tools/about_page.py', encoding='utf-8').read(), ns)
a = ns['ABOUT']['no']; P = ns['PERSON']
SRC = '/home/user/filigrana/site2/no/om-oss.html'
h = open(SRC, encoding='utf-8').read()
i = h.index('<main id="main">') + len('<main id="main">'); j = h.index('</main>')
OUT = '/home/user/filigrana/variants/no/om-oss-K%s.html'
e = lambda s: H.escape(s, quote=False)

chips = ''.join('<li>%s</li>' % e(c) for c in a['chips'])
btns = '<a class="btn" href="kontakt.html">%s</a><a class="ghost" href="pakker.html"><span>%s</span> <span aria-hidden="true">→</span></a>' % (e(a['cta1']), e(a['cta2']))
soc = ''.join('<li><a href="%s" target="_blank" rel="noopener me">%s</a></li>' % (u, n) for n, u in (('Facebook', P['facebook']), ('Instagram', P['instagram'])) if u)
bio = ''.join('<p>%s</p>' % e(t) for t in a['peBio'])
mono = '<span class="oz-mono" aria-hidden="true">%s</span>' % P['name'][:1]
det = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(k), ('<a href="mailto:%s">%s</a>' % (v, v)) if '@' in v else (('<a href="tel:+4746369563">%s</a>' % v) if v.startswith('+47') else e(v))) for k, v in a['det'])
facts = '<dl class="ck-dl">%s</dl>' % det
person = '<div class="kO-person"><div class="top">%s<div><h2>%s</h2><p class="role">%s</p></div></div>%s<ul class="oz-soc">%s</ul></div>' % (mono, P['name'], e(a['peRole']), bio, soc)
stats = '<ul class="kO-stats">%s</ul>' % ''.join('<li><b>%s%s</b><span>%s</span></li>' % (v, (' <small>%s</small>' % u) if u else '', e(t)) for v, u, t in a['stats'])
prs = [(t, p) for _, t, p in a['pr']]
def items(lst): return '<ul class="kO-list">%s</ul>' % ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for t, p in lst)
steps = '<ol class="ck-steps">%s</ol>' % ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for t, p in a['fl'])
tech = '<ul class="kO-tags">%s</ul>' % ''.join('<li>%s</li>' % e(t) for t in a['te'])
areas = '<ul class="kO-tags">%s</ul>' % ''.join('<li>%s</li>' % e(t) for t in a['ar'])
def blk(title, inner): return '<div class="kO-blk"><h3>%s</h3>%s</div>' % (e(title), inner)
def acc(title, inner): return '<details class="pfq"><summary>%s</summary><div class="kO-in">%s</div></details>' % (e(title), inner)
hero_h1 = '<h1>%s<span class="ab-hl">%s</span>%s</h1>' % (e(a['h1a']), e(a['h1b']), e(a['h1c']))

CSS = '''<style>
.oz-mono{display:grid;place-items:center;width:84px;height:84px;border-radius:50%;background:linear-gradient(140deg,var(--accent),var(--spark));color:var(--bg);font-size:38px;font-weight:500;flex:none}
.oz-soc{list-style:none;display:flex;gap:10px;padding:0;margin:14px 0 0}.oz-soc a{display:inline-block;padding:8px 16px;border-radius:99px;border:1px solid color-mix(in srgb,var(--accent) 50%,transparent);color:inherit;text-decoration:none;font-size:14px;font-weight:500}
.oz-chips{list-style:none;display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:0}.oz-chips li{padding:6px 14px;border-radius:99px;border:1px solid rgba(255,255,255,.28);font-size:14px}
.oz-btns{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.kB{display:grid;grid-template-columns:1fr 1.25fr;border-radius:32px;overflow:hidden;border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);margin-top:12px}
.kB+.kB{margin-top:22px}.kB.rev .kB-l{order:2}.kB.rev{grid-template-columns:1.25fr 1fr}
.kB-l{padding:clamp(28px,4vw,56px);background:linear-gradient(155deg,#12303a,#0b1e26);color:#f5fafc;display:flex;flex-direction:column;gap:20px}
.kB-l h1,.kB-l h2.t{margin:0;font-weight:400;font-size:clamp(34px,4.2vw,56px);letter-spacing:-.02em;line-height:1.05}.kB-l h2.t{font-size:clamp(28px,3.2vw,42px)}.kB-l p{margin:0;color:#b9ccd4}.kB-l .lead{font-size:18px}
.kB-l .ck-dl dt{color:#8fa8b3}.kB-l .ck-dl dd{color:#f5fafc}.kB-l .ck-dl div{border-color:rgba(255,255,255,.14)}.kB-l .ck-dl a{color:#62CCD7}.kB-l .ck-steps li::before{border-color:#F2AA42;color:#F2AA42}.kB-l .ck-steps span{color:#9fb4be}.kB-l .ck-h{color:#F2AA42}
.kB-l .ghost{color:#f5fafc;border-color:rgba(255,255,255,.4);background:rgba(255,255,255,.06)}.kB-l .kO-list b{color:#f5fafc}.kB-l .kO-list span{color:#9fb4be}.kB-l .kO-tags li{border-color:rgba(255,255,255,.28);color:#dfeaee}.kB-l .kO-blk h3{color:#F2AA42}
.kB-r{padding:clamp(24px,3.5vw,48px);background:color-mix(in srgb,var(--bg) 92%,transparent);display:flex;flex-direction:column;gap:28px}
.ck-h{font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--spark);margin:0}
.ck-dl{margin:0;display:grid}.ck-dl div{display:flex;justify-content:space-between;gap:14px;padding:12px 0;border-bottom:1px solid color-mix(in srgb,var(--fg) 12%,transparent)}.ck-dl dt{color:var(--muted)}.ck-dl dd{margin:0;font-weight:500;text-align:right}.ck-dl a{color:var(--accent);text-decoration:none}
.ck-steps{list-style:none;margin:0;padding:0;display:grid;gap:14px;counter-reset:k}.ck-steps li{counter-increment:k;display:grid;grid-template-columns:34px 1fr;column-gap:14px}.ck-steps li::before{content:counter(k);grid-row:span 2;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;border:2px solid var(--accent);color:var(--accent);font-weight:700;font-size:14px}.ck-steps b{font-weight:500}.ck-steps span{color:var(--muted);font-size:15px}
.kO-person .top{display:flex;gap:18px;align-items:center;margin-bottom:12px}.kO-person h2{margin:0;font-weight:400;font-size:30px;letter-spacing:-.01em}.kO-person .role{margin:2px 0 0;color:var(--spark);font-weight:600;font-size:14px;letter-spacing:.04em}.kO-person p{margin:0 0 10px;color:var(--muted);line-height:1.6}
.kO-stats{list-style:none;display:grid;grid-template-columns:repeat(2,1fr);gap:12px;padding:0;margin:0}.kO-stats li{padding:16px 18px;border-radius:18px;border:1px solid color-mix(in srgb,var(--accent) 40%,transparent);background:color-mix(in srgb,var(--accent) 7%,transparent)}.kO-stats b{display:block;font-weight:400;font-size:34px;letter-spacing:-.02em;color:var(--accent)}.kO-stats small{font-size:16px}.kO-stats span{color:var(--muted);font-size:14px}
.kO-list{list-style:none;margin:0;padding:0;display:grid;gap:14px}.kO-list li{display:grid;gap:2px}.kO-list b{font-weight:500;font-size:17px}.kO-list span{color:var(--muted);font-size:15px;line-height:1.5}
.kO-tags{list-style:none;display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:0}.kO-tags li{padding:6px 13px;border-radius:99px;border:1px solid color-mix(in srgb,var(--accent) 45%,transparent);font-size:14px}
.kO-blk h3{margin:0 0 14px;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--spark)}
.kO-in{padding:0 0 18px;color:var(--muted)}
.kS{display:grid;grid-template-columns:minmax(300px,.8fr) 1.4fr;border-radius:32px;border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);margin-top:12px;align-items:stretch}
.kS .kB-l{position:sticky;top:96px;align-self:start;border-radius:32px 0 0 32px;min-height:calc(100vh - 140px)}.kS .kB-r{gap:34px;border-radius:0 32px 32px 0}
.kO-sep{border-top:1px solid color-mix(in srgb,var(--fg) 12%,transparent);padding-top:28px}
@media(max-width:900px){.kB,.kB.rev,.kS{grid-template-columns:1fr}.kB.rev .kB-l{order:0}.kS .kB-l{position:static;border-radius:32px 32px 0 0;min-height:0}.kS .kB-r{border-radius:0 0 32px 32px}}
</style>'''
VAR = {}
# A: ett stort kontakt-lignende panel + detaljer under
VAR['A'] = ('<section class="s page-first" data-form="drift"><div class="wrap"><div class="kB"><div class="kB-l"><div><p class="ck-h">%s</p>%s</div><p class="lead">%s</p><ul class="oz-chips">%s</ul><div class="oz-btns">%s</div>%s</div>'
            '<div class="kB-r">%s%s</div></div>'
            '<div class="kB rev"><div class="kB-l"><p class="ck-h">%s</p><h2 class="t">%s</h2>%s</div><div class="kB-r">%s%s</div></div></div></section>') % (
    e(a['label']), hero_h1, e(a['lead']), chips, btns, facts, person, stats,
    e(a['flL']), e(a['flT']), steps, blk(a['prT'], items(prs)), blk(a['vaT'], items(a['va'])) + blk(a['teT'], tech) + blk(a['arT'], '<p style="color:var(--muted);margin:0 0 10px">%s</p>%s' % (e(a['arP']), areas)))
# B: tre rammer, vekslende mørk/lys
VAR['B'] = ('<section class="s page-first" data-form="drift"><div class="wrap">'
            '<div class="kB"><div class="kB-l"><div><p class="ck-h">%s</p>%s</div><p class="lead">%s</p><ul class="oz-chips">%s</ul><div class="oz-btns">%s</div></div><div class="kB-r">%s</div></div>'
            '<div class="kB rev"><div class="kB-l"><p class="ck-h">%s</p><h2 class="t">%s</h2></div><div class="kB-r">%s</div></div>'
            '<div class="kB"><div class="kB-l"><p class="ck-h">%s</p><h2 class="t">%s</h2>%s</div><div class="kB-r"><div class="kO-blk"><h3>%s</h3>%s</div><div class="kO-blk"><h3>%s</h3>%s</div><div class="kO-blk"><h3>%s</h3><p style="color:var(--muted);margin:0 0 10px">%s</p>%s</div></div></div>'
            '<div class="kB rev"><div class="kB-l"><p class="ck-h">%s</p><h2 class="t">%s</h2><p>%s</p><div class="oz-btns"><a class="btn" href="kontakt.html">%s</a></div></div><div class="kB-r">%s</div></div></div></section>') % (
    e(a['label']), hero_h1, e(a['lead']), chips, btns, person + stats,
    e(a['prL']), e(a['prT']), items(prs),
    e(a['flL']), e(a['flT']), steps, e(a['vaT']), items(a['va']), e(a['teT']), tech, e(a['arT']), e(a['arP']), areas,
    e(a['ctL']), e(a['ctT']), e(a['ctP']), e(a['ctB']), facts)
# C: sticky mørk side + lang lys kolonne
VAR['C'] = ('<section class="s page-first" data-form="drift"><div class="wrap"><div class="kS"><div class="kB-l"><div><p class="ck-h">%s</p>%s</div><p class="lead">%s</p>%s<div class="oz-btns">%s</div></div>'
            '<div class="kB-r">%s%s<div class="kO-sep">%s</div><div class="kO-sep">%s</div><div class="kO-sep">%s</div><div class="kO-sep">%s</div></div></div></div></section>') % (
    e(a['label']), hero_h1, e(a['lead']), facts, btns, person, stats,
    blk(a['prT'], items(prs)), blk(a['flT'], steps), blk(a['vaT'], items(a['va'])), blk(a['arT'], '<p style="color:var(--muted);margin:0 0 10px">%s</p>%s%s' % (e(a['arP']), areas, '<div style="margin-top:16px">%s</div>' % tech)))
for k, v in VAR.items():
    out = h[:i] + '\n' + v + '\n' + h[j:]
    out = out.replace('</head>', CSS + '</head>', 1).replace('<title>', '<title>[Om oss ny %s] ' % k, 1)
    open(OUT % k, 'w', encoding='utf-8').write(out)
print('ok')
