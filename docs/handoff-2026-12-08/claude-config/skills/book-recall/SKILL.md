---
name: book-recall
description: Find any detail in the Noble Father Creations books, their sources, and the project notes without opening whole files. Use before reading a book page, a content/ source, MEMORY.md, BOOKS.md or a docs/ handoff to answer "where does X appear", "what does book Y say about Z", "who is credited for term T", "which file and line do I edit", or "what did an earlier session decide about W".
allowed-tools: Bash(python3 scripts/lib_query.py:*), Bash(python3 scripts/lib_index.py:*)
---

# Book recall: ask the index, then open only the window you need

All books (built pages), their sources (with line numbers), and every note (MEMORY.md, BOOKS.md, CLAUDE.md, docs/**)
are in one SQLite FTS5 index, `.cache/library.db` (git-ignored). A session-start hook refreshes it in the background; a
PostToolUse hook re-indexes any .md/.html file you edit. If it is missing: `python3 scripts/lib_index.py` (~2 min).

| Need | Command |
|---|---|
| Passages about a topic | `python3 scripts/lib_query.py "trauma bond"` (add `--book longafter,scale`, `-n 15`, `--phrase`) |
| What a past session decided or found | `python3 scripts/lib_query.py "decoder count 335" --kind notes` |
| Which books use a term, how often | `python3 scripts/lib_query.py --where "coercive control"` |
| A Decoder tactic: credit, aliases, spread | `python3 scripts/lib_query.py --concept DARVO` |
| Where to edit (source file:LINE) | `python3 scripts/lib_query.py --edit "safety plan" --book longafter-v2` |
| Book slugs and sizes | `python3 scripts/lib_query.py --stats` |
| FTS5 syntax | `--raw 'gaslight* NEAR/5 court'`, `'"exact phrase" NOT decoder'` |

Rules
1. Query first. Then `Read` with `offset`/`limit` around the line given (about 40 lines), never the whole file.
   MEMORY.md is ~110k tokens: never read it whole; query `--kind notes` or `tail -n 80 MEMORY.md`.
2. `kind=book` is the BUILT page (what readers see). Edit its source, never built output: `--edit` gives the source;
   if none, the page is generated from code or data (see `docs/handoff-2026-12-08/04-REFERENCES.md`).
3. The index says what the REPO holds, not what is LIVE. Live state comes only from `docs/STATUS.md`
   (`python3 scripts/live-status.py`).
4. Notes are dated snapshots. Where a note disagrees with STATUS.md or OPEN-ITEMS.md, those win.
5. A zero result can mean a different word: retry with a synonym, a stem (`gaslight*`), or `--concept` (which adds aliases).
