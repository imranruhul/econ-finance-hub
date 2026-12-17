"""Build index.html from base.html + guides.py + guides.js + icons. Run: python3 -I build.py (from this folder path given as argv[1])."""
import json, re, sys, base64, html, os
D = sys.argv[1] if len(sys.argv) > 1 else '.'
sys.path.insert(0, D)
from guides import G
src = open(os.path.join(D, 'base.html'), encoding='utf-8').read()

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
cards = []
for a in 'ABCDEFGHI':
    t, d = AREA[a]
    li = ''.join('<li class="on"><a href="#%s">%s</a></li>' % (i, html.escape(l)) for i, l in MOD[a])
    li += ''.join('<li><a class="xg" href="#x-%s" data-x="%s">%s</a></li>' % (g['k'], g['k'], html.escape(g['t'].replace('Bangladesh: ', ''))) for g in G if g['a'] == a)
    cards.append('<div class="cat"><h3>%s</h3><p>%s</p><ul>%s</ul></div>' % (html.escape(t), html.escape(d), li))
learn = ('<section id="learn" class="wrap">\n<h2 class="sec-h">Subject areas</h2>\n'
 '<p class="sec-sub">Every item opens. Green items are full modules with levels, an interactive lab, worked examples and quizzes. '
 'The others open a study guide with an overview, mind map, figure where useful, Bangladesh context, foundational reading and links to credible learning platforms.</p>\n'
 '<div class="cats">' + ''.join(cards) + '</div>\n<p class="legend">Green = full module. Other items = study guide (%d in total).</p>\n</section>' % len(G))
src = re.sub(r'<section id="learn" class="wrap">.*?</section>', lambda m: learn, src, count=1, flags=re.S)
src = src.replace('.cat li a{color:var(--accent);font-weight:600;text-decoration:none}',
 '.cat li a{color:var(--ink);text-decoration:none}.cat li a.xg:hover{color:var(--accent);text-decoration:underline}.cat li.on a{color:var(--accent);font-weight:600}.cat li{cursor:pointer}')

# header logo + name
logo = open(os.path.join(D, 'logo-mark.svg'), encoding='utf-8').read().replace('<svg ', '<svg aria-hidden="true" style="width:34px;height:34px;flex:none" ', 1)
src = src.replace('<strong style="font-family:var(--serif);font-size:17px;letter-spacing:.3px">Econ<span style="color:#e0b25a"> &amp; </span>Finance Knowledge Hub</strong>',
 '<a href="#" style="display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none">' + logo + '<strong style="font-family:var(--serif);font-size:17px;letter-spacing:.3px">Economics<span style="color:#e0b25a"> &amp; </span>Finance Knowledge Hub</strong></a>')

# icons, manifest and app meta
def b64(p): return base64.b64encode(open(os.path.join(D, p), 'rb').read()).decode()
head = ('<link rel="icon" type="image/png" sizes="64x64" href="data:image/png;base64,%s">\n'
 '<link rel="apple-touch-icon" sizes="180x180" href="data:image/png;base64,%s">\n'
 '<link rel="manifest" href="manifest.webmanifest">\n'
 '<meta name="theme-color" content="#1f3a5f">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
 '<meta name="mobile-web-app-capable" content="yes">\n'
 '<meta name="apple-mobile-web-app-title" content="Econ Hub">\n<meta name="application-name" content="Economics & Finance Knowledge Hub">\n'
 '<meta name="description" content="Economics and finance from foundations to advanced theory: modules, interactive models, study guides, mind maps, glossary and library.">\n') % (b64('icon-64.png'), b64('icon-180.png'))
src = src.replace('<title>', head + '<title>', 1)

# stats
src = src.replace('>3</div><div style="color:var(--muted);font-size:14px">levels in every module',
 '>%d</div><div style="color:var(--muted);font-size:14px">study guides with mind maps' % len(G))

# dialog + css before footer
dlg = ('<style>\n#xd{width:min(980px,94vw);max-height:90vh;border:1px solid var(--line);border-radius:12px;padding:0;background:var(--surface);color:var(--ink)}\n'
 '#xd::backdrop{background:rgba(10,15,25,.55)}#xbody{padding:18px 20px 24px;max-height:90vh;overflow:auto;position:relative}\n'
 '#xbody h2{font-family:var(--serif);color:var(--brand);margin:0 0 8px;font-size:26px}#xbody h4{font-family:var(--serif);color:var(--brand);font-size:17px;margin:16px 0 6px}\n'
 '.xcat{font-size:12px;font-weight:700;color:var(--gold);text-transform:uppercase;letter-spacing:.6px;margin:0 0 4px}\n'
 '.xclose{position:sticky;float:right;top:0;border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:8px;font-size:18px;padding:2px 10px;cursor:pointer}\n'
 '.xl-links{columns:2 220px;padding-left:18px}.xl-links li{margin:3px 0}.mmbox{margin:10px 0}.mm{max-width:600px}\n'
 '</style>\n<dialog id="xd" aria-label="Study guide"><div id="xbody"></div></dialog>\n')
src = src.replace('<footer ', dlg + '<footer ', 1)

# legacy text in guide/roadmap
src = src.replace('<tr><td>1 · Now</td><td>Homepage, taxonomy, 19 modules, 18 labs, glossary, library, paths, reading list, dark mode</td></tr>',
 '<tr><td>1 · Now</td><td>Homepage, taxonomy, 19 full modules, 18 labs, %d study guides with mind maps and figures, glossary, library, paths, reading list, dark mode, app icon</td></tr>' % len(G))
src = src.replace('Bold green = open now. Grey = planned (see the roadmap in the Guide).', '')

# scripts
src = src.replace(""" s+='<circle cx="'+X(d.x)+'" cy="'+Y(d.y)+'" r="5" """, """ s+='<circle cx="'+X(d.x)+'" cy="'+Y(d.y)+'" r="'+(d.r||5)+'" """)
js = 'var GUIDES=' + json.dumps(G, ensure_ascii=False).replace('</', '<\\/') + ';\n' + open(os.path.join(D, 'guides.js'), encoding='utf-8').read()
assert '</script' not in js.lower()
i = src.rfind('openHash();\n})();')
assert i > 0
src = src[:i] + js + '\n' + src[i:]
open(os.path.join(D, 'index.html'), 'w', encoding='utf-8').write(src)
print('built', len(src), 'bytes;', len(G), 'guides')
