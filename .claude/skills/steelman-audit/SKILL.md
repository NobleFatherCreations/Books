---
name: steelman-audit
description: Verbatim prose audit. Proves before_words === after_words using paragraph hashes in prose-lock.json, checks broken anchors, and fails if any prose changed without explicit approval. Use before every commit or deploy that touches a book, a tome, or the build scripts.
---

# steelman-audit

Dormant until triggered. This is a gate, not a review.

1. `node scripts/extract-codex.mjs --verify` re-reads every `content/tomes/**/*.md`, re-hashes each paragraph (SHA-256) and compares to `content/index/prose-lock.json`. It also compares `before_words` to `after_words` per file.
2. If a source book changed, re-extract to a scratch directory and diff its hashes against the lock. Any changed, added or removed paragraph is a FAIL until the owner approves it in this session.
3. Anchors: every `#id` and `href="#..."` in the changed HTML must resolve to an element on the page. List the broken ones.
4. Output: one PASS/FAIL line per tome, then the list of changed paragraphs (file, paragraph number, old hash, new hash). Never print the prose itself.
5. After owner approval, re-lock with `node scripts/extract-codex.mjs` and commit the new lock in the same commit as the prose change.
