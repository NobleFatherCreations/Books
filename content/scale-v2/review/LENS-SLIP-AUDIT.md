# Lens slip audit (part 2, 2026-11-30)

Question asked: where does the book itself already print BOTH a line someone says (a quotation) AND, in the same block or the next sentence or two, its own plain translation of what that line does or means? Only those pairs may become lens slips, and a slip must be built by wrapping the two existing strings, with no new prose.

## Result

* **5 clean pairs** were found, each in a different chapter, and **all 5 are built**. A 6th clean pair exists but sits in a chapter that already has a slip (one dealt moment per chapter), so it is not used. The brief said to build fewer than four only if fewer than four existed: there are five.
* 140 quoted lines in the book's quiz lists were scanned (the places the book pairs a line with its own answer). 88 have an answer that is only a category label (“Rule.”, “Honest.”, “Camera fact.”): not translations. 52 have a full-sentence answer: each is judged below.
* Prose and table pairs (a quotation and its gloss inside one paragraph or one table) were also scanned; none can be wrapped without splitting a paragraph or a table, which would edit book blocks. They are listed at the end.
* No pair was found, or used, in a content-note chapter (this-book-in-the-wrong-hands, before-you-test-is-testing-safe, when-weighing-stops), on a survivor scene, or in a scene (the book's made-up stories).

## How a slip is built (no new prose)

`design/scale-v7/slips.json` lists, for each slip, the chapter and the two strings exactly as printed. The builder (`apply_slips` in `scripts/seo/build_scale_v2.py`) finds the quiz item `<li><details><summary>said</summary><p>says</p></details></li>` whose two texts equal those strings, and wraps the same two markup fragments (links inside them are kept) in the slip component. If the pair is not found exactly once, the build fails. `check-core.mjs` (guard `ledger`) additionally checks that every string in `slips.json` is a block of the live default build's text word for word, so a slip can never print a sentence the book did not already have. The only new words are five interface strings in `STRINGS` (Lens, The line as said, The plain version, Part of each, Show both).

## Clean pairs

| # | Chapter | Source | The line said | The book's own translation | Verdict |
|---|---|---|---|---|---|
| 1 | power-changes-the-meaning | 04-iv-b.md:218 | Your manager: “Totally up to you whether you come to the Saturday training.” | A request on paper, an instruction in practice, if skipping it would show on your review. | clean pair, built |
| 2 | a-boundary-or-a-rule | 01-i-b.md:377 | “My boundary is that you don’t talk to your ex.” | A rule in a boundary’s clothes. The honest version is a feeling and a request: “It bothers me how much you two talk. Can we talk about it?” If nothing changes, the boundary is about you: “I can’t stay in a relationship where that’s happening.” Then the choice to stay is yours, and so is the choice to leave. | clean pair, built |
| 3 | repair-and-apologys-counterfeit | 04-iv-a.md:372 | “I’m sorry you took it that way.” | The accusation. It apologises for your perception. | clean pair, built |
| 4 | the-vocabulary-as-a-weapon | 05-v.md:229 | “I need to protect my peace.” | “I don’t want to talk about money tonight. Can we do Saturday morning?” | clean pair, built |
| 5 | difference-is-not-malice | 04-iv-b.md:339 | “In my family, partners don’t see friends without asking first.” | A rule about your life. Difference describes their own behaviour. A rule governs yours. A boundary or a rule sorts it. | clean pair, built |
| (6) | power-changes-the-meaning | 04-iv-b.md:222 | You, texting your intern at 10pm: "only if you're free!" | A request from you, an instruction to them. Run the map on yourself. | clean pair, not used: same chapter as slip 1 |

Why these are clean: each line is a thing people really say that reads as reasonable or polite on its face; the book's answer is a plain statement of what it does (an instruction, a rule, an accusation, a request, a plain version); both already sit together in one list item; none is in a content-note chapter or a scene; none carries a safety exception inside the translation; the lens frames it as reading a line, never as catching someone out.

## Every other candidate with a full-sentence answer

Verdicts: **not clean** (no single plain translation: the answer is a category, a question, a conditional, or the line is the reader's own thought) or **unsuitable** (content note, survivor or lived-trauma material, or coercive-control territory).

| Source | Chapter | Line | Book's answer (first 120 characters) | Verdict | Why |
|---|---|---|---|---|---|
| 01-i-a.md:436 | most-people-most-days | A friend replies "k." | Wide room, unless this friend has a history of punishing you with silence. Mostly "k." is someone typing with one thumb. | not clean | the answer is a likelihood (“Wide room…”), not a translation of what “k.” does |
| 01-i-b.md:112 | the-gradient | Someone has hurt you, and the only words in your head are "abuse" and "fine". What do you ask yourself? | Did my life get smaller, or just my evening? Then find the notch. | not clean | a question and the book's own question; no line someone said |
| 01-i-b.md:162 | red-flag-flaw-or-dealbreaker | Calls every single ex "crazy." | Red flag, light, unless one ex really was dangerous. Not proof, but in every story they're the reasonable one. Notice ho | not clean | describes a habit; the answer is a verdict (“Red flag, light”) |
| 01-i-b.md:321 | conflict-or-control | A friend says, "But you two never even fight." What do you ask yourself? | Who in this house is afraid of whose reaction? | not clean | the answer is the reader's next question, not a translation |
| 01-i-b.md:379 | a-boundary-or-a-rule | "Give me your passcode if you've got nothing to hide." | Rule, and it has a Decoder name: monitoring. | not clean | a blunt demand, not a polite line; the answer is a label (“Rule”) plus a link |
| 01-i-b.md:383 | a-boundary-or-a-rule | "If you go to that party, we're done." | Usually a rule with a threat attached, and the Decoder files the habit under ultimatums. The exception is a line about w | not clean | an ultimatum, not polite; the answer is conditional (“Usually…”, with an exception) |
| 02-ii-a.md:185 | the-gut-sensor-or-smoke-alarm | "I just know he's cheating." | Smoke alarm, unless you can list what changed. New gym hours, or a name that came up a lot and then stopped, can be came | not clean | the reader's own thought, not something someone said to them; the answer sorts it |
| 02-ii-a.md:187 | the-gut-sensor-or-smoke-alarm | "The group felt weirdly perfect." | Not yet a camera fact. Ask what made it perfect. Everyone agreeing with the leader, or three people asking for your numb | not clean | the reader's own thought; the answer is a sorting verdict |
| 02-ii-a.md:230 | the-gut-sensor-or-smoke-alarm | You've just met someone and "something's off." What do you ask yourself? | Can I name what set it off, in things a camera would have caught? | not clean | a question and the book's question |
| 02-ii-a.md:337 | gut-feeling-or-anxiety | You've texted "you ok?", got an answer, and now you're rereading the answer. What do you ask yourself? | When I got an answer, did the feeling settle, or ask for another one? | not clean | a question and the book's question |
| 02-ii-a.md:339 | gut-feeling-or-anxiety | "She said she was at her sister's, but her sister posted from Spain that night." | Intuition, with a fact attached. Specific, outward, nameable. | not clean | a reported fact; the answer is a label (“Intuition, with a fact attached”) |
| 02-ii-a.md:499 | when-people-say-youre-overreacting | When is "you're overreacting" a tactic? | When it comes from the person who did it, every time, and the conversation never gets back to what happened. | not clean | a question and the book's answer, no said line |
| 02-ii-b.md:110 | grief-in-the-costume-of-analysis | Why doesn't "just stop analysing" work? | The analysis is holding something up. Put something else under the loss first. | unsuitable | grief chapter; a question, not a said line |
| 03-iii-a.md:83 | what-is-evidence | A text from him that says "I never said I'd pay you back." | A record, because it exists outside your head. (Whether it's the whole conversation is another question, covered in Scre | not clean | evidence sorting: the answer is a category (“A record”) |
| 03-iii-a.md:86 | what-is-evidence | "My sister saw him grab my arm at the party." | A second observation, which works almost like a record. Her memory rebuilds too, but two memories that agree are much ha | not clean | evidence sorting: the answer is a category |
| 03-iii-a.md:87 | what-is-evidence | "She's been distant for a month." | An inference dressed up as an observation. What did she actually do? Cancel three plans? Stop asking about your day? Tho | not clean | the reader's own inference; the answer is a category (“An inference dressed up as an observation”) with follow-up questions |
| 03-iii-a.md:218 | one-thing-is-not-a-pattern | You're about to tell someone they "always" do it. What do you ask yourself? | Have I actually counted this, or have I just felt it a lot? Then fill in the first blank with a number. | not clean | a question and the book's question |
| 03-iii-a.md:349 | the-file-that-builds-itself | She was distant on Wednesday, and you filed it as "punishing me" before you asked. | Rung three, an inference, filed as a fact. What did she actually do? | not clean | a filing habit, not a said line |
| 03-iii-b.md:129 | the-boring-explanations | She checks your location every evening "in case something's happened." | No boring explanation holds up here. Worry doesn't need daily location tracking. Weigh it as monitoring. | not clean | the quoted words are a fragment inside a description of partner monitoring; the answer is a sorting verdict |
| 03-iii-b.md:132 | the-boring-explanations | He apologised with "I'm sorry you took it that way." | It's either clumsy care or a non-apology. Tell him it didn't land, and notice what the second attempt looks like. | not clean | the book gives two readings (“clumsy care or a non-apology”), so there is no single translation. The same words in the repair chapter do have one (04-iv-a.md:372, used) |
| 03-iii-b.md:569 | reading-a-text-message | "Fine." after you cancelled your plans. | Could be any of the three readings. Is "Fine." their usual style? Did they say anything else? How are they next time you | not clean | the book says it “could be any of the three readings”: by design there is no single translation |
| 03-iii-c.md:116 | i-dont-remember-it-that-way | "We remember it differently. I'm honestly not sure who's right." | Honest, and rarer than it should be. | not clean | an honest line; nothing hidden to translate |
| 03-iii-c.md:118 | i-dont-remember-it-that-way | "Why do you have screenshots of our arguments? Normal people don't do that." | The record under attack, if it comes with a refusal to look at what's in them. Notice the subject has moved from what wa | unsuitable | gaslighting chapter: a line aimed at someone's records of their own abuse; too close to lived experience for a reveal mechanic |
| 03-iii-c.md:377 | secondhand-accounts | "I'm only telling you because I care. Don't ask her about it, she'll only lie." | Shaped, and asked not to ask her, which is the strongest sign. The exception is a story about someone being hurt, where  | not clean | the translation carries a safety exception (“secrecy may be about safety”); a reveal would turn a safety note into a surprise |
| 04-iv-a.md:304 | the-naming-test | "Can we talk about this tomorrow? I'm wiped." | It stayed, if tomorrow arrives. If it never does, the timing became the subject. | not clean | the answer is conditional (“if tomorrow arrives”) |
| 04-iv-b.md:219 | power-changes-the-meaning | Your landlord, asking a third time whether you'd "consider" the higher rent early. | Persistence from someone who controls your home. The third ask is pressure. | not clean | the quoted word is a single word inside a description |
| 04-iv-b.md:614 | when-you-both-say-victim | You're both saying "you're the abuser", and you want a fair way to tell. What do you ask yourself? | Which of us listens for the other's key? Then answer the other three questions about both of you. | not clean | a question and the book's question |
| 04-iv-b.md:615 | when-you-both-say-victim | "I'm scared of you," he says, and checks her phone every night. | Claimed fear with no adaptation. The phone-checking is the finding. | unsuitable | a claimed-fear scenario beside nightly phone checking: too close to coercive control in a real relationship |
| 04-iv-c.md:118 | weighing-someone-new | They take your "weekends only" well, and keep taking it well. | The brake works, so far. That's most of what month one can tell you. | not clean | the answer is an assessment of a brake working, not a translation |
| 04-iv-c.md:226 | weighing-family | A relative calls to say your mother is "devastated" and you should apologise. | Possibly proxy recruitment, if your mother sent it. The message has a sender, so any answer goes to the sender. | not clean | the answer is conditional (“Possibly proxy recruitment, if your mother sent it”) |
| 04-iv-c.md:367 | weighing-a-boss | Your manager asks if you can "just cover" another weekend, and you can't tell whether it's a question. What do | What did my last no to this person cost me? | not clean | a question and the book's question |
| 05-v.md:127 | am-i-the-one-doing-it | "I'd never manipulate anyone. I'm far too honest." | That's intention, the director's commentary. Check the footage instead. | not clean | the reader's own defence, not a line said to them; framing risk (catching oneself out) |
| 05-v.md:130 | am-i-the-one-doing-it | "I'm the problem. I always have been. Everything is my fault." | Too fast and too total. Ask yourself for evidence the way you'd ask anyone. | not clean | self-talk; the answer is advice |
| 05-v.md:131 | am-i-the-one-doing-it | "Everyone I've ever lived with has turned out to be impossible." | You were in every room, which is a reason to look and no verdict. Run the audience test on yourself. | not clean | self-talk; the answer is advice |
| 05-v.md:226 | the-vocabulary-as-a-weapon | You're about to text your ex the word "narcissist". | If I couldn't use the word, what would I say they actually did? Put that in plain words, and ask whether it needs sendin | not clean | a question and the book's question |
| 05-v.md:227 | the-vocabulary-as-a-weapon | "He's a narcissist." | "At my birthday he talked about his promotion for forty minutes and didn't ask anyone a single question." Rude, possibly | not clean | a clinical label, not a polite line; the translation is a long rewrite with a judgement attached |
| 05-v.md:228 | the-vocabulary-as-a-weapon | "She's love bombing me." | "We met eleven days ago, she's already booked us a holiday for June, and she went cold when I said I wasn't sure." | not clean | a label rather than a polite line; the translation is the reader's own observation, not the book's gloss |
| 05-v.md:230 | the-vocabulary-as-a-weapon | "My mother is emotionally abusive." | "She calls me selfish every time I can't visit, and last month she told my aunt I'd abandoned her." Possibly true, and n | unsuitable | too close to real family trauma; the answer also questions the claim |
| 05-v.md:375 | who-benefits-from-your-verdict | A colleague who has met neither of you asks, "What happened when you said no to him?" | No stake, and the right question. Keep this one. | not clean | a good question to ask, not a line to translate |
| 06-vi-a.md:134 | assessment-is-not-decision | You've lain awake all week over whether you're "allowed" to leave. What do you ask yourself? | Am I waiting for proof, or for permission? Then write the two sentences where only you can reach them. | not clean | a question and the book's question |
| 06-vi-a.md:362 | scoring-your-own-past-calls | "She's lying about the overtime. 95%. Nothing would change my mind." | The third line gives it away. That's a position wearing a percentage. | not clean | the answer is a critique of a number |
| 06-vi-a.md:364 | scoring-your-own-past-calls | You hear yourself say "I knew it." What do you ask? | Did I write the call down before I knew how it ended? | not clean | a question and the book's question |
| 06-vi-b.md:102 | weighing-an-expert | "My therapist says you're the one with the anger problem." | Did it reach you directly? It's your partner's summary of a room you weren't in. | unsuitable | a partner's summary of a counselling room: coercive-control territory |
| 06-vi-b.md:254 | helping-someone-else-weigh | "I always knew there was something off about him." | Swinging it, backwards in time. A verdict nobody asked for, about the past. | not clean | the answer is a label (“Swinging it, backwards in time”) |
| 06-vi-b.md:397 | weighing-after-youve-left | "A friend didn't reply for two days." | Resemblance, until it's a pattern. One thing is not a pattern has the four blanks. | not clean | post-leaving context; the answer is “Resemblance, until it's a pattern” |
| 06-vi-b.md:401 | weighing-after-youve-left | "My new manager asked where I was at ten this morning." | Maybe the wide room: managers often ask that. Notice whether she asks everyone, and whether it keeps happening. | not clean | post-leaving context; the answer is “Maybe…”, conditional |
| 06-vi-b.md:778 | trust-as-a-skill-you-rebuild | "If you really loved me, you'd trust me with your passwords." | Someone demanding you skip steps. That's information about them. | not clean | a pressure line, not a polite one; the answer judges a step in the trust ladder, not a translation |

## Label-only answers (88 items, not translations)

The book's answer to each is a category, e.g. “Rule.”, “Boundary.”, “Honest.”, “Camera fact.”, “Hindsight bias.”. A label is not a translation of what a line means, so none qualifies. The first ten, for the record:

| Source | Line | Answer |
|---|---|---|
| 01-i-a.md:437 | A partner who has already pulled you away from your sister now says your best friend is "a bad influ | Local room. A history of isolation raises the odds on the ne |
| 01-i-b.md:46 | She called you "getting chunky" at dinner and said it was a joke. | Unkind. If "it was a joke" is the answer every single time y |
| 01-i-b.md:163 | Says "I love you" in week two and is talking about moving in by month two. | Red flag. Pace is information. The real test is what happens |
| 01-i-b.md:167 | Picks up your phone on date three "as a joke" and scrolls. | Red flag. That's monitoring in its baby teeth. |
| 01-i-b.md:171 | Makes "jokes" about your weight or your job, then says you're too sensitive. | Red flag. That's negging with minimization as a chaser. One  |
| 01-i-b.md:376 | "You're not going out with your friends this weekend." | Rule. Rewrite as a request: "I'd love us to have Saturday to |
| 01-i-b.md:378 | "If you shout at me, I'll leave the room." | Boundary. You're describing what you'll do. They still get t |
| 01-i-b.md:380 | "Don't wear that, it's embarrassing." | Rule. Their body, their clothes. |
| 01-i-b.md:381 | "I need you to text me when you get there." | Depends. Two people who both do it for reassurance, and can  |
| 01-i-b.md:382 | "I won't stay at your mother's if she keeps commenting on my parenting." | Boundary. You're saying where you'll be. |

## Pairs inside prose paragraphs and tables (cannot be wrapped without editing a block)

| Source | The pair | Verdict | Why |
|---|---|---|---|
| 04-iv-b.md:125-136 | *“No pressure, but it would really help me out if you could do Saturday.”* then the table “The swap” (A request / An instruction, with a smile on it / An instruction you can't prove was one / Whatever he wants to call it) | not clean | the translation depends on who says it: the book's point is “four different sentences”, so one slip would misreport it; the line and the table are separate blocks |
| 04-iv-c.md:342 | **The power map.** “No pressure, but could you do Saturday?” from a peer is a question. From the person who writes your schedule and your reference, it's an instruction with the name taken off. | not clean | two halves of one sentence in one paragraph, and speaker-dependent; wrapping needs a paragraph split |
| 01-i-b.md:357 | “I have a boundary that you don't follow women on Instagram” is a rule with a new name. | not clean | inline in a paragraph; wrapping needs a paragraph split (the same pair exists as a quiz item at 01-i-b.md:377, used) |
| 03-iii-b.md:89 | When “I'm just useless at that” means the job always lands on you, it's weaponized incompetence. | not clean | mid-sentence |
| 01-i-b.md:388 | **Control can say “I.”** “I'll leave if you see your friends” has “I” as its subject and still governs their friendships | not clean | a teaching sentence about grammar, not a said-and-meant pair; inline |
| 04-iv-a.md:246 | “I did it at Nell's too, didn't I. I'll knock it off.” That's a pass, from someone who hates being wrong. | not clean | inside a made-up story (a scene); the line is honest, not a polite cover |
| 04-iv-a.md:341 | If the apology is later produced as a receipt (“I said sorry, what more do you want?”), it was a transaction. | not clean | inline, mid-sentence |
| 06-vi-b.md:289 | she's been “paranoid lately,” could you help her see sense? That's a request to carry their verdict to her, dressed as concern. | unsuitable | a husband isolating his wife: coercive control; the quoted words are a fragment |
| 06-vi-b.md:411 | Leon had said, “You should wear green more. It really suits you.” Her stomach dropped. | unsuitable | a survivor scene |
| 01-i-a.md:159-169 | table “What they say \| What answers it” (ten lines used to shut a person down) | unsuitable | this-book-in-the-wrong-hands is a content-note chapter; the lines are abusive deflections; no effects there |
| 03-iii-c.md:41-44 | table of gaslighting vs honest disagreement | unsuitable | gaslighting; lived-experience material |
| 01-i-a.md:52-53 | table “The split screen” (Maya and Sam) | not clean | a scene; the right-hand column is the weigher's questions, not a translation |
| 04-iv-c.md:579 | table “Come when you can” \| “We've been waiting for you” | not clean | two contrasted lines; no translation |
| 02-ii-a.md:536-612 | field-guide cards “What it does: …” for the biases | not clean | there is no quoted line said by someone |

## Notes and limits

* A built slip replaces that one quiz item's own show-and-hide (the `<details>` disclosure) with the lens, because the book's own instruction above each list is “Cover the answers” and the lens is a covering that can be drawn back. Every other item in those lists keeps its disclosure. Without script, in print, in discreet mode and in forced colours the item shows both sentences stacked: nothing hides the translation.
* The slips sit at positions 1, 2, 1, 4 and 5 of lists of 5, 8, 7, 5 and 5 items, so none is hidden behind the “Show more” batching (lists of five or fewer are not batched; the 8-item and 7-item lists show the first four).
* Counts come from `content/scale-v2/0*.md` as of 2026-11-30.

