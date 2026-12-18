# Redesign guide (for the owner)

Status 18 Dec 2026: built and self-tested (20 lock tests pass). Not yet run on a real site.

## What you say
"Redesign <site>". That starts the skill `redesign`.

## What happens
1. Claude writes down what you asked, photographs the current site, and writes a strategy (reader, job, feeling, what exists only in this subject). No look yet.
2. It picks 3 to 4 benchmarks from your Top 100 list across different roles, measures them, and adds two references from outside the web.
3. It runs the design skills and writes twelve concept seeds, then kills the weak ones.
4. **It sends you one picture with three hero screens. You reply A, B, C, a mix, or none.** It stops and waits. "None" sends it back for new ideas and saves your reason.
5. It writes the exact numbers (type scale, grid, colours, motion) from the measured benchmarks.
6. It builds only the first screen and reworks it beside the benchmark.
   **It sends you that side-by-side picture. You reply approved or what is wrong.** It stops and waits.
7. Only then it builds the whole site in a staging folder, checks it, and has one critic list faults.
8. **It sends you the finished pictures. You approve or reject.** It stops and waits.
9. It prints a report: what is NOT done first.

Nothing goes live until you say "deploy <site>".

## What it cannot do
- It cannot promise you will like the first three directions. It can promise nothing is built on a look you did not pick.
- It cannot feel a real phone (heat, smoothness). It asks you up to four yes/no questions for that.

## Where things are
- Your taste, standards and every pick or rejection: `content/design/OWNER-TASTE.md`
- The Top 100 benchmarks: `docs/design-catalogue/TOP-100-BENCHMARKS.md`
- Why this exists: `docs/redesign/ROOT-CAUSES.md`
- Lock tests: `python3 scripts/redesign/selftest.py`
