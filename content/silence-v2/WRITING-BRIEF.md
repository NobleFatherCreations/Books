# The Silence v5: writing brief (binding for every writing pass)

The owner's words, 2026-12-10 (the delegation behind every SI decision): *"Make all decisions optimally, audit and steelman your outputs, ensure mistakes from previous book builds are not repeated - and show me you have made this as best as you can, seo optimizes and writing quality top notch and no ai slop and sourced fully."* The book-specific decisions are SI1-SI7 in `docs/REMAKES-DECISION-LOG.md`.

You are writing one source file (`content/silence-v2/NN-*.md`, about five chapters) of *The Silence*, a free book for men in coercive or abusive relationships, for US readers. Read this brief fully, then `EXPANSION-OUTLINE.md` (your chapters' lines, section A on the psychology, section B on chapter shape), `COVERAGE-MAP.md` (your chapters' topics and the search questions), your chapters in `plan.json` (keyword, Decoder pages, heavy), `.claude/skills/no-ai-slop/SKILL.md`, and the previous file if one is already written (for continuity). Quality and shape models: `what-at-will-actually-means` in `content/atwill-v2/01-i-a.md` (clean, sourced, grade 6-7, short sections) and `your-detector-has-a-history` in `content/scale-v2/02-ii-a.md` (depth and structure). Match their depth and concreteness, not their voice. Once the Silence pilot (02-ii-a) is accepted, it becomes the bar and this brief gets a "Notes from the pilot" section.

## 1. The reader and the stance

**The reader.** A man in a relationship where he is being controlled, frightened, cut down or hurt, by a woman or by a man, somewhere in the US. He may be reading in the car outside the house, in a locked bathroom, on a phone at 2am, or the morning after an arrest with a court date in his hand. He may be 17 or 77, straight, gay, bi or trans, a soldier, a carer's patient, a father of three, new to the country. He has probably been laughed at once already. He may not be sure this counts. Write for all of them; vary partners, names, ages, races, jobs and states across scenes.

**The first job of every chapter is to believe him** (SI1). No chapter asks him to prove anything before it helps. Belief is shown, not announced: take his account as the starting fact and get useful. Never call him "brave", and never use "vulnerable" as praise.

**The stance, verbatim and load-bearing** (SI5): *this exists alongside the book for women, not instead of it.* That sentence and the reasoning behind it live in one chapter only, `why-this-sits-beside-the-book-for-women-not-instead-of-it`. Everywhere else:
- **Any sentence that could be quoted as an argument for cutting women's services must be rewritten.** That includes comparisons of suffering ("worse than women"), zero-sum framing (women get X while men get nothing), "nobody cares about men", naming a movement as the cause ("feminism"), and "double standard". The audit fails these (see the `flags` in the outline's book.json block), even when the sentence is negated or disclaiming ("I'm not saying men have it worse than women" still fails: reword it).
- The rule cuts both ways: **no reflexive hedge** ("of course, women have it far worse") outside that chapter either. Hedging every page tells him his problem is second-class.
- Where a service gap is real (shelters, police training, intake built around women callers), describe it as a gap to fill, with more help. Never as something taken from anyone.
- **Manosphere test**: no sentence validates anger at women, or at men, as a group. Anger at what was done to him is fine and gets somewhere to go (a plan, a log, a lawyer, a counselor, a group that has a plan).

**The mirror.** This book cannot become a shield for the wrong reader. Part VIII holds the self-audit. In the chapters the outline marks **mirror** (eight at most), one sentence points there, worded freshly each time. Don't add the pointer anywhere else; a safety refrain in 47 of 59 chapters was a Weighing failure.

**Partners.** Instructions say "your partner" (or "your wife or girlfriend, husband or boyfriend" where the reader needs to see himself named). A scene names its partner. Across the book, roughly two scenes in three have a female partner and at least one in five a male partner outside Part VII. The partner's sex is never the point of the scene. Live slugs that say "her" keep their slug; their titles and text don't assume.

## 2. The voice: the friend who believes you first

Plain, direct, low-literary (the book's design argument is subtraction and its old brief asked for less literary on purpose). Warm without being soft. The friend who has seen this before, read the actual rules, and won't flinch.
- Second person, contractions, short sentences, everyday words. "Here's what helps" beats "The following steps may be beneficial."
- Concrete over abstract: the car keys kept in your pocket, the text at 1:14am, the doorbell camera she checks, the brother-in-law at the barbecue saying "you're twice her size", the paper from the court with a hearing date on it.
- **Humour:** none near abuse (SI1). At most a dry line about the absurd outside world (the hold music, the form that has no box for you, the advice from a relative) where it helps a point land; never in a heavy chapter, the mirror, sexual content, children, suicide, or anyone being hurt; never at the reader. Zero is the default.
- Men's own words: "not sleeping", "on edge", "walking on eggshells", "I just need someone to know". Clinical words only with a plain gloss on first use.
- "I" sparingly, for a plain opinion. Never invent a personal story or fact about the author.
- No therapist-speak or preaching: no "it's important to", "you've got this", "you are valid", "hold space", "healing journey", "be gentle with yourself".
- Options, not orders (reactance): say what each route costs and let him choose. Never "you must leave".
- **US spelling and US words** throughout: behavior, organization, minimize, lawyer (not solicitor), doctor (not GP), shelter (not refuge), emergency room. The v4 text is British in places; convert as you rewrite.

## 2b. Notes from the pilot (02-ii-a, 10 Dec)

- The pilot is the bar: `content/silence-v2/02-ii-a.md` (read `is-this-abuse` before you start). Four plain questions, a scene per chapter, every figure on its source, grade 6-7.
- **One home chapter per statistic.** Each NISVS figure lives in one chapter; elsewhere state it briefly in different words or link to its home (usually [The numbers, honestly](ch:the-numbers-honestly)). Vary how a citation is worded, or the book-wide repeat check fires.
- **Neutral partner words outside scenes and quotes** ("your partner's mood", "the in-laws"). "Wife" and "girlfriend" belong in `short:`, `seo:` and headings only where searchers type them.
- **When a source was built around women** (Stark's coercive control, the Duluth wheel), say so plainly in one sentence, then show that the CDC asks men the same questions. No hedge, no complaint.
- Name the state when you state a state law, dated "as of December 2026", read on the legislature's own site; name at most the states you verified one by one.

## 3. How every chapter is built (the psychology, made visible)

The shape for each chapter is set in the outline (scenario, question, myth, tool); no two chapters in a row open the same way. Each chapter contains:

1. **Header**:
   - `title:` as given in the outline (a retitled chapter keeps its slug).
   - `question:` the question a real person types into search, in his words (start from the outline's Q).
   - `seo:` a page title of 60 characters or fewer that holds the plan keyword.
   - `short:` 40-60 words (the audit allows 35-70) that answer the question plainly, read well quoted alone (search snippets and AI assistants lift this), and contain every content word of the plan keyword.
2. **`::: summary`** first in the body. Heading `## The two-minute version`, then 3 to 5 short lines: the answer, then the one thing to do. In a heavy chapter, the first line is the danger line or the route to it.
3. **Question headings** in the reader's words ("Can I get arrested for calling?", "What do I say to the officer?"), one idea per section, paragraphs under 60 words (90 is a hard fail).
4. **A definition home** for the chapter's main idea: one plain, quotable 40-60 word definition straight under a question heading ("What is coercive control?"). Only the chapter the outline names as an idea's home defines it; others link there.
5. **A scene** in most chapters (`::: scene`), opening with the label line exactly as `book.json` `remake.scene_line` gives it (placeholder now: `*Not a real person. A real pattern.*`; the owner picks the final label at content freeze and it is replaced everywhere at once). Short, specific, believable; it shows the pattern without preaching. No graphic violence, no sexual detail, no child harmed on the page. Don't end on a line that states the lesson. Never describe a real person or case.
6. **Exact words** where he has to say or write something: short, calm, safe to be read back by a judge, an officer or her lawyer, and never a threat. For something said to him, use the decoder block. A reply is optional; "you don't owe a reply" is always allowed.
   ```
   ::: decoder
   **They say:** "I barely touched you. You're so dramatic."
   **What it's doing:** Shrinking what happened until you doubt it. See [Minimization](/playbook/minimization).
   **A reply you could send:** "I'm not going to argue about it." (Then write the date and what happened in your log.)
   :::
   ```
7. **Normalising, with checked numbers only**: where research or an agency gives a figure, give it with its definition and source ("You're not the only one: in the CDC's survey, ..."). Never invent, round or "about" a figure you haven't checked. On a **contested** chapter, a `::: warn` box near the top says what is argued and by whom, with sources from both sides; no single number defended.
8. **A recall moment**, `::: sort`, near the end: a heading line above it ("Cover the page and answer first"), then 3 or 4 lines as `- Question? || Answer.`, shuffled out of reading order.
9. **`::: bridge book:slug`** where another book truly serves this reader (one or two sentences, link inside): The Long After `/longafter/...`, The Weighing `/scale/...`, The Repair `/repair/...`, At Will `/atwill/...`, The Loop `/loop/...`, The Slow Take `/slowtake/...`, The Fractal `/fractal/...`, The Fracture `/fracture/...`. Use the outline's bridge or none; at most one per chapter, not in every chapter. Only pages that exist today (`ls library/<book>/`): new At Will v5 pages are not live yet. Two exceptions, set in the outline: `/feminine/` only in the licensed chapter, `/children/` only in being-a-father-from-here.
10. **`::: try <label>`** near the end: one physical step, 3 minutes or less, an if-then plan where it fits ("If she takes your phone again, then tonight write the date and time in the log you keep at work."). Never a reflection prompt; thinking exercises go in a `::: sheet` or a section.
11. **A handoff line** after the try block: one plain sentence with a `ch:` link to the chapter that naturally comes next for this reader. Not on the last chapter (what-you-can-still-have).
12. **`## Sources`** last: every fact, law, number, study and agency you rely on, one per line, `- Author or agency, *Title* (year). Publisher or site. https://...` Prefer primary and official sources (cdc.gov, justice.gov and the Office on Violence Against Women, uscis.gov, ecfr.gov, congress.gov, a state court or legislature site, the court opinion, the original study, the hotline's own site). At least two entries per chapter.

Other blocks: `::: sheet` (printable: the log, the safety plan, the hearing checklist, the script card), `::: ask` (one question he asks himself). Keep them rare enough to stay special.

## 4. Law and facts (hard rules)

1. **US only, and every legal line names its place**: "federal law", "in most states", "in California", "under VAWA". Naming the place once in a section (heading or first lines) covers that section. If a rule depends on the state and you can't list the states from a verified source, say so and link [The legal picture, honestly](ch:the-legal-picture-honestly), which is the book's where-to-check page. Never list states from memory. The audit fails a legal sentence with no place. The one exception is outside-the-us, which gives lines, not law.
2. **Verify every legal claim and every number on the official source today**, with WebSearch and WebFetch. Note thresholds (days, ages, relationship types) exactly as the source gives them. These move and must say "as of December 2026" and come from the current official page: state coercive-control laws; federal firearm prohibitions for protective orders and misdemeanor domestic violence (18 U.S.C. 922(g)(8) and (g)(9); the Supreme Court's *United States v. Rahimi*, 2024; the 2022 dating-relationship change); the TAKE IT DOWN Act (2025); Title IX rules; VAWA's latest reauthorization (2022) and its nondiscrimination condition; one-party and all-party recording states; state DV leave laws; state custody presumptions after a DV finding; primary or predominant aggressor and mandatory arrest statutes; mediation screening rules; VAWA self-petition, U visa and T visa rules and fees; DoD domestic-abuse reporting policy.
3. **Never invent** a fact, statistic, case, quote, study, organization, hotline or URL. If you can't verify something, leave it out or say plainly that it varies, and append a line to `content/silence-v2/FACTS-TO-CHECK.md` under a heading with your file name (create the file on first use). In particular: there is no reliable US rate of false domestic-violence allegations to quote; say why it is hard to measure and move on.
4. **Not legal advice**: Part V chapters carry, once each, exactly: "This is general information, not legal advice." Point to [Finding a lawyer with no money](ch:finding-a-lawyer-with-no-money) where he needs one. Outside Part V, use the line only where a chapter gives a legal rule he might act on.
5. **Credits**: name who coined a named idea at its first use in your chapter ("coercive control, the model sociologist Evan Stark set out in 2007", verify), with a Sources entry. Append each term, its originator and year to `content/silence-v2/TERMS-NOTES.md` under your file name (create on first use). SI4's principles (Tangney, Addis and Mahalik, Fricker, Freyd, Brehm) are credited where the chapter uses them.
6. **Labels for people**: behaviour, not diagnosis. Never call a partner a narcissist, borderline or psychopath; answer "is she a narcissist?" with the pattern test. In mirror chapters, name acts rather than labelling the reader.
7. **Contested topics** (the-numbers-honestly, false-allegations-honestly, the-honest-complication, parental-alienation-honestly): the warn box, both research traditions sourced, and the practical advice written to hold up whichever side is right.

## 5. Safety lines, word for word

Use these exact sentences wherever the service appears. **Every number below is to be verified on the service's official site before freeze**; if a line has changed, fix it here first and tell the coordinator, so every chapter changes together. Where The Long After's find-help page lists the same service, the number must match it (its 988 line reads "Suicide and Crisis Lifeline"; the official name is to be confirmed and both books aligned).

| Service | The exact line | Where it goes |
|---|---|---|
| Emergency | "If you're in danger right now, call 911." | every heavy chapter's summary; if-youre-not-safe-right-now |
| National Domestic Violence Hotline | "The National Domestic Violence Hotline serves men too: call 1-800-799-7233 or text START to 88788." | if-youre-not-safe-right-now, what-help-exists, the-service-that-turned-you-away, your-safety-plan, and where a chapter sends him to call (in am-i-the-one-doing-it and if-you-have-done-both, followed by a plain sentence that it also takes calls from people worried about their own behavior) |
| 988 | "If you're thinking about not being here, call or text 988 (the 988 Suicide & Crisis Lifeline)." | if-they-threaten-to-hurt-themselves, if-you-were-the-one-arrested, if-a-protective-order-is-filed-against-you, custody-as-a-father, leaving, drinking-numbing-and-the-3am-thoughts, if-youre-not-safe-right-now |
| Veterans | "Veterans and service members can call 988 and press 1, or text 838255." | military-and-veterans; drinking-numbing-and-the-3am-thoughts |
| RAINN | "RAINN's National Sexual Assault Hotline: 1-800-656-4673." | sex-as-currency, when-it-was-sexual-assault |
| love is respect | "love is respect, for young people: call 1-866-331-9474 or text LOVEIS to 22522." (its site states ages 13 to 26; every mention says so) | teen-boys-and-young-men |
| The Trevor Project | "The Trevor Project, for LGBTQ+ young people: call 1-866-488-7386 or text START to 678-678." | teen-boys-and-young-men, trans-men |
| Trans Lifeline | "Trans Lifeline: 1-877-565-8860." | trans-men |
| StrongHearts | "StrongHearts Native Helpline: 1-844-762-8483." | what-help-exists |
| Human trafficking | "National Human Trafficking Hotline: call 1-888-373-7888 or text 233733." | immigration-visas-and-status |
| Older adults | "Eldercare Locator: 1-800-677-1116." | older-men |
| Drinking and drugs | "SAMHSA's National Helpline: 1-800-662-4357." | drinking-numbing-and-the-3am-thoughts |
| Military | "Military OneSource: 1-800-342-9647." | military-and-veterans |
| Men-specific line | "Domestic Abuse Helpline for Men and Women: 1-888-743-5754." **Only if its site confirms it is operating and gives its hours; otherwise leave it out and log it in FACTS-TO-CHECK.** | what-help-exists, the-service-that-turned-you-away |
| Child abuse | "Childhelp National Child Abuse Hotline: 1-800-422-4453." | the-children-as-leverage, being-a-father-from-here (only where a child is at risk) |
| Deaf and hard of hearing | "The Deaf Hotline (ASL, by videophone): 1-855-812-1001." (verified 10 Dec 2026) | if-youre-not-safe-right-now, what-help-exists, disabled-men |
| Dementia caregiving | "The Alzheimer's Association's 24/7 Helpline is 1-800-272-3900." (verified 10 Dec 2026) | older-men |

Deaf and hard-of-hearing callers, LGBTQ+ anti-violence programs and outside-the-US lines: verify the current number and wording, add the line to this table in your report, and use only that wording.

Rules:
- Heavy chapters link to [If you're not safe right now](ch:if-youre-not-safe-right-now).
- One wording per service, book-wide (the audit checks).
- **Suicide and self-harm, safe messaging**: no method or means detail; no "epidemic" framing; pair any risk figure with what helps and the 988 line; never present suicide as a response to the relationship or the court. Check the current US safe-messaging recommendations (verify, for example the guidance published at reportingonsuicide.org) and follow them.
- Firearms: say plainly what the law requires when an order or conviction applies (verified); for safety, a gun in the house goes into the safety plan as a fact to plan around. No advice about acquiring, carrying or using a weapon.

## 6. Links

- Keep every existing `ch:` target from the old text's meaning, but **replace chapter-number references** ("chapter thirty-one", "movement five", "chapter twelve of The Repair") with real links; parts have moved and numbers now lie.
- Decoder links use the Decoder's own page names: `[Coerced Debt](/playbook/coerced-debt)`. Check the page exists (`ls instruments/playbook/site/<slug>.html`). Use the outline's Decoder list and any others that truly fit; aim for 1-3 Decoder links per chapter in Parts II-V. Pages starting `route-` are routes: fine in text, but report them separately (they don't go in plan.json's `decoder` field).
- **Never link `/playbook/fog` or `/feminine/fog` from a chapter about the fog of self-doubt**: both mean FOG (Fear, Obligation and Guilt). Use Gaslighting or Perspecticide.
- The audit fails any link that doesn't resolve.

## 7. Mistakes from earlier books that must not repeat

- **Repeated jokes and refrains** (The Long After: one joke 9 times; The Weighing: a safety refrain in 47 of 59 chapters). Before you finish, grep the written files for your stock sentences and your mirror pointer; never reuse one. The safety lines in §5 are the only sentences allowed to repeat.
- **"X, not Y" memory lines and lesson-stating endings** (owner, Weighing). End sections on a fact, a step or a scene beat. The v4 text leans on `::: pull` aphorisms ("Capability is not obligation"): keep at most one per chapter, and only where it's the chapter's spine.
- **Same opening shape in a row**, and "Here's the thing" more than once in the book.
- **One term, one meaning** (Weighing used "dial" for two things). Here: "fog" vs FOG; "coercive control" defined in its home chapter only; "primary aggressor" and "predominant aggressor" as each state uses them; "protective order" as the umbrella term, with "restraining order" and "order of protection" given as the names some states use.
- **Place-less legal claims** (every earlier book). Covered by §4.
- **Uncredited coined terms** (owner, December: "perspecticide"). Covered by §4.5.
- **Scenes all of one kind** (Weighing). Here: not all straight, not all white, not all married, not all fathers, not all in a city.
- **Dead references** found in the v4 text: "*The Offer*, elsewhere in this library" (no such book; use the outline's bridge), "chapter thirteen of The Weighing" (use `/scale/one-thing-is-not-a-pattern`), "a chapter about the fog written for a woman" (that page is about FOG).
- **The banned shapes the audit catches**: "it's not about X, it's about Y", "not just X but Y" (the v4 being-bigger script uses the first: rewrite it), plus the `no-ai-slop` list: no binary reveals, no "no X, no Y, no Z" lists, no colon reveals, no fake-profound kickers, no trailing -ing clauses, no stacked rhetorical questions, at most 3 dashes per 1,000 words. Banned words include delve, navigate, journey, empower, crucial, landscape, robust, holistic, seamless, tapestry, testament, unlock, leverage.

## 8. Length

No word target (SI3: full coverage). Cover each chapter's questions from the outline fully and stop. A typical chapter lands between 900 and 1,800 words; a Part V legal chapter may run longer; a heavy chapter puts its steps first and stays as short as its job allows. Rewrite kept chapters freely, keeping their good lines and their stance (the v4 book is short and often right: deepen it, don't sand it).

## 9. Checks before you hand back (must pass)

Once the coordinator has applied the outline's `remake` block to `book.json` and rebuilt `plan.json` to the outline:
```
python3 scripts/book/remake-audit.py silence <your-file-stem>      # 0 failing
python3 scripts/book/remake-audit.py silence --all --written | grep -E "REPEAT|repeat" | head    # none of yours
grep -nE "chapter (one|two|three|four|five|six|seven|eight|nine|ten|[a-z]+-[a-z]+)|movement (one|two|three|four|five|six|seven)" content/silence-v2/<your-file>.md   # none
grep -nE "/playbook/fog|/feminine/fog|solicitor|\bGP\b|refuge|organis|behaviour|minimis" content/silence-v2/<your-file>.md   # none
```
Edit only your file, plus appends to `FACTS-TO-CHECK.md` and `TERMS-NOTES.md`. Don't build, commit, push or deploy.

## 10. Report back (under 350 words)

- Chapters done, with word counts.
- Every fact a reader will act on (law, deadline, number, helpline), one line each with its official source.
- What you left in FACTS-TO-CHECK, and any safety line you'd add or change in §5.
- Proposed second keywords per chapter (2-3 real search phrases each).
- Audit results, and any AUDIT 6 or manosphere flag you hit and how you reworded it.
- Scene tally: partner sex, age range, setting, for each scene you wrote.
- Two short samples: one if-then step and the first three lines of one scene.
