# Token and recall system (built 2026-12-08)

## 0. What now happens automatically (no command needed)
| When | What | Where |
|---|---|---|
| Session starts | Brings `main`'s newest work into the branch (only if clean); refreshes the book index; re-checks every live site → `docs/STATUS.md` (~1 min, background) | `.claude/hooks/session-start.sh`, `scripts/autosync.sh start` |
| You send a message naming a book or saying deploy/design/credits/find | A ≤1 KB card: live state, open-item count and line, build command, must-read doc, which skill to use | `scripts/prompt_router.py` (UserPromptSubmit) |
| Claude edits a .md/.html | That file is re-indexed | `.claude/hooks/reindex.sh` |
| Claude finishes a turn | Commits everything, pushes the branch, merges into `main` and pushes it if it merges cleanly; a conflict makes Claude fix it (once) | `scripts/autosync.sh stop` |
| You say "deploy X" | Skill `deploy-site`: lineage check → build → beacon → checks → version → staged deploy → live md5 → record | `.claude/skills/deploy-site` |
| You say "wrap up" / done | Skill `session-wrap`: OPEN-ITEMS, MEMORY entry, plain summary | `.claude/skills/session-wrap` |
| Any lookup | Skill `book-recall` → `lib_query.py` | `.claude/skills/book-recall` |
Safe commands (index, status, verify scripts, git read/commit/merge) are pre-approved; deploys always ask; force-push,
branch deletion and `reset --hard` are blocked. The impeccable design hook is now quiet on clean files and skips docs,
sources and built output (it had been adding ~2 KB to edits of built pages). Off switch for auto-git: create `.claude/autosync-off`.


Goal: every session starts current, spends few tokens getting oriented, and can find any detail in any book without
opening whole files. This file records what was measured, what was built, what was checked in the pasted advice, and
what only the owner can do.

## 1. What was costing tokens (measured 8 Dec)

| Cost | Size | Fix |
|---|---|---|
| `MEMORY.md`, which CLAUDE.md told every session to "read first" | 443 KB, 5,349 lines, about 110k tokens | Never read whole: `tail -n 80` plus index queries. Instruction changed in CLAUDE.md, the file's own first line and the session-start hook. |
| `CLAUDE.md`, loaded every turn | 22.4 KB, 345 lines (docs advise under 200) | 14.9 KB, 217 lines. Homepage brief, design standard, book architecture and versioning moved **verbatim** to `.claude/rules/` (load only when matching files are touched); marketing and find-skills detail moved to `docs/`. A line-by-line check found nothing lost except the rewritten MEMORY paragraph. |
| Skill descriptions, loaded every turn | 49 project skills, 25.7 KB | 7 manual-only skills (ponytail help/gain/debt/audit, animation-vocabulary, gsap-react, gsap-frameworks) set `disable-model-invocation: true`: still run by `/name`, no longer cost tokens each turn. Skills the handoff tells sessions to load stay automatic. |
| Opening built book pages to find a fact | 100 KB–4 MB per page (base64 fonts, inline JS) | Book index (below): a query returns about 1 KB. |
| Broken Higgsfield MCP | connection error every session | Removed from `.mcp.json` (empty keys; it never worked). |
| claude.ai connectors (the screenshot: 1,090 MCP tools) | Names load as deferred tools; schemas load only when searched | Owner choice, see section 5. Not switched off in the repo, because Netlify (deploys), Cloudflare and Docs are used. |

## 2. What was built

**Book index** `scripts/lib_index.py` → `.cache/library.db` (SQLite FTS5, porter stemming; git-ignored, 178 MB, full
build about 2 minutes, refresh under a second).
- `book`: every built page of every site in `sites.json` plus Fractal², split by heading, with the live URL and anchor.
- `source`: the files books are generated from (`content/scale-v2`, `longafter-v2`, `fractal*`, `sacred-divide`, …) **with line numbers**.
- `notes`: MEMORY.md, BOOKS.md, CLAUDE.md, every `docs/**/*.md`, OWNER-TASTE.
- `concepts`: all 335 Pattern Decoder tactics with their credit line and aliases.
- 3,447 files, 119,592 passages.

**Query** `scripts/lib_query.py`: compact answers (book, heading, `file:line`, URL, 30-word snippet).
`"words"`, `--book`, `--kind notes`, `--where TERM` (count per book), `--concept NAME` (credit + aliases + spread),
`--edit "words"` (the source file and line to change), `--stats`, `--raw` FTS5 syntax.

**Skill** `.claude/skills/book-recall/` tells Claude to query first and then read only a 40-line window.

**Hooks** (`.claude/settings.json`)
- SessionStart: refreshes the index in the background (the hook never waits) and prints where to look.
- PostToolUse Edit/Write: re-indexes the one `.md`/`.html` file just changed (reads `tool_input.file_path` from stdin JSON).
- Stop: if files are uncommitted or commits are unpushed, shows a reminder. It never blocks and never pushes.
- `permissions.deny Read(./.cache/**)` so nobody opens the binary database by mistake.

Examples (real output, 8 Dec):
```
$ python3 scripts/lib_query.py --concept perspecticide
Perspecticide  (Decoder line: truth)
  credit: Term coined by Evan Stark, Coercive Control (2007); developed by Lisa A. Fontes, Invisible Chains (2015)
where Perspecticide appears: fractal2 26 · playbook 19 · fractal source 16 · fractal-entertainment 9 · notes 8
$ python3 scripts/lib_query.py --edit "gut feeling" --book scale-v2 -n 1
- [scale-v2/source] gut-feeling-or-anxiety   content/scale-v2/02-ii-a.md:256
```

**Staying current** (built earlier on 8 Dec, unchanged): `live-status.py` → `docs/STATUS.md` (only source for what is
live, plus stranded-branch check), `docs/OPEN-ITEMS.md` (only work list), `record-deploy.py` after every deploy.

## 3. The pasted advice, checked claim by claim

| Claim | Verdict | What was done |
|---|---|---|
| SQLite FTS5 index for books | **Right**, best fit here | Built (section 2). |
| Add vector embeddings / Ollama / hybrid search | Not worth it here | Cloud containers are fresh each time and have no GPU; a model download every session costs more than it saves. FTS5 + stemming + Decoder aliases cover the vocabulary. Revisit only if keyword misses become common. |
| Third-party RAG / memory / knowledge-graph MCPs (knowledge-rag, local-rag-mcp, local-memory-mcp, graph MCPs) | Rejected for now | CLAUDE.md safety rules: inspect before installing; no daemons or remote sync. They duplicate what 300 lines of our own Python now do, with no new dependency. |
| Book-to-skill (each book as a skill) | Partly | One `book-recall` skill over all books is cheaper: 14 book skills would add 14 descriptions to every turn. |
| `.claudeignore` | **False** | Claude Code does not read it. The real mechanism is `permissions.deny` with `Read(...)` rules (used for `.cache/**`). |
| Hook uses `$CLAUDE_FILE_PATH` | **False** | Hooks get JSON on stdin; the path is `tool_input.file_path`. The reindex hook does that. |
| Lean CLAUDE.md + path-scoped `.claude/rules/` | **Right** | Done, text moved verbatim. |
| `disable-model-invocation` for manual skills | **Right** | Done for 7. |
| `context: fork` for a researcher skill | Optional | Not needed: query output is already small. |
| `disableClaudeAiConnectors: true` in repo settings | Risky as a blanket switch | It would also remove Netlify (deploys) and Docs. Owner toggles per session instead (section 5). |
| `outputStyle: Concise`, `includeGitInstructions: false`, `disableBundledSkills` | Small gains, real costs | Not set: git instructions protect branch rules; bundled skills include ones the handoff uses. |
| `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE`, `ENABLE_TOOL_SEARCH=auto:5` | Unverified values | Not set. Tool search is already on (deferred tools in every session). |
| `model: opusplan` | Owner's choice of cost vs quality | Not set in the repo; pick per session with `/model`. |
| Stop hook that auto-commits and pushes to `main` | **Adopted with guards (owner asked for automation)** | Commits + pushes the session branch every turn; merges into `main` only when the merge is clean, in a separate worktree, never forced; a conflict is handed back to Claude once, then reported. `main` is the starting point for new sessions, not what is live (deploys are separate), so a clean merge of in-progress work is safe. |
| RTK (token-compressing shell proxy) | Rejected for now | Third-party binary wrapping every command; unvetted. Our own scripts already print short output. |
| Repo consolidation + archive folder | Done earlier on 8 Dec | Wookbook files imported to `archive/`; Wookbook and Castings to be archived on GitHub (owner). |
| TAXONOMY.yaml IDs + link validator + pre-commit | Exists in parts | `site_manifest.json` + `manifest-check.py` hold shared facts; Long After has `TAXONOMY.md`. No new layer. |
| "One edit, one /clear" loop | **Right** | Use `/clear` between unrelated tasks; the index and STATUS.md make a fresh start cheap. |
| Surgical line-range reads | **Right** | `--edit` gives `file:line`; the skill says read 40 lines around it. |

## 4. Answers to the direct questions

- **Auto-push vs local commit?** Now automatic: every turn end commits, pushes, and merges into `main` when clean.
- **Where do the books live?** In this repo only: `library/` (books), `instruments/`, `workshop/`, `hub/`;
  `sites.json` → `repoPath` maps each live URL to its folder.
- **Your wife working on it too:** add her GitHub account as a collaborator on `NobleFatherCreations/Books`, she connects
  GitHub in her own claude.ai and installs the Claude GitHub App on the repo. Same repo, same CLAUDE.md, same index (it
  rebuilds itself). Each account's personal memory stays separate; shared knowledge belongs in the repo (OPEN-ITEMS,
  MEMORY.md). Two sessions at once: each works on its own branch and merges into `main` at the end.

## 5. Owner steps (only you can do these)
1. GitHub → Settings → Default branch → `main` (the proxy refuses this change from a session).
2. In a session's connector menu, switch off connectors the task does not use (Gmail, Calendar, Suno, Artlist, Ubersuggest,
   Windsor) to cut the tool list. Keep Netlify on for deploy sessions.
3. Use `/clear` between unrelated tasks, and start a new session per book.
4. Optional: `/model` per session if you want a cheaper planner/executor split.
