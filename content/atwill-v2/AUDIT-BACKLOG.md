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
- [x] Emotional labor (Hochschild 1983) is not used anywhere in content/atwill-v2/0*.md, so it was not credited. Add the credit only if a chapter starts using the term.
  - (audit fix pass, 10 Dec 2026) Rechecked: the phrase appears only in a source title (Kundro et al., 04-iv-b), never in prose. Nothing to credit.

## From the 06-vi-a pass (2026-12-10)
- [x] EEOC quorum and its January 2026 votes are sourced to law-firm write-ups; confirm on eeoc.gov at freeze.
  - (audit fix pass, 10 Dec 2026) Confirmed on eeoc.gov: quorum lost Jan 28, 2025 (State of the EEOC FAQ), Panuccio confirmed Oct 7, 2025 (EEOC release, Nov 17, 2025), litigation resolution Jan 21 and harassment-guidance rescission Jan 22, 2026, both 2-1 (Commission Votes: January 2026). 06-vi-a now says "almost every" new lawsuit (the resolution has exceptions) and cites the eeoc.gov pages instead of law firms.
- [x] NLRB: Cemex (2023) current status kept general ("challenged in court"); recheck at freeze.
  - (audit fix pass, 10 Dec 2026) 06-vi-a now names Cemex and says, as of December 2026, it's still contested in court and the Sixth Circuit rejected it in March 2026 (Morgan Lewis); Supreme Court denied Cemex's own cert petition Oct 19, 2026 (docket 26-225). No Board decision overruling it found; recheck before each redeploy.
- [x] 05-v-c unemployment chapter quotes weekly claims for the week ending Nov 28, 2026: refresh or drop at freeze.
  - (audit fix pass, 10 Dec 2026) Replaced with an undated line (new claims in the hundreds of thousands each week, over a million collecting), checked against the Dec 10, 2026 release (264,267 unadjusted initial claims; 1,758,676 insured unemployment).
- [x] Dept. of Labor state unemployment comparison is the 2023 edition; 01-i-b cites 2022. Align to the newest edition.
  - (audit fix pass, 10 Dec 2026) oui.doleta.gov lists 2023 as the newest edition. 01-i-b (2022 PDF) and 02-ii-b (undated .htm, twice) now cite the 2023 Nonmonetary Eligibility PDF; the quoted wording was rechecked in it.
- [x] EEOC charge counts reconciled (05-v-a, 05-v-c, 06-vi-a all FY2026).
- [x] 06-vi-b whistleblowing: OSHA FY2023 counts (3,649 decided, 509 settled, 23 merit) were read by a fetch tool from a table; recheck against whistleblowers.gov at freeze.
  - (audit fix pass, 10 Dec 2026) FY2023 row reconfirmed (and found that 509 was OSHA settlements only; total settled was 868). Updated to the newest complete year, FY2025: 3,248 decided, 699 settled (314 through OSHA, 385 other), 33 merit, from whistleblowers.gov FY2021-FY2026 table (rows sum to the totals).
- [x] 07-vii: Greenberg (1987) as originator of "organizational justice" confirmed only via Wikipedia; check the paper at the sources pass. Colorado pay-range rules left out (state pages wouldn't load).
  - (audit fix pass, 10 Dec 2026) Jason Colquitt's 2012 chapter calls Greenberg 1987 "the review that coined the 'organizational justice' term". 07-vii and the terms page now say he coined the umbrella term (not "introduced the concept"), with Colquitt added to Sources. Colorado stays out by design (not a fix item).

## From the 08-viii pass (2026-12-10)
- [x] One term = one meaning: "toxic" is one rung of the ladder in toxic-or-illegal but means "any bad workplace" elsewhere. Pick one and fix every use.
  - (audit fix pass, 10 Dec 2026) Decision: "toxic" = the ladder's second step (a-bad-job-versus-a-coercive-one): a mean or chaotic culture not yet aimed at what you need. Changed 7 places: toxic-or-illegal (in-book definition added), the-founder and the-peer-who-enforces (ladder line after each definition), after-a-toxic-job (note that it covers coercive jobs too), leaving-well ("toxic or coercive job"), am-i-the-manager-doing-this (ladder now four steps, matching the chapter), glossary entry rewritten as "Toxic". SEO/title/short lines, chapter-title link text and APA survey respondents' own word left as is.
- [x] "Hostile work environment" is used as the legal term only; check no chapter uses it loosely.
  - (audit fix pass, 10 Dec 2026) Checked every use: all legal (01-i-b, 05-v-a, 08-viii) or a source title (CDC/NHIS paper in 02-ii-c), and 06-vi-a tells readers to leave the label out. No change. Also checked coercive, retaliation (legal sense, ECI line labeled "perceived"): consistent.
- [ ] EEOC figures: 02-ii-b and 08-viii cite FY2024 while 05-v-a, 05-v-c and 06-vi-a cite FY2026. Align on FY2026.
  - (audit fix pass, 10 Dec 2026) Totals: FY2026 (99,486 charges, 270,871 inquiries, eeoc.gov release Nov 16, 2026) kept in 05-v-a and 06-vi-a only; 05-v-c's third repeat replaced by a pointer and its FY2025 source swapped for the FY2026 release. WHD $259M repeat cut from 08-viii (now in 03-iii-b and 06-vi-a). STILL OPEN: the retaliation share (02-ii-b, 08-viii) stays FY2024 (47.8%, 42,301 of 88,531): FY2026 by-basis tables aren't published, and the FY2025 Table E1a xlsx couldn't be opened (eeoc.gov download blocked by the proxy, fetch tool returns binary). Update both lines from Table E1a when it can be read.
- [x] Wage and Hour Division data URL appears in two forms; use one.
  - (audit fix pass, 10 Dec 2026) 03-iii-b now uses https://www.dol.gov/agencies/whd/data like the others; FY2025 remains WHD's newest year (checked).
- [x] Breadcrumbing, tone policing, flying monkeys appear as Decoder labels with no first-use credit; credit or say origin unclear at first use (glossary marks them "origin unclear").
  - (audit fix pass, 10 Dec 2026) Added plain first-use lines: breadcrumbing (recognition-instead-of-pay, Merriam-Webster c. 2010, no known coiner), tone policing and flying monkeys (the-peer-who-enforces, origin unclear; Baum's Oz and the 1939 film), social proof (same chapter, Cialdini 1984, softened to "made widely known" in chapter and glossary because no source beyond Wikipedia-derived ones confirms coinage). Full first-use scan in plan order also added: at-will (Wood 1877, disputed; what-at-will-actually-means), psychological contract (Argyris 1960 early form; were-a-family), fractal (Mandelbrot 1975, framework the author's own; the-moving-target bridge), quiet firing/quitting origins (being-managed-out), wage theft (origin unclear, Bobo 2009; wage-theft chapter, earlier loose uses reworded), sexual harassment (Farley et al. 1975; the-one-who-left-and-was-erased, earlier use reworded), coercive workplace marked as the book's own term (how-to-use-this-book).
- [x] Greenberg 1987 and Argyris 1960 verified only via Wikipedia.
  - (audit fix pass, 10 Dec 2026) Greenberg: Colquitt (2012) chapter. Argyris: Rajalakshmi and Naresh, Aggression and Violent Behavior (2018), quoting his 1960 "psychological work contract". Terms page now gives the exact early phrase and cites these instead of Wikipedia for Argyris.
- [ ] Decoder (separate product): its Micromanagement page is defined as software-driven management, which doesn't fit its name. Logged in OPEN-ITEMS for the Decoder.
  - (audit fix pass, 10 Dec 2026) Left open: the fix is in the Decoder, outside content/atwill-v2 (this pass may edit only the book's files).
- [x] 00-start: VictimConnect weekday hours to confirm on victimconnect.org; text-to-911 left out (only a 2013 FCC page found).
  - (audit fix pass, 10 Dec 2026) victimconnect.org contradicts itself (home page: phone/text or chat "24/7"; Get help page: "a weekday ... helpline"). The chapter no longer states hours: call or text 1-855-484-2846 or chat, "Its website lists the current hours", with the Get help page added to Sources.
- [x] Terms page: consider entries for Easterbrook (if the book relies on his at-will argument) and Roediger and Karpicke (retrieval practice, if named in the text).
  - (audit fix pass, 10 Dec 2026) No entries added. The book's Easterbrook is psychologist J. A. Easterbrook (1959, attention narrowing), not the judge, and neither he nor Roediger and Karpicke is tied to a named term in the text; both findings are credited in place in how-to-use-this-book.
- [x] Old #/card route now lands on where-are-you-right-now (it ends with the book on one card); fear-installation dropped from the safety page's Decoder list (not linked).

## Audit fix pass (10 Dec 2026), sweep results
- [x] Phone numbers: every toll-free number now written with a leading 1- in every chapter (OSHA, RAINN, VictimConnect, NLRB, NY Division of Human Rights changed; NY DHR's (844) 697-3471 confirmed on dhr.ny.gov). Digits match FACTS-TO-CHECK everywhere.
- [x] 988 line: 07-vii and the if-youre-not-safe-at-work short now use the brief's exact wording; where-are-you-right-now short now uses the exact danger line.
- [x] Deadlines: EEOC 180/300 and OSHA (25 laws: 7 at 30 days, 1 at 60, 3 at 90, 14 at 180, rechecked on OSHA's May 2026 chart) stated consistently; 01-i-a's "more than 20 laws" now "25 laws as of December 2026".
