"""The Slow Take's skin: everything about this book that is its own (look, cover, crisis lines).

Loaded by scripts/book/build_book.py, which runs this file with the engine's names already defined (BASE, URL, S, SH,
html, re, ico, mask, telify, CH, ORDER, PLAN, PARTS, META, META_BODY, ROMAN, frame, contents_list, tools_list, OUT).
Text never lives here: words are in content/slowtake-v2/ (the cover page, the call list, the notice and the short
labels on the reader's tools are the exceptions every skin carries).

Design: "Safety paper" (design pass of 12 December 2026, content/slowtake-v2/DESIGN-PASS.md), built on ST7/ST10.
A cheque is printed on safety paper: a pale tinted ground with a fine engraved pattern, made so that a slow, careful
alteration shows. That is this book's whole job, so the page is drawn as that paper. The reader is an adult child,
tired and scanning a phone for what to do next, and the parent may read too, on a tablet with glasses on:
  - One family, Hanken Grotesk, the library's one sans-serif book (reference-manual reading, ST7). The v4 subsets
    carry plain text; the fuller Hanken files (the homepage's own, OFL) carry "$", accented letters and the rarer
    marks, loaded only on pages that use one. Weight carries the hierarchy: 700 headings, 500 the short answer,
    400 reading.
  - Large and loose: 19px reading text (18px on small phones, 20px on tablets and up), 1.65 leading, a 38rem column,
    labels in sentence case at body-adjacent size. Body text is at least 12:1 on its paper; no tiny grey.
  - Paper: a pale green-grey (cheque paper), ink a green-black; the night a deep green-black. It replaces v4's
    cream, which sat on top of The Loop's paper and is the first default the design skills name.
  - The engraved band: a fine guilloche strip (interlaced waves, the security pattern on a cheque's edge) runs
    across the top of every title band and under the cover title. It never sits behind text.
  - The thread (BOOKS.md, ST7) stays as the signature: one brass line down each chapter, the short answer a filled
    node, headings rings, blocks dots, the step to try a brass diamond, a warning a rust ring. The contents list hangs
    from the same thread, one dot a chapter.
  - Fewer boxes: the two-minute version, the step to try, the warning and the sheet are the only cards; the scene is
    a tinted note, the decoder and the recall list are ruled rows; no side stripe anywhere.
  - Fourteen part inks in warm earth (olive, brass, rust, moss ...), each AA on all six papers (check-contrast.py).
  - One rust, and it means safety: Leave, the call-now list, warnings, the urgent note. The house seal is drawn flat
    and still in the page's own ink, and the catalogue's dark page-change veil is switched off on this light paper.
  - Leave comes first in every page's tab order and is a real link, so it still leaves with scripts off.
  - The reader's tools (scripts that only add, never hide; nothing is stored): every phone number in the book is
    tap-to-call; a chapter with two or more numbers ends with "Numbers on this page", each with Copy and the section
    it came from; Print this sheet prints one sheet alone, with no book name or web address on the paper; Copy on a
    reply is announced to screen readers; a table too wide for the screen becomes a focusable, labelled scroller.
"""
import shutil as _shutil
from pathlib import Path as _Path
from urllib.parse import quote as _quote

BOOK = {
    "slug": "slowtake", "title": "The Slow Take", "version": "v5.3",
    "published": "2026-09-01",
    "description": ("A free US guide for adult children worried about a parent's money: scams, family and caregiver "
                    "exploitation, what to say, who to call and how to help."),
    "genre": ["Self-help", "Aging and family", "Psychology"],
    "about": ["Elder financial exploitation", "Elder financial abuse", "Elder fraud", "Undue influence",
              "Romance scams", "Power of attorney", "Caregiver abuse", "Aging parents"],
    "keywords": ["elderly parent being scammed", "elder financial abuse", "elder financial exploitation",
                 "undue influence", "power of attorney abuse", "romance scam elderly", "free book"],
    "notice_short": ("This is general information, not legal advice. It isn't financial or medical advice either, and it doesn't replace a qualified professional. Laws differ by state. "
                     "If someone is in danger right now, call 911."),
}

# Paper and ink. The light paper was #edf1e9 until the skills sweep of 12 Dec 2026: only delta-E 3.0 from The Loop's
# #f5f1e8, so the two read as one cream. #e4eedf is a truer cheque green, delta-E 6.3 from The Loop, 9.4 from The Silence
# and 10.0 from At Will (check-contrast.py holds it there); panel, card, hairline and band moved with it.
# "warm" is the one safety colour (rust): Leave, the call-now list, warnings. "thread", "brass" and
# "guil" (the engraved band) are drawn lines and marks, never text; "brassink" is the brass that text may use.
LIGHT = {"bg": "#e4eedf", "panel": "#d9e4d4", "card": "#f4f9f0", "fg": "#17211b", "fg2": "#44544a", "line": "#bac8b6",
         "thread": "#b39a58", "brass": "#856a1d", "brassink": "#664f12", "warm": "#9a3322", "leave": "#9a3322",
         "guil": "#b4c4af"}
DARK = {"bg": "#111813", "panel": "#172019", "card": "#1c2620", "fg": "#e4ebe4", "fg2": "#a6b6aa", "line": "#2d3b32",
        "thread": "#62573a", "brass": "#cfad57", "brassink": "#d8b660", "warm": "#f29c82", "leave": "#c0482e",
        "guil": "#2c3a30"}
LEAVE_HOVER = "#7a2718"

# Part inks: [light-paper ink, dark-paper ink], earth hues, each >= 4.5:1 on the three papers of its mode
# (check-contrast.py). A part is never told by colour alone: its title is always beside it.
ACC = {
    "start": ("#4c5a2c", "#8fa65a"),    # olive: the frame
    "i": ("#5e4b16", "#c89f2f"),        # brass: why this happens
    "ii": ("#93402a", "#d98063"),       # rust: scams by strangers
    "iii": ("#3a5030", "#8fb57c"),      # moss: family, friends and new romance
    "iv": ("#7a5223", "#c78a40"),       # ochre: caregivers, professionals and care homes
    "v": ("#2a5f56", "#52a99a"),        # verdigris: the paper trail
    "vi": ("#7f4756", "#c08d9a"),       # mulberry: your parent's side
    "vii": ("#3d5f49", "#6ea481"),      # sage: the hard conversations
    "viii": ("#5f5a18", "#a19a2c"),     # mustard: protecting the money
    "ix": ("#8a3a34", "#d48c87"),       # brick: who to call
    "x": ("#3a5c67", "#70a3b2"),        # pine: when someone else decides
    "xi": ("#5a544b", "#a39b8e"),       # umber grey: the ledger (the mirror gets no colour of its own)
    "xii": ("#33642f", "#5aaa53"),      # fern: you, and after
    "back": ("#5c4234", "#c6a897"),     # walnut: the back of the book
}

SAFETY = "if-its-happening-right-now"
CRISIS = {SAFETY}                                                       # no byline or share line
HEAVY = {c["slug"] for c in PLAN["chapters"] if c.get("heavy")}
# Every chapter: this reader acts on phone numbers, and Social Security, Medicare, the VA and the Do Not Call Registry
# sit on chapters that are not crisis pages. Checked: no "$211"-style amount in the text that telify could misread.
TEL_PAGES = set(ORDER)

# ---------------------------------------------------------------- fonts
FONT_DIR = _Path(__file__).with_name("f")
FONT_FILES = ["hanken-grotesk-400-700-normal", "hanken-grotesk-400-700-italic", "hanken-grotesk-ext-normal",
              "hanken-grotesk-ext-italic"]


def _sync_fonts():
    """Make the build's f/ hold exactly this skin's fonts (copied from design/slowtake-v1/f, never fetched)."""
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

# The base files hold exactly this range (read from their cmap with font-cmap.mjs). The fuller files take "$", "~",
# accents and typographic extras, and load only on a page that uses one. "©" stays out on purpose: it sits in every
# footer and would pull 36 KB onto every page for one character (the system face draws it).
_BASE_RANGE = "U+20-23,U+25-7D,U+A7,U+B0,U+B7,U+2013-2014,U+2018-2019,U+201C-201D,U+2026,U+2190,U+2192"
_EXT_RANGE = ("U+24,U+7E,U+A0-A6,U+A8,U+AA-AF,U+B1-B6,U+B8-FF,U+2015,U+201A,U+201E,U+2020-2022,U+2025,U+2030,"
              "U+2039-203A,U+20AC,U+2122")


def _face(style, file, rng):
    return (f"@font-face{{font-family:'HankenGrotesk';font-weight:400 700;font-style:{style};font-display:swap;"
            f"src:url({BASE}/f/{file}.woff2) format('woff2');unicode-range:{rng}}}")


FONTS = "".join([_face("normal", "hanken-grotesk-400-700-normal", _BASE_RANGE),
                 _face("italic", "hanken-grotesk-400-700-italic", _BASE_RANGE),
                 _face("normal", "hanken-grotesk-ext-normal", _EXT_RANGE),
                 _face("italic", "hanken-grotesk-ext-italic", _EXT_RANGE)])


def _vars(p):
    return ";".join(f"--{k}:{v}" for k, v in p.items())


def _mask_svg(paths, w=24, h=24, sw=2):
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' fill='none' stroke='black' stroke-width='{sw}' "
           f"stroke-linecap='round' stroke-linejoin='round'>{paths.replace(chr(34), chr(39))}</svg>")
    return 'url("data:image/svg+xml,' + _quote(svg, safe="") + '")'


# The engraved band: two interlaced short waves and two long slow ones in one 48 x 12 tile, drawn as a mask so it
# takes the paper's own line colour in light and dark.
_GUIL = _mask_svg('<path d="M0 6Q6 0 12 6T24 6T36 6T48 6"/><path d="M0 6Q6 12 12 6T24 6T36 6T48 6"/>'
                  '<path d="M0 3Q12 9 24 3T48 3"/><path d="M0 9Q12 3 24 9T48 9"/>', 48, 12, .8)
_ICONS = {"guil": _GUIL, "search": _mask_svg('<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>'),
          "copy": ico("copy"), "arrow": ico("arrow"), "print": ico("printer"),
          "phone": _mask_svg('<path d="M13.832 16.568a1 1 0 0 0 1.213-.303l.355-.465A2 2 0 0 1 17 15h3a2 2 0 0 1 2 2v3a2 2 0 0 '
                             '1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v3a2 2 0 0 1-.8 1.6l-.468.351a1 1 0 0 0-.292 '
                             '1.233 14 14 0 0 0 6.392 6.384"/>', sw=1.75)}

_ACC_VARS = (":root{" + ";".join(f"--a-{k}:{v[0]}" for k, v in ACC.items()) + "}"
             "@media (prefers-color-scheme:dark){:root{" + ";".join(f"--a-{k}:{v[1]}" for k, v in ACC.items()) + "}}")

# Plain braces below; the computed values are dropped in by name at the end. Comments are stripped from the pages.
# The thread: --tx is the thread's centre measured from the column's left edge, --gut the indent of everything on it.
CSS = r"""
:root{color-scheme:light dark;%LIGHT%;--acc:#4c5a2c;--col:38rem;--gut:36px;--tx:11px;
--body:'HankenGrotesk','Hanken Grotesk',system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;--disp:var(--body);--sans:var(--body);
--ease-out:cubic-bezier(.23,1,.32,1);--night:var(--bg);--r:10px}
@media (prefers-color-scheme:dark){:root{%DARK%}}
%ACC_VARS%
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:80px;scroll-padding-bottom:96px}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.1875rem/1.65 var(--body);letter-spacing:-.003em;overflow-x:hidden;
-webkit-font-smoothing:antialiased;font-kerning:normal}
@media (min-width:900px){body{font-size:1.25rem}:root{--col:40rem}}
a{color:var(--acc);text-underline-offset:.2em;text-decoration-thickness:1px}a:hover{text-decoration-thickness:2px}
:focus-visible{outline:3px solid var(--fg);outline-offset:3px;border-radius:4px}
.skip{position:absolute;left:-999px;top:0;background:var(--bg);color:var(--fg);padding:12px 16px;z-index:10000;border:1px solid var(--fg)}.skip:focus{left:8px;top:8px}
.sr{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
b,strong{font-weight:700}em{font-style:italic}
/* the bar: the book's name, Search, Help, Leave. Leave is first in the page and drawn at the right, in rust */
.bar{position:sticky;top:0;z-index:9000;display:flex;align-items:center;gap:8px;min-height:64px;padding:8px 66px 8px 12px;
padding-top:calc(8px + env(safe-area-inset-top,0px));background:var(--bg);border-bottom:1px solid var(--line)}
.bar .home{order:1;margin-right:auto;font:700 1.125rem/1.1 var(--body);letter-spacing:-.01em;color:var(--fg);text-decoration:none;padding:12px 4px;white-space:nowrap}
.bar a.b{order:2;display:inline-flex;align-items:center;justify-content:center;min-height:48px;min-width:48px;padding:0 14px;border-radius:var(--r);
border:1px solid var(--line);background:var(--card);color:var(--fg);font:600 1rem/1 var(--body);text-decoration:none}
.bar a.b:hover{border-color:var(--fg2)}
.bar .leave{order:3;display:inline-flex;align-items:center;justify-content:center;min-height:48px;min-width:84px;padding:0 16px;border-radius:var(--r);
font:700 1.0625rem/1 var(--body);text-decoration:none;cursor:pointer}
.bar .leave,.rail .leave,.dock .leave{background:var(--leave)!important;border:1px solid var(--leave)!important;color:#fff!important}
.bar .leave:hover,.rail .leave:hover,.dock .leave:hover{background:%LEAVE_HOVER%!important;border-color:%LEAVE_HOVER%!important}
@media (max-width:440px){.bar{padding-right:60px;gap:6px}.bar .home{font-size:1rem;white-space:normal;min-width:0;padding:6px 2px}
.bar a.b[href$="/search"]{font-size:0;padding:0;width:48px}.bar a.b[href$="/search"]::before{content:"";width:22px;height:22px;background:currentColor;%M_SEARCH%}
.bar a.b{padding:0 12px}.bar .leave{min-width:76px;padding:0 12px}}
@media (max-width:340px){.bar .home{font-size:.9375rem}.bar a.b{padding:0 10px}.bar .leave{min-width:68px}}
/* the house seal, flat and still in the page's own ink (rust here means the way out, nothing else) */
.nf-seal{top:calc(10px + env(safe-area-inset-top,0px))!important;bottom:auto!important;right:8px!important;width:46px!important;height:46px!important;
background:var(--card)!important;border:1px solid var(--line)!important;color:var(--fg2)!important;box-shadow:none!important;text-shadow:none!important;
animation:none!important;transition:none!important;font:700 13px/1 var(--body)!important;letter-spacing:.04em!important}
.nf-seal:hover{transform:none!important;border-color:var(--fg2)!important;color:var(--fg)!important;box-shadow:none!important}
.nf-seal:focus-visible{outline:3px solid var(--fg)!important;outline-offset:2px!important}
.nf-veil,.nf-veil.nf-veil-out{opacity:0!important;animation:none!important;transition:none!important}
::view-transition-old(root),::view-transition-new(root){animation:none!important}
@keyframes st-fade{from{opacity:0}to{opacity:1}}
/* the title band: the part's ink as a rule, then the engraved band, then the location, title and the reader's question */
.sky{--rule:var(--acc);padding:4px 16px 0;background:var(--panel);box-shadow:inset 0 4px 0 var(--rule);border-bottom:1px solid var(--line)}
.sky::before,.guil{content:"";display:block;height:12px;background:var(--guil);%M_GUIL_X%}
.sky::before{margin:0 -16px}
.sky .in,.wrap{max-width:var(--col);margin:0 auto;position:relative}
.sky .in{padding:28px 0}
.loc{font-size:1rem;line-height:1.45;font-weight:600;color:var(--fg2);margin:0 0 12px}
.loc a{color:var(--acc);text-decoration:none;display:inline-block;padding:12px 0;margin:-12px 0}.loc a:hover{text-decoration:underline}
h1{font:700 clamp(2rem,1.55rem + 2.2vw,2.875rem)/1.1 var(--body);letter-spacing:-.022em;margin:0 0 16px;color:var(--fg);text-wrap:balance}
.q{color:var(--fg2);margin:0;font-size:1.25rem;line-height:1.5;text-wrap:pretty}
main{padding:0 16px 72px}
/* ------------------------------------------------ the thread: one line down the chapter, every entry hung off it */
main:has(>article){position:relative}
main:has(>article)::before{content:"";position:absolute;top:0;bottom:72px;width:2px;background:var(--thread);
left:calc(max(16px,(100% - var(--col)) / 2) + var(--tx) - 1px)}
main>.callnow,main>.short,main>.notice,main>article,main>details.sources,main>.next,main>.end{padding-left:var(--gut)}
/* the short answer opens the record: a filled brass node, the answer a step above body size, on the paper itself */
.short{max-width:var(--col);margin:0 auto;position:relative}main>.short{padding-top:32px;padding-bottom:12px}
main>.short::before{content:"";position:absolute;left:calc(var(--tx) - 8px);top:37px;width:16px;height:16px;border-radius:50%;background:var(--brass);box-shadow:0 0 0 4px var(--bg)}
.short .lab{font-size:1rem;font-weight:700;color:var(--acc);margin:0 0 6px}
.short p:last-child{margin:0;font-size:1.25rem;line-height:1.55;font-weight:500;text-wrap:pretty}
.notice{max-width:var(--col);margin:0 auto 24px;font-size:1rem;line-height:1.5;color:var(--fg2)}
article{max-width:var(--col);margin:0 auto;overflow-wrap:break-word}
article h2{font:700 1.5rem/1.25 var(--body);letter-spacing:-.012em;margin:2.2em 0 .5em;color:var(--fg);text-wrap:balance;scroll-margin-top:80px;position:relative}
main>article>h2::before{content:"";position:absolute;left:calc(var(--tx) - var(--gut) - 8px);top:calc(.625em - 8px);width:16px;height:16px;border-radius:50%;
border:3px solid var(--acc);background:var(--bg);box-sizing:border-box}
article h3{font:700 1.25rem/1.3 var(--body);margin:1.6em 0 .4em;scroll-margin-top:80px}
article p{margin:0 0 1.05em;text-wrap:pretty}
article ul,article ol{padding-left:1.3em;margin:0 0 1.2em}article li{margin:.45em 0}article li::marker{color:var(--acc);font-weight:700}
ul.checks{list-style:none;padding:0}ul.checks li{margin:0;border-bottom:1px solid var(--line)}
ul.checks input{width:24px;height:24px}
ul.checks input:checked{background:var(--acc) var(--m-checkl) center/16px no-repeat!important}
@media (prefers-color-scheme:dark){ul.checks input:checked{background:var(--acc) var(--m-checkd) center/16px no-repeat!important}}
blockquote{margin:1.6em 0;padding:0}
blockquote.pull,article .blk-pull{font:600 1.3125rem/1.45 var(--body);letter-spacing:-.008em;color:var(--fg);padding:0}
blockquote.pull::before,article .blk-pull::before{content:"";display:block;width:48px;height:3px;background:var(--brass);margin:0 0 14px;border-radius:2px}
blockquote.pull p,article .blk-pull p{margin:0 0 .5em}blockquote.pull p:last-child,article .blk-pull p:last-child{margin:0}
blockquote.say{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:12px 0}
blockquote.say p{margin:.3em 0}blockquote.say strong{color:var(--acc);font-size:1rem}
.tbl{overflow-x:auto;margin:1.4em 0;border:1px solid var(--line);border-radius:var(--r);background:var(--card)}
table{border-collapse:collapse;width:100%;font-size:1.0625rem;line-height:1.45;font-variant-numeric:tabular-nums}
th,td{text-align:left;vertical-align:top;padding:12px;border-bottom:1px solid var(--line)}
tr:last-child td{border-bottom:0}th{font-weight:700;font-size:1rem;color:var(--fg2);background:var(--panel)}
a.tel{white-space:nowrap;font-weight:700;font-variant-numeric:tabular-nums;display:inline-block;padding:8px 2px;margin:-8px 0}
details.sources{max-width:var(--col);margin:48px auto 0;font-size:1.0625rem}
details.sources summary{cursor:pointer;min-height:48px;display:flex;align-items:center;gap:12px;font-weight:700;color:var(--fg);list-style:none;
border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
details.sources summary::-webkit-details-marker{display:none}
details.sources summary::before,.otp summary::before{content:"";flex:none;width:9px;height:9px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;
transform:rotate(-45deg);transition:transform .2s var(--ease-out);margin:0 4px 0 2px}
details.sources[open] summary::before,.otp[open] summary::before{transform:rotate(45deg)}
details.sources ul{color:var(--fg2);padding-left:1.2em}details.sources li{margin:.5em 0;overflow-wrap:anywhere}
/* the record closes on "Next": a square brass node, rows like a manual's index */
.next{max-width:var(--col);margin:48px auto 0;position:relative}
main>.next::before{content:"";position:absolute;left:calc(var(--tx) - 8px);top:2px;width:16px;height:16px;background:var(--brass);border-radius:3px;box-shadow:0 0 0 4px var(--bg)}
.next h2{font:700 1.0625rem/1.3 var(--body);color:var(--fg);margin:0 0 8px}
.next ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.next a{display:block;padding:16px 0;text-decoration:none;color:var(--fg);border-bottom:1px solid var(--line);font-weight:700;line-height:1.35;font-size:1.125rem}
.next a small{display:block;font-size:.95rem;font-weight:600;color:var(--acc);margin-bottom:2px}
.next a:hover{color:var(--acc)}
.end{max-width:var(--col)!important}
footer{border-top:1px solid var(--line);padding:32px 16px 96px;font-size:1rem;line-height:1.55;color:var(--fg2);background:var(--panel)}
footer .wrap p{margin:0 0 12px}footer nav{display:flex;flex-wrap:wrap;gap:0 24px}footer nav a{display:inline-flex;min-height:48px;align-items:center}
@media (max-width:420px){body{font-size:1.125rem}:root{--gut:28px;--tx:9px}article h2{font-size:1.375rem}}
a,.bar a.b,.where a,.next a,.find button,.dv-copy,.st-btn,ul.sort summary{transition:color .15s ease,background-color .15s ease,border-color .15s ease}
@media (prefers-reduced-motion:no-preference){.dv-copy:active,.st-btn:active,.find button:active,.bar a.b:active,.bar .leave:active{transform:scale(.97)}
ul.sort details[open] p{animation:st-fade 160ms ease-out both}}
/* the call-now list on the safety page: big rust numbers, one tap each */
.callnow{list-style:none;max-width:var(--col);margin:32px auto 8px;display:grid;grid-template-columns:1fr;gap:12px}
@media (min-width:600px){.callnow{grid-template-columns:1fr 1fr}}
.callnow a{display:flex;flex-direction:column;justify-content:center;gap:4px;min-height:84px;padding:14px 18px;border:2px solid var(--warm);
border-radius:var(--r);background:var(--card);color:var(--fg);text-decoration:none;font-size:1rem;line-height:1.35}
.callnow b{font:700 1.625rem/1.1 var(--body);letter-spacing:-.01em;color:var(--warm);font-variant-numeric:tabular-nums}
.callnow a:hover{background:var(--panel)}
body:has(.callnow){--acc:var(--warm)}
body:has(.callnow) .sky{--rule:var(--warm)}
@media (prefers-reduced-motion:reduce){*,::before,::after{transition:none!important;animation:none!important}}
""" + SH.SHELL_CSS + r"""
/* shell chrome on this book's paper (the shell's defaults assume a dark page) */
.by{color:var(--fg2)!important;font-size:1rem;margin:16px 0 0}.by a{color:var(--fg)!important}
.mode{background:var(--card)!important;border:1px solid var(--line)!important}
.mode button,.disc{color:var(--fg)!important;font-weight:600}
.mode button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.disc{background:var(--card)!important;border:1px solid var(--line)!important}
.disc[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.otp{background:var(--card)!important;border:1px solid var(--line)!important;border-radius:var(--r)!important}
.otp summary{color:var(--fg)!important;min-height:48px!important}.otp a{color:var(--fg2)!important;border-top-color:var(--line)!important;min-height:44px}.otp a:hover{color:var(--fg)!important}
.otp summary::before{content:""!important}.otp[open] summary::before{transform:rotate(45deg)!important}
.prog{height:3px!important}.prog i{background:var(--brass)!important}
.share button{color:var(--acc)}
.rail{background:var(--card)!important;border:1px solid var(--line)!important;border-radius:var(--r)!important}
.rail .r-t{font:700 1.125rem/1.25 var(--body)!important;color:var(--fg)!important}
.rail ol a{color:var(--fg2)!important}.rail ol a:hover{color:var(--fg)!important}.rail .r-loc a{color:var(--acc)!important}
.rail .leave{box-shadow:0 -12px 12px var(--card)!important;border-radius:var(--r)!important;display:flex;align-items:center;justify-content:center;text-decoration:none}
@media (min-width:1100px){.rail{right:calc(50% + var(--col) / 2 + 32px)!important;width:min(256px,calc(50vw - var(--col) / 2 - 48px))!important}}
.dock{background:var(--panel)!important;border-top:1px solid var(--line)!important}
.dock a,.dock button{background:var(--card)!important;color:var(--fg)!important;border:1px solid var(--line)!important;border-radius:var(--r)!important}
.dock button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important;border-color:var(--fg)!important}
.dock .leave{border-radius:var(--r)!important;text-decoration:none}
footer .disc{color:var(--fg)!important}
/* contents and the one-page book: the engine writes a white heading inline for a dark page */
.wrap h2[style],section>h2[style]{font:700 1.5rem/1.25 var(--body)!important;color:var(--fg)!important;letter-spacing:-.012em}
/* ---------------------------------------------------------------- blocks, hung off the thread */
article .blk{margin:2.25rem 0;position:relative}
article .blk h2{font:700 1.25rem/1.3 var(--body);color:var(--fg);margin:0 0 .5em;scroll-margin-top:80px}
article .blk>:last-child{margin-bottom:0}
main>article>.blk::after{content:"";position:absolute;left:calc(var(--tx) - var(--gut) - 6px);top:22px;width:12px;height:12px;border-radius:50%;background:var(--acc);
box-shadow:0 0 0 4px var(--bg)}
main>article>.blk-pull::after{display:none}
.blk-sort::before,.blk-try::before,.blk-sheet::before,.blk-decoder::before,.blk-warn::before,.blk-ask::before{display:block;font:700 1rem/1.35 var(--body);margin:0 0 10px}
article .blk-summary,article .blk-try,article .blk-warn,article .blk-sheet{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:16px 18px 18px}
/* the two-minute version: the one plain card; its own heading, in the part's ink, is the label */
article .blk-summary{margin-top:8px}
main>article>.blk-summary::after{top:26px}
article .blk-summary h2{font-size:1rem;color:var(--acc);margin:0 0 6px}
article .blk-summary ul{margin:0;padding-left:1.2em}article .blk-summary li{margin:.5em 0}
article .blk-summary li:last-child{font-weight:700}
/* the scene: a tinted note, no border; its first line ("A made-up family. Close enough to help.") is the label */
article .blk-scene{background:var(--panel);border-radius:var(--r);padding:16px 18px 18px}
article .blk-scene>p:first-child{font-size:1rem;font-weight:700;color:var(--acc);margin:0 0 10px}
article .blk-scene>p:first-child em{font-style:normal}
/* the decoder: three ruled fields; the reply carries the weight, Copy beside its label */
.blk-decoder::before{content:"What was said, and a reply";color:var(--acc)}
.dv-p{display:flex;flex-direction:column;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
article .dv{margin:0;max-width:none;padding:12px 0}
article .dv+.dv{border-top:1px solid var(--line)}
.dv-l,.dv-t{display:block}
.dv-l{font-size:.95rem;font-weight:700;color:var(--fg2);margin:0 0 4px}
.dv-say .dv-t{font-style:italic}
article .dv-reply{background:var(--card);margin:0 -10px;padding:12px 10px;border-radius:8px}
article .dv+.dv-reply{border-top-color:transparent}
.dv-reply .dv-l{color:var(--acc)}.dv-reply .dv-t{font-weight:500;font-size:1.0625em}
.dv-h{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 4px}.dv-h .dv-l{margin:0}
.dv-copy,.st-btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;min-width:48px;cursor:pointer;font:700 1rem/1 var(--body);
flex:none;padding:0 16px;border-radius:var(--r);border:2px solid var(--acc);background:transparent;color:var(--acc)}
.dv-copy::before,.nm-copy::before{content:"";width:18px;height:18px;background:currentColor;%M_COPY%}
.dv-copy:hover,.st-btn:hover{background:var(--acc);color:var(--bg)}
/* recall: each question a numbered row; the answer stays behind a tap */
.blk-sort::before{content:"Before you look: try to answer each one";color:var(--fg2)}
ul.sort{list-style:none;margin:0;padding:0;counter-reset:q;border-top:1px solid var(--line)}
ul.sort li{counter-increment:q;border-bottom:1px solid var(--line);margin:0}
ul.sort summary{cursor:pointer;list-style:none;display:flex;gap:12px;align-items:flex-start;min-height:52px;padding:14px 0;font-weight:700;line-height:1.4}
ul.sort summary::-webkit-details-marker{display:none}
ul.sort summary::before{content:counter(q);flex:none;display:grid;place-content:center;width:30px;height:30px;border-radius:50%;
border:2px solid var(--acc);color:var(--acc);font-size:.95rem;font-variant-numeric:tabular-nums;margin-top:-2px}
ul.sort summary::after{content:"Show";margin-left:auto;flex:none;font-size:.95rem;font-weight:700;color:var(--acc);padding:0 0 0 8px}
ul.sort details[open] summary::after{content:"Hide"}
ul.sort summary:hover{color:var(--acc)}
ul.sort details p{margin:0 0 16px 42px;padding:10px 14px;background:var(--panel);border-radius:8px}
/* try this: one small step, on a brass-edged card, its node a brass diamond */
article .blk-try{border:2px solid var(--brass)}
main>article>.blk-try::after{background:var(--brass);width:16px;height:16px;left:calc(var(--tx) - var(--gut) - 8px);top:20px;border-radius:3px;transform:rotate(45deg)}
.blk-try::before{content:"Try this: " attr(data-arg);color:var(--brassink)}
.blk-try:not([data-arg])::before{content:"Try this"}
/* warn: a rust hairline all round, a rust ring on the thread, the label said plainly */
article .blk-warn{border:1.5px solid var(--warm)}
main>article>.blk-warn::after{background:var(--bg);border:3px solid var(--warm);box-sizing:border-box;width:14px;height:14px;left:calc(var(--tx) - var(--gut) - 7px)}
.blk-warn::before{content:attr(data-arg);color:var(--warm)}
.blk-warn:not([data-arg])::before{content:"Before you act"}
/* a question to ask yourself: the question in weight, no box */
.blk-ask::before{content:"A question to ask yourself";color:var(--acc)}
article .blk-ask p{font:600 1.3125rem/1.45 var(--body);letter-spacing:-.008em;margin:0}
/* bridge: a door to another book in the library, a quiet row with an arrow */
article .blk-bridge{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:14px 0 14px 34px}
.blk-bridge::before{content:"";position:absolute;left:0;top:18px;width:22px;height:22px;margin:0;background:var(--acc);%M_ARROW%}
main>article>.blk-bridge::after{width:10px;height:10px;left:calc(var(--tx) - var(--gut) - 5px);top:24px;background:var(--bg);border:2px solid var(--acc);box-sizing:border-box}
article .blk-bridge a{font-weight:700}
/* sheet: cut out along the dashes; its own title shows; prints on a page of its own */
article .blk-sheet{border:2px dashed var(--fg2);background:var(--card)}
.blk-sheet::before{content:"A sheet to print: " attr(data-arg);color:var(--fg);font-size:1.125rem;padding-left:32px;min-height:24px;background:var(--m-printl) left top/22px no-repeat}
@media (prefers-color-scheme:dark){.blk-sheet::before{background-image:var(--m-printd)}}
.blk-sheet:not([data-arg])::before{content:"A sheet to print and fill in by hand"}
article .blk-sheet h2{font-size:1.25rem;margin:1em 0 .3em}article .blk-sheet h2:first-of-type{margin-top:.2em}
article .blk-sheet li{line-height:1.9}
article .blk-sheet .tbl{background:var(--bg)}
.st-acts{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;margin:16px 0 0;padding-top:14px;border-top:1px dashed var(--line)}
.st-acts p{margin:0;font-size:1rem;color:var(--fg2);flex:1 1 14em}
.st-print::before{content:"";width:18px;height:18px;background:currentColor;%M_PRINT%}
/* numbers on this page (added by script when a chapter gives two or more): call, copy, see where it came from */
.nums{margin:2.75rem 0 0;position:relative;border-top:1px solid var(--line)}
main>article>.nums::after{content:"";position:absolute;left:calc(var(--tx) - var(--gut) - 8px);top:22px;width:16px;height:16px;border-radius:50%;background:var(--bg);
border:3px solid var(--brass);box-sizing:border-box}
.nums h2{font-size:1.25rem!important;margin:16px 0 4px!important}
.nums>p{margin:0 0 8px;color:var(--fg2);font-size:1rem}
.nums ul{list-style:none;margin:0;padding:0}
.nums li{display:flex;flex-wrap:wrap;align-items:center;gap:4px 12px;padding:10px 0;border-bottom:1px solid var(--line);margin:0}
.nums a.tel{font-size:1.375rem;letter-spacing:-.005em;display:inline-flex;align-items:center;gap:10px;margin:0;padding:6px 0;min-height:48px;text-decoration:none}
.nums a.tel::before{content:"";width:20px;height:20px;background:currentColor;flex:none;%M_PHONE%}
.nums .nm-w{flex:1 1 12em;font-size:1rem;color:var(--fg2);line-height:1.4}
.nums .nm-w a{color:var(--fg2);display:inline-block;padding:8px 0;margin:-8px 0}
.nm-copy{min-height:44px!important;padding:0 14px!important;border-width:1.5px!important}
/* Just the steps: the short answer, the two-minute version, the steps, the decoder, warnings, sheets, lists, tables, numbers, safety links */
.steps article>:not(.blk-summary):not(.blk-try):not(.blk-decoder):not(.blk-warn):not(.blk-sheet):not(.nums):not(ul):not(ol):not(.tbl):not(h2:has(+ul,+ol,+.tbl)):not(p:has(a.tel,a[href$="/if-its-happening-right-now"])),
.steps details.sources{display:none}
.steps article::before{content:"Just the steps: the short version, the lists and the one thing to do. Tap Full read for the rest.";display:block;
margin:24px 0 0;padding:12px 16px;border-radius:var(--r);background:var(--panel);color:var(--fg);font-size:1rem;font-weight:600}
@media (forced-colors:active){.sky::before,.guil,.blk-bridge::before,.dv-copy::before,.nm-copy::before,.st-print::before,.nums a.tel::before,
.bar a.b[href$="/search"]::before{background:CanvasText!important;forced-color-adjust:none}
main:has(>article)::before,.path::before{background:CanvasText}.bar .leave,.rail .leave,.dock .leave{border:2px solid ButtonText!important}}
@media print{@page{margin:16mm}html{background:#fff;color-scheme:light}body{background:#fff;color:#000;font-size:12pt;line-height:1.5}
:root,body{--fg:#000!important;--fg2:#333!important;--line:#999!important;--acc:#000!important;--warm:#000!important;--brass:#000!important;--brassink:#000!important;--bg:#fff!important;--card:#fff!important;--panel:#fff!important;--thread:#fff!important}
.bar,.nf-seal,#nf-chrome,.next,footer nav,.skip,.prog,.rail,.dock,.tools,.otp,.share,.dv-copy,.nm-copy,.st-acts,footer .disc,.hrow,.end,.sr,.sky::before,.guil{display:none!important}
.sky{padding:0;border:0;box-shadow:none;background:#fff}.sky .in{border-bottom:2px solid #000;padding:0 0 12px}a{color:#000}article a[href^="http"]::after{content:" (" attr(href) ")";font-size:.85em}
main:has(>article)::before,main>article>h2::before,main>article>.blk::after,main>article>.nums::after,main>.short::before,main>.next::before{display:none!important}
main>.callnow,main>.short,main>.notice,main>article,main>details.sources{padding-left:0!important}main{padding:0}
article .blk-scene{background:none;border:1px solid #999}
article .blk-sheet{border:1.5px dashed #000;break-before:page;break-after:page}article .blk{break-inside:avoid}
.blk-sheet::before{padding-left:0;background:none!important}
article .blk-sheet td{height:2.4em}
ul.checks input{-webkit-print-color-adjust:exact;print-color-adjust:exact;border:1.5px solid #000!important;background:#fff!important}
ul.sort details>*{display:block!important}ul.sort summary::after{display:none}
.nums a.tel::before{display:none}
.callnow a{border-color:#000}h1,h2,h3{break-after:avoid}
html.print-one body>*:not(main),html.print-one main>*:not(article),html.print-one article>*:not(.printing){display:none!important}
html.print-one article .blk-sheet.printing{display:block!important;border:0;margin:0;padding:14mm;break-before:auto;break-after:auto}
html.print-one main,html.print-one article{padding:0!important;margin:0!important;max-width:none}}
"""

COVER_CSS = r"""
/* the cover: no picture at the top; the title set between two engraved bands, as on a cheque's face */
.sky:has(.cover){--rule:var(--brass)}
.cover{max-width:var(--col);margin:0 auto;padding:36px 0 32px}
.cover h1{font-size:clamp(2.75rem,1.9rem + 4.2vw,4.5rem);letter-spacing:-.03em;line-height:1;margin:0 0 14px}
.cover .sub{font-size:1.3125rem;font-weight:600;color:var(--fg);margin:0 0 18px;line-height:1.35}
.cover .q{margin:0 0 12px;max-width:34em}
.cover .stance{font-size:1.0625rem;color:var(--fg2);margin:0;font-weight:600}
.sky .guil.foot{margin:0 -16px}
.safe{max-width:var(--col);margin:32px auto 48px;background:var(--card);border:1.5px solid var(--warm);border-radius:var(--r);padding:16px 18px;font-size:1.0625rem;line-height:1.6}
.safe p{margin:0 0 10px}.safe p:last-child{margin:0;color:var(--fg2);font-size:1rem}
.safe .tel,.safe>p>a{color:var(--warm);font-weight:700}
.sec{max-width:var(--col);margin:0 auto 56px}
.sec>h2{font:700 1.625rem/1.2 var(--body);letter-spacing:-.015em;color:var(--fg);margin:0 0 8px}
.sec>p.lede,.lede{color:var(--fg2);margin:0 0 16px}
.lede.also{margin:20px 0 0;color:var(--fg)}
.lede.also a{font-weight:700;display:inline-block;padding:6px 0;margin:-6px 0}
.where{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.where a{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:56px;padding:14px 0;border-bottom:1px solid var(--line);color:var(--fg);
text-decoration:none;font-weight:700;line-height:1.3;font-size:1.125rem}
.where a::after{content:"";flex:none;width:20px;height:20px;background:var(--acc);%M_ARROW%}
.where a:hover{color:var(--acc)}
form.find{display:flex;gap:8px}form.find input{flex:1;min-width:0;min-height:52px;padding:0 16px;border-radius:var(--r);border:2px solid var(--fg2);background:var(--card);color:var(--fg);font:1.125rem var(--body)}
form.find input::placeholder{color:var(--fg2);opacity:1}
form.find button{min-height:52px;padding:0 20px;border-radius:var(--r);border:2px solid var(--fg);background:var(--fg);color:var(--bg);font:700 1.0625rem var(--body);cursor:pointer}
/* the contents: one thread down every part, a ring for each part, a dot in the part's ink for each chapter */
.path{list-style:none;margin:0;padding:0;position:relative}
.path::before{content:"";position:absolute;left:calc(var(--tx) - 1px);top:12px;bottom:24px;width:2px;background:var(--thread)}
.path>li{margin:0 0 32px;padding-left:var(--gut);position:relative}
.path h3{font:700 1.375rem/1.25 var(--body);letter-spacing:-.012em;margin:0;color:var(--fg);padding-bottom:10px;border-bottom:2px solid var(--pa);position:relative}
.path h3::before{content:"";position:absolute;left:calc(var(--tx) - var(--gut) - 10px);top:4px;width:20px;height:20px;border-radius:50%;box-sizing:border-box;
border:4px solid var(--pa);background:var(--bg)}
.path h3 small{display:block;font-size:.95rem;font-weight:700;letter-spacing:.02em;color:var(--pa);margin:0 0 2px}
.path ol{list-style:none;margin:0;padding:0}.path ol li{border-bottom:1px solid var(--line);position:relative}
.path ol li::before{content:"";position:absolute;left:calc(var(--tx) - var(--gut) - 5px);top:22px;width:10px;height:10px;border-radius:50%;background:var(--pa);
box-shadow:0 0 0 3px var(--bg)}
.path ol a{display:block;padding:14px 0;text-decoration:none;color:var(--fg)}
.path ol a b{display:block;font-weight:700;line-height:1.35;font-size:1.125rem}
.path ol a span{display:block;color:var(--fg2);font-size:1rem;line-height:1.45;margin-top:2px}
.path ol a:hover b{color:var(--pa);text-decoration:underline;text-underline-offset:.2em}
#part-back>h3>small{display:none}
.results{list-style:none;padding:0;margin:20px 0 0}.results li{border-top:1px solid var(--line)}.results a{display:block;padding:14px 0;text-decoration:none;color:var(--fg);font-weight:700}
.results a span{display:block;color:var(--fg2);font-size:1rem;font-weight:400}
.updates p{margin:0 0 12px}
.art{margin:0 0 20px;display:flex;gap:18px;align-items:flex-start}
.art img{width:104px;height:auto;border-radius:4px;flex:none}
.art figcaption{font-size:1rem;color:var(--fg2)}
@media print{.path::before,.path h3::before,.path ol li::before{display:none}.path>li{padding-left:0}.art{display:none}.safe{border-color:#000}}
"""

_ICON_VARS = {f"m-{k}": v for k, v in _ICONS.items()}
_ICON_VARS["m-checkl"] = ico("check", "#ffffff")
_ICON_VARS["m-checkd"] = ico("check", DARK["bg"])
_ICON_VARS["m-printl"] = ico("printer", LIGHT["fg2"])
_ICON_VARS["m-printd"] = ico("printer", DARK["fg2"])
CSS = (CSS + COVER_CSS).replace("%LIGHT%", _vars(LIGHT) + ";" + _vars(_ICON_VARS)).replace("%DARK%", _vars(DARK)) \
    .replace("%ACC_VARS%", _ACC_VARS).replace("%LEAVE_HOVER%", LEAVE_HOVER)
CSS = CSS.replace("%M_GUIL_X%", "-webkit-mask:var(--m-guil) 0 50%/48px 12px repeat-x;mask:var(--m-guil) 0 50%/48px 12px repeat-x;")
for _k in _ICONS:
    CSS = CSS.replace(f"%M_{_k.upper()}%", f"-webkit-mask:var(--m-{_k}) center/contain no-repeat;mask:var(--m-{_k}) center/contain no-repeat;")
assert "%" not in re.sub(r"[0-9.]+%|%2[0-9A-F]|%3[0-9A-F]|%[57][BD]|%[0-9A-F]{2}", "", CSS), "an unreplaced placeholder is left in the CSS"
# comments stay in this file, not in every page
CSS = re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", CSS, flags=re.S))

# ---------------------------------------------------------------- the reader's tools: scripts that only add, never hide
# Nothing here stores anything, and nothing leaves the page. Each tool builds itself from what is already in the HTML,
# so with scripts off the page reads exactly the same: the numbers stay tap-to-call in the text, the sheets print one
# to a page with the whole chapter, and a reply can be selected and copied by hand.
EXTRA_JS = r"""<script>
(function(){var D=document,H=D.documentElement;if(!D.querySelectorAll||!D.body||![].forEach||!Element.prototype.closest)return;
var live=D.createElement('p');live.className='sr';live.setAttribute('role','status');D.body.appendChild(live);
function say(t){live.textContent='';setTimeout(function(){live.textContent=t},60)}
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e}
var clip=!!(navigator.clipboard&&window.isSecureContext!==false);
D.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.dv-copy');if(b)setTimeout(function(){if(b.textContent==='Copied')say('Reply copied.')},300)});
var art=D.querySelector('main>article');
[].forEach.call(D.querySelectorAll('.tbl'),function(t){if(t.scrollWidth>t.clientWidth+1){t.tabIndex=0;t.setAttribute('role','region');t.setAttribute('aria-label','Table, scrolls sideways')}});
if(art&&!D.querySelector('.callnow')){var seen={},rows=[];
var where=function(a){var n=a;while(n.parentNode&&n.parentNode!==art)n=n.parentNode;var h=n.tagName==='H2'?n:null;
if(!h&&n.querySelectorAll){[].forEach.call(n.querySelectorAll('h2'),function(k){if(k.compareDocumentPosition(a)&4)h=k})}
for(var p=n.previousElementSibling;!h&&p;p=p.previousElementSibling){if(p.tagName==='H2')h=p}return h};
[].forEach.call(art.querySelectorAll('a.tel[href^="tel:"]'),function(a){var k=a.getAttribute('href');if(k==='tel:911'||seen[k])return;seen[k]=1;rows.push([a,where(a)])});
if(rows.length>1){var s=el('section','nums'),h=el('h2',0,'Numbers on this page'),ul=el('ul');h.id='numbers-on-this-page';s.setAttribute('aria-labelledby',h.id);
s.appendChild(h);s.appendChild(el('p',0,clip?'Tap a number to call it, or copy it to save in your phone.':'Tap a number to call it.'));
rows.forEach(function(r){var li=el('li'),a=el('a','tel',r[0].textContent);a.href=r[0].getAttribute('href');li.appendChild(a);
if(r[1]&&r[1].id){var w=el('span','nm-w','From '),l=el('a',0,'“'+r[1].textContent.trim()+'”');l.href='#'+r[1].id;w.appendChild(l);li.appendChild(w)}
if(clip){var b=el('button','st-btn nm-copy','Copy');b.type='button';b.setAttribute('aria-label','Copy '+a.textContent);
b.onclick=function(){navigator.clipboard.writeText(a.textContent).then(function(){b.textContent='Copied';say(a.textContent+' copied.');setTimeout(function(){b.textContent='Copy'},2000)},function(){})};li.appendChild(b)}
ul.appendChild(li)});s.appendChild(ul);art.appendChild(s)}}
if(!window.print)return;var st=null,t0=D.title;
function unprint(){if(!H.classList.contains('print-one'))return;H.classList.remove('print-one');
[].forEach.call(D.querySelectorAll('.printing'),function(x){x.classList.remove('printing')});if(st&&st.parentNode)st.parentNode.removeChild(st);st=null;D.title=t0}
addEventListener('afterprint',unprint);D.addEventListener('pointerdown',unprint);
[].forEach.call(D.querySelectorAll('article .blk-sheet'),function(sh){var a=el('div','st-acts'),b=el('button','st-btn st-print','Print this sheet');b.type='button';
b.onclick=function(){unprint();t0=D.title;H.classList.add('print-one');sh.classList.add('printing');st=el('style');st.textContent='@page{margin:0}';D.head.appendChild(st);
D.title=' ';say('Print dialog opened for this sheet.');window.print()};
a.appendChild(b);a.appendChild(el('p',0,'Prints this sheet alone, with no book name or web address on the paper.'));sh.appendChild(a)});
})();
</script>"""

# ---------------------------------------------------------------- hooks the engine calls (scripts/book/build_book.py)
OG_ALT = "The Slow Take by Shae Stovell, a free book for adult children worried about a parent's money"
HELP_SLUG = SAFETY
ABOUT_SLUG = "how-to-use-this-book"
WHOLE_DESC = True   # pass B, 13 Dec: meta descriptions in whole sentences, never cut with "…"
# pass B, 13 Dec: one line on the last page naming sibling books, plain links (no counters, nothing tracked)
HELP_FOOT = True   # owner, round 4 (13 Dec 2026): one small help line (911, 988, the DV hotline) in every page's footer
RELATED_LINE = ('Two other books of mine sit next to this one: <a href="https://noblefathercreations.com/loop">The Loop</a>, on the apps and screens built to steer people, and <a href="https://noblefathercreations.com/scale">The Weighing</a>, for telling manipulation from an ordinary family disagreement.')
ABOUT_LABEL = "How to use this book"
PRELOAD = ["hanken-grotesk-400-700-normal"]
TERMS_SLUG, TERMS_NAME = "terms-and-who-coined-them", "Elder financial exploitation terms"
PARTS_HEADING = ("the-parts", "The twelve parts")
CONTENTS_DESC = ("Every chapter of The Slow Take, a free US guide for adult children worried about a parent's money, "
                 "by part.")
# Leave is first in every page's tab order and is a real link: with scripts on it blanks the page (as How to use this
# book says); with scripts off it opens the National Weather Service, a page nobody looks at twice.
LEAVE_HREF = "https://www.weather.gov/"
LEAVE_FIRST = True
SEARCH_NOSCRIPT = (f'Search needs JavaScript, which is off in this browser. Every chapter is listed on '
                   f'<a href="{BASE}/contents">the contents page</a>, by part, with the question it answers.')
ALL_UNIQUE_IDS = True
TELIFY_ALL = True         # design-stage audit, 12 Dec 2026: the one-page book's numbers were plain text (0 links)


def part_vars(part):
    """(theme colour, :root properties): the paper never changes; the part's ink sets --acc."""
    light, dark = ACC.get(part, ACC["start"])
    return LIGHT["bg"], (f":root{{--acc:{light}}}"
                         f"@media (prefers-color-scheme:dark){{:root{{--acc:{dark}}}}}")


def part_accent(pid):
    """Used inline in the contents list (style="--pa:..."): a variable, so the dark paper gets its own ink."""
    return f"var(--a-{pid})"


# Checked against the chapters' own wording (book.json remake.repeat_ok) at freeze (ST14).
CALLS = [("tel:911", "911", "If someone is in danger right now"),
         ("tel:18333728311", "1-833-372-8311", "National Elder Fraud Hotline, run for the US Justice Department (1-833-FRAUD-11)"),
         ("tel:18006771116", "1-800-677-1116", "Eldercare Locator: local services for older adults, including Adult Protective Services"),
         ("tel:988", "988", "Call or text the 988 Suicide & Crisis Lifeline if you or your parent are thinking about not being here")]


def callnow(slug):
    if slug != SAFETY:
        return ""
    return ('<ul class="callnow" aria-label="Call now">'
            + "".join(f'<li><a href="{h}"><b>{n}</b><span>{html.escape(w)}</span></a></li>' for h, n, w in CALLS) + "</ul>")


ROUTER = "where-are-you-right-now"
_OWN = "Are you the older adult reading this?"        # pulled out of the doors and spoken to directly
MIRROR = "am-i-the-one-benefiting"


def doors():
    """The router chapter's own questions ("Is money moving right now?" ...), each a link to its section."""
    out = []
    for head in re.findall(r"^## (.+)$", META_BODY.get(ROUTER, ""), re.M):
        h = head.strip()
        if h.lower() in ("the two-minute version", "the book on one card", "sources") or h == _OWN:
            continue
        out.append(f'<li><a href="{BASE}/{ROUTER}#{S.slugify(h, 60)}">{html.escape(smart(h))}</a></li>')
    return "".join(out)


def index_html():
    body_parts = [p["id"] for p in PLAN["parts"] if p["id"] not in ("start", "back", "tools")]
    n_start = len(PARTS["start"]["chapters"])
    n_body = sum(len(PARTS[p]["chapters"]) for p in body_parts)
    n_back = len(PARTS["back"]["chapters"]) if "back" in PARTS else 0
    total = n_start + n_body + n_back
    words = {2: "two", 3: "three", 4: "four", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen"}
    nparts = words.get(len(body_parts), str(len(body_parts)))
    graph = [dict(S.book_node(BOOK, [CH[s] for s in ORDER]), **{"mainEntityOfPage": URL}),
             {"@type": "WebPage", "@id": URL, "url": URL, "name": "The Slow Take: A Free Book on Elder Financial Exploitation, for the Adult Child (US)",
              "description": BOOK["description"], "inLanguage": "en", "about": {"@id": URL + "#book"},
              "dateModified": S.TODAY, "isAccessibleForFree": True, "license": S.LICENSE_URL}, S.PERSON, S.ORG]
    start_list = "".join(f'<li><a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a></li>' for s in PARTS["start"]["chapters"])
    own = f'{BASE}/{ROUTER}#{S.slugify(_OWN, 60)}'
    safe = ('<p>If someone is in danger right now, call <a class="tel" href="tel:911">911</a>. '
            f'If a scammer is on the line or money is moving right now, go to <a href="{BASE}/{SAFETY}">If it’s happening right now</a>.</p>'
            '<p>The National Elder Fraud Hotline, run for the US Justice Department: call 1-833-FRAUD-11 '
            '(<a class="tel" href="tel:18333728311">1-833-372-8311</a>).</p>'
            '<p>The <b>Leave</b> button at the top clears this page, and so does pressing Escape twice. Nothing you read here is stored.</p>')
    body = ('<div class="sky"><div class="cover"><h1>The Slow Take</h1><p class="sub">Elder financial exploitation, for the adult child</p>'
            '<p class="q">What to look for, what to say and who to call when someone may be taking your parent’s money, '
            'without taking your parent’s choices away.</p>'
            '<p class="stance">Your parent keeps the right to decide, and to decide badly. This book holds both.</p></div>'
            '<span class="guil foot" aria-hidden="true"></span></div>\n<main id="text">'
            f'<div class="safe" role="note" aria-label="If it’s urgent">{safe}</div>'
            '<section class="sec" aria-labelledby="st-h"><h2 id="st-h">Where are you right now?</h2>'
            '<p class="lede">Pick the question closest to this week. Each one opens the few chapters that help most. '
            'Nothing to sign up for, nothing stored on this device.</p>'
            f'<ul class="where doors">{doors()}</ul>'
            f'<p class="lede also">Reading this about your own money? <a href="{own}">Start here, as the adult you are</a>. '
            f'Worried you might be the one benefiting? <a href="{BASE}/{MIRROR}">{html.escape(CH[MIRROR]["title"])}</a></p></section>'
            '<section class="sec" aria-labelledby="b-h"><h2 id="b-h">Start here</h2>'
            '<p class="lede">Four short pages before the rest: how the book works, and who it is written for.</p>'
            f'<ul class="where">{start_list}</ul></section>'
            '<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="sr" for="q">Search the book</label>'
            '<input id="q" type="search" placeholder="mom sent money to a stranger…" autocomplete="off" spellcheck="false"><button type="submit">Search</button></form></section>'
            '<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            f'<p class="lede">{total} chapters: {words.get(n_start, n_start)} to start, {n_body} in {nparts} parts, then '
            f'{words.get(n_back, n_back)} at the back of the book. Every chapter stands alone, with its sources.</p>'
            f'{contents_list()}</section>'
            '<section class="sec updates" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            f'<figure class="art"><img src="{BASE}/cover.webp" width="720" height="1073" loading="lazy" decoding="async" '
            'alt="The Slow Take by Shae Stovell, book cover"><figcaption>The cover of this edition.</figcaption></figure>'
            '<p class="lede"><b>v5.3 \u00b7 18 December 2026.</b> Removed all analytics. Nothing on this site counts visits any more, and no page loads anything from another company’s server.</p>'
            f'<p class="lede"><b>v5.2 · 15 December 2026.</b> Corrected who named institutional betrayal and when: the psychologist Jennifer Freyd introduced the term in 2008, then set it out with Carly Parnitzke Smith. Her co-author’s name was also misspelled; it is now right.</p>'
            f'<p class="lede"><b>v5.1 · 14 December 2026.</b> Every web address in the sources is now a link, and a new <a href="{BASE}/sources">Sources</a> page lists every source in the book with the chapters that use it. A new share picture for links.</p>'
            f'<p class="lede"><b>v5 · December 2026.</b> Rewritten for US readers and grown from 45 chapters to {total}, '
            'with every old address kept. Each chapter opens with a two-minute version and ends with one small step; legal '
            'lines name the federal law or the state they mean. A new look on the same typeface: larger text, a light page '
            'as well as the dark one, every phone number tap-to-call, and sheets that print on their own.</p>'
            '<p class="lede">v4 · 21 November 2026. Every chapter got its own page, with links to the matching patterns in the Pattern Decoder.</p>'
            '<p class="lede">v2 and v3 · September 2026. First published, with the cover art.</p></section></main>')
    return frame(title="The Slow Take: A Free Book on Elder Financial Exploitation (US)", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")


def share_card():
    """1200x630 share card on the book's own paper and ink, set in Hanken Grotesk (the OFL variable file in
    tools/fonts/hankengrotesk), with the brass thread. No red: red is the way out. No engraved band either (skills
    sweep, 12 Dec 2026): seen alone in a message thread, where bank-impersonation texts also land, a card edged in
    cheque engraving could pass for a bank notice; on the page the book's own chrome says what it is.
    Run by build_book.py slowtake --og."""
    from PIL import Image, ImageDraw, ImageFont
    n = len(PLAN["chapters"])                       # 75: four to start, 69 in the parts, two at the back (as the index says)
    W, H, SS = 1200, 630, 2                         # drawn at twice the size, then reduced, for smooth lines
    im = Image.new("RGB", (W * SS, H * SS), LIGHT["bg"])
    d = ImageDraw.Draw(im)
    ttf = str(ROOT / "tools/fonts/hankengrotesk/HankenGrotesk[wght].ttf")

    def face(px, wght):
        f = ImageFont.truetype(ttf, px * SS)
        f.set_variation_by_axes([wght])
        return f
    ink, ink2, brass, thread = LIGHT["fg"], LIGHT["fg2"], LIGHT["brass"], LIGHT["thread"]
    d.rectangle([0, 0, W * SS, 8 * SS], fill=ACC["start"][0])
    x0 = 96                                          # the thread, with its nodes, down the left
    d.rectangle([(x0 - 1) * SS, 56 * SS, (x0 + 1) * SS, (H - 62) * SS], fill=thread)
    for y, kind in ((116, "dot"), (238, "ring"), (420, "diamond")):
        cx, cy, r = x0 * SS, y * SS, 11 * SS
        if kind == "dot":
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=brass)
        elif kind == "ring":
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LIGHT["bg"], outline=ACC["start"][0], width=4 * SS)
        else:
            d.polygon([(cx, cy - r - 3 * SS), (cx + r + 3 * SS, cy), (cx, cy + r + 3 * SS), (cx - r - 3 * SS, cy)], fill=brass)
    tx = 148
    d.text((tx * SS, 98 * SS), f"Free to read. {n} chapters. US edition.", font=face(30, 600), fill=ink2)
    d.text(((tx - 6) * SS, 168 * SS), "The Slow Take", font=face(132, 700), fill=ink)
    d.text((tx * SS, 346 * SS), "Elder financial exploitation,", font=face(46, 500), fill=ink)
    d.text((tx * SS, 402 * SS), "for the adult child.", font=face(46, 500), fill=ink)
    fu = face(28, 600)
    d.text((tx * SS, 516 * SS), "Shae Stovell", font=fu, fill=ink2)
    url = "noblefathercreations.com/slowtake"
    d.text(((W - 88) * SS - d.textlength(url, font=fu), 516 * SS), url, font=fu, fill=ink2)
    im = im.resize((W, H), Image.LANCZOS)
    im.quantize(colors=128, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(OUT / "og.png", optimize=True)

SEARCH_PRIVATE = True     # 12 Dec design audit: the search box sends no words to a server (engine reads them after "#", then wipes them)
COUNT_ALL = True          # 12 Dec design audit: one counting rule everywhere (contents, index, share card): every chapter page in the plan
SEARCH_SEALED = True      # skills sweep, 12 Dec: the search page's box has no name (Enter with scripts off sends no words) and no spellcheck
HOUSE_VEIL = False        # skills sweep, 12 Dec: the house's page-change veil is hidden here, so its 190ms wait on every link goes too
