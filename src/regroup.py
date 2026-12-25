"""Regroup the live hub (live.html) into 10 field tabs. Writes index.html. Every topic key must land somewhere."""
import re, json, sys
s = open('live.html', encoding='utf-8').read()
def grab(name, nxt):
    m = re.search(r'var %s=(.*?);\n%s' % (name, nxt), s, re.S); return m
mN = re.search(r'var NAV=(.*?);\nvar VIDS=', s, re.S)
NAV = json.loads(mN.group(1).replace('<\\/', '</'))
items = {}
for a, v in NAV.items():
    for it in v['items']: items.setdefault(it['k'], it)
old_keys = set(items)
L = {
 'A': ('A. Foundations & Microeconomics', 'Foundations & Micro', 'Scarcity, markets, prices, firms and behaviour.',
       ['t-ppf','t-sd','t-el','t-ext','intro','posnorm','systems','cpb','mstruct','industrial','t-pt','digital']),
 'B': ('B. Macroeconomics & Growth', 'Macro & Growth', 'Output, prices, jobs, cycles and long-run growth.',
       ['t-gdp','t-cpi','t-adas','t-islm','t-solow','unemp','cycles','forecast','prod','bdst','bdplan']),
 'C': ('C. Public Finance & Fiscal Policy', 'Public Finance', 'Budgets, taxes, spending, debt and fiscal institutions, with the Finance Division\'s work in practice.',
       ['t-fis','t-debt','public','revexp','polecon','inst','sovdm','t-budcycle','t-mtbf','t-frules','t-revpolicy','t-debtmgt','t-pfm','t-soe','bdfis','bdrev','bddebt']),
 'D': ('D. Money, Banking & Monetary Policy', 'Money & Banking', 'Money creation, banks, interest rates and central banking, including Bangladesh Bank.',
       ['t-mm','monetary','cb','banking','irates','islamic','bdmon']),
 'E': ('E. Finance & Financial Markets', 'Finance & Markets', 'Valuation, risk, markets, instruments and financial-sector oversight.',
       ['t-port','t-bond','financial','corpfin','personal','markets','deriv','finreg','t-finsec','incl','green','fintech','devfin']),
 'F': ('F. International Economics & Trade', 'International & Trade', 'Trade, exchange rates, the balance of payments, capital flows and global institutions.',
       ['t-ca','intl','wto','regional','bop','curacc','fxr','fxrate','reserves','intfin','ims','flows','fdi','bdrem','bdtrade','global','imfwb','crises','outlook']),
 'G': ('G. Development, Labour & Welfare', 'Development & Welfare', 'Poverty, inequality, jobs, health, education and how living standards rise.',
       ['dev','welfare','t-gini','hdi','bdpov','bdldc','labour','emp','gender','health','edu','urban','transport','agri','exper']),
 'H': ('H. Environment, Energy & Climate', 'Environment & Climate', 'Pollution, natural resources, energy and the economics of climate change.',
       ['env','resource','energy','climate','bdclim']),
 'I': ('I. Methods, Data & Indicators', 'Methods & Data', 'Mathematics, econometrics, causal inference and how headline indicators are built.',
       ['math','stats','ols','ts','panel','cross','spatial','impact','t-did','iv','rd','psm','ml','io','cba','t-gdp','t-cpi','t-debt','t-gini']),
 'J': ('J. Ideas & History', 'Ideas & History', 'Schools of thought and how economic ideas developed and disagree.',
       ['t-schools','classical','neoclass','keynes','newk','monetarism','austrian','marxian','postk','newclass','supply','mmt','endog','schump']),
}
AOV = {
'A': [["Economics studies how people, firms and governments choose to use scarce resources, and what follows from those choices. Because time, money, land and skills are limited, every choice has an opportunity cost: the best alternative given up.",
       "Microeconomics looks at individual decisions and markets: how prices form, how sensitive buyers and sellers are to price, how firms decide what to produce under different market structures, when markets fail, and how real people depart from textbook rationality."],
      [["Scarcity and choice","opportunity cost and the production possibility frontier"],["Markets and prices","demand, supply, equilibrium and elasticity"],["Firms","costs, market structure and industrial organisation"],["Market failure","externalities and public goods"],["Behaviour","behavioural economics and prospect theory"]]],
'B': [["Macroeconomics looks at the economy as a whole: total output, employment, prices and growth. It asks why economies grow, why they go through booms and recessions, and what policy can do about it.",
       "GDP measures output, inflation tracks the price level, aggregate demand and supply explain short-run swings, the IS–LM model links goods and money markets, and growth models such as Solow's explain living standards in the long run."],
      [["Measuring the economy","GDP, inflation and unemployment"],["Short-run fluctuations","business cycles, AD–AS and IS–LM"],["Long-run growth","capital, labour, productivity and the Solow model"],["Forecasting","how projections are made and used"],["Bangladesh in practice","the economy's growth story and five-year plans"]]],
'C': [["Public finance studies how governments raise revenue, spend it and borrow, and how those choices affect growth, fairness and stability. Fiscal policy uses the budget to support demand, deliver services and invest.",
       "In practice this means a budget cycle, medium-term frameworks such as the MTBF and MTMPS, fiscal rules, tax policy, debt management, public financial management and oversight of state-owned enterprises. The full modules here follow the Finance Division's own work."],
      [["Fiscal policy","multipliers, stance and fiscal rules"],["Revenue","tax policy and the National Board of Revenue"],["Spending and the budget","budget cycle, MTBF and public financial management"],["Debt","sustainability, sovereign debt and debt management"],["Institutions","political economy, institutions and state-owned enterprises"]]],
'D': [["Money lets people trade, save and plan. Banks create most of it by lending, and central banks steer it by setting interest rates and managing liquidity, with the aim of keeping prices stable and the financial system sound.",
       "This area covers how money is created, how banks work, how interest rates are set and passed on, how central banks such as Bangladesh Bank run monetary policy, and how Islamic banking differs."],
      [["Money creation","the money multiplier and bank lending"],["Banks","how banks work and earn"],["Interest rates","policy rates and the yield curve"],["Central banking","monetary policy and Bangladesh Bank"],["Islamic banking","profit-sharing and sukuk"]]],
'E': [["Finance studies how money is raised, invested and managed over time and under risk: households saving, firms choosing projects, and markets pricing shares, bonds and derivatives.",
       "Three ideas run through the field: money today is worth more than money tomorrow, higher expected return usually comes with higher risk, and prices reflect information. Regulation and oversight keep the system stable and open to more people."],
      [["Valuation","time value of money, bonds and yield"],["Risk and markets","portfolios, markets and derivatives"],["Corporate and personal finance","decisions by firms and households"],["Oversight","financial regulation and financial-sector oversight"],["Inclusion and development","financial inclusion, fintech, green and development finance"]]],
'F': [["International economics studies how countries trade goods, services and capital, and how exchange rates, the balance of payments and global institutions shape those flows.",
       "It explains why countries gain from trade, how the current account and reserves move, how remittances and investment cross borders, and why financial crises spread. For Bangladesh, garments exports and remittances are central."],
      [["Trade","comparative advantage, the WTO and regional deals"],["Balance of payments","current account, reserves and remittances"],["Exchange rates","regimes and markets for foreign currency"],["Capital flows","FDI, portfolio flows and crises"],["Global system","the IMF, World Bank and the world economy"]]],
'G': [["Development economics asks why some countries stay poor and what raises living standards. Labour and welfare economics look at jobs, wages, inequality and how well-being is measured and improved.",
       "Topics include poverty and inequality measures, human development, labour markets, gender, health, education, cities, transport and farming, and the experiments economists use to test what works."],
      [["Poverty and inequality","Gini, Lorenz curves and poverty in Bangladesh"],["Human development","health, education and the HDI"],["Labour","employment, wages and gender"],["Places and sectors","cities, transport and agriculture"],["Evidence","experiments and welfare economics"]]],
'H': [["Environmental economics treats pollution and the use of nature as economic problems: costs that markets ignore unless prices or rules make them count.",
       "It covers externalities and how to price them, how to use exhaustible resources over time, the economics of energy, and the costs and policies of climate change, which matter greatly for a low-lying, climate-exposed country like Bangladesh."],
      [["Pollution","externalities, taxes and permits"],["Natural resources","exhaustible and renewable resources"],["Energy","energy markets and transition"],["Climate","carbon pricing and adaptation"],["Bangladesh in practice","climate risk and finance"]]],
'I': [["Methods are the tools economists use to turn ideas into testable statements and data into evidence: mathematics, statistics and econometrics.",
       "A central challenge is causality, which methods such as difference-in-differences, instrumental variables and regression discontinuity address. Indicators such as GDP, inflation, debt and inequality show how headline numbers are built and read."],
      [["Foundations","mathematics and statistics"],["Regression and data","OLS, time series, panels and spatial data"],["Causal inference","impact evaluation, DiD, IV, RD and matching"],["Applied tools","machine learning, input–output and cost–benefit analysis"],["Indicators","GDP, inflation, debt and inequality measures"]]],
'J': [["Schools of thought are families of economists who share assumptions about how economies work and what policy should do. They disagree mainly about how fast markets adjust, the role of money and expectations, and how much government should do.",
       "Reading them side by side shows why economists can see the same data and recommend different policies, from classical and Keynesian ideas to monetarism, the Austrian and Marxian critiques, and newer work on expectations, innovation and growth."],
      [["Markets first","classical, neoclassical, Austrian, new classical, supply-side"],["Demand and policy","Keynesian, new Keynesian, post-Keynesian, MMT"],["Money","monetarism"],["Growth and change","endogenous growth and creative destruction"],["Critiques","Marxian economics"]]],
}
used = set(k for v in L.values() for k in v[3])
missing = old_keys - used; unknown = used - old_keys
assert not missing and not unknown, (missing, unknown)
BD2 = {k for k in old_keys if k.startswith('bd')} | {'t-budcycle','t-mtbf','t-frules','t-revpolicy','t-debtmgt','t-pfm','t-soe','t-finsec'}
NEW = {}
for a, (t, sh, d, keys) in L.items():
    its = []
    for k in keys:
        it = dict(items[k]); it['bd'] = 1 if k in BD2 else 0; its.append(it)
    NEW[a] = {'t': t, 'd': d, 'short': sh, 'items': its}
def jd(o): return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
s = s[:mN.start(1)] + jd(NEW) + s[mN.end(1):]
mA = re.search(r'var AOV=(.*?);\n', s); s = s[:mA.start(1)] + jd(AOV) + s[mA.end(1):]
s = re.sub(r"var AREAS=\{.*?\};", 'var AREAS=' + json.dumps({a: a + ' · ' + v[1] for a, v in L.items()}, ensure_ascii=False) + ';', s, count=1)
# guides: primary area = first new area that lists them
mG = re.search(r'var GUIDES=(.*?);\n', s)
GU = json.loads(mG.group(1).replace('<\\/', '</'))
prim = {}
for a, v in L.items():
    for k in v[3]: prim.setdefault(k, a)
for g in GU: g['a'] = prim[g['k']]
s = s[:mG.start(1)] + jd(GU) + s[mG.end(1):]
# top tabs and bottom bar
tabs = '<a href="#home" data-v="home">Home</a>' + ''.join('<a href="#area-%s" data-v="area-%s">%s</a>' % (a, a, v[1].replace('&', '&amp;')) for a, v in L.items()) + '<a href="#videos" data-v="videos">Videos</a><a href="#more" data-v="more">Reference</a>'
s, n = re.subn(r'(<nav id="tabs"[^>]*>(?:<button[^>]*>.*?</button>)?).*?(</nav>)', lambda m: m.group(1) + tabs + m.group(2), s, count=1, flags=re.S); assert n
s = s.replace('<a href="#area-J" data-v="area-J">', '<a href="#bangladesh" data-v="bangladesh">', 1)  # bottom bar (svg kept)
i = s.index('<nav id="bbar"'); j = s.index('</nav>', i)
bb = s[i:j].replace('</svg>Ministry</a>', '</svg>Bangladesh</a>'); s = s[:i] + bb + s[j:]
# home tiles
s = s.replace("['#area-J','Ministry of Finance','Budget cycle, MTBF, debt, PFM and more, with a FEEM path'],['#area-H','Bangladesh','The economy, budget, banking, trade and climate']",
              "['#area-C','Public finance','Budget cycle, MTBF, fiscal rules, revenue, debt, PFM and SOEs, with a FEEM path'],['#bangladesh','Bangladesh in practice','Every Bangladesh topic across the ten areas']")
s = s.replace("'Ten subject areas, from foundations to econometrics'", "'Ten fields, from foundations to ideas and history'")
# links: finance areas and Bangladesh sources
s = s.replace("if(a==='D'||a==='G')L.splice(2,0,['Investopedia'", "if(a==='D'||a==='E')L.splice(2,0,['Investopedia'")
s = s.replace("if(a==='H')L.unshift(['Bangladesh Bank, BBS and Finance Divisio", "if(/^Bangladesh/.test(t)||a==='C')L.unshift(['Bangladesh Bank, BBS and Finance Divisio")
s = s.replace("(a==='J'?'<p><a class=\"bigbtn\" href=\"#paths-p0\">Follow the FEEM companion path</a></p>':'')", "(a==='C'?'<p><a class=\"bigbtn\" href=\"#paths-p0\">Follow the FEEM companion path</a></p>':'')")
assert "a==='C'?'<p><a class=\"bigbtn\"" in s
# area page: Bangladesh-only filter on the topic list
old = "'<h4>Choose a topic</h4><div class=\"icards\">'+A.items.map(function(it){"
assert old in s
s = s.replace(old, "'<h4>Choose a topic</h4>'+bdToggle()+'<div class=\"icards\">'+A.items.filter(function(it){return !BDONLY||it.bd}).map(function(it){", 1)
s = s.replace("+esc(it.s)+'</p><span class=\"go\">Open topic →</span></a>'}).join('')+'</div>';\n mmTree($('#areapage .mmwrap')", "+esc(it.s)+'</p>'+(it.bd?'<span class=\"bdtag\">Bangladesh</span>':'')+'<span class=\"go\">Open topic →</span></a>'}).join('')+'</div>';bindBd(function(){renderArea(a)});\n mmTree($('#areapage .mmwrap')", 1)
assert 'bindBd(function(){renderArea(a)})' in s
# topic page: "Bangladesh in practice" block in place of the old Bangladesh context
old = "(g&&g.b?'<h4>Bangladesh context</h4><p>'+esc(g.b)+'</p>':'')"
assert s.count(old) == 1
s = s.replace(old, "bdBlock(k,a)", 1)
s = s.replace("if(g.b)c.push({t:'Bangladesh context'", "if(g.b)c.push({t:'Bangladesh in practice'", 1)
# route for the Bangladesh view
s = s.replace(" else if(h==='more'){renderMore();showOnly([h]);setTab(h)}", " else if(h==='more'){renderMore();showOnly([h]);setTab(h)}\n else if(h==='bangladesh'){renderBd();showOnly(['areapage']);setTab(h)}", 1)
assert "h==='bangladesh'" in s
js = r'''
/* ---------- Bangladesh in practice: section on each topic, filter on area pages, and an all-Bangladesh view ---------- */
var BDONLY=false;try{BDONLY=localStorage.getItem('hubBdOnly')==='1'}catch(e){}
function bdToggle(){return '<p class="bdf"><button type="button" class="bdbtn" aria-pressed="'+BDONLY+'">'+(BDONLY?'Showing Bangladesh topics only · show all':'Show only Bangladesh topics')+'</button></p>'}
function bindBd(re){var b=$('.bdbtn');if(b)b.onclick=function(){BDONLY=!BDONLY;try{localStorage.setItem('hubBdOnly',BDONLY?'1':'0')}catch(e){}re()}}
function bdItems(a){return NAV[a].items.filter(function(it){return it.bd})}
function bdBlock(k,a){var g=GD[k],txt=g&&g.b?g.b:'';if(!txt&&k.indexOf('t-')===0){var d=sect(k);if(d){var li=$$('.tb li',d).filter(function(l){var b=$('b',l);return b&&/Bangladesh/.test(b.textContent)})[0];if(li)txt=li.textContent.replace(/^Bangladesh:\s*/,'')}}
 var rel=bdItems(a).filter(function(it){return it.k!==k});if(!txt&&!rel.length)return '';
 return '<div class="bdbox"><h4>Bangladesh in practice</h4>'+(txt?'<p>'+esc(txt)+'</p>':'')+(rel.length?'<p class="note">Bangladesh topics in '+esc(NAV[a].short)+':</p><div class="chips wrapc">'+rel.map(function(it){return chipHTML(it,false)}).join('')+'</div>':'')+'</div>'}
function renderBd(){lastArea=null;var h=crumb([['#home','Home'],['','Bangladesh in practice']])+'<h2 class="sec-h">Bangladesh in practice</h2><p class="lead">Every Bangladesh-specific topic and Finance Division module, grouped by field. Each other topic page also has its own "Bangladesh in practice" section.</p>';
 Object.keys(NAV).forEach(function(a){var L=bdItems(a);if(!L.length)return;h+='<h4><a href="#area-'+a+'">'+esc(NAV[a].t)+'</a></h4><div class="icards">'+L.map(function(it){return '<a class="icard" href="'+itemHref(it)+'"><span class="ty">'+(it.m?'Full module · lab':'Study guide')+'</span><h3>'+esc(it.t)+'</h3><p>'+esc(it.s)+'</p></a>'}).join('')+'</div>'});
 sect('areapage').innerHTML=h}
/* the Learn page lists the ten fields */
(function(){var c=$('#learn .cats');if(!c)return;c.innerHTML=Object.keys(NAV).map(function(a){var A=NAV[a];return '<div class="cat"><h3><a class="alink" href="#area-'+a+'">'+esc(A.t)+'</a></h3><p>'+esc(A.d)+'</p><ul>'+A.items.map(function(it){return '<li'+(it.m?' class="on"':'')+'><a href="'+itemHref(it)+'">'+esc(it.t)+'</a></li>'}).join('')+'</ul><a class="aopen" href="#area-'+a+'">Open '+esc(A.short)+' →</a></div>'}).join('')})();
'''
k = s.index('function route(')
s = s[:k] + js + s[k:]
css = '<style>.bdbox{border-left:4px solid #2e8b57;background:var(--surface);border-radius:0 12px 12px 0;padding:6px 14px 10px;margin:14px 0}.bdtag{align-self:flex-start;font-size:11px;font-weight:700;color:#fff;background:#2e8b57;border-radius:999px;padding:2px 8px}.bdbtn{min-height:44px;padding:0 16px;border:1px solid #2e8b57;border-radius:999px;background:var(--surface);color:var(--ink);font-size:15px;cursor:pointer}.bdbtn[aria-pressed=true]{background:#2e8b57;color:#fff}</style>\n'
s = s.replace('</head>', css + '</head>', 1)
open('index.html', 'w', encoding='utf-8').write(s)
print('ok', len(old_keys), 'topics; cross-listed:', sum(len(v[3]) for v in L.values()) - len(old_keys))
