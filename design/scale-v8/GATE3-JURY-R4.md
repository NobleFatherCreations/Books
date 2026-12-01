# The Weighing: Gate 3 jury, round 4 (2026-12-01)

Reviewer role: Awwwards jury art director. This was a read-only review, and this file is the only thing written. I treated the builder's "Round 4 fixes" claims in `FINAL-COMP-REPORT.md` as unverified and checked each one myself. The owner's fedora figure with the porcelain mask, and the cover painting, are fixed choices, so I judged only how they are executed.

## What I looked at
- Both phone boards (`_board-final-phone-{paper,night}.jpg`), plus the builder's `final-*` and `proof4-*` frames.
- My own Playwright run on Chromium, serving `design/scale-v8` from my own local server. Frames are in `/tmp/jr4/`.
  - **390x844 at 2x, both themes:**
    - Cover at 0, 100, 300, 800 and 1500 ms, once with every image delayed 900 ms and once with every image blocked (`*-slow-c*`, `*-block-c*`).
    - Tissue dragged by real mouse in 20 steps, with frames at 25%, 50% and 75%, at 100 ms after release and at rest. Then "Lower" by click, and lift by real touch `tap()` in a `hasTouch` and `isMobile` context (`tap140`, `tap-up`).
    - The scene by real wheel steps of 120 px: entries 1, 4 and 7, and 90 ms and 240 ms into the step from entry 3 to 4.
    - The mask by real drag (`L*` frames):
      - Forward to 10%, 50% and 60% of the stage width, then release.
      - Back from 60% to 30% and to 5%, then release.
      - A 70 px flick right and a 70 px flick left.
      - The arrow keys.
    - The card: pressed for 150 ms, 120 ms after release, and open. Then Escape.
    - The interlude.
    - Contents by wheel to the end of the page (`m0` to `m6`, `mend`).
    - Theme switch from the Lens (`ts150`, `ts-settled`), then the cover in the new theme.
  - **Reduced motion, both themes:** cover and Lens.
  - **1440x900, both themes:**
    - Cover.
    - "Lift the tissue" clicked with `locator.click()`, with a frame at 250 ms and one settled.
    - Scene entry 4, the Lens and the Kit.
- **Automated results:**
  - 0 page errors, 0 console errors and 0 requests to any non-local host, in both themes.
  - Horizontal overflow 0 px over a full scroll at 390.
  - `scrollY` after the drag lift was 0. After the touch tap it was 0. At 1440 it went 0 → 0 on the click in both themes. **The 433 px jump is gone.**
  - The card dialog opens at left 16, right 374, transform `none`.
  - Mask values:

    | Action | Value |
    |---|---|
    | Drag forward 10% | 7 |
    | Drag forward 50% | 47 |
    | Drag forward 60% | 57 |
    | Release | 100 |
    | Drag back to 30% | 76 |
    | Drag back to 5% | 51 |
    | Release after drag back | **100** (springs back open) |
    | Flick left | 0 |
    | Arrow key | 10 |

## Scores (phone weighted most; the bar is 9 on every metric)

| Metric | R1 | R2 | R3 | **R4** |
|---|---|---|---|---|
| Visual Surprise | 7 | 7 | 8 | **9** |
| Typographic Drama | 8 | 8 | 8 | **8** |
| Tactile Materiality | 7 | 7 | 8 | **8** |
| Motion Craft | 6 | 6 | 8 | **8** |
| Fit to subject | 8 | 8 | 8 | **9** |

**Not ready, but close.** This is the strongest round so far:
- Both round-3 faults are fixed, and I reproduced each fix under harder conditions than the builder used.
- The cooling heart turns the scene into the book's argument. The heart goes from a red, lit heart at entry 1 to a small grey ash heart at entry 7, while the evidence pan fills and sinks (`night-s1` vs `night-s7`). This is the best idea on the page now.
- The Lens has become award work at rest. The polite line sits on a pinned slip at about 19 px. The mask is a real shell with an inner face. The Paper figure is a clean duotone with no moiré.

What keeps three metrics at 8:
- **The tissue fold** is still a horizontal roller blind, not a lifted sheet.
- **Rest-state text collisions on the phone:** the ledger window cuts a row in half at entry 7, and the contents dial cuts row VI.
- **The mask:**
  - Its edge-on shell slices through the meaning slip's text on every turn.
  - Its drag travel is longer than the stage, so a long drag back springs it open again.
  - The meaning slip goes straight back on when the drag back is released.

---

## Visual Surprise: 9 (passes)
- **Phone:** the cover with the placeholder and the corner lift, the cooling-heart scale, the Lens and the mirror interlude together make a page with three real moments.
- **1440 cover: still the weakest frame.** It does not pull the score below 9, because the phone is weighted most.
  - The plate bleeds right and to the top, but it stops at y≈825 of 900, so it is not full height. The "Lift the tissue" tab hangs below it on blank paper.
  - The lower-left quadrant, about 600x300 px under the buttons, is empty paper (`paper-1440-c`).
  - Fix: run the plate the full 900 px, and anchor the lede and buttons to the bottom of the left column so the type spans the height.

## Typographic Drama: 8 → 9 (ranked by impact)
1. **Ledger window clips a row at rest, 390, both themes, entry 7** (`night-s7`).
   - The previous row ("unkind" / "She called you 'getting chunky' at…") is cut horizontally right under the Claim/Evidence header rule.
   - Half a line of red Ultra and half a line of Crimson show, and it reads as a collision with the header.
   - The "soft top edge" is not soft at this size.
   - Fix (pick one):
     - Snap the window offset to whole rows, so the previous entry shows only its last full line or is hidden.
     - Use a 32 px or taller fade mask from the header rule down, on both the claim and evidence columns.
2. **Contents dial covers row VI, 390, both themes** (`night-m2`).
   - As row VI rises under the sticky dial, the title "Living calibrated" vanishes under the dial's opaque plate. Only a cut-off "VI" stub and the tally remain under the double rule.
   - The release is correct (`mend`: the dial scrolls away), but the last row is the one a reader is looking for.
   - Fix (pick one):
     - End the sticky wrapper one row earlier, so the dial releases as row VI reaches the dial's bottom.
     - Give the dial a 24 px fade at its bottom edge, so rows pass under it rather than being guillotined.
3. **1440 scene name.** It still spans only the ledger column, about 460 px of a 1440 field (`night-1440-s4`). The builder lists this as not done. Fit the name across both columns over the beam, as the 390 opener does, or at least double its size.
4. **1440 ledger: "inconsiderate" touches the column rule.** The word ends at x≈1010 and the rule is at x≈1013 (`night-1440-s4`). Widen the claim column by 24 px, or step the Ultra size down one notch at 1440.

## Tactile Materiality: 8 → 9
1. **Tissue fold, 390, both themes. This is the hero gesture and the biggest remaining gap.**
   - What is better since round 3:
     - It is clipped to the plate.
     - It has a contact shadow and a crown highlight.
     - The tab rides the free edge.
     - The glassine fibres are fixed.
   - What is still wrong:
     - The fold line is a perfectly horizontal straight edge running the plate's full width at every frame (`paper-t50`, `night-t25`).
     - The flap's underside reads as a flat grey band. On Night it is a cold grey bar that matches no material on the page.
     - It moves like a window blind being raised, not a hand lifting a tissue by its corner.
   - Fix:
     - **Tilt the fold axis.** Drive it from the pointer, so a drag that starts right of centre lifts the right corner first. The fold line runs diagonally, about 8 to 20° depending on pointer x, and settles horizontal only near 100%.
     - **Shade the underside warm.** Use a glassine gradient with the plate's colour bleeding through at about 30%, light near the crease and darker at the edge.
     - **Round the crease.** Add a 6 to 10 px soft roll highlight on the crease instead of a flat bar.
2. **Cover plate line screen, 390.**
   - The plate's CSS 45° line screen shows as coarse diagonal stripes about 3 css px apart, across the lamp, the arms and the column (`/tmp/jr4/_glass.png`).
   - It is the same fault that was fixed on the figure, left on the cover (listed as not done).
   - Fix: halve the pitch to 1.5 px or less, drop its contrast by half, or replace it with the figure's stochastic grain.
3. **Mask rim.** The stacked rim slices read as a stack of cards edge-on (`night-Lb5`: about 6 visible plates). This is acceptable at speed. If time allows, blur the slices 0.5 px or draw the rim as one gradient strip.
4. **Paper speckle.** Isolated dark marks in the paper texture read as stray pen ticks, not grain:
   - a "⌒" under the Lens grip;
   - a "\\" tick under the 390 cover plate;
   - one at the left of the 390 scene base.
   They show at 390 in both themes (`paper-s4` at about (95,570) and (215,1145) device px). Retouch the 3 or 4 darkest specks out of the paper tile.

## Motion Craft: 8 → 9
1. **Mask shell slices through the meaning slip, 390, both themes, every turn** (`*-L60`, `*-Lb30`, `*-Lb5`).
   - Once the slip has stamped (from 55%), the edge-on shell and its attached polite slip sit in front of the meaning slip.
   - A vertical sliver cuts the letters: "A|equest", "in|truction", "sh|w".
   - The builder admits this ("mid-turn overlap"), but it happens on every open and close, not as a stray frame.
   - Fix (pick one):
     - Swing the shell outward (translateX -40 to -60 px and Z toward the viewer) so its arc clears the slip's left edge.
     - Keep the slip unstamped until the shell has passed 120°, at about 70% of value.
     - Fade the polite slip out completely before 50%.
2. **Drag travel and close threshold.**
   - **Travel.** 100 points of value takes about 363 px at 390, and the stage is 346 px. Dragging back across 55% of the plate gives 51, and the mask then springs back open on release.
   - **Hysteresis.** Use a direction-aware threshold: when closing from 100, release under 75 closes; when opening from 0, release over 25 opens. Flicks already work (left flick → 0) and can stay as they are.
3. **Tissue: the roller-blind motion** (Tactile 1). A diagonal, pointer-driven fold axis is the motion fix as much as the material one.
4. **Evidence pan hits the plinth at entry 7, 390, both themes** (`night-s7`, `paper-s7`). The sunk right pan's bowl overlaps the bottom step of the stand base at about x 580 to 600 device px. Limit the beam's last step so the pan clears the base by 8 px or more, or narrow the base steps.
5. **What works, and should not be touched:**
   - **Load:**
     - With images throttled or blocked, the placeholder plate is there at 0 ms. No disc and no stencil (`*-slow-c0`, `*-block-c*`).
     - The decoded plate arrives cleanly by 800 ms.
     - Note: the paper grain arrives with the plate. This is acceptable.
   - **Lifting the tissue:**
     - The touch tap lifts it.
     - It does not jump the page at either width.
   - **Mask:**
     - The early lift at 10% is visible.
     - The stamp past 55% has no ghosting.
   - **Card:** the press and morph land at 0° within 16 px gutters.
   - **Theme switch:** a clean wipe, with no blank Lens.
   - **Reduced motion:** clean in both themes.

## Fit to subject: 9 (passes)
- **The heart:** it cools, shrinks and rises while the evidence fills and sinks. The metaphor is finally performed, not just illustrated.
- **The Lens:** "Your manager:" over the pinned slip, the mask coming off a faceless man, and the stamped meaning together make a complete idea.
- **The evidence cut-out:** it still carries a faint ghost of the cover's chain across the papers (visible at entry 7). This is minor.

---

## Every visible defect
**Cover, 390**
- The fold is a straight horizontal blind, with a grey flap band (cold grey on Night).
- The coarse 45° line screen on the plate shows as stripes.
- The "Lift the tissue" tab at rest runs flush to the viewport's right edge, so its right border is lost. This is minor.
- Stray dark specks in the paper under the plate.
- With images blocked, the plate stays a blurred placeholder forever. This is an acceptable fallback.

**Cover, 1440**
- The plate is not full height: 75 px of paper below it, with the tab hanging into it.
- The lower-left quadrant is empty.

**Scene, 390**
- Entry 7: the previous ledger row is cut in half under the header rule.
- Entry 7: the right pan overlaps the plinth.
- Mid-step: the name is half-set ("u––") and the counter drum is blank. This is a moving state and acceptable.

**Scene, 1440**
- The name spans only the ledger column.
- "inconsiderate" touches the column rule.
- About 270 px of empty ground below the scale and the ledger.

**Lens, 390, both themes**
- The shell and the polite slip slice through the meaning slip's text mid-turn.
- Drag travel is longer than the stage, and a long drag back springs it open again.
- The rim reads as stacked slices edge-on.

**Contents, 390:** row VI's title is hidden under the sticky dial as it arrives.

**Paper texture:** "⌒" and "\\" specks read as pen marks at 390.

**Kit, 1440:** none. The 520 px file has name strips only on the back cards.

**Theme switch and reduced motion:** none.

---

## Round-3 reconciliation (GATE3-JURY-R3.md)

| Round-3 item | Status | My frame |
|---|---|---|
| 1440 "Lift the tissue" jumps the page 433 px | **Fixed** | `scrollY` 0 → 0 both themes; `*-1440-lift250`, `*-1440-lifted` |
| First-paint flash (glow discs, stencil) | **Fixed** | `*-slow-c0`, `*-slow-c100`, `*-block-c*` |
| Glassine fibres read as scratches | **Fixed** | `_glass.png`: no white strands. The line screen remains, listed separately |
| Tissue: flat foreshortened sheet, no contact shadow | **Partly** | Shadow, crown and clip added. The fold is still a straight horizontal blind (`*-t50`) |
| Light wedge spilling over the margin | **Fixed** | `*-t25`, `*-t75` |
| Pull tab not riding the edge | **Fixed** | `*-t50`, `*-t-up` |
| Polite line at 12 px, off the mask | **Fixed** | `paper-L10`: pinned slip, about 19 px, inside the plate |
| Mask squashes flat like a card | **Fixed** (mostly) | `*-Lb30`: a 3D shell with its inner face. The rim reads as slices |
| Slip shows under the turning mask | **Partly** | No ghost before 55%. After the stamp, the shell slices across the slip's text (`*-L60`, `*-Lb5`) |
| Small drags give almost no response | **Fixed** | `*-L10` (value 7): a visible lift and shadow gap |
| Paper Lens line screen moiré | **Fixed** | `paper-l100`: duotone, no moiré |
| Phone balance about 120 px | **Fixed** | About 213 css px measured at 390 (`paper-s4`). The builder's 255 to 265 px includes the pans' overhang. It reads as the instrument now |
| 150 px dead ground under the ledger | **Fixed** | `*-s1`, `*-s4`. New fault at entry 7 (row cut) |
| Heart pan static | **Fixed** | `_s1s7.png` |
| 1440 cover plate framed; title touches corner | **Partly** | Bleeds right and top, title crosses about 40%. Not full height; empty lower-left |
| 1440 Kit small; back text peeks | **Fixed** | `*-1440-kit` |
| 1440 scene name ledger-only | **Not** | `night-1440-s4` |
| Contents sticky dial over the colophon | **Fixed** | `mend`: the dial releases. New: row VI hidden under it on arrival (`m2`) |

## Verdict
**Not ready** (9 / 8 / 8 / 8 / 9). The shortest list to 9 on every metric, in order:
1. **Mask turn and drag.** This lifts Motion to 9.
   - Swing the shell clear of the meaning slip, or hold the stamp until the shell passes about 120°. Fade the polite slip out before 50%.
   - Make the close threshold direction-aware (75 when closing, 25 when opening), or shorten the drag travel to about 75% of the stage.
2. **Tissue fold.** This lifts Tactile and Motion.
   - A pointer-driven diagonal fold axis that settles horizontal near 100%.
   - A warm glassine underside instead of the grey band.
   - A rounded crease highlight.
3. **Phone text collisions.** This lifts Typographic to 9.
   - Whole-row snapping or a real 32 px fade on the ledger window (entry 7).
   - Release the contents dial before row VI, or fade its bottom edge.
4. **Small craft fixes.**
   - A finer or stochastic screen on the cover plate.
   - Keep the entry-7 pan clear of the plinth.
   - Retouch the 3 or 4 pen-tick specks out of the paper tile.
5. **1440 polish.** Not blocking at phone weighting, but needed for a full 9 on Typographic at desktop.
   - The scene name across both columns.
   - Widen the claim column for "inconsiderate".
   - A full-height cover plate, with the left column anchored to the bottom.

Items 1 to 3 are each about a day of work and touch no fixed choices. With them done and verified, I would expect 9 on all five.
