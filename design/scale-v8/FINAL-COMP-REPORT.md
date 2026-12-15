# The Weighing: merged final comp (2026-11-30)

File: `design/scale-v8/comp-final.html`. Open it over HTTP from `design/scale-v8/`. `?theme=paper` or `?theme=night` forces a theme; otherwise the page follows the system.

It is built from `comp-final.src.html` plus `scale-engraved.svg.txt` by `build-final.py`. Edit the source, then run the build. The cover layers come from `cut-cover.py` and the engraved balance from `draw-scale.py`. Nothing was committed or deployed, and no agents were spawned. Nothing in `library/scale`, `build_scale_v2.py`, `design/scale-v7` or the book text was touched. `library/scale/cover.webp` was only copied. Note: `git status` shows 41 files under `library/scale` modified at 10:26 today. That was before this session started, and those changes are not from this work.

## What was built
Direction B is the spine: claims set against evidence, and the meaning stamped out. It keeps Ultra and Crimson Pro, the real 1466 paper, the vermilion double margin rule, the Fraktur gilt M in the de Bruyn ornament, the ledger, and the ink-bite letterpress filter.

The phone layout was designed and judged at 390x844 first.

1. **Cover: a tissue-guard tipped-in plate.**
   - **Plate.** The book's own painting is cut into seven layers by `cut-cover.py` with feathered alpha:
     - the base, with the baked title and the signature cropped out;
     - masks left;
     - masks right;
     - the candle glow, as a screen layer;
     - the scale core;
     - the heart pan;
     - the evidence pan.

     It is tipped onto the ledger page with a paste strip. On phone it is shown at about 1:1 (720 px source, 358 css px at 2x). On desktop it is a framed plate about 650 px tall, not stretched, with grain and a plate-mark vignette over it.
   - **Tissue.** A translucent glassine sheet (backdrop blur, fibre texture) carries the real `h1` in Ultra with a vermilion double rule. It is visible at 0 ms, and every image is eager and preloaded.
   - **Lifting.** Drag up on the tissue, or tap "Lift the tissue" (a real button with `aria-pressed`, keyboard operable). It folds back on its top hinge in 3D. The physics are a spring with velocity handoff, projection on release and rubber-band at the ends. Past 90 degrees you see the back of the glassine with the title mirrored through it. As it lifts, the layers settle by a few pixels: masks outward, pans down, slight scale. They also drift with scroll at different depths. A shadow under the lifting sheet grows and shrinks.
   - **Hint.** It breathes once at 0.9 s so the hand knows it lifts.
   - **Reduced motion.** The tissue is lifted halfway and static.
   - **1440.** Begin, Contents and Lift sit directly under the lede in the left column; the plate is on the right.
2. **Opener: a mirror-type impression.** One timeline, labelled set, ink, press, lift:
   - the title appears as reversed metal type: per-letter lead sorts in a steel composing stick, `scaleX(-1)`;
   - an ink roller crosses it and blackens the faces (a clip wipe);
   - an iron platen drops (power4.in) and squashes slightly;
   - under the opaque platen the stick is swapped for the printed title, so there is no double exposure;
   - the platen lifts away, and an ink-spread layer (dilate filter) fades off the letters.

   It plays once per opener. Reduced motion shows the printed state.
3. **Gradient scene.** The scene is pinned and snaps one entry at a time.
   - **The balance.** A new wood-engraved equal-arm balance in white-line technique: solid ink masses with burin lines cut into them, wider in the light and finer in the shade. It has a fluted column, a fork holding a knife-edge fulcrum, a tapered beam, deep dish pans with curved engraving, chains drawn as links, and an index arc with seven notches. The current notch is inked vermilion.
   - **The pans.** The left pan holds the cover's burning heart (what it felt like). The right pan holds the cover's letters, phone, photo and magnifier (the evidence). Both are luminance-keyed so they sit on paper.
   - **Stepped motion.** Each step moves the beam on a damped spring; the hangers stay plumb and swing with angular velocity. An evidence slip drops into the right pan with a dropped-weight settle. A folio drum ("Entry 4 of 7") turns one numeral.
   - **Position name.** It is set like type. The old sorts lift out first; then the new letters drop in one by one. The two never overlap.
   - **Ledger.** Two columns on phone too, Claim and Evidence, with a vermilion double rule as the spine. A row is inked by a vermilion clip-path wipe left to right as it is reached, with a vermilion rule that draws under it. Future rows are ghost names over a blind dashed rule. Passed rows show the evidence in one line. The current row shows the full example and verdict.
   - **Reduced motion.** A static ledger with a small balance per row, set to that row's position.
4. **Lens: the frisket.** It has its own composition:
   - **The bed and heading.** A full-bleed iron press bed (both themes) with an inner rule and "Read the line" set huge in paper-coloured Ultra. The bed is beside the sheet at 1440 and above it on phone.
   - **The frisket.** The polite line is printed in ink on a manila frisket cut to a cracked-mask outline drawn after the cover's front mask. It has a chipped brow, eye holes, ink cracks, and the cover's painted mask faintly in the paper.
   - **Revealing the meaning.** Drag the mask sideways (touch-action pan-y, so vertical scrolling still works) or drag the lug on the vermilion track below it. The mask swings on its hinge edge in 3D, tilting toward travel with A's physics: spring with velocity, flick projection, rubber-band at the ends. Beneath it, the meaning is printed in vermilion Ultra with the pitted ink-bite filter. The ink density comes up with the lift, and the mask clears completely at 100.
   - **Accessibility and rest states.** The lug is `role="slider"` (arrows, Page Up/Down, Home, End, value text). Both texts are in DOM reading order: what was said, then what it says. "Show both" lays the mask flat with the meaning below it. Nothing hangs outside the sheet: the 100 state is clean, and nothing is garbled at 0, 100 or Show both.
   - **Reduced motion.** It opens in Show both.
5. **Kit: an index card.**
   - **The card.** It keeps the punched eyelet and drops the pushpin. A typed label strip (system Courier) carries the book's own heading, "Something just happened and you're sizing it". The red header rule now sits clear above DIAL.
   - **Pressed state.** Visible in a still: the card drops 4 px and scales to .975, the shadow collapses to a tight inset deboss, a multiply layer darkens the ink, and DIAL thickens.
   - **Opening.** It opens through a View Transition. The card's group morphs (lifting off the page, losing its rotation and growing), and the old snapshot is suppressed, so text is never double-exposed. The card on the page is hidden while the plate is open.
   - **The open plate.** The seven positions are in two columns with a 40 px gap. The tab clears the Close button.
6. **Interlude: Movement V, The mirror.**
   - **The plate.** A different plate from the rest of the page: de Bruyn's mirror frame (light on Paper, gilt on Night), with its glass cut out by script. Through the glass you see the cover's cracked masks, mirrored, behind a glass glint.
   - **Composition.** A giant vermilion V bleeds off the edge behind the plate, with the title and blurb set below on phone and beside the plate at 1440.
   - **Motion.** A proof sheet lifts off the plate as it arrives (a print-shop "lift", scrubbed). There is no magic square anywhere.
7. **Contents.**
   - **The dial.** A tally dial (59 ticks, grouped by movement, with Roman labels) sits sticky above the ledger index. Its hand swings to the movement row in the middle of the screen as you scroll, and on hover or focus. That row and its arc ink vermilion.
   - **Tallies.** Hand-drawn tallies count each movement's chapters.
8. **Rail.** It is fixed and never animated: Theme, Contents, Tools, Find help, Leave.
   - **Leave** is solid vermilion and clears the page with `location.replace`.
   - **Theme.** The switch lives in the rail, so it never scrolls away. It is a View Transition circular reveal from the tap point, instant under reduced motion. It also updates `theme-color`.
   - **Desktop.** A floating bar.

Words: book text only. The cover tagline and lede, the gradient chapter's opening and seven examples, the slip pair from `slips.json`, the DIAL entry and section heading from `07-tools.md`, the glossary line, and the Movement names and blurbs from `plan.json` are all used verbatim. Interface labels are new: "Lift the tissue", "Lower the tissue", "Drag the mask, or use the arrow keys.", "Show both", "Show the mask", "Claim", "Evidence", "Entry n of 7", "Open the card" and "Close".

## Jury defects and how each was handled
| Defect (GATE3) | Status |
|---|---|
| Hero is a borrowed workshop crop, not the subject | **Fixed.** The cover is the book's own painting of a scale weighing a heart against evidence, cut into depth layers. |
| Cover blank at 400 ms (B, A, C) | **Fixed.** Tissue, title and plate are painted at 0 ms (`final-*-first-0ms.png`). No entrance hides anything. |
| Instrument is a thin diagram; boat pans; smiley pivot | **Fixed.** A heavy white-line wood engraving with deep dish pans, a knife-edge fulcrum in a fork, and a pointer up to an index arc. Nothing hangs below the pivot. |
| Ledger loses its two columns at 390 | **Fixed.** Claim and Evidence columns with a vermilion spine at 390 (`grad-1/4/7`). |
| Rows switch ghost to ink | **Fixed.** A clip-path wipe plus a vermilion rule that draws as each row is reached. |
| Scene name crossfade double-exposes | **Fixed.** Old sorts lift out, then new ones drop in (`grad-mid150` shows only the outgoing letters). |
| Fitted scene name margin imbalance at 390 | **Fixed.** The name is measured with canvas metrics and fitted to the column, left-aligned on the text edge. |
| Interlude borrows Melencolia's magic square | **Fixed.** A de Bruyn mirror frame with the cover's masks, and its own composition. |
| Cover buttons orphaned at 1440 | **Fixed.** They sit under the lede in the left column. |
| Stamp reads as a peg; hides text; hangs outside the frame | **Replaced** by the frisket. The lug rides a track under the sheet, so it never covers text, and the mask clears inside the sheet. |
| Print pale at 50% | **Changed.** Ink density now tracks the lift and is full from about 40%. |
| Pushpin plus eyelet; label in Ultra | **Fixed.** Eyelet only, with a typed label strip. |
| DIAL struck by the header rule; "inconsiderateabusive" | **Fixed.** The rule moved and the columns have a 40 px gap (`tool-open`). |
| Tool and tool-pressed indistinguishable | **Fixed.** Depression, shadow collapse and ink darkening (`tool` vs `tool-pressed`). |
| Tool morph crossfade | **Fixed.** A group morph with the old snapshot suppressed. A slight scaled-content mismatch shows mid-morph instead of ghosting (`tool-morph150`). |
| Furry bite on small Ultra | **Fixed.** The impression filter is used only on display sizes (title, opener, section heads). Ledger names, buttons and the open card are unfiltered. |
| Heading + paragraph + box skeleton in lens and interlude | **Fixed.** A press bed with a mask object, and a numeral, plate and title collage. |
| Hard offset block shadows (B's 6px 6px 0) | **Removed** (impeccable craft floor). Soft, offset elevation only. |
| Paper furniture (column heads, folios) | **Partly done.** Claim and Evidence heads and the folio drum were added; a debossed blind rule is used in ghost rows. There is no running folio on every section. |
| Theme switch scrolls away; no circular reveal (Gate 2) | **Fixed.** In the rail, with a circular reveal. |
| Night interlude reads as a negative (A) | **Not applicable.** Night uses the gilt frame and the positive painting. |

## What each skill changed (one concrete thing each)
- **frontend-design.** The title became an active object: it is printed on the tissue guard you lift, not set beside the art. It also stopped me adding a running-head eyebrow on the cover. I removed the "A free book" running head after the first round.
- **emil-design-eng.** Clip-path as the animation tool, used for the ledger row inking and the roller's ink wipe. It also gave the card a press that is fast in (90 ms) with a slower ease back out.
- **apple-design.** One `Spring` and `dragger` pair drives both the tissue and the frisket. It provides:
  - a grab offset;
  - velocity from the last 90 ms;
  - Apple's exponential projection (`v*.998/(1-.998)`) to choose the resting end;
  - a velocity handoff into the spring;
  - rubber-band past both ends;
  - a hysteresis axis-lock on the frisket, so vertical page scroll still works over it.
- **gsap-scrolltrigger.** The pinned scene, `snap: 'labels'` with `inertia: false`, and the label read from the timeline's `onUpdate`. The opener uses a `once` trigger, and the cover layers are parallaxed with `scrub: true` per depth.
- **gsap-core.** `gsap.matchMedia()` branches motion, still and wide. The still branch builds the static ledger with a balance per row, and the reduced-motion lens opens in Show both. `immediateRender: false` fixed the roller showing in the "before" state.
- **gsap-timeline.** The opener is one timeline with labels set, ink, press and lift and position offsets (`'>+.15'`, `'lift+=.05'`). The swap from stick to print is placed exactly at platen contact.
- **impeccable** (craft-floor and overdrive):
  - The craft floor's ban on zero-blur block shadows removed B's hard offset shadows everywhere.
  - Its dark-glow hook flagged the card's pressed shadow, and I removed the zero-offset layer that triggered it.
  - Overdrive pushed the View Transition work: the circular theme reveal from the tap point and the card morph with suppressed old snapshots.

## Shot list (`design/scale-v8/shots/`)
For each theme (`paper`, `night`) at 390x844 @2x and 1440x900, the files are named `final-{theme}-{390|1440}-{shot}.png`:
- **Cover:** `first-0ms`, `first-600ms`, `tissue-mid`, `tissue-lifted`.
- **Opener:** `opener-before` (the stick), `opener-after` (printed).
- **Gradient scene:** `grad-1`, `grad-4`, `grad-7` (reached by real wheel scrolling), `grad-mid150` (150 ms into a step).
- **Lens:** `lens-0`, `lens-50`, `lens-100`, `lens-both`.
- **Kit:** `tool`, `tool-pressed`, `tool-open`.
- **Other sections:** `interlude`, `contents`, `rail` (rail over body text).

Also:
- `final-{theme}-{w}-tool-morph150.png` and `final-{theme}-{w}-lens-drag.png`, from real clicks and real pointer drags;
- reduced motion: `final-paper-390-reduced-{first,scene,opener}.png`;
- contact boards: `_board-final-phone-paper.jpg` and `_board-final-phone-night.jpg`.

There were three fix rounds. I read every shot set at board scale and the key frames at full size.
- **Round 1:**
  - the tissue was too opaque on Paper;
  - the stick was invisible in the before state;
  - the scale shrank as the ledger grew (now a fixed row);
  - the Claim/Evidence head was not a grid;
  - "inconsiderate" ran into the evidence column;
  - the frisket was dark bronze with illegible text, and the meaning showed around it at rest;
  - the card rule touched DIAL;
  - horizontal overflow came from the parked roller.
- **Round 2:**
  - the mirrored stick wrapped mid-word;
  - the frisket's lift direction barely revealed anything at 50%;
  - the grip sat on the said text;
  - "Read the line" was lost against the paper sheet;
  - the 1440 V sat under the interlude text.
- **Round 3:**
  - a sliver of the mask covered the meaning's first letters at 100;
  - dashed blind rules showed through inked rows;
  - a gap above the scene name;
  - the Night tissue was murky;
  - the open card left its twin on the page during the morph.

All of these were fixed.

Automated checks on the final build, all passing:
- no console errors or page errors in any run (both themes, both sizes, plus interaction runs: lift button, theme click, card open by click, real drag, keyboard Home);
- no horizontal overflow at 360, 390, 430 or 1440;
- zero requests to any non-local host;
- in the reduced-motion run, every heading, paragraph, list item and blockquote is visible.

After a full scroll, the only element at opacity 0 is the meaning under the frisket at rest, which is intended. It stays in the accessibility tree and appears with the lift or Show both.

## Weight (every byte loaded after a full scroll, uncompressed)
- One theme: about 775 KB on Paper and 790 KB on Night.
- With one theme switch: 917 KB, since the other theme's frame, ornament and paper tile are then fetched.
- Biggest files: page 79 KB (the inline SVG balance is 12 KB of it), GSAP plus ScrollTrigger 114 KB, fonts 138 KB, plate layers 205 KB, mirror frame 81 to 91 KB, de Bruyn ornament 43 KB, evidence cut-out 40 KB.
- This is under the 1.2 MB ceiling.

## Weaknesses I still see
- **Night tissue.** On Night the closed tissue reads as a warm grey veil over the painting. It is legible, but less luminous than the lifted plate. Paper is better.
- **Phone cover.** About 120 px of empty paper sits below the buttons.
- **Soft cut-outs.** The heart cut-out keeps a square-ish orange halo from its flames, and both pan cut-outs are soft next to the crisp engraving. They read as hand-tinted plates, not as engraving.
- **Ledger.** Passed rows truncate the evidence with an ellipsis on phone. The full text is in the DOM and appears in the current row and in the reduced-motion version, but a juror may call it hidden words.
- **Mid-drag fragments.** At mid-drag the meaning shows in fragments around the swinging mask. That is a moving state, not a rest state, but `lens-50` captures it.
- **Frisket silhouette.** The outline is drawn after the cover's mask, not traced from its pixels. The front mask overlaps others in the painting, so a clean trace was not possible.
- **The 1440 gradient scene.** The scale leaves open ground on the left.
- **Contents on phone.** The dial is sticky, so it covers rows as they scroll under it.
- **Interlude plate.** The mirror frame is detailed at phone size but small in proportion to the V.
- **Testing limits.** Chromium only: no Safari or real-device check. 3D `rotateX`/`rotateY` with `backface-visibility`, `backdrop-filter` and View Transitions need checking on iOS. Motion was judged from frames, not video.

## Round 3 fixes (2026-12-01)

Scope: every item in `GATE3-JURY-R2.md`, in its order, plus two owner requests that arrived mid-round (the brand figure in the Lens, and the 4K clean cover as the plate source). Source: `comp-final.src.html`, rebuilt with `build-final.py`. New or changed helper scripts:
- `cut-cover.py` now cuts from `assets/brand/cover-clean-2000.webp`, supersampled to 720 px. That is the book's own cover regenerated without the baked title and signature, and it registers to the published cover at 0,0.
- `gravure.py` makes the two-ink gravure pan cut-outs and the glassine fibre texture.
- `brand-cut.py` makes the Lens figure, the mask layers and the colophon mark.

`library/scale`, `build_scale_v2.py`, `design/scale-v7` and the book text were not touched. Nothing was committed or deployed, and no agents were spawned. No scores are claimed here.

### Fault reproduction, before and after
`proof-before-*.png` and `proof-after-*.png` in `shots/` come from the same Playwright script. It was run first on the round-2 build and then on this build. The script uses real mouse drags at 390x844, a reduced-motion run, and a 1440 interlude run.

| Fault | Before (round 2 build) | After |
|---|---|---|
| (a) Selection while dragging | Frisket drag selected 30 characters, shown as a blue "Your manager:" highlight (`proof-before-a-mask-drag`). The tissue selection reproduced only in the jury's frame `x-tiss60`. My mouse path selected nothing on the old tissue. | 0 characters in every drag frame: tissue, mask, back-drag and card press, both themes, 390 and 1440 (16 checks in the shot run). How: `html.dragging` sets `user-select:none` everywhere while a drag is live. A stray selection is cleared on grab. Mouse `pointerdown` default is prevented on gesture surfaces. `-webkit-touch-callout:none` is set on all gesture surfaces. Reading text stays selectable at rest. |
| (b) Contents dial hand | At the top of Contents the hand was drawn outside the dial, over row IV (`proof-before-b-contents-0`, `handInsideDial:false`). | Hand inside the dial at all 6 tested offsets. Row and dial section always share one index (`proof-after-b-contents-0/3`). Cause: a `will-change` transform layer on an SVG child of a sticky box. Fix: the hand is drawn by its own `transform` attribute about the dial centre, tweened through a proxy. On phone the current row is the first row clear of the sticky dial. The tinted row box is replaced by an inked vermilion double rule drawn left to right. |
| (c) Reduced-motion ledger | The mini balance overlapped name and text in all 7 rows. Rows 2 to 7 had an inline `clip-path: inset(0 100% 0 0)`, so they printed empty (`proof-before-c-reduced-ledger`). | `clip:none` on all rows. No mini balance overlaps text or name. The still ledger has its own grid: balance under the claim, words in the evidence column, no absolute positioning (`final-*-390-reduced-scene*.png`). No text is hidden in reduced motion in either theme. |
| (d) Two-way mask | At 100 a 0.17-opacity sliver stayed. A flick back on the sheet did nothing: the value stayed 100. | At 100 opacity is 0, so there is no sliver. Dragging anywhere on the plate works both ways: a flick back returns it to 0 (`proof-after-d-mask-open`, `-mask-back`; `final-*-lens-back-rest`). The lug still works, as do the keyboard range and Show both. |
| (e) Interlude V at 1440 | The plate hid the V's point, so only the two arm tops showed as salmon rectangles. They read as bleeding into the kit screen (`proof-before-e-interlude-1440`, `proof-before-e-kit-1440`). | The whole letterform is visible. The point stands clear left of the plate, which covers only the foot of the right arm (`final-*-1440-interlude`). The V is set at 29rem inside the section. At 390 the plate is smaller and lower, so the point shows there too. The interlude sits above the fixed margin rule. |

### Jury list, item by item
**1. Functional faults:** all five **Fixed**, as in the table above.

**2. Cover: Fixed / Partly**
- **Glassine. Fixed.** The tissue is a see-through glassine with no `backdrop-filter`. It has a generated fibre texture (`glassine.webp`), a sheen band and a paste crease under the hinge. The candle layer is screen-blended above the sheet, so the light reads through it. Shots: `final-*-390-first-0ms`.
- **Title. Fixed.** The title is now printed on the page in Ultra, fitted to the full column with canvas metrics. It overprints the plate's top edge, half on paper and half on tissue, with a paper-colour knockout. At 1440 it is fitted at up to 224 px and runs across onto the plate.
- **Plate size. Fixed.** On phone the plate is larger and bleeds to the right edge.
- **Buttons. Fixed.** "Lift the tissue" is now a pull tab at the tissue's free edge, and the CTA row is one line.
- **Corner lift. Fixed.** A self-running lift starts at 380 ms and peaks around 800 ms: the free corner rises off the plate (13 deg rotateX with a twist) and settles, once. It does not run under reduced motion (`final-*-first-600ms`, compared with `first-0ms`).
- **Lifted state. Fixed.** The tissue folds over the hinge, carries on up and fades out of frame. There is no grey strip and no mirrored letters, and the title stays in the first screen (`final-*-tissue-lifted`, `tissue-mid`).
- **Empty band. Partly.** About 45 to 70 px of ground remains above the rail at 390x844. This is breathing room, not the old 120 px band.

**3. Frisket, superseded by the owner request: Replaced.** The drawn mask was first redrawn as cut manila card, with a bevelled knife edge, laid lines, hinge tape, a cast shadow and split-fibre cracks. That version is visible only in mid-round frames. The owner then asked for the brand figure, and that is what ships:
- **The figure.** The faceless fedora figure is a tipped plate on a sheet that stays paper-coloured in both themes. Night uses the candlelit painting. Paper uses the same figure printed as a two-ink gravure.
- **The mask.** The porcelain mask is a separate layer. Its resting place was fitted by search against `figure-night-masked.webp` (no rotation, centre 379,656), so at rest it sits half off his face.
- **The polite line** is printed on the mask, turned with it.
- **Lifting.** The same spring, flick, tilt and keyboard range turn the mask away on its far edge. The faceless figure is revealed, and the meaning arrives stamped in vermilion on a paper slip across his chest.
- **Show both.** The mask stays on and the slip moves below the plate.
- **Shots:** `final-*-lens-0`, `lens-drag`, `lens-100`, `lens-back-rest`, `lens-both`.
- **Colophon.** The brand mark is set once at the end as a small paper roundel. It carries no credit.

**4. Typography: Fixed**
- **Opener.** The printed title is fitted to the column with equal margins at 390, and the stick end-cap sits inside the gutter (`opener-after`, `opener-120`).
- **Ledger.** No ellipses: passed rows wrap at 0.86rem, and the current row is set at 0.98rem. The scene measures its tallest state (all seven rows inked, the last one open) and sizes the balance to fit, so nothing moves or truncates (`grad-4`, `grad-7`).
- **Ink texture.** Phone meaning type uses a gentler ink filter (displacement 0.9, less pitting). The cover title uses a light bite.
- **Night vermilion.** It is now #F05A38 for text (hue 11, saturation 0.86), lifted in lightness only. Contrast is 5.3:1 on ground and 4.5:1 on card. The fill is #D9482B.

**5. Motion: Fixed**
- **One timeline.** Each step is a single timeline. The old letters lift out in about 120 ms. Then, on one `land` label, the drum turns, the row inks and the slips drop. The new word sets and the beam takes its impulse at the same moment (`grad-mid150`: counter 3, row 3 inking and "inconsiderate" dropping in together).
- **Beam.** Travel is now -12 to +12 deg in 4 deg steps, with a damped settle (k 64, ζ 0.36).
- **Card.** It opens at exactly 0 deg with 16 px gutters. The cause was the hover tilt applying inside the dialog. The blue ruling is now registered to each text block's 32 px line boxes, so rules sit under the descenders (`tool-open`).

**6. Gravure: Partly, by choice**
- **Pan cut-outs.** The heart and the evidence in the scene are printed as two-ink gravure: a black engraved line screen over warm aquatint, with paper made transparent. They are re-cut from the clean 4K cover. On Night they are inverted to light ink like the white-line engraving.
- **Cover plate.** After the owner supplied the crisp 4K source, I compared a full gravure plate against the crisp painting. The gravure killed the heart's fire and weighed 215 KB more. So the plate uses the crisp re-cut painting with a fine CSS engraved line screen and the paper grain over it: a colour plate printed on the press, not a pasted render.

**7. Kit and rail: Fixed**
- **Kit.** It is now a card file of three real cards from `07-tools.md` (DIAL, AFTERMATH CHECK, THREE EXPLANATIONS, the "Something just happened" group), with each name standing proud. DIAL opens. On 1440 the cards fan out wider (`tool`).
- **Rail.** At 900 px and up the rail is vertical, in its own gutter left of the margin rule. The page gutter is now 136 px, so the rail never covers the drop cap, the lens hint or any control, and stays at least 40 px from content.
- **Lens caption.** The 1440 orphan lens caption now sits under its heading.

### Checks on the final build (Chromium, `shots/final-*`)
- No console or page errors in the full shot runs, the reduced-motion runs or the fault runs. The favicon 404 was removed with a data icon.
- No horizontal overflow at 360, 390, 430 or 1440, in either theme.
- No requests to any non-local host.
- After a full scroll, the elements still at opacity 0 are all intended: the lifted tissue, its shadow and the glow-through, the opener's stick, roller, platen and spread, undropped slips, the meaning under the mask, and the lifted proof sheet.
- The selection length is 0 in every drag frame.
- In reduced motion no heading, paragraph, list item or blockquote is hidden.
- The scene reaches entry 7 by real wheel steps in both themes and both widths.

Boards: `_board-final-phone-paper.jpg` and `_board-final-phone-night.jpg`, 20 phone states each, rebuilt from this round's shots.

### Weight (bytes loaded after a full scroll at 390, uncompressed)
- Paper: about 1070 KB. The largest files are the Paper figure gravure at 156 KB, the page at 91 KB, the mirror frame at 81 KB, GSAP at 71 KB, glassine at 62 KB, the evidence cut-out at 60 KB and the plate at 57 KB.
- Night: about 938 KB.
- Both are under the 1.2 MB ceiling. A theme switch adds the other theme's figure, mask and frame.

### Remaining weaknesses (honest)
- **The polite line on the mask is small.** It is about 12.5 px on phone and 15 px at 1440, set over the porcelain's nose and mouth. It reads, but it competes with the cracks and, on Paper, with the line screen. A larger mask, from a tighter crop, would cost the fedora's crown.
- **Phone scene, early entries.** The balance is sized for the tallest ledger, so entries 1 to 4 leave about 150 px of empty ground under the ledger. The balance is also smaller than in round 2 (about 200 px tall at 390x844).
- **Mid-drag Lens frames.** The meaning slip shows under the half-turned mask with the printed line over it. It is a moving state, but it will be screenshotted.
- **Theme switch.** On a theme switch the other theme's figure is lazy-loaded, so the plate can be blank for a moment.
- **Heart cut-out.** It keeps a soft round glow disc from its flames, now printed in line screen.
- **Heart pan.** The scale still argues with the beam only; the heart pan does not visibly lighten (jury Fit 2, not on this round's list).
- **Testing limits.** Chromium only. iOS Safari is still unchecked for the 3D tissue fold, `rotate3d`/`rotateY` with backface hiding, `paint-order` text stroke and View Transitions. Motion was judged from frames, not video.

## Round 4 fixes (2026-12-01)

Scope: the round-4 list built from `GATE3-JURY-R3.md`, worked in the order given, phone first (390x844), then 1440. Source `comp-final.src.html`, rebuilt with `build-final.py`, which now also inlines the cover placeholder from `lqip.txt`.

Helper scripts:
- New: `pan-cut.py`. It cuts the crisp heart (with a flood-fill silhouette matte, so the flames are left out), the ash heart and the evidence from the clean 4K cover. It also writes the 60 px placeholder.
- Changed:
  - `brand-cut.py`: Paper figure and mask as a warm duotone aquatint with no line screen, plus the new `fig-mask-in.webp`, the inside of the porcelain shell.
  - `gravure.py`: new glassine fibres.
  - `draw-scale.py`: new pan images, cropped viewBox, updated label.

Not touched: `library/scale`, `build_scale_v2.py`, `design/scale-v7` and the book text. Nothing was committed or deployed, and no agents were spawned. No scores are claimed.

### The two round-3 faults, reproduced before and after
The same script (`proof4-*` in `shots/`) ran on a saved copy of the round-3 build and then on this build. It uses a server that delays every image by 250 ms, and Playwright's `locator.click()` on the tab, as the jury did.

| Fault | Before | After |
|---|---|---|
| 1440 page jump on "Lift the tissue" | `scrollY` 0 → 433 in both themes (`proof4-before-*-1440-lift250`) | 0 → 0 in both themes at both widths. The shot run reads `liftScroll [0,0]` in all four runs (`final-*-1440-lift-click260`). |
| First-paint flash | Bare sheet with floating glow discs and a dark stencil of the stand (`proof4-before-night-390-paint0`, `proof4-before-paper-1440-paint0`) | No disc and no stencil (`proof4-after-*-paint0/100/300`). With every image withheld, the plate already shows under the tissue as a soft painting (`final-*-cover-noimages`, both themes, both widths). |

**Cause of the jump.** It was not a `focus()` or `scrollIntoView` call in the page:
- `html{scroll-padding-bottom:88px}` was set for the phone's bottom rail.
- At 1440 it made Chrome count the tab, at y≈862, as hidden behind that padding.
- So any scroll into view centred the tab. That covers Playwright's click and a keyboard Tab.
- **Fix:** `scroll-padding-bottom:0` at 900 px and up, where the rail is a side rail.

**Flash fix.**
- A 60 px inline WebP placeholder (920 bytes) is the plate's CSS background.
- Every cut-out and screen-blend layer, and the candle glow seen through the tissue, stays at `opacity:0` until all the plate images have resolved `img.decode()`. They then arrive together in 240 ms.
- The corner-lift hint starts only after that.

### Item by item
**1. Page jump and first paint: Fixed**, as above.

**2. Lens (the owner's figure is unchanged; only its execution was improved): Fixed, with caveats**
- **Polite line. Fixed.**
  - It is now a printed paper slip pinned over the mask's chin with a brass pin.
  - Size: 19.1 px at 390, 20 px at 1440. Crimson Pro 600, ink on paper.
  - The slip is opaque, so the line never sits on the cracks, never runs off the mask and stays inside the plate.
  - "Your manager:" heads the slip, and the porcelain is left clean (`final-*-390-lens-0`).
- **Turn with depth. Fixed.**
  - The mask is now a real 3D shell:
    - the glazed face;
    - six stacked rim slices, 9 px of thickness that shows at edge-on;
    - the concave biscuit inside (`fig-mask-in.webp`: mirrored, dark bowl, lit rim, eye holes through), which appears past the half-turn (`lens-62`, `lens-back-drag`).
  - It turns to about 150° and fades through its parts.
  - Round 3 squashed it flat because of a `drop-shadow` filter and `will-change:opacity` on the 3D group, both of which flatten it. Both are gone.
  - A separate cast shadow of the shell sits on his face and coat. It moves, gaps and narrows with the turn, and is gone before the meaning lands.
- **Small drags lift. Fixed.** The first 12% of travel, about 40 px at 390, adds about 12° of turn, 34 px of Z lift and a shadow gap (`lens-12` against `lens-0`).
- **Stamp past 55%. Fixed.**
  - The meaning slip is either absent or fully stamped.
  - At 55% it lands with a 230 ms press: down from 1.07, a 2 px overshoot into the paper, then rest.
  - Below 50% it lifts off. There is no ghosting mid-drag (`lens-30`, `lens-55` and `lens-62`).
  - Real drags read value 100 after release and 0 after a drag back, in all four runs.

**3. Tissue: Fixed / Partly**
- **The fold. Fixed.**
  - The sheet is two segments in a box clipped to the plate:
    - the hinge side lies flat;
    - the free side turns up about a fold line that runs from the free edge to the hinge.
  - A lit crown sits on the bend, and the flap's upper side catches the light.
  - A contact shadow falls on the bared plate under the fold, and the overhang shades the flat part.
  - At 100% the sheet has folded back past the hinge and out of the clip, so nothing is cut off and no light spills over the margin (`tissue-drag16`, `tissue-mid`, `tissue-release110`).
- **Pull tab. Fixed.** It rides the projected free edge and parks just under the title's overprint once the sheet is up.
- **Glassine. Fixed.** The fibres are short (5 to 26 px), dense, 1 px, warm off-white, and capped at about 35% alpha. On Night they sit at 42% layer opacity. There is one soft sheen band.
- **Partly:**
  - The fold line is straight, a hinge with a lit crease, not a true rolled curl of varying radius.
  - Near 90° the flap is a narrow foreshortened band.

**4. Phone scene: Fixed / Partly**
- **Balance size. Partly.**
  - The band is 304 px at 390x844 (`clamp(236px, 36svh, 304px)`), the viewBox is cropped, and the balance bleeds into the right gutter.
  - The drawn balance is about 255 to 265 px tall at 390. Its width is now the limit: the beam and pans are 1.4 times wider than they are tall.
- **Dead ground. Fixed.**
  - The ledger is now a window under the fixed scale band.
  - It scrolls (transform only) so the current entry is whole, with the entry before it under a soft top edge and the blank entries still to come below.
  - The scale and the ledger share the screen at entries 1, 4 and 7, reached by real wheel steps (`scene-1`, `scene-4`, `scene-7`).
- **Pans. Fixed.** The heart and the evidence are crisp colour cut-outs from the 4K cover. The heart's matte follows its silhouette, so there is no flame disc and no pink blur.
- **Cooling heart. Fixed.**
  - At each entry the heart crossfades toward ash and shrinks by about 6%, to 62% at entry 7.
  - The evidence grows from 72% to 106% while its slips drop in.
  - The beam lifts the lighter heart.
  - The reduced-motion ledger shows the same state in each row's small balance.

**5. 1440 cover and kit: Fixed**
- **Cover.** The plate bleeds to the right edge and runs the screen's height. "Weighing" crosses about 280 px of its 700 px, about 40% (`final-*-1440-cover-800ms`).
- **Kit.**
  - The front card is 520 px wide.
  - The back cards show only their name strips: body text hidden, cards `aria-hidden`.
  - The current-row type in the 1440 ledger now reads larger than passed rows. In round 3 it was smaller.

**6. Contents dial: Fixed**
- The sticky dial sits in a wrapper that ends with row VI, so it releases there.
- `dialOverColophon:false` in all four runs.
- The hand reaches VI at the end of the index (`handAtEnd:5`, `contents-end`).

**7. Paper figure screen: Fixed**
- The figure and mask are printed as a warm duotone aquatint with a fine stochastic grain and no line screen. There is no moiré at 390 or 1440.
- `fig-bare-paper.webp` dropped from 159 KB to 32 KB.

### Round-3 fixes re-checked
- **Selection:** length 0 in the tissue, mask and card drags, in all four runs.
- **Dial hand:** inside the dial.
- **Reduced motion:** the ledger has its own grid and all rows are printed, with nothing hidden (`final-*-390-reduced-scene`, `scene2`).
- **Mask:** works two ways.
- **Interlude V:** whole (`interlude`).
- **Card:** opens at 0° (`tool-open`).

### Checks (Chromium, `shoot4.js`, final build)
- No console errors or page errors in any run.
- Zero requests to any non-local host.
- No horizontal overflow at 360, 390, 430 or 1440 across a full scroll.
- After a full scroll the only element still at opacity 0 is the meaning under the mask at rest (`P.says`), which is intended.
- Motion is transform and opacity only:
  - the tissue, the tab, the mask, the shadow and the ledger window;
  - the heart and evidence groups;
  - the stamp, which uses WAAPI transform and opacity.
- The one bounce left is the slips dropping into the pan, a literal dropped weight.

**Hook note.** The design hook flagged `dark-glow` on the plate's box-shadow. It is the existing near-black elevation shadow (22 px offset) plus a vignette, not a coloured halo, so I left it unchanged.

Boards: `_board-final-phone-paper.jpg` and `_board-final-phone-night.jpg`, 20 phone states each, rebuilt from this round's shots.

### Weight (bytes loaded after a full scroll at 390, uncompressed)
- **Paper:** 928 KB in 27 files. The largest are:

  | File | Size |
  |---|---|
  | page | 104 KB |
  | mirror frame | 81 KB |
  | GSAP | 71 KB |
  | plate | 57 KB |
  | fonts | 50 and 47 KB |
  | evidence cut-out | 47 KB |
  | ornament | 43 KB |
  | ScrollTrigger | 43 KB |
  | glassine | 36 KB |

- **Night:** 944 KB.

Both are under the 1.2 MB ceiling. Paper fell from about 1070 KB in round 3, mostly because of the duotone figure.

### Remaining weaknesses (honest)
- **Lens, 50 to 55%.** Between the mask passing edge-on and the stamp landing, there is a short stretch with a bare face and no words (`lens-55`).
- **Lens, mid-turn overlap.** During the turn, the receding shell overlaps the first letters of the meaning slip (`lens-62`). It is gone at rest.
- **Lens, rim.** The rim is stacked slices. At 2x, its edge can read as layered card rather than one continuous wall.
- **Phone balance.** It is about 260 px, at the low end of the asked range, and smaller at 360.
- **Phone ledger.** It shows a window. Passed entries scroll up under the top edge, though the full record is in the DOM, on 1440 and in reduced motion.
- **Mid-step frame.** It still catches the name half-set (`scene-mid160`), since that is a moving state.
- **Placeholder.** It is soft for the first fraction of a second on a slow network. The glassine fibres and the paper texture arrive with their files, so the grain appears a moment after first paint.
- **Evidence cut-out.** It keeps a little of the cover's own chain across the papers.
- **Not on this list, not done.**
  - The 1440 scene name still spans only the ledger column (jury Typographic 3).
  - The cover plate keeps its CSS line screen; only the figure's screen was replaced.
- **Testing limits.** Chromium only: no iOS Safari or device check. Nested `preserve-3d` with `backface-visibility`, CSS `mask-image` and View Transitions most need that check. Motion was judged from frames, not video.

## Round 5 fixes (2026-12-01)

Scope: the shortest path in `GATE3-JURY-R4.md`, worked in its order, phone first. Source `comp-final.src.html`, rebuilt with `build-final.py`. Also changed: `draw-scale.py` (and so `scale-engraved.svg.txt`), and the two paper tiles `assets/comp/tex-paper.webp` and `tex-paper-night.webp`. Not touched: `library/scale`, `build_scale_v2.py`, `design/scale-v7` and the book text. Nothing was committed or deployed, and no agents were spawned. No scores are claimed.

Before and after: `proof5-before-*` frames come from a saved copy of the round-4 build (with its original paper tiles), and `proof5-after-*` from this build. Both were driven by the same real-mouse script. The jury's own round-4 frames in `/tmp/jr4/` are also "before" evidence.

### 1. Mask: Fixed
- **The shell never crosses text.**
  - As it turns, the shell swings out to the left by 24% of its width. By the half-turn its hinge edge sits at the plate's left edge, clear of the meaning slip.
  - The polite slip fades out between 16% and 42%, so it is gone before 50%.
  - The stamp is unchanged: it still lands at 55%.
  - A bounding-box check of every shell part (face, rim slices, inside, polite slip) against the stamped slip gives 0 px of overlap at 55, 65, 80 and 100.
  - Frames:
    - `final-*-390-lens-0/30/45/55/80/100`.
    - Before and after at the jury's worst frames: `proof5-before-night-390-mask-back30` (the shell cuts "A|request") against `proof5-after-night-390-mask-back30` (clear).
- **Direction-aware release.**
  - This applies to both the mask and the tissue.
  - When closing from open, a release below 75 closes. When opening from shut, a release above 25 opens. Flicks still project.
  - A one-third-plate drag back from open closes: `shortBack: 0` in all four runs.
- **Drag distance.**
  - On the plate, a full open now takes 75% of the stage width. The lug travels 1:1 on its own track.
  - Real drag values match the drag fraction: 30, 45, 55 and 80.
  - The jury's drag back (60% to 5% of the plate) reads 67 at 30% and 33 at 5%, then releases to 0 at both widths and in both themes (`final-*-lens-back-drag`, `lens-back-rest`).
  - Round-4 build, same script: 75, then 50, then a release to 0. On a slightly shorter drag it sat on the 50 line, which is how the jury got it to spring open.

### 2. Tissue: Fixed (one weakness below)
- **Tilted fold.**
  - The fold is now a line through the grab point, tilted 8° to 20° by how far off centre the hand grabs. A grab right of centre lifts the right corner first, and a grab left of centre lifts the left.
  - The tilt follows the hand sideways during the drag, and it eases to level between 45% and 96%.
  - How it is built: two oversized boxes, each turned to the fold angle and clipped on the fold line. Each carries a counter-turned copy of the plate-sized sheet. It uses transforms only, and everything is still clipped to the plate.
  - The tab rides the projected free edge and leans with the reflected edge.
  - Frames:
    - A drag from the right corner: `final-*-390-tissue-corner-early`, `tissue-corner-mid`, `tissue-mid`, `tissue-late`, and 1440 `tissue-corner-mid`.
    - Before and after: `proof5-before-*-390-tissue-t50` (level blind, grey band) against `proof5-after-*-390-tissue-t50`.
- **Rounded crease.** A 12 px roll sits on the fold line: lit crown, then a warm shade where the sheet turns under.
- **Underside.**
  - Past edge-on, the flap shows a warm translucent glassine: light at the crease, deeper amber toward the free edge, with the plate showing through.
  - The flat grey `fold-shade` band is gone.
  - Night has its own warmer, darker underside, with no cold grey (checked on a crop of `final-night-390-tissue-mid` and `tissue-late`).
- **Bug found and fixed.**
  - The corner-lift hint's last step reset the fold to 0 without checking for a hand or a lift. A lift made during the first 1.6 s could snap shut on screen.
  - That step now has the same guard as the rest of the hint, and a tap on the tab stops the hint.

### 3. Phone text at rest: Fixed
- **Ledger.**
  - The window now snaps to whole rows. It starts on a row's top rule with as many whole earlier entries as fit.
  - The top fade is removed, since no row is cut any more.
  - Frames:
    - `final-*-390-scene-1/4/7`. Entry 7 shows harmful, controlling and abusive whole.
    - Before and after: `proof5-before-*-390-scene-7` (half row under the header) against `proof5-after-*-390-scene-7`.
- **Contents dial.**
  - The dial now lets go as row VI reaches its lower rule. Its bottom margin equals row VI's height, cancelled by a negative top margin on the index, so the layout does not move.
  - A 30 px paper fade under the dial's rule means rows I to V pass under it softly instead of being sliced.
  - Frames: `final-*-390-contents`, `contents-vi-0/1/2` and `contents-end` (row VI always whole). The jury's `night-m2` is the before.

### 4. Small craft: Fixed
- **Cover plate screen.**
  - The 45° line screen is replaced by a fine stochastic grain: an inline SVG noise tile, multiplied at 22%, with no request.
  - Before and after, zoomed: `proof5-before-*-390-plate-zoom` (stripes) against `proof5-after-*-390-plate-zoom`.
- **Entry 7 pan.**
  - The plinth steps are narrowed to 156, 206 and 256 units wide (from 168, 228 and 288).
  - The sunk evidence bowl now clears the bottom step by about 9 units at entry 7, and the left bowl clears it by about 9 at entry 1 (`final-*-390-scene-7`, `scene-1`).
- **Paper specks.**
  - Both tiles were retouched. Pixels darker than a 21 px median of the tile by more than 9 (Paper) or 7 (Night) levels are replaced with the median plus the original fine grain. The tile is wrap-padded, so it stays seamless.
  - The "⌒" and "\\" ticks are gone (`final-paper-390-lens-0` under the grip, `cover-800ms`, `scene-4`).

### 5. 1440: Fixed (one weakness below)
- **Scene name.**
  - The name now runs across both columns, over the beam, at up to 21svh high: "unkind" is about 840 px wide (`final-*-1440-scene-4`).
  - The ledger widened from 10rem to 11.75rem, so "inconsiderate" now ends 29 px clear of the column rule (it was 1 px; measured in `proof5`).
- **Cover.**
  - The plate now runs the full 900 px, bleeding off the top, the right and the foot.
  - The tab sits on the sheet, just inside its free edge, and parks at the top when lifted.
  - The tagline, lede and buttons are anchored to the foot of the left column (`final-*-1440-cover-800ms`, `proof5-*-1440-cover`).

### Earlier fixes, re-checked (`shoot5.js`, both themes, 390 at 2x and 1440)
- **Selection:** 0 during the tissue, mask and card drags.
- **No page jump:** the 1440 lift reads `scrollY` 0 → 0.
- **First paint:** the placeholder plate shows at 0 ms with no discs (`cover-0ms`, `cover-100ms`).
- **Unchanged and working:**
  - the dial hand at VI at the end;
  - the reduced-motion ledger, with every row printed and nothing hidden;
  - the two-way mask;
  - the whole interlude V;
  - the card opening at 0°;
  - the cooling heart and the filling evidence.

### Checks
- 0 console errors and 0 page errors in all runs.
- 0 requests to any non-local host.
- Horizontal overflow 0 px at 360, 390, 430 and 1440 across a full scroll.
- After a full scroll, the only element at opacity 0 is the meaning under the mask at rest (`P.says`), which is intended.
- **Motion:**
  - The tissue, tab, shadows, bend, flap, mask, ledger and dial hand animate transform and opacity only.
  - The dial's bottom margin is set once on load and resize, not per frame.
- **Weight after a full scroll at 390:** 938 KB on Paper (27 files) and 955 KB on Night (28 files). The page is 109 KB.

Boards rebuilt: `_board-final-phone-paper.jpg` and `_board-final-phone-night.jpg`, 20 phone states each, including the corner-grab fold and the full mask sequence.

### Honest weaknesses
- **Tab on the flap.** At 390 the pull tab rides the flap's free edge and covers much of the narrow underside band mid-fold (`final-*-390-tissue-mid`). It reads as a label on the edge, but it hides some of the new underside.
- **The fold is a hinge, not a curl.** It is still a straight crease of fixed radius. Mid-fold, the far corner lags in a straight line rather than bending.
- **The shell leaves the plate.** Swung clear, the mask turns at the plate's left edge and briefly passes over the sheet's margin (`lens-45`). It is clear of text, but it is a less centred turn than round 4's.
- **1440 cover:** about 250 px of empty ground remains mid-left, between the title and the tagline. The scene still has about 180 px of empty ground under the scale.
- **Dial fade:** on Night the fade under the dial's rule reads faintly as a flat band against the textured ground.
- **The proof's dial frames do not show the arrival moment.** In `contents-vi-*` the sticky had already let go in the test, so those frames show that row VI is whole, not the exact frame where it arrives under the dial.
- **Paper tiles:** the retouch softens the grain slightly where specks were removed.
- **Unrelated working-tree changes:** `git status` also shows changes in `library/scale/` dated 2026-11-30. They predate this session and were not made by it.
