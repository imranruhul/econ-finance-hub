"""Build index.html from base.html + guides.py + guides.js + icons. Run: python3 -I build.py (from this folder path given as argv[1])."""
import json, re, sys, base64, html, os
D = sys.argv[1] if len(sys.argv) > 1 else '.'
sys.path.insert(0, D)
from guides import G
from videos import video_json
from quizzes import QUIZ
src = open(os.path.join(D, 'base.html'), encoding='utf-8').read()
# self-check: a bad quiz or video entry stops the build
for k, qs in QUIZ.items():
    for q in qs: assert len(q) == 4 and 0 <= q[2] < len(q[1]) == len(set(q[1])), (k, q[0])
VJ = json.load(open(os.path.join(D, '..', 'videos.json'), encoding='utf-8'))
assert len({v['id'] for v in VJ}) == len(VJ), 'duplicate video'
for v in VJ: assert re.fullmatch(r'[\w-]{11}', v['id']) and re.fullmatch(r'(\d+:)?\d+:\d\d', v['duration']) and v['level'] in ('Beginner', 'Intermediate', 'Advanced'), v

MOD = {
 'A': [('t-ppf','Scarcity, choice & opportunity cost'),('t-sd','Supply, demand & equilibrium'),('t-el','Elasticity'),('t-ext','Market failure & externalities')],
 'B': [('t-gini','Inequality (development)'),('t-ext','Externalities (environmental)'),('t-pt','Behavioural economics')],
 'C': [('t-gdp','National income accounting'),('t-cpi','Inflation & CPI'),('t-adas','AD–AS model'),('t-islm','IS–LM model'),('t-fis','Fiscal policy & multipliers'),('t-mm','Money supply & banking'),('t-debt','Public debt sustainability'),('t-solow','Growth (Solow)')],
 'D': [('t-port','Risk, return & portfolios'),('t-bond','Bonds & yield curves')],
 'E': [('t-schools','All schools: comparison table')],
 'F': [('t-did','Difference-in-differences')],
 'G': [('t-gdp','GDP growth'),('t-cpi','Inflation & CPI'),('t-debt','Fiscal balance & debt'),('t-gini','Inequality')],
 'H': [],
 'I': [('t-ca','Comparative advantage')],
}
AREA = {
 'A': ('A. Foundations of Economics','Core concepts every learner needs first.'),
 'B': ('B. Fields & Branches','The major fields of economics, each with its scope, key ideas and classic readings.'),
 'C': ('C. Macroeconomic Analysis','Measuring and managing the whole economy.'),
 'D': ('D. Finance & Financial Economics','Markets, instruments, risk and institutions.'),
 'E': ('E. Schools of Thought','How economic ideas evolved and where they disagree.'),
 'F': ('F. Quantitative Methods','Mathematics, econometrics and causal inference.'),
 'G': ('G. Indicators & Data','How headline numbers are built and read.'),
 'H': ('H. Bangladesh Economy','Bangladesh-specific study guides, with official sources.'),
 'I': ('I. International & Global','Trade, capital flows and the global system.'),
}
SHORT = {'A':'Foundations','B':'Fields & Branches','C':'Macroeconomics','D':'Finance','E':'Schools of Thought','F':'Quantitative Methods','G':'Indicators & Data','H':'Bangladesh','I':'International'}
exec(open(os.path.join(D, 'ministry.py'), encoding='utf-8').read())
cards = []
for a in 'ABCDEFGHIJ':
    t, d = AREA[a]
    li = ''.join('<li class="on"><a href="#%s">%s</a></li>' % (i, html.escape(l)) for i, l in MOD[a])
    li += ''.join('<li><a class="xg" href="#x-%s" data-x="%s">%s</a></li>' % (g['k'], g['k'], html.escape(g['t'].replace('Bangladesh: ', ''))) for g in G if g['a'] == a)
    cards.append('<div class="cat"><h3><a class="alink" href="#area-%s">%s</a></h3><p>%s</p><ul>%s</ul><a class="aopen" href="#area-%s">Open %s →</a></div>' % (a, html.escape(t), html.escape(d), li, a, html.escape(SHORT[a])))
learn = ('<section id="learn" class="wrap">\n<h2 class="sec-h">Subject areas</h2>\n'
 '<p class="sec-sub">Pick a subject area to see its topics, or tap any topic to open its own page. Every topic page has a video lesson, a mind map and links to go deeper. '
 'Green topics are full modules with three levels, an interactive lab, worked examples and quizzes.</p>\n'
 '<div class="cats">' + ''.join(cards) + '</div>\n<p class="legend">Green = full module. Other items = study guide (%d in total).</p>\n</section>' % len(G))
src = re.sub(r'<section id="learn" class="wrap">.*?</section>', lambda m: learn, src, count=1, flags=re.S)
src = src.replace('.cat li a{color:var(--accent);font-weight:600;text-decoration:none}',
 '.cat li a{color:var(--ink);text-decoration:none}.cat li a.xg:hover{color:var(--accent);text-decoration:underline}.cat li.on a{color:var(--accent);font-weight:600}.cat li{cursor:pointer}')

# header logo + name
logo = open(os.path.join(D, 'logo-mark.svg'), encoding='utf-8').read().replace('<svg ', '<svg aria-hidden="true" style="width:34px;height:34px;flex:none" ', 1)
src = src.replace('<strong style="font-family:var(--serif);font-size:17px;letter-spacing:.3px">Econ<span style="color:#e0b25a"> &amp; </span>Finance Knowledge Hub</strong>',
 '<a href="#" class="brand" style="display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none">' + logo + '<strong style="font-family:var(--serif);font-size:22px;line-height:1.1;letter-spacing:.3px"><span class="ef">Eco<span style="color:#e0b25a">fin</span>hub</span> <span class="kh">Economics and Finance Knowledge Hub</span></strong></a>')

# icons, manifest and app meta
def b64(p): return base64.b64encode(open(os.path.join(D, p), 'rb').read()).decode()
head = ('<link rel="icon" type="image/png" sizes="64x64" href="data:image/png;base64,%s">\n'
 '<link rel="apple-touch-icon" sizes="180x180" href="data:image/png;base64,%s">\n'
 '<link rel="manifest" href="manifest.webmanifest">\n'
 '<meta name="theme-color" content="#1f3a5f">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
 '<meta name="mobile-web-app-capable" content="yes">\n'
 '<meta name="apple-mobile-web-app-title" content="Ecofinhub">\n<meta name="application-name" content="Ecofinhub">\n'
 '<meta name="description" content="Economics and finance from foundations to advanced theory: modules, interactive models, study guides, mind maps, glossary and library.">\n') % (b64('icon-64.png'), b64('icon-180.png'))
src = src.replace('<title>', head + '<title>', 1)

# stats
src = src.replace('>3</div><div style="color:var(--muted);font-size:14px">levels in every module',
 '>%d</div><div style="color:var(--muted);font-size:14px">study guides with mind maps' % len(G))

#DIALOG_REMOVED
# legacy text in guide/roadmap
src = src.replace('<tr><td>1 · Now</td><td>Homepage, taxonomy, 19 modules, 18 labs, glossary, library, paths, reading list, dark mode</td></tr>',
 '<tr><td>1 · Now</td><td>Homepage, taxonomy, 19 full modules, 18 labs, %d study guides with mind maps and figures, glossary, library, paths, reading list, dark mode, app icon</td></tr>' % len(G))
src = src.replace('Bold green = open now. Grey = planned (see the roadmap in the Guide).', '')

# scripts
src = src.replace(""" s+='<circle cx="'+X(d.x)+'" cy="'+Y(d.y)+'" r="5" """, """ s+='<circle cx="'+X(d.x)+'" cy="'+Y(d.y)+'" r="'+(d.r||5)+'" """)
exec(open(os.path.join(D, 'shell.py'), encoding='utf-8').read())
js = 'var GUIDES=' + json.dumps(G, ensure_ascii=False).replace('</', '<\\/') + ';\n' + open(os.path.join(D, 'guides.js'), encoding='utf-8').read()
js += '\nvar NAV=' + jdump(NAV) + ';\nvar VIDS=' + jdump(VIDS) + ';\nvar AOV=' + jdump(AOV) + ';\nvar QUIZ=' + jdump(QUIZ) + ';\n' + open(os.path.join(D, 'detail.js'), encoding='utf-8').read() + '\n' + open(os.path.join(D, 'app.js'), encoding='utf-8').read().replace('var lastArea', open(os.path.join(D, 'plus.js'), encoding='utf-8').read() + '\nvar lastArea', 1)
for f in ('fields.js', 'books.js'):  # both go just before the router
    assert js.count('function route(') == 1
    js = js.replace('function route(', open(os.path.join(D, f), encoding='utf-8').read() + 'function route(', 1)
assert '</script' not in js.lower()
i = src.rfind('openHash();\n})();')
assert i > 0
src = src[:i] + js + '\n' + src[i:]
open(os.path.join(D, 'index.html'), 'w', encoding='utf-8').write(src)
print('built', len(src), 'bytes;', len(G), 'guides')
