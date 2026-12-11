# Pakker-siden (variant A): tre kort + «Andre behov» + sammenleggbare detaljer. Kjøres i build2.py (bruker D, PK, _selbar, H).
_paytog = '<script>(function(){var s=document.getElementById("pricing");if(!s)return;var b=s.querySelectorAll(".pk-mode button");function set(m){s.setAttribute("data-pay",m);b.forEach(function(x){var on=x.getAttribute("data-pay")===m;x.setAttribute("aria-selected",on);x.tabIndex=on?0:-1})}b.forEach(function(x){x.addEventListener("click",function(){set(x.getAttribute("data-pay"))})});if(location.hash==="#12"||/[?&]pay=m/.test(location.search))set("m")})();</script>'

def packages_page(l):
    d = D[l]; t = PK[l]
    e = lambda s: H.escape(s, quote=False)
    li = lambda keys: ''.join('<li>%s</li>' % e(d[k]) for k in keys)
    def card(sel, nm, price, desc, keys, btnk, pop=False, per=False, inst=None, mon=None):
        unit = ('kr' if l == 'no' else 'NOK') + ('/mnd' if per and l == 'no' else ('/mo' if per else ''))
        badge = '<span class="pv-badge">%s</span>' % e(d['rnRec']) if pop else ''
        return ('<article class="pv-card%s">%s<h3>%s</h3><div class="pv-price"><b class="pv-full">%s</b><span class="pv-full">%s · %s</span><b class="pv-mon">%s</b><span class="pv-mon">%s · %s</span></div>%s<p>%s</p><ul>%s</ul>'
                '<a class="%s" href="#contact?pkg=%s" data-sel="%s"><span>%s</span></a></article>') % (' pop' if pop else '', badge, e(nm), price, unit, e(d['hsU']), mon, ('kr/mnd' if l == 'no' else 'NOK/mo'), e(d['hsU']), (('<p class="pv-inst pv-full">%s</p><p class="pv-inst pv-mon">%s</p>') % (e(d[inst]), e(d['pvTot'] + ' ' + price + (' kr' if l == 'no' else ' NOK') + ' · ' + d['pvTot2']))) if inst else '', e(desc), li(keys), 'btn' if pop else 'ghost', sel, sel, e(d[btnk]))
    buy = [card('start', d['pn1'], '14 900', d['pd1'], ['p1a', 'p1b', 'p1e', 'p1f', 'p1d'], 'pc1', inst='pInst1', mon='1 242'),
           card('growth', d['pn2'], '24 900', d['pd2'], ['pvAll1', 'p2d', 'p2b2', 'p2e', 'p2f'], 'pc2', True, inst='pInst2', mon='2 075'),
           card('complete', d['pn3'], '34 900', d['pd3'], ['pvAll2', 'p3d', 'p3c', 'p3e', 'p3f', 'p3g'], 'pc3', inst='pInst3', mon='2 908')]
    oth = ''.join('<a href="#contact?pkg=%s" data-sel="%s" data-keep="1"><b>%s</b><em>%s</em><span>%s</span></a>' % (s, s, e(d[n]), e(d[p]), e(d[ds])) for s, n, p, ds in
                  (('redesign', 'rds1', 'pvO1p', 'pvO1d'), ('redesignplus', 'rds2', 'pvO2p', 'pvO2d'), ('shop', 'sh1', 'pvO3p', 'pvO3d')))
    sup = '<div class="pv-sup">' + ''.join('<div><b>%s</b><em>%s %s</em><br>%s<br><a class="ghost" href="#contact?support=%s" data-sup="%s"><span>%s</span></a></div>' % (
        e(d['sn%d' % n]), p, e(d['pvMo']) if False else ('kr/mnd' if l == 'no' else 'NOK/mo'), e(d['pvS%d' % n]), k, k, e(d['sb%d' % n])) for n, p, k in ((1, '490', 'basic'), (2, '1 490', 'standard'), (3, '3 490', 'premium'))) + '</div>'
    ex = '<dl class="pv-rows" id="extra-services">' + ''.join('<div><dt>%s<br><small style="color:var(--muted)">%s</small></dt><dd>%s</dd></div>' % (e(a), e(b), e(c)) for a, b, c in t['xRows']) + '</dl>'
    ni = '<dl class="pv-rows">' + ''.join('<div><dt>%s</dt><dd style="color:var(--muted);font-weight:400;text-align:right">%s</dd></div>' % (e(a), e(b)) for a, b in t['nItems']) + '</dl>'
    fq = ''.join('<p><b style="color:var(--fg)">%s</b><br>%s</p>' % (e(d['pf%d' % i]), e(d['pa%d' % i])) for i in range(1, 7))
    acc = lambda ttl, inner, idd='': '<details%s><summary>%s</summary><div class="in">%s</div></details>' % ((' id="%s"' % idd) if idd else '', e(ttl), inner)
    tabs = ('<div class="pk-mode pv-seg" role="tablist" aria-label="%s"><button type="button" role="tab" id="md-full" aria-selected="false" data-pay="f" tabindex="-1">%s</button>'
            '<button type="button" role="tab" id="md-mon" aria-selected="true" data-pay="m">%s</button></div>') % (e(d['mdAria']), e(d['mdFull']), e(d['mdMon']))
    usp = '<ul class="pv-usp">' + ''.join('<li>%s</li>' % e(d['pvU%d' % n]) for n in (1, 2, 3, 4)) + '</ul>'
    return ('<section class="s page-first pv-wrap" id="pricing" data-pay="m" data-form="drift"><div class="wrap"><div class="pv-hero"><div><p class="label">%s</p><h1 class="h2">%s</h1><p class="lead wide">%s</p>%s</div>' + usp.replace('%', '%%') + '</div>'
            '<div id="mode-buy" role="tabpanel" aria-labelledby="md-buy"><div class="pv-cards" id="plans">%s</div><p class="v-lbl" style="margin:36px 0 0">%s</p><div class="pv-more">%s</div></div>'
            '<div class="pv-acc">%s%s%s%s</div>'
            '<div class="v-cta pv-ctad" style="margin-top:44px"><div><b>%s</b><span>%s</span></div><a class="btn" href="#contact">%s</a></div></div></section>') % (
            e(d['pkL']), e(d['pkT']), e(d['pvLead']), tabs, ''.join(buy), e(d['pvOth']), oth,
            acc(d['pvAccS'], sup, 'support-plans'), acc(d['pvAccX'], ex), acc(d['pvAccN'], ni), acc(d['pvAccF'], fq), e(d['pvCtaH']), e(d['pvCtaP']), e(d['pvCtaB'])) + _selbar + _paytog
