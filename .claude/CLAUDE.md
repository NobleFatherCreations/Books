# Codex Sovereign OS: operating constitution

Additive to the root `CLAUDE.md`. Where they conflict, the stricter rule wins.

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
