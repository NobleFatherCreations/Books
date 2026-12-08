# Noble Father Creations — Standing Rules

**Newest handoff: `docs/handoff-2026-12-08/00-START-HERE.md` (branch/repo/live audit, lessons, tools per step). Work from branch `main`.**

**EVERY SESSION, BEFORE ANYTHING ELSE: `git fetch origin`, merge `origin/main`, then run `python3 scripts/live-status.py` (about 1 minute) and read `docs/STATUS.md`. If it lists a branch with work this branch lacks, merge it first.** After every deploy run `python3 scripts/record-deploy.py <slug> <deployId> "<summary>"`. Before ending a session, push and leave no stranded branch. That generated page is the only source for what is live (repo vs live byte check on every page, live counts, meta descriptions, beacon). Pending work lives only in `docs/OPEN-ITEMS.md`. Every other note, handoff, audit or MEMORY line is a dated snapshot: where it disagrees with STATUS.md about live state, STATUS.md wins; where it lists work, check OPEN-ITEMS.md. New findings go into OPEN-ITEMS.md, never a new list. After any deploy, re-run with `--only <slug>` and tick what it fixed.

**Continuing The Weighing (scale)? Read `docs/HANDOFF-WEIGHING-2026-11-24.md` first, then `docs/AUDIT-WEIGHING-2026-11-24.md`** (skill-by-skill recheck, fixes, order of work): writing finished and frozen; next is Phase 4 design.

**Starting the next book (or any book rewrite/redesign)? Read `docs/BOOK-FLOW-V3.md` first**: the proven start-to-finish flow from The Long After v6.

**New chat? Read `docs/handoff-2026-11-23/00-START-HERE.md` first** (opening prompt, skills to load, binding deploy/rebuild lessons, what's left, Long After finish order, next book, About-the-author plan).

**Short on context? Read `docs/AI-QUICKSTART.md` first** — current live state and the exact commands, in one page.

**Working on the Fractal project (Fractal, Fractal², Pattern Decoder, combinations, the explainer PDFs, the intro site)? Read `docs/FRACTAL-DIGEST.md` first.** It is a 2-minute summary of the project, the review verdict and the known defects, with a map of where everything lives. Then read `content/fractal2/design/FAILURE-LOG.md` (every past failure and a 10-step pre-flight checklist). Do not read the book itself to get oriented.

## HOMEPAGE (hub) — OPEN BRIEF (owner decision 2026-11-20; overrides everything below for the homepage only)

The owner removed every homepage restriction that lacks a hard reason. For
`hub/` (noblefathercreations.com itself) **only these 10 rules remain**. All
other rules in this file (design standard, fonts/accent/grid limits, dark
theme, MOVEMENT labels, THE HOUSE tab, the 0.2–0.3s easing, the reference
sites, "native IntersectionObserver, no library", section and nav order,
book order, the Start-here count, the intro video, patch notes/version badge)
**do not apply to the homepage**. Animation libraries such as GSAP are
allowed, pasted inline into the page. `scripts/verify-hub.mjs` encodes the old
v17 layout, so rewrite it to the new design rather than designing to it.

1. Existing URLs and anchors that are linked or indexed keep working, and
   `hub/catalogue-redesign._redirects` ships with the homepage. It routes
   every book onto the domain.
2. No third-party requests: nothing fetched from another company's server.
   The Cloudflare beacon is the one exception. Same-site endpoints (our own
   Netlify functions) are fine.
3. Nothing personal stored in the visitor's browser, and no cookies or
   per-person tracking. This is reader safety on shared phones. Anonymous
   aggregate counts are fine.
4. Accessibility floor: WCAG AA contrast, 44px tap targets, keyboard
   reachable, and a designed `prefers-reduced-motion` version (self-running
   motion stops; scroll-linked motion may stay).
5. Audio plays only on tap. This is browser policy.
6. No living people named in Fracture titles or summaries. Defamation risk.
7. Book titles exactly match the books. The copy around them is free.
8. Absolute asset paths, because of proxy routing.
9. Built through `scripts/seo/build_hub.py` then `build_site.py`, or
   replace those scripts. Never hand-edit an output that a script rewrites.
10. A weight budget exists (number open; measured with `scripts/seo/perf.js`).
    It is deployed only on the owner's words "deploy the homepage".

The homepage carries **no on-page version or update notes**. `sites.json`
still records `hub` version and changelog for us, invisibly.

**Read `MEMORY.md` first, every session** — it's the actual cross-session
memory in this environment (a fresh container has no access to anything
outside this repo, so plugin-based memory tools don't carry over between
sessions here; this file does). Then `BOOKS.md` for what's actually built
into each book (content, theme, design stance, per-book reference-site
plan — the single file to hand another AI for "what's in each book").
Then `docs/PROJECT-MASTER.md` for full context/history, `sites.json` for
the live project registry, and `chapters.json` for raw chapter data. This
file is the always-on rulebook — treat it as binding, not a suggestion.
Update `MEMORY.md` and `BOOKS.md` as work happens.

**Never apply a design pattern uniformly across all 14 books.** Check each
book's own content/stance first — several make deliberate anti-pattern
choices that are part of their argument (see `BOOKS.md` — Loop and faith
explicitly refuse gamification/tracking; children's book Playground
Protectors is the opposite case and *wants* gamification; Root is a guided
practice, not a chapter book). Read before pasting, every time.

## Repo layout — the site's own structure, not a folder-per-feature guess

The repo is organized to match **noblefathercreations.com**'s own three
top-level sections exactly — checked against the live nav, not assumed:

- **`library/`** — every book (The Library on the live site). One
  directory per book, `index.html` inside. `library/_undeployed/` holds
  redesigns and alternate editions that are **not** the live copy —
  always check whether a book you're editing has an `_undeployed/`
  sibling before assuming the directory copy is the only one.
- **`workshop/`** — the craft/art business (The Workshop): resin castings,
  wax seals, the Portals, and `workshop/nfcguide/` (How to Program NFC
  Tags, live at `/nfc`). `workshop/casting/` is intentionally
  self-contained per its own `DEPLOYING.md` — it doesn't care where it
  lives in the tree.
- **`instruments/`** — the tools/apps (The Instruments): Pattern Decoder
  (`playbook/index.html` is the deployed v14 page, byte-identical to live;
  it is BUILT by `design/build-decoder-v10.py` from `design/decoder-v10/`
  and `content/` -- edit those, never the output; see `docs/DECODER-BLUEPRINT.md`
  and `docs/DECODER-CODEX.md`), The Root (`shadowroot/`), The Listening Room
  (`music/`).
- **`hub/`** — the site-wide index/nav itself (`hub/catalogue-redesign.html`;
  as of 2026-10-24 this file IS what noblefathercreations.com serves, byte for byte).
- **`other/`** — anything the live site itself doesn't nest under one of
  the three sections above (currently the reaction map). Don't force
  something into library/workshop/instruments to avoid an `other/` entry
  — check the live nav first.
- **`content/`, `design/`, `scripts/`, `tools/`, `docs/`** — cross-cutting
  infrastructure (prose extracts, page generators, dev tooling, vendored
  reference repos, project history docs). These span multiple books and
  don't belong to any one of the four sections above.

**`sites.json`'s `repoPath` field is the map from a live URL to where its
source actually lives in this tree** — check it before searching by
filename guess. A project with no `repoPath` and a `repoPathNote` instead
means the source genuinely doesn't exist in any repo; that's a confirmed
fact, not a gap to fill by guessing a filename.

Reorganized 2026-08-31 from a structure that had grown organically
(`casting/`, `source/projects/`, `books/`, a loose file at the repo root)
and matched nothing. See `MEMORY.md`'s entry for that date for what moved,
what two duplicate files were found and consolidated in the process, and
one real mistake caught mid-move (a wrong file nearly became the canonical
`faith` source).

## find-skills — load every coding thread (non-negotiable)

`find-skills` (`vercel-labs/skills@find-skills`) is installed at
`.claude/skills/find-skills/` and pinned in `skills-lock.json`. At the start of
**every** coding thread, invoke it with the Skill tool before starting work, and
again whenever a task might be served by an installable skill ("is there a skill
for X?", an unfamiliar domain, a repeatable workflow). Search with
`npx skills find <query>`; verify install count and source before recommending;
**never install a found skill without the user's go-ahead** (safety rule 1 below
applies). The `SessionStart` hook re-announces this every session. Do not ask
the user to retype the install command — if `.claude/skills/find-skills/` is
missing in a fresh checkout, restore it with
`npx skills add vercel-labs/skills@find-skills -a claude-code --copy -y`.

### Using find-skills effectively

**Use it when:**
- A task might have an existing skill and the name is unknown — search by keyword (`npx skills find <query>`, optionally `--owner <owner>`) instead of stopping to browse a directory.
- Setting up a new repo or machine — let it pull the skills the work needs instead of hand-copying `SKILL.md` files.
- The user asks "how do I do X", "is there a skill for X", or "can you do X" for a specialised domain.
- Keeping the installed set current — `npx skills list` to see it, `npx skills update` to refresh it.

**Don't use it when:**
- The skill is already known — go straight to its install command from its skills.sh page; a search is slower.
- Authoring a skill — use `skill-creator`, not search.
- Vetting a skill for security or maintenance — results rank by popularity, not review. Read the skill's files before trusting it.
- Node is unavailable — every command runs through `npx`; install manually.

**How to run it well:**
1. Check the skills.sh leaderboard first for well-known skills, then search with specific keywords ("react testing", not "testing"); retry with alternate terms ("deployment", "ci-cd").
2. Verify before recommending: prefer 1K+ installs (be wary under 100), official sources (`vercel-labs`, `anthropics`, `microsoft`), and repos with real stars.
3. Present name, what it does, install count, source, install command and skills.sh link.
4. Install only after the user says yes. In this project prefer project-level `-a claude-code --copy -y` (committed, survives container resets) over the skill's default `-g`, which would vanish with the container. Then record it in `MEMORY.md`, and check it against `BOOKS.md`/design stance before applying it to a book.
5. If nothing is found, say so and do the task directly; offer `npx skills init <name>` only for repeatable work.

## Self-contained architecture (non-negotiable)

Every book is: no dependencies, no external requests, no storage, fully
offline-capable — including THE HOUSE nav tab. Never add a CDN `<script>` or
`<link>` tag. Always inline:

**The ONE sanctioned exception** (author-approved 2026-09-17, permanent): the
Cloudflare Web Analytics beacon (`static.cloudflareinsights.com/beacon.min.js`)
must be on EVERY deployed page, with one shared token (owner, 2026-11-20). `python3 scripts/visit-counter.py --all` adds it wherever it is missing; run it after any build that rewrites pages. The visit counter goes on the homepage ONLY.
It stays. Don't remove it, don't flag it in an audit. Nothing else gets added
to that list without an explicit yes.

**This applies to images too, and it is a routing requirement, not just a
purity one.** Every project is proxied onto `noblefathercreations.com` at a
clean path, and a *relative* reference resolves against whatever the address
bar happens to say — `/nfc` and `/nfc/` give different answers. The NFC guide
arrived as a directory and cost two failed deploys to learn this: at `/nfc`
its `assets/…` paths resolved into The Casting's top-level `/assets/*` and
every screenshot silently disappeared. Netlify cannot fix it in `_redirects`
(it strips a trailing slash from a rule's *source*, so the obvious 301 loops;
and it prefers a real file to a rewrite, so a redirect page breaks the other
form). **If a new project ships as a folder, inline its assets before
deploying it** — see `scripts/nfcguide-inline.py`. The Casting is the one
standing exception, and it earned its own top-level rules in
`hub/catalogue-redesign._redirects` for it.

- Fonts → self-hosted `@font-face` (see `tools/fonts/`), subset/base64 as needed.
- Icons → inline SVG (see `tools/lucide-icons-lucide/icons/`), never an icon font.
- Animation → copy CSS keyframes from `tools/animate-css-animate.css/` piecemeal;
  scroll fades use native `IntersectionObserver`, no library.
- Reading typography → Tufte CSS principles (`tools/edwardtufte-tufte-css/`).

## Design standard

**Designing a book? Read `docs/design-catalogue/13-html-books-playbook.md` first (binding).** **Designing anything visual? Run the `/design-director` skill** (process in `docs/design-catalogue/PROMPT-MASTER.md`; rules in `07-choosing-and-combining.md`; automated gates in `scripts/design-gates.mjs`). **Choosing a look?** Use `docs/design-catalogue/` (master list of styles, brands, type, colour, motion, navigation, techniques, safety and accessibility, with a selection method). Choose from it by ID, record the choices, and screenshot-review before scaling.

Target: press.stripe.com (typography + a title/cover moment per book),
aeon.co (reading-progress bar, ~60–70 char measure), waitbutwhy.com /
The Marginalian (a real chapter-index page, a resources hub). Confirm/replace
these references with the user's own if named later.

Rules: generous whitespace, max 2 fonts with a dramatic scale, one restrained
accent only, strict 8px spacing grid, subtle micro-interactions (0.2–0.3s
hover/scroll easing). Iterate in passes — structure, type, space, motion,
then a self-critique pass ("what would a $100k agency art director cut?").
Preserve the dark theme, MOVEMENT labels, numbered chapter cards, and THE
HOUSE tab across every book.

## Book system architecture

`chapters.json` is the single source of truth (project, movement, n, title,
blurb, readMin, slug, url). Generate from it, never hand-maintain per page:
the chapter-index/contents page, Prev/Next nav, reading-progress bar, and
THE HOUSE cross-project map.

## Channel routing

- Books → warm, curious, value-first voice.
- Craft/business (NFC wax seals, candles, resin) → visual, premium,
  product-focused voice.
- Music → mood, behind-the-scenes voice.
Tag content by category at creation; never manage channels by hand.

## Clip pipeline (long video → many posts)

Input: timestamped transcript. Output: 30–50 clips (15–90s), each with
start/end time, hook title, category, virality score, caption, 5 hashtags.
Then: Claude writes an FFmpeg batch script to cut + crop to 9:16; Whisper
auto-captions; category tag routes each clip to its channel. Always surface
the top 5–10 "post first" clips. Free/open-source stack only.

## Outreach system

Loop: Analyze (core value, ideal audience, hook) → Find (~20 real targets)
→ Draft (personalized, <150 words, leads with value to *their* audience) →
Track (`outreach-tracker.csv`). **Human-in-the-loop is mandatory** — never
auto-send. Frame: "I made something free that will genuinely help the
people you serve," not self-promotion.

## Deploy hygiene

- Repo is the source of truth wherever a repo exists (currently only `wook`
  — this repo). Live must always match it.
- Never ship build-instruction comments or `#REPLACE`/`data-here`-style
  placeholders to a live page — see `sites.json` → `houseTabLeak` for
  current leak status per project, and `fixes/` for verified corrected HTML
  awaiting redeploy.
- Most projects (loop, scale, faith, playbook, etc.) are Netlify CLI/API
  deploys with **no connected GitHub repo** — confirmed via deploy metadata
  (`commit_ref: null`). A git push cannot fix them; they need a direct
  Netlify redeploy. Treat any such redeploy as a production write requiring
  explicit user go-ahead, same as any other environment-wide change.
- **Only deploy a book when it's actually had a real pass this round** —
  fixed corruption, structural bugs, or a content gap closed. A book that
  still needs a big pass stays on its last deployed version; don't ship it
  just because the branch moved.

## Patch notes & versioning (every deploy-worthy round)

Every site gets a simple version number (`v1`, `v2`, `v3`…, incrementing
once per deployed round of work — not once per commit) plus the date, so
anyone — us in a future session, or a reader coming back — can tell a new
update shipped and what it actually changed, without diffing HTML.

**Two places this lives, always kept in sync** (exception: the homepage has no on-page notes; see the HOMEPAGE section at the top):

1. **On the page itself**, reader-facing. Add a small, unobtrusive
   `<section id="updates">` (or fold it into the book's existing About/
   colophon section if it has one — Fractal, Fracture, and Faith all do)
   with a version badge (`v4 — 2026-08-05`) and a short reverse-chronological
   list of one-line, plain-language entries — no commit-message jargon,
   no internal file paths, just what changed for a reader ("Fixed several
   broken sentences and a missing chapter section," not "§9 sub-label glue
   bug, 4 instances"). This is a resources-hub-style destination
   (Wait-But-Why/Marginalian reference), not a nav tab — reachable, not
   prominent.
2. **`sites.json`**, machine-readable, per project: a `"version"` string
   and a `"changelog"` array of `{date, version, summary}` entries, newest
   first. This is the canonical ledger — when in doubt about what's live
   and when it last changed, read this before guessing.

**Workflow:** after a round of real fixes to a book and before/as part of
deploying it — bump `sites.json`'s version for that project, append a
changelog entry there, and add the matching on-page entry in the book's
own HTML. Both updates happen together, in the same commit, every time —
never let the ledger drift from what the page itself says.

## Tools available in this environment

- **Playwright + Chromium are pre-installed** (`/opt/pw-browsers/chromium`,
  `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`). **Never run `playwright
  install`.** Launch with `executablePath: '/opt/pw-browsers/chromium'`.
  Also available as an MCP server via `.mcp.json` (`@playwright/mcp`) for
  tool-based browser control instead of writing raw scripts.
- **Visual verification pattern** (screenshot at 375px + 1440px, check for
  console errors via a `pageerror` listener, check
  `document.documentElement.scrollWidth > innerWidth + 1` for horizontal
  overflow, check nothing is stuck at `opacity:0` after scroll, re-check
  under `reducedMotion:'reduce'`) — run this before claiming any visual
  change is "verified." Don't describe a screenshot that wasn't actually
  read.
- **Skills in `.claude/skills/`**: `impeccable` (real design/UX skill, 23
  sub-commands — `/impeccable <command> <target>`), `grill-me` (stateless
  planning interview, `/grill-me`), `ponytail` + `ponytail-review` +
  `ponytail-audit` + `ponytail-help` + `ponytail-debt` + `ponytail-gain`
  (over-engineering/bloat detection and prevention) — see
  `.claude/skills/README.md` for what each does and any caveats.
- **Subagents in `.claude/agents/`**: 16 of them, design/UX/writing/code
  review plus impeccable's support crew — see `.claude/agents/README.md`.
- **MCP servers in `.mcp.json`**: `sequential-thinking` (step-by-step planning; use it before multi-step design or
  architecture work; also registered at user scope by the environment setup script), `playwright` (browser automation),
  `higgsfield` (image/video gen — needs your own API key, currently a
  placeholder).
- **`garrytan/gastown` is declined**, same reasons as gstack — background
  daemon (Docker container running indefinitely), OpenTelemetry
  architecture, dashboard, multi-repo hook installer. Do not install.

## Agent dispatch discipline (non-negotiable)

No tool exists to check remaining API/session capacity before dispatching
a background agent — confirmed via `ToolSearch`, not assumed. Firing
several agents in parallel has twice this project killed the whole batch
within seconds on a session-wide usage cap, wasting the dispatch and
returning zero output. Throttling dispatch is therefore the only
available lever:

1. **Dispatch one background agent at a time, by default.** Wait for it
   to actually report back (success or failure) before sending the next
   — not just "launched successfully," the real completion.
2. **If a batch is genuinely independent and the user wants speed,** cap
   parallel dispatch at 2, and stagger the sends rather than firing them
   in the same message.
3. **On a session/rate-limit failure:** stop dispatching immediately.
   Do not retry the failed one, and do not send the rest of a planned
   batch "anyway." Check for a reset time in the error; if one is given,
   schedule a single follow-up (`send_later`/`ScheduleWakeup`) for after
   it rather than polling. When capacity returns, resume one at a time,
   not as a fresh mass batch.
4. **A canary before a batch:** when several agents are queued up and
   capacity is uncertain (e.g. right after a prior rate-limit hit), send
   one first and confirm it completes before releasing the rest.

## Safety rules

1. Inspect any third-party repo before installing — report what it does,
   whether it adds hooks/daemons/telemetry/remote-sync, whether it installs
   persistently into `~/.claude/`.
2. Never install telemetry, background daemons, remote "brain" sync, or
   curl-to-shell installers without explicit yes.
3. One-off/scoped/readable commands: just run them. Environment-wide,
   persistent, or production-writing actions: ask first.
4. Stay scoped to the current repo unless global installs/deploys are
   explicitly approved.
5. `garrytan/gstack` is declined, permanently, for this project — telemetry,
   daemons, multi-host auto-registration, curl-to-shell installer.
