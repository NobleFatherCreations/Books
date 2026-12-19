---
name: redesign
description: The one process for designing or redesigning any Noble Father Creations site, book, tool or page. Use whenever the owner says "redesign", "re-design", "restyle", "remake", "overhaul", "design this", "new look", "it looks generic", "make this world class", or names a site and asks for a better design. It replaces every other design process. A script checks each phase, three HUMAN GATES pass only on words the owner typed, and nothing past the hero screen is built without the owner.
---

# Redesign: fifteen phases, three human gates

You are the strategist, engineer, builder and tester. **You are never the judge. Only the owner is.**
A critic may list faults. It cannot approve. Why this is strict: `docs/redesign/ROOT-CAUSES.md`.
On 18 Dec 2026 an earlier version skipped the owner's pick, let AI jurors choose, and built a look the owner rejected.

```
order > before > strategy > references > ideas > directions > [PICK] > spec > hero > [HEROPICK] > build > verify > critic > [APPROVE] > report
```

## Seven laws

1. **The ledger decides.** `python3 scripts/redesign/rd.py pass <slug> <phase>` is the only way a phase ends. `rd.py status <slug>` when unsure, after any context summary, before every message to the owner.
2. **At every HUMAN GATE: output the images and any book-rule conflicts to the owner, run `rd.py wait <slug> <gate>`, then END YOUR TURN IMMEDIATELY. Do not call any tools or sub-agents.** When the owner replies, your first action is `rd.py owner <slug> <gate> <choice> "<their exact words>"`, which records the answer in `owner_decision.json` and logs it in `content/design/OWNER-TASTE.md`. The script checks the words against what the owner really typed. A pick by you, a juror or a sub-agent is refused.
3. **An edit cancels every check before it**, and changing the pictures voids the owner's answer to them.
4. **Only the ledger's words**: `OWNER APPROVED`, `WAITING FOR OWNER`, `REJECTED BY OWNER`, `NOT SHOWN YET`. Never write done, finished, verified, award-level or a score yourself.
5. **No generic CSS guesswork.** Every proportion, type size, colour step and easing curve is derived by arithmetic from a measured reference and written down before code.
6. **Hero first.** After the owner picks a direction, build only the first screen and rework it against the reference until it holds up. No other page exists until the owner approves the hero.
7. **A conflict is the owner's call.** If the order clashes with the site's stance or safety contract, say so at the next gate. Never settle it silently.

Small choices are not questions: decide, `rd.py decide <slug> "<choice and how to reverse it>"`, carry on. If a skill or tool will not load, stop that phase and tell the owner in one sentence.

Standing inputs, read before phase 2: `content/design/HARD-NEGATIVES.md` (what may never come back), `content/design/OWNER-TASTE.md` (the four permanent standards, the Gold Standard studios, every past pick and rejected look) and `docs/design-catalogue/INDEX-FOR-CLAUDE.md` (what to read at each phase).

## 0. Order
`rd.py start <slug> "<owner's message, word for word>"`, `rd.py tools <slug>`, `rd.py set <slug> kind=book|scroll-film|tool|hub|page out=design/<slug>-rd/site base=</path> pages=<first>,<long page>,<safety or densest page>,<list page> text=<snapshot>`.
Find the site (`sites.json` repoPath, `docs/STATUS.md`, `git ls-remote --heads origin | grep -i <slug>` for stranded work). `BRIEF.md`: subject and reader; must keep (functions and promises only, a look is never a must-keep); must not; conflicts for the owner; live state. `REQUIREMENTS.md`: one row per separate thing asked and per must-keep. Nothing ever leaves that table.

## 1. Before
`rd.py verify <slug> --before`. Open every sheet. One fresh agent, pictures only, lists what is generic, templated or unfinished: `before/GENERIC.md`.

## 2. Strategy (no colours, no fonts)
`STRATEGY.md`: `## Reader` (who, device, state of mind, first ten seconds) · `## Job` (the one thing the site does for them) · `## Feeling` (three words wanted, three refused) · `## Content` (every page type and what matters most on it) · `## Site map` (entry, main path, way out, way back, the cross-book thread) · `## First screen` · `## Only here` (objects, materials, places, verbs, documents that exist only in this subject: the design comes from this list) · `## Refuse` (genre clichés and every rejected look in OWNER-TASTE).

## 3. References (measure, do not admire)
Pick **3 to 4 benchmarks from `docs/design-catalogue/TOP-100-BENCHMARKS.md` across at least three different tags** (colour, motion, UI, navigation, interaction, typography), mixing the owner's Gold Standard studios with gap-fillers that fit the subject, plus at least two references from outside the web. Never the same set as the last redesign (the script checks). For each, in `REFERENCES.md`:
`### name` · `tags:` · `seen:` (screenshot you took, a file in `references/shots/`, or "not reachable, from memory") · `measured:` real numbers (column count and ratios, type sizes and the ratio between steps, line length, spacing unit, luminance steps, easing and duration), or "could not, why" · `steal:` one technique · `why here:` the STRATEGY line it serves.
The numbers in the Top 100 file are leads, not facts. Measure before you use one.

## 4. Ideas (wide, then narrow)
1. Run each idea skill with the **Skill tool**, giving it STRATEGY and GENERIC: `impeccable` (shape), `frontend-design`, `taste-skill`, `emil-design-eng`, `apple-design`, `ui-ux-pro-max`. **Running a skill is not using it.** Read the skill's own files, not only its summary: `impeccable` needs `reference/new-work.md` and `reference/craft-floor.md`. In `ideas/<skill>.md` write `loaded:` lines (the skill's files you read), three or more `returned:` lines (what it actually gave back, off-brief parts included) and five or more `- IDEA:` lines for this site, then `rd.py skill ...`.
2. `ideas/CONCEPTS.md`: **twelve seeds**, at least one per lens: object from the subject's world · material · place · a medium outside the web · an era or craft · the reader's own action as the interface · the genre's convention reversed · the site's stance made visible · type alone · image or shader alone · structure alone · time, stillness or silence. Each: `seed:` one sentence, `signature:` the tactile interaction a visitor would describe to a friend, `structure:` how the page is built differently because of it, `verdict: kept` or `verdict: killed, why`.
3. Kill every seed that could belong to another site with the title covered, or that is a colour and font choice with no change to structure.
4. `TECHNIQUES.md`: one row per category `rd.py status` lists; technique, `USE` or `NOT`, and the catalogue section or benchmark it came from.

## 5. Directions (three hero screens, real words)
On 19 Dec 2026 three directions passed every check and the owner rejected them on sight: the skills' ideas never reached the pictures, sizes were picked by eye, and each "object" was a bordered box. Each step below now stops that, in this order, **before** any HTML:
1. `directions/PLAN.md`, `## a` `## b` `## c` (frontend-design's two passes): 4-6 named hex colours, `type:`, a ``` wireframe, `craft:` (the custom shader, procedural SVG or canvas, or spring physics the direction is built on; never stock CSS effects), and `review:` (what in the first plan was a generic default and what changed).
2. `directions/TOKENS.md`, per direction: `scale:` `measure:` (Nch) `leading:` `spacing:`, each with its number and the REFERENCES.md benchmark it was measured from. The page must use that measure and leading.
3. `directions/TRACE.md`, per direction: eight or more `- uses <skill>: "<words from an IDEA line>" -> <selector>` lines, every idea skill at least once; the selector must be on the page. An idea that is not on the page is not used.
4. Build `directions/<a|b|c>/index.html` and `chapter.html` (phone first, self-contained, real words, no face or colour in `content/design/HARD-NEGATIVES.md`). Make the subject's object, do not box it: each page carries a canvas, SVG filter or frame-driven physics.
5. `DIRECTIONS.md`: `concept:` `structure:` `type:` `material:` `signature:` `motion:` `stance:` `risk:` `benchmarks:`.
6. `rd.py verify <slug> --directions`: the sheet gets a second row, **the floor**: the phone screenshots of the measured benchmarks named on REFERENCES `seen:` lines. Open it.
7. One **fresh** agent, given only the sheet, writes `directions/GENERIC-REVIEW.md`: `sheet: <rd.py sheethash>`, every generic, templated or unfinished item as `- ` lines, and `floor a|b|c: at the floor / above the floor / below the floor, <why>` against the benchmark row. Fix and repeat until it says `verdict: no generic items` with no `- ` lines and nothing below the floor.
8. `rd.py pass <slug> directions` then also runs the impeccable detector, the craft-floor lint (`rd.py lint`), the hard negatives and `standards.mjs` on every page. Waive a detector finding only in `directions/WAIVERS.md` with a reason.

## 6. HUMAN GATE: pick
Send `directions-sheet.png` (SendUserFile), one plain line per direction, any conflict, and "Reply A, B, C, a mix, or none." `rd.py wait <slug> pick`. **End your turn.**
Next turn: `rd.py owner <slug> pick <a|b|c|mix|none> "<exact words>"`. **None** files the three as rejected looks and reopens phase 4; add their display and reading faces and grounds to `content/design/HARD-NEGATIVES.md` with the owner's words; after three rejections ask the owner for one site or object they love and restart from phase 3.

## 7. Spec (the arithmetic)
`DESIGN.md`: token front matter (colours, type scale, spacing, radii, motion), then:
- `## Derivation`: the type scale ratio and its `clamp()` formula (min, preferred with `vw`, max, worked out for 320 px and 1440 px), grid proportions, colour steps (OKLCH lightness steps, contrast ratios computed), easing curves and spring values, each traced to a measured reference.
- `## Budget`: one lead idea, one signature move, one type system (display serif, reading face, mono for annotations), one accent, at most three effects per screen.
- `## Signature interaction`: what the hand does, what answers, how it works with reduced motion, its GPU cost. Prefer a custom shader, procedural SVG filter or spring physics built for this subject over a stock CSS effect, when it earns its cost.
- `## First paint and exit`: text readable before any script, font or WebGL; no preloader; where the exit and navigation sit on a phone, always tappable.
- **Markers** (named in DESIGN.md, checked on the hero and the build by `scripts/redesign/standards.mjs`): `data-exit` on the always-visible exit control, `data-signature` on the signature interaction, `data-thread` on the cross-book thread (links to the library and the Pattern Decoder).
- **Allowed tools** on disk in `tools/vendor/` (see its README): GSAP 3.13 + ScrollTrigger, Lenis 1.3.32 (showcase surfaces only), Three.js r187 (190 KB gzipped: only when the hero truly needs 3D; a single shader needs raw WebGL, not the library).
`STRUCTURE.md`: `label: redesign` or `restyle`, honestly; a text wireframe per page type, phone and desktop; `## Rebuilt` (four or more structures for a redesign); `## Kept`.
**Banned mechanics** (each shipped a fault): images inside a scaled or `will-change` parent · `will-change` or filters on many small elements · canvases sized by percentage · re-layout on every resize · text positioned by script along the scroll · smooth-scroll on reading text · values that snap back under a damped follower · reduced motion as a stripped page · more than one WebGL canvas, or one that keeps drawing off-screen.

## 8. Hero (one screen, reworked against the reference)
Build only `hero/index.html`, carrying the picked direction's trace into `hero/TRACE.md` (same format, selectors on the hero). The craft-floor lint and hard negatives run on it. Put the measured benchmark's screenshot at `hero/reference.jpg`. `rd.py verify <slug> --hero` writes `hero/side-by-side.jpg` (reference left, ours right) and fails on outside requests, script errors or no text before scripts. **Open the picture every round.** In `hero/AUDIT.md` argue against your own work: `round N:` what was weaker than the reference and what changed (three rounds at least), then `## Reference fidelity`, `## Phone GPU and memory`, `## Contrast`, `## Trauma-safety`, `## What is still weak`.

## 9. HUMAN GATE: heropick
Send `hero/side-by-side.jpg` and the "still weak" list. `rd.py wait <slug> heropick`. **End your turn.** Then `rd.py owner <slug> heropick <approved|rejected> "<exact words>"`.

## 10. Build
`rd.py build <slug>` (refused until the owner approved the hero). Staging only: never a live folder, never the shared engine. Order: structure, type, space, colour, motion, detail. Frozen words are checked by the script.

## 11. Verify
`rd.py verify <slug>` takes every picture. Serve the staging build and run `rd.py gates <slug> <url> [click]` (`design-gates.mjs` with its pixel checks, `standards.mjs` for the four permanent standards, and `film-gate.sh` too for scroll films). Fix, rebuild, run again. Open **every** sheet and write `verify/<fingerprint>/READ.md`. Run `better-accessibility`, `web-perf` and, for words you wrote, `no-ai-slop`: findings in `verify/<fingerprint>/AUDITS.md`.

## 12. Critic (faults only)
One fresh critic with `scripts/redesign/JURY.md` word for word. Do its whole list in one batch, rebuild, verify, new critic. Three rounds at most.

## 13. HUMAN GATE: approve
Send three to five sheets, the critic's remaining faults in plain words, and what is restyle, not redesign. `rd.py wait <slug> approve`. **End your turn.** Then `rd.py owner <slug> approve <approved|rejected> "<exact words>"`.

## 14. Report
Every REQUIREMENTS row DONE, ADAPTED, NOT DONE or OWNER with evidence. `PHONE-CARD.md`: at most four yes/no questions only a real phone can answer (heat, frame rate, touch feel). `rd.py report <slug>`; paste its "NOT done" section first. Commit and push. **Never deploy**: `deploy-site` runs `rd.py deploy-ok <slug>` and still needs the owner's words "deploy <site>".

## Fix track (the owner reports a fault on an existing design)
No new look. Write the fault in the site's `REGRESSIONS.md` in the owner's words, make a check fail on it, fix the cause, verify, open the sheets, send before and after. Add nothing that was not asked.

## What the script cannot see
Whether a skill was really run, whether a critic was fresh, whether you opened a picture before describing it, and whether a phone gets hot. The first three rest on `.claude/HONESTY-RULES.md`; the last goes on the phone card. It cannot judge beauty: the owner does.
