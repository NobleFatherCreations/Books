# At Will v2 (art-directed redesign): design state

State on 14 Dec 2026: **Gate 1 done, stopped for the owner.** Nothing in the skin, `book.json` or `library/` has changed. This session works on At Will only.

## Ground truth read
- `CLAUDE.md`, `.claude/rules/book-design-and-versioning.md`, `content/design/OWNER-TASTE.md`, `content/atwill-v2/DESIGN-PASS.md`, decision A15 (`docs/REMAKES-DECISION-LOG.md`), `plan.json` (9 parts, 83 chapters), `book.json` (skin `design/atwill-v1/skin.py`, v5).
- The branch was fast-forwarded to `origin/main` first (finish line, step 1).
- Lesson from A15 kept: **a punch clock or time card used as the interface is out.** It is the tool of control the book describes. The time recorder may appear only as a documentary plate (Part III, "The machinery"), never as the UI.

## Baseline looked at (not from code)
`shots/baseline/contact-baseline.png`, 390x844, the live builds side by side: At Will index, At Will chapter, Long After, Loop, Silence, Slow Take.
What it shows: all five share one bar (title at left, round Search, Help, red **Leave** pill, NF seal), a red-bordered safety box, a ruled "Where are you right now?" list with "→" rows, and a Leave dock at the bottom. With the titles hidden, At Will's index and The Silence are almost the same: white ground, serif, a rule, a red box. That skeleton is what has to go.

## Skills used at this gate (one line each)
| Skill | Idea it produced | Built? |
|---|---|---|
| design-director | Track "New": three directions, then one compared at phone size; at most four questions; hand-off is this one file | Gate 1 only |
| frontend-design | Checked each plan against the five generated-look clusters: dropped mono labels, cream ground, "→" rows, middle-dot bylines; one bold thing per direction | Plan only |
| taste-skill | Press states and no hover-only meaning; overruled where it says "not an art piece" (the owner's brief wins) | Gate 2 |
| impeccable | Shape before building: each direction below has its concept, budget and stance risk written before any CSS | Gate 2 for critique |
| gsap-core / scrolltrigger / timeline / performance | Scroll-scrubbed sheet lift (A), redaction wipe (B), press strike (C); transforms and opacity only; `matchMedia` for reduced motion. GSAP 3.13 is already vendored at `tools/vendor/gsap-3.13.0/` | Gate 2 |
| emil-design-eng + apple-design | Signature drags are springs that can be interrupted mid-flight and follow the thumb 1:1, with rubber-banding past the limit; press scale 0.97 on buttons only | Gate 2 |
| better-accessibility | Leave first in tab order in every direction; every signature works by keyboard (Space lifts the sheet) and with scripts off (static state shows everything) | Gate 2 |
| web-perf | Art budget below: plates as AVIF/WebP with `<picture>`, lazy below the first screen, width and height set | Gate 2 |

---

## Three directions

All three keep the safety contract (section "Safety contract" below) and meet AA in both themes (contrast measured, numbers below). Each replaces the shared skeleton: its own top, its own controls, its own Leave, its own mode switch.

### A. Carbon copy (recommended)

**Concept.** The book is your duplicate: every chapter is the top sheet of a triplicate form, and under it, in carbon blue, is the copy you keep.

**Why it fits.** The book's one piece of advice that runs through all nine parts is "keep your own record". A carbon set is the physical object that means "a copy exists that they don't hold". It also passes a glance on a work screen: it looks like paperwork.

**Budget.**
- Lead style: stacked office forms (white top sheet, canary second sheet, carbon blue transfer). Perforated tear lines are the only rules.
- Signature move: **Keep a copy.** At the end of each "Try this" block and each fill-in sheet, the white top sheet sits over its blue carbon duplicate. The thumb drags the top sheet up; the duplicate shows through in blue (the reader's own steps, in their words where a sheet was filled); release and it settles back on a spring, leaving a thin blue edge showing, so you can see a copy exists. Keyboard: focus the sheet, Space lifts it. Scripts off: the sheet is already lifted (carbon layer visible, static). Nothing is stored.
- Type: **Public Sans** (the US Web Design System's face, the face of federal forms) at Black weight, set huge and tight for titles, as if struck through the stack; **Newsreader** for reading, optical sizes on. Both OFL, both in `tools/fonts/`.
- Accent: carbon blue only. Red for safety only.
- Effects per screen, at most three: sheet lift, carbon show-through, perforation tear.

**Palette.**
| Role | Light | Dark |
|---|---|---|
| Ground (top sheet) | #F5F6F2 (cool form white, not cream) | #121833 (carbon-paper navy) |
| Ink | #16181F (16.3:1) | #E7E9F3 (14.4:1) |
| Carbon blue | #1E3BB8 (8.2:1) | #8EA2FF (7.3:1) |
| Canary (second sheet) | #F4E37C; ink on it 13.6:1, blue on it 6.8:1 | #E9D66A as text, 11.9:1 |
| Safety red | #B3261E (6.0:1) | #FF8A80 (7.6:1) |

**Phone wireframe, 390x844 (chapter).**
```
+--------------------------------------+
| At Will                  [copy 1/3]  |  <- form strip; no buttons up here
|--------------------------------------|
|                                      |
|  BEING                               |  <- Public Sans Black, 64px,
|  MANAGED                             |     words struck through the
|  OUT                                 |     stack: faint blue ghost of
|  ~~~~~~~~~~~ (blue ghost offset 2px) |     each word sits 2px below
|                                      |
|  What are the signs I'm being        |  <- the reader's question,
|  managed out of my job?              |     Newsreader italic
| - - - - - - - - - - - - - - - - - - -|  <- perforation
|  Being managed out means your        |
|  employer makes the job worse until  |
|  you quit ...                        |
|                                      |
|  .----- Try this (top sheet) ------. |
|  | Log each change with its date   | |
|  |_________________________________| |
|  |=== blue carbon edge (drag up) ==| |  <- signature
|                                      |
|                  .------------------.|
| [ Leave ]        | Contents  Search ||  <- tear-off stub, bottom right;
|                  | White Canary Grey||     modes are the three copies
+--------------------------------------+
```
Leave: a solid red sheet corner at the bottom left, under the thumb, first in tab order. The modes become the three copies of the form: **White** (full read), **Canary** (just the steps), **Grey** (Discreet). The top of the screen holds no controls.

**Desktop, 1440x900.** The stack sits left of centre, measure 64ch; the carbon duplicate of the open chapter's steps runs down the right as a second sheet offset 24px, visibly underneath. No left rail card.

**Motion plan.** Load: the title strikes once (opacity and a 2px blue offset settling to 0, 260ms), nothing else self-runs. Scroll (ScrollTrigger, scrubbed): the chapter head sheet slides up 12% as you leave it, showing a strip of carbon beneath. Signature: drag with a spring (stiffness about 380, damping about 32), rubber band past 60%. Reduced motion: the scrub stays, the drag stays (the reader starts it), the settle is instant, the title strike is off.

**Discreet mode.** Every sheet turns plain white, the blue becomes ink, the title drops to 28px Public Sans Regular, plates are removed, the tab title becomes "Reading". It reads as an intranet policy page.

**Stance risk.** Forms are also the employer's instrument (write-ups, PIPs). The design has to make clear the copy is the reader's, not HR's: the blue copy is always labelled as theirs, and no form numbers, case IDs or tick boxes appear anywhere.

### B. Redacted

**Concept.** The workplace speaks in documents that hide what they mean; this book lifts the black bar.

**Budget.**
- Lead style: legal and HR paper, redaction bars, a highlighter stroke, exhibit tabs on the right edge.
- Signature move: **Lift the bar.** In each decoder ("what they say" against "what it means"), the meaning sits under a black redaction bar that the thumb wipes away left to right; a highlighter stroke follows the finger. Scripts off, reduced motion and screen readers: no bar at all, the text is plain.
- Type: **Gloock** (heavy, high-contrast display serif, pressed) for titles; **Source Serif 4** for reading and UI.
- Accent: highlighter #EEFF3A, used only as a stroke behind ink, never as text.
- Effects per screen: redaction wipe, highlighter stroke, exhibit tabs.

**Palette.** Light: paper #FBFBF9, ink #101010 (18.4:1), ink on highlighter 17.2:1, tab green #2F6B3A (6.2:1). Dark: #1C1F1A ground, text #ECECE6 (14.1:1), highlighter as text #DDF250 (13.4:1).

**Phone wireframe.**
```
+--------------------------------------+
|[Leave]  ████████████████            |  <- Leave is a black bar, top left
|                                      |
|  Being managed out                   |  <- Gloock 52px
|  ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁ highlighter          |
|  Being managed out means ...         |
|                                    |A|  <- exhibit tabs on the right
|  They say:  "We're restructuring     |B|     edge, lower half (contents,
|  your role."                         |C|     search, modes)
|  It means: ██████████████████  <-wipe|
+--------------------------------------+
```

**Motion plan.** Wipe is driven by the finger (scrubbed timeline); headings get a highlighter stroke scrubbed on scroll. Reduced motion: strokes are drawn in place, no bars.

**Discreet mode.** Bars, tabs and highlighter disappear: a plain memo.

**Stance risk.** High. Hiding the meaning, even for a second, adds a step for a frightened reader, and black bars on a work screen look like something to hide. A legal-thriller costume. The black ground plus one bright accent is also close to a known generated look.

### C. Broadside

**Concept.** The rights you're owed, printed big enough to read from across the break room.

**Budget.**
- Lead style: two-colour wood-type letterpress (black and vermilion), slight misregistration, coarse halftone on plates.
- Signature move: **The strike.** When a reader reaches a step, a press impression prints it onto the sheet (scroll-scrubbed: the type scales from 1.04 to 1 and the ink darkens, with a 1px red offset that settles).
- Type: **League Gothic** at very large sizes for heads; **Crimson Text** for reading.
- Accent: vermilion #C8211A (4.8:1 on the sheet, large text only). Safety moves to a black plate with white type (18.4:1), so red no longer means safety here.
- Effects per screen: press strike, misregistration, halftone.

**Palette.** Light: sheet #ECECE4, black #141414 (15.5:1). Dark: #22100E ground, text #F1E9E4 (15.3:1), red #FF6B5E (6.5:1).

**Phone wireframe.**
```
+--------------------------------------+
| ███ LEAVE ███ (black plate, full row)|
|  BEING MANAGED                       |  <- League Gothic 96px, red
|  OUT                                 |     offset under black
|  .................halftone plate..... |
|  Step 1 struck into the sheet        |
| [ Contents ][ Search ][ Steps only ] |  <- ticket row, bottom
+--------------------------------------+
```

**Discreet mode.** Wood type falls back to 18px Crimson Text, red goes, halftone plates go.

**Stance risk.** High on two counts. It is loud on a work screen at full strength, so Discreet carries the whole safety load. And the book lays out several routes (documentation, internal, collective, outside agencies, leaving well); a union-poster look tells the reader which one to pick.

### Seed set aside: Night Shift
I did not develop it. A flickering fluorescent tube reads as horror or surveillance to a frightened reader, the empty-office-at-2 a.m. image makes overwork look romantic, and its plates would be Hine's photographs of children at work (see the sources below). Its one good idea, a light that steadies when the reader acts, conflicts with "nothing scored or counted".

### Steelman and pick
| | Fit to the book | Distinct from siblings | Work-screen safe | Signature worth remembering | Stance risk (5 = low) | Total |
|---|---|---|---|---|---|---|
| A Carbon copy | 5 | 5 | 5 | 5 | 4 | 24 |
| B Redacted | 4 | 4 | 3 | 4 | 2 | 17 |
| C Broadside | 3 | 5 | 2 | 4 | 2 | 16 |

**Recommendation: A.** It is the only direction whose memorable move is the book's own advice. It is distinct from the siblings at a 390px crop: a white-and-canary stack with blue ghost type, Public Sans Black titles, no top bar buttons, a stub at the bottom right. None of the other four books has that silhouette. Gate 2 still builds all three comps, as the brief says.

---

## Five image prompts (Ideogram or Gemini)

These are written for A, because B and C carry their pictures in type and in the public-domain sources. Every prompt shares one style token so the set looks like the work of one person. Paste the token at the start of each prompt.

**Style token `AW-CARBON`:** *Photographic still life, shot straight down or at a low 15-degree angle on a medium-format camera, soft single-source light, shallow depth of field, real paper fibres and carbon grain visible at full size, restrained palette of cool form white #F5F6F2, carbon ultramarine #1E3BB8, canary yellow #F4E37C, ink #16181F; no people, no faces, no hands. No text, no letters, no numbers, no logos, no watermark, no legible writing of any kind; any marks on paper are abstract struck dashes only.*

Make each prompt in four renders: light and dark, at **9:16 (1080x1920)** and **16:9 (2560x1440)**. File names: `design/atwill-v2/assets/<name>-{light,dark}-{9x16,16x9}.png`.

1. **`hero-stack`: hero plate.** `AW-CARBON`. A three-part carbon form set (white top sheet, canary second sheet, a sheet of ultramarine carbon paper between them) lying slightly fanned on a plain desk surface; the top sheet's lower right corner is curled up to show the blue carbon impression underneath, made of abstract struck dashes in rows. Composition: the stack fills the lower 55% of the frame; the upper 45% is empty, even desk surface for the title (9:16). For 16:9: the stack sits in the right 50%, the left half is empty surface for the title. **Light:** north daylight from the upper left, white laminate desk #ECEEE8, soft long shadow. **Dark:** a single warm desk lamp from the right, a deep navy desk surface #121833, the carbon blue glowing slightly in the light, paper edges bright.

2. **`carbon-sheet`: the signature object.** `AW-CARBON`. One sheet of used ultramarine carbon paper, lying flat, seen straight from above, with the ghost of struck marks (abstract dashes, reversed, no characters) and two soft creases. Isolated, edge to edge on flat colour for layering: **light** on flat #F5F6F2, **dark** on flat #121833. Even, shadowless light. 9:16: sheet fills the frame with 6% margin; 16:9: the sheet turned landscape, same margin.

3. **`interlude-stamp`: chapter interlude, Part III "The machinery".** `AW-CARBON`. A plain wooden-handled rubber stamp caught a centimetre above a sheet of form white paper, its face blank (no characters), a fresh ultramarine impression of a plain rectangle beside it on the paper, an open ink pad at the edge. Composition: object in the lower third, the upper two thirds clear (9:16); object at right third, left two thirds clear (16:9). **Light:** cool daylight, crisp shadow. **Dark:** lamp-lit from below-right, navy ground #121833, the blue ink wet and catching light.

4. **`interlude-folder`: chapter interlude, Part VI "Your options" (leaving well).** `AW-CARBON`. On the corner of an empty desk: a plain grey card folder, slightly open, holding a neat stack of blue carbon copies held with one rubber band, a set of keys beside it, a coat sleeve just entering the frame edge (fabric only, no person). Composition: objects low and left, the rest open and quiet (9:16); objects in the left third (16:9). **Light:** late-afternoon window light, long soft shadow, calm not bleak. **Dark:** dusk blue window light #121833 with one warm lamp spill on the folder.

5. **`texture-flimsy`: texture.** `AW-CARBON`. A macro of thin onionskin copy paper (flimsy) with a faint, uneven ultramarine carbon transfer haze, no marks, no characters, seamless and tileable, flat even light, no vignette. **Light:** paper #F5F6F2 with blue haze at 6 to 10% strength. **Dark:** carbon-paper surface #121833 with fine lighter grain. 9:16 and 16:9 as tiles; also export a 1024x1024 tile if the tool allows.

Art budget: the hero plus one interlude on a page, as AVIF at about 120 to 180 KB each for the phone crop, keeps a page under the 500 KB cap with room for the texture (about 20 KB).

---

## Five public-domain sources (verified today, 14 Dec 2026)

Downloaded to `design/atwill-v2/assets/pd/` and logged in `ASSETS.md`. Each was checked at its source, not taken from the brief.

1. **Bundy time recorder patents.** US 393,205 (W. L. Bundy, "Time Recorder", patented 20 Nov 1888) and US 671,125 (W. Le G. Bundy, "Time-Recorder", patented 2 Apr 1901). US patents are public domain. Google Patents pages answered 200; sheet 1 of each saved as a 200 dpi PNG. The 1901 sheet (a tall-case clock) is the stronger plate. Use: Part III, "The machinery", as a documentary plate only.
2. **Lewis Hine, National Child Labor Committee collection, Library of Congress.** The LOC item JSON returns "No known restrictions on publication." Saved: "Whistle blows noon, Opelika Cotton Mill" (1914) and "Messengers at the main office, Postal Telegraph Co., ... turning in their uniforms at close of the day" (1910). **Flag:** almost every image in this collection is of a child at work. At Will is about adults, and putting real children's faces on it as decoration is a stance problem (question 2).
3. **Public Domain Review, Hine's composite photographs (1913).** Page answers 200. These are LOC images in the same collection, so the rights line in item 2 covers them; nothing extra downloaded (same flag).
4. **Taylor, *The Principles of Scientific Management*.** archive.org item `principlesofscie1911tayl`. Correction to the brief: the scan was contributed by the Harold B. Lee Library (Brigham Young University), not Prelinger, and the item carries no copyright flag. It is public domain anyway: published in the US in 1911 (this scan is the 1913 Harper printing). The book has no charts; the usable piece is the title page, saved at 200 dpi.
5. **My fifth: William Hogarth, *The Fellow 'Prentices at their Looms*, Industry and Idleness, plate 1 (1747).** The Metropolitan Museum of Art, object 399838. Verified through the Met's own collection API: `isPublicDomain: true`, which is the Met's Open Access (CC0) flag; image `DP825269.jpg` downloaded and reduced to 2560px. Why it fits: a 1747 engraving about two apprentices under one master, one praised and one ruined. It is the oldest picture of "the job decides who you are". Use: Part IV, "Who is doing it".

---

## Safety contract (unchanged in every direction)
Leave is the first tab stop on every page; with scripts it blanks and replaces the page (about:blank); without scripts it is a real link to weather.gov. Escape twice leaves. Discreet mode sets the tab title to "Reading". Search sends nothing (words after "#", wiped). Nothing stored. Help footer "In danger now? Call" on every page; numbers tap to call; nothing scored or counted; fill-in sheets save nothing. The safety page (`if-youre-not-safe-at-work`) stays art-light in every direction: no plate, no signature move, the three call tiles first.

**Proposed new line for fill-in sheets (needs owner approval, text is frozen):** "Fill this in on your own phone, not a work computer or work phone."

## Known defects to fix in the new skin (section 6 of the brief)
- At 1440x800 the rail's last link sits under the rail's Leave block: A has no rail card, so this goes away; check in Gate 2 screenshots.
- Cover at the top of the index against S9 ("covers stay at the foot"): question 4.
- Second `theme-color` for dark with a media query: in the skin.
- `©` and `✕` missing from the Spectral subsets: new fonts get every character the text uses checked against their cmap before Gate 2 comps.
- "Last reviewed" on chapters is the build date, not a review date. That is the engine; flagged to the owner here, wording not changed.

## Engine requests (none yet)
None at Gate 1. If the stub-at-the-bottom layout needs the engine's bar markup moved, it will be written here as a default-off skin switch and the work will stop for the owner.

## Not checked at this gate
- No comp exists, so nothing new has been looked at in a browser; only the baseline sheet.
- Fonts' character coverage, page weight and LCP: Gate 2.
- The other three sessions' new designs: I can only compare against their current live builds.

## 14 Dec 2026, later: owner go-ahead and the build

Owner (no comps were viewable, so no pick from images): "go ahead with your recommendations". Taken as: direction A
Carbon copy; the Hine child-labour photographs dropped; the own-device line added to every fill-in sheet; the cover at
the foot of the index (S9). Then: "I want little visual enhancements that stand out and look good all through the book".

Built in `skin.py` (preview only: `python3 design/atwill-v2/build-preview.py` → `preview/atwill/`, git-ignored;
`book.json` still points at v1):
- Art: 9 Artlist / Nano Banana Pro images, 1,440 credits (see ASSETS.md), cut by `make-art.py` into AVIF + WebP
  phone (9:16 / 4:5) and desk (16:9 / 9:16) crops, 10–56 KB each; light and dark sets.
- Type: Public Sans 900/650 (display, controls), Newsreader 400/400i/600 (reading), Spectral SemiBold for → ▸ only.
  Every character in the text checked against the cmaps; ✕ is drawn with a CSS mask.
- Frame: Leave is a red sheet corner bottom-left (first tab stop); Help, Search, Contents, Read on a canary tear-off
  stub; Read fans three sheets (Full read, Just the steps, Discreet mode). Compact 440px stub on wide screens.
- Enhancements (second request): paper grain on the desk (two 5 KB tiles); each chapter section on its own sheet
  with two sheets showing under it (markup only, `_sheets()` in POST); a blue-and-canary section mark over each
  heading; a struck drop capital on the first paragraph (not on the safety page); highlighter strokes behind bold
  lead-ins; a folded corner on every message to copy; made-up scenes on lined notebook paper with a stamped label;
  shaded table heads; the footer as a receipt with a torn edge and a red rule on the help line.
- Keep a copy: each Try this is a top sheet with a carbon under it; drag the tab or press it to lift; spring.

Checks run (screenshots read, not inferred): 390/360/1440, light and dark, index, chapter, safety, contents:
overflow 0, page errors none. Interactions (`interact.js`): Keep a copy opens by keyboard and closes by drag;
first tab stop is Leave; Leave goes to about:blank; Discreet sets the title to "Reading" and greys the page
(plates, grain, marks, drop cap and highlighter off); storage 0/0/no cookie; reduced motion dark has nothing stuck
at opacity 0; no-JS Leave is weather.gov and Try this shows as a plain sheet; 320px (200% zoom) no overflow, stub
labels fit. Book words: article text of all 84 pages identical to the v1 build apart from the own-device line.
Bug found and fixed: the stub's perforation mask was clipping the Read tray (it was invisible); moved to ::before.

Still open: Gate 3 critic, LCP/weight measurement, axe run, pointing book.json at this skin, pipeline, hub
rebuild, release-check. Not deployed.

---

## Round 3 (2026-12-14): fonts, skill passes, every aspect

Owner: "Fonts are generic - haven't seen you run any of the skill passes when all should be", then "Ensure every
skill runs so the next 3 books don't skip what you did … nothing ever should look generic ever".
Process now binding for every book: `docs/design/SKILL-PASSES.md`; fixes logged in `docs/design/FIX-LOG.md`;
`python3 scripts/design-ledger-check.py design/atwill-v2` must print LEDGER CHECK PASS.

Type is now Bricolage Grotesque condensed (display, opsz 72, wght 800, wdth 77) + Fraunces (reading, opsz 14,
SOFT 0; WONK italic for the reader's questions), picked from a three-pairing specimen. Static WOFF2 instances
from `make-fonts.py`, 16–23 KB each.

## Skill ledger

| Skill | Date | Idea it produced | What changed |
|---|---|---|---|
| design-director | 2026-12-14 | Fix track: every owner report becomes a failing check first | `REGRESSIONS.md` rows 1–3; `check-faults.js` (generic faces, text tilt); design gate on 5 pages |
| impeccable (shape) | 2026-12-13 | Concept "Carbon copy": the reader keeps a copy of everything; signature move = the carbon under each sheet | Direction A comps; section sheets, carbon ghost on headings, Keep a copy mechanism |
| frontend-design | 2026-12-14 | Three pairings rendered as one specimen (Bricolage+Fraunces, Gloock+Bricolage, Fraunces Black+Bricolage); stamped condensed headers vs a soft reading serif | Picked A; `make-fonts.py`; FONTS/`# FACE` lines in `skin.py`; share card faces |
| taste-skill | 2026-12-14 | One link look and one button look for the whole book, each from the paper world | Canary highlighter links; key buttons with a 3px hard shadow; slash tally markers; dashed focus; canary selection; perforated progress tape; stamp labels; form-line search |
| refactoring-ui | 2026-12-14 | Score 9/10: cover brand mark sat at x=364 while the title sat at x=148 (alignment row) | `body:has(.hero) .bar .home` takes the hero width and padding; now 10/10 on the diagnostic |
| cognitive-design | 2026-12-14 | Gestalt similarity: the three call tiles must read as one set with a column of numbers to scan | `.aw-crisis .callnow a` left-aligned, `b` min-width 3.2ch; 911/988/988 in one column (screenshot read) |
| ux-heuristics | 2026-12-14 | Trunk test: the stub never said where you are; Help on the safety page pointed at itself | POST adds `aria-current="page"` to Help/Search/Contents on their own pages; pressed look with an under-rule |
| web-design-guidelines | 2026-12-14 | Default grey-blue tap flash on Android breaks the paper world | Canary tap highlight on prose links; transparent where the stub/Leave already give press feedback |
| emil-design-eng | 2026-12-14 | Nothing self-running except one strike; press .16s; tray 200 ms from its corner | `aw-strike` text-shadow only (no opacity); `aw-fan` origin 100% 100%; Keep a copy flat slide-out |
| apple-design | 2026-12-14 | Drag follows the finger 1:1 with rubber-band; release uses velocity; animate from the on-screen value | Keep a copy drag: threshold 8px, `rb()`, v>0.11 opens, WAAPI handoff 200 ms |
| find-animation-opportunities | 2026-12-14 | "On this page" list snapped open (state indication, occasional). Rejected: Leave, call tiles, stub nav, section entrances | `.otp[open] ol` uses `aw-in` .18s; off under reduced motion |
| improve-animations | 2026-12-14 | Reduced motion zeroed every transition, killing colour/press feedback (gentler, not zero). Kept: h1 strike (no opacity), grid-row slot (interruptible), 200 ms tray | Reduce block now keeps colour/background/border/opacity transitions, drops movement |
| impeccable (critique) | 2026-12-14 | Fresh critique + detector: seal over text, red used decoratively, narrow stub, busy safety page, tall hero | Seal scrolls away; red only for safety; 440px stub; `aw-crisis` quiet page; shorter hero; Discreet as a checkbox |
| better-accessibility | 2026-12-14 | axe WCAG 2.2 AA both themes found two name mismatches; Escape did not close the tray | Seal and copy-button aria-labels; Escape handler returns focus; 195px zoom fixes |
| web-perf | 2026-12-14 | CLS 0.0046 came from the italic question face swapping in late | Preload `awserif-400i`; LCP 0.86–1.51 s, CLS 0–0.002 throttled |
| copy-editing | 2026-12-14 | UI words only (book text frozen): "Read" was ambiguous next to the text; copy status lacked the next step | "View"; Leave line on the cover; "Copied, with today's date. Paste it into notes on your own phone." |
| no-ai-slop | 2026-12-14 | n/a: no reader-facing prose written this round (book text frozen; UI labels went through copy-editing) | none |
| impeccable (overdrive) | 2026-12-16 | Owner pick of 3 directions: a carbonless copy set (each Part on its own copy stock) + one page turn (the sheet is pulled off and the next copy is underneath) | `STOCK` per Part on `<html data-part>`; lamp light, edge falloff, fibre grain; Contents stamps and fanned copies in stock colours; cross-document View Transition `aw-pull`/`aw-lay`, Leave and stub held still |
| ui-ux-pro-max | 2026-12-16 | UX rules on the new work: colour never the only cue (Part named in "Filed under"), back behaviour (reverse turn on Back), reduced motion (turn skipped in script, since the shared house template re-enables transitions), focus not obscured, 375px + landscape | Reduced-motion skip in `pagereveal`; `.ready` rejection caught; palette search off-topic (podcast/recipe palettes) and not used |
| impeccable (polish + optimize) | 2026-12-16 | Batched screenshot pass of 12 page types (phone both themes, desktop): search, sources and the whole-book page ran on bare desk and off the head's left edge; footer and safety page off the edge; search placeholder clipped. Optimize measured before changing: CSS 15K gzip (33% unused by coverage, but those rules are states coverage never triggers, so left), fonts at their floor (typewriter already 108 glyphs, hinting 300 bytes), title image fetchpriority no measurable gain | Text pages on sheets (whole book: one sheet per chapter, no nesting); one left edge for head, body, footer and safety page at desktop; search field wraps on phones; empty results hidden. Detector's 5 findings judged false positives (see round 9) |

## Every aspect

| Aspect | Generic tell avoided | At Will |
|---|---|---|
| Display face | safe grotesque | Bricolage Grotesque condensed, opsz 72, 800 |
| Reading face | Newsreader/Georgia | Fraunces opsz 14, SOFT 0; WONK italic questions |
| Headings | bigger + bold | Stamped header with a carbon-blue ghost offset; blue bar + canary mark on h2 |
| Section containers | rounded cards | Light: white original with a printed form header band (5px + 1px rules) on the yellow copy; dark: deep-blue inked sheet, canary edge and perforation; Contents parts are sheets too |
| Links | underline only | Canary highlighter that draws in on hover |
| Buttons | soft pill | Key with 3px hard shadow; presses down |
| List markers | bullet | Blue slash tally; numbers only for real sequences |
| Focus ring | blue glow | 2.5px dashed accent rule |
| Selection | browser blue | Canary |
| Icons | raw Lucide | Drawn: handset, page under magnifier, tabbed card, fanned copies |
| Progress bar | thin line | Perforated tape |
| Quote / callout | left border | Folded corner, accent rule |
| Examples / scenes | grey box | Lined notebook paper, rotated stamp |
| Tables | zebra | Carbon-shaded heads |
| Search field | rounded input | Form line, italic hint, key button |
| Footer | link strip | Receipt with a torn edge; red rule on the help line |
| Drop cap / first line | none | Struck Fraunces 900 capital, canary offset |
| Paper / ground | flat colour | Light: the canary copy is the desk (#ecd987); dark: the ultramarine carbon paper (#13228a) with a sheen; grain tile per theme |
| Cover moment | gradient | Full-bleed carbon-pad art, title stamped over it |
| Motion | fade-up everywhere | One strike; tray fan; press; drag physics; scroll-linked plates |
| Dark theme | inverted greys | Designed as its own material: carbon-paper ultramarine desk, deep-blue sheets edged in canary with perforations, warm paper-white ink, canary bold lead-ins |
| Discreet / print | ignored | Plain dull document: art, shadows, rotation, marks off |

---

## Round 4 (2026-12-15): direction A "Copy desk", owner pick

Owner: "Why am I not seeing any unique styles fonts boxes or unique look? Why does the dark look generic? WTF keeps
your checks allowing this?" Cause: the big surfaces (ground, containers, ink) were stock in both themes; the checks
measured breakage and paperwork, never surfaces. New guard `scripts/design-generic-check.mjs` failed the round-3 build
10 times. Two full-surface comps (`comps-surface/`); owner picked A.

Built into `skin.py` (tokens, not overrides):
- Light: canary copy desk, white originals with a printed form header band, carbon-blue ink (#1b2780) for all text.
- Dark: ultramarine carbon desk with a sheen, deep-blue sheets (#0b1458) edged in canary with perforations, warm
  ink (#f4ecd0), canary accent; bold lead-ins in canary ink (a marker band read as a link underline).
- Type: the reader's own question and the cover line in Special Elite (typewriter, Apache 2.0), preloaded.
- Contents: each Part on its own sheet (the generic check found a bare list on the desk).
- Discreet: now a deliberate plain grey document in both themes (dark had stayed vivid blue).

Checks on the final build: generic check PASS (cover, chapter, contents, safety; light and dark); axe WCAG 2.2 AA
clean on 6 pages x 2 themes; fault check PASS; interactions unchanged (Leave first, about:blank, storage 0, Discreet
title "Reading", no-JS weather.gov, Keep a copy keyboard and drag, 200% zoom no overflow); throttled LCP 0.95-1.66 s,
CLS <= 0.001, fonts 149-167 KB. Screenshots read: phone light/dark (cover, chapter x2, safety, longest page),
desktop light/dark (cover, chapter), Discreet light/dark.
Open: the dark cover photograph sits on a black desk, not the blue carbon; new art would need credits (ask first).

## Round 5 (2026-12-15): Gate 3 critic, first verdict and fixes

One fresh critic (Awwwards rubric, screenshots only): Visual Surprise 5, Typographic Drama 6, Tactile Materiality 6,
Motion Craft 6 (motion judged from description + frames). Floors: AA PASS; 44px FAIL (byline 43px); 200% zoom FAIL
(a test artefact, see FIX-LOG 29); frightened-worker: help in 5 s PASS, Discreet dull PASS, "draws attention across a
room" FAIL (a vivid yellow or blue page is loud; Discreet is the answer for that reader and is one tap away).
Verdict: no. Main fault: "a new palette and new fonts on the old template".
Fixed (FIX-LOG 29-35): chapter head as a printed form with captioned fields and ruled question lines; desktop margin
column; cover as a form slip on the desk photo; photos blended onto the desk; carbon copy clears the bar and looks
carbon; tape off the text; blue ghost; byline 44px; 911 leads, 988 outlined; short-screen stub; Discreet closes tray.
Checks after: fault PASS, generic PASS, axe clean 6x2, interactions unchanged, targets<44 none, zoom 640x400 no overflow.

## Round 6 (2026-12-16): critic 2 faults
Critic 2 (fresh): Surprise 7.5, Type 7, Material 8, Motion 7.5; floors pass; not yet 9. Fixed all five faults (FIX-LOG 36-40): header/body edges aligned on desktop, larger cover slip, stronger ghost in both themes, index sections as sheets, reduced-motion keep test corrected. Checks re-run: faults PASS, generic PASS, ledger PASS, interact all ok, axe clean.

## Round 7 (2026-12-16): overdrive, the copy set and the page turn (owner pick)
- Ground: flat mustard #ecd987 replaced by a copy set. Light: the desk is the Part's copy stock (I canary #f3e08a, II pink #f4c9d3, III goldenrod #ecc466, IV green #cfe3b8, V blue #c3d8ef, VI buff #ecdcb9, VII orchid #ddcdea, VIII salmon #f3c7ab); ink 7.7:1 or better, links 5.3:1 or better on every stock. Dark: the desk stays ultramarine and the stock shows as the copy edge under each sheet. Phone browser bar (theme-color) follows the stock.
- Paper: new 256px fibre-and-tooth grain (9K each theme), lamp light at the top, faint edge falloff.
- Contents: each Part stamp is filled with its stock; each Part sheet has its copy fanned beneath it.
- Motion: going on, the sheet is pulled off the desk (460ms) and the next copy is already underneath; Back lays it down (440ms). Leave and the stub never move. Skipped in Discreet, onto the safety page, under reduced motion and in Firefox (plain load).
- Checks: faults, generic, ledger PASS; interact all ok (Leave first and about:blank, storage 0, Discreet plain on a pink page); axe clean; LCP 1.0-1.7s, CLS 0-0.002; 375px and landscape, no overflow; frames read at 150/300ms phone and desktop, both themes.

## Round 8 (2026-12-16): owner edits: no byline, no NF circle, a bespoke title image per chapter
- Removed from every page: the author name and "Last reviewed" date in the chapter head (read time stays; the date stays in the page data), the "Made by ..." line at each chapter end, and the NF circle (hidden by CSS, the house script still finds it; the footer's "Noble Father Creations" and "All topics" links are the way home). The footer copyright line still names the author (licence attribution): owner to decide.
- Title images: one art direction, "evidence on the desk": an overhead still life of office objects on the Part's copy stock, the object carrying the chapter's idea (prompts in `title-art/prompts.py`, Cloudflare Workers AI flux-2-klein-9b, `title-art/generate.py` then `convert.py` to 720x540 AVIF ~18K + WebP). Shown as a print clipped to the form: under the question on a phone, the right column on desktop. Hidden in Discreet and print; none on the safety page. The repeated stamp/folder plate at each chapter end is gone.
- 68 of 82 made; the account's free daily Workers AI allowance ran out. Owner is making the rest elsewhere from `title-art/PROMPTS-TO-MAKE.md` (scheduled run cancelled). Still to make: legal-advice-with-no-money, whistleblowing, if-you-cant-leave-yet, job-hunting-while-its-happening, looking-after-yourself-while-you-fight, leaving-well, spotting-it-in-the-interview, after-a-toxic-job, what-a-good-workplace-actually-looks-like, am-i-the-manager-doing-this, the-good-manager-in-a-bad-system, what-this-book-might-have-wrong, terms-and-who-coined-them, what-changes-at-scale. Until then those chapters show no image (no broken image: the figure is only added when the file exists).
- Checks: faults PASS, ledger PASS, interact all ok, axe clean, LCP 1.5s with the image, CLS 0.
- Read on the contact sheets: three missed their idea and should be regenerated with the next allowance (delete their raw file, re-run generate.py with the slug): what-retaliation-looks-like (came out as dice, not dominoes), wage-theft-in-its-ordinary-forms (no hole in the payslip), were-a-family (empty frame, no time card).

## Round 9 (2026-12-16): impeccable polish + optimize
- Fixed: search, sources and whole-book pages now sit on sheets (whole book: each chapter its own sheet, intro and list on their own, no sheet inside a sheet); at desktop the head, body, footer and safety page share one left edge; the search field wraps under 520px so its placeholder is never clipped; empty result list hidden; first heading in each whole-book sheet pulled up.
- Measured, not changed: CSS 15K gzip per page (coverage says 33% unused, but those are Discreet, tray, print and breakpoint states); fonts at their floor (the typewriter face is 108 glyphs, its size is the distressed outlines; dropping hinting saves 300 bytes); title image `fetchpriority=high` kept, LCP unchanged at 1.5s.
- Detector (impeccable detect, static): 5 rules on every page, all judged false positives: "thick border on rounded card" (no rendered element has both, checked in the browser), "hairline grid background" (the ruled lines of the question field: this is a form), "colored glow" (a 1px inset edge, the current-tab underline and the print's offset shadow; none is a zero-offset halo).
- Checks: faults, generic, ledger PASS; interact all ok; axe clean; LCP 1.06-1.76s, CLS 0; search returns results at 320/390/600px with no overflow.

## Round 10 (2026-12-16): the clerk's pen in the writing
Owner asked for underlines and doodles through the text. Added `PEN_CSS` in skin.py: hand-drawn underlines under list lead-ins (3 rotating strokes), a ringed summary heading, a wavy editor's query line under "They say" quotes, ringed recall numbers, a pen arrow into Try-this, and five cycling margin doodles above section heads. No words changed. Off in Discreet (verified computed `none` in both themes), print and the crisis page. Checks: faults PASS, interact (Leave first stop, about:blank, Discreet "Reading", no-JS weather.gov, zoom200 0, no errors), ledger PASS, generic PASS, axe clean.

## Round 11 (2026-12-16): the last 17 title images, made by the owner
Owner made the 14 missing images and the 3 redos elsewhere from `title-art/PROMPTS-TO-MAKE.md` and sent them as four 2x2 grids plus one single. Each grid cell was cut on its white gutter (573x429, a little under the 720x540 target, so lightly upscaled by `convert.py`); the single was 1152x864. All 82 chapters now have a bespoke image; the safety page stays without one. Read on a contact sheet (`shots/title-art-owner-17.png`) and in place on phone and desktop in both themes: no gutter edges, each on its Part's stock, the three redos now carry their idea (blank dominoes tipping, coins through a hole in the payslip, a time card in the family frame). Checks: faults PASS, interact (Leave first, about:blank, no-JS weather.gov, zoom 200% overflow 0, no errors), LCP 1.06-1.76s, CLS 0. If full-size originals exist, replacing these 17 would sharpen them slightly.

## Round 12 (2026-12-16): emil-design-eng, 8 details + the 3 motion gaps
See FIX-LOG row 55. Read in screenshots: pen underline on the jumped-to heading (both themes), hanging quote on "We're a family" (phone and desktop, letters keep the Subject edge), title print lifting on hover, recall answer opening with the filled Hide button (both themes), Sources opening, Copied state (light and dark, width unchanged 108px). Phone: tapping Copy no longer leaves it filled. Checks: faults, ledger, generic PASS; interact all ok (Leave first stop, about:blank, Discreet "Reading", storage empty, no targets under 44px, no-JS weather.gov, zoom 200% overflow 0, no errors); axe clean; design gate PASS on index, chapter, safety, contents, documentation-starting-today.

## Gate 3 critic, round 12 build (2026-12-16)
Scores from screenshots (shots/v12, r12, pen-*, v3i): Visual Surprise 7.6, Typographic Drama 8.1, Tactile Materiality 8.3, Motion Craft 7.4. Below 9 on all four, so not through Gate 3.
Floors: AA both themes PASS (two small labels to measure: Discreet's grey meta line and the dark 12px form labels); 44px: critic said "likely FAIL" from stills, measured instead: Show row 302x120 / 670x56 (the whole summary row is the target), Copy 109x44, On this page 120x44, Keep a copy 300x48: PASS. 200% zoom PASS (interact: overflow 0). Cracked phone PASS with notes (index danger notice starts at y=577 on a 360px phone, below the hero photo; 988 Call and Text boxes look alike).
Critic's top ideas, ranked: (1) title photos on the real Part stocks with varied compositions (the one AI/stock tell); (2) sheets printed on their Part's stock, with tinted copies underneath like a 3-part set; (3) desktop: use the empty right 40% as a desk margin (Filed-under stamp, sidenotes, routing slip for Next); (4) Contents as a filing drawer of eight tabbed Part folders; (5) bigger section heads and quieter, printed-caption form labels; the reader's typed question larger; (6) grain inside the sheets, ink taper on pen marks, carbon smudge on the pulled copy; (7) motion: filmstrip-verify the page turn, pen draws on once per line, recall answer as a tissue reveal, a crooked RECEIVED stamp per chapter, a stock change under the turning sheet at Part boundaries; (8) move the index danger notice above the hero on phones. Arrow doodle repeats too often: vary or cut.

## Round 13 (2026-12-16): the critic's 8 + 8 more (FIX-LOG row 56)
Read in screenshots (scratchpad r13, copied to shots/r13): phone light and dark chapter (compact head, staple + postmark, pen underlines, index-card recall with tissue, Next cards on stock, Escape hint), desktop 1440 light/dark and 1100 (margin card with stamp, section arrow and routing slip), Contents drawer light/dark phone and desktop, index foot cover clipped, safety page (call/text icons, no stamp or staple), page-turn filmstrip at 8% speed (sheet lifts off, next Part's stock beneath, Leave and the bar stay).
Checks: faults PASS (max text tilt 0), interact all ok (Leave first stop, about:blank, Discreet "Reading" and plain both themes, storage empty, no targets under 44px, no-JS weather.gov, zoom 200% overflow 0, no errors), ledger PASS, generic PASS, axe clean 6 pages x 2 themes, LCP 1.2-1.9s, CLS 0 except index 0.003 (font swap on the danger line now in the first screen).
Owner to decide: (1) make the 82 title photos again from PROMPTS-V2.md (the critic's biggest tell); (2) the cover image at the foot of the index carries the signature and its alt says "by Shae Stovell", and the footer reads "© 2026 Shae Stovell": keep or change.

## Gate 3 critic, round 13 build (2026-12-16)
Scores: Visual Surprise 8.0 (7.6), Typographic Drama 8.4 (8.1), Tactile Materiality 8.8 (8.3), Motion Craft 7.6 (7.4). Still below 9. Floors pass (contrast of the 11px captions and dark italic labels to be measured; zoom 200% verified for the chapter head only).
Worked: 3-part set, punched tops, margin card, bigger heads and question, postmark, index-card recall, 1100px head, pen underlines, Next cards on stock, call/text icons, Escape hint, danger line in the phone index's first screen. Partly: folder tabs (stagger hard to see), captions now too small, short answer at 360 only three lines above the dock. Did not: staple and tissue do not read in stills, the "*-" doodle reads as a typo (it is doodle 2, asterisk plus dash, over any section), the foot cover image is off-world AI art, fibre invisible on phones.
Top ideas next: break the identical-sheet rhythm by section role (story as canary second copy, decoder as ledger form, "this week" as torn checklist slip, Part divider sheet at each Part's first chapter); replace or typeset the foot cover; captions 12-13px serif italic, one field order at every width; a real metal staple and a translucent tissue; dark sheets as carbon paper; a tear-off page turn without the hard band; record 60fps clips of the motion; remake the title photos (PROMPTS-V2.md).

## Round 14 (2026-12-16): open-source quality pass + the owner's grids (FIX-LOG rows 57–58)
- Ink: perfect-freehand tapered outlines for every pen mark (underlines, ring, oval, arrow, 5 head doodles, tickbox, quotes, here-arrow); the "*-" doodle lost its dash.
- Role sheets: canary story copy; ledger decoder; torn Try-this slip with the pen's ticked box; Part divider tabs (8).
- Dark: carbon-paper sheets (procedural sheen + rubbed marks), not on the safety page.
- Captions: serif italic, one order at every width. Steel staple. Real clip + inked postmark from the owner's asset grid.
- Title images: grids 1, 3–10 (73 chapters) cut on the gutters and upscaled with EDSR; grid 2 (chapters 10–18) rejected, redo requested.

## Gate 3 critic, round 14 build (2026-12-16) → round 15
Scores: Visual Surprise 8.4, Typographic Drama 8.5, Tactile Materiality 9.0, Motion Craft 7.8 (report: `critic-r14.md`). Round 15 fixed the desktop first-screen danger notice, dark-mode Part paper, directional carbon, the doodle dash and the phone Updates layout (FIX-LOG 59). Open for 9+: Motion Craft (tear-off page turn, recall tissue over reserved space), Visual Surprise (empty right desk at 1440 on the index), Typographic Drama (bigger captions with form-field rules).
