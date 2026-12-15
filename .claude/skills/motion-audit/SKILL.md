---
name: motion-audit
description: Make the site feel tactile and alive with spring-physics easing, native scroll-linked hairlines and press feedback, without breaking reduced motion. WHEN TO AUTO-INVOKE whenever the owner says animate this, make it smoother, feels stiff, add a progress bar, make buttons feel real, or after any CSS change that touches transitions. Use it silently and never ask which technique.
---

# motion-audit

Dormant until triggered. Inspired by superdesign-skill and Improve Animations.

## WHEN TO AUTO-INVOKE
Owner words like animate, smoother, stiff, springy, tactile, progress bar, feels cheap; or any edit to `src/styles/*.css` that adds `transition` or `animation`.

## Rules
1. Read `.claude/skills/design-director/CODEX-TOKENS.md` for the tiered budgets first. Chapter pages stay under 35 KB shell; showcase pages may use up to 150 KB.
2. Easing: use `--spring` (CSS `linear()` spring) for things that move into place (dock, sheets, bridge notes); keep `--ease` for colour and opacity. Never animate layout properties; use `translate`, `scale`, `opacity`.
3. Reading progress: native `animation-timeline: scroll(root)` inside `@supports`, 2 px `--gold-foil` hairline, 0 KB JS.
4. Press feedback: `:active { scale: .92 }` on tappable controls.
5. Every animation sits under `@media (prefers-reduced-motion: no-preference)` or is covered by the global reduce rule. Calm mode hides decorative motion.
6. Never add a library. No autoplay media.

## Chain
`motion-audit` then `svg-motion-craft` when an SVG is involved, then `npm run build`, `npm run doctor`, `npm run release:gate`. Report in plain words what now moves and what was left still.


## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script, file or approach to use. Detect the intent from plain words, run the chain (see Chain below), verify with `npm run doctor`, then reply in a few plain sentences. Ask only what only the owner can answer (a wording choice, a price, a go-ahead for a production deploy).
