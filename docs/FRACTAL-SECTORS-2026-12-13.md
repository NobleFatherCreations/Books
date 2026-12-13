# The Fractal: three new sectors, Surveillance removed, The Mirror as sector 30 (13 Dec 2026)

Repo only. Nothing was deployed, Netlify was not called, `record-deploy.py` was not run, and no og/share image changed. Nothing was committed.

## What changed

**Sectors added** (from the staging folder `content/fractal/new-sectors-2026-12-13/`, written version, `_staging` notes stripped):
- 7 · Technology (30 techniques, three levels each)
- 20 · Dating, Sexuality & Romance (30 techniques)
- 21 · Child Welfare, Foster Care & Adoption (30 techniques; was slot 22)

The staging narratives replaced the book's old placeholder narratives for these three. Technique names and stage grouping are the book's own (`techNames`, `techStage`). The 29 spoken bridges were not brought in.

**Sector removed:** Intelligence & Surveillance (old slot 21). It is gone from the book's data, the drawer, the reading app, the Grid, the contents page, the plain pages and the sitemap. It never had a plain page, so there was no file to delete. Its old placeholder narrative is still in git history (HEAD `ffcbcead`) if the owner wants it back.

**Renumbering:** old 22 to 30 moved down one: Child Welfare 21, Aging 22, Energy 23, Transportation 24, Mental Health 25, Pharmaceutical 26, Insurance 27, Prison 28, Immigration 29. Sectors 1 to 20 keep their numbers. One prose cross-reference changed: Immigration, technique 30 ("the dying person in sector twenty-three" is now "twenty-two", the Aging sector's new number). The Insurance narrative's "Sector 6" (Finance) is unchanged and still right.

**The Mirror as the 30th sector** (content not rewritten):
- Drawer: "30 · The Mirror" after the 29 sectors.
- Reading app: The Mirror is the 30th card in "The Thirty" (it already sat there; its number is now 30, not "M").
- Grid: a 30th row, "30 · The Mirror". Each cell opens the Mirror's own prose for that technique ("Inside you"), with links to the Mirror chapter and to the technique. Thirty rows by thirty techniques is still nine hundred cells; no closed rows remain.
- Kicker and plain-page eyebrow: "Sector 30 of 30". The Body and The Frequency kickers move up to "The Closing Chapters · II" and "· III" (The Chain stays "· I").
- Contents: "Free to read · 7 essays and 30 sectors" (The Mirror moved from the essays to the sectors). The Mirror was already listed under "The thirty sectors".

**Counts and the example total** (every place the book states how many sectors it documents now says thirty):
- 29 sectors × 30 techniques × 3 levels = 2,610, plus The Mirror's 30 techniques at one level = **2,640 documented examples**.
- The Pattern, "The Systems" list: "Surveillance and intelligence." removed; the list now ends "...Science and academia. And the thirtieth, The Mirror: you. Thirty sectors."
- The Pattern, the map paragraph: pass A's "twenty-six sectors ... four more sectors on the map are not written" is replaced with "This book documents thirty sectors of human existence: twenty-nine sectors of life and, last, The Mirror, where the sector is you ...". The next paragraph: "That is 2,640 documented examples (2,610 in the twenty-nine sectors and thirty in The Mirror)". "After the thirty sectors, the book turns inward" is now "In the thirtieth sector, the book turns inward."
- The Spiritual Lens, Structural Equation total: "30 techniques × 29 sectors × 3 levels = 2,610, plus the 30 techniques in The Mirror = 2,640." ("30 sectors occupied" stays.)
- The Spiritual Lens, table 9 ("30 Sectors Mapped to Human Relationships"): the Surveillance row is removed and a row added: "You · Yourself, the same thirty techniques, running inside you · The Mirror". **Owner to check.**
- The Spiritual Lens, tables 1 (30 Human Needs) and 6 (30 Gardens): the Privacy row's sector is now "Technology" instead of "Surveillance" (the owner's own video title is "Technology & Surveillance"). The row is kept so each table still lists 30 needs. **Owner to check.**
- The Origin: "the DISCARD stage — Prison — ... One sector. One chapter." and "when you reach The Mirror, the thirtieth sector, and the closing chapters — The Body, The Chain, The Frequency". "Thirteen sectors behind you. Seventeen ahead." is unchanged (13 + 17 is still 30).
- The Mirror: "You made it through twenty-nine sectors." and "read all twenty-nine sectors".
- Aging narrative: "every single one of the twenty-nine sectors".
- The Frequency opening: "Thirty sectors. Thirty techniques in each. Three levels of scale in twenty-nine of them, and the thirtieth inside you. Two thousand six hundred and forty documented examples ...". Its closing line and the Epilogue's now say thirty sectors and 2,640.
- Page head: "mapped across thirty sectors of human life"; part heading "Thirty Sectors — Two Ways to Read". Pass A's Grid caption sentence about four closed rows is replaced with one saying the last row is The Mirror, where the sector is you, one level per cell.
- Book description (plain pages, JSON-LD, hub/llms.txt): "and 25 more parts of life" (was 22).
- Left as history: the on-page Updates entry for v2 (5 Aug) still names "Intelligence & Surveillance"; the video list keeps the owner's video title "Technology & Surveillance".

**Plain pages:** 3 new pages, built by `scripts/seo/build_fractal.py` with the same template as the other sectors (title, description, canonical, og, the notice line linking the full notice with pass C's "How it was written" and review lines, prev/next, related list, beacon):
- `/fractal/technology`
- `/fractal/dating-sexuality-and-romance`
- `/fractal/child-welfare-foster-care-and-adoption`

Pages: 36 to 39 html files (37 chapters plus index and contents). `library/fractal/sitemap.xml`: 36 to 39 addresses. The other plain pages changed only where listed above. The essay pages (The Pattern, The Origin, The Spiritual Lens, The Mirror, The Frequency, The Largest Body, Aging, Immigration) carry their text edits. Every page's JSON-LD gets the new book description. The renumbered sectors get new "Sector n of 30" eyebrows and prev/next links.

**Hub:** `hub/llms.txt` lists Fractal chapter pages, so the hub was rebuilt with the sites.json buildCommand, with the og step skipped (no browser). Only `hub/llms.txt` was kept (3 new chapter lines, "25 more parts of life"). `hub/og.png` restored. The rest of the rebuild was noise and was restored: `catalogue-redesign.html` (one blank line), `topics.html` (tie order only) and two signature PNGs. `hub/sitemap.xml` does not list Fractal pages and did not change.

**Version:** not bumped (v4.1 stays). The house rule bumps once per deployed round, and this is repo only. Add the update note and bump when this ships.

## Figures applied

97 changes across the three sectors, each with its BEFORE and AFTER sentence, source and URL: `content/fractal/new-sectors-2026-12-13/FIGURES-APPLIED.md`. Pre-correction copies: `technology.script.json`, `dating.script.json` and `childwelfare.script.json` in the same folder. All WRONG/MISATTRIBUTED and CLOSE rows in `SOURCE-CHECK.md` were corrected with a checked figure and attribution, keeping the owner's sentence and changing the fewest words. The four K rows marked CAN'T CONFIRM were fetched and resolved:
- Technology 11: NSF SED 2022 gives 6.8 years for S&E. Corrected.
- Dating 6: Strutzenberg et al. 2017, University of Arkansas. Corrected.
- Dating 15: Match Group revenue per payer rose every quarter of 2023. Confirmed, with "paying user" made exact.
- Technology 12: Kim Budil's "probably decades". Corrected.

Secondary sources to note: Technology 9 (Meta, U.S. & Canada ARPU $68.44, Q4 2023) comes from fourweekmba citing Meta, because Meta's filings could not be fetched here. Dating 8 (Tinder prices) comes from Kiplinger, 2026. Child Welfare 14: the CFSR national performance figure of 5.6% counts exits to reunification, relatives or guardianship.

Child Welfare 17: the Chapin Hall age-26 report's text says "36% vs. 4%" (the figures used), but its Table 16 shows 2.5% vs 23.5% for a bachelor's as highest degree. The owner may prefer the table.

## Can't confirm: owner's number kept, attribution reworded

No source could be found for any of these. The number stays, and the credit now reads "by some estimates", "by some accounts" or similar.
- **Technology:** 4 U.S. News $2.2B marketing; 6 QSS $2,600 APC; 18 "the 64% still cited" (now "Many of the other 64%"); 20 Nature 2022 fewer papers; 32 Gallup 2021 vaccines ("across all political demographics" dropped, since Gallup's series shows the drop mostly among Republicans); 33 PNAS 2020 review times; 34 YouTube/NYT 2021 ("Critics have argued"); 39 RCFP FOIA nine months; 42 J Med Ethics 2019 consent; 43 APA 2022 65%; 47 DAA 7,000 data points; 54 NEJM 2020 HIV trials. No attribution, so left as written: 10 stipend $28,000 to $35,000; 40 ToS "over 4,000 words".
- **Dating:** 1 IBISWorld $5.6B; 5 App Annie +25%; 7 Hinge 2019 report; 9 PAID 2021 Dark Triad; 12 Tinder leak 2015; 13 Mozilla 2020; 14 JIV 2023 gaslighting; 16 Survey Center 2021 (superlative "than any generation since the measurement began" dropped); 17 Vox 2017; 18 National Marriage Project 69%; 19 JSPR 2022 70% ghosted; 22 APA 2023; 28 LendingTree $1,500.
- **Child Welfare:** 11 "FFPSA analysis", eleven times (FFPSA is a law); 13 Annie E. Casey 2021 reunification; 15 CYSR 2018 teachers; 18 Chapin Hall 2020, eleven times homelessness; 23 J Public Child Welfare 2020; 24 Children's Bureau 2019 one-third out of county; 25 GAO 2020 (GAO-19-616 not checked); 29 NBER 2021 ("Some researchers argue"); 31 Columbia J Law & Social Problems 2020; 34 ABA 70% unrepresented (most states appoint counsel); 35 Medicaid $200 to $800 a day; 37 Casey Family Programs 80%; 39 one-third prior contact. 5: the caseload average of 24 is kept as "by some estimates", beside CWLA's checked standard of 12 to 15. No attribution, so left as written: 8 "4.4 million children report food insecurity"; 36 residential treatment "over $100,000".

## Staging safety notes, for the owner (not added; no phone numbers added)

From `SOURCE-CHECK.md`:
- **Child Welfare 1:** written to "you" as a removed child and as a parent in a case; the age-out outcomes (28) read as fate. Suggested note before the sector: "If you are in care or have a case open, this chapter describes a system, not your future. Many young people leave care and do well."
- **Child Welfare 2:** it could discourage a parent from working a case plan, or a youth from reporting harm. Suggested note: not legal advice; keep working with your lawyer and caseworker; plus emergency and hotline numbers. These were NOT added, per the owner's no-help-line rule for The Fractal.
- **Child Welfare 3:** it discusses child deaths (27) and calls mandatory reporters and CASA volunteers "flying monkeys" (16). Suggested note on 16: "Reporting a child you believe is in danger is still the right thing to do."
- **Dating 1:** covers sexual violence, consent, stalking or tracking, and coercive control. The suggested note lists hotlines. Not added.
- **Dating 2:** the ghosting, loneliness and self-worth passages may land hard on a lonely reader.
- **Technology 1:** the vaccine (Wakefield, MMR, "anti-science"), insulin and medication passages could be read as a reason to skip a vaccine or ration a drug. Suggested note: "Nothing here is medical advice. Don't stop or change a vaccine, insulin or any medicine without talking to a clinician."

Also from `SOURCE-CHECK.md`, still the owner's call:
- The stage grouping: his scripts put 08 under Devalue, and Dating and Child Welfare put 16 to 18 under Isolate. The book follows its own `techStage`.
- About half of Technology's institutional examples overlap Science & Academia (17).

## Gates

- Built twice (`python3 scripts/seo/build_fractal.py`). All html, the sitemap and index.html are byte-identical between the runs. Only the woff2 files differ (non-deterministic re-encode). Their character maps are the same as HEAD, so all 8 font files were restored with `git checkout`.
- `verify_seo.py fractal`: 1,905 failures, all in `library/fractal/sectors/ent/` (Fractal², not touched). That is the same count as before. 0 failures on the book's own pages. The sitemap matches every page exactly: none missing, none extra.
- No link to the removed sector anywhere: `git grep "intelligence-and-surveillance"` finds nothing; there is no `#/surveillance` and no `slug==='surveillance'`.
- One h1 per page on all 39 pages. No description is cut with "…".
- `visit-counter.py --all`: 1,389 pages scanned, 0 changed (the beacon is on every page).
- `node --check` on every inline script: pass. A node smoke test of the Grid script against the built DATA confirmed 30 rows, the label "30 · The Mirror", and that a Mirror cell opens its "Inside you" prose.
- `library/longafter` was not touched. og.png was kept ("no browser"). `hub/og.png` was restored. No og image changed.
- Not run: browser checks (no Chromium in this session).
