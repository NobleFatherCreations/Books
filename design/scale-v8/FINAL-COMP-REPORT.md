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
