import os
R='/home/user/Books'
CV=lambda n:f'file://{R}/content/covers/signed/{n}.jpg'
FN=f'file://{R}/tools/fonts'
BASE='''@font-face{font-family:News;src:url("%s/newsreader/Newsreader[opsz,wght].ttf");font-weight:200 800}
@font-face{font-family:News;font-style:italic;src:url("%s/newsreader/Newsreader-Italic[opsz,wght].ttf");font-weight:200 800}
@font-face{font-family:Han;src:url("%s/hankengrotesk/HankenGrotesk[wght].ttf");font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1440px;height:900px;overflow:hidden;font-family:Han,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.abs{position:absolute}
.leave{position:absolute;right:40px;top:24px;height:48px;padding:0 24px;border-radius:24px;display:flex;align-items:center;font-weight:700;font-size:16px;background:#ff8272;color:#1a0804;z-index:20}
.nav{position:absolute;top:24px;left:48px;right:200px;height:48px;display:flex;align-items:center;gap:36px;font-size:16px;font-weight:500;z-index:20}
.nav b{font-family:News;font-weight:500;font-size:20px;letter-spacing:-.01em;margin-right:auto}
.grain{position:absolute;inset:0;pointer-events:none;opacity:.2;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .9 0'/></filter><rect width='100%%' height='100%%' filter='url(%%23n)'/></svg>")}
'''%(FN,FN,FN)
def page(name,css,body,bg):
    open(f'{name}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{BASE}html,body{{background:{bg}}}{css}</style>{body}')

NIGHT=lambda active: ''.join(f'<a style="{"color:#fff" if a=="Books" else ""}">{a}</a>' for a in ['Books','Tools','Workshop','Music','About','Get help'])
NIGHTL=lambda: ''.join(f'<a>{a}</a>' for a in ['Books','Tools','Workshop','Music','About','Get help'])
# ================= A: THE LIT SHELF (night) =================
A_CSS='''
body{color:#efe9db}
.room{position:absolute;inset:0;background:radial-gradient(120% 80% at 80% -10%,#221f1a 0%,#0b0c10 55%,#050609 100%)}
.cone{position:absolute;inset:0;background:conic-gradient(from 198deg at 80% -6%,transparent 0deg,rgba(255,232,190,.0) 4deg,rgba(255,232,190,.20) 20deg,rgba(255,232,190,.30) 28deg,rgba(255,232,190,.18) 40deg,transparent 52deg);-webkit-mask:linear-gradient(#000 0,#000 45%,transparent 92%)}
.vig{position:absolute;inset:0;background:radial-gradient(90% 85% at 60% 45%,transparent 45%,rgba(0,0,0,.7))}
.word{font-family:News;font-style:italic;font-weight:360;font-size:176px;letter-spacing:-.04em;line-height:.88;color:#f6f0e2;text-shadow:0 0 90px rgba(255,232,190,.22);position:absolute;left:44px;top:118px;font-variation-settings:'opsz' 72}
.rule{position:absolute;left:52px;top:318px;width:360px;height:2px;background:#d9d2c2;opacity:.8}
.def{position:absolute;left:52px;top:350px;width:470px;font-family:News;font-size:25px;line-height:1.38;color:#d6d0c2}
.def small{display:block;margin-top:18px;font:500 15px Han;color:#a8a396}
.cta{position:absolute;left:52px;top:604px;height:60px;padding:0 36px;border-radius:30px;background:#f4eee0;color:#07080b;font-weight:700;font-size:18px;display:flex;align-items:center;box-shadow:0 14px 50px rgba(0,0,0,.55)}
.quiet{position:absolute;left:290px;top:604px;height:60px;display:flex;align-items:center;font-size:17px;color:#cbc5b6;text-decoration:underline;text-underline-offset:5px}
.plank{position:absolute;left:560px;right:-40px;top:752px;height:26px;background:linear-gradient(#4a4234,#18140e 60%,#0b0a08);box-shadow:0 -1px 0 rgba(255,236,200,.4),0 34px 70px rgba(0,0,0,.85)}
.bk{position:absolute;transform-origin:50% 100%}
.bk img{display:block;width:100%;height:100%;object-fit:cover;border-radius:2px 5px 5px 2px;box-shadow:inset 4px 0 8px rgba(255,255,255,.16),0 22px 46px rgba(0,0,0,.7)}
.bk.dim img{filter:grayscale(1) brightness(.42) contrast(1.1)}
.bk .ref{position:absolute;left:0;right:0;top:100%;height:100%;transform:scaleY(-1);opacity:.2;-webkit-mask:linear-gradient(transparent 60%,#000);mask:linear-gradient(transparent 60%,#000)}
.pool{position:absolute;left:880px;top:640px;width:560px;height:240px;border-radius:50%;background:radial-gradient(closest-side,rgba(130,160,190,.55),rgba(130,160,190,.12) 60%,transparent)}
.ticks{position:absolute;left:52px;top:808px;display:flex;gap:10px;align-items:center;font-size:15px;color:#b4afa3}
.ticks i{display:block;width:34px;height:3px;background:#4a4a4a;border-radius:2px}.ticks i.on{background:#f4eee0}
'''
def A_shelf(lit='12-atwill'):
    L=[('02-feminine',620,'dim',150,225,-18),('10-silence',770,'dim',158,236,-14),('12-atwill',950,'',250,373,-5),('14-loop',1215,'dim',158,236,10),('07-fractal',1345,'dim',150,225,16)]
    out=''
    for n,x,c,w,h,rot in L:
        out+=f'<div class="bk {c}" style="left:{x}px;top:{752-h}px;width:{w}px;height:{h}px;transform:perspective(900px) rotateY({rot}deg)"><img src="{CV(n)}"><img class="ref" src="{CV(n)}"></div>'
    return out
A_HERO=f'<div class="room"></div><div class="cone"></div><div class="pool"></div><div class="nav"><b>Noble Father Creations</b>{NIGHT(0)}</div><a class="leave">Leave now</a><div class="word">Gaslighting</div><div class="rule"></div><div class="def">Repeatedly denying what someone saw, heard or remembers until they stop trusting their own account of events.<small>From the Pattern Decoder. Explained in At Will.</small></div><a class="cta">Start here</a><a class="quiet">A quiet minute</a><div class="plank"></div>{A_shelf()}<div class="ticks"><i class="on"></i><i></i><i></i><i></i><i></i>&nbsp; Pause</div><div class="vig"></div><div class="grain"></div>'
page('A1',A_CSS,A_HERO,'#050609')
# A2 library
A2_CSS=A_CSS+'''
.h{position:absolute;left:52px;top:120px;font-family:News;font-weight:380;font-size:72px;letter-spacing:-.03em;line-height:.95;width:420px;font-variation-settings:'opsz' 72}
.hs{position:absolute;left:52px;top:300px;width:380px;font-size:19px;color:#cbc5b6;line-height:1.5}
.chips{position:absolute;left:52px;top:380px;width:420px;display:flex;flex-wrap:wrap;gap:12px}
.chips span{height:52px;padding:0 24px;border-radius:26px;border:1.5px solid #5a574f;display:flex;align-items:center;font-size:17px;font-weight:500;color:#e8e2d3}
.chips span.on{background:#f4eee0;color:#07080b;border-color:#f4eee0}
.search{position:absolute;left:52px;top:640px;width:400px;height:56px;border-radius:28px;background:#14171d;border:1.5px solid #3e4046;display:flex;align-items:center;padding:0 24px;font-size:17px;color:#a8a396}
.sl{position:absolute;font-size:15px;letter-spacing:.2em;text-transform:uppercase;color:#a8a396;font-weight:600}
.lbl{position:absolute;width:190px;font-size:17px;font-weight:600;line-height:1.25;color:#e8e2d3}.lbl small{display:block;font-weight:400;font-size:14.5px;color:#a8a396;margin-top:3px}
'''
def row(books,top,x0,gap=36,w=150,lit=None):
    o='';x=x0
    for n,t,sub in books:
        h=int(w*1.49)
        c='' if n==lit else 'dim'
        o+=f'<div class="bk {c}" style="left:{x}px;top:{top-h}px;width:{w}px;height:{h}px;transform:perspective(1100px) rotateY({-6 if n!=lit else 0}deg)"><img src="{CV(n)}"></div><div class="lbl" style="left:{x}px;top:{top+26}px">{t}<small>{sub}</small></div>'
        x+=w+gap
    return o
A2=f'<div class="room"></div><div class="cone" style="opacity:.55"></div><div class="nav"><b>Noble Father Creations</b>{NIGHT(0)}</div><a class="leave">Leave now</a><div class="h">What is happening?</div><div class="hs">Pick the one closest. The books on the shelf light up to match.</div><div class="chips"><span class="on">Someone close to me</span><span>Work, money, family</span><span>Screens</span><span>Festivals</span></div><div class="search">Search a book or a pattern, like gas&hellip;</div>'
A2+=f'<div class="sl" style="left:560px;top:104px">Someone close to me</div>'+f'<div class="plank" style="left:520px;top:376px;right:-40px;height:16px"></div>'+row([('02-feminine','The Sovereign Divine Feminine','Field guide for women'),('03-longafter','The Long After','After leaving'),('10-silence','The Silence','For men nobody asked'),('11-repair','The Repair','For the one who harmed')],376,560,lit='10-silence',w=190,gap=34)
A2+=f'<div class="sl" style="left:560px;top:522px">Work, money and family</div><div class="plank" style="left:520px;top:790px;right:-40px;height:16px"></div>'+row([('12-atwill','At Will','The coercive workplace'),('13-slowtake','The Slow Take','A parent\'s money'),('04-children','Playground Protectors','For kids 5 and up')],790,560,w=180,gap=34)
A2+='<div class="pool" style="left:1060px;top:240px;width:420px;height:160px;opacity:.9"></div><div class="vig"></div><div class="grain"></div>'
# fix shelf rows so lit one is at different place: row heights 253 -> tops ok
page('A2',A2_CSS,A2,'#050609')
# A3 panel
A3_CSS=A_CSS+'''
.ghost{position:absolute;left:150px;top:700px;width:260px;height:30px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.8),transparent)}
.cov{position:absolute;left:150px;top:110px;width:430px;height:641px;transform:rotate(-3deg);box-shadow:0 60px 110px rgba(0,0,0,.8),0 0 160px rgba(100,130,160,.35)}
.cov img{width:100%;height:100%;object-fit:cover;border-radius:3px 8px 8px 3px;box-shadow:inset 6px 0 10px rgba(255,255,255,.14)}
.t{position:absolute;left:700px;top:96px;width:640px}
.eb{font-size:15px;letter-spacing:.22em;text-transform:uppercase;color:#a8a396;font-weight:600}
.t h1{font-family:News;font-style:italic;font-weight:380;font-size:128px;letter-spacing:-.04em;line-height:.95;margin:22px 0 18px;color:#f6f0e2;font-variation-settings:'opsz' 72}
.hook{font-family:News;font-size:30px;line-height:1.25;color:#f0eadb;margin-bottom:26px}
.t p{font-size:19px;line-height:1.55;color:#cbc5b6;margin-bottom:14px;max-width:600px}
.two{display:flex;gap:44px;margin:22px 0 34px}
.two div{width:290px}.two h3{font-size:14.5px;letter-spacing:.2em;text-transform:uppercase;color:#a8a396;margin-bottom:10px;font-weight:600}.two li{list-style:none;font-size:17px;line-height:1.4;color:#e8e2d3;margin-bottom:8px}
.read{height:68px;padding:0 20px 0 24px;border-radius:34px;background:#f4eee0;color:#07080b;font-weight:700;font-size:20px;display:inline-flex;align-items:center;gap:14px;box-shadow:0 18px 60px rgba(0,0,0,.6)}
.read i{width:40px;height:40px;border-radius:50%;background:#07080b;display:flex;align-items:center;justify-content:center}
.close{position:absolute;right:48px;top:96px;font-size:16px;color:#cbc5b6;text-decoration:underline;text-underline-offset:5px}
'''
ARR='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#f4eee0" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def PANEL(cov,shelf,title,hook,paras,gets,best,cls=''):
    li=''.join(f'<li>{g}</li>' for g in gets)
    return f'<div class="eb">{shelf}</div><h1>{title}</h1><div class="hook">{hook}</div>'+''.join(f'<p>{p}</p>' for p in paras)+f'<div class="two"><div><h3>What you get</h3><ul>{li}</ul></div><div><h3>Best for</h3><ul><li>{best}</li></ul></div></div><a class="read">Click to read<i>{ARR}</i></a>'
A3=f'<div class="room"></div><div class="cone" style="opacity:.5"></div><div class="nav"><b>Noble Father Creations</b></div><a class="leave">Leave now</a><div class="ghost"></div><div class="cov"><img src="{CV("12-atwill")}"></div><div class="t">'+PANEL('', 'Work, money and family','At Will','Bad job, or something worse? Find out, then know your move.',['A guide to the coercive workplace for US workers. It names the tactics: moving goalposts, false urgency, isolation, gaslighting, being managed out.'],['A four-step test: bad job or toxic workplace','Your rights by state, in plain words','A next step for each situation'],'US workers who feel something is wrong at work and can\'t tell what.')+'</div><a class="close">Close</a><div class="vig"></div><div class="grain"></div>'
page('A3',A3_CSS,A3,'#050609')

# ================= B: DAYLIGHT GALLERY =================
B_CSS='''
body{color:#14171b}
.wall{position:absolute;inset:0;background:linear-gradient(115deg,#f1efe8 0%,#e5e2d9 55%,#d9d6cc 100%)}
.win{position:absolute;inset:-10% -10% -10% 40%;background:repeating-linear-gradient(112deg,transparent 0 150px,rgba(40,48,56,.10) 150px 176px,transparent 176px 330px);-webkit-mask:linear-gradient(90deg,transparent,#000 25%,#000);filter:blur(2px)}
.glow{position:absolute;right:-10%;top:-20%;width:70%;height:90%;background:radial-gradient(closest-side,rgba(255,250,235,.9),transparent)}
.nav{color:#14171b}.nav a{color:#2b3036}
.n{position:absolute;left:52px;top:150px;font-family:News;font-weight:300;font-size:150px;line-height:.92;letter-spacing:-.045em;color:#101317;font-variation-settings:'opsz' 72;width:760px}
.d{position:absolute;left:56px;top:470px;width:470px;font-family:News;font-size:25px;line-height:1.38;color:#2a2f35}
.d small{display:block;margin-top:16px;font:500 15px Han;color:#4a5058}
.b1{position:absolute;left:56px;top:660px;height:60px;padding:0 36px;border-radius:30px;background:#14171b;color:#f1efe8;font-weight:700;font-size:18px;display:flex;align-items:center}
.b2{position:absolute;left:290px;top:660px;height:60px;display:flex;align-items:center;font-size:17px;color:#2a2f35;text-decoration:underline;text-underline-offset:5px}
.plinth{position:absolute;left:880px;right:0;top:716px;height:184px;background:linear-gradient(#c9c6bb,#bdbaae)}
.plinth:before{content:"";position:absolute;left:0;right:0;top:0;height:2px;background:#f6f4ee}
.cast{position:absolute;left:980px;top:700px;width:560px;height:60px;transform:skewX(-58deg);transform-origin:0 0;background:linear-gradient(90deg,rgba(30,36,44,.38),transparent);filter:blur(14px)}
.bk2{position:absolute;box-shadow:0 30px 60px rgba(30,36,44,.32),0 2px 0 rgba(255,255,255,.4)}
.bk2 img{display:block;width:100%;height:100%;object-fit:cover}
.pane{position:absolute;pointer-events:none;inset:0;background:repeating-linear-gradient(112deg,transparent 0 150px,rgba(30,40,50,.10) 150px 176px,transparent 176px 330px);mix-blend-mode:multiply;-webkit-mask:linear-gradient(90deg,transparent 40%,#000)}
.row6{position:absolute;left:52px;bottom:34px;display:flex;gap:14px;align-items:flex-end}
.row6 img{height:96px;width:64px;object-fit:cover;box-shadow:0 8px 16px rgba(30,36,44,.28)}
'''
B1=f'<div class="wall"></div><div class="glow"></div><div class="nav"><b>Noble Father Creations</b>{NIGHTL()}</div><a class="leave">Leave now</a><div class="n">The silent treatment</div><div class="d">Withholding all communication, warmth or answers from someone, with no stated end.<small>From the Pattern Decoder. Explained in The Sovereign Divine Feminine.</small></div><a class="b1">Start here</a><a class="b2">Look up a pattern</a><div class="plinth"></div><div class="cast"></div><div class="bk2" style="left:1010px;top:150px;width:360px;height:566px"><img src="{CV("02-feminine")}"></div><div class="pane"></div>'
page('B1',B_CSS.replace('.nav{color:#14171b}','.nav{color:#14171b}.leave{box-shadow:0 6px 20px rgba(255,130,114,.35)}'),B1,'#e5e2d9')
B2_CSS=B_CSS+'''
.h{position:absolute;left:52px;top:112px;font-family:News;font-weight:300;font-size:92px;letter-spacing:-.04em;line-height:.95;font-variation-settings:'opsz' 72}
.hs{position:absolute;left:56px;top:222px;width:520px;font-size:20px;color:#2a2f35;line-height:1.5}
.hang{position:absolute;bottom:0}
.gl{position:absolute;left:56px;top:332px;width:270px;font-size:15px;letter-spacing:.2em;text-transform:uppercase;font-weight:600;color:#3a4047}
.lab{position:absolute;width:200px;font-size:16.5px;line-height:1.3;font-weight:600;color:#14171b}.lab small{display:block;font-weight:400;font-size:14.5px;color:#454b53;margin-top:3px}.lab b{display:block;font:400 14.5px Han;color:#454b53;margin-bottom:4px}
.rule{position:absolute;height:1.5px;background:#14171b;opacity:.5}
'''
def hang(books,x0,top,w=210,gap=40):
    o='';x=x0;h=int(w*1.49)
    for i,(n,t,s,num) in enumerate(books):
        o+=f'<div class="bk2" style="left:{x}px;top:{top}px;width:{w}px;height:{h}px"><img src="{CV(n)}"></div><div class="lab" style="left:{x}px;top:{top+h+16}px"><b>{num}</b>{t}<small>{s}</small></div>'
        x+=w+gap
    return o
B2=f'<div class="wall"></div><div class="glow"></div><div class="nav"><b>Noble Father Creations</b>{NIGHTL()}</div><a class="leave">Leave now</a><div class="h" style="font-size:72px;width:330px;top:120px">What is happening?</div><div class="hs" style="top:290px;width:300px;font-size:19px">Fourteen free books, hung by what you are living through. Pick a room.</div>'
B2+='<div class="gl" style="top:432px;width:300px">Someone close to me</div><div class="gl" style="top:462px;width:290px;font-weight:500;letter-spacing:0;text-transform:none;font-size:17px;color:#2a2f35">Four books, from the worst day to the long after.</div><div class="gl" style="top:700px;width:300px">Work, money and family</div><div class="gl" style="top:730px;width:290px;font-weight:500;letter-spacing:0;text-transform:none;font-size:17px;color:#2a2f35">Three books.</div>'
B2+=hang([('02-feminine','The Sovereign Divine Feminine','Field guide for women','01'),('03-longafter','The Long After','After leaving','02'),('10-silence','The Silence','For men nobody asked','03'),('11-repair','The Repair','For the one who harmed','04')],400,116,w=190,gap=38)
B2+='<div class="rule" style="left:400px;right:52px;top:512px"></div>'
B2+=hang([('12-atwill','At Will','The coercive workplace','05'),('13-slowtake','The Slow Take','A parent\'s money','06'),('04-children','Playground Protectors','For kids 5 and up','07')],400,556,w=150,gap=38).replace('top:556px','top:556px')
B2+='<div class="pane"></div>'
page('B2',B2_CSS,B2,'#e5e2d9')
# B3 panel
B3_CSS=B_CSS+'''
.half{position:absolute;left:0;top:0;bottom:0;width:640px;background:linear-gradient(120deg,#cfccc1,#e0ddd3)}
.t{position:absolute;left:740px;top:96px;width:640px}
.eb{font-size:15px;letter-spacing:.22em;text-transform:uppercase;color:#3a4047;font-weight:600}
.t h1{font-family:News;font-weight:300;font-size:80px;letter-spacing:-.045em;line-height:.95;margin:18px 0 16px;font-variation-settings:'opsz' 72}
.hook{font-family:News;font-size:30px;line-height:1.25;margin-bottom:26px;color:#1b1f24}
.t p{font-size:19px;line-height:1.55;color:#2a2f35;margin-bottom:14px;max-width:600px}
.two{display:flex;gap:44px;margin:22px 0 34px}.two div{width:290px}.two h3{font-size:14.5px;letter-spacing:.2em;text-transform:uppercase;color:#3a4047;margin-bottom:10px;font-weight:600}.two li{list-style:none;font-size:17px;line-height:1.4;margin-bottom:8px;color:#1b1f24}
.read{height:68px;padding:0 20px 0 28px;border-radius:34px;background:#14171b;color:#f1efe8;font-weight:700;font-size:20px;display:inline-flex;align-items:center;gap:14px}
.read i{width:40px;height:40px;border-radius:50%;background:#f1efe8;display:flex;align-items:center;justify-content:center}
.close{position:absolute;right:48px;top:100px;font-size:16px;color:#2a2f35;text-decoration:underline;text-underline-offset:5px}
'''
BR=ARR.replace('#f4eee0','#14171b')
panelB=PANEL('','Someone close to me','The Sovereign Divine Feminine','Name it. Answer it. Keep your own mind.',['Forty-two entries, each taking apart one manipulation tactic and the counter-move that works.'],['A name for every tactic, so you stop doubting what you saw','A counter-move for each one, in words you can say','A 30-minute rescue plan for the day you need help now'],'Women who sense something is off in a relationship, family, workplace or community.').replace(ARR,BR)
B3=f'<div class="wall"></div><div class="half"></div><div class="glow"></div><div class="nav"><b>Noble Father Creations</b></div><a class="leave">Leave now</a><div class="cast" style="left:200px;top:760px;width:520px"></div><div class="bk2" style="left:110px;top:150px;width:420px;height:617px;transform:rotate(-2deg)"><img src="{CV("02-feminine")}"></div><div class="pane" style="-webkit-mask:linear-gradient(90deg,#000,transparent 60%)"></div><div class="t">{panelB}</div><a class="close">Close</a>'
page('B3',B3_CSS,B3,'#e5e2d9')

# ================= C: THE INDEX (ink, type-led) =================
C_CSS='''
body{color:#ece7da}
.bg{position:absolute;inset:0;background:radial-gradient(70% 90% at 78% 52%,#1d2a33 0%,#0b0d12 62%)}
.names{position:absolute;left:52px;top:112px;width:880px;white-space:nowrap;font-family:News;font-size:92px;line-height:1.0;letter-spacing:-.04em;font-weight:340;font-variation-settings:'opsz' 72}
.names div{color:#7d838d;height:100px}
.names div.on{color:#f6f0e2;font-style:italic;font-weight:400;text-shadow:0 0 80px rgba(150,190,220,.28)}
.names div .c{font:500 15px Han;letter-spacing:.14em;vertical-align:top;margin-left:12px;color:#9aa0aa}
.def{position:absolute;left:56px;top:640px;width:680px;font-family:News;font-size:24px;line-height:1.38;color:#d6d0c2}
.def small{display:block;margin-top:14px;font:500 15px Han;color:#a8aeb8}
.cta{position:absolute;left:56px;top:800px;height:60px;padding:0 36px;border-radius:30px;background:#f4eee0;color:#07080b;font-weight:700;font-size:18px;display:flex;align-items:center}
.quiet{position:absolute;left:290px;top:800px;height:60px;display:flex;align-items:center;font-size:17px;color:#cbc5b6;text-decoration:underline;text-underline-offset:5px}
.halo{position:absolute;left:830px;top:40px;width:640px;height:820px;border-radius:50%;background:radial-gradient(closest-side,rgba(120,160,190,.5),rgba(120,160,190,.12) 60%,transparent)}
.big{position:absolute;left:960px;top:120px;width:420px;height:626px;box-shadow:0 60px 120px rgba(0,0,0,.75),0 0 0 1px rgba(255,255,255,.06)}
.big img{width:100%;height:100%;object-fit:cover;border-radius:3px 8px 8px 3px;box-shadow:inset 6px 0 10px rgba(255,255,255,.12)}
.found{position:absolute;left:960px;top:772px;width:420px;font-size:16px;color:#cfc9ba;text-decoration:underline;text-underline-offset:5px}
'''
nm=['Gaslighting','The silent treatment','Coercive control','Moving the goalposts','Isolation','Financial control']
rows=''.join(f'<div class="{"on" if i==2 else ""}">{n}</div>' for i,n in enumerate(nm))
C1=f'<div class="bg"></div><div class="halo"></div><div class="nav"><b>Noble Father Creations</b>{NIGHT(0)}</div><a class="leave">Leave now</a><div class="names" style="top:100px">{rows}</div><div class="big"><img src="{CV("10-silence")}"></div><div class="found">Explained in The Silence. Click to read.</div><div class="def">Total system of domination across every domain of daily life. Nine tactics, in order, each with its own page.<small>From the Pattern Decoder, 335 patterns.</small></div><a class="cta">Start here</a><a class="quiet">Look up a pattern</a><div class="grain" style="opacity:.14"></div>'
# clip names to not collide with def: keep 5 rows only
C1=C1.replace('<div class="">Financial control</div>','')
C1=C1.replace('<div class="">Isolation</div>','<div class="">Isolation</div>')
page('C1',C_CSS,C1,'#0b0d12')
# C2 library as index
C2_CSS=C_CSS+'''
.hh{position:absolute;left:52px;top:112px;font-family:News;font-weight:340;font-size:64px;letter-spacing:-.035em;font-variation-settings:'opsz' 72}
.chips{position:absolute;left:52px;top:200px;display:flex;gap:12px}
.chips span{height:48px;padding:0 22px;border-radius:24px;border:1.5px solid #4b525c;display:flex;align-items:center;font-size:17px;font-weight:500;color:#e8e2d3}.chips span.on{background:#f4eee0;color:#07080b;border-color:#f4eee0}
.tab{position:absolute;left:52px;right:52px;top:282px}
.r{height:74px;border-top:1px solid #343a43;display:flex;align-items:center;gap:28px}
.r .no{width:44px;font-size:15px;color:#9aa0aa;font-variant-numeric:tabular-nums}
.r .tt{font-family:News;font-size:46px;letter-spacing:-.03em;font-weight:340;width:500px;color:#cfd2d8;font-variation-settings:'opsz' 60}
.r .sh{font-size:16px;color:#9aa0aa;width:190px}
.r .hk{font-size:17px;color:#ece7da;width:270px;line-height:1.3;display:none}.r.on .hk{display:block}
.r.on{background:linear-gradient(90deg,rgba(120,160,190,.16),transparent);height:96px}
.r.on .tt{color:#f6f0e2;font-style:italic;font-size:62px}.r.on .hk{color:#ece7da}
.pop{position:absolute;left:1170px;top:300px;width:230px;height:343px;transform:rotate(3deg);box-shadow:0 40px 80px rgba(0,0,0,.75),0 0 100px rgba(120,160,190,.35);z-index:5}
.pop img{width:100%;height:100%;object-fit:cover;border-radius:2px 6px 6px 2px}
'''
bk=[('Someone close to me','The Sovereign Divine Feminine','Name it. Answer it. Keep your own mind.'),('Someone close to me','The Long After','Leaving was the middle of the story.'),('Someone close to me','The Silence','The book for the question nobody asked you.'),('Someone close to me','The Repair','Won\'t call you a monster, won\'t let you off.'),('Work, money and family','At Will','Bad job, or something worse?'),('Work, money and family','The Slow Take','When a parent\'s money starts to go wrong.')]
tab=''.join(f'<div class="r {"on" if i==2 else ""}"><span class="no">0{i+1}</span><span class="tt">{t}</span><span class="sh">{s}</span><span class="hk">{h}</span></div>' for i,(s,t,h) in enumerate(bk))
C2=f'<div class="bg" style="background:radial-gradient(60% 70% at 72% 50%,#1b262e,#0b0d12 65%)"></div><div class="nav"><b>Noble Father Creations</b>{NIGHT(0)}</div><a class="leave">Leave now</a><div class="hh">What is happening?</div><div class="chips"><span class="on">Someone close to me</span><span>Work, money, family</span><span>Screens</span><span>Festivals</span><span style="width:300px;color:#a8aeb8;border-color:#343a43">Search, like gas&hellip;</span></div><div class="tab">{tab}</div><div class="pop"><img src="{CV("10-silence")}"></div><div class="grain" style="opacity:.14"></div>'
page('C2',C2_CSS,C2,'#0b0d12')
# C3 panel
C3_CSS=C_CSS+'''
.left{position:absolute;left:0;top:0;bottom:0;width:640px;background:radial-gradient(80% 70% at 50% 50%,#3d5160,#141a20 75%)}
.cov{position:absolute;left:110px;top:130px;width:420px;height:626px;box-shadow:0 70px 120px rgba(0,0,0,.75);transform:rotate(-2deg)}
.cov img{width:100%;height:100%;object-fit:cover;border-radius:3px 8px 8px 3px;box-shadow:inset 6px 0 10px rgba(255,255,255,.12)}
.t{position:absolute;left:740px;top:100px;width:640px}
.eb{font-size:15px;letter-spacing:.22em;text-transform:uppercase;color:#a8aeb8;font-weight:600}
.t h1{font-family:News;font-style:italic;font-weight:380;font-size:150px;letter-spacing:-.045em;line-height:.9;margin:22px 0 18px;color:#f6f0e2;font-variation-settings:'opsz' 72}
.hook{font-family:News;font-size:30px;line-height:1.25;margin-bottom:26px}
.t p{font-size:19px;line-height:1.55;color:#cfd2d8;margin-bottom:14px;max-width:600px}
.two{display:flex;gap:44px;margin:22px 0 34px}.two div{width:290px}.two h3{font-size:14.5px;letter-spacing:.2em;text-transform:uppercase;color:#a8aeb8;margin-bottom:10px;font-weight:600}.two li{list-style:none;font-size:17px;line-height:1.4;margin-bottom:8px;color:#e8e2d3}
.read{height:68px;padding:0 20px 0 28px;border-radius:34px;background:#f4eee0;color:#07080b;font-weight:700;font-size:20px;display:inline-flex;align-items:center;gap:14px}
.read i{width:40px;height:40px;border-radius:50%;background:#07080b;display:flex;align-items:center;justify-content:center}
.close{position:absolute;right:48px;top:100px;font-size:16px;color:#cfd2d8;text-decoration:underline;text-underline-offset:5px}
'''
pC=PANEL('','Someone close to me','The Silence','The book for the question nobody asked you.',['Written for men in abusive or controlling relationships, and for fathers cut off from their kids, with the US in mind.'],['A four-question test for whether this is abuse','What coercive control looks like and where US law stands','Real next steps, including when the kids are used as leverage'],'Men who wonder whether what is happening at home is abuse, and the people who love them.')
C3=f'<div class="bg"></div><div class="left"></div><div class="nav"><b>Noble Father Creations</b></div><a class="leave">Leave now</a><div class="cov"><img src="{CV("10-silence")}"></div><div class="t">{pC}</div><a class="close">Close</a><div class="grain" style="opacity:.14"></div>'
page('C3',C3_CSS,C3,'#0b0d12')
