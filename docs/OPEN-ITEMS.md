# MASTER FIX FILE — Noble Father Creations

**The one file for everything still to fix, and the plan to fix it.** Last reconciled 2026-12-08, after all 18 GitHub
branches were merged into `claude/hopeful-brahmagupta-yzhqr6` and every live page was byte-checked.

## Why the data kept going stale (what was found on 8 Dec)
1. **Work was stranded on side branches.** Every session gets its own branch. 10 of 18 branches held work that never came
   back. The worst: the Decoder's credit work (v21/v22) was deployed live on 6 Dec from a branch nobody else could see.
   That deploy also silently replaced the Decoder's 23 Nov rebuild. And the homepage "Who made this" (live since 23 Nov)
   was missing from the working copy. **Fixed:** all 18 merged; the Decoder was rebuilt with both lines of work (v23, not deployed).
2. **New sessions start from a stale branch.** The GitHub default branch is `claude/wookbook-castings-consolidate-4zyo0d`
   (27 Oct). Every fresh session clones that October snapshot unless told otherwise. **Needs you** (step 1 below).
3. **Deploys are not recorded by git.** Netlify deploys come from the CLI, so the repo only knows about a deploy if the
   session wrote it down. **Fixed:** `scripts/record-deploy.py` writes deploy ID + commit + branch into `sites.json`.
4. **Too many lists, each a dated snapshot.** Field Guide, MASTER-BOOK-AUDIT, handoffs, MEMORY, sites.json openItems,
   the credit audit. **Fixed:** this file is the only work list; `docs/STATUS.md` is the only live-state page (generated).
5. **The 23 Nov "deploy set" never shipped.** The 310→335 tactics count, Sacred Divide rename, menu counts and Decoder
   back-links were fixed in the repo for 20 sites on 23 Nov but only some were deployed. That is why `STATUS.md`
   shows DRIFT on 14 sites. Nothing is broken in the repo; those sites just need shipping.

## The three files (the whole system)
| File | What it is | Who writes it |
|---|---|---|
| `docs/STATUS.md` | What is live right now, page by page, plus any stranded branch | `python3 scripts/live-status.py` only |
| `docs/OPEN-ITEMS.md` (this) | Everything still to fix, and the plan | Hand-kept; tick lines off |
| `sites.json` | Versions, changelogs, last deploy (ID, commit, branch) | `scripts/record-deploy.py` + changelog entries |

## Session routine (every session, 2 minutes)
1. `git fetch origin && git merge origin/<default branch>`. Then `python3 scripts/live-status.py`. Read `docs/STATUS.md`.
   If it lists a stranded branch, merge it first.
2. Pick work from this file. Don't start from a handoff or audit doc.
3. Fix in the repo, build, gate, commit, push.
4. Deploy only the site you name. Then `python3 scripts/record-deploy.py <slug> <deployId> "<summary>"`, tick the lines here, commit, push.
5. Before ending: push, and make sure `STATUS.md` shows no stranded branch.

## THE PLAN (in order)

**Step 1 — GitHub housekeeping (needs your yes; 5 minutes)**
- [ ] [YOU] Make one permanent branch the default (recommended: create `main` from `claude/hopeful-brahmagupta-yzhqr6`, set it as default in GitHub → Settings → Branches). Then every new session starts from up-to-date work.
- [ ] [YOU] Delete the 18 old `claude/*` branches on GitHub. All their commits are now in this branch; nothing is lost. I can do this on your word.
- [ ] From then on: each session merges its branch back into `main` before it ends (step 5 above).

**Step 2 — Ship what is already fixed (one round, sites named by you)**
Each is rebuild → quick check → deploy → `record-deploy.py`. Sizes are small; most are a menu-count change.
- [ ] Pattern Decoder v23: credits (live) + deeper pages, routes, share cards, llms links (built 8 Dec). Run its suite first (`node scripts/decoder-verify.js`).
- [ ] The 310→335 group: Silence, Repair, At Will, Slow Take, Sacred Divide, Festie Bible (all pages differ live; repo is current).
- [ ] The 349/25→335/34 group: Root, Listening Room, Portals, Seals, NFC guide (NFC also restores the missing beacon).
- [ ] Loop (48 of 49 pages differ) and Fractal (20 of 56 differ): read the diff first. Unknown what is waiting.
- [ ] `/fractal/entertainment` is DOWN (404): decide redeploy or remove from `sites.json`.
- Already MATCH, no deploy needed: Homepage, Weighing, Long After, Feminine, Children, Festie Codex (wook), Fracture, Casting.

**Step 3 — Credits (from the 6 Dec credit audit, `docs/CREDIT-AUDIT-REPORT.md`)**
- [ ] Fractal, Fractal² and Sacred Divide templates read the Decoder's credit register (`content/decoder-v20/attributions.tsv`), giving one Source line per tactic. Clears most gaps in one change.
- [ ] "Coercive control" → credit Evan Stark at first use in 12 books.
- [ ] Each prose book: credit at first use + a "Terms and who coined them" list in its About section.
- [ ] Make `scripts/credit-scan.py` a deploy gate (no uncredited Tier A term), like the Decoder build.

**Step 4 — Build-script fixes that touch every book (do once)**
Meta descriptions, privacy facts line, licence, contact, corrections, professionals link (see "Fixes that apply to many sites" below).

**Step 5 — Safety and legal content, book by book** (the [FG] lines under each site below). Highest risk first: Children, Repair, Loop, Silence, Slow Take, At Will, Feminine, Codex.

**Step 6 — Sources lists, page weight, SEO** (per-site lines below).

**Step 7 — Your decisions** (bottom of this file). None blocks steps 1–6.

## Fixes that apply to many sites (do once, in the build scripts)

- [ ] **Wrong counts live** — see `docs/STATUS.md` (14 sites). Repo is already correct; covered by Plan step 2.
- [ ] **Meta description is just the tagline repeated [LIVE]** on Silence, Repair, At Will, Slow Take, Loop. Fix in `scripts/seo/build_jsbook.py` `book_meta()`, using the descriptions in `docs/SUBMISSION-PACKETS.md` §3. `hub/llms.txt` has the same repeated-tagline lines for those books and for The Weighing.
- [ ] **Privacy wording.** Homepage says "nothing tracking you" but every page carries the Cloudflare beacon. Add one plain "Privacy facts" line to every book: no ads, no cookies, no accounts, anonymous page-count only.
- [ ] **Contact email visible** only on Fracture, Fractal, Sacred Divide, Festie Bible, NFC guide. Missing on the rest.
- [ ] **Corrections process** (copy the `/faith` pattern) missing on most books.
- [ ] **"For professionals" page or link** exists only on The Long After.
- [ ] **Licence line on the index page** missing on Silence, Repair, At Will, Slow Take, Loop, Decoder, Root, Listening Room, Portals, NFC guide.
- [ ] **Help line on the first screen** missing on most books (Field Guide wants it; Weighing handled differently).
- [ ] **Leave / quick-exit button gaps** — see the table in `docs/MASTER-BOOK-AUDIT-2026-12-07.md`.
- [ ] **Sources list and credits** missing or thin on: Children, Codex, Loop, Repair, Silence, Fractal, Decoder, Fracture, Festie Bible, At Will, Slow Take.
- [ ] **Page weight:** Codex 14 MB, Fractal 7.8 MB, Feminine 4.5 MB, Children 4.3 MB, Decoder 3.9 MB, Root 2.9 MB, Festie Bible 2.8 MB.
- [ ] **First-load browser storage** in Fractal, Feminine, Children, Codex (breaks the "stores nothing" claim). Root keeps personal drafts. Check and either remove or disclose.

## By site

### The Weighing — live, v5.6 + rhymes
- [ ] Credits: 2 Tier A terms not credited where used, 6 Tier B to credit once [credit audit].
- [ ] Nobody has read the 7 Dec tone edits or the 61 rhymes yet — owner read pending.
- [ ] Test on real Safari / real phone.
- [ ] Swan and Snow figure to check.
- [ ] Orphan references: Kahneman and Klein 2009 not tied to a chapter.
- [ ] Credit the origin of "gaslighting".
- [ ] Soften or source a few soft claims; check the DOIs in FACTS-TO-CHECK.
- [ ] Person JSON-LD missing `url`.
- [ ] Misuse line ("don't use this to diagnose people") and ~600-word first screen [FG].
- [ ] `scripts/book/voice-check.py` is stale (flags tool cards); text gate only guards future drift.
- [ ] Meta description and `llms.txt` line repeat the tagline.

### The Long After
- [ ] Credits: "coercive control" without Evan Stark [credit audit].
- [ ] Wisconsin legal wording to review [FG].
- [ ] Where records are stored, stalking after leaving, children as messengers — add short notes [FG].
- [ ] Sources/credits check.

### The Silence
- [ ] Credits: "coercive control" without Evan Stark [credit audit].
- [ ] Live says 310 tactics [REDEPLOY]. Meta description repeats tagline.
- [ ] Sources for the male-victim statistics; route to 1in6 / MaleSurvivor; add comparison with women's experiences [FG].
- [ ] Licence line, contact email, corrections, professionals link, help line.

### The Repair
- [ ] Credits: "coercive control" without Evan Stark; 1 Tier B [credit audit].
- [ ] Live says 310 [REDEPLOY]. Meta description repeats tagline.
- [ ] Add a danger line and 988; no advice that involves contacting the person you harmed; certified-program line; WACDVIP reference [FG].
- [ ] Sources list.

### At Will
- [ ] Credits: "coercive control" without Evan Stark; 1 Tier B [credit audit].
- [ ] Live says 310 [REDEPLOY]. Meta repeats tagline.
- [ ] Danger routing; reading grade 9; "ask a lawyer" wording; warning about documenting on work devices [FG].
- [ ] Sources list.

### The Slow Take
- [ ] Credits: clean on Tier A; 2 Tier B to credit once [credit audit].
- [ ] Live says 310 [REDEPLOY]. Meta repeats tagline.
- [ ] APS/ADRC routing; reading grade 9; autonomy wording; large-print option [FG].
- [ ] Sources list.

### The Loop
- [ ] Credits: 3 Tier A, 7 Tier B [credit audit].
- [ ] Meta repeats tagline.
- [ ] Sextortion routing (Take It Down, CCRI); source the algorithm and mental-health claims; teen reading level [FG].
- [ ] Licence line. Must keep refusing gamification/tracking.

### The Fracture
- [ ] Credits: 6 Tier A, 14 Tier B [credit audit].
- [ ] ~89k words of real-world claims need a sourcing pass.
- [ ] Decide political tone.
- [ ] Help line; contact email already visible.
- [ ] No living people in titles or summaries.

### The Fractal and Fractal²
- [ ] Credits: Fractal 46 Tier A / 33 Tier B; Fractal² 39 / 23. Fix through the template reading `attributions.tsv` [credit audit].
- [ ] 26 sector pages have swapped definitions.
- [ ] 30 vs 26 sectors and 2,700 vs 2,340 examples disagree.
- [ ] Zero outside sources; "by design" contradiction; Mirror numbering; absolutes to soften.
- [ ] 7.8 MB; help line; "pattern, not cult" wording; check citations.
- [ ] `/fractal/entertainment` and `/fractal2/entertainment` both return 404 [LIVE].
- [ ] Fractal² v6 vs v5 decision and real-phone test.

### The Sacred Divide
- [ ] Credits: 9 Tier A, repeated on all 35 pages (the 25-tactic grid template); 17 Tier B [credit audit].
- [ ] Live says 310 [REDEPLOY].
- [ ] Help line at the top; explain the "–" cells; every grade needs a source and an "as of" date; homepage privacy wording must match.

### The Sovereign Divine Feminine
- [ ] Credits: 21 Tier A, 15 Tier B. No originator is named anywhere (Stark, Freyd, de Becker, Hassan, Lifton, Siegel, Walker) [credit audit].
- [ ] Help line, licence line, 4.5 MB, reading grade 10.
- [ ] Reword the mirror-scene confrontation; define who "woman" means here; add a line for secular readers.
- [ ] Define SOVEREIGN terms on its pages.

### Playground Protectors (children's book)
- [ ] Credits: 6 Tier A incl. "tricky people" (125 uses; widely credited to Pattie Fitzgerald, Safely Ever After: confirm, then credit) [credit audit].
- [ ] Leave button and help line.
- [ ] 56k words / 4.3 MB.
- [ ] "Shaela" — confirm no real child is identifiable.
- [ ] No scene where a child confronts an adult; check body-safety terms.
- [ ] Sources list.

### The Festie Bible
- [ ] Credits: 10 Tier A, 13 Tier B [credit audit].
- [ ] Live says 310 [REDEPLOY].
- [ ] Guides are inside page code; give each a plain page or PDF.
- [ ] 2.8 MB; sources.

### The Festie Codex
- [ ] Credits: 14 Tier A (several partly credited), 22 Tier B [credit audit].
- [ ] 14 MB — make a light/offline version.
- [ ] Decorative gate text read badly by screen readers; help line on the gate.
- [ ] Music starts only on first tap.
- [ ] Licence/contact; harm-reduction check; cite researchers accurately.

### The Pattern Decoder — live v22 (6 Dec), repo v23 built 8 Dec
- [ ] Deploy v23 (Plan step 2). Live v22 still says 310 in one place.
- [x] 2026-12-06 Credits on all 367 tactics/patterns (v21/v22, live).
- [ ] 3.9 MB: lazy-load.
- [ ] Open items: real-device frame rate, daylight theme, print stylesheet, screen-reader pass, clinical read of safety scripts (`docs/DECODER-REVIEW-CHECKLIST.md`), human read of auto-bolding and the 58 quote entries, Astra font lacks + and %, stale DESIGN.md, add `scripts/verify-decoder.mjs`.
- [ ] [YOU] Skim the 55 new "Also called" names in `content/decoder-v21/aliases.json`.
- [ ] "Does not track" wording vs the beacon.

### The Root
- [ ] Credits: clean [credit audit].
- [ ] Live says 349/25 [REDEPLOY].
- [ ] Disclaimer plus 988 line; 2.9 MB; no-confront check; personal drafts storage.
- [ ] No SEO tags yet.

### The Listening Room
- [ ] Credits: 1 Tier B [credit audit].
- [ ] Live says 349/25 [REDEPLOY].
- [ ] Content notes on abuse/self-harm songs; privacy wording vs counter.
- [ ] Second origin (`noblemusic.netlify.app`) to check.
- [ ] No SEO tags yet.

### Portals
- [ ] Live says 349/25 [REDEPLOY].
- [ ] No meta description.
- [ ] CPSIA adults-only line; check material claims; advise locking the NFC chip.

### NFC guide (`/nfc`)
- [ ] Live says 349/25 [REDEPLOY].
- [ ] Live page has no Cloudflare beacon; repo copy has it [LIVE] [REDEPLOY].
- [ ] Dual-use tracking note; teach tag locking and your own redirect in the beginner recipes; licence line.

### Seals
- [ ] Live says 349/25 [REDEPLOY].

### Homepage (hub) — live matches repo (v19, 8 Dec check)
- [ ] Privacy wording ("nothing tracking you") vs beacon; `llms.txt` repeated-tagline lines for 6 books.
- [ ] `scripts/verify-hub.mjs` still encodes the old layout.
- Deploys only on your words "deploy the homepage".

## Your decisions waiting (from the handoff)
- [ ] [YOU] Facebook link (Instagram/Threads/TikTok are live on the homepage)
- [ ] [YOU] Feedback box
- [x] 2026-11-23 `/about` page and "Who made this" (live).
- [ ] [YOU] AI-use disclosure
- [ ] [YOU] "Composite story" tag
- [ ] [YOU] Share cards for 13 books
- [ ] [YOU] Cross-links plan
- [ ] [YOU] Decoder: private reading / quick-exit

## House-keeping
- [ ] Wookbook `sites.json` layout is outdated.
- [ ] Unverified claims about a Netlify suspension and a failing GitHub Action — never confirmed.
- [ ] Optional: rhymes for the other 13 books once you've read The Weighing's.

## Done

(Move ticked lines here with their date.)
