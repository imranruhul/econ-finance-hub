"""iPhone: one horizontally scrolling tab row (like MacroWatch) on home and every page; after scrolling down it hides and the corner Fields button brings it back."""
s = open('index.html', encoding='utf-8').read()
old = "fb.onclick=open;"
assert s.count(old) == 1
s = s.replace(old, "var y0=0;fb.onclick=function(){if(window.matchMedia('(max-width:700px)').matches){y0=window.scrollY;document.body.classList.add('tabsopen')}else open()};", 1)
old = "document.body.classList.toggle('scrolled',window.scrollY>90)}"
assert s.count(old) == 1
s = s.replace(old, old[:-1] + ";if(document.body.classList.contains('tabsopen')&&Math.abs(window.scrollY-y0)>60)document.body.classList.remove('tabsopen')}", 1)
s = s.replace("window.addEventListener('hashchange',function(){close();", "window.addEventListener('hashchange',function(){close();document.body.classList.remove('tabsopen');", 1)
css = '''<style>
@media(max-width:700px){
#tabwrap,body.gridup #tabwrap{display:flex}#tabwrap #tabs{display:flex;overflow-x:auto;-webkit-overflow-scrolling:touch;scrollbar-width:none}
#tabwrap #tabs::-webkit-scrollbar{display:none}#tabwrap .tarr{display:none}
.fopen,.fopen-top{display:none!important}
body.scrolled #tabwrap{display:none}body.scrolled #fbtn{display:block}
body.tabsopen #tabwrap{display:flex;position:fixed;top:0;left:0;right:0;padding-top:env(safe-area-inset-top)}body.tabsopen #fbtn{display:none}}
</style>
'''
s = s.replace('</head>', css + '</head>', 1)
open('index.html', 'w', encoding='utf-8').write(s)
print('ok')
