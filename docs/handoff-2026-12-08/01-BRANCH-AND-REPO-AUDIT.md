# 01 — Every branch, repo and session: what it held, where it went (audited 2026-12-08)

Method: `git fetch --unshallow`; for every remote branch, `git rev-list HEAD..branch` (commits not in the working branch)
and `git cherry` (patch-equivalent check); merge or archive; then all session records (`list_sessions` + `get_session` →
which branch each session pushed to) and every Netlify site (`get-projects` / `get-project`).

## A. Books repo — 19 branches → all merged into `claude/hopeful-brahmagupta-yzhqr6` and `main` (created 8 Dec)

| Branch | Date | Unmerged commits before today | What it held | Outcome |
|---|---|---|---|---|
| zealous-hopper-g8rq5d | 6 Dec | 8 | **Decoder v21/v22 credits (LIVE)**, attribution register (367 credits), credit audit of every book + `scripts/credit-scan.py` | Merged. Decoder source conflicts resolved by keeping both lines; rebuilt as v23. |
| intelligent-turing-9z46ea | 23 Nov | 2 | llms.txt links on every Decoder page (was live 23 Nov, deploy 6b03aef7, then overwritten 6 Dec) | Merged into source; in v23 build. |
| modest-keller-vgex1c | 23 Nov | 2 | **Homepage "Who made this" + /about (LIVE since 23 Nov)** | Merged. Hub now MATCHES live. |
| gracious-pasteur-f8krpy | 21 Nov | 62 | Fractal² Corporate chains (LIVE at fractal2-corporate.netlify.app), design records | Merged. |
| tiktok-book-slides-video-djke2l | 20 Nov | 14 | TikTok deck, covers registry `content/covers/covers.json`, Suno lyrics, about-the-author rewrite | Merged. Session ended on weekly limit; `unpushed_work: false`. |
| brave-dirac-hnc525 | 13 Nov | 9 | Fractal² composites v3 drafts, Universal edition 3, "Five machines, one school" | Merged. **Drafts for owner review, not built.** |
| peaceful-planck-k0df08 | 10 Nov | 1 | Brief for next Fractal² sectors | Merged. |
| sacred-divide-v5-redesign | 27 Oct | 3 | Sacred Divide v5 release record | Merged as superseded (v6 built on it, deployed 9 Nov). |
| friendly-albattani-j667ry | 27 Oct | 2 | Decoder v15 memory + architecture doc | Merged. |
| kind-cerf-iifm70 | 22 Oct | 2 | find-skills guidance in CLAUDE.md/MEMORY | Merged. |
| hopeful-brahmagupta (this), nice-ride, optimistic-clarke, sleepy-maxwell, great-keller, fervent-cori, wookbook-castings-consolidate, faith-project-abdurahman-review, cold-open-md-relink | — | 0 | already contained | — |

**Branch deletion is NOT recommended.** A session started from a branch that later disappears cannot reopen
(the owner's screenshot: "The branch this session was based on no longer exists" — that session was started from
`Books:main`, which had been removed; recreating `main` today fixes it). Leave old branches; they cost nothing.

## B. Wookbook repo (old home of the books, before the 31 Aug reorganisation; used until 27 Oct)
| Branch | Unmerged vs its main | What it held | Outcome |
|---|---|---|---|
| main | — | Decoder v9–v15 history (Oct), fleet sync | Decoder work was mirrored into Books in Oct. **96 files never reached Books** (55 Festie Codex writing packets, `verify-deployed.mjs`, `verify-live.mjs`, `snapshot.mjs`, `verify-assets.mjs`, prose extracts for 5 books, build-index/extract scripts, Wookbook's own MEMORY/BOOKS/sites.json/CLAUDE.md as of 27 Oct, `festie-codex-full.html`). **Imported to `archive/from-wookbook-main-2026-10-27/`** (nothing overwritten). |
| impeccable-skill-setup-e7tlwl | 16 | July "standalone" redesigns of 11 volumes (catalogue, divide, festival, fractal, fracture, playground, portals, reaction map, root, seals, sovereign), taste-skill | Not merged (old design exploration, superseded by later designs). Still on GitHub if wanted. |
| continue-jxslgw | 6 | Aug THE HOUSE nav rollout, playbook/music live snapshots | Superseded (nav regenerated since). |
| kind-cerf-iifm70 | 2 | find-skills guidance | Same change exists in Books. |
| others (5) | 0 | — | — |
Recommendation: **archive Wookbook on GitHub (read-only)** so no session writes there by mistake.

## C. Castings repo
- `main` is **byte-identical** to Books `workshop/casting/` (2,157 files; only `.claude/settings.json` and `.mcp.json` differ). A pure duplicate.
- `funny-volta-sh9j9k` (7 Nov): Viktoryia review video (2:45 MP4, 32 MB) + `render.py`. A deliverable, not a site. Left there.
- Recommendation: **archive Castings (read-only)**; Books is the source for The Casting.

## D. Fantasy repo — out of scope (novel). Not audited.

## E. Sessions whose work is NOT in any repo
| Session | What | Risk |
|---|---|---|
| Noble Codex handoff (7–8 Dec) | Noble Codex hub, 606 beings, deployed to `rosepantheon` and `noble-codex-hub`; branch `claude/bold-thompson-gz2j1z` was **never pushed** to any repo | **Source exists only in the owner's zip and that session's temporary container.** Give it its own repo before the container is reclaimed. |
| Claude.ai artifacts (frames) | Sacred Divide Layouts, Sacred Divide Long Reads, The Map Hub, Sector Blueprint, Combo Library, Corporate & Consulting | Design references live on claude.ai only. Links in 05-REFERENCES.md. |
| Wookbook/Castings consolidation (Aug–Nov) | Last message: "say the word to deploy v8 live" (Festie Codex appendices/colophon, Sept) | Superseded: wook is at v15 and live = repo. Session cannot reopen (base branch was gone; fixed by recreating `main`). |

## F. Blocked sessions still waiting on an owner answer (book-related)
- "Pattern decoder source links" (6 Dec): start credits with Fractal/Fractal²/Sacred Divide templates + "coercive control"? → now Plan step 3 in OPEN-ITEMS.
- "MCP and skills setup" (23 Nov): "Does Discreet mode change the tab title to 'Reading'?" → owner decision (OPEN-ITEMS).
- "Launch sequential thinking… design director" (13 Nov): "say when ready to resume the Universal rebuild" → Fractal² line in OPEN-ITEMS.
