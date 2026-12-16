# Applies the book-open panel and the meditation switch to the restored live homepage (v20.2 base).
import json,re
P='hub/catalogue-redesign.html'
h=open(P,encoding='utf-8').read()
if 'id="bkp"' in h: raise SystemExit('already applied')
d=json.load(open('design/hub-v18/data.json'))
B={b['slug']:{'t':b['title'],'l':b.get('line',''),'k':b.get('hook',''),'a':b.get('about',[])[:2],'g':b.get('gets',[])[:4],'f':b.get('for','')} for b in d['books']}
for b in d.get('bigger',[]) if isinstance(d.get('bigger'),list) else []:
    if isinstance(b,dict) and b.get('slug') and b['slug'] not in B: B[b['slug']]={'t':b['title'],'l':b.get('line',''),'k':b.get('hook',''),'a':b.get('about',[])[:2],'g':b.get('gets',[])[:4],'f':b.get('for','')}
css='''
/* ===== book opens beside its description; meditation switch ===== */
.bkp{position:fixed;inset:0;z-index:9930;display:grid;place-items:center;padding:16px;background:radial-gradient(120% 80% at 50% 0,color-mix(in srgb,var(--hue,#c9a24a) 50%,#0b0907),#0b0907 75%);opacity:0;visibility:hidden;transition:opacity .35s,visibility 0s .35s;overflow:auto}
.bkp[data-open]{opacity:1;visibility:visible;transition:opacity .35s}
.bkp-in{display:grid;grid-template-columns:minmax(180px,320px) minmax(0,520px);gap:clamp(24px,5vw,64px);align-items:center;max-width:960px;width:100%;margin:auto}
.bkp-cov{width:100%;height:auto;border-radius:4px;box-shadow:0 40px 80px -20px #000,0 30px 90px -30px var(--hue,#c9a24a);display:block;opacity:0}
.bkp-txt small{display:block;color:#c9a24a;letter-spacing:.2em;text-transform:uppercase;font:600 13px "Public Sans",system-ui,sans-serif;margin-bottom:12px}
.bkp-txt h3{font:400 clamp(34px,5vw,58px)/1.05 var(--display);margin:0 0 16px;color:#f3ead8}
.bkp-txt .k{font:italic 400 clamp(19px,2vw,24px)/1.35 var(--display);color:#e6c97a;margin:0 0 16px}
.bkp-txt p{color:#e6dcc9;font-size:clamp(16px,.5vw + 14px,19px);line-height:1.6;margin:0 0 14px;max-width:46ch}
.bkp-acts{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:24px}
.bkp-go{display:inline-flex;align-items:center;min-height:56px;padding:0 32px;border-radius:999px;background:linear-gradient(#e6c668,#c9a24a);color:#1a130b;font:700 17px "Public Sans",system-ui,sans-serif;text-decoration:none;box-shadow:0 10px 30px -10px #c9a24a;transition:transform .2s}
.bkp-go:hover{transform:translateY(-2px)}.bkp-go:active{transform:scale(.97)}
.bkp-x{min-height:48px;padding:0 20px;background:none;border:1px solid #ffffff40;border-radius:999px;color:#f3ead8;font:600 16px "Public Sans",system-ui,sans-serif;cursor:pointer}
html.bkp-on{overflow:hidden}
.bkp-g{list-style:none;margin:6px 0 14px;padding:0;display:grid;gap:8px;max-width:46ch}
.bkp-g li{position:relative;padding-left:26px;color:#f3ead8;font-size:clamp(15px,.4vw + 13px,17px);line-height:1.45}
.bkp-g li::before{content:"";position:absolute;left:4px;top:.55em;width:9px;height:9px;background:#c9a24a;transform:rotate(45deg);box-shadow:0 0 10px #c9a24a99}
.bkp-f{font:italic 400 16px/1.5 var(--display);color:#e6c97a;margin:0 0 6px;max-width:46ch}
.bkp[data-open] .bkp-txt>*,.bkp[data-open] #bkp-a>p,.bkp[data-open] .bkp-g li{animation:bkin .6s cubic-bezier(.2,.8,.2,1) both}
.bkp[data-open] .bkp-txt h3{animation-delay:.12s}.bkp[data-open] .k{animation-delay:.2s}.bkp[data-open] #bkp-a>p:nth-child(1){animation-delay:.28s}.bkp[data-open] #bkp-a>p:nth-child(2){animation-delay:.36s}.bkp[data-open] .bkp-g li:nth-child(1){animation-delay:.44s}.bkp[data-open] .bkp-g li:nth-child(2){animation-delay:.5s}.bkp[data-open] .bkp-g li:nth-child(3){animation-delay:.56s}.bkp[data-open] .bkp-g li:nth-child(4){animation-delay:.62s}.bkp[data-open] .bkp-acts{animation-delay:.7s}
@keyframes bkin{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.bkp[data-open] .bkp-txt>*,.bkp[data-open] #bkp-a>p,.bkp[data-open] .bkp-g li{animation:none}}html.bkp-on .nf-seal,html.bkp-on .med{display:none}html.bkp-on .med{display:none}
@media (max-width:720px){.bkp{place-items:start center;padding:72px 20px 40px}.bkp-in{grid-template-columns:1fr;text-align:center;justify-items:center}.bkp-cov{width:min(56vw,240px)}.bkp-txt p{margin-inline:auto}.bkp-acts{justify-content:center}.bkp-txt{display:flex;flex-direction:column;align-items:center}.bkp-acts{order:3;margin:8px 0 20px}#bkp-a{order:4}}
@media (prefers-reduced-motion:reduce){.bkp,.bkp[data-open]{transition:opacity .01s}}
.med{position:fixed;z-index:9939;left:16px;bottom:16px;display:flex;align-items:center;gap:10px;max-width:calc(100vw - 100px);min-height:48px;padding:8px 16px;border-radius:12px;background:#120d09ee;color:#f3ead8;border:2px solid #d4564c;font:600 14px/1.25 "Public Sans",system-ui,sans-serif;text-align:left;cursor:pointer;box-shadow:0 10px 30px -10px #000;transition:border-color .25s,box-shadow .25s}
.med i{flex:none;width:12px;height:12px;border-radius:50%;background:#d4564c;box-shadow:0 0 12px #d4564c;transition:background .25s,box-shadow .25s}
.med[aria-pressed=true]{border-color:#3fbf7a;box-shadow:0 0 0 3px #3fbf7a33,0 10px 30px -10px #000}
.med[aria-pressed=true] i{background:#3fbf7a;box-shadow:0 0 12px #3fbf7a}
.med:focus-visible{outline:3px solid #e6c668;outline-offset:3px}
@media (max-width:720px){.med{bottom:calc(12px + env(safe-area-inset-bottom));left:12px;min-height:44px;padding:6px 12px;font-size:13px;max-width:calc(100vw - 92px)}}
@media print{.med,.bkp{display:none}}
'''
html='''<div class="bkp" id="bkp" role="dialog" aria-modal="true" aria-labelledby="bkp-h" hidden><div class="bkp-in"><img class="bkp-cov" id="bkp-c" alt=""><div class="bkp-txt"><small id="bkp-l"></small><h3 id="bkp-h"></h3><p class="k" id="bkp-k"></p><div id="bkp-a"></div><ul class="bkp-g" id="bkp-g"></ul><p class="bkp-f" id="bkp-f"></p><div class="bkp-acts"><a class="bkp-go" id="bkp-go" href="/">Click to read</a><button class="bkp-x" id="bkp-x" type="button">Close</button></div></div></div></div>
<button class="med" id="med" type="button" aria-pressed="false"><i aria-hidden="true"></i><span id="med-t">Shae's guided meditation: off</span></button>'''
js='''<script>(function(){
var B=%s,pop=document.getElementById('bkp'),cv=document.getElementById('bkp-c'),last=null,red=matchMedia('(prefers-reduced-motion:reduce)').matches;
function open(a){var s=a.getAttribute('href').replace(/^\\//,'').split('/')[0],b=B[s];if(!b)return false;
var img=a.querySelector('img'),r=(a.querySelector('.cov')||a).getBoundingClientRect();last=a;
cv.src=img?img.src.replace(/-(340|480)\\./,'-760.'):'';cv.srcset='';
document.getElementById('bkp-l').textContent=b.l;document.getElementById('bkp-h').textContent=b.t;document.getElementById('bkp-k').textContent=b.k;
document.getElementById('bkp-a').innerHTML=b.a.map(function(t){return '<p></p>'}).join('');
[].forEach.call(document.getElementById('bkp-a').children,function(p,i){p.textContent=b.a[i]});
document.getElementById('bkp-g').innerHTML=b.g.map(function(){return '<li></li>'}).join('');[].forEach.call(document.getElementById('bkp-g').children,function(l,i){l.textContent=b.g[i]});var fe=document.getElementById('bkp-f');fe.textContent=b.f?'Who it is for: '+b.f:'';
document.getElementById('bkp-go').href=a.getAttribute('href');
pop.hidden=false;document.documentElement.classList.add('bkp-on');
requestAnimationFrame(function(){pop.setAttribute('data-open','');cv.style.opacity=1;
 if(!red&&cv.animate){var e=cv.getBoundingClientRect(),dx=r.left-e.left,dy=r.top-e.top,sx=r.width/e.width;
  cv.animate([{transformOrigin:'0 0',transform:'translate('+dx+'px,'+dy+'px) scale('+sx+') rotate(-3deg)'},{transformOrigin:'0 0',transform:'none'}],{duration:650,easing:'cubic-bezier(.2,.8,.2,1)'});}
 document.getElementById('bkp-x').focus({preventScroll:true});});return true}
function close(){pop.removeAttribute('data-open');document.documentElement.classList.remove('bkp-on');cv.style.opacity=0;setTimeout(function(){pop.hidden=true},360);if(last)last.focus({preventScroll:true})}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a.bk');if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;if(open(a))e.preventDefault()},true);
document.getElementById('bkp-x').addEventListener('click',close);
pop.addEventListener('click',function(e){if(e.target===pop)close()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!pop.hidden)close()});
var m=document.getElementById('med'),t=document.getElementById('med-t'),au=null;
function set(on){m.setAttribute('aria-pressed',on);t.textContent="Shae's guided meditation: "+(on?'on':'off')}
m.addEventListener('click',function(){if(!au){au=new Audio('/media/v18/meditation.mp3');au.preload='auto';au.addEventListener('ended',function(){set(false)});au.addEventListener('timeupdate',function(){if(au.duration)m.style.setProperty('--p',au.currentTime/au.duration)});au.addEventListener('pause',function(){set(false)});au.addEventListener('playing',function(){set(true)})}
 if(au.paused){au.play().catch(function(){set(false)})}else{au.pause()}});
})();</script>''' % json.dumps(B)
h=h.replace('</style>','<style>'+css+'</style>',1) if False else h.replace('</head>','<style>'+css+'</style></head>',1)
h=h.replace('</body>',html+js+'</body>',1)
open(P,'w',encoding='utf-8').write(h)
print('ok',len(B))
