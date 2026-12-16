#!/usr/bin/env python3
"""Static design comps for The Loop (3 directions x 4 screens). Real book text; comps only, not the built site."""
import json, html, math, os
H = os.path.dirname(os.path.abspath(__file__))
PARTS = json.load(open(H + '/parts.json'))
E = html.escape

# ---------- real text (from library/loop) ----------
TITLE = 'You are reading this on it'
DECK = 'Why can’t I stop checking my phone, even when I don’t want to?'
SHORT = ('Why can’t you stop checking your phone? Mostly habit. A pause, a buzz or a dull moment cues the check, '
         'and apps are tested and tuned so the check sometimes pays. In a 2020 US study, self-control problems accounted '
         'for 31 percent of people’s social media use, and limits they set themselves cut it.')
LEGAL = ('This is general information, not legal advice. It isn\'t therapy or medical advice either, and it doesn\'t replace '
         'a qualified professional. Laws differ by state and by country. If you or someone else is in danger right now, call 911.')
SAFETY = ('If you or someone else is in danger right now, call <a href="#">911</a>. If you’re thinking about not being here, '
          'call or text <a href="#">988</a>. If someone is threatening to share an image of you, or money is leaving your account '
          'right now, go to <a href="#">If it’s happening right now</a>.')
TWO = [
    'The urge to check is mostly habit. A cue (a pause, a badge, a dull moment) sets off a check that sometimes pays, and apps are tuned to make it pay.',
    'It isn’t a character flaw. In a 2020 study of about 2,000 US adults, self-control problems accounted for an average of 31 percent of their social media use.',
    'The same study found something that worked. Offered a tool to set their own daily limits, 89 percent of people used it, and their use fell and stayed lower.',
]
STEP = 'Tonight, turn off alerts from every app that isn’t a person or a deadline.'
CASE = [
    'Terrence is 58 and parked for the night at a truck stop outside Amarillo. The engine ticks as it cools. He’s reading a long article his sister sent him, and he’s enjoying it.',
    'Halfway down, at the end of a paragraph, his thumb slides to the corner of the screen. The video app has a red badge with the number 3 on it. He opens it. He doesn’t remember deciding to.',
    'Twenty minutes later he’s watching a man in Ohio retread a tractor tire. Terrence doesn’t own a tractor. He goes back to the article and can’t find his place.',
]
Q1 = 'Why can’t I stop checking my phone?'
BODY1 = [
    'Because checking has become a habit, and habits don’t wait for a decision. A habit is a response that a cue sets off by itself: the end of a paragraph, a red badge, a quiet moment, a flicker of boredom. Terrence didn’t choose to open the app. The pause chose for him.',
    'Every check that pays off (a message, a laugh, something new) makes the next reach more likely. The payoffs come at uneven times, and <a href="#">Variable reward</a> explains why uneven payoffs hold on so well.',
    'In 2020, the economists Hunt Allcott, Matthew Gentzkow and Lena Song ran an experiment with about 2,000 American adults who used six apps, among them Facebook, Instagram and YouTube. They estimated that self-control problems, made worse by habit, accounted for an average of 31 percent of the time people spent on those apps. That’s about 48 minutes a day.',
    'The same experiment offered some people a tool to set their own daily time limits. Nobody had to use it, and nobody was paid to. Still, 89 percent did, and their use fell and stayed lower than the comparison group’s. Given a tool, people used it.',
]
Q2 = 'What should I notice while I read this?'
BODY2 = [
    'You’ll probably feel the urge to check something else before this chapter ends. It may arrive on a page you’re enjoying, usually just after a paragraph ends, as a small pressure toward the corner of the screen.',
    'When it comes, notice it. That pressure is this book’s subject, showing up in person. Nothing on this page set it off. It was built over years by a device that rewarded the reach, and it will keep arriving.',
]
STANCE = 'A free book about how algorithms manipulate attention, and what you can change.'
TAGLINE = 'The machine that learns you.'
NCH = sum(len(p[2]) for p in PARTS)

FONTS = """
@font-face{font-family:Fraunces;src:url(f/Fraunces.ttf);font-weight:100 900;font-style:normal}
@font-face{font-family:Fraunces;src:url(f/Fraunces-Italic.ttf);font-weight:100 900;font-style:italic}
@font-face{font-family:Plex;src:url(f/IBMPlexMono-Regular.ttf);font-weight:400}
@font-face{font-family:Plex;src:url(f/IBMPlexMono-Medium.ttf);font-weight:500}
@font-face{font-family:InstrSerif;src:url(f/InstrumentSerif-Regular.ttf);font-style:normal}
@font-face{font-family:InstrSerif;src:url(f/InstrumentSerif-Italic.ttf);font-style:italic}
@font-face{font-family:Newsreader;src:url(f/Newsreader.ttf);font-weight:200 800;font-style:normal}
@font-face{font-family:Newsreader;src:url(f/Newsreader-Italic.ttf);font-weight:200 800;font-style:italic}
@font-face{font-family:Hanken;src:url(f/Hanken.ttf);font-weight:100 900}
"""

def page(css, body, cls='', title='The Loop'):
    return (f'<!doctype html><html lang="en" class="{cls}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title>'
            f'<style>{FONTS}{css}</style></head><body>{body}</body></html>')

def parts_html(limit=None):
    out = []
    for i, (n, t, chs) in enumerate(PARTS[: limit or len(PARTS)]):
        rows = ''.join(f'<li><a href="#"><b>{E(a)}</b><span>{E(b)}</span></a></li>' for a, b in chs)
        out.append(f'<section class="part"><h3><small>Part {n}</small><span>{E(t)}</span></h3><ol>{rows}</ol></section>')
    return ''.join(out)

def article(with_blocks=True, opener=True, reading=True):
    h = f'<header class="ah"><h1>{E(TITLE)}</h1><p class="deck">{E(DECK)}</p></header>'
    if opener:
        h += (f'<div class="blk"><div class="t"><section class="short"><h2>The short answer</h2><p>{E(SHORT)}</p></section>'
              f'<p class="legal">{E(LEGAL)} <a href="#">Full notice</a>.</p></div>'
              f'<aside class="mn"><b>Pattern</b><p>The Decoder calls this one <a href="#">Time Theft</a>.</p></aside></div>')
        h += (f'<section class="two"><h2>The two-minute version</h2>' + ''.join(f'<p>{E(p)}</p>' for p in TWO) +
              f'<p class="step"><b>One small step.</b> {E(STEP)}</p></section>')
        h += (f'<section class="case"><h2>Invented person. Real mechanics.</h2>' + ''.join(f'<p>{E(p)}</p>' for p in CASE) + '</section>')
    if reading:
        h += f'<section class="qa"><h2>{E(Q1)}</h2>'
        h += f'<div class="blk"><div class="t"><p>{BODY1[0]}</p></div></div>'
        h += (f'<div class="blk"><div class="t"><p>{BODY1[1]}</p></div>'
              f'<aside class="mn"><b>Read next</b><p><a href="#">Variable reward</a>: why uneven payoffs hold on so well.</p></aside></div>')
        h += (f'<div class="blk"><div class="t"><p>{BODY1[2]}</p></div>'
              f'<aside class="mn"><b>Source</b><p>Allcott, Gentzkow and Song, 2020. Self-control and social media use.</p></aside></div>')
        h += f'<div class="blk"><div class="t"><p>{BODY1[3]}</p></div></div></section>'
        h += f'<section class="qa"><h2>{E(Q2)}</h2>' + ''.join(f'<div class="blk"><div class="t"><p>{p}</p></div></div>' for p in BODY2) + '</section>'
        h += '<div class="end" aria-hidden="true"><svg viewBox="0 0 40 40" width="28" height="28"><circle cx="20" cy="20" r="14" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></div>'
    return h

# =====================================================================
# DIRECTION A: THE READOUT
# =====================================================================
def dial(size=760):
    cx = cy = size / 2
    r = size / 2 - 6
    ticks = ''
    for k in range(180):
        a = math.radians(k * 2 - 90)
        long = k % 5 == 0
        r2 = r - (18 if long else 8)
        ticks += (f'<line x1="{cx+r*math.cos(a):.1f}" y1="{cy+r*math.sin(a):.1f}" x2="{cx+r2*math.cos(a):.1f}" y2="{cy+r2*math.sin(a):.1f}" '
                  f'stroke="currentColor" stroke-width="{1.4 if long else .8}" opacity="{.9 if long else .5}"/>')
    ang = math.radians(-52)
    px, py = cx + (r - 70) * math.cos(ang), cy + (r - 70) * math.sin(ang)
    # open ring: dashed arc leaving a gap
    ring = lambda rr, op: f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="currentColor" stroke-width="1" opacity="{op}"/>'
    circ = 2 * math.pi * (r - 120)
    gap = f'<circle cx="{cx}" cy="{cy}" r="{r-120}" fill="none" stroke="var(--acc)" stroke-width="2.5" stroke-dasharray="{circ*.86:.0f} {circ*.14:.0f}" transform="rotate(-70 {cx} {cy})"/>'
    return (f'<svg class="dial" viewBox="0 0 {size} {size}" aria-hidden="true" style="color:var(--edge)">{ticks}{ring(r-40,.35)}{gap}{ring(r-200,.3)}'
            f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="var(--acc)" stroke-width="1.5"/>'
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="var(--acc)"/><circle cx="{cx}" cy="{cy}" r="3" fill="var(--acc)"/></svg>')

A_CSS = """
:root{--bg:#0b0e12;--panel:#111820;--card:#141c26;--fg:#e8ecf1;--fg2:#a5afbc;--acc:#8dbbf0;--edge:#5d6c7e;--line:rgba(141,160,184,.2);--leave:#962c3a;--warm:#f0909b;--serif:Fraunces,Georgia,serif;--mono:Plex,ui-monospace,monospace}
.pp{--bg:#f4efe4;--panel:#eae3d3;--card:#fbf8f0;--fg:#1a1814;--fg2:#4a443a;--acc:#194573;--edge:#7a7060;--line:rgba(60,50,30,.2);--leave:#8a2432;--warm:#8a2432}
*{box-sizing:border-box;margin:0}h1,h2{text-wrap:balance}html{background:var(--bg)}body{background:var(--bg);color:var(--fg);font:400 18px/1.6 var(--serif);font-variation-settings:"opsz" 14;-webkit-font-smoothing:antialiased;min-height:100vh}
a{color:var(--acc);text-underline-offset:.2em}
.grid{background-image:radial-gradient(var(--line) 1px,transparent 1.3px);background-size:24px 24px}
.bar{height:56px;display:flex;align-items:center;gap:20px;padding:0 28px;border-bottom:1px solid var(--line);position:relative;background:var(--bg)}
.bar:after{content:"";position:absolute;left:0;right:0;bottom:-6px;height:5px;background:repeating-linear-gradient(90deg,var(--edge) 0 1px,transparent 1px 8px),repeating-linear-gradient(90deg,var(--edge) 0 1px,transparent 1px 40px);background-size:100% 3px,100% 5px;background-repeat:no-repeat;opacity:.55}
.bar .home{font:500 20px/1 var(--serif);color:var(--fg);text-decoration:none;font-variation-settings:"opsz" 36;letter-spacing:-.01em}
.bar .loc{font:400 14px/1 var(--mono);color:var(--fg2);margin-left:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:46vw}
.bar .sp{flex:1}.bar a.b,.bar button.b{font:400 15px/1 var(--mono);color:var(--fg);text-decoration:none;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 6px;background:none;border:0}
.leave{font:500 15px/1 var(--mono);background:var(--leave);color:#fff;border-radius:2px;padding:0 16px;min-height:40px;display:inline-flex;align-items:center;text-decoration:none}
.ico{width:18px;height:18px;stroke:currentColor;fill:none;stroke-width:1.6}
.cover{position:relative;overflow:hidden;min-height:calc(100vh - 56px)}
.dial{position:absolute;width:880px;height:880px;right:-250px;bottom:-330px;opacity:.9}
.cv{position:relative;z-index:1;display:grid;grid-template-columns:7fr 5fr;gap:64px;padding:88px 64px 64px;max-width:1440px;margin:0 auto}
h1.t{font:300 clamp(56px,8.4vw,128px)/.94 var(--serif);letter-spacing:-.035em;font-variation-settings:"opsz" 144,"SOFT" 0;max-width:9.5em}
.stance{font:400 22px/1.45 var(--serif);color:var(--fg2);max-width:30em;margin:36px 0 36px}
.btns{display:flex;gap:14px;flex-wrap:wrap}.btn{font:500 16px/1 var(--mono);min-height:52px;padding:0 24px;display:inline-flex;align-items:center;border-radius:2px;text-decoration:none}
.btn.p{background:var(--acc);color:var(--bg)}.btn.g{border:1px solid var(--edge);color:var(--fg)}
.ro{background:var(--panel);border:1px solid var(--line);padding:28px 28px 22px;align-self:start;margin-top:28px;position:relative}
.ro h2{margin:0;font:400 22px/1.2 var(--serif);font-variation-settings:"opsz" 30}.ro .n{font:400 15px/1.45 var(--serif);color:var(--fg2);margin:8px 0 20px;font-style:italic}
.ro dl{display:grid;gap:0}.ro .r{display:flex;align-items:baseline;gap:8px;padding:10px 0;border-top:1px solid var(--line);font:400 15px/1.3 var(--mono)}
.ro dt{color:var(--fg2);white-space:nowrap}.ro .dots{flex:1;border-bottom:1px dotted var(--edge);transform:translateY(-4px)}.ro dd{color:var(--fg);font-variant-numeric:tabular-nums;text-align:right}
.ro .z dd{color:var(--acc)}
.safe{position:relative;z-index:1;max-width:1440px;margin:0 auto;padding:0 64px 36px;box-sizing:border-box;font:400 15.5px/1.5 var(--serif);color:var(--fg2)}.safe a{color:var(--fg)}
.dock{display:none}
/* contents */
.cwrap{max-width:1180px;margin:0 auto;padding:64px 40px 96px}
.cwrap h1{font:300 72px/1 var(--serif);letter-spacing:-.03em;font-variation-settings:"opsz" 144}.cwrap .sub{font-size:20px;color:var(--fg2);margin:18px 0 28px;max-width:34em}
.flt{display:flex;align-items:center;gap:14px;border:1px solid var(--edge);padding:0 16px;min-height:52px;font:400 15px/1 var(--mono);color:var(--fg2);max-width:520px;background:var(--panel)}
.part{margin-top:56px}.part h3{display:flex;align-items:baseline;gap:20px;font:400 34px/1.15 var(--serif);letter-spacing:-.015em;font-variation-settings:"opsz" 48;border-top:1px solid var(--edge);padding-top:18px}
.part h3 small{font:400 14px/1 var(--mono);color:var(--acc);min-width:72px;letter-spacing:0}
.part ol{list-style:none;padding:0;margin:14px 0 0 92px;display:grid;grid-template-columns:1fr 1fr;column-gap:48px}
.part li a{display:block;padding:14px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--fg);min-height:44px}.part li b{font:500 19px/1.3 var(--serif);display:block;font-variation-settings:"opsz" 20}.part li span{font:400 15px/1.45 var(--serif);color:var(--fg2)}
/* chapter */
.cap{display:grid;grid-template-columns:220px minmax(0,1fr);gap:56px;max-width:1280px;margin:0 auto;padding:56px 40px 96px}
.rail{position:sticky;top:24px;align-self:start;font:400 14px/1.4 var(--mono)}.rail h4{font:400 14px/1 var(--mono);color:var(--fg2);margin-bottom:14px}.rail ol{list-style:none;padding:0;border-left:1px solid var(--line)}.rail li a{display:block;padding:8px 14px;color:var(--fg2);text-decoration:none;min-height:36px}.rail li.cur a{color:var(--fg);border-left:2px solid var(--acc);margin-left:-1px}
.ah h1{font:300 64px/1.04 var(--serif);letter-spacing:-.028em;font-variation-settings:"opsz" 144;max-width:12em}.deck{font:italic 400 24px/1.4 var(--serif);color:var(--fg2);margin:20px 0 48px;max-width:28em}
.blk{display:grid;grid-template-columns:minmax(0,62ch) 240px;column-gap:56px}.blk .t{grid-column:1}.mn{grid-column:2;align-self:start;font:400 15px/1.5 var(--serif);color:var(--fg2);border-top:1px solid var(--acc);padding-top:10px;margin-top:6px}.mn b{font:500 13px/1 var(--mono);color:var(--acc);display:block;margin-bottom:6px;font-weight:500}
.blk p,.two p,.case p{margin:0 0 1.15em;max-width:62ch}h2{font:400 28px/1.2 var(--serif);letter-spacing:-.01em;font-variation-settings:"opsz" 36;margin:56px 0 18px}
.short{background:var(--panel);border-left:3px solid var(--acc);padding:20px 24px 4px;margin-top:0}.short h2{font-size:22px;margin:0 0 10px}.short p{font-size:20px;line-height:1.55}
.legal{font:400 14.5px/1.5 var(--serif);color:var(--fg2);margin-top:16px!important}
.two,.case{max-width:62ch}.two{background:var(--card);border:1px solid var(--line);padding:26px 28px 14px;margin-top:40px}.two h2,.case h2{font-size:22px;margin:0 0 14px}
.step{border-top:1px dashed var(--edge);padding-top:14px;margin-top:6px}.step b{font:500 13px/1 var(--mono);color:var(--acc);margin-right:8px;font-weight:500}
.case h2{margin-top:48px;font-style:italic}
.end{max-width:62ch;margin:56px 0 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);display:flex;justify-content:center;padding:18px;color:var(--acc)}
.safebox{border:1px solid var(--leave);background:color-mix(in srgb,var(--leave) 12%,var(--bg));padding:18px 22px;max-width:62ch;margin:0 0 40px;font:400 17px/1.55 var(--serif)}.safebox a{color:var(--fg);font-weight:600}
@media(max-width:900px){.cv{grid-template-columns:1fr;padding:48px 24px 24px;gap:32px}.dial{display:none}.safe{padding:0 24px 112px}h1.t{font-size:58px}.stance{font-size:19px;margin:22px 0 26px}.btn{flex:1 1 100%;justify-content:center}.ro{margin-top:0;padding:22px 20px 16px}
.bar{padding:0 14px;gap:6px}.bar .loc,.bar .hide-m,.bar a.b.hide-m,.bar button.b.hide-m{display:none!important}.bar .home{white-space:nowrap;font-size:19px}.leave{white-space:nowrap}.dock{display:flex;position:fixed;left:0;right:0;bottom:0;background:var(--panel);border-top:1px solid var(--line);padding:0 8px env(safe-area-inset-bottom);z-index:5}.dock a,.dock button{flex:1;min-height:56px;display:flex;align-items:center;justify-content:center;gap:8px;font:400 14px/1 var(--mono);color:var(--fg);text-decoration:none;background:none;border:0}.dock .leave{margin:8px 0;min-height:40px;flex:1.1}
.cwrap{padding:36px 20px 120px}.cwrap h1{font-size:46px}.part h3{flex-direction:column;gap:6px;font-size:26px}.part ol{margin:10px 0 0;grid-template-columns:1fr}
.cap{grid-template-columns:1fr;padding:32px 20px 120px;gap:0}.rail{display:none}.ah h1{font-size:40px}.deck{font-size:20px;margin-bottom:32px}.blk{display:block}.mn{margin:-0.4em 0 1.4em;padding:10px 0 0}.short p{font-size:18.5px}.two{padding:20px 18px 8px}}
"""

def a_bar(loc=None, mobile_leave=True):
    s = ('<header class="bar"><a class="home" href="#">The Loop</a>'
         + (f'<span class="loc">{E(loc)}</span>' if loc else '')
         + '<span class="sp"></span>'
         '<a class="b" href="#"><svg class="ico" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l5 5"/></svg><span class="hide-m">Search</span></a>'
         '<a class="b hide-m" href="#">Help</a><button class="b hide-m"><svg class="ico" viewBox="0 0 24 24"><path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/></svg>Display</button>'
         '<a class="leave" href="#">Leave now</a></header>')
    return s

A_DOCK = ('<nav class="dock" aria-label="Quick controls"><button><svg class="ico" viewBox="0 0 24 24"><path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/></svg>Display</button>'
          '<a href="#"><svg class="ico" viewBox="0 0 24 24"><path d="M4 6h16M4 12h16M4 18h10"/></svg>Contents</a><a class="leave" href="#">Leave now</a></nav>')

def a_cover():
    rows = [('Window', '1440 × 900'), ('Pointer', 'fine, hover'), ('Colour scheme', 'dark'), ('Motion', 'no preference'),
            ('Language', 'en-US'), ('Time zone', 'America/Chicago'), ('Came from', 'nothing (typed)'), ('Stored on this device', '0 items, 0 cookies')]
    dl = ''.join(f'<div class="r{" z" if i==7 else ""}"><dt>{E(a)}</dt><span class="dots"></span><dd>{E(b)}</dd></div>' for i, (a, b) in enumerate(rows))
    body = (a_bar() + f'<main class="cover grid">{dial()}<div class="cv"><div><h1 class="t">{E(TAGLINE)}</h1><p class="stance">{E(STANCE)}</p>'
            '<div class="btns"><a class="btn p" href="#">Start here</a><a class="btn g" href="#">Where are you right now?</a></div></div>'
            '<aside class="ro" aria-labelledby="ro-h"><h2 id="ro-h">What this page can see</h2>'
            '<p class="n">Read once, in your browser, to show you. Sent nowhere.</p><dl>' + dl + '</dl></aside></div>'
            f'<div class="safe"><p style="max-width:34em">{SAFETY}</p></div></main>' + A_DOCK)
    return page(A_CSS, body, 'dk')

def a_contents():
    body = (a_bar('Contents') + '<main class="grid"><div class="cwrap"><h1>Contents</h1>'
            f'<p class="sub">Eleven parts, then the back of the book. Every chapter stands alone, with its sources.</p>'
            f'<div class="flt"><svg class="ico" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l5 5"/></svg>Filter {NCH} chapters by word or question</div>'
            + parts_html(4) + '</div></main>' + A_DOCK)
    return page(A_CSS, body, 'dk')

def a_chapter():
    rail = ('<nav class="rail" aria-label="On this page"><h4>On this page</h4><ol><li class="cur"><a href="#">The short answer</a></li>'
            '<li><a href="#">The two-minute version</a></li><li><a href="#">Invented person</a></li><li><a href="#">' + E(Q1) + '</a></li><li><a href="#">' + E(Q2) + '</a></li></ol></nav>')
    body = (a_bar('Part I · You are reading this on it · ' + Q1) + f'<main class="grid"><div class="cap">{rail}<article>' +
            article(opener=False, reading=True).replace('<header class="ah">', '<header class="ah">') + '</article></div></main>' + A_DOCK)
    return page(A_CSS, body, 'pp')

def a_hard():
    rail = ('<nav class="rail" aria-label="On this page"><h4>On this page</h4><ol><li class="cur"><a href="#">The short answer</a></li>'
            '<li><a href="#">The two-minute version</a></li><li><a href="#">Invented person</a></li><li><a href="#">' + E(Q1) + '</a></li></ol></nav>')
    body = (a_bar('Part I · You are reading this on it · The short answer') + f'<main class="grid"><div class="cap">{rail}<article>'
            f'<div class="safebox"><b>If you need help now.</b> {SAFETY}</div>' + article(opener=True, reading=False) + '</article></div></main>' + A_DOCK)
    return page(A_CSS, body, 'dk')

# =====================================================================
# DIRECTION B: THE PLATE
# =====================================================================
B_CSS = """
:root{--bg:#e3e9ef;--ink:#1c1b19;--ink2:#4a4d52;--rule:#1c1b19;--paper:#f3f1ec;--cover:#1d2a3a;--cream:#efe9dc;--mono:Plex,ui-monospace,monospace;--disp:InstrSerif,Georgia,serif;--txt:Newsreader,Georgia,serif}
*{box-sizing:border-box;margin:0}h1,h2{text-wrap:balance}body{background:var(--bg);color:var(--ink);font:400 19px/1.62 var(--txt);font-variation-settings:"opsz" 16;min-height:100vh;-webkit-font-smoothing:antialiased}a{color:var(--ink)}
.top{display:flex;justify-content:space-between;align-items:center;padding:14px 20px 12px;border-bottom:1.5px solid var(--rule);font:400 15px/1 var(--mono);letter-spacing:.02em;text-transform:uppercase}
.top nav{display:flex;gap:6px 22px;align-items:center}.top a{text-decoration:none;min-height:44px;display:inline-flex;align-items:center}.top .leave{background:var(--ink);color:var(--bg);padding:0 14px;min-height:40px}
.sub2{display:flex;justify-content:space-between;padding:12px 20px;font:400 14px/1 var(--mono);text-transform:uppercase}
.strip{overflow:hidden;white-space:nowrap;padding:18px 0 14px;font:400 clamp(44px,6vw,92px)/1 var(--disp);letter-spacing:-.02em}.strip span{margin:0 28px}.strip i{color:var(--ink2)}.strip sup{font:400 12px/1 var(--mono);margin-left:8px;vertical-align:top}
.stage{margin:0 16px;background:linear-gradient(180deg,#9fb1c4 0%,#c9c2b6 62%,#e7c9b8 100%);min-height:470px;position:relative;display:grid;place-items:center;overflow:hidden;perspective:1500px}
.book{width:260px;height:370px;position:relative;transform-style:preserve-3d;transform:rotateY(30deg) rotateX(6deg);filter:drop-shadow(30px 40px 40px rgba(20,30,40,.35))}
.book .face{position:absolute;inset:0;background:var(--cover);color:var(--cream);padding:28px 26px;display:flex;flex-direction:column;justify-content:space-between;transform:translateZ(22px)}
.book .face h2{font:400 54px/.96 var(--disp);letter-spacing:-.015em}.book .face small{font:400 12px/1.4 var(--mono);text-transform:uppercase;letter-spacing:.08em;opacity:.85}
.book .spine{position:absolute;left:0;top:0;width:44px;height:100%;background:#16212e;transform-origin:left center;transform:translateX(-22px) translateZ(22px) rotateY(-90deg);display:flex;align-items:center;justify-content:center}
.book .spine span{writing-mode:vertical-rl;transform:rotate(180deg);font:400 20px/1 var(--disp);color:var(--cream);letter-spacing:.02em}
.book .edge{position:absolute;right:0;top:3px;width:44px;height:calc(100% - 6px);background:repeating-linear-gradient(0deg,#e9e3d6 0 2px,#cfc8b8 2px 3px);transform-origin:right center;transform:translateX(22px) translateZ(22px) rotateY(90deg)}
.book .back{position:absolute;inset:0;background:#101a26;transform:translateZ(-22px)}
.stage .cap{position:absolute;left:22px;bottom:18px;font:400 14px/1.3 var(--mono);text-transform:uppercase}.stage .cap2{position:absolute;right:22px;bottom:18px;font:400 14px/1.3 var(--mono);text-transform:uppercase}
.lede{display:grid;grid-template-columns:1.4fr 1fr;gap:40px;padding:26px 20px 24px;align-items:end}.lede h1{font:400 clamp(52px,6.2vw,100px)/.94 var(--disp);letter-spacing:-.025em}.lede p{font:400 24px/1.4 var(--txt);max-width:24em;justify-self:end}
.go{display:flex;gap:28px;padding:0 20px 28px;font:400 15px/1 var(--mono);text-transform:uppercase;flex-wrap:wrap}.go a{border:1.5px solid var(--ink);padding:0 20px;min-height:52px;display:inline-flex;align-items:center;text-decoration:none}.go a.p{background:var(--ink);color:var(--bg)}
.safeb{padding:0 20px 90px;font:400 16px/1.5 var(--txt);color:var(--ink2);max-width:60em}.safeb a{font-weight:600}
.dock{display:none}
.plates{padding:30px 20px 96px;max-width:1380px;margin:0 auto}.plates h1{font:400 clamp(56px,7vw,104px)/.95 var(--disp);letter-spacing:-.02em;margin:18px 0 8px}.plates .sub{font:400 22px/1.4 var(--txt);color:var(--ink2);max-width:30em;margin-bottom:36px}
.part{display:grid;grid-template-columns:5fr 7fr;gap:40px;border-top:1.5px solid var(--rule);padding:22px 0 30px}.part h3{display:flex;flex-direction:column;gap:8px;font:400 clamp(34px,3.6vw,58px)/1 var(--disp);letter-spacing:-.015em}.part h3 small{font:400 14px/1 var(--mono);text-transform:uppercase;letter-spacing:.04em}
.part ol{list-style:none;padding:0;display:grid;gap:0}.part li a{display:grid;grid-template-columns:1fr;text-decoration:none;padding:12px 0;border-bottom:1px solid rgba(28,27,25,.25);min-height:44px}.part li b{font:italic 400 28px/1.15 var(--disp)}.part li:nth-child(even) b{font-style:normal}.part li span{font:400 15.5px/1.45 var(--txt);color:var(--ink2)}
.reader{max-width:1040px;margin:0 auto;padding:42px 20px 110px}.rh{font:400 14px/1.3 var(--mono);text-transform:uppercase;display:flex;justify-content:space-between;border-bottom:1.5px solid var(--rule);padding-bottom:10px;margin-bottom:34px}
.ah h1{font:400 clamp(52px,6.4vw,96px)/.95 var(--disp);letter-spacing:-.02em;max-width:9em}.deck{font:italic 400 28px/1.35 var(--disp);color:var(--ink2);margin:22px 0 44px;max-width:22em}
.blk{display:grid;grid-template-columns:minmax(0,34em) 1fr;column-gap:56px}.blk .t{grid-column:1}.mn{grid-column:2;align-self:start;background:var(--paper);padding:14px 16px;font:400 15px/1.5 var(--txt);margin-top:6px;border:1px solid rgba(28,27,25,.2)}.mn b{font:400 12px/1 var(--mono);text-transform:uppercase;display:block;margin-bottom:6px;letter-spacing:.04em}
.blk p,.two p,.case p{margin:0 0 1.1em;max-width:34em}h2{font:400 40px/1.08 var(--disp);margin:56px 0 18px;letter-spacing:-.01em}
.short{margin:0 0 6px}.short h2{font:400 14px/1 var(--mono);text-transform:uppercase;margin:0 0 14px;letter-spacing:.04em}.short p{font:400 27px/1.38 var(--txt);max-width:26em}
.legal{font:400 14.5px/1.5 var(--txt);color:var(--ink2);margin-top:12px!important}
.two{background:var(--paper);padding:26px 30px 12px;max-width:38em;margin-top:34px;border-top:1.5px solid var(--rule)}.two h2{font:400 14px/1 var(--mono);text-transform:uppercase;margin:0 0 16px}.step{border-top:1px solid var(--ink);padding-top:12px}.step b{font:400 13px/1 var(--mono);text-transform:uppercase;margin-right:8px}
.case h2{font:italic 400 36px/1.1 var(--disp);margin-top:46px}.end{margin:50px 0 0;max-width:34em;text-align:center}
.safebox{border:1.5px solid var(--ink);padding:16px 20px;max-width:38em;margin:0 0 36px;font:400 17px/1.5 var(--txt)}.safebox a{font-weight:600}
@media(max-width:900px){.top{padding:8px 16px;font-size:13px;white-space:nowrap}.top nav{gap:4px}.top nav a.hide-m,.top nav a.s{display:none}.sub2{padding:10px 16px;font-size:12px;white-space:nowrap}.sub2 span:last-child{display:none}.top .leave{display:none}.stage{margin:0 12px;min-height:470px}.book{width:210px;height:300px}.book .face h2{font-size:38px}.lede{grid-template-columns:1fr;padding:26px 16px 18px;gap:18px}.lede p{justify-self:start;font-size:20px}.go{padding:0 16px 22px;gap:12px}.go a{flex:1 1 100%;justify-content:center}.safeb{padding:0 16px 120px}.strip{font-size:40px}
.dock{display:flex;position:fixed;left:0;right:0;bottom:0;background:var(--bg);border-top:1.5px solid var(--ink);z-index:5;padding-bottom:env(safe-area-inset-bottom)}.dock a{flex:1;min-height:56px;display:flex;align-items:center;justify-content:center;font:400 14px/1 var(--mono);text-transform:uppercase;text-decoration:none;color:var(--ink)}.dock a.leave{background:var(--ink);color:var(--bg)}
.plates{padding:20px 16px 120px}.part{grid-template-columns:1fr;gap:14px}.part li b{font-size:25px}.reader{padding:26px 16px 120px}.blk{display:block}.mn{margin:6px 0 1.2em}.short p{font-size:22px}.two{padding:20px 18px 8px}h2{font-size:32px}}
"""

def b_top(loc='Cart-free. Account-free.'):
    return ('<header class="top"><span>[ The Loop ]</span><nav><a class="s" href="#">[ Search ]</a><a class="hide-m" href="#">[ Help ]</a><a class="hide-m" href="#">[ Display ]</a><a class="leave" href="#">[ Leave now ]</a></nav></header>')

B_DOCK = '<nav class="dock"><a href="#">Search</a><a href="#">Display</a><a href="#">Contents</a><a class="leave" href="#">Leave now</a></nav>'

def b_cover():
    names = [p[1] for p in PARTS[:6]]
    strip = ''.join(f'<span>{"<i>" if i%2 else ""}{E(n)}{"</i>" if i%2 else ""}</span>' for i, n in enumerate(names))
    body = (b_top() + '<div class="sub2"><span>[ Volume I · The Catalogue ]</span><span>[ A free book ]</span></div>'
            f'<div class="lede"><h1>{E(TAGLINE)}</h1><p>{E(STANCE)}</p></div>'
            '<div class="stage"><div class="book"><div class="back"></div><div class="spine"><span>The Loop</span></div><div class="edge"></div>'
            '<div class="face"><small>Volume I<br>The Catalogue</small><h2>The Loop</h2><small>The machine<br>that learns you</small></div></div>'
            '<span class="cap">[ ▸ Start here ]</span><span class="cap2">[ Contents + ]</span></div>'
            f'<div class="strip" aria-hidden="true">{strip}</div>'
            '<div class="go"><a class="p" href="#">Start here</a><a href="#">Where are you right now?</a></div>'
            f'<p class="safeb">{SAFETY}</p>' + B_DOCK)
    return page(B_CSS, body)

def b_contents():
    body = (b_top() + '<main class="plates"><div class="rh" style="font:400 14px/1.3 Plex;text-transform:uppercase">[ Contents ]</div><h1>Contents</h1>'
            '<p class="sub">Eleven parts, then the back of the book. Every chapter stands alone, with its sources.</p>' + parts_html(4) + '</main>' + B_DOCK)
    return page(B_CSS, body)

def b_chapter():
    body = (b_top() + '<main class="reader"><div class="rh"><span>[ Part I · You are reading this on it ]</span><span>[ ' + E(Q1) + ' ]</span></div><article>' +
            article(opener=False, reading=True) + '</article></main>' + B_DOCK)
    return page(B_CSS, body)

def b_hard():
    body = (b_top() + '<main class="reader"><div class="rh"><span>[ Part I · You are reading this on it ]</span><span>[ The short answer ]</span></div><article>'
            f'<div class="safebox"><b>[ If you need help now ]</b><br>{SAFETY}</div>' + article(opener=True, reading=False) + '</article></main>' + B_DOCK)
    return page(B_CSS, body)

# =====================================================================
# DIRECTION C: THE MARGIN
# =====================================================================
C_CSS = """
:root{--bg:#fbfbf8;--ink:#1a1a1a;--ink2:#555;--rule:#d9d7d0;--mark:#fbe38a;--link:#1a1a1a;--leave:#a3262f;--ui:Hanken,system-ui,sans-serif;--txt:Newsreader,Georgia,serif}
*{box-sizing:border-box;margin:0}h1,h2{text-wrap:balance}body{background:var(--bg);color:var(--ink);font:400 20px/1.68 var(--txt);font-variation-settings:"opsz" 16;-webkit-font-smoothing:antialiased;min-height:100vh;background-image:radial-gradient(#d6d4cc 1px,transparent 1.2px);background-size:20px 20px;background-attachment:fixed}
a{color:var(--ink);text-decoration-thickness:1px;text-underline-offset:.2em}
.wrap{max-width:1180px;margin:0 auto;background:var(--bg);min-height:100vh;box-shadow:0 0 0 1px var(--rule)}
.top{display:flex;align-items:center;gap:22px;padding:0 32px;min-height:60px;border-bottom:1px solid var(--rule);font:500 15px/1 var(--ui)}.top .home{font:600 22px/1 var(--txt);text-decoration:none;letter-spacing:-.01em;font-variation-settings:"opsz" 36}.top .sp{flex:1}.top a{text-decoration:none;min-height:44px;display:inline-flex;align-items:center}
.top .leave{background:var(--leave);color:#fff;padding:0 16px;min-height:40px;border-radius:3px;font-weight:600}
.dock{display:none}
.mast{padding:56px 32px 16px;display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;align-items:end;border-bottom:1px solid var(--rule)}
.mast h1{font:600 clamp(60px,8vw,118px)/.94 var(--txt);letter-spacing:-.035em;font-variation-settings:"opsz" 72}.mast h1 em{font-style:normal;background:linear-gradient(transparent 58%,var(--mark) 58% 92%,transparent 92%);padding:0 .06em}
.mast p{font:400 20px/1.5 var(--txt);color:var(--ink2);padding-bottom:12px}
.start{display:flex;gap:16px;padding:26px 32px 30px;flex-wrap:wrap;border-bottom:1px solid var(--rule)}.start a{font:600 16px/1 var(--ui);min-height:52px;padding:0 24px;display:inline-flex;align-items:center;text-decoration:none;border:1.5px solid var(--ink)}.start a.p{background:var(--ink);color:#fff}
.toc3{display:grid;grid-template-columns:repeat(3,1fr);gap:0}.toc3 section{padding:26px 28px 30px;border-right:1px solid var(--rule);border-bottom:1px solid var(--rule)}.toc3 section:nth-child(3n){border-right:0}
.toc3 h3{font:600 12.5px/1.3 var(--ui);letter-spacing:.08em;text-transform:uppercase;color:var(--ink2);margin-bottom:6px}.toc3 h4{font:600 24px/1.2 var(--txt);margin-bottom:10px;letter-spacing:-.01em}.toc3 ul{list-style:none;padding:0}.toc3 li a{font:400 17px/1.35 var(--txt);display:block;padding:7px 0;min-height:44px;text-decoration:none;border-bottom:1px solid #ecebe5}
.safeb{padding:26px 32px 90px;font:400 16px/1.55 var(--txt);color:var(--ink2);max-width:52em}.safeb a{font-weight:600}
.cols{display:grid;grid-template-columns:230px minmax(0,1fr);gap:0}.side{border-right:1px solid var(--rule);padding:32px 22px;font:500 15px/1.4 var(--ui);position:sticky;top:0;align-self:start;max-height:100vh;overflow:hidden}.side h4{font:600 12.5px/1 var(--ui);letter-spacing:.08em;text-transform:uppercase;color:var(--ink2);margin:0 0 12px}.side ol{list-style:none;padding:0}.side li a{display:block;text-decoration:none;padding:7px 0;color:var(--ink2);min-height:36px}.side li.cur a{color:var(--ink);font-weight:700;border-left:3px solid var(--mark);padding-left:10px;margin-left:-13px}
.main{padding:40px 40px 100px}.plain{padding:40px 56px 96px}.plain h1{font:600 72px/1 var(--txt);letter-spacing:-.03em;font-variation-settings:"opsz" 72}.plain .sub{font-size:21px;color:var(--ink2);margin:16px 0 14px;max-width:32em}
.part{margin-top:44px;border-top:2px solid var(--ink);padding-top:12px}.part h3{display:flex;gap:18px;align-items:baseline;font:600 30px/1.15 var(--txt);letter-spacing:-.015em}.part h3 small{font:600 12.5px/1 var(--ui);letter-spacing:.08em;text-transform:uppercase;color:var(--ink2);min-width:70px}
.part ol{list-style:none;padding:0;margin:8px 0 0 88px}.part li a{display:block;padding:12px 0;border-bottom:1px solid var(--rule);text-decoration:none;min-height:44px}.part li b{font:600 20px/1.3 var(--txt);display:block}.part li span{font:400 16px/1.45 var(--txt);color:var(--ink2)}
.rh{font:500 14px/1.3 var(--ui);color:var(--ink2);margin-bottom:22px}
.ah h1{font:600 clamp(48px,5.6vw,76px)/1.02 var(--txt);letter-spacing:-.03em;font-variation-settings:"opsz" 72;max-width:11em}.deck{font:italic 400 26px/1.4 var(--txt);color:var(--ink2);margin:16px 0 40px;max-width:24em;border-bottom:1px solid var(--rule);padding-bottom:26px}
.blk{display:grid;grid-template-columns:minmax(0,33em) 260px;column-gap:48px}.blk .t{grid-column:1}.mn{grid-column:2;align-self:start;font:400 15.5px/1.5 var(--ui);color:var(--ink2);border-left:3px solid var(--mark);padding:2px 0 2px 14px;margin-top:6px}.mn b{font:700 12px/1 var(--ui);letter-spacing:.08em;text-transform:uppercase;display:block;margin-bottom:5px;color:var(--ink)}
.blk p,.two p,.case p{margin:0 0 1.15em;max-width:33em}h2{font:600 32px/1.15 var(--txt);margin:50px 0 16px;letter-spacing:-.015em}
.short{border-left:4px solid var(--ink);padding-left:22px}.short h2{font:700 12.5px/1 var(--ui);letter-spacing:.08em;text-transform:uppercase;margin:0 0 10px}.short p{font:400 23px/1.5 var(--txt);max-width:28em}
.legal{font:400 15px/1.5 var(--ui);color:var(--ink2);margin-top:14px!important}
.two{margin-top:36px;max-width:36em;border:1.5px solid var(--ink);padding:24px 28px 10px}.two h2{font:700 12.5px/1 var(--ui);letter-spacing:.08em;text-transform:uppercase;margin:0 0 14px}.step{border-top:1px solid var(--ink);padding-top:12px;font-weight:600}.step b{font:700 12.5px/1 var(--ui);letter-spacing:.08em;text-transform:uppercase;margin-right:8px;background:var(--mark);padding:3px 6px}
.case h2{font:italic 600 28px/1.15 var(--txt);margin-top:44px}.end{margin:50px 0 0;max-width:33em;text-align:center;color:var(--ink2)}
.safebox{border:2px solid var(--leave);padding:16px 22px;max-width:36em;margin:0 0 34px;font:400 17.5px/1.55 var(--txt)}.safebox a{font-weight:700}
@media(max-width:900px){body{font-size:19px}.wrap{box-shadow:none}.top{padding:0 14px;gap:10px}.top .hide-m{display:none}.mast{grid-template-columns:1fr;padding:30px 18px 14px;gap:16px}.mast h1{font-size:45px}.start{padding:18px;gap:10px}.start a{flex:1 1 100%;justify-content:center}.toc3{grid-template-columns:1fr}.toc3 section{border-right:0;padding:20px 18px}.safeb{padding:20px 18px 120px}
.dock{display:flex;position:fixed;left:0;right:0;bottom:0;background:var(--bg);border-top:1px solid var(--ink);z-index:5;padding-bottom:env(safe-area-inset-bottom)}.dock a{flex:1;min-height:56px;display:flex;align-items:center;justify-content:center;font:600 14px/1 var(--ui);text-decoration:none;color:var(--ink)}.dock a.leave{background:var(--leave);color:#fff}
.cols{display:block}.side{display:none}.main{padding:24px 18px 120px}.plain{padding:28px 18px 120px}.plain h1{font-size:44px}.part h3{flex-direction:column;gap:4px;font-size:25px}.part ol{margin:6px 0 0}.blk{display:block}.mn{margin:2px 0 1.3em}.short p{font-size:20px}.two{padding:18px 18px 6px}h2{font-size:26px}}
"""

def c_top(hide=True):
    return ('<header class="top"><a class="home" href="#">The Loop</a><span class="sp"></span><a href="#">Search</a><a class="hide-m" href="#">Contents</a><a class="hide-m" href="#">Help</a>'
            '<a class="hide-m" href="#">Display</a><a class="leave" href="#">Leave now</a></header>')

C_DOCK = '<nav class="dock"><a href="#">Display</a><a href="#">Contents</a><a class="leave" href="#">Leave now</a></nav>'

def c_cover():
    secs = ''
    for n, t, chs in PARTS[:6]:
        li = ''.join(f'<li><a href="#">{E(a)}</a></li>' for a, _ in chs[:4])
        secs += f'<section><h3>Part {n}</h3><h4>{E(t)}</h4><ul>{li}</ul></section>'
    body = ('<div class="wrap">' + c_top() + '<div class="mast"><h1>The machine that learns you.</h1>'
            f'<p>{E(STANCE)}</p></div><div class="start"><a class="p" href="#">Start here</a><a href="#">Where are you right now?</a></div>'
            f'<div class="toc3">{secs}</div><p class="safeb">{SAFETY}</p></div>' + C_DOCK)
    return page(C_CSS, body)

def c_side(cur):
    items = ''.join(f'<li class="{"cur" if i==cur else ""}"><a href="#">Part {n}. {E(t)}</a></li>' for i, (n, t, _) in enumerate(PARTS[:7]))
    return f'<nav class="side" aria-label="Parts"><h4>Parts</h4><ol>{items}</ol></nav>'

def c_contents():
    body = ('<div class="wrap">' + c_top() + '<div class="cols">' + c_side(0) + '<main class="plain"><h1>Contents</h1>'
            '<p class="sub">Eleven parts, then the back of the book. Every chapter stands alone, with its sources.</p>' + parts_html(4) + '</main></div></div>' + C_DOCK)
    return page(C_CSS, body)

def c_chapter():
    body = ('<div class="wrap">' + c_top() + '<div class="cols">' + c_side(0) + '<main class="main"><div class="rh">Part I &nbsp;›&nbsp; You are reading this on it</div><article>' +
            article(opener=False, reading=True) + '</article></main></div></div>' + C_DOCK)
    return page(C_CSS, body)

def c_hard():
    body = ('<div class="wrap">' + c_top() + '<div class="cols">' + c_side(0) + '<main class="main"><div class="rh">Part I &nbsp;›&nbsp; You are reading this on it</div><article>'
            f'<div class="safebox"><b>If you need help now.</b> {SAFETY}</div>' + article(opener=True, reading=False) + '</article></main></div></div>' + C_DOCK)
    return page(C_CSS, body)

SETS = {'A': (a_cover, a_contents, a_chapter, a_hard), 'B': (b_cover, b_contents, b_chapter, b_hard), 'C': (c_cover, c_contents, c_chapter, c_hard)}
NAMES = ('cover', 'contents', 'chapter', 'hard')
for k, fns in SETS.items():
    for n, fn in zip(NAMES, fns):
        open(f'{H}/{k.lower()}-{n}.html', 'w').write(fn())
print('built', [f for f in os.listdir(H) if f.endswith('.html')])
