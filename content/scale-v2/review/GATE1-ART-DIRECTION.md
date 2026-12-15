# The Weighing: Gate 1, art direction, image prompts and free assets (2026-11-30)

Protocol: Visual-First, Skill-Driven Art Direction (owner, 2026-11-30). Gate 1 ends here and waits for the owner's generated images. `library/scale` is not touched until the owner picks a comp at Gate 2.

## 0. Rules acknowledged
- Owner answers: generated art approved (owner makes it in Ideogram or Gemini from the prompts below); public-domain engravings approved; **500 KB per page** for the cover, chapter plates and interludes (core CSS and JS stay fast); safety is a function only (the Lens slider, Show both and the careful wording stay; calm, sterile or wireframe looks are banned).
- Target: a bold, tactile art object at Awwwards Site-of-the-Day level: chiaroscuro obsidian against warm aged parchment, engraved brass scales, heavy editorial type, illuminated drop-caps, paper and stone texture, scroll choreography.
- No design is approved from code or text. Gate 2 comps get full-resolution screenshots at 390x844 and 1440x900 in both themes, read by me at full size.
- Gate 3: a critic acting as an Awwwards jury art director scores Visual Surprise, Typographic Drama, Tactile Materiality and Motion Craft, and anything under 9 on any of them is reworked. Then the technique ledger is reconciled against what is visible in the screenshots.

### Skills and tools, with what each actually produced
| Skill or tool | Status | What it gave this gate |
|---|---|---|
| frontend-design | loaded and used | A plan per direction (named palette, type roles, ASCII layout, principles), then a review against generated-look defaults. Its warning list is applied below (cream #F4F1EA with terracotta, tracked all-caps labels, middle-dot meta strings, `→` on buttons, one accent word in a headline, numbered markers on things that are not sequences). The current build's "Movement 4 of 6 · chapter 12 of 14" line is a middle-dot tell and is replaced in every direction. |
| taste-skill (design-taste-frontend) | loaded and used | It is written for company sites, so its page rules do not fit a book. What fits: its moment library as an idea source (iris-opens, picture-develops, letters-assemble, giant-type-pass, line-carries-colour, counter-rolls, pinned-chapters; scenes letter-physics, fixed-hero-object, dot-becomes-the-full-stop), "one object never carries the page", one entrance on load, hover answers on every control, no fade-in on every section, no parallax on body text. |
| impeccable (bolder, overdrive references) | loaded and used | Commit to one decisive move per direction and quiet the rest; the skeleton test (the structure must carry the meaning with the words removed); overdrive toolkit: View Transitions morphs, `@property` animated gradients for metal, SVG displacement for ink impression, OGL-sized WebGL for one effect. Overdrive requires directions to be proposed and chosen before building, which is this gate. |
| emil-design-eng | loaded and used | Springs for anything dragged (they keep velocity when interrupted), small bounce only, momentum flicks, friction at the ends, clip-path comparison reveal for the Lens, press scale 0.97 at 120 to 160 ms, slow where the reader decides and fast where the page answers, blur under 2 px to hide crossfades, hover only behind `(hover:hover)`. |
| gsap-scrolltrigger (GSAP) | loaded and used | Pinned scenes scrubbed by scroll with `snap: "labels"` so a scene rests on each of the seven dial positions; `containerAnimation` for a sideways run of plates; `batch` for drop-caps; `matchMedia` for the reduced-motion version. GSAP and ScrollTrigger are free, and they will be pasted inline (about 45 KB minified), never loaded from a CDN, so the book stays self-contained. CLAUDE.md's "no library" line for books is overridden by the owner's explicit mandate here. |
| Playwright MCP | available (loaded for Gate 2) | Full-resolution screenshots, both themes, 390x844 and 1440x900. Playwright and Chromium are also installed for scripted shots. |
| Higgsfield MCP | **not connected** (connection closed; key is a placeholder) | Not used: the owner generates the images instead. |
| Met Museum Open Access API | used | Seven public-domain (CC0) works downloaded and checked by eye; Wikimedia Commons refused this machine with a rate limit, so the Met was used instead (same licence class). |

## 1. Ideas harvested from the skills, and where they go
| Idea | Source | A | B | C |
|---|---|---|---|---|
| A real engraving leads the first screen at full bleed (the subject in its own world) | frontend-design, taste | yes | yes | yes |
| Scale scene pinned and scrubbed, snapping to the seven positions | gsap-scrolltrigger | beam tips | ledger columns fill | escapement steps |
| Lens as clip-path comparison with spring and momentum | emil | molten brass bar | rubber stamp | smoked-glass loupe |
| Picture develops (plate resolves from the paper) | taste moments | | yes | |
| Iris opens (aperture reveal) | taste moments | | | yes |
| Letters assemble (type set by hand) | taste moments | | yes | |
| Line carries colour (a rule fills with ink as you read) | taste moments | gold leaf rule | ink rule | |
| Counter rolls (numerals turn like a mechanism) | taste moments | | | yes |
| Letter physics (words with weight drop onto a pan) | taste scenes | yes | | |
| Fixed hero object (the scale stays while the text passes) | taste scenes | yes | | yes |
| `@property` animated metal sheen | impeccable overdrive | brass | | steel and gold |
| SVG displacement for ink impression and paper deboss | impeccable overdrive | | yes | |
| One WebGL effect, OGL size | impeccable overdrive | obsidian specular (optional) | | glass refraction (optional) |
| View Transition morph: tool card opens into its full plate | impeccable overdrive | yes | yes | yes |
| Press scale 0.97 and a real pressed state on cards | emil | yes | yes | yes |

## 2. Three directions

Each was drafted, compared against the defaults I would produce for any "old book" brief (cream ground, Playfair or Cormorant, terracotta accent, hairline broadsheet), and revised where it matched. The revisions are noted.

### Direction A: Alchemical Brass and Chiselled Obsidian
**Concept.** The book as a reliquary instrument. A black stone surface with an engraved brass balance set into it, lit from one side like a Caravaggio. Weighing is literal: what you read is placed on the pans.
**Palette.** Obsidian `#0E0D0C` (stone, not a tinted near-black: it carries a real stone texture), Basalt `#24211E`, Brass `#B8893A` with highlight `#E7C47A` and shadow `#5E4318`, Vellum `#E8DCC2` (text on dark), Cinnabar `#9B2B1F` (stop and Leave only). Paper theme: the same stone becomes a pale alabaster `#EFE9DF` with brass at full shadow tone.
**Type.** Bodoni Moda (display, optical size axis, chiselled hairlines at 120 to 220 px), Literata (reading), tabular Bodoni figures for every number. Revision: dropped Cormorant (the default reflex).
**Layout (phone).**
```
|████ stone, full bleed ████|
|   [ brass scale, lit ]    |  engraved scale fills 70% of the first screen
|  THE  WEIGHING (Bodoni,   |  title cut into the stone, letters 22vw, hairline serifs
|  two lines, ragged)       |
|  one line of promise      |
|  [ Begin ]  brass plate   |
|___________________________|
 scroll -> the beam tips as each of the seven positions passes (pinned, snapping)
```
Asymmetric on desktop: the scale anchored left at 60% width, text on the right two-fifths, the title breaking out of the column across the scale.
**The one decisive move.** The scale is fixed while the chapter passes: each dial position the reader scrolls through drops a weight onto a pan (letter physics with the position's name), and the beam settles with a damped spring.
**Lens slider.** A molten-brass bar slides across the polite line; behind it the plain meaning is engraved into the stone. The bar has weight: it tilts 3 to 5 degrees toward the direction of travel and settles.
**Tool cards.** Brass plates screwed to the stone (four engraved screw heads that turn on press), `@property` sheen that follows the pointer or scroll.
**Drop-caps.** Gilt initials set inside an engraved square, gold leaf rule that fills as you read the opening paragraph.
**Assets.** Dürer, Melencolia I (the scale and hourglass crop as the cover plate in a pinch); the Byzantine balance as a reference for the drawn SVG scale; owner prompts P1, P2, P5.
**Risk.** Can tip into fantasy or occult kitsch. Guard: no symbols, no runes, no glow halos; only the instrument and the stone.

### Direction B: Illuminated Courtroom Ledger and Heavy Letterpress
**Concept.** The book as an evidence ledger set by hand in a print shop. Thick cotton paper, ink pressed deep enough to dent it, red-ruled columns, illuminated initials, a rubber stamp. Weighing is bookkeeping: claims on one side, evidence on the other.
**Palette.** Laid paper (the real 1466 paper scan, not a flat cream), Ink `#14110F`, Vermilion rule `#B0331F` (rules and stamps only), Oak gall brown `#5A4632`, Gilt `#A8822E` (initials only). Night theme: the ledger under a desk lamp, paper `#1B1714` with the paper texture inverted and ink as warm off-white, the vermilion rules kept.
**Type.** Ultra (heavy wood-type slab, display), Crimson Pro (reading), UnifrakturMaguntia used only for illuminated initials, tabular Crimson figures in ledger columns. Revision: dropped the hairline broadsheet layout (a listed default); this ledger is heavy, inked and ruled in colour, with wide gutters, not newspaper columns.
**Layout (phone).**
```
|‖ red rule ‖ paper grain   |
| ┌──────────┐              |
| │ gilt W   │ eighing      |  illuminated initial 4 lines tall, filigree from the Master ES alphabet
| └──────────┘              |
| HEAVY SLAB TITLE, 2 LINES |  letterpress impression (SVG displacement, slight ink spread)
| ─ red double rule ─       |
| claim        │ evidence   |  ledger columns: the dial positions as rows
| rude         │ ...        |
```
**The one decisive move.** The Lens is a rubber stamp. The polite line is printed in black; press and drag the stamp across it and the plain meaning is stamped beneath in vermilion, the impression darkening with pressure and time held (slow where the reader decides).
**Scene.** The gradient chapter becomes a ledger page whose seven rows are inked in one at a time as you scroll (picture develops plus letters assemble), snapping to each row.
**Tool cards.** Index cards with a punched hole and a typed label, pinned to the page at a slight angle (fixed angle, never animated tilt), lifting 2 px on hover and pressing flat on tap.
**Assets.** De Bruyn, Justice (its grotesque frame as the border language); Moreau, The Maker of Scales (the workshop as the cover or the movement opener); Master ES letter E (initial language); the 1466 paper scan as the ground; owner prompts P3, P4.
**Risk.** Can read as a costume (Ye Olde). Guard: the type is modern-heavy (Ultra), not faux-antique; the paper is real; no burnt edges or coffee stains.

### Direction C: Kinetic Horological Instrument and Smoked Glass
**Concept.** The book as the inside of a precision watch seen through a smoked crystal. Gilt bridges, blued steel hands, jewels, an escapement that ticks forward only when the reader moves. Weighing is measurement: slow, exact, repeatable.
**Palette.** Smoked glass `#121416` with 0.6 opacity layers over the movement, Gilt `#C9A24A`, Blued steel `#2F4FA8` (single accent, used for the hand and focus), Enamel white `#F2EFE8` (Paper theme ground, an enamel dial, not cream), Ruby `#A3162B` (jewels, stop and Leave).
**Type.** Big Shoulders Display (condensed, engraved-dial numerals and titles), Literata (reading), tabular figures everywhere. Revision: removed the monospace label face I first reached for (a listed default).
**Layout (phone).**
```
|  smoked crystal, curved   |
|   ( gilt movement )       |  the Cabrier movement, slowly revealed by an iris
|   blued hand at 12        |
| WEIGHING (condensed, tall)|
| ---- engine-turned rule --|
| chapter counter  07 / 59  |  counter rolls like a date wheel
```
**The one decisive move.** An iris opens on the cover, then the escapement: the seven dial positions sit on a toothed wheel that advances one tooth per position as you scroll, with a real stepped motion (no smooth sweep).
**Lens slider.** A smoked-glass loupe drags across the polite line; under the loupe the glass clears and the plain meaning is magnified. Spring physics, refraction edge in CSS (backdrop-filter plus a thin highlight), optional OGL refraction.
**Tool cards.** Engine-turned guilloché plates (pure CSS repeating conic gradients) with a jewel at the hole; the sheen follows scroll.
**Assets.** Cabrier watch movement (the real gilt and enamel); owner prompts P2 and P5 (glass and gilt variants).
**Risk.** Can feel like a luxury watch advert, cold and product-like. Guard: Literata pages stay warm; the movement is shown working, not posed.

### My recommendation
B carries the book's argument best (claims against evidence, a stamp that reveals meaning, real paper, real initials) and is the hardest to mistake for a template. A has the strongest single image. C is the most technically surprising but the coldest. Gate 2 builds all three so the owner decides from pictures, not this paragraph.

## 3. Five image prompts (Ideogram or Gemini)

Shared style anchor for every prompt: copperplate engraving, burin hatching and cross-hatching in the manner of Albrecht Dürer, deep chiaroscuro, no colour except where stated, no text, no letters, no signatures, no watermark, no people's faces. Generate each prompt in both versions below. Save as WebP or PNG at the size given. File names are what the Gate 2 comps will look for.

**P1. The cover plate: the great balance.** (portrait 3:4 at 2400x3200, and landscape 16:9 at 3200x1800)
- Light (`p1-cover-light-portrait.png`, `p1-cover-light-landscape.png`): "A monumental engraved brass balance scale standing on a stone plinth, one pan holding a single folded letter, the other an empty pan slightly raised, dramatic raking light from the upper left, rendered as a highly detailed copperplate engraving with fine burin cross-hatching on warm aged parchment, deep chiaroscuro, vast negative space above the beam for a title, museum print quality, Dürer engraving style, no text, no letters, no watermark."
- Dark (`p1-cover-dark-portrait.png`, `p1-cover-dark-landscape.png`): "The same monumental balance scale and plinth as an engraving printed in warm gold ink on polished black obsidian stone, single raking light from the upper left catching the brass beam and chains, the rest falling into deep black, fine burin cross-hatching, vast dark negative space above the beam for a title, no text, no letters, no watermark."

**P2. The isolated scale in three states** (for the scrubbed scene; square 1:1 at 2048x2048, centred, identical framing across all three)
- Light (`p2-scale-level-light.png`, `p2-scale-left-light.png`, `p2-scale-right-light.png`): "A single engraved brass balance scale isolated and centred on plain warm parchment, front view, symmetrical, beam perfectly level (variant: beam tilted 12 degrees down to the left; variant: tilted 12 degrees down to the right), chains and pans clearly drawn, copperplate engraving with fine cross-hatching, identical position and framing in every variant, no background objects, no text, no watermark."
- Dark (`p2-scale-level-dark.png`, `p2-scale-left-dark.png`, `p2-scale-right-dark.png`): "The same balance scale isolated and centred on pure black, engraved in gold and brass tones with a single soft light from the upper left, identical framing, beam level (variants tilted 12 degrees left and right), no text, no watermark."

**P3. Six movement interludes** (portrait 4:5 at 2000x2500; one image per movement, same style, same frame, so they read as a set). Base: "An engraved emblem plate in the style of a sixteenth-century emblem book, circular medallion inside a rectangular frame of fine engraved filigree, copperplate cross-hatching, deep chiaroscuro, no text, no letters, no banner, no watermark. Subject: ___." Light on warm parchment (`p3-movement-1-light.png` to `-6-`), dark printed in gold ink on black stone (`p3-movement-1-dark.png` to `-6-`). Subjects, in order:
1. Why weigh at all: "an open hand holding a small balance scale over a dark path that forks in two"
2. The instrument is you: "a human eye drawn as the pivot of a balance, its iris as the fulcrum" (an anatomical diagram, not a face)
3. What counts: "a set of graduated brass weights arranged in a row on a ledger page, smallest to largest"
4. The tests that work: "four keys of different shapes laid on a stone slab beside a closed lock"
5. The mirror: "a hand mirror lying on a table, reflecting a balance scale that tips the other way"
6. Living calibrated: "a scale at rest on a windowsill, an open window with morning light and a distant road"

**P4. Illuminated drop-cap frames** (square 1:1 at 1600x1600; the letter is set in type on top, so the centre must stay empty)
- Light (`p4-initial-frame-light.png`): "An ornamental square frame for an illuminated initial letter, engraved filigree of vines, small brass balance scales and graduated weights woven through the border, gilt highlights on warm parchment, the centre left completely empty and plain, copperplate engraving style, no letters, no text, no watermark."
- Dark (`p4-initial-frame-dark.png`): "The same ornamental square initial frame engraved in gold on black obsidian, centre left completely empty and dark, no letters, no text, no watermark."

**P5. Tileable surface textures** (square 1:1 at 2048x2048, seamless tile, no objects, no light falloff, evenly lit so it can repeat)
- Light (`p5-parchment-tile.png`): "Seamless tileable texture of thick aged laid paper, visible chain lines and fibres, faint foxing spots, warm ivory to pale ochre, evenly lit, no stains in the centre, no objects, no text, no watermark."
- Dark (`p5-obsidian-tile.png`): "Seamless tileable texture of polished black obsidian stone with very faint conchoidal ripples and microscopic glints, evenly lit, near black, no objects, no text, no watermark."
- Metal (`p5-brass-tile.png`): "Seamless tileable texture of brushed antique brass with fine engine-turned guilloché lines and soft patina, evenly lit, no objects, no text, no watermark."

**Where to put them.** `design/scale-v8/assets/gen/` (not a repo-root `/assets/` folder: on the live site, the top-level `/assets/*` path belongs to The Casting, and a root folder here would be confused with it). Any file names work if you tell me the mapping, but the names above let the comps find them without guesswork.

## 4. Free public-domain assets fetched (all CC0, The Met Open Access, downloaded, opened and checked by eye)
Masters are saved at up to 2400 px as WebP in `design/scale-v8/assets/pd/`, with `CREDITS.json` (title, artist, date, medium, licence, source page, image URL). Gate 2 cuts page-sized crops to fit the 500 KB budget; the masters are source files and are not served whole.

| File | Work | Licence and source | Size | Use |
|---|---|---|---|---|
| `durer-melencolia-1514.webp` | Albrecht Dürer, *Melencolia I*, 1514, engraving | CC0, metmuseum.org/art/collection/search/336228 | 1357 KB master | A cover crop (the balance and hourglass, upper right of the plate); a chiaroscuro hero for A |
| `moreau-maker-of-scales-1763.webp` | Jean Michel Moreau le Jeune, *The Maker of Scales*, c. 1763, pen and wash | CC0, metmuseum.org/art/collection/search/364647 | 387 KB master | The workshop of hanging scales: B's cover or Movement IV opener |
| `debruyn-justice-1650.webp` | Nicolaes de Bruyn, *Justice*, from the Cardinal Virtues, 1648 to 1656, engraving | CC0, metmuseum.org/art/collection/search/423841 | 1158 KB master | The grotesque filigree frame as B's border and interlude language |
| `durer-justice-1499.webp` | Albrecht Dürer, *Justice*, c. 1499, engraving | CC0, metmuseum.org/art/collection/search/391087 | 817 KB master | Scales held aloft: a crop of the hand and scale for A or B (the sword is cropped out) |
| `master-es-letter-e-1466.webp` | Master ES, *The Letter E*, from The Alphabet, 1466 to 1467, engraving | CC0, metmuseum.org/art/collection/search/428829 | 697 KB master | Figure-alphabet language for the illuminated initials |
| `cabrier-watch-movement-1750.webp` | Charles Cabrier II, *Watch movement*, c. 1740 to 1760, enamel and gilt metal | CC0, metmuseum.org/art/collection/search/194052 | 126 KB master | C's cover and the escapement reference |
| `byzantine-balance-scale-500.webp` | *Wooden Box with Bronze Balance Scale*, 500 to 600 | CC0, metmuseum.org/art/collection/search/473394 | 165 KB master | A real brass scale for the drawn SVG instrument |
| `paper-1466-margin.webp` | A 700 px crop of the blank margin of the Master ES sheet: real fifteenth-century paper | CC0, same source | 77 KB | The paper ground for B and the Paper theme; Gate 2 makes it tile by mirroring |

A contact sheet of all seven is at `design/scale-v8/assets/pd/_contact-sheet.jpg`.

## 5. Two things I decided and want you to know
1. **The crisis page** (When weighing stops) keeps a plain layout in every direction. That is function, not mood: it exists to get someone to help in one tap. Every other page follows the chosen direction at full strength, including the content-note chapters. Say if you want the crisis page styled too.
2. **WebGL** is used in at most one place per direction and is optional (A: obsidian specular; C: glass refraction). Each has a CSS still that looks finished on its own.

## STOP
Gate 1 is complete. Waiting for the generated images in `design/scale-v8/assets/gen/`. Gate 2 then builds `comp-a.html`, `comp-b.html` and `comp-c.html`.
