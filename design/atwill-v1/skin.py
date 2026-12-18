"""At Will's skin: everything about this book that is its own (look, cover, crisis lines, the "your copy" tools).

Loaded by scripts/book/build_book.py, which runs this file with the engine's names already defined (BASE, URL, S, SH,
html, re, ico, mask, CH, ORDER, PLAN, PARTS, META, META_BODY, frame, contents_list, tools_list, OUT, ROOT).
Text never lives here: words are in content/atwill-v2/. The few words below are control labels and the cover's lines.

Design v5.1 "Your copy" (content/atwill-v2/DESIGN-PASS.md, 12 Dec 2026). It replaces A8's navy file cover.
  - The page is plain office paper with navy-black ink, so from across a break room it looks like any work document.
    Dark mode is the navy the book has always had, for the parked car before a shift.
  - The header is a memo head: the part as a typed field, the title, the reader's question on a "Re:" line, then a
    double rule (the form-header rule BOOKS.md has asked for since v1) with the part's folder-tab colour on it.
  - Two voices. The book's explanation is ink on white. Everything that is the reader's own to take away (a message to
    send, the one move, a sheet to fill in) sits on a faint carbon-blue sheet and has a tool: Copy, Fill in, Print.
  - Two families only: Spectral (BookSerif) for reading and titles, IBM Plex Mono (BookMono) only for typed fields:
    labels, dates, numbers. The v4 Spectral subsets carry no "$" or accented letters, so a fuller Spectral from
    library/fractal/f loads by unicode-range only on pages that use those characters.
  - Boxes only for what the reader acts on (carbon) or for safety (red); everything else is rules and space.
Fonts live in design/atwill-v1/f and are copied into the build by _sync_fonts() below (OFL licences alongside).
"""
import shutil as _shutil
from pathlib import Path as _Path
from urllib.parse import quote as _quote

BOOK = {
    "slug": "atwill", "title": "At Will", "version": "v5.3",
    "published": "2026-09-01",
    "description": ("A free guide to the coercive workplace for US workers: the tactics, what's legal and what isn't, "
                    "your rights by state, and what to do next."),
    "genre": ["Self-help", "Work", "Employment rights"],
    "about": ["Coercive workplace", "Workplace bullying", "Gaslighting at work", "Retaliation", "Wage theft",
              "At-will employment", "Employee rights", "Toxic workplace"],
    "keywords": ["toxic workplace", "workplace bullying", "gaslighting at work", "retaliation at work",
                 "at-will employment", "employee rights", "being managed out", "free book"],
    "notice_short": ("Legal information for the US, not legal advice. Laws change and differ by state: check the "
                     "official source named on each page. It isn't therapy, medical or financial advice either, and it doesn't replace a qualified professional. "
                     "If you're in danger right now, call 911."),
}

# ---------------------------------------------------------------- colour (checked by design/atwill-v1/check-contrast.py)
# bg paper, panel = answer and footer tint, carbon = the reader's own sheets, fg ink, fg2 secondary ink,
# acc = carbon-blue ink (links, focus, tools), safe = the one safety red, leave = the Leave fill.
LIGHT = {"bg": "#fcfcfb", "panel": "#f2f4f7", "carbon": "#edf1fc", "carbon-line": "#b8c5ec", "line": "#d6dbe3",
         "fg": "#141c2e", "fg2": "#4b5568", "acc": "#2443b0", "on-acc": "#ffffff", "safe": "#a32d2a",
         "safebg": "#fbefee", "leave": "#a32d2a", "leave-h": "#86221f", "on-tab": "#ffffff"}
DARK = {"bg": "#0f1729", "panel": "#172238", "carbon": "#17264b", "carbon-line": "#34497e", "line": "#2c3a56",
        "fg": "#e9edf4", "fg2": "#aab4c6", "acc": "#a9bdff", "on-acc": "#0f1729", "safe": "#ff9d95",
        "safebg": "#2b1a22", "leave": "#bc3e38", "leave-h": "#a83731", "on-tab": "#0f1729"}

# Folder tabs: [light ink, dark ink] per part, used for the tab on the header rule, the contents tab and its numerals.
# Part VI was oxblood in A8; it is indigo now, so red means safety and nothing else.
TABS = {
    "start": ("#7a4f0e", "#e2b65c"), "i": ("#7a4f0e", "#e2b65c"),       # brass: the frame
    "ii": ("#8a3f17", "#f0a36f"),                                       # copper: the moves
    "iii": ("#24596a", "#7cc3d6"),                                      # slate teal: the machinery
    "iv": ("#6b3460", "#e0a0d2"),                                       # plum: who is doing it
    "v": ("#2c5b35", "#8fd19b"),                                        # green: what you're owed
    "vi": ("#4a3d8f", "#b7a9f5"),                                       # indigo: your options
    "vii": ("#334c86", "#a9bdf0"),                                      # blue: after
    "viii": ("#544a3f", "#cfc3b4"),                                     # graphite: the ledger
    "tools": ("#7a4f0e", "#e2b65c"),
}

CRISIS = {"if-youre-not-safe-at-work"}                                  # no byline or share line
TEL_PAGES = {"if-youre-not-safe-at-work", "where-to-check", "where-are-you-right-now", "legal-advice-with-no-money",
             "looking-after-yourself-while-you-fight", "when-your-visa-depends-on-the-job"}

# ---------------------------------------------------------------- fonts
FONT_DIR = _Path(__file__).with_name("f")
FONT_FILES = ["bookserif-400-normal", "bookserif-400-italic", "bookserif-600-normal", "bookserif-400-normal-ext",
              "bookserif-400-italic-ext", "bookserif-600-normal-ext", "bookmono-400-normal", "bookmono-600-normal"]


def _sync_fonts():
    """Make the build's f/ hold exactly this skin's fonts (copied from design/atwill-v1/f, never fetched)."""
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

# the v4 subsets cover basic Latin; the fuller Spectral covers "$", "~" and accented letters, fetched only when used
_SUB = "U+20-23,U+25-7D,U+A7,U+B0,U+B7,U+2013-2014,U+2018-2019,U+201C-201D,U+2026,U+2190,U+2192"
_EXT = "U+24,U+7E,U+C0-FF"


def _face(fam, weight, style, file, rng):
    return (f"@font-face{{font-family:'{fam}';font-weight:{weight};font-style:{style};font-display:swap;"
            f"src:url({BASE}/f/{file}.woff2) format('woff2');unicode-range:{rng}}}")


FONTS = "".join([
    _face("BookSerif", 400, "normal", "bookserif-400-normal", _SUB), _face("BookSerif", 400, "normal", "bookserif-400-normal-ext", _EXT),
    _face("BookSerif", 400, "italic", "bookserif-400-italic", _SUB), _face("BookSerif", 400, "italic", "bookserif-400-italic-ext", _EXT),
    _face("BookSerif", 600, "normal", "bookserif-600-normal", _SUB), _face("BookSerif", 600, "normal", "bookserif-600-normal-ext", _EXT),
    _face("BookMono", 400, "normal", "bookmono-400-normal", _SUB), _face("BookMono", 600, "normal", "bookmono-600-normal", _SUB),
])

# ---------------------------------------------------------------- icons (Lucide paths, drawn as masks so they take the ink)
_SEARCH = '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>'


def _mask_svg(paths):
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' "
           f"stroke-linecap='round' stroke-linejoin='round'>{paths.replace(chr(34), chr(39))}</svg>")
    return 'url("data:image/svg+xml,' + _quote(svg, safe="") + '")'


def _vars(d):
    return ";".join(f"--{k}:{v}" for k, v in d.items())


_TAB_DARK = "".join(f"#part-{k}{{--pa:{v[1]}!important}}" for k, v in TABS.items() if k not in ("start", "tools"))

CSS = """
:root{color-scheme:light dark;%LIGHT%;--disp:'BookSerif',Georgia,serif;--body:'BookSerif',Georgia,serif;
--mono:'BookMono',ui-monospace,Menlo,Consolas,monospace;--sans:var(--body);--ease-out:cubic-bezier(.23,1,.32,1);--col:44rem}
@media (prefers-color-scheme:dark){:root{%DARK%}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:72px;scroll-padding-bottom:88px}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.125rem/1.62 var(--body);text-rendering:optimizeLegibility;font-kerning:normal}
@media (min-width:700px){body{font-size:1.1875rem}}
a{color:var(--acc);text-decoration-thickness:1px;text-underline-offset:.18em}a:hover{text-decoration-thickness:2px}
:focus-visible{outline:3px solid var(--acc);outline-offset:2px;border-radius:2px}
.sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap}
.skip{position:absolute;left:-999px;top:0;background:var(--bg);color:var(--fg);padding:12px 16px;z-index:10000;border:2px solid var(--acc)}.skip:focus{left:8px;top:8px}
/* the bar: plain paper, one hairline; Leave is first in the page and drawn at the right */
.bar{position:sticky;top:0;z-index:9000;display:flex;align-items:center;gap:6px;min-height:56px;padding:6px 64px 6px 12px;background:var(--bg);border-bottom:1px solid var(--line)}
.bar .home{order:1;margin-right:auto;font:600 1.15rem/1 var(--disp);color:var(--fg);text-decoration:none;padding:12px 4px;white-space:nowrap}
.bar a.b{order:2;display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:44px;min-width:44px;padding:0 12px;border-radius:4px;
border:1px solid var(--line);background:none;color:var(--fg);font:600 .95rem/1 var(--sans);text-decoration:none}
.bar a.b:hover{border-color:var(--fg2)}
.bar .leave{order:3;display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:76px;padding:0 14px;border-radius:4px;
border:1px solid var(--leave);background:var(--leave);color:#fff;font:600 1rem/1 var(--sans);text-decoration:none;cursor:pointer}
.bar .leave:hover{background:var(--leave-h);border-color:var(--leave-h)}
/* the house seal, flat and still in the page's own ink: the glossy red wax seal sat right beside the red Leave, and
   red here means safety and nothing else (design-stage audit, 12 Dec 2026) */
.nf-seal{top:6px!important;bottom:auto!important;right:10px!important;width:44px!important;height:44px!important;animation:none!important;
background:var(--bg)!important;border:1px solid var(--line)!important;color:var(--fg2)!important;box-shadow:none!important;text-shadow:none!important;
transition:none!important;font:600 13px/1 var(--sans)!important;letter-spacing:.04em!important}
.nf-seal:hover{transform:none!important;border-color:var(--fg2)!important;box-shadow:none!important;color:var(--fg)!important}
.nf-seal:focus-visible{outline:3px solid var(--acc)!important;outline-offset:2px!important}
/* page changes are instant: no house blur between pages, no dark veil over office paper (skills sweep, 12 Dec 2026) */
.nf-veil,.nf-veil.nf-veil-out{opacity:0!important;animation:none!important;transition:none!important}
::view-transition-old(root),::view-transition-new(root){animation:none!important}
@media (max-width:400px){.bar a.b[href$="/search"]{font-size:0;padding:0;width:44px}
.bar a.b[href$="/search"]::before{content:"";width:20px;height:20px;background:currentColor;%M_SEARCH%}}
@media (max-width:340px){.bar{gap:4px;padding-left:8px}.bar .home{font-size:1rem}.bar a.b{padding:0 8px}.bar .leave{min-width:64px;padding:0 10px}}
/* the memo head: part field, title, the reader's question as the Re: line, then the double rule with the part's tab */
.sky{background:var(--bg);color:var(--fg);padding:28px 16px 0}
.sky:has(.hrow){padding-bottom:0}
.sky .in,.wrap{max-width:var(--col);margin:0 auto;position:relative}
.sky .in::after{content:"";display:block;height:7px;margin-top:22px;
background:linear-gradient(var(--tab),var(--tab)) 0 0/4.5rem 4px no-repeat,linear-gradient(var(--fg),var(--fg)) 0 1px/100% 2px no-repeat,linear-gradient(var(--fg),var(--fg)) 0 6px/100% 1px no-repeat}
.loc{margin:0 0 12px;font:400 .8125rem/1.45 var(--mono);color:var(--fg2)}
.loc a{color:var(--fg);text-decoration:none;display:inline-flex;align-items:center;gap:8px;min-height:44px;margin:-12px 0}
.loc a::before{content:"";flex:none;width:10px;height:10px;background:var(--tab)}
.loc a:hover{text-decoration:underline}
h1{font:600 clamp(1.9rem,1.35rem + 2.4vw,2.75rem)/1.12 var(--disp);letter-spacing:-.012em;margin:0 0 12px;color:var(--fg);text-wrap:balance}
.q{margin:0;font:italic 400 1.15rem/1.5 var(--body);color:var(--fg);max-width:36rem}
.sky .in>.q::before{content:"Re: ";font:600 .8125rem/1 var(--mono);font-style:normal;color:var(--fg2)}
.by{color:var(--fg2)!important;font-size:.875rem!important;margin:12px 0 0!important}.by a{color:var(--fg)!important}
.hrow{margin:14px 0 0!important;gap:8px!important}
.mode{background:var(--panel)!important;border:1px solid var(--line)!important;border-radius:6px!important;padding:3px!important}
.mode button,.disc{color:var(--fg)!important;border-radius:4px!important;font-size:.95rem!important}
.mode button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.disc{background:var(--bg)!important;border:1px solid var(--line)!important}
.disc[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important;border-color:var(--fg)!important}
.otp{background:var(--bg)!important;border:1px solid var(--line)!important;border-radius:6px!important}
.otp summary,.otp a{color:var(--fg)!important}.otp a{border-top:1px solid var(--line)!important}
.prog i{background:var(--acc)!important}
main{padding:0 16px 64px}
/* the short answer: first thing under the rule, the largest text on the page after the title */
.short{max-width:var(--col);margin:24px auto 14px}
.short .lab{float:left;margin:.42em .7em 0 0;font:600 .8125rem/1.3 var(--mono);color:var(--fg2)}
.short p{margin:0;font-size:1.25rem;line-height:1.55}
.notice{max-width:var(--col);margin:0 auto 32px;padding-top:12px;border-top:1px solid var(--line);font-size:.875rem;color:var(--fg2)}
article{max-width:var(--col);margin:0 auto}
article p,article li{max-width:66ch}article p{margin:0 0 1em}
article h2{font:600 1.45rem/1.25 var(--disp);margin:2.2em 0 .55em;color:var(--fg);text-wrap:balance;scroll-margin-top:72px}
article h3{font:600 1.15rem/1.3 var(--body);margin:1.6em 0 .4em}
article ul,article ol{padding-left:1.25em;margin:0 0 1.2em}article li{margin:.35em 0}
article ol>li::marker{font:600 .85em var(--mono);color:var(--fg2)}article ul>li::marker{color:var(--fg2)}
.tbl{overflow-x:auto;margin:1.6em 0;border-top:2px solid var(--fg);border-bottom:1px solid var(--fg)}
table{border-collapse:collapse;width:100%;font-size:1rem;line-height:1.45}
th,td{text-align:left;vertical-align:top;padding:10px 14px 10px 0;border-bottom:1px solid var(--line)}tr:last-child td{border-bottom:0}
th{font:600 .8125rem/1.35 var(--mono);color:var(--fg2)}
summary{list-style:none}summary::-webkit-details-marker{display:none}
details.sources{max-width:var(--col);margin:3em auto 0;border-top:2px solid var(--fg);padding-top:4px;font-size:.95rem}
.wrap>details>summary{cursor:pointer;min-height:44px;display:flex;align-items:center;gap:12px;font-weight:600;color:var(--acc)}
details.sources summary{cursor:pointer;min-height:44px;display:flex;align-items:center;gap:12px;font:600 .875rem/1.3 var(--mono);color:var(--fg2)}
details.sources summary::before,details.more summary::before,.wrap>details>summary::before{content:"";flex:none;width:8px;height:8px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(-45deg)}
details.sources[open] summary::before,details.more[open] summary::before,.wrap>details[open]>summary::before{transform:rotate(45deg)}
details.sources ul{color:var(--fg2);padding-left:1.2em}details.sources li{margin:.5em 0;overflow-wrap:anywhere}
.next{max-width:var(--col);margin:44px auto 0}
.next h2{font:600 .875rem/1.3 var(--mono);color:var(--fg2);margin:0 0 8px}
.next ul{list-style:none;margin:0;padding:0;border-top:2px solid var(--fg)}
.next a{display:block;padding:14px 2px;text-decoration:none;color:var(--fg);border-bottom:1px solid var(--line);font-weight:600;font-size:1.0625rem}
.next a small{display:block;font:400 .8125rem/1.3 var(--mono);color:var(--fg2);margin-bottom:4px}
.end a{color:var(--acc)}
footer{border-top:1px solid var(--line);padding:28px 16px 96px;font-size:.9375rem;color:var(--fg2);background:var(--panel)}
footer a{color:var(--fg)}footer .wrap p{margin:0 0 10px}footer nav{display:flex;flex-wrap:wrap;gap:4px 18px}footer nav a{display:inline-flex;min-height:44px;align-items:center}
/* the safety page: call or text before anything else */
.callnow{list-style:none;max-width:var(--col);margin:24px auto 8px;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(9.5rem,1fr));gap:8px}
.callnow a{display:flex;flex-direction:column;justify-content:center;min-height:64px;padding:10px 14px;border-radius:4px;background:var(--leave);color:#fff;text-decoration:none;font-size:.95rem;line-height:1.3}
.callnow b{font:600 1.5rem/1.1 var(--mono)}
a.tel{white-space:nowrap;font-weight:600;display:inline-block;padding:6px 2px;margin:-6px 0}
/* tools: Copy, Print, Clear (the reader's own copy) */
.dv-copy,.aw-b{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;min-width:44px;padding:0 14px;border-radius:4px;flex:none;
border:1px solid var(--acc);background:var(--bg);color:var(--acc);font:600 .95rem/1 var(--sans);cursor:pointer}
.dv-copy::before,.aw-copy::before{content:"";width:16px;height:16px;background:currentColor;%M_COPY%}
.aw-print::before{content:"";width:16px;height:16px;background:currentColor;%M_PRINTER%}
.dv-copy:hover,.aw-b:hover{background:var(--acc);color:var(--on-acc)}
.aw-b.aw-quiet{border-color:var(--line);color:var(--fg)}
.aw-acts{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:14px 0 0}
.aw-note{font-size:.875rem;color:var(--fg2);margin:0 0 12px}
.slot{color:var(--acc);font-weight:600;border-bottom:1.5px dotted var(--acc);padding:0 1px}
""" + SH.SHELL_CSS + """
/* shell chrome on paper (the shell's defaults assume a dark page) */
.rail{background:var(--bg)!important;border:1px solid var(--line)!important;border-radius:6px!important}
.rail .r-loc{font:400 .8125rem/1.4 var(--mono);color:var(--fg2)}.rail .r-loc a{color:var(--fg)!important}
.rail .r-t{color:var(--fg)!important;font:600 1.1rem/1.25 var(--disp)!important}
.rail ol a{color:var(--fg2)!important}.rail ol a:hover{color:var(--fg)!important}
.rail .leave,.dock .leave{background:var(--leave)!important;border-color:var(--leave)!important;color:#fff!important;text-decoration:none;display:flex;align-items:center;justify-content:center}
.rail .leave{box-shadow:0 -12px 12px var(--bg)!important;border-radius:4px!important}
.dock{background:var(--bg)!important;border-top:1px solid var(--line)!important}
.dock a:not(.leave),.dock button:not(.leave){background:var(--bg)!important;color:var(--fg)!important;border:1px solid var(--line)!important;border-radius:4px!important}
.dock .leave{border-radius:4px!important}
.dock button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important;border-color:var(--fg)!important}
ul.checks input:checked{background:var(--acc) %I_CHECK% center/16px no-repeat!important}
/* ---------------------------------------------------------------- blocks */
article .blk{margin:2.4rem 0;position:relative}
article .blk h2{font:600 1.2rem/1.3 var(--disp);margin:0 0 .5em;scroll-margin-top:72px}
article .blk>:last-child{margin-bottom:0}
/* the two-minute version: ruled like a memo's summary, its heading set as a typed field */
article .blk-summary{margin-top:0;padding:12px 0 4px;border-top:2px solid var(--fg);border-bottom:1px solid var(--line)}
article .blk-summary h2{font:600 .875rem/1.3 var(--mono);color:var(--fg2);margin:0 0 6px}
article .blk-summary ul{list-style:none;padding:0;margin:0 0 .6em}
article .blk-summary li{position:relative;padding-left:1.3em;margin:.5em 0}
article .blk-summary li::before{content:"";position:absolute;left:0;top:.82em;width:.7em;height:1.5px;background:var(--fg2)}
article .blk-summary li.aw-move{background:var(--carbon);border-radius:4px;padding:8px 12px 8px 1.9em;font-weight:600}
article .blk-summary li.aw-move::before{left:.6em;top:1.3em}
/* a scene: someone else's page, set in from a hairline */
article .blk-scene{padding:2px 0 2px 20px;border-left:1px solid var(--fg2)}
article .blk-scene p:first-of-type{font:italic 400 .9375rem/1.4 var(--body);color:var(--fg2);margin-bottom:.6em}
/* the decoder: three typed fields; the reply is the reader's copy */
article .blk-decoder{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:4px 0 8px}
.dv-p{display:block}
article .dv{margin:0;max-width:none;padding:12px 0;display:grid;gap:4px}
article .dv-why{border-top:1px dashed var(--line)}
.dv-l{font:600 .8125rem/1.5 var(--mono);color:var(--fg2)}
.dv-say .dv-t{font-style:italic}
article .dv-reply{background:var(--carbon);border:1px solid var(--carbon-line);border-radius:4px;padding:12px 14px;margin-top:4px}
.dv-h{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
@media (min-width:640px){article .dv{grid-template-columns:10.5rem 1fr;column-gap:18px}article .dv-l{padding-top:.2em}
.dv-h{flex-direction:column;align-items:flex-start;justify-content:flex-start}}
/* messages to send (every blockquote in this book is one): the reader's copy, with Copy */
article blockquote{margin:1.6em 0;padding:16px 18px;background:var(--carbon);border:1px solid var(--carbon-line);border-radius:4px;font-size:1.0625rem;line-height:1.6;max-width:none}
article blockquote p{margin:0 0 .7em;max-width:62ch}article blockquote p:last-of-type{margin-bottom:0}
blockquote .aw-acts{margin-top:12px;padding-top:12px;border-top:1px dashed var(--carbon-line)}
/* check yourself: the answer stays behind a tap */
article .blk-sort{border-top:2px solid var(--fg)}
ul.sort{list-style:none;margin:0;padding:0;counter-reset:q}
ul.sort li{counter-increment:q;border-bottom:1px solid var(--line);margin:0;max-width:none}
ul.sort summary{cursor:pointer;display:grid;grid-template-columns:1.6em 1fr auto;gap:10px;align-items:baseline;min-height:48px;padding:12px 0;font-weight:600}
ul.sort summary::before{content:counter(q);font:600 .8125rem/1 var(--mono);color:var(--fg2)}
ul.sort summary::after{content:"Show";font:600 .8125rem/1 var(--mono);color:var(--acc);padding:7px 9px;border:1px solid var(--line);border-radius:4px}
ul.sort details[open] summary::after{content:"Hide"}
ul.sort details p{margin:0 0 14px 2.4em;padding:10px 12px;background:var(--panel);border-radius:4px}
/* the one move: a carbon slip */
article .blk-try{background:var(--carbon);border:1px solid var(--carbon-line);border-radius:4px;padding:14px 18px 16px}
.blk-try::before{content:"Try this: " attr(data-arg);display:block;font:600 .8125rem/1.4 var(--mono);color:var(--acc);margin:0 0 8px}
/* a warning, said plainly in the one safety red */
article .blk-warn{background:var(--safebg);border:1px solid var(--safe);border-radius:4px;padding:14px 18px}
.blk-warn::before{content:attr(data-arg);display:block;font:600 .8125rem/1.4 var(--mono);color:var(--safe);margin:0 0 8px}
/* another book in the library */
article .blk-bridge{padding:14px 0 14px 40px;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.blk-bridge::before{content:"";position:absolute;left:2px;top:18px;width:24px;height:24px;background:var(--fg2);%M_SIGNPOST%}
article .blk-bridge p{font-size:1rem}
/* a sheet: cut along the dashes; filled in on screen when scripts run, printed blank when they don't */
article .blk-sheet{border:2px dashed var(--fg2);border-radius:2px;padding:16px 18px 14px;background:var(--carbon)}
.blk-sheet::before{content:"Printable sheet";display:block;font:600 .8125rem/1.4 var(--mono);color:var(--fg2);margin:0 0 10px;padding-left:28px;min-height:20px}
.blk-sheet::after{content:"";position:absolute;left:18px;top:16px;width:20px;height:20px;background:var(--fg2);%M_SCISSORS%}
article .blk-sheet h2{margin:1.1em 0 .3em}article .blk-sheet h2:first-of-type{margin-top:.1em}
article .blk-sheet ul{list-style:none;padding:0;margin:0 0 .6em}
article .blk-sheet li{line-height:1.9;padding:6px 0;margin:0;max-width:none;border-bottom:1px solid var(--carbon-line)}
.blk-sheet input{font:400 1rem/1.4 var(--body);color:var(--fg);background:var(--bg);border:0;border-bottom:2px solid var(--fg2);border-radius:3px 3px 0 0;
padding:8px 10px;min-height:44px;width:min(100%,17em);margin:2px 6px 2px 0;vertical-align:middle}
/* Just the steps: the short answer, the summary, the plan, the decoder, messages, sheets, safety links, lists and tables */
.steps article>:not(.blk-summary):not(.blk-try):not(.blk-decoder):not(.blk-warn):not(.blk-sheet):not(blockquote):not(p:has(+blockquote)):not(ul):not(ol):not(.tbl):not(h2:has(+ul,+ol,+.tbl,+blockquote)):not(p:has(a.tel,a[href$="/if-youre-not-safe-at-work"],a[href$="/where-to-check"])),
.steps details.sources{display:none}
/* Discreet mode: the title drops to text size and the cover art hides (the tab title and icon change too) */
html:has(.disc[aria-pressed=true]) h1{font-size:1.25rem!important;letter-spacing:0}
html:has(.disc[aria-pressed=true]) .cover img{visibility:hidden}
/* the one-page book and the contents page set their headings in white for a dark page: ink here */
#the-parts,#text section>h2{color:var(--fg)!important;font-weight:600!important}
/* motion: only what the reader asks for, and none of it under reduced motion */
@media (prefers-reduced-motion:no-preference){
.bar a.b,.where a,.next a,.find button,.aw-b,.dv-copy,.dock a,.dock button{transition:background-color .2s ease,border-color .2s ease,color .2s ease,transform .14s var(--ease-out)}
.bar a.b:active,.find button:active,.aw-b:active,.dv-copy:active,.dock a:active,.dock button:not(.leave):active{transform:scale(.97)}
details.sources summary::before,details.more summary::before{transition:transform .2s var(--ease-out)}
ul.sort details[open] p{animation:aw-in .18s var(--ease-out)}}
@keyframes aw-in{from{opacity:0;transform:translateY(-3px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition-duration:0s!important;animation:none!important}}
@media (forced-colors:active){.sky .in::after{background:none;border-top:3px double CanvasText;height:0}
.loc a::before,.blk-bridge::before,.blk-sheet::after,.dv-copy::before,.aw-copy::before,.aw-print::before,.where a::after,.bar a.b[href$="/search"]::before{forced-color-adjust:none;background:CanvasText}}
@media print{@page{margin:14mm}html{background:#fff;color-scheme:light}body{background:#fff;color:#000;font-size:11.5pt}
.bar,.nf-seal,#nf-chrome,.next,footer nav,.skip,.prog,.rail,.dock,.hrow,.share,.dv-copy,.aw-acts,footer .disc{display:none!important}
.sky{padding:0}.sky .in::after{background:none;border-top:2pt solid #000;height:3pt;border-bottom:.75pt solid #000}
.loc,.loc a,.q,.by,h1{color:#000!important}a{color:#000}article a[href^="http"]::after{content:" (" attr(href) ")";font-size:.85em;overflow-wrap:anywhere}
article blockquote,article .dv-reply,article .blk-try,article .blk-sheet,article .blk-summary li.aw-move{background:none!important;border-color:#000!important}
article .blk-sheet{break-before:page;break-after:page}article .blk{break-inside:avoid}ul.sort details p{display:block!important}
.blk-sheet input{border:0;border-bottom:1px solid #000;background:none;color:#000}
html.print-one .sky,html.print-one footer,html.print-one main>:not(article),html.print-one article>:not(.printing){display:none!important}
html.print-one .printing{break-before:auto;break-after:auto}}
"""

COVER_CSS = """
.cover{display:grid;grid-template-columns:1fr auto;column-gap:20px;align-items:start}
.cover img{grid-column:2;grid-row:1 / span 3;width:clamp(92px,26vw,210px);height:auto;border-radius:2px;box-shadow:0 12px 26px -14px rgba(20,28,46,.6)}
.cover h1{font-size:clamp(3rem,2rem + 6vw,5.25rem);line-height:.95;letter-spacing:-.02em;margin:0 0 12px}
.cover .sub{font:italic 400 1.15rem/1.4 var(--body);color:var(--fg2);margin:0 0 18px}
.cover .q{font-style:normal;font-size:1.1rem;max-width:30rem}
.cover .q::before{content:"Re: ";font:600 .8125rem/1 var(--mono);color:var(--fg2)}
.safe{max-width:var(--col);margin:24px auto 40px;background:var(--safebg);border:1px solid var(--safe);border-radius:4px;padding:14px 16px;font-size:1rem}
.safe a{color:var(--safe);font-weight:600}
.sec{max-width:var(--col);margin:0 auto 56px}
.sec>h2,.wrap>h2{font:600 1.6rem/1.2 var(--disp);color:var(--fg);margin:0 0 6px;scroll-margin-top:72px}
.lede{color:var(--fg2);margin:0 0 16px}
.where{list-style:none;margin:0;padding:0;border-top:2px solid var(--fg);display:grid;grid-template-columns:1fr}
@media (min-width:620px){.where.tiles{grid-template-columns:1fr 1fr;column-gap:28px}}
.where a{display:flex;align-items:center;gap:12px;min-height:56px;padding:12px 2px;border-bottom:1px solid var(--line);color:var(--fg);text-decoration:none;font-weight:600;line-height:1.3}
.where a::after{content:"";margin-left:auto;flex:none;width:18px;height:18px;background:var(--acc);%M_ARROW%}
@media (hover:hover) and (pointer:fine){.where a:hover{background:var(--panel)}}
details.more{margin-top:6px}details.more summary{cursor:pointer;min-height:48px;display:flex;align-items:center;gap:12px;font-weight:600;color:var(--acc)}
details.more .where{border-top-width:1px}
form.find{display:flex;gap:8px}
form.find input{flex:1;min-width:0;min-height:48px;padding:0 14px;border-radius:4px;border:1px solid var(--fg2);background:var(--bg);color:var(--fg);font:1.0625rem var(--sans)}
form.find button{min-height:48px;padding:0 18px;border-radius:4px;border:1px solid var(--fg);background:var(--fg);color:var(--bg);font:600 1rem var(--sans);cursor:pointer}
.path{list-style:none;margin:0;padding:0}.path>li{margin:0 0 40px}
.path h3{display:flex;align-items:flex-end;gap:12px;font:600 1.35rem/1.25 var(--disp);margin:0;padding:0 0 8px;border-bottom:2px solid var(--fg)}
.path h3 small{flex:none;font:600 .8125rem/1 var(--mono);color:var(--on-tab);background:var(--pa);padding:7px 9px 6px;border-radius:3px 3px 0 0;margin-bottom:-8px}
.path ol{list-style:none;margin:0;padding:0;counter-reset:c}.path ol li{counter-increment:c;border-bottom:1px solid var(--line)}
.path ol a{display:grid;grid-template-columns:2.2em 1fr;column-gap:8px;padding:12px 0;text-decoration:none;color:var(--fg)}
.path ol a::before{content:counter(c,decimal-leading-zero);grid-row:1 / span 2;font:600 .8125rem/1.9 var(--mono);color:var(--pa)}
.path ol a b{font-weight:600}.path ol a span{color:var(--fg2);font-size:.95rem;line-height:1.45}
@media (hover:hover) and (pointer:fine){.path ol a:hover b{text-decoration:underline}}
@media (prefers-color-scheme:dark){%TAB_DARK%}
.results{list-style:none;padding:0;margin:20px 0 0;border-top:2px solid var(--fg)}.results li{border-bottom:1px solid var(--line)}
.results a{display:block;padding:12px 0;text-decoration:none;color:var(--fg);font-weight:600}
.results a span{display:block;color:var(--fg2);font-weight:400;font-size:.95rem}
"""
# each icon's data URL is written once, as a custom property, and every mask refers to it
_ICON_URLS = {"search": _mask_svg(_SEARCH), "copy": ico("copy"), "printer": ico("printer"), "signpost": ico("signpost"),
              "scissors": ico("scissors"), "arrow": ico("arrow")}
CSS = (CSS + COVER_CSS).replace("%LIGHT%", _vars(LIGHT) + ";" + ";".join(f"--m-{k}:{v}" for k, v in _ICON_URLS.items())) \
    .replace("%DARK%", _vars(DARK)).replace("%TAB_DARK%", _TAB_DARK).replace("%I_CHECK%", ico("check", "#ffffff"))
for _k in _ICON_URLS:
    CSS = CSS.replace(f"%M_{_k.upper()}%", f"-webkit-mask:var(--m-{_k}) center/contain no-repeat;mask:var(--m-{_k}) center/contain no-repeat;")

# ---------------------------------------------------------------- the reader's copy: scripts that only add tools, never hide text
# Nothing here stores anything: what is typed into a sheet lives in the page until it is closed, reloaded or Left.
EXTRA_JS = r"""<script>
(function(){var D=document;if(!D.querySelectorAll||!('forEach' in NodeList.prototype))return;
var live=D.createElement('p');live.className='sr';live.setAttribute('role','status');D.body.appendChild(live);
function say(t){live.textContent='';setTimeout(function(){live.textContent=t},60)}
var CB=!!(navigator.clipboard&&window.isSecureContext);
function btn(label,cls,name){var b=D.createElement('button');b.type='button';b.className='aw-b '+cls;b.textContent=label;if(name)b.setAttribute('aria-label',name);return b}
function flash(b,t){var t0=b.textContent;b.textContent=t;clearTimeout(b._t);b._t=setTimeout(function(){b.textContent=t0},2000)}
function copy(text,b,msg){navigator.clipboard.writeText(text).then(function(){flash(b,'Copied');say(msg)},function(){say('Copy did not work here. Select the text and copy it by hand.')})}
function slots(root){var w=D.createTreeWalker(root,NodeFilter.SHOW_TEXT),n,list=[],re=/\[[^\]\n]{1,80}\]/;while((n=w.nextNode()))if(re.test(n.nodeValue))list.push(n);
list.forEach(function(t){var f=D.createDocumentFragment(),s=t.nodeValue,g=/\[[^\]\n]{1,80}\]/g,i=0,m;
while((m=g.exec(s))){f.appendChild(D.createTextNode(s.slice(i,m.index)));var e=D.createElement('span');e.className='slot';e.textContent=m[0];f.appendChild(e);i=g.lastIndex}
f.appendChild(D.createTextNode(s.slice(i)));t.parentNode.replaceChild(f,t)})}
D.querySelectorAll('.blk-summary li:last-child').forEach(function(li){if(/^One move:/.test(li.textContent.trim()))li.classList.add('aw-move')});
D.querySelectorAll('.dv-reply .dv-t').forEach(slots);
D.querySelectorAll('article blockquote').forEach(function(q){slots(q);if(!CB)return;
var b=btn('Copy','aw-copy','Copy this message'),a=D.createElement('div');a.className='aw-acts';a.appendChild(b);q.appendChild(a);
b.onclick=function(){var t=[].map.call(q.querySelectorAll('p'),function(p){return p.textContent.trim().replace(/^“([\s\S]*)”$/,'$1')}).join('\n\n');
copy(t,b,'Message copied. Fill in the parts in brackets before you send it.')}});
var H=D.documentElement;function unprint(){H.classList.remove('print-one');D.querySelectorAll('.printing').forEach(function(x){x.classList.remove('printing')})}
addEventListener('afterprint',unprint);D.addEventListener('pointerdown',function(){if(H.classList.contains('print-one'))unprint()});
D.querySelectorAll('.blk-sheet').forEach(function(sh){var lis=sh.querySelectorAll('li');if(!lis.length)return;
lis.forEach(function(li){var w=D.createTreeWalker(li,NodeFilter.SHOW_TEXT),n,list=[];while((n=w.nextNode()))if(/_{3,}/.test(n.nodeValue))list.push(n);
list.forEach(function(t){var parts=t.nodeValue.split(/_{3,}/),f=D.createDocumentFragment();parts.forEach(function(p,i){f.appendChild(D.createTextNode(p));if(i<parts.length-1){
var lab=(p.trim()||li.textContent.split('_')[0].trim()).replace(/^[-–\s]+/,'').replace(/[:.\s]+$/,'');
var x=D.createElement('input');x.type='text';x.autocomplete='off';x.spellcheck=false;x.setAttribute('autocapitalize','sentences');x.setAttribute('aria-label',lab||'Your answer');f.appendChild(x)}});
t.parentNode.replaceChild(f,t)})});
var note=D.createElement('p');note.className='aw-note';note.textContent='You can fill this in here. Nothing you type is saved or sent, and it clears when you close or reload the page.';
var h=sh.querySelector('h2');sh.insertBefore(note,h?h.nextSibling:sh.firstChild);
var a=D.createElement('div');a.className='aw-acts';
function text(){var out=[];sh.querySelectorAll('h2,li').forEach(function(el){var s='';(function walk(n){if(n.nodeType===3)s+=n.nodeValue;else if(n.tagName==='INPUT')s+=(n.value.trim()||'________');else for(var c=n.firstChild;c;c=c.nextSibling)walk(c)})(el);
s=s.replace(/\s+/g,' ').trim();if(s)out.push(el.tagName==='LI'?'- '+s:(out.length?'\n':'')+s)});return out.join('\n')}
if(CB){var c=btn('Copy as text','aw-copy','Copy this sheet as text');c.onclick=function(){copy(text(),c,'Sheet copied. Paste it into your own email or notes, not a work account.')};a.appendChild(c)}
var p=btn('Print this sheet','aw-print aw-quiet');p.onclick=function(){unprint();H.classList.add('print-one');sh.classList.add('printing');window.print()};a.appendChild(p);
var r=btn('Clear','aw-quiet','Clear what you typed in this sheet'),kept=null;
function rest(){kept=null;r.textContent='Clear';r.setAttribute('aria-label','Clear what you typed in this sheet')}
r.onclick=function(){var ins=sh.querySelectorAll('input');clearTimeout(r._u);
if(kept){ins.forEach(function(x,i){x.value=kept[i]||''});rest();say('Sheet brought back.');return}
kept=[].map.call(ins,function(x){return x.value});if(!kept.join(''))return rest();ins.forEach(function(x){x.value=''});
r.textContent='Undo clear';r.setAttribute('aria-label','Undo clear');say('Sheet cleared. Undo clear brings it back for ten seconds.');r._u=setTimeout(rest,10000)};a.appendChild(r);
sh.appendChild(a)});
})();
</script>"""

# ---------------------------------------------------------------- hooks the engine calls (scripts/book/build_book.py)
OG_ALT = "At Will by Shae Stovell, a free guide to the coercive workplace"
HELP_SLUG = "if-youre-not-safe-at-work"
ABOUT_SLUG = "how-to-use-this-book"
WHOLE_DESC = True   # pass B, 13 Dec: meta descriptions in whole sentences, never cut with "…"
# pass B, 13 Dec: one line on the last page naming sibling books, plain links (no counters, nothing tracked)
HELP_FOOT = True   # owner, round 4 (13 Dec 2026): one small help line (911, 988, the DV hotline) in every page's footer
RELATED_LINE = ('If this book was useful, two others of mine sit next to it: <a href="https://noblefathercreations.com/scale">The Weighing</a>, for telling a bad boss from a controlling one, and <a href="https://noblefathercreations.com/fracture">The Fracture</a>, for the bigger money story behind the job.')
ABOUT_LABEL = "How to use this book"
PRELOAD = ["bookserif-400-normal", "bookserif-600-normal"]
TERMS_SLUG, TERMS_NAME = "terms-and-who-coined-them", "Workplace coercion terms"
PARTS_HEADING = ("the-parts", "The eight parts")
CONTENTS_DESC = "Every chapter of At Will, a free US guide to the coercive workplace, by part."
KEEP = {"BOOK-MAP.md"}
# Leave comes first in every page's tab order and is a real link, so it still leaves with scripts off: to the National
# Weather Service, a page nobody looks twice at on a work screen (with scripts on, it blanks the page as before).
LEAVE_HREF = "https://www.weather.gov/"
LEAVE_FIRST = True
# Engine switches added after this skin's pass (design-stage audit, 12 Dec 2026): a search note for scripts off, unique
# heading ids on the one-page book (8 ids were shared, so its in-page links could jump to the wrong chapter), and
# tappable numbers on the one-page book as on the chapter pages.
SEARCH_NOSCRIPT = (f'Search needs JavaScript, which is off in this browser. Every chapter is listed on '
                   f'<a href="{BASE}/contents">the contents page</a>, by part, with the question it answers.')
ALL_UNIQUE_IDS = True
TELIFY_ALL = True


def part_vars(part):
    """(theme colour, :root properties): the paper stays paper; the part's folder tab sets --tab."""
    light, dark = TABS.get(part, TABS["start"])
    return LIGHT["bg"], (f":root{{--tab:{light}}}@media (prefers-color-scheme:dark){{:root{{--tab:{dark}}}}}")


def part_accent(pid):
    return TABS[pid][0]


def callnow(slug):
    if slug != "if-youre-not-safe-at-work":
        return ""
    return ('<ul class="callnow" aria-label="Call or text now">'
            + "".join(f'<li><a href="{h}"><b>{d}</b> {w}</a></li>' for h, d, w in
                      [("tel:911", "911", "Danger right now"), ("tel:988", "988", "Call: thinking about not being here"),
                       ("sms:988", "988", "Text: thinking about not being here")])
            + "</ul>")


def where_items():
    body = META_BODY.get("where-are-you-right-now", "")
    out = []
    for sec in re.split(r"^## ", body, flags=re.M)[1:]:
        head = sec.partition("\n")[0].strip()
        if head and not head.lower().startswith(("if you only have", "the two-minute", "sources")):
            out.append(head)
    return out


def index_html():
    n = sum(1 for c in PLAN["chapters"] if c["part"] not in ("start", "tools"))
    graph = [dict(S.book_node(BOOK, [CH[s] for s in ORDER]), **{"mainEntityOfPage": URL}),
             {"@type": "WebPage", "@id": URL, "url": URL, "name": "At Will: A Free Guide to the Coercive Workplace (US)",
              "description": BOOK["description"], "inLanguage": "en", "about": {"@id": URL + "#book"},
              "dateModified": S.TODAY, "isAccessibleForFree": True, "license": S.LICENSE_URL}, S.PERSON, S.ORG]
    wl = [f'<li><a href="{BASE}/where-are-you-right-now#{S.slugify(h, 60)}">{html.escape(h)}</a></li>' for h in where_items()]
    where = ('<ul class="where tiles">' + "".join(wl[:8]) + "</ul>"
             + ('<details class="more"><summary>More situations</summary><ul class="where">' + "".join(wl[8:]) + "</ul></details>" if len(wl) > 8 else ""))
    body = ('<div class="sky"><div class="in"><div class="cover">'
            '<h1>At Will</h1><p class="sub">The coercive workplace, US edition</p>'
            '<p class="q">When your job uses your need for it against you. A free guide to the tactics, the law in your state '
            'and what to do next.</p>'
            f'<img src="{BASE}/cover.webp" width="720" height="1073" alt="At Will by Shae Stovell, book cover" fetchpriority="high"></div></div></div>\n<main id="text">'
            f'<p class="safe">If you’re in danger right now, call 911. If work has you thinking about not being here, call or text 988. '
            f'<a href="{BASE}/if-youre-not-safe-at-work">If you’re not safe at work</a>. The <b>Leave</b> button at the top clears this page.</p>'
            f'<section class="sec" aria-labelledby="w-h"><h2 id="w-h">Where are you right now?</h2>'
            '<p class="lede">Pick the line closest to this week. It opens the chapters that matter first.</p>'
            f'{where}</section>'
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="skip" for="q">Search the book</label>'
            '<input id="q" type="search" placeholder="my boss keeps changing my targets…" autocomplete="off" spellcheck="false"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            f'<p class="lede">{len(PLAN["chapters"])} chapters: three to start, then {n} in eight parts. Every chapter stands alone, with sources and the law it rests on.</p>'
            f'<ul class="where" style="margin-bottom:28px"><li><a href="{BASE}/how-to-use-this-book">How to use this book</a></li>'
            f'<li><a href="{BASE}/if-youre-not-safe-at-work">If you’re not safe at work</a></li></ul>{contents_list()}</section>'
            '<section class="sec" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            '<p class="lede"><b>v5.3 \u00b7 18 December 2026.</b> Removed all analytics. Nothing on this site counts visits any more, and no page loads anything from another company’s server.</p>'
            f'<p class="lede"><b>v5.2 · 15 December 2026.</b> Corrected who named institutional betrayal and when: the psychologist Jennifer Freyd introduced the term in 2008, then set it out with Carly Parnitzke Smith. The page numbers of their 2014 paper are now right too (575–587).</p>'
            f'<p class="lede"><b>v5.1 · 14 December 2026.</b> Every web address in the sources is now a link, and a new <a href="{BASE}/sources">Sources</a> page lists every source in the book with the chapters that use it. A new share picture for links.</p>'
            f'<p class="lede"><b>v5 · December 2026.</b> Rewritten for US readers and greatly expanded: {len(PLAN["chapters"])} chapters, {n} of them in eight parts, '
            'every legal line tied to federal law or a named state and checked against the official source, a two-minute version and one '
            'small plan at the top and end of each chapter, replies you can copy, check-yourself cards, sheets you can fill in on screen '
            'or print, links to the matching patterns in the Pattern Decoder, and a plainer look: office paper, with what you can send '
            'or fill in set on a blue sheet of its own.</p>'
            '<p class="lede">v4 and earlier · 2026. The first editions, written for readers in any country.</p></section></main>')
    return frame(title="At Will: A Free Guide to the Coercive Workplace (US)", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")


def share_card():
    """1200x630 share card in the book's own paper, ink and Spectral, drawn with Pillow from the OFL font files in
    tools/fonts (no browser needed). Run by build_book.py atwill --og."""
    from PIL import Image, ImageDraw, ImageFont
    n = sum(1 for c in PLAN["chapters"] if c["part"] not in ("start", "tools"))
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), LIGHT["bg"])
    d = ImageDraw.Draw(im)
    fd = ROOT / "tools/fonts"
    title = ImageFont.truetype(str(fd / "spectral/Spectral-SemiBold.ttf"), 148)
    sub = ImageFont.truetype(str(fd / "spectral/Spectral-Italic.ttf"), 46)
    body = ImageFont.truetype(str(fd / "spectral/Spectral-Regular.ttf"), 34)
    mono = ImageFont.truetype(str(fd / "ibmplexmono/IBMPlexMono-SemiBold.ttf"), 22)
    ink, ink2 = LIGHT["fg"], LIGHT["fg2"]
    d.text((80, 70), f"Free to read. {len(PLAN['chapters'])} chapters. US edition.", font=mono, fill=ink2)
    d.text((72, 118), "At Will", font=title, fill=ink)
    d.text((80, 300), "The coercive workplace", font=sub, fill=ink2)
    d.text((80, 372), "Re:  When your job uses your need for it", font=body, fill=ink)
    d.text((80, 416), "against you.", font=body, fill=ink)
    y = 500   # the double rule with Part I's brass tab, as on every page
    d.rectangle([80, y, 760, y + 3], fill=ink); d.rectangle([80, y + 9, 760, y + 10], fill=ink); d.rectangle([80, y - 1, 160, y + 4], fill=TABS["i"][0])
    d.text((80, 538), "Shae Stovell  ·  noblefathercreations.com/atwill", font=mono, fill=ink2)
    try:
        cov = Image.open(OUT / "cover.webp").convert("RGB")
        cov = cov.resize((330, int(330 * cov.height / cov.width)))
        im.paste(cov, (W - 330 - 70, (H - cov.height) // 2))
    except OSError:
        pass
    im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(OUT / "og.png", optimize=True)


# comments stay in this file, not in every page
CSS = re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", CSS, flags=re.S))

SEARCH_PRIVATE = True     # 12 Dec design audit: the search box sends no words to a server (engine reads them after "#", then wipes them)
COUNT_ALL = True          # 12 Dec design audit: one counting rule everywhere (contents, index, share card): every chapter page in the plan
SEARCH_SEALED = True      # skills sweep, 12 Dec: the search page's box has no name (Enter with scripts off sends no words) and no spellcheck
HOUSE_VEIL = False        # skills sweep, 12 Dec: the house's page-change veil is hidden here, so its 190ms wait on every link goes too
