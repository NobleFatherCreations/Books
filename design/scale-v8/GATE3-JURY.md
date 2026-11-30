# The Weighing: Gate 3 jury review of the scale-v8 comps (2026-11-30)

Reviewer role: an Awwwards jury art director. This was a read-only review. The only file written is this report.

## What I looked at
- The contract in `content/scale-v2/review/GATE1-ART-DIRECTION.md` (sections 1 and 2) and the builder's `GATE2-REPORT.md`. I treated the builder's claims as unverified.
- Screenshots, opened and read. At 390, for all three comps in both themes: `first`, `grad-mid`, `lens-50`, `tool-open` and `interlude`. At 1440: `first` and `full`. On top of those: the four `_board` sheets, `opener` (A and B), 1440 `grad-mid` (all three), 1440 `lens-50` (all three), the reduced-motion scene for A, and a contact sheet of Night 390 `opener`, `grad-first`, `grad-last`, `lens-0`, `lens-100`, `lens-both`, `tool`, `tool-pressed` and `map` for all three.
- My own motion run with Playwright and Chromium, at 390x844 in Night, served locally:
  - the cover at 400 ms;
  - wheel-scrolling through the pinned scene, with frames at 150 ms (mid-transition) and 1350 ms (settled) for each of 9 steps;
  - dragging and flicking the lens;
  - pressing the tool card and catching the morph at 150 ms.
  Frames are in the scratchpad, not the repo. No console errors in any comp.
- The 1440 `full` shots are not a reliable picture of the page. Pin spacing shows up as about 4,000 px of empty ground, and the clip and develop reveals never fire in a full-page capture (B's interlude is blank, A's interlude frame is cut off). I judged layout from the per-section shots, not from `full`.

## Scores (1 to 10; the bar is 9 on every metric)

| Metric | A: Brass and Obsidian | B: Ledger and Letterpress | C: Horological and Smoked Glass |
|---|---|---|---|
| Visual Surprise | 6 | 7 | 7 |
| Typographic Drama | 7 | 8 | 7 |
| Tactile Materiality | 6 | 7 | 6 |
| Motion Craft | 6 | 6 | 7 |
| Fit to subject | 7 | 8 | 5 |

**No comp is ready.** None reaches 9 on any metric. All three are competent, well-built pages that read as a "premium editorial template with a theme applied". None is yet an art object. The common failure across all three: the hero art is a borrowed, cropped public-domain plate, not the subject itself. Below the cover, every section falls back to a centred block on flat ground: heading, paragraph, a boxed widget, then a rule. That skeleton is the same in A, B and C, and it is the template a juror recognises in two seconds.

---

## Comp A: Alchemical Brass and Chiselled Obsidian

What works:
- The Night cover at 390 and 1440. The gilt Melencolia falls into black, and the Bodoni hairlines echo the burin lines behind them.
- The engraved brass scale in the scene (grad-mid, both widths) is the best-drawn instrument of the three: fluted column, hatching, a folded letter on one pan, weights on the other.
- The ingot visibly tilts toward travel while dragged (my drag frame).

### Visual Surprise 6, changes to reach 9 (ranked)
1. **Make the scale the cover, not the hourglass.** In `first` (both themes, both widths) the Melencolia crop is dominated by the hourglass, the bell and the magic square. The scale is a sliver on the left, half hidden behind "The". The contract asked for "engraved scale fills 70% of the first screen", and at desktop for the scale anchored left at 60% with the title breaking across it. Neither was built. Either use P1 when it arrives, or put the comp's own SVG scale (the best asset in the file) on the cover at 70% height, lit by the raking-light mask, with "Weighing" sitting on its beam.
2. **Kill the dead ground in the scene and the lens.** On 1440 `grad-mid` the right 40% under the text is empty black. On 1440 `lens-50` the slab sits centred with about 220 px of empty stone on each side, and the polite line fills only two thirds of the slab. Set the scene name at display size (see Typographic Drama) and run the lens slab full-bleed edge to edge as a single carved stone band.
3. **Replace the seven flat gold rectangles** (the progress bar under the scene, grad-* at both widths) with seven engraved brass weights on a rail, the same discs as the contents map. Flat bars are the most template-like object on the page.
4. **Use one recurring stone object.** The stone texture is barely visible at 390 (it reads as flat #0E0D0C). Raise the conchoidal texture contrast so the slab, plinth and recesses read as cut stone.

### Typographic Drama 7, changes to reach 9
1. **Fix the title's two glyph defects**, visible in `first` at both widths and both themes:
   - The W sits with a visible gap, so the title reads "W eighing".
   - Bodoni Moda's g-ears at 22vw read as two stray middle dots: "eig·hing·".

   Kern W and e tight (negative tracking on that pair) and switch the g to a stylistic alternate or a different optical size, or hand-draw the g.
2. **Scale the position name up.** "unkind" in the scene is about 80 px at 1440 and about 45 px at 390, while the contract specified 120 to 220 px Bodoni. Set it at 18 to 22vw on phone and 12 to 14rem on desktop, breaking under the scale's pans.
3. **Fix the drop-cap M.** In the opener (Night 390) the left stroke vanishes into the gradient, so it reads "\I", not "M". Use a solid gilt fill with a hatched shadow, not a fading gradient.
4. **Open the leading on the Living / calibrated interlude title.** In `interlude` 390 the g of "Living" nearly touches the ascenders of "calibrated".

### Tactile Materiality 6, changes to reach 9
1. **The lens is the weakest part of the page** (`lens-50`, all four shots).
   - The "molten brass bar" is a 30 px pill with a soft glow. Make it a heavy cast ingot, at least 72 px wide with bevelled ends and a poured-metal surface, and give it a cast shadow on the stone.
   - The meaning is plain bold Literata in gold, but the contract says "engraved into the stone". Render it as V-cut letters: an inner shadow on the top edge, a highlight on the bottom edge, and a gold fill only in the cut.
2. **The Paper theme is a faded sepia photograph** (Paper `first` at 390 and 1440). The alabaster has no stone grain and the plate washes out to beige. Give Paper real alabaster veining and print the plate in full-contrast ink, not a 40% sepia. Paper is clearly weaker than Night throughout. Paper `lens-50` is a white card on beige: pure template.
3. **Make the brass plate pressable.** It reads well (`tool-open`), but `tool` and `tool-pressed` are indistinguishable at review scale. Exaggerate the screw-slot rotation (at least 45 degrees) and add a 2 px plate drop with a shadow collapse, so the press shows in a still.
4. **Fix the Night interlude**: the inverted Melencolia turns the comet into a black sun and the rainbow into a dark band. It reads as a photographic negative, ominous and wrong for "Living calibrated". Use a gilt duotone (light lines on black) built from the positive, not an inversion.

### Motion Craft 6, changes to reach 9
1. **The cover is blank black for the first 400 ms** (my frame shows only the theme toggle). Start the light pool at 0 ms, so the first frame is already lit stone.
2. **Fix the scene crossfade.** At 150 ms it double-exposes the old and new names ("unkind" over "derate"). Use a mask wipe or a vertical roll tied to the beam angle instead of an opacity crossfade.
3. **Deliver the decisive move as written.** "Each dial position drops a weight with the position's name": today unnamed weights appear and the name is set separately. Engrave the position's name on each weight as it drops, so the word itself lands in the pan.
4. **Make the tool morph a morph.** At 150 ms the View Transition is a crossfade with ghosted text. Name the plate's title and frame as shared elements, so DIAL travels and grows rather than dissolving.

### Fit 7
The instrument metaphor is right. The occult-print risk is real: the cover's Melencolia shows the magic square and the engraved word "MELENCOLIA I" (visible at 1440), which is text in the hero and alchemical symbolism the contract banned ("no symbols"). Crop it out.

### Defects seen
- **Cover title:**
  - The W gap and the g-ear dots (all `first` shots).
  - At 1440 the title runs over the hourglass and bell, and on Paper the dark letters sit on mid-grey engraving, which is muddy.
  - "MELENCOLIA I" banner text shows through the W at 1440.
- **Cover composition:** the hourglass dominates and the scale is hidden behind "The" (390).
- **Lens:**
  - Polite and meaning lines are set at different sizes, so their baselines do not align across the bar (`lens-50`, all four).
  - The ingot runs past the text block into the rule below (390).
- **Paper theme:** weaker than Night on every section.
- **Night interlude:** reads as a negative.
- **Opener:** the gold-leaf rule beside the opener is about 2 px and barely visible.
- **Contents:** the weights push their names to uneven indents (map 390).

---

## Comp B: Illuminated Courtroom Ledger and Heavy Letterpress

What works:
- The only comp whose structure carries the book's argument. The ledger in the scene leaves a record (passed rows stay inked, upcoming rows are ghosts), and the stamp prints the meaning.
- Ultra with the bitten SVG edge is the strongest type of the three.
- The Fraktur M on vermilion inside the de Bruyn ornament (`opener`) is the best initial.
- Night is as strong as Paper.

### Visual Surprise 7, changes to reach 9 (ranked)
1. **Redraw the instrument.** In `grad-mid` (all four) the "steelyard" is a thin single-line diagram:
   - The pans are trapezoid trays that read as boats.
   - The pointer and the arc under the pivot read as a smiley face or a moustache.
   - It is not a steelyard: a steelyard has unequal arms and a sliding poise.

   Redraw it as a heavy wood-engraved instrument with black-line hatching at least 2 px thick, solid black shadow masses and a real poise that slides one notch per position. Wood-engraving weight to match Ultra is the move.
2. **Make the ledger a two-column page at 390 too.** At 1440 the ledger has claim | evidence columns, which is good. At 390 it collapses to a single list (`grad-mid` 390) and loses its ledger identity. Keep two columns on phone (names in a narrow left column in small Ultra, the evidence on the right) with a vermilion vertical rule between them.
3. **Make the interlude B's own.** The interlude crops Dürer's magic square (`interlude`, both themes). It is A's source image, and the contract assigned graduated weights to Movement III. Use P3 subject 3 when it arrives. Until then use the de Bruyn frame around a ledger-weight drawing, not a borrowed Melencolia square with photo corners.
4. **Rework the cover at 1440.** The buttons float alone at the far right, about 300 px from the lede (`first` 1440, both themes). Set Begin and Contents under the lede on the column, and let the Moreau plate run full bleed with the title overprinting its bottom edge, as a press sheet would.

### Typographic Drama 8, changes to reach 9
1. **Fix the title clash on the open card.** In `tool-open` (390, both themes) the vermilion header rule strikes through the top of "DIAL". Drop the title below the rule.
2. **Fix the fitted scene name at 390.** It runs to 755 of 780 px, leaving a 25 px right margin against a 92 px left margin (`grad-mid` 390). Fit it to the column with matching margins.
3. **Fix "inconsiderate abusive".** In the open card the two-column list sets them touching, with no gap: "inconsiderateabusive". Add a column gap of at least 24 px, or set the list in one column.
4. **Reduce the bite on small Ultra.** The SVG displacement on small Ultra (ledger names at about 14 px, `grad-mid` 1440) makes it furry. Scale the impression with font size; keep the bite above 40 px only.

### Tactile Materiality 7, changes to reach 9
1. **The stamp does not read as a stamp.** In `lens-50` (390 and 1440) the handle is a brown peg with a round knob: a bottle, a chess pawn, a wooden peg. It is also opaque and 120 px wide, so it hides three words at the seam. Redraw it as a real rubber stamp seen from three-quarters: turned wooden handle, a wide rectangular mount and a red rubber die that shows the mirrored text. Shrink the footprint over the text to under 48 px by angling it.
2. **Keep the stamp inside the frame at its resting positions.** At lens-0, lens-100 and after a flick it hangs half outside the bordered box (my rest frame, and contact sheet `lens-0`). Clamp it or widen the box padding.
3. **Make the print darken visibly.** Show it with a pressure meter or a clear second impression: at 50% the print is still pale.
4. **One pin, not two.** The index card shows both a punched eyelet and a red pushpin (`tool`, 1440 full). Keep the eyelet and the slight fixed angle, remove the pushpin, and add a typewriter label strip. The contract said a "typed label", but the label is Ultra.
5. **Push the paper.** It is real, but the ruled red margin lines are the only ledger furniture. Add printed column heads ("Claim", "Evidence"), folio numbers and a debossed blind rule. The paper should feel bound.

### Motion Craft 6, changes to reach 9
1. **Show "letters assemble" and "picture develops" at full strength.** Neither shows in any still, and at 400 ms the cover is a blank dark page with only two rules. Begin the develop at frame 0, at 30% contrast, so there is always a picture.
2. **Fix the scene name crossfade.** At 150 ms the old and new names overlap as a double exposure. Replace it with a type-setting motion: the new name drops in letter by letter from above the column and the old one lifts out.
3. **Ink the ledger rows.** A row should fill left to right with a vermilion wipe as it is reached (a scrubbed `clip-path`), not switch from ghost to ink.
4. **Make the stamp press and lift land like rubber on paper.** On release, leave a fading ink ring.
5. **Replace the tool morph crossfade.** At 150 ms the card and the full card double-expose. Use shared-element names so the card lifts off the pin, rotates to 0 degrees and grows.

### Fit 8
The best fit. Evidence, claims and the stamp all match the book's method. The risk of looking like an olde-worlde costume is mostly held. The photo corners and the pushpin push toward scrapbook; remove both.

### Defects seen
- **Instrument:** the steelyard reads as a diagram, the pans as boats, the pivot as a smiley.
- **Stamp:** reads as a peg or bottle, hides the text at the seam, and hangs outside its frame at rest.
- **Open card:** DIAL is struck through by the header rule, and "inconsiderate" and "abusive" touch.
- **Scene name:** the fitted name is margin-imbalanced at 390.
- **Cover at 1440:**
  - The buttons are orphaned at the far right.
  - The last line of the lede ("again.") sits about 20 px above the rail.
- **Interlude:** borrowed from A's source (Melencolia).
- **Small text:** furry impression edges.

---

## Comp C: Kinetic Horological Instrument and Smoked Glass

What works:
- The real Cabrier enamel dial is the most luxurious single image.
- The two-wheel date window (05) and the "4 of 7" counter are true mechanism motion.
- Big Shoulders at display size fits a phone width cleanly.
- The contents dial (59 ticks, the hand swings to a movement) is the most useful map of the three.

### Visual Surprise 7, changes to reach 9 (ranked)
1. **The cover sells a watch, not a book about weighing people.** The first screen (all four) is a maker's dial with "CABRIER" and "LONDON" engraved in the middle, and no scale anywhere. Put the balance in the dial: replace the dial's centre with the comp's own balance escapement, or draw the blued hand as a balance beam with two pans hanging from its tips. The maker's name must go: it is text in the hero and reads as a brand advert.
2. **Take the scene out of its rounded case.** In `grad-mid` (all four) the scene sits in a rounded rectangle, so it is a card. Remove the case. Put the balance inside a circular movement plate, with the escape wheel visibly meshing with a pallet on the beam pivot. The escape wheel is now a faint saw-tooth outline behind the card that reads as a starburst badge. It must be the main object, in gilt with jewels, stepping one tooth per position.
3. **Rebuild the lens window.** The lens (`lens-50`) is a rounded card inside a rounded card with a pill button: a SaaS settings panel. Make the window a circular or crystal-shaped bezel with a domed reflection, and make "Show both" a crown button on the bezel edge.
4. **Remove the pills on the open plate.** The seven positions are rounded chips in `tool-open` (all four), a tag-UI cliché. Set them as engraved numerals and names around a dial arc on the plate.

### Typographic Drama 7, changes to reach 9
1. **Clear the title.** The blued hand and its tail ring cross "WEIGHING" between I and N, and the white jewel sits on the engine-turned rule (`first` 390, both themes). Either put the title on the dial in a deliberate lock-up (the letters as hour markers) or keep the hand clear of it.
2. **Contrast the condensed caps.** They are monumental but monotone. Every heading (THE GRADIENT, UNKIND, READ THE LINE, CONTENTS) is the same face, weight and treatment. Add one counterpoint: engraved-dial numerals in a Didone for every number, or the position name set around an arc on the wheel.
3. **Fix the counter box.** The "4" in its bordered box crowds the U of UNKIND (`grad-mid` 390). Give it 16 px clearance, and set the counter on the wheel, not in a box.

### Tactile Materiality 6, changes to reach 9
1. **Give the instrument hatching.** The balance (`grad-mid`, all four) is flat gilt gradient fill with no hatching. It looks like vector clip-art, machined rather than engraved. The weights are blue spools that read as batteries. Add engine-turned hatching to the column and base, jewel settings with real bezels, and polished steel weights shaped like watch-screw heads.
2. **Contain the pans.** On 1440 `grad-mid` both pans poke outside the glass case: left pan rim at x 67 against the case edge at 71, right at 775 against 771.
3. **The loupe reads as a search icon.** A circle with a handle (`lens-50`, all four) is the universal "search" glyph, and the magnified layer inside is garbled: clipped glyph tops ("-ipe-"), lines that do not register with the text outside. Use a watchmaker's loupe (a short black cylinder with a knurled ring, no handle). Magnify only the meaning layer, with the lines registered to the surrounding baseline.
4. **Fix Paper's lens recess.** It is a dull grey box (`lens-50` Paper), and Paper overall reads as off-white UI. Use enamel white with a real enamel gloss gradient and a guilloché ring field.
5. **Calm the guilloché on the open plate.** It reads as corrugated card and fights the body text (`tool-open`). Reduce the line contrast by half and confine it to a border band and the centre rosette.

### Motion Craft 7, changes to reach 9
1. **Mesh the escape wheel.** It is invisible as motion: it steps, but behind a card at low contrast. Bring it forward, with a pallet fork that visibly locks and unlocks each tooth and a ruby on each pallet.
2. **Fix the scene text overlap.** At 150 ms the scene crossfade overlaps the old and new body text ("friends on your anniversary without" under "She called you…"). Roll the body copy like the counter instead.
3. **Make the iris read.** At 400 ms the cover is black with a 10 px dot. Open from a visible ring (a 120 px bezel) so the first frame already shows the crystal.
4. **Keep the loupe on the text at rest.** At both ends of travel it hangs half off the window, over empty glass (contact sheet `lens-0`, `lens-100`, and my rest frame). Clamp it so the rim's centre stays over the text.
5. **Make the tool morph mechanical.** At 150 ms it is a crossfade. Open the plate like a caseback hinging open.

### Fit 5
Gate 1 warned that this would feel like a luxury watch advert, and it does: a maker's dial, pill buttons and blued glow. Measurement fits the book's argument, but nothing on the page says "people" or "manipulation". The interlude crops Dürer's dividers and a hand, which on Night inverts to an unreadable smudge (`interlude` Night) and has nothing to do with the watch world.

### Defects seen
- **Cover:**
  - The hand crosses the title.
  - The jewel sits on the rule.
  - "CABRIER" and "LONDON" are visible in the hero.
  - The dial image is soft at 1440.
- **Scene:**
  - The pans poke outside the case (1440).
  - The escape wheel reads as a starburst.
  - The weights read as batteries.
  - The "4" box crowds UNKIND.
- **Loupe:** reads as a search icon, the magnified text is garbled and clipped, and it hangs off the window at both ends.
- **Open plate:** pills on the plate; nested rounded cards in the lens.
- **Interlude:** the Night version is an unreadable smudge, and the lede's last line touches the rail (`interlude` 390).
- **Paper theme:** reads as a product UI, and the lens recess is dull grey.

---

## Technique ledger reconciliation

Key: **Built (shot)** means built and visible in the named shot. **Weak** means built but not visible or weak. **Not built** means not built. **n/a** means not assigned to that direction.

### Section 1: ideas table

| Idea | A | B | C |
|---|---|---|---|
| Real engraving leads the first screen at full bleed | Built (`first`, all), but the plate shows the hourglass, not a scale, and the engraved "MELENCOLIA" text is visible | Built (`first`), but inset with a left margin and taking about 55% of the screen, not full bleed | Weak: the Cabrier dial is a photographed enamel object, not an engraving, and is not full bleed |
| Scale scene pinned, scrubbed and snapping to seven positions | Built (`grad-first`, `grad-mid`, `grad-last`; snap confirmed in my scroll run): beam tips | Built (`grad-mid`): ledger rows fill; two columns only at 1440 | Weak (`grad-mid`): escapement steps, but the wheel is faint behind the card |
| Lens as clip-path comparison with spring and momentum | Built (`lens-0`, `lens-50`, `lens-100`; tilt and spring confirmed in my drag run): the brass bar is a thin pill, not molten | Built (`lens-50`): the rubber stamp reads as a peg | Built (`lens-50`): the loupe reads as a search icon, and the magnification is garbled |
| Picture develops | n/a | Weak: final state only in shots; the cover is blank at 400 ms | n/a |
| Iris opens | n/a | n/a | Weak: a 10 px dot at 400 ms in my run; no shot shows it |
| Letters assemble | n/a | Weak: final state only | n/a |
| Line carries colour | Weak: the gold-leaf rule in `opener` is about 2 px | Weak: only a cover rule wipe; no ink rule fills while reading | n/a |
| Counter rolls | n/a | n/a | Built (`opener` 05 date window; `grad-mid` "4 of 7") |
| Letter physics (words drop onto a pan) | Weak: unnamed weights drop; the word does not land in the pan | n/a | n/a |
| Fixed hero object | Built (`grad-*`) | n/a | Built (`grad-*`), boxed in a card |
| `@property` animated metal sheen | Weak: the brass plate (`tool`) shows no sheen difference across stills | n/a | Built (`tool`, `tool-open`): the guilloché sheen reads as a sunburst |
| SVG displacement (ink impression, deboss) | n/a | Built (`first` and `lens-50` bitten Ultra; pitted print) | n/a |
| One WebGL effect | Not built (optional) | n/a | Not built (optional) |
| View Transition morph: tool card opens into its plate | Weak: `tool-open` shows the end state; at 150 ms it is a crossfade | Weak: same, with a double exposure | Weak: same |
| Press scale 0.97 and a pressed state | Weak: `tool` and `tool-pressed` are indistinguishable at review scale | Weak: indistinguishable | Weak: indistinguishable |

### Section 2: per-direction treatments

| Treatment | Status, with shot |
|---|---|
| **A, cover layout:** scale fills 70% of the screen; desktop 60/40 with the title breaking across the scale | **Not built.** `first` 390 and 1440 show the Melencolia hourglass with the title over it. |
| **A, decisive move:** scale fixed while the chapter passes; each position drops a named weight; beam settles on a damped spring | **Weak.** Fixed scale, weight drops and settle are built (`grad-*`, my scroll frames). The weight carries no name, and the name is separate type. |
| **A, lens:** molten brass bar that tilts 3 to 5 degrees; plain meaning engraved in the stone | Bar and tilt: **Built** (my drag frame). Molten look: **Weak**. Engraved-in-stone meaning: **Not built** (plain bold gold text, `lens-50`). |
| **A, tool card:** brass plate, four screws that turn on press, sheen | Plate and screws: **Built** (`tool`, `tool-open`). Screw turn and sheen: **Weak** (not visible in stills). |
| **A, drop-cap:** gilt initial in an engraved square; gold-leaf rule fills | Square: **Built** (`opener`), but the M is illegible. Rule: **Weak**. |
| **B, decisive move:** rubber-stamp lens; impression darkens with pressure and time | Stamp and print: **Built** (`lens-50`), but the stamp object is wrong. Darkening: **Weak** (pale at 50%). |
| **B, scene:** ledger page, seven rows inked one at a time, snapping | **Built** (`grad-mid`, my scroll frames). Rows switch state rather than ink in. |
| **B, layout:** claim and evidence columns | **Built** at 1440 (`grad-mid` 1440). **Not built** at 390. |
| **B, tool card:** punched index card, typed label, fixed angle, 2 px lift, press flat | Card, eyelet and angle: **Built** (`tool`). Typed label: **Not built** (set in Ultra). An extra pushpin was added. |
| **B, drop-cap:** illuminated initial with filigree (Master ES / de Bruyn) | **Built** (`opener`). The best of the three. |
| **C, decisive move:** iris opens on the cover; seven positions on a toothed wheel advancing one tooth per position, stepped | Iris: **Weak** (motion only, no shot). Stepped wheel: **Weak** (faint, behind a card). Positions sitting on the wheel's teeth: **Not built**. |
| **C, lens:** smoked-glass loupe that clears and magnifies; refraction edge | **Built** (`lens-50`). Magnification is garbled, the refraction edge reads as a plain rim, and the object reads as a search icon. |
| **C, tool card:** engine-turned guilloché plate with a jewel; sheen on scroll | **Built** (`tool-open`), undermined by pill chips. |
| **C, drop-cap** | Not specified in Gate 1. The builder added a blued-enamel M in a medal (`opener`), which reads as a badge. |

---

## Verdict

- **Strongest overall: B.** It is the only comp whose structure says something about the book: a record of claims against evidence, and meaning revealed by an act of stamping. It also has the best type and the best initial, and its two themes are equally strong. Its failures are fixable drawing problems (the instrument and the stamp), not concept problems.
- **Ready: none.** No metric reaches 9 in any comp. Highest single scores: B on Typographic Drama and Fit (8).

### What a combined best version should take
Combining helps only if B stays the spine and the others lend objects, not styles. Mixing palettes or display faces would be muddier.

1. **From B:** the concept, Ultra with the bitten impression, Crimson Pro, the real paper, the Fraktur initial in the de Bruyn ornament, and the inked ledger scene.
2. **From A:** the drawing standard of the scale (hatching density, fluted column, the letter and the weights). Redraw it in B's ink, not brass, as a heavy wood-engraved instrument hanging over the ledger. Also take A's lens tilt-toward-travel physics.
3. **From C:** stepped mechanism motion only. Take the date-wheel counter (as a ledger folio counter: "Entry 4 of 7"), the stepped (not smooth) advance of the scene, and the contents map with the hand swinging to a movement (as a ledger dial or a tally wheel). Do not take C's glass, blue, pills or watch imagery.

### For the combined version to reach 9 it must also
- open on a cover where the subject (a scale weighing a letter) is the image, not a borrowed workshop crop;
- replace every remaining opacity crossfade (scene names, tool morph) with a print-shop verb: set, press, ink or lift;
- break the shared heading / paragraph / boxed-widget skeleton in at least the lens and the interlude, so each section has its own composition.
