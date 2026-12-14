---
name: wikilink-mesh
description: Resolve [[concept]] and [[tactic-id]] wikilinks against content/index/registry.yaml, detect where Pattern Decoder, Sacred Divide and Rose Lotus material intersect, and update cross-ref-map.yaml. Use when linking concepts across volumes or checking for broken wikilinks.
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
