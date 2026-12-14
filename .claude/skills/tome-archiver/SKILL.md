---
name: tome-archiver
description: Archive or re-archive a book/tome into /content/tomes/<tome-slug>/ with the standard YAML frontmatter, then refresh llms.txt and sitemap.xml. Use when adding a tome or chapter, or when asked to archive, extract or index a book.
---

# tome-archiver

Dormant until triggered. Never convert prose by hand or with an LLM.

1. Add or edit the tome entry in `scripts/extract-codex.mjs` (`TOMES`: slug, title, source dir or file, ordering).
2. Run `node scripts/extract-codex.mjs`. It writes `content/tomes/<tome-slug>/NN-<slug>.md`.
3. Every file must carry this frontmatter and nothing else above the body:
   `tome`, `roman_numeral`, `chapter`, `title`, `slug`, `source_html`, `word_count`, `key_concepts`, `media_cue`.
4. The run must report `source_word_count === extracted_word_count` for every file. Any edge-case tag lands in `content/index/audit-exceptions.json`. Read it, do not ignore it.
5. `node scripts/build-index.mjs` regenerates the catalogue, the cross-ref map, `llms.txt`.
6. Add each new chapter URL to `sitemap.xml` for that project. Take URLs from `sites.json`; never invent paths.
7. Commit `content/`, `llms*.txt` and the sitemap together.
