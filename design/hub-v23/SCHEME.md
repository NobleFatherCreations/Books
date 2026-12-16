> **OWNER ORDER 2026-12-16: all pattern-name pairing is REMOVED (hero name headline, "Gaslighting"-style words beside books, pairings table). Wherever this file pairs a manipulation name with a book, that text is void. This file is also withdrawn as design authority (skills decide).**

# Homepage scheme v23: "The Lit Shelf"

Status: a decided scheme, **not built**. Revision 4: owner correction "wow first" (S26) overrides revision 3 where they conflict. Not built; needs a new blind critic pass. Written 2026-12-16 from the owner's orders in `docs/directives/ACTIVE.md`. Every technique decision lives in `TECHNIQUE-MATRIX.md` (generated from `technique-decisions.py`); section ids below ({#S0}…{#S24}) are what that matrix points to.

## The winning combination, in one place

Awards reward spectacle, and they do not certify accessible or safe design (09 §5). This page serves a reader who may be frightened, on a shared phone, with seconds to spare. So the winning combination takes the winners' **craft** and refuses their **structure** (3D worlds, hijacked scroll, game footers).

Of the 22 recurring winner patterns (09 §4) the rows below say which are taken, adapted or refused on purpose (rows that lump several patterns are marked):

| # | Winner pattern | Our answer | Where |
|---|---|---|---|
| 7 | One metaphor structures the page | **Attention is a lamp.** A lit shelf in a dark room; the page rises from night to dawn | S0 S2 |
| 10 | A single hero object, executed with restraint | One lit book, one name, one line | S5 |
| 5, 20 | Intro is part of the experience | The room fades up from black once; the lamp eases on. No loader | S5 |
| 4 | Cheap tricks that fake expensive effects | CSS lamp cone and pool; pre-made grey covers cross-faded by opacity; the cover's shadow follows the lamp | S5 S6 |
| 17 | Performance as a design constraint | Under 850 KB cold; no 3D assets; no libraries | S20 |
| 22 | Scroll as narrative engine | One deliberate cut from night to dawn paper where reading and help begin; no scroll-jacking | S2 |
| 13 | Per-product universes | Each book's lit pool takes that cover's own tint | S5 S6 |
| 14 | Bespoke imagery, not stock | The owner's own covers, wax-seal photograph and signature only | S6 S9 |
| 16 | Details and easter eggs | Refused: a title in the tab strip leaks on a shared phone. The detail is the lamp's tint carried into the panel and menu | S7 |
| 15 | Sound designed with the visuals | Only the existing meditation, only on tap | S4 |
| 18 | Prototype before building | This scheme, the comps, the blind critic | S23 |
| 11 | Unconventional navigation, user-tested | **Refused**: no user testing is possible here; standard labelled nav | S4 |
| 1, 2, 3, 6, 9, 12 | WebGL medium, shader UI, procedural assets, video handoff, physics, brand glass | Refused: weight, safety, nothing to host them | matrix |
| 8 | Playable site | Refused: gamification is against the books' stance | matrix |
| 19, 21 | Domain accuracy; subvert category cliché | Applied: definitions come from the Decoder's own published text; refuses the "calm teal crisis site" look | S22 |

The one-sentence idea a stranger understands: **a dark room, one lamp, and the name of the thing that was happening to you, with the books that explain it lit on a shelf.**

## S0. Concept, order of the page, principles {#S0}

- **Reader state:** possibly in danger, possibly on a shared phone, possibly just curious. The first screen must feel safe before it feels impressive (behavioral-ux rule 2).
- **Order (problem → pattern → exit):** Hero (the pattern named) → Library (what is happening to you, then the books) → Tools (look it up, work through it) → Workshop → Music → Sources → About → Support → FAQ → Help → Footer.
- **Leitmotif:** light equals attention, everywhere. Lit means "you chose this". The lamp pool is the only glow; the coral Leave now is a colour, not a glow.
- **One accent:** warm coral `#ff8272` is reserved for safety only (Leave now, crisis lines). It never decorates.
- **Signature move (the screenshot frame):** the reader taps the sentence that sounds like their week; the room's lamp swings onto one grey book, it comes into colour, and a pattern name swells from small to huge in Newsreader's optical-size axis with its plain definition under it. Then the kept book-opening flight carries that book into its panel.
- **Principles statement:** (1) Every effect belongs to the lamp: if it is not light, shadow or depth, it is not on the page. (2) Everything that moves can be stopped, and no audio ever autoplays. (3) The exit is always on screen. (4) Plain words before clever ones. (5) The first ten seconds are a cinematic opening, and the page is fully usable from the first frame.
- **Deliberately not:** gold-on-black, mesh gradients, glass, bento, 3D, particles everywhere, carousels, marquees, pendants (they belong on the Portals page), the Rose Lotus, weapons, the faceless hat-man more than once.

## S2. Light model: night rises to dawn {#S2}

- The page is a night that ends in morning. The ground rises from night `#06070b` through the library and tools to dawn paper at About, Support, FAQ and Help, by a native scroll-driven CSS gradient (`animation-timeline: view()` inside `@supports`; 0 KB script; stepped colours without support). It carries meaning: you start in the dark, you finish in daylight with help.
- Paper keeps the same grain (multiplied) so night and dawn are one material. A deliberate empty 96 px beat of paper before About. Footer returns to ink.
- Paper tone is chosen in comps (`#f2ede1` baseline; `#e8e1d1` under Calm).
- Scroll-linked motion: this gradient, the 2 px reading hairline, and lit-cover reveals. No scroll-jacking.

## S3. Tokens {#S3}

**Colour** (hex, contrasts measured by script, all AA or better):

| Token | Value | On | Ratio |
|---|---|---|---|
| night bg | `#06070b` | ink `#efe9db` | 16.63 |
| night dim text | `#b4afa3` | bg / card `#11151d` | 9.21 / 8.36 |
| night faint | `#8e897e` | bg / card | 5.78 / 5.25 |
| leave-now text `#1a0804` | on coral `#ff8272` | | 8.04 |
| coral | on night bg | | 8.33 |
| paper `#f2ede1` | ink `#17140e` | | 15.73 |
| paper dim `#4d473b` | | | 7.88 |
| paper faint `#6a6354` | | | 5.10 |
| paper card `#fbf8f0` | ink | | 17.31 |
| dawn paper2 `#e8e1d1` | ink / dim | | 14.11 / 7.07 |

Coral is never the only signal. No text sits on a translucent surface.

**Type** (two families, both open licence, self-hosted, subset, variable axes trimmed):
- **Newsreader** (display and reading; optical size 8–72). Chosen over Instrument Serif and Fraunces because those two are the commonest tells of a generated page.
- **Hanken Grotesk** (interface). A neutral grotesque, chosen over trendier faces so it never competes with the names.
- Scale (px at 390 / 1440): hero name 76 / 176; h2 36 / 64; h3 24 / 32; body 18 / 20; small 15 / 16. Nothing under 15. Leading 0.92 display, 1.6 body. Measure 60–66 characters for reading. `text-wrap: balance` on headings, `pretty` on paragraphs. Tabular lining numerals for counts. Tracking tightens with size. Sentence case; eyebrows are short, spaced capitals and used sparingly.
- Fallbacks tuned with `size-adjust` and ascent/descent overrides so nothing jumps.

**Space:** 8 px grid; section gap 96 / 160; page gutter 20 / 48; max line 66ch.
**Shape:** pills for buttons, 16 px radius for cards, 3 px for covers. **Elevation:** three levels (flat, card, dialog); covers get a two-layer shadow.
**Motion tokens:** `--ease-out: cubic-bezier(.23,1,.32,1)`, `--ease-io: cubic-bezier(.77,0,.175,1)`; durations 120 / 250 / 400 / 820 / 1600 ms (see S17).

## S4. Header, menu, navigation {#S4}

- Fixed header with **two** controls and a wordmark: wordmark left; **Menu** (text label) and **Leave now** (coral, 48 px) right. Calm and Meditate moved into the Menu (critic: four controls crowd the thumb zone and the exit on a 390 px screen). Meditate also appears as "A quiet minute" in the hero, and only once the meditation transcript exists (see S19).
- Nav labels: Books, Tools, Workshop and music, About, Get help. Desktop shows them inline with a visible current-section mark (scroll-spy). Phones open a native `<dialog>` drawer with the same labels, 56 px rows, Calm switch at the top, Close button, focus trap, Esc to close.
- A 2 px reading hairline under the header (scroll-driven CSS).
- **Leave now is always one tap, even with a dialog open:** every dialog and the Menu drawer carries its own Leave now button as its first control (a modal dialog makes the header inert, so it cannot rely on the header). Skip link first. `Esc` with nothing open leaves the site (`location.replace('https://google.com')`); with a dialog open it only closes the dialog.
- Header scrim is a gradient; it never hides on scroll.
- Gap: label order is not validated by card sort or tree test (none can be run here).

## S5. Hero: the lamp ignites {#S5}

**Owner correction (2026-12-16): the hero exists to wow a first-time visitor. Revision 3's hiding, neutering and "nothing moves until you tap" are withdrawn.** Safety stays only as the owner's own invariants: Leave now, Calm, reduced motion, no flashing, no autoplay audio.

**The load sequence (about 4 s, plays once, a camera move, not a loader):**
1. 0 s: black. A single warm point of light blooms at the top right (opacity and scale, 900 ms, ease-in-out, no strobe).
2. 0.6 s: the lamp cone unfolds across the room; volumetric depth from layered conic masks and a real-time dust field in the beam (about 300 motes, raw WebGL, ~3 KB).
3. 1.2 s: the shelf rises into view in 3D perspective (CSS 3D, `translateZ` and `rotateX`, five covers on a plank with a soft reflection), the camera slowly pushing in (scale 1 → 1.06 over 8 s, then holds).
4. 1.8 s: the first pattern name is typeset huge, 176 px at desktop and 76 px on phones, **set letter by letter by the optical-size and weight axes** swelling in (variable-font axis animation on one element, not split text, so screen readers read it whole), with its plain definition under it.
5. 3.4 s: Start here and A quiet minute settle in.

**Then it lives:** every 7 s the lamp walks to the next book: the old cover drops into grey over 1.6 s while the new one comes into colour in 250 ms, the dust catches the new light, the name re-sets with the same axis swell, the pool tint changes to that cover's colour. Pause is visible and obvious. Pointer parallax on desktop (covers shift by depth, 12 px max, eased); phones get a slow autonomous drift (no gyroscope, no permission prompts). Swipe or tap a cover and the lamp goes there.

**Layers (counted for the budget):** lamp system (cone, pool, dust, directional cover shadow) = one feature effect; film (grain 20%, vignette) = second; 3D shelf with reflection and camera push = third. The library and everything below use no more than two at once.

**Pairings** (Pattern name ↔ book, definitions from the Decoder's published text): At Will ↔ Gaslighting; Feminine ↔ The silent treatment; Silence ↔ Coercive control; more written before the build.

**Layout at 390 × 844:** the name takes the upper third; the lit book sits centre-low, large (the covers bleed off the right edge to suggest the shelf continues, with the lit one fully in view); the actions sit in the lower half. **At 1440 × 900:** the name runs full width at the top; the shelf spans the bottom right in perspective; the cone comes from the top right and crosses the type.

**Start here** scrolls to the library and moves focus to the "What's happening?" group. **A quiet minute** starts the meditation on tap only (still gated by its transcript). **Calm** and `prefers-reduced-motion` give the finished composed still: lamp lit, name set, no dust, no camera push, no walk. That still must itself be screenshot-worthy.

**Frame the jury screenshots:** the cone raking across a 176 px italic name, one saturated cover lit against grey ones, dust glowing in the beam.

## S6. Library: a real shelf of spines {#S6}

- Heading "What's happening?" with five situation chips and one search field (48 px, 16 px text, 120 ms debounce) matching titles, descriptions, shelf names **and tactic names and also-called names** ("gas" finds Gaslighting and does not hide Tools). Zero results: plain message and a button that clears the filter.
- Each shelf is a row of **covers standing on a plank** with the title in **horizontal** text under each (vertical spine text was cut as a legibility risk). On phones a shelf shows two large covers at a time in a vertical stack of shelves, not a carousel; on desktop up to five. Hover, focus or tap raises the cover and the lamp falls on it (the first half of the kept flight). Calm, forced-colors and print show the same covers without the plank.
- Covers are dark-adapted (pre-made greyscale WebP cross-faded by opacity, 250 ms lit and 1.6 s fade-back); all lit under Calm and reduced motion. The 14 books are not put in identical cards.
- The owner's own signed covers; no new illustration. Under 6 px lift only on hover-capable devices.

## S7. Book panel (kept: "off shelf physics") {#S7}

- Kept as built: the cover lifts out of its slot, turns in the air and lands where the panel's cover sits (clone image `position: fixed`, 820 ms Web Animations API, mid-air at 38%, anticipation lift of 40 px), then the description rises line by line (65 ms stagger over 700 ms).
- Panel contents: shelf name, title, hook, about, "What you get", "Best for", actions (Read, and the next book where it exists). First-entry URLs are the verified ones (feminine, children, scale, wook, fractal, fracture); the rest read "Open the book".
- A native `<dialog>` with the phone sheet at full height. Focus goes to the title; Esc and a visible Close return focus to the cover that opened it; `history.replaceState` only, `#book-<slug>`, never `pushState`. The flight cancels cleanly if closed mid-way. Reduced motion: cross-fade only.
- The tab title never changes (a book title in the tab strip or task switcher would leak on a shared phone). The visible detail instead: the panel and Menu take a faint tint of the open book's cover. `replaceState` writes `#book-<slug>` only while the panel is open and the hash is removed on close, so history keeps a clean URL. Leave now is the panel's first control.

## S8. Tools: Pattern Decoder and The Root {#S8}

- An equal-height pair: **Pattern Decoder** (335 tactics) and **The Root** (18 steps). The Root is drawn as 18 dots in a row, in light on dark.
- **Look up a pattern**: an index of real tactic names set as large type; each name is a button that opens an inline definition (the Decoder's published sentence) and a link to its page. Seven of the eighteen names have no Decoder page and link to /topics#… .
- The only motion here is the weight rising to 520 as a name is hovered, focused or opened; no scroll-driven weight shift.

## S9. Workshop and music together {#S9}

- One wax-seal photograph from the owner's own work (real image, 2:3 or 4:3, WebP, explicit size), the Portals and NFC guide linked as plain text. No pendants on the home page. A single sentence of copy, flagged for owner approval.

## S10. Music (The Listening Room) {#S10}

- A quiet band naming the real shelves (The Reckoning, The Descent, The Frequency, The Dragon Cycle, The Festival Floor, The Tender Room) as links, with the track count (176) as a tabular numeral. Nothing plays here. Reachable from nav and footer.
- **Open flag:** the data file currently has Music hidden. Unhiding is a content decision that touches `design/hub-v18/data.json`; I will do it in the build and say so, since the order requires Music in nav and footer.

## S11. Sources {#S11} (`#sources`)

- The single place for the master list; the Sources cover is the one use of the faceless hat-man. Plain list with links, 44 px rows.

## S12. About the author {#S12} (`#about`)

- The founder story verbatim from `about_content.py` (Prose Lock; steelman-audit must pass), with the signature image, at a 60–66 character measure, first-letter drop cap by CSS only. No words changed.

## S13. Support and feedback {#S13}

- One block after the books: tip jar links (once, quiet, no pop-up, no counter, no scarcity) and the existing note form: visible labels, email optional, plain inline status line, no toast. Copy follows the voice profile: short, plain, "you".

## S14. FAQ {#S14}

- Four real questions in native `<details>`: Is it really free? Does this site track me? How do I leave quickly? What is the Pattern Decoder not? Plus FAQPage JSON-LD. No answers invented beyond the owner's existing statements; any new answer wording is flagged for approval.

## S15. Get help {#S15} (`#help`)

- In daylight. Crisis block at 16 px or larger: 911; 988; 1-800-799-7233; Text START to 88788. Each is a 48 px tap target. Content notes before the books that need them sit next to the book, not here. Leave now sits at the top of the screen and these lines are in the page flow, so they can never overlap.

## S16. Footer {#S16}

- The ground returns to ink. Five short columns (Books, Tools, Workshop and Music, About and Sources, Help), 44 px links, the licence line, and Shae's real signature large as the closing image. No Esc hint here (it is in FAQ and the Help block); no marquee; no newsletter; no on-page version note.

## S17. Motion specification {#S17}

| Moment | Property | Duration / easing | Notes |
|---|---|---|---|
| Room enters | opacity | 900 ms, ease-out, once | no flicker |
| Lamp lights a cover | opacity (grey → colour) | 250 ms, ease-out | |
| Lamp leaves a cover | opacity | 1600 ms, ease-in-out | slow-motion decay |
| Name swap | opacity + 12 px translateY | 400 ms | |
| Underline draw | clip-path | 500 ms | |
| Press | transform scale .97 | 120 ms | every button |
| Book flight | transform (WAAPI), arc | 820 ms | cancellable |
| Description rise | opacity + translateY 12 px | 700 ms, 65 ms stagger | |
| Section reveal | opacity + translateY 12 px, once | 400 ms | never hides content with scripts off |
| Dialog open | `@starting-style` | 250 ms | |

One thing moves at a time; only transform and opacity animate; `will-change` is applied only to the lamp cone while it moves. Exits are faster than enters. All motion tokens are named CSS variables. Calm and reduced-motion remove everything self-running; the scroll-linked reading hairline stays.

## S18. Safety model {#S18}

- Leave now is always on screen; Esc leaves when nothing is open; no hover-only controls; no autoplay anywhere; no flashing (nothing changes brightness faster than 3 times a second and nothing flashes); no cookies, storage, service workers or tracking except the sanctioned Cloudflare beacon; tab title and description are neutral; no `pushState` so Back does not trap the reader; trauma-informed: choice, no surprise, no urgency language.

## S19. Accessibility {#S19}

- WCAG AA minimum and AAA for body text where the colours allow. 48 px targets, 16 px or larger text with nothing under 15 px, visible focus rings, skip link, landmarks, one h1, ordered headings, accessible names on every icon control, live regions for search results and Calm state, focus moves to a book's title when its panel opens and back when it closes.
- `prefers-reduced-motion`, `prefers-contrast: more`, `prefers-reduced-data`, `forced-colors` (real borders), print stylesheet (Help and Sources first), zoom to 400%, text-size scaling in rem, logical properties so right-to-left works.
- **Gate:** the meditation needs a transcript for deaf and hard-of-hearing readers. The Meditate controls do not ship until the transcript is supplied or written and approved by the owner. Until then the button is simply absent, not disabled.
- Tools: axe-core scan and keyboard walk in Playwright; better-accessibility and web-accessibility skills run on the built page.

## S20. Performance budget and verification {#S20}

- Cold load under 850 KB transferred, with fonts, images and the one script included; CSS inline; one hashed script; hero cover `fetchpriority=high`; all other images lazy with explicit width and height; `content-visibility: auto` below the fold; speculation rules at moderate eagerness; two preloaded font files; `font-display: swap`; WebP covers in 340/480/760 widths via srcset; the lamp is pure CSS, so no script runs for it.
- To prove (after the build, not now): zero console errors and warnings at 1440 × 900 and 390 × 844; transfer size measured; storage and cookies empty; every target ≥ 44 px (aim 48); no horizontal overflow; nothing stuck at opacity 0; Leave now never overlapping the crisis lines; frame time of the lamp swing and book flight in Chromium (this container has no GPU, so real phone frame rate **cannot be proven here** and will be reported as unproven).

## S21. SEO, schema, sharing {#S21}

- JSON-LD: WebSite, Person, Organization, ItemList, Product/Brand (Workshop), FAQPage; one title and description (neutral); existing OG image and favicon set; hash links for books; `sites.json` ledger updated, with no on-page version note.

## S22. Voice and copy {#S22}

- Plain words, sentence case, "you", no hype, no urgency, no clinical shorthand where a plain name exists (the silent treatment, not DARVO, on the hero). A copy deck with every new line is written during the build and **every new line is flagged for the owner's approval**; the founder story and all book titles are verbatim. Words: books, entries, projects; never "chapters". The no-ai-slop skill runs on all new copy.

## S23. Audit plan and slop matrix {#S23}

Checks recorded after the build, never self-scored:

| Gate | Method | Status |
|---|---|---|
| All 1,966 catalogue names decided | `scripts/design-coverage.py` | run this turn: 0 undecided |
| Every USE/ADAPT row maps to a section here | same script | run this turn |
| Failure modes F1–F14 (07) | written walk-through, below | below |
| Slop tells (frontend-design list) | below | below |
| Substitution, squint and greyscale tests | screenshots read by me | after build |
| `node scripts/design-gates.mjs` | script | after build |
| Blind critic (jury skill), fresh each pass | sub-agent, scorecard saved | **after this scheme, then after each build pass** |
| steelman-audit (story verbatim), `npm run doctor` | scripts | after build |

**Slop walk-through (planning-level, not a score):**
- Cream and terracotta serif: partly at risk (dawn paper is cream; coral is safety-only and never on paper as decoration). Flagged for the critic.
- Near-black plus one acid accent: our coral is semantic, not decorative; flagged risk F4/F10 (gold on black) avoided by using no gold.
- Broadsheet hairlines / identical rounded cards / grey shadow kit: cards share a shadow but covers carry the identity; flagged as a residual risk for the critic.
- Template chrome (all-caps eyebrow on every heading, middle-dot strings, "→" on links, mono labels): one short eyebrow per band at most; no arrows; no mono face.
- Single word italic/colour in a headline: the hero is a whole sentence; the pattern name appears only after the reader chooses.
- Numbered 01/02/03 where content is not a sequence: only The Root's 18 steps are numbered.
- Effect soup (F1): ≤ 3 effects per screen, ≥ 30% of the page quiet, never more than two loud sections in a row.
- Portability test: swap in another brand's name and the hero fails (it depends on the owner's books and the Decoder's definitions); the lamp-as-attention idea is specific to this subject.
- Cognitive three-question check: attention (one lit book, one action), memory (labels visible, five chips), clarity (the first screen is a name and its meaning).

## S24. Changes after the first blind critic {#S24}

Critic scored the plan Design 6, Usability 8, Creativity 5, Content 6 (a sub-agent's reading, not a site score). Accepted and applied: static reader-chosen hero (no rotation); dust, grain, vignette, reflection and gradient fade cut; the cover's shadow now follows the lamp; spine shelf instead of cards; header cut to Menu and Leave now; transcript gate on Meditate; optical-size swell as the typographic moment; unproven count claims removed. Not accepted: folding Workshop and Music into one "Also here" row is applied, FAQ is kept short rather than cut (the Decoder question and "does this track me" are safety information). Still open from the critic: measured budget (needs the build), a real display-type decision beyond the optical-size swell (to test in comps).

## What I have not decided and cannot prove from here

- Whether coral underline or any accent should appear in the hero (decided: neutral line).
- Phone frame rate of the lamp swing and flight; real-reader comprehension of the nav labels; the meditation transcript; the final five pairings; the wax-seal photograph choice. Each is listed so it is not mistaken for done.

## S25. Second critic (revision 3) {#S25}

Scored the plan Design 6, Usability 8, Creativity 6, Content 7 (a sub-agent's reading of the plan, not a site score). Applied: cold-load frame designed as its own still (lamp resting, one-time swing in); neutral first-screen wording with None of these and Hide these; choice never stored; tab-title detail removed; vertical spines removed for horizontal-titled covers; softer paper and a tested hard cut; Leave now inside every dialog. Not resolved: a bolder display-type decision (to be tested in comps before the build); whether the cut needs a physical edge.

## S26. Owner correction: wow first {#S26}

On 2026-12-16 the owner said the home page is not being softened for safety: it exists to wow first-time visitors with layout and high-end design. Effect: S5 restored to a cinematic opening (ignition, 3D shelf, dust, grain, camera push, walking lamp, axis-swelling type); S2 restored to the night-to-dawn scroll; the neutral-sentence, "Hide these" and static first-state decisions are withdrawn. Safety remains only as the owner's own invariants (Leave now always visible, Calm, reduced motion, no flashing, audio on tap, crisis block). The tab-title detail stays refused because it is a privacy leak, not a wow feature; a visible detail replaces it (the lamp tint carried into the panel and Menu). Both critics' notes that cut spectacle are overruled where they conflict with this order; their notes on the cold-load frame, the display-type decision and the paper tone are kept as comp tasks. Revision 3's critic scores no longer describe this plan; a new blind critic pass is needed.
