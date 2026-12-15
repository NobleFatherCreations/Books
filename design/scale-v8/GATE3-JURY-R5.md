# The Weighing: Gate 3 jury, round 5 (2026-12-01)

Reviewer role: Awwwards jury art director. This was a read-only review, and this file is the only thing written. I treated the builder's "Round 5 fixes" in `FINAL-COMP-REPORT.md` as unverified and checked each one myself. The owner's fedora figure with the porcelain mask, and the cover painting, are fixed choices, so I judged only how they are executed.

## What I looked at
- The builder's boards (`_board-final-phone-{paper,night}.jpg`), the `final-*` frames and the `proof5-before/after-*` pairs.
- My own Playwright run on Chromium, serving `design/scale-v8` from my own local server. Frames are in `/tmp/jr5/`.
  - **390x844 at 2x, both themes:**
    - Cover at 0, 100, 300 and 1500 ms, with every image held back 700 ms (`*-c*`).
    - Tissue grabbed at the **bottom-left corner** and dragged up and right in 20 real mouse steps, with frames at 25%, 50% and 75%, at 100 ms after release and at rest (`tL*`). Then "Lower" by click.
    - Tissue grabbed at the **bottom-right corner** and dragged up and left, released at about 36% (`tR*`).
    - The tab tapped by real touch in a `hasTouch` and `isMobile` context (`tap140`, `tapup`), and the sheet itself tapped (`tap-sheet`).
    - The scene by real wheel steps of 120 px: entries 1, 4 and 7, and 90 ms and 240 ms into the step from entry 3 to 4 (`s*`).
    - The mask by real drag:
      - Forward at 30, 45, 55, 80 and 100% of the drag track, then release (`L*`).
      - Back across the plate from 90% to 70, 50, 30 and 10% of its width, then release (`Lb*`).
      - A short drag back from open (18% of the plate).
      - A 60 px flick right from shut and a 60 px flick left from open (`Lflick-*`).
      - Arrow keys, End and Home.
    - A frame-by-frame close sequence (0, 40, 80 … 400 ms) for the flick, the Home key and a drag release, and an open sequence for End (`q-*`).
    - The card: pressed for 150 ms, 140 ms after release, and open. Then Escape (`k*`).
    - Contents by 60 px wheel steps to the end of the page. I logged row VI against the sticky dial on every step and shot every step where row VI was within 40 px of the dial (`m*`, `mend`).
    - Theme switch from the Lens (`ts150`, `ts-set`).
  - **Reduced motion, both themes:** cover, scene and Lens (`rm-*`).
  - **1440x900, both themes:**
    - Cover.
    - "Lift the tissue" clicked with `locator.click()`, with a frame at 250 ms and one settled.
    - A corner drag from each bottom corner (`D2-L`, `D2-R`).
    - Scene entries 4 and 7, the Lens and the Kit (`D-*`).
- **Automated results:**
  - 0 page errors, 0 console errors and 0 requests to any non-local host, in both themes.
  - Horizontal overflow 0 px over a full scroll at 390.
  - `scrollY` was 0 after the drag lift, 0 after the touch tap, and went 0 → 0 on the 1440 click, in both themes.
  - The card dialog opens at left 16, right 374, transform `none`.
  - Mask values (identical in both themes):

    | Action | Value |
    |---|---|
    | Drag forward to 30 / 45 / 55 / 80 / 100% of the track | 25 / 40 / 50 / 75 / 95 |
    | Release | 100 |
    | Drag back to 70 / 50 / 30 / 10% of the plate | 79 / 52 / 25 / 0 |
    | Release after the drag back | **0** |
    | Short drag back (18% of the plate), held | 82 |
    | Release after the short drag back | 100 (correct: above the 75 line) |
    | Flick right from shut | 100 |
    | Flick left from open | 0 |
    | Three right-arrow presses / End / Home | 30 / 100 / 0 |

  - Contents: row VI's top never went above the dial's bottom. The closest was row VI at top 227 under a dial bottom of 203, and after that the dial scrolled away with the row.
  - Ledger at entry 7: the window starts on the "harmful" rule. The "unkind" row sits wholly above the window and is not drawn.

## Scores (phone weighted most; the bar is 9 on every metric)

| Metric | R1 | R2 | R3 | R4 | **R5** |
|---|---|---|---|---|---|
| Visual Surprise | 7 | 7 | 8 | 9 | **9** |
| Typographic Drama | 8 | 8 | 8 | 8 | **9** |
| Tactile Materiality | 7 | 7 | 8 | 8 | **9** |
| Motion Craft | 6 | 6 | 8 | 8 | **9** |
| Fit to subject | 8 | 8 | 8 | 9 | **9** |

**Ready.** Every round-4 item on the shortest path is fixed, and I reproduced each fix under my own conditions, which were harder than the builder's in places: corner grabs from both sides, a slower drag back, a short drag back, and contents by small wheel steps.

Tactile and Motion are honest 9s, not comfortable ones:
- The tissue is still a rigid hinge, not a curl.
- On a fast close flick, the stamped meaning lingers for about two frames under the returning mask.

Neither is a fault a juror would see at speed. Both are on the polish list below, and I would fix the flick ghost before shipping, because it is small and on the most natural phone gesture.

---

## Visual Surprise: 9 (passes)
- **Phone:** the cover painting under glassine with a corner lift, the cooling-heart scale, the Lens and the mirror interlude still give the page three real moments.
- **1440 cover is no longer the weak frame.**
  - The plate runs the full 900 px and bleeds off the top, the right and the foot.
  - The title crosses into the painting.
  - The tagline, lede and buttons sit at the foot of the left column (`paper-D-cover`).
  - About 150 px of open paper remains between the title and the tagline. It reads as deliberate air, not a gap.

## Typographic Drama: 9 (passes)
- **Entry 7 ledger:** whole rows only. "harmful", "controlling" and "abusive" sit cleanly under the Claim/Evidence rule, with no half line (`*-s7`).
- **Contents:** row VI ("Living calibrated", its tally and "11 chapters") arrives whole below the dial, and the dial leaves with it (`*-m0`, `*-m2`, `*-mend`).
- **1440 scene:** the name now runs across both columns, about 850 px wide, over the beam and the head of the ledger (`*-D-s4`). "inconsiderate" is well clear of the column rule.
- **What still holds it at the low edge of 9:**
  - **Night only: a flat band under the dial.** Under the dial's double rule, the 30 px fade reads as a flat dark bar against the textured ground, and the tally of the row passing beneath ghosts through it (`night-m0`, cropped in `_zmisc.png`). Fix: build the fade from the same `--tex` ground with a mask-image gradient, not a flat colour gradient, or drop it to 16 px.
  - **Mid-step at 240 ms, the evidence text is clipped at the column's right** ("gettin", "dinner an"). This is a reveal in motion, so it is acceptable. If the reveal is a clip wipe, run it top to bottom rather than left to right, so lines appear whole.

## Tactile Materiality: 9 (passes, marginally)
- **The tissue now lifts by the corner.**
  - A grab at the bottom-left lifts that corner first, and the fold runs diagonally, higher on the grabbed side (`*-tL25`, `*-tL50`). A grab at the right mirrors it (`*-tR36`, `D2-R`).
  - The tilt eases level by about 75% (`*-tL75`).
  - The underside is a warm, translucent glassine with the plate showing through. The crease carries a lit roll.
  - The cold grey bar is gone on Night.
  - At 1440 the flap reads as real paper (`_D2.png`).
- **The plate's line screen is gone.** The grain is now fine and stochastic, with no stripes (`_zmisc.png`).
- **Paper specks:** the "⌒" under the grip and the "\\" under the plate are gone (`_zspeck.png`).
- **Entry 7 pan** clears the plinth by about 5 css px (`_zs7b.png`).
- **What still holds it at the low edge (polish, ranked):**
  1. **The fold is a hinge.** The free edge stays a straight line parallel to the crease, with no curl toward the grabbed corner. Fix: add a small extra rotation (3 to 6°) to the flap's free corner on the grabbed side while dragging, or a slight scaleX taper of the flap toward that corner, so the corner leads.
  2. **The tab covers the new underside mid-fold at 390** (`*-tL50`). It hides the best part of the material. Fix: while dragging, slide the tab toward the grab corner and shrink it to its caret only, then restore it at rest.
  3. **The mask rim still reads as stacked plates** at 45 to 55 (the stepped edge in `_zlens.png`). Fix: blur the rim slices 0.5 px, or draw the rim as one gradient strip.
  4. **Evidence cut-out** still shows a faint chain ghost across the papers on Paper (`_zs7b.png`). This is minor.

## Motion Craft: 9 (passes, marginally)
- **The mask turn no longer cuts text on a drag, open or close.**
  - Swung out, the shell turns at the plate's left edge, clear of the meaning slip, at every drag frame I took (`*-L45`, `*-L55`, `*-Lb50`).
  - The polite slip is gone before the stamp.
- **Release logic is right.**
  - A long drag back closes the mask (0).
  - A short drag back reopens it, which is correct above the 75 line.
  - Flicks project both ways.
  - The keys step by 10, and End and Home work.
  - The drag value now tracks the hand: 25 / 40 / 50 / 75 at 30 / 45 / 55 / 80% of the track.
- **Tissue:** the pointer-driven tilt follows the grab corner and settles level. The release has no jump, and the touch tap lifts it.
- **Unchanged and good:** the card press and morph land at 0° within 16 px gutters. The theme wipe is clean, and reduced motion is clean in both themes.
- **Remaining, ranked by impact:**
  1. **Flick-close ghost, 390, both themes** (`q-flickL-0`, `paper-Lflick-l60`, cropped in `_zflick.png`).
     - On a fast flick left from open, the stamped meaning slip is still at opacity 0.8 when the value has already fallen to 15.
     - For about two frames (under 40 ms):
       - the edge-on shell crosses "A request…";
       - then the returning mask's translucent polite slip double-exposes over the fading meaning ("Totally up to you" across "…on paper, an / in practice").
     - Drag releases and the Home key are clean, because the slip is already at 0 by then.
     - Fix: drive the meaning slip's opacity from the live value every frame, and drop its CSS opacity transition on close. Or snap it to 0 the instant a close is projected, before the shell moves.
  2. **The shell leaves the plate mid-turn** (`*-L45`, `*-L55`). It passes over the cream mat and into the dark margin by about 8 css px. It reads almost as a break-out, but it is less centred than it could be. Fix: reduce the outward swing from 24% to about 18% of the shell's width. The slip clearance has room for this.
  3. **The tissue hinge** (Tactile 1). A leading corner is the motion fix too.

## Fit to subject: 9 (passes)
- **The heart:** it cools, shrinks and rises while the evidence fills and sinks. Entry 7 now shows a grey ash heart over a heaped, sunk pan, with nothing colliding.
- **The Lens:** "Your manager:" on the pinned slip, the mask coming off a faceless man, and the stamped meaning that never collides with the shell together say what the section says.
- **The tissue:** lifting it by the corner is the right gesture for "look under the surface".

---

## Every visible defect
**Cover, 390**
- Mid-fold, the tab covers most of the flap's underside band (`*-tL50`).
- The fold is a straight hinge, with no corner curl.
- At rest, the "Lift the tissue" tab still runs flush to the viewport's right edge, so its right border is lost. This is minor and carried over from round 4.
- With images held back 700 ms, the placeholder plate carries the 0, 100 and 300 ms frames cleanly, with no discs and no stencil.

**Cover, 1440**
- About 150 px of open paper between the title and the tagline. Acceptable.

**Scene, 390**
- The right pan sits about 5 css px from the viewport's right edge at entries 1 and 7, against a 16 px gutter elsewhere. This is minor.
- Mid-step, the name is half-set ("rate", "erate") and the evidence lines are clipped at the right. These are moving states and acceptable.

**Scene, 1440**
- About 180 px of empty ground under the scale. Not blocking.

**Lens, 390, both themes**
- On a flick close: a two-frame ghost, with the shell over the meaning slip and the polite slip double-exposed over it.
- Mid-turn, the shell overhangs the plate's mat by about 8 px.
- The rim reads as stacked slices edge-on.

**Contents, 390, Night:** the fade under the dial reads as a flat bar, with the passing row's tally ghosting through.

**Evidence cut-out (Paper):** a faint chain ghost.

**Kit, theme switch, reduced motion, 1440 Lens:** none.

---

## Round-4 reconciliation (GATE3-JURY-R4.md)

| Round-4 item | Status | My frame |
|---|---|---|
| Mask shell slices through the meaning slip every turn | **Fixed** (on drag, keys and slow release). A two-frame ghost remains on a fast flick close | `*-L55`, `*-Lb50`, `_zlens.png`; ghost in `_zflick.png`, `q-flickL-0` |
| Polite slip should fade before 50% | **Fixed** | `*-L45` (gone), `q-end-0` |
| Drag travel longer than the stage; a long drag back springs open | **Fixed** | Back drag 79/52/25/0, release 0. Forward 25/40/50/75 |
| Direction-aware threshold (75 closing, 25 opening) | **Fixed** | Short back drag 82 → 100. Right-corner tissue drag released at about 36% → lifts |
| Tissue: horizontal roller blind | **Fixed** (tilted, pointer-driven, settles level). Still a hinge, not a curl | `*-tL25`, `*-tL50`, `*-tR36`, `D2-L`, `D2-R` |
| Tissue: grey flap underside (cold on Night) | **Fixed** | `_ztis.jpg` (Night flap warm and translucent) |
| Tissue: rounded crease | **Fixed** | `_ztis.jpg`, `_D2.png` |
| Ledger window cuts a row at entry 7 | **Fixed** | `*-s7`; geometry log |
| Contents dial covers row VI | **Fixed**. New: a flat fade band on Night | `*-m0`, `*-m2`, `*-mend`, `_zmisc.png` |
| 1440 scene name ledger-only | **Fixed** | `*-D-s4` |
| 1440 "inconsiderate" touches the rule | **Fixed** | `*-D-s4` |
| Cover plate 45° line screen | **Fixed** | `_zmisc.png` |
| Entry 7 pan hits the plinth | **Fixed** (about 5 css px clear) | `_zs7b.png` |
| Paper speck "pen ticks" | **Fixed** | `_zspeck.png` |
| 1440 cover not full height; empty lower-left | **Fixed** | `*-D-cover` |
| Mask rim reads as stacked slices | **Not** (it was optional) | `_zlens.png` |
| Tab flush to the viewport's right edge at rest | **Not** (minor) | `*-c1500` |
| Evidence cut-out chain ghost | **Not** (minor) | `_zs7b.png` |

## Verdict
**Ready: 9 / 9 / 9 / 9 / 9.**

Polish before ship, in order. None of it touches the fixed choices, and none of it changes a score unless it regresses something:
1. Drive the meaning slip's opacity from the live mask value, so a flick close cannot ghost.
2. Move the tab off the flap's underside while dragging the tissue, and give the grabbed corner a slight lead so the fold curls rather than hinges.
3. Build the Night dial fade from the textured ground, not a flat gradient.
4. Pull the shell's outward swing in from 24% to about 18%, soften the rim slices, and inset the cover tab 8 px from the right edge.
