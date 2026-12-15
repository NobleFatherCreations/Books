# The Loop v5: writing brief (binding for every writing pass)

The owner's words, 2026-12-10, verbatim from `docs/REMAKES-DECISION-LOG.md` (the delegation behind every LO decision): *"Make all decisions optimally, audit and steelman hour outputs, ensure mistakes from previous book builds are not repeated - and show me you have made this as best as you can , seo optimizes and writing quality top notch and no ai slop and sourced fully - all of it."* The book-specific decisions are LO1-LO11 in that log. LO6, the scene label, is settled: *Invented person. Real mechanics.*

You are writing one source file (`content/loop-v2/NN-*.md`, six chapters at most) of *The Loop*, a free book for US readers about the machine that learns you: recommendation and ranking systems, engagement design, the ad and data economy, dark patterns, AI chatbots and feeds, and what a person can do about all of it. Read this brief fully, then `EXPANSION-OUTLINE.md` (your chapters' lines; section A on the psychology; section B on chapter shape and the named tools), `COVERAGE-MAP.md` (your chapters' topics, the search questions, and section 19 on what the v4 text gets wrong), your chapters in `plan.json` (keyword, Decoder pages, heavy), `.claude/skills/no-ai-slop/SKILL.md`, and the previous file if one is already written (for continuity). Quality and shape models: `what-at-will-actually-means` in `content/atwill-v2/01-i-a.md` (clean, sourced, short sections) and `your-detector-has-a-history` in `content/scale-v2/02-ii-a.md` (depth and structure). **Voice model: the v4 `nobody-designed-this` in `content/loop-v2/01-i.md`.** Match the models' depth and concreteness and the v4 chapter's precision; don't copy their voices. Once the pilot (01-i) is accepted, it becomes the bar and this brief gets a "Notes from the pilot" section.

Planning note (10 Dec): this brief and the outline were written without web access. Everything marked "(verify)" here or in the outline is unchecked. This subject moves monthly: a law, a setting path, a court ruling or a product can change between planning and writing. Check each item on the official or primary source before you use it; if you can't, leave it out or say plainly that it varies, and log it (§4.3).

## 1. The reader and the stance

**The reader.** A US adult (and sometimes a teenager) who has noticed the machine working on them or on someone they love: the urge to check, the feed that seems to know too much, the subscription that won't cancel, the betting app's 11 p.m. push notification, the teenager who goes quiet, the parent who now sends videos about a plot, the friend who talks to a chatbot more than to anyone. They read on the device they're reading about, in a spare minute or at 1 a.m. Some build these systems for a living and will notice any error. Some arrive frightened because something is happening right now. Vary ages, incomes, races, places, jobs and family shapes across scenes; include people who use the machine well.

**The voice (LO1): the clear-headed engineer friend.** Explains how the machine works without panic and without hype; respects the reader's intelligence; **never moralises about screen time.** The friend who knows what a ranking function is, has seen an A/B test dashboard, and still uses a phone, and who will tell you plainly what is known, what is guessed and what you can change tonight. Keep the v4 book's essayistic precision (its exact sentences, its dry humour about the industry, its honesty about what's contested) while bringing every chapter to reading grade 10 or below (9 in Part VIII; 8 in Start). Show the friend through what the page knows and does; never invent a biography, a job or a personal story for the author.

**The stance, verbatim and load-bearing (LO5):** *no streaks, no progress bar, no completion percentage, no badges, no stored reading position, nothing stored.* The book refuses its subject's tools. The full reason lives in `manufactured-obligation`; the honest statement of what the book stores (nothing) and what the site counts (visits, through the Cloudflare Web Analytics beacon) lives in `how-to-use-this-book`. Everywhere else:
- **The mechanics are your subject, never your technique.** No cliffhangers, no "keep reading to find out", no "you won't believe", no surprise payoffs, no "N of 74", "chapters left" or "you're halfway", no "share this chapter", no "come back tomorrow". The audit fails these outside the chapters that describe them.
- **No pop-neuroscience.** "Dopamine hit", "dopamine detox", "rewires your brain", "hijacks your brain" fail outside `is-it-addiction` (which examines them) and the back pages. Describe the behaviour and what the research shows instead.
- **No moral panic.** "Rotting your brain", "brain rot", "digital heroin", "digital crack", "screen zombies", "destroyed a generation", "phones are the new cigarettes" fail outside the chapters that examine the panic (`what-the-research-shows-about-teens`, `is-it-addiction`, the back pages).
- **"Addiction" is a question, not a diagnosis.** "Addicted to her phone", "phone addicts", "social media addiction is" warn. Say "compulsive use" or "problematic use", or link [Is it addiction?](ch:is-it-addiction). A person may use the word about themselves in a quote.
- **Threat plus efficacy (LO4).** Never describe a mechanic, a harm or a risk without a step the reader can take, in the same chapter and ideally the same section. A section that only warns is unfinished.
- **No blaming the user, and no letting the company off either.** Never "no self-control", "just put it down", "lazy". Name the design. And where a person or a company chose the target, read the research or ignored it, say so with a source: "nobody designed this" means no villain is needed for the result, not that no one is responsible.
- **Contested means contested.** On the eight contested chapters (the outline's list), the `::: warn` box near the top says what is argued and by whom, with sources from both sides, and the practical advice holds up whichever side is right. Outside those chapters, never state a contested claim as settled ("social media causes depression", "YouTube radicalizes people"); the audit fails it.

**The named tools (one home each, then linked by name):** the money question (`what-it-optimises-for`), the one-second test (`dark-patterns-the-interface-as-adversary`), the spread check (`outrage-as-fuel`), the edited source (`ranking-is-an-argument`), the interval test (`the-manufactured-want`), the shape test (`the-pipeline`), the instead-of question (`synthetic-intimacy`). Define a tool only in its home; elsewhere name it and link it. "Nobody designed this" as a callback appears in at most eight chapters across the book, each worded differently; check the written files before you use it.

## 2. The voice, in practice

- Second person, contractions, short sentences, everyday words. Technical words only with a plain gloss on first use ("a ranking function, the formula that scores each post").
- Concrete over abstract: the red badge with the number 3, the "Are you sure? You'll lose your 212-day streak" screen, the parlay builder, the cancel page that's four menus deep, the For You page after three sad videos, the chatbot that says "That's such a great insight".
- **Describe platforms by what they do, dated.** "As of December 2026, Instagram's settings include..." Interfaces change; a step that doesn't match what the reader sees costs the book its trust. Where you can't verify a menu path, describe what to look for instead.
- **Humour:** the v4 book's dry humour about the industry stays where it lands a point. **Never** about the reader's own use, about a teenager, about a loss, about gambling losses, or in a heavy chapter. Zero is fine.
- No therapist-speak or preaching: no "it's important to", "you've got this", "be mindful", "digital wellbeing journey", "take back control of your life".
- **Options, not orders** (reactance, Brehm; verify): say what each setting or step costs (some friction, a missed message, a less useful feed) and let the reader choose. Never a screen-time target. Never "you should delete".
- **Parents and teenagers:** speak to the parent as an adult with a hard job and to the teen as a person, never as a problem. Part VIII and the sextortion and self-harm chapters include lines written straight to a teenager.
- **US spelling and US words throughout.** The v4 text is British and written for no country; convert as you rewrite. Slugs stay as they are (three use British spelling and are live addresses).

| v4 word | Use |
|---|---|
| optimise, optimisation, optimised | optimize, optimization, optimized |
| behaviour, organise, recognise, colour, favour, programme, centre, analyse | behavior, organize, recognize, color, favor, program, center, analyze |
| rota | schedule |
| redundancy, made redundant | layoff, laid off |
| postcode | ZIP code |
| basket (shopping) | cart |
| fortnight | two weeks |
| mobile | phone |
| GP | doctor |
| "in many jurisdictions", "most countries", "several jurisdictions" | the named places (see §4.1) |
| "this library", "in this house" | at most one mention per chapter, and only where it helps; prefer naming the book |
| "the Codex" | *The Sacred Divide* (owner's rule) |
| "*Sovereign*" | *The Sovereign Divine Feminine*; no `/feminine/` links unless the owner says so |

## 2b. Notes from the pilot (01-i, accepted 12 Dec 2026)

The pilot is the bar: `content/loop-v2/01-i.md`. Read at least `how-a-feed-decides` and `what-it-optimises-for` before writing. What it settled for every later file:
- **Definition homes now written** (link, never redefine): recommendation system and ranking function (how-a-feed-decides); proxy, Goodhart's law (Goodhart 1975, Strathern's 1997 wording) and the money question (what-it-optimises-for); enshittification (Doctorow 2022, in the-eight-stages-ported); specification gaming and A/B testing (nobody-designed-this).
- **Stat homes taken** (state once there, elsewhere link): Instagram feed's ~700 candidates and ~500 scored, YouTube's 70% drop on borderline videos, Section 230 and *Anderson v. TikTok* / *M.P. v. Meta* (how-a-feed-decides); Allcott, Gentzkow and Song's self-control experiment (you-are-reading-this-on-it); Kohavi's experiment counts and the Bing headline test, the Haugen documents and Meta's reply (nobody-designed-this); Youyou-Kosinski-Stillwell likes and Matz 2017 (the-asymmetry); YouTube's 2012 watch-time switch, Bursztyn et al. 2025 product market trap, Meta's Q3 2026 ad revenue (what-it-optimises-for). Facts and URLs are in FACTS-TO-CHECK.md under 01-i.
- **Names and places taken:** Terrence (58, trucker, near Amarillo), Renata (29, product analyst, Columbus), Gloria (67, retired mail carrier, Dayton), Keisha (36, pharmacy tech, Baltimore), Tomás (31, yarn seller, Albuquerque). Pick other names, towns and jobs.
- **Settings are described as the companies' own descriptions, dated, with the cost of each control** ("A reset throws out the good recommendations along with the bad"). Where a menu path couldn't be checked, the pilot says what to search for in the app's help pages; do the same.
- **The recall heading** "Cover the page and answer first" is allowed to repeat (added to repeat_ok).
- **"Nobody designed this" callbacks:** the pilot uses 2 of the book's 8. The v4 lines in 02-ii-b, 11-xi and 12-back are to be rewritten; keep the total at 8 or fewer.
- **The Fractal's scope is "thirty systems"** (not v4's "twenty-nine").
- **Not yet verified anywhere** (try again if your chapter needs it, or leave out): Pew's "almost constantly" online share; phone notification menu paths; Meta's off-Facebook activity path; v4's "day-seven retention" and "hundreds of times a day" claims.
- Names taken by 02-ii-a: Marisol (24, nursing assistant, Tucson), Owen (52, band director, Knoxville), Lakshmi (47, salon owner, Raleigh), Ray (50, HVAC installer, Spokane) and daughter Kayla, Hannah (34, science teacher, Boise).
- Infinite scroll's credit is disputed (Raskin is often credited; Hugh Williams' Microsoft team built a version in 2005): variable-reward/the-removal-of-stopping-cues say so; don't credit one person elsewhere.
- The book's own no-streaks stance lives in manufactured-obligation; the visit-counter statement lives in how-to-use-this-book.
- Spelling-grep false positives: 'analysts' and the EU 'programme' in an official title are fine.
- Names taken by 02-ii-b: Darnell (41, bus driver, Milwaukee), Joel (38, electrician, Pittsburgh), Bernadette (63, church bookkeeper, Shreveport).
- The three tools defined in 02-ii-b (spread check, edited source, one-second test) are named and linked elsewhere, never restated. 'No villain' callbacks used so far: 3 of 8 (one in outrage-as-fuel, worded without the grep words).
- Click-to-cancel as of December 2026: vacated by the Eighth Circuit in 2025; FTC reinstated its older negative-option rule Feb 12 2026 and took comment in March 2026; no new rule proposed. Home: subscription-traps-and-click-to-cancel; link it, don't restate.
- Web search may be exhausted for your session; fetch official pages directly, and never write from memory.
- Names taken by 03-iii-a: Wes (45, auto-detailer, wife Tasha, Wichita), Danielle (27, dental hygienist, Fresno), Curtis (44, wrestling coach, Lincoln), Yolanda (58, school-bus dispatcher, Tulsa).
- data-brokers is the definition home for 'data broker' (state-law sense) and holds the state registry facts; getting-off-data-broker-lists gives the steps. what-it-knows-and-what-it-infers is home to tracking pixels and the 'is my phone listening' question.
- Names taken by 03-iii-b: Victor (70, retired machinist, Allentown), Ana (41, vet-clinic front desk, Grand Rapids) and coworker Pete, Mai (37, sewing-machine repairer, Portland ME).
- Surveillance pricing (FTC 2025 study, state laws) lives in the-desperation-premium; creator payouts and platform fees in where-the-money-actually-goes. Link, don't restate.
- Problem gambling helpline is 1-800-MY-RESET (1-800-697-3738), see §5; 1-800-GAMBLER is explained once in sports-betting-in-your-pocket. Never print the old line as the national helpline.
- Names taken by 04-iv-a: Rosa (46, order picker, Ontario CA), Marcus (27, forklift driver, Paterson NJ).
- The Part IV 'Four products, one shape' compare table is in prediction-markets-and-sweepstakes-casinos; don't add a second.
- Names taken by 04-iv-b: Delia (court stenographer, Sacramento), Sione (line cook, Salt Lake City), Corinne (respiratory therapist, divorced, Rapid City).
- The interval test is defined in the-manufactured-want; BNPL facts (CFPB rule and its withdrawal, NY law) live in buy-now-pay-later; the Match/FTC settlement lives in optimised-against-your-success.
- Names taken by 05-v-a: Gabriel (49, hardware store, Billings), Imani (30, court interpreter, Durham), Earl (66, retired dairy farmer near Eau Claire) and his sister in Chippewa Falls, Lorena (42, hotel housekeeping supervisor, El Paso) and son Mateo (16).
- The shape test is defined in the-pipeline; the 2023 Meta-academic election studies and their critiques live in the-bubble-honestly and politics-honestly; the FBI's 2025 violent-online-networks warning lives in the-pipeline. Link them.
- The v4 Part V compare table was dropped (Part IV has the book's table).
- Names taken by 05-v-b: Neil (61, retired firefighter, Scranton), Pauline (71, retired librarian, Cedar Rapids) and grandson Eli, Ngozi (45, accountant, Houston).
- The liar's dividend (Chesney and Citron) is defined in synthetic-evidence; lateral reading and SIFT live in checking-before-you-share; the TAKE IT DOWN Act's removal rules live in synthetic-evidence (sextortion-and-image-threats links it).
- Names taken by 06-vi: Walt (69, widowed pipefitter, Duluth), Dwayne (46, barbecue food truck, Louisville), Phil (48, delivery driver, Des Moines) and daughter June (14), Carmen (38, school payroll, San Antonio).
- The instead-of question is defined in synthetic-intimacy; sycophancy in the-chatbot-that-agrees-with-you; chatbot lawsuits (Garcia, Raine), California SB 243, New York's companion law and Common Sense Media's 2025 teen survey live in the-chatbot-at-2am. OpenAI's Sora app was discontinued April 26 2026.
- Don't open your first ::: sort question with 'What did' (7-word run with the heading across chapters).
- Names taken by 07-vii-a: Alejandro (26, apprentice plumber, Reno), Denise (51, hospital unit clerk, Toledo) and grandson Jaylen (15), Kenji (35, claims adjuster, Sioux Falls) and daughter Hana (8), Gwen (47, roofing office, Lubbock) and son Cody.
- 'Nobody designed this' callbacks: about 7 chapters already carry one (some reworded). Files 07-vii-b to 10-x use none; 11-xi and 12-back may keep one between them.
- UK: Ofcom notes regulations laid 8 Dec 2026 on keeping under-16s off certain social media accounts; this belongs in kids-online-and-the-law (verify).
- The Decoder's Context Collapse page means hostile resurfacing of old remarks, not boyd's sense; link it only for that.
- Names taken by 07-vii-b: Rhonda (55, cafeteria manager, Macon), Felipe (33, lineman near Bakersfield) and partner Andrea, Doreen (64, retired bank teller, Topeka), Jamal (23, student and tire-shop worker, Jackson MS).
- is-it-addiction holds the diagnosis question (DSM-5-TR, ICD-11 gaming disorder) and the social-media addiction litigation; link it from Part VIII, don't restate.
- Names taken by 08-viii-a: Luis (44, welder, Laredo) and daughter Valeria (15), Tamika (39, phlebotomist, Chattanooga) and son Andre (11), Darius (40, X-ray tech, Little Rock) and daughter Zoe (9), Shauna (45, home daycare, Anchorage) and son Kai (13).
- The teen research debate (Haidt, Twenge, Odgers, Orben, Przybylski; Surgeon General 2023; National Academies, dated 2024) lives in what-the-research-shows-about-teens; parental controls and stalkerware in parental-controls-that-help.
- Names taken by 08-viii-b: Nadia (41, tow dispatcher, Fort Wayne), husband Theo, daughter Lila (14); Ines (36, dental lab tech, Omaha) and son Mateus (11); Ruben (47, transmission shop, Springfield MO) and son Isaiah (16).
- Kids' law (COPPA 2025 amendments, KOSA, state age-verification and app-store laws, UK and Australia) lives in kids-online-and-the-law; the sextortion steps live in sextortion-and-image-threats; if-its-happening-right-now repeats only the steps and lines.
- Names taken by 09-ix-a: Odessa (34, home health aide, Hammond IN) and her son, Arjun (29, parcel-sort supervisor, Memphis) and his mother.
- Phone settings live in your-phone-set-up-on-purpose (its ::: sheet). In iOS 27 Apple calls Screen Time limits 'Schedules' and 'Time Allowances' (Oct 2026); don't write 'Downtime' or 'App Limits' for iPhone without checking.
- Outside pressure on the metric (DSA, design codes, AG suits) lives in changing-the-optimisation-target.
- Names taken by 09-ix-b: Yusuf (38, elevator inspector, Minneapolis), Colleen (50, laundromat owner, Bangor) and husband Rich, Esperanza (61, crossing guard, Pueblo), Farah (35, radio sound engineer, Fargo).
- Implementation intentions (Gollwitzer 1999) are credited and defined in friction-deliberately.
- Names taken by 10-x: Tobias (57, beekeeper, near Charlottesville), Lucinda (39, hospice nurse, Tacoma), Calvin (36, school custodian, Columbia SC).
- State privacy rights, GPC and the privacy request letter (::: sheet) live in privacy-rights-requests; DROP and opt-outs in getting-off-data-broker-lists; where to complain in complaints-that-get-read.
- Names taken by 11-xi: Wendell (54, grain-elevator scale house, Hastings NE) and daughter Brianna (16), Hector (33, auto glass installer, Joliet) and brother Danny.

## 3. How every chapter is built (the psychology, made visible)

The shape for each chapter is set in the outline (scenario, question, myth, tool); no two chapters in a row open the same way. Each chapter contains:

1. **Header**:
   - `title:` as given in the outline (a respelled chapter keeps its slug).
   - `question:` the question a real person types into search, in their words (start from the outline's Q).
   - `seo:` a page title of 60 characters or fewer that holds the plan keyword.
   - `short:` 40-60 words (the audit allows 35-70) that answer the question plainly, read well quoted alone (search snippets and AI assistants lift this), and contain every content word of the plan keyword. The v4 `short` lines repeat the tagline style ("No other book in this library is in this position."); write answers instead.
2. **`::: summary`** first in the body. Heading `## The two-minute version`, then 3 to 5 short lines: the answer, then the one thing to do. In a heavy chapter, the first line is the danger line or the route to [If it's happening right now](ch:if-its-happening-right-now).
3. **Question headings** in the reader's words ("Why does my feed get worse when I'm sad?", "Can I make Instagram chronological?"), one idea per section, paragraphs under 60 words (90 is a hard fail). Numbered steps in the order to do them.
4. **A definition home** for the chapter's main idea, where the outline names this chapter as the home: one plain, quotable 40-60 word definition straight under a question heading ("What is a dark pattern?"). Homes set in the outline include: ranking function and recommendation system (how-a-feed-decides), proxy and Goodhart's law (what-it-optimises-for), intermittent reinforcement (variable-reward), dark pattern (dark-patterns-the-interface-as-adversary), negative option (subscription-traps-and-click-to-cancel), real-time bidding (the-auction-in-two-hundred-milliseconds), data broker (data-brokers), surveillance pricing (the-desperation-premium), algorithmic management (algorithmic-management), filter bubble (the-bubble-honestly), liar's dividend (synthetic-evidence), sycophancy (the-chatbot-that-agrees-with-you), AI slop (the-feed-that-writes-itself), context collapse (the-performed-self), parasocial relationship (parasocial-capture), problematic use (is-it-addiction), sextortion (sextortion-and-image-threats), Global Privacy Control (privacy-rights-requests), plus the seven named tools (§1). Other chapters link to the home rather than define again.
5. **A scene** in most chapters (`::: scene`), opening with the label line exactly as `book.json` `remake.scene_line` gives it (`*Invented person. Real mechanics.*`, chosen in LO6). Short, specific, believable; shows the mechanic working without preaching. **Every app feature in a scene must exist or have existed** (that is what the label promises): describe it generically ("a short-video app", "a betting app") or, where you name a real product, the feature must be documented, dated and in your Sources. No real person, case or account. Don't end on a line that states the lesson. **Safe to print:** no real-looking phone number, handle, website, wallet or account; 555-0100 to 555-0199 numbers and example.com only (verify the reserved ranges); invented app names that aren't real products. **No sexual detail at all in any scene involving a minor**, and no image description in sextortion scenes beyond "a photo".
6. **Exact words or exact settings** where the reader has to act: what to say to a teen, a partner, a company, a support agent; which setting to change (dated). For something an app, a platform, a chatbot or a scammer says to the reader, use the decoder block:
   ```
   ::: decoder
   **It says:** "Are you sure? You'll lose all your progress and your 212-day streak."
   **What it's doing:** Making leaving feel like a loss you chose. See [Sunk Cost Exploitation](/playbook/sunk-cost-exploitation).
   **What you can do:** Leave anyway; the streak was the app's number, not yours.
   :::
   ```
7. **Normalising, with checked numbers only**: where research or an agency gives a figure, give it with its definition, year and source. Never invent, round or "about" a figure you haven't checked. Effect sizes in screen-time research are often small and contested: say what was measured and how (an experiment, a survey, a correlation) before what was found. Never quote a total for "how much time people spend on phones", "how many teens are addicted" or "how much ad money is fake" without its source, year and what it counts.
8. **A recall moment**, `::: sort`, near the end: a heading line above it ("Cover the page and answer first"), then 3 or 4 lines as `- Question? || Answer.`, shuffled out of reading order. **These are tap-to-reveal questions with no score, no count, no "you got 3 of 4", no stored answer and no tracking (LO4, LO5).** Don't write anything in them that implies a result is kept.
9. **`::: bridge book:slug`** where another book truly serves this reader (one or two sentences, link inside): The Weighing `/scale/...`, The Long After `/longafter/...`, At Will `/atwill/...`, Silence `/silence/...`, The Slow Take `/slowtake/...`, The Fractal `/fractal/...`, The Fracture `/fracture/...`, Playground Protectors `/children/...`. Use the outline's bridge or none; at most one per chapter. Only pages that exist today (`ls library/<book>/`); new v5 pages of other books are not live yet. No `/feminine/` links.
10. **`::: try <label>`** near the end: one physical step, 3 minutes or less, on the reader's own device or in their own life, an if-then plan where it fits ("Open your notification settings and turn off every app that isn't a person or a deadline."; "If you open the app to check one thing, then close it after that thing."). Never a reflection prompt, never a challenge with a duration ("go 30 days without..."), never anything that keeps score.
11. **A handoff line** after the try block: one plain sentence with a `ch:` link to the chapter that naturally comes next for this reader. Not on the last chapter (what-actually-works-and-what-is-coming), which keeps its ending: "Close this. Go and do something that ends."
12. **`## Sources`** last: every fact, law, number, study and agency you rely on, one per line, `- Author or agency, *Title* (year). Publisher or site. https://...` Prefer primary and official sources: ftc.gov and consumer.ftc.gov, consumerfinance.gov, fcc.gov, cftc.gov, sec.gov, ic3.gov, fbi.gov, missingkids.org, congress.gov, ecfr.gov, a state legislature, attorney general or privacy agency site (cppa.ca.gov), court records (courtlistener.com, a court's own site), eur-lex.europa.eu and the European Commission, legislation.gov.uk, ofcom.org.uk, ico.org.uk, the platform's own help or transparency page (for what the platform says it does), and the original peer-reviewed study (not a news story about it). At least two entries per chapter.

Other blocks: `::: sheet` (printable: the family tech agreement, the notification sort, the privacy request letter, the app safety check, the phone setup list), `::: ask` (one question the reader asks themselves), `::: compare` (a two- or three-column table, for example the Part IV "machine in other rooms" table). Keep them rare enough to stay special. **At most one `::: pull` per chapter, and never one that repeats a sentence already in the chapter** (8 v4 chapters do).

## 4. Law and facts (hard rules)

1. **Every legal line names its place**: "under federal law", "the FTC says", "in California", "under the EU's Digital Services Act", "in the UK, under the Online Safety Act". Naming the place once in a section (heading or first lines) covers that section. For anything that depends on the state, say so and give only states you've verified from an official source; link [Privacy rights requests](ch:privacy-rights-requests) or [Kids online and the law](ch:kids-online-and-the-law) for the detail. Never list states from memory. The audit fails a legal sentence with no place, including "several jurisdictions", "most countries" and "many places". EU and UK rules appear where they are the ones platforms follow (LO2), always named as EU or UK.
2. **Verify every legal claim, case and number on the official source today** (WebSearch and WebFetch where available), and **date every fast-moving fact "as of December 2026"** (LO3). These are known to move and must come from the current official page or court record, not from this brief: the FTC click-to-cancel rule (vacated in 2025; any re-proposal) and state automatic-renewal laws; FTC v. Amazon's settlement terms and claims; the FTC's COPPA amendments and compliance dates; state kids' online safety, age-verification, app-store age-check and warning-label laws and which are blocked in court; KOSA; school phone laws; the TAKE IT DOWN Act's platform duties; state comprehensive privacy laws, their dates, rights and response clocks, and which require honouring Global Privacy Control; California's Delete Act and DROP deadlines; the CFPB's data-broker and BNPL actions and withdrawals; BNPL credit reporting and scoring; sports betting legality by state; CFTC and state actions on prediction markets; state sweepstakes-casino bans; the Google ad-tech and search remedies; the Section 230 cases on recommendations; the social media addiction MDL and state attorney general cases (status, rulings, any verdicts); companion-chatbot laws (California, New York) and the FTC's chatbot inquiry; the chatbot lawsuits (allegations, not findings); the EU DSA, DMA and AI Act dates and enforcement decisions; the UK Online Safety Act's codes and dates; the UK DMCC subscription rules; Australia's under-16 law; platform settings and features (teen accounts, parental controls, feed controls, chatbot data settings).
3. **Never invent** a fact, statistic, study, case, quote, organization, hotline, setting path or URL. If you can't verify something, leave it out or say plainly that it varies, and append a line to `content/loop-v2/FACTS-TO-CHECK.md` under a heading with your file name (create the file on first use). In particular: don't cite Brian Wansink's "bottomless bowl" work (retracted papers); don't repeat the "goldfish attention span" figure except to debunk it with its source; don't give a "dopamine" mechanism for any app; don't attribute a quote to a tech founder or engineer without a primary source (a recording or the original article).
4. **Allegations are allegations.** Lawsuits, leaked documents and journalism report claims; say who claims what, where, and its status as of December 2026. Never present an allegation in a complaint as a finding. Name companies only for documented acts (a court finding, a settlement's terms, an agency order, the company's own published statement), with the source.
5. **Not legal advice**: the seven chapters the outline lists carry, once each, exactly: "This is general information, not legal advice." Use it elsewhere only where a chapter gives a legal rule the reader might act on.
6. **Credits**: name who coined or set out a named idea at its first use in your chapter ("intermittent reinforcement, from Charles Ferster and B. F. Skinner's work on reinforcement schedules", verify), with a Sources entry. Append each term, its originator, year and source to `content/loop-v2/TERMS-NOTES.md` under your file name (create on first use); terms-and-who-coined-them is built from it. `docs/CREDIT-SCAN.md` lists the v4 book's uncredited terms (coercive control, intermittent reinforcement, filter bubble, attention economy, dark patterns, infinite scroll, parasocial, deep work); credit each where your chapter uses it, plus Goodhart's law, revealed preference and the liar's dividend.
7. **Labels for people**: behavior, not diagnosis. Never call a founder, an influencer or a user a narcissist, an addict or a sociopath. Describe what they did.
8. **Safe messaging** on suicide and self-harm: say "died by suicide" or "took their own life", never "committed" or "successful" (the audit fails these); no method, means or location detail, ever; no description of self-harm images; pair any risk mention with what helps and the 988 line; never present suicide as caused by one thing (an app, a chatbot, a feed). Check the current US guidance (verify, for example reportingonsuicide.org) and follow it.
9. **Gambling and trading**: describe how the products work and what they cost; never give betting or trading tips, never describe how to get around a limit, self-exclusion or a state ban, and put the helpline in the body of the chapter, not only a box at the end.

## 5. Safety lines, word for word

Use these exact sentences wherever the service appears. **Every number and web address below is to be verified on the service's official site before freeze**; if a line has changed, fix it here first and tell the coordinator, so every chapter changes together. Where another library book lists the same service, the wording must match it, or the difference must be logged for the owner. Known differences, logged: this book's emergency line is "If you or someone else is in danger right now, call 911." (Silence: "If you're in danger right now, call 911."; Slow Take: "If someone is in danger right now, call 911."), because the reader here may be the teen in danger or the parent of one; the 988 line follows Silence and Slow Take ("&"), while The Long After writes "988 Suicide and Crisis Lifeline" (align when the official name is confirmed, per SI10). The 988 Lifeline's press-3 option for LGBTQ+ young people ended in July 2025 and, per 988lifeline.org's own footer (checked 12 Dec 2026), "has been restored". Keep the Trevor Project line as the LGBTQ+ line; if-its-happening-right-now may add, once: "LGBTQ+ young people can also call 988 and press 3 for its LGBTQ+ youth service." Use it nowhere else.

| Service | The exact line | Where it goes |
|---|---|---|
| Emergency | "If you or someone else is in danger right now, call 911." | every heavy chapter's summary; if-its-happening-right-now |
| 988 | "If you're thinking about not being here, call or text 988 (the 988 Suicide & Crisis Lifeline)." | if-its-happening-right-now, the-chatbot-at-2am, self-harm-content-and-the-feed, sextortion-and-image-threats, withdrawal-honestly (only if it raises distress), helping-someone-else |
| 988, for someone else | "If you're worried about someone else, you can call or text 988 for advice on how to help them." (verify that 988 says it takes these calls) | the same chapters, where the reader is a parent or friend |
| Crisis Text Line | "Text HOME to 741741 to reach the Crisis Text Line." (verify) | if-its-happening-right-now, self-harm-content-and-the-feed, the-chatbot-at-2am |
| The Trevor Project | "The Trevor Project, for LGBTQ+ young people: call 1-866-488-7386 or text START to 678-678." (Silence's wording) | if-its-happening-right-now, self-harm-content-and-the-feed, what-the-research-shows-about-teens |
| NCMEC CyberTipline | "Report a child being exploited online to the NCMEC CyberTipline at report.cybertip.org or 1-800-843-5678." (verify; NCMEC is the National Center for Missing & Exploited Children) | if-its-happening-right-now, sextortion-and-image-threats, is-this-app-safe-for-my-kid |
| Take It Down | "If a nude or sexual image of you was taken when you were under 18, Take It Down (takeitdown.ncmec.org) can help get it removed from participating platforms without you uploading the image." (verify how the service describes itself) | if-its-happening-right-now, sextortion-and-image-threats |
| StopNCII (adults) | "**StopNCII.** A free tool that helps block intimate images from being shared, without uploading them." (The Long After's wording; add "for adults 18 and over" in the sentence before if its site says so, verify) | if-its-happening-right-now, sextortion-and-image-threats |
| CCRI | "The Cyber Civil Rights Initiative's Image Abuse Helpline: 844-878-2274." (verify the number, name and hours; an open item on the live book asks for CCRI routing) | if-its-happening-right-now, sextortion-and-image-threats |
| FBI (sextortion) | "Report sextortion to the FBI at tips.fbi.gov or 1-800-CALL-FBI (1-800-225-5324)." (verify the FBI's current advice on where to report) | if-its-happening-right-now, sextortion-and-image-threats |
| FBI IC3 | "Report online fraud to the FBI's Internet Crime Complaint Center at ic3.gov." (Slow Take's wording) | if-its-happening-right-now, optimised-against-your-success, complaints-that-get-read |
| FTC | "Report scams to the Federal Trade Commission at ReportFraud.ftc.gov." (Slow Take's wording) | subscription-traps-and-click-to-cancel, the-manufactured-want, complaints-that-get-read |
| Problem gambling | "The National Problem Gambling Helpline: call or text 1-800-MY-RESET (1-800-697-3738)." (verified 12 Dec 2026 on ncpgambling.org: NCPG adopted 1-800-MY-RESET on January 29, 2026; text and chat at 1800myreset.org; 1-800-GAMBLER is no longer NCPG's number and must not be used) | if-its-happening-right-now, the-gambling-convergence, sports-betting-in-your-pocket, prediction-markets-and-sweepstakes-casinos, helping-someone-else |
| Eating disorders | "The National Alliance for Eating Disorders helpline: 1-866-662-1235." (verify; NEDA's former helpline is closed and must not be used) | engineered-inadequacy |
| National Domestic Violence Hotline | "The National Domestic Violence Hotline: call 1-800-799-7233 or text START to 88788." (Slow Take's wording) | parental-controls-that-help (the stalkerware section), the-loss-of-unobserved-life |
| Veterans | "Veterans and service members can call 988 and press 1, or text 838255." | if-its-happening-right-now |
| Not legal advice | "This is general information, not legal advice." | once in each of the seven chapters the outline lists |

**Outside the US** (only in if-its-happening-right-now's own section; verify each and match The Long After's wording for the same service where it has one): UK: Childline 0800 1111; Samaritans 116 123; Report Remove (Childline and the Internet Watch Foundation, for under-18s); the Revenge Porn Helpline (adults). Ireland: Samaritans 116 123; Childline (ISPCC) 1800 66 66 66. Canada: 988; Kids Help Phone (verify the number and text option); Cybertip.ca. Australia: Lifeline 13 11 14; Kids Helpline 1800 55 1800; the eSafety Commissioner's image-based abuse reporting. Add the exact lines to this table in your report.

Rules:
- Heavy chapters link to [If it's happening right now](ch:if-its-happening-right-now).
- One wording per service, book-wide (the audit checks). The lines above are in the outline's `repeat_ok` list in lower case; if you change one here, the coordinator changes it there too.
- **Sextortion, steps in this order, everywhere they appear** (verify against current FBI and NCMEC guidance): stop replying; don't pay (paying usually brings more demands); don't delete the account or messages (keep the evidence); screenshot usernames and messages; report to the platform and the CyberTipline or FBI; use Take It Down (under 18) or StopNCII (adults); tell a trusted adult. **The first words to a teen are some version of "This isn't your fault, and you did the right thing telling me."** Never tell a teen they'll be in trouble; never shame; never suggest confronting the person.
- **Never tell a reader to confront, bait, hack, dox or "investigate" a scammer, an extortionist or a person posting about them**, or to hand over a password, code or money to make something stop.
- **AI chatbots in a crisis:** say plainly that a chatbot is not a crisis service; the step is a person and 988. Never quote or paraphrase harmful chatbot output from a lawsuit beyond what the case's own public summary says.

## 6. Links

- Keep every existing `ch:` target's meaning, but **replace every chapter-number reference** with a real link; parts have moved and numbers now lie. The v4 text has 104 bracketed "[Chapter …]" links, about 150 "chapter N" mentions and 11 "movement N" references. Specific fixes:
  - the-pipeline: "*The Weighing*, [Chapter thirty-five](ch:synthetic-intimacy)" points at this book's own synthetic-intimacy; use [Certainty is the tell](/scale/certainty-is-the-tell).
  - Old hash links into the one-page Weighing: `scale#/c/17` → `/scale/intent-impact-and-the-mind-reading-trap`; `scale#/c/16` → `/scale/the-boring-explanations`; `scale#/c/35` → `/scale/certainty-is-the-tell`; `#/c/33` → `/scale/when-you-cant-ever-know`.
  - "Appendix C" (`ch:limits`) → [What this book might be wrong about](ch:what-this-book-might-be-wrong-about).
  - The two `https://noblefathercreations.com/feminine` links in the v4 06-vi: remove (owner's call pending; see the outline's gates).
  - Counts in the text ("forty-six chapters", "eight movements"): remove.
- Decoder links use the Decoder's own page names: `[Forced Continuity](/playbook/forced-continuity)`. Check the page exists (`ls instruments/playbook/site/<slug>.html`) and use the name in its `<title>`. Use the outline's Decoder list and any others that truly fit; aim for 1-3 Decoder links per chapter outside Start and Back. Pages starting `route-` are routes: fine in text, but report them separately (they don't go in plan.json's `decoder` field). The Decoder has no sextortion page; don't link one.
- External links in the body: only official or primary sources, and only where the reader needs to act there (a reporting site, a settings help page). Never link a commercial removal service, VPN, app or product as a recommendation.
- The audit fails any link that doesn't resolve.

## 7. Mistakes from earlier books (and from the v4 Loop) that must not repeat

- **Repeated jokes and refrains** (The Long After: one joke 9 times; The Weighing: a safety refrain in 47 of 59 chapters). Before you finish, grep the written files for your stock sentences and your "nobody designed" callback; never reuse one. The safety lines in §5 and the scene label are the only sentences allowed to repeat. The seven tools are **named and linked**, never restated in full outside their homes.
- **Pull quotes that repeat the prose** (v4: 8 chapters; nobody-designed-this prints the same sentence twice). At most one pull per chapter, and only new words.
- **"X, not Y" memory lines and lesson-stating endings** (owner). End sections on a fact, a step or a scene beat.
- **Same opening shape in a row** (31 of 47 v4 chapters open with an explainer, in 5 runs). Follow the outline's shapes.
- **One term, one meaning** (Weighing used "dial" for two things). Here: "algorithm" for any procedure, "ranking function" and "recommendation system" as defined in how-a-feed-decides; "addiction" only as discussed in is-it-addiction; "dark pattern" and "deceptive design" named once as synonyms; "data broker" in the state-law sense where law is discussed; "sextortion" only for threats over images.
- **Place-less legal claims** (every earlier book; 12 in the v4 Loop by the new regex). Covered by §4.1.
- **Uncredited coined terms** (`docs/CREDIT-SCAN.md`). Covered by §4.6.
- **Unsourced findings** (the open item "source the algorithm and mental-health claims"): the notification recovery cost, the phone-in-another-room effect, "anger travels further", "approaching half" of ad spend, the withdrawal timeline, "forty to a hundred" urges a day, "developing brains". Source each or soften it to what can be said.
- **A promise the site doesn't keep** ("It does not know you are here"). Say what the book stores and what the site counts, exactly as how-to-use-this-book does.
- **Broken figures**: the v4 arrow diagrams render as loose arrow paragraphs. Use a numbered list or `::: compare`.
- **Names**: *The Sacred Divide*, never "the Codex".
- **The banned shapes the audit catches**: "it's not about X, it's about Y", "not just X but Y", plus the `no-ai-slop` list: no binary reveals, no "no X, no Y, no Z" lists, no colon reveals, no fake-profound kickers, no trailing -ing clauses, no stacked rhetorical questions, at most 3 dashes per 1,000 words (the v4 Loop uses many: convert), no exclamation marks outside a quoted app message. Banned words include delve, navigate, journey, empower, crucial, landscape, robust, holistic, seamless, tapestry, testament, unlock, leverage. ("Unlock" is banned even when describing an app's feature: say "open" or "get".)

## 8. Length

No word target (LO3: full coverage). Cover each chapter's questions from the outline fully and stop. A typical chapter lands between 900 and 1,800 words; a Part X or legal chapter may run longer; a heavy chapter puts its steps first and stays as short as its job allows. The v4 book averages about 590 words a chapter and is often exactly right: keep its best sentences and its argument, and deepen it with what the coverage map says is missing.

## 9. Checks before you hand back (must pass)

Once the coordinator has applied the outline's `remake` block to `book.json` and rebuilt `plan.json` to the outline:
```
python3 scripts/book/remake-audit.py loop <your-file-stem>      # 0 failing; read every warning
python3 scripts/book/remake-audit.py loop --all --written | grep -E "REPEAT|repeat" | head    # none of yours
grep -nE "[Cc]hapter (one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|[a-z]+-[a-z]+|[0-9]+)|[Mm]ovement (one|two|three|four|five|six|seven|eight)|Appendix C" content/loop-v2/<your-file>.md   # none
grep -nE "optimis|behaviour|organis|recognis|colour|favour|programme|centre|analys|\brota\b|redundan|postcode|fortnight|\bthe Codex\b" content/loop-v2/<your-file>.md   # none (slugs inside ch: links are fine)
grep -nE "[0-9]{3}-[0-9]{3}-[0-9]{4}" content/loop-v2/<your-file>.md   # only §5 lines and 555-01xx scene numbers
grep -niE "localStorage|sessionStorage|progress|% (read|done)|of 74|chapters left|streak" content/loop-v2/<your-file>.md   # each hit is a description of an app, never the book's own device
grep -n "nobody designed\|no villain" content/loop-v2/[0-9]*.md | wc -l   # 8 chapters at most, book-wide
```
Edit only your file, plus appends to `FACTS-TO-CHECK.md` and `TERMS-NOTES.md`. Don't build, commit, push or deploy.

## 10. Report back (under 350 words)

- Chapters done, with word counts.
- Every fact a reader will act on (law, deadline, setting path, number, helpline), one line each with its official source and the date you checked it.
- What you left in FACTS-TO-CHECK, and any safety line you'd add or change in §5 (with the exact verified wording).
- Proposed second keywords per chapter (2-3 real search phrases each).
- Audit results, and every LO5 flag (pop-neuroscience, panic, addiction, retention hook, blaming, anthropomorphism) you hit and how you reworded it.
- Every allegation you reported, with its status as of the day you checked.
- Scene tally: the person's age range, setting, the app type, and whether the scene ends with them doing well, for each scene you wrote.
- Two short samples: one if-then step and the first three lines of one scene.
