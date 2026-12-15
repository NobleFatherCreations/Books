# READ ME FIRST — owner's step-by-step (8 Dec 2026)

## What this zip is
Everything about Noble Father Creations in one place: what is live, what is broken, what was lost and recovered, every
lesson learned, the one fix list with the plan, and the automatic system that keeps it all current.
The same files are in the repo at `docs/handoff-2026-12-08/` (branch `main`).

## Do these once (10 minutes, only you can)
1. **Make `main` the default branch.** github.com/NobleFatherCreations/Books → Settings → General → "Default branch"
   → click the ⇄ arrows → choose `main` → Update → confirm.
2. **Archive the two old repos** so nothing writes there by mistake: open Wookbook → Settings → scroll to the bottom →
   "Archive this repository". Same for Castings. (Everything in them is already in Books.)
3. **Save the Noble Codex.** Its source is in no repo. Either create a new empty repo for it on GitHub, or tell Claude
   "put Noble Codex in Books under library/noblecodex" and upload your zip.
4. Optional: your wife: Books → Settings → Collaborators → Add people → her GitHub name. She then connects GitHub in her
   own claude.ai and installs the Claude GitHub App on the repo.

## Every time you work (what to type)
1. Start a new Claude Code session on **NobleFatherCreations/Books, branch `main`**.
2. First message:
   > Read docs/handoff-2026-12-08/00-START-HERE.md and docs/OPEN-ITEMS.md. Work the plan from the first open step.
3. Say what you want in plain words ("fix the credits in The Weighing", "deploy the decoder", "wrap up").
   Claude automatically: pulls the newest work, checks every live site, looks things up in the book index, gets a
   routing card for the book you named, saves to GitHub and merges into `main` at the end of every reply.
4. **Deploys only happen when you say "deploy <site name>"** (homepage: "deploy the homepage"), and Claude asks again
   before the deploy command runs.
5. When finished, say **"wrap up"**.

## Tips that save tokens
- Turn off connectors a task doesn't need (connector menu at the start: Gmail, Suno, Artlist, Ubersuggest…). Keep Netlify on for deploys.
- One book per session; type `/clear` between unrelated tasks.

## Files (read in this order)
| File | What |
|---|---|
| `README-FIRST.md` | This page |
| `00-START-HERE.md` | For Claude: routine, which skills/tools per step, binding rules |
| `FINAL-FIX-PLAN.md` | **Every fix, per book, in order (read this)** |
| `OPEN-ITEMS.md` | **The working fix ledger** (138 open items, steps 1–7, per-site sections) |
| `05-HOW-THIS-WAS-BUILT.md` | How everything was gathered, merged, and audited |
| `TOKEN-AND-RECALL-SYSTEM.md` | What runs automatically, token savings, verdicts on the outside advice |
| `01-BRANCH-AND-REPO-AUDIT.md` | Every branch, repo, session: what it held, where it went |
| `02-LIVE-VS-REPO.md`, `STATUS.md`, `LIVE-LINEAGE.md` | Live state on 8 Dec (snapshots; regenerated automatically each session) |
| `03-LESSONS-LEARNED.md` | Every mistake that cost time, as rules |
| `BOOK-FLOW-V4.md` | **The expansion architecture** for remakes and expansions (Long After + Weighing combined) and the remake order |
| `04-REFERENCES.md` | Where everything lives |
| `scripts/`, `claude-config/` | Copies of the tools, skills, hooks and settings (the live copies are in the repo) |
