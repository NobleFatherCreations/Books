"""Three hero direction comps for the homepage. Output: comps/a-lamplight.html, b-spine-wall.html, c-arches.html"""
import json, sys
from pathlib import Path
sys.path.insert(0, "/home/user/Books/scripts/seo")
from PIL import Image
ROOT = Path("/home/user/Books"); OUT = Path(__file__).parent / "comps"
d = json.loads((ROOT / "design/hub-v18/data.json").read_text())

def palette(src):
    im = Image.open(src).convert("RGB").resize((48, 72)); q = im.quantize(6).convert("RGB")
    cols = [c for n, c in sorted(q.getcolors(), reverse=True)]
    sat = lambda c: (max(c) - min(c)) / (max(c) or 1) * (1 if 40 < sum(c) / 3 < 220 else .35)
    cols.sort(key=lambda c: -sat(c)); a = cols[0]
    b = next((c for c in cols[1:] if sum(abs(x - y) for x, y in zip(a, c)) > 90), cols[-1])
    return "#%02x%02x%02x" % a, "#%02x%02x%02x" % b
for b in d["books"]:
    folder = "original" if b.get("src") == "original" else "signed"
    b["c1"], b["c2"] = palette(ROOT / "content/covers" / folder / b["cover"])

FONTS = """@font-face{font-family:'Bodoni Var';font-weight:400 900;src:url(/f/bodoni-var-normal.woff2)}
@font-face{font-family:'Bodoni Var';font-style:italic;font-weight:400 900;src:url(/f/bodoni-var-italic.woff2)}
@font-face{font-family:'Hanken Grotesk';font-weight:100 900;src:url(/f/hanken-grotesk-100-900-normal.woff2)}
*{box-sizing:border-box}html,body{margin:0}body{font:400 1.125rem/1.65 'Hanken Grotesk',Arial,sans-serif}
h1{font:500 clamp(2.7rem,5.2vw,4.8rem)/1.02 'Bodoni Var',Georgia,serif;letter-spacing:-.028em;margin:0;text-wrap:balance}
.top{height:76px;display:flex;align-items:center;gap:16px;padding-inline:clamp(16px,3vw,48px);position:relative;z-index:5}
.brand{font:500 1.5rem 'Bodoni Var',serif;letter-spacing:-.01em;text-decoration:none;color:inherit;white-space:nowrap}
.nav{display:flex;gap:24px;font-size:1rem;flex:1;margin-left:16px}.nav a{color:inherit;text-decoration:none;opacity:.85}
.pill{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid currentColor;display:inline-flex;align-items:center;font:500 .9375rem 'Hanken Grotesk';background:none;color:inherit;opacity:.9;white-space:nowrap}
.leave{background:currentColor}.leave span{color:var(--bg)}
.btn{display:inline-flex;align-items:center;min-height:52px;padding:0 32px;border-radius:999px;font:600 1.0625rem 'Hanken Grotesk';text-decoration:none;color:#1C1613;background:linear-gradient(180deg,#E9C75E,#C99C2C);box-shadow:inset 0 1px 0 #fff8,0 10px 24px -10px #A67C2E}
.quiet{display:inline-block;margin-top:20px;font-size:1rem;color:inherit;border-bottom:1px solid currentColor;opacity:.85}
.lede{font-size:1.25rem;line-height:1.6;max-width:46ch;margin:24px 0 32px;opacity:.88}
@media(max-width:900px){.nav{display:none}.top .pill:not(.leave){display:none}.top{justify-content:space-between}.brand{font-size:1.25rem}}
"""
HEADER = '<header class="top"><a class="brand" href="#">Noble Father Creations</a><nav class="nav"><a href="#">Books</a><a href="#">Tools</a><a href="#">Workshop</a><a href="#">Music</a><a href="#">About</a><a href="#">Get help</a></nav><span class="pill">Candlelight</span><span class="pill">Calm</span><span class="pill">Meditate</span><span class="pill leave"><span>Leave now</span></span></header>'
COPY = '<h1>Free books and tools to take your mind back.</h1><p class="lede">Plain-language field guides on manipulation and coercive control, an interactive tactic decoder, and handmade luminous pieces. 100% free, with no sign-up and no tracking.</p><a class="btn" href="#">Start here</a><br><a class="quiet" href="#">Listen to Shae\'s 10-minute guided meditation</a>'
def page(title, css, body, theme):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{FONTS}{css}</style></head><body class="{theme}">{body}</body></html>'
def img(slug, w=760): return f"/media/v18/{slug}-{w}.webp"

# ---------- A: the reading room by lamplight ----------
cssA = """
:root{--bg:#0E0A07}body{background:#0E0A07;color:#F5EFE6;min-height:100vh;overflow-x:hidden;position:relative}
.lamp{position:fixed;inset:0;pointer-events:none;background:
 radial-gradient(ellipse 52% 60% at var(--lx,66%) var(--ly,48%),rgba(255,196,110,.62),rgba(214,128,52,.28) 38%,rgba(120,60,20,.1) 62%,transparent 76%),
 radial-gradient(ellipse 80% 40% at 50% 100%,rgba(212,150,70,.22),transparent 70%),
 radial-gradient(ellipse 40% 50% at 4% 8%,rgba(45,212,191,.12),transparent 70%)}
.grain{position:fixed;inset:0;pointer-events:none;opacity:.07;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.85' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
.hero{display:grid;grid-template-columns:1fr 1.15fr;gap:32px;align-items:center;max-width:1320px;margin:0 auto;padding:clamp(24px,5vw,72px) clamp(20px,4vw,48px) 96px;position:relative;z-index:2;min-height:calc(100vh - 76px)}
.kick{font:600 .9375rem 'Hanken Grotesk';letter-spacing:.22em;text-transform:uppercase;color:#E2BE5E;margin:0 0 20px}
.desk{position:relative;aspect-ratio:1.08/1;container-type:inline-size}
.floor{position:absolute;left:-10%;right:-10%;bottom:4%;height:30%;background:radial-gradient(ellipse 60% 100% at 50% 0,rgba(255,196,110,.34),transparent 70%);filter:blur(6px)}
.b{position:absolute;aspect-ratio:2/3;border-radius:2px 6px 6px 2px;overflow:hidden;box-shadow:0 0 0 1px #0008,0 40px 60px -20px #000,0 90px 90px -50px rgba(255,160,70,.45)}
.b img{width:100%;height:100%;object-fit:cover}
.b::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(255,224,170,.28),transparent 40%,rgba(0,0,0,.4) 100%);mix-blend-mode:soft-light}
.b::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6%;background:linear-gradient(90deg,#0009,#fff4 30%,#0006 60%,transparent);z-index:2}
.b.c{left:30cqw;bottom:9cqw;width:42cqw;transform:rotate(-2deg);z-index:3}
.b.l{left:0;bottom:3cqw;width:29cqw;transform:rotate(-7deg) translateY(2cqw)}
.b.r{left:70cqw;bottom:6cqw;width:29cqw;transform:rotate(6deg)}
.refl{position:absolute;left:-10%;right:-10%;bottom:-2%;height:6%;background:linear-gradient(180deg,rgba(255,196,110,.5),transparent);filter:blur(3px);opacity:.6}
.mote{position:absolute;border-radius:50%;background:rgba(255,214,150,.8);filter:blur(1px)}
@media(max-width:900px){.hero{grid-template-columns:1fr;padding-bottom:48px}.desk{max-width:520px;margin:0 auto;width:100%}}
"""
bodyA = f'<div class="lamp"></div><div class="grain"></div>{HEADER}<main class="hero"><div><p class="kick">Shae Stovell · Noble Father Creations</p>{COPY}</div><div class="desk"><div class="floor"></div><div class="b l"><img src="{img("fractal")}" alt=""></div><div class="b r"><img src="{img("feminine")}" alt=""></div><div class="b c"><img src="{img("longafter")}" alt=""></div><div class="refl"></div>' + "".join(f'<i class="mote" style="left:{x}%;top:{y}%;width:{s}px;height:{s}px;opacity:{o}"></i>' for x, y, s, o in [(22,12,3,.6),(48,6,2,.5),(70,18,4,.55),(86,30,2,.5),(10,40,3,.4),(58,34,2,.6),(93,8,3,.45)]) + '</div></main><script>addEventListener("pointermove",e=>{document.querySelector(".lamp").style.setProperty("--lx",(e.clientX/innerWidth*100)+"%");document.querySelector(".lamp").style.setProperty("--ly",(e.clientY/innerHeight*100)+"%")})</script>'
(OUT / "a-lamplight.html").write_text(page("A Lamplight", cssA, bodyA, "a"))

# ---------- B: the spine wall ----------
import random
random.seed(11)
spines = ""
order = d["books"]
for i, b in enumerate(order):
    h = random.choice([78, 86, 92, 100, 84, 96, 90]); w = random.choice([40, 48, 54, 44, 58, 50, 46])
    pulled = b["slug"] == "longafter"
    spines += (f'<span class="sp{" pulled" if pulled else ""}" style="--h:{h}%;--w:{w};background:linear-gradient(90deg,{b["c1"]},{b["c2"]} 55%,{b["c1"]});">'
               f'<b>{b["title"]}</b></span>')
cssB = """
:root{--bg:#F7F3EB}body{background:linear-gradient(180deg,#FFFBF0,#F6E7C4 40%,#EBD9B8);color:#1C1613;min-height:100vh;overflow-x:hidden;position:relative}
body::before{content:"";position:fixed;inset:0;pointer-events:none;background:radial-gradient(ellipse 60% 40% at 15% 0,rgba(255,250,236,.95),transparent 70%),radial-gradient(ellipse 45% 40% at 95% 30%,rgba(212,175,55,.35),transparent 70%),repeating-linear-gradient(90deg,rgba(166,124,46,.1) 0 1px,transparent 1px 120px)}
.hero{position:relative;z-index:2;max-width:1320px;margin:0 auto;padding:clamp(24px,4vw,56px) clamp(20px,4vw,48px) 0;min-height:calc(100vh - 76px);display:flex;flex-direction:column}
.top{color:#1C1613}.top .leave{--bg:#F7F3EB}
.copy{max-width:760px}
.shelfwrap{margin-top:auto;position:relative;height:clamp(260px,42vh,420px);display:flex;align-items:flex-end;gap:3px;padding-bottom:22px}
.sp{position:relative;display:block;height:var(--h);width:calc(var(--w)*1px);flex:none;border-radius:2px 2px 0 0;box-shadow:inset 3px 0 5px rgba(255,255,255,.3),inset -3px 0 5px rgba(0,0,0,.3),0 12px 20px -10px rgba(40,28,14,.5);overflow:hidden}
.sp b{position:absolute;inset:12px 0 12px;display:flex;align-items:center;justify-content:center;writing-mode:vertical-rl;font:500 clamp(.8125rem,1.1vw,1rem) 'Bodoni Var',serif;letter-spacing:.04em;color:#FBF3DC;text-shadow:0 1px 2px #0008;white-space:nowrap}
.sp::before{content:"";position:absolute;left:0;right:0;top:8px;height:1px;background:#E2BE5E}.sp::after{content:"";position:absolute;left:0;right:0;bottom:8px;height:1px;background:#E2BE5E}
.sp.pulled{transform:translateY(-34px);box-shadow:inset 3px 0 5px rgba(255,255,255,.3),0 40px 30px -16px rgba(40,28,14,.65)}
.board{position:absolute;left:-60px;right:-60px;bottom:0;height:22px;background:linear-gradient(180deg,#8B6A3A,#5E4524 55%,#3A2A14);box-shadow:0 -1px 0 #D9B572 inset,0 20px 30px -10px rgba(40,28,14,.6)}
.pull{position:absolute;right:0;bottom:44px;width:min(34%,300px);background:#FBF8F2;border:1px solid #A67C2E;border-radius:4px;display:flex;gap:16px;padding:14px;box-shadow:inset 0 1px 0 #fff,0 30px 40px -24px rgba(40,28,14,.6);z-index:4}
.pull img{width:84px;aspect-ratio:2/3;object-fit:cover;border-radius:2px;box-shadow:0 14px 20px -10px #0009}
.pull div{font-size:.9375rem;line-height:1.4}.pull b{display:block;font:500 1.25rem 'Bodoni Var',serif;margin-bottom:4px}.pull a{color:#7A5A18;font-weight:600}
@media(max-width:900px){.sp{width:calc(var(--w)*.5px);}.sp b{font-size:.8125rem;inset:8px 0}.pull{display:none}.shelfwrap{height:260px;gap:2px}.hero{min-height:calc(100vh - 76px)}}
"""
bodyB = f'{HEADER}<main class="hero"><div class="copy">{COPY}</div><div class="shelfwrap" aria-label="The fourteen books, standing on a shelf">{spines}<div class="pull"><img src="{img("longafter",480)}" alt=""><div><b>The Long After</b>What happens once you have left.<br><a href="#">Click to read</a></div></div><div class="board"></div></div></main>'
(OUT / "b-spine-wall.html").write_text(page("B Spine Wall", cssB, bodyB, "b"))

# ---------- C: the three arches ----------
cssC = """
:root{--bg:#F1E6D2}body{min-height:100vh;color:#241A14;overflow-x:hidden;position:relative;background:
 radial-gradient(ellipse 70% 55% at 66% 60%,#FFD9A0,rgba(255,170,120,.55) 40%,transparent 72%),
 linear-gradient(180deg,#2B2E52 0,#6B4E6E 28%,#D98F7C 58%,#F2C58A 82%,#F6E3BF 100%)}
body::after{content:"";position:fixed;inset:0;pointer-events:none;opacity:.09;mix-blend-mode:multiply;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.8' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
.top{color:#FFF4E2}.top .leave{--bg:#2B2E52}
.hero{display:grid;grid-template-columns:1fr 1.2fr;gap:32px;align-items:end;max-width:1320px;margin:0 auto;padding:clamp(16px,3vw,40px) clamp(20px,4vw,48px) 0;min-height:calc(100vh - 76px);position:relative;z-index:2}
.copy{color:#FFF4E2;padding-bottom:clamp(40px,8vh,96px);align-self:center}.copy .lede{opacity:.92}
.wall{position:relative;align-self:end;aspect-ratio:1.18/1;container-type:inline-size}
.arch{position:absolute;bottom:0;border-radius:999px 999px 0 0;background:linear-gradient(180deg,#FFE7BE,#F7C48A 55%,#E39A74);padding:3cqw 3cqw 0;box-shadow:0 0 0 1.4cqw #EFE3CC,0 0 0 1.8cqw #C9A55C,0 -30px 60px -10px rgba(255,214,150,.55);display:flex;align-items:flex-end;justify-content:center;overflow:hidden}
.arch img{width:100%;aspect-ratio:2/3;object-fit:cover;border-radius:2px;box-shadow:0 20px 30px -10px #0008;margin-bottom:0}
.arch.c{left:32cqw;width:36cqw;height:98cqw;max-height:100%;z-index:3}
.arch.l{left:2cqw;width:26cqw;height:70cqw;max-height:78%}
.arch.r{left:72cqw;width:26cqw;height:60cqw;max-height:68%}
.arch::before{content:"";position:absolute;inset:0;background:radial-gradient(60% 40% at 50% 100%,rgba(255,255,255,.5),transparent 70%);pointer-events:none}
.plinth{position:absolute;left:-10%;right:-10%;bottom:-2cqw;height:3cqw;background:linear-gradient(180deg,#EFE3CC,#CDB88F);box-shadow:0 20px 30px -10px rgba(40,20,10,.5)}
.wallbase{position:absolute;left:-60px;right:-60px;bottom:0;top:30%;background:linear-gradient(180deg,rgba(239,227,204,.0),#EFE3CC 18%);z-index:-1}
@media(max-width:900px){.hero{grid-template-columns:1fr;padding-bottom:0}.copy{padding-bottom:16px}.wall{max-width:520px;margin:0 auto;width:100%}}
"""
bodyC = f'{HEADER}<main class="hero"><div class="copy">{COPY}</div><div class="wall"><div class="arch l"><img src="{img("fractal")}" alt=""></div><div class="arch r"><img src="{img("feminine")}" alt=""></div><div class="arch c"><img src="{img("longafter")}" alt=""></div><div class="plinth"></div></div></main>'
(OUT / "c-arches.html").write_text(page("C Arches", cssC, bodyC, "c"))
print("ok")
