# Upgrades the restored v20.1 homepage (run after addons.py): Sources links, Bodoni display face,
# living background, gilded buttons, focus and press polish.
P='hub/catalogue-redesign.html'
h=open(P,encoding='utf-8').read()
if 'class="aur"' in h: raise SystemExit('already applied')
css='''
@font-face{font-family:"Bodoni Moda";font-style:normal;font-weight:400 900;font-display:swap;src:url(/f/bodoni-var-normal.woff2) format("woff2")}
@font-face{font-family:"Bodoni Moda";font-style:italic;font-weight:400 900;font-display:swap;src:url(/f/bodoni-var-italic.woff2) format("woff2")}
:root{--display:"Bodoni Moda",Georgia,serif;--nf-display:"Bodoni Moda",Georgia,serif}
h1,h2,h3,.bk b,.door-t b,.ribbon span,.sheet-panel a{font-family:"Bodoni Moda",Georgia,serif;font-optical-sizing:auto;text-wrap:balance}
h1{font-weight:600;letter-spacing:-.02em}
.aur{position:fixed;inset:0;z-index:-1;overflow:hidden;pointer-events:none}
.aur i{position:absolute;width:75vmax;height:75vmax;border-radius:50%;opacity:.55;will-change:transform;animation:aur 46s ease-in-out infinite alternate}
.aur i:nth-child(1){left:-25vmax;top:-20vmax;background:radial-gradient(closest-side,#c9a24a66,transparent)}
.aur i:nth-child(2){right:-30vmax;top:25vh;background:radial-gradient(closest-side,#2dd4bf3a,transparent);animation-duration:58s;animation-delay:-14s}
.aur i:nth-child(3){left:10vw;bottom:-35vmax;background:radial-gradient(closest-side,#b23a334d,transparent);animation-duration:70s;animation-delay:-30s}
@keyframes aur{from{transform:translate3d(0,0,0) scale(1)}50%{transform:translate3d(9vw,6vh,0) scale(1.15)}to{transform:translate3d(-7vw,-8vh,0) scale(.95)}}
html.is-still .aur i,html[data-calm] .aur i{animation:none}
@media (prefers-reduced-motion:reduce){.aur i{animation:none}}
.btn,.sheet-close{position:relative;overflow:hidden;background:linear-gradient(180deg,#ecd590,#c9a24a 55%,#a5802f);border:1px solid #f0d98f;color:#1a130b;font-weight:700;letter-spacing:.02em;box-shadow:inset 0 1px 0 #fff7,inset 0 -2px 0 #0003,0 10px 24px -10px #c9a24acc;transition:transform .2s var(--ease-out),box-shadow .2s var(--ease-out),filter .2s}
.btn::after{content:"";position:absolute;inset:0;background:linear-gradient(105deg,transparent 35%,#fff7 50%,transparent 65%);transform:translateX(-130%);pointer-events:none}
@media (hover:hover) and (pointer:fine){.btn:hover{transform:translateY(-2px);filter:brightness(1.06);box-shadow:inset 0 1px 0 #fff8,inset 0 -2px 0 #0003,0 16px 30px -10px #c9a24a}.btn:hover::after{transform:translateX(130%);transition:transform .7s var(--ease-out)}}
.btn:active{transform:scale(.97);filter:brightness(.96)}
.chip{background:linear-gradient(180deg,#2a2118,#1b140e);border:1px solid #8f7747;box-shadow:inset 0 1px 0 #ffffff14,0 6px 16px -10px #000;transition:transform .2s var(--ease-out),border-color .2s,box-shadow .2s,background-color .2s,color .2s}
@media (hover:hover) and (pointer:fine){.chip:hover{border-color:#e6c668;box-shadow:inset 0 1px 0 #ffffff22,0 10px 22px -10px #c9a24a99}}
.chip:active{transform:scale(.97)}
.ico.sw{box-shadow:inset 0 1px 0 #ffffff1c}
.nav a:focus-visible,.btn:focus-visible,.chip:focus-visible,.bk:focus-visible,.ico:focus-visible,.sheet-panel a:focus-visible{outline:3px solid #e6c668;outline-offset:4px}
.bk b{font-weight:500}
@media (prefers-reduced-motion:reduce){.btn,.chip,.btn::after{transition:none}}
::selection{background:#c9a24a;color:#1a130b}
html{scrollbar-color:#8f7747 #16110d}
@media (prefers-reduced-motion:no-preference){html:not(.is-still):not([data-calm]) h1{background:linear-gradient(100deg,#f3ead8 18%,#e6c668 42%,#fff6d6 50%,#e6c668 58%,#f3ead8 82%) 0 0/260% 100%;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:gilt 11s ease-in-out infinite alternate}}
@keyframes gilt{from{background-position:100% 0}to{background-position:0 0}}
@media print{.aur{display:none}}
'''
h=h.replace('</head>','<style>'+css+'</style></head>',1)
h=h.replace('<a href="#guide" data-nav="nfc">NFC guide</a></nav>','<a href="#guide" data-nav="nfc">NFC guide</a><a href="/sources">Sources</a></nav>',1)
h=h.replace('<a href="#guide">NFC guide</a><a href="/topics">','<a href="#guide">NFC guide</a><a href="/sources">Sources</a><a href="/topics">',1)
h=h.replace('<li><a href="#shelf-close">Someone close to me</a></li>','<li><a href="/sources">Sources</a></li><li><a href="#shelf-close">Someone close to me</a></li>',1)
h=h.replace('</body>','<div class="aur" aria-hidden="true"><i></i><i></i><i></i></div></body>',1)
open(P,'w',encoding='utf-8').write(h);print('ok')
