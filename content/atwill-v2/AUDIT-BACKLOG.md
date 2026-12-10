# At Will: audit backlog (editor's notes from the writing pass)

Things the Phase 3.5 audits must clear before content freeze. Writers' unverified facts are in FACTS-TO-CHECK.md; this file holds editor-level fixes.

- 01-i-b: convert remaining UK spellings ("distribution centre", "behaviour") in the US spelling pass.
- COVERAGE-MAP.md: note that the FTC non-compete rule was removed from the CFR on 12 Feb 2026.
- COVERAGE-MAP / outline: CFPB employer-driven debt report is 2023, not 2024.
- 03-iii-a: California and Washington stay-or-pay limits start in 2027, New York's on 19 Dec 2026 (law firms and NY DOL disagree on the date): recheck the week before freeze.
- the-one-who-left-and-was-erased: plan keyword "coworkers after you quit" reads stiffly; consider "why coworkers stop talking to you after you quit" in the SEO pass (short/title must then be rewritten).
- Decoder: plan decoder for the arbitration chapter was legal-abuse (post-separation court abuse, wrong fit); replaced by legal-administrative-threats.
- COVERAGE-MAP: federal contractor test now the DOL rule published 23 Nov 2026, effective 22 Jan 2027; update the map.
- surveillance: Guilt-Tripping is a weak Decoder fit; reconsider in the Decoder count pass.
- when-your-visa-depends-on-the-job: recheck the H-1B 60-day grace period (DHS repeal proposed 11 Sep 2026) the week before freeze and before every redeploy.
- the-manager-who-is-also-trapped: Hoobler & Brass 2006 is sourced to a university newsletter page; replace with the APA/Journal of Applied Psychology record in the sources pass. Plan keyword "bad manager under pressure" reads stiffly; reconsider in the SEO pass.
- is-my-boss-a-narcissist: EEOC harassment page carried a "being revised" banner; recheck before freeze.
- 04-iv-b: Davis et al. and Gupta et al. private-equity figures came from summaries (nber.org down); read the papers in the sources pass. Bivens v. Zep cert-denial date needs the Supreme Court docket. Disparate-impact enforcement status sourced to a law firm; recheck.
- Decoder: administrative-escalation was the outline's placeholder pick for several chapters and fits none (it means inflating a small concern into a formal one); removed from plan.json everywhere it wasn't linked.
- 05-v-a: DOL state break tables are dated Jan 2023; pay-range state thresholds and Virginia's law need official pages; captive-audience law status (California's blocked) recheck before freeze.
- can-i-record-at-work: Stericycle (2023) description and its current status are unverified (writer's search budget ran out); confirm on nlrb.gov in the fact pass. Paid sick leave state count (Dec 2024 source), PWFA rule status and heat-rule dates also need rechecking.

## Credits scan of the source (10 Dec 2026, run on content/atwill-v2 with scripts/credit-scan.py's term list)
- Fixed: diffusion of responsibility now credited to Darley and Latané (1968) at its first use in 04-iv-b.
- Tier A still uncredited, to verify and credit at first use (needs web search): breadcrumbing (02-ii-a, the scanner names Navarro: confirm who coined it before crediting anyone), tone policing (04-iv-a, the scanner names the Robot Hugs comic, 2015: confirm).
- Tier B to credit in terms-and-who-coined-them or at first use: flying monkeys (Baum's Oz, as a metaphor), emotional labor (Arlie Hochschild, 1983), psychological safety (Amy Edmondson, 1999; William Kahn, 1990), social proof (Robert Cialdini, 1984), fractal (Mandelbrot: the book's own Fractal framework is the owner's, say so), and the "partly" ones: gaslighting (play 1938, film 1944; Robin Stern), DARVO (Freyd 1997) at every chapter that uses it, burnout (Freudenberger 1974; Maslach), mobbing (Leymann).
- [x] 08-viii (10 Dec 2026): credited in terms-and-who-coined-them after web checks: breadcrumbing (Merriam-Webster, first known use c. 2010, no coiner: written as origin unclear; Navarro NOT credited, no source found), tone policing (origin unclear; Robot Hugs comic 2015 named only as helping it spread), flying monkeys (Baum's Oz and the 1939 film; pop-psychology coiner unknown), social proof (Cialdini 1984), fractal (Mandelbrot 1975; the library's Fractal framework marked as the author's own), psychological safety (Kahn 1990; Edmondson 1999), gaslighting (Hamilton 1938, films 1940/1944; Sweet 2019), DARVO (Freyd 1997), burnout (Freudenberger 1974; Maslach and Jackson 1981), mobbing (Leymann 1990). Still open: first-use credits in the earlier chapters for breadcrumbing (recognition-instead-of-pay) and tone policing (the-peer-who-enforces) appear only as Decoder labels; Robin Stern for gaslighting not verified or placed.
- [ ] Emotional labor (Hochschild 1983) is not used anywhere in content/atwill-v2/0*.md, so it was not credited. Add the credit only if a chapter starts using the term.

## From the 06-vi-a pass (2026-12-10)
- [ ] EEOC quorum and its January 2026 votes are sourced to law-firm write-ups; confirm on eeoc.gov at freeze.
- [ ] NLRB: Cemex (2023) current status kept general ("challenged in court"); recheck at freeze.
- [ ] 05-v-c unemployment chapter quotes weekly claims for the week ending Nov 28, 2026: refresh or drop at freeze.
- [ ] Dept. of Labor state unemployment comparison is the 2023 edition; 01-i-b cites 2022. Align to the newest edition.
- [x] EEOC charge counts reconciled (05-v-a, 05-v-c, 06-vi-a all FY2026).
- [ ] 06-vi-b whistleblowing: OSHA FY2023 counts (3,649 decided, 509 settled, 23 merit) were read by a fetch tool from a table; recheck against whistleblowers.gov at freeze.
- [ ] 07-vii: Greenberg (1987) as originator of "organizational justice" confirmed only via Wikipedia; check the paper at the sources pass. Colorado pay-range rules left out (state pages wouldn't load).

## From the 08-viii pass (2026-12-10)
- [ ] One term = one meaning: "toxic" is one rung of the ladder in toxic-or-illegal but means "any bad workplace" elsewhere. Pick one and fix every use.
- [ ] "Hostile work environment" is used as the legal term only; check no chapter uses it loosely.
- [ ] EEOC figures: 02-ii-b and 08-viii cite FY2024 while 05-v-a, 05-v-c and 06-vi-a cite FY2026. Align on FY2026.
- [ ] Wage and Hour Division data URL appears in two forms; use one.
- [ ] Breadcrumbing, tone policing, flying monkeys appear as Decoder labels with no first-use credit; credit or say origin unclear at first use (glossary marks them "origin unclear").
- [ ] Greenberg 1987 and Argyris 1960 verified only via Wikipedia.
- [ ] Decoder (separate product): its Micromanagement page is defined as software-driven management, which doesn't fit its name. Logged in OPEN-ITEMS for the Decoder.
- [ ] 00-start: VictimConnect weekday hours to confirm on victimconnect.org; text-to-911 left out (only a 2013 FCC page found).
- [ ] Terms page: consider entries for Easterbrook (if the book relies on his at-will argument) and Roediger and Karpicke (retrieval practice, if named in the text).
- [x] Old #/card route now lands on where-are-you-right-now (it ends with the book on one card); fear-installation dropped from the safety page's Decoder list (not linked).
