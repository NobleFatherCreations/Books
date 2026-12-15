# 00 — START HERE (handoff of 8 Dec 2026)

You are picking up Noble Father Creations: about 20 free books and tools at noblefathercreations.com, one repo
(`NobleFatherCreations/Books`), Netlify CLI deploys. This package tells you what is live, what is stranded, what was
learned, and the exact order of work. Read the files in order. Don't start from any older handoff.

## Paste this as the first message of the new session
> Use branch `main` of NobleFatherCreations/Books. Read `docs/handoff-2026-12-08/00-START-HERE.md` and follow it.
> First run the session routine (merge, live-status, read STATUS.md), then work the plan in `docs/OPEN-ITEMS.md`
> from Step 1, one step at a time. Deploy nothing without my words "deploy <site>". Load the skills and tools this
> file lists for each step. Before telling me something is done, run the check and quote what it printed.

## Files in this package (read in this order)
| File | What |
|---|---|
| `README-FIRST.md` | Owner's step-by-step |
| `00-START-HERE.md` | This: routine, tools per step, binding rules, self-audit checklist |
| `05-HOW-THIS-WAS-BUILT.md` | How the fix list was gathered, merged and audited |
| `TOKEN-AND-RECALL-SYSTEM.md` | Automatic hooks, skills, book index, token savings |
| `OPEN-ITEMS.md` | **The master fix file.** Why data went stale, the plan (steps 1–7), every per-site fix with a live-check line |
| `01-BRANCH-AND-REPO-AUDIT.md` | Every branch in Books/Wookbook/Castings, every session's branch, what was merged, imported or left, what is at risk |
| `02-LIVE-VS-REPO.md` | Per site: Netlify deploy date/id, repo-vs-live page diff, which commit live came from; unregistered Netlify sites |
| `03-LESSONS-LEARNED.md` | Every rule that cost time (Long After, Weighing, Decoder, fleet, this audit) |
| `04-REFERENCES.md` | Map of the docs, scripts and off-repo artifacts that matter |
| `STATUS.md`, `LIVE-LINEAGE.md` | Snapshots from 8 Dec. **Regenerate them; never trust these copies.** |
| `BOOK-FLOW-V3.md`, `FAILURE-LOG-WEIGHING-V8.md`, `PROBLEMS-AND-FIXES-2026-11-23.md`, `CREDIT-AUDIT-REPORT.md` | Source documents the lessons and plan came from |

## Session routine (every session)
**Steps 1, 2 and 6 now run automatically (hooks; see `docs/TOKEN-AND-RECALL-SYSTEM.md` §0). Check the hook messages and `docs/STATUS.md`.**
Finding a fact in a book, source or note: query `scripts/lib_query.py` first, never open MEMORY.md or a built page whole (see `docs/TOKEN-AND-RECALL-SYSTEM.md`).
1. `git fetch origin && git checkout main && git merge --ff-only origin/main` (or merge your branch into it).
2. `python3 scripts/live-status.py` (≈1 min, all ~2,200 pages) → read `docs/STATUS.md`. Stranded branch listed? Merge it first.
3. `python3 scripts/live-lineage.py` before any deploy → live must be older than (an ancestor of) what you ship.
4. Work from `docs/OPEN-ITEMS.md`. New findings go there only.
5. After a deploy: `python3 scripts/record-deploy.py <slug> <deployId> "<summary>"`, bump version + changelog in `sites.json` and the page's Updates note in the same commit, tick OPEN-ITEMS.
6. Before ending: commit, merge into `main`, push. STATUS.md must show no stranded branch.

## Tools to load for each step of the plan
Load a skill with the Skill tool by name. MCP tools load with ToolSearch (`select:<name>`).

| Plan step | Skills | MCP / tools | Scripts |
|---|---|---|---|
| Every session | `book-recall` (find anything: `python3 scripts/lib_query.py`) | `claude-code-remote`: `list_sessions`, `get_session` (check other sessions' branches), `list_events` (ask for summaries, never reasoning) ; `Netlify`: `netlify-project-services-reader` (get-projects / get-project → current deploy id) | `live-status.py`, `live-lineage.py`, `record-deploy.py` |
| Planning anything multi-step | `grill-me` (planning interview), `ponytail` (simplest path) | `sequential-thinking` MCP (auto mode sometimes blocks it; carry on without) ; Plan agent | — |
| 1 Housekeeping | `site-architecture` (registry/IA) | `claude-code-remote`: `list_repos`, `add_repo` (read Wookbook/Castings); Netlify readers | `git` |
| 2 Ship what's fixed | `webapp-testing`, `run` | Netlify `deploy-site` (→ npx command from a staging copy) ; Playwright MCP for 375/1440 checks | per-book build script, `visit-counter.py --all`, `decoder-verify.js`, `verify_seo.py <slug>`, `indexnow.py <slug>` |
| 3 Credits | `deep-research` (verify who coined what), `copy-editing` | WebSearch / web-fetch agent (verify sources) | `credit-scan.py`, `decoder-attribution-audit.py` |
| 4 Cross-book build fixes (meta, privacy line, licence, contact, corrections) | `seo-audit`, `schema`, `ai-seo`, `copy-editing`, `no-ai-slop` | Ubersuggest MCP (keyword check) | `scripts/seo/build_jsbook.py` `book_meta()`, `verify_seo.py`, `validate_schema.py` |
| 5 Safety and legal wording | `copy-editing`, `cognitive-design` (memory/clarity), `ux-heuristics` | WebSearch (helplines, legal terms per country) | `scripts/book/rewrite-check.py`, text-diff |
| 6 Sources, weight, SEO | `web-perf`, `seo-audit`, `programmatic-seo`, `information-architecture` | Cloudflare API (connected: `scripts/cf-analytics.py`), Windsor.ai MCP | `scripts/seo/perf.js`, `verify_seo.py` |
| Any design work | **`design-director` (binding)**, `impeccable`, `frontend-design`, `refactoring-ui`, `emil-design-eng`, `apple-design`, `taste-skill`; homepage only: `gsap-*` | Playwright MCP; Artifact (share previews) | `scripts/design-gates.mjs` |
| Accessibility | `better-accessibility`, `web-accessibility`, `web-design-guidelines` | Playwright (axe at `/tmp/axe` if needed) | book guard suites (e.g. `design/scale-v8/book/check-v8.mjs`) |
| Before any release | `code-review`, `ponytail-review`, `simplify`, `security-review` | — | full guard suite once |
| Writing a new book | `docs/BOOK-FLOW-V3.md` phases + `copy-editing`, `no-ai-slop`, `cognitive-design`, `deep-research` | Claude Docs (owner-editable drafts) | `scripts/book/*` |
| Video/social | — | Artlist, Suno MCP (Higgsfield failed to connect on 8 Dec) | clip pipeline (CLAUDE.md) |
| Outreach (human-in-the-loop, never auto-send) | `link-building`, `directory-submissions`; agent `content-marketer` | Gmail drafts only | `outreach-tracker.csv` (does not exist yet; create it when outreach starts) |
Project subagents: `.claude/agents/` (16). Project skills: `.claude/skills/`. Dispatch **one background agent at a time**.

## Binding rules (short form; full text in CLAUDE.md)
- Deploy only the named site; the homepage only on "deploy the homepage". A shared-part sweep is never approval.
- No third-party requests except the Cloudflare beacon; nothing personal stored; absolute asset paths.
- Never hand-edit built output; resolve source and rebuild.
- Don't delete branches. Don't trust notes about live state; regenerate STATUS.md.
- Ask the owner at most 4 questions at a time, only what only they can answer.

## Self-audit checklist (what this package covers; tick before relying on it)
- [x] Every remote branch in Books (19), Wookbook (9), Castings (4) checked for commits not in `main`.
- [x] Patch-equivalence checked (`git cherry`); merged or archived; conflicts in built output resolved by rebuilding.
- [x] Every file ever in Wookbook main checked by blob against all Books history; 96 missing files imported to `archive/`.
- [x] Castings main compared file by file with `workshop/casting/` (identical).
- [x] Every session in the account listed; book sessions' pushed branches mapped; unpushed work found (Noble Codex).
- [x] Every Netlify site's current deploy read and dated; compared with the ledger; unregistered sites listed.
- [x] Every live page byte-compared with the repo; live cover pages traced to their commit (reverted-on-live case found: Decoder 23 Nov work).
- [x] `_undeployed` folders, "built, not deployed" commits and ledger notes swept into OPEN-ITEMS.
- [x] Lessons from Long After, Weighing (v8 failure log, v5.6 round), Decoder and fleet consolidated.
- [x] Automation and token system built and tested (hooks, router, auto-git, book index, deploy-site/session-wrap/book-recall skills).
- [ ] Not covered: the Fantasy repo (novel, out of scope); content of claude.ai artifacts (links only); real-phone/Safari tests (need a device); owner decisions.
