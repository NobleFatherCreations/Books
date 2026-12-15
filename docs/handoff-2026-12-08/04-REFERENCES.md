# 04 — Where things are

## Single sources of truth
| What | Where |
|---|---|
| Rules | `CLAUDE.md` |
| Work list + plan | `docs/OPEN-ITEMS.md` |
| What is live | `docs/STATUS.md` (run `scripts/live-status.py`), `docs/LIVE-LINEAGE.md` (`scripts/live-lineage.py`), `status/netlify-current.json` |
| Versions, changelogs, deploys | `sites.json` (deploys via `scripts/record-deploy.py`) |
| Shared facts (counts, titles) | `site_manifest.json`, `scripts/nf-catalogue.py`; check with `scripts/manifest-check.py` |
| Chapters | `chapters.json` |
| History | `MEMORY.md` (dated log), `BOOKS.md` (what's in each book), `docs/PROJECT-MASTER.md` |
| Owner taste and answers | `content/design/OWNER-TASTE.md` |

## Per-book build entry points
- The Weighing: `SKIN=v8 python3 scripts/seo/build_scale_v2.py`; text gate `design/scale-v7/text-check.py`; guards `design/scale-v8/book/check-v8.mjs`; handoff `docs/HANDOFF-WEIGHING-2026-11-24.md`, audit `docs/AUDIT-WEIGHING-2026-11-24.md`.
- The Long After: `scripts/longafter-pipeline.sh`; `docs/HANDOFF-LONGAFTER-FINISH.md`.
- Silence, Repair, At Will, Slow Take, Loop: `scripts/seo/build_jsbook.py`.
- Pattern Decoder: `docs/DECODER-V21-PLAN.md` (rebuild order), `design/build-decoder-v15.py`, `scripts/decoder-verify.js`, `docs/DECODER-BLUEPRINT.md`, `docs/DECODER-CODEX.md`.
- Homepage: `scripts/seo/build_hub.py` / `build_home.py`, then `build_site.py`.
- Fractal / Fractal²: `docs/FRACTAL-DIGEST.md`, `content/fractal2/design/FAILURE-LOG.md`.
- Festie Bible: `scripts/festie-build.py`. Root: `scripts/build-root-sitemap.py`. Music: `scripts/build-music.py`.

## Credits and sources
- `docs/CREDIT-AUDIT-REPORT.md`, `docs/CREDIT-SCAN.md`, `docs/credit-scan.json`, `scripts/credit-scan.py`
- Decoder credits: `content/decoder-v20/attributions.tsv`, `docs/DECODER-ATTRIBUTION-AUDIT.md`
- Weighing: `content/scale-v2/review/CITATIONS-AUDIT.md`, `/scale/sources`

## Older audits (superseded for work items; kept as evidence)
`docs/MASTER-BOOK-AUDIT-2026-12-07.md`, `docs/handoff-2026-11-23/03-STILL-TO-DO.md`, NFC Field Guide (owner upload), `docs/AI-QUICKSTART.md` (live state may be stale).

## Off-repo items
- Claude.ai artifacts: Sacred Divide Layouts https://claude.ai/artifact/LUWBfiqEKJV9jEQzt4arit · Sacred Divide Long Reads https://claude.ai/artifact/DWiSPuFXrGZ27wfDoCKYvc · The Map Hub https://claude.ai/artifact/B5b6iuid1iT3dMTEyezq8H · Sector Blueprint https://claude.ai/artifact/Ers5zAvSybgXV7biZnVrnz · Combo Library https://claude.ai/artifact/RsaNbbt8KGQ8zumwEmJWWn · Corporate & Consulting · Fractal² https://claude.ai/artifact/NYTe9sGFDCT4gXi7nYkN2c
- Viktoryia review video: Castings repo, branch `claude/funny-volta-sh9j9k`.
- Wookbook July standalone redesigns: Wookbook, branch `claude/impeccable-skill-setup-e7tlwl`.
- Noble Codex: owner's zip + `rosepantheon` / `noble-codex-hub` Netlify sites (no repo yet).
