/* The chapter title is set in metal type, inked, pressed onto the sheet, once, as the page arrives. Decorative; the h1 never changes and is visible if anything here fails. Nothing stored. */
(function(){"use strict";var imp=document.querySelector('.imp');if(!imp||!imp.animate)return;
if(matchMedia('(prefers-reduced-motion: reduce)').matches||document.documentElement.hasAttribute('data-discreet')||document.body.hasAttribute('data-quiet')){imp.classList.add('done');return}
var stick=imp.querySelector('.stick'),type=imp.querySelector('.stick-type'),ink=imp.querySelector('.stick-ink'),roller=imp.querySelector('.roller'),platen=imp.querySelector('.platen'),txt=stick.getAttribute('data-t')||'';
type.innerHTML=txt.split(' ').map(function(w){return '<span style="white-space:nowrap">'+w.split('').map(function(c){return '<span class="s">'+c.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</span>'}).join('')+'</span>'}).join('<span class="s" style="opacity:.55"> </span>');
ink.textContent=txt;
function go(el,frames,ms,ease){return el.animate(frames,{duration:ms,easing:ease,fill:'forwards'}).finished}
var started=false;
function play(){if(started)return;started=true;var W=imp.offsetWidth;stick.style.visibility='visible';
 go(stick,[{opacity:0,transform:'translateY(18px)'},{opacity:1,transform:'none'}],350,'cubic-bezier(.23,1,.32,1)').then(function(){
  roller.style.visibility='visible';
  ink.animate([{clipPath:'inset(0 0 0 100%)'},{clipPath:'inset(0 0 0 0)'}],{duration:550,easing:'ease-in-out',fill:'forwards'});
  return go(roller,[{opacity:1,transform:'translateX(-40px)'},{opacity:1,transform:'translateX('+(W+10)+'px)'}],550,'ease-in-out')}).then(function(){
  roller.style.visibility='hidden';roller.style.display='none';platen.style.visibility='visible';
  return go(platen,[{opacity:0,transform:'translateY(-70px)'},{opacity:1,transform:'none'}],220,'cubic-bezier(.64,0,.78,0)')}).then(function(){
  stick.style.visibility='hidden';imp.classList.add('done');
  return go(platen,[{opacity:1,transform:'none'},{opacity:0,transform:'translateY(-56px)'}],450,'cubic-bezier(.16,1,.3,1)')}).then(function(){platen.style.visibility='hidden';platen.style.display='none';stick.style.display='none'}).catch(function(){imp.classList.add('done')})}
var r=imp.getBoundingClientRect();if(r.bottom<0){imp.classList.add('done');return}
function gone(){if(imp.getBoundingClientRect().bottom<0){started=true;imp.classList.add('done');removeEventListener('scroll',gone)}}addEventListener('scroll',gone,{passive:true});
function arm(){if('IntersectionObserver' in window&&r.top>innerHeight*.72){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();play()}},{threshold:.3});io.observe(imp)}else play()}
(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(function(){setTimeout(arm,120)});
})();
