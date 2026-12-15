# The Weighing v5.1: close-out pass (apply the logged leftovers), three parts

Owner (2026-11-30): "you left some fixes undone and I'm not sure why." The honest reason: earlier passes capped growth (1% per file), could not edit headers or protected text, and logged the rest as nice-to-have. This pass clears the ledger. Every logged item gets one of three outcomes, with a reason in the log: APPLIED, ALREADY FIXED (cite where), or DECLINED (a specific reason: it would add length without value, it contradicts a recorded owner decision, it is a claim we cannot source, or it touches the seven gate lines, the floor rules, the five danger conditions or a tool/ask line).

Parts (one agent at a time): **A:** 00-start, 01-i-a, 01-i-b, 02-ii-a, 02-ii-b. **B:** 03-iii-a/b/c, 04-iv-a, 04-iv-b. **C:** 04-iv-c, 05-v, 06-vi-a, 06-vi-b, 07-tools (+ Sources DOI enrichment, below).

## Your ledger (read each log's nice-to-have and owner sections for your files)
- `review/SWEEP-A.md`, `SWEEP-B.md`, `SWEEP-C.md`: the 'Nice-to-have, logged only' lists (about 77 items) and 'Needs owner' sections.
- `review/LENSFIX-A.md`, `LENSFIX-B.md`, `LENSFIX-C.md`, `FEELING-A/B/C.md`, `LEAN-A/B/C.md`, `CONSISTENCY-AUDIT.md` (section 2 'left' items L1-L9 and section 3 owner decisions), `CITATIONS-AUDIT.md` (unsupported-prose notes, optional DOI enrichments), `TOOL-NAMES-AUDIT.md` (retire in running text: 'reference sample' in prose is fine as the chapter's own term; 'mirror interview' is ours and explained; skip renaming), `TOOLS-KNOWN-AUDIT.md`.
- Headers: `short:` and `seo:` lines that still contradict the body or use 'watch'/'track'/'check' about a person (known: weighing-someone-new, weighing-a-friend, trust-as-a-skill-you-rebuild, the-boring-explanations, can-you-tell-when-someone-is-lying, the-cost-of-no, the-naming-test, certainty-is-the-tell). You MAY now edit `short:` and `seo:` lines in your files to match the body, keeping the search phrase and a `short` under about 60 words; do not change `title:`, `question:` or slugs.
- Two jokes the owner may not want near grief or fear: Bianca 'Valencia?' and Jason and Erin 'very casual about the calendar' (06-vi-a), Tony's 'a sigh that could strip paint' (04-iv-b): soften or cut so no humour sits beside a grief or control moment; keep the facts.

## Rules
- Apply quickly and minimally. Net length per file must not grow by more than 1.5%; if you add, cut elsewhere in the same paragraph.
- Never add research claims or sources not already verified in `review/CITATIONS-AUDIT.md`.
- Do NOT reintroduce long gate sentences or boxes. Use the existing `{safe}` token where a step needs a marker and none covers it.
- Do NOT edit: the seven ☐ gate lines, the three floor rules (Rule two keeps its wording, owner decision), the five danger conditions, any `::: tool` or `::: ask` line, links, Sources (except Part C's DOI task), headers other than `short`/`seo`, the chapters this-book-in-the-wrong-hands, before-you-test-is-testing-safe and when-weighing-stops (you may audit and report).
- Keep British spelling, everyday names (the cast is final), humour out of safety and fear, cold-read clarity.

## Part C extra: DOI enrichment
`review/CITATIONS-AUDIT.md` lists 11 verified DOIs missing from existing Sources entries and a Hotline shortlink to swap for its canonical URL. Add those DOIs (and the canonical URL) to the existing Sources lines, changing nothing else in those lines. The gate script now accepts a corrected line when its first 30 characters are unchanged.

## Produce
`review/CLOSEOUT-<part>.md`: a table with one row per ledger item for your files (item, source log, outcome APPLIED / ALREADY FIXED / DECLINED, the before/after or the reason). Counts per outcome. Then per file: `python3 scripts/book/rewrite-check.py`, `voice-check.py` (0 problems), `python3 scripts/book/readability.py --book scale --stdout | grep "Paragraphs over 90"` (0), fences equal. Do not build, commit, push or touch library/. Edit only your files and your log. Reply with a 12-line summary: counts by outcome, the five most important applied items, and any item you declined that the owner should reconsider.
