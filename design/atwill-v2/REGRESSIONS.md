# At Will v2: regressions (owner reports become checks before fixes)

| # | Date | Owner's words | Suspected cause | Guard |
|---|------|---------------|-----------------|-------|
| 1 | 2026-12-14 | "Fonts are generic" | Public Sans + Newsreader picked for safety, not character; nothing in the type says "office carbon form" | `check-faults.js`: fails if the display or reading family is on the generic list (Inter, Public Sans, Roboto, Open Sans, Newsreader, Source Serif, IBM Plex Sans, Hanken Grotesk, system-ui) |
| 2 | 2026-12-14 | Keep a copy (screenshot): lifted sheet text squashed and unreadable | the top sheet holds at rotateX ≈ 64° when open, so its text is foreshortened into a smear; a 3D hinge was the wrong mechanism | `check-faults.js`: opens Keep a copy and fails if any element holding text has a 3D tilt over 10° at rest |
| 3 | 2026-12-14 | "haven't seen you run any of the skill passes" | skills not invoked this round | DESIGN-STATE.md skill ledger: one line per skill on what it changed; a skill that changed nothing is listed as such |
