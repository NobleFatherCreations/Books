# Top 100 design benchmarks and what to extract from each

Supplied by the owner on 18 Dec 2026. Saved as given, with one fix (entries 48-50 had fallen outside the list).

**Checked against the live sites on 19 Dec 2026** (`scripts/redesign/measure-benchmarks.mjs`; full table in
`TOP-100-MEASURED.md`, screenshots in `references/benchmarks/`). 81 of the 100 sites opened from the cloud container (tried twice);
19 did not: bot walls, rate limits or proxy refusals (3, 4, 5, 24, 38, 45, 46, 47, 49, 50, 51, 58, 71, 73, 74, 81, 93,
94), and 60 has closed. The specific figures in the list, one by one:

| # | the list says | measured | verdict |
|---|---|---|---|
| 1 | Pudding: sticky graphic in a 50/50 or 40/60 split | homepage is a card grid; the story checked (wiki-death) is a single 560 px column, Atlas Grotesk 21 px / 1.7, `#3F3F3F` on `#E9E9E9` | not seen on the pages checked; true of some stories, so pick a story that has it and measure that |
| 2 | Ciechanowski: about 65ch column | 704 px column, IBM Plex Sans 19.2 px / 1.6 (about 70 characters a line), `#444444` on `#F8F8F8` (9.2:1), 93 canvases in one article | close; the real figure is nearer 70ch |
| 6 | Stripe Press: `#F4F1EA` / `#181715` | page `#E8E7E0` with white panels, ink borders `rgba(33,29,24,0.52)`; one three.js (r185) canvas for the covers | colour not confirmed: use `#E8E7E0`; the 3D covers are confirmed |
| 9 | Locomotive: weighted scroll | Lenis active, plus a three.js canvas | confirmed |
| 19 | Studio Freight: Lenis inertia, dark luminance steps 2-4% | studiofreight.com is light (`#FEFDFC`) with Lenis and 966 `clamp()` font sizes; its successor darkroom.engineering is black with a 200 px display face at -10 px tracking | Lenis confirmed; the dark steps were not found on either page |
| 27 | Linear: `#0B0C0E` to `#16181D`, borders `rgba(255,255,255,0.08)` | base `#08090A`, surfaces `#090A0B`, `#0F1011`, `#101112`, `#131415`, `#1A1A1B`; border `rgba(255,255,255,0.08)` | border confirmed; surfaces are darker than listed (each step about 1-2% luminance) |
| 29 | Active Theory: GLSL light | the headless browser was sent to `/unsupported` (no WebGL there) | could not measure here; needs a real phone or desktop |
| 30, 31, 32 | Resn, Lusion, Monopo: WebGL | a three.js or WebGL canvas found on each; Monopo also runs Lenis | confirmed |
| 37 | Jam3 (jam3.com) | now redirects to monks.com (Media.Monks) | the studio name is out of date |
| 51 | Aesop: `#F6F5E8`, `#EAE6D7`, `#252525` | 403 from the cloud container | not checked |
| 58 | Calm: `#0E1726` to `#1B2B44` | 403 from the cloud container | not checked |
| 60 | Read.cv | 402: the service closed | remove or replace |
| 67 | Gentler Streak (gentler.app) | redirects to gentlerstories.com | address changed |
| 70 | Dynamic Island (apple.com) | the same page as 61 | not a separate benchmark |
| 78 | Practical Typography: 45-75 characters, 130-145% line spacing | its own line-length page: 71 characters, 1.45 | confirmed |
| 99 | Evil Martians: OKLCH | 126 `oklch()` values in its CSS; background `oklch(0.136 0.065 343)` | confirmed |

Everything else in the list is a description, not a number: the screenshots show it or they do not. Before using any
figure, still measure the exact page you take it from and write the number in `REFERENCES.md`.

**How to use this file**
- Never copy a site's surface branding or layout.
- For every redesign pick **3 to 4 benchmarks across different tags** (`[COLOR]`, `[MOTION]`, `[UI]`, `[NAV]`,
  `[INTERACTION]`, `[TYPOGRAPHY]`), so each layer of the build stands on measured work.
- Mix the owner's core favourites (The Pudding, Bartosz Ciechanowski, Locomotive, Obys Agency, Studio Freight,
  Active Theory, Resn, Lusion, Basement Studio, Monopo, Aristide Benoist, AREA 17) with gap-fillers that fit the
  subject (for example OKLCH colour from Evil Martians, Tufte and Gwern sidenotes, Josh W. Comeau toggles,
  GOV.UK high-stress clarity). Do not use the same set on two projects.
- Measure real computed ratios, luminance steps, spring curves and grid proportions before writing code.

---

## Part 1. The core 50

### A. Interactive essays, scrollytelling and visual explainers `[INTERACTION]` `[NAV]`
1. **The Pudding** (pudding.cool) — Sticky-graphic scrollytelling (50/50 or 40/60 split) where SVG or Canvas diagrams morph as prose scrolls past.
2. **Bartosz Ciechanowski** (ciechanow.ski) — Zero-clutter single-column reading (about 65ch) interrupted by embedded, touch-scrubbable physics and system models.
3. **The New York Times Interactive** (nytimes.com) — Chapter pacing, full-bleed atmospheric transitions, restrained serif/sans hierarchy that never tires the eye.
4. **Reuters Graphics** (reuters.com) — Surgical data storytelling, scroll-triggered step highlights, clean mobile diagram scaling.
5. **The Washington Post Visual Stories** (washingtonpost.com) — Temporal scroll timelines and high-contrast pull-quotes that anchor emotional turning points.
6. **Stripe Press** (press.stripe.com) `[COLOR]` `[UI]` — Warm archival paper palettes (owner's note: #F4F1EA / #181715), interactive book spines, margin footnotes, tactile cover lighting.
7. **Nicky Case** (ncase.me) `[INTERACTION]` — Explorable explanations: readers toggle variables and watch feedback loops play out.
8. **Distill** (distill.pub) `[UI]` — Inline hover/tap margin citations and interactive diagrams inside deep reference prose, no page jumps.

### B. Editorial typography, Swiss grids and digital publishing `[TYPOGRAPHY]` `[NAV]`
9. **Locomotive** (locomotive.ca) — Asymmetric Swiss editorial grids, oversized display serifs, 1px structural rules, weighted scroll pacing.
10. **Obys Agency** (obys.agency) `[UI]` — Precision index numbering (01 / 335), kinetic baseline reveals, crisp hover/tap inversions.
11. **AREA 17** (area17.com) `[NAV]` — Museum and archive navigation that lets a reader jump across multi-volume libraries and cross-references.
12. **Pangram Pangram** (pangrampangram.com) `[TYPOGRAPHY]` — Dramatic scale contrast (`clamp()` display against crisp technical mono), interactive specimens.
13. **Pentagram** (pentagram.com) — Authoritative modernist grid proportions, disciplined negative space.
14. **Instrument** (instrument.com) — Human-centred narrative flow, calm rhythm between dense sections.
15. **Work & Co** (work.co) `[NAV]` — Zero-fluff wayfinding: complex multi-page structures feel immediate.
16. **Build in Amsterdam** (buildinamsterdam.com) — Museum-grade artifact framing, chapter-to-chapter visual storytelling.
17. **Anton & Irene** (antonandirene.com) — Intimate, personal editorial storytelling with bespoke scroll triggers.
18. **Collins** (wearecollins.com) — Expressive typographic voice, high-contrast hierarchy.

### C. Smooth scroll, kinetic typography and dark-mode craft `[COLOR]` `[MOTION]` `[UI]`
19. **Studio Freight / Darkroom** (studiofreight.com) `[MOTION]` `[COLOR]` — Weighted Lenis scroll inertia, masked headline reveals, dark-mode luminance steps (2-4% surface shifts).
20. **Basement Studio** (basement.studio) `[UI]` — High-contrast tactical micro-grids, monospace telemetry, hardware-grade toggles.
21. **Aristide Benoist** (aristidebenoist.com) `[NAV]` `[MOTION]` — Fluid, inertia-driven shelf browsing: many books explored as physical artifacts.
22. **Dennis Snellenberg** (dennissnellenberg.com) `[MOTION]` — Magnetic pointer/tap targets, weighted curtain page transitions.
23. **zajno** (zajno.com) — Split-screen dual-perspective transitions, kinetic typographic tension.
24. **OFF+BRAND** (offbrand.studio) — High-contrast editorial splits with scroll-linked progress indicators.
25. **Cuberto** (cuberto.com) — Tactile card physics, responsive pointer/touch micro-feedback.
26. **Chronicle** (chroniclehq.com) `[INTERACTION]` — Scroll-driven narrative cards that snap and light up in sequence.
27. **Linear** (linear.app) `[COLOR]` `[UI]` — Precision dark surfaces (owner's note: #0B0C0E to #16181D), 1px translucent borders (rgba(255,255,255,0.08)), instant keyboard and pointer ergonomics.
28. **Raycast** (raycast.com) `[COLOR]` `[UI]` — Dark frosted glass layers, subtle radial top-lighting, fast command-search overlays.

### D. WebGL shaders, atmospheric lighting and tactile reveals `[COLOR]` `[INTERACTION]`
29. **Active Theory** (activetheory.net) `[COLOR]` `[MOTION]` — Custom GLSL ambient lighting, floating particle depth, a respectful emotional tone (Anne Frank House).
30. **Resn** (resn.co.nz) `[INTERACTION]` — Cursor/touch surface peeling and X-ray distortion lenses revealing what sits beneath a cover story.
31. **Lusion** (lusion.co) `[MOTION]` — Weightless organic physics, soft shader light fields that feel calm and alive.
32. **Monopo** (monopo.london) `[COLOR]` — Poetic frosted glass, refracted chromatic gradients, warm emotional light.
33. **Bruno Simon** (bruno-simon.com) — Tactile spatial exploration, physical cause-and-effect feedback.
34. **Dogstudio / Dept** (dogstudio.co) — Cinematic chiaroscuro contrast, atmospheric depth.
35. **Makemepulse** (makemepulse.com) — Multi-chapter interactive narrative pacing, atmospheric transitions.
36. **Hello Monday** (hellomonday.com) — Warm, human emotional pacing; gentle, non-jarring micro-animation.
37. **Jam3** (jam3.com) — Documentary-grade visual storytelling, sensitive subject framing.
38. **Aquest** (aquest.it) — Seamless WebGL/shader transitions between editorial sections.
39. **Immersive Garden** (immersive-g.com) — Delicate scroll-driven pacing, serene spatial depth.
40. **Exo Ape** (exoape.com) — Tactile surface grain, warm minimalist luxury, smooth editorial reveals.

### E. Solo creative technologists and craft icons `[MOTION]` `[UI]`
41. **Rauno Freiberg** (rauno.me) `[UI]` `[MOTION]` — Hyper-tactile spring physics, gesture-driven drawers, subtle micro-feedback.
42. **Paco Coursey** (paco.me) `[TYPOGRAPHY]` `[NAV]` — Ultra-fast, distraction-free reading; surgical interface restraint.
43. **Emil Kowalski** (emilkowal.ski) `[UI]` `[MOTION]` — iOS-grade spring drawers, bottom sheets, accessible touch gestures.
44. **Jhey Tompkins** (jhey.dev) `[INTERACTION]` — Pure CSS/SVG scroll-driven animation and tactile controls, no heavy JS.
45. **Codrops** (tympanus.net/codrops) `[MOTION]` — GLSL shader recipes, clip-path text reveals, layout blueprints.
46. **Yuri Artiukh / Akella** (akella.dev) `[INTERACTION]` — Custom GLSL fragment shader maths, displacement lenses, 60fps mobile GPU work.
47. **Jesper Landberg** (jesperlandberg.dev) `[MOTION]` — Smooth inertia scroll choreography, seamless plane transitions.
48. **Robin Mastromarino** (robinmastromarino.com) `[NAV]` `[INTERACTION]` — Curved spatial sliders, drag-to-explore book and card carousels.
49. **Fabio Carretti** (fabiocarretti.com) — Clean editorial portfolios with scroll-linked typographic rhythm.
50. **Etienne Godiard** (etiennegodiard.com) — Subtle procedural film and paper grain, architectural grid balance.

## Part 2. The 50 gap-fillers

### F. Colour science, warm light and trauma-informed calm `[COLOR]`
51. **Aesop** (aesop.com) — Warm apothecary earth tones (owner's note: #F6F5E8, #EAE6D7, #252525), calm literary pacing, no visual aggression.
52. **Kinfolk** (kinfolk.com) — Breathing room, warm off-white paper surfaces, unhurried editorial rhythm.
53. **Cereal Magazine** (readcereal.com) — Muted stone and sand palettes, whisper-quiet hairlines, calming reading contrast.
54. **Notion** (notion.so) — Warm paper-white and soft charcoal surfaces built for hours of low-fatigue reading.
55. **iA Writer** (ia.net/writer) — Focus mode, tuned optical reading contrast, mono/serif balance.
56. **Arc Browser** (arc.net) — Ambient theme-adaptive colour washes, translucent glass sidebars that feel personal and protective.
57. **Headspace** (headspace.com) — Psychological colour safety: warm grounding hues, soft organic shapes that lower arousal.
58. **Calm** (calm.com) — Deep twilight blues (owner's note: #0E1726 to #1B2B44), slow breathing gradients.
59. **Are.na** (are.na) — Calm, ad-free, dopamine-neutral research grids that respect the reader's autonomy.
60. **Read.cv** (read.cv) — Quiet, high-craft typographic hierarchy, no badges or clutter.

### G. Mobile thumb-zone ergonomics and gesture-first UI `[UI]` `[NAV]`
61. **Apple** (apple.com) — Sticky blurred glass sub-navs, 44px+ thumb-safe targets, scroll-pinned diagram reveals.
62. **Things 3** (culturedcode.com) — Tactile card elevation, crisp micro-shadows, single-thumb hierarchy.
63. **Bear** (bear.app) — Warm reading themes, slide-over chapter drawers, red-accented editorial clarity.
64. **Craft Docs** (craft.do) — Nested card-stack navigation: a sub-topic opens a layered card you swipe back.
65. **Day One** (dayoneapp.com) — Intimate timeline scrubbing, quiet metadata headers, a safe personal sanctuary.
66. **Flighty** (flighty.com) — High-contrast dark telemetry cards, glanceable status.
67. **Gentler Streak** (gentler.app) — Compassionate, non-punitive indicators; warm, encouraging states.
68. **Amie** (amie.so) — Crisp keyboard-and-touch micro-interactions, snappy spring drawers.
69. **Family** (family.co) — Morphing bottom sheets that resize to fit content without full-screen jumps.
70. **Dynamic Island / iOS Live Activities** (apple.com) — Compact floating pill for navigation and exit, anchored inside the thumb arc.

### H. Museum archives, encyclopedias and cross-reference systems `[NAV]` `[TYPOGRAPHY]`
71. **The Metropolitan Museum of Art** (metmuseum.org) — Deep archival filtering, clean object metadata tables, cross-collection discovery.
72. **Rijksmuseum** (rijksmuseum.nl) — Deep-zoom inspection, curated thematic paths through a huge archive.
73. **MoMA** (moma.org) — Bold exhibition headers with accessible, layered educational notes.
74. **Smithsonian Open Access** (si.edu) — Structured artifact taxonomy, instant cross-linking between related entries.
75. **Stanford Encyclopedia of Philosophy** (plato.stanford.edu) — Structured section numbering, sticky contents sidebar, dense internal cross-references.
76. **Gwern.net** (gwern.net) — Sidenotes, hover/tap link previews that show a definition without leaving the paragraph, rigorous archival styling.
77. **Tufte CSS** (edwardtufte.github.io/tufte-css) — Wide right-hand margin notes aligned to the sentence they annotate. (A copy is vendored in `tools/edwardtufte-tufte-css/`.)
78. **Practical Typography** (practicaltypography.com) — Line length 45-75 characters, line spacing 130-145%, optical hierarchy rules.
79. **Standard Ebooks** (standardebooks.org) — True typographic punctuation, small-caps chapter openers, print-faithful book formatting.
80. **Craig Mod** (craigmod.com) — "Fast" against "deep-read" book layouts, chapter colophons, tactile essay design.

### I. Psychological diagrams, concept maps and interactive explainers `[INTERACTION]`
81. **Observable** (observablehq.com) — Reactive diagrams: one slider updates connected charts and text live.
82. **Our World in Data** (ourworldindata.org) — Chart / Table / Sources tabs that keep evidence organised.
83. **Information is Beautiful** (informationisbeautiful.net) — Pattern-recognition matrices, colour-coded taxonomy grids for comparing many behaviours.
84. **Seeing Theory** (seeing-theory.brown.edu) — Step-by-step chapters where abstract ideas become touchable experiments.
85. **Bret Victor** (worrydream.com) — Direct manipulation: hovering one concept highlights every connected part at once.
86. **Miro / FigJam canvas patterns** (figma.com) — Pan-and-zoom node graphs and relationship connectors for mapping networks.
87. **Kumu** (kumu.io) — Relationship loops (reinforcing against balancing), suited to psychological traps.
88. **Explorable Explanations directory** (explorabl.es) — Self-contained interactive widgets embedded in long-form articles.

### J. Atmosphere, audio-visual and accessibility craft `[COLOR]` `[MOTION]` `[UI]`
89. **Patatap** (patatap.com) — Instant, zero-latency visual feedback on every tap or key.
90. **Radio Garden** (radio.garden) — Globe/dial navigation that makes thousands of entries effortless.
91. **Pitchfork cover stories** (pitchfork.com) — Bold editorial art direction, custom pull-quote type, rhythmic scroll reveals.
92. **The Verge features** (theverge.com) — High-contrast section dividers, callout boxes, dynamic header type.
93. **Bloomberg Businessweek features** (bloomberg.com) — Experimental editorial type on razor-sharp grids.
94. **McKinsey Quarterly interactive** (mckinsey.com) — Scannable takeaways with deep expandable evidence layers.
95. **GOV.UK Design System** (design-system.service.gov.uk) — High-stress comprehension, AAA contrast, unmistakable emergency and exit hierarchy.
96. **Inclusive Components** (inclusive-components.design) — Keyboard, screen-reader and reduced-motion implementations of tabs, sliders and toggles.
97. **Smashing Magazine** (smashingmagazine.com) — Performant responsive grids, readable callout blocks, resilient mobile layouts.
98. **Josh W. Comeau** (joshwcomeau.com) `[INTERACTION]` `[COLOR]` — Spring-loaded toggles, interactive playground callouts, warm dark/light transitions.
99. **Evil Martians** (evilmartians.com) `[COLOR]` — OKLCH perceptual colour systems: uniform contrast and vibrancy across themes, no muddy darks.
100. **Refactoring UI** (refactoringui.com) `[UI]` — Spacing scales, de-emphasis by contrast instead of tiny type, card depth without heavy shadows.
