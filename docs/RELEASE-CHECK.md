# Release check: every recommended fix and its state

Enforced by `scripts/release-check.py` (run by the deploy-site skill before every deploy). This file is the human-readable record of 14 Dec 2026; the script is the gate.


Scope: every fix recommended by PRO-AUDIT (13 Dec), fix passes A, B and C, the research pass, the Long After pass, last checks (14 Dec), Round 5, and the non-design items of the design-stage audit and launch checklist. **The design of the four remakes is left out on purpose**: the per-book session prompts cover it.

Method: each claimed change was searched for in the **built pages** (not the docs that describe them): `library/*`, `library/_undeployed/*-v5`, `instruments/*`, `workshop/nfcguide`, `hub/`. The browser checks (Playwright with axe at 375 and 1440, plus the Leave/Escape/Discreet/search interactions) ran earlier in this session. Script: `/tmp/claude-0/s/956992537204/scratchpad/verify.py` (re-runnable).

At the time of the audit nothing had been changed. Since then (14 Dec) the release safeguards in OPEN-ITEMS were added.

Key: **DONE** = verified in built pages · **OPEN** = still needs doing · **OWNER** = waiting on your decision · **STALE** = the record says open but it is already done (or the reverse) · **AT DEPLOY** = can only be done at deploy time

---

## 0. What needs attention first

1. **None of passes A, B, C, research, Long After, last checks or Round 5 is live.** Every change below is repo only. 14 sites need a deploy on your go-ahead (Weighing, Long After, Repair, Feminine, Fracture, Fractal, Sacred Divide, Playground, Codex, Festie Bible, Decoder, Root, NFC, homepage and /about), plus the four remakes.
2. **The four remakes are not wired up to deploy.** `sites.json` `repoPath`, the hub builder (`build_site.py` `book_pages()` and `llms()`), `deploy-site`, `verify-deployed.mjs`, `record-deploy.py` and `live-status.py` all read `library/<slug>` (the **old v4**), not `_undeployed/<slug>-v5`. As things stand, a deploy or hub rebuild ships or describes v4. Recommendation: move v5 into `library/<slug>` in one commit before any remake deploy.
3. **`docs/STATUS.md` is 6 days old (8 Dec) and cannot be refreshed from this environment**: the proxy blocks noblefathercreations.com. Every live-state claim needs a session that can reach the site.
4. **The remakes are missing three BOOK-FLOW §4 items** (no decision recorded on any of them): a FAQ page with FAQPage schema, a book-wide Sources page with "Cited in", and a For professionals page (only Slow Take has one).

---

## 1. Fix pass A (safety, wording, structure)

| # | Item | Status | Evidence |
|---|---|---|---|
| A1 | Repair: 911/988 in Help lede and row; ch 37 steps; ch 38 "not a guide to reaching them" plus the no-contact paragraph; CC licence footer; h1 before drawer | DONE | lede and ch 38 text present; "It is delivered and it is over" 0 hits; BY-NC-ND in footer |
| A2 | Remakes: not-professional-help line | DONE | all 4 indexes: "…doesn't replace a qualified professional" (wording differs slightly from the doc's "replace help from") |
| A2 | Remakes: How to cite | DONE | present in all 4 |
| A2 | Remakes: "Noble Father Creations homepage" replaced by the email | DONE | 0 of 330 pages |
| A3 | Fracture: not-therapy line, 988 full name, "All 12 episodes" | DONE | old name 0, "All 13" 0 |
| A4 | Weighing: rebuilt with v8 skin; Updates through v5.7 | DONE | v5.7 on index |
| A5 | Root: h1, author, not-therapy, licence footer | DONE | |
| A6 | NFC: 139 recipes, licence | DONE | "120+" remains only inside a JS comment (`/* the "120+" counts in the prose…`). Harmless, but it is a code comment shipped to the page |
| A7 | Sacred Divide: author's-judgment line; h4→h3 | DONE | 34/35 pages (index carries its own notice) |
| A8 | Playground: h3s, "relational tricks", CC line, storage note, body-safety card | DONE | Darkness to Light and Childhelp present; "All rights reserved" 0 |
| A9 | Feminine: mirror-scene rewrites and note, "trans women included", spiritual optional, private-window note, 911/NDVH on Rescue | DONE | "Or you confront them" 0 |
| A10 | Codex: 988 name, attachment theory, ICSA address, Good Samaritan ×3, recovery position, DanceSafe, pledge, storage note | DONE | each old string 0 of 66 pages |
| A10 | Codex: Bunk Police address | DONE (last checks) | bfrp.com 0 pages |
| A11 | Festie Bible: 988 name; "Twenty-one guides" in drawer and hub | DONE in deployed paths | "Twelve guides" left only in `library/loop/index.html` (old v4 Loop, which v5 replaces) and two `_undeployed` drafts |
| A12 | Fractal six defects | DONE, then SUPERSEDED | the "26 sectors / 2,340" counts were replaced on 13 Dec when the three new sectors went in: now 30 sectors and 2,640, consistent. "2,700" hits are an adjunct-pay figure, not the count |
| A13 | Decoder: US hotlines in every Safety first note and About | DONE | 1-800-799-7233 on 493/493 pages |
| A14 | Discreet mode sets title "Reading" | DONE | browser-checked on all 4 remakes |

## 2. Fix pass B (search descriptions, SEO, related books)

| # | Item | Status | Evidence |
|---|---|---|---|
| B1 | Whole-sentence meta descriptions in every book | DONE for every live-path book | 0 cut descriptions in Weighing, Decoder, Festie Bible, Repair, Fractal (book pages), Faith, Codex, Feminine, Fracture, Children, Long After and the 4 v5 remakes. **Still cut: 837 pages**: old v4 Loop 49, At Will 47, Slow Take 47, Silence 43 (replaced by v5); `library/fractal/sectors/` 161 and `library/fractal2/site` 490 (Fractal², deliberately out of scope) |
| B1 | og/twitter description = meta description | DONE | 0 mismatches (static check) |
| B2 | Root: title, canonical, og, JSON-LD | DONE | share image is still the 480×715 portrait (OPEN, needs a 1200×630 card) |
| B2 | NFC: canonical /nfc, JSON-LD, 404 description | DONE | NFC is still not in sites.json (OPEN, decide) |
| B3 | Related-books line, once per book | DONE | present in Weighing, Repair, Fracture, Fractal, Faith, Festie Bible, Codex, Feminine, Children and all 4 remakes (Faith line wording differs from my search; front page has it) |
| B4 | Codex meta copyright CC | DONE | |
| B5 | Faith "On this page" and Codex "THE SETLIST" no longer headings | DONE | |
| B-open | "Keep reading in the library" list kept besides the new line | OWNER | |

## 3. Fix pass C (owner's round 4)

| # | Item | Status | Evidence |
|---|---|---|---|
| C1 | Leave plus Escape twice on Feminine (48 + app) and Repair (all) | DONE | Feminine 48/48, Repair 50/50 |
| C2/3 | AI line and "Formal reviews … pending" in every book, Root, NFC, Decoder | DONE | present in every target. **Not** in the old v4 copies of the 4 remakes (fine once v5 ships) |
| C5 | Tip-jar line reworded; links to /#support | DONE | old "couldn't tell you where it is" 0 |
| C6 | Compact help line: homepage, /about, Weighing, Repair, Feminine, Decoder, 4 remakes, Long After | DONE | 88788 present |
| C10 | Feminine care note before "My phone and passwords are private" (3 places) | DONE | 4 pages |
| C11 | Weighing: 911/988/NDVH after "Stop weighing"; "crazy" → "impossible" | DONE | tel: links present; "crazy" 0 |
| C12 | Fractal "In my view"; episode→chapter | DONE | "sector episode" 0 |
| C13 | Slow Take For professionals page | DONE | `for-professionals.html` built |
| C14 | Root pause line before the anger question | DONE | |
| C15 | Faith "grades haven't been reviewed" | DONE | 35/35 |
| C17 | /about "How these books were made" | DONE | |
| C-open | Leave still missing on Codex, Festie Bible, Fracture, Fractal, Root, NFC | OWNER | your answer named only Feminine and Repair; PRO-AUDIT flagged Codex (festival drug-use readers) and Fracture |
| C-open | Sacred Divide PDFs | AT DEPLOY | `markdown` is now installed (Round 5) |

## 4. Research pass and Round 5

| # | Item | Status | Evidence |
|---|---|---|---|
| R1 | Decoder trauma bonding (Dutton and Painter 1993) | DONE | |
| R2 | Fracture polyvagal framed, Grossman 2026 and Porges reply | DONE | |
| R4 | Fracture gut neurons (Furness), vagus 80–90% (Breit) | DONE | |
| R5 | Fracture Alden, Nvidia, Palantir ×2, J&J talc | DONE | "statistically likely to be the reason" 0; $5.5 billion present; "Reutersinvestigative" typo 0 |
| R6/7 | Children Chartrand/Bargh, Schrodt | DONE | |
| R10 | Codex Galinsky and Mussweiler | DONE | |
| R13/14 | Fractal Feldman, Volkow | DONE | |
| R15 | At Will CRS 2026 sick-leave count | DONE | |
| R16 | Silence NH (2024) and RI (2026) lease laws | DONE | |
| Rd1–3 | Sarah's Tuesday line, "crazy wisdom never once", "drive home statistically" | DONE (Round 5, "a") | new wordings present; old ones 0 |
| R-open | Unflagged claims: Fractal "bliss point … neurological target"; Playground "three to five seconds"; "same brain regions as physical pain" | OPEN | not sourced or softened |
| R-open | `content/atwill-v2/FACTS-TO-CHECK.md` still calls the sick-leave count stale | STALE RECORD | the chapter carries the 2026 count |

## 5. The Long After pass

| # | Item | Status |
|---|---|---|
| LA1 | Whole-sentence descriptions (0 cut) | DONE |
| LA2 | One h1 on all 102; redirect page has a beacon | DONE |
| LA3 | Drawer: Twenty-one guides, aria-current, own data-nf-page | DONE |
| LA4 | 988 full name | DONE |
| LA5 | Not-professional line, related books, AI and review line, help footer (101/102) | DONE |
| LA6 | Deaf Hotline 1-855-812-1001; love is respect tap-to-call; private search | DONE |
| LA-open | Title "Normal Breakup vs Narcissist Breakup" | OWNER |
| LA-open | Licence BY-NC-ND vs BY-NC-SA | OWNER (asked 8 Dec) |
| LA-open | Hourglass "open day and night" | STALE in the pass doc: answered by last checks (correct, no change) |
| LA-open | `build-proof.sh longafter` fails by design | OPEN: retire or re-point it |
| LA-open | v6.2 bump, Updates line, record-deploy | AT DEPLOY |

## 6. Last checks (14 Dec)

| # | Item | Status |
|---|---|---|
| LC2 | Codex bfrp.com → bunkpolice.com | DONE (pages and teleprompter: 0 bfrp in `content/wook-teleprompter/`, so the OPEN-ITEMS "fix before filming" line is STALE) |
| LC3 | Decoder: 3 wrong aliases removed | DONE 14 Dec: Decoder rebuilt, gone from the built site. 11 looser aliases: OWNER |
| LC4 | Loop CFTC rule dates | DONE |
| LC4 | Loop 03-iii-a Google ad-tech line stops at the 2025 trial | OWNER (still reads "began in September 2025") |
| LC4 | ReportFraud.ftc.gov | AT DEPLOY: click it |
| LC4 | Silence: dahmw.org and Kjærvik/Bushman | OPEN (still blocked; left out) |
| LC1 | Slow Take Hourglass text line has no hours (weekdays 9–5) | OWNER |
| LC6 | Festie Bible sidecar v11; v11.1/v11.2 entries | AT DEPLOY |
| LC | Codex credit gate fails on "concern troll" | OPEN (same at HEAD) |

## 7. PRO-AUDIT items not covered by the passes above

| Item | Status | Evidence |
|---|---|---|
| Hub JSON-LD Fractal² netlify URLs | DONE (record STALE: unticked) | 0 in catalogue-redesign.html |
| robots.txt Fractal entertainment sitemap | DONE (STALE) | 0 |
| llms.txt "no tracking" wording | DONE (STALE) | |
| llms.txt "each page carries a notice" claim | DONE (STALE) | now "The books are not therapy, legal or medical advice" |
| /music in sitemap | DONE (STALE) | 0; sitemap lastmod 2026-12-13 on 24 URLs |
| /about date, email, how-to-cite | DONE (STALE) | "Last updated", the email ×3, "To cite this page" |
| llms.txt remake chapter lists describe v4 | OPEN | Silence lists the 47 v4 slugs (they all still resolve in v5 through old_routes, but v5 has 85 pages and new descriptions). Regenerate after moving v5 into `library/<slug>` |
| Fracture: 988 next to the Instagram suicidal-ideation passage | OPEN | no 988 within that passage |
| Repair: 38 "she" uses check | OWNER (low) | |
| Sacred Divide Updates entry dropped by full rebuild | AT DEPLOY (Round 5 note) | |
| Pass lines (titles, lang, alt, no placeholders, numbers correct, licence consistent) | PASS on the static check | |

## 8. The four remakes (non-design)

| Item | Status | Evidence |
|---|---|---|
| Safety: Leave on every page, first Tab = Leave, Leave → about:blank (JS) or weather.gov (no JS), Escape twice, Discreet title, private search, noscript note | DONE | browser-checked on all 4 |
| Storage | DONE | 0 storage calls in all 4 |
| JSON-LD valid; no duplicate titles or descriptions; descriptions ≤160 | DONE | |
| old_routes targets exist (49/48/47/49); no v4 page lost; INBOUND-ANCHORS intact | DONE | |
| Drawer aria-current and own data-nf-page | DONE (OPEN-ITEMS line "engine drawer" is STALE) | all 4 v5 indexes |
| At Will browser sweep (87 pages, 375 and 1440, reduced motion) | DONE: 0 errors, 0 overflow, 0 stuck, only the beacon goes out | Silence, Slow Take and Loop full sweeps were stopped when the redesign was decided; rerun after the redesign |
| axe a11y | OPEN | At Will: 4 target-size hits. At 1440×800 the rail's last link "Recall it" sits under the rail's Leave (discrimination-and-harassment, legal-advice-with-no-money) |
| FAQ page with FAQPage schema (§4) | OPEN, no decision recorded | none in any remake; Long After and Weighing have one |
| Book-wide Sources page with "Cited in" (§4) | OPEN, no decision recorded | sources per chapter only |
| For professionals page | OPEN for At Will, Silence and Loop | Slow Take only |
| Browser and full pipeline gates (pipeline.sh without --fast) | OPEN | never run on any remake |
| "Last reviewed" date | OPEN | it is the build date (rebuilding changes only the dates), not a real review date |
| Share cards | OPEN | Slow Take says 75 (book has 76); Silence and Loop were repainted by hand and are type only; At Will correct |
| Slow Take: "federal 911 office" tel link | DONE 14 Dec | engine fix: "911 office" and "911 calls" are not tap-to-call |
| Loop 678-678 now an sms: link | DONE (checklist and OPEN-ITEMS STALE) | |
| Loop Share hidden by CSS only (`.share{display:none}`) | OPEN | the markup still ships; Loop refuses share/tracking by stance |
| At Will: sheets lack the work-device sentence | OPEN | |
| Fonts: ✕ (drawer close) missing in all 4; → and ğ missing in Loop | OPEN | glyph check against the base and ext subsets |
| Only a light theme-color | OPEN | all 4 |
| Decision-log counts (ST14 says 75/77; LO17 arithmetic) | STALE RECORD | |
| Stale OPEN-ITEMS lines: At Will Phase 2.5, Silence Phase 1 gate and Phase 0 intake, scene-label owner checks (answered by R1) | STALE RECORD | |
| `design/_shared/guards` (Step 0 item 3) | OPEN | never built |

## 9. Other sites and housekeeping

| Item | Status |
|---|---|
| Fractal: verify_seo fails on `sectors/ent/` (Fractal² files) | OPEN |
| Fractal: Spiritual Lens tables, stage grouping, secondary sources, kicker order | OWNER |
| Fractal: "26 sectors wide" tagline in sites.json and Loop drawer | DONE (STALE): only `scripts/credit-scan.py` still has it; og.png still says 26 (needs a redraw) |
| Fractal: deploy, version bump, Updates line | AT DEPLOY |
| `nf-catalogue-sweep.py --dry` reports drawer markup changes in 7 books | OPEN (cosmetic markup normalisation) |
| Share images (og.png) not regenerated this round for any book | OPEN: Playwright works here, so they can be redrawn now |
| Decisions waiting: Facebook link, feedback box, composite-story tag, share cards, cross-links, Decoder quick exit | OWNER. "AI-use disclosure" in that list is STALE (done in pass C) |
| Housekeeping: Wookbook sites.json layout; unconfirmed Netlify suspension or GitHub Action claims | OPEN |
| STATUS.md flags (8 Dec): "says 310 tactics" / "349 tactics" / "25 traditions" on Root, Music, Portals, Seals, NFC; Portals and Seals no meta description; NFC beacon missing live | Needs a fresh live check from a session that can reach the site. The repo NFC has the beacon |

---

## Counts

- Recommended fixes checked: **~150**
- DONE and verified in built pages: **~112**
- OPEN: **~24** (8 are remake §4 and quality items)
- OWNER decisions: **~14**
- AT DEPLOY steps: **~9**
- STALE records to tick or correct: **~14** (PRO-AUDIT hub lines, OPEN-ITEMS engine drawer, teleprompter, 26 sectors, AI-use disclosure, Hourglass in the Long After doc, FACTS-TO-CHECK sick leave, decision-log counts, Loop 678, NFC checklist top table, remake phase lines)
- REGRESSED: **0** found. No fix from any pass has been undone in the built pages.
