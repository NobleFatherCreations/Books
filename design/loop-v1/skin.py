"""The Loop's skin: everything about this book that is its own (look, cover, crisis lines).

Loaded by scripts/book/build_book.py, which runs this file with the engine's names already defined (BASE, URL, S, SH,
html, re, ico, mask, telify, CH, ORDER, PLAN, PARTS, META, META_BODY, ROMAN, frame, contents_list, tools_list, OUT, SRC).
Text never lives here: words are in content/loop-v2/ (the cover page, the call list and the notice are the exceptions
every skin carries).

Design: "The page that ends" (docs/REMAKES-DECISION-LOG.md, LO5 and LO7; BOOKS.md "## loop"). The book's subject is
the machinery that holds attention, and its stance is that it uses none of that machinery on its own reader. So the
design argument is restraint that can be checked:
  - Nothing counts, tracks or keeps score. PROGRESS = False drops the engine's scroll bar. The location line keeps the
    part's name but not "chapter k of n" (BOOKS.md forbids a chapter-position counter; hidden here, see the note at
    .loc). The contents are a plain list with no numbers and no visited marks. The share prompt at the end of a chapter
    is hidden: "share this page" is one of the retention hooks the book's own audit flags (book.json remake.flags).
    The catalogue seal's idle glow is switched off. The engine's JS stores nothing (no localStorage, sessionStorage
    or cookies; Just the steps and Discreet mode live in memory and reset on reload).
  - Every chapter has a bottom. The signature move is a stopping cue, the thing the feeds removed: where the chapter's
    text ends, a closed ring (the v4 refresh mark with its arrow taken off: the loop, closed) sits between two
    hairlines before the sources and the next page. No words, no prompt to continue.
  - The v4 look carried forward: Fraunces for display (titles, headings, the reader's question, the short answer, the
    scene, pull lines) and Public Sans for reading and controls; the v4 night palette (blue-black, cold signal blue,
    brass, wax) when the device is dark, the v4 paper palette (warm paper, ink blue) when it is light. In the dark the
    title sits under the v4 signal glow, still: v4's orbiting ring is gone (an animation that pulls the eye).
  - One reveal, and a quiet one: headings and blocks rise 10px and from half to full opacity as they scroll in, done in
    CSS with a scroll timeline (no JS, so nothing can be left hidden if a script fails), only where the browser supports
    it and only without prefers-reduced-motion. Browsers without scroll timelines show everything at rest.
  - Thirteen part accents, cool-led around the v4 signal blue with brass and clay for warmth, all at moderate
    saturation and each at least 5:1 on every paper of its mode (design/loop-v1/check-contrast.py). They mark the title
    rule, the location line, links and labels; a part is never told by colour alone (its name is always beside it).
  - Safety is the v4 wax red, used only for Leave, the call-now list on the safety page and the cover's safety line.
    Warnings (which in this book also flag contested research) are set in plain ink, not alarm red.
Fonts: the v4 files (Google's Fraunces and Public Sans variable subsets, latin and latin-ext, taken out of v4's own
index.html) plus Public Sans Italic from tools/fonts/public-sans (TTF: no woff2 encoder on this machine; see report).
"""

BOOK = {
    "slug": "loop", "title": "The Loop", "version": "v5",
    "published": "2026-08-05",          # the earliest dated release in sites.json (v2); v1's date was never recorded
    "description": ("A free book on how feeds, apps and ads are built to hold your attention: dark patterns, "
                    "data brokers, AI chatbots, kids online, and what you can change."),
    "genre": ["Technology", "Psychology", "Media studies"],
    "about": ["Algorithmic manipulation", "Dark patterns", "Attention economy", "Recommendation algorithms",
              "Persuasive technology", "Surveillance advertising", "Data brokers", "Kids and teens online"],
    "keywords": ["how algorithms manipulate you", "dark patterns", "why can't I stop scrolling", "attention economy",
                 "how does the algorithm work", "data brokers", "free book"],
    "notice_short": ("This is general information, not legal advice. Laws differ by state and by country. "
                     "If you or someone else is in danger right now, call 911."),
}

# Paper and ink, carried from v4 (library/loop/index.html: the night palette and html.paper). Light is the v4 paper
# with a panel a step darker for bands and the bar; dark is the v4 night palette unchanged. "brass" draws the try rule,
# "brassink" is brass that can be read as text; "warm" is the one safety ink (v4 wax), "leave" the Leave button's fill.
LIGHT = {"bg": "#f5f1e8", "panel": "#ece6d9", "card": "#fdfaf3", "fg": "#1f1d19", "fg2": "#5e584e", "line": "#dad1c0",
         "brass": "#8c6a32", "brassink": "#795a25", "warm": "#8a2432", "leave": "#8a2432"}
DARK = {"bg": "#0e1116", "panel": "#161b22", "card": "#1a2029", "fg": "#e4e8ed", "fg2": "#8c95a2", "line": "#252d38",
        "brass": "#c29a52", "brassink": "#c29a52", "warm": "#e8838e", "leave": "#b04250"}
LEAVE_HOVER = "#7c2633"
# The still signal glow behind the title (v4 hero::after): the start ink at this strength over the page. The contrast
# check tests every ink on the glow's brightest point too.
GLOW = {"light": ("#2c5f91", 0.06), "dark": ("#7fb2e8", 0.10)}

# Part accents: [light-paper ink, dark-paper ink]. Start is the v4 signal blue exactly; the rest were fitted to >= 5:1
# on all three papers of their mode at moderate saturation. Closest pairs (CIE76 delta-E): light, indigo i and violet iv
# about 18; dark, i and iv about 13. Neighbouring parts sit >= 16 apart, the two greys (xi cool, back warm) about 21.
ACC = {
    "start": ("#2c5f91", "#7fb2e8"),    # signal blue (v4): the frame
    "i": ("#5057b1", "#8d92d4"),        # indigo: the machine that has no motive
    "ii": ("#1f6b68", "#3fa6a2"),       # teal: the mechanics
    "iii": ("#7e5a24", "#c08e42"),      # brass: the economy
    "iv": ("#755095", "#ab8bc7"),       # violet: the machine in other rooms
    "v": ("#97416f", "#c97fa7"),        # plum: what it does to belief
    "vi": ("#1f6883", "#3da2c7"),       # cyan: the new loop, AI chatbots and feeds
    "vii": ("#934d38", "#ca8772"),      # clay: what it does to you
    "viii": ("#2e6c43", "#49aa69"),     # green: kids and teens
    "ix": ("#526827", "#83a245"),       # moss: the counter
    "x": ("#8e448e", "#c57fc5"),        # orchid: your data, back
    "xi": ("#5b616b", "#9298a3"),       # cool grey: the ledger (no colour of its own)
    "back": ("#6f5e4a", "#aa947a"),     # warm grey: the back of the book
}

SAFETY = "if-its-happening-right-now"
CRISIS = {SAFETY}                                                       # no byline or share line
HEAVY = {c["slug"] for c in PLAN["chapters"] if c.get("heavy")}
# Tap-to-call wherever a chapter gives a crisis number: the safety page, the heavy chapters, and any chapter whose
# source names a helpline (read from content/loop-v2 at build time, so a rewritten chapter is picked up by itself).
_NUM = re.compile(r"1-8(?:00|33|44|55|66|77|88)-\d{3}-\d{4}|\b(?:call|text|dial)(?: or (?:call|text))? (?:911|988)\b", re.I)
TEL_PAGES = {SAFETY, "where-are-you-right-now", "how-to-use-this-book"} | HEAVY | {
    s for s, ch in SH.parse(SRC).items() if _NUM.search(ch["body"])}
# Notes for the engine (see the report): shell.telify links 1-8xx numbers written with a leading 1 only, so
# "844-878-2274", "1-800-GAMBLER" and "678-678" stay plain text in chapters; the safety page's call list links by hand.

_LATIN = ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, "
          "U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD")
_LATIN_EXT = ("U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, "
              "U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF")


def _face(fam, style, weight, file, rng=None, fmt="woff2"):
    r = f";unicode-range:{rng}" if rng else ""
    return (f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{weight};font-display:swap;"
            f"src:url({BASE}/f/{file}) format('{fmt}'){r}}}")


# The weight ranges are the ones v4 declared for these same files (Google's variable subsets as requested by v4).
FONTS = "".join([
    _face("Fraunces", "normal", "400 700", "fraunces-normal-latin.woff2", _LATIN),
    _face("Fraunces", "normal", "400 700", "fraunces-normal-latin-ext.woff2", _LATIN_EXT),
    _face("Fraunces", "italic", "400 500", "fraunces-italic-latin.woff2", _LATIN),
    _face("Fraunces", "italic", "400 500", "fraunces-italic-latin-ext.woff2", _LATIN_EXT),
    _face("Public Sans", "normal", "400 700", "public-sans-normal-latin.woff2", _LATIN),
    _face("Public Sans", "normal", "400 700", "public-sans-normal-latin-ext.woff2", _LATIN_EXT),
    _face("Public Sans", "italic", "400 700", "public-sans-italic.ttf", None, "truetype"),
])


def _vars(p):
    return ";".join(f"--{k}:{v}" for k, v in p.items())


def _rgba(hexcol, a):
    h = hexcol.lstrip("#")
    return f"rgba({int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)},{a})"


_ACC_VARS = (":root{" + ";".join(f"--a-{k}:{v[0]}" for k, v in ACC.items()) + "}"
             "@media (prefers-color-scheme:dark){:root{" + ";".join(f"--a-{k}:{v[1]}" for k, v in ACC.items()) + "}}")

# The bar's mark: the v4 refresh mark (library/loop/index.html, LOGO), drawn as a mask so it takes the part's ink.
_MARK = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 44 44' fill='none' stroke='black' stroke-width='2.6' "
         "stroke-linecap='round' stroke-linejoin='round'><path d='M35 22a13 13 0 11-4.2-9.6'/><path d='M31.5 3.5V13h-9.4'/>"
         "<circle cx='22' cy='22' r='3.4' fill='black' stroke='none'/></svg>")
from urllib.parse import quote as _quote  # noqa: E402
_MARK_URL = 'url("data:image/svg+xml,' + _quote(_MARK, safe="") + '")'
MASK_MARK = f"-webkit-mask:{_MARK_URL} center/contain no-repeat;mask:{_MARK_URL} center/contain no-repeat;"

# Plain braces below; the computed values are dropped in by name at the end.
CSS = """
:root{color-scheme:light dark;%LIGHT%;--acc:#2c5f91;--col:36rem;--glow:%GLOW_L%;
--disp:'Fraunces','Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif;
--body:'Public Sans',system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;--sans:var(--body);
--ease-out:cubic-bezier(.23,1,.32,1);--night:var(--bg);--r:8px;--serif:var(--disp)}
@media (prefers-color-scheme:dark){:root{%DARK%;--glow:%GLOW_D%}}
%ACC_VARS%
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.125rem/1.7 var(--body);overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:var(--acc);text-underline-offset:.18em;text-decoration-thickness:1px}a:hover{text-decoration-thickness:2px}
a:visited{color:var(--acc)}
:focus-visible{outline:2px solid var(--acc);outline-offset:3px;border-radius:4px}
.skip{position:absolute;left:-999px;top:0;background:var(--bg);color:var(--fg);padding:12px 16px;z-index:10000}.skip:focus{left:8px;top:8px}
b,strong{font-weight:650}
/* the bar: the v4 refresh mark and the title in Fraunces, Search and Help as quiet pills, Leave in wax */
.bar{position:sticky;top:0;z-index:9000;display:flex;align-items:center;gap:8px;padding:8px 76px 8px 12px;min-height:64px;
padding-top:calc(8px + env(safe-area-inset-top,0px));background:var(--panel);border-bottom:1px solid var(--line)}
.bar .home{display:inline-flex;align-items:center;gap:10px;font:600 1.1875rem/1 var(--disp);color:var(--fg);text-decoration:none;margin-right:auto;padding:12px 4px;white-space:nowrap}
.bar .home::before{content:"";flex:none;width:24px;height:24px;background:var(--acc);%MASK_MARK%}
.bar a.b,.bar button{display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:0 14px;border-radius:999px;
border:1px solid var(--line);background:transparent;color:var(--fg);font:600 .9375rem/1 var(--body);text-decoration:none;cursor:pointer}
.bar a.b:hover{border-color:var(--acc);color:var(--acc)}
.bar .leave,.rail .leave,.dock .leave{background:var(--leave)!important;border:1px solid var(--leave)!important;color:#fff!important}
.bar .leave{min-width:84px}.bar .leave:hover,.rail .leave:hover,.dock .leave:hover{background:%LEAVE_HOVER%!important;border-color:%LEAVE_HOVER%!important}
.nf-seal{top:10px!important;bottom:auto!important;right:10px!important;width:46px!important;height:46px!important;font-size:15px!important;animation:none!important}
.nf-veil{background:var(--bg)!important}   /* the catalogue's page-change veil takes this book's paper, so a light page never flashes dark */
/* the title: no band and no picture. The part's name in its ink, the title in Fraunces, the reader's question in
   Fraunces italic, a rule in the part's ink. In the dark it sits under the v4 signal glow, which does not move. */
.sky{padding:40px 16px 0;background:radial-gradient(ellipse 680px 300px at 50% 0%,var(--glow),transparent 70%) no-repeat}
.sky .in,.wrap{max-width:var(--col);margin:0 auto;position:relative}
.sky .in{padding-bottom:24px;border-bottom:2px solid var(--acc)}
/* The location line names the part and drops "chapter k of n": BOOKS.md forbids a chapter-position counter in this
   book. The engine writes the count as bare text after the link, so it is set at zero size here (the link keeps its
   size). Screen readers still hear it; the engine needs a skin switch to leave it out (see the report). */
.loc{font-size:0;line-height:1.45;margin:0 0 16px}
.loc a{font:650 .8125rem/1.45 var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--acc);text-decoration:none;display:inline-block;padding:12px 0;margin:-12px 0}
.loc a:hover{text-decoration:underline}
h1{font:600 clamp(2.25rem,1.6rem + 3vw,3.25rem)/1.08 var(--disp);letter-spacing:-.015em;margin:0 0 16px;color:var(--fg);text-wrap:balance}
.q{font:italic 400 1.25rem/1.5 var(--disp);color:var(--fg2);margin:0}
main{padding:0 16px 64px}
/* the short answer: Fraunces, between the title rule and a hairline */
.short{max-width:var(--col);margin:32px auto 16px;padding:0 0 24px;border-bottom:1px solid var(--line)}
.short .lab{font:650 .8125rem/1.4 var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--acc);margin:0 0 8px}
.short p{margin:0;font:400 1.25rem/1.55 var(--disp)}
.notice{max-width:var(--col);margin:0 auto 32px;font-size:.9375rem;line-height:1.5;color:var(--fg2)}
article{max-width:var(--col);margin:0 auto}
article h2{font:600 1.625rem/1.2 var(--disp);letter-spacing:-.01em;margin:2.2em 0 .55em;color:var(--fg);text-wrap:balance;scroll-margin-top:80px}
article h3{font:600 1.25rem/1.3 var(--disp);margin:1.8em 0 .4em}
article p{margin:0 0 1.15em}
article ul,article ol{padding-left:1.3em;margin:0 0 1.2em}article li{margin:.4em 0}article li::marker{color:var(--fg2)}
ul.checks{list-style:none;padding:0}ul.checks li{margin:0;border-bottom:1px solid var(--line)}
ul.checks input:checked{background:var(--acc) %ICO_CHECK_LIGHT% center/16px no-repeat!important}
@media (prefers-color-scheme:dark){ul.checks input:checked{background:var(--acc) %ICO_CHECK_DARK% center/16px no-repeat!important}}
blockquote{margin:1.6em 0;padding:0}
blockquote.pull,article .blk-pull{border-left:2px solid var(--acc);padding:2px 0 2px 20px;font:500 1.3125rem/1.45 var(--disp);color:var(--fg)}
blockquote.pull p,article .blk-pull p{margin:0 0 .5em}blockquote.pull p:last-child,article .blk-pull p:last-child{margin:0}
blockquote.say{border-left:1px solid var(--fg);padding:2px 0 2px 20px}
blockquote.say p{margin:.3em 0}blockquote.say strong{color:var(--acc);font-size:.9375rem}
.tbl{overflow-x:auto;margin:1.4em 0;border-top:1px solid var(--fg)}
table{border-collapse:collapse;width:100%;font-size:1rem;line-height:1.45}th,td{text-align:left;vertical-align:top;padding:10px 8px;border-bottom:1px solid var(--line)}
th{font-weight:650;font-size:.875rem;color:var(--fg2)}
/* the stopping cue: the chapter's text ends here, and the page says so. The v4 refresh mark without its arrow */
main>article::after{content:"";display:block;height:28px;margin:64px 0 8px;
background:radial-gradient(circle at 50% 50%,var(--acc) 0 3px,transparent 3.6px 9.4px,var(--acc) 10px 12px,transparent 12.6px),
linear-gradient(var(--line),var(--line)) left 50%/calc(50% - 28px) 1px no-repeat,linear-gradient(var(--line),var(--line)) right 50%/calc(50% - 28px) 1px no-repeat}
details.sources{max-width:var(--col);margin:24px auto 0;border-top:1px solid var(--fg);padding-top:8px;font-size:1rem}
details.sources summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:650;color:var(--fg2);list-style:none}
details.sources summary::-webkit-details-marker{display:none}
details.sources summary::before{content:"\\25b8";display:inline-block;margin-right:10px;transition:transform .2s var(--ease-out)}details.sources[open] summary::before{transform:rotate(90deg)}
details.sources ul{color:var(--fg2);padding-left:1.2em}details.sources li{margin:.4em 0;overflow-wrap:anywhere}
.next{max-width:var(--col);margin:48px auto 0}
.next h2{font:650 .8125rem/1.3 var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--fg2);margin:0 0 8px}
.next ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.next a{display:block;padding:14px 0;text-decoration:none;color:var(--fg);border-bottom:1px solid var(--line);font:600 1.125rem/1.35 var(--disp)}
.next a small{display:block;font:650 .8125rem/1.4 var(--body);color:var(--acc);margin-bottom:2px}
.next a:hover{color:var(--acc)}
.end{max-width:var(--col)!important}
.share{display:none!important}   /* "share this page" is a hook the book's own audit flags (LO5); Who made this stays */
.byline{max-width:var(--col);margin:32px auto 8px;font-size:.9375rem;color:var(--fg2)}
footer{border-top:1px solid var(--line);padding:32px 16px 96px;font-size:.9375rem;line-height:1.6;color:var(--fg2);background:var(--bg)}
footer .wrap p{margin:0 0 12px}footer nav{display:flex;flex-wrap:wrap;gap:0 20px}footer nav a{display:inline-flex;min-height:44px;align-items:center}
@media (max-width:420px){body{font-size:1.0625rem}.bar .home{font-size:1.0625rem}.bar .home::before{width:20px;height:20px}.bar a.b{padding:0 10px}}
@media (max-width:360px){.bar .home::before{display:none}}
a,.bar a.b,.bar button,.where a,.next a,.find button,.dv-copy{transition:color .2s ease,background-color .2s ease,border-color .2s ease}
/* the call-now list on the safety page: the book's one warm note, large and calm */
.callnow{list-style:none;max-width:var(--col);margin:24px auto 8px;padding:0;display:grid;grid-template-columns:1fr;gap:8px}
@media (min-width:560px){.callnow{grid-template-columns:1fr 1fr}}
.callnow a{display:flex;flex-direction:column;justify-content:center;gap:2px;min-height:72px;padding:12px 16px;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--warm);
border-radius:var(--r);color:var(--fg);text-decoration:none;font-size:.9375rem;line-height:1.35}
.callnow b{font:600 1.5rem/1.15 var(--disp);color:var(--warm)}
.callnow a:hover{border-color:var(--warm)}
body:has(.callnow){--acc:var(--warm)}
a.tel{white-space:nowrap;font-weight:650;display:inline-block;padding:8px 2px;margin:-8px 0}
""" + SH.SHELL_CSS + """
/* shell chrome on this book's paper (the shell's defaults assume a dark page) */
.by{color:var(--fg2)!important;font-size:.9375rem;margin:16px 0 0}.by a{color:var(--fg)!important}
.sky:has(.hrow){padding-bottom:0}
.mode{background:transparent!important;border:1px solid var(--line)!important}
.mode button,.disc{color:var(--fg)!important;font-weight:600}
.mode button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.disc{background:transparent!important;border:1px solid var(--line)!important}
.disc[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.otp{background:var(--card)!important;border:1px solid var(--line)!important;border-radius:var(--r)!important}
.otp summary{color:var(--fg)!important}.otp a{color:var(--fg2)!important;border-top-color:var(--line)!important}.otp a:hover{color:var(--fg)!important}
.rail{background:var(--panel)!important;border:1px solid var(--line)!important;border-radius:var(--r)!important}
.rail .r-loc{font-size:0!important}                  /* the part, without "chapter k of n" (see .loc) */
.rail .r-loc a{font:650 .75rem/1.4 var(--body)!important;letter-spacing:.08em;text-transform:uppercase;color:var(--acc)!important}
.rail .r-t{font:600 1.125rem/1.25 var(--disp)!important;color:var(--fg)!important}
.rail ol a{color:var(--fg2)!important}.rail ol a:hover{color:var(--fg)!important}
.rail .leave{box-shadow:0 -12px 12px var(--panel)!important;border-radius:var(--r)!important}
@media (min-width:1100px){.rail{right:calc(50% + var(--col) / 2 + 32px)!important;width:min(240px,calc(50vw - var(--col) / 2 - 48px))!important}}
.dock{background:var(--panel)!important;border-top:1px solid var(--line)!important}
.dock a,.dock button:not(.leave){background:transparent!important;color:var(--fg)!important;border:1px solid var(--line)!important;border-radius:999px!important}
.dock button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important;border-color:var(--fg)!important}
.dock .leave{border-radius:999px!important}
footer .disc{color:var(--fg2)!important}
/* contents and the one-page book: the engine writes a white heading inline for a dark page */
.wrap h2[style],section>h2[style]{font:600 1.625rem/1.2 var(--disp)!important;color:var(--fg)!important}
/* ---------------------------------------------------------------- blocks */
article .blk{margin:2.5rem 0;position:relative}
article .blk h2{font:600 1.25rem/1.3 var(--disp);color:var(--fg);margin:0 0 .5em;scroll-margin-top:80px}
article .blk>:last-child{margin-bottom:0}
.blk-scene::before,.blk-sort::before,.blk-try::before,.blk-sheet::before,.blk-decoder::before,.blk-warn::before,.blk-ask::before,.blk-compare::before{
display:block;font:650 .8125rem/1.4 var(--body);letter-spacing:.08em;text-transform:uppercase;margin:0 0 10px}
/* the two-minute version: a card with the part's ink down its edge; its own heading is the label */
article .blk-summary{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--acc);border-radius:var(--r);padding:16px 20px 18px;margin-top:0}
article .blk-summary h2{font:650 .8125rem/1.4 var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--acc);margin:0 0 6px}
article .blk-summary ul{margin:0;padding-left:1.1em}article .blk-summary li{margin:.5em 0}
article .blk-summary li:last-child{font-weight:600}
/* the scene: a story, so it is set in the book face, hanging off a thin rule. Its first line
   ("Invented person. Real mechanics.") is the label */
article .blk-scene{border-left:1px solid var(--fg2);padding:2px 0 2px 20px;font:400 1.1875rem/1.65 var(--disp)}
article .blk-scene>p:first-child{font:650 .8125rem/1.4 var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--fg2);margin:0 0 12px}
article .blk-scene>p:first-child em{font-style:normal}
/* the decoder: what an app or a scammer says, what it is doing, what you can do. Three ruled fields on a card */
article .blk-decoder{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:14px 20px 8px}
.blk-decoder::before{content:"Decoder";color:var(--acc)}
.dv-p{display:flex;flex-direction:column}
article .dv{margin:0;max-width:none;padding:12px 0;border-top:1px solid var(--line)}
.dv-l,.dv-t{display:block}
.dv-l{font:650 .8125rem/1.4 var(--body);color:var(--fg2);margin:0 0 4px}
.dv-say .dv-t{font:italic 400 1.125rem/1.55 var(--disp)}
article .dv-reply{border-left:2px solid var(--acc);padding-left:16px;margin-top:4px}.dv-reply .dv-l{color:var(--acc)}
/* The engine marks a field as "say" only when its label reads "They say"; this book's label is "It says", which the
   engine files as a reply (with Copy). The first field is always the app's words, so it is styled as one here. */
article .dv-p>.dv-reply:first-child{border-left:0;padding-left:0;margin-top:0}
article .dv-p>.dv-reply:first-child .dv-l{color:var(--fg2)}
article .dv-p>.dv-reply:first-child .dv-t{font:italic 400 1.125rem/1.55 var(--disp)}
article .dv-p>.dv:first-child .dv-copy{display:none!important}
article .dv-p>.dv:first-child{border-top:0}
.dv-h{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 4px}.dv-h .dv-l{margin:0}
.dv-copy{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;min-width:44px;cursor:pointer;font:600 .9375rem/1 var(--body);
flex:none;padding:0 14px;border-radius:999px;border:1px solid var(--acc);background:transparent;color:var(--acc)}
.dv-copy::before{content:"";width:16px;height:16px;background:currentColor;%MASK_COPY%}
.dv-copy:hover{background:var(--acc);color:var(--bg)}
/* recall: a plain ruled list; each answer stays behind a tap. No numbers, no score, no count */
article .blk-sort{border-top:1px solid var(--fg);padding-top:10px}
.blk-sort::before{content:"Tap a question to see the answer";color:var(--fg2)}
ul.sort{list-style:none;margin:0;padding:0}
ul.sort li{border-bottom:1px solid var(--line);margin:0}
ul.sort summary{cursor:pointer;list-style:none;display:flex;gap:14px;align-items:flex-start;min-height:48px;padding:12px 0;font-weight:600}
ul.sort summary::-webkit-details-marker{display:none}
ul.sort summary::before{content:"";flex:none;width:12px;height:12px;margin-top:.45em;border:2px solid var(--acc);border-radius:50%}
ul.sort summary::after{content:"Show";margin-left:auto;flex:none;font-size:.875rem;font-weight:600;color:var(--fg2);padding-top:.15em}
ul.sort details[open] summary::after{content:"Hide"}
ul.sort details p{margin:0 0 14px 26px;padding:0 0 0 14px;border-left:2px solid var(--acc)}
/* try this: one small step, a card under a brass rule (v4's try label was brass) */
article .blk-try{background:var(--card);border:1px solid var(--line);border-top:3px solid var(--brass);border-radius:var(--r);padding:14px 20px 16px}
.blk-try::before{content:"Try this: " attr(data-arg);color:var(--brassink);text-transform:none;letter-spacing:0;font-size:.9375rem}
.blk-try:not([data-arg])::before{content:"Try this"}
/* warn: said plainly, in ink. In this book it also marks contested research, so no alarm colour */
article .blk-warn{border-left:3px solid var(--fg);padding:2px 0 2px 18px}
.blk-warn::before{content:attr(data-arg);color:var(--fg);text-transform:none;letter-spacing:0;font-size:.9375rem}
.blk-warn:not([data-arg])::before{content:"Worth knowing first"}
/* ask: one question to put to yourself */
article .blk-ask{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:14px 0}
.blk-ask::before{content:"Ask yourself";color:var(--acc)}
article .blk-ask p{font:italic 400 1.25rem/1.5 var(--disp);margin:0}
/* compare: a table with its own caption */
.blk-compare::before{content:attr(data-arg);color:var(--fg2)}
.blk-compare:not([data-arg])::before{content:none}
article .blk-compare .tbl{margin:0}
/* aside: a quieter note in the margin of the argument */
article .blk-aside{border-left:1px solid var(--line);padding:2px 0 2px 18px;font-size:1rem;color:var(--fg2)}
/* bridge: a door to another book in the library */
article .blk-bridge{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:14px 0 14px 34px}
.blk-bridge::before{content:"";position:absolute;left:0;top:19px;width:20px;height:20px;background:var(--acc);%MASK_ARROW%}
article .blk-bridge a{font-weight:650}
/* sheet: cut out along the dashes; prints on a page of its own */
article .blk-sheet{border:1.5px dashed var(--fg2);border-radius:4px;background:var(--card);padding:16px 20px 14px}
.blk-sheet::before{content:"To print";color:var(--fg2)}
article .blk-sheet h2{font-size:1.1875rem;margin:1em 0 .3em}article .blk-sheet h2:first-of-type{margin-top:.2em}
article .blk-sheet li{line-height:1.9}
/* the one reveal: headings and blocks rise 10px and come from half to full opacity as they scroll in. CSS scroll
   timeline only: no script can leave text hidden, browsers without it show everything at rest, reduced motion skips it */
@media (prefers-reduced-motion:no-preference){@supports (animation-timeline:view()){
main>article>h2,main>article>.blk,main>article>blockquote{animation:loop-rise linear both;animation-timeline:view();animation-range:entry 0% entry 60%}
@keyframes loop-rise{from{opacity:.5;transform:translateY(10px)}to{opacity:1;transform:none}}}}
/* Just the steps: the short answer, the two-minute version, the step, the decoder, warnings, sheets, lists, tables, safety links */
.steps article>:not(.blk-summary):not(.blk-try):not(.blk-decoder):not(.blk-warn):not(.blk-sheet):not(ul):not(ol):not(.tbl):not(h2:has(+ul,+ol,+.tbl)):not(p:has(a.tel,a[href$="/if-its-happening-right-now"])),
.steps details.sources{display:none}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
@media print{@page{margin:16mm}html{background:#fff;color-scheme:light}body{background:#fff;color:#000;font-size:11.5pt;line-height:1.55}
:root,body{--fg:#000!important;--fg2:#333!important;--line:#999!important;--acc:#000!important;--warm:#000!important;--brass:#000!important;--brassink:#000!important;
--bg:#fff!important;--card:#fff!important;--panel:#fff!important;--glow:transparent!important}
*{animation:none!important}
.bar,.nf-seal,#nf-chrome,.next,footer nav,.skip,.prog,.rail,.dock,.tools,.otp,.share,.dv-copy,footer .disc,.hrow,.end{display:none!important}
.sky{padding:0;background:none}.sky .in{border-color:#000}a{color:#000}article a[href^="http"]::after{content:" (" attr(href) ")";font-size:.85em}
main>article::after{display:none}
article .blk-sheet{border-color:#000;break-before:page;break-after:page}article .blk{break-inside:avoid}
ul.sort details>*{display:block!important}ul.sort summary::after{display:none}
.callnow a{border-color:#000}h1,h2,h3{break-after:avoid}}
"""

COVER_CSS = """
.cover{display:grid;grid-template-columns:1fr;gap:24px;align-items:end;max-width:var(--col);margin:0 auto;padding:0 0 28px;border-bottom:2px solid var(--acc)}
@media (min-width:600px){.cover{grid-template-columns:168px 1fr}}
.cover img{width:144px;height:auto;border-radius:4px;display:block;box-shadow:0 12px 32px rgba(0,0,0,.28),0 2px 6px rgba(0,0,0,.18)}
@media (min-width:600px){.cover img{width:168px}}
.cover h1{margin:0 0 6px;font-size:clamp(2.75rem,2rem + 3.6vw,4rem)}
.cover .sub{font:italic 400 1.375rem/1.35 var(--disp);color:var(--fg);margin:0 0 16px}
.cover .q{font:400 1.0625rem/1.6 var(--body);color:var(--fg);margin:0 0 10px}
.cover .stance{font-size:.9375rem;line-height:1.55;color:var(--fg2);margin:0}
.safe{max-width:var(--col);margin:32px auto 48px;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--warm);border-radius:var(--r);
padding:14px 18px;font-size:1.0625rem;line-height:1.6}
.safe p{margin:0 0 10px}.safe p:last-child{margin:0;color:var(--fg2);font-size:.9375rem}
.safe a{color:var(--warm);font-weight:650}
.sec{max-width:var(--col);margin:0 auto 56px}
.sec>h2{font:600 1.625rem/1.2 var(--disp);letter-spacing:-.01em;color:var(--fg);margin:0 0 8px}
.sec>p.lede,.lede{color:var(--fg2);margin:0 0 16px}
.where{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.where a{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:52px;padding:12px 0;border-bottom:1px solid var(--line);color:var(--fg);
text-decoration:none;font:600 1.1875rem/1.3 var(--disp)}
.where a::after{content:"";flex:none;width:18px;height:18px;background:var(--acc);%MASK_ARROW%}
.where a:hover{color:var(--acc)}
form.find{display:flex;gap:8px}form.find input{flex:1;min-width:0;min-height:48px;padding:0 16px;border-radius:999px;border:1px solid var(--fg2);background:var(--card);color:var(--fg);font:1.0625rem var(--body)}
form.find input::placeholder{color:var(--fg2);opacity:1}
form.find button{min-height:48px;padding:0 20px;border-radius:999px;border:1px solid var(--fg);background:var(--fg);color:var(--bg);font:600 1rem var(--body);cursor:pointer}
/* the contents: a plain list. Part labels in the part's ink, chapter titles in Fraunces, the reader's question under
   each. No numbers, no counts, no visited marks */
.path{list-style:none;margin:0;padding:0}
.path>li{margin:0 0 40px}
.path h3{font:600 1.375rem/1.25 var(--disp);letter-spacing:-.01em;margin:0;color:var(--fg);padding-bottom:10px;border-bottom:2px solid var(--pa)}
.path h3 small{display:block;font:650 .8125rem/1.4 var(--body);letter-spacing:.1em;color:var(--pa);margin:0 0 4px}
.path ol{list-style:none;margin:0;padding:0}.path ol li{border-bottom:1px solid var(--line)}
.path ol a{display:block;padding:13px 0;text-decoration:none;color:var(--fg)}
.path ol a b{display:block;font:600 1.125rem/1.35 var(--disp)}
.path ol a span{display:block;color:var(--fg2);font-size:.9375rem;line-height:1.45;margin-top:2px}
.path ol a:hover b{color:var(--pa);text-decoration:underline;text-underline-offset:.18em}
#part-back>h3>small{display:none}                   /* the back of the book is not a numbered part */
.results{list-style:none;padding:0;margin:20px 0 0}.results li{border-top:1px solid var(--line)}.results a{display:block;padding:14px 0;text-decoration:none;color:var(--fg);font:600 1.125rem/1.35 var(--disp)}
.results a span{display:block;color:var(--fg2);font:400 .9375rem/1.45 var(--body)}
.updates p{margin:0 0 12px}
@media print{.cover img{box-shadow:none}.safe{border-color:#000}}
"""

CSS = (CSS + COVER_CSS).replace("%LIGHT%", _vars(LIGHT)).replace("%DARK%", _vars(DARK)).replace("%ACC_VARS%", _ACC_VARS) \
    .replace("%LEAVE_HOVER%", LEAVE_HOVER) \
    .replace("%GLOW_L%", _rgba(*GLOW["light"])).replace("%GLOW_D%", _rgba(*GLOW["dark"])) \
    .replace("%ICO_CHECK_LIGHT%", ico("check", "#ffffff")).replace("%ICO_CHECK_DARK%", ico("check", DARK["bg"])) \
    .replace("%MASK_COPY%", mask("copy")).replace("%MASK_ARROW%", mask("arrow")).replace("%MASK_MARK%", MASK_MARK)


# ---------------------------------------------------------------- hooks the engine calls (scripts/book/build_book.py)
PROGRESS = False          # LO5: no scroll progress bar (the engine drops div.prog)
POSITION = False          # LO5: no "chapter k of n" position counter (the engine drops it from the location line)
OG_ALT = "The Loop by Shae Stovell: the machine that learns you. A free book on how apps and feeds hold attention"
HELP_SLUG = SAFETY
ABOUT_SLUG = "how-to-use-this-book"
ABOUT_LABEL = "How to use this book"
PRELOAD = ["fraunces-normal-latin", "public-sans-normal-latin"]
TERMS_SLUG, TERMS_NAME = "terms-and-who-coined-them", "Attention, algorithm and dark-pattern terms"
PARTS_HEADING = ("the-parts", "The parts")
CONTENTS_DESC = ("Every chapter of The Loop, a free book on how feeds, apps and ad systems are built to hold "
                 "attention, by part.")


def part_vars(part):
    """(theme colour, :root properties): the paper never changes; the part's ink sets --acc."""
    light, dark = ACC.get(part, ACC["start"])
    return LIGHT["bg"], (f":root{{--acc:{light}}}"
                         f"@media (prefers-color-scheme:dark){{:root{{--acc:{dark}}}}}")


def part_accent(pid):
    """Used inline in the contents list (style="--pa:..."): a variable, so the dark paper gets its own ink."""
    return f"var(--a-{pid})"


# VERIFY BEFORE FREEZE: every number and service name below is to be checked on the service's own site
# (988lifeline.org, crisistextline.org, missingkids.org / report.cybertip.org) and must match the chapters' wording
# (content/loop-v2/book.json remake.repeat_ok) and the other library books' wording for 911 and 988.
CALLS = [("tel:911", "911", "If you or someone else is in danger right now"),
         ("tel:988", "988", "Call or text the 988 Suicide & Crisis Lifeline if you’re thinking about not being here"),
         ("sms:741741?body=HOME", "Text HOME to 741741", "Crisis Text Line, if texting is easier than talking"),
         ("tel:18008435678", "1-800-843-5678", "NCMEC CyberTipline: report a child being exploited online, or a threat to share an image of someone under 18")]


def callnow(slug):
    if slug != SAFETY:
        return ""
    return ('<ul class="callnow" aria-label="Call or text now">'
            + "".join(f'<li><a href="{h}"><b>{n}</b><span>{html.escape(w)}</span></a></li>' for h, n, w in CALLS) + "</ul>")


def index_html():
    body_parts = [p["id"] for p in PLAN["parts"] if p["id"] not in ("start", "back", "tools")]
    words = {9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen"}
    nparts = words.get(len(body_parts), str(len(body_parts)))
    graph = [dict(S.book_node(BOOK, [CH[s] for s in ORDER]), **{"mainEntityOfPage": URL}),
             {"@type": "WebPage", "@id": URL, "url": URL, "name": "The Loop: A Free Book on How Apps and Algorithms Hold Your Attention",
              "description": BOOK["description"], "inLanguage": "en", "about": {"@id": URL + "#book"},
              "dateModified": S.TODAY, "isAccessibleForFree": True, "license": S.LICENSE_URL}, S.PERSON, S.ORG]
    start_list = "".join(f'<li><a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a></li>' for s in PARTS["start"]["chapters"])
    # VERIFY BEFORE FREEZE: same wording as book.json remake.repeat_ok and the safety page.
    safe = ('<p>If you or someone else is in danger right now, call <a class="tel" href="tel:911">911</a>. '
            'If you’re thinking about not being here, call or text <a class="tel" href="tel:988">988</a>. '
            'If someone is threatening to share an image of you, or money is leaving your account right now, go to '
            f'<a href="{BASE}/{SAFETY}">If it’s happening right now</a>.</p>'
            '<p>The <b>Leave</b> button at the top clears this page, and so does pressing Escape twice.</p>')
    # LO9: what the book stores and what the site counts, said plainly. The owner reads this wording at review; it
    # must match how-to-use-this-book once that chapter is written.
    body = (f'<div class="sky"><div class="cover">'
            f'<img src="{BASE}/cover.webp" width="720" height="1073" alt="The Loop by Shae Stovell, book cover" fetchpriority="high">'
            '<div><h1>The Loop</h1><p class="sub">The machine that learns you</p>'
            '<p class="q">How feeds, apps and ad systems are built to hold your attention, what that does to you, '
            'and what you can change. Explained by how the machine works, not by how scary it is.</p>'
            '<p class="stance">This book uses none of the tools it describes: no streaks, no progress bar, no badges, '
            'no saved place, nothing stored on your device.</p></div></div></div>\n<main id="text">'
            f'<div class="safe" role="note" aria-label="If it’s urgent">{safe}</div>'
            f'<section class="sec" aria-labelledby="st-h"><h2 id="st-h">Start here</h2>'
            '<p class="lede">No account and nothing to sign up for. The site counts visits anonymously; the book keeps no '
            'record of what you read.</p>'
            f'<ul class="where">{start_list}</ul></section>'
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="skip" for="q">Search the book</label>'
            '<input id="q" name="q" type="search" placeholder="why can’t I stop scrolling" autocomplete="off"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            f'<p class="lede">{nparts.capitalize()} parts, then the back of the book. Every chapter stands alone, with its sources.</p>'
            f'{contents_list()}</section>'
            '<section class="sec updates" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            f'<p class="lede"><b>v5 · December 2026.</b> The remake. The book is rewritten for readers in the US, with EU '
            f'and UK rules named where they are the ones platforms follow, and reorganized into {nparts} parts, growing from '
            f'47 chapters to {len(ORDER)} pages, with every old address kept. New parts cover AI chatbots and feeds, kids and '
            'teens, and getting your data back. Rebuilt chapters open with a two-minute version and end with one small step; '
            'fast-moving facts are dated. The questions at the end of a chapter show their answers with a tap and keep no '
            'score. Same typefaces and colors, a light page as well as the dark one, and still nothing that counts, tracks '
            'or keeps score.</p>'
            '<p class="lede">v4 · 21 November 2026. Every chapter got its own page, with links to the matching patterns in '
            'the Pattern Decoder, and the book got its signed cover.</p>'
            '<p class="lede">v2 and v3 · August and September 2026. Fixes to the menu of other books.</p></section></main>')
    return frame(title="The Loop: A Free Book on How Apps and Algorithms Hold Your Attention", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")
