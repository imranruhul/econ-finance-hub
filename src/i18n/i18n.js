<script>
/* English / Bangla switch. Bangla text lives in bn.json beside the page: t = plain strings (data, labels), h = HTML blocks, r = patterns for sentences with numbers. */
(function(){
 var L='en';try{L=localStorage.getItem('hubLang')||'en'}catch(e){}
 var D=null;
 if(L==='bn'){try{var x=new XMLHttpRequest();x.open('GET','bn.json',false);x.send(null);if(x.status===200||x.status===0&&x.responseText)D=JSON.parse(x.responseText)}catch(e){D=null}}
 if(!D)L='en';
 window.HUB_LANG=L;
 var root=document.documentElement;root.setAttribute('data-lang',L);if(L==='bn')root.lang='bn';
 var btn=document.getElementById('langBtn');
 if(btn){btn.textContent=L==='bn'?'English':'বাংলা';btn.setAttribute('lang',L==='bn'?'en':'bn');btn.setAttribute('aria-label',L==='bn'?'Read in English':'বাংলায় পড়ুন');
  btn.addEventListener('click',function(){try{localStorage.setItem('hubLang',L==='bn'?'en':'bn')}catch(e){}location.reload()})}
 if(L!=='bn')return;
 var T=D.t||{},H=D.h||{},R=(D.r||[]).map(function(p){return [new RegExp(p[0]),p[1],p[2]]}),HR=(D.hr||[]).map(function(p){return [new RegExp(p[0]),p[1]]});
 var BD='০১২৩৪৫৬৭৮৯';function bd(s){return s.replace(/[0-9]/g,function(d){return BD[d]})}
 function norm(s){return s.replace(/\s+/g,' ').trim()}
 function tr(s){if(typeof s!=='string')return s;var k=norm(s);if(T[k]!==undefined)return T[k];var o=k;for(var i=0;i<R.length;i++)if(R[i][0].test(o)){o=o.replace(R[i][0],R[i][1]);if(R[i][2])o=bd(o)}return o===k?s:o}
 window.HUB_T=tr;
 /* data objects: replace every string that has a translation, in place */
 function td(o,seen){if(!o||typeof o!=='object')return o;seen=seen||[];if(seen.indexOf(o)>=0)return o;seen.push(o);
  Object.keys(o).forEach(function(k){var v=o[k];if(typeof v==='string'){var n=norm(v);if(T[n]!==undefined)o[k]=T[n]}else if(v&&typeof v==='object')td(v,seen)});return o}
 window.HUB_TD=function(o){return td(o)};
 /* Wikipedia notes: headings, overview text, mind-map branches */
 window.HUB_TNP=function(j){var x=window.fetch?fetch('bn-notes.json').then(function(r){return r.ok?r.json():{t:{}}}):Promise.resolve({t:{}});return x.catch(function(){return {t:{}}}).then(function(n){Object.keys(n.t||{}).forEach(function(k){if(T[k]===undefined)T[k]=n.t[k]});return window.HUB_TN(j)})};
 window.HUB_TN=function(j){Object.keys(j||{}).forEach(function(k){var w=j[k];
   (function sec(a){(a||[]).forEach(function(s){if(s.h)s.h=tr(s.h);s.p=(s.p||[]).map(tr);s.l=(s.l||[]).map(tr);sec(s.s)})})(w.sec);
   (function mm(a){(a||[]).forEach(function(b){if(b.t)b.t=tr(b.t);mm(b.c)})})(w.mm)});return j};
 /* chart labels inside the interactive labs */
 window.HUB_TL=function(o){o.xl=tr(o.xl);o.yl=tr(o.yl);o.title=tr(o.title);(o.lines||[]).forEach(function(l){if(l.label)l.label=tr(l.label)});(o.dots||[]).forEach(function(d){if(d.t)d.t=tr(d.t)});return o};
 /* page text: a block whose whole HTML has a translation is replaced; otherwise look inside it */
 var DONE=window.WeakSet?new WeakSet():{has:function(){return false},add:function(){}};
 var SKIP={SCRIPT:1,STYLE:1,INPUT:1,TEXTAREA:1,SELECT:1,IFRAME:1,NOSCRIPT:1};
 function attrs(el){['placeholder','aria-label','title'].forEach(function(a){var v=el.getAttribute&&el.getAttribute(a);if(v){var n=tr(v);if(n!==v)el.setAttribute(a,n)}})}
 function tx(el){if(!el||el.nodeType!==1||SKIP[el.tagName]){if(el&&el.nodeType===1&&el.tagName==='INPUT')attrs(el);return}
  if(el.hasAttribute('data-notr')||DONE.has(el))return;attrs(el);
  if(el.textContent.length<8000){var k=norm(el.innerHTML);if(H[k]!==undefined){if(H[k]!==k)el.innerHTML=H[k];DONE.add(el);return}for(var i=0;i<HR.length;i++)if(HR[i][0].test(k)){el.innerHTML=k.replace(HR[i][0],HR[i][1]);DONE.add(el);return}}
  if(!el.firstElementChild){var t=el.textContent,n=tr(t);if(n!==t&&norm(n)!==norm(t))el.textContent=n;return}
  for(var c=el.firstChild;c;){var nx=c.nextSibling;if(c.nodeType===1)tx(c);else if(c.nodeType===3&&/[A-Za-z]/.test(c.nodeValue)){var v=c.nodeValue,m=tr(v);if(m!==v&&norm(m)!==norm(v))c.nodeValue=v.match(/^\s*/)[0]+m+v.match(/\s*$/)[0]}c=nx}}
 window.HUB_TX=tx;
 tx(document.body);
 var busy=false;
 new MutationObserver(function(ms){if(busy)return;busy=true;try{ms.forEach(function(m){
   if(m.type==='characterData'){var p=m.target.parentNode;if(p&&p.nodeType===1&&!p.firstElementChild)tx(p);return}
   for(var i=0;i<m.addedNodes.length;i++){var n=m.addedNodes[i];if(n.nodeType===1)tx(n);else if(n.nodeType===3&&n.parentNode&&n.parentNode.nodeType===1)tx(n.parentNode)}})}finally{busy=false}})
  .observe(document.body,{childList:true,subtree:true,characterData:true});
})();
</script>
