**HARD RULES, READ FIRST, EVERY SESSION: `.claude/HONESTY-RULES.md`** (do exactly what the owner asked; no "done/verified/10" without a check run this turn after the last edit; say what is NOT done first). A hook prints the rules on every prompt.

**PERMANENT DESIGN RULE (owner, 18 Dec 2026): Any request to design, redesign, restyle, remake or visually overhaul any site, page or book MUST immediately invoke the `redesign` skill (`.claude/skills/redesign/SKILL.md`) and advance strictly through `scripts/redesign/rd.py`. Never improvise, never skip steps, and never build past hero mock-ups or polish without owner approval. At a HUMAN GATE, send the pictures and end the turn. No design is called good, done or award-level by anyone but the owner. A reported visual fault uses the fix track of the same skill. There is no house look: older notes that prescribe one are void. Standards and taste: `content/design/OWNER-TASTE.md`. Why: `docs/redesign/ROOT-CAUSES.md`.**

# Noble Father Creations — Standing Rules

**Newest handoff: `docs/handoff-2026-12-08/00-START-HERE.md` (branch/repo/live audit, lessons, tools per step). Work from branch `main`.**

**AUTOMATIC (hooks in `.claude/settings.json`, 8 Dec): session start merges `origin/main` into this branch, refreshes the book index and re-runs `scripts/live-status.py` → `docs/STATUS.md` in the background; each prompt naming a book gets a short routing card (`scripts/prompt_router.py`); every turn end commits, pushes this branch and merges it into `main` when clean (`scripts/autosync.sh`; off switch: create `.claude/autosync-off`). If a hook reports a conflict or "did not merge cleanly", fix that first.** Read `docs/STATUS.md` (wait ~1 min after start) before saying anything about live state. If it lists a stranded branch, merge it. After every deploy run `python3 scripts/record-deploy.py <slug> <deployId> "<summary>"` (skill `deploy-site` does the whole sequence; `session-wrap` closes a session). That generated page is the only source for what is live (repo vs live byte check on every page, live counts, meta descriptions, beacon). Pending work lives only in `docs/OPEN-ITEMS.md`. Every other note, handoff, audit or MEMORY line is a dated snapshot: where it disagrees with STATUS.md about live state, STATUS.md wins; where it lists work, check OPEN-ITEMS.md. New findings go into OPEN-ITEMS.md, never a new list. After any deploy, re-run with `--only <slug>` and tick what it fixed.

**Continuing The Weighing (scale)? Read `docs/HANDOFF-WEIGHING-2026-11-24.md` first, then `docs/AUDIT-WEIGHING-2026-11-24.md`** (skill-by-skill recheck, fixes, order of work): writing finished and frozen; next is Phase 4 design.

**Starting the next book, a remake or any book expansion? Read `docs/BOOK-FLOW-V4.md` first (for the look and any redesign, the `redesign` skill wins over it)**: the architecture and flow combining The Long After v6 and The Weighing v5.6 (layers, phases with gates, definition of done, lessons→gates, remake order: Silence, At Will, Slow Take, Loop). `docs/BOOK-FLOW-V3.md` is its predecessor.

**Older handoff (23 Nov, superseded by 8 Dec for live state and work items): `docs/handoff-2026-11-23/00-START-HERE.md`** (opening prompt, skills to load, binding deploy/rebuild lessons, what's left, Long After finish order, next book, About-the-author plan).

**Short on context? Don't open big files: query `python3 scripts/lib_query.py`, read `docs/STATUS.md` and the top of `docs/OPEN-ITEMS.md`.** (`docs/AI-QUICKSTART.md` is an older snapshot.) Token and recall system explained in `docs/TOKEN-AND-RECALL-SYSTEM.md`.

**Working on the Fractal project (Fractal, Fractal², Pattern Decoder, combinations, the explainer PDFs, the intro site)? Read `docs/FRACTAL-DIGEST.md` first.** It is a 2-minute summary of the project, the review verdict and the known defects, with a map of where everything lives. Then read `content/fractal2/design/FAILURE-LOG.md` (every past failure and a 10-step pre-flight checklist). Do not read the book itself to get oriented.

## Path-scoped rules (load automatically)

Moved verbatim on 2026-12-08 so they cost tokens only when relevant. They are as binding as this file:
- Homepage brief (10 rules) → `.claude/rules/homepage.md` (loads when `hub/**` or the hub build scripts are touched).
- Design standard, book system architecture, patch notes & versioning → `.claude/rules/book-design-and-versioning.md`
  (loads when a book, tool, content, design file, `sites.json` or `chapters.json` is touched). **Read it before any deploy.**
- Channel routing, clip pipeline, outreach → `docs/MARKETING-RULES.md` (read before social/video/outreach work).
- find-skills usage detail → `docs/FIND-SKILLS-GUIDE.md`.

**Finding anything (books, sources, notes, past decisions): query the index, don't open whole files.**
`python3 scripts/lib_query.py "<words>"` (skill `book-recall`; `--kind notes` for MEMORY/docs, `--where`, `--concept`, `--edit`).
`MEMORY.md` is the lean cross-session log; the full log to 18 Dec 2026 is `archive/MEMORY-2026-12-18.md`
(445 KB: **never read it whole**, query it). Then `BOOKS.md` for what's built into each book (content, theme, design
stance, per-book reference-site plan), `docs/PROJECT-MASTER.md` for history, `sites.json` for the live project
registry, `chapters.json` for raw chapter data. This file is the always-on rulebook — binding, not a suggestion.
Append a dated entry to `MEMORY.md` and update `BOOKS.md` as work happens.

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
  (`playbook/site/` is the publish directory; it is BUILT by
  `design/build-decoder-v15.py` from `design/decoder-v15/`, `design/decoder_pages.py`
  and `content/decoder-v2*/` -- edit those, never the output; live version: `docs/STATUS.md`; see `docs/DECODER-BLUEPRINT.md`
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
- Animation → native CSS and `IntersectionObserver` first; locally vendored GSAP + ScrollTrigger, Lenis, Three.js
  and custom GLSL are allowed (owner, 18 Dec 2026) when served from the site's own files: see `tools/vendor/` and
  the four standards in `.claude/rules/book-design-and-versioning.md`. Never a CDN.
- Reading typography → Tufte CSS principles (`tools/edwardtufte-tufte-css/`).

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
