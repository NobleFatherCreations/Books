# Codex token addendum (read only when asked for theme/safety parity)

The existing `SKILL.md` in this folder is the design-director process and was not changed. These are the extra Codex requirements.

- `theme.css` custom properties drive three modes with equal contrast: Obsidian Gallery, Dusk, Warm Parchment. Test all three. Contrast parity means the same WCAG pass level in each.
- `--gold-foil` decorative only. `--gold-ink` for text and must pass contrast.
- Tabular numerals (`font-variant-numeric: tabular-nums`) for counts, dates and tables.
- Responsive marginalia: sidenotes beside text on wide screens, inline disclosure on narrow screens.
- Trauma-informed controls: instant `Esc` quick-exit, Calm/Triage mode (less motion, fewer words, one next step), `prefers-reduced-motion`, `@media (forced-colors: active)`, no autoplay.
- Mobile thumb-arc action dock within reach of the bottom corners.

## Tiered budgets (owner-approved 2026-12-15)
- Chapter reading pages: shell under 35 KB (HTML minus prose, plus linked CSS and JS). Pure-CSS spring curves (`--spring`, a `linear()` easing), `animation-timeline: scroll()` hairlines and `--gold-foil` effects are allowed inside it.
- Showcase, Home, Constellation, Gallery and interactive pages: under 150 KB for bespoke animation, SVG motion, sliders and choreography.
- Motion: reduced-motion and Calm mode always win; animate only `opacity`, `translate`, `scale`, `stroke-dashoffset`.
- Auto-chain: this skill does not ask the owner technical questions. See `.claude/CLAUDE.md` for the intent-to-skill chains.
