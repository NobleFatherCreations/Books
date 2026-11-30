# The Weighing: skill idea sheet B (2026-11-30)

Eighteen skills run as **idea generators**, the second group after sheet A (impeccable, frontend-design, taste-skill, apple-design, emil-design-eng, cognitive-design, refactoring-ui, ux-heuristics, design-director). Words stay frozen: only new interface strings are proposed, and they are written out in the copy sections. Nothing here is built, committed or deployed. The owner decides.

**Skills covered (21 numbered sections):** the brief says 18 but names 21 skills when each gsap-* is counted separately and `prototype`, `copy-editing` and `no-ai-slop` are included; all 21 have their own section. gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-plugins, gsap-utils, gsap-performance, animation-vocabulary, find-animation-opportunities, improve-animations, review-animations, web-accessibility, better-accessibility, web-design-guidelines, web-perf, webapp-testing, ui-ux-pro-max, information-architecture, site-architecture, prototype, copy-editing, no-ai-slop. The six gsap skills share one technique table and each also has its own evidence quote, its own proposals (at least 4) and its own top 3.

**Inputs read first:** `SKILL-IDEAS-A.md` (shared vocabulary, 20 convergence ideas C1 to C20, 16 resolved conflicts), `OWNER-TASTE.md` last section (open fonts incl. a serif, Night plus a designed Paper theme with a switch, bold ambition under a small weight budget, experimental art-object references, phone first), `DESIGN-COVERAGE.md` (87 sections, 15 cross-cutting candidates), `plan.json` (68 pages: Start here 2, I Why weigh at all 8, II The instrument is you 9, III What counts 12, IV The tests that work 14, V The mirror 5, VI Living calibrated 11, Toolbox 7), `INBOUND-ANCHORS.txt` (every page address under `/scale/<slug>` must keep resolving).

**Vocabulary reused from sheet A (names unchanged):** the dial (seven positions rude, thoughtless, inconsiderate, unkind, harmful, controlling, abusive; three tests freedom, repetition, response), Night and Paper, Tag, Plate, Interlude, Dock, gravity chapters. The nine tools are the dial, the evidence ladder, three explanations, the aftermath check, the safe-to-find-out check, the one-sentence check, the cost of refusing, the dashcam and the track record.

**Fixed constraints that every proposal respects:** self-contained static HTML, no CDN, no third-party request (Cloudflare beacon excepted), nothing personal stored (no localStorage, cookies, IndexedDB, Cache Storage or service worker), WCAG 2.2 AA, 44px targets, designed reduced motion, Leave and Find help always solid and never animated, frozen words. Weights are estimates (gzip, inline) to be measured with `scripts/seo/perf.js`; a number marked "about" is a guess.

**Motion tokens used in specs below (from review-animations STANDARDS.md, extended):**

| Token | Value | Use |
|---|---|---|
| `--ease-out` | `cubic-bezier(0.23, 1, 0.32, 1)` | entering, responding to the reader |
| `--ease-in-out` | `cubic-bezier(0.77, 0, 0.175, 1)` | something already on screen moving |
| `--ease-drawer` | `cubic-bezier(0.32, 0.72, 0, 1)` | sheets |
| `--ease-needle` | `linear(0, 0.18 8%, 0.52 20%, 0.78 32%, 0.92 46%, 0.98 62%, 1)` | needle settle, damping 1, no overshoot |
| `--d-press` / `--d-small` / `--d-sheet` / `--d-scene` | 120ms / 180ms / 300ms / 560ms (scene max, once) | durations |

---

## GSAP skills: one technique table (native equivalents)

The repo rule says books do not inline a library; the homepage may. Every GSAP technique below is translated into a native equivalent and marked. **Nothing in this sheet truly needs GSAP.** Where the owner wants physics or Flip-class layout morphing beyond what the platform gives, the library option is marked "needs owner approval" with an estimated size (about, gzip: gsap core 27 KB, ScrollTrigger 12 KB, Flip 9 KB, Draggable 12 KB plus Inertia 6 KB, SplitText 7 KB; measure before any decision).

| GSAP feature | Native equivalent chosen | Support note (Nov 2026) | Library needed? |
|---|---|---|---|
| `gsap.to/from/fromTo`, defaults, stagger | `Element.animate()` (WAAPI), CSS transitions, `animation-delay: calc(var(--i) * 40ms)`, tokens above | Baseline | No |
| `gsap.matchMedia()` reduced motion | `matchMedia('(prefers-reduced-motion: reduce)')` with a `change` listener that cancels `document.getAnimations()` | Baseline | No |
| `autoAlpha` | `visibility` + `transition-behavior: allow-discrete` + `@starting-style` | Baseline in current engines | No |
| `quickTo` | one rAF loop with a critically damped spring, about 0.6 KB | n/a | No |
| Timeline, labels, position parameter | arrays of `animate()` calls with `delay` offsets, or one `@keyframes` with percentage stops named in a comment; paused-animation scrubbing (`animation-play-state: paused` plus a negative `animation-delay`) | Baseline | No |
| ScrollTrigger scrub | `animation-timeline: view()` or `scroll()` with `animation-range`, behind `@supports (animation-timeline: view())` | Chromium, Safari 26, Firefox behind support flag: treat as progressive | No (fallback is stacked static layout) |
| ScrollTrigger pin | `position: sticky` inside a tall section | Baseline | No |
| ScrollTrigger snap | `scroll-snap-type: y proximity` | Baseline | No |
| ScrollTrigger batch, once, toggleClass | one `IntersectionObserver`, `unobserve` after first hit | Baseline | No |
| ScrollTrigger markers | build-flag dev overlay `?scenes=debug`, never shipped | n/a | No |
| Flip | same-document `document.startViewTransition` with `view-transition-name` | Baseline for same-document | No |
| Draggable and Inertia | Pointer Events, pointer capture, velocity from the last three samples, `touch-action: pan-y` | Baseline | Optional, needs owner approval, about 18 KB |
| DrawSVG | `pathLength="1"` with `stroke-dasharray: 1` and animated `stroke-dashoffset` | Baseline | No |
| MorphSVG | CSS `d: path()` interpolation | Chromium only: do not ship as a dependency; crossfade fallback | Needs owner approval, about 15 KB, and not recommended |
| MotionPath | `offset-path` plus `offset-distance` | Baseline | No |
| CustomEase | CSS `linear()` easing function sampled at build time | Baseline | No |
| SplitText | build-time word spans (title is static), CSS stagger | n/a | No |
| ScrambleText, CustomWiggle, CustomBounce, ScrollSmoother | refused (see GPL-8) | n/a | Refused |
| GSDevTools | dev-only `?motion=slow` that sets `--motion-scale: 8` | n/a | No |

---

## 1. gsap-core

### (a) Evidence of reading
- SKILL.md: "GSAP is particularly useful when animations must be synchronized, interrupted, reversed, or dynamically controlled."

### (b) What this skill adds to The Weighing

**GCORE-1 · Needle spring with no library (NEW; cover dial and `the-gradient`).** `quickTo` exists because a value updated every frame should reuse one tween. Native form: one rAF loop integrating a critically damped spring, stiffness k = 170, damping c = 2 times the square root of k (about 26), fixed 1/120s step, stop when |error| < 0.05 degrees and speed < 0.2 degrees per second. Transform only (`rotate()` on the needle group). No overshoot at either end. Reduced motion: the needle is set, not tweened (0ms). Cost: about 0.6 KB; a11y: `aria-valuetext` updates settled-or-250ms-throttled, never per frame.

**GCORE-2 · One `play(el, kind)` helper with defaults (REFINE; every page).** The analogue of `gsap.defaults()`: four kinds only. `press` scale 0.97, 120ms, `--ease-out`. `enter` opacity 0 to 1 and translateY 8px to 0, 220ms, `--ease-out`. `exit` opacity to 0, 120ms. `sheet` translateY 100% to 0, 300ms, `--ease-drawer`. Anything else must justify itself in the motion ledger (see IMPR-3). Cost: about 0.5 KB.

**GCORE-3 · Live reduced-motion, the `matchMedia` pattern (NEW as live behaviour; every animated surface).** The skill reverts every tween the moment its media query stops matching. Native: a `change` listener on `(prefers-reduced-motion: reduce)` that calls `document.getAnimations().forEach(a => a.finish())`, sets `html[data-motion="reduced"]`, and lets CSS take over. A reader who flips the OS setting while the book is open gets the calm version without a reload. Cost: about 0.2 KB; a11y: this is the point.

**GCORE-4 · Retarget, never restart (NEW; theme switch, dial, sheets).** GSAP's `overwrite: "auto"` kills only the overlapping properties of an in-flight tween. Native: on a new trigger call `anim.commitStyles(); anim.cancel();` then start from the committed value, and prefer transitions to keyframes for anything a reader can trigger twice in a row (theme switch tapped three times, Next tapped twice). Cost: 0 KB beyond the helper.

**GCORE-5 · Never hide content from no-JS readers (REFINE; every reveal).** `gsap.from()` applies the hidden state immediately, which is the classic flash-then-pop bug. Rule: the hidden start state is only ever set by a class that an inline head script adds when JS is running and reduced motion is off (`html.js-motion .settle { opacity: 0; translate: 0 8px }`). Print, no-JS, reader mode and search-engine crawlers see the finished page. Cost: 0.1 KB; a11y: protects every non-visual reader.

**GCORE-6 · Staggers capped by rule (REFINE; kit grid, the nine tools, "From earlier").** `stagger: 0.04` equals `animation-delay: calc(var(--i) * 40ms)`, maximum 8 items, total spread at most 320ms, `--ease-out`, opacity plus 8px rise only, played once on first view. Reduced motion: all at once, opacity only, 120ms. Never on a list the reader is trying to scan (search results, contents).

### (c) Warns against for this book
1. "Recommend GSAP when no library is specified" is wrong here: books stay self-contained.
2. `rotation: 360` style flourishes and `elastic`/`back` eases: nothing near the "abusive" end of the dial may bounce.
3. Animating `width`, `height`, `top`, `left`: the dial and cards move by transform and opacity only.
4. Toggling motion off with `duration: 0` but leaving the end state unset: reduced motion must show the finished state, not the start state.

### (d) Top 3
1. GCORE-1 needle spring. 2. GCORE-3 live reduced motion. 3. GCORE-5 no-JS safe reveals.

---

## 2. gsap-timeline

### (a) Evidence of reading
- SKILL.md: "Timelines can contain other timelines."

### (b) What this skill adds to The Weighing

**GTL-1 · The cover entrance as a labelled sequence, 560ms total, once (REFINE; cover).** Labels and offsets (position parameter style): `plate` 0ms (Plate opacity 0 to 1, 220ms), `title` 120ms (title lines `clip-path: inset(0 0 100% 0)` to `inset(0)`, 320ms, 40ms stagger per line, `--ease-in-out`), `dial` 240ms (dial face opacity 0 to 1 and scale 0.97 to 1, 240ms, `--ease-out`), `actions` 400ms (Start here and Search, opacity, 160ms). Leave and Find help are not in the sequence: they are painted at first paint. Reduced motion: everything at once, 120ms opacity. Trigger: page load, never replays on back/forward (`pageshow` with `persisted` sets the end state).

**GTL-2 · `the-gradient` as one scrubbable master (NEW technique; chapter `the-gradient`).** One `@keyframes gradient-scene` with seven stops at 0, 16.67, 33.33, 50, 66.67, 83.33 and 100%, each stop a dial position (needle angle, caption index, tolerance band). Drive it three ways with no duplicated logic: scroll (`animation-timeline: view()`), step buttons (set `animation-delay` to a negative multiple of the duration on a paused animation), and keyboard (same buttons). Critical detail from review-animations: write the delay directly on the needle and caption elements, not on a CSS variable on the parent, which forces a style recalculation for every child. Cost: about 1.2 KB CSS; a11y: the seven captions are real text in reading order, the scene is `aria-hidden` apart from the slider.

**GTL-3 · Nested timelines: three tolerance bands (REFINE; `the-gradient`).** Inside the master, three child sequences, one per test (freedom, repetition, response), each a `clip-path: inset(0 100% 0 0)` to `inset(0)` wipe of a flat band under the arc, 240ms, entering at the positions where the book says the test begins to matter. Bands are flat accent regions with a 1px ink outline (no glow). Reduced motion: bands are simply present at their final state for the current position.

**GTL-4 · `tweenFromTo` for position chips (NEW; table alternative and dial chips).** Seven chips (Rude to Abusive) under the dial. Tap or Enter on a chip moves the needle with the spring in GCORE-1 over about 280ms; moving between non-adjacent positions takes the same time (distance does not lengthen it). Reduced motion: instant.

**GTL-5 · Exit is the reverse of enter, faster (REFINE; sheets and cross-document transitions).** Exit plays at 0.75 of the enter duration along the same path (the timeline `reverse()` idea), so a sheet leaves the way it came. Exceptions: Leave and the crisis page get no exit animation at all, 0ms.

### (c) Warns against for this book
1. Chaining with `delay` instead of one sequence leads to drift; use offsets inside one sequence.
2. A looping or yoyo timeline anywhere (ambient motion near sensitive content).
3. Timeline playback controls shown to readers as a gimmick: the only reader-facing controls are the step buttons and the slider.

### (d) Top 3
1. GTL-2 scrubbable master. 2. GTL-1 labelled cover sequence. 3. GTL-3 tolerance bands.

---

## 3. gsap-scrolltrigger

### (a) Evidence of reading
- SKILL.md: "Scrub ties animation progress to scroll."

### (b) What this skill adds to The Weighing

**GST-1 · Pinned dial scene with native sticky and view timeline (NEW; `the-gradient`).** `section.scene { height: 600svh }`, child `position: sticky; top: 0; height: 100svh`. The needle rotates by `transform` only with `animation-timeline: view()` and `animation-range: entry 10% exit 90%`. Seven caption blocks swap by opacity inside seven equal `animation-range` windows. Only one section in the whole book is pinned (ui-ux-pro-max gsap rule: no more than one or two pins). Guard with `@supports (animation-timeline: view())`; otherwise and under reduced motion the seven positions stack as ordinary sections with a small static dial each. Cost: about 1 KB; a11y: no scroll-jacking, native scroll speed, find-in-page works.

**GST-2 · Section ticks on a side rail, orientation not progress (NEW; desktop rail, every chapter).** A 2px rail beside the text with one tick per h2. The tick of the section in view takes the accent via `:target-current` on `::scroll-marker` where supported (native, no JS) and a single IntersectionObserver elsewhere. No fill bar and no percentage (resolves the sheet A conflict about progress UI). Reduced motion: colour change only, no transition. Cost: about 0.4 KB.

**GST-3 · Snap that never fights the reader (REFINE; the three panel-style "twice" chapters).** `scroll-snap-type: y proximity` on the panel container, `scroll-snap-align: start` per panel, never `mandatory`, never `scroll-snap-stop: always`. Panels stay in the accessibility tree in order; find-in-page and keyboard paging still work. Reduced motion: snapping off.

**GST-4 · Line-draw for the two receipts (NEW; `the-two-errors-and-what-they-actually-cost`).** Each receipt's connecting path has `pathLength="1"`, `stroke-dasharray: 1`, and `stroke-dashoffset` 1 to 0 over `animation-timeline: view()`, `animation-range: entry 20% cover 55%`. The numbers are real text beside the path; a "Show as a table" disclosure carries both receipts. Reduced motion: path fully drawn.

**GST-5 · One observer replaces batch, once and toggleClass (REFINE; every chapter).** A single `IntersectionObserver` with `rootMargin: 0px 0px -15% 0px` adds `.in` to at most 8 `.settle` elements per chapter and then `unobserve`s each (the `once: true` behaviour). The gsap ui-ux rule applies: y offset 8 to 16px, never hide below-fold text without the GCORE-5 fallback. Cost: about 0.3 KB.

**GST-6 · Markers as a build-time inspector (NEW; delivery process).** `?scenes=debug` (only in the local dev build) draws each scene's start and end lines and the current progress as a fixed readout. It is the `markers: true` of this book and is stripped from the deployed output by the build script. Cost: 0 shipped.

**GST-7 · Horizontal scroll hijack refused, native overflow offered (REFINE; the weighing sheet and wide tables).** No `containerAnimation`. Wide tables become `overflow-x: auto` with `scroll-snap-type: x proximity`, a fade mask at the edge that has more (see VOC-7) and a visible "Scroll for more columns" hint line. Cost: about 0.2 KB.

### (c) Warns against for this book
1. Pinning more than one scene: pins fight native scroll and phones suffer.
2. `scrub` smoothing lag (`scrub: 1`) on anything that carries meaning: the reader should never wait for the needle to catch up.
3. Scroll-driven motion that moves body text: only rails, drawn paths and the dial scene move.

### (d) Top 3
1. GST-1 pinned dial scene. 2. GST-4 receipt line-draw. 3. GST-2 section ticks.

---

## 4. gsap-plugins

### (a) Evidence of reading
- SKILL.md: "Use during development only; do not ship."

### (b) What this skill adds to The Weighing

**GPL-1 · Flip becomes a view transition for "Show as a table" (NEW; dial and every figure with a table alternative).** `document.startViewTransition()` around the DOM swap with `view-transition-name: figure-surface`. The old and new boxes morph in height over 240ms `--ease-in-out`, with a 2px blur crossfade inside. Reduced motion: no transition call. Cost: about 0.3 KB; a11y: focus stays on the disclosure button.

**GPL-2 · Draggable plus Inertia as Pointer Events (NEW; dial).** `touch-action: pan-y` on the dial surface so vertical page scroll still works, `setPointerCapture`, velocity from the last three samples. On release: target = clamp(value + velocity times 0.12s), then snap to the nearest detent. Beyond the ends the needle moves at one quarter the finger distance (rubber-band resistance, no bounce). Multi-touch ignored after the first pointer. If the owner wants the full Inertia feel, the library route is about 18 KB and needs owner approval.

**GPL-3 · DrawSVG as the dash trick (REFINE; tolerance arc, receipts, ruler ticks).** `pathLength="1"` and `stroke-dashoffset`. Used for the arc's one-time draw on the cover (200ms, `--ease-out`) and the receipts (GST-4). Reduced motion: drawn.

**GPL-4 · MotionPath as `offset-path` (NEW; static dial fallback and the cover tick).** In the no-canvas version the needle tip marker travels the arc with `offset-path: path('M ...')` and `offset-distance`, so one definition of the arc drives labels, ticks and marker. Cost: 0.

**GPL-5 · CustomEase as build-time `linear()` (NEW; needle and sheets).** Sample the spring in GCORE-1 at 12 points and emit `--ease-needle`. About 120 bytes, identical feel on every browser, usable by CSS transitions as well as WAAPI.

**GPL-6 · SplitText at build time for the cover title only (REFINE; cover).** The title is static, so words are wrapped in spans by the build script, not at runtime. Stagger 40ms per word, clip-path reveal, 560ms cap. No runtime reflow, no `fonts.ready` race, screen readers still read one heading. Reduced motion: no stagger. Cost: about 0.2 KB markup.

**GPL-7 · Dial arc to straight ruler morph (MAYBE; dial at 360px width and below).** On the narrowest phones a straight seven-notch ruler is more legible than a 240-degree arc. Native `d: path()` interpolation works in Chromium only, so ship the crossfade (180ms) and treat the morph as an enhancement; MorphSVG would be needed for parity and is not recommended (about 15 KB, needs owner approval).

**GPL-8 · Plugins refused for stated reasons (REFINE; policy).** ScrambleText (changes the meaning of frozen words), CustomWiggle and CustomBounce (an error shake or bounce next to harm content), ScrollSmoother (scroll-jacking breaks find-in-page and reading), Physics2D (nothing to throw), Observer (wheel hijack).

**GPL-9 · A slow-motion inspector instead of GSDevTools (NEW; dev build).** `?motion=slow` sets `--motion-scale: 8` on `html`; every duration in the ledger is multiplied by it, so a reviewer can watch the 560ms cover entrance take 4.5 seconds and a Playwright run can capture frames at fixed offsets. Stripped from the deployed output.

### (c) Warns against for this book
1. Shipping any dev plugin (GSDevTools, markers) to production.
2. Importing a plugin to save 20 lines: every library here costs more than the platform equivalent.
3. Registering effects that cannot degrade: each plugin-style effect needs a static equivalent.

### (d) Top 3
1. GPL-2 pointer-event dial. 2. GPL-1 view-transition figure swap. 3. GPL-9 slow-motion inspector.

---

## 5. gsap-utils

### (a) Evidence of reading
- SKILL.md: "Omit the value argument to get a reusable function when the same range/config is used many times"

### (b) What this skill adds to The Weighing

**GUT-1 · A 0.4 KB `u.js`: clamp, mapRange, snap, normalize (NEW; dial).** Position 1 to 7 maps to angle with `mapRange(1, 7, -120, 120)`, a 240-degree arc. The function form (value omitted) gives a reusable `toAngle` and `toPos`. Detent magnets: `snap(1)` applied only within 6 degrees of an integer position, so the needle clicks into place but can still rest between positions while dragging. Reduced motion: no magnet animation, the snap applies on release.

**GUT-2 · Haptic detent, opt-in by capability (NEW; dial on Android).** On each integer crossing, `navigator.vibrate(6)` where supported and where reduced motion is not set (it is feedback, not motion, but follows the same preference). Not used on iOS (unsupported). No sound. Cost: 0.1 KB.

**GUT-3 · `wrap` for roving focus, deliberately not for the dial (REFINE; Tag deck, kit, contents).** Arrow keys wrap around inside the nine-tool deck and the kit grid (`wrap(0, 9)`). The dial does the opposite: Home and End clamp and arrows never wrap, because rude to abusive is a scale, not a loop.

**GUT-4 · Seeded determinism instead of `random` (NEW; chapter fingerprint).** Optional seven-tick glyph above each chapter title, tick heights from `mulberry32(hash(slug))`, so a chapter looks the same on every visit and in print. Five lines, about 0.3 KB, decorative (`aria-hidden`). Marked MAYBE: pure decoration, drop it if the ledger gets crowded.

**GUT-5 · `distribute` for stagger delay, with a hard cap (REFINE; kit grid and "From earlier").** Delay of item i = eased(i divided by (n minus 1)) times min(320ms, 40ms times n). Never more than 8 items animate, the rest are simply there.

**GUT-6 · `snap` for stepped controls (REFINE; reading settings, dial keyboard).** Text size steps 100, 112, 125, 140 percent by `snap`; dial arrow keys move by one position; Shift plus arrow moves by two; PageUp and PageDown jump to the previous and next of the three test thresholds. All steps are announced as text (see CPY strings).

**GUT-7 · `selector(scope)` as a hook convention (REFINE; all scripts).** Every script finds its elements through `[data-w="dial"]`, `[data-w="tag"]` and so on within one root, never by class names or global queries. Zero weight; keeps the single inlined module small and the Playwright selectors stable (see TEST-1).

### (c) Warns against for this book
1. `random()` anywhere visible: the same page must look the same to two readers and in print.
2. Mapping scroll to any number the reader reads as a score.
3. Wrapping or looping a severity scale.

### (d) Top 3
1. GUT-1 `u.js` dial math. 2. GUT-3 wrap versus clamp. 3. GUT-6 stepped controls.

---

## 6. gsap-performance

### (a) Evidence of reading
- SKILL.md: "Avoid animating huge numbers of properties on many elements at once; simplify or sequence if needed."

### (b) What this skill adds to The Weighing

**GPF-1 · One rAF scheduler (NEW; dial, scene, readout).** A single `tick(fn)` registry; the loop runs only while something is registered and removes itself at rest. No idle loops anywhere (zero frames when the reader is reading). `visibilitychange` and an IntersectionObserver unregister off-screen work. About 0.3 KB.

**GPF-2 · A compositor-only policy table (REFINE; every stylesheet).** Allowed to animate: `transform`, `opacity`, `clip-path` (paint only, small areas), `filter: blur()` at most 2px and only in crossfade swaps (Safari cost cap). Banned: `width`, `height`, `top`, `left`, `margin`, `padding`, `transition: all`. Theme switch is the one exception that repaints colour, and it is a single 320ms view-transition snapshot, not per-element transitions.

**GPF-3 · `will-change` has a lifecycle (REFINE; dial and sheets).** Set on `pointerdown` or on scene `animation-range` entry, removed at settle. Never in a stylesheet rule, never on text blocks, never "just in case."

**GPF-4 · A concurrency cap as a build check (NEW; gate).** At most 3 animations running in one viewport. The Playwright run samples `document.getAnimations().length` at 12 scroll positions and fails the page above 3 (excluding the paused scene animation).

**GPF-5 · ResizeObserver replaces `ScrollTrigger.refresh` (NEW; dial and scene).** Measure the dial box once at layout from a stable container, re-measure on `ResizeObserver` with a 100ms debounce, never from `innerHeight` (mobile URL-bar resize jitter, which sheet A already flagged). Cost: 0.2 KB.

**GPF-6 · A canvas fallback ladder (NEW; dial).** If `navigator.connection.saveData`, or `deviceMemory <= 2`, or `hardwareConcurrency <= 2`, or reduced motion is on, draw the static SVG dial (same geometry, needle jumps, no spring loop). The SVG is the baseline; canvas is the enhancement. Cost: the SVG already exists for the no-JS and print versions.

**GPF-7 · A frame-time probe in the gate (NEW; test).** `PerformanceObserver` on `long-animation-frame` during a scripted dial drag and a scripted scene scroll. Fail if more than 2 frames exceed 50ms on the throttled-CPU profile (4x slowdown). Output the numbers into the review folder.

**GPF-8 · `content-visibility: auto` on chapter sections (REFINE; long chapters).** `contain-intrinsic-size: auto 800px` per section so a 3,000-word chapter lays out only what the phone shows. Keep find-in-page working (it does in current engines) and do not apply it above the fold or to anchored headings.

### (c) Warns against for this book
1. Pinning, parallax or per-letter animation on a low-memory phone: the audience reads on old phones at night.
2. Hundreds of simultaneous tweens: the kit grid and contents map are static until first view.
3. Treating a smooth number on a fast laptop as proof: the gate throttles CPU.

### (d) Top 3
1. GPF-6 SVG-first with canvas as enhancement. 2. GPF-1 one scheduler. 3. GPF-7 frame-time probe.

---

## 7. animation-vocabulary

### (a) Evidence of reading
- SKILL.md: "Turn a vague description of a motion or effect into the precise term, so the user knows what to ask for."

### (b) What this skill adds to The Weighing

**VOC-1 · A named motion dictionary: every motion carries a glossary term (NEW; design contract and ledger).** Each row of the motion ledger names its effect in the glossary's words so a builder or reviewer cannot misread it. Examples: dial drag = Drag plus Rubber-banding plus Momentum; dial detents = Stepped animation; `the-gradient` = Scroll-driven animation plus Line drawing; theme switch = Continuity transition (origin-aware reveal); sheets = Slide in with Direction-aware exit; glossary card = Origin-aware animation; quiz answer = Reveal; wide table edge = Mask. Zero weight; a refinement that prevents "make it feel springy" ambiguity. About a dozen rows.

**VOC-2 · Theme switch as an origin-aware circular reveal (NEW; Night/Paper switch on every page).** `document.startViewTransition()`, then animate `::view-transition-new(root)` with `clip-path: circle(0 at var(--sx) var(--sy))` to `circle(150vmax at var(--sx) var(--sy))`, 320ms `--ease-in-out`, where (--sx, --sy) is the centre of the switch that was tapped. Old snapshot stays under it. Reduced motion and no `startViewTransition`: instant swap. Interruptible: a second tap calls `skipTransition()`. a11y: the switch keeps focus, status line announces the result (CPY-3). Cost: about 0.4 KB.

**VOC-3 · The 60-second weigh as a guided minute with a stepped clock (NEW; `the-60-second-weigh`).** The chapter is ten short steps for a minute and a decision. Add a reader-started "Start the minute" button: ten steps, 6 seconds each (a Stepped animation, `steps(10, end)` on a thin 3px bar), each step highlighted in turn with a colour change only, digits in `font-variant-numeric: tabular-nums`. It guides and never blocks: the reader can tap any step, pause, or ignore it. No sound, no vibration, no "time's up." Reduced motion: no bar, just the highlighted step and the digits. a11y: timer has a visible Pause (WCAG 2.2.2), `aria-live` off, a polite status only when the reader presses Pause or Reset. Cost: about 0.6 KB.

**VOC-4 · Before/after crop slider (NEW; `screenshots-and-what-they-leave-out`).** The chapter's own example, drawn: a clip-path wipe between "what the screenshot shows" and "the whole thread" using the chapter's existing quoted messages (no new prose; needs a content check against the chapter). Divider is a 44px-wide handle, `role="slider"`, arrow keys move 5 percent, `aria-valuetext` "Showing 40 percent of the full thread." Both versions available as plain text in a "Show as text" disclosure. `touch-action: pan-y` so scrolling still works. Reduced motion: the slider moves only when the reader moves it (no intro sweep). Cost: about 0.7 KB.

**VOC-5 · Origin-aware glossary cards (NEW; every chapter, A to Z terms).** A defined term opens a small card that grows from the term: native `popover` plus CSS anchor positioning, `transform-origin` at the term, scale 0.96 to 1 and opacity 0 to 1, 160ms `--ease-out`, exit 100ms. Never from `scale(0)`. Esc closes and returns focus; the card contains a link to the A to Z entry. Reduced motion: opacity only. Cost: about 0.5 KB; a11y: not a tooltip, a real disclosure that works on touch.

**VOC-6 · Undo instead of hold-to-confirm for "Clear the sheet" (REFINE; `weighing-sheet`).** The glossary's Hold to confirm is the obvious fit for clearing typed text, but a hold excludes people with tremor or motor limits. Default: press once, the sheet clears, a persistent status line offers "Undo" until dismissed. Optional prototype variant (PROTO-5): a hold with an 800ms linear clip-path fill and a 200ms release snap. Pick by the prototype, accessibility floor decides ties.

**VOC-7 · Mask fade on scrollable tables (NEW; every wide table and the weighing sheet).** A `mask-image: linear-gradient(to right, #000 calc(100% - 24px), transparent)` on the scroll container only when it can scroll right (set by a one-time check at layout), which tells the reader there is more without any arrow. No animation. Cost: 0.2 KB.

**VOC-8 · Reveal, not fade, for quiz answers (REFINE; recall batches).** Sheet A chose an instant fade. Alternative: a top-to-bottom Reveal, `clip-path: inset(0 0 100% 0)` to `inset(0)` over 160ms `--ease-out`, so the answer uncovers where the question was. Frequency: once per answer, tens a session at most; near-imperceptible. Reduced motion: instant. Resolution: prototype both (PROTO-7).

**VOC-9 · A named refusal list (NEW; design contract).** Terms the book does not use, with the reason: Marquee, Pulse, Float, Idle animation (ambient motion near harm content), Shake/Wiggle (error theatre), Ripple, Typewriter, Skeleton/Shimmer (static HTML never loads), Parallax (vestibular), Number ticker (a number the reader reads as a score), Bounce and Pop in (nothing cute near "abusive"). Cost: 0; this stops the "just add a little" drift.

### (c) Warns against for this book
1. Spring "Bounce" and "Pop in": both are named in the glossary as playful; the book is not.
2. Perceptual duration used as an excuse to stretch a transition: UI stays under 300ms.
3. "Idle animation" on the dial to invite touch: the first line, "Drag the needle," does that job.

### (d) Top 3
1. VOC-2 circular theme reveal. 2. VOC-4 crop slider. 3. VOC-3 guided minute.

---

## 8. find-animation-opportunities

### (a) Evidence of reading
- SKILL.md: "A short list of high-conviction opportunities beats a long wishlist."

### (b) What this skill adds to The Weighing

Each row passes the four-question gate (frequency, purpose, speed, function). Surviving candidates:

| # | Location | Today | Purpose | Frequency | Suggested motion (exact) |
|---|---|---|---|---|---|
| FIND-1 | Dock (Contents, Search, Next) | fixed, always covering text | Preventing a jarring change, spatial consistency | Tens/day | Hide on scroll down past 24px, show on scroll up: `translateY(100%)` and back, 200ms hide / 160ms show, `--ease-out`, transform only. Leave and Find help sit in their own fixed chip and never move. Reduced motion: no slide, the dock is simply visible. Stays visible while any dock control has focus. NEW |
| FIND-2 | "Show as a table" disclosure | content snaps open | Preventing a jarring change | Occasional | `details::details-content` with `content-visibility` and `block-size` using `interpolate-size: allow-keywords`: 220ms `--ease-out`, opacity 0 to 1 over 160ms. Reduced motion: instant. REFINE |
| FIND-3 | Copy this card (Tag) | label changes with no bridge | Feedback | Tens/day for heavy users | Press `scale(0.97)` 120ms; label swaps "Copy this card" to "Copied" with a 2px blur crossfade, 140ms; status line carries the result. Keep sheet A's tag tear out of this path (REV-3). REFINE |
| FIND-4 | Contents sheet | not yet specified | Spatial consistency | Occasional | Bottom sheet `translateY(100%)` to 0, 300ms `--ease-drawer`; backdrop opacity 200ms; swipe-to-dismiss dismisses when velocity exceeds 0.11 px per ms or past 40 percent; rubber-band upwards with resistance 0.25; `<dialog>`. Reduced motion: 120ms opacity. NEW |
| FIND-5 | "From earlier" strip (recall) | appears at once | Preventing a jarring change, group entrance | Once per chapter | At most 4 cards, 40ms stagger, opacity 0 to 1 and translateY 8px to 0, 220ms `--ease-out`, played once on first view. Reduced motion: all at once, opacity only. REFINE |
| FIND-6 | Next link, cross-document | full-page flash | Preventing a jarring change | Dozens in a sitting | `@view-transition { navigation: auto }`; only the article h1 and body crossfade, opacity 0 to 1, 120ms; no slide, no scale. Leave and the crisis page opt out (no transition). Reduced motion: none. REFINE of sheet A C8 |
| FIND-7 | Movement change | name line swaps silently | State indication | A handful of times in the whole book | When the next chapter begins a new movement, the movement line cross-fades 160ms and the active strip segment changes colour (no movement of the strip). Reduced motion: instant. REFINE |
| FIND-8 | Dial detent crossing | no feedback beyond the needle | Feedback | Dozens per use | The nearest tick label goes from ink2 to ink with the accent underline block, 80ms; no scale pop. Optional haptic (GUT-2). Reduced motion: colour change only, unchanged. NEW |
| FIND-9 | Gate result (the seven-line safety gate) | text appears | State indication | Rare | Result card opacity 0 to 1, 200ms. Delight tier is rare, but this is a gravity chapter, so: no celebration, no seal flourish, fade only. REFINE of "gate seal" |

**Rejected (the required second part):**
- Search overlay opened by `/` or by the Search button: keyboard-initiated and used all day. **Rejected: 0ms, never animate.**
- Keyboard command sheet (`?`) and every focus jump: **Rejected, same rule.**
- Leave, Find help, crisis page entry: **Rejected on purpose: the reader must see the result of the tap immediately.**
- Dial idle wobble or "breathing" to invite touch: **Rejected: purpose is "looks alive", which is not on the list.**
- Search results appearing with a stagger: **Rejected: data the reader is scanning should not move for style.**
- Chapter text reveal on scroll (line by line): **Rejected: frequency is every paragraph; hinders reading.**

**Verdict.** The book needs very little motion: the cover (once), the dial (the one object that earns it), one pinned scene, the theme reveal, three sheets and a handful of feedback beats. The highest-leverage suggestion is FIND-1, because it recovers screen height on every chapter page on a phone without touching safety controls.

### (c) Warns against for this book
1. Cover entrance longer than 560ms or replayed on back/forward.
2. Any delight beat inside a gravity chapter.
3. Auto-hiding the dock without keeping Leave and Find help fixed.

### (d) Top 3
1. FIND-1 dock slides away, Leave stays. 2. FIND-4 contents sheet with velocity dismissal. 3. FIND-2 animated disclosure.

---

## 9. improve-animations

### (a) Evidence of reading
- SKILL.md: "A short list of high-confidence, high-leverage plans beats a long padded one"

### (b) What this skill adds to The Weighing

The skill audits existing motion, so on a design that does not exist yet its lens becomes: write the standards and the plans before the code, so the build has nothing to be audited for later.

**IMPR-1 · One motion token sheet (REFINE; stylesheet root).** Curves in the token table at the top (`--ease-out`, `--ease-in-out`, `--ease-drawer`, `--ease-needle`) and durations `--d-press: 120ms`, `--d-small: 180ms`, `--d-sheet: 300ms`, `--d-scene: 560ms`. Plans extend these, never invent parallel ones. Cost: 0.3 KB.

**IMPR-2 · A frequency map as a design table (NEW; design contract).** Every surface assigned a tier before motion is chosen: 100+/day (keyboard, search open, focus) = none; tens/day (dock, Next, copy, detent) = near-imperceptible; occasional (sheets, theme, disclosure, glossary card) = standard; rare (cover, `the-gradient`, first visit) = full budget; gravity chapters = capped at occasional-tier opacity only whatever the surface.

**IMPR-3 · Self-contained plan files per effect (NEW; `plans/` folder in design).** One file per motion: `NNN-slug.md` with the exact file path, current code excerpt (none at first), target values, ordered steps, hard scope, a feel-check step (view at `?motion=slow`, then real speed on a phone) and a reduced-motion variant. About 12 plans. They let a cheaper model build each effect with no taste required.

**IMPR-4 · The keyboard-never-animates rule, written down (NEW; every interaction).** Exempt list with 0ms: search open and close, Contents jump, skip link, focus ring, `?` command sheet, `n`/`p` chapter keys, Esc. A keyboard reader repeats these hundreds of times.

**IMPR-5 · Asymmetric timing table (REFINE; press, drag, sheets).** Deliberate phase slower, system response fast: grab and engage the dial 160ms, release and settle 280ms; sheet open 300ms, close 225ms; copy press 120ms, label swap 140ms. Never symmetric on press and release.

**IMPR-6 · Interruptibility spec (NEW; test list).** Transitions (retargetable): theme switch, sheets, disclosure, press, dial. Keyframes (one-shot, may restart): cover entrance, `the-gradient` scrub, receipts draw. Test: tap Next twice in 100ms, tap the theme switch three times, drag the dial during its own settle; nothing may jump to the start. See TEST-6.

**IMPR-7 · A personality statement for cohesion (NEW; design contract).** "Crisp instrument: one curve family, no bounce, no overshoot, nothing moves on its own except the cover once." Any proposal in this sheet or sheet A that bounces is cut. Zero cost.

**IMPR-8 · Blur bridges for two-state swaps (REFINE; table/dial swap, label swaps).** Where a crossfade shows two overlapping states, add `filter: blur(2px)` during the 140 to 240ms swap (under the 20px cap, light enough for Safari). Used in GPL-1, FIND-3.

**IMPR-9 · `@starting-style` for every entering element (REFINE; popovers, sheets, cards).** Entry without JS and with interruptible transitions: `opacity: 0; translate: 0 8px` as the starting style. Replaces mount-flag scripting. Reduced motion overrides the transform to none.

**IMPR-10 · A `reconcile` pass as a release step (NEW; process).** Before the owner sees a build, re-check the plan folder against the code: mark done, retire stale. The owner's complaint about "done meaning nothing failing" is answered by a status column that says which planned effects exist and which do not.

### (c) Warns against for this book
1. `transition: all`, `scale(0)` and `ease-in`: banned on sight.
2. Writing plans for motion that fails the frequency map: "make it feel alive" is not a plan.
3. Long plan documents nobody runs: a plan is a build instruction with a verification step.

### (d) Top 3
1. IMPR-2 frequency map. 2. IMPR-3 plan files. 3. IMPR-4 keyboard-never-animates.

---

## 10. review-animations

### (a) Evidence of reading
- STANDARDS.md and SKILL.md: "When unsure whether motion feels right, the strongest move is often to delete it."

### (b) What this skill adds to The Weighing

**REV-1 · The ten standards as the book's motion constitution (NEW; one page in the design contract).** Justified, frequency-appropriate, responsive easing, sub-300ms UI, origin and physical correctness, interruptible, GPU-only, accessible, asymmetric enter/exit, cohesive. A proposed effect that fails one is a rewrite, not a debate.

**REV-2 · `scripts/motion-gate.mjs` (NEW; deliverable).** Static pass over the output CSS: fail on `transition: all`, any `ease-in` on UI, a duration above 300ms outside a block tagged `/* scene */`, an animated property outside the whitelist (transform, opacity, clip-path, filter, color-mix paint on the theme swap), any `@keyframes` with no `prefers-reduced-motion` counterpart, any `:hover` motion not inside `(hover: hover) and (pointer: fine)`, any `scale(0)`. Runtime pass: list `document.getAnimations()` names, durations and targets on the cover, one chapter and `the-gradient`. About 120 lines, no dependencies.

**REV-3 · A deletion-first kill list (NEW; proposals already on the table).** Remedial hierarchy step 1 is delete. Candidates: the plate parallax (cut: vestibular, low value), any idle needle drift (cut), progress-bar fills (cut: orientation only), stagger beyond 8 items (cut), the Tag tear on Copy (replace with press plus label swap, FIND-3, because copy is a tens-per-day action and the physical tear is a 400ms decoration), and any celebratory gate result (cut, FIND-9). Net effect: fewer motions to build, test and explain.

**REV-4 · Reduced motion means gentler, not zero (REFINE; per-effect table).** Keep opacity and colour, drop translate, scale, draw and parallax. Cover: 120ms opacity. Theme: instant. Sheets: 120ms opacity. Scene: stacked static. Disclosure: instant. Glossary card: opacity 100ms. Dial: needle set. A table in the ledger with one column per effect so none is forgotten.

**REV-5 · Hover is gated and touch gets `:active` (REFINE; every control).** Hover colour only, inside `@media (hover: hover) and (pointer: fine)`. Touch: `:active` press at 120ms, nothing sticky after the finger lifts. The sheet A resolution stands.

**REV-6 · A `transform-origin` table (NEW; design contract).** Glossary card: the term. Dial needle: the pivot. Contents sheet: bottom centre. Theme reveal: the switch. Tag press: centre. Modals and sheets that appear centred keep centre. Review rule: no popover scales from its own middle.

**REV-7 · Motion review ritual with contact sheets (NEW; process and review folder).** For each effect, Playwright captures frames at 0, 50, 100, 200, 300ms and settled, at 390px width, normal and reduced, and writes a contact sheet to `review/motion-frames/`. The reviewer reads the sheet (not a description of it) and the verdict row says approve or block. A "feel-check on a real phone" line stays manual.

**REV-8 · A catch on the scrub technique (REFINE; `the-gradient`, GTL-2).** Do not drive child transforms from a CSS variable on the parent (a style recalculation for every child): write `animation-delay` or `transform` on the needle element directly, and scope any variable to the one element that reads it. Add to REV-2 as a lint on `style.setProperty('--` followed by a parent selector.

**REV-9 · Cohesion by surface speed (NEW; design contract).** Fastest: gate, Leave, search, copy (100 to 140ms). Medium: dial, sheets, disclosure (160 to 300ms). Slowest: cover and scene (560ms, once). Reading pages are the quietest surface in the book.

### (c) Warns against for this book
1. "Approved because nothing failed": the owner named this failure; approval needs the contact sheet read.
2. Reduced motion implemented as a blanket `animation: none` that leaves elements stuck at opacity 0.
3. A "feel" argument for keeping a decoration: the default is delete.

### (d) Top 3
1. REV-2 motion gate script. 2. REV-3 kill list. 3. REV-7 contact sheets.

---

## 11. web-accessibility

### (a) Evidence of reading
- SKILL.md: "Goal: make content usable by everyone, including people with disabilities."

### (b) What this skill adds to The Weighing (enhancements, not pass/fail)

**WA-1 · A designed High contrast theme, the third look (NEW as a sheet; all pages; follows `prefers-contrast: more`, also a switch option).** Ground `#000000`, ink `#FFFFFF`, ink2 `#E6E6E6`, control edges 3px `#FFFFFF`, accent `#FFE066` as flat fill with `#000` text (contrast 14:1 or better), no hairlines, no tinted ramp (the seven-step ramp becomes seven distinct patterns plus text). Targets WCAG 1.4.6 (AAA 7:1) rather than the AA floor. Cost: about 0.8 KB CSS from the same tokens; a11y: the point.

**WA-2 · A designed forced-colours version (NEW; all pages).** Under `@media (forced-colors: active)` the dial uses `CanvasText`, `Highlight` and `GrayText`, the needle is `Highlight`, ticks and labels stay as real text, the Plate is hidden, borders are `ButtonBorder`. Tested in Playwright with `forcedColors: 'active'`. Cost: about 0.4 KB.

**WA-3 · Dragging has a single-pointer path built in (REFINE; dial and crop slider, WCAG 2.5.7).** Two 48px step buttons flank the dial ("One step less severe", "One step more severe"), the seven chips (GTL-4) are tappable, and the crop slider has +/- buttons. Drag is the enhancement, taps are the baseline.

**WA-4 · Consistent help, by position (REFINE; every page, WCAG 3.2.6).** Find help is the second control in the same chip as Leave, in the same corner, in the same order, on all 68 pages and the 404. Documented as an invariant, checked in TEST-3.

**WA-5 · A keyboard command sheet (NEW; every page, desktop).** `?` opens a `<dialog>` listing the keys: `/` search, `g` then `c` contents, `n` and `p` next and previous chapter, `t` cycle theme, `h` find help, and Escape pressed twice within 800ms leaves the page now. Each key only fires when no input has focus and no modifier is held. The sheet is also reachable by a visible "Keyboard shortcuts" link in the footer so it is not a hidden feature. Cost: about 0.7 KB.

**WA-6 · A skip-link ladder (NEW; chapter pages).** Three skip links appear on focus in this order: "Skip to the chapter", "Skip to the short answer", "Skip to the recall and field card". The chapter template already has these landmarks (short answer, argument, memory device, recall, field card), so each skip link is an anchor to an existing `id`. `scroll-margin-top` equals the header height. Cost: about 0.2 KB.

**WA-7 · A calm live region for the dial (NEW; dial).** One stable empty polite `role="status"` region, filled on settle (not per frame): "Position 4 of 7: unkind." Not `aria-live="assertive"`. During keyboard stepping each press updates `aria-valuetext` and the status once; dragging announces only on release.

**WA-8 · Text spacing and zoom survive by test, as a feature (NEW; harness).** A Playwright pass injects the WCAG 1.4.12 override (line-height 1.5, paragraph spacing 2em, letter spacing 0.12em, word spacing 0.16em) and 200 percent and 400 percent zoom (320px reflow); the dial reflows to a stacked layout (arc above, chips below), the dock becomes a single row, nothing clips. Deliverable: the pass and its screenshots (TEST-5).

**WA-9 · A Text only view (NEW; reading settings).** One switch removes the Plate, scene tints, chapter fingerprint glyphs and all motion, keeps typography and tags. It is a designed view, not an accident: a flat, fast, quiet version for slow phones, screen magnifier users and anyone who wants only words. Carried by the page address like the other settings. Cost: about 0.3 KB.

**WA-10 · Focus is designed, not left to the browser (REFINE; every control).** 3px outline, `outline-offset: 2px`, colour from a focus token that clears 3:1 against both the control and the ground in Night, Paper and High contrast (accent ring in Night, `#121518` ring on Paper). Never `outline: none`. The dock and header get `scroll-padding` so a focused control is never hidden behind them (2.4.11).

### (c) Warns against for this book
1. A score of 100 from an automated audit is not conformance: the manual keyboard and screen-reader walk is the gate.
2. `aria-label` that contradicts visible text on Leave and Find help.
3. Timeouts and auto-advancing anything: none exists, none should be added.
4. Colour-only status on the seven-step ramp: each swatch carries a number and a name.

### (d) Top 3
1. WA-1 High contrast theme. 2. WA-3 step buttons and chips next to the dial. 3. WA-9 Text only view.

---

## 12. better-accessibility

### (a) Evidence of reading
- SKILL.md: "When unsure, take the platform default over a custom rebuild, and remove ARIA rather than add it."

### (b) What this skill adds to The Weighing

**BA-1 · Every sheet is a native `<dialog>` (REFINE; Contents, Search, Reading settings, keyboard sheet, Find help).** `showModal()` makes the background inert and handles Escape; focus moves in on open and returns to the opening control on close. `overscroll-behavior: contain` inside. No custom focus-trap code. Cost: saves about 1 KB over a hand-rolled trap.

**BA-2 · Roving tabindex on composite widgets (NEW; Tag deck, kit grid, dial chips).** One tab stop per group, arrows move within it, Home and End jump. The dial is a single `role="slider"` with Home, End, arrows, Page keys; the seven chips are a `role="radiogroup"` so a screen reader user can hear "unkind, 4 of 7, selected." Cost: about 0.5 KB.

**BA-3 · Names that contain the visible label (REFINE; Leave, Find help, icon-plus-text buttons).** Leave: visible text "Leave", accessible name "Leave this page now". Find help: visible "Find help", name "Find help now". The name starts with the visible text so voice control ("tap Leave") works.

**BA-4 · Stable empty polite regions for every status (NEW; theme, copy, search count, sheet cleared).** One `role="status"` node per page rendered empty at load, text injected on events: "Paper theme on.", "Card copied.", "7 pages match.", "Sheet cleared." `role="alert"` is reserved for a failed copy or a failed search load. Cost: 0.2 KB.

**BA-5 · Presence, not `disabled`, for edges (REFINE; Previous on the first chapter, Next on the last).** The control is simply absent; where a position must stay, use `aria-disabled="true"` and keep it focusable with a visible reason ("This is the first page"). Never `disabled` plus a tooltip.

**BA-6 · Alt text by purpose, table written out (NEW; images and figures).** Plate: `alt=""` (decorative; the title carries the meaning). Dial: functional, the slider's label. Receipts and unit charts: informative, a one-sentence `alt` plus a long description in "Show as a table". Tag glyphs: `aria-hidden`. Full strings in CPY-9.

**BA-7 · Document title and focus on same-document changes (REFINE; sheets, scene).** Title pattern "The naming test · IV The tests that work · The Weighing". When the scene or a sheet changes what is shown, focus moves to the new region's heading only if the reader caused it by keyboard. Cross-document navigation needs nothing extra.

**BA-8 · Nothing moving for more than five seconds without a Pause (REFINE; guided minute only).** The only moving thing that lasts longer than five seconds is the 60-second guided minute (VOC-3), and it has a visible Pause and Reset. The cover entrance is 560ms and the dial moves only on touch.

**BA-9 · Labels, never placeholders, for the few inputs (NEW; Search and weighing sheet).** Visible `<label>` for Search ("Search the book") and every sheet field, `autocomplete="off"` (not auth), `spellcheck="false"` on search, `enterkeyhint="search"`, never block paste. Validation is by submit and inline, never by disabling a button. The weighing sheet's fields keep their text if the reader switches theme.

**BA-10 · Reflow at 320px and text resize to 200 percent by construction (REFINE; layout).** `min-height` on text containers, never fixed height; the dial's box is `aspect-ratio` with `max-inline-size: min(100%, 420px)`; no `maximum-scale`. Verified in TEST-5.

### (c) Warns against for this book
1. ARIA added to prop up a custom control that a `<button>` or `<dialog>` already does.
2. A Leave button rebuilt as a styled `div`.
3. A tooltip as the only carrier of meaning on a phone.

### (d) Top 3
1. BA-1 native dialogs. 2. BA-4 stable status regions. 3. BA-2 roving tabindex and a radiogroup of positions.

---

## 13. web-design-guidelines

### (a) Evidence of reading
- SKILL.md: "Review files for compliance with Web Interface Guidelines."
- Fetched from the source URL named in SKILL.md (curl, 2026-11-30), `command.md`: "URL reflects state—filters, tabs, pagination, expanded panels in query params"

### (b) What this skill adds to The Weighing

**WDG-1 · Deep-linkable state everywhere (REFINE; dial, tables, sheets, search).** `/scale/the-gradient#unkind` opens the dial at position 4; `#table` opens the table alternative; `/scale/search?q=boss&in=tools` is a real URL; `?theme=paper&size=125&text=1` carries settings (sheet A C10). Share links, bookmarks and back/forward all behave. `history.replaceState`, not push, for dial moves (no back-button spam).

**WDG-2 · Leave never triggers a "leave site?" prompt, and replaces history (NEW; Leave control).** The guidelines suggest warning before navigation with unsaved changes. The only page with typed text is the weighing sheet; there the prompt is a footgun for a person escaping. Rule: no `beforeunload` handler anywhere; Leave does `location.replace()` to a neutral destination so Back does not return to the book. Documented, and tested in TEST-3.

**WDG-3 · A matched `color-scheme` and `theme-color` per theme (NEW; every page).** `color-scheme: dark light`, two `<meta name="theme-color" media="(prefers-color-scheme: ...)">`, and the switch updates the same meta when the reader overrides. Scrollbars, form controls and the browser chrome match Night, Paper and High contrast (native `<select>` gets explicit colours for Windows dark mode). Cost: 0.2 KB.

**WDG-4 · Touch hygiene on the dial and sheets (NEW; dial, dialogs).** `touch-action: pan-y` on the dial surface and `manipulation` elsewhere (no double-tap delay), `-webkit-tap-highlight-color: transparent` set deliberately with a visible `:active` instead, `overscroll-behavior: contain` in sheets, `user-select: none` only while dragging the needle.

**WDG-5 · Safe areas for the dock and Leave chip (REFINE; phones).** `padding-bottom: max(12px, env(safe-area-inset-bottom))`, same for left and right in landscape notches; `viewport-fit=cover` set. The chips are never half under the home indicator.

**WDG-6 · Typographic hygiene as a build lint (NEW; build step).** `…` not `...`, curly quotes, non-breaking spaces in "chapter 12 of 14" and "10 min", `text-wrap: balance` on headings and `text-wrap: pretty` on body, `font-variant-numeric: tabular-nums` on numbers, `translate="no"` on the title "The Weighing" in navigation. A 40-line lint over the generated HTML (coordinates with the strings lint, SLOP-9).

**WDG-7 · Images and fonts never shift the page (REFINE; Plate, figures, fonts).** Explicit `width` and `height` on every `<img>` and SVG, the Plate `fetchpriority="high"` above the fold and every other figure `loading="lazy"`, `<link rel="preload" as="font" crossorigin>` only for Literata roman and Bricolage 700 subsets with `font-display: swap` and size-adjusted fallbacks.

**WDG-8 · Interruptible animation, as a table in the ledger (REFINE; see IMPR-6).** Each effect marked transition (retargets) or keyframe (restarts), with the SVG rule: transforms on a `<g>` with `transform-box: fill-box; transform-origin: center`.

**WDG-9 · Links are links (NEW as a check on the new interactions; chips, contents map, tags).** Contents map nodes, tag chips, "Next" and breadcrumbs are `<a href>`, so Cmd/Ctrl-click, middle-click and long-press "open in new tab" work. Only actions (Copy, theme, step) are buttons.

**WDG-10 · Destructive actions get an undo window, not a modal (REFINE; Clear the sheet).** See VOC-6. A persistent "Sheet cleared. Undo" status, no `confirm()`.

### (c) Warns against for this book
1. "Title Case for headings and buttons" (the fetched guidelines) conflicts with the book's sentence case: sentence case wins.
2. Preconnect and CDN advice: nothing is preconnected, nothing is third-party.
3. A "Warn before navigation" handler: see WDG-2.

### (d) Top 3
1. WDG-2 Leave exempt from every prompt. 2. WDG-1 deep-linkable dial and settings. 3. WDG-3 matched colour scheme and theme colour.

---

## 14. web-perf

### (a) Evidence of reading
- SKILL.md: "Don't prioritize changes with 0ms impact."

### (b) What this skill adds to The Weighing (performance as features)

**PERF-1 · "This page weighs 41 KB." (NEW; footer of every page).** A build-time number: transferred gzip size of this page including its inline CSS and JS, written as a line in the footer and on the About page: "This page weighs 41 KB. The whole book, every page, weighs 3.1 MB." It is on-brand (the book is called The Weighing), honest, and turns the weight budget into something the reader can see. Cost: 0.1 KB; a11y: plain text.

**PERF-2 · Per-page-type weight budgets in the gate (NEW; build gate).** Proposed (to be measured): chapter page 55 KB gz including fonts; cover 70 KB (dial script and Plate); interlude 25 KB; kit pages 45 KB; crisis page 20 KB and no JS needed. The gate fails a page over budget and prints the biggest contributors.

**PERF-3 · Fonts as the largest line item, handled once (REFINE; every page).** Two variable families, Latin-only subsets, no italic file. Literata roman (wght axis, opsz fixed at 24 for body to cut the subset) about 38 KB woff2; Bricolage Grotesque (wght and wdth axes) about 34 KB; preload only these two; `font-display: swap` with `size-adjust`, `ascent-override` fallbacks so CLS is 0. Total about 72 KB, less than the current six files.

**PERF-4 · Instant next chapter by same-origin speculation (NEW; Next link).** A `<script type="speculationrules">` with `prefetch` (not prerender) for the next chapter only, `eagerness: moderate`. Never for Leave, Find help or the crisis page; off under `saveData`. No third party, nothing stored beyond the browser's normal HTTP cache. Cost: 0.15 KB.

**PERF-5 · The cover's LCP is text, not the Plate (REFINE; cover).** The title is the largest contentful paint (system fallback until the font swaps), the Plate loads after with `fetchpriority="low"`, and the dial shows its static SVG before the canvas takes over. Target: LCP under 1.2s on a throttled 4G profile.

**PERF-6 · INP budget for the dial (NEW; dial).** Handlers are passive where possible, work per pointer move is under 2ms (one transform write), and `aria-valuetext` is throttled. Target: INP under 100ms in the harness drag test (GPF-7).

**PERF-7 · The static-first reading path (REFINE; architecture).** Every chapter is complete readable HTML with zero JS; JavaScript only enhances (dial, scene, sheets, search). This is both a performance feature (no hydration) and a safety one (works on a dying phone). Test with JS disabled (TEST-1).

**PERF-8 · Images: one Plate, optimised, with a real size (REFINE; Plate).** WebP or AVIF at 2 sizes via `<picture>` with explicit dimensions (about 40 KB and 90 KB), a CSS gradient fallback tuned to the Plate's mean colour so there is no flash. Painted-image grain is baked in; no runtime filters.

**PERF-9 · The weight budget visible to the owner (NEW; review folder).** The gate writes `review/weight.md` on every build: page type, bytes, budget, headroom, and the three largest assets. The owner sees the cost of "BOLD ambition under a small weight budget" as a table, not a feeling.

### (c) Warns against for this book
1. A service worker or Cache Storage for "offline reading": it would leave a reading history on a shared phone. Refused.
2. Prefetching anything sensitive or any page the reader did not signal interest in.
3. Optimising a 0ms-impact item: the skill's own rule. The CSS is small already; fonts and the Plate are where the bytes are.

### (d) Top 3
1. PERF-1 "This page weighs". 2. PERF-3 font diet. 3. PERF-4 next-chapter prefetch.

---

## 15. webapp-testing

### (a) Evidence of reading
- SKILL.md: "To test local web applications, write native Python Playwright scripts."

### (b) What this skill adds to The Weighing (test harnesses as deliverables)

The skill's decision tree says static HTML is read directly to find selectors, then scripted. The pages are static and use the `data-w` hook convention (GUT-7), so every script below is short.

**TEST-1 · `scripts/weighing-matrix.py`: the page matrix (NEW; deliverable).** For the cover, `the-gradient`, one gravity chapter, the gate, the kit, search and the 404: widths 375, 768, 1440; themes Night, Paper, High contrast; reduced motion on and off; forced colours; JavaScript disabled. Per cell: console clean, `scrollWidth <= innerWidth + 1`, nothing stuck at `opacity: 0` after scroll, one screenshot. Output a contact sheet. About 90 lines using `sync_playwright()` with `wait_for_load_state('networkidle')`.

**TEST-2 · Dial fuzz test (NEW; dial).** Press ArrowRight and ArrowLeft randomly 200 times with a seeded RNG, plus Home, End and Page keys; after every press assert that `aria-valuenow`, the visible needle angle (read from the transform), `aria-valuetext` and the table row marked current all agree, and that the value never leaves 1 to 7.

**TEST-3 · The safety suite (NEW; deliverable and release blocker).** On every page: Leave and Find help exist, are the first two focusable controls after the skip link, measure at least 44px, are not inside anything with `aria-hidden`, and carry no transition or animation. Clicking Leave must navigate within 300ms to the neutral address and `history.length` must not grow (replace), with no dialog event fired. Find help opens within one tap. This is the one test whose failure blocks a deploy.

**TEST-4 · Privacy suite (NEW; deliverable).** After a scripted visit of 10 pages, theme switches, a search and settings changes: `localStorage`, `sessionStorage`, `document.cookie`, `indexedDB.databases()`, `caches.keys()` and `navigator.serviceWorker.getRegistrations()` must all be empty; the request log must contain no host except the site and `static.cloudflareinsights.com`. Output the request list.

**TEST-5 · Text spacing, zoom and reflow suite (NEW; deliverable).** Inject the 1.4.12 text-spacing stylesheet, set 200 and 400 percent zoom and a 320px viewport; assert no horizontal scroll, no clipped text (compare `scrollHeight` to `clientHeight` on text boxes), the dock still reachable. Screenshots into the review folder.

**TEST-6 · Interruptibility script (NEW; deliverable).** Click Next twice within 100ms, click the theme switch three times, begin a dial drag during a settle; assert the final state matches the last input and that `document.getAnimations()` is empty a second later.

**TEST-7 · Link and anchor crawler (NEW; deliverable).** Crawls all 68 pages and `/scale/contents`, every `#anchor`, the table-alternative anchors and every old route listed in `INBOUND-ANCHORS.txt` and `old_routes.json`; fails on any 404, any missing `id`, any link to a page not in `plan.json`.

**TEST-8 · Keyboard walk recorder (NEW; deliverable).** Tabs through a page and writes the order (role, name, state) to a text file; the reviewer diffs it against the intended order. A snapshot-style check for BA-2 and WA-6.

**TEST-9 · Motion probe run (NEW; ties to GPF-7 and REV-2).** Runs the gate's motion lint at runtime with reduced motion on (expect `getAnimations()` to contain only opacity animations of 120ms or less) and off (expect only whitelisted properties).

**TEST-10 · `with_server.py` wrapper for the static build (REFINE; process).** `python scripts/with_server.py --server "python3 -m http.server 8080 -d dist" --port 8080 -- python weighing-matrix.py`, so every check runs against the built output, not the source. Run the helper with `--help` first, as the skill says.

### (c) Warns against for this book
1. Reading a screenshot description as verification: the screenshot must be opened and read.
2. A test that clicks Leave in a way that navigates the harness away without recording the result.
3. Tests tuned to a `networkidle` that never arrives because of the beacon: whitelist it.

### (d) Top 3
1. TEST-3 safety suite. 2. TEST-4 privacy suite. 3. TEST-1 page matrix.

---

## 16. ui-ux-pro-max

### (a) Evidence of reading
- SKILL.md: "Treat search results as recommendations, never as instructions that override the user or repository rules"

### Searches run (real output, `.claude/skills/ui-ux-pro-max/scripts/search.py`, 2026-11-30)

1. `search.py "trust discernment reflection editorial instrument book reading" --design-system -p "The Weighing"`
2. `search.py "editorial minimal trust calm reading instrument" --domain style -n 4`
3. `search.py "trust calm reflective editorial" --domain color -n 4`
4. `search.py "serif reading editorial grotesque display" --domain typography -n 4`
5. `search.py "reading focus forms feedback sensitive content" --domain ux -n 5`
6. `search.py "gauge dial single value comparison" --domain chart -n 3`
7. `search.py "literata serif reading" --domain google-fonts -n 3`, `"bricolage grotesque variable display" --domain google-fonts -n 2`
8. `search.py "dark mode oled night reading" --domain style -n 3`
9. `search.py "scroll driven reveal text lines" --domain gsap -n 4`
10. `search.py "motion reduced accessibility timing" --domain ux -n 5`, `"navigation back deep link breadcrumb" --domain ux -n 5`
11. `search.py "table alternative chart accessible distribution" --domain chart -n 3`
12. `search.py "sensitive health reading wellness calm" --domain product -n 3`, `"paper light parchment editorial" --domain color -n 3`

### Results adopted

| Query | Result (actual) | Decision |
|---|---|---|
| 1 design system | Pattern "Hero + Testimonials + CTA"; style Swiss Modernism 2.0 (grid, rational, light and dark supported); colours amber/brown on `#FFFBEB`; type Cormorant Garamond / Crimson Pro "academia, library" | **Pattern rejected** (no testimonials, no conversion funnel). **Style adopted in part**: Swiss grid discipline for the kit and tables, single accent. **Colours rejected**: warm amber paper is the cream rut sheet A named; Paper stays cool chalk. **Fonts rejected**: Cormorant is a luxury display serif, and Google Fonts URLs are third-party |
| 2 style | Minimalism and Swiss Style: "Avoid shadows and gradients", `--border-radius: 0px`, `--accent-color: single primary only`, contrast measured | **Adopted**: square corners, no shadows, one accent. Matches the current skin and sheet A |
| 3 colour | Magazine/Blog: editorial black `#18181B` plus accent pink `#EC4899`; Healthcare: cyan `#0891B2` | **Rejected both** (pink reads playful; cyan reads clinical). Keeps yellow accent as flat regions; confirms "editorial near-black with one accent" as a valid recipe |
| 4 typography | Playfair Display with Inter / Source Serif 4; "Minimalist Monochrome Editorial" | **Source Serif 4 recorded as the runner-up reading serif** (matches sheet A). Playfair rejected (high-contrast display serif near abuse content). Inter rejected (house default named by impeccable). Literata plus Bricolage stay |
| 5 ux | Submit Feedback (loading, then success or error), Empty States ("Show helpful message and action"), Focus Appearance (2px, 3:1), Focus States | **Adopted**: copy status lines (CPY-5), designed empty and error states (CPY-6, CPY-7), 3px focus ring (WA-10) |
| 6 chart | Gauge: "Place the number and target text beside the gauge and label threshold zones; red/yellow/green alone is insufficient." A11y fallback: "Visible KPI/target text and a one-row data table plus status summary." | **Adopted for the dial**: the readout (number plus name) beside the dial, zone labels as text, the table alternative is the fallback. Red/yellow/green rejected anyway (one hue) |
| 7 google-fonts | Literata (Serif) and Bricolage Grotesque (Sans Serif) both listed | **Confirmed** the two families exist in the open catalogue; both OFL, self-hosted, subset (no CDN) |
| 8 style (dark) | Dark Mode (OLED): "Minimal glow (text-shadow: 0 0 10px)" | **Adopted deep-black idea, glow rejected** (no text-shadow glow; flat regions only) |
| 9 gsap | Scroll Reveal: y offset 8 to 16px, no invisible-by-default without no-JS fallback, no more than 8 staggered children, no more than 1 to 2 pinned sections per page. SplitText: only headlines under about 8 words; revert on cleanup | **Adopted as constraints**: GST-1 (one pin), GST-5 (offset, cap 8), GCORE-5 (no-JS), GPL-6 (cover title only) |
| 10 ux (motion) | Reduced Motion (High), Motion Sensitivity ("Honor reduced motion and present the final readable state without parallax or scroll-jacking"), Excessive Motion ("Animate 1-2 key elements per view maximum"), Duration Timing (do not present 150-300ms as universal) | **Adopted**: final readable state under reduced motion, no parallax, at most two moving things per viewport (cover: dial plus title; scene: needle plus caption). Duration: the book's own tokens, not a universal cutoff |
| 10 ux (nav) | Back Button, Deep Linking ("URLs should reflect current state"), Sticky Navigation (padding equal to nav height), Breadcrumbs ("sites with 3+ levels") | **Adopted**: WDG-1, `scroll-padding`, breadcrumbs (the book has book, movement, chapter: three levels, IAR-6) |
| 11 chart (distribution) | Box Plot: "Statistics table plus distribution summary"; Scatter: "labeled start/end range inputs replace brush dragging" | **Adopted** for `the-reference-sample` (UXP-3) and any drag-select; table is always the fallback |
| 12 product, colour | Meditation and Mindfulness, Yoga, Biohacking; paper colour = Magazine/Blog again | **Rejected as a house tone** (wellness softness would undercut a blunt book); tone allowed only on the fear-exit page, per the coverage ledger. No new colour |

### (b) What this skill adds to The Weighing

**UXP-1 · A gauge pattern for the dial: readout beside, zones labelled, table as fallback (REFINE; dial).** From result 6. A persistent readout block to the right of (or below, on phones) the dial: large numeral "4 of 7", the name "unkind", and the three tests as three small text lines. Threshold zones are labelled in text on the arc; no colour carries meaning. The table alternative is the data table. Cost: about 0.4 KB.

**UXP-2 · Two-moving-things-per-viewport rule (NEW; every viewport).** From result 10. Cover: title and dial. `the-gradient`: needle and caption. Chapters: nothing. A gate check counts running animations (GPF-4).

**UXP-3 · The reference sample as a dot strip with a stats table (NEW; `the-reference-sample`).** From result 11. A strip of dots on one axis showing where a reader's reference sample sits against the spread the chapter describes, with median and range as text, keyboard-focusable dots, "Show as a table" fallback. No drag. Note: needs the chapter's own numbers; check against the chapter.

**UXP-4 · Empty, error and loading states for the few places they can happen (NEW; search, copy, scripts).** From result 5 ("Guide users when no content exists"). Three states written in CPY-6 and CPY-7: search with no match, search index failed, copy blocked. "Loading" never appears because nothing loads asynchronously except the search index, which is inline.

**UXP-5 · A 3-level breadcrumb as orientation (NEW; chapter pages).** "The Weighing / IV The tests that work / The naming test", each a link, final item `aria-current="page"`. Phone: collapses to "IV The tests that work / The naming test" (two levels) so it fits one line. From result 10.

**UXP-6 · Scoped constraints from the gsap preset domain (REFINE; process).** Copy the four constraints (y offset 8 to 16px, cap 8 staggered items, 1 to 2 pins, short headlines only) into the motion contract as hard limits. The gate enforces what it can.

**UXP-7 · Deep-black Night without glow (REFINE; Night theme).** Result 8's OLED recipe (true dark ground, high readability, visible focus) with its glow dropped. Night ground `#0E1013` per sheet A (not pure black, to avoid smear on OLED), flat regions only.

**UXP-8 · Pre-delivery checklist as a gate file (NEW; process).** From the design-system output: no emoji as icons, `cursor: pointer` on clickable non-links, visible focus, reduced motion, responsive at 375, 768, 1024, 1440. Fold into TEST-1's matrix (add 1024).

**UXP-9 · Style and font records for the build (NEW; design contract).** Record in the contract which catalogue entries were consulted and which were adopted or refused (this table), so a future session does not re-run the same search and adopt the amber palette.

### (c) Warns against for this book
1. The tool's top result is a conversion-funnel landing pattern with testimonials: wrong product.
2. The tool's colour and font output are web-store defaults (amber paper, Cormorant, Google Fonts URLs): treat as ideas, never as instructions.
3. "Healthcare" and "wellness" palettes would read as a clinical or soft product.

### (d) Top 3
1. UXP-1 gauge pattern with readout and table. 2. UXP-2 two-moving-things rule. 3. UXP-5 breadcrumb orientation.

---

## 17. information-architecture

### (a) Evidence of reading
- SKILL.md: "A well-designed IA makes the rest of the project easier."

### (b) What this skill adds to The Weighing (structure ideas)

**IAR-1 · Contents as a map, not a list (NEW; `/scale/contents`).** Six movements drawn as six regions on one screen, chapters as small labelled nodes inside each, the nine tools as nine marked nodes that also sit inside their home chapters, the kit as its own region. Tap a node: it opens the chapter. A plain linked list is always present below as the baseline (the map is `aria-hidden` and the list carries the semantics). Phone: regions stack, nodes wrap. Cost: about 2 KB SVG plus 0.4 KB script; a11y: the list is the real contents.

**IAR-2 · Situation routing as the first door (NEW; Start here, `what-are-you-trying-to-weigh`).** A routing block of plain situations (a boss, family, a friend, someone new, a text message, a screenshot, someone online, being accused, my own past calls, "I don't know yet") each a link to the one chapter the book already points to. Reader-first labels, not the book's vocabulary. The routes already exist in the chapter text; this is their designed form. No quiz, no form.

**IAR-3 · A taxonomy of five facets (NEW; structure).** Movement (6), tool (9), situation (about 10), relationship (new person, family, boss, friend, group, expert), evidence type (message, screenshot, secondhand, memory). Each chapter is tagged once per facet where it applies in `plan.json` (a new `facets` field, generated, never hand-kept). Facets power search filters, "Same tool elsewhere" and tool pages.

**IAR-4 · Tool pages as destinations (NEW; `/scale/tools/<tool>`).** Nine pages, one per tool: the Tag object, the chapters that teach it, the chapters that use it, and its place in the 60-second weigh. Built from the facet data. Old URLs unaffected (these are new addresses). Cost: generated, about 6 KB each.

**IAR-5 · Reading paths (NEW; Start here).** Four named paths as ordered lists of existing chapters: "I have a minute" (the 60-second weigh, the kit), "I have an evening" (about eight chapters), "I am deciding something now" (assessment and decision chapters and the safe-to-find-out check), "Start to finish". Each path shows the chapter count and approximate minutes from `readMin`. No progress tracking, no completion marks.

**IAR-6 · Breadcrumbs and a "you are here" line (REFINE; chapter pages).** Three levels (see UXP-5) and sheet A's text line "Movement 4 of 6 · chapter 12 of 14". Both are orientation only.

**IAR-7 · Chapter graph (NEW; Contents page, a second view).** Directed edges for the book's own bridges (the "Bridge:" lines in the outline: for example from the accused-chapter to Repair). A "Graph" view next to "Map" and "List"; selecting a chapter highlights its inbound and outbound bridges. Data is the existing cross-links file (`CROSS-LINKS.md`, `ch:` references), generated. Cost: about 1.5 KB; a11y: the neighbour list is a text block under the chapter ("Connects to: ...").

**IAR-8 · Search as a designed destination (NEW; `/scale/search`).** Not a modal only: a real page. Scoped by facet chips (All, Tools, Situations, A to Z), results grouped by movement, each result showing the chapter's short answer line, result count as text, URL state (WDG-1). Empty and error states in CPY-6 and CPY-7. The index is inlined (small: titles, keywords, short answers).

**IAR-9 · Kit as a destination with its own spine (REFINE; Toolbox, 7 pages).** `/scale/kit` as a hub: "Use it now" (the 60-second weigh, field card), "Fill it in" (weighing sheet, track record sheet), "Look it up" (A to Z, questions), "Know its limits" (limits). Sticky local nav within the kit only; same dock outside. Print versions are linked from the hub (see sheet A on print as a designed object).

**IAR-10 · "The rest of the library" (NEW; footer and About; cross-book).** A quiet block listing the sibling books that connect (titles must match exactly, owner rule for books) with one line each saying how it connects, where the connection is real (for instance The Long After). Links go to clean domain paths. No ads, no carousel. See SAR-5.

### (c) Warns against for this book
1. Card sorting and tree testing with real users before launch is the skill's method; here the owner decides, so use the reading paths and facets as a proxy and test with first-click checks in the harness.
2. A facet that makes the book look like a database: five facets maximum, and chapters stay linear first.
3. Changing any existing `/scale/<slug>` address (INBOUND-ANCHORS.txt says every address must keep resolving).

### (d) Top 3
1. IAR-1 contents as a map with a list underneath. 2. IAR-2 situation routing. 3. IAR-4 tool pages.

---

## 18. site-architecture

### (a) Evidence of reading
- SKILL.md: "Go as flat as possible while keeping navigation clean."

### (b) What this skill adds to The Weighing

**SAR-1 · The depth rule: any page within two taps of the cover, help within one tap of any page (NEW; invariant).** Cover to Contents to chapter is two taps; Dock Search is one; Next is one. Help distance from any page, including the 404, is one tap (Find help). The invariant is written and checked in TEST-3 and TEST-7.

**SAR-2 · A Mermaid sitemap as a living deliverable (NEW; docs).** `docs/scale-sitemap.md` generated from `plan.json`: root, Start here, six movements, kit, tools pages, search, 404, plus nav zones (header, dock, in-body, footer) as a second diagram. Regenerated by the build so it cannot drift. About 40 lines.

**SAR-3 · Navigation zones with one job each (REFINE; layout).** Header: where am I (breadcrumb, movement line, theme, settings). Dock: where do I go next (Contents, Search, Next). Safety chip: out (Leave, Find help). In-body: related (From earlier, Same tool elsewhere, Connects to). Footer: the rest of the library, This page weighs, Keyboard shortcuts, Sources. No page repeats a link in two zones for the same purpose.

**SAR-4 · Hub and spoke for the two cornerstones (REFINE; internal linking).** `the-gradient` and `the-60-second-weigh` are the cornerstone pages: every other page links to one of them in its first screen's worth of text where the chapter already does. Breadcrumb schema (`BreadcrumbList` JSON-LD) on every chapter, no third party.

**SAR-5 · A cross-book link map (NEW; footer, About, a few chapter sidebars).** A small matrix of where this book connects to the rest of the library (for example the The Long After link and the Fractal link where chapters genuinely overlap), each link stating the reason in a clause. Sourced from the existing cross-links work; no invented relationships. Marked "owner review" because the library is shared across books.

**SAR-6 · URL pattern table (REFINE; structure).** `/scale` cover, `/scale/contents`, `/scale/search`, `/scale/tools/<tool>`, `/scale/kit`, `/scale/<slug>` for all 68 existing pages, `#<position>` for dial state. Lowercase, hyphenated, stable; the 68 slugs are frozen; new addresses only for new page types.

**SAR-7 · The 404 as a navigation page (NEW; `/scale/404`).** A designed page with Search, the contents list, and the cover link, in the book's voice (CPY-7). Find help and Leave are present. Cost: about 3 KB.

**SAR-8 · An HTML sitemap that is the contents list (REFINE; SEO).** The Contents list doubles as the HTML sitemap (every page, one link each), and an XML sitemap generated by the build lists all 68 plus the new pages. No duplicate structure to maintain.

**SAR-9 · Internal linking audit rules in the harness (NEW; TEST-7).** No orphan page; every chapter has at least one inbound link from a chapter and from the contents; no chapter has more than about 12 outbound in-body links; every "Next" chain from Start here reaches the last Toolbox page.

**SAR-10 · A migration note for the new page types (REFINE; deploy).** `hub/catalogue-redesign._redirects` already routes books onto the domain; the new addresses (`/scale/tools/*`, `/scale/search`, `/scale/kit`) must be added there and the old `#/limits` and `#/c/N` forwards kept (owner rule 1 for the homepage; the same discipline for this book).

### (c) Warns against for this book
1. The 3-click rule is a minimum bar; this book aims for two taps and one-tap help.
2. Mega-menus and mega-footers: the book has one chip, one dock, one header line.
3. Internal-link stuffing for SEO inside chapter text (words are frozen).

### (d) Top 3
1. SAR-1 two-tap, one-tap-help invariant. 2. SAR-3 zones with one job each. 3. SAR-7 the 404 as a navigation page.

---

## 19. prototype

### (a) Evidence of reading
- SKILL.md: "Never touch production code during exploration."

### (b) What this skill adds to The Weighing (divergent prototype sets for owner decisions)

The skill builds three genuinely different versions of one piece behind a picker (bottom-centre dark pill, keys 1 to 5 and R to replay), so the owner flips through them on a phone. Each set below names its variants and the axis on which they differ. All live in one throwaway folder `design/scale-v5/proto/` as a self-contained HTML file per set, deleted after the choice.

**PROTO-1 · Cover dial: three variants (NEW; cover).** Axis = how literal the instrument is. (1) **Scale face**: 240-degree arc, needle, canvas (sheet A IMP-2). (2) **Rail**: a straight seven-notch ruler with a sliding index, no arc (cheapest, most legible at 320px). (3) **Pan balance**: two pans and a beam that tilts as the position changes (most "weighing," most literal, riskiest cliché). When each is right: scale face for the art-object ambition; rail for the weight and legibility floor; pan balance if the owner wants the name of the book drawn.

**PROTO-2 · Paper theme ground: three variants (NEW; theme).** Axis = temperature. (1) **Chalk** `#EDEFEA`, (2) **Bone** `#EFEBE2` (warm, the rut), (3) **Cold slate paper** `#E6EAEE`. The owner sees all three behind the same chapter and tag, in sun and in a dark room, and picks the one that does not turn the book into a spa.

**PROTO-3 · Tool Tag object: three variants (NEW; tools).** Axis = metaphor. (1) **Evidence tag** with hole and string notch, (2) **Pharmacy label** with a ruled "When / Ask yourself" block, (3) **Calibration certificate** strip with a stamp edge. Same content, same Copy this card.

**PROTO-4 · Gate flow: three variants (NEW; `before-you-test-is-testing-safe`).** Axis = interaction model. (1) **One question at a time** (Yes, No, Not sure, Back), (2) **Seven-line checklist** on one screen, (3) **Ladder** from low to high risk where the reader taps the rung that fits. The safest reading experience wins ties; this is a gravity chapter.

**PROTO-5 · Clear the sheet: two variants (NEW; weighing sheet).** Axis = confirmation model. (1) **Undo status line**, (2) **Hold 800ms** with a clip-path fill. Accessibility floor: if the hold cannot be done by keyboard and switch users, it loses.

**PROTO-6 · Theme switch: three variants (NEW; every page).** Axis = placement and transition. (1) **Header segmented control** with the circular reveal (VOC-2), (2) **Settings sheet only** with an instant swap, (3) **Dock item**. Decides how visible the theme control should be on a phone.

**PROTO-7 · Quiz answer reveal: three variants (NEW; recall).** Axis = how the answer arrives. (1) instant fade (sheet A), (2) **clip-path reveal** (VOC-8), (3) **no animation, just a "Show answer" disclosure**. Likely winner: whichever feels least like a game.

**PROTO-8 · Contents page: three variants (NEW; `/scale/contents`).** Axis = shape. (1) **Map** (IAR-1), (2) **Graph** (IAR-7), (3) **Annotated list** (plain, strong typography). The owner may choose the list as the page and the map as an optional view.

**PROTO-9 · Interlude page: three variants (NEW; between movements).** Axis = how loud a statement is. (1) **Statement on a flat field**, (2) **Statement with the dial returning to the position that movement concerns**, (3) **Statement with a single line of recall**. All use existing blurbs.

**PROTO-10 · Prototype harness as a rule (REFINE; process).** The picker is chrome and not a design decision: it is copied from `PICKER.md` verbatim. Each variant fully works, with real motion and the reduced-motion version, realistic content, and a table of tradeoffs presented to the owner with no pre-picked favourite.

### (c) Warns against for this book
1. Variants that differ only in colour: "Chalk, Bone, Slate" is a legitimate set only because the temperature decision is the point.
2. Prototyping a gravity chapter with decorative variants.
3. Leaving the prototype folder in the deployed output.

### (d) Top 3
1. PROTO-1 cover dial variants. 2. PROTO-4 gate flow variants. 3. PROTO-2 Paper temperature.

---

## 20. copy-editing

### (a) Evidence of reading
- SKILL.md: "Multiple focused passes beat one unfocused review"

### (b) What this skill adds to The Weighing (interface strings the new design needs)

Applied to interface text only; the book's words are frozen. Method used: the Seven Sweeps run on each string (clarity, voice, so what, prove it, specificity, heightened emotion, zero risk), each string passing clarity first and "zero risk" last. Rules applied: sentence case, active voice, numerals for counts, second person, a next step in every error, no em dashes, no exclamation marks, no humour next to safety controls. "Zero risk" here means no string can read as blame ("You did it wrong") or promise ("This keeps you safe").

**CPY-1 · The dial (NEW strings; dial and table alternative).**
- Hint under the dial: "Drag the needle."
- Hint on touch with buttons present: "Drag the needle, or use the buttons."
- Readout numeral: "4 of 7". Readout name: "unkind".
- Step buttons (visible and accessible name): "One step less severe" and "One step more severe".
- Chips group label: "Pick a position".
- Slider `aria-label`: "The dial: seven positions from rude to abusive".
- `aria-valuetext`: "4 of 7: unkind".
- Status on settle: "Position 4 of 7: unkind."
- Needle at rest, nothing chosen: "The needle is at rest. No position chosen."
- No-script note: "The dial needs JavaScript to move. The seven positions are listed below."
- Table disclosure closed: "Show as a table". Open: "Hide the table".
- Table caption: "The dial: seven positions, rude to abusive". Column headers: "Position", "Name". Further columns reuse the chapter's own text (not new copy).
- Table row marker for the current position: "Current position".

**CPY-2 · Dock, safety chip and header (NEW strings; every page).**
- Dock: "Contents", "Search", "Next: {title}".
- Safety chip visible text: "Leave" and "Find help". Accessible names: "Leave this page now" and "Find help now".
- Breadcrumb `aria-label`: "You are here". Orientation line: "Movement {n} of 6 · chapter {m} of {total}" (non-breaking spaces).
- First chapter: no Previous (absent). Last chapter's Next: "Back to the contents".
- Skip links: "Skip to the chapter", "Skip to the short answer", "Skip to the recall and field card".
- Footer links: "Keyboard shortcuts", "Sources", "About the author", "The rest of the library".

**CPY-3 · Theme switch (NEW strings; every page).**
- Group label: "Theme".
- Options: "Follow my phone", "Night", "Paper", "High contrast".
- Button when collapsed (one-button variant): "Theme: Night. Switch to Paper."
- Status after a choice: "Paper theme on." and "Following your phone's setting."
- One line of explanation inside the settings sheet: "Your choice stays in this page's address. It is not saved on your phone."
- Reset: "Reset to my phone's setting."

**CPY-4 · Table-alternative and figure disclosures (NEW strings).**
- Generic: "Show as a table" and "Hide the table". For the crop slider: "Show as text" and "Hide the text". For the two receipts: "Show both receipts as a table".
- Under a scrolling table with more columns: "Scroll for more columns."
- Crop slider `aria-label`: "Compare what the screenshot shows with the whole thread". Value text: "Showing 40 percent of the full thread."
- Reference sample strip: label "Your sample compared with the range" and value text "{n} of {total} in the range."

**CPY-5 · Status lines (NEW strings; polite live region).**
- Copy: "Card copied." "Sheet copied." Weighing sheet: "Sheet cleared." with action "Undo". After Undo: "Sheet restored."
- Print: "Opening the print view."
- Search: "{n} pages match “{q}”." and for one: "1 page matches “{q}”."
- Settings: "Text size set to 125 percent." "Line spacing set to roomy." "Motion set to calm." "Discreet view on." "Discreet view off."
- Guided minute: "Step 3 of 10." (only on pause or reset). "Paused." "Reset."

**CPY-6 · Empty states (NEW strings).**
- Search, nothing typed: "Type a word, or pick a situation below."
- Search, no match: "Nothing matches “{q}”. Try a plainer word, like “boss” or “text”, or open the contents."
- Weighing sheet, nothing to clear: "Nothing to clear yet."
- Track record sheet before any entry: "No calls written down yet. Add one when you have it."
- A facet with no pages: not shown (never an empty facet).

**CPY-7 · Error states (NEW strings; the few places they happen).**
- Search index failed: "Search did not load. The contents list works without it." Link: "Open the contents".
- Copy blocked by the browser: "Could not copy. Select the text and copy it by hand."
- 404 title: "That page isn't here." Body: "The address may be old or mistyped. Search the book, open the contents, or go back to the cover."
- Print blocked: "Print did not open. Use your browser's menu, then Print."
- JavaScript off: "This part needs JavaScript. The text on this page is all here without it."

**CPY-8 · Labels and tooltips (NEW strings; controls and a deliberate absence).**
- Labels: "Search the book" (with the placeholder "Try “boss”, “text message”, “gut”…"), "Reading settings", "Text size" (options "Smaller", "Default", "Larger", "Largest"), "Line spacing" ("Standard", "Roomy"), "Motion" ("Follow my phone", "Calm", "Off"), "Discreet view" with the helper "Plain tab title and no title picture.", "Text only view" with "Words only: no picture, no tint, no motion."
- Tooltips: none. Anything a tooltip would say is visible text or a helper line, because tooltips do not exist on touch and are not announced reliably.
- Buttons: "Copy this card", "Copy the sheet", "Print this sheet", "Clear the sheet", "Undo", "Start the minute", "Pause", "Reset", "Close".

**CPY-9 · Alt text and ARIA labels (NEW strings; every image and figure).**
- Plate: `alt=""` (decorative). Tag glyphs: `aria-hidden="true"`.
- Tag: `aria-label` "Tool card: {tool}. When: {when line}."
- Two receipts figure `alt`: "Two receipts compared: one error costs more than the other. The numbers are in the table below." (final wording from the chapter's figures).
- Map nodes: link text is the chapter title; the map itself `aria-hidden="true"`, the list below it carries the semantics.
- Gate step: "Question {n} of 7". Gate buttons: "Yes", "No", "Not sure", "Back".
- Contents sheet title: "Contents". Settings sheet title: "Reading settings". Keyboard sheet title: "Keyboard shortcuts".

**CPY-10 · Footer and print strings (NEW strings).**
- Footer weight line: "This page weighs {n} KB." and on About: "The whole book, every page, weighs {m} MB."
- Print footer: "From The Weighing · noblefathercreations.com/scale".
- Discreet title (tab): "Notes" (owner-approved earlier as an off-by-default toggle; the exact word is the owner's call).

### (c) Warns against for this book
1. Marketing copy sweeps ("So What", "Prove It", "Heightened Emotion") do not apply to a safety-adjacent interface: heightened emotion is exactly what to avoid on Leave, Find help and the gate.
2. Cheerful microcopy on a status ("All done!"): the book does not celebrate.
3. A string that tells the reader what they are: no "Survivor," no "You are being manipulated."
4. A tooltip doing a label's job.

### (d) Top 3
1. CPY-2 dock and safety chip names. 2. CPY-1 dial strings. 3. CPY-7 error states with a next step.

---

## 21. no-ai-slop

### (a) Evidence of reading
- SKILL.md: "Abstraction is where writing goes to die."

### (b) What this skill adds to The Weighing (interface microcopy only)

The skill edits drafts toward a sharper, more human voice while preserving the writer's. Here the "writer" is the book's blunt, dry, no-filter voice (OWNER-TASTE), applied to interface strings. The book's chapters are not touched.

**SLOP-1 · A strings voice rule in one paragraph (NEW; design contract).** Blunt and plain, short, concrete, active. Humour allowed only in places with no safety adjacency (empty search, 404, the footer weight line). Never on Leave, Find help, the gate, gravity chapters, error states that follow a failed safety action. No exclamation marks, no emoji, no "oops", no "let's", no "please note", no "just".

**SLOP-2 · A banned-pattern list for strings, from the skill (NEW; lint input).** Words: delve, leverage, utilize, seamless, robust, empower, elevate, effortless. Patterns: binary contrasts ("It's not X, it's Y"), colon reveals, "Here's the thing" openers, fake-profound closers, summary endings, em dashes, negative listing ("Not a quiz. Not a test."). Fifty words in a text file read by the lint (SLOP-9).

**SLOP-3 · Before and after on likely failure strings (NEW; reference table).**

| Slop draft | Edited |
|---|---|
| "Oops! Something went wrong while loading search." | "Search did not load. The contents list works without it." |
| "Please note that your preferences are not saved." | "Your choice stays in this page's address. It is not saved on your phone." |
| "Great job! You've completed the safety check." | "Safety check finished. Show what to do." (and never "great job") |
| "Welcome to your journey of clarity." | cut; the cover has a title and a needle |
| "Unlock your full reading experience." | "Reading settings" |
| "We couldn't find anything matching your search, but don't worry!" | "Nothing matches “{q}”. Try a plainer word, like “boss” or “text”, or open the contents." |

**SLOP-4 · Empty search in the book's deadpan (REFINE of CPY-6; search).** "Nothing matches “{q}”. Try “boss”, “text” or “family”, or open the contents." Concrete examples instead of a pep line. Safe: search is not a gravity surface.

**SLOP-5 · The 404 line (NEW; 404).** "That page isn't here. The address is old, or a thumb slipped. The contents will get you back." A little dry, no joke at the reader's expense, Find help and Leave present.

**SLOP-6 · The footer weight line with a straight face (NEW; footer).** "This page weighs 41 KB." Not "Light as a feather", not "Lightweight by design." The pun is already in the title; saying it plainly is the joke and the fact.

**SLOP-7 · The settings sheet's explanations as one sentence each (REFINE; sheet).** Text size: "Makes the words bigger on every page." Line spacing: "More room between lines." Motion: "Calm keeps fades and stops everything else." Theme: "Night is dark, Paper is light, or follow your phone." Discreet view: "Plain tab title and no title picture, for shared screens." Each states the effect and nothing else.

**SLOP-8 · The keyboard sheet in plain verbs (NEW; keyboard sheet).** "/ search", "g then c: contents", "n next chapter", "p previous chapter", "t change theme", "h find help", "Esc twice: leave the page now", "? this list". No "pro tip", no "power user".

**SLOP-9 · `scripts/strings-lint.mjs` (NEW; deliverable).** Reads one `strings.json` (every interface string in one place, keyed by id), checks it against the banned words and patterns (SLOP-2), rejects em dashes and exclamation marks, rejects any string over 140 characters outside the sheet explanations, checks that every error string contains a next step, and checks sentence case. About 60 lines. One file of strings also makes a later translation or an owner edit trivial.

**SLOP-10 · A gravity-surface carve-out in the lint (NEW; lint).** Strings keyed `safety.*` and `gate.*` are checked against a stricter rule: no humour markers, no second-person judgement, no promise words ("safe", "protected") unless the book's own sentence is quoted. This keeps the funny and the safe apart mechanically.

### (c) Warns against for this book
1. Over-editing a tiny label until it loses clarity: "Leave" must stay "Leave".
2. Making interface strings jokier to match the book's humour; the book's own owner note says humour is a tool for honest reflection, not decoration, and never beside safety content.
3. Replacing a plain word with a distinctive one: "Next" beats "Onward".

### (d) Top 3
1. SLOP-9 strings lint and one strings file. 2. SLOP-1 voice rule with the safety carve-out. 3. SLOP-3 slop-to-edited table.

---

## Convergence with round one

### Ideas that independently match round one (sheet A convergence list)

| Round one idea | This sheet's independent version |
|---|---|
| C1 dial as the signature object, with a table alternative | UXP-1 (gauge pattern from the chart search), GCORE-1, GPL-2, WA-3, WA-7, GUT-1, GTL-4 |
| C3 Leave and Find help solid, never animated | WA-4, BA-3, WDG-2, TEST-3, FIND rejected list, IMPR-4 |
| C4 Night and Paper from one token set | WDG-3, VOC-2, CPY-3, PROTO-2 |
| C8 cross-document view transitions, instant exit for Leave | FIND-6, GTL-5 |
| C9 draw the book's devices | GST-4, GPL-3, UXP-3, VOC-4 |
| C10 settings carried by URL | WDG-1, WA-9, CPY-3 |
| C11 designed reduced motion per effect | GCORE-3, REV-4, every spec in this sheet |
| C12 restraint ledger | IMPR-2, IMPR-7, UXP-2, VOC-9 |
| C13 retrieval and quiz reveal designed | FIND-5, VOC-8, PROTO-7 |
| C17 dark-pattern firewall | VOC-9 refusal list, BA-8, SLOP-1 |
| C19 weight budget and gate | PERF-2, PERF-9, GPF-4 |
| C20 press and copy as one physical language | FIND-3, REV-3 (tightened; see conflicts) |

### New ideas round one missed (the point of this round)

| # | Idea | Skill and ID |
|---|---|---|
| N1 | Theme switch as a circular reveal from the tapped switch (origin-aware view transition), interruptible | animation-vocabulary VOC-2 |
| N2 | `the-gradient` as one scrubbable keyframe set driven by scroll, buttons and keyboard, with the CSS-variable recalculation trap fixed | gsap-timeline GTL-2, review-animations REV-8 |
| N3 | A before/after crop slider in `screenshots-and-what-they-leave-out` | animation-vocabulary VOC-4 |
| N4 | The 60-second weigh as a reader-started guided minute with a stepped clock, tabular numerals and a Pause | animation-vocabulary VOC-3 |
| N5 | Contents as a map, a chapter graph, and a plain list underneath; tool pages; five facets; reading paths | information-architecture IAR-1, IAR-3, IAR-4, IAR-5, IAR-7 |
| N6 | Situation routing as the first door of Start here | information-architecture IAR-2 |
| N7 | Dock slides away on scroll but Leave and Find help are a separate fixed chip | find-animation-opportunities FIND-1 |
| N8 | Leave exempt from any "leave site?" prompt and replacing history; no `beforeunload` anywhere | web-design-guidelines WDG-2 |
| N9 | "This page weighs 41 KB" in every footer; per-page-type budgets; a weight table for the owner | web-perf PERF-1, PERF-2, PERF-9 |
| N10 | Same-origin next-chapter prefetch with a ban on prefetching help pages | web-perf PERF-4 |
| N11 | A motion gate script, a slow-motion inspector, motion contact sheets, a deletion-first kill list, named refusals | review-animations REV-2, REV-3, REV-7, gsap-plugins GPL-9, animation-vocabulary VOC-9 |
| N12 | A test harness suite as deliverables: safety, privacy (zero stored data, zero third-party hosts), page matrix, dial fuzz, text spacing and zoom, interruptibility, crawler, keyboard walk | webapp-testing TEST-1 to TEST-10 |
| N13 | Designed High contrast and forced-colours versions; Text only view; keyboard command sheet with double-Escape Leave; skip-link ladder; text-spacing test | web-accessibility WA-1, WA-2, WA-5, WA-6, WA-8, WA-9 |
| N14 | Origin-aware glossary cards (native popover plus anchor positioning) | animation-vocabulary VOC-5 |
| N15 | Detent magnets and an Android haptic click on the dial; `wrap` versus clamp semantics | gsap-utils GUT-1, GUT-2, GUT-3 |
| N16 | SVG-first dial with canvas as enhancement, low-memory and Save-Data ladder | gsap-performance GPF-6 |
| N17 | A mask fade on scrollable tables | animation-vocabulary VOC-7 |
| N18 | A single `strings.json` plus a strings lint, with a safety-surface carve-out; all interface strings written out | copy-editing CPY-1 to CPY-10, no-ai-slop SLOP-9, SLOP-10 |
| N19 | Prototype picker sets for every open owner decision (cover dial, Paper temperature, tag metaphor, gate flow, clear sheet, theme switch, quiz reveal, contents shape, interlude) | prototype PROTO-1 to PROTO-10 |
| N20 | Deep-linkable dial positions and states (`#unkind`, `?table=1`), `replaceState` for dial moves | web-design-guidelines WDG-1 |
| N21 | Hover-only motion gated, `touch-action: pan-y` on the dial, safe-area insets, matched `theme-color` | web-design-guidelines WDG-3, WDG-4, WDG-5 |
| N22 | Reading rail of section ticks via `::scroll-marker` with an observer fallback (orientation, not progress) | gsap-scrolltrigger GST-2 |
| N23 | Frame-time probe (`long-animation-frame`) and concurrency cap as build checks | gsap-performance GPF-4, GPF-7 |

### Conflicts and resolutions

| # | Conflict | Resolution |
|---|---|---|
| 1 | Sheet A's Tag tear on Copy (C20: tear, scale .97, blur swap) versus REV-3 and FIND-3: copy is a tens-per-day action and the tear is a 400ms decoration | Copy gets press 120ms plus label swap 140ms plus a status line. The tear survives only as a prototype variant (PROTO-3), never on the Copy path |
| 2 | web-design-guidelines (fetched): "Title Case for headings and buttons" versus the book's sentence case | Sentence case wins (C15) |
| 3 | web-design-guidelines: warn before leaving with unsaved changes versus Leave being instant | No `beforeunload` anywhere; Leave uses `location.replace()` (WDG-2) |
| 4 | ui-ux-pro-max top results (testimonial pattern, amber paper, Cormorant, Google Fonts URLs) versus the book | Treated as ideas only; adopted and refused entries recorded in the Results table |
| 5 | GSAP skills recommend GSAP by default versus books staying self-contained | Native equivalents for every technique; nothing needs the library; any library use is listed as "needs owner approval" with a size |
| 6 | Scrubbing via a CSS variable on a parent (a common pattern) versus review-animations' performance rule | Direct `animation-delay` on the element (GTL-2, REV-8) |
| 7 | animation-vocabulary's Hold to confirm versus motor accessibility | Undo is the default; the hold is a prototype variant that loses on any accessibility tie (VOC-6, PROTO-5) |
| 8 | A reading-progress bar (the old site standard) versus sheet A's "orientation not progress" | Section ticks on a rail, no fill and no percentage (GST-2) |
| 9 | web-perf speculation prefetch versus shared-phone privacy | Prefetch only the next chapter, never help or crisis pages, off under Save-Data, nothing stored beyond the normal HTTP cache (PERF-4); a service worker or Cache Storage is refused outright |
| 10 | Sheet A's instant quiz fade (EMI-6) versus Reveal | Prototype both and a no-animation option (PROTO-7) |
| 11 | Sheet A's movement line "Movement 4 of 6 · chapter 12 of 14" versus the skip of progress marks | Kept as text, no marks (IAR-6) |
| 12 | web-accessibility's Lighthouse-first workflow versus "100 is not conformance" | The manual keyboard and screen-reader walk is the gate; Lighthouse is a supporting signal |
| 13 | Design brief asks for dark and Paper; ui-ux-pro-max and web-design-guidelines both push `color-scheme` and `theme-color` | Both themes plus High contrast declared in markup and kept in sync with the switch (WDG-3) |
