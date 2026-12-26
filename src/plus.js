/* ---------- progress: kept in this browser, and per signed-in viewer inside Claude ---------- */
var PROG=store.get('prog',{}),cloud=null,remote={},busy=false;
function mergeProg(a,b){var o={};[a,b].forEach(function(s){Object.keys(s||{}).forEach(function(k){var x=s[k]||{},y=o[k]||(o[k]={});['b','n','r'].forEach(function(f){if(x[f]!=null&&(y[f]==null||x[f]>y[f]))y[f]=x[f]})})});return o}
function ahead(a,b){return Object.keys(a).some(function(k){return ['b','n','r'].some(function(f){return a[k][f]!=null&&!(b[k]&&b[k][f]>=a[k][f])})})}
function pushProg(){if(!cloud||busy||!ahead(PROG,remote))return;busy=true;var sent=mergeProg(PROG,{});
 cloud.set({p:sent}).then(function(){remote=mergeProg(remote,sent);busy=false;pushProg()},function(){busy=false})}
function saveProg(k,p){var x={};x[k]=p;PROG=mergeProg(PROG,x);store.set('prog',PROG);pushProg()}
function initCloud(){if(!window.claude||!window.claude.use)return;Promise.all([window.claude.use('db'),window.claude.use('user')]).then(function(c){if(!c[0]||!c[1])return;
 return c[1].id().then(function(id){if(!id)return;var ref=c[0].doc('data/users/'+id+'/progress');
  ref.onSnapshot(function(s){if(s.exists){remote=mergeProg({},s.data().p);PROG=mergeProg(PROG,remote);store.set('prog',PROG)}
   if(!(s.metadata&&s.metadata.fromCache)){cloud=ref;pushProg()}if(location.hash==='#progress')renderProgress();renderHome()},function(){})})}).catch(function(){})}
function levelOf(k){var b=(PROG[k]||{}).b;return b==null?'':b>=80?'Mastered':b>=50?'Familiar':'Started'}
function titleOf(k){for(var a in NAV){var i=NAV[a].items.filter(function(x){return x.k===k})[0];if(i)return i.t}return k}
function hrefOf(k){return '#'+(k.indexOf('t-')===0?k:'x-'+k)}
function allKeys(){var s={};Object.keys(NAV).forEach(function(a){NAV[a].items.forEach(function(i){s[i.k]=1})});return Object.keys(s)}
function bar(n,d){var p=d?Math.round(n/d*100):0;return '<div class="pbar" role="img" aria-label="'+n+' of '+d+'"><i style="width:'+p+'%"></i></div>'}
function renderProgress(){var ks=allKeys(),q=Object.keys(QUIZ),m=q.filter(function(k){return levelOf(k)==='Mastered'}).length,rd=ks.filter(function(k){return (PROG[k]||{}).r}).length,
 todo=q.filter(function(k){return PROG[k]&&PROG[k].b!=null&&PROG[k].b<80}).sort(function(a,b){return PROG[a].b-PROG[b].b});
 sect('progress').innerHTML='<h2 class="sec-h">My progress</h2><p class="sec-sub">A quiz score of 80% or more counts as mastered. '+(cloud?'Your progress is saved to your Claude account.':'Your progress is saved in this browser.')+'</p>'+
 '<div class="ptiles"><div><b>'+m+' of '+q.length+'</b><span>quizzes mastered</span>'+bar(m,q.length)+'</div><div><b>'+rd+' of '+ks.length+'</b><span>topics marked as read</span>'+bar(rd,ks.length)+'</div></div>'+
 (todo.length?'<h3>Practise these next</h3><ul class="plist">'+todo.map(function(k){return '<li><a href="'+hrefOf(k)+'-quiz">'+esc(titleOf(k))+'</a><span>best score '+PROG[k].b+'%</span></li>'}).join('')+'</ul>':'')+
 '<h3>By subject area</h3><ul class="plist">'+Object.keys(NAV).map(function(a){var it=NAV[a].items,n=it.filter(function(i){return (PROG[i.k]||{}).r}).length;return '<li><a href="#area-'+a+'">'+esc(NAV[a].short)+'</a><span>'+n+' of '+it.length+' read</span>'+bar(n,it.length)+'</li>'}).join('')+'</ul>'+
 '<h3>All quizzes</h3><ul class="plist">'+q.map(function(k){return '<li><a href="'+hrefOf(k)+'-quiz">'+esc(titleOf(k))+'</a><span>'+(levelOf(k)?levelOf(k)+' · '+PROG[k].b+'%':'Not started')+'</span></li>'}).join('')+'</ul>'}
function renderHome(){var l=store.get('last',null),q=Object.keys(QUIZ),m=q.filter(function(k){return levelOf(k)==='Mastered'}).length;
 var T=[['#learn','Learn','Ten fields, from foundations to ideas and history'],['#area-C','Public finance','Budget cycle, MTBF, fiscal rules, revenue, debt, PFM and SOEs, with a FEEM path'],['#bangladesh','Bangladesh in practice','Every Bangladesh topic across the ten areas'],['#videos','Videos','Lessons you can filter by topic, level and length'],['#progress','My progress',m+' of '+q.length+' quizzes mastered'],['#more','Reference','Glossary, library, paths, saved modules and labs']];
 sect('homebox').innerHTML=fieldGrid()+(l&&titleOf(l)!==l?'<a class="cont" href="'+hrefOf(l)+'"><span>Continue</span><b>'+esc(titleOf(l))+'</b></a>':'')+'<div class="tiles">'+T.map(function(t){return '<a href="'+t[0]+'"><b>'+t[1]+'</b><span>'+t[2]+'</span></a>'}).join('')+'</div>'}
function renderMore(){sect('more').innerHTML='<h2 class="sec-h">Reference</h2><div class="tiles">'+[['#glossary','Glossary','Plain definitions, by letter'],['#library','Library','Data, journals, courses and channels'],['#paths','Learning paths','Ordered routes, including FEEM'],['#reading','Saved modules','Your reading list'],['#progress','My progress','Quiz scores and topics read'],['#guide','About','How the hub is built and kept accurate']].map(function(t){return '<a href="'+t[0]+'"><b>'+t[1]+'</b><span>'+t[2]+'</span></a>'}).join('')+'</div>'+
 '<h3>Interactive labs</h3><ul class="plist two">'+$$('#topics .topic').filter(function(t){return $('.lab[data-w]',t)}).map(function(t){return '<li><a href="#'+t.id+'-mod">'+esc($('.lab .lt',t).textContent.replace(/^Interactive lab: /,'').replace(/^./,function(c){return c.toUpperCase()}))+'</a></li>'}).join('')+'</ul>'}

/* ---------- scored quizzes ---------- */
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function quizHTML(k){var p=PROG[k]||{};return '<p class="lead">'+QUIZ[k].length+' questions.'+(p.b!=null?' Best score so far: '+p.b+'%.':' Score 80% or more to master this module.')+'</p><form class="quiz" data-k="'+k+'">'+
 QUIZ[k].map(function(q,i){return '<fieldset data-i="'+i+'"><legend>'+(i+1)+'. '+esc(q[0])+'</legend>'+shuffle(q[1].map(function(o,j){return j})).map(function(j){return '<label><input type="radio" name="q'+i+'" value="'+j+'"><span>'+esc(q[1][j])+'</span></label>'}).join('')+'<p class="why" hidden></p></fieldset>'}).join('')+
 '<div class="qend"><button class="bigbtn" type="submit">Check answers</button><p class="qres" role="status"></p></div></form>'}
document.addEventListener('submit',function(e){var fm=e.target;if(!fm.classList.contains('quiz'))return;e.preventDefault();var k=fm.dataset.k,Q=QUIZ[k],res=$('.qres',fm);
 if(fm.dataset.done){$('.quizbox').innerHTML=quizHTML(k);$('.quizbox').scrollIntoView();return}
 var un=Q.filter(function(q,i){return !$('input[name=q'+i+']:checked',fm)}).length;if(un){res.textContent='Answer '+un+' more question'+(un>1?'s':'')+' first.';return}
 var ok=0;Q.forEach(function(q,i){var fs=$('fieldset[data-i="'+i+'"]',fm),v=+$('input:checked',fs).value,w=$('.why',fs);if(v===q[2])ok++;
  $$('label',fs).forEach(function(l){var x=+$('input',l).value;l.classList.toggle('right',x===q[2]);l.classList.toggle('wrong',x===v&&v!==q[2]);$('input',l).disabled=true});
  w.hidden=false;w.innerHTML='<b>'+(v===q[2]?'Correct.':'Not quite. The answer is “'+esc(q[1][q[2]])+'”.')+'</b> '+esc(q[3])});
 var pc=Math.round(ok/Q.length*100);saveProg(k,{b:pc,n:((PROG[k]||{}).n||0)+1});fm.dataset.done=1;$('button',fm).textContent='Try again';
 res.innerHTML='<b>'+ok+' of '+Q.length+' correct ('+pc+'%).</b> '+(pc>=80?'Module mastered.':'Score 80% to master it.')+' <a href="#progress">See my progress</a>'});
document.addEventListener('click',function(e){var b=e.target.closest('.readbtn');if(!b)return;saveProg(b.dataset.k,{r:1});b.textContent='Marked as read';b.disabled=true});
function endBox(k){var r=(PROG[k]||{}).r;return '<div class="endbox"><button class="readbtn" type="button" data-k="'+k+'"'+(r?' disabled':'')+'>'+(r?'Marked as read':'Mark as read')+'</button>'+(QUIZ[k]?'<a class="bigbtn" href="'+hrefOf(k)+'-quiz">Take the quiz</a>':'')+'</div>'}

/* ---------- video library: videos.json is the only list to edit ---------- */
var VLIB=[],vlibP=fetch('videos.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){VLIB=j.filter(function(v){return /^[\w-]{11}$/.test(v.id)})}).catch(function(){});
function secs(d){return String(d).split(':').reduce(function(a,b){return a*60+(+b)},0)}
function vAreas(v){var o={};v.topics.forEach(function(k){for(var a in NAV)if(NAV[a].items.some(function(i){return i.k===k}))o[a]=1});return Object.keys(o)}
function frame(id,t,auto){return '<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?rel=0&playsinline=1'+(auto?'&autoplay=1':'')+'" title="'+esc(t)+'" referrerpolicy="strict-origin-when-cross-origin" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen loading="lazy"></iframe>'}
function vCard(v){var meta='<span class="vm">'+esc(v.source)+' · '+esc(v.duration)+' · '+esc(v.level)+'</span>',in_='<b>'+esc(v.title)+'</b>'+meta+(v.why?'<span>'+esc(v.why)+'</span>':'');
 return '<li>'+(EMBED?'<button type="button" class="vgo" data-id="'+v.id+'">'+in_+'<em>Play here</em></button>':'<a class="vgo" href="https://www.youtube.com/watch?v='+v.id+'" target="_blank" rel="noopener">'+in_+'<em>Watch on YouTube</em></a>')+
 '<div class="vtags">'+v.topics.slice(0,3).map(function(k){return '<a href="'+hrefOf(k)+'">'+esc(titleOf(k))+'</a>'}).join('')+'</div></li>'}
function moreVideos(k){var box=$('#morev');if(!box)return;vlibP.then(function(){if(!box.isConnected)return;var L=VLIB.filter(function(v){return v.topics.indexOf(k)>=0&&!(VIDS[k]&&VIDS[k].id===v.id)});if(L.length)box.innerHTML='<h4>More videos on this topic</h4><div class="vframe vstage" hidden></div><ul class="vgrid">'+L.map(vCard).join('')+'</ul>'})}
document.addEventListener('click',function(e){var b=e.target.closest('button.vgo');if(!b)return;var v=VLIB.filter(function(x){return x.id===b.dataset.id})[0],s=$('.vstage',b.closest('section'));s.hidden=false;s.innerHTML=frame(v.id,v.title,1);s.scrollIntoView({block:'center'})});
function renderVideos(){var S=sect('videos');if(!S.dataset.on){S.dataset.on=1;
 var sel=function(id,l,o){return '<label>'+l+'<select id="'+id+'"><option value="">All</option>'+o.map(function(x){return '<option value="'+esc(x[0])+'">'+esc(x[1])+'</option>'}).join('')+'</select></label>'};
 S.innerHTML='<h2 class="sec-h">Video library</h2><p class="sec-sub">'+(EMBED?'Choose a lesson and it plays on this page.':'Claude does not allow outside video players in its pages, so lessons open on YouTube. To add one, comment here with a YouTube link.')+'</p><div class="vframe vstage" hidden></div><div class="vfilt"></div><p class="note" id="vcount" role="status">Loading videos…</p><ul class="vgrid" id="vgrid"></ul>';
 vlibP.then(function(){if(!VLIB.length){$('#vcount').textContent='The video list did not load. Reload the page to try again.';return}
  var src={};VLIB.forEach(function(v){src[v.source]=1});
  $('.vfilt',S).innerHTML='<label class="wide">Search<input id="vq" type="search" placeholder="Title, source or topic"></label>'+sel('va','Subject',Object.keys(NAV).map(function(a){return [a,NAV[a].short]}))+sel('vl','Level',[['Beginner','Beginner'],['Intermediate','Intermediate'],['Advanced','Advanced']])+sel('vd','Length',[['s','Under 5 minutes'],['m','5 to 15 minutes'],['l','Over 15 minutes']])+sel('vs','Source',Object.keys(src).sort().map(function(x){return [x,x]}));
  $('.vfilt',S).addEventListener('input',drawVideos);drawVideos()})}}
function drawVideos(){var g=function(i){return $('#'+i).value},q=g('vq').trim().toLowerCase(),L=VLIB.filter(function(v){var s=secs(v.duration);
  return (!g('va')||vAreas(v).indexOf(g('va'))>=0)&&(!g('vl')||v.level===g('vl'))&&(!g('vs')||v.source===g('vs'))&&(!g('vd')||(g('vd')==='s'?s<300:g('vd')==='m'?s>=300&&s<=900:s>900))&&(!q||(v.title+' '+v.source+' '+v.topics.map(titleOf).join(' ')).toLowerCase().indexOf(q)>=0)})
  .sort(function(a,b){return a.added<b.added?1:a.added>b.added?-1:0});
 $('#vcount').textContent=L.length?L.length+' video'+(L.length>1?'s':''):'No video matches. Clear a filter to see more.';$('#vgrid').innerHTML=L.map(vCard).join('')}

/* ---------- one search for everything ---------- */
function searchAll(q){q=q.trim().toLowerCase();if(q.length<2)return '';
 var has=function(s){return s.toLowerCase().indexOf(q)>=0},by=function(a,b){return has(b.t)-has(a.t)},grp=function(t,L,n){return L.length?'<h4>'+t+'</h4><ul>'+L.slice(0,n).map(function(x){return '<li><a href="'+x.h+'"'+(x.o?' target="_blank" rel="noopener"':'')+'>'+esc(x.t)+(x.d?'<span>'+esc(cutTxt(x.d,130))+'</span>':'')+'</a></li>'}).join('')+'</ul>':''};
 var M=idx.filter(function(t){return t.text.indexOf(q)>=0}).map(function(t){return {t:t.title,h:'#'+t.id}}).sort(by),
  G=GUIDES.filter(function(g){return has(g.t+' '+g.s+' '+g.c.join(' ')+' '+(g.b||'')+' '+g.r.join(' '))}).map(function(g){return {t:g.t,h:'#x-'+g.k,d:g.s}}).sort(by),
  D=$$('#gl .gi').filter(function(g){return has(g.textContent)}).map(function(g){return {t:$('b',g).textContent,d:$('span',g).textContent,h:'#glossary'}}).sort(by),
  V=VLIB.filter(function(v){return has(v.title+' '+v.source)}).map(function(v){return {t:v.title,d:v.source+' · '+v.duration,h:'#videos'}}),
  R=$$('#lib tbody tr').filter(function(r){return has(r.textContent)}).map(function(r){return {t:r.cells[0].textContent,d:r.cells[3].textContent,h:$('a',r)?$('a',r).href:'#library',o:!!$('a',r)}});
 return grp('Modules',M,8)+grp('Study guides',G,12)+grp('Glossary',D,6)+grp('Videos',V,6)+grp('Library',R,6)||'<p class="note">Nothing matches. Try a broader word.</p>'}
$('#q').addEventListener('input',function(){var h=searchAll(this.value),b=$('#qres');b.innerHTML=h;b.style.display=h?'block':'none'});
