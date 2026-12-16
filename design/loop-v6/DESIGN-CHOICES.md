# The Loop: final design scheme (the blend)

Status: **a scheme, not a build and not a score.** Built from `COVERAGE.md` (all 56 categories), the catalogue's Budget and selection rules (07), the books playbook (13), `TECHNIQUE-INVENTORY.md` and `SCHEMATICS.md`. Per the playbook, nothing is built at scale until three comps exist and you approve the hero direction.

## What I missed earlier
This repo has a binding design process (`docs/design-catalogue/`: 56-category coverage, the Budget, the books playbook, `design-gates.mjs`). I did not use it until now. My earlier "technique inventory" and three schematics were made without it, and the v6 draft was built before any of it. The scheme below replaces them as the working direction. The earlier files stay as evidence.

## Reader state (sets the floor)
Most vulnerable plausible reader: someone who suspects an app, a person or a system is working on them, on a phone, at night, possibly on a shared or watched device, maybe already stressed. Floor: calm, no surprise motion, instant text, a visible way out, nothing that stares back, nothing stored.

## Concept (meaning, not mood)
**"An instrument that reads out its own readings and keeps none."**
The book teaches how a machine learns you from signals. The page shows, once and in plain rows, the signals your browser offers it, then proves it holds none. Everything else is the book standing still while you read.

## The obvious answer, rejected
The obvious answer for "digital, about surveillance" is dark terminal, green or cyan glow, scanlines, glitch, Matrix rain, an eye. Rejected: it is cliché (F10), it performs menace at a reader already afraid, and it contradicts the book's own stance. A second obvious answer, "premium dark with gold or acid accent", is rejected as F4.

## The Budget (07 §2)
| Item | Decision |
|---|---|
| Concept | as above |
| Lead style | **S-34 Technical / data-sheet** (annotation, measurement ticks) on an **S-01 Swiss grid**; this is the catalogue's recipe R2 "Instrument" |
| Supporting influence | **B-23 reading-first** (Aeon / Marginalian: 60-68ch, 1.6 leading, margin notes). Marginalia carries pattern callouts and cross-links |
| Safety floor | Recipe R4 "Quiet crisis-safe" (S-44 gov-grade plain): Leave, calm defaults, no motion needed to understand anything |
| Signature move | **The Readout**: the cover's "what this page can see" rows (window, pointer, scheme, motion, language, time zone, referrer, "0 items in storage, 0 cookies"), read once in the browser, never sent. Describable afterwards in one sentence |
| Type | **Fraunces** (reading and display; pinned by owner decision LO10) + **IBM Plex Mono** for the machine's voice only. Rule: *the book speaks in serif, the instrument in mono*. No tracked-caps eyebrows, no mono headings. Public Sans is retired from the UI (one fewer family) |
| Colour | Two designed surfaces, both AAA: Instrument (`#0b0e12` ground) and Archival Paper (`#f4efe4`). One signal-blue accent. Wax red only for Leave and safety. Default follows the device; reader can override |
| Motion | Two durations (120 / 200 ms), one ease-out, no springs. Utility motion only: press `.97`, link underline draw, dialog open. Reduced motion and Calm are designed versions |
| Feature-effect budget (≤3 per screen) | Cover: dot-grid ground, tick-ruler edge, dial sweep = 3. Chapter: 0-1 (dot grid at 6% only). Safety/contents: 0 |
| Novelty budget (≤1) | The Readout. Everything else is familiar (dialog index, settings, slim bar) |

## Intensity map
| Screen | Intensity |
|---|---|
| Cover | Medium (the only Loud-leaning moment; still static except the dial) |
| Contents / index dialog | Quiet |
| Start part (where are you right now, if it's happening now) | Quiet, safety-first |
| Part opener | Medium |
| Chapter reading | Quiet |
| Step-through demos | Medium (reader-driven) |
| Chapter end | Quiet (the closed ring) |
| Safety / help | Quiet |

Quiet share ≈ 80% of screens, over the 30% minimum; never two Loud in a row.

## The blend: what comes from where
| Source | Taken | Category |
|---|---|---|
| Incumbent v5.1 "Under glass" (already excellent per BOOKS.md; contrast 368 checked, 0 failed) | **Kept:** step-through demos, stop mark, decoders as specimens (Copy removed), print sheets, closed ring at chapter end, open loop in the bar, flat seal, no scroll reveal, one card style, wax red for safety only | 22, 24, 26, 34 |
| Instrument recipe R2 | Swiss grid, data-sheet ticks, tabular readouts, dark/light parity | 6, 11, 19, 31 |
| Aeon / Marginalian (viewed) | Reading measure, margin column, static highlight device for patterns, dotted ground | 6, 10, 19 |
| Stripe Press (viewed) | Bracket-style small controls as an idea (kept to readouts), cover as a typographic object with a colophon block, tinted ground idea (kept as paper tone, no gradient) | 3, 5, 20 |
| Stripe (viewed) | Light display weight with -0.02em tracking for the cover title | 11 |
| GOV.UK / R4 | Calm defaults, large targets, plain one-column fallback | 40, 44 |
| Command-palette convention | Chapter index dialog with filter, Previous/Next, `aria-current=location` | 4, 29, 32 |
| Owner directive | Surface Polarity, Reading Scale, Calm Mode, Leave + Esc, speculation rules, crisis block | 44, 45 |

## What is genuinely new vs v5.1 (so the redesign is not a repaint)
New: the Readout cover; the two-surface system with reader-chosen polarity and scale; Calm Mode; the index dialog with filter; the location readout in the bar; the dock on phones; peek card on chapter links; View-Transition crossfade (if supported). Unchanged by design: everything that makes the book work in reading and in print.
Honest limit: the playbook calls Loop "already excellent" and says the lean is do-no-harm polish. This scheme is an **evolution** that keeps the working devices, not a wholesale replacement. Do not call it "rebuilt from the ground up".

## Candidate scoring for the signature move (07 §3.5: 0-2 each)
| Candidate | Meaning | Reader | Feasibility | Distinct | Cohesion | Total |
|---|---|---|---|---|---|---|
| The Readout (browser signals + "0 stored") | 2 | 2 | 2 | 2 | 2 | **10** |
| Stillness itself (playbook seed; an interface that visibly refuses to hook) | 2 | 2 | 2 | 1 | 2 | 9, **kept as the book-wide behaviour** under the Readout |
| Cover as book object (Stripe Press lineage) | 1 | 2 | 1 | 2 | 1 | 7 |
| Open-ring dial as the hero | 2 | 1 | 2 | 1 | 2 | 8, **kept as a supporting element** |
| Margin-note system | 1 | 2 | 2 | 0 | 2 | 7, **kept as supporting influence** |
| Dark terminal / surveillance look | 0 | 0 | 2 | 0 | 0 | rejected |

Scores are my judgement; the comps decide.

## Rejected on purpose (the lines that stop effect soup)
WebGL and shaders, kinetic or scrambled type, loaders, marquees, scroll-driven anything, custom cursors, glass, grain, gradients, glow, mono eyebrows, card grids, progress or counters, gamification, sound, haptics, storage-based features (return chip, saved position), AI orbs, social counters.

## Failure-mode self-check (07 §1, B1-B11), on paper
F1 effect soup: avoided by budget. F4 template default: risk remains in Fraunces + mono + blue; mitigated by the Readout and the serif/mono rule, **unproven until the substitution test on comps**. F8 fatigue: 80% Quiet. F10 cliché: rejected above. F11 readability: AAA both surfaces and 18/21px body. B2 stealth progress: the location readout shows names, not numbers; no "N of M". B5 card monotony: none. B10 anchors: must be diffed before and after. B11 heavier than before: must be measured (v5.1 first visit ≈143 KB; target stays under 750 KB, aim near the old figure).

## Conflicts you must decide (not slipped in)
1. **Leave target.** Your directive: `google.com`. Playbook rule: blank the page then `about:blank`, and lists "does quick-exit stay `about:blank`" as an open owner decision. v5.1 uses weather.gov. I follow your directive (`google.com`) unless you say otherwise.
2. **Esc.** Your directive: single Esc leaves. The frozen prose says "Escape twice". Prose cannot change without you, so one of them has to give.
3. **Settings in the URL.** Playbook asks for URL-less reading controls that don't persist. The v6 draft carries `?s=&z=&c=` inside followed links so settings survive navigation with no storage. Choose: carry in links, or reset each page.
4. **Dial sweep at rest.** One slow sweep on the cover breaks "no motion at rest". It stops in Calm and under reduced motion. Keep or make it fully static.
5. **Cover moved to Updates in v5 ("owner's call").** The Readout takes the cover; confirm that is acceptable.
6. **The word "ledger".** The Repair owns the ledger grammar. In UI I call the Readout a "readout", never a "ledger".

## Next steps the process requires (none done yet)
1. Three comps at 390x844 and 1440x900 per direction: (a) cover + contents, (b) chapter opener + a page of reading, (c) a hard page (decoder specimen, safety box, print sheet). Directions: this scheme, the incumbent refined (v5.1 + fixes), and one bolder alternative.
2. Your approval of the hero before full build.
3. Build in the generator (skin + engine), never in `library/`; regenerate.
4. Gates: `scripts/design-gates.mjs` (all profiles), `scripts/seo/fidelity.py loop` (text unchanged), `qa`/`a11y.js`/`perf.js`, anchor diff, print check, stance scan for progress elements, then a blind `jury` pass and one independent reviewer given screenshots only.
5. Hand-off: `PHONE-CHECK.md`, `DESIGN-NOTES.md`, `sites.json` version + changelog + on-page updates entry, `MEMORY.md`. No deploy without your word.

Open defects from the earlier draft that apply if it is reused: rail `target-size` on the last links; light-mode `.r-loc` contrast on the safety page.
