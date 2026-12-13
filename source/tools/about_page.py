# Сторінка «Om oss / About us» з дизайном і анімаціями (виконується всередині build2.py)
_ICO = {
 'tag': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.2"/></svg>',
 'route': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="5" cy="18" r="2"/><circle cx="19" cy="6" r="2"/><path d="M7 18h6a4 4 0 0 0 0-8h-2a4 4 0 0 1 0-8"/></svg>',
 'search': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
 'chat': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.5 7.2L4 20l1-4.5A8 8 0 1 1 21 12z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.4"/></svg>',
}
ABOUT = {
 'no': {
  'label': 'Om Filigrana Digital', 'h1a': 'Nettsider med ', 'h1b': 'presisjon', 'h1c': ', for hele Norge og utover.',
  'lead': 'Filigrana Digital er et norsk IT-selskap som jobber med bedrifter over hele Norge og utover. Vi redesigner nettsider, bygger nye til fast pris, som du kan betale samlet eller i 12 like månedlige betalinger – slik at du kan konsentrere deg om bedriften, mens vi tar oss av resten.',
  'chips': ['Bryne, Rogaland', 'Org.nr. 938 905 347', 'Norsk og engelsk'], 'cta1': 'Diskuter prosjektet', 'cta2': 'Se pakker',
  'stats': [('2–4', '', 'uker fra brief til lansering'), ('12', '', 'like månedlige betalinger, uten renter'), ('0', 'kr', 'i gebyrer for delbetaling'), ('30', '', 'dager gratis støtte etter lansering')],
  'prL': 'Våre prinsipper', 'prT': 'Slik jobber vi.',
  'pr': [('tag', 'Faste priser', 'Du ser prisen før vi starter, og den vises uten mva. på hver pakke. Ingen timepriser, ingen overraskelser.'),
         ('route', 'En tydelig prosess', 'Brief på nett, SEO-plan, design og lansering, med et godkjenningspunkt på hvert steg, så du alltid vet hva som skjer.'),
         ('search', 'Funnet av kundene', 'SEO er en del av arbeidet fra første dag, ikke et tillegg på slutten. Siden bygges rask og for å bli funnet på Google og i AI-søk.'),
         ('chat', 'Ett kontaktpunkt', 'Du skriver direkte med de som bygger nettsiden din. Korte svar og ingen mellomledd.')],
  'flL': 'Prosessen', 'flT': 'Fra første henvendelse til lansering.',
  'fl': [('Brief på nett', 'En kort brief på nett om bedriften og kundene dine.'), ('SEO-plan', 'Søkeord, struktur og plan for å bli funnet.'), ('Design', 'Skisser og design du godkjenner underveis.'), ('Lansering', 'Nettsiden går live, med 30 dagers gratis støtte.')],
  'arL': 'Hvor vi hjelper', 'arT': 'Nettsider for bedrifter i hele Norge.',
  'arP': 'Vi har base i Bryne, men jobber med bedrifter over hele Norge og i utlandet. Alt foregår på nett, fra brief til lansering, så det spiller ingen rolle hvor du holder til.',
  'ar': ['Hele Norge', 'Alt på nett', 'Norsk og engelsk', 'Fast pris'],
  'ctL': 'Kontakt', 'ctT': 'La oss komme i gang.', 'ctP': 'Fortell oss om prosjektet ditt, så svarer vi innen én virkedag.',
  'det': [('Sted', '4344 Bryne, Rogaland'), ('E-post', 'post@filigranadigital.no'), ('Telefon', '+47 46 36 95 63'), ('Org.nr.', '938 905 347')], 'ctB': 'Send en forespørsel'},
 'en': {
  'label': 'About Filigrana Digital', 'h1a': 'Websites with ', 'h1b': 'precision', 'h1c': ', for all of Norway and beyond.',
  'lead': 'Filigrana Digital is a Norwegian IT company working with businesses across Norway and beyond. We redesign websites, build new ones at a fixed price, which you can pay in full or in 12 equal monthly payments, so you can focus on your business while we take care of the rest.',
  'chips': ['Bryne, Rogaland', 'Org. no. 938 905 347', 'Norwegian and English'], 'cta1': 'Discuss your project', 'cta2': 'See packages',
  'stats': [('2–4', '', 'weeks from brief to launch'), ('12', '', 'equal monthly payments, no interest'), ('0', 'NOK', 'in fees for paying in instalments'), ('30', '', 'days of free support after launch')],
  'prL': 'Our principles', 'prT': 'How we work.',
  'pr': [('tag', 'Fixed prices', 'You see the price before we start, and it is shown excluding VAT on every package. No hourly rates, no surprises.'),
         ('route', 'A clear process', 'Online brief, SEO plan, design and launch, with an approval point at every step, so you always know what is happening.'),
         ('search', 'Found by customers', 'SEO is part of the work from day one, not an extra at the end. The site is built fast and to be found on Google and in AI search.'),
         ('chat', 'One point of contact', 'You write directly to the people who build your website. Short answers and no middlemen.')],
  'flL': 'The process', 'flT': 'From first enquiry to launch.',
  'fl': [('Online brief', 'A short online brief about your business and customers.'), ('SEO plan', 'Keywords, structure and a plan for being found.'), ('Design', 'Sketches and designs you approve along the way.'), ('Launch', 'The site goes live, with 30 days of free support.')],
  'arL': 'Where we help', 'arT': 'Websites for businesses across Norway.',
  'arP': 'We are based in Bryne but work with businesses across Norway and abroad. Everything is done online, from brief to launch, so it does not matter where you are.',
  'ar': ['All of Norway', 'Everything online', 'Norwegian and English', 'Fixed price'],
  'ctL': 'Contact', 'ctT': "Let's get started.", 'ctP': 'Tell us about your project and we reply within one business day.',
  'det': [('Location', '4344 Bryne, Rogaland'), ('Email', 'post@filigranadigital.no'), ('Phone', '+47 46 36 95 63'), ('Org. no.', '938 905 347')], 'ctB': 'Send a request'},
}
PERSON = {'name': 'Yulian', 'photo': '', 'linkedin': '', 'facebook': 'https://www.facebook.com/profile.php?id=61596969951692', 'instagram': 'https://www.instagram.com/filigrana_digital/'}
REVIEWS = []   # [{'no': '…', 'en': '…', 'name': 'Navn', 'role': {'no': '…', 'en': '…'}}]
ABOUT['no'].update({
  'peL': 'Menneskene', 'peT': 'Du møter den som bygger siden.', 'peRole': 'Grunnlegger, Filigrana Digital',
  'peBio': ['Yulian er grunnlegger av Filigrana Digital. Han bygger nettsidene selv, fra brief til lansering, og er den du skriver med gjennom hele prosjektet.',
            'Bakgrunn fra programmering og forretningsdrift gir en praktisk tilnærming: nettsiden skal gi bedriften kunder, ikke bare se fin ut.',
            'Alt foregår på nett, så du får skriftlige svar innen én virkedag.'],
  'vaL': 'Verdier', 'vaT': 'Det vi står for.',
  'va': [('Ærlighet', 'Du får vite hva som er inkludert og hva som ikke er det, før du bestiller.'), ('Presisjon', 'Detaljene teller: tekst, hastighet, struktur og tilgjengelighet.'), ('Enkelhet', 'Én kontaktperson, én brief og tydelige steg, uten unødvendig fagspråk.')],
  'teL': 'Teknologi', 'teT': 'Det vi bygger med.',
  'te': ['Rask, lettvekts kode', 'Publiseringssystem du kan bruke selv', 'Shopify for nettbutikk', 'Google Search Console og Business Profile', 'Samtykke og personvern (GDPR)', 'Norsk og engelsk innhold'],
  'reL': 'Omtaler', 'reT': 'Hva kundene sier.', 'soc': 'Følg oss'})
ABOUT['en'].update({
  'peL': 'The people', 'peT': 'You meet the person who builds your site.', 'peRole': 'Founder, Filigrana Digital',
  'peBio': ['Yulian is the founder of Filigrana Digital. He builds the websites himself, from brief to launch, and is the person you write with throughout the project.',
            'A background in programming and running a business gives a practical approach: the website should bring the company customers, not just look good.',
            'Everything happens online, so you get written answers within one business day.'],
  'vaL': 'Values', 'vaT': 'What we stand for.',
  'va': [('Honesty', 'You learn what is included and what is not before you order.'), ('Precision', 'Details count: text, speed, structure and accessibility.'), ('Simplicity', 'One contact person, one brief and clear steps, without unnecessary jargon.')],
  'teL': 'Technology', 'teT': 'What we build with.',
  'te': ['Fast, lightweight code', 'A CMS you can use yourself', 'Shopify for online stores', 'Google Search Console and Business Profile', 'Consent and privacy (GDPR)', 'Norwegian and English content'],
  'reL': 'Reviews', 'reT': 'What customers say.', 'soc': 'Follow us'})
def _person(a, l):
    P = PERSON
    av = ('<img src="../assets/img/%s" alt="%s" width="320" height="320" loading="lazy" decoding="async">' % (P['photo'], P['name'])) if P['photo'] else '<span class="ab-mono" aria-hidden="true">%s</span>' % P['name'][:1]
    soc = [(n, u) for n, u in (('LinkedIn', P['linkedin']), ('Facebook', P['facebook']), ('Instagram', P['instagram'])) if u]
    sl = ''.join('<li><a href="%s" target="_blank" rel="noopener me">%s</a></li>' % (u, n) for n, u in soc)
    bio = ''.join('<p>%s</p>' % t for t in a['peBio'])
    va = ''.join('<li class="ab-card reveal" style="--d:%dms"><span class="ab-n">0%d</span><h3>%s</h3><p>%s</p></li>' % (i * 100, i + 1, t, p) for i, (t, p) in enumerate(a['va']))
    te = ''.join('<li>%s</li>' % t for t in a['te'])
    rv = ''.join('<figure class="ab-rv reveal"><blockquote><p>%s</p></blockquote><figcaption>%s<b>%s</b>, %s</figcaption></figure>' % (r[l], ('<span class="ab-star" aria-label="%s/5">★ %s/5</span> ' % (r['rating'], r['rating'])) if r.get('rating') else '', r['name'], r['role'][l]) for r in REVIEWS)
    rvs = ('<section class="s ab-sec" data-form="drift"><div class="wrap"><p class="label reveal">%s</p><h2 class="h2 reveal">%s</h2><div class="ab-rvs">%s</div></div></section>' % (a['reL'], a['reT'], rv)) if REVIEWS else ''
    pe = ('<section class="s ab-sec" data-form="drift"><div class="wrap"><p class="label reveal">%s</p><h2 class="h2 reveal">%s</h2><div class="ab-person reveal"><div class="ab-av">%s</div><div><h3>%s</h3><p class="ab-role">%s</p>%s<ul class="ab-soc" aria-label="%s">%s</ul></div></div></div></section>' % (a['peL'], a['peT'], av, P['name'], a['peRole'], bio, a['soc'], sl))
    vt = ('<section class="s ab-sec" data-form="drift"><div class="wrap"><p class="label reveal">%s</p><h2 class="h2 reveal">%s</h2><ul class="ab-grid ab-grid3">%s</ul></div></section>'
          '<section class="s ab-sec" data-form="drift"><div class="wrap"><p class="label reveal">%s</p><h2 class="h2 reveal">%s</h2><ul class="ab-areas reveal">%s</ul></div></section>') % (a['vaL'], a['vaT'], va, a['teL'], a['teT'], te)
    return pe, vt, rvs
def about_page():
    out = {}
    for l, a in ABOUT.items():
        chips = ''.join('<li>%s%s</li>' % (_ICO['pin'] if i == 0 else '', H.escape(c, quote=False)) for i, c in enumerate(a['chips']))
        stats = ''.join('<li class="ab-stat reveal" style="--d:%dms"><b><span data-count="%s">%s</span>%s</b><span>%s</span></li>' % (i * 90, v if v.isdigit() else '', v, (' <small>%s</small>' % u) if u else '', t) for i, (v, u, t) in enumerate(a['stats']))
        pr = ''.join('<li class="ab-card reveal" style="--d:%dms"><span class="ab-ic">%s</span><span class="ab-n">0%d</span><h3>%s</h3><p>%s</p></li>' % (i * 100, _ICO[ic], i + 1, H.escape(t, quote=False), H.escape(p, quote=False)) for i, (ic, t, p) in enumerate(a['pr']))
        fl = ''.join('<li class="ab-step" style="--d:%dms"><span class="ab-dot">0%d</span><h3>%s</h3><p>%s</p></li>' % (i * 220, i + 1, t, p) for i, (t, p) in enumerate(a['fl']))
        ar = ''.join('<li>%s</li>' % c for c in a['ar'])
        det = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, ('<a href="mailto:%s">%s</a>' % (v, v)) if '@' in v else (('<a href="tel:+4746369563">%s</a>' % v) if v.startswith('+47') else v)) for k, v in a['det'])
        _pe, _vt, _rv = _person(a, l)
        out[l] = f'''<section class="s page-first ab-hero" id="about" data-form="sphere" data-side="right">
    <div class="wrap two pk-top">
      <div>
        <h1 class="display ab-h1"><span class="label">{a['label']}</span> {a['h1a']}<span class="ab-hl">{a['h1b']}</span>{a['h1c']}</h1>
        <p class="lead wide">{a['lead']}</p>
        <ul class="ab-chips">{chips}</ul>
        <div class="cta-row"><a class="btn" href="#contact">{a['cta1']}</a><a class="ghost" href="#pricing"><span>{a['cta2']}</span> <span aria-hidden="true">→</span></a></div>
      </div>
      <div class="vis" aria-hidden="true"></div>
    </div>
  </section>
  <section class="s ab-sec" data-form="drift"><div class="wrap"><ul class="ab-stats">{stats}</ul></div></section>
  {_pe}
  <section class="s ab-sec" data-form="drift"><div class="wrap">
    <p class="label reveal">{a['prL']}</p><h2 class="h2 reveal">{a['prT']}</h2>
    <ul class="ab-grid">{pr}</ul></div></section>
  <section class="s ab-sec" data-form="drift"><div class="wrap">
    <p class="label reveal">{a['flL']}</p><h2 class="h2 reveal">{a['flT']}</h2>
    <ol class="ab-flow reveal">{fl}</ol></div></section>
  <section class="s ab-sec" data-form="drift"><div class="wrap two">
    <div class="reveal"><p class="label">{a['arL']}</p><h2 class="h2">{a['arT']}</h2></div>
    <div class="reveal"><p class="lead wide">{a['arP']}</p><ul class="ab-areas">{ar}</ul></div></div></section>
  {_vt}
  {_rv}
  <section class="s ab-sec ab-end" data-form="drift"><div class="wrap">
    <div class="ab-contact reveal"><div><p class="label">{a['ctL']}</p><h2 class="h2">{a['ctT']}</h2><p class="lead">{a['ctP']}</p>
      <p><a class="btn" href="#contact">{a['ctB']}</a></p></div>
      <dl class="ab-det">{det}</dl></div></div></section>'''
    return out

def about_page_c():
    out = {}
    for l, a in ABOUT.items():
        P = PERSON; e = lambda x: H.escape(x, quote=False)
        chips = ''.join('<li>%s</li>' % e(c) for c in a['chips'])
        btns = '<a class="btn" href="#contact">%s</a><a class="ghost" href="#pricing"><span>%s</span> <span aria-hidden="true">→</span></a>' % (e(a['cta1']), e(a['cta2']))
        soc = ''.join('<li><a href="%s" target="_blank" rel="noopener me">%s</a></li>' % (u, n) for n, u in (('LinkedIn', P['linkedin']), ('Facebook', P['facebook']), ('Instagram', P['instagram'])) if u)
        av = ('<img class="oz-photo" src="../assets/img/%s" alt="%s" width="96" height="96">' % (P['photo'], P['name'])) if P['photo'] else '<span class="oz-mono" aria-hidden="true">%s</span>' % P['name'][:1]
        bio = ''.join('<p>%s</p>' % e(t) for t in a['peBio'])
        det = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(k), ('<a href="mailto:%s">%s</a>' % (x, x)) if '@' in x else (('<a href="tel:+4746369563">%s</a>' % x) if x.startswith('+47') else e(x))) for k, x in a['det'])
        person = '<div class="oA-person oz-card c5"><div class="top">%s<div><h2>%s</h2><p class="role">%s</p></div></div>%s<ul class="oz-soc">%s</ul></div>' % (av, P['name'], e(a['peRole']), bio, soc)
        stats = ''.join('<div class="oz-card oC-stat c3 oC-stats"><b>%s%s</b><span>%s</span></div>' % (v, (' <small style="font-size:18px">%s</small>' % u) if u else '', e(t)) for v, u, t in a['stats'])
        steps = ''.join('<li><div><b>%s</b><span>%s</span></div></li>' % (e(t), e(p)) for t, p in a['fl'])
        pr = ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for _, t, p in a['pr'][:3])
        va = ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for t, p in a['va'])
        te = ''.join('<li>%s</li>' % e(t) for t in a['te'])
        rv = ''
        if REVIEWS:
            rv = '<div class="oz-card c12"><h3 style="font-size:24px">%s</h3>%s</div>' % (e(a['reT']), ''.join('<figure class="ab-rv"><blockquote><p>%s</p></blockquote><figcaption>%s<b>%s</b>, %s</figcaption></figure>' % (e(r[l]), ('<span class="ab-star">★ %s/5</span> ' % r['rating']) if r.get('rating') else '', e(r['name']), e(r['role'][l])) for r in REVIEWS))
        contact = '<div class="oz-card acc c12"><p class="label">%s</p><h3 style="font-size:28px;font-weight:400;letter-spacing:-.01em;margin:0 0 8px">%s</h3><p>%s</p><div class="oz-btns" style="margin:14px 0 18px"><a class="btn" href="#contact">%s</a></div><dl class="oz-dl">%s</dl></div>' % (e(a['ctL']), e(a['ctT']), e(a['ctP']), e(a['ctB']), det)
        out[l] = ('<section class="s page-first" id="about" data-form="drift"><div class="wrap"><p class="label">%s</p><h1 class="display" style="font-size:clamp(34px,4.4vw,60px)">%s<span class="ab-hl">%s</span>%s</h1><div class="oC">'
                  '<div class="oz-card acc c7"><p class="lead" style="margin:0 0 6px">%s</p><ul class="oz-chips">%s</ul><div class="oz-btns">%s</div></div>%s%s'
                  '<div class="oz-card c8"><h3 style="font-size:24px">%s</h3><ol>%s</ol></div><div class="oz-card c4"><h3 style="font-size:24px">%s</h3><ul class="v">%s</ul></div>'
                  '<div class="oz-card c4"><h3 style="font-size:24px">%s</h3><ul class="v">%s</ul></div><div class="oz-card c4"><h3 style="font-size:24px">%s</h3><ul class="t">%s</ul></div>'
                  '<div class="oz-card c4"><h3 style="font-size:24px">%s</h3><p>%s</p></div>%s%s</div></div></section>') % (
                  e(a['label']), e(a['h1a']), e(a['h1b']), e(a['h1c']), e(a['lead']), chips, btns, person, stats, e(a['flT']), steps, e(a['prT']), pr, e(a['vaT']), va, e(a['teT']), te, e(a['arT']), e(a['arP']), rv, contact)
    return out

def about_page_k():
    out = {}
    for l, a in ABOUT.items():
        P = PERSON; e = lambda x: H.escape(x, quote=False)
        chips = ''.join('<li>%s</li>' % e(c) for c in a['chips'])
        btns = '<a class="btn" href="#contact">%s</a><a class="ghost" href="#pricing"><span>%s</span> <span aria-hidden="true">→</span></a>' % (e(a['cta1']), e(a['cta2']))
        soc = ''.join('<li><a href="%s" target="_blank" rel="noopener me">%s</a></li>' % (u, n) for n, u in (('LinkedIn', P['linkedin']), ('Facebook', P['facebook']), ('Instagram', P['instagram'])) if u)
        av = ('<img class="oz-photo" src="../assets/img/%s" alt="%s" width="84" height="84">' % (P['photo'], P['name'])) if P['photo'] else '<span class="oz-mono" aria-hidden="true">%s</span>' % P['name'][:1]
        bio = ''.join('<p>%s</p>' % e(t) for t in a['peBio'])
        det = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(k), ('<a href="mailto:%s">%s</a>' % (x, x)) if '@' in x else (('<a href="tel:+4746369563">%s</a>' % x) if x.startswith('+47') else e(x))) for k, x in a['det'])
        facts = '<dl class="ck-dl">%s</dl>' % det
        person = '<div class="kO-person"><div class="top">%s<div><h2>%s</h2><p class="role">%s</p></div></div>%s<ul class="oz-soc">%s</ul></div>' % (av, P['name'], e(a['peRole']), bio, soc)
        stats = '<ul class="kO-stats">%s</ul>' % ''.join('<li><b>%s%s</b><span>%s</span></li>' % (v, (' <small>%s</small>' % u) if u else '', e(t)) for v, u, t in a['stats'])
        items = lambda lst: '<ul class="kO-list">%s</ul>' % ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for t, p in lst)
        prs = [(t, p) for _, t, p in a['pr']]
        steps = '<ol class="ck-steps">%s</ol>' % ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for t, p in a['fl'])
        tech = '<ul class="kO-tags">%s</ul>' % ''.join('<li>%s</li>' % e(t) for t in a['te'])
        areas = '<ul class="kO-tags">%s</ul>' % ''.join('<li>%s</li>' % e(t) for t in a['ar'])
        rv = ''
        if REVIEWS:
            rv = '<div class="kB"><div class="kB-l"><p class="ck-h">%s</p><h2 class="t">%s</h2></div><div class="kB-r">%s</div></div>' % (e(a['reL']), e(a['reT']), ''.join('<figure class="ab-rv"><blockquote><p>%s</p></blockquote><figcaption>%s<b>%s</b>, %s</figcaption></figure>' % (e(r[l]), ('<span class="ab-star">★ %s/5</span> ' % r['rating']) if r.get('rating') else '', e(r['name']), e(r['role'][l])) for r in REVIEWS))
        h1 = '<h1>%s<span class="ab-hl">%s</span>%s</h1>' % (e(a['h1a']), e(a['h1b']), e(a['h1c']))
        out[l] = ('<section class="s page-first" id="about" data-form="drift"><div class="wrap">'
                  '<div class="kB"><div class="kB-l"><div><p class="ck-h">%s</p>%s</div><p class="lead">%s</p><ul class="oz-chips">%s</ul><div class="oz-btns">%s</div></div><div class="kB-r">%s%s</div></div>'
                  '<div class="kB rev"><div class="kB-l"><p class="ck-h">%s</p><h2 class="t">%s</h2></div><div class="kB-r">%s</div></div>'
                  '<div class="kB"><div class="kB-l"><p class="ck-h">%s</p><h2 class="t">%s</h2>%s</div><div class="kB-r"><div class="kO-blk"><h3>%s</h3>%s</div><div class="kO-blk"><h3>%s</h3>%s</div><div class="kO-blk"><h3>%s</h3><p style="color:var(--muted);margin:0 0 10px">%s</p>%s</div></div></div>%s'
                  '<div class="kB rev"><div class="kB-l"><p class="ck-h">%s</p><h2 class="t">%s</h2><p>%s</p><div class="oz-btns"><a class="btn" href="#contact">%s</a></div></div><div class="kB-r">%s</div></div></div></section>') % (
                  e(a['label']), h1, e(a['lead']), chips, btns, person, stats,
                  e(a['prL']), e(a['prT']), items(prs),
                  e(a['flL']), e(a['flT']), steps, e(a['vaT']), items(a['va']), e(a['teT']), tech, e(a['arT']), e(a['arP']), areas, rv,
                  e(a['ctL']), e(a['ctT']), e(a['ctP']), e(a['ctB']), facts)
    return out

HOLO_ALT = {'no': 'Yulian, grunnlegger av Filigrana Digital, som 3D-hologram', 'en': 'Yulian, founder of Filigrana Digital, as a 3D hologram'}
import hashlib as _hl
_HV = _hl.md5(open('/home/user/scratch/tools/static_assets/holo.js','rb').read()).hexdigest()[:8]
_HOLO_LOAD = ('<script>(function(){var c=document.getElementById("fg-holo");if(!c)return;var done=0;function ld(){if(done)return;done=1;var s=document.createElement("script");s.src="../assets/holo.js?v=__HV__";s.async=true;document.body.appendChild(s)}if("IntersectionObserver"in window){new IntersectionObserver(function(e,o){if(e[0].isIntersecting){o.disconnect();ld()}},{rootMargin:"200px"}).observe(c)}else ld()})();</script>').replace('__HV__', _HV)

def about_page_p():
    out = {}
    for l, a in ABOUT.items():
        P = PERSON; e = lambda x: H.escape(x, quote=False)
        btns = '<a class="btn" href="#contact">%s</a><a class="ghost" href="#pricing"><span>%s</span> <span aria-hidden="true">→</span></a>' % (e(a['cta1']), e(a['cta2']))
        soc = ''.join('<li><a href="%s" target="_blank" rel="noopener me">%s</a></li>' % (u, n) for n, u in (('LinkedIn', P['linkedin']), ('Facebook', P['facebook']), ('Instagram', P['instagram'])) if u)
        av = ('<img class="oz-mono" style="object-fit:cover" src="../assets/img/%s" alt="%s" width="72" height="72">' % (P['photo'], P['name'])) if P['photo'] else '<span class="oz-mono" aria-hidden="true">%s</span>' % P['name'][:1]
        bio = ''.join('<p>%s</p>' % e(t) for t in a['peBio'])
        holo = ('<figure class="op-holo"><canvas id="fg-holo" width="960" height="1059" role="img" aria-label="%s"></canvas></figure>' % e(HOLO_ALT[l]))
        av = av if P['photo'] else ''
        person = '<div class="op-side">' + holo + '<div class="op-person"><div class="op-top">%s<div><b>%s</b><span>%s</span></div></div>%s<ul class="op-soc">%s</ul></div></div>' % (av, P['name'], e(a['peRole']), bio, soc)
        prs = [(t, p) for _, t, p in a['pr']]
        card = lambda t, inner, cls='': '<article class="pv-card%s"><h3>%s</h3>%s</article>' % ((' ' + cls) if cls else '', e(t), inner)
        bullets = lambda lst: '<ul>%s</ul>' % ''.join('<li><span><b>%s</b><br>%s</span></li>' % (e(t), e(p)) for t, p in lst)
        steps = '<ol class="ck-steps op-steps">%s</ol>' % ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(p)) for t, p in a['fl'])
        tags = lambda lst: '<ul class="kO-tags">%s</ul>' % ''.join('<li>%s</li>' % e(t) for t in lst)
        acc = lambda t, inner: '<details><summary>%s</summary><div class="in">%s</div></details>' % (e(t), inner)
        stats = '<div class="pv-cards op-stats">%s</div>' % ''.join('<article class="pv-card"><h3>%s</h3><div class="pv-price"><b>%s</b><span>%s</span></div></article>' % (e(t), v, e(u)) for v, u, t in a['stats'])
        rv = ''
        if REVIEWS:
            rv = '<p class="v-lbl" style="margin:36px 0 14px">%s</p><div class="pv-cards">%s</div>' % (e(a['reT']), ''.join('<article class="pv-card"><p style="font-size:17px;color:var(--fg)">%s</p><p><b>%s</b>, %s%s</p></article>' % (e(r[l]), e(r['name']), e(r['role'][l]), (' · ★ %s/5' % r['rating']) if r.get('rating') else '') for r in REVIEWS))
        cta = '<div class="v-cta pv-ctad" style="margin-top:44px"><div><b>%s</b><span>%s</span></div><a class="btn" href="#contact">%s</a></div>' % (e(a['ctT']), e(a['ctP']), e(a['ctB']))
        det = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(k), ('<a href="mailto:%s">%s</a>' % (x, x)) if '@' in x else (('<a href="tel:+4746369563">%s</a>' % x) if x.startswith('+47') else e(x))) for k, x in a['det'])
        out[l] = ('<section class="s page-first pv-wrap" id="about" data-form="drift"><div class="wrap">'
                  '<div class="pv-hero"><div><p class="label">%s</p><h1 class="h2">%s<span class="ab-hl">%s</span>%s</h1><p class="lead wide">%s</p><div class="op-btns">%s</div></div>%s</div>%s'
                  '<div class="op-2"><div><p class="v-lbl" style="margin:12px 0 14px">%s</p><div class="op-2" style="margin-top:0">%s</div></div>%s</div>%s'
                  '<div class="pv-acc">%s%s%s%s</div>%s</div></section>') % (
                  e(a['label']), e(a['h1a']), e(a['h1b']), e(a['h1c']), e(a['lead']), btns, person, stats,
                  e(a['prT']), ''.join(card(t, '<p>%s</p>' % e(p), 'alt' if k % 2 else '') for k, (t, p) in enumerate(prs)), card(a['flT'], steps, 'pop'), rv,
                  acc(a['vaT'], bullets(a['va'])), acc(a['teT'], tags(a['te'])), acc(a['arT'], '<p>%s</p>%s' % (e(a['arP']), tags(a['ar']))), acc(a['ctL'], '<dl class="pv-rows">%s</dl>' % det), cta) + _HOLO_LOAD
    return out
