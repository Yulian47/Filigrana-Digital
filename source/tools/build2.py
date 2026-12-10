import re, json, os, shutil, hashlib, subprocess, html as H, datetime, sys
from PIL import Image

W3_KEY = ''   # ← Web3Forms access key (для GitHub Pages, без PHP). Порожньо = /send.php
SHOW_DRAFT = False   # True = показувати позначку «Utkast/Draft» на юридичних сторінках
EXTRAS_ENABLED = False   # ← True = показати розділ «Tilleggstjenester» (додаткові послуги) на сайті; False = прихований
GTM_ID = 'GTM-5XWSK3KG'   # Google Tag Manager (вантажиться лише після згоди на статистику)
GA4_ID = ''   # ← Вставте ID Google Analytics 4 (G-XXXXXXXXXX) і перезберіть; порожньо = аналітика вимкнена
SITE = 'https://www.filigranadigital.no'          # ← ЗАМІНІТЬ на ваш домен (одним рядком; потім перезбірка)
SRC  = '/home/user/filigrana/index.html'
OUT  = '/home/user/filigrana/site2'
ESB  = '/home/user/scratch/esb/node_modules/.bin/esbuild'
SHOTS= '/home/user/scratch/tools/live'
TODAY= datetime.date.today().isoformat()

s = open(SRC, encoding='utf-8').read()
def between(a, b):
    i = s.index(a); j = s.index(b, i) + len(b); return s[i:j]
def section(id_):
    i = s.index('id="%s"' % id_); i = s.rindex('<section', 0, i); j = s.index('</section>', i) + len('</section>'); return s[i:j]

css    = between('<style>', '</style>')[len('<style>'):-len('</style>')]
defs   = between('<svg width="0" height="0"', '</svg>\n')
header = between('<header class="nav"', '</header>')
footer = between('<footer id="footer">', '</footer>')
hint   = between('<div class="hint" id="hint">', '</div>')
theme_script = between("<script>\n  (function () {\n    var t = 'dark';", '</script>')
theme_script = '''<script>
(function () {
  /* Світла тема від сходу до заходу сонця в Норвегії (Осло ≈ 59.9°N, 10.75°E); запасний варіант 09–17 */
  function sun(d) {
    var y = d.getUTCFullYear(), m = d.getUTCMonth(), dd = d.getUTCDate(), base = Date.UTC(y, m, dd), n = Math.floor((base - Date.UTC(y, 0, 0)) / 864e5),
        g = 2 * Math.PI / 365 * (n - 1), lat = 59.91 * Math.PI / 180, lon = 10.75,
        eq = 229.18 * (0.000075 + 0.001868 * Math.cos(g) - 0.032077 * Math.sin(g) - 0.014615 * Math.cos(2 * g) - 0.040849 * Math.sin(2 * g)),
        dc = 0.006918 - 0.399912 * Math.cos(g) + 0.070257 * Math.sin(g) - 0.006758 * Math.cos(2 * g) + 0.000907 * Math.sin(2 * g) - 0.002697 * Math.cos(3 * g) + 0.00148 * Math.sin(3 * g),
        c = Math.cos(90.833 * Math.PI / 180) / (Math.cos(lat) * Math.cos(dc)) - Math.tan(lat) * Math.tan(dc);
    if (!(c > -1 && c < 1)) return null;
    var ha = Math.acos(c) * 180 / Math.PI;
    return [base + (720 - 4 * (lon + ha) - eq) * 6e4, base + (720 - 4 * (lon - ha) - eq) * 6e4];
  }
  function auto(d) { d = d || new Date(); var s = sun(d); if (!s) { var h = d.getHours(); return h >= 9 && h < 17 ? 'light' : 'dark'; } var t = d.getTime(); return t >= s[0] && t < s[1] ? 'light' : 'dark'; }
  function next(d) {
    d = d || new Date(); var t = d.getTime(), s = sun(d);
    if (!s) { var x = new Date(d); x.setMinutes(0, 0, 0); var h = d.getHours(); if (h < 9) x.setHours(9); else if (h < 17) x.setHours(17); else { x.setDate(x.getDate() + 1); x.setHours(9); } return x.getTime(); }
    if (t < s[0]) return s[0]; if (t < s[1]) return s[1];
    var s2 = sun(new Date(t + 864e5)); return s2 ? s2[0] : t + 36e5;
  }
  window.fgTheme = { auto: auto, next: next };
  var r = document.documentElement, now = new Date(), t = auto(now);
  try { var o = JSON.parse(localStorage.getItem('fg-theme-override') || 'null'); if (o && (o.t === 'light' || o.t === 'dark') && o.until > now.getTime()) t = o.t; } catch (e) {}
  r.setAttribute('data-theme', t);
})();
</script>'''
js_start = s.index('<script src="three.min.js"></script>\n<script>') + len('<script src="three.min.js"></script>\n<script>')
js = s[js_start:s.rindex('</script>')]
m = js.index('var I18N = ') + len('var I18N = ')
D, e_ = json.JSONDecoder().raw_decode(js[m:])

# ───────── словники (+ нові ключі) ─────────
add = {
 'ctOpen': ("Send a request", "Send en forespørsel"),
 'lnPkg':  ("See packages", "Se pakker"),
 'lnPj':   ("See our projects", "Se prosjektene våre"),
 'faqLead':("Can't find your question? Send us a request.", "Finner du ikke spørsmålet ditt? Send oss en forespørsel."),
 'aLang':  ("Language", "Språk"),
}
add['thLight'] = ("Light theme", "Lyst tema"); add['thDark'] = ("Dark theme", "Mørkt tema")
add['nHome'] = ("Home", "Hjem")
add['aMenu'] = ("Menu", "Meny")
for k, (en, no) in add.items(): D['en'][k] = en; D['no'][k] = no
exec(open('/home/user/scratch/tools/content2.py', encoding='utf-8').read())
for k, (en, no) in OVR.items(): D['en'][k] = en; D['no'][k] = no
for i, (qe, qn, ae, an) in enumerate(FAQ, 1):
    D['en']['q%d' % i] = qe; D['no']['q%d' % i] = qn; D['en']['a%d' % i] = ae; D['no']['a%d' % i] = an
D['no']['fRights'] = "© 2026 Filigrana Digital. Alle rettigheter forbeholdt."

LANGS = ['no', 'en']
HL    = {'no': 'nb', 'en': 'en'}
PAGES = ['home', 'projects', 'case', 'blog', 'a1', 'a2', 'a3', 'packages', 'contact', 'about', 'privacy', 'terms', 'cookies']
FILE  = {'no': {'home': 'index.html', 'projects': 'prosjekter.html', 'case': 'case-filigrana-studio.html', 'blog': 'blogg.html', 'a1': 'hva-koster-en-nettside.html', 'a2': 'redesign-uten-a-miste-google.html', 'a3': 'kjope-eller-leie-nettside.html', 'packages': 'pakker.html', 'contact': 'kontakt.html', 'about': 'om-oss.html', 'privacy': 'personvern.html', 'terms': 'vilkar.html', 'cookies': 'cookies.html'},
         'en': {'home': 'index.html', 'projects': 'projects.html',   'case': 'case-filigrana-studio.html', 'blog': 'blog.html', 'a1': 'website-cost-norway.html', 'a2': 'redesign-without-losing-google-rankings.html', 'a3': 'buy-or-rent-a-website.html', 'packages': 'packages.html', 'contact': 'contact.html', 'about': 'about.html', 'privacy': 'privacy.html', 'terms': 'terms.html', 'cookies': 'cookies.html'}}
def url(l, pg): return '%s/%s/%s' % (SITE, l, '' if pg == 'home' else FILE[l][pg])

META = {
 'no': {
  'home':     ("Nettside for bedrift til fast pris | Filigrana Digital", "Profesjonell nettside for bedrifter i hele Norge: redesign, ny nettside til fast pris fra 14 900 kr og nettside i leie fra 499 kr/mnd. Alt på nett, fra brief til lansering."),
  'projects': ("Prosjekter – Filigrana Digital", "Utvalgte prosjekter fra Filigrana Digital: nettsider og digitale løsninger bygget med omtanke for detaljer."),
  'packages': ("Nettsidepakker fra 499 kr/mnd | Filigrana Digital", "Kjøp nettside fra 14 900 kr eller lei fra 499 kr i måneden med gratis opprettelse. Faste priser, hosting og støtte. Tilleggstjenester som SEO og ekstra sider."),
  'contact':  ("Kontakt oss – be om tilbud | Filigrana Digital", "Fortell oss om prosjektet ditt. Velg hva du trenger, så svarer vi innen én virkedag."),
  'privacy':  ("Personvernerklæring | Filigrana Digital", "Slik behandler Filigrana Digital personopplysninger: hva vi samler inn, hvorfor, hvor lenge og hvilke rettigheter du har."),
  'terms':    ("Vilkår | Filigrana Digital", "Vilkår for tjenester fra Filigrana Digital: pris og betaling, leveranse, eierskap, hosting og ansvar."),
  'case':     ("Nettside for skjønnhetsstudio i Stavanger | Case | Filigrana Digital", "Case: nettside for Filigrana Studio i Stavanger. Behandlinger med priser, bestilling av time, spesialister, blogg og vanlige spørsmål, på norsk og engelsk."),
  'about':    ("Om oss | Filigrana Digital", "Filigrana Digital er et IT-selskap i Bryne, Rogaland. Redesign, nye nettsider til fast pris og nettside i leie. Org.nr. 938 905 347."),
  'cookies':  ("Cookie-erklæring | Filigrana Digital", "Her ser du hva som lagres i nettleseren din, og hvordan du styrer samtykket ditt."),
 },
 'en': {
  'home':     ("Business websites at a fixed price in Norway | Filigrana Digital", "Professional websites for businesses across Norway: redesign, new websites at a fixed price from 14,900 NOK and website rental from 499 NOK a month. Fully online, from brief to launch."),
  'projects': ("Projects | Filigrana Digital", "Selected projects by Filigrana Digital: websites and digital solutions built with care for every detail."),
  'packages': ("Website packages from 499 NOK/month | Filigrana Digital", "Buy a website from 14,900 NOK or rent from 499 NOK a month with free creation. Fixed prices, hosting and support. Extra services such as SEO and additional pages."),
  'contact':  ("Contact us – request a quote | Filigrana Digital", "Tell us about your project. Choose what you need and we reply within one business day."),
  'privacy':  ("Privacy policy | Filigrana Digital", "How Filigrana Digital processes personal data: what we collect, why, for how long, and your rights."),
  'terms':    ("Terms of service | Filigrana Digital", "Terms for services from Filigrana Digital: price and payment, delivery, ownership, hosting and liability."),
  'case':     ("Website for a beauty studio in Stavanger | Case | Filigrana Digital", "Case: website for Filigrana Studio in Stavanger. Treatments with prices, booking requests, specialists, blog and FAQ, in Norwegian and English."),
  'about':    ("About us | Filigrana Digital", "Filigrana Digital is an IT company in Bryne, Rogaland. Redesign, new websites at a fixed price and website rental. Org. no. 938 905 347."),
  'cookies':  ("Cookie policy | Filigrana Digital", "See what is stored in your browser and how to manage your consent."),
 }}
if not EXTRAS_ENABLED:
    for _l in META:
        _t, _d = META[_l]['packages']; META[_l]['packages'] = (_t, _d.replace(' Tilleggstjenester som SEO og ekstra sider.', '').replace(' Extra services such as SEO and additional pages.', ''))
OGLOC = {'no': 'nb_NO', 'en': 'en_US'}
CRUMB = {'no': {'case': 'Case: Filigrana Studio', 'projects': 'Prosjekter', 'packages': 'Pakker', 'contact': 'Kontakt', 'about': 'Om oss', 'home': 'Hjem', 'privacy': 'Personvern', 'terms': 'Vilkår', 'cookies': 'Cookies'},
         'en': {'case': 'Case: Filigrana Studio', 'projects': 'Projects', 'packages': 'Packages', 'contact': 'Contact', 'about': 'About us', 'home': 'Home', 'privacy': 'Privacy', 'terms': 'Terms', 'cookies': 'Cookies'}}
exec(open('/home/user/scratch/tools/blog_extra.py', encoding='utf-8').read())
for _l in ('no', 'en'):
    META[_l]['blog'] = (BLOG_INDEX[_l]['title'] + ' | Filigrana Digital', BLOG_INDEX[_l]['meta']); CRUMB[_l]['blog'] = BLOG_INDEX[_l]['title']
    for _k in ('a1', 'a2', 'a3'): META[_l][_k] = (ARTS[_k][_l]['title'] + ' | Filigrana Digital', ARTS[_k][_l]['meta']); CRUMB[_l][_k] = ARTS[_k][_l]['crumb']

shutil.rmtree(OUT, ignore_errors=True)
for d in ['assets/img', 'no', 'en']: os.makedirs(OUT + '/' + d)

# ───────── зображення → WebP ─────────
DIM = {}
for d in ['desktop', 'tablet', 'mobile']:
    im = Image.open('%s/%s.jpg' % (SHOTS, d)).convert('RGB'); DIM[d] = im.size
    im.save('%s/assets/img/filigrana-studio-%s.webp' % (OUT, d), 'WEBP', quality=78, method=6)

for _f in ('mybike-desktop', 'mybike-mobile'): shutil.copy('/home/user/scratch/tools/src-img/%s.webp' % _f, '%s/assets/img/%s.webp' % (OUT, _f))

# ───────── favicon / logo / og ─────────
MARK = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="68 10 95 83">%s</svg>'
paths = re.findall(r'<path (?:class="p\d" )?style="opacity:var\(--o\d,1\)" fill="([^"]+)" d="([^"]+)"/>', defs)
def mark_svg(teal):
    ps = ''
    for fill, d in paths[:4]: ps += '<path fill="%s" d="%s"/>' % ('#F2AA42' if fill == '#F2AA42' else teal, d)
    return MARK % ps
open(OUT + '/assets/favicon.svg', 'w').write(mark_svg('#62CCD7'))

# ───────── CSS ─────────
css = css.replace('.lang button', '.lang a').replace('.lang a[aria-pressed="true"]', '.lang a[aria-current="true"]')
css += '''
  .lang a { display: inline-flex; align-items: center; justify-content: center; text-decoration: none; }
  #gl { opacity: 0; transition: opacity 1.2s ease; } .gl-ready #gl { opacity: 1; } .no-webgl #gl { display: none; }
  .page-first { padding-top: clamp(140px, 16vw, 210px); }
  .links a.l[aria-current="page"] { color: var(--accent); text-decoration-color: var(--accent); }
  .cta-links { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 24px; margin-top: 40px; }
  .dev-screen img { height: 100%; }
  :root { --dim: #5d727d; } :root[data-theme="light"] { --dim: #758e9b; --spark: #8f5205; }
  .stages .it { opacity: .9; }
  .burger { display: none; width: 44px; height: 44px; border: 0; border-radius: 50%; background: transparent; color: var(--fg); cursor: pointer; position: relative; transition: background-color .2s; }
  .burger:hover { background: color-mix(in srgb, var(--fg) 10%, transparent); }
  .burger span { position: absolute; left: 12px; right: 12px; height: 2px; border-radius: 2px; background: currentColor; transition: transform .3s ease, opacity .2s ease, top .3s ease; }
  .burger span:nth-child(1) { top: 15px; } .burger span:nth-child(2) { top: 21px; } .burger span:nth-child(3) { top: 27px; }
  .nav.open .burger span:nth-child(1) { top: 21px; transform: rotate(45deg); }
  .nav.open .burger span:nth-child(2) { opacity: 0; }
  .nav.open .burger span:nth-child(3) { top: 21px; transform: rotate(-45deg); }
  .mnav-cta { display: none; }
  @media (min-width: 901px) { .links a.l[href="index.html"], .links a.l[href="#top"] { display: none; } }
  .mtheme { display: none; align-items: center; gap: 12px; min-height: 54px; padding: 0 18px; border: 0; border-radius: 14px; background: none; color: var(--fg); font: 600 16px/1 var(--font); letter-spacing: .025em; text-transform: uppercase; cursor: pointer; text-align: left; }
  .mtheme:hover { background: color-mix(in srgb, var(--fg) 8%, transparent); }
  .mtheme svg { width: 20px; height: 20px; flex: none; }
  .mtheme .i-sun, .mtheme .t-l { display: none; }
  :root[data-theme="dark"] .mtheme .i-sun, :root[data-theme="dark"] .mtheme .t-l { display: inline; }
  :root[data-theme="dark"] .mtheme .i-moon, :root[data-theme="dark"] .mtheme .t-d { display: none; }
  :root[data-theme="light"] .mtheme .i-moon, :root[data-theme="light"] .mtheme .t-d { display: inline; }
  :root[data-theme="dark"] .mtheme .i-sun { display: block; } :root[data-theme="light"] .mtheme .i-moon { display: block; }
  @media (max-width: 900px) {
    .burger { display: block; }
    .nav.open .nav-in { background: var(--nav-bg); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); }
    .links { display: none; position: absolute; top: calc(100% + 8px); left: 0; right: 0; flex-direction: column; align-items: stretch; gap: 2px; padding: 12px; border-radius: 24px; background: color-mix(in srgb, var(--bg) 92%, var(--fg)); box-shadow: 0 24px 60px -20px rgba(0, 0, 0, .5); }
    .nav.open .links { display: flex; animation: menuIn .25s ease; }
    .links a.l { display: flex; min-height: 54px; padding: 0 18px; font-size: 16px; border-radius: 14px; text-decoration: none; }
    .links a.l:hover { background: color-mix(in srgb, var(--fg) 8%, transparent); }
    .links a.l[aria-current="page"] { background: color-mix(in srgb, var(--accent) 16%, transparent); }
    .nav .links .mnav-cta { display: inline-flex; margin-top: 8px; }
    .mtheme { display: flex; }
    .nav-in > .right > .theme { display: none; }
  }
  @media (max-width: 1100px) { .pk-grid3 { grid-template-columns: 1fr; } .pk-top { min-height: 0; } }
  @media (max-width: 640px) { .nav-in > .right > .btn { display: none; } }
  @keyframes menuIn { from { opacity: 0; transform: translateY(-8px); } to { opacity: 1; transform: none; } }
  @media (max-width: 1024px) and (prefers-reduced-motion: no-preference) { .hero { height: 220vh; } }
  .pk-top { align-items: center; min-height: 0; }
  @media (min-width: 1101px) { .pk-top { min-height: 40vh; } }
  section#pricing { padding-bottom: clamp(8px, 2vw, 24px); }
  section.pk-sec { padding-top: clamp(24px, 4vw, 56px); padding-bottom: clamp(40px, 7vw, 96px); }
  .pk-grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; align-items: stretch; margin-top: 8px; }
  .pk-extras { margin-top: 36px; }
  .pk-tag { margin: 0 0 8px; font-size: 13px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--spark); }
  .pk-in { margin: 0 0 14px; font-size: 14px; font-weight: 600; letter-spacing: .025em; text-transform: uppercase; color: var(--fg); }
  .pk-quote span { font-size: clamp(26px, 2.4vw, 34px); letter-spacing: -.03em; line-height: 1.1; }
  .pk-extras .pk-price b { font-size: clamp(40px, 3.6vw, 56px); }
  .pk-extras h3 { margin: 0; font-weight: 400; font-size: clamp(28px, 2.6vw, 36px); letter-spacing: -0.03em; line-height: 1.1; }
  /* компактні картки пакетів */
  .pkc .pk { padding: 26px 26px 24px; }
  .pkc .pk-badge { position: absolute; top: 20px; right: 20px; margin: 0; padding: 6px 12px; font-size: 11px; }
  .pkc .pk-tag { margin-bottom: 6px; font-size: 12px; }
  .pkc .pk h2 { font-size: 30px; }
  .pkc .pk-d { margin-top: 8px; font-size: 15px; line-height: 1.45; min-height: 4.4em; }
  .pkc .pk-price { margin: 14px 0 14px; gap: 0 10px; }
  .pkc .pk-from { display: none; }
  .pkc .pk-price b { font-size: 44px; }
  .pkc .pk-unit { font-size: 12px; }
  .pkc .pk-in { margin: 0 0 10px; font-size: 12px; }
  .pkc .pk-list { gap: 7px; }
  .pkc .pk-list li { font-size: 15px; line-height: 1.35; padding-left: 22px; }
  .pkc .pk-list li::before { width: 9px; height: 9px; top: .5em; }
  .pkc .pk-time { margin: 18px 0 16px; font-size: 12px; }
  .pkc .pjs { width: min(400px, 84%); }
  .pkc .pjs .pk { flex: 1; width: 100%; }
  @media (max-width: 900px) { .pkc .pjs { width: 100%; } }
  .pkc .pjc-stage { padding: 14px 0 22px; }
  .pkc .pjc-btn.prev { left: 0; } .pkc .pjc-btn.next { right: 0; }
  .pjs.is-on .pk { box-shadow: 0 30px 80px -30px color-mix(in srgb, var(--accent) 45%, transparent); }
  .pjs .pk { transition: box-shadow .6s ease; }
  /* Світла тема: чіткіші картки, поля й кнопки */
  :root[data-theme="light"] .pk, :root[data-theme="light"] .pj { background: #ffffff; border: 1px solid #cddde5; box-shadow: 0 14px 34px -18px rgba(14, 34, 45, .28); }
  :root[data-theme="light"] .pk.pop { border-color: var(--accent); box-shadow: 0 18px 40px -18px rgba(24, 124, 140, .45); }
  :root[data-theme="light"] .pj-vis, :root[data-theme="light"] .pj-ph .pj-vis { background: #eaf2f6; }
  :root[data-theme="light"] .pjs.is-on .pk, :root[data-theme="light"] .pjs.is-on .pj { box-shadow: 0 26px 60px -24px rgba(24, 124, 140, .5); }
  :root[data-theme="light"] .rf-f input, :root[data-theme="light"] .rf-f select, :root[data-theme="light"] .rf-f textarea { background: #ffffff; border: 1px solid #aebfca; }
  :root[data-theme="light"] .rf-f input:focus, :root[data-theme="light"] .rf-f select:focus, :root[data-theme="light"] .rf-f textarea:focus { background: #ffffff; border-color: var(--accent); box-shadow: 0 0 0 3px rgba(24, 124, 140, .18); }
  :root[data-theme="light"] .chip span { background: #ffffff; border: 1px solid #aebfca; }
  :root[data-theme="light"] .chip:hover span { background: #eaf2f6; }
  :root[data-theme="light"] .chip input:checked + span { background: var(--accent); border-color: var(--accent); color: var(--accent-ink); }
  :root[data-theme="light"] .rf-consent input { outline: 1px solid #aebfca; }
  :root[data-theme="light"] .pk-list li::before { background: var(--accent); }
  :root[data-theme="light"] .tag, :root[data-theme="light"] .pj-tags li { background: #e3edf2; }
  :root[data-theme="light"] .lang, :root[data-theme="light"] .dev-tabs { background: #e3edf2; border: 1px solid #cddde5; }
  :root[data-theme="light"] .legal-wrap { background: #ffffff; border: 1px solid #cddde5; }
  :root[data-theme="light"] footer { background: #e9f1f5; }
  :root[data-theme="light"] .faq-item, :root[data-theme="light"] .faq-item:first-child { border-color: #c3d4dd; }
  .picks { display: grid; gap: 8px; }
  .opt { position: relative; display: grid; grid-template-columns: 22px 1fr auto; gap: 14px; align-items: center; padding: 12px 16px; border-radius: 16px; background: color-mix(in srgb, var(--fg) 6%, transparent); border: 1px solid transparent; cursor: pointer; transition: background-color .2s, border-color .2s; }
  .opt:hover { background: color-mix(in srgb, var(--fg) 10%, transparent); }
  .opt input { position: absolute; opacity: 0; inset: 0; width: 100%; height: 100%; margin: 0; cursor: pointer; }
  .o-box { width: 20px; height: 20px; border-radius: 50%; border: 2px solid color-mix(in srgb, var(--fg) 40%, transparent); display: grid; place-items: center; transition: border-color .2s, background-color .2s; }
  .o-box.sq { border-radius: 6px; }
  .o-box::after { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--accent-ink); transform: scale(0); transition: transform .2s; }
  .opt.chk .o-box::after { width: 10px; height: 10px; border-radius: 2px; }
  .opt input:checked ~ .o-box { background: var(--accent); border-color: var(--accent); }
  .opt input:checked ~ .o-box::after { transform: scale(1); }
  .opt:has(input:checked) { border-color: var(--accent); background: color-mix(in srgb, var(--accent) 12%, transparent); }
  .opt input:focus-visible ~ .o-box { outline: 2px solid var(--accent); outline-offset: 3px; }
  .opt input:disabled ~ * { opacity: .6; }
  .o-main { display: grid; gap: 2px; min-width: 0; }
  .o-main b { font-weight: 600; font-size: 16px; }
  .o-main small { font-size: 13px; font-weight: 400; color: var(--muted); letter-spacing: 0; text-transform: none; }
  .o-price { font-size: 16px; font-weight: 600; white-space: nowrap; text-align: right; }
  .o-price i { font-style: normal; font-size: 12px; font-weight: 600; color: var(--spark); letter-spacing: .04em; text-transform: uppercase; }
  .rf-reco { display: flex; flex-wrap: wrap; align-items: center; gap: 10px 16px; margin-top: 12px; padding: 14px 16px; border-radius: 16px; background: color-mix(in srgb, var(--spark) 14%, transparent); }
  .rf-reco p { margin: 0; font-size: 15px; font-weight: 400; color: var(--fg); }
  .rf-reco[hidden], #rf-needs[hidden] { display: none; }
  .rf-sum { padding: 20px 22px; border-radius: 20px; background: color-mix(in srgb, var(--fg) 7%, transparent); border: 1px solid color-mix(in srgb, var(--fg) 12%, transparent); }
  .rf-sum h3 { margin: 0 0 10px; font-size: 13px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--spark); }
  .rf-sum p { margin: 0 0 8px; font-size: 15px; font-weight: 400; color: var(--soft); text-transform: none; letter-spacing: 0; }
  .rf-sum .sum-pkg { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; color: var(--fg); }
  .rf-sum .sum-pkg b { font-size: 28px; font-weight: 400; letter-spacing: -.03em; }
  .rf-sum .sum-pkg span { font-size: 18px; font-weight: 600; }
  .rf-sum .sum-lbl { margin: 12px 0 6px; font-size: 12px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }
  .rf-sum ul { margin: 0; padding: 0; list-style: none; display: grid; gap: 4px; }
  .rf-sum li { position: relative; padding-left: 18px; font-size: 14px; font-weight: 400; color: var(--soft); text-transform: none; letter-spacing: 0; line-height: 1.35; }
  .rf-sum li::before { content: ""; position: absolute; left: 1px; top: .5em; width: 8px; height: 8px; background: var(--accent); clip-path: polygon(50% 0, 100% 100%, 0 100%); transform: rotate(90deg); }
  .sum-tot { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 16px; padding-top: 14px; border-top: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); }
  .sum-tot span { display: block; font-size: 12px; font-weight: 600; letter-spacing: .04em; text-transform: uppercase; color: var(--muted); }
  .sum-tot b { display: block; margin-top: 2px; font-size: 20px; font-weight: 600; color: var(--fg); }
  .sum-tot small { display: block; margin-top: 2px; font-size: 12px; font-weight: 400; color: var(--muted); letter-spacing: 0; text-transform: none; }
  .rf-sum .sum-del { margin: 12px 0 0; font-size: 13px; color: var(--muted); }
  :root[data-theme="light"] .opt { background: #ffffff; border-color: #aebfca; }
  :root[data-theme="light"] .opt:hover { background: #eef5f8; }
  :root[data-theme="light"] .opt:has(input:checked) { border-color: var(--accent); background: #e6f2f5; }
  :root[data-theme="light"] .rf-sum { background: #ffffff; border-color: #cddde5; }
  @media (max-width: 480px) { .sum-tot { grid-template-columns: 1fr; } .opt { gap: 10px; padding: 12px; } }
  .pk-badge { background: var(--accent); color: var(--accent-ink); box-shadow: 0 6px 18px -6px color-mix(in srgb, var(--accent) 70%, transparent); }
  /* Форма: у стилі сайту — без «коробок», типографіка й тонкі лінії */
  :root[data-theme] .rf { gap: 30px; }
  :root[data-theme] .rf-set legend { margin-bottom: 8px; font-size: 13px; letter-spacing: .06em; color: var(--spark); }
  :root[data-theme] .rf-set legend small { color: var(--muted); }
  :root[data-theme] .picks { gap: 0; }
  :root[data-theme] .opt { background: none; border: 0; border-bottom: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); border-radius: 0; padding: 16px 0; transition: border-color .25s; }
  :root[data-theme] .picks .opt:first-child { border-top: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); }
  :root[data-theme] .opt:hover { background: none; }
  :root[data-theme] .opt:hover .o-main b { color: var(--accent); }
  :root[data-theme] .opt:has(input:checked) { background: none; border-bottom-color: var(--accent); }
  :root[data-theme] .opt:has(input:checked) .o-main b { color: var(--accent); }
  :root[data-theme] .o-main b { font-weight: 400; font-size: 22px; letter-spacing: -0.02em; line-height: 1.15; transition: color .2s; }
  :root[data-theme] .o-main small { font-size: 14px; font-weight: var(--body-weight); }
  :root[data-theme] .o-price { font-weight: 400; font-size: 20px; letter-spacing: -0.01em; }
  :root[data-theme] .rf-f { color: var(--muted); font-size: 12px; gap: 4px; }
  :root[data-theme] .rf-f input, :root[data-theme] .rf-f select, :root[data-theme] .rf-f textarea { background: transparent; border: 0; border-bottom: 1px solid color-mix(in srgb, var(--fg) 30%, transparent); border-radius: 0; padding: 12px 0; min-height: 46px; font-size: 18px; font-weight: var(--body-weight); color: var(--fg); box-shadow: none; }
  :root[data-theme] .rf-f select { padding-right: 26px; background-position: calc(100% - 10px) 55%, calc(100% - 4px) 55%; }
  :root[data-theme] .rf-f textarea { min-height: 110px; }
  :root[data-theme] .rf-f input:focus, :root[data-theme] .rf-f select:focus, :root[data-theme] .rf-f textarea:focus { background: transparent; border-bottom-color: var(--accent); box-shadow: 0 1px 0 0 var(--accent); }
  :root[data-theme] .rf-f .invalid, :root[data-theme] .rf-f [aria-invalid="true"] { border-bottom-color: #e5484d; }
  :root[data-theme] .rf-count { right: 0; }
  :root[data-theme] .chip span { background: transparent; border: 1px solid color-mix(in srgb, var(--fg) 28%, transparent); }
  :root[data-theme] .chip:hover span { background: transparent; border-color: var(--fg); }
  :root[data-theme] .chip input:checked + span { background: var(--accent); border-color: var(--accent); color: var(--accent-ink); }
  :root[data-theme] .rf-sum { background: none; border: 0; border-top: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); border-bottom: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); border-radius: 0; padding: 22px 0; }
  :root[data-theme] .rf-sum .sum-pkg b { font-size: 34px; letter-spacing: -0.035em; }
  :root[data-theme] .rf-sum .sum-pkg span { font-weight: 400; font-size: 22px; }
  :root[data-theme] .sum-tot b { font-weight: 400; font-size: 24px; letter-spacing: -0.02em; }
  :root[data-theme] .rf-reco { background: none; border-radius: 0; border-left: 2px solid var(--spark); padding: 4px 0 4px 16px; }
  :root[data-theme] .rf-status { background: none; border-radius: 0; border-left: 2px solid var(--accent); padding: 4px 0 4px 16px; }
  :root[data-theme] .rf-status[data-kind="error"] { background: none; border-left-color: #e5484d; }
  :root[data-theme] .rf-consent input { outline: 0; }
  .pk-mode { display: inline-flex; margin-top: 28px; padding: 4px; border-radius: 9999px; background: color-mix(in srgb, var(--fg) 8%, transparent); }
  .pk-mode button { min-height: 44px; padding: 0 22px; border: 0; border-radius: 9999px; background: none; color: var(--muted); font: 600 13px/1 var(--font); letter-spacing: .04em; text-transform: uppercase; cursor: pointer; transition: background-color .2s, color .2s; }
  .pk-mode button:hover { color: var(--fg); }
  .pk-mode button[aria-selected="true"] { background: var(--accent); color: var(--accent-ink); }
  [hidden] { display: none !important; }
  .xl { list-style: none; margin: 32px 0 0; padding: 0; max-width: 820px; }
  .xl li { display: flex; justify-content: space-between; align-items: baseline; gap: 20px; padding: 18px 0; border-bottom: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); }
  .xl li:first-child { border-top: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); }
  .xl span { font-size: clamp(18px, 2vw, 24px); font-weight: var(--body-weight); letter-spacing: -.02em; }
  .xl b { font-size: clamp(18px, 2vw, 22px); font-weight: 400; white-space: nowrap; color: var(--fg); }
  .picks-sub { margin: 18px 0 4px; font-size: 12px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }
  :root[data-theme="light"] .pk-mode { background: #e3edf2; border: 1px solid #cddde5; }
  /* Контакт: вибраний пакет */
  .rf-plan { padding: 22px 24px 20px; border-radius: 20px; border: 1px solid color-mix(in srgb, var(--accent) 55%, transparent); background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 14%, transparent), color-mix(in srgb, var(--accent) 5%, transparent)); box-shadow: 0 18px 50px -28px color-mix(in srgb, var(--accent) 70%, transparent); }
  .rf-plan[hidden] { display: none; }
  .pl-lbl { margin: 0 0 6px; font-size: 12px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--spark); }
  .pl-head { display: flex; justify-content: space-between; align-items: baseline; gap: 16px; flex-wrap: wrap; }
  .pl-head b { font-size: clamp(30px, 3.4vw, 42px); font-weight: 400; letter-spacing: -0.035em; line-height: 1.05; color: var(--fg); }
  .pl-head span { font-size: 22px; font-weight: 400; color: var(--accent); letter-spacing: -0.01em; }
  .rf-plan .pl-note { margin: 4px 0 0; font-size: 13px; color: var(--muted); }
  .rf-plan ul { list-style: none; margin: 14px 0 0; padding: 0; display: grid; grid-template-columns: 1fr; gap: 6px 22px; }
  @media (min-width: 560px) { .rf-plan ul { grid-template-columns: 1fr 1fr; } }
  .rf-plan li { position: relative; padding-left: 18px; font-size: 14px; font-weight: var(--body-weight); color: var(--soft); line-height: 1.35; }
  .rf-plan li::before { content: ""; position: absolute; left: 1px; top: .5em; width: 8px; height: 8px; background: var(--accent); clip-path: polygon(50% 0, 100% 100%, 0 100%); transform: rotate(90deg); }
  .rf-plan .pl-add { margin: 14px 0 0; font-size: 15px; font-weight: 600; color: var(--fg); }
  .rf-plan .pl-chg { margin-top: 10px; min-height: 36px; padding: 0; font-size: 13px; }
  :root[data-theme="light"] .rf-plan { background: #ffffff; border-color: var(--accent); box-shadow: 0 18px 40px -22px rgba(24, 124, 140, .5); }
  /* Додаткові послуги та FAQ пакетів */
  .xgrid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 20px; margin-top: 32px; }
  .pk.xc { padding: 24px; }
  .xc h3 { margin: 0; font-weight: 400; font-size: 24px; letter-spacing: -0.03em; line-height: 1.15; }
  .xc .pk-price { margin: 14px 0 12px; }
  .xc .pk-price b { font-size: 26px; white-space: nowrap; }
  .xc .pk-price { min-height: 2.2em; display: flex; align-items: flex-end; }
  .xc .pk-d { margin-top: 0; font-size: 15px; min-height: 0; margin-bottom: 18px; }
  .pfq-list { display: grid; }
  .pfq { border-bottom: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); }
  .pfq:first-child { border-top: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); }
  .pfq summary { list-style: none; cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 20px; min-height: 64px; padding: 18px 0; font-size: clamp(18px, 1.8vw, 24px); letter-spacing: -0.02em; line-height: 1.2; transition: color .2s; }
  .pfq summary::-webkit-details-marker { display: none; }
  .pfq summary::after { content: "+"; flex: none; font-size: 28px; font-weight: 200; color: var(--spark); transition: transform .25s; }
  .pfq[open] summary::after { transform: rotate(45deg); }
  .pfq summary:hover { color: var(--accent); }
  .pfq p { margin: 0 0 22px; max-width: 560px; font-size: 17px; font-weight: var(--body-weight); color: var(--soft); line-height: 1.55; }
  :root[data-theme="light"] .pfq, :root[data-theme="light"] .pfq:first-child { border-color: #c3d4dd; }
  /* Контактна форма: читабельні поля, без «білого» автозаповнення */
  :root { --field-bg: #0c161c; --field-bd: #34454f; }
  :root[data-theme="light"] { --field-bg: #ffffff; --field-bd: #aebfca; }
  :root[data-theme] .rf { gap: 22px; }
  :root[data-theme] .rf-f { color: var(--soft); font-size: 13px; gap: 8px; }
  :root[data-theme] .rf-f input, :root[data-theme] .rf-f select, :root[data-theme] .rf-f textarea { background: var(--field-bg); border: 1px solid var(--field-bd); border-radius: 14px; padding: 14px 16px; min-height: 52px; font-size: 17px; font-weight: 400; color: var(--fg); box-shadow: none; }
  :root[data-theme] .rf-f textarea { min-height: 150px; padding-bottom: 28px; line-height: 1.5; }
  :root[data-theme] .rf-f input::placeholder, :root[data-theme] .rf-f textarea::placeholder { color: var(--muted); opacity: .85; }
  :root[data-theme] .rf-f input:hover, :root[data-theme] .rf-f textarea:hover { border-color: color-mix(in srgb, var(--fg) 45%, transparent); }
  :root[data-theme] .rf-f input:focus, :root[data-theme] .rf-f select:focus, :root[data-theme] .rf-f textarea:focus { background: var(--field-bg); border-color: var(--accent); box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent) 28%, transparent); }
  :root[data-theme] .rf-f [aria-invalid="true"] { border-color: #e5484d; }
  :root[data-theme] .rf-count { right: 14px; bottom: 10px; }
  .rf-f input:-webkit-autofill, .rf-f input:-webkit-autofill:hover, .rf-f input:-webkit-autofill:focus, .rf-f textarea:-webkit-autofill { -webkit-text-fill-color: var(--fg); caret-color: var(--fg); -webkit-box-shadow: 0 0 0 1000px var(--field-bg) inset; box-shadow: 0 0 0 1000px var(--field-bg) inset; transition: background-color 600000s 0s; border-color: var(--field-bd); }
  :root[data-theme] .rf-consent input { accent-color: var(--accent); }
  .svc li.sl { display: block; padding: 0; }
  .svc-a { display: grid; grid-template-columns: 56px 1fr; gap: 6px 12px; padding: 22px 0; color: inherit; }
  .svc-a:hover h3 { color: var(--accent); transform: translateX(6px); }
  .svc-a:hover .n { color: var(--accent); }
  .svc-a p { grid-column: 2; margin: 6px 0 0; font-size: 18px; font-weight: var(--body-weight); color: var(--soft); max-width: 460px; }
  .svc-a h3 { margin: 0; font-weight: 400; font-size: clamp(26px, 3vw, 36px); letter-spacing: -0.03em; line-height: 1.15; transition: color .25s, transform .25s; }
  .svc-a .n { font-size: 14px; font-weight: 600; letter-spacing: .025em; color: var(--spark); padding-top: 10px; transition: color .25s; }
  /* вибір: кнопки в стані «вибрано», нижня панель, підсумок у контактах */
  .btn.pk-cta.on { background: transparent; color: var(--accent); box-shadow: inset 0 0 0 2px var(--accent); }
  .ghost.pk-cta.on, .ghost.pk-cta.on span { color: var(--accent); }
  .pk-cta.dis { opacity: .6; cursor: default; }
  button.ghost { background: none; border: 0; font-family: inherit; }
  body:has(.selbar:not([hidden])) main { padding-bottom: 96px; }
  .selbar { position: fixed; left: 50%; bottom: 14px; transform: translateX(-50%); z-index: 40; width: min(960px, calc(100% - 24px)); animation: sbIn .3s ease; }
  @keyframes sbIn { from { opacity: 0; transform: translate(-50%, 14px); } to { opacity: 1; transform: translate(-50%, 0); } }
  .selbar-in { display: flex; align-items: center; gap: 14px; padding: 12px 14px 12px 22px; border-radius: 22px; background: color-mix(in srgb, var(--bg) 88%, var(--fg)); border: 1px solid color-mix(in srgb, var(--accent) 55%, transparent); box-shadow: 0 20px 50px -18px rgba(0, 0, 0, .55); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); }
  .sb-txt { flex: 1; min-width: 0; display: grid; gap: 2px; }
  .sb-lbl { font-size: 11px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--spark); }
  .sb-items { font-size: 17px; font-weight: 400; letter-spacing: -.01em; color: var(--fg); overflow-wrap: anywhere; }
  .sb-tot { font-size: 14px; font-weight: 400; color: var(--accent); }
  :root[data-theme="light"] .selbar-in { background: #ffffff; border-color: var(--accent); box-shadow: 0 20px 40px -18px rgba(14, 34, 45, .35); }
  @media (max-width: 640px) { .selbar-in { flex-wrap: wrap; padding: 12px 14px; } .sb-txt { flex-basis: 100%; } .selbar-in .btn { flex: 1; } }
  .rf-plan .pl-sub { margin-top: 16px; padding-top: 12px; border-top: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); }
  .pl-line { display: flex; justify-content: space-between; gap: 14px; padding: 3px 0; font-size: 15px; color: var(--soft); }
  .pl-line b { font-weight: 400; color: var(--fg); } .pl-line span { color: var(--accent); white-space: nowrap; }
  .pl-tot { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 14px; margin-top: 16px; padding-top: 14px; border-top: 1px solid color-mix(in srgb, var(--fg) 14%, transparent); }
  .pl-tot span { display: block; font-size: 11px; font-weight: 600; letter-spacing: .05em; text-transform: uppercase; color: var(--muted); }
  .pl-tot b { display: block; margin-top: 2px; font-size: 22px; font-weight: 400; color: var(--fg); letter-spacing: -.01em; }
  .pl-act { display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-top: 12px; }
  .rf-plan .pl-clr { min-height: 36px; padding: 0; font-size: 13px; }
  /* Мобільний hero: показуємо лише активний етап з назвою + смужку прогресу */
  @media (max-width: 900px) {
    .stages { bottom: 22px; }
    .stages .row { align-items: center; gap: 16px; }
    .stages .it:not(.on) { display: none; }
    .stages .it.on { flex-direction: row; align-items: baseline; gap: 10px; opacity: 1; font-size: 13px; letter-spacing: .08em; white-space: nowrap; }
    .stages .it.on span { display: inline !important; }
    .stages .it.on b { font-size: 13px; }
    .stages .bar { height: 3px; }
  }
  .build { margin: 0; padding: 6px 0 0; text-align: center; font-size: 11px; color: var(--muted); opacity: .7; }
  /* Мобільні: панель керування каруселлю липне до низу екрана, кнопка вибору справа, футер вирівняно */
  @media (max-width: 900px) {
    .pjc .pjs, .pkc .pjs { width: calc(100% - 56px); }
    .pjc-btn { width: 44px; height: 44px; top: calc(50% - 46px); box-shadow: 0 8px 22px -8px rgba(0, 0, 0, .6); }
    .pjc-btn.prev { left: 2px; }
    .pjc-btn.next { right: 2px; }
    .pjc-foot { display: flex; align-items: center; justify-content: center; gap: 12px; margin: 8px 0 0; }
    .pjc-foot .pjc-count { font-size: 13px; }
    .pjc-dot { width: 22px; }
    .pk-cta { align-self: flex-end; }
    footer { padding: 36px 0 24px; }
    .ft-grid { grid-template-columns: 1fr 1fr; gap: 26px 16px; }
    .ft-brand { grid-column: 1 / -1; }
    .ft-col { text-align: center; }
    .ft-col ul { justify-items: center; }
    .ft-col:last-child { text-align: center; }
    .ft-col address { justify-items: center; }
    .ft-col:last-child { grid-column: 1 / -1; padding-top: 8px; border-top: 1px solid color-mix(in srgb, var(--fg) 12%, transparent); }
    .ft-col address { grid-template-columns: 1fr; }
    .ft-col address span, .ft-col address a { padding: 6px 0; }
    .ft-bottom { flex-direction: column; align-items: center; text-align: center; gap: 10px; }
    .ft-social { justify-content: center; margin: 0; gap: 0 18px; }
    footer .ft-top { margin-top: 4px; }
  }
  .pjc-nav { display: contents; }
  /* Формат ціни: «22 900 kr» і під ним «eks. mva.»; для місячних «899 kr / mnd» */
  .pkc .pk-price { display: block; }
  .pkc .pk-price b::after { content: " kr"; font-size: .46em; font-weight: 400; margin-left: .2em; letter-spacing: 0; }
  :root[lang="nb"] .pkc .pk-price.mo b::after { content: " kr / mnd"; }
  :root[lang="en"] .pkc .pk-price.mo b::after { content: " kr / month"; }
  :root[lang="nb"] .pkc .pk-price.hr b::after { content: " kr / time"; }
  :root[lang="en"] .pkc .pk-price.hr b::after { content: " kr / hour"; }
  .pkc .pk-price.nq b::after { content: none; }
  .pkc .pk-price .pk-unit { display: block; margin: 4px 0 0; font-size: 12px; }
  .legal-wrap { max-width: 860px; padding: clamp(24px, 4vw, 48px); border-radius: 28px; background: color-mix(in srgb, var(--bg) 84%, transparent); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); }
  .legal-updated { margin: 12px 0 0; color: var(--muted); font-size: 14px; }
  .legal-draft { margin: 20px 0 8px; padding: 14px 18px; border-radius: 16px; background: color-mix(in srgb, var(--spark) 14%, transparent); color: var(--fg); font-size: 15px; font-weight: 400; }
  .legal h2 { margin: 40px 0 10px; font-weight: 400; font-size: clamp(24px, 2.4vw, 32px); letter-spacing: -0.03em; line-height: 1.15; }
  .legal p { margin: 0 0 14px; font-size: 17px; font-weight: var(--body-weight); color: var(--soft); line-height: 1.6; }
  .page-first .reveal { opacity: 1; transform: none; transition: none; }
'''
css = css.replace('.pj h3', '.pj h2').replace('.pj:hover h3', '.pj:hover h2').replace('.pj-grid.one h3, .pjs h3', '.pj-grid.one h2, .pjs h2').replace('.pk h3', '.pk h2')
def esb(args, text):
    r = subprocess.run([ESB] + args, input=text.encode(), capture_output=True); assert r.returncode == 0, r.stderr.decode(); return r.stdout.decode()
css += '''
.links a.l, .nav .btn { white-space: nowrap; }
@media (min-width: 901px) and (max-width: 1240px) { .links { gap: 0; } .links a.l { padding-left: 9px; padding-right: 9px; font-size: 13px; } .nav .btn { padding: 0 16px; font-size: 12px; } }
'''
css += '\n.hero h1 .label { display: block; }\n'
css += open('/home/user/scratch/tools/about.css').read()
css += open('/home/user/scratch/tools/consent.css').read()
css += open('/home/user/scratch/tools/pk_extra.css').read()
css += open('/home/user/scratch/tools/pj_extra.css').read()
css += open('/home/user/scratch/tools/about_c.css').read()
css += open('/home/user/scratch/tools/contact_b.css').read()
css += open('/home/user/scratch/tools/about_k.css').read()
css += open('/home/user/scratch/tools/about_p.css').read()
css += open('/home/user/scratch/tools/home_p.css').read()
css += open('/home/user/scratch/tools/btn_glow.css').read()
css += open('/home/user/scratch/tools/light_home.css').read()
css = "@font-face{font-family:'Inter';font-style:normal;font-display:swap;font-weight:200 700;src:url(@@FONT@@) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}\n" + css
_fb0 = open('/home/user/scratch/fsub/inter-sub.woff2', 'rb').read()
_fn0 = hashed_early = 'inter-latin.' + hashlib.sha1(_fb0).hexdigest()[:8] + '.woff2'
css = css.replace('@@FONT@@', _fn0)
css_min = esb(['--loader=css', '--minify'], css)

# ───────── JS ─────────
def rj(a, b):
    global js
    assert a in js, a[:80]; js = js.replace(a, b, 1)
# маніфест статичний
a = js.index("  var man = document.getElementById('manText'), words = [];"); b = js.index("  function manState() {")
js = js[:a] + "  var man = document.getElementById('manText'), words = man ? [].slice.call(man.querySelectorAll('.w')) : [];\n" + js[b:]
rj("  function manState() {\n    var r = man.getBoundingClientRect();", "  function manState() {\n    if (!man) return;\n    var r = man.getBoundingClientRect();")
# мова: статична, лише динамічні рядки
a = js.index("  /* ── Мова"); b = js.index("  /* ── Карусель")
dyn_keys = ['pFrom','selOn','inclRent','plExt','plSup','plClr','sbExt','spPre','plChg','rnMin','recoT','recoB','sumT','sumIncl','sumAdd','sumOne','sumHalf','sumMon','sumNone','sumQuote','sumPerMo','sumUnsure','fmInc','oPkg0','xqb','pTime','eReq','eMail','eWhat','eCons','mSending','mOk','mMail','mErr','mCopied','sSubj','sWhat','sPkg','sTime','sDesc','sSite','sName','sEmail','sPhone','sComp','pcSlide','caps']
DYN = {l: {k: D[l][k] for k in dyn_keys} for l in LANGS}
for l in LANGS:
    d = D[l]
    DYN[l]['sup'] = {'basic': {'n': d['spPre'] + ' ' + d['sn1'], 'mo': 490}, 'standard': {'n': d['spPre'] + ' ' + d['sn2'], 'mo': 1490}, 'premium': {'n': d['spPre'] + ' ' + d['sn3'], 'mo': 3490}}
    DYN[l]['ext'] = {'xa%d' % i: {'n': d['xa%d' % i], 'p': d['xp%d' % i]} for i in range(1, 8)}
    DYN[l]['pk'] = {
        'start': {'n': d['pn1'], 'p': 14900, 'pre': '', 'items': [d[k] for k in ['p1a','p1b','p1c','p1d','p1e','p1f','p1g']]},
        'growth': {'n': d['pn2'], 'p': 24900, 'pre': d['pIn2'].rstrip(':'), 'items': [d[k] for k in ['p2a','p2b2','p2c','p2d','p2e','p2f']]},
        'complete': {'n': d['pn3'], 'p': 34900, 'pre': d['pIn3'].rstrip(':'), 'items': [d[k] for k in ['p3b','p3c','p3d','p3e','p3f','p3g']]},
        'shop': {'n': d['sh1'], 'p': 34900, 'fr': 1, 'pre': '', 'items': [d[k] for k in ['x3a','x3b','x3c','x3d','x3e','x3f']]},
        'hosting': {'n': d['hs1'], 'mo': 490, 'items': [d[k] for k in ['x1a','x1b','x1c','x1d','x1e']]}, 'support': {'n': d['sp1'], 'mo': 3500, 'items': [d[k] for k in ['x2a','x2b','x2c','x2d','x1e']]},
        'redesign': {'n': d['rds1'], 'p': 14900, 'fr': 1, 'pre': '', 'items': [d[k] for k in ['rdn6','rdn1','rdn2','rdn3','rdn4','rdn5']]},
        'redesignplus': {'n': d['rds2'], 'p': 24900, 'fr': 1, 'pre': '', 'items': [d[k] for k in ['rdq1','rdq2','rdq3','rdn1','rdn2','rdn3','rdn4','rdn5']]},
        'rstarter': {'n': d['rnPre'] + ' ' + d['rn1'], 'p': 0, 'mo': 499, 'rent': 1, 'pre': '', 'items': [d[k] for k in ['r1a','r1b','r1c','r1d','r1e','r1f','r1g','r1h']]},
        'rbusiness': {'n': d['rnPre'] + ' ' + d['rn2'], 'p': 0, 'mo': 990, 'rent': 1, 'pre': '', 'items': [d[k] for k in ['r2a','r2b','r1c','r2d','r1f','r2f','r2g','r2h','r2i']]},
        'rpremium': {'n': d['rnPre'] + ' ' + d['rn3'], 'p': 0, 'mo': 1790, 'rent': 1, 'pre': '', 'items': [d[k] for k in ['r3a','r3b','r3c','r3d','r3e','r3f','r2g','r3h','r2i']]}}
lang_js = '''  /* ── Мова: сторінки статичні (/no/, /en/); тут лише динамічні рядки ── */
  var I18N = %s;
  var lang = (root.getAttribute('lang') || 'en').slice(0, 2) === 'nb' ? 'no' : 'en', capsDirty = true;
  var hintEl = document.getElementById('hint');
  document.querySelectorAll('.lang a').forEach(function (a) { a.addEventListener('click', function () { try { localStorage.setItem('fg-lang', a.getAttribute('hreflang') === 'nb' ? 'no' : 'en'); } catch (e) {} }); });

''' % json.dumps(DYN, ensure_ascii=False, separators=(',', ':'))
js = js[:a] + lang_js + js[b:]
a_ = js.index("  document.getElementById('theme').addEventListener('click'"); b_ = js.index("  /* ── Nav ── */")
js = js[:a_] + '''  /* ── Тема: за сходом/заходом сонця в Норвегії; ручний вибір діє до найближчої зміни ── */
  function autoTheme(d) { return window.fgTheme ? window.fgTheme.auto(d) : 'dark'; }
  function nextSwitch() { return window.fgTheme ? window.fgTheme.next() : Date.now() + 36e5; }
  function currentTheme() {
    try { var o = JSON.parse(localStorage.getItem('fg-theme-override') || 'null'); if (o && (o.t === 'light' || o.t === 'dark') && o.until > Date.now()) return o.t; } catch (e) {}
    return autoTheme();
  }
  document.querySelectorAll('#theme, .mtheme').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('fg-theme-override', JSON.stringify({ t: next, until: nextSwitch() })); } catch (e) {}
    });
  });
  setInterval(function () { var t = currentTheme(); if (root.getAttribute('data-theme') !== t) root.setAttribute('data-theme', t); }, 30000);

''' + js[b_:]
rj("    document.addEventListener('fg-lang', function () { layout(); });\n", "")
rj("var target = reduce ? 1 : 0, p = target;\n  function readScroll() { if (reduce) return; var r = hero.getBoundingClientRect();", "var target = (reduce || !hero) ? 1 : 0, p = target;\n  function readScroll() { if (reduce || !hero) return; var r = hero.getBoundingClientRect();")
# фонові частинки (drift) насиченіші: світла тема .55, темна .3 (було .18)
rj("op = heroMode ? .95 : .18;", "op = heroMode ? .95 : (root.getAttribute('data-theme') === 'light' ? .85 : .38);")
# ?pkg=
rj("    document.querySelectorAll('[data-pkg]').forEach(function (a) { a.addEventListener('click', function () { $('rf-pkg').value = a.dataset.pkg; }); });",
   "    try { var q = new URLSearchParams(location.search).get('pkg'); if (['start', 'growth', 'complete', 'shop'].indexOf(q) > -1) $('rf-pkg').value = q; } catch (er) {}")
# ── продуктивність сцени: адаптивна якість, reduced-motion, нижчий DPR на слабких пристроях ──
rj("  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));",
   "  var weak = (navigator.hardwareConcurrency || 8) <= 4 || (navigator.deviceMemory || 8) <= 4, lowEnd = weak || innerWidth < 900;\n  var qual = weak ? .62 : (innerWidth < 900 ? .8 : 1), maxPR = lowEnd ? 1.5 : 2, dprNow = Math.min(devicePixelRatio || 1, maxPR);\n  renderer.setPixelRatio(dprNow);")
rj("  var cloud = new THREE.InstancedMesh(triGeo, pmat, N);",
   "  var cloud = new THREE.InstancedMesh(triGeo, pmat, N), NA = Math.floor(N * qual), sfac = 1 / Math.sqrt(qual); cloud.count = NA;")
rj("  var dummy = new THREE.Object3D(), clock = new THREE.Clock(),",
   "  var idleN = 40, slowN = 0, frN = 0; function wake() { idleN = 40; }\n  ['scroll', 'resize', 'pointermove', 'pointerdown', 'keydown'].forEach(function (ev) { addEventListener(ev, wake, { passive: true }); });\n  new MutationObserver(wake).observe(root, { attributes: true, attributeFilter: ['data-theme'] });\n  var dummy = new THREE.Object3D(), clock = new THREE.Clock(),")
rj("    requestAnimationFrame(frame);\n    if (!visible) return;\n    var t = clock.getElapsedTime();",
   "    requestAnimationFrame(frame);\n    if (!visible) return;\n    if (reduce) { if (idleN <= 0) return; idleN--; }\n    var t = reduce ? 0 : clock.getElapsedTime();")
rj("dt = Math.min(Math.max((t - lastT) * 60, 0), 8); lastT = t;",
   "dt = Math.min(Math.max((t - lastT) * 60, 0), 8); lastT = t;\n    /* адаптивна якість: якщо кадри повільні, поступово зменшуємо кількість частинок і DPR */\n    if (!reduce && ++frN > 30) { slowN += dt > 1.5 ? 1 : -1; if (slowN < 0) slowN = 0;\n      if (slowN > 40 && qual > .42) { qual -= .14; NA = Math.floor(N * qual); sfac = 1 / Math.sqrt(qual); cloud.count = NA; slowN = 0; if (dprNow > 1) { dprNow = 1; renderer.setPixelRatio(1); resize(); } } }")
rj("for (var k = 0, o = 0; k < N; k++, o += 3) {\n      var d = P[k], px, py, pz, kk;", "for (var k = 0, o = 0; k < NA; k++, o += 3) {\n      var d = P[k], px, py, pz, kk;")
rj("dummy.scale.setScalar(d.s * .55 * (name === 'drift' ? 1.15 : 1));", "dummy.scale.setScalar(d.s * .55 * sfac * (name === 'drift' ? 1.15 : 1));")
rj("hint.classList.add('show'); setTimeout(function () { hint.classList.remove('show'); }, 4200);", "if (hint) { hint.classList.add('show'); setTimeout(function () { hint.classList.remove('show'); }, 4200); }")
# перемішуємо частинки: інакше під час зменшення кількості пропадають цілі фрагменти логотипа (останній полігон)
rj("  var N = targets.length;\n", "  for (var si = targets.length - 1; si > 0; si--) { var sj = Math.floor(rnd() * (si + 1)), st = targets[si]; targets[si] = targets[sj]; targets[sj] = st; }\n  var N = targets.length;\n")
# three.js ліниво
rj("  /* ═════ СЦЕНА", '''  /* ── Мобільне меню ── */
  (function () {
    var nav = document.getElementById('nav'), b = document.getElementById('burger'); if (!b) return;
    function set(o) { nav.classList.toggle('open', o); b.setAttribute('aria-expanded', o ? 'true' : 'false'); }
    b.addEventListener('click', function (e) { e.stopPropagation(); set(!nav.classList.contains('open')); });
    document.getElementById('nav-links').addEventListener('click', function (e) { if (e.target.closest('a')) set(false); });
    document.addEventListener('click', function (e) { if (nav.classList.contains('open') && !nav.contains(e.target)) set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { set(false); b.focus(); } });
    addEventListener('resize', function () { if (innerWidth > 900) set(false); });
  })();

  /* ── Купити / орендувати ── */
  (function () {
    var tabs = [].slice.call(document.querySelectorAll('.pk-mode [role=tab]')); if (!tabs.length) return;
    function pick(t, focus) {
      tabs.forEach(function (b) { var on = b === t; b.setAttribute('aria-selected', on ? 'true' : 'false'); b.tabIndex = on ? 0 : -1; document.getElementById('mode-' + b.dataset.mode).hidden = !on; });
      if (focus) t.focus(); window.dispatchEvent(new Event('resize'));
    }
    tabs.forEach(function (b, i) {
      b.addEventListener('click', function () { pick(b); });
      b.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); pick(tabs[(i + 1) % tabs.length], true); } });
    });
    try { if (new URLSearchParams(location.search).get('mode') === 'rent') pick(tabs[1]); } catch (e) {}
  })();

  /* ═════ СЦЕНА''')
rj("  /* ═════ СЦЕНА", '''  /* ── Ліниве завантаження three.js (після першого рендеру, у простої) ── */
  function loadThree(cb) {
    var cv = document.createElement('canvas'), okgl = false; try { okgl = !!(cv.getContext('webgl2') || cv.getContext('webgl')); } catch (e) {}
    if (!okgl) { root.classList.add('no-webgl'); return; }
    var conn = navigator.connection;
    if (conn && conn.saveData) { root.classList.add('no-webgl'); return; }
    function idle(f) { if ('requestIdleCallback' in window) requestIdleCallback(f, { timeout: 1500 }); else setTimeout(f, 250); }
    function go() {
      var el = document.createElement('script'); el.src = (root.getAttribute('data-assets') || '') + '@@THREE@@'; el.async = true;
      el.onload = function () { cb(); root.classList.add('gl-ready'); };
      el.onerror = function () { root.classList.add('no-webgl'); };
      document.head.appendChild(el);
    }
    if (document.readyState === 'complete') idle(go); else addEventListener('load', function () { idle(go); });
  }
  function initScene() {
  /* ═════ СЦЕНА''')
rj("  frame();\n})();", "  frame();\n  }\n  loadThree(initScene);\n})();")
assert 'fg-lang' in js

a_ = js.index("  /* ── Карусель проєктів ── */"); b_ = js.index("  /* ── Перегляд на пристроях ── */")
js = js[:a_] + '''  /* ── Каруселі (проєкти, пакети) ── */
  (function () {
    var tr = function (k) { return (I18N[lang] || I18N.en)[k] || k; };
    function mobile() { return innerWidth <= 900; }
    document.querySelectorAll('.pjc').forEach(function (rt) {
      var stage = rt.querySelector('.pjc-stage'); if (!stage) return;
      var slides = [].slice.call(stage.children).filter(function (e) { return e.classList.contains('pjs'); }), N = slides.length;
      var dotsEl = rt.querySelector('.pjc-dots'), countEl = rt.querySelector('.pjc-count'), cur = +(rt.getAttribute('data-start') || 0), prevOff = [], dots = [];
      var gap = +(rt.getAttribute('data-gap') || 68), vis = +(rt.getAttribute('data-vis') || 1), ry0 = +(rt.getAttribute('data-ry') || 16);
      slides.forEach(function (sl, i) { var d = document.createElement('button'); d.type = 'button'; d.className = 'pjc-dot'; d.addEventListener('click', function () { go(i); }); dotsEl.appendChild(d); dots.push(d); });
      function off(i) { var o = ((i - cur) % N + N) % N; return o > N / 2 ? o - N : o; }
      function layout(initial) {
        var m = mobile();
        slides.forEach(function (sl, i) {
          var o = off(i), a = Math.abs(o), x = o * (m ? 108 : gap), sc = o === 0 ? 1 : (a === 1 ? .86 : .74), ry = -o * (m ? 0 : ry0);
          var op = o === 0 ? 1 : (m ? 0 : (a <= vis ? (a === 1 ? .55 : .28) : 0));
          var jump = prevOff[i] !== undefined && Math.abs(o - prevOff[i]) > 1;
          if (jump || initial) sl.classList.add('nt');
          sl.style.transform = 'translateX(' + x + '%) translateZ(' + (-140 * Math.min(a, 2)) + 'px) rotateY(' + ry + 'deg) scale(' + sc + ')';
          sl.style.opacity = op; sl.style.zIndex = 10 - a;
          sl.classList.toggle('is-on', o === 0); sl.classList.toggle('is-off', o !== 0);
          sl.setAttribute('aria-hidden', o === 0 ? 'false' : 'true'); if ('inert' in sl) sl.inert = o !== 0;
          sl.setAttribute('aria-label', (i + 1) + ' / ' + N);
          if (jump || initial) { void sl.offsetWidth; sl.classList.remove('nt'); }
          prevOff[i] = o;
        });
        dots.forEach(function (d, i) { d.setAttribute('aria-current', i === cur ? 'true' : 'false'); d.setAttribute('aria-label', tr('pcSlide') + ' ' + (i + 1)); });
        countEl.textContent = ('0' + (cur + 1)).slice(-2) + ' / ' + ('0' + N).slice(-2);
      }
      function go(i) { cur = ((i % N) + N) % N; layout(); }
      rt.querySelector('.pjc-btn.prev').addEventListener('click', function () { go(cur - 1); });
      rt.querySelector('.pjc-btn.next').addEventListener('click', function () { go(cur + 1); });
      rt.addEventListener('keydown', function (e) { if (e.target.closest && e.target.closest('input,textarea,select')) return; if (e.key === 'ArrowLeft') go(cur - 1); else if (e.key === 'ArrowRight') go(cur + 1); });
      var sx = 0, down = false, moved = false, dx = 0;
      slides.forEach(function (sl, i) { sl.addEventListener('click', function () { if (!moved && i !== cur) go(i); }); });
      stage.addEventListener('pointerdown', function (e) { if (e.target.closest('a,button,[role=tab]')) return; down = true; moved = false; sx = e.clientX; dx = 0; });
      stage.addEventListener('pointermove', function (e) { if (!down) return; dx = e.clientX - sx; if (Math.abs(dx) > 8) { moved = true; stage.classList.add('drag'); } });
      function end() { if (!down) return; down = false; stage.classList.remove('drag'); if (Math.abs(dx) > 50) go(cur + (dx < 0 ? 1 : -1)); setTimeout(function () { moved = false; }, 0); }
      stage.addEventListener('pointerup', end); stage.addEventListener('pointercancel', end); stage.addEventListener('pointerleave', end);
      if (!reduce) {
        stage.addEventListener('pointermove', function (e) {
          if (down) return; var on = stage.querySelector('.pjs.is-on > article'); if (!on) return; var b = on.getBoundingClientRect();
          var px = (e.clientX - b.left) / b.width - .5, py = (e.clientY - b.top) / b.height - .5;
          if (Math.abs(px) > .6 || Math.abs(py) > .6) { on.style.transform = ''; return; }
          on.style.transform = 'rotateX(' + (-py * 3).toFixed(2) + 'deg) rotateY(' + (px * 4).toFixed(2) + 'deg)';
        });
        stage.addEventListener('pointerleave', function () { var on = stage.querySelector('.pjs.is-on > article'); if (on) on.style.transform = ''; });
      }
      addEventListener('resize', function () { layout(true); });
      layout(true);
    });
  })();

''' + js[b_:]
a_ = js.index("  /* ── Форма запиту"); b_ = js.index("  /* ── Мобільне меню ── */")
js = js[:a_] + open('/home/user/scratch/tools/form3.js', encoding='utf-8').read() + js[b_:]
def hashed(name, ext, data):
    h = hashlib.sha1(data.encode() if isinstance(data, str) else data).hexdigest()[:8]; return '%s.%s.%s' % (name, h, ext)
three = open('/home/user/scratch/tools/three-lite.js', 'rb').read(); three = esb(['--minify', '--target=es2018'], three.decode()).encode()
three_name = hashed('three', 'js', three); open(OUT + '/assets/' + three_name, 'wb').write(three)
js = js.replace('@@THREE@@', three_name).replace('@@W3KEY@@', W3_KEY)
_ck = open('/home/user/scratch/tools/consent.js', encoding='utf-8').read().replace('@@GTM@@', GTM_ID)
_e = js.rindex('})();')
js = js[:_e] + _ck + open('/home/user/scratch/tools/prefetch.js', encoding='utf-8').read() + open('/home/user/scratch/tools/about.js', encoding='utf-8').read() + open('/home/user/scratch/tools/pkhelp.js', encoding='utf-8').read() + open('/home/user/scratch/tools/pjfilter.js', encoding='utf-8').read() + js[_e:]
js_min = esb(['--minify', '--target=es2018'], js)
js_name = hashed('app', 'js', js_min); open(OUT + '/assets/' + js_name, 'w', encoding='utf-8').write(js_min)
_aiw = esb(['--minify', '--target=es2018'], open('/home/user/scratch/tools/ai_widget.js', encoding='utf-8').read()); ai_name = hashed('ai', 'js', _aiw); open(OUT + '/assets/' + ai_name, 'w', encoding='utf-8').write(_aiw)
css_name = hashed('style', 'css', css_min); open(OUT + '/assets/' + css_name, 'w', encoding='utf-8').write(css_min)

# ───────── локалізація HTML ─────────
TAG = re.compile(r'(<(?P<t>\w+)(?P<a>[^>]*?)\sdata-i18n="(?P<k>[^"]+)"(?P<b>[^>]*)>)(?P<x>[^<]*)(</(?P=t)>)')
_HLW = {'no': {'hTitle': 'filigranets'}, 'en': {'hTitle': 'filigree'}}   # слова з градієнтом (додавайте ключі за потреби)
def localize(h, l):
    d = D[l]
    def rt(m):
        k = m.group('k'); assert k in d, k
        txt = H.escape(d[k], quote=False)
        if k in _HLW[l]: txt = re.sub(r'\b%s\b' % re.escape(_HLW[l][k]), '<span class="ab-hl">%s</span>' % _HLW[l][k], txt, count=1)
        return '<%s%s%s>%s</%s>' % (m.group('t'), m.group('a'), m.group('b'), txt, m.group('t'))
    h = TAG.sub(rt, h)
    for attr, tgt in (('data-i18n-aria', 'aria-label'), ('data-i18n-ph', 'placeholder'), ('data-i18n-alt', 'alt')):
        def ra(m):
            tag = m.group(0); k = re.search(attr + r'="([^"]+)"', tag).group(1); assert k in d, k
            tag = re.sub(tgt + r'="[^"]*"', '%s="%s"' % (tgt, H.escape(d[k], quote=True)), tag, count=1)
            return re.sub(r'\s' + attr + r'="[^"]+"', '', tag)
        h = re.sub(r'<[^>]*\s' + attr + r'="[^"]+"[^>]*>', ra, h)
    assert 'data-i18n' not in h, re.search(r'.{60}data-i18n.{60}', h).group(0)
    return h

def links(h, l, page):
    f = FILE[l]
    for a, b in [('href="#pricing?mode=rent"', 'href="%s?mode=rent"' % f['packages']), ('href="#pricing-extra"', 'href="%s#extra-services"' % f['packages']),
                 ('href="#services"', 'href="%s#services"' % ('' if page == 'home' else 'index.html')),
                 ('href="#approach"', 'href="%s#approach"' % ('' if page == 'home' else 'index.html')),
                 ('href="#faq"', 'href="%s#faq"' % ('' if page == 'home' else 'index.html')),
                 ('href="#case-studio"', 'href="%s"' % f['case']), ('href="#blog"', 'href="%s"' % f['blog']), ('href="#a1"', 'href="%s"' % f['a1']), ('href="#a2"', 'href="%s"' % f['a2']), ('href="#a3"', 'href="%s"' % f['a3']), ('href="#projects"', 'href="%s"' % f['projects']), ('href="#pricing"', 'href="%s"' % f['packages']),
                 ('href="#contact"', 'href="%s"' % f['contact']), ('href="#privacy"', 'href="%s"' % f['privacy']),
                 ('href="#terms"', 'href="%s"' % f['terms']), ('href="#about"', 'href="%s"' % f['about']), ('href="#cookies"', 'href="%s"' % f['cookies'])]:
        h = h.replace(a, b)
    h = h.replace('class="logo" href="#top"', 'class="logo" href="%s"' % ('#top' if page == 'home' else 'index.html'))
    return h

def lang_switch(l, page):
    o = 'en' if l == 'no' else 'no'
    cur = lambda x: ' aria-current="true"' if x == l else ''
    mk = lambda x, t: '<a href="../%s/%s" hreflang="%s" lang="%s"%s>%s</a>' % (x, '' if False else FILE[x][page], HL[x], HL[x], cur(x), t)
    return '<div class="lang" translate="no" role="group" aria-label="%s">%s%s</div>' % (D[l]['aLang'], mk('no', 'NO'), mk('en', 'EN'))

header = re.sub(r'\s*<a class="l" href="#(approach|faq)"[^>]*>[^<]*</a>', '', header)
assert 'href="#approach"' not in header and 'href="#faq"' not in header
header = header.replace('<nav class="links" aria-label="Main navigation" data-i18n-aria="aNav">', '<nav class="links" aria-label="Main navigation" data-i18n-aria="aNav">\n      <a class="l" href="@@HOME@@" data-i18n="nHome">Home</a>', 1)
header = header.replace('<a class="l" href="#contact" data-i18n="nCont">', '<a class="l" href="#about" data-i18n="nAbout">About us</a>\n      <a class="l" href="#contact" data-i18n="nCont">', 1)
header = header.replace('<nav class="links" ', '<nav class="links" id="nav-links" ', 1)
header = header.replace('</nav>\n    <div class="right">', '<a class="btn mnav-cta" href="#contact" data-i18n="discuss">Discuss a project</a>\n    </nav>\n    <div class="right">', 1)
header = header.replace('<a class="btn mnav-cta"', '<button class="mtheme" type="button"><svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><span class="t-l" data-i18n="thLight">Light theme</span><span class="t-d" data-i18n="thDark">Dark theme</span></button>\n      <a class="btn mnav-cta"', 1)
assert 'mtheme' in header
assert 'mnav-cta' in header
header = header.replace('data-i18n="discuss">Discuss a project</a>\n    </div>', 'data-i18n="discuss">Discuss a project</a>\n      <button class="burger" id="burger" type="button" aria-label="Menu" data-i18n-aria="aMenu" aria-expanded="false" aria-controls="nav-links"><span></span><span></span><span></span></button>\n    </div>', 1)
assert 'id="burger"' in header
# ───────── сторінки ─────────
footer = footer.replace('hello@example.com', 'post@filigranadigital.no')
footer = re.sub(r'<a href="tel:[^"]*">[^<]*</a>', '<a href="tel:+4746369563">+47 46 36 95 63</a>', footer)
footer = footer.replace('<li><a href="#services" data-i18n="nServ">', '<li><a href="#about" data-i18n="nAbout">About us</a></li>\n          <li><a href="#blog" data-i18n="nBlog">Blog</a></li>\n          <li><a href="#services" data-i18n="nServ">', 1)
footer = re.sub(r'<ul class="ft-social".*?</ul>', '<ul class="ft-social" aria-label="Social"><li><a href="https://www.instagram.com/filigrana_digital/" rel="noopener me" target="_blank">Instagram</a></li><li><a href="https://www.facebook.com/profile.php?id=61596969951692" rel="noopener me" target="_blank">Facebook</a></li></ul>', footer, count=1, flags=re.S)
footer = re.sub(r'\s*<li><a href="#accessibility"[^>]*>[^<]*</a></li>', '', footer)
exec(open('/home/user/scratch/tools/pk_extra.py', encoding='utf-8').read())
hero     = section('top')
hero = re.sub(r'<p class="label" data-i18n="hLabel">([^<]*)</p>\s*<h1 class="display" data-i18n="hTitle">([^<]*)</h1>', r'<h1 class="display"><span class="label" data-i18n="hLabel">\1</span> <span data-i18n="hTitle">\2</span></h1>', hero, count=1)
assert '<span class="label" data-i18n="hLabel">' in hero
services = section('services')
_svc = [('01', 'sv1', 'sv1p', '#contact?pkg=redesign'), ('02', 'sv2', 'sv2p', '#pricing'), ('03', 'sv3', 'sv3p', '#pricing?mode=rent'), ('04', 'sv4', 'sv4p', '#pricing-extra')]
if not EXTRAS_ENABLED: _svc = [s for s in _svc if s[1] != 'sv4']
_svc.append(('05', 'sv5', 'sv5p', '#contact'))
_svc = [(('%02d' % (i + 1)),) + s[1:] for i, s in enumerate(_svc)]
_li = ''.join('<li class="sl"><a class="svc-a" href="%s"><span class="n">%s</span><h3 data-i18n="%s">%s</h3><p data-i18n="%s">%s</p></a></li>' % (h, n, k, D['en'][k], kp, D['en'][kp]) for n, k, kp, h in _svc)
services = re.sub(r'<ul class="svc reveal">.*?</ul>', '<ul class="svc reveal">' + _li + '</ul>', services, count=1, flags=re.S)
manifesto = section('manifesto'); approach = section('approach').replace('data-form="exploded"', 'data-form="sphere"', 1); faq = section('faq')
_flow = '<p class="ap-lead" data-i18n="apLead">%s</p>' % D['en']['apLead']
_m = re.search(r'(<h2 class="h2"[^>]*data-i18n="apT"[^>]*>[^<]*</h2>)', approach); assert _m
approach = approach.replace(_m.group(1), _m.group(1) + '\n          ' + _flow, 1)
_case = '<section class="s" id="case" data-form="drift"><div class="wrap"><p class="label reveal" data-i18n="caseL">%s</p><div class="case reveal"><a href="#projects" tabindex="-1" aria-hidden="true"><img src="../assets/img/filigrana-studio-desktop.webp" data-i18n-alt="caseT" alt="" width="1440" height="900" loading="lazy" decoding="async"></a><div><h3 data-i18n="caseT">%s</h3><p data-i18n="caseP">%s</p><ul aria-label="Stack"><li>Booking</li><li>Blog</li><li>NO / EN</li></ul><a class="ghost" href="#projects"><span data-i18n="caseCta">%s</span> <span aria-hidden="true">→</span></a></div></div></div></section>' % (D['en']['caseL'], D['en']['caseT'], D['en']['caseP'], D['en']['caseCta'])
def _faq_items():
    out = []
    for i in range(1, len(FAQ) + 1):
        op = ''
        out.append('<div class="faq-item%s">\n          <h3><button type="button" class="faq-q" id="faq-q%d" aria-controls="faq-a%d" aria-expanded="%s"><span data-i18n="q%d">%s</span><i class="faq-ico" aria-hidden="true"></i></button></h3>\n          <div class="faq-a" id="faq-a%d" role="region" aria-labelledby="faq-q%d"><div><p data-i18n="a%d">%s</p></div></div>\n        </div>' % (op, i, i, 'false', i, D['en']['q%d' % i], i, i, i, D['en']['a%d' % i]))
    return '\n        '.join(out)
faq = re.sub(r'(<div class="faq reveal">\s*).*?(\s*</div>\s*</div>\s*</section>)', lambda m: m.group(1) + _faq_items() + m.group(2), faq, count=1, flags=re.S)
assert 'faq-q%d' % len(FAQ) in faq
projects = section('projects'); pricing = section('pricing'); contact = section('contact')
cta = '''  <section class="s cta" id="contact-cta" data-form="logo" data-side="right">
    <div class="wrap two">
      <div class="reveal">
        <p class="label" data-i18n="nCont">Contact</p>
        <h2 class="display" data-i18n="ctT">Tell us about your project.</h2>
        <p class="lead wide" data-i18n="ctLead">We reply within one business day and suggest the next steps.</p>
        <div class="cta-links">
          <a class="btn" href="#contact" data-i18n="ctOpen">Send a request</a>
          <a class="ghost" href="#pricing"><span data-i18n="lnPkg">See packages</span> <span aria-hidden="true">→</span></a>
          <a class="ghost" href="#projects"><span data-i18n="lnPj">See our projects</span> <span aria-hidden="true">→</span></a>
        </div>
      </div>
      <div class="vis" aria-hidden="true"></div>
    </div>
  </section>'''
faq = faq.replace('<a class="inline" href="#contact">↓</a>', '<a class="inline" href="#contact">→</a>')
hero = re.sub(r'(<p class="lead"[^>]*>[^<]*</p>)', lambda m: m.group(1) + '\n          <p class="hero-price" data-i18n="hPrice">%s</p>' % D['en']['hPrice'], hero, count=1)
hero = re.sub(r'(<a class="btn" href="#contact"[^>]*>[^<]*</a>)', lambda m: m.group(1) + '\n            <a class="ghost" href="#pricing"><span data-i18n="seePrices">%s</span> <span aria-hidden="true">→</span></a>' % D['en']['seePrices'], hero, count=1)
assert 'hero-price' in hero and 'seePrices' in hero
projects = projects.replace('<section class="s" id="projects"', '<section class="s page-first" id="projects"').replace('<h2 class="h2" data-i18n="pjT">', '<h1 class="h2" data-i18n="pjT">')
projects = re.sub(r'(<h1 class="h2" data-i18n="pjT">[^<]*)</h2>', r'\1</h1>', projects)
def feat(keys): return ''.join('<li data-i18n="%s">%s</li>' % (k, D['en'][k]) for k in keys)
def card(n, price, ft, pre, badge, cls, btn):
    pop = ' pop' if cls else ''
    return (f'<article class="pk{pop} reveal">' + (f'<span class="pk-badge" data-i18n="p2b">{D["en"]["p2b"]}</span>' if badge else '') +
      f'<p class="pk-tag" data-i18n="tag{n}">{D["en"]["tag%d" % n]}</p><h2 data-i18n="pn{n}">{D["en"]["pn%d" % n]}</h2><p class="pk-d" data-i18n="pd{n}">{D["en"]["pd%d" % n]}</p>'
      f'<p class="pk-price"><span class="pk-from" data-i18n="pFix">{D["en"]["pFix"]}</span><b>{price}</b><span class="pk-unit" data-i18n="pUnit">{D["en"]["pUnit"]}</span></p>'
      + (f'<p class="pk-in" data-i18n="{pre}">{D["en"][pre]}</p>' if pre else '') +
      f'<ul class="pk-list">{feat(ft)}</ul><p class="pk-time" data-i18n="pTime">{D["en"]["pTime"]}</p>' + btn + '</article>')
pk_btn = lambda n, pkg, primary: ('<a class="btn pk-cta" href="#contact?pkg=%s" data-sel="%s" data-i18n="pc%d">%s</a>' % (pkg, pkg, n, D['en']['pc%d' % n]) if primary else
          '<a class="ghost pk-cta" href="#contact?pkg=%s" data-sel="%s"><span data-i18n="pc%d">%s</span> <span aria-hidden="true">→</span></a>' % (pkg, pkg, n, D['en']['pc%d' % n]))
def gcard(tag, name, desc, price_inner, pre, ft, tm, btn):
    return (f'<article class="pk"><p class="pk-tag" data-i18n="{tag}">{D["en"][tag]}</p><h2 data-i18n="{name}">{D["en"][name]}</h2><p class="pk-d" data-i18n="{desc}">{D["en"][desc]}</p>'
            f'<p class="pk-price{" mo" if "hsU" in price_inner else (" hr" if "xuh" in price_inner else (" nq" if "xr7" in price_inner else ""))}">{price_inner}</p><p class="pk-in" data-i18n="{pre}">{D["en"][pre]}</p><ul class="pk-list">{feat(ft)}</ul><p class="pk-time" data-i18n="{tm}">{D["en"][tm]}</p>{btn}</article>')
def scard(n, price):
    ft = {1: ['s1a','s1b','s1c','s1d','s1e'], 2: ['s2a','s2b','s2c'], 3: ['s3a','s3b','s3c','s3d']}[n]
    pre = {1: 'pIn1', 2: 'spIn2', 3: 'spIn3'}[n]
    btn = '<a class="btn pk-cta" href="#contact?support=%s" data-sup="%s" data-i18n="sb%d">%s</a>' % (('basic', 'standard', 'premium')[n - 1], ('basic', 'standard', 'premium')[n - 1], n, D['en']['sb%d' % n])
    c = gcard('sx%d' % n, 'sn%d' % n, 'sd%d' % n, '<b>%s</b><span class="pk-unit" data-i18n="hsU">%s</span>' % (price, D['en']['hsU']), pre, ft, 'smT', btn)
    if n == 2: c = c.replace('<article class="pk">', '<article class="pk pop"><span class="pk-badge" data-i18n="rnRec">%s</span>' % D['en']['rnRec'], 1)
    return c
_sl = lambda c: '<div class="pjs" role="group" aria-roledescription="slide">%s</div>' % c
_ar = ('<button type="button" class="pjc-btn prev" aria-label="Previous package" data-i18n-aria="pkPrev"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>'
       '<button type="button" class="pjc-btn next" aria-label="Next package" data-i18n-aria="pkNext"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>')
_shop = gcard('xt3', 'sh1', 'xd3', '<b data-i18n="shP2">%s</b><span class="pk-unit" data-i18n="pUnit">%s</span>' % (D['en']['shP2'], D['en']['pUnit']), 'pIn1', ['x3a','x3b','x3c','x3d','x3e','x3f'], 'xtm3',
              '<a class="btn pk-cta" href="#contact?pkg=shop" data-sel="shop" data-i18n="pc4">%s</a>' % D['en']['pc4'])
_redesignplus = gcard('rdt2', 'rds2', 'rdd2', '<b data-i18n="rdP2">%s</b><span class="pk-unit" data-i18n="pUnit">%s</span>' % (D['en']['rdP2'], D['en']['pUnit']), 'pIn1', ['rdq1','rdq2','rdq3','rdn1','rdn2','rdn3','rdn4','rdn5'], 'pTime',
                  '<a class="btn pk-cta" href="#contact?pkg=redesignplus" data-sel="redesignplus" data-i18n="pc6">%s</a>' % D['en']['pc6'])
_redesign = gcard('rdt', 'rds1', 'rdd', '<b data-i18n="rdP">%s</b><span class="pk-unit" data-i18n="pUnit">%s</span>' % (D['en']['rdP'], D['en']['pUnit']), 'pIn1', ['rdn6','rdn1','rdn2','rdn3','rdn4','rdn5'], 'pTime',
                  '<a class="btn pk-cta" href="#contact?pkg=redesign" data-sel="redesign" data-i18n="pc5">%s</a>' % D['en']['pc5'])
pricing = f'''  <section class="s page-first" id="pricing" data-form="sphere" data-side="right">
    <div class="wrap two pk-top">
      <div>
        <p class="label" data-i18n="pkL">Packages</p>
        <h1 class="h2" data-i18n="pkT">{D['en']['pkT']}</h1>
        <p class="lead wide" data-i18n="pkLead">{D['en']['pkLead']}</p>
      </div>
      <div class="vis" aria-hidden="true"></div>
    </div>
  </section>

  <section class="s pk-sec" id="plans" data-form="drift">
    <div class="wrap">
      <h2 class="h2" data-i18n="bnT">{D['en']['bnT']}</h2>
      <p class="lead wide" data-i18n="bnLead">{D['en']['bnLead']}</p>
      <div class="pjc pkc reveal" id="pkc" role="region" aria-roledescription="carousel" aria-label="Packages" data-i18n-aria="pkAria" tabindex="0" data-gap="108" data-vis="1" data-start="3" data-ry="10">
        <div class="pjc-stage">
          {_sl(_redesign)}
          {_sl(_redesignplus)}
          <div class="pjs" role="group" aria-roledescription="slide">{card(1, '14 900', ['p1a','p1b','p1c','p1d','p1e','p1f','p1g'], 'pIn1', False, False, pk_btn(1, 'start', True)).replace(' reveal">', '">', 1)}</div>
          <div class="pjs" role="group" aria-roledescription="slide">{card(2, '24 900', ['p2a','p2b2','p2c','p2d','p2e','p2f'], 'pIn2', True, True, pk_btn(2, 'growth', True)).replace(' reveal">', '">', 1)}</div>
          <div class="pjs" role="group" aria-roledescription="slide">{card(3, '34 900', ['p3b','p3c','p3d','p3e','p3f','p3g'], 'pIn3', False, False, pk_btn(3, 'complete', True)).replace(' reveal">', '">', 1)}</div>
          {_sl(_shop)}
        </div>
        <button type="button" class="pjc-btn prev" aria-label="Previous package" data-i18n-aria="pkPrev"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
        <button type="button" class="pjc-btn next" aria-label="Next package" data-i18n-aria="pkNext"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>
        <div class="pjc-foot"><span class="pjc-count" aria-live="polite">02 / 03</span><div class="pjc-dots"></div></div>
      </div>
      <p class="pk-note reveal" data-i18n="pkNote">{D['en']['pkNote']}</p>
    </div>
  </section>

  @@CMP_BUY@@
  <section class="s pk-sec" id="support-plans" data-form="drift">
    <div class="wrap">
      <p class="label" data-i18n="spL">{D['en']['spL']}</p>
      <h2 class="h2" data-i18n="spT">{D['en']['spT']}</h2>
      <p class="lead wide" data-i18n="spLead">{D['en']['spLead']}</p>
      <div class="pjc pkc reveal" id="spc" role="region" aria-roledescription="carousel" aria-label="Support plans" data-i18n-aria="spAria" tabindex="0" data-gap="108" data-vis="1" data-start="1" data-ry="10">
        <div class="pjc-stage">
          {_sl(scard(1, '490'))}
          {_sl(scard(2, '1 490'))}
          {_sl(scard(3, '3 490'))}
        </div>
        {_ar}
        <div class="pjc-foot"><span class="pjc-count" aria-live="polite">02 / 03</span><div class="pjc-dots"></div></div>
      </div>
    </div>
  </section>'''
_toggle = ('<div class="pk-mode" role="tablist" aria-label="%s" data-i18n-aria="mdAria"><button type="button" role="tab" id="md-buy" aria-selected="true" aria-controls="mode-buy" data-mode="buy" data-i18n="mdBuy">%s</button>'
           '<button type="button" role="tab" id="md-rent" aria-selected="false" aria-controls="mode-rent" data-mode="rent" tabindex="-1" data-i18n="mdRent">%s</button></div>') % (D['en']['mdAria'], D['en']['mdBuy'], D['en']['mdRent'])
_i = pricing.index('</p>', pricing.index('data-i18n="pkLead"')) + 4
pricing = pricing[:_i] + '\n        ' + _toggle + pricing[_i:]
_j = pricing.index('<section class="s pk-sec" id="plans"')
pricing = pricing[:_j] + '@@PK_FINDER@@\n  ' + pricing[_j:]; _j += len('@@PK_FINDER@@\n  ')
def rcard(n, price, ft, badge):
    c = gcard('rt%d' % n, 'rn%d' % n, 'rd%d' % n, '<b>%s</b><span class="pk-unit" data-i18n="hsU">%s</span>' % (price, D['en']['hsU']), 'pIn1', ft, 'rnTm',
              '<a class="btn pk-cta" href="#contact?pkg=%s" data-sel="%s" data-i18n="rc%d">%s</a>' % (('rstarter', 'rbusiness', 'rpremium')[n - 1], ('rstarter', 'rbusiness', 'rpremium')[n - 1], n, D['en']['rc%d' % n]))
    if badge: c = c.replace('<article class="pk">', '<article class="pk pop"><span class="pk-badge" data-i18n="rnRec">%s</span>' % D['en']['rnRec'], 1)
    return c
_slide = lambda c: '<div class="pjs" role="group" aria-roledescription="slide">%s</div>' % c
_arrows = ('<button type="button" class="pjc-btn prev" aria-label="Previous package" data-i18n-aria="pkPrev"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>'
           '<button type="button" class="pjc-btn next" aria-label="Next package" data-i18n-aria="pkNext"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>')
_xl = ''.join('<li><span data-i18n="xa%d">%s</span><b data-i18n="xp%d">%s</b></li>' % (i, D['en']['xa%d' % i], i, D['en']['xp%d' % i]) for i in range(1, 8))
_rent = f"""
  <div id="mode-rent" role="tabpanel" aria-labelledby="md-rent" hidden>
  <section class="s pk-sec" id="rent-plans" data-form="drift">
    <div class="wrap">
      <h2 class="h2" data-i18n="rnT">{D['en']['rnT']}</h2>
      <p class="lead wide" data-i18n="rnLead">{D['en']['rnLead']}</p>
      <div class="pjc pkc reveal" id="rnc" role="region" aria-roledescription="carousel" aria-label="Rental plans" data-i18n-aria="rnAria" tabindex="0" data-gap="108" data-vis="1" data-start="1" data-ry="10">
        <div class="pjc-stage">
          {_slide(rcard(1, '499', ['r1a','r1b','r1c','r1d','r1e','r1f','r1g','r1h'], False))}
          {_slide(rcard(2, '990', ['r2a','r2b','r1c','r2d','r1f','r2f','r2g','r2h','r2i'], True))}
          {_slide(rcard(3, '1 790', ['r3a','r3b','r3c','r3d','r3e','r3f','r2g','r3h','r2i'], False))}
        </div>
        {_arrows}
        <div class="pjc-foot"><span class="pjc-count" aria-live="polite">02 / 03</span><div class="pjc-dots"></div></div>
      </div>
      <p class="pk-note reveal" data-i18n="rnNote">{D['en']['rnNote']}</p>
    </div>
  </section>
  @@CMP_RENT@@
  </div>"""
_cat = {1: 'xk1', 2: 'xk1', 3: 'xk1', 5: 'xk2', 6: 'xk2', 4: 'xk3', 7: 'xk3'}
def xcard(i):
    btn = '<a class="btn pk-cta" href="#contact?extra=xa%d" data-ext="xa%d" data-i18n="xAdd">%s</a>' % (i, i, D['en']['xAdd'])
    return gcard(_cat[i], 'xa%d' % i, 'xe%d' % i, '<b data-i18n="xr%d">%s</b>' % (i, D['en']['xr%d' % i]) + ('' if i == 7 else '<span class="pk-unit" data-i18n="%s">%s</span>' % (('xuh' if i == 4 else 'xu'), D['en']['xuh' if i == 4 else 'xu'])), 'pIn1', ['xb%da' % i, 'xb%db' % i, 'xb%dc' % i], 'xtmE', btn)
_ec = ''.join(_sl(xcard(i)) for i in (1, 2, 3, 5, 6, 4, 7))
_fq = ''.join('<details class="pfq reveal"><summary data-i18n="pf%d">%s</summary><p data-i18n="pa%d">%s</p></details>' % (i, D['en']['pf%d' % i], i, D['en']['pa%d' % i]) for i in range(1, 7))
_extras_html = f"""
  <section class="s pk-sec" id="extra-services" data-form="drift">
    <div class="wrap">
      <p class="label" data-i18n="rxL">{D['en']['rxL']}</p>
      <h2 class="h2" data-i18n="rxT">{D['en']['rxT']}</h2>
      <div class="pjc pkc reveal" id="xsc" role="region" aria-roledescription="carousel" aria-label="Extra services" data-i18n-aria="xsAria" tabindex="0" data-gap="108" data-vis="1" data-start="1" data-ry="10">
        <div class="pjc-stage">{_ec}</div>
        {_ar}
        <div class="pjc-foot"><span class="pjc-count" aria-live="polite">02 / 07</span><div class="pjc-dots"></div></div>
      </div>
    </div>
  </section>
"""
_faq_html = f"""
  <section class="s pk-sec" id="plan-faq" data-form="drift">
    <div class="wrap two">
      <div class="reveal sticky-col"><p class="label" data-i18n="pfL">{D['en']['pfL']}</p><h2 class="h2" data-i18n="pfT">{D['en']['pfT']}</h2></div>
      <div class="pfq-list">{_fq}</div>
    </div>
  </section>"""
_selbar = '''
  <div class="selbar" id="selbar" role="region" aria-label="Your selection" data-i18n-aria="sbAria" hidden>
    <div class="selbar-in">
      <div class="sb-txt"><span class="sb-lbl" data-i18n="sbL">%s</span><span class="sb-items" id="sb-items"></span><span class="sb-tot" id="sb-tot"></span></div>
      <button type="button" class="ghost" id="sb-clear" data-i18n="sbClr">%s</button>
      <a class="btn" href="#contact" data-i18n="sbGo">%s</a>
    </div>
  </div>''' % (D['en']['sbL'], D['en']['sbClr'], D['en']['sbGo'])
pricing = pricing[:_j] + '<div id="mode-buy" role="tabpanel" aria-labelledby="md-buy">\n  ' + pricing[_j:] + '\n  </div>' + _rent + (_extras_html if EXTRAS_ENABLED else '') + '@@PK_TAIL@@' + _faq_html + _selbar
contact = contact.replace('<section class="s cta" id="contact"', '<section class="s cta page-first" id="contact"').replace('<h2 class="display" data-i18n="ctT">', '<h1 class="display" data-i18n="ctT">')
contact = re.sub(r'(<h1 class="display" data-i18n="ctT">[^<]*)</h2>', r'\1</h1>', contact)
for nm, blk in (('projects', projects), ('pricing', pricing), ('contact', contact)): assert '<h1' in blk, nm

projects = projects.replace('<h3 ', '<h2 ').replace('</h3>', '</h2>')
exec(open('/home/user/scratch/tools/pj_extra.py', encoding='utf-8').read())
_ps = projects.index('<div class="pjc reveal" id="pjc"'); _pe = projects.rindex('    </div>\n  </section>')
_art = re.search(r'<article class="pj">.*?</article>', projects[_ps:], re.S).group(0)
_art = _art.replace('<article class="pj">', '<article class="pj" id="case-studio" data-cat="%s">' % PROJECTS[0]['cat'], 1)
_art = _art.replace('<a class="ghost pj-cta"', '@@PJ_MC@@\n            <a class="ghost pj-cta"', 1); assert '@@PJ_MC@@' in _art
_arts = ''.join(_art.replace('data-cat="%s"' % PROJECTS[0]['cat'], 'data-cat="%s"' % _p['cat'], 1).replace('@@PJ_MC@@', '@@PJ_MC%d@@' % _i) for _i, _p in enumerate(PROJECTS))
projects = projects[:_ps] + '@@PJ_FILTER@@<div class="pj-list reveal">' + _arts + '</div>\n      @@PJ_CTA@@\n' + projects[_pe:]
contact = re.sub(r'<select name="pkg" id="rf-pkg">.*?</select>', lambda m: '<select name="pkg" id="rf-pkg"><option value="" data-i18n="oPkg0">%s</option>%s</select>' % (D['en']['oPkg0'], ''.join('<option value="%s" data-i18n="oPkg%d">%s</option>' % (v, i, D['en']['oPkg%d' % i]) for i, v in ((1, 'start'), (2, 'growth'), (3, 'complete'), (4, 'shop')))), contact, count=1, flags=re.S)
_form = f'''<form class="rf" id="rf" novalidate data-change="@@CHANGE@@">
          <aside class="rf-plan" id="rf-plan" hidden aria-live="polite"></aside>
          <div class="rf-row">
            <label class="rf-f"><span data-i18n="fmName">{D['en']['fmName']}</span>
              <input type="text" name="name" id="rf-name" autocomplete="name" required aria-describedby="e-name"><span class="rf-err" id="e-name" role="alert"></span></label>
            <label class="rf-f"><span data-i18n="fmEmail">{D['en']['fmEmail']}</span>
              <input type="email" name="email" id="rf-email" autocomplete="email" required aria-describedby="e-email"><span class="rf-err" id="e-email" role="alert"></span></label>
          </div>
          <div class="rf-row">
            <label class="rf-f"><span data-i18n="fmPhone">{D['en']['fmPhone']}</span>
              <input type="tel" name="phone" id="rf-phone" autocomplete="tel"></label>
            <label class="rf-f"><span data-i18n="fmComp">{D['en']['fmComp']}</span>
              <input type="text" name="company" id="rf-comp" autocomplete="organization"></label>
          </div>
          <fieldset class="rf-needs"><legend data-i18n="ctNeedT">{D['en']['ctNeedT']}</legend>{''.join('<label class="rf-chk"><input type="checkbox" name="need" value="%s" id="rf-n-%s"><span data-i18n="ctN%d">%s</span></label>' % (v, v, i, D['en']['ctN%d' % i]) for i, v in ((1, 'redesign'), (2, 'new'), (3, 'rent'), (4, 'seo')))}</fieldset>
          <label class="rf-f"><span data-i18n="fmSite">{D['en']['fmSite']}</span>
            <input type="text" name="site" id="rf-site" inputmode="url" autocomplete="url" maxlength="160" data-i18n-ph="fmSitePh" placeholder="{D['en']['fmSitePh']}"></label>
          <label class="rf-f"><span data-i18n="fmDesc">{D['en']['fmDesc']}</span>
            <textarea name="desc" id="rf-desc" rows="5" maxlength="600" required data-i18n-ph="phDesc" placeholder="{D['en']['phDesc']}" aria-describedby="e-desc"></textarea>
            <span class="rf-count" id="rf-count" aria-hidden="true">0 / 600</span>
            <span class="rf-err" id="e-desc" role="alert"></span>
          </label>
          <div class="rf-hp" aria-hidden="true"><label>Website <input type="text" name="website" id="rf-hp" tabindex="-1" autocomplete="off"></label></div>
          <label class="rf-consent"><input type="checkbox" id="rf-consent" aria-describedby="e-cons"><span><span data-i18n="fmConsent">{D['en']['fmConsent']}</span> <a href="#privacy" data-i18n="fPriv">{D['en']['fPriv']}</a></span></label>
          <p class="rf-err" id="e-cons" role="alert"></p>
          <div class="rf-actions">
            <button class="btn" type="submit" id="rf-send" data-i18n="fmSend">{D['en']['fmSend']}</button>
            <p class="rf-or"><span data-i18n="fmOr">{D['en']['fmOr']}</span> <a href="mailto:post@filigranadigital.no">post@filigranadigital.no</a></p>
          </div>
          <div class="rf-status" id="rf-status" role="status" aria-live="polite" hidden>
            <p id="rf-msg"></p>
          </div>
          <div class="rf-next" id="rf-next" hidden><h2 data-i18n="nxT">{D['en']['nxT']}</h2><ol>{''.join('<li><span class="n">%d</span><span data-i18n="nx%d">%s</span></li>' % (i, i, D['en']['nx%d' % i]) for i in (1, 2, 3))}</ol></div>
        </form>'''
_a = contact.index('<form class="rf" id="rf" novalidate>'); _b = contact.index('</form>', _a) + len('</form>')
contact = contact[:_a] + _form + contact[_b:]
assert 'rf-plan' in contact and 'rf-sum' not in contact
_side = ('<aside class="ct-side reveal"><h2 data-i18n="sdT">%s</h2><dl>'
         '<div><dt data-i18n="sdMail">%s</dt><dd><a href="mailto:post@filigranadigital.no">post@filigranadigital.no</a></dd></div>'
         '<div><dt data-i18n="sdTel">%s</dt><dd><a href="tel:+4746369563">+47 46 36 95 63</a></dd></div>'
         '<div><dt data-i18n="sdRep">%s</dt><dd data-i18n="sdRepV">%s</dd></div>'
         '<div><dt data-i18n="sdPlace">%s</dt><dd>Bryne, Rogaland</dd></div>'
         '<div><dt data-i18n="sdOrg">%s</dt><dd>938 905 347</dd></div></dl></aside>') % tuple(D['en'][k] for k in ('sdT', 'sdMail', 'sdTel', 'sdRep', 'sdRepV', 'sdPlace', 'sdOrg'))
_cf = ('<section class="s ct-faq" id="form-faq" data-form="drift"><div class="wrap"><h2 class="h2" data-i18n="cfT">%s</h2><div class="pfq-list">%s</div></div></section>') % (D['en']['cfT'], ''.join('<details class="pfq reveal"><summary data-i18n="cq%d">%s</summary><p data-i18n="ca%d">%s</p></details>' % (i, D['en']['cq%d' % i], i, D['en']['ca%d' % i]) for i in (1, 2, 3)))
_vi = contact.index('<div class="vis" aria-hidden="true"></div>'); contact = contact[:_vi] + _side + contact[_vi + len('<div class="vis" aria-hidden="true"></div>'):]
contact = contact.replace('<section class="s cta page-first" id="contact" data-form="logo" data-side="right">', '<section class="s cta page-first" id="contact" data-form="drift">')
_ce = contact.rindex('</section>'); contact = contact[:_ce + len('</section>')] + '\n  ' + _cf + contact[_ce + len('</section>'):]

_TOK = re.compile(r'\{\{(\w+)(?::([\w-]+))?\|([^}]*)\}\}')
def _tok(t, l, prefix):
    def f(m):
        k, v, txt = m.group(1), m.group(2), m.group(3)
        nm = {'leie': 'leieavtale-%s.pdf' % TERMS_VER, 'dpa': 'databehandleravtale-%s.pdf' % TERMS_VER, 'tv': ('vilkar-%s.pdf' if l == 'no' else 'terms-%s.pdf') % v}[k]
        return '<a href="%s%s" target="_blank" rel="noopener">%s</a>' % (prefix, nm, txt) if prefix is not None else txt
    return _TOK.sub(f, t)
def legal_page(pg):
    h = {}
    for l in LANGS:
        sec = ''.join('<h2>%s</h2>%s' % (H.escape(t, quote=False), ''.join('<p>%s</p>' % _tok(H.escape(x, quote=False), l, '../assets/') for x in ps)) for t, ps in LEGAL[l][pg])
        if pg == 'about':
            h[l] = ('<section class="s page-first legal" id="legal" data-form="drift"><div class="wrap legal-wrap"><p class="label">%s</p><h1 class="h2">%s</h1>%s'
                    '<p><a class="btn" href="#contact">%s</a> <a class="ghost" href="#pricing">%s</a></p></div></section>') % ({'en': 'About', 'no': 'Om oss'}[l], LEGAL_TITLE[l][pg], sec, {'en': 'Contact us', 'no': 'Kontakt oss'}[l], {'en': 'See packages', 'no': 'Se pakker'}[l])
            continue
        h[l] = ('<section class="s page-first legal" id="legal" data-form="drift"><div class="wrap legal-wrap"><p class="label">%s</p><h1 class="h2">%s</h1><p class="legal-updated">%s</p>'
                '%s%s</div></section>') % (LEGAL_LABEL[l], LEGAL_TITLE[l][pg], UPD[l], ('<p class="legal-draft" role="note">%s</p>' % DRAFT[l]) if SHOW_DRAFT else '', sec)
    return h
LEGAL_HTML = {pg: legal_page(pg) for pg in ('privacy', 'terms', 'cookies')}
exec(open('/home/user/scratch/tools/about_page.py', encoding='utf-8').read())
LEGAL_HTML['about'] = about_page_p()
exec(open('/home/user/scratch/tools/pj_extra.py', encoding='utf-8').read())
LEGAL_HTML['case'] = case_page()
LEGAL_HTML['blog'] = {l_: blog_index_html(l_) for l_ in ('no', 'en')}
LEGAL_HTML['projects'] = {l_: projects_page(l_) for l_ in ('no', 'en')}
exec(open('/home/user/scratch/tools/pk_page.py', encoding='utf-8').read())
LEGAL_HTML['packages'] = {l_: packages_page(l_) for l_ in ('no', 'en')}
for _k in ('a1', 'a2', 'a3'): LEGAL_HTML[_k] = {l_: art_html(_k, l_) for l_ in ('no', 'en')}
_ck_fac = ('<dl class="ck-dl"><div><dt data-i18n="sdMail">%s</dt><dd><a href="mailto:post@filigranadigital.no">post@filigranadigital.no</a></dd></div><div><dt data-i18n="sdTel">%s</dt><dd><a href="tel:+4746369563">+47 46 36 95 63</a></dd></div>'
           '<div><dt data-i18n="sdRep">%s</dt><dd data-i18n="sdRepV">%s</dd></div><div><dt data-i18n="sdPlace">%s</dt><dd>Bryne, Rogaland</dd></div><div><dt data-i18n="sdOrg">%s</dt><dd>938 905 347</dd></div></dl>') % tuple(D['en'][k] for k in ('sdMail', 'sdTel', 'sdRep', 'sdRepV', 'sdPlace', 'sdOrg'))
_ck_st = '<ol class="ck-steps">' + ''.join('<li><b data-i18n="ckS%d">%s</b><span data-i18n="ckS%dp">%s</span></li>' % (i, D['en']['ckS%d' % i], i, D['en']['ckS%dp' % i]) for i in (1, 2, 3)) + '</ol>'
_ck_faq = ''.join('<details class="pfq"><summary data-i18n="cq%d">%s</summary><p data-i18n="ca%d">%s</p></details>' % (i, D['en']['cq%d' % i], i, D['en']['ca%d' % i]) for i in (1, 2, 3))
contact = ('<section class="s page-first" id="contact" data-form="drift"><div class="wrap"><div class="kB"><div class="kB-l"><div><p class="ck-h" data-i18n="nCont">Contact</p><h1 data-i18n="ctT">%s</h1></div><p data-i18n="ctLead">%s</p>%s'
           '<div><p class="ck-h" data-i18n="ckH">%s</p>%s</div></div><div class="kB-r">%s</div></div>'
           '<div class="ck-faq" id="form-faq"><h2 data-i18n="cfT">%s</h2><div class="pfq-list">%s</div></div></div></section>') % (
           D['en']['ctT'], D['en']['ctLead'], _ck_fac, D['en']['ckH'], _ck_st, _form, D['en']['cfT'], _ck_faq)
_ck_fac = ('<dl class="ck-dl"><div><dt data-i18n="sdMail">%s</dt><dd><a href="mailto:post@filigranadigital.no">post@filigranadigital.no</a></dd></div><div><dt data-i18n="sdTel">%s</dt><dd><a href="tel:+4746369563">+47 46 36 95 63</a></dd></div>'
           '<div><dt data-i18n="sdRep">%s</dt><dd data-i18n="sdRepV">%s</dd></div><div><dt data-i18n="sdPlace">%s</dt><dd>Bryne, Rogaland</dd></div><div><dt data-i18n="sdOrg">%s</dt><dd>938 905 347</dd></div></dl>') % tuple(D['en'][k] for k in ('sdMail', 'sdTel', 'sdRep', 'sdRepV', 'sdPlace', 'sdOrg'))
_ck_st = '<ol class="ck-steps op-steps">' + ''.join('<li><b data-i18n="ckS%d">%s</b><span data-i18n="ckS%dp">%s</span></li>' % (i_, D['en']['ckS%d' % i_], i_, D['en']['ckS%dp' % i_]) for i_ in (1, 2, 3)) + '</ol>'
_ck_faq = ''.join('<details><summary data-i18n="cq%d">%s</summary><div class="in"><p data-i18n="ca%d">%s</p></div></details>' % (i_, D['en']['cq%d' % i_], i_, D['en']['ca%d' % i_]) for i_ in (1, 2, 3))
_ck_usp = ('<ul class="pv-usp"><li><a href="mailto:post@filigranadigital.no">post@filigranadigital.no</a></li><li><a href="tel:+4746369563">+47 46 36 95 63</a></li><li data-i18n="sdRepV">%s</li><li>Bryne, Rogaland · Org.nr. 938 905 347</li></ul>') % D['en']['sdRepV']
contact = ('<section class="s page-first pv-wrap" id="contact" data-form="drift"><div class="wrap"><div class="pv-hero"><div><p class="label" data-i18n="nCont">Contact</p><h1 class="h2" data-i18n="ctT">%s</h1><p class="lead wide" data-i18n="ctLead">%s</p></div>%s</div>'
           '<div class="ct-grid"><div class="ct-form">%s</div><div class="ct-side"><article class="pv-card pop"><h3 data-i18n="ckH">%s</h3>%s</article><article class="pv-card"><h3 data-i18n="sdT">%s</h3>%s</article></div></div>'
           '<h2 class="v-lbl ct-faq-h" id="form-faq" data-i18n="cfT">%s</h2><div class="pv-acc">%s</div></div></section>') % (
           D['en']['ctT'], D['en']['ctLead'], _ck_usp, _form, D['en']['ckH'], _ck_st, D['en']['sdT'], _ck_fac, D['en']['cfT'], _ck_faq)
reach = ('<section class="s" id="reach"><div class="wrap"><div class="reveal rc-head"><p class="label" data-i18n="rcL">%s</p><h2 class="h2" data-i18n="rcT">%s</h2><p class="lead wide" data-i18n="rcLead">%s</p></div>'
  '<ul class="rc-grid reveal">%s</ul><p class="rc-links"><a class="ghost" href="#pricing"><span data-i18n="rcA">%s</span> <span aria-hidden="true">→</span></a> <a href="#a1" data-i18n="rcB">%s</a> <a href="#a3" data-i18n="rcC">%s</a></p></div></section>') % (
  D['en']['rcL'], D['en']['rcT'], D['en']['rcLead'],
  ''.join('<li><span class="rc-p" data-i18n="rc%dp">%s</span><h3 data-i18n="rc%d">%s</h3><p data-i18n="rc%dt">%s</p></li>' % (i, D['en']['rc%dp' % i], i, D['en']['rc%d' % i], i, D['en']['rc%dt' % i]) for i in (1, 2, 3)),
  D['en']['rcA'], D['en']['rcB'], D['en']['rcC'])
BODY = {'home': [hero, services, reach, manifesto, approach, faq, cta], 'projects': [projects], 'packages': [pricing], 'contact': [contact]}
for pg in ('privacy', 'terms', 'cookies', 'about', 'case', 'blog', 'a1', 'a2', 'a3', 'projects', 'packages'): BODY[pg] = [None]

def manifesto_static(h, l):
    parts = D[l]['man'].split(' '); n = D[l]['manHl']
    sp = ' '.join('<span class="w%s">%s</span>' % (' hl' if i >= len(parts) - n else '', H.escape(w, quote=False)) for i, w in enumerate(parts))
    return re.sub(r'(<p class="big" id="manText">).*?(</p>)', lambda m: m.group(1) + sp + m.group(2), h, count=1, flags=re.S)
def caps_static(h, l):
    c = D[l]['caps'][0]
    h = re.sub(r'(id="capLabel">)[^<]*', lambda m: m.group(1) + H.escape(c[0], quote=False), h)
    return re.sub(r'(id="capText">)[^<]*', lambda m: m.group(1) + H.escape(c[1], quote=False), h)
def images(h):
    def r_(m):
        dev = m.group(1).lower(); w, hh = DIM[dev]
        return '<img src="../assets/img/filigrana-studio-%s.webp" alt="@@ALT%s@@" width="%d" height="%d" loading="lazy" decoding="async">' % (dev, dev, w, hh)
    return re.sub(r'<img src="data:image/jpeg;base64,[^"]+" alt="[^"]*" data-i18n-alt="alt(\w+)" loading="lazy" decoding="async">', r_, h)
def alts(h, l):
    for dev in ['desktop', 'tablet', 'mobile']: h = h.replace('@@ALT%s@@' % dev, H.escape(D[l]['alt' + dev.capitalize()], quote=True))
    return h

def jsonld(l, page):
    org = {"@type": ["Organization", "ProfessionalService", "LocalBusiness"], "@id": SITE + "/#org", "image": SITE + "/assets/og-image.jpg", "priceRange": "499–34 900 NOK", "identifier": {"@type": "PropertyValue", "propertyID": "Organisasjonsnummer", "value": "938905347"}, "geo": {"@type": "GeoCoordinates", "latitude": 58.7343, "longitude": 5.6517}, "name": "Filigrana Digital", "url": SITE + "/", "logo": SITE + "/assets/logo.png",
           "description": META[l]['home'][1], "areaServed": {"@type": "Country", "name": "Norway"}, "address": {"@type": "PostalAddress", "postalCode": "4344", "addressLocality": "Bryne", "addressRegion": "Rogaland", "addressCountry": "NO"}, "email": "post@filigranadigital.no", "sameAs": ["https://www.instagram.com/filigrana_digital/", "https://www.facebook.com/profile.php?id=61596969951692"], "telephone": "+4746369563", "knowsLanguage": ["nb", "en"],
           "telephone": "+4746369563", "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": "post@filigranadigital.no", "telephone": "+4746369563", "areaServed": "NO", "availableLanguage": ["Norwegian", "English"]}}
    if page == 'about' and REVIEWS:
        org = dict(org, review=[dict({"@type": "Review", "author": {"@type": "Person", "name": r['name']}, "reviewBody": r[l]}, **({"reviewRating": {"@type": "Rating", "ratingValue": r['rating'], "bestRating": 5}} if r.get('rating') else {})) for r in REVIEWS])
        _rt = [r['rating'] for r in REVIEWS if r.get('rating')]
        if _rt: org['aggregateRating'] = {"@type": "AggregateRating", "ratingValue": round(sum(_rt) / len(_rt), 1), "reviewCount": len(_rt), "bestRating": 5}
    g = [dict(org, **{"@context": "https://schema.org"}),
         {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Filigrana Digital", "inLanguage": ["nb", "en"], "publisher": {"@id": SITE + "/#org"}}]
    if page == 'home':
        qa = [{"@type": "Question", "name": D[l]['q%d' % i], "acceptedAnswer": {"@type": "Answer", "text": D[l]['a%d' % i]}} for i in range(1, len(FAQ) + 1)]
        g.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": HL[l], "mainEntity": qa})
    else:
        _bc = [('home', 'home')] + ([('projects', 'projects')] if page == 'case' else []) + ([('blog', 'blog')] if page in ('a1', 'a2', 'a3') else []) + [(page, page)]
        g.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": CRUMB[l][k], "item": url(l, pg)} for i, (k, pg) in enumerate(_bc)]})
        if page in ('a1', 'a2', 'a3'):
            g.append({"@context": "https://schema.org", "@type": "Article", "headline": ARTS[page][l]['title'], "description": ARTS[page][l]['meta'], "inLanguage": HL[l], "mainEntityOfPage": url(l, page), "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "image": SITE + "/assets/og-image.jpg", "datePublished": BLOG_DATE, "dateModified": BLOG_DATE})
        if page == 'case':
            g.append({"@context": "https://schema.org", "@type": "Article", "headline": CASE[l]['title'], "inLanguage": HL[l], "mainEntityOfPage": url(l, 'case'), "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "image": SITE + "/assets/img/filigrana-studio-desktop.webp", "datePublished": TODAY, "dateModified": TODAY})
    if page == 'contact':
        g.append({"@context": "https://schema.org", "@type": "ContactPage", "name": META[l]['contact'][0], "inLanguage": HL[l], "url": url(l, 'contact'), "about": {"@id": SITE + "/#org"}})
        g.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": HL[l], "mainEntity": [{"@type": "Question", "name": D[l]['cq%d' % i], "acceptedAnswer": {"@type": "Answer", "text": D[l]['ca%d' % i]}} for i in (1, 2, 3)]})
    if page == 'home':
        _pk = url(l, 'packages'); _svs = []
        for _i, _anc, _typ, _spec in ((1, 'buy', 'Website development', {"@type": "PriceSpecification", "minPrice": 14900, "priceCurrency": "NOK", "valueAddedTaxIncluded": False}),
                                      (2, 'redesign', 'Website redesign', {"@type": "PriceSpecification", "minPrice": 14900, "priceCurrency": "NOK", "valueAddedTaxIncluded": False}),
                                      (3, 'rent', 'Website rental', {"@type": "UnitPriceSpecification", "price": 499, "priceCurrency": "NOK", "unitCode": "MON", "billingDuration": 1, "valueAddedTaxIncluded": False})):
            _svs.append({"@context": "https://schema.org", "@type": "Service", "@id": SITE + "/#svc-" + _anc, "name": D[l]['rc%d' % _i], "serviceType": _typ, "description": D[l]['rc%dt' % _i],
                         "provider": {"@id": SITE + "/#org"}, "areaServed": {"@type": "Country", "name": "Norway"}, "inLanguage": HL[l], "url": _pk,
                         "offers": {"@type": "Offer", "url": _pk, "priceCurrency": "NOK", "priceSpecification": _spec}})
        g.append({"@context": "https://schema.org", "@type": "OfferCatalog", "@id": SITE + "/#catalog", "name": D[l]['rcT'], "url": _pk, "inLanguage": HL[l], "itemListElement": [{"@id": x["@id"]} for x in _svs]})
        g.extend(_svs)
    if page == 'packages':
        offers = []
        for nm_k, desc_k, price in (('pn1', 'pd1', 14900), ('pn2', 'pd2', 24900), ('pn3', 'pd3', 34900)):
            offers.append({"@type": "Offer", "name": D[l][nm_k], "description": D[l][desc_k], "priceCurrency": "NOK", "url": url(l, 'packages'),
                           "priceSpecification": {"@type": "PriceSpecification", "price": price, "priceCurrency": "NOK", "valueAddedTaxIncluded": False}})
        for nm_k, dk, price in (('rds1', 'rdd', 14900), ('rds2', 'rdd2', 24900), ('sh1', 'xd3', 34900)):
            offers.append({"@type": "Offer", "name": D[l][nm_k], "description": D[l][dk], "priceCurrency": "NOK", "url": url(l, 'packages'),
                           "priceSpecification": {"@type": "PriceSpecification", "minPrice": price, "priceCurrency": "NOK", "valueAddedTaxIncluded": False}})
        for nm_k, price in (('rn1', 499), ('rn2', 990), ('rn3', 1790)):
            offers.append({"@type": "Offer", "name": D[l]['rnPre'] + ' ' + D[l][nm_k], "description": D[l]['rd' + nm_k[-1]], "priceCurrency": "NOK", "url": url(l, 'packages') + '#rent-plans',
                           "priceSpecification": {"@type": "UnitPriceSpecification", "price": price, "priceCurrency": "NOK", "unitCode": "MON", "billingDuration": 1, "valueAddedTaxIncluded": False}})
        for i, price in ((1, 490), (2, 1490), (3, 3490)):
            offers.append({"@type": "Offer", "name": D[l]['spPre'] + ' ' + D[l]['sn%d' % i], "description": D[l]['sd%d' % i], "priceCurrency": "NOK", "url": url(l, 'packages'),
                           "priceSpecification": {"@type": "UnitPriceSpecification", "price": price, "priceCurrency": "NOK", "unitCode": "MON", "billingDuration": 1, "valueAddedTaxIncluded": False}})
        g.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": HL[l], "mainEntity": [{"@type": "Question", "name": D[l]['pf%d' % i], "acceptedAnswer": {"@type": "Answer", "text": D[l]['pa%d' % i]}} for i in range(1, 7)]})
        g.append({"@context": "https://schema.org", "@type": "Service", "@id": url(l, 'packages') + "#service", "isRelatedTo": [{"@id": SITE + "/#svc-buy"}, {"@id": SITE + "/#svc-redesign"}, {"@id": SITE + "/#svc-rent"}], "url": url(l, 'packages'), "name": META[l]['packages'][0].split(' | ')[0], "provider": {"@id": SITE + "/#org"}, "areaServed": "NO", "inLanguage": HL[l], "offers": offers})
    return ''.join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') for x in g)

import shutil as _sh
_fb = open('/home/user/scratch/fsub/inter-sub.woff2', 'rb').read()
FONT_NAME = _fn0; open(OUT + '/assets/' + FONT_NAME, 'wb').write(_fb)
def head(l, page):
    t, dsc = META[l][page]; o = 'en' if l == 'no' else 'no'
    alt = ''.join('<link rel="alternate" hreflang="%s" href="%s">' % (HL[x], url(x, page)) for x in LANGS)
    alt += '<link rel="alternate" hreflang="x-default" href="%s/">' % SITE
    og = ('<meta property="og:type" content="website"><meta property="og:site_name" content="Filigrana Digital"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
          '<meta property="og:url" content="%s"><meta property="og:image" content="%s/assets/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Filigrana Digital">'
          '<meta property="og:locale" content="%s"><meta property="og:locale:alternate" content="%s">'
          '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="%s/assets/og-image.jpg">') % (
          H.escape(t), H.escape(dsc), url(l, page), SITE, OGLOC[l], OGLOC[o], H.escape(t), H.escape(dsc), SITE)
    return f'''<!doctype html>
<html lang="{HL[l]}" data-theme="dark" data-page="{page}" data-assets="../assets/">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(t)}</title>
<meta name="description" content="{H.escape(dsc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url(l, page)}">
{alt}
{og}
<meta name="theme-color" content="#04090d" media="(prefers-color-scheme: dark)"><meta name="theme-color" content="#F5FAFC" media="(prefers-color-scheme: light)">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="../assets/{FONT_NAME}" crossorigin>
{theme_script}
<link rel="stylesheet" href="../assets/{css_name}">
<noscript><style>.reveal{{opacity:1!important;transform:none!important}}.manifesto .w{{color:var(--fg)}}</style></noscript>
{jsonld(l, page)}
</head>'''

BUILD = datetime.datetime.now().strftime('%Y%m%d-%H%M')

def build_page(l, page):
    hd = header
    hd = re.sub(r'<div class="lang".*?</div>', lambda m: lang_switch(l, page), hd, count=1, flags=re.S)
    hd = hd.replace('@@HOME@@', '#top' if page == 'home' else 'index.html')
    if page == 'home': hd = hd.replace('<a class="l" href="#top"', '<a class="l" href="#top" aria-current="page"', 1)
    if page in ('projects', 'case', 'packages', 'contact', 'about'):
        key = page
        hd = hd.replace('<a class="l" href="#%s"' % {'projects': 'projects', 'case': 'projects', 'packages': 'pricing', 'contact': 'contact', 'about': 'about'}[page],
                        '<a class="l" href="#%s" aria-current="page"' % {'projects': 'projects', 'case': 'projects', 'packages': 'pricing', 'contact': 'contact', 'about': 'about'}[page], 1)
    main = LEGAL_HTML[page][l] if page in LEGAL_HTML else '\n\n'.join(BODY[page])
    body = f'''<body>
{'' if page == 'home' else '<a id="top"></a>'}
<a class="skip" href="#main" data-i18n="skip">Skip to content</a>
<canvas id="gl" aria-hidden="true"></canvas>

{defs}
{hd}

<main id="main">
{main}
</main>

{footer}


<script src="../assets/{js_name}" defer></script>
<script src="../assets/{ai_name}" defer></script>
</body>
</html>
'''
    if page == 'projects':
        body = body.replace('@@PJ_FILTER@@', pj_filter(l, len(PROJECTS))).replace('@@PJ_CTA@@', pj_cta(l))
        for _i, _p in enumerate(PROJECTS): body = body.replace('@@PJ_MC%d@@' % _i, pj_mc(_p, l, FILE[l]['case']))
    if page == 'packages':
        _pb = pk_blocks(l)
        for _k, _v in (('@@PK_FINDER@@', _pb['finder']), ('@@CMP_BUY@@', _pb['cmp_buy']), ('@@CMP_RENT@@', _pb['cmp_rent']), ('@@PK_TAIL@@', _pb['tail'])): body = body.replace(_k, _v)
        assert '@@' not in body.replace('@@FONT@@', '')
    body = manifesto_static(body, l); body = caps_static(body, l)
    body = images(body)
    body = body.replace('href="#contact?pkg=', 'href="#contact?pkg=')   # лишається; links() перепише нижче
    body = re.sub(r'href="#contact\?(\w+)=(\w+)"', lambda m: 'href="%s?%s=%s"' % (FILE[l]['contact'], m.group(1), m.group(2)), body)
    body = re.sub(r'(<button[^>]*pjc-btn prev[^>]*>.*?</button>)\s*(<button[^>]*pjc-btn next[^>]*>.*?</button>)\s*<div class="pjc-foot">(<span class="pjc-count"[^>]*>.*?</span><div class="pjc-dots"></div>)</div>', lambda m: '<div class="pjc-nav">' + m.group(1) + m.group(2) + '</div><div class="pjc-foot">' + m.group(3) + '</div>', body, flags=re.S)
    body = body.replace('@@CHANGE@@', FILE[l]['packages'])
    body = links(body, l, page)
    body = localize(body, l); body = alts(body, l)
    return head(l, page) + '\n' + body

for l in LANGS:
    for pg in PAGES:
        open('%s/%s/%s' % (OUT, l, FILE[l][pg]), 'w', encoding='utf-8').write(build_page(l, pg))

# ───────── корінь, 404, sitemap, robots, headers ─────────
root_html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Filigrana Digital</title>
<meta name="description" content="{H.escape(META['en']['home'][1])}">
<link rel="canonical" href="{SITE}/">
<link rel="alternate" hreflang="nb" href="{url('no','home')}"><link rel="alternate" hreflang="en" href="{url('en','home')}"><link rel="alternate" hreflang="x-default" href="{SITE}/">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<noscript><meta http-equiv="refresh" content="0; url=no/"></noscript>
<script>(function(){{var l='no';try{{var s=localStorage.getItem('fg-lang');if(s==='no'||s==='en')l=s;else{{var n=(navigator.languages&&navigator.languages[0])||navigator.language||'';l=/^(nb|no|nn)/i.test(n)?'no':'en';}}}}catch(e){{}}location.replace(l+'/');}})();</script>
<style>html{{background:#04090d;color:#F5FAFC;font:18px/1.5 system-ui,sans-serif}}body{{display:grid;place-items:center;min-height:100vh;margin:0;text-align:center}}a{{color:#F2AA42;margin:0 12px}}</style>
</head><body><main><h1>Filigrana Digital</h1><p><a href="no/" hreflang="nb" lang="nb">Norsk</a> · <a href="en/" hreflang="en" lang="en">English</a></p></main></body></html>
'''
open(OUT + '/index.html', 'w', encoding='utf-8').write(root_html)
open(OUT + '/404.html', 'w', encoding='utf-8').write('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>404 – Filigrana Digital</title><meta name="robots" content="noindex"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<style>html{background:#04090d;color:#F5FAFC;font:18px/1.5 system-ui,sans-serif}body{display:grid;place-items:center;min-height:100vh;margin:0;text-align:center}a{color:#F2AA42;margin:0 12px}</style></head>
<body><main><h1>404</h1><p><a href="/no/" hreflang="nb" lang="nb">Til forsiden</a> · <a href="/en/" hreflang="en" lang="en">Back to home</a></p></main></body></html>
''')

sm = ['<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for l in LANGS:
    for pg in PAGES:
        sm.append('<url><loc>%s</loc><lastmod>%s</lastmod><changefreq>%s</changefreq><priority>%s</priority>%s<xhtml:link rel="alternate" hreflang="x-default" href="%s/"/></url>' % (
            url(l, pg), TODAY, 'monthly', '1.0' if pg == 'home' else ('0.3' if pg in ('privacy', 'terms', 'cookies') else ('0.7' if pg in ('about', 'case', 'blog', 'a1', 'a2', 'a3') else '0.8')),
            ''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (HL[x], url(x, pg)) for x in LANGS), SITE))
sm.append('</urlset>\n'); open(OUT + '/sitemap.xml', 'w', encoding='utf-8').write('\n'.join(sm))
open(OUT + '/robots.txt', 'w').write('User-agent: *\nAllow: /\nDisallow: /send.php\nDisallow: /ai.php\nDisallow: /accept-log/\nDisallow: /fg-data/\n\nSitemap: %s/sitemap.xml\n' % SITE)
import glob as _g
for _f in _g.glob('/home/user/scratch/tools/static_assets/*'): shutil.copy(_f, OUT + '/assets/')
import shutil; shutil.copy('/home/user/scratch/tools/send.php', OUT + '/send.php'); shutil.copy('/home/user/scratch/tools/mail-config.sample.php', OUT + '/mail-config.sample.php')
_THEME = [x for x in re.findall(r'<script>(.*?)</script>', open(OUT + '/no/index.html', encoding='utf-8').read(), re.S) if 'fg-theme-override' in x][0]
_FCSS = open('/home/user/scratch/tools/form_css.css', encoding='utf-8').read().replace('@@FONT@@', FONT_NAME)
_sub = lambda s: s.replace('@@THEME@@', _THEME).replace('@@CSS@@', _FCSS)
_bt = _sub(open('/home/user/scratch/tools/brief_tpl.html', encoding='utf-8').read().replace('@@GTM@@', GTM_ID)).replace('@@FONT@@', FONT_NAME).replace('@@HOMENO@@', 'no/').replace('@@PRIVNO@@', 'no/personvern.html')
open(OUT + '/brief.html', 'w', encoding='utf-8').write(_bt)

_tm = lambda l, pre='assets/': ''.join('<h2>%s</h2>%s' % (H.escape(t_, quote=False), ''.join('<p>%s</p>' % _tok(H.escape(x, quote=False), l, pre) for x in ps)) for t_, ps in LEGAL[l]['terms'])
_at = _sub(open('/home/user/scratch/tools/aksept_tpl.html', encoding='utf-8').read().replace('@@GTM@@', GTM_ID)).replace('@@FONT@@', FONT_NAME).replace('@@TERMS_NO@@', _tm('no')).replace('@@TERMS_EN@@', _tm('en')).replace('@@VER@@', TERMS_VER)
open(OUT + '/aksept.html', 'w', encoding='utf-8').write(_at)
for _l, _nm, _ti in (('no', 'vilkar', 'Vilkår for Filigrana Digital'), ('en', 'terms', 'Terms of Filigrana Digital')):
    for _v in [TERMS_VER] + TERMS_OLD:
        _txt = _tm(_l, None) if _v == TERMS_VER else open('/home/user/scratch/terms-archive/%s-%s.html' % (_v, _l), encoding='utf-8').read()
        open('/home/user/scratch/pdf/%s-%s.html' % (_nm, _v), 'w', encoding='utf-8').write('<!doctype html><html lang="%s"><meta charset="utf-8"><title>%s</title><style>body{font:11pt/1.5 Inter,Arial,sans-serif;color:#111;margin:0}h1{font-size:20pt;margin:0 0 4px}.m{color:#555;font-size:9.5pt;margin:0 0 16pt}h2{font-size:12.5pt;margin:16pt 0 4pt}p{margin:0 0 6pt}</style><h1>%s</h1><p class="m">%s %s · Filigrana Digital · Org.nr. 938 905 347 · Bryne · post@filigranadigital.no</p>%s' % (_l, _ti, _ti, {'no': 'Versjon', 'en': 'Version'}[_l], _v, _txt))


# ── KI-assistent: kunnskapsbase fra de ferdige sidene + serverfiler
import json as _json, html as _html, glob as _glob2
def _kb_text(h):
    m = re.search(r'<main[^>]*>(.*?)</main>', h, re.S); h = m.group(1) if m else ''
    h = re.sub(r'<(script|style|svg|noscript)\b.*?</\1>', ' ', h, flags=re.S)
    h = re.sub(r'<(button|select|option|form|textarea|input|canvas|nav)\b.*?(</\1>|/>)', ' ', h, flags=re.S)
    h = re.sub(r'</(p|h[1-6]|li|div|section|dt|dd|tr|summary|details|article)>|<br\s*/?>', '\n', h)
    h = _html.unescape(re.sub(r'<[^>]+>', ' ', h))
    return '\n'.join(x for x in (re.sub(r'[ \t\u00a0]+', ' ', ln).strip() for ln in h.split('\n')) if x)
_KBSKIP = {'cookies', 'privacy'}
_KB = {}
for _l in ('no', 'en'):
    _KB[_l] = []
    for _pg, _fn in FILE[_l].items():
        if _pg in _KBSKIP or not os.path.isfile('%s/%s/%s' % (OUT, _l, _fn if _pg != 'home' else 'index.html')): continue
        _h = open('%s/%s/%s' % (OUT, _l, _fn if _pg != 'home' else 'index.html'), encoding='utf-8').read()
        _t = re.search(r'<title>([^<]*)</title>', _h); _tx = _kb_text(_h)
        if len(_tx) < 80: continue
        _KB[_l].append({'title': _html.unescape(_t.group(1)) if _t else _pg, 'url': '/%s/%s' % (_l, '' if _pg == 'home' else _fn), 'text': _tx[:9000]})
    _KB[_l].append({'title': 'Contact and brief', 'url': '/brief.html?l=' + _l, 'text': 'Brief form (online project questionnaire, about 10 minutes): /brief.html?l=%s. Email: post@filigranadigital.no. Phone: +47 46 36 95 63. Company: Filigrana Digital, org.nr. 938 905 347, 4344 Bryne, Norway. We work online with customers across Norway. We reply within one business day.' % _l})
open(OUT + '/ai-kb.json', 'w', encoding='utf-8').write(_json.dumps(_KB, ensure_ascii=False, separators=(',', ':')))
print('KB chars', {k: sum(len(d['text']) for d in v) for k, v in _KB.items()})
shutil.copy('/home/user/scratch/tools/ai.php', OUT + '/ai.php'); shutil.copy('/home/user/scratch/tools/ai-config.sample.php', OUT + '/ai-config.sample.php')
HTACCESS = r"""# Filigrana Digital — Apache-konfigurasjon (Simply.com). Last opp i rotmappen sammen med resten av siten.
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html
AddDefaultCharset UTF-8

<IfModule mod_rewrite.c>
RewriteEngine On
# 1) Tving HTTPS og www (kanonisk domene)
# (.well-known må aldri omdirigeres: Let's Encrypt-validering på Simply.com)
RewriteRule ^\.well-known/ - [L]
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} !^www\.filigranadigital\.no$ [NC]
RewriteRule ^ https://www.filigranadigital.no%{REQUEST_URI} [R=301,L]
# 2) Forsiden: velg språk etter nettleseren. Norsk er standard (også når språk ikke er oppgitt).
RewriteCond %{HTTP:Accept-Language} !^$
RewriteCond %{HTTP:Accept-Language} !^(nb|no|nn) [NC]
RewriteRule ^$ /en/ [R=302,L]
RewriteRule ^$ /no/ [R=302,L]
</IfModule>

# Skjul interne filer
<FilesMatch "^(README\.txt|_headers|_redirects|mail-config(\.sample)?\.php|ai-config(\.sample)?\.php|ai-kb\.json|.*\.jsonl)$">
  Require all denied
</FilesMatch>
<FilesMatch "^\.">
  Require all denied
</FilesMatch>

<IfModule mod_headers.c>
Header always set X-Content-Type-Options "nosniff"
Header always set X-Frame-Options "SAMEORIGIN"
Header always set Referrer-Policy "strict-origin-when-cross-origin"
Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
Header always set Strict-Transport-Security "max-age=31536000"
# brief og aksept skal ikke indekseres
<FilesMatch "^(brief|aksept|send|ai)\.(html|php)$">
  Header set X-Robots-Tag "noindex, nofollow"
</FilesMatch>
# Filer med hash i navnet kan caches i ett år
<FilesMatch "\.[0-9a-f]{8}\.(css|js|woff2)$">
  Header set Cache-Control "public, max-age=31536000, immutable"
</FilesMatch>
<FilesMatch "\.(webp|png|jpe?g|svg|ico)$">
  Header set Cache-Control "public, max-age=2592000"
</FilesMatch>
<FilesMatch "\.(html|xml|txt)$">
  Header set Cache-Control "public, max-age=0, must-revalidate"
</FilesMatch>
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript text/javascript application/json image/svg+xml application/xml text/plain
</IfModule>
"""
open(OUT + '/.htaccess', 'w', encoding='utf-8').write(HTACCESS)
print('built', css_name, js_name, three_name)
