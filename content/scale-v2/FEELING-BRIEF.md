# The Weighing v5.1: feeling pass brief (felt moments, vulnerability, quiet conviction), in three parts

Parts (one agent each, one at a time): **A:** 00-start, 01-i-a, 01-i-b, 02-ii-a, 02-ii-b. **B:** 03-iii-a/b/c, 04-iv-a/b. **C:** 04-iv-c, 05-v, 06-vi-a, 06-vi-b, 07-tools (07-tools: only the sheets/limits prose, not the kit).

## Why (owner, 2026-11-29, verbatim)
"When weighing and teaching someone, feeling is important. Deeper vulnerability is important to help people understand their decisions and heal when people make the wrong one, or understand how they made the wrong one." Also the owner's flowing-voice prompt (see V5.1-WRITING-BRIEF.md, 'Flowing-voice rules'): full flowing sentences, emotional resonance anchored in real experience, natural cadence, warm direct language, organic transitions; for vulnerability "lean into the internal experience and unspoken tension behind the words"; for conviction "write with quiet conviction and warmth, speaking directly to the reader as an equal".

The sample audit found: examples are concrete about facts but thin on what the person feels; ~12 scenes have no body/place/feeling word; several scenes are built from label-and-answer lines ("How often: … How long: …"); chapters rarely say how it feels to have got it wrong.

## What to do
1. **Every `::: scene` (and every worked example in prose):** add one or two felt, concrete moments: what the person's body did, what they were afraid of, what they didn't say, what the room looked like at that moment. Show the internal tension behind the words. 15 to 40 words added per scene, never more than +25% length. Keep every fact, name, number, date and outcome unchanged; do not add new events.
2. **Label-and-answer scenes** (e.g. "How often: … How long: …"): turn into flowing sentences that carry the same facts and the same four answers, in the same order, while keeping each answer easy to find.
3. **Getting it wrong, and healing.** Where a chapter covers a mistake (a wrong accusation, a wrong read of danger, staying, leaving, believing, not believing), add 1 to 3 sentences, in plain words, that make it safe to understand how the mistake happened (the state they were in, what they were afraid of, what they were trying to protect) and that it makes sense without excusing harm. Never shame. Never imply a victim caused harm. Do not add new factual claims or advice.
4. **Chapter openings and the 'what to do next' moments:** where the narration is dry, add quiet conviction and warmth, speaking to the reader as an equal. One short passage per chapter at most.
5. **Cadence:** medium and longer sentences with connecting words, occasional short beat; no stacked fragments; no neat summary endings; no 'it isn't X, it's Y' shapes; no throat-clearing; no banned words (voice-check will catch).
6. **Cold-read test still applies:** no UK slang, no hidden callbacks, no brand or pop-culture references. British spelling stays ("judgement", "behaviour"). Names are the existing everyday cast; do not add or rename characters.

## Hard limits
- **Humour:** none in or next to scenes involving fear, violence, coercive control or danger, or in any safety content. In those scenes feeling is carried plainly and warmly.
- **Do not touch:** `::: tool` cards, `::: ask` lines (the kit repeats them word for word), the three floor rules, the five danger conditions, the seven gate lines, `::: warn` blocks, links, Sources, headers/slugs, tap-to-reveal answers (`sort` pairs), recall items. If you think one needs a change, report it.
- No graphic detail of harm; felt, not gory. No instructions that could help someone harm or surveil.
- Do not add research claims, statistics or advice not already in the chapter.

## What to produce
`content/scale-v2/review/FEELING-<part>.md`: (1) a table per scene or passage: file/chapter, before (first 12 words), what felt moment or tension you added, words added; (2) the 'wrong decision and healing' sentences added, with chapter; (3) scenes you left alone and why (e.g. fear or danger scenes already carrying feeling); (4) anything for the owner.

## Checks before handing back
```
python3 scripts/book/rewrite-check.py content/scale-v2/<file>.md
python3 scripts/book/voice-check.py content/scale-v2/<file>.md
python3 scripts/book/readability.py --book scale --stdout | grep "Paragraphs over 90"   # 0
grep -c '^::: ' <file>; grep -c '^:::$' <file>                                              # equal
```
Do not build, commit, push, or touch library/. Edit only your five files and your log.
