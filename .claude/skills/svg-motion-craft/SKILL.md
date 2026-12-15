---
name: svg-motion-craft
description: Turn static SVGs such as the Rose Lotus pentagram into light GPU-friendly stroke-draw and ambient gold shimmer animations under 5 KB. WHEN TO AUTO-INVOKE whenever the owner says animate the logo, make the symbol glow, draw the star, add a shimmer, or add a new icon with motion. Use it silently and never ask which technique.
---

# svg-motion-craft

Dormant until triggered. Inspired by nolangz/pixel2motion.

## WHEN TO AUTO-INVOKE
Owner words like animate the logo, shimmer, glow, draw in, pulse; or a new inline SVG is added.

## Rules
1. Inline SVG only, colours from `var(--gold-foil)` (decorative) and `var(--gold-ink)`. No external files, no SMIL, no JS.
2. Stroke draw: `stroke-dasharray` set to the path length, `stroke-dashoffset` animated with `--spring`, once per load.
3. Ambient shimmer: animate `opacity` only, 4 to 6 s, `ease-in-out infinite alternate`. Only `opacity`, `transform`, `stroke-dashoffset` so it stays GPU composited.
4. Total added CSS plus markup under 5 KB per symbol; under 400 B on chapter pages (35 KB shell budget).
5. Wrap in `prefers-reduced-motion: no-preference`. The static symbol must look complete without the animation.
6. The Rose Lotus mark lives in `src/components/RoseLotusMark.astro`; classes `rl-s` (star) and `rl-r` (ring) are styled in `src/styles/theme.css`.

## Chain
`svg-motion-craft`, then `npm run build`, `npm run doctor`. Describe the result in one sentence.


## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script, file or approach to use. Detect the intent from plain words, run the chain (see Chain below), verify with `npm run doctor`, then reply in a few plain sentences. Ask only what only the owner can answer (a wording choice, a price, a go-ahead for a production deploy).
