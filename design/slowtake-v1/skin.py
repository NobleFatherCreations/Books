"""The Slow Take's skin: everything about this book that is its own (look, cover, crisis lines).

Loaded by scripts/book/build_book.py, which runs this file with the engine's names already defined (BASE, URL, S, SH,
html, re, ico, mask, telify, CH, ORDER, PLAN, PARTS, META, META_BODY, ROMAN, frame, contents_list, tools_list, OUT).
Text never lives here: words are in content/slowtake-v2/ (the cover page, the call list and the notice are the
exceptions every skin carries).

Design: "The record" (docs/REMAKES-DECISION-LOG.md, ST7; BOOKS.md has held it since v1). The reader is an adult child,
frightened and tired, scanning on a phone for what to do next, and sometimes the parent reads too. That is
reference-manual reading, so:
  - One family, Hanken Grotesk (the v4 files, which were named "bookserif" but are Hanken Grotesk 400-700, roman and
    italic: checked from the font's own name table). The library's one sans-serif book. Weight carries the hierarchy:
    700 headings, 400 reading. v4's second face (Outfit, "bookdisplay") is dropped: one family reads calmer.
  - Large and loose for older eyes: 19px reading text (18px on small phones), 1.65 leading, a 38rem column, labels in
    sentence case at body-adjacent size (no tiny uppercase).
  - Warm cream paper, olive ink for links and labels, brass for the record's thread and the "try" step. The v4 dark
    palette when the device is dark.
  - The signature move is the title's: a slow accumulation. A continuous vertical thread runs down every chapter, from
    the short answer to "Next", and every heading and block hangs off it as an entry (a ring for a heading, a dot for a
    block, brass for the step to take, rust for a warning). The same thread runs down the contents, one dot a chapter.
  - Blocks are index cards in a manual: the two-minute version, the scene note, the decoder's three fields with Copy,
    the recall list that hides each answer behind a tap, the "try this" card, the warning, the door to another book, and
    the sheet, which is cut out along dashes and prints on a page of its own (the documentation log and the protections
    checklist are made to be printed and filled in by hand).
  - Fourteen part accents in olive, brass and warm earth (every one AA on both papers and on the card colour:
    design/slowtake-v1/check-contrast.py), used only for the title rule, labels, links and the thread's nodes.
  - Safety is one deep rust, used only for Leave, the call-now list and warnings: calm, findable, never alarm red.
Fonts: the v4 subsets, copied and renamed for what they are (library/_undeployed/slowtake-v5/f/hanken-grotesk-*).
"""

BOOK = {
    "slug": "slowtake", "title": "The Slow Take", "version": "v5",
    "published": "2026-09-01",
    "description": ("A free US guide for adult children worried about a parent's money: scams, exploitation by family "
                    "or caregivers, what to say, who to call, and how to protect them without taking over."),
    "genre": ["Self-help", "Aging and family", "Psychology"],
    "about": ["Elder financial exploitation", "Elder financial abuse", "Elder fraud", "Undue influence",
              "Romance scams", "Power of attorney", "Caregiver abuse", "Aging parents"],
    "keywords": ["elderly parent being scammed", "elder financial abuse", "elder financial exploitation",
                 "undue influence", "power of attorney abuse", "romance scam elderly", "free book"],
    "notice_short": ("This is general information, not legal advice. Laws differ by state. "
                     "If someone is in danger right now, call 911."),
}

# Paper and ink. Light is the v4 cream (#f2ecdf) a hair lighter; dark is the v4 night palette. "warm" is the one safety
# colour (rust), used for Leave, the call-now list and warnings. "thread" and "brass" are drawn lines and dots, never text.
LIGHT = {"bg": "#f3ede0", "panel": "#e9e1cf", "card": "#fbf7ec", "fg": "#241f16", "fg2": "#5c5342", "line": "#d6c9a8",
         "thread": "#c4ab70", "brass": "#957424", "brassink": "#6e5416", "warm": "#923220", "leave": "#923220"}
DARK = {"bg": "#171510", "panel": "#1f1c15", "card": "#25211a", "fg": "#e8e1cd", "fg2": "#a59b83", "line": "#3a3422",
        "thread": "#5f5130", "brass": "#cfa847", "brassink": "#d6b154", "warm": "#f0987c", "leave": "#b8462c"}
LEAVE_HOVER = "#7a2819"

# Part accents: [light-paper ink, dark-paper ink]. Hues 4-194 and 345 inside olive / brass / warm earth; each light ink
# >= 5:1 on cream, panel and card, each dark ink >= 5:1 on the three dark papers. Neighbouring parts sit >= 18 delta-E
# apart; the closest pair anywhere is about 10 (start and iii, both greens), so a part is never told by colour alone:
# its title is always beside it.
ACC = {
    "start": ("#526032", "#859c50"),    # olive: the frame
    "i": ("#5e4b16", "#c89f2f"),        # brass: why this happens
    "ii": ("#9a4329", "#d3775b"),       # rust: scams by strangers
    "iii": ("#3c5230", "#8cb179"),      # moss: family, friends and new romance
    "iv": ("#7e5525", "#c38339"),       # ochre: caregivers, professionals and care homes
    "v": ("#2d645b", "#49a293"),        # verdigris: the paper trail
    "vi": ("#834a58", "#ba8592"),       # mulberry: your parent's side
    "vii": ("#41654d", "#649c77"),      # sage: the hard conversations
    "viii": ("#645f19", "#9a9327"),     # mustard: protecting the money
    "ix": ("#8f3c36", "#cf8681"),       # brick: who to call
    "x": ("#3c606b", "#689baa"),        # pine: when someone else decides
    "xi": ("#5e574d", "#9d9588"),       # umber grey: the ledger (the mirror gets no colour of its own)
    "xii": ("#356932", "#52a24c"),      # fern: you, and after
    "back": ("#5f4435", "#c2a392"),     # walnut: the back of the book
}

SAFETY = "if-its-happening-right-now"
CRISIS = {SAFETY}                                                       # no byline or share line
HEAVY = {c["slug"] for c in PLAN["chapters"] if c.get("heavy")}
TEL_PAGES = ({SAFETY, "where-are-you-right-now", "how-to-use-this-book", "outside-the-us", "recovery-scams",
              "when-the-power-of-attorney-is-abused", "when-its-dementia-and-not-a-choice", "looking-after-yourself-in-this",
              "after-it-stops", "if-youre-the-one-being-investigated"}
             | HEAVY | set(PARTS["ix"]["chapters"]))
# Note for the engine (see the report): shell.telify's LONG_TEL only links 1-800 numbers, so the National Elder Fraud
# Hotline (1-833-...) is not made tap-to-call inside chapter text. The cover page and the safety page link it by hand.

FONTS = (f"@font-face{{font-family:'HankenGrotesk';font-weight:400 700;font-style:normal;font-display:swap;src:url({BASE}/f/hanken-grotesk-400-700-normal.woff2) format('woff2')}}"
         f"@font-face{{font-family:'HankenGrotesk';font-weight:400 700;font-style:italic;font-display:swap;src:url({BASE}/f/hanken-grotesk-400-700-italic.woff2) format('woff2')}}")


def _vars(p):
    return ";".join(f"--{k}:{v}" for k, v in p.items())


_ACC_VARS = (":root{" + ";".join(f"--a-{k}:{v[0]}" for k, v in ACC.items()) + "}"
             "@media (prefers-color-scheme:dark){:root{" + ";".join(f"--a-{k}:{v[1]}" for k, v in ACC.items()) + "}}")

# Plain braces below; the computed values are dropped in by name at the end.
# The thread: --tx is the thread's centre measured from the column's left edge, --gut the indent of everything on it.
CSS = """
:root{color-scheme:light dark;%LIGHT%;--acc:#526032;--col:38rem;--gut:36px;--tx:11px;
--body:'HankenGrotesk','Hanken Grotesk',system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;--disp:var(--body);--sans:var(--body);
--ease-out:cubic-bezier(.23,1,.32,1);--night:var(--bg);--r:10px}
@media (prefers-color-scheme:dark){:root{%DARK%}}
%ACC_VARS%
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.1875rem/1.65 var(--body);letter-spacing:-.003em;overflow-x:hidden;
-webkit-font-smoothing:antialiased}
a{color:var(--acc);text-underline-offset:.2em;text-decoration-thickness:1px}a:hover{text-decoration-thickness:2px}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px;border-radius:4px}
.skip{position:absolute;left:-999px;top:0;background:var(--bg);color:var(--fg);padding:12px 16px;z-index:10000}.skip:focus{left:8px;top:8px}
b,strong{font-weight:700}em{font-style:italic}
/* the bar: the title, Search and Help as plain buttons, Leave in rust. A panel strip, one hairline */
.bar{position:sticky;top:0;z-index:9000;display:flex;align-items:center;gap:8px;padding:8px 76px 8px 12px;min-height:64px;
padding-top:calc(8px + env(safe-area-inset-top,0px));background:var(--panel);border-bottom:1px solid var(--line)}
.bar .home{font:700 1.125rem/1 var(--body);letter-spacing:-.01em;color:var(--fg);text-decoration:none;margin-right:auto;padding:12px 4px;white-space:nowrap}
.bar a.b,.bar button{display:inline-flex;align-items:center;justify-content:center;min-height:48px;min-width:48px;padding:0 14px;border-radius:var(--r);
border:1px solid var(--line);background:var(--card);color:var(--fg);font:600 1rem/1 var(--body);text-decoration:none;cursor:pointer}
.bar a.b:hover{border-color:var(--fg2)}
.bar .leave,.rail .leave,.dock .leave{background:var(--leave)!important;border:1px solid var(--leave)!important;color:#fff!important}
.bar .leave{min-width:88px}.bar .leave:hover,.rail .leave:hover,.dock .leave:hover{background:%LEAVE_HOVER%!important}
.nf-seal{top:10px!important;bottom:auto!important;right:10px!important;width:46px!important;height:46px!important;font-size:15px!important}
/* the title: a panel band the width of the screen, the part's accent as a rule on top, the reader's question under it */
.sky{padding:32px 16px 0;background:var(--panel);border-top:4px solid var(--acc);border-bottom:1px solid var(--line)}
.sky .in,.wrap{max-width:var(--col);margin:0 auto;position:relative}
.sky .in{padding-bottom:28px}
.loc{font-size:1rem;line-height:1.45;font-weight:600;color:var(--fg2);margin:0 0 12px}
.loc a{color:var(--acc);text-decoration:none;display:inline-block;padding:12px 0;margin:-12px 0}.loc a:hover{text-decoration:underline}
h1{font:700 clamp(2.125rem,1.6rem + 2.4vw,3rem)/1.1 var(--body);letter-spacing:-.022em;margin:0 0 16px;color:var(--fg);text-wrap:balance}
.q{color:var(--fg2);margin:0;font-size:1.25rem;line-height:1.5}
main{padding:0 16px 72px}
/* ------------------------------------------------ the thread: one line down the chapter, every entry hung off it */
main:has(>article){position:relative}
main:has(>article)::before{content:"";position:absolute;top:0;bottom:72px;width:2px;background:var(--thread);
left:calc(max(16px,(100% - var(--col)) / 2) + var(--tx) - 1px)}
main>.callnow,main>.short,main>.notice,main>article,main>details.sources,main>.next,main>.end{padding-left:var(--gut)}
/* the short answer opens the record: a filled brass node, a card */
.short{max-width:var(--col);margin:0 auto;position:relative}main>.short{padding-top:32px;padding-bottom:16px}
main>.short::before{content:"";position:absolute;left:calc(var(--tx) - 8px);top:37px;width:16px;height:16px;border-radius:50%;background:var(--brass);box-shadow:0 0 0 4px var(--bg)}
.short .lab{font-size:1rem;font-weight:700;color:var(--acc);margin:0 0 8px}
.short p:last-child{margin:0;font-size:1.25rem;line-height:1.55;font-weight:500}
.notice{max-width:var(--col);margin:0 auto 24px;font-size:1rem;line-height:1.5;color:var(--fg2)}
article{max-width:var(--col);margin:0 auto}
article h2{font:700 1.5rem/1.25 var(--body);letter-spacing:-.012em;margin:2.2em 0 .5em;color:var(--fg);text-wrap:balance;scroll-margin-top:80px;position:relative}
main>article>h2::before{content:"";position:absolute;left:calc(var(--tx) - var(--gut) - 8px);top:calc(.625em - 8px);width:16px;height:16px;border-radius:50%;
border:3px solid var(--acc);background:var(--bg);box-sizing:border-box}
article h3{font:700 1.25rem/1.3 var(--body);margin:1.6em 0 .4em}
article p{margin:0 0 1.05em}
article ul,article ol{padding-left:1.3em;margin:0 0 1.2em}article li{margin:.45em 0}article li::marker{color:var(--acc)}
ul.checks{list-style:none;padding:0}ul.checks li{margin:0;border-bottom:1px solid var(--line)}
ul.checks input{width:24px;height:24px}
ul.checks input:checked{background:var(--acc) %ICO_CHECK_LIGHT% center/16px no-repeat!important}
@media (prefers-color-scheme:dark){ul.checks input:checked{background:var(--acc) %ICO_CHECK_DARK% center/16px no-repeat!important}}
blockquote{margin:1.6em 0;padding:0}
/* the pull line: no box, a short brass rule above, the line in weight */
blockquote.pull,article .blk-pull{font:600 1.3125rem/1.45 var(--body);letter-spacing:-.008em;color:var(--fg);padding:0}
blockquote.pull::before,article .blk-pull::before{content:"";display:block;width:48px;height:3px;background:var(--brass);margin:0 0 14px;border-radius:2px}
blockquote.pull p,article .blk-pull p{margin:0 0 .5em}blockquote.pull p:last-child,article .blk-pull p:last-child{margin:0}
/* words to say: a card, the speaker in the part's ink */
blockquote.say{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:16px 18px}
blockquote.say p{margin:.3em 0}blockquote.say strong{color:var(--acc);font-size:1rem}
.tbl{overflow-x:auto;margin:1.4em 0;border:1px solid var(--line);border-radius:var(--r);background:var(--card)}
table{border-collapse:collapse;width:100%;font-size:1.0625rem;line-height:1.45}th,td{text-align:left;vertical-align:top;padding:12px 12px;border-bottom:1px solid var(--line)}
tr:last-child td{border-bottom:0}th{font-weight:700;font-size:1rem;color:var(--fg2);background:var(--panel)}
details.sources{max-width:var(--col);margin:48px auto 0;font-size:1.0625rem}
details.sources summary{cursor:pointer;min-height:48px;display:flex;align-items:center;gap:12px;font-weight:700;color:var(--fg);list-style:none;
border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
details.sources summary::-webkit-details-marker{display:none}
details.sources summary::before,.otp summary::before{content:"";flex:none;width:9px;height:9px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;
transform:rotate(-45deg);transition:transform .2s var(--ease-out);margin:0 4px 0 2px}
details.sources[open] summary::before,.otp[open] summary::before{transform:rotate(45deg)}
details.sources ul{color:var(--fg2);padding-left:1.2em}details.sources li{margin:.5em 0;overflow-wrap:anywhere}
/* the record closes on "Next": a square node, rows like a manual's index */
.next{max-width:var(--col);margin:48px auto 0;position:relative}
main>.next::before{content:"";position:absolute;left:calc(var(--tx) - 8px);top:2px;width:16px;height:16px;background:var(--brass);border-radius:3px;box-shadow:0 0 0 4px var(--bg)}
.next h2{font:700 1.0625rem/1.3 var(--body);color:var(--fg);margin:0 0 8px}
.next ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.next a{display:block;padding:16px 0;text-decoration:none;color:var(--fg);border-bottom:1px solid var(--line);font-weight:700;line-height:1.35;font-size:1.125rem}
.next a small{display:block;font-size:.95rem;font-weight:600;color:var(--acc);margin-bottom:2px}
.next a:hover{color:var(--acc)}
.end{max-width:var(--col)!important}
.byline{max-width:var(--col);margin:32px auto 8px;font-size:1rem;color:var(--fg2)}
footer{border-top:1px solid var(--line);padding:32px 16px 96px;font-size:1rem;line-height:1.55;color:var(--fg2);background:var(--panel)}
footer .wrap p{margin:0 0 12px}footer nav{display:flex;flex-wrap:wrap;gap:0 24px}footer nav a{display:inline-flex;min-height:48px;align-items:center}
@media (max-width:420px){body{font-size:1.125rem}:root{--gut:28px;--tx:9px}article h2{font-size:1.375rem}
.bar{padding-right:64px;gap:6px}.bar .home{font-size:1rem;line-height:1.1;white-space:normal;min-width:0;padding:8px 2px}.bar a.b{padding:0 10px}.bar .leave{min-width:72px}}
@media (max-width:359px){.bar a.b[href$="/search"]{display:none}}       /* the smallest phones: Search is still in the footer and on the cover page */
a,.bar a.b,.bar button,.where a,.next a,.find button,.dv-copy,ul.sort summary{transition:color .2s ease,background-color .2s ease,border-color .2s ease}
/* the call-now list on the safety page: big rust numbers on cards, one tap each */
.callnow{list-style:none;max-width:var(--col);margin:32px auto 8px;display:grid;grid-template-columns:1fr;gap:12px}
@media (min-width:600px){.callnow{grid-template-columns:1fr 1fr}}
.callnow a{display:flex;flex-direction:column;justify-content:center;gap:4px;min-height:84px;padding:14px 18px;border:2px solid var(--warm);
border-radius:var(--r);background:var(--card);color:var(--fg);text-decoration:none;font-size:1rem;line-height:1.35}
.callnow b{font:700 1.625rem/1.1 var(--body);letter-spacing:-.01em;color:var(--warm)}
.callnow a:hover{background:var(--panel)}
body:has(.callnow){--acc:var(--warm)}
body:has(.callnow) .sky{border-top-color:var(--warm)}
a.tel{white-space:nowrap;font-weight:700;display:inline-block;padding:8px 2px;margin:-8px 0}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
""" + SH.SHELL_CSS + """
/* shell chrome on this book's paper (the shell's defaults assume a dark page) */
.by{color:var(--fg2)!important;font-size:1rem;margin:16px 0 0}.by a{color:var(--fg)!important}
.sky:has(.hrow){padding-bottom:0}
.mode{background:var(--card)!important;border:1px solid var(--line)!important}
.mode button,.disc{color:var(--fg)!important;font-weight:600}
.mode button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.disc{background:var(--card)!important;border:1px solid var(--line)!important}
.disc[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.otp{background:var(--card)!important;border:1px solid var(--line)!important;border-radius:var(--r)!important}
.otp summary{color:var(--fg)!important}.otp a{color:var(--fg2)!important;border-top-color:var(--line)!important}.otp a:hover{color:var(--fg)!important}
.otp summary::before{content:""!important}.otp[open] summary::before{transform:rotate(45deg)!important}
.prog{height:4px!important}.prog i{background:var(--brass)!important}
.share button{color:var(--acc)}
.rail{background:var(--card)!important;border:1px solid var(--line)!important;border-radius:var(--r)!important}
.rail .r-t{font:700 1.125rem/1.25 var(--body)!important;color:var(--fg)!important}
.rail ol a{color:var(--fg2)!important}.rail ol a:hover{color:var(--fg)!important}.rail .r-loc a{color:var(--acc)!important}
.rail .leave{box-shadow:0 -12px 12px var(--card)!important;border-radius:var(--r)!important}
@media (min-width:1100px){.rail{right:calc(50% + var(--col) / 2 + 32px)!important;width:min(256px,calc(50vw - var(--col) / 2 - 48px))!important}}
.dock{background:var(--panel)!important;border-top:1px solid var(--line)!important}
.dock a,.dock button:not(.leave){background:var(--card)!important;color:var(--fg)!important;border:1px solid var(--line)!important;border-radius:var(--r)!important}
.dock button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important;border-color:var(--fg)!important}
.dock .leave{border-radius:var(--r)!important}
footer .disc{color:var(--fg)!important}
/* contents and the one-page book: the engine writes a white heading inline for a dark page */
.wrap h2[style],section>h2[style]{font:700 1.5rem/1.25 var(--body)!important;color:var(--fg)!important;letter-spacing:-.012em}
/* ---------------------------------------------------------------- blocks: index cards hung off the thread */
article .blk{margin:2.25rem 0;position:relative}
article .blk h2{font:700 1.25rem/1.3 var(--body);color:var(--fg);margin:0 0 .5em;scroll-margin-top:80px}
article .blk>:last-child{margin-bottom:0}
main>article>.blk::after{content:"";position:absolute;left:calc(var(--tx) - var(--gut) - 6px);top:22px;width:12px;height:12px;border-radius:50%;background:var(--acc);
box-shadow:0 0 0 4px var(--bg)}
main>article>.blk-pull::after{display:none}
.blk-scene::before,.blk-sort::before,.blk-try::before,.blk-sheet::before,.blk-decoder::before,.blk-warn::before,.blk-bridge::before{display:block;font:700 1rem/1.35 var(--body);margin:0 0 10px}
.card,article .blk-summary,article .blk-scene,article .blk-decoder,article .blk-sort,article .blk-try,article .blk-warn,article .blk-sheet{
background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:16px 18px 18px}
/* the two-minute version: the first card, the part's ink along its top. Its own heading is the label */
article .blk-summary{border-top:4px solid var(--acc);margin-top:8px}
main>article>.blk-summary::after{top:26px}
article .blk-summary h2{font-size:1rem;color:var(--acc);margin:0 0 6px}
article .blk-summary ul{margin:0;padding-left:1.2em}article .blk-summary li{margin:.5em 0}
article .blk-summary li:last-child{font-weight:700}
/* the scene: a ruled note; its first line ("A made-up family. Close enough to help.") is the label */
article .blk-scene{background:var(--panel)}
article .blk-scene>p:first-child{font-size:1rem;font-weight:700;color:var(--acc);margin:0 0 10px}
article .blk-scene>p:first-child em{font-style:normal}
/* the decoder: three fields; the reply carries the weight, Copy beside its label */
.blk-decoder::before{content:"What was said, decoded";color:var(--acc)}
.dv-p{display:flex;flex-direction:column}
article .dv{margin:0;max-width:none;padding:12px 0;border-top:1px solid var(--line)}
.dv-l,.dv-t{display:block}
.dv-l{font-size:.95rem;font-weight:700;color:var(--fg2);margin:0 0 4px}
.dv-say .dv-t{font-style:italic}
article .dv-reply{background:var(--bg);border:1px solid var(--line);border-left:4px solid var(--acc);border-radius:8px;padding:12px 14px;margin-top:8px}
.dv-reply .dv-l{color:var(--acc)}.dv-reply .dv-t{font-weight:500}
.dv-h{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 4px}.dv-h .dv-l{margin:0}
.dv-copy{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;min-width:48px;cursor:pointer;font:700 1rem/1 var(--body);
flex:none;padding:0 16px;border-radius:var(--r);border:2px solid var(--acc);background:transparent;color:var(--acc)}
.dv-copy::before{content:"";width:18px;height:18px;background:currentColor;%MASK_COPY%}
.dv-copy:hover{background:var(--acc);color:var(--bg)}
/* recall: each question a row with its number; the answer stays behind a tap */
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
/* try this: one small step, on a brass-edged card */
article .blk-try{border:2px solid var(--brass)}
main>article>.blk-try::after{background:var(--brass);width:16px;height:16px;left:calc(var(--tx) - var(--gut) - 8px);top:20px;border-radius:3px;transform:rotate(45deg)}
.blk-try::before{content:"Try this: " attr(data-arg);color:var(--brassink)}
.blk-try:not([data-arg])::before{content:"Try this"}
/* warn: rust edge, said plainly */
article .blk-warn{border-left:6px solid var(--warm)}
main>article>.blk-warn::after{background:var(--warm)}
.blk-warn::before{content:attr(data-arg);color:var(--warm)}
.blk-warn:not([data-arg])::before{content:"Before you act"}
/* bridge: a door to another book in the library, a quiet row with an arrow */
article .blk-bridge{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:14px 0 14px 34px}
.blk-bridge::before{content:"";position:absolute;left:0;top:18px;width:22px;height:22px;margin:0;background:var(--acc);%MASK_ARROW%}
main>article>.blk-bridge::after{width:10px;height:10px;left:calc(var(--tx) - var(--gut) - 5px);top:24px;background:var(--bg);border:2px solid var(--acc);box-sizing:border-box}
article .blk-bridge a{font-weight:700}
/* sheet: cut out along the dashes; prints on a page of its own */
article .blk-sheet{border:2px dashed var(--fg2);background:var(--card)}
article .blk-sheet{--sheet-ico:%ICO_PRINT%}
.blk-sheet::before{content:"To print and fill in by hand";color:var(--fg2);padding-left:32px;min-height:22px;background:var(--sheet-ico) left center/22px no-repeat}
@media (prefers-color-scheme:dark){article .blk-sheet{--sheet-ico:%ICO_PRINT_DARK%}}
article .blk-sheet h2{font-size:1.25rem;margin:1em 0 .3em}article .blk-sheet h2:first-of-type{margin-top:.2em}
article .blk-sheet li{line-height:1.9}
article .blk-sheet .tbl{background:var(--bg)}
/* Just the steps: the short answer, the two-minute version, the steps, the decoder, warnings, sheets, lists, tables, safety links */
.steps article>:not(.blk-summary):not(.blk-try):not(.blk-decoder):not(.blk-warn):not(.blk-sheet):not(ul):not(ol):not(.tbl):not(h2:has(+ul,+ol,+.tbl)):not(p:has(a.tel,a[href$="/if-its-happening-right-now"])),
.steps details.sources{display:none}
.steps article::before{content:"Just the steps: the short version, the lists and the one thing to do. Tap Full read for the rest.";display:block;
margin:24px 0 0;padding:12px 16px;border-radius:var(--r);background:var(--panel);color:var(--fg);font-size:1rem;font-weight:600}
@media print{@page{margin:16mm}html{background:#fff;color-scheme:light}body{background:#fff;color:#000;font-size:12pt;line-height:1.5}
:root,body{--fg:#000!important;--fg2:#333!important;--line:#999!important;--acc:#000!important;--warm:#000!important;--brass:#000!important;--brassink:#000!important;--bg:#fff!important;--card:#fff!important;--panel:#fff!important;--thread:#fff!important}
.bar,.nf-seal,#nf-chrome,.next,footer nav,.skip,.prog,.rail,.dock,.tools,.otp,.share,.dv-copy,footer .disc,.hrow,.end{display:none!important}
.sky{padding:0;border:0;background:#fff}.sky .in{border-bottom:2px solid #000;padding-bottom:12px}a{color:#000}article a[href^="http"]::after{content:" (" attr(href) ")";font-size:.85em}
main:has(>article)::before,main>article>h2::before,main>article>.blk::after,main>.short::before,main>.next::before{display:none!important}
main>.callnow,main>.short,main>.notice,main>article,main>details.sources{padding-left:0!important}main{padding:0}
article .blk-sheet{border:1.5px dashed #000;break-before:page;break-after:page}article .blk{break-inside:avoid}
article .blk-sheet::before{content:"Cut along the dashes. Fill in by hand.";background:none;padding-left:0}
article .blk-sheet td{height:2.4em}
ul.checks input{-webkit-print-color-adjust:exact;print-color-adjust:exact;border:1.5px solid #000!important;background:#fff!important}
ul.sort details>*{display:block!important}ul.sort summary::after{display:none}
.callnow a{border-color:#000}h1,h2,h3{break-after:avoid}}
"""

COVER_CSS = """
.sky:has(.cover){border-top-color:var(--brass);padding-top:40px}
.cover{display:grid;grid-template-columns:1fr;gap:24px;align-items:end;max-width:var(--col);margin:0 auto;padding:0 0 32px}
@media (min-width:600px){.cover{grid-template-columns:168px 1fr}}
.cover img{width:144px;height:auto;border-radius:6px;display:block;box-shadow:0 10px 28px rgba(36,31,22,.22),0 1px 3px rgba(36,31,22,.2)}
@media (min-width:600px){.cover img{width:168px}}
.cover h1{margin:0 0 6px}
.cover .sub{font-size:1.25rem;font-weight:600;color:var(--fg);margin:0 0 16px}
.cover .q{margin:0 0 8px}
.cover .stance{font-size:1rem;color:var(--fg2);margin:0}
.safe{max-width:var(--col);margin:32px auto 48px;background:var(--card);border:1px solid var(--line);border-left:6px solid var(--warm);border-radius:var(--r);
padding:16px 18px;font-size:1.0625rem;line-height:1.6}
.safe p{margin:0 0 10px}.safe p:last-child{margin:0;color:var(--fg2);font-size:1rem}
.safe a{color:var(--warm);font-weight:700}
.sec{max-width:var(--col);margin:0 auto 56px}
.sec>h2{font:700 1.625rem/1.2 var(--body);letter-spacing:-.015em;color:var(--fg);margin:0 0 8px}
.sec>p.lede,.lede{color:var(--fg2);margin:0 0 16px}
.where{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.where a{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:56px;padding:14px 0;border-bottom:1px solid var(--line);color:var(--fg);
text-decoration:none;font-weight:700;line-height:1.3;font-size:1.125rem}
.where a::after{content:"";flex:none;width:20px;height:20px;background:var(--acc);%MASK_ARROW%}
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
#part-back>h3>small{display:none}                   /* the back of the book is not a numbered part */
.results{list-style:none;padding:0;margin:20px 0 0}.results li{border-top:1px solid var(--line)}.results a{display:block;padding:14px 0;text-decoration:none;color:var(--fg);font-weight:700}
.results a span{display:block;color:var(--fg2);font-size:1rem;font-weight:400}
.updates p{margin:0 0 12px}
@media print{.path::before,.path h3::before,.path ol li::before{display:none}.path>li{padding-left:0}.cover img{box-shadow:none}.safe{border-color:#000}}
"""

CSS = (CSS + COVER_CSS).replace("%LIGHT%", _vars(LIGHT)).replace("%DARK%", _vars(DARK)).replace("%ACC_VARS%", _ACC_VARS) \
    .replace("%LEAVE_HOVER%", LEAVE_HOVER) \
    .replace("%ICO_CHECK_LIGHT%", ico("check", "#ffffff")).replace("%ICO_CHECK_DARK%", ico("check", DARK["bg"])) \
    .replace("%ICO_PRINT%", ico("printer", LIGHT["fg2"])).replace("%ICO_PRINT_DARK%", ico("printer", DARK["fg2"])) \
    .replace("%MASK_COPY%", mask("copy")).replace("%MASK_ARROW%", mask("arrow"))


# ---------------------------------------------------------------- hooks the engine calls (scripts/book/build_book.py)
OG_ALT = "The Slow Take by Shae Stovell, a free book for adult children worried about a parent's money"
HELP_SLUG = SAFETY
ABOUT_SLUG = "how-to-use-this-book"
ABOUT_LABEL = "How to use this book"
PRELOAD = ["hanken-grotesk-400-700-normal"]
TERMS_SLUG, TERMS_NAME = "terms-and-who-coined-them", "Elder financial exploitation terms"
PARTS_HEADING = ("the-parts", "The twelve parts")
CONTENTS_DESC = ("Every chapter of The Slow Take, a free US guide for adult children worried about a parent's money, "
                 "by part.")


def part_vars(part):
    """(theme colour, :root properties): the paper never changes; the part's ink sets --acc."""
    light, dark = ACC.get(part, ACC["start"])
    return LIGHT["bg"], (f":root{{--acc:{light}}}"
                         f"@media (prefers-color-scheme:dark){{:root{{--acc:{dark}}}}}")


def part_accent(pid):
    """Used inline in the contents list (style="--pa:..."): a variable, so the dark paper gets its own ink."""
    return f"var(--a-{pid})"


# Verify before freeze: every number and every service name below is to be checked on the official site
# (justice.gov/stopelderfraud, eldercare.acl.gov, 988lifeline.org) and must match the wording in the chapters
# (book.json remake.repeat_ok) and in the other library books for 911 and 988.
CALLS = [("tel:911", "911", "If someone is in danger right now"),
         ("tel:18333728311", "1-833-372-8311", "National Elder Fraud Hotline, run for the US Justice Department (1-833-FRAUD-11)"),
         ("tel:18006771116", "1-800-677-1116", "Eldercare Locator: local services for older adults, including Adult Protective Services"),
         ("tel:988", "988", "Call or text the 988 Suicide & Crisis Lifeline if you or your parent are thinking about not being here")]


def callnow(slug):
    if slug != SAFETY:
        return ""
    return ('<ul class="callnow" aria-label="Call now">'
            + "".join(f'<li><a href="{h}"><b>{n}</b><span>{html.escape(w)}</span></a></li>' for h, n, w in CALLS) + "</ul>")


def index_html():
    body_parts = [p["id"] for p in PLAN["parts"] if p["id"] not in ("start", "back", "tools")]
    words = {10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 9: "nine"}
    nparts = words.get(len(body_parts), str(len(body_parts)))
    graph = [dict(S.book_node(BOOK, [CH[s] for s in ORDER]), **{"mainEntityOfPage": URL}),
             {"@type": "WebPage", "@id": URL, "url": URL, "name": "The Slow Take: A Free Book on Elder Financial Exploitation, for the Adult Child (US)",
              "description": BOOK["description"], "inLanguage": "en", "about": {"@id": URL + "#book"},
              "dateModified": S.TODAY, "isAccessibleForFree": True, "license": S.LICENSE_URL}, S.PERSON, S.ORG]
    start_list = "".join(f'<li><a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a></li>' for s in PARTS["start"]["chapters"])
    # verify before freeze (same wording as book.json remake.repeat_ok)
    safe = ('<p>If someone is in danger right now, call <a class="tel" href="tel:911">911</a>. '
            f'If a scammer is on the line or money is moving right now, go to <a href="{BASE}/{SAFETY}">If it’s happening right now</a>.</p>'
            '<p>The National Elder Fraud Hotline, run for the US Justice Department: call 1-833-FRAUD-11 '
            '(<a class="tel" href="tel:18333728311">1-833-372-8311</a>).</p>'
            '<p>The <b>Leave</b> button at the top clears this page, and so does pressing Escape twice. Nothing you read here is stored.</p>')
    body = (f'<div class="sky"><div class="cover">'
            f'<img src="{BASE}/cover.webp" width="720" height="1073" alt="The Slow Take by Shae Stovell, book cover" fetchpriority="high">'
            '<div><h1>The Slow Take</h1><p class="sub">Elder financial exploitation, for the adult child</p>'
            '<p class="q">What to look for, what to say and who to call when someone may be taking your parent’s money, '
            'without taking your parent’s choices away.</p>'
            '<p class="stance">Your parent keeps the right to decide, and to decide badly. This book holds both.</p></div></div></div>\n<main id="text">'
            f'<div class="safe" role="note" aria-label="If it’s urgent">{safe}</div>'
            f'<section class="sec" aria-labelledby="st-h"><h2 id="st-h">Start here</h2>'
            '<p class="lede">Nothing to sign up for, nothing stored on this device. Pick the page that fits where you are.</p>'
            f'<ul class="where">{start_list}</ul></section>'
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="skip" for="q">Search the book</label>'
            '<input id="q" name="q" type="search" placeholder="mom sent money to a stranger" autocomplete="off"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            f'<p class="lede">{nparts.capitalize()} parts, then the back of the book. Every chapter stands alone, with its sources.</p>'
            f'{contents_list()}</section>'
            '<section class="sec updates" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            '<p class="lede"><b>v5 · December 2026.</b> The remake. The book is being rebuilt for readers in the US and reorganized '
            'into twelve parts, growing from 45 chapters to 75, with every old address kept. Rebuilt chapters open with a '
            'two-minute version and end with one small step; legal lines name the federal law or the state they mean. '
            'New look on the same typeface: larger text, a light page as well as the dark one, and printable sheets.</p>'
            '<p class="lede">v4 · 21 November 2026. Every chapter got its own page, with links to the matching patterns in the Pattern Decoder.</p>'
            '<p class="lede">v2 and v3 · September 2026. First published, with the cover art.</p></section></main>')
    return frame(title="The Slow Take: A Free Book on Elder Financial Exploitation (US)", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")
