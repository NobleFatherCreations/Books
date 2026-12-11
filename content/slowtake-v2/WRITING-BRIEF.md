# The Slow Take v5: writing brief (binding for every writing pass)

The owner's words, 2026-12-10 (the delegation behind every ST decision): *"Make all decisions optimally, audit and steelman your outputs, ensure mistakes from previous book builds are not repeated - and show me you have made this as best as you can, seo optimizes and writing quality top notch and no ai slop and sourced fully."* The book-specific decisions are ST1-ST7 in `docs/REMAKES-DECISION-LOG.md` (ST6, the scene label, is still open; see §3.5).

You are writing one source file (`content/slowtake-v2/NN-*.md`, six chapters at most) of *The Slow Take*, a free book for US adult children worried that an older parent is being financially exploited, by a stranger, a relative, a caregiver, a new friend or a professional. Read this brief fully, then `EXPANSION-OUTLINE.md` (your chapters' lines, section A on the psychology, section B on chapter shape), `COVERAGE-MAP.md` (your chapters' topics and the search questions), your chapters in `plan.json` (keyword, Decoder pages, heavy), `.claude/skills/no-ai-slop/SKILL.md`, and the previous file if one is already written (for continuity). Quality and shape models: `what-at-will-actually-means` in `content/atwill-v2/01-i-a.md` (clean, sourced, grade 6-7, short sections) and `your-detector-has-a-history` in `content/scale-v2/02-ii-a.md` (depth and structure). Match their depth and concreteness, not their voice. Once the pilot (02-ii-a) is accepted, it becomes the bar and this brief gets a "Notes from the pilot" section.

Planning note (10 Dec): this brief and the outline were written without web access. Everything marked "(verify)" here or in the outline is unchecked. Check it on the official source before you use it; if you can't, leave it out or say plainly that it varies, and log it (§4.3).

## 1. The reader and the stance

**The reader.** An adult child, somewhere in the US, who has noticed something about an older parent: a new friend who is always there, a phone call the parent takes in another room, gift cards on the kitchen counter, a will that changed, a sibling who now answers every call. They may be reading on a phone at work, in a parking lot outside the parent's building, from three states away, or standing in the parent's kitchen while a caller is still on the line. They may also be a grandchild, a niece or nephew, a younger sibling, a neighbor, or the older adult themselves. They are afraid of two things at once: that money is being taken, and that they'll humiliate a parent who is fine. Write for all of them; vary parents, names, ages (60s to 90s), races, incomes, health, family shapes and states across scenes.

**The voice (ST1): a steady friend who has been through this with their own parent.** Calm, practical, never alarmist. The friend who sat in the bank with their dad, learned what APS can and can't do the hard way, and won't tell you to panic or to look away. Shown through what the page knows and does, never through invented biography: never invent a personal story or fact about the author.

**The stance, verbatim and load-bearing (ST5): *autonomy is not safety, and safety is not the only value.*** The full argument lives in one chapter, `autonomy-is-not-safety`; the working tools that carry it are the two questions (home: `care-that-became-control`) and the threshold (home: `when-you-have-to-act-against-their-wishes`). Everywhere else:
- **Your parent is an adult in every sentence.** They keep the right to make decisions their family thinks are bad. A bad decision is not evidence of incapacity or of someone else's influence on its own.
- **Age is never incapacity.** The audit fails "senile", "demented", "second childhood", "the elderly can't", "old people are", "too old to understand" and their cousins (see the `flags` in the outline's section E). Use "your parent", "your mom or dad", "older adults". Avoid "the elderly" and "seniors" as labels (warned); use them only inside a quoted search phrase or an official program name.
- **Control language is a warning sign.** "Take control of", "for their own good", "make them", "force them", "put them in a home" are flagged outside the chapters that discuss them. In those chapters, use them only to name what the reader must not slide into.
- **Guardianship is a last resort and is itself abused.** No chapter outside Part X points toward a court without first pointing to less-restrictive-alternatives. Never present guardianship as the fix.
- **No reflexive hedge either.** Don't add "of course, it's their money" to every step. The stance is stated well once, then shown in how the steps are built (they keep the parent deciding wherever possible).
- **No blaming the parent.** Never "fell for", "gullible", "naive", "should have known better". Name the scammer's lever (authority, scarcity, liking, reciprocity) and link the Decoder. Scams work on clever, careful people because they are built to.

**The ledger (required by ST5).** Part XI holds the self-audit, `am-i-the-one-benefiting`. In the chapters the outline marks **ledger** (eight at most), one sentence points there, worded freshly each time, where the reader gains power over the parent's money or access. Don't add the pointer anywhere else.

**Parents.** Scenes name the parent. Across the book: mothers and fathers about equally; at least one in five scenes with a parent in a couple; widowed, divorced, never-married and remarried parents; at least one LGBTQ+ older parent outside a chapter about it; parents with and without memory problems; rich, middle-income and poor; city, suburb, small town, rural, tribal land. **At least three scenes where the worry turns out to be wrong, or the cause is exhaustion rather than malice.** The parent's age or sex is never the point of a scene.

## 2. The voice, in practice

- Second person to the reader, contractions, short sentences, everyday words. "Here's what helps" beats "The following steps may be beneficial."
- Concrete over abstract: the Target gift cards in her purse, the remote-access window still open on his laptop, the bank's hold music, the caregiver's cousin who now "helps with the bills", the statement your dad hides under the placemat, the quitclaim deed at the county recorder's office.
- **Humour (ST1):** at most a dry line about the absurd outside world (the form that wants a fax, the bank's four transfers between departments, the brother-in-law's investment tip) where it helps a point land. **Never** about the parent, about a loss, about memory or dementia, in a heavy chapter, in Part VI (your parent's side) or Part XI (the ledger). Zero is the default.
- People's own words: "Mom's not herself", "I don't want to be the bad guy", "my brother says I'm paranoid", "she made me promise not to tell". Legal and clinical words only with a plain gloss on first use.
- No therapist-speak or preaching: no "it's important to", "you've got this", "you are valid", "hold space", "journey", "be gentle with yourself".
- **Options, not orders** (reactance, Brehm; verify): say what each route costs, for the parent and for the reader, and let the reader choose. Never "you must", never "you need to take over".
- **Scripts follow motivational interviewing** (Miller and Rollnick; verify the edition): open questions, reflections, affirming what the parent is doing well, asking permission before giving information ("Can I tell you what worries me?"). Never argue the facts of a scam head on; never "I told you so".
- **US spelling and US words throughout.** The v4 text is British and written for no country; convert everything as you rewrite:

| v4 word | Use |
|---|---|
| GP | doctor, primary care doctor |
| carer | caregiver (paid caregiver, family caregiver) |
| care home | nursing home or assisted living (they are regulated differently; never merge them) |
| safeguarding, safeguarding adults | Adult Protective Services (APS), reporting |
| equity release | reverse mortgage (HECM) |
| pension | retirement income, Social Security, a pension where it really is one |
| solicitor | lawyer, attorney |
| the council, local authority | the county, the Area Agency on Aging |
| behaviour, organise, judgement, favour, recognise, unauthorised, programme | behavior, organize, judgment, favor, recognize, unauthorized, program |

## 2b. Notes from the pilot (02-ii-a, 11 Dec 2026)

Read content/slowtake-v2/02-ii-a.md before you write: it sets the bar. Keep its patterns.
- Each statistic has one home chapter. Elsewhere, link to that chapter instead of repeating the figure.
  - IC3 2025 Internet Crime Report, people 60+: 201,266 complaints, more than $7.7 billion lost, 59% more money than 2024 (home: the-stranger-with-a-script). The FBI press release says losses rose "37%"; that figure is the complaint growth. Use the report's own numbers.
  - FTC 2025, people 60+: more than $3 billion reported (home: the-stranger-with-a-script).
- The IC3 Elder Fraud Report PDF would not fetch; the annual report's 60+ section is the source for now.
- National Elder Fraud Hotline: 1-833-FRAUD-11 (1-833-372-8311), Monday to Friday, 10 a.m. to 6 p.m. Eastern.
- In heavy chapters, put the steps before the explanation.
- List items without a closing period push the reading grade up: end each list item with a period.
- Three near-identical FTC "more likely" lines tripped the 7-word repeat check: vary the wording, or give the line one home.
- Scenes so far (do not reuse these names or towns): Bea and Walter Lindqvist (Bemidji MN), Earl Washington (Dundalk MD), Carol Haskins (Asheville NC), Raymond Begay (Window Rock AZ), Jim O'Rourke (Columbus OH). Keep one scene in five or so where the worry turns out wrong.
- Decoder: "Authority Hijack" and "False Authority" do not mean borrowed authority; use Credential-Costuming for a borrowed title.
- From 01-i: stat homes in why-later-life-is-targeted: the Elder Justice Act definition; SCF 2025 (75+ median net worth $504,900); National Academies (a quarter of people 65+ socially isolated); Sur/DeLiema 2021 on loneliness; Nicholas 2020 (missed bills up to six years before a dementia diagnosis); New York 2011 study (43.9 times underreporting); FTC 2025 cost estimate ($13.3B to $119.5B) and the 4.8% reporting figure. Link there; don't repeat them.
- NCEA's 'solution to and a source of elder abuse' line and GAO-17-33 live in autonomy-is-not-safety; when-guardianship-is-the-abuse links back to that chapter for them. NCEA's 'no proof needed to report' line lives in what-youll-get-wrong-first.
- More scene names and towns taken: Teresa Delgado (Las Cruces NM), Grace Okafor (Sacramento CA), Otis and Lorraine Baptiste (Lafayette LA), Linda Kowalski (Spokane WA).
- From 02-ii-b: stat homes: romance-scams (IC3 2025 60+ romance/confidence 10,188 complaints, $584M; FTC: older adults 48% more likely to report a romance loss); investment-and-crypto-scams (IC3 crypto investment fraud $7.2B, top loss type; 60+ 13,685 complaints, $2.76B; Operation Level Up 78% didn't know; OHCHR 120,000 in Myanmar, 100,000 in Cambodia); when-your-parent-is-asked-to-move-money (money mule definition; FBI 'illegal even if unaware').
- Names taken: Hector Ruiz (Abilene TX), Mae Sorensen (Cedar Rapids IA), Sam and June Kaneshiro (Hilo HI), Nadine Pruitt (Huntington WV). Scammer names used: Elena, Jason, Brian; invented platform GoldFennel.
- From 03-iii: stat homes in family-which-is-most-of-it: NAMRS 2023 (relatives 48.3%, adult children 21.7%), Peterson 2014, Acierno 2010, FinCEN 2024 (80/20 split; adult children nearly 40% of thefts), Jackson and Hafemeister 2011. California Welfare and Institutions Code 15610.43 (isolation) lives in the-isolating-child.
- Names taken: Dee Marchetti (Scranton PA), Leonard Fife and Tomás Ortega (Billings MT), Patty Greer (Dothan AL), Henry Liu (Flushing NY), George Abernathy (Boise ID), Marjorie and Roy Kessler (Wichita KS). First names used: Angela, Owen, Jerome, Darlene, Wendy, David, Keisha, Rosa, Lisa, Roy.
- From 04-iv: stat homes: the-carer (BLS home health aide pay $17.21 an hour, May 2025); when-its-exhaustion-rather-than-malice (AARP/NAC 2025: 63 million family caregivers); neglect-which-is-harder-to-see (NAMRS FFY2023: self-neglect 65%, 197,956 of 303,338 victims; neglect 13%; the Elder Justice Act neglect definition); the-institution (GAO-26-107884: assisted living is state-regulated; 42 CFR 483.15 and 483.70(m)).
- Names taken: Dolores Whitfield (Tucson AZ, caregiver Bernadette), Frankie Dumont and Ilse (Burlington VT), Ernest Boateng (Columbia SC), Irene Szabo (Hazard KY), Gene and Beverly Holloway (Tulsa OK), Thanh Nguyen (Garden Grove CA).
- The §9 grep for 'carer' also matches the slug the-carer; ignore that hit. Write 'caregiver' in prose.
- From 05-v-a: homes: undue-influence (definition; California WIC 15610.70; Sitkoff on freedom of disposition; Louisiana forced heirs; Maine's 60+/10% presumption; California Probate Code 21380/21384; Blum's IDEAL); the-will-that-changed (will-contest deadlines CA 120 days, TX 2 years; Ohio pre-death validation; no-contest clauses FL, CA); property-and-the-deed (FBI deed-fraud PSA I-061626-PSA; county fraud alerts, Cook and Pima; California's attorney's-fees rule for financial abuse).
- Names taken: Miriam Feld (Cherry Hill NJ), Delbert Hanks (Grand Island NE), Evelyn Marsh (Savannah GA), Harold and Pearl Jenkins (Chicago, Chatham).
- The ABA website has been offline since 24 Nov 2026: don't cite ABA pages; log any ABA fact in AUDIT-BACKLOG.md.
- From 05-v-b: homes: gifts-loans-and-the-line-between-them (2026 IRS annual exclusion $19,000, basic exclusion $15 million; Medicaid 60-month look-back and the loan test); pensions-and-equity-release (2026 HECM limit $1,249,125; CFPB 2015 reverse-mortgage ad study).
- Names taken: Gus Pereira (New Bedford MA, aide Renee, daughter Cristina), Alma Fuentes (Milwaukee WI, Victor, Marisol), Wendell and Joyce Tate (Little Rock AR, son Reggie).
- From 06-vi: homes: capacity-and-the-fight-over-it (capacity definition: DOJ 2022 capacity guide; California Probate Code 810/811); when-its-dementia-and-not-a-choice (Gresenz 2024 NY Fed credit problems before diagnosis; Boyle 2019 scam awareness; NIA normal aging vs dementia and treatable causes; Medicare cognitive assessment); the-shame-that-hides-the-loss (FINRA Foundation 2015: 47% blamed themselves, 50% ashamed; FTC 'only person at fault' line; NIMH on asking directly).
- Names taken: Arthur Bell (Bangor ME, Phil, Celeste), Lupe and Frank Castillo (Pueblo CO, Ana), Murray Adler (Erie PA, Stan, Shira), Bettye and Vernon Coleman (Jackson MS).
- From 07-vii-a: homes: documentation (what a record is; recording law: 18 U.S.C. 2511, California Penal Code 632; Stored Communications Act; Illinois camera act); talking-to-your-sibling (HIPAA sharing with family; AARP on mediator fees); a-second-opinion-that-isnt-the-familys (groupthink; ALCA certifications; the 2024 APS rule); talking-to-your-parent-without-taking-their-dignity (motivational interviewing: OARS, the righting reflex; I-messages).
- Don't write 'the approach William Miller and Stephen Rollnick set out' again: it is in five chapters already. Credit motivational interviewing once in talking-to-your-parent-without-taking-their-dignity and link there.
- Names taken: Nilda Rivera (Hartford CT, Yesenia, Esteban), Ike and Pauline Mahoney (Terre Haute IN, Brenda, Kyle), Norma Iverson (Rapid City SD, Lorna, Theo, Curt), Hollis Dorsey (Knoxville TN, Carla, Neil, Sharon, Dwayne, Ms. Avila). Also: Morales, Marla, Dot, Dr. Patel.

## 3. How every chapter is built (the psychology, made visible)

The shape for each chapter is set in the outline (scenario, question, myth, tool); no two chapters in a row open the same way. Each chapter contains:

1. **Header**:
   - `title:` as given in the outline (a retitled chapter keeps its slug).
   - `question:` the question a real person types into search, in their words (start from the outline's Q). Adult children search with "elderly parent", "my mom", "my dad": that wording is fine in the question and the keyword, even though the body says "your parent".
   - `seo:` a page title of 60 characters or fewer that holds the plan keyword.
   - `short:` 40-60 words (the audit allows 35-70) that answer the question plainly, read well quoted alone (search snippets and AI assistants lift this), and contain every content word of the plan keyword.
2. **`::: summary`** first in the body. Heading `## The two-minute version`, then 3 to 5 short lines: the answer, then the one thing to do. In a heavy chapter, the first line is the danger line or the route to [If it's happening right now](ch:if-its-happening-right-now).
3. **Question headings** in the reader's words ("Can the bank stop the transfer?", "What do I say to Mom tonight?"), one idea per section, paragraphs under 60 words (90 is a hard fail). Numbered steps in the order to do them.
4. **A definition home** for the chapter's main idea, where the outline names this chapter as the home: one plain, quotable 40-60 word definition straight under a question heading ("What is undue influence?"). Homes set in the outline include: elder financial exploitation (why-later-life-is-targeted), isolation (isolation-is-the-setup), undue influence, capacity (capacity-and-the-fight-over-it), money mule (when-your-parent-is-asked-to-move-money), the pause rule (the-stranger-with-a-script), the two questions (care-that-became-control), the record (documentation), the threshold (when-you-have-to-act-against-their-wishes), trusted contact person (protections-to-set-up-now), power of attorney and agent (power-of-attorney), representative payee (representative-payee-and-va-fiduciary). Other chapters link to the home rather than define again.
5. **A scene** in most chapters (`::: scene`), opening with the label line exactly as `book.json` `remake.scene_line` gives it (placeholder: `*A made-up family. Close enough to help.*`; the owner picks the final label at content freeze (ST6) and it is replaced everywhere at once). Short, specific, believable; shows the pattern without preaching. No graphic harm, no medical detail beyond what the point needs. Don't end on a line that states the lesson. Never describe a real person or case. **Scam scenes must be safe to print:** no real-looking phone number, website, crypto wallet, account or company; use 555-0100 to 555-0199 numbers and example.com addresses only (verify the reserved ranges), and invented brand names that aren't real firms.
6. **Exact words** where the reader has to say or write something: to the parent, a sibling, the bank's fraud team, APS, a police officer, a caregiver agency. Short, calm, never a threat, safe to be read back to the parent. For something said *to the parent* by a scammer or a person of concern, use the decoder block:
   ```
   ::: decoder
   **They say:** "Don't tell your kids. They'll just try to stop you, and then you'll lose everything."
   **What it's doing:** Cutting your parent off from the people most likely to spot the scam. See [Shared Secret Binding](/playbook/shared-secret-binding).
   **A reply your parent could use:** "I don't make money decisions without talking to my family first." (Then hang up.)
   :::
   ```
7. **Normalising, with checked numbers only**: where research or an agency gives a figure, give it with its definition, year and source ("You're not the only family: in the FBI's 2025 Elder Fraud Report, ..."). Never invent, round or "about" a figure you haven't checked. **The two big data sources disagree because they count different things** (APS-substantiated cases tend to involve family and known people; fraud reports to the FBI and FTC tend to involve strangers): say which one you're quoting and what it counts. On a **contested** chapter (family-which-is-most-of-it, less-restrictive-alternatives, when-guardianship-is-the-abuse), a `::: warn` box near the top says what is argued and by whom, with sources from both sides; no single number defended. Never quote a total dollar figure for "elder fraud" without its source and year; different reports give very different totals.
8. **A recall moment**, `::: sort`, near the end: a heading line above it ("Cover the page and answer first"), then 3 or 4 lines as `- Question? || Answer.`, shuffled out of reading order.
9. **`::: bridge book:slug`** where another book truly serves this reader (one or two sentences, link inside): The Weighing `/scale/...`, The Loop `/loop/...`, The Long After `/longafter/...`, The Repair `/repair/...`, The Fractal `/fractal/...`, At Will `/atwill/...`. Use the outline's bridge or none; at most one per chapter. Only pages that exist today (`ls library/<book>/`): new At Will v5 and Silence v5 pages are not live yet. No `/feminine/` links in this book.
10. **`::: try <label>`** near the end: one physical step, 3 minutes or less, an if-then plan where it fits ("If a caller says it's your grandson in trouble, then hang up and call your grandson's own number."; "Tonight, text your sibling one sentence: 'Can we talk this week about Dad's bills?'"). Never a reflection prompt; thinking exercises go in a `::: sheet` or a section.
11. **A handoff line** after the try block: one plain sentence with a `ch:` link to the chapter that naturally comes next for this reader. Not on the last chapter (what-a-good-arrangement-actually-looks-like).
12. **`## Sources`** last: every fact, law, number, study and agency you rely on, one per line, `- Author or agency, *Title* (year). Publisher or site. https://...` Prefer primary and official sources: justice.gov (the Elder Justice Initiative), ic3.gov, ftc.gov and consumer.ftc.gov, consumerfinance.gov, ssa.gov and oig.ssa.gov, va.gov, finra.org, sec.gov, investor.gov, hud.gov, cms.gov and medicare.gov, acl.gov and eldercare.acl.gov, ecfr.gov, congress.gov, a state legislature or court site, the original study. At least two entries per chapter.

Other blocks: `::: sheet` (printable: the record, the access check, the family meeting agenda, the protections checklist, the call script card), `::: ask` (one question the reader asks themselves). Keep them rare enough to stay special.

## 4. Law and facts (hard rules)

1. **US only, and every legal line names its place**: "under federal law", "in most states" (only with a verified source), "in California", "under the Senior Safe Act", "Social Security's rules". Naming the place once in a section (heading or first lines) covers that section. If a rule depends on the state and you can't list the states from a verified source, say so and link [Where to check the rules in your parent's state](ch:where-to-check). **Which state's law applies is usually the state where the parent lives** (verify per topic); say "the state where your parent lives", not "your state", since many readers live elsewhere. Never list states from memory. The audit fails a legal sentence with no place. The one exception is outside-the-us, which gives lines, not law.
2. **Verify every legal claim and every number on the official source today** (WebSearch and WebFetch where available). Note thresholds (days, dollar amounts, ages, look-back months) exactly as the source gives them. These move and must say "as of December 2026" and come from the current official page: the Senior Safe Act (2018) and what it covers; FINRA Rules 4512 (trusted contact) and 2165 (temporary holds) and current hold lengths; state hold and reporting laws for banks and brokers (many follow the NASAA model act, verify which); Regulation E and whether any authorized-push-payment reimbursement rule exists in the US (as of this planning date there is no general one: verify); the free credit freeze rule (2018); state crypto-kiosk limits; the Medicaid look-back (60 months, verify) and estate recovery; the federal gift-tax annual exclusion for the current year; HECM counseling and non-borrowing spouse rules; nursing-home admission rules (no third-party guarantee as a condition of admission, 42 CFR 483.15; the 2019 arbitration rule; verify both); Social Security representative payee and advance designation rules; the VA fiduciary program; state power-of-attorney law (the Uniform Power of Attorney Act where adopted) and agent accounting duties; state guardianship statutes and the Uniform Guardianship, Conservatorship and Other Protective Arrangements Act (2017) where adopted; supported decision-making statutes (which states, as of December 2026); state laws that bar an abuser from inheriting (e.g. California Probate Code section 259); state elder-abuse civil remedies (e.g. California's Elder Abuse and Dependent Adult Civil Protection Act); state recording-consent rules (one-party and all-party); FMLA coverage for caring for a parent; whether scam losses are tax-deductible in the current year; the federal tax treatment of a family caregiver paid under a personal care agreement.
3. **Never invent** a fact, statistic, case, quote, study, organization, hotline or URL. If you can't verify something, leave it out or say plainly that it varies, and append a line to `content/slowtake-v2/FACTS-TO-CHECK.md` under a heading with your file name (create the file on first use). In particular: there is no single reliable number for "how much elder fraud costs" or "what share is family"; give a named report's figure with what it counts, or explain why it is hard to measure, and move on.
4. **Not legal advice**: Part IX and Part X chapters carry, once each, exactly: "This is general information, not legal advice." Point to [Finding an elder law attorney, including free help](ch:finding-an-elder-law-attorney) where a reader needs one. Outside Parts IX and X, use the line only where a chapter gives a legal rule the reader might act on (Part V and Part VIII often will). Say plainly where a deadline could end a claim (will contests, petitions about an agent, statutes of limitations) and send the reader to check it now.
5. **Who the client is**: an elder-law attorney the reader hires for the parent usually represents the parent, not the family (verify the professional rule); say so wherever you send a reader to a lawyer about the parent's affairs.
6. **Credits**: name who coined or set out a named idea at its first use in your chapter ("motivational interviewing, the approach William Miller and Stephen Rollnick set out", verify), with a Sources entry. Append each term, its originator and year to `content/slowtake-v2/TERMS-NOTES.md` under your file name (create on first use). ST4's sources (Deci and Ryan, Brehm, Miller and Rollnick, Cialdini, Carstensen, Levy, Arkes and Blumer, Zarit, Pearlin, Gollwitzer, Bandura) are credited where the chapter uses them. "Pig butchering" is credited as a translation of a Chinese term used by the scammers themselves (verify), used once per chapter at most, and paired with the fact that many people sending the messages are themselves trafficked (verify the UN and US government reporting).
7. **Labels for people**: behavior, not diagnosis. Never call a sibling, caregiver or new partner a narcissist, a psychopath or a "gold digger"; describe what they did. Dementia language is person-first ("a person living with dementia", "your dad, who has Alzheimer's"); never "dementia patient", "sufferer" or "victim of Alzheimer's" (warned by the audit). A capacity finding belongs to a clinician or a court; the reader observes and records.
8. **Contested topics**: the warn box, both sides sourced, and practical advice written to hold up whichever side is right.

## 5. Safety lines, word for word

Use these exact sentences wherever the service appears. **Every number below is to be verified on the service's official site before freeze**; if a line has changed, fix it here first and tell the coordinator, so every chapter changes together. Where another library book lists the same service, the wording must match it, or the difference must be logged for the owner. Known differences: The Long After's find-help page names 988 as "988 Suicide and Crisis Lifeline" while Silence uses "988 Suicide & Crisis Lifeline" (this book follows Silence until the official name is confirmed and both are aligned, per SI10); Silence's emergency line is "If you're in danger right now, call 911." but this book's reader is usually not the one in danger, so it uses "someone" (deliberate; logged for the owner).

| Service | The exact line | Where it goes |
|---|---|---|
| Emergency | "If someone is in danger right now, call 911." | every heavy chapter's summary; if-its-happening-right-now; neglect-which-is-harder-to-see |
| National Elder Fraud Hotline | "The National Elder Fraud Hotline, run for the US Justice Department: call 1-833-FRAUD-11 (1-833-372-8311)." (verify the number and its hours; say the hours in the chapter if the site gives them) | if-its-happening-right-now, reporting-a-scam, every Part II heavy chapter, when-money-has-already-gone |
| Eldercare Locator | "The Eldercare Locator connects you to local services for older adults, including Adult Protective Services: call 1-800-677-1116." (verify; site eldercare.acl.gov) | where-are-you-right-now, adult-protective-services, when-its-exhaustion-rather-than-malice, following-it, where-to-check |
| Adult Protective Services | "To report to Adult Protective Services, use the national directory at napsa-now.org to find the office for the state where your parent lives." (verify that the directory still lives there; if not, use the Eldercare Locator line alone) | if-its-happening-right-now, adult-protective-services, neglect-which-is-harder-to-see, the-isolating-child |
| FBI IC3 | "Report online fraud to the FBI's Internet Crime Complaint Center at ic3.gov." | reporting-a-scam, the Part II chapters, recovery-scams |
| FTC | "Report scams to the Federal Trade Commission at ReportFraud.ftc.gov." | reporting-a-scam, how-scammers-get-paid, the-government-impostor |
| Identity theft | "Report identity theft and get a recovery plan at IdentityTheft.gov." | what-to-freeze-first, tech-support-and-the-bank-impostor |
| 988 | "If you're thinking about not being here, call or text 988 (the 988 Suicide & Crisis Lifeline)." Adapt only the pronoun-free framing when it is the parent at risk: put it after a sentence such as "If your parent says they don't want to go on, stay with them and call or text 988 together." | the-shame-that-hides-the-loss, when-money-has-already-gone, if-its-happening-right-now, looking-after-yourself-in-this |
| Veterans | "Veterans and service members can call 988 and press 1, or text 838255." | representative-payee-and-va-fiduciary, looking-after-yourself-in-this (where the reader or parent is a veteran) |
| National Domestic Violence Hotline | "The National Domestic Violence Hotline: call 1-800-799-7233 or text START to 88788." | the-spouse-when-its-always-been-like-this, if-its-happening-right-now |
| FINRA Senior Helpline (verified, 02-ii-b) | "The FINRA Securities Helpline for Seniors: call 844-574-3577 (844-57-HELPS), Monday to Friday, 9 a.m. to 5 p.m. Eastern." | investment-and-crypto-scams, the-professional |
| AARP Fraud Watch (verified, 02-ii-b) | "The AARP Fraud Watch Network Helpline: call 877-908-3360, Monday to Friday, 8 a.m. to 8 p.m. Eastern." | where a family wants a trained volunteer to talk to |
| Do Not Call Registry (verified, 02-ii-b) | "Register a phone number on the National Do Not Call Registry at donotcall.gov or by calling 1-888-382-1222 (TTY 1-866-290-4236)." | the-phone-that-rings-at-the-same-time-every-day, protections-to-set-up-now |
| Alzheimer's Association (verified, 03-iii) | "The Alzheimer's Association 24/7 Helpline: call 1-800-272-3900." | when-its-dementia-and-not-a-choice, capacity-and-the-fight-over-it, looking-after-yourself-in-this |
| Long-term care ombudsman (verified, 04-iv) | "To reach the long-term care ombudsman for a nursing home or assisted living, find the local program at theconsumervoice.org/get_help or call the Eldercare Locator at 1-800-677-1116." | the-institution, care-home-complaints |
| VA Caregiver Support Line (verified, 04-iv) | "The VA Caregiver Support Line can help: call 1-855-260-3274, Monday to Friday, 8 a.m. to 8 p.m. Eastern." | when-its-exhaustion-rather-than-malice, representative-payee-and-va-fiduciary, looking-after-yourself-in-this |
| HUD reverse mortgage counseling (verified, 05-v-b) | "To find a HUD-approved reverse mortgage counselor, call 1-800-569-4287." | pensions-and-equity-release, protections-to-set-up-now |
| CFPB complaints (verified, 05-v-b) | "Complain about a bank, lender or other financial company to the Consumer Financial Protection Bureau at consumerfinance.gov/complaint or by calling 855-411-2372." | banks, reporting-a-scam, when-money-has-already-gone |
| Not legal advice | "This is general information, not legal advice." | once in every Part IX and Part X chapter |

Specialist lines (verify each number and wording on its official site, add the exact line to this table in your report, and use only that wording): the AARP Fraud Watch Network Helpline (877-908-3360, verify), the FINRA Securities Helpline for Seniors (844-574-3577, verify), the Senior Medicare Patrol (877-808-2468, verify), the Social Security Inspector General (oig.ssa.gov), the US Postal Inspection Service (for mail scams and cash couriers, verify), the National Do Not Call Registry (1-888-382-1222 and donotcall.gov, verify), the long-term care ombudsman (through the Eldercare Locator or the National Consumer Voice directory, verify), state attorney general consumer and elder units (through where-to-check, never a list from memory). Deaf and hard-of-hearing callers and outside-the-US lines: verify and add to the table in your report.

Rules:
- Heavy chapters link to [If it's happening right now](ch:if-its-happening-right-now).
- One wording per service, book-wide (the audit checks). The lines above are in the outline's `repeat_ok` list in lower case; if you change one here, the coordinator changes it there too.
- **Suicide and self-harm, safe messaging**: after a large loss some older adults talk about not wanting to go on. No method or means detail; pair any risk mention with what helps and the 988 line; never present suicide as a response to the loss. Check the current US safe-messaging recommendations (verify, for example the guidance at reportingonsuicide.org) and follow them.
- **Never tell a reader to confront a scammer, a courier or a person they fear**, to go alone to take back money or property, or to trick a scammer. A courier coming for cash goes to the police.

## 6. Links

- Keep every existing `ch:` target's meaning, but **replace chapter-number references** with real links; parts have moved and numbers now lie. The v4 text has about 20 of them, including three that point at nothing: "chapter forty-one's free legal advice routes" (use [Finding an elder law attorney, including free help](ch:finding-an-elder-law-attorney)), "the true part" logic in romance-later (no such page: drop it or explain it in place), "the library's naming test" (use `/scale/the-naming-test`), and "The Weighing's standard" in am-i-the-one-benefiting (use the outline's bridge).
- Decoder links use the Decoder's own page names: `[Shared Secret Binding](/playbook/shared-secret-binding)`. Check the page exists (`ls instruments/playbook/site/<slug>.html`). Use the outline's Decoder list and any others that truly fit; aim for 1-3 Decoder links per chapter in Parts II-VIII. Pages starting `route-` are routes: fine in text, but report them separately (they don't go in plan.json's `decoder` field).
- Use [Gaslighting](/playbook/gaslighting) only for someone deliberately exploiting a parent's memory gaps; never for a parent's own forgetfulness, and never in a way that implies dementia is someone's doing.
- The audit fails any link that doesn't resolve.

## 7. Mistakes from earlier books that must not repeat

- **Repeated jokes and refrains** (The Long After: one joke 9 times; The Weighing: a safety refrain in 47 of 59 chapters). Before you finish, grep the written files for your stock sentences and your ledger pointer; never reuse one. The safety lines in §5 are the only sentences allowed to repeat. The pause rule, the two questions, the record and the threshold are **named and linked** in other chapters, never restated in full.
- **"X, not Y" memory lines and lesson-stating endings** (owner). End sections on a fact, a step or a scene beat. The v4 text leans on `::: pull` aphorisms ("Asking is not an accusation", "Extends, never transfers"): keep at most one per chapter, and only where it's the chapter's spine.
- **Same opening shape in a row** (36 of 45 v4 chapters open with an explainer). Follow the outline's shapes; "Here's the thing" at most once in the book.
- **One term, one meaning** (Weighing used "dial" for two things). Here: "capacity" (a decision-specific ability) versus "competency" (a court's finding where a state uses that word); "guardian" and "conservator" as each state uses them, never swapped; "power of attorney" for the document, "agent" for the person; "exploitation" in the federal sense, "scam" or "fraud" for a stranger's scheme, "abuse" as the umbrella; "caregiver", never "carer"; "nursing home" and "assisted living", never "care home"; "trusted contact person" only in the FINRA sense.
- **Place-less legal claims** (every earlier book; 3 in the v4 text). Covered by §4.
- **Uncredited coined terms** (owner, December). Covered by §4.6.
- **Scenes all of one kind** (Weighing). Covered by §1 Parents.
- **Unsourced claims stated as fact**: the v4 says "most is family" with no source; the contested chapter replaces it (and the audit fails the claim elsewhere).
- **Duplicated text**: capacity-assessments repeats a paragraph; delete the repeat.
- **The banned shapes the audit catches**: "it's not about X, it's about Y", "not just X but Y", plus the `no-ai-slop` list: no binary reveals, no "no X, no Y, no Z" lists, no colon reveals, no fake-profound kickers, no trailing -ing clauses, no stacked rhetorical questions, at most 3 dashes per 1,000 words, no exclamation marks outside a quoted script. Banned words include delve, navigate, journey, empower, crucial, landscape, robust, holistic, seamless, tapestry, testament, unlock, leverage.

## 8. Length

No word target (ST3: full coverage). Cover each chapter's questions from the outline fully and stop. A typical chapter lands between 900 and 1,800 words; a Part V, IX or X legal chapter may run longer; a heavy chapter puts its steps first and stays as short as its job allows. The v4 book averages about 220 words a chapter and is often right: keep its good lines and its stance, and deepen it.

## 9. Checks before you hand back (must pass)

Once the coordinator has applied the outline's `remake` block to `book.json` and rebuilt `plan.json` to the outline:
```
python3 scripts/book/remake-audit.py slowtake <your-file-stem>      # 0 failing; read every warning
python3 scripts/book/remake-audit.py slowtake --all --written | grep -E "REPEAT|repeat" | head    # none of yours
grep -nE "chapter (one|two|three|four|five|six|seven|eight|nine|ten|[a-z]+-[a-z]+)|movement (one|two|three|four|five|six|seven)" content/slowtake-v2/<your-file>.md   # none
grep -nE "\bGP\b|carer|care home|safeguarding|equity release|solicitor|organis|behaviour|judgement|favour|recognis|unauthoris|programme" content/slowtake-v2/<your-file>.md   # none
grep -nE "[0-9]{3}-[0-9]{3}-[0-9]{4}" content/slowtake-v2/<your-file>.md   # only §5 lines and 555-01xx scene numbers
```
Edit only your file, plus appends to `FACTS-TO-CHECK.md` and `TERMS-NOTES.md`. Don't build, commit, push or deploy.

## 10. Report back (under 350 words)

- Chapters done, with word counts.
- Every fact a reader will act on (law, deadline, number, helpline), one line each with its official source.
- What you left in FACTS-TO-CHECK, and any safety line you'd add or change in §5.
- Proposed second keywords per chapter (2-3 real search phrases each).
- Audit results, and every stance flag (age, control language, blaming) you hit and how you reworded it.
- Scene tally: parent's sex, age range, couple or single, setting, and whether the worry was right, for each scene you wrote.
- Two short samples: one if-then step and the first three lines of one scene.
