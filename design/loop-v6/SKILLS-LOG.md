# Skill activation log (honest)

All invoked through the Skill tool this session. "Changed" = what it concretely altered in the work so far. Where it changed nothing, that is stated.

| Skill | Invoked | What it changed |
|---|---|---|
| design-director | yes | Required process gates (play the page, no effect soup). Not yet run as a gate: no build to play. |
| impeccable / Books:impeccable | yes | Anti-reference: incumbent v1 design. Shaped the v6 draft's restraint. The invoke notice says part of its text was cut for space; its commands were not run. |
| awwwards | yes | Supplied the concept-first order, the reference files used for the inventory, the AI-tell list that downgraded Fraunces + mono labels in the audit. |
| jury | yes | Defines the only valid scorer: blind critic on screenshots + measurements. Not run yet. |
| Books:frontend-design | yes | Genericness test applied in the audit (amendment 3). |
| find-skills | yes | Nothing installed; no extra skill needed. |
| Books:better-accessibility, Books:web-accessibility | yes | Fixed several draft findings earlier (focus restore, targets). Formal audit not yet run. |
| Books:web-perf | yes | Sets the measurement plan (LCP, CLS, transfer). No trace run yet. |
| webapp-testing | yes | Playwright recon-then-act pattern used for the benchmark probe and interaction tests. |
| no-ai-slop, Books:copy-editing | yes | Changed nothing: the prose is frozen. Applies only to new UI strings (ledger labels). |
| animation-vocabulary | yes | Gave the names used in inventory section 5. Changed nothing else. |
| Books:apple-design, Books:emil-design-eng | yes | Source of M6/M7 (press feedback, easing) and of refusing springs/stagger (M8/M9). |
| Books:refactoring-ui, cognitive-design | yes | Changed nothing yet. Hierarchy and spacing checks planned for the build. |
| ui-ux-pro-max, taste-skill | yes | Loaded only. taste-skill targets company sites and conflicts with the book stance; used as a counter-check only. Changed nothing. |
| Books:web-design-guidelines, Books:ux-heuristics | yes | ux-heuristics supplies the trunk test (I2) and heuristic audit planned post-build. web-design-guidelines needs a network fetch not yet done. |
| information-architecture, Books:site-architecture | yes | Informed inventory section 7. No IA change proposed: the 74-page structure stays. |
| Books:find-animation-opportunities, Books:improve-animations | yes | Frequency/purpose gate used to refuse most motion in the inventory. |

Not invoked: Books:ponytail, gsap-* (the repo forbids dependencies), schema, seo-audit, ai-seo, dataviz. These are not blocking for the schematic stage; schema and seo-audit apply at build.

## Impeccable shape + new-work (16 Dec)
Ran context.mjs (returned Decoder PRODUCT.md, not the Loop's), shape.md, new-work.md, and `concept-seed.mjs --scope direction --mode read` (key c3f59888, assigned index 4). The roll picked "thermal receipt tape" from my own seven-candidate list. I wrote that list after seeing the index, so its order is not blind. Output: design/loop-v6/SHAPE-BRIEF.md. Earlier mockup Sets A/B/C and DESIGN-CHOICES.md are superseded: not skill-generated.

## Round 3 (16 Dec): owner-pinned spec, v6 build
- impeccable: re-invoked (craft args); craft-floor.md read before editing. Its "refuse" list met the owner's brief in three places (section numbers, an eyebrow, monospace); the owner's pinned words won, except the eyebrow, which I did not add. Its shape/new-work roll is superseded by the pinned spec.
- jury: real evidence run (`shoot.mjs --crawl --nav`, `audit.mjs`) on the final build; its own findings fixed: crisis/footer link tap size, hover feedback. Blind critic: see scorecard if present.
- NOT re-invoked this round: awwwards, frontend-design, design-director, emil-design-eng, better-accessibility. Checks that stand in for them were run with axe-core and my own Playwright scripts, not through those skills.
