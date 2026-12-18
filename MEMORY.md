# MEMORY.md (lean since 18 Dec 2026)

The full dated log up to 18 Dec 2026 is `archive/MEMORY-2026-12-18.md` (445 KB). Never read it whole:
`python3 scripts/lib_query.py --kind notes "<words>"`.

## Standing pointers
- **Design or redesign of anything**: skill `redesign` (`.claude/skills/redesign/SKILL.md`), moved only by
  `scripts/redesign/rd.py`. Three owner gates: direction pick, hero approval, final approval. Only the owner
  calls a design good. Why: `docs/redesign/ROOT-CAUSES.md`.
- **The owner's taste, standards and every past pick or rejection**: `content/design/OWNER-TASTE.md`.
- **Which catalogue file to read at which phase**: `docs/design-catalogue/INDEX-FOR-CLAUDE.md`.
  Benchmarks: `docs/design-catalogue/TOP-100-BENCHMARKS.md`.
- Live state: `docs/STATUS.md`. Pending work: `docs/OPEN-ITEMS.md`.

## 2026-12-18
- Ten design hand-off logs reviewed; thirteen root causes written (`docs/redesign/ROOT-CAUSES.md`).
- A first version of the redesign process was tested on The Loop. It skipped the owner's pick, let AI jurors
  choose, and built a look the owner rejected ("looks like shit"). The test build was deleted; the direction
  sheet is kept at `content/design/rejected/2026-12-18-loop-directions.jpg` as a look not to repeat.
- Process rebuilt around owner gates, measured references and a single hero screen first. Old house-look rules
  removed from CLAUDE.md, the rules file, BOOKS.md and OWNER-TASTE.md. `design-director` retired to a router.
- Locally vendored GSAP, ScrollTrigger, Lenis and Three.js/GLSL allowed (owner, 18 Dec). On disk today: GSAP 3.13
  and ScrollTrigger only (`tools/vendor/gsap-3.13.0/`).
- Not merged to `main`, nothing deployed.
