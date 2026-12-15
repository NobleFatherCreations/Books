# Last checks before launch (14 Dec 2026)

Repo-only pass on branch `main` (HEAD b1324b2e). **Nothing deployed, nothing committed, no live site or Netlify touched.** Web pages were read as data only. Where an organisation's own site could not be reached from this session, that is said.

Summary:

| # | Check | Result | Changed |
|---|---|---|---|
| 1 | Long After: Hourglass "open day and night" | Correct. The phone line is 24/7 on Hourglass's own helpline and services pages | Nothing |
| 2 | Festie Codex: Bunk Police address | bfrp.com is a parked domain for sale; bunkpolice.com is the real site. All four bfrp.com mentions now say bunkpolice.com | `library/wook/index.html` (source), Codex plain pages rebuilt |
| 3 | Decoder: 55 "also called" names | 41 fine; 14 flagged (3 clearly wrong or misleading, 11 looser than the "same thing" rule). Nothing deleted | Nothing |
| 4 | Remakes: dated facts | 20 items rechecked; 1 out of date (CFTC rule date in The Loop), fixed; 2 still blocked | `content/loop-v2/04-iv-a.md`, Loop rebuilt |
| 5 | NFC guide store links | Both ids are the right NFC Tools by wakdev listings | Nothing (the build comment was already gone at HEAD) |
| 6 | Festie Bible version data | Sidecar was v10, page v11, sites.json v11.1. Sidecar brought up to the page's v11 | `content/festie-bible-data.json` |

---

## 1. The Long After: Hourglass hours

**Book text** (`content/longafter-v2/12-tools.md` line 401, find-help): "Older people: UK Hourglass, 0808 808 8141. It's open day and night."

**What the organisation's own site says:**
- Hourglass, *Helpline* (https://wearehourglass.org/scotland/helpline): phone 0808 808 8141 "Available 24/7", and "available 24 hours a day, 7 days a week, 365 days a year". Text (07860 052906) and online chat are 9am to 5pm, Monday to Friday.
- Hourglass, *Hourglass Services* (https://wearehourglass.org/hourglass-services): "Our helpline and chatbot are available 24/7." Other services Monday to Friday, 9 to 5.
- The conflicting page is Hourglass, *What to do about abuse* (https://www.wearehourglass.org/what-do-about-abuse), which still says "Monday to Friday between 9am and 5pm" for the same number. It is outnumbered by the dedicated helpline page and the services page, and reads as an old page.

**Finding:** the book gives only the phone number, and the phone line is 24/7. "Open day and night" is right. **No change.**

**For the owner:** The Slow Take (00-start, outside-the-us) also gives the text number 078 6005 2906 without hours. Not wrong as written, but the text line is weekdays 9 to 5 only. If you want, add "(texts answered weekdays, 9 to 5)". The Slow Take's FACTS-TO-CHECK conflict note (line 869) is now answered by this check.

## 2. The Festie Codex: Bunk Police address

**What I found:**
- `https://bfrp.com` answers with a 302 redirect to `forsale.godaddy.com/forsale/bfrp.com`: a parked domain offered for sale. It is not Bunk Police.
- `bunkpolice.com` is the real site. Its own pages (e.g. the wholesale page, https://bunkpolice.com/?p=75758, found by web search) carry the Bunk Police name and footer "Bunk Police / Probitas LLC", sell reagent kits and fentanyl, nitazene and xylazine strips "for harm reduction purposes only", and give a privacy address on the bunkpolice.com domain. The Real Ones card already linked here.
- Direct requests to both domains from this session's shell were refused by the proxy; the redirect was read by the fetch tool.

**Changed:** `library/wook/index.html` is the Codex's source (build_wook.py reads it and writes the plain pages). Its four "bfrp.com" mentions now read "bunkpolice.com": the resource list near the top, the Safety Appendix "Where to get test kits" chip, the fentanyl-strip "Source:" line, and the Festival Safety and Harm Reduction Organizations appendix. Then `python3 scripts/seo/build_wook.py` (the normal build). 0 pages still mention bfrp.com; beacon on every page; three font files rebuilt with unchanged character maps, restored to HEAD.

**Gates:** `verify_seo.py wook` all pass; `manifest-check.py --book wook` 0 disagreements; internal links 3,613 checked, 0 broken (checker resolves clean URLs through sites.json and the hub's rewrite rules). `credit-scan.py --book wook --gate` fails on "concern troll" never credited: **same failure at HEAD**, not caused by this change.

**Rebuild side effect:** every Codex plain page's "Updated" date and JSON-LD dateModified moved from 13 to 14 Dec (the build stamps today's date). Normal for this build.

**For the owner:** `content/prose/festival.md`, `content/prose/ALL-BOOKS.md` and `content/wook-teleprompter/15-the-batch.md` (and its post file) still say bfrp.com. They are extracts and video scripts, not deployed pages, so left alone; fix the teleprompter script before it is filmed.

## 3. Pattern Decoder: the 55 "also called" names

Source: `content/decoder-v21/aliases.json` (41 techniques, 55 names) against each technique's own short definition in `content/decoder-v21/export/pattern-decoder-taxonomy.json`. The file's own rule: "Only names for the same thing, never a related idea." Judged on the established meaning of each term in psychology, logic, law, recovery or abuse-education writing; a few checked by web search (below). **Nothing deleted.**

**Clearly wrong or misleading (3):**
- **Metric Masking → "vanity metrics"**: a different idea. Eric Ries's term for numbers that look good but don't guide decisions (page views, sign-ups), not averages and colour codes that hide harm to particular people.
- **"Managed Out" Through Exhaustion → "constructive dismissal"**: a legal term of art (resigning because the employer seriously breached the contract; a claim in UK and other law, "constructive discharge" in the US). Calling the tactic by it suggests the reader has a legal claim, which depends on the facts. ("quiet firing" is a good match.)
- **Interruption Patterns → "manterrupting"**: a 2015 coinage specifically for men interrupting women. The entry is about anyone being cut off; as an alias it narrows and genders the tactic.

**Looser than "the same thing" (11): related idea, mechanism, or narrower legal or slang term:**
- Repetition as Truth → "illusory truth effect": names the bias the tactic exploits, not the tactic.
- Sunk Cost Exploitation → "sunk cost fallacy", "escalation of commitment": the bias and the target's behaviour, not the exploiting move.
- False Consensus / Social Proof Pressure → "bandwagon effect": the bias. "Appeal to popularity" or "bandwagon fallacy" names the move. (Separately, "false consensus" in psychology, Ross 1977, means overestimating how many share your view: the entry's own name may confuse a psychology reader.)
- Feigned Ignorance → "strategic ignorance": in the research literature (McGoey and others) it means choosing not to find out, not pretending not to know.
- Whataboutism → "tu quoque": the parent fallacy ("you too"); whataboutism is usually called a variant of it.
- Silence as Policy → "code of silence": a peer-enforced norm among colleagues (police, gangs) not to report one another; the entry is about a culture management builds. ("organisational silence" is exact.)
- Legal Abuse → "vexatious litigation": a court designation with its own test; not every case of post-separation legal abuse meets it. ("paper abuse", "litigation abuse" fit.)
- Weaponized Therapy-Speak → "therapy-speak": the plain habit of using therapy words, which isn't manipulation by itself.
- Process Exhaustion → "administrative burden", "sludge": public-policy names for costly friction in general; close, but broader than wearing someone out on purpose.
- Name-Calling Disguised as Humor → "just joking": the excuse line, not a name for the tactic. ("disparagement humour" is the research term and fits.)
- Intimate Image Abuse → "revenge porn": recognisable and widely searched, but survivor advocates and researchers treat it as a misleading name (it implies a motive and calls abuse "porn"). Keep for findability if you like, but not as a neutral synonym.

**Fine (41):** thought-terminating cliché (Lifton); whataboutery; false dichotomy; either/or fallacy; quiet firing; floodlighting (Brené Brown's term, used for early oversharing); covert contracts (Robert Glover); kafkatrap (Eric S. Raymond); shifting the burden of proof; shotgun argumentation; exonerative tense; "mistakes were made"; euphemistic labelling (Bandura's moral disengagement); doublespeak; self-fulfilling prophecy (Merton); overjustification effect (the entry describes the effect itself); organisational silence (Morrison and Milliken); paper abuse; litigation abuse; hush money; image-based sexual abuse (McGlynn and Rackley); non-consensual intimate images; mass reporting; tone argument; strategic incompetence; fake grassroots; dogpiling; icing someone out (informal); disparagement humour; psychological projection; co-optation (Selznick); playing the victim; self-victimisation; breadcrumbing; stringing someone along; false credentials; even-a-penny technique (Cialdini and Schroeder 1976, the study that named legitimizing paltry contributions); forced positivity; false balance; bothsidesism; playing dumb; JAQing off (real, but crude: an owner's call on register).

**Searches used:** floodlighting (Psychology Today and others, https://www.psychologytoday.com/gb/blog/a-funny-bone-to-pick/202505/the-dangers-of-floodlighting); vanity metrics (Tableau, https://www.tableau.com/learn/articles/vanity-metrics; Next Big Idea Club, Eric Ries); manterrupting (TIME, https://time.com/3666135/sheryl-sandberg-talking-while-female-manterruptions; Psychology Today); strategic ignorance (Kent academic repository, https://kar.kent.ac.uk/id/document/3183301); constructive dismissal (Acas, https://www.acas.org.uk/dismissals/constructive-dismissal). The rest from standard references.

## 4. The four remakes: dated facts

Items taken from docs/OPEN-ITEMS.md (remake sections) and each remake's FACTS-TO-CHECK / AUDIT-BACKLOG. Each checked against the organisation's or government's own page where reachable.

**The Loop (1 fixed):**
- **CFTC event-contract rule: OUT OF DATE, fixed.** Book: "The rule takes effect 60 days after publication." Federal Register, *Prediction Markets; Public Interest Determinations*, document 2026-25000 (https://www.federalregister.gov/d/2026-25000): published December 9, 2026; "The final rule is effective February 8, 2027." Now reads "The rule was published on December 9, 2026, and takes effect on February 8, 2027.", and the Federal Register entry is added to the chapter's sources. File: `content/loop-v2/04-iv-a.md` (prediction-markets-and-sweepstakes-casinos).
- ReportFraud.ftc.gov: the stored copy of the site shows a shutdown notice, but that copy is undated and Congress passed a stopgap on December 11, 2026 that averted a lapse (NPR, https://www.npr.org/2026/12/11/nx-s1-6071977/government-funding-shutdown-deadline-senate-vote; Government Executive). The book only says to report there. Unchanged; click it at deploy.
- NY One Fair Price Act (A9349): NY Senate bill page (https://www.nysenate.gov/legislation/bills/2025/A9349) still "Delivered to Governor", last action Dec 11, 2026. Book says it "wasn't signed as of December 12": still true. Unchanged.
- NY DFS BNPL rules: DFS *Regulatory Activity, Banking Law* (https://www.dfs.ny.gov/industry_guidance/regulatory_activity/banking) lists "Buy-Now-Pay-Later Lenders" under Proposed Regulations (published July 15, 2026). Book says proposed. Unchanged.
- Massachusetts SJC on Kalshi: no decision (case tracker, https://ticker-tracker.com/legal/cases/commonwealth-v-kalshi-ma, status as of Dec 12, 2026; argued May 2026; injunction stayed). Book says appeals pending in Massachusetts's highest court. Unchanged. Secondary source only; the SJC docket was not read.
- Rocket Money ($27.5M, announced Dec 10, 2026): book says the order takes effect "once a federal judge signs it", which is right whether or not it has been signed. Unchanged.
- Google ad tech: 11-xi says Judge Brinkema ordered changes, not a breakup, on September 2, 2026 (matches AdExchanger, https://www.adexchanger.com/antitrust/google-wont-have-to-break-up-its-ad-tech-business-judge-brinkema-rules/). **Owner:** 03-iii-a still ends at "A separate trial on what Google must change began in September 2025." True, but stale next to 11-xi; consider adding the outcome there.
- Match $14M (proposed order, Aug 2025): described as announced, which is accurate. Goodhart (1975) and Strathern (1997) quotes: the standard wordings; primary texts are paywalled, not reread.

**The Slow Take (all current):**
- IRS IP PIN: IRS, *Get an Identity Protection PIN* (https://www.irs.gov/identity-theft-fraud-scams/get-an-identity-protection-pin): online system offline from Nov 16, 2026 "until mid-January 2027"; six-digit; Form 15227 and in-person routes. Matches.
- No federal refund rule for payments a parent was tricked into making: still true. American Banker, July 24, 2026 (https://www.americanbanker.com/news/gop-fraud-plan-more-tools-for-banks-no-scam-liability): the House committee majority declined to shift authorized-scam liability to banks. Matches the CFA statement.
- UK Report Fraud: *Guide to reporting* (https://www.reportfraud.police.uk/guide-to-reporting/): 0300 123 2040, Monday to Friday 8am to 8pm. Book gives the number, no hours. Matches.
- Eldercare Locator: ACL contact page (https://eldercare.acl.gov/Public/About/Contact_Info/Index.aspx) and USAging (https://usaging.org/eldercareloc): 1-800-677-1116, Monday to Friday 8am to 9pm Eastern; after hours you can get a local agency's number. Matches the book exactly.
- Hourglass: see check 1.

**The Silence (current; 2 still blocked):**
- Trans Lifeline: *Hotline* (https://translifeline.org/hotline/): (877) 565-8860, Monday to Friday 1pm to 9pm Eastern, Spanish by pressing 2, no emergency services called without your explicit request; closure dates listed. Matches the book.
- USCIS / fees: eCFR 8 CFR 106.2 (https://www.ecfr.gov/current/title-8/chapter-I/subchapter-B/part-106/section-106.2, up to date as of 12/10/2026): I-918 "No fee"; I-360 fee waived for VAWA self-petitioners. USCIS I-918 page (https://www.uscis.gov/I-918) reachable as a stored copy. Book's "no fee" lines stand. The USCIS U visa humanitarian page itself was not read (unreachable before; not retried).
- EO 14168: the book's wording is hedged ("it may still be changing"). No specific claim went stale. Unchanged.
- **Still blocked:** Domestic Abuse Helpline for Men and Women (dahmw.org: robots.txt could not be read, so the fetch tool refused the page). Stays left out, as the book already does. Kjærvik and Bushman abstract: PubMed and the publisher mirror both showed a human check; not worked. The 10,189 figure still rests on Ohio State's news release.

**At Will (current):**
- NY Trapped at Work Act: NY DOL (https://dol.ny.gov/legal/taw): effective December 19, 2026, for new agreements (and new or amended terms) from that date; DOL fines $1,000 to $5,000; no private right of action. Matches the book.
- H-1B 60-day grace period: still a proposed rule (FR Sep 11, 2026, doc 2026-18631); no final rule found in search (law-firm trackers). Book says proposed. Unchanged.

**Rebuild and gates:** `python3 scripts/book/build_book.py loop`; `remake-audit.py loop --all --written`: 74 chapters, 0 failing, 4 warnings (same kind as before); `pipeline.sh --book loop --fast`: complete (manifest 0, beacon 0 changed, SEO pass, credit gate pass); internal links in `library/_undeployed/loop-v5`: 6,793 checked, 0 broken. The build restamped every Loop page's date to 14 Dec; `content/loop-v2/READABILITY.md` (a report) moved by 7 words. No fonts changed.

## 5. NFC guide: store links

`workshop/nfcguide/index.html` links `https://apps.apple.com/app/nfc-tools/id1252962749` and `https://play.google.com/store/apps/details?id=com.wakdev.wdnfc`.
- Web search shows App Store listings titled "NFC Tools" with id1252962749 in many countries (e.g. https://apps.apple.com/gb/app/nfc-tools/id1252962749).
- Web search shows the Play listing https://play.google.com/store/apps/details?id=com.wakdev.wdnfc and the developer page id=wakdev.
- NFC Forum, *NFC Tools for iOS and Android* (https://nfc-forum.org/product-showcase/nfc-tools-for-ios-and-android/): made by WAKDEV, Play link with id com.wakdev.wdnfc.

**Both are right. No change.** The "VERIFY BEFORE PUBLISHING" comment that LAUNCH-CHECKLIST NF8 failed on is already gone at HEAD (commit b1324b2e). Still open from that section: nothing from this check.

## 6. The Festie Bible: version data

**Before:**

| Where | Version | Updated | Changelog entries |
|---|---|---|---|
| `content/festie-bible-data.json` (sidecar, the content source) | v10 | 2026-09-17 | 10 (v10…v1) |
| `library/festival/index.html` inline FESTIE_DATA (what readers see; = live v11) | v11 | 2026-11-08 | 11 (v11…v1) |
| `sites.json` festival | v11.1 | | 12 (v11.1, 8 Dec "Built, not deployed…", …v1) |
| `scripts/seo/build_festival.py` BOOK["version"] (plain pages' JSON-LD) | v11.1 | | |

Why: `build_festival.py` writes the v11 entry into the page only (lines 184-195), never into the sidecar, so `festie-check.py --inline` reported SYNC (page vs sidecar) and "page badge says v10" (it reads the sidecar).

**Changed:** the sidecar now carries the page's own v11 data (version v11, updated 2026-11-08, the v11 changelog entry, word for word from the page). That is plainly right: it is what is live. Formatting kept (9 lines changed). Rebuilt with `festie-build.py` ("page already matches the data") and `build_festival.py`: the page content is unchanged; the only differences were today's date stamps and four font files with unchanged character maps, so `library/festival` was restored to HEAD. Internal links: 15,745 checked, 0 broken.

**Still disagreeing (expected, for the deploy):** `festie-check.py --inline` now reports only "page badge says v11, sites.json says v11.1" and "11 vs 12 changelog entries". Not bumped, as asked. At deploy: write the v11.1 and v11.2 reader entries into `content/festie-bible-data.json` (the v11.1 summary in sites.json is an internal note, not reader text), set version v11.2, set `build_festival.py` BOOK["version"] and sites.json to v11.2, run `festie-build.py`, `build_festival.py`, `festie-check.py --inline` until clean.

## Files changed

- `library/wook/index.html` (source) and the Codex plain pages and `library/wook/sitemap.xml` (rebuilt by build_wook.py; content change on the 5 pages that named bfrp.com, date stamps on the rest)
- `content/loop-v2/04-iv-a.md`; `library/_undeployed/loop-v5/*` and its sitemap (rebuilt); `content/loop-v2/READABILITY.md` (regenerated report)
- `content/festie-bible-data.json`
- `docs/LAST-CHECKS-2026-12-14.md` (this file); `docs/OPEN-ITEMS.md` (results noted)
