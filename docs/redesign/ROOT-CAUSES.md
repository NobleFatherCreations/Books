# Why Claude kept failing at design — root causes

Written 18 Dec 2026 from the ten hand-off logs (Design_1 to Design_9, design-and-error-log),
the rules files, the skills and the memory files in this repo. Plain list, worst first.
Status of each fix is stated honestly: BUILT (exists, not yet approved by the owner),
NOT DONE, or FAILED IN TEST.

## The thirteen causes

1. **Claude judges taste for the owner.** Checks measured whether a page works (contrast,
   tap size, no errors), never whether it looks good. Claude then scored its own work
   ("9/10", "award level") or asked other Claude agents, who agree with each other.
   Fix: the owner picks the direction from pictures, and nothing is built until the owner
   has answered. AI jurors may only reject, never approve.
   Status: FAILED IN TEST. On 18 Dec the new process sent the pictures, did not wait, let
   three AI jurors pick, and built a design the owner then rejected. The stop was not hard.

2. **No pictures before building.** Sessions built the whole site, then showed it. A wrong
   direction cost a full build each time.
   Fix: three small picture mock-ups of really different directions first. Status: BUILT.

3. **Always-loaded rules order a generic look.** `.claude/rules/book-design-and-versioning.md`,
   the Wookbook `CLAUDE.md` and `content/design/OWNER-TASTE.md` still say "generous whitespace,
   max 2 fonts, one restrained accent, preserve the dark theme, numbered chapter cards".
   The owner replaced that on 30 Nov, but the old text loads every session and wins.
   `BOOKS.md` calls The Loop "already excellent".
   Fix: replace those blocks with safety floors only plus a pointer to the one process.
   Status: NOT DONE (waiting for the owner's yes, since these are standing rules).

4. **No single starting point.** At least five process documents compete (design-director
   skill, PROMPT-MASTER, BOOK-FLOW-V4, the playbook, REMAKE-DESIGN-CORE). Each session picked
   one, or parts of several, and skipped steps without noticing.
   Fix: one skill, `redesign`, that every "redesign X" request starts. Status: BUILT.

5. **The shared book engine forces one skeleton.** Every book gets the same top bar, side
   rail, bottom dock and footer. New colours and fonts on that skeleton were called a
   redesign. Fix: a written list, before building, of what is rebuilt and what is only
   repainted, shown to the owner in plain words. Status: BUILT, but weak: The Loop test
   kept the old skeleton.

6. **Skills were "used" by reading their files.** Logs claim impeccable, taste-skill and
   others were applied when they were only opened. Some tools fail silently: impeccable's
   setup script loads the Pattern Decoder's brief for every book; ui-ux-pro-max returned
   systems that did not fit the brief. Fix: each skill must leave written ideas in a file,
   and an off-brief result must be recorded as such. Status: BUILT.

7. **Claims not tied to a build.** "Verified" was said about an earlier build after later
   edits. Screenshots were described without being opened. Fix: every check is recorded
   against a fingerprint of the exact build; an edit wipes the pass. Status: BUILT.

8. **The honesty rules are only words.** `.claude/HONESTY-RULES.md` relies on a hook to
   repeat it, and that hook does not fire when a session has several repos open (as most
   cloud sessions do). Fix: the final report is printed by a script from recorded checks,
   with "NOT done" first. Status: BUILT for redesigns; the hook itself is NOT FIXED.

9. **Context loss drops the owner's items.** Long sessions get summarised and numbered
   requests vanish. Fix: every request is written to a numbered list on disk at the start
   and each line must end as DONE, ADAPTED, NOT DONE or OWNER. Status: BUILT.

10. **Work stranded on branches; memory too big to read.** The Loop v7 restyle sits on
    another branch and never reached main. `MEMORY.md` is 445 KB, so sessions skip it.
    `scripts/prompt_router.py` has a stale Loop row. Status: NOT DONE.

11. **Deploy mistakes.** Committed was reported as live; wrong folders deployed.
    Already covered by the `deploy-site` skill and STATUS.md. No change proposed.

12. **Credit burn.** Full audits and agent swarms after every small change.
    Fix: one fresh critic per round, three rounds at most. Status: BUILT.

13. **Owner's direct orders versus a book's stance, decided silently.** When an order
    conflicted with a book rule (The Loop refuses anything that tracks or pulls), Claude
    chose one without asking. Fix: conflicts are listed and the owner decides.
    Status: BUILT as a list; today's test still decided one silently (the jury over spec A).

## What this means

Causes 2 to 9 and 12 are process faults a script can enforce, and that part exists.
Cause 1 is the one that matters most and the script did not enforce it. Until the process
physically stops and waits for the owner's pick, it is not fixed.
