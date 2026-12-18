# Everything in the "design master" skill

Built 18 Dec 2026 by reading the files. "Design master" is two things in this repo: the skill
`design-director` (small, a process) and the catalogue it points to, `docs/design-catalogue/`
(large, the knowledge). Headings below are copied from the files; nothing is summarised from memory.

## 1. The skill: `.claude/skills/design-director/SKILL.md` (version 3, 12 Nov 2026)

Files: `SKILL.md` (6 KB) and `SKILL-v2-archived.md`.

**Three laws**
1. Nothing reaches the owner that a machine could have rejected (`scripts/film-gate.sh`, or `node scripts/design-gates.mjs --click ...`, must PASS on the exact build).
2. A reported fault becomes a failing check before it becomes a fix (row in the project's `REGRESSIONS.md`).
3. Ask the owner only what only they can answer: read `OWNER-TASTE.md` first, at most four questions per round, a phone card of at most four yes/no questions after a deploy.

**Three tracks**
- Fix round, steps F1 to F5: write the report, reproduce it as a failing check, fix the cause, gate on phone / phone reduced-motion / desktop and read the sheets, deploy through the gate and send the phone card.
- Rescue, steps R1 to R6: frame-walk every build, concept sentence plus the Budget (one lead style, one signature move, one type system, one accent, at most three effects per screen), cue table, plainest mechanics, gate plus one fresh critic, deploy.
- New, steps N1 to N8: read OWNER-TASTE and interview, references (shots plus five live award winners), coverage USE/NOT for ten categories, three directions as phone hero comps and the owner picks, then R2 to R6, skills to invoke (impeccable, emil-design-eng, apple-design, frontend-design, better-accessibility, web-perf, no-ai-slop, copy-editing), polish releases kept separate, one `DESIGN-STATE.md`.

**Banned mechanics (each shipped a fault)**: images inside a scaled or `will-change` parent; `will-change` or filters on many small elements; percentage-sized canvases; re-layout on every resize; script-positioned text along the scroll; a value that snaps to zero under a damped follower; a gated page with no `--click`; reduced motion as a stripped experience.

**What the gate proves**: no errors, round picture, toolbar-safe, smooth camera, captions complete and readable, nothing twice, no brightness pumping, end reachable and reversible, layer and canvas budget.
**What it cannot prove**: beauty, emotion, iOS memory, real frame rate, touch feel.
**Stop conditions**: gate PASS + sheets read + one critic round with no score under 4, or the owner's list done.

## 2. The catalogue: `docs/design-catalogue/` (about 244 KB of markdown)

| File | Size | What is in it (its own headings) |
|---|---|---|
| `00-README.md` | 8 KB | Files; constraint tags; the selection method; axes; refresh protocol; DESIGN-CHOICES template; gates script |
| `01-styles-and-brands.md` | 13 KB | A named visual styles and movements; B brand and studio design languages; C award-site and web genres; D cutting-edge ingredient shortlist |
| `02-foundations.md` | 10 KB | Layout; typography; colour; imagery, illustration, iconography; surfaces, depth and effects |
| `03-motion-interaction-navigation.md` | 9 KB | Motion; scroll storytelling and long-form structure; interaction models and gestures; navigation and IA; components; feedback, sound, haptics |
| `04-experience-content-quality.md` | 10 KB | Experience and emotional tone; content and voice; safety, privacy, trauma-informed design; accessibility (WCAG 2.2 AA); performance budgets; how to critique a screen |
| `05-techniques.md` | 7 KB | Native CSS; native JS APIs; SVG; Canvas and WebGL; libraries (local copies only); fonts; media; build tooling; design tooling; iOS Safari pitfalls |
| `06-master-names-bible.md` | 47 KB | 56 numbered sections naming everything: site genres, landing-page anatomy, heroes, navigation, footers, layouts, scroll effects, page transitions, preloaders, text effects, typeface vocabulary, cursor, hover, buttons, imagery, image effects, video, 3D/WebGL, backgrounds, gradients, materials, shapes, illustration, data viz, maps, microinteractions, mobile gestures, forms, search, cards, tables, overlays, onboarding, editorial devices, scroll stories, cinematic techniques, sound, motion principles, spacing vocabulary, laws and psychology, identity systems, design systems, responsive, accessibility, performance, personalisation, AI patterns, AR/VR, e-commerce, social, gamification, dark patterns, process vocabulary, tools, inspiration sources, 2025-26 emerging items |
| `07-choosing-and-combining.md` | 14 KB | Why outputs burn out (named failure modes); the Budget; selection procedure; compatibility rules; composing a screen; pacing; proven combination recipes; anti-cliché list; acceptance criteria |
| (no file 08) | | numbering skips from 07 to 09 |
| `09-award-winners-data.md` | 25 KB | Awwwards Site of the Year 2017-2025; scores; component profiles; recurring patterns; research queue (honesty labels on what is verified) |
| `10-system-gaps-and-improvements.md` | 9 KB | The ten biggest gaps (unproven system, no images, wrong benchmark, no library policy, motion unverified, no pixel checks, no real iPhone test, same-mind critique, no memory of owner taste, no asset pipeline) |
| `11-free-resources-directory.md` | 17 KB | MCP servers; skill repos; free fonts, icons, illustration, photo/video, public-domain archives, 3D, audio; colour and token tools; CSS/animation learning; libraries with licences; design tools; test tools; standards; inspiration galleries; licensing guardrails |
| `12-system-v2-improvements.md` | 14 KB | The ten improvements as built (bake-off, reference library, library policy, gates v2, iOS plan, critique diversity, memory and state, asset pipeline) and what is still the owner's decision |
| `13-html-books-playbook.md` | 24 KB | What a book is here; non-negotiables; anatomy of an award-level HTML book; per-book design seeds; how to run the system on a book; book interview; book failure modes; owner decisions pending; paste-ready prompt. Marked binding in the rules file |
| `14-design-protocol-v3.md` | 6 KB | Why v2 failed, the steelman record, what a stronger model could add |
| `DESIGN-SYSTEM-GUIDE.md` | 20 KB | One-minute summary; why earlier results looked bad; the pipeline; the opening interview; operating script; what the owner does; known limits |
| `PROMPT-MASTER.md` | 10 KB | Master prompt to paste as the first message of any design session: brief, operating system, tools that must really be used, phases, hard rules, binding exit rule |
| `COVERAGE-TEMPLATE.md` | 3 KB | The USE / NOT table to fill before choosing anything |
| `ASSET-REGISTER.md` | <1 KB | Asset register |
| `recipes.html` | | Combination recipes as a page |
| `templates/` | | `ASSET-REGISTER`, `DESIGN-STATE`, `OWNER-TASTE`, `PHONE-CHECK`, `SCORECARD`, `SCORES-TEMPLATE` |
| `bundle/` | | `1-START-HERE`, `2-CATALOGUE`, `3-RULES-PROCESS-GATES`, `4-DATA-AND-RESOURCES`, `5-HTML-BOOKS-PLAYBOOK`, `ALL-IN-ONE.md`, `design-system-bundle.zip`, and `code/` (blind-compare, build-design-bundle, capture-references, design-gates, design-pixels, vendor-lib, recipes, references, skill, templates) |

## 3. Machine tools it uses (`scripts/`)
`film-gate.sh`, `film-check.mjs`, `film2-check.mjs`, `film2-render.mjs`, `film2-plates.py`, `film2-sheet.py`, `frame-sheet.py`, `frame-walk.mjs`, `design-gates.mjs`, `design-pixels.py`, `design-exit.mjs`, `build-design-bundle.py`, `audit-design-bundle.py`.

## 4. Reference pictures: `references/shots/`
Five sets plus `index.json`: `care-public-service`, `reading-first`, `scale-zoom-story`, `showcase-story`, `tools-product`.

## 5. Related skills the design-director names
impeccable, emil-design-eng, apple-design, frontend-design, better-accessibility, web-perf, no-ai-slop, copy-editing. The catalogue also points at taste-skill and ui-ux-pro-max indirectly through file 11.

## Not checked
I did not read the bodies of files 01 to 06, 09 to 12 or the bundle. The table is built from their headings and sizes. The picture count inside each `references/shots` set was not obtained.
