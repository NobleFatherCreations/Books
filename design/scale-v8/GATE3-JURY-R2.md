# The Weighing: Gate 3 jury, round 2 — merged final comp (2026-11-30)

Reviewer role: Awwwards jury art director. Read-only review; this file is the only thing written. Builder claims in `FINAL-COMP-REPORT.md` were treated as unverified.

## What I looked at
- Boards `_board-final-phone-paper.jpg` and `_board-final-phone-night.jpg` (all 20 phone states per theme), then at full size: 390 `first-0ms` (both), `tissue-lifted` (Night), `opener-before` (Paper), `grad-4` (Night), `grad-mid150` (Paper), `lens-50` (Paper), `lens-100` (Night), `lens-both` (Paper), `interlude` (Night), `contents` (Paper), `tool-pressed` (Night), `reduced-scene` (Paper); 1440 `first-0ms` (Paper), `grad-4` (Night), `lens-0` and `lens-50` (Paper), `interlude` and `opener-after` (Night).
- My own Playwright run (Chromium, served from `design/scale-v8` on a local port), frames in `/tmp/jr2/`:
  - 390x844, both themes: cover at 0 / 300 / 800 / 2300 ms; tissue dragged by pointer in 10 px and 25 px steps, release at 80 and 120 ms, rest; Lower via button; opener at 250 / 650 / 2150 ms; four real wheel steps through the scene with frames at 150 / 400 / 1500 ms each; frisket dragged, released, flicked back; lug dragged to the end; tool card pressed (150 ms hold), opened (100 / 300 / 1150 / 2800 ms), Escape; interlude; contents at five scroll offsets; theme switch at 150 ms and settled.
  - 390x844 reduced motion (Night and Paper): cover and the scene.
  - 1440x900, both themes: cover at 300 ms, lift at 250 ms and settled, scene step at 200 / 1500 ms, kit, contents.
- Automated: no page errors, no horizontal overflow, zero non-local requests in any run. `#tissue`, `#frisket` and `#toolCard` all compute `user-select: auto`.

## Scores (phone weighted most; bar is 9 on every metric)

| Metric | R1 (B) | R2 final |
|---|---|---|
| Visual Surprise | 7 | **7** |
| Typographic Drama | 8 | **8** |
| Tactile Materiality | 7 | **7** |
| Motion Craft | 6 | **6** |
| Fit to subject | 8 | **8** |

**Not ready.** The merge is a real step forward in structure and in the scene (the best thing on the page), but no metric reaches 9, and my own run found five functional faults the builder's report does not mention: text selection on both hero gestures, a detached contents-dial hand, a broken reduced-motion ledger, a one-way frisket, and a giant V that crops to two rectangles at 1440.

---

## Visual Surprise 7 → 9 (ranked by impact)
1. **First screen, 390, both themes: un-veil it.** At 0 ms (`final-*-390-first-0ms`, my `c0`) the hero is the painting under a flat grey-beige wash. On Night it reads as a smoky grey rectangle; on Paper as a faded sepia photograph — exactly the round-1 A complaint. The first thing a juror sees is the muddiest frame on the page. Fix: drop tissue opacity so the plate shows through at ≥60% contrast (glassine is translucent, not frosted); kill the `backdrop-filter` blur, replace with a fibre texture + a soft sheen band; let the lamp and the heart glow punch through the sheet (screen-blend the candle layer above the tissue at 40%).
2. **Title scale on the cover, 390.** "Weighing" is ~70 css px in a 390 screen and sits in the bottom third of the plate. For a letterpress spine that is timid. Set it to the full measure (≈ 0.26 × vw, ~100 px) and let it overprint the plate's bottom edge onto the ledger page (half on tissue, half on paper), so the type is the composition, not a caption.
3. **Kill the 120 px of dead paper under the buttons (390 cover)** — move "Lift the tissue" onto the tissue itself as a printed tab at its bottom edge (it is the gesture's handle), and pull the plate up to the rule; or let the plate grow to fill.
4. **Lifted state, both widths:** the folded tissue ends as a grey strip cut off by the viewport top with cropped mirrored letters (`final-night-390-tissue-lifted`, my `trest`, `w-*-lifted`). It reads as a rendering glitch and it removes the title from the first screen. Fold it fully over the top edge onto the page behind (off-screen) or stop at ~150° with the mirrored title fully readable inside the screen.
5. **Kit section, 1440 (and 390):** "The nine tools" shows one small card in ~70% empty ground (`w-night-tools`). Fan three cards (DIAL plus two backs/edges in a card-file) so the section has an object, not a card on a floor.
6. **Interlude, 1440:** the V is clipped at the section top, so it reads as two salmon rectangles (`final-night-1440-interlude`; worse, it leaks into the kit section's bottom: `w-night-tools`). Show the whole V, or crop it deliberately at its point, not its serifs.

## Typographic Drama 8 → 9
1. **Opener, 390, both themes:** printed "gradient" ends ~8 px from the viewport edge against a 44 px left margin (my `op2150`, board `opener-after`). The scene name was fitted; the opener was not. Fit it with the same canvas measure to the 44/44 column, or deliberately bleed it off the edge by ≥ 20 px.
2. **Lens meaning, 390:** vermilion Ultra at ~26 px under the ink-bite filter is furry and stringy (`final-paper-390-lens-50`, `lens-both`), and so is "Read the line". Halve displacement scale below 40 px, and on Night where the meaning is salmon on dark brown raise to the true vermilion with a 1 px paper-colour knock-out.
3. **Ledger, 390:** passed rows truncate with ellipses ("She rolled her eyes while yo…", `grad-4`). On a ledger that is the one thing that must not happen — the record must stay legible. Wrap to two lines at 13–14 px in passed rows or move the full sentence into a hanging line under the name.
4. **Night vermilion:** the accent drops to a salmon/coral on Night (V, folio numerals, ledger names). Keep the same vermilion family; lift lightness only, don't desaturate.

## Tactile Materiality 7 → 9
1. **Frisket drawing, both themes, both widths:** the mask is a flat beige egg with two cartoon crack strokes and a faint texture (`lens-0`, `lens-50`). It looks like clip-art, not a cut manila frisket. Needed: a knife-cut edge with a 1 px lighter bevel and a cast shadow that grows with lift; laid-paper chain lines; a visible hinge strip (gummed tape) on the hinge edge; the cracks as torn fibres, not vector strokes; the painted mask actually legible in the paper (raise from ~8% to 25%).
2. **Night lens:** the sheet becomes dark brown on a black bed (`final-night-390-lens-100`); bed and sheet merge, the meaning floats on mud. Keep the sheet paper-coloured in Night (a lit proof on an iron bed is the image), or give it a strongly lighter value step.
3. **Tissue material:** see Visual Surprise 1. Also add a hinge (a paste strip that actually shows the fold crease) and paper show-through of the mirrored title when lifted between 60° and 120°.
4. **Pan cut-outs (scene):** the heart keeps a square orange halo; the evidence pile is soft against the crisp engraving (`grad-4`). Either posterise both to 3–4 ink tones with a halftone/line screen so they print like the engraving, or engrave them.
5. **Index-card ruling, 390, open plate:** the blue rules cut through the text instead of sitting on its baseline (my `toolopen`: "rude", "thoughtless" are struck). Register the ruling to the line-height.

## Motion Craft 6 → 9 (ranked)
1. **Text selection on drag (functional, both hero gestures).** Dragging the tissue highlights the title in system blue (`/tmp/jr2/x-tiss60.png`, `x-tiss120.png`); dragging the frisket highlights "Your manager:" (`paper-390-ldrag.png`). `user-select: none` + `-webkit-touch-callout: none` on `#tissue`, `#frisket`, `#grip`, `#toolCard` during drag. On iOS this also triggers the callout menu.
2. **Contents dial hand detaches (functional).** At the top of Contents the dial has no hand and the hand is drawn over row IV, 300 px below the dial (`/tmp/jr2/paper-390-cont0.png`, `x-cont0.png`, reproduced in both themes). Also at one offset the hand points to IV while row III is inked (`x-cont300.png`). Fix the hand's transform origin / sticky offset and drive hand + row from the same index.
3. **Reduced-motion ledger is broken (accessibility floor).** In the builder's own `final-paper-390-reduced-scene.png` and in my run, the mini balance overlaps "She rolled her eyes… / Rude, once." and rows 2–7 render as empty ruled boxes even though their text computes opacity 1 (`x-red-grad.png`, `x-red-grad2.png`). The builder's report says every paragraph is visible in reduced motion: visually false. Give the still ledger its own layout: balance in the claim column, text in the evidence column, no absolute positioning.
4. **Cover is motionless for 2.3 s.** Frames at 0 / 300 / 800 / 2300 ms are identical (my `c*`); the "breathe at 0.9 s" is not perceptible. The first screen needs one self-running cue: the tissue's free corner lifting 6–10° and settling (with its shadow), or the candle light flickering through the sheet.
5. **Frisket is one-way.** A 120 px drag projects it to fully cleared (fine), but the cleared mask leaves only a translucent sliver at the left edge (`final-night-390-lens-100`, my `lrel`), and a flick back on the sheet does nothing — only the lug returns it (`lflickrest`). Let the sliver be a grabbable edge (a visible tab) and hide it fully at 100 otherwise.
6. **Scene sync:** the folio drum and ledger row change ~400 ms before the name sets (`grad-mid150`: counter 6, row "controlling" inking, name still "…rmful"). Fire the three on one label so the entry, the row and the word land together. And the beam's per-step angle is tiny (rows 2→4 nearly identical, my `g*-1500`): spread seven positions over ±12° so each step is legible.
7. **Tool card open:** no double exposure (good, `x-open100`), but the opened plate keeps a ~2° rotation and its right edge touches/overruns the viewport (`paper-390-toolopen.png`, `x-open2800.png`). End the morph at 0° with 16 px gutters.

## Fit to subject 8 → 9
1. The cover painting is the book's own and finally shows the subject. But it is a glossy digital painting that sits between a letterpress ledger and an engraved scale; it is the one element that does not belong to the print shop. Unify it: print the plate as a duotone/photogravure (warm black + vermilion only, plate-mark, ink density variation) so it reads as a tipped-in gravure, not a pasted render.
2. Make the scale carry the book's argument: the heart pan should visibly lighten (heart shrinks/cools) as evidence accumulates, not only the beam angle.

---

## Every visible defect
**Cover (390)**
- Muddy grey veil over the painting at 0 ms, worst on Night (`final-night-390-first-0ms`).
- Title small for the format; ~120 px dead paper under the buttons.
- Drag selects the title text (`x-tiss60`).
- Lifted: cropped grey strip with partial mirrored letters at the viewport top; title gone from first screen (`final-night-390-tissue-lifted`).
- No visible motion 0–2300 ms.
**Cover (1440)**: same veil; plate framed, not full bleed; lifted strip cropped at top (`w-*-lifted`).
**Opener**
- "gradient" ~8 px from the right edge (390, both themes).
- Composing stick runs to the viewport edge with its end-cap clipped (`final-paper-390-opener-before`).
- 1440: the floating rail covers the drop cap's lower edge and body line (`final-night-1440-opener-after`).
**Scene**
- Ellipsis-truncated evidence in passed rows (390).
- Counter/row lead the name by ~400 ms (`grad-mid150`).
- Beam travel per step barely visible.
- Right pan crowds the plinth at entries 6–7 (`grad-mid150` Paper).
- ~100 px dead ground below the ledger (390); open ground left of the scale at 1440.
- Letters drop in via grey opacity fades (no overlap, but they pass through a grey mid-tone).
**Lens**
- Flat clip-art mask; furry small Ultra.
- Text selection on drag (`ldrag`).
- Translucent mask sliver at 100 (Night and Paper).
- Night sheet dark on black bed: muddy.
- Mid-drag fragments of the meaning around the mask (`lens-50`) — acceptable as motion, but it is the shot people will screenshot.
- 1440: orphan caption "From Power changes the meaning." floats 200 px under the heading; floating rail sits on the "Drag the mask" hint and 18 px from "Show both" (`final-paper-1440-lens-0`).
**Kit**
- One small card in a big field (both widths); ruled lines strike the text in the open plate; open plate ends rotated and touching the right edge.
**Interlude**
- 1440: V cropped to two rectangles, and it bleeds into the kit section above (`w-night-tools`).
- 390 Night: margin rules run over the V.
- Night V is salmon, not vermilion.
**Contents**
- Dial hand detaches and is drawn over row IV (`x-cont0`).
- Hand/row mismatch at one offset (`x-cont300`).
- Sticky dial covers rows as they scroll under it; row highlight is a flat tinted box (template).
**Reduced motion**: ledger overlap and six empty rows (`final-paper-390-reduced-scene`).
**Theme balance**: Paper is stronger on cover and lens; Night is stronger on the interlude. Net: roughly even, both carry the cover veil problem.

---

## Round-1 reconciliation (GATE3-JURY.md, comp B plus the cross-comp requirements)

| Round-1 defect | Status | Evidence |
|---|---|---|
| Instrument is a thin diagram, boat pans, smiley pivot | **Fixed** | `final-night-390-grad-4`: heavy white-line engraving, dish pans, fork and index arc |
| Ledger single column at 390 | **Fixed** | `grad-4` 390, Claim / Evidence with vermilion spine |
| Interlude borrows Melencolia | **Partly fixed** | 390 is its own (`final-night-390-interlude`); 1440 V crops to two rectangles (`final-night-1440-interlude`) |
| Cover at 1440: orphaned buttons; plate should run full bleed with title overprinting | **Partly fixed** | Buttons under lede (`final-paper-1440-first-0ms`); plate still framed, title not overprinting |
| DIAL struck by header rule | **Fixed** | `final-night-390-tool-pressed` |
| Fitted scene name margin imbalance | **Fixed in scene, regressed in opener** | `grad-4` fine; `op2150` "gradient" 8 px from edge |
| "inconsiderateabusive" | **Fixed** | my `toolopen`, 40 px column gap |
| Furry bite on small Ultra | **Partly fixed** | Ledger clean; lens meaning still furry (`lens-50`) |
| Stamp reads as a peg | **Replaced** (frisket) — new object is weak | `lens-0` |
| Stamp hangs outside frame at rest | **Partly fixed** | Mask sliver at 100 (`final-night-390-lens-100`) |
| Print pale at 50% | **Fixed** | `lens-100` full density |
| Pushpin plus eyelet; label in Ultra | **Fixed** | `tool` (eyelet, typed strip) |
| Paper furniture (column heads, folios, blind rule) | **Partly fixed** | Heads + folio drum in `grad-*`; no running folios |
| Cover blank at 400 ms / picture develops | **Partly fixed** | Painted at 0 ms (`c0`); but nothing develops or moves to 2.3 s |
| Scene name crossfade double-exposes | **Fixed** | my `night-390-g0-150`, `g2-400`: lift-out then drop-in, no overlap |
| Rows switch ghost to ink | **Fixed** | `grad-mid150` clip wipe + drawn rule |
| Stamp press ink ring | **Not applicable** (stamp removed); no equivalent print residue on frisket lift | — |
| Tool morph crossfade | **Partly fixed** | No ghosting (`x-open100`); ends tilted and touching edge (`x-open2800`) |
| Photo corners / pushpin (scrapbook) | **Fixed** | none present |
| Lede "again." on the rail (1440) | **Fixed** | `final-paper-1440-first-0ms` |
| Requirement: cover where the subject is the image | **Partly fixed** | Subject is right, but veiled at first sight |
| Requirement: replace every crossfade with a print verb | **Partly fixed** | Scene set/lift and card morph done; letters still opacity-fade in |
| Requirement: break heading/paragraph/box skeleton in lens and interlude | **Fixed** at 390 (`lens-50`, `interlude`); kit still heading + one card |

## Signature ideas
- **Tissue-guard tipped-in plate cover — Built but weak.** The concept is excellent and right for a letterpress book, and the 3D fold works. But at rest it makes the first screen the muddiest frame on the page, the title on it is small, dragging selects the title text, the folded state is a cropped grey strip at the viewport top, and nothing invites the gesture in the first 2.3 s.
- **Frisket mask-off lens — Built but weak.** Concept, accessibility (slider role, Show both, DOM order) and spring physics are right. But the mask is drawn as clip-art, dragging selects text, a sliver remains at 100, the mask cannot be dragged back once cleared, and on Night it disappears into a dark sheet.
- **Mirror-type impression chapter opener — Built and strong.** Set, ink, press and lift all read in frames: reversed sorts in the stick (`opener-before`), roller mid-pass (`op650`), clean printed state (`op2150`), and no double exposure. Remaining faults: printed title 8 px from the edge, stick end-cap clipped at 390.

## Verdict
**Not ready** (7 / 8 / 7 / 6 / 8). The shortest path to 9 on every metric:
1. Fix the five functional faults: `user-select:none` on drag targets; contents dial hand; reduced-motion ledger layout; frisket grab-back and no sliver; 1440 interlude V crop.
2. Un-veil the cover: translucent glassine with no blur, the lamp and heart glowing through, a full-measure title that overprints the plate edge, a self-running corner lift by 600 ms, and no dead paper. Fold fully out of frame when lifted.
3. Redraw the frisket as cut manila with a bevel, hinge tape, cast shadow and legible painted mask, and keep the sheet paper-coloured on Night.
4. Typographic clean-up: fit the opener title to the column; no ellipses in the ledger; reduce bite below 40 px; true vermilion on Night.
5. Motion polish: sync counter, row and name on one label; widen beam travel to ±12°; end the card morph at 0° inside 16 px gutters.
6. Print the cover plate and pan cut-outs as gravure/duotone so the painting belongs to the print shop.
7. Give the kit a card-file of three cards, and replace the contents row highlight box with an inked rule.
