"""The Loop's skin: everything about this book that is its own (look, cover, crisis lines, the reader's tools).

Loaded by scripts/book/build_book.py, which runs this file with the engine's names already defined (BASE, URL, S, SH,
html, json, re, ico, mask, telify, CH, ORDER, PLAN, PARTS, META, META_BODY, ROMAN, frame, contents_list, tools_list,
OUT, SRC). Text never lives here: words are in content/loop-v2/ (the cover page, the call list, the notice and the
labels of the reader's tools are the exceptions every skin carries).

Design v7, "Instrument" (16 December 2026): a RESTYLE of v5.1 "Under glass" to the owner's pinned visual spec (docs/directives/ACTIVE.md,
Order 3). Same engine, same words, same mechanics; new surfaces, type roles, hero, dividers and display controls.
Original v5.1 notes follow (content/loop-v2/DESIGN-PASS.md, 12 December 2026; decision log LO5, LO7, LO10). The book takes
the attention machine apart and holds each piece still so it can be read. The stance (LO5, BOOKS.md "## loop")
decides every mechanic: nothing counts, tracks, scores, stores or pulls the reader on; every interaction is one the
reader starts and can finish.
  - The specimen: each decoder shows the app's own words on a slip set in the phone's own system typeface, in a
    ruled tray, with the book's reading of it hung underneath on a hairline: what it's doing, then what you can do.
    The machine speaks in your phone's voice; the book answers in its own (Fraunces and Public Sans, v4's faces).
  - The loop, open and closed: the bar carries v4's refresh mark (the loop, open). Every chapter's text ends on the
    same ring with the arrow taken off (the loop, closed), between two hairlines. The reader can put that ring
    anywhere in a chapter with "Pick a place to stop".
  - Hand-stepped machinery: seven passages that list how a mechanism runs (a feed's ranking, the ad auction, the money
    chain, the eight stages, the lost pause, parlay margins, the preference loop) can be stepped through one step at a
    time. Every step stays on screen; the current one is in ink, the rest in grey; Back, Next and Show all.
  - Nothing moves at rest. No scroll reveal (v5's was taken out: an entrance on every block is the feed's grammar, and
    text arrived at half strength). Motion only answers a press: the stop ring closes once, a step changes ink.
  - v4's palette kept: night (blue-black, signal blue) when the device is dark, paper (ink blue) when light. Thirteen
    part inks, each >= 5:1. Wax red only for Leave and the safety page's call list.
  - Every crisis line is one tap: TELIFY links the text lines (HOME to 741741, START to 678-678, 838255), the image
    abuse helpline and the letter numbers (1-800-MY-RESET, 1-800-CALL-FBI), and writes US numbers as tel:+1.
Fonts: v4's Fraunces and Public Sans subsets (latin, latin-ext), plus Public Sans Italic: a 24 KB woff2 for latin
(the same family's variable italic, from library/scale/f) and the v5 TTF kept only for latin-ext. Both OFL; licences
in design/loop-v1/f. The reader's question is now set in Public Sans, so Fraunces italic (81 KB) loads only on a page
that italicises inside Fraunces text (a scene, a pull line, the short answer).
"""
import math as _math
import random as _random
import shutil as _shutil
from pathlib import Path as _Path
from urllib.parse import quote as _quote

BOOK = {
    "slug": "loop", "title": "The Loop", "version": "v6",
    "published": "2026-08-05",          # the earliest dated release in sites.json (v2); v1's date was never recorded
    "description": ("A free book on how feeds, apps and ads are built to hold your attention: dark patterns, "
                    "data brokers, AI chatbots, kids online, and what you can change."),
    "genre": ["Technology", "Psychology", "Media studies"],
    "about": ["Algorithmic manipulation", "Dark patterns", "Attention economy", "Recommendation algorithms",
              "Persuasive technology", "Surveillance advertising", "Data brokers", "Kids and teens online"],
    "keywords": ["how algorithms manipulate you", "dark patterns", "why can't I stop scrolling", "attention economy",
                 "how does the algorithm work", "data brokers", "free book"],
    "notice_short": ("This is general information, not legal advice. It isn't therapy or medical advice either, and it doesn't replace a qualified professional. Laws differ by state and by country. "
                     "If you or someone else is in danger right now, call 911."),
}

# Paper and ink, carried from v4 (library/loop/index.html: the night palette and html.paper). "panel" is the bar, rail,
# dock and the specimen tray; "card" the slips and cards; "hatch" the tray's fine diagonal rule (decoration: no text
# sits on it without the panel behind). "brass" draws the try rule, "brassink" is brass that can be read as text;
# "warm" is the one safety ink (v4 wax), "leave" the Leave fill.
LIGHT = {"bg": "#F5F2EB", "panel": "#ECE7DB", "card": "#FAF8F2", "fg": "#141619", "fg2": "#464B53", "line": "#D3CCBC",
         "hatch": "#E1DBCB", "brass": "#8A5A0B", "brassink": "#78350F", "warm": "#8A2432", "leave": "#8A2432",
         "mach": "#075985", "human": "#78350F", "onhuman": "#FFFFFF", "bloom": "rgba(7,89,133,.07)", "dots": "rgba(20,22,25,.05)",
         "edge1": "rgba(255,255,255,.95)", "edge2": "rgba(20,22,25,.10)", "spec": "rgba(255,255,255,.75)",
         "spotc": "rgba(7,89,133,.12)", "lift": "0 1px 2px rgba(20,22,25,.06),0 12px 28px -16px rgba(20,22,25,.30)"}
DARK = {"bg": "#090B0E", "panel": "#11141A", "card": "#161B23", "fg": "#E7EBF0", "fg2": "#9BA5B3", "line": "#242B35",
        "hatch": "#1B2129", "brass": "#F59E0B", "brassink": "#F59E0B", "warm": "#EE8A93", "leave": "#B04250",
        "mach": "#38BDF8", "human": "#F59E0B", "onhuman": "#090B0E", "bloom": "rgba(56,189,248,.12)", "dots": "rgba(255,255,255,.035)",
        "edge1": "rgba(255,255,255,.14)", "edge2": "rgba(255,255,255,.02)", "spec": "rgba(255,255,255,.09)",
        "spotc": "rgba(56,189,248,.13)", "lift": "0 1px 2px rgba(0,0,0,.5),0 14px 30px -14px rgba(0,0,0,.85)"}
LEAVE_HOVER = "#7C2633"

# Part inks: [paper ink, instrument ink]. v7: they colour only the contents list's part rules and labels (--pa); the
# page's own accent is the dual signal (--mach cyan = the machine, --human amber = you). Each fitted to >= 5:1 on v5.1's
# papers; v7 re-checks them in the build check.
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
# source names a helpline or a text line (read from content/loop-v2 at build time, so a rewritten chapter is picked up).
_NUM = re.compile(r"1-8(?:00|33|44|55|66|77|88)-(?:\d{3}-\d{4}|[A-Z]{2,4}-[A-Z]{3,5})|844-878-2274|741741|678-678|838255"
                  r"|\b(?:call|text|dial)(?: or (?:call|text))? (?:911|988)\b", re.I)
TEL_PAGES = {SAFETY, "where-are-you-right-now", "how-to-use-this-book"} | HEAVY | {
    s for s, ch in SH.parse(SRC).items() if _NUM.search(ch["body"])}

# The engine's telify links 1-8xx numbers, 911/988 and "text START to 88788". The Loop's lines go further, so this
# wraps it (the engine's TELIFY switch): the text lines and the image abuse helpline become links, and the two letter
# numbers do too where no digits follow in brackets (those digits are already a link). 1-800-GAMBLER stays plain: the
# book names it only to say it is no longer the national line. Every US number is written tel:+1..., which dials from
# any phone, including one set to another country.
_TXT = [
    (re.compile(r"(\b[Tt]ext HOME to )(741741)\b"), r'\1<a class="tel" href="sms:741741?body=HOME">\2</a>'),
    (re.compile(r"(\b[Tt]ext START to )(678-678)(?![\w-])"), r'\1<a class="tel" href="sms:678678?body=START">\2</a>'),
    (re.compile(r"(\b[Tt]ext )(838255)\b"), r'\1<a class="tel" href="sms:838255">\2</a>'),
    (re.compile(r"(?<![\w-])(844-878-2274)(?![\w-])"), r'<a class="tel" href="tel:+18448782274">\1</a>'),
    (re.compile(r"(?<![\w-])(1-800-MY-RESET)(?![\w-])(?! \(1-8)"), r'<a class="tel" href="tel:+18006973738">\1</a>'),
    (re.compile(r"(?<![\w-])(1-800-CALL-FBI)(?![\w-])(?! \(1-8)"), r'<a class="tel" href="tel:+18002255324">\1</a>'),
]


def TELIFY(h):
    """telify, then the lines above (never inside a tag or an existing link), then tel:1800... as tel:+1800..."""
    out, in_a = [], 0
    for part in re.split(r"(<[^>]+>)", telify(h)):
        if part.startswith("<"):
            in_a += 1 if re.match(r"<a[\s>]", part) else (-1 if part.startswith("</a") else 0)
        elif not in_a:
            for rx, rep in _TXT:
                part = rx.sub(rep, part)
        out.append(part)
    return re.sub(r'href="tel:1(8\d{9})"', r'href="tel:+1\1"', "".join(out))


# ---------------------------------------------------------------- fonts
_LATIN = ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, "
          "U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD")
_LATIN_EXT = ("U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, "
              "U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF")
FONT_DIR = _Path(__file__).with_name("f")
FONT_FILES = ["fraunces-normal-latin.woff2", "fraunces-normal-latin-ext.woff2", "fraunces-italic-latin.woff2",
              "fraunces-italic-latin-ext.woff2", "public-sans-normal-latin.woff2", "public-sans-normal-latin-ext.woff2",
              "public-sans-italic-latin.woff2", "public-sans-italic.ttf",
              "plexmono-400.woff2", "plexmono-500.woff2"]


def _sync_fonts():
    """Make the build's f/ hold exactly this skin's fonts (copied from design/loop-v1/f, never fetched)."""
    dest = OUT / "f"
    dest.mkdir(parents=True, exist_ok=True)
    for name in FONT_FILES:
        src, dst = FONT_DIR / name, dest / name
        if not dst.exists() or dst.read_bytes() != src.read_bytes():
            _shutil.copyfile(src, dst)
    for old in list(dest.glob("*.woff2")) + list(dest.glob("*.ttf")):
        if old.name not in FONT_FILES:
            old.unlink()


ASSET_FILES = ["loop-480.webp"]     # the cover shown on the first page (hub/media/v18/loop-480.webp, copied)


def _sync_assets():
    for name in ASSET_FILES:
        src, dst = FONT_DIR / name, OUT / name
        if not dst.exists() or dst.read_bytes() != src.read_bytes():
            _shutil.copyfile(src, dst)


_sync_fonts()
_sync_assets()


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
    _face("Public Sans", "italic", "100 900", "public-sans-italic-latin.woff2", _LATIN),
    _face("Public Sans", "italic", "100 900", "public-sans-italic.ttf", _LATIN_EXT, "truetype"),
    _face("IBM Plex Mono", "normal", "400", "plexmono-400.woff2"),
    _face("IBM Plex Mono", "normal", "500", "plexmono-500.woff2"),
])


def _vars(p):
    return ";".join(f"--{k}:{v}" for k, v in p.items())


def _themed(dark, extra=""):
    """The dark declarations for the three places they apply: the device is dark, the reader chose Instrument, and not
    when the reader chose Paper. Light is the plain :root rule written once, above."""
    return (f"@media (prefers-color-scheme:dark){{:root:not([data-surface=paper]){{{dark}}}}}"
            f":root[data-surface=instrument]{{{dark};color-scheme:dark}}:root[data-surface=paper]{{color-scheme:light}}")


_ACC_LIGHT = ";".join(f"--a-{k}:{v[0]}" for k, v in ACC.items())
_ACC_DARK = ";".join(f"--a-{k}:{v[1]}" for k, v in ACC.items())
_ACC_VARS = ":root{" + _ACC_LIGHT + "}" + _themed(_ACC_DARK)


def _mask(svg, size="contain"):
    u = 'url("data:image/svg+xml,' + _quote(svg, safe="") + '")'
    return f"-webkit-mask:{u} center/{size} no-repeat;mask:{u} center/{size} no-repeat;"


# The waveform dividers (v7): an erratic spike wave that settles into a calm sine. Drawn once here with a fixed seed, so a
# rebuild writes the same bytes. WAVE runs the width of a block; RING_WAVE ends a chapter: the spikes settle into the closed
# loop (the ring without its arrow, v5.1's mark) and a calm sine leaves it.
def _spikes(x0, x1, mid, amp, rnd):
    pts, x = [], x0
    while x < x1:
        k = 1 - ((x - x0) / (x1 - x0)) ** 1.7
        pts.append((x, mid + (1 if rnd.random() < .5 else -1) * (.25 + .75 * rnd.random()) * k * amp))
        x += rnd.uniform(5, 12)
    return pts + [(x1, mid)]


def _sine(x0, x1, mid, amp, cycles):
    n = max(8, int((x1 - x0) / 4))
    return [(x0 + (x1 - x0) * i / n, mid + amp * _math.sin(2 * _math.pi * cycles * i / n)) for i in range(n + 1)]


def _d(pts, move=True):
    return ("M" if move else "L") + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def _wave_svg(w, h, body, par="none"):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' preserveAspectRatio='{par}' fill='none' stroke='black' "
            f"stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>{body}</svg>")


_rnd = _random.Random(7)
MASK_WAVE = _mask(_wave_svg(600, 28, "<path vector-effect='non-scaling-stroke' d='" + _d(_spikes(0, 300, 14, 11, _rnd) + _sine(300, 600, 14, 3.5, 4)[1:]) + "'/>"), "100% 100%")
_rnd = _random.Random(11)
MASK_RING_WAVE = _mask(_wave_svg(640, 56, "<path vector-effect='non-scaling-stroke' d='" + _d(_spikes(0, 296, 28, 22, _rnd) + [(309, 28)]) + " M331 28 L344 28 "
                                 + _d(_sine(344, 640, 28, 5, 3)[1:], False) + "'/><circle cx='320' cy='28' r='11' stroke-width='2.4'/>"
                                 "<circle cx='320' cy='28' r='3' fill='black' stroke='none'/>", "xMidYMid meet"), "100% 100%")
# layer 3 of the background: fractal-noise grain as an inline SVG tile (no request), shown at 2.5% opacity
GRAIN = ("data:image/svg+xml," + _quote("<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'>"
         "<feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>", safe=""))


# The loop, open: the v4 refresh mark (library/loop/index.html, LOGO). It sits in the bar and over the cover title.
LOOP_OPEN = ("<path d='M35 22a13 13 0 11-4.2-9.6'/><path d='M31.5 3.5V13h-9.4'/>"
             "<circle cx='22' cy='22' r='3.4' fill='black' stroke='none'/>")
MASK_MARK = _mask("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 44 44' fill='none' stroke='black' "
                  f"stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'>{LOOP_OPEN}</svg>")
MASK_SEARCH = _mask("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' "
                    "stroke-width='2' stroke-linecap='round'><circle cx='11' cy='11' r='7.5'/><path d='m20.5 20.5-4.2-4.2'/></svg>")
MASK_PRINT = mask("printer") if "printer" in ICONS else _mask(
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.75' "
    "stroke-linejoin='round'><path d='M6 9V3h12v6'/><rect x='3' y='9' width='18' height='8' rx='2'/><path d='M7 14h10v7H7z'/></svg>")

# Plain braces below; the computed values are dropped in by name at the end. Comments are stripped from the pages.
CSS = r"""
@property --spot{syntax:'<number>';inherits:false;initial-value:0}
:root{color-scheme:light dark;%LIGHT%;--acc:var(--mach);--col:39.5rem;
--disp:'Fraunces','Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif;
--body:'Public Sans',ui-sans-serif,'Segoe UI',sans-serif;--sans:var(--body);
--mono:'IBM Plex Mono',ui-monospace,'SF Mono',Menlo,Consolas,monospace;
--ui:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,system-ui,sans-serif;
--ease-out:cubic-bezier(.23,1,.32,1);--ease-spring:cubic-bezier(.34,1.56,.64,1);--ease-rv:cubic-bezier(.16,1,.3,1);
--night:var(--bg);--r:8px;--serif:var(--disp)}
%DARKRULES%
%ACC_VARS%
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:88px;scroll-padding-bottom:104px}
body{margin:0;background:radial-gradient(ellipse 80% 50% at 50% -10%,var(--bloom),transparent) no-repeat 50% 0/100% 900px,var(--bg);color:var(--fg);
font:400 1.125rem/1.7 var(--body);overflow-x:hidden;-webkit-font-smoothing:antialiased;font-kerning:normal}
html[data-scale=large] body{font-size:1.3125rem}
/* layers 2 and 3: the dot grid (masked out behind the reading column, so the margins are technical and the prose is clean)
   and a fixed micro-grain that breaks up flat banding. Both sit behind all content and take no clicks */
body::before,body::after{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none}
body::before{background:radial-gradient(var(--dots) 1px,transparent 1.3px) 0 0/24px 24px;
-webkit-mask-image:linear-gradient(90deg,#000 0,#000 calc(50% - var(--col) / 2 - 24px),transparent calc(50% - var(--col) / 2 + 8px),transparent calc(50% + var(--col) / 2 - 8px),#000 calc(50% + var(--col) / 2 + 24px),#000 100%);
mask-image:linear-gradient(90deg,#000 0,#000 calc(50% - var(--col) / 2 - 24px),transparent calc(50% - var(--col) / 2 + 8px),transparent calc(50% + var(--col) / 2 - 8px),#000 calc(50% + var(--col) / 2 + 24px),#000 100%)}
body::after{background:url("%GRAIN%") 0 0/220px 220px;opacity:.025}
a{color:var(--acc);text-underline-offset:.18em;text-decoration-thickness:1px}
a:hover{text-decoration-thickness:2px}
a:visited{color:var(--acc)}
:focus-visible{outline:2px solid var(--acc);outline-offset:3px;border-radius:4px}
.skip{position:absolute;left:-999px;top:0;background:var(--bg);color:var(--fg);padding:12px 16px;z-index:10000;border:1px solid var(--fg)}
.skip:focus{left:8px;top:8px}
.sr{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
b,strong{font-weight:650}
button{font-family:var(--body)}
[hidden]{display:none!important}
/* the bar: Leave is first in the page (LEAVE_FIRST) and drawn at the right in wax. The mark is the loop, open */
.bar{position:sticky;top:0;z-index:9000;display:flex;align-items:center;gap:8px;min-height:64px;padding:8px 58px 8px 12px;
padding-top:calc(8px + env(safe-area-inset-top,0px));background:color-mix(in srgb,var(--panel) 82%,transparent);-webkit-backdrop-filter:blur(12px) saturate(140%);
backdrop-filter:blur(12px) saturate(140%);border-bottom:1px solid var(--line);box-shadow:inset 0 -1px 0 var(--edge2)}
.bar .home{order:1;display:inline-flex;align-items:center;gap:10px;margin-right:auto;min-width:0;font:600 1.1875rem/1 var(--disp);
color:var(--fg);text-decoration:none;padding:12px 4px;white-space:nowrap}
.bar .home::before{content:"";flex:none;width:24px;height:24px;background:var(--acc);%MASK_MARK%}
.bar a.b{order:2;display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:0 14px;border-radius:999px;
border:1px solid var(--line);background:transparent;color:var(--fg);font:600 .9375rem/1 var(--body);text-decoration:none}
.bar a.b:hover{border-color:var(--acc);color:var(--acc)}
.bar .leave{order:3;display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:80px;padding:0 16px;
border-radius:999px;font:650 1rem/1 var(--body);text-decoration:none;cursor:pointer}
.bar .leave,.rail .leave,.dock .leave{background:var(--leave)!important;border:1px solid var(--leave)!important;color:#fff!important;text-decoration:none!important}
.bar .leave:hover,.rail .leave:hover,.dock .leave:hover{background:%LEAVE_HOVER%!important;border-color:%LEAVE_HOVER%!important}
.bar .leave:focus-visible{outline-color:var(--fg)}
@media (max-width:440px){.bar{gap:6px}.bar .home{font-size:1.0625rem;gap:8px}.bar .home::before{width:20px;height:20px}
.bar a.b{padding:0 12px}.bar a.b[href$="/search"]{font-size:0;padding:0;width:44px}
.bar a.b[href$="/search"]::before{content:"";width:20px;height:20px;background:currentColor;%MASK_SEARCH%}
.bar .leave{min-width:72px;padding:0 12px}}
@media (max-width:380px){.bar .home::before{display:none}}
@media (max-width:340px){.bar{gap:4px}.bar .home{font-size:1rem}.bar a.b{padding:0 10px}.bar .leave{min-width:64px;padding:0 10px}}
/* the house seal: flat and still, in this book's ink (wax red means the way out and nothing else) */
.nf-seal{top:calc(10px + env(safe-area-inset-top,0px))!important;bottom:auto!important;right:8px!important;width:44px!important;height:44px!important;
background:var(--card)!important;border:1px solid var(--line)!important;color:var(--fg2)!important;box-shadow:none!important;text-shadow:none!important;
animation:none!important;transition:none!important;font:650 13px/1 var(--body)!important;letter-spacing:.04em!important}
.nf-seal:hover{transform:none!important;border-color:var(--fg2)!important;color:var(--fg)!important;box-shadow:none!important}
.nf-seal:focus-visible{outline:2px solid var(--fg)!important;outline-offset:2px!important}
.nf-veil,.nf-veil.nf-veil-out{opacity:0!important;animation:none!important;transition:none!important;background:var(--bg)!important}
/* belt and braces (design-stage audit, 12 Dec 2026): the house script still carries a reading-progress ribbon and a
   scroll reveal. Neither is placed in this book today; if a house edit ever places them, this book still shows no
   progress strip and never holds text back for the scroll (LO5) */
.nf-ribbon{display:none!important}
.nf-r,.nf-r.nf-in,.nf-pop{opacity:1!important;transform:none!important;filter:none!important;transition:none!important}
::view-transition-old(root),::view-transition-new(root){animation:none!important}
/* the title: the part's name, the title in Fraunces, the reader's question in their own plain words, a rule in the
   part's ink. In the dark it sits under the v4 signal glow, which does not move */
.sky{padding:40px 16px 0;position:relative;isolation:isolate}
.sky .in,.wrap{max-width:var(--col);margin:0 auto;position:relative}
.sky .in{padding-bottom:8px}
.loc{margin:0 0 8px;font:500 .9375rem/1.4 var(--mono);letter-spacing:.14em;font-variant-numeric:tabular-nums}
.loc a{color:var(--acc);text-decoration:none;display:inline-flex;align-items:center;gap:10px;min-height:44px}
.loc a::before{content:"";flex:none;width:9px;height:9px;border:2px solid currentColor;border-radius:50%}
.loc a:hover{text-decoration:underline}
h1{font:600 clamp(2.25rem,1.6rem + 3vw,3.5rem)/1.08 var(--disp);letter-spacing:-.018em;margin:0 0 12px;color:var(--fg);text-wrap:balance}
.q{font:400 1.1875rem/1.5 var(--body);color:var(--fg2);margin:0;text-wrap:pretty}
main{padding:0 16px 64px}
.short{max-width:var(--col);margin:32px auto 16px;padding:0 0 24px;border-bottom:1px solid var(--line)}
.short .lab{font:600 .875rem/1.4 var(--body);color:var(--fg2);margin:0 0 8px}
.short p{margin:0;font:400 1.25rem/1.55 var(--disp)}
.notice{max-width:var(--col);margin:0 auto 32px;font-size:.9375rem;line-height:1.5;color:var(--fg2)}
article{max-width:var(--col);margin:0 auto}
article h2{font:600 1.5rem/1.25 var(--disp);letter-spacing:-.01em;margin:2.2em 0 .5em;color:var(--fg);text-wrap:balance;scroll-margin-top:88px}
article h3{font:600 1.1875rem/1.3 var(--disp);margin:1.8em 0 .4em}
article p{margin:0 0 1.15em}
article ul,article ol{padding-left:1.3em;margin:0 0 1.2em}
article li{margin:.4em 0}
article li::marker{color:var(--fg2)}
.tbl{overflow-x:auto;margin:1.4em 0;border-top:1px solid var(--fg)}
table{border-collapse:collapse;width:100%;font-size:1rem;line-height:1.45}
th,td{text-align:left;vertical-align:top;padding:10px 8px;border-bottom:1px solid var(--line)}
th{font-weight:650;font-size:.875rem;color:var(--fg2)}
td a{overflow-wrap:anywhere}
article a,details.sources li,.notice{overflow-wrap:break-word}
/* the loop, closed: where the chapter's text ends, the ring without its arrow, between two hairlines. No words */
main>article::after{content:"";display:block;width:min(100%,640px);aspect-ratio:640 / 56;margin:64px auto 8px;background:var(--mach);%MASK_RING_WAVE%}
details.sources{max-width:var(--col);margin:24px auto 0;border-top:1px solid var(--fg);padding-top:8px;font-size:1rem}
details.sources summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:650;color:var(--fg2);list-style:none}
details.sources summary::-webkit-details-marker{display:none}
details.sources summary::before{content:"";width:8px;height:8px;margin:0 12px 0 2px;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(-45deg);transition:transform .4s var(--ease-spring)}
details.sources[open] summary::before{transform:rotate(45deg)}
details.sources ul{color:var(--fg2);padding-left:1.2em}
details.sources li{margin:.4em 0;overflow-wrap:anywhere}
.next{max-width:var(--col);margin:48px auto 0}
.next h2{font:600 .9375rem/1.3 var(--body);color:var(--fg2);margin:0 0 8px}
.next ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.next a{display:block;padding:14px 0;text-decoration:none;color:var(--fg);border-bottom:1px solid var(--line);font:600 1.125rem/1.35 var(--disp)}
.next a small{display:block;font:600 .8125rem/1.4 var(--body);color:var(--acc);margin-bottom:2px}
.next a:hover{color:var(--acc)}
.end{max-width:var(--col)!important}
.share{display:none!important}
footer{border-top:1px solid var(--line);padding:32px 16px calc(92px + env(safe-area-inset-bottom,0px));font-size:.9375rem;line-height:1.6;color:var(--fg2);background:var(--bg)}
footer .wrap p{margin:0 0 12px}
footer nav{display:flex;flex-wrap:wrap;gap:0 20px}
footer nav a{display:inline-flex;min-height:44px;align-items:center}
a,.bar a.b,.next a,.where a,button{transition:color .2s ease,background-color .2s ease,border-color .2s ease}
@media (prefers-reduced-motion:no-preference){button:active,.bar a.b:active,.callnow a:active{transform:scale(.97);transition:transform .1s ease-out}}
/* the call list on the safety page: the book's one warm note, large and calm. A line that can be called and texted
   carries both, as two links */
.callnow{list-style:none;max-width:var(--col);margin:24px auto 8px;padding:0;display:grid;grid-template-columns:1fr;gap:8px}
@media (min-width:560px){.callnow{grid-template-columns:1fr 1fr}}
.callnow li{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--warm);border-radius:var(--r);overflow:hidden}
.callnow a{display:flex;flex-direction:column;justify-content:center;gap:2px;min-height:72px;padding:12px 16px;color:var(--fg);text-decoration:none;font-size:.9375rem;line-height:1.35;flex:1 0 auto}
.callnow b{font:600 1.5rem/1.15 var(--disp);color:var(--warm);overflow-wrap:anywhere}
.callnow a.alt{flex:none;flex-direction:row;align-items:center;justify-content:flex-start;min-height:48px;padding:0 16px;border-top:1px solid var(--line);font-weight:650;color:var(--warm)}
.callnow a:hover{background:var(--panel)}
body:has(.callnow){--acc:var(--warm)}
a.tel{white-space:nowrap;font-weight:650;display:inline-block;padding:8px 2px;margin:-8px 0}
""" + SH.SHELL_CSS + r"""
/* shell chrome on this book's paper (the shell's defaults assume a dark page) */
.by{color:var(--fg2)!important;font-size:.9375rem;margin:16px 0 0}
.by a{color:var(--fg)!important}
.sky:has(.hrow){padding-bottom:0}
.mode{background:transparent!important;border:1px solid var(--line)!important}
.mode button,.disc{color:var(--fg)!important;font-weight:600}
.mode button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.disc{background:transparent!important;border:1px solid var(--line)!important}
.disc[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.otp,.stopat{font-size:1rem}
.otp summary,.stopat summary{color:var(--fg)!important}
.otp summary::before,.stopat summary::before{content:""!important;width:7px;height:7px;margin:0 12px 0 2px!important;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(-45deg);transition:transform .4s var(--ease-spring)}
.otp[open] summary::before,.stopat[open] summary::before{transform:rotate(45deg)}
.otp a{color:var(--fg2)!important;border-top-color:var(--line)!important}
.otp a:hover{color:var(--fg)!important}
.rail .r-loc a{font:500 .9375rem/1.4 var(--mono)!important;letter-spacing:.14em!important;text-transform:none!important;color:var(--acc)!important}
.rail .r-t{font:600 1.125rem/1.25 var(--disp)!important;color:var(--fg)!important}
.rail ol a{color:var(--fg2)!important}
.rail ol a:hover{color:var(--fg)!important}
.rail .leave{display:flex;align-items:center;justify-content:center;box-shadow:0 -12px 12px var(--panel)!important;border-radius:var(--r)!important}
@media (min-width:1100px){.rail{right:calc(50% + var(--col) / 2 + 32px)!important;width:min(240px,calc(50vw - var(--col) / 2 - 48px))!important}}
.dock a,.dock button:not(.leave){background:transparent!important;color:var(--fg)!important;border:1px solid var(--line)!important;border-radius:999px!important}
.dock button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important;border-color:var(--fg)!important}
.dock .leave{border-radius:999px!important}
footer .disc{color:var(--fg2)!important}
.wrap h2[style],section>h2[style]{font:600 1.5rem/1.25 var(--disp)!important;color:var(--fg)!important}
.wrap>details>summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:650}
/* ---------------------------------------------------------------- blocks */
article .blk{margin:2.5rem 0;position:relative}
article .blk h2{font:600 1.25rem/1.3 var(--disp);color:var(--fg);margin:0 0 .5em;scroll-margin-top:88px}
article .blk>:last-child{margin-bottom:0}
.blk-sort::before,.blk-try::before,.blk-sheet::before,.blk-warn::before,.blk-ask::before,.blk-compare::before{
display:block;font:600 .9375rem/1.4 var(--body);margin:0 0 10px}
/* the two-minute version: one quiet card, no stripe */
article .blk-summary{padding:18px 20px 20px;margin-top:0}
article .blk-summary h2{font:600 1.125rem/1.3 var(--disp);margin:0 0 6px}
article .blk-summary ul{margin:0;padding-left:1.1em}
article .blk-summary li{margin:.5em 0}
article .blk-summary li:last-child{font-weight:600}
/* the scene: a story, set in the book face off a hairline. Its first line ("Invented person. Real mechanics.") labels it */
article .blk-scene{border-left:1px solid var(--fg2);padding:2px 0 2px 20px;font:400 1.1875rem/1.65 var(--disp)}
article .blk-scene>p:first-child{font:600 .875rem/1.4 var(--body);color:var(--fg2);margin:0 0 12px}
article .blk-scene>p:first-child em{font-style:normal}
/* the specimen (decoder). The app's words on a slip in the phone's own typeface, in a ruled tray; the book's reading
   hangs underneath on a hairline and ends on the ring. The engine files the first field ("It says") and the last
   ("What you can do") as replies with Copy buttons; neither is a message to send here, so Copy is not shown */
article .blk-decoder{overflow:hidden}
.dv-p{display:flex;flex-direction:column}
article .dv{margin:0;max-width:none;position:relative}
.dv-h,.dv-l,.dv-t{display:block}
.dv-copy{display:none!important}
.dv-l{font:600 .875rem/1.4 var(--body);color:var(--fg2);margin:0 0 4px}
article .dv-p>.dv:first-child{padding:14px 16px 18px;background:var(--panel) repeating-linear-gradient(-45deg,transparent 0 7px,var(--hatch) 7px 8px);border-bottom:1px solid var(--line)}
article .dv-p>.dv:first-child .dv-l{display:inline-block;background:var(--panel);padding:0 6px;margin:0 0 8px -6px;border-radius:4px}
article .dv-p>.dv:first-child .dv-t{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 16px 13px;box-shadow:var(--lift);
font:500 1.0625rem/1.45 var(--ui);letter-spacing:-.005em;color:var(--fg)}
article .dv-p>.dv:first-child .dv-t.dv-desc{font:italic 400 1.0625rem/1.5 var(--body);color:var(--fg2);border-style:dashed;box-shadow:none}
article .dv-p>.dv:not(:first-child){padding:14px 16px 12px 46px}
article .dv-p>.dv:not(:first-child)::before{content:"";position:absolute;left:24px;top:0;bottom:0;width:1px;background:var(--fg2)}
article .dv-p>.dv:not(:first-child)::after{content:"";position:absolute;left:20px;top:20px;width:9px;height:9px;border-radius:50%;background:var(--fg2)}
article .dv-p>.dv:last-child{padding-bottom:16px}
article .dv-p>.dv:last-child::before{bottom:auto;height:16px}
article .dv-p>.dv:last-child::after{left:17px;top:16px;width:15px;height:15px;background:transparent;border:2px solid var(--acc)}
article .dv-p>.dv:last-child .dv-l{color:var(--acc)}
/* recall: a plain ruled list; each answer stays behind a tap. The ring fills when its answer is open. No score */
article .blk-sort{border-top:1px solid var(--fg);padding-top:10px}
.blk-sort::before{content:"Tap a question to see the answer";color:var(--fg2)}
ul.sort{list-style:none;margin:0;padding:0}
ul.sort li{border-bottom:1px solid var(--line);margin:0}
ul.sort summary{cursor:pointer;list-style:none;display:flex;gap:14px;align-items:flex-start;min-height:48px;padding:12px 0;font-weight:600}
ul.sort summary::-webkit-details-marker{display:none}
ul.sort summary::before{content:"";flex:none;width:12px;height:12px;margin-top:.45em;border:2px solid var(--acc);border-radius:50%}
ul.sort details[open] summary::before{background:var(--acc)}
ul.sort summary::after{content:"Show";margin-left:auto;flex:none;font-size:.875rem;font-weight:600;color:var(--fg2);padding-top:.15em}
ul.sort details[open] summary::after{content:"Hide"}
ul.sort details p{margin:0 0 14px 26px;padding:0 0 0 14px;border-left:1px solid var(--acc)}
/* try this: one small step on a slip under a brass rule (v4's try label was brass) */
article .blk-try{border-top:2px solid var(--human)!important;padding:14px 20px 16px}
.blk-try::before{content:"Try this: " attr(data-arg);color:var(--human)}
.blk-try:not([data-arg])::before{content:"Try this"}
/* warn: said plainly, in ink. In this book it also marks contested research, so no alarm colour */
article .blk-warn{border-left:1px solid var(--fg);padding:2px 0 2px 20px}
.blk-warn::before{content:attr(data-arg);color:var(--fg)}
.blk-warn:not([data-arg])::before{content:"Worth knowing first"}
article .blk-ask{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:14px 0}
.blk-ask::before{content:"Ask yourself";color:var(--acc)}
article .blk-ask p{font:400 1.25rem/1.5 var(--disp);margin:0}
.blk-compare::before{content:attr(data-arg);color:var(--fg2)}
.blk-compare:not([data-arg])::before{content:none}
article .blk-compare .tbl{margin:0}
article .blk-aside{border-left:1px solid var(--line);padding:2px 0 2px 20px;font-size:1rem;color:var(--fg2)}
article .blk-pull{border-top:1px solid var(--fg2);border-bottom:1px solid var(--fg2);padding:20px 0;font:500 1.5rem/1.4 var(--disp);color:var(--fg);text-wrap:balance}
article .blk-pull p{margin:0 0 .5em}
article .blk-bridge{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:14px 0 14px 34px}
.blk-bridge::before{content:"";position:absolute;left:0;top:19px;width:20px;height:20px;background:var(--acc);%MASK_ARROW%}
article .blk-bridge a{font-weight:650}
/* sheet: cut out along the dashes; prints on a page of its own, or alone */
article .blk-sheet{border:1.5px dashed var(--fg2);border-radius:4px;background:var(--card);padding:16px 20px 16px}
.blk-sheet::before{content:"To print";color:var(--fg2)}
article .blk-sheet h2{font-size:1.1875rem;margin:1em 0 .3em}
article .blk-sheet h2:first-of-type{margin-top:.2em}
article .blk-sheet li{line-height:1.9}
/* ---------------------------------------------------------------- the reader's tools (EXTRA_JS builds them) */
.lt-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:44px;padding:0 16px;border-radius:999px;
border:1px solid var(--acc);background:transparent;color:var(--acc);font:600 .9375rem/1 var(--body);cursor:pointer}
.lt-btn:hover{background:var(--acc);color:var(--bg)}
.lt-btn{transition:transform .35s var(--ease-spring),background-color .2s ease,color .2s ease}
.lt-btn[aria-disabled=true]{border-color:var(--line);color:var(--fg2);background:transparent;cursor:default}
.sh-print::before{content:"";width:18px;height:18px;background:currentColor;%MASK_PRINT%}
article .blk-sheet .sh-print{margin-top:16px}
/* step through it: every step stays on screen. The current one is in ink, its number in the part's ink; the rest grey */
.walk-go{margin:0 0 12px}
ol.walking>li{color:var(--fg2);transition:color .18s ease}
ol.walking>li.on{color:var(--fg)}
ol.walking>li.on::marker{color:var(--acc);font-weight:700}
.walk-bar{position:sticky;bottom:calc(84px + env(safe-area-inset-bottom,0px));z-index:5;display:flex;flex-wrap:wrap;gap:8px;margin:0 0 1.2em;padding:10px;border-radius:28px}
.walk-bar .lt-btn{flex:1 1 auto}
@media (min-width:1100px){.walk-bar{bottom:16px}}
/* pick a place to stop: the reader's own stopping cue. Nothing is saved; reload and it is gone */
.stopat summary{cursor:pointer;min-height:44px;display:flex;align-items:center;padding:0 14px;font-weight:600;list-style:none}
.stopat summary::-webkit-details-marker{display:none}
.stopat[open]{flex-basis:100%;order:3}
.stopat .sa-in{padding:0 14px 12px}
.stopat .sa-in p{margin:0 0 8px;font-size:.9375rem;line-height:1.5;color:var(--fg2)}
.stopat ul{list-style:none;margin:0;padding:0}
.stopat .sa-b{display:block;width:100%;min-height:44px;padding:10px 0;border:0;border-top:1px solid var(--line);background:none;color:var(--fg);
font:500 1rem/1.35 var(--body);text-align:left;cursor:pointer}
.stopat .sa-b:hover{color:var(--acc)}
.stopmark{display:grid;grid-template-columns:44px 1fr;gap:8px 14px;align-items:center;margin:2.5rem 0;padding:16px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.stopmark svg{width:44px;height:44px;grid-row:span 2;fill:none;stroke:var(--acc);stroke-width:2.4}
.stopmark svg .dot{fill:var(--acc);stroke:none}
.stopmark p{margin:0;font:400 1.125rem/1.45 var(--disp)}
.stopmark .lt-btn{justify-self:start}
@media (prefers-reduced-motion:no-preference){.stopmark .rg{stroke-dasharray:82;animation:loop-close .45s var(--ease-out) both}}
@keyframes loop-close{from{stroke-dashoffset:22}to{stroke-dashoffset:0}}
/* Just the steps: the short answer, the two-minute version, the step, the specimen, warnings, sheets, lists, tables,
   safety links, and the reader's own tools */
.steps article>:not(.blk-summary):not(.blk-try):not(.blk-decoder):not(.blk-warn):not(.blk-sheet):not(ul):not(ol):not(.tbl):not(h2:has(+ul,+ol,+.tbl,+.walk-go)):not(p:has(a.tel,a[href$="/if-its-happening-right-now"])):not(.stopmark):not(.walk-go):not(.walk-bar),
.steps details.sources{display:none}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important;scroll-behavior:auto!important}}
@media (forced-colors:active){.bar .home::before,.bar a.b[href$="/search"]::before,.blk-bridge::before,.sh-print::before,.where a::after{background:CanvasText;forced-color-adjust:none}
main>article::after{border-top:1px solid CanvasText;background:none;height:0}
article .dv-p>.dv:not(:first-child)::before,article .dv-p>.dv:not(:first-child)::after{background:CanvasText;forced-color-adjust:none}
ol.walking>li.on{text-decoration:underline}}
@media print{@page{margin:16mm}html{background:#fff;color-scheme:light}body{background:#fff;color:#000;font-size:11.5pt;line-height:1.55}
:root,body{--fg:#000!important;--fg2:#333!important;--line:#999!important;--acc:#000!important;--warm:#000!important;--brass:#000!important;--brassink:#000!important;
--bg:#fff!important;--card:#fff!important;--panel:#fff!important;--hatch:#fff!important;--lift:none!important;--human:#000!important;--mach:#000!important}
*{animation:none!important}
.bar,.nf-seal,#nf-chrome,.next,footer nav,.skip,.prog,.rail,.dock,.tools,.otp,.stopat,.share,.dv-copy,footer .disc,.hrow,.end,.sr,.lt-btn,.walk-bar{display:none!important}
.sky{padding:0;background:none}.sky .in{border-color:#000}a{color:#000}article a[href^="http"]::after{content:" (" attr(href) ")";font-size:.85em}
main>article::after{display:none}
article .blk-sheet{border-color:#000;break-before:page;break-after:page}article .blk{break-inside:avoid}
ol.walking>li{color:#000}
ul.sort details>*{display:block!important}ul.sort summary::after{display:none}
.callnow li{border-color:#000}h1,h2,h3{break-after:avoid}
.print-one body>:not(main),.print-one main>:not(article),.print-one article>:not(.printing){display:none!important}
.print-one article .blk-sheet.printing{break-before:auto;break-after:auto;border:0;padding:0}
.print-one .blk-sheet::before{content:none}}
"""

COVER_CSS = r"""
/* the cover page: no picture up top. The loop, open, over the title; the stance said plainly */
/* the first page: thesis at the left, the cover and the loop at the right (stacked, art first, on a phone) */
.hero{max-width:1120px;margin:0 auto;display:grid;gap:24px 56px;padding:8px 0 0;grid-template-areas:"art" "txt"}
.hero::after{content:"";grid-column:1/-1;height:28px;margin-top:8px;background:var(--mach);%MASK_WAVE%}
.hero-l{grid-area:txt;max-width:var(--col);min-width:0}
.hero-r{grid-area:art;justify-self:center;width:100%}
@media (min-width:900px){.hero{grid-template-columns:minmax(0,7fr) minmax(0,5fr);grid-template-areas:"txt art";align-items:center}.hero-r{justify-self:end}}
.hero h1{margin:0 0 12px;font-size:clamp(3.25rem,2rem + 6vw,6rem);line-height:1;letter-spacing:-.025em}
.hero .sub{font:400 1.5rem/1.3 var(--disp);color:var(--fg);margin:0 0 20px}
.hero .q{font:400 1.125rem/1.6 var(--body);color:var(--fg);margin:0 0 12px}
.hero .stance{font-size:1rem;line-height:1.55;color:var(--fg2);margin:0 0 24px}
.go{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;margin:0 0 24px}
.cta{display:inline-flex;align-items:center;min-height:48px;padding:0 24px;border-radius:999px;background:var(--human);color:var(--onhuman)!important;
font:650 1.0625rem/1 var(--body);text-decoration:none;transition:transform .45s var(--ease-spring),box-shadow .3s ease}
.go .alt{display:inline-flex;align-items:center;min-height:44px;font-weight:650}
@media (hover:hover) and (pointer:fine){.cta:hover{transform:translateY(-2px);box-shadow:0 10px 22px -10px var(--human)}}
.stage{position:relative;width:min(72vw,320px);aspect-ratio:1;margin:0 auto}
@media (min-width:900px){.stage{width:min(100%,420px)}}
.loopdiag{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.loopdiag .r{transform-box:view-box;transform-origin:50% 50%}
.loopdiag .r1{transform:rotate(calc(var(--rot,0) * 1deg))}
.loopdiag .r2{transform:rotate(calc(var(--rot,0) * -1.7deg))}
.loopdiag .r3{transform:rotate(calc(var(--rot,0) * 2.6deg))}
.loopdiag .o{fill:none;stroke:var(--mach);stroke-opacity:.6;stroke-width:1.3}
.loopdiag .o.dash{stroke-dasharray:3 9;stroke-opacity:.8}
.loopdiag .n{fill:var(--mach)}.loopdiag .you{fill:var(--human)}
.loopdiag text{font:500 19px/1 var(--mono);letter-spacing:.14em;fill:var(--fg);paint-order:stroke;stroke:var(--bg);stroke-width:6px;stroke-linejoin:round}
.book{position:absolute;left:50%;top:50%;width:54%;margin:0;transform:translate(-50%,-50%);perspective:1100px}
.cov{position:relative;transform:rotateY(-17deg) rotateX(3deg);transform-style:preserve-3d;border-radius:2px 7px 7px 2px;
box-shadow:-22px 30px 44px -22px rgba(0,0,0,.7),0 2px 0 rgba(255,255,255,.1) inset;transition:transform .8s var(--ease-rv)}
.cov::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;
background:linear-gradient(90deg,rgba(0,0,0,.45),rgba(255,255,255,.2) 2.5%,rgba(0,0,0,.12) 5%,transparent 12%),linear-gradient(115deg,transparent 55%,rgba(255,255,255,.07))}
.cov img{display:block;width:100%;height:auto;border-radius:inherit}
@media (hover:hover) and (pointer:fine){.stage:hover .cov{transform:rotateY(-8deg) rotateX(1deg)}}
.tele{margin:0;padding:14px 18px 16px}
.tele-h{margin:0 0 8px;font:500 .9375rem/1.4 var(--mono);letter-spacing:.14em;color:var(--human)}
.tele dl{display:grid;grid-template-columns:auto 1fr;gap:2px 20px;margin:0;font:400 .9375rem/1.7 var(--mono);letter-spacing:.14em;font-variant-numeric:tabular-nums}
.tele dt{color:var(--fg2)}.tele dd{margin:0;color:var(--fg);overflow-wrap:anywhere}
.tele-n{margin:10px 0 0;font-size:.9375rem;line-height:1.5;color:var(--fg2)}
.safe{max-width:var(--col);margin:32px auto 48px;background:var(--card);border:1px solid var(--warm);border-radius:var(--r);
padding:14px 18px;font-size:1.0625rem;line-height:1.6}
.safe p{margin:0 0 10px}.safe p:last-child{margin:0;color:var(--fg2);font-size:.9375rem}
.safe a{color:var(--warm);font-weight:650}
.sec{max-width:var(--col);margin:0 auto 56px}
.sec>h2{font:600 1.5rem/1.25 var(--disp);letter-spacing:-.01em;color:var(--fg);margin:0 0 8px}
.sec::before{content:"";display:block;height:28px;margin:0 0 24px;background:var(--mach);%MASK_WAVE%}
.sec>p.lede,.lede{color:var(--fg2);margin:0 0 16px}
.where{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.where a{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:52px;padding:12px 0;border-bottom:1px solid var(--line);color:var(--fg);
text-decoration:none;font:600 1.1875rem/1.3 var(--disp)}
.where a::after{content:"";flex:none;width:18px;height:18px;background:var(--acc);%MASK_ARROW%}
.where a:hover{color:var(--acc)}
form.find{display:flex;gap:8px}
form.find input{flex:1;min-width:0;min-height:48px;padding:0 16px;border-radius:999px;border:1px solid var(--fg2);background:var(--card);color:var(--fg);font:1.0625rem var(--body)}
form.find input::placeholder{color:var(--fg2);opacity:1}
form.find button{min-height:48px;padding:0 20px;border-radius:999px;border:1px solid var(--fg);background:var(--fg);color:var(--bg);font:600 1rem var(--body);cursor:pointer}
/* the contents: a plain list. Part labels in the part's ink, chapter titles in Fraunces, the reader's question under
   each. No numbers, no counts, no visited marks */
.path{list-style:none;margin:0;padding:0}
.path>li{margin:0 0 40px}
.path h3{font:600 1.375rem/1.25 var(--disp);letter-spacing:-.01em;margin:0;color:var(--fg);padding-bottom:10px;border-bottom:2px solid var(--pa)}
.path h3 small{display:block;font:500 .9375rem/1.4 var(--mono);letter-spacing:.14em;color:var(--pa);margin:0 0 4px}
.path ol{list-style:none;margin:0;padding:0}
.path ol li{border-bottom:1px solid var(--line)}
.path ol a{display:block;padding:13px 0;text-decoration:none;color:var(--fg)}
.path ol a b{display:block;font:600 1.125rem/1.35 var(--disp)}
.path ol a span{display:block;color:var(--fg2);font-size:.9375rem;line-height:1.45;margin-top:2px}
.path ol a:hover b{color:var(--pa);text-decoration:underline;text-underline-offset:.18em}
#part-back>h3>small{display:none}
.results{list-style:none;padding:0;margin:20px 0 0}
.results li{border-top:1px solid var(--line)}
.results a{display:block;padding:14px 0;text-decoration:none;color:var(--fg);font:600 1.125rem/1.35 var(--disp)}
.results a span{display:block;color:var(--fg2);font:400 .9375rem/1.45 var(--body)}
.updates p{margin:0 0 12px}
.cv{display:flex;gap:16px;align-items:flex-end;margin:16px 0}
.cv img{width:96px;height:auto;border-radius:3px;display:block;flex:none}
.cv figcaption{font-size:.9375rem;line-height:1.5;color:var(--fg2)}
@media print{.safe{border-color:#000}.cover .mark{color:#000}}
"""


V7_CSS = r"""
/* ---------------------------------------------------------------- v7: the instrument's surfaces and motion */
/* layer 4: smoked glass. A 1px top-lit edge (a border-box gradient), an inner top highlight, and a 320px pointer light that
   fades in on hover (--mx/--my are set by the page script; touch screens never see it) */
%G%{border:1px solid transparent;border-radius:var(--r);
background:radial-gradient(320px circle at var(--mx,50%) var(--my,50%),color-mix(in srgb,var(--spotc) calc(var(--spot) * 100%),transparent),transparent 70%) padding-box,
linear-gradient(var(--panel),var(--panel)) padding-box,linear-gradient(180deg,var(--edge1),var(--edge2)) border-box;
box-shadow:inset 0 1px 0 var(--spec),var(--lift);transition:--spot .35s ease}
@media (hover:hover) and (pointer:fine){%GH%{--spot:1}}
.dock{background:color-mix(in srgb,var(--panel) 84%,transparent)!important;-webkit-backdrop-filter:blur(12px) saturate(140%);backdrop-filter:blur(12px) saturate(140%);
border-top:1px solid var(--line)!important;box-shadow:inset 0 1px 0 var(--spec)}
/* the specimen tray keeps its hatch inside the glass */
article .blk-try{border-color:transparent}
article .blk-decoder{border-radius:12px}
/* the chapter's landmark: its number in the title block, large and faint, with a tabular mono coordinate above the title */
.sky[data-n]::before{content:attr(data-n) / "";position:absolute;z-index:-1;top:16px;right:max(8px,calc(50% - var(--col) / 2 - clamp(0px,4vw,64px)));
font:600 clamp(4.5rem,9vw,8.5rem)/.85 var(--disp);font-variant-numeric:lining-nums tabular-nums;letter-spacing:-.02em;color:var(--fg);opacity:.12;pointer-events:none}
.loc[data-c]::before{content:attr(data-c) " / " / "";color:var(--human)}
.loc[data-c] a::before{display:none}
.sky .in::after{content:"";display:block;height:28px;margin-top:20px;background:var(--mach);%MASK_WAVE%}
/* the first chapter opens with a drop cap */
main>article.first>p:first-of-type::first-letter{float:left;font:600 4.25em/.82 var(--disp);padding:.06em .12em 0 0;color:var(--human)}
/* reader's display controls: a spring-loaded switch, nothing stored */
.dspl{display:flex;flex-wrap:wrap;gap:8px;margin:4px 0 0;padding:0;border:0}
.bar .home{min-height:44px}
footer p a{display:inline-block;min-width:44px;text-align:center;padding:14px 3px;margin:-14px 0}
a.tel{display:inline-flex!important;align-items:center;justify-content:center;min-width:44px;min-height:44px;margin:-10px 0!important;padding:0 3px!important}
.by a{display:inline-block;padding:11px 0;margin:-11px 0}
@media (hover:hover) and (pointer:fine){.bar .home:hover{color:var(--mach)}.bar a.b:hover{background:color-mix(in srgb,var(--mach) 14%,transparent)}
.disc:hover,.mode button:hover{border-color:var(--human)!important;color:var(--human)!important}}
.dsp{margin:0 0 20px}.hero-l>.dsp{max-width:22rem}
.sw{display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:0 16px 0 10px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--fg);
font:600 .9375rem/1 var(--body);cursor:pointer;transition:border-color .2s ease,transform .35s var(--ease-spring)}
.sw .trk{position:relative;flex:none;width:38px;height:22px;border-radius:11px;background:var(--line);transition:background-color .25s ease}
.sw .trk::after{content:"";position:absolute;top:3px;left:3px;width:16px;height:16px;border-radius:50%;background:var(--fg2);transition:transform .45s var(--ease-spring),background-color .2s ease}
.sw[aria-pressed=true] .trk{background:color-mix(in srgb,var(--human) 38%,var(--line))}
.sw[aria-pressed=true] .trk::after{transform:translateX(16px);background:var(--human)}
@media (hover:hover) and (pointer:fine){.sw:hover{border-color:var(--human)}}
.sw:active{transform:scale(.97)}
/* the reward-timing comparator (built into the chapter on variable reward) */
.cad{margin:2.5rem 0;padding:16px 18px 18px}
.cad-t{margin:0 0 4px;font:600 1.25rem/1.3 var(--disp)}
.cad .cad-s{margin:0 0 12px;font-size:.9375rem;line-height:1.5;color:var(--fg2)}
.cad svg{display:block;width:100%;height:auto;overflow:hidden}
.cad .grid line{stroke:var(--line);stroke-width:1}
.cad .base{stroke:var(--fg2);stroke-width:1.2}
.cad .tr{fill:none;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;transition:clip-path .8s var(--ease-rv)}
.cad .tr-a{stroke:var(--mach)}.cad .tr-b{stroke:var(--human)}
.cad[data-m=steady] .tr-b,.cad[data-m=variable] .tr-a{clip-path:inset(0 100% 0 0)}
.cad[data-m=steady] .tr-a,.cad[data-m=variable] .tr-b{clip-path:inset(0 0 0 0)}
.cad .seg{display:flex;gap:8px;margin:12px 0 0}
.seg .lt-btn{flex:1 1 auto;border-color:var(--line);color:var(--fg)}
.seg .lt-btn[aria-pressed=true]{background:var(--mach);border-color:var(--mach);color:var(--bg)}
.seg .lt-btn.b[aria-pressed=true]{background:var(--human);border-color:var(--human);color:var(--onhuman)}
.cad .rd{margin:12px 0 0;font:400 .9375rem/1.6 var(--mono);letter-spacing:.14em;font-variant-numeric:tabular-nums;color:var(--fg)}
.cad .cap{margin:6px 0 0;font-size:1rem;line-height:1.55}
/* headlines unveil once, left to right: on load for the title, on entry for chapter headings. Visible by default; only
   a browser that can run the animation hides anything, and only for a moment */
@keyframes rv{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@media (prefers-reduced-motion:no-preference){
h1{animation:rv 1.1s var(--ease-rv) backwards}
@supports (animation-timeline:view()){main article>h2,main article .blk>h2{animation:rv linear both;animation-timeline:view();animation-range:entry 0% entry 55%;animation-timing-function:var(--ease-rv)}}}
html[data-calm] *,html[data-calm] *::before,html[data-calm] *::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
@media (forced-colors:active){.sky .in::after,.hero::after,.sec::before,main>article::after,.loopdiag .n,.loopdiag .you{background:CanvasText;forced-color-adjust:none}.loopdiag .o{stroke:CanvasText}
.sw .trk::after{background:CanvasText}.sw[aria-pressed=true] .trk{background:Highlight}.cta{border:2px solid CanvasText}body::before,body::after{display:none}}
@media print{body::before,body::after,.sky::before,.sky .in::after,.hero::after,.sec::before,.hero-r,.dspl,.cad,.loc::before{display:none!important}.cta{background:none;color:#000!important;border:1px solid #000}
main>article.first>p:first-of-type::first-letter{color:#000}}
"""
_G = [".rail", ".walk-bar", ".otp", ".stopat", "article .blk-summary", "article .blk-try", "article .blk-decoder", ".tele", ".cad"]
V7_CSS = V7_CSS.replace("%G%", ",".join(_G)).replace("%GH%", ",".join(g + ":hover" for g in _G))

CSS = (CSS + COVER_CSS + V7_CSS).replace("%LIGHT%", _vars(LIGHT)).replace("%DARKRULES%", _themed(_vars(DARK))).replace("%ACC_VARS%", _ACC_VARS) \
    .replace("%LEAVE_HOVER%", LEAVE_HOVER).replace("%GRAIN%", GRAIN) \
    .replace("%MASK_RING_WAVE%", MASK_RING_WAVE).replace("%MASK_WAVE%", MASK_WAVE) \
    .replace("%MASK_ARROW%", mask("arrow")).replace("%MASK_MARK%", MASK_MARK).replace("%MASK_SEARCH%", MASK_SEARCH) \
    .replace("%MASK_PRINT%", MASK_PRINT)
assert not re.search(r"%[A-Z_]{3,}%", CSS), "an unreplaced placeholder is left in the CSS"
# comments stay in this file, not in every page; no line break in the CSS above falls between two words
CSS = re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", CSS, flags=re.S))

# ---------------------------------------------------------------- the reader's tools: scripts that only add, never hide
# Nothing here stores anything, counts anything or leaves the page. Each tool builds itself from what is already in
# the HTML, so with scripts off the page reads the same: every step of a list is there, there is no stop mark to place,
# and a sheet prints with the chapter. Labels and announcements are the only words here.
# WALK: the headings whose ordered list describes how a mechanism runs, step by step (not instructions to follow, and
# never a safety list: steps to take in a crisis are never put behind a button).
WALK = ["what-happens-in-the-second-before-a-post-appears", "what-are-the-eight-stages-on-a-platform",
        "what-happens-in-those-milliseconds", "how-do-i-follow-the-money", "where-did-the-pause-go",
        "why-does-the-app-push-parlays-so-hard", "how-does-a-feed-change-what-you-like"]
_RING = ('<svg viewBox="0 0 44 44" aria-hidden="true" focusable="false"><circle class="rg" cx="22" cy="22" r="13"/>'
         '<circle class="dot" cx="22" cy="22" r="3.4"/></svg>')
EXTRA_JS = (r"""<script>
(function(){var D=document,H=D.documentElement;if(!D.querySelector||!D.body||![].forEach||!Element.prototype.closest||!D.body.classList)return;
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function btn(c,x){var b=el('button','lt-btn '+c,x);b.type='button';return b}
var live=el('p','sr');live.setAttribute('role','status');D.body.appendChild(live);
function say(t){live.textContent='';setTimeout(function(){live.textContent=t},60)}
var motion=!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
[].forEach.call(D.querySelectorAll('.tbl'),function(t){if(t.scrollWidth>t.clientWidth+1){t.tabIndex=0;t.setAttribute('role','region');t.setAttribute('aria-label','Table, scrolls sideways')}});
var art=D.querySelector('main>article');if(!art)return;
[].forEach.call(art.querySelectorAll('.dv-p>.dv:first-child .dv-t'),function(t){if(!/^[“"]/.test(t.textContent.trim()))t.classList.add('dv-desc')});
var WALK=%WALK%;
WALK.forEach(function(id){var h=D.getElementById(id);if(!h||h.parentNode!==art)return;var ol=h.nextElementSibling;
while(ol&&ol.tagName!=='OL'&&ol.tagName!=='H2')ol=ol.nextElementSibling;if(!ol||ol.tagName!=='OL')return;
var li=[].slice.call(ol.children),k=0;if(li.length<3)return;
var go=btn('walk-go','Step through it'),bar=el('div','walk-bar'),back=btn('walk-b','Back'),next=btn('walk-n','Next step'),all=btn('walk-a','Show all at once');
bar.setAttribute('role','group');bar.setAttribute('aria-label','Step through: '+h.textContent.trim());bar.hidden=true;
bar.appendChild(back);bar.appendChild(next);bar.appendChild(all);ol.parentNode.insertBefore(go,ol);ol.parentNode.insertBefore(bar,ol.nextSibling);
function show(){li.forEach(function(x,i){x.className=i===k?'on':'';if(i===k)x.setAttribute('aria-current','step');else x.removeAttribute('aria-current')});
back.setAttribute('aria-disabled',String(k===0));next.textContent=k===li.length-1?'Finish':'Next step';
var r=li[k].getBoundingClientRect();if(r.top<80||r.bottom>innerHeight-150)li[k].scrollIntoView({block:'center',behavior:motion?'smooth':'auto'});
say('Step '+(k+1)+' of the list. '+li[k].textContent.trim())}
function stop(t){ol.classList.remove('walking');li.forEach(function(x){x.className='';x.removeAttribute('aria-current')});bar.hidden=true;go.hidden=false;go.focus();say(t)}
go.onclick=function(){k=0;ol.classList.add('walking');bar.hidden=false;go.hidden=true;show();next.focus()};
back.onclick=function(){if(k>0){k--;show()}};
next.onclick=function(){if(k<li.length-1){k++;show()}else stop('That was the last step. All steps are shown.')};
all.onclick=function(){stop('All steps are shown.')}});
var hs=[].filter.call(art.children,function(x){return x.tagName==='H2'}),row=D.querySelector('.hrow');
if(row&&hs.length>2&&!D.querySelector('.callnow')){var d=el('details','stopat'),s=el('summary',0,'Pick a place to stop'),box=el('div','sa-in'),ul=el('ul'),mark=null;
box.appendChild(el('p',0,'Choose the last section you want to read now. A stop mark goes in the page after it. Nothing is saved: the mark is gone when you leave or reload.'));
hs.slice(0,-1).forEach(function(h,i){var b=el('button','sa-b','After “'+h.textContent.trim()+'”');b.type='button';b.onclick=function(){place(i)};var l=el('li');l.appendChild(b);ul.appendChild(l)});
box.appendChild(ul);d.appendChild(s);d.appendChild(box);row.appendChild(d);
function clear(){if(mark&&mark.parentNode)mark.parentNode.removeChild(mark);mark=null}
function place(i){clear();var t=hs[i].textContent.trim(),p=el('p'),rm=btn('sm-x','Remove this stop');mark=el('div','stopmark');mark.setAttribute('role','note');mark.setAttribute('aria-label','Your stop');
mark.innerHTML='%RING%';p.appendChild(el('b',0,'Your stop.'));p.appendChild(D.createTextNode(' You chose to stop after “'+t+'”.'));mark.appendChild(p);
rm.onclick=function(){clear();s.focus();say('Stop mark removed.')};mark.appendChild(rm);art.insertBefore(mark,hs[i+1]);d.open=false;s.focus();say('Stop mark placed after '+t+'.')}}
if(window.print){[].forEach.call(art.querySelectorAll('.blk-sheet'),function(sh){var b=btn('sh-print','Print this sheet');
b.onclick=function(){H.classList.add('print-one');sh.classList.add('printing');window.print()};sh.appendChild(b)});
addEventListener('afterprint',function(){H.classList.remove('print-one');[].forEach.call(D.querySelectorAll('.printing'),function(x){x.classList.remove('printing')})})}
})();
</script>""").replace("%WALK%", json.dumps(WALK)).replace("%RING%", _RING)

# ---------------------------------------------------------------- v7 page script: display controls, the pointer light, the first page's
# readout, the diagram's turn, and the reward-timing comparator. It stores nothing and sends nothing. With scripts off the
# controls, the readout values and the comparator are simply absent; every word of the book is in the markup.
_JS2 = r"""<script>
(function(){var D=document,H=D.documentElement;if(!D.querySelector||!window.matchMedia||!D.body||!D.body.classList)return;
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function mq(q){return matchMedia(q).matches}
var live=el('p','sr');live.setAttribute('role','status');D.body.appendChild(live);
function say(t){live.textContent='';setTimeout(function(){live.textContent=t},60)}
function still(){return H.hasAttribute('data-calm')||mq('(prefers-reduced-motion: reduce)')}
function surface(){return H.getAttribute('data-surface')||(mq('(prefers-color-scheme: dark)')?'instrument':'paper')}
function sw(label,on,fn){var b=el('button','sw'),t=el('span','trk');b.type='button';b.setAttribute('aria-pressed',String(on));t.setAttribute('aria-hidden','true');
b.appendChild(t);b.appendChild(D.createTextNode(label));b.onclick=function(){var v=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',String(v));fn(v);say(label+(v?' on.':' off.'))};return b}
var host=D.querySelector('.hrow')||D.querySelector('.hero-l .go');
if(host){var dd=el('details','stopat dsp'),ds=el('summary',0,'Display'),db=el('div','sa-in'),g=el('div','dspl');g.setAttribute('role','group');g.setAttribute('aria-label','Display');
g.appendChild(sw('Paper',surface()==='paper',function(v){H.setAttribute('data-surface',v?'paper':'instrument')}));
g.appendChild(sw('Large text',false,function(v){if(v)H.setAttribute('data-scale','large');else H.removeAttribute('data-scale')}));
g.appendChild(sw('Calm',mq('(prefers-reduced-motion: reduce)'),function(v){if(v)H.setAttribute('data-calm','');else H.removeAttribute('data-calm')}));
db.appendChild(g);dd.appendChild(ds);dd.appendChild(db);
if(host.classList.contains('hrow'))host.appendChild(dd);else host.parentNode.insertBefore(dd,host.nextSibling)}
var tl=D.querySelectorAll('[data-t]');
function readout(){var v={screen:innerWidth+' × '+innerHeight,lang:navigator.language||'not given',scheme:mq('(prefers-color-scheme: dark)')?'dark':'light',motion:mq('(prefers-reduced-motion: reduce)')?'reduced':'full'};
[].forEach.call(tl,function(e){e.textContent=v[e.getAttribute('data-t')]})}
if(tl.length){readout();var rt=0;addEventListener('resize',function(){if(!rt)rt=requestAnimationFrame(function(){rt=0;readout()})})}
if(mq('(hover: hover) and (pointer: fine)')){var SEL='.rail,.walk-bar,.otp,.stopat,.blk-summary,.blk-try,.blk-decoder,.tele,.cad',pm=0;
D.addEventListener('pointermove',function(e){var n=e.target.closest&&e.target.closest(SEL);if(!n||pm)return;pm=requestAnimationFrame(function(){pm=0;var r=n.getBoundingClientRect();
n.style.setProperty('--mx',(e.clientX-r.left)+'px');n.style.setProperty('--my',(e.clientY-r.top)+'px')})},{passive:true})}
var dg=D.querySelector('.loopdiag');
if(dg&&!still()){var rot=0,vel=0,last=scrollY,raf=0;
function tick(){rot+=vel;vel*=.92;dg.style.setProperty('--rot',rot.toFixed(2));if(Math.abs(vel)>.02&&!still())raf=requestAnimationFrame(tick);else raf=0}
addEventListener('scroll',function(){var y=scrollY,d=y-last;last=y;vel=Math.max(-6,Math.min(6,vel+d*.05));if(!raf&&!still())raf=requestAnimationFrame(tick)},{passive:true})}
if(/variable-reward(\.html)?\/?$/.test(location.pathname)){var art=D.querySelector('main>article'),anc=null;
if(art)[].forEach.call(art.children,function(p){if(!anc&&p.tagName==='P'&&/^The strongest version is the variable-ratio schedule/.test(p.textContent.trim()))anc=p});
if(anc){var N=20,W=600,A=[4,9,14,19],HA=[1,1,1,1],B=[2,3,11,16],HB=[.7,1,.55,.85],st=W/N;
function path(ix,hs){var d='M0 100',i,k,x;for(i=0;i<N;i++){k=ix.indexOf(i);if(k>-1){x=st*(i+.5);d+=' L'+(x-st*.3).toFixed(1)+' 100 L'+x.toFixed(1)+' '+(100-78*hs[k]).toFixed(1)+' L'+(x+st*.3).toFixed(1)+' 100'}}return d+' L'+W+' 100'}
function gaps(ix){var o=[],p=-1;ix.forEach(function(i){o.push(i-p);p=i});return o.join(' ')}
var ticks='',i;for(i=0;i<N;i++){ticks+='<line x1="'+(st*(i+.5)).toFixed(1)+'" y1="100" x2="'+(st*(i+.5)).toFixed(1)+'" y2="108"/>'}
var c=el('figure','cad');c.setAttribute('data-m','steady');
c.innerHTML='<p class="cad-t">Same payoffs, two schedules</p><p class="cad-s">An illustration, not data from any app. Twenty checks, four payoffs each time.</p>'
+'<svg viewBox="0 0 600 116" role="img" aria-label="Twenty checks in a row. Steady: a payoff on every fifth check."><g class="grid">'+ticks+'</g><line class="base" x1="0" y1="100" x2="600" y2="100"/>'
+'<path class="tr tr-a" d="'+path(A,HA)+'"/><path class="tr tr-b" d="'+path(B,HB)+'"/></svg>'
+'<div class="seg" role="group" aria-label="Schedule"></div><p class="rd"></p><p class="cap" aria-live="polite"></p>';
var seg=c.querySelector('.seg'),sv=c.querySelector('svg'),rd=c.querySelector('.rd'),cp=c.querySelector('.cap'),bs=el('button','lt-btn a','Steady'),bv=el('button','lt-btn b','Variable');
bs.type=bv.type='button';seg.appendChild(bs);seg.appendChild(bv);
function set(m){c.setAttribute('data-m',m);bs.setAttribute('aria-pressed',String(m==='steady'));bv.setAttribute('aria-pressed',String(m==='variable'));
var s=m==='steady';rd.textContent='CHECKS 20 · PAYOFFS 4 · GAPS '+gaps(s?A:B);
cp.textContent=s?'Steady: a payoff on every fifth check. You can see when the next one is due, so there is nothing to wait for in between.':'Variable: the same four payoffs, at checks you cannot predict. Any check might be the one.';
sv.setAttribute('aria-label','Twenty checks in a row. '+cp.textContent)}
bs.onclick=function(){set('steady')};bv.onclick=function(){set('variable')};set('steady');anc.parentNode.insertBefore(c,anc.nextSibling)}}
})();
</script>"""
EXTRA_JS = EXTRA_JS + _JS2

def POST(kind, slug, h):
    """Markup-only additions (no new words): the chapter's number and coordinate, as attributes the CSS draws."""
    if kind != "chapter" or slug not in CH:
        return h
    n = PARTS[CH[slug]["part"]]["chapters"].index(slug) + 1
    h = h.replace('<div class="sky" role="region"', f'<div class="sky" data-n="{n:02d}" role="region"', 1)
    h = h.replace('<p class="loc">', f'<p class="loc" data-c="CH.{n:02d}">', 1)
    if slug == ORDER[0]:
        h = h.replace("<article>", '<article class="first">', 1)
    return h


# ---------------------------------------------------------------- hooks the engine calls (scripts/book/build_book.py)
PROGRESS = False          # LO5: no scroll progress bar (the engine drops div.prog)
POSITION = False          # LO5: no "chapter k of n" position counter (the engine drops it from the location line)
# Leave is first in every page's tab order and is a real link: with scripts on it blanks the page (as How to use this
# book says); with scripts off it opens the National Weather Service, a page nobody looks at twice.
LEAVE_HREF = "https://www.weather.gov/"
LEAVE_FIRST = True
SEARCH_NOSCRIPT = (f'Search needs JavaScript, which is off in this browser. Every chapter is listed on '
                   f'<a href="{BASE}/contents">the contents page</a>, by part, with the question it answers.')
TELIFY_ALL = True         # the one-page book (all.html, for reading offline) gets the same tappable lines
ALL_UNIQUE_IDS = True     # the one-page book: each chapter's heading ids carry its slug, so no two share an id
OG_ALT = "The Loop by Shae Stovell: the machine that learns you. A free book on how apps and feeds hold attention"
HELP_SLUG = SAFETY
ABOUT_SLUG = "how-to-use-this-book"
WHOLE_DESC = True   # pass B, 13 Dec: meta descriptions in whole sentences, never cut with "…"
# pass B, 13 Dec: one line on the last page naming sibling books, plain links (no counters, nothing tracked)
HELP_FOOT = True   # owner, round 4 (13 Dec 2026): one small help line (911, 988, the DV hotline) in every page's footer
RELATED_LINE = ('If this book was useful, two others of mine go with it: <a href="https://noblefathercreations.com/fracture">The Fracture</a>, on where the money ends up, and <a href="https://noblefathercreations.com/fractal">The Fractal</a>, on the same manipulation pattern at every scale.')
ABOUT_LABEL = "How to use this book"
PRELOAD = ["fraunces-normal-latin", "public-sans-normal-latin", "plexmono-400"]
TERMS_SLUG, TERMS_NAME = "terms-and-who-coined-them", "Attention, algorithm and dark-pattern terms"
PARTS_HEADING = ("the-parts", "The parts")
CONTENTS_DESC = ("Every chapter of The Loop, a free book on how feeds, apps and ad systems are built to hold "
                 "attention, by part.")


def part_vars(part):
    """(theme colour, :root properties): v7 has one page accent (--mach) for every part; a part's own ink only colours its
    place in the contents list (part_accent), so nothing is added per page."""
    return LIGHT["bg"], ""


def part_accent(pid):
    """Used inline in the contents list (style="--pa:..."): a variable, so the dark paper gets its own ink."""
    return f"var(--a-{pid})"


# VERIFY BEFORE FREEZE: every number and service name below is to be checked on the service's own site and must match
# the safety chapter's own wording (content/loop-v2/00-start.md, "If it's happening right now"), which is where each of
# these seven lines and its digits were copied from on 12 December 2026.
# (main link, shown number, who it is for, optional second link, its label)
CALLS = [("tel:911", "911", "If you or someone else is in danger right now", None, None),
         ("tel:988", "988", "988 Suicide & Crisis Lifeline, if you’re thinking about not being here or worried about someone",
          "sms:988", "Text 988 instead"),
         ("sms:741741?body=HOME", "Text HOME to 741741", "Crisis Text Line, if texting is easier than talking", None, None),
         ("tel:+18664887386", "1-866-488-7386", "The Trevor Project, for LGBTQ+ young people",
          "sms:678678?body=START", "Text START to 678-678"),
         ("tel:+18008435678", "1-800-843-5678",
          "NCMEC CyberTipline: report a child being exploited online, or a threat to share an image of someone under 18", None, None),
         ("tel:+18448782274", "844-878-2274",
          "The Cyber Civil Rights Initiative’s Image Abuse Helpline, open 24 hours a day, for people in the US", None, None),
         ("tel:+18006973738", "1-800-MY-RESET",
          "The National Problem Gambling Helpline (1-800-697-3738), about your own betting or someone else’s",
          "sms:+18006973738", "Text 1-800-MY-RESET")]


def callnow(slug):
    if slug != SAFETY:
        return ""
    li = []
    for h, n, w, h2, l2 in CALLS:
        alt = f'<a class="alt" href="{h2}">{html.escape(l2)}</a>' if h2 else ""
        li.append(f'<li><a href="{h}"><b>{html.escape(n)}</b><span>{html.escape(w)}</span></a>{alt}</li>')
    return '<ul class="callnow" aria-label="Call or text now">' + "".join(li) + "</ul>"


def _ring(r, nodes, cls=""):
    return f'<circle class="o {cls}" cx="200" cy="200" r="{r}"/>' + "".join(
        f'<circle class="{k}" cx="{200 + r * _math.cos(_math.radians(a)):.1f}" cy="{200 + r * _math.sin(_math.radians(a)):.1f}" r="{rad}"/>'
        for a, k, rad in nodes)


# the loop as a diagram: three rings that turn with the reader's scroll speed (and rest when the scroll rests), four steps
DIAGRAM = ('<svg class="loopdiag" viewBox="0 0 400 400" role="img" aria-label="Diagram: four steps feed each other in a ring: '
           'watch, learn, predict, serve." focusable="false">'
           f'<g class="r r1">{_ring(168, [(a, "n", 4.5) for a in (20, 110, 200, 290)])}</g>'
           f'<g class="r r2">{_ring(138, [(65, "n", 3.5), (245, "n", 3.5)], "dash")}</g>'
           f'<g class="r r3">{_ring(108, [(150, "you", 6), (330, "n", 3.5)])}</g>'
           '<text x="200" y="24" text-anchor="middle">WATCH</text><text x="392" y="208" text-anchor="end">LEARN</text>'
           '<text x="200" y="392" text-anchor="middle">PREDICT</text><text x="8" y="208">SERVE</text></svg>')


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
    # LO9: what the book stores and what the site counts, said plainly. It must match how-to-use-this-book.
    body = (f'<div class="sky"><div class="hero"><div class="hero-l">'
            '<h1>The Loop</h1><p class="sub">The machine that learns you</p>'
            '<p class="q">How feeds, apps and ad systems are built to hold your attention, what that does to you, '
            'and what you can change. Explained by how the machine works, not by how scary it is.</p>'
            '<p class="stance">This book uses none of the tools it describes: no streaks, no progress bar, no badges, '
            'no saved place, nothing stored on your device.</p>'
            f'<p class="go"><a class="cta" href="{BASE}/{ORDER[0]}">Begin with the first chapter</a>'
            f'<a class="alt" href="{BASE}/contents">Contents</a></p>'
            '<div class="tele" aria-label="What this page can see about your device"><p class="tele-h">What this page can see</p>'
            '<dl><dt>Series</dt><dd>The Catalogue, Volume I</dd><dt>Screen</dt><dd data-t="screen">needs scripts</dd>'
            '<dt>Language</dt><dd data-t="lang">needs scripts</dd><dt>Colours</dt><dd data-t="scheme">needs scripts</dd>'
            '<dt>Motion</dt><dd data-t="motion">needs scripts</dd></dl>'
            '<p class="tele-n">Any page can read these. This one reads them here, shows them here, and keeps none.</p></div></div>'
            f'<div class="hero-r"><div class="stage">{DIAGRAM}<figure class="book"><div class="cov">'
            f'<img src="{BASE}/loop-480.webp" width="480" height="715" fetchpriority="high" decoding="async" '
            'alt="The Loop by Shae Stovell, book cover"></div></figure></div></div></div></div>\n<main id="text">'
            f'<div class="safe" role="note" aria-label="If it’s urgent">{safe}</div>'
            f'<section class="sec" aria-labelledby="st-h"><h2 id="st-h">Start here</h2>'
            '<p class="lede">No account and nothing to sign up for. The site counts visits anonymously; the book keeps no '
            'record of what you read.</p>'
            f'<ul class="where">{start_list}</ul></section>'
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="skip" for="q">Search the book</label>'
            '<input id="q" type="search" placeholder="why can’t I stop scrolling…" autocomplete="off" spellcheck="false"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            f'<p class="lede">{nparts.capitalize()} parts, then the back of the book. Every chapter stands alone, with its sources.</p>'
            f'{contents_list()}</section>'
            '<section class="sec updates" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            '<p class="lede"><b>v6 · December 2026.</b> A new look. A near-black page with a light Paper option, large chapter numbers, the cover on this page, '
            'and a small comparison of steady and unpredictable rewards in the chapter on variable reward. Under Display on every chapter: Paper, Large text and Calm, '
            'none of them saved. The words of the chapters are unchanged.</p>'
            f'<p class="lede"><b>v5.1 · 14 December 2026.</b> Every web address in the sources is now a link, and a new <a href="{BASE}/sources">Sources</a> page lists every source in the book with the chapters that use it. A new share picture for links.</p>'
            f'<p class="lede"><b>v5 · December 2026.</b> The remake. The book is rewritten for readers in the US, with EU '
            f'and UK rules named where they are the ones platforms follow, and reorganized into {nparts} parts, growing from '
            f'47 chapters to {len(ORDER)} pages, with every old address kept. New parts cover AI chatbots and feeds, kids and '
            'teens, and getting your data back. Rebuilt chapters open with a two-minute version and end with one small step; '
            'fast-moving facts are dated. The questions at the end of a chapter show their answers with a tap and keep no '
            'score. Same typefaces and colors, a light page as well as the dark one, and still nothing that counts, tracks '
            'or keeps score.</p>'
            '<p class="lede">New ways to read, none of them saved: pick a place to stop in any chapter and a stop mark goes '
            'there; step through how a feed ranks posts, how an ad auction runs and five other pieces of the machine, one '
            'step at a time; see an app’s own words set the way your phone shows them, with what they are doing underneath. '
            'Every crisis line in the book can be called or texted with one tap.</p>'
            '<p class="lede">v4 · 21 November 2026. Every chapter got its own page, with links to the matching patterns in '
            'the Pattern Decoder, and the book got its signed cover.</p>'
            f'<figure class="cv"><img src="{BASE}/cover.webp" width="720" height="1073" loading="lazy" decoding="async" '
            'alt="The Loop by Shae Stovell, book cover"><figcaption>The signed cover, from v4.</figcaption></figure>'
            '<p class="lede">v2 and v3 · August and September 2026. Fixes to the menu of other books.</p></section></main>')
    return frame(title="The Loop: A Free Book on How Apps and Algorithms Hold Your Attention", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")

SEARCH_PRIVATE = True     # 12 Dec design audit: the search box sends no words to a server (engine reads them after "#", then wipes them)
COUNT_ALL = True          # 12 Dec design audit: one counting rule everywhere (contents, index, share card): every chapter page in the plan
SEARCH_SEALED = True      # skills sweep, 12 Dec: the search page's box has no name (Enter with scripts off sends no words) and no spellcheck
HOUSE_VEIL = False        # skills sweep, 12 Dec: the house's page-change veil is hidden here, so its 190ms wait on every link goes too
