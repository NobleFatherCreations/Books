"""The Silence's skin: everything about this book that is its own (look, cover, crisis lines).

Loaded by scripts/book/build_book.py, which runs this file with the engine's names already defined (BASE, URL, S, SH,
html, re, ico, mask, telify, CH, ORDER, PLAN, PARTS, META, META_BODY, ROMAN, frame, contents_list, tools_list, OUT).
Text never lives here: words are in content/silence-v2/.

Design: "Low voice" (design pass of 12 December 2026, content/silence-v2/DESIGN-PASS.md), built on SI7/SI11's
"Slate, subtracted". The page speaks at the volume of a man saying it for the first time: clear at reading distance,
unremarkable across a room, because the reader's screen may be seen over his shoulder.
  - One family, Source Serif 4 (v4's BookSerif subsets, plus the fuller Source Serif 4 files for "$" and accented
    letters, loaded only on the pages that use them). Weight and size carry the hierarchy; no second face, no mono.
  - Quiet headlines: a chapter title is 26-32px, not a poster. The book's own name in the bar is body-sized.
  - Cool blue-grey paper (the v4 slate palette), light by default, the v4 dark slate when the device is dark.
  - Rules instead of boxes, and no thick side stripes: blocks are told apart by a line and a short label.
  - One mark of its own: the whole rest, a bar of silence written down. A short block hangs from the rule under every
    title and closes every chapter's text, in the part's ink. The book's subject is what goes unsaid; the rest is
    silence that has been counted and given its place.
  - Twelve part inks inside the blue-grey family, used for links, labels and the rest (all AA: check-contrast.py).
  - One warm note, and it means safety: Leave, the call-now list, the safety line and the safety page's links. The
    house seal is drawn flat and still in the page's own ink, so the only red on screen is the way out.
  - Leave comes first in every page's tab order and is a real link, so it still leaves with scripts off.
  - Sheets print on their own, without the book's name or address on the paper.
"""
import shutil as _shutil
from pathlib import Path as _Path
from urllib.parse import quote as _quote

BOOK = {
    "slug": "silence", "title": "The Silence", "version": "v5.2",
    "published": "2026-09-01",
    "description": ("A free US guide for men in coercive relationships: what abuse by a partner looks like, why it's so "
                    "hard to say, what help exists, the law, and what to do next."),
    "genre": ["Self-help", "Psychology", "Men's issues"],
    "about": ["Male victims of domestic abuse", "Abused men", "Coercive control", "Emotional abuse",
              "Abusive relationships", "Men's mental health"],
    "keywords": ["abused men", "male domestic abuse victim", "emotionally abusive wife", "coercive control men",
                 "men in abusive relationships", "domestic violence against men", "free book"],
    "notice_short": ("This is general information, not legal advice. It isn't therapy or medical advice either, and it doesn't replace a qualified professional. Laws differ by state. "
                     "If you're in danger right now, call 911."),
}

# The v4 slate palette, carried forward (library/silence/index.html), with dark fg2 lifted a step for AA on panels.
LIGHT = {"bg": "#edeef0", "panel": "#e3e5e8", "fg": "#1a1d21", "fg2": "#585f68", "line": "#cbcfd4",
         "warm": "#a3342b", "leave": "#a3342b", "leave-h": "#8e2c24"}
DARK = {"bg": "#14171a", "panel": "#1b1f23", "fg": "#dee1e4", "fg2": "#8c929a", "line": "#2e343a",
        "warm": "#e07a6e", "leave": "#c03c31", "leave-h": "#a3342b"}   # lifted in the dark so the button edge holds 3:1 on the night paper

# Part accents: [light-paper ink, dark-paper ink]. All cool (hue 156-266, saturation 8-38%), each >= 5.2:1 on both
# papers and panels of its mode. Neighbouring parts sit apart in hue; the frame (start, back) and the mirror are greys.
ACC = {
    "start": ("#4b5f76", "#7e98b5"),    # steel grey: the frame
    "i": ("#485c8b", "#8195c5"),        # slate blue: why nobody asked
    "ii": ("#366278", "#5b9dbe"),       # steel blue: what it looks like
    "iii": ("#5e5687", "#978fbf"),      # grey violet: why you haven't said anything
    "iv": ("#31646c", "#46a2b0"),       # teal grey: help and safety
    "v": ("#4d5996", "#8892c8"),        # dusk blue: police, courts and the law
    "vi": ("#37655f", "#4fa398"),       # sea grey: the people around you
    "vii": ("#685580", "#a18dbb"),      # heather: men the usual picture leaves out
    "viii": ("#575e66", "#8997a4"),     # plain grey: the mirror (no colour of its own)
    "ix": ("#3a6271", "#5e9eb5"),       # harbour blue: leaving and the children
    "x": ("#406456", "#5ea287"),        # sage grey: after
    "back": ("#545e6b", "#8897aa"),     # grey: the back of the book
}


SAFETY = "if-youre-not-safe-right-now"
CRISIS = {SAFETY}                                                       # no byline or share line
TEL_PAGES = {SAFETY, "outside-the-us", "what-help-exists", "the-service-that-turned-you-away", "your-safety-plan",
             "sex-as-currency", "when-it-was-sexual-assault", "violence-youre-not-allowed-to-name",
             "if-they-threaten-to-hurt-themselves", "the-police-call", "the-reversal", "if-you-were-the-one-arrested",
             "protective-orders-for-men", "if-a-protective-order-is-filed-against-you", "when-you-hit-back", "leaving",
             "when-leaving-doesnt-end-it", "custody-as-a-father", "military-and-veterans", "trans-men", "older-men",
             "teen-boys-and-young-men", "immigration-visas-and-status", "drinking-numbing-and-the-3am-thoughts",
             "the-children-as-leverage", "being-a-father-from-here", "shelters-for-men"}

# ---------------------------------------------------------------- fonts
# The v4 subsets (library/silence/f) cover plain text; the fuller Source Serif 4 files (OFL, the same family, from
# design/fractal2/redesign/v6/fonts) carry "$", "~", accented letters and typographic extras, and load only on a page
# that uses one of them. "©" is left out of the fuller range on purpose: it sits in every footer and would pull 52 KB
# onto every page for one character.
FONT_DIR = _Path(__file__).with_name("f")
FONT_FILES = ["bookserif-400-700-normal", "bookserif-400-700-italic", "bookserif-ext-normal", "bookserif-ext-italic"]


def _sync_fonts():
    """Make the build's f/ hold exactly this skin's fonts (copied from design/silence-v1/f, never fetched)."""
    dest = OUT / "f"
    dest.mkdir(parents=True, exist_ok=True)
    want = {f + ".woff2" for f in FONT_FILES}
    for name in want:
        src, dst = FONT_DIR / name, dest / name
        if not dst.exists() or dst.read_bytes() != src.read_bytes():
            _shutil.copyfile(src, dst)
    for old in dest.glob("*.woff2"):
        if old.name not in want:
            old.unlink()


_sync_fonts()

_BASE_RANGE = "U+20-23,U+25-7D,U+A7,U+B0,U+B7,U+2013-2014,U+2018-2019,U+201C-201D,U+2026,U+2190,U+2192"
_EXT_RANGE = ("U+24,U+7E,U+A0-A6,U+A8,U+AA-AF,U+B1-B6,U+B8-FF,U+2010,U+2012,U+2015,U+201A,U+201E,U+2020-2022,"
              "U+2025,U+2030,U+2032-2033,U+2039-203A,U+2122,U+2191,U+2193")


def _face(style, file, rng):
    return (f"@font-face{{font-family:'BookSerif';font-weight:400 700;font-style:{style};font-display:swap;"
            f"src:url({BASE}/f/{file}.woff2) format('woff2');unicode-range:{rng}}}")


FONTS = "".join([_face("normal", "bookserif-400-700-normal", _BASE_RANGE), _face("italic", "bookserif-400-700-italic", _BASE_RANGE),
                 _face("normal", "bookserif-ext-normal", _EXT_RANGE), _face("italic", "bookserif-ext-italic", _EXT_RANGE)])


def _vars(p):
    return ";".join(f"--{k}:{v}" for k, v in p.items())


def _mask_svg(paths):
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' "
           f"stroke-linecap='round' stroke-linejoin='round'>{paths.replace(chr(34), chr(39))}</svg>")
    return 'url("data:image/svg+xml,' + _quote(svg, safe="") + '")'


_SEARCH = _mask_svg('<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>')
_PRINT = ico("printer")

_ACC_VARS = (":root{" + ";".join(f"--a-{k}:{v[0]}" for k, v in ACC.items()) + "}"
             "@media (prefers-color-scheme:dark){:root{" + ";".join(f"--a-{k}:{v[1]}" for k, v in ACC.items()) + "}}")

# Plain braces below; the few computed values are dropped in by name at the end. Comments are stripped from the pages.
CSS = r"""
:root{color-scheme:light dark;%LIGHT%;--acc:#4b5f76;--col:34rem;
--body:'BookSerif',Charter,'Bitstream Charter',Georgia,serif;--disp:var(--body);--sans:var(--body);
--ease-out:cubic-bezier(.23,1,.32,1);--night:var(--bg)}
@media (prefers-color-scheme:dark){:root{%DARK%}}
%ACC_VARS%
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:72px;scroll-padding-bottom:88px}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.125rem/1.65 var(--body);text-rendering:optimizeLegibility;font-kerning:normal;overflow-x:hidden}
@media (min-width:700px){body{font-size:1.1875rem}}
a{color:var(--acc);text-underline-offset:.18em;text-decoration-thickness:1px}a:hover{text-decoration-thickness:2px}
:focus-visible{outline:2px solid var(--fg);outline-offset:3px;border-radius:2px}
.skip{position:absolute;left:-999px;top:0;background:var(--bg);color:var(--fg);padding:12px 16px;z-index:10000;border:1px solid var(--fg)}.skip:focus{left:8px;top:8px}
.sr{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
b,strong{font-weight:650}
/* the bar: the book's name at body size, Search, Help and Leave. Leave is first in the page and drawn at the right */
.bar{position:sticky;top:0;z-index:9000;display:flex;align-items:center;gap:8px;min-height:56px;padding:6px 60px 6px 12px;
padding-top:calc(6px + env(safe-area-inset-top,0px));background:var(--bg);border-bottom:1px solid var(--line)}
.bar .home{order:1;margin-right:auto;font:600 1rem/1 var(--body);color:var(--fg);text-decoration:none;padding:14px 4px;white-space:nowrap}
.bar a.b{order:2;display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:0 12px;border-radius:4px;
border:1px solid var(--line);background:transparent;color:var(--fg);font:600 .9375rem/1 var(--body);text-decoration:none}
.bar a.b:hover{border-color:var(--fg2)}
.bar .leave{order:3;display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:76px;padding:0 14px;border-radius:4px;cursor:pointer;
font:600 1rem/1 var(--body);text-decoration:none}
.bar .leave,.rail .leave,.dock .leave{background:var(--leave)!important;border:1px solid var(--leave)!important;color:#fff!important}
.bar .leave:hover,.rail .leave:hover,.dock .leave:hover{background:var(--leave-h)!important;border-color:var(--leave-h)!important}
@media (max-width:420px){.bar a.b[href$="/search"]{font-size:0;padding:0;width:44px}
.bar a.b[href$="/search"]::before{content:"";width:20px;height:20px;background:currentColor;%M_SEARCH%}}
@media (max-width:350px){.bar{gap:6px;padding-left:8px;padding-right:56px}.bar a.b{padding:0 8px}.bar .leave{min-width:64px;padding:0 10px}}
/* the house seal, drawn flat and still in the page's own ink (red here means the way out, nothing else) */
.nf-seal{top:calc(6px + env(safe-area-inset-top,0px))!important;bottom:auto!important;right:8px!important;width:44px!important;height:44px!important;
background:var(--bg)!important;border:1px solid var(--line)!important;color:var(--fg2)!important;box-shadow:none!important;text-shadow:none!important;
animation:none!important;transition:none!important;font:600 13px/1 var(--body)!important;letter-spacing:.04em!important}
.nf-seal:hover{transform:none!important;border-color:var(--fg2)!important;box-shadow:none!important;color:var(--fg)!important}
.nf-seal:focus-visible{outline:2px solid var(--fg)!important;outline-offset:2px!important}
::view-transition-old(root),::view-transition-new(root){animation:none!important}
.nf-veil,.nf-veil.nf-veil-out{opacity:0!important;animation:none!important;transition:none!important}
/* the title: a location line, the title at a speaking size, the reader's own question, then a rule with the rest under it */
.sky{padding:32px 16px 0}
.sky .in,.wrap{max-width:var(--col);margin:0 auto;position:relative}
.sky .in{padding-bottom:24px;border-bottom:1px solid var(--fg)}
.sky .in::after,article::after{content:"";background:var(--acc)}
.sky .in::after{position:absolute;left:0;bottom:-7px;width:32px;height:6px}
.loc{font-size:.875rem;line-height:1.45;color:var(--fg2);margin:0 0 16px}
.loc a{color:var(--acc);text-decoration:none;display:inline-block;padding:12px 0;margin:-12px 0}.loc a:hover{text-decoration:underline}
h1{font:600 clamp(1.625rem,1.45rem + .8vw,2rem)/1.2 var(--body);letter-spacing:-.005em;margin:0 0 12px;color:var(--fg);text-wrap:balance}
.q{font-style:normal;color:var(--fg2);margin:0;font-size:1.0625rem;line-height:1.5}
main{padding:0 16px 64px}
/* the short answer: the first thing under the rule, a step above body size, no box */
.short{max-width:var(--col);margin:32px auto 16px;padding:0 0 24px;border-bottom:1px solid var(--line)}
.short .lab{font-size:.875rem;font-weight:650;color:var(--acc);margin:0 0 8px}
.short p{margin:0;font-size:1.1875rem;line-height:1.6}
.notice{max-width:var(--col);margin:0 auto 32px;font-size:.875rem;line-height:1.5;color:var(--fg2)}
article{max-width:var(--col);margin:0 auto}
article::after{display:block;height:7px;margin-top:48px;background:linear-gradient(var(--line),var(--line)) 0 0/100% 1px no-repeat,linear-gradient(var(--acc),var(--acc)) 0 1px/32px 6px no-repeat}
article h2{font:600 1.375rem/1.3 var(--body);margin:2.2em 0 .5em;color:var(--fg);text-wrap:balance;scroll-margin-top:72px}
article h3{font:650 1.1875rem/1.35 var(--body);margin:1.8em 0 .4em}
article p{margin:0 0 1.1em}
article ul,article ol{padding-left:1.3em;margin:0 0 1.2em}article li{margin:.4em 0}
ul.checks{list-style:none;padding:0}ul.checks li{margin:0;border-bottom:1px solid var(--line)}
blockquote{margin:1.6em 0;padding:0}
blockquote.pull,article .blk-pull{border-left:1px solid var(--acc);padding:4px 0 4px 20px;font:500 1.25rem/1.5 var(--body);color:var(--fg)}
blockquote.pull p,article .blk-pull p{margin:0 0 .5em}blockquote.pull p:last-child,article .blk-pull p:last-child{margin:0}
blockquote.say{border-left:1px solid var(--fg);padding:2px 0 2px 20px}
blockquote.say p{margin:.3em 0}blockquote.say strong{color:var(--acc);font-size:.95rem}
.tbl{overflow-x:auto;margin:1.4em 0;border-top:1px solid var(--fg)}
table{border-collapse:collapse;width:100%;font-size:1rem;line-height:1.45}th,td{text-align:left;vertical-align:top;padding:10px 8px;border-bottom:1px solid var(--line)}
th{font-weight:650;font-size:.875rem;color:var(--fg2)}
details.sources{max-width:var(--col);margin:3em auto 0;border-top:1px solid var(--fg);padding-top:8px;font-size:1rem}
details.sources summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:650;color:var(--fg2);list-style:none}
details.sources summary::-webkit-details-marker{display:none}
details.sources summary::before{content:"\25b8";display:inline-block;margin-right:10px}details.sources[open] summary::before{transform:rotate(90deg)}
details.sources ul{color:var(--fg2);padding-left:1.2em}details.sources li{margin:.4em 0;overflow-wrap:anywhere}
.next{max-width:var(--col);margin:48px auto 0}
.next h2{font:650 .9375rem/1.3 var(--body);color:var(--fg2);margin:0 0 8px}
.next ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.next a{display:block;padding:14px 0;text-decoration:none;color:var(--fg);border-bottom:1px solid var(--line);font-weight:600;line-height:1.35}
.next a small{display:block;font-size:.875rem;font-weight:600;color:var(--acc);margin-bottom:2px}
.next a:hover{color:var(--acc)}
.end{max-width:var(--col)!important}
.byline{max-width:var(--col);margin:32px auto 8px;font-size:.875rem;color:var(--fg2)}
footer{border-top:1px solid var(--line);padding:32px 16px 96px;font-size:.9375rem;line-height:1.55;color:var(--fg2);background:var(--bg)}
footer .wrap p{margin:0 0 12px}footer nav{display:flex;flex-wrap:wrap;gap:0 20px}footer nav a{display:inline-flex;min-height:44px;align-items:center}
@media (max-width:420px){body{font-size:1.0625rem}}
a.tel{white-space:nowrap;font-weight:600;display:inline-block;padding:8px 2px;margin:-8px 0}
a,.bar a.b,.where a,.next a,.dv-copy,.sv-print{transition:color .2s ease,background-color .2s ease,border-color .2s ease}
@media (prefers-reduced-motion:no-preference){button:active,.bar a.b:active,.bar .leave:active{transform:scale(.98);transition:transform .1s ease}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important}}
/* the call-now list on the safety page: the book's one warm note, large and calm, a full hairline (no thick stripe) */
.callnow{list-style:none;max-width:var(--col);margin:32px auto 8px;padding:0;display:grid;grid-template-columns:1fr;gap:8px}
@media (min-width:560px){.callnow{grid-template-columns:1fr 1fr}}
.callnow a{display:flex;flex-direction:column;justify-content:center;gap:2px;min-height:72px;padding:12px 16px;border:1px solid var(--warm);
border-radius:4px;color:var(--fg);text-decoration:none;font-size:.9375rem;line-height:1.3}
.callnow b{font:700 1.375rem/1.15 var(--body);color:var(--warm)}
.callnow a:hover{background:var(--panel)}
body:has(.callnow){--acc:var(--warm)}
""" + SH.SHELL_CSS + r"""
/* shell chrome on this book's paper (the shell's defaults assume a dark page) */
.by{color:var(--fg2)!important;font-size:.875rem;margin:16px 0 0}.by a{color:var(--fg)!important}
.sky:has(.hrow){padding-bottom:0}
.mode{background:transparent!important;border:1px solid var(--line)!important;border-radius:6px!important}
.mode button,.disc{color:var(--fg)!important;font-weight:600;border-radius:4px!important}
.mode button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.disc{background:transparent!important;border:1px solid var(--line)!important}
.disc[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.otp{background:transparent!important;border:1px solid var(--line)!important;border-radius:6px!important}
.otp summary{color:var(--fg)!important}.otp a{color:var(--fg2)!important;border-top-color:var(--line)!important}.otp a:hover{color:var(--fg)!important}
.otp summary::before{transition:none!important}
.prog{height:2px!important}.prog i{background:var(--acc)!important}
.share button{color:var(--acc)}
.rail{background:var(--bg)!important;border:1px solid var(--line)!important;border-radius:6px!important}
.rail .r-t{font:600 1.0625rem/1.3 var(--body)!important;color:var(--fg)!important}
.rail ol a{color:var(--fg2)!important}.rail ol a:hover{color:var(--fg)!important}.rail .r-loc a{color:var(--acc)!important}
.rail .leave{box-shadow:0 -12px 12px var(--bg)!important;border-radius:4px!important;font-family:var(--body)!important}
@media (min-width:1100px){.rail{right:calc(50% + var(--col) / 2 + 32px)!important;width:min(240px,calc(50vw - var(--col) / 2 - 48px))!important}}
.dock{background:var(--bg)!important;border-top:1px solid var(--line)!important}
.dock a,.dock button:not(.leave){background:transparent!important;color:var(--fg)!important;border:1px solid var(--line)!important;border-radius:4px!important}
.dock button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important;border-color:var(--fg)!important}
.dock .leave{border-radius:4px!important}
footer .disc{color:var(--fg2)!important}
/* contents and the one-page book: the engine writes a white heading inline for a dark page */
.wrap h2[style],section>h2[style]{font:600 1.375rem/1.3 var(--body)!important;color:var(--fg)!important}
section>h2[style]{font-size:1.625rem!important;padding-top:24px;border-top:1px solid var(--fg)}
/* ---------------------------------------------------------------- blocks: told apart by a rule and a short label */
article .blk{margin:2.5rem 0;position:relative}
article .blk h2{font:600 1.1875rem/1.35 var(--body);color:var(--fg);margin:0 0 .5em;scroll-margin-top:72px}
article .blk>:last-child{margin-bottom:0}
.blk-scene::before,.blk-sort::before,.blk-try::before,.blk-sheet::before,.blk-warn::before{display:block;font:650 .875rem/1.35 var(--body);margin:0 0 8px}
/* the two-minute version: between a full rule and a hairline. Its own heading is the label */
article .blk-summary{border-top:1px solid var(--fg);border-bottom:1px solid var(--line);padding:12px 0 16px;margin-top:0}
article .blk-summary h2{font-size:.875rem;color:var(--acc);margin:0 0 4px;font-weight:650}
article .blk-summary ul{margin:0;padding-left:1.1em}article .blk-summary li{margin:.5em 0}
article .blk-summary li:last-child{font-weight:600}
/* the scene: hangs off a hairline; its first line ("Not a real person. A real pattern.") is the label */
article .blk-scene{border-left:1px solid var(--fg2);padding:2px 0 2px 20px}
article .blk-scene>p:first-child{font-size:.875rem;font-weight:650;color:var(--fg2);margin:0 0 10px}
article .blk-scene>p:first-child em{font-style:normal}
/* the decoder: three ruled fields; each field names itself, so the block needs no label of its own */
article .blk-decoder{border-top:1px solid var(--fg);padding-top:4px}
.dv-p{display:flex;flex-direction:column}
article .dv{margin:0;max-width:none;padding:12px 0;border-bottom:1px solid var(--line)}
.dv-l,.dv-t{display:block}
.dv-l{font-size:.875rem;font-weight:650;color:var(--fg2);margin:0 0 4px}
.dv-say .dv-t{font-style:italic}
article .dv-reply{border-bottom:0;border-top:1px solid var(--acc);margin-top:-1px}.dv-reply .dv-l{color:var(--acc)}.dv-reply .dv-t{font-weight:500}
.dv-h{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 4px}.dv-h .dv-l{margin:0}
.dv-copy,.sv-print{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;min-width:44px;cursor:pointer;font:600 .9375rem/1 var(--body);
flex:none;padding:0 14px;border-radius:4px;border:1px solid var(--acc);background:transparent;color:var(--acc)}
.dv-copy::before,.sv-print::before{content:"";width:16px;height:16px;background:currentColor}
.dv-copy::before{%M_COPY%}.sv-print::before{%M_PRINT%}
.dv-copy:hover,.sv-print:hover{background:var(--acc);color:var(--bg)}
/* recall: a plain ruled list; each answer stays behind a tap */
article .blk-sort{border-top:1px solid var(--fg);padding-top:10px}
.blk-sort::before{content:"Try each one before you look";color:var(--fg2)}
ul.sort{list-style:none;margin:0;padding:0;counter-reset:q}
ul.sort li{counter-increment:q;border-bottom:1px solid var(--line);margin:0}
ul.sort summary{cursor:pointer;list-style:none;display:flex;gap:12px;align-items:flex-start;min-height:48px;padding:12px 0;font-weight:600}
ul.sort summary::-webkit-details-marker{display:none}
ul.sort summary::before{content:counter(q);font-variant-numeric:tabular-nums;color:var(--acc);flex:none;width:1.4em}
ul.sort summary::after{content:"Show";margin-left:auto;flex:none;font-size:.875rem;color:var(--fg2);padding-top:.15em}
ul.sort details[open] summary::after{content:"Hide"}
ul.sort details p{margin:0 0 14px calc(1.4em + 12px);padding:0 0 0 14px;border-left:1px solid var(--acc)}
/* try this: one small step, under a rule in the part's ink */
article .blk-try{border-top:2px solid var(--acc);padding-top:12px}
.blk-try::before{content:"Try this: " attr(data-arg);color:var(--acc)}
.blk-try:not([data-arg])::before{content:"Try this"}
/* what's argued: said plainly between two rules, in ink, no alarm colour (in this book every warn block is a debate) */
article .blk-warn{border-top:1px solid var(--fg);border-bottom:1px solid var(--line);padding:12px 0 14px}
.blk-warn[data-arg]::before{content:attr(data-arg);color:var(--fg)}
/* bridge: a door to another book in the library */
article .blk-bridge{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:14px 0 14px 32px}
.blk-bridge::before{content:"";position:absolute;left:0;top:18px;width:18px;height:18px;background:var(--fg2);%M_ARROW%}
article .blk-bridge a{font-weight:600}
/* sheet: cut out along the dashes, named by its own title, prints alone */
article .blk-sheet{border:1px dashed var(--fg2);border-radius:2px;padding:16px 18px 12px}
.blk-sheet::before{content:"To print";color:var(--fg2)}
.blk-sheet[data-arg]:not(:has(>h2:first-child))::before{content:attr(data-arg);color:var(--fg);font-size:1.0625rem}
article .blk-sheet h2{font-size:1.1875rem;margin:1em 0 .3em}article .blk-sheet h2:first-of-type{margin-top:.2em}
article .blk-sheet li{line-height:1.9}
.sv-acts{display:flex;flex-wrap:wrap;align-items:center;gap:8px 16px;margin:16px 0 4px;padding-top:12px;border-top:1px solid var(--line)}
.sv-note{margin:0!important;flex:1 1 14rem;font-size:.875rem;line-height:1.45;color:var(--fg2)}
/* Just the steps: the short answer, the two-minute version, the plan, the decoder, warnings, sheets, lists, tables, safety links */
.steps article>:not(.blk-summary):not(.blk-try):not(.blk-decoder):not(.blk-warn):not(.blk-sheet):not(ul):not(ol):not(.tbl):not(h2:has(+ul,+ol,+.tbl)):not(p:has(a.tel,a[href$="/if-youre-not-safe-right-now"])),
.steps details.sources{display:none}
@media (forced-colors:active){.sky .in::after,article::after{background:CanvasText}.dv-copy::before,.sv-print::before,.blk-bridge::before{background:ButtonText}}
@media print{@page{margin:16mm}html{background:#fff;color-scheme:light}body{background:#fff;color:#000;font-size:11.5pt}
:root,body{--fg:#000!important;--fg2:#333!important;--line:#999!important;--acc:#000!important;--warm:#000!important;--bg:#fff!important}
.bar,.nf-seal,#nf-chrome,.next,footer nav,.skip,.prog,.rail,.dock,.tools,.otp,.share,.dv-copy,.sv-acts,footer .disc,.hrow,.end,.sr{display:none!important}
.sky{padding:0}.sky .in{border-color:#000}a{color:#000}article a[href^="http"]::after{content:" (" attr(href) ")";font-size:.85em}
article .blk-sheet{border-color:#000;break-before:page;break-after:page}article .blk{break-inside:avoid}
article .blk-sheet ul{list-style:none;padding:0}article .blk-sheet ul li{margin:0;padding:6px 0 26px;border-bottom:1px solid #999}
ul.sort details>*{display:block!important}ul.sort summary::after{display:none}
.callnow a{border-color:#000}h1,h2,h3{break-after:avoid}
html.print-one body{padding:14mm 16mm}
html.print-one .sky,html.print-one footer,html.print-one .callnow,html.print-one .short,html.print-one .notice,html.print-one details.sources,html.print-one main>:not(article){display:none!important}
html.print-one main{padding:0}html.print-one article::after{display:none}
html.print-one article>:not(.printing){display:none!important}
html.print-one article .blk-sheet.printing{border:0;padding:0;margin:0;break-before:auto;break-after:auto}}
"""

COVER_CSS = r"""
.cover{max-width:var(--col);margin:0 auto}
.cover h1{font-size:clamp(2.25rem,1.8rem + 2vw,3rem);line-height:1.05;letter-spacing:-.015em;margin:0 0 8px}
.cover .sub{font-size:1.125rem;font-weight:600;color:var(--fg);margin:0 0 16px}
.cover .q{margin:0 0 8px}
.cover .stance{font-size:.9375rem;color:var(--fg2);margin:0}
.safe{max-width:var(--col);margin:32px auto 40px;border-top:1px solid var(--warm);border-bottom:1px solid var(--warm);padding:12px 0;font-size:1rem;line-height:1.6}
.safe a{color:var(--warm);font-weight:600}
.sec{max-width:var(--col);margin:0 auto 48px}
.sec>h2{font:600 1.375rem/1.3 var(--body);color:var(--fg);margin:0 0 8px}
.sec>p.lede,.lede{color:var(--fg2);margin:0 0 16px}
.where{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.where a{display:flex;align-items:center;min-height:52px;padding:12px 0;border-bottom:1px solid var(--line);color:var(--fg);text-decoration:none;font-weight:600;line-height:1.3}
.where a:hover{color:var(--acc)}
.doors a{justify-content:space-between;gap:16px}
.doors a::after{content:"";flex:none;width:16px;height:16px;background:var(--fg2);%M_ARROW%}
.doors a:hover::after{background:var(--acc)}
.also{margin:16px 0 0!important}
form.find{display:flex;gap:8px}form.find input{flex:1;min-width:0;min-height:48px;padding:0 14px;border-radius:4px;border:1px solid var(--fg2);background:var(--bg);color:var(--fg);font:1.0625rem var(--body)}
form.find input::placeholder{color:var(--fg2);opacity:1}
form.find button{min-height:48px;padding:0 18px;border-radius:4px;border:1px solid var(--fg);background:var(--fg);color:var(--bg);font:600 1rem var(--body);cursor:pointer}
.path{list-style:none;margin:0;padding:0}
.path>li{margin:0 0 40px}
.path h3{font:600 1.25rem/1.3 var(--body);margin:0;color:var(--fg);padding-bottom:10px;border-bottom:1px solid var(--fg)}
.path h3 small{display:inline;font-size:.875rem;font-weight:650;letter-spacing:.04em;color:var(--pa);margin:0 .6em 0 0}
.path ol{list-style:none;margin:0;padding:0;counter-reset:c}.path ol li{counter-increment:c;border-bottom:1px solid var(--line)}
.path ol a{display:grid;grid-template-columns:2em 1fr;column-gap:8px;padding:12px 0;text-decoration:none;color:var(--fg)}
.path ol a::before{content:counter(c);grid-row:1 / span 2;font-variant-numeric:tabular-nums;color:var(--fg2);font-size:.9375rem;padding-top:.1em}
.path ol a span{color:var(--fg2);font-size:.9375rem;line-height:1.45}.path ol a b{font-weight:600;line-height:1.35}
.path ol a:hover b{color:var(--pa)}
#part-back>h3>small{display:none}                   /* the back of the book is not a numbered part */
.results{list-style:none;padding:0;margin:20px 0 0}.results li{border-top:1px solid var(--line)}.results a{display:block;padding:12px 0;text-decoration:none;color:var(--fg)}
.results a span{display:block;color:var(--fg2);font-size:.9375rem}
.art{float:right;width:96px;margin:4px 0 12px 20px}.art img{display:block;width:100%;height:auto;border-radius:2px}
@media (min-width:600px){.art{width:128px}}
#updates::after{content:"";display:block;clear:both}
@media print{.art{display:none}}
"""

_ICONS = {"search": _SEARCH, "print": _PRINT, "copy": ico("copy"), "arrow": ico("arrow")}   # each data URL once, as a variable
CSS = (CSS + COVER_CSS).replace("%LIGHT%", _vars(LIGHT) + ";" + ";".join(f"--m-{k}:{v}" for k, v in _ICONS.items())) \
    .replace("%DARK%", _vars(DARK)).replace("%ACC_VARS%", _ACC_VARS)
for _k in _ICONS:
    CSS = CSS.replace(f"%M_{_k.upper()}%", f"-webkit-mask:var(--m-{_k}) center/contain no-repeat;mask:var(--m-{_k}) center/contain no-repeat;")
# comments stay in this file, not in every page
CSS = re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", CSS, flags=re.S))

# ---------------------------------------------------------------- the reader's tools: scripts that only add, never hide
# Nothing here stores anything. A sheet prints alone: the page's title is blanked while it prints and the browser's
# own margins (where it writes the title and address) are set to none, then both are put back.
EXTRA_JS = r"""<script>
(function(){var D=document,H=D.documentElement;if(!D.querySelectorAll||!D.body)return;
var live=D.createElement('p');live.className='sr';live.setAttribute('role','status');D.body.appendChild(live);
function say(t){live.textContent='';setTimeout(function(){live.textContent=t},60)}
D.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.dv-copy');if(b)setTimeout(function(){if(b.textContent==='Copied')say('Reply copied.')},300)});
if(!window.print)return;
var st=null,t0=D.title;
function unprint(){if(!H.classList.contains('print-one'))return;H.classList.remove('print-one');
[].forEach.call(D.querySelectorAll('.printing'),function(x){x.classList.remove('printing')});if(st&&st.parentNode)st.parentNode.removeChild(st);st=null;D.title=t0}
addEventListener('afterprint',unprint);D.addEventListener('pointerdown',unprint);
[].forEach.call(D.querySelectorAll('article .blk-sheet'),function(sh){
var a=D.createElement('div');a.className='sv-acts';
var b=D.createElement('button');b.type='button';b.className='sv-print';b.textContent='Print this sheet';
var n=D.createElement('p');n.className='sv-note';n.textContent='Prints this sheet alone. The book’s name and web address stay off the paper.';
b.onclick=function(){unprint();t0=D.title;H.classList.add('print-one');sh.classList.add('printing');
st=D.createElement('style');st.textContent='@page{margin:0}';D.head.appendChild(st);D.title=' ';window.print();say('Print dialog opened for this sheet.')};
a.appendChild(b);a.appendChild(n);sh.appendChild(a)});
})();
</script>"""

# ---------------------------------------------------------------- hooks the engine calls (scripts/book/build_book.py)
OG_ALT = "The Silence by Shae Stovell, a free book for men in coercive relationships"
HELP_SLUG = SAFETY
ABOUT_SLUG = "how-to-use-this-book"
WHOLE_DESC = True   # pass B, 13 Dec: meta descriptions in whole sentences, never cut with "…"
# pass B, 13 Dec: one line on the last page naming sibling books, plain links (no counters, nothing tracked)
HELP_FOOT = True   # owner, round 4 (13 Dec 2026): one small help line (911, 988, the DV hotline) in every page's footer
RELATED_LINE = ('Two other books of mine go with this one: <a href="https://noblefathercreations.com/longafter">The Long After</a>, for what happens once you have left, and <a href="https://noblefathercreations.com/scale">The Weighing</a>, for telling abuse from an ordinary bad stretch.')
ABOUT_LABEL = "How to use this book"
PRELOAD = ["bookserif-400-700-normal"]
TERMS_SLUG, TERMS_NAME = "terms-and-who-coined-them", "Coercive control and abuse terms"
PARTS_HEADING = ("the-parts", "The parts")
CONTENTS_DESC = "Every chapter of The Silence, a free US guide for men in coercive relationships, by part."
# Leave is first in every page's tab order and is a real link: with scripts on it blanks the page (as How to use this
# book says); with scripts off it opens the National Weather Service, a page nobody looks at twice.
LEAVE_HREF = "https://www.weather.gov/"
LEAVE_FIRST = True
SEARCH_NOSCRIPT = (f'Search needs JavaScript, which is off in this browser. Every chapter is listed on '
                   f'<a href="{BASE}/contents">the contents page</a>, by part, with the question it answers.')
ALL_UNIQUE_IDS = True
TELIFY_ALL = True         # design-stage audit, 12 Dec 2026: the one-page book's hotline numbers were plain text


def part_vars(part):
    """(theme colour, :root properties): the paper never changes; the part's ink sets --acc."""
    light, dark = ACC.get(part, ACC["start"])
    return LIGHT["bg"], (f":root{{--acc:{light}}}"
                         f"@media (prefers-color-scheme:dark){{:root{{--acc:{dark}}}}}")


def part_accent(pid):
    """Used inline in the contents list (style="--pa:..."): a variable, so the dark paper gets its own ink."""
    return f"var(--a-{pid})"


CALLS = [("tel:911", "911", "If you’re in danger right now"),
         ("tel:18007997233", "1-800-799-7233", "National Domestic Violence Hotline. It serves men too."),
         ("sms:88788?body=START", "Text START to 88788", "The same hotline, by text"),
         ("tel:988", "988", "Call or text if you’re thinking about not being here")]


def callnow(slug):
    if slug != SAFETY:
        return ""
    return ('<ul class="callnow" aria-label="Call or text now">'
            + "".join(f'<li><a href="{h}"><b>{n}</b><span>{w}</span></a></li>' for h, n, w in CALLS) + "</ul>")


ROUTER = "where-are-you-right-now"


def doors():
    """The router page's own questions ("Is something happening tonight?" ...), each a link to its section."""
    out = []
    for head in re.findall(r"^## (.+)$", META_BODY.get(ROUTER, ""), re.M):
        if head.strip().lower() in ("the two-minute version", "the book on one card", "sources"):
            continue
        out.append(f'<li><a href="{BASE}/{ROUTER}#{S.slugify(head.strip(), 60)}">{html.escape(smart(head.strip()))}</a></li>')
    return "".join(out)


def index_html():
    body_parts = [p["id"] for p in PLAN["parts"] if p["id"] not in ("start", "back", "tools")]
    n = sum(1 for c in PLAN["chapters"] if c["part"] in body_parts)
    n_back = len(PARTS["back"]["chapters"]) if "back" in PARTS else 0
    words = {2: "two", 3: "three", 4: "four", 10: "ten", 11: "eleven", 12: "twelve", 9: "nine", 8: "eight"}
    nparts = words.get(len(body_parts), str(len(body_parts)))
    graph = [dict(S.book_node(BOOK, [CH[s] for s in ORDER]), **{"mainEntityOfPage": URL}),
             {"@type": "WebPage", "@id": URL, "url": URL, "name": "The Silence: A Free Book for Men in Abusive Relationships (US)",
              "description": BOOK["description"], "inLanguage": "en", "about": {"@id": URL + "#book"},
              "dateModified": S.TODAY, "isAccessibleForFree": True, "license": S.LICENSE_URL}, S.PERSON, S.ORG]
    safe = telify("If you’re in danger right now, call 911. The National Domestic Violence Hotline serves men too: call "
                  "1-800-799-7233 or text START to 88788. If you’re thinking about not being here, call or text 988.")
    body = ('<div class="sky"><div class="in"><div class="cover"><h1>The Silence</h1><p class="sub">For men in coercive relationships</p>'
            '<p class="q">It believes you first. Then it tries to be useful: what this looks like, what help exists, and what to do next.</p>'
            '<p class="stance">It sits beside the library’s book for women, not instead of it.</p></div></div></div>\n<main id="text">'
            f'<p class="safe">{safe} <a href="{BASE}/{SAFETY}">If you’re not safe right now</a>. '
            'The <b>Leave</b> button at the top clears this page, and so does pressing Escape twice.</p>'
            f'<section class="sec" aria-labelledby="st-h"><h2 id="st-h">Start where you are</h2>'
            '<p class="lede">Pick the question closest to this week. Each one opens the two or three chapters that help most. '
            'Nothing to sign up for, nothing stored on this device, nothing that keeps score.</p>'
            f'<ul class="where doors">{doors()}</ul>'
            f'<p class="lede also">New here? Read <a href="{BASE}/how-to-use-this-book">How to use this book</a>. '
            f'Short on time? <a href="{BASE}/{ROUTER}#the-book-on-one-card">The book on one card</a>. '
            f'Not in the US? <a href="{BASE}/outside-the-us">Outside the US</a> has your country’s lines.</p></section>'
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="sr" for="q">Search the book</label>'
            '<input id="q" type="search" placeholder="Type it the way you’d say it" autocomplete="off" spellcheck="false"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            f'<p class="lede">{len(PLAN["chapters"])} chapters: {words.get(len(PARTS["start"]["chapters"]), len(PARTS["start"]["chapters"]))} to start, {n} in {nparts} parts, then {words.get(n_back, n_back)} at the back of the book. '
            'Every chapter stands alone, with its sources.</p>'
            f'{contents_list()}</section>'
            '<section class="sec" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            f'<figure class="art"><img src="{BASE}/cover.webp" width="720" height="1073" loading="lazy" decoding="async" '
            'alt="The Silence by Shae Stovell, book cover"></figure>'
            '<p class="lede"><b>v5.2 \u00b7 18 December 2026.</b> Removed all analytics. Nothing on this site counts visits any more, and no page loads anything from another company’s server.</p>'
            f'<p class="lede"><b>v5.1 · 14 December 2026.</b> Every web address in the sources is now a link, and a new <a href="{BASE}/sources">Sources</a> page lists every source in the book with the chapters that use it. A new share picture for links.</p>'
            f'<p class="lede"><b>v5 · December 2026.</b> Rewritten for US readers and expanded to {len(PLAN["chapters"])} chapters: '
            'every legal line names federal law or the state it means, each chapter opens with a two-minute version and ends with '
            'one small step, replies you can copy, questions to check yourself, printable sheets, links to the matching patterns '
            'in the Pattern Decoder, and a light page as well as the dark one. The look is quieter still: smaller headlines, '
            'Leave first on every page, and sheets that print on their own without the book’s name.</p>'
            '<p class="lede">v4 · 21 November 2026. Every chapter got its own page, with links to the Pattern Decoder.</p>'
            '<p class="lede">v2 and v3 · September 2026. First published, with the cover art.</p></section></main>')
    return frame(title="The Silence: A Free Book for Men in Abusive Relationships (US)", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")


def share_card():
    """1200x630 share card in the book's own paper, ink and Source Serif 4, with the rest under the title, drawn with
    Pillow from the OFL variable font in tools/fonts (no browser needed). No red: red is the way out. Run by
    build_book.py silence --og."""
    from PIL import Image, ImageDraw, ImageFont
    n = len(PLAN["chapters"])
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), LIGHT["bg"])
    d = ImageDraw.Draw(im)
    ttf = str(ROOT / "tools/fonts/source-serif-4/SourceSerif4[opsz,wght].ttf")

    def face(px, wght, opsz):
        f = ImageFont.truetype(ttf, px)
        f.set_variation_by_axes([wght, opsz])   # axis order in this file: weight, optical size
        return f
    ink, ink2, line, acc = LIGHT["fg"], LIGHT["fg2"], LIGHT["line"], ACC["start"][0]
    d.text((88, 96), f"Free to read. {n} chapters. US edition.", font=face(28, 600, 20), fill=ink2)
    d.text((80, 150), "The Silence", font=face(150, 600, 60), fill=ink)
    y = 352
    d.rectangle([88, y, W - 88, y], fill=ink)               # the rule, and the rest hanging from it
    d.rectangle([88, y + 1, 88 + 64, y + 12], fill=acc)
    d.text((88, 392), "For men nobody thought to ask.", font=face(46, 400, 40), fill=ink)
    d.rectangle([88, 520, W - 88, 520], fill=line)
    d.text((88, 540), "Shae Stovell", font=face(28, 600, 20), fill=ink2)
    url = "noblefathercreations.com/silence"
    fu = face(28, 600, 20)
    d.text((W - 88 - d.textlength(url, font=fu), 540), url, font=fu, fill=ink2)
    im.quantize(colors=64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(OUT / "og.png", optimize=True)

SEARCH_PRIVATE = True     # 12 Dec design audit: the search box sends no words to a server (engine reads them after "#", then wipes them)
SHARE = False             # 12 Dec design audit: no "Share this page" (a copied or shared link naming the book can be found later)
COUNT_ALL = True          # 12 Dec design audit: one counting rule everywhere (contents, index, share card): every chapter page in the plan
SEARCH_SEALED = True      # skills sweep, 12 Dec: the search page's box has no name (Enter with scripts off sends no words) and no spellcheck
HOUSE_VEIL = False        # skills sweep, 12 Dec: the house's page-change veil is hidden here, so its 190ms wait on every link goes too
