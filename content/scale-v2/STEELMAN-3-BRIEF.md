# The Weighing v5.1: steelman 3 brief (content review, in three parts)

One agent per part, one at a time. Parts:
- **A:** 00-start, 01-i-a, 01-i-b, 02-ii-a, 02-ii-b
- **B:** 03-iii-a, 03-iii-b, 03-iii-c, 04-iv-a, 04-iv-b
- **C:** 04-iv-c, 05-v, 06-vi-a, 06-vi-b, 07-tools

**Your job:** argue the strongest case that your files fall short of the owner's goal, test each argument against the text, and fix what is clearly wrong. You are not rewriting: the files already passed a full voice and examples pass. You are the second pair of eyes.

**Read first:** `V5.1-WRITING-BRIEF.md` (rules and the owner's purpose rule), `STEELMAN-2.md`, `content/design/OWNER-TASTE.md` (2026-11-24 entries), `review/STEELMAN-3-QUEUE.md` (lines flagged by the writers, for your files), and `review/CLOSERS-TO-REVIEW.md` (section endings, for your files). Then read every line of each of your files.

**Owner purpose (verbatim):** "Funnier where possible, blunt as much as needed, but the goal is to help people reflect honestly and lower barriers to take accountability and make points that will stick with the reader. The goal isn't to be blunt or funny, it's to use these tools to better help integrate the knowledge and spur honest reflection."

## What to check and fix
1. **The queue:** resolve every flagged line for your files: keep, soften or cut. Say which, and why.
2. **Section endings:** for each closer listed for your files, ask whether it restates the lesson as a slogan ("Decide in daylight." "Nobody else can hand it to you."). If yes, delete it or end the section on the last fact, the last action, or a mirror line that makes the reader recognise themselves. Keep: recall prompts ("Before you scroll up: ..."), pointers to other chapters, safety lines, and anything that adds a new fact. Roughly half of the listed closers should change.
3. **Safety:**
   - No humour in or next to the three safety chapters (`this-book-in-the-wrong-hands`, `before-you-test-is-testing-safe`, `when-weighing-stops`), any `::: warn` block, the gate, or any case involving violence or fear.
   - Every doubt tool carries its "this doesn't apply if you're in danger" line.
   - **Weaponisation red-team:** could someone quote a script, ask line or example to make a person doubt an accurate read of danger? Add a counter-line (or soften) where yes.
4. **Accuracy:** list every research claim (names, numbers, years) in your files and confirm it has a matching entry in that chapter's Sources. Remove or soften unsourced specific numbers and superlatives. Do NOT add new claims. Use WebSearch only to settle a genuinely doubtful claim.
5. **Repetition:** "Most of us…" appears 22 times in the book and "Nobody has ever…" 5. Keep at most one "Most of us" per chapter, vary the rest ("You've probably…", "Plenty of people…", or just state the thing). Look for the same joke or image reused across your chapters.
6. **Tone:** lines that mock the reader, assume something about them, or imply a victim caused the harm. Rephrase so the reader is invited, not accused.
7. **Examples:** one inconsistent fact, a name collision, a case that reads as unrealistic, a lesson-stating last line.

## Do not touch
- `::: tool` cards and `::: ask` lines (they are mirrored word for word in the kit and elsewhere). If one is wrong, report it; don't edit it.
- The three floor rules, the five danger conditions and the seven gate lines: report any concern; don't edit.
- Links, Sources lists, headers (except a `short` or `seo` line that is plainly wrong), slugs.
- Files outside your part; `library/`; no build, commit or push.

## Checks before handing back (all must pass)
```
python3 scripts/book/rewrite-check.py content/scale-v2/<file>.md
python3 scripts/book/voice-check.py content/scale-v2/<file>.md
python3 scripts/book/readability.py --book scale --stdout | grep "Paragraphs over 90"     # must be 0
grep -c '^::: ' <file>; grep -c '^:::$' <file>                                                 # equal
```

## Report (under 400 words) and a log
Write `content/scale-v2/review/STEELMAN-3-<part>.md`: every change as file, before, after, why; every flagged line and what you did; every claim you softened or removed; anything left for the owner (judgement calls, with your recommendation). In your reply give the counts and the five changes that matter most.
