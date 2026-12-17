"""Turn saved Wikipedia structured-contents results (wiki/b*.json) into notes.json for the hub.
Text is from Wikipedia, CC BY-SA 4.0; the page credits it and links each article."""
import json, glob, re, os, sys
D = sys.argv[1]
W = os.path.join(D, 'wiki')
titles = [l.strip().split('|') for l in open(os.path.join(W, 'titles.txt'), encoding='utf-8') if l.strip()]
alias = {'Production–possibility frontier': 'Production-possibility frontier', 'Normative economics': 'Positive and normative economics',
         'Economics of education': 'Education economics', 'Economics of climate change mitigation': 'Carbon price',
         'Modern monetary theory': 'Modern Monetary Theory', 'Instrumental variables estimation': 'Instrumental variables',
         'Labour force': 'Employment', 'Planning Commission (Bangladesh)': 'Bangladesh Planning Commission',
         'International monetary systems': 'Bretton Woods system', 'World Economic Outlook': 'World economy'}
art = {}
for f in sorted(glob.glob(os.path.join(W, 'b*.json'))):
    for r in json.load(open(f, encoding='utf-8'))['data']['alexandria']:
        if r.get('data'):
            a = r['data'][0]; art[a['name']] = a
SKIP = re.compile(r'^(See also|References|Notes|Further reading|External links|Bibliography|Sources|Citations|Footnotes|Notes and references|Literature)$', re.I)
def clean(t):
    t = re.sub(r'\\(textstyle|displaystyle|mathrm|operatorname|text)\b', '', t or '')
    t = re.sub(r'\s+', ' ', t).strip()
    return t
def cut(t, n): return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + '…'
def first_sentence(t, n=130):
    m = re.match(r'(.+?[.!?])(\s|$)', t)
    return cut(m.group(1) if m else t, n)
def part(sec, depth, budget):
    out = {'h': clean(sec.get('name', '')), 'p': [], 'l': [], 's': []}
    for p in sec.get('has_parts', []) or []:
        ty = p.get('type')
        if ty == 'paragraph' and budget[0] > 0:
            v = clean(p.get('value'))
            if len(v) > 40:
                v = cut(v, 900); out['p'].append(v); budget[0] -= len(v)
        elif ty == 'list' and budget[0] > 0:
            items = [cut(clean(i.get('value')), 220) for i in p.get('has_parts', []) if i.get('value')][:8]
            out['l'] += items; budget[0] -= sum(len(i) for i in items)
        elif ty == 'section' and depth < 3 and not SKIP.match(p.get('name', '')):
            out['s'].append(part(p, depth + 1, budget))
    return out
def images(o, acc):
    if isinstance(o, dict):
        if o.get('type') == 'image':
            for im in o.get('images', []):
                if im.get('media_type') == 'drawing' and im.get('name'):
                    acc.append({'c': cut(clean(im.get('caption') or ''), 200), 'f': im['name']})
        for v in o.values(): images(v, acc)
    elif isinstance(o, list):
        for v in o: images(v, acc)
notes, missing = {}, []
for k, t in titles:
    a = art.get(alias.get(t, t))
    if not a: missing.append(k); continue
    secs, total = [], 0
    for x in a.get('sections', []):
        if SKIP.match(x.get('name', '')) or total > 14000: continue
        b = [2400]; secs.append(part(x, 1, b)); total += 2400 - b[0]
    secs = [s for s in secs if s['p'] or s['l'] or s['s']]
    if secs and secs[0]['h'] == 'Abstract': secs[0]['h'] = 'Overview'
    ims = []; images(a.get('sections', []), ims)
    seen = set(); ims = [i for i in ims if not (i['f'] in seen or seen.add(i['f']))][:6]
    # mind-map branches from the article's own headings (all sections, not just the text kept)
    def heads(sec, depth):
        kids = [p for p in sec.get('has_parts', []) or [] if p.get('type') == 'section' and not SKIP.match(p.get('name', ''))]
        node = {'t': clean(sec.get('name', ''))}
        if kids and depth < 3: node['c'] = [heads(x, depth + 1) for x in kids[:7]]
        else:
            ps = [clean(p.get('value')) for p in sec.get('has_parts', []) or [] if p.get('type') == 'paragraph' and len(clean(p.get('value'))) > 40]
            if ps: node['c'] = [{'t': first_sentence(ps[0]), 'leaf': 1}]
        return node
    br = [heads(x, 1) for x in a.get('sections', [])[1:] if not SKIP.match(x.get('name', ''))][:9]
    notes[k] = {'n': a['name'], 'u': a['url'], 'sec': secs, 'im': ims, 'mm': br}
json.dump(notes, open(os.path.join(D, 'notes.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(notes), 'notes; missing', missing, os.path.getsize(os.path.join(D, 'notes.json')), 'bytes')
