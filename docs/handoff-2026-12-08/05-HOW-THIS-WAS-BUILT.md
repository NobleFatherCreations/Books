# 05 — How the fix list was combined, and how it was audited (8 Dec 2026)

This explains, step by step, where every line in `OPEN-ITEMS.md` came from, how each claim was checked, and what makes it
stay accurate from now on. Rule used throughout: **a claim counts only if a command printed it.** Notes, handoffs and
memory lines were treated as leads to verify, never as facts.

## A. The problem that was found
Five causes of stale or conflicting data (detail in `OPEN-ITEMS.md` → "Why the data kept going stale"):
1. Work stranded on side branches (10 of 18 branches held work never merged back).
2. New sessions cloned a stale default branch (27 Oct snapshot).
3. Netlify deploys were never written into the repo, so nobody knew what was live.
4. Seven separate to-do lists, each a dated snapshot that disagreed with the others.
5. A 23 Nov deploy set that was fixed in the repo but never shipped (why 14 sites show DRIFT).

## B. How everything was gathered (sources, in the order used)
| # | Source | How it was read | What it produced |
|---|---|---|---|
| 1 | **Every live page** (23 sites, 2,067 pages) | `scripts/live-status.py`: downloads each page, byte-compares with the repo, extracts version, tactic/tradition counts, meta description, beacon | `docs/STATUS.md`: MATCH 8, DRIFT 14, DOWN 1 |
| 2 | **Which commit each live site came from** | `scripts/live-lineage.py`: hashes live pages as git blobs, searches all history | `LIVE-LINEAGE.md`; found the reverted-on-live case (Decoder 23 Nov work overwritten 6 Dec) |
| 3 | **Every Netlify site** (30) | Netlify MCP `get-projects` / `get-project`; deploy IDs dated from their hex timestamp | `netlify-current.json`, `02-LIVE-VS-REPO.md`; 4 unregistered sites |
| 4 | **Every git branch**, 3 repos (Books 19, Wookbook 9, Castings 4) | `git fetch --unshallow`, `git rev-list HEAD..branch`, `git cherry` (patch-equivalence) | `01-BRANCH-AND-REPO-AUDIT.md`; all Books branches merged into `main` |
| 5 | **Every file ever in Wookbook** | each blob hash checked against all Books history | 96 files never reached Books → `archive/from-wookbook-main-2026-10-27/` |
| 6 | **Castings repo** | file-by-file compare with `workshop/casting/` | identical (2,157 files) → archive recommendation |
| 7 | **Every Claude session in the account** | `list_sessions`, `get_session`, `list_events` (summaries only) | which branch each pushed; Noble Codex never pushed (risk); 3 sessions blocked on an owner answer |
| 8 | **All earlier lists** | read in full: NFC Field Guide, MASTER-BOOK-AUDIT 7 Dec, handoff 23 Nov 03-STILL-TO-DO, credit audit 6 Dec, `sites.json` openItems, MEMORY, `_undeployed/` folders, "built, not deployed" commits | each item copied into OPEN-ITEMS under its site |
| 9 | **Lessons** | Long After flow (BOOK-FLOW-V3), Weighing v8 failure log and v5.6 round, Decoder and fleet problem logs | `03-LESSONS-LEARNED.md` |

## C. How the lists were merged into one
1. **One section per site**, in reading order (Weighing … Homepage), plus "Fixes that apply to many sites" for anything that
   is one build-script change.
2. **Every item checked against live** (source 1). Each site section has a "Live check 8 Dec" line. Items already fixed on
   live were ticked; items fixed in the repo but not live went to Step 2 "ship what is fixed".
3. **Duplicates merged** (the same fix listed in 2–4 old lists became one line, keeping the most specific wording).
4. **Tagged:** `[YOU]` = only the owner can do it; `[FG]` = from the Field Guide (safety/legal wording); Credits lines from
   the credit audit.
5. **Ordered into a plan** by risk and dependency: 1 housekeeping (so nothing else goes stale) → 2 ship what's already
   fixed (now: one full release round per book — all fixes, then one deploy) → 3 credits → 4 build-script fixes touching every book → 5 safety/legal wording → 6 sources,
   weight, SEO → 7 owner decisions.
6. **Old lists retired:** each got a "superseded, see OPEN-ITEMS" banner; they stay as evidence only.
Result: 138 open items, 1 file.

## D. How the audit was audited (self-checks)
- Every branch in every repo re-listed after merging: 0 with commits missing from `main` (`git rev-list` printed 0).
- `sites.json` validated with `json.load` after every merge (leftover conflict markers were found and fixed twice).
- Conflicts in built output were never hand-merged: the source was resolved and the site rebuilt (Decoder → v23, 492 pages).
- Live state re-generated, not copied: STATUS.md is regenerated at every session start.
- CLAUDE.md slimming checked line by line: every old line exists in CLAUDE.md or the moved rule files (one paragraph rewritten on purpose).
- Hooks tested with real input: session start (0.7 s), re-index on edit, router output, auto-git (branch pushed, merged into `main`, verified 0 commits missing).
- Claims in outside advice tested against Claude Code's docs: `.claudeignore` and `$CLAUDE_FILE_PATH` do not exist.
- What was NOT covered (stated, not hidden): the Fantasy repo; contents of claude.ai artifacts (links only); real-phone/Safari tests; owner decisions.

## E. What keeps it accurate from now on (automatic)
| Risk | Guard |
|---|---|
| Stranded branches | Every turn end pushes and merges into `main`; session start pulls `main` in; STATUS.md lists any branch with unmerged work |
| Stale live info | STATUS.md regenerated from live pages at every session start |
| Unrecorded deploys | `deploy-site` skill ends with `record-deploy.py` (deploy ID + commit into `sites.json`) |
| Lists drifting apart | Only OPEN-ITEMS; rule in CLAUDE.md and `session-wrap` skill |
| Repeating old mistakes | `deploy-site` encodes the deploy lessons; prompt router names each book's must-read and build command |
| Token waste | Book index + `book-recall`; MEMORY never read whole; path-scoped rules; quiet design hook |
