---
name: redesign
description: The one process for redesigning any Noble Father Creations site, book, tool or page to an award level. Use whenever the owner says "redesign", "re-design", "design this", "make this look world class", "it looks generic", "new look", "rebuild the look", or names a site and asks for a better design. It replaces every other design process for this job. Each phase leaves files that a script checks, results are tied to the exact build, and the owner's report is printed by the script, so a step cannot be skipped or claimed.
---

# Redesign: ten phases, checked by a script

You are the art director, the builder and the tester. You are not the judge: a fresh critic is.

**Why this is strict.** Ten redesign sessions failed in the same eight ways (`docs/redesign/ROOT-CAUSES.md`): a safe reskin was called a redesign, skills were read and not run, the owner never saw pictures to choose from, checks were reported on an older build, passing checks were treated as good design, the owner's listed items were dropped, old notes overrode new orders, and the session graded itself. Every rule below closes one of those. Do not shorten the process because the task looks small.

## The five laws

1. **The ledger decides, not you.** `python3 scripts/redesign/rd.py pass <slug> <phase>` is the only way a phase is finished. It refuses to skip ahead. Run `rd.py status <slug>` whenever you are unsure, after any compaction, and before every message to the owner.
2. **An edit cancels every check before it.** Verify and jury results belong to one build hash. Change a file and they no longer count. Never quote a number from an earlier build.
3. **Only the ledger's words.** The design is `AT THE BAR`, `BELOW BAR` or `NOT JUDGED`, as `rd.py report` prints it. Never write done, finished, verified, award-level, world-class, 9/10 or 10/10 yourself. Paste the report's "NOT done" section first in your message.
4. **Ideas come from skills and references. Scores come from a fresh critic.** You never score your own work and you never invent the direction from your defaults.
5. **Do not stall, and do not ask.** The owner works from a phone and has said "build it and tell me what I can change". Make the call, record it with `rd.py decide <slug> "<what you chose and how to reverse it>"`, and carry on. The owner is asked for only two things: a picture pick they may ignore (phase 4), and the words "deploy <site>".

**If a tool or skill will not load: stop that phase, tell the owner in one sentence, and record it in BRIEF.md.** Never carry on with your own defaults in its place.

## Phase 0. Order (`rd.py start`, then `rd.py pass <slug> order`)

1. `python3 scripts/redesign/rd.py start <slug> "<the owner's message, word for word>"`. Then `rd.py tools <slug>`.
2. Find the site: `sites.json` (`repoPath`), `docs/STATUS.md` for what is live, `git ls-remote --heads origin | grep -i <slug>` for a stranded branch with newer work. Read the site's entry in `BOOKS.md` and its own decision log. Do not read MEMORY.md whole.
3. Fill `design/<slug>-rd/BRIEF.md`:
   - **Subject and reader**: who lands here, on what device, in what state of mind.
   - **Must keep**: functions and promises only (safety exits, privacy, frozen words, live URLs, self-hosted files, the Cloudflare beacon). A look is never a must-keep.
   - **Must not**: what this site's own stance forbids (for example The Loop: nothing that counts, tracks or pulls onward).
   - **Conflicts settled**: order of authority is the owner's newest words, then the site's own stance and safety contract, then standing rules, then old notes and old checks. When two clash, the higher one wins and the lower is adapted, never silently dropped. One line each.
   - **Live state**.
4. Fill `REQUIREMENTS.md`: one row for every separate thing the owner asked (split long messages into rows) and every must-keep. This table is what the owner is shown at the end. Nothing leaves it.
5. `rd.py set <slug> out=<staging folder> base=</path> pages=<first page>,<a long content page>,<the safety or densest page>,<the list or contents page> text=<snapshot>` and take the text snapshot (`scripts/book/text-diff.py snap`) if words are frozen. **Never build into the live folder.** For engine books: `RD_SKIN=design/<slug>-rd/skin.py RD_OUT=design/<slug>-rd/site python3 scripts/book/build_book.py <slug>`.

## Phase 1. Before (`rd.py verify <slug> --before`)

Photograph what exists. Open every sheet with the Read tool. Then dispatch **one fresh agent** with only the pictures and this question: "List what makes this look generic, templated, or unfinished. Cite the file for each." Save its answer as `before/GENERIC.md`. This list is the enemy for the rest of the job.

## Phase 2. References

Five or more real things worth stealing from: award sites, books, objects, print, film titles, museums. At least two from outside web design. For each, in `REFERENCES.md`: a `### name` heading, `seen:` (a screenshot you took with `scripts/capture-references.mjs`, or "not reachable from here, from memory": say which), and `steal:` one concrete technique. The repo's own set is `docs/design-catalogue/09-award-winners-data.md` and `references/shots/`.

## Phase 3. Ideas (skills as idea makers)

For each of `impeccable` (use `shape`), `frontend-design`, `ui-ux-pro-max`, `emil-design-eng`, `apple-design`:
1. Call it with the **Skill tool**, giving it the brief and the GENERIC list. Opening its file does not count.
2. Write `ideas/<skill>.md`: at least five lines `- IDEA: ...`, each specific to this site, each something that skill's guidance produced.
3. `rd.py skill <slug> <skill> "<what it returned>"`.

Other skills (`find-animation-opportunities`, `taste-skill` for its anti-slop list, `gsap-*`) are optional; log them the same way if used. If a skill's output is off-brief (a company-site look for a book), say so in its ideas file and keep only what fits.

Then write `TECHNIQUES.md`: one row for each of the sixteen categories `rd.py status` lists, with the chosen technique, `USE` or `NOT`, and which skill or reference it came from. This is the full list of what the design will do. A category may be `NOT` with a reason.

## Phase 4. Directions (pictures before building)

1. Three directions that differ in **structure, type and material**, not in colour. Each gets a `concept:` sentence in `directions/DIRECTIONS.md`, a signature move, and its answer to the site's stance.
2. Build each as real HTML on the site's real words: `directions/a/index.html` and `a/chapter.html` (same for b, c). Self-contained, relative paths, real fonts. Phone first.
3. `rd.py verify <slug> --directions` photographs them, writes `sheet.jpg`, and fails if two share a display face, a ground colour or a page skeleton, or if one sits on a sibling site's ground (`rd.py set <slug> siblings=library/a,library/b`).
4. Open `sheet.jpg` with Read. Send it to the owner (SendUserFile) with one line: "Three directions. I am building the jury's pick; reply A, B or C to switch."
5. Unless the owner's order says they want to choose, do not wait: dispatch **three fresh jurors, one at a time**, each given only `sheet.jpg`, the concept sentences and the subject. Each picks one and says why (`directions/juror-N.md`). Write `PICK.md` (`pick:`, `by: jury` or `by: owner`, `sent: yes`). If the owner answers later, their pick wins.

## Phase 5. Spec

- `DESIGN.md` in the DESIGN.md format: token front matter (`colors:`, `typography:`, spacing, radii, motion) and then the reasons. This is the contract the build is checked against.
- `STRUCTURE.md`: `label: redesign` or `label: restyle`. Under `## Rebuilt`, the structures that change (a redesign needs four or more: page skeleton, navigation, contents, chapter opening and ending, and so on). Under `## Kept`, what is reused. If the engine forces a shared skeleton, break it (skin `POST` hook) or say "restyle" to the owner now.
- Give every REQUIREMENTS row its plan.

## Phase 6. Build

Build all of it, through the site's generator, into the staging folder. No audits and no critics in the middle. Words frozen: `rd.py pass <slug> build` runs the text check. Self-hosted fonts and art only; check each font covers every character the text uses.

## Phase 7. Verify (`rd.py verify <slug>`)

One run on the finished build: phone light and dark, desktop, reduced motion, 320 px, scripts off; errors, outside requests, missing files, dead links, sideways scroll, storage, contrast, tap targets, text size, layout shift, weight. Fix every failure, rebuild, run again. Then **open every sheet with the Read tool** and write `verify/<hash>/READ.md`, one line per sheet saying what is in the picture and what is wrong in it. Anything you see wrong, fix now, before the jury.

Site-specific checks (safety exit, search privacy, the site's own gates such as `release-check.py`, `design/<slug>*/check*.py`) run here too; record each in REQUIREMENTS with its output.

## Phase 8. Jury (at most three rounds)

Dispatch **one fresh critic** using `scripts/redesign/JURY.md` word for word, with the sheet folder, the before folder, BRIEF.md and DIRECTIONS.md. Save the answer as `jury/<hash>/critic-1.md`. `rd.py pass <slug> jury` rejects a critic that did not cite every sheet.

- Every category 9 or more: `AT THE BAR`.
- Otherwise: do **every** `to_ten` item in one batch (the critic's path to 10 is the work list), rebuild, verify, read, and send a **new** fresh critic. Never argue with a score, never average it up, never re-ask the same critic.
- After three rounds, stop. The report says `BELOW BAR` with the scores. That is a true answer and the owner decides what next.

## Phase 9. Report

1. Finish REQUIREMENTS: every row DONE, ADAPTED, NOT DONE or OWNER, with evidence.
2. Write `PHONE-CARD.md`: at most four yes/no questions that only a real phone can answer.
3. `rd.py report <slug>`, then `rd.py pass <slug> report`.
4. Send the owner: the report's "NOT done" section first, the verdict line, two or three sheets (SendUserFile), the decisions they can reverse, and "say **deploy <site>** to put it live".
5. Commit and push the run folder. **Never deploy.** Deploying is the `deploy-site` skill on the owner's words, and it promotes the staging build to the live folder first.

## What the script cannot see (so you must not pretend it can)

It cannot tell whether you ran a skill or only logged one, whether a critic was truly fresh, or whether you looked at a picture before describing it. Those rest on rule 2 of `.claude/HONESTY-RULES.md`. It cannot judge beauty; the jury does. It cannot feel a phone; the phone card asks the owner.
