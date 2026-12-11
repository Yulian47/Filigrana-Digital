# Блоки сторінки «Pakker»: допомога з вибором, порівняльні таблиці, «Hva er ikke inkludert», таблиця додатків, калькулятор.
# Виконується всередині build2.py (змінні H, json доступні).
YES = '<span class="y" role="img" aria-label="%s">✓</span>'
NO_ = '<span class="n" role="img" aria-label="%s">–</span>'

PK = {
 'no': {
  'yes': 'Ja', 'no': 'Nei',
  # допомога з вибором
  'fH': 'Hjelp meg å velge', 'fL': 'Tre raske spørsmål, så foreslår vi en pakke.',
  'q1': 'Hva trenger du?', 'q1o': [('new', 'En ny nettside'), ('redesign', 'Fornye dagens nettside'), ('shop', 'En nettbutikk')],
  'q2': 'Hvordan vil du betale?', 'q2o': [('once', 'Én gang (kjøp)'), ('monthly', 'Månedlig (leie)')],
  'q3': 'Hva er viktigst?', 'q3o': [('visible', 'Å bli synlig og enkel å kontakte'), ('clear', 'Tydelige budskap og flere kunder'), ('ads', 'Profil og annonser')],
  'fR': 'Vi anbefaler', 'fPick': 'Velg denne', 'fAgain': 'Start på nytt',
  'res': {'start': ('Start – 14 900 kr', 'En profesjonell nettside som gjør bedriften synlig, med dine egne tekster.'),
          'growth': ('Business – 24 900 kr', 'Tekster skrevet for deg og en plan for å bli funnet på Google.'),
          'complete': ('Premium – 34 900 kr', 'Nettside og annonser samlet, med sporing av henvendelser. Logo og profil kan legges til fra 7 900 kr.'),
          'redesign': ('Redesign Mini – fra 14 900 kr', 'Ny drakt for dagens nettside (opptil 5 sider), med omdirigeringer og SEO-sjekk.'),
          'redesignplus': ('Redesign Pluss – fra 24 900 kr', 'Opptil 10 sider, tekster skrevet om for deg og SEO-plan, med omdirigeringer og SEO-sjekk.'),
          'shop': ('Nettbutikk – fra 34 900 kr', 'Shopify-butikk med opptil 30 produkter, Vipps og Klarna, og frakt for norske kunder.'),
          'rstarter': ('Leie Starter – 499 kr/mnd', 'Enkel nettside på 3 sider med støtte inkludert. 24 måneder, eller 12 måneder med 1 990 kr i oppstartsgebyr.'),
          'rbusiness': ('Leie Business – 990 kr/mnd', '5 sider, Google Business Profile og 60 minutter endringer i måneden.'),
          'rpremium': ('Leie Premium – 1 790 kr/mnd', '10 sider, to språk, avansert SEO og 120 minutter i måneden.')},
  # порівняння
  'cH': 'Sammenlign pakkene', 'cF': 'Funksjon', 'cPrice': 'Pris (eks. mva.)', 'cMo': 'Pris per måned (eks. mva.)',
  'buy_cols': ['Start', 'Business', 'Premium'],
  'buy_price': ['14 900 kr', '24 900 kr', '34 900 kr'],
  'buy_rows': [
    ('Nettside for PC, nettbrett og mobil', 1, 1, 1), ('Rask og bygget for å bli funnet i søk', 1, 1, 1), ('Kontaktskjema til e-posten din', 1, 1, 1),
    ('Opplæring i CMS: oppdater selv', 1, 1, 1), ('Én revisjon av designet', 1, 1, 1), ('Tekster', 'Du leverer', 'Skrevet for deg', 'Skrevet for deg'),
    ('Brief på nett om bedriften', 0, 1, 1), ('Plan for å bli funnet på Google og i AI-søk', 0, 1, 1), ('Stemmeprofil, så tekstene høres ut som deg', 0, 1, 1),
    ('Skisser tegnet for hånd før koding', 0, 1, 1), ('Google Search Console satt opp', 0, 1, 1),
    ('Meta Business Manager og kampanje', 0, 0, 1), ('Tre annonsedesign (feed og story)', 0, 0, 1), ('Landingsside for annonser', 0, 0, 1),
    ('Sporing av henvendelser og statistikk', 0, 0, 1), ('Første måned fulgt opp med rapport', 0, 0, 1), ('Leveranse', '2–3 uker', '2–4 uker', '2–4 uker')],
  'rent_cols': ['Starter', 'Business', 'Premium'], 'rent_price': ['499 kr', '990 kr', '1 790 kr'],
  'rent_rows': [
    ('Antall sider', 'Opptil 3', 'Opptil 5', 'Opptil 10'), ('Design', 'Responsivt', 'Tilpasset mal', 'Skreddersydd'), ('Kontaktskjema', 1, 1, 1),
    ('Forespørselsskjemaer', 0, 0, 1), ('Google Maps', 0, 1, 1), ('Google Business Profile: førstegangsoppsett', 0, 1, 1), ('SEO', 'Grunnleggende', 'Grunnleggende', 'Avansert'),
    ('Galleri eller portefølje', 0, 0, 1), ('To språkversjoner', 0, 0, 1), ('Hosting, SSL og støtte', 1, 1, 1), ('Prioritert støtte', 0, 1, 1),
    ('Inkludert tid per måned', '30 min', '60 min', '120 min'), ('Opprettelse', 'Gratis (24 mnd), eller 1 990 kr (12 mnd)', 'Gratis', 'Gratis'), ('Minimumsperiode', '24 måneder (eller 12)', '12 måneder', '12 måneder')],
  # не включено
  'nH': 'Hva er ikke inkludert?', 'nL': 'Så du vet det før du bestiller:',
  'nItems': [('Domene', 'Domenenavn og årsavgift. Domenet registreres i ditt navn.'), ('Lisenser', 'Shopify, plugins og betalte verktøy fra tredjeparter.'),
             ('Bilder og video', 'Fotografering, video og kjøp av stockbilder.'), ('Oversettelser', 'Oversettelse til flere språk (kan kjøpes som tillegg).'),
             ('Annonsebudsjett', 'Betales direkte til Meta eller Google, ikke til oss.'), ('Arbeid utover pakken', 'Ekstra sider, funksjoner og tid, se tillegg under.')],
  # додатки
  'xH': 'Tillegg', 'xL': 'Priser eksklusive mva. Avtales skriftlig før arbeidet starter.',
  'xRows': [('Ekstra side', 'En ekstra side i samme design.', '750 kr'), ('Ekstra språkversjon', 'Oversettelse av sidene og språkvelger.', 'fra 1 500 kr'), ('Tekster', 'Tekster skrevet for deg.', '900 kr per side'),
            ('SEO-oppsett (engangs)', 'Søkeord, optimalisering av sidene, Search Console og Google Business Profile.', '3 900 kr'), ('Løpende SEO', 'Månedlig arbeid med synlighet. Velg nivå etter behov.', '1 990 / 3 990 kr per måned'),
            ('Google Business Profile', 'Oppsett og optimalisering av bedriftsprofilen.', '1 500 kr'), ('Logo og profil', 'Logo og visuell profil i en profilmanual (kan legges til Premium).', 'fra 7 900 kr'), ('Ekstra time', 'Endringer og forbedringer utover inkludert tid.', '950 kr')],
  'xCol': ('Tillegg', 'Pris'), 'xCta': 'Bestill tillegg',
  'dH': '10 % rabatt ved årsbetaling', 'dT': 'Betal 12 måneder i forveien og få 10 % rabatt på månedsavgiften, for leie og driftspakker.',
  # калькулятор
  'kH': 'Kjøpe eller leie? Regn ut tre år', 'kL': 'Sammenlign samlet kostnad over 36 måneder. Alle priser eks. mva.',
  'kPair': 'Størrelse', 'kPairs': [('0', 'Enkel: Start eller Starter'), ('1', 'Middels: Business eller Business'), ('2', 'Utvidet: Premium eller Premium')],
  'kSup': 'Driftspakke ved kjøp', 'kSups': [('0', 'Trygg: 490 kr/mnd'), ('1', 'Aktiv: 1 490 kr/mnd'), ('2', 'Proff: 3 490 kr/mnd')], 'kYear': 'Betal årlig (10 % rabatt på månedsavgift)',
  'kBuy': 'Kjøp', 'kRent': 'Leie', 'kBuyTxt': 'Engangspris %s + drift %s × 36 mnd', 'kRentTxt': '%s per mnd × 36 mnd', 'kTotal': 'Samlet over 3 år', 'kDiff': 'Leie er %s billigere over 3 år, men du eier ikke siden (kan kjøpes ut).',
  'kDiffB': 'Kjøp er %s billigere over 3 år, og du eier siden.', 'kNote': 'Leie inkluderer hosting, SSL og støtte etter planen. Ved kjøp velger du driftspakke selv. Ved utkjøp, se vilkårene.', 'kUnit': 'kr',
 },
 'en': {
  'yes': 'Yes', 'no': 'No',
  'fH': 'Help me choose', 'fL': 'Three quick questions and we suggest a package.',
  'q1': 'What do you need?', 'q1o': [('new', 'A new website'), ('redesign', 'Refresh my current website'), ('shop', 'An online store')],
  'q2': 'How do you want to pay?', 'q2o': [('once', 'Once (buy)'), ('monthly', 'Monthly (rent)')],
  'q3': 'What matters most?', 'q3o': [('visible', 'Being visible and easy to contact'), ('clear', 'Clear messages and more customers'), ('ads', 'Brand and advertising')],
  'fR': 'We recommend', 'fPick': 'Choose this', 'fAgain': 'Start over',
  'res': {'start': ('Start – 14 900 NOK', 'A professional website that makes your business visible, with your own texts.'),
          'growth': ('Business – 24 900 NOK', 'Texts written for you and a plan to be found on Google.'),
          'complete': ('Premium – 34 900 NOK', 'Website and ads in one, with tracking of enquiries. A logo and brand manual can be added from 7 900 NOK.'),
          'redesign': ('Redesign Mini – from 14 900 NOK', 'A fresh look for your current website (up to 5 pages), with redirects and an SEO check.'),
          'redesignplus': ('Redesign Plus – from 24 900 NOK', 'Up to 10 pages, texts rewritten for you and an SEO plan, with redirects and an SEO check.'),
          'shop': ('Online store – from 34 900 NOK', 'A Shopify store with up to 30 products, Vipps and Klarna, and shipping for Norwegian customers.'),
          'rstarter': ('Rental Starter – 499 NOK/mo', 'A simple 3-page website with support included. 24 months, or 12 months with a 1 990 NOK launch fee.'),
          'rbusiness': ('Rental Business – 990 NOK/mo', '5 pages, Google Business Profile and 60 minutes of changes a month.'),
          'rpremium': ('Rental Premium – 1 790 NOK/mo', '10 pages, two languages, advanced SEO and 120 minutes a month.')},
  'cH': 'Compare the packages', 'cF': 'Feature', 'cPrice': 'Price (excl. VAT)', 'cMo': 'Price per month (excl. VAT)',
  'buy_cols': ['Start', 'Business', 'Premium'],
  'buy_price': ['14 900 NOK', '24 900 NOK', '34 900 NOK'],
  'buy_rows': [
    ('Website for computer, tablet and mobile', 1, 1, 1), ('Fast and built to be found in search', 1, 1, 1), ('Contact form to your email', 1, 1, 1),
    ('CMS training: update it yourself', 1, 1, 1), ('One design revision', 1, 1, 1), ('Texts', 'You provide', 'Written for you', 'Written for you'),
    ('Online brief about your business', 0, 1, 1), ('Plan to be found on Google and in AI search', 0, 1, 1), ('Voice profile, so texts sound like you', 0, 1, 1),
    ('Hand-drawn sketches before coding', 0, 1, 1), ('Google Search Console set up', 0, 1, 1),
    ('Meta Business Manager and campaign', 0, 0, 1), ('Three ad designs (feed and story)', 0, 0, 1), ('Landing page for ads', 0, 0, 1),
    ('Tracking of enquiries and statistics', 0, 0, 1), ('First month followed up with a report', 0, 0, 1), ('Delivery', '2–3 weeks', '2–4 weeks', '2–4 weeks')],
  'rent_cols': ['Starter', 'Business', 'Premium'], 'rent_price': ['499 NOK', '990 NOK', '1 790 NOK'],
  'rent_rows': [
    ('Number of pages', 'Up to 3', 'Up to 5', 'Up to 10'), ('Design', 'Responsive', 'Customised template', 'Custom design'), ('Contact form', 1, 1, 1),
    ('Request forms', 0, 0, 1), ('Google Maps', 0, 1, 1), ('Google Business Profile: initial setup', 0, 1, 1), ('SEO', 'Basic', 'Basic', 'Advanced'),
    ('Gallery or portfolio', 0, 0, 1), ('Two language versions', 0, 0, 1), ('Hosting, SSL and support', 1, 1, 1), ('Priority support', 0, 1, 1),
    ('Included time per month', '30 min', '60 min', '120 min'), ('Creation', 'Free (24 months), or 1 990 NOK (12 months)', 'Free', 'Free'), ('Minimum period', '24 months (or 12)', '12 months', '12 months')],
  'nH': 'What is not included?', 'nL': 'So you know before you order:',
  'nItems': [('Domain', 'Domain name and its annual fee. The domain is registered in your name.'), ('Licences', 'Shopify, plugins and paid third-party tools.'),
             ('Images and video', 'Photography, video and buying stock images.'), ('Translations', 'Translation into more languages (available as an add-on).'),
             ('Ad budget', 'Paid directly to Meta or Google, not to us.'), ('Work beyond the package', 'Extra pages, features and time, see the add-ons below.')],
  'xH': 'Add-ons', 'xL': 'Prices exclude VAT. Agreed in writing before work starts.',
  'xRows': [('Extra page', 'One more page in the same design.', '750 NOK'), ('Extra language version', 'Translation of the pages and a language switcher.', 'from 1 500 NOK'), ('Texts', 'Texts written for you.', '900 NOK per page'),
            ('SEO setup (one-off)', 'Keywords, page optimisation, Search Console and Google Business Profile.', '3 900 NOK'), ('Ongoing SEO', 'Monthly work on visibility. Choose the level you need.', '1 990 / 3 990 NOK per month'),
            ('Google Business Profile', 'Setup and optimisation of the business profile.', '1 500 NOK'), ('Logo and brand', 'Logo and visual identity in a brand manual (can be added to Premium).', 'from 7 900 NOK'), ('Extra hour', 'Changes and improvements beyond the included time.', '950 NOK')],
  'xCol': ('Add-on', 'Price'), 'xCta': 'Order an add-on',
  'dH': '10% off when you pay yearly', 'dT': 'Pay 12 months in advance and get 10% off the monthly fee, for rental and support plans.',
  'kH': 'Buy or rent? Work out three years', 'kL': 'Compare the total cost over 36 months. All prices excl. VAT.',
  'kPair': 'Size', 'kPairs': [('0', 'Simple: Start or Starter'), ('1', 'Medium: Business or Business'), ('2', 'Extended: Premium or Premium')],
  'kSup': 'Support plan when buying', 'kSups': [('0', 'Secure: 490 NOK/mo'), ('1', 'Active: 1 490 NOK/mo'), ('2', 'Pro: 3 490 NOK/mo')], 'kYear': 'Pay yearly (10% off the monthly fee)',
  'kBuy': 'Buy', 'kRent': 'Rent', 'kBuyTxt': 'One-off price %s + support %s × 36 months', 'kRentTxt': '%s per month × 36 months', 'kTotal': 'Total over 3 years', 'kDiff': 'Renting is %s cheaper over 3 years, but you do not own the site (it can be bought out).',
  'kDiffB': 'Buying is %s cheaper over 3 years, and you own the site.', 'kNote': 'Rental includes hosting, SSL and support as per the plan. When buying you choose a support plan. For buy-out, see the terms.', 'kUnit': 'NOK',
 }}

def _cell(v, t):
    if v == 1: return '<td>' + YES % t['yes'] + '</td>'
    if v == 0: return '<td>' + NO_ % t['no'] + '</td>'
    return '<td>' + H.escape(v, quote=False) + '</td>'

def _table(t, title, cols, price, rows, price_label, cid):
    head = '<tr><th scope="col">%s</th>%s</tr>' % (t['cF'], ''.join('<th scope="col">%s</th>' % c for c in cols))
    pr = '<tr class="cmp-price"><th scope="row">%s</th>%s</tr>' % (price_label, ''.join('<td>%s</td>' % p for p in price))
    body = ''.join('<tr><th scope="row">%s</th>%s</tr>' % (H.escape(r[0], quote=False), ''.join(_cell(v, t) for v in r[1:])) for r in rows)
    return ('<section class="s pk-sec cmp-sec" id="%s" data-form="drift"><div class="wrap"><h2 class="h2">%s</h2><div class="cmp-wrap reveal"><table class="cmp">'
            '<thead>%s</thead><tbody>%s%s</tbody></table></div></div></section>') % (cid, title, head, pr, body)

def pk_blocks(l):
    t = PK[l]; out = {}
    out['cmp_buy'] = _table(t, t['cH'], t['buy_cols'], t['buy_price'], t['buy_rows'], t['cPrice'], 'compare-buy')
    out['cmp_rent'] = _table(t, t['cH'], t['rent_cols'], t['rent_price'], t['rent_rows'], t['cMo'], 'compare-rent')
    # допомога з вибором (дані для JS у JSON)
    data = {'q': [t['q1'], t['q2'], t['q3']], 'o': [t['q1o'], t['q2o'], t['q3o']], 'res': t['res'], 'pick': t['fPick'], 'again': t['fAgain'], 'rec': t['fR'],
            'calc': {'buy': t['kBuy'], 'rent': t['kRent'], 'buyTxt': t['kBuyTxt'], 'rentTxt': t['kRentTxt'], 'total': t['kTotal'], 'diff': t['kDiff'], 'diffB': t['kDiffB'], 'unit': t['kUnit']}}
    out['finder'] = ('<section class="s pk-sec pk-help" id="finder" data-form="drift"><div class="wrap"><div class="ab-card pk-fcard reveal"><h2 class="h2">%s</h2><p class="lead">%s</p>'
                     '<div id="fd-body" aria-live="polite"></div><script type="application/json" id="fd-data">%s</script></div></div></section>') % (
                     t['fH'], t['fL'], json.dumps(data, ensure_ascii=False).replace('</', '<\\/'))
    # таблиця додатків + «не включено» + знижка
    xr = ''.join('<tr><th scope="row">%s<small>%s</small></th><td>%s</td></tr>' % (a, b, c) for a, b, c in t['xRows'])
    xt = ('<section class="s pk-sec" id="extras" data-form="drift"><div class="wrap"><h2 class="h2">%s</h2><p class="lead wide">%s</p><div class="cmp-wrap reveal"><table class="cmp xt">'
          '<thead><tr><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></div><p><a class="ghost" href="#contact"><span>%s</span> <span aria-hidden="true">→</span></a></p></div></section>') % (
          t['xH'], t['xL'], t['xCol'][0], t['xCol'][1], xr, t['xCta'])
    ni = ''.join('<li class="reveal"><b>%s</b><span>%s</span></li>' % (a, b) for a, b in t['nItems'])
    nt = ('<section class="s pk-sec" id="not-included" data-form="drift"><div class="wrap"><h2 class="h2">%s</h2><p class="lead wide">%s</p><ul class="ni">%s</ul></div></section>') % (t['nH'], t['nL'], ni)
    disc = ('<section class="s pk-sec pk-disc" id="annual" data-form="drift"><div class="wrap"><div class="disc reveal"><b>%s</b><span>%s</span></div></div></section>') % (t['dH'], t['dT'])
    # калькулятор
    sel = lambda name, opts: '<select id="%s">%s</select>' % (name, ''.join('<option value="%s">%s</option>' % o for o in opts))
    calc = ('<section class="s pk-sec" id="calc" data-form="drift"><div class="wrap"><div class="ab-card pk-fcard reveal"><h2 class="h2">%s</h2><p class="lead">%s</p>'
            '<div class="calc-in"><label><span>%s</span>%s</label><label><span>%s</span>%s</label><label class="calc-chk"><input type="checkbox" id="k-year"> <span>%s</span></label></div>'
            '<div id="k-out" class="calc-out" aria-live="polite"></div><p class="calc-note">%s</p></div></div></section>') % (
            t['kH'], t['kL'], t['kPair'], sel('k-pair', t['kPairs']), t['kSup'], sel('k-sup', t['kSups']), t['kYear'], t['kNote'])
    out['tail'] = xt + nt + disc + calc
    return out
