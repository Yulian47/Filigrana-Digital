import re
SRC = '/home/user/filigrana/site2/no/pakker.html'
h = open(SRC, encoding='utf-8').read()
i = h.index('<main id="main">') + len('<main id="main">'); j = h.index('</main>')
OUT = '/home/user/filigrana/variants/no/pakker-%s.html'

BUY = [
 dict(id='start', n='Start', p='14 900', d='En profesjonell nettside som gjør bedriften synlig.', f=['Nettside for PC, nettbrett og mobil', 'Rask og bygget for å bli funnet i søk', 'Kontaktskjema til e-posten din', 'Opplæring i CMS: oppdater selv', 'Dine tekster og bilder, én designrevisjon']),
 dict(id='growth', n='Vekst', p='24 900', d='Tydelige budskap som viser hvorfor kundene bør velge deg.', pop=1, f=['Alt i Start', 'Tekster skrevet for deg', 'Plan for å bli funnet på Google og i AI-søk', 'Skisser tegnet for hånd før koding', 'Google Search Console satt opp']),
 dict(id='complete', n='Komplett', p='34 900', d='Nettside og annonser som henter nye kunder.', f=['Alt i Vekst', 'Meta-kampanje satt opp i din konto', 'Tre annonsedesign og landingsside', 'Sporing av henvendelser', 'Første måned fulgt opp med rapport']),
]
OTHER = [
 dict(n='Redesign Mini', p='fra 14 900', d='Ny drakt for dagens nettside, opptil 5 sider, med omdirigeringer og SEO-sjekk.'),
 dict(n='Redesign Pluss', p='fra 24 900', d='Opptil 10 sider, tekster skrevet om og SEO-plan.'),
 dict(n='Nettbutikk', p='fra 34 900', d='Shopify med opptil 30 produkter, Vipps og Klarna.'),
]
RENT = [
 dict(n='Starter', p='499', d='Enkel nettside for å være synlig på nett.', f=['Opptil 3 sider, responsivt design', 'Kontaktskjema og grunnleggende SEO', 'Hosting, SSL og støtte', '30 minutter endringer i måneden', '24 måneder, eller 12 med 1 990 kr oppstart']),
 dict(n='Business', p='990', d='Komplett nettside som skal vinne kunder.', pop=1, f=['Opptil 5 sider, tilpasset mal', 'Google Maps og Google Business Profile', 'Prioritert støtte', '60 minutter endringer i måneden', '12 måneder minimum']),
 dict(n='Premium', p='1 790', d='Utvidet nettside med jevnlig hjelp.', f=['Opptil 10 sider, skreddersydd design', 'Avansert SEO, galleri og skjemaer', 'To språkversjoner', '120 minutter endringer i måneden', '12 måneder minimum']),
]
SUP = [('Trygg', '490', 'Hosting, sikkerhet og sikkerhetskopier. 30 min i måneden.'), ('Aktiv', '1 490', 'Fast tid til forbedringer og månedsrapport. 2 timer.'), ('Proff', '3 490', 'Prioritert hjelp og kvartalsvis SEO-sjekk. 5 timer.')]
EXTRAS = [('Ekstra side', '750 kr'), ('Ekstra språkversjon', 'fra 1 500 kr'), ('Tekster', '900 kr per side'), ('SEO-oppsett (engangs)', '3 900 kr'), ('Løpende SEO', '1 990 / 3 990 kr per måned'), ('Google Business Profile', '1 500 kr'), ('Logo og profil', 'fra 7 900 kr'), ('Ekstra time', '950 kr')]
NOTINC = [('Domene', 'Navn og årsavgift, registrert i ditt navn.'), ('Lisenser', 'Shopify, plugins og betalte verktøy.'), ('Bilder og video', 'Fotografering og stockbilder.'), ('Oversettelser', 'Kan kjøpes som tillegg.'), ('Annonsebudsjett', 'Betales direkte til Meta eller Google.')]
FAQ = [('Hva er forskjellen på å kjøpe og å leie?', 'Ved kjøp betaler du en fast engangspris og eier nettsiden. Ved leie betaler du månedlig fra 499 kr, med hosting, SSL og støtte inkludert.'),
       ('Hva skjer etter at nettsiden er lansert?', 'Du får gratis støtte de første 30 dagene. Deretter kan du velge en driftspakke uten binding.'),
       ('Hvor lang tid tar det?', 'Vanligvis 2–4 uker fra vi har mottatt briefen din.')]

CSS = '''<style>
.pv-wrap{padding-bottom:40px}
.pv-seg{display:inline-flex;padding:5px;border-radius:99px;background:color-mix(in srgb,var(--fg) 8%,transparent);gap:2px;margin:22px 0 0}
.pv-seg button{border:0;background:none;color:var(--fg);font:600 15px var(--font);padding:12px 24px;border-radius:99px;cursor:pointer;min-height:46px}
.pv-seg button[aria-selected=true]{background:var(--accent);color:var(--bg)}
.pv-panel[hidden]{display:none}
.pv-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:34px;align-items:stretch}
.pv-card{position:relative;display:flex;flex-direction:column;gap:14px;padding:30px 28px;border-radius:28px;border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);background:color-mix(in srgb,var(--bg) 78%,transparent);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.pv-card.pop{border-color:var(--accent);box-shadow:0 30px 70px -40px color-mix(in srgb,var(--accent) 80%,transparent)}
.pv-badge{position:absolute;top:-13px;left:28px;background:var(--spark);color:#0e222d;font:700 12px var(--font);letter-spacing:.1em;text-transform:uppercase;padding:6px 14px;border-radius:99px}
.pv-card h3{margin:0;font-weight:500;font-size:22px}
.pv-price{display:flex;align-items:baseline;gap:8px}.pv-price b{font-weight:400;font-size:clamp(38px,4vw,54px);letter-spacing:-.03em}.pv-price span{color:var(--muted);font-size:14px}
.pv-card>p{margin:0;color:var(--muted);font-size:15px;line-height:1.5}
.pv-card ul{list-style:none;margin:6px 0 10px;padding:0;display:grid;gap:10px}.pv-card li{display:flex;gap:10px;font-size:15px;line-height:1.4}.pv-card li::before{content:"✓";color:var(--accent);font-weight:700;flex:none}
.pv-card .btn,.pv-card .ghost{margin-top:auto;justify-content:center}
.pv-more{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:22px}
.pv-more a{display:flex;flex-direction:column;gap:4px;padding:18px 22px;border-radius:20px;border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);color:inherit;text-decoration:none;transition:border-color .2s,transform .2s}.pv-more a:hover{border-color:var(--accent);transform:translateY(-2px)}
.pv-more b{font-weight:500;font-size:18px}.pv-more em{font-style:normal;color:var(--accent);font-weight:600}.pv-more span{color:var(--muted);font-size:14px}
.pv-acc{margin-top:40px;display:grid;gap:12px}
.pv-acc details{border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);border-radius:20px;background:color-mix(in srgb,var(--bg) 70%,transparent);overflow:hidden}
.pv-acc summary{cursor:pointer;list-style:none;padding:20px 24px;font-weight:500;font-size:19px;display:flex;justify-content:space-between;align-items:center;gap:16px}.pv-acc summary::-webkit-details-marker{display:none}
.pv-acc summary::after{content:"+";font-size:26px;color:var(--accent);line-height:1}.pv-acc details[open] summary::after{content:"–"}
.pv-acc .in{padding:0 24px 22px;color:var(--muted)}
.pv-sup{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.pv-sup div{padding:16px 18px;border-radius:16px;background:color-mix(in srgb,var(--fg) 5%,transparent)}.pv-sup b{display:block;color:var(--fg);font-weight:500;font-size:18px}.pv-sup em{font-style:normal;color:var(--accent);font-weight:600}
.pv-rows{margin:0;display:grid}.pv-rows div{display:flex;justify-content:space-between;gap:16px;padding:12px 0;border-bottom:1px solid color-mix(in srgb,var(--fg) 12%,transparent)}.pv-rows dt{color:var(--fg)}.pv-rows dd{margin:0;color:var(--accent);font-weight:600;text-align:right}
.pv-note{margin-top:22px;color:var(--muted);font-size:14px}
/* B: matrix */
.pm-wrap{overflow-x:auto;margin-top:30px;border-radius:24px;border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);background:color-mix(in srgb,var(--bg) 80%,transparent)}
table.pm{width:100%;min-width:640px;border-collapse:collapse;font-size:15.5px}
.pm th,.pm td{padding:14px 18px;text-align:center;border-top:1px solid color-mix(in srgb,var(--fg) 10%,transparent)}
.pm thead th{border-top:0;vertical-align:top;padding:26px 14px 22px}
.pm thead .nm{font-size:21px;font-weight:500;display:block}.pm thead .pr{display:block;font-size:30px;letter-spacing:-.02em;margin:6px 0 12px}.pm thead .pr small{font-size:13px;color:var(--muted);letter-spacing:0}
.pm thead .pop{background:color-mix(in srgb,var(--accent) 10%,transparent)}
.pm tbody th{text-align:left;font-weight:400;color:var(--soft,var(--fg))}.pm tbody td.pop{background:color-mix(in srgb,var(--accent) 6%,transparent)}
.pm .y{color:var(--accent);font-weight:700}.pm .n{color:var(--muted);opacity:.5}
.pm tr.grp th{text-align:left;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--spark);background:color-mix(in srgb,var(--fg) 4%,transparent);padding:10px 18px}
.pm td:first-child,.pm th:first-child{position:sticky;left:0}
/* C: wizard */
.pw-pick{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:30px}
.pw-pick button{text-align:left;padding:24px;border-radius:24px;border:1.5px solid color-mix(in srgb,var(--fg) 16%,transparent);background:color-mix(in srgb,var(--bg) 78%,transparent);color:var(--fg);font:inherit;cursor:pointer;display:flex;flex-direction:column;gap:6px;transition:border-color .2s,background-color .2s}
.pw-pick button:hover{border-color:var(--accent)}.pw-pick button[aria-selected=true]{border-color:var(--accent);background:color-mix(in srgb,var(--accent) 10%,var(--bg))}
.pw-pick b{font-weight:500;font-size:22px}.pw-pick span{color:var(--muted);font-size:15px}.pw-pick em{font-style:normal;color:var(--accent);font-weight:600;margin-top:6px}
.pw-stage{margin-top:26px}
.pw-grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}
.pw-step{display:flex;align-items:center;gap:12px;margin:34px 0 0;color:var(--muted)}.pw-step b{display:grid;place-items:center;width:30px;height:30px;border-radius:50%;border:2px solid var(--accent);color:var(--accent);font-size:13px}
@media(max-width:900px){.pv-cards,.pv-more,.pv-sup,.pw-pick,.pw-grid2{grid-template-columns:1fr}.pv-seg button{padding:12px 16px}}
</style>'''
JS = '''<script>(function(){document.querySelectorAll('[data-tabs]').forEach(function(g){var bs=[].slice.call(g.querySelectorAll('[role=tab],[data-tab]'));function show(id){bs.forEach(function(b){var on=b.getAttribute('data-tab')===id;b.setAttribute('aria-selected',on?'true':'false')});document.querySelectorAll('[data-panel]').forEach(function(p){if(p.getAttribute('data-group')===g.getAttribute('data-tabs'))p.hidden=p.getAttribute('data-panel')!==id})}bs.forEach(function(b){b.addEventListener('click',function(){show(b.getAttribute('data-tab'))})})})})();</script>'''

def card(c, cta='Velg ' , unit='eks. mva.', per=''):
    pop = ' pop' if c.get('pop') else ''
    badge = '<span class="pv-badge">Anbefalt</span>' if c.get('pop') else ''
    btn = '<a class="%s" href="kontakt.html">%s%s</a>' % ('btn' if c.get('pop') else 'ghost', cta, c['n'])
    return '<article class="pv-card%s">%s<h3>%s</h3><div class="pv-price"><b>%s</b><span>kr%s · %s</span></div><p>%s</p><ul>%s</ul>%s</article>' % (pop, badge, c['n'], c['p'], per, unit, c['d'], ''.join('<li>%s</li>' % f for f in c['f']), btn)

def acc(title, inner, open_=False):
    return '<details%s><summary>%s</summary><div class="in">%s</div></details>' % (' open' if open_ else '', title, inner)
SUPH = '<div class="pv-sup">' + ''.join('<div><b>%s</b><em>%s kr/mnd</em><br>%s</div>' % s for s in SUP) + '</div>'
EXH = '<dl class="pv-rows">' + ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % e for e in EXTRAS) + '</dl>'
NIH = '<dl class="pv-rows">' + ''.join('<div><dt>%s</dt><dd style="color:var(--muted);font-weight:400">%s</dd></div>' % e for e in NOTINC) + '</dl>'
FAQH = ''.join('<p><b style="color:var(--fg)">%s</b><br>%s</p>' % q for q in FAQ)
CTA = '<div class="v-cta" style="margin-top:44px"><div><b>Usikker på hva du trenger?</b><span>Send en kort forespørsel, så foreslår vi pakke og fast pris.</span></div><a class="btn" href="kontakt.html">Send en forespørsel</a></div>'
LEAD = 'Alle priser er eksklusive mva. Halvparten betales ved signering og resten ved lansering. Ingen skjulte kostnader.'

VAR = {}
# A: tre kort + sammenleggbare detaljer
VAR['A'] = '<section class="s page-first pv-wrap" data-form="drift"><div class="wrap">' \
  '<p class="label">Pakker</p><h1 class="h2">Velg nettsidepakke. Faste priser.</h1><p class="lead wide">' + LEAD + '</p>' \
  '<div class="pv-seg" role="tablist" data-tabs="a"><button role="tab" data-tab="buy" aria-selected="true">Kjøp</button><button role="tab" data-tab="rent" aria-selected="false">Leie</button></div>' \
  '<div data-panel="buy" data-group="a"><div class="pv-cards">' + ''.join(card(c) for c in BUY) + '</div>' \
  '<p class="v-lbl" style="margin:36px 0 0">Andre behov</p><div class="pv-more">' + ''.join('<a href="kontakt.html"><b>%s</b><em>%s kr</em><span>%s</span></a>' % (o['n'], o['p'], o['d']) for o in OTHER) + '</div></div>' \
  '<div data-panel="rent" data-group="a" hidden><div class="pv-cards">' + ''.join(card(c, per=' / mnd') for c in RENT) + '</div></div>' \
  '<div class="pv-acc">' + acc('Driftspakker etter lansering (Trygg, Aktiv, Proff)', SUPH) + acc('Tillegg og priser', EXH) + acc('Hva er ikke inkludert?', NIH) + acc('Vanlige spørsmål', FAQH) + '</div>' + CTA + '</div></section>'

# B: sammenligningstabell som hovedkomponent
def mrow(label, vals, pops):
    cells = ''
    for k, v in enumerate(vals):
        c = ' class="pop"' if pops[k] else ''
        if v == 1: cells += '<td%s><span class="y">✓</span></td>' % c
        elif v == 0: cells += '<td%s><span class="n">–</span></td>' % c
        else: cells += '<td%s>%s</td>' % (c, v)
    return '<tr><th scope="row">%s</th>%s</tr>' % (label, cells)
def matrix(cols, rows, pops, per=''):
    head = '<tr><th></th>' + ''.join('<th class="%s"><span class="nm">%s</span><span class="pr">%s <small>kr%s</small></span><a class="%s" href="kontakt.html">Velg</a></th>' % ('pop' if pops[k] else '', c['n'], c['p'], per, 'btn' if pops[k] else 'ghost') for k, c in enumerate(cols)) + '</tr>'
    body = ''
    for r in rows:
        body += '<tr class="grp"><th colspan="%d">%s</th></tr>' % (len(cols) + 1, r[0]) if r[0] else ''
        for lab, vals in r[1]: body += mrow(lab, vals, pops)
    return '<div class="pm-wrap"><table class="pm"><thead>%s</thead><tbody>%s</tbody></table></div>' % (head, body)
BUYM = matrix(BUY, [('Grunnpakke', [('Nettside for PC, nettbrett og mobil', (1, 1, 1)), ('Rask og bygget for å bli funnet i søk', (1, 1, 1)), ('Kontaktskjema til e-posten din', (1, 1, 1)), ('Opplæring i CMS: oppdater selv', (1, 1, 1))]),
   ('Innhold og synlighet', [('Tekster', ('Du leverer', 'Skrevet for deg', 'Skrevet for deg')), ('Plan for Google og AI-søk', (0, 1, 1)), ('Skisser tegnet for hånd', (0, 1, 1)), ('Google Search Console satt opp', (0, 1, 1))]),
   ('Annonser', [('Meta-kampanje i din konto', (0, 0, 1)), ('Tre annonsedesign og landingsside', (0, 0, 1)), ('Sporing av henvendelser', (0, 0, 1)), ('Første måned fulgt opp med rapport', (0, 0, 1))]),
   ('Levering', [('Leveringstid', ('2–3 uker', '2–4 uker', '2–4 uker'))])], (0, 1, 0))
RENTM = matrix(RENT, [('Omfang', [('Antall sider', ('Opptil 3', 'Opptil 5', 'Opptil 10')), ('Design', ('Responsivt', 'Tilpasset mal', 'Skreddersydd')), ('Kontaktskjema', (1, 1, 1)), ('To språkversjoner', (0, 0, 1))]),
   ('Synlighet', [('SEO', ('Grunnleggende', 'Grunnleggende', 'Avansert')), ('Google Maps og Business Profile', (0, 1, 1))]),
   ('Drift og støtte', [('Hosting og SSL', (1, 1, 1)), ('Prioritert støtte', (0, 1, 1)), ('Inkludert tid per måned', ('30 min', '60 min', '120 min')), ('Minimumsperiode', ('24 mnd (eller 12)', '12 mnd', '12 mnd'))])], (0, 1, 0), per=' / mnd')
VAR['B'] = '<section class="s page-first pv-wrap" data-form="drift"><div class="wrap">' \
  '<p class="label">Pakker</p><h1 class="h2">Sammenlign og velg.</h1><p class="lead wide">' + LEAD + '</p>' \
  '<div class="pv-seg" role="tablist" data-tabs="b"><button role="tab" data-tab="buy" aria-selected="true">Kjøp</button><button role="tab" data-tab="rent" aria-selected="false">Leie</button></div>' \
  '<div data-panel="buy" data-group="b">' + BUYM + '<p class="pv-note">Trenger du redesign eller nettbutikk? Redesign fra 14 900 kr (Pluss fra 24 900 kr), nettbutikk fra 34 900 kr. <a href="kontakt.html" style="color:var(--accent)">Send en forespørsel</a>.</p></div>' \
  '<div data-panel="rent" data-group="b" hidden>' + RENTM + '</div>' \
  '<div class="pv-acc">' + acc('Driftspakker etter lansering', SUPH) + acc('Tillegg og priser', EXH) + acc('Hva er ikke inkludert?', NIH) + acc('Vanlige spørsmål', FAQH) + '</div>' + CTA + '</div></section>'

# C: veiviser
pick = ('<div class="pw-pick" role="tablist" data-tabs="c">'
  '<button role="tab" data-tab="new" aria-selected="true"><b>Ny nettside</b><span>Jeg trenger en nettside, eller en nettbutikk.</span><em>fra 14 900 kr</em></button>'
  '<button role="tab" data-tab="redo" aria-selected="false"><b>Fornye dagens</b><span>Jeg har en nettside som trenger ny drakt.</span><em>fra 14 900 kr</em></button>'
  '<button role="tab" data-tab="rent" aria-selected="false"><b>Leie</b><span>Betal månedlig, med drift og støtte inkludert.</span><em>fra 499 kr/mnd</em></button></div>')
REDO = [dict(n='Redesign Mini', p='fra 14 900', d='Ny drakt for dagens nettside.', f=['Opptil 5 sider', 'Nytt design som passer merkevaren', 'Innholdet flyttes og forbedres', 'Omdirigeringer og SEO-sjekk, så du beholder plasseringene']),
        dict(n='Redesign Pluss', p='fra 24 900', d='Et større redesign med tekster og plan.', pop=1, f=['Opptil 10 sider', 'Tekster skrevet om for deg', 'SEO-plan: søkeord, struktur og prioriteringer', 'Omdirigeringer og SEO-sjekk'])]
SHOP = dict(n='Nettbutikk', p='fra 34 900', d='Shopify-butikk med eget design.', f=['Opptil 30 produkter', 'Betaling med Vipps og Klarna', 'Frakt for norske kunder', 'Produktsider bygget for å bli funnet'])
VAR['C'] = '<section class="s page-first pv-wrap" data-form="drift"><div class="wrap">' \
  '<p class="label">Pakker</p><h1 class="h2">Hva trenger du?</h1><p class="lead wide">Velg det som passer, så viser vi pakkene. ' + LEAD + '</p>' + pick + \
  '<div class="pw-stage"><div data-panel="new" data-group="c"><div class="pv-cards">' + ''.join(card(c) for c in BUY) + '</div><div class="pw-step"><b>+</b> Trenger du en nettbutikk?</div><div class="pw-grid2" style="margin-top:14px">' + card(SHOP) + '<div class="pv-card" style="justify-content:center"><h3>Etter lansering</h3><p>Velg en driftspakke uten binding:</p>' + SUPH + '</div></div></div>' \
  '<div data-panel="redo" data-group="c" hidden><div class="pw-grid2">' + ''.join(card(c) for c in REDO) + '</div></div>' \
  '<div data-panel="rent" data-group="c" hidden><div class="pv-cards">' + ''.join(card(c, per=' / mnd') for c in RENT) + '</div></div></div>' \
  '<div class="pv-acc">' + acc('Sammenlign alle pakker', BUYM) + acc('Tillegg og priser', EXH) + acc('Hva er ikke inkludert?', NIH) + acc('Vanlige spørsmål', FAQH) + '</div>' + CTA + '</div></section>'

for k, v in VAR.items():
    out = h[:i] + '\n' + v + '\n' + h[j:]
    out = out.replace('</head>', open('/home/user/filigrana/variants/vcss.css', encoding='utf-8').read() + CSS + '</head>', 1) if False else out.replace('</head>', CSS + '</head>', 1)
    out = out.replace('</body>', JS + '</body>', 1)
    out = out.replace('<title>', '<title>[Pakker variant %s] ' % k, 1)
    open(OUT % k, 'w', encoding='utf-8').write(out)
print('ok')
