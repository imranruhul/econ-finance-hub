/* App shell: tab bar, area pages with sub-tabs, full detail pages, videos, browse menu.
   Needs NAV (areas -> items), VIDS (key -> video) and GD/guideHTML/links/mindmap from guides.js. */
var EMBED=/^https?:$/.test(location.protocol)&&!/claude|anthropic/.test(location.hostname);
var SECTS=['learn','paths','topics','reading','glossary','library','guide','areapage','gpage'];
var lastArea=null,pageMode=false;
function sect(id){return document.getElementById(id)}
function showOnly(ids){SECTS.forEach(function(id){var e=sect(id);if(e)e.style.display=ids.indexOf(id)>=0?'':'none'});var h=sect('hero');if(h)h.style.display=ids.indexOf('hero')>=0?'':'none'}
function itemHref(it){return '#'+(it.m?it.k:'x-'+it.k)}
function areaOf(k){if(lastArea&&NAV[lastArea].items.some(function(i){return i.k===k}))return lastArea;for(var a in NAV){if(NAV[a].items.some(function(i){return i.k===k}))return a}return null}
function vidHTML(k){var v=VIDS[k];if(!v)return '';var url='https://www.youtube.com/watch?v='+v.id;
 var inner=EMBED?'<iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/'+v.id+'?rel=0" title="'+esc(v.t)+'" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe>'
  :'<a class="vplay" href="'+url+'" target="_blank" rel="noopener"><span class="pbtn" aria-hidden="true">▶</span><span class="vt">'+esc(v.t)+'</span><span class="vs">Tap to watch on YouTube · '+v.d+'</span></a>';
 return '<h4>Video lesson</h4><div class="vframe">'+inner+'</div><p class="vmeta"><b>'+esc(v.t)+'</b> · '+esc(v.ch)+' · '+v.d+(v.x?'':' · <i>a related lesson on the wider topic</i>')+' · <a href="'+url+'" target="_blank" rel="noopener">Open on YouTube</a></p>'}
function subTabs(a,cur){var A=NAV[a];return '<p class="crumb"><a href="#home">Home</a> › <a href="#area-'+a+'">'+esc(A.t)+'</a></p><nav class="chips" aria-label="Topics in '+esc(A.t)+'">'+
 A.items.map(function(it){return chipHTML(it,it.k===cur)}).join('')+'</nav>'}
function chipHTML(it,cur){return '<a class="chip'+(cur?' cur':'')+'" href="'+itemHref(it)+'">'+esc(it.t)+(it.m?'<span class="lab">lab</span>':'')+'</a>'}
function pager(a,k){var L=NAV[a].items,i=-1;L.forEach(function(it,j){if(it.k===k)i=j});var p=L[i-1],n=L[i+1];
 return '<nav class="pager">'+(p?'<a href="'+itemHref(p)+'"><small>← Previous</small>'+esc(p.t)+'</a>':'<a href="#area-'+a+'"><small>← Back to</small>'+esc(NAV[a].t)+'</a>')+
 (n?'<a class="nx" href="'+itemHref(n)+'"><small>Next →</small>'+esc(n.t)+'</a>':'<a class="nx" href="#area-'+a+'"><small>All topics in</small>'+esc(NAV[a].t)+'</a>')+'</nav>'}
function centerCur(box){var c=box&&box.querySelector('.cur,.on-tab');if(c)box.scrollLeft=c.offsetLeft-box.clientWidth/2+c.clientWidth/2}
function setTab(v){$$('#tabs a').forEach(function(t){t.classList.toggle('on-tab',t.dataset.v===v)});centerCur(sect('tabs'))}
function renderArea(a){var A=NAV[a];lastArea=a;var mods=A.items.filter(function(i){return i.m}).length;
 sect('areapage').innerHTML='<p class="crumb"><a href="#home">Home</a> › '+esc(A.t)+'</p><h2 class="sec-h">'+esc(A.t)+'</h2><p class="sec-sub">'+esc(A.d)+' '+A.items.length+' topics'+(mods?', including '+mods+' full module'+(mods>1?'s':'')+' with interactive labs':'')+'. Every topic has a video lesson.</p>'+
 '<nav class="chips" aria-label="Topics">'+A.items.map(function(it){return chipHTML(it,false)}).join('')+'</nav>'+
 '<div class="icards">'+A.items.map(function(it){return '<a class="icard" href="'+itemHref(it)+'"><span class="ty">'+(it.m?'Full module · interactive lab · quiz':'Study guide · notes · mind map')+'</span><h3>'+esc(it.t)+'</h3><p>'+esc(it.s)+'</p><span class="go">▶ Video · open topic →</span></a>'}).join('')+'</div>'}
function renderGuide(k){var g=GD[k],a=areaOf(k)||g.a,gp=sect('gpage');lastArea=a;
 gp.innerHTML='<div class="dhead">'+subTabs(a,k)+'</div><p class="xcat">'+esc(AREAS[g.a])+' · Study guide</p><h2 class="sec-h">'+esc(g.t)+'</h2>'+modesBar()+'<div id="gview"></div>'+pager(a,k);
 function view(){var v=sect('gview');if(!v)return;var fig=(g.f&&FIGS[g.f]?'<h4>Figure</h4><div id="xfig'+k+'" class="xfig"></div><p class="note">'+FIGS[g.f].cap+'</p>':'')+extraFig(k,'xf2'+k),
  ideas='<h4>Key ideas to master</h4><ol>'+g.c.map(function(c){return '<li>'+esc(c)+'</li>'}).join('')+'</ol>',bd=g.b?'<h4>Bangladesh context</h4><p>'+esc(g.b)+'</p>':'';
  var mods=(g.m||[]).map(function(id){var t=$('#'+id+' h3');return t?'<a href="#'+id+'" class="chip">'+esc(t.textContent)+'<span class="lab">lab</span></a>':''}).join('');
  if(MODE==='s'){v.innerHTML=sourcesHTML(k,g.t,g.a,'<ul>'+g.r.map(function(r){return '<li>'+esc(r)+'</li>'}).join('')+'</ul>')+(mods?'<h4>Practise with full modules</h4><div class="chips wrapc">'+mods+'</div>':'');loadNotes().then(function(){if(sect('gview')===v&&MODE==='s')v.innerHTML=sourcesHTML(k,g.t,g.a,'<ul>'+g.r.map(function(r){return '<li>'+esc(r)+'</li>'}).join('')+'</ul>')+(mods?'<h4>Practise with full modules</h4><div class="chips wrapc">'+mods+'</div>':'')})}
  else if(MODE==='d'){v.innerHTML='<div class="vbox">'+vidHTML(k)+'</div><h4>Overview</h4><p>'+esc(g.s)+'</p>'+ideas+fig+bd+'<h3 class="wh">Detailed learning notes</h3><div class="wiki"><p class="note">Loading notes…</p></div>'+(mods?'<h4>Practise with full modules</h4><div class="chips wrapc">'+mods+'</div>':'')+'<p class="note">Overview, key ideas and Bangladesh context are original summaries written for this hub. Check figures marked "verify" against the named source before citing.</p>';
   drawGuideFig(k);drawExtra(k,'xf2'+k);loadNotes().then(function(){var w=$('.wiki',v);if(w&&sect('gview')===v)w.innerHTML=wikiHTML(k)})}
  else{v.innerHTML='<div class="vbox">'+vidHTML(k)+'</div><h4>In brief</h4><p>'+esc(g.s)+'</p>'+ideas+'<h4>Mind map</h4><div class="mmwrap"></div>'+fig+bd;
   drawGuideFig(k);drawExtra(k,'xf2'+k);var mw=$('.mmwrap',v);mmTree(mw,guideTree(k));loadNotes().then(function(){if(sect('gview')===v&&MODE==='q'&&NOTES[k])mmTree(mw,guideTree(k))})}}
 bindModes(gp,view);view()}
function renderModule(id){var d=sect(id),a=areaOf(id);if(!d||!a)return false;lastArea=a;
 $$('#topics .topic').forEach(function(t){t.style.display='none'});d.open=true;
 var title=$('h3',d).textContent;sect('dhead').innerHTML=subTabs(a,id)+'<p class="xcat">'+esc(AREAS[a])+' · Full module</p><h2 class="sec-h">'+esc(title)+'</h2>'+modesBar()+'<div id="mview"></div>';sect('dfoot').innerHTML='<div id="dwiki"></div>'+pager(a,id);
 var vb=$('.vbox',d);if(vb&&!vb.dataset.done){vb.innerHTML=vidHTML(id)+'<h4>Go deeper: connected pages</h4><p class="note">Each link searches this topic on the named platform.</p>'+links(title,a);vb.dataset.done=1}
 function view(){var v=sect('mview'),dw=sect('dwiki');if(!v)return;dw.innerHTML='';
  if(MODE==='d'){d.style.display='';v.innerHTML='<p class="note">The full module follows: three levels, interactive lab, worked example, applications and quiz. Learning notes from the encyclopedia come after it.</p>';
   dw.innerHTML='<h3 class="wh">More detailed learning notes</h3><div class="wiki"><p class="note">Loading notes…</p></div>';loadNotes().then(function(){var w=$('.wiki',dw);if(w&&sect('dwiki')===dw)w.innerHTML=wikiHTML(id)})}
  else if(MODE==='s'){d.style.display='none';var fr=$$('.tb h4',d).filter(function(h){return /further reading/i.test(h.textContent)})[0];var rd=fr&&fr.nextElementSibling?fr.nextElementSibling.outerHTML:'';
   v.innerHTML=sourcesHTML(id,title,a,rd);loadNotes().then(function(){if(sect('mview')===v&&MODE==='s')v.innerHTML=sourcesHTML(id,title,a,rd)})}
  else{d.style.display='none';var intro=$('.tb > p',d),tk=$$('.tb h4',d).filter(function(h){return /takeaways/i.test(h.textContent)})[0];
   v.innerHTML='<div class="vbox">'+vidHTML(id)+'</div>'+(intro?'<h4>In brief</h4>'+intro.outerHTML.replace('<b>Introduction.</b> ',''):'')+(tk&&tk.nextElementSibling?'<h4>Key takeaways</h4>'+tk.nextElementSibling.outerHTML:'')+'<h4>Mind map</h4><div class="mmwrap"></div><p><button type="button" class="bigbtn" id="todetail">Open the full module with its interactive lab →</button></p>';
   var mw=$('.mmwrap',v);mmTree(mw,moduleTree(id));loadNotes().then(function(){if(sect('mview')===v&&MODE==='q'&&NOTES[id])mmTree(mw,moduleTree(id))});
   sect('todetail').onclick=function(){setMode('d');$$('#dhead .modes button').forEach(function(x){x.setAttribute('aria-selected',String(x.dataset.m==='d'))});view();d.scrollIntoView()}}}
 bindModes(sect('dhead'),view);view();
 return true}
function route(){var h=decodeURIComponent(location.hash.slice(1));pageMode=false;
 if(!h||h==='home'||h==='learn'){showOnly(['hero','learn']);setTab('home')}
 else if(/^area-[A-I]$/.test(h)){renderArea(h.slice(5));showOnly(['areapage']);setTab(h)}
 else if(h.indexOf('x-')===0&&GD[h.slice(2)]){renderGuide(h.slice(2));showOnly(['gpage']);setTab('area-'+lastArea)}
 else if(h.indexOf('t-')===0&&renderModule(h)){pageMode=true;showOnly(['topics']);setTab('area-'+lastArea)}
 else if(['paths','glossary','library','guide','reading','topics'].indexOf(h)>=0){if(h==='topics'){$$('#topics .topic').forEach(function(t){t.style.display=''});sect('dhead').innerHTML='';sect('dfoot').innerHTML=''}showOnly([h]);setTab(h)}
 else{var e=sect(h),s=e&&e.closest('section');if(s&&SECTS.indexOf(s.id)>=0){showOnly([s.id]);setTab(s.id);setTimeout(function(){e.scrollIntoView()},20);return}showOnly(['hero','learn']);setTab('home')}
 document.body.classList.toggle('pm',pageMode);window.scrollTo(0,0);closeBrowse();var c=$('.chips .cur');if(c)centerCur(c.parentNode)}
/* keep a module open while it is shown as its own page */
$$('#topics .topic > summary').forEach(function(s){s.addEventListener('click',function(e){if(pageMode&&!e.target.closest('button'))e.preventDefault()})});
/* browse menu (all areas and topics) */
function openBrowse(){sect('browse').classList.add('open');document.body.style.overflow='hidden';var f=sect('bq');if(f){f.value='';filterBrowse('')}}
function closeBrowse(){var b=sect('browse');if(b&&b.classList.contains('open')){b.classList.remove('open');document.body.style.overflow=''}}
function filterBrowse(q){q=q.toLowerCase();$$('#browse li').forEach(function(li){li.style.display=!q||li.textContent.toLowerCase().indexOf(q)>=0?'':'none'});$$('#browse details').forEach(function(d){if(q)d.open=true})}
(function(){var b=sect('browse');b.innerHTML='<div class="bhead"><strong>Browse all topics</strong><button type="button" id="bclose" aria-label="Close menu">✕</button></div><input id="bq" type="search" placeholder="Filter topics" aria-label="Filter topics">'+
 Object.keys(NAV).map(function(a){var A=NAV[a];return '<details><summary>'+esc(A.t)+' <span>'+A.items.length+'</span></summary><ul><li><a href="#area-'+a+'"><b>Open the '+esc(A.short)+' page</b></a></li>'+A.items.map(function(it){return '<li><a href="'+itemHref(it)+'">'+esc(it.t)+(it.m?' <em>module</em>':'')+'</a></li>'}).join('')+'</ul></details>'}).join('')+
 '<ul class="bmore"><li><a href="#glossary">Glossary</a></li><li><a href="#library">Library</a></li><li><a href="#paths">Learning paths</a></li><li><a href="#reading">My reading list</a></li><li><a href="#guide">About and roadmap</a></li></ul>';
 sect('bclose').onclick=closeBrowse;sect('bq').addEventListener('input',function(){filterBrowse(this.value)});
 $$('.browse-btn').forEach(function(x){x.addEventListener('click',openBrowse)});
 document.addEventListener('keydown',function(e){if(e.key==='Escape')closeBrowse()});
 b.addEventListener('click',function(e){if(e.target.closest('a'))closeBrowse()})})();
/* video holder inside each full module, after its mind map */
$$('#topics .topic').forEach(function(t){var v=document.createElement('div');v.className='vbox';var after=$('.mmbox',t)||$('.tb > p',t);if(after)after.insertAdjacentElement('afterend',v);else $('.tb',t).prepend(v)});
window.addEventListener('hashchange',route);
route();
