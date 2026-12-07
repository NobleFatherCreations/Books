# Every little fix, site by site (7 Dec 2026)

Compiled from: the NFC Field Guide (Ch 2 and Ch 11 per-book items), MEMORY.md, `docs/handoff-2026-11-23/02` and `03`, `docs/FRACTAL-DIGEST.md`, `docs/HANDOFF-WEIGHING-2026-11-24.md`, `sites.json` openItems, and today's live-vs-repo checks.

**How to read it.** [LIVE] = checked against the live site today. [FG] = carried from the Field Guide scan of 4–5 Dec (not re-checked today). [REDEPLOY] = already fixed in the repo, needs you to name the site for deploy. Nothing here has been deployed except The Weighing.

## Fixes that apply to many sites (do once, in the build scripts)

1. **Wrong counts live [LIVE].** Live pages still say 310 tactics on Silence, Repair, At Will, Slow Take, Sacred Divide, Festie Bible, and one place on the Decoder. Live Root, Listening Room, Portals, NFC guide and Seals still say 349 tactics and 25 traditions. Repo already says 335 tactics and 34 traditions. [REDEPLOY] each by name.
2. **Meta description is just the tagline repeated [LIVE]** on Silence, Repair, At Will, Slow Take, Loop. Fix in `scripts/seo/build_jsbook.py` `book_meta()`, using the descriptions in `docs/SUBMISSION-PACKETS.md` §3. `hub/llms.txt` has the same repeated-tagline lines for those books and for The Weighing.
3. **Privacy wording.** Homepage says "nothing tracking you" but every page carries the Cloudflare beacon. Add one plain "Privacy facts" line to every book: no ads, no cookies, no accounts, anonymous page-count only.
4. **Contact email visible** only on Fracture, Fractal, Sacred Divide, Festie Bible, NFC guide. Missing on the rest.
5. **Corrections process** (copy the `/faith` pattern) missing on most books.
6. **"For professionals" page or link** exists only on The Long After.
7. **Licence line on the index page** missing on Silence, Repair, At Will, Slow Take, Loop, Decoder, Root, Listening Room, Portals, NFC guide.
8. **Help line on the first screen** missing on most books (Field Guide wants it; Weighing handled differently).
9. **Leave / quick-exit button gaps** — see the table in `docs/MASTER-BOOK-AUDIT-2026-12-07.md`.
10. **Sources list and credits** missing or thin on: Children, Codex, Loop, Repair, Silence, Fractal, Decoder, Fracture, Festie Bible, At Will, Slow Take.
11. **Page weight:** Codex 14 MB, Fractal 7.8 MB, Feminine 4.5 MB, Children 4.3 MB, Decoder 3.9 MB, Root 2.9 MB, Festie Bible 2.8 MB.
12. **First-load browser storage** in Fractal, Feminine, Children, Codex (breaks the "stores nothing" claim). Root keeps personal drafts. Check and either remove or disclose.

## By site

### The Weighing — live, v5.6 + rhymes
- Nobody has read the 7 Dec tone edits or the 61 rhymes yet — owner read pending.
- Test on real Safari / real phone.
- Swan and Snow figure to check.
- Orphan references: Kahneman and Klein 2009 not tied to a chapter.
- Credit the origin of "gaslighting".
- Soften or source a few soft claims; check the DOIs in FACTS-TO-CHECK.
- Person JSON-LD missing `url`.
- Misuse line ("don't use this to diagnose people") and ~600-word first screen [FG].
- `scripts/book/voice-check.py` is stale (flags tool cards); text gate only guards future drift.
- Meta description and `llms.txt` line repeat the tagline.

### The Long After
- Wisconsin legal wording to review [FG].
- Where records are stored, stalking after leaving, children as messengers — add short notes [FG].
- Sources/credits check.

### The Silence
- Live says 310 tactics [REDEPLOY]. Meta description repeats tagline.
- Sources for the male-victim statistics; route to 1in6 / MaleSurvivor; add comparison with women's experiences [FG].
- Licence line, contact email, corrections, professionals link, help line.

### The Repair
- Live says 310 [REDEPLOY]. Meta description repeats tagline.
- Add a danger line and 988; no advice that involves contacting the person you harmed; certified-program line; WACDVIP reference [FG].
- Sources list.

### At Will
- Live says 310 [REDEPLOY]. Meta repeats tagline.
- Danger routing; reading grade 9; "ask a lawyer" wording; warning about documenting on work devices [FG].
- Sources list.

### The Slow Take
- Live says 310 [REDEPLOY]. Meta repeats tagline.
- APS/ADRC routing; reading grade 9; autonomy wording; large-print option [FG].
- Sources list.

### The Loop
- Meta repeats tagline.
- Sextortion routing (Take It Down, CCRI); source the algorithm and mental-health claims; teen reading level [FG].
- Licence line. Must keep refusing gamification/tracking.

### The Fracture
- ~89k words of real-world claims need a sourcing pass.
- Decide political tone.
- Help line; contact email already visible.
- No living people in titles or summaries.

### The Fractal and Fractal²
- 26 sector pages have swapped definitions.
- 30 vs 26 sectors and 2,700 vs 2,340 examples disagree.
- Zero outside sources; "by design" contradiction; Mirror numbering; absolutes to soften.
- 7.8 MB; help line; "pattern, not cult" wording; check citations.
- `/fractal/entertainment` and `/fractal2/entertainment` both return 404 [LIVE].
- Fractal² v6 vs v5 decision and real-phone test.

### The Sacred Divide
- Live says 310 [REDEPLOY].
- Help line at the top; explain the "–" cells; every grade needs a source and an "as of" date; homepage privacy wording must match.

### The Sovereign Divine Feminine
- Help line, licence line, 4.5 MB, reading grade 10.
- Reword the mirror-scene confrontation; define who "woman" means here; add a line for secular readers.
- Define SOVEREIGN terms on its pages.

### Playground Protectors (children's book)
- Leave button and help line.
- 56k words / 4.3 MB.
- "Shaela" — confirm no real child is identifiable.
- No scene where a child confronts an adult; check body-safety terms.
- Sources list.

### The Festie Bible
- Live says 310 [REDEPLOY].
- Guides are inside page code; give each a plain page or PDF.
- 2.8 MB; sources.

### The Festie Codex
- 14 MB — make a light/offline version.
- Decorative gate text read badly by screen readers; help line on the gate.
- Music starts only on first tap.
- Licence/contact; harm-reduction check; cite researchers accurately.

### The Pattern Decoder
- One live place says 310 [REDEPLOY]. 3.9 MB — lazy-load.
- Open items: real-device frame rate, daylight theme, print stylesheet, screen-reader pass, clinical read of safety scripts, human read of auto-bolding and the 58 quote entries, your decision on private reading / quick-exit, Astra font lacks + and %, stale DESIGN.md, add `scripts/verify-decoder.mjs`.
- "Does not track" wording vs the beacon. Sources.

### The Root
- Live says 349/25 [REDEPLOY].
- Disclaimer plus 988 line; 2.9 MB; no-confront check; personal drafts storage.
- No SEO tags yet.

### The Listening Room
- Live says 349/25 [REDEPLOY].
- Content notes on abuse/self-harm songs; privacy wording vs counter.
- Second origin (`noblemusic.netlify.app`) to check.
- No SEO tags yet.

### Portals
- Live says 349/25 [REDEPLOY].
- No meta description.
- CPSIA adults-only line; check material claims; advise locking the NFC chip.

### NFC guide (`/nfc`)
- Live says 349/25 [REDEPLOY].
- Dual-use tracking note; teach tag locking and your own redirect in the beginner recipes; licence line.

### Seals
- Live says 349/25 [REDEPLOY].

### Homepage (hub)
- Live and repo differ: v19 homepage is undeployed. Deploys only when you say "deploy the homepage".
- Privacy wording vs beacon; `llms.txt` repeated-tagline lines.
- `scripts/verify-hub.mjs` still encodes the old layout.

## Your decisions waiting (from the handoff)
Facebook/Instagram links; feedback box; `/about` page and "Who made this"; AI-use disclosure; "composite story" tag; share cards for 13 books; cross-links plan.

## House-keeping
- Reconcile live vs repo before any deploy.
- Wookbook `sites.json` layout is outdated.
- Unverified claims about a Netlify suspension and a failing GitHub Action — never confirmed.
- Optional: rhymes for the other 13 books once you've read The Weighing's.
