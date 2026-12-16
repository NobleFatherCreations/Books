"""At Will's skin, v2 "Carbon copy" (design/atwill-v2/DESIGN-STATE.md, 14 Dec 2026).

Loaded by scripts/book/build_book.py, which runs this file with the engine's names already defined (BASE, URL, S, SH,
html, re, ico, mask, CH, ORDER, PLAN, PARTS, META, META_BODY, frame, contents_list, tools_list, OUT, ROOT).
Text never lives here: words are in content/atwill-v2/. The few words below are control labels and the cover's lines.

The idea: the book is your duplicate. Every page is the top sheet of a form; under it, in carbon blue, is the copy you
keep. The book's one piece of advice that runs through all nine parts is "keep your own record".
  - Type: Bricolage Grotesque, condensed and heavy, for titles and headings: the stamped header of a form, with a
    carbon-blue ghost struck under each letter; Fraunces for reading, its WONK italic for the reader's own questions.
    Red means safety and nothing else.
  - No buttons at the top. Leave is a red sheet corner at the bottom left, under the thumb, and first in the tab
    order. Help, Search, Contents and the ways to read sit on a canary tear-off stub at the bottom right.
  - The ways to read are the copies of the form: white (full read), canary (just the steps), grey (Discreet).
  - Signature: "Keep a copy". Every "Try this" block is a top sheet over its carbon. Drag its tab up (or press it) and
    the carbon slides out from under the sheet; it is your copy, stamped with today's date, with a Copy button.
    Scripts off: the carbon edge shows, the text is all there. Nothing is stored.
  - Plates (generated, design/atwill-v2/ASSETS.md): the hero stack on the cover page and one interlude at the end of
    each chapter, cut per breakpoint and theme. None on the safety page. None in Discreet mode.
Engine untouched: the bar, rail, dock and mode pills are reshaped by POST (the engine's default-off skin hook).
"""
import shutil as _shutil
from datetime import date as _date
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

# ---------------------------------------------------------------- colour (every text pair AA in both themes; DESIGN-STATE.md)
# bg = the desk/page, sheet = a top sheet, carbon = the copy you keep, canary = the second sheet (the stub, the summary),
# acc = carbon-blue ink, ghost = the struck offset under titles, safe = the one safety red.
# Direction A, "Copy desk" (owner pick 2026-12-15). Light: the canary copy is the desk, white originals lie on it,
# everything is typed in carbon-blue ink. Dark: the carbon paper itself (ultramarine) is the desk; the originals are
# deep-blue inked sheets edged in canary; the ink is warm paper white. Neither theme is an inversion of the other.
LIGHT = {"bg": "#f3e08a", "sheet": "#fffdf4", "fg": "#1b2780", "fg2": "#3d4688", "line": "#b9a65a", "acc": "#1e3bb8",
         "on-acc": "#ffffff", "carbon": "#e3e8fa", "carbon-line": "#b3bfec", "canary": "#f7e68c", "canary-soft": "#fff6c9",
         "on-canary": "#141a55", "ghost": "#97a3e4", "safe": "#b3261e", "safebg": "#fbeceb", "leave": "#b3261e",
         "leave-h": "#921d17", "grey": "#d9d2b0"}
DARK = {"bg": "#13228a", "sheet": "#0b1458", "fg": "#f4ecd0", "fg2": "#d6cfae", "line": "#3a50c4", "acc": "#ffe27a",
        "on-acc": "#0b1458", "carbon": "#1a2c9e", "carbon-line": "#4a5fd0", "canary": "#e8d26a", "canary-soft": "#16247a",
        "on-canary": "#0b1458", "ghost": "#4560ea", "safe": "#ffb4ab", "safebg": "#3a1030", "leave": "#c2372e",
        "leave-h": "#a82e26", "grey": "#2a3a9a"}

CRISIS = {"if-youre-not-safe-at-work"}                                  # no byline, no share line, no plate
TEL_PAGES = {"if-youre-not-safe-at-work", "where-to-check", "where-are-you-right-now", "legal-advice-with-no-money",
             "looking-after-yourself-while-you-fight", "when-your-visa-depends-on-the-job"}

# ---------------------------------------------------------------- fonts and plates (copied into the build, never fetched)
HERE = _Path(__file__).parent
# FACE display = Bricolage Grotesque (condensed, opsz 72): stamped form headers
# FACE reading = Fraunces (opsz 14, SOFT 0): the body text
# FACE questions = Special Elite (typewriter): the reader's own words, typed onto the form
FONT_FILES = ["awdisp-800", "awsans-650", "awsans-800", "awserif-400", "awserif-400i", "awserif-600", "awserif-900", "awglyph", "awtype-400"]
ART_FILES = sorted(p.name for p in (HERE / "art").glob("*.*"))


def _sync(src_dir, dest, want):
    dest.mkdir(parents=True, exist_ok=True)
    for name in want:
        s, d = src_dir / name, dest / name
        if not d.exists() or d.read_bytes() != s.read_bytes():
            _shutil.copyfile(s, d)
    for old in dest.iterdir():
        if old.is_file() and old.name not in want:
            old.unlink()


_sync(HERE / "f", OUT / "f", {f + ".woff2" for f in FONT_FILES})
_sync(HERE / "art", OUT / "art", set(ART_FILES))


def _face(fam, weight, style, file, rng=None):
    return (f"@font-face{{font-family:'{fam}';font-weight:{weight};font-style:{style};font-display:swap;"
            f"src:url({BASE}/f/{file}.woff2) format('woff2')" + (f";unicode-range:{rng}" if rng else "") + "}")


FONTS = "".join([
    _face("AWDisp", "600 900", "normal", "awdisp-800"),
    _face("AWSans", "400 700", "normal", "awsans-650"), _face("AWSans", "750 900", "normal", "awsans-800"),
    _face("AWSerif", "300 500", "normal", "awserif-400"), _face("AWSerif", "550 700", "normal", "awserif-600"),
    _face("AWSerif", "800 900", "normal", "awserif-900"), _face("AWSerif", "300 700", "italic", "awserif-400i"),
    _face("AWType", "400", "normal", "awtype-400"),
    # the glyphs neither family draws (the engine's "→" and the "▸" marker), from Spectral, by range only
    _face("AWGlyph", "300 900", "normal", "awglyph", "U+2192,U+25B8"),
])
PRELOAD = ["awdisp-800", "awserif-400", "awtype-400"]

# ---------------------------------------------------------------- icons: drawn for this book, office things (24px grid, 2px stroke)
_LIFE = '<path d="M6.5 3.5h3l1.6 4.2-2.2 1.4a11 11 0 0 0 5.9 5.9l1.4-2.2 4.2 1.6v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/>'  # Help: the handset
_SEARCH = '<path d="M14 21H5V3h9l4 4v3.5"/><circle cx="16" cy="16" r="3.4"/><path d="m18.5 18.5 3 3"/><path d="M8 8h4M8 11.5h3"/>'  # a page under the glass
_LIST = '<path d="M3 9h18v11H3z"/><path d="M3 9V5.5h7.5L12.5 9"/><path d="M7 13.5h10M7 16.5h6"/>'  # an index card with its tab
_LAYERS = '<path d="M9 3.5h11v14H9z"/><path d="M6 6.5v14h11"/><path d="M3 9.5v11"/><path d="M12.5 8h4.5M12.5 11h4.5"/>'  # three copies of the form
_X = '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>'


def _mask_svg(paths):
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' "
           f"stroke-linecap='round' stroke-linejoin='round'>{paths.replace(chr(34), chr(39))}</svg>")
    return 'url("data:image/svg+xml,' + _quote(svg, safe="") + '")'


def _vars(d):
    return ";".join(f"--{k}:{v}" for k, v in d.items())


CSS = """
:root{color-scheme:light dark;%LIGHT%;--disp:'AWDisp','AWGlyph',system-ui,sans-serif;--sans:'AWSans','AWGlyph',system-ui,sans-serif;
--body:'AWSerif','AWGlyph',Georgia,serif;--mono:var(--sans);--ease-out:cubic-bezier(.23,1,.32,1);--col:42rem;--stub-h:60px}
@media (prefers-color-scheme:dark){:root{%DARK%}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:24px;scroll-padding-bottom:96px}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.125rem/1.62 var(--body);text-rendering:optimizeLegibility;font-kerning:normal;
font-variant-numeric:lining-nums;padding-bottom:calc(var(--stub-h) + 24px + env(safe-area-inset-bottom))}
@media (min-width:700px){body{font-size:1.1875rem}}
a{color:var(--acc);text-decoration-thickness:1px;text-underline-offset:.2em;background:linear-gradient(var(--hl),var(--hl)) 0 88%/0 40% no-repeat}
@media (hover:hover) and (pointer:fine){a:hover{background-size:100% 40%;text-decoration-thickness:1.5px}}
@media (prefers-reduced-motion:no-preference){a{transition:background-size .22s var(--ease-out)}}
:is(.stub,.where,.next,.path,.results,.callnow,.loc,.bar,footer nav) a{background-image:none}
:focus-visible{outline:2.5px dashed var(--acc);outline-offset:3px;border-radius:0}
a,button,summary,label{-webkit-tap-highlight-color:rgba(242,223,114,.45)}.stub a,.stub summary,.tray button,.bar .leave{-webkit-tap-highlight-color:transparent}::selection{background:var(--canary);color:var(--on-canary)}
.sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap}
.skip{position:absolute;left:-999px;top:0;background:var(--sheet);color:var(--fg);padding:12px 16px;z-index:10000;border:2px solid var(--acc);font:650 1rem var(--sans)}.skip:focus{left:8px;top:8px}
/* ---------------------------------------------------------------- the frame: nothing at the top but the title strip */
.bar{display:contents}
.bar .home{display:flex;align-items:center;min-height:56px;max-width:calc(var(--col) + 40px);margin:0 auto;padding:6px 64px 0 20px;
font:900 1.0625rem/1 var(--disp);letter-spacing:-.01em;color:var(--fg);text-decoration:none}
.bar .home::before{content:"";flex:none;width:14px;height:18px;margin-right:10px;background:var(--sheet);box-shadow:3px 3px 0 var(--acc);border:1px solid var(--fg)}
/* Leave: a red sheet corner, bottom left, under the thumb (first stop in the tab order) */
.bar .leave{position:fixed;z-index:9100;left:8px;bottom:calc(8px + env(safe-area-inset-bottom));display:flex;align-items:center;justify-content:center;
height:var(--stub-h);min-width:96px;padding:0 18px 0 16px;background:var(--leave);color:#fff;font:900 1.125rem/1 var(--sans);letter-spacing:.005em;text-decoration:none;
clip-path:polygon(0 0,calc(100% - 14px) 0,100% 14px,100% 100%,0 100%);cursor:pointer}
.bar .leave::after{content:"";position:absolute;right:0;top:0;width:14px;height:14px;background:linear-gradient(225deg,transparent 50%,rgba(0,0,0,.28) 50%)}
.bar .leave:hover{background:var(--leave-h)}
.bar .leave:focus-visible{outline-offset:-5px;outline-color:#fff}
/* the desk under the tear-off: page text never shows between Leave and the stub */
body::after{content:"";position:fixed;left:0;right:0;bottom:0;z-index:8990;pointer-events:none;height:calc(var(--stub-h) + 16px + env(safe-area-inset-bottom));background:linear-gradient(to top,var(--bg) 78%,transparent)}
/* the stub: canary tear-off, perforated along its left edge */
.stub{position:fixed;z-index:9000;right:8px;left:112px;bottom:calc(8px + env(safe-area-inset-bottom));height:var(--stub-h);display:flex;align-items:stretch;
color:var(--on-canary);isolation:isolate}
/* the paper and its perforation sit on a layer of their own, so the mask never clips the tray above the stub */
.stub::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--canary);box-shadow:inset 0 0 0 1px rgba(20,26,85,.35);
-webkit-mask:radial-gradient(circle at 0 6px,transparent 3.2px,#000 3.6px) 0 0/100% 12px repeat-y;mask:radial-gradient(circle at 0 6px,transparent 3.2px,#000 3.6px) 0 0/100% 12px repeat-y}
.stub>a,.stub>details>summary{flex:1 1 0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-width:44px;padding:6px 2px 4px;
color:var(--on-canary);text-decoration:none;font:650 .8125rem/1 var(--sans);letter-spacing:.005em;cursor:pointer;list-style:none}
.stub>details{flex:1 1 0;display:flex}.stub>details>summary{width:100%}
.stub>details>summary::-webkit-details-marker{display:none}
.stub i{display:block;width:22px;height:22px;background:currentColor}
.stub .st-help i{%M_LIFE%}.stub .st-find i{%M_SEARCH%}.stub .st-toc i{%M_LIST%}.stub .st-read i{%M_LAYERS%}
.stub>a+a,.stub>a+details{border-left:1px dashed rgba(22,24,31,.35)}
.stub a:focus-visible,.stub summary:focus-visible{outline:2.5px dashed var(--on-canary);outline-offset:-6px}
.stub details[open]>summary{background:rgba(22,24,31,.1)}.stub>a[aria-current]{background:rgba(22,24,31,.1);box-shadow:inset 0 -4px 0 var(--on-canary)}
/* the ways to read: three copies of the form, fanned above the stub */
.tray{position:absolute;right:0;bottom:calc(var(--stub-h) + 10px);width:min(320px,calc(100vw - 16px));display:grid;gap:0;padding:0;filter:none}
.tray button{position:relative;display:flex;align-items:center;gap:12px;min-height:56px;padding:0 16px;margin:0 0 -1px;border:1px solid var(--fg);
background:var(--sheet);color:var(--fg);font:650 1rem/1.2 var(--sans);text-align:left;cursor:pointer}
.tray button:first-child{margin-right:16px}
.tray button:nth-child(2){background:var(--canary);color:var(--on-canary);margin-left:8px;margin-right:8px}
.tray button:nth-child(3){background:var(--grey);margin-left:16px}
.tray button:only-child{margin:0}
.tray [data-discreet]{margin-top:10px!important}.tray [data-discreet]::after{border-radius:3px!important}
.tray [data-discreet][aria-pressed=true]::after{background:currentColor;box-shadow:inset 0 0 0 3px var(--grey)}
@media (max-height:480px) and (min-width:360px){:root{--stub-h:48px}.stub>a,.stub>details>summary{flex-direction:row;gap:8px}.stub i{width:20px;height:20px}}@media (max-width:359px){.bar .leave{min-width:80px;padding:0 12px}.stub{left:96px}.stub>a,.stub>details>summary{font-size:.6875rem}}
@media (max-width:299px){body{padding-bottom:calc(var(--stub-h)*2 + 36px)}body::after{height:calc(var(--stub-h)*2 + 24px)}.bar .leave{right:4px;left:4px;min-width:0}.stub{left:4px;right:4px;bottom:calc(var(--stub-h) + 14px + env(safe-area-inset-bottom))}.stub>a,.stub>details>summary{font-size:0;gap:0;min-width:0}.stub i{width:24px;height:24px}}
.tray button::after{content:"";margin-left:auto;width:20px;height:20px;border:2px solid currentColor;border-radius:50%}
.tray button[aria-pressed=true]::after{background:currentColor;box-shadow:inset 0 0 0 3px var(--sheet)}
.tray button:nth-child(2)[aria-pressed=true]::after{box-shadow:inset 0 0 0 3px var(--canary)}
.tray button:nth-child(3)[aria-pressed=true]::after{box-shadow:inset 0 0 0 3px var(--grey)}
/* the house seal: a carbon-blue ink stamp, top right, still */
.nf-seal{position:absolute!important;top:6px!important;bottom:auto!important;right:10px!important;width:44px!important;height:44px!important;animation:none!important;
background:transparent!important;border:2px solid var(--acc)!important;color:var(--acc)!important;box-shadow:none!important;text-shadow:none!important;
transition:none!important;font:900 13px/1 var(--sans)!important;letter-spacing:.02em!important;transform:rotate(-8deg)!important}
.nf-seal:hover{color:var(--fg)!important;border-color:var(--fg)!important}
.nf-seal:focus-visible{outline:3px solid var(--acc)!important;outline-offset:2px!important}
.nf-close{font-size:0!important;min-width:44px!important;min-height:44px!important}.nf-close::before{content:"";display:block;width:20px;height:20px;margin:auto;background:currentColor;%M_X%}
.nf-veil,.nf-veil.nf-veil-out{opacity:0!important;animation:none!important;transition:none!important}
.prog{height:7px!important;background:var(--bg);box-shadow:0 1px 0 var(--line)}.prog i{display:block;height:4px!important;margin-top:1px}.prog i{background:repeating-linear-gradient(90deg,var(--acc) 0 9px,transparent 9px 13px)!important}
/* ---------------------------------------------------------------- the head: the top sheet, struck in heavy type */
.sky{position:relative;background:var(--bg);color:var(--fg);padding:16px 20px 0}
.sky .in,.wrap{max-width:var(--col);margin:0 auto;position:relative}
.sky .in::after{content:"";display:block;height:6px;margin-top:12px;background:radial-gradient(circle at 3px 3px,var(--fg2) 1.4px,transparent 1.9px) 0 0/10px 6px repeat-x}
.loc{margin:0 0 10px;font:italic 400 1rem/1.45 var(--body);color:var(--fg2)}
.loc a{color:var(--fg);text-decoration:none;display:inline-flex;align-items:center;min-height:44px;margin:-12px 0;font-style:normal;font:650 .9375rem/1.2 var(--sans)}
@media (hover:hover) and (pointer:fine){.loc a:hover{text-decoration:underline}}
h1{font:900 clamp(3rem,1.6rem + 6vw,5.75rem)/.9 var(--disp);letter-spacing:-.005em;margin:0 0 16px;color:var(--fg);text-wrap:balance;
text-shadow:.07em .02em 0 var(--ghost);overflow-wrap:break-word;hyphens:manual}
.q{margin:0;font:400 1.22rem/1.45 'AWType',var(--body);letter-spacing:-.01em;color:var(--fg);max-width:34rem}
.by{color:var(--fg2)!important;font:400 .9375rem/1.5 var(--body)!important;margin:14px 0 0!important;display:flex;flex-wrap:wrap;column-gap:18px}
.by a{color:var(--fg)!important}
.hrow{margin:12px 0 0!important}.sky:has(.hrow){padding-bottom:0}
.otp{background:transparent!important;border:0!important;border-radius:0!important;margin:0!important;font-size:1rem}
.otp summary{color:var(--acc)!important;padding:0!important;font:650 1rem/1 var(--sans)!important;min-height:44px;display:inline-flex!important}
.otp summary::before{content:""!important;width:8px;height:8px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(-45deg);margin:0 12px 0 2px!important}
.otp[open] summary::before{transform:rotate(45deg)}
.otp ol{padding:0 0 8px!important;counter-reset:o}.otp a{color:var(--fg)!important;border-top:1px solid var(--line)!important;font:400 1rem/1.35 var(--body)}
main{padding:0 20px 56px}
/* the short answer: a top sheet with the canary copy under it */
.short{max-width:var(--col);margin:14px auto 18px;background:var(--sheet);padding:18px 18px 20px;border:1px solid var(--fg);box-shadow:6px 6px 0 var(--canary),6px 6px 0 1px var(--fg)}
.short .lab{margin:0 0 6px;font:650 .9375rem/1.3 var(--sans);color:var(--acc)}
.short p{margin:0;font-size:1.25rem;line-height:1.5}
.notice{max-width:var(--col);margin:26px auto 36px;font-size:.875rem;line-height:1.5;color:var(--fg2)}
article{max-width:var(--col);margin:0 auto}
article p,article li{max-width:66ch}article p{margin:0 0 1em}
article h2{font:900 clamp(1.75rem,1.4rem + 1.4vw,2.25rem)/1.02 var(--disp);letter-spacing:0;margin:2.1em 0 .55em;color:var(--fg);text-wrap:balance;scroll-margin-top:24px}
article h3{font:650 1.15rem/1.3 var(--sans);margin:1.6em 0 .4em}
article ul,article ol{padding-left:1.25em;margin:0 0 1.2em}article li{margin:.35em 0}
article ol>li::marker{font:650 .9em var(--sans);color:var(--acc)}article ul>li::marker{content:"/  ";font:800 1em var(--sans);color:var(--acc)}
:is(.blk-summary,.blk-sheet,.sort,.callnow,.where,.next) li::marker{content:none}
.tbl{overflow-x:auto;margin:1.6em 0;border-top:3px solid var(--fg);border-bottom:1px solid var(--fg)}
table{border-collapse:collapse;width:100%;font-size:1rem;line-height:1.45;font-variant-numeric:tabular-nums}
th,td{text-align:left;vertical-align:top;padding:10px 14px 10px 0;border-bottom:1px solid var(--line)}tr:last-child td{border-bottom:0}
th{font:650 .875rem/1.35 var(--sans);color:var(--fg)}
summary{list-style:none}summary::-webkit-details-marker{display:none}
details.sources{max-width:var(--col);margin:3em auto 0;border-top:3px solid var(--fg);padding-top:4px;font-size:.95rem}
.wrap>details>summary{cursor:pointer;min-height:44px;display:flex;align-items:center;gap:12px;font:650 1rem var(--sans);color:var(--acc)}
details.sources summary{cursor:pointer;min-height:48px;display:flex;align-items:center;gap:12px;font:650 1rem/1.3 var(--sans);color:var(--fg)}
details.sources summary::before,details.more summary::before,.wrap>details>summary::before{content:"";flex:none;width:8px;height:8px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(-45deg)}
details.sources[open] summary::before,details.more[open] summary::before,.wrap>details[open]>summary::before{transform:rotate(45deg)}
details.sources ul{color:var(--fg2);padding-left:1.2em}details.sources li{margin:.5em 0;overflow-wrap:anywhere}
.next{max-width:var(--col);margin:48px auto 0}
.next h2{font:900 1.375rem/1.15 var(--disp);letter-spacing:-.015em;color:var(--fg);margin:0 0 10px}
.next ul{list-style:none;margin:0;padding:0}
.next li+li{margin-top:-1px}
.next a{display:block;padding:14px 16px;text-decoration:none;color:var(--fg);background:var(--sheet);border:1px solid var(--fg);font:650 1.0625rem/1.3 var(--sans)}
.next li:nth-child(2) a{margin-left:6px}.next li:nth-child(3) a{margin-left:12px}
.next a small{display:block;font:italic 400 .9375rem/1.3 var(--body);color:var(--fg2);margin-bottom:4px}
.end{border-top:0!important}.end a{color:var(--acc)}
footer{padding:32px 20px 40px;font-size:.9375rem;color:var(--fg2);background:var(--bg);border-top:6px solid transparent;
border-image:radial-gradient(circle at 3px 3px,var(--fg2) 1.4px,transparent 1.9px) 0 0 100% 0/6px 0 0 0 round}
footer a{color:var(--fg)}footer .wrap p{margin:0 0 10px}footer nav{display:flex;flex-wrap:wrap;gap:4px 18px}footer nav a{display:inline-flex;min-height:44px;align-items:center}
footer .disc{background:transparent!important;border:1px solid var(--fg2)!important;color:var(--fg)!important;border-radius:0!important;font:650 .9375rem/1 var(--sans)!important}
footer .disc[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
/* the safety page: call or text before anything else, no art, no stamped type */
.aw-crisis h1{font:900 clamp(2.25rem,1.8rem + 2vw,3rem)/1 var(--disp);text-shadow:none;animation:none}
.aw-crisis .q{font-style:normal}.aw-crisis .by span:last-child{display:none}
@media (max-width:599px){.aw-crisis .callnow{grid-template-columns:1fr}.aw-crisis .callnow a{flex-direction:row;justify-content:flex-start;align-items:center;gap:16px;min-height:64px}.aw-crisis .callnow b{flex:none;min-width:3.2ch}}
.callnow{list-style:none;max-width:var(--col);margin:24px auto 8px;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(9.5rem,1fr));gap:8px}
.callnow a{display:flex;flex-direction:column;justify-content:center;min-height:72px;padding:10px 14px;background:var(--leave);color:#fff;text-decoration:none;font:650 .95rem/1.3 var(--sans)}
.callnow b{font:900 1.75rem/1.05 var(--sans)}
a.tel{white-space:nowrap;font-weight:600;display:inline-block;padding:6px 2px;margin:-6px 0}
/* tools: Copy, Print, Clear */
.dv-copy,.aw-b{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;min-width:44px;padding:0 14px;flex:none;
border:1.5px solid var(--acc);background:var(--sheet);color:var(--acc);font:650 .95rem/1 var(--sans);cursor:pointer}
.dv-copy::before,.aw-copy::before{content:"";width:16px;height:16px;background:currentColor;%M_COPY%}
.aw-print::before{content:"";width:16px;height:16px;background:currentColor;%M_PRINTER%}
@media (hover:hover) and (pointer:fine){.dv-copy:hover,.aw-b:hover{background:var(--acc);color:var(--on-acc)}}
.aw-b.aw-quiet{border-color:var(--fg2);color:var(--fg)}
.aw-b,.dv-copy{max-width:100%;white-space:normal;text-align:left}
.aw-acts{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:14px 0 0}
.aw-note,.aw-own{font:400 .9375rem/1.45 var(--body);color:var(--fg2);margin:0 0 12px}
.aw-own{font-weight:600;color:var(--fg)}
.slot{color:var(--acc);font-weight:600;border-bottom:1.5px dotted var(--acc);padding:0 1px}
""" + SH.SHELL_CSS + """
.rail,.dock{display:none!important}
ul.checks input:checked{background:var(--acc) %I_CHECK% center/16px no-repeat!important}
/* one button look everywhere: a typewriter key on its shadow. Hover steps it up, a press pushes it down. */
.aw-b,.dv-copy,form.find button,footer .disc{box-shadow:3px 3px 0 var(--fg)!important;border-width:2px!important;transition:transform .16s var(--ease-out),box-shadow .16s var(--ease-out),background-color .16s ease!important}
@media (hover:hover) and (pointer:fine){.aw-b:hover,.dv-copy:hover,form.find button:hover,footer .disc:hover{transform:translate(-1px,-1px);box-shadow:4px 4px 0 var(--fg)!important}}
.aw-b:active,.dv-copy:active,form.find button:active,footer .disc:active{transform:translate(3px,3px)!important;box-shadow:0 0 0 var(--fg)!important}
ul.sort summary::after{box-shadow:2px 2px 0 var(--acc)}ul.sort details[open] summary::after{box-shadow:none;transform:translate(2px,2px)}
/* ---------------------------------------------------------------- blocks */
article .blk{margin:2.6rem 0;position:relative}
article .blk h2{font:900 1.375rem/1.15 var(--disp);letter-spacing:-.015em;margin:0 0 .5em;scroll-margin-top:24px}
article .blk>:last-child{margin-bottom:0}
/* the two-minute version: the canary second sheet */
article .blk-summary{margin-top:0;padding:16px 18px 6px;background:var(--canary-soft);border-top:3px solid var(--fg)}
article .blk-summary h2{font:650 1rem/1.3 var(--sans);letter-spacing:0;color:var(--fg);margin:0 0 6px}
article .blk-summary ul{list-style:none;padding:0;margin:0 0 .6em}
article .blk-summary li{position:relative;padding-left:1.3em;margin:.55em 0}
article .blk-summary li::before{content:"";position:absolute;left:0;top:.78em;width:.7em;height:2px;background:var(--fg)}
article .blk-summary li.aw-move{background:var(--carbon);color:var(--fg);padding:10px 12px 10px 1.9em;font-weight:600;box-shadow:3px 3px 0 var(--acc)}
article .blk-summary li.aw-move::before{left:.6em;top:1.38em;background:var(--acc)}
/* a scene: someone else's page, set in from a carbon hairline */
article .blk-scene{padding:2px 0 2px 20px;border-left:2px solid var(--carbon-line)}
article .blk-scene p:first-of-type{font:650 .875rem/1.4 var(--sans);color:var(--fg2);margin-bottom:.6em}
article .blk-scene p:first-of-type em{font-style:normal}
/* the decoder: three fields; the reply is the reader's carbon */
article .blk-decoder{border-top:3px solid var(--fg);border-bottom:1px solid var(--fg);padding:4px 0 10px}
.dv-p{display:block}
article .dv{margin:0;max-width:none;padding:12px 0;display:grid;gap:4px}
article .dv-why{border-top:1px dashed var(--line)}
.dv-l{font:650 .875rem/1.5 var(--sans);color:var(--fg2)}
.dv-say .dv-t{font-style:italic}
article .dv-reply{background:var(--carbon);padding:12px 14px;margin-top:4px;box-shadow:4px 4px 0 var(--acc)}
.dv-h{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
@media (min-width:640px){article .dv{grid-template-columns:10.5rem 1fr;column-gap:18px}article .dv-l{padding-top:.2em}
.dv-h{flex-direction:column;align-items:flex-start;justify-content:flex-start}}
/* messages to send (every blockquote in this book is one): the reader's carbon, with Copy */
article blockquote{margin:1.8em 0;padding:16px 18px;background:var(--carbon);font-size:1.0625rem;line-height:1.6;max-width:none;box-shadow:5px 5px 0 var(--acc)}
article blockquote p{margin:0 0 .7em;max-width:62ch}article blockquote p:last-of-type{margin-bottom:0}
blockquote .aw-acts{margin-top:12px;padding-top:12px;border-top:1px dashed var(--carbon-line)}
/* check yourself */
article .blk-sort{border-top:3px solid var(--fg)}
ul.sort{list-style:none;margin:0;padding:0;counter-reset:q}
ul.sort li{counter-increment:q;border-bottom:1px solid var(--line);margin:0;max-width:none}
ul.sort summary{cursor:pointer;display:grid;grid-template-columns:1.6em minmax(0,1fr) auto;overflow-wrap:anywhere;gap:10px;align-items:baseline;min-height:48px;padding:12px 0;font:650 1.0625rem/1.35 var(--sans)}
ul.sort summary::before{content:counter(q);font:900 1rem/1 var(--sans);color:var(--acc)}
ul.sort summary::after{content:"Show";font:650 .875rem/1 var(--sans);color:var(--acc);padding:8px 10px;border:1.5px solid var(--acc)}
ul.sort details[open] summary::after{content:"Hide"}
ul.sort details p{margin:0 0 14px 2.4em;padding:10px 12px;background:var(--carbon)}
/* ---------------------------------------------------------------- Keep a copy: the top sheet over its carbon */
article .blk-try{background:var(--sheet);border:1px solid var(--fg);padding:16px 18px 18px;box-shadow:0 9px 0 -1px var(--acc),0 9px 0 0 var(--fg);margin-bottom:3.2rem}
.blk-try::before{content:"Try this: " attr(data-arg);display:block;font:900 1.125rem/1.25 var(--disp);letter-spacing:-.01em;color:var(--fg);margin:0 0 8px}
.js article .blk-try.aw-kc{background:none;border:0;padding:0;box-shadow:none}
.js article .blk-try.aw-kc::before{display:none}
/* the top sheet stays flat and readable; the carbon is pulled out from under it, into the page flow */
.aw-top{position:relative;z-index:1;background:var(--sheet);border:1px solid var(--fg);padding:16px 18px 0}
.aw-top>.aw-h{display:block;font:900 1.25rem/1.15 var(--disp);margin:0 0 8px}
.aw-top>p:last-of-type{margin-bottom:0}
.aw-slot{display:grid;grid-template-rows:0fr;transition:grid-template-rows .26s cubic-bezier(.32,.72,0,1)}
.aw-slot>div{min-height:0;overflow:hidden;padding:0 10px 0 6px;margin:0 -10px 0 -6px}
.aw-kc.aw-open .aw-slot>div{padding-bottom:14px;margin-bottom:-14px}
.aw-kc:not(.aw-open) .aw-top{box-shadow:0 7px 0 -1px var(--carbon),0 7px 0 0 var(--acc)}
.aw-kc.aw-open .aw-slot{grid-template-rows:1fr}
.aw-kc.aw-drag .aw-slot{transition:none}
.aw-under{position:relative;margin:-1px 0 0 10px;background:var(--carbon);color:var(--acc);padding:16px 18px 18px;border:1px solid var(--acc);
box-shadow:0 6px 0 -1px var(--acc);transform:translateY(-34%);transform-origin:0 0;visibility:hidden;transition:transform .28s cubic-bezier(.23,1,.32,1),visibility 0s .28s}
.aw-kc.aw-open .aw-under{transform:translateY(0) rotate(-1deg);visibility:visible;transition-delay:0s}
.aw-kc.aw-drag .aw-under{transition:none}
.aw-under .aw-ghost{font:400 1rem/1.5 var(--body);text-shadow:.5px .35px 0 currentColor;margin:0 0 12px}
.aw-under .aw-ghost b{display:block;font:900 1.125rem/1.2 var(--disp);margin:0 0 6px}
.aw-stamp{display:inline-block;margin:0 0 12px;padding:6px 10px;border:2.5px solid var(--acc);color:var(--acc);font:800 .9375rem/1.1 var(--sans);transform:rotate(-3deg)}
.aw-under .aw-acts{margin:0}
.aw-lift{display:flex;align-items:center;justify-content:center;gap:10px;width:calc(100% + 36px);margin:14px -18px 0;min-height:48px;border:0;border-top:1px dashed var(--fg2);
background:var(--sheet);color:var(--acc);font:650 1rem/1 var(--sans);cursor:grab;touch-action:pan-x;user-select:none;-webkit-user-select:none}
.aw-lift::before{content:"";width:28px;height:4px;border-top:2px solid currentColor;border-bottom:2px solid currentColor}
.aw-lift:active{cursor:grabbing;background:var(--carbon)}
/* a warning, said plainly in the one safety red */
article .blk-warn{background:var(--safebg);border:2px solid var(--safe);padding:14px 18px}
.blk-warn::before{content:attr(data-arg);display:block;font:900 1.0625rem/1.3 var(--sans);color:var(--safe);margin:0 0 8px}
/* another book in the library */
article .blk-bridge{padding:14px 0 14px 40px;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.blk-bridge::before{content:"";position:absolute;left:2px;top:18px;width:24px;height:24px;background:var(--acc);%M_SIGNPOST%}
article .blk-bridge p{font-size:1rem}
/* a sheet: cut along the perforation; filled in on screen with scripts, printed blank without */
article .blk-sheet{padding:20px 18px 16px;background:var(--sheet);border:1px solid var(--fg);box-shadow:6px 6px 0 var(--carbon),6px 6px 0 1px var(--acc)}
article .blk-sheet::before{content:"";position:absolute;left:0;right:0;top:-10px;height:6px;background:radial-gradient(circle at 3px 3px,var(--fg2) 1.4px,transparent 1.9px) 0 0/10px 6px repeat-x}
article .blk-sheet h2{margin:1.1em 0 .3em}article .blk-sheet h2:first-of-type{margin-top:.1em}
article .blk-sheet ul{list-style:none;padding:0;margin:0 0 .6em}
article .blk-sheet li{line-height:1.9;padding:6px 0;margin:0;max-width:none;border-bottom:1px solid var(--line)}
.blk-sheet input{font:400 1rem/1.4 var(--body);color:var(--fg);background:var(--carbon);border:0;border-bottom:2px solid var(--acc);border-radius:0;
padding:8px 10px;min-height:44px;width:min(100%,17em);margin:2px 6px 2px 0;vertical-align:middle}
/* the interlude at a chapter's end: a plate, cut for the phone and for the desk */
.plate{max-width:var(--col);margin:56px auto 0;position:relative}
.plate picture,.plate img{display:block;width:100%;height:auto}
.plate img{aspect-ratio:4/5;object-fit:cover;box-shadow:8px 8px 0 var(--canary)}
@media (min-width:900px){.plate{max-width:min(var(--col),26rem);margin-left:auto;margin-right:auto}.plate img{aspect-ratio:9/16}}
/* Just the steps */
.steps :is(article,.aw-sec)>:not(.aw-sec):not(.blk-summary):not(.blk-try):not(.blk-decoder):not(.blk-warn):not(.blk-sheet):not(blockquote):not(p:has(+blockquote)):not(ul):not(ol):not(.tbl):not(h2:has(+ul,+ol,+.tbl,+blockquote)):not(p:has(a.tel,a[href$="/if-youre-not-safe-at-work"],a[href$="/where-to-check"])),
.steps details.sources,.steps .plate{display:none}
/* ---------------------------------------------------------------- the paper: grain on the desk, each section its own sheet */
html{background-color:var(--bg)}
body{background:transparent}.sky,.hero,footer{background:transparent}
body::after{background:linear-gradient(to top,var(--bg) 78%,transparent)}
article .aw-sec{position:relative;margin:2.75rem -8px 0;padding:8px 16px 22px;background:var(--sheet);border:1px solid var(--line);
box-shadow:5px 5px 0 -1px var(--sheet),5px 5px 0 0 var(--line)}
article .aw-sec,.short{background-image:linear-gradient(var(--fg),var(--fg)),linear-gradient(var(--fg),var(--fg));background-size:100% 5px,100% 1px;background-position:0 0,0 9px;background-repeat:no-repeat}
@media (prefers-color-scheme:light){article .aw-sec,.short{border-color:rgba(27,39,128,.3);box-shadow:7px 7px 0 -1px #f9f1d0,7px 7px 0 0 rgba(27,39,128,.38)}}
@media (prefers-color-scheme:dark){html{background-color:#13228a}body{background:linear-gradient(165deg,rgba(40,64,200,.45),transparent 45%,rgba(4,10,60,.35))}article .aw-sec,.short{border:0;box-shadow:7px 7px 0 -1px var(--sheet),7px 7px 0 0 var(--canary);background-image:radial-gradient(circle,var(--bg) 2.5px,transparent 3px);background-size:14px 14px;background-position:3px -7px;background-repeat:repeat-x}article .blk-summary{background:var(--canary-soft)}}
@media (min-width:700px){article .aw-sec{margin:3.25rem -28px 0;padding:12px 28px 28px}}
article .aw-sec>h2{margin-top:.9em}
article .aw-sec>h2::before{content:"";display:block;width:36px;height:5px;margin:0 0 14px;background:var(--acc);box-shadow:4px 4px 0 var(--canary)}
article .aw-sec>:last-child{margin-bottom:0}
article .aw-sec .blk-sheet{margin-left:0;margin-right:6px}
/* the first line of a chapter: a struck capital */
article:not(.aw-plain)>.blk-summary+p::first-letter{float:left;font:900 3.7em/.78 var(--body);color:var(--acc);margin:.08em .1em 0 -.02em;text-shadow:.05em .05em 0 var(--canary)}
/* bold lead-ins: a highlighter pass */
article li>strong:first-child,article p>strong:first-child:not(.dv-l){background:linear-gradient(100deg,transparent 0 .2em,var(--hl) .3em calc(100% - .3em),transparent calc(100% - .15em)) 0 72%/100% 46% no-repeat;
-webkit-box-decoration-break:clone;box-decoration-break:clone;padding:0 .15em;margin:0 -.15em}
:root{--hl:rgba(242,223,114,.75)}@media (prefers-color-scheme:dark){:root{--hl:rgba(227,207,99,.42)}article li>strong:first-child,article p>strong:first-child:not(.dv-l){background:none;color:var(--acc)}}
/* messages to send: a folded corner */
article blockquote{clip-path:polygon(0 0,calc(100% - 22px) 0,100% 22px,100% 100%,0 100%);box-shadow:none;border-left:5px solid var(--acc);position:relative}
article blockquote::before{content:"";position:absolute;right:0;top:0;width:22px;height:22px;background:linear-gradient(225deg,transparent 50%,var(--carbon-line) 50%)}
/* a made-up scene: a page from someone's notebook, its label stamped on */
article .blk-scene{padding:14px 18px 10px 22px;border-left:0;background:var(--sheet) repeating-linear-gradient(transparent 0 calc(1.62em - 1px),var(--carbon) calc(1.62em - 1px) 1.62em) 0 14px;
box-shadow:inset 3px 0 0 var(--acc),0 0 0 1px var(--line)}
article .aw-sec .blk-scene{box-shadow:inset 3px 0 0 var(--acc),0 0 0 1px var(--line),5px 5px 0 var(--carbon)}
article .blk-scene p:first-of-type{display:inline-block;padding:4px 10px;border:2px solid var(--acc);color:var(--acc);transform:rotate(-2deg);margin:2px 0 12px}
/* tables: shaded heads */
th{background:var(--carbon);padding-left:10px}td:first-child{padding-left:10px}
/* footer: the receipt torn off the bottom */
footer{padding-top:40px}
footer .wrap{background:var(--sheet);padding:28px 20px 24px;max-width:calc(var(--col) + 40px);border:1px solid var(--line);border-top:0;
-webkit-mask:conic-gradient(from 135deg at top,#0000,#000 1deg 89deg,#0000 90deg) 50% 0/16px 100%;mask:conic-gradient(from 135deg at top,#0000,#000 1deg 89deg,#0000 90deg) 50% 0/16px 100%}
footer .help{border-left:4px solid var(--safe);padding:6px 0 6px 12px;color:var(--fg)}
/* the stub on a wide screen: a tear-off, not a toolbar */
@media (min-width:900px){.stub{right:auto;width:440px}}
/* ---- round 5 (Gate 3 critic): the chapter head IS a printed form, not a header with a card under it ---- */
.sky .in{background:var(--sheet);border:2px solid var(--fg);border-top-width:10px;padding:14px 16px 16px;box-shadow:7px 7px 0 -2px var(--sheet),7px 7px 0 0 var(--fg)}
.sky .in::after{display:none}
.sky .in>:is(.loc,h1,.q,.by){position:relative;margin:0;padding:22px 0 10px;border-bottom:1px solid var(--fg)}
.sky .in>:is(.loc,h1,.q,.by)::before{position:absolute;left:0;top:4px;font:650 .8125rem/1 var(--sans);color:var(--fg2);letter-spacing:0;text-shadow:none;text-transform:none}
.sky .in>.loc{padding-top:22px}.sky .in>.loc::before{content:"Filed under"}
.sky .in>h1{padding-top:26px}.sky .in>h1::before{content:"Subject";font-size:.8125rem}
.sky .in>.q{padding-top:24px;line-height:28px!important;background:repeating-linear-gradient(transparent 0 27px,var(--line) 27px 28px) 0 24px/100% calc(100% - 34px) no-repeat}
.sky .in>.q::before{content:"Your question, in your words"}.sky .in>.q{border-bottom:0!important;padding-bottom:0!important;background-size:100% calc(100% - 24px)!important}
.sky .in>.by{display:grid!important;grid-template-columns:minmax(0,1fr) auto;gap:0;padding:0;border-bottom:0}.sky .in>.by>span:first-child{grid-column:1 / -1;border-right:0;border-bottom:1px solid var(--line)}
.nf-seal{display:none!important}.sky .in>.by::before{content:none}.sky .in>.by>span:only-child{padding-left:0;border-right:0}
.sky .in>.by>span{padding:6px 12px 6px 0;border-right:1px solid var(--line)}.sky .in>.by>span:last-child{border-right:0;padding-left:12px}
.sky .in>.hrow{margin-top:6px}
.aw-crisis .sky .in>.q{background:none}.aw-crisis .sky .in>.loc,.aw-crisis .sky .in>.by{display:none!important}.aw-crisis .sky .in{padding-bottom:4px}.aw-crisis .sky .in>.q{border-bottom:0;padding-bottom:4px}.aw-crisis .callnow{margin-top:16px}
@media (prefers-color-scheme:dark){.sky .in{border-color:var(--canary);box-shadow:7px 7px 0 -2px var(--sheet),7px 7px 0 0 var(--canary)}.sky .in>:is(.loc,h1,.q){border-bottom-color:var(--line)}}
@media (min-width:1100px){
 .sky .in{max-width:66rem;display:grid;grid-template-columns:minmax(0,1fr) 15rem;column-gap:28px;padding:18px 28px 20px}
 .sky .in>h1{grid-column:1;grid-row:1 / span 2;font-size:clamp(4.5rem,2rem + 4.6vw,7.25rem)!important;line-height:.88!important;border-bottom:0;align-self:start}
 .sky .in>.loc{grid-column:2;grid-row:1}
 .sky .in>.by{grid-column:2;grid-row:2;grid-template-columns:1fr;align-self:start}.sky .in>.by>span{border-right:0;border-bottom:1px solid var(--line)}
 .sky .in>.q{grid-column:1 / -1;grid-row:3;font-size:1.4rem!important;line-height:32px!important;background:repeating-linear-gradient(transparent 0 31px,var(--line) 31px 32px) 0 24px/100% calc(100% - 34px) no-repeat}
 .sky .in>.hrow{grid-column:1 / -1}
 .sky .in>.by>span:last-child{padding-left:0}.sky .in>.q{max-width:none}
 body:not(.aw-crisis) main#text:has(article)>.short{max-width:calc(var(--col) + 56px);padding-left:28px;padding-right:28px}
 body:not(.aw-crisis) main#text:has(article){box-sizing:border-box;max-width:66rem;margin:0 auto;padding-left:0;padding-right:calc(24rem - 56px)}
 .hero .in{display:block!important;width:fit-content!important;min-width:30rem;max-width:min(56vw,52rem)!important;margin:12vh 0 0 6vw!important;padding:18px 28px 24px!important}
 .hero .in>h1{font-size:clamp(6rem,10vw,10.5rem)!important;line-height:.94!important;padding-bottom:8px!important;border-bottom:1px solid var(--fg)!important}
 .hero .in>.sub{margin-top:16px!important}
}
html:has([data-discreet][aria-pressed=true]) .sky .in{border:0;box-shadow:none;background:none;padding:0}
html:has([data-discreet][aria-pressed=true]) .sky .in>:is(.loc,h1,.q,.by){border:0;background:none}
html:has([data-discreet][aria-pressed=true]) .sky .in>:is(.loc,h1,.q)::before{content:none}
/* 3 the photographs sit on THIS desk: multiply onto the canary in light, a blue duotone in dark */
.plate-hero,.plate{background:var(--bg)}
@media (prefers-color-scheme:light){:is(.plate-hero,.plate) img{mix-blend-mode:multiply}}
@media (prefers-color-scheme:dark){:is(.plate-hero,.plate) img{mix-blend-mode:luminosity;opacity:.92}}
html:has([data-discreet][aria-pressed=true]) :is(.plate-hero,.plate) img{mix-blend-mode:normal;opacity:1}
/* 4 the copy looks carbon: grain, smudged blue type */
.aw-under{background:var(--carbon) url(/atwill/art/grain-l.png) 0 0/192px}
.aw-under .aw-ghost{text-shadow:.5px .35px 0 currentColor,0 0 .7px currentColor}
/* small: 44px byline target */
.by a{display:inline-block;min-height:44px;line-height:44px;margin-block:-12px}
/* safety page: 911 leads, 988 rows outlined */
.aw-crisis .callnow li:first-child a{min-height:84px}.aw-crisis .callnow li:first-child b{font-size:2.4rem}
.aw-crisis .callnow li+li a{background:var(--sheet);color:var(--safe);border:2px solid var(--leave)}
@media (prefers-color-scheme:dark){.aw-crisis .callnow li+li a{color:#ffd6d1}}
html:has([data-discreet][aria-pressed=true]){background-image:none;--hl:transparent}html:has([data-discreet][aria-pressed=true]){--bg:#ffffff;--sheet:#ffffff;--fg:#222222;--fg2:#555555;--line:#dddddd;--acc:#2a4f8f;--on-acc:#fff;--carbon:#f2f2f2;--carbon-line:#ccc;--canary:#eeeeee;--canary-soft:#f6f6f6;--on-canary:#222;--ghost:transparent;--grey:#ddd;background-color:#fff}@media (prefers-color-scheme:dark){html:has([data-discreet][aria-pressed=true]){--bg:#1e1e1e;--sheet:#1e1e1e;--fg:#dddddd;--fg2:#aaaaaa;--line:#3a3a3a;--acc:#9db4d6;--on-acc:#1e1e1e;--carbon:#2a2a2a;--carbon-line:#444;--canary:#333333;--canary-soft:#262626;--on-canary:#dddddd;--grey:#3a3a3a;background-color:#1e1e1e}}html:has([data-discreet][aria-pressed=true]) body{background:none}html:has([data-discreet][aria-pressed=true]) :is(article .aw-sec,.short,.path>li){background-image:none!important;border:0!important;box-shadow:none!important}html:has([data-discreet][aria-pressed=true]) :is(.q,.hero .sub){font-family:var(--body)}html:has([data-discreet][aria-pressed=true]) .stub::before{box-shadow:none}html:has([data-discreet][aria-pressed=true]) .nf-seal{color:var(--fg2)!important;border-color:var(--line)!important}
html:has([data-discreet][aria-pressed=true]) :is(article .aw-sec,footer .wrap){box-shadow:none!important;-webkit-mask:none;mask:none}
html:has([data-discreet][aria-pressed=true]) article .aw-sec>h2::before{display:none}
html:has([data-discreet][aria-pressed=true]) :is(.aw-b,.dv-copy,form.find button,footer .disc){box-shadow:none!important}
html:has([data-discreet][aria-pressed=true]) .path h3 small{transform:none}
html:has([data-discreet][aria-pressed=true]) article>.blk-summary+p::first-letter{float:none;font:inherit;color:inherit;text-shadow:none;margin:0}
html:has([data-discreet][aria-pressed=true]) article .blk-scene p:first-of-type{transform:none}
html:has([data-discreet][aria-pressed=true]) article .blk-scene{background-image:none}
/* Discreet mode: a plain grey document. No plates, no carbon, no heavy type, no canary; the tab reads "Reading" */
html:has([data-discreet][aria-pressed=true]){--bg:#fff;--sheet:#fff;--carbon:#f2f2f2;--carbon-line:#ccc;--canary:#e8e8e8;--canary-soft:#f6f6f6;--acc:#2b4a8a;--ghost:transparent;--fg:#222;--fg2:#555;--leave:#555;--leave-h:#333;--grey:#e8e8e8}
@media (prefers-color-scheme:dark){html:has([data-discreet][aria-pressed=true]){--bg:#1e1f22;--sheet:#1e1f22;--carbon:#2a2b2f;--carbon-line:#444;--canary:#2f3034;--canary-soft:#26272b;--acc:#9fb3e6;--fg:#e2e2e2;--fg2:#a8a8a8;--on-canary:#e2e2e2;--leave:#4a4b50;--leave-h:#5a5b60;--grey:#3a3b40}}
html:has([data-discreet][aria-pressed=true]) h1{font:600 1.5rem/1.25 var(--sans)!important;letter-spacing:0!important;text-shadow:none!important}
html:has([data-discreet][aria-pressed=true]) :is(.plate,.plate-hero,.cover-foot img){display:none!important}
html:has([data-discreet][aria-pressed=true]) :is(.short,.next a,blockquote,.dv-reply,.blk-try,.blk-sheet,li.aw-move,.aw-under){box-shadow:none!important;transform:none!important}
html:has([data-discreet][aria-pressed=true]) .stub::before{-webkit-mask:none;mask:none;border:1px solid var(--fg2)}
html:has([data-discreet][aria-pressed=true]) .hero{min-height:0!important;padding-top:24px!important}
html:has([data-discreet][aria-pressed=true]) .bar .home::before,html:has([data-discreet][aria-pressed=true]) .aw-stamp{display:none}
/* the one-page book and the contents page */
#the-parts,#text section>h2{color:var(--fg)!important}
/* motion: one strike when a title lands, a spring on Keep a copy, a lift as the head scrolls away. Under reduced
   motion the strike and the spring's overshoot go; scroll-linked motion and dragging stay (the reader drives them). */
@media (prefers-reduced-motion:no-preference){
h1{animation:aw-strike .36s cubic-bezier(.23,1,.32,1) both}
.aw-b,.dv-copy,.stub>a,.stub summary,.tray button,.bar .leave{transition:background-color .18s ease,color .18s ease,transform .16s var(--ease-out)}
.stub>a:active,.stub summary:active,.tray button:active{transform:scale(.97)}
details.sources summary::before,details.more summary::before{transition:transform .2s var(--ease-out)}
ul.sort details[open] p{animation:aw-in .18s var(--ease-out)}.otp[open] ol{animation:aw-in .18s var(--ease-out)}
.tray{transform-origin:100% 100%}.stub details[open] .tray button{animation:aw-fan .2s var(--ease-out) both}.stub details[open] .tray button:nth-child(2){animation-delay:.03s}.stub details[open] .tray button:nth-child(3){animation-delay:.06s}}
@keyframes aw-strike{from{text-shadow:0 0 0 transparent}}
@keyframes aw-in{from{opacity:0;transform:translateY(-3px)}}
@keyframes aw-fan{from{opacity:0;transform:translateY(10px) scale(.97)}}
@supports (animation-timeline:view()){
.sky .in{animation:aw-liftaway linear both;animation-timeline:view();animation-range:exit 10% exit 100%}
.plate img{animation:aw-settle linear both;animation-timeline:view();animation-range:entry 0% cover 45%}}
@keyframes aw-liftaway{to{transform:translateY(-18px) rotate(-.8deg);opacity:.55}}
@keyframes aw-settle{from{transform:translateY(28px) rotate(1.4deg);box-shadow:0 0 0 var(--canary)}}
@media (prefers-reduced-motion:reduce){h1,.tray button,ul.sort details p,.otp ol{animation:none!important}.aw-slot,.aw-under{transition:none!important}*{transition-property:color,background-color,border-color,opacity!important}}
@media (forced-colors:active){.bar .leave,.stub{forced-color-adjust:none;border:2px solid CanvasText}
.stub i,.dv-copy::before,.aw-copy::before,.aw-print::before,.blk-bridge::before,.nf-close::before{forced-color-adjust:none;background:CanvasText}}
@media print{@page{margin:14mm}html{background:#fff;color-scheme:light}body{background:#fff;color:#000;font-size:11.5pt;padding:0}
.bar,.stub,.nf-seal,#nf-chrome,.next,footer nav,.skip,.prog,.rail,.dock,.hrow,.share,.dv-copy,.aw-acts,footer .disc,.plate,.plate-hero,.aw-slot,.aw-lift{display:none!important}
.aw-sec{box-shadow:none!important;border:0!important;margin:0!important;padding:0!important}footer .wrap{-webkit-mask:none!important;mask:none!important}html{background:#fff!important}.sky{padding:0}.sky .in::after{background:none;border-top:1pt dashed #000;height:0}h1{text-shadow:none;font-size:22pt;animation:none}
.loc,.loc a,.q,.by,h1{color:#000!important}a{color:#000}article a[href^="http"]::after{content:" (" attr(href) ")";font-size:.85em;overflow-wrap:anywhere}
article blockquote,article .dv-reply,article .blk-try,article .blk-sheet,article .blk-summary,article .blk-summary li.aw-move,.short,.aw-top{background:none!important;box-shadow:none!important;border-color:#000!important;transform:none!important}
article .blk-sheet{break-before:page;break-after:page}article .blk{break-inside:avoid}ul.sort details p{display:block!important}
.blk-sheet input{border:0;border-bottom:1px solid #000;background:none;color:#000}
html.print-one .sky,html.print-one footer,html.print-one main>:not(article),html.print-one :is(article,.aw-sec)>:not(.printing):not(:has(.printing)){display:none!important}
html.print-one .printing{break-before:auto;break-after:auto}}
"""

COVER_CSS = """
/* the cover page: the stack on the desk, the title struck into the empty half */
.hero{position:relative;padding:0;min-height:min(64svh,620px);display:flex;flex-direction:column;justify-content:flex-start;overflow:hidden;background:var(--bg)}
.plate-hero{position:absolute;inset:0;z-index:0;margin:0}
.plate-hero img{width:100%;height:100%;object-fit:cover;object-position:50% 0;display:block}
.hero .in{position:relative;z-index:1;width:100%;max-width:calc(var(--col) + 40px);margin:0 auto;padding:64px 20px 24px}
.hero .in::after{display:none}
.hero h1{font-size:clamp(5.25rem,3rem + 10vw,11rem);line-height:.86;letter-spacing:-.01em;margin:0 0 .2em;text-shadow:.07em .02em 0 var(--ghost)}
.hero .sub{font:400 1.3rem/1.35 'AWType',var(--body);color:var(--fg);margin:0;max-width:20rem}
@media (max-width:899px){.hero{min-height:0}.plate-hero{position:static;order:2}.plate-hero img{height:auto;aspect-ratio:4/3;object-position:50% 72%}.hero .in{padding:18px 16px 16px;margin:16px 20px 0;width:auto;align-self:stretch}}
@media (min-width:900px){.hero{min-height:min(86vh,56.25vw)}.plate-hero img{object-position:100% 50%}
.hero .in{max-width:1240px;padding:15vh 48px 48px}body:has(.hero) .bar .home{max-width:1240px;padding-left:48px}.hero .sub{font-size:1.6rem;max-width:26rem}}
.lead{max-width:var(--col);margin:28px auto 0}
.lead .q{font-style:normal;font-size:1.25rem;line-height:1.5;margin:0 0 24px;max-width:none}
.safe{max-width:var(--col);margin:0 auto 44px;background:var(--safebg);border:2px solid var(--safe);padding:14px 16px;font-size:1rem}
.safe a{color:var(--safe);font-weight:600}
.sec{max-width:var(--col);margin:0 auto 64px}.sec{position:relative;background:var(--sheet);border:1px solid var(--line);padding:20px 16px 24px;margin-left:-8px;margin-right:-8px;background-image:linear-gradient(var(--fg),var(--fg)),linear-gradient(var(--fg),var(--fg));background-size:100% 5px,100% 1px;background-position:0 0,0 9px;background-repeat:no-repeat}@media (min-width:700px){.sec{margin-left:auto;margin-right:auto;padding:28px 28px 32px;max-width:calc(var(--col) + 56px)}}@media (prefers-color-scheme:light){.sec{border-color:rgba(27,39,128,.3);box-shadow:7px 7px 0 -1px #f9f1d0,7px 7px 0 0 rgba(27,39,128,.38)}}@media (prefers-color-scheme:dark){.sec{border:0;box-shadow:7px 7px 0 -1px var(--sheet),7px 7px 0 0 var(--canary);background-image:radial-gradient(circle,var(--bg) 2.5px,transparent 3px);background-size:14px 14px;background-position:3px -7px;background-repeat:repeat-x}}
.sec .path>li{background:none!important;border:0!important;box-shadow:none!important;margin:0 0 32px!important;padding:0!important}
html:has([data-discreet][aria-pressed=true]) .sec{background-image:none!important;border:0!important;box-shadow:none!important}
.sec>h2,.wrap>h2{font:900 clamp(2.4rem,1.8rem + 2.6vw,3.5rem)/.92 var(--disp);letter-spacing:0;color:var(--fg);margin:0 0 10px;scroll-margin-top:24px;text-shadow:.07em .02em 0 var(--ghost)}
.lede{color:var(--fg2);margin:0 0 18px}
.where{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr;gap:0}
@media (min-width:620px){.where.tiles{grid-template-columns:1fr 1fr;column-gap:16px}}
.where li{margin:0 0 -1px}
.where a{display:flex;align-items:center;gap:14px;min-height:60px;padding:12px 16px;background:var(--sheet);border:1px solid var(--fg);color:var(--fg);text-decoration:none;font:650 1.0625rem/1.3 var(--sans)}
.where a::before{content:"";flex:none;width:16px;height:3px;background:var(--acc)}
@media (hover:hover) and (pointer:fine){.where a:hover{background:var(--carbon)}}
.where a:active{background:var(--carbon)}
details.more{margin-top:10px}details.more summary{cursor:pointer;min-height:48px;display:flex;align-items:center;gap:12px;font:650 1rem var(--sans);color:var(--acc)}
form.find{display:flex;gap:0}
form.find{gap:12px;align-items:flex-end}form.find input{flex:1;min-width:0;min-height:52px;padding:0 4px;border-radius:0;border:0;border-bottom:2px solid var(--fg);background:transparent;color:var(--fg);font:italic 1.125rem var(--body)}
form.find button{min-height:52px;padding:0 20px;border-radius:0;border:2px solid var(--fg);background:var(--fg);color:var(--bg);font:800 1rem var(--sans);cursor:pointer}
.path{list-style:none;margin:0;padding:0}.path>li{margin:0 -8px 44px;padding:20px 16px 8px;background:var(--sheet);border:1px solid var(--line);background-image:linear-gradient(var(--fg),var(--fg)),linear-gradient(var(--fg),var(--fg));background-size:100% 5px,100% 1px;background-position:0 0,0 9px;background-repeat:no-repeat}@media (prefers-color-scheme:light){.path>li{border-color:rgba(27,39,128,.3);box-shadow:7px 7px 0 -1px #f9f1d0,7px 7px 0 0 rgba(27,39,128,.38)}}@media (prefers-color-scheme:dark){.path>li{border:0;box-shadow:7px 7px 0 -1px var(--sheet),7px 7px 0 0 var(--canary);background-image:radial-gradient(circle,var(--bg) 2.5px,transparent 3px);background-size:14px 14px;background-position:3px -7px;background-repeat:repeat-x}}@media (min-width:700px){.path>li{margin:0 -28px 52px;padding:24px 28px 12px}}
.path h3{display:flex;align-items:baseline;gap:12px;font:900 1.5rem/1.1 var(--disp);letter-spacing:-.02em;margin:0;padding:0 0 10px;border-bottom:3px solid var(--fg)}
.path h3 small{flex:none;font:800 .8125rem/1 var(--sans);color:var(--acc);border:2px solid var(--acc);padding:5px 7px 4px;transform:rotate(-4deg);letter-spacing:.04em}
.path ol{list-style:none;margin:0;padding:0;counter-reset:c}.path ol li{counter-increment:c;border-bottom:1px solid var(--line)}
.path ol a{display:grid;grid-template-columns:2.2em 1fr;column-gap:8px;padding:12px 0;text-decoration:none;color:var(--fg)}
.path ol a::before{content:counter(c);grid-row:1 / span 2;font:900 1.0625rem/1.45 var(--sans);color:var(--acc)}
.path ol a b{font:650 1.0625rem/1.35 var(--sans)}.path ol a span{color:var(--fg2);font-size:.95rem;line-height:1.45}
@media (hover:hover) and (pointer:fine){.path ol a:hover b{text-decoration:underline}}
.results{list-style:none;padding:0;margin:20px 0 0;border-top:3px solid var(--fg)}.results li{border-bottom:1px solid var(--line)}
.results a{display:block;padding:12px 0;text-decoration:none;color:var(--fg);font:650 1.0625rem/1.3 var(--sans)}
.results a span{display:block;color:var(--fg2);font:400 .95rem/1.45 var(--body)}
.cover-foot{display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:end}
@media (max-width:299px){.cover-foot{grid-template-columns:1fr}a.tel{white-space:normal}main,footer{overflow-wrap:anywhere}h1{font-size:2.25rem}.hero h1{font-size:3.5rem}.hero{min-height:0}.plate-hero{position:static;order:2}.plate-hero img{height:auto;aspect-ratio:3/4}.hero .in{padding-top:24px}main :is(h2,h3,.aw-h){overflow-wrap:break-word;hyphens:auto}}
.path ol a{overflow-wrap:anywhere}
.cover-foot img{width:clamp(96px,28vw,180px);height:auto;box-shadow:6px 6px 0 var(--canary)}

/* ---------------------------------------------------------------- the exhibit: each chapter's own photograph, a print clipped to the form */
.sky .in>.aw-exhibit{position:relative;margin:18px 4px 10px;padding:8px 8px 22px;background:#fffef8;box-shadow:0 1px 0 rgba(27,39,128,.25),0 6px 14px -6px rgba(20,26,85,.45);transform:rotate(-1.1deg)}
.sky .in>.aw-exhibit img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}
.sky .in>.aw-exhibit::before{content:"";position:absolute;z-index:1;top:-14px;right:22%;width:14px;height:40px;border:2.5px solid #8d97b8;border-radius:8px;border-bottom-color:#8d97b8;box-shadow:inset 0 0 0 2.5px transparent;background:linear-gradient(#8d97b8,#8d97b8) 50% 6px/2.5px 22px no-repeat}
@media (prefers-color-scheme:dark){.sky .in>.aw-exhibit{background:#f4ecd0;box-shadow:0 6px 16px -6px rgba(0,0,20,.7)}.sky .in>.aw-exhibit img{filter:saturate(.92)}}
@media (min-width:1100px){
 .sky .in{grid-template-columns:minmax(0,1fr) 19rem}
 .sky .in:has(>.aw-exhibit){grid-template-rows:auto auto auto 1fr}
 .sky .in:has(>.aw-exhibit)>h1{grid-column:1;grid-row:1}
 .sky .in:has(>.aw-exhibit)>.q{grid-column:1;grid-row:2}
 .sky .in:has(>.aw-exhibit)>.loc{grid-column:1;grid-row:3;border-bottom:1px solid var(--line)}
 .sky .in:has(>.aw-exhibit)>.by{grid-column:1;grid-row:4}
 .sky .in>.aw-exhibit{grid-column:2;grid-row:1 / span 4;align-self:start;margin:10px 0 12px}
 .sky .in:has(>.aw-exhibit)>.hrow{grid-row:5}
}
html:has([data-discreet][aria-pressed=true]) .aw-exhibit{display:none}
@media print{.aw-exhibit{display:none}}

/* ---------------------------------------------------------------- polish 16 Dec: one left edge, every text page on a sheet */
main#text>.wrap:has(>.lede){position:relative;background:var(--sheet);border:1px solid rgba(27,39,128,.3);padding:20px 18px 24px!important;margin:24px 16px 0;max-width:calc(var(--col) + 40px);
background-image:linear-gradient(var(--fg),var(--fg)),linear-gradient(var(--fg),var(--fg));background-size:100% 5px,100% 1px;background-position:0 0,0 9px;background-repeat:no-repeat;box-shadow:7px 7px 0 -1px #f9f1d0,7px 7px 0 0 rgba(27,39,128,.38)}
main#text>.wrap:has(>.lede)>.lede:first-child{margin-top:8px}
@media (prefers-color-scheme:dark){main#text>.wrap:has(>.lede){border:0;box-shadow:7px 7px 0 -1px var(--sheet),7px 7px 0 0 var(--canary)}}
/* the whole book: each chapter is its own sheet inside the bound copy, not a sheet in a sheet */
main#text>.wrap:has(>section[id]){background:none!important;border:0!important;box-shadow:none!important;padding:0!important}
main#text>.wrap:has(>section[id])>:is(.lede,ol){background:var(--sheet);margin:0 0 32px;padding:16px 18px;border:1px solid rgba(27,39,128,.3)}
main#text>.wrap>section[id]{background:var(--sheet);border:1px solid rgba(27,39,128,.3);border-top:5px solid var(--fg);padding:8px 18px 20px;margin:0 0 40px;box-shadow:7px 7px 0 -1px #f9f1d0,7px 7px 0 0 rgba(27,39,128,.38)}
main#text>.wrap>section[id] .short{background:var(--carbon)!important;border:0!important;box-shadow:none!important;background-image:none!important;padding:12px 14px!important}
@media (prefers-color-scheme:dark){main#text>.wrap:has(>section[id])>:is(.lede,ol),main#text>.wrap>section[id]{border-color:var(--line)}main#text>.wrap>section[id]{border-top-color:var(--canary);box-shadow:7px 7px 0 -1px var(--sheet),7px 7px 0 0 var(--canary)}}
html:has([data-discreet][aria-pressed=true]) :is(main#text>.wrap:has(>.lede),main#text>.wrap>section[id],main#text>.wrap:has(>section[id])>:is(.lede,ol)){background:none!important;border:0!important;box-shadow:none!important;background-image:none!important}
@media (min-width:700px){main#text>.wrap:has(>.lede){padding:24px 28px 28px!important}}
@media (min-width:1100px){
 main#text:has(>.wrap>.lede){box-sizing:border-box;max-width:66rem;margin:0 auto;padding:0 calc(24rem - 56px) 0 0}
 main#text>.wrap:has(>.lede){margin:32px 0 0;max-width:none}
 body:not(:has(.hero)) footer{box-sizing:border-box;max-width:66rem;margin:0 auto;padding-right:calc(24rem - 56px)}
 body:not(:has(.hero)) footer .wrap{margin-left:0;max-width:calc(var(--col) + 56px)}
 body.aw-crisis main#text:has(article){box-sizing:border-box;max-width:66rem;margin:0 auto;padding-left:0;padding-right:calc(24rem - 56px)}
 body.aw-crisis main#text:has(article)>:is(.short,.callnow){max-width:calc(var(--col) + 56px);margin-left:0}
}
@media (max-width:519px){.find{flex-wrap:wrap;row-gap:12px}form.find input{flex:1 1 100%;min-width:0}form.find button{flex:0 0 auto}}
.results:empty{display:none!important}
main#text>.wrap>section[id]>h2:first-child{margin-top:16px!important}
@media print{main#text>.wrap,main#text>.wrap>section[id]{box-shadow:none!important;border:0!important;background:none!important}}
/* ---------------------------------------------------------------- the copy set: each Part on its own copy stock */
:root{--stock:#f3e08a}html[data-part=ii],#part-ii{--stock:#f4c9d3}html[data-part=iii],#part-iii{--stock:#ecc466}html[data-part=iv],#part-iv{--stock:#cfe3b8}html[data-part=v],#part-v{--stock:#c3d8ef}html[data-part=vi],#part-vi{--stock:#ecdcb9}html[data-part=vii],#part-vii{--stock:#ddcdea}html[data-part=viii],#part-viii{--stock:#f3c7ab}
@media (prefers-color-scheme:light){
html[data-part]{--bg:var(--stock)}
html{background-image:radial-gradient(85% 900px at 36% -140px,rgb(255 253 240/.55),rgb(255 253 240/0) 72%),linear-gradient(90deg,rgb(90 60 0/.08),rgb(90 60 0/0) 12%,rgb(90 60 0/0) 88%,rgb(90 60 0/.08)),url(/atwill/art/grain-l.png);background-size:100% 1100px,100% 100%,256px;background-repeat:no-repeat,no-repeat,repeat}
.path>li{box-shadow:8px 8px 0 -1px #fffdf4,8px 8px 0 0 rgba(27,39,128,.38),20px 18px 0 -1px var(--stock),20px 18px 0 0 rgba(27,39,128,.34)}
}
@media (prefers-color-scheme:dark){
html{background-image:radial-gradient(85% 900px at 36% -140px,rgb(90 120 255/.30),rgb(90 120 255/0) 72%),url(/atwill/art/grain-d.png);background-size:100% 1100px,256px;background-repeat:no-repeat,repeat}
html[data-part] main,.path>li[id]{--canary:var(--stock)}
}
.path h3 small{background:var(--stock);color:#1b2780;border-color:#1b2780}
html:has([data-discreet][aria-pressed=true]) main,html:has([data-discreet][aria-pressed=true]) .path>li[id]{--canary:inherit;--stock:transparent}
html:has([data-discreet][aria-pressed=true]) .path h3 small{background:none;color:var(--fg);border-color:var(--line)}
html:has([data-discreet][aria-pressed=true]) .path>li{box-shadow:none}

/* ---------------------------------------------------------------- round 12: craft details (emil-design-eng) */
.aw-hang{margin-left:-.36em}
article p,article li,.q,.short p,.results a span{text-wrap:pretty}
.aw-b.aw-done,.dv-copy.aw-done{background:var(--acc)!important;color:var(--on-acc)!important}
.callnow a,.next a,ul.sort summary,.path ol a,.results a{-webkit-tap-highlight-color:transparent;touch-action:manipulation}
.path ol a:active,.results a:active{background:var(--carbon)}
ul.sort details[open] summary::after{background:var(--acc);color:var(--on-acc)}
@media (prefers-reduced-motion:no-preference){
.callnow a{transition:transform .12s cubic-bezier(.23,1,.32,1)}.callnow a:active{transform:scale(.97)}
.next a{transition:transform .12s cubic-bezier(.23,1,.32,1)}.next a:active{transform:translate(2px,2px)}
ul.sort summary::after{transition:transform .12s cubic-bezier(.23,1,.32,1),background-color .18s ease,color .18s ease}ul.sort summary:active::after{transform:translate(2px,2px)}
article h2:target{animation:aw-mark .5s .15s cubic-bezier(.23,1,.32,1) both}
@keyframes aw-mark{from{background-size:0 .42em}}
}
@media (prefers-reduced-motion:reduce){.callnow a:active{background:var(--leave-h)}}
article h2:target{width:fit-content;padding-bottom:.28em;background:var(--pen-u3) 0 100%/100% .42em no-repeat}
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference){
.aw-exhibit{transition:transform .24s cubic-bezier(.23,1,.32,1),box-shadow .24s cubic-bezier(.23,1,.32,1)}
.aw-exhibit:hover{transform:rotate(-.35deg) translateY(-3px);box-shadow:0 1px 0 rgba(27,39,128,.25),0 16px 24px -10px rgba(20,26,85,.5)}}
@media (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference) and (prefers-color-scheme:dark){.aw-exhibit:hover{box-shadow:0 16px 26px -10px rgba(0,0,20,.85)}}
@supports selector(::details-content){
details.sources,details.otp,ul.sort details{interpolate-size:allow-keywords}
details.sources::details-content,details.otp::details-content,ul.sort details::details-content{block-size:0;opacity:0;overflow:clip;transition:block-size .24s cubic-bezier(.32,.72,0,1),opacity .18s ease,content-visibility .24s allow-discrete}
details.sources[open]::details-content,details.otp[open]::details-content,ul.sort details[open]::details-content{block-size:auto;opacity:1}
ul.sort details[open] p,.otp[open] ol{animation:none!important}}
@media (prefers-reduced-motion:reduce){details.sources::details-content,details.otp::details-content,ul.sort details::details-content{transition:none}}
html:has([data-discreet][aria-pressed=true]) article h2:target{background:none}html:has([data-discreet][aria-pressed=true]) ul.sort details[open] summary::after{background:none;color:var(--acc)}
@media print{.aw-hang{margin-left:0}}
/* the page turn: going on, this sheet is pulled off the desk and the next copy is already underneath */
@view-transition{navigation:auto}
.bar .leave{view-transition-name:aw-leave}.stub{view-transition-name:aw-stub}
html::view-transition-group(root),::view-transition-group(aw-leave),::view-transition-group(aw-stub),::view-transition-new(aw-leave),::view-transition-new(aw-stub){animation:none}
::view-transition-old(aw-leave),::view-transition-old(aw-stub){display:none}
html::view-transition-old(root){animation:aw-pull .46s cubic-bezier(.55,0,.8,.2) both;z-index:2;transform-origin:24% 0;filter:drop-shadow(0 18px 22px rgb(10 16 60/.3))}
html::view-transition-new(root){animation:none;z-index:1}
@keyframes aw-pull{to{transform:translate(-5%,-104%) rotate(-3.5deg)}}
html:active-view-transition-type(back)::view-transition-old(root){animation:none;z-index:1;filter:none}
html:active-view-transition-type(back)::view-transition-new(root){animation:aw-lay .44s cubic-bezier(.23,1,.32,1) both;z-index:2;transform-origin:24% 0;filter:drop-shadow(0 18px 22px rgb(10 16 60/.3))}
@keyframes aw-lay{from{transform:translate(-5%,-104%) rotate(-3.5deg)}}
@media (prefers-reduced-motion:reduce){@view-transition{navigation:none}}
@media (prefers-color-scheme:dark){html::view-transition-old(root),html:active-view-transition-type(back)::view-transition-new(root){filter:drop-shadow(0 4px 0 var(--stock)) drop-shadow(0 22px 26px rgb(0 0 30/.6))}}
@media print{.path h3 small{background:none}}
"""

# ---------------------------------------------------------------- the clerk's pen: hand marks in the margin and under the copy
def _pen(vb, d, col, sw=1.8, stretch=False, d2=None):
    pa = " preserveAspectRatio='none'" if stretch else ''
    st = (f"fill='none' stroke='{col}' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'")
    extra = f"<path d='{d2}' {st} stroke-width='{sw + 0.9:.1f}'/>" if d2 else ""   # the pen lands heavier, then lifts
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='{vb}'{pa}><path d='{d}' {st} stroke-width='{sw}'/>{extra}</svg>")
    return 'url("data:image/svg+xml,' + svg.replace('#', '%23').replace('<', '%3C').replace('>', '%3E') + '")'
_PEN_SHAPES = {
    "u1": ("0 0 120 14", "M2 9.5C25 6.5 60 9 95 7C106 6.4 113 4.6 118 2.2", 2.3, True),
    "u2": ("0 0 120 14", "M2 6.5C40 4.5 80 8 118 5M14 11.8C45 10 82 12.4 106 10.6", 1.7, True),
    "u3": ("0 0 120 14", "M7 3.5C2.5 6.5 3.5 10 12 9.6C40 8 80 11 118 7.6", 2.1, True),
    "wave": ("0 0 12 6", "M0 3Q3 .4 6 3T12 3", 1.3, False),
    "ring": ("0 0 40 40", "M23 4.5C11 3 3.5 12 4.5 22C5.5 32 14 37.5 23.5 36C33 34.5 37.5 26 36 17C34.5 9 27 4 15 7.5", 1.7, False),
    "oval": ("0 0 200 40", "M34 6C12 8 2.5 16 4 24C7 34 60 37.5 112 36.5C162 35.5 197.5 30 196 18C194.5 8 150 3 100 3C68 3 38 5.5 20 10", 1.6, True),
    "arrow": ("0 0 40 30", "M3 5C14 1 27 5 31 15C33 21 31 25 29 27M22.5 21.5L29 27.6L34.5 21", 1.8, False),
}
_PEN_INK = {"l": "#1e3bb8", "d": "#ffe27a"}
_PEN_TAPER = {"u1": "M2 9.5C10 8.4 18 7.8 28 7.5", "u2": "M2 6.5C10 6 18 5.6 27 5.4", "u3": "M7 3.5C2.5 6.5 3.5 10 12 9.6C16 9.4 20 9.2 25 9",
              "ring": "M23 4.5C17 3.8 12 5.6 8.5 9", "oval": "M34 6C22 7 12 10 7 15"}
# perfect-freehand (MIT), run at build time by tools/pen-ink.mjs: each mark is a filled, pressure-tapered outline
# (heavy where the pen lands, thin where it lifts). The wave tiles, so it stays a plain stroke.
import json as _json
_INK = _json.loads((HERE / "pen-ink.json").read_text())
def _ink(vb, k, col, stretch=False):
    pa = " preserveAspectRatio='none'" if stretch else ''
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='{vb}'{pa}><path d='{_INK[k]}' fill='{col}'/></svg>"
    return 'url("data:image/svg+xml,' + svg.replace('#', '%23').replace('<', '%3C').replace('>', '%3E') + '")'
def _pen_vars(t):
    return ";".join(f"--pen-{k}:" + (_ink(vb, k, _PEN_INK[t], st) if k in _INK else _pen(vb, d, _PEN_INK[t], sw, st))
                    for k, (vb, d, sw, st) in _PEN_SHAPES.items())
_DOODLES = {  # masks: the colour comes from var(--acc), so both themes and Discreet follow
    1: ("0 0 48 20", "M2 8C14 5 28 9 44 6M7 14C18 12 30 15 40 13"),
    2: ("0 0 48 20", "M12 2L12 18M5 5.5L19 14.5M19 5.5L5 14.5M27 10.5L31 10.5"),
    3: ("0 0 48 20", "M13 2L15.6 7.8L22 8.3L17.1 12.4L18.6 18.6L13 15.3L7.4 18.6L8.9 12.4L4 8.3L10.4 7.8Z"),
    4: ("0 0 48 20", "M3 10L9 16.5L21 2.5"),
    5: ("0 0 48 20", "M2 14C8 4 14 4 12 12C10 18 18 18 22 10C26 2 32 4 30 12C28 18 38 18 46 7"),
}
PEN_CSS = (":root{" + _pen_vars("l") + "}@media (prefers-color-scheme:dark){:root{" + _pen_vars("d") + "}}"
  # section heads: a different pen mark each time, cycling through five
  + "".join(f"article .aw-sec:nth-of-type(5n+{i % 5})>h2::before{{width:48px;height:20px;margin:0 0 10px -2px;background:var(--acc);box-shadow:none;"
            f"-webkit-mask:{_ink(vb, f'd{i}', '#000')} left center/contain no-repeat;mask:{_ink(vb, f'd{i}', '#000')} left center/contain no-repeat}}"
            for i, (vb, d) in _DOODLES.items())
  # list lead-ins: underlined by hand, three strokes so no two neighbours match
  + "article .aw-sec li>strong:first-child{background:var(--pen-u1) 0 100%/100% .62em no-repeat;-webkit-box-decoration-break:clone;box-decoration-break:clone;padding-bottom:.36em}"
  + "article .aw-sec li:nth-child(3n+2)>strong:first-child{background-image:var(--pen-u2)}"
  + "article .aw-sec li:nth-child(3n)>strong:first-child{background-image:var(--pen-u3)}"
  # the two-minute version: its heading circled, the way an editor rings what to keep
  + "article .blk-summary h2{display:table;padding:12px 26px 14px 20px;margin:-10px 0 4px -16px;background:var(--pen-oval) center/100% 100% no-repeat}"
  # what they say: the copy editor's wavy line, the mark for "query this"
  + ".dv-say .dv-t{background:var(--pen-wave) 0 100%/.75em .38em repeat-x;-webkit-box-decoration-break:clone;box-decoration-break:clone;padding-bottom:.3em}"
  # recall numbers: ringed by hand
  + "ul.sort summary{grid-template-columns:2em minmax(0,1fr) auto}"
  + "ul.sort summary::before{display:inline-block;width:2em;height:2em;line-height:2em;text-align:center;margin:-.5em 0 0 -.4em;background:var(--pen-ring) center/100% 100% no-repeat}"
  + "ul.sort li:nth-child(even) summary::before{background-size:92% 108%;background-position:40% 60%}"
  # try this: a curl of pen pointing down into the box
  + "article .blk-try::before,.aw-top>.aw-h{display:table;background:var(--pen-arrow) right 0 bottom -6px/34px 26px no-repeat;padding-right:46px}"
  # Discreet and print: a plain document, no pen
  + "html:has([data-discreet][aria-pressed=true]) article .aw-sec li>strong:first-child,html:has([data-discreet][aria-pressed=true]) article .blk-summary h2,html:has([data-discreet][aria-pressed=true]) .dv-say .dv-t,html:has([data-discreet][aria-pressed=true]) ul.sort summary::before,html:has([data-discreet][aria-pressed=true]) article .blk-try::before,html:has([data-discreet][aria-pressed=true]) .aw-top>.aw-h{background:none!important}"
  + ".aw-crisis article .aw-sec li>strong:first-child,.aw-crisis .dv-say .dv-t{background:none}.aw-crisis article .aw-sec>h2::before{display:none}"
  + "@media print{article .aw-sec li>strong:first-child,article .blk-summary h2,.dv-say .dv-t,ul.sort summary::before,article .blk-try::before,.aw-top>.aw-h{background:none!important}article .aw-sec>h2::before{display:none}}")

# ---------------------------------------------------------------- round 13 (Gate 3 critic, 16 Dec): 16 changes, see DESIGN-STATE
_POSTMARK = _pen("0 0 120 60", "M56 30A26 26 0 1 1 4 30A26 26 0 1 1 56 30ZM51 30A21 21 0 1 1 9 30A21 21 0 1 1 51 30Z"
                 "M30 19L32.6 26.2L40 26.6L34.2 31.2L36.2 38.4L30 34.3L23.8 38.4L25.8 31.2L20 26.6L27.4 26.2Z"
                 "M62 18C72 14 80 22 90 18S108 14 118 18M62 26C72 22 80 30 90 26S108 22 118 26"
                 "M62 34C72 30 80 38 90 34S108 30 118 34M62 42C72 38 80 46 90 42S108 38 118 42", "#000", 2.2)
_TICKBOX = _ink("0 0 48 20", "tick", "#000")
_QUOTES = _ink("0 0 48 20", "quotes", "#000")
_HERE = _ink("0 0 24 16", "here", "#000")
_CLIP = ("content:'';position:absolute;z-index:2;width:14px;height:40px;border:2.5px solid #8d97b8;border-radius:8px;"
         "background:linear-gradient(#8d97b8,#8d97b8) 50% 6px/2.5px 22px no-repeat")
D_ON = "html:has([data-discreet][aria-pressed=true])"
R13_CSS = (
  # C2 the three-part set: a white top copy with its canary and pink copies offset underneath every sheet
  ":root{--cp2:#f7e68c;--cp3:#f4c9d3}"
  "@media (prefers-color-scheme:light){article .aw-sec,.short,.sky .in,main#text>.wrap>section[id],main#text>.wrap:has(>.lede){"
  "box-shadow:6px 6px 0 -1px var(--cp2),6px 6px 0 0 rgba(27,39,128,.42),12px 12px 0 -1px var(--cp3),12px 12px 0 0 rgba(27,39,128,.32)}"
  # C6 + M4: paper fibre inside the sheet; the top edge punched like a pad the sheet was torn from
  "article .aw-sec,.short{background-image:radial-gradient(circle,var(--bg) 2.5px,transparent 3px),linear-gradient(var(--fg),var(--fg)),linear-gradient(var(--fg),var(--fg)),url(/atwill/art/grain-l.png);"
  "background-size:14px 14px,100% 5px,100% 1px,256px;background-position:3px -7px,0 0,0 9px,0 0;background-repeat:repeat-x,no-repeat,no-repeat,repeat;background-blend-mode:normal,normal,normal,multiply}"
  ".sky .in,.aw-card{background-image:url(/atwill/art/grain-l.png);background-size:256px;background-blend-mode:multiply}}"
  "@media (prefers-color-scheme:dark){article .aw-sec,.short,.sky .in{box-shadow:6px 6px 0 -1px var(--sheet),6px 6px 0 0 var(--canary),12px 12px 0 -1px var(--sheet),12px 12px 0 0 #e9b8c6}"
  "article .aw-sec,.short{background-image:radial-gradient(circle,var(--bg) 2.5px,transparent 3px),url(/atwill/art/grain-d.png);background-size:14px 14px,256px;background-position:3px -7px,0 0;background-repeat:repeat-x,repeat}"
  ".sky .in,.aw-card{background-image:url(/atwill/art/grain-d.png);background-size:256px}}"
  # C5 type: section heads take a real step up; form captions go quiet; the reader's typed question gets the room
  "article .aw-sec>h2{font-size:clamp(2rem,1.45rem + 2.4vw,3.125rem);line-height:.98}"
  ".sky .in>:is(.loc,h1,.q,.by)::before,.sky .in>h1::before{font:600 .6875rem/1 var(--sans);letter-spacing:.01em}"
  ".short .lab{font:600 .75rem/1.2 var(--sans);color:var(--fg2)}"
  ".sky .in>.q{font-size:clamp(1.25rem,1.02rem + 1vw,1.625rem)!important;line-height:36px!important;"
  "background:repeating-linear-gradient(transparent 0 35px,var(--line) 35px 36px) 0 24px/100% calc(100% - 24px) no-repeat!important}"
  # M1 doodles chosen by the section's job: a ticked box over Recall it, pen quote marks over a decoder section
  f"article .aw-sec:has(.blk-sort)>h2::before{{-webkit-mask:{_TICKBOX} left center/contain no-repeat;mask:{_TICKBOX} left center/contain no-repeat}}"
  f"article .aw-sec:has(.blk-decoder)>h2::before{{-webkit-mask:{_QUOTES} left center/contain no-repeat;mask:{_QUOTES} left center/contain no-repeat}}"
  # M2 recall questions on ruled index cards, a small stack, each its own card
  "ul.sort li{background:var(--sheet) repeating-linear-gradient(transparent 0 23px,rgba(30,59,184,.12) 23px 24px) 0 36px;border:1px solid var(--line)!important;border-top:3px solid var(--acc)!important;"
  "margin:0 0 12px!important;padding:0 12px;box-shadow:3px 3px 0 -1px var(--cp2),3px 3px 0 0 rgba(27,39,128,.3)}"
  "@media (prefers-color-scheme:dark){ul.sort li{background-image:repeating-linear-gradient(transparent 0 23px,rgba(255,226,122,.10) 23px 24px);box-shadow:3px 3px 0 -1px var(--sheet),3px 3px 0 0 var(--canary)}}"
  # C7 recall: the answer sits under a tissue that lifts away
  "@media (prefers-reduced-motion:no-preference){ul.sort details p{position:relative}"
  "ul.sort details[open] p::after{content:'';position:absolute;inset:0;background:var(--sheet);box-shadow:0 2px 0 var(--line);pointer-events:none;animation:aw-tissue .34s .05s cubic-bezier(.32,.72,0,1) both}}"
  "@keyframes aw-tissue{from{opacity:.94}to{opacity:0;transform:translateY(-100%)}}"
  # C7 + M5: the short answer is stapled to the form and franked, once, as it arrives
  "main#text>.short{position:relative}"
  "main#text>.short::before{content:'';position:absolute;z-index:2;top:-2px;left:22px;width:40px;height:6px;border-radius:3px;background:linear-gradient(#f4f6fb,#c3c9d9 35%,#7d869f 60%,#a7aec2 80%,#5d6680);box-shadow:0 1px 0 rgba(20,26,85,.35),0 2px 3px rgba(20,26,85,.25),-3px 0 0 -1px rgba(20,26,85,.18),3px 0 0 -1px rgba(20,26,85,.18);transform:rotate(-4deg)}"
  f"main#text>.short::after{{content:'';position:absolute;top:-22px;right:14px;width:118px;height:59px;background:var(--acc);opacity:.5;transform:rotate(-9deg);pointer-events:none;"
  f"-webkit-mask:url(/atwill/art/postmark.webp) center/contain no-repeat;mask:url(/atwill/art/postmark.webp) center/contain no-repeat}}"
  "@media (prefers-reduced-motion:no-preference){main#text>.short::after{animation:aw-frank .24s .35s cubic-bezier(.23,1,.32,1) both}}"
  "@keyframes aw-frank{from{opacity:0;transform:rotate(-9deg) scale(1.3)}}"
  ".aw-crisis main#text>.short::after,.aw-crisis main#text>.short::before{display:none}"
  # C7 pen draws on, once, as a list reaches you (JS adds .aw-ink only when motion is welcome)
  ".aw-ink article .aw-sec li>strong:first-child{background-size:0 .62em;transition:background-size .55s cubic-bezier(.23,1,.32,1)}"
  ".aw-ink article .aw-sec li:nth-child(2)>strong:first-child{transition-delay:.08s}.aw-ink article .aw-sec li:nth-child(3)>strong:first-child{transition-delay:.16s}"
  ".aw-ink article .aw-sec li:nth-child(n+4)>strong:first-child{transition-delay:.24s}"
  ".aw-ink article .aw-sec li>strong.aw-inked{background-size:100% .62em}"
  # M6 phone and tablet head: the print sits beside the meta, so the short answer reaches the first screen
  "@media (max-width:1099px){.sky .in:has(>.aw-exhibit){display:grid;grid-template-columns:minmax(0,1fr) minmax(0,44%);column-gap:16px;align-items:start}"
  ".sky .in:has(>.aw-exhibit)>*{grid-column:1 / -1}"
  ".sky .in:has(>.aw-exhibit)>.aw-exhibit{grid-column:2;grid-row:4 / span 2;margin:16px 2px 8px;padding:6px 6px 16px}"
  ".sky .in:has(>.aw-exhibit)>.aw-exhibit::before{top:-12px;height:32px}"
  ".sky .in:has(>.aw-exhibit)>.by{grid-column:1;grid-row:4}.sky .in:has(>.aw-exhibit)>.hrow{grid-column:1;grid-row:5}"
  ".sky .in:has(>.aw-exhibit)>.hrow:has(details[open]){grid-column:1 / -1;grid-row:6}}"
  # C3 desktop: the empty right of the desk becomes a margin card (stamp, where you are, the routing slip)
  ".aw-margin{display:none}"
  "@media (min-width:1100px){main#text:has(>.aw-margin){position:relative}"
  ".aw-margin{display:block;position:absolute;top:0;right:0;bottom:0;width:18rem}"
  "html:has(.aw-margin) .sky .in>.hrow{display:none}"
  ".aw-card{position:sticky;top:24px;background-color:var(--sheet);border:1px solid var(--line);border-top:4px solid var(--fg);padding:16px 18px 14px;"
  "box-shadow:5px 5px 0 -1px var(--cp2),5px 5px 0 0 rgba(27,39,128,.38)}"
  ".aw-stamp{display:inline-block;margin:2px 0 14px;padding:6px 10px;border:2px solid var(--acc);outline:1px solid var(--acc);outline-offset:2px;color:var(--acc);font:800 .8125rem/1.3 var(--sans);transform:rotate(-2.5deg)}"
  ".aw-stamp b{display:block;font:900 1.125rem/1.1 var(--disp)}"
  ".aw-margin ol{list-style:none;margin:0;padding:0}.aw-margin ol li{margin:0;border-bottom:1px solid var(--line)}"
  ".aw-margin ol a{position:relative;display:flex;align-items:center;min-height:44px;padding:4px 0 4px 28px;color:var(--fg);text-decoration:none;background:none;font:600 .875rem/1.3 var(--sans)}"
  f".aw-margin ol a[aria-current]{{color:var(--acc)}}.aw-margin ol a[aria-current]::before{{content:'';position:absolute;left:0;top:50%;width:22px;height:15px;margin-top:-8px;background:var(--acc);-webkit-mask:{_HERE} center/contain no-repeat;mask:{_HERE} center/contain no-repeat}}"
  ".aw-route{margin:14px 0 0;padding:12px 0 0;border-top:2px dashed var(--line)}.aw-route a{display:block;min-height:44px;color:var(--fg);text-decoration:none;background:none;font:900 1.125rem/1.15 var(--disp)}"
  ".aw-route a small{display:block;font:italic 400 .875rem/1.3 var(--body);color:var(--fg2);margin-bottom:4px}"
  "@media (hover:hover) and (pointer:fine){.aw-margin ol a:hover,.aw-route a:hover{color:var(--acc)}}}"
  "@media (prefers-color-scheme:dark){.aw-card{box-shadow:5px 5px 0 -1px var(--sheet),5px 5px 0 0 var(--canary);border-top-color:var(--canary)}}"
  # C4 contents: each Part is a folder in the drawer, its tab standing up at its own place
  ".path>li[id]{position:relative;margin-top:64px!important;background-color:var(--stock)!important;border:1px solid rgba(27,39,128,.45)!important;padding:12px 10px 10px!important;"
  "box-shadow:0 3px 0 -1px rgba(27,39,128,.18),0 8px 14px -10px rgba(20,26,85,.5)!important}"
  "@media (prefers-color-scheme:light){.path>li[id]{background-image:url(/atwill/art/grain-l.png)!important;background-size:256px!important;background-blend-mode:multiply}}"
  "@media (prefers-color-scheme:dark){.path>li[id]{background-color:var(--sheet)!important;background-image:none!important;border:2px solid var(--stock)!important}}"
  ".path>li[id]>h3{position:absolute;top:1px;left:var(--tk,0px);transform:translateY(-100%);max-width:calc(100% - var(--tk,0px));background:var(--stock);color:#1b2780;"
  "border:1px solid rgba(27,39,128,.45);border-bottom:0;border-radius:9px 9px 0 0;padding:10px 16px 8px}"
  ".path>li[id]:nth-child(4n+2){--tk:min(12%,96px)}.path>li[id]:nth-child(4n+3){--tk:min(24%,192px)}.path>li[id]:nth-child(4n){--tk:min(36%,288px)}"
  ".path>li[id]>ol{background:var(--sheet);border:1px solid rgba(27,39,128,.3);padding:2px 14px;box-shadow:3px 3px 0 -1px var(--cp2),3px 3px 0 0 rgba(27,39,128,.3)}"
  "@media (prefers-color-scheme:dark){.path>li[id]>ol{box-shadow:3px 3px 0 -1px var(--sheet),3px 3px 0 0 var(--stock)}}"
  # C8 the 988 call and text lines look different: a handset and a message
  ".callnow a::before{content:'';flex:none;width:22px;height:22px;background:currentColor;%M_PHONE%}"
  ".callnow a[href^='sms:']::before{%M_MSG%}"
  # C8 index on a phone: the hero gives back room so the danger line reaches the first screen
  "@media (max-width:519px){.hero{min-height:0}.plate-hero img{height:200px!important;object-fit:cover}.lead{display:flex;flex-direction:column}.lead .safe{order:-1;margin-bottom:20px}}"
  # M3 the cover at the foot of the index is a print clipped to the desk like every title photo
  ".aw-held{position:relative;display:block;width:fit-content}"
  ".cover-foot .aw-held img{padding:7px 7px 18px;background:#fffef8;box-shadow:0 1px 0 rgba(27,39,128,.25),0 8px 16px -6px rgba(20,26,85,.45)!important;transform:rotate(-1.6deg)}"
  f".aw-held::before{{{_CLIP};top:-14px;right:22%}}"
  "@media (prefers-color-scheme:dark){.cover-foot .aw-held img{background:#f4ecd0;box-shadow:0 8px 18px -6px rgba(0,0,20,.8)!important}}"
  # M8 the next chapter's card is already on that chapter's paper
  "@media (prefers-color-scheme:light){.next a[style]{background:var(--ns)}}@media (prefers-color-scheme:dark){.next a[style]{box-shadow:inset 6px 0 0 var(--ns)}}"
  # M7 Escape once: say what the second press does
  ".aw-esc{position:fixed;left:12px;bottom:92px;z-index:60;margin:0;padding:8px 12px;background:var(--leave);color:#fff;font:650 .9375rem/1.2 var(--sans);box-shadow:3px 3px 0 var(--fg)}.aw-esc:empty{display:none}"
  # Discreet and print: plain, no stamp, no staple, no folders, the head's own contents link back
  f"{D_ON} :is(main#text>.short)::before,{D_ON} main#text>.short::after,{D_ON} .aw-held::before,{D_ON} .aw-margin,{D_ON} .aw-esc{{display:none!important}}"
  f"{D_ON} .sky .in>.hrow{{display:block!important}}{D_ON} ul.sort li{{background:none!important;box-shadow:none!important;border:0!important;border-bottom:1px solid var(--line)!important}}"
  f"{D_ON} .path>li[id]>h3{{position:static;transform:none;background:none;border:0;color:var(--fg);padding:0 0 10px}}{D_ON} .path>li[id]>ol{{background:none;border:0;box-shadow:none}}"
  f"{D_ON} .next a{{background:var(--sheet)!important;box-shadow:none!important}}{D_ON} .cover-foot .aw-held img{{transform:none;padding:0;background:none;box-shadow:none!important}}"
  f"{D_ON} :is(article .aw-sec,.short,.sky .in){{background-image:none!important}}"
  "@media print{.aw-margin,.aw-esc,main#text>.short::after,main#text>.short::before,.aw-held::before{display:none!important}.path>li[id]>h3{position:static;transform:none}"
  ".sky .in>.hrow{display:block!important}ul.sort li{box-shadow:none!important;background:none!important}}"
)

_ICON_URLS = {"search": _mask_svg(_SEARCH), "copy": ico("copy"), "printer": ico("printer"), "signpost": ico("signpost"),
              "list": _mask_svg(_LIST), "layers": _mask_svg(_LAYERS), "life": _mask_svg(_LIFE), "x": _mask_svg(_X),
              "phone": _mask_svg('<path d="M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 1.233 14 14 0 0 0 6.392 6.384"/>'),
              "msg": _mask_svg('<path d="M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"/><path d="M7 9h10M7 13h6"/>')}
# ---------------------------------------------------------------- round 14 (16 Dec): each section role on its own paper
def _tear(fill, ink):  # one 24px tile of a torn edge; first and last points match so it repeats without a seam
    import random as _r
    g = _r.Random(14); x, pts = 0.0, []
    while x < 160:   # irregular steps and depths, like paper torn by hand along a weak line
        pts.append((round(x, 1), round(2 + g.random() * 7 + (g.random() < .15) * 3, 1))); x += 1.5 + g.random() * 4.5
    pts.append((160, pts[0][1]))
    pts = " ".join(f"{a} {b}" for a, b in pts)
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 160 14' preserveAspectRatio='none'>"
           f"<polygon points='{pts} 160 14 0 14' fill='{fill}'/><polyline points='{pts}' fill='none' stroke='{ink}' stroke-width='1.1'/></svg>")
    return 'url("data:image/svg+xml,' + svg.replace('#', '%23').replace('<', '%3C').replace('>', '%3E') + '")'
def _tearmask():  # the sheet as it comes off the pad: solid above, ragged along the bottom
    import random as _r
    g = _r.Random(23); x, pts = 0.0, []
    while x < 160:
        pts.append((round(x, 1), round(4 + g.random() * 8 + (g.random() < .15) * 3, 1))); x += 1.5 + g.random() * 4.5
    pts.append((160, pts[0][1]))
    poly = " ".join(f"{a} {b}" for a, b in pts)
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 160 16' preserveAspectRatio='none'><polygon points='0 0 160 0 {poly}' fill='%23000'/></svg>"
    return 'url("data:image/svg+xml,' + svg.replace('<', '%3C').replace('>', '%3E') + '")'
R14_CSS = (
  ":root{--tear:" + _tear(LIGHT["sheet"], LIGHT["fg"]) + ";--pen-tick:" + _ink("0 0 48 20", "tick", _PEN_INK["l"]) + "}"
  "@media (prefers-color-scheme:dark){:root{--tear:" + _tear(DARK["sheet"], DARK["fg"]) + ";--pen-tick:" + _ink("0 0 48 20", "tick", _PEN_INK["d"]) + "}}"
  # the story is the canary copy of the form: the second sheet of the set, with the pink third copy under it
  "@media (prefers-color-scheme:light){article .aw-sec .blk-scene{position:relative;background-color:var(--cp2);"
  "box-shadow:inset 3px 0 0 var(--acc),0 0 0 1px rgba(27,39,128,.42),6px 6px 0 -1px var(--cp3),6px 6px 0 0 rgba(27,39,128,.32)}"
  "article .aw-sec .blk-scene::after{content:'';position:absolute;right:0;top:0;width:24px;height:24px;background:linear-gradient(225deg,var(--sheet) 50%,#e2cf6f 50%);box-shadow:-1px 1px 0 rgba(27,39,128,.3)}}"
  # the decoder is a ledger: a double rule between what they said and what it does, rows ruled like an account book
  "@media (min-width:640px){article .blk-decoder{background:linear-gradient(90deg,transparent calc(10.5rem + 6px),var(--carbon-line) 0 calc(10.5rem + 7px),"
  "transparent 0 calc(10.5rem + 10px),var(--carbon-line) 0 calc(10.5rem + 11px),transparent 0) 0 0/100% 100% no-repeat}"
  "article .blk-decoder .dv-reply{margin-left:0}}"
  "article .blk-decoder{border-top:4px double var(--fg);border-bottom:4px double var(--fg)}"
  "article .dv-why{border-top:1px solid var(--carbon-line)}"
  # try this: a slip torn off a checklist pad, its top edge ragged, a ticked box by the pen instead of the arrow
  "article .blk-try{position:relative;border-top:0;margin-top:2.4rem}"
  "article .blk-try::after{content:'';position:absolute;left:-1px;right:-1px;top:-13px;height:14px;background:var(--tear) 0 0/160px 14px repeat-x}"
  "article .blk-try::before{background:var(--pen-tick) -3px 50%/58px 24px no-repeat;padding:4px 0 4px 34px}"
  ".js article .blk-try.aw-kc::after{display:none}"
  ".aw-top{border-top:0}.aw-top::after{content:'';position:absolute;left:-1px;right:-1px;top:-13px;height:14px;background:var(--tear) 0 0/160px 14px repeat-x}"
  "article .aw-sec .aw-top>.aw-h{background:var(--pen-tick) -3px 50%/58px 24px no-repeat;padding:4px 0 4px 34px}"
  # dark: every sheet is carbon paper, waxy, with the ghost of what was written on the copy above
  "@media (prefers-color-scheme:dark){article .aw-sec,.short{background-image:radial-gradient(circle,var(--bg) 2.5px,transparent 3px),"
  "linear-gradient(115deg,rgb(160 180 255/0) 28%,rgb(160 180 255/.07) 47%,rgb(160 180 255/0) 64%),url(/atwill/art/carbon-d.webp);"
  "background-size:14px 14px,100% 100%,256px;background-position:3px -7px,0 0,0 0;background-repeat:repeat-x,no-repeat,repeat}"
  ".sky .in,.aw-card{background-image:linear-gradient(115deg,rgb(160 180 255/0) 30%,rgb(160 180 255/.07) 48%,rgb(160 180 255/0) 64%),url(/atwill/art/carbon-d.webp);background-size:100% 100%,256px}"
  "article .aw-sec .blk-scene{background-color:#0f1d6e}"
  ".aw-crisis .sky .in,.aw-crisis article .aw-sec,.aw-crisis .short{background-image:none}"
  # round 15: the Part paper survives the night: the story copy keeps a canary tint, Next cards keep their Part band
  "article .aw-sec .blk-scene{background-color:color-mix(in srgb,var(--cp2) 13%,var(--sheet))}"
  ".next a[style]{background-color:color-mix(in srgb,var(--ns) 12%,var(--sheet))!important;box-shadow:inset 0 6px 0 var(--ns)!important}}"
  # round 15: on a desk-wide screen the danger line is in the first screen, under the cover card, not below the photograph
  "@media (min-width:900px){.hero{min-height:min(62vh,52vw)!important}.lead{display:flex;flex-direction:column}.lead .safe{order:-1;margin-bottom:24px}}"
  # round 15: Updates on a phone: the cover above the notes, not a 4-word column beside it
  "@media (max-width:519px){.cover-foot{grid-template-columns:1fr;gap:28px;margin-top:32px}}"
  # round 16 (motion): the page is torn off the pad, its bottom edge ragged as it lifts away
  "html::view-transition-old(root){-webkit-mask:linear-gradient(#000,#000) 0 0/100% calc(100% - 15px) no-repeat," + _tearmask() + " 0 100%/160px 16px repeat-x;"
  "mask:linear-gradient(#000,#000) 0 0/100% calc(100% - 15px) no-repeat," + _tearmask() + " 0 100%/160px 16px repeat-x}"
  # round 16 (motion): the recall answer is under a real tissue: you see it blurred through the paper, then the tissue lifts
  "ul.sort details[open] p::after{background:rgb(255 253 244/.62);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px);box-shadow:0 2px 0 var(--line),inset 0 0 0 1px rgb(27 39 128/.08)}"
  "@media (prefers-color-scheme:dark){ul.sort details[open] p::after{background:rgb(11 20 88/.6)}}"
  # round 16 (type): captions one step bigger, each with the form's own fill-in rule running out from it
  ".sky .in>:is(.loc,h1,.q,.by)::before,.sky .in>h1::before{font-size:.875rem}"
  "main#text>.short .lab,.short>.lab{font-size:.875rem}"
  # round 16 (surprise): on a desk-wide index a loose print lies beside the danger line, clipped to the pad
  ".aw-loose{display:none}"
  "@media (min-width:1100px){.lead{position:relative}.aw-loose{display:block;position:absolute;right:calc(-1 * clamp(220px,20vw,300px) - 48px);top:-8px;width:clamp(220px,20vw,300px);margin:0;padding:8px 8px 22px;"
  "background:#fffef8;box-shadow:0 1px 0 rgba(27,39,128,.25),0 10px 18px -8px rgba(20,26,85,.45);transform:rotate(2.4deg)}"
  ".aw-loose img{display:block;width:100%;height:auto}"
  ".aw-loose::before{content:'';position:absolute;z-index:1;top:-18px;left:30%;width:17px;height:52px;background:url(/atwill/art/clip.webp) center/contain no-repeat;filter:drop-shadow(1px 2px 1px rgb(20 26 85/.35))}}"
  "@media (prefers-color-scheme:dark){.aw-loose{background:#f4ecd0}}"
  "html:has([data-discreet][aria-pressed=true]) .aw-loose{display:none!important}@media print{.aw-loose{display:none!important}}"
  # a real steel clip (the owner's asset sheet, cut from its paper) holds every print, in place of the drawn outline
  ".sky .in>.aw-exhibit::before,.aw-held::before{border:0;border-radius:0;box-shadow:none;width:17px;height:52px;top:-18px;"
  "background:url(/atwill/art/clip.webp) center/contain no-repeat;filter:drop-shadow(1px 2px 1px rgb(20 26 85/.35))}"
  # captions: one voice, the clerk's italic, the same three fields in the same order at every width
  ".sky .in>:is(.loc,h1,.q,.by)::before,.sky .in>h1::before{font:italic 400 .8125rem/1 var(--body);letter-spacing:0;color:var(--fg2)}"
  "@media (min-width:1100px){.sky .in>.loc{display:block!important}.sky .in:has(>.aw-exhibit)>.loc{grid-row:1;border-bottom:0;padding-top:22px;margin-bottom:4px}"
  ".sky .in:has(>.aw-exhibit)>h1{grid-row:2}.sky .in:has(>.aw-exhibit)>.q{grid-row:3}}"
  # the first chapter of each Part opens on a divider: a tab in that Part's paper, standing up from the head
  ".aw-divider{position:relative;z-index:1;margin:0 auto -16px;max-width:var(--w-head,72rem);padding:0 16px;pointer-events:none}"
  ".aw-divider span{display:inline-flex;align-items:baseline;gap:12px;margin-left:var(--tk,0);padding:14px 22px 12px;background:var(--fg);color:var(--sheet);"
  "box-shadow:inset 0 -6px 0 var(--dvs);border-radius:6px 6px 0 0;font:900 clamp(1.5rem,1.1rem + 1.6vw,2.25rem)/1 var(--disp)}"
  ".aw-divider small{font:italic 400 1.0625rem/1 var(--body);color:var(--dvs)}"
  "@media (prefers-color-scheme:dark){.aw-divider span{background:var(--sheet);color:var(--fg);border:2px solid var(--dvs);border-bottom:0}}"
  "html:has([data-discreet][aria-pressed=true]) .aw-divider{display:none}"
  "html:has([data-discreet][aria-pressed=true]) article .blk-try::after,html:has([data-discreet][aria-pressed=true]) article .aw-sec .blk-scene::after{display:none}"
  "html:has([data-discreet][aria-pressed=true]) article .blk-try{border-top:1px solid var(--fg)}"
  "html:has([data-discreet][aria-pressed=true]) article .blk-try::before{background:none;padding-left:0}"
  "html:has([data-discreet][aria-pressed=true]) .aw-top::after{display:none}html:has([data-discreet][aria-pressed=true]) .aw-top{border-top:1px solid var(--fg)}"
  "html:has([data-discreet][aria-pressed=true]) article .aw-sec .aw-top>.aw-h{background:none;padding-left:0}"
  "html:has([data-discreet][aria-pressed=true]) article .aw-sec .blk-scene{background-color:transparent}"
  "html:has([data-discreet][aria-pressed=true]) article .blk-decoder{background:none}"
  "@media print{.aw-divider,article .blk-try::after,article .aw-sec .blk-scene::after{display:none}article .blk-try{border-top:1px solid}article .blk-try::before{background:none;padding-left:0}article .aw-sec .blk-scene,article .blk-decoder{background:none}}"
)

CSS = (CSS + COVER_CSS + PEN_CSS + R13_CSS + R14_CSS).replace("%LIGHT%", _vars(LIGHT) + ";" + ";".join(f"--m-{k}:{v}" for k, v in _ICON_URLS.items())) \
    .replace("%DARK%", _vars(DARK)).replace("%I_CHECK%", ico("check", "#ffffff"))
for _k in _ICON_URLS:
    CSS = CSS.replace(f"%M_{_k.upper()}%", f"-webkit-mask:var(--m-{_k}) center/contain no-repeat;mask:var(--m-{_k}) center/contain no-repeat;")

# ---------------------------------------------------------------- the copy set (overdrive, owner pick 16 Dec 2026)
# A carbonless form set: each Part is filed on its own copy stock. Light: the desk is that copy. Dark: the desk stays
# ultramarine and the copy shows as the edge under each sheet. Discreet and print drop it all.
STOCK = {"start": "#f3e08a", "i": "#f3e08a", "ii": "#f4c9d3", "iii": "#ecc466", "iv": "#cfe3b8",
         "v": "#c3d8ef", "vi": "#ecdcb9", "vii": "#ddcdea", "viii": "#f3c7ab", "tools": "#f3e08a"}
STOCK_NAME = {"i": "canary", "ii": "pink", "iii": "goldenrod", "iv": "green", "v": "blue", "vi": "buff", "vii": "orchid", "viii": "salmon"}

# ---------------------------------------------------------------- the reader's copy: scripts that only add tools, never hide text
# Nothing here stores anything: what is typed into a sheet lives in the page until it is closed, reloaded or Left.
EXTRA_JS = r"""<script>
(function(){var D=document;if(!D.querySelectorAll||!('forEach' in NodeList.prototype))return;
var live=D.createElement('p');live.className='sr';live.setAttribute('role','status');D.body.appendChild(live);
function say(t){live.textContent='';setTimeout(function(){live.textContent=t},60)}
var CB=!!(navigator.clipboard&&window.isSecureContext);
function btn(label,cls,name){var b=D.createElement('button');b.type='button';b.className='aw-b '+cls;b.textContent=label;if(name)b.setAttribute('aria-label',name);return b}
(function(){if(!window.MutationObserver)return;document.querySelectorAll('.dv-copy').forEach(function(b){var t=b.textContent;b.textContent='Copied';var w=b.offsetWidth;b.textContent=t;if(w)b.style.minWidth=w+'px';new MutationObserver(function(){b.classList.toggle('aw-done',b.textContent.trim()!==t.trim())}).observe(b,{childList:true,characterData:true,subtree:true})})})();
function flash(b,t){if(!b._t0){b._t0=b.textContent;b.style.minWidth=b.offsetWidth+'px'}b.textContent=t;b.classList.add('aw-done');clearTimeout(b._t);b._t=setTimeout(function(){b.textContent=b._t0;b._t0=null;b.classList.remove('aw-done');b.style.minWidth=''},2000)}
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
var own=sh.querySelector('.aw-own'),h=sh.querySelector('h2');sh.insertBefore(note,own?own.nextSibling:(h?h.nextSibling:sh.firstChild));
var a=D.createElement('div');a.className='aw-acts';
function text(){var out=[];sh.querySelectorAll('h2,li').forEach(function(el){var s='';(function walk(n){if(n.nodeType===3)s+=n.nodeValue;else if(n.tagName==='INPUT')s+=(n.value.trim()||'________');else for(var c=n.firstChild;c;c=c.nextSibling)walk(c)})(el);
s=s.replace(/\s+/g,' ').trim();if(s)out.push(el.tagName==='LI'?'- '+s:(out.length?'\n':'')+s)});return out.join('\n')}
if(CB){var c=btn('Copy as text','aw-copy','Copy as text, the whole sheet');c.onclick=function(){copy(text(),c,'Sheet copied. Paste it into your own email or notes, not a work account.')};a.appendChild(c)}
var p=btn('Print this sheet','aw-print aw-quiet');p.onclick=function(){unprint();H.classList.add('print-one');sh.classList.add('printing');window.print()};a.appendChild(p);
var r=btn('Clear','aw-quiet','Clear what you typed in this sheet'),kept=null;
function rest(){kept=null;r.textContent='Clear';r.setAttribute('aria-label','Clear what you typed in this sheet')}
r.onclick=function(){var ins=sh.querySelectorAll('input');clearTimeout(r._u);
if(kept){ins.forEach(function(x,i){x.value=kept[i]||''});rest();say('Sheet brought back.');return}
kept=[].map.call(ins,function(x){return x.value});if(!kept.join(''))return rest();ins.forEach(function(x){x.value=''});
r.textContent='Undo clear';r.setAttribute('aria-label','Undo clear');say('Sheet cleared. Undo clear brings it back for ten seconds.');r._u=setTimeout(rest,10000)};a.appendChild(r);
sh.appendChild(a)});
/* Escape closes the Read tray and puts focus back on its tab (the shell still counts it toward Escape-twice-to-leave) */
/* Discreet closes its own tray so nothing is left open over the text; focus returns to View */
D.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('.tray [data-discreet]');if(!t)return;var d=t.closest('details');setTimeout(function(){if(d){d.open=false;d.querySelector('summary').focus()}},120)});
D.addEventListener('keydown',function(e){if(e.key!=='Escape')return;var d=D.querySelector('.stub details[open]');if(d){d.open=false;d.querySelector('summary').focus()}});
/* Keep a copy. The "Try this" block becomes a top sheet over its carbon: drag the tab up (or press it) and the sheet
   slides the carbon out from under it; that is the reader's copy, stamped with today's date, with a Copy button. Nothing stored. */
var today=new Date().toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'});
if(!D.body.classList.contains('aw-crisis'))D.querySelectorAll('article .blk-try').forEach(function(bk,ix){var arg=bk.getAttribute('data-arg')||'';
var top=D.createElement('div');top.className='aw-top';var hd=D.createElement('span');hd.className='aw-h';hd.textContent='Try this: '+arg;top.appendChild(hd);
while(bk.firstChild)top.appendChild(bk.firstChild);
var under=D.createElement('div');under.className='aw-under';under.id='aw-copy-'+ix;
var ghost=D.createElement('div');ghost.className='aw-ghost';ghost.setAttribute('aria-hidden','true');var gb=D.createElement('b');gb.textContent='Try this: '+arg;ghost.appendChild(gb);
[].forEach.call(top.querySelectorAll('p'),function(p){var q=D.createElement('p');q.textContent=p.textContent;q.style.margin='0 0 .5em';ghost.appendChild(q)});
var st=D.createElement('p');st.className='aw-stamp';st.textContent='Your copy, '+today;
under.appendChild(ghost);under.appendChild(st);
if(CB){var acts=D.createElement('div');acts.className='aw-acts';var cb=btn('Copy this step','aw-copy');
cb.onclick=function(){copy('Try this: '+arg+'\n'+[].map.call(top.querySelectorAll('p'),function(p){return p.textContent.trim()}).join('\n')+'\n('+today+')',cb,'Copied, with today’s date. Paste it into notes on your own phone.')};
acts.appendChild(cb);under.appendChild(acts)}
var lift=D.createElement('button');lift.type='button';lift.className='aw-lift';lift.textContent='Keep a copy';lift.setAttribute('aria-expanded','false');lift.setAttribute('aria-controls',under.id);
top.appendChild(lift);bk.classList.add('aw-kc');var slot=D.createElement('div');slot.className='aw-slot';var inner=D.createElement('div');inner.appendChild(under);slot.appendChild(inner);
bk.appendChild(top);bk.appendChild(slot);under.inert=true;var open=false,drag=null;
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;function set(o){open=o;bk.classList.toggle('aw-open',o);lift.setAttribute('aria-expanded',String(o));under.inert=!o;lift.textContent=o?'Put the copy back':'Keep a copy';
inner.style.height='';under.style.transform='';if(o)setTimeout(function(){var st=D.querySelector('.stub'),lim=innerHeight-(st?st.offsetHeight+24:24),r=bk.getBoundingClientRect();if(r.bottom>lim)scrollBy({top:Math.min(r.bottom-lim,r.top-72),behavior:RM?'auto':'smooth'})},RM?0:320);if(o)say('Your copy is showing, stamped with today’s date.')}
lift.addEventListener('click',function(e){if(drag&&drag.moved){e.preventDefault();return}set(!open)});
/* pull the copy down with a finger: the slot follows, release past a third or on a flick and it stays out */
function rb(o,d){return o*d*.55/(d+.55*Math.abs(o))}
lift.addEventListener('pointerdown',function(e){if(drag)return;drag={y:e.clientY,t:performance.now(),h:under.offsetHeight||240,o:open,moved:false,ly:e.clientY,lt:performance.now(),v:0};lift.setPointerCapture(e.pointerId)});
lift.addEventListener('pointermove',function(e){if(!drag)return;var dy=e.clientY-drag.y;if(!drag.moved&&Math.abs(dy)<8)return;
if(!drag.moved){drag.moved=true;bk.classList.add('aw-drag','aw-open')}
var now=performance.now();if(now>drag.lt)drag.v=.7*((e.clientY-drag.ly)/(now-drag.lt))+.3*drag.v;drag.ly=e.clientY;drag.lt=now;
var px=(drag.o?drag.h:0)+dy;if(px>drag.h)px=drag.h+rb(px-drag.h,drag.h);if(px<0)px=rb(px,drag.h);var p=px/drag.h;drag.p=p;
inner.style.height=Math.max(0,px+14)+'px';under.style.transform='translateY('+((Math.min(p,1)-1)*34).toFixed(1)+'%) rotate('+(-Math.max(0,Math.min(p,1))).toFixed(2)+'deg)'});
function end(e){if(!drag)return;var d=drag;setTimeout(function(){drag=null},0);if(!d.moved)return;
var v=d.v,o=v>.11?true:v<-.11?false:d.p>.5;
var from=inner.getBoundingClientRect().height,uf=under.style.transform;bk.classList.remove('aw-drag');set(o);
var to=o?under.offsetHeight+14:0;inner.style.height='';
if(inner.animate&&!matchMedia('(prefers-reduced-motion: reduce)').matches){inner.animate([{height:from+'px'},{height:to+'px'}],{duration:200,easing:'cubic-bezier(.23,1,.32,1)'});
under.animate([{transform:uf||'none'},{transform:o?'translateY(0) rotate(-1deg)':'translateY(-34%)'}],{duration:200,easing:'cubic-bezier(.23,1,.32,1)'})}}
lift.addEventListener('pointerup',end);lift.addEventListener('pointercancel',end)});
})();

/* the page turn: skip it in Discreet mode, and onto the safety page (that page is immediate); back lays the sheet down */
function vq(v){if(v&&v.ready)v.ready.catch(function(){})}
addEventListener('pageswap',function(e){vq(e.viewTransition);if(e.viewTransition&&document.querySelector('[data-discreet][aria-pressed=true]'))e.viewTransition.skipTransition()});
addEventListener('pagereveal',function(e){var v=e.viewTransition;if(!v)return;vq(v);if(document.body.classList.contains('aw-crisis')||matchMedia('(prefers-reduced-motion: reduce)').matches){v.skipTransition();return}
try{var a=navigation.activation;if(a&&a.navigationType==='traverse'&&a.from&&a.entry&&a.entry.index<a.from.index)v.types.add('back')}catch(x){}});
</script><script>
/* round 13: the pen draws each lead-in underline once as its list reaches you; the margin card marks where you are;
   one Escape says what the second one does. Nothing is stored. */
(function(){var D=document,H=D.documentElement;
if(!(D.body&&D.body.classList.contains('aw-crisis'))&&'IntersectionObserver' in window&&matchMedia('(prefers-reduced-motion: no-preference)').matches){
 var L=D.querySelectorAll('article .aw-sec li>strong:first-child');
 if(L.length){H.classList.add('aw-ink');var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('aw-inked');io.unobserve(e.target)}})},{rootMargin:'0px 0px -10% 0px'});L.forEach(function(x){io.observe(x)})}}
var M=D.querySelector('.aw-margin');
if(M&&'IntersectionObserver' in window){var links={};M.querySelectorAll('ol a').forEach(function(a){links[a.getAttribute('href').slice(1)]=a});
 var cur=null,sp=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var a=links[e.target.id];if(!a||a===cur)return;if(cur)cur.removeAttribute('aria-current');a.setAttribute('aria-current','location');cur=a})},{rootMargin:'0px 0px -72% 0px'});
 D.querySelectorAll('article h2[id]').forEach(function(h){if(links[h.id])sp.observe(h)})}
var ek=0;D.addEventListener('keydown',function(e){if(e.key!=='Escape'||D.querySelector('.nf-open,[data-nf-open]'))return;var n=Date.now();if(n-ek<1500){ek=0;return}ek=n;
 if(D.querySelector('[data-discreet][aria-pressed=true]'))return;
 var t=D.querySelector('.aw-esc');if(!t){t=D.createElement('p');t.className='aw-esc';t.setAttribute('role','status');D.body.appendChild(t)}
 t.textContent='Press Escape again to leave';clearTimeout(t._h);t._h=setTimeout(function(){t.textContent=''},1500)});
})();
</script>"""

# ---------------------------------------------------------------- hooks the engine calls (scripts/book/build_book.py)
OG_ALT = "At Will by Shae Stovell, a free guide to the coercive workplace"
HELP_SLUG = "if-youre-not-safe-at-work"
ABOUT_SLUG = "how-to-use-this-book"
WHOLE_DESC = True
HELP_FOOT = True
RELATED_LINE = ('If this book was useful, two others of mine sit next to it: <a href="https://noblefathercreations.com/scale">The Weighing</a>, for telling a bad boss from a controlling one, and <a href="https://noblefathercreations.com/fracture">The Fracture</a>, for the bigger money story behind the job.')
ABOUT_LABEL = "How to use this book"
TERMS_SLUG, TERMS_NAME = "terms-and-who-coined-them", "Workplace coercion terms"
PARTS_HEADING = ("the-parts", "The eight parts")
CONTENTS_DESC = "Every chapter of At Will, a free US guide to the coercive workplace, by part."
KEEP = {"BOOK-MAP.md"}
LEAVE_HREF = "https://www.weather.gov/"
LEAVE_FIRST = True
SEARCH_NOSCRIPT = (f'Search needs JavaScript, which is off in this browser. Every chapter is listed on '
                   f'<a href="{BASE}/contents">the contents page</a>, by part, with the question it answers.')
ALL_UNIQUE_IDS = True
TELIFY_ALL = True
PROGRESS = True


def part_vars(part):
    """(theme colour, :root properties). The dark theme-color is added by POST with a media query."""
    return LIGHT["bg"], ""


def part_accent(pid):
    return LIGHT["acc"]


def callnow(slug):
    if slug != "if-youre-not-safe-at-work":
        return ""
    return ('<ul class="callnow" aria-label="Call or text now">'
            + "".join(f'<li><a href="{h}"><b>{d}</b> {w}</a></li>' for h, d, w in
                      [("tel:911", "911", "Danger right now"), ("tel:988", "988", "Call: thinking about not being here"),
                       ("sms:988", "988", "Text: thinking about not being here")])
            + "</ul>")


# ---------------------------------------------------------------- the frame, reshaped (POST)
# Which interlude closes a chapter, by part: the stamp for the parts about what is done to you, the folder for the
# parts about what you do next, the stack for the frame and the floor. The safety page gets none.
PLATE_BY_PART = {"start": "folder", "i": "stamp", "ii": "stamp", "iii": "stamp", "iv": "stamp",
                 "v": "folder", "vi": "folder", "vii": "folder", "viii": "folder", "tools": "folder"}
OWN_DEVICE = "Fill this in on your own phone, not a work computer or work phone."   # owner-approved line, 14 Dec 2026


def _pic(name, phone, tall, w, h, cls="plate", lazy=True):
    a = f"{BASE}/art/{name}"
    src = lambda kind, theme: f"{a}-{kind}-{theme}"
    return (f'<figure class="{cls}" aria-hidden="true"><picture>'
            f'<source media="(min-width:900px) and (prefers-color-scheme:dark)" srcset="{src(tall, "dark")}.avif" type="image/avif">'
            f'<source media="(min-width:900px) and (prefers-color-scheme:dark)" srcset="{src(tall, "dark")}.webp" type="image/webp">'
            f'<source media="(min-width:900px)" srcset="{src(tall, "light")}.avif" type="image/avif">'
            f'<source media="(min-width:900px)" srcset="{src(tall, "light")}.webp" type="image/webp">'
            f'<source media="(prefers-color-scheme:dark)" srcset="{src(phone, "dark")}.avif" type="image/avif">'
            f'<source media="(prefers-color-scheme:dark)" srcset="{src(phone, "dark")}.webp" type="image/webp">'
            f'<source srcset="{src(phone, "light")}.avif" type="image/avif">'
            f'<img src="{src(phone, "light")}.webp" width="{w}" height="{h}" alt=""'
            + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high" decoding="async"') + '></picture></figure>')


def _stub(chapter):
    modes = ('<button type="button" data-mode="full" aria-pressed="true">Full read</button>'
             '<button type="button" data-mode="steps" aria-pressed="false">Just the steps</button>') if chapter else ""
    return (f'<nav class="stub" aria-label="This book">'
            f'<a class="st-help" href="{BASE}/{HELP_SLUG}"><i aria-hidden="true"></i>Help</a>'
            f'<a class="st-find" href="{BASE}/search"><i aria-hidden="true"></i>Search</a>'
            f'<a class="st-toc" href="{BASE}/contents"><i aria-hidden="true"></i>Contents</a>'
            f'<details class="st-read" data-js><summary><i aria-hidden="true"></i>View</summary>'
            f'<div class="tray" role="group" aria-label="How to read this page">{modes}'
            f'<button type="button" data-discreet aria-pressed="false">Discreet mode</button></div></details></nav>')


def _sheets(h):
    a0 = h.find("<article>"); a1 = h.find("</article>", a0)
    if a0 < 0 or a1 < 0:
        return h
    body = h[a0 + 9:a1]
    depth, cuts = 0, []
    for m in re.finditer(r'<(/?)(div|details|section|figure)\b[^>]*>|<h2\b', body):
        if m.group(0) == "<h2":
            if depth == 0:
                cuts.append(m.start())
        else:
            depth += -1 if m.group(1) else 1
    if not cuts:
        return h
    parts = [body[:cuts[0]]]
    for i, c in enumerate(cuts):
        end = cuts[i + 1] if i + 1 < len(cuts) else len(body)
        parts.append(f'<section class="aw-sec">{body[c:end].rstrip()}</section>\n')
    return h[:a0 + 9] + "".join(parts) + h[a1:]


def POST(kind, slug, h):
    # top: Leave (first), skip link, the title strip; bottom: the stub. Rail and dock go; the head's mode pills go.
    h, n = re.subn(r'<header class="bar">(<a class="leave"[^>]*>Leave</a>)(<a class="skip"[^>]*>[^<]*</a>)(<a class="home"[^>]*>[^<]*</a>).*?</header>',
                   lambda m: f'<header class="bar">{m.group(1)}{m.group(2)}{m.group(3)}{_stub(kind == "chapter")}</header>', h, count=1, flags=re.S)
    assert n == 1, f"POST: no bar on {slug}"
    # you are here: the stub marks its own page (Nielsen: recognition; Krug: trunk test)
    here = {"st-help": slug == HELP_SLUG, "st-find": kind == "search", "st-toc": kind == "contents"}
    for cls, on in here.items():
        if on:
            h = h.replace(f'<a class="{cls}" href=', f'<a class="{cls}" aria-current="page" href=', 1)
    h = re.sub(r'<nav class="rail".*?</nav>', "", h, count=1, flags=re.S)
    h = re.sub(r'<nav class="dock".*?</nav>', "", h, count=1, flags=re.S)
    h = re.sub(r'<div class="tools" data-js><div class="mode".*?</div><button class="disc"[^>]*>Discreet mode</button></div>', "", h, count=1, flags=re.S)
    # the byline is three fields, not a dotted string
    # owner, 16 Dec 2026: no author name and no "last reviewed" line on the page; the read time stays (the date stays in the page data)
    h = re.sub(r'<p class="by">(.*?)</p>', lambda m: '<p class="by">' + "".join(f"<span>{x}</span>" for x in m.group(1).split(" · ") if not re.match(r"\s*(By |Last reviewed|Reviewed|Updated)", x)) + "</p>", h, count=1, flags=re.S)
    # owner, 16 Dec 2026: no NF circle; the way home is the footer's "Noble Father Creations" and "All topics" links
    h = re.sub(r'(<aside class="end"[^>]*>)<p>Made by .*?</p>', r"\1", h, count=1, flags=re.S)
    # the seal's accessible name starts with the letters it shows (WCAG 2.5.3)
    h = h.replace('aria-label="Open the Catalogue — Noble Father Creations" class="nf-seal"', 'aria-label="NF: open the Catalogue of Noble Father Creations" class="nf-seal"')
    part = CH[slug]["part"] if kind == "chapter" and slug in CH else None
    if part in STOCK_NAME:
        h = h.replace('<html lang="en">', f'<html lang="en" data-part="{part}">', 1)
    # two theme colours (the light one is the Part's copy stock)
    h = re.sub(r'<meta name="theme-color" content="[^"]*">',
               f'<meta name="theme-color" content="{STOCK.get(part, LIGHT["bg"])}" media="(prefers-color-scheme: light)">'
               f'<meta name="theme-color" content="{DARK["bg"]}" media="(prefers-color-scheme: dark)">', h, count=1)
    # the owner-approved line at the top of every fill-in sheet (scripts or not)
    h = h.replace('<div class="blk blk-sheet">', f'<div class="blk blk-sheet">\n<p class="aw-own">{OWN_DEVICE}</p>')
    if kind == "chapter" and slug in CRISIS:
        h = h.replace("<article>", '<article class="aw-plain">', 1).replace("<body>", '<body class="aw-crisis">', 1)
    # each top-level h2 of a chapter and everything to the next one sits on its own sheet (markup only, no words)
    if kind == "chapter" and slug not in CRISIS:
        h = _sheets(h)
    # the interlude plate at the end of a chapter (none on the safety page)
    # round 13 (M3): the cover at the foot of the index is held by a clip, like the title prints
    h = re.sub(r'(<div class="cover-foot">)(<img [^>]*>)', r'\1<span class="aw-held">\2</span>', h, count=1)
    # round 13 (M8): each Next card is printed on the paper of the chapter it leads to
    def _ns(m):
        p2 = CH[m.group(1)]["part"] if m.group(1) in CH else None
        return m.group(0) if p2 not in STOCK_NAME else f'<a href="/atwill/{m.group(1)}" style="--ns:{STOCK[p2]}"><small>'
    h = re.sub(r'(?s)(<[a-z]+ class="next".*?</ul>)', lambda blk: re.sub(r'<a href="/atwill/([a-z0-9-]+)"><small>', _ns, blk.group(1)), h, count=1)
    # round 13 (C3): on a desk-wide screen the head's contents move to a margin card: a stamp, where you are, the routing slip
    if kind == "chapter" and slug not in CRISIS:
        loc = re.search(r'<p class="loc">(.*?)</p>', h, flags=re.S)
        otp = re.search(r'<details class="otp"><summary>On this page</summary><ol>(.*?)</ol></details>', h, flags=re.S)
        nx = re.search(r'<[a-z]+ class="next".*?<li>(<a href="[^"]+"[^>]*><small>.*?</a>)</li>', h, flags=re.S)
        if loc and otp:
            lt = re.sub(r"<[^>]+>", "", loc.group(1))
            pn, _, rest = lt.partition(", ")
            stamp = f'<p class="aw-stamp" aria-hidden="true"><b>{pn}</b>{rest}</p>'
            if rest.startswith("chapter 1 of"):   # round 14: a Part opens on a divider tab in its own paper
                pno, _, pname = pn.partition(": ")
                pk = CH[slug]["part"]
                tk = list(STOCK_NAME).index(pk) if pk in STOCK_NAME else 0
                h = h.replace('<div class="sky"', f'<p class="aw-divider" aria-hidden="true" style="--dvs:{STOCK.get(pk, LIGHT["bg"])};--tk:{tk * 7}%">'
                              f'<span>{pno}<small>{pname}</small></span></p><div class="sky"', 1)
            route = f'<p class="aw-route">{nx.group(1)}</p>' if nx else ""
            aside = f'<aside class="aw-margin" aria-label="On this page"><div class="aw-card">{stamp}<ol>{otp.group(1)}</ol>{route}</div></aside>'
            h = h.replace('<main id="text">', '<main id="text">' + aside, 1)
    if kind == "index":   # the cover sits in a labelled region, like each chapter's title block (axe "region")
        h = re.sub(r'<div class="sky hero"(?![^>]*role=)', '<div class="sky hero" role="region" aria-label="Title"', h, count=1)
    if kind == "index":   # round 16: a loose print beside the danger line on a desk-wide screen (decorative)
        h = h.replace('<p class="safe">', '<figure class="aw-loose" aria-hidden="true"><img src="/atwill/art/title-where-are-you-right-now.webp" width="720" height="540" alt="" loading="lazy" decoding="async"></figure><p class="safe">', 1)
    # a title that opens on a quotation mark hangs it in the margin, so the letters keep the left edge
    h = re.sub(r'<h1 id="top">“', '<h1 id="top"><span class="aw-hang">“</span>', h, count=1)
    # owner, 16 Dec 2026: every chapter has its own title image, clipped to the form under the question
    # (it replaces the stamp/folder plate that used to repeat at the end of every chapter)
    if kind == "chapter" and slug not in CRISIS and (HERE / "art" / f"title-{slug}.avif").exists():
        fig = (f'<figure class="aw-exhibit" aria-hidden="true"><picture><source srcset="{BASE}/art/title-{slug}.avif" type="image/avif">'
               f'<img src="{BASE}/art/title-{slug}.webp" width="720" height="540" alt="" fetchpriority="high" decoding="async"></picture></figure>')
        h, n = re.subn(r'(<p class="q"[^>]*>.*?</p>)', lambda m: m.group(1) + fig, h, count=1, flags=re.S)
        assert n == 1, f"title image: no question line on {slug}"
    return h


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
    hero = (f'<div class="sky hero">' + _pic("hero", "phone", "wide", 720, 1280, cls="plate-hero", lazy=False)
            + '<div class="in"><h1>At Will</h1><p class="sub">The coercive workplace, US edition</p></div></div>\n')
    body = (hero + '<main id="text"><div class="lead">'
            '<p class="q">When your job uses your need for it against you. A free guide to the tactics, the law in your state '
            'and what to do next.</p>'
            f'<p class="safe">If you’re in danger right now, call 911. If work has you thinking about not being here, call or text 988. '
            f'<a href="{BASE}/if-youre-not-safe-at-work">If you’re not safe at work</a>. The red <b>Leave</b> button, bottom left, clears this page at once.</p></div>'
            f'<section class="sec" aria-labelledby="w-h"><h2 id="w-h">Where are you right now?</h2>'
            '<p class="lede">Pick the line closest to this week. It opens the chapters that matter first.</p>'
            f'{where}</section>'
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="skip" for="q">Search the book</label>'
            '<input id="q" type="search" placeholder="my boss keeps changing my targets…" autocomplete="off" spellcheck="false"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            f'<p class="lede">{len(PLAN["chapters"])} chapters: three to start, then {n} in eight parts. Every chapter stands alone, with sources and the law it rests on.</p>'
            f'<ul class="where" style="margin-bottom:32px"><li><a href="{BASE}/how-to-use-this-book">How to use this book</a></li>'
            f'<li><a href="{BASE}/if-youre-not-safe-at-work">If you’re not safe at work</a></li></ul>{contents_list()}</section>'
            '<section class="sec" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            f'<div class="cover-foot"><img src="{BASE}/cover.webp" width="720" height="1073" alt="At Will by Shae Stovell, book cover" loading="lazy" decoding="async"><div>'
            '<p class="lede"><b>v5.3, 16 December 2026.</b> A new look: each chapter now reads like a form on a clerk’s desk, '
            'with its own title photograph, ballpoint marks in the margin and a page that turns like a sheet torn off a pad. '
            'The help numbers are on the first screen of the home page, and the dark version keeps each part’s colour. '
            'Nothing in the text changed.</p>'
            '<p class="lede"><b>v5.2, 15 December 2026.</b> Corrected who named institutional betrayal and when: the psychologist Jennifer Freyd introduced the term in 2008, then set it out with Carly Parnitzke Smith. The page numbers of their 2014 paper are now right too (575–587).</p>'
            f'<p class="lede"><b>v5.1, 14 December 2026.</b> Every web address in the sources is now a link, and a new <a href="{BASE}/sources">Sources</a> page lists every source in the book with the chapters that use it. A new share picture for links.</p>'
            f'<p class="lede"><b>v5, December 2026.</b> Rewritten for US readers and greatly expanded: {len(PLAN["chapters"])} chapters, {n} of them in eight parts, '
            'every legal line tied to federal law or a named state and checked against the official source, a two-minute version and one '
            'small plan at the top and end of each chapter, replies you can copy, check-yourself cards, sheets you can fill in on screen '
            'or print, and links to the matching patterns in the Pattern Decoder.</p>'
            '<p class="lede">v4 and earlier, 2026. The first editions, written for readers in any country.</p></div></div></section></main>')
    page = frame(title="At Will: A Free Guide to the Coercive Workplace (US)", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")
    return POST("index", "index", page)


def share_card():
    """1200x630 share card: the dark stack plate with the title struck over its empty half (Pillow, OFL fonts)."""
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.open(HERE / "assets/gen/hero-stack-dark-16x9.webp").convert("RGB").resize((1120, 625))
    card = Image.new("RGB", (W, H), DARK["bg"]); card.paste(im, (W - 1120 + 40, 3))
    d = ImageDraw.Draw(card)
    fd = ROOT / "tools/fonts"
    title = ImageFont.truetype(str(fd / "bricolagegrotesque/BricolageGrotesque[opsz,wdth,wght].ttf"), 170); title.set_variation_by_axes([96, 800, 77])
    sub = ImageFont.truetype(str(fd / "fraunces/Fraunces-Italic[SOFT,WONK,opsz,wght].ttf"), 44); sub.set_variation_by_axes([36, 400, 0, 1])
    small = ImageFont.truetype(str(fd / "bricolagegrotesque/BricolageGrotesque[opsz,wdth,wght].ttf"), 26); small.set_variation_by_axes([14, 650, 100])
    d.text((76, 128), "At Will", font=title, fill="#3a4a8c")
    d.text((70, 122), "At Will", font=title, fill=DARK["fg"])
    d.text((76, 320), "The coercive workplace,", font=sub, fill=DARK["fg"])
    d.text((76, 372), "US edition", font=sub, fill=DARK["fg"])
    d.text((76, 520), "Free to read. noblefathercreations.com/atwill", font=small, fill=DARK["fg2"])
    card.save(OUT / "og.png", optimize=True)


# comments stay in this file, not in every page
CSS = re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", CSS, flags=re.S))

SEARCH_PRIVATE = True
COUNT_ALL = True
SEARCH_SEALED = True
HOUSE_VEIL = False
