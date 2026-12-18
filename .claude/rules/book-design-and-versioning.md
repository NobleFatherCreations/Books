---
paths:
  - "library/**"
  - "design/**"
  - "content/**"
  - "instruments/**"
  - "workshop/**"
  - "scripts/seo/**"
  - "scripts/book/**"
  - "chapters.json"
  - "sites.json"
  - "docs/design-catalogue/**"
---
<!-- Moved verbatim from CLAUDE.md on 2026-12-08 to save tokens: loads only when a matching file is read or edited. Binding for every book, tool and deploy. -->

## Design standard

**PERMANENT DESIGN RULE (owner, 18 Dec 2026): any request to design, redesign, restyle, remake or visually overhaul a site, page or book starts the skill `redesign` (`.claude/skills/redesign/SKILL.md`) and moves only through `scripts/redesign/rd.py`. No page is built before the owner has picked a direction from pictures. No design is called good, done or award-level by anyone but the owner. A reported visual fault uses the fix track of the same skill. There is no house look: old notes that prescribe one are void. Why: `docs/redesign/ROOT-CAUSES.md`.**

There is no standing look for these sites. Each design comes out of its own subject through the `redesign` skill.
The catalogue in `docs/design-catalogue/` is a library to choose from (start at `INDEX-FOR-CLAUDE.md`), never a recipe.

Floors that hold for every design (these are limits, not a style):
- Self-contained: no outside requests except the Cloudflare beacon; fonts and art self-hosted; nothing stored in the browser.
- Readable: AA contrast in every theme, body text 18 px or more on phones, 44 px tap targets, no sideways scroll.
- Motion answers the reader; reduced motion is respected without stripping the page.
- Each site's own stance and safety contract (see `BOOKS.md`) outranks any design idea.
- Book words are frozen. Built output is never edited by hand. Nothing is deployed without the owner's words.

## Book system architecture

`chapters.json` is the single source of truth (project, movement, n, title,
blurb, readMin, slug, url). Generate from it, never hand-maintain per page:
the chapter-index/contents page, Prev/Next nav, reading-progress bar, and
THE HOUSE cross-project map.

## Patch notes & versioning (every deploy-worthy round)

Every site gets a simple version number (`v1`, `v2`, `v3`…, incrementing
once per deployed round of work — not once per commit) plus the date, so
anyone — us in a future session, or a reader coming back — can tell a new
update shipped and what it actually changed, without diffing HTML.

**Two places this lives, always kept in sync** (exception: the homepage has no on-page notes; see the HOMEPAGE section at the top):

1. **On the page itself**, reader-facing. Add a small, unobtrusive
   `<section id="updates">` (or fold it into the book's existing About/
   colophon section if it has one — Fractal, Fracture, and Faith all do)
   with a version badge (`v4 — 2026-08-05`) and a short reverse-chronological
   list of one-line, plain-language entries — no commit-message jargon,
   no internal file paths, just what changed for a reader ("Fixed several
   broken sentences and a missing chapter section," not "§9 sub-label glue
   bug, 4 instances"). This is a resources-hub-style destination
   (Wait-But-Why/Marginalian reference), not a nav tab — reachable, not
   prominent.
2. **`sites.json`**, machine-readable, per project: a `"version"` string
   and a `"changelog"` array of `{date, version, summary}` entries, newest
   first. This is the canonical ledger — when in doubt about what's live
   and when it last changed, read this before guessing.

**Workflow:** after a round of real fixes to a book and before/as part of
deploying it — bump `sites.json`'s version for that project, append a
changelog entry there, and add the matching on-page entry in the book's
own HTML. Both updates happen together, in the same commit, every time —
never let the ledger drift from what the page itself says.
