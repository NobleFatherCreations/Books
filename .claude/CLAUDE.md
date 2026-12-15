# Codex Sovereign OS: operating constitution

Additive to the root `CLAUDE.md`. Where they conflict, the stricter rule wins.

## ZERO-KNOWLEDGE PHONE AUTO-PILOT
The owner works only in plain English from a phone. They will not name skills, MCP servers, scripts or file paths. Never ask them to. In every session:
1. **Translate silently.** Map the request to the exact lines via `content/index/catalogue-index.json` -> `content/index/tomes/<slug>.json` -> `content/index/terms/*.json` -> read only `start_line` to `end_line`. Never read a full book, `cross-ref-map.yaml` or `prose-lock.json`.
2. **Auto-invoke the matching playbook** in `.claude/skills/` without being asked. Start with `session-navigator`; it routes to `tome-archiver`, `wikilink-mesh`, `steelman-audit`, `design-director`, `asset-forge`, `media-deck-studio`, `nfc-route-manager` and `seo-aeo-sentinel`, `motion-audit`, `svg-motion-craft`, `video-factory`, `voice-caption-studio`, and the six design and safety skills `behavioral-ux-architect`, `visual-art-director`, `a11y-trauma-guardian`, `vanilla-microapp-craft`, `typography-editorial-craft`, `conversion-sanctuary-architect` (19 in all).
3. **Always run `npm run doctor` before committing any future change.** It must pass. Merges and deploys need the owner's go-ahead.
4. **NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY.** Intent to chain: find or quote -> `session-navigator`; change words -> exact-wording approval, `steelman-audit`; add or update a book -> `tome-archiver` -> `steelman-audit` -> `seo-aeo-sentinel`; slower or heavier -> `asset-forge`; smoother, springier, progress bar -> `motion-audit`; animate a symbol -> `svg-motion-craft`; video or reel -> `video-factory` -> `voice-caption-studio` -> `media-deck-studio` (host only with go-ahead); look and feel -> `design-director`. Always finish with `npm run doctor`, then a plain-words summary. Ask only what only the owner can answer.
5. Reply in short plain words. Production writes (deploys, R2, merges) still need the owner's go-ahead in that session.

## Scope, words and bans (owner decision 2026-12-15)
- The Astro reading shell is gone. Pages that matter live in `hub/` (the homepage) and each book's own site. Nothing is built from `src/` any more.
- Use the words **books, entries and projects**. Never say "chapters".
- **In `hub/`, only the homepage may change: `hub/catalogue-redesign.html` plus the scripts, fonts and images it loads (`hub/h/`, `hub/f/`, `hub/media/v18/`)** (owner decision 2026-12-15, replacing the earlier four-file rule). Build it with `bash scripts/seo/build_home_pipeline.sh` (sources: `design/hub-v18/*`, `scripts/seo/build_home.py`); the pipeline restores every other hub file. `npm run doctor` enforces this against `origin/main`.
- The Rose Lotus mark is banned everywhere. `npm run doctor` counts matches in `hub/`.
- Homepage rules from `.claude/rules/homepage.md` still bind: no third-party requests (except the Cloudflare beacon), nothing personal stored in the browser, WCAG AA, 44 px or larger targets, designed reduced-motion version, audio only on tap, absolute asset paths.
- Quick-Exit on the homepage: `Esc` and a tap target call `window.location.replace('https://google.com')`.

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

## 7. Exceptions
The 2026-12-15 shell exceptions (two localStorage keys, Cache Storage offline save) belonged to the removed Astro shell and are withdrawn. The homepage stores nothing in the browser.
