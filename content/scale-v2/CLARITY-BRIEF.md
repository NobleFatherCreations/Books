# The Weighing v5.1: clarity pass brief (jokes, understanding, natural sentences), in three parts

Parts (one agent each, one at a time):
- **A:** 00-start, 01-i-a, 01-i-b, 02-ii-a, 02-ii-b
- **B:** 03-iii-a, 03-iii-b, 03-iii-c, 04-iv-a, 04-iv-b
- **C:** 04-iv-c, 05-v, 06-vi-a, 06-vi-b, 07-tools (and in 07-tools: re-sync the kit, see below)

## Why this pass exists: the owner's feedback (verbatim, 2026-11-28)
- On two safety lines: "Can you make it sound more natural like 'not much is easier from THE inside or distance first - when you can get to it safely' your examples sound weird without the extra word".
- On two jokes: "number 2 and 3 make absolutely no sense to me I don't understand them". Those were: *"zooming in to check whether he looked guilty at a barbecue, you've met the pen"* (it called back to a red-pen image two paragraphs earlier, so out of place it meant nothing) and *"you absolute goldfish"* (a British insult).
- "I would like an audit on the jokes and understanding, and natural sounding connectors in sentences."

So the owner is reading sentences that are too clipped, and jokes that only work with hidden context or regional slang. The first pass optimised for punch. This pass optimises for being understood the first time, in a natural speaking voice, with the humour kept where it lands.

## Rules for this pass
**1. Natural sentences.** Write the way a smart friend talks:
- Keep the small connecting words: articles (the, a), prepositions (to, from, in), and connectors (and, but, so, because, then, which). "Not much is easier **from the inside**", not "nothing is easier from inside". "When you can get **to** it safely", not "when you can get it safely".
- No headline or telegram style. Bold lead-ins like "**Distance first.**" are fine as labels only if the same sentence continues naturally; otherwise write a full sentence.
- Fragments are allowed rarely (about one per section) and only where a person would really say them out loud.
- Keep contractions and varied sentence length. Do not make it stiff or formal. The voice stays blunt, dry and warm.

**2. The cold-read test for every joke, mirror line, metaphor and callback.** A reader who landed on this page from a search, with no memory of earlier chapters, no British slang, no pop-culture knowledge, must get the point in one read. It fails the test if it:
- calls back to an image or phrase from elsewhere without restating it in the same paragraph;
- uses UK-only words or insults (muppet, goldfish as an insult, bin, loo, takeaway, boiler, nan, mate, quid, lift for elevator, queue, "round forty-one" style references to nothing the reader knows);
- relies on a pop-culture, brand or sport reference;
- is a metaphor that needs a second reading;
- carries no truth or self-recognition (the owner's purpose rule).
Fix a failing joke by restating what it needs, swapping the idiom for a plain international one, or cutting it. If it needs explaining, cut it.

**3. Understanding.** Anything a reader would have to reread: jargon used before it is defined, an abbreviation, a sentence with three ideas, a pronoun with no clear owner, "this" or "that" pointing at nothing. Make it plain.

**4. Keep:** British spelling ("judgement", "behaviour"), every link, Sources, headers (unless a `short` or `seo` reads unnaturally; keep its search phrase), the block structure, and the examples' facts. Do not add new factual claims.

## Tool cards, ask lines and safety text
- You MAY edit a `::: tool` card line or a `::: ask` line if it reads clipped or unnatural. If you do: (a) update that chapter's matching recall item (the sort or check answer that repeats it) in the same edit, and (b) list every old line and new line in your report (a table), because the kit and FAQ repeat them and will be re-synced.
- Safety text (the three floor rules, the five danger conditions, the seven gate lines, the crisis page): do not change meaning. You may fix connecting words in the crisis page's and safety chapters' ordinary prose, but for the rules, conditions and gate lines themselves, report any unnatural phrasing and propose a new wording in your report without editing.
- No humour is added or kept in or next to safety content.

## Part C only: re-sync the kit
After the chapters are final (Parts A and B are already committed when you start): rewrite the kit's tool lines (`field-card` in 07-tools.md), the "Every question, by movement" lines, and any FAQ or A to Z text that quotes a chapter's tool or ask line, so each repeats the chapter's current wording **word for word**. Run the checks below that confirm this.

## What to produce
Write `content/scale-v2/review/CLARITY-<part>.md` with:
1. **Joke and metaphor table (this is the audit):** one row for every joke, mirror line, metaphor, callback and idiom in your files: file and chapter, the quote, passes the cold read (yes or no), and the action (kept, rewritten to what, cut).
2. **Natural-sentence log:** the 20 biggest rewrites (before, after), and the count of clipped sentences fixed.
3. **Understanding log:** each unclear sentence or undefined term you fixed.
4. **Tool and ask changes** (old, new), if any.
5. Anything for the owner (judgement calls).

## Checks before handing back (all must pass)
```
python3 scripts/book/rewrite-check.py content/scale-v2/<file>.md
python3 scripts/book/voice-check.py content/scale-v2/<file>.md
python3 scripts/book/readability.py --book scale --stdout | grep "Paragraphs over 90"      # 0
grep -c '^::: ' <file>; grep -c '^:::$' <file>                                                  # equal
```
Do not build, commit, push, or touch library/. Edit only your five files and your log.
