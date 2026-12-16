# Skill passes: required for every book design (binding)

Written 2026-12-14 after At Will v2, on the owner's words: "Ensure every skill runs so the next 3 books
don't skip what you did and shouldn't have" and "nothing ever should look generic ever".

What went wrong on At Will: the skills were run late, and as **checkers** ("does it pass?") instead of
**idea generators** ("what should this be?"). The result shipped generic fonts (Public Sans + Newsreader)
until the owner caught it from a phone screenshot. Every row below is now mandatory, and
`python3 scripts/design-ledger-check.py design/<book>-v<N>` fails the design until each one is recorded.

## How a pass is run

1. Invoke the skill with the Skill tool (`Books:<name>` when it is scoped), naming the build and the shots.
2. Ask it for **ideas first**: what this book's version of the thing should be. Only then audit.
3. Apply what survives, rebuild, re-shoot, and **read the screenshot** before writing the ledger row.
4. Write one row in the design's `DESIGN-STATE.md` under `## Skill ledger`:
   `| skill | date | idea it produced | what changed (file / selector) |`.
   A row that says "no change" must say why the idea was rejected. "Ran it, passed" is not a row.
5. Any fault a pass finds goes into the design's `REGRESSIONS.md` with a guard, and into
   `docs/design/FIX-LOG.md` if a future book could repeat it.

## The passes, in order

| # | Skill | When | Must output (idea generator) |
|---|---|---|---|
| 1 | `design-director` | first | Track (fix/rescue/new), `REGRESSIONS.md` started, gate command for this book |
| 2 | `impeccable` (shape) | before building | Concept sentence, signature move, budget; detector run on the first build |
| 3 | `frontend-design` | before building | **Three type pairings rendered as a specimen image** and one picked by picture; colour world; never a default face |
| 4 | `taste-skill` | after first build | The every-aspect sheet below, filled in for this book (no row left at browser/default) |
| 5 | `refactoring-ui` | after first build | Score /10 from screenshots; alignment, hierarchy, spacing-scale fixes |
| 6 | `cognitive-design` | after first build | Where the eye lands first on each page type; grouping; what to quiet |
| 7 | `ux-heuristics` | after first build | Nielsen pass on the reader's real tasks (for safety books: leave, call, find) |
| 8 | `web-design-guidelines` | after first build | UI-code findings (labels, focus, forms, touch, dark mode) applied |
| 9 | `emil-design-eng` | after mechanics pass | Durations, easing, press feedback, what must NOT animate |
| 10 | `apple-design` | after mechanics pass | Gesture physics: velocity, rubber-band, interruptible, presentation-value handoff |
| 11 | `find-animation-opportunities` | after mechanics pass | Places that should move (with values) and the ones rejected |
| 12 | `improve-animations` | after 11 | Audit of every motion in the skin; reduced-motion behaviour per item |
| 13 | `impeccable` (critique) | after 4–12 | Fresh critique + detector; each finding fixed or rejected with a reason |
| 14 | `better-accessibility` | before owner review | axe WCAG 2.2 AA both themes; keyboard walk; Escape; names; 200% zoom |
| 15 | `web-perf` | before owner review | Throttled LCP/CLS per page type; font and image weight; preload choices |
| 16 | `copy-editing` | before owner review | Every UI word we wrote (labels, statuses, buttons). Book text is frozen. |
| 17 | `no-ai-slop` | if we wrote prose | Notes, captions, alt text, patch notes. `n/a` only if no new prose. |
| 18 | `impeccable` (overdrive) | after the owner picks a direction | 2-3 ambitious directions shown to the owner, one built, verified by frames (At Will: the copy set + page turn). Check that shared templates do not override it (`document.getAnimations()`). |
| 19 | `ui-ux-pro-max` | after 18 | `--domain ux` searches on what was just built (colour-only meaning, back behaviour, reduced motion, focus not obscured); 375px + landscape. Its palette database is generic: do not take colours from it. |

Only #16 and #17 may be `n/a`, and only with a reason. Everything else runs on every book.
The Gate 3 critic (one agent, Awwwards rubric) comes after all of these, not instead of them.

## Every aspect gets an idea: the anti-generic sheet

Fill this in per book, in `DESIGN-STATE.md` under `## Every aspect`. A row left at the browser or
framework default is a failure. The At Will answer is shown as an example, not as the answer:
**copying another book's row is also generic.** Each book derives its rows from its own world.

| Aspect | Generic tell (banned) | At Will example (Carbon copy world) |
|---|---|---|
| Display face | Inter, Public Sans, Roboto, system-ui, any "safe" grotesque | Bricolage Grotesque condensed, opsz 72, wght 800 |
| Reading face | Newsreader, Source Serif, Georgia, Lora by default | Fraunces opsz 14, SOFT 0; WONK italic for the reader's questions |
| Headings | Bold + bigger only | Stamped form header with a ghost offset in the carbon blue |
| Section containers | Identical rounded cards with soft shadow | A white sheet with one sheet showing beneath it |
| Links | Underline or colour only | Canary highlighter that draws in on hover |
| Buttons | Rounded pill, soft shadow | A key: 3px hard shadow, presses down 3px |
| List markers | Default bullet | Blue slash tally; numbered only for real sequences |
| Focus ring | Browser blue glow | 2.5px dashed rule in the accent |
| Selection | Browser blue | Canary |
| Icons | Raw Lucide/Heroicons | Drawn for the book on the same 24px / 2px grid |
| Progress bar | A thin coloured line | Perforated tape |
| Quote / callout | Left border + italic | Folded corner, accent rule |
| Examples / scenes | Grey box | Lined notebook paper with a rotated stamp |
| Tables | Zebra rows | Carbon-shaded heads |
| Search field | Rounded input | A form line with an italic hint; the button is a key |
| Footer | Grey links strip | A receipt with a torn edge; red rule on the help line |
| Drop cap / first line | None, or a plain big letter | Struck capital in the accent with a canary offset |
| Paper / ground | Flat colour | Grain tile per theme (5 KB) |
| Cover moment | Title on a gradient | Full-bleed art with the title stamped on it |
| Motion | Fade-and-slide-up everywhere | One strike on h1; tray fans 200 ms; press .16 s; nothing else self-runs |
| Dark theme | Inverted greys | Carbon-paper navy with its own canary and grain |
| Discreet / print | Ignored | Plain dull document; shadows, rotation, art off |

Also banned everywhere (from the At Will prompt and still binding): cream #F4F1EA + terracotta;
near-black + one acid accent; ALL-CAPS tracked eyebrows; middle-dot meta strings; monospace micro-labels;
"→" on every link; 01/02/03 on non-sequences; fade-and-slide-up on every section.

## Machine guards that come with this

- `node scripts/design-generic-check.mjs <out> <cover> <chapter>`: the BIG surfaces, light and dark. Fails a neutral ground+container pair, a low-chroma slate/navy/charcoal dark ground, containers that do not separate from the ground, and stock black/white ink in both themes. Run it on comps (`--css`) before building. Details (highlighters, markers) never count toward "not generic"; surfaces do. Design dark as its own material from the start, never as an inversion of light.

- `scripts/design-ledger-check.py <design dir>`: fails if any required skill lacks a ledger row, if
  `REGRESSIONS.md` is missing, if the `## Every aspect` sheet is missing or has blank rows, or if the
  skin's `# FACE` lines name a generic face.
- The design's own `check-faults.js` (copy At Will's): generic-face check on the rendered page, plus one
  check per owner-reported fault.
- `node scripts/design-gates.mjs <url> <outdir> --max 30` on cover, a chapter, contents, the safety
  page and the longest page.
