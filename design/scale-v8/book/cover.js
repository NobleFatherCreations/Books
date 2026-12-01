(function(){"use strict";var D=document,R=D.documentElement,reduce=matchMedia("(prefers-reduced-motion: reduce)"),COMP={};var COMP_hint=null;
var clamp=function(v,a,b){return v<a?a:v>b?b:v};function rb(o,d){return o*d*.55/(d+.55*Math.abs(o))}function project(v){return v*.998/(1-.998)/1000}
/* ---- a 1D spring that takes the hand's velocity (used by the tissue and the frisket) ---- */
function Spring(o){var s={x:o.x||0,v:0,tg:o.x||0,drag:false,run:false,last:0};
  s.go=function(){if(reduce.matches){s.x=s.tg;s.v=0;o.render(s);return}if(!s.run){s.run=true;s.last=performance.now();requestAnimationFrame(step)}};
  function step(t){var dt=Math.min(.033,(t-s.last)/1000);s.last=t;if(!s.drag){var k=o.k||170,c=2*Math.sqrt(k)*(o.z||.8);s.v+=(-k*(s.x-s.tg)-c*s.v)*dt;s.x+=s.v*dt;
      if(Math.abs(s.v)<.002&&Math.abs(s.x-s.tg)<.0005){s.x=s.tg;s.v=0;o.render(s);s.run=false;return}}o.render(s);requestAnimationFrame(step)}
  s.to=function(t,v){s.tg=t;if(v!==undefined)s.v=v;s.go()};
  s.jump=function(t){s.x=s.tg=t;s.v=0;o.render(s)};
  return s}
/* while a drag is live nothing on the page can be selected, and a stray selection is cleared */
function grabbing(on){R.classList.toggle('dragging',on);if(on)try{getSelection().removeAllRanges()}catch(_){}}
/* pointer helper: 1:1 with grab offset, velocity from the last 90 ms, projection on release */
/* release is direction-aware: from open, a drag back past a quarter closes; from shut, a drag past a quarter opens */
function dragger(el,axis,size,spring,opt){var hist=[],grab=0,id=null,start=null,locked=false,from=0;
  function pos(e){return axis==='y'?-e.clientY/size():e.clientX/size()}
  el.addEventListener('pointerdown',function(e){if(spring.drag||(opt&&opt.disabled&&opt.disabled()))return;if(opt&&opt.ignore&&e.target.closest(opt.ignore))return;if(opt&&opt.stop)e.stopPropagation();if(e.pointerType==='mouse')e.preventDefault();id=e.pointerId;start={x:e.clientX,y:e.clientY};locked=!(opt&&opt.lockAxis);grab=pos(e)-spring.x;from=spring.tg>.5?1:0;hist=[{t:performance.now(),x:spring.x}];
    if(locked){spring.drag=true;el.setPointerCapture(id);grabbing(true);opt&&opt.down&&opt.down()}spring.go()});
  el.addEventListener('pointermove',function(e){if(e.pointerId!==id)return;
    if(!locked){var dx=Math.abs(e.clientX-start.x),dy=Math.abs(e.clientY-start.y);if(dx<8&&dy<8)return;if(dy>dx){id=null;return}locked=true;spring.drag=true;el.setPointerCapture(id);grabbing(true);grab=pos(e)-spring.x;opt&&opt.down&&opt.down()}
    var nx=pos(e)-grab,now=performance.now();hist.push({t:now,x:nx});while(hist.length>2&&now-hist[0].t>90)hist.shift();var h=hist[0];spring.v=(nx-h.x)/Math.max(.016,(now-h.t)/1000);spring.x=nx;opt.render(spring)});
  function up(e){if(e.pointerId!==id)return;id=null;if(!spring.drag)return;spring.drag=false;grabbing(false);opt&&opt.up&&opt.up();var last=hist[hist.length-1];if(performance.now()-last.t>80)spring.v=0;
    var end=spring.x+project(spring.v);spring.to(from?(end<.75?0:1):(end>.25?1:0))}
  el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up)}

/* ---------- 1. tissue guard ---------- */
var tip=D.getElementById('tip'),segFlat=D.getElementById('segFlat'),segFold=D.getElementById('segFold'),tsh=D.querySelector('.tshadow'),tshade=D.querySelector('.tshade'),thru=D.querySelector('.thru'),liftBtn=D.getElementById('liftBtn'),liftLbl=liftBtn.querySelector('span'),lyrs=[].slice.call(tip.querySelectorAll('.lyr'));
var flatIn=segFlat.firstElementChild,foldIn=segFold.firstElementChild,flap=segFold.querySelector('.flap'),foldLite=flap.querySelector('.fold-lite'),under=flap.querySelector('.under'),bend=tip.querySelector('.bend'),crease=flap.querySelector('.crease'),coverEl=D.getElementById('cover'),tclip=tip.querySelector('.tclip');
var sm=function(a,b,x){x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)},tabPark=60;
/* where the tab parks when the sheet is up: just clear of the title's overprint, on the bared plate */
function parkTab(){var t=D.getElementById('book-title').getBoundingClientRect(),r=tip.getBoundingClientRect();tabPark=Math.max(12,innerWidth>=900?24:t.bottom-r.top+20)}
/* sizes for the fold: the plate, its diagonal, and the oversized boxes that carry the two parts of the sheet */
var TG={W:1,H:1,BW:1,BH:1,dg:1,tabX:1},gx=.82,foldA0=-15;
function tsize(){var W=tip.offsetWidth||1,H=tip.offsetHeight||1,dg=Math.hypot(W,H),BW=Math.ceil(dg*2.2),BH=Math.ceil(dg*1.05);
  TG={W:W,H:H,BW:BW,BH:BH,dg:dg,tabX:liftBtn.offsetLeft+liftBtn.offsetWidth/2,tabY:liftBtn.offsetTop};
  [segFlat,segFold].forEach(function(e){e.style.width=BW+'px';e.style.height=BH+'px'});[flatIn,foldIn].forEach(function(e){e.style.width=W+'px';e.style.height=H+'px'});
  flap.style.width=BW+'px';flap.style.height=Math.ceil(dg)+'px';bend.style.width=BW+'px';tsh.style.width=BW+'px';tsh.style.height=Math.round(H*.3)+'px';tshade.style.height=Math.round(H*.22)+'px';
  tclip.style.perspective=Math.max(1000,Math.round(dg*1.6))+'px'}
/* the grab point sets the fold's tilt: right of centre lifts the right corner first (8 to 20 degrees), left lifts the left */
function aim(fx){gx=clamp(fx,.06,.94);var k=Math.min(1,Math.abs(gx-.5)/.42);foldA0=(gx>=.5?-1:1)*(8+12*k)}
var f2=function(n){return n.toFixed(2)};
/* the fold: a line through the grab point at the tilt, F = H(1 - p) down the plate there. The hinge side lies flat, the free side
   turns up about the line by th degrees. As p goes 0 to 1 the line runs to the hinge and levels, so the sheet ends folded back over
   the hinge, out of the plate's box. The tab rides the free edge. */
function fold(p){var W=TG.W,H=TG.H,BW=TG.BW,BH=TG.BH,pc=clamp(p,0,1),th=pc<=0?Math.max(p,-.06)*120:180*Math.pow(pc,.72),r=th*Math.PI/180,sn=Math.sin(r),cs=Math.cos(r);
  var al=foldA0*(1-sm(.45,.96,pc)),ar=al*Math.PI/180,sa=Math.sin(ar),ca=Math.cos(ar),fx=gx*W,fy=H*(1-pc),nx=-sa,ny=ca,dm=0;
  [[0,0],[W,0],[0,H],[W,H]].forEach(function(c){var d=(c[0]-fx)*nx+(c[1]-fy)*ny;if(d>dm)dm=d});
  var turn=' rotate('+f2(al)+'deg)',back=' rotate('+f2(-al)+'deg) translate('+f2(-fx)+'px,'+f2(-fy)+'px)';
  segFlat.style.transform='translate('+f2(fx-BW/2)+'px,'+f2(fy-BH)+'px)'+turn;flatIn.style.transform='translate('+f2(BW/2)+'px,'+BH+'px)'+back;
  segFold.style.transform='translate('+f2(fx-BW/2)+'px,'+f2(fy)+'px)'+turn+' rotateX('+f2(th)+'deg)';foldIn.style.transform='translate('+f2(BW/2)+'px,0)'+back;
  flap.style.transform='translate('+f2(fx)+'px,'+f2(fy)+'px)'+turn+' translate('+f2(-BW/2)+'px,0)';
  var ss=Math.max(0,sn),under1=sm(80,100,th),sc='scaleY('+(dm/TG.dg).toFixed(4)+')';
  under.style.transform=sc;foldLite.style.transform=sc;
  foldLite.style.opacity=(ss*(1-under1)).toFixed(3);under.style.opacity=under1.toFixed(3);crease.style.opacity=(ss*.8).toFixed(3);
  var edgeT='translate('+f2(fx-BW/2)+'px,'+f2(fy)+'px)'+turn;
  bend.style.transform=edgeT;bend.style.opacity=(Math.min(1,dm/18)*Math.sin(Math.min(r,2.6))*(1-sm(.85,1,pc))).toFixed(3);
  /* contact shadow: on the bared plate just past the fold line, deepest while the flap stands up */
  tsh.style.transform=edgeT+' scaleY('+(.25+Math.min(1,dm/H*2.2)*ss).toFixed(3)+')';tsh.style.opacity=(Math.min(1,dm/24)*ss*.9).toFixed(3);
  /* shade from the overhang on the flat part, once the flap leans back over it */
  tshade.style.transform='scaleY('+(.3+.7*Math.max(0,-cs)).toFixed(3)+')';tshade.style.opacity=(th>70?Math.min(1,(th-70)/40)*(1-sm(.82,1,pc)):0).toFixed(3);
  thru.style.opacity=(.5*(1-sm(0,.9,pc))).toFixed(3);
  /* the free edge under the tab, projected: it rises by d cos(tilt)(1 - cos th), and leans with the reflected edge */
  var d=(TG.tabX-fx)*nx+(H-fy)*ny,edge=H,rot=0;
  if(d>0){edge=H-d*ca*(1-cs);rot=Math.atan2(sa*ca*(1-cs),ca*ca+sa*sa*cs)*180/Math.PI*sm(0,30,d)}
  /* the tab keeps its rest offset from the edge (it hangs below it on phone, sits just inside it wide) and parks at the top */
  var o=TG.tabY,ty=Math.max(edge-(H-o),tabPark-12);if(ty<=tabPark-12+.5)rot=0;
  liftBtn.style.transform='translateY('+f2(ty-o)+'px) rotate('+f2(rot)+'deg)';
  return pc}
function tissueRender(s){var p=s.x<0?rb(s.x,1):s.x>1?1+rb(s.x-1,1):s.x,pc=fold(p);
  var q=1-pc;lyrs.forEach(function(l){var d=+l.dataset.depth||0,dx=+l.dataset.dx||0,dy=+l.dataset.dy||0;l.style.translate=(dx*d*2.2*q).toFixed(2)+'px '+(dy*d*1.4*q+d*.8*q).toFixed(2)+'px';l.style.scale=String(1+d*.006*q)});
  var up=s.tg>.5;if(liftBtn.getAttribute('aria-pressed')!==String(up)){liftBtn.setAttribute('aria-pressed',String(up));liftLbl.textContent=up?liftBtn.dataset.dn:liftBtn.dataset.up;tip.classList.toggle('up',up)}}
/* the hand sets the fold: where it grabs, and where it travels across the plate while it lifts */
var tipDown=false;
tip.addEventListener('pointerdown',function(e){if(e.target.closest('button'))return;var r=tip.getBoundingClientRect();tipDown=true;aim((e.clientX-r.left)/r.width)});
tip.addEventListener('pointermove',function(e){if(!tipDown||!TS.drag)return;var r=tip.getBoundingClientRect(),t=(e.clientX-r.left)/r.width;aim(gx+(clamp(t,.06,.94)-gx)*.35)});
['pointerup','pointercancel'].forEach(function(ev){tip.addEventListener(ev,function(){tipDown=false})});
tsize();
var TS=Spring({x:0,k:120,z:.86,render:tissueRender});
dragger(tip,'y',function(){return tip.getBoundingClientRect().height},TS,{render:tissueRender,ignore:'button'});
liftBtn.addEventListener('click',function(){aim(TG.tabX/TG.W);if(COMP_hint)COMP_hint();TS.to(TS.tg>.5?0:1)});
TS.jump(0);
COMP.tissue=function(p,g){if(g!==undefined)aim(g);TS.jump(p)};
/* the corner lift: the free edge curls a little off the plate, once, then rests */
function cornerLift(a){if(a>0)aim(.86);fold(a)}
COMP.corner=cornerLift;
/* first paint: hold the cut-out and glow layers until every plate layer has decoded (the placeholder carries 0 to 100 ms) */
var plateImgs=[].slice.call(tip.querySelectorAll('img'));
COMP.ready=Promise.all(plateImgs.map(function(im){return (im.decode?im.decode():Promise.resolve()).catch(function(){})})).then(function(){coverEl.classList.add('ready')});

/* the title is fitted to the column with canvas metrics, so it runs the full measure */
var titleEl=D.getElementById('book-title'),tCv=D.createElement('canvas').getContext('2d');
function fitTitle(){var cs=getComputedStyle(coverEl),wide=innerWidth>=900,col=coverEl.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
  tCv.font='400 100px Ultra, serif';var m=tCv.measureText('Weighing').width*1.01;var target=wide?Math.min(col*.74,1000):col+6;var fs=target/m*100;if(wide)fs=Math.min(fs,224);
  coverEl.style.setProperty('--tfs',fs.toFixed(1)+'px');parkTab();tsize();if(TS)tissueRender(TS)}
fitTitle();addEventListener('resize',fitTitle);

/* the corner lift: once, the free corner lifts off the plate a little and settles, so the hand knows the tissue lifts (instant stop on touch; none under reduced motion) */
(function(){if(reduce.matches)return;var t0=0,id=0,dead=false;function out(p){return 1-Math.pow(1-p,3)}function inout(p){return p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2}
function stop(){dead=true;cancelAnimationFrame(id);if(TS.x===0&&!TS.drag)cornerLift(0)}
tip.addEventListener("pointerdown",stop);liftBtn.addEventListener("click",stop);
function frame(t){if(dead)return;var e=t-t0,a=0;if(e<420)a=.075*out(e/420);else if(e<1120)a=.075;else if(e<2020)a=.075*(1-inout((e-1120)/900));else{cornerLift(0);return}
 if(TS.x===0&&!TS.drag)cornerLift(a);id=requestAnimationFrame(frame)}
COMP.ready.then(function(){setTimeout(function(){if(dead||TS.x!==0||TS.drag)return;t0=performance.now();id=requestAnimationFrame(frame)},180)})})();

})();
