# Remaining work: paste this whole file as the first message of a new session

Use **Opus** for Part A (script logic that must not have holes). **Sonnet** is enough for Part B (file edits).
Work only on branch `claude/youthful-meitner-69x30e`. Do not design or build any page. Do not deploy.
Do not merge to `main`. After each numbered item run its check and show the real output. If an item
cannot be done as written, stop and say why; do not substitute.

Already done (do not redo): `.claude/skills/redesign/SKILL.md` (the new 13-phase process),
the PERMANENT DESIGN RULE at the top of Books `CLAUDE.md`, the new "Design standard" block in
`.claude/rules/book-design-and-versioning.md`, `docs/redesign/ROOT-CAUSES.md`, `README.md`,
`LOCKDOWN-PROMPT.md`, `DESIGN-MASTER-INVENTORY.md`.

Read first: `.claude/skills/redesign/SKILL.md`, `scripts/redesign/rd.py`, `docs/redesign/ROOT-CAUSES.md`.

---

## Part A (Opus): make `scripts/redesign/rd.py` match the new SKILL.md

A1. **Phases.** Replace the list with, in order:
`order, before, strategy, references, ideas, directions, pick, spec, build, verify, critic, approve, report`.
(`jury` is renamed `critic`; folder `jury/` becomes `critic/`.)

A2. **New file checks.**
- order: also require `kind` set to one of `book, scroll-film, tool, hub, page`; anything else fails.
- strategy: `STRATEGY.md` has the eight headings in SKILL.md phase 2, each with 40+ characters under it,
  and contains no hex colour and no font-family name from the fonts folder (strategy is not a look).
- references: add a `why here:` line per reference.
- ideas: skills are `impeccable, frontend-design, taste-skill, emil-design-eng, apple-design, ui-ux-pro-max`.
  `ideas/CONCEPTS.md` has 12+ blocks each with `seed:`, `signature:`, `structure:`; at least 3 marked `kept`.
- directions: `DIRECTIONS.md` has, per direction, `concept: structure: type: material: signature: motion: stance: risk:`.
  Fail if any two share the same `type:` or `structure:` line. Remove PICK.md and the whole "by: jury" path.
- spec: `DESIGN.md` has `## Budget`; `STRUCTURE.md` has a fenced text wireframe per page listed in `pages`.
- verify: require `verify/<sha>/AUDITS.md`; for kind `scroll-film` require `verify/<sha>/film-gate.txt`
  containing `FILM GATE PASS` (written by a new `rd.py film <slug> <url> [click]` that runs `scripts/film-gate.sh`).
- critic: same as the old jury check. A critic can never produce an approval word.

A3. **Pictures only the script took.** In `cmd_verify`, after `rd-shoot.mjs` returns, store the sha256 of
every picture it wrote in the ledger (`manifest[mode]`). `check_before`, `check_directions`, `check_verify`
fail if a required picture is missing from the manifest or its hash differs.

A4. **Owner gates (the important part).**
- `rd.py wait <slug> pick|approve`: allowed only when the phase before it has passed; stores the time and,
  for approve, the build sha; prints `WAITING FOR OWNER`.
- `rd.py owner <slug> pick <a|b|c|mix|none> "<quote>"` and `rd.py owner <slug> approve <approved|rejected> "<quote>"`.
  The quote (12+ characters, or the whole message if shorter) must be found, ignoring case and spacing,
  inside a message **typed by the owner after the wait time**. Look in two places:
  1. `~/.claude/owner-inbox.jsonl` (written by the hook in B5), and
  2. the session transcripts `~/.claude/projects/*/*.jsonl`: lines with `"type":"user"`, `"origin":{"kind":"human"}`
     and `isSidechain` false; the text is `message.content` (a string, or the `text` parts of a list). Ignore
     tool results and anything inside `<system-reminder>` or `<pasted_content>` tags.
  Not found in either: refuse, with no override flag. Record `{choice, quote, at, source}` in the ledger.
- `pass pick` needs an owner pick of a, b, c or mix newer than the direction pictures.
  `pass approve` needs `approved` recorded against the **current** build sha.
- `none` (pick) or `rejected` with the word "direction" in the quote: move `directions/` to
  `rejected/<n>/`, clear `passed` for ideas and everything after, count rejections; at 3 print
  "ask the owner for one site or object they love".
- Every owner decision appends one dated line to `content/design/OWNER-TASTE.md` under a heading
  `## Decisions log (written by rd.py)`: slug, choice, the quote, and for rejections the path of the rejected sheet.
- Test hook only: if env `RD_HOME` is set, read the inbox and transcripts from there, but only for a slug
  that starts with `selftest-`. Any other slug with `RD_HOME` set: refuse.

A5. **Verdict words.** `OWNER APPROVED` (approved on the current sha), `WAITING FOR OWNER`, `REJECTED BY OWNER`,
`NOT SHOWN YET`. Remove `AT THE BAR / BELOW BAR / NOT JUDGED`. The report keeps "NOT done" first, adds the
owner's quotes, lists `text_except` pages as "words changed on purpose", and lists rejected directions.

A6. **Staging without touching the engine.** First `git checkout origin/main -- scripts/book/build_book.py`.
Add `rd.py build <slug>`: refuses unless `pick` and `spec` have passed. For kind `book` with `skin=` set:
import `scripts/book/build_book.py` as a module and, before calling its `main([slug])`, replace the module's
`json` name with a small wrapper whose `loads` adds `build.skin` and `build.out` (the staging folder) to the
dict that has a `"build"` key. For other kinds run the `build=` command. Fail if the staging folder is
inside `library/`, `hub/`, `workshop/` or `instruments/`.
Check: `git diff origin/main -- scripts/book/build_book.py` prints nothing, and `git status library/` is clean after a build.

A7. **Self-test** `scripts/redesign/selftest.py`: makes a throwaway run `selftest-x` in a temp folder
(make `ROOT` overridable by env `RD_ROOT` for this), with a fake transcript under `RD_HOME`, and asserts:
1 a phase cannot pass without its files · 2 a picture not in the manifest is refused · 3 `pass pick` fails with no owner decision ·
4 a quote that is not in the transcript is refused · 5 a quote typed before `wait` is refused · 6 a real quote unlocks spec and
writes OWNER-TASTE · 7 `none` reopens ideas and files the rejected sheet · 8 an edit after verify voids verify ·
9 unknown kind is refused · 10 the report's first section is "NOT done" · 11 `RD_HOME` with a non-selftest slug is refused ·
12 `build_book.py` equals `origin/main`.
Check: `python3 scripts/redesign/selftest.py` prints 12 PASS lines and exits 0. Show the output.

A8. Update `scripts/redesign/JURY.md`: retitle "Critic brief"; add the line "You cannot approve this design.
Only the owner can. Your job is the fault list." Keep the scoring table as the fault measure.

---

## Part B (Sonnet): file edits and clean-up

B1. **Old look rules out, everywhere.** Remove the block that begins "Target: press.stripe.com" and the
"Rules: generous whitespace, max 2 fonts ... THE HOUSE tab across every book" paragraph from Wookbook
`CLAUDE.md` ("## Design standard"), and put the PERMANENT DESIGN RULE paragraph (copy it from the top of
Books `CLAUDE.md`) there and at the top of Castings `CLAUDE.md`. In `content/design/OWNER-TASTE.md` mark any
line prescribing a house look as "VOID since 30 Nov 2026 (owner)". In `BOOKS.md` remove "already excellent"
for The Loop and write "look rejected by owner 18 Dec 2026; redesign pending".
Check: `grep -rn "generous whitespace\|one restrained accent\|already excellent" --include=*.md . | grep -v "archive/\|docs/redesign/\|MEMORY"` is empty in Books, Wookbook, Castings.

B2. **One process.** Move `.claude/skills/design-director/SKILL.md` to `SKILL-v3-archived.md` beside it. New
`SKILL.md` (keep the name, under 15 lines): "Superseded 18 Dec 2026. For any design or redesign run the skill
`redesign`. For a reported fault run its Fix track. The scroll-film gates (`scripts/film-gate.sh`) are run by
`rd.py` for kind scroll-film." In `scripts/prompt_router.py`: the DESIGN intent line becomes
"DESIGN: run skill `redesign` (binding); nothing is built before the owner picks from pictures."; fix the Loop
row's build command to `python3 scripts/book/build_book.py loop` and its note to "look rejected 18 Dec; redesign pending".
In `docs/design-catalogue/13-html-books-playbook.md`, `PROMPT-MASTER.md` and `DESIGN-SYSTEM-GUIDE.md` add one
first line: "Process superseded by the `redesign` skill (18 Dec 2026). This file is reference only."
Check: `grep -rn "run.*design-director" CLAUDE.md .claude/rules scripts/prompt_router.py` is empty.

B3. **Catalogue index.** Write `docs/design-catalogue/INDEX-FOR-CLAUDE.md` (under 4 KB): a table, phase -> files.
strategy: `04-experience-content-quality.md` (P, V, Q), `13-html-books-playbook.md` sections 1-3 ·
references: `09-award-winners-data.md`, `references/shots/index.json`, `11-free-resources-directory.md` P ·
ideas: `06-master-names-bible.md` (scan headings, read only the sections that fit), `01-styles-and-brands.md`, `07-choosing-and-combining.md` sections 1, 7, 8 ·
directions: `07` sections 2-6 · spec: `02-foundations.md`, `03-motion-interaction-navigation.md`, `05-techniques.md` ·
verify: `04` R, S, T and `05` iOS checklist.

B4. **Memory.** `git mv MEMORY.md archive/MEMORY-2026-12-18.md` in Books. New `MEMORY.md` under 5 KB: the
PERMANENT DESIGN RULE, "older entries: archive/MEMORY-2026-12-18.md, query with scripts/lib_query.py --kind notes",
and a dated entry for 18 Dec (what changed, in five lines). Add `archive/MEMORY-*.md` to `NOTES` in
`scripts/lib_index.py`; fix the MEMORY line in `.claude/hooks/session-start.sh`. Leave Wookbook's MEMORY.md alone.
Check: rebuild the index and show that `python3 scripts/lib_query.py --kind notes "torch fix"` (or any old term) still finds an entry.

B5. **Hooks.** (a) `.claude/hooks/anchor.sh`: after the rules, for every `design/*-rd/LEDGER.json` that is open, print
`python3 scripts/redesign/rd.py status <slug> --short`. (b) New `.claude/hooks/owner-inbox.sh` on UserPromptSubmit:
append `{"at": <ISO time>, "text": <the prompt>}` to `~/.claude/owner-inbox.jsonl`; never fail the prompt; register it in
`.claude/settings.json`. (c) Add rule 9 to `.claude/HONESTY-RULES.md`: "A redesign is reported only by pasting
`rd.py report`. The words approved, done or award-level about a design come only from the owner."
(d) Multi-repo sessions load no project hooks. Do NOT try to fix this in the repo. Call `get_environment`, then propose
with `update_environment` (the owner gets an approval prompt) a setup script that writes `~/.claude/settings.json`
with UserPromptSubmit hooks that, for each of `Books`, run that repo's `anchor.sh`, `prompt_router.py` and
`owner-inbox.sh` if present. No daemons. If the tool is refused, say so and stop there.

B6. **Clean-up.** `git rm -r design/loop-rd` except: copy `design/loop-rd/directions/sheet.jpg` to
`content/design/rejected/2026-12-18-loop-plate.jpg` and add to OWNER-TASTE's decisions log:
"2026-12-18 loop: direction C 'The Plate' (cyanotype blue, contact-sheet frames) built without the owner's pick; owner: 'looks like shit'. Rejected."
Stranded work: report what is on `origin/claude/upbeat-edison-4hgmav` (last commit 7f7a7c5b5, 16 Dec, "Loop v6: jury evidence...")
with `git log origin/main..origin/claude/upbeat-edison-4hgmav --oneline | head -20`; do not merge it.

B7. **Claude memory.** Save one memory (type feedback): "Owner, 18 Dec 2026: 'redesign <site>' starts the `redesign` skill in
the Books repo. The owner picks a direction from pictures before anything is built, and only the owner calls a design good.
Why: on 18 Dec a session let AI jurors pick and built a look the owner rejected."

B8. **Finish.** Commit and push the branch. Final message, in this order: what is NOT done; the self-test output;
`git status` clean; the stranded-branch report; then ask the owner before merging anything to `main`.
