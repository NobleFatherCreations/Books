# Step-by-step comparison to the owner's MASTER DIRECTIVE (docs/directives/ACTIVE.md)
Updated 2026-12-16. Status words: DONE (evidence named), PARTIAL, NOT DONE, CONFLICT (my work disagrees with the prompt).

## Critical rule: delegate ALL art direction to skills
- CONFLICT: design/hub-v23/SCHEME.md, technique-decisions.py and the comps2/ comps were authored by me, not produced by a skill. Owner confirmed this breaks the order. Status: withdrawn as design authority; kept only as notes. Replacement: concepts produced by running the awwwards-juliobsz skill in an isolated agent (running now, file design/hub-v23/ideas/awwwards-concepts.md), then impeccable, design-director, visual-art-director in turn.
- CONFLICT: I read my own comps and judged them. Audits must be jury-skill only.

## Phase 0
- Skills/MCPs audited and invoked: PARTIAL. Invoked via Skill tool: frontend-design, awwwards-juliobsz, awwwards-tponscr, design-director, visual-art-director, behavioral-ux-architect, impeccable, typography-editorial-craft, a11y-trauma-guardian, motion-audit, conversion-sanctuary-architect, emil-design-eng, apple-design, taste-skill, cognitive-design, information-architecture, no-ai-slop, ui-ux-pro-max, jury (loaded now, not yet run on a built page). Not invoked: better-accessibility, web-perf, webapp-testing, steelman-audit, seo-aeo-sentinel, schema, copy-editing.
- awwwards MCP / Playwright MCP: NOT DONE (awwwards MCP never installed; I used Playwright directly).
- Asset inventory, 100% links/media 200 OK: NOT DONE.
- Founder story verbatim: PARTIAL (source located in about_content.py; not yet rendered or hash-checked in a new page).
- build_home.py stays the single generator: PARTIAL (draft exists, never built).

## Phase 1 invariants (all NOT YET PROVEN: nothing is built)
- Zero storage/cookies, no CDN, replaceState only: designed in draft home.js; unproven.
- 0 console errors, <850 KB, no intro-film, explicit media sizes, fetchpriority, content-visibility, speculationrules, 60 fps: planned; unmeasured.
- Delete "Read before it's too late" and "Notice what changed": planned (new copy does not contain them); unproven.
- Ban rose-lotus/weapons; hat-man once: planned; doctor checks rose lotus (0 matches in current hub, which is the old page).
- Leave now + Esc + safe-area, Calm, reduced-motion, forced-colors, print: planned.
- IA: CONFLICT: prompt says header has Calm toggle and Meditate trigger; my revision moved them into the Menu. Prompt wins unless the owner says otherwise: restore both in the header (the skills decide the layout).
- IA: GAP: prompt's Studio section = Workshop with real daylight/glow pendant photos, status/pricing clarity, How to Program NFC Tags (139 recipes), The Press, The Casting, paired with Listening Room. My scheme S9 only has a wax-seal photo and links. The owner's later correction says pendants live on the separate Portals page, so the hub links to it; the rest (NFC 139, Press, Casting, status/pricing) must be added.
- Library requirements (chips, instant search incl. tactic keywords, recovery button, role=dialog drawer with visible "Read Chapter One" above the mobile fold): scheme covers them; "Click to read" is the owner's later wording; the mobile-fold rule must be checked on the build.
- Tools twin, Look up a pattern: in scheme.
- Sources, story, support, crisis block 16 px, JSON-LD (WebSite, Person, ItemList, Product/Brand, FAQPage): in scheme; unbuilt.

## Phase 2
- Run the skills' creative pipeline (not my own): IN PROGRESS (awwwards agent running).
- Playwright assertions at 1440x900 and 390x844, screenshots, jury critique, at least two polish passes, 10/10 in every category: NOT DONE. I do not have the owner's list of 13 categories; jury skill gives 4 criteria + 6 developer areas.

## Owner corrections since the prompt
- Pendants on the Portals page, not the hub; keep the shelf book-opening animation with description (+ "Click to read" button): in scheme S7; no skill-authored version yet.
- Wow first-time visitors (not timid): S26 in scheme; to be re-derived by the skills.
- Skills make ideas, jury audits: being applied from this point.

## Owner order: no manipulation names beside books
- CONFLICT FOUND AND REMOVED: my hero/shelf/panel ideas put pattern names (Gaslighting, The silent treatment, Coercive control) next to books. The prompt never asked for it. Removed. Allowed only in Tools (Look up a pattern pills) and the search, as the prompt says. Any skill output that pairs a manipulation name with a book will be rejected and re-run.

## Update after comps pass 2 and jury pass 3 (2026-12-16)
- Ideas: produced by awwwards-juliobsz skill run (ideas/awwwards-concepts.md); rendered by a transcriber agent; fixed by fixer agents from jury lists. Not by me.
- Audits: jury-skill blind critics, stills only (scorecards in .jury/comps3/: scorecard-1, -2, scorecard.md). Latest: C 7.0, A 6.8, B 6.7, all Honorable Mention range, none Site of the Day. Not 10/10.
- Prompt gaps still open: phone (390x844) comps, motion proof, impeccable/design-director/visual-art-director passes on these concepts, asset inventory, build, measured invariants, 13 categories list.

## NEW MASTER DIRECTIVE: Gallery Atelier (saved in ACTIVE.md 2026-12-16)
- It supersedes the earlier lit-shelf/skill concepts A, B, C as the design direction: vellum #F7F3EB + espresso #1C1613, antique gold hairlines, strontium teal only for pendant/audio, Candlelight toggle, Bodoni/Didone display, Roman numeral dividers I-VI, pull-quote, signature stroke-draw. A/B/C comps remain only as reference for the book-opening and are NOT the target.
- CONFLICT TO FLAG: the owner's earlier correction said pendants belong on the separate Portals page. The new directive puts a pendant with a charge ring in the hero and Workshop. The newer directive wins; the hub also links to the Portals page.
- CONFLICT: "Keep the shelf pull-off book opening with description + Click to read" (earlier) vs "Accessible Book Drawer with Read Chapter One above the synopsis" (this one). Both honoured: drawer opens via the kept pull-off flight; primary button reads "Click to read" and links to the first entry (Read Chapter One label where the book has chapter one).
- Manipulation names beside books: still banned; hero h1 is the directive's own line; pattern names only in Tools pills/search.
- Build is now ordered. Earlier hold ("don't build until scheme audited") is lifted by this directive's own build order.

## Surgical elevation order (2026-12-16) compared with the build

| Order | Where it stands |
|---|---|
| Remove hero pendant and flat pedestal; three covers asymmetric, spine crease, page edge, layered shadows, pointer lift | Built. Pendant, charge ring and plinth deleted from page, CSS and JS. Pointer lift only under hover and fine pointer. |
| Library fills 1320px, 3 or 4 columns, minmax(260px,1fr) | Built as one continuous grid; shelf names became plaques inside the grid. |
| Workshop: no charge widget; gallery-framed Portals link card, atelier cards | Built. Link is /portals (live returned 200 this turn). Cards: Press, Casting, Listening Room, NFC guide. |
| Type and multi-layer backgrounds both modes | Built: grid hairlines, blooms, grain, per-section atmosphere, scroll-linked skylight. Fonts unchanged (Bodoni Var, Hanken Grotesk, Space Mono). |
| Hover/focus choreography | Built: underline sweeps, radial border light, book lift. |
| Better book descriptions in writing, font, background | Font and background built. WRITING: only restructured (lede, body, list, who it is for). No sentence was rewritten. New copy needs owner approval. |
| Flag | The owner has now asked for the pendant in the hero, then Portals only, then none on the homepage. The newest order was followed. |
