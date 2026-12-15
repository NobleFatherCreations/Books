---
name: typography-editorial-craft
description: Set type like a serious editorial publication with fluid scales, matched fallback fonts and calm measure. WHEN TO AUTO-INVOKE whenever the owner says fonts, headings, readability, looks cramped, or elegant text. Use it silently and never ask which font.
---

# typography-editorial-craft

Dormant until triggered.

## Rules
1. Fluid display scale with `clamp()`; body measure about 60 to 68 characters.
2. Self-hosted fonts from `/f/` only (Fraunces, Instrument Serif, Hanken Grotesk, Space Mono are already there). `font-display: swap`, with a fallback stack tuned by `size-adjust`, `ascent-override` and `descent-override` so text never jumps. No external font request.
3. At most two families. Serif for display and reading, sans for interface.
4. Tabular lining numerals; Roman numerals for volumes (`font-variant-numeric: tabular-nums lining-nums`).
5. Eyebrows uppercase with 0.3em letter-spacing. `text-wrap: balance` on headings.


## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script or approach to use. Detect intent from plain words, run the chain (`visual-art-director`, `a11y-trauma-guardian`), verify with `npm run doctor`, reply in plain words. Ask only what only the owner can answer. Use the words books, entries and projects, never chapters. No Rose Lotus mark anywhere.
