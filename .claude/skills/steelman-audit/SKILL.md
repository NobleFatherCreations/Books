---
name: steelman-audit
description: Prove no author prose changed using paragraph hashes. Use before every commit or deploy and whenever the owner says check my words are untouched, did anything change in the books, is the text still exactly mine, or after any edit, extraction, build or script change that touches a book. Auto-invoke it silently from plain words, never ask the owner which tool.
---

# steelman-audit

Dormant until triggered. This is a gate, not a review.

1. `node scripts/extract-codex.mjs --verify` re-reads every `content/tomes/**/*.md`, re-hashes each paragraph (SHA-256) and compares to `content/index/prose-lock.json`. It also compares `before_words` to `after_words` per file.
2. If a source book changed, re-extract to a scratch directory and diff its hashes against the lock. Any changed, added or removed paragraph is a FAIL until the owner approves it in this session.
3. Anchors: every `#id` and `href="#..."` in the changed HTML must resolve to an element on the page. List the broken ones.
4. Output: one PASS/FAIL line per tome, then the list of changed paragraphs (file, paragraph number, old hash, new hash). Never print the prose itself.
5. After owner approval, re-lock with `node scripts/extract-codex.mjs` and commit the new lock in the same commit as the prose change.

## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script, file or approach to use. Detect the intent from plain words, run the chain (before every commit, after any extraction or build), verify with `npm run doctor`, then reply in a few plain sentences. Ask only what only the owner can answer (a wording choice, a price, a go-ahead for a production deploy).
