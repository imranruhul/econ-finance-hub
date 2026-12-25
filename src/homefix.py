"""Home: move the wrapped field tabs to the top of the page; fix Ideas & History tab pointing at #bangladesh."""
import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
a='<a href="#bangladesh" data-v="bangladesh">Ideas &amp; History</a>'
assert s.count(a)==1
s=s.replace(a,'<a href="#area-J" data-v="area-J">Ideas &amp; History</a>')
old="</span></a>'}).join('')+'</div>'}\nfunction renderMore(){"
assert s.count(old)==1
s=s.replace(old,"</span></a>'}).join('')+'</div>';var h=sect('hero'),g=sect('homebox').querySelector('#fieldgrid');if(h&&g){var o=h.querySelector('#fieldgrid');if(o)o.remove();h.insertBefore(g,h.firstChild)}}\nfunction renderMore(){",1)
open(p,'w',encoding='utf-8').write(s);print('ok')
