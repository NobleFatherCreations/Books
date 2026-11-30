# The Weighing: design core report, part 1 (2026-11-30)

Branch claude/hopeful-brahmagupta-yzhqr6. Nothing committed, nothing deployed. Built behind `SKIN=core` in `scripts/seo/build_scale_v2.py` (output `library/scale`, the default skin still builds as before).
Source: `design/scale-v7/` (core.css, core.js, head.js, check-core.mjs, text-check.py, shoot-core.mjs, README.md, shots/, check-core.out). Book text and `shell.py` untouched.

## Result
`node design/scale-v7/check-core.mjs`: **110 passed, 0 failed** (full output in `design/scale-v7/check-core.out`). `design/scale-v5/check-design-pass.mjs`: ALL GUARDS PASS (after updating the guards that encoded the old header/dock/side rail, each marked "v7 core" with the reason in the file header). rewrite-check and voice-check: 0 problems in all 15 files. readability: 0 paragraphs over 90 words, 0 chapters over grade (unchanged, source gates). `scripts/design-gates.mjs` on cover, chapter, kit, crisis (phone light/dark/reduced): no FAIL after fixing one real overlap it found (Display chip over the plate); remaining WARNs listed below.

## What was built
* **Fonts:** Literata (opsz+wght, roman only) and Bricolage Grotesque self-hosted as files in `/scale/f/` and preloaded, size-adjusted fallbacks (numbers measured from the font files), no italic file (em is the browser's slant), sentence case (the nine tool names are uppercase in the frozen text; shown in sentence case by CSS `lowercase` + `::first-letter`, copied in sentence case). Tabular lining figures. 93.3 KB shared.
* **Tokens/themes:** Paper (chalk, ink, deep ochre, oxblood only for stop) and Night (near-black, warm off-white, tolerance yellow, brighter stop fill so Leave keeps 3:1). Phone setting wins, Paper when none; `?theme=night|paper`; meta theme-color pair follows; settings sheet (theme, A-/A+, spacing, reading, more contrast, discreet) carried by URL params, links carry them; circular View Transition reveal from the tap point (instant under reduced motion). Designed more-contrast (setting or `prefers-contrast`), forced colours, Discreet look (title "Notes", no plate, grey, no grain).
* **Dial:** SVG arc, seven detents, 56px HTML handle low on the arc, touch only on the handle (verified with real touch events), drag/tap/keyboard, role=slider with plain valuetext, "Show as a table", `#rude`..`#abusive` deep links, critically damped needle (verified monotone, no overshoot, settles ~460 ms), rubber band at both ends, 140 ms drum-slide identical for all positions, hairline shadow widens when held, 10 ms vibrate where supported (works with it missing), nothing special at the abusive end, no vernier.
* **Cover:** compact plate (17% of screen, develops once in 560 ms) then title, dial housing, Start / Search, safety notice, all inside 390x844; doors start just below. Display chip beside the title.
* **Opener:** sentence-case Bricolage title (-0.03em), number and title carry via named view transitions, "Movement 4 of 6 · chapter 12 of 14" and a six-segment strip with only the current one marked, short answer immediately below.
* **Tag:** eyelet with metal sheen, dashed perforation with notches, When / Ask yourself, Copy this card (press 120 ms, label swap 2x70 ms, status line, stamped until reload).
* **Rail** (Contents, Tools, Find help, Leave; 48px, solid, never animated or hidden, Find help first on quiet pages), **sheets** (Contents: In this chapter then six movements; Tools: nine tags; Display; Keyboard help with double Esc) with snap peek/half/full, drag-down or Esc closes, safe-area aware, inert page behind, focus trapped and returned. Sheets are built in the browser from data, so no page carries their markup (about 7 KB saved per page). Esc that closes a sheet does not count towards double-Esc leave.
* **Footer weight line** "This page weighs N KB" (measured at build) opens a receipt colophon (serrated edge by CSS mask, system monospace): this page, shared style and script, fonts, hosts, data stored, generated at build. No offline line.
* **Quiet register** (the three heavy chapters and the crisis page): no animation or transition, no grain, no view transition in or out, 1.2rem text, Find help bar above the opener and first in the rail.
* **Material:** one 64x64 2-bit grain PNG (about 1.3 KB, 3.5% alpha), scroll-driven sheen on plate/bezel/eyelets inside `@supports (animation-timeline)`, hairline specimen plates on short answers and pull-quotes. No sensor, no lighting filter, no feTurbulence in anything of ours.
* **Prefetch:** next chapter only, never help pages, never from quiet pages (62 links).
* Hook class names for later parts are reserved in a CSS comment only.

## Weights (raw HTML bytes, measured)
```
    cover    budget 90 KB   pages 1   min 63.2   mean 63.2   max 63.2 (index)
    kit      budget 80 KB   pages 1   min 46.7   mean 46.7   max 46.7 (field-card)
    chapter  budget 70 KB   pages 70   min 29.3   mean 47.4   max 67.6 (questions-people-ask)
    shared (cached after the first page): core.css 32.0 KB + core.js 18.3 KB; fonts 60.9 + 32.4 KB = 93.3 KB
    first visit, everything except fonts: cover 113.5 KB, typical chapter 97.2 KB (median)
    over budget: none
```
The budget guard is a failing guard and passes. To get there I made two decisions you should confirm (see "For the owner"): `core.css` (32 KB) and `core.js` (18 KB) are shared files kept by the browser instead of being inlined (inlined, a typical chapter would be 97 KB), and the search index (55 KB) moved to `/scale/f/search.json`, fetched only on the search page. `all.html` stays fully inline and is exempt.

## Guards and results (pasted)
```
PASS built with SKIN=core  73 core pages in library/scale
PASS rail is on every page (4 items, Leave last, Find help first on quiet pages), old top header absent  73 pages
PASS rail visible, fixed, 4 targets each >=48px tall, after scrolling to top, middle, bottom, on all 14 page types
PASS rail is never animated (no transition or animation on the rail or its items)
PASS Leave: href about:blank and handler uses location.replace  about:blank
PASS no beforeunload / unload handler in the source or any page
PASS no beforeunload/unload listener registered at runtime  []
PASS Leave replaces the page in history (Back does not return to the book)  after leave about:blank; after back about:blank
PASS Esc that closes a sheet does not count towards the double-Esc leave
PASS Esc twice quickly (no sheet open) leaves the page
PASS keyboard sheet declares double Esc
PASS cover 390x844: the whole safety notice is inside the first screen (above the rail)  notice bottom 766 <= rail top 787
PASS cover 390x844: the Start action is inside the first screen, 44px or taller  bottom 649, height 52
PASS cover: painted plate sits above the dial housing with no overlap  plate bottom 159 <= dial top 322
PASS cover: plate is a compact crop (< 20% of the screen height)  17.2%
PASS cover: situation doors sit just below the fold  doors heading top 800, list bottom 1103 > rail top 787
PASS cover: title is above the dial
PASS cover 360x740 (small phone): Start still above the rail; notice reported  notice bottom 736 vs rail 683 (notice runs under the rail on the smallest phones)
PASS dial: role=slider, min 1, max 7, now 1, plain valuetext and label  {"role":"slider","min":"1","max":"7","now":"1","txt":"Position 1 of 7: rude","lab":"Hurtful behaviour, from rude to abusive","w":56,"h":56,"ta":"none","stageTa":"auto","svgTa":"auto"}
PASS dial: handle is 56px  56x56
PASS dial: only the handle captures touch (touch-action none on the handle only)  handle none, stage auto
PASS dial: arrows, Home, End, PageUp/Down move the value correctly  ArrowRight→2 ArrowUp→3 End→7 ArrowLeft→6 Home→1 PageUp→2 PageDown→1
PASS dial: label and address hash follow the position (#abusive)  #abusive
PASS dial: 'Show as a table' lists all seven positions and marks the current one  {"rows":7,"cur":"7abusive","sum":"Show as a table"}
PASS dial: deep links #rude … #abusive set the position and the label
PASS dial: seven detents drawn
PASS dial: dragging the handle to the fourth detent gives position 4 (unkind)
PASS dial: hairline shadow widens while the handle is held  idle: rgb(205, 211, 216) 0px 1px 0px 0px, rgba(21, 24, 28, 0.16) 0 | held: rgb(205, 211, 216) 0px 0px 0px 4px, rgba(21, 24, 28, 0.16) 0px 8px 16p
PASS dial: tapping a detent on the track jumps there (position 6)
PASS dial: 10ms navigator.vibrate tick on detent changes where supported  [10,10,10,10,10,10]
PASS dial: works with navigator.vibrate missing (iPhone Safari)
PASS dial: rubber band past the first end (moves a little beyond, stays position 1, returns on release)  overshoot -6.3px, returns within 0.00px
PASS dial: needle is critically damped (travels, monotone, no overshoot, settles < 650ms)  final 274.5, max 274.5, settled at 460ms
PASS dial: label changes by one 140ms drum-slide (out and in), identical every time, nothing special at the abusive end  [[140,"cubic-bezier(0.4, 0, 0.2, 1)"],[140,"cubic-bezier(0.4, 0, 0.2, 1)"]]
PASS dial: no end-position decoration (no extra elements or classes at the abusive end)  {"w":"controlling","cls":"dial","extra":0}
PASS dial: core.js has no special case for the abusive end
PASS dial: no vernier micro-scale
PASS thumb: a vertical swipe starting on the dial (not the handle) scrolls the page  scrollY 0 -> 295
PASS thumb: dragging the handle by touch moves the dial and does not scroll the page  value 6, scrollY 0
PASS tray: Tools button announces a dialog and its state
PASS tray: opens by keyboard, focus moves into it, page behind is inert  {"vis":true,"modal":"true","inSheet":true,"inert":true,"exp":"true","n":9,"bottom":57,"railH":57}
PASS tray: lists the nine tool tags
PASS tray: sits above the rail (rail stays visible and usable), safe-area aware  gap 57.0 vs rail 57.0
PASS tray: bottom padding and rail height use env(safe-area-inset-bottom)
PASS tray: focus is trapped (24 Tab / Shift+Tab presses never leave the sheet and rail)  strays 0
PASS tray: Esc closes it and returns focus to the Tools button  {"hidden":true,"ae":"sh-tools","inert":false}
PASS tray: snaps between peek, half and full  [["half",523],["full",777],["peek",287]]
PASS tray: dragging the grabber down closes it
PASS tray: every tool is also reachable without the sheet and without script (rail link to the kit page, nine tags on the kit page, nine tag links on the cover)  rail→/scale/field-card, kit tags 9, cover chips 9
PASS contents sheet: 'In this chapter' first, then the six movements  ["Contents","In this chapter","The six movements"] 9 sections, 6 movements
PASS contents sheet: one entry per section of the chapter, current movement marked, no edge scrubber  9/9; current: 1Why weigh at all8 chapters
PASS contents sheet: choosing a section closes it and scrolls there
PASS theme: phone setting wins (light → Paper, dark → Night)  light rgb(237, 240, 242), dark rgb(17, 18, 20)
PASS theme: Paper is the default when the phone gives no preference  rgb(237, 240, 242)
PASS theme: ?theme=paper and ?theme=night override the phone setting  dark+paper rgb(237, 240, 242), light+night rgb(17, 18, 20)
PASS theme: meta theme-color follows (media pair by default, single value when overridden)  ["#edf0f2|(prefers-color-scheme: light)","#111214|(prefers-color-scheme: dark)"] ["#111214|","#111214|"]
PASS settings: Night button sets the theme, the address (?theme=night), the pressed state and theme-color  {"th":"night","url":"?theme=night","tc":"#111214"}
PASS settings: internal links carry the choice to the next page  /scale/when-weighing-stops?theme=night
PASS theme change: circular View Transition reveal growing from the tap point  clip circle starts at 335,380 (tap at 335,381), 520ms
PASS settings: A+ twice and Roomy enlarge text and spacing, carried in the address  [20.16,1.7799999999999998,"?theme=night&size=2&space=2"]
PASS settings: largest text still has no horizontal overflow
PASS settings: changing everything stored nothing (no storage/cookie/IndexedDB calls)  []
PASS theme change under reduced motion: instant swap, no view transition  {"svt":0,"bg":"rgb(17, 18, 20)"}
PASS discreet (?discreet): plain title "Notes", painted plate gone, neutral grey, no grain  {"title":"Notes","plate":"none","grey":true,"bgi":"none","acc":"#444"}
PASS more contrast (?contrast=more): secondary ink and edges become full ink, grain off  {"ink":"#15181c","ink2":"#15181c","edge":"#15181c","bgi":"none"}
PASS prefers-contrast: more is honoured without any setting (designed, grain off)
PASS forced-colors: designed (grain off, rail items and dial handle drawn with borders, no overflow)  {"bgi":"none","rbBorder":"1px","handle":"3px","over":true}
PASS quiet register: no animations running, no transitions, no grain on content-note chapters and the crisis page  quiet1 anims=0 quiet2 anims=0 crisis anims=0
PASS quiet register: larger text than a normal chapter  19.2/19.2/19.2 vs 17
PASS quiet register: Find help first (first rail item and a bar above the opener)
PASS cross-document view transition runs chapter → chapter  true
PASS no view transition into or out of the content-note chapters and the crisis page  to quiet false, to crisis false, from quiet false
PASS no view transition under reduced motion  false
PASS view transition: the chapter number and title are named so they carry across  vt-num,vt-title
PASS no horizontal overflow at 360, 390, 430 and 1440 on all 14 page types
PASS nothing stuck at opacity 0 after scrolling the whole page
PASS no console or page errors on any page at any width (the analytics beacon is blocked by the test, as it cannot load on localhost)
PASS the last line of the page is never under the rail  {"fb":787.3125,"lb":759.3125,"rail":787}
PASS no third-party hosts contacted on any page (the sanctioned Cloudflare beacon excluded)  hosts: localhost:8765, static.cloudflareinsights.com
PASS no localStorage/sessionStorage/cookie/IndexedDB/service worker use at runtime, even after using every control  []
PASS no storage API is even named in core.js or head.js
PASS no page references a third-party asset
PASS no device-orientation sensor, no SVG lighting filter, no feTurbulence anywhere
PASS firewall: no score, streak, points, percentage or celebration in any rail or sheet text
PASS firewall: the movement strip is orientation only (six segments, one marked, none filled)
PASS firewall: no pre-ticked checkbox on any page
PASS weight budget (failing guard): cover <= 90 KB, kit <= 80 KB, every chapter and reference page <= 70 KB of HTML  max chapter 67.6 KB, cover 63.2 KB, kit 46.7 KB
PASS footer 'This page weighs N KB' is the measured size of that page  73 pages
PASS grain: one pre-rendered tile, ~1.5 KB (PNG bytes)  1196 bytes (the build injects GRAIN_URL)
PASS all.html is exempt from the budget (whole book inline for saving offline)  830 KB
PASS colophon: the weight line opens a plain receipt (page size, font sizes, hosts, data stored: none, generated at build)  This page weighs 46 KB
PASS colophon: no offline-cache line (there is no offline cache)
PASS colophon receipt: serrated edge made with a CSS mask  conic-gradient(from -45deg at 50% 100%, rgba(0, 0, 0, 0), rg
PASS colophon receipt: system monospace stack (no extra font download)
PASS prefetch: only the next chapter, never help pages, never from quiet pages  62 prefetch links in total
PASS material: scroll-driven metal sheen lives inside @supports (animation-timeline)
PASS material: sheen runs on plate/bezel/eyelets where supported, static (50% highlight) otherwise  {"plate":"0%","an":"sheen","tl":"scroll(root)","support":true}
PASS material: sheen position changes with scroll  0% → 10.698%
PASS material: hairline specimen plate around the short answer (and pull-quotes)
PASS tag: eyelet, perforation, When, Ask yourself, and a 44px Copy this card button  {"hole":true,"perf":"dashed","when":true,"ask":true,"btn":true,"h":44,"name":"lowercase"}
PASS tag: press transition is 120ms  0.12s transform
PASS tag: label swaps in 2 x 70ms (140ms), status line announces, stamped state set  {"label":"Copied","status":"Card copied. Nothing was saved.","role":"status","stamped":true,"stamp":true} swap anims 1
PASS tag: the card text is copied (name in sentence case, When, Ask yourself)  "One-sentence check\nWhen you’ve raised something hard with them, and later you’re"
PASS tag: 'stamped' resets on reload and nothing is stored
PASS safety gate: ticking a line fills the stop box and says what to do (nothing pre-ticked)  {"on":true,"t":"You ticked a line. Don’t test. Read the box below.","pre":1}
PASS safety gate: nothing is pre-ticked on load
PASS reduced motion: every effect has a designed still replacement (table above)  12 effects
PASS contrast: every token pair in Paper, Night and both Discreet looks meets 4.5:1 for text and 3:1 for non-text (124 pairs)
PASS axe-core: zero violations on all page types in Paper, Night and forced-colors (also with each sheet, the dial table and the colophon open)  72 runs, 0 violations
PASS page text unchanged versus the frozen text (text-diff.py check, then block-by-block: nothing lost, only declared interface strings added)  exit 0
```

## Text unchanged
```
    [1] scripts/book/text-diff.py check against the frozen v5.1 snapshot (whole-page text; differs because the interface around the text changed):
        73 pages compared; reader text differs on 73; HTML differs beyond block wrappers on 73
    [2a block compare vs frozen v5.1 (cover sections added in v5.2 show as new here)] 73 pages; blocks lost: 2; unexplained new blocks: 22
    [2b block compare vs the live default build (the strict gate)] 73 pages; blocks lost: 0; unexplained new blocks: 0
PASS page text unchanged versus the frozen text (text-diff.py check, then block-by-block: nothing lost, only declared interface strings added)  exit 0
```
`text-diff.py check` against the frozen v5.1 snapshot reports all pages differ because the interface around the text changed. The block-level guard (`text-check.py`) is the real test: against the live default build, **0 blocks lost, 0 unexplained new blocks** on all 73 pages (only STRINGS, the seven position names and generated counts are new). Against the older v5.1 snapshot the only differences are builder strings added in the v5.2 pass (doors, Start/Search buttons on the cover), the sources count, and the crisis page Find help bar.

## axe-core
  axe-core 72 runs (page types x themes x forced-colors x open sheets), violations total 0: 72 runs (cover, chapter, quiet, crisis, kit, tool, contents, search, sources, all) in Paper, Night, forced-colors, plus each sheet, the dial table and the colophon open; 0 violations. Real faults it found and I fixed: house seal accessible name did not contain its visible text "NF" (renamed in the built page only), A-/A+ names, and in forced colours the inverted buttons and the house seal were unreadable.

## Contrast table (computed from the live tokens; text >= 4.5, non-text >= 3; grain worst case included)
```
    ok  paper          ink on bg                                #15181c  #edf0f2   15.56  >= 4.5  text
    ok  paper          ink on sf                                #15181c  #f7f9fa   16.86  >= 4.5  text
    ok  paper          ink on sf2                               #15181c  #e0e5e9   14.04  >= 4.5  text
    ok  paper          ink2 on bg                               #454c55  #edf0f2    7.59  >= 4.5  text
    ok  paper          ink2 on sf                               #454c55  #f7f9fa    8.22  >= 4.5  text
    ok  paper          ink2 on sf2                              #454c55  #e0e5e9    6.85  >= 4.5  text
    ok  paper          acc on bg                                #8a5600  #edf0f2    5.38  >= 4.5  text
    ok  paper          acc on sf                                #8a5600  #f7f9fa    5.83  >= 4.5  text
    ok  paper          acc on sf2                               #8a5600  #e0e5e9    4.85  >= 4.5  text
    ok  paper          onacc on acc                             #fff     #8a5600    6.16  >= 4.5  text
    ok  paper          onstop on stop                           #fff     #8f1d2c    8.82  >= 4.5  text
    ok  paper          stopi on bg                              #8f1d2c  #edf0f2    7.71  >= 4.5  text
    ok  paper          stopi on sf                              #8f1d2c  #f7f9fa    8.36  >= 4.5  text
    ok  paper          bg on ink                                #edf0f2  #15181c   15.56  >= 4.5  text
    ok  paper          ink on bg with grain at its worst        #15181c  #e5e8ea   14.47  >= 4.5  text
    ok  paper          ink2 on bg with grain at its worst       #454c55  #e5e8ea    7.06  >= 4.5  text
    ok  paper          acc on bg with grain at its worst        #8a5600  #e5e8ea    5.00  >= 4.5  text
    ok  paper          stopi on bg with grain at its worst      #8f1d2c  #e5e8ea    7.17  >= 4.5  text
    ok  paper          edge on bg                               #6a727b  #edf0f2    4.26  >= 3  non-text
    ok  paper          edge on sf                               #6a727b  #f7f9fa    4.62  >= 3  non-text
    ok  paper          edge on sf2                              #6a727b  #e0e5e9    3.84  >= 3  non-text
    ok  paper          acc on bg (ring, fill)                   #8a5600  #edf0f2    5.38  >= 3  non-text
    ok  paper          acc on sf (ring, fill)                   #8a5600  #f7f9fa    5.83  >= 3  non-text
    ok  paper          acc on sf2 (ring, fill)                  #8a5600  #e0e5e9    4.85  >= 3  non-text
    ok  paper          ramp r1 (min of bg, sf, sf2)             #a67717  bg/sf/sf2   3.14  >= 3  non-text
    ok  paper          ramp r2 (min of bg, sf, sf2)             #996c13  bg/sf/sf2   3.67  >= 3  non-text
    ok  paper          ramp r3 (min of bg, sf, sf2)             #8d620f  bg/sf/sf2   4.26  >= 3  non-text
    ok  paper          ramp r4 (min of bg, sf, sf2)             #80570c  bg/sf/sf2   5.04  >= 3  non-text
    ok  paper          ramp r5 (min of bg, sf, sf2)             #734c08  bg/sf/sf2   5.98  >= 3  non-text
    ok  paper          ramp r6 (min of bg, sf, sf2)             #674204  bg/sf/sf2   7.02  >= 3  non-text
    ok  paper          ramp r7 (min of bg, sf, sf2)             #5a3700  bg/sf/sf2   8.36  >= 3  non-text
    ok  paper          stop fill on rail surface (Leave)        #8f1d2c  #f7f9fa    8.36  >= 3  non-text
    ok  paper          focus ring (ink) on bg                   #15181c  #edf0f2   15.56  >= 3  non-text
    ok  night          ink on bg                                #f2eee5  #111214   16.19  >= 4.5  text
    ok  night          ink on sf                                #f2eee5  #1a1c1f   14.75  >= 4.5  text
    ok  night          ink on sf2                               #f2eee5  #232629   13.14  >= 4.5  text
    ok  night          ink2 on bg                               #bdb8ad  #111214    9.48  >= 4.5  text
    ok  night          ink2 on sf                               #bdb8ad  #1a1c1f    8.64  >= 4.5  text
    ok  night          ink2 on sf2                              #bdb8ad  #232629    7.69  >= 4.5  text
    ok  night          acc on bg                                #f2c230  #111214   11.19  >= 4.5  text
    ok  night          acc on sf                                #f2c230  #1a1c1f   10.19  >= 4.5  text
    ok  night          acc on sf2                               #f2c230  #232629    9.08  >= 4.5  text
    ok  night          onacc on acc                             #17140a  #f2c230   10.99  >= 4.5  text
    ok  night          onstop on stop                           #fff     #c43d2e    5.18  >= 4.5  text
    ok  night          stopi on bg                              #ff9aa2  #111214    9.28  >= 4.5  text
    ok  night          stopi on sf                              #ff9aa2  #1a1c1f    8.45  >= 4.5  text
    ok  night          bg on ink                                #111214  #f2eee5   16.19  >= 4.5  text
    ok  night          ink on bg with grain at its worst        #f2eee5  #191a1c   15.04  >= 4.5  text
    ok  night          ink2 on bg with grain at its worst       #bdb8ad  #191a1c    8.81  >= 4.5  text
    ok  night          acc on bg with grain at its worst        #f2c230  #191a1c   10.39  >= 4.5  text
    ok  night          stopi on bg with grain at its worst      #ff9aa2  #191a1c    8.62  >= 4.5  text
    ok  night          edge on bg                               #7a7e84  #111214    4.59  >= 3  non-text
    ok  night          edge on sf                               #7a7e84  #1a1c1f    4.18  >= 3  non-text
    ok  night          edge on sf2                              #7a7e84  #232629    3.73  >= 3  non-text
    ok  night          acc on bg (ring, fill)                   #f2c230  #111214   11.19  >= 3  non-text
    ok  night          acc on sf (ring, fill)                   #f2c230  #1a1c1f   10.19  >= 3  non-text
    ok  night          acc on sf2 (ring, fill)                  #f2c230  #232629    9.08  >= 3  non-text
    ok  night          ramp r1 (min of bg, sf, sf2)             #94731f  bg/sf/sf2   3.43  >= 3  non-text
    ok  night          ramp r2 (min of bg, sf, sf2)             #a68324  bg/sf/sf2   4.27  >= 3  non-text
    ok  night          ramp r3 (min of bg, sf, sf2)             #b8932a  bg/sf/sf2   5.25  >= 3  non-text
    ok  night          ramp r4 (min of bg, sf, sf2)             #caa22f  bg/sf/sf2   6.32  >= 3  non-text
    ok  night          ramp r5 (min of bg, sf, sf2)             #dbb234  bg/sf/sf2   7.55  >= 3  non-text
    ok  night          ramp r6 (min of bg, sf, sf2)             #edc23a  bg/sf/sf2   8.97  >= 3  non-text
    ok  night          ramp r7 (min of bg, sf, sf2)             #ffd23f  bg/sf/sf2  10.53  >= 3  non-text
    ok  night          stop fill on rail surface (Leave)        #c43d2e  #1a1c1f    3.30  >= 3  non-text
    ok  night          focus ring (ink) on bg                   #f2eee5  #111214   16.19  >= 3  non-text
    ok  discreet-paper ink on bg                                #222     #efefef   13.84  >= 4.5  text
    ok  discreet-paper ink on sf                                #222     #fafafa   15.24  >= 4.5  text
    ok  discreet-paper ink on sf2                               #222     #e2e2e2   12.28  >= 4.5  text
    ok  discreet-paper ink2 on bg                               #4a4a4a  #efefef    7.71  >= 4.5  text
    ok  discreet-paper ink2 on sf                               #4a4a4a  #fafafa    8.49  >= 4.5  text
    ok  discreet-paper ink2 on sf2                              #4a4a4a  #e2e2e2    6.84  >= 4.5  text
    ok  discreet-paper acc on bg                                #444     #efefef    8.47  >= 4.5  text
    ok  discreet-paper acc on sf                                #444     #fafafa    9.33  >= 4.5  text
    ok  discreet-paper acc on sf2                               #444     #e2e2e2    7.52  >= 4.5  text
    ok  discreet-paper onacc on acc                             #fff     #444       9.74  >= 4.5  text
    ok  discreet-paper onstop on stop                           #fff     #8f1d2c    8.82  >= 4.5  text
    ok  discreet-paper stopi on bg                              #8f1d2c  #efefef    7.67  >= 4.5  text
    ok  discreet-paper stopi on sf                              #8f1d2c  #fafafa    8.45  >= 4.5  text
    ok  discreet-paper bg on ink                                #efefef  #222      13.84  >= 4.5  text
    ok  discreet-paper edge on bg                               #6b6b6b  #efefef    4.63  >= 3  non-text
    ok  discreet-paper edge on sf                               #6b6b6b  #fafafa    5.11  >= 3  non-text
    ok  discreet-paper edge on sf2                              #6b6b6b  #e2e2e2    4.11  >= 3  non-text
    ok  discreet-paper acc on bg (ring, fill)                   #444     #efefef    8.47  >= 3  non-text
    ok  discreet-paper acc on sf (ring, fill)                   #444     #fafafa    9.33  >= 3  non-text
    ok  discreet-paper acc on sf2 (ring, fill)                  #444     #e2e2e2    7.52  >= 3  non-text
    ok  discreet-paper ramp r1 (min of bg, sf, sf2)             #7a7a7a  bg/sf/sf2   3.31  >= 3  non-text
    ok  discreet-paper ramp r2 (min of bg, sf, sf2)             #6f6f6f  bg/sf/sf2   3.88  >= 3  non-text
    ok  discreet-paper ramp r3 (min of bg, sf, sf2)             #646464  bg/sf/sf2   4.57  >= 3  non-text
    ok  discreet-paper ramp r4 (min of bg, sf, sf2)             #595959  bg/sf/sf2   5.41  >= 3  non-text
    ok  discreet-paper ramp r5 (min of bg, sf, sf2)             #4e4e4e  bg/sf/sf2   6.42  >= 3  non-text
    ok  discreet-paper ramp r6 (min of bg, sf, sf2)             #434343  bg/sf/sf2   7.64  >= 3  non-text
    ok  discreet-paper ramp r7 (min of bg, sf, sf2)             #383838  bg/sf/sf2   9.05  >= 3  non-text
    ok  discreet-paper stop fill on rail surface (Leave)        #8f1d2c  #fafafa    8.45  >= 3  non-text
    ok  discreet-paper focus ring (ink) on bg                   #222     #efefef   13.84  >= 3  non-text
    ok  discreet-night ink on bg                                #e6e6e6  #161616   14.50  >= 4.5  text
    ok  discreet-night ink on sf                                #e6e6e6  #1e1e1e   13.36  >= 4.5  text
    ok  discreet-night ink on sf2                               #e6e6e6  #282828   11.81  >= 4.5  text
    ok  discreet-night ink2 on bg                               #b4b4b4  #161616    8.73  >= 4.5  text
    ok  discreet-night ink2 on sf                               #b4b4b4  #1e1e1e    8.04  >= 4.5  text
    ok  discreet-night ink2 on sf2                              #b4b4b4  #282828    7.11  >= 4.5  text
    ok  discreet-night acc on bg                                #cfcfcf  #161616   11.62  >= 4.5  text
    ok  discreet-night acc on sf                                #cfcfcf  #1e1e1e   10.70  >= 4.5  text
    ok  discreet-night acc on sf2                               #cfcfcf  #282828    9.46  >= 4.5  text
    ok  discreet-night onacc on acc                             #111     #cfcfcf   12.12  >= 4.5  text
    ok  discreet-night onstop on stop                           #fff     #c43d2e    5.18  >= 4.5  text
    ok  discreet-night stopi on bg                              #ff9aa2  #161616    8.96  >= 4.5  text
    ok  discreet-night stopi on sf                              #ff9aa2  #1e1e1e    8.25  >= 4.5  text
    ok  discreet-night bg on ink                                #161616  #e6e6e6   14.50  >= 4.5  text
    ok  discreet-night edge on bg                               #808080  #161616    4.58  >= 3  non-text
    ok  discreet-night edge on sf                               #808080  #1e1e1e    4.22  >= 3  non-text
    ok  discreet-night edge on sf2                              #808080  #282828    3.73  >= 3  non-text
    ok  discreet-night acc on bg (ring, fill)                   #cfcfcf  #161616   11.62  >= 3  non-text
    ok  discreet-night acc on sf (ring, fill)                   #cfcfcf  #1e1e1e   10.70  >= 3  non-text
    ok  discreet-night acc on sf2 (ring, fill)                  #cfcfcf  #282828    9.46  >= 3  non-text
    ok  discreet-night ramp r1 (min of bg, sf, sf2)             #808080  bg/sf/sf2   3.73  >= 3  non-text
    ok  discreet-night ramp r2 (min of bg, sf, sf2)             #8d8d8d  bg/sf/sf2   4.44  >= 3  non-text
    ok  discreet-night ramp r3 (min of bg, sf, sf2)             #9a9a9a  bg/sf/sf2   5.24  >= 3  non-text
    ok  discreet-night ramp r4 (min of bg, sf, sf2)             #a7a7a7  bg/sf/sf2   6.13  >= 3  non-text
    ok  discreet-night ramp r5 (min of bg, sf, sf2)             #b4b4b4  bg/sf/sf2   7.11  >= 3  non-text
    ok  discreet-night ramp r6 (min of bg, sf, sf2)             #c1c1c1  bg/sf/sf2   8.19  >= 3  non-text
    ok  discreet-night ramp r7 (min of bg, sf, sf2)             #cecece  bg/sf/sf2   9.37  >= 3  non-text
    ok  discreet-night stop fill on rail surface (Leave)        #c43d2e  #1e1e1e    3.22  >= 3  non-text
    ok  discreet-night focus ring (ink) on bg                   #e6e6e6  #161616   14.50  >= 3  non-text
```

## Reduced-motion table
```
    ok   cover plate develops once (560ms, opacity and filter only) | develop 0.56s | none opacity 1
    ok   dial needle: critically damped spring | starts moving (frame 1 at 62 of 275) | jumps (275 = 275)
    ok   dial label: 140ms drum-slide | animated (2 x 140ms) | text replaced, 0 animations
    ok   dial handle: hairline shadow widens while held | 0.12s | 0s
    ok   metal sheen on plate, bezel and eyelets (scroll-driven) | sheen | none
    ok   sheet opens (22px rise and fade, 220ms) | up 0.22s | none 0s
    ok   theme change: circular reveal from the tap point | 1 view transition | 0 view transitions (instant)
    ok   page to page: number and title carry (cross-document view transition) | true | false
    ok   tag 'Copy this card' press (120ms) | 0.12s | 0s
    ok   tag label swap (2 x 70ms) and stamp | 2 animations | 0 animations (text replaced)
    ok   safety gate: stop box fills (quiet register has none; reduced motion none) | quiet page: 0s | 0s
    ok   running animations on a normal chapter at rest | 2 | 0
```

## Screenshots (design/scale-v7/shots/, 390x844 @2x, paper-* and night-*)
cover, opener, opener-quiet, crisis, tag (after pressing Copy), kit, tools-tray, contents-sheet, dial-1-rude, dial-4-unkind, dial-7-abusive, settings, colophon. I read cover (both themes), opener (both), quiet opener, crisis, tag, kit, tools tray, contents sheet, dial at 4 and 7, settings, colophon.
Faults I saw and fixed: cover safety notice cut by the rail (plate and dial shortened; arc sweep reduced); Display button overlapping the title on quiet/crisis pages (moved into a flow row); Display chip over the painting (flagged by design-gates; now beside the title, icon only); tag notches not reaching the dashed line (rule now spans the card); copy stamp colliding with the tool name (moved bottom right); empty status line adding space (collapsed but kept for screen readers); colophon heading rendering at default h2 size; byline starting a line with a dot (dot hidden when wrapped); doors heading touching the notice; sheet close button focus ring clipped; Find help bar under the catalogue seal; tray focus not wrapping to the rail (fixed-position items were filtered out); more.
Later parts should still look at: nothing was checked on a real phone, only Chromium at phone size.

## Not done, and why
* No real-device check (iPhone cross-document transitions, haptics, safe-area on a physical notch): only headless Chromium here. Guards test with the feature on and off where possible.
* The analytics beacon cannot load in this sandbox, so it is blocked in the tests (its CORS error on localhost is ignored by name).
* design-gates WARNs left as is: inline links under 40px tall inside paragraphs (text links, not controls), 7-8 corner radii and 8 shadows (sheets, tags, plates, dial), "5 font families" (Literata, Bricolage, the two size-matched fallbacks, system monospace for the receipt), low focal dominance (the readings are text pages). No fix attempted.
* Thermal epigraphs, lens slips, interludes, stub tile, receipts animation, gradient scene: not built (later parts).

## For the owner to decide
1. **Beacon vs "hosts contacted: none".** CLAUDE.md requires the Cloudflare beacon on every deployed page, so "none" would be untrue. The colophon says: "none, except an anonymous visit counter (no cookies, nothing about you)". Keep that wording, or remove the beacon (needs your yes).
2. **Shared files and the budget.** The budgets (70/90/80 KB) cannot be met with everything inline: the catalogue seal menu alone is about 18 KB of every page (its HTML, CSS, JS) and cannot be changed from this book. First visit totals (HTML + css + js, fonts excluded) are cover 113.5 KB and a median chapter 97 KB; every later page costs only its HTML (median about 45 KB). Confirm "HTML only, shared files cached" is the intended meaning, or tell me to trim features instead.
3. **Search index** is now a same-origin file (55 KB) rather than inline; the search page needs that file (no longer works when the page alone is saved offline; all.html remains the offline copy).
4. **Faux italic.** With no italic file, emphasis is the browser's synthetic slant (used heavily in scenes and pull-quotes). Alternative: weight 600 instead.
5. **Catalogue seal** now scrolls away (absolute, top right) instead of floating; the house menu's own panel texture uses an SVG noise filter (house code, not ours).
6. "Just the steps" and the discreet toggle moved into the Display sheet. The old "N of M checked" count on recall quizzes was dropped as too close to scoring; say if you want it back.
7. The contents section on the cover is now six collapsed movements (was a long open list). The 360x740 phone pushes the end of the safety notice under the rail (Start is still visible).
8. Movement names are written "Movement I" (sentence case) rather than "MOVEMENT I".
