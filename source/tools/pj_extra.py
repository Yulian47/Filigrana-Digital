# Дані та розмітка сторінки «Prosjekter»: міні-кейс, цитата, до/після, фільтр, кейс-сторінка.
# Реальні цифри/цитати/скріншоти «до/після» додавайте в PROJECTS: порожнє поле = блок не показується.
PROJECTS = [dict(
    id='studio', cat='new', case='case',
    mc={'no': [('Utfordring', 'Mange behandlinger, og kundene skulle raskt se hva som tilbys, hva det koster og hvordan de bestiller, særlig på mobil.'),
               ('Løsning', 'Tydelig struktur med behandlinger og priser, spesialister, blogg og vanlige spørsmål, og bestilling av time direkte fra siden.'),
               ('Leveranse', 'En rask, tospråklig nettside (NO/EN) som er satt opp for å bli funnet i søk.')],
        'en': [('Challenge', 'Many treatments, and customers needed to see quickly what is offered, what it costs and how to book, especially on mobile.'),
               ('Solution', 'A clear structure with treatments and prices, specialists, blog and FAQ, and booking requests straight from the site.'),
               ('Delivered', 'A fast, bilingual website (NO/EN) set up to be found in search.')]},
    results=[],            # f.eks. [{'v': '1,3 s', 'no': 'lastetid (LCP) på mobil', 'en': 'mobile load time (LCP)'}]
    quote=None,            # f.eks. {'no': '…', 'en': '…', 'name': 'Navn', 'role': {'no': 'Daglig leder, Filigrana Studio', 'en': 'Manager, Filigrana Studio'}}
    before_after=None,     # f.eks. {'before': 'img/foer.webp', 'after': 'img/etter.webp', 'alt_no': '…', 'alt_en': '…'}
)]
PJX = {
 'no': {'filt': 'Filtrer prosjekter', 'all': 'Alle', 'redesign': 'Redesign', 'new': 'Ny nettside', 'shop': 'Nettbutikk', 'case': 'Les hele caset', 'ba': ('Før', 'Etter'),
        'ctaH': 'Neste prosjekt kan være ditt.', 'ctaP': 'Fyll ut en kort brief på nett, så får du forslag og fast pris.', 'ctaB': 'Start et prosjekt', 'q': 'Sitat fra kunde'},
 'en': {'filt': 'Filter projects', 'all': 'All', 'redesign': 'Redesign', 'new': 'New website', 'shop': 'Online store', 'case': 'Read the full case', 'ba': ('Before', 'After'),
        'ctaH': 'Your project could be next.', 'ctaP': 'Fill in a short online brief and get a proposal with a fixed price.', 'ctaB': 'Start a project', 'q': 'Customer quote'}}
def pj_mc(p, l, fileCase):
    t = PJX[l]; o = ''
    o += '<dl class="pj-mc">' + ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (a, b) for a, b in p['mc'][l]) + '</dl>'
    if p['results']: o += '<ul class="pj-res">' + ''.join('<li><b>%s</b><span>%s</span></li>' % (r['v'], r[l]) for r in p['results']) + '</ul>'
    if p['before_after']:
        b = p['before_after']; o += '<div class="pj-ba"><figure><img src="../assets/%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure><figure><img src="../assets/%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure></div>' % (b['before'], b['alt_' + l], t['ba'][0], b['after'], b['alt_' + l], t['ba'][1])
    if p['quote']:
        q = p['quote']; o += '<figure class="pj-q"><blockquote><p>%s</p></blockquote><figcaption><b>%s</b>, %s</figcaption></figure>' % (q[l], q['name'], q['role'][l])
    if p['case']: o += '<a class="btn pj-case" href="%s">%s</a>' % (fileCase, t['case'])
    return o
def pj_filter(l, n):
    if n < 4: return ''
    t = PJX[l]
    return '<div class="pj-filter" role="group" aria-label="%s">%s</div>' % (t['filt'], ''.join('<button type="button" data-f="%s" aria-pressed="%s">%s</button>' % (k, 'true' if k == 'all' else 'false', t[k]) for k in ('all', 'redesign', 'new', 'shop')))
def pj_cta(l):
    t = PJX[l]; return '<div class="pj-cta-box reveal"><h2 class="h2">%s</h2><p class="lead">%s</p><a class="btn" href="#contact">%s</a></div>' % (t['ctaH'], t['ctaP'], t['ctaB'])

# ── Сторінка кейсу (300–400 слів) ──
CASE = {
 'no': dict(title='Nettside for skjønnhetsstudio i Stavanger', label='Case', crumb='Case: Filigrana Studio',
   intro='Filigrana Studio er et skjønnhetsstudio i Stavanger med manikyr, pedikyr, elektrolyse, vipper, bryn og permanent make-up. Vi bygde nettsiden filigrana.no fra bunnen av, på norsk og engelsk.',
   secs=[('Utfordringen', ['Et studio med mange behandlinger trenger en nettside der kunden raskt ser hva som tilbys, hva det koster og hvordan man bestiller. Mange besøkende kommer fra mobil, så informasjonen måtte være lett å finne på en liten skjerm. Samtidig skulle siden gi studioet en rolig og elegant profil som passer behandlingene.']),
         ('Slik løste vi det', ['Vi startet med en brief på nett, uten møter, og laget en enkel struktur: forside, behandlinger med priser, spesialister, blogg og vanlige spørsmål. Hver behandling har sin egen beskrivelse og pris, slik at kunden slipper å spørre.',
                                'Designet ble først tegnet som skisser og godkjent før vi bygde siden. Siden er responsiv og testet på mobil, nettbrett og PC, og alt innhold finnes på både norsk og engelsk.']),
         ('Dette har vi gjort', [['Logo og visuell identitet for studioet', 'Fargepalett for hele siden, valgt for å gi en rolig og elegant profil', 'Moderne, rent design som passer skjønnhetsbransjen', 'Rask nettside som laster fort også på mobil: Google Lighthouse gir 99–100 av 100 for ytelse og 100 av 100 for SEO og beste praksis', 'Forside med tjenester, åpningstider, adresse (Forus, Stavanger) og de viktigste spørsmålene kundene stiller', 'Egne sider for hver behandling: manikyr, pedikyr, elektrolyse, vipper og bryn, permanent make-up og gavekort, hver med egen tekst og priser', 'Kalkulator der kunden setter sammen behandlinger og får pris og tid, og sender en forespørsel', 'Bestilling av time på nett via Timma, og via Instagram', 'Presentasjon av spesialistene med egne profilsider', 'Blogg med faglige artikler om behandlinger, pleie og valg, som gir studioet nytt innhold å bli funnet på', 'Vanlige spørsmål med svar om beliggenhet, parkering, bestilling og gavekort', 'Hele siden på norsk og engelsk, med riktig språkoppsett for søkemotorer', 'Strukturert data (schema.org) som hjelper Google å forstå studioet, behandlingene og åpningstidene', 'Samtykkebanner for informasjonskapsler og personvernside i tråd med norske krav']]),
         ('Leveransen', ['Studioet har en rask og ryddig nettside med moderne design, egen logo og fargepalett, der behandlinger, priser og spesialister står samlet, og der kunden kan beregne en kombinasjon og bestille time uten å ringe. Teknisk er siden satt opp for å bli funnet: ren struktur, egne sider for hver tjeneste og to språk. Bloggen gir studioet en fast plass for nytt innhold som søkemotorer kan indeksere.']),
         ('Det er viktig i en slik nettside', ['For en salong eller et studio teller tre ting mest: kunden må se prisene uten å lete, bestillingen må være enkel på mobil, og siden må laste raskt. Gode bilder og et rolig design gjør at behandlingene fremstår slik de er. Til slutt må Google forstå hva siden handler om, så hver behandling bør ha en egen overskrift og en egen tekst.']),
         ('Vil du ha en tilsvarende nettside?', ['Prosessen er den samme for alle: du fyller ut en kort brief på nett, og du får en gratis demo av forsiden innen 3 dager. Liker du den, godtar du avtalen og betaler samlet eller i 12 like månedlige betalinger uten renter. Siden går live 2–4 uker etter godkjent demo.'])],
   cta1='Se pakker og priser', cta2='Start et prosjekt', visit='Besøk filigrana.no', back='← Alle prosjekter'),
 'en': dict(title='Website for a beauty studio in Stavanger', label='Case', crumb='Case: Filigrana Studio',
   intro='Filigrana Studio is a beauty studio in Stavanger offering manicure, pedicure, electrolysis, lashes, brows and permanent make-up. We built the website filigrana.no from scratch, in Norwegian and English.',
   secs=[('The challenge', ['A studio with many treatments needs a website where customers quickly see what is offered, what it costs and how to book. Many visitors come from mobile, so the information had to be easy to find on a small screen. The site also had to give the studio a calm, elegant profile that suits the treatments.']),
         ('How we solved it', ['We started with an online brief, with no meetings, and created a simple structure: home page, treatments with prices, specialists, blog and FAQ. Every treatment has its own description and price, so customers do not need to ask.',
                               'The design was first drawn as sketches and approved before we built the site. The site is responsive and tested on phone, tablet and computer, and all content exists in both Norwegian and English.']),
         ('What we did', [['A logo and visual identity for the studio', 'A colour palette for the whole site, chosen to give a calm, elegant profile', 'A modern, clean design that suits the beauty industry', 'A fast website that loads quickly on mobile too: Google Lighthouse scores 99–100 out of 100 for performance and 100 out of 100 for SEO and best practices', 'A home page with services, opening hours, the address (Forus, Stavanger) and the questions customers ask most', 'A separate page for each treatment: manicure, pedicure, electrolysis, lashes and brows, permanent make-up and gift cards, each with its own text and prices', 'A calculator where customers combine treatments, see price and time, and send a request', 'Online booking through Timma, and through Instagram', 'Presentation of the specialists with their own profile pages', 'A blog with practical articles on treatments, care and choices, giving the studio fresh content to be found on', 'An FAQ covering location, parking, booking and gift cards', 'The whole site in Norwegian and English, with correct language setup for search engines', 'Structured data (schema.org) that helps Google understand the studio, the treatments and the opening hours', 'A cookie consent banner and a privacy page in line with Norwegian requirements']]),
         ('What we delivered', ['The studio has a fast, tidy website with a modern design, its own logo and colour palette, where treatments, prices and specialists are in one place, and where customers can calculate a combination and book without calling. Technically the site is set up to be found: clean structure, a separate page for each service and two languages. The blog gives the studio a steady place for new content that search engines can index.']),
         ('What matters on a site like this', ['For a salon or studio three things matter most: customers must see prices without searching, booking must be easy on mobile, and the site must load fast. Good photos and a calm design let the treatments look the way they are. Finally, Google needs to understand what the page is about, so each treatment should have its own heading and its own text.']),
         ('Want a similar website?', ['The process is the same for everyone: you fill in a short online brief and get a free demo of your front page within 3 days. If you like it, you accept the agreement and pay in full or in 12 equal monthly payments with no interest. The site goes live 2–4 weeks after you approve the demo.'])],
   cta1='See packages and prices', cta2='Start a project', visit='Visit filigrana.no', back='← All projects')}
def case_page():
    h = {}
    for l in ('no', 'en'):
        c = CASE[l]
        sec = ''.join('<h2>%s</h2>%s' % (a, ''.join(('<ul>%s</ul>' % ''.join('<li>%s</li>' % y for y in x)) if isinstance(x, list) else '<p>%s</p>' % x for x in ps)) for a, ps in c['secs'])
        h[l] = ('<section class="s page-first legal case-page" id="legal" data-form="drift"><div class="wrap legal-wrap"><p class="label"><a href="#projects">%s</a></p><h1 class="h2">%s</h1><p class="lead">%s</p>'
                '<figure class="case-fig"><img src="../assets/img/filigrana-studio-desktop.webp" alt="%s" width="1440" height="900" decoding="async"></figure>%s'
                '<p><a class="btn" href="#pricing">%s</a> <a class="ghost" href="#contact"><span>%s</span> <span aria-hidden="true">→</span></a> <a class="ghost" href="https://filigrana.no" target="_blank" rel="noopener"><span>%s</span> <span aria-hidden="true">↗</span></a></p></div></section>') % (
                c['back'], c['title'], c['intro'], c['title'], sec, c['cta1'], c['cta2'], c['visit'])
    return h

PJT = {
 'no': dict(label='Prosjekter', h1='Filigrana Studio', desc='Et nettsted for et skjønnhetsstudio i Stavanger: tjenester med priser, bestilling av time, spesialister, blogg og vanlige spørsmål, på norsk og engelsk.',
   facts=['Logo og fargepalett utviklet for studioet', 'Moderne stil og en rask nettside', 'Tjenester med priser og bestilling av time', 'Spesialister, blogg og vanlige spørsmål', 'Norsk og engelsk, bygget for å bli funnet i søk'], case='Les hele caset', visit='Besøk filigrana.no',
   ctaH='Neste prosjekt kan være ditt.', ctaP='Fyll ut en kort brief på nett, så får du forslag og fast pris.', ctaB='Start et prosjekt',
   mH='Utvalgte prosjekter.', mLead='Nettsider vi har bygget for bedrifter i Norge.', mType='Nettsted', mDesc='Skjønnhetsstudio i Stavanger: priser, booking, spesialister og blogg på norsk og engelsk.', mMore='Les caset →', mNewL='Ditt prosjekt', mNewH='Start med en brief', altD='Filigrana Studio på skrivebord', altM='Filigrana Studio på mobil'),
 'en': dict(label='Projects', h1='Filigrana Studio', desc='A website for a beauty studio in Stavanger: services with prices, online booking requests, specialists, blog and FAQ, in Norwegian and English.',
   facts=['Logo and colour palette created for the studio', 'Modern style and a fast website', 'Services with prices and booking requests', 'Specialists, blog and FAQ', 'Norwegian and English, built to be found in search'], case='Read the full case', visit='Visit filigrana.no',
   ctaH='Your project could be next.', ctaP='Fill in a short online brief and get a proposal with a fixed price.', ctaB='Start a project',
   mH='Selected projects.', mLead='Websites we have built for businesses in Norway.', mType='Website', mDesc='Beauty studio in Stavanger: prices, booking, specialists and blog in Norwegian and English.', mMore='Read the case →', mNewL='Your project', mNewH='Start with a brief', altD='Filigrana Studio on desktop', altM='Filigrana Studio on mobile'),
}
MB = {
 'no': dict(label='Konseptprosjekt', h1='MyBiKE', desc='Nettside for en sykkelbutikk med elsykler. Besøkende ser modellene med pris og rekkevidde, bestiller prøvekjøring og tar kontakt, enkelt og tydelig på både mobil og PC. Et eksempel på hva du får i Start-pakken.',
   facts=['Tre modeller sammenlignet med pris og rekkevidde', 'Bestill prøvekjøring og ta kontakt med noen få klikk', 'Tydelig servicedel og svar på vanlige spørsmål', 'Ser bra ut og laster raskt på mobil, nettbrett og PC'],
   altD='MyBiKE på skrivebord', altM='MyBiKE på mobil', lbl='Teknologi', demo='Se demo'),
 'en': dict(label='Concept project', h1='MyBiKE', desc='A website for an e-bike shop. Visitors see the models with price and range, book a test ride and get in touch, clearly and easily on both phone and desktop. An example of what you get in the Start package.',
   facts=['Three models compared by price and range', 'Book a test ride and get in touch in a few clicks', 'A clear service section and answers to common questions', 'Looks great and loads fast on phone, tablet and desktop'],
   altD='MyBiKE on desktop', altM='MyBiKE on mobile', lbl='Technology', demo='View demo')}
def mybike_block(l):
    t = MB[l]
    usp = '<ul class="pv-usp">%s</ul>' % ''.join('<li>%s</li>' % f for f in t['facts'])
    btn = ('<a class="btn" href="%s">%s</a>'
           '<a class="ghost" href="https://yulian47.github.io/mybike-site/" target="_blank" rel="noopener"><span>%s</span> <span aria-hidden="true">↗</span></a>') % ({'no': 'kontakt.html', 'en': 'contact.html'}[l], PJT[l]['ctaB'], t['demo'])
    return ('<div class="pv-hero pj-hero" id="case-mybike" style="margin-top:36px"><div><p class="label">%s</p><h2 class="h2">%s</h2><p class="lead wide">%s</p>%s<div class="op-btns">%s</div></div>'
            '<div class="pj-frame"><div class="vB-dev"><div class="d"><img src="../assets/img/mybike-desktop.webp" alt="%s" width="1440" height="900" loading="lazy"></div><div class="m"><img src="../assets/img/mybike-mobile.webp" alt="%s" width="780" height="1688" loading="lazy"></div></div></div></div>') % (
            t['label'], t['h1'], t['desc'], usp, btn, t['altD'], t['altM'])
def projects_page(l):
    t = PJT[l]; D_ = '../assets/img/filigrana-studio-desktop.webp'; M_ = '../assets/img/filigrana-studio-mobile.webp'
    e_ = lambda x: x
    usp = '<ul class="pv-usp">%s</ul>' % ''.join('<li>%s</li>' % f for f in t['facts'])
    btn = '<a class="btn" href="#case-studio">%s</a><a class="ghost" href="https://filigrana.no" target="_blank" rel="noopener"><span>%s</span> <span aria-hidden="true">↗</span></a>' % (t['case'], t['visit'])
    mc = PROJECTS[0]['mc'][l]
    lbl = {'no': 'Fra caset', 'en': 'From the case'}[l]
    cards = ''.join('<article class="pv-card%s"><h3>%s</h3><p>%s</p></article>' % (' pop' if k == 1 else (' alt' if k == 2 else ''), a_, b_) for k, (a_, b_) in enumerate(mc))
    cta = '<div class="v-cta pv-ctad" style="margin-top:44px"><div><b>%s</b><span>%s</span></div><a class="btn" href="#contact">%s</a></div>' % (t['ctaH'], t['ctaP'], t['ctaB'])
    return ('<section class="s page-first pv-wrap" id="projects" data-form="drift"><div class="wrap">'
            '<div class="pv-hero pj-hero"><div><p class="label">%s</p><h1 class="h2">%s</h1><p class="lead wide">%s</p>%s<div class="op-btns">%s</div></div>'
            '<div class="pj-frame"><div class="vB-dev"><div class="d"><img src="%s" alt="%s" width="1440" height="900"></div><div class="m"><img src="%s" alt="%s" width="780" height="1688" loading="lazy"></div></div></div></div>'
            '<p class="v-lbl" style="margin:36px 0 0">%s</p><div class="pv-cards">%s</div>' + mybike_block(l) + '%s</div></section>') % (
            t['label'], t['h1'], t['desc'], usp, btn, D_, t['altD'], M_, t['altM'], lbl, cards, cta)
