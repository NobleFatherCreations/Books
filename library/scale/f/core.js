(function(){
var D=document,H=D.documentElement,T={"copy": "Copy this card", "copied": "Copied", "copy_status": "Card copied. Nothing was saved.", "copy_fail": "Could not copy. Select the text instead.", "dial_pos": "Position {i} of 7: {w}", "gate_on": "You ticked a line. Don’t test. Read the box below.", "pos": ["rude", "thoughtless", "inconsiderate", "unkind", "harmful", "controlling", "abusive"]};
var $=function(s,r){return(r||D).querySelector(s)},$$=function(s,r){return[].slice.call((r||D).querySelectorAll(s))};
var RM=matchMedia('(prefers-reduced-motion:reduce)'),rm=function(){return RM.matches};
var txt=function(e){return e.textContent.replace(/\s+/g,' ').trim()};
function leave(){try{D.title=' ';D.body.innerHTML=''}catch(e){}location.replace('about:blank')}
D.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('[data-leave]');if(t){e.preventDefault();leave()}});
var U={"resize": "Resize this panel", "close": "Close", "contents_h": "Contents", "in_chapter": "In this chapter", "movements": "The six movements", "every_chapter": "Every chapter, by movement", "search_book": "Search the book", "cover": "The Weighing, cover", "tools_h": "Worksheets you can use", "tools_lede": "Nine short exercises for your own situation. Each one is a moment and a question.", "kit_page": "All nine on one page: the kit", "set_h": "Display", "theme": "Theme", "t_auto": "Phone setting", "t_paper": "Paper", "t_night": "Night", "size": "Text size", "smaller": "A−, smaller text", "larger": "A+, larger text", "spacing": "Spacing", "sp_tight": "Tight", "sp_normal": "Normal", "sp_roomy": "Roomy", "reading": "Reading", "full_read": "Full read", "just_steps": "Just the steps", "contrast": "More contrast", "discreet": "Discreet look", "set_note": "These settings live in the address of this page. Nothing is saved on your device.", "kb_h": "Keyboard help", "kb": ["Tab and Shift+Tab move between controls.", "Enter or Space presses a button or opens a panel.", "On the dial, the arrow keys move one position; Home and End go to the first and last.", "Esc closes a panel.", "Esc twice, quickly, leaves this page at once."], "base": "/scale", "xicon": "<svg class=\"i\" viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M18 6 6 18M6 6l12 12\"/></svg>", "mv": [["i", "Why weigh at all", "8 chapters"], ["ii", "The instrument is you", "9 chapters"], ["iii", "What counts", "12 chapters"], ["iv", "The tests that work", "14 chapters"], ["v", "The mirror", "5 chapters"], ["vi", "Living calibrated", "11 chapters"]], "tools": [["Dial", "/scale/the-gradient"], ["Aftermath check", "/scale/the-reference-sample"], ["Three explanations", "/scale/the-discipline-of-three-explanations"], ["Evidence ladder", "/scale/what-is-evidence"], ["Safe to find out?", "/scale/before-you-test-is-testing-safe"], ["One-sentence check", "/scale/the-naming-test"], ["Cost of refusing", "/scale/the-cost-of-no"], ["Dashcam", "/scale/am-i-the-one-doing-it"], ["Track record", "/scale/scoring-your-own-past-calls"]]},esc=function(t){var d=D.createElement('div');d.textContent=t;return d.innerHTML};
function sheet(id,title,inner){var s=D.createElement('div');s.className='sheet';s.id=id;s.setAttribute('role','dialog');s.setAttribute('aria-modal','true');s.setAttribute('aria-labelledby',id+'-h');s.setAttribute('data-snap','half');s.hidden=true;
s.innerHTML='<div class="sh-top"><button type="button" class="sh-grab" aria-label="'+U.resize+'"><i></i></button><button type="button" class="sh-x" data-close aria-label="'+U.close+'">'+U.xicon+'</button></div><div class="sh-body"><h2 id="'+id+'-h">'+title+'</h2>'+inner+'</div>';
D.body.insertBefore(s,$('.rail'))}
(function(){var h=$$('article h2[id]'),cur=D.body.getAttribute('data-part'),L='<a href="'+U.base;
sheet('sh-contents',U.contents_h,(h.length?'<h3 class="sh-sub" id="sh-in">'+U.in_chapter+'</h3><ol class="sh-list" aria-labelledby="sh-in">'+h.map(function(x){return'<li><a href="#'+x.id+'">'+esc(x.textContent)+'</a></li>'}).join('')+'</ol>':'')+
'<h3 class="sh-sub" id="sh-mv">'+U.movements+'</h3><ol class="sh-list mvl" aria-labelledby="sh-mv">'+U.mv.map(function(m,i){return'<li>'+L+'/contents#part-'+m[0]+'"'+(m[0]==cur?' aria-current="true"':'')+'><b>'+(i+1)+'</b><span>'+m[1]+'</span><small>'+m[2]+'</small></a></li>'}).join('')+'</ol>'+
'<h3 class="sh-sub" id="sh-tl">'+U.tools_h+'</h3><p class="lede">'+U.tools_lede+'</p><ul class="tags" aria-labelledby="sh-tl">'+U.tools.map(function(t){return'<li><a class="tg" href="'+t[1]+'"><span class="hole" aria-hidden="true"></span>'+t[0]+'</a></li>'}).join('')+'</ul><p>'+L+'/field-card" class="more">'+U.kit_page+'</a></p>'+
'<p class="sh-links">'+L+'/contents">'+U.every_chapter+'</a> '+L+'/search">'+U.search_book+'</a> '+L+'">'+U.cover+'</a></p>');
function seg(k,o){return o.map(function(x){return'<button type="button" data-set="'+k+'" data-v="'+x[0]+'">'+x[1]+'</button>'}).join('')}
function row(i,t,b){return'<div class="row" role="group" aria-labelledby="'+i+'"><span id="'+i+'">'+t+'</span><div class="seg">'+b+'</div></div>'}
sheet('sh-set',U.set_h,row('g-th',U.theme,seg('theme',[['',U.t_auto],['paper',U.t_paper],['night',U.t_night]]))+
row('g-sz',U.size,'<button type="button" data-step="-1" aria-label="'+U.smaller+'">A−</button><button type="button" data-step="1" aria-label="'+U.larger+'">A+</button>')+
row('g-sp',U.spacing,seg('space',[['0',U.sp_tight],['',U.sp_normal],['2',U.sp_roomy]]))+row('g-rd',U.reading,seg('steps',[['',U.full_read],['1',U.just_steps]]))+
'<div class="row"><button type="button" class="tog" data-set="contrast" data-v="more">'+U.contrast+'</button><button type="button" class="tog" data-set="discreet" data-v="1">'+U.discreet+'</button></div><p class="note">'+U.set_note+'</p>');
sheet('sh-kb',U.kb_h,'<ul class="kbl">'+U.kb.map(function(t){return'<li>'+t+'</li>'}).join('')+'</ul>');
var sc=D.createElement('div');sc.className='scrim';sc.hidden=true;D.body.insertBefore(sc,$('.rail'))})();
var K=['theme','size','space','contrast','steps','discreet'],P={};
(function(){var q=new URLSearchParams(location.search);K.forEach(function(k){P[k]=q.has(k)?q.get(k):null})})();
var title0=(($('meta[property="og:title"]')||{}).content)||D.title;
function carry(){var any=K.some(function(k){return P[k]!==null});
$$('a[href^="/scale"]').forEach(function(a){var u=new URL(a.getAttribute('href'),location.origin);K.forEach(function(k){u.searchParams.delete(k)});K.forEach(function(k){if(P[k]!==null)u.searchParams.set(k,P[k])});
var s=u.search;a.setAttribute('href',u.pathname+s+u.hash)})}
function sync(){$$('[data-set]').forEach(function(b){var k=b.getAttribute('data-set'),v=b.getAttribute('data-v');
b.setAttribute('aria-pressed',String(b.classList.contains('tog')?P[k]!==null:(P[k]||'')===v))})}
function apply(){
K.forEach(function(k){var a='data-'+k;if(k=='steps'){H.classList.toggle('steps',P.steps!==null);return}
if(P[k]===null)H.removeAttribute(a);else H.setAttribute(a,k=='discreet'?'':P[k])});
D.title=P.discreet!==null?'Notes':title0;
$$('meta[name=theme-color]').forEach(function(m){if(m._m===undefined){m._m=m.getAttribute('media');m._c=m.content}
if(P.theme){m.removeAttribute('media');m.content=P.theme=='night'?'#1B1714':'#E9DEC6'}else{if(m._m)m.setAttribute('media',m._m);m.content=m._c}});
sync()}
function save(){var q=new URLSearchParams(location.search);K.forEach(function(k){if(P[k]===null)q.delete(k);else q.set(k,P[k])});
var s=q.toString();history.replaceState(null,'',location.pathname+(s?'?'+s:'')+location.hash);carry()}
function setTheme(v,ev){var go=function(){P.theme=v||null;apply();save()};
if(!D.startViewTransition||rm()){go();return}
var r0=ev&&ev.target&&ev.target.getBoundingClientRect?ev.target.getBoundingClientRect():null;
var x=ev&&ev.clientX?ev.clientX:(r0?r0.left+r0.width/2:innerWidth/2),y=ev&&ev.clientY?ev.clientY:(r0?r0.top+r0.height/2:innerHeight/2);
var r=Math.hypot(Math.max(x,innerWidth-x),Math.max(y,innerHeight-y));
H.classList.add('vt-theme');var t=D.startViewTransition(go);
t.ready.then(function(){H.animate({clipPath:['circle(0px at '+x+'px '+y+'px)','circle('+r+'px at '+x+'px '+y+'px)']},{duration:520,easing:'cubic-bezier(.2,.7,.2,1)',pseudoElement:'::view-transition-new(root)'})},function(){});
t.finished.then(function(){H.classList.remove('vt-theme')},function(){H.classList.remove('vt-theme')})}
$$('[data-set]').forEach(function(b){b.addEventListener('click',function(e){var k=b.getAttribute('data-set'),v=b.getAttribute('data-v');
if(k=='theme'){setTheme(v,e);return}
if(b.classList.contains('tog'))P[k]=P[k]===null?v:null;else P[k]=v===''?null:v;apply();save()})});
$$('[data-step]').forEach(function(b){b.addEventListener('click',function(){var n=Math.max(-1,Math.min(3,(parseInt(P.size,10)||0)+parseInt(b.getAttribute('data-step'),10)));P.size=n?String(n):null;apply();save()})});
apply();if(K.some(function(k){return P[k]!==null}))carry();
var pg=$('#pg'),seal=$('#nf-chrome'),scrim=$('.scrim'),rail=$('.rail'),open=null,opener=null,esc=0;
function inert(on){[pg,seal].forEach(function(e){if(e){if(on)e.setAttribute('inert','');else e.removeAttribute('inert')}})}
function foc(){return $$('a[href],button,summary,input,[tabindex="0"]',open).concat($$('a,button',rail)).filter(function(e){return !e.disabled&&e.getClientRects().length>0})}
function show(id,btn){hide(true);var s=D.getElementById(id);if(!s)return;opener=btn||D.activeElement;s.hidden=false;scrim.hidden=false;inert(true);s.setAttribute('data-snap','half');s.style.transform='';open=s;
$$('[data-sheet="'+id+'"]').forEach(function(b){b.setAttribute('aria-expanded','true')});var x=$('.sh-x',s);if(x)x.focus()}
function hide(quiet){if(!open)return;var o=opener;open.hidden=true;open.style.transform='';scrim.hidden=true;inert(false);open=null;
$$('[data-sheet]').forEach(function(b){b.setAttribute('aria-expanded','false')});if(!quiet&&o&&o.focus)o.focus()}
$$('[data-sheet]').forEach(function(b){b.setAttribute('aria-haspopup','dialog');b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls',b.getAttribute('data-sheet'));
if(b.tagName=='A')b.setAttribute('role','button');
b.addEventListener('click',function(e){e.preventDefault();var id=b.getAttribute('data-sheet');if(open&&open.id==id)hide();else show(id,b)})});
$$('[data-close]').forEach(function(b){b.addEventListener('click',function(){hide()})});
scrim.addEventListener('click',function(){hide()});
$$('.sheet a[href^="#"]').forEach(function(a){a.addEventListener('click',function(){hide(true)})});
D.addEventListener('keydown',function(e){
if(e.key=='Tab'&&open){var f=foc();if(!f.length)return;var a=f[0],z=f[f.length-1];
if(e.shiftKey&&(D.activeElement==a||!open.contains(D.activeElement)&&D.activeElement==rail.querySelector('a,button'))){e.preventDefault();z.focus()}
else if(!e.shiftKey&&D.activeElement==z){e.preventDefault();a.focus()}return}
if(e.key!='Escape')return;
if(open){hide();esc=0;return}
if($('.nf-open,[data-nf-open]'))return;
var n=Date.now();if(n-esc<1500)leave();else esc=n});
function maxH(){return innerHeight-rail.offsetHeight-10}
function vis(s){return innerHeight-rail.offsetHeight-s.getBoundingClientRect().top}
var SN=['peek','half','full'];
function snapTo(s,n){s.classList.add('snapping');s.setAttribute('data-snap',n);s.style.transform='';setTimeout(function(){s.classList.remove('snapping')},240)}
$$('.sheet').forEach(function(s){var g=$('.sh-grab',s),y0=null,h0=0,t0=0,mv=0,dragged=false;
g.addEventListener('pointerdown',function(e){y0=e.clientY;h0=vis(s);t0=e.timeStamp;mv=0;dragged=false;g.setPointerCapture(e.pointerId);s.classList.add('drag')});
g.addEventListener('pointermove',function(e){if(y0===null)return;var dy=e.clientY-y0;mv=Math.max(mv,Math.abs(dy));if(mv>6)dragged=true;s.style.transform='translateY('+(maxH()-Math.max(60,Math.min(maxH(),h0-dy)))+'px)'});
function up(e){if(y0===null)return;var h=vis(s),v=(e.clientY-y0)/Math.max(1,e.timeStamp-t0);y0=null;s.classList.remove('drag');
if(!dragged){s.style.transform='';return}
var pts=[innerHeight*.34,innerHeight*.62,maxH()];
if(h<pts[0]*.62||(v>1&&h<pts[1])){hide();return}
h-=v*140;var b=0;pts.forEach(function(p,i){if(Math.abs(p-h)<Math.abs(pts[b]-h))b=i});snapTo(s,SN[b])}
g.addEventListener('pointerup',up);g.addEventListener('pointercancel',up);
g.addEventListener('click',function(){if(dragged){dragged=false;return}var i=SN.indexOf(s.getAttribute('data-snap'));snapTo(s,SN[(i+1)%3])});
g.addEventListener('keydown',function(e){var i=SN.indexOf(s.getAttribute('data-snap'));
if(e.key=='ArrowUp'){e.preventDefault();snapTo(s,SN[Math.min(2,i+1)])}else if(e.key=='ArrowDown'){e.preventDefault();if(i==0)hide();else snapTo(s,SN[i-1])}})});
function swap(el,t){if(rm()){el.textContent=t;return}
var o=el.animate([{opacity:1,transform:'none'},{opacity:0,transform:'translateY(-35%)'}],{duration:70,easing:'ease-in'});
o.onfinish=function(){el.textContent=t;el.animate([{opacity:0,transform:'translateY(35%)'},{opacity:1,transform:'none'}],{duration:70,easing:'ease-out'})}}
$$('.blk-tool,.kc').forEach(function(c){var b=D.createElement('button'),l=D.createElement('span'),st=D.createElement('p'),tm;
b.type='button';b.className='copycard';l.textContent=T.copy;b.appendChild(l);st.className='cc-s';st.setAttribute('role','status');
b.addEventListener('click',function(){var s=['.blk-k,strong','.when','.ask'].map(function(q){var e=$(q,c),x=e?txt(e):'';return x==x.toUpperCase()?x.charAt(0)+x.slice(1).toLowerCase():x}).filter(Boolean).join('\n');
var ok=function(){if(!$('.stamp',c)){var m=D.createElement('span');m.className='stamp';m.setAttribute('aria-hidden','true');m.textContent=T.copied;c.appendChild(m)}
c.setAttribute('data-stamped','');swap(l,T.copied);st.textContent=T.copy_status;clearTimeout(tm);tm=setTimeout(function(){swap(l,T.copy)},1800)};
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(s).then(ok,function(){st.textContent=T.copy_fail});else st.textContent=T.copy_fail});
c.appendChild(b);c.appendChild(st)});
$$('.blk-check').forEach(function(b){var box=b.nextElementSibling;if(!box||!box.classList.contains('blk-danger'))return;
var l=D.createElement('p');l.className='gate-live';l.setAttribute('role','status');b.appendChild(l);
b.addEventListener('change',function(){var on=b.querySelector('input:checked');box.classList.toggle('is-on',!!on);l.textContent=on?T.gate_on:''})});
$$('ul.sort').forEach(function(ul){var it=[].slice.call(ul.children);if(it.length<=5)return;it.forEach(function(li,i){if(i>=4)li.classList.add('batch-hidden')});
var b=D.createElement('button');b.type='button';b.className='sort-more';
function l(){var n=ul.querySelectorAll('.batch-hidden').length;b.textContent=n?('Show '+Math.min(4,n)+' more'+(n>4?' ('+n+' left)':'')):'';b.hidden=!n}
b.addEventListener('click',function(){[].slice.call(ul.querySelectorAll('.batch-hidden'),0,4).forEach(function(li){li.classList.remove('batch-hidden')});l()});ul.after(b);l()});
function hashOpen(){var d=location.hash&&D.getElementById(location.hash.slice(1));var p=d&&d.closest&&d.closest('.path>li');if(p){var x=$('details',p);if(x)x.open=true}}
hashOpen();addEventListener('hashchange',hashOpen);
addEventListener('beforeprint',function(){$$('details').forEach(function(d){d.open=true});$$('.batch-hidden').forEach(function(li){li.classList.remove('batch-hidden')})});
$$('[data-share]').forEach(function(b){b.addEventListener('click',function(){var u=location.href.split('#')[0].split('?')[0];
if(navigator.share)navigator.share({title:D.title,url:u}).catch(function(){});
else if(navigator.clipboard){navigator.clipboard.writeText(u).then(function(){var o=b.textContent;b.textContent='Link copied';setTimeout(function(){b.textContent=o},2000)})}})});
(function(){var d=$('.dial');if(!d)return;
var G={"px": 150, "py": 163, "r": 135, "a0": 140, "step": 16.666666666666668, "w": 300, "h": 106},st=$('.stage',d),h=$('.handle',d),nd=$('.needle',d),rd=$('.dl-read',d),rows=$$('tbody tr',d),W=T.pos;
var t=0,tt=0,v=0,cur=0,drag=false,raf=0,last=0;
function xy(x){var a=(G.a0-G.step*x)*Math.PI/180;return[G.px+G.r*Math.cos(a),G.py-G.r*Math.sin(a)]}
function draw(){var p=xy(t);h.style.left=p[0]/G.w*100+'%';h.style.top=p[1]/G.h*100+'%';nd.setAttribute('x2',p[0]);nd.setAttribute('y2',p[1])}
function step(ts){var dt=Math.min(.033,(ts-last)/1000||.016);last=ts;var w=drag?40:24;
v+=(-2*w*v-w*w*(t-tt))*dt;t+=v*dt;draw();
if(Math.abs(v)<.003&&Math.abs(t-tt)<.003){t=tt;v=0;draw();raf=0;return}raf=requestAnimationFrame(step)}
function go(){if(rm()){t=tt;v=0;draw();return}if(!raf){last=performance.now();raf=requestAnimationFrame(step)}}
function word(w,anim){var o=rd.children[0];while(rd.children.length>1)rd.removeChild(rd.children[0]);o=rd.children[0];
if(!anim||rm()){o.textContent=w;return}var n=D.createElement('span');n.textContent=w;rd.appendChild(n);
var op={duration:140,easing:'cubic-bezier(.4,0,.2,1)',fill:'both'};
o.animate([{transform:'none',opacity:1},{transform:'translateY(-100%)',opacity:0}],op);
n.animate([{transform:'translateY(100%)',opacity:0},{transform:'none',opacity:1}],op).onfinish=function(){if(o.parentNode)rd.removeChild(o);n.getAnimations().forEach(function(a){a.cancel()})}}
function set(i,user){i=Math.max(0,Math.min(6,i));if(i===cur)return;cur=i;word(W[i],true);
h.setAttribute('aria-valuenow',i+1);h.setAttribute('aria-valuetext',T.dial_pos.replace('{i}',i+1).replace('{w}',W[i]));
rows.forEach(function(r,j){if(j==i)r.setAttribute('aria-current','true');else r.removeAttribute('aria-current')});
if(user){history.replaceState(null,'',location.pathname+location.search+'#'+W[i]);if(navigator.vibrate)try{navigator.vibrate(10)}catch(e){}}}
function raw(e){var b=st.getBoundingClientRect(),x=(e.clientX-b.left)/b.width*G.w,y=(e.clientY-b.top)/b.height*G.h,a=Math.atan2(G.py-y,x-G.px)*180/Math.PI;if(a<-90)a+=360;return Math.max(-1,Math.min(7,(G.a0-a)/G.step))}
function rb(r){return r<0?r*.25:r>6?6+(r-6)*.25:r}
h.addEventListener('pointerdown',function(e){drag=true;h.classList.add('held');h.setPointerCapture(e.pointerId);e.preventDefault();go()});
h.addEventListener('pointermove',function(e){if(!drag)return;var r=raw(e);tt=rb(r);set(Math.round(Math.max(0,Math.min(6,r))),true);go()});
function rel(){if(!drag)return;drag=false;h.classList.remove('held');tt=cur;go()}
h.addEventListener('pointerup',rel);h.addEventListener('pointercancel',rel);
st.addEventListener('click',function(e){if(e.target===h)return;var i=Math.round(Math.max(0,Math.min(6,raw(e))));tt=i;set(i,true);go()});
h.addEventListener('keydown',function(e){var k=e.key,i=cur;
if(k=='ArrowRight'||k=='ArrowUp'||k=='PageUp')i++;else if(k=='ArrowLeft'||k=='ArrowDown'||k=='PageDown')i--;else if(k=='Home')i=0;else if(k=='End')i=6;else return;
e.preventDefault();i=Math.max(0,Math.min(6,i));tt=i;set(i,true);go()});
function fromHash(){var i=W.indexOf(location.hash.slice(1));if(i<0)return;tt=t=i;v=0;set(i,false);word(W[i],false);draw()}
fromHash();addEventListener('hashchange',fromHash)})();
$$('[data-slip]').forEach(function(sl){var r=$('input[type=range]',sl),b=$('button',sl),mx=+r.max,tm;
function set(v,step){if(step){sl.classList.add('step');clearTimeout(tm);tm=setTimeout(function(){sl.classList.remove('step')},300)}
r.value=v;sl.style.setProperty('--f',v/mx);r.setAttribute('aria-valuetext',v<=0?r.getAttribute('data-t0'):v>=mx?r.getAttribute('data-t1'):r.getAttribute('data-tm'));
if(v>=mx)sl.setAttribute('data-open','');else sl.removeAttribute('data-open');b.setAttribute('aria-pressed',String(v>=mx))}
sl.setAttribute('data-lens','');set(+r.value,false);
r.addEventListener('input',function(){set(+r.value,false)});
r.addEventListener('keydown',function(){sl.classList.add('step')});
b.addEventListener('click',function(){set(mx,true)});
addEventListener('beforeprint',function(){sl.removeAttribute('data-lens')});addEventListener('afterprint',function(){sl.setAttribute('data-lens','')})});
$$('.rcpt').forEach(function(b){if(rm()||H.hasAttribute('data-discreet')||!window.IntersectionObserver)return;var q=b.getBoundingClientRect();if(q.top<innerHeight&&q.bottom>0)return;
b.classList.add('rc-wait');var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;io.disconnect();b.classList.remove('rc-wait');b.classList.add('rc-go');setTimeout(function(){b.classList.remove('rc-go')},700)})},{threshold:.15});io.observe(b);
addEventListener('beforeprint',function(){b.classList.remove('rc-wait','rc-go')})});
})();
(function(){var b=document.querySelector('[data-back]');if(!b)return;b.addEventListener('click',function(e){try{if(history.length>1&&document.referrer&&new URL(document.referrer).origin===location.origin){e.preventDefault();history.back()}}catch(x){}})})();