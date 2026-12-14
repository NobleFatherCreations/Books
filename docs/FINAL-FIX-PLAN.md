# Final fix plan: every fix, per book, in order (8 Dec 2026)

This is the readable, complete version of `docs/OPEN-ITEMS.md`, laid out book by book in the order to do them.
`OPEN-ITEMS.md` stays the working ledger (tick lines there). Sources: the 8 Dec live check of every page, the 6 Dec
credit audit, the 7 Dec master audit (SEO, sources, Leave button, privacy), the Field Guide [FG] safety review, and
every branch and handoff (see `docs/handoff-2026-12-08/05-HOW-THIS-WAS-BUILT.md`).

**How each book is finished:** do every line in its section → run its checks → you say "deploy <book>" → one deploy.
A book never ships with only part of its fixes. "Ready for professional review" = the checklist in
`docs/BOOK-FLOW-V4.md` §4.

Legend: **[YOU]** only the owner can do or decide · [FG] Field Guide safety item · [LIVE] wrong on the live site now ·
✅ already done

> **14 Dec:** most of this plan has now shipped. The current state and what is still open are in `docs/OPEN-ITEMS.md` → "Post-deploy check (14 Dec)".

---

## Part 0. Do these first (once)
1. [YOU] GitHub → Books → Settings → General → Default branch → `main`.
2. [YOU] Archive the Wookbook and Castings repos (everything is in Books).
3. [YOU] Give the Noble Codex a repo (its source exists only in your zip).
4. Register the 4 unregistered Netlify sites in `sites.json` (rosepantheon, noble-codex-hub, fractal2-corporate, noble-nfc-guide).
5. **Build the shared fixes once in the build scripts** (Part 1), so each book's round reuses them.

## Part 1. Shared fixes (build once, then apply in each book's round)
| Fix | Books that need it |
|---|---|
| **Privacy facts panel** (no ads, no cookies, no accounts, anonymous page count only; template = The Weighing's "Hosts contacted: none, except an anonymous visit counter") | all except Weighing and Long After ✅. Homepage and Decoder must stop saying "nothing tracking you" / "does not track" |
| **Browser storage**: remove, or disclose and add a clear-all button | Fractal, Feminine, Playground (badges: clear-all for parents), Festie Codex, Decoder (UI state), Root (personal drafts) |
| **Leave / quick-exit button**, at least 44×44, on every page | none at all: Loop, Fracture, Fractal, Feminine, **Playground (top priority)**, Festie Bible, Festie Codex, Root. Too small or on few pages: Silence (9/48), Repair (20/50), At Will (10/49), Slow Take (1/47), Sacred Divide (94×36; home only in-page) |
| **Help line on the first screen** | most books (Weighing ✅; Long After: re-check at 390 px) |
| **Contact email** | all except Fracture, Fractal, Sacred Divide, Festie Bible, NFC guide, Long After ✅ |
| **Corrections process** (copy the `/faith` pattern) | all except Sacred Divide and Long After ✅ |
| **"For professionals" link** | all except Long After ✅ |
| **Licence line on the index page** | Silence, Repair, At Will, Slow Take, Loop, Decoder, Root, Listening Room, Portals, NFC guide |
| **Meta description = tagline repeated** [LIVE] (`build_jsbook.py` `book_meta()`; texts in `docs/SUBMISSION-PACKETS.md` §3) | Silence, Repair, At Will, Slow Take, Loop; `hub/llms.txt` lines for those + Weighing |
| **Credits at first use + "Terms and who coined them"**; "coercive control" → Evan Stark | per book below; Fractal/Fractal²/Sacred Divide through the template reading `content/decoder-v20/attributions.tsv` |
| **Sources list** | thin or missing: Playground, Codex, Loop, Repair, Silence, Fractal, Decoder, Fracture, Festie Bible, At Will, Slow Take |
| **Page weight** (`scripts/seo/perf.js`) | Codex 14 MB, Fractal 7.8, Feminine 4.5, Playground 4.3, Decoder 3.9, Root 2.9, Festie Bible 2.8 |
| **Counts** (335 tactics, 34 traditions) [LIVE] | already right in the repo; fixed by each book's deploy |
| Make `credit-scan.py` a deploy gate (no uncredited Tier A term) | all, once |

---

## Tier A: the two finished books (polish to professional-review standard; no redesign)

### 1. The Long After (live v6; repo v6.1 built, not deployed)
- ✅ Credits: 13 coined terms credited in 30 chapters + 15 A–Z entries + "Terms and who coined them" (8 Dec, other session).
- ✅ Privacy note now names the anonymous counter; storage checked (none); contact + corrections email added.
- ✅ [FG] records storage, stalking after leaving, children as messengers: covered. ✅ 263 sources, every chapter.
- [ ] Browser checks for v6.1: `bash scripts/longafter-pipeline.sh` (375/1440 screenshots, axe, perf, help line on first screen at 390 px).
- [ ] 2 SEO warnings: five "Read more" link texts on questions-people-ask; 2 keywords not in the first 100 words.
- [ ] "For professionals" ✅ exists; licence/help line: confirm in the pipeline run.
- [ ] Optional: rhymes (83 chapters), like The Weighing, once you've read those.
- → **Ready to deploy after the pipeline passes.** Say "deploy The Long After".

### 2. The Weighing (live v5.6 = repo)
- [ ] Point `credit-scan.py` at every Weighing page (it scans only the cover now), then credit 2 Tier A terms where used and 6 Tier B once; credit the origin of "gaslighting".
- [ ] [YOU] Read the 7 Dec tone edits and the 61 rhymes (nobody has yet).
- [ ] Orphan reference (Kahneman and Klein 2009) tied to a chapter; soften or source soft claims; check DOIs in FACTS-TO-CHECK.
- [ ] Swan and Snow figure: check.
- [ ] Person JSON-LD: add `url`.
- [ ] [FG] Misuse line ("don't use this to diagnose people"); first screen ~600 words: shorten.
- [ ] Meta description and `llms.txt` line repeat the tagline.
- [ ] `voice-check.py` is stale (flags tool cards): update.
- [ ] Design gaps vs the approved comp (kit card dialog, movement V plate, opener initial, cover button words): finish or [YOU] accept as is.
- [ ] [YOU] The relaxed guards (cover safety notice rule) need your yes.
- [ ] Real Safari / real phone test.

## Tier B: mature books that match live

### 3. Pattern Decoder (live v22; repo v23 built: restores the 23 Nov work live lost)
- ✅ Credits on all 367 tactics/patterns.
- [ ] Live v22 still says 310 in one place (fixed in v23).
- [ ] "Does not track" / "nothing is saved" wording vs the beacon and the UI state it stores: fix wording or storage.
- [ ] Research claims on 48 tactic pages: audit against sources; one page missing canonical; licence line.
- [ ] 3.9 MB: lazy-load.
- [ ] Review checklist (`docs/DECODER-REVIEW-CHECKLIST.md`): real-device frame rate, daylight theme, print stylesheet, screen-reader pass, clinical read of safety scripts, human read of auto-bolding and the 58 quote entries, Astra font lacks + and %, stale DESIGN.md, add `scripts/verify-decoder.mjs`.
- [ ] [YOU] Skim the 55 new "Also called" names (`content/decoder-v21/aliases.json`).

### 4. The Fracture (v6)
- [ ] Credits: 6 Tier A, 14 Tier B.
- [ ] ~89k words of real-world claims: sourcing pass (sources on 12 of 15 pages; confirm entries for Haidt, Brown, Porges, Maté, Frankl; source the autoimmune-style statistics).
- [ ] [YOU] Decide the political tone.
- [ ] No living people in titles or summaries (defamation rule): check.
- [ ] Leave button (none); help line; privacy wording is already the model ✅; contact ✅.

### 5. Playground Protectors (children's book, v6) — safety first
- [ ] **Leave button (none) and help line: top priority.**
- [ ] Credits: 6 Tier A incl. "tricky people" (125 uses; confirm Pattie Fitzgerald, Safely Ever After, then credit).
- [ ] "Grown-up corner" research (Kipling Williams, Neff, Haidt…) needs sources; add a Sources list.
- [ ] Badges and session flag stored on the device: disclose + clear-all button for parents.
- [ ] [YOU] "Shaela": confirm no real child is identifiable.
- [ ] No scene where a child confronts an adult; check body-safety terms.
- [ ] 56k words / 4.3 MB: weight. Keeps its gamification (this book wants it).

### 6. The Sovereign Divine Feminine (v6)
- [ ] Credits: 21 Tier A, 15 Tier B; no originator named anywhere (Stark, Freyd, de Becker, Hassan, Lifton, Siegel, Walker).
- [ ] Leave button (none); help line; licence line.
- [ ] Stores reading position, beads, font size on first load: remove or disclose.
- [ ] 4.5 MB; reading grade 10 → lower.
- [ ] Reword the mirror-scene confrontation; define who "woman" means here; a line for secular readers; define SOVEREIGN terms on their pages.

### 7. The Festie Codex (v15)
- [ ] Credits: 14 Tier A (several partly), 22 Tier B; cite researchers accurately (Cialdini 23 mentions, Walker 22, Kahneman 20, Lifton 14, Bowlby, Hassan, Festinger, Gilbert); Sources list.
- [ ] 14 MB: a light/offline version.
- [ ] Leave button (none); help line on the gate; decorative gate text read badly by screen readers.
- [ ] Stores font size and a mute flag: disclose or remove; music only on tap (check).
- [ ] Licence/contact; harm-reduction check.

## Tier C: mature books whose live copy is behind

### 8. The Sacred Divide (v6)
- [ ] Credits: 9 Tier A repeated on all 35 pages (the 25-tactic grid template), 17 Tier B → via the template.
- [ ] Live says 310 [LIVE].
- [ ] Help line at the top; Leave at least 44×44 and on the home page; explain the "–" cells; every grade needs a source and an "as of" date.
- [ ] Privacy panel; homepage privacy wording must match.

### 9. The Festie Bible (v11)
- [ ] Credits: 10 Tier A, 13 Tier B; source the overdose and harm statistics.
- [ ] Live says 310 [LIVE]. Leave button (none, 293 pages).
- [ ] Guides are inside page code: give each a plain page or PDF.
- [ ] 2.8 MB; privacy panel.

### 10. The Repair (v4; not remade, gets a full round)
- [ ] Credits: "coercive control" → Evan Stark; 1 Tier B.
- [ ] Sources list (claims about "the behaviour-change literature" need citations).
- [ ] [FG] danger line and 988; no advice that involves contacting the person you harmed; certified-program line; WACDVIP reference.
- [ ] Leave on every page at 44×44 (now 60×28, 20 of 50 pages); meta description; licence, contact, corrections, professionals, help line, privacy panel.
- [ ] Live says 310 [LIVE].

### 11. The Fractal (v4) — read the live diff first (20 of 56 pages differ)
- [ ] Credits: 46 Tier A, 33 Tier B → through the template reading `attributions.tsv`.
- [ ] 26 sector pages have swapped definitions; 30 vs 26 sectors and 2,700 vs 2,340 examples disagree.
- [ ] Zero outside sources (604 research-style cues); "by design" contradiction; Mirror numbering; soften absolutes; "pattern, not cult" wording.
- [ ] Stores 3 items on first load: remove or disclose. 7.8 MB. Leave button (none); help line.
- [ ] `/fractal/entertainment` and `/fractal2/entertainment` return 404 [LIVE]: [YOU] redeploy, replace with Fractal² Entertainment, or remove.
- **Fractal² (own track, after this):** [YOU] v6 vs v5 decision; real-phone test; credits 39 Tier A / 23 Tier B; wire `/fractal2` on the domain; Corporate chains only at fractal2-corporate.netlify.app; [YOU] review composites v3 (The Paper Child, The Calling Trap, Five machines one school), film plates, "Why I Wrote This", mission statement drafts; [YOU] resume the Universal rebuild?

## Tier D: the four remakes (Book Flow v4, one at a time, no interim deploys)
Every fix below becomes a requirement of the remake, not a patch. Process: `docs/BOOK-FLOW-V4.md`.

### 12. The Silence (v4, ~11k words → ~55–65k; outline ready)
- Step 0 tooling first (shared builder proven on The Long After, `pipeline.sh --book`, shared guards).
- Must include: credits ("coercive control" → Stark); sources for the male-victim statistics; routing to 1in6 / MaleSurvivor; comparison with women's experiences without grievance (AUDIT 6) [FG]; Leave everywhere; licence, contact, corrections, professionals, help line, privacy panel, unique meta descriptions.

### 13. At Will (v4)
- Must include: credits (Stark; 1 Tier B); cited research for arbitration and loyalty-debt claims; danger routing; reading grade ≤ 8; "ask a lawyer" wording by country; warning about documenting on work devices [FG]; Sources; all shared fixes.

### 14. The Slow Take (v4)
- Must include: 2 Tier B credits; a source for the statistics; APS/ADRC routing; reading grade ≤ 8; autonomy wording; large-print option [FG]; Leave everywhere (now 1 of 47 pages); Sources; all shared fixes.

### 15. The Loop (v4)
- Must include: credits (3 Tier A, 7 Tier B); sources for the gambling-research, scrolling and attention-span claims; sextortion routing (Take It Down, CCRI); teen reading level [FG]; Leave (none now); licence; beacon disclosure (its privacy claim is the strongest in the library: keep it); **no gamification or tracking**.
- [YOU] Until each remake ships, its live pages say 310 and repeat the tagline. OK to leave? If an [FG] safety line is a real risk, approve a safety-only patch for that book.

## Tier E: tools, homepage, then secondary work last

### 16. The Root
- [ ] Live says 349/25 [LIVE]. Disclaimer + 988 line; credit Jung's "shadow" and any named method.
- [ ] Stores the reader's own drafts in the browser (most personal data in the library): disclose clearly + clear-all, or stop storing.
- [ ] Leave button (none; it is a personal-reflection tool); no-confront check; 2.9 MB.
- [ ] SEO: no canonical, h1, social tags, schema or sitemap.

### 17. Homepage (v19, matches live; deploys only on "deploy the homepage")
- [ ] Privacy wording ("nothing tracking you") vs the beacon; `llms.txt` repeated-tagline lines.
- [ ] Counts/links refreshed after Tiers A–B ship; `scripts/verify-hub.mjs` rewritten to the new layout.

### 18. The Listening Room
- [ ] Live says 349/25 [LIVE]; 1 Tier B credit; content notes on abuse/self-harm songs; privacy wording.
- [ ] Second origin (`noblemusic.netlify.app`): say so or host on the same site. SEO tags missing.

### 19. Shop (Portals)
- [ ] Live says 349/25; no meta description; CPSIA adults-only line; check material claims; advise locking the NFC chip; licence line.

### 20. Press (Seals)
- [ ] Live says 349/25.

### 21. The Casting
- [ ] Matches live; no open fixes. Review last.

### 22. NFC guide (`/nfc`)
- [ ] Live says 349/25; **live page has no Cloudflare beacon** (repo has it); dual-use tracking note; teach tag locking and your own redirect in the beginner recipes; licence line.

---

## Your decisions (none blocks Tiers A–C)
- [ ] Discreet mode changes the tab title to "Reading"?
- [ ] Facebook link · feedback box · AI-use disclosure · "composite story" tag · share cards for 13 books · cross-links plan · Decoder private reading / quick exit.
- [ ] Wookbook July redesigns: want a side-by-side for ideas? (say "review the July redesigns")
- [ ] Rhymes for the other books, after you read The Weighing's.

## Scale of the work (planning)
Tier A: 1–2 sessions each. Tier B–C: 1–2 sessions per book (credits and sources are the biggest parts). Tier D: 2–4
sessions per remake. Tier E: under a session each.
