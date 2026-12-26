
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

/* ---------- field tabs reachable on every screen ---------- */
function fieldLinks(){return [['#home','Home']].concat(Object.keys(NAV).map(function(a){return ['#area-'+a,NAV[a].short]})).concat([['#bangladesh','Bangladesh in practice'],['#videos','Videos'],['#books','Books'],['#more','Reference']])}
function fieldGrid(){return '<div id="fieldgrid"><button type="button" class="fopen">Choose a field ▾</button><nav class="fgrid" aria-label="Fields">'+Object.keys(NAV).map(function(a){return '<a href="#area-'+a+'">'+esc(NAV[a].short)+'</a>'}).join('')+'</nav></div>'}
(function(){var sh=document.createElement('div');sh.id='fsheet';sh.setAttribute('role','dialog');sh.setAttribute('aria-label','Choose a field');
 sh.innerHTML='<div class="bhead"><strong>Go to</strong><button type="button" class="fclose" aria-label="Close">✕</button></div><nav>'+fieldLinks().map(function(l){return '<a href="'+l[0]+'">'+esc(l[1])+'</a>'}).join('')+'</nav>';document.body.appendChild(sh);
 var fb=document.createElement('button');fb.id='fbtn';fb.type='button';fb.setAttribute('aria-label','Open the field tabs');fb.textContent='☰ Fields';document.body.appendChild(fb);
 function open(){sh.classList.add('open')}function close(){sh.classList.remove('open')}
 var y0=0;fb.onclick=function(){if(window.matchMedia('(max-width:700px)').matches){y0=window.scrollY;document.body.classList.add('tabsopen')}else open()};var tb=$('.topbar nav');if(tb){var b2=document.createElement('button');b2.type='button';b2.className='hbtn fopen-top';b2.textContent='☰ Fields';b2.onclick=open;tb.insertBefore(b2,tb.firstChild)}$('.fclose',sh).onclick=close;sh.addEventListener('click',function(e){if(e.target.closest('a'))close()});
 document.addEventListener('click',function(e){if(e.target.closest('.fopen'))open()});
 /* sticky line gets arrows to move left and right */
 var t=sect('tabs');if(t){var w=document.createElement('div');w.id='tabwrap';t.parentNode.insertBefore(w,t);
  var L=document.createElement('button'),R=document.createElement('button');L.className='tarr';R.className='tarr';L.type=R.type='button';L.textContent='‹';R.textContent='›';L.setAttribute('aria-label','Scroll tabs left');R.setAttribute('aria-label','Scroll tabs right');
  w.appendChild(L);w.appendChild(t);w.appendChild(R);L.onclick=function(){t.scrollBy({left:-320,behavior:'smooth'})};R.onclick=function(){t.scrollBy({left:320,behavior:'smooth'})}}
 /* on the home page the sticky line shows only once the wrapped grid has scrolled away */
 function onScroll(){var g=sect('fieldgrid'),home=sect('homebox')&&sect('homebox').style.display!=='none';var past=!home||!g||g.getBoundingClientRect().bottom<0;document.body.classList.toggle('gridup',!past);document.body.classList.toggle('onhome',home);document.body.classList.toggle('scrolled',window.scrollY>90);if(document.body.classList.contains('tabsopen')&&Math.abs(window.scrollY-y0)>60)document.body.classList.remove('tabsopen')}
 window.addEventListener('scroll',onScroll,{passive:true});window.addEventListener('hashchange',function(){close();document.body.classList.remove('tabsopen');setTimeout(onScroll,0)});setTimeout(onScroll,0)})();
