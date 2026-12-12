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
