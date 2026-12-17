import sys, os, re, json, shutil, html
sys.path.insert(0, '/home/claude/brochure')
from ridges import ridge, fillpath, linepath, R5
from data import RANGES, E, TRAILS, SHORT

OUT = '/home/claude/futuro-site/site'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(f'{OUT}/assets/fonts'); os.makedirs(f'{OUT}/expeditions')
for f in ['PPNM-Regular.woff2', 'PPNM-Medium.woff2', 'CG-400-normal.woff2', 'CG-400-italic.woff2', 'CG-500-normal.woff2', 'CG-600-normal.woff2']:
    shutil.copy(f'/home/claude/brochure/fonts/{f}', f'{OUT}/assets/fonts/{f}')

SITE = 'https://futuroinstitute.com'
WA = 'https://wa.me/6590086727'
R = {k: (n, c, d) for k, n, c, d in RANGES}
LEADER = {2, 4, 5}

def slugify(t):
    t = html.unescape(t).lower().replace('&', 'and')
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    return t
SLUG = {}
for e in E:
    s = slugify(e[2].split(':')[0]) if e[0] in (2, 5) else slugify(e[2])
    SLUG[e[0]] = s[:60].rstrip('-')

def mark(stroke='#faf8f3', sun='#cdb27f', w=44, cls='', centred=False):
    vb, vh = ("10 40 180 212", 212) if centred else ("10 40 180 140", 140)
    h = round(w * vh / 180)
    return (f'<svg class="{cls}" aria-hidden="true" viewBox="{vb}" width="{w}" height="{h}">'
            f'<path d="M34 140 A66 66 0 0 1 166 140" fill="none" stroke="{stroke}" stroke-width="11"/>'
            f'<path d="M76 140 A24 24 0 0 1 124 140 Z" fill="{sun}"/>'
            f'<line x1="20" y1="146" x2="180" y2="146" stroke="{stroke}" stroke-width="5" stroke-linecap="round"/></svg>')

def sunrise_panel():
    rs = [ridge(*q, 0.45, 5) for q in R5][:3]
    tones = ["#24443a", "#1a3329", "#0e1d16"]
    P = lambda pts: "M" + " L".join(f"{x*350/210:.0f},{(y-160)*1.1+170:.0f}" for x, y in pts)
    svg = '<svg class="sr-ridges" aria-hidden="true" viewBox="0 0 350 300" preserveAspectRatio="xMidYMax slice">'
    svg += "".join(f'<path d="{P(pts)} L350,300 L0,300 Z" fill="{t}"/>' for pts, t in zip(rs, tones))
    svg += f'<path d="{P(rs[0])}" fill="none" stroke="#b08d4f" stroke-width="1.5"/></svg>'
    return f'<div class="sunrise">{svg}<div class="sr-mark">{mark(w=140)}</div></div>'

def horizon_mark():
    return f'<div class="markalone">{mark("#1e3b30", "#b08d4f", w=170)}</div>'

TONES = ["#24443a", "#1f3c31", "#1a3329", "#142a21", "#0e1d16"]
def ridges(sun=True, h=300):
    sx = 1440 / 210
    rs = [ridge(*r, 0.45, 5) for r in R5]
    k = (h - 20) / (300 - 160)
    T = lambda pts: [(round(x * sx), round((y - 160) * k + 14)) for x, y in pts]
    fp = lambda p: "M" + " L".join(f"{x},{y}" for x, y in p)
    out = [f'<svg class="ridges" aria-hidden="true" viewBox="0 0 1440 {h}" preserveAspectRatio="xMidYMax slice" style="height:{h}px">']
    if sun:
        px, py = T([(150, 168)])[0]
        out.append(f'<circle cx="{px-5}" cy="{py+14}" r="46" fill="#cdb27f"/>')
    for p, c in zip(rs, TONES):
        pts = T(p)
        out.append(f'<path d="{fp(pts)} L{pts[-1][0]},{h+40} L{pts[0][0]},{h+40} Z" fill="{c}"/>')
    out.append(f'<path d="{fp(T(rs[0]))}" fill="none" stroke="#b08d4f" stroke-width="1.2"/></svg>')
    return "".join(out)
HERO_RIDGES = ridges(True, 440)

def ridges_phone():
    rs = [ridge(*q, 0.45, 5) for q in R5]
    y0, vh = 145, 152
    fp = lambda p: "M" + " L".join(f"{x:.1f},{y - y0:.1f}" for x, y in p)
    out = [f'<svg class="ridges ridges-m" aria-hidden="true" viewBox="0 0 210 {vh}" preserveAspectRatio="xMidYMax meet">',
           f'<circle cx="149" cy="{171 - y0}" r="13" fill="#cdb27f"/>']
    for p, c in zip(rs, TONES):
        out.append(f'<path d="{fp(p)} L215,{vh + 5} L-5,{vh + 5} Z" fill="{c}"/>')
    out.append(f'<path d="{fp(rs[0])}" fill="none" stroke="#b08d4f" stroke-width="0.35"/></svg>')
    return "".join(out)
HERO_RIDGES = HERO_RIDGES.replace('class="ridges"', 'class="ridges ridges-d"', 1) + ridges_phone()
LOW_RIDGES = ridges(False, 190)

def thin_ridge(col, i, w=150, h=36):
    pts = ridge(100 + i * 7, 30, 8, [(30 + i * 25, 18), (150 - i * 10, 12)], x0=0, x1=210)
    pts = [(round(x * w / 210, 1), round(y * h / 34, 1)) for x, y in pts]
    return f'<svg aria-hidden="true" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><path d="M' + " L".join(f"{x},{y}" for x, y in pts) + f'" fill="none" stroke="{col}" stroke-width="1.4"/></svg>'

CSS = """@font-face{font-family:PPNM;src:url(/assets/fonts/PPNM-Regular.woff2) format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:PPNM;src:url(/assets/fonts/PPNM-Medium.woff2) format('woff2');font-weight:500;font-display:swap}
@font-face{font-family:CG;src:url(/assets/fonts/CG-400-normal.woff2) format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:CG;src:url(/assets/fonts/CG-400-italic.woff2) format('woff2');font-weight:400;font-style:italic;font-display:swap}
@font-face{font-family:CG;src:url(/assets/fonts/CG-500-normal.woff2) format('woff2');font-weight:500;font-display:swap}
@font-face{font-family:CG;src:url(/assets/fonts/CG-600-normal.woff2) format('woff2');font-weight:600;font-display:swap}
:root{--paper:#faf8f3;--paper2:#f1ede4;--ink:#1c2420;--muted:#5f6360;--body:#3d4440;--hair:#d9d5cc;--forest:#1e3b30;--deep:#14291f;--tint:#dce5df;--gold:#b08d4f;--goldf:#cdb27f;--goldt:#80632f;--brick:#9c4a36}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:PPNM,system-ui,sans-serif;font-size:17px;line-height:1.6;font-variant-numeric:lining-nums;-webkit-font-smoothing:antialiased}
a{color:var(--forest)}a:hover{color:var(--goldt)}
img,svg{max-width:100%}
.wrap{max-width:1200px;margin:0 auto;padding:0 32px}
.sec{padding:96px 0}.sec.tint{background:var(--paper2)}.sec.white{background:#fff;border-top:1px solid #e5e1d8;border-bottom:1px solid #e5e1d8}
.sec.green{background:var(--forest);color:var(--paper)}
.eyebrow{font-size:12px;font-weight:500;letter-spacing:.24em;text-transform:uppercase;color:var(--goldt);margin:0}
.dark .eyebrow,.green .eyebrow{color:var(--goldf)}
h1,h2,h3{font-family:CG,Georgia,serif;font-weight:500;margin:0;line-height:1.08}
h1{font-size:clamp(46px,7.5vw,100px);line-height:.98;letter-spacing:-.01em}
h2{font-size:clamp(34px,4.2vw,46px);margin:12px 0 18px}
h3{font-size:26px;line-height:1.15}
p{margin:0 0 16px}.lead{font-size:19px;color:var(--body);max-width:640px}
.dark .lead,.green .lead{color:#d8ddd8}
.btn{display:inline-block;font-size:15px;font-weight:500;letter-spacing:.04em;padding:15px 26px;text-decoration:none;border:1px solid transparent;line-height:1.3}
.btn.gold{background:var(--goldf);color:var(--deep)}.btn.gold:hover{background:#d9c296;color:var(--deep)}
.btn.line{border-color:#5d7a6d;color:var(--paper)}.btn.line:hover{border-color:var(--goldf);color:var(--goldf)}
.btn.dark{background:var(--forest);color:var(--paper)}.btn.dark:hover{background:var(--deep);color:var(--paper)}
.btn.outline{border-color:var(--forest);color:var(--forest)}.btn.outline:hover{background:var(--forest);color:var(--paper)}
.btns{display:flex;gap:14px;flex-wrap:wrap;margin-top:32px}
/* header */
.dark{background:var(--deep);color:var(--paper);position:relative;overflow:hidden}
.nav{position:relative;z-index:3;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:26px 0}
.brand{display:flex;align-items:center;gap:14px;color:var(--paper);text-decoration:none}
.brand span{font-family:CG,serif;font-weight:500;font-size:20px;letter-spacing:.36em}
.brand:hover{color:var(--goldf)}.brand svg{flex:none}
.links{display:flex;gap:30px;font-size:14px}
.links a{color:var(--paper);text-decoration:none}.links a:hover,.links a[aria-current]{color:var(--goldf)}
.nav .btn{padding:12px 20px;font-size:14px;border-color:var(--goldf);color:var(--paper)}
.menu{display:none;background:none;font-family:inherit;cursor:pointer}.mpanel{position:fixed;inset:0;z-index:50;background:var(--deep);color:var(--paper);padding:26px 20px 40px;flex-direction:column;overflow-y:auto}.mpanel:not([hidden]){display:flex}.mtop{display:flex;justify-content:space-between;align-items:center}.mclose{background:none;border:1px solid #5d7a6d;color:var(--paper);width:42px;height:42px;display:flex;align-items:center;justify-content:center;cursor:pointer}.mlinks{display:flex;flex-direction:column;margin-top:48px;border-top:1px solid #2f4a3f}.mlinks a{font-family:CG,serif;font-size:32px;line-height:1.2;color:var(--paper);text-decoration:none;padding:16px 0;border-bottom:1px solid #2f4a3f}.mlinks a[aria-current]{color:var(--goldf)}.mapply{margin-top:36px;text-align:center}.mtag{font-family:CG,serif;font-style:italic;font-size:20px;color:var(--goldf);margin-top:auto;padding-top:40px}body.mopen{overflow:hidden}
.hero{position:relative;z-index:2;padding:64px 0 0}
.hero h1{margin:20px 0 26px;max-width:820px}
.tag{font-family:CG,serif;font-style:italic;font-size:22px;color:var(--goldf);margin-top:40px}
.ridges{position:absolute;left:0;right:0;bottom:0;width:100%;display:block}.ridges-m{display:none;height:auto}
.has-ridges{padding-bottom:380px}.has-low{padding-bottom:170px}
.pagehead{position:relative;z-index:2;padding:40px 0 72px}
.pagehead h1{font-size:clamp(42px,6vw,76px);margin:16px 0 18px}
.back{font-size:14px;color:var(--goldf);text-decoration:none}
/* stats */
.stats{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid var(--hair)}
.stats div{padding:36px 24px 36px 0}.stats b{display:block;font-family:CG,serif;font-weight:500;font-size:56px;line-height:1;color:var(--forest)}
.stats3{grid-template-columns:repeat(3,1fr)}.stats3 b{font-size:44px}
.stats span{display:block;font-size:14px;color:var(--muted);margin-top:8px}
/* grids */
.rowhead{display:flex;justify-content:space-between;align-items:flex-end;gap:32px;flex-wrap:wrap}
.ranges{display:grid;grid-template-columns:repeat(auto-fit,minmax(310px,1fr));gap:48px;margin-top:56px}
.range{display:flex;flex-direction:column;gap:12px;border-top:3px solid var(--c);padding-top:20px;color:var(--ink);text-decoration:none}
.range .eyebrow{color:var(--c)}.range p{font-size:15px;color:var(--body);margin:0}
.range ul{list-style:none;margin:6px 0 0;padding:0;font-size:14px}.range li{padding:6px 0;border-top:1px solid #e5e1d8}
.range:hover h3{color:var(--goldt)}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:40px;margin-top:56px;padding-top:28px;border-top:1px solid var(--gold)}
.steps i{display:block;width:22px;height:22px;border-radius:50%;border:1.5px solid var(--forest);margin-bottom:12px}
.steps p{font-size:15px;color:var(--body);margin:8px 0 0}
.two{display:flex;gap:64px;flex-wrap:wrap}.two>*{flex:1 1 380px}
.ai div{display:flex;gap:18px;padding:22px 0;border-top:1px solid #3a5248}
.ai em{font-family:CG,serif;font-style:normal;font-size:30px;line-height:1;color:var(--goldf);min-width:36px}
.ai h3{font-size:24px;margin-bottom:6px}.ai p{font-size:15px;color:#c9cec8;margin:0}
.founder{display:flex;gap:56px;align-items:center;flex-wrap:wrap}
.sunrise{position:relative;width:400px;max-width:100%;aspect-ratio:7/6;background:var(--deep);overflow:hidden;flex:none}.sr-ridges{position:absolute;inset:0;width:100%;height:100%}.sr-mark{position:absolute;left:50%;top:22%;transform:translateX(-50%)}.sr-mark svg{display:block;width:140px;height:auto}.markalone{margin-bottom:40px}.markalone svg{display:block}
.packs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.packs div{background:var(--forest);color:var(--paper);padding:28px}
.packs b{display:block;font-family:CG,serif;font-weight:500;font-size:52px;line-height:1}
.packs small{display:block;font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--goldf);margin-top:6px}
.packs p{font-size:14px;color:#d8ddd8;margin:14px 0 0}
.center{text-align:center}.center .lead{margin:0 auto}
/* map */
.filters{display:flex;gap:10px;flex-wrap:wrap;padding-bottom:28px;border-bottom:1px solid var(--hair)}
.filters button{font-family:inherit;font-size:14px;padding:11px 18px;min-height:44px;cursor:pointer;border:1px solid var(--hair);background:transparent;color:var(--ink)}
.filters button[aria-pressed=true]{background:var(--forest);border-color:var(--forest);color:var(--paper)}
.count{font-size:14px;color:var(--muted);margin:20px 0 0}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:24px;margin-top:24px}
.card{display:flex;flex-direction:column;gap:12px;background:#fff;border:1px solid #e5e1d8;padding:28px;color:var(--ink);text-decoration:none}
.card:hover{border-color:var(--gold)}.card:hover h3{color:var(--goldt)}
.card .top{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}
.num{font-family:CG,serif;font-size:40px;line-height:.9;color:var(--gold)}
.rtag{font-size:11px;font-weight:500;letter-spacing:.18em;text-transform:uppercase;color:var(--c);text-align:right;max-width:170px;line-height:1.4}
.card h3{font-size:25px}.card p{font-size:14.5px;color:var(--body);margin:0}.card .sum{flex:1}
.card .who{font-size:13px;color:var(--muted)}
.card .meta{display:flex;justify-content:space-between;border-top:1px solid #e5e1d8;padding-top:14px;font-size:13px}
.card .meta b{font-weight:500}
.band{margin-top:72px;padding:40px;background:var(--forest);color:var(--paper);display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
.band h2{font-size:32px;margin:10px 0 6px}.band p{font-size:15px;color:#d8ddd8;margin:0}
.band .btn{border-color:var(--goldf);color:var(--paper)}
/* expedition */
.facts{display:grid;grid-template-columns:repeat(5,1fr);margin-top:48px}
.facts div{padding:22px 20px 22px 0;border-top:1px solid #3a5248}
.facts small{display:block;font-size:11px;font-weight:500;letter-spacing:.24em;text-transform:uppercase;color:var(--goldf)}
.facts b{display:block;font-family:CG,serif;font-weight:400;font-size:24px;margin-top:8px}
.summit{background:var(--paper2);padding:32px;align-self:flex-start}
.summit .eyebrow{color:var(--brick)}.summit p{font-family:CG,serif;font-size:26px;line-height:1.3;margin:14px 0 0}
.week{display:grid;grid-template-columns:72px minmax(0,1fr) minmax(0,1fr);gap:24px;padding:22px 0;border-top:1px solid var(--hair)}
.week .n{font-family:CG,serif;font-size:34px;line-height:1;color:var(--forest)}
.week small{display:block;font-size:11px;font-weight:500;letter-spacing:.24em;text-transform:uppercase;color:var(--goldt);margin-bottom:6px}
.week .t{font-family:CG,serif;font-weight:500;font-size:23px;line-height:1.2}.week .l{font-size:15.5px;color:var(--body)}
.rhythm{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:32px}
.rhythm div{border-top:1px solid var(--gold);padding-top:16px}.rhythm b{font-family:CG,serif;font-weight:500;font-size:22px;display:block}
.rhythm small{display:block;color:var(--goldt);font-size:13px;margin:4px 0 8px}.rhythm p{font-size:15px;color:var(--body);margin:0}
.ticks{list-style:none;margin:0;padding:0}.ticks li{padding:16px 0;border-top:1px solid var(--hair)}.ticks li:last-child{border-bottom:1px solid var(--hair)}
.trail{border-top:3px solid var(--forest);padding-top:24px;display:flex;justify-content:space-between;gap:32px;flex-wrap:wrap;align-items:center}
.trail h3{font-size:30px;margin:10px 0 6px}
/* forms */
.form{display:grid;gap:18px;max-width:640px;margin-top:32px}
.form label{display:grid;gap:6px;font-size:14px;font-weight:500}
.form label{min-width:0}.form input,.form select,.form textarea{width:100%;max-width:100%;font:inherit;font-size:16px;padding:13px 14px;border:1px solid var(--hair);background:#fff;color:var(--ink);border-radius:0}
.form textarea{min-height:120px}
.note{font-size:14px;color:var(--muted)}
/* footer */
footer{background:var(--deep);color:#b4b8b2;font-size:15px}
footer .wrap{padding-top:64px;padding-bottom:64px;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
footer .brand span{font-size:19px}footer .tagf{font-family:CG,serif;font-style:italic;font-size:23px;color:var(--goldf)}
.citiesband{text-align:center;border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);padding:40px 0}.cityrow{font-family:CG,serif;font-size:32px;color:var(--ink);margin:0;line-height:1.35}.cityrow span,.cities span{white-space:nowrap}.cityrow i{color:var(--gold);font-style:normal;padding:0 4px 0 12px}.cityrow,.cities{text-wrap:balance}@media (max-width:620px){.cityrow{font-size:25px}}footer a{color:#b4b8b2}.cities{flex-basis:100%;border-top:1px solid #2f4a3f;padding-top:26px;font-size:11.5px;letter-spacing:.26em;color:#8f9a92}
@media (max-width:900px){.links{display:none}.facts{grid-template-columns:repeat(2,1fr)}.steps,.rhythm{grid-template-columns:repeat(2,1fr)}.stats{grid-template-columns:repeat(2,1fr)}}
@media (max-width:620px){body{font-size:16px}.wrap{padding-left:20px;padding-right:20px}.sec{padding-top:64px;padding-bottom:64px}.nav .btn{display:none}.menu{display:inline-block;color:var(--paper);font-size:14px;border:1px solid #5d7a6d;padding:9px 14px;text-decoration:none}
.brand{gap:11px}.brand span{font-size:17px;letter-spacing:.15em;white-space:nowrap}.nav{gap:12px}.brand svg{width:38px;height:30px}footer .brand span{font-size:17px}footer .brand svg{width:38px;height:30px}footer .wrap{flex-direction:column;align-items:flex-start;gap:18px}.steps,.rhythm,.packs,.stats3{grid-template-columns:1fr !important}.week{grid-template-columns:44px 1fr}.week .l{grid-column:2}.has-ridges{padding-bottom:calc(72.4vw - 60px)}.ridges-d{display:none}.ridges-m{display:block}.sunrise{width:100%}.sr-mark svg{width:120px}.band{padding:28px}.cards{grid-template-columns:1fr}}

@media (max-width:374px){.nav .brand span{font-size:15.5px;letter-spacing:.13em}.nav .brand svg{width:34px;height:26px}}"""

def head(title, desc, path):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/CG-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/PPNM-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v={CSS_V}">
</head>
<body>'''

import hashlib
CSS_V = hashlib.md5(CSS.encode()).hexdigest()[:8]

def nav(active=''):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''<div class="wrap"><header class="nav">
<a class="brand" href="/" aria-label="Futuro Institute home">{mark()}<span>FUTURO INSTITUTE</span></a>
<nav class="links" aria-label="Main">{a("/expeditions/","Expeditions","map")}{a("/#how","How it works","how")}{a("/organisations","For organisations","org")}{a("/about","About","about")}</nav>
<a class="btn" href="/apply">Apply</a><button class="menu" type="button" aria-expanded="false" aria-controls="mnav">Menu</button>
</header></div>
<div class="mpanel" id="mnav" role="dialog" aria-modal="true" aria-label="Menu" hidden>
<div class="mtop"><a class="brand" href="/">{mark(w=32)}<span>FUTURO INSTITUTE</span></a><button class="mclose" type="button" aria-label="Close menu"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M5 5L19 19M19 5L5 19" stroke="currentColor" stroke-width="1.6" fill="none"/></svg></button></div>
<nav class="mlinks" aria-label="Main"><a href="/">Home</a><a href="/expeditions/">Expeditions</a><a href="/#how">How it works</a><a href="/organisations">For organisations</a><a href="/about">About</a></nav>
<a class="btn gold mapply" href="/apply">Apply for a founding cohort</a><p class="mtag">Find your way forward</p></div>'''

FOOT = f'''<footer><div class="wrap">
<a class="brand" href="/">{mark(w=40)}<span>FUTURO INSTITUTE</span></a>
<div class="tagf">Find your way forward</div>
<div><a href="/expeditions/">Expeditions</a> · <a href="/organisations">For organisations</a> · <a href="/about">About</a> · <a href="/apply">Apply</a></div>
<div class="cities"><span>NEW YORK ·</span> <span>AMSTERDAM ·</span> <span>DUBAI ·</span> <span>NEW DELHI ·</span> <span>SINGAPORE ·</span> <span>MELBOURNE</span></div>
</div></footer>
<script>(function(){{var b=document.querySelector('.menu'),p=document.getElementById('mnav');if(!b||!p)return;var c=p.querySelector('.mclose');
function o(){{p.hidden=false;b.setAttribute('aria-expanded','true');document.body.classList.add('mopen');c.focus()}}
function x(){{p.hidden=true;b.setAttribute('aria-expanded','false');document.body.classList.remove('mopen');b.focus()}}
b.addEventListener('click',o);c.addEventListener('click',x);p.addEventListener('click',function(e){{if(e.target.closest('a'))x()}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&!p.hidden)x()}})}})();</script>
</body></html>'''

def write(path, s):
    full = f'{OUT}{path}'
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(s)

def esc(s): return s  # data already HTML-safe (uses &amp;)

counts = {k: sum(1 for e in E if e[1] == k) for k, *_ in RANGES}
def price(n): return "USD 1,790" if n in LEADER else "USD 1,190"

# ---------- HOME ----------
range_cards = ""
for k, name, col, desc in RANGES:
    if k == 'foothills': continue
    lis = "".join(f'<li>{e[2]}</li>' for e in E if e[1] == k)
    range_cards += f'<a class="range" style="--c:{col}" href="/expeditions/#{k}"><p class="eyebrow">{counts[k]} expeditions</p><h3>{name}</h3><p>{desc}</p><ul>{lis}</ul></a>'

steps = [("Week 0", "Base Camp", "A welcome call, AI tools set up, and Learning Circles formed.", "var(--forest)"),
         ("Weeks 1–4", "On the trail", "Live sessions with your Ranger, a Trail Guide and a hands-on Field Lab each week.", "var(--paper)"),
         ("Final week", "Summit", "Present an AI-enabled fix for a real problem at your own company.", "var(--brick)"),
         ("After", "Trail Badge", "A verifiable badge listing the skills you showed, ready for LinkedIn.", "var(--gold)")]
steps_html = "".join(f'<div><i style="background:{c}"></i><p class="eyebrow" style="font-size:11px">{w}</p><h3 style="margin-top:8px">{t}</h3><p>{d}</p></div>' for w, t, d, c in steps)
ai = [("i", "In the name", "Every title says what AI changes in that discipline."),
      ("ii", "A Field Lab every week", "Build something real: a prompt library, an agent workflow, a scorecard or a dashboard."),
      ("iii", "A personal AI kit", "Every lab adds to a toolkit you keep after the expedition ends."),
      ("iv", "A responsible-AI checkpoint", "Each week covers bias, privacy and where a human must decide."),
      ("v", "An AI Summit", "Present an AI-enabled fix for a real problem at your company.")]
ai_html = "".join(f'<div><em>{n}</em><div style="border:0;padding:0;display:block"><h3>{t}</h3><p>{d}</p></div></div>' for n, t, d in ai)

home = head("Futuro Institute: The AI HR Academy", "Seventeen live online expeditions for HR and talent leaders, across five Ranges, with AI at the heart of every one.", "/") + f'''
<section class="dark has-ridges">
{nav()}
<div class="wrap hero">
<p class="eyebrow">Futuro Institute Learning Expeditions</p>
<h1>The AI HR Academy</h1>
<p class="lead">Seventeen live online expeditions across five Ranges. Four or five weeks each, led by senior practitioners, with AI at the heart of every one.</p>
<div class="btns"><a class="btn gold" href="/expeditions/">Find your expedition</a><a class="btn line" href="#how">How it works</a></div>
<p class="tag">Find your way forward</p>
</div>
{HERO_RIDGES}
</section>
<section><div class="wrap"><div class="stats">
<div><b>17</b><span>expeditions across every HR discipline</span></div>
<div><b>5</b><span>Ranges, plus The Foothills to start</span></div>
<div><b>4–5</b><span>weeks, live online, about 4 hours a week</span></div>
<div><b>20–25</b><span>learners a cohort, in Learning Circles of 3–4</span></div>
</div></div></section>
<section class="sec" id="ranges"><div class="wrap">
<div class="rowhead"><div><p class="eyebrow">The map</p><h2>Five Ranges, seventeen expeditions</h2>
<p class="lead">Each Range is a family of expeditions in one part of HR. Start in The Foothills with AI Foundations, take a single expedition, follow a Trail of three, or cross a whole Range.</p></div>
<a class="btn outline" href="/expeditions/">See all expeditions</a></div>
<div class="ranges">{range_cards}</div>
</div></section>
<section class="sec tint" id="how"><div class="wrap">
<p class="eyebrow">How an expedition works</p><h2>Base Camp to Summit</h2>
<p class="lead">Every expedition follows the same route: a weekly two-hour live session with your Ranger, a senior Trail Guide and a Field Lab, plus a Learning Circle huddle and short trail prep.</p>
<div class="steps">{steps_html}</div>
</div></section>
<section class="sec green"><div class="wrap two">
<div><p class="eyebrow">Our difference</p><h2>AI in every expedition</h2>
<p class="lead">Not a module bolted on at the end. You use AI on your own work in every single week, and leave with a toolkit and a project to prove it.</p></div>
<div class="ai" style="flex-grow:1.4">{ai_html}</div>
</div></section>
<section class="sec"><div class="wrap founder">
{sunrise_panel()}
<div style="flex:1 1 420px"><p class="eyebrow">Led by people who do the work</p><h2>Practitioners, not lecturers</h2>
<p class="lead">Each expedition is led by a lead Learning Ranger and a co-Ranger who stay with the cohort every week, with CHROs, global HR heads and technology leaders joining as Trail Guides.</p>
<p class="lead">Futuro Institute was founded by business and HR leaders who have led talent and transformation work in global companies.</p>
<a href="/about">More about Futuro Institute</a></div>
</div></section>
<section class="sec tint"><div class="wrap two" style="align-items:flex-start">
<div><p class="eyebrow">For organisations</p><h2>Build AI capability across your HR team</h2>
<p class="lead">Buy seats once and let your people choose the expeditions they need. Credits last 12 months on any expedition, with progress reporting for HR leaders.</p>
<a class="btn dark" href="/organisations" style="margin-top:16px">Plans for teams</a></div>
<div class="packs"><div><b>10</b><small>seats</small><p>A team or a pilot group</p></div><div><b>20</b><small>seats</small><p>A whole function</p></div><div><b>40</b><small>seats</small><p>HR-wide programme</p></div></div>
</div></section>
<section class="dark has-low"><div class="wrap sec center" style="position:relative;z-index:2">
<p class="eyebrow">Founding cohorts, 2027</p><h2>Join a founding cohort</h2>
<p class="lead">Places are limited to 25 a cohort, by application. Find the expedition that fits you, then apply.</p>
<div class="btns" style="justify-content:center"><a class="btn gold" href="/expeditions/">Find your expedition</a></div>
</div>{LOW_RIDGES}</section>
''' + FOOT
write('/index.html', home)

# ---------- MAP ----------
cards = ""
for e in E:
    num, k, title, weeks, level, who, summ, *_ = e
    name, col, _ = R[k]
    w = who[0].lower() + who[1:] if who[1:2].islower() else who
    cards += f'''<a class="card" data-range="{k}" style="--c:{col}" href="/expeditions/{SLUG[num]}">
<div class="top"><span class="num">{num:02d}</span><span class="rtag">{name}</span></div>
<h3>{title}</h3><p class="sum">{summ}</p><p class="who">For {w}</p>
<div class="meta"><span>{weeks} weeks · {level}</span><b>{price(num)}</b></div></a>'''
btns = '<button type="button" data-f="all" aria-pressed="true">All</button>' + "".join(f'<button type="button" data-f="{k}" aria-pressed="false">{n.replace(" Range","")}</button>' for k, n, c, d in RANGES)
mapjs = """<script>
(function(){var b=document.querySelectorAll('.filters button'),c=document.querySelectorAll('.card'),n=document.querySelector('.count');
function set(f){var k=0;c.forEach(function(x){var s=f==='all'||x.dataset.range===f;x.style.display=s?'':'none';if(s)k++});
b.forEach(function(x){x.setAttribute('aria-pressed',x.dataset.f===f)});n.textContent=k+(k===1?' expedition':' expeditions')}
b.forEach(function(x){x.addEventListener('click',function(){set(x.dataset.f);history.replaceState(null,'',x.dataset.f==='all'?location.pathname:'#'+x.dataset.f)})});
var h=location.hash.slice(1);if(h&&document.querySelector('[data-f="'+h+'"]'))set(h);})();
</script>"""
mp = head("All expeditions | Futuro Institute", "Seventeen live online AI-era expeditions for HR and talent leaders, in five Ranges.", "/expeditions/") + f'''
<section class="dark">{nav("map")}
<div class="wrap pagehead"><p class="eyebrow">The map</p><h1>All expeditions</h1>
<p class="lead">Seventeen expeditions in five Ranges. Each runs live online for four or five weeks, in a cohort of 20 to 25.</p></div></section>
<section style="padding:40px 0 96px"><div class="wrap">
<div class="filters" role="group" aria-label="Filter by Range">{btns}</div>
<p class="count" aria-live="polite">17 expeditions</p>
<div class="cards">{cards}</div>
<div class="band"><div><p class="eyebrow">Trails</p><h2>Go further with a Trail</h2><p>Three expeditions that build on each other, at 15% less than taking them one by one.</p></div>
<a class="btn" href="/organisations#trails">See the Trails</a></div>
</div></section>
{mapjs}
''' + FOOT
write('/expeditions/index.html', mp)

# ---------- EXPEDITION PAGES ----------
WHY = {3: ("From opinions to evidence", "The best business partners walk into a leadership meeting with the numbers, the root cause and a plan. In five weeks you learn to read the business as the CEO does, diagnose people problems with data, and plan for work that AI is already changing, using AI as your analyst at every step.")}
for e in E:
    num, k, title, weeks, level, who, summ, wk, summit, lead = e
    name, col, rdesc = R[k]
    ridx = [x[0] for x in RANGES].index(k)
    w = who[0].lower() + who[1:] if who[1:2].islower() else who
    facts = [("Length", f"{weeks} weeks"), ("Format", "Live online"), ("Time", "About 4 hours a week"), ("Cohort", "20–25 learners"), ("Investment", price(num))]
    facts_html = "".join(f'<div><small>{a}</small><b>{b}</b></div>' for a, b in facts)
    weeks_html = "".join(f'<div class="week"><div class="n">{i+1}</div><div><small>Theme</small><div class="t">{t}</div></div><div class="l"><small>Field Lab</small>{l}</div></div>' for i, (t, l) in enumerate(wk))
    wh, wp = WHY.get(num, ("Why this expedition", summ + " Every week pairs a live session with a hands-on Field Lab, so you practise each idea on your own work, with AI, before the next session."))
    trails = [(n, ids) for n, ids in TRAILS if num in ids]
    trail_html = ""
    if trails:
        tn, ids = trails[0]
        trail_html = f'''<section class="sec"><div class="wrap"><div class="trail"><div><p class="eyebrow">Part of the {tn}</p>
<h3>{" + ".join(SHORT[i] for i in ids)}</h3><p class="note" style="margin:0">Take all three for 15% less.</p></div>
<a class="btn outline" href="/organisations#trails">See the Trails</a></div></div></section>'''
    led = ''
    pg = head(f"{html.unescape(title)} | Futuro Institute", html.unescape(summ), f"/expeditions/{SLUG[num]}") + f'''
<section class="dark">{nav("map")}
<div class="wrap pagehead"><a class="back" href="/expeditions/">← All expeditions</a>
<div style="display:flex;align-items:center;gap:20px;margin-top:32px;flex-wrap:wrap"><p class="eyebrow">{name} · Expedition {num:02d}</p>{thin_ridge("#cdb27f", ridx)}</div>
<h1>{title}</h1>
<p class="lead">{summ if summ.startswith("For ") else "For " + w + ". " + summ}</p>
<div class="facts">{facts_html}</div>
<div class="btns"><a class="btn gold" href="/apply?expedition={SLUG[num]}">Apply for the founding cohort</a><a class="btn line" href="#weeks">See the {weeks} weeks</a></div>
</div></section>
<section class="sec"><div class="wrap two">
<div style="flex-grow:1.3"><p class="eyebrow">{"Why this expedition" if num in WHY else name}</p><h2>{wh}</h2><p class="lead">{wp}</p>{led}</div>
<div class="summit"><p class="eyebrow">Your Summit</p><p>{summit}</p></div>
</div></section>
<section class="sec white" id="weeks"><div class="wrap">
<p class="eyebrow">The route</p><h2>{weeks} weeks on the trail</h2>
<p class="lead" style="margin-bottom:40px">Each week has a two-hour live session: Ranger teaching, a senior Trail Guide, and a 40-minute Field Lab in your Learning Circle.</p>
{weeks_html}
</div></section>
<section class="sec"><div class="wrap">
<p class="eyebrow">A week on the trail</p><h2>About four hours a week</h2>
<div class="rhythm">
<div><b>Trail prep</b><small>45 min, your own time</small><p>A short read or video, plus one AI drill on a real task from your job.</p></div>
<div><b>Live session</b><small>2 hours</small><p>Ranger teaching, a Trail Guide, a Field Lab in your Learning Circle, and commitments for the week.</p></div>
<div><b>Circle huddle</b><small>30 min</small><p>Your Learning Circle reviews each member's lab work and checks commitments.</p></div>
<div><b>Ranger hour</b><small>30 min, optional</small><p>Open questions with your Learning Ranger.</p></div>
</div></div></section>
<section class="sec tint"><div class="wrap two">
<div><p class="eyebrow">Your guides and your badge</p><h2>Learning Rangers and the Trail Badge</h2>
<p class="lead">A lead Ranger and a co-Ranger stay with your cohort every week. They are named when the cohort opens, so you know exactly who will guide you before you join.</p></div>
<div><p class="eyebrow" style="margin-bottom:12px">To earn your Trail Badge</p><ul class="ticks">
<li>Attend at least 80% of live sessions</li><li>Finish every Field Lab</li><li>Score 70% or more on the final check</li><li>Pass the Summit panel</li></ul></div>
</div></section>
{trail_html}
<section class="dark has-low"><div class="wrap sec center" style="position:relative;z-index:2">
<p class="eyebrow">Founding cohort, 2027</p><h2>Apply for the founding cohort</h2>
<p class="lead">25 places, by application. Tell us your role and the problem you want to solve, and we will reply within a week.</p>
<div class="btns" style="justify-content:center"><a class="btn gold" href="/apply?expedition={SLUG[num]}">Start your application</a></div>
</div>{LOW_RIDGES}</section>
''' + FOOT
    write(f'/expeditions/{SLUG[num]}.html', pg)

# ---------- ORGANISATIONS ----------
trail_list = "".join(f'<li><b style="font-family:CG,serif;font-size:22px;font-weight:500;color:var(--forest)">{n}</b><br><span class="note" style="color:var(--body)">{" + ".join(f"<a href=/expeditions/{SLUG[i]}>{SHORT[i]}</a>" for i in ids)}</span></li>' for n, ids in TRAILS)
org = head("For organisations | Futuro Institute", "Company credit packs for Futuro Institute Learning Expeditions: build AI capability across your HR team.", "/organisations") + f'''
<section class="dark">{nav("org")}
<div class="wrap pagehead"><p class="eyebrow">For organisations</p><h1>Build AI capability across your HR team</h1>
<p class="lead">Buy seats once and let your people choose the expeditions they need, with progress reporting for HR leaders.</p></div></section>
<section class="sec"><div class="wrap">
<p class="eyebrow">Company credit packs</p><h2>One pack, any expedition</h2>
<p class="lead">Credits are valid for 12 months on any of the 17 expeditions. Your people apply as usual and join cohorts with leaders from other organisations.</p>
<div class="packs" style="margin-top:40px"><div><b>10</b><small>seats</small><p>A team or a pilot group</p></div><div><b>20</b><small>seats</small><p>A function, such as TA or HR business partnering</p></div><div><b>40</b><small>seats</small><p>An HR-wide AI capability programme</p></div></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="citiesband">
<p class="cityrow"><span>New York<i>·</i></span> <span>Amsterdam<i>·</i></span> <span>Dubai<i>·</i></span> <span>New Delhi<i>·</i></span> <span>Singapore<i>·</i></span> <span>Melbourne</span></p>
</div></div></section>
<section class="sec tint"><div class="wrap">
<p class="eyebrow">Individual places</p><h2>Prices per expedition</h2>
<div class="stats stats3" style="border-top:1px solid var(--gold);margin-top:24px">
<div><b>USD 1,190</b><span>Practitioner expeditions: for HRBPs, recruiters, specialists and managers</span></div>
<div><b>USD 1,790</b><span>Leader expeditions: SHAPE, BRAINS, and Org Design and Change</span></div>
<div><b>15% off</b><span>A Trail of three linked expeditions, taken within 12 months</span></div>
</div>
<p class="note" style="margin-top:20px">Prices are in US dollars. Local pricing is available on request.</p>
</div></section>
<section class="sec" id="trails"><div class="wrap two">
<div><p class="eyebrow">Trails</p><h2>Seven Trails of three</h2><p class="lead">Each Trail joins three expeditions that build on each other, for a role or a capability.</p></div>
<ul class="ticks">{trail_list}</ul>
</div></section>
<section class="sec green"><div class="wrap two">
<div><p class="eyebrow">Every expedition includes</p><h2>What your people get</h2></div>
<ul class="ticks" style="color:var(--paper)"><li>Live sessions with a lead Ranger and co-Ranger</li><li>A senior Trail Guide every week</li><li>A hands-on Field Lab every week</li><li>A Learning Circle of 3–4 peers</li><li>A personal AI kit to keep</li><li>The Summit panel and a verifiable Trail Badge</li></ul>
</div></section>
<section class="dark has-low"><div class="wrap sec center" style="position:relative;z-index:2">
<p class="eyebrow">Talk to us</p><h2>Plan a programme for your team</h2>
<p class="lead">Tell us about your team and what you want them to be able to do, and we will suggest the right mix of expeditions.</p>
<div class="btns" style="justify-content:center"><a class="btn gold" href="/apply?type=organisation">Get in touch</a></div>
</div>{LOW_RIDGES}</section>
''' + FOOT
write('/organisations.html', org)

# ---------- ABOUT ----------
about = head("About | Futuro Institute", "Futuro Institute runs Learning Expeditions: live, AI-first programmes for HR and talent leaders.", "/about") + f'''
<section class="dark">{nav("about")}
<div class="wrap pagehead"><p class="eyebrow">About</p><h1>Find your way forward</h1>
<p class="lead">Futuro Institute runs Learning Expeditions: live, practical programmes that help HR and talent leaders lead their organisations into the AI era.</p></div></section>
<section class="sec"><div class="wrap two">
<div><p class="eyebrow">What we believe</p><h2>Learning is a journey you take with others</h2></div>
<div><p class="lead">Most HR learning is a pile of videos watched alone. We built Futuro around a different idea: a small cohort, a guide who stays with you, peers who hold you to your commitments, and real work on your own job every week.</p>
<p class="lead">AI is changing every part of HR, so it is in every expedition, not saved for one module at the end.</p></div>
</div></section>
<section class="sec tint"><div class="wrap">
<p class="eyebrow">Our mark</p><h2>Exposure, Enlightenment, Experience</h2>
<div class="steps" style="grid-template-columns:repeat(3,1fr)">
<div><h3>The horizon</h3><p>Exposure: seeing how the best organisations really work.</p></div>
<div><h3>The rising sun</h3><p>Enlightenment: the understanding that changes how you see your own work.</p></div>
<div><h3>The arc</h3><p>Experience: doing the work, with guides beside you.</p></div>
</div></div></section>
<section class="sec" style="overflow:hidden"><div class="wrap">
{horizon_mark()}
<div style="max-width:760px"><p class="eyebrow">Who we are</p><h2>Built by people who have done the work</h2>
<p class="lead">Futuro Institute was founded by accomplished business and HR leaders with global experience, who have led talent, HR and transformation work in large global organisations and fast-growing companies.</p>
<p class="lead">That experience shapes every expedition: practical, rooted in real work, and taught by practitioners rather than lecturers.</p></div>
</div></section>
''' + FOOT
write('/about.html', about)

# ---------- APPLY ----------
opts = "".join(f'<option value="{SLUG[e[0]]}">{e[0]:02d} · {html.unescape(e[2])}</option>' for e in E)
applyjs = """<script>
(function(){var q=new URLSearchParams(location.search),s=document.getElementById('exp');var e=q.get('expedition');if(e&&s){s.value=e}
if(q.get('type')==='organisation'){var t=document.getElementById('kind');if(t)t.value='organisation'}
document.getElementById('apply').addEventListener('submit',function(ev){ev.preventDefault();var f=new FormData(ev.target);
var m='Futuro Institute application%0A'+['name','email','role','company','kind','expedition','goal'].map(function(k){return k+': '+encodeURIComponent(f.get(k)||'')}).join('%0A');
window.location.href='WA_URL?text='+m;});})();
</script>""".replace('WA_URL', WA)
ap = head("Apply | Futuro Institute", "Apply for a founding cohort of a Futuro Institute Learning Expedition.", "/apply") + f'''
<section class="dark">{nav()}
<div class="wrap pagehead"><p class="eyebrow">Founding cohorts, 2027</p><h1>Apply</h1>
<p class="lead">Places are limited to 25 a cohort. Tell us a little about you and the problem you want to solve, and we will reply within a week.</p></div></section>
<section class="sec"><div class="wrap">
<form class="form" id="apply">
<label>Full name<input name="name" required autocomplete="name"></label>
<label>Work email<input name="email" type="email" required autocomplete="email"></label>
<label>Role<input name="role" required autocomplete="organization-title"></label>
<label>Organisation<input name="company" autocomplete="organization"></label>
<label>I am applying<select name="kind" id="kind"><option value="individual">For myself</option><option value="organisation">For my team or organisation</option></select></label>
<label>Expedition<select name="expedition" id="exp"><option value="">Not sure yet</option>{opts}</select></label>
<label>What do you want to be able to do after the expedition?<textarea name="goal"></textarea></label>
<div><button class="btn dark" type="submit" style="border:0;cursor:pointer">Send application on WhatsApp</button></div>
<p class="note">This opens WhatsApp with your answers filled in, ready to send to the Futuro Institute team.</p>
</form>
</div></section>
{applyjs}
''' + FOOT
write('/apply.html', ap)

# ---------- 404, favicon, headers ----------
write('/404.html', head("Page not found | Futuro Institute", "Page not found.", "/404") + f'''<section class="dark has-low" style="min-height:70vh">{nav()}
<div class="wrap pagehead" style="position:relative;z-index:2"><p class="eyebrow">Off the trail</p><h1>This page isn't on the map</h1>
<div class="btns"><a class="btn gold" href="/">Back to Base Camp</a><a class="btn line" href="/expeditions/">All expeditions</a></div></div>{LOW_RIDGES}</section>''' + FOOT)
write('/favicon.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" fill="#14291f"/><g transform="translate(0,-20)"><path d="M34 140 A66 66 0 0 1 166 140" fill="none" stroke="#faf8f3" stroke-width="12"/><path d="M76 140 A24 24 0 0 1 124 140 Z" fill="#cdb27f"/><line x1="20" y1="148" x2="180" y2="148" stroke="#faf8f3" stroke-width="6" stroke-linecap="round"/></g></svg>')
write('/assets/style.css', CSS)
write('/_headers', "/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n")
write('/robots.txt', f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = ['/', '/expeditions/', '/organisations', '/about', '/apply'] + [f'/expeditions/{SLUG[e[0]]}' for e in E]
write('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f'<url><loc>{SITE}{u}</loc></url>' for u in urls) + '</urlset>\n')
print(json.dumps(SLUG, indent=0))
print(sum(len(fs) for _, _, fs in os.walk(OUT)), 'files')
