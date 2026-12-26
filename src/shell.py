# Executed by build.py (shares its namespace: src, G, MOD, AREA, SHORT, html, re, json, D).
# Turns the long page into an app: tab bar, area pages, topic pages, browse menu, videos.
def jdump(o): return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')

def strip(t): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()
def cut(t, n=150): return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + '…'

intro = {}
for m in re.finditer(r'<details class="topic" id="(t-[a-z]+)">.*?<p><b>Introduction\.</b>(.*?)</p>', src, re.S):
    intro[m.group(1)] = cut(strip(m.group(2)))
NAV = {}
for a in 'ABCDEFGHIJ':
    items = [{'k': i, 't': l, 'm': 1, 's': intro.get(i, '')} for i, l in MOD[a]]
    items += [{'k': g['k'], 't': g['t'].replace('Bangladesh: ', ''), 'm': 0, 's': cut(g['s'])} for g in G if g['a'] == a]
    t, d = AREA[a]
    NAV[a] = {'t': t, 'd': d, 'short': SHORT[a], 'items': items}
# regroup the topics into the ten fields; a missing or unknown topic stops the build
from areas import FIELDS, BD, OV as AOV
_it = {}
for v in NAV.values():
    for it in v['items']: _it.setdefault(it['k'], it)
assert set(_it) == {k for f in FIELDS.values() for k in f[3]}, set(_it) ^ {k for f in FIELDS.values() for k in f[3]}
NAV = {a: {'t': t, 'd': d, 'short': sh, 'items': [dict(_it[k], bd=int(k in BD or k.startswith('bd'))) for k in ks]} for a, (t, sh, d, ks) in FIELDS.items()}
for g in G: g['a'] = next(a for a, f in FIELDS.items() if g['k'] in f[3])
VIDS = video_json(D, [g['k'] for g in G] + list(intro))

# viewport + search meta
src = src.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
 '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
 '<meta name="apple-mobile-web-app-status-bar-style" content="default">', 1)
src = src.replace('<title>Ecofinhub | Economics and Finance Knowledge Hub</title>', '<title>Ecofinhub | Economics and Finance Knowledge Hub</title>\n'
 '<meta name="claude:search" content="An economics and finance learning app with six sections: subject areas from foundations to econometrics, a Ministry of Finance area on budgets, debt and public financial management, the Bangladesh economy, videos and reference. '
 'Each topic opens its own page with explanations, interactive charts, mind maps, video lessons, scored quizzes and saved progress. Works like an online course or study handbook on phone and desktop.">', 1)

# header: old anchor links become a Browse button
src = re.sub(r'(<nav style="display:flex;gap:14px;flex-wrap:wrap;align-items:center">).*?(<button id="themeBtn")',
 r'\1<button class="browse-btn hbtn" type="button">Search and browse</button>\n\2', src, count=1, flags=re.S)
src = src.replace('<div style="background:#1f3a5f;color:#fff;padding:10px 16px;', '<div class="topbar" style="background:#1f3a5f;color:#fff;padding:10px 16px;', 1)
src = src.replace('<div style="max-width:1120px;margin:0 auto;padding:40px 16px 28px">', '<div id="hero" style="max-width:1120px;margin:0 auto;padding:32px 16px 24px">', 1)
src = src.replace('<a href="#paths" style="padding:12px 18px;border-radius:8px;background:var(--accent)', '<a href="#area-A" style="padding:12px 18px;border-radius:8px;background:var(--accent)', 1)
src = src.replace('>Start a learning path</a>', '>Start with Foundations</a>', 1)

tabs = ['<nav id="tabs" class="tabs" aria-label="Sections"><button class="browse-btn tmenu" type="button" aria-label="All topics">☰</button>',
        '<a href="#home" data-v="home">Home</a>']
# as published: the 'Ideas & History' tab opens #bangladesh, not #area-J
TABS = [('bangladesh' if a == 'J' else 'area-' + a, f[1]) for a, f in FIELDS.items()] + [('videos', 'Videos'), ('books', 'Books'), ('more', 'Reference')]
tabs += ['<a href="#%s" data-v="%s">%s</a>' % (k, k, html.escape(l)) for k, l in TABS]
tabs.append('</nav>')
src = src.replace('</header>', '', 1).replace('<div id="hero"', '</header>\n' + ''.join(tabs) + '\n<div id="hero"', 1)

# module page head/foot holders
src = re.sub(r'(<section id="topics" class="wrap">\s*<h2 class="sec-h">.*?</h2>\s*<p class="sec-sub">.*?</p>)', r'\1\n<div id="dhead" class="dhead"></div>', src, count=1, flags=re.S)
i = src.index('<section id="reading"'); j = src.rindex('</section>', 0, i)
src = src[:j] + '<div id="dfoot"></div>\n' + src[j:]

def _ic(d): return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg>' % d
BBAR = ('<nav id="bbar" aria-label="Main sections">'
 + ''.join('<a href="#%s" data-v="%s">%s%s</a>' % (k, k, _ic(d), l) for k, l, d in [
  ('home', 'Home', 'M4 11l8-7 8 7v9h-5v-6H9v6H4z'), ('learn', 'Learn', 'M12 6c-2-2-5-2-8-2v14c3 0 6 0 8 2 2-2 5-2 8-2V4c-3 0-6 0-8 2zM12 6v14'),
  ('area-J', 'Bangladesh', 'M3 9l9-5 9 5zM5 9v8M10 9v8M14 9v8M19 9v8M3 20h18'), ('videos', 'Videos', 'M3 5h18v14H3zM10 9l5 3-5 3z')])
 + '<button class="browse-btn" type="button">' + _ic('M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13zM15.5 15.5L21 21') + 'Search</button></nav>')
# new views + browse menu
src = src.replace('<footer ', '<section id="areapage" class="wrap" style="display:none"></section>\n<section id="gpage" class="wrap" style="display:none"></section>\n'
 '<section id="homebox" class="wrap" style="display:none"></section>\n<section id="videos" class="wrap" style="display:none"></section>\n<section id="progress" class="wrap" style="display:none"></section>\n<section id="more" class="wrap" style="display:none"></section>\n'
 '<div id="browse" role="dialog" aria-label="Search and browse"></div>\n' + BBAR + '\n<footer ', 1)

# the old router scrolled to modules; the new one shows them as pages
src = re.sub(r'function openHash\(\)\{.*?\n', 'function openHash(){}\n', src, count=1)

css = '''<style>
body{padding-left:env(safe-area-inset-left);padding-right:env(safe-area-inset-right)}
.topbar{padding-top:max(10px,env(safe-area-inset-top))!important}
.hbtn{background:transparent;border:1px solid rgba(255,255,255,.5);color:#fff;border-radius:6px;padding:6px 10px;font-size:14px;cursor:pointer;min-height:36px}
.tabs{position:sticky;top:0;z-index:50;display:flex;gap:4px;align-items:center;overflow-x:auto;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch;scrollbar-width:none;
 background:var(--surface);border-bottom:1px solid var(--line);padding:6px 10px;padding-top:calc(6px + env(safe-area-inset-top));box-shadow:0 2px 8px rgba(0,0,0,.06)}
.tabs::-webkit-scrollbar,.chips::-webkit-scrollbar{display:none}
.tabs a,.tmenu{flex:none;scroll-snap-align:start;display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border-radius:999px;color:var(--ink);text-decoration:none;font-size:15px;white-space:nowrap}
.tmenu{border:1px solid var(--line);background:var(--surface2);font-size:18px;cursor:pointer;padding:0 13px}
.tabs a.on-tab{background:var(--brand);color:var(--bg);font-weight:600}
.chips{display:flex;gap:8px;overflow-x:auto;padding:2px 0 12px;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch;scrollbar-width:none}
.chips.wrapc{flex-wrap:wrap;overflow:visible}.chips.wrapc .chip{white-space:normal;max-width:100%;padding-block:6px}
.chip{flex:none;scroll-snap-align:start;display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1px solid var(--line);border-radius:999px;background:var(--surface);color:var(--ink);text-decoration:none;font-size:14px;white-space:nowrap}
.chip .lab{margin-left:6px;font-size:11px;padding:1px 6px;border-radius:999px;background:var(--surface2);color:var(--muted)}.chip.cur .lab{background:rgba(255,255,255,.25);color:#fff}.chip.cur{background:var(--accent);border-color:var(--accent);color:var(--surface);font-weight:600}
.crumb{font-size:14px;color:var(--muted);margin:0 0 8px}.crumb a{color:var(--accent);text-decoration:none}
.dhead{margin-bottom:6px}
.icards{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,280px),1fr));gap:12px;margin-top:6px}
.icard{display:flex;flex-direction:column;gap:6px;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:16px;text-decoration:none;color:var(--ink)}
.icard:hover{border-color:var(--accent)}.icard h3{margin:0;font-size:18px;color:var(--brand)}.icard p{margin:0;color:var(--muted);font-size:14px;flex:1}
.icard .ty{font-size:12px;font-weight:700;color:var(--gold);text-transform:uppercase;letter-spacing:.5px}.icard .go{font-size:14px;color:var(--accent);font-weight:600}
.xcat{font-size:12px;font-weight:700;color:var(--gold);text-transform:uppercase;letter-spacing:.6px;margin:10px 0 4px}
#gpage h4,.vbox h4{font-family:var(--serif);color:var(--brand);font-size:18px;margin:18px 0 8px}
.vbox{margin:10px 0 16px}.vframe{position:relative;aspect-ratio:16/9;max-width:820px;border-radius:12px;overflow:hidden;background:#0d1117}
.vframe iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vplay{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:16px;text-align:center;color:#fff;text-decoration:none;background:linear-gradient(135deg,#1f3a5f,#0f7c74)}
.pbtn{width:64px;height:64px;border-radius:50%;background:#d93025;display:flex;align-items:center;justify-content:center;font-size:26px;padding-left:5px;box-shadow:0 4px 14px rgba(0,0,0,.3)}
.vt{font-weight:600;font-size:17px;max-width:520px}.vs{font-size:13px;opacity:.85}
.vmeta{font-size:14px;color:var(--muted);margin:8px 0 0;max-width:820px}
.xl-links{columns:2 220px;padding-left:18px}.xl-links li{margin:6px 0}.mmbox{margin:10px 0}.mm{max-width:600px}
.pager{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:28px 0 8px}
.pager a{display:block;padding:14px;border:1px solid var(--line);border-radius:12px;background:var(--surface);text-decoration:none;color:var(--ink);font-weight:600;min-height:64px}
.pager small{display:block;color:var(--muted);font-weight:400;margin-bottom:2px}.pager .nx{text-align:right}
body.pm #topics>.sec-h,body.pm #topics>.sec-sub{display:none}
body.pm .topic>summary{cursor:default}
.cat h3 a.alink{color:inherit;text-decoration:none}.aopen{display:inline-flex;align-items:center;min-height:44px;margin-top:8px;font-weight:600;text-decoration:none}
#browse{position:fixed;inset:0;z-index:100;background:var(--bg);overflow:auto;-webkit-overflow-scrolling:touch;display:none;
 padding:calc(10px + env(safe-area-inset-top)) max(16px,env(safe-area-inset-right)) calc(28px + env(safe-area-inset-bottom)) max(16px,env(safe-area-inset-left))}
#browse.open{display:block}
.bhead{display:flex;justify-content:space-between;align-items:center;min-height:48px;font-size:19px;font-family:var(--serif);color:var(--brand)}
.bhead button{min-width:44px;min-height:44px;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--ink);font-size:18px;cursor:pointer}
#bq{width:100%;padding:12px 14px;font-size:16px;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--ink);margin:6px 0 10px}
#browse details{border-bottom:1px solid var(--line)}#browse summary{min-height:52px;display:flex;align-items:center;justify-content:space-between;font-size:17px;font-weight:600;cursor:pointer}
#browse summary span{font-size:13px;color:var(--muted);font-weight:400}
#browse ul{list-style:none;margin:0 0 10px;padding:0}#browse li a{display:block;padding:11px 6px;text-decoration:none;color:var(--ink);border-radius:8px}
#browse li a:hover{background:var(--surface2)}#browse em{font-size:12px;color:var(--accent);font-style:normal;margin-left:6px}
.bmore{margin-top:14px!important}
.g2{grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr))!important}
@media(max-width:600px){h1{font-size:28px!important}.sec-h{font-size:24px}.topic summary h3{font-size:19px}
 .xl-links{columns:1}.pager{grid-template-columns:1fr}.pager .nx{text-align:left}
 .lab input[type=range]{width:100%;height:32px}#hero{padding-top:20px!important}}
.modes{display:flex;gap:4px;padding:4px;background:var(--surface2);border-radius:12px;margin:8px 0 14px;max-width:620px}
.modes button{flex:1;min-height:44px;border:0;border-radius:9px;background:transparent;color:var(--ink);font-size:15px;cursor:pointer;line-height:1.2;padding:4px 6px}
.modes button[aria-selected=true]{background:var(--surface);color:var(--brand);font-weight:700;box-shadow:0 1px 4px rgba(0,0,0,.12)}
.mmz{position:relative;border:1px solid var(--line);border-radius:12px;background:var(--surface);overflow:hidden}
.mmsvg{display:block;width:100%;height:min(68vh,560px);touch-action:none;user-select:none;-webkit-user-select:none}
.mmbar{position:absolute;top:8px;right:8px;display:flex;gap:4px;flex-wrap:wrap;justify-content:flex-end;z-index:2}
.mmbar button{min-width:44px;min-height:40px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink);font-size:14px;cursor:pointer;padding:0 10px}
.wh{font-family:var(--serif);color:var(--brand);font-size:22px;margin:26px 0 6px}
.credit{font-size:13px;color:var(--muted);background:var(--surface2);border-radius:8px;padding:8px 12px}
.wsec{border-bottom:1px solid var(--line);padding:4px 0}.wsec>summary{min-height:48px;display:flex;align-items:center;font-family:var(--serif);font-size:18px;color:var(--brand);cursor:pointer}
.wsec p,.wsub p{max-width:760px}.wsub{margin-left:4px;padding-left:12px;border-left:3px solid var(--surface2)}.wsub h5{font-size:15px;margin:12px 0 4px;color:var(--ink)}
.bigbtn{min-height:48px;padding:0 18px;border:0;border-radius:10px;background:var(--accent);color:#fff;font-size:16px;font-weight:600;cursor:pointer}
body.pm .topic>summary h3,body.pm .topic>summary .cat{display:none}
.xfig{max-width:620px}
@media(max-width:600px){.modes button{font-size:13px}}
.lrow{margin:4px 0 6px}.lrow .rl{display:block;font-size:12px;font-weight:700;letter-spacing:.4px;color:var(--muted);text-transform:uppercase;margin:6px 2px 2px}
.lrow.l2 .chip:not(.cur){background:var(--surface)}
.lrow.l3 .chips{border-bottom:1px solid var(--line);gap:2px;padding-bottom:0}.lrow.l3 .chip{border:0;border-radius:0;border-bottom:3px solid transparent;background:transparent;min-height:44px}
.lrow.l3 .chip.cur{background:transparent;color:var(--accent);border-bottom-color:var(--accent)}.lrow.l3 .chip.cur .lab{background:var(--surface2);color:var(--muted)}
.lrow.l4 .chip{min-height:38px;font-size:13px;background:var(--surface2);border-color:transparent}.lrow.l4 .chip.cur{background:var(--brand);color:var(--bg)}
.lead{font-size:17px;color:var(--muted);max-width:760px}.comp li{margin:6px 0}.comps .icard h3{font-size:17px}
.wiki-intro{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:4px 16px 8px;margin:10px 0}
a.bigbtn{display:inline-flex;align-items:center;text-decoration:none}
.brand .ef{display:block;white-space:nowrap}.brand .kh{display:block;font-size:12px;font-weight:400;letter-spacing:.3px;color:#cfe0f2;margin-top:2px;text-wrap:balance}@media(max-width:600px){.brand strong{font-size:26px!important;line-height:1.1}.brand svg{width:48px!important;height:48px!important}}
.lrow .chips{flex-wrap:nowrap;margin:0}.hbtn,#themeBtn{min-height:44px;font-size:14px!important;padding:6px 12px!important}
.lvbtn{min-height:40px}.tb input[type=number]{min-height:40px}.bm{min-height:36px}
.drawer{border:1px solid var(--line);border-radius:10px;background:var(--surface);margin:10px 0 16px;padding:0 12px}.drawer summary{min-height:44px;display:flex;align-items:center;gap:8px;cursor:pointer;font-size:15px}.drawer summary::before{content:"+";font-weight:700;color:var(--accent);width:1em}.drawer[open] summary::before{content:"−"}.drawer summary span{color:var(--muted);font-size:13px}.drawer .chips{flex-wrap:wrap}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:12px}.tiles a{display:block;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:16px;text-decoration:none;color:var(--ink)}.tiles a:hover,.vgo:hover{border-color:var(--accent)}.tiles b{display:block;font:700 19px/1.3 var(--serif);color:var(--brand);margin-bottom:4px}.tiles span{color:var(--muted);font-size:15px}
.cont{display:block;background:var(--brand);color:var(--bg);border-radius:12px;padding:14px 16px;margin-bottom:12px;text-decoration:none}.cont span{display:block;font-size:14px}.cont b{font:700 19px/1.3 var(--serif)}
#homebox{padding-top:4px!important}#progress h3,#more h3{font-size:21px;color:var(--brand);margin:28px 0 8px}
.ptiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:12px}.ptiles div:not(.pbar){background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:16px}.ptiles b{display:block;font:700 28px/1.2 var(--serif);color:var(--brand)}
.pbar{height:8px;border-radius:4px;background:var(--surface2);overflow:hidden;margin-top:8px;flex:1 0 100%}.pbar i{display:block;height:100%;background:var(--accent)}
.plist{list-style:none;margin:0;padding:0}.plist li{display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 12px;align-items:center;border-bottom:1px solid var(--line);padding:8px 0;min-height:44px}.plist span{color:var(--muted);font-size:14px}.plist a{padding:6px 0}.plist.two{columns:2 280px}.plist.two li{break-inside:avoid}
.quiz fieldset{border:1px solid var(--line);border-radius:12px;background:var(--surface);margin:0 0 14px;padding:14px 16px;max-width:760px}.quiz legend{font-weight:700;font-size:17px;padding:0;float:left;width:100%;margin-bottom:8px}.quiz legend+label{clear:both}.quiz label{display:flex;gap:10px;align-items:center;min-height:44px;padding:6px 10px;border:1px solid var(--line);border-radius:8px;margin:6px 0;cursor:pointer}.quiz input{width:20px;height:20px;flex:none;accent-color:var(--accent)}.quiz .right{border:2px solid var(--c3)}.quiz .wrong{border:2px solid var(--red)}.quiz .why{margin:10px 0 0;font-size:15px}.qend{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;max-width:760px}.bigbtn{color:var(--surface)!important}
.endbox{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0 0}.readbtn{min-height:48px;padding:0 18px;border:1px solid var(--accent);border-radius:10px;background:transparent;color:var(--accent);font-size:16px;font-weight:600;cursor:pointer}.readbtn:disabled{border-color:var(--line);color:var(--muted);cursor:default}
.vfilt{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}.vfilt label{font-size:14px;color:var(--muted)}.vfilt .wide{grid-column:span 2}.vfilt input,.vfilt select{display:block;width:100%;min-height:44px;font-size:16px;padding:8px 10px;margin-top:4px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink)}
.vgrid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:12px}.vgrid li{display:flex;flex-direction:column;min-width:0}.vgo{flex:1;display:flex;flex-direction:column;gap:4px;width:100%;text-align:left;font:15px/1.5 var(--sans);background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:14px 16px;color:var(--ink);text-decoration:none;cursor:pointer}.vgo b{font-size:16px;line-height:1.35}.vgo .vm{color:var(--muted);font-size:14px}.vgo em{font-style:normal;font-weight:600;color:var(--accent);margin-top:auto;padding-top:6px}.vtags{display:flex;flex-wrap:wrap;gap:0 14px}.vtags a{font-size:14px;padding:8px 0}.vstage{margin:0 0 16px}
.sres h4,#qres h4{font-size:15px;color:var(--muted);margin:14px 0 2px;font-family:var(--sans)}.sres ul,#qres ul{list-style:none;margin:0;padding:0}.sres a,#qres a{display:block;padding:9px 6px!important;color:var(--ink);text-decoration:none;font-weight:600}.sres a span,#qres a span{display:block;font-weight:400;font-size:14px;color:var(--muted)!important}
.steps li{margin:4px 0}#bbar{display:none}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
@media(max-width:700px){#tabs,.topbar .browse-btn{display:none}body{padding-bottom:calc(64px + env(safe-area-inset-bottom))}.topbar{flex-wrap:nowrap!important}#themeBtn{line-height:1.2}.wrap{padding-top:18px}
 #bbar{position:fixed;inset:auto 0 0 0;z-index:60;display:grid;grid-template-columns:repeat(5,1fr);background:var(--surface);border-top:1px solid var(--line);padding-bottom:env(safe-area-inset-bottom)}#bbar a,#bbar button{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;min-height:60px;border:0;background:none;color:var(--muted);font:13px var(--sans);text-decoration:none;cursor:pointer}#bbar svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linejoin:round;stroke-linecap:round}#bbar .on-tab{color:var(--accent);font-weight:700}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>
'''
src = src.replace('</head>', css + open(os.path.join(D, 'extra-styles.html'), encoding='utf-8').read() + '</head>', 1)
