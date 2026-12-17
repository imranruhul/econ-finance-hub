/* ---------- study guides, mind maps, figures ---------- */
var AREAS={A:'A · Foundations',B:'B · Fields & Branches',C:'C · Macroeconomic Analysis',D:'D · Finance',E:'E · Schools of Thought',F:'F · Quantitative Methods',G:'G · Indicators & Data',H:'H · Bangladesh Economy',I:'I · International & Global'};
var GD={};GUIDES.forEach(function(g){GD[g.k]=g});
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
function wrapTxt(s,n){var w=s.split(' '),L=[],c='';w.forEach(function(x){if((c+' '+x).trim().length>n&&c){L.push(c);c=x}else c=(c+' '+x).trim()});if(c)L.push(c);return L.slice(0,3)}
var PAL=['--c1','--c2','--c3','--c4','--gold','--accent'];
function mindmap(title,items){
 var W=600,H=380,cx=300,cy=190,ink=css('--ink'),bg=css('--surface');
 var s='<svg class="chart mm" viewBox="0 0 '+W+' '+H+'" role="img" aria-label="Mind map: '+esc(title)+'">';
 var n=items.length,pos=[];
 items.forEach(function(t,i){var a=-Math.PI/2+i*2*Math.PI/n;pos.push([cx+Math.cos(a)*215,cy+Math.sin(a)*135])});
 pos.forEach(function(p,i){s+='<path d="M'+cx+' '+cy+' Q'+((cx+p[0])/2)+' '+(cy)+' '+p[0]+' '+p[1]+'" fill="none" stroke="'+css(PAL[i%6])+'" stroke-width="3"/>'});
 pos.forEach(function(p,i){var L=wrapTxt(items[i],18),h=16+L.length*15,w=150;
  s+='<rect x="'+(p[0]-w/2)+'" y="'+(p[1]-h/2)+'" width="'+w+'" height="'+h+'" rx="10" fill="'+bg+'" stroke="'+css(PAL[i%6])+'" stroke-width="2.5"/>';
  L.forEach(function(l,j){s+='<text x="'+p[0]+'" y="'+(p[1]-h/2+20+j*15)+'" text-anchor="middle" font-size="12.5" fill="'+ink+'">'+esc(l)+'</text>'})});
 var T=wrapTxt(title.replace(/^Bangladesh: /,''),16),th=24+T.length*17;
 s+='<rect x="'+(cx-95)+'" y="'+(cy-th/2)+'" width="190" height="'+th+'" rx="'+(th/2)+'" fill="'+css('--brand')+'"/>';
 T.forEach(function(l,j){s+='<text x="'+cx+'" y="'+(cy-th/2+26+j*17)+'" text-anchor="middle" font-size="14" font-weight="700" fill="'+bg+'">'+esc(l)+'</text>'});
 return s+'</svg>'}
function rng(seed){return function(){seed=(seed*1664525+1013904223)%4294967296;return seed/4294967296}}
function gauss(r){var u=r()||1e-9,v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)}
var FIGS={
cost:{cap:'Short-run cost curves (schematic): MC cuts AVC and ATC at their minimum points. Illustrative cost function TC = 50 + 10q − 2q² + 0.2q³.',d:function(el){var q=range(0.6,10,60);plot(el,{x0:0,x1:10,y0:0,y1:40,xl:'Output q',yl:'Cost per unit',lines:[{pts:q.map(function(x){return [x,10-4*x+0.6*x*x]}),c:'--c2',label:'Marginal cost'},{pts:q.map(function(x){return [x,10-2*x+0.2*x*x]}),c:'--c1',label:'Average variable cost'},{pts:q.map(function(x){return [x,10-2*x+0.2*x*x+50/x]}),c:'--c3',label:'Average total cost'}]})}},
monopoly:{cap:'Monopoly vs competition (schematic): demand P = 100 − Q, MC = 20. The monopolist sets MR = MC (Q = 40, P = 60); competition would give Q = 80, P = 20.',d:function(el){var q=range(0,100,20);plot(el,{x0:0,x1:100,y0:0,y1:110,xl:'Quantity',yl:'Price',lines:[{pts:q.map(function(x){return [x,100-x]}),c:'--c1',label:'Demand'},{pts:q.map(function(x){return [x,100-2*x]}),c:'--c4',label:'Marginal revenue'},{pts:[[0,20],[100,20]],c:'--c2',label:'Marginal cost'}],dots:[{x:40,y:60,c:'--red',t:'Monopoly'},{x:80,y:20,c:'--c3',t:'Competitive'}]})}},
hotelling:{cap:'Hotelling rule (schematic): the net price of an exhaustible resource rises at the rate of interest, here 5% a year.',d:function(el){var t=range(0,30,30);plot(el,{x0:0,x1:30,y0:0,y1:50,xl:'Years',yl:'Net resource price',lines:[{pts:t.map(function(x){return [x,10*Math.pow(1.05,x)]}),c:'--c2',label:'Price rising at r = 5%'}]})}},
phillips:{cap:'Expectations-augmented Phillips curves (schematic): each short-run curve holds expected inflation fixed; in the long run the curve is vertical at the natural rate (5% here).',d:function(el){var u=range(1,10,20);plot(el,{x0:0,x1:10,y0:-2,y1:12,xl:'Unemployment rate (%)',yl:'Inflation (%)',lines:[{pts:u.map(function(x){return [x,2-1.2*(x-5)]}),c:'--c1',label:'Short run, expected inflation 2%'},{pts:u.map(function(x){return [x,6-1.2*(x-5)]}),c:'--c2',label:'Short run, expected inflation 6%'},{pts:[[5,-5],[5,20]],c:'--c3',dash:1,label:'Long run (natural rate)'}]})}},
cycle:{cap:'Business cycle (schematic): actual output fluctuates around a rising trend; the gap between them is the output gap.',d:function(el){var t=range(0,24,96);plot(el,{x0:0,x1:24,y0:90,y1:175,xl:'Years',yl:'Real output (index)',lines:[{pts:t.map(function(x){return [x,100*Math.pow(1.02,x)]}),c:'--muted',dash:1,w:1.5,label:'Trend (potential)'},{pts:t.map(function(x){return [x,100*Math.pow(1.02,x)*(1+0.04*Math.sin(2*Math.PI*x/7))]}),c:'--c1',label:'Actual output'}]})}},
fan:{cap:'Forecast fan chart (schematic): uncertainty widens with the horizon. Bands show roughly 50% and 90% ranges around the central forecast.',d:function(el){var r=rng(7),h=[],v=4;for(var i=0;i<=10;i++){v+=gauss(r)*0.4;h.push([i,v])}var f=range(10,18,16),c=function(x){return v+0.1*(x-10)};
 plot(el,{x0:0,x1:18,y0:0,y1:9,xl:'Quarters',yl:'Growth (%)',lines:[{pts:f.map(function(x){return [x,c(x)+1.64*0.5*Math.sqrt(x-10)]}),c:'--c4',w:1.5,label:'90% band'},{pts:f.map(function(x){return [x,c(x)-1.64*0.5*Math.sqrt(x-10)]}),c:'--c4',w:1.5},{pts:f.map(function(x){return [x,c(x)+0.67*0.5*Math.sqrt(x-10)]}),c:'--c3',w:1.5,label:'50% band'},{pts:f.map(function(x){return [x,c(x)-0.67*0.5*Math.sqrt(x-10)]}),c:'--c3',w:1.5},{pts:h,c:'--c1',label:'History'},{pts:f.map(function(x){return [x,c(x)]}),c:'--c2',dash:1,label:'Central forecast'}]})}},
npv:{cap:'NPV profile (illustrative): a project costing 1,000 that pays 300 a year for 5 years. NPV falls as the discount rate rises; it is zero at the internal rate of return (about 15.2%).',d:function(el){var rs=range(0,0.3,60),npv=function(r){var s=-1000;for(var t=1;t<=5;t++)s+=300/Math.pow(1+r,t);return s};plot(el,{x0:0,x1:30,y0:-300,y1:550,xl:'Discount rate (%)',yl:'Net present value',lines:[{pts:rs.map(function(r){return [r*100,npv(r)]}),c:'--c1',label:'NPV'},{pts:[[0,0],[30,0]],c:'--muted',dash:1,w:1.5}],dots:[{x:15.24,y:0,c:'--c2',t:'IRR ≈ 15.2%'}]})}},
compound:{cap:'Compound interest (illustrative): 10,000 invested for 30 years. At 10% a year it roughly doubles every 7.2 years (rule of 72).',d:function(el){var t=range(0,30,30);plot(el,{x0:0,x1:30,y0:0,y1:180000,xl:'Years',yl:'Value',lines:[{pts:t.map(function(x){return [x,10000*Math.pow(1.10,x)]}),c:'--c2',label:'10% compound'},{pts:t.map(function(x){return [x,10000*Math.pow(1.05,x)]}),c:'--c1',label:'5% compound'},{pts:t.map(function(x){return [x,10000*(1+0.05*x)]}),c:'--muted',dash:1,label:'5% simple interest'}]})}},
option:{cap:'Option payoffs at expiry (illustrative): strike 100, premium 8. A call gains when the price ends above 108; a put gains when it ends below 92. Losses are limited to the premium.',d:function(el){var S=range(60,140,80);plot(el,{x0:60,x1:140,y0:-15,y1:40,xl:'Price of underlying at expiry',yl:'Profit',lines:[{pts:S.map(function(x){return [x,Math.max(x-100,0)-8]}),c:'--c1',label:'Long call'},{pts:S.map(function(x){return [x,Math.max(100-x,0)-8]}),c:'--c2',label:'Long put'},{pts:[[60,0],[140,0]],c:'--muted',dash:1,w:1.5}]})}},
laffer:{cap:'Laffer curve (schematic): revenue is zero at 0% and 100% tax rates. Where the peak lies depends on how strongly the tax base responds; here it is drawn at 50% only for illustration.',d:function(el){var t=range(0,1,50);plot(el,{x0:0,x1:100,y0:0,y1:30,xl:'Tax rate (%)',yl:'Revenue',lines:[{pts:t.map(function(x){return [x*100,100*x*(1-x)]}),c:'--c1',label:'Tax revenue'}],dots:[{x:50,y:25,c:'--c2',t:'Revenue-maximising rate'}]})}},
ols:{cap:'OLS regression (simulated data): the fitted line minimises the sum of squared vertical distances. True relationship y = 2 + 0.8x plus random noise.',d:function(el){var r=rng(3),xs=[],ys=[];for(var i=0;i<60;i++){var x=r()*10;xs.push(x);ys.push(2+0.8*x+gauss(r)*1.2)}var mx=xs.reduce(function(a,b){return a+b})/60,my=ys.reduce(function(a,b){return a+b})/60,sxy=0,sxx=0;xs.forEach(function(x,i){sxy+=(x-mx)*(ys[i]-my);sxx+=(x-mx)*(x-mx)});var b=sxy/sxx,a=my-b*mx;
 plot(el,{x0:0,x1:10,y0:0,y1:14,xl:'x',yl:'y',lines:[{pts:[[0,a],[10,a+10*b]],c:'--c2',label:'Fitted: y = '+a.toFixed(2)+' + '+b.toFixed(2)+'x'}],dots:xs.map(function(x,i){return {x:x,y:ys[i],c:'--c1',r:3}})})}},
ts:{cap:'Simulated series: a stationary AR(1) process keeps returning to its mean, while a random walk (unit root) wanders and has no fixed mean.',d:function(el){var r=rng(11),a=[],w=[],x=0,y=0;for(var t=0;t<=100;t++){x=0.5*x+gauss(r);y=y+gauss(r);a.push([t,x]);w.push([t,y])}plot(el,{x0:0,x1:100,y0:-15,y1:15,xl:'Time',yl:'Value',lines:[{pts:a,c:'--c1',w:1.6,label:'Stationary AR(1), ρ = 0.5'},{pts:w,c:'--c2',w:1.6,label:'Random walk'}]})}},
rd:{cap:'Regression discontinuity (simulated): units scoring 50 or more receive treatment; the jump in outcomes at the cut-off (here 5 points) estimates the effect.',d:function(el){var r=rng(5),d=[];for(var i=0;i<90;i++){var s=20+r()*60;d.push({x:s,y:10+0.3*s+(s>=50?5:0)+gauss(r)*2,c:s>=50?'--c2':'--c1',r:3})}plot(el,{x0:20,x1:80,y0:10,y1:45,xl:'Score (running variable)',yl:'Outcome',lines:[{pts:[[20,16],[50,25]],c:'--c1',label:'Fit below cut-off'},{pts:[[50,30],[80,39]],c:'--c2',label:'Fit above cut-off'},{pts:[[50,0],[50,50]],c:'--muted',dash:1,w:1.5}],dots:d})}}
};
function links(t,a){var q=encodeURIComponent(t.replace(/^Bangladesh: /,'Bangladesh ')),L=[
 ['Wikipedia','https://en.wikipedia.org/w/index.php?search='+q],
 ['Khan Academy','https://www.khanacademy.org/search?page_search_query='+q],
 ['MIT OpenCourseWare','https://ocw.mit.edu/search/?q='+q],
 ['Google Scholar (most-cited papers)','https://scholar.google.com/scholar?q='+q],
 ['IMF publications','https://www.google.com/search?q=site%3Aimf.org+'+q],
 ['World Bank Open Knowledge','https://www.google.com/search?q=site%3Aopenknowledge.worldbank.org+'+q],
 ['YouTube: MIT OCW, Khan, MRU lectures','https://www.youtube.com/results?search_query='+q+'+economics+lecture']];
 if(a==='D'||a==='G')L.splice(2,0,['Investopedia','https://www.investopedia.com/search?q='+q]);
 if(a==='H')L.unshift(['Bangladesh Bank, BBS and Finance Division','https://www.google.com/search?q=%28site%3Abb.org.bd+OR+site%3Abbs.gov.bd+OR+site%3Amof.gov.bd%29+'+encodeURIComponent(t.replace(/^Bangladesh: /,''))]);
 return '<ul class="xl-links">'+L.map(function(l){return '<li><a target="_blank" rel="noopener" href="'+l[1]+'">'+l[0]+'</a></li>'}).join('')+'</ul>'}
var dlg=$('#xd');
function openGuide(k,push){var g=GD[k];if(!g)return;
 var mods=(g.m||[]).map(function(id){var t=$('#'+id+' h3');return t?'<a href="#'+id+'" class="xmod">'+t.textContent+'</a>':''}).join(' · ');
 var h='<button class="xclose" type="button" aria-label="Close">✕</button><p class="xcat">'+AREAS[g.a]+' · Study guide</p><h2>'+esc(g.t)+'</h2>'+
 '<div class="g2"><div><h4>Overview</h4><p>'+esc(g.s)+'</p><h4>Key ideas to master</h4><ol>'+g.c.map(function(c){return '<li>'+esc(c)+'</li>'}).join('')+'</ol></div><div><h4>Mind map</h4>'+mindmap(g.t,g.c)+'</div></div>'+
 (g.f&&FIGS[g.f]?'<h4>Figure</h4><div id="xfig'+k+'"></div><p class="note">'+FIGS[g.f].cap+'</p>':'')+
 (g.b?'<h4>Bangladesh context</h4><p>'+esc(g.b)+'</p>':'')+
 '<h4>Foundational reading</h4><ul>'+g.r.map(function(r){return '<li>'+esc(r)+'</li>'}).join('')+'</ul>'+
 '<h4>Learn more on credible platforms</h4><p class="note">Each link runs a search for this topic on the named platform.</p>'+links(g.t,g.a)+
 (mods?'<h4>Practise with full modules</h4><p>'+mods+'</p>':'')+
 '<p class="note">Original summary written for this hub. Check figures marked "verify" against the named source before citing.</p>';
 $('#xbody').innerHTML=h;if(g.f&&FIGS[g.f])FIGS[g.f].d($('#xfig'+k));
 $('.xclose',dlg).onclick=function(){closeGuide()};
 $$('.xmod',dlg).forEach(function(a){a.addEventListener('click',function(){if(dlg.close)dlg.close();var d=$(a.getAttribute('href'));if(d)d.open=true})});
 if(!dlg.open){if(dlg.showModal)dlg.showModal();else dlg.setAttribute('open','')}
 $('#xbody').scrollTop=0;if(push!==false&&location.hash!=='#x-'+k)history.pushState(null,'','#x-'+k)}
function closeGuide(){if(dlg.close)dlg.close();else dlg.removeAttribute('open');if(location.hash.indexOf('#x-')===0)history.pushState(null,'',location.pathname+location.search+'#learn')}
dlg.addEventListener('click',function(e){if(e.target===dlg)closeGuide()});
$$('a.xg').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();openGuide(a.dataset.x)})});
function guideHash(){var h=location.hash;if(h.indexOf('#x-')===0)openGuide(h.slice(3),false);else if(dlg.open&&dlg.close)dlg.close()}
window.addEventListener('hashchange',guideHash);window.addEventListener('popstate',guideHash);
/* mind maps inside full modules */
$$('.topic').forEach(function(t){var terms=$$('.tb dt',t).map(function(d){return d.textContent});var lo=$$('.tb h4',t).filter(function(h){return /objectives/i.test(h.textContent)})[0];
 var obj=lo?$$('li',lo.nextElementSibling).map(function(l){return l.textContent.replace(/\.$/,'')}):[];var items=terms.concat(obj.slice(0,Math.max(0,6-terms.length)));
 if(items.length<3)return;var box=document.createElement('div');box.className='mmbox';box.innerHTML='<h4>Mind map</h4>'+mindmap($('h3',t).textContent,items.slice(0,6).map(function(s){return s.length>40?s.slice(0,38)+'…':s}));
 var lead=$('.tb > p',t);if(lead)lead.insertAdjacentElement('afterend',box)});
/* search also covers study guides */
$('#q').addEventListener('input',function(){var q=this.value.trim().toLowerCase(),box=$('#qres');if(q.length<2)return;var gm=GUIDES.filter(function(g){return (g.t+' '+g.s+' '+g.c.join(' ')).toLowerCase().indexOf(q)>=0}).slice(0,8);
 if(gm.length){box.insertAdjacentHTML('afterbegin','<p style="margin:4px 0"><b>Study guides</b></p><ul>'+gm.map(function(g){return '<li><a href="#x-'+g.k+'" class="xg" data-x="'+g.k+'">'+esc(g.t)+'</a></li>'}).join('')+'</ul>');box.style.display='block';$$('a.xg',box).forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();openGuide(a.dataset.x)})})}});
guideHash();
