/* The contents dial: 59 tally ticks in six groups, a hand that swings to the movement in view. Decorative (aria-hidden); the list below is the real contents. Nothing stored. */
(function(){"use strict";var D=document,path=D.querySelector('ol.path');if(!path)return;
var rows=[].slice.call(path.children),reduce=matchMedia("(prefers-reduced-motion: reduce)");
var COUNTS=rows.map(function(li){return li.querySelectorAll('details>ol>li').length}),ROMAN=['I','II','III','IV','V','VI'];
var NS='http://www.w3.org/2000/svg',CX=180,CY=176,RA=150,total=COUNTS.reduce(function(a,b){return a+b},0)+5*2.2,a=-90,mids=[];
var box=D.createElement('div');box.className='dialbox';box.setAttribute('aria-hidden','true');
var svg=D.createElementNS(NS,'svg');svg.setAttribute('class','tdial');svg.setAttribute('viewBox','0 0 360 200');
var h='<path d="M'+(CX-RA-14)+' '+CY+' A'+(RA+14)+' '+(RA+14)+' 0 0 1 '+(CX+RA+14)+' '+CY+'" fill="none" class="tick" stroke-width="3"/>';
COUNTS.forEach(function(n,m){h+='<g class="sec" data-m="'+m+'">';var a0=a;for(var i=0;i<n;i++){var r=a*Math.PI/180,l=(i%5===4)?20:12;
 h+='<line class="tick" x1="'+(CX+Math.sin(r)*RA).toFixed(1)+'" y1="'+(CY-Math.cos(r)*RA).toFixed(1)+'" x2="'+(CX+Math.sin(r)*(RA-l)).toFixed(1)+'" y2="'+(CY-Math.cos(r)*(RA-l)).toFixed(1)+'"/>';a+=180/total}
 var mid=(a0+a-180/total)/2;mids.push(mid);var rr=mid*Math.PI/180;h+='<text class="sec-l" x="'+(CX+Math.sin(rr)*(RA-40)).toFixed(1)+'" y="'+(CY-Math.cos(rr)*(RA-40)+5).toFixed(1)+'">'+ROMAN[m]+'</text></g>';a+=180/total*2.2});
h+='<g class="hand"><path d="M'+(CX-5)+' '+CY+' L'+CX+' '+(CY-RA+26)+' L'+(CX+5)+' '+CY+'Z" class="k"/><path d="M'+(CX-3)+' '+(CY-RA+46)+' L'+CX+' '+(CY-RA+26)+' L'+(CX+3)+' '+(CY-RA+46)+'Z" class="kv"/><circle cx="'+CX+'" cy="'+CY+'" r="11" class="k"/><circle cx="'+CX+'" cy="'+CY+'" r="4" class="kv"/></g><path d="M'+(CX-RA-24)+' '+(CY+2)+' H'+(CX+RA+24)+'" class="tick" stroke-width="3"/>';
svg.innerHTML=h;box.appendChild(svg);path.parentNode.insertBefore(box,path);
/* tally marks, in groups of five, beside each movement's chapter count */
rows.forEach(function(li,i){var c=li.querySelector('.cnt');if(!c)return;var n=COUNTS[i],d='',x=2,s=D.createElementNS(NS,'svg');
 for(var k=0;k<n;k++){var g=k%5;if(g===4){d+='M'+(x-30)+',18 L'+(x-2)+',4 ';x+=10}else{d+='M'+x+','+(3+(k*7%3))+' L'+(x+(k%2?1:-1))+',20 ';x+=7}}
 s.setAttribute('viewBox','0 0 '+(x+2)+' 24');s.setAttribute('width',x+2);s.setAttribute('height',20);s.setAttribute('class','tally');s.setAttribute('aria-hidden','true');s.innerHTML='<path d="'+d+'"/>';c.insertBefore(s,c.firstChild)});
var hand=svg.querySelector('.hand'),secs=[].slice.call(svg.querySelectorAll('.sec')),cur=-1,ha={a:0},raf=0;
function draw(){hand.setAttribute('transform','rotate('+ha.a.toFixed(2)+' '+CX+' '+CY+')')}
function swing(m){if(m===cur)return;cur=m;secs.forEach(function(s,i){s.classList.toggle('on',i===m)});rows.forEach(function(r,i){r.classList.toggle('on',i===m)});
 var to=mids[m];if(reduce.matches){ha.a=to;draw();return}cancelAnimationFrame(raf);var from=ha.a,t0=performance.now();
 (function step(t){var p=Math.min(1,(t-t0)/450),e=1-Math.pow(1-p,3);ha.a=from+(to-from)*e;draw();if(p<1)raf=requestAnimationFrame(step)})(t0)}
swing(0);ha.a=mids[0];draw();
var q=false;function pick(){q=false;var pr=path.getBoundingClientRect();if(pr.bottom<0||pr.top>innerHeight)return;var m=0;
 if(innerWidth>=900){var line=innerHeight*.45,best=1e9;rows.forEach(function(r,i){var b=r.getBoundingClientRect(),d=Math.abs((b.top+b.bottom)/2-line);if(d<best){best=d;m=i}})}
 else{var edge=box.getBoundingClientRect().bottom+12;m=rows.length-1;for(var i=0;i<rows.length;i++){if(rows[i].getBoundingClientRect().bottom>edge+24){m=i;break}}}
 swing(m)}
addEventListener('scroll',function(){if(!q){q=true;requestAnimationFrame(pick)}},{passive:true});addEventListener('resize',pick);pick();
})();
