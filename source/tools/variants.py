import re
SRC = '/home/user/filigrana/site2/no/prosjekter.html'
h = open(SRC, encoding='utf-8').read()
i = h.index('<main id="main">') + len('<main id="main">'); j = h.index('</main>')
IMG_D = '../assets/img/filigrana-studio-desktop.webp'; IMG_M = '../assets/img/filigrana-studio-mobile.webp'
CASE = 'case-filigrana-studio.html'
TAGS = '<ul class="v-tags"><li>Booking</li><li>Blogg</li><li>NO / EN</li></ul>'
BTN = f'<a class="btn" href="{CASE}">Les hele caset</a><a class="ghost" href="https://filigrana.no" target="_blank" rel="noopener"><span>Besøk filigrana.no</span> <span aria-hidden="true">↗</span></a>'
DESC = 'Et nettsted for et skjønnhetsstudio i Stavanger: tjenester med priser, bestilling av time, spesialister, blogg og vanlige spørsmål, på norsk og engelsk.'
CTA = '<div class="v-cta"><div><b>Neste prosjekt kan være ditt.</b><span>Fyll ut en kort brief på nett, så får du forslag og fast pris.</span></div><a class="btn" href="kontakt.html">Start et prosjekt</a></div>'
CSS = '''
<style>
.v-tags{list-style:none;display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:0}
.v-tags li{padding:6px 14px;border-radius:99px;border:1px solid color-mix(in srgb,var(--accent) 45%,transparent);font-size:14px}
.v-btns{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.v-lbl{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--spark)}
.v-cta{margin-top:clamp(36px,5vw,64px);display:flex;flex-wrap:wrap;gap:16px 28px;align-items:center;justify-content:space-between;padding:22px 28px;border-radius:24px;border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);background:color-mix(in srgb,var(--bg) 70%,transparent)}
.v-cta b{font-weight:400;font-size:clamp(22px,2.6vw,30px);letter-spacing:-.01em}.v-cta span{display:block;color:var(--muted);margin-top:4px}
.vA-frame{margin:28px 0 36px;border-radius:20px;overflow:hidden;border:1px solid color-mix(in srgb,var(--fg) 16%,transparent);box-shadow:0 40px 80px -40px rgba(0,0,0,.45);background:#fff}
.vA-bar{display:flex;align-items:center;gap:7px;padding:12px 16px;background:#0e222d}.vA-bar i{width:10px;height:10px;border-radius:50%;background:#35505f}.vA-bar em{margin-left:12px;color:#9fb4be;font:500 12px var(--font);font-style:normal}
.vA-frame img{display:block;width:100%;height:auto}
.vA-info{display:grid;grid-template-columns:1.2fr 1fr;gap:clamp(24px,4vw,64px);align-items:start}
.vA-info h2{margin:0 0 12px;font-weight:400;font-size:clamp(30px,3.6vw,48px);letter-spacing:-.02em}.vA-info p{color:var(--muted);max-width:56ch;margin:0 0 18px}
.vA-info dl{margin:0;display:grid;gap:0;border-top:1px solid color-mix(in srgb,var(--fg) 16%,transparent)}.vA-info dl div{display:flex;justify-content:space-between;gap:16px;padding:14px 0;border-bottom:1px solid color-mix(in srgb,var(--fg) 16%,transparent)}
.vA-info dt{color:var(--muted)}.vA-info dd{margin:0;font-weight:500;text-align:right}
.vB{display:grid;grid-template-columns:1fr 1.1fr;gap:clamp(28px,5vw,80px);align-items:center;min-height:62vh}
.vB h1{margin:0 0 14px}.vB .lead{margin:0 0 22px}
.vB-facts{list-style:none;padding:0;margin:0 0 26px;display:grid;gap:10px}.vB-facts li{display:flex;gap:12px;align-items:flex-start}.vB-facts li::before{content:"";flex:none;width:9px;height:9px;margin-top:.55em;background:var(--accent);clip-path:polygon(50% 0,100% 100%,0 100%);transform:rotate(90deg)}
.vB-dev{position:relative;padding:0 8% 8% 0}.vB-dev .d{border-radius:16px;overflow:hidden;border:1px solid color-mix(in srgb,var(--fg) 16%,transparent);box-shadow:0 40px 80px -36px rgba(0,0,0,.5);background:#fff}.vB-dev .d img{display:block;width:100%;height:auto}
.vB-dev .m{position:absolute;right:0;bottom:0;width:26%;border-radius:22px;overflow:hidden;border:5px solid #0e222d;box-shadow:0 30px 60px -20px rgba(0,0,0,.55);background:#fff}.vB-dev .m img{display:block;width:100%;height:auto}
.vC{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;margin-top:30px}
.vC-card{display:flex;flex-direction:column;border-radius:24px;overflow:hidden;border:1px solid color-mix(in srgb,var(--fg) 14%,transparent);background:color-mix(in srgb,var(--bg) 78%,transparent);transition:transform .25s,border-color .25s}.vC-card:hover{transform:translateY(-4px);border-color:var(--accent)}
.vC-img{aspect-ratio:16/10;overflow:hidden;background:#eaf2f6}.vC-img img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.vC-body{padding:20px 22px 24px;display:flex;flex-direction:column;gap:10px;flex:1}.vC-body h2{margin:0;font-weight:400;font-size:26px;letter-spacing:-.01em}.vC-body p{margin:0;color:var(--muted);font-size:15px;line-height:1.5}.vC-body .more{margin-top:auto;font-weight:600;letter-spacing:.04em;text-transform:uppercase;font-size:13px;color:var(--accent)}
.vC-new{justify-content:center;align-items:flex-start;padding:28px;gap:14px;background:linear-gradient(155deg,color-mix(in srgb,var(--accent) 14%,var(--bg)),color-mix(in srgb,var(--spark) 10%,var(--bg)));border-style:dashed}.vC-new h2{margin:0;font-weight:400;font-size:28px;letter-spacing:-.01em}.vC-new p{margin:0;color:var(--muted)}
.vD-stats{list-style:none;padding:0;margin:30px 0 34px;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.vD-stats li{padding:20px;border-radius:20px;border:1px solid color-mix(in srgb,var(--accent) 40%,transparent);background:color-mix(in srgb,var(--accent) 7%,transparent)}.vD-stats b{display:block;font-weight:400;font-size:clamp(28px,3.4vw,44px);letter-spacing:-.02em;color:var(--accent)}.vD-stats span{color:var(--muted);font-size:14px}
.vD-shot{border-radius:20px;overflow:hidden;border:1px solid color-mix(in srgb,var(--fg) 16%,transparent);box-shadow:0 40px 80px -40px rgba(0,0,0,.45);max-height:520px;background:#fff}.vD-shot img{display:block;width:100%;height:auto}
.vD-cols{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:28px 0 8px}.vD-cols div{padding:22px;border-radius:20px;background:color-mix(in srgb,var(--fg) 5%,transparent)}.vD-cols .n{font-size:13px;font-weight:700;letter-spacing:.12em;color:var(--spark)}.vD-cols h3{margin:6px 0 8px;font-weight:500;font-size:22px}.vD-cols p{margin:0;color:var(--muted);font-size:15px;line-height:1.55}
.vD-head{display:flex;flex-wrap:wrap;gap:12px 28px;align-items:flex-end;justify-content:space-between}
@media(max-width:900px){.vA-info,.vB{grid-template-columns:1fr}.vD-stats{grid-template-columns:repeat(2,1fr)}.vD-cols{grid-template-columns:1fr}.vB{min-height:0}}
</style>'''
VAR = {}
VAR['A'] = f'''<section class="s page-first" data-form="drift"><div class="wrap">
<p class="label">Prosjekter</p><h1 class="h2">Utvalgte prosjekter.</h1>
<div class="vA-frame"><div class="vA-bar"><i></i><i></i><i></i><em>filigrana.no</em></div><a href="{CASE}"><img src="{IMG_D}" alt="Filigrana Studio" width="1440" height="900"></a></div>
<div class="vA-info"><div><p class="v-lbl">Nettsted</p><h2>Filigrana Studio</h2><p>{DESC}</p><div class="v-btns">{BTN}</div></div>
<dl><div><dt>Kunde</dt><dd>Skjønnhetsstudio, Stavanger</dd></div><div><dt>Leveranse</dt><dd>Nettsted med booking og blogg</dd></div><div><dt>Språk</dt><dd>Norsk og engelsk</dd></div><div><dt>Funksjoner</dt><dd>Priser, spesialister, FAQ</dd></div></dl></div>
{CTA}</div></section>'''
VAR['B'] = f'''<section class="s page-first" data-form="drift"><div class="wrap"><div class="vB">
<div><p class="label">Prosjekter</p><h1 class="display" style="font-size:clamp(40px,5.4vw,76px)">Filigrana Studio</h1><p class="lead">{DESC}</p>
<ul class="vB-facts"><li>Tjenester med priser og bestilling av time</li><li>Spesialister, blogg og vanlige spørsmål</li><li>Norsk og engelsk, bygget for å bli funnet i søk</li></ul>
<div class="v-btns">{BTN}</div></div>
<div class="vB-dev"><div class="d"><img src="{IMG_D}" alt="Filigrana Studio på skrivebord" width="1440" height="900"></div><div class="m"><img src="{IMG_M}" alt="Filigrana Studio på mobil" width="780" height="1688"></div></div>
</div>{CTA}</div></section>'''
VAR['C'] = f'''<section class="s page-first" data-form="drift"><div class="wrap">
<p class="label">Prosjekter</p><h1 class="h2">Utvalgte prosjekter.</h1><p class="lead wide">Nettsider vi har bygget for bedrifter i Norge.</p>
<div class="vC">
<a class="vC-card" href="{CASE}" style="text-decoration:none;color:inherit"><div class="vC-img"><img src="{IMG_D}" alt="Filigrana Studio" loading="lazy"></div><div class="vC-body"><span class="v-lbl">Nettsted</span><h2>Filigrana Studio</h2><p>Skjønnhetsstudio i Stavanger: priser, booking, spesialister og blogg på norsk og engelsk.</p>{TAGS}<span class="more">Les caset →</span></div></a>
<div class="vC-card vC-new"><span class="v-lbl">Ditt prosjekt</span><h2>Start med en brief</h2><p>Fyll ut en kort brief på nett, så får du forslag og fast pris.</p><a class="btn" href="kontakt.html">Start et prosjekt</a></div>
</div></div></section>'''
VAR['D'] = f'''<section class="s page-first" data-form="drift"><div class="wrap">
<div class="vD-head"><div><p class="label">Case</p><h1 class="h2" style="margin:0">Filigrana Studio</h1></div><div class="v-btns">{BTN}</div></div>
<p class="lead wide" style="margin-top:14px">{DESC}</p>
<ul class="vD-stats"><li><b>2</b><span>språk: norsk og engelsk</span></li><li><b>Blogg</b><span>og vanlige spørsmål på siden</span></li><li><b>Booking</b><span>forespørsel om time fra siden</span></li><li><b>Mobil</b><span>testet på mobil, nettbrett og PC</span></li></ul>
<div class="vD-shot"><img src="{IMG_D}" alt="Filigrana Studio" width="1440" height="900"></div>
<div class="vD-cols"><div><span class="n">01</span><h3>Utfordring</h3><p>Mange behandlinger, og kundene skulle raskt se hva som tilbys, hva det koster og hvordan de bestiller, særlig på mobil.</p></div><div><span class="n">02</span><h3>Løsning</h3><p>Tydelig struktur med behandlinger og priser, spesialister, blogg og vanlige spørsmål, og bestilling av time direkte fra siden.</p></div><div><span class="n">03</span><h3>Leveranse</h3><p>En rask, tospråklig nettside (NO/EN) som er satt opp for å bli funnet i søk.</p></div></div>
{CTA}</div></section>'''
for k, v in VAR.items():
    out = h[:i] + '\n' + v + '\n' + h[j:]
    out = out.replace('</head>', CSS + '</head>', 1)
    out = out.replace('<title>', '<title>[Variant %s] ' % k, 1)
    open('/home/user/filigrana/variants/no/prosjekter-%s.html' % k, 'w', encoding='utf-8').write(out)
print('ok')
