import re, html as H
ns = {'H': H}
exec(open('/home/user/scratch/tools/about_page.py', encoding='utf-8').read(), ns)
a = ns['ABOUT']['no']; P = ns['PERSON']
SRC = '/home/user/filigrana/site2/no/om-oss.html'
h = open(SRC, encoding='utf-8').read()
i = h.index('<main id="main">') + len('<main id="main">'); j = h.index('</main>')
OUT = '/home/user/filigrana/variants/no/om-oss-P%s.html'
e = lambda s: H.escape(s, quote=False)

btns = '<a class="btn" href="kontakt.html">%s</a><a class="ghost" href="pakker.html"><span>%s</span> <span aria-hidden="true">→</span></a>' % (e(a['cta1']), e(a['cta2']))
soc = ''.join('<li><a href="%s" target="_blank" rel="noopener me">%s</a></li>' % (u, n) for n, u in (('Facebook', P['facebook']), ('Instagram', P['instagram'])) if u)
bio = ''.join('<p>%s</p>' % e(t) for t in a['peBio'])
mono = '<span class="oz-mono" aria-hidden="true">%s</span>' % P['name'][:1]
person_inner = '<div class="op-top">%s<div><b>%s</b><span>%s</span></div></div>%s<ul class="op-soc">%s</ul>' % (mono, P['name'], e(a['peRole']), bio, soc)
usp = lambda items: '<ul class="pv-usp">%s</ul>' % ''.join('<li>%s</li>' % e(t) for t in items)
FACTS = ['Bryne, Rogaland · Org.nr. 938 905 347', 'Norsk og engelsk', 'Alt skjer på nett, uten møter', 'Svar innen én virkedag']
def hero(inner_right=None):
    return ('<div class="pv-hero"><div><p class="label">%s</p><h1 class="h2">%s<span class="ab-hl">%s</span>%s</h1><p class="lead wide">%s</p><div class="op-btns">%s</div></div>%s</div>') % (
        e(a['label']), e(a['h1a']), e(a['h1b']), e(a['h1c']), e(a['lead']), btns, inner_right if inner_right is not None else usp(FACTS))
def card(title, inner, pop=False, cls=''):
    return '<article class="pv-card%s%s"><h3>%s</h3>%s</article>' % (' pop' if pop else '', (' ' + cls) if cls else '', e(title), inner)
def bullets(lst): return '<ul>%s</ul>' % ''.join('<li><span><b>%s</b><br>%s</span></li>' % (e(t), e(p)) for t, p in lst)
prs = [(t, p) for _, t, p in a['pr']]
steps = '<ol class="ck-steps op-steps">%s</ol>' % ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for t, p in a['fl'])
tags = lambda lst: '<ul class="kO-tags">%s</ul>' % ''.join('<li>%s</li>' % e(t) for t in lst)
stat_cards = '<div class="pv-cards op-stats">%s</div>' % ''.join('<article class="pv-card"><h3>%s</h3><div class="pv-price"><b>%s</b><span>%s</span></div></article>' % (e(t), v, e(u)) for v, u, t in a['stats'])
more = lambda items: '<div class="pv-more">%s</div>' % ''.join('<a href="%s"><b>%s</b><em>%s</em><span>%s</span></a>' % (hr, e(n), e(m), e(d)) for hr, n, m, d in items)
acc = lambda t, inner: '<details><summary>%s</summary><div class="in">%s</div></details>' % (e(t), inner)
det = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(k), ('<a href="mailto:%s">%s</a>' % (v, v)) if '@' in v else (('<a href="tel:+4746369563">%s</a>' % v) if v.startswith('+47') else e(v))) for k, v in a['det'])
det_html = '<dl class="pv-rows">%s</dl>' % det
cta = '<div class="v-cta pv-ctad" style="margin-top:44px"><div><b>%s</b><span>%s</span></div><a class="btn" href="kontakt.html">%s</a></div>' % (e(a['ctT']), e(a['ctP']), e(a['ctB']))
wrap = lambda body: '<section class="s page-first pv-wrap" data-form="drift"><div class="wrap">%s</div></section>' % body

CSS = '''<style>
.oz-mono{display:grid;place-items:center;width:72px;height:72px;border-radius:50%;background:linear-gradient(140deg,#62CCD7,#F2AA42);color:#0e222d;font-size:34px;font-weight:600;flex:none}
.op-btns{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:22px}.pv-hero .ghost{color:#f5fafc;border-color:rgba(255,255,255,.4);background:rgba(255,255,255,.06)}
.op-top{display:flex;gap:16px;align-items:center;margin-bottom:6px}.op-top b{display:block;font-weight:500;font-size:24px;color:inherit;letter-spacing:-.01em}.op-top div span{color:var(--spark);font-weight:600;font-size:14px;letter-spacing:.04em}
.pv-card.pop .op-top div span,.pv-hero .op-top div span{color:#F2AA42}.op-soc li::before{content:none!important;display:none!important}.op-stats{grid-template-columns:repeat(4,1fr)!important}@media(max-width:900px){.op-stats{grid-template-columns:1fr 1fr!important}}.op-soc{list-style:none;display:flex;gap:10px;padding:0;margin:10px 0 0}.op-soc a{display:inline-block;padding:8px 16px;border-radius:99px;border:1px solid currentColor;color:inherit;text-decoration:none;font-size:14px;font-weight:500;opacity:.9}
.pv-card>p{line-height:1.6}
.pv-card li b{font-weight:600}.pv-card li span{display:block}
.pv-card.pop .ck-steps li::before{border-color:#F2AA42;color:#F2AA42}.pv-card.pop .ck-steps span{color:#9fb4be}
.op-steps b{font-weight:500}.op-stats{margin-top:22px}.op-stats .pv-card{padding:22px 24px;gap:6px}.op-stats .pv-price b{font-size:clamp(34px,3.6vw,48px);color:var(--accent)}.op-stats .pv-price span{max-width:22ch}
.pv-hero .op-person{display:flex;flex-direction:column;gap:6px;color:#dfeaee}.pv-hero .op-person p{color:#b9ccd4;margin:0 0 8px;line-height:1.55}
.kO-tags{list-style:none;display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:0}.kO-tags li{padding:6px 13px;border-radius:99px;border:1px solid color-mix(in srgb,var(--accent) 45%,transparent);font-size:14px}
.pv-card.pop .kO-tags li{border-color:rgba(255,255,255,.3);color:#dfeaee}
.op-2{display:grid;grid-template-columns:repeat(2,1fr);gap:22px;margin-top:22px}.op-3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:28px}
.pv-card.alt{border-top-color:var(--spark)}.pv-card.alt h3{color:var(--spark)}
@media(max-width:900px){.op-2,.op-3{grid-template-columns:1fr}}
</style>'''
VAR = {}
# A: som Pakker: hero + tre kort + tonede kort + akkordion + CTA
VAR['A'] = wrap(hero() + '<div class="pv-cards">%s%s%s</div>' % (
    card(a['prT'], bullets(prs)), card(a['peL'], person_inner, pop=True), card(a['flT'], steps)) +
    '<p class="v-lbl" style="margin:36px 0 0">%s</p>' % e(a['vaT']) +
    more([('kontakt.html', n, '', d) for n, d in a['va']]) +
    '<div class="pv-acc">%s%s%s</div>' % (acc(a['teT'], tags(a['te'])), acc(a['arT'], '<p>%s</p>%s' % (e(a['arP']), tags(a['ar']))), acc(a['ctL'], det_html)) + cta)
# B: person i hero, tall-kort, to kolonner
VAR['B'] = wrap(hero('<div class="op-person">%s</div>' % person_inner) + stat_cards +
    '<div class="op-2"><div><p class="v-lbl" style="margin:12px 0 14px">%s</p><div class="op-2" style="margin-top:0">%s</div></div>%s</div>' % (
        e(a['prT']), ''.join(card(t, '<p>%s</p>' % e(p), cls='alt' if k % 2 else '') for k, (t, p) in enumerate(prs)), card(a['flT'], steps, pop=True)) +
    '<div class="pv-acc">%s%s%s</div>' % (acc(a['vaT'], bullets(a['va'])), acc(a['teT'], tags(a['te'])), acc(a['arT'], '<p>%s</p>%s' % (e(a['arP']), tags(a['ar'])))) + cta)
# C: alt i kort, prosess som akkordion
VAR['C'] = wrap(hero() + '<div class="pv-cards">%s%s%s</div>' % (
    card(a['peL'], person_inner, pop=True), card(a['prT'], bullets(prs)), card(a['vaT'], bullets(a['va']))) +
    stat_cards +
    '<p class="v-lbl" style="margin:36px 0 0">%s</p>' % e(a['arL']) +
    more([('pakker.html', a['teT'], '', ', '.join(a['te'][:3])), ('kontakt.html', a['arT'], '', a['arP'][:90] + '…'), ('kontakt.html', a['ctL'], a['det'][1][1], a['ctP'])]) +
    '<div class="pv-acc">%s%s</div>' % (acc(a['flT'], steps), acc(a['ctL'], det_html)) + cta)
for k, v in VAR.items():
    out = h[:i] + '\n' + v + '\n' + h[j:]
    out = out.replace('</head>', CSS + '</head>', 1).replace('<title>', '<title>[Om oss Pakker-stil %s] ' % k, 1)
    open(OUT % k, 'w', encoding='utf-8').write(out)
print('ok')
