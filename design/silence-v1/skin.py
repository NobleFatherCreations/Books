"""The Silence's skin: everything about this book that is its own (look, cover, crisis lines).

Loaded by scripts/book/build_book.py, which runs this file with the engine's names already defined (BASE, URL, S, SH,
html, re, ico, mask, telify, CH, ORDER, PLAN, PARTS, META, META_BODY, ROMAN, frame, contents_list, tools_list, OUT).
Text never lives here: words are in content/silence-v2/.

Design: "Subtraction" (docs/REMAKES-DECISION-LOG.md, SI7; BOOKS.md has held it since v1). The only book in the library
whose design argument is taking things away. The reader is a man who expects to be disbelieved and is often reading in
secret, so the page does nothing that performs: no band, no cards, no italic hero, no icons that don't carry meaning.
  - One family, Source Serif 4 (the v4 files, BookSerif), for reading, headings and controls. Weight and size carry the
    hierarchy; no second display face, no mono labels.
  - Cool blue-grey paper (the v4 slate palette), a light page by default and the v4 dark slate when the device is dark.
  - A tighter measure than the rest of the library (34rem column, about 60-65 characters).
  - Rules instead of boxes. Every block is told apart by a line and a short label: the two-minute version sits between
    two rules, the scene hangs off a thin left rule under its own label ("Not a real person. A real pattern."), the
    decoder is three ruled fields with a Copy button, the recall questions are a plain ruled list that hides each answer
    behind a tap, the try block opens on a heavier rule, a sheet is cut out along a dashed line and prints on its own page.
  - Twelve part accents, all inside the blue-grey family, used only for links, labels and the rule under the title, so
    the parts can be told apart without colour shouting (every one AA on both papers: design/silence-v1/check-contrast.py).
  - One warm note, and it means safety: the Leave button, the call-now list and the links on the safety page.
Fonts are the subsets already shipped in v4 (library/silence/f/, no new font files).
"""

BOOK = {
    "slug": "silence", "title": "The Silence", "version": "v5",
    "published": "2026-09-01",
    "description": ("A free US guide for men in coercive relationships: what abuse by a partner looks like, why it's so "
                    "hard to say, what help exists, the law, and what to do next."),
    "genre": ["Self-help", "Psychology", "Men's issues"],
    "about": ["Male victims of domestic abuse", "Abused men", "Coercive control", "Emotional abuse",
              "Abusive relationships", "Men's mental health"],
    "keywords": ["abused men", "male domestic abuse victim", "emotionally abusive wife", "coercive control men",
                 "men in abusive relationships", "domestic violence against men", "free book"],
    "notice_short": ("This is general information, not legal advice. Laws differ by state. "
                     "If you're in danger right now, call 911."),
}

# The v4 slate palette, carried forward (library/silence/index.html), with dark fg2 lifted a step for AA on panels.
LIGHT = {"bg": "#edeef0", "panel": "#e3e5e8", "fg": "#1a1d21", "fg2": "#585f68", "line": "#cbcfd4",
         "warm": "#a3342b", "leave": "#a3342b"}
DARK = {"bg": "#14171a", "panel": "#1b1f23", "fg": "#dee1e4", "fg2": "#8c929a", "line": "#2e343a",
        "warm": "#e07a6e", "leave": "#a3342b"}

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

FONTS = (f"@font-face{{font-family:'BookSerif';font-weight:400 700;font-style:normal;font-display:swap;src:url({BASE}/f/bookserif-400-700-normal.woff2) format('woff2')}}"
         f"@font-face{{font-family:'BookSerif';font-weight:400 700;font-style:italic;font-display:swap;src:url({BASE}/f/bookserif-400-700-italic.woff2) format('woff2')}}")


def _vars(p):
    return ";".join(f"--{k}:{v}" for k, v in p.items())


_ACC_VARS = (":root{" + ";".join(f"--a-{k}:{v[0]}" for k, v in ACC.items()) + "}"
             "@media (prefers-color-scheme:dark){:root{" + ";".join(f"--a-{k}:{v[1]}" for k, v in ACC.items()) + "}}")

# Plain braces below; the few computed values are dropped in by name at the end.
CSS = """
:root{color-scheme:light dark;%LIGHT%;--acc:#4b5f76;--col:34rem;
--body:'BookSerif',Charter,'Bitstream Charter',Georgia,serif;--disp:var(--body);--sans:var(--body);
--ease-out:cubic-bezier(.23,1,.32,1);--night:var(--bg)}
@media (prefers-color-scheme:dark){:root{%DARK%}}
%ACC_VARS%
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:76px}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.125rem/1.7 var(--body);text-rendering:optimizeLegibility;overflow-x:hidden}
a{color:var(--acc);text-underline-offset:.18em;text-decoration-thickness:1px}a:hover{text-decoration-thickness:2px}
:focus-visible{outline:2px solid var(--acc);outline-offset:3px;border-radius:3px}
.skip{position:absolute;left:-999px;top:0;background:var(--bg);color:var(--fg);padding:12px 16px;z-index:10000}.skip:focus{left:8px;top:8px}
b,strong{font-weight:650}
/* the bar: the title, two plain buttons and Leave. Same paper as the page, one hairline under it */
.bar{position:sticky;top:0;z-index:9000;display:flex;align-items:center;gap:8px;padding:6px 76px 6px 12px;min-height:60px;
padding-top:calc(6px + env(safe-area-inset-top,0px));background:var(--bg);border-bottom:1px solid var(--line)}
.bar .home{font:600 1.125rem/1 var(--body);color:var(--fg);text-decoration:none;margin-right:auto;padding:12px 4px;white-space:nowrap}
.bar a.b,.bar button{display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:0 12px;border-radius:6px;
border:1px solid var(--line);background:transparent;color:var(--fg);font:600 .95rem/1 var(--body);text-decoration:none;cursor:pointer}
.bar a.b:hover{border-color:var(--fg2)}
.bar .leave,.rail .leave,.dock .leave{background:var(--leave)!important;border:1px solid var(--leave)!important;color:#fff!important}
.bar .leave{min-width:84px}.bar .leave:hover,.rail .leave:hover,.dock .leave:hover{background:#8e2c24!important}
.nf-seal{top:8px!important;bottom:auto!important;right:10px!important;width:46px!important;height:46px!important;font-size:15px!important}
/* the title: no band, no picture. A location line, the title, the reader's own question in roman, a rule in the part's ink */
.sky{padding:32px 16px 0}
.sky .in,.wrap{max-width:var(--col);margin:0 auto;position:relative}
.sky .in{padding-bottom:24px;border-bottom:2px solid var(--acc)}
.loc{font-size:.9rem;line-height:1.45;color:var(--fg2);margin:0 0 16px}
.loc a{color:var(--acc);text-decoration:none;display:inline-block;padding:12px 0;margin:-12px 0}.loc a:hover{text-decoration:underline}
h1{font:600 clamp(2rem,1.55rem + 2.2vw,2.75rem)/1.12 var(--body);letter-spacing:-.012em;margin:0 0 16px;color:var(--fg);text-wrap:balance}
.q{font-style:normal;color:var(--fg2);margin:0;font-size:1.2rem;line-height:1.5}
main{padding:0 16px 64px}
/* the short answer: between the title rule and a hairline, no box */
.short{max-width:var(--col);margin:24px auto 16px;padding:0 0 24px;border-bottom:1px solid var(--line)}
.short .lab{font-size:.9rem;font-weight:650;color:var(--acc);margin:0 0 8px}
.short p{margin:0;font-size:1.2rem;line-height:1.6}
.notice{max-width:var(--col);margin:0 auto 32px;font-size:.9rem;line-height:1.5;color:var(--fg2)}
article{max-width:var(--col);margin:0 auto}
article h2{font:600 1.5rem/1.25 var(--body);margin:2.4em 0 .6em;color:var(--fg);text-wrap:balance;scroll-margin-top:76px}
article h3{font:600 1.2rem/1.3 var(--body);margin:1.8em 0 .4em}
article p{margin:0 0 1.1em}
article ul,article ol{padding-left:1.3em;margin:0 0 1.2em}article li{margin:.4em 0}
ul.checks{list-style:none;padding:0}ul.checks li{margin:0;border-bottom:1px solid var(--line)}
ul.checks input:checked{background:var(--acc) %ICO_CHECK_LIGHT% center/16px no-repeat!important}
@media (prefers-color-scheme:dark){ul.checks input:checked{background:var(--acc) %ICO_CHECK_DARK% center/16px no-repeat!important}}
blockquote{margin:1.6em 0;padding:0}
blockquote.pull,article .blk-pull{border-left:2px solid var(--acc);padding:2px 0 2px 20px;font:500 1.25rem/1.5 var(--body);color:var(--fg)}
blockquote.pull p,article .blk-pull p{margin:0 0 .5em}blockquote.pull p:last-child,article .blk-pull p:last-child{margin:0}
blockquote.say{border-left:1px solid var(--fg);padding:2px 0 2px 20px}
blockquote.say p{margin:.3em 0}blockquote.say strong{color:var(--acc);font-size:.95rem}
.tbl{overflow-x:auto;margin:1.4em 0;border-top:1px solid var(--fg)}
table{border-collapse:collapse;width:100%;font-size:1rem;line-height:1.45}th,td{text-align:left;vertical-align:top;padding:10px 8px;border-bottom:1px solid var(--line)}
th{font-weight:650;font-size:.9rem;color:var(--fg2)}
details.sources{max-width:var(--col);margin:3em auto 0;border-top:1px solid var(--fg);padding-top:8px;font-size:1rem}
details.sources summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:650;color:var(--fg2);list-style:none}
details.sources summary::-webkit-details-marker{display:none}
details.sources summary::before{content:"\\25b8";display:inline-block;margin-right:10px;transition:transform .2s var(--ease-out)}details.sources[open] summary::before{transform:rotate(90deg)}
details.sources ul{color:var(--fg2);padding-left:1.2em}details.sources li{margin:.4em 0;overflow-wrap:anywhere}
.next{max-width:var(--col);margin:48px auto 0}
.next h2{font:650 .95rem/1.3 var(--body);color:var(--fg2);margin:0 0 8px}
.next ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.next a{display:block;padding:14px 0;text-decoration:none;color:var(--fg);border-bottom:1px solid var(--line);font-weight:600;line-height:1.35}
.next a small{display:block;font-size:.85rem;font-weight:600;color:var(--acc);margin-bottom:2px}
.next a:hover{color:var(--acc)}
.end{max-width:var(--col)!important}
.byline{max-width:var(--col);margin:32px auto 8px;font-size:.9rem;color:var(--fg2)}
footer{border-top:1px solid var(--line);padding:32px 16px 96px;font-size:.95rem;line-height:1.55;color:var(--fg2);background:var(--bg)}
footer .wrap p{margin:0 0 12px}footer nav{display:flex;flex-wrap:wrap;gap:0 20px}footer nav a{display:inline-flex;min-height:44px;align-items:center}
@media (max-width:420px){body{font-size:1.0625rem}.bar .home{font-size:1rem}.bar a.b{padding:0 9px}}
a,.bar a.b,.bar button,.where a,.next a,.find button,.dv-copy{transition:color .2s ease,background-color .2s ease,border-color .2s ease}
/* the call-now list on the safety page: the book's one warm note, large and calm */
.callnow{list-style:none;max-width:var(--col);margin:24px auto 8px;padding:0;display:grid;grid-template-columns:1fr;gap:8px}
@media (min-width:560px){.callnow{grid-template-columns:1fr 1fr}}
.callnow a{display:flex;flex-direction:column;justify-content:center;gap:2px;min-height:72px;padding:12px 16px;border:1px solid var(--warm);border-left-width:4px;
border-radius:6px;color:var(--fg);text-decoration:none;font-size:.95rem;line-height:1.3}
.callnow b{font:700 1.4rem/1.15 var(--body);color:var(--warm)}
.callnow a:hover{background:var(--panel)}
body:has(.callnow){--acc:var(--warm)}
a.tel{white-space:nowrap;font-weight:600;display:inline-block;padding:8px 2px;margin:-8px 0}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
""" + SH.SHELL_CSS + """
/* shell chrome on this book's paper (the shell's defaults assume a dark page) */
.by{color:var(--fg2)!important;font-size:.9rem;margin:16px 0 0}.by a{color:var(--fg)!important}
.sky:has(.hrow){padding-bottom:0}
.mode{background:transparent!important;border:1px solid var(--line)!important}
.mode button,.disc{color:var(--fg)!important;font-weight:600}
.mode button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.disc{background:transparent!important;border:1px solid var(--line)!important}
.disc[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important}
.otp{background:transparent!important;border:1px solid var(--line)!important;border-radius:8px!important}
.otp summary{color:var(--fg)!important}.otp a{color:var(--fg2)!important;border-top-color:var(--line)!important}.otp a:hover{color:var(--fg)!important}
.prog i{background:var(--acc)!important}
.share button{color:var(--acc)}
.rail{background:var(--bg)!important;border:1px solid var(--line)!important;border-radius:8px!important}
.rail .r-t{font:600 1.1rem/1.25 var(--body)!important;color:var(--fg)!important}
.rail ol a{color:var(--fg2)!important}.rail ol a:hover{color:var(--fg)!important}.rail .r-loc a{color:var(--acc)!important}
.rail .leave{box-shadow:0 -12px 12px var(--bg)!important;border-radius:6px!important}
@media (min-width:1100px){.rail{right:calc(50% + var(--col) / 2 + 32px)!important;width:min(240px,calc(50vw - var(--col) / 2 - 48px))!important}}
.dock{background:var(--bg)!important;border-top:1px solid var(--line)!important}
.dock a,.dock button:not(.leave){background:transparent!important;color:var(--fg)!important;border:1px solid var(--line)!important;border-radius:6px!important}
.dock button[aria-pressed=true]{background:var(--fg)!important;color:var(--bg)!important;border-color:var(--fg)!important}
.dock .leave{border-radius:6px!important}
footer .disc{color:var(--fg2)!important}
/* contents and the one-page book: the engine writes a white heading inline for a dark page */
.wrap h2[style],section>h2[style]{font:600 1.5rem/1.25 var(--body)!important;color:var(--fg)!important}
/* ---------------------------------------------------------------- blocks: told apart by a rule and a short label */
article .blk{margin:2.4rem 0;position:relative}
article .blk h2{font:600 1.25rem/1.3 var(--body);color:var(--fg);margin:0 0 .5em;scroll-margin-top:76px}
article .blk>:last-child{margin-bottom:0}
.blk-scene::before,.blk-sort::before,.blk-try::before,.blk-sheet::before,.blk-decoder::before,.blk-warn::before{display:block;font:650 .9rem/1.35 var(--body);margin:0 0 8px}
/* the two-minute version: between a full rule and a hairline. Its own heading is the label */
article .blk-summary{border-top:1px solid var(--fg);border-bottom:1px solid var(--line);padding:12px 0 16px;margin-top:0}
article .blk-summary h2{font-size:.9rem;color:var(--acc);margin:0 0 4px;font-weight:650}
article .blk-summary ul{margin:0;padding-left:1.1em}article .blk-summary li{margin:.5em 0}
article .blk-summary li:last-child{font-weight:600}
/* the scene: hangs off a thin rule; its first line ("Not a real person. A real pattern.") is the label */
article .blk-scene{border-left:1px solid var(--fg2);padding:2px 0 2px 20px}
article .blk-scene>p:first-child{font-size:.9rem;font-weight:650;color:var(--fg2);margin:0 0 10px}
article .blk-scene>p:first-child em{font-style:normal}
/* the decoder: three ruled fields; the reply is the one with weight, and Copy sits beside its label */
article .blk-decoder{border-top:1px solid var(--fg);padding-top:10px}
.blk-decoder::before{content:"Decoder";color:var(--acc)}
.dv-p{display:flex;flex-direction:column}
article .dv{margin:0;max-width:none;padding:12px 0;border-bottom:1px solid var(--line)}
.dv-l,.dv-t{display:block}
.dv-l{font-size:.85rem;font-weight:650;color:var(--fg2);margin:0 0 4px}
.dv-say .dv-t{font-style:italic}
article .dv-reply{border-left:2px solid var(--acc);border-bottom:0;padding-left:16px;margin-top:12px}.dv-reply .dv-l{color:var(--acc)}
.dv-h{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 4px}.dv-h .dv-l{margin:0}
.dv-copy{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;min-width:44px;cursor:pointer;font:600 .95rem/1 var(--body);
flex:none;padding:0 14px;border-radius:6px;border:1px solid var(--acc);background:transparent;color:var(--acc)}
.dv-copy::before{content:"";width:16px;height:16px;background:currentColor;%MASK_COPY%}
.dv-copy:hover{background:var(--acc);color:var(--bg)}
/* recall: a plain ruled list; each answer stays behind a tap */
article .blk-sort{border-top:1px solid var(--fg);padding-top:10px}
.blk-sort::before{content:"Try each one before you look";color:var(--fg2)}
ul.sort{list-style:none;margin:0;padding:0;counter-reset:q}
ul.sort li{counter-increment:q;border-bottom:1px solid var(--line);margin:0}
ul.sort summary{cursor:pointer;list-style:none;display:flex;gap:12px;align-items:flex-start;min-height:48px;padding:12px 0;font-weight:600}
ul.sort summary::-webkit-details-marker{display:none}
ul.sort summary::before{content:counter(q);font-variant-numeric:tabular-nums;color:var(--acc);flex:none;width:1.4em}
ul.sort summary::after{content:"Show";margin-left:auto;flex:none;font-size:.85rem;color:var(--fg2);padding-top:.15em}
ul.sort details[open] summary::after{content:"Hide"}
ul.sort details p{margin:0 0 14px calc(1.4em + 12px);padding:0 0 0 14px;border-left:2px solid var(--acc)}
/* try this: one small step, under a heavier rule */
article .blk-try{border-top:3px solid var(--acc);padding-top:12px}
.blk-try::before{content:"Try this: " attr(data-arg);color:var(--acc)}
.blk-try:not([data-arg])::before{content:"Try this"}
/* warn: said plainly, in ink, no alarm colour */
article .blk-warn{border-left:3px solid var(--fg);padding:2px 0 2px 18px}
.blk-warn::before{content:attr(data-arg);color:var(--fg)}
.blk-warn:not([data-arg])::before{content:"Be careful here"}
/* bridge: a door to another book in the library */
article .blk-bridge{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:14px 0 14px 32px}
.blk-bridge::before{content:"";position:absolute;left:0;top:18px;width:18px;height:18px;background:var(--fg2);%MASK_ARROW%}
article .blk-bridge a{font-weight:600}
/* sheet: cut out along the dashes; prints on a page of its own */
article .blk-sheet{border:1px dashed var(--fg2);border-radius:2px;padding:16px 18px 12px}
.blk-sheet::before{content:"To print";color:var(--fg2)}
article .blk-sheet h2{font-size:1.2rem;margin:1em 0 .3em}article .blk-sheet h2:first-of-type{margin-top:.2em}
article .blk-sheet li{line-height:2}
/* Just the steps: the short answer, the two-minute version, the plan, the decoder, warnings, sheets, lists, tables, safety links */
.steps article>:not(.blk-summary):not(.blk-try):not(.blk-decoder):not(.blk-warn):not(.blk-sheet):not(ul):not(ol):not(.tbl):not(h2:has(+ul,+ol,+.tbl)):not(p:has(a.tel,a[href$="/if-youre-not-safe-right-now"])),
.steps details.sources{display:none}
@media print{@page{margin:16mm}html{background:#fff;color-scheme:light}body{background:#fff;color:#000;font-size:11.5pt}
:root,body{--fg:#000!important;--fg2:#333!important;--line:#999!important;--acc:#000!important;--warm:#000!important;--bg:#fff!important}
.bar,.nf-seal,#nf-chrome,.next,footer nav,.skip,.prog,.rail,.dock,.tools,.otp,.share,.dv-copy,footer .disc,.hrow,.end{display:none!important}
.sky{padding:0}.sky .in{border-color:#000}a{color:#000}article a[href^="http"]::after{content:" (" attr(href) ")";font-size:.85em}
article .blk-sheet{border-color:#000;break-before:page;break-after:page}article .blk{break-inside:avoid}
ul.sort details>*{display:block!important}ul.sort summary::after{display:none}
.callnow a{border-color:#000}h1,h2,h3{break-after:avoid}}
"""

COVER_CSS = """
.cover{display:grid;grid-template-columns:1fr;gap:24px;align-items:end;max-width:var(--col);margin:0 auto;padding:0 0 24px;border-bottom:2px solid var(--acc)}
@media (min-width:600px){.cover{grid-template-columns:152px 1fr}}
.cover img{width:136px;height:auto;border-radius:2px;display:block}
@media (min-width:600px){.cover img{width:152px}}
.cover h1{margin:0 0 4px}
.cover .sub{font-size:1.2rem;color:var(--fg);margin:0 0 16px}
.cover .q{margin:0 0 8px}
.cover .stance{font-size:.95rem;color:var(--fg2);margin:0}
.safe{max-width:var(--col);margin:24px auto 40px;border-left:4px solid var(--warm);padding:2px 0 2px 16px;font-size:1.02rem;line-height:1.6}
.safe a{color:var(--warm);font-weight:600}
.sec{max-width:var(--col);margin:0 auto 48px}
.sec>h2{font:600 1.5rem/1.25 var(--body);color:var(--fg);margin:0 0 8px}
.sec>p.lede,.lede{color:var(--fg2);margin:0 0 16px}
.where{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.where a{display:flex;align-items:center;min-height:52px;padding:12px 0;border-bottom:1px solid var(--line);color:var(--fg);text-decoration:none;font-weight:600;line-height:1.3}
.where a:hover{color:var(--acc)}
form.find{display:flex;gap:8px}form.find input{flex:1;min-width:0;min-height:48px;padding:0 14px;border-radius:6px;border:1px solid var(--fg2);background:var(--bg);color:var(--fg);font:1.05rem var(--body)}
form.find button{min-height:48px;padding:0 18px;border-radius:6px;border:1px solid var(--fg);background:var(--fg);color:var(--bg);font:600 1rem var(--body);cursor:pointer}
.path{list-style:none;margin:0;padding:0}
.path>li{margin:0 0 40px}
.path h3{font:600 1.3rem/1.25 var(--body);margin:0;color:var(--fg);padding-bottom:10px;border-bottom:1px solid var(--fg)}
.path h3 small{display:block;font-size:.85rem;font-weight:650;letter-spacing:.04em;color:var(--pa);margin:0 0 4px}
.path ol{list-style:none;margin:0;padding:0;counter-reset:c}.path ol li{counter-increment:c;border-bottom:1px solid var(--line)}
.path ol a{display:grid;grid-template-columns:2em 1fr;column-gap:8px;padding:12px 0;text-decoration:none;color:var(--fg)}
.path ol a::before{content:counter(c);grid-row:1 / span 2;font-variant-numeric:tabular-nums;color:var(--fg2);font-size:.95rem;padding-top:.1em}
.path ol a span{color:var(--fg2);font-size:.95rem;line-height:1.45}.path ol a b{font-weight:600;line-height:1.35}
.path ol a:hover b{color:var(--pa)}
#part-back>h3>small{display:none}                   /* the back of the book is not a numbered part */
.results{list-style:none;padding:0;margin:20px 0 0}.results li{border-top:1px solid var(--line)}.results a{display:block;padding:12px 0;text-decoration:none;color:var(--fg)}
.results a span{display:block;color:var(--fg2);font-size:.95rem}
"""

CSS = (CSS + COVER_CSS).replace("%LIGHT%", _vars(LIGHT)).replace("%DARK%", _vars(DARK)).replace("%ACC_VARS%", _ACC_VARS) \
    .replace("%ICO_CHECK_LIGHT%", ico("check", "#ffffff")).replace("%ICO_CHECK_DARK%", ico("check", DARK["bg"])) \
    .replace("%MASK_COPY%", mask("copy")).replace("%MASK_ARROW%", mask("arrow"))


# ---------------------------------------------------------------- hooks the engine calls (scripts/book/build_book.py)
OG_ALT = "The Silence by Shae Stovell, a free book for men in coercive relationships"
HELP_SLUG = SAFETY
ABOUT_SLUG = "how-to-use-this-book"
ABOUT_LABEL = "How to use this book"
PRELOAD = ["bookserif-400-700-normal"]
TERMS_SLUG, TERMS_NAME = "terms-and-who-coined-them", "Coercive control and abuse terms"
PARTS_HEADING = ("the-parts", "The parts")
CONTENTS_DESC = "Every chapter of The Silence, a free US guide for men in coercive relationships, by part."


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


def index_html():
    body_parts = [p["id"] for p in PLAN["parts"] if p["id"] not in ("start", "back", "tools")]
    n = sum(1 for c in PLAN["chapters"] if c["part"] in body_parts)
    words = {10: "ten", 11: "eleven", 12: "twelve", 9: "nine", 8: "eight"}
    nparts = words.get(len(body_parts), str(len(body_parts)))
    graph = [dict(S.book_node(BOOK, [CH[s] for s in ORDER]), **{"mainEntityOfPage": URL}),
             {"@type": "WebPage", "@id": URL, "url": URL, "name": "The Silence: A Free Book for Men in Abusive Relationships (US)",
              "description": BOOK["description"], "inLanguage": "en", "about": {"@id": URL + "#book"},
              "dateModified": S.TODAY, "isAccessibleForFree": True, "license": S.LICENSE_URL}, S.PERSON, S.ORG]
    start = [s for s in PARTS["start"]["chapters"]]
    start_list = "".join(f'<li><a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a></li>' for s in start)
    safe = telify("If you’re in danger right now, call 911. The National Domestic Violence Hotline serves men too: call "
                  "1-800-799-7233 or text START to 88788. If you’re thinking about not being here, call or text 988.")
    body = (f'<div class="sky"><div class="cover">'
            f'<img src="{BASE}/cover.webp" width="720" height="1073" alt="The Silence by Shae Stovell, book cover" fetchpriority="high">'
            '<div><h1>The Silence</h1><p class="sub">For men in coercive relationships</p>'
            '<p class="q">It believes you first. Then it tries to be useful: what this looks like, what help exists, and what to do next.</p>'
            '<p class="stance">It sits beside the library’s book for women, not instead of it.</p></div></div></div>\n<main id="text">'
            f'<p class="safe">{safe} <a href="{BASE}/{SAFETY}">If you’re not safe right now</a>. '
            'The <b>Leave</b> button at the top clears this page, and so does pressing Escape twice.</p>'
            f'<section class="sec" aria-labelledby="st-h"><h2 id="st-h">Start here</h2>'
            '<p class="lede">Nothing to sign up for, nothing stored on this device, nothing that keeps score.</p>'
            f'<ul class="where">{start_list}</ul></section>'
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="skip" for="q">Search the book</label>'
            '<input id="q" name="q" type="search" placeholder="she says I’m the abuser" autocomplete="off"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            f'<p class="lede">{n} chapters in {nparts} parts, then the back of the book. Every chapter stands alone, with its sources.</p>'
            f'{contents_list()}</section>'
            '<section class="sec" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            f'<p class="lede"><b>v5 · December 2026.</b> Rewritten for US readers and expanded to {n} chapters in {nparts} parts: '
            'every legal line names federal law or the state it means, each chapter opens with a two-minute version and ends with '
            'one small step, replies you can copy, questions to check yourself, printable sheets, links to the matching patterns '
            'in the Pattern Decoder, and a light page as well as the dark one. The look is the same quiet one.</p>'
            '<p class="lede">v4 · 21 November 2026. Every chapter got its own page, with links to the Pattern Decoder.</p>'
            '<p class="lede">v2 and v3 · September 2026. First published, with the cover art.</p></section></main>')
    return frame(title="The Silence: A Free Book for Men in Abusive Relationships (US)", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")
