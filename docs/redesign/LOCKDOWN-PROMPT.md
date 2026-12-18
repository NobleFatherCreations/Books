# Lock-down prompt (improved) and what was changed in it

18 Dec 2026. Part 1 is the review of the owner's draft. Part 2 is the prompt to paste.
Facts below were checked in the repo today, not assumed.

## Part 1. What in the draft would not have worked, and the change

| Draft said | Problem found | Change |
|---|---|---|
| "Fix HONESTY-RULES hook path resolution relative to the git root" | The path is not the fault. Every hook is declared in `Books/.claude/settings.json`. A session opened on several repos starts in the parent folder, so that file is never loaded and no hook runs at all (rules reminder, router, autosync, session-start merge). | Hooks must be installed at user level by the cloud environment's setup script, and dispatch to whichever repo is present. That is an environment change and needs the owner's approval prompt. Until it exists, the rule must also sit as plain text at the top of every repo's `CLAUDE.md`, which does load in every session. |
| "rd.py must verify screenshots came from the Playwright MCP" | A script cannot tell who made a PNG. Any session could drop files in the folder. This is the same fake-evidence hole as before. | `rd.py` takes the screenshots itself (it already drives the pre-installed browser) and stores them under the build fingerprint. Claude never supplies screenshots. The MCP stays for exploring by hand, not as evidence. |
| "timestamps matching the build hash" | A time cannot match a hash. | Pictures are stored in a folder named by the build fingerprint; any edit changes the fingerprint and voids them. |
| Step 8 must always run `film-gate.sh`, `design-gates.mjs`, `design-pixels.py` | `film-gate.sh` is only for scroll films (its own header says so) and needs a click target. Forcing it on a book blocks every book forever, and the next session will "fix" that by weakening the gate. | Each run declares its site kind (book, scroll film, tool, hub). The ledger runs the gates for that kind and refuses an unknown kind. |
| Ideas required from `better-accessibility`, `web-perf`, `no-ai-slop` | These are audit skills. They do not produce design ideas; forcing ideas from them produces filler. | Idea skills at step 4: impeccable, frontend-design, taste-skill, emil-design-eng, apple-design, ui-ux-pro-max. Audit skills run at step 8 against the build, with their findings saved. |
| "Block subagents from writing owner_decision.json" | A file cannot know who wrote it. On 18 Dec the jurors' pick was recorded as the decision. | Two locks. (a) A prompt hook copies the owner's message, word for word, into an inbox file outside Claude's control. (b) `rd.py owner` only accepts a decision whose text appears in that inbox after the pictures were sent. Where hooks do not run, (b) falls back to requiring the exact quote, and the report states "decision not hook-verified". Juror briefs are read-only and can only reject. |
| "Claude's only action is to record my reply" | If the reply is "None" there is nothing to unlock; the run must go back to step 4, not forward. | "None" or any rejection reopens ideas and directions, with the reason saved to OWNER-TASTE and the rejected pictures kept as anti-references. Three rejections in a row: stop and ask for a reference the owner likes. |
| Archive MEMORY.md, write a lean one | Fine, but the index (`scripts/lib_index.py`) and the session-start hook name that file, and Wookbook has its own 220 KB one. | Archive both, update the indexer to include the archive, keep recall working, test a query after. |
| Archive design-director | About 20 files and `prompt_router.py` point at it. Its fix-round track (owner reports a fault) and scroll-film gates are not in `redesign`. | Keep a 10-line stub skill of the same name that routes: redesign or new look goes to `redesign`; a reported fault goes to the fix-round steps, which move into `redesign` as a short track. Nothing is left that can run a competing full design process. |
| Revert `build_book.py` | Correct. Staging then needs another way. | `rd.py` loads the engine in memory and overrides the skin and output folder there, with no engine edit. If that proves impossible, stop and report; do not edit the engine again. |
| Delete `design/loop-rd/` | Fine. | Also remove its two commits' worth of fonts and builds from the branch tip; keep only the three direction pictures and the owner's words in OWNER-TASTE as a rejected look. |
| "ask permission before merging to main" | When hooks do run, `scripts/autosync.sh` merges the branch into `main` at the end of every turn without asking. | State which rule wins. The prompt below turns autosync's main-merge off for this branch until the owner says "merge". |
| Self-test of 4 cases | Does not test the failure that actually happened. | Ten cases, including: a juror pick cannot unlock the build; an edit after verify voids the pass; the report prints NOT DONE first; an unknown site kind is refused. |
| "award-level results without me having to manage you" | No script can guarantee taste. Saying it can is the old lie. | The promise is narrower and real: nothing is built or called good without the owner's pick, and every claim is tied to a build. |
| Not in the draft | Castings and Fantasy repos; the three places the old generic rules live (`OWNER-TASTE.md` too); the Claude memory note; the skeleton problem (engine forces one layout); what happens on branches that never get this commit. | Added below. |

One limit no prompt can remove: rules live in files, so a branch or session that does not contain
this commit does not have them. The cover for that is (1) merge to `main` in every repo,
(2) the session-start merge of `main`, once hooks run, and (3) a Claude memory saved under the
owner's account, which follows the owner into every session regardless of branch.

## Part 2. The prompt to paste

```
Do not design or build any page. Do not deploy. Work only on branch claude/youthful-meitner-69x30e
in Books (and the same branch in Wookbook, Castings, Fantasy where a step names them). Do each
numbered step, run its check, and print the check's real output before the next step. If a step
cannot be done as written, stop and tell me why; do not substitute something else.

0. FIRST, show me a one-screen plan of the files you will change. Then end your turn and wait for "go".

1. One entry point, in plain text, everywhere it loads.
   - Put this at the top of CLAUDE.md in Books, Wookbook, Castings and Fantasy:
     "PERMANENT DESIGN RULE: any request to redesign, restyle, remake or visually overhaul a site,
     page or book starts the skill 'redesign' and moves only through scripts/redesign/rd.py. No
     page is built before the owner has picked a direction. No design is called good by anyone
     but the owner. A reported fault uses the fix track of the same skill."
   - Remove the old look rules ("generous whitespace, max 2 fonts, one restrained accent, preserve
     the dark theme, MOVEMENT labels, numbered chapter cards", press.stripe/aeon targets, "run
     /design-director") from Books .claude/rules/book-design-and-versioning.md, Wookbook CLAUDE.md
     and content/design/OWNER-TASTE.md. Keep only safety, accessibility, self-contained and
     versioning rules. Remove "already excellent" for The Loop from BOOKS.md.
   - Check: grep for each removed phrase across all four repos returns nothing outside archive/.

2. Memory.
   - Move Books MEMORY.md and Wookbook MEMORY.md to archive/MEMORY-2026-12-18.md in each repo.
     Write a new MEMORY.md under 5 KB: the permanent rule, where the archive is, how to query it.
   - Update scripts/lib_index.py and .claude/hooks/session-start.sh to the new paths.
   - Save one Claude memory: "redesign <site>" starts the redesign skill; owner picks from pictures.
   - Check: python3 scripts/lib_query.py finds a known old entry in the archive.

3. One process, not two.
   - Replace design-director's SKILL.md with a short router to 'redesign' (old text archived
     beside it). Move its fix-round steps, banned mechanics and the Budget into the redesign skill.
   - Write docs/design-catalogue/INDEX-FOR-CLAUDE.md (under 4 KB): for each rd.py step, the
     catalogue files to read. Fix the stale Loop row and add a redesign row in scripts/prompt_router.py.
   - Check: grep shows no file telling Claude to "run /design-director" for a redesign.

4. Evidence the script makes itself.
   - rd.py takes every screenshot itself (phone and desktop, light and dark, reduced motion) and
     stores them under the build fingerprint. It refuses pictures it did not take.
   - Each run declares a site kind: book, scroll-film, tool or hub. rd.py runs that kind's gates
     (scroll-film: film-gate.sh; all kinds: design-gates.mjs, design-pixels.py, text unchanged,
     no outside requests, nothing stored) and records PASS against the fingerprint.
   - Idea skills must each leave a file of ideas; an off-brief result is recorded as off-brief.
     Audit skills (better-accessibility, web-perf, no-ai-slop) leave findings at the verify step.
   - Directions: three mock-ups with real words. rd.py compares layout structure, type pairing and
     motion, not only colour, fails look-alikes, and stitches one comparison sheet.

5. The human gates (the part that failed on 18 Dec).
   - After directions and after the final pictures, rd.py prints "WAITING FOR OWNER" and Claude
     sends the pictures plus any conflict with the book's own rules, then ends its turn.
   - A prompt hook saves my messages word for word to an inbox file. "rd.py owner" accepts a
     decision only if its text is in that inbox and is newer than the pictures. Without it, spec,
     build and report refuse to run. Jurors can reject only; their briefs give no write access.
   - "None" or a rejection sends the run back to ideas, saves my reason to
     content/design/OWNER-TASTE.md and keeps the rejected pictures as what not to make.

6. Hooks in every session.
   - Propose (I will get an approval prompt) a cloud environment setup script that installs
     user-level hooks which find each checked-out repo and run its session-start, rules reminder,
     router and owner-inbox hooks. No daemons, no telemetry.
   - Turn off autosync's merge into main for this branch until I say "merge".
   - Check: in a session opened on all four repos, the rules reminder prints.
     If you cannot test that from here, say so plainly.

7. Clean up.
   - Restore scripts/book/build_book.py to exactly main. Stage builds from rd.py without editing
     the engine. Delete design/loop-rd/ except the direction sheet, filed as a rejected look.
   - Check: git diff origin/main -- scripts/book/build_book.py is empty.

8. Self-test: scripts/redesign/selftest.py on a throwaway fixture, run by you, output shown.
   1 a step cannot pass without its files          6 "None" reopens ideas and logs the reason
   2 pictures not taken by rd.py are refused       7 an edit after verify voids verify
   3 spec refuses to run with no owner decision    8 unknown site kind is refused
   4 a juror pick does not unlock spec             9 the report prints NOT DONE first
   5 an owner reply unlocks it and logs the taste  10 build_book.py equals main

9. Report, in this order: what is NOT done; self-test output; what each repo's branch holds;
   the stranded Loop branch (origin/claude/upbeat-edison-4hgmav, last commit 7f7a7c5b5, 16 Dec)
   and what is on it; then ask me before merging anything to main.
```
