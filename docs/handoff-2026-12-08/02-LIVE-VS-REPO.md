# 02 — Live vs repo vs Netlify, site by site (checked 2026-12-08)

Three independent sources, cross-checked:
1. **Netlify** (MCP `get-project` → current deploy id; the first 8 hex digits of a deploy id are its Unix time).
2. **Byte check** of every built page against the live site (`scripts/live-status.py` → `docs/STATUS.md`).
3. **Lineage**: which commit in all of git history the live cover page matches (`scripts/live-lineage.py` → `docs/LIVE-LINEAGE.md`).

| Site | Repo vs live (pages differ) | Live deploy (Netlify) | Ledger version | Live cover page = which commit |
|---|---|---|---|---|
| hub | MATCH 0/1 | 2026-11-23 `6b03e3e761` | v19 | MATCH (live = HEAD)  |
| playbook | DRIFT 493/493 | 2026-12-06 `6b14b86c5e` | v22 | live = 2026-12-06 47384eeaa "Decoder v22: a person named on every credit, 'Name given by the Patter" — 6 later commit(s) on HEAD changed it |
| shadowroot | DRIFT 1/1 | 2026-09-01 `6a9737be38` | v2 | live = 2026-09-01 43a255e79 "Sync repo to match live for the 9 older projects that had drifted" — 3 later commit(s) on HEAD changed it |
| feminine | MATCH 0/48 | 2026-11-23 `6b03b6deae` | v6 | MATCH (live = HEAD)  |
| children | MATCH 0/37 | 2026-11-23 `6b03b6ea22` | v6 | MATCH (live = HEAD)  |
| wook | MATCH 0/66 | 2026-11-23 `6b03b71fcb` | v15 | MATCH (live = HEAD)  |
| fractal | DRIFT 20/56 | 2026-11-23 `6b03b7368c` | v4 | MATCH (live = HEAD)  |
| fracture | MATCH 0/15 | 2026-11-23 `6b03b74224` | v6 | MATCH (live = HEAD)  |
| loop | DRIFT 48/49 | 2026-11-21 `6b020556dd` | v4 | MATCH (live = HEAD)  |
| scale | MATCH 0/73 | 2026-12-07 `6b16ac8096` | v5.6 | MATCH (live = HEAD)  |
| faith | DRIFT 35/35 | 2026-11-09 `6af11c0223` | v6 | live = 2026-11-08 ae779b088 "The Sacred Divide v6 (built, not deployed): search and share tags, str" — 2 later commit(s) on HEAD changed it |
| music | DRIFT 1/1 | 2026-11-21 `6b01a8f340` | v5 | live = 2026-09-01 43a255e79 "Sync repo to match live for the 9 older projects that had drifted" — 3 later commit(s) on HEAD changed it |
| festival | DRIFT 293/293 | 2026-11-09 `6af11b8a64` | v11 | live = 2026-11-08 33a7b5fb5 "Free wins: IndexNow key file + post-deploy ping script; every chapter/" — 2 later commit(s) on HEAD changed it |
| longafter | MATCH 0/102 | 2026-11-23 `6b0461fd63` | v6 | MATCH (live = HEAD)  |
| silence | DRIFT 48/48 | 2026-11-21 `6b020540d5` | v4 | live = 2026-11-21 1269ada6e "Book pages: new covers, full seal menu everywhere, no-analytics line r" — 1 later commit(s) on HEAD changed it |
| atwill | DRIFT 49/49 | 2026-11-21 `6b0205409e` | v4 | live = 2026-11-21 1269ada6e "Book pages: new covers, full seal menu everywhere, no-analytics line r" — 1 later commit(s) on HEAD changed it |
| repair | DRIFT 50/50 | 2026-11-21 `6b0205404c` | v4 | live = 2026-11-21 1269ada6e "Book pages: new covers, full seal menu everywhere, no-analytics line r" — 1 later commit(s) on HEAD changed it |
| slowtake | DRIFT 47/47 | 2026-11-21 `6b02055655` | v4 | live = 2026-11-21 1269ada6e "Book pages: new covers, full seal menu everywhere, no-analytics line r" — 1 later commit(s) on HEAD changed it |
| fractal-entertainment | DOWN 173/173 | 2026-11-12 `6af58fe7d4` | v1 | NO MATCH in any commit — live came from outside this repo or a branch never pushed |
| the-shop | DRIFT 1/1 | 2026-09-04 `6a9b3aa355` | – | live = 2026-09-04 53d6d3635 "Make the NFC guide easy to find: top of the hub, THE HOUSE drawer, dir" — 2 later commit(s) on HEAD changed it |
| the-press | DRIFT 1/1 | 2026-09-04 `6a9b3abaef` | – | live = 2026-09-04 53d6d3635 "Make the NFC guide easy to find: top of the hub, THE HOUSE drawer, dir" — 2 later commit(s) on HEAD changed it |
| the-casting | MATCH 0/426 | 2026-08-16 `6a81059fea` | – | MATCH (live = HEAD)  |
| how-to-program-nfc-tags | DRIFT 2/2 | 2026-09-04 `6a9b3a8bec` | – | live = 2026-09-04 53d6d3635 "Make the NFC guide easy to find: top of the hub, THE HOUSE drawer, dir" — 3 later commit(s) on HEAD changed it |

## How to read it
- **MATCH**: live = repo HEAD. Nothing waiting.
- **DRIFT, live = older commit, N later commits**: the repo has unshipped work for that site. Nothing reverted; live is simply behind. All of these are the 8 and 23 November rounds that never shipped (counts 310→335, 349/25→335/34, menu labels, meta, "In plain words", licence lines).
- **Fractal DRIFT 20/56 with cover MATCH**: 20 inner pages changed after the 23 Nov deploy (Decoder back-links). Diff before deploying.
- **Loop DRIFT 48/49 with cover MATCH**: 48 chapter pages carry the later menu-count change.
- **Pattern Decoder**: live v22 (6 Dec, from the zealous-hopper branch). HEAD has v23 = v22 credits + the 23 Nov deeper pages, routes, share cards and llms links that the 6 Dec deploy had silently replaced. **This is the one real "reverted on live" case found**: the 23 Nov Decoder deploy (6b03cf36…, share cards) was overwritten on 6 Dec by a build that did not contain it.
- **Listening Room**: Netlify deploy 21 Nov but page = 1 Sept commit. Not a revert: v5 uploaded the 176 songs only; the page was left unchanged on purpose (ledger says so).
- **fractal-entertainment**: `/fractal/entertainment` returns 404 through the domain; the Netlify site (12 Nov) serves content that matches no commit (built from a path the registry does not point to). Decide: wire the built Fractal² entertainment, or remove the route.

## Netlify sites NOT in `sites.json` (unrecorded)
| Netlify site | Last deploy | What it is | Source in a repo? |
|---|---|---|---|
| `rosepantheon` | 2026-11-24 | Noble Codex (personal spiritual guide; hub) | **No.** Only in the owner's zip and a session container. At risk. |
| `noble-codex-hub` | 2026-12-08 | Noble Codex hub (new) | **No.** Same. |
| `fractal2-corporate` | 2026-11-21 | Fractal² Corporate chains | Yes: Books (gracious-pasteur, now merged). Not on the domain. |
| `noble-nfc-guide` | 2026-09-04 | The NFC guide's own Netlify site behind `/nfc` | Yes (`workshop/nfcguide`). Registry names it only by URL. |
| `noble-nfc-tour`, `nfchq` | Jul 2026 | Older NFC sites | No repoPath (confirmed in sites.json notes). |
| `shaeroselotus`, `noblereactionmap` | Jul/Sep 2026 | Personal site; Reaction Map | No repoPath / `other/` |

Deploy ids with no ledger id (ledger has only a date): hub, music, Root, Portals, Seals, NFC guide, Casting, fractal-entertainment. `scripts/record-deploy.py` fixes this from now on.
