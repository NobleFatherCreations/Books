(()=>{
'use strict';
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const reduce=matchMedia('(prefers-reduced-motion: reduce)');
const fine=matchMedia('(hover:hover) and (pointer:fine)');
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
const canLinear=CSS.supports('animation-timing-function','linear(0,1)');
const SPRING=canLinear?'linear(0,.19 4%,.5 10%,.78 17%,.93 24%,1.01 32%,1.03 40%,1.015 50%,1.003 62%,1)':'cubic-bezier(.2,.8,.2,1)';

/* ---- a small spring: response (s) + damping ratio, starts from the live value and velocity ---- */
function spring(from,to,v0,{response=.4,damping=1},onUpdate,onEnd){
  const w=2*Math.PI/response,k=w*w,c=2*damping*w;let x=from,v=v0,last=performance.now(),raf=0,dead=false;
  function step(t){
    if(dead)return;let dt=Math.min(.032,(t-last)/1000);last=t;
    while(dt>0){const h=Math.min(dt,1/240);v+=(-k*(x-to)-c*v)*h;x+=v*h;dt-=h}
    if(Math.abs(x-to)<.4&&Math.abs(v)<8){onUpdate(to,0);onEnd&&onEnd();return}
    onUpdate(x,v);raf=requestAnimationFrame(step)}
  raf=requestAnimationFrame(step);
  return {stop(){dead=true;cancelAnimationFrame(raf)},get x(){return x},get v(){return v}};
}

/* ---- header: reading line, scrolled state ---- */
const bar=$('#bar'),prog=$('#prog');let tick=false;
function onScroll(){if(tick)return;tick=true;requestAnimationFrame(()=>{tick=false;
  const max=document.documentElement.scrollHeight-innerHeight;prog.style.transform='scaleX('+(max>0?clamp(scrollY/max,0,1):0)+')';
  bar.classList.toggle('is-scrolled',scrollY>24);light()})}
addEventListener('scroll',onScroll,{passive:true});

/* ---- leave now: Esc twice ---- */
let escAt=0;addEventListener('keydown',e=>{if(e.key==='Escape'&&!sheetOpen){const n=Date.now();if(n-escAt<900)location.replace($('[data-leave]').href);escAt=n}});

/* ---- the lamp: the chip lights the shelf ---- */
const books=$$('.book'),lib=$('#library'),rail=matchMedia('(max-width:639px)');let px=null,py=null;
function light(){
  const vh=innerHeight,cy=vh*.52;
  for(const b of books){
    if(b.hidden)continue;const r=b.getBoundingClientRect();
    if(r.bottom<-80||r.top>vh+80){b.style.setProperty('--lit','0');continue}
    let d;
    if(px!==null){d=Math.hypot(r.left+r.width/2-px,r.top+r.height/2-py)/(innerWidth>900?360:300)}
    else if(rail.matches)d=Math.abs(r.left+r.width/2-innerWidth*.4)/(innerWidth*.5);
    else d=Math.abs(r.top+r.height/2-cy)/(vh*.36);
    b.style.setProperty('--lit',Math.pow(Math.max(0,1-d),1.15).toFixed(2));
  }
}
addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;px=e.clientX;py=e.clientY;
  const r=lib.getBoundingClientRect();lib.style.setProperty('--lx',px+'px');lib.style.setProperty('--ly',(py-r.top)+'px');light()},{passive:true});
addEventListener('resize',light);$('#shelf').addEventListener('scroll',light,{passive:true});
document.addEventListener('pointerleave',()=>{px=py=null;light()});
function lampOn(){document.documentElement.style.setProperty('--k','1');light()}
document.documentElement.style.setProperty('--k','0');
if(reduce.matches){lampOn()}else{
  document.documentElement.style.transition='--k 1.6s cubic-bezier(.2,.7,.2,1)';
  $('#chip').addEventListener('animationend',()=>{lampOn()},{once:true});setTimeout(lampOn,3200)}

/* ---- the question: five rows that really filter ---- */
const data=JSON.parse($('#data').textContent),BK=data.books,bySlug=Object.fromEntries(BK.map(b=>[b.slug,b]));
const rows=$$('.ask button'),shelf=$('#shelf'),allBtn=$('#ask-all'),status=$('#ask-status');
let group=null;
function visibleSlugs(){return books.filter(b=>!b.hidden).map(b=>b.dataset.slug)}
function setGroup(g,fromUser){
  const before=new Map(books.map(b=>[b,b.hidden?null:b.getBoundingClientRect()]));
  group=g;
  rows.forEach(r=>r.setAttribute('aria-pressed',String(r.dataset.g===g)));
  allBtn.classList.toggle('on',!!g);
  books.forEach(b=>{b.hidden=!!g&&b.dataset.group!==g});
  shelf.style.scrollSnapType='none';shelf.scrollLeft=0;void shelf.offsetWidth;shelf.style.scrollSnapType=''; /* the rail always restarts at the first book */
  const n=visibleSlugs().length;status.textContent=g?`Showing ${n} of fourteen books.`:'Showing all fourteen books.';
  if(!reduce.matches){ /* FLIP: survivors glide, arrivals rise in */
    books.forEach(b=>{if(b.hidden)return;const a=before.get(b),r=b.getBoundingClientRect();
      if(a){const dx=a.left-r.left,dy=a.top-r.top;if(dx||dy)b.animate([{transform:`translate(${dx}px,${dy}px)`},{transform:'none'}],{duration:420,easing:SPRING,composite:'replace'})}
      else b.animate([{opacity:0,transform:'translateY(12px)'},{opacity:1,transform:'none'}],{duration:300,easing:'cubic-bezier(.2,.7,.2,1)'})});}
  light();
  if(fromUser&&g){const t=shelf.getBoundingClientRect().top;if(t>innerHeight*.62||t<0)shelf.scrollIntoView({behavior:reduce.matches?'auto':'smooth',block:'start'})}
}
rows.forEach(r=>r.addEventListener('click',()=>setGroup(group===r.dataset.g?null:r.dataset.g,true)));
allBtn.addEventListener('click',()=>setGroup(null,false));

/* ---- the sheet: phone = two detents (half, expanded); desktop = a centred modal. One spring, one scalar (--y), always interruptible ---- */
const sheet=$('#sheet'),scrim=$('#scrim'),shBody=$('#sh-body'),shIn=$('#sh-in'),shCover=$('#sh-cover'),shImg=$('#sh-img'),sab=$('#sab');
const prevB=$('#sh-prev'),nextB=$('#sh-next'),goB=$('#sh-go');
const desk=matchMedia('(min-width:720px)');
let sheetOpen=false,cur=null,list=[],y=0,H=100,halfY=0,restY=0,ySpring=null,flip=null,opener=null,flipToken=0;
const inertEls=[$('#main'),$('footer'),$('#bar')];

function setY(v){y=v;sheet.style.setProperty('--y',v+'px');
  sheet.style.setProperty('--p',clamp(1-v/Math.max(H,1),0,1).toFixed(4));
  if(!desk.matches){const k=halfY>0?clamp(v/halfY,0,1):0;sheet.style.setProperty('--pk',k.toFixed(3));$('#sh-peek').inert=k<.5}
  const ref=desk.matches?0:halfY,so=clamp(1-(v-ref)/Math.max(H-ref,1),0,1);scrim.style.opacity=String(so);
  if(!reduce.matches)document.documentElement.style.setProperty('--sp',so.toFixed(3))}
/* measure: how tall the sheet is, where the half detent sits (everything through Previous / Next stays visible) */
function layout(){
  if(desk.matches){H=100;halfY=0;return}
  const sh=sheet.offsetHeight,top=sheet.getBoundingClientRect().top,nb=$('#sh-peek').getBoundingClientRect().bottom;
  H=sh+48;halfY=Math.max(0,Math.round(sh-Math.min(nb-top+24+sab.offsetHeight,innerHeight*.86,sh)));
}
function fill(slug){
  const b=bySlug[slug];cur=slug;
  $('#sh-t').textContent=b.title;$('#sh-l').textContent=b.shelfLine;$('#sh-s').textContent=b.statement;$('#sh-f').textContent=b.forWhom;const fx=$('#sh-facts');fx.replaceChildren(...(b.inside||[]).map(t=>{const li=document.createElement('li');li.textContent=t;return li}));fx.hidden=!(b.inside&&b.inside.length);const q=$('#sh-q');q.textContent=b.quote||'';q.hidden=!b.quote;
  shImg.src=b.img;shImg.style.setProperty('--crop',b.crop);shCover.style.setProperty('--ar',b.w+'/'+b.h);shCover.style.setProperty('--crop',b.crop);
  goB.href=b.readHref;
  const i=list.indexOf(slug);$('#sh-n').textContent=(i+1)+' of '+list.length;
  prevB.setAttribute('aria-disabled',String(i<=0));nextB.setAttribute('aria-disabled',String(i>=list.length-1));
  shBody.classList.remove('scrolls');shBody.scrollTop=0;requestAnimationFrame(()=>shBody.classList.toggle('scrolls',shBody.scrollHeight>shBody.clientHeight+1));
}
const cardOf=s=>books.find(b=>b.dataset.slug===s);
const coverOf=s=>{const c=cardOf(s);return c&&$('.cov',c)};
function inView(r){return r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth}
function glide(t,v=0,opts){if(ySpring)ySpring.stop();restY=t;ySpring=spring(y,t,v,opts||{response:.38,damping:1},setY)}
function openSheet(slug,openerEl){
  if(sheetOpen)return;
  sheetOpen=true;opener=openerEl||null;list=visibleSlugs();
  document.documentElement.classList.add('sheet-on');inertEls.forEach(e=>e.inert=true);
  { const o=scrollY+innerHeight/2,m=$('#main'),f=$('footer');m.style.transformOrigin='50% '+o+'px';f.style.transformOrigin='50% '+(o-f.offsetTop)+'px'}
  sheet.classList.add('on');scrim.classList.add('on');sheet.setAttribute('aria-hidden','false');
  fill(slug);layout();restY=desk.matches?0:halfY;setY(H);
  if(!reduce.matches)shCover.animate([{transform:'perspective(900px) rotateY(-18deg) translateX(-10px)',opacity:.55},{transform:'none',opacity:1}],{duration:760,delay:90,easing:SPRING,fill:'backwards'});
  if(ySpring)ySpring.stop();
  if(reduce.matches){sheet.style.transition=scrim.style.transition='opacity .2s linear';sheet.style.opacity='0';requestAnimationFrame(()=>{setY(restY);sheet.style.opacity='1'})}
  else ySpring=spring(H,restY,0,{response:.46,damping:1},setY);
  startFlipIn(slug);
  setTimeout(()=>$('#sh-t').focus({preventScroll:true}),30);
}
/* the cover is a separate flyer so its path is independent of the sheet's own motion; one animation, reversible */
const flyer=$('#flyer'),flyImg=$('#fly-img');
const box=r=>({x:r.left,y:r.top,w:r.width,h:r.height});
function coverRectAt(t){const keep=y;setY(t);const r=box(shCover.getBoundingClientRect());setY(keep);return r}
function flyKeys(from,to){const sc=r=>`translate(${r.x}px,${r.y}px) scale(${r.w/to.w})`;return [{transform:sc(from)},{transform:`translate(${to.x}px,${to.y}px) scale(1)`}]}
function prepFlyer(slug,size){const b=bySlug[slug];flyImg.src=b.img;flyer.style.setProperty('--crop',b.crop);flyer.style.width=size.w+'px';flyer.style.height=size.h+'px';flyer.classList.add('on');shCover.style.visibility='hidden'}
function endFlyer(){flyer.classList.remove('on');shCover.style.visibility='';if(flip){flip=null}}
function startFlipIn(slug){
  const cv=coverOf(slug);if(!cv||reduce.matches||!inView(cv.getBoundingClientRect()))return;
  const from=box(cv.getBoundingClientRect()),to=coverRectAt(restY),token=++flipToken;
  cardOf(slug).classList.add('is-away');prepFlyer(slug,to);
  if(flip)flip.cancel();
  flip=flyer.animate(flyKeys(from,to),{duration:560,easing:SPRING,fill:'both'});
  flip.finished.then(()=>{if(token===flipToken)endFlyer()}).catch(()=>{});
}
function closeSheet(vel=0){
  if(!sheetOpen)return;sheetOpen=false;
  document.documentElement.classList.remove('sheet-on');
  const slug=cur,card=cardOf(slug),cv=coverOf(slug);
  /* the cover goes home along the path it came from; if the card is off-screen it simply leaves with the sheet */
  if(!reduce.matches&&cv&&inView(cv.getBoundingClientRect())){
    const token=++flipToken;card.classList.add('is-away');
    const finish=()=>{if(token===flipToken){card.classList.remove('is-away');endFlyer()}};
    if(flip&&flip.playState==='running'){flip.reverse();flip.finished.then(finish).catch(()=>{})} /* interrupted mid-flight: same path, backwards */
    else{const from=box(shCover.getBoundingClientRect()),to=box(cv.getBoundingClientRect());if(flip)flip.cancel();prepFlyer(slug,from);
      flip=flyer.animate(flyKeys(from,to),{duration:380,easing:'cubic-bezier(.3,0,.2,1)',fill:'both'});flip.finished.then(finish).catch(()=>{})}
  }else{if(flip){flipToken++;flip.cancel();endFlyer()}card&&card.classList.remove('is-away')}
  inertEls.forEach(e=>e.inert=false);
  if(ySpring)ySpring.stop();
  const done=()=>{if(sheetOpen)return;document.documentElement.style.setProperty('--sp','0');sheet.classList.remove('on');scrim.classList.remove('on');sheet.setAttribute('aria-hidden','true');
    if(!flip){books.forEach(b=>b.classList.remove('is-away'))}
    if(opener){const t=cardOf(cur)?$('a.bk',cardOf(cur)):opener;if(t){const r=t.getBoundingClientRect();if(!inView(r))t.scrollIntoView({block:'center',behavior:reduce.matches?'auto':'smooth'});t.focus({preventScroll:true})}}}
  if(reduce.matches){sheet.style.opacity='0';scrim.style.opacity='0';setTimeout(()=>{sheet.style.opacity='';sheet.style.transition=scrim.style.transition='';done()},200)}
  else ySpring=spring(y,H,vel,{response:.34,damping:1},setY,done);
}
function resume(){flipToken++;if(flip)flip.cancel();endFlyer();books.forEach(b=>b.classList.remove('is-away'));
  sheetOpen=true;document.documentElement.classList.add('sheet-on');inertEls.forEach(e=>e.inert=true)}
const sw=()=>$$('.sw',shIn);
function step(dir){
  if(!sheetOpen)return;const i=list.indexOf(cur),n=i+dir;if(n<0||n>=list.length){bump(dir);return}
  const old=cardOf(cur);old&&old.classList.remove('is-away');
  if(flip){flipToken++;flip.cancel();endFlyer()}
  if(document.startViewTransition&&!reduce.matches){document.startViewTransition(()=>fill(list[n]));$('#sh-t').focus({preventScroll:true});return}
  fill(list[n]);
  if(!reduce.matches)sw().forEach((el,k)=>el.animate([{opacity:0,transform:`translateX(${dir*28}px)`},{opacity:1,transform:'none'}],{duration:340,delay:k*28,easing:'cubic-bezier(.2,.7,.2,1)',fill:'backwards'}));
  $('#sh-t').focus({preventScroll:true});
}
function bump(dir){if(reduce.matches)return;sw().forEach(el=>el.animate([{transform:'none'},{transform:`translateX(${-dir*8}px)`},{transform:'none'}],{duration:260,easing:'cubic-bezier(.2,.7,.2,1)'}))}
$('#sh-peek').addEventListener('click',()=>glide(0));prevB.addEventListener('click',()=>step(-1));nextB.addEventListener('click',()=>step(1));
$('#sh-x').addEventListener('click',()=>closeSheet());$('#sh-grab').addEventListener('click',()=>closeSheet());
scrim.addEventListener('click',()=>closeSheet());

/* cards stay real links; a plain tap opens the sheet, modified clicks go straight to the book */
shelf.addEventListener('click',e=>{
  const a=e.target.closest('a.bk');if(!a)return;
  if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button!==0)return;
  e.preventDefault();openSheet(a.parentElement.dataset.slug,e.detail===0?a:null);
});

/* keyboard: Esc, arrows (left/right = books, up/down = detent), focus trap */
addEventListener('keydown',e=>{
  if(!sheetOpen)return;
  if(e.key==='Escape'){e.preventDefault();closeSheet()}
  else if(e.key==='ArrowLeft'){step(-1)}else if(e.key==='ArrowRight'){step(1)}
  else if(e.key==='ArrowUp'&&!desk.matches&&restY!==0){e.preventDefault();glide(0)}
  else if(e.key==='ArrowDown'&&!desk.matches&&restY===0&&halfY>0){e.preventDefault();glide(halfY)}
  else if(e.key==='Tab'){const f=$$('button:not([aria-disabled=true]),a[href]',sheet).filter(x=>x.offsetParent!==null);if(!f.length)return;
    const first=f[0],last=f[f.length-1],act=document.activeElement;
    if(e.shiftKey&&(act===first||act===$('#sh-t')||!sheet.contains(act))){e.preventDefault();last.focus()}
    else if(!e.shiftKey&&(act===last||!sheet.contains(act))){e.preventDefault();first.focus()}}
});
sheet.addEventListener('wheel',e=>{if(!sheetOpen||desk.matches||Math.abs(e.deltaY)<8)return;
  if(e.deltaY>0&&restY!==0)glide(0);else if(e.deltaY<0&&restY===0&&shBody.scrollTop<=0&&halfY>0)glide(halfY)},{passive:true});

/* drag: 1:1 tracking, velocity history, momentum projection onto the nearest detent, rubber-band, axis lock */
let drag=null;
const proj=v=>(v/1000)*.998/(1-.998);
const rubber=(o,d,c=.55)=>(o*d*c)/(d+c*Math.abs(o));
sheet.addEventListener('pointerdown',e=>{
  const closing=!sheetOpen&&sheet.classList.contains('on')&&y<H-8&&!reduce.matches;
  if(e.button!==0||(!sheetOpen&&!closing)||e.target.closest('button:not(.grab),a'))return;
  if(ySpring)ySpring.stop(); /* interruptible: grab it wherever it is, even while it is leaving */
  if(closing)resume();
  drag={resumed:closing,id:e.pointerId,x0:e.clientX,y0:e.clientY,yStart:y,axis:null,hist:[{t:performance.now(),x:e.clientX,y:e.clientY}],dx:0};
  if(shBody.classList.contains('scrolls')&&e.target.closest('#sh-body')&&shBody.scrollTop>0)drag=null;
});
sheet.addEventListener('pointermove',e=>{
  if(!drag||e.pointerId!==drag.id)return;
  const dx=e.clientX-drag.x0,dy=e.clientY-drag.y0;
  if(!drag.axis){if(Math.max(Math.abs(dx),Math.abs(dy))<10)return;drag.axis=Math.abs(dy)>=Math.abs(dx)?'y':'x';
    if(desk.matches&&drag.axis==='y'){drag=null;return}
    sheet.setPointerCapture(e.pointerId);sheet.style.cursor='grabbing'}
  drag.hist.push({t:performance.now(),x:e.clientX,y:e.clientY});if(drag.hist.length>6)drag.hist.shift();
  if(drag.axis==='y'){const raw=drag.yStart+dy;setY(raw<0?-rubber(-raw,200):raw)}
  else{drag.dx=dx;shIn.style.setProperty('--sx',dx*.5+'px');shIn.style.setProperty('--so',String(1-Math.min(Math.abs(dx)/360,.5)))}
});
function endDrag(e,cancel){
  if(!drag||e.pointerId!==drag.id)return;const d=drag;drag=null;sheet.style.cursor='';
  if(!d.axis){if(d.resumed)glide(restY);return}
  const h=d.hist,a=h[0],b=h[h.length-1],dt=Math.max(1,b.t-a.t),vy=(b.y-a.y)/dt*1000,vx=(b.x-a.x)/dt*1000;
  if(d.axis==='y'){
    const pts=[...new Set([0,halfY,H])],projected=y+proj(vy);
    const t=cancel?restY:pts.reduce((m,p)=>Math.abs(p-projected)<Math.abs(m-projected)?p:m);
    if(t===H)closeSheet(vy);else glide(t,vy,{response:.4,damping:Math.abs(vy)>300?.82:1});
  }else{
    const dx=d.dx,go=!cancel&&(Math.abs(dx)>64||Math.abs(vx)>520);
    const dir=dx<0?1:-1,i=list.indexOf(cur),n=i+dir,ok=go&&n>=0&&n<list.length;
    const cs=getComputedStyle(shIn),from={x:cs.getPropertyValue('--sx'),o:cs.getPropertyValue('--so')};
    const settle=()=>{shIn.style.removeProperty('--sx');shIn.style.removeProperty('--so')};
    if(ok){settle();step(dir)}
    else{settle();if(!reduce.matches)sw().forEach(el=>el.animate([{transform:`translateX(${from.x})`,opacity:from.o},{transform:'none',opacity:1}],{duration:400,easing:SPRING}))}
  }
}
sheet.addEventListener('pointerup',e=>endDrag(e,false));
sheet.addEventListener('pointercancel',e=>endDrag(e,true));
addEventListener('resize',()=>{if(!sheetOpen)return;const full=!desk.matches&&restY===0;layout();restY=desk.matches||full?0:halfY;if(ySpring)ySpring.stop();setY(restY)});

/* ---- Portals: native swipe + pager + hold to charge ---- */
const track=$('#track'),slides=$$('.slide',track),dots=$$('#pager button'),pn=$('#pager-n'),charge=$('#charge'),ct=$('#charge-t'),cs=$('#charge-s');
let pi=0;const cc=slides.map(()=>0);let holding=false,craf=0,clast=0;
function goSlide(i,smooth=true){i=clamp(i,0,slides.length-1);track.scrollTo({left:i*track.clientWidth,behavior:smooth&&!reduce.matches?'smooth':'auto'})}
function showIdx(i){if(i===pi)return;pi=i;
  dots.forEach((d,k)=>d.setAttribute('aria-current',String(k===i)));pn.textContent=(i+1)+' of '+slides.length;
  $('#p-prev').setAttribute('aria-disabled',String(i===0));$('#p-next').setAttribute('aria-disabled',String(i===slides.length-1));
  const nm=slides[i].dataset.name;charge.setAttribute('aria-label','Hold to charge '+nm);release();paint()}
let sraf=0;track.addEventListener('scroll',()=>{if(sraf)return;sraf=requestAnimationFrame(()=>{sraf=0;showIdx(Math.round(track.scrollLeft/track.clientWidth))})},{passive:true});
dots.forEach((d,i)=>d.addEventListener('click',()=>goSlide(i)));
$('#p-prev').addEventListener('click',()=>goSlide(pi-1));$('#p-next').addEventListener('click',()=>goSlide(pi+1));
$('#slider').addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){goSlide(pi-1)}else if(e.key==='ArrowRight'){goSlide(pi+1)}});
$('#p-prev').setAttribute('aria-disabled','true');
function paint(){
  const c=cc[pi];slides[pi].querySelector('.fig').style.setProperty('--c',c.toFixed(3));charge.style.setProperty('--c',c.toFixed(3));
  charge.classList.toggle('holding',holding);charge.classList.toggle('glow',!holding&&c>.02);
  ct.textContent=holding?(c>=1?'Fully charged':'Charging'):(c>.02?'Glowing':'Hold to charge');
}
function loop(t){const dt=Math.min(64,t-clast)/1000;clast=t;
  let c=cc[pi];
  if(holding){c=Math.min(1,c+dt/1.0)}else{c=Math.max(0,c-dt/2.6)}
  cc[pi]=c;paint();
  if(holding||c>0)craf=requestAnimationFrame(loop);else{craf=0;cs.textContent=''}}
function hold(){if(holding)return;holding=true;
  if(reduce.matches){cc[pi]=cc[pi]>.5?0:1;holding=false;paint();cs.textContent=cc[pi]?slides[pi].dataset.name+' is glowing in the dark.':'';return}
  clast=performance.now();if(!craf)craf=requestAnimationFrame(loop);cs.textContent=''}
function release(){if(!holding)return;holding=false;if(cc[pi]>.05)cs.textContent=slides[pi].dataset.name+' is glowing in the dark.';
  if(!craf&&cc[pi]>0){clast=performance.now();craf=requestAnimationFrame(loop)}paint()}
charge.addEventListener('pointerdown',e=>{if(e.button!==0)return;charge.setPointerCapture(e.pointerId);hold()});
['pointerup','pointercancel','lostpointercapture'].forEach(n=>charge.addEventListener(n,release));
charge.addEventListener('contextmenu',e=>e.preventDefault());
charge.addEventListener('keydown',e=>{if((e.key===' '||e.key==='Enter')&&!e.repeat){e.preventDefault();hold()}});
charge.addEventListener('keyup',e=>{if(e.key===' '||e.key==='Enter')release()});
/* press and hold on the photograph itself (swipe still scrolls natively; a scroll cancels the hold) */
slides.forEach((s,i)=>{const f=$('.fig',s);let timer=0,sx=0,sy=0;
  f.addEventListener('pointerdown',e=>{if(i!==pi)return;sx=e.clientX;sy=e.clientY;timer=setTimeout(hold,220)});
  f.addEventListener('pointermove',e=>{if(timer&&Math.hypot(e.clientX-sx,e.clientY-sy)>8){clearTimeout(timer);timer=0}});
  ['pointerup','pointercancel','pointerleave'].forEach(n=>f.addEventListener(n,()=>{clearTimeout(timer);timer=0;release()}));
  f.addEventListener('contextmenu',e=>e.preventDefault())});

/* =====================================================================
   v23 finish (2026-12-18): first-impression upgrades. Nothing stored, nothing fetched.
   ===================================================================== */
const root=document.documentElement,hero=$('#top'),art=$('#art-stage');
const CHIP={x:35.3,y:68};

/* 2. the lamp follows you across the hero (mouse: live; touch: goes where you tap, then drifts home once) */
let lx=CHIP.x,ly=CHIP.y,tx=CHIP.x,ty=CHIP.y,lraf=0,homeT=0;
function lampPaint(){art.style.setProperty('--hx',lx.toFixed(2)+'%');art.style.setProperty('--hy',ly.toFixed(2)+'%')}
function lampLoop(){lx+=(tx-lx)*.14;ly+=(ty-ly)*.14;lampPaint();
  if(Math.abs(tx-lx)+Math.abs(ty-ly)>.05)lraf=requestAnimationFrame(lampLoop);else{lx=tx;ly=ty;lampPaint();lraf=0}}
function lampTo(x,y){tx=clamp(x,-10,110);ty=clamp(y,-10,110);if(reduce.matches){lx=tx;ly=ty;lampPaint();return}if(!lraf)lraf=requestAnimationFrame(lampLoop)}
function artPct(e){const r=art.getBoundingClientRect();return[(e.clientX-r.left)/r.width*100,(e.clientY-r.top)/r.height*100]}
lampPaint();art.style.setProperty('--hl','0');
setTimeout(()=>art.style.setProperty('--hl',reduce.matches?'.4':'.6'),reduce.matches?0:900);
hero.addEventListener('pointermove',e=>{if(e.pointerType!=='mouse'||reduce.matches)return;const[x,y]=artPct(e);
  if(x<0||x>100||y<0||y>100)lampTo(CHIP.x,CHIP.y);else lampTo(x,y)},{passive:true});
hero.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')lampTo(CHIP.x,CHIP.y)});
hero.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'||reduce.matches)return;const[x,y]=artPct(e);lampTo(x,y);
  clearTimeout(homeT);homeT=setTimeout(()=>lampTo(CHIP.x,CHIP.y),1400)},{passive:true});

/* 3. depth: the far plane and the figure part a little as you scroll (capped at 24px) */
let praf=0;function depth(){praf=0;const v=reduce.matches?0:clamp(scrollY,0,400);art.style.setProperty('--py',v.toFixed(1))}
addEventListener('scroll',()=>{if(!praf&&scrollY<innerHeight*1.5)praf=requestAnimationFrame(depth)},{passive:true});depth();

/* 4. the sheen on each cover moves with the light (pointer on desktop, position on the rail by touch) */
let sraf2=0;function sheen(){sraf2=0;for(const b of books){if(b.hidden)continue;const r=b.getBoundingClientRect();
  if(r.bottom<0||r.top>innerHeight)continue;const ref=px!==null?px:innerWidth*.45;
  b.style.setProperty('--shx',clamp(50+(r.left+r.width/2-ref)/r.width*30,8,92).toFixed(1)+'%')}}
const sheenSoon=()=>{if(!sraf2)sraf2=requestAnimationFrame(sheen)};
addEventListener('pointermove',e=>{if(e.pointerType==='mouse')sheenSoon()},{passive:true});
addEventListener('scroll',sheenSoon,{passive:true});$('#shelf').addEventListener('scroll',sheenSoon,{passive:true});

/* 6 + 7. entrances and settling ink: CSS scroll timelines where supported, a one-time observer otherwise */
if(!CSS.supports('animation-timeline','view()')&&!reduce.matches&&'IntersectionObserver' in window){
  root.classList.add('js-rv');
  const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}}),{rootMargin:'0px 0px -12% 0px'});
  $$('.rv,h2.ink,.sign').forEach(el=>io.observe(el));
}

/* 8. the Sources figure counts up to its real total once, when it arrives (the link's label always holds the number) */
const cnt=$('#src-count');
if(cnt&&!reduce.matches&&'IntersectionObserver' in window&&cnt.getBoundingClientRect().top>innerHeight){
  const to=+cnt.dataset.to,fmt=n=>n.toLocaleString('en-US');cnt.textContent='0';
  const io2=new IntersectionObserver(es=>{if(!es[0].isIntersecting)return;io2.disconnect();const t0=performance.now(),D=1600;
    (function tick(t){const k=clamp((t-t0)/D,0,1),e=1-Math.pow(1-k,4);cnt.textContent=fmt(Math.round(to*e));if(k<1)requestAnimationFrame(tick)})(t0)},{threshold:.6});
  io2.observe(cnt);
}

onScroll();light();
window.__nfc={openSheet,closeSheet,setGroup,get open(){return sheetOpen}};

/* =====================================================================
   v23.2: ten more (owner order 11, 2026-12-18). Each one stores nothing and has a still version.
   ===================================================================== */

/* 1 + 2. the crest: the full logo catches the light once, then hands over to the name in the bar as you scroll */
const crest=$('#crest');
if(crest){let craf=0;const hand=()=>{craf=0;const c=clamp((scrollY-24)/150,0,1);root.style.setProperty('--cp',c.toFixed(3))};
  addEventListener('scroll',()=>{if(!craf)craf=requestAnimationFrame(hand)},{passive:true});hand();
  if(!reduce.matches)setTimeout(()=>crest.classList.add('lit'),1150)}

/* 3. a cover turns toward your hand (desktop pointer only; at most 7 degrees) */
if(!reduce.matches)for(const bk of $$('.bk')){const cov=$('.cov',bk);if(!cov)continue;
  bk.addEventListener('pointermove',e=>{if(!fine.matches||e.pointerType!=='mouse')return;const r=cov.getBoundingClientRect();
    const x=clamp((e.clientX-r.left)/r.width-.5,-.5,.5),y=clamp((e.clientY-r.top)/r.height-.5,-.5,.5);
    cov.style.setProperty('--ry',(x*14).toFixed(2)+'deg');cov.style.setProperty('--rx',(-y*10).toFixed(2)+'deg')},{passive:true});
  bk.addEventListener('pointerleave',()=>{cov.style.setProperty('--ry','0deg');cov.style.setProperty('--rx','0deg')})}

/* 4. the main buttons lean toward the cursor (a few pixels, then spring back) */
if(!reduce.matches)for(const b of $$('.btn-pri')){
  b.addEventListener('pointermove',e=>{if(!fine.matches||e.pointerType!=='mouse')return;const r=b.getBoundingClientRect();
    b.style.setProperty('--mx',clamp((e.clientX-r.left-r.width/2)*.16,-6,6).toFixed(1)+'px');b.style.setProperty('--my',clamp((e.clientY-r.top-r.height/2)*.28,-4,4).toFixed(1)+'px')},{passive:true});
  b.addEventListener('pointerleave',()=>{b.style.setProperty('--mx','0px');b.style.setProperty('--my','0px')})}

/* 10. links within the page glide to their section and mark where you arrived */
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a||a.getAttribute('href').length<2)return;
  const t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;const sec=t.closest('section')||t;const h=$('h2',sec);if(!h)return;
  setTimeout(()=>{h.classList.toggle('arrive',false);void h.offsetWidth;h.classList.toggle('arrive',true);setTimeout(()=>h.classList.toggle('arrive',false),1700)},reduce.matches?0:650)});
})();
