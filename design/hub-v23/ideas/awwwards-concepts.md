# Homepage concepts, run through the awwwards-juliobsz skill (Phase 0, 1, 2 only)

Skill used: `awwwards-juliobsz`. Read for the run: SKILL.md and references `concepts.md`, `quality-bar.md`, `art-direction.md`, `typography.md`, `layout.md`. Facts read only from `docs/directives/ACTIVE.md` and `design/hub-v18/data.json`. Nothing under `design/hub-v23/` was read. Skipped on purpose: Phase 3 (build), Phase 4 (QA, critic), Phase 5 (ship). No code written. No quality score is claimed; the 1 to 5 numbers are the skill's concept-selection scores.

Owner rule applied to this file: no manipulation or pattern name appears in any hero, shelf or book panel, and no pattern name is paired with a book. Pattern names belong only to the Tools section ("Look up a pattern" pills) and search, which this file does not design. Hero copy below is built from the books, the value proposition and the one Start here action. Book hooks used as sample panel text are only the book's own hook line.

## Phase 0: Brief

- Subject: noblefathercreations.com, a free library of 14 books about recognising manipulation and abuse by Shae Stovell, plus two tools (The Pattern Decoder, 335 patterns; The Root, 18 steps). Covers are the owner's own signed art (`02-feminine.jpg` to `15-scale.jpg`).
- Shelves (data.json): "Someone close to me" (feminine, longafter, silence, repair), "Work, money and family" (atwill, slowtake, children), "Screens and judgement" (loop, scale), "Festivals" (wook, festival), "The bigger picture" (fractal, fracture, faith).
- Panel fields per book (all in data.json): shelf name, title, line, hook, about (2 paragraphs), gets (3), for.
- Audience: first-time visitors, some distressed. Job: wow with layout and high-end design in 3 seconds, then put the right book in their hands. The page is not timid and hides nothing.
- Invariants: tap a cover, it lifts off its shelf and lands beside the description with a "Click to read" button. Persistent Leave now (and Esc). No third-party requests, no storage or cookies, self-hosted fonts, cold load under 850 KB, WCAG AA, 48 px targets, text 15 px or more, reduced-motion and Calm versions, no autoplay audio, no gold-on-black, no rose lotus, no weapons, no pendants. Music hidden per data.json.
- Header: Books, Tools, Workshop, About, Get help, Calm, Meditate.
- Stack (reason): static HTML from the existing `build_home.py`, vanilla CSS tokens, WAAPI plus hand-rolled FLIP, IntersectionObserver. The skill default (Next.js, GSAP, Lenis, OGL) breaks the 850 KB budget and the single deterministic generator. No WebGL, native scroll.
- Assumptions: (1) cover JPEGs were not opened, so accent hexes are placeholders to be sampled from the real art; (2) concept C needs the owner's signature only as an optional detail, not a dependency; (3) Leave now label stays "Leave now".

## Phase 1: Concepts (three territories)

### A. The Lit Bay (territory: material of the profession, architecture and light)
- Idea: the library is a dark reading room where each shelf is a lit bay and only the book you point at has light on it.
- Signature moment: the pull-off. The cover lifts out of its bay, its light follows, and it lands in its own pool of light beside the description while the wall dims to 22 percent.
- Emotion: hushed, expensive, safe to look.
- Screenshot frame: one cover glowing in a pool of cold light, huge serif title, the rest of the wall dim.
- Anchor: the covers are the owner's real signed art, lit as objects; shelf names are the reader's own sentences, set as bay plaques.
- Motion verb: rise into light.
- Scores (originality / fit / feasibility / portability, lower portability better): 3 / 4 / 5 / 3.

### B. The Baseline Shelf (territory: formal system)
- Idea: the shelf is a line of type; each shelf name is set huge and the covers stand on its baseline, so the typography is the furniture.
- Signature moment: tap a cover standing on a shelf line; the line parts around it, the cover rides off the baseline into a panel while the shelf word shrinks to a caption.
- Emotion: confident, editorial, loud in a clean way.
- Screenshot frame: "Someone close to me." at about 190 px with four covers standing on its baseline.
- Anchor: the shelf names in data.json are first-person sentences ("Someone close to me", "Work, money and family", "Screens and judgement", "Festivals").
- Motion verb: lift off the line and settle.
- Scores: 4 / 5 / 4 / 2.

### C. The Unsealed Dossier (territory: how the work works, making hidden things readable)
- Idea: the page opens with black bars over its own words, and your touch takes them off, which is what the books do for a reader: make something unclear readable.
- Signature moment: the pull-off, where the cover leaves the shelf and the description beside it is un-barred line by line as the cover lands, with the "Click to read" button as the last bar to lift.
- Emotion: tension released; a document you are about to be allowed to read.
- Screenshot frame: the panel mid-reveal, three paragraph lines half barred, half legible, the cover tilting into place.
- Anchor: the panel is already a document in lines (hook, about, gets, best for), and the shelves are plain sentences about the reader's life. Swap test: a recipe site would make the bars meaningless.
- Motion verb: strike off.
- Scores: 5 / 5 / 3 / 1.

### Pick, with reason
Totals (originality + fit + feasibility - portability): A = 9, B = 11, C = 12. Pick **C**: its rule system comes from what the books do, it produces decisions for layout (bars as shelf boards), motion (strike off), type, and copy (panel as reveal), and it keeps the owner's pull-off as the payoff. Take from B the huge shelf names as section titles; take from A the dimming of the rest of the wall when a book is open. B is the typographic runner-up if bars feel too heavy. The owner picks.

Risk for C and mitigation: black bars can read as menace. Bars lift on their own within 1.4 s, never cover Leave now, nav or the crisis block, never cover anything already read, and are not drawn at all in Calm or reduced motion.

## Phase 2: Art direction systems

Shared: body 18 px, labels at least 15 px, targets 48 px, AA contrast, woff2 Latin subsets under 120 KB total, covers as sized WebP with explicit width and height, only above-fold covers in the first 850 KB. Leave now: fixed bottom-left, 48 px pill, safe-area padded, a 96 px keep-out in the content grid.

### A. The Lit Bay
- Palette: Wall `#0E1A1C` (ground), Plank `#18282B` (panels), Linen `#E8ECEA` (ink, 14.6:1), Fog `#9FB0B1` (muted, 7.4:1), Hairline Linen at 14 percent, Pool `#BFE3E0` (accent: light on the active cover and focus ring only), Curtain `#050B0C`. Cold light, not gold.
- Type: display Hedvig Letters Serif (Google, SIL OFL); text and UI Host Grotesk (Google, SIL OFL). Mega clamp(72px, 1.5rem + 11vw, 188px), tracking -0.03em, leading 0.92; panel title 96 px; body 18/1.55; labels 15 px +0.04em.
- Grid: 12 columns, 32 px gutter, 64 px margins; hang from columns 1, 5, 9.
- Shape: 2 px on covers, pill buttons.
- Motion: rise into light; ease cubic-bezier(.2,.8,.2,1); big 700 to 900 ms, small 200 to 300 ms; stagger 40 ms. Idle: pools breathe 3 percent over 9 s (off in reduced motion and Calm).
- Hover: cover lifts 8 px, pool brightens; button fills Pool and text inverts.
- Wireframes (1440x900):
```
HERO
 Noble Father Creations           Books Tools Workshop About Get help [Calm]
 Fourteen free books for when                    ##   ##   ##  (3 covers,
 something at home, at work or                   each in a pool of light)
 online does not feel right.                     ==================== ledge
 [Start here]  Free. No account.
 [Leave now]
LIBRARY
 SOMEONE CLOSE TO ME   [cv][cv][cv][cv]
 plaque, col 1         ============================ ledge
 WORK, MONEY, FAMILY   [cv][cv][cv]
 (situation chips, search 48 px)
PANEL
 [wall dim 22%]  [cover 400x570, Pool]  | shelf name
                  lands cols 2-5        | title 96px, hook, about,
                                        | you get (3), best for
                                        | [ Click to read ]  [Close]
```
- Genericness test: "dark moody library with glow" is what a generic model gives; changed to a cold light accent, teal-black wall, covers as the only colour, plaques carrying the readers' own sentences. Residual risk: still reads as moody library, hence originality 3.
- Screens: (1) Hero: headline in Hedvig at 112 px on three lines, left five columns; three covers lit on one visible ledge at right; Start here under the headline. (2) Library: two bays visible, plaque left, covers 240x340, chip row between bays, search top right. (3) Panel: cover 400 px in Pool light with floor shadow; right column title, hook, about, three "you get" rows, best for, Click to read in Pool, 48 px.
- Pull-off, 1,050 ms: 0 to 80 press (scale .98); 80 to 380 lift 24 px, bay light full, neighbours to 40 percent; 380 to 900 FLIP to left slot with rotateY 3 degrees to 0, wall dims to 22 percent, shadow follows; 600 to 950 description opens by clip-path from the cover edge, title, hook, about, list at 40 ms steps; 950 to 1,050 button fills Pool once, focus to the title. Close or Esc reverses in 600 ms, history.replaceState only. Reduced motion: 120 ms fade, no travel. Calm: no dim or tilt, 200 ms.

### B. The Baseline Shelf
- Palette: Field `#1E2A8A` (ground, flat cobalt), Ink `#F6F4EF` (11.5:1 on Field), Paper `#F6F4EF` with text `#121212` for the panel, Signal `#FF5A36` (accent: one live tick and focus ring, large elements only, never small copy), Muted `#B9C0E8` (6.1:1), Line Ink at 18 percent, Curtain `#0E1450`.
- Type: display Archivo variable (Google, OFL, width 62 to 125) expanded 800 for shelf names; text Archivo normal 400; hook voice Newsreader italic (Google, OFL). Mega clamp(88px, 2rem + 13vw, 200px), tracking -0.045em, leading 0.86, left optical indent -0.06em; hook 28 px; body 18 px.
- Grid: 12 columns, 24 px gutter; each shelf spans 12; covers start at column 2, 16 px gaps; panel is a 5/7 split.
- Shape: 0 radius on covers and bars, pill on the one button.
- Motion: lift off the line and settle; ease cubic-bezier(.16,1,.3,1); long 800 ms, small 220 ms. Idle: width axis breathes 100 to 104 on one live word, 6 s (off in reduced motion and Calm).
- Hover: cover rises 12 px and a 4 px Signal tick draws under it; button text rolls on a Paper fill.
- Wireframes:
```
HERO
 Books Tools Workshop About Get help                    [Calm]
 FREE BOOKS FOR                      (cv)(cv)(cv) standing on the
 THE MOMENT                          baseline of the last line
 YOU DOUBT                           
 WHAT YOU SAW.   (168px, expanded)
 [Start here]  14 books, 2 tools     [Leave now]
LIBRARY
 Someone close to me.   <- 190px
 [cv][cv][cv][cv] on its baseline
 ------------------------------ shelf rule
 Work, money and family.  (next shelf peeks)
PANEL
 [Paper panel, 7 cols]                 [Field, cover on drawn baseline]
  Someone close to me (caption)
  Title 110px, hook italic 30px
  about / 3 ruled rows / best for
  [ Click to read ]  [Close]
```
- Genericness test: "big type plus cover images" can be generic; changed by making the baseline the shelf, using the shelves' own sentences as poster text, flat cobalt field instead of black, Signal as a single tick. Residual risk: expanded grotesk at huge size is a common 2025 look.
- Screens: (1) Hero: three-line Archivo statement at 168 px across eight columns, three covers standing on the last line's baseline at right, small corner nav, Start here, Leave now. (2) Library: one shelf per viewport, name at 190 px, four covers 230x330 on the baseline, caption row with the why-line and count. (3) Panel: Paper panel over 7 columns with caption, 110 px title, 30 px italic hook, about at 60 ch, three ruled "you get" rows, button; cover 400 px landed on the Field side on a drawn baseline.
- Pull-off, 1,100 ms: 0 to 100 press, Signal tick draws; 100 to 400 cover lifts 40 px, nearby letters part by 14 px (width axis 100 to 112); 400 to 900 FLIP to right slot at scale 1.35, shelf word shrinks to a caption while the Paper panel clips in from the right; 650 to 1,000 title, hook, about, rows at 50 ms steps; 1,000 to 1,100 button fills Paper to ink once, focus to title. Close reverses in 650 ms. Reduced motion: 120 ms fade, no part or shrink. Calm: no axis animation, 200 ms slide only.

### C. The Unsealed Dossier (the pick)
- Palette: Page `#F2F4F5` (ground, cold paper, not cream), Ink `#0B0C0E` (type and bars, 18:1), Bar-soft `#2A2D33` (hover), Muted `#4A4F57` (labels, 7.9:1), Line Ink at 14 percent, Proof `#1F3BFF` (accent: stamp blue for Start here, Click to read and focus ring only, 6.4:1), Curtain `#0B0C0E`. Black is a texture, paper is the ground.
- Type: display Gloock (Google, SIL OFL); text Instrument Sans (Google, OFL); labels Martian Mono (Google, OFL) at 15 px minimum. Mega clamp(76px, 1.5rem + 10.5vw, 176px), tracking -0.035em, leading 0.9; panel title 104 px; body 18/1.6 at 62 ch; labels 15 px mono. If Gloock feels too dramatic, swap to Newsreader Display (OFL) in the same role.
- Grid: 12 columns, 28 px gutter, hang from columns 1, 5, 9; bars are always a whole line-height tall and align to the text they cover.
- Shape: bars 0 radius, covers 2 px, pill button 999 px.
- Motion: strike off; bars slide left to right, cubic-bezier(.7,0,.2,1), 4 px overshoot, 520 ms per line, 60 ms stagger, total reveal at most 1.4 s. Idle: one bar per section drifts 2 px over 11 s (off in reduced motion, removed in Calm).
- Hover: cover pulls up 10 px and its shelf bar thins by 2 px; link underlines are bars that slide off; buttons roll their label and flood Ink then Proof.
- Wireframes:
```
HERO
 NFC                  Books Tools Workshop About Get help  [Calm]
 ██████ ███ ████ ████ ███   <- bars lift left to right on load
 Fourteen free books for when something         (one cover standing on
 does not feel right. (150px Gloock)             a thick black shelf bar)
 [ Start here ]  14 books · 2 tools · free · no account
 [Leave now]
LIBRARY
 01  SOMEONE CLOSE TO ME   why-line, 18px
 [cv][cv][cv][cv]
 ████████████████████████████ shelf bar (the ledge)
 02  WORK, MONEY AND FAMILY
 [cv][cv][cv]  ████████████
PANEL
 [library behind, Page veil 60%]
  [cover 400x570, lands left] | SHELF NAME (mono label)
   tilt 3deg to 0             | Title 104px Gloock
   ████ bars lifting          | hook, about (bars lifting line by line)
                              | you get (3 ruled rows) / best for
                              | [ Click to read ]  [Close]
```
- Genericness test: "editorial paper page, black headings, blue accent" is common; changed by making the bar the one texture and shelf board, tying the reveal to the reading act, restricting the accent to actions. Residual risk: bars as a motif exist on documentary sites; the difference is that they serve the reader and lift on their own.
- Screens: (1) Hero at load: three headline lines drawn as bars; within 1.4 s they lift to a 150 px Gloock value-proposition headline across seven columns; one cover stands on a thick black bar at right; Start here pill in Proof; a mono line "14 books. 2 tools. Free."; Leave now bottom-left; no marquee or ticker. (2) Library: two shelves, each with a mono number, name at 64 px, why-line, covers 250x350 resting on a 14 px bar; search field 48 px high, 18 px font; situation chips as 48 px outlined pills on a ruled line. (3) Panel: cover 400x570 landed left with its shadow bar below; right column with mono shelf label, 104 px title, 24 px hook, about at 62 ch, three ruled "you get" rows, best-for, Click to read pill 56 px in Proof; other shelves still visible at 60 percent behind a Page veil.
- Pull-off, 1,300 ms: 0 to 90 press, scale .985, shelf bar thins 2 px; 90 to 420 cover lifts 36 px, sheds its shelf shadow, neighbours to 60 percent, Page veil rises to .72; 420 to 940 FLIP to left slot with rotate 3 degrees to 0 and a 4 px overshoot, its shelf bar slides 24 px left; 560 to 1,200 description first drawn as bars, then each slides off left to right at 60 ms stagger, 520 ms each, in reading order (title, hook, about, you get, best for); 1,200 to 1,300 the button is the last bar, lifts, floods Ink then settles to Proof once, focus to title, one 40 ms tick. Close or Esc redraws bars in 350 ms and returns the cover in 550 ms; history.replaceState only. Reduced motion: no bars, 120 ms fade, cover already placed. Calm: no veil, overshoot or tilt, 200 ms plain fade.

## Comparison

| | A. Lit Bay | B. Baseline Shelf | C. Unsealed Dossier |
|---|---|---|---|
| Territory | material, light | formal system | how the work works |
| Originality / Fit / Feasibility / Portability | 3 / 4 / 5 / 3 | 4 / 5 / 4 / 2 | 5 / 5 / 3 / 1 |
| Biggest risk | generic moody library | expanded grotesk look | bars read as menace; needs the lift-on-arrival rules |

## Notes

- Cold-load estimate: fonts about 110 KB, CSS and JS about 45 KB, HTML about 40 KB, hero cover about 40 KB, other covers lazy; leaves headroom under 850 KB. Real measurement waits for a build.
- Search, situation chips and the Tools twin (including "Look up a pattern" pills, where pattern names are allowed) are not designed here.
- Phase 4 critic was not run; per the owner's order the audit comes from the jury skill after a build.
