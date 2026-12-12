# The Silence: design pass (12 December 2026)

Design only; text frozen; nothing deployed. Build: `library/_undeployed/silence-v5/` from `design/silence-v1/skin.py`. The reader's partner may see the screen, so the stance outranks any skill: draw no eye, Leave first and instant, keep nothing typed, red for safety only, steady and adult.

## Ten findings, worst first (critique and audit of the v5 build before this pass)

1. **Leave was fifth in the tab order on all 85 pages, and a dead button with scripts off.**
2. **The top bar overflowed at 375px** (about 400px of controls).
3. **The house seal is glossy red with a glow and idle pulse**: it breaks "red only for safety".
4. **The index opened on a large AI-style cover** (sad man, capitals) that names the subject across a room.
5. **Headlines ran to 2.75rem** with a caps subtitle.
6. **13 duplicate ids on the one-page book**; links jumped to the wrong chapter.
7. **The font subset lacked $, é, ü, æ, ©**: Georgia fallback mid-sentence.
8. **Wrong or hidden labels**: sheet titles never shown; "Decoder" jargon; warnings defaulting to "Be careful here".
9. **Printed sheets carried the browser's header and footer**: the title and URL, on paper that might be found.
10. **Smaller:** a loud search placeholder; three thick side stripes per page; blur transitions; counts disagreeing (75, 77, 81); a red share card; search silent with scripts off; a 70-character measure.

## Three directions

**A. Slate, finished (refinement).** v4 slate palette and Source Serif; fix bar, ids, glyphs, labels; smaller scale. Motion: house only. Interactions: Leave first; Copy feedback.

**B. Low voice (departure in hierarchy and behaviour).** Same slate paper; the page drops its voice: headlines near 2rem, no capitals, no picture at the top. One mark: the whole-rest (the music sign for a full bar of silence) under the title and at each chapter's end, in the part's cool ink. Flat grey seal. One 34rem column; the index opens with "Start where you are" doors. Motion: none at rest; .98 press scale if allowed. Interactions: Leave as a real first link; situation doors; print a sheet alone without the book's name; spoken Copy confirmation.

**C. Night kitchen (bold).** Dark-first, lamp-lit amber on near-black from the cover's world; large typographic cover. Interactions: dim toggle; chapter fades; a lamp that brightens on scroll.

Dropped early: **Testimony** (numbered paragraphs): too close to At Will, and reads like cross-examination.

## Steelman and scores (1–5)

| | Fit | Distinct | Legibility/a11y | Interactions | Risk (5 = safe) | Total |
|---|---|---|---|---|---|---|
| A Slate, finished | 3 | 3 | 4 | 2 | 5 | 17 |
| B Low voice | 5 | 4 | 5 | 5 | 4 | **23** |
| C Night kitchen | 2 | 2 | 3 | 3 | 2 | 12 |

- **A.** Best case: nothing new can break. Critic: no idea; forgettable beside its siblings; the loud cover stays.
- **B.** Best case: the look says the book's argument (men who go quiet) without naming the subject, and every feature serves safety. Critic: quiet can read as unfinished; the rest is a private joke. Answer: it reads as a plain rule to anyone who doesn't know the sign. Risk 4: print-alone depends on browsers.
- **C.** Best case: most memorable. Critic: Loop and Long After own the night; lamp light tips into melodrama; dim amber fails AA; a dim toggle needs banned storage.

**Pick: B, Low voice.** The only direction where the look and the safety work are the same thing. It keeps A's verified palette and takes C's one point: dark follows the device, with no toggle to store.

## What was built

- **Type:** Source Serif 4 from the repo (OFL, licence in `design/silence-v1/f/`). Base subset kept (20 KB, preloaded); an "ext" file per style (52/45 KB, from the Fractal² fonts) adds $, accents and rarer marks by unicode-range, on 7 of 85 pages. © left out so the footer doesn't pull 52 KB everywhere. Body 18px (17 small, 19 wide), 1.65 leading, 34rem, h1 1.6–2rem.
- **Colour:** slate #edeef0 / night #14171a; ten cool part inks from v4. Red (#a3342b; #c03c31 in the dark for a 3:1 edge) only for Leave, call-now and safety links. Grey seal.
- **Layout:** typographic head with the rest; safety line; six doors; search; contents; updates; cover small and lazy at the foot.
- **Blocks:** no stripes over 1px; replies get a hairline, no jargon label; warnings show their own label; sheets dashed, with their real title.
- **Motion:** none at rest; transitions and seal idle off; 2px progress bar. **Print:** black on white, URLs printed, ruled writing lines on sheets.

### Interactive features (no storage; nothing typed is kept)

| Feature | With scripts on | With scripts off |
|---|---|---|
| Leave, first on every page | Blanks the page and replaces it, as the book's text says; Escape twice works too | A real link to the National Weather Service |
| Situation doors on the index | Links into the router chapter's six sections | Same, no script needed |
| Print this sheet | Prints that sheet alone, no margins, title blanked, so the paper carries no book name or address | The whole page prints; each sheet starts on its own page with ruled lines |
| Copy a reply | Copies and announces "Reply copied." to screen readers | No button; the text is there to copy by hand |
| Search | Works in the page, sends and saves nothing | A note says search needs scripts and links the contents page |
| Discreet mode, progress bar | Kept from the shell | Hidden |

Not built on purpose: fill-in fields (typed text could be found), a dim toggle (needs storage), a clipboard warning (names the danger on screen).

### Engine (both off by default)

`scripts/book/build_book.py` gained `SEARCH_NOSCRIPT` (a search note for scripts off) and `ALL_UNIQUE_IDS` (slug-prefixed heading ids on the one-page book). Long After proof: "PROOF OK: 108 files identical", then restored. At Will, Slow Take and Loop rebuilt with no git change.

## Skill or lens | What it found | What changed

| Skill or lens | What it found | What changed |
|---|---|---|
| impeccable critique | Findings 3–5, 8, 10 | Direction B |
| impeccable audit | Findings 1, 2, 6, contrast | Leave first, bar fits, unique ids |
| impeccable detect (no config) | 24 findings on 6 pages | 2 kinds left: house seal glow (house CSS, overridden) and the frozen scene label |
| typeset | Missing glyphs, 2.75rem h1, 70-char measure | Range-split fonts, smaller scale, 34rem |
| layout | Picture before purpose | Doors first, cover at the foot |
| colorize | Red used for decoration (seal, og) | Red for safety only; grey seal; slate og |
| animate / improve-animations / find-animation-opportunities | Seal pulse, blur transitions | All removed; one press scale |
| animation-vocabulary | Named what was left | Press feedback only, 100ms |
| delight | Where kindness fits | Spoken Copy confirmation; nothing playful |
| quieter | Caps, size, cover, placeholder | All lowered |
| bolder | B risked being bland | The rest mark as the one idea |
| clarify | Jargon and wrong labels | Labels from the source |
| distill | Boxes and stripes | Rules and space |
| harden | Leave and search with scripts off; print leaks | Link Leave, noscript note, print-alone |
| adapt | 375px overflow | Icon Search at 420px, compact bar at 350px, 44px targets |
| optimize | Cover at high priority, 61 KB | Lazy at the foot; og.png 104 → 14 KB |
| polish / craft-floor | Count mismatch, sheet titles | Index states 77 = 75 + 2; titles shown |
| design-director | Siblings own the night and the paperwork | Picked B |
| frontend-design | Generic "sad man" cover | Typographic head |
| cognitive-design | A frightened reader needs one next step | Doors by situation |
| better-accessibility | Tab order, live region, forced colours | Fixed; forced-colours fallbacks |
| apple-design | Restraint, one control per job | Flat seal, one red |
| emil-design-eng | Press feel | .98 scale, no bounce |
| information-architecture | Router chapter already sorts by situation | Surfaced it as doors |
| no-ai-slop | Side stripes, glow, cover | Removed |
| gsap-core | Not used | Would add a library; banned and unneeded |
| ui-designer, visual-storyteller, brand-guardian | Applied by me; no agents started (brief) | Seal and og brought into line |
| ux-researcher | The over-the-shoulder reader | Placeholder, cover, print leak |
| frontend-developer, mobile-developer | Scripts off, 375px | Link Leave, compact bar |
| impeccable-finish-reviewer | Final pass | Detector, check-build and contrast re-run |
| Artlist, Suno | Not used | New media would draw the eye |
| Claude Docs | Not used | The deliverable is this file |
| Netlify | Not used | Nothing is deployed |
| dataviz | Not used | No charts |
| sequential thinking | Not used as a tool | Planning done in the steps above |

## Results

- **Contrast** (`check-contrast.py`, now also Leave edge, focus ring, hairlines, seal, placeholder, rest marks): 136 pairs, 0 fail. Tightest: dark Leave edge on panel, 3.10.
- **Pipeline** (`--fast`): exit 0, "fast run complete". Manifest 0 disagreements; beacon on every page; 83 pages pass findability; credit gate passed.
- **Built-page checks** (`design/silence-v1/check-build.py`): 85 pages pass (storage, outside requests, ids, Leave first, headings, landmarks, labels, motion and focus). The old build failed 98.
- **Page weight, before → after (bytes, gzip):** index.html 97,018 → 101,819 (23.5 → 24.5 KB), but the index no longer loads the 61 KB cover up front. being-managed.html 77,639 → 81,460 (21.8 → 22.4 KB). your-safety-plan.html 85,944 → 89,765 (23.9 → 24.6 KB). Fonts: the preload is unchanged at 20 KB; 7 pages add the 52 KB ext file.

## Still needs a real browser

No browser was run in this pass.

- Bar with the seal at 320, 375 and 1440px.
- Index, a chapter, contents, search, your-safety-plan and all.html, in light and dark.
- Print this sheet in Chrome, Safari and Firefox: does `@page{margin:0}` drop the header and footer, and does iOS restore the title.
- Leave with scripts off reaching weather.gov.
- Sheet labels where `:has()` is missing.
- Forced colours, reduced motion, axe.
- VoiceOver and TalkBack for the Copy announcement.
- How the rest mark renders.
- Discreet mode.
- Owner's call: the cover moved to the foot of the index.

## Skills sweep (12 December 2026)

The design-stage audit found ten installed design skills and seven impeccable commands never run on this book. Each was read and run below. The stance outranks every skill: draw no eye, keep nothing typed or findable. No browser here, so every check is structural. Rebuilt with `pipeline.sh --book silence --fast` (exit 0, "fast run complete"); contrast 0 failures; check-build 85/85.

| Skill | What it found | What changed (or why nothing) |
|---|---|---|
| refactoring-ui | Diagnostic 7 of 8 (score 9): greyscale is the design, one 34rem column, labels quieter than text, no shadows. Gap: 33 of 128 px spacing values off the 4/8 scale (14, 10, 6px inside controls) | Nothing: the compact bar at 350px was fitted by arithmetic; snap it with a screenshot |
| taste-skill | Its rules (a hero entrance, photographs, hover lifts, a dealt moment per page) are the opposite of "draw no eye". Copy-lint on the index: 2 FAIL ("leverage"; virtue words 7 times), 1 WARN; every hit is in a chapter title or question ("The children as leverage" is literal) | Nothing: stance wins; text frozen |
| ui-ux-pro-max | `--design-system` proposed a testimonials carousel and Google Fonts by CDN: rejected. Domain searches: focus not obscured (already met: scroll padding top 72px, bottom 88px), destructive actions (none here: nothing typed to lose) | Nothing beyond the rows below |
| ux-heuristics | Score 9 of 10. Doors by situation, Leave first, print announced, search note with scripts off. The open item is the owner's: "Copy a reply" leaves the reply in clipboard history (audit decision 2) | Nothing; still the owner's call |
| web-accessibility | Passes structurally: lang, labels, live region, 44px targets, Help on 85/85 pages, focus not obscured, forced-colours fallbacks. Hover colour changes are not gated to fine pointers (colour only, no motion) | Nothing |
| web-design-guidelines | The Vercel checklist, fetched and run over 85 pages. **Most useful finding for this book:** both search boxes had spellcheck on, and an enhanced spellchecker (Chrome, Edge) sends what is typed to its maker's servers, under "Nothing you type leaves this page". The search page's own box also carried `name="q"`, so Enter with scripts off put his words in the address and the server's log. 7 "..." are quotation cuts inside chapter text | `spellcheck="false"` on the index box; new engine switch `SEARCH_SEALED` (search page box: no name, no spellcheck). The placeholder is an instruction, not an example, so it keeps no "…" |
| review-animations | The pass had turned off the house's view-transition blur, but not its dark veil: in browsers without view transitions a near-black veil faded over the slate page on every link, and the link waited 190ms. A flash at each tap is what this book must not do. Press: 100ms scale .98, fine | Veil hidden; new engine switch `HOUSE_VEIL = False` drops the wait. Then **Approve** |
| web-perf | No trace tools. Static: index 24.6 KB gzip, one 20 KB font preload, cover lazy at the foot, ext fonts on 7 pages only. The 190ms link wait was the one avoidable delay | Fixed with `HOUSE_VEIL` |
| ponytail-review | Lean. Its print-one script and live region repeat in three or four skins; moving them is an engine change | Nothing cut |
| pick-ui-library | No library, as expected: Print-alone and the Copy announcement are about 20 lines; the list's picks are React packages | None |
| prototype | Would build three versions of the index doors (plain list, two columns, a single question that opens the six) behind the picker; needs a browser | Not run |
| webapp-testing | Needs Playwright and Chromium: Leave first, print-alone in three engines, search with scripts off (no `?q=` now), the Copy announcement, 320 and 375px | Not run. `node --check` passes on every inline script |
| gsap-frameworks | No framework, no library (no-CDN rule) | Not used |
| gsap-performance | Nothing moves at rest | Not used |
| gsap-plugins | Text and SVG effects would draw the eye | Not used |
| gsap-react | No React | Not used |
| gsap-scrolltrigger | Scroll-driven motion would draw the eye | Not used |
| gsap-timeline | No sequenced motion | Not used |
| gsap-utils | No library to use it with | Not used |
| impeccable shape | The brief exists (three directions, a dropped fourth, steelman); nobody to interview in this run | Read, not run |
| impeccable onboard | First value is the six doors and the short answer; How to use this book explains Leave and Escape. A tour would be one more thing on screen | Nothing |
| impeccable overdrive | Needs proposals, the owner's pick and a browser. In this book "extraordinary" can only be invisible: instant Leave, instant page change, nothing kept | No spectacle; the veil fix is the invisible kind |
| impeccable init | The repo's PRODUCT.md is the Pattern Decoder's; this book's truth is BOOKS.md and the decision log | Not written: needs the owner's answers |
| impeccable document | DESIGN.md would duplicate the palette in `skin.py` that `check-contrast.py` reads | Not written |
| impeccable extract | Shared patterns listed in the audit; extraction is an engine change | Listed, not extracted |
| impeccable live | Needs a browser and a dev server | Not run |

**Still needs a browser:** page changes in Safari 16 and Firefox (no flash, no wait); search with scripts off (Enter does nothing harmful); spellcheck underlines gone in both boxes.
