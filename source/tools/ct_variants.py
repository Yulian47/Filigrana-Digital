import re
SRC = '/home/user/filigrana/site2/no/kontakt.html'
h = open(SRC, encoding='utf-8').read()
i = h.index('<main id="main">') + len('<main id="main">'); j = h.index('</main>')
m = h[i:j]
FORM = m[m.index('<form'):m.index('</form>') + 7]
FAQ = re.findall(r'<details class="pfq reveal">(.*?)</details>', m, re.S)
FAQ = [re.search(r'<summary>(.*?)</summary><p>(.*?)</p>', f, re.S).groups() for f in FAQ]
OUT = '/home/user/filigrana/variants/no/kontakt-%s.html'
MAIL, TEL = 'post@filigranadigital.no', '+47 46 36 95 63'
STEPS = [('Du sender forespørselen', 'Kort beskrivelse, så vet vi hva du trenger.'), ('Du får en brief på e-post', 'En kort brief på nett om bedriften din.'), ('Du får tilbud med fast pris', 'Du aksepterer på nett, og vi starter.')]
faq_html = ''.join('<details class="pfq"><summary>%s</summary><p>%s</p></details>' % f for f in FAQ)
steps_ol = '<ol class="ck-steps">' + ''.join('<li><b>%s</b><span>%s</span></li>' % s for s in STEPS) + '</ol>'
facts = ('<dl class="ck-dl"><div><dt>E-post</dt><dd><a href="mailto:%s">%s</a></dd></div><div><dt>Telefon</dt><dd><a href="tel:+4746369563">%s</a></dd></div>'
         '<div><dt>Svar</dt><dd>Innen 1 virkedag</dd></div><div><dt>Sted</dt><dd>Bryne, Rogaland</dd></div><div><dt>Org.nr.</dt><dd>938 905 347</dd></div></dl>') % (MAIL, MAIL, TEL)

CSS = '''<style>
.ck-card{padding:clamp(22px,3vw,36px);border-radius:28px;border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);background:color-mix(in srgb,var(--bg) 82%,transparent);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.ck-card .rf{margin-top:0;max-width:none}
.ck-dl{margin:0;display:grid}.ck-dl div{display:flex;justify-content:space-between;gap:14px;padding:12px 0;border-bottom:1px solid color-mix(in srgb,var(--fg) 12%,transparent)}.ck-dl dt{color:var(--muted)}.ck-dl dd{margin:0;font-weight:500;text-align:right}.ck-dl a{color:var(--accent);text-decoration:none}
.ck-steps{list-style:none;margin:0;padding:0;display:grid;gap:14px;counter-reset:k}.ck-steps li{counter-increment:k;display:grid;grid-template-columns:34px 1fr;column-gap:14px}.ck-steps li::before{content:counter(k);grid-row:span 2;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;border:2px solid var(--accent);color:var(--accent);font-weight:700;font-size:14px}.ck-steps b{font-weight:500}.ck-steps span{color:var(--muted);font-size:15px}
.ck-h{font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--spark);margin:0 0 14px}
.ck-faq{margin-top:clamp(40px,6vw,80px)}.ck-faq h2{margin:0 0 18px;font-weight:400;font-size:clamp(26px,3vw,38px);letter-spacing:-.02em}
/* A */
.kA{display:grid;grid-template-columns:1.35fr 1fr;gap:clamp(22px,3vw,44px);align-items:start;margin-top:30px}
.kA aside{display:grid;gap:18px;position:sticky;top:104px}
/* B */
.kB{display:grid;grid-template-columns:1fr 1.25fr;border-radius:32px;overflow:hidden;border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);margin-top:12px}
.kB-l{padding:clamp(28px,4vw,56px);background:linear-gradient(155deg,#12303a,#0b1e26);color:#f5fafc;display:flex;flex-direction:column;gap:20px}
.kB-l h1{margin:0;font-weight:400;font-size:clamp(34px,4.2vw,56px);letter-spacing:-.02em;line-height:1.05}.kB-l p{margin:0;color:#b9ccd4}
.kB-l .ck-dl dt{color:#8fa8b3}.kB-l .ck-dl dd{color:#f5fafc}.kB-l .ck-dl div{border-color:rgba(255,255,255,.14)}.kB-l .ck-dl a{color:#62CCD7}.kB-l .ck-steps li::before{border-color:#F2AA42;color:#F2AA42}.kB-l .ck-steps span{color:#9fb4be}.kB-l .ck-h{color:#F2AA42}
.kB-r{padding:clamp(24px,3.5vw,48px);background:color-mix(in srgb,var(--bg) 92%,transparent)}
/* C */
.kC{max-width:860px;margin:0 auto;text-align:center}.kC h1{margin:0 0 12px}.kC .lead{margin:0 auto 22px}
.kC-pills{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:0 0 30px}.kC-pills a,.kC-pills span{display:inline-flex;align-items:center;gap:8px;min-height:46px;padding:0 20px;border-radius:99px;border:1.5px solid color-mix(in srgb,var(--accent) 60%,transparent);background:color-mix(in srgb,var(--accent) 7%,transparent);color:var(--fg);text-decoration:none;font-weight:500}
.kC .ck-card{text-align:left}
.kC-foot{display:grid;grid-template-columns:1fr 1fr;gap:clamp(20px,3vw,40px);margin-top:clamp(34px,5vw,64px);text-align:left}
@media(max-width:900px){.kA,.kB,.kC-foot{grid-template-columns:1fr}.kA aside{position:static}}
</style>'''
VAR = {}
VAR['A'] = ('<section class="s page-first" data-form="drift"><div class="wrap"><p class="label">Kontakt</p><h1 class="display" style="font-size:clamp(36px,4.6vw,64px)">Fortell oss om prosjektet ditt.</h1><p class="lead wide">Vi svarer innen én virkedag og foreslår neste steg.</p>'
            '<div class="kA"><div class="ck-card">%s</div><aside><div class="ck-card"><p class="ck-h">Kontaktinfo</p>%s</div><div class="ck-card"><p class="ck-h">Slik går det</p>%s</div></aside></div>'
            '<div class="ck-faq"><h2>Spørsmål om skjemaet</h2><div class="pfq-list">%s</div></div></div></section>') % (FORM, facts, steps_ol, faq_html)
VAR['B'] = ('<section class="s page-first" data-form="drift"><div class="wrap"><div class="kB"><div class="kB-l"><div><p class="ck-h">Kontakt</p><h1>Fortell oss om prosjektet ditt.</h1></div><p>Vi svarer innen én virkedag og foreslår neste steg.</p>%s<div><p class="ck-h">Slik går det</p>%s</div></div>'
            '<div class="kB-r">%s</div></div><div class="ck-faq"><h2>Spørsmål om skjemaet</h2><div class="pfq-list">%s</div></div></div></section>') % (facts, steps_ol, FORM, faq_html)
VAR['C'] = ('<section class="s page-first" data-form="drift"><div class="wrap"><div class="kC"><p class="label">Kontakt</p><h1 class="display" style="font-size:clamp(36px,4.8vw,66px)">Fortell oss om prosjektet ditt.</h1><p class="lead">Vi svarer innen én virkedag og foreslår neste steg.</p>'
            '<div class="kC-pills"><a href="mailto:%s">✉ %s</a><a href="tel:+4746369563">☎ %s</a><span>Svar innen 1 virkedag</span></div><div class="ck-card">%s</div></div>'
            '<div class="kC-foot"><div><p class="ck-h">Slik går det</p>%s</div><div><p class="ck-h">Spørsmål om skjemaet</p><div class="pfq-list">%s</div></div></div></div></section>') % (MAIL, MAIL, TEL, FORM, steps_ol, faq_html)
for k, v in VAR.items():
    out = h[:i] + '\n' + v + '\n' + h[j:]
    out = out.replace('</head>', CSS + '</head>', 1).replace('<title>', '<title>[Kontakt variant %s] ' % k, 1)
    open(OUT % k, 'w', encoding='utf-8').write(out)
print('ok')
