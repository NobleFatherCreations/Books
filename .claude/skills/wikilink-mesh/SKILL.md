---
name: wikilink-mesh
description: Link ideas across volumes and find where the Pattern Decoder, Sacred Divide and Rose Lotus material overlap. Use whenever the owner asks where else a concept appears, which books mention something, to connect or cross-reference chapters, or to check for broken links between books.
---

# wikilink-mesh

Dormant until triggered. Read pointers, not books.

1. Resolve each `[[x]]` against `content/index/registry.yaml` (ids, names, aliases). Match on id first, then exact name, then alias. Never fuzzy-match silently; list unresolved links.
2. Write links in new notes only. Never insert wikilinks into author prose in `content/tomes/` or the source HTML.
3. Intersections to surface in `content/index/cross-ref-map.yaml`:
   - *Pattern Decoder*: tactic ids and names.
   - *The Sacred Divide*: tradition entries that use the same tactic.
   - *Rose Lotus*: the author's works and pages named in `sites.json`. Derive them from `sites.json`; do not guess membership.
4. Each mapping is a `file:line` pointer. Regenerate with `node scripts/build-index.mjs`; do not hand-edit the generated file.
5. Report: resolved count, unresolved ids, new cross-volume intersections.
