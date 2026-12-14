# Instruction ledger: what you asked for, and what was actually done

Date: 14 December 2026. Checked against the built files on branch `main`. Nothing was changed except this file.

Sources read in full: every message you wrote in the main chat from 8 Dec on, and every message of yours in the fixes thread (including the ones quoted in relays). Claude's own notes and reports were used only as leads. A row is **Done** only where I found it myself in the built files with a search or a script. Anything only a browser can confirm is **Not verified**. This machine has no browser. Nothing from this round is live: `docs/STATUS.md` was last generated on 8 Dec 06:12 UTC and shows no deploy since. That is why every deploy row is **Held**.

## Counts

| Status | Rows |
|---|---|
| Not done | 10 |
| Partly done | 23 |
| Not verified | 23 |
| Held | 27 |
| Done | 82 |
| **Total** | 165 |

What the statuses mean: **Done** = found in the built files. **Partly done** = some of it is in the files, some is not. **Not done** = not in the files. **Not verified** = needs a browser or a human read, or there is nothing in the files to check. **Held** = waiting for a deploy or for your decision.

## Everything that is not Done

All of them, worst first: Not done, then Partly done, then Not verified, then Held.

### Not done (10)

| Your words | Book or books | Proof / what is missing |
|---|---|---|
| Same message: "Design perfect psychological tone ... around this audience" | The Repair | No design work on the remake. You said on 14 Dec that Claude Code handles design, so it is not started here. |
| Round 3, "15a": put the Noble Codex source in Books, just for me | Noble Codex | Nothing in other/ (only reaction-map). The notes say it lives only in the old session that built it. |
| Round 3, "11": up-to-date share image | Homepage | The homepage share image (hub/og.png) was put back as it was, not redrawn. |
| Round 1, "3a": a private preview link for each book | All books | No preview was made for any book. |
| Round 3, "11": all books get new, up-to-date share images | All books | No share image was redrawn since 8 Dec except four remake images patched by hand (At Will, Loop, Silence, Slow Take). Old counts remain (Fractal 26, Weighing 38, Slow Take 75). Rendering needs a browser. |
| Ready-for-professional-review checklist must pass before any deploy (8 Dec): page weight | All books | Main pages are still heavy: Codex 13.8 MB, Fractal 7.7 MB, Feminine 4.4 MB, Playground 4.2 MB, Decoder 3.8 MB, Fracture 3.3 MB, Root 2.8 MB, Festie Bible 2.7 MB. |
| "ensure the design pass ... runs through every single skill and mcp ... award winning unique design" (11 Dec) | Process | Designs were picked on paper with no screenshots (no browser); you called all four "generic slop design" on 14 Dec. |
| "audit the design stage of each book to ensure every design skill was run ... award winning dynamic interactive book" (12 Dec) | Process | The design audit has no browser evidence; the designs were rejected. |
| "not repeat the same design fail ... look at the weighing and long after" (14 Dec) | Process | The remakes were not redesigned to that bar. |
| Never install anything without your go-ahead (standing safety rule) | Process | The Python packages markdown, fontTools and brotli are installed in the work environment. The notes say Claude installed them without asking. |

### Partly done (23)

| Your words | Book or books | Proof / what is missing |
|---|---|---|
| Ready-for-review checklist, "version notes" (8 Dec) | The Long After | The on-page Updates list still ends at v6.1 (8 Dec). The repo build has changed since then; the v6.2 line is left for deploy day. |
| Round 3, "13a": discreet mode makes the tab title "Reading" | The Weighing | library/scale/index.html sets the title to "Notes", not "Reading". Claude reported this book as already saying "Reading"; that was wrong. |
| Round 3, "6a": Claude checks the 55 "also called" names against sources | Pattern Decoder | The 3 wrong names were removed from the source list (content/decoder-v21/aliases.json). The built Decoder still shows "manterrupting", "vanity metrics" and "constructive dismissal" (instruments/playbook/site/index.html), so it needs a rebuild. 11 looser names were kept for you to judge. |
| "why did you overlook the repair?" (14 Dec) | The Repair | A remake was started only after you asked. It was the one book never remade. |
| "start building the repair into its fullest best version ... for the reader who would read it (narcissists or manipulators) ... does not sugar coat anything" (14 Dec) | The Repair | content/repair-v2 plans 91 chapters; 19 are written in the new voice so far (14 Dec) and the rest are being written file by file. The preview build library/_undeployed/repair-v5 has no email, AI or review line, help footer or not-professional line yet. Work is held. |
| Round 2, "5a": a short page pointing to body-safety resources | Playground Protectors | Added as a "For body safety" card on the Resources page (resources.html), naming Darkness to Light, Childhelp and 911. It is a card, not a page of its own. |
| Round 2, "8a": check PLUR, the harm-reduction lines and the researcher credits | The Festie Codex | PLUR is credited to Frankie Bones; ICSA now points to internationalculticstudies.org; Bunk Police is bunkpolice.com. But "All fifty US states have some form as of 2026" is still in library/wook/index.html and the-safety-appendix-master.html, though Claude reported that fixed. |
| Round 4: "I do have 30 sectors ... finish all sources needed" | The Fractal | The new sectors' figures were checked. Figures that could not be confirmed say "by some estimates". Three secondary sources and the stage grouping are waiting on you. Each chapter still has no outside-source list. |
| Round 4, "15": "book was written and hasn't been graded yet" | The Sacred Divide | The built line says "These grades haven't been reviewed yet, and the institutions haven't been asked to reply." That is not your sentence. Claude asked whether it matched and got no answer. |
| Round 3, "17": full SEO, including The Root | The Root | A main heading, search address and share tags are added. The share image is still the tall portrait cover, not a wide card. |
| "Begin rebuilding the full books on the list ... at will ... first" (10 Dec) | At Will | Built as library/_undeployed/atwill-v5 (87 pages, 83 chapters, up from 47). Not live; held for the design protocol. |
| Round 1, "5a": keep Claude's remake calls: cover as a small picture under Updates | At Will | In At Will v5 the cover is still at the top of the start page, not under Updates. The other three remakes have it under Updates. |
| "For this book and the 3 others": full remake | The Silence | Built as library/_undeployed/silence-v5 (85 pages, 81 chapters). Not live; held for design. |
| "For this book and the 3 others" (10 Dec): full remake | The Slow Take | Built as library/_undeployed/slowtake-v5 (80 pages, 76 chapters). Not live; held. |
| "For this book and the 3 others" (10 Dec): full remake | The Loop | Built as library/_undeployed/loop-v5 (78 pages, 74 chapters). Not live; held. |
| Round 3, "2": hide the Listening Room | Homepage and every book | Gone from the homepage (hub/catalogue-redesign.html has no Listening Room section). Still listed in the catalogue menu of every book page (about 2,700 pages). |
| Round 3, "13a": discreet mode titles the tab "Reading" | All books | "Reading" in The Long After and the four remakes. The Weighing says "Notes". |
| Round 3, "17": full SEO optimization | All books | Every book page has one main heading and a whole-sentence search description (checked by script). The Fractal² Entertainment folder still fails. Share images are stale. |
| Round 4, "6a": help footer, small, only where applicable; not kids, religion, Fractal or Fracture | All books | On Long After, Weighing, Decoder, Feminine, Repair, the four remakes, homepage and About; correctly off Playground, Sacred Divide, Fractal and Fracture. Claude also left it off the Festie Codex and Festie Bible, which you did not exclude. |
| "before we deploy live ... audit each book and the home page knowing I'm reaching out to many professionals" (13 Dec) | All books | A written audit was done and most items fixed (above). The browser checks it calls for (screenshots, overflow, motion, accessibility) never ran. |
| "What is left before a final audit checklist showing every book ... ensure nothing missed" (13 Dec) | All books | docs/LAUNCH-CHECKLIST.md exists. Your 14 Dec message says you still lack the list of what you don't have; this ledger is the answer. |
| Round 4: "Audit to ensure all the previous fixes will be launched as well" | All books | The fixes are in the repo builds (above). The Decoder still needs a rebuild to pick up the alias fix. Nothing is live. |
| "Do every book change that needs no confirmation; keep them ready to deploy when I say so" (8 Dec) | Process | Many changes are made (above). Browser gates and share images, which "ready to deploy" needs, are not done. |

### Not verified (23)

| Your words | Book or books | Proof / what is missing |
|---|---|---|
| "Long After and Weighing: polish only, no redesign" (8 Dec, pasted plan) | The Long After | Same skin rebuilt in library/longafter (102 pages). Whether it still looks the same needs a browser. |
| "The shared builder must rebuild The Long After identically" (8 Dec) | The Long After | Not run: running the proof script rewrites files, and this check was not allowed to change them. The repo notes say the proof now fails by design, because the shared engine is the only builder left. |
| "Long After and Weighing: polish only, no redesign" (8 Dec) | The Weighing | library/scale rebuilt on its usual v8 skin (73 pages). Looks need a browser. |
| Round 2, "1a": send rhyme samples first | The Weighing | Said to be sent in chat. There is nothing to check in the files. |
| Round 4, "11a": 911, 988 and the DV hotline on the first screen | The Weighing (see proof) | library/scale/index.html: "In danger right now? ... Call 911, call or text 988 ... 1-800-799-7233" sits 65 words from the top. Whether that is the first screen on a phone needs a browser. Claude applied this to The Weighing, where the words lived. The Long After only got the About line; if you meant The Long After, this was misread. |
| "Decoder (bring back lost work)" (8 Dec) | Pattern Decoder | I could not tell from the files which lost work this means. Repo v23 was built 8 Dec; live is still v22. |
| Round 2, "8a": "show me the changes" | The Festie Codex | Said to be listed for you in chat; nothing in the built files can show it. |
| Round 4, "8a": festival lines are true; keep | The Festie Bible | I could not tell from the files which lines this covers, so I could not confirm they are untouched. |
| Round 5, "All a": Intermittent Reinforcement stays under Confuse | The Fractal | Kept as it was, so there is no edit to point to. I did not check all 30 sector groupings. |
| Round 2, "13a": keep the long sentences | The Fractal | No splitting pass shows in the notes, but I did not count the long sentences. |
| "each book gets every fix ... sources" (8 Dec) | The Fracture | The notes say Episodes 9 and 10 still have no source lists. I did not check this in the files. |
| Intake: "Best friend" | At Will | Voice is a judgement for a human reader. |
| Intake: "use psychological principles ... so it lands and helps people" | At Will | Needs a human read. |
| Round 1, "5a": Loop visit-counter wording | The Loop | I did not confirm which wording was approved. |
| Round 3, "17": tell me which book in the ~20,009-page range isn't finished | Fractal² | Answered in chat (Fractal², 691 pages); nothing to check in files. |
| Same: the form actually emails you | Homepage | Needs the email notification set in Netlify; that setting is outside the repo. |
| "do [the] switch yourself for the message box" (thread, 13 Dec) | Homepage | Claude says it turned form detection on in Netlify (a live setting). Nothing in the repo can show it. |
| "elaborate and make it beautiful and polished" (13 Dec) | About page | Text is longer; how it looks needs a browser. |
| Same checklist: accessibility and readability checks | All books | Need a browser; never run this round. |
| "how to have Claude Code review before pushing live" (13 Dec) | All books | You said "It's running"; no result is in the repo. |
| "how did you audit; what gaps can you do yourself; list everything done" (10 Dec) | Process | Answered in chat; nothing to check in files. |
| "do the whole book, audit, and design ... audit and steelman your outputs ... no ai slop and sourced fully ... use the highest level agent and any skill or mcp" (10 Dec) | Process | Writing quality, steelmanning and which skills ran cannot be checked in the built files. |
| "ask me a series of questions ... help me understand how everything was addressed" (13 Dec) | Process | Five rounds were asked in chat and your answers are applied (see rows above); the explaining part cannot be checked in files. |

### Held (27)

| Your words | Book or books | Proof / what is missing |
|---|---|---|
| Round 1, "4 a": The Long After goes first | The Long After | docs/STATUS.md (8 Dec) shows no deploy since; nothing from this round is live. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Weighing | No deploy since 8 Dec (docs/STATUS.md). |
| "getting all books fixed and deployed one by one" (8 Dec) | Pattern Decoder | No deploy since 8 Dec. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Repair | Held: you chose the remake (14 Dec). Nothing deploys until you review it and say "deploy The Repair". |
| "getting all books fixed and deployed one by one" (8 Dec) | The Sovereign Divine Feminine | No deploy since 8 Dec. |
| "getting all books fixed and deployed one by one" (8 Dec) | Playground Protectors | No deploy since 8 Dec. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Festie Codex | No deploy since 8 Dec. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Festie Bible | No deploy since 8 Dec. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Fractal | No deploy since 8 Dec. Its share image still says 26 sectors. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Fracture | No deploy since 8 Dec. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Sacred Divide | No deploy since 8 Dec. The PDFs and the Updates entry need rebuilding on deploy day. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Root | Live still says 349 tactics and 25 traditions (docs/STATUS.md); the repo says 335. |
| "getting all books fixed and deployed one by one" (8 Dec) | NFC guide | No deploy since 8 Dec. The live page has no visit counter; the repo copy has it. |
| "getting all books fixed and deployed one by one" (8 Dec) | At Will | Held for the design protocol (14 Dec). |
| "getting all books fixed and deployed one by one" (8 Dec) | The Silence | Held for the design protocol. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Slow Take | Held for the design protocol. The share image still says 75 chapters. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Loop | Held for the design protocol. |
| "then Listening Room, Shop, Press, Casting, NFC guide" (8 Dec order) | Listening Room, Shop, Press, Casting | Nothing deployed since 8 Dec. |
| "Homepage after A+B so its counts are right"; Round 1, "4a" homepage last | Homepage | No deploy since 8 Dec. |
| Round 1, "4a": deploy order (Long After, the other ten, four remakes, homepage last) | All books | No deploy since 8 Dec (docs/STATUS.md, generated 8 Dec 06:12). |
| "Look over Book Flow V4 to begin getting all books fixed and deployed one by one" (8 Dec) | Process | Fixed in the repo; none deployed since 8 Dec. |
| "begin with the easiest and quickest deploys" (8 Dec) | Process | No deploys. |
| "One book at a time" (8 Dec) | Process | Nothing has been deployed since 8 Dec. |
| Visual-First protocol (14 Dec): Gate 1 three directions, five prompts, five public-domain assets, then stop | Process | Not run for the remakes. Held after your 14 Dec message "I didn't ask you to design Claude will handle it". |
| Visual-First protocol: Gate 2 comps with screenshots at 390x844 and 1440x900, light and dark | Process | No comps or screenshots for the remakes; this machine has no browser. |
| Visual-First protocol: Gate 3 jury score 9/10 and a technique ledger | Process | Not run. |
| Visual-First protocol: motion (GSAP, ScrollTrigger, spring physics, reduced motion) | Process | None of that motion code is in any remake build. |

## Full ledger

### By book

#### The Long After

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "Long After and Weighing: polish only, no redesign" (8 Dec, pasted plan) | The Long After | **Not verified** | Same skin rebuilt in library/longafter (102 pages). Whether it still looks the same needs a browser. |
| "each book gets every fix (credits, sources, SEO, safety wording, legal wording) before its one deploy" (8 Dec) | The Long After | **Done** | library/longafter: "Terms and who coined them" and every source in all.html and all-sources.html; every page has exactly one main heading and a search description that is a whole sentence; licence on 101 of 102 pages; not-professional-help line on 101; help numbers footer on 101; 988 Suicide & Crisis Lifeline and Deaf Hotline named. |
| "The shared builder must rebuild The Long After identically" (8 Dec) | The Long After | **Not verified** | Not run: running the proof script rewrites files, and this check was not allowed to change them. The repo notes say the proof now fails by design, because the shared engine is the only builder left. |
| Ready-for-review checklist, "privacy" (8 Dec): private search | The Long After | **Done** | library/longafter/index.html: the search box has no name, so typed words never go into the address. |
| Ready-for-review checklist, "version notes" (8 Dec) | The Long After | **Partly done** | The on-page Updates list still ends at v6.1 (8 Dec). The repo build has changed since then; the v6.2 line is left for deploy day. |
| Round 1, "4 a": The Long After goes first | The Long After | **Held** | docs/STATUS.md (8 Dec) shows no deploy since; nothing from this round is live. |

#### The Weighing

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "Long After and Weighing: polish only, no redesign" (8 Dec) | The Weighing | **Not verified** | library/scale rebuilt on its usual v8 skin (73 pages). Looks need a browser. |
| "each book gets every fix ... before its one deploy" (8 Dec) | The Weighing | **Done** | library/scale: one main heading and a whole-sentence search description on all 73 pages; "A thinking tool, not a diagnosis, legal or therapeutic advice" and the help numbers on every page; licence on 73; email on 2 pages. |
| Round 2, "1a": send rhyme samples first | The Weighing | **Not verified** | Said to be sent in chat. There is nothing to check in the files. |
| "1a" (13 Dec): the rhymes ship | The Weighing | **Done** | The rhyme couplets are in the built pages, e.g. library/scale/what-is-evidence.html "Record, observe, infer, feel: four rungs on the stair." They go out with the next deploy. |
| Round 4, "11a": 911, 988 and the DV hotline on the first screen | The Weighing (see proof) | **Not verified** | library/scale/index.html: "In danger right now? ... Call 911, call or text 988 ... 1-800-799-7233" sits 65 words from the top. Whether that is the first screen on a phone needs a browser. Claude applied this to The Weighing, where the words lived. The Long After only got the About line; if you meant The Long After, this was misread. |
| Round 4, "11a": "that's crazy" becomes "that was impossible" | The Weighing | **Done** | "Everyone told me that was impossible" is in 4 Weighing pages; "that's crazy" is gone. |
| Round 3, "13a": discreet mode makes the tab title "Reading" | The Weighing | **Partly done** | library/scale/index.html sets the title to "Notes", not "Reading". Claude reported this book as already saying "Reading"; that was wrong. |
| Round 4, "6a": help footer where applicable | The Weighing | **Done** | Help numbers footer on all 73 pages. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Weighing | **Held** | No deploy since 8 Dec (docs/STATUS.md). |

#### Pattern Decoder

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "Decoder (bring back lost work)" (8 Dec) | Pattern Decoder | **Not verified** | I could not tell from the files which lost work this means. Repo v23 was built 8 Dec; live is still v22. |
| "fixes of counts for decoder" (8 Dec) | Pattern Decoder | **Done** | instruments/playbook/site/index.html says "All 335 tactics". Live still says 310 in one place (docs/STATUS.md) until it is deployed. |
| Round 3, "6a": Claude checks the 55 "also called" names against sources | Pattern Decoder | **Partly done** | The 3 wrong names were removed from the source list (content/decoder-v21/aliases.json). The built Decoder still shows "manterrupting", "vanity metrics" and "constructive dismissal" (instruments/playbook/site/index.html), so it needs a rebuild. 11 looser names were kept for you to judge. |
| Round 3, "7a": add a Leave button | Pattern Decoder | **Done** | Leave button on all 493 pages (Escape twice as well). |
| Round 3, "7a": private search | Pattern Decoder | **Done** | The search text is kept only in the page; the address shows only "#/search". |
| "each book gets every fix" (8 Dec): safety wording | Pattern Decoder | **Done** | Every plain page: "A reading aid, not a diagnosis, a legal opinion or therapy", 911, 988 and 1-800-799-7233. |
| "getting all books fixed and deployed one by one" (8 Dec) | Pattern Decoder | **Held** | No deploy since 8 Dec. |

#### The Repair

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "Repair (normal polish)" (8 Dec) | The Repair | **Done** | library/repair: not-therapy line, licence, Leave button on 49 pages, help numbers on 50, email, related-books line, AI and review lines. |
| Round 2, "10a": add 988 and 911 | The Repair | **Done** | library/repair/index.html: "911 in the US" (5 places) and "call or text 988" (7 places). |
| Round 2, "11a": chapter 38 is about deciding whether to apologise, not contacting | The Repair | **Done** | index.html: "This chapter is not a guide to reaching them" and "Nothing in this chapter is a reason to contact them." |
| Round 2, "12 no idea" (WACDVIP) | The Repair | **Done** | No "WACDVIP" anywhere in library/repair/index.html; the reference was dropped. |
| Round 4, "1 add it to divine fem and repair" (Leave button) | The Repair | **Done** | Leave button on index.html and on 48 chapter pages plus contents. |
| "why did you overlook the repair?" (14 Dec) | The Repair | **Partly done** | A remake was started only after you asked. It was the one book never remade. |
| "start building the repair into its fullest best version ... for the reader who would read it (narcissists or manipulators) ... does not sugar coat anything" (14 Dec) | The Repair | **Partly done** | content/repair-v2 plans 91 chapters; 19 are written in the new voice so far (14 Dec) and the rest are being written file by file. The preview build library/_undeployed/repair-v5 has no email, AI or review line, help footer or not-professional line yet. Work is held. |
| Same message: "Design perfect psychological tone ... around this audience" | The Repair | **Not done** | No design work on the remake. You said on 14 Dec that Claude Code handles design, so it is not started here. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Repair | **Held** | Held: you chose the remake (14 Dec). Nothing deploys until you review it and say "deploy The Repair". |

#### The Sovereign Divine Feminine

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 2, "7a": the mirror scene never advises confronting | The Sovereign Divine Feminine | **Done** | library/feminine/index.html: "The scenes are not advice to confront anyone." "You confront them" is now "Maybe you finally name what happened". |
| Round 2, "7a": define who "woman" means | The Sovereign Divine Feminine | **Done** | "When this book says “woman,” it means every woman, trans women included ..." |
| Round 2, "7a": mark the spiritual frame optional | The Sovereign Divine Feminine | **Done** | "The spiritual language is offered, not required." |
| Round 4, "10a": a warning before "My phone and passwords are private" | The Sovereign Divine Feminine | **Done** | "A word of care: Before you use this line: saying it to a partner who checks your phone can make things more dangerous ..." sits right before the line. |
| Round 4, "1 add it to divine fem and repair" (Leave button) | The Sovereign Divine Feminine | **Done** | Leave button on all 48 chapter pages; a Leave button in the reading app. |
| Round 4, "6 a": help footer where applicable | The Sovereign Divine Feminine | **Done** | "In danger now? Call 911 ..." on all 48 pages. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Sovereign Divine Feminine | **Held** | No deploy since 8 Dec. |

#### Playground Protectors

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "Playground (safety wording first)" (8 Dec) | Playground Protectors | **Done** | library/children/index.html: Childhelp 1-800-422-4453, the DV hotline, a not-professional line on all 37 pages. |
| Round 2, "5a": a short page pointing to body-safety resources | Playground Protectors | **Partly done** | Added as a "For body safety" card on the Resources page (resources.html), naming Darkness to Light, Childhelp and 911. It is a card, not a page of its own. |
| Round 2, "6b": no Leave button | Playground Protectors | **Done** | No Leave or quick-exit button in library/children. |
| Round 2, "4a": Shaela is invented; keep it | Playground Protectors | **Done** | "Shaela" appears 300 times, the same as on 8 Dec. |
| Round 4, "9b": keep the ages and villain names (Amy, Bryant) as they are | Playground Protectors | **Done** | "Amy" 89 and "Bryant" 100 times, unchanged since 8 Dec; no age wording changed. |
| Round 4, "6": no help footer on the kids book | Playground Protectors | **Done** | No "In danger now" footer in library/children. |
| Round 1, "1a": keep the no-edits licence (reword "All rights reserved") | Playground Protectors | **Done** | "All rights reserved" is gone; CC BY-NC-ND 4.0 line in index.html. |
| "getting all books fixed and deployed one by one" (8 Dec) | Playground Protectors | **Held** | No deploy since 8 Dec. |

#### The Festie Codex

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 2, "8a": check PLUR, the harm-reduction lines and the researcher credits | The Festie Codex | **Partly done** | PLUR is credited to Frankie Bones; ICSA now points to internationalculticstudies.org; Bunk Police is bunkpolice.com. But "All fifty US states have some form as of 2026" is still in library/wook/index.html and the-safety-appendix-master.html, though Claude reported that fixed. |
| Round 2, "8a": "show me the changes" | The Festie Codex | **Not verified** | Said to be listed for you in chat; nothing in the built files can show it. |
| Round 1, "1a": no-edits licence (copyright meta) | The Festie Codex | **Done** | The copyright tag in the page head reads "Free to share with credit under CC BY-NC-ND 4.0." |
| "getting all books fixed and deployed one by one" (8 Dec) | The Festie Codex | **Held** | No deploy since 8 Dec. |

#### The Festie Bible

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 5, "All a": "one of the most dangerous parts" | The Festie Bible | **Done** | library/festival (3 pages): "The drive home is one of the most dangerous parts of a festival weekend". |
| Round 4, "8a": festival lines are true; keep | The Festie Bible | **Not verified** | I could not tell from the files which lines this covers, so I could not confirm they are untouched. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Festie Bible | **Held** | No deploy since 8 Dec. |

#### The Fractal

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "No surveillance fractal make mirror the 30th" (13 Dec); "Yes from surveillance" | The Fractal | **Done** | library/fractal/index.html: "Sector 30 of 30 ... The Mirror"; no Surveillance page; the only mention left is an old 5 Aug update note. |
| "Ensure you reformat the script into written version" (13 Dec) | The Fractal | **Done** | technology.html, dating-sexuality-and-romance.html and child-welfare-foster-care-and-adoption.html are written chapters. |
| "Yes" (13 Dec): use the checked figures, keep my wording | The Fractal | **Done** | The Meta line now reads "about $68 in revenue in the last three months of 2023"; the old "$600 per year" is gone. It is a quarterly figure, not an annual one. |
| Round 4: "I do have 30 sectors ... finish all sources needed" | The Fractal | **Partly done** | The new sectors' figures were checked. Figures that could not be confirmed say "by some estimates". Three secondary sources and the stage grouping are waiting on you. Each chapter still has no outside-source list. |
| Round 5, "All a": numbers say "by some estimates" | The Fractal | **Done** | "By some estimates" appears 20 times in index.html; other figures say "by some accounts" or similar. |
| Round 5, "All a": Child Welfare safety note, Dating content note | The Fractal | **Done** | Child Welfare: "if a child is in danger, reporting it is still the right thing to do". Dating: "this sector covers sexual violence, coercion and stalking". |
| Round 5, "All a": Intermittent Reinforcement stays under Confuse | The Fractal | **Not verified** | Kept as it was, so there is no edit to point to. I did not check all 30 sector groupings. |
| Round 4, "12a": the DSM paragraph framed as my view | The Fractal | **Done** | "In my view, the expansion of the DSM ..." (3 places). |
| Round 4, "12a": fix leftover "series" wording | The Fractal | **Done** | The book no longer calls itself a series. Left: "the full 40+ hour series" (your videos), and a card that calls The Fracture "a 12-part interactive series". |
| Round 2, "13a": keep the long sentences | The Fractal | **Not verified** | No splitting pass shows in the notes, but I did not count the long sentences. |
| Round 2, "14": the six errors, "check because I put disclaimers" | The Fractal | **Done** | Disclaimers on every sector page ("the author's interpretation, not legal, medical, psychological or financial advice"). Counts now 30 sectors and 2,640 examples. A "by design" note was added. |
| Round 3, "4": the Fractal entertainment page stays off the homepage | The Fractal | **Done** | No /fractal/entertainment link on hub/catalogue-redesign.html. |
| Round 4, "6": no help footer on The Fractal | The Fractal | **Done** | No "In danger now" footer in library/fractal. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Fractal | **Held** | No deploy since 8 Dec. Its share image still says 26 sectors. |

#### The Fracture

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 2, "3": "it's all open public knowledge so keep it" (political tone) | The Fracture | **Done** | Only line-level edits since 8 Dec (notice, 988 name, episode count, Sarah line); no tone rewrite. |
| Round 2, "2b": 988 stays lower down | The Fracture | **Done** | The first 988 in library/fracture/index.html is about 544 words in, with no top banner. |
| Round 4, "6": no help footer on The Fracture | The Fracture | **Done** | No "In danger now" footer in library/fracture. |
| Round 5, "All a": Sarah's Tuesday new line | The Fracture | **Done** | "Shoulders rise. Something in her drops. Shame ..." in index.html and sarahs-tuesday.html. |
| "each book gets every fix ... sources" (8 Dec) | The Fracture | **Not verified** | The notes say Episodes 9 and 10 still have no source lists. I did not check this in the files. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Fracture | **Held** | No deploy since 8 Dec. |

#### The Sacred Divide

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 2, "9b": grades are "your judgment as of Dec 2026, sourced later" | The Sacred Divide | **Done** | All 35 pages: "Every grade on these pages is my own judgment as of December 2026 ..." |
| Round 2, "2b": 988 stays lower down | The Sacred Divide | **Done** | No 988 on the front page; on tradition pages it is in "Where to get help" (about 2,850 words in on Catholicism). |
| Round 4, "15": "book was written and hasn't been graded yet" | The Sacred Divide | **Partly done** | The built line says "These grades haven't been reviewed yet, and the institutions haven't been asked to reply." That is not your sentence. Claude asked whether it matched and got no answer. |
| Round 5, "All a": "in every case I found, crazy wisdom was never used to explain" | The Sacred Divide | **Done** | library/faith/tibetan-buddhism.html. |
| Round 4, "4 no need to soften" ("every claim sourced") | The Sacred Divide | **Done** | The front page still says "every claim sourced". |
| Round 4, "6": no help footer on the religion book | The Sacred Divide | **Done** | No "In danger now" footer in library/faith. Each page keeps its older Quick exit button. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Sacred Divide | **Held** | No deploy since 8 Dec. The PDFs and the Updates entry need rebuilding on deploy day. |

#### The Root

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 3, "1": a not-therapy note only, no 988 | The Root | **Done** | instruments/shadowroot/index.html: "It is not therapy or medical advice, and it does not replace help from a qualified professional."; no 988. |
| Round 4, "14a": "If this brings up more than you can hold, stop here" | The Root | **Done** | In index.html, but in one place only: before the first anger question ("Who taught you your anger was too much"). The "Childhood" origin question has no pause line. |
| Round 3, "17": full SEO, including The Root | The Root | **Partly done** | A main heading, search address and share tags are added. The share image is still the tall portrait cover, not a wide card. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Root | **Held** | Live still says 349 tactics and 25 traditions (docs/STATUS.md); the repo says 335. |

#### NFC guide

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 3, "3a": the no-edits licence line | NFC guide | **Done** | workshop/nfcguide/index.html: CC BY-NC-ND 4.0 line. |
| Round 3, "17": full SEO, including the NFC guide | NFC guide | **Done** | Search description, search address and share tags in index.html; the 404 page has a description. |
| "getting all books fixed and deployed one by one" (8 Dec) | NFC guide | **Held** | No deploy since 8 Dec. The live page has no visit counter; the repo copy has it. |

#### At Will

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "Begin rebuilding the full books on the list ... at will ... first" (10 Dec) | At Will | **Partly done** | Built as library/_undeployed/atwill-v5 (87 pages, 83 chapters, up from 47). Not live; held for the design protocol. |
| Intake: "Best friend" | At Will | **Not verified** | Voice is a judgement for a human reader. |
| Intake: "US" | At Will | **Done** | Start page: "The coercive workplace, US edition". |
| Intake: "full coverage" | At Will | **Done** | 83 chapters in 9 parts built, up from 47. |
| Intake: "use psychological principles ... so it lands and helps people" | At Will | **Not verified** | Needs a human read. |
| Round 1, "5a": keep Claude's remake calls: cover as a small picture under Updates | At Will | **Partly done** | In At Will v5 the cover is still at the top of the start page, not under Updates. The other three remakes have it under Updates. |
| "getting all books fixed and deployed one by one" (8 Dec) | At Will | **Held** | Held for the design protocol (14 Dec). |

#### The Silence

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "For this book and the 3 others": full remake | The Silence | **Partly done** | Built as library/_undeployed/silence-v5 (85 pages, 81 chapters). Not live; held for design. |
| Round 1, "5a": Silence keeps "Copy a reply" | The Silence | **Done** | 122 "Copy" buttons in silence-v5; the Share button is gone. |
| Round 1, "5a": one chapter count | The Silence | **Done** | Every count in silence-v5 says 81 chapters. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Silence | **Held** | Held for the design protocol. |

#### The Slow Take

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "For this book and the 3 others" (10 Dec): full remake | The Slow Take | **Partly done** | Built as library/_undeployed/slowtake-v5 (80 pages, 76 chapters). Not live; held. |
| Round 4, "13a": a For professionals page | The Slow Take | **Done** | slowtake-v5/for-professionals.html (adult protective services, bank fraud teams, elder law attorneys, geriatric clinicians), linked from how-to-use-this-book.html. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Slow Take | **Held** | Held for the design protocol. The share image still says 75 chapters. |

#### The Loop

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "For this book and the 3 others" (10 Dec): full remake | The Loop | **Partly done** | Built as library/_undeployed/loop-v5 (78 pages, 74 chapters). Not live; held. |
| Round 1, "5a": Loop's two renamed titles | The Loop | **Done** | "The first weeks of cutting back" and "Feeds and elections" in 14 pages. |
| Round 1, "5a": Loop visit-counter wording | The Loop | **Not verified** | I did not confirm which wording was approved. |
| "getting all books fixed and deployed one by one" (8 Dec) | The Loop | **Held** | Held for the design protocol. |

#### Fractal²

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 3, "5a": park the Fractal² drafts; "14a": rebuild and July redesigns wait | Fractal² | **Done** | library/fractal2 was touched once since 8 Dec, in a site-wide pass; no rebuild. |
| Round 3, "17": tell me which book in the ~20,009-page range isn't finished | Fractal² | **Not verified** | Answered in chat (Fractal², 691 pages); nothing to check in files. |

#### Others

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 3, "15a": put the Noble Codex source in Books, just for me | Noble Codex | **Not done** | Nothing in other/ (only reaction-map). The notes say it lives only in the old session that built it. |
| Round 3, "16": disregard the Portals shop | Portals | **Done** | No shop was built; the homepage says "The shop opens soon". |
| "then Listening Room, Shop, Press, Casting, NFC guide" (8 Dec order) | Listening Room, Shop, Press, Casting | **Held** | Nothing deployed since 8 Dec. |

### Site-wide

#### Homepage

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "Homepage after A+B so its counts are right"; Round 1, "4a" homepage last | Homepage | **Held** | No deploy since 8 Dec. |
| Round 3, "2": hide the Listening Room | Homepage and every book | **Partly done** | Gone from the homepage (hub/catalogue-redesign.html has no Listening Room section). Still listed in the catalogue menu of every book page (about 2,700 pages). |
| Round 3, "2": unrestrict the 3 behind the hold button | Homepage | **Done** | The "bigger picture" box (Fractal, Fracture, Sacred Divide) opens by itself; there is no hold button any more. |
| Round 3, "8": add Facebook | Homepage | **Done** | facebook.com link in hub/catalogue-redesign.html. |
| Round 3, "8": add TikTok | Homepage | **Done** | tiktok.com/@noblefathercreatorsource is on the homepage (it was already there). |
| Round 3, "9" / "3a": a feedback box that emails me (Netlify form) | Homepage | **Done** | A feedback form named "feedback", set up for Netlify, on the homepage, with "Or email dapperdadnfc@gmail.com". |
| Same: the form actually emails you | Homepage | **Not verified** | Needs the email notification set in Netlify; that setting is outside the repo. |
| "do [the] switch yourself for the message box" (thread, 13 Dec) | Homepage | **Not verified** | Claude says it turned form detection on in Netlify (a live setting). Nothing in the repo can show it. |
| Round 4, "4 no need to soften" | Homepage | **Done** | "nothing else out there quite like it ... every expert" and "Every source named" are still there. |
| Round 4, "5": reword the tip-jar line | Homepage and About | **Done** | "my Venmo and Cash App are in the tip jar" on both; "couldn't tell you where it is" is gone; "and the videos" kept. |
| Round 4, "6a": help footer at the bottom, small | Homepage and About | **Done** | "In danger now? Call 911 ..." in the footer of both. |
| Round 3, "11": up-to-date share image | Homepage | **Not done** | The homepage share image (hub/og.png) was put back as it was, not redrawn. |

#### About page

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 3, "10a": open, honest section on how AI helped with safety, accuracy and pattern mapping, in my words | About page | **Done** | hub/about.html, "How these books were made": "my lens isn't everyone's", Accuracy / Credit / Safety / Pattern mapping, and "I could not have reached this level of auditing and insight without it". This is close to your wording, not word for word. |
| Thread, 13 Dec: hybrid rewriting, almost 2 years, 100% free, how AI made the safety features possible, why they are free | About page | **Done** | "These books are a hybrid", "For almost two years", "So they're 100% free", "AI is a big part of why that's possible ... a Leave button ... a discreet mode". |
| Round 4, "7": "just me currently" | About page | **Done** | "Noble Father Creations is just me, Shae Stovell, for now." |
| Round 4, "3": "formal reviews submitted and pending" | About page | **Done** | "Formal reviews have been submitted and are pending." |
| "elaborate and make it beautiful and polished" (13 Dec) | About page | **Not verified** | Text is longer; how it looks needs a browser. |

#### All books

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| Round 1, "1a": keep the no-edits licence on every book | All books | **Done** | CC BY-NC-ND 4.0 in every built book: Long After 101/102, Weighing 73/73, Decoder 493/493, Fracture 15/15, Playground 37/37, Feminine 48/48, Codex 66/66, Sacred Divide 35/35, Festie Bible 293/293, Repair 50/50, Fractal 39/39 book pages, Root, NFC guide, all four remakes. |
| Round 1, "2a": the corrections email on every book | All books | **Done** | dapperdadnfc@gmail.com in every built book (at least one page each; all 35 Sacred Divide pages). Missing only from the unfinished Repair remake preview. |
| Round 1, "3a": a private preview link for each book | All books | **Not done** | No preview was made for any book. |
| Round 1, "4a": deploy order (Long After, the other ten, four remakes, homepage last) | All books | **Held** | No deploy since 8 Dec (docs/STATUS.md, generated 8 Dec 06:12). |
| Round 3, "1": a "not meant as professional help" disclaimer on all books | All books | **Done** | Present in every book (each in its own words). Skipped: the NFC guide (a craft guide) and the unfinished Repair remake preview. |
| Round 3, "11": all books get new, up-to-date share images | All books | **Not done** | No share image was redrawn since 8 Dec except four remake images patched by hand (At Will, Loop, Silence, Slow Take). Old counts remain (Fractal 26, Weighing 38, Slow Take 75). Rendering needs a browser. |
| Round 3, "12a": a related-books line at the end of each book | All books | **Done** | Found in Weighing (limits.html), Long After, Repair, Fracture, Fractal, Sacred Divide, Festie Bible, Codex, Feminine, Playground and all four remakes. Not in the Decoder, Root or NFC guide; Claude judged those not to be books. |
| Round 3, "13a": discreet mode titles the tab "Reading" | All books | **Partly done** | "Reading" in The Long After and the four remakes. The Weighing says "Notes". |
| Round 3, "17": full SEO optimization | All books | **Partly done** | Every book page has one main heading and a whole-sentence search description (checked by script). The Fractal² Entertainment folder still fails. Share images are stale. |
| Round 4, "1": Leave button for Divine Feminine and Repair only | All books | **Done** | Added to Feminine and Repair only. Codex, Festie Bible, Fracture, Fractal and Playground have none. |
| Round 4, "2": a line in each book linking to the About page | All books | **Done** | "This book was written by me with help from AI ... noblefathercreations.com/about" in every built book and the Root and NFC guide. |
| Round 4, "3": "formal reviews submitted and pending" | All books | **Done** | "Formal reviews have been submitted and are pending." in every built book. Not in the old v4 copies of the remakes or the Repair remake preview. |
| Round 4, "6a": help footer, small, only where applicable; not kids, religion, Fractal or Fracture | All books | **Partly done** | On Long After, Weighing, Decoder, Feminine, Repair, the four remakes, homepage and About; correctly off Playground, Sacred Divide, Fractal and Fracture. Claude also left it off the Festie Codex and Festie Bible, which you did not exclude. |
| Round 4, "16a": keep low-risk wording | All books | **Done** | "Wook", the drawer taglines and the homepage title are unchanged. |
| "before we deploy live ... audit each book and the home page knowing I'm reaching out to many professionals" (13 Dec) | All books | **Partly done** | A written audit was done and most items fixed (above). The browser checks it calls for (screenshots, overflow, motion, accessibility) never ran. |
| Ready-for-professional-review checklist must pass before any deploy (8 Dec): page weight | All books | **Not done** | Main pages are still heavy: Codex 13.8 MB, Fractal 7.7 MB, Feminine 4.4 MB, Playground 4.2 MB, Decoder 3.8 MB, Fracture 3.3 MB, Root 2.8 MB, Festie Bible 2.7 MB. |
| Same checklist: accessibility and readability checks | All books | **Not verified** | Need a browser; never run this round. |
| "What is left before a final audit checklist showing every book ... ensure nothing missed" (13 Dec) | All books | **Partly done** | docs/LAUNCH-CHECKLIST.md exists. Your 14 Dec message says you still lack the list of what you don't have; this ledger is the answer. |
| "how to have Claude Code review before pushing live" (13 Dec) | All books | **Not verified** | You said "It's running"; no result is in the repo. |
| Round 4: "Audit to ensure all the previous fixes will be launched as well" | All books | **Partly done** | The fixes are in the repo builds (above). The Decoder still needs a rebuild to pick up the alias fix. Nothing is live. |
| Visit counter on every deployed page (standing rule) | All books | **Done** | The Cloudflare visit counter is on all 2,304 built pages I checked; none is missing. |

### Process

| Your words | Book or books | Status | Proof |
|---|---|---|---|
| "Look over Book Flow V4 to begin getting all books fixed and deployed one by one" (8 Dec) | Process | **Held** | Fixed in the repo; none deployed since 8 Dec. |
| "begin with the easiest and quickest deploys" (8 Dec) | Process | **Held** | No deploys. |
| "One book at a time" (8 Dec) | Process | **Held** | Nothing has been deployed since 8 Dec. |
| "Do every book change that needs no confirmation; keep them ready to deploy when I say so" (8 Dec) | Process | **Partly done** | Many changes are made (above). Browser gates and share images, which "ready to deploy" needs, are not done. |
| Ask before deploy (standing rule; "when I say so") | Process | **Done** | No deploy since 8 Dec (docs/STATUS.md). The one live change Claude made was the Netlify form switch you asked for. |
| "how did you audit; what gaps can you do yourself; list everything done" (10 Dec) | Process | **Not verified** | Answered in chat; nothing to check in files. |
| "do the whole book, audit, and design ... audit and steelman your outputs ... no ai slop and sourced fully ... use the highest level agent and any skill or mcp" (10 Dec) | Process | **Not verified** | Writing quality, steelmanning and which skills ran cannot be checked in the built files. |
| "ensure the design pass ... runs through every single skill and mcp ... award winning unique design" (11 Dec) | Process | **Not done** | Designs were picked on paper with no screenshots (no browser); you called all four "generic slop design" on 14 Dec. |
| "audit the design stage of each book to ensure every design skill was run ... award winning dynamic interactive book" (12 Dec) | Process | **Not done** | The design audit has no browser evidence; the designs were rejected. |
| "not repeat the same design fail ... look at the weighing and long after" (14 Dec) | Process | **Not done** | The remakes were not redesigned to that bar. |
| Visual-First protocol (14 Dec): Gate 1 three directions, five prompts, five public-domain assets, then stop | Process | **Held** | Not run for the remakes. Held after your 14 Dec message "I didn't ask you to design Claude will handle it". |
| Visual-First protocol: Gate 2 comps with screenshots at 390x844 and 1440x900, light and dark | Process | **Held** | No comps or screenshots for the remakes; this machine has no browser. |
| Visual-First protocol: Gate 3 jury score 9/10 and a technique ledger | Process | **Held** | Not run. |
| Visual-First protocol: motion (GSAP, ScrollTrigger, spring physics, reduced motion) | Process | **Held** | None of that motion code is in any remake build. |
| "ask me a series of questions ... help me understand how everything was addressed" (13 Dec) | Process | **Not verified** | Five rounds were asked in chat and your answers are applied (see rows above); the explaining part cannot be checked in files. |
| Never install anything without your go-ahead (standing safety rule) | Process | **Not done** | The Python packages markdown, fontTools and brotli are installed in the work environment. The notes say Claude installed them without asking. |
| "list every single fix ... and which actually were" and "I asked for the checklist of everything that I still don't have" (14 Dec) | Process | **Done** | This file, docs/INSTRUCTION-LEDGER.md. |
