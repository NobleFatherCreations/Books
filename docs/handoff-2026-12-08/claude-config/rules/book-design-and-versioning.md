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

**Designing a book? Read `docs/design-catalogue/13-html-books-playbook.md` first (binding).** **Designing anything visual? Run the `/design-director` skill** (process in `docs/design-catalogue/PROMPT-MASTER.md`; rules in `07-choosing-and-combining.md`; automated gates in `scripts/design-gates.mjs`). **Choosing a look?** Use `docs/design-catalogue/` (master list of styles, brands, type, colour, motion, navigation, techniques, safety and accessibility, with a selection method). Choose from it by ID, record the choices, and screenshot-review before scaling.

Target: press.stripe.com (typography + a title/cover moment per book),
aeon.co (reading-progress bar, ~60–70 char measure), waitbutwhy.com /
The Marginalian (a real chapter-index page, a resources hub). Confirm/replace
these references with the user's own if named later.

Rules: generous whitespace, max 2 fonts with a dramatic scale, one restrained
accent only, strict 8px spacing grid, subtle micro-interactions (0.2–0.3s
hover/scroll easing). Iterate in passes — structure, type, space, motion,
then a self-critique pass ("what would a $100k agency art director cut?").
Preserve the dark theme, MOVEMENT labels, numbered chapter cards, and THE
HOUSE tab across every book.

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
