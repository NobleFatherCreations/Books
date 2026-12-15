(function(){"use strict";var D=document,reduce=matchMedia("(prefers-reduced-motion: reduce)"),COMP={};var clamp=function(v,a,b){return v<a?a:v>b?b:v};
var scene=D.getElementById("gradient8");if(!scene)return;
var scaleSvg=D.querySelector('#scaleWrap8 svg');
function ScaleEngine(svg){var beam=svg.querySelector('.beam'),hL=svg.querySelector('.hang-l'),hR=svg.querySelector('.hang-r');var P={x:320,y:132},L=222,th=0,w=0,tg=0,last=0,run=false,k=64,z=.36;
  function draw(){beam.setAttribute('transform','rotate('+th.toFixed(3)+' '+P.x+' '+P.y+')');var r=th*Math.PI/180,c=Math.cos(r),s=Math.sin(r),sw=clamp(-w*.07,-7,7);
    hL.setAttribute('transform','translate('+(P.x-L*c).toFixed(2)+' '+(P.y-L*s).toFixed(2)+') rotate('+sw.toFixed(2)+')');hR.setAttribute('transform','translate('+(P.x+L*c).toFixed(2)+' '+(P.y+L*s).toFixed(2)+') rotate('+sw.toFixed(2)+')')}
  function tick(t){var dt=Math.min(.033,(t-last)/1000);last=t;var c=2*Math.sqrt(k)*z;w+=(-k*(th-tg)-c*w)*dt;th+=w*dt;draw();if(Math.abs(w)<.02&&Math.abs(th-tg)<.02){th=tg;w=0;draw();run=false;return}requestAnimationFrame(tick)}
  draw();return{set:function(a,imp){tg=a;w+=imp||0;if(reduce.matches){th=tg;w=0;draw();return}if(!run){run=true;last=performance.now();requestAnimationFrame(tick)}},jump:function(a){th=tg=a;w=0;draw()}}}
var ANG=function(i){return -12+i*4};             /* seven positions across ±12 degrees */
var engine=ScaleEngine(scaleSvg);
var rows=[].slice.call(D.querySelectorAll('#ledger8 li')),notches=[].slice.call(scaleSvg.querySelectorAll('.notch')),slips=[].slice.call(scaleSvg.querySelectorAll('.sl8')),drum=D.querySelector('.drum-strip'),nowT=D.getElementById('nowT8');
var NAMES=['rude','thoughtless','inconsiderate','unkind','harmful','controlling','abusive'],cur=-1,nameTl=null;
var fitCv=D.createElement('canvas').getContext('2d');
function fitSize(word){var box=nowT.parentNode.getBoundingClientRect().width||300,max=parseFloat(getComputedStyle(nowT.parentNode).height)/1.0;fitCv.font='400 100px Ultra, serif';var w=fitCv.measureText(word).width*1.0;return Math.min(max,box/w*100*.98)}
function setName(word){nowT.innerHTML=word.split('').map(function(c){return '<i>'+c+'</i>'}).join('');nowT.style.fontSize=fitSize(word)+'px'}
function inkRow(li,on,instant){var ink=li.querySelector('.ink'),wipe=li.querySelector('.wipe');
  if(instant||!window.gsap||reduce.matches){ink.style.clipPath=on?'inset(0 0% 0 0)':'inset(0 100% 0 0)';wipe.style.transform='scaleX(0)';return}
  gsap.killTweensOf([ink,wipe]);
  if(on){gsap.fromTo(wipe,{scaleX:0,autoAlpha:1},{scaleX:1,duration:.42,ease:'power2.out'});gsap.to(wipe,{autoAlpha:0,duration:.3,delay:.5});gsap.fromTo(ink,{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.46,ease:'power2.out'})}
  else gsap.to(ink,{clipPath:'inset(0 100% 0 0)',duration:.22,ease:'power2.in'})}
var stepTl=null;
/* one step = one timeline. The old sorts lift out; then on the same beat the drum turns, the row inks,
   the new word sets and the beam takes its impulse, so the entry, the row and the word land together */
function setIdx(i,instant){if(i===cur)return;var up=i>cur,prev=cur;cur=i;
  var still=instant||!window.gsap||reduce.matches;
  function land(){
    rows.forEach(function(li,n){var was=n<=prev,now=n<=i;li.classList.toggle('on',n===i);li.setAttribute('aria-current',n===i?'step':'false');li.classList.toggle('inked',now);if(was!==now||still)inkRow(li,now,still)});
    notches.forEach(function(nt,n){nt.classList.toggle('on',n===i)});
    slips.forEach(function(sl,n){var on=n<i,was=sl.classList.contains('in');sl.classList.toggle('in',on);
      if(still){sl.style.opacity=on?1:0;sl.style.transform='';return}
      if(on&&!was)gsap.fromTo(sl,{y:-150,opacity:1},{y:0,duration:.6,ease:'power4.out'});else if(!on&&was)gsap.to(sl,{y:-150,opacity:0,duration:.25,ease:'power2.in'})});
    if(!still)gsap.to(drum,{yPercent:-100/7*i,duration:.34,ease:'power3.out'});else drum.style.transform='translateY('+(-100/7*i)+'%)';
    if(still)engine.jump(ANG(i));else engine.set(ANG(i),up?30:-30);
    panState(scaleSvg,i);placeLedger(i,still)}
  if(stepTl){stepTl.progress(1);stepTl.kill();stepTl=null}
  if(still){setName(NAMES[i]);land();return}
  var old=nowT.querySelectorAll('i');stepTl=gsap.timeline();
  if(old.length)stepTl.to(old,{yPercent:-110,autoAlpha:0,duration:.12,ease:'power2.in',stagger:.01});
  stepTl.addLabel('land','>');
  stepTl.add(function(){setName(NAMES[i]);land()},'land');
  stepTl.add(function(){gsap.fromTo(nowT.querySelectorAll('i'),{yPercent:-120,autoAlpha:0},{yPercent:0,autoAlpha:1,duration:.24,ease:'power3.out',stagger:.022})},'land');
}
/* the heart (what it felt like) cools to ash and shrinks one step per entry, while the evidence pan fills */
function panState(svg,i){var hg=svg.querySelector('.heart-g'),hot=svg.querySelector('.heart-hot'),ash=svg.querySelector('.heart-ash'),ev=svg.querySelector('.ev-g');if(!hg)return;var t=i/6;
  hg.style.transform='scale('+(1-.38*t).toFixed(3)+')';hot.style.opacity=(1-t).toFixed(3);ash.style.opacity=Math.min(1,t*1.2).toFixed(3);ev.style.transform='scale('+(.72+.34*t).toFixed(3)+')'}
/* phone: the ledger is a window under a fixed scale band. It scrolls so the current entry is whole, with as many whole
   earlier entries above it as fit, and the blank entries still to come below. Wide, the whole ledger is set out. */
var lgEl=D.getElementById('ledger8'),lwin=D.getElementById('lwin8');
function placeLedger(i,instant){var view=lgEl.parentNode,flat=innerWidth>=900||D.getElementById('gradient8').classList.contains('still');
  /* snapped to whole rows: the window starts on a row's top rule, so no entry is ever sliced under the header */
  var y=0;if(!flat&&i>=0){var vh=view.clientHeight,bot=rows[i].offsetTop+rows[i].offsetHeight+(i===rows.length-1?4:40);
    for(var k=0;k<=i;k++){y=rows[k].offsetTop;if(bot-y<=vh)break}}
  if(!window.gsap||instant||reduce.matches){if(window.gsap)gsap.set(lgEl,{y:-y});else lgEl.style.transform='translateY('+(-y)+'px)';return}
  gsap.to(lgEl,{y:-y,duration:.5,ease:'power3.out',overwrite:true})}
/* phone: the balance sits down on the name under it; wide: it is centred in its column */
function sizeScene(){scaleSvg.setAttribute('preserveAspectRatio',innerWidth>=900?'xMidYMid meet':'xMidYMax meet');placeLedger(cur,true)}
setIdx(0,true);


D.fonts&&D.fonts.ready.then(function(){nowT.style.fontSize=fitSize(NAMES[cur])+'px';sizeScene();if(window.ScrollTrigger)ScrollTrigger.refresh()});
addEventListener('resize',function(){sizeScene()});
sizeScene();
if(window.gsap&&window.ScrollTrigger){gsap.registerPlugin(ScrollTrigger);var mm=gsap.matchMedia();
 mm.add({motion:'(prefers-reduced-motion: no-preference)',still:'(prefers-reduced-motion: reduce)',wide:'(min-width: 900px)'},function(ctx){var c=ctx.conditions;
  if(c.still){scene.classList.add('still');rows.forEach(function(li){li.querySelector('.ink').style.clipPath='none'});
   rows.forEach(function(li,i){if(li.querySelector('.mini'))return;var s=scaleSvg.cloneNode(true);s.classList.add('mini');s.setAttribute('aria-hidden','true');
    s.querySelectorAll('[id]').forEach(function(n){n.id=n.id+'-m'+i});s.innerHTML=s.innerHTML.replace(/url\(#(c[a-z0-9]+)\)/g,'url(#$1-m'+i+')');
    li.querySelector('.ink').appendChild(s);ScaleEngine(s).jump(ANG(i));panState(s,i);[].slice.call(s.querySelectorAll('.sl8')).forEach(function(w,n){w.style.opacity=n<i?1:0});[].slice.call(s.querySelectorAll('.notch')).forEach(function(w,n){w.classList.toggle('on',n===i)})});
   return function(){scene.classList.remove('still');rows.forEach(function(li){var s=li.querySelector('.mini');if(s)s.remove()})}}
  var st=gsap.timeline({onUpdate:function(){setIdx(Math.round(this.time()))},scrollTrigger:{id:'gradient8',trigger:scene,start:'top top',end:function(){return '+='+Math.round(innerHeight*(c.wide?4.2:3.6))},pin:true,scrub:.4,snap:{snapTo:'labels',inertia:false,duration:{min:.2,max:.5},delay:.05,ease:'power2.inOut'}}});
  for(var i=0;i<7;i++)st.addLabel('p'+i,i);st.to({},{duration:6})});
 addEventListener('load',function(){ScrollTrigger.refresh()})}
else{scene.classList.add('still')}
})();
