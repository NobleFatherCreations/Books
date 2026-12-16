# Adds the one-sentence meditation on/off box to the v25 homepage build.
P='hub/catalogue-redesign.html'
h=open(P,encoding='utf-8').read()
if 'id="med"' in h: raise SystemExit('already applied')
css='''.med{position:fixed;z-index:60;left:16px;bottom:16px;display:flex;align-items:center;gap:10px;max-width:calc(100vw - 32px);min-height:48px;padding:8px 16px;border-radius:12px;background:#120d09f2;color:#f3ead8;border:2px solid #e0685c;font:600 14px/1.25 "Hanken Grotesk",system-ui,sans-serif;text-align:left;cursor:pointer;box-shadow:0 10px 30px -10px #000;transition:border-color .25s,box-shadow .25s}
.med i{flex:none;width:12px;height:12px;border-radius:50%;background:#e0685c;box-shadow:0 0 12px #e0685c;transition:background .25s,box-shadow .25s}
.med[aria-pressed=true]{border-color:#3fbf7a;box-shadow:0 0 0 3px #3fbf7a33,0 10px 30px -10px #000}
.med[aria-pressed=true] i{background:#3fbf7a;box-shadow:0 0 12px #3fbf7a}
.med:focus-visible{outline:3px solid #e6c668;outline-offset:3px}
@media (max-width:720px){.med{bottom:72px;left:12px;font-size:13.5px}}
@media print{.med{display:none}}'''
html='<button class="med" id="med" type="button" aria-pressed="false"><i aria-hidden="true"></i><span id="med-t">Shae\'s guided meditation: off</span></button>'
js='''<script>(function(){var m=document.getElementById('med'),t=document.getElementById('med-t'),au=null;
function set(on){m.setAttribute('aria-pressed',on);t.textContent="Shae's guided meditation: "+(on?'on':'off')}
function tog(){if(!au){au=new Audio('/media/v18/meditation.mp3');au.preload='auto';au.addEventListener('ended',function(){set(false)});au.addEventListener('pause',function(){set(false)});au.addEventListener('playing',function(){set(true)})}
 if(au.paused){au.play().catch(function(){set(false)})}else{au.pause()}}
m.addEventListener('click',tog);
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-med]');if(b){e.preventDefault();e.stopPropagation();tog()}},true);
})();</script>'''
h=h.replace('</head>','<style>'+css+'</style></head>',1).replace('</body>',html+js+'</body>',1)
open(P,'w',encoding='utf-8').write(h);print('ok')
