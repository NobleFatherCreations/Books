# The Weighing v5.1: whole-book consistency audit (2026-11-29)

Scope: the 59 chapters in `content/scale-v2/0[0-7]*.md` plus the two front chapters and the kit. Method: the generated `CONSISTENCY-DIGEST.md`, then the chapters behind every suspected conflict (read in full: the dial, red flag, conflict, boundary, detector, gut, gut-or-anxiety, overreacting, biases, state-you're-judging-from, reference sample, evidence, pattern, file, three explanations, boring explanations, lying, texts, the whole of 04-iv-a, the audience/power/difference/institutions/both-victim chapters, weighing someone new/family/boss, the whole of 05-v's mirror and accused/being-wrong chapters, assessment, scoring, certainty, can-people-change, expert, helping, after-you've-left, when-weighing-stops, trust, and all of 07-tools). The other chapters were checked by search for counts, thresholds, names, tool names and cross-references, not read line by line. Scripted checks: every `ch:` link, every kit `Ask yourself` line, every tool card, every gate line.

Protected text (floor rules, five conditions, seven gate lines, `::: tool` and `::: ask` lines, Sources, links, headers/slugs, the three safety chapters) was not edited; `git diff` shows no hunk inside them.

## 1. Conflicts found and fixed

Severity: H = a reader would act on or be confused by the disagreement; M = visible if you read two chapters together; L = polish.

| # | Class | Chapters | The two conflicting statements | Sev | What I did |
|---|---|---|---|---|---|
| 1 | a, d | the-gradient, one-thing-is-not-a-pattern, 00-start, the-naming-test | Gradient: "[One thing is not a pattern] gives you the four questions that measure this" (repetition only). Pattern chapter: four blanks, the last of which is "what changed when you named it". 00-start: "The Movement IV chapters are those three tests in action." Three tests, four questions, seven Movement IV tests, never mapped. | H | Gradient now says: "how often and how long are this test, getting worse is freedom again as far as it reaches your life, and what changed when you named it is response." Naming-test chapter (the first test chapter after the gate) gets its own paragraph: "These are the dial's tests under working names: this chapter and repair are the response test, the cost of "no" is the freedom test, and counting how often and how long is repetition." 00-start router now says the same in one sentence. The mapping you proposed fits the text, with one adjustment: "getting worse" is freedom only in the sense the pattern chapter itself gives ("how much of your life it reaches"); it can also mean "more often", so I wrote "as far as it reaches your life". |
| 2 | a, d | 00-start (router and how-to-use), the-gradient, kit | 00-start: freedom = "Does the person let you say no?" / "(can they hear no?)". Gradient and DIAL card: freedom = "did my life get smaller, or just my evening?" Two different tests under one name. | H | 00-start router and how-to-use now say "Is your life getting smaller (freedom)?" / "(is your life getting smaller?)". |
| 3 | a | 00-start, 07-tools (60-second weigh) | 00-start: the 60-second weigh is "the method in seven steps". The page has steps 0 to 9. | M | "ten short steps". |
| 4 | a | 60-second weigh step 2, the-gradient | Step 2: "Did naming it make things worse?" Gradient: response = "what happened when you named it", which includes it getting better. | M | Step 2 now asks "What happened when you named it?" |
| 5 | a, f | the-reference-sample, 60-second weigh step 5, Q&A | Chapter: "four marks" (named, repair, no survivable, freedom not shrinking). Step 5 lists three; Q&A lists five ("nobody is afraid" added). | M | Step 5 gains "is anyone's freedom shrinking?"; Q&A drops "nobody is afraid". |
| 6 | b, f | gut-feeling-or-anxiety, Q&A | Q&A: "If reassurance wears off within twenty minutes, that's the giveaway." Chapter: "each yes helps for about an hour"; the one-answer test waits an hour. | M | Q&A: "within the hour". |
| 7 | b, f | scoring-your-own-past-calls, its short, Q&A, track-record sheet | Body: "After eight or ten entries, a direction may appear." Short, Q&A and sheet: "After ten entries". | L | Body now "After ten entries". |
| 8 | b | am-i-the-one-doing-it | Chapter: "Plenty of honest people find one or two real habits". Reading tree: "If you found two or three real entries → workable". One entry fell between "nothing" and "two or three". | M | Tree: "one to three real entries". |
| 9 | a | the-naming-test | ONE-SENTENCE CHECK card and sort answer: "five minutes in, are we still talking about what they did?" The sort's question: "Ten minutes after you raised the dinners". | L | Sort says "Five minutes after". |
| 10 | c | the-naming-test | Step 6: "If the first time brought a reroute or a big reaction, don't run it again." The chapter's own scene, "The protocol, run twice", reruns it after a reroute, and Step 5 says one reroute "is an observation". | H | Step 6: "If the first time brought fear or a big reaction, don't run it again: talk to someone you trust first." That matches the sort ("If it frightened you, stop testing") and the gate. |
| 11 | c, g | the-cost-of-no, before-you-test (gate line 2) | Cost of no: "If a scene is possible, don't test: that's the gate." Gate line 2: "rage, punishment or a price I feared". Any possible row would block the test for ordinary readers, and the gate does not say that. | M | "If a scene you'd fear is possible, don't test: that's the gate." |
| 12 | stale tool name | 00-start, scoring-your-own-past-calls (8 times), track-record sheet, how-to-use | The tool is TRACK RECORD; the prose still said "the logbook shows you", "A logbook takes a few minutes", "opens the logbook", "points at your logbook", "The logbook is for calls". How-to-use listed "the dial, the ladder, the gate". | H | All eight changed to "track record"; the two H2s "The logbook" and "The logbook, used" became "The three lines" and "The three lines, used" (INBOUND-ANCHORS says headings may change); "the ladder" became "the evidence ladder". Gate stays "the gate". |
| 13 | e | the-gut-sensor-or-smoke-alarm | "As [chapter one] said, a camera records only what was said or done." Chapter one has no camera (zero uses of the word). | M | Reworded and kept the link: "[Chapter one] split one evening into what happened and what it resembled. A camera records only what was said or done, and a **sensor** reading is a feeling with camera facts behind it". |
| 14 | h | the-naming-test, conflict-or-control, reading-a-text-message, 06-vi-b | Same name, different people: Maya (ch 1 scene, partner Sam) vs Maya and her brother Tom (naming test); Tom (reference-sample scene) vs that Tom; Dana (text scene, roommate) vs "Dana and Priyesh" (conflict); Josh (text scene) vs "wrong about Josh" (changing-your-mind). voice-check only counts scene blocks, so it missed these. | M | Naming test: Ivy and Callum. Conflict: Hetty and Priyesh. Changing-your-mind: Rob (3 uses). |
| 15 | i | how-to-use-this-book, scoring, three explanations | Promise: "Where a tool is ours and not a research finding, the chapter says so." Scoring and three-explanations did not say so. | L | One short clause each: "our own practical aid and not a tested instrument"; "The drill itself is our practical aid, not a tested method." No research claim added. The gate chapter also lacks it (protected, see section 3). |
| 16 | style | is-it-you-or-is-it-everyone | "the neighbor who drops by" in a British-spelling book. | L | "neighbour". |

## 2. Conflicts found and left, with reasons

| # | Class | Chapters | What | Sev | Why left |
|---|---|---|---|---|---|
| L1 | a | certainty-is-the-tell | Short lists four signs ("explain everything, survive every fact, punish doubt, grow surer without new evidence"); body, glossary and kit say a five-point shape check (clean split omitted). | M | Header (`short`) is not editable under the rules. Suggest adding "split the world clean" to the short at the next header pass. |
| L2 | a | when-you-both-say-victim | Short: "who tells the story first". Body heading, glossary and Q&A: "who tells the story afterwards". | L | Header. Same meaning. |
| L3 | a | reference-sample, trust-as-a-skill, 60-second weigh | Four marks vs "three signals: named, repair, what does a no cost". | L | By design (trust drops the freedom mark). No contradiction once the mapping is read. |
| L4 | a | cost-of-no, weighing-someone-new | The price list has six lines; the tracking practice and the pointer in weighing-someone-new use three ("temperature, access, framing"). | L | Deliberate simplification for the practice. The table keeps its name; "the price list" is the table, not the old tool name (the tool is COST OF REFUSING). |
| L5 | d | when-youre-the-one-accused | Three explanations there: "they're wrong, it's a misunderstanding, they're right", not hostile / neutral / you. | L | The drill is adapted to the accused's seat and says what would tell them apart. Flag only. |
| L6 | a | accused, being-wrong-well, lying | Three different sets called "four moves". | L | Each is named in its own chapter; no reader meets them side by side. |
| L7 | a | before-you-test (compare table) | The movement's table is headed "The tests in this part" and lists seven (naming, repair, no, targeting, power, norm, institutions). Only the first three are the dial's tests; the others are context checks. "Four discriminators" (PURPOSE-AUDIT, plan.json) appears nowhere in the book text. | M | Protected chapter. The new naming-test paragraph says which three map; the other four stay as context checks. Owner may want a clause in the table intro. |
| L8 | h | reading-a-text-message | "Who's Sam? Why is he liking your photos?" (a hypothetical) vs Sam, Maya's partner (ch 1). | L | Different roles, no shared facts. Rename if you want zero reuse. |
| L9 | h | the-state-youre-judging-from | Marcus "has slept four hours, three weekends running"; "his four Sunday notes". | L | Not contradictory (notes may start earlier). |

## 3. Owner decisions (protected text; audited only)

1. **Movement IV opener** (`before-you-test-is-testing-safe`). It already says the tests "are the dial's three tests (freedom, repetition, response) in action". Its compare table then lists seven tests. I put the mapping in `the-naming-test` instead (the first test chapter). Decide whether the gate chapter's table intro should carry one clause too.
2. **Leaving-made-hard wording differs.** Rule three: "difficult or expensive or dangerous". `when-weighing-stops`: "difficult, dangerous or impossible" (helping-someone-else-weigh repeats it). 00-start danger box and 60-second weigh: "hard or dangerous". Only rule three says "expensive"; only the stops page says "impossible". Pick one wording for the five conditions.
3. **Writing things down when afraid.** 00-start safety line 3: "If you're afraid of this person, or they check your phone or your things, don't write this down." `when-weighing-stops`: "If you can keep a record safely, keep it ... If keeping it isn't safe, don't." These agree in spirit but a frightened reader gets "don't" in one place and "keep it if safe" in another. The file chapter ("for a serious situation you probably should") leans the second way.
4. **"The one condition" for acting on suspicion.** Stops page: a child at risk is "the one condition where you act on suspicion rather than evidence". Gate chapter: "the one situation". `secondhand-accounts` and `helping-someone-else-weigh` also say to act protectively before weighing when someone may be in danger. Not wrong, but "the one" is absolute.
5. **The weighing sheet's "Stop here first" block** merges gate lines and condition lines ("I'm physically afraid" is a condition; the gate's fear line is "When I picture naming something to them, my body feels afraid"). The sheet says it is shortened, so it is not a copy, but the ☐ wording is not identical to either list.
6. **The gate has no "this is ours" line** (SAFE TO FIND OUT? is our checklist, not a validated instrument), though how-to-use promises each chapter says so. The kit intro says it once.
7. **Tool names the owner kept:** "the gate" for the seven lines (used as such everywhere), "the dial" for DIAL in prose, "the ladder" for the rungs in `what-is-evidence` ("The courtroom ladder", "The ladder at a birthday party"). These read fine next to EVIDENCE LADDER. No action needed unless you want the cards' capitals everywhere.

## 4. Checks run

**Cross-references (class e).** 689 `ch:` links; 0 point to a missing slug. Link text differs from the full title in about 130 distinct text and target pairs, all short forms of the right chapter (for example "Weighing family", "The two errors", "Before you test"); none names a different chapter than it targets. Positional phrases verified against the chapter order: "Chapter two" and "chapter one" (ch 1 = you-learned-to-see, ch 2 = wrong-hands), "the first chapter" (five uses), "the last chapter" (gut, after detector), "the next chapter" (wrong-hands to two-errors, detector to gut, certainty to can-people-change, after-you've-left to when-weighing-stops, stops to changing-your-mind), "forty-three chapters" (exactly the chapters before Movement V). One wrong: the gut chapter's "chapter one said ... camera" (fixed, row 13). Rule references ("rule one/two/three") all point at the right rule.

**Kit versus chapters (class f).** All 9 `::: tool` cards (DIAL, AFTERMATH CHECK, EVIDENCE LADDER, THREE EXPLANATIONS, SAFE TO FIND OUT?, ONE-SENTENCE CHECK, COST OF REFUSING, DASHCAM, TRACK RECORD) match the kit's name, "When" line and "Ask yourself" line word for word. The kit's list has no literal `::: tool` fences (it uses bold links), so I matched the text, not the fence. All 50 kit "Ask yourself" lines match the chapters' `::: ask` lines exactly. The kit's seven gate lines are byte-identical to the gate chapter's. The three floor rules in the kit match rule one, two and three.

**Tool-name sweep.** Old names searched for: the logbook, the plain sentence, the test weight, the morning after, the price list, the dashcam, the ladder, the gate. Stale uses found and fixed: "logbook" (10 uses). Left on purpose: "test weight" (the kitchen-scale metaphor in the reference-sample chapter), "the morning after" (the chapter's own image and AFTERMATH CHECK's question), "the price list" (the table in the cost-of-no chapter). Counts: "nine tools / nine chapters with a tool" consistent everywhere (how-to-use, kit, glossary, limits, 60-second weigh); "eight tools" appears nowhere in the book text (only in the LEAN brief and PURPOSE-AUDIT).

**Counts verified against the body.** Seven notches; eight sort items in the gradient; three tests; four blanks; four rungs; four marks; five feelings (gut or anxiety); eight biases; eight mirror questions; six boss lines; six expert questions; five power questions and five institution questions; five shape-check points; six pre-flight lines; ten-item countdown; seven gate lines; five conditions; nine tools; fifty chapter questions in the kit; ten steps in the 60-second weigh (fixed from "seven").

**Safety statements (class g).** The five conditions, seven gate lines and crisis advice ("call your local emergency number"; "contact the domestic abuse service where you live"; child at risk to the police or child protection) read the same wherever they appear except the wording variants in section 3.

**Per edited file** (run from the repo root; baseline is `git HEAD`):

| File | rewrite-check | voice-check | fences `::: ` / `:::` | Words before to after |
|---|---|---|---|---|
| 00-start.md | 0 problems | 0 problems | 2 / 2 | 2545 to 2557 |
| 01-i-b.md | 0 | 0 | 27 / 27 | 6278 to 6287 |
| 02-ii-a.md | 0 | 0 | 30 / 30 | 8581 to 8590 |
| 03-iii-a.md | 0 | 0 | 30 / 30 | 6243 to 6245 |
| 04-iv-a.md | 0 | 0 | 34 / 34 | 7747 to 7761 |
| 04-iv-b.md | 0 | 0 | 43 / 43 | unchanged (8969) |
| 05-v.md | 0 | 0 | 44 / 44 | unchanged (9643) |
| 06-vi-a.md | 0 | 0 | 44 / 44 | 9293 to 9298 |
| 06-vi-b.md | 0 | 0 | 52 / 52 | unchanged (10915) |
| 07-tools.md | 0 | 0 | 4 / 4 | 8746 to 8748 |

`python3 scripts/book/readability.py --book scale --stdout | grep "Paragraphs over 90"` gives `**0** in 0 chapters` (my first insertion into the naming test made one 117-word paragraph; it is now two). Net change across the book: +53 words on about 128,600 (0.04%). Not built, not committed, not pushed; `library/` untouched.

## 5. Counts

- Conflicts found: 25 (16 fixed, 9 left with reasons).
- Owner decisions on protected text: 7.
- Text replacements applied: 42 across 10 files (including one paragraph split).
- Edits to protected text: 0.
