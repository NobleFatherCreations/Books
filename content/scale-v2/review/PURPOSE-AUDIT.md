# The Weighing: Purpose Audit (2026-11-29)

Auditor scope: does the book still do what it was built to do, after the voice, clarity, feeling and safety passes? Read-only. Evidence base: plan.json, book.json, 00-start in full, the `short` header plus roughly the first 250 and last 200 words of all 59 chapters in 01 to 06, all 8 tool cards, the kit (07-tools, skimmed), and six full chapters (the-gradient, conflict-or-control, the-boring-explanations, the-naming-test, am-i-the-one-doing-it, assessment-is-not-decision). Counts below come from a Python pass over the source; where a figure is an estimate, it says so.

Size: 59 ordinary chapters = 115,303 words of body (117,393 with Sources), mean 1,954 per chapter, 23 of 59 at or over 2,000, longest 2,708. Plus 00-start (2,305) and the toolbox (9,157).

## 1. The spine test

**Verdict: passes at the front door, weakens in the middle, and the spine's own centrepiece is not routed to.**

The book's first screen does the job. 00-start, line 1: "Somebody did something, or keeps doing something, and you'd like to know whether it's a bad week or a bad person before the group chat finishes voting." Its `short`: "Is it manipulation, or a bad week? Start with the person on your mind." A new reader knows the question and the choice. how-to-use-this-book is equally clear: "This is a book about being right about people, which is harder than being suspicious and harder than being nice", and the three promises name both errors.

Movement openers, first lines (the part blurbs in plan.json are in brackets):

| Movement | Opener | Does it say what you will decide? |
|---|---|---|
| I (ch 1) | "You've just finished learning to see... This book is about telling the toast from the fire." | Yes. Best opener in the book. |
| II (your-detector-has-a-history) | "Every alarm was installed by somebody." | No. About the instrument; the ordinary-vs-control question is absent for ~250 words. |
| III (what-is-evidence) | "'He humiliated me.' Is that evidence?" | Indirectly yes. |
| IV (before-you-test) | "Stop here before you run any test in this part of the book." | No. It is a safety gate; the movement's job (the tests that separate manipulation from ordinary failure) is not stated on this page. The blurb in plan.json does say it ("Four discriminators that actually separate manipulation from ordinary human failure") but that never reaches the reader's screen. |
| V (am-i-the-one-doing-it) | "For forty-three chapters this book has tested other people's behaviour... Now the tests turn around." | Yes. |
| VI (assessment-is-not-decision) | "Is this manipulation? ... What am I going to do?" | Yes, very well. |

Three burial findings on the spine:

1. **The router never sends anyone to the centrepiece.** 00-start links zero times to `the-gradient`, `what-is-evidence`, `the-discipline-of-three-explanations` or `the-reference-sample`. The "Is this normal in my relationship?" trio is conflict-or-control, one-thing-is-not-a-pattern, the-cost-of-no. The dial (the instrument that answers "ordinary or control?") is reachable only through the "No time?" link to the 60-second weigh, step 2. how-to-use-this-book mentions "the dial" once, in passing ("such as the dial or the dashcam"), and never says what it is.
2. **The dial comes late in a linear read.** A reader going front to back meets about 6,800 words (the rationale, the safeguard, the two errors, base rates) before ch 5, the-gradient. Those four chapters are sound, but they are caveats and priors before the instrument.
3. **Two parallel "test" systems are never mapped to each other.** The gradient defines "the three tests" (freedom, repetition, response). Movement IV is billed as "four discriminators" (naming test, repair, cost of no, audience/power). They are the same instrument seen twice (response = naming test + repair; freedom = cost of no; repetition = the pattern questions) but no page says so. "The three tests" appears nine times in the whole book, in the-gradient, the kit and one Movement IV chapter (weighing-family, 04-iv-c line 185). A reader cannot easily recite them after Movement IV. Eight tools, seven notches, seven gate lines, four pattern blanks, three tests, four discriminators, five certainty points, six boss lines and eight mirror questions is a lot of numbered sets.

Does the manipulation-vs-ordinary question stay visible? Mostly yes, in the chapter `short` lines and H2 question headings ("Is it manipulation, or are they just tired?"), which keep it in the reader's own words. It is least visible in Movements II, V and VI, where the chapters are about the instrument, the self and the aftermath.

## 2. Share of the book

Method: block-level parse of every `:::` block plus prose, then per-paragraph keyword flags for safety and reassurance. Figures are percent of ~117k body words and are approximations. (c), (d) and (e) are estimates with stated ranges; blocks are exact.

Exact block shares (of 117,393): plain prose 57.1%; scenes 11.8% (64 scenes, 13.8k words); sort/"say it back" blocks 10.3%; warn blocks 5.1%; compare tables 4.2%; try boxes 4.0%; bridges to other books or to Long After 1.8%; Sources 1.8%; script 1.1%; check 1.0%; pull 1.0%; tree 1.0%; ask 0.7%; myth 0.5%; tool cards 0.2%.

| Category | Share | Basis |
|---|---|---|
| (a) Weighing, tool and teaching content (incl. sort/compare/tree/script/try) | ~62% | Remainder after the rest. Of this, about 46% of the book (Movements III and IV, 53.9k words) is direct discrimination of other people's behaviour. Movement I frames (12%), II is the instrument (14%), V is the mirror (9%), VI is aftermath (18%). |
| (b) Worked examples (scenes) | 11.8% | Counted exactly. The 10% of sort blocks also carry short cases with outcomes, so total example-form content is ~20%. |
| (c) Safety gates, warnings, exits | ~12% (range 10 to 14) | The three safety chapters (when-weighing-stops 1,582, this-book-in-the-wrong-hands 1,694, before-you-test 2,242 = 5.5k, 4.7%) plus ~8.7k scattered: warn blocks in other chapters ~5.4k, check ~1.0k, 53 copies of the gate line ~0.95k, safety paragraphs ~1.4k. A crude paragraph-keyword count gives 16%, which over-counts. |
| (d) Reassurance, healing, felt-vulnerability | ~5% embedded (range 4 to 6), plus ~11% of the book in chapters whose main job is healing | Embedded: 67 explicit reassurance sentences (1.2%), ~55 "If you've lain awake / sat in the car..." empathic lines (~1.4k words), and 22 of 64 scenes closing on a body or feeling beat. The healing-first chapters are in Movement VI (grief-in-the-costume, the-retrospective-rewrite, when-you-cant-ever-know, weighing-after-youve-left, changing-your-mind-out-loud, trust-as-a-skill) and sit after the tools, which is where they belong. |
| (e) Humour | ~4 to 5% (estimate) | Roughly one joke beat per 250 to 300 words (e.g. "Most of us have nodded along to a stranger diagnosing a pan"; "a rule in a yoga outfit"). I counted 7 beats in the-gradient. Lexical sampling cannot count this exactly. |
| (f) Sources and other | ~3.5% | Sources 1.8% plus cross-book bridges 1.8%. |

Does the balance serve the purpose? Yes, with one caveat. About three-fifths of the book is the method, and (c) and (d) together (~17%) are not excessive for a book whose main risk is being used against its reader. The caveat is distribution, not total.

Chapters where (c) or (d) crowds (a):

- **when-weighing-stops** (32% of words in warn/check/bridge, the rest also safety): all safety by design. Correct.
- **this-book-in-the-wrong-hands** (24% in blocks) and **before-you-test** (22%): by design.
- **am-i-the-one-doing-it** (17%, 2,574 words): the long "If you were trained to take the blame" warn plus a bridge plus a scene is more apparatus than the eight questions need, but the mirror interview is strong enough to survive it.
- **when-you-both-say-victim** (13% warn+bridge; also 262-word scene and 220 words of sorts) and **can-people-change** (11% warn+bridge; two scenes, 418 words): the weighing content is present but is surrounded.
- In movement terms, **Movement II (nine chapters, 14%)** is the most (d)-flavoured stretch before any tool is used on another person. It earns its place (the calibration claim), but a reader looking for "is this ordinary?" waits through it.

## 3. The two-sided test

I classified all 64 scenes by outcome using the final lines.

| Outcome | Scenes | Share | Examples |
|---|---|---|---|
| Benign or ordinary (explained, repaired, or let go) | 31 | 48% | Lena/lasagne (the-gradient); Gabe's bounced rent (the-boring-explanations); Gina's file "least interesting coffee of my life"; Josh/the haircut text; Ruth's elevator emails; Pam's call-back (trust-as-a-skill) |
| Control or a clear pattern (incl. 2 where the reader is the one doing it) | 25 | 39% | Andre/Nicole "A quiet house"; Sean/Carla naming test; Greg/Tariq silences; the boss scenes; the Collective |
| Ambiguous or unresolved | 8 | 12% | stonewalling vs bad day (ch 1); can't-know scenes; Dave "first no as the test"; Funmi "Honestly, it's fine" |

By movement the split holds: I = 4 benign / 3 control / 1 ambiguous; II = 6 / 3 / 1; III = 8 / 4 / 1; IV = 6 / 6 / 2; V = 4 / 3 / 0; VI = 3 / 6 / 3. The gradient's own sort has 4 left-of-dial and 4 right-of-dial items.

**Reading:** the book does not lean anxious. If anything the prior leans toward the benign by design ("Manipulation is an expensive explanation"; "Usually they're tired"), and it keeps real counterweights: "Some behaviour has no boring version" (the-boring-explanations), the freedom test, the quiet-house scene, and the closing of ch 1, "Sometimes the hostile explanation is simply the correct one." It does not read as dismissive either, because the benign verdicts are earned by a check (Gina's file, the rent), not asserted.

Two real imbalances:

1. **Chapter-level one-sidedness in the key discriminator chapters.** conflict-or-control has only control scenes ("A quiet house"). the-naming-test has only the failing run (Sean/Carla twice) plus a one-line 7pm/10pm pass. the-boring-explanations has only the benign scene. Each is right in isolation, but the reader never sees the same tool return the opposite answer in the same chapter. The fix is cheap (see §5).
2. **The control scenes resolve with a formula.** 14 of 64 scenes (and ~14 of the 25 control scenes) end with the protagonist contacting an advice service ("contacts the domestic abuse service where he lives and starts talking it through with someone who has no stake in the answer" appears in five scenes almost verbatim; "domestic abuse service where" appears 22 times in the book). It is responsible, but it reads as a stamped ending and makes the control outcome predictable by the last paragraph.

## 4. Decision power

After reading, is a reader more able to make and trust a decision? Yes. This is the book's best-delivered quality.

Best:

- **assessment-is-not-decision** (ch 49): the thermometer/thermostat, "Proof is for accusations", the four combinations all legitimate, windows and walls, the proportional-response tree. Quote: "'I'm done' needs no proof. 'He's an abuser' needs some. People get this backwards in both directions." This is the clearest decision content in the book.
- **the-gradient / THE DIAL** ("did my life get smaller, or just my evening?"): turns a binary into a placeable choice and gives three observable tests.
- **the-boring-explanations** with the boring-fix table (cause / fix / if boring / if not): converts a feeling into an experiment.
- **one-thing-is-not-a-pattern** (four blanks) and **the-naming-test** (act, effect, stop; watch "where did the subject go?").
- **The 60-second weigh** (seven steps, ends on two sentences kept apart) and the weighing sheet.

Least:

- Movement II, individually (the-biases-in-everyone, the-state-youre-judging-from, grief-in-the-costume): self-knowledge and safe-to-think content with few levers. Valuable, but the least portable.
- **can-you-tell-when-someone-is-lying** (2,708 words, the longest chapter) and **reading-a-text-message** (2,115): the take-away is "don't trust faces or texts, ask a plain question", which could be said in a third of the space.
- **the-biases-in-everyone**: a catalogue with a reference list.

Portability (the retention system): strong in design. Eight tool cards, each in the form "When [moment, in the reader's words]. Ask yourself: [one question]", plus 46 `ask` lines and 43 `try` boxes with a time estimate ("It takes about three minutes"). The kit puts the eight on one screen by what's happening to you, with the gate and the three rules on top.

Retention gaps:

- **The strongest discriminators have no card.** The limits chapter says the book is confident about exactly two things: "the aftermath of a harm (whether it can be named, whether repair happens, what a refusal costs) tells you more than the harm itself." Yet of the 8 cards only THE PRICE LIST covers that. The naming test and the repair check have no card, though THE NAMING TEST's own `ask` line ("five minutes in, are we still talking about what they did?") is the best single carry-away question in Movement IV. Meanwhile THE GATE is a safety step, not a weighing tool, and three cards (TEST WEIGHT, DASHCAM, LOGBOOK) point inward.
- **The three tests (freedom / repetition / response) are not on any card.** The DIAL card carries only "did my life get smaller, or just my evening?", which is the freedom test alone.
- Cards depend on knowing which chapter you are in; the router (00-start) never links to the cards' chapters in the order of the tools.

## 5. Drift and burial

What recent passes added that works against, or crowds, the purpose:

| Drift | Evidence |
|---|---|
| **Gate-line repetition** | The sentence "**Not if you're afraid of this person, or they check your phone.** Don't write this down or ask them. Read [When weighing stops] first." appears 53 times (5 chapters open with it, before the hook, including the-naming-test, the-cost-of-no, power-changes-the-meaning, difference-is-not-malice, the-gut-sensor). `warn` blocks appear in 54 of 59 chapters (99 blocks). The "if someone hands you this chapter/book..." line appears 26 times, and `ch:this-book-in-the-wrong-hands` is linked 61 times. `ch:when-weighing-stops` is linked 131 times. Each is correct once. Repeated, they train the eye to skip the box, which is the opposite of the intent for the one reader who needs it. |
| **Scene length creep** | The brief caps scenes at "about 220 words". 24 of 64 exceed 220; 10 exceed 260; the longest is 295 (weighing-a-boss). Mean 206. |
| **Chapter length growth** | Mean 1,954 words; 23 of 59 at or over 2,000; the book is ~115k words for a method whose 60-second version fits on one screen. For a book "you can carry", this is the largest drift risk. |
| **Closer tics** | 22 of 64 scenes end on a body-feeling beat ("her shoulders drop a little", "her voice shakes", "has to sit down", "the old ache has loosened"). The felt-vulnerability pass worked, but it is now a signature the reader will anticipate. Add the formulaic referral ending (§3) and about half the scenes end on one of two beats. |
| **Therapy-speak creep** | Mild. Phrases like "that fear deserves a kinder look than the sentence got", "hurt was most likely doing the steering", "nothing in this chapter is here to laugh at that" are warm and good, but they sit in a book whose chapter 45 warns against borrowed clinical authority. Frequency is about one per chapter; it is not over the line, but it is the area to watch. |
| **Hedging** | Honest hedges are mostly well-placed ("One good reaction isn't proof either, because controlling people can adapt convincingly"). The blunting risk is cumulative: "usually", "most", "often", "may", "might" occur ~440 times in ~115k words, and several tool chapters end a strong rule with a qualifier. Not a fault chapter by chapter; it matters in the two-sided chapters (naming test, price list) where the reader most needs a firm reading. |

What got buried:

- The spine statement ("three tests: freedom, repetition, response") and its link to the four discriminators.
- THE DIAL in the router and in how-to-use-this-book.
- The naming test and the repair check as portable cards.
- The two-sided outcome inside the key discriminator chapters.

### The five highest-impact fixes

1. **Put the spine in the front door and the router.** In 00-start, under "Is this normal in my relationship?", add the dial as item 1 ("Not sure how bad it is: [The gradient](ch:the-gradient), seven notches from rude to abusive, and three tests that move a behaviour"); and in how-to-use-this-book, under "It gives you something to use in the moment", replace "such as the dial or the dashcam" with the dial's three tests spelled out: "Did your freedom shrink? Does it keep happening? What happened when you named it?" Then one sentence in the Movement IV opener (before-you-test) saying these chapters are those three tests in action. This fixes the biggest buried-spine problem for no new chapters.
2. **Cut the gate and "hands you this" repetition to where each one does work.** Keep the full gate line ("Not if you're afraid of this person, or they check your phone. Don't write this down or ask them. Read When weighing stops first.") only on the try boxes that involve writing about a person; replace the other ~25 with the short form "Private only. If this person checks your phone, keep it in your head." and remove it from the five chapter-opening positions (the-naming-test, the-cost-of-no, power-changes-the-meaning, difference-is-not-malice, the-gut-sensor-or-smoke-alarm) so the first line is the hook, not the warning. Keep the "If someone hands you this chapter..." box only where it is a distinct risk (the-vocabulary-as-a-weapon, difference-is-not-malice, the-boring-explanations, the-naming-test, the-gradient, this-book-in-the-wrong-hands) and cut it from the other ~20. The warnings get more weight when each is rare.
3. **Give the naming test (and repair) a card, and tie the three tests to the cards.** Use the chapter's own question: "THE NAMING TEST: When you're about to raise something and want to know whether they can hear it. Ask yourself: five minutes in, are we still talking about what they did?" Make it 9 cards, or fold THE GATE into the floor section where it already sits and use the slot. Add "freedom / repetition / response" under THE DIAL on the kit. The limits chapter already names this as the book's main confident claim, so the card system should match it.
4. **Put one opposite-outcome case in each discriminator chapter, and de-formulaise the scene endings.** Add a 60 to 100 word counter-scene to conflict-or-control (a loud fight that passes: "Nobody's freedom shrank, and the towel is still on the floor" is the book's own line; give it a person), to the-naming-test (a pass: the 7pm/10pm picture grown into a scene), and a control version to the-boring-explanations (the boring fix that does not fix: "The stress ends and the behaviour stays"). Pay for it by trimming the 24 over-length scenes to the 220-word brief and by ending at most one scene in four with a body beat or a service referral. Where a referral belongs, put it once in the paragraph after the scene, not in the scene.
5. **Shorten the middle for carryability.** Target the 6 longest (can-you-tell-when-someone-is-lying 2,708, when-youre-the-one-accused 2,674, am-i-the-one-doing-it 2,574, i-dont-remember-it-that-way 2,480, when-you-both-say-victim 2,461, weighing-family 2,309). Candidate cuts: the Pronin/Kugler paragraph in am-i-the-one-doing-it; the extra warn box ("If you were trained to take the blame") merged into the tree; one of the two scenes in when-youre-the-one-accused and i-dont-remember-it-that-way. Move the Bond-and-DePaulo findings in the lying chapter to Sources. Aim at the mean falling from ~1,950 to ~1,750 without losing any tool.

## 6. Honest verdict

The Weighing still does what it was built to do. The core question, "is this a bad week or a bad person?", is stated in the first sentence of the router and carried by the chapter questions and the 60-second weigh. The balance between the two errors is real, backed by scenes and sorts that come out benign about half the time, control about 40%, and unresolved about 12%. The decision content is the book's best work, and the safety layer is complete and never trades itself away for tidiness. What has happened across the passes is accretion rather than loss: the gate, the "if someone hands you this" box and the felt-vulnerability closers are each right once and are now so frequent that they risk being skimmed, and the spine (the dial, its three tests, the naming test) is routed to less than the book's structure deserves. The purpose is intact but under-signposted: it is a strong book that makes a first-time reader work to find its centre, and that is fixable with edits, not rewrites.

| Dimension | Score | Why |
|---|---|---|
| Purpose clarity | 8 | Excellent front door and Movement I and VI openers; loses a point for a router that skips the dial and for a Movement IV opener that is only a gate. |
| Decision usefulness | 8.5 | assessment-is-not-decision, the dial, the boring-fix table and the 60-second weigh are first-rate; loses for no card on the naming test or repair and for some low-lever chapters. |
| Balance (not anxious / not dismissive) | 8.5 | 48 / 39 / 12 across scenes, built-in counterweights; loses for one-sided key chapters and formulaic control endings. |
| Safety | 9 | Three safety chapters, a seven-line gate, danger conditions in the front matter, bridges to help, no humour near safety; loses one point for frequency that now risks being skimmed. |
| Voice | 8 | Warm, blunt and dry throughout, with real jokes that teach; loses for scene-ending tics, mild therapy-speak creep and length. |

### What I would not change

- The first screen of 00-start and chapter 1's smoke-alarm opening ("telling the toast from the fire").
- The three floor rules, the seven gate lines and the wording of the danger conditions.
- The dial, its seven notches, and the freedom test as the hinge ("did my life get smaller, or just my evening?").
- assessment-is-not-decision in full, including "'I'm done' needs no proof. 'He's an abuser' needs some."
- The `short` lines and H2 question headings in the reader's own words.
- The mirror interview and the "trained to take the blame" tell ("that speed is the tell").
- The limits chapter, including "What would change this book's mind". It is the book's best act of self-discipline.
- No humour near safety content.
