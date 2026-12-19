# Catalogue index for the `redesign` skill: what to read at each phase

Read only what the phase names. The catalogue is a library to choose from, never a recipe.
Taste and standards come first: `content/design/OWNER-TASTE.md`.

| Phase (`rd.py`) | Read | For |
|---|---|---|
| order | `13-html-books-playbook.md` sections 1-2 (books only), `BOOKS.md` entry | what the site is, its stance and safety contract |
| strategy | `04-experience-content-quality.md` P, V, Q | reader, tone, voice, trauma-informed rules |
| references | `TOP-100-BENCHMARKS.md` (pick 3-4 across different tags; its checked figures at the top), `TOP-100-MEASURED.md` + `references/benchmarks/` (measured values and screenshots of 81 live sites), `09-award-winners-data.md` sections 3-4, `references/shots/index.json` | what to measure; what winners were made of; pictures already on disk |
| ideas | `06-master-names-bible.md` (scan the 56 headings, read only the sections that fit), `01-styles-and-brands.md`, `07-choosing-and-combining.md` sections 1, 7, 8 | names of every pattern; failure modes; anti-cliché list |
| directions | `07-choosing-and-combining.md` sections 2-6 | the Budget, compatibility, composing a screen, pacing |
| spec | `02-foundations.md`, `03-motion-interaction-navigation.md`, `05-techniques.md`, `13-html-books-playbook.md` section 3 | layout, type, colour, motion, components, what the platform can do |
| hero, build | `05-techniques.md` (iOS Safari pitfalls), `tools/vendor/` | mechanics that survive a phone |
| verify | `04-experience-content-quality.md` R, S, T | accessibility, performance budgets, how to critique a screen |

Every `TECHNIQUES.md` row names the catalogue section or benchmark it came from. A row with no source is a guess.

On disk today (19 Dec 2026): GSAP 3.13 + ScrollTrigger, Lenis 1.3.32 and Three.js r187 in `tools/vendor/` (README there;
`node tools/vendor/smoke.mjs` proves they start offline); 33 font families in `tools/fonts/`; 47 reference screenshots
in `references/shots/`; measured screenshots of 81 of the Top 100 in `references/benchmarks/`. The four standards are
checked on a page by `scripts/redesign/standards.mjs` (run by `rd.py gates` and `rd.py verify --hero`).
