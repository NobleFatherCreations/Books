# At Will: Gate 3 critic, round 14 build (2026-12-16)

Reviewer stance: Awwwards jury, with the reader in mind: a frightened worker on a cracked phone.
What I opened: all 18 `-first` shots in `shots/v14/`. The `-full` shots for chapter (390 light and dark, 1440 light), index (390 light) and contents (390 light) I cut into strips and read section by section. All five motion strips in `shots/r14/motion/`. The title-art contact sheet. I read `skin.py` only to check how the recall targets are built and to look up the palette.

## Scores

| Category | r13 | r14 | Change |
| --- | --- | --- | --- |
| Visual Surprise | 8.0 | **8.4** | +0.4 |
| Typographic Drama | 8.4 | **8.5** | +0.1 |
| Tactile Materiality | 8.8 | **9.0** | +0.2 |
| Motion Craft | 7.6 | **7.8** | +0.2 |

### Visual Surprise: 8.4
The role sheets finally break the run of identical sheets. In `chapter-390-light-full` the canary story copy with its ruled lines, dog-ear and crooked "Made up. You've worked with them." stamp, the ledger decoder (double rules and a wavy "query" underline under "They say"), and the torn Try-this slip with its hand-ticked box each look like a different object you could pick up. The Part VI divider tab (seen in `05-escape-hint` strip) and the Next / Related cards in pink, green and blue stock are welcome too. What holds it back:
- At 1440 the chapter body is still one centred column of the same sheet repeated. The right third of the desk is empty pink once the margin card scrolls away (`chapter-1440-light-full` strips 01–02).
- The contents page at 1440 (`contents-1440-light-first`) leaves the right half of the desk bare. Its "Filed under / At Will" column is a near-empty field.
- In dark mode the role sheets collapse back to sameness (below).

### Typographic Drama: 8.5
Still the strongest single moment: the condensed ultramarine heads with their offset blue shadow, plus the typed question in the monospace hand. Examples are "Being managed out" spanning the full form at 1440 and "If you're not safe at work" stacked huge at 1440. Section heads now step up properly ("Why wouldn't they just fire me?").
- The captions are serif italic and in one order now, which is right. But "Your question, in your words", "Filed under" and "Subject" still measure about 11px in every first shot. The r13 brief asked for 12–13px. They read as fine print, not as form fields.
- The phone hero `index-360-light-first` still sets "At Will" at a modest size inside a card. The 1440 cover has more presence than the phone cover, and the phone is where this book is actually read.
- The Updates block on the phone (`index-390-light-full`, strip c2) is squeezed into a column of 3–4 words per line beside the cover thumbnail. It is the worst rag on the site.

### Tactile Materiality: 9.0
This is the round's win. The pressure-tapered pen marks finally read as ink: the underlines under "Your work walks away." and "It punishes a protected leave." taper and overshoot like a ballpoint, and the oval around "The two-minute version" looks drawn. Other strong objects: the photographed paper clip on the title print, the inked postmark on the short answer, the torn zig-zag footer slip, and the folder tabs with "PART II" rubber stamps on each Part's stock. The 73-image title sheet works as a set: the same desk, the same light, each Part's stock, and objects chosen per chapter (barcode receipt for algorithmic management, a box packed for leaving).
- The carbon-paper dark theme (`chapter-1440-dark-first`, `chapter-390-dark-full`) reads more like rippled water or clouds than waxy carbon. The sheen is a soft horizontal mottle at the same scale everywhere, with no rub direction and no transferred ghost marks.
- The steel staple on the short answer is still only a grey dash at phone size, in both themes.
- The foot cover thumbnail beside Updates is still the off-world sci-fi clock artwork that r13 flagged.

### Motion Craft: 7.8
- **Keep a copy** (`04-keep-a-copy-light`): the best motion in the book. A carbon-blue copy drops out from under the slip, skews, and gets a date stamp ("Your copy, December 16, 2026"). It has one flaw: the first reveal frame shows a hard-clipped half copy over a blank white band before the sheet settles. That is the same "hard band" r13 complained about in the page turn.
- **Recall tissue** (`02-recall-tissue-dark`): the answer box opens, and for one frame there is an empty, grown card before the text fades up. The tissue lift itself is barely visible. It reads as "content fades in", not "tissue lifts".
- **Page turn** (`03-page-turn-light`): one skewed lift frame, then a hard cut to the next chapter. It does not read as a turn.
- **Load** (`01-load-and-ink-light`): it opens on a white frame with grey side bars (a flash before the stock paints). Then the postmark stamps in over about 3 frames, which is nice. At strip scale the ink draw-on while scrolling is not visible, so I cannot credit it.
- **Escape hint** (`05-escape-hint-light`): a tiny red tag "Press Escape again to leave" sits above Leave, over the short-answer text. It is functional, but small and it collides with content.

## Floors

- **Contrast: PASS.** I sampled pixels from the screenshots, and every sample passes with margin. In light mode, body navy on the white top copy is about 12:1 and the italic caption ink is about 8:1. In dark mode, cream on carbon is about 9:1 and the danger notice is about 13:1. Watch: the dark carbon mottle varies the background behind small captions; the worst point I sampled was still above 8:1.
- **Touch targets: PASS.** The dock buttons are about 56px tall. "Copy" and "Discreet mode" meet 44px. In the recall list the small "Show" chip is only about 30px tall, but the whole `summary` row is the control, so it passes. A reader may still aim at the chip; see idea 6.
- **Nothing broken at narrow widths: MOSTLY.** No overflow at 360/390. One real layout fault: the phone Updates block (3–4 words a line beside the cover thumbnail).
- **Cracked-phone test: PASS at 360 on the index and safety pages, partial elsewhere.**
  - `index-360-light-first` and `index-360-dark-first`: 911, 988 and "If you're not safe at work" sit inside a red-ruled notice, and Leave is bottom-left. Both are in the first screen.
  - `safety-390-*-first`: the 911 and 988 buttons are huge and immediate, and the page is art-light. Excellent.
  - Chapter first screens show Leave and Help but no number. The danger line is in the legal note under the short answer and in the footer. That is acceptable with Help one tap away.
  - **The 1440 index first screen has no danger line at all.** The cover photograph fills the viewport and the red notice is below the fold. Desktop readers at work are exactly the ones who need it.

## What got worse this round

1. **Dark mode lost the role sheets.** The canary story copy becomes the same navy with faint rules. The Next / Related cards lose their pink, green and blue stock and keep only a thin left tick (`chapter-390-dark-full` c0–c2). The light theme's new variety disappears at night.
2. **The doodle over "Is being managed out illegal?" reads as "✓ –",** a tick plus a stray dash. That is the same typo-look r13 flagged for "*-".
3. **The 1440 index first screen no longer shows the danger line** (see floors).
4. **The load now flashes white and grey** before the stock appears (`01` strip, first frame).
5. **The carbon sheen is a uniform mottle** across every dark sheet and the head. It reads as a texture filter, not a material.

## Ideas to reach 10 (all CSS/HTML-level, offline, no libraries; the safety contract and Discreet mode are untouched)

### Visual Surprise → 10
1. **Use the empty desk at 1440.** Make the margin card `position:sticky; top:96px` so it rides beside the reading column through the chapter. Below it, park the chapter's title photograph a second time as a loose print at `rotate(2deg)`, with the clip on it, under `@media (min-width:1200px)`. The right third is never empty pink again.
2. **Give the 1440 contents page a desk spread.** At `min-width:1200px`, lay the eight Part folders in two columns (`grid-template-columns:1fr 1fr`, folders as staggered `translate` offsets of 0, 24 and 48px so the tabs fan). Put the head's empty "Filed under" field to work as a contents summary ("83 chapters, 8 parts"), set in the typed face.
3. **Carry the role sheets into dark.**
   - Story: `background:#2a2a14` with canary rules at `rgba(247,230,140,.14)` and a canary left rule. In carbon terms it becomes the yellow carbon copy.
   - Next / Related cards: keep their stock as a 6px top band plus a 10% tint, e.g. `background:color-mix(in srgb,var(--stock) 12%,var(--sheet))`.
   - Ledger: keep its double rules in cream.

### Typographic Drama → 10
4. **Make captions field labels, not footnotes.** Set "Filed under", "Subject" and "Your question, in your words" at `0.8125rem` (13px) serif italic. Give each a 1px rule running from the label to the sheet edge (`display:flex; gap:8px` plus `::after{flex:1; border-bottom:1px solid var(--line)}`), like a printed form field.
5. **Give the phone cover its own scale.** On the index at `max-width:480px`, set "At Will" at `clamp(4.5rem, 24vw, 6.5rem)`, overhanging the card's left edge by 8px with the blue offset shadow, and put "The coercive workplace, US edition" on its own typed line underneath.
6. **Fix the Updates rag.** At `max-width:600px`, stack the cover thumbnail above the text (`grid-template-columns:1fr`) at 96px wide, rotated -3deg with the clip. Better still, replace the thumbnail with the index cover photograph, which also retires the off-world art.

### Tactile Materiality → 10
7. **Real carbon in dark mode.** Replace the uniform mottle with two layers:
   - A directional rub: `repeating-linear-gradient(100deg, rgba(255,255,255,.025) 0 2px, transparent 2px 7px)` at `background-size:180px` with `mix-blend-mode:screen`.
   - A ghost of the page's own head: the H1 repeated as an `aria-hidden` element at 6% opacity, offset `translate(3px,2px)` and blurred 0.4px, like the impression a carbon takes. Only on chapter heads, not on the safety page.
8. **A staple that reads at 360.** Make it 56×8px. Add two 3px legs (`::after` with `box-shadow` dots) and a 1px dimple shadow in the paper beneath it (`radial-gradient(ellipse at 50% 100%, rgba(0,0,0,.18), transparent 70%)`).
9. **Fix the doodle.** Drop the dash from the tick doodle, or replace it with a single closed ring or a two-stroke check. No pen mark should read as a glyph followed by punctuation.

### Motion Craft → 10
10. **A real tissue lift.** Keep the answer's height reserved: the answer is in the DOM and hidden with `clip-path:inset(0 0 100% 0)`, not removed. On open, lay a `::before` tissue over the full box at `background:rgba(255,255,255,.78); backdrop-filter:blur(1.5px)`. Animate it to `transform:translateY(-12px) rotate(-2deg); opacity:0` over 0.42s with `cubic-bezier(.32,.72,0,1)`, while the text goes `opacity 0→1` with a 0.12s delay. The card must not grow empty first.
11. **Keep a copy without the hard band.** Animate the copy from `transform:translateY(-100%)` inside an `overflow:clip` parent (not `clip-path`). Settle it with a 2deg rotation overshoot via `@keyframes` (0% -100%, 70% 4px rotate(-1.5deg), 100% 0 rotate(-1deg)), 0.5s.
12. **A page turn that turns.** Use a CSS `@view-transition { navigation:auto }` with `::view-transition-old(root)` doing `transform-origin:0 0; transform:rotate(-3deg) translate(-4%, -110%)` over 0.45s, and the new page appearing underneath without moving. This is a sheet torn off the pad. It needs no JS, falls back to an instant load, and is disabled under `prefers-reduced-motion`.
13. **No white flash on load.** Put the stock colour on `html` in an inline `<style>` in `<head>` (`html{background:#f3e08a}`, the per-Part stock; dark `#1a2380`) before any other CSS.
14. **Make the ink draw-on visible.** Animate the tapered underlines with `clip-path:inset(0 100% 0 0) → inset(0 0 0 0)` over 0.35s on `IntersectionObserver` entry, staggered 60ms down a list. That is pen speed, not a fade.
15. **Escape hint as a slip.** Make the tag 15px at least, slide it up from behind the Leave flap (`translateY(100%)→0`, 0.2s), and hold it for 3s. Give it a solid sheet background with a 2px red rule so it never sits over body text.

### Safety floor (not a score, but fix first)
16. **Index at 1440: bring the red danger notice into the first screen.** Place it under the cover card in the left column (the card ends at about y=480 and the space below is empty desk). Same text, same red rule. It must not depend on scrolling.

## Top 8, in order
1. The danger notice in the 1440 index first screen (16).
2. Role sheets and stock colours carried into dark (3).
3. Real carbon: directional rub plus a ghost impression of the head (7).
4. A sticky margin card and a loose title print filling the 1440 desk (1).
5. A tissue that lifts over reserved height, with no empty-card frame (10).
6. A view-transition tear-off page turn, plus the stock painted in `<head>` to kill the white flash (12, 13).
7. 13px captions with form-field rules, and a bigger phone cover title (4, 5).
8. The phone Updates layout fixed and the off-world foot cover replaced, plus the "✓ –" doodle cleaned (6, 9).
