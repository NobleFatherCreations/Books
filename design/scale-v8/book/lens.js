(function(){"use strict";var D=document,R=D.documentElement,reduce=matchMedia("(prefers-reduced-motion: reduce)");
var clamp=function(v,a,b){return v<a?a:v>b?b:v};function rb(o,d){return o*d*.55/(d+.55*Math.abs(o))}function project(v){return v*.998/(1-.998)/1000}
var sm=function(a,b,x){x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};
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

function lens(root){var says=root.querySelector('.says'),stage=root.querySelector('.lens-stage'),fr=root.querySelector('.frisket'),msh=root.querySelector('.m-shadow'),grip=root.querySelector('.grip'),both=root.querySelector('[data-both]'),sh=root.querySelector('.sh8');
  var tilt=0,W=1,stamped=false,stampAnim=null,T={vt0:grip.getAttribute('data-vt0'),vt1:grip.getAttribute('data-vt1'),vtn:grip.getAttribute('data-vtn'),on:both.getAttribute('data-on'),off:both.textContent};
  function measure(){W=stage.getBoundingClientRect().width||1}
  function stamp(on,instant){if(on===stamped&&!instant)return;stamped=on;if(stampAnim){stampAnim.cancel();stampAnim=null}
    if(instant||reduce.matches||!says.animate){says.style.opacity=on?1:0;says.style.transform='rotate(-1.4deg)';return}
    says.style.opacity=on?1:0;says.style.transform='rotate(-1.4deg)';
    stampAnim=on?says.animate([{opacity:0,transform:'rotate(-1.4deg) translateY(-10px) scale(1.07)'},{opacity:1,transform:'rotate(-1.4deg) translateY(2px) scale(.985)',offset:.62},{opacity:1,transform:'rotate(-1.4deg) translateY(0) scale(1)'}],{duration:230,easing:'cubic-bezier(.3,.0,.2,1)'})
      :says.animate([{opacity:1,transform:'rotate(-1.4deg) translateY(0)'},{opacity:0,transform:'rotate(-1.4deg) translateY(-6px)'}],{duration:130,easing:'ease-in'})}
  function render(s){var p=s.x<0?rb(s.x,1):s.x>1?1+rb(s.x-1,1):s.x,pc=clamp(p,0,1);
    var lift=sm(0,.12,pc),ang=12*lift+148*clamp(p,-.08,1.04),z=34*lift+26*pc;
    var tt=clamp(s.v*2.4,-5,5);tilt+=(tt-tilt)*.25;
    var sw=sm(.06,.55,pc);
    fr.style.transform='translate('+(-18*sw).toFixed(2)+'%,'+(-lift*3+pc*4).toFixed(2)+'%) translateZ('+z.toFixed(1)+'px) rotateY('+ang.toFixed(2)+'deg) rotateZ('+(-tilt-pc*8).toFixed(2)+'deg)';
    var mo=1-sm(.8,1,p);fr.style.setProperty('--mo',mo.toFixed(3));
    fr.style.setProperty('--so',((1-sm(.16,.42,pc))*mo).toFixed(3));
    var r=ang*Math.PI/180,cx=Math.max(.06,Math.abs(Math.cos(r)));
    msh.style.transform='translate('+(6+30*lift+30*pc).toFixed(1)+'px,'+(9+20*lift+26*pc).toFixed(1)+'px) scaleX('+cx.toFixed(3)+') rotateZ('+(-tilt-pc*8).toFixed(2)+'deg)';
    msh.style.opacity=((.7-.25*lift)*(1-sm(.25,.5,pc))).toFixed(3);
    if(!root.classList.contains('both')){if(pc>=.55)stamp(true);else if(pc<.5)stamp(false)}
    grip.style.transform='translateX('+((W-64)*clamp(p,-.06,1.06)).toFixed(1)+'px) rotate('+(-tilt).toFixed(2)+'deg)';
    var n=Math.round(pc*100);grip.setAttribute('aria-valuenow',n);grip.setAttribute('aria-valuetext',n===0?T.vt0:n===100?T.vt1:T.vtn.replace('{n}',n))}
  var S=Spring({x:0,k:150,z:.8,render:render});
  var off=function(){return root.classList.contains('both')};
  dragger(stage,'x',function(){return W*.75},S,{render:render,lockAxis:true,disabled:off,ignore:'.grip'});
  dragger(grip,'x',function(){return W-64},S,{render:render,disabled:off,stop:true});
  grip.addEventListener('keydown',function(e){var st={ArrowRight:.1,ArrowUp:.1,ArrowLeft:-.1,ArrowDown:-.1,PageUp:.25,PageDown:-.25}[e.key];var t=S.tg;
    if(st!==undefined)t=clamp(Math.round((t+st)*100)/100,0,1);else if(e.key==='Home')t=0;else if(e.key==='End')t=1;else return;e.preventDefault();S.to(t)});
  both.addEventListener('click',function(){var on=!root.classList.contains('both');root.classList.toggle('both',on);both.setAttribute('aria-pressed',String(on));both.textContent=on?T.on:T.off;stage.style.paddingBottom=on?(says.offsetHeight+24)+'px':'';if(!on){measure();render(S)}});
  addEventListener('resize',function(){measure();render(S)});
  measure();render(S);
  if(reduce.matches)both.click()}
[].slice.call(D.querySelectorAll('.lens8')).forEach(lens);
})();
