# Book Flow v4: the expansion architecture (8 Dec 2026)

**Replaces `docs/BOOK-FLOW-V3.md`** for any book expansion or remake. It combines what both rebuilds proved:
The Long After v6 (one session, audit → live, 23 Nov) and The Weighing v5 → v5.6 (21.7k → 109k words, new design,
178 guards, 1–7 Dec), plus their failure logs and handoffs. Every rule below exists because one of them cost time.
Next books on this flow: **The Silence, At Will, The Slow Take, The Loop** (order and reasons: section 7).


**Design phase gate (added 2026-12-14, from At Will):** run all 19 passes in `docs/design/SKILL-PASSES.md` and pass `python3 scripts/design-ledger-check.py`; read and extend `docs/design/FIX-LOG.md`.

---

## 1. What the two rebuilds proved

| | The Long After v6 | The Weighing v5.6 |
|---|---|---|
| Size | ~107k words, 96 pages | 21.7k → ~109k words, 59 chapters + 9 start/tool pages |
| Writing | 16 agents, one per file, + 1 steelman | one agent per file, 3 steelman rounds, 2 tone passes (~430 + ~700 edits) |
| Design | 3 comps by CSS injection; owner picked by picture; 1 critic | 5 jury rounds → "Gauge Plate" skin; 183 guards |
| Results | paragraphs >90 words 2→0; place-less legal claims 54→2; handoffs 8→92/96; Decoder name drift 16→0; FAQ 0→38 | 0 paragraphs >90, 0 chapters over grade, 67/68 handoffs, 38 FAQ, 48 A–Z terms, 78 sources with "Cited in" |
| What worked | small steps, one agent per file, script-checked, commit per file | same, plus owner taste file, safety cross-check, sources audit |
| What hurt | usage caps (2 pauses), gate false positives | big one-shot agents (2 wasted), approximating the comp, full guard runs only in batches, guards measuring before animation ended (live bug), records written before the true end |

**Conclusion:** the content process is proven and repeatable. The design process works when it is built in small,
guarded steps and checked feature by feature against the picked comp. The weak point is tooling that is still partly
book-specific (`build_scale_v2.py` is 115 KB of Weighing-only code). v4 fixes that first.

---

## 2. The architecture: five layers, one folder each

```
content/<slug>-v2/        1 SOURCE   the words: plan.json, book.json, NN-<part>.md, old_routes.json,
                                     INBOUND-ANCHORS.txt, briefs, audits (the only place text is edited)
scripts/book/             2 ENGINE   shared: shell.py (blocks, rail, Leave, discreet, progress, print, routes),
                                     measure + gate tools, jsbook-to-v2.py, build_book.py (to build, §3 step 0)
design/<slug>-v1/         3 SKIN     the book's own look: CSS, cover, signature moves, comps, guards (check-*.mjs)
library/<slug>/           4 OUTPUT   built pages only; never hand-edited; committed at release
records                   5 RECORDS  content/design/OWNER-TASTE.md (answers), library/<slug>/DESIGN-STATE.md,
                                     docs/OPEN-ITEMS.md (work), sites.json (versions, deploys), MEMORY.md (log)
```

Rules that make the layers work:
- **Text lives only in layer 1.** Design never changes words (`scripts/book/text-diff.py snap|check` proves it).
- **The engine is shared, the skin is not.** "Never apply a design pattern uniformly across all books": each book
  gets its own skin, voice and house rules; only mechanics (blocks, safety exits, routing, a11y) are shared.
- **One command runs every check:** `scripts/book/pipeline.sh --book <slug>` (generalised from
  `scripts/scale-pipeline.sh` and `scripts/longafter-pipeline.sh`; §3 step 0).
- **`book.json` carries everything book-specific the tools need:** slug, title, voice, countries, chapter classes,
  concept homes, gate thresholds, reference pages, hard gates (keys as in `content/scale-v2/book.json`).

### The source format (proven on both books)
- `plan.json`: parts → chapters, each with slug, title, `keyword`, `keywords2`, `decoder` links, `heavy` flag.
- `NN-<part>.md`: `=== slug` / header / `---` / body. `:::` blocks: `pull`, `try`, `warn`, `sort` (tap-to-reveal
  recall), `compare`, `aside`, `handle` (memory line; forbidden by voice-check where the book's voice says so).
- `old_routes.json`: every old address forwards (`#/c/N` → page). `INBOUND-ANCHORS.txt`: headings other sites link to
  stay word for word.

---

## 3. The flow (phases), with the gate that ends each one

**Step 0 — Tooling, once, before the first remake (proves the engine; no book text changes)**
1. `scripts/book/build_book.py`: a generic builder driven by `book.json` + `design/<slug>-v1/`, using `shell.py`.
   Proof: it rebuilds The Long After byte for byte (md5 of every page). The Weighing stays on its own builder (its
   skin is too custom to move safely now).
2. `scripts/book/pipeline.sh --book <slug>`: source checks → reports → build → manifest → beacon (`visit-counter.py
   library/<slug>`, not only `--all`) → SEO (`verify_seo.py`, on-page) → decoder-relink → seal menu → screenshots
   (375 + 1440, light + dark, reduced motion, after animations end) → axe on every page → perf.js → credit-scan gate.
3. `design/_shared/guards/`: the reusable guards from `design/scale-v8/book/check-v8.mjs` and
   `design/longafter-v6/check-v6.mjs` (overflow, stuck opacity, contrast, tap size, focus, forced colours, Leave,
   rail, quiet-page size rule), each book adding its own.
Gate: Long After rebuilds identically; pipeline passes on The Long After.

**Phase 0 — Intake (one message to the owner, ≤4 questions, by picture where possible; answers → OWNER-TASTE.md)**
Depth goal ("full coverage, not a word count" was the Weighing answer), voice for this book, example-story label,
house rules (gamification stance from BOOKS.md), deploy scope. Search demand: Ubersuggest + Search Console seeds.
Gate: answers recorded.

**Phase 1 — Source:** `python3 scripts/book/jsbook-to-v2.py <slug>` moves the one-page book word for word into
`content/<slug>-v2/`; write `book.json`; add to `site_manifest.json`; list inbound anchors.
Gate: the migrated book builds and its text-diff equals the live text.

**Phase 2 — Measure (no text changes):** readability, meso, taxonomy, worklist (`--book <slug>`), credit-scan.
Report the numbers to the owner. Gate: owner sees the baseline.

**Phase 2.5 — Coverage and outline:** `COVERAGE-MAP.md` (every question a reader searches, mapped to a chapter),
`EXPANSION-OUTLINE.md` (parts, new chapters, each chapter's questions, shape, honest check, cross-book bridges, Decoder
links), steelman round 1 of the outline with a book-specific reader panel. Gate: owner approves the outline.

**Phase 3 — Writing:** brief = copy `content/longafter-v2/V6-WRITING-BRIEF.md` (or Weighing V5.1), change only voice
and hard rules. **Pilot one file**, read it yourself, tune the brief. Then **one agent per file, in reading order,
one at a time**; after each: `bash scripts/book/accept-pass.sh <file> <part> "<summary>"` (verifies, commits, pushes).
Every chapter gets: a unique shape, a recall moment (`::: sort`, shuffled), worked cases with the owner's label,
reader-language headings, a closing `::: try`, a handoff link, Sources. Writers' proposed keywords go into plan.json at once.
Gate: rewrite-check 0 problems per file.

**Phase 3.5 — Audits (each a script or one agent, findings fixed, then re-run):**
steelman + fact check over the diff; **safety cross-check** (danger lists and floor rules identical across chapters
and the field card; Weighing found a missing condition); tone and AI-slop pass (`no-ai-slop`, `copy-editing`;
Weighing needed ~1,100 edits over two passes); **repetition** (gags and refrains across chapters: 9 copies of one joke
in Long After, a safety refrain in 47/59 Weighing chapters); one term = one meaning ("dial" meant two things);
spelling consistency; jurisdiction (no place-less legal claims); **credits** (`credit-scan.py`: Tier A terms credited
at first use, "Terms and who coined them" list); **sources** (every researcher named has a Sources entry with
"Cited in" links). Gate: all clean → **content freeze** (owner sees two rendered chapters and says freeze).

**Phase 4 — Design (`design-director`, binding):**
R1 gate run on cover, chapter, tool page, crisis page; one concept sentence + budget (one lead style, one signature
move, two fonts, one accent, ≤3 effects per screen); **three comps by CSS injection** (`design/longafter-v6/make-comps.py`
pattern); owner picks by picture. Then build the pick **in small steps**, each step: the one relevant guard, phone +
1440, light + dark, text-diff. **Write the comp's feature list first and diff the book against it before saying done**
(Weighing's worst pattern was approximating the comp). Any guard on an animated page measures after motion ends.
Never relax a guard to fit a change without saying so; safety guards need the owner. One critic
(`impeccable-finish-reviewer`), take only reader-helping findings. Gate: full guard suite + pipeline pass.

**Phase 5 — Release:** the professional-review checklist (§4) all ticked → skill `deploy-site` on the owner's words
"deploy <book>" → `record-deploy.py` → IndexNow. Write MEMORY/BOOKS/handoff entries **only now**, at the true end.

**Phase 6 — Retrospective:** a short failure log (what went wrong, why, cost) appended to `03-LESSONS-LEARNED.md`
and any new rule turned into a gate.

---

## 4. Definition of done: "ready for professional review" (every book, before any deploy)
- [ ] Counts and names match `site_manifest.json` (335 tactics, 34 traditions, book titles).
- [ ] Every coined term credited where readers meet it; "Terms and who coined them" in About; credit-scan clean.
- [ ] Sources page: every named researcher and claim has an entry, "Cited in" links back.
- [ ] Safety: crisis page, Leave (button + Escape twice), danger lists consistent, helplines per country tap-to-call,
      no humour next to safety content, the book's own hard gate passes.
- [ ] Legal: no place-less legal claims; "not legal/medical advice" where needed; professionals link.
- [ ] Meta description unique per page (not the tagline); titles; FAQ schema valid; llms.txt; sitemap; inbound anchors kept.
- [ ] Privacy facts line, licence, contact, corrections policy (Step 4 build fixes).
- [ ] Readability gates (0 paragraphs > 90 words, 0 chapters over grade); voice-check clean.
- [ ] a11y: axe 0 on every page, 44 px targets, keyboard, reduced-motion designed; contrast AA both themes.
- [ ] Weight budget (perf.js); no third-party requests except the Cloudflare beacon; beacon on every page.
- [ ] Version, changelog in sites.json, on-page Updates note — same commit.

---

## 5. Lessons → the gate that now enforces them
| Lesson (source) | Enforced by |
|---|---|
| Big one-shot agents fail (Weighing #2–3) | Phase 3: one agent per file, pilot first; CLAUDE.md dispatch rules |
| Approximating the approved design (Weighing #15–18) | Phase 4: comp feature list + diff before "done" |
| Full guard runs only in batches (Weighing #14) | Phase 4: one relevant guard after each step |
| One width/theme checked (Weighing #8, #13) | pipeline screenshots 375 + 1440, light + dark |
| Animation measured too early → live overflow (Weighing #23) | shared guard waits for motion end |
| First-match string edits hit wrong place, syntax slips (Weighing A, B) | grep target first; parse after edit; builder not hand edits |
| Records written before the true end (Weighing #21) | Phase 5: records only at release; `session-wrap` |
| Safety gap found only in review (Weighing) | Phase 3.5 safety cross-check |
| Repeated joke ×9 (Long After), refrain ×47 (Weighing) | Phase 3.5 repetition audit |
| Uncredited "perspecticide" (owner, Dec) | credit-scan gate in pipeline |
| Deploy spread past what was asked (23 Nov) | `deploy-site` skill, "deploy X means only X" |
| Built from a stale branch, live work lost (Decoder 6 Dec) | autosync + live-lineage in `deploy-site` |
| Beacon missing on a redirect page (Weighing) | pipeline runs `visit-counter.py library/<slug>` |
| Trailing-slash links break proxy routing | absolute paths; link check in pipeline |

---

## 6. Per-book plan for the four remakes (fill Phase 0 answers into OWNER-TASTE.md)
| Book | Now | Subject / reader | Voice and house rules to keep | Book-specific hard gate | Ready-made assets |
|---|---|---|---|---|---|
| **The Silence** | v4, ~11k words, 46 chapters | men in coercive relationships | plain, short, never "brave"; design: subtraction, Source Serif 4, blue-grey | `qa.js` AUDIT 6: no comparative grievance; "alongside the book for women, not instead of it" | full outline (5 parts, ~70 pages) in `docs/handoff-2026-11-23/05-NEXT-BOOK-PLAN.md`; seed keywords listed |
| **At Will** | v4 | the coercive workplace | owner to set | employment law by country (no place-less claims) | widest audience, strong search demand |
| **The Slow Take** | v4 | elder financial exploitation, for the adult child | owner to set | money/legal/jurisdiction heavy; capacity and consent wording | families searching for an older parent |
| **The Loop** | v4 | "the machine that learns you" (tech/algorithmic manipulation) | **refuses gamification, streaks, tracking** (BOOKS.md) | no engagement mechanics in the design | fast-moving topic: write last so facts are current |
The fifth short book, **The Repair** ("for the person on the other side of it"), is not remade now: it gets a normal
release round (§4) in the main order. (If the fourth remake you meant is The Repair rather than The Silence, swap the two.)

## 7. Recommended order of the remakes, and why
1. **The Silence** — outline and seed keywords already written; the owner's own ground; The Long After already links
   into it; safety rails exist. Use it to build and prove Step 0 tooling.
2. **At Will** — widest audience and strongest demand; least overlap with the finished books, so it adds the most reach.
3. **The Slow Take** — reuses the legal-place and money tooling sharpened on At Will.
4. **The Loop** — last: fast-moving facts, and its anti-gamification design argument benefits from a mature engine.
Planning figure from the two rebuilds: one book ≈ 15–20 writing agents + 1–3 steelman + design build ≈ 2–4 working
sessions, with usage-cap pauses. Do one remake at a time; never two books in flight.
