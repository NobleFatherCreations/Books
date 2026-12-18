# BOOKS — per-book content summary + reference-site adaptation plan

**This is the file to point another AI at for "what's built into each
book."** It's the one place that summarizes actual confirmed content,
theme, and design stance per book — not just URLs (that's `sites.json`) or
raw chapter data (that's `chapters.json`). Read `MEMORY.md` first for
overall project status, then this file for book-specific work.

Confidence is labeled per book: **confirmed** = verified against the book's
own live/source HTML directly in this session. **from review doc** =
taken from the user-supplied `source/REVIEW-SUMMARY.md`, not independently
re-verified against content. **inferred** = guessed from tagline/title
only — do not treat as fact, check before acting.

---

## The 3 references, and what they actually mean per pass

- **Stripe Press** → typography weight + "this is a real object" feel: a
  title/cover page, dramatic type scale, considered physical presentation.
- **Aeon** → long-form reading comfort: optimal measure (~60–70 char),
  line-height, and (where appropriate) a position/progress indicator.
- **Wait But Why** → wayfinding across many chapters: a real contents page,
  "chapter N of M," a resources hub.

None of these are default-on. Each book gets checked against its own
stance before any of the three gets applied — see Loop below for why that
matters.

---

## loop — The Loop **[confirmed, deeply]**

*"The machine that learns you."* 47 chapters, 8 movements. Content: algorithmic
manipulation, engagement-mechanic design, ad auctions, dark patterns.

**Design status:** look rejected by the owner (18 Dec 2026); redesign pending through the `redesign` skill. What is live: Self-hosted Fraunces + Public Sans,
20 proper `@font-face` rules, own scroll fade-ins (`.fx-reveal`), own
sticky nav bar, own THE HOUSE tab (was the source of the original leak,
fix ready in `library/loop/index.html`).

**v5 design (12 Dec 2026, built to library/_undeployed/loop-v5, not deployed): "Under glass".** v4 palette, Fraunces and Public Sans; step-through demos of the machine, a stop mark the reader places, decoders as specimens; no progress bar, no position counter, no scroll reveal, nothing stored. Record: content/loop-v2/DESIGN-PASS.md, decision log LO18.

**Explicit stance (its own text):** *"this book has no streaks, no
progress bar, no completion percentage, no badge... no stored reading
position."* This is the book's argument, not an oversight.

**Reference adaptation:**
- Stripe Press (cover/type) — ✅ fine to consider, doesn't touch the
  engagement-mechanic taboo. Type scale already strong.
- Aeon (reading comfort minus progress bar) — ✅ measure/line-height fine.
  ❌ **do not add a progress bar, chapter-position counter, or completion
  indicator of any kind.**
- Wait But Why (contents page) — ✅ fine, a table of contents is
  navigation, not a progress mechanic — but keep it a plain list, not a
  gamified "X of 47 read" tracker.

## scale — The Weighing **[confirmed: chapter data, design status, and stance]**

*"How to be right about people."* 38 chapters, 6 movements — calibration,
judgment, evidence-weighing. Real chapter data extracted, same MOVEMENTS/CH
format as Loop (same author, same hand-built engine).

**Design status:** fonts self-hosted (fixed this session). Stance
**confirmed** by a dedicated content-review pass (2026-08-02, see
`.audit-view/scale-content-review.md`): the book states its own house
rules verbatim — *"House rules: no streaks, no progress %, no nags, no
tracking"* (code comment) plus matching hero/footer badges ("No account ·
No tracking · Nothing stored · Works offline · Free forever"). Same
no-gamification stance as Loop, confirmed rather than inferred. It does
show a plain "N of 38" position locator in the chapter crumb — that's a
location marker, not a progress bar, and should stay that way.

That same review also found: Loop cites Scale ~8 times by name and by
direct anchor link (chs. 16, 17, 33, 35 especially — ch. 44 even frames
itself as "The Weighing, applied to this book's own material"), but Scale
never once names or links back to Loop anywhere in its 38 chapters, despite
naming other siblings (Fractal, the Codex) inline elsewhere. Chapter 19's
closing line is an unlinked tease that clearly means Loop ("that is a
different book, and it is coming") — the natural place for a reciprocal
link. Also: Scale's Appendix A field card only draws from 13 of 38
chapters — Movements II and V are completely absent, and chapter 34 (which
the text itself calls "the only mechanism that keeps improving after you
finish the book") is missing from the one artifact meant to be kept.

**Reference adaptation:** stance is now confirmed clean — all 3 references
apply without conflict (calibration/judgment content doesn't call for an anti-progress
stance the way Loop's does, but confirm, don't assume).

## faith — The Sacred Divide **[confirmed]**

**Name: always "The Sacred Divide"** (user instruction, 2026-09-27). Never
"The Coercive Control Codex" / "Coercive Control Index" in memory, docs, or
new content. Lowercase "codex" inside the book's own prose and volume names
(Children's Codex, Counter-Codex) is left as written.

**What's live (verified by bytes 2026-09-27):** thenobledivide = /faith, the
faith-index lineage, v3. **27 traditions × 18 acts** (486 pages), 30
mechanisms (810 graded cells), five districts (Lens · Traditions · 8
Volumes · 12 Instruments · Your Track with 6 tracks). Islam is three
entries: Islam (umbrella), Sunni Islam, Shia Islam — no Sufi, Ahmadi or
Bohra section (recommended additions, see
`docs/SACRED-DIVIDE-AUDIT-2026-09-27.md`). The book's own text promises *"no
analytics, no tracking, no storage, no external requests"* — the live file
nonetheless carries a Cloudflare beacon (the v4 candidate keeps the visit counter
and rewrites that copy to say so plainly).

**Pending:** the deploy candidate is
`library/_undeployed/sacred-divide-v4-factchecked.html`, built in two stages, neither deployed:
`scripts/sacred-divide-v4.py` (live file → `sacred-divide-v4-candidate.html`: rename, counts, Islam
pass) then `scripts/sacred-divide-factcheck.py` (→ `-factchecked.html`: 182 edits from fact-check
pass 1, sources in `content/sacred-divide/sources/`). Still v4 — v4 has never shipped.
`library/faith/index.html` is the OLD non-live lineage until the user
approves the swap. A separate full redesign
(`library/_undeployed/sacred-divide-faith-redesign.html`, parchment + dark,
three-register tactic entries) is still undeployed, user's call.

**Design stance, updated by the owner (2026-09-28):** the no-outside-dependencies rule is not
crucial for this project, and "polished, small-detail luxury" is wanted — *with the information kept
the focal point*. Read that as: refined material details that serve the evidence (dossier layout for
the glance, the scorecard as stamped seals, docket-style cases, contact cards with tap-to-call, source
pop-ups, outlined section numerals, hairline gilt rules with a diamond ornament, faint paper grain,
pull-questions), not decoration for its own sake. Still no progress bar, no tracking, no storage.
The owner accepted the advice to keep building on the static generator rather than a React/Vite app,
and to skip the filesystem/puppeteer MCP servers (redundant with native file access and Playwright).

**Reference adaptation:**
- Stripe Press — ⚠️ a cover/title moment is fine in spirit, but keep it
  restrained — this book's whole design language (per Sacred Divide's own
  notes) is about *evidentiary* weight, not luxury-object feel. Gilt rules
  and stamps, not glow effects.
- Aeon — ✅ reading comfort/measure, yes. ❌ no progress bar (same logic as
  Loop, arguably stronger — this book is explicitly anti-tracking).
- Wait But Why — ✅ but the "resources hub" idea fits especially well here
  given the gambling/crisis-support callout pattern already established —
  a calm, findable resources section matters more than usual.

**PDF edition (2026-09-27):** every religion has all 27 sections filled and sourced (918/918); a printable PDF per religion builds from `content/sacred-divide/religions/<id>.md` (`scripts/sacred-divide-pdf.py --all`), with a manifest for the site's Download button. Not yet deployed.

**Expanded edition + redesign (2026-09-28, undeployed):** every religion page now carries reader narration: a "Before you read" note and a "Why this matters to you" caption on each of the 27 sections, and the 6 hard questions expanded (why it's asked, an example already on the page). Source: `content/sacred-divide/narration/<id>.md` + `scripts/sacred_divide_narration.py`. Same text in the expanded PDFs (`scripts/sacred-divide-pdf-expanded.py`) and in the one-page-scroll redesign (`scripts/sacred-divide-site.py` → `library/_undeployed/sacred-divide-redesign/`: family home, one scroll page per tradition, section jump menu, family arrows that keep your section, PDF downloads at top). The redesign honours this book's stance: no progress bar, no storage, no external requests.

## children — Playground Protectors **[from review doc]**

Kids' book on manipulation/tricky people, written for two audiences at
once (kids + accompanying adults, with an "adult fog" mechanic that hides
adult-register passages from children specifically). Per the review doc:
already has power-up bursts, confetti tied to its own "lighting a mission"
mechanic, per-world weather, comic-panel staggered entrances.

**This is the opposite case from Loop: gamification is *correct* here.**
It's a children's book — motion, reward, and delight are appropriate to
the audience, not a manipulation pattern to avoid.

**Reference adaptation:**
- Stripe Press — ❌ mostly doesn't fit; "premium object" restraint reads
  as cold for a kids' book. Skip.
- Aeon — ❌ optimal adult-prose measure doesn't apply; this isn't long-form
  reading for adults.
- Wait But Why — ✅ partially — the "worlds/missions" structure could use
  a clear map, but keep it playful, not the calm-editorial WBW style.
- **This book mostly doesn't want any of the 3 references as-is.** Treat
  it as its own design language; the review doc's existing work already
  fits it better than importing outside patterns would.

## wook — The Festie Codex **[from review doc + this repo's own file]**

Festival & field harm reduction. Per review doc: "zine-style hard-shadow
buttons." The single source is `library/wook/index.html` — no other copy
tracked in this repo; the old "unresolved discrepancy" note above is
stale, resolved by v4 onward (see `MEMORY.md`'s 2026-09 entries).

**Content status (2026-09-16): v12, live, 33 chapters.** Expanded from 26 chapters to 33 on 2026-09-16 (see `MEMORY.md` and
`content/wook-audits/wook-expansion-plan.md`); before that, a full
thirteen-pass chapter-by-chapter and appendix-by-appendix review was
completed — see `content/wook-audits/wook-full-review-plan.md` and
`wook-full-review-ledger.md` for the process and findings, `MEMORY.md`'s
2026-09-15 entry for the summary. Two mechanical checkers
(`scripts/wook-proofread.py`, `scripts/wook-continuity-check.py`) both
return 0 findings against the live book.

**Reference adaptation (tentative, pending the diff above):**
- Stripe Press — ⚠️ likely wrong fit — "zine" aesthetic is intentionally
  raw/DIY, not premium-polished. Don't smooth this one over by default.
- Aeon — probably fine for any long-form sections, unconfirmed.
- Wait But Why — likely useful if content is chapter-like; unconfirmed
  structure.

## fractal — The Fractal **[from review doc]**

"The architecture, 29 sectors wide." Per review doc: already has "cover
entrances and pull-quote marks" — i.e., a Stripe-Press-like cover moment is
already partially built.

**Reference adaptation:** Stripe Press — ✅ already partially applied,
extend rather than redo. Aeon/WBW — unconfirmed, no chapter data extracted
yet (checked directly: no MOVEMENTS/CH pattern found).

## fracture — The Fracture (was "All Fracture", then "The Fracture Everywhere"; shortened to "The Fracture" 2026-08-12) **[from review doc]**

"The wealth transfer · 195 citations." Title in review doc: "All Fracture
— The Reading Edition" (old title). Per review doc: has a "Fraunces drop cap"
already — a Stripe-Press-style typographic flourish already exists.

**Reference adaptation:** Stripe Press — ✅ partially done (drop cap).
Aeon — likely a strong fit given "Reading Edition" framing suggests it's
meant for sustained reading already. Wait But Why — the "sibling of Loop"
relationship (per Loop's own chapter 19 blurb) suggests cross-linking
between the two would help both books' navigation. **No chapter data
extracted yet — different authoring format than Loop/Scale, confirmed by
direct check.**

## feminine — The Sovereign Divine Feminine **[from review doc]**

42 chapters, recovery for women. Per review doc: "brass chapter rules"
already exist — another partial Stripe Press treatment in place.

**Reference adaptation:** Stripe Press — ✅ partially done, extend. Aeon —
likely fits (42 chapters implies sustained long-form reading). Wait But
Why — a real contents page would help at 42 chapters; no chapter data
extracted yet.

## shadowroot — The Root **[from review doc, deeply described]**

18-step guided shadow-work practice, not a conventional chapter book —
described in the review doc as having a "plumb line" depth visualization,
breathing exercise synced to a 12-second count, body-map interaction.

**This is a guided tool/practice, not a reading book.** Forcing Wait But
Why's "contents page" framing onto an 18-step sequential practice would
work against its design (you're meant to move through it in order, once,
not browse it like a table of contents).

**Reference adaptation:** Stripe Press — maybe for an opening/closing
moment only. Aeon — the reading-comfort typography still applies to its
prose passages. Wait But Why — ❌ skip; a step sequence isn't a chapter
index.

## playbook — The Pattern Decoder **[confirmed: source now in repo, 2026-10-18]**

**2026-12-06: v22 adds a person's name to every credit and "Name given by the Pattern Decoder" on the 162 own-name tactics. v21 LIVE (deploy 6b14b5a8edc2df98d04fa5db): every one of the 367 tactics and patterns shows "Source" and its credit under the name, plus a /playbook/sources page.** Register `content/decoder-v20/attributions.tsv`; the build refuses an entry with no credit. Rule for every book: a coined term or named framework is credited where it appears.

**Current live (2026-10-27): v16 = v15 "Wayfinding", made findable.** Owner dropped the privacy shield for SEO and AI discovery: no `noindex`, descriptive titles, named addresses, plus a plain page per tactic at `/playbook/<slug>`, per line, an index and sitemaps. Publish dir `instruments/playbook/site/`. See `docs/DECODER-SEO.md`.

**Redesign built, not deployed (2026-10-24): v15 "Wayfinding"** in `instruments/playbook/_undeployed/v15/` (metro-signage world: ten lettered lines, stations, "change here for", answer-first entries with four steps, private by default, green Leave; Overpass + Atkinson Hyperlegible Next; nothing moves unprompted). Design record `instruments/playbook/DESIGN.md`, plan `docs/DECODER-V15-ARCHITECTURE.html`, tests `scripts/decoder-verify.js`. Needs the author's go-ahead to deploy.
**LIVE since 2026-10-27: v15 "Wayfinding"** (deploy `6ae07f8d1d3cc016c185f5cc`, site noblepatterns, https://noblefathercreations.com/playbook). A metro-signage world: ten lettered, coloured lines; 310 stations; "change here for" interchanges; 109 routes; answer-first entries with four short steps; private by default (one scrambled `ui-state` entry only when saving is on); a green Leave button on every page; rest-a-line; station codes (G 01) with search by code; printable one-page station card; keys 1-4. Overpass for signs, Atkinson Hyperlegible Next for reading. Vivid line colours (solid tiles on Home, ten-colour stripe, glows) with a Quiet colours setting; ten phone upgrades (back to top, step bar, Paste, Text size, opt-in buzz, swipe tip, read-aloud with on-device voices only, touch-feel CSS). Every entry re-read for plain wording (mean reading grade 8.7 to 7.8). Built by `design/build-decoder-v15.py` (Books repo) behind a byte-for-byte gate; source of the page is `instruments/playbook/index.html` in Books and `content/prose/_raw/playbook-v15.html` in Wookbook (identical to live). Design record `instruments/playbook/DESIGN.md`; plan `docs/DECODER-V15-ARCHITECTURE.html`; tests `scripts/decoder-verify.js` (109 checks); accuracy flags `docs/DECODER-CONTENT-FLAGS.md`.

**Previous (v14, live 2026-10-24 to 2026-10-27, replaced by v15):** 310 entries (349 source tactics, 39 merged as aliases), each in five parts (In short, Understand it, Is this it?, What you can do, Go deeper) built from 24 written fields. Built by `design/build-decoder-v10.py`; deployed file is `content/prose/_raw/playbook-v10.html` in Wookbook and `instruments/playbook/index.html` in Books (identical). Theme: an observatory at night. 310 stars in 10 constellations on a canvas sky, now set as a "grimoire" editorial: sharp hairline glass, film grain, Astra (the guide's own typeface) thin capitals, Cormorant italic for quotes and labels, Inter body at 1.85. Design stance: for a reader who is hurting and unsure. Plain words, a safety-first entry for the 105 safety-sensitive tactics, no gamification, Calm mode, private reading that stores nothing, and an optional reading pause. Older notes below describe v7 to v10 and are history.

Source: `instruments/playbook/index.html` (v8, single 4.5 MB HTML). Data:
`content/playbook-data.json` (349 tactics, 349 × 38-field codex entries, 109
sequences), rebuilt by `design/extract-playbook-data.py`. noblepatterns.netlify.app
and noblefathercreations.com/playbook serve the same file.

A hash-routed lookup app, not a book: Start (paste/search), Core (36), Index
(A-Z), Map (constellation canvas), Patterns (109 chains), Narrow it down
(guided, 6 contexts x 35 feelings), Trail (saved, localStorage). v2-v7 were
built on the Wookbook repo's `claude/book-content-adaptation-o0a9u8` branch
(paste-a-phrase fix, Narrow, celestial redesign, motion), now merged there to
`main` and mirrored here. An earlier note in this file calling it "live-only,
no source" was wrong.

**Content state (measured):** 81 mature / 24 developing / 143 needs_review /
101 reference_stub. Much of the codex is shared boilerplate (4 distinct values
of `this_may_be_it_when` across 349), which is why clips source beat 4 from
`what_it_is_not`. `content/playbook-drafts.json` holds 85 hooks + 266 codex
entries, all `approved: true` after the clinical review
(`docs/DECODER-PSYCH-REVIEW.md`), kept as an overlay and NOT written into the
page -- that is the author's call, as are the 51 `manipulation_playbook_risk`
holds and one truncated definition (Sacred Science).

**Short-form:** `content/decoder-clips.json` (349 five-beat clips, 112
shoot-ready, 85 need a hook) and `content/recipe-clips.json` (109 sequences,
79 shoot-ready). **Open design items:** paste box only matches the 81
Detected tactics; 24 categories include near-duplicates; four names in use.

## music — The Listening Room **[confirmed: rebuilt from the audio itself, 2026-08-12]**

"Sorted by what each song is for." Not a book — a media page, and the only
project whose payload is not a single HTML file (176 mp3s alongside it). The
3 book-shaped references mostly don't apply; the press.stripe.com "title/cover
moment" does, and drove the record-sleeve treatment.

**Content (measured, not inferred):** 176 tracks, 14h 50m, recovered from the
user's Drive folder `14TecSqJSZOlYlT7bHPsKqBdHsGdUC0ea` ("MP3 music") plus its
`dad` and `New` subfolders. 183 files seen; 7 pairs turned out to be the same
Suno generation saved under two names (identified by the `id=` in the ID3
comment) and were collapsed to one track each, the discarded name kept in
`alsoKnownAs`. **Durations come from `ffprobe`, never estimated.** Titles are
derived from filenames — 173 of 176 files have no ID3 title, only a
"made with suno" comment carrying a real creation date and generation id.

**Six shelves, by purpose not genre** (the one editorial layer — assigned from
title keywords, since these files carry no genre metadata):
The Reckoning (39) · The Descent (23) · The Frequency (38) ·
The Dragon Cycle (10) · The Festival Floor (52) · The Tender Room (14).
A seventh catch-all shelf, The Wider Catalogue, exists in the data model but is
currently empty and does not render.

**Design stance:** dark, brass single accent, Fraunces + Karla only (timecodes
use `tabular-nums` rather than a third face). Per-track sleeve art is generated
from the shelf's hue, so colour actually encodes which shelf a track is on. This
book WANTS a player and real motion — it is the opposite case to Loop and faith,
which refuse interactive flourish. Autoplay is forbidden here (a past autoplay
hijack was a real bug on the hub).

**Architecture note — the exception to "one self-contained file":** the audio
cannot be inlined, so it is the only external request any project makes. Every
audio URL is therefore ABSOLUTE (`https://noblemusic.netlify.app/audio/…`),
because the page is served both at its own domain and at
`noblefathercreations.com/music` through a proxy rewrite.

**Generated, not hand-maintained:** `python3 scripts/build-music.py` reads
`deploy/music/MANIFEST.json` and writes `deploy/music/index.html` and
a single copy at `instruments/music/index.html`. Do not hand-edit
either output.

---

## Priority order for finishing this plan

1. Diff wook's two candidate files (blocking any wook design work).
2. ~~Check scale for its own stance statements~~ — done, confirmed clean
   (2026-08-02).
3. Extract chapter data for fracture/feminine (both already have partial
   Stripe Press treatment per the review doc — worth finishing what's
   started before adding new patterns).
4. Investigate playbook/root/music structure directly rather than relying
   on tagline inference.

---

# The 2026-08 intake — five new books

All five arrived complete and self-audited (each ships its own
`BOOK-MAP.md`, `AUDIT.md` and `qa.js`), from one shared scaffold. They live
in `library/<slug>/` (the site's own "Library" section — see `CLAUDE.md`'s
repo-layout rule) rather than in a flat `source/projects/`, because each is a
directory with its spec and its test alongside the page.

**None of them is deployed.** They are in the repo, they pass their own
`qa.js` and a Playwright check, and they have no HOUSE tab yet — that has to
come from the generator, not another hand-paste, per the rule this repo
already has and the 2026-08-12 audit's root cause.

Read `library/PSYCHOLOGIST-AUDIT.md` for the content findings,
`library/PROOFREAD-NOTES.md` for what the prose pass changed and what it
deliberately left, `library/DESIGN.md` for the design reasoning, and
`library/BOOK-TEMPLATE-NOTES.md` for what book six must carry from the start.

## longafter — The Long After **[confirmed, worked on directly; v6 live 2026-11-23]**

*"What happens once you've left."* **v6:** 97 pages (3 start pages, 83 chapters in 11 parts, an 11-page Toolbox), about 105k words. It's built from `content/longafter-v2/*.md` by `scripts/seo/build_longafter_v2.py`. Post-separation abuse: control changing channel instead of stopping, safety, contact, courts and systems, children, feelings, body and health, people around you, rebuilding, and "the ledger".

**Voice (owner, 2026-11-23):** "a best friend sending their bestie info that may help". Warm and straight-talking, with humour where it fits, never near safety content or inside honest checks. It's still never prescriptive about feelings or timelines. The binding brief is `content/longafter-v2/V6-WRITING-BRIEF.md`.

**Structure every chapter carries:**
- the short answer
- question headings
- one home definition per concept
- `:::` blocks: scene (made-up example), honest check, decoder (They say / What it's doing / A reply you could send), action (one physical step of 3 minutes or less), bridge (to At Will, The Silence, The Repair or The Slow Take), and sheet (print)
- a handoff line to what to read next
- Sources

Legal lines say where they apply.

**Design (v6):** Dusk to first light. Each part is a later hour, from dusk violet with coral to dawn with gold, shown in a sky band, the accent and horizon rules. Direction A "Notes on the table" (warm cards, chat bubbles with Copy, a lamp-lit honest check, the index-card step), plus C's hour-tinted cover tiles. Fonts are BookDisplay and BookSerif only.

**Shell (nothing stored):**
- Just the steps toggle
- progress bar and reading time
- on-this-page menu
- byline and author strip to /about
- share line
- discreet mode, off by default
- Leave, also on Escape pressed twice
- printable sheets
- desktop rail and phone dock
- real checkboxes

Record: `library/longafter/DESIGN-STATE.md`. Guards: `design/longafter-v6/check-v6.mjs`.

**Reference adaptation:** Stripe Press cover moment ✅. Aeon measure ✅. Wait But Why contents ✅. No anti-gamification stance; the progress bar is fine and stores nothing.

## silence — The Silence **[confirmed, worked on directly]**

*"For men in coercive relationships."* 46 chapters, 7 movements, ~11.4k
words. Recognition, what actually exists to help, and what to do. Sits
beside *Sovereign*, explicitly not instead of it.

**Stance — and this one is load-bearing:** its brief names the single
hardest sentence in the book, *this exists alongside the book for women,
not instead of it*, and the rule that any chapter quotable as an argument
for cutting women's services needs rewriting. That is now a test:
`qa.js` AUDIT 6 flags comparative-grievance constructions everywhere except
chapter 3, which is licensed to state the position once. **The book passes
it clean.**

**Design:** Source Serif 4. The only book of the five whose design argument
is subtraction — no italic hero, no cards, a plain ruled list, tighter
measure. Its brief asks for *less* literary, on purpose. Cool blue-grey.

**v5 design (12 Dec 2026, built to library/_undeployed/silence-v5, not deployed): "Low voice".** Quiet slate, Source Serif 4, no capitals, the whole-rest as its one mark; situation doors, private sheet printing; no fill-in fields and no share button, so nothing the reader does can be found later. Record: content/silence-v2/DESIGN-PASS.md, decision log SI16.

## atwill — At Will **[confirmed, worked on directly]**

*"The coercive workplace."* 47 chapters, 7 movements, ~9.5k words. Runs
*The Fractal*'s eight-stage architecture on a job, the way *The Loop* did
for platforms. Teaches the pattern universally and routes the specifics,
because employment law varies by country and often by region.

**Stance:** names when nobody is choosing the harm — when an incentive
structure produces it with no villain required — and does not let that
excuse anyone who is choosing. Read "on a lunch break or in a car in the
car park before a shift."

**Design:** Spectral. A working file: a rule under the masthead like a form
header, movement titles underscored in full ink, chapters as filed rows.
Orderly rather than cold. Navy/brass.

**v5 design (12 Dec 2026, built to library/_undeployed/atwill-v5, not deployed): "Your copy".** Office paper and navy-black ink, a memo head on every chapter ("Re:" line), carbon-blue sheets for what the reader takes away; Spectral and IBM Plex Mono. Copy on scripts, fill-in sheets that save nothing. Record: content/atwill-v2/DESIGN-PASS.md, decision log A15.

## repair — The Repair **[confirmed, worked on directly]**

*"For the person on the other side of it."* 48 chapters, 7 movements, ~27.7k
words — nearly three times the density of the others, and structurally the
strongest of the five before any work: 48 distinct chapter shapes, a `try`
in 58% of chapters.

**Stance:** relief is the enemy. Success is behaviour change measured over
months by the people affected, not insight and not remorse. The brief's
standing rule: *if a paragraph would make the reader feel better about
themselves without changing what they will do on Thursday, cut it.* It
blocks two exits by name — "I'm a monster" and "I'm actually fine."

**Design:** Crimson Text. A ledger, because chapter 2 writes the brief
itself: *"That is a record, not an identity."* Hairline rules, numerals in
their own column, every radius squared off, nothing raised, accent reserved
for danger. **No warmth that could read as absolution** — that applies to
the design as much as the prose. Stone/oxblood.

**Do not soften chapters 2, 5 and 47.** The book says so and it is right:
they are what stop it being used as a shield.

## slowtake — The Slow Take **[confirmed, worked on directly]**

*"Elder financial exploitation, for the adult child."* 45 chapters, 7
movements, ~10k words.

**The design decision that makes it findable:** it is not written for the
person it is happening to. An older adult being isolated and exploited is
the least likely person to search for a book about it; their adult child is
the one who searches.

**Stance — held, never resolved:** *autonomy is not safety, and safety is
not the only value.* An older adult keeps the right to make bad decisions
and trust the wrong person. Guardianship removes legal personhood and is
itself frequently abused. A book that picks a side produces either readers
who steamroll a competent adult or readers who watch and call it choice.
Chapter 42 ("Am I the one benefiting?") is not optional — it exists because
an adult child who is themselves the exploiter would read this.

**Design:** Hanken Grotesk — **the only book in the library not set in a
serif**, and the reason is the reader, not taste: a frightened, exhausted
adult child scanning on a phone for what to do next is doing
reference-manual reading, not linear reading. Chapters hang off a
continuous vertical thread, because a record built entry by entry over
months is what the book is asking for. Warm cream/olive/brass.

**v5 design (12 Dec 2026, built to library/_undeployed/slowtake-v5, not deployed): "Safety paper".** Tinted cheque paper with a faint engraved band, Hanken Grotesk, brass thread, larger text on tablets; every number tap-to-call, "Numbers on this page" lists, situation links. Record: content/slowtake-v2/DESIGN-PASS.md, decision log ST15.

---

## Findability layer (2026-11-08, round 1 built; see docs/SEO-AEO-PLAN.md)

Seven books now ship, besides their own page/app, one plain page per chapter generated from the book's own text
(never reworded; `scripts/seo/fidelity.py` proves it), a contents page, sitemap, share card and structured data. The
book's own design and stance are untouched; the plain pages use the book's own fonts, colours and THE HOUSE menu.

| Book | Plain pages | Book-specific notes |
|---|---|---|
| The Fracture | 13 episodes | Sources per episode as `<cite>` + JSON-LD citation; Eps 9–10 say sources not yet attached (book's own note) |
| The Sovereign Divine Feminine | 42 chapters + Preface, 30-Minute Rescue, Appendices B, C | Appendix A (111 words) stays in-book only |
| Playground Protectors | 28 missions + 7 guides | Titles carry each mission's plain trick name; gamification untouched; no Decoder links (kids) |
| The Festie Codex | 33 chapters + 5 essays + confession + 22 appendices | Track names are real headings; composites/not-advice notice on every page |
| The Fractal | 3 essays + 26 sectors + Mirror + 4 essays | 4 sectors the book marks "in production" get no page; first legal notice added |
| The Festie Bible | 21 guides + 270 scenarios | Scenario titles carry the book's clinical term; repeated hooks name their audience |
| The Sacred Divide | (already 34 pages) | Tagged in place, no text moved; build_faith.py runs after sacred-divide-site.py |

All seven: CC BY-NC-ND 4.0, visible byline + updated date, one-line notice linking the full notice.

## The Weighing (scale) design, 2026-11-30
Look: THE GAUGE PLATE (see content/scale-v2/review/DESIGN-FINAL-PHONE.md). Built with `SKIN=core python3 scripts/seo/build_scale_v2.py`; source design/scale-v7/. Bottom rail (Contents, Tools, Find help, Leave), Paper/Night themes via ?theme= and the phone setting, SVG dial with table alternative, tool tags, Contents/Tools/Display sheets, quiet register for content-note and crisis pages. Nothing stored; same-origin shared css/js; page weight shown in a colophon. Part 2 moments are pending (see MEMORY.md).

## The Weighing (scale) design, v5, 2026-12-01
Look: the final comp, built into every page (supersedes THE GAUGE PLATE). `SKIN=v8`; source design/scale-v8/book/ (README there has the page-type map). Ultra display and Crimson Pro text on aged-paper (Paper) or obsidian (Night) grounds with a vermilion ledger margin rule; home page opens on the tissue-guard cover plate (liftable); labelled-card system for the short answer and every block; brand-figure Lens on the 5 quiz-slip chapters; a plate per movement on the contents; pressed-type titles; quiet/crisis pages function-first (no texture, filters or motion, larger text, Find help first); discreet mode is plain. Safety = Function Only: Lens, Show both, Find help, Leave, trauma-informed wording all kept.

## Covers (2026-11-20)
The current cover for every book is listed in `content/tiktok-deck/covers.json`; use it before guessing a filename.
- **New Artlist covers (2:3, high-res):** Decoder, Long After, Silence, Repair, At Will, Slow Take, Loop, Weighing, Root.
- **Owner's existing covers (low-res):** Feminine, Children, Festie Codex, Festie Bible, Fractal, Fracture, Sacred Divide.
