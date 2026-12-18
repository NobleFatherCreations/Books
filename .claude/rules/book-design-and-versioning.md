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

**PERMANENT DESIGN RULE (owner, 18 Dec 2026): Any request to design, redesign, restyle, remake or visually overhaul any site, page or book MUST immediately invoke the `redesign` skill (`.claude/skills/redesign/SKILL.md`) and advance strictly through `scripts/redesign/rd.py`. Never improvise, never skip steps, and never build past hero mock-ups or polish without owner approval. At a HUMAN GATE, send the pictures and end the turn. No design is called good, done or award-level by anyone but the owner. A reported visual fault uses the fix track of the same skill. There is no house look: older notes that prescribe one are void. Standards and taste: `content/design/OWNER-TASTE.md`. Why: `docs/redesign/ROOT-CAUSES.md`.**

There is no standing look. Each design comes out of its own subject through the `redesign` skill. The catalogue in
`docs/design-catalogue/` is a library to choose from (start at `INDEX-FOR-CLAUDE.md`; benchmarks in `TOP-100-BENCHMARKS.md`), never a recipe.

### The four permanent standards (owner, 18 Dec 2026; apply to every book and project)

1. **Local high-craft typography.** A literary display serif, a precise monospace for annotations and an effortless reading face, chosen per project to contrast. All self-hosted. Sizes come from a modular scale written as `clamp()` and derived by arithmetic, not guessed.
2. **Trauma-safe instant reading.** No blocking preloader and no forced intro. Body text is readable at first paint (target under 100 ms after HTML arrives; never waits for a script, font or WebGL). Reading text is never scroll-jacked. The exit and navigation trigger stays visible and tappable on a phone at all times, with WebGL or GSAP running or not. `prefers-reduced-motion` gives the same content and the same controls.
3. **Universe + artifact.** One quiet cross-book thread links the library and the Pattern Decoder on every site. Inside it, each book is its own physical artifact: its own atmosphere, surface texture and motion mechanic. Never one look across books.
4. **A signature tactile interaction, always.** Every redesign has at least one bespoke, touch-first interaction built for its subject (for example a draggable truth/reality split, an X-ray lens over subtext, a scrubbable cycle diagram, spring-physics evidence cards). It answers the reader's hand, works with reduced motion, and never blocks reading.

**Allowed tools (owner, 18 Dec 2026):** locally vendored GSAP + ScrollTrigger, Lenis, Three.js and custom GLSL shaders, variable fonts, procedural SVG and Canvas physics. Always served from the site's own files: no CDN, no outside request except the Cloudflare beacon. Lenis or any smooth-scroll goes only on showcase surfaces, never on reading text (standard 2). Anything on the GPU must hold up on an iPhone: one canvas, capped pixel ratio, paused off-screen, and a still fallback.

Floors that hold for every design (limits, not a style):
- Self-contained: fonts, scripts and art served from the site's own files; nothing stored in the browser.
- Readable: AA contrast in every theme, body text 18 px or more on phones, 44 px tap targets, no sideways scroll.
- Each site's own stance and safety contract (`BOOKS.md`) outranks any design idea. A clash goes to the owner at the next gate.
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
