# The Repair: expansion outline (Phase 2.5, 2026-12-14). For the owner's approval

Decisions followed (`docs/REMAKES-DECISION-LOG.md`): RP1 the remake, RP2 the reader, RP3 the voice, RP4 relief is the enemy (chapters 2, 5 and 47 not softened; nothing asks the harmed person for anything), RP5 the safety floor, RP6 not a manual, RP7 US first plus one Outside the US page, RP8 full coverage with every live address kept; shared S1-S9. Topics and gaps: `COVERAGE-MAP.md`. The v4 card, limits and help views, which the migration script did not carry, are in `V4-APPENDICES.md`.

Reader (RP2): someone who has controlled, manipulated, coerced or hurt a partner, ex, child, parent or coworker, or has been told they did, in the US. Any gender, partnered with any gender. They may have typed "am I abusive" at 1am after a fight, been called a narcissist, been served with an order, been sent by a court, or been handed this book by the person they hurt. Most want one of two things from it: to hear they're a monster, so the matter is closed, or to hear they're fine, so it's closed the other way. The book gives neither. Second reader: the person who was hurt, who may open it to see what the first reader is being told.

Voice (RP3): the one who won't let you off the hook, and won't give up on you either.

From 48 chapters in 7 parts to **91 chapters in 11 parts plus Start and Back** (43 new, 48 kept). **Every live address is kept** (proof below). Parts move: the old order (frame, record, causes, the people, stopping, amends, the rest of your life) keeps its spine and gains four blocks it lacked: Start (stop now, safety, routing), Part II (control by form), Part VI (separation and the law) and Part VII (the children); Part IX (help that works) grows out of finding-real-help. The record still comes before the causes, and stopping still comes before amends.

**Address proof (run 14 Dec, `python3 content/repair-v2/check-addresses.py`):** plan.json has 91 chapters and 91 source blocks in the same order; all 48 slugs in `old_routes.json` `chapters` are in plan.json (0 missing); the three v4 hash routes now point at chapters that exist (`#/card` → where-are-you-right-now, `#/limits` → what-this-book-might-have-wrong, `#/help` → if-you-are-dangerous); all 48 kept chapters are byte-identical to the Phase 1 migration kept in `v4-source/`, which matched the live text word for word (Phase 1 check). The preview build (`library/_undeployed/repair-v5`) renders 91 pages plus index, contents, search and all, with a 93-URL sitemap.

---

## A. The psychology the writing is built on

The At Will and Silence base (stress and chunking, worked examples, retrieval, implementation intentions, peak-end) still applies. This book adds the principles below, each turned into a writing rule. Every citation is to be checked on the primary source in the writing pass and credited in Sources and in terms-and-who-coined-them (verify each unless marked verified).

| Principle (who showed it) | Job for this reader | Writing rule |
|---|---|---|
| **Guilt, not shame** (Tangney; Tangney and Dearing 2002, verify) | Shame ("I am bad") drives hiding, defensiveness and, at its worst, self-harm or more aggression; guilt ("I did something bad") drives repair. | Name the act, never the person. No identity labels for the reader ("abuser", "batterer", "monster", "narcissist") except when quoting what someone called them or naming a program. Sentences take the form "you did X; X did Y to them". When shame spikes (arrest, separation, being served), point to when-the-shame-gets-dangerous. |
| **Motivational interviewing** (Miller and Rollnick, verify edition): people believe their own arguments more than anyone else's | A reader told what he is pushes back; a reader who says it himself keeps it. | "Your words, not mine": the book quotes the reader's likely sentences back ("I never hit her", "you push my buttons") and asks what each one does, instead of declaring a verdict. Questions over statements in the record and causes parts. No arguing; no lecturing paragraphs. |
| **Invitations to responsibility** (Alan Jenkins 1990, verified) | Men who have been violent take responsibility more readily when invited to act on their own values than when confronted. | Mirror chapters open with what the reader says he values (his kids, not being his father, fairness), then ask whether the conduct fits it. Never as flattery: the value is the reader's, the gap is his to close. |
| **Block both exits** (the book's own spine, RP4) | "I'm a monster" and "I'm fine" both end the work and feel like relief. | Every chapter that lands a hard truth closes both doors in the same section: not a verdict on who you are, and not a reason it didn't count. Test: a reader can't quote any paragraph as "the book says I'm hopeless" or "the book says it's understandable". |
| **No praise for insight; credit for behavior only** (moral licensing: Merritt, Effron and Monin 2010, verify) | Feeling good about having understood licenses the old behavior. Reading the book is not change. | Never "brave", "courageous", "well done", "proud of you", "the fact that you're reading this shows…" (a failing flag in book.json). Credit only behavior sustained over time and seen by others ("three months without checking their phone"). you-looked-it-up keeps its line: it counts for less than you want. |
| **"What the person you hurt would see" check** | Change judged from inside is mostly feeling. | Every chapter about change (Part VIII, X, XI) includes the outside view: what would the person you hurt, or anyone in the room, actually see differ, over weeks? If nothing visible, it isn't change yet. |
| **No asking the harmed person for anything** (RP4) | Asking them for forgiveness, feedback, help with the work or reassurance makes them do labor for you again. | No `try` involves the person harmed. No script is addressed to them except the letter you don't send. Any contact is discussed only as what it costs them (what-contact-costs-them) and only where no order forbids it. Flag in book.json. |
| **Not a manual** (RP6) | A book about control is also a list of techniques. | Describe each form of control by its effect and how it feels to do it, never by steps, tools, apps or settings that would let someone do it better. Undoing is allowed in detail (removing access, handing back accounts). Flag in book.json. |
| **Psychological reactance** (Brehm 1966, verify) | Orders get resisted, especially by a reader who controls. | Options with costs, in the second person; the book says what happens, not "you must", except on the safety floor (leave now; obey the order; 911). |
| **Relapse prevention** (Marlatt and Gordon 1985, verify) and **if-then plans** (Gollwitzer 1999, verify) | Slips are expected; the response to the slip decides what comes next. | Part VIII names the abstinence violation effect once (when-you-slip) and credits it; warning-signs-before-a-slip and what-to-do-with-the-urge give if-then lines to be said word for word. |
| **Stages of change** (Prochaska and DiClemente, verify) | Readers arrive at different points; most are not yet ready to act. | where-are-you-right-now lets them enter at their stage; what-change-actually-takes says the timescale is months and years. |
| **Safe messaging** (988 and the Suicide Prevention Resource Center guidance, verify) | Shame after exposure is a known suicide risk point. | No method detail; hope plus a route to help; 988 in the exact wording; firearms out of the house through someone who is not the person harmed. |

Humour: none near harm. The book's dryness stays (it is the voice), but no joke lands on the person harmed, on violence, sex, children or suicide, and none in heavy chapters. Zero in a chapter is the default.

**Example-story label (owner picks at content freeze):**
1. **"Made up. Check it against your own record."** (recommended)
2. "Not a real person. Possibly a familiar one."
3. "Invented. Read it as someone else's file, then as yours."
4. "A made-up case. The excuses are the usual ones."

Why the first: this book's spine is "a record, not an identity", and the scene label is the one sentence the reader sees before every scene. Option 1 says the scene is invented (honest), then hands the reader a task instead of a verdict (MI: his words, his record), and it blocks the commonest exit a scene invites ("that's not me, I never did that"), because the comparison is with what he actually did, not with the character. It is gender-free and works for scenes about partners, children, parents and coworkers. Option 2 borrows Silence's shape but "familiar" lets the reader stay a spectator; option 3 is longer and two steps; option 4 is good for Part III but wrong for Parts VI-VII, where the scenes are about consequences, not excuses.

## B. Chapter shape

Each chapter: header (title, question, seo, short) · `::: summary` two-minute version (the answer first; on a heavy page, the safety line first) · question headings in the reader's words · a definition home for the main idea where the chapter owns one (40-60 words, quotable) · a scene under the chosen label where it fits · what it looks like / what it does to them / what to do instead · the reader's own sentences quoted back (MI) · `::: sort` recall · one bridge at most, where it truly fits · `::: try` (3 minutes or less, done alone, never involving the person harmed) · a handoff line to the next chapter · `## Sources` (2 or more, primary where possible).

Repair-specific rules (detail in `WRITING-BRIEF.md`):
- **Shapes vary** (scenario, question, myth, tool) and no two chapters in a row open the same way; set below and checked by script.
- **Gender:** instructions say "your partner", "they" and "the person you hurt". Scenes vary the reader's and the partner's genders; about half have a male reader and a female partner (the commonest case in the US data, verify the figure before quoting it), the rest vary. The reader's own quoted sentences keep their pronouns.
- **The honest check:** every chapter that can be read as a defense ("why they stayed", "if you were hurt too", "when your partner is also hurting you") ends its explanation with what is still yours to change.
- **Do not soften** this-book-will-not-call-you-a-monster, who-this-is-not-for and the-people-who-use-this-book-as-a-shield (RP4): edits there are limited to US spelling, gender-free instructions, chapter-number references, links, the summary, sort, try, handoff and Sources.
- **Law:** every legal line names federal law or the state; Part VI and supervised-visitation-and-cps carry "This is general information, not legal advice." once per chapter, in that exact wording. Written exercises carry the legal caution (steelman e) where a case or order may exist.

Decoder links use the Decoder's own pages, and only pages that exist (every slug below was checked against `instruments/playbook/site/` on 14 Dec). Pages starting `route-` are routes: link them in text where they fit (route-coercive-control from coercive-control-from-the-inside, route-walking-on-eggshells from contempt-insults-and-the-silent-treatment, route-the-weaponized-child from using-the-children, route-the-shame-spiral from when-the-shame-gets-dangerous, route-exit-prevention-architecture from when-they-leave, route-strategic-jealousy-induction from jealousy-and-checking), but leave them out of plan.json's `decoder` field (At Will A7). The v4 plan's guessed Decoder lists were replaced by the lists below. Bridges are to pages that exist in `library/` today (checked by script).

---

Key: **NEW** or **kept** · **heavy** (no humour, links to if-you-are-dangerous) · **do not soften** · shape · Q = the question as a reader types it (estimated, S6) · Decoder · Bridge.

## START HERE (start, 7, 6 new) (grade 8)
*Stop now if you need to, get safe, find your situation, and see how this book works.*

**where-are-you-right-now** · NEW · tool — *Where are you right now?* — Q: "I think I'm the problem in my relationship. Where do I start?" — Router, built like Silence's: pick a line and get two or three pages: about to hurt someone now; it's been getting worse; they left or asked for no contact; served with an order or arrested; a court or program sent you; told you're abusive or a narcissist; your partner hurts you too; you slipped; you want to apologize; someone handed you this book; you were hurt too. Ends with "The book on one card" (the v4 card, V4-APPENDICES.md A, carried word for word where it still fits). Decoder: none.

**if-youre-about-to-hurt-someone** · NEW · heavy · question — *If you’re about to hurt someone* — Q: "I'm scared I'm going to hurt my partner right now. What do I do?" — The stop-now page. The next ten minutes: leave the room and the house, nothing sent, no last word, don't drive if you've been drinking; 911 if anyone is in danger; 988 if the danger is to you; The Hotline takes calls from people worried about their own behavior (verified 14 Dec). Afterward: if-you-are-dangerous. No scene, no try beyond the leaving. Decoder: [Rage as regulation](/playbook/rage-as-regulation), [Intimidation](/playbook/intimidation).

**if-you-are-dangerous** · kept · heavy · tool — *If you are dangerous* — Q: "Am I dangerous to my partner?" — The safety page every heavy chapter links to. Keep the markers; add the v4 help page (V4-APPENDICES.md C); add strangulation as a top danger sign, weapons, separation, threats to self (each with its source, verify); the three US lines word for word. Name its place for any legal line. Decoder: [Intimidation](/playbook/intimidation), [Fear installation](/playbook/fear-installation). Bridge: /longafter/if-youre-not-safe-right-now.

**when-the-shame-gets-dangerous** · NEW · heavy · myth — *When the shame gets dangerous* — Q: "I hate myself for what I did. I don't want to be here." — Myth: "If I'm gone they'll be better off." 988 word for word; safe messaging (no method detail, a route to help, hope); guns out of the house while it passes; shame versus guilt in one plain paragraph; never contact the person you hurt to relieve this. Decoder: none.

**if-someone-handed-you-this-book** · NEW · scenario — *If someone handed you this book* — Q: "My partner gave me this book. Does that mean she thinks I'm abusive?" — The second reader (RP2). What it may mean; what not to do with it (report progress to them, quote it at them, ask them to discuss it). Reading is not change. Court programs and counselors who assign it. Decoder: [Weaponized therapy speak](/playbook/weaponized-therapy-speak). Bridge: /scale/this-book-in-the-wrong-hands.

**how-to-use-this-book** · NEW · question — *How to use this book* — Q: "Is this book for me?" — Who it's for (any gender, any partner, also parents, adult children, coworkers), what it's for (behavior, not relief), the two-minute versions, the scene label, every legal line names its place, not legal or medical advice, no tracking, the Leave button. Decoder: none.

**outside-the-us** · NEW · tool — *Outside the US* — Q: "I'm not in America. Where do I get help to stop?" — Lines for people worried about their own behavior in the UK, Canada, Australia and Ireland, and crisis lines (each verified on the official site, matched to The Long After's find-help wording where the same service appears); the legal chapters are US-only; what applies anywhere. Decoder: none. Bridge: /longafter/find-help.


## PART I. BEFORE YOU DECIDE WHAT YOU ARE (i, 8, 2 new)
*Two exits offer themselves early, monster and fine, and both end the work while feeling like doing it. This part closes them and asks the question you arrived with.*

**you-looked-it-up** · kept · scenario — *You looked it up* — Q: "Why am I reading a book about abusive people?" — Keep the opening; cut the chapter-number references; one line on who the book is for; hand off to am-i-abusive. Decoder: none.

**this-book-will-not-call-you-a-monster** · kept · **do not soften** · myth — *This book will not call you a monster* — Q: "Am I a monster?" — **Do not soften (RP4).** Keep the argument and the two exits word for word in substance. Its "why this chapter is second" reasoning becomes "why this comes before everything else" (it is still second in Part I). US spelling; gender-free instructions. Decoder: none.

**am-i-abusive** · NEW · tool — *Am I abusive?* — Q: "Am I abusive? Am I the toxic one in my relationship?" — The definition home for "abuse" as this book uses it. The pattern test from the inside: who is afraid of whom, who adapts to whom, what happens when they raise something, whether it continued after it was named; conflict versus control. No score, no verdict: a record. Block both exits. Decoder: [Behavior control](/playbook/behavior-control), [Minimization](/playbook/minimization). Bridge: /scale/am-i-the-one-doing-it.

**am-i-a-narcissist** · NEW · question — *Am I a narcissist?* — Q: "My partner says I'm a narcissist. Am I?" — The word as an insult versus narcissistic personality disorder as a diagnosis (DSM-5-TR, verify); only a clinician over time diagnoses; "narcissists can't change" as an exit; behavior changes whatever the label. Detail on treatment stays in whether-you-have-a-condition. Decoder: [Accountability evasion via diagnosis trash can diagnosis](/playbook/accountability-evasion-via-diagnosis-trash-can-diagnosis). Bridge: /longafter/is-my-ex-a-narcissist.

**the-two-performances** · kept · scenario — *The two performances* — Q: "Why do my apologies never change anything?" — Keep; cut "chapter" references; vary the scene's genders. Decoder: [Non apology apologies](/playbook/non-apology-apologies).

**the-honesty-floor** · kept · tool — *The honesty floor* — Q: "What do I have to admit before anything changes?" — Keep the three admissions. Decoder: none.

**who-this-is-not-for** · kept · **do not soften** · myth — *Who this is not for* — Q: "Can this book help me prove I'm not the problem?" — **Do not soften (RP4).** Keep all four readers it is not for; update "if someone sent you" to point at if-someone-handed-you-this-book. Decoder: [Weaponized therapy speak](/playbook/weaponized-therapy-speak).

**what-changes-and-what-doesnt** · kept · question — *What changes and what doesn’t* — Q: "If I change, will they come back?" — Keep; hand off to Part II. Decoder: [Future faking](/playbook/future-faking).


## PART II. WHAT CONTROL LOOKS LIKE FROM THE INSIDE (ii, 7, 7 new)
*The forms it takes, one at a time, described the way they feel while you are doing them.*

**coercive-control-from-the-inside** · NEW · tool — *Coercive control, from the inside* — Q: "Am I coercively controlling?" — Definition home (40-60 words): a pattern that restricts another person's freedom, not single acts. Credit Evan Stark (2007) and the Duluth power and control wheel (verify origin and year); which states name it in law, each verified, "as of December 2026", or say "some states" and link the-legal-picture. Decoder: [Behavior control](/playbook/behavior-control), [Isolation](/playbook/isolation), [Time control](/playbook/time-control), [Mobility control](/playbook/mobility-control). Bridge: /scale/conflict-or-control.

**contempt-insults-and-the-silent-treatment** · NEW · scenario — *Contempt, insults and the silent treatment* — Q: "Is the silent treatment abuse? Am I emotionally abusive?" — Contempt, sarcasm, name-calling as jokes, rage, sulking, withdrawal as punishment; what it is like to live beside (walking on eggshells, linked to the Decoder route). Decoder: [Contempt](/playbook/contempt), [Withholding silent treatment](/playbook/withholding-silent-treatment), [Name calling disguised as humor](/playbook/name-calling-disguised-as-humor).

**jealousy-and-checking** · NEW · question — *Jealousy and checking* — Q: "How do I stop being jealous and controlling?" — Accusations, checking, interrogating, "I just need to know"; jealousy as fear plus entitlement; what you do with the feeling versus what you make them do. Decoder: [Monitoring surveillance](/playbook/monitoring-surveillance), [Preemptive accusation complaint weaponization](/playbook/preemptive-accusation-complaint-weaponization).

**phones-tracking-and-accounts** · NEW · tool — *Phones, tracking and accounts* — Q: "Is it illegal to track my partner's phone?" — Demanded location sharing, reading messages, passwords, stalkerware, smart-home control, trackers; threats to share intimate images. Federal law named and verified (18 U.S.C. 2511, 2261A, the TAKE IT DOWN Act 2025, each verify); state law by pointer. A try: list and remove every kind of access you hold. Not a manual (RP6): describe kinds, never steps. Decoder: [Device access demands](/playbook/device-access-demands), [Location tracking](/playbook/location-tracking), [Smart home coercion](/playbook/smart-home-coercion), [Intimate image abuse](/playbook/intimate-image-abuse).

**money-and-control** · NEW · scenario — *Money and control* — Q: "Am I financially controlling?" — Allowances, hidden income, debt in their name, sabotaging their work; giving access back, in writing. Decoder: [Financial control](/playbook/financial-control), [Account control](/playbook/account-control), [Coerced debt](/playbook/coerced-debt).

**sex-pressure-and-consent** · NEW · heavy · myth — *Sex, pressure and consent* — Q: "Is it rape if we're married?" — Myth: "We're married, so it isn't." Pressure until yes, sulking for sex, sex after a fight, reproductive coercion. Partner rape is a crime in every state (verify wording). RAINN for anyone harmed; Stop It Now for anyone worried about their own behavior (verified). Heavy: no humour, no detail. Decoder: [Sexual coercion](/playbook/sexual-coercion), [Reproductive coercion](/playbook/reproductive-coercion).

**threats-intimidation-and-violence** · NEW · heavy · scenario — *Threats, intimidation and violence* — Q: "I hit my partner. What do I do now?" — Blocking doors, punching walls, driving fast, pets and property, weapons, pushing, hitting, strangling (verify the risk research). What to do today; links to if-you-are-dangerous and the-legal-picture. Decoder: [Intimidation](/playbook/intimidation), [Harm to pets or property](/playbook/harm-to-pets-or-property), [Fear installation](/playbook/fear-installation).


## PART III. WHAT YOU ACTUALLY DID (iii, 9, 1 new)
*Evidence before explanation. The part most readers try to skip, and skipping it makes everything after it decorative.*

**the-inventory** · kept · tool — *The inventory* — Q: "How do I face what I actually did?" — Keep the camera-test standard. Add the legal caution (steelman e): with a pending case or an order, talk to your lawyer before you write the list down. Decoder: none.

**the-ones-you-knew-about-at-the-time** · kept · scenario — *The ones you knew about at the time* — Q: "Why did I do it if I knew it was wrong?" — Keep the permission sentence; fix the place-less legal line. Decoder: none.

**the-ones-you-didnt** · kept · question — *The ones you didn’t* — Q: "What did I do that I didn't notice?" — Keep. Decoder: none.

**the-pattern-youd-name-instantly-in-someone-else** · kept · scenario — *The pattern you’d name instantly in someone else* — Q: "Would I call this abuse if a friend did it?" — Keep the third-party rewrite; the "man described to you" becomes "someone described to you". Decoder: none.

**your-own-file** · kept · tool — *Your own file* — Q: "How do I know if it's a pattern?" — Keep frequency, duration, escalation, response to feedback. Same legal caution as the-inventory. Decoder: none.

**who-has-stopped-raising-things-with-you** · kept · question — *Who has stopped raising things with you* — Q: "Why doesn't my partner talk to me anymore?" — Keep. Decoder: none.

**what-your-apologies-have-actually-been-for** · kept · scenario — *What your apologies have actually been for* — Q: "Why do I keep apologizing and doing it again?" — Keep. Decoder: [Non apology apologies](/playbook/non-apology-apologies), [Apologies without repair](/playbook/apologies-without-repair).

**the-sentences-you-use** · NEW · myth — *The sentences you use* — Q: "Am I making excuses?" — Myth: "I'm just explaining." The reader's own lines: "I never hit her", "you push my buttons", "we both did it", "I was drunk", "it was only once", "you're crazy", "I'm the victim here". What each does. Motivational interviewing (Miller and Rollnick, verify): your words, not mine. Name DARVO once (Freyd 1997, verify). Decoder: [Minimization](/playbook/minimization), [Blame shifting](/playbook/blame-shifting), [Darvo](/playbook/darvo), [Whataboutism](/playbook/whataboutism), [Gaslighting](/playbook/gaslighting). Bridge: /scale/intent-impact-and-the-mind-reading-trap.

**the-cost-you-can-name-and-the-cost-you-cant** · kept · question — *The cost you can name, and the cost you can’t* — Q: "What has this cost them?" — Keep; its warn box gets the exact lines. Decoder: none.


## PART IV. WHY: CAUSES, NOT EXCUSES (iv, 11, 3 new)
*A cause tells you what to change. An excuse tells you not to. Same sentence, different job.*

**the-difference-and-why-its-practical** · kept · myth — *The difference, and why it’s practical* — Q: "Is my childhood an excuse?" — Keep; the "court-mandated material" claim gets a source or is said as the book's view. Decoder: none.

**what-you-were-taught** · kept · scenario — *What you were taught* — Q: "Am I abusive because of how I was raised?" — Keep; history as context, never excuse. Decoder: none.

**if-you-were-hurt-too** · NEW · question — *If you were hurt too* — Q: "I was abused as a child, and now I'm the one doing it. What does that mean?" — Real, needs its own help, does not discharge the record. Adverse childhood experiences named carefully (verify); trauma treatment as a parallel task; The Silence for men abused by a partner. Decoder: none. Bridge: /silence/if-you-have-done-both.

**fear** · kept · scenario — *Fear* — Q: "Is my controlling behavior coming from fear?" — Keep. Decoder: none.

**what-you-were-getting** · kept · question — *What you were getting* — Q: "What did I get out of it?" — Keep. Decoder: none.

**what-you-believe-youre-owed** · NEW · tool — *What you believe you’re owed* — Q: "Why do I want to control my partner?" — Entitlement and beliefs: obedience, sex, the last word, being first, gratitude. Lundy Bancroft's argument (2002, verify) credited and stated for any gender. A try: write the "I'm owed" sentences. Decoder: [Behavior control](/playbook/behavior-control), [Moving goalposts](/playbook/moving-goalposts). Bridge: /scale/power-changes-the-meaning.

**power-you-didnt-notice-holding** · kept · scenario — *Power you didn’t notice holding* — Q: "What power did I have in the relationship?" — Keep. Decoder: [Financial control](/playbook/financial-control).

**the-story-you-told-yourself-while-doing-it** · kept · tool — *The story you told yourself while doing it* — Q: "What was I telling myself?" — Keep. Decoder: [Revisionist history](/playbook/revisionist-history).

**its-not-an-anger-problem** · NEW · myth — *It’s not an anger problem* — Q: "Will anger management fix this?" — Myth: "I just have a temper." Selective targets; control rather than lost control; why anger management is not a batterer intervention program (some states' standards say so, verify which). Decoder: [Rage as regulation](/playbook/rage-as-regulation).

**substance-exhaustion-and-the-thing-you-were-avoiding** · kept · scenario — *Substance, exhaustion, and the thing you were avoiding* — Q: "Is it the drinking?" — Keep; its warn box gets the exact lines. Decoder: none.

**whether-you-have-a-condition** · kept · question — *Whether you have a condition* — Q: "Do I have a personality disorder?" — Keep; bring the grade from 10.6 to 9; add personality-disorder treatment stated carefully (verify). Decoder: [Accountability evasion via diagnosis trash can diagnosis](/playbook/accountability-evasion-via-diagnosis-trash-can-diagnosis).


## PART V. THE PEOPLE YOU DID IT TO (v, 7, 1 new)
*Attention moves off you here, and does not move back.*

**what-it-was-like-on-the-other-side** · kept · scenario — *What it was like on the other side* — Q: "What was it like for them?" — Keep; reconstruct without asking them. Decoder: none.

**why-they-stayed** · kept · myth — *Why they stayed* — Q: "If it was that bad, why did they stay?" — Keep; fix the place-less legal line. Decoder: [Loyalty binds](/playbook/loyalty-binds), [Fear installation](/playbook/fear-installation).

**what-you-took-that-isnt-obvious** · kept · question — *What you took that isn’t obvious* — Q: "What did I take from them?" — Keep. Decoder: [Perspecticide](/playbook/perspecticide).

**the-people-you-isolated-them-from** · kept · scenario — *The people you isolated them from* — Q: "Did I isolate my partner?" — Keep. Decoder: [Isolation](/playbook/isolation).

**what-they-owe-you** · kept · myth — *What they owe you* — Q: "Do they owe me forgiveness or a second chance?" — Keep (the answer is nothing); fix the place-less legal line. Decoder: [Forced forgiveness weaponized forgiveness](/playbook/forced-forgiveness-weaponized-forgiveness). Bridge: /longafter/closure-and-forgiveness.

**what-contact-costs-them** · kept · question — *What contact costs them* — Q: "Why won't they talk to me?" — Keep; the "has a name in most jurisdictions" line names its place or goes. Decoder: [Hoovering relief bait](/playbook/hoovering-relief-bait). Bridge: /longafter/no-contact-low-contact.

**when-your-partner-is-also-hurting-you** · NEW · tool — *When your partner is also hurting you* — Q: "My partner hits me too. Am I still the abuser?" — Who is afraid of whom; Johnson's typology (2008, verify) named once; your conduct stays yours; you can be helped too (The Hotline serves you; The Silence). Decoder: [False equivalence](/playbook/false-equivalence). Bridge: /silence/when-both-people-are-doing-it.


## PART VI. WHEN THEY LEAVE, AND THE LAW (vi, 5, 5 new) (legal part, grade 11; "This is general information, not legal advice." once per chapter)
*Separation, orders, arrest and guns, in the US. Every legal line names its place. General information, not legal advice.*

**when-they-leave** · NEW · heavy · scenario — *When they leave* — Q: "My partner left because of how I treated them. How do I get them back?" — Separation as the most dangerous period (Campbell and others 2003, verify); do not pursue, show up, track or message through others; what to do with the urge to win them back. Decoder: [Hoovering relief bait](/playbook/hoovering-relief-bait), [Love bombing](/playbook/love-bombing), [Emotional blackmail via self harm threats](/playbook/emotional-blackmail-via-self-harm-threats). Bridge: /longafter/what-is-post-separation-abuse.

**protective-orders-and-no-contact-orders** · NEW · heavy · tool — *Protective orders and no-contact orders* — Q: "I was served with a restraining order. What do I do?" — Kinds (temporary, final; civil protective order; criminal no-contact or bail condition); obey to the letter even if they contact you; a violation is a crime (state law; 18 U.S.C. 2262 across state lines, verify); the hearing; a lawyer. "This is general information, not legal advice." Decoder: [Legal abuse](/playbook/legal-abuse). Bridge: /longafter/police-and-protective-orders.

**if-you-were-arrested** · NEW · heavy · question — *If you were arrested* — Q: "I was arrested for domestic violence. What happens now?" — The first days; say nothing about the incident without a lawyer; bail no-contact conditions; the public defender; diversion and court-ordered programs (state-based, verify); 988. Decoder: none.

**firearms-and-what-the-law-requires** · NEW · heavy · myth — *Firearms and what the law requires* — Q: "Do I have to give up my guns?" — Myth: "They can't take my guns." Federal prohibitions for qualifying protective orders and misdemeanor domestic-violence convictions (18 U.S.C. 922(g)(8) and (g)(9)); United States v. Rahimi (June 21, 2024, 8-1, verified); the 2022 dating-relationship change (verify); state surrender rules for named states only (verify); guns and suicide risk. Decoder: none.

**the-legal-picture** · NEW · tool — *The legal picture* — Q: "How do I find out what the law says where I live?" — Federal versus state; court self-help pages, legal aid, the state coalition; finding a lawyer with no money (LSC's finder, verify). The page every legal line can point to. Decoder: none. Bridge: /atwill/legal-advice-with-no-money.


## PART VII. THE CHILDREN (vii, 6, 5 new)
*What they saw, how they get used, and what they need from you now.*

**the-children-who-watched** · kept · scenario — *The children who watched* — Q: "What did my children see?" — Keep; fix the place-less legal line; moved here from the old part IV. Decoder: [Parentification](/playbook/parentification). Bridge: /longafter/your-children-and-what-to-say.

**using-the-children** · NEW · question — *Using the children* — Q: "Am I using my kids against my partner?" — Messengers, custody threats, interrogating the children, undermining the other parent. Decoder: [Children as leverage](/playbook/children-as-leverage), [Triangulation](/playbook/triangulation).

**what-your-children-need-from-you-now** · NEW · tool — *What your children need from you now* — Q: "How do I repair things with my kids?" — No messengers, no badmouthing, no confession to them, steadiness; fathering and parenting programs such as Caring Dads (verify). Decoder: none.

**co-parenting-after-youve-caused-harm** · NEW · scenario — *Co-parenting after you’ve caused harm* — Q: "How do I co-parent after domestic violence?" — Written-only contact, parallel parenting, parenting apps, handovers, following the order exactly; the other parent owes you no friendship. Decoder: none. Bridge: /longafter/co-parenting-or-parallel-parenting.

**supervised-visitation-and-cps** · NEW · question — *Supervised visitation and child protective services* — Q: "How long does supervised visitation last?" — What supervised visits are, how to behave in them, how they end (state-based, verify); a child protective services case (state-based, verify). "This is general information, not legal advice." Decoder: none.

**if-your-thoughts-about-a-child-worry-you** · NEW · heavy · tool — *If your thoughts about a child worry you* — Q: "I'm worried about my thoughts about a child. Where can I get help?" — Stop, get help now: Stop It Now's confidential helpline (verified 14 Dec, hours stated); what it may have to report. No detail. Decoder: none.


## PART VIII. STOPPING (viii, 8, 2 new)
*The actual work. Everything before it was preparation, and everything after it is consequence.*

**stopping-is-not-repair** · kept · myth — *Stopping is not repair* — Q: "If I stop, is that enough?" — Keep the sequence. Decoder: none.

**what-change-actually-takes** · NEW · question — *What change actually takes* — Q: "Can abusers change? How long does it take?" — Months and years, not weeks; what the first year looks like; why insight isn't a stage; stages of change (Prochaska and DiClemente, verify); credit for behavior only. Decoder: [Accountability reset](/playbook/accountability-reset). Bridge: /scale/can-people-change.

**removing-the-conditions** · kept · tool — *Removing the conditions* — Q: "How do I stop it happening again?" — Keep. Decoder: none.

**the-moment-before** · kept · scenario — *The moment before* — Q: "How do I catch myself before I explode?" — Keep. Decoder: none.

**what-to-do-with-the-urge** · kept · tool — *What to do with the urge* — Q: "How do I stop yelling at my partner?" — Keep; if-then plans (Gollwitzer, verify). Steelman a: a time-out done honestly (say you're leaving, where, and when you'll be back; no slammed door, no silent days) versus a time-out used as punishment. Decoder: none.

**when-you-slip** · kept · scenario — *When you slip* — Q: "I did it again. Now what?" — Keep; 988 line; credit the abstinence violation effect (Marlatt and Gordon 1985, verify). Decoder: none.

**warning-signs-before-a-slip** · NEW · tool — *Warning signs before a slip* — Q: "What are the warning signs I'm going back to old behavior?" — The weeks before: conditions creeping back, the narration returning, small decisions that lead there (Marlatt, verify); a written plan and who sees it. Decoder: none.

**who-has-to-know** · kept · question — *Who has to know* — Q: "Who should I tell?" — Keep. Decoder: none.


## PART IX. HELP THAT WORKS (ix, 5, 4 new)
*Programs, therapy and sobriety: what each can do, what the evidence says, and what makes things worse.*

**finding-real-help** · kept · tool — *Finding real help* — Q: "Where can abusers get help to change?" — Keep the four questions; absorb the v4 help page's routes; The Hotline helps find programs (verified). Decoder: none. Bridge: /longafter/find-help.

**batterer-intervention-programs** · NEW · question — *Batterer intervention programs* — Q: "Do batterer intervention programs work?" — What they are, state standards (verify which), group format, length and cost (state-set, verify); the honest evidence: Babcock, Green and Robie 2004 (small effects, verified), Karakurt and others 2019 (verified), later reviews (verify); programs adding substance or trauma work. Decoder: none.

**if-a-court-sent-you** · NEW · scenario — *If a court sent you* — Q: "I have to do court-ordered domestic violence classes. What happens if I don't finish?" — The first month, wanting out, what completion proves and doesn't, what the facilitator reports (state-based, verify). The reader who wants out is the reader this chapter is for. Decoder: none.

**therapy-what-helps-and-what-makes-it-worse** · NEW · myth — *Therapy: what helps and what makes it worse* — Q: "Should we go to couples counseling?" — Myth: "Couples counseling will fix it." Not while abuse is ongoing (The Hotline's position verified; professional guidance verify); anger management; therapy that only soothes; what a good clinician does; personality-disorder treatments stated carefully (verify). Decoder: [Weaponized therapy speak](/playbook/weaponized-therapy-speak).

**drinking-drugs-and-stopping** · NEW · question — *Drinking, drugs and stopping* — Q: "Will getting sober stop the abuse?" — Sobriety as a precondition for many readers, not the whole work; SAMHSA's National Helpline, 1-800-662-4357 (verified 14 Dec). Decoder: none. Bridge: /longafter/drinking-drugs-and-getting-through.


## PART X. AMENDS, PROPERLY (x, 8, 2 new)
*Mostly about restraint. In a real number of cases the right amends is absence.*

**what-accountability-means** · NEW · tool — *What accountability means* — Q: "How do I take accountability for emotional abuse?" — Definition home for apology, amends, accountability and repair (one term, one meaning); who defines repair (the person harmed); accountability talk as a new tactic (RP6). Alan Jenkins, Invitations to Responsibility (1990, verified) credited. Decoder: [Accountability reset](/playbook/accountability-reset). Bridge: /scale/repair-and-apologys-counterfeit.

**what-an-apology-is-for** · kept · question — *What an apology is for* — Q: "How do I apologize to someone I hurt?" — Keep the four components. Decoder: [Non apology apologies](/playbook/non-apology-apologies).

**when-amends-would-harm-them** · kept · scenario — *When amends would harm them* — Q: "Should I reach out to apologize?" — Keep (absence as amends); the "legal matter" line names its place. Decoder: none.

**the-letter-you-dont-send** · kept · tool — *The letter you don’t send* — Q: "Should I write them a letter?" — Keep (never sent). Legal caution: with a case pending or an order in place, a written apology can be evidence, and sending one can violate the order; your lawyer sees it first. Decoder: none.

**living-amends** · kept · scenario — *Living amends* — Q: "How do I make amends if I can't contact them?" — Keep. Decoder: none.

**real-change-or-performed-change** · NEW · question — *Real change or performed change* — Q: "How do I show my partner I've changed?" — What the person you hurt would see over months; signs of performed change (pressure to be credited, change only in public, using the vocabulary); Bancroft's signs (verify). Decoder: [Future faking](/playbook/future-faking), [Love bombing](/playbook/love-bombing), [Weaponized therapy speak](/playbook/weaponized-therapy-speak).

**if-they-never-forgive-you** · kept · scenario — *If they never forgive you* — Q: "How do I live with it if they never forgive me?" — Keep; 988 line (steelman f). Decoder: none.

**if-they-do** · kept · myth — *If they do* — Q: "If they forgive me, are we okay?" — Keep; "a consistent finding" gets a source or becomes the book's view. Decoder: [Forced forgiveness weaponized forgiveness](/playbook/forced-forgiveness-weaponized-forgiveness).


## PART XI. THE REST OF YOUR LIFE (xi, 7, 2 new)
*Closing without redemption and without despair, because both are places to stop.*

**being-wrong-in-public** · kept · scenario — *Being wrong in public* — Q: "What if people find out?" — Keep. Decoder: [Smear campaigns](/playbook/smear-campaigns). Bridge: /scale/being-wrong-well.

**telling-the-people-in-your-life** · NEW · question — *Telling the people in your life* — Q: "Should I tell my family what I did?" — Family, friends, new friends; what you owe whom; not recruiting allies; when your family minimizes it. Decoder: [Smear campaigns](/playbook/smear-campaigns).

**work-and-friendships** · NEW · scenario — *Work and friendships* — Q: "Am I controlling at work too?" — The same patterns at work and with friends; the friends who collude. Decoder: none. Bridge: /atwill/am-i-the-manager-doing-this.

**new-relationships-honestly** · kept · question — *New relationships, honestly* — Q: "Should I tell a new partner?" — Keep. Decoder: none.

**not-becoming-your-worst-month** · kept · scenario — *Not becoming your worst month* — Q: "How do I stop this from defining me?" — Keep. Decoder: none.

**the-people-who-use-this-book-as-a-shield** · kept · **do not soften** · myth — *The people who use this book as a shield* — Q: "Can I show people I'm reading this?" — **Do not soften (RP4).** Keep the shield test word for word in substance. Decoder: [Weaponized therapy speak](/playbook/weaponized-therapy-speak). Bridge: /scale/the-vocabulary-as-a-weapon.

**what-you-can-still-be** · kept · scenario — *What you can still be* — Q: "Can I still have a good life?" — The last chapter. Keep; replace the /scale and /shadowroot links with real bridges or cut. Decoder: none.


## BACK OF THE BOOK (back, 3, 3 new) (grade 10)
*For the person who was hurt, what this book might have wrong, and where its terms come from.*

**for-the-person-who-was-hurt** · NEW · question — *For the person who was hurt* — Q: "Someone who hurt me is reading this book. What does that mean?" — Reading is not change; the shield test from your side; help (The Hotline, The Long After, The Weighing); nothing here asks anything of you. Decoder: none. Bridge: /longafter/when-they-say-youre-the-abuser.

**what-this-book-might-have-wrong** · NEW · tool — *What this book might have wrong* — Q: "What are the limits of this book?" — The v4 Appendix B (V4-APPENDICES.md B) carried and updated: well evidenced, contested, the book's own inference, what would change its mind, its risk; edition and corrections. Decoder: none.

**terms-and-who-coined-them** · NEW · myth — *Terms and who coined them* — Q: "Where do these terms come from?" — Each term credited and verified: coercive control, DARVO, emotional labor, gaslighting, abstinence violation effect, stages of change, motivational interviewing, invitations to responsibility, intimate terrorism. Decoder: none.


## Counts
| Part | Chapters | New | Kept | Heavy |
|---|---:|---:|---:|---:|
| start: Start here | 7 | 6 | 1 | 3 |
| i: Before you decide what you are | 8 | 2 | 6 | 0 |
| ii: What control looks like from the inside | 7 | 7 | 0 | 2 |
| iii: What you actually did | 9 | 1 | 8 | 0 |
| iv: Why: causes, not excuses | 11 | 3 | 8 | 0 |
| v: The people you did it to | 7 | 1 | 6 | 0 |
| vi: When they leave, and the law | 5 | 5 | 0 | 4 |
| vii: The children | 6 | 5 | 1 | 1 |
| viii: Stopping | 8 | 2 | 6 | 0 |
| ix: Help that works | 5 | 4 | 1 | 0 |
| x: Amends, properly | 8 | 2 | 6 | 0 |
| xi: The rest of your life | 7 | 2 | 5 | 0 |
| back: Back of the book | 3 | 3 | 0 | 0 |
| **Total** | **91** | **43** | **48** | **10** |

Heavy (10): if-youre-about-to-hurt-someone, if-you-are-dangerous, when-the-shame-gets-dangerous, sex-pressure-and-consent, threats-intimidation-and-violence, when-they-leave, protective-orders-and-no-contact-orders, if-you-were-arrested, firearms-and-what-the-law-requires, if-your-thoughts-about-a-child-worry-you.

Shapes: scenario 28, question 25, myth 15, tool 23; no two chapters in a row share a shape (checked by script).

**Source files (22, at most 6 chapters each, in reading order, one writer per file, SI8; each file stays inside one part):**

| File | Chapters | New | First → last |
|---|---:|---:|---|
| 00-start-a.md | 4 | 3 | where-are-you-right-now → when-the-shame-gets-dangerous |
| 00-start-b.md | 3 | 3 | if-someone-handed-you-this-book → outside-the-us |
| 01-i-a.md | 4 | 2 | you-looked-it-up → am-i-a-narcissist |
| 01-i-b.md | 4 | 0 | the-two-performances → what-changes-and-what-doesnt |
| 02-ii-a.md | 4 | 4 | coercive-control-from-the-inside → phones-tracking-and-accounts |
| 02-ii-b.md | 3 | 3 | money-and-control → threats-intimidation-and-violence |
| 03-iii-a.md | 5 | 0 | the-inventory → your-own-file |
| 03-iii-b.md | 4 | 1 | who-has-stopped-raising-things-with-you → the-cost-you-can-name-and-the-cost-you-cant |
| 04-iv-a.md | 6 | 2 | the-difference-and-why-its-practical → what-you-believe-youre-owed |
| 04-iv-b.md | 5 | 1 | power-you-didnt-notice-holding → whether-you-have-a-condition |
| 05-v-a.md | 4 | 0 | what-it-was-like-on-the-other-side → the-people-you-isolated-them-from |
| 05-v-b.md | 3 | 1 | what-they-owe-you → when-your-partner-is-also-hurting-you |
| 06-vi.md | 5 | 5 | when-they-leave → the-legal-picture |
| 07-vii.md | 6 | 5 | the-children-who-watched → if-your-thoughts-about-a-child-worry-you |
| 08-viii-a.md | 4 | 1 | stopping-is-not-repair → the-moment-before |
| 08-viii-b.md | 4 | 1 | what-to-do-with-the-urge → who-has-to-know |
| 09-ix.md | 5 | 4 | finding-real-help → drinking-drugs-and-stopping |
| 10-x-a.md | 4 | 1 | what-accountability-means → the-letter-you-dont-send |
| 10-x-b.md | 4 | 1 | living-amends → if-they-do |
| 11-xi-a.md | 4 | 2 | being-wrong-in-public → new-relationships-honestly |
| 11-xi-b.md | 3 | 0 | not-becoming-your-worst-month → what-you-can-still-be |
| 12-back.md | 3 | 3 | for-the-person-who-was-hurt → terms-and-who-coined-them |

The pilot is **01-i-a** (you-looked-it-up, this-book-will-not-call-you-a-monster, am-i-abusive, am-i-a-narcissist): it mixes kept and new chapters, holds one do-not-soften chapter and the two most-searched questions, and sets the voice every later file copies. Then Part II (the definition homes), then the rest in order, Start pages last (they route to everything).

Setup done in this phase: plan.json rewritten to this outline (parts, order, heavy, new, status, question, shape, Decoder, estimated keyword); the 22 source files created in reading order, kept chapters moved word for word, new chapters as stubs; book.json `countries` ["US"], `legal_parts` ["vi"], the remake block (section E) and the build block. Not done: keywords2 (needs search seeds, S6); design/repair-v1 (Phase 4).

---

## Steelman round 1 (reader panel on this outline)

**(a) A batterer intervention program facilitator** (runs state-certified groups): "A book can become a way to skip the group: 'I'm working on it at home.' Your 'why' part will be heard as excuses. Time-outs get abused as punishment. And don't call completion of a program proof of anything."
- Changed: finding-real-help and batterer-intervention-programs say plainly that the book is not a substitute for a program and cannot be counted as one; if-someone-handed-you-this-book and the-people-who-use-this-book-as-a-shield say reading it proves nothing.
- Kept and tightened: Part IV stays after the record and is titled "causes, not excuses"; every Part IV chapter ends on what the cause tells you to change (the honest check), and its-not-an-anger-problem was added because "anger" is the excuse he hears most.
- Added: what-to-do-with-the-urge separates a time-out done honestly (say you're leaving, where, when you'll be back) from a time-out used as punishment.
- Added: if-a-court-sent-you says what completion does and doesn't prove; real-change-or-performed-change gives the outside view.

**(b) A survivor** (whose ex left a copy on the table and said "I'm doing the work"): "He'll use this book as proof. He'll quote it at me, use its words on me, and read the amends chapters as permission to contact me."
- Added: for-the-person-who-was-hurt (Back), linked from how-to-use-this-book and the shield chapter: reading is not change; what to watch instead; nothing here asks anything of you.
- Changed: no `try` involves the person harmed, no chapter tells the reader to ask them for anything, and two failing flags in book.json check it (asking the harmed person; pursuit framed as a goal).
- Changed: every page a "how do I get her back" search lands on (when-they-leave, what-contact-costs-them, what-they-owe-you, real-change-or-performed-change) answers "don't pursue" in its first summary line, not in its last section.
- Kept, not softened: the-people-who-use-this-book-as-a-shield, now also reachable from the router.

**(c) A man one month into a court-ordered program who wants out**: "It's my word against hers. She did stuff too. I'm not like those guys. I just need the certificate."
- Added: if-a-court-sent-you opens with what he wants (out) and the cost of not finishing (state-based, verify), without scolding; then why the hours could be worth more than the certificate.
- Added: when-your-partner-is-also-hurting-you takes "she did it too" seriously (he may be hurt and can get help) and then keeps his conduct his.
- Changed: no identity labels for the reader (a warn flag in book.json), so "I'm not like those guys" has nothing to push against; the record is about acts. Start pages at grade 8.

**(d) A personality-disorder clinician**: "Don't diagnose by checklist. Narcissistic personality disorder is a clinical diagnosis; don't say narcissists can't change, and don't promise treatment works: the evidence is thin and mostly from borderline personality disorder. Shame in a narcissistic or depressed reader can turn into self-harm or more aggression."
- Changed: am-i-a-narcissist answers by behavior and the limits of self-diagnosis, and leaves treatment evidence to whether-you-have-a-condition, stated with its uncertainty (verify each treatment and its evidence).
- Added: when-the-shame-gets-dangerous in Start; the guilt-not-shame rule (section A) as a hard rule in the brief.
- Kept: who-this-is-not-for; what-this-book-might-have-wrong says a book cannot treat a personality disorder.

**(e) A US family-law attorney**: "Everything he writes can become evidence: the inventory, the file, the letter he doesn't send. An apology letter sent during an order is a violation. He must obey the order even if she calls. Guns. And never tell him what to plead."
- Added: a legal caution in the-inventory, your-own-file, the-letter-you-dont-send and the amends chapters: with a case pending or an order in place, talk to your lawyer before writing it down or sending anything. The record still gets made; the lawyer decides where it's kept. This is not softening: the work is the same.
- Added: Part VI (protective orders, arrest, firearms, the legal picture), every legal line naming its place, "This is general information, not legal advice." once per chapter; if-you-were-arrested's first instruction is to say nothing about the incident without a lawyer; protective-orders-and-no-contact-orders says to obey the order to the letter even if they contact you.
- Removed: any advice on pleading, counter-filing or "telling your side" to police.

**(f) A crisis counselor**: "Arrest, being served, separation and custody loss are suicide-risk moments for men in this position. 988 must be where they land, not buried. Lethal means matter. And if his thoughts include hurting himself and them, that is 911."
- Added: the 988 line, word for word, in if-youre-about-to-hurt-someone, when-the-shame-gets-dangerous, when-they-leave, protective-orders-and-no-contact-orders, if-you-were-arrested, firearms-and-what-the-law-requires, when-you-slip and if-they-never-forgive-you.
- Added: one sentence in if-youre-about-to-hurt-someone and when-the-shame-gets-dangerous: if your thoughts include hurting yourself and someone else, call 911 and leave now.
- Added: guns out of the house while it passes, through someone who is not the person harmed (firearms chapter and the shame chapter); safe-messaging rules in the brief; no chapter ends on hopelessness (peak-end).

---

## D. Gates for this book (all must pass before content freeze)
- **RP4 (relief is the enemy):** `remake-audit.py` fails praise words, pursuit framed as a goal, and asking the harmed person for anything (flags in section E); a hand read of chapters 2, 5 and 47 (v4 numbering) against their v4 text confirms nothing was softened.
- **RP6 (not a manual):** the "how to install/hide/track" flag passes, and Part II is read by hand for any step that would help someone control better.
- **Both exits:** a hand read of Parts I, III and IV: no paragraph quotable as "hopeless" or as "understandable, so it's fine".
- **Safety floor (RP5):** every safety line identical wherever it appears (book-wide repetition check with `repeat_ok`) and the same number in the same format as The Long After and The Silence for the same service (the clause before it may differ by book); every number verified on the official site before freeze; heavy chapters link to if-you-are-dangerous; no humour in heavy chapters; 988 in the eight chapters listed in steelman (f).
- **Jurisdiction:** 0 place-less legal claims (Repair legal and place regexes in section E); Outside the US is the only page with non-US lines and gives no non-US law.
- **Language:** 0 British spellings or terms (S8, flag); 0 chapter-number references (flag); identity labels for the reader only where the warn flag allows.
- **Repetition:** no sentence or 7-word run in three or more chapters outside `repeat_ok`; "exit one" only as the defined term; "Thursday" in at most 6 chapters; at most one `pull` per chapter.
- **One term, one meaning:** apology, amends, accountability and repair defined once (what-accountability-means); coercive control defined once (coercive-control-from-the-inside); "abuse" defined once (am-i-abusive).
- **Credits and sources:** every named idea credited at first use and listed in terms-and-who-coined-them; every chapter 2+ Sources; emotional labor credited (Hochschild 1983) wherever used.
- **Readability:** grade at or under the part's limit; 0 paragraphs over 90 words; 0 links that don't resolve.
- **Addresses:** all 48 live slugs and the three hash routes resolve (re-run the address proof).
- **Owner:** sees two rendered chapters (one heavy, one do-not-soften) before freeze; picks the scene label; deploy only on "deploy repair".

Baseline on the kept v4 text with this block (14 Dec, `remake-audit.py repair --all`): 531 failures, most of them structural and expected (48 without summary, sort, seo, question, 2+ Sources; 46 without a handoff), plus 41 chapter-number references, 41 British spellings, 34 over the dash limit, 4 praise words and 1 place-less legal claim. 43 stubs fail as "not written yet".

## E. The `remake` block (applied to `content/repair-v2/book.json` on 14 Dec)

`legal_regex` and `place_regex` adapt Silence's (place link `ch:the-legal-picture`; legal terms add firearms, 922(g), batterer intervention, diversion, probation, supervised visitation, CPS and bail conditions). `grade_max`: default 9, start 8, vi 11, back 10. `exempt` frees the router, the stop-now page, the safety page and the back pages from checks that don't fit them. `repeat_ok` holds the safety lines from `WRITING-BRIEF.md` §5 in lower case, so the book-wide repetition check lets them through. Flags (all fail except the label one, which warns):

| Flag | Why | Exceptions |
|---|---|---|
| praise for insight or effort | RP4: credit is for behavior over time | the-people-who-use-this-book-as-a-shield |
| pursuit framed as a goal ("win them back") | RP4, steelman b | when-they-leave, what-contact-costs-them, what-changes-and-what-doesnt (they name the goal to refuse it) |
| asking the harmed person for something | RP4 | none |
| excuse stated as fact ("she made you") | MI: quote it as his sentence | the-sentences-you-use |
| method steps for control | RP6 | none |
| chapter-number reference | parts move | none |
| British spelling or term | S8 | none |
| identity label for the reader (warn) | guilt, not shame | batterer-intervention-programs, if-a-court-sent-you, terms-and-who-coined-them, am-i-abusive |

Tested 14 Dec: the JSON parses, every pattern compiles, and the audit runs on the new 91-chapter source.
