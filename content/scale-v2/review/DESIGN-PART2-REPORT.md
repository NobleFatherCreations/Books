# The Weighing: design core report, part 2 (2026-11-30)

Branch claude/hopeful-brahmagupta-yzhqr6. Nothing committed, nothing deployed, no agents spawned. Built behind `SKIN=core`. Book text (`content/scale-v2/0*.md`) and `scripts/book/shell.py` are untouched.

## Result
`node design/scale-v7/check-core.mjs`: **184 passed, 0 failed** (part 1 had 111; 73 new guards). Full output: `design/scale-v7/check-core.out`. `design/scale-v5/check-design-pass.mjs`: ALL GUARDS PASS (no guard changed). rewrite-check and voice-check: 0 problems, 0 warnings on all 15 source files. `scripts/manifest-check.py --book scale`: 0 disagreements. `text-check.py`: 0 blocks lost, 0 unexplained new blocks on all 73 pages.

## Step 0 (fixes from review of part 1)
* **Display button:** icon and label now `inline-flex` with an 8px gap (seen fixed in the stub-landed screenshot).
* **Dates:** the builder produced `November 30, 2026` through the shared `S.TODAY_HUMAN`. The core opener now formats `30 November 2026` in the builder (`TODAY_UK`); the shared helper and other skins are untouched. Because the text guard compares against the US-format SKIN=b baseline, `text-check.py` got one narrow rule: the review date after "Last reviewed" compares as DATE (see decisions).
* **Cover at 360x740:** a `max-height:780px` rule trims plate crop, title size and spacing, never text. Guard now fails unless the whole notice AND Start are above the rail (screenshot read: both visible).

## Step 1: text audit
`content/scale-v2/review/LENS-SLIP-AUDIT.md`. 140 quoted quiz lines scanned (88 label-only answers, 52 full-sentence answers judged) plus prose and table pairs. **5 clean pairs, all built**, one per chapter: power-changes-the-meaning, a-boundary-or-a-rule, repair-and-apologys-counterfeit, the-vocabulary-as-a-weapon, difference-is-not-malice. A sixth (04-iv-b.md:222) is clean but shares a chapter with slip 1. Nothing in a content-note chapter, scene or survivor material. No pair in prose or a table can be wrapped without splitting a block, so all five are quiz items.

## What was built
* **a. Lens slip.** `slips.json` holds the two existing strings; `apply_slips` finds that quiz item verbatim exactly once (build fails otherwise) and wraps its two fragments. DOM order: said line, labelled range ("Lens", 0 to 10, discrete), "Show both" button, plain translation. The lens draws a redaction bar away from the translation (top to bottom). Both sentences are real text; no script, print, discreet and forced colours show both stacked with no control. Only the thumb takes touch (`pointer-events` on the thumb alone, `touch-action:pan-y`); a vertical swipe on thumb or track scrolls the page. Bar eases 240ms for keyboard and Show both, never under reduced motion. New interface words (STRINGS): Lens, The line as said, The plain version, Part of each, Show both.
* **b. Thermal epigraphs.** Eight existing pull blocks (`epigraphs.json`, verbatim check): ch1 you-learned-to-see ("Detection asks..."), what-is-evidence, intent-impact-and-the-mind-reading-trap, the-naming-test, who-benefits-from-your-verdict, assessment-is-not-decision, trust-as-a-skill-you-rebuild, certainty-is-the-tell. None in a quiet chapter or a chapter with another moment. Ground goes chalk to ochre (Night obsidian to warm dark) and a hairline rule sharpens through a registered `--heat` property driven by `animation-timeline:view()` inside `@supports`; text never changes colour or opacity. Fallback, reduced motion, forced colours, more contrast, discreet and print show the finished state. Measured: lowest text contrast 13.5:1 (Paper), 13.0:1 (Night).
* **c. Interludes.** The six movement openers on the contents page and the cover contents get a Literata numeral (CSS content, aria-hidden, hairline frame, 3.5 lines tall), the movement's blurb (verbatim from plan.json, declared in STRINGS as `movement_blurbs`, checked against plan.json) and a vertical six-segment strip with `aria-label="Movement N of 6"` and the current one marked. Nothing else on the strip.
* **d. Torn stub.** The "Next" tile gets a dashed perforation, notches and a stub. Tap: number and title take `vt-num`/`vt-title`, the stub `vt-stub` (drops 8px and fades, old-only), 300ms. Going back reverses it. Logic lives in inline `head-stub.js` (only on pages with a stub) because a deferred script raced `pagereveal` (found by test: flaky). Not generated into or out of quiet or crisis pages; no done state, count or memory (guarded). 61 tiles.
* **e. Receipts.** The "Two receipts" block (two columns of the existing table) becomes two monospace strips (system stack) with a CSS-mask serrated bottom edge and a fold crease; below the fold they wait clipped, then print downward once (clip-path, 600ms) via IntersectionObserver; already in view, reduced motion, no script, forced colours, discreet and print: static and finished.
* **f. Gradient scene.** On phones with scroll-driven support and no reduced motion, the chapter's own "three tests" section gets a sticky decorative panel (arc, needle that turns, three bands named from the chapter's own words Freedom, Repetition, Response via CSS content). The three paragraphs are the captions and are marked in turn. Otherwise the panel is not shown and the text simply stacks. Only the-gradient.
* **g. Ledger guard.** Static count per built page, quiet/crisis check, plus live checks for discreet and print.

## Guards (part 2 lines pasted from check-core.out)
```
PASS restraint ledger: no chapter carries more than one dealt moment (epigraph, receipts, lens slip, gradient scene), and none sits on a quiet page, the crisis page or a content-note chapter  15 pages carry one: epi,epi,epi,epi,epi,epi,epi,epi,receipts,scene,slip,slip,slip,slip,slip
PASS ledger: the pages that carry a moment are exactly the ones named in slips.json and epigraphs.json (plus the one receipts page and the one gradient page)  5 slips, 8 epigraphs, 1 receipts, 1 scene
PASS slips and epigraphs are built only from sentences that already existed (every string is a block of the live default build, word for word)  10 slip sentences, 8 pull blocks
PASS movement interludes print only the six blurbs that already exist in plan.json (verbatim)
PASS ledger: discreet mode (?discreet) shows every moment in its finished still state
PASS ledger: print shows the finished state of every moment
PASS lens slip: both layers are real text in the DOM, the said line then the plain translation, exactly the book's own strings
PASS lens slip: a labelled range input ("Lens") and a "Show both" button, one slip on the page
PASS lens slip: the lens is reachable by keyboard (Tab)  after 19 Tab presses
PASS lens slip: arrows, End and Home work; End opens it fully; valuetext names the state
PASS "Show both" is the next Tab stop and Enter shows everything
PASS lens slip: at lens 0 the bar covers the whole translation, at 5 half, at 10 none  0.00 / 0.33 / none
PASS lens slip: a vertical swipe that starts on the handle scrolls the page and does not move the lens
PASS lens slip: a touch that starts on the track does nothing to the lens and scrolls the page
PASS lens slip: dragging the handle sideways by touch moves the lens and does not scroll
PASS lens slip: the control declares touch-action pan-y
PASS lens slip: with no script both sentences are shown stacked, no control, no bar
PASS lens slip: forced colours shows both sentences with no bar
PASS lens slip: the bar eases 240ms for keyboard and Show both, and not at all under reduced motion
PASS lens slip: never in a quiet or content-note chapter
PASS epigraph (Paper/Night): text contrast at least 4.5:1 at start, entering, middle, end; never faded  lowest 13.53:1 / 13.05:1
PASS epigraph (Paper/Night): the ground really develops  #f7f9fa -> #f0dfb8 / #1a1c1f -> #2d2519, heat 0 -> 1
PASS epigraph: where animation-timeline is unsupported the finished state shows at every scroll position  1 0 / 1 0
PASS epigraph: with reduced motion the finished state shows from the start
PASS epigraph: forced colours shows the system canvas with no animation
PASS epigraph: more contrast removes the tint
PASS epigraph: exactly one per chosen chapter, none in a quiet chapter
PASS interludes: six openers; Literata numeral, hairline frame, aria-hidden; about four lines (3.5); vertical strip with six segments and the current one marked; blurbs verbatim; no overflow at 390 and 360; forced colours frame
PASS stub tile: only between ordinary chapters, no done/count/progress word  61 tiles
PASS stub tile: the chapter before a quiet chapter has a plain tile
PASS stub tile: on tap the tile's number and title take vt-num/vt-title, the stub vt-stub, the old opener releases them
PASS stub tile: the next opener's number and title receive the same names (cross-document view transition)
PASS stub tile: going back reverses it
PASS stub tile: two named groups run 300ms, the stub drops and fades in 300ms
PASS stub tile: a perforation separates the top half from the stub
PASS stub tile: with no script it is a plain link and navigation works
PASS stub tile: under reduced motion the swap is instant and nothing is stored
PASS stub tile: tapping it stores nothing and remembers nothing
PASS stub tile: print drops the stub and the notches
PASS receipts (11 lines): two columns, one page; system monospace and CSS-mask serration; wait clipped below the fold; 600ms clip-path print; finished state plain; prints once only; reduced motion, no script and forced colours static; both strips fit at 360 and 390
PASS scene: on a phone the panel is sticky, decorative (aria-hidden), the three tests are the captions
PASS scene: panel under a quarter of the screen and scroll-padding keeps focused text clear of it
PASS scene: the panel stays pinned at the top while the section scrolls  8,8,8
PASS scene: the needle turns steadily to the right  9deg, 46deg, 82deg
PASS scene: the three bands light in turn  1.00/0.40/0.40 | 0.40/1.00/0.40 | 0.40/0.40/1.00
PASS scene: the captions are the chapter's own paragraphs in their own order
PASS scene: unsupported scroll-driven animation, reduced motion, desktop width: no panel, captions stack
PASS scene: only the gradient chapter has it, and nothing else in that chapter is a dealt moment
PASS CLS is 0 on every page that carries a part-2 component  17 pages
PASS nothing stuck at opacity 0 or clipped to nothing after scrolling the whole page (new component pages)
PASS part 2 adds no storage, sensor, SVG lighting filter, feTurbulence, sound or network request
PASS part 2 adds no gamification wording or mechanics
PASS cover 360x740 (small phone): Start and the whole safety notice are above the rail
PASS weight budget (failing guard)  max chapter 68.5 KB, cover 65.1 KB, kit 47.6 KB
PASS axe-core: zero violations ... (also lens slip at 5 and fully open, epigraph mid-exposure, stub tile in view, receipts finished, gradient scene scrolled, interludes in view)  103 runs, 0 violations
PASS reduced motion: every effect has a designed still replacement (table below)  18 effects
PASS page text unchanged versus the frozen text  exit 0
```
(Every one of the 184 lines passes; the above abbreviates the long compound ones. The complete text is in `check-core.out`.) CLS: 0.0000 on all 17 pages measured (cover, contents, gradient, epigraph and stub page, receipts, 5 slip pages, 7 more epigraph pages).

## Weights (raw HTML; shared css/js stay shared)
```
cover    budget 90 KB  65.1 KB (was 63.2)
kit      budget 80 KB  47.6 KB
chapter  budget 70 KB  70 pages, max 68.5 KB (questions-people-ask), mean 48.3
shared   core.css 42.8 KB (was 32.0), core.js 19.8 KB (was 18.3); fonts 93.3 KB unchanged
first visit excluding fonts: cover 127.6 KB, median chapter 110.4 KB
over budget: none
```
The largest chapter grew 0.9 KB (its inline head script and stub tile); head room is 1.5 KB, so further additions to that page need care.

## Reduced-motion table (all ok)
```
cover plate develops once | develop 0.56s | none
dial needle: critically damped spring | moves | jumps
dial label drum-slide | animated | text replaced
dial handle shadow | 0.12s | 0s
metal sheen (scroll-driven) | sheen | none
sheet opens | up 0.22s | none
theme change reveal | 1 view transition | instant
page to page number and title carry | true | false
tag Copy press / label swap | 0.12s / 2 animations | 0s / 0
safety gate fill | 0s | 0s
running animations on a normal chapter | 9 | 0
thermal epigraph (scroll-driven ground) | heat animation | finished state, heat 1, no animation
lens slip bar easing | 0.24s | 0s
receipts print downward (600ms) | rc-print 600ms | static, clip none
gradient scene (sticky panel, needle, bands) | block sticky, needle moves | not shown, captions stacked
torn stub transition (300ms) | true | false (instant)
movement interludes | 0 animations | 0 (no motion by design)
```

## What I saw and changed (screenshots 390x844 @2x, Paper and Night, `design/scale-v7/shots/p2-*`; every one listed was opened and read)
Lens slip at 0, 5, 10 (both themes), vocabulary-chapter slip, epigraph before and after (both), interlude (Paper), stub before (Night), stub in flight and landed (Paper), receipt mid-print and finished (both), scene at three positions (Paper and Night first frame), cover 360x740 (Paper).
Faults seen and fixed: receipt text broke words with automatic hyphens (removed) and the serrated edge was invisible because strip and card had the same colour (card now the darker surface, header strip distinct); caption marker bar cut the first letters of the three tests (padding added); two caption markers lit at once (window narrowed); the scene's needle finished before the pin ended (range retuned to the real pinned span); epigraph "before" shot was off-screen and receipt "mid" shot was finished (script timing fixed); Display button, date and 360x740 cover (step 0). Not re-read after the final CSS tweak: Night interlude, Night stub in flight, Night scene frames 2 and 3, Paper lens-vocab (same code paths as ones read).

## Could not do, and why
* No real phone: cross-document view transitions, scroll-driven animation, haptics and safe areas were only tested in headless Chromium. Unsupported paths are simulated by rewriting the `@supports` query, not by a second browser.
* Safari/iPhone behaviour of `pageswap`/`pagereveal` is unverified; the fallback is plain navigation (tested with script off).
* The stub's drop is an old-only third transition group (`vt-stub`) beside the two named groups.

## Decisions for the owner
1. **Text guard relaxation.** `text-check.py` now treats the byline date as DATE (needed for British order; a first, wider edit was rejected and replaced by this narrow one). Confirm, or have the baseline regenerated daily instead.
2. **Slips replace a quiz item's disclosure** in five lists (one item each). Alternative: keep the disclosure and place the slip elsewhere (not possible without duplicating text).
3. **Epigraph count: 8 pages.** Say if fewer. Movement II has none (its only pull is a grief passage).
4. **Interludes sit on the contents page and cover contents**, with the movement blurbs now printed there for the first time.
5. **Stub forward/back logic is inline on 61 pages** (about 0.7 KB each); chapter budget head room is 1.5 KB on the largest page.
6. The house catalogue seal still overlaps the cover plate on small phones (house code, unchanged).
