/* App shell: tab bar, area pages with sub-tabs, full detail pages, videos, browse menu.
   Needs NAV (areas -> items), VIDS (key -> video) and GD/guideHTML/links/mindmap from guides.js. */
var EMBED=/^https?:$/.test(location.protocol)&&!/claude|anthropic/.test(location.hostname);
var SECTS=['learn','paths','topics','reading','glossary','library','guide','areapage','gpage','homebox','videos','progress','more'];
var lastArea=null,pageMode=false;
function sect(id){return document.getElementById(id)}
function showOnly(ids){SECTS.forEach(function(id){var e=sect(id);if(e)e.style.display=ids.indexOf(id)>=0?'':'none'});var h=sect('hero');if(h)h.style.display=ids.indexOf('hero')>=0?'':'none'}
function itemHref(it){return '#'+(it.m?it.k:'x-'+it.k)}
function areaOf(k){if(lastArea&&NAV[lastArea].items.some(function(i){return i.k===k}))return lastArea;for(var a in NAV){if(NAV[a].items.some(function(i){return i.k===k}))return a}return null}
function vidHTML(k){var v=VIDS[k];if(!v)return '';var url='https://www.youtube.com/watch?v='+v.id;
 var inner=EMBED?frame(v.id,v.t)
  :'<a class="vplay" href="'+url+'" target="_blank" rel="noopener"><span class="pbtn" aria-hidden="true">▶</span><span class="vt">'+esc(v.t)+'</span><span class="vs">Watch on YouTube · '+v.d+'</span></a>';
 return '<h4>Video lesson</h4><div class="vframe">'+inner+'</div><p class="vmeta"><b>'+esc(v.t)+'</b> · '+esc(v.ch)+' · '+v.d+(v.x?'':' · <i>a related lesson on the wider topic</i>')+' · <a href="'+url+'" target="_blank" rel="noopener">Open on YouTube</a></p>'}
function chipHTML(it,cur){return '<a class="chip'+(cur?' cur':'')+'" href="'+itemHref(it)+'">'+esc(it.t)+(it.m?'<span class="lab">lab</span>':'')+'</a>'}
function row(cls,label,items){return '<div class="lrow '+cls+'"><span class="rl">'+esc(label)+'</span><nav class="chips">'+items.join('')+'</nav></div>'}
function tabA(href,text,cur,extra){return '<a class="chip'+(cur?' cur':'')+'" href="'+href+'">'+esc(text)+(extra||'')+'</a>'}
function centerCur(box){var c=box&&box.querySelector('.cur,.on-tab');if(c)box.scrollLeft=c.offsetLeft-box.clientWidth/2+c.clientWidth/2}
function setTab(v){if(/^area-[A-GI]$/.test(v)||v==='paths'||v==='topics')v='learn';if(['glossary','library','reading','guide','progress'].indexOf(v)>=0)v='more';$$('#bbar a').forEach(function(t){t.classList.toggle('on-tab',t.dataset.v===v)});$$('#tabs a').forEach(function(t){t.classList.toggle('on-tab',t.dataset.v===v)});centerCur(sect('tabs'))}
function areaRow(a,cur){return '<details class="drawer"><summary>All topics in '+esc(NAV[a].short)+' <span>'+NAV[a].items.length+'</span></summary><nav class="chips">'+[tabA('#area-'+a,'Overview',!cur)].concat(NAV[a].items.map(function(it){return chipHTML(it,it.k===cur)})).join('')+'</nav></details>'}
function crumb(parts){return '<p class="crumb">'+parts.map(function(p,i){return i<parts.length-1?'<a href="'+p[0]+'">'+esc(p[1])+'</a>':'<span>'+esc(p[1])+'</span>'}).join(' › ')+'</p>'}
function pagerLinks(p,n,up){return '<nav class="pager">'+(p?'<a href="'+p[0]+'"><small>← Previous</small>'+esc(p[1])+'</a>':'<a href="'+up[0]+'"><small>↑ Back to</small>'+esc(up[1])+'</a>')+(n?'<a class="nx" href="'+n[0]+'"><small>Next →</small>'+esc(n[1])+'</a>':'<a class="nx" href="'+up[0]+'"><small>↑ Back to</small>'+esc(up[1])+'</a>')+'</nav>'}
function pager(a,k){var L=NAV[a].items,i=-1;L.forEach(function(it,j){if(it.k===k)i=j});var f=function(it){return it&&[itemHref(it),it.t]};return pagerLinks(f(L[i-1]),f(L[i+1]),['#area-'+a,NAV[a].t])}
/* ---------- level 1: subject area landing ---------- */
function renderArea(a){var A=NAV[a],O=AOV[a];lastArea=a;var mods=A.items.filter(function(i){return i.m}).length;
 sect('areapage').innerHTML=crumb([['#home','Home'],['',A.t]])+'<h2 class="sec-h">'+esc(A.t)+'</h2>'+
 '<p class="lead">'+esc(A.d)+' '+A.items.length+' topics'+(mods?', including '+mods+' full module'+(mods>1?'s':'')+' with interactive labs':'')+'.</p>'+(a==='C'?'<p><a class="bigbtn" href="#paths-p0">Follow the FEEM companion path</a></p>':'')+
 '<h4>Overall concept</h4>'+O[0].map(function(p){return '<p>'+esc(p)+'</p>'}).join('')+
 '<h4>Main components</h4><ul class="comp">'+O[1].map(function(c){return '<li><b>'+esc(c[0])+':</b> '+esc(c[1])+'</li>'}).join('')+'</ul>'+
 '<h4>Mind map of this area</h4><div class="mmwrap"></div>'+
 '<h4>Choose a topic</h4>'+bdToggle()+'<div class="icards">'+A.items.filter(function(it){return !BDONLY||it.bd}).map(function(it){return '<a class="icard" href="'+itemHref(it)+'"><span class="ty">'+(it.m?'Full module · interactive lab · quiz':'Study guide · notes · mind map')+'</span><h3>'+esc(it.t)+'</h3><p>'+esc(it.s)+'</p>'+(it.bd?'<span class="bdtag">Bangladesh</span>':'')+'<span class="go">Open topic →</span></a>'}).join('')+'</div>';bindBd(function(){renderArea(a)});
 mmTree($('#areapage .mmwrap'),{t:A.t.replace(/^[A-J]\. /,''),c:O[1].map(function(c){return {t:c[0],c:[{t:c[1],leaf:1}]}}).concat([{t:'All topics ('+A.items.length+')',c:A.items.map(function(it){var g=GD[it.k];return {t:it.t,c:g?g.c.slice(0,4).map(function(x){return {t:x,leaf:1}}):[{t:it.s,leaf:1}]}})}])})}
/* ---------- level 2 and deeper: topic, component, sub-component ---------- */
function topicInfo(k){var m=k.indexOf('t-')===0,g=GD[k];return {m:m,g:g,title:m?$('#'+k+' h3').textContent:g.t,href:'#'+(m?k:'x-'+k),area:areaOf(k)||(g&&g.a)}}
function nodeAt(w,path){var arr=w.sec,n=null;for(var i=0;i<path.length;i++){n=arr&&arr[path[i]];if(!n)return null;arr=n.s}return n}
function topicRow(k,cur){var T=topicInfo(k),w=NOTES&&NOTES[k],L=[tabA(T.href,'Overview',cur==='')];
 if(T.m)L.push(tabA(T.href+'-mod','Full module',cur==='mod','<span class="lab">lab</span>'));
 if(QUIZ[k])L.push(tabA(T.href+'-quiz','Quiz',cur==='quiz'));
 if(w&&w.sec)w.sec.forEach(function(s,i){if(i>0)L.push(tabA(T.href+'-s'+i,s.h,cur==='s'+i))});
 if(w&&w.sec)L.push(tabA(T.href+'-full','All notes',cur==='full'));L.push(tabA(T.href+'-src','Sources',cur==='src'));
 return row('l3','Inside '+T.title.replace(/^Bangladesh: /,''),L)}
function compCards(hrefOf,kids,skip){return '<div class="icards comps">'+kids.map(function(c,i){if(i<skip)return '';var t=(c.p&&c.p[0])||(c.l&&c.l[0])||(c.s&&c.s[0]&&c.s[0].h)||'';return '<a class="icard" href="'+hrefOf(i)+'"><h3>'+esc(c.h)+'</h3><p>'+esc(cutTxt(t,150))+'</p><span class="go">Open →</span></a>'}).join('')+'</div>'}
function paras(n){return n.p.map(function(p){return '<p>'+esc(p)+'</p>'}).join('')+(n.l&&n.l.length?'<ul>'+n.l.map(function(l){return '<li>'+esc(l)+'</li>'}).join('')+'</ul>':'')}
function renderTopic(k,sub){var T=topicInfo(k),a=T.area,g=T.g,gp=sect('gpage');lastArea=a;var w=NOTES&&NOTES[k],cr=[['#home','Home'],['#area-'+a,NAV[a].short],[T.href,T.title]];
 var credit=w?'<p class="credit">Notes adapted from the Wikipedia article <a href="'+w.u+'" target="_blank" rel="noopener">'+esc(w.n)+'</a>, licensed <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, shortened for this hub.</p>':'';
 var head=function(extra,curTab,title){return crumb(cr.slice(0,extra.length?2:2).concat(extra.length?extra:[['',T.title]]))+'<p class="xcat">'+esc(AREAS[a])+(T.m?' · Full module':' · Study guide')+(levelOf(k)?' · '+levelOf(k):'')+'</p><h2 class="sec-h">'+esc(title)+'</h2>'+topicRow(k,curTab)+areaRow(a,k)};
 if(!sub){var fig=(g&&g.f&&FIGS[g.f]?'<h4>Figure</h4><div id="xfig'+k+'" class="xfig"></div><p class="note">'+FIGS[g.f].cap+'</p>':'')+(g?extraFig(k,'xf2'+k):'');
  var intro=T.m?(($('#'+k+' .tb > p')||{}).textContent||''):g.s,ideas=T.m?'':'<h4>Key ideas</h4><ol>'+g.c.map(function(c){return '<li>'+esc(c)+'</li>'}).join('')+'</ol>';
  gp.innerHTML=head([],'',T.title)+
   '<div class="vbox">'+vidHTML(k)+'</div><h4>Overall concept</h4><p>'+esc(intro.replace(/^Introduction\.\s*/,''))+'</p>'+(w&&w.sec[0]?'<div class="wiki-intro">'+paras(w.sec[0])+credit+'</div>':'')+ideas+
   '<h4>Mind map</h4><div class="mmwrap"></div>'+fig+bdBlock(k,a)+
   (T.m?'<p><a class="bigbtn" href="'+T.href+'-mod">Open the full module with its interactive lab →</a></p>':'')+
   (w&&w.sec.length>1?'<h4>Components of this topic</h4><p class="note">Pick a component for its own page, or use the row of tabs above.</p>'+compCards(function(i){return T.href+'-s'+i},w.sec,1):'')+'<div id="morev"></div>'+endBox(k)+pager(a,k);store.set('last',k);moreVideos(k);
  if(g){drawGuideFig(k);drawExtra(k,'xf2'+k)}mmTree($('#gpage .mmwrap'),T.m?moduleTree(k):guideTree(k));return true}
 if(sub==='quiz'){if(!QUIZ[k])return false;gp.innerHTML=head([[T.href,T.title],['','Quiz']],'quiz',T.title+': quiz')+'<div class="quizbox">'+quizHTML(k)+'</div>'+pagerLinks(null,null,[T.href,T.title]);return true}
 if(sub==='full'){gp.innerHTML=head([[T.href,T.title],['','All notes']],'full',T.title+': all notes')+(g?'<h4>Overview</h4><p>'+esc(g.s)+'</p>':'')+'<div class="wiki">'+wikiHTML(k)+'</div>'+pagerLinks(null,null,[T.href,T.title]);return true}
 if(sub==='src'){var rd=g?'<ul>'+g.r.map(function(r){return '<li>'+esc(r)+'</li>'}).join('')+'</ul>':(function(){var d=sect(k),fr=$$('.tb h4',d).filter(function(h){return /further reading/i.test(h.textContent)})[0];return fr&&fr.nextElementSibling?fr.nextElementSibling.outerHTML:''})();
  gp.innerHTML=head([[T.href,T.title],['','Sources']],'src',T.title+': sources')+sourcesHTML(k,T.title,a,rd)+pagerLinks(null,null,[T.href,T.title]);return true}
 if(!w||!/^s[\d-]+$/.test(sub))return false;
 var path=sub.slice(1).split('-').map(Number),n=nodeAt(w,path);if(!n)return false;
 var href=function(p){return T.href+'-s'+p.join('-')},crumbs=[],deeper='';
 for(var i=1;i<=path.length;i++)crumbs.push([i<path.length?href(path.slice(0,i)):'',nodeAt(w,path.slice(0,i)).h]);
 for(var d=1;d<=path.length;d++){var par=nodeAt(w,path.slice(0,d));if(par.s&&par.s.length){var cc=d<path.length?path[d]:null,pp=path.slice(0,d);
   deeper+=row('l4','Inside '+par.h,[tabA(href(pp),'Overview',cc===null)].concat(par.s.map(function(c,j){return tabA(href(pp.concat([j])),c.h,cc===j)})))}}
 var sib=path.length===1?w.sec:nodeAt(w,path.slice(0,-1)).s,last=path[path.length-1],lo=path.length===1?1:0,base=path.slice(0,-1);
 var prev=last-1>=lo&&sib[last-1]?[href(base.concat([last-1])),sib[last-1].h]:null,next=sib[last+1]?[href(base.concat([last+1])),sib[last+1].h]:null,
  up=path.length===1?[T.href,T.title]:[href(base),nodeAt(w,base).h];
 gp.innerHTML=crumb(cr.concat(crumbs))+'<p class="xcat">'+esc(T.title)+'</p><h2 class="sec-h">'+esc(n.h)+'</h2>'+topicRow(k,'s'+path[0])+deeper+areaRow(a,k)+paras(n)+
  (n.s&&n.s.length?'<h4>Parts of this component</h4>'+compCards(function(j){return href(path.concat([j]))},n.s,0)+'<h4>All parts in detail</h4>'+n.s.map(function(c){return '<div class="wsub"><h5>'+esc(c.h)+'</h5>'+paras(c)+(c.s||[]).map(function(x){return '<div class="wsub"><h5>'+esc(x.h)+'</h5>'+paras(x)+'</div>'}).join('')+'</div>'}).join(''):'')+credit+pagerLinks(prev,next,up);
 return true}
function renderModule(id){var d=sect(id),a=areaOf(id);if(!d||!a)return false;lastArea=a;var T=topicInfo(id);
 $$('#topics .topic').forEach(function(t){t.style.display=t===d?'':'none'});d.open=true;
 sect('dhead').innerHTML=crumb([['#home','Home'],['#area-'+a,NAV[a].short],[T.href,T.title],['','Full module']])+'<h2 class="sec-h">'+esc(T.title)+'</h2>'+topicRow(id,'mod')+areaRow(a,id);
 sect('dfoot').innerHTML=endBox(id)+pagerLinks(null,null,[T.href,T.title+' overview']);
 var vb=$('.vbox',d);if(vb&&!vb.dataset.done){vb.innerHTML=vidHTML(id);vb.dataset.done=1}return true}
function route(){var h=decodeURIComponent(location.hash.slice(1));pageMode=false;
 var m=h.match(/^(x-[a-z]+|t-[a-z]+)(?:-(mod|full|src|quiz|s[\d-]+))?$/);
 if(m&&!NOTES){sect('gpage').innerHTML='<p class="note" style="padding:20px">Loading…</p>';showOnly(['gpage']);loadNotes().then(route);return}
 if(!h||h==='home'){renderHome();showOnly(['hero','homebox']);setTab('home')}
 else if(h==='learn'){showOnly(['learn']);setTab('learn')}
 else if(h==='videos'){renderVideos();showOnly([h]);setTab(h)}
 else if(h==='progress'){renderProgress();showOnly([h]);setTab(h)}
 else if(h==='books'||h.indexOf('book-')===0){renderBooks(h);showOnly(['gpage']);setTab('books')}
 else if(h==='more'){renderMore();showOnly([h]);setTab(h)}
 else if(h==='bangladesh'){renderBd();showOnly(['areapage']);setTab(h)}
 else if(/^area-[A-J]$/.test(h)){renderArea(h.slice(5));showOnly(['areapage']);setTab(h)}
 else if(m&&m[2]==='mod'&&renderModule(m[1])){pageMode=true;showOnly(['topics']);setTab('area-'+lastArea)}
 else if(m&&m[2]!=='mod'&&(GD[m[1].slice(2)]&&m[1].indexOf('x-')===0||m[1].indexOf('t-')===0&&sect(m[1]))&&renderTopic(m[1].indexOf('x-')===0?m[1].slice(2):m[1],m[2]||'')){showOnly(['gpage']);setTab('area-'+lastArea)}
 else if(['paths','glossary','library','guide','reading','topics'].indexOf(h)>=0){if(h==='topics'){$$('#topics .topic').forEach(function(t){t.style.display=''});sect('dhead').innerHTML='';sect('dfoot').innerHTML=''}showOnly([h]);setTab(h)}
 else{var e=sect(h),s=e&&e.closest('section');if(s&&SECTS.indexOf(s.id)>=0){showOnly([s.id]);setTab(s.id);setTimeout(function(){e.scrollIntoView()},20);return}renderHome();showOnly(['hero','homebox']);setTab('home')}
 document.body.classList.toggle('pm',pageMode);window.scrollTo({top:0,behavior:'instant'});closeBrowse();$$('.lrow .chips').forEach(centerCur)}
/* rows of tabs inside Glossary, Paths and About */
(function(){var gl=sect('gl');if(gl){var L={};$$('.gi b',gl).forEach(function(b){L[b.textContent.trim()[0].toUpperCase()]=1});
  var r=document.createElement('div');r.innerHTML=row('l2','Jump to letter',['<a class="chip cur" href="#glossary" data-l="">All</a>'].concat(Object.keys(L).sort().map(function(x){return '<a class="chip" href="#glossary" data-l="'+x+'">'+x+'</a>'})));gl.parentNode.insertBefore(r.firstChild,gl);
  $$('#glossary .lrow .chip').forEach(function(c){c.addEventListener('click',function(e){e.preventDefault();var l=c.dataset.l;$$('#glossary .lrow .chip').forEach(function(x){x.classList.toggle('cur',x===c)});$$('.gi',gl).forEach(function(i){i.style.display=!l||$('b',i).textContent.trim()[0].toUpperCase()===l?'':'none'})})})}
 ['paths','guide'].forEach(function(id){var s=sect(id);if(!s)return;var hs=$$('h3',s);if(hs.length<2)return;hs.forEach(function(h,i){h.id=h.id||id+'-p'+i});
  var r=document.createElement('div');r.innerHTML=row('l2',id==='paths'?'Choose a path':'Sections',hs.map(function(h){return '<a class="chip" href="#'+h.id+'">'+esc(h.textContent)+'</a>'}));var first=$('.sec-sub',s)||$('h2',s);first.insertAdjacentElement('afterend',r.firstChild)})})();
/* keep a module open while it is shown as its own page */
$$('#topics .topic > summary').forEach(function(s){s.addEventListener('click',function(e){if(pageMode&&!e.target.closest('button'))e.preventDefault()})});
/* browse menu (all areas and topics) */
function openBrowse(){sect('browse').classList.add('open');document.body.style.overflow='hidden';var f=sect('bq');if(f){f.value='';filterBrowse('');f.focus()}}
function closeBrowse(){var b=sect('browse');if(b&&b.classList.contains('open')){b.classList.remove('open');document.body.style.overflow=''}}
function filterBrowse(q){var h=searchAll(q);sect('bres').innerHTML=h;sect('ball').hidden=!!h}
(function(){var b=sect('browse');b.innerHTML='<div class="bhead"><strong>Search and browse</strong><button type="button" id="bclose" aria-label="Close menu">✕</button></div><input id="bq" type="search" placeholder="Search topics, terms, videos, sources" aria-label="Search the hub"><div id="bres" class="sres"></div><div id="ball">'+
 Object.keys(NAV).map(function(a){var A=NAV[a];return '<details><summary>'+esc(A.t)+' <span>'+A.items.length+'</span></summary><ul><li><a href="#area-'+a+'"><b>Open the '+esc(A.short)+' page</b></a></li>'+A.items.map(function(it){return '<li><a href="'+itemHref(it)+'">'+esc(it.t)+(it.m?' <em>module</em>':'')+'</a></li>'}).join('')+'</ul></details>'}).join('')+
 '<ul class="bmore"><li><a href="#books">Books</a></li><li><a href="#glossary">Glossary</a></li><li><a href="#library">Library</a></li><li><a href="#paths">Learning paths</a></li><li><a href="#reading">My reading list</a></li><li><a href="#progress">My progress</a></li><li><a href="#videos">Video library</a></li><li><a href="#guide">About and roadmap</a></li></ul></div>';
 sect('bclose').onclick=closeBrowse;sect('bq').addEventListener('input',function(){filterBrowse(this.value)});
 $$('.browse-btn').forEach(function(x){x.addEventListener('click',openBrowse)});
 document.addEventListener('keydown',function(e){if(e.key==='Escape')closeBrowse()});
 b.addEventListener('click',function(e){if(e.target.closest('a'))closeBrowse()})})();
/* video holder inside each full module, after its mind map */
$$('#topics .topic').forEach(function(t){var v=document.createElement('div');v.className='vbox';var after=$('.mmbox',t)||$('.tb > p',t);if(after)after.insertAdjacentElement('afterend',v);else $('.tb',t).prepend(v)});
loadNotes();initCloud();
window.addEventListener("hashchange",route);
route();
