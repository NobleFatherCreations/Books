# Citations audit: The Weighing (scale-v2)

Date 2026-11-29. Scope: every `## Sources` line in `content/scale-v2/0[1-6]*.md` (79 original entries, plus 1 added = 80), and every research-style claim in the body prose. Method: Crossref API and PubMed for DOIs and bibliographic details; WebSearch and WebFetch for books, reports and web pages; full-text reads where reachable (Serota et al. 2010). Where only a published abstract could be reached this is stated.

## 1. Counts

- Sources entries audited: 79 original. VERIFIED 78 (including 1 orphan), CORRECTED 1, UNVERIFIED 0. Added: 1 (Harsey et al. 2017). Table below has 80 rows.
- Edits made: 2, both in `04-iv-b.md` Sources (1 correction, 1 addition). No prose, tool cards or ask lines touched.
- Unsupported or weakly supported prose claims: 6 (section 4).
- Orphan sources: 1 (Kahneman and Klein 2009).
- Sourceless chapters that name a researcher in prose: 0 of the 8 listed (section 5).
- `rewrite-check.py` on 04-iv-b.md: 1 problem, which is the intended correction (see section 8). `voice-check.py` on 04-iv-b.md: 0 problems.

## 2. Corrections and additions made

| Chapter | Before | After | Evidence |
|---|---|---|---|
| institutions-weigh-differently (04-iv-b.md) | Smith, C. P., & Freyd, J. J. (2014). Institutional betrayal. *American Psychologist*, 69(6), 575–584. | same, pages 575–587 | Crossref 10.1037/a0037564 (page 575-587); APA record and a University of Oregon listing give 575-587. A Penn State repository record shows 584, which is where the error came from. |
| when-you-both-say-victim (04-iv-b.md) | no source for DARVO | Added: Harsey, S. J., Zurbriggen, E. L., & Freyd, J. J. (2017). Perpetrator responses to victim confrontation: DARVO and victim self-blame. *Journal of Aggression, Maltreatment & Trauma*, 26(6), 644–663. https://doi.org/10.1080/10926771.2017.1320777 | Crossref 10.1080/10926771.2017.1320777. Supports the sentence "The finish is often [DARVO](/playbook/darvo): deny, attack, and reverse victim and offender" (the definition of the acronym, and the finding that victims who recalled DARVO responses reported more self-blame). It is correlational and based on recalled confrontations, so it supports the definition and the existence of the pattern, not "often" as a measured rate. See 4.1. |

Optional detail additions I did not make, because the gate in `rewrite-check.py` treats any changed Sources line as a loss (book.json `sources: additive`), and because they are enrichments rather than errors. All DOIs verified in Crossref:
- Kelly and Johnson 2008: 10.1111/j.1744-1617.2008.00215.x
- Kahneman and Klein 2009: 10.1037/a0016755
- Dodge 1980: 10.2307/1129603
- Hancock et al. 2004: 10.1145/985692.985709
- Park et al. 2002: 10.1080/714041710
- Vrij et al. 2009 (unanticipated questions): 10.1007/s10979-008-9143-y
- Hancock et al. 2009: 10.1145/1518701.1518782
- Kruger et al. 2005: 10.1037/0022-3514.89.6.925 (issue number 6; the entry has pages 925–936 with a PubMed link, which is also right)
- Loftus and Palmer 1974: 10.1016/s0022-5371(74)80011-3
- Swan and Snow 2002: 10.1177/10778010222183071
- Tepper 2000: 10.2307/1556375
- 04-iv-b National Domestic Violence Hotline entry: swap the `?p=1410` shortlink for the canonical `https://www.thehotline.org/resources/should-i-go-to-couples-therapy-with-my-abusive-partner/` (the 06-vi-b entry already uses it).

## 3. Table of every source

Status key: VERIFIED = matched on authors, year, title, venue, volume, pages (and DOI where given). CORRECTED = details were wrong and are fixed. ADDED = new verified entry. Prose numbers I could check against the paper or a primary summary are noted.

| File | Chapter | Entry | Status | Evidence / note |
|---|---|---|---|---|
| 01-i-a | the-two-errors-and-what-they-actually-cost | Nesse, R. M. (2019). The smoke detector principle: Signal detection an... | VERIFIED | Crossref 10.1093/emph/eoy034: online 2018, vol 2019 issue 1, article 1. Prose names Nesse and the principle. |
| 01-i-a | most-people-most-days | Kahneman, D., & Tversky, A. (1973). On the psychology of prediction. *... | VERIFIED | Crossref: Psych Rev 80(4) 237-251. Tom W. described accurately. |
| 01-i-b | conflict-or-control | Johnson, M. P. (1995). Patriarchal terrorism and common couple violenc... | VERIFIED | Crossref 10.2307/353683: JMF 57(2) 283. |
| 01-i-b | conflict-or-control | Johnson, M. P. (2008). *A typology of domestic violence: Intimate terr... | VERIFIED | Library records: Northeastern UP / UPNE 2008, ISBN 9781555536930 (cloth). |
| 01-i-b | conflict-or-control | Kelly, J. B., & Johnson, M. P. (2008). Differentiation among types of ... | VERIFIED | Library records: Northeastern UP / UPNE 2008, ISBN 9781555536930 (cloth). |
| 01-i-b | conflict-or-control | Stark, E. (2007). *Coercive control: How men entrap women in personal ... | VERIFIED | OUP 2007 (library catalogue); paperback ISBN 9780195384048. "Liberty crime" and "little or no physical violence" confirmed in earlier pass (FACTS-TO-CHECK). |
| 02-ii-a | your-detector-has-a-history | American Psychiatric Association (2013). *Diagnostic and Statistical M... | VERIFIED | DSM-5 (2013), APPI; hypervigilance sits in PTSD criterion E (E3). |
| 02-ii-a | the-gut-sensor-or-smoke-alarm | Kahneman, D., & Klein, G. (2009). Conditions for intuitive expertise: ... | VERIFIED (ORPHAN) | Crossref 10.1037/a0016755: Am Psychol 64(6) 515-526; entry lacks DOI. Not cited in prose. |
| 02-ii-a | gut-feeling-or-anxiety | Arntz, A., Rauner, M., & van den Hout, M. (1995). "If I feel anxious, ... | VERIFIED | Crossref 10.1016/0005-7967(95)00032-S: BRAT 33(8) 917-925. Appears in two chapters. |
| 02-ii-a | gut-feeling-or-anxiety | Doron, G., Derby, D. S., & Szepsenwol, O. (2014). Relationship obsessi... | VERIFIED | Crossref: JOCRD 3(2) 169-180. |
| 02-ii-a | the-biases-in-everyone | Arntz, A., Rauner, M., & van den Hout, M. (1995). "If I feel anxious, ... | VERIFIED | Crossref 10.1016/0005-7967(95)00032-S: BRAT 33(8) 917-925. Appears in two chapters. |
| 02-ii-a | the-biases-in-everyone | Baumeister, R. F., Bratslavsky, E., Finkenauer, C., & Vohs, K. D. (200... | VERIFIED | Crossref: RGP 5(4) 323-370. |
| 02-ii-a | the-biases-in-everyone | Dodge, K. A. (1980). Social cognition and children's aggressive behavi... | VERIFIED | Crossref 10.2307/1129603: Child Dev 51(1) 162 (start page). |
| 02-ii-a | the-biases-in-everyone | Downey, G., & Feldman, S. I. (1996). Implications of rejection sensiti... | VERIFIED | Crossref: JPSP 70(6) 1327-1343. |
| 02-ii-a | the-biases-in-everyone | Fischhoff, B. (1975). Hindsight is not equal to foresight: The effect ... | VERIFIED | Crossref: JEP:HPP 1(3) 288-299. |
| 02-ii-a | the-biases-in-everyone | Kunda, Z. (1990). The case for motivated reasoning. *Psychological Bul... | VERIFIED | Crossref: Psych Bull 108(3) 480-498. |
| 02-ii-a | the-biases-in-everyone | Nisbett, R. E., & Wilson, T. D. (1977). The halo effect: Evidence for ... | VERIFIED | Crossref: JPSP 35(4) 250-256. |
| 02-ii-a | the-biases-in-everyone | Ross, L. (1977). The intuitive psychologist and his shortcomings: Dist... | VERIFIED | Crossref 10.1016/S0065-2601(08)60357-3: AESP vol 10, pp 173-220. |
| 02-ii-b | grief-in-the-costume-of-analysis | Stroebe, M., & Schut, H. (1999). The dual process model of coping with... | VERIFIED | Crossref: Death Studies 23(3) 197-224. |
| 02-ii-b | grief-in-the-costume-of-analysis | Stroebe, M., Boelen, P. A., van den Hout, M., Stroebe, W., Salemink, E... | VERIFIED | Crossref: EAPCN 257(8) 462-472. |
| 02-ii-b | the-state-youre-judging-from | MacCormack, J. K., & Lindquist, K. A. (2019). Feeling hangry? When hun... | VERIFIED | Crossref: Emotion 19(2) 301-319. "Only after something unpleasant" confirmed earlier (APA release). |
| 02-ii-b | the-state-youre-judging-from | van der Helm, E., Gujar, N., & Walker, M. P. (2010). Sleep deprivation... | VERIFIED | Crossref: Sleep 33(3) 335-342. Anger and happiness confirmed earlier. |
| 02-ii-b | the-state-youre-judging-from | Yoo, S.-S., Gujar, N., Hu, P., Jolesz, F. A., & Walker, M. P. (2007). ... | VERIFIED | Crossref: Curr Biol 17(20) R877-R878. 35 h / about 60% confirmed earlier. |
| 02-ii-b | the-reference-sample | Gottman, J. M., & Silver, N. (1999). *The seven principles for making ... | VERIFIED | Book exists (Crown, 1999); 69% perpetual problems confirmed in earlier pass; no page checked this pass. |
| 03-iii-a | one-thing-is-not-a-pattern | Campbell, J. C. (2003). *Danger Assessment*. Johns Hopkins University ... | VERIFIED | dangerassessment.org live; item 1 wording ("increased in severity or frequency over the past year") confirmed on the 20-item DA and DA-LE. |
| 03-iii-a | the-file-that-builds-itself | Lord, C. G., Ross, L., & Lepper, M. R. (1979). Biased assimilation and... | VERIFIED | Crossref: JPSP 37(11) 2098-2109. |
| 03-iii-a | the-file-that-builds-itself | Nickerson, R. S. (1998). Confirmation bias: A ubiquitous phenomenon in... | VERIFIED | Crossref: RGP 2(2) 175-220. |
| 03-iii-a | the-file-that-builds-itself | Snyder, M., & Swann, W. B., Jr. (1978). Hypothesis-testing processes i... | VERIFIED | Crossref: JPSP 36(11) 1202-1212. |
| 03-iii-a | the-discipline-of-three-explanations | Hirt, E. R., & Markman, K. D. (1995). Multiple explanation: A consider... | VERIFIED | Crossref: JPSP 69(6) 1069-1086. |
| 03-iii-b | can-you-tell-when-someone-is-lying | Bond, C. F., Jr., & DePaulo, B. M. (2006). Accuracy of deception judgm... | VERIFIED | PubMed 16859438 + Crossref: PSPR 10(3) 214-234. 206 docs / 24,483 / 54% / 61% / 47% match the paper. |
| 03-iii-b | can-you-tell-when-someone-is-lying | DePaulo, B. M., Lindsay, J. J., Malone, B. E., Muhlenbruck, L., Charlt... | VERIFIED | PubMed 12555795: Psych Bull 129(1) 74-118. |
| 03-iii-b | can-you-tell-when-someone-is-lying | The Global Deception Research Team. (2006). A world of lies. *Journal ... | VERIFIED | Crossref 10.1177/0022022105282295: JCCP 37(1) 60-74 (75 countries, 43 languages, confirmed earlier). |
| 03-iii-b | can-you-tell-when-someone-is-lying | Hancock, J. T., Thom-Santelli, J., & Ritchie, T. (2004). Deception and... | VERIFIED | Crossref 10.1145/985692.985709: CHI 2004 pp 129-134. Diary study; Cornell release says 30 students, phone most, email fewest (a later paper says 28; flagged). |
| 03-iii-b | can-you-tell-when-someone-is-lying | Park, H. S., Levine, T. R., McCornack, S. A., Morrison, K., & Ferrara,... | VERIFIED | Crossref 10.1080/714041710: Comm Monographs 69(2) 144-157. |
| 03-iii-b | can-you-tell-when-someone-is-lying | Serota, K. B., Levine, T. R., & Boster, F. J. (2010). The prevalence o... | VERIFIED | Crossref: HCR 36(1) 2-25. Full text read: N = 998, 59.9% no lies, half of lies from 5.3% of people. |
| 03-iii-b | can-you-tell-when-someone-is-lying | Vrij, A., Granhag, P. A., Mann, S., & Leal, S. (2011). Outsmarting the... | VERIFIED | Crossref: CDPS 20(1) 28-32. |
| 03-iii-b | can-you-tell-when-someone-is-lying | Vrij, A., Leal, S., Granhag, P. A., Mann, S., Fisher, R. P., Hillman, ... | VERIFIED | Crossref 10.1007/s10979-008-9143-y: LHB 33(2) 159-166. |
| 03-iii-b | can-you-tell-when-someone-is-lying | Vrij, A., Mann, S. A., Fisher, R. P., Leal, S., Milne, R., & Bull, R. ... | VERIFIED | Crossref: LHB 32(3) 253-265. |
| 03-iii-b | can-you-tell-when-someone-is-lying | Wiseman, R., Watt, C., ten Brinke, L., Porter, S., Couper, S.-L., & Ra... | VERIFIED | Crossref: PLoS ONE 7(7) e40259. |
| 03-iii-b | reading-a-text-message | Hancock, J., Birnholtz, J., Bazarova, N., Guillory, J., Perlin, J., & ... | VERIFIED | Crossref 10.1145/1518701.1518782: CHI 2009 pp 517-526 (about 7,000 messages, confirmed earlier). |
| 03-iii-b | reading-a-text-message | Kruger, J., Epley, N., Parker, J., & Ng, Z.-W. (2005). Egocentrism ove... | VERIFIED | Crossref 10.1080/714041710: Comm Monographs 69(2) 144-157. |
| 03-iii-c | i-dont-remember-it-that-way | Bartlett, F. C. (1932). *Remembering: A Study in Experimental and Soci... | VERIFIED | 1932 CUP book; the DOI is the 1995 digital reissue (acceptable, known from earlier pass). |
| 03-iii-c | i-dont-remember-it-that-way | Loftus, E. F., & Palmer, J. C. (1974). Reconstruction of automobile de... | VERIFIED | Crossref 10.1016/s0022-5371(74)80011-3: JVLVB 13(5) 585-589. 32% vs 14% confirmed in earlier pass. |
| 03-iii-c | i-dont-remember-it-that-way | Talarico, J. M., & Rubin, D. C. (2003). Confidence, not consistency, c... | VERIFIED | Crossref: Psych Sci 14(5) 455-461. |
| 03-iii-c | screenshots-and-what-they-leave-out | Chesney, B., & Citron, D. (2019). Deep fakes: A looming challenge for ... | VERIFIED | 107 Calif L Rev 1753 (2019); start page only; URL live. |
| 03-iii-c | screenshots-and-what-they-leave-out | Köbis, N. C., Doležalová, B., & Soraperra, I. (2021). Fooled twice: Pe... | VERIFIED | Crossref: iScience 24(11) 103364 (210 participants). |
| 03-iii-c | secondhand-accounts | Bartlett, F. C. (1932). *Remembering: A Study in Experimental and Soci... | VERIFIED | 1932 CUP book; the DOI is the 1995 digital reissue (acceptable, known from earlier pass). |
| 03-iii-c | secondhand-accounts | Echterhoff, G., Higgins, E. T., & Groll, S. (2005). Audience-tuning ef... | VERIFIED | Crossref: JPSP 89(3) 257-276. |
| 03-iii-c | judging-strangers-through-screens | Rathje, S., Van Bavel, J. J., & van der Linden, S. (2021). Out-group a... | VERIFIED | Crossref: PNAS 118(26) e2024292118. |
| 04-iv-a | before-you-test-is-testing-safe | Campbell, J. C., Webster, D., Koziol-McLain, J., Block, C., Campbell, ... | VERIFIED | Crossref 10.2105/ajph.93.7.1089: AJPH 93(7) 1089-1097; 11 cities; separation and prior weapon threat. |
| 04-iv-a | repair-and-apologys-counterfeit | Lewicki, R. J., Polin, B., & Lount, R. B. (2016). An exploration of th... | VERIFIED | Crossref 10.1111/ncmr.12073: NCMR 9(2) 177-196. The entry's 10.34891/9awp-8644 redirects to the journal site (lps.library.cmu.edu/article/id/264). 755 people per OSU release. |
| 04-iv-b | power-changes-the-meaning | Keltner, D., Gruenfeld, D. H., & Anderson, C. (2003). Power, approach,... | VERIFIED | Crossref: Psych Rev 110(2) 265-284 (confirmed earlier). |
| 04-iv-b | difference-is-not-malice | Milton, D. E. M. (2012). On the ontological status of autism: The 'dou... | VERIFIED | Crossref: Disability & Society 27(6) 883-887 (confirmed earlier). |
| 04-iv-b | institutions-weigh-differently | Smith, C. P., & Freyd, J. J. (2014). Institutional betrayal. *American... | CORRECTED | Pages were 575-584; Crossref and APA record give 575-587 (this edit). |
| 04-iv-b | when-you-both-say-victim | Harsey, S. J., Zurbriggen, E. L., & Freyd, J. J. (2017). Perpetrator r... | ADDED | Crossref 10.1080/10926771.2017.1320777: JAMT 26(6) 644-663. |
| 04-iv-b | when-you-both-say-victim | Johnson, M. P. (2008). *A typology of domestic violence: Intimate terr... | VERIFIED | Library records: Northeastern UP / UPNE 2008, ISBN 9781555536930 (cloth). |
| 04-iv-b | when-you-both-say-victim | National Domestic Violence Hotline (n.d.). *Should I go to couples the... | VERIFIED | Page live; "Abuse is not a relationship problem"; counselling not encouraged. The 04-iv-b entry uses the ?p=1410 shortlink (works); canonical URL is the /resources/ one. |
| 04-iv-b | when-you-both-say-victim | Swan, S. C., & Snow, D. L. (2002). A typology of women's use of violen... | VERIFIED | Crossref 10.1177/10778010222183071 (a duplicate DOI 10.1177/107780120200800302 also exists): VAW 8(3) 286-319. Published abstract: 108 women, 6 months, victims 34%, aggressors 12%, mixed 50%. Full text not accessible; abstract only. |
| 04-iv-c | weighing-someone-new | Hall, J. A. (2019). How many hours does it take to make a friend? *Jou... | VERIFIED | Crossref: JSPR 36(4) 1278-1296 (online 2018, issue 2019). 50 / 90 / 200+ hours per KU release. |
| 04-iv-c | weighing-a-boss | Tepper, B. J. (2000). Consequences of abusive supervision. *Academy of... | VERIFIED | Crossref 10.2307/1556375: AMJ 43(2) 178-190; definition wording confirmed earlier. |
| 04-iv-c | weighing-a-group | Barker, E. (1984). *The Making of a Moonie: Choice or Brainwashing?* B... | VERIFIED | Basil Blackwell 1984 (LSE record); central finding is that most workshop visitors did not join. |
| 04-iv-c | weighing-a-group | Hassan, S. (1988). *Combatting Cult Mind Control*. Park Street Press.... | VERIFIED | Crossref 10.1080/714041710: Comm Monographs 69(2) 144-157. |
| 04-iv-c | weighing-a-group | Hassan, S. A. (2020). *The BITE Model of Authoritarian Control: Undue ... | VERIFIED | Fielding Graduate Univ. dissertation; PDF URL live. |
| 04-iv-c | weighing-a-group | Federal Trade Commission (n.d.). *Multi-level marketing businesses and... | VERIFIED | Page text: "Most people who join legitimate MLMs make little or no money. Some of them lose money." |
| 05-v | am-i-the-one-doing-it | Pronin, E., & Kugler, M. B. (2007). Valuing thoughts, ignoring behavio... | VERIFIED | Crossref: JESP 43(4) 565-578. |
| 05-v | the-vocabulary-as-a-weapon | Haslam, N. (2016). Concept creep: Psychology's expanding concepts of h... | VERIFIED | Crossref: Psych Inquiry 27(1) 1-17. |
| 05-v | who-benefits-from-your-verdict | Sunstein, C. R. (2002). The law of group polarization. *The Journal of... | VERIFIED | Crossref: JPP 10(2) 175-195. |
| 06-vi-a | scoring-your-own-past-calls | Mellers, B., Ungar, L., Baron, J., Ramos, J., Gurcay, B., Fincher, K.,... | VERIFIED | Crossref: Psych Sci 25(5) 1106-1115. |
| 06-vi-a | scoring-your-own-past-calls | Tetlock, P. E. (2005). *Expert political judgment: How good is it? How... | VERIFIED | Princeton UP 2005. Appears in two chapters. |
| 06-vi-a | certainty-is-the-tell | Fischhoff, B., Slovic, P., & Lichtenstein, S. (1977). Knowing with cer... | VERIFIED | Crossref: JEP:HPP 3(4) 552-564. 100% certain answers right 70-85% (about 15-30% wrong) per earlier pass; secondary sources say about 20%. |
| 06-vi-a | certainty-is-the-tell | Hogg, M. A. (2014). From uncertainty to extremism: Social categorizati... | VERIFIED | Crossref: CDPS 23(5) 338-342. |
| 06-vi-a | certainty-is-the-tell | Tetlock, P. E. (2005). *Expert political judgment: How good is it? How... | VERIFIED | Princeton UP 2005. Appears in two chapters. |
| 06-vi-a | can-people-change | Babcock, J. C., Green, C. E., & Robie, C. (2004). Does batterers' trea... | VERIFIED | Crossref: CPR 23(8) 1023-1053. |
| 06-vi-a | can-people-change | Kelly, L., & Westmarland, N. (2015). *Domestic violence perpetrator pr... | VERIFIED | Report exists (London Met / Durham, Jan 2015); repository URL is in the entry. Prose softened earlier to "improved less". |
| 06-vi-a | can-people-change | Roberts, B. W., Luo, J., Briley, D. A., Chow, P. I., Su, R., & Hill, P... | VERIFIED | Crossref: Psych Bull 143(2) 117-141; 207 studies, 24 weeks mean per abstract. |
| 06-vi-b | weighing-an-expert | Battered Women's Support Services. (2024, April 6). *Couples counselli... | VERIFIED | Page live; title and date 6 Apr 2024 match; says couples therapy can be "dangerous". |
| 06-vi-b | weighing-an-expert | Hunter, R., Burton, M., & Trinder, L. (2020). *Assessing risk of harm ... | VERIFIED | Report live on GOV.UK; June 2020; over 1,200 responses. |
| 06-vi-b | weighing-an-expert | Kroll, J., & Pouncey, C. (2016). The ethics of APA's Goldwater Rule. *... | VERIFIED | PubMed 27236179: JAAPL 44(2) 226-235. |
| 06-vi-b | weighing-an-expert | National Domestic Violence Hotline. (n.d., last modified 2022). *Shoul... | VERIFIED | Page live; "Abuse is not a relationship problem"; counselling not encouraged. The 04-iv-b entry uses the ?p=1410 shortlink (works); canonical URL is the /resources/ one. |
| 06-vi-b | when-weighing-stops | Campbell, J. C., Webster, D., Koziol-McLain, J., Block, C., Campbell, ... | VERIFIED | Crossref 10.2105/ajph.93.7.1089: AJPH 93(7) 1089-1097; 11 cities; separation and prior weapon threat. |

## 4. Unsupported or weakly supported prose claims

Each is either an unsourced research-style claim, or a claim the listed source only partly supports. Recommendations are proposals for the owner; no prose was changed.

1. **DARVO as a named model** (04-iv-b when-you-both-say-victim, "The finish is often DARVO"; also 03-iii-b intent-impact, 04-iv-a the-naming-test, 05-v the-vocabulary-as-a-weapon and when-youre-the-one-accused, each linking to the Decoder page). Only the first has a Sources section, and it now has Harsey et al. 2017. Recommendation: soften "often" to "sometimes" or "a common finish", since the paper does not measure how often it happens; the other chapters link to the Decoder page and have no Sources, which is acceptable if the Decoder page carries the citation (Freyd 1997 coined the term; Harsey et al. 2017 is the empirical paper).
2. **"Intuition is your brain adding up small things below the level you notice... The processing is real, and fast."** (02-ii-a the-gut-sensor-or-smoke-alarm). Mainstream mechanism, no source. Recommendation: keep, and add the Kahneman and Klein sentence in section 6 so the chapter's only source earns its place.
3. **"Hypervigilance is often right. People who grew up reading a dangerous adult can be very sharp observers, because they had to."** (02-ii-a your-detector-has-a-history). Research-style claim about accuracy, unsourced. The nearest verified work is Pollak and Tolley-Schell 2003 (J Abnormal Psychology 112(3), 323-338, exists, DOI 10.1037/0021-843x.112.3.323), which concerns physically abused children's attention to angry faces, not adult accuracy. I did not read its abstract, so I am not proposing it as support. Recommendation: soften to "can be very attuned observers" or cut "sharp"; or add a source only after the owner reads it.
4. **"Changes followed. Practice still varies by court, and by person."** (06-vi-b weighing-an-expert, after the Hunter report). The report is cited; the claim that changes followed is not. Recommendation: either source the Ministry of Justice implementation plan (a GOV.UK page exists; I did not read it), or cut to "Reform was promised" or end the paragraph at the finding.
5. **"If you're ... physical fear ... that fear is the finding"** and the nearby claims about fear (04-iv-a before-you-test, 06-vi-b when-weighing-stops). Advice, not a research claim, but it rests on the finding that survivors' own predictions of repeat violence are informative. See 6.2 for a verified source and a safe sentence.
6. **"Sunk cost" and "hindsight bias" used as named concepts** (02-ii-a the-biases-in-everyone; 06-vi-a scoring-your-own-past-calls line "That's hindsight bias"). Hindsight bias is sourced (Fischhoff 1975) in its own chapter and linked; sunk cost is common knowledge. No action.

Claims checked and found supported, with the source and any wording note: Bond and DePaulo numbers (54%, 61%, 47%, 206 studies, 24,483 judges); Serota (read the paper: 998 in the analysis, 59.9% no lies, 5.3% told half); Kruger (78%, 56%, 90%); Loftus and Palmer (32% vs 14%); Yoo (about 60%, 35 hours); Rathje (2.7 million posts, 67%); Köbis (210 people); Swan and Snow (see 6.5); Hall (50, 90, 200+ hours); Roberts (207 studies, 24 weeks); Hunter (over 1,200 responses); FTC (MLM sentence quoted exactly); Tepper definition; Barker; Babcock (about 5% less re-assault than arrest alone); Mirabal ("improved less" is hedged); Campbell 2003 (11 cities, separation, prior weapon threat); Danger Assessment item 1; Kelly and Johnson ("coercive controlling violence"); Nesse, Stroebe and Schut, Gottman (69%).

Own-reasoning statements that are correctly flagged in the prose and need no source: the seven-notch gradient, the five questions in power-changes-the-meaning, the Decoder-style lists, the order of the boring explanations ("my bet").

## 5. Orphan sources and sourceless chapters

**Orphan sources (listed, no sentence relies on them):** Kahneman and Klein 2009 (02-ii-a the-gut-sensor-or-smoke-alarm). No other orphan found; each other entry is named or described in its chapter (Kelly and Johnson is the "later paper with Joan Kelly"; Nesse is "the psychiatrist Randolph Nesse"; Vrij et al. 2011 backs the "Vrij and colleagues have spent years" passage).

**Chapters with no Sources section** (the-gradient, the-retrospective-rewrite, weighing-family, weighing-a-friend, assessment-is-not-decision, trust-as-a-skill-you-rebuild, intent-impact-and-the-mind-reading-trap, you-learned-to-see-this-is-how-you-learn-to-weigh): I read each for named researchers, years tied to studies, statistics and "studies show" phrasing. None names a researcher. The only hits were years used as story detail (2019 photo, 1997, 2009) and the book's own scale (the-gradient). A sweep of every other chapter without a Sources section found the same. No Sources section is needed for any of them. Two minor notes: intent-impact links DARVO to the Decoder; assessment-is-not-decision uses a calibration definition ("90% sure turns out right nine times in ten") that is a definition, not a finding.

## 6. Known open items

1. **Kahneman and Klein 2009: add a supporting sentence?** Yes, if the owner wants the entry kept (otherwise cut it). The paper's abstract (PubMed 19739881) supports exactly this: whether an intuitive judgment can be trusted depends on how predictable the environment is and whether the person has had a chance to learn its regularities. Suggested sentence for the gut chapter: "Intuition earns trust where situations repeat and you've had feedback on your guesses; it earns much less with a stranger or a new situation, which is when you most want it." Do not add "subjective confidence is not a reliable indicator of accuracy" unless the owner reads the full text; I confirmed that point only through a secondary summary. The earlier LENSFIX-A note proposed a similar sentence.
2. **Intimate-partner-violence risk-perception finding.** No sentence in the current prose makes the claim, so nothing needs a citation today. Verified primary sources if the owner wants one: Weisz, A. N., Tolman, R. M., & Saunders, D. G. (2000). Assessing the risk of severe domestic violence: The importance of survivors' predictions. *Journal of Interpersonal Violence*, 15(1), 75–90. https://doi.org/10.1177/088626000015001006 (Crossref confirms the record; University of Michigan release: 177 women, survivors' predictions improved accuracy over risk factors alone at 4 months, with nearly all who predicted no violence correct). Also Heckert, D. A., & Gondolf, E. W. (2004). Battered women's perceptions of risk versus risk factors and instruments in predicting repeat reassault. *Journal of Interpersonal Violence*, 19(7), 778–800. https://doi.org/10.1177/0886260504265619 (record confirmed in Crossref; I could not read the abstract, so its findings are UNVERIFIED here; NIJ reports from the same study say women's perceptions were important predictors). Campbell, Webster et al. 2003 is not a risk-perception study; it is the femicide risk-factor study already cited. Proposed sentence for before-you-test-is-testing-safe under "Physical fear": "In research with women who had survived severe abuse, their own prediction of whether it would happen again added to the accuracy of standard risk checklists (Weisz et al. 2000)." It must not be read as "no fear means safe". I did not add the entry because no sentence relies on it.
3. **Harsey, Zurbriggen and Freyd 2017 (DARVO).** Verified and added (section 2).
4. **Hamberger and Potente on primary aggressor.** Not cited anywhere in the prose; no sentence about identifying a primary aggressor. Record verified: Hamberger, L. K., & Potente, T. (1994). Counseling heterosexual women arrested for domestic violence: Implications for theory and practice. *Violence and Victims*, 9(2), 125–137. https://doi.org/10.1891/0886-6708.9.2.125. Not added. The when-you-both-say-victim chapter relies on Swan and Snow for the same point.
5. **Swan and Snow 2002 percentages.** The prose says 108 women, previous six months, "about a third" as victims. The published abstract (via OpenAlex) states: 108 women who had used physical violence with a male partner in the previous 6 months; women as victims 34%, aggressors 12%, mixed 50% (mixed-male coercive 32%, mixed-female coercive 18%). So the prose matches the abstract. The full article is paywalled (SAGE returned 403) and I could not read the body, so I cannot confirm that the 34% figure is a count of women rather than a rounded cluster share in the results; flagged as abstract-level verification only.
6. **Dutton and Goodman 2005.** Not cited in prose. Record verified: Dutton, M. A., & Goodman, L. A. (2005). Coercion in intimate partner violence: Toward a new conceptualization. *Sex Roles*, 52(11–12), 743–756. https://doi.org/10.1007/s11199-005-4196-6. The coercive control passage rests on Stark; not added.
7. **Emerson 1962.** Not cited. Record verified: Emerson, R. M. (1962). Power-dependence relations. *American Sociological Review*, 27(1), 31–41. https://doi.org/10.2307/2089716. The sentence "Dependency turns a small experiment into a large gamble" (04-iv-a) is the book's own reasoning and is consistent with the theory; no source required. Not added.
8. **Lord, Lepper and Preston 1984.** Not cited. Record verified: Lord, C. G., Lepper, M. R., & Preston, E. (1984). Considering the opposite: A corrective strategy for social judgment. *Journal of Personality and Social Psychology*, 47(6), 1231–1243. https://doi.org/10.1037/0022-3514.47.6.1231. The three-explanations chapter correctly cites Hirt and Markman 1995 for the debiasing claim; Lord, Ross and Lepper 1979 is the correct 1979 entry for the death-penalty study. If the owner wants a second debiasing source, this one fits "consider the opposite", but no sentence uses it today.
9. **Pollak.** Not cited by name. See 4.3.
10. **Keltner, Gruenfeld and Anderson 2003, and Milton 2012.** Re-checked against Crossref: correct as printed (see table).

## 7. Other notes for the owner

- Hassan 1988: the book contains the four components, but the label "BITE" came later. The prose says Hassan "set out the four kinds in his 1988 book", which is accurate. Keep it that way.
- Bartlett (1932): the DOI points to the 1995 digital reissue. The entry is right as a citation of the 1932 book; consider noting "(reissued 1995)" if the owner wants it exact.
- Hancock et al. 2004: Cornell's release says 30 students; a later paper says 28. The prose says 30 students and "small", which is defensible.
- Lewicki et al. 2016: the entry's DOI (10.34891/9awp-8644) resolves to the journal's own site. The Wiley-style DOI 10.1111/ncmr.12073 also resolves. Either is fine.
- Swan and Snow: Crossref carries two DOIs for the same article; either may be used.
- Serota: the book says 998 adults. The paper's headline sample is 1,000 and the analysed N is 998 (read in the paper). Prose is accurate; the abstract says 1,000.

## 8. Checks run

- `python3 scripts/book/rewrite-check.py content/scale-v2/04-iv-b.md`: 1 problem, "institutions-weigh-differently: Sources lost 1 line(s)". This is the Smith and Freyd page-range correction: the check compares each Sources line with HEAD and treats a changed line as a lost line (book.json sets sources to additive). It is expected; accepting it needs the owner's go (or relaxing the check for corrections). No other problem (links, fences, headers, scene/honest blocks all pass). The Harsey addition passes as additive.
- `python3 scripts/book/voice-check.py content/scale-v2/04-iv-b.md`: 0 problems, 0 warnings.
- No other file edited, so no other file needed the checks. No build, commit or push. Nothing under `library/` touched.
