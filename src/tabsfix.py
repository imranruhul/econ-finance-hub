"""Tab navigation: all 10 fields reachable on any screen. Desktop home: wrapped grid; elsewhere one sticky line with arrows. Phone: open-the-tabs button on home, corner button on other pages."""
s = open('index.html', encoding='utf-8').read()
old = "sect('homebox').innerHTML=(l&&"
assert s.count(old) == 1
s = s.replace(old, "sect('homebox').innerHTML=fieldGrid()+(l&&", 1)
js = r'''
/* ---------- field tabs reachable on every screen ---------- */
function fieldLinks(){return [['#home','Home']].concat(Object.keys(NAV).map(function(a){return ['#area-'+a,NAV[a].short]})).concat([['#bangladesh','Bangladesh in practice'],['#videos','Videos'],['#more','Reference']])}
function fieldGrid(){return '<div id="fieldgrid"><button type="button" class="fopen">Choose a field ▾</button><nav class="fgrid" aria-label="Fields">'+Object.keys(NAV).map(function(a){return '<a href="#area-'+a+'">'+esc(NAV[a].short)+'</a>'}).join('')+'</nav></div>'}
(function(){var sh=document.createElement('div');sh.id='fsheet';sh.setAttribute('role','dialog');sh.setAttribute('aria-label','Choose a field');
 sh.innerHTML='<div class="bhead"><strong>Go to</strong><button type="button" class="fclose" aria-label="Close">✕</button></div><nav>'+fieldLinks().map(function(l){return '<a href="'+l[0]+'">'+esc(l[1])+'</a>'}).join('')+'</nav>';document.body.appendChild(sh);
 var fb=document.createElement('button');fb.id='fbtn';fb.type='button';fb.setAttribute('aria-label','Open the field tabs');fb.textContent='☰ Fields';document.body.appendChild(fb);
 function open(){sh.classList.add('open')}function close(){sh.classList.remove('open')}
 fb.onclick=open;$('.fclose',sh).onclick=close;sh.addEventListener('click',function(e){if(e.target.closest('a'))close()});
 document.addEventListener('click',function(e){if(e.target.closest('.fopen'))open()});
 /* sticky line gets arrows to move left and right */
 var t=sect('tabs');if(t){var w=document.createElement('div');w.id='tabwrap';t.parentNode.insertBefore(w,t);
  var L=document.createElement('button'),R=document.createElement('button');L.className='tarr';R.className='tarr';L.type=R.type='button';L.textContent='‹';R.textContent='›';L.setAttribute('aria-label','Scroll tabs left');R.setAttribute('aria-label','Scroll tabs right');
  w.appendChild(L);w.appendChild(t);w.appendChild(R);L.onclick=function(){t.scrollBy({left:-320,behavior:'smooth'})};R.onclick=function(){t.scrollBy({left:320,behavior:'smooth'})}}
 /* on the home page the sticky line shows only once the wrapped grid has scrolled away */
 function onScroll(){var g=sect('fieldgrid'),home=sect('homebox')&&sect('homebox').style.display!=='none';var past=!home||!g||g.getBoundingClientRect().bottom<0;document.body.classList.toggle('gridup',!past);document.body.classList.toggle('onhome',home)}
 window.addEventListener('scroll',onScroll,{passive:true});window.addEventListener('hashchange',function(){close();setTimeout(onScroll,0)});setTimeout(onScroll,0)})();
'''
k = s.index('function route(')
s = s[:k] + js + s[k:]
css = '''<style>
#tabwrap{position:sticky;top:0;z-index:50;display:flex;align-items:stretch;background:var(--surface);border-bottom:1px solid var(--line)}
#tabwrap #tabs{position:static;flex:1;border-bottom:0;box-shadow:none}
.tarr{flex:none;width:40px;border:0;background:var(--surface2);color:var(--ink);font-size:26px;line-height:1;cursor:pointer}
body.gridup #tabwrap{display:none}
#fieldgrid{margin:0 0 18px}.fgrid{display:flex;flex-wrap:wrap;gap:8px}
.fgrid a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border:1px solid var(--line);border-radius:999px;background:var(--surface);color:var(--ink);text-decoration:none;font-size:15px}
.fgrid a:hover{border-color:var(--accent);color:var(--accent)}
.fopen{display:none;width:100%;min-height:52px;border:0;border-radius:12px;background:var(--accent);color:#fff;font-size:17px;font-weight:600;cursor:pointer}
#fbtn{display:none;position:fixed;z-index:70;top:calc(8px + env(safe-area-inset-top));right:calc(8px + env(safe-area-inset-right));min-height:40px;padding:0 12px;border:1px solid var(--line);border-radius:999px;background:var(--surface);color:var(--ink);font-size:14px;font-weight:600;box-shadow:0 2px 8px rgba(0,0,0,.2);cursor:pointer}
#fsheet{position:fixed;inset:0;z-index:110;background:var(--bg);overflow:auto;display:none;padding:calc(10px + env(safe-area-inset-top)) 16px calc(24px + env(safe-area-inset-bottom))}
#fsheet.open{display:block}#fsheet nav{display:grid;gap:8px;margin-top:8px}
#fsheet nav a{display:flex;align-items:center;min-height:52px;padding:0 16px;border:1px solid var(--line);border-radius:12px;background:var(--surface);color:var(--ink);text-decoration:none;font-size:17px}
@media(max-width:700px){#tabwrap{display:none}.fgrid{display:none}.fopen{display:block}body:not(.onhome) #fbtn{display:block}}
</style>
'''
s = s.replace('</head>', css + '</head>', 1)
open('index.html', 'w', encoding='utf-8').write(s)
print('ok')
