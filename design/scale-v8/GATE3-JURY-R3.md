# The Weighing: Gate 3 jury, round 3 (2026-12-01)

Reviewer role: Awwwards jury art director. This was a read-only review, and this file is the only thing written. I treated the builder's claims in `FINAL-COMP-REPORT.md` ("Round 3 fixes") as unverified. The owner's brand figure (a faceless fedora man under a porcelain mask) is a fixed choice, so I judged only how it is executed.

## What I looked at
- Both boards (`_board-final-phone-paper.jpg`, `_board-final-phone-night.jpg`, 20 states each), plus `final-paper-390-first-0ms` and `final-night-390-lens-0` at full size.
- My own Playwright run. Chromium served `design/scale-v8` on a local port. Frames are in `/tmp/jr3/`.
  - **390x844, both themes:**
    - Cover at 0, 300, 800 and 1500 ms, and again at 100, 200, 400, 700 and 1000 ms from first commit (`ld-390-*`).
    - Tissue dragged by mouse in 30 px steps, with frames at 120 px and 240 px, release at 100 ms, then rest.
    - 48 real wheel steps of 120 px from the cover to the Lens, with a frame every third step (`w00` to `w45`).
    - Mask dragged 60 px, released at 80 ms, rest. Then flicked back (frames at 120 ms and rest), then a 50 px hold.
    - Card pressed for 150 ms, then open frames at 100, 300 and 1100 ms, then Escape.
    - Interlude; Contents plus five wheel steps; theme switch at 150 ms and settled; Lens right after the switch.
  - **390 reduced motion, both themes:** cover and scene.
  - **1440x900, both themes:**
    - Cover at 0 and 800 ms, plus the load series `ld-1440-*`.
    - "Lift the tissue" clicked, with frames at 250 ms and settled.
    - Wheel through the scene; Lens, Kit, Interlude and Contents.
- Automated results:
  - 0 page errors, 0 non-local requests and no horizontal overflow in every run.
  - Selection length was 0 during the tissue drag and the mask drag, in both themes.
  - Mask slider went 30 mid-drag, 100 after release, and 0 after the flick back.
  - The opened dialog sits at left 16 and right 374 px with transform `none`.

## Scores (phone weighted most; the bar is 9 on every metric)

| Metric | R1 | R2 | **R3** |
|---|---|---|---|
| Visual Surprise | 7 | 7 | **8** |
| Typographic Drama | 8 | 8 | **8** |
| Tactile Materiality | 7 | 7 | **8** |
| Motion Craft | 6 | 6 | **8** |
| Fit to subject | 8 | 8 | **8** |

**Not ready.** This is a real round. All five round-2 functional faults are fixed and I reproduced each fix. The cover now has a title and an invitation. The Night Lens is the strongest single image on the page. The scene's set, ink and land moves are now in sync.

Nothing reaches 9 yet, for three reasons:
- The material verbs are still flat: the tissue fold, the mask turn and the scratchy glassine.
- Two new faults appeared: lifting the tissue at 1440 jumps the page by 433 px, and the first paint flashes a bare sheet with floating glow discs.
- The phone scene and the Kit are still under-scaled.

---

## Visual Surprise 8 → 9 (ranked by impact)
1. **First paint, 1440 and 390, both themes.** At 0 to 100 ms after commit, 1440 shows a blank opaque beige sheet with a floating lamp glow, and on Night also a lone round disc of the evidence pile (`ld-1440-100`, `night-1440-c0`, `paper-1440-c0`). 390 Night shows a bleached left half with a hard round disc around the heart and a dark stencil of the stand (`night-390-c0`). On localhost this lasts about 100 ms. On a phone over a real network it will be the first impression.
   - Keep the glow-through and screen-blend layers at `opacity:0` until the plate image has decoded (`img.decode()`).
   - Paint a low-quality inline placeholder of the plate under the tissue.
2. **Phone scene scale, 390, both themes.**
   - The balance is about 120 css px tall in an 844 screen.
   - Entries 1 to 4 leave about 150 px of empty ground under the ledger (`w15`, `w18`).
   - The scale reads as a header ornament, not the instrument the book is named after.
   - Fix: let the balance take the space the empty ground now holds, at about 260 to 300 px. Lay the ledger out to grow downward under a fixed-height scale band rather than sizing the scale for the tallest ledger.
3. **Glassine texture, 390, worst on Night.** The fibre layer reads as white hairline scratches over the whole plate, like a scratched phone screen or dust on a scan (`night-390-c800` crop).
   - Make the fibres shorter, denser, lower in contrast and closer to the tissue's tone, with no near-white strands.
   - Add one soft diagonal sheen band.
   - On Night, drop fibre opacity by about half.
4. **Kit, 1440, both themes.** The three-card file is now an object, but it is still about 200 px wide in a 1440 field (`paper-1440-tools`). Text from the back cards ("ced for", "or the", "would") peeks out from behind DIAL and reads as a collision.
   - Scale the card file to about 520 px.
   - Mask the back cards' body copy so only their name strips show.
5. **Cover, 1440.** The plate is still a framed rectangle in the right column, and "Weighing" only touches its top-left corner. Bleed the plate to the right edge and to the full height, and let the title cross a full third of it.

## Typographic Drama 8 → 9
1. **The polite line on the mask, Lens, 390, both themes.**
   - It is set at about 12 px in dark ink over cracks and, on Paper, over the line screen.
   - "whether you come to / the Saturday training" runs off the mask's left edge onto the dark ground (`final-night-390-lens-0`, my `p-mask` crop).
   - This is the line the reader is meant to "read", and it is the least legible text on the page.
   - Fix: set the polite line as its own printed line under the plate, or on a paper slip pinned to the mask, at 18 to 20 px. Keep only "Your manager:" on the porcelain. Alternatively, crop the figure tighter so the mask is about 1.4 times larger, and keep the line inside the mask's silhouette with a 6 px inset.
2. **Cover title, 1440.** The title is fitted to its column. It does not overprint the plate the way the 390 version does. Run "Weighing" across at least a third of the plate, with the paper knockout.
3. **Scene names at 1440.** "rude" and "thoughtless" are set at about 60 px over the ledger column only. Next to the big scale they lack drama. Fit the name across both columns, over the scale's top, as the 390 opener does.
4. **Meaning slip on Night.** It is clean and legible (`l-open`), so nothing to change. Its stamped Ultra is good.

## Tactile Materiality 8 → 9
1. **Tissue fold, 390, both themes.**
   - Mid-drag, the sheet foreshortens as a flat rectangle with a hard horizontal edge, and casts no shadow on the plate (`paper-390-t-drag120` crop).
   - A light wedge from the folded part spills left past the plate, over the margin rule.
   - The "Lift the tissue" pull tab stays at the bottom while its tissue lifts away. It is meant to be the tissue's free edge, so it must travel with the edge.
   - Fix:
     - Add a 2-segment curl: a lower segment flat on the plate and an upper segment rotateX, joined by a gradient crease.
     - Add a moving contact shadow on the plate under the fold line.
     - Clip the folded part to the plate's box.
     - Parent the tab to the tissue's free edge.
2. **Mask turn, 390, both themes.** At 80 ms after release the porcelain mask squashes horizontally like a playing card (`night-390-l-rel80`, `n-rel80` crop). A porcelain mask has depth: you should see its rim and its inner, concave side.
   - Swap in a pre-rendered "mask turned 60°" frame (the inside of the mask, darker, with the rim lit) at the half-turn.
   - Or stack two layers, the outer face and an inner-shell layer revealed by `backface-visibility`.
   - Cast the mask's shadow on the face and lapel, softening as it lifts.
3. **Paper Lens gravure, 390.** The 45° line screen is coarse, about 3 css px, and moirés against device pixels on the hat and the mask (`p-mask` crop). Halve the pitch or switch to a stochastic or aquatint grain under a finer line. The Night painting carries the image better than the Paper gravure, which should not be the case for the "print" theme.
4. **Mid-drag Lens state, both themes.** At the half-turn the slip shows under the turning mask with the polite line printed across the slip (`l-rel80`). Keep the slip at `opacity:0` until the value passes 55, then stamp it in.

## Motion Craft 8 → 9
1. **New functional fault, 1440, both themes.** Clicking "Lift the tissue" scrolls the page from 0 to 433 px. The title, the lede and the plate's top go off screen, and the lifted plate is shown cropped (`paper-1440-lift250`, `lifted`; `x.js` log: `scroll before 0 after lift click 433`). At 390 it stays at 0. A `focus()` or `scrollIntoView` is likely firing on the newly revealed content. Use `focus({preventScroll:true})` and do not scroll.
2. **First-paint flash.** See Visual Surprise 1. This is also a load-choreography fault: the glow layers resolve before the plate.
3. **Tissue drag.** The flat foreshortening and the static tab described above make the hero gesture feel like a resize, not a lift.
4. **Mask response to small drags.** A 50 to 60 px drag barely changes the mask (`l-drag60`, `l-hold50`), then release throws it to 100. Map the first 40 px to a visible lift of 8 to 12° plus a shadow gap, so the hand feels the porcelain come off before the spring takes it.
5. **Contents end, 390.** The sticky dial stays pinned over the colophon, about 300 px past the last row, with the hand parked on VI over empty ground (`night-390-m5`, `paper-390-m5`). Release the sticky dial when row VI passes.
6. **What works, and should not be touched:**
   - The cover corner lift is visible by 300 to 800 ms.
   - In the scene, the name lifts out, the drum turns, the row inks and the name drops in, all on one beat (`w24`, `w27`, `w36`).
   - The beam reads per step.
   - The card morph lands at 0° inside 16 px gutters.
   - The theme switch is a curved wipe (`paper-390-ts150`).

## Fit to subject 8 → 9
1. **The heart pan still does not change** across seven entries (`w15` to `w45`, both widths). The book's argument is that what it felt like is weighed against the evidence. Cool and shrink the heart one step per entry: hue toward ash, glow radius from 100% to 40%, and the pan rising with the beam.
2. **Lens figure.** The fedora figure with the mask coming off is a good fit for "read the line", and on Night it is excellent (`night-390-l0`). The polite line on the mask is the weak link (Typographic 1). Fixing it makes the metaphor complete: the mask says one thing, and the face underneath has nothing to show.
3. **Cover plate.** The crisp 4K painting with a fine screen is acceptable. The builder's reason for not printing it as full gravure (it kills the heart's fire) is sound. The pan cut-outs in the scene now belong to the engraving.

---

## Every visible defect
**Cover, 390**
- First-paint flash: a bleached left half, a hard round glow disc around the heart, and a dark stencil of the stand (Night `night-390-c0`; Paper has a milder orange disc).
- The glassine fibres read as white scratches (worse on Night).
- The tissue mid-drag is a flat, foreshortened rectangle with a hard edge and no contact shadow.
- A light wedge of the folded tissue spills left of the plate over the margin rule (`paper-390-t-drag120`).
- The pull tab does not travel with the tissue edge.
- About 45 to 70 px of empty ground remains above the rail. This is acceptable.

**Cover, 1440**
- 0 to 100 ms: a blank opaque sheet with floating glow and, on Night, a lone evidence disc (`ld-1440-100`).
- The plate is framed in the right column, not full bleed. The title barely overprints it.
- Clicking "Lift the tissue" jumps the page 433 px and crops the plate (`*-1440-lift250`).

**Opener:** none found at 390 (`final-*-390-opener-after`). At 1440 the stick is clean.

**Scene**
- 390: the scale is small, at about 120 px.
- 390: about 150 px of dead ground under the ledger for entries 1 to 4.
- The heart pan is static.
- Mid-wipe, the current row's evidence is clipped mid-word ("He booked a weekend aw…", `w24`). This is a moving state and acceptable.

**Lens**
- The polite line is about 12 px, low contrast, and runs off the mask's edge.
- The mask squashes flat when it turns.
- At the half-turn, the slip and the polite line overprint each other (`l-rel80`).
- The Paper line screen is coarse and moirés.
- Small drags give almost no response.

**Kit, 1440**
- The card file is small in the field.
- Back-card body text peeks out from behind DIAL.

**Contents, 390:** the sticky dial lingers over the colophon after the last row (`m5`).

**Theme switch:** on the Night-to-Paper switch the Lens was already painted within 100 ms in my run (`ts-lens100`). I did not see the blank plate the builder warned about, but it may appear on a slow network.

**Reduced motion:** clean in both themes (`*-rm-scene`, `*-rm-scene2`). No defects.

---

## Round-2 reconciliation (GATE3-JURY-R2.md)

| Round-2 defect | Status | Evidence |
|---|---|---|
| (a) Text selection on tissue and frisket drag | **Fixed** | Selection length 0 in both drags, both themes. No highlight in `*-390-t-drag120`, `l-drag60` |
| (b) Contents dial hand detached, over row IV | **Fixed** | Hand inside the dial at all 6 offsets (`*-390-m0` to `m5`); inked double rule replaces the box |
| (c) Reduced-motion ledger overlap and empty rows | **Fixed** | `paper-rm-scene`, `night-rm-scene`: own grid, all 7 rows printed |
| (d) Frisket one-way, sliver at 100 | **Fixed** | Value 100 then 0 on flick back (`l-back120`, `l-backrest`); no sliver in `l-open` |
| (e) Interlude V cropped at 1440 | **Fixed** | `*-1440-movement-5`: the whole V, point clear of the plate |
| Muddy grey veil on cover | **Partly** | The veil is lighter and the plate reads, but the fibres look like scratches, and there is a first-paint flash (`night-390-c0`) |
| Title small on cover | **Fixed at 390** / Partly at 1440 | `paper-390-c800` overprints the plate; at 1440 it only touches the corner |
| 120 px dead paper under buttons | **Fixed** (about 50 px remains) | `final-paper-390-first-0ms` |
| Lifted state: cropped grey strip, title gone | **Fixed at 390**; **new fault at 1440** (433 px page jump) | `*-390-t-rest` vs `*-1440-lift250` |
| Cover motionless for 2.3 s | **Fixed** | Corner visibly up in `c300` and `c800` vs `c0` |
| Kit: one small card | **Partly** | Card file of three; still small at 1440, and back text peeks out |
| Opener "gradient" 8 px from edge, stick cap clipped | **Fixed** | `final-*-390-opener-after`, `opener-120` |
| Furry small Ultra in the Lens | **Fixed** | The slip's Ultra is clean (`l-open`) |
| Ledger ellipses | **Fixed** | No ellipses in `w24` to `w45` |
| Night vermilion salmon | **Fixed** | The V, ledger names and stamp are a true vermilion family on Night |
| Frisket is clip-art | **Replaced** by the owner's figure | Strong image; turn is flat; polite line weak |
| Night Lens sheet dark on black | **Fixed** | Paper-coloured sheet on the black bed (`night-390-l0`) |
| Tissue hinge and show-through | **Partly** | Crease present; fold is flat, with no curl or contact shadow |
| Pan cut-outs halo, soft | **Fixed** | Engraved two-ink cut-outs in `w15` to `w45` |
| Index-card ruling striking text | **Fixed** | `k-open1100` |
| Scene sync (counter and row lead name) | **Fixed** | `w24`, `w27`, `w36` |
| Beam travel too small | **Fixed** | Visible per step across `w15` to `w42` |
| Tool card ends at 2°, touching the edge | **Fixed** | Dialog left 16 / right 374, transform none |
| 1440 rail over the drop cap and lens hint | **Fixed** | Vertical rail in its own gutter in all 1440 frames |
| 1440 orphan lens caption | **Fixed** | `*-1440-lens`, caption under the heading |
| Contents row highlight box | **Fixed** | Inked vermilion double rule |
| Cover plate not print-shop (gravure) | **Partly, by sound choice** | Fine screen over the crisp plate |
| Heart pan should lighten | **Not fixed** | Static across all entries |

## Signature ideas
- **Tissue-guard cover: built, nearly strong.** The invitation, the title and the lifted state now work at 390. What holds it back is the flat fold, the static tab, the scratchy fibres, the first-paint flash and the 1440 page jump.
- **Mask-off Lens with the brand figure: built and strong on Night, weaker on Paper.** The figure and the meaning slip land. The polite line and the flat turn are what keep it from being award work.
- **Mirror-type opener: built and strong.** Unchanged and clean.
- **Scene (ledger plus balance): built and strong at 1440, under-scaled at 390.**

## Verdict
**Not ready** (8 / 8 / 8 / 8 / 8). The shortest path to 9 on every metric:
1. **Two new faults.**
   - Stop the 433 px page jump on "Lift the tissue" at 1440 (`preventScroll`).
   - Hold the glow-through layers until the plate has decoded, and paint an inline placeholder of the plate under the tissue.
2. **Lens.**
   - Move the polite line to a legible 18 to 20 px printed line or slip, keeping only "Your manager:" on the mask.
   - Give the mask turn depth: an inner-shell frame at the half-turn and a cast shadow.
   - Show the slip only after the value passes 55.
   - Map small drags to a visible early lift.
3. **Tissue.**
   - A curled fold with a contact shadow, clipped to the plate.
   - The pull tab rides the free edge.
   - Finer, lower-contrast fibres with no white strands.
4. **Phone scene.** Raise the balance to about 260 to 300 px and remove the empty ground under the early ledger.
5. **Heart pan.** It cools and shrinks one step per entry.
6. **1440 cover and Kit.**
   - Full-bleed plate with the title crossing a third of it.
   - Card file at about 520 px, with the back-card copy masked.
7. **Contents.** Release the sticky dial after row VI.
