---
name: tome-archiver
description: Add, extract, re-extract or index a book or chapter into content/tomes with its frontmatter, then refresh llms.txt and the sitemap. Use whenever the owner says add this book, import this chapter, update the text of a book, re-index the library, or pull a new draft into the site, even without naming any tool.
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
