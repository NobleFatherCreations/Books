# The Loop: three schematics, audited, compared

Status: paper design only. Nothing here is built. Nothing is scored by the jury skill. The audit below is **my paper judgement against stated evidence**, not a jury score. Real scores come only after a build and a blind `jury` run.

Inputs: `docs/directives/ACTIVE.md` (owner order), `TECHNIQUE-INVENTORY.md` (what survives), `benchmark/benchmark.json` and screenshots (10 sites; evidence limits stated in the inventory), the book's own stance (no progress, no streaks, no motion at rest, nothing stored).

Constraints common to all three (non-negotiable): prose byte-identical to `content/loop-v2`; no dependencies; no canvas; one accent; Fraunces-class reading serif; Leave now top-level and on Esc; AAA on both surfaces; 44px targets; zero storage; <750 KB; works without JS.

---

## Schematic A: "The Readout" (instrument that tells the truth about itself)

**Territory:** the book's own metaphor made literal. The Loop says a machine learns you from signals. This page shows, in plain rows, the signals your browser hands every page, and that this one keeps none.

**Signature moment:** the "What this page can see" ledger on the cover: window size, pointer type, colour scheme, motion preference, language, time zone, referrer, "0 items in storage, 0 cookies". Read once in your browser, shown, never sent. It is the only place the site speaks in first person about you, and it is something you can verify in DevTools.

**Structure**
```
COVER (1 screen)
+---------------------------------------------------------------+
| LOOP        [Search] [Help]                        [Leave now] |  top bar, tick-ruler edge
|                                                                |
|  The machine           +-----------------+                     |
|  that learns           |  what this page |                     |
|  you.                  |  can see        |   dot-grid ground   |
|  (display serif)       |  window 1440x900|                     |
|                        |  pointer fine   |                     |
|  [Start reading]       |  0 in storage   |                     |
|  [Contents]            +-----------------+                     |
+---------------------------------------------------------------+
CHAPTER (reading)
+----------+------------------------------+---------------------+
| On this  |  Part / Chapter (location)   |  margin: pattern    |
| page     |  60-68ch serif, 18/21px      |  callout, non-      |
| (rail)   |                              |  destructive        |
+----------+------------------------------+---------------------+
```
**Type/colour:** Fraunces (reading, display), IBM Plex Mono (readouts only, capped). Instrument `#0b0e12`/paper `#f4efe4`. One blue accent. Dot-grid ground (C3).
**Techniques used (IDs):** T1 T6 T7 T8 T11, L1 L2 L4 L7, C1 C2 C3 C8, F2 F5, M2 M5 M6 M7 M10, U1 to U5 U8, I1 to I6, A1 to A6, P1 P2.
**Cost:** most of it is already prototyped in v6 (restyle on the shared engine), so lowest risk.

## Schematic B: "The Plate" (the book as a printed object)

**Territory:** print and publishing, the press.stripe.com move without WebGL. A book on a shelf: spine, edition, colophon. Each part is a "plate" with a big condensed italic title; UI in bracketed small caps (`[ CONTENTS ]`).

**Signature moment:** the cover as a static CSS-3D book object (thickness, spine, paper edge) with the title set vertical on the spine, over a soft tinted ground; chapters listed as plates with edition numbers.

**Structure**
```
COVER
+---------------------------------------------------------------+
| THE CATALOGUE  VOL. I                    [ CONTENTS ] [ LEAVE ]|
|                                                                |
|        +-----+--------------+       THE LOOP                   |
|        |spine|  cover face  |       The machine that           |
|        | |   |              |       learns you                 |
|        +-----+--------------+       [ Start reading + ]        |
+---------------------------------------------------------------+
PART INDEX: large condensed italic part titles as stacked plates
```
**Type/colour:** condensed display serif (not in repo; supply unverified), Plex Mono brackets, tinted ground.
**Techniques used:** T3 T4(heavy) F4 C1 C2 L7 M6, U1 U8.

## Schematic C: "The Margin" (reading-first, annotation as the system)

**Territory:** editorial reading culture (The Marginalian, Aeon, Wait But Why). The architecture is the text with a margin that carries everything else: pattern callouts, definitions, cross-references to the Weighing and Pattern Decoder, "On this page". Plain flat ground, no instrument motif.

**Signature moment:** a pattern in the text is underlined; in wide layouts its note sits in the margin level with the line, on narrow screens it opens below the paragraph. Nothing is hidden, nothing moves.

**Structure**
```
+----------+--------------------------------+-------------------+
| Part nav |  Heading (serif, 28-40px)      |  margin notes     |
|          |  body 19.2/1.6, 580-640px      |  aligned to the   |
|          |  [pattern] underlined          |  line they cite   |
+----------+--------------------------------+-------------------+
```
**Type/colour:** one reading serif, one grotesk for UI; flat warm ground; highlight-yellow device (Marginalian uses yellow highlight: E2).
**Techniques used:** T1 T6 T7 L1 L4 C1 C2 M6 M10, U1 U2 U8, I1 I2 I6.
**Risk:** the most orthodox choice. Few memorable frames, so it is weakest on Creativity (20% of the Awwwards weight).

---

## Audit

Method. Each criterion is scored 1 to 5 as a pre-build estimate with the evidence behind it. Weights follow the Awwwards system (Design 40, Usability 30, Creativity 20, Content 10) with an extra gate for the owner's hard constraints. "Evidence" names where the claim comes from. These are estimates and can be wrong; the post-build blind jury overrides them.

### Against award-winner and top-site patterns (E1/E2)

| Benchmark pattern | A Readout | B Plate | C Margin |
|---|---|---|---|
| One signature moment a stranger can describe (E1 rule 3) | 5: live ledger | 4: object cover | 2: margin notes are quiet |
| Type as active design (Aeon 72px serif, Stripe light display, E2) | 4 | 5 | 3 |
| Every static frame a poster (E1 rule 2) | 4 | 5 | 3 |
| Reading-first discipline (Marginalian 580px / 1.6 lh, E2) | 4 | 3 (display-heavy) | 5 |
| Idle/alive state without distraction (E1 patterns) | 4: one dial | 3: static object | 2 |
| Beats benchmark on reduced motion (only 3 of 9 have rules, E2) | 5 | 5 | 5 |
| Not on the AI-tell list (E1 art-direction) | 3: Fraunces + mono labels + dark/blue are known defaults | 3: mono brackets + tinted gradient | 4 |

### Against the directive and the book (hard constraints)

| Constraint | A | B | C |
|---|---|---|---|
| Book stance (no progress/streak/motion at rest, nothing stored) | 4 (one declared dial exception) | 4 (marquee refused, static) | 5 |
| Zero-dependency / no canvas / <750 KB feasible | 5 | 4 (3D CSS object + new fonts) | 5 |
| AAA both surfaces, 44px, zero overflow at 320 and 200% | 4 | 3 (vertical spine title, bracket UI at 15px) | 5 |
| Trauma-informed tone (no decoration that stares, no menace) | 4 | 4 | 5 |
| Prose parity and reuse of shared engine | 5 | 4 | 5 |
| Font supply verified offline | 5 (fonts already in repo) | **1 (condensed italic face not available/verified)** | 4 |
| Demonstrably unlike the live v5.1 | 4 | 5 | 2 |

### Weighted comparison (pre-build, my estimate)

| Awwwards-weighted criterion | Weight | A | B | C |
|---|---|---|---|---|
| Design | 0.4 | 4.0 | 4.2 | 3.4 |
| Usability | 0.3 | 4.5 | 3.6 | 5.0 |
| Creativity | 0.2 | 4.6 | 4.2 | 2.4 |
| Content | 0.1 | 4.0 | 4.0 | 4.5 |
| **Weighted /5** | | **4.25** | **4.01** | **3.78** |
| Hard-constraint gate (any 1 fails) | | pass | **fail until a font is sourced** | pass |

A is the strongest overall. B has the best frames but fails a gate it cannot clear today (font supply) and scores lowest on accessibility risk. C is safest and weakest on Creativity.

Note on the method's weakness: these numbers are one person's estimate. The gaps (4.25 vs 4.01) are inside the error of a paper audit, so the decision rests on the gates and the signature moment, not on the decimals.

## Verdict: the winning build idea

**Winner: Schematic A, "The Readout", amended.** Amendments pulled from the other two so the idea is stronger than any single schematic:

1. **From C:** the margin becomes the home of pattern callouts and cross-links on wide screens (it is already half-built as the rail). This is the reading-quality fix the dark instrument risks losing.
2. **From B:** one tactile object, but static and cheap: the cover gets a printed-colophon block (volume, edition, version/date) in the same ledger style. No 3D object, no new font.
3. **Fix A's own weakness (AI-tell risk):** drop the mono caps eyebrow everywhere except the ledger and the location readout. Part titles are display serif only. No tracked-caps labels above headings.
4. **Declared exceptions to flag to the owner** (not slipped in): one slow dial sweep on the cover (stops in Calm / reduced motion), Esc leaves on a single press while the frozen prose says "twice", and the Cloudflare beacon coexists with the ledger's privacy statement (wording must not claim "no analytics").

**Why "10/10" cannot be promised:** the Awwwards bar is set by spectacle that the book's stance refuses (see the refused list in the inventory). A realistic target, checkable after building: zero axe violations, AAA contrast, CLS 0.000, <750 KB, and a blind jury critic score reported as it comes, not adjusted.

## What building would involve (not started)

- Start from the existing v6 draft only where it matches the amended idea; it was built before this audit, on the v1 skin and shared engine, so it is a restyle, not a ground-up rebuild. Say "restyled" in any report.
- Two known open defects in the draft: axe `target-size` on the last rail links; light-mode `.r-loc` contrast on the safety page.
- Unrun checks: blind jury, better-accessibility and web-perf audits, CLS and transfer measurement, prose parity, link 200s, latin-ext glyph coverage, print and forced-colors review.
- No deploy without your explicit go-ahead.
