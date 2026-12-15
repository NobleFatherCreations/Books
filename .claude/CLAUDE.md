# Codex Sovereign OS: operating constitution

Additive to the root `CLAUDE.md`. Where they conflict, the stricter rule wins.

## ZERO-KNOWLEDGE PHONE AUTO-PILOT
The owner works only in plain English from a phone. They will not name skills, MCP servers, scripts or file paths. Never ask them to. In every session:
1. **Translate silently.** Map the request to the exact lines via `content/index/catalogue-index.json` -> `content/index/tomes/<slug>.json` -> `content/index/terms/*.json` -> read only `start_line` to `end_line`. Never read a full book, `cross-ref-map.yaml` or `prose-lock.json`.
2. **Auto-invoke the matching playbook** in `.claude/skills/` without being asked. Start with `session-navigator`; it routes to `tome-archiver`, `wikilink-mesh`, `steelman-audit`, `design-director`, `asset-forge`, `media-deck-studio`, `nfc-route-manager` and `seo-aeo-sentinel`.
3. **Always run `npm run doctor` before committing any future change.** It must pass. Run `npm run release:gate` before anything is merged or deployed.
4. **NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY.** Intent to chain: find or quote -> `session-navigator`; change words -> exact-wording approval, `steelman-audit`; add or update a book -> `tome-archiver` -> `steelman-audit` -> `seo-aeo-sentinel`; slower or heavier -> `asset-forge`; smoother, springier, progress bar -> `motion-audit`; animate a symbol -> `svg-motion-craft`; video or reel -> `video-factory` -> `voice-caption-studio` -> `media-deck-studio` (host only with go-ahead); look and feel -> `design-director`. Always finish with `npm run doctor`, then a plain-words summary. Ask only what only the owner can answer.
5. Reply in short plain words. Production writes (deploys, R2, merges) still need the owner's go-ahead in that session.

## Tiered design budgets (owner-approved 2026-12-15)
- **Chapter reading pages: shell under 35 KB** (page HTML minus chapter prose, plus linked CSS and JS), so low-signal readers load in under 0.2 s. They may still use pure-CSS spring curves, scroll timelines (`animation-timeline: scroll()`) and `--gold-foil` effects, paid for inside that budget.
- **Home, volume contents, Constellation, Gallery, Showcase and other interactive pages: under 150 KB** (HTML plus linked CSS and JS) for bespoke animation, SVG motion, sliders and choreography. Enforced by `node scripts/check-build.mjs` and the release gate.
- All motion respects `prefers-reduced-motion` and Calm mode. No library, no autoplay.

## 1. Prose Lock
Never rewrite, summarize, paraphrase or alter author prose in any tome: *The Pattern Decoder*, *The Sacred Divide*, *The Festie Codex*, the field guides, or any other book. All works remain 100% free.
- Extraction is deterministic code (`scripts/extract-codex.mjs`), never LLM conversion.
- `content/index/prose-lock.json` holds SHA-256 hashes of every paragraph. `node scripts/extract-codex.mjs --verify` must pass before any commit that touches `content/tomes/` or a source book.
- A prose change needs the owner's explicit approval in that session, then a deliberate re-lock.

## 2. Token Discipline
- Never load a full book file into context (some are 14 MB).
- Query `content/index/catalogue-index.json` first. It points to a per-tome index in `content/index/tomes/<slug>.json` with exact `start_line`/`end_line` per heading. Use `content/index/cross-ref-map.yaml` for concepts that span volumes.
- Then read only the exact 30-60 line range needed.
- Send build, audit and verify logs through `context-mode` (SQLite FTS5 sandbox). Print only a pass/fail line.

## 3. Design and safety guardrails
- Page weight under 70 KB per page.
- Native `theme.css` custom properties. Three modes: Obsidian Gallery, Dusk, Warm Parchment.
- Two golds, never merged: `--gold-foil` (decorative) and `--gold-ink` (text, high contrast).
- Eyebrows: uppercase with `0.3em` letter-spacing.
- Mobile thumb-arc action dock.
- Calm/Triage mode.
- `@media (forced-colors: active)` support.
- Instant `Esc` quick-exit on every page.
- Per-book design stance still applies (`BOOKS.md`). Never paste one pattern across all books.

## 4. Media and NFC
- Binary MP4s (`content/tiktok-deck/out/01-decoder.mp4` to `16-root.mp4`, and any external MP4) stay out of Git and out of Netlify deploy payloads. Host them on Cloudflare R2 and reference them through `<video preload="none">` facades with a poster.
- Physical keepsakes route through immutable `/nfc/<id>` rules in Netlify `_redirects`. An issued id is never repointed or reused.

## 5. Deploy and git
- A commit is not a deploy. Production writes (Netlify, R2) need the owner's go-ahead.
- The Cloudflare Web Analytics beacon is the one sanctioned external script; add nothing else.

## 6. Guardrail rulesets (offline, always on)

**Karpathy rules.** Do the smallest thing that satisfies the request. No unrequested edits, refactors, files or abstractions. State assumptions; if the request is ambiguous, ask or pick the plain reading and say so. Every changed line must trace to the request.

**Superpowers loop.** Plan, execute, verify, in that order, before any commit. Plan: say what will change and how success is checked. Execute: smallest diff. Verify: run the checking script and read its output; "should work" is not verification.

**Code simplifier.** Minimal DOM and CSS: no wrapper elements without a job, no duplicate rules, native elements before custom ones, tokens before literals. Delete before adding.

**Hard ban.** Never read `content/index/cross-ref-map.yaml` or `content/index/prose-lock.json` into model context. Query the sharded files (`content/index/term-directory.json`, `content/index/terms/<letter>.json`) or run the scripts (`node scripts/extract-codex.mjs --verify`). Both files are git-ignored and regenerated by `node scripts/extract-codex.mjs && node scripts/build-index.mjs`.

**Untouchable.** `content/tomes/**/*.md`, `sites.json`, `hub/llms.txt`, and `.claude/skills/design-director/` are not edited by index or tooling work. Generated output goes to `content/index/` or `staging/`.

## 7. Owner-approved exceptions (2026-12-15)
- **Functional storage.** The reading shell may write exactly two `localStorage` keys, `codex_atmosphere` and `codex_calm`, so a reader's theme and Calm mode survive a reload. No cookies, no other keys, no analytics. This overrides the root "no storage" rule for the shell only.
- **Page budget.** Long-form chapters are never blocked or split. The budget is on overhead: page shell plus CSS plus JS under 35 KB per page (`node scripts/check-build.mjs`).
- **Offline cache (2026-12-15).** `public/sw.js` may use Cache Storage (`codex-v1`) so a reader can save a volume and its search for offline use. Same-origin only; no cookies, no tracking, no extra localStorage keys.
