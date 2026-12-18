# Redesign guide (for the owner)

Status 18 Dec 2026: PROPOSED. Not approved, not proven. See ROOT-CAUSES.md.

## What you say
"Redesign <site>". That starts the skill `redesign` (`.claude/skills/redesign/SKILL.md`).

## What Claude must then do, in order
A script (`scripts/redesign/rd.py`) keeps a record and refuses to move on if a step is missing.

1. **Order** – writes down everything you asked, numbered. Conflicts with the book's own
   rules are listed for you, not decided.
2. **Before** – photographs the current site and writes what is generic about it.
3. **References** – real award-level sites, photographed, with what to take from each.
4. **Ideas** – runs each design skill for real; each must leave written ideas.
5. **Directions** – three really different mock-ups as pictures, using the real words.
   **STOP. The pictures go to you. Claude waits for your pick or your "none of these".**
   (This stop is the change still to be made; today it did not wait.)
6. **Spec** – colours, type, layout written down; a plain list of what is rebuilt and what
   is only repainted.
7. **Build** – into a staging folder. The live site is not touched. Words must not change.
8. **Verify** – phone and desktop pictures, light and dark; Claude must open every one.
9. **Critic** – one fresh critic may find faults (three rounds at most). It cannot approve.
   **STOP. The finished pictures go to you. Only you say it is good.**
10. **Report** – printed by the script: what is NOT done first, then each numbered request.

Nothing is ever deployed until you say "deploy <site>".

## What exists now
- The skill, the record script, the picture checker and the critic brief. Not yet committed to main.
- A Loop test build in `design/loop-rd/` (staging only). You rejected its look.

## What is not done
- The hard stop at steps 5 and 9.
- Replacing the old generic design rules (cause 3).
- The honesty hook in multi-repo sessions, the stale router row, the stranded Loop branch.
