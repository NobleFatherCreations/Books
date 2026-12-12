# The Slow Take: design pass (12 December 2026)

Design only; text frozen (ST14). Built into `library/_undeployed/slowtake-v5`; nothing deployed. One agent, no browser here, so every check is structural. Critique ran ⚠️ DEGRADED: single-context.

## Ten findings, worst first (before)

1. **Leave was fifth in the tab order on all 79 pages**, and dead with scripts off.
2. **The cover opened on a frightening picture**: a stooped woman, a shadow at the window, a figure at the door. Alarm and an ageist cue on the page a parent may read (ST5), 74 KB loaded before any words.
3. **The font had no "$"**: 276 amounts on 45 pages, plus © and accented names, fell back to another face mid-sentence.
4. **37 phone numbers on 18 chapters were not tappable** (Social Security, Medicare, the VA, Do Not Call).
5. **Not distinct.** The cream (#f3ede0) sat on top of The Loop's (#f5f1e8); cream with brass and terracotta is the first AI default the skills name.
6. **Red as decoration**: a glossy red wax seal with an idle glow pulse, and a dark veil flashing on every page change across a light page.
7. **Card soup**: seven block kinds as bordered cards, a card nested in the decoder, side stripes of 4 to 6px.
8. **Labels missing**: sheet titles never shown, the "ask" block unstyled.
9. **11 duplicate ids** on the one-page book.
10. **Leftovers**: the share card was dark, in Outfit, with the old subtitle; search said nothing with scripts off; 35 KB of CSS with comments shipped on every page.

## Three directions

**A. Cream thread, finished (refinement).** Keep v4's look, fix the faults. Safe, but still a near-copy of The Loop.

**B. Safety paper (bold).** A cheque is printed on safety paper: a pale tint with a fine engraved pattern, made so a slow, careful alteration shows. That is this book's job, so the page is that paper: pale green-grey ground, green-black ink, a thin guilloche band at the top of every title, the brass thread kept as the record line. Hanken Grotesk stays. Interactions: every number tap-to-call plus "Numbers on this page" with Copy; doors into the book from the router chapter's own questions; print one sheet alone.

**C. Large print.** 22px body, AAA, minimal chrome, read-aloud.

## Steelman and scores (1 to 5)

| | Fit | Distinct | Legible / a11y | Interactions | Risk (5 = low) | Total |
|---|---|---|---|---|---|---|
| A Cream thread | 3 | 2 | 4 | 3 | 5 | 17 |
| B Safety paper | 5 | 5 | 4 | 5 | 4 | **23** |
| C Large print | 3 | 3 | 5 | 2 | 2 | 15 |

- *Award jury*: B has a one-line idea that belongs to this subject only. A is forgettable; C looks like a "senior product".
- *Frightened reader on a cracked phone*: B puts twelve situations first and every number one tap away. C means more scrolling.
- *Accessibility auditor*: C wins on paper; B reaches 12.8:1 or better body contrast and 48px targets without patronising.
- *Performance engineer*: A and B cost the same. C's read-aloud may use cloud voices: sensitive text leaving the device.
- *The stance (ST5)*: a dated-log idea was dropped early (it looks like monitoring the parent). B guards the money's paper, not the person. C talks down.

**Pick: B, with A's thread and C's lesson** (20px body on tablets and up, near-AAA body contrast). A lost on distinctness, C on usefulness and tone.

## What was built

- **Type**: Hanken Grotesk only. The v4 subsets carry plain text; the fuller Hanken files (the homepage's own, OFL, in `design/slowtake-v1/f/`) carry "$" and accents by `unicode-range`, loading only where used. © stays in the system face (36 KB for one footer character). 18/19/20px body, 1.65 leading, 38 to 40rem column.
- **Colour**: paper #edf1e9, ink #17211b; night #111813 / #e4ebe4. Brass thread; fourteen earth part inks re-checked; rust only for safety.
- **Chrome**: Leave is the **first tab stop** and a **real link** (weather.gov), drawn at the right in rust. Search becomes an icon at 440px and below. The seal is flat and still; the dark veil is off; pages fade in 160ms, or not at all under reduced motion.
- **Cover**: the title between two engraved bands, the urgent note, then **"Where are you right now?"**: twelve doors from the router chapter's own headings, plus lines for the older adult reading about their own money and for the reader who may be the one benefiting. Then Start here, Search, Contents ("75 chapters: four to start, 69 in twelve parts, then two at the back"), Updates. The painting moves to Updates, small and lazy. **Owner's call**: keep, repaint calmer, or drop.
- **Chapters**: thread kept. Four cards (two-minute version, try, warning, sheet); the scene a tinted note; decoder and recall as ruled rows; no side stripes; the ask block labelled; each sheet shows its title.
- **Share card**: `og.png` redrawn (1200x630, variable Hanken, PIL): paper, bands, thread, "Free to read. 75 chapters. US edition.", no red. 75 is the plan's count, as on the cover; the engine's contents page says 71 because it leaves out the four start pages.

### Interactive features (no storage, nothing leaves the page)

| Feature | Scripts on | Scripts off |
|---|---|---|
| Tap-to-call | Every toll-free number, 911, 988 and 211 in all 75 chapters (143 links) | Same: they are plain `tel:` links |
| Numbers on this page | 18 chapters end with a list: call, Copy (announced), link to the section it came from | Not added; numbers still tappable in place |
| Print this sheet | Prints that sheet alone, no book name or web address on the paper | Print gives the chapter, each sheet on its own page |
| Copy a reply | The house's Copy, now announced to screen readers through a live region | Button hidden; the text can be selected |
| Wide tables | Become a labelled, focusable scroller | Scroll by touch or mouse |
| Search | As before | A note links to the contents page |
| Leave, Escape twice, Just the steps, Discreet | As before; Just the steps keeps the numbers list | Leave still leaves (real link) |

## Skill or lens | What it found | What changed

| Skill or lens | What it found | What changed |
|---|---|---|
| impeccable critique | Findings 2, 5, 6, 7 | Direction B; seal flattened, veil off, cards cut |
| impeccable audit | Findings 1, 3, 4, 8, 9 | Leave first; fonts; tel everywhere; labels; unique ids |
| impeccable detector (node) | Before: 7 dark-glow (house ribbon). After my first build: a thick top border on a rounded card | Border removed. Now only the 7 house findings, outside this skin |
| typeset | No "$", tiny grey labels | Ext fonts by range; labels 16px+, 600 to 700 weight |
| layout | Cover image pushed the words down; doors buried | Type-led cover; doors first |
| colorize | Cream ≈ Loop; red as decoration | Safety paper; rust reserved for safety |
| animate / improve-animations / animation-vocabulary / find-animation-opportunities | Idle seal pulse; veil flash | Removed; 160ms fade, 0.97 press, answer fade; all off under reduced motion |
| delight | The engraved band is the one flourish | Kept quiet, never behind text |
| quieter / distill | Seven card styles | Four cards, rows for the rest |
| bolder | v4 had no idea of its own | The safety paper idea |
| clarify | Sheet titles hidden, the ask block unlabelled, decoder label vague | Shown; labelled; "What was said, and a reply" |
| harden | No-JS Leave, silent search | Real link; noscript note |
| adapt | Bar crowded at 320px | Icon search, tighter Leave |
| optimize | 35 KB CSS with comments, 74 KB cover at high priority | Minified; cover lazy at the foot |
| polish / craft-floor | Focus ring in the part ink (weak on rust pages) | Focus ring in body ink, 3px |
| design-director | Pick one idea and commit | Score table, B |
| frontend-design | Cream and terracotta named as the first AI default | Left |
| cognitive-design | Panicked readers scan for verbs and numbers | Doors are questions; numbers gathered |
| better-accessibility | Tab order, labels, live regions, forced colours | All fixed; forced-colours fallbacks added |
| apple-design | Targets, safe areas | 48px targets, safe-area padding |
| emil-design-eng | Press feedback, short easing | scale(.97), 150ms colour |
| information-architecture | The router's questions are the real entry | They became the cover's doors |
| no-ai-slop | Glow, card soup, side stripes | Removed |
| ui-designer / visual-storyteller | The thread is the signature | Kept, extended to the numbers list |
| ux-researcher | The reader is the adult child; the parent may read too | Direct line to the parent and the mirror chapter |
| brand-guardian | Distinct from The Loop and Silence | New paper, same family as v4 |
| frontend-developer / mobile-developer | Scripts must only add | Every tool builds on existing HTML |
| impeccable-finish-reviewer | Sheet print icon collided with the thread dot | Moved onto the label |
| gsap-core | Would inline a library on every page | Not used: CSS transitions and IntersectionObserver cover this, with no timelines needed |
| find-skills | n/a | Not run: the brief names the skills, and installs are barred |
| Artlist, Suno | Image, music, video | Not used: a cover repaint is the owner's call; no audio in a book |
| Claude Docs, Netlify | Docs, deploys | Not used: the brief says no deploy, and this report is a repo file |
| dataviz | No charts in this book | Not used |
| sequential thinking | Planning | Not used as a tool; planning done inline |

## Results

- **Contrast** (`design/slowtake-v1/check-contrast.py`, now also covering the focus ring, rust edges, Leave on all three papers and the seal): **184 checked, 0 failures** (before: 164 / 0). Dark Leave moved #b5442b → #c0482e for a 3:1 edge on the card.
- **Structure** (`design/slowtake-v1/check-build.py`, new): 79 pages, **all pass** (before: 90 failures). It checks outside requests (beacon only), storage APIs, duplicate ids, alt text, labels, button types, Leave first, headings, landmarks, reduced motion, focus, links to sections, and text hidden in markup.
- **Pipeline**: `pipeline.sh --book slowtake --fast` ends "fast run complete", exit 0. Beacon on every page; SEO checks pass.
- **Engine**: no changes, so no proof run was needed. Only `slowtake-v5` changed under `library/_undeployed/`.
- **Page weight** (bytes, gzip): index 105,314 (25,082) → 115,576 (27,113), but the 74 KB cover no longer loads first. romance-scams 93,713 (25,841) → 101,570 (27,236). The fuller font (36 KB, cached) loads on the 45 pages with "$".

## Still needs a real browser

1. 320 and 375px: the bar (name, search icon, Help, Leave, seal) with no overlap or horizontal scroll; the cover title at 4.5rem clamp.
2. The engraved band in light, dark and forced colours (Windows High Contrast), and its weight on a cheap screen.
3. "Numbers on this page" on `outside-the-us` (16), `representative-payee-and-va-fiduciary`, `the-government-impostor`: labels, Copy, VoiceOver and TalkBack announcements.
4. Print this sheet in Chrome, Safari and Firefox: one page, no header or footer, restores after cancel.
5. The house link handler still waits about 190ms on page change with the veil hidden; check it doesn't feel slow.
6. Leave and Escape twice; Leave with scripts off opens weather.gov.
7. `$` and é in the ext font with no font swap jump; © in the system face.
8. Tablet at 20px, 200% zoom, and the dark paper's part inks.

## Skills sweep (12 December 2026)

None of the skills below had been run on this book (only gsap-core was). Each was read and run now. The stance outranks every skill: this book must never look like a monitoring tool. No browser here, so every check is structural. Rebuilt with `pipeline.sh --book slowtake --fast` (exit 0, "fast run complete"), share card with `build_book.py slowtake --og`; contrast 187 checked, 0 failures; check-build 79/79.

**The two objections from the design-stage audit.**
1. *Light paper 3.0 from The Loop's.* Shifted: bg #edf1e9 to #e4eedf, with panel, card, line and guilloche moved by the same step. ΔE is now 6.3 from The Loop, 9.4 from The Silence, 10.0 from At Will, and `check-contrast.py` now fails the build if any of those drops below 5. All contrast pairs still pass. The share card was rebuilt with the new paper.
2. *The bank-cheque engraving cue.* Weighed. In the page it is not misleading: a 12px band at about 1.4:1, never behind text, with no bank name, logo, sign-in or account field, on a page that is plainly a book. So it stays. On the share card it was a risk: a card that looks cheque-engraved lands in message threads, which is where bank-impersonation texts arrive, and out of context it could pass for a bank notice. Softened: the share card no longer draws the band; the thread and the paper carry it.

| Skill | What it found | What changed (or why nothing) |
|---|---|---|
| refactoring-ui | Diagnostic 7 of 8: one accent (rust) kept for safety, hierarchy by weight, rows not cards. Gap: 50 of 143 px spacing values off the 4/8 scale. The paper was only 3.0 from The Loop's | Paper shifted (objection 1). Spacing not snapped: needs a screenshot |
| taste-skill | Its hero entrance, hover lifts and dealt moments would read as a product dashboard, which is what this book must not look like. Copy-lint on the index: 0 FAIL, 0 WARN | Nothing: stance wins |
| ui-ux-pro-max | `--design-system` proposed a testimonials carousel and Google Fonts by CDN: rejected. Domain searches: focus not obscured (met: 72px top, 88px bottom), trust signals for a scam topic (a sober page, no badges) | Nothing beyond the rows below |
| ux-heuristics | Score 9 of 10. Doors are the reader's questions; numbers gathered; Leave first. Gap: the index example was a generic instruction, not the reader's own words | Placeholder now "mom sent money to a stranger…" |
| web-accessibility | Passes structurally: labels, live regions, 48px targets, forced-colours fallbacks, focus ring in body ink, focus not obscured | Nothing |
| web-design-guidelines | The Vercel checklist, fetched and run over 79 pages. Both search boxes had spellcheck on, and an enhanced spellchecker sends typed words to its maker's servers; the search page's box carried `name="q"`, so Enter with scripts off put the words (often a parent's name or a bank) in the address and the server's log | `spellcheck="false"` on the index box; new engine switch `SEARCH_SEALED` |
| review-animations | Every page change ran a 160ms fade (a view transition), plus the house veil's 190ms wait in browsers without view transitions. A reader in a hurry, calling a bank, pays that on every tap; it adds nothing a monitoring-free book needs | Page fade removed (the keyframes stay for the recall answer); new engine switch `HOUSE_VEIL = False` drops the wait |
| web-perf | No trace tools. Static: index 27.3 KB gzip; JSON-LD is most of the inline script; cover lazy at the foot. **Most useful finding:** the link wait above, the one avoidable delay on every page | Fixed with `HOUSE_VEIL` |
| ponytail-review | Lean. Print-one, the live region and the font sync repeat across skins; moving them is an engine change | Nothing cut |
| pick-ui-library | No library, as expected: the tools are small forms over existing HTML | None |
| prototype | Would build three versions of the cover doors behind the picker; needs a browser | Not run |
| webapp-testing | Needs Playwright and Chromium: Leave first, tel links on a phone, print-one in three engines, the paper beside The Loop's on a real screen | Not run. `node --check` passes on every inline script |
| gsap-frameworks | No framework, no library (no-CDN rule) | Not used |
| gsap-performance | Nothing moves at rest | Not used |
| gsap-plugins | Text and SVG effects would make it a show | Not used |
| gsap-react | No React | Not used |
| gsap-scrolltrigger | Scroll-driven motion reads as a dashboard | Not used |
| gsap-timeline | No sequenced motion | Not used |
| gsap-utils | No library to use it with | Not used |
| impeccable shape | The brief exists (three directions, steelman, scores); nobody to interview in this run | Read, not run |
| impeccable onboard | First value is the doors and the numbers; How to use this book explains Leave. A tour would be one more thing on screen | Nothing |
| impeccable overdrive | Needs proposals, a pick and a browser; spectacle would cut against the sober paper | No spectacle |
| impeccable init | The repo's PRODUCT.md is the Pattern Decoder's; this book's truth is BOOKS.md and this file | Not written: needs the owner's answers |
| impeccable document | DESIGN.md would duplicate the palette `check-contrast.py` reads from `skin.py` | Not written |
| impeccable extract | Shared patterns listed in the audit; extraction is an engine change | Listed, not extracted |
| impeccable live | Needs a browser and a dev server | Not run |

**Still needs a browser:** the new paper beside The Loop's on a real screen in light mode; page changes in Safari 16 (no wait, no fade); the share card in a message preview.
