#!/usr/bin/env python3
"""Builds the three direction comps for The Loop (a, b, c: index.html + chapter.html).
Real words from library/loop. Run: python3 make.py"""
import os, math
H = os.path.dirname(os.path.abspath(__file__))

def face(name, file, weight="400", style="normal"):
    return "@font-face{font-family:'%s';src:url(../f/%s) format('woff2');font-weight:%s;font-style:%s;font-display:swap}" % (name, file, weight, style)

PARTS = [
 ("I", "The machine that has no motive", [
  ("You are reading this on it", "Why can\u2019t I stop checking my phone, even when I don\u2019t want to?"),
  ("Nobody designed this", "Are apps designed to be addictive, or did they just turn out that way?"),
  ("How a feed decides", "How does the TikTok algorithm work, and how does any feed choose what I see?"),
  ("The asymmetry", "Does the algorithm know me better than I know myself?"),
  ("What it optimizes for", "Why is social media designed to keep you scrolling?"),
  ("The eight stages, ported", "Why do apps get worse over time, once I\u2019ve come to rely on them?")]),
 ("II", "The mechanics", [
  ("Variable reward", "Why do I keep checking my phone for no reason?"),
  ("The removal of stopping cues", "How do I stop doomscrolling? I keep telling myself I need more willpower."),
  ("The interrupt", "Should I turn off notifications on my phone?"),
  ("Manufactured obligation", "Why are Snapchat streaks so addictive, and why does losing one feel so bad?"),
  ("The numbers", "Why do likes matter so much to me, even when I know they shouldn\u2019t?"),
  ("Outrage as fuel", "Why is social media so negative, and why does the angriest stuff always reach me?")]),
 ("III", "The economy", [
  ("You are not the customer", "If I\u2019m not paying, am I the product?"),
  ("The auction in two hundred milliseconds", "How does real-time bidding work?"),
  ("What it knows, and what it infers", "Is my phone listening to me?"),
  ("Data brokers", "What do data brokers know about me?")]),
]
SUB = "The machine that learns you"
LEDE = "How feeds, apps and ad systems are built to hold your attention, what that does to you, and what you can change. Explained by how the machine works, not by how scary it is."
VOW = "This book uses none of the tools it describes: no streaks, no progress bar, no badges, no saved place, nothing stored on your device."
DANGER = 'If you or someone else is in danger right now, call <a class="tel" href="tel:911">911</a>. If you\u2019re thinking about not being here, call or text <a class="tel" href="tel:988">988</a>.'
NOW = "If it\u2019s happening right now"
Q = "How does the TikTok algorithm work, and how does any feed choose what I see?"
SHORT = "A feed gathers posts you might see, predicts what you\u2019ll do with each one (watch, like, share, skip), turns those predictions into a score, applies rules for safety and variety, and shows the highest scores first. TikTok, Instagram, YouTube and X have each published their own version."
P1 = "A recommendation system is software that picks, from everything available, the few items to show one person, by predicting which ones that person is most likely to engage with. Feeds, \u201cUp next\u201d lists, suggested accounts and \u201cyou might also like\u201d rows are all recommendation systems. A big app runs dozens of them at once."
P2 = "A ranking function is the formula inside a recommendation system that gives each candidate item a score and puts the items in order. The score is built from predictions (how likely you are to watch, like, share or skip) weighted by what the company values."
PULL = "Change the weights, and the same posts come out in a different order."
P3 = "As of December 2026, Meta\u2019s own description of Instagram\u2019s main feed, updated in June 2026, sets out four steps."
STEPS = [("Gather", "Collect possible posts, starting with accounts you follow, and remove any that break the rules."),
         ("Narrow", "A quick, light model picks about 700 of the most relevant."),
         ("Predict", "Heavier models estimate what you\u2019ll do with each: enjoy it, share it, skip it."),
         ("Score and sort", "About 500 are scored, rules are applied, and the highest scores are shown first.")]

def page(title, css, body, theme):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="theme-color" content="%s"><title>%s</title><style>%s</style></head><body>%s</body></html>' % (theme, title, css, body))

def write(d, name, html):
    open(os.path.join(H, d, name), "w").write(html)

# ───────────────────────────── A · THE INSTRUMENT (the owner's pinned spec) ─────────────────────────────
A_CSS = face("Bricolage", "bricolage.woff2", "200 800") + face("DMMono", "dmmono.woff2") + face("DMMono", "dmmono-m.woff2", "500") + r"""
:root{--g:#090B0E;--glass:#11141A;--line:#232832;--machine:#38BDF8;--human:#F59E0B;--paper:#F5F2EB;--dim:#A9AFBA;--out:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--g)}
body{margin:0;background:var(--g);background-image:radial-gradient(circle at 1px 1px,#1B2029 1px,transparent 1.2px);background-size:24px 24px;color:var(--paper);font:400 1.125rem/1.62 Bricolage,sans-serif;font-variation-settings:"opsz" 14;-webkit-font-smoothing:antialiased}
a{color:inherit}.mono{font:500 .9375rem/1.3 DMMono,monospace;letter-spacing:.14em;text-transform:uppercase}
.a-bar{position:sticky;top:0;z-index:5;display:flex;align-items:center;gap:12px;padding:8px 14px;background:#0B0E12;border-bottom:1px solid var(--line)}
.a-bar .leave{min-height:44px;padding:0 18px;display:inline-flex;align-items:center;border:1px solid var(--human);color:var(--human);text-decoration:none;border-radius:4px}
.a-bar .name{margin-left:auto;color:var(--dim)}
.a-bar .leave:active,.a-card:active{transform:scale(.97)}
.a-hero{position:relative;padding:20px 18px 28px;overflow:hidden}
.a-dial{display:block;width:min(86vw,460px);margin:0 auto;touch-action:none;cursor:grab}
.a-dial text{font:500 11px DMMono,monospace;letter-spacing:.14em;fill:var(--machine)}
.a-dial .you{fill:var(--human)}
h1{font:800 clamp(4.5rem,24vw,8.5rem)/.85 Bricolage,sans-serif;font-variation-settings:"opsz" 96,"wdth" 85;letter-spacing:-.015em;margin:.05em 0 .18em}
.a-sub{color:var(--machine);margin:0 0 14px}
.a-lede{max-width:34rem;margin:0 0 18px}
.a-hint{color:var(--dim);font-size:1rem;margin:10px 0 14px;text-align:center}
.a-panel{background:var(--glass);border:1px solid var(--line);border-radius:6px;padding:18px;margin:14px}
.a-panel.human{border-left:3px solid var(--human)}.a-panel.machine{border-left:3px solid var(--machine)}
.tel{display:inline-flex;min-width:56px;min-height:44px;align-items:center;justify-content:center;padding:0 12px;margin:2px;border:1px solid var(--human);border-radius:4px;color:var(--human);font-weight:700;text-decoration:none}
.a-part{position:relative;margin:38px 14px 0;padding-top:8px}
.a-part .num{position:absolute;right:0;top:-.28em;font:800 clamp(4.5rem,26vw,8.5rem)/.85 Bricolage;font-variation-settings:"opsz" 96,"wdth" 75;color:var(--paper);opacity:.12;pointer-events:none}
.a-part h2{font:700 1.75rem/1.1 Bricolage;font-variation-settings:"opsz" 48;margin:6px 0 14px;max-width:14ch}
.a-card{display:block;text-decoration:none;background:var(--glass);border:1px solid var(--line);border-radius:6px;padding:14px 16px;margin:0 0 8px;transition:transform .12s var(--out)}
.a-card b{display:block;font-weight:700;font-size:1.1875rem;line-height:1.25}.a-card span{display:block;color:var(--dim);font-size:1rem;line-height:1.4;margin-top:4px}
.a-wave{display:block;width:100%;height:28px;margin:30px 0;color:var(--machine)}
.a-art{padding:6px 18px 60px;max-width:42rem;margin:auto;position:relative}
.a-art .num{position:absolute;right:10px;top:0;font:800 clamp(6rem,36vw,11rem)/.85 Bricolage;font-variation-settings:"opsz" 96,"wdth" 75;opacity:.12;pointer-events:none}
.a-art .part{color:var(--machine);padding-top:34px;display:block}
.a-art h1{font-size:clamp(3.2rem,15vw,6rem);margin:.18em 0 .2em;line-height:.9}
.a-q{font-size:1.3125rem;line-height:1.35;color:var(--paper);margin:0 0 10px;max-width:22ch;font-variation-settings:"opsz" 24}
.a-meta{color:var(--dim);font-size:1rem;margin:0 0 22px}
.a-art p.body:first-of-type::first-letter{float:left;font:800 4.6rem/.8 Bricolage;font-variation-settings:"opsz" 96;padding:.08em .1em 0 0;color:var(--human)}
.a-pull{border-top:1px solid var(--paper);border-bottom:1px solid var(--paper);padding:20px 0;margin:30px 0;font:600 1.75rem/1.18 Bricolage;font-variation-settings:"opsz" 48;letter-spacing:-.01em}
.a-steps{list-style:none;padding:0;margin:18px 0;display:grid;gap:8px}
.a-steps li{background:var(--glass);border:1px solid var(--line);border-left:3px solid var(--machine);border-radius:6px;padding:14px 16px 14px 64px;position:relative}
.a-steps li i{position:absolute;left:14px;top:12px;font:500 1.5rem DMMono;color:var(--machine);font-style:normal}
.a-steps b{display:block}
@media(min-width:900px){.a-hero{display:grid;grid-template-columns:1fr 1fr;align-items:center;max-width:1200px;margin:auto}.a-parts{display:grid;grid-template-columns:repeat(3,1fr);max-width:1200px;margin:auto}}
"""
def a_dial():
    R = [150, 112, 74]
    s = ['<svg class="a-dial" viewBox="-180 -180 360 360" role="img" aria-label="The loop: the machine gathers, predicts, scores and shows; you watch, like, share or skip, and it learns."><g id="spin">']
    s.append('<circle r="150" fill="none" stroke="#38BDF8" stroke-width="1.2"/><circle r="112" fill="none" stroke="#2B3340" stroke-width="1" stroke-dasharray="2 7"/><circle r="74" fill="none" stroke="#F59E0B" stroke-width="1.2"/>')
    for i in range(72):
        a = i * 5 * math.pi / 180; r1 = 158; r2 = 166 if i % 6 == 0 else 162
        s.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#38BDF8" stroke-width="%s" opacity=".7"/>' % (r1*math.cos(a), r1*math.sin(a), r2*math.cos(a), r2*math.sin(a), "1.4" if i % 6 == 0 else ".6"))
    for i, w in enumerate(["GATHER", "PREDICT", "SCORE", "SHOW"]):
        a = (-90 + i * 90) * math.pi / 180; x, y = 150*math.cos(a), 150*math.sin(a)
        s.append('<circle cx="%.1f" cy="%.1f" r="6" fill="#090B0E" stroke="#38BDF8" stroke-width="2"/>' % (x, y))
        tx, ty = (118 if i % 2 else 126)*math.cos(a), 126*math.sin(a)
        s.append('<text x="%.1f" y="%.1f" text-anchor="middle" dominant-baseline="middle">%s</text>' % (tx, ty + (0 if i % 2 else (10 if i == 0 else -8)), w))
    for i, w in enumerate(["WATCH", "LIKE", "SHARE", "SKIP"]):
        a = (-45 + i * 90) * math.pi / 180; x, y = 74*math.cos(a), 74*math.sin(a)
        s.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="#F59E0B"/>' % (x, y))
        s.append('<text class="you" x="%.1f" y="%.1f" text-anchor="middle" dominant-baseline="middle">%s</text>' % (48*math.cos(a), 48*math.sin(a), w))
    s.append('<path d="M 0 -150 A 150 150 0 0 1 150 0" fill="none" stroke="#38BDF8" stroke-width="4"/>')
    s.append('</g><circle r="5" fill="#F5F2EB"/></svg>')
    return "".join(s)
A_JS = """<script>(function(){var d=document.querySelector('.a-dial'),g=document.getElementById('spin');if(!d)return;var a=0,on=0,l=0;
function ang(e){var r=d.getBoundingClientRect();return Math.atan2(e.clientY-r.top-r.height/2,e.clientX-r.left-r.width/2)*180/Math.PI}
d.addEventListener('pointerdown',function(e){if(on)return;on=1;d.setPointerCapture(e.pointerId);l=ang(e)});
d.addEventListener('pointermove',function(e){if(!on)return;var n=ang(e),dl=n-l;if(dl>180)dl-=360;if(dl<-180)dl+=360;a+=dl;l=n;g.setAttribute('transform','rotate('+a.toFixed(1)+')')});
['pointerup','pointercancel'].forEach(function(t){d.addEventListener(t,function(){on=0})})})()</script>"""
WAVE = '<svg class="a-wave" viewBox="0 0 400 28" preserveAspectRatio="none" aria-hidden="true"><path d="M0 14 ' + " ".join("L%d %.1f" % (x, 14 + (11 * math.sin(x / 9.0) * math.exp(-((x - 200) / 120.0) ** 2))) for x in range(0, 401, 4)) + '" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'

def a_index():
    b = ['<header class="a-bar"><a class="leave mono" href="https://www.weather.gov/">Leave</a><span class="name mono">The Loop</span></header><main class="a-main">']
    b.append('<section class="a-hero"><div>' + a_dial() + '<p class="a-hint">Turn it with your thumb. It moves only while you do.</p></div><div><h1>The Loop</h1><p class="a-sub mono">' + SUB + '</p><p class="a-lede">' + LEDE + '</p></div></section>')
    b.append('<section class="a-panel human"><p style="margin:0 0 8px">' + DANGER + '</p><a class="a-card" style="margin:0" href="#"><b>' + NOW + '</b></a></section>')
    b.append('<section class="a-panel machine"><p style="margin:0">' + VOW + '</p></section><div class="a-parts">')
    for n, (rn, t, ch) in enumerate(PARTS):
        b.append('<section class="a-part"><span class="num" aria-hidden="true">%02d</span><span class="mono" style="color:var(--machine)">Part %s</span><h2>%s</h2>' % (n + 1, rn, t))
        for c, q in ch: b.append('<a class="a-card" href="chapter.html"><b>%s</b><span>%s</span></a>' % (c, q))
        b.append('</section>')
    b.append('</div></main>' + A_JS)
    return page("The Loop", A_CSS, "".join(b), "#090B0E")

def a_chapter():
    b = ['<header class="a-bar"><a class="leave mono" href="https://www.weather.gov/">Leave</a><span class="name mono">The Loop</span></header><article class="a-art">']
    b.append('<span class="num" aria-hidden="true">03</span><span class="part mono">Part I: The machine that has no motive</span><h1>How a feed decides</h1><p class="a-q">' + Q + '</p><p class="a-meta">By Shae Stovell. Last reviewed December 14, 2026. An 8 minute read.</p>')
    b.append('<section class="a-panel machine" style="margin:0 0 6px"><span class="mono" style="color:var(--machine)">The short answer</span><p style="margin:8px 0 0">' + SHORT + '</p></section>' + WAVE)
    b.append('<p class="body">' + P1 + '</p><p class="body">' + P2 + '</p><p class="a-pull">' + PULL + '</p><p class="body">' + P3 + '</p><ol class="a-steps">')
    for i, (s, t) in enumerate(STEPS): b.append('<li><i>%02d</i><b>%s</b>%s</li>' % (i + 1, s, t))
    b.append('</ol>' + WAVE + '</article>')
    return page("How a feed decides", A_CSS, "".join(b), "#090B0E")

# ───────────────────────────── B · THE CUTTING BENCH ─────────────────────────────
B_CSS = face("Anton", "anton.woff2") + face("SSerif", "sserif.woff2", "300 800") + face("SSerif", "sserif-i.woff2", "300 800", "italic") + r"""
:root{--flag:#FF5A1F;--k:#0B0A09;--w:#FBFAF6;--tape:#FFE14A}
*{box-sizing:border-box}html{background:var(--flag)}
body{margin:0;background:var(--flag);color:var(--k);font:400 1.1875rem/1.6 SSerif,serif;font-variation-settings:"opsz" 18;-webkit-font-smoothing:antialiased}
a{color:inherit}
.b-rail{position:sticky;top:0;z-index:5;background:var(--k);color:var(--w)}
.b-rail .row{display:flex;align-items:center;gap:10px;padding:6px 10px}
.b-rail a.leave{min-height:44px;display:inline-flex;align-items:center;padding:0 16px;background:var(--w);color:var(--k);text-decoration:none;font:400 1.25rem/1 Anton;letter-spacing:.04em;text-transform:uppercase}
.b-rail a.leave:active,.b-frame:active{transform:scale(.97)}
.b-rail .where{font:italic 400 1rem/1.2 SSerif;margin-left:auto;text-align:right}
.perf{height:18px;background:var(--k);background-image:linear-gradient(90deg,var(--flag) 0 12px,transparent 12px);background-size:26px 9px;background-repeat:repeat-x;background-position:7px 4px}
.perf.w{background-image:linear-gradient(90deg,var(--w) 0 12px,transparent 12px)}
.b-hero{padding:14px 12px 0;position:relative}
h1{font:400 clamp(7rem,45vw,22rem)/.8 Anton,sans-serif;letter-spacing:-.01em;text-transform:uppercase;margin:0;color:var(--k)}
.b-hero h1 span{display:block}.b-hero h1 span+span{margin-top:.04em}
.b-tag{display:inline-block;background:var(--w);padding:6px 12px 7px;margin:14px 0 0;font:italic 500 1.375rem/1.2 SSerif;border:3px solid var(--k)}
.b-x{position:absolute;right:8px;top:18px;width:34vw;max-width:200px;pointer-events:none}
.b-win{background:var(--w);border:3px solid var(--k);margin:14px 12px;padding:16px 16px 18px}
.b-win p{margin:0 0 10px}.b-win p:last-child{margin:0}
.tel{display:inline-flex;min-width:64px;min-height:48px;align-items:center;justify-content:center;background:var(--k);color:var(--w);font:400 1.5rem/1 Anton;letter-spacing:.04em;text-decoration:none;margin:2px 4px;padding:0 12px}
.b-now{display:flex;min-height:56px;align-items:center;justify-content:space-between;background:var(--k);color:var(--w);padding:0 16px;text-decoration:none;font:400 1.375rem/1.1 Anton;letter-spacing:.03em;text-transform:uppercase;margin-top:12px}
.b-reel{margin:34px 0 0}
.b-reel header{padding:0 12px 8px;display:flex;align-items:flex-end;gap:12px}
.b-reel header .rn{font:400 4.5rem/.8 Anton}
.b-reel h2{font:400 1.75rem/1 Anton;text-transform:uppercase;letter-spacing:.01em;margin:0}
.b-strip{background:var(--k)}
.b-frames{display:flex;gap:10px;overflow-x:auto;padding:8px 12px;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch}
.b-frame{flex:0 0 72%;max-width:320px;scroll-snap-align:start;background:var(--w);color:var(--k);text-decoration:none;padding:14px 14px 16px;min-height:168px;display:flex;flex-direction:column;justify-content:space-between;transition:transform .12s cubic-bezier(.23,1,.32,1)}
.b-frame b{font:400 1.625rem/1.02 Anton;text-transform:uppercase;letter-spacing:.01em}
.b-frame span{font-size:1.0625rem;line-height:1.35;margin-top:10px}
.b-head{padding:20px 12px 18px}
.b-head .part{font:italic 500 1.125rem/1.3 SSerif;margin:0 0 10px}
.b-head h1{font-size:clamp(5rem,27vw,13rem);line-height:.84}
.b-read{background:var(--w);border:3px solid var(--k);margin:0 10px;padding:20px 18px 26px}
.b-read .q{font:italic 500 1.5rem/1.25 SSerif;font-variation-settings:"opsz" 32;margin:0 0 10px}
.b-read .meta{font-size:1rem;margin:0 0 20px;padding-bottom:16px;border-bottom:3px solid var(--k)}
.b-read h2{font:400 1.375rem/1 Anton;text-transform:uppercase;letter-spacing:.03em;margin:0 0 8px}
.b-read p{margin:0 0 18px}
.b-pull{font:400 2.5rem/1 Anton;text-transform:uppercase;margin:28px -18px;padding:22px 18px;background:var(--flag);border-top:3px solid var(--k);border-bottom:3px solid var(--k)}
.b-steps{margin:8px -18px 0}
.b-steps .b-frame{flex-basis:62%;min-height:190px;border:0}
.b-steps .b-frame i{font:400 3.5rem/.8 Anton;font-style:normal}
.b-end{margin:26px 12px 40px;display:flex;align-items:center;gap:12px;font:400 1.375rem/1 Anton;text-transform:uppercase;letter-spacing:.04em}
.b-end::before{content:"";width:44px;height:44px;border-radius:50%;background:var(--k);flex:none}
.b-end::after{content:"";height:3px;background:var(--k);flex:1}
@media(min-width:900px){.b-hero h1 span{display:inline}.b-frame{flex-basis:300px}.b-read{max-width:46rem;margin:auto;padding:36px 48px}.b-pull,.b-steps{margin-left:-48px;margin-right:-48px}.b-head{max-width:1200px;margin:auto}}
"""
B_X = '<svg class="b-x" viewBox="0 0 100 100" aria-hidden="true"><path d="M8 12 C30 30 62 66 92 90 M90 8 C66 34 34 62 10 92" fill="none" stroke="#FBFAF6" stroke-width="7" stroke-linecap="round"/></svg>'
def b_rail(where):
    return '<header class="b-rail"><div class="row"><a class="leave" href="https://www.weather.gov/">Leave</a><span class="where">%s</span></div><div class="perf"></div></header>' % where

def b_index():
    b = [b_rail("The Loop, a book in 74 chapters"), '<main class="b-main"><section class="b-hero">' + B_X + '<h1><span>The</span> <span>Loop</span></h1><p class="b-tag">' + SUB + '</p></section>']
    b.append('<section class="b-win"><p>' + LEDE + '</p><p><b>' + VOW + '</b></p></section>')
    b.append('<section class="b-win"><p>' + DANGER + '</p><a class="b-now" href="#"><span>' + NOW + '</span><span aria-hidden="true">&#9654;</span></a></section>')
    for rn, t, ch in PARTS:
        b.append('<section class="b-reel"><header><span class="rn" aria-hidden="true">%s</span><h2>Part %s<br>%s</h2></header><div class="b-strip"><div class="perf w"></div><div class="b-frames">' % (rn, rn, t))
        for c, q in ch: b.append('<a class="b-frame" href="chapter.html"><b>%s</b><span>%s</span></a>' % (c, q))
        b.append('</div><div class="perf w"></div></div></section>')
    b.append('</main>')
    return page("The Loop", B_CSS, "".join(b), "#FF5A1F")

def b_chapter():
    b = [b_rail("Part I, the machine that has no motive"), '<article class="b-art"><header class="b-head"><p class="part">Part I: The machine that has no motive</p><h1>How a feed decides</h1></header><div class="b-read">']
    b.append('<p class="q">' + Q + '</p><p class="meta">By Shae Stovell. Last reviewed December 14, 2026. An 8 minute read.</p><h2>The short answer</h2><p>' + SHORT + '</p><p>' + P1 + '</p><p>' + P2 + '</p><p class="b-pull">' + PULL + '</p><p>' + P3 + '</p>')
    b.append('<div class="b-steps b-strip"><div class="perf w"></div><div class="b-frames">')
    for i, (s, t) in enumerate(STEPS): b.append('<div class="b-frame"><i>%d</i><span><b>%s</b><br>%s</span></div>' % (i + 1, s, t))
    b.append('</div><div class="perf w"></div></div></div><p class="b-end">End of reel</p></article>')
    return page("How a feed decides", B_CSS, "".join(b), "#FF5A1F")

# ───────────────────────────── C · THE PLATE ─────────────────────────────
C_CSS = face("Instrument", "instrument.woff2") + face("Instrument", "instrument-i.woff2", "400", "italic") + face("Spectral", "spectral.woff2") + face("Spectral", "spectral-i.woff2", "400", "italic") + face("Spectral", "spectral-sb.woff2", "600") + r"""
:root{--blue:#0C2E6E;--deep:#08224F;--ink:#EEF3FA;--soft:#B9CBEA;--rule:rgba(238,243,250,.55)}
*{box-sizing:border-box}html{background:var(--blue)}
body{margin:0;background:var(--blue);background-image:radial-gradient(120% 80% at 50% 0,#12397F 0,var(--blue) 55%,var(--deep) 100%);background-attachment:fixed;color:var(--ink);font:400 1.1875rem/1.62 Spectral,serif;-webkit-font-smoothing:antialiased}
a{color:inherit}
.c-edge{display:flex;align-items:center;justify-content:space-between;padding:8px 14px;border-bottom:1px solid var(--rule);position:sticky;top:0;background:var(--blue);z-index:5}
.c-edge a.leave{min-height:44px;min-width:88px;display:inline-flex;align-items:center;justify-content:center;border:1px solid var(--ink);text-decoration:none;font:400 1.25rem/1 Instrument,serif}
.c-edge a.leave:active,.c-cell:active{transform:scale(.97)}
.c-edge .cap{font:italic 400 1.125rem/1.2 Instrument,serif;color:var(--soft)}
.c-title{padding:18px 16px 4px}
h1{font:400 clamp(5.5rem,30vw,13rem)/.82 Instrument,serif;letter-spacing:-.03em;margin:0}
.c-sub{font:italic 400 1.75rem/1.1 Instrument,serif;margin:.25em 0 0;color:var(--ink)}
.c-plate{margin:16px 14px 0;border:1px solid var(--ink);padding:6px;touch-action:pan-y}
.c-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.c-grid svg{display:block;width:100%;border:1px solid var(--rule);background:var(--deep)}
.c-grid svg.on{background:var(--ink);color:var(--deep)}
.c-grid svg{color:var(--ink)}
.c-capt{font:italic 400 1.125rem/1.35 Instrument,serif;color:var(--soft);margin:8px 16px 0}
.c-text{margin:26px 16px 0;max-width:36rem}
.c-text p{margin:0 0 14px}
.c-box{border:1px solid var(--ink);margin:22px 14px 0;padding:16px}
.c-box p{margin:0 0 10px}
.tel{display:inline-flex;min-width:64px;min-height:48px;align-items:center;justify-content:center;border:1px solid var(--ink);font:400 1.5rem/1 Instrument,serif;text-decoration:none;margin:2px 4px;padding:0 12px;background:var(--ink);color:var(--deep)}
.c-now{display:flex;min-height:56px;align-items:center;padding:0 14px;background:var(--ink);color:var(--deep);text-decoration:none;font:400 1.5rem/1.1 Instrument,serif}
.c-part{margin:44px 14px 0}
.c-part header{display:flex;align-items:baseline;gap:12px;border-bottom:1px solid var(--ink);padding-bottom:6px;margin-bottom:6px}
.c-part .pl{font:italic 400 1.125rem/1 Instrument,serif;color:var(--soft);white-space:nowrap}
.c-part h2{font:400 2rem/1 Instrument,serif;margin:0}
.c-cells{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.c-cell{border:1px solid var(--rule);background:rgba(8,34,79,.6);padding:10px 10px 12px;text-decoration:none;min-height:150px;display:flex;flex-direction:column;justify-content:space-between;transition:transform .12s cubic-bezier(.23,1,.32,1)}
.c-cell b{font:400 1.4375rem/1.02 Instrument,serif}
.c-cell span{font-size:.9375rem;line-height:1.3;color:var(--soft);margin-top:8px}
.c-art{padding:0 16px 60px;max-width:40rem;margin:auto}
.c-art .part{font:italic 400 1.1875rem/1.3 Instrument,serif;color:var(--soft);margin:22px 0 6px}
.c-art h1{font-size:clamp(4rem,19vw,8rem);line-height:.86}
.c-q{font:italic 400 1.625rem/1.2 Instrument,serif;margin:14px 0 8px}
.c-meta{font-size:1rem;color:var(--soft);margin:0 0 6px}
.c-strip{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;border:1px solid var(--ink);padding:6px;margin:18px -4px 6px}
.c-strip figure{margin:0}.c-strip svg{display:block;width:100%;border:1px solid var(--rule);background:var(--deep)}
.c-strip figcaption{font:italic 400 1rem/1.1 Instrument,serif;padding-top:5px;text-align:center}
.c-art h2{font:400 1.75rem/1.1 Instrument,serif;margin:28px 0 8px;border-top:1px solid var(--rule);padding-top:12px}
.c-art p{margin:0 0 16px}
.c-pull{font:italic 400 2.375rem/1.04 Instrument,serif;letter-spacing:-.01em;margin:30px 0;padding-left:16px;border-left:1px solid var(--ink)}
.c-steps{list-style:none;padding:0;margin:0;display:grid;gap:0;border-top:1px solid var(--ink)}
.c-steps li{display:grid;grid-template-columns:3.2rem 1fr;gap:8px;border-bottom:1px solid var(--rule);padding:12px 0}
.c-steps i{font:400 2.75rem/.9 Instrument,serif;font-style:normal}
@media(min-width:900px){.c-top{display:grid;grid-template-columns:5fr 6fr;gap:30px;max-width:1240px;margin:auto;align-items:end}.c-cells{grid-template-columns:repeat(6,1fr)}.c-part,.c-box,.c-text{max-width:1240px;margin-left:auto;margin-right:auto}.c-grid{grid-template-columns:repeat(6,1fr)}}
"""
def c_frame(i, n=12):
    t = i / float(n)
    off = (i * 9) % 36                         # the feed sliding under the glass
    ty = 62 - 26 * math.sin(math.pi * ((i % 6) / 5.0))   # the thumb: down, up, lift, again
    s = ['<svg viewBox="0 0 60 84" data-f="%d" role="img" aria-label="Frame %d">' % (i, i + 1)]
    s.append('<rect x="14" y="6" width="32" height="64" rx="4" fill="none" stroke="currentColor" stroke-width="1.2"/>')
    s.append('<clipPath id="k%d"><rect x="16" y="9" width="28" height="58"/></clipPath><g clip-path="url(#k%d)" stroke="currentColor" fill="none" stroke-width="1">' % (i, i))
    for k in range(-1, 4):
        y = 10 + k * 36 - off + 18
        s.append('<rect x="18" y="%.1f" width="24" height="20"/><line x1="18" y1="%.1f" x2="36" y2="%.1f"/><line x1="18" y1="%.1f" x2="30" y2="%.1f"/>' % (y - 18, y + 6, y + 6, y + 10, y + 10))
    s.append('</g>')
    s.append('<path d="M52 %.1f c-6 -3 -13 -6 -15 -10 c-1.5 -3 2 -5 4.5 -3 l9 6" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/>' % (ty + 14))
    s.append('<text x="5" y="80" font-size="7" font-family="Instrument,serif" fill="currentColor">%d</text></svg>' % (i + 1))
    return "".join(s)

def c_mech(k):
    import random; rnd = random.Random(7 + k)
    s = ['<svg viewBox="0 0 60 60" aria-hidden="true" style="color:#EEF3FA">']
    if k == 0:
        for _ in range(70): s.append('<circle cx="%.1f" cy="%.1f" r="1.1" fill="currentColor"/>' % (rnd.uniform(5, 55), rnd.uniform(5, 55)))
    elif k == 1:
        for _ in range(70): s.append('<circle cx="%.1f" cy="%.1f" r="1.1" fill="currentColor" opacity=".25"/>' % (rnd.uniform(5, 55), rnd.uniform(5, 55)))
        for _ in range(16): s.append('<circle cx="%.1f" cy="%.1f" r="1.5" fill="currentColor"/>' % (rnd.uniform(18, 42), rnd.uniform(18, 42)))
        s.append('<rect x="15" y="15" width="30" height="30" fill="none" stroke="currentColor" stroke-width=".8"/>')
    elif k == 2:
        for j in range(8):
            y = 8 + j * 6; w = rnd.uniform(8, 40)
            s.append('<circle cx="8" cy="%d" r="1.5" fill="currentColor"/><line x1="13" y1="%d" x2="%.1f" y2="%d" stroke="currentColor" stroke-width="1.6"/>' % (y, y, 13 + w, y))
    else:
        ws = sorted([rnd.uniform(8, 40) for _ in range(8)], reverse=True)
        for j, w in enumerate(ws):
            y = 8 + j * 6
            s.append('<circle cx="8" cy="%d" r="1.5" fill="currentColor"/><line x1="13" y1="%d" x2="%.1f" y2="%d" stroke="currentColor" stroke-width="%s"/>' % (y, y, 13 + w, y, "2.4" if j < 2 else "1.2"))
    s.append('</svg>')
    return "".join(s)

C_JS = """<script>(function(){var p=document.querySelector('.c-plate');if(!p)return;var f=[].slice.call(p.querySelectorAll('svg')),cur=-1;
function at(e){var el=document.elementFromPoint(e.clientX,e.clientY);el=el&&el.closest('svg[data-f]');if(!el)return;var i=+el.dataset.f;if(i===cur)return;if(cur>=0)f[cur].classList.remove('on');cur=i;el.classList.add('on')}
p.addEventListener('pointerdown',at);p.addEventListener('pointermove',function(e){if(e.pointerType==='mouse'||e.pressure>0)at(e)});})()</script>"""
def c_edge(cap):
    return '<header class="c-edge"><a class="leave" href="https://www.weather.gov/">Leave</a><span class="cap">%s</span></header>' % cap

def c_index():
    b = [c_edge("The Loop"), '<main class="c-main"><div class="c-top"><section class="c-title"><h1>The Loop</h1><p class="c-sub">' + SUB + '</p></section>']
    fr = "".join(c_frame(i).replace('<svg ', '<svg class="on" ', 1) if i == 4 else c_frame(i) for i in range(12))
    b.append('<section><div class="c-plate"><div class="c-grid">' + fr + '</div></div><p class="c-capt">Plate 1. One thumb and one feed, in twelve frames. Run a finger across the plate to play it. Lift, and it stops.</p></section></div>')
    b.append('<section class="c-text"><p>' + LEDE + '</p><p>' + VOW + '</p></section>')
    b.append('<section class="c-box"><p>' + DANGER + '</p><a class="c-now" href="#">' + NOW + '</a></section>')
    for n, (rn, t, ch) in enumerate(PARTS):
        b.append('<section class="c-part"><header><span class="pl">Part %s</span><h2>%s</h2></header><div class="c-cells">' % (rn, t))
        for c, q in ch: b.append('<a class="c-cell" href="chapter.html"><b>%s</b><span>%s</span></a>' % (c, q))
        b.append('</div></section>')
    b.append('</main>' + C_JS)
    return page("The Loop", C_CSS, "".join(b), "#0C2E6E")

def c_chapter():
    b = [c_edge("Part I, the machine that has no motive"), '<article class="c-art"><p class="part">Part I: The machine that has no motive</p><h1>How a feed decides</h1><p class="c-q">' + Q + '</p><p class="c-meta">By Shae Stovell. Last reviewed December 14, 2026. An 8 minute read.</p>']
    b.append('<div class="c-strip">' + "".join('<figure>%s<figcaption>%s</figcaption></figure>' % (c_mech(i), s.split()[0]) for i, (s, t) in enumerate(STEPS)) + '</div><p class="c-meta" style="font-style:italic">One second inside a feed: gather, narrow, predict, score.</p>')
    b.append('<h2>The short answer</h2><p>' + SHORT + '</p><p>' + P1 + '</p><p>' + P2 + '</p><p class="c-pull">' + PULL + '</p><p>' + P3 + '</p><ol class="c-steps">')
    for i, (s, t) in enumerate(STEPS): b.append('<li><i>%d</i><span><b>%s.</b> %s</span></li>' % (i + 1, s, t))
    b.append('</ol></article>')
    return page("How a feed decides", C_CSS, "".join(b), "#0C2E6E")

for d, fi, fc in (("a", a_index, a_chapter), ("b", b_index, b_chapter), ("c", c_index, c_chapter)):
    os.makedirs(os.path.join(H, d), exist_ok=True); write(d, "index.html", fi()); write(d, "chapter.html", fc())
print("wrote a, b, c")
