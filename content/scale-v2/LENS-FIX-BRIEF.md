# The Weighing v5.1: lens-fix pass brief (three parts, one agent at a time)

Parts: **A:** 00-start, 01-i-a, 01-i-b, 02-ii-a, 02-ii-b. **B:** 03-iii-a/b/c, 04-iv-a/b. **C:** 04-iv-c, 05-v, 06-vi-a, 06-vi-b, 07-tools.
Read first: `review/LENS-SYNTHESIS.md` (the findings and what was steelmanned out), `review/LENS-2-PSYCHOLOGIST.md`, `review/LENS-4-ADVOCATE.md` (quote lines), `V5.1-WRITING-BRIEF.md`, `FEELING-BRIEF.md`, `CLARITY-BRIEF.md`. The book's purpose (owner): help a person weigh manipulation against ordinary human behaviour, trust their own judgement, own mistakes without shame, safety first. A fix must make that clearer, never bury it.

## The standard gate line (use exactly this wording, nothing else)
> **Not if you're afraid of this person, or they check your phone.** Don't write this down or ask them. Read [When weighing stops](ch:when-weighing-stops) first.

Place it as the first line inside every `::: try` block whose steps ask the reader to write something down, ask the person, run a test, or confront or leave. Use the same sentence as an opening line (own paragraph) in chapters whose main tool asks about a partner: `the-gut-sensor-or-smoke-alarm`, `difference-is-not-malice`, `power-changes-the-meaning`, `the-naming-test`, `before-you-test-is-testing-safe`, `the-cost-of-no`. Do NOT add it to try-blocks that are purely mental (e.g. "notice what you feel"), to the three safety chapters (they already carry it), or as a paragraph on every chapter. Report the count of try-blocks you gated and the count you judged not to need it, with the reason per skipped block.

## Fixes by file (do those in your files)
**the-gut-sensor-or-smoke-alarm (02-ii-a):**
1. "It's checkable, so check it" and the passcode/gym-hours sensor items: evidence means *ask, never check, track or search*; a new passcode can be a safety act. Reword so nothing licenses phone-checking.
2. Move the "This overrides everything above" warn box to the top of the chapter (keep its words). Count the reader's own shrinking ("I stopped saying things", "I stopped bringing things up") as a camera fact. A gut that names nothing is NOT automatically a smoke alarm: say that being unable to put it into words is common (trauma, a second language, the details having been trained out of you) and does not make it false; the response is caution and a second person, not dismissal.
3. One metaphor: camera (what was recorded) versus alarm (what was felt). Fix 'sensor or smoke alarm' only in body text where it muddles; keep the chapter title and slug. Replace "three or more camera facts" in the tree with "specific camera facts that repeat"; relabel sort items "camera fact" vs the reading "Sensor" so a single item is not called "Sensor" while the tree calls one or two "Partial". If you change any `::: tool`/`::: ask` line, update its recall item and list old/new in your log (the kit will be re-synced after).
4. The Nadia narrator "It's manipulation: a guilt trip built to put the loan back on the table": describe the act, not the motive.
5. Cut/soften the "hobby" line, the "ransom note" joke and the "bass player" joke (they sit beside compulsive checking and fear). Add one honest line: the tests are aids a worried mind can bend; check with one trusted person. Add a once-per-worry, then stop line with a therapist pointer for repeated checking.
6. The bare "Leave" branch: add "with a plan; if you share a home, talk to a service first".
7. Sources: do NOT invent citations. Add a `## Sources` section only with the references named in the audit (Kahneman and Klein 2009, "Conditions for intuitive expertise: a failure to disagree", American Psychologist 64(6), 515-526) and flag in your log that the IPV risk-perception reference needs a verified citation (do not add it).
**difference-is-not-malice (04-iv-b):** move the fear exception and "wrong hands" warning to the first screen (keep its words; the standard gate line goes first); "Are we okay? once, then believe the answer" becomes "…once, then watch the next few weeks (one good answer isn't proof, because controlling partners adapt convincingly)"; add "if you left because you were afraid, that was not a mismatch" after the mismatch line; money row: add an exclusion ("not if the money is controlled, hidden or used to punish") with a link to the financial-control page already used elsewhere in the book (`/playbook/financial-control`); cut the five-column table to three columns (keep the same rows, merge columns sensibly); add one early sentence: the aim is one extra question, not doubting what you felt.
**power-changes-the-meaning (04-iv-b):** halve the Keltner paragraph and soften "often haven't noticed" with an accountability clause ("and a person who is fully aware and does it anyway is making a choice"); change "Someone is weighing you with this chapter right now" to a gentler line that keeps the point (powerful people are often watching closely); widen the threat warn box beyond explicit threats (add outing, carer dependence, immigration status, money access, the children) and move it to the top of the chapter; add: keep the five-question map in your head or somewhere they can't see; cut "fifteen seconds".

## Book-wide sweeps (all parts; scripted help is fine)
- Any wording that tells the reader to check, track, search or monitor a person or their device: change to ask or notice. Report each.
- "never a weakness", "you weren't foolish", "easy to understand", "that makes sense" template reassurance: keep where earned; vary where it repeats within a chapter or sits where the reader may have been in danger; never reassure a decision to stay or return as correct, only as understandable.
- Where a chapter says "believe the answer" or equivalent, add "and watch what happens next".
- Jokes beside compulsive checking, ruminating or fear: cut or soften.
- Idioms that only some regions know in tools or exits: swap for plain words (do not flatten the voice elsewhere).
- Sort labels that differ from their tree or tool wording.

## Hard limits
Do not edit the three floor rules, the five danger conditions, the seven gate lines, the `::: tool` and `::: ask` lines (except item 3 above, with a log table), links, Sources entries other than the one allowed, or headers/slugs. No new facts or research claims. No humour in or near safety or fear. Keep British spelling and the existing cast. Respect the FEELING-BRIEF additions: do not delete felt moments or healing lines, only change one if it breaks a rule above.

## Produce and check
`review/LENSFIX-<part>.md`: every change as file, before, after, why; gate counts; anything for the owner. Then, for each file: rewrite-check, voice-check, `readability.py --book scale --stdout | grep "Paragraphs over 90"` (0), `grep -c '^::: '` equals `grep -c '^:::$'`. Do not build, commit, push or touch library/. Edit only your files and your log.
