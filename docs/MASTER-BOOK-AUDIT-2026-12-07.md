> **Superseded (2026-12-08).** Pending work now lives only in `docs/OPEN-ITEMS.md`; live state only in `docs/STATUS.md` (run `python3 scripts/live-status.py`). This file is a historical snapshot.

# Master book audit, 7 December 2026

What is still to fix in each of the 17 books and tools, in five areas: SEO, source credits, the rhyme change, an always-available exit button, and the "no ads, no tracking, no anything" claim for grants.

**How this was measured.** Every number comes from a scan I ran today on the repo builds (the source of truth), not from memory:
- a static scan of every served HTML page for each book (404-style stubs and `og-src` social-card sources excluded);
- `scripts/seo/verify_seo.py` for the 14 library books;
- a real-browser pass (Playwright, 390 px phone width) on each book's home page and one inner page, looking for a visible Leave/Exit control and a help line on the first screen;
- a real-browser network pass on each home page, counting outside requests, cookies and browser storage written on load.

**What was not checked.** The live site was not re-scanned, only the repo. Chapter-level source claims were found by pattern search plus reading samples, so "needs a source audit" means "pattern search found uncredited research-style claims", not "every claim was read". Where this differs from the Field Guide's 5 December first-screen scan, the difference is flagged below rather than resolved.

---

## 1. The grant-ready finding, in one paragraph

Across all 17 books and tools, the real-browser pass found **zero cookies, zero ad or marketing scripts, zero third-party fonts or images, and no outside request except one**: the Cloudflare Web Analytics beacon (`static.cloudflareinsights.com`), which is cookieless and counts visits in aggregate. That is a true, strong claim: *no ads, no cookies, no accounts, no third-party content, no personal data collected.* What is **not** true, today, is the unqualified phrase "no tracking" or "nothing stored", for two reasons below (the beacon, and six books that write to the reader's browser). Fix those two and the claim can be made without a footnote.

---

## 2. Master table

Legend: ✅ nothing to do · 🟡 small fix · 🔴 real work · n/a not applicable. Everything in the rhyme column is "none yet" except The Weighing.

| Book | SEO | Sources and credits | Rhymes (small change) | Easy exit button | No ads / no tracking claim |
|---|---|---|---|---|---|
| **The Weighing** (v5.6) | ✅ passes | ✅ 78 entries, `/sources` page, audit done 6 Dec | ✅ done today, 61 chapters (not live yet) | ✅ fixed Leave 92×48 on every page; help line on first screen | ✅ already prints "Hosts contacted: none, except an anonymous visit counter", "Data stored on your device: none". Template for the rest |
| **The Long After** | ✅ passes (3 stub pages carry no schema, fine) | ✅ sources on 90 of 102 pages plus an all-sources page | 🟡 add rhymes (83 chapters) | ✅ fixed Leave 84×44; 🟡 no help line visible on first screen at 390 px (Field Guide said yes: re-check) | 🟡 add the privacy facts panel |
| **The Silence** | ✅ passes | 🔴 no sources section anywhere (0 pages); it discusses "the numbers" and says "the research is genuinely contested" | 🟡 add rhymes | 🟡 Leave is fixed on the home page but too small (65×30; minimum 44×44), and appears on only 9 of 48 pages (absent on the contents page) | 🟡 add privacy panel |
| **The Repair** | ✅ passes | 🔴 no sources; says "a consistent finding across the fields that study behaviour change" and "the behaviour-change literature is most consistent" with no citation | 🟡 add rhymes | 🟡 same pattern: 60×28 on home, on only 20 of 50 pages | 🟡 add privacy panel |
| **At Will** | ✅ passes | 🟡 2 sources pages but no cited research; the "what this book might have wrong" page is honest that arbitration and loyalty-debt claims are unverified. Add a short "where this comes from" list | 🟡 add rhymes | 🟡 same pattern: 65×30 on home, on only 10 of 49 pages | 🟡 add privacy panel |
| **The Slow Take** | ✅ passes | 🟡 honest limits page, but statistics claims ("where the statistics actually point") need one source | 🟡 add rhymes | 🔴 Leave control on only 1 of 47 pages (fixed 65×30 on the home page) | 🟡 add privacy panel |
| **The Loop** | ✅ passes | 🔴 makes research claims ("in gambling research…", "passive scrolling looks worse in several studies", attention-span statistics "trace back to sources that do not support them") with no citations; 4 sources pages | 🟡 add rhymes, but **no gamified or tracking-style rhymes**: this book deliberately refuses streaks, badges and progress | 🔴 no Leave control anywhere | ✅ strongest claim in the library, and the scan confirms it: no storage, no reading position. Keep the wording; add the beacon disclosure |
| **The Fracture** | ✅ passes | 🟡 sources on 12 of 15 pages; names Haidt, Brown, Porges, Maté, Frankl: confirm each has an entry; a "80% of autoimmune disease is in women" style statistic needs its source checked | 🟡 add rhymes | 🔴 none | ✅ already says "anonymous visit counts through Cloudflare: no cookies, no personal data". Model wording for the beacon |
| **The Fractal** | ✅ passes (the 19 `og-src` files that fail are social-card build sources and are not served) | 🔴 604 research-style cues across 210 pages but citations on very few; known defects in `docs/FRACTAL-DIGEST.md`. Needs a sector-by-sector source pass | 🟡 add rhymes | 🔴 none | 🔴 **writes 3 items to the reader's browser on first load** (reading position, completion list, font size) |
| **The Sacred Divide** | ✅ passes | ✅ cites on 34 of 35 pages (public sources, by design) | 🟡 add rhymes | 🟡 fixed Leave on chapter pages (94×36, under 44) but **only an in-page button on the home page** that disappears on scroll | 🟡 add privacy panel |
| **The Sovereign Divine Feminine** | ✅ passes | 🟡 6 sources pages, no named studies; the one "I just read a study" is a story scene, which is fine. Check for any statistic | 🟡 add rhymes | 🔴 none | 🔴 writes reading position, beads and font size to the browser on first load |
| **Playground Protectors** (children) | ✅ passes | 🔴 "Grown-up corner" boxes cite research with no source: Dr Kipling Williams on ostracism, Neff, Haidt, "one of the most studied phenomena in adolescent psychology". Only 2 sources pages | 🟡 add rhymes (gamification here is wanted; this is the one book where rhyme-and-badge fits) | 🔴 none: **highest priority**, it is a children's and young-people book | 🔴 stores badges (device) and a session flag; disclose and give parents a clear-all button |
| **The Festie Bible** | ✅ passes | 🟡 4 sources pages; overdose and harm statistics are stated without a source ("overdose statistics skew male") | 🟡 add rhymes | 🔴 none (help text on 293 pages, but no exit) | 🟡 add privacy panel |
| **The Festie Codex** | ✅ passes | 🔴 names Cialdini (23 mentions), Walker (22), Kahneman (20), Lifton (14), Bowlby (10), Hassan (10), Festinger (6), Gilbert (4). It has "A Note on Methodology" and 23 pages with sources: confirm every named person is in a Sources list | 🟡 add rhymes | 🔴 none | 🔴 writes font size and a music-mute flag to the browser on first load; it also contains audio (plays only on tap: check) |
| **The Pattern Decoder** | 🟡 one page missing canonical; Decoder SEO has its own plan (`docs/DECODER-SEO.md`) | 🔴 research claims on 48 tactic pages, sources on 55: audit tactic pages against the Sources lists | n/a (tool, not chapters) | ✅ fixed Leave 94×44, on every page | 🔴 states "does not track" and "nothing is saved", but stores a UI-state blob and keys in the browser; fix wording or storage |
| **The Root** | 🔴 no canonical, no h1, no social tags, no schema, no sitemap | 🟡 shadow-work practice: credit Jung's "shadow" and any named method it draws on | n/a | 🔴 none, and it is a personal-reflection tool | 🔴 **stores the reader's own drafts, outcomes and threads in the browser**: the most personal data in the library |
| **The Listening Room** | 🔴 no canonical, no schema, no social tags, no sitemap | n/a | n/a | 🟡 none; low risk (music) | 🟡 loads from a second origin (`noblemusic.netlify.app`); say so or host it on the same site |

---

## 3. What each area still needs, grouped

### SEO

- **Passes the technical gate (14 of 14 library books):** titles, descriptions, canonicals, structured data, social tags, sitemap. Nothing to fix there.
- **Not covered by the gate and genuinely lacking:** The Root and The Listening Room (single pages with no canonical, schema, h1 or social tags; no sitemap). The Decoder has a missing canonical on one page.
- **Not measured:** whether any book ranks or earns AI citations. Passing the gate means findable, not found. `docs/SEO-AEO-PLAN.md` has the plan and the round order; I did not check which rounds were deployed.

### Source lists and credits

Do first, in order of reader risk:
1. **Playground Protectors**: research named for young readers with no source.
2. **Festie Codex**: eight named authorities (Cialdini, Walker, Kahneman, Lifton, Bowlby, Hassan, Festinger, Gilbert) to match against its sources.
3. **The Loop**, **The Repair**, **The Silence**: empirical claims, no citations at all.
4. **The Fractal** and **The Pattern Decoder**: many pages; needs a page-by-page pass.
5. **The Fracture**, **The Festie Bible**, **At Will**, **The Slow Take**: a handful of statistics each.

Proposed standard for every book: a `/sources` page like The Weighing's (every entry listed once, with "Cited in" links back to the chapters), a one-line credit wherever a named researcher is mentioned, and the book's own "what this book might have wrong" page kept honest where the evidence is thin. The Weighing's audit method (name search, per-chapter Sources match, sourceless-chapter sweep) can be re-run on each book.

### Rhymes (the small change)

- **The Weighing:** done today. 61 chapters, each ends with a two-line rhyme in a quote block. Safety chapters ("Is testing safe?", "When weighing stops", "This book in the wrong hands") use plain, serious couplets with no humour. Not deployed.
- **Every other book:** none yet. Order by size: Festie Bible 293 pages, Fractal 229, Long After 83 chapters, Decoder 492 tactic pages (probably not rhymed), then the 15 to 50-page books. The Loop must not get game-like rhymes.

### Easy exit button, always in the same spot

Today only **three** books have a persistent Leave control: The Weighing (the model: fixed, 92×48), The Long After and The Pattern Decoder. Four more have a small one on the home page and on only some inner pages (Silence 9 of 48 pages, Repair 20 of 50, At Will 10 of 49, Slow Take 1 of 47; all under 44 px), and the Sacred Divide has it fixed on chapters but not on its own home page. **Nine have none:** Loop, Fracture, Fractal, Feminine, Children, Festie Bible, Festie Codex, The Root and The Listening Room.

Fix once, not 17 times: the Weighing's shared rail component (Leave, Find help, Back, Contents) is the pattern. Add it to the shared shell and make three rules: fixed in the same place on every page, at least 44×44 px, and a visible help line on the first screen. The Field Guide's #1 priority is exactly this ("Make every page safe on first load"). My scan disagrees with the Field Guide's 5 December table on several first-screen help-line results (Long After, Silence, Festival, Decoder show "yes" there, "no" in my 390 px pass); worth re-running both against the same viewport before quoting either to a funder.

### "No ads, no tracking, no anything"

What is already true on every book: no cookies, no advertising, no third-party scripts, fonts or images, no accounts or forms that send data. What stands in the way of saying it flatly:

1. **The Cloudflare beacon is on every page of every book.** It sets no cookie and counts visits in aggregate, and the owner decided in September 2026 that it stays. But "no tracking" is then not strictly accurate. Choose one:
   - **Recommended:** keep the beacon and say exactly what it is, as The Weighing, The Fracture and The Listening Room already do: *"No ads, no cookies, no accounts. One anonymous visit counter (Cloudflare), no personal data."* Grant reviewers respect a precise claim more than an absolute one.
   - **Or:** remove the beacon from the safety books (Weighing, Long After, Silence, Repair, At Will, Slow Take, Loop, Feminine, Children) and keep the homepage count. Then "no tracking" is true for those. This costs you per-book visit numbers.
2. **Browser storage that conflicts with "nothing stored":** The Root (personal drafts and threads), The Fractal (reading position and completion), Feminine (position, beads), Children (badges), Codex (font, music), Decoder (UI state). The shared-phone risk the homepage rules describe applies here. For each, either store nothing (memory only), or make storing an explicit opt-in with a visible "Clear everything on this device" button, and say so in the privacy panel. Fractal, Feminine, Children and Codex write on first load before the reader does anything, which is the part to stop first.
3. **Add the privacy facts panel to every book** (the Weighing's "Hosts contacted / Data stored / Cookies" block, generated from a real scan so it cannot drift). Today only Weighing, Fracture and Listening Room state what they do; the other 14 are silent.
4. **The Pattern Decoder** says "does not track" and "nothing is saved" while storing UI state in the browser: correct the wording or the behaviour.
5. **The Listening Room** requests `noblemusic.netlify.app`. It is your own, but say "one more of our sites" or move the audio onto the main domain.

---

## 4. Suggested order of work

1. **Shared safety rail** on every book (exit button, 44 px, help line on first screen). One component, biggest safety and grant effect.
2. **Privacy facts panel + beacon wording** on every book; stop first-load storage in Fractal, Feminine, Children and Codex; decide Root's storage.
3. **Playground Protectors and Festie Codex sources**, then Loop, Repair, Silence.
4. **SEO catch-up** for The Root and The Listening Room.
5. **Rhymes for the other books**, one book at a time, after you have read the Weighing's rhymes and liked the style.
6. **Deploy The Weighing's rhymes** when you have read them.

*Scan scripts for re-running: `/tmp/aud/static.py`, `/tmp/aud/pw.js`, `/tmp/aud/net.js` (session scratch, not committed).*
