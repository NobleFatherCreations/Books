# The Weighing: skill idea sheet A (2026-11-30)

Nine design skills run as **idea generators**, not checkers, against this one book. Words stay frozen (only new interface strings are proposed, and they are marked). Nothing here is built, committed or deployed. Owner decides.

**Skills covered (9):** impeccable, frontend-design, taste-skill, apple-design, emil-design-eng, cognitive-design, refactoring-ui, ux-heuristics, design-director.

**Inputs read first:** `DESIGN-COVERAGE.md` (87 sections, 15 cross-cutting ideas), `DESIGN-OPTIONS.md` (A Instrument, B Plain Speech, C Ledger, D Dial), `DESIGN-SKILLS-RUN.md` (the checker round), `design/scale-v5/skin-b.css` (current look: Bricolage + Public Sans, #111214 ground, #ffd23f accent, square corners, 6px left border on the short-answer box, seven-step yellow ramp as the gradient), `content/design/OWNER-TASTE.md` last section (2026-11-30 reopening), and `content/scale-v2/plan.json` (59 chapters: I Why weigh at all 8, II The instrument is you 9, III What counts 12, IV The tests that work 14, V The mirror 5, VI Living calibrated 11, plus Start here 2 and Toolbox 7).

**What the earlier rounds missed (so these sheets look elsewhere):** every proposal below is an addition or a re-composition, not a verification. Weights are estimates (gzip, inline) to be measured with `scripts/seo/perf.js`; where a number is a guess it says "about".

## Shared vocabulary used by all nine sheets

So the proposals can be compared, each sheet uses the same names for the same things. A skill may re-spec them; the names do not change.

- **The dial**: seven positions (rude, thoughtless, inconsiderate, unkind, harmful, controlling, abusive) with three tests (freedom, repetition, response). Reading order is fixed by the book.
- **Night / Paper**: the two designed themes. Default follows the phone setting (`prefers-color-scheme`); a switch overrides for the current view only (no storage).
- **Tag**: a tool card as one physical object (hole, perforation, "When" line, "Ask yourself" question, Copy this card).
- **Plate**: the existing painted cover image, treated as an art plate rather than as the cover's job.
- **Interlude**: a one-screen statement page between movements (not a chapter).
- **Dock**: the phone bottom bar holding Contents, Search, Next, Leave; Find help is one tap from Leave.
- **Gravity chapters**: the chapters carrying a content note (harm cases, "Is it safe to confront a controlling partner?", "This book in the wrong hands", "Before you test: is testing safe?", "When weighing stops", the crisis page). Quiet register applies.
- **Font candidates (all SIL OFL, self-hosted, subset)**: reading serif **Literata** (variable, wght 200-900, opsz 7-72; made for long on-screen reading); display **Bricolage Grotesque** (variable, wght, wdth 75-100, opsz 12-96; already in the book); runner-up serif **Source Serif 4**; scenes-only alternate **Piazzolla**; kinetic-only width axis **Anybody**. Rejected as house defaults named by impeccable: Fraunces (currently in the v4 skin), Newsreader, Lora, Crimson, Inter, DM, Plex, Space.

---

## 1. impeccable

### (a) Evidence of reading
- SKILL.md: "Dream big and bold. Distinct, beautiful, outstanding and highly inspiring work."
- reference/new-work.md: "The first viewport is a thesis, not a header."
- reference/delight.md: "Do not manufacture a celebration for an ordinary click."
- reference/overdrive.md: "Layer multiple competing extraordinary moments. Focus creates impact, excess creates noise" (under NEVER).

Routing used: shape.md (brief and interview results), new-work.md (replace the visual world; seven cultural candidates; colour strategy; faces), delight.md, overdrive.md, bolder.md, animate.md, colorize.md, typeset.md, layout.md, distill.md, quieter.md, critique.md (read as a generator of questions), craft-floor.md (the refuse list).

### (b) What this skill adds to The Weighing

**IMP-1 · Concept sentence, visitor modes and the "rut" (NEW; the whole book, DESIGN contract).**
Concept: *"The Weighing is a calibration instrument you can hold at 2am: one needle, two readings (Night and Paper), and nothing else moving."* Visitor mode per surface (new-work): **Read** for the 59 chapters, **Experience** for the cover, interludes and `the-gradient`, **Operate** for the gate, kit, search and sheets. new-work step 3 asks for the rut and its opposite: the rut is "dark self-help with one yellow accent" (today's B) and the opposite is "cream editorial serif"; both stay out of the seven candidates. The seven cultural candidates, ranked: (1) court-exhibit evidence tag, (2) kitchen/postal scale face, (3) calibration certificate, (4) pharmacy dispensing label, (5) lab-notebook tally, (6) seismograph strip chart, (7) spirit-level bubble. Top two carry the world: tags for the nine tools, a scale face for the dial. The roll (`concept-seed.mjs --scope direction`) must be run at build time; if it deals the strip chart, use it for the reading rail only. *Why:* new-work forbids polishing the discarded look. *Cost:* none; it is a contract.

**IMP-2 · Cover as thesis: a drag-it dial (NEW; cover, replaces the centred cover image).**
First viewport at 390x844: Leave top-right; a Canvas 2D scale face 336px square (DPR capped at 2, drawn from one stable box, not `innerHeight`): 240-degree arc, seven major notches labelled in Bricolage 600 13px inside the arc, six minor ticks between each, a 2px needle with a 12px counterweight. At rest the needle sits *off* the scale at -132 degrees (it does not pre-judge any position). Below it, the title in Bricolage 800, wdth 88, `clamp(3.5rem, 2rem + 9vw, 6rem)`; then **Start here** (primary) and **Search the book** (secondary). New UI string under the dial: "Drag the needle." The memory test (new-work): after one viewport a reader describes "a dial from rude to abusive that I can drag". *Why:* the first viewport must demonstrate the mechanism at true scale. *Cost:* about 6-8 KB gz (script + SVG labels); a11y: `role="slider"`, `aria-valuetext="4 of 7: unkind"`, arrow keys/Home/End, a "Show as a table" disclosure with the seven positions and three tests, noscript static SVG, reduced motion = the needle jumps with a 120ms cross-fade.

**IMP-3 · Type system (typeset) (REFINE + NEW face; every page).**
Two families only. Roles and sizes (fluid between 360 and 1440px):

| Role | Face / axes | Size | Line | Track | Notes |
|---|---|---|---|---|---|
| Cover title | Bricolage 800, wdth 88, opsz 96 | clamp(3.5rem, 2rem + 9vw, 6rem) | 0.96 | -0.03em | craft-floor max 6rem, floor -0.04em |
| Chapter title | Bricolage 800, wdth 92, opsz 72 | clamp(2.5rem, 1.5rem + 5vw, 4.5rem) | 1.02 | -0.025em | `text-wrap: balance` |
| Section h2 | Bricolage 700, opsz 36 | clamp(1.5rem, 1.2rem + 1.6vw, 2.25rem) | 1.1 | -0.015em | more space above than below |
| Lead / short answer | Literata 500, opsz 24 | 1.375rem | 1.5 | 0 | the readout |
| Body | Literata 400, opsz auto | clamp(1.0625rem, 1rem + .3vw, 1.1875rem) | 1.62 (Night 1.68) | 0 (Night +0.005em) | measure 62ch; Night weight 430 |
| UI label / button | Bricolage 600, opsz 14 | 0.9375rem | 1.3 | +0.01em | sentence case, no tracked caps |
| Micro (location, ticks) | Bricolage 600, opsz 12 | 0.8125rem | 1.35 | +0.02em | never below 13px |
| Table numerals | Literata `font-variant-numeric: tabular-nums lining-nums` | 1rem | 1.45 | 0 | verify `tnum` survives the subset |

Light-on-dark compensation (typeset): +0.06 line-height, +30 weight units, +0.005em tracking in Night only. Paragraph rhythm by spacing only (no first-line indent in analysis chapters). No italic file (emphasis by weight 600): saves about 60 KB. Fallbacks size-adjusted to kill the layout shift the audit found. Fonts about 110-130 KB for two variable files versus about 420 KB for six today. *Cost:* net weight saving; a11y: user zoom and `rem` preserved.

**IMP-4 · Colour roles for two composed themes (colorize) (REFINE + NEW paper; every page).**
Strategy: **Restrained** (neutral plus one accent; the reader came to read). Paper is a *cool chalk grey*, not cream (new-work: cream is the measured rendition prior; treat it as spent).

| Token | Night | Paper | Contrast note |
|---|---|---|---|
| ground | #0E1013 | #EDEFEA | |
| panel / panel2 | #161A1E / #1E2328 | #E2E6DF / #D9DDD5 | steps of lightness, not shadows |
| ink | #ECEAE4 | #121518 | 15.8 / 15.8 |
| ink2 | #A8AEB6 | #474E56 | 8.5 / 7.3 |
| control edge (3:1 needed) | #7A8088 | #5B636B | 4.8 / 5.3 |
| hairline (decorative) | #2C333B | #C5CBC3 | |
| accent | #F2C94C | #F2C94C as fill, #8A5A00 as text | 12.0 on Night; 5.1 on Paper ground, 4.7 on panel |
| on-accent ink | #14110A | #14110A | 11.9 |

The seven-position ramp is one hue in seven lightness steps, never colour alone: Night `#3B3A2E #55502F #726A2E #918428 #B49F26 #D8BB32 #FFD23F`; Paper is the same accent mixed toward ground with `color-mix(in oklab, #F2C94C calc(14% + 14.3% * var(--i)), var(--ground))`, with a 1px ink outline on every swatch and a number (1-7) inside each. Semantic red is not used on any safety surface (see IMP-9). *Cost:* about 1.5 KB CSS; a11y: every pair above is computed (WCAG AA), plus forced-colors and `prefers-contrast: more` variants.

**IMP-5 · Chapter opener "reading plate" (layout) (NEW composition; all 59 chapters).**
At 390px: row 1 a six-segment movement strip (current filled, text beside it "Movement 4 of 6"); row 2 the chapter numeral in Bricolage 800 at 5rem tabular, set in `ink2` so the title wins; row 3 the title; row 4 the short answer as a panel headed "Short answer" in sentence case. Squint test: numeral, title, readout in that order. At 1440: 12 columns; text 7 columns (62ch); left 2-column rail carries a sticky ruler with one tick per section (the Instrument idea, A, but only the rail, not the text margin); right 3 columns carry the sticky Tag for the chapter's tool. Spacing rhythm 4/8/16/24/48/96. *Why:* layout.md asks for a named spatial thesis and an intentional tight/generous cadence. *Cost:* 2 KB CSS; the rail is hidden under 1024px; DOM order equals visual order.

**IMP-6 · Delight thesis: effort acknowledged, never rewarded (NEW; four moments only).**
Thesis: *the book notices what you did and answers in the book's own material.* (1) **Copy this card**: the Tag's perforation "tears" (a `clip-path: inset()` reveal, 160ms ease-out) and the button reads "Copied". (2) **The gate seal**: when the seventh tick lands, a flat stamp settles (scale .96 to 1, 160ms), no sound, never an alarm colour. (3) **Quiz reveal**: the book's own answer fades up beside the item (opacity + 4px rise, 200ms). (4) **Discovery**: pressing "?" opens a shortcuts sheet (real utility). Explicitly *no* completion celebrations, streaks or movement-complete flourishes (see Conflicts: owner's no-progress-UI rule). *Cost:* under 1 KB; reduced motion = instant swap.

**IMP-7 · Overdrive menu: three directions, then a recommendation (NEW; process + techniques).**
overdrive.md requires 2-3 directions before building. **A "Quiet Instrument"**: CSS and inline SVG only; cross-document View Transitions; scroll-driven reading rail; the dial as SVG with about 40 lines of JS; about +6 KB. **B "Dial and Plate"**: A plus the Canvas 2D dial with spring and pointer physics, the plate that "develops" on first view, variable-axis title settle; about +14 KB. **C "Art object"**: B plus one WebGL context on the cover only (paper grain and a slow light across the scale face, 1.5 MP cap, a 20 KB still PNG fallback, off on phones under 640px and under reduced motion) and the pinned `the-gradient` scene; about +30 KB. Recommended: **B**, with A as the guaranteed fallback layer and C's grain offered as a cover-only upgrade if the weight budget holds. Techniques adopted: View Transitions (same and cross document), `@starting-style`, scroll-driven animations, `@property` for ramp mixing, Web Animations API, Canvas 2D, an SVG filter (`feTurbulence` + `feDisplacementMap`) for the stamp edge. Rejected: WebGPU, WASM, workers (no heavy compute exists). *Cost:* as stated.

**IMP-8 · Motion thesis and tokens (animate) (NEW; whole book).**
Focal moment: the needle settling. Continuity: view transitions between contents, chapter and next chapter. Feedback: press, copy, tick, reveal. Tokens: durations 120 (feedback), 200 (state), 320 (overlay, view transition), 560 (cover only); ease-out `cubic-bezier(0.16, 1, 0.3, 1)` for arrivals, exit `cubic-bezier(0.64, 0, 0.78, 0)` at 60% of the entrance time ("exit faster than entrance"); the needle uses a critically damped spring (see APL-1). No bounce curves anywhere. *Cost:* 0.6 KB; reduced motion replaces every transform with a 150ms opacity change.

**IMP-9 · Quiet register for gravity chapters (quieter + distill) (NEW; gravity chapters and the crisis page).**
A `data-gravity` flag (the content-note chapters) switches: accent used only for links and focus rings (no filled accent panels), no kinetic type, no entrance of any kind, interlude before them replaced by a hard cut, ramp muted, body line-height 1.72, ruler rail removed, Tag shown as a plain outlined box. The crisis page is the quietest: two solid objects only, **Find help where you live** and **Leave** (ink-on-ground inverted, not red). distill.md's test: delete anything that does not help the one job. *Cost:* negative (removes CSS on these pages); a11y gain.

**IMP-10 · Bolder pass for the flat pages (bolder) (REFINE; kit, A to Z, Sources, weighing sheet, track record sheet).**
bolder.md: a flat section "quietly opts out of the system's strongest moves". These five pages are the flattest. Bring them to the dial's conviction: the kit opens on the dial printed large, then the nine Tags laid on a "bench" ground (two columns on phone, three on desktop, each Tag 64px glyph, name, When, Ask yourself); sheets become real forms with crop marks, ruled lines and the ramp as a margin scale. Skeleton test passes if, with the copy removed, the structure still says "nine objects and a dial". *Cost:* 3 KB CSS; print-faithful.

**IMP-11 · Reader parameters from live mode (NEW; every page, "Reading settings" sheet).**
live.md's signature params (`scale`, `density`, `color-amount`) become the reader's own controls: **Text size** (100/112/125%), **Spacing** (normal/open, `--p-density` 1/1.2), **Theme** (Match my phone / Night / Paper), **Motion** (Match my phone / Calm). Applied as URL parameters carried on internal links (no storage, no cookie), expressed as CSS custom properties. New UI strings only. *Cost:* about 1.2 KB; a11y gain (Dynamic-Type equivalent, no stored data).

**IMP-12 · The craft-floor refuse list applied to this book (REFINE; every page).**
Named faults to remove: the 6px `border-left` on `.short` (banned above 1px), the "▸" glyph in recall sorts (glyph standing in for an icon: replace with one drawn 24px chevron, 1.5px stroke), any eyebrow above a heading (movement name becomes the strip and a sentence-case line, not tracked caps), section numbers (only true sequences keep numbers: dial 1-7, "chapter 12 of 14"), hard offset shadows (Ledger idea), monospace as a technical costume, gradient text. One drawn icon family: 24px grid, 1.5px stroke, round caps, about 6 KB for the nine tool glyphs plus UI icons. *Cost:* net saving; a11y: icons always have a visible text label.

### (c) What this skill warns against for this book
1. **Replacement means replacing.** new-work says never "split the difference into polish on the discarded look"; keeping B's yellow-on-near-black with a new font would fail that test.
2. **Stacking extraordinary moments.** overdrive: "Focus creates impact, excess creates noise". Dial, WebGL grain, pinned scene, view transitions and kinetic titles on one page is the failure; the cover gets the dial and one entrance.
3. **Delight near gravity.** delight.md: jokes and flourish must not trivialise loss or privacy; the dial must never perform at its "abusive" end.
4. **Detector tells.** zero-offset glows, kickers above headings, colored side borders, same-size card grids as structure; the kit must not become identical icon-heading-text cards.

### (d) Top 3 proposals, ranked
1. **IMP-2** the drag-it dial cover (the thesis and the memory test).
2. **IMP-9** the quiet register for gravity chapters (what makes boldness safe elsewhere).
3. **IMP-4 + IMP-3** the two composed themes with one accent and a two-variable-font system (the visible identity change).

---

## 2. frontend-design

### (a) Evidence of reading
- SKILL.md: "Spend your boldness in one place."
- SKILL.md: "Visual structure is information."
- SKILL.md (calibration list): near-black with "a single bright acid-green or vermilion accent" is named as one of the generated-design clusters; today's B and the proposed Night theme sit near it, so the sheet below designs around that.

### (b) What this skill adds to The Weighing

**FD-1 · A palette named from the subject's materials, and a way out of the near-black cluster (REFINE; both themes).**
Subject vernacular: instruments, tolerance bands, calibration certificates, weights. Six named values: **Graphite** #0E1013 (ground), **Weight steel** #A8AEB6 (secondary ink), **Tolerance yellow** #F2C94C (accent: the colour of a tape measure and a tolerance band), **Certificate grey** #EDEFEA (Paper ground), **Stamp ink** #121518, **Bench** #1E2328 (raised surface). The way out of trait 2: yellow is never a glow or a thin underline; it appears only as **flat, physical regions** (the tag's body, the ramp, the Start here button, a 40px tolerance band under the title). Substitution test: swap in another site's name; the tolerance band and ramp would look wrong on it. *Cost:* none; a11y: all pairs computed in IMP-4.

**FD-2 · Type chosen for this subject, with reasons (NEW faces; all pages).**
Display **Bricolage Grotesque** (kept, but re-set: wdth 88-92 at display sizes gives a narrower, more instrument-label feel than the default width). Reading **Literata** (replaces Public Sans for body: a serif designed for long screen reading; FD says serif body takes slightly more line-height, so 1.62 where sans was 1.5). Rejected with reasons: Fraunces (current, a named default), Newsreader/Lora/Crimson (named defaults), Inter/DM/Public Sans for body (the book's body is 100,000 words; a serif reads as "a book", not an app). Pairing contrast: grotesque display plus bookish serif body is two clearly distinct families (FD: "if two, make them clearly distinct"). *Cost:* about 110-130 KB for both variable files (net saving versus today); a11y: size-adjusted fallbacks.

**FD-3 · Layout concept with wireframes and alignment (NEW; cover, chapter, tag).**
Alignment rule: **left aligned everywhere**, including the cover (the centred cover is the template tell).

```
COVER, 390 x 844                       CHAPTER, 1440
+--------------------------+          +------+-----------------------+---------+
| Weighing            Leave|          | rail | 04  The two errors... | TAG     |
|                          |          | tick |  Short answer panel   | glyph   |
|        (  dial  )        |          | tick |  body 62ch, 19px      | Dial    |
|     needle, 7 notches    |          | tick |  ...                  | When    |
| Drag the needle.         |          | tick |  Sections h2          | Ask     |
|                          |          | tick |  ...                  | [Copy]  |
| The Weighing        6rem |          |      |                       |         |
| ======= tolerance band   |          +------+-----------------------+---------+
| [Start here] [Search]    |
| Find help                |          TAG (tool card), 340 x auto
+--------------------------+          (o) <- punched hole, 10px
                                      [glyph 56]  Name (Bricolage 800 1.5rem)
                                      When        small, ink2
                                      - - - - - - perforation (dashed 1px)
                                      Ask yourself: the question, Literata 600 1.25rem
                                      [Copy this card]
```

Why asymmetric: a consistent left edge costs the eye less per line. *Cost:* none; DOM order equals visual order.

**FD-4 · Hero = the most characteristic thing, shown, not described (NEW; cover).**
FD asks the hero to open with "the most characteristic thing in the subject's world". Candidates compared: a receipt (the two errors), the seven-step ramp, a ruler, the dial. The dial wins because it is the book's only mechanism and the only thing a reader can *do* in one second. The default FD names as a trap, "a big number with a small label, supporting stats, and a gradient accent", is refused: no "59 chapters / 100,000 words / 9 tools" stat row on the cover. *Cost:* shared with IMP-2.

**FD-5 · Structural devices that carry information (NEW; chapter, tags, scenes).**
FD: "Visual structure is information." Assignments: **rule weight encodes gravity** (one 1px rule under the title normally; a double 1px rule on gravity chapters, so the reader senses the register before reading); **numbers only where there is a sequence** (dial 1-7, "chapter 12 of 14"; no numbered sections, no numbered tools); **the perforation line means "take this with you"** (it appears only on Tags and the kit sheets, nowhere else); **the letterbox rule means "this is made up"** (it frames scenes only). A device that appears must always mean the same thing. *Cost:* 0.5 KB; a11y: gravity is also stated in text ("Content note"), not by rule alone.

**FD-6 · One orchestrated moment per page type (NEW; policy table).**
Cover: the needle's single 6-degree nudge at 900ms after load, once, to signal it is grabbable (stops on first touch). Chapters: none (the page is the reading). `the-gradient`: the pinned dial scene. Gate: the seal. Kit: none. Crisis: none. Scenes: the title card's rule draws once. Sections never fade and slide up on scroll (FD: "fade-and-slide-up entrances on each section ... read as AI-generated"). *Cost:* under 1 KB.

**FD-7 · Scenes as a register change, built from typography (NEW; every scene block).**
Scene blocks ("Made up, but you've met these people.") switch to: Literata at opsz 36, 1.1875rem/1.62, **first-line indent** (1.25em) instead of paragraph spacing, a 3-line `initial-letter` drop cap on the first paragraph, a title card in Bricolage 800, a ground tint two lightness points off the page ground (Night #12151A; Paper #E8EBE4), a thin letterbox rule above and below, and the label set as real text in a small framed slate. No third family. Measure 54ch (shorter than analysis text, so fiction *feels* different). *Cost:* 1 KB CSS; a11y: contrast the same as analysis pages; the label is a real heading-level text node.

**FD-8 · The interface vocabulary, written once (NEW strings; every page).**
FD's writing section: name things by what the user understands; keep each action named identically through the flow. Proposed strings (new UI only; body words untouched): "Drag the needle." / "Show as a table" / "Copy this card" then "Copied" (same verb through the flow) / "Print this card" / "Night", "Paper", "Match my phone" / "Discreet view" / "Leave" / "Find help" / "Search the book" / "Open the kit" / "Next: {title}" / "Back to contents". Empty search: "Nothing matches that word. Try a plainer one, or Find help." No arrows appended to links, no middle-dot meta strings, no spaced em-dash labels (all three are listed template tells). *Cost:* none; needs owner nod because it is new copy.

**FD-9 · Chapter-end handoff as an object (NEW; end of all chapters).**
The "Next" block is a tag-shaped link carrying the next chapter's number, title and one line of reason, with the same hole and perforation language as tool Tags, so the book has one object grammar (tag = something you take). On gravity chapters it becomes a plain text link. *Cost:* 0.4 KB.

**FD-10 · Self-critique: the accessories to remove (REFINE; pre-build).**
Chanel's rule applied: remove per-movement accent hues (one accent only), tracked all-caps `.loc` labels, the "Movement" label above the h1 (the strip says it), arrow glyphs in buttons, the ramp's gradient bar under the cover title (replaced by the tolerance band), and any glow. Keep the ramp (information), the tag (object), the dial (mechanism). *Cost:* net negative.

### (c) What this skill warns against for this book
1. **The near-black plus single bright accent cluster.** Night + yellow is exactly trait 2; the defence is flat physical use of the accent, not glow.
2. **Tracked all-caps labels, eyebrows and numbered markers.** The book's MOVEMENT labels were built that way; they should become a strip and a sentence-case line.
3. **Fade-and-slide entrances and hover transitions on every card.** The kit's nine cards must not enter in a stagger.
4. **Copy as decoration.** New UI strings must be plain verbs, not brand voice.

### (d) Top 3 proposals, ranked
1. **FD-3 + FD-4** left-aligned layout with the dial as hero.
2. **FD-5** structural devices that mean one thing each (gravity rule, perforation, letterbox).
3. **FD-7** scenes as a typographic register change.

---

## 3. taste-skill

### (a) Evidence of reading
- references/motion.md: "A motion with no purpose is cut."
- references/motion.md: "Scrolling moves nothing but the dealt moment."
- references/scenes.md: "Phones get the still or the light version, never the full scene"
- SKILL.md description: it builds company sites that look "not from a template and not like an art piece", which is the opposite of the owner's art-object reference; the sheet below takes its machinery (dealt moments, budgets, gates) and overrides its taste where the owner has spoken.

Files read: SKILL.md; references moments, scenes, effects-creative, effects-objects, motion, diagrams, backgrounds, perf, gate (headings and rules), layout-v4 section 1-2, system, sections.

### (b) What this skill adds to The Weighing

**TS-1 · Dealt moments: a deal table instead of choosing by taste (NEW; policy for all 59 chapters and 8 other pages).**
taste-skill deals moments rather than choosing them, one on a short page, two on a long one, never three, each in a section of its own, each with a still for phones and reduced motion. Adapted deal for the book: the **cover** gets the dial plus the plate developing; **`the-gradient`** gets the pinned dial; **three chapters** get panel-chapters (TS-4); **about six chapters** get word-highlight (TS-2); **six interludes** get one line each (TS-3); **everything else (about 45 of 59 chapters) gets nothing**: the reading is the page. Deal by chapter archetype (statement, scene, evidence, gravity, tool), not by mood. The ledger of who got what is written to `DESIGN-STATE.md`. *Cost:* policy only; a11y gain (fewer moving parts).

**TS-2 · `word-highlight` on the memory line (NEW; about six chapters).**
A scroll-scrubbed highlight crossing one sentence (the "X, not Y" memory device) as it passes the vertical middle of the viewport: words step from `ink2` to `ink`. Candidates: `the-discipline-of-three-explanations`, `certainty-is-the-tell`, `what-is-evidence`, `assessment-is-not-decision`, `the-cost-of-no`, `one-thing-is-not-a-pattern`. Reduced motion and no-JS: the whole sentence in `ink` (taste's still rule). Phone runs (it is one paragraph of colour change). *Cost:* about 0.8 KB; a11y: contrast of the "unlit" state still at 8.5:1 (Night) and 7.3:1 (Paper), text in DOM order.

**TS-3 · Interlude pages between the six movements (NEW; 6 pages or in-page blocks).**
One screen (`100svh`), one line set at `clamp(2.75rem, 1rem + 9vw, 5.5rem)` Bricolage 800. The line is each movement's existing blurb from `plan.json` (e.g. "Before evidence: the detector itself."): existing words only. The `letters-assemble` moment adapted to a settle (letters rise 8px and fade in, 24ms apart, at most 30 letters, so at most 720ms, once), a still under reduced motion. Never in front of a gravity chapter (a hard cut instead). *Cost:* about 1 KB; a11y: the line is real text.

**TS-4 · "Panel-chapters" for the book's two-readings sections (NEW; "The same evening, twice", "The same week, twice", "The ladder at a birthday party").**
taste's `photo-chapters` (each next panel uncovered from its foot over the last, native sticky, two screens tall) rebuilt with type instead of photographs: panel A is the first reading of the evening, panel B the second. Both panels are real HTML in reading order; the static fallback (phones under 600px tall, reduced motion, no JS) is the two readings stacked with a "Same evening, second reading" label, which is how the book already works. Uncovering is `clip-path: inset(100% 0 0 0)` to `inset(0)`, transform-free, so it is cheap. *Why:* the "twice" structure is the book's teaching trick and has never been designed. *Cost:* about 1.5 KB; no scroll-jacking (native sticky only).

**TS-5 · One-effect-per-page ledger and a context budget (NEW; policy).**
Adapted from effects-usage and perf: at most **one live canvas/WebGL context per page**, everything pauses offscreen and in a hidden tab, every still drawn once. Page-type ledger: cover = the dial (Canvas 2D) plus the plate; chapter = at most one dealt moment; gate = seal only; kit = none; crisis = zero; search = none. No pointer-follow effects at all (phone-first audience). *Cost:* policy; a11y gain.

**TS-6 · Weight budget table with failure levels (NEW; build gate).**
From `perf.md`'s WARN/FAIL idea, set for a text book: cover transfer WARN 300 KiB / FAIL 500 KiB; chapter WARN 220 KiB / FAIL 350 KiB; fonts at most 2 families, 4 files, WARN above 160 KiB; JS WARN above 40 KiB gz for the whole book; images WARN above 120 KiB each; CLS WARN 0.05; requests WARN above 8; `<img>` without width and height fails; set `document.documentElement.dataset.ready = '1'` when the first screen is built so the checker stops waiting. Font licence credit goes in **one** footer line (taste rule 1's credit convention). *Cost:* none; it is a gate.

**TS-7 · Diagram cards for the book's models (NEW; "Three Explanations", "Evidence Ladder", "Dashcam", "Cost of Refusing").**
taste's diagram layouts (`fanin`, `lanes`, `timeline`, `hub`) as inline SVG specimen figures: Three Explanations = three branches fanning from one event into three labelled explanations; Evidence Ladder = vertical lanes with rungs; Dashcam = a timeline with a "what the camera saw" band; Cost of Refusing = two columns of costs. Labels are plain words already in the chapters. taste's pulses (a 2.5-4 s loop) become a **single trace on tap** ("Trace it"), never a self-running loop (reader-safety and reduced motion). *Cost:* about 1.5-3 KB per figure; a11y: each figure has a text equivalent in a disclosure and no information lives only in the animation.

**TS-8 · The cover entrance, ordered: name first, then what to do (NEW; cover).**
taste's hero entrance (the h1 line by line, then lead and buttons, the picture settling) shortened for a hurried reader: title lines 90ms apart, then Start here and Search (120ms later), then the dial (the dial is visible and operable at 0ms; the entrance never delays Leave or the first paint). Total at most 560ms, once. *Cost:* 0.4 KB; a11y: everything operable immediately; reduced motion none.

**TS-9 · Ground tokens in three roles, with the interlude band (NEW; both themes).**
backgrounds.md's `--g-main`, `--g-alt`, `--g-dark`: Paper `--g-main` #EDEFEA, `--g-alt` #E2E6DF (about 0.04-0.05 darker in lightness), `--g-dark` #0E1013 used for **one band per movement** (the interlude sits on the dark ground in Paper theme). Night inverts nothing: its interlude band is `panel2` #1E2328, because a bright inversion at night is a brightness jump (see apple-design). One brand band at most per page. *Cost:* 0.3 KB; a11y: contrast re-verified per band.

**TS-10 · "Every visual renders" as a four-width gate (NEW; build gate).**
taste's rule that every visual renders at 1440, 1024, 768 and 390 turned into a Playwright check for the dial canvas, the figures, the ramp and the Tags: no empty ground, no overflow (`scrollWidth > innerWidth + 1`), no element left at `opacity:0` after scroll. *Cost:* test code only.

### (c) What this skill warns against for this book, and which of its rules fit

| taste-skill rule | Fits a book? | Why |
|---|---|---|
| Equal left and right content edges (rule 4) | Yes | measure and rail already symmetric |
| Every visual renders at four widths (rule 2) | Yes | the dial and figures must not blank |
| Moments dealt, one or two a page, with stills | Yes | the whole restraint philosophy |
| Perf WARN/FAIL budget, `data-ready` flag | Yes | owner wants a small weight budget |
| No caption under any image or visual (rule 1) | **Partly** | data figures need adjacent labels and a text equivalent; put labels *inside* the figure and the equivalent in a disclosure, no caption below |
| One section per screen (rule 3) | **Only for cover and interludes** | 59 chapters are long reading; sections cannot be forced to a screen |
| Hover lift 2px, photo zoom (rule 5) | **No** | phone-first, and hover does nothing on touch; colour-only under `(hover:hover)` |
| Real photographs (rule 6) | **No** | composite fiction, no real people; the painted plate is the only picture |
| Real full-colour product icons (rule 7) | **No** | there are no products; one drawn monoline family |
| Shader effects and scenes only on tech pages (rule 8) | **No (owner overrides)** | a book is not "a technical subject" by taste's table; the owner asked for canvas/WebGL scenes, so cap at one context |
| "Not like an art piece" | **No (owner overrides)** | owner's reference is the experimental art object |
| 60-80 words a screen | No | not a landing page |

Further warnings: (1) taste forbids anything moving with scroll outside the dealt moment, so scroll-driven chapter scenes must each be a named dealt section, never ambient. (2) Its 1.1s hero entrance is too slow for a reader who opened the page in a hurry. (3) Its pointer effects (spotlight, liquid type, cursor) do not exist for this audience.

### (d) Top 3 proposals, ranked
1. **TS-1** the deal table (a whole-book restraint system with named exceptions).
2. **TS-4** panel-chapters for "twice" sections.
3. **TS-6** the weight budget with failure levels.

---

## 4. apple-design

### (a) Evidence of reading
- SKILL.md: "Think of animation as a conversation between you and the object, not something prescribed by the interface."
- SKILL.md §14: "Reduced motion doesn't mean *no* feedback — it means a gentler, non-vestibular equivalent."
- SKILL.md §16: "Simplicity — not minimalism."

### (b) What this skill adds to The Weighing

**APL-1 · The dial as direct manipulation with a spring needle (NEW; cover dial, `the-gradient`, kit).**
Pointer Events with `setPointerCapture`; the needle follows the finger 1:1 and keeps the **grab offset** (the angle between where you touched and the needle), so it never jumps to the finger. A short position/time history gives release velocity; **velocity projection** (`project(v, 0.998)`) chooses the notch the gesture was *heading* for, then a spring carries the needle there with the velocity handed off. Spring: damping 1.0 (critically damped), response 0.4s. No overshoot at any notch: a bouncing needle on "abusive" would read as a toy. The ends use **rubber-banding** (resistance past notch 1 and notch 7, never a hard stop and never a bounce). The needle is **interruptible**: grabbing it mid-settle takes over from its current angle. Keyboard parity: arrows step one notch, Home/End jump, Space/Enter announce; a spring retarget, not a restart. *Cost:* about 2 KB; a11y: slider semantics, `aria-valuetext`, table equivalent, reduced motion = 120ms cross-fade, no spring.

**APL-2 · Sheets with detents for Contents, Search and help (NEW; phone dock).**
Contents, Search and the "Reading settings" sheet slide from the dock button that opened them (symmetric path: "if something disappears one way, we expect it to emerge from where it came"). Detents: peek (35svh), half (65svh), full (92svh); drag handle 44px tall; release velocity is projected to the nearest detent; damping 0.8 / response 0.3 for sheets (Apple's drawer values) because a flick carried momentum. Always a visible Close button; Esc closes; the sheet never traps focus (focus returns to the trigger). **Leave and Find help are never in a draggable sheet**: they are fixed buttons. *Cost:* about 2.5 KB; a11y: `dialog` semantics, inert background, reduced motion = opacity only.

**APL-3 · Materials: a translucent dock and header that obey the three preference queries (REFINE; header, dock).**
Dock and header as one thin functional layer: `backdrop-filter: blur(16px) saturate(160%)`, ground at 78% opacity, a bright 1px top edge in Night (`rgba(255,255,255,.08)`) and a 1px ink hairline in Paper. No hard divider under the header: a 24px gradient scroll-edge mask fades content under it. Colour sits on a solid layer: **Leave is a solid ink-inverted button on a solid chip**, never translucent. `prefers-reduced-transparency`: solid #161A1E / #E2E6DF, no blur. `prefers-contrast: more`: 2px solid borders. Never stack two translucent surfaces. Weight is the only cost: one blur layer, capped at 16px (Safari cost). *Cost:* about 0.5 KB; a11y: contrast measured against the *worst* content passing beneath.

**APL-4 · Typography with size-specific tracking and optical sizing (REFINE; all pages).**
Tracking is a function of size: display 80px at -0.03em; 36px at -0.015em; 22px lead at 0; 17-19px body at 0 (+0.005em in Night); 13px micro at +0.02em. Leading falls as size rises (0.96 display, 1.1 h2, 1.5 lead, 1.62-1.68 body). Weight, size and leading move together as a set. `font-optical-sizing: auto` for both variable faces so letterforms change shape with size. Everything in `rem`; the Reading settings sheet (IMP-11) scales text 100/112/125% without breaking layout (Dynamic Type equivalent). The system font is the *fallback* stack only (size-adjusted), because the book's long reading earns a custom serif. *Cost:* none beyond the fonts.

**APL-5 · View-transition continuity with spatial consistency (NEW; contents to chapter, chapter to chapter).**
Cross-document `@view-transition { navigation: auto }`: the contents row's numeral and title morph into the chapter's numeral and title (shared `view-transition-name` per chapter); **Next** slides the page left by 24px with a 320ms drawer curve `cubic-bezier(0.32, 0.72, 0, 1)`, **Back** the mirror image (symmetric path); the dock and Leave carry fixed `view-transition-name`s so they do not move at all during a transition. Under reduced motion: a 150ms cross-fade. On the crisis page and from Leave: **no transition** (instant). Unsupported browsers (Firefox): plain navigation. *Cost:* about 1 KB CSS; a11y: focus lands on the h1 after navigation.

**APL-6 · Multimodal feedback only where it earns it (NEW; dial notch, gate seal, Copy).**
Causality, harmony, utility. A **10ms haptic tick** on each notch (`navigator.vibrate(10)`, Android only; iOS has none), fired on the same frame as the needle snap; a **single 18ms tick** on the gate seal; nothing on ordinary taps. **No sound by default**; audio exists only as tap-to-play speech (`speechSynthesis`, zero asset weight, voice varies by device) on scenes. Haptics are never used when `prefers-reduced-motion: reduce` is set, because that setting often travels with vestibular and sensory sensitivity. *Cost:* 0.2 KB; a11y: nothing is conveyed by haptics alone.

**APL-7 · Hint in the direction of the gesture (NEW; dial, sheets, tags).**
The needle at rest is **parked 8px short of notch 1** and nudges toward the scale once at 900ms (one 6-degree movement, cancelled on first touch), hinting direction. Sheets show a 6px-tall handle and open 4px on press to hint they follow the finger. The chapter's Tag **peeks 20px** from the bottom edge on phones once the first section has scrolled past, hinting it can be pulled up (tap target the full 56px). *Cost:* 0.6 KB; a11y: all three are also plain buttons; reduced motion removes the nudge and peek.

**APL-8 · A designed reduced-motion / reduced-transparency / more-contrast triple (NEW; table + CSS, all pages).**
Each effect gets three authored variants, not "off": the needle (spring / 120ms cross-fade / same), the sheets (slide / opacity 200ms / solid with border), the view transition (slide + morph / cross-fade 150ms / cross-fade), the panel-chapters (uncover / both panels stacked / both stacked with borders), the plate developing (1.6s / appears finished / appears finished), the dock (blurred / solid / solid with 2px border). Avoid full-viewport moving backgrounds and slow 0.2Hz loops (apple §14); large moving objects are semi-transparent while travelling. *Cost:* about 1 KB; a11y core.

**APL-9 · Eight foundations as the book's interface contract (NEW; documentation + decisions).**
Purpose (decide what *not* to build: no gamified progress, no streaks); Agency (every action undoable: untick, re-hide, reset the dial); Responsibility ("anticipate misuse": Leave, Find help, Discreet view, the dock never obscured); Familiarity (back is back; sheets look like sheets); Flexibility (Reading settings, keyboard, print); **Simplicity not minimalism** (a visible "Where am I?" header line beats hiding it); Craft (every spacing/timing value defensible: tokens only); Delight (a consequence of the other seven). Written as a one-page contract checked at each build. *Cost:* none.

**APL-10 · Wayfinding on every screen: where am I, where can I go, what is there, how do I get out (REFINE; header).**
Header line (Bricolage 600 13px, never hidden on scroll-up): "Movement 4 of 6 · chapter 12 of 14" (as text *and* the strip), the chapter's name, Search, Contents, **Leave**. The header hides on scroll-down and returns on scroll-up; the dock stays. Direct specific labels: "Contents", "Search the book", "Open the kit", never "Menu" or "Home". *Cost:* 0.3 KB; a11y: current location also in `aria-current`.

**APL-11 · Prototype interactively before the full build (NEW; process).**
"An interactive demo is worth a million static designs": build the dial as a standalone page first, tune spring (damping 1.0, response 0.35-0.5), velocity projection and rubber-band by hand on a real phone, then place it in the cover. Same for the sheet detents. *Cost:* a day, no shipped weight.

### (c) What this skill warns against for this book
1. **Bounce by reflex.** Damping 0.8 is for momentum-carrying gestures; on a dial whose far end names abuse, overshoot reads as play. Critically damped only.
2. **Translucent chrome that hides the one thing that must stay legible.** Leave stays on a solid layer; never stack translucent layers.
3. **Delight as confetti.** The foundations make delight a consequence of the other seven; a celebration at the end of a chapter would be wrong for this audience.
4. **"Default to the system font."** It would drop the reading serif; the answer is size-adjusted system fallbacks plus variable optical sizing.

### (d) Top 3 proposals, ranked
1. **APL-1** direct-manipulation spring dial with velocity projection and rubber-band ends.
2. **APL-5** view-transition continuity with symmetric forward/back paths.
3. **APL-8** the designed reduced-motion / transparency / contrast triple.

---

## 5. emil-design-eng

### (a) Evidence of reading
- SKILL.md: "Never animate keyboard-initiated actions."
- SKILL.md: "Never use ease-in for UI animations."
- SKILL.md: "slow where the user is deciding, fast where the system is responding."

### (b) What this skill adds to The Weighing

**EMI-1 · A frequency table that decides what animates (NEW; the whole interface).**
Emil's first question is how often it is seen. Applied: **Search (the "/" key and the dock button, tens of uses a visit)**: opens instantly, no animation, same on repeat opens. **Next chapter (dozens)**: only the view transition (APL-5), 320ms max, skipped when triggered by keyboard (`n`/`p`). **Contents sheet**: standard 240ms open, 160ms close. **Copy this card (occasional)**: the 160ms tear. **Gate seal, quiz reveal (rare)**: allowed the 160-200ms flourish. **Leave (never expected)**: no motion at all; `location.replace` is instant. A table like this in `DESIGN-STATE.md` is the book's motion budget. *Cost:* none; a11y gain.

**EMI-2 · Strong custom easing tokens (REFINE; whole book).**
Built-ins are too weak. Tokens: `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)` (entrances and press release), `--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)` (on-screen movement, the needle if not a spring), `--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1)` (sheets and the next-chapter slide). Durations: press 120-160ms, popover 125-200ms, sheet 240ms, view transition 320ms. UI stays under 300ms; only the cover entrance may reach 560ms. No `ease-in` anywhere; no `transition: all`. *Cost:* 0.3 KB.

**EMI-3 · Press feedback, origin-aware popovers, never scale(0) (REFINE; all controls).**
Buttons `:active { transform: scale(0.97) }` 160ms ease-out (colour change 120ms); on **Copy this card** the label swaps through a `filter: blur(2px)` + opacity 0.7 for 200ms so "Copy this card" and "Copied" blend rather than overlap. Tool-glossary popovers (tap, not hover) grow from `scale(0.96)` + opacity with `transform-origin` at the trigger, never from 0. Dock buttons give press feedback on pointer-down, not on release. Under `(hover: hover) and (pointer: fine)` only, hover changes colour (no movement). *Cost:* 0.4 KB.

**EMI-4 · The clip-path toolbox, spent on three meaning-bearing pieces (NEW).**
(1) **"The two receipts"** in `the-two-errors-and-what-they-actually-cost`: two receipts side by side, each printing downward as `clip-path: inset(0 0 100% 0)` to `inset(0)` (700ms linear, once, on first view; the lines are real text, in reading order), so the reader watches the two costs itemise; static fallback = finished receipts. (2) **The camera test** (its own section in `what-is-evidence`, and the Dashcam tool): a **comparison slider** (two layers, top one clipped `inset(0 50% 0 0)`) between "what a camera records" and "what you inferred", draggable with pointer capture and keyboard arrows; uses only the paired lines the book already has. (3) **The movement strip** active state: a duplicate strip clipped to the current segment so the colour change glides (Emil's tabs trick), 200ms. *Cost:* about 2 KB total; a11y: the slider is `role="slider"`, the receipts and both slider layers are readable text.

**EMI-5 · Asymmetric timing: slow where the reader is deciding (NEW; gate, quiz, dial commit).**
Fast where the system answers, deliberate where the reader decides. Gate: ticking is instant (100ms), the seal appears 160ms after the seventh tick, un-ticking removes it in 120ms. Quiz: tap-to-reveal is 200ms ease-out in, 120ms out ("Hide answers" resets). Dial: touching the needle takes it at once (0ms), settling takes 300-500ms of spring. Nothing uses Emil's hold-to-delete pattern: **Leave never requires a hold** (a delay in an escape control would be harmful). *Cost:* none.

**EMI-6 · Short stagger only where a list appears as a list (NEW; quiz batches).**
Quizzes appear in batches of four on tap: the four items enter 40ms apart (160ms total), 8px rise, 240ms ease-out, never blocking tap. No stagger on the kit's nine Tags (they are a collection, not a list that arrives), none on scroll. *Cost:* 0.2 KB; reduced motion = none.

**EMI-7 · Transitions, not keyframes, for anything the reader can interrupt (REFINE; engineering rule).**
Use CSS transitions and `@starting-style` for the Copied toast, popovers and the seal so a second tap retargets instead of restarting; use WAAPI only for the receipts and needle if not spring-driven. The toast pauses when the tab is hidden. *Cost:* none.

**EMI-8 · Blur to mask the crossfade between chapters (NEW; view transitions).**
Where the old and new page overlap in the cross-document view transition, add `filter: blur(2px)` on the outgoing layer ramping to 0 on the incoming one (keep under 20px; Safari cost). It removes the "two objects overlapping" look that a plain crossfade has. Off under reduced motion and on gravity chapters. *Cost:* 0.2 KB.

**EMI-9 · Instant repeat for tooltips and glossary popovers (NEW; tool glossary).**
Tap a tool name: the glossary popover opens with 160ms origin-aware growth. Tap another tool name while one is open: it swaps instantly with no animation (Emil's tooltip rule), making a run of glossary lookups feel fast. *Cost:* 0.3 KB.

**EMI-10 · Review protocol: slow motion and "the next day" (NEW; process).**
A `?slow=5` query multiplies every duration token by 5 so each motion can be inspected frame by frame (`--motion-scale` custom property); every motion item is reviewed once the day after it is built, at 1x on a real phone and at 5x on desktop. Test on a real mid-range Android and an iPhone. *Cost:* 0.1 KB, dev-only.

**EMI-11 · Touch-device hover discipline (REFINE; all hover rules).**
Every hover rule sits inside `@media (hover: hover) and (pointer: fine)`; touch gets only `:active`. Removes the sticky-hover look after a tap on phones. *Cost:* none.

### (c) What this skill warns against for this book
1. **Animating high-frequency actions.** Search and next-chapter by keyboard get no animation; Leave gets none ever.
2. **Long ease-in and slow UI.** A 400ms drawer would feel slow to a frightened reader; keep sheets at 240ms.
3. **Using the hold pattern anywhere near safety.** Hold-to-confirm on Leave or find-help would add a delay to an escape.
4. **Blur and stagger as decoration.** Both are allowed only to mask a crossfade or stage a list that arrives as a list.

### (d) Top 3 proposals, ranked
1. **EMI-1** the frequency table (the whole motion budget in one sheet).
2. **EMI-4** receipts, camera slider and strip glide (three meaning-bearing clip-path pieces).
3. **EMI-3** press feedback and the blur-masked "Copy this card" swap.

---

## 6. cognitive-design

### (a) Evidence of reading
- resources/educational-design.md: "Practicing retrieval (active recall) creates stronger memory traces than passive re-reading."
- resources/cognitive-foundations.md: working memory "4±1 chunks"; recognition beats recall (read with frameworks.md Tier 3 and 4, quick-reference.md's 20 principles, and educational-design.md's worked-example fading).

### (b) What this skill adds to The Weighing

**COG-1 · A retrieval ladder with no storage: "From earlier" (NEW; start of each movement and each interlude).**
The book already has recall quizzes at chapter end (immediate retrieval). The spacing effect says a *delayed* retrieval beats a second immediate one. At the start of each movement a block "From earlier" re-serves **three existing recall items** drawn from two chapters back, chosen deterministically from chapter order at build time (so no storage, no tracking, no scores). Low-stakes (no score, unlimited), with the book's own answer as the feedback. New UI string only: "From earlier". Data is a small build-time JSON (about 4-6 KB). *Cost:* about 1.5 KB script plus data; a11y: items are real controls, revealed with the same pattern as the chapter quizzes; no timer.

**COG-2 · The five-part rhythm signalled by five stable shapes (NEW signalling; every core chapter).**
The book repeats short answer, argument, memory device, recall, field card. Signalling and consistency: each part gets one fixed, learnable form so the reader decodes the structure once. **Short answer** = panel at the top headed in sentence case; **argument** = prose in the 62ch measure; **memory device** = a full-measure pull line in Bricolage 700 at 1.75rem under a 2px rule; **recall** = a quiz block with one drawn chevron control; **field card** = the Tag. A reader skimming on a bus can find "the answer" and "the handle" without reading in between. *Cost:* about 1 KB; a11y: each part is also a labelled landmark-level heading, never conveyed by shape alone.

**COG-3 · Dual coding for the nine tools: a silhouette glyph set and an inline chip (NEW; Tags, running text, kit, contents).**
Glyph plus word always, never glyph alone. Nine glyphs differ by **silhouette** (they must survive a 24px squint test): Dial = circle with needle; Aftermath Check = circle with a trailing arc (an echo); Evidence Ladder = two rails, three rungs; Three Explanations = one point fanning to three lines; Safe to Find Out? = an open gate; One-Sentence Check = one line with a caret; Cost of Refusing = a receipt; Dashcam = rounded rectangle with a lens dot; Track Record = tally strokes with a slash. Wherever a tool is named in running text, a 16px **chip** (glyph + name) appears; tap opens a popover with its "When" and "Ask yourself" lines (recognition over recall). *Cost:* about 6 KB for glyphs, 0.8 KB for chips; a11y: chips are buttons with names, popover is Esc-closable.

**COG-4 · Worked examples with fading across the scenes (NEW; scenes and "put it on a rung"-style sections).**
For novices a worked example lowers extraneous load; then fade the support. Pattern, using only the book's own text: **annotated** (the first scene in a movement shows the tool applied, step by step, with the book's "notice how" lines) then **half** (the last step hidden until tap) then **open** (the reader places the case on the dial or rung, then reveals the book's own placement). Apply in Movement III ("The same week, twice", "Sort the entries", "The ladder at a birthday party", "Put it on a rung"). Never invent an answer where the book gives none. *Cost:* about 1.5 KB; a11y: reveal buttons keyboard-reachable, answers real text, live region announces reveal.

**COG-5 · Encoding hierarchy for the numbers (NEW; `most-people-most-days`, `the-two-errors-and-what-they-actually-cost`, `scoring-your-own-past-calls`, `track-record-sheet`).**
Position and length for precise comparison, area and colour only for secondary cues. **Unit chart** (one dot = one person) for "The two rooms" and "Carry two numbers"; **dumbbell** (predicted vs actual) for track record; no pie, no radar, no 3D. Direct labels on the figure (spatial contiguity: no legend to cross-reference); colour-blind-safe by using lightness and marker shape, not hue. Text table equivalent in a disclosure. Use only where the book states real numbers; never invent data for decoration. *Cost:* 1-3 KB per figure, generated at build time as inline SVG.

**COG-6 · Focus-plus-context on the dial (NEW; dial and ramp).**
Seven positions exceed 4±1 chunks. Without inventing groupings (words frozen): the current notch's label enlarges (Bricolage 800 20px) while the others hold 13px at `ink2` (never dimmer than AA); the two neighbours stay at 13px ink. The table equivalent is chunked as 3 rows for the tests (freedom, repetition, response) against the current position only. On the ramp (kit, `the-gradient`), a number 1-7 sits inside each step so position is never colour only. *Cost:* 0.4 KB; a11y core.

**COG-7 · Visible state without storage (NEW; every chapter).**
Recognition over recall of "where am I": the text line "Movement 4 of 6 · chapter 12 of 14", the strip, and a sticky "In this chapter" sheet listing the h2s with the current one marked (observer-driven, scroll-linked, no text moves). No "continue where you left off" (it needs storage); the browser's native scroll restoration does that job. *Cost:* about 1 KB; a11y: current section marked with `aria-current="location"`.

**COG-8 · Registers as tokens: calm, gravity, relief (REFINE; all chapters).**
Tier 3 (emotional engagement): tone must match the reader's state: "calm for high-stress tasks". `data-register`: **calm** (default: leading 1.62, h2 space above 48px), **gravity** (leading 1.72, space above 64px, measure 58ch, no accent fills; see IMP-9), **relief** (the final "Quick check before you go" section of each movement gets a flat panel and a larger bottom margin, nothing else). Registers change spacing and fill, never contrast below AA. *Cost:* 0.5 KB.

**COG-9 · Gestalt on the Tag and the strip (NEW; tags, strip).**
Closure and figure-ground: the Tag's silhouette (hole, notch) reads as a strong figure against the ground; proximity: glyph and name at 4px, "When" and "Ask yourself" at 16px, the perforation as a continuity line separating *what it is* (above) from *what you do* (below); similarity: the six strip segments are identical but for the current one. *Cost:* none beyond the Tag.

**COG-10 · Recognition targets for the empty search and the cover (NEW; search, cover).**
A zero-result state shows the nine tool glyphs and the seven dial labels as tappable recognition targets, plus the existing situation chips, and Find help; no typed-history (a query is sensitive; nothing is stored). On the cover, situation chips stay (recognition of "my situation" beats a search box). *Cost:* 0.5 KB; a11y: all targets 44px.

**COG-11 · Coherence rule: nothing decorative inside the reading column (REFINE; Paper grain, rulers, textures).**
Mayer's coherence principle: remove extraneous content. Grain, textures and ticks appear on the cover, plate and interludes only; the reading column is flat ground and text, always. The ruler lives in the rail, never behind or between lines. *Cost:* negative.

### (c) What this skill warns against for this book
1. **Behavioural alignment as nudging.** Tier 4 ("guide users toward desired behaviors") is dangerous in a book about telling manipulation from ordinary behaviour; defaults favour the reader and nothing urges.
2. **"Accomplishment visible" and progress as motivation.** Checkmarks for completion would contradict the owner's no-progress-UI rule; the strip is orientation only.
3. **Overloading working memory with the seven-position dial.** Never show seven equal-weight labels plus three tests at once on a phone.
4. **Split attention.** A legend under a figure, a caption below the dial, or text over the plate each costs the reader a lookup.

### (d) Top 3 proposals, ranked
1. **COG-1** "From earlier" delayed retrieval with no storage.
2. **COG-3** the nine-glyph silhouette set with inline chips.
3. **COG-2** the five-part rhythm in five fixed shapes.

---

## 7. refactoring-ui

### (a) Evidence of reading
- SKILL.md: "Design in grayscale first. Add color last."
- SKILL.md: "Combine levers, don't multiply — primary text = large OR bold OR dark, not all three; save "all three" for the single most important element".
- references/theming-dark-mode.md: "Elevate with lightness, not shadow".

### (b) What this skill adds to The Weighing

**RUI-1 · A grayscale-first neutral ladder, designed before any colour (NEW; both themes).**
Eleven cool-tinted steps per theme (hue about 245, very low chroma, never pure grey, never pure black). **Night:** N0 #0E1013, N1 #161A1E, N2 #1E2328, N3 #272D33, N4 #343B43, N5 #4A525B, N6 #5D656E, N7 #7A8088, N8 #A8AEB6, N9 #CDD0D4, N10 #ECEAE4. **Paper:** P0 #EDEFEA, P1 #E2E6DF, P2 #D9DDD5, P3 #C5CBC3, P4 #A9B0A8, P5 #8A918A, P6 #5B636B, P7 #474E56, P8 #2B3036, P9 #1B1E22, P10 #121518. Every page is signed off in greyscale (the squint and greyscale tests) *before* the one accent is added. Accent: one hue, `#F2C94C`, five tints for fills only. *Cost:* 1 KB; a11y: contrast pairs computed (e.g. N8 on N0 8.5:1; P7 on P0 7.3:1).

**RUI-2 · A constrained spacing scale and a "too much white, then remove" rule (REFINE; all pages).**
Scale `4 8 12 16 24 32 48 64 96 128` (the owner's 8px grid with a 4 half-step used only for icon/label and tick spacing). Rules: space **between** groups exceeds space **within** them (within 8-16, between 48+, between sections 96-128); chapter h2 `margin-top: 64px; margin-bottom: 16px`; the reading column is `max-width: 62ch`; forms and tags 300-500px wide, never full width. Start generous and remove. *Cost:* none.

**RUI-3 · A three-lever hierarchy for the Tag, with labels as secondary (NEW; every Tag, the short-answer panel).**
Hierarchy through size, weight and colour, combined not multiplied. On the Tag: name = Bricolage 800 1.5rem (big and bold); "When" = 0.9375rem, ink2 (small, quiet; the label is secondary); **"Ask yourself" question = Literata 600 1.25rem, full ink** (the action carries weight, not colour); a Copy button below. One element per card uses all three levers: the question. Labels in sentence case, not small uppercase (resolving the skill's own habit against frontend-design's tell list). *Cost:* none.

**RUI-4 · An elevation system that works in the dark (NEW; sheets, popovers, tags).**
Night elevates by **lightness**: level 0 N0, level 1 N1 (cards), level 2 N2 (tag, popover), level 3 N3 (sheet), no shadows. Paper uses a two-part shadow scale (a tight crisp one plus a large soft one): level 1 `0 1px 2px rgba(18,21,24,.14), 0 2px 6px rgba(18,21,24,.06)`; level 2 `0 1px 2px rgba(18,21,24,.14), 0 8px 24px rgba(18,21,24,.08)`; level 3 `0 2px 4px rgba(18,21,24,.12), 0 20px 40px rgba(18,21,24,.14)`. No hard-offset shadows, no glows, the gate seal is flat. *Cost:* 0.4 KB.

**RUI-5 · A radius and border scale (REFINE; replaces the 2/3/5/10/14 sprawl).**
Four values only: **0** (text blocks, rules), **3px** (tags, buttons, inputs, quiz items), **14px** (sheets and popovers), **pill** (chips). Borders: 1px hairline for decoration; 1px **control edge** (N7 / P6) for anything interactive (so it meets 3:1); focus ring 2px with 3px offset, accent on Night and Stamp ink on Paper, tested against both neighbours. *Cost:* none; a11y gain.

**RUI-6 · Tables that adapt (NEW; the comparison tables, A to Z, weighing sheet).**
Numbers right-aligned in tabular figures, text left; consistent precision; **horizontal rules only**, no zebra, no vertical rules; header row small, ink2, sentence case (headers are secondary); 12px/16px cell padding with 44px minimum row height for touch; first column sticky in the scroll box. Below 560px, tables with up to four columns restack into labelled rows (`td::before { content: attr(data-label) }`, labels copied from the table's own header words at build time). Existing keyboard-reachable scroll regions stay. *Cost:* about 1 KB; a11y: semantics preserved; restacked rows keep their header text via the labels, and the restack is covered by a screen-reader test.

**RUI-7 · Button hierarchy with an "escape" class (NEW; whole interface).**
Primary: filled accent, **one per view** (Start here, Next). Secondary: outlined with a control edge (Search the book, Copy this card). Tertiary: text. A fourth class, **Escape**: solid ink-inverted (Night `#ECEAE4` on `#0E1013` text; Paper `#121518` with `#EDEFEA` text), min 48px, label "Leave", never red, never the accent, never styled like a destructive action. **Find help** is a secondary solid with a 2px control edge. No destructive buttons exist in the book. *Cost:* 0.3 KB.

**RUI-8 · A three-state theme control with no stored preference (NEW; header or Reading settings).**
A segmented control "Match my phone | Night | Paper" with drawn icons, `aria-pressed`, a 200ms colour-only transition (never a bright flash at night). The skill's `localStorage` advice does not apply (the book stores nothing); the choice is a URL parameter carried on internal links for the visit, resetting on a fresh visit to the phone setting. `<meta name="color-scheme" content="dark light">` and two `theme-color` metas keyed by media query. *Cost:* about 1 KB; a11y: current state announced; forced-colors respected.

**RUI-9 · Empty state with a drawing, not a shrug (NEW; search zero-result, quiz-hidden state).**
Zero-result search: the dial drawn at rest (needle parked off the scale), the line "Nothing matches that word. Try a plainer one, or Find help.", then recognition targets (COG-10). Tone is plain, not playful: the empty state on a book like this is calm, never cute. *Cost:* 0.6 KB reusing the dial SVG.

**RUI-10 · Data-visualisation tokens (NEW; figures in chapters and sheets).**
Sequential colour = lightness ramp of the one accent (the ramp tokens); categorical colour avoided (shape and direct label instead); gridlines hairline; axes with plain words; tables beside charts; "Alternative: simple numbers" where one number is the point (the two numbers in "Carry two numbers" set at 3rem tabular on a flat panel). *Cost:* 0.5 KB shared.

**RUI-11 · Composition that breaks the grid on purpose (NEW; desktop chapter, kit, about).**
"Don't center everything": left-align by default; the sticky Tag overlaps the text column's right edge by 24px on desktop; the plate bleeds to the viewport edge on the About page; in the dial's seven-position list the current position is featured (large) and the rest minimise; the kit's first Tag (the Dial) is double size. *Cost:* none.

### (c) What this skill warns against for this book
1. **Persisting the theme in `localStorage`.** Its toggle recipe stores the choice; this book must not, so use the system setting plus a per-view URL parameter.
2. **Small uppercase labels as the default de-emphasis.** It reads as template chrome and as tracked caps; use sentence-case, smaller, quieter ink.
3. **Semantic red for anything near safety.** Red on Leave, Find help or the gate competes with the signal and implies alarm.
4. **Shadows in the dark theme.** They vanish; raise with lightness.

### (d) Top 3 proposals, ranked
1. **RUI-1** the greyscale-first neutral ladder (the foundation of both themes).
2. **RUI-7** the button hierarchy with an Escape class (Leave).
3. **RUI-6** adaptive tables.

---

## 8. ux-heuristics

### (a) Evidence of reading
- SKILL.md (heuristic 3): "Undo beats "Are you sure?" dialogs — users click through confirmations without reading."
- SKILL.md (Krug's Trunk Test): "Drop a user on any random page (like being released from a car trunk at a random spot)".
- references/dark-patterns.md: the Mirror Test heading, read with the checklist for forced continuity, confirmshaming and false urgency.

### (b) What this skill adds to The Weighing

**UXH-1 · The Trunk Test as a header spec and an automated test (NEW; header and a build check).**
Six questions, six answers on every page: **What site is this?** wordmark; **What page?** the h1; **Major sections?** the movement strip and "Contents"; **Options here?** the dock; **Where am I in the hierarchy?** "Movement 4 of 6 · chapter 12 of 14" plus `aria-current`; **Where is search?** icon, "Search the book", the "/" key. A Playwright check drops onto five random pages (including the gate and a scene) and asserts all six answers exist in the first screen or the header. *Cost:* test code; a11y gain.

**UXH-2 · Visibility of system status, as announced text (NEW; Copy, search, gate, dial, quiz, theme).**
Every action acknowledges itself in text and to assistive tech (`aria-live="polite"`): "Copied" (never a silent copy), "12 matches for control", "Seven of seven ticked. You can go on.", dial `aria-valuetext` "4 of 7: unkind", "4 of 12 shown", "Night view". No silent failures; a failed Copy says "Could not copy. Select the text and copy it yourself." *Cost:* 0.6 KB.

**UXH-3 · User control: undo beats confirm; Esc twice declared; Back never breaks (REFINE; whole interface).**
Every toggle is reversible: untick, re-hide answers, reset the dial to parked, close sheets. **No confirmation dialogs anywhere**, including Leave (one tap, `location.replace`, so Back does not return). Esc twice leaves, declared once on first use and in the shortcuts sheet. Sheets and view transitions push and pop history correctly; Back from a sheet closes the sheet. *Cost:* 0.8 KB.

**UXH-4 · Error prevention for the costly slip: the dock layout (NEW; phone dock).**
The costly slips are an accidental Leave (loses place) and a missed Leave (the safety failure). Layout: `[Contents] [Search] [Next]` as icon-plus-label squares, a 16px gap, then **[Leave]** as a labelled pill of a different shape (so it is never mistaken by shape or spacing); every target at least 48px with at least 8px between; no swipe gesture can trigger Leave; the Contents sheet's close button sits well away from Leave. Alternative to test on a phone card: Leave at the far left edge for left-handed reach. *Cost:* none; a11y gain.

**UXH-5 · Recognition rather than recall: the tool strip (NEW; Contents sheet, kit, chapter).**
A persistent row of the nine tool glyphs with names in the Contents sheet and at the top of the kit; the current chapter's tool is marked; each glyph is a link to its card. In chapters, the inline chips (COG-3) are the recognition aid. The A to Z page is the browsable twin of search. *Cost:* 1 KB; a11y: names always visible.

**UXH-6 · Flexibility and efficiency: optional shortcuts (NEW; keyboard).**
`/` Search, `c` Contents, `n` / `p` next and previous chapter, `k` the kit, `?` shortcuts sheet, Esc Esc Leave. Active only when focus is not in an input and never overriding browser or screen-reader keys; the shortcuts sheet is the one place they are documented. No animation on keyboard-triggered actions (see EMI-1). *Cost:* about 0.7 KB.

**UXH-7 · Help and documentation: a "How to read this page" sheet (NEW; dock "?" and cover).**
A "?" opens a sheet: the five-part rhythm legend (COG-2), the shortcuts, the three theme choices, Discreet view, and a link to the chapter "How to use this book". Contextual, task-focused ("How do I leave quickly?"). New UI strings only. *Cost:* 1 KB; a11y: a real dialog.

**UXH-8 · One term per concept: the terminology audit (REFINE; owner decision).**
The structure uses **"Toolbox"** (the movement), **"The kit"** (the `field-card` page title) and "field card"; tools are "cards", "Tags" and "tools". Heuristic 4 says one term per concept. Proposal: interface strings say **"The kit"** for the page and **"Tool"** for each item, and the movement label is reconciled by the owner (changing a movement title is a words change, so it is flagged, not done). Likewise "Find help" (dock) versus "Help, now" (the crisis page heading): align the dock label to the page or the reverse. *Cost:* none; needs an owner decision.

**UXH-9 · The dark-pattern firewall and the Mirror Test (NEW; policy + a build check).**
A book about manipulation must not manipulate. Banned, grep-tested in the build: streaks and badges, countdowns and urgency, confirmshaming copy ("No thanks, I like being manipulated"), autoplay or default-on audio, **pre-ticked gate boxes**, "continue where you left off" tracking, exit-intent popups, forced-continuity patterns, and any progress bar framed as motivation. The Mirror Test: would the reader be comfortable if the author explained this element aloud? Optionally a plain page "How this page is built" (what it never does; new copy, owner approval). *Cost:* 1 KB for a page, none for the check.

**UXH-10 · Heuristic conflicts decided on the record (NEW; DESIGN-STATE entry).**
Simplicity versus flexibility = progressive disclosure (Reading settings behind one button). Efficiency versus error prevention = undo, not confirm. Discoverability versus minimalism = **Leave is never hidden for minimalism**. Guidance versus control = the safety gate **informs, never blocks**: it answers when you tick, and the reader can always continue (a locked gate would turn a safety feature into a hurdle for the reader who needs the answer). *Cost:* none.

**UXH-11 · A severity-rated cognitive walkthrough with six personas (NEW; test plan).**
Personas: frightened reader at 2am who needs Leave and Find help; first-time curious reader; sceptic wanting sources; skimmer on a bus; returning reader looking for a tool; reader sharing a Tag with a friend. Five tasks each, rated 0-4; release gate: no severity 3+ open, no severity-2 on the crisis path. *Cost:* test time.

**UXH-12 · Get rid of half the words in the chrome (REFINE; dock, sheets, cover).**
Krug's third law applied to interface text only: dock labels one word each, sheet titles one word, no welcome copy on the cover, cover instructions at most six words ("Drag the needle."). Prose in the book is frozen and exempt. *Cost:* negative.

### (c) What this skill warns against for this book
1. **"One primary CTA per page" taken literally.** The cover has Start here, Search, Leave and Find help; the answer is a clear rank (Start here primary; Leave and Find help visually separate), not hiding the safety actions.
2. **"Don't make me think" versus a book about thinking.** Apply it to chrome, never to the reasoning the book teaches.
3. **Clever names lose to clear names.** The tool names (Dashcam, Track Record) are the book's own; keep them and clarify with the "When" line.
4. **Confirmation dialogs.** None; the book has no destructive action.

### (d) Top 3 proposals, ranked
1. **UXH-4** the dock layout built around the two costly slips.
2. **UXH-9** the dark-pattern firewall and Mirror Test.
3. **UXH-10** the recorded conflict decisions (especially: the gate informs, never blocks).

---

## 9. design-director

### (a) Evidence of reading
- SKILL.md: "Nothing reaches the owner that a machine could have rejected."
- docs/design-catalogue/07-choosing-and-combining.md: "Spectacle needs rest to read as spectacle."
- 07 §2: "A restraint budget: at most 3 simultaneous "feature effects" per screen".

### (b) What this skill adds to The Weighing

**DD-1 · The Budget, written as a contract (NEW; DESIGN-STATE).**
07 §2 demands exactly: **1 concept** (IMP-1); **1 lead style** S-34 technical/data-sheet (recipe R2 "Instrument" warmed by tolerance yellow); **1 supporting influence** B-23 editorial long-read for reading pages (scenes borrow S-37 serif title cards as a register, not a second lead); **1 signature move**: the needle (cover, `the-gradient`, a 40px static dial glyph that "places" a case wherever a chapter places one, the kit); **1 type system** (Literata + Bricolage, scale in IMP-3); **1 colour system** (neutral ladder + one accent, Night and Paper); **1 motion language** (durations 120/200/320, cover 560; ease-out, ease-in-out, drawer; one spring); **restraint**: at most 3 simultaneous feature effects per screen; **novelty**: at most one unfamiliar interaction per page (the dial; the pinned stage in `the-gradient` is a story move, not a new control); **intensity map** (DD-2). *Cost:* none.

**DD-2 · The intensity map for the whole book (NEW; table).**
Rule: at least 30% Quiet, never two Loud in a row.

| Surface | Intensity | Why |
|---|---|---|
| Cover | Loud | the one thesis moment |
| Start here (2 chapters) | Medium | orientation |
| Interlude (x6, one screen each) | Loud (one screen) | silence-as-statement, followed by a chapter |
| Movement I chapters (8) | Medium opening, then Quiet | `the-gradient` is the one Loud chapter |
| Movement II (9) | Quiet | the instrument is you: reflective |
| Movement III (12) | Medium (panel-chapters, receipts) | most set pieces |
| Movement IV (14) | Quiet, with gravity chapters Quietest | the tests that work |
| Movement V (5) | Quiet | the mirror |
| Movement VI (11) | Medium close, then Quiet | calibrated, relief |
| Kit, sheets | Medium | objects |
| Gate, crisis | Quietest | no effects |
| A to Z, Sources, search | Quiet | utility |

Counts: well over 30% Quiet; no two Loud adjacent (interlude, then chapter). *Cost:* none; it becomes a build guard.

**DD-3 · Scored selection with written rejections (NEW; table).**
Scores 0-2 on Meaning, Reader, Feasibility, Distinctiveness, Cohesion (07 §3). Drop any 0 on Meaning or Reader.

| Candidate | M | R | F | D | C | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Tag objects for the nine tools | 2 | 2 | 2 | 2 | 2 | 10 | keep |
| Camera-test comparison slider | 2 | 2 | 2 | 2 | 2 | 10 | keep |
| Dial cover, drag-it | 2 | 2 | 1 | 2 | 2 | 9 | keep (signature) |
| Panel-chapters for "twice" | 2 | 2 | 1 | 2 | 2 | 9 | keep (3 chapters) |
| Printing receipts | 2 | 2 | 2 | 1 | 2 | 9 | keep |
| Pinned dial in `the-gradient` | 2 | 1 | 1 | 2 | 2 | 8 | keep desktop; static on phone |
| Title "rewrite" kinetic (strike and retype) | 2 | 1 | 2 | 2 | 1 | 8 | keep for one chapter only (`the-retrospective-rewrite`) |
| Speech narration of scenes (`speechSynthesis`) | 1 | 2 | 2 | 1 | 1 | 7 | maybe, tap only, zero assets |
| Seismograph strip chart reading rail | 1 | 1 | 1 | 2 | 1 | 6 | challenger, not built |
| WebGL grain on the cover | 0 | 1 | 1 | 1 | 1 | 4 | reject: no meaning (F4/F1 risk) |
| Particle or glass backgrounds | 0 | 0 | 1 | 0 | 0 | 1 | reject: F1, F10 |
| Pair-of-scales / Lady Justice art | 0 | 1 | 2 | 0 | 0 | 3 | reject: cliché (F10); the instrument is a dial, not scales |
| Movement ring as circular "sacred geometry" | 0 | 1 | 1 | 1 | 0 | 3 | reject in favour of a linear strip (F10) |
| Cursor and pointer effects | 0 | 0 | 1 | 0 | 0 | 1 | reject: phone-first |

*Cost:* none; it is the record that prevents effect soup.

**DD-4 · The arc and the pacing (NEW; whole book).**
Open (cover thesis) then build (I-III) then turn (IV: the tests that work) then resolve (V: the mirror) then leave (VI and the kit). Alternate **statement screens** (interludes, `the-gradient`) with **reading screens** (everything else). The signature move appears at the opening and at **one** peak (`the-gradient`), not every chapter. The ending is planned: Movement VI closes on the kit, the sheets and "The limits of this instrument", with a Quiet register. *Cost:* none.

**DD-5 · Layer-cake specs with safe zones (NEW; cover and chapter, phone and desktop).**
07 §5 order: purpose, focal point, text zone, figure zone, utility, motion, texture. **Cover at 390x844:** header 56px (wordmark, Leave) inside `env(safe-area-inset-top)`; dial zone y 72-440 (336px square, never under text); text zone y 456-720 (title 3.5-6rem, tolerance band, actions); Find help at y 752; texture last (cover grain only). **Chapter at 390:** header 56px, strip 24px, numeral and title, short-answer panel; dock 64px plus `env(safe-area-inset-bottom)` with `scroll-padding-bottom: 104px` so focus never lands under it (the audit's WCAG 2.4.11 fault). **Desktop 1440:** 12 columns; rail 2, text 7 (62ch), tag column 3. Figures always have their own region; a figure behind text needs a scrim and a screenshot read. *Cost:* none.

**DD-6 · Banned mechanics applied to the new build (REFINE; engineering spec).**
From the skill's "Mechanics that are banned": the dial canvas is sized in pixels from one stable box, never CSS percent and never `innerHeight` alone; no image inside a scaled or `will-change` parent; no `will-change` on many small elements (not per notch, not per word); ignore height-only resize events under 120px (a phone toolbar fires them while scrolling); **no text positioned by script along the scroll** (the `the-gradient` captions are page flow beside a CSS `position: sticky` stage); damped values never replay backward (sequence values hold); every gated or locked page (the safety gate) is covered by `--click` in the checks. *Cost:* none.

**DD-7 · Gates, regressions and the phone card (NEW; process).**
Law 1: `node scripts/design-gates.mjs` PASS on the exact build, on cover, `the-gradient`, one gravity chapter, the gate, the kit and the crisis page, across phone-Night, phone-Paper, phone-reduced-motion, desktop-Night and desktop-Paper (30 runs). A `window.__film()` hook for the pinned scene. Law 2: every reported fault becomes a failing row in `REGRESSIONS.md` before a fix. Law 3: after the build, a **phone card of four yes/no questions**: (1) does the needle follow your finger without jumping, (2) does Leave work on the first tap, (3) is Paper readable in bright light, (4) does the page stay readable at 200% zoom. Contact sheets are *read*, three frames described per sheet. *Cost:* test time.

**DD-8 · Reduced motion as a designed version, with a stated rule (NEW; table).**
The skill's rule: scroll-linked motion may stay; only self-running motion stops. For this book the rule is tightened for text and large movement: the reading rail and strip fill (no text moves) may stay scroll-linked; the needle nudge, plate developing, receipts, kinetic title, interlude settle and any loop **stop** and show the finished state; panel-chapters **stack** (no uncover); the pinned scene becomes seven static captions; view transitions cross-fade for 150ms. Each has a screenshot in the gate. *Cost:* 1 KB; core a11y.

**DD-9 · The reader-state matrix (NEW; table driving defaults).**
Eight states from the catalogue, each with a design response driven only by system preferences and visible controls (nothing stored): **overwhelmed** = gravity register, Reading settings one tap; **in danger** = crisis page, Leave, Find help, Discreet view, no effects; **skimming on a bus** = short-answer panel and chips, large type option; **night in bed** = Night, leading 1.68, no brightness jumps; **sceptic** = table equivalents and Sources; **returning** = Contents sheet with the tool strip; **sharing** = Tag print and copy with a neutral share preview; **grieving or new** = Quiet register. *Cost:* none.

**DD-10 · Anti-cliché and substitution tests as gates (NEW; review checklist).**
07 §8 applied to this subject: reject yellow-on-black self-help (the current B), scales-of-justice or brain clipart, sacred-geometry rings (use the linear strip), glass cards, particles, kinetic type for body copy, scroll-jacked slideshows, emoji as icons. Run the substitution test (swap another site's name: does anything feel wrong?), the squint test (one focal area on the cover), the greyscale test (RUI-1) and the remove-one test on the cover, one chapter and the kit. *Cost:* none.

**DD-11 · Discreet view as a designed look: recipe R4 "Quiet crisis-safe" (NEW; `data-discreet`).**
Neutral tab title "Notes" and a plain 32px grey favicon; accent removed (ink on ground only); the plate and dial colour removed (the dial becomes a monochrome line drawing); one system-ui 17px/1.6 stack with no custom font files; neutral share preview; reachable in one tap from the Leave and Find help sheet and the Reading settings; carried across pages by a URL parameter (`?d=1`) on internal links with **no storage** (the URL appears in history, so say so once in plain words); Leave stays in the same place. *Cost:* about 1 KB plus a favicon; a11y: contrast stays AA.

### (c) What this skill warns against for this book
1. **Effect soup and fatigue.** The cover has the dial, the plate and a title entrance: three feature effects, the maximum; chapters get at most one.
2. **Collision.** The dial must never sit under text; Leave must never sit under a sticky bar; the pinned stage must never place captions over the figure.
3. **Wrong register.** Playful where grave: no flourish near gravity chapters, no joke next to safety content.
4. **Only works on the dev machine.** Pinned scenes and view transitions are brittle on iOS Safari; each needs a real-device check and a plain fallback.

### (d) Top 3 proposals, ranked
1. **DD-2** the intensity map as a build guard (spectacle needs rest).
2. **DD-1** the Budget contract with the needle as the single signature move.
3. **DD-11** Discreet view as a designed look.

---

## Convergence

### Ideas proposed independently by three or more skills (the strongest)

| # | Idea | Skills (proposal IDs) | Count |
|---|---|---|---|
| C1 | **The dial as the book's one signature object**, with slider semantics, a text table equivalent, a static reduced-motion version | impeccable IMP-2, frontend-design FD-4, taste-skill TS-1/TS-8, apple-design APL-1, emil EMI-5, cognitive COG-6, refactoring-ui RUI-9, ux-heuristics UXH-2/UXH-3, design-director DD-1/DD-6 | 9 of 9 |
| C2 | **Tool Tags as one physical object** (hole, perforation, glyph, When, Ask yourself, Copy) | IMP-1/IMP-10, FD-3/FD-5/FD-9, COG-3/COG-9, RUI-3, EMI-3, UXH-5, DD-1/DD-3 | 7 |
| C3 | **Leave and Find help as solid, never-animated, never-confirmed controls**; the dock designed around the costly slips | IMP-9, APL-2/APL-3, EMI-1/EMI-5, RUI-7, UXH-3/UXH-4, DD-5 | 7 |
| C4 | **Night and Paper from one token set**, default from the phone, per-view override with no storage | IMP-4, FD-1, TS-9, APL-3/APL-8, RUI-1/RUI-8, DD-9 | 6 |
| C5 | **A quiet/gravity register** for the content-note chapters and the crisis page | IMP-9, FD-5, TS-3, COG-8, EMI-8, DD-2/DD-9 | 6 |
| C6 | **Movement strip plus "Movement 4 of 6 · chapter 12 of 14" as text**, orientation not progress | IMP-5, FD-10, APL-10, COG-7, EMI-4, UXH-1, DD-10 | 7 |
| C7 | **Two variable fonts (Literata + Bricolage Grotesque), no italic file, size-adjusted fallbacks** | IMP-3, FD-2, APL-4, RUI-3, TS-6, DD-1 | 6 |
| C8 | **Cross-document view transitions** with symmetric forward/back and instant exit for Leave and the crisis page | IMP-7/IMP-8, APL-5, EMI-1/EMI-8, UXH-3 | 4 |
| C9 | **Draw the book's existing devices** (two receipts, camera-test slider, "twice" panels, unit charts, diagrams) | TS-4/TS-7, EMI-4, COG-4/COG-5, RUI-10, DD-3 | 5 |
| C10 | **Reader settings (text size, spacing, theme, motion) carried by URL, no storage** | IMP-11, APL-4, RUI-8, UXH-10, DD-9 | 5 |
| C11 | **A designed reduced-motion (and reduced-transparency, more-contrast) version per effect** | IMP-8, TS-1/TS-3, APL-8, EMI-6, DD-8, FD-6 | 6 |
| C12 | **One restraint ledger**: one signature move, at most one dealt moment per chapter, an intensity map, the rest quiet | FD-6, TS-1/TS-5, EMI-1, DD-1/DD-2, IMP-7 | 5 |
| C13 | **Retrieval and quiz reveal designed**: batches of four, delayed "From earlier", instant answer fade | COG-1, EMI-6, IMP-6 | 3 |
| C14 | **Interludes between movements** as one-screen statement pages using existing blurbs | TS-3, DD-4, COG-1, IMP-9 | 4 |
| C15 | **Sentence-case labels; no tracked caps, eyebrows, section numbers or arrows** | FD-8/FD-10, IMP-12, RUI-3 | 3 |
| C16 | **Scenes as a typographic register change** (serif title card, first-line indent, tint, letterbox rule, real-text label) | FD-7, COG-4, DD-1, TS-4 | 4 |
| C17 | **A dark-pattern and gamification firewall** (no streaks, no pre-ticked gate, no urgency, no completion celebration) | UXH-9, IMP-6, APL-9, COG (warning 1-2), DD-9 | 5 |
| C18 | **Discreet view as a designed look**, carried by URL not storage | DD-11, APL-9, FD-8 | 3 |
| C19 | **A measured weight budget and gate** | TS-6, IMP-7, DD-7 | 3 |
| C20 | **Press/copy feedback as one physical language** (tag tear, scale .97, blur swap) | IMP-6, EMI-3, APL-6 | 3 |

### Conflicts between skills, with a recommended resolution

1. **Scroll-linked motion.** taste ("Scrolling moves nothing but the dealt moment") and design-director (scroll-linked may stay under reduced motion) versus the owner's bold scroll-driven scenes and apple-design's vestibular caution. *Resolve:* scroll-linked motion exists only in named dealt sections (`the-gradient`, three panel-chapters, receipts) and in non-text-moving rails; under reduced motion panel-chapters stack, the pinned scene becomes static captions, rails may stay.
2. **Entrance length.** taste's hero entrance is about 1.1s; emil says UI under 300ms; design-director budgets 560ms. *Resolve:* the cover entrance is at most 560ms, once, and never delays the dial, Leave or first paint; everything else 120-320ms.
3. **Bounce.** apple-design allows damping 0.8 after a flick; cognitive-design and ux-heuristics warn against anything cute near the "abusive" end. *Resolve:* damping 1.0 always; rubber-band (resistance, no bounce) at both ends.
4. **Persisting the theme.** refactoring-ui recommends `localStorage`; the book stores nothing. *Resolve:* system setting by default; a per-view URL parameter for the override; one sentence in the Reading settings sheet says it resets.
5. **Progress and completion.** cognitive-design Tier 3 ("accomplishment visible"), impeccable delight ("effort worth acknowledging") and apple's "achievement" versus the owner's rule of no gamification or progress UI in The Weighing. *Resolve:* the strip and "chapter 12 of 14" orient only; no completion celebration, streak, score or "movement complete"; the gate seal is a functional result, not a reward.
6. **Numbering.** The earlier ledger liked data-sheet section numbers and rulers; frontend-design and impeccable ban section numbers unless sequence carries information. *Resolve:* number only true sequences (dial 1-7, "chapter 12 of 14"); the ruler lives in the desktop rail, never as numbered sections.
7. **Tracked all-caps labels.** CLAUDE.md's old MOVEMENT labels versus frontend-design/impeccable bans. *Resolve:* the owner reopened the look: movement is the strip plus a sentence-case line.
8. **Glass and blur.** apple-design wants translucent chrome; impeccable and frontend-design ban decorative glass; blur costs on Safari. *Resolve:* blur only on the dock and header (a functional layer, 16px cap), solid under `prefers-reduced-transparency`, Leave on a solid chip.
9. **Near-black plus one bright accent.** frontend-design lists it as a generated-design cluster; the owner asked for dark. *Resolve:* keep Night, but use the accent as flat physical regions (tag body, ramp, tolerance band), never glow or thin underlines, and let Paper be a first-class theme.
10. **Moving ring versus linear strip.** The coverage ledger proposed a movement ring; design-director's F10 flags rings as sacred-geometry cliché. *Resolve:* linear six-segment strip as primary; no ring.
11. **Captions.** taste bans captions under visuals; cognitive-design wants labels adjacent and text equivalents. *Resolve:* labels inside the figure, equivalents in a "Show as a table" disclosure, nothing below.
12. **System font.** apple-design defaults to the system font; every other skill wants a chosen face. *Resolve:* Literata + Bricolage, size-adjusted system fallbacks, variable optical sizing for apple's reason.
13. **Monospace and tabular numerals.** refactoring-ui and cognitive-design want tabular figures; impeccable and frontend-design call mono a costume. *Resolve:* `tabular-nums` inside Literata; no monospace family.
14. **Hover.** taste lifts cards 2px on hover; emil guards touch hover; the audience is phone-first. *Resolve:* hover changes colour only inside `(hover: hover) and (pointer: fine)`.
15. **One primary action per page.** ux-heuristics versus a cover that must carry Start here, Search, Leave and Find help. *Resolve:* Start here is the single filled primary; Search is secondary; Leave and Find help are a separate escape class that is never hidden.
16. **Photographs.** taste insists on real photographs. *Resolve:* none: the book has composite fiction and no real people; the painted plate is the one image, shown as a developing plate on the cover or About page.

---
