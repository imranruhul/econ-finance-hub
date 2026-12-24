"""Video lesson for every module and study guide.
Every id below came from a YouTube search or playlist lookup on 17 Dec 2026 (see videos_pool.txt).
Value: (video_id, exact). exact=0 means the video covers the wider topic, not this exact item."""
import os

CH = {'CC': 'CrashCourse', 'KHAN': 'Khan Academy', 'KA': 'Khan Academy', 'MRU': 'Marginal Revolution University',
      'BL': 'Ben Lambert', 'IMF': 'IMF', 'CNBC': 'CNBC International', 'TED': 'TED', 'TEDED': 'TED-Ed',
      'AH': 'Ashley Hodgson', 'TEDX': 'TEDx Talks', 'COURSERA': 'Coursera (Yale University)',
      'IEF': 'Islamic Economics & Finance', 'WHO': 'Whereonomics', 'IMFI': 'IMF Institute Learning Channel', 'PIIE': 'Peterson Institute for International Economics'}


def pool(d):
    P = {}
    for line in open(os.path.join(d, 'videos_pool.txt'), encoding='utf-8'):
        p = line.strip().split('|')
        if len(p) == 4:
            P[p[1]] = {'id': p[1], 'ch': CH.get(p[0], p[0]), 't': p[2].replace('Ben Lambert: ', ''), 'd': p[3]}
    return P


V = {
 't-ppf': ('3ez10ADR_gM', 1), 't-sd': ('g9aDizJpd_s', 1), 't-el': ('FBWJYH8DZ1g', 1), 't-ext': ('13JOGWzY8kE', 1),
 't-gdp': ('Rgr1vRjxzFg', 1), 't-cpi': ('AaR1mPrdbTc', 1), 't-adas': ('oLhohwfwf_U', 1), 't-islm': ('yro2jLBfyDQ', 1),
 't-fis': ('otmgFQHbaDo', 1), 't-mm': ('3mUi9IZb4T4', 1), 't-debt': ('3sUCSGVYzI0', 1), 't-solow': ('eVAS-t83Tx0', 1),
 't-port': ('mv5zucjq60k', 1), 't-bond': ('I7FDx4DPapw', 1), 't-gini': ('y8y-gaNbe4U', 1), 't-ca': ('NI9TLDIPVcs', 1),
 't-did': ('eiffOVbYvNc', 1), 't-pt': ('Sl-qgzF70IM', 1), 't-schools': ('tZvjh1dxz08', 1),
 'intro': ('3ez10ADR_gM', 1), 'posnorm': ('3ez10ADR_gM', 0), 'systems': ('B43YEW2FvDs', 1), 'cpb': ('UWImfFax8Ew', 1),
 'mstruct': ('Sb_-wfmJnHA', 1),
 'dev': ('0zvrGiPkVcs', 1), 'intl': ('NI9TLDIPVcs', 1), 'public': ('7Qtr_vA3Prw', 1), 'monetary': ('1dq7mMort9o', 1),
 'financial': ('Dugn51K_6WA', 1), 'env': ('BlAfFgKQ5r8', 1), 'labour': ('mWwXmH-n5Bo', 1), 'health': ('cbBKoyjFLUY', 1),
 'edu': ('8lPbkHVxenU', 1), 'energy': ('BlAfFgKQ5r8', 0), 'climate': ('BlAfFgKQ5r8', 0), 'inst': ('B43YEW2FvDs', 0),
 'polecon': ('7Qtr_vA3Prw', 0), 'agri': ('01lKDkYSFDg', 0), 'industrial': ('Sb_-wfmJnHA', 0), 'urban': ('4XQXiCLzyAw', 0),
 'gender': ('mWwXmH-n5Bo', 0), 'islamic': ('g7BCWvKYw84', 1), 'digital': ('Dugn51K_6WA', 0), 'exper': ('0zvrGiPkVcs', 1),
 'welfare': ('eNxk5-EJFrY', 1), 'resource': ('BlAfFgKQ5r8', 0), 'transport': ('13JOGWzY8kE', 0),
 'unemp': ('W9MuBVpEc78', 1), 'cycles': ('TXrOpjG4dUs', 1), 'fxr': ('geoe-6NBy10', 1), 'bop': ('dirBYVjDk7A', 1),
 'forecast': ('d8uTB5XorBw', 0), 'cb': ('1dq7mMort9o', 1),
 'corpfin': ('ks33lMoxst0', 1), 'personal': ('733mgqrzNKs', 1), 'intfin': ('geoe-6NBy10', 0), 'markets': ('Dugn51K_6WA', 1),
 'deriv': ('nnl3x1wo25g', 1), 'banking': ('3mUi9IZb4T4', 1), 'finreg': ('GPOv72Awo68', 0), 'incl': ('6UCuWxWiMaQ', 1),
 'green': ('BlAfFgKQ5r8', 0), 'fintech': ('Dugn51K_6WA', 0), 'sovdm': ('3sUCSGVYzI0', 0), 'devfin': ('tAvA_cOeeOI', 0),
 'classical': ('tZvjh1dxz08', 0), 'neoclass': ('3midaQqm7NM', 0), 'keynes': ('hPkh8kOldU4', 1), 'newk': ('Sp322oNOQLA', 0),
 'monetarism': ('1dq7mMort9o', 0), 'austrian': ('tZvjh1dxz08', 0), 'marxian': ('tZvjh1dxz08', 0), 'postk': ('tZvjh1dxz08', 0),
 'newclass': ('BHw4NStQsT8', 0), 'supply': ('7Qtr_vA3Prw', 0), 'mmt': ('3sUCSGVYzI0', 0), 'endog': ('SljsIacQDbc', 0),
 'schump': ('UHiUYj5EA0w', 0),
 'math': ('3midaQqm7NM', 0), 'stats': ('RG7Wr2cCWj8', 1), 'ols': ('zTG13T_zZyk', 1), 'ts': ('v70-kLB3BLM', 1),
 'panel': ('aYx88zmTM0U', 1), 'cross': ('-gmlyRRscXo', 1), 'impact': ('WwW8y5dZs80', 1), 'iv': ('NLgB2WGGKUw', 1),
 'rd': ('WwW8y5dZs80', 0), 'psm': ('WwW8y5dZs80', 0), 'ml': ('WwW8y5dZs80', 0), 'spatial': ('-gmlyRRscXo', 0),
 'io': ('Rgr1vRjxzFg', 0), 'cba': ('ks33lMoxst0', 1),
 'fxrate': ('geoe-6NBy10', 1), 'reserves': ('dirBYVjDk7A', 0), 'curacc': ('dirBYVjDk7A', 1), 'emp': ('vUOiOi-XaoQ', 1),
 'hdi': ('O-t8-Vq0HO0', 0), 'irates': ('I7FDx4DPapw', 1), 'revexp': ('otmgFQHbaDo', 1), 'prod': ('UHiUYj5EA0w', 0),
 'bdst': ('radfzAMMd9Y', 0), 'bdfis': ('otmgFQHbaDo', 0), 'bdmon': ('1dq7mMort9o', 0), 'bdrev': ('7Qtr_vA3Prw', 0),
 'bdrem': ('tAvA_cOeeOI', 0), 'bdldc': ('radfzAMMd9Y', 0), 'bdclim': ('BlAfFgKQ5r8', 0), 'bdplan': ('UHiUYj5EA0w', 0),
 'bdpov': ('6UCuWxWiMaQ', 0), 'bdtrade': ('radfzAMMd9Y', 1), 'bddebt': ('3sUCSGVYzI0', 0),
 'global': ('9MpVjxxpExM', 1), 'wto': ('NI9TLDIPVcs', 0), 'ims': ('geoe-6NBy10', 0), 'imfwb': ('lN3qrFA4jXc', 1),
 'crises': ('GPOv72Awo68', 1), 'flows': ('dirBYVjDk7A', 0), 'regional': ('9MpVjxxpExM', 0), 'fdi': ('9MpVjxxpExM', 0),
 'outlook': ('QCpou31OCik', 0),
 't-budcycle': ('J_Os6KSqDBo', 1), 't-mtbf': ('KXM9l_J6gaY', 0), 't-frules': ('mzaUv9Q8rSY', 0), 't-revpolicy': ('NIup7B9uRpc', 0),
 't-debtmgt': ('sxg6GtG6r5U', 1), 't-pfm': ('J_Os6KSqDBo', 1), 't-soe': ('m-xDP1PZPUs', 1), 't-finsec': ('jQkzPHqNmI0', 1),
}


def video_json(d, keys):
    P = pool(d)
    out = {}
    for k, (vid, ex) in V.items():
        v = dict(P[vid])
        v['x'] = ex
        out[k] = v
    missing = [k for k in keys if k not in out]
    assert not missing, missing
    return out
