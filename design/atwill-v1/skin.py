"""At Will's skin: everything about this book that is its own (look, cover, crisis lines).

Loaded by scripts/book/build_book.py, which runs this file with the engine's names already defined (BASE, URL, S, SH,
html, re, ico, mask, CH, ORDER, PLAN, PARTS, META, META_BODY, frame, contents_list, tools_list, OUT).
Text never lives here: words are in content/atwill-v2/.

Design: "The working file" (docs/REMAKES-DECISION-LOG.md, A8). BOOKS.md has held At Will's stance since v1: Spectral, a
working file, a rule under the masthead like a form header, part titles underscored, chapters as filed rows, orderly
rather than cold, navy and brass. v5 keeps that and makes it do work for a reader who is under pressure at a job:
  - Daylight paper by default (read on a lunch break or in a parked car, often in sun), deep navy when the device is dark.
  - A navy file cover on every page with a form-header rule (FILE / PART / CHAPTER) so the reader always knows where they
    are: orientation lowers load when stress is high.
  - Each part has its own folder-tab colour, used only for the tab, the part rule and links, so the eight parts can be
    told apart at a glance (all pass AA on both papers: design/atwill-v1/check-contrast.py).
  - Blocks look like the paperwork the book teaches: the two-minute version is a file note, the scene is a carbon slip,
    the decoder is a form with three fields and a Copy button, the check-yourself cards hide the answer behind a tap
    (recall before reveal), the try block is a one-line plan slip, sheets are cut along the dashes.
  - Mono only for labels and numbers (BookMono), Spectral (BookSerif) for reading, BookDisplay for titles.
Fonts are the subsets already shipped in v4 (extracted to library/atwill/f/, no new font files).
"""

BOOK = {
    "slug": "atwill", "title": "At Will", "version": "v5",
    "published": "2026-09-01",
    "description": ("A free guide to the coercive workplace for US workers: the tactics, what's legal and what isn't, "
                    "your rights by state, and what to do next."),
    "genre": ["Self-help", "Work", "Employment rights"],
    "about": ["Coercive workplace", "Workplace bullying", "Gaslighting at work", "Retaliation", "Wage theft",
              "At-will employment", "Employee rights", "Toxic workplace"],
    "keywords": ["toxic workplace", "workplace bullying", "gaslighting at work", "retaliation at work",
                 "at-will employment", "employee rights", "being managed out", "free book"],
    "notice_short": ("Legal information for the US, not legal advice. Laws change and differ by state: check the "
                     "official source named on each page. If you're in danger right now, call 911."),
}

# Folder tabs: [light-paper ink, dark-paper ink] per part. Each light ink is >= 4.5:1 on #f6f2ea and #fffdf8,
# each dark ink >= 4.5:1 on #0f1622 and #172131 (design/atwill-v1/check-contrast.py).
TABS = {
    "start": ("#7a4f0e", "#e2b65c"), "i": ("#7a4f0e", "#e2b65c"),       # brass: the frame
    "ii": ("#8a3f17", "#f0a36f"),                                       # copper: the moves
    "iii": ("#24596a", "#7cc3d6"),                                      # slate teal: the machinery
    "iv": ("#6b3460", "#e0a0d2"),                                       # plum: who is doing it
    "v": ("#2c5b35", "#8fd19b"),                                        # green: what you're owed
    "vi": ("#8a2b2b", "#f29a9a"),                                       # oxblood: your options
    "vii": ("#334c86", "#a9bdf0"),                                      # blue: after
    "viii": ("#544a3f", "#cfc3b4"),                                     # graphite: the ledger
    "tools": ("#7a4f0e", "#e2b65c"),
}
NAVY, NAVY2, BRASS = "#14223a", "#1d3152", "#e2b65c"

CRISIS = {"if-youre-not-safe-at-work"}                                  # no byline or share line
TEL_PAGES = {"if-youre-not-safe-at-work", "where-to-check", "where-are-you-right-now", "legal-advice-with-no-money",
             "looking-after-yourself-while-you-fight", "when-your-visa-depends-on-the-job"}

FONTS = (f"@font-face{{font-family:'BookDisplay';font-weight:600 800;font-style:normal;font-display:swap;src:url({BASE}/f/bookdisplay-600-800-normal.woff2) format('woff2')}}"
         f"@font-face{{font-family:'BookSerif';font-weight:400;font-style:normal;font-display:swap;src:url({BASE}/f/bookserif-400-normal.woff2) format('woff2')}}"
         f"@font-face{{font-family:'BookSerif';font-weight:600;font-style:normal;font-display:swap;src:url({BASE}/f/bookserif-600-normal.woff2) format('woff2')}}"
         f"@font-face{{font-family:'BookSerif';font-weight:400;font-style:italic;font-display:swap;src:url({BASE}/f/bookserif-400-italic.woff2) format('woff2')}}"
         f"@font-face{{font-family:'BookMono';font-weight:400;font-style:normal;font-display:swap;src:url({BASE}/f/bookmono-400-normal.woff2) format('woff2')}}"
         f"@font-face{{font-family:'BookMono';font-weight:600;font-style:normal;font-display:swap;src:url({BASE}/f/bookmono-600-normal.woff2) format('woff2')}}")

MONO = "font-family:var(--mono);font-weight:600;letter-spacing:.06em;text-transform:uppercase;"

CSS = f"""
:root{{color-scheme:light dark;--night:#f6f2ea;--panel:#fffdf8;--panel2:#efe8da;--fg:#17202e;--fg2:#4d5664;--line:#d8cfbe;
--navy:{NAVY};--navy2:{NAVY2};--brass:{BRASS};--warn:#8a2b2b;--warnbg:#fbeeee;
--disp:'BookDisplay',Georgia,serif;--body:'BookSerif',Georgia,serif;--mono:'BookMono',ui-monospace,monospace;--sans:var(--body);
--ease-out:cubic-bezier(.23,1,.32,1)}}
@media (prefers-color-scheme:dark){{:root{{--night:#0f1622;--panel:#172131;--panel2:#1c2839;--fg:#e8ebf0;--fg2:#aab3c0;--line:#2a374b;
--warn:#f29a9a;--warnbg:#2a1820}}}}
*{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%;scroll-padding-top:76px}}
body{{margin:0;background:var(--night);color:var(--fg);font:400 1.15rem/1.66 var(--body);text-rendering:optimizeLegibility}}
a{{color:var(--acc);text-underline-offset:.2em;text-decoration-thickness:1px}}a:hover{{text-decoration-thickness:2px}}
:focus-visible{{outline:3px solid var(--acc);outline-offset:3px;border-radius:3px}}
.skip{{position:absolute;left:-999px;top:0;background:#fff;color:#000;padding:12px 16px;z-index:10000}}.skip:focus{{left:8px;top:8px}}
/* top bar: the file's spine */
.bar{{position:sticky;top:0;z-index:9000;display:flex;align-items:center;gap:6px;padding:6px 88px 6px 12px;min-height:60px;
background:var(--navy);border-bottom:3px solid var(--brass);font-family:var(--sans)}}
.bar .home{{font:700 1.2rem/1 var(--disp);letter-spacing:.01em;color:#fff;text-decoration:none;margin-right:auto;padding:12px 4px;white-space:nowrap}}
.bar a.b,.bar button{{display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:0 12px;border-radius:6px;
border:1px solid rgba(255,255,255,.28);background:transparent;color:#fff;font:600 .95rem/1 var(--sans);text-decoration:none;cursor:pointer}}
.bar .leave{{background:#8a2b2b;border-color:#b14444;min-width:84px}}.bar .leave:hover{{background:#a23535}}
.nf-seal{{top:8px!important;bottom:auto!important;right:10px!important;width:46px!important;height:46px!important;font-size:15px!important}}
/* the file cover: a navy band with a form-header rule */
.sky{{background:linear-gradient(180deg,var(--navy),var(--navy2));color:#fff;position:relative;padding:22px 16px 60px}}
.sky::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:6px;background:var(--tab)}}
.sky .in,.wrap{{max-width:44rem;margin:0 auto;position:relative}}
.loc{{{MONO}font-size:.78rem;line-height:1.4;color:#d9dfe8;margin:0 0 14px;padding:0 0 10px;border-bottom:1px solid rgba(226,182,92,.55)}}
.loc a{{color:inherit;text-decoration:none;display:inline-block;padding:13px 0;margin:-13px 0}}
.loc::before{{content:"File \\00b7  ";color:var(--brass)}}
h1{{font:800 clamp(2rem,1.45rem + 2.8vw,3rem)/1.08 var(--disp);letter-spacing:-.01em;margin:0 0 12px;color:#fff;text-wrap:balance}}
.q{{font-style:italic;color:#e8ecf2;margin:0;font-size:1.15rem;max-width:36rem}}
.by{{color:#d9dfe8!important}}.by a{{color:#fff}}
.mode{{background:rgba(5,10,20,.45)!important;border-color:rgba(255,255,255,.2)!important}}
.mode button,.disc{{color:#eef1f5!important}}
.mode button[aria-pressed=true]{{background:var(--brass)!important;color:var(--navy)!important}}
.disc[aria-pressed=true]{{background:#eef1f5!important;color:var(--navy)!important}}
.otp{{background:rgba(5,10,20,.45)!important}}.otp summary,.otp a{{color:#fff!important}}
.prog i{{background:var(--brass)!important}}
main{{padding:0 16px 64px}}
/* the short answer: the top sheet in the file */
.short{{max-width:44rem;margin:-26px auto 30px;position:relative;background:var(--panel);border:1px solid var(--line);border-top:4px solid var(--acc);
border-radius:4px;padding:16px 20px;box-shadow:0 14px 28px -20px rgba(20,34,58,.55)}}
.short .lab{{{MONO}font-size:.75rem;color:var(--acc);margin:0 0 8px}}
.short p{{margin:0;font-size:1.18rem;line-height:1.6}}
.notice{{max-width:44rem;margin:-14px auto 28px;font-size:.92rem;color:var(--fg2)}}
article{{max-width:44rem;margin:0 auto}}
article h2{{font:700 1.6rem/1.25 var(--disp);margin:2.2em 0 .5em;color:var(--fg);text-wrap:balance;scroll-margin-top:76px}}
article>h2::after{{content:"";display:block;width:3.2rem;height:3px;background:var(--acc);margin:.35em 0 0}}
article h3{{font:600 1.15rem/1.3 var(--body);margin:1.6em 0 .4em}}
article p,article li{{max-width:66ch}}article p{{margin:0 0 1em}}
article ul,article ol{{padding-left:1.3em;margin:0 0 1.2em}}article li{{margin:.35em 0}}
ul.checks{{list-style:none;padding:0}}ul.checks li{{margin:0;border-bottom:1px solid var(--line)}}
ul.checks input:checked{{background-color:var(--acc)!important;filter:none}}
blockquote{{margin:1.6em 0;padding:0}}
blockquote.pull,article .blk-pull{{border-left:3px solid var(--acc);padding:4px 0 4px 20px;font:italic 400 1.28rem/1.5 var(--body)}}
blockquote.pull p,article .blk-pull p{{margin:0 0 .5em}}
blockquote.say{{background:var(--panel);border:1px solid var(--line);border-radius:4px;padding:14px 18px}}
blockquote.say p{{margin:.3em 0}}blockquote.say strong{{{MONO}color:var(--acc);font-size:.8rem}}
.tbl{{overflow-x:auto;margin:1.4em 0;border:1px solid var(--line);border-radius:4px;background:var(--panel)}}
table{{border-collapse:collapse;width:100%;font-size:1rem;line-height:1.45}}th,td{{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}}
th{{{MONO}font-size:.75rem;color:var(--fg2);background:var(--panel2)}}
details.sources{{max-width:44rem;margin:2.5em auto 0;border-top:2px solid var(--fg);padding-top:12px;font-size:1rem}}
details.sources summary{{cursor:pointer;min-height:44px;display:flex;align-items:center;{MONO}font-size:.85rem;color:var(--fg2)}}
details.sources summary::before{{content:"\\25b8";display:inline-block;margin-right:10px;transition:transform .2s var(--ease-out)}}details.sources[open] summary::before{{transform:rotate(90deg)}}
details.sources ul{{color:var(--fg2);padding-left:1.2em}}details.sources li{{margin:.4em 0;overflow-wrap:anywhere}}
.next{{max-width:44rem;margin:40px auto 0}}
.next h2{{{MONO}font-size:.78rem;color:var(--fg2);margin:0 0 12px}}
.next ul{{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}}
.next a{{display:block;padding:14px 4px;text-decoration:none;color:var(--fg);border-bottom:1px solid var(--line);font-weight:600}}
.next a small{{display:block;{MONO}font-size:.72rem;color:var(--acc);margin-bottom:4px}}
.next a:hover{{background:var(--panel)}}
.byline{{max-width:44rem;margin:32px auto 8px;font-size:.88rem;color:var(--fg2)}}
footer{{border-top:1px solid var(--line);padding:28px 16px 96px;font-size:.95rem;color:var(--fg2);background:var(--panel2)}}
footer .wrap p{{margin:0 0 10px}}footer nav{{display:flex;flex-wrap:wrap;gap:4px 18px}}footer nav a{{display:inline-flex;min-height:44px;align-items:center}}
@media (max-width:420px){{body{{font-size:1.1rem}}.bar .home{{font-size:1.05rem}}.bar a.b{{padding:0 9px}}}}
a,.bar a.b,.bar button,.where a,.next a,.find button{{transition:color .2s ease,background-color .2s ease,border-color .2s ease,transform .16s var(--ease-out)}}
.bar a.b:active,.bar button:not(.leave):active,.where a:active,.next a:active,.find button:active{{transform:scale(.97)}}
.callnow{{list-style:none;margin:16px 0 24px;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.callnow a{{display:flex;flex-direction:column;justify-content:center;min-height:64px;padding:10px 14px;border-radius:6px;background:#8a2b2b;border:1px solid #b14444;color:#fff;text-decoration:none;font-size:.95rem;line-height:1.25}}
.callnow b{{font:700 1.5rem/1.1 var(--mono)}}
a.tel{{white-space:nowrap;font-weight:600;display:inline-block;padding:6px 2px;margin:-6px 0}}
@media (prefers-reduced-motion:reduce){{*{{transition-property:color,background-color,border-color!important}}}}
""" + SH.SHELL_CSS + f"""
/* shell chrome on paper (the shell's defaults assume a dark page) */
.rail{{background:var(--panel)!important;border-color:var(--line)!important}}.rail .r-t{{color:var(--fg)!important;font-weight:700}}
.rail ol a{{color:var(--fg2)!important}}.rail ol a:hover{{color:var(--fg)!important}}.rail .r-loc a{{color:var(--acc)!important}}
.rail .leave{{box-shadow:0 -12px 12px var(--panel)!important;background:#8a2b2b!important;border-color:#b14444!important}}
.dock{{background:var(--panel2)!important}}.dock a,.dock button:not(.leave){{background:var(--panel)!important;color:var(--fg)!important}}
.dock button[aria-pressed=true]{{background:var(--acc)!important;color:#fff!important;border-color:var(--acc)!important}}
.dock .leave{{background:#8a2b2b!important;border-color:#b14444!important}}
ul.checks input:checked{{background:var(--acc) {ico('check', '#ffffff')} center/16px no-repeat!important}}
/* ---------------------------------------------------------------- blocks: the book's paperwork */
article .blk{{margin:2.4rem 0;position:relative}}
article .blk h2{{font:700 1.35rem/1.25 var(--disp);color:var(--fg);margin:0 0 .5em;scroll-margin-top:76px}}
article .blk>:last-child{{margin-bottom:0}}
.blk-summary::before,.blk-scene::before,.blk-sort::before,.blk-try::before,.blk-sheet::before,.blk-decoder::before,.blk-warn::before{{display:block;{MONO}font-size:.74rem;line-height:1.3;margin:0 0 10px}}
/* the two-minute version: a file note pinned to the top */
article .blk-summary{{background:var(--panel);border:1px solid var(--line);border-left:6px solid var(--acc);border-radius:4px;padding:16px 20px 12px;margin-top:0}}
.blk-summary::before{{content:"File note";color:var(--acc)}}
article .blk-summary h2{{font-size:1.2rem;margin:0 0 .4em}}article .blk-summary h2::after{{display:none}}
article .blk-summary ul{{margin:0 0 .4em;padding-left:1.1em}}article .blk-summary li{{margin:.45em 0}}
article .blk-summary li:last-child{{font-weight:600}}
/* the scene: a carbon slip, clearly made up */
article .blk-scene{{background:var(--panel2);border-left:3px dashed var(--acc);border-radius:0 4px 4px 0;padding:16px 20px 18px}}
.blk-scene::before{{content:"Case example";color:var(--fg2)}}
article .blk-scene p:first-of-type{{{MONO}font-size:.78rem;font-style:normal;color:var(--fg2)}}
article .blk-scene p:first-of-type em{{font-style:normal}}
/* the decoder: a form with three fields */
article .blk-decoder{{background:var(--panel);border:1px solid var(--line);border-radius:4px;padding:14px 16px 16px}}
.blk-decoder::before{{content:"Decoder";color:var(--acc)}}
.dv-p{{display:flex;flex-direction:column;gap:10px}}
article .dv{{margin:0;max-width:none;padding:10px 12px;border:1px solid var(--line);border-radius:3px;background:var(--night)}}
.dv-l,.dv-t{{display:block}}
.dv-l{{{MONO}font-size:.72rem;color:var(--fg2);margin:0 0 4px}}
.dv-say .dv-t{{font-style:italic}}
.dv-why{{border-style:dashed!important}}
.dv-reply{{border:2px solid var(--acc)!important}}.dv-reply .dv-l{{color:var(--acc)}}
.dv-h{{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 4px}}.dv-h .dv-l{{margin:0}}
.dv-copy{{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;min-width:44px;cursor:pointer;font:600 1rem/1 var(--sans);
flex:none;padding:0 14px;border-radius:4px;border:1px solid var(--acc);background:transparent;color:var(--acc)}}
.dv-copy::before{{content:"";width:16px;height:16px;background:currentColor;{mask('copy')}}}
.dv-copy:hover{{background:var(--acc);color:#fff}}
/* check yourself: the answer stays behind a tap (recall before reveal) */
article .blk-sort{{border-top:2px solid var(--fg);padding-top:12px}}
.blk-sort::before{{content:"Check yourself \\00b7  tap each to see";color:var(--fg2)}}
ul.sort{{list-style:none;margin:0;padding:0;counter-reset:q}}
ul.sort li{{counter-increment:q;border-bottom:1px solid var(--line)}}
ul.sort summary{{cursor:pointer;list-style:none;display:flex;gap:12px;align-items:flex-start;min-height:48px;padding:12px 2px;font-weight:600}}
ul.sort summary::-webkit-details-marker{{display:none}}
ul.sort summary::before{{content:counter(q,decimal-leading-zero);{MONO}font-size:.8rem;color:var(--acc);padding-top:.25em;flex:none;width:1.8em}}
ul.sort summary::after{{content:"Show";margin-left:auto;flex:none;{MONO}font-size:.72rem;color:var(--fg2);padding-top:.3em}}
ul.sort details[open] summary::after{{content:"Hide"}}
ul.sort details p{{margin:0 0 14px calc(1.8em + 12px);padding:8px 12px;border-left:3px solid var(--acc);background:var(--panel)}}
/* try this: one if-then plan, on a slip */
article .blk-try{{background:var(--panel);border:1px solid var(--line);border-top:4px solid var(--brass);border-radius:4px;padding:16px 20px 16px 58px}}
.blk-try::before{{content:"Try this \\00b7  " attr(data-arg);color:var(--fg);font-size:.8rem}}
.blk-try::after{{content:"";position:absolute;left:18px;top:18px;width:26px;height:26px;background:var(--acc);{mask('check')}}}
/* warn: said plainly */
article .blk-warn{{background:var(--warnbg);border-left:4px solid var(--warn);border-radius:0 4px 4px 0;padding:14px 18px}}
.blk-warn::before{{content:attr(data-arg);color:var(--warn)}}
/* bridge: a cross-reference to another book in the library */
article .blk-bridge{{border-top:1px dashed var(--line);border-bottom:1px dashed var(--line);padding:16px 0 16px 46px}}
.blk-bridge::before{{content:"";position:absolute;left:4px;top:18px;width:28px;height:28px;background:var(--acc);{mask('signpost')}}}
article .blk-bridge a{{font-weight:600}}
/* sheet: cut along the dashes, prints on its own page */
article .blk-sheet{{border:2px dashed var(--fg2);border-radius:4px;padding:18px 18px 12px;background:var(--panel)}}
.blk-sheet::before{{content:"Printable sheet";color:var(--fg2);padding-left:30px;min-height:22px;background:{ico('printer', '#4d5664')} left center/22px no-repeat}}
article .blk-sheet h2{{font-size:1.25rem;margin:1.2em 0 .3em}}article .blk-sheet h2:first-of-type{{margin-top:.2em}}article .blk-sheet h2::after{{display:none}}
article .blk-sheet li{{line-height:2}}
/* Just the steps: the short answer, the file note, the plan, the decoder, safety links, lists and tables */
.steps article>:not(.blk-summary):not(.blk-try):not(.blk-decoder):not(.blk-warn):not(ul):not(ol):not(.tbl):not(h2:has(+ul,+ol,+.tbl)):not(p:has(a.tel,a[href$="/if-youre-not-safe-at-work"],a[href$="/where-to-check"])),
.steps details.sources{{display:none}}
@media print{{@page{{margin:14mm}}html{{background:#fff;color-scheme:light}}body{{background:#fff;color:#000}}
.bar,.nf-seal,#nf-chrome,.next,footer nav,.skip,.prog,.rail,.dock,.tools,.otp,.share,.dv-copy,footer .disc{{display:none!important}}
.sky{{background:none!important;color:#000;padding:0 0 12px}}.sky::after{{display:none}}.sky .loc,.sky .q,.by,h1{{color:#000!important}}.loc{{border-color:#999}}
.short{{box-shadow:none;margin-top:8px}}a{{color:#000}}article a[href^="http"]::after{{content:" (" attr(href) ")";font-size:.85em}}
article .blk-sheet{{border-color:#000;break-before:page;break-after:page}}article .blk{{break-inside:avoid}}
ul.sort details p{{display:block!important}}}}
"""

COVER_CSS = f"""
.cover{{display:grid;grid-template-columns:1fr;gap:20px;align-items:center;padding:30px 16px 54px;max-width:44rem;margin:0 auto}}
@media (min-width:640px){{.cover{{grid-template-columns:200px 1fr}}}}
.cover img{{width:min(44vw,200px);height:auto;border-radius:3px;box-shadow:0 22px 50px rgba(0,0,0,.45)}}
.cover .kick{{{MONO}font-size:.78rem;color:var(--brass);margin:0 0 10px;padding-bottom:10px;border-bottom:1px solid rgba(226,182,92,.55)}}
.safe{{position:relative;max-width:44rem;margin:-26px auto 28px;background:var(--warnbg);border:1px solid var(--warn);border-left-width:6px;border-radius:4px;padding:14px 18px;font-size:1.02rem}}
.safe a{{color:var(--warn);font-weight:600}}
.sec{{max-width:44rem;margin:0 auto 44px}}
.sec>h2{{font:800 1.75rem/1.2 var(--disp);color:var(--fg);margin:0 0 6px}}
.sec>h2::after{{content:"";display:block;width:3.2rem;height:3px;background:var(--brass);margin:.3em 0 0}}
.sec>p.lede,.lede{{color:var(--fg2);margin:0 0 18px}}
.where{{display:grid;grid-template-columns:1fr;gap:0;list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}}
@media (min-width:620px){{.where.tiles{{grid-template-columns:1fr 1fr;column-gap:24px}}}}
.where a{{display:flex;align-items:center;gap:12px;min-height:56px;padding:12px 4px;border-bottom:1px solid var(--line);color:var(--fg);text-decoration:none;font-weight:600;line-height:1.3}}
.where a::after{{content:"";margin-left:auto;flex:none;width:18px;height:18px;background:var(--acc);{mask('arrow')}}}
@media (hover:hover) and (pointer:fine){{.where a:hover{{background:var(--panel)}}}}
details.more{{margin-top:10px}}details.more summary{{cursor:pointer;min-height:48px;display:flex;align-items:center;font-weight:600;color:var(--acc)}}
form.find{{display:flex;gap:8px}}form.find input{{flex:1;min-width:0;min-height:48px;padding:0 14px;border-radius:4px;border:1px solid var(--line);background:var(--panel);color:var(--fg);font:1.05rem var(--sans)}}
form.find button{{min-height:48px;padding:0 18px;border-radius:4px;border:0;background:var(--navy);color:#fff;font:600 1rem var(--sans);cursor:pointer}}
.path{{list-style:none;margin:0;padding:0}}
.path>li{{margin:0 0 30px}}
.path h3{{font:800 1.35rem/1.25 var(--disp);margin:0 0 6px;color:var(--fg);padding-bottom:6px;border-bottom:3px solid var(--pa)}}
.path h3 small{{display:inline-block;{MONO}font-size:.72rem;color:#fff;background:var(--pa);padding:4px 8px;border-radius:3px 3px 0 0;margin:0 10px 0 0;vertical-align:.2em}}
.path ol{{list-style:none;margin:0;padding:0;counter-reset:c}}.path ol li{{counter-increment:c;border-bottom:1px solid var(--line)}}
.path ol a{{display:grid;grid-template-columns:2.4em 1fr;column-gap:8px;padding:10px 0;text-decoration:none;color:var(--fg)}}
.path ol a::before{{content:counter(c,decimal-leading-zero);grid-row:1 / span 2;{MONO}font-size:.8rem;color:var(--pa);padding-top:.3em}}
.path ol a span{{color:var(--fg2);font-size:.95rem}}.path ol a b{{font-weight:600}}
.results{{list-style:none;padding:0;margin:20px 0 0}}.results li{{border-top:1px solid var(--line)}}.results a{{display:block;padding:12px 0;text-decoration:none;color:var(--fg)}}
.results a span{{display:block;color:var(--fg2);font-size:.95rem}}
@media (prefers-color-scheme:dark){{.path h3 small{{color:#0f1622}}}}
"""
CSS += COVER_CSS            # contents, search and the cover all use the lists


# ---------------------------------------------------------------- hooks the engine calls (scripts/book/build_book.py)
OG_ALT = "At Will by Shae Stovell, a free guide to the coercive workplace"
HELP_SLUG = "if-youre-not-safe-at-work"
ABOUT_SLUG = "how-to-use-this-book"
ABOUT_LABEL = "How to use this book"
PRELOAD = ["bookserif-400-normal", "bookdisplay-600-800-normal"]
TERMS_SLUG, TERMS_NAME = "terms-and-who-coined-them", "Workplace coercion terms"
PARTS_HEADING = ("the-parts", "The eight parts")
CONTENTS_DESC = "Every chapter of At Will, a free US guide to the coercive workplace, by part."
KEEP = {"BOOK-MAP.md"}


def part_vars(part):
    """(theme colour, :root properties): the band stays navy; the part's folder tab sets --tab and --acc."""
    light, dark = TABS.get(part, TABS["start"])
    return NAVY, (f":root{{--tab:{light};--acc:{light}}}"
                  f"@media (prefers-color-scheme:dark){{:root{{--tab:{dark};--acc:{dark}}}}}")


def part_accent(pid):
    return TABS[pid][0]


def callnow(slug):
    if slug != "if-youre-not-safe-at-work":
        return ""
    return ('<ul class="callnow" aria-label="Call or text now">'
            + "".join(f'<li><a href="tel:{n}"><b>{d}</b> {w}</a></li>' for n, d, w in
                      [("911", "911", "Danger right now"), ("988", "988", "Call or text: thinking about not being here")])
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
    body = (f'<div class="sky" style="--tab:{TABS["i"][0]}"><div class="cover">'
            f'<img src="{BASE}/cover.webp" width="720" height="1073" alt="At Will by Shae Stovell, book cover" fetchpriority="high">'
            '<div><p class="kick">File · The coercive workplace · US edition</p><h1>At Will</h1>'
            '<p class="q">When your job uses your need for it against you. A free guide to the tactics, the law in your state '
            'and what to do next.</p></div></div></div>\n<main id="text">'
            f'<p class="safe">If you’re in danger right now, call 911. If work has you thinking about not being here, call or text 988. '
            f'<a href="{BASE}/if-youre-not-safe-at-work">If you’re not safe at work</a>. The <b>Leave</b> button at the top clears this page.</p>'
            f'<section class="sec" aria-labelledby="w-h"><h2 id="w-h">Where are you right now?</h2>'
            '<p class="lede">Pick the line closest to this week. It opens the chapters that matter first.</p>'
            f'{where}</section>'
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="skip" for="q">Search the book</label>'
            '<input id="q" name="q" type="search" placeholder="my boss keeps changing my targets" autocomplete="off"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            f'<p class="lede">{n} chapters in eight parts. Every chapter stands alone, with sources and the law it rests on.</p>'
            f'<ul class="where" style="margin-bottom:24px"><li><a href="{BASE}/how-to-use-this-book">How to use this book</a></li>'
            f'<li><a href="{BASE}/if-youre-not-safe-at-work">If you’re not safe at work</a></li></ul>{contents_list()}</section>'
            '<section class="sec" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            f'<p class="lede"><b>v5 · December 2026.</b> Rewritten for US readers and greatly expanded: {n} chapters in eight parts, '
            'every legal line tied to federal law or a named state and checked against the official source, a two-minute version and one '
            'small plan at the top and end of each chapter, replies you can copy, check-yourself cards, printable sheets, links to the '
            'matching patterns in the Pattern Decoder, and a new look built like a working file.</p>'
            '<p class="lede">v4 and earlier · 2026. The first editions, written for readers in any country.</p></section></main>')
    return frame(title="At Will: A Free Guide to the Coercive Workplace (US)", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")
