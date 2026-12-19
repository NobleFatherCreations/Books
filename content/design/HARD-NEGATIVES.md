# Hard negatives: what may never come back

The redesign ledger (`scripts/redesign/rd.py`) reads the `- font:`, `- ground:` (page background, light or dark theme, within 3 Lab units), `- colour:` (any colour in the CSS, within 5) and `- css:` lines below and refuses any
direction, hero or build that uses one. Scope is a site slug, or `all`. A line is added whenever the owner rejects a
look (`rd.py owner ... none` prints the faces and grounds to add) and whenever a check finds a new generic default.
Lines with no machine form are still binding: they are read at phase 4 (ideas) and by the generic reviewer.

## Rejected by the owner

The Loop, 18 Dec 2026, "looks like shit" (sheet: `content/design/rejected/2026-12-18-loop-directions.jpg`):
- font: Bricolage Grotesque | loop | 18 Dec dark dial instrument
- font: Anton | loop | 18 Dec orange condensed poster
- font: Instrument Serif | loop | 18 Dec blue plate, and again in 19 Dec direction B
- ground: #090B0E | loop | 18 Dec dark dial ground
- ground: #FF5A1F | loop | 18 Dec orange poster ground
- ground: #0C2E6E | loop | 18 Dec cyanotype plate ground

The Loop, 19 Dec 2026, "I don't see how any of the design skills were used to come up with that look"
(sheet: `content/design/rejected/2026-12-19-loop-1.png`; cabinet, till roll, card drawer):
- font: Gloock | loop | 19 Dec cabinet
- font: DM Mono | loop | 19 Dec till roll, and the 18 Dec set
- font: Bodoni Moda | loop | 19 Dec card drawer
- font: Space Mono | loop | 19 Dec card drawer
- font: IBM Plex Mono | loop | 19 Dec cabinet
- ground: #C3CBC2 | loop | 19 Dec cabinet steel
- ground: #9C978D | loop | 19 Dec till counter
- ground: #E9ECE8 | loop | 19 Dec drawer desk
- What made them fail, in words: plain HTML boxes with borders, outlined buttons and mono labels on a flat ground; the
  subject object drawn as a bordered box instead of made; no shader, procedural art or physics; sizes picked by eye;
  none of the measured references used; no Gold Standard craft anywhere on screen.

## Generic defaults (every site)

From `frontend-design` (its calibration list), `impeccable` (`reference/craft-floor.md`) and catalogue `07` section 8:
- ground: #F4F1EA | all | cream ground with high-contrast serif, the first AI-default look
- colour: #D97757 | all | terracotta accent, the Claude interface's own accent
- css: background-clip\s*:\s*text | all | gradient text
- css: text-transform\s*:\s*uppercase[^}]*letter-spacing | all | tracked caps eyebrow above a heading
- css: font-family\s*:[^;]*\b(Inter|Roboto|Arial|Helvetica)\b | all | system or overused face as the voice
- Template chrome: middle-dot meta strings, "WORD — fragment" labels, a "→" on every link, 01/02/03 numbering on things that
  are not a sequence, same-size cards as the page structure, soft grey shadow under every card, glass blur as decoration.
- Anti-cliché list: gold on black "premium", sacred geometry as decoration, purple or blue gradient glow, floating glass
  cards on dark, centred hero plus three feature cards, stock photo of a person with a laptop, generic particle
  backgrounds, meaningless 3D blobs, uniform parallax, cursor effects for a phone audience, kinetic type for body copy,
  scroll-jacked slideshows, emoji as icons.

## Banned mechanics (each shipped a fault; from the redesign skill)

- css: will-change\s*:[^;]*;[^}]*filter | all | will-change and filters on many small elements
- Images inside a scaled or `will-change` parent; canvases sized by percentage; re-layout on every resize; text positioned
  by script along the scroll; smooth-scroll on reading text (standards.mjs fails it); values that snap back under a damped
  follower; reduced motion as a stripped page; more than one WebGL canvas, or one that keeps drawing off-screen.

## Dark patterns (never, on any site; catalogue 06 section 52)

Confirmshaming, roach motel, fake urgency or countdowns, nagging, forced registration, infinite scroll traps, autoplay,
scroll-jacking, hamburger-everything, mystery icons, tiny tap targets, low-contrast text, text over busy imagery,
hover-only affordances, modal on arrival, cookie walls, fake loading, layout shift on load, scroll-linked motion with no
off switch.
