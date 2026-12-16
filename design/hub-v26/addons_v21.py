# Brand banner as the opening, faint banner + stars as a living backdrop, new door imagery (no figures).
P='hub/catalogue-redesign.html'
h=open(P,encoding='utf-8').read()
if 'class="banner"' in h: raise SystemExit('already applied')
css='''
.doors-head h1{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.banner{position:relative;margin:0 auto;width:min(1080px,100%);-webkit-mask-image:radial-gradient(ellipse 62% 60% at 50% 50%,#000 42%,transparent 100%);mask-image:radial-gradient(ellipse 62% 60% at 50% 50%,#000 42%,transparent 100%)}
.banner img{display:block;width:100%;height:auto;transform-origin:68% 45%}
@media (prefers-reduced-motion:no-preference){html:not(.is-still):not([data-calm]) .banner img{animation:kb 34s ease-in-out infinite alternate}}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.05) translate3d(-.8%,.6%,0)}}
.doors{min-height:0}
.doors .wrap{gap:var(--s3)}
.deck{display:none!important}
.door-t{opacity:1!important}
.door-t img{object-fit:cover}
.aur::before{content:"";position:absolute;inset:-4%;background:url(/media/v18/brand-figure-900.webp) right 6%/auto 105vh no-repeat;opacity:.2;-webkit-mask-image:linear-gradient(90deg,transparent 8%,#000 60%);mask-image:linear-gradient(90deg,transparent 8%,#000 60%);mix-blend-mode:screen;animation:bgdrift 60s ease-in-out infinite alternate}
@keyframes bgdrift{from{transform:scale(1) translate3d(0,0,0)}to{transform:scale(1.1) translate3d(-3%,2%,0)}}
.aur::after{content:"";position:absolute;inset:0;background:radial-gradient(1.4px 1.4px at 12% 22%,#f6e3a8,transparent),radial-gradient(1.2px 1.2px at 78% 14%,#fff,transparent),radial-gradient(1.6px 1.6px at 44% 62%,#e6c668,transparent),radial-gradient(1px 1px at 88% 70%,#fff,transparent),radial-gradient(1.3px 1.3px at 27% 86%,#f6e3a8,transparent),radial-gradient(1px 1px at 63% 38%,#fff,transparent);background-size:340px 340px;opacity:.55;animation:twinkle 7s ease-in-out infinite alternate,stardrift 140s linear infinite}
@keyframes twinkle{from{opacity:.25}to{opacity:.7}}
@keyframes stardrift{to{background-position:-340px 340px}}
html.is-still .aur::before,html.is-still .aur::after,html[data-calm] .aur::before,html[data-calm] .aur::after{animation:none}
@media (prefers-reduced-motion:reduce){.aur::before,.aur::after{animation:none}}
'''
h=h.replace('</head>','<style>'+css+'</style></head>',1)
ban='<figure class="banner"><img src="/media/v18/brand-header-1600.webp" width="1600" height="893" alt="Noble Father Creations: a figure in a black hat and bow tie holding a glowing NFC chip before a sky of stars" fetchpriority="high" decoding="async"></figure>'
h=h.replace('<div class="doors-head">',ban+'<div class="doors-head">',1)
h=h.replace('src="/media/v18/logo-truth-560.webp" width="640" height="640" alt="" style="object-position:30% 50%" decoding="async" fetchpriority="high"','src="/media/v18/door-library-720.webp" width="720" height="720" alt="" style="object-position:50% 50%" decoding="async"',1)
h=h.replace('<img src="/media/v18/logo-fractal-560.webp" width="640" height="640" alt="" style="object-position:50% 40%" decoding="async"><b>The Portals','<img src="/media/v18/door-portals-720.webp" width="720" height="720" alt="" style="object-position:50% 50%" decoding="async"><b>The Portals',1)
h=h.replace('<img src="/media/v18/logo-wifi-560.webp" width="640" height="640" alt="" style="object-position:50% 45%" decoding="async"><b>NFC guide','<img src="/media/v18/door-nfc-720.webp" width="960" height="534" alt="" style="object-position:50% 50%" decoding="async"><b>NFC guide',1)
open(P,'w',encoding='utf-8').write(h);print('ok')
