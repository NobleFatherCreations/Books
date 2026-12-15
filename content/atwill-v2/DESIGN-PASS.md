# At Will: design pass (12 December 2026)

Design only. Skin: `design/atwill-v1/skin.py`; build: `library/_undeployed/atwill-v5/` (not deployed).

## Ten findings, worst first (critique and audit of the A8 build)

1. **Invisible headings.** "The eight parts" on the contents page and all 83 chapter headings on the one-page book were white on light paper (about 1.04:1).
2. **Leave was fifth in the tab order** (after skip link, title, Search, Help) and every Leave was a button that did nothing with scripts off.
3. **The bar overflowed at 375px**: about 394px of non-wrapping controls.
4. **Three type families, wrong glyphs.** Bricolage ExtraBold (The Weighing's face, 39 KB, preloaded), Spectral, Plex Mono. The Spectral subsets had no "$" (223 uses on 36 pages) and no accented letters, so prices fell back to Georgia mid-sentence.
5. **Not distinct.** Paper #f6f2ea sat beside Slow Take's #f3ede0 and Loop's #f5f1e8; dark #0f1622 beside Loop's #0e1116. Navy and gold read like an employment-law firm's ad.
6. **Loud across a break room.** A navy band with a 3rem white headline filled the phone screen; the short answer started below the fold.
7. **Card soup.** Summary, scene, decoder (cards inside a card), try, sheet and short answer were all boxes, four with coloured side stripes (the detector flagged five side-tabs and a border-accent).
8. **Label noise.** About six tracked-caps mono labels per chapter, three of them repeating the heading beneath; an eyebrow kicker over the cover title.
9. **Scripts styled as decoration.** 27 messages to send were italic pull quotes with no Copy, and their [bracket] blanks were not marked.
10. **Sheets you couldn't use on a phone.** 19 sheets, 130 blanks, underscores only, though the book tells readers to email entries to themselves.

Also: the house seal idled on a loop; og.png said "47 chapters" (there are 80).

## Three directions

**A. The working file, re-filed (refinement).** Keep A8: navy band, brass, Spectral; drop Bricolage, fix the defects, quiet the labels.

**B. Your copy (bold departure).** The page is plain office paper with navy-black ink: from across a room it looks like a work memo. Each chapter head is a memo head: the part as a typed field, the title, the reader's question on a "Re:" line, then a double form-header rule carrying the part's folder-tab colour. Two voices: the book's explanation is ink on white; everything that is the reader's own to take away (a message to send, the one move, a sheet) sits on a faint carbon-blue sheet and gets a tool. Type: Spectral for everything read, Plex Mono only for typed fields. Colour: one ink, one carbon blue, part tabs, and red only for safety. Layout: rules and space instead of boxes. Motion: none unasked; 180ms answer fade and a press scale under no-preference only. Features: Copy on every message, fill-in sheets, a Leave link that works with scripts off.

**C. The time card (bold).** A punch-clock grid, mono-forward.

## Steelman and scores (1–5)

| | Fit | Distinct | Legible/AA | Useful interactions | Risk (5 = low) | Total |
|---|---|---|---|---|---|---|
| A | 4 | 2 | 4 | 2 | 5 | 17 |
| B | 5 | 4 | 5 | 5 | 4 | 23 |
| C | 2 | 5 | 3 | 2 | 2 | 14 |

- **Award jury.** A is forgettable; C is a costume. B's one idea does work: the carbon sheet says "this part is yours", and the tools follow.
- **Frightened, tired reader on a cracked phone.** A's band shouts; C feels like being watched. B looks like nothing on a work screen, puts the answer near the top, and lets them copy or fill without retyping.
- **Accessibility auditor.** B removes the white-on-paper headings, puts Leave first, uses real inputs with labels and two families at text sizes, and scores 100 of 100 contrast pairs. C's mono body text fails comfort; A keeps the band.
- **Performance engineer.** B drops the 39 KB display face (preloads 52 → 27 KB) for about 6 KB more HTML per page.
- **The book's stance.** The time clock is the instrument of control the book describes, and "punch in" is game-like: C fails. B is "orderly rather than cold": it hands power back to the reader without dressing harm up.

**Pick: B, with A's part tabs** (one colour per part, Part VI moved from oxblood to indigo so red means safety only) **and navy kept as the dark-mode ground.**

## What was built

- **Type scale.** Body 18/19px Spectral, line 1.62, 66ch. Title 600 weight, clamp 30–44px (cover 48–84px). Section heads 23px. Labels are Plex Mono 13px in sentence case. Spectral now loads in two halves per style by `unicode-range`: the small subset for plain text, a fuller file only on pages that use "$", "~" or accented letters.
- **Colour.** Light: paper #fcfcfb, ink #141c2e, secondary #4b5568, carbon #edf1fc, carbon-blue ink #2443b0, red #a32d2a. Dark: navy #0f1729, ink #e9edf4, carbon #17264b, blue #a9bdff, red #ff9d95. Forced-colours fallbacks for the rule and masked icons.
- **Bar.** Paper, one hairline. Leave is first in the page, drawn at the right in red. Search becomes an icon under 400px. The house seal sits in the bar, still.
- **Cover/index.** Title beside the cover image, "Re:" line, double rule, safety line in a red-bordered box, situations as a ruled list, search, contents with folder tabs.
- **Chapter.** Memo head; short answer with a run-in label; ruled summary (its "One move" line becomes a carbon slip); scene set in from a hairline; decoder as three typed fields, reply on carbon; check-yourself as numbered rows with Show/Hide; try on carbon; warnings red; bridges with a signpost; tables, sources and next ruled.
- **Contents, search, one-page book.** Headings now ink. Numbered chapter rows in the part's colour. Results ruled.
- **Safety page.** Three red tiles before anything else: 911, call 988, text 988 (new).
- **Print.** Black on white, URLs printed, answers open, each sheet on its own page.

### Interactive features (no storage; nothing leaves the page)

1. **Copy on every message to send** (27 scripts plus decoder replies), outer quotes stripped. [Bracket] blanks are marked in blue so they get filled in. A status line announces the copy; the button hides where the clipboard isn't available.
2. **Fill-in sheets.** Each blank becomes a labelled field (44px), with "Copy as text" (ready for a personal email), "Print this sheet" and "Clear". A note says nothing is saved or sent.
3. **Leave that always works.** With scripts, it blanks the page as before. Without them, it is a plain link to weather.gov, opened in place of the page.

**Scripts off:** all text shows. Sheets print with underscore blanks, there are no Copy buttons, and Leave still leaves. Just the steps and Discreet mode are hidden, as before.

## Skill or lens | What it found | What changed

| Skill or lens | What it found | What changed |
|---|---|---|
| impeccable critique | Findings 4–10 | Direction B |
| impeccable audit | Findings 1–3, contrast, tab order | Headings inked, Leave first, bar fits |
| impeccable detect (no config) | 7 anti-patterns | 1 left (house seal glow, house CSS) |
| impeccable new-work / concept seed | Ran without network: one index, no challengers | Brief's steelman decided |
| typeset | 3 families, missing $ and accents | 2 families, range-split Spectral |
| layout | Band pushed answer below fold | Paper memo head, short answer high |
| colorize | Palette near Slow Take and Loop | Office white, carbon blue, red for safety only |
| animate / improve-animations / find-animation-opportunities | Seal idle loop | Loop off; 180ms answer fade, press scale, all off under reduced motion |
| animation-vocabulary | Named the fade and scale | Durations kept under 200ms |
| delight | Copy feedback | "Copied" for 2s, no confetti |
| quieter | Labels, kicker, card borders | Sentence-case labels, boxes only for action or safety |
| bolder | Refinement alone was forgettable | Carbon sheet idea |
| clarify | Duplicate headings | Labels dropped where the heading says it |
| distill | Six boxed block types | Rules and space |
| harden | Leave dead with JS off, search dead with JS off | Leave fixed; search logged below |
| adapt | 375px overflow, tap targets | Bar compaction, 44px minimum everywhere |
| optimize | 39 KB display face preloaded | Dropped; comments stripped from page CSS |
| polish / craft-floor | og.png stale, dark tab contrast | New share card; dark tabs forced over inline style |
| design-director | Distinctness against sibling books | B chosen |
| frontend-design | Generic law-firm look | Memo and carbon as the one idea |
| cognitive-design | Stressed reader needs one next step | Carbon marks what to do |
| better-accessibility | Tab order, labels, live region | Leave first, labelled inputs, polite status |
| apple-design | Restraint | One accent family per job |
| emil-design-eng | Press feedback | Scale .97, no bounce |
| information-architecture | Contents and router fine | Kept; tabs show the part |
| no-ai-slop | Side stripes, eyebrow, glow | Removed (glow is house) |
| gsap-core | Not used | Would mean adding a library; CSS covers it |
| ui-designer, visual-storyteller, brand-guardian | Lenses applied by me, no agents started (brief forbids) | Covered in the steelman |
| ux-researcher | Reader persona | The cracked-phone lens |
| frontend-developer, mobile-developer | JS-off, 375px | Link Leave, compaction |
| impeccable-finish-reviewer | Final pass | Detector re-run, grep checks |
| Artlist, Suno | Not used | No media is wanted in this book |
| Claude Docs | Not used | Deliverable is this file in the repo |
| Netlify | Not used | Nothing is deployed in this pass |
| dataviz | Not used | No charts in the book |
| sequential thinking | Not used as a tool | Planning done in the critique steps |

## Results

- **Contrast** (`design/atwill-v1/check-contrast.py`, now reading the palette from skin.py): 100 pairs checked, 100 pass, 0 fail. Tightest is the dark Leave button edge on navy at 3.31 (UI minimum 3).
- **Pipeline** (`--fast`): exit 0, "fast run complete". All findability checks pass; beacon present on every page.
- **Built-page checks:** no storage APIs; no outside requests except the beacon; every button has a type; every input is labelled; every image has alt text; reduced-motion and focus styles on all 87 pages. Duplicate heading ids exist on the one-page book; this was already true before the pass and comes from the engine.
- **Page weight, before → after:** index.html 104,266 → 110,884 bytes (gzip 24.7 → 26.6 KB). documentation-starting-today.html 83,883 → 90,490 bytes (gzip 22.7 → 24.6 KB). Fonts: preloads 52 → 27 KB. A page with no "$" or accents now loads 56 KB of fonts, against about 96 KB before; a page that uses them loads up to 126 KB. og.png 191 → 124 KB.
- **Engine:** `scripts/book/build_book.py` gained `LEAVE_HREF`, `LEAVE_FIRST` and `EXTRA_JS`; each is off by default. Long After proof: "PROOF OK: 108 files identical". Silence, Slow Take and Loop rebuilt byte-identical to same-day baselines.

## Still needs a real browser (no Chromium here)

- Screenshots at 320, 375 and 1440px of the index, a chapter, contents, search, the safety page and the one-page book, light and dark: the bar with the seal, and "At Will" beside the cover image.
- Sheets on iOS Safari and Android Chrome: typing, Copy as text, Print this sheet (one sheet only), and the print preview clearing afterwards.
- Copy on HTTPS, plus the status announcement in VoiceOver and TalkBack.
- Discreet mode with `:has()`; Just the steps keeping messages and sheets; the rail on desktop.
- Forced colours, reduced motion, axe, and the console free of errors.
- Leave with scripts off, landing on weather.gov. Owner decision: keep weather.gov, or pick another neutral page.
- Search does nothing with scripts off (engine, pre-existing).

## Skills sweep (12 December 2026)

The design-stage audit found ten installed design skills and seven impeccable commands never run on this book. Each was read and run below; no browser here, so every check is structural. Skin `design/atwill-v1/skin.py`, rebuilt with `pipeline.sh --book atwill --fast` (exit 0, "fast run complete"); contrast 100/100; Silence's and Slow Take's check-build.py pass on all 87 pages.

| Skill | What it found | What changed (or why nothing) |
|---|---|---|
| refactoring-ui | Diagnostic 7 of 8 rows (score 9): hierarchy reads in greyscale (memo head, carbon is the only fill), 66ch measure, labels quieter than values, one shadow (the cover). Gap: 60 of 145 px spacing values sit off the 4/8 scale (14, 18, 10, 6px inside controls and cards) | Nothing: the bar and control padding were fitted to 320 and 375px by arithmetic; snapping them needs a screenshot. Listed for the browser pass |
| taste-skill | Built for company sites: a hero entrance, photographs, hover lifts and "dealt moments" on every page, which would make a memo look like a product page. Its copy-lint (Node, no browser) on the index: 1 FAIL, "actually" 5 times, every hit in a chapter title or question. Gate and perf scripts need Chrome | Nothing: the stance wins, and chapter text is frozen |
| ui-ux-pro-max | `--design-system` for a crisis reading guide returned a testimonials carousel, Google Fonts by CDN and Lora/Raleway: rejected (no CDN, no carousel). Domain searches gave two usable rules: offset sticky UI with scroll-padding (WCAG 2.4.11, AA); confirm or undo a destructive action | Both became fixes (rows below) |
| ux-heuristics | Score 8 of 10. Severity 3: **Clear** on a sheet wiped every field at one tap, with no undo (Nielsen 3 and 5), and what it wipes is the reader's evidence. Severity 1: the search placeholder gave no sign it was only an example | Clear now turns into **Undo clear** for 10 seconds; the words are held in the page's memory only, never stored. Placeholder ends in "…" |
| web-accessibility | WCAG 2.4.11 Focus Not Obscured: below 1100px the fixed dock (about 72px) covers the foot of the screen, and At Will was the only one of the four with no `scroll-padding-bottom`, so a link reached by keyboard could sit under it. The rest passes structurally: lang, labels, live region, 44px targets, Help in the same place on 87/87 pages | `scroll-padding-bottom:88px` |
| web-design-guidelines | The Vercel checklist, fetched and run over 87 pages. Search boxes and sheet fields had spellcheck on (an enhanced spellchecker sends what is typed to its maker's server, beside the line "Nothing you type leaves this page"); the search page's box carried `name="q"`, so Enter with scripts off put the words in the address and the server log; 9 tables without tabular figures; placeholder without "…" | `spellcheck="false"` on the index box and every sheet field; new engine switch `SEARCH_SEALED` (search page box: no name, no spellcheck); placeholder. Tabular figures not added: the Spectral subsets may not carry `tnum` (check in a browser) |
| review-animations | **Block.** The house page change still ran here: 190ms blur-out on an ease-in curve, then a 380ms blur-in (over the 300ms budget), and where view transitions are missing a dark veil faded over the white paper while every link waited 190ms. That broke the pass's own "motion: none unasked". Press scale on full-width rows (situations, Next) moved their edges about 10px | Page changes are instant: view transitions off, veil hidden, and new engine switch `HOUSE_VEIL = False` drops the 190ms wait. Press scale kept on buttons only. Then **Approve**: 140ms press, 180ms answer fade, ease-out curve, all off under reduced motion |
| web-perf | No trace tools. Static: index 26.8 KB gzip; 2 font preloads (27 KB); cover above the fold with `fetchpriority="high"`, width and height; 21.7 of the 38 KB inline script is structured data. The one measurable cost was the 190ms held on every internal link in older browsers (for example iPhones that stop at iOS 16) | Fixed with `HOUSE_VEIL` |
| ponytail-review | Skin JS and CSS lean. `.sky:has(.hrow){padding-bottom:0}` looked dead but overrides the shell's 44px, so it stays. The only cut is cross-book: font sync, the live region and print-one are written four times (about 40 lines net if moved to the engine) | Nothing cut: that is an engine change for all four books (see the audit) |
| pick-ui-library | No library, as expected: Copy, Fill in and Print are about 40 lines of plain JS; the list's picks (Sonner, base-ui, motion) are React packages and would break no-dependency, no-CDN | None |
| prototype | Would build three versions of one piece (the sheet: fields in the text, a one-question-at-a-time form, print only) behind the picker in PICKER.md and compare them at full size; needs a page server and a browser | Not run |
| webapp-testing | Needs Playwright and Chromium: serve the build with `with_server.py`, check Leave is the first Tab stop, Copy, Fill in, Clear then Undo, Print this sheet, screenshots at 375 and 1440px, no `pageerror` | Not run (no browser). `node --check` passes on every inline script |
| gsap-frameworks | No framework, no library (no-CDN rule) | Not used |
| gsap-performance | Nothing animates at rest | Not used |
| gsap-plugins | No SVG morphs or text effects wanted in a memo | Not used |
| gsap-react | No React | Not used |
| gsap-scrolltrigger | No scroll-driven motion (and it would make the book feel like a game) | Not used |
| gsap-timeline | No sequenced motion | Not used |
| gsap-utils | No library to use it with | Not used |
| impeccable shape | An interview, then a brief. The brief exists (three directions, steelman, pick); nobody to interview in this run | Read, not run |
| impeccable onboard | First value is the short answer under every title and the "Where are you right now?" list at the top of the index; How to use this book is one tap away. No tour is wanted | Nothing |
| impeccable overdrive | Needs 2 or 3 proposals, the owner's pick and browser iterations. "Extraordinary" here is invisible: Leave and page changes that never hesitate (done above) | No spectacle: At Will must not look like a game |
| impeccable init | Writes PRODUCT.md after an interview. The repo's PRODUCT.md is the Pattern Decoder's; this book's product truth is in BOOKS.md and its decision log | Not written: it needs the owner's answers |
| impeccable document | DESIGN.md would copy the palette that `skin.py` holds and `check-contrast.py` reads, and a second copy drifts | Not written; this file is the record |
| impeccable extract | Seven patterns repeat across the four skins (listed in the audit). Extracting them is an engine change, and the house rule is never to apply a pattern uniformly | Listed, not extracted |
| impeccable live | Needs a browser and a dev server for the overlay | Not run |

**Still needs a browser:** Clear then Undo with VoiceOver (the label change and the announcement); a focused link near the dock at 768px; page changes in Safari 16 (no veil, no wait); the spacing snap.
