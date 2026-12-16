# The Loop: technique inventory (before any further building)

Purpose: list every advanced technique that award-level and top sites use, say who does it, give a verdict for *this* book, and say how each would be proven. Evidence sources are named in each row. Nothing here is a score.

**Evidence base, and its limits**
- E1 = the Awwwards skill's reference files (`art-direction.md`, `motion.md`, `typography.md`, `layout.md`, `webgl.md`, `patterns.md`, `quality-bar.md`). These record patterns from 2026 winners. I did not verify them against awwwards.com itself: that site was unreachable from this container (HTTP 000).
- E2 = my own probe of 10 live sites (`benchmark/benchmark.json` plus 20 screenshots in `benchmark/`). I opened these screenshots: landonorris 1440, aeon 1440, press.stripe 1440 and 390, immersive-g 1440, stripe 1440, marginalian 1440. I did **not** open obys, locomotive, gsap, waitbutwhy or the other 390 shots, so I make no visual claims about them. Two captures are unrepresentative: immersive-g was caught on its loader (counter "72"), and press.stripe at 390 shows an empty stage (3D canvas not drawn yet). gsap.com returned a bot-check page ("One moment, please"), so it is **excluded**.
- Probe facts that matter (E2, measured, not described):

| Site | Transfer | Requests | Canvases | Reduced-motion CSS rule | Hover media query | Overflow at 390 |
|---|---|---|---|---|---|---|
| landonorris.com | 4.7 MB | 64 | 21 | no | no | no |
| obys.agency | 2.9 MB | 46 | 1 | no | no | no |
| locomotive.ca | 18.1 MB | 38 | 2 | yes | yes | no |
| immersive-g.com | 17.0 MB | 124 | 12 | no | no | no |
| stripe.com | 1.0 MB | 262 | 2 | no | no | no |
| press.stripe.com | 5.4 MB | 98 | 7 | yes | yes | no |
| aeon.co | 1.8 MB | 102 | 0 | no | no | no |
| themarginalian.org | 3.0 MB | 90 | 0 | no | no | no |
| waitbutwhy.com | 1.3 MB | 121 | 0 | yes | no | no |

**What the probe says for the Loop**
1. The directive's 750 KB / 0 external requests / 0 canvases bar is stricter than every site probed. No winner I measured meets it, so "same as the winners" and "meets the directive" are different tests. We have to beat them on discipline, not copy their weight.
2. Only 3 of 9 measured sites ship any `prefers-reduced-motion` rule. Passing reduced-motion is a place we can be better than the benchmark.
3. The reading-first benchmarks (Aeon 72px serif display at weight 600; Marginalian 19.2px body, 580px measure, 30.7px leading, no canvas, no libraries) get their identity from type, a flat ground and one device, not from WebGL.
4. Stripe uses a light display weight (300) at 48px with -0.96px (-0.02em) tracking. Press uses mono bracket UI (`[ CART 0 ]`), a condensed display serif with italic alternates, and a tinted gradient ground. Lando uses a variable grotesk, a cut-out portrait with fragments and topographic contour lines on a warm off-white ground.

**Verdict key.** USE = fits the book and the repo rules as is. ADAPT = fits in a reduced, safe form. REFUSE = conflicts with the book's stance, the directive or the repo rules (reason given). Proof = how I would check it after building.

---

## 1. Typography

| ID | Technique | Seen at (source) | Verdict | Why / how for the Loop | Proof |
|---|---|---|---|---|---|
| T1 | Display serif with real optical size and negative tracking | Aeon 72/72 serif (E2); Stripe -0.02em (E2) | USE | Titles only; tracking -0.02em at display, 0 at body | computed `letter-spacing`, `font-optical-sizing` per level |
| T2 | Variable-font axis play (weight/width/opsz/SOFT/WONK) | Lando Mona Sans Variable (E2); E1 hover vocabulary | ADAPT | Static axis choice per level, one calm hover shift of weight on links only; no continuous animation | no layout shift on hover (CLS 0); `font-variation-settings` check |
| T3 | Condensed italic display alternates | press.stripe marquee titles (E2) | ADAPT | Allowed for part titles if a licensed or OFL face is on hand; unverified supply | font file present and subset covers book text |
| T4 | Mono "machine voice" labels in brackets | press.stripe `[ CART 0 ]` (E2) | ADAPT | Risk: on the AI-tell list when used on every label. Limit to readouts and controls, never headings or eyebrows | count mono-label elements per page; cap |
| T5 | Neo-grotesk workhorse for UI | Stripe sohne, Lando Mona Sans (E2) | ADAPT | Only if a second family adds something. Repo rule: 2 fonts max | font count = 2 |
| T6 | Fluid type scale `clamp()` | E1 typography.md | USE | Body fixed at 18/21px per directive; only display fluid | computed size at 320/390/1440 |
| T7 | Measure 60-68ch, leading 1.55+ for serif | Marginalian 580px, lh 1.6 (E2) | USE | Directive; already in v5.1 | measured `ch` of paragraph box |
| T8 | Tabular numerals in readouts | E1 | USE | Any numeric readout (window size, time zone) | `font-variant-numeric` |
| T9 | Kinetic type: letter-roll, scramble, split reveal | E1 motion.md | REFUSE | Moves reading text; a trauma-informed book must not animate the prose. Directive: 100% prose readable with no JS | zero text-mutating scripts |
| T10 | Drop caps / hanging punctuation / optical alignment | E1 typography.md | ADAPT | Hanging quotes only; no ornamental drop cap | visual check |
| T11 | Self-hosted woff2, preload, `font-display:swap`, subset | directive; E1 | USE | Latin-ext coverage still unchecked (open risk) | glyph coverage test over the whole text |

## 2. Layout and grid

| ID | Technique | Seen at | Verdict | Notes | Proof |
|---|---|---|---|---|---|
| L1 | 12-col grid, one alignment rule, ragged section rhythm | E1 layout.md | USE | Reading column + a margin column | overlay screenshot |
| L2 | Four-corner frame (fixed UI in corners) | E1; Lando corner UI (E2) | ADAPT | Fixed UI is only the top bar and mobile dock, never over prose; Leave pill never overlaps | bounding-box collision test at 320/390/1440 |
| L3 | Full-bleed hero image | Aeon (E2) | REFUSE | Book has no imagery by design; imagery would be added content | n/a |
| L4 | Marginal / sidebar annotation column | Marginalian sidebar (E2) | USE | Natural home for pattern callouts and "On this page" | no overlap at 200% zoom |
| L5 | Sticky/pinned chapter stage | E1 motion.md | REFUSE | Pinning fights reading and zoom; gives scroll-jacking risk | n/a |
| L6 | Horizontal scroll gallery | E1 | REFUSE | Fails 320px reflow and keyboard | n/a |
| L7 | Index list (title rows with hover preview) | E1 | ADAPT | The chapter index dialog as a list; preview text only on hover-capable pointers | keyboard + touch parity |

## 3. Colour, grounds and backgrounds

| ID | Technique | Seen at | Verdict | Notes | Proof |
|---|---|---|---|---|---|
| C1 | Two surfaces from one rule set (dark instrument, warm paper) | v6 draft; Press tinted ground (E2) | USE | Both AAA >= 7:1 per directive | contrast script on every token pair |
| C2 | Single accent | repo rule; Stripe | USE | One accent; 13 part inks collapse to it | token count |
| C3 | Dot-grid / graph-paper ground | Marginalian dotted ground (E2) | USE | CSS-only radial-gradient; zero cost; reinforces "instrument" without a cliché | no banding, prints clean |
| C4 | Topographic contour lines | Lando (E2) | ADAPT | Inline SVG, one asset, static | file size |
| C5 | Film grain / noise overlay | E1 | REFUSE | Lowers legibility, costs paint | n/a |
| C6 | Gradient wash / mesh | Stripe ribbon, Press gradient (E2) | REFUSE | Decorative colour is on the AI-tell list; and the book stance is plain | n/a |
| C7 | Shader / WebGL ground | Lando, Immersive (E2) | REFUSE | Directive forbids dependencies and 750 KB budget; no canvases | zero `<canvas>` |
| C8 | `color-scheme` + `prefers-contrast` + forced-colors | E1 / directive | USE | Required | forced-colors screenshot |

## 4. Effects and materials

| ID | Technique | Verdict | Notes |
|---|---|---|---|
| F1 | Glass / backdrop blur | REFUSE | Contrast depends on what is behind; AAA cannot be guaranteed |
| F2 | clip-path reveals / masks | ADAPT | Only as a dialog open/close and the dial sweep; never on prose |
| F3 | Mix-blend-mode difference UI | REFUSE | Unpredictable contrast; fails forced-colors |
| F4 | 3D CSS book object (spine, thickness) | ADAPT | Press does it in WebGL (E2); a static CSS version of the cover is possible without canvas |
| F5 | SVG line drawing | ADAPT | One-time stroke on the dial at load, off under Calm |
| F6 | Cursor follower / custom cursor | REFUSE | E1 says never hide the native cursor; also a distraction and a tracking cue |

## 5. Motion

| ID | Technique | Seen at | Verdict | Notes | Proof |
|---|---|---|---|---|---|
| M1 | Loader handoff | Immersive loader counter (E2) | REFUSE | Delays reading; the book must be readable immediately | LCP and no blocking overlay |
| M2 | Page transitions (clip-path iris, shared element) | E1 | ADAPT | Native cross-document View Transitions (opacity only, 150 ms) with feature detection; nothing if unsupported or Calm | no console error without support |
| M3 | Scroll-scrubbed / pinned / parallax | E1; Lando | REFUSE | Book stance: no scroll reveal, no progress | zero scroll listeners |
| M4 | Marquee | Press title marquee (E2) | REFUSE | Perpetual motion at rest; also a reading distraction | none |
| M5 | Idle motion on one concept element | E1 patterns | ADAPT | One slow dial sweep on the cover only; stops in Calm and reduced-motion; the book says "no motion at rest", so this is a **declared exception to flag to the owner** | animation none under reduced-motion |
| M6 | Press feedback `scale(.97)` 100-160 ms | emil-design-eng skill | USE | Buttons only, `transform` only | transition properties |
| M7 | Ease-out custom curves, <300 ms for UI | emil-design-eng | USE | One easing token | token count |
| M8 | Spring / momentum / drag | apple-design | REFUSE | No gestures in a reading page; drag needs alternatives anyway | n/a |
| M9 | Stagger entrances | emil-design-eng | REFUSE | Same as scroll reveal | n/a |
| M10 | Hover vocabulary (underline draw, fill flood, arrow travel) | E1 | ADAPT | Underline draw and colour/weight step only, inside `@media (hover:hover) and (pointer:fine)` | media query present |

## 6. Interaction and UI components

| ID | Technique | Verdict | Notes |
|---|---|---|---|
| U1 | Chapter index dialog with filter, aria-current, Previous/Next, focus trap + restore | USE | Directive; built in v6 draft and reproduced there; needs re-proof |
| U2 | Reader settings (surface, scale, calm) without storage | USE | Carried in followed links only; document the "settings reset when you type a URL" cost honestly |
| U3 | Live "what this page can see" ledger | USE | Strongest idea on the table: it makes the book's claim demonstrable. Read once, display only, nothing sent |
| U4 | Hover peek card on chapter links | ADAPT | Only for chapter links; touch users get plain navigation |
| U5 | Command palette (Cmd-K) | ADAPT | The index dialog already filters; bind `/` and Cmd-K only if it adds no discoverability cost |
| U6 | Return chip / bookmark | REFUSE | Needs storage; book says no stored position |
| U7 | Reading-progress bar | REFUSE | Book states none; owner chose location-only |
| U8 | Leave now (+ Esc) to `location.replace` | USE | Directive; flag the conflict with the frozen prose "press Escape twice" |

## 7. Information architecture and navigation

| ID | Technique | Verdict | Notes |
|---|---|---|---|
| I1 | Part / chapter / section location readout | USE | Owner-approved telemetry |
| I2 | Trunk-test orientation on every page (site, page, sections, options, where am I, search) | USE | Run as a manual audit on 5 page types |
| I3 | Cross-links to The Weighing and Pattern Decoder | USE | Shelf only; verify each route returns 200 |
| I4 | Hash sync `#chapter-*` | ADAPT | Only `all.html`; elsewhere pages are real URLs |
| I5 | Speculation rules prefetch | ADAPT | Prefetch only same-origin chapter links, `eagerness: moderate` |
| I6 | Hub-and-spoke internal linking | USE | Already the structure |

## 8. Accessibility, performance, privacy (the places to beat the benchmark)

| ID | Technique | Verdict | Proof |
|---|---|---|---|
| A1 | AAA contrast both surfaces | USE | script + axe `color-contrast-enhanced` |
| A2 | 44px targets (24px AA floor) | USE | axe `target-size` + bounding box audit |
| A3 | Focus not obscured, visible focus | USE | tab walk with screenshot |
| A4 | Reduced motion, Calm, forced-colors, print | USE | emulated runs |
| A5 | Zero storage / cookies / service worker | USE | `localStorage.length`, `sessionStorage.length`, `document.cookie` |
| A6 | Zero external requests except the Cloudflare beacon | USE | request log |
| P1 | <750 KB transfer, CLS 0.000, LCP < 2.5 s | USE | `performance` trace, transfer sum (not yet measured on any v6 build) |
| P2 | Valid `Book`/`CreativeWork` JSON-LD | USE | schema validation |

---

## Summary of what survives

USE or ADAPT: T1, T2 (static), T4 (capped), T6, T7, T8, T11, L1, L2, L4, L7, C1, C2, C3, C4, C8, F2, F4 (static), F5, M2 (opacity only), M5 (one element), M6, M7, M10, U1 to U5, U8, I1 to I6, A1 to A6, P1, P2.

REFUSED on principle (not on effort): kinetic text, loaders, scroll-driven anything, marquees, custom cursors, glass, grain, gradients, WebGL, hover-only information, storage-based features, progress indicators.

**What this means for ambition.** The refused list holds most of what produces the "award-site" look. The honest consequence: a Loop built inside these limits wins on typography, one demonstrable idea (the ledger), restraint and measured accessibility, not on spectacle. Any claim of "top 0.01%" has to rest on those, and on a real blind jury pass after building.
