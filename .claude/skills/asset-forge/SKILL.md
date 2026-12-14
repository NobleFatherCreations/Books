---
name: asset-forge
description: Optimise images to AVIF/WebP, strip SVG bloat using CSS-variable inheritance, and enforce the 70 KB per-page budget. Use when adding or changing images, icons or fonts, or when a page is over budget.
---

# asset-forge

Dormant until triggered.

1. Measure first: report each page's transfer weight (HTML plus inlined assets). Target under 70 KB per page. Over budget means list the top three offenders before changing anything.
2. Raster: convert to AVIF with WebP fallback via `<picture>`, sized to the largest rendered width, `width`/`height` set, `loading="lazy"` below the fold. Never touch cover art without a before/after.
3. SVG: remove editor metadata, comments, hidden layers and default attributes. Replace repeated hard-coded colours with `currentColor` or `var(--...)` so one symbol serves every theme mode.
4. Fonts and icons stay self-hosted and inline (see root `CLAUDE.md`). No CDN, no icon font.
5. Binary video never enters Git or the deploy payload (see `media-deck-studio`).
6. Re-measure and report before/after bytes per file. Do not change alt text or captions without approval.
