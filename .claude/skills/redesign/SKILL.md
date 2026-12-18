---
name: redesign
description: The one process for designing or redesigning any Noble Father Creations site, book, tool or page. Use whenever the owner says "redesign", "re-design", "restyle", "remake", "design this", "new look", "it looks generic", "make this world class", or names a site and asks for a better design. It replaces every other design process. A script checks each phase, every result is tied to the exact build, and nothing is built or called good until the owner has answered.
---

# Redesign: thirteen phases, two owner gates

You are the strategist, art director, builder and tester. **You are never the judge. Only the owner is.**
A fresh critic may find faults. It cannot approve.

Needs `scripts/redesign/rd.py` version 2 (commands `owner`, `wait`, `build`). If `rd.py owner` does not exist,
stop: finish `docs/redesign/HANDOFF-REMAINING.md` first. Do not run this process on the old script.

Why it is strict: `docs/redesign/ROOT-CAUSES.md`. On 18 Dec 2026 this same process skipped the owner's pick,
let AI jurors choose, and built a design the owner rejected. That is the failure every rule here exists to stop.

## Six laws

1. **The ledger decides.** `python3 scripts/redesign/rd.py pass <slug> <phase>` is the only way a phase ends. Run `rd.py status <slug>` when unsure, after any context summary, and before every message to the owner.
2. **Two gates belong to the owner.** After the direction pictures, and after the finished pictures, send them, say `WAITING FOR OWNER`, and **end your turn**. No building, no "meanwhile". The owner's reply is recorded with `rd.py owner`, which checks the words against what the owner actually typed. Nobody else's pick counts: not yours, not a juror's.
3. **An edit cancels every check before it.** Checks belong to one build fingerprint. Never quote a result from an earlier build.
4. **Only the ledger's words.** The design is `OWNER APPROVED`, `WAITING FOR OWNER`, `REJECTED BY OWNER` or `NOT SHOWN YET`. Never write done, finished, verified, award-level, world-class or a score yourself.
5. **Ideas come from strategy, skills and references, not from your defaults.** If a skill or tool will not load, stop that phase and tell the owner in one sentence.
6. **A conflict is the owner's call.** If the order clashes with the site's own stance or safety contract, list it in the message at the next gate. Do not settle it silently.

Small questions are still not asked: make the call, `rd.py decide <slug> "<choice and how to reverse it>"`, carry on. The gates are the only stops.

## 0. Order
`rd.py start <slug> "<owner's message, word for word>"`, `rd.py tools <slug>`, `rd.py set <slug> kind=book|scroll-film|tool|hub|page`.
Find the site (`sites.json` repoPath, `docs/STATUS.md`, `git ls-remote --heads origin | grep -i <slug>` for stranded work). Fill `BRIEF.md` (subject and reader; must keep: functions and promises only, a look is never a must-keep; must not; conflicts for the owner; live state) and `REQUIREMENTS.md` (one row per separate thing the owner asked and per must-keep; nothing ever leaves this table). Read `content/design/OWNER-TASTE.md`: every rejected look in it is banned for this run.

## 1. Before
`rd.py verify <slug> --before` photographs what exists. Open every sheet. One fresh agent, given only the pictures, lists what is generic, templated or unfinished, citing files: `before/GENERIC.md`.

## 2. Strategy (think before any look)
Write `STRATEGY.md`. No colours or fonts in this file.
- `## Reader`: who arrives, on what device, in what state, from where, and what they need in the first ten seconds.
- `## Job`: the one thing this site must do for that reader, and the two it must not get in the way of.
- `## Feeling`: three words the reader should feel, and three the site must never feel like.
- `## Content`: every page type, what is on it, what matters most on it, in order.
- `## Site map`: how a reader moves: entry points, the main path, the way out, the way back.
- `## First screen`: what the first screen must say, show and offer, per page type.
- `## Only here`: what in this subject exists nowhere else (its objects, materials, places, verbs, shapes, documents). This list is where the design comes from.
- `## Refuse`: the genre clichés and the rejected looks from OWNER-TASTE this design will not use.

## 3. References
Five or more real things, at least two from outside the web (print, film titles, museums, instruments, packaging, maps). In `REFERENCES.md`: `### name`, `seen:` (a screenshot `rd.py` took, or "from memory"), `steal:` one concrete technique, `why here:` its link to a line in STRATEGY. Reading list: `docs/design-catalogue/INDEX-FOR-CLAUDE.md`.

## 4. Ideas (wide, then narrow)
1. **Run each idea skill with the Skill tool**, giving it STRATEGY and GENERIC: `impeccable` (shape), `frontend-design`, `taste-skill`, `emil-design-eng`, `apple-design`, `ui-ux-pro-max`. Opening a skill's file is not running it. Write `ideas/<skill>.md` (five or more `- IDEA:` lines, specific to this site), then `rd.py skill ...`. An off-brief result is written down as off-brief.
2. **Twelve concept seeds** in `ideas/CONCEPTS.md`, at least one from each lens:
   object (the site as a thing from the subject's world) · material · place · a medium outside the web · an era or craft · the reader's own action turned into the interface · the genre's convention reversed · the site's stance made visible · type alone · image alone · structure alone · sound or silence, stillness or time.
   Each seed: `seed:` one sentence, `signature:` the one thing a visitor would describe to a friend, `structure:` how the page is built differently because of it.
3. **Kill** every seed that fails either test: cover the title and it could be another site; or it is a colour and font choice with no change to structure.
4. `TECHNIQUES.md`: for each category `rd.py status` lists, the technique, `USE` or `NOT`, and where it came from.

## 5. Directions (pictures, real words)
Three survivors that differ in **structure, type pairing and signature interaction**. A colour swap is not a direction. For each, in `directions/DIRECTIONS.md`: `concept:`, `structure:` (with a small text wireframe of the first page and one inner page), `type:`, `material:`, `signature:`, `motion:` (what moves, caused by what), `stance:` (how it keeps the site's promises), `risk:` (what could go wrong).
Build each as real HTML on the site's real words (first page and one inner page), phone first. `rd.py verify <slug> --directions` photographs them, rejects look-alikes and writes one side-by-side sheet. Open the sheet yourself first; if any of the three embarrasses you, replace it before sending.

## 6. OWNER GATE: pick
Send the sheet (SendUserFile) with: one plain line per direction, any conflict from law 6, and "Reply A, B, C, a mix, or none." Then `rd.py wait <slug> pick` and **end your turn**.
Next turn: `rd.py owner <slug> pick <a|b|c|mix|none> "<the owner's exact words>"`.
- A pick or mix: carry on. The owner's reasons go to OWNER-TASTE (the script does it).
- **None**: the script files the three as rejected looks and reopens phase 4. Do not repaint the same three. After three rejections, ask the owner for one site or object they love and start phase 3 from it.

## 7. Spec
- `DESIGN.md`: token front matter (colours, type scale, spacing, radii, motion) and the reason for each.
- `## Budget` in it: one lead idea, one signature move, one type system, one accent, at most three effects per screen. Anything else is cut.
- `STRUCTURE.md`: `label: redesign` or `label: restyle`, said honestly. A text wireframe for every page type at phone and desktop width. `## Rebuilt` (four or more structures for a redesign) and `## Kept`. If a shared engine forces the old skeleton, either break it through the skin or tell the owner "restyle" at the gate.
- States for every control (rest, hover, press, focus, disabled), the dark theme designed as its own thing, print, and the share card.
- Banned mechanics (each shipped a fault before): images inside a scaled or `will-change` parent; `will-change` or filters on many small elements; canvases sized by percentage; re-layout on every resize; text positioned by script along the scroll; values that snap back under a damped follower; reduced motion as a stripped page.

## 8. Build
`rd.py build <slug>` builds into the staging folder. It never touches the live folder or the shared engine. Order of work: structure, type, space, colour, motion, detail. No audits in the middle. Frozen words are checked by the script.

## 9. Verify
`rd.py verify <slug>` takes every picture itself and runs the gates for the site's kind. Fix every failure and run again. Then open **every** sheet and write `verify/<fingerprint>/READ.md`: one line per sheet on what is in it and what is wrong in it. Run `better-accessibility`, `web-perf` and, for any words you wrote, `no-ai-slop`; save findings in `verify/<fingerprint>/AUDITS.md` and fix them.

## 10. Critic (finds faults only)
One fresh critic with `scripts/redesign/JURY.md` word for word. Do every item on its list in one batch, rebuild, verify, new critic. Three rounds at most. A clean critic round means "ready to show the owner", nothing more.

## 11. OWNER GATE: approve
Send three to five sheets, the critic's remaining faults in plain words, and what is restyle rather than redesign. `rd.py wait <slug> approve`, **end your turn**. Next turn: `rd.py owner <slug> approve <approved|rejected> "<exact words>"`. Rejected: the reason goes to OWNER-TASTE; fix what was named, or return to phase 4 if the direction itself was rejected.

## 12. Report
Every REQUIREMENTS row ends DONE, ADAPTED, NOT DONE or OWNER with evidence. `PHONE-CARD.md`: at most four yes/no questions only a real phone can answer. `rd.py report <slug>`; paste its "NOT done" section first. Commit and push the run folder. **Never deploy**: that is the `deploy-site` skill on the owner's words "deploy <site>".

## Fix track (the owner reports a fault on an existing design)
No new look. Write the fault in the site's `REGRESSIONS.md` in the owner's words, make a check fail on it, fix the cause, `rd.py verify`, open the sheets, send before and after. Add nothing the owner did not ask for.

## What the script cannot see
Whether a skill was truly run, whether a critic was fresh, whether you looked at a picture before describing it. Those rest on `.claude/HONESTY-RULES.md`. It cannot judge beauty: the owner does.
