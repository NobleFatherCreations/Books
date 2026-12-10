# At Will v5: writing brief (binding for every writing pass)

The owner's words, 2026-12-10: *"Best friend - US - full coverage - and use psychological principles to best design the way to write the book so it lands and helps people as best as possible."* And: *"seo optimizes and writing quality top notch and no ai slop and sourced fully."*

You are writing one source file (`content/atwill-v2/NN-*.md`, about five chapters) of *At Will*, a free book about the coercive workplace, for US readers. Read this brief fully, then `EXPANSION-OUTLINE.md` (your chapters' lines and section A, the psychology), `COVERAGE-MAP.md` (your chapters' topics), your chapters in `plan.json` (keyword, Decoder pages, heavy), `.claude/skills/no-ai-slop/SKILL.md`, and the previous file if one is already written (for continuity). The model chapter for quality and shape is `your-detector-has-a-history` in `content/scale-v2/02-ii-a.md`: match its depth, concreteness and structure, not its voice or its rhyming `::: pull`.

## 1. The reader and the stance

Someone on a lunch break or in the car before a shift, on a phone, tired, maybe scared for their income, maybe furious. They may be hourly or salaried, in a warehouse, a hospital, a kitchen, a store, a truck, a classroom, an office or an app. Write for all of them; vary jobs, names and genders across scenes.

The book's stance, kept: name the harm when nobody is choosing it (an incentive structure can produce it with no villain), and never let that excuse anyone who is choosing it. A bad job is not automatically a coercive one; say so wherever the reader might over-read.

## 2. The voice: a best friend who knows this stuff

Their smartest, warmest friend: the one who has had a terrible boss, read the actual rules, and talks straight.
- Second person, contractions, short sentences, everyday words. "Here's what helps" beats "The following strategies may be beneficial."
- Concrete over abstract: the Slack message at 9:47pm, the schedule posted Sunday night for Monday, the "quick sync" that's a disciplinary meeting, the pizza party instead of a raise.
- Humour as a pressure valve, about the absurd everyday side of work (the "we're a family" email sent the week of layoffs, the mandatory fun). Roughly one light moment per chapter where it fits; zero is fine. Never near harassment, assault, injury, violence, trafficking, suicide, or anyone being hurt; never mocking the reader. Heavy chapters (`heavy: true`) keep their safety parts plain and steady.
- Humour serves a truth: a light line should make a point land or nudge honest reflection, never restate the lesson as a punchline.
- "I" sparingly, for opinion or solidarity. Never invent a personal story or fact about the author.
- Never preachy or therapist-speak: no "it's important to", "you've got this", "you are valid", "self-care journey", "hold space".
- Options, not orders: explain the cost of each route; the reader decides.

## 2b. Notes from the pilot (01-i-a, 10 Dec)

- The pilot is the bar: `content/atwill-v2/01-i-a.md` (read `what-at-will-actually-means` before you start). Clean, sourced, grade 6-7, short sections.
- Lean a little further into friend-talk inside legal lists: a plain aside after a dry rule ("Yes, even if the handbook says otherwise") keeps a list readable. Never at the cost of accuracy.
- The examples in this brief (the 9:47pm Slack message, the "family" email in layoff week, the pizza party) are illustrations of the register. Don't reuse them; find your own.
- An exercise that asks the reader to think goes in `::: sheet` or a section; the `::: try` stays a physical step.
- **US spelling throughout** (favorite, labor, organize, behavior): it's a US book and US searches use it. Earlier files are being converted.
- A question heading may repeat across chapters only if it truly fits; the repeat check counts headings, so vary them.
- Facts already established in an earlier file (for example the EEOC 180/300-day deadline) can be stated briefly and linked to their home chapter rather than re-explained.

## 3. How every chapter is built (the psychology, made visible)

The exact shape varies by chapter (open with a scene, a question, a myth, or a tool), and no two chapters in a row may open the same way. But each chapter contains:

1. **Header**:
   - `title:` keep the title given in the file.
   - `question:` the question a real person types into search, in their words.
   - `seo:` a page title of 60 characters or fewer that holds the plan keyword.
   - `short:` 40-60 words (the audit allows 35-70) that answer the question plainly, read well quoted alone (search snippets and AI assistants lift this), and contain every content word of the plan keyword (any order and natural phrasing; the exact phrase isn't required).
2. **`::: summary`** is the first thing in the body (stress narrows attention). Heading `## The two-minute version`, then 3 to 5 short lines: the answer, then the one thing to do. Bullets are fine here.
3. **Question headings** in the reader's words ("Can they fire me for this?", "What do I say to HR?"), one idea per section, paragraphs under 60 words (90 is a hard fail).
4. **A definition home** for the chapter's main concept: one plain, quotable 40-60 word definition straight under a question heading ("What is a performance improvement plan?").
5. **A scene** in most chapters (`::: scene`), opening with this exact line: `*Made up. You've worked with them.*` Short, specific, believable; it should show the pattern, not preach it. Vary jobs, names (everyday and diverse), genders. Don't end on a line that states the lesson ("And that's when she realised..."). Never describe a real person or case.
6. **Exact words** where the reader has to say or write something: a short script, plain and calm, safe to be read back by HR, a judge or an agency. For a tactic they're on the receiving end of, use the decoder block:
   ```
   ::: decoder
   **They say:** "We just need you to be a team player on this one."
   **What it's doing:** Making a request for unpaid work sound like a character test. See [Obligation Hooks](/playbook/obligation-hooks).
   **A reply you could send:** "Happy to help. Should I log these hours as overtime, or move something else off my plate?"
   :::
   ```
7. **Normalising, with real numbers only**: where research or an agency gives a figure for how common something is, give it with its source ("You're not the only one: ..."). Never invent or round a statistic you haven't checked.
8. **A recall moment**, `::: sort`, near the end: a one-line heading line above it ("Cover the page and answer first"), then 3 or 4 lines in this form, shuffled out of reading order: `- Question? || Answer.` (retrieval practice).
9. **`::: bridge book:slug`** where another book truly serves this reader (one or two sentences, link inside): The Weighing `/scale/...`, The Long After `/longafter/...`, The Repair `/repair/...`, The Loop `/loop/...`, The Fracture `/fracture/...`, The Fractal `/fractal/...`, The Silence `/silence/...`, The Slow Take `/slowtake/...`. Only link pages that exist (`ls library/<book>/`). At most one bridge per chapter, and not in every chapter.
10. **`::: try <label>`** near the end: one physical step, 3 minutes or less, written as an if-then plan where it fits ("If your manager calls a 'quick chat' with no agenda, then reply by email: ..."). Never a reflection prompt.
11. **A handoff line** after the try block: one friendly sentence with a `ch:` link to the chapter that naturally comes next for this reader.
12. **`## Sources`** last: every fact, law, number, study and agency you rely on, one per line, `- Author or agency, *Title* (year). Publisher or site. https://...` Prefer primary and official sources (dol.gov, eeoc.gov, nlrb.gov, osha.gov, congress.gov, ecfr.gov, a state labour department, the court opinion, the original study). At least two entries per chapter.

Other blocks you may use: `::: sheet` (a printable list: documentation log, agency map, 90-day plan); `::: ask` (one question the reader asks themselves). Keep blocks rare enough to stay special.

## 4. Law and facts (hard rules)

1. **US only, and every legal line names its place**: "federal law", "under the FLSA", "in most states", "in California". Naming the place once in a section (its heading or first lines) covers the rest of that section; don't repeat "under federal law" in every sentence. If a rule depends on the state and you can't list them, say so and send the reader to [Where to check](ch:where-to-check). The audit fails any legal sentence with no place.
2. **Verify every legal claim and every number on the official source today**, with WebSearch and WebFetch. Note the thresholds (employee counts, days, dollar amounts) exactly as the source gives them. Rules that changed in 2023-2025 (non-competes and the FTC rule, NLRB decisions, the overtime salary threshold, the contractor test, captive-audience meetings, severance confidentiality) must say "as of December 2026" or equivalent and come from the current official page.
3. **Never invent** a fact, statistic, case, quote, study, hotline or URL. If you can't verify something, leave it out, or say plainly that it varies, and add a line to `content/atwill-v2/FACTS-TO-CHECK.md` (append under a heading with your file name).
4. **Not legal advice**: say "this is general information" once where it matters (Part V), not in every chapter; point to free help (ch:legal-advice-with-no-money) where a reader needs a lawyer.
5. **Credits**: name who coined a named idea at its first use in your chapter ("burnout, the term psychologist Herbert Freudenberger used in 1974 and Christina Maslach later measured"), with a Sources entry. Append each term, its originator and year to `content/atwill-v2/TERMS-NOTES.md` under your file name.
6. **Safety lines, word for word** whenever they appear:
   - Danger now: "If you're in danger right now, call 911."
   - Crisis: "If work has you thinking about not being here, call or text 988 (the 988 Suicide & Crisis Lifeline)."
   - Heavy chapters link to [If you're not safe at work](ch:if-youre-not-safe-at-work).

## 5. Links

- Keep every existing `ch:` link target from the old text, and add links freely to any chapter in `plan.json`, written or not.
- Decoder links use the Decoder's own page names: `[Moving Goalposts](/playbook/moving-goalposts)`; check the page exists (`ls instruments/playbook/site/<slug>.html`). Use the chapter's `decoder` pages from plan.json and any others that truly fit. Aim for 1-3 Decoder links per chapter in Parts II-IV.
- The audit fails any link that doesn't resolve.

## 6. Mistakes from earlier books that must not repeat

- **Repeated jokes and refrains** (The Long After repeated one joke 9 times; a safety refrain appeared in 47 of 59 Weighing chapters). Before you finish, grep the already-written files for your light lines and stock sentences; never reuse one.
- **"X, not Y" memory lines and lesson-stating endings** (owner, Weighing). End sections on a fact, a step or a scene beat.
- **Same opening shape in a row**, and **"Here's the thing"** used more than once in the book.
- **One term, one meaning** (Weighing used "dial" for two things). If you introduce a term, keep it.
- **Place-less legal claims** (every earlier book). Covered by §4.
- **Uncredited coined terms** (owner, December). Covered by §4.5.
- **Scenes all about one kind of worker or one gender.** Spread them.
- **AI-sounding prose.** Follow `no-ai-slop`: no binary "it's not X, it's Y" reveals, no "no X, no Y, no Z" lists, no colon reveals, no fake-profound kickers, no trailing -ing clauses, no stacked rhetorical questions, at most 3 dashes per 1,000 words (use commas, full stops or brackets). Banned words the audit catches include delve, navigate, journey, empower, crucial, landscape, robust, holistic, seamless, tapestry, testament, unlock, leverage.

## 7. Length

No word target. Cover each chapter's questions from the outline fully and stop. A typical chapter lands between 900 and 1,800 words; a legal chapter with several rules may run longer, a short myth-buster shorter. Rewrite existing chapters freely (keep their good lines and their stance), and write new chapters from the outline.

## 8. Checks before you hand back (must pass)

```
python3 scripts/book/remake-audit.py atwill <your-file-stem>      # 0 failing
python3 scripts/book/remake-audit.py atwill --all --written | grep -E "REPEAT|repeat" | head    # none of yours
```
Edit only your file, plus appends to `FACTS-TO-CHECK.md` and `TERMS-NOTES.md`. Don't build, commit, push or deploy.

Report back in under 350 words: chapters done with word counts; every fact you verified that a reader will act on (one line each, with the source); anything left in FACTS-TO-CHECK; proposed second keywords per chapter (2-3 real search phrases each); the audit results; two short samples (one light moment, one if-then step).
