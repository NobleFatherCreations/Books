# References: The Loop

Four benchmarks from the Top 100 across five tags (two Gold Standard studios, two gap-fillers), plus two references
from outside the web. All numbers below were measured on 19 Dec 2026 by `scripts/redesign/measure-benchmarks.mjs`
(`references/benchmarks/measured.json`), not copied from the list.

### Bartosz Ciechanowski
tags: INTERACTION, TYPOGRAPHY
seen: screenshot references/benchmarks/2-page-bartosz-ciechanowski-page/desktop.jpg (the mechanical-watch article)
measured: 704 px reading column; IBM Plex Sans 19.2 px, line height 1.6 (30.7 px), about 70 characters a line; body
`#444444` on `#F8F8F8` (9.2:1); headings Inter 38.4 px, so heading to body is 2.0; 93 separate small canvases in one
article, each a model the reader scrubs; no smooth-scroll, no scroll-jacking, no preloader.
steal: the model sits inside the prose as a figure, still until a finger moves it, and the paragraph refers to it.
why here: Job ("understand one mechanism well enough to change one thing") and First screen ("a first act the
reader's own hand can try").

### Studio Freight / Darkroom
tags: MOTION, TYPOGRAPHY
seen: screenshot references/benchmarks/019-studio-freight-darkroom/desktop.jpg and 19-page-studio-freight-darkroom-page/desktop.jpg (darkroom.engineering)
measured: 966 `clamp()` font sizes in the CSS (every size is fluid); display face jjannon at 42 px on studiofreight,
AS Therma at 200 px with -10 px tracking (-5%) on darkroom; Lenis on the page; light ground `#FEFDFC`.
steal: one fluid type scale written entirely in `clamp()`, with display tracking tightened in proportion to size.
why here: Feeling "lucid": a disciplined scale reads as calm. Lenis is not taken: reading text scrolls natively.

### GOV.UK Design System (Exit this page)
tags: UI, NAV
seen: screenshot references/benchmarks/95-page-gov-uk-design-system-page/desktop.jpg
measured: GDS Transport 19 px, line height 1.32, `#0B0C0C` on `#FFFFFF` (19.6:1); headings 24 px bold (ratio 1.26);
one blue `#1D70B8`; 1 px `#CECECE` rules; the exit control's own size could not be read by the script (selector
missed), from the design system's own guidance: a full-width red button that stays at the top of the viewport.
steal: the way out is one fixed control with one meaning, never duplicated on screen.
why here: Site map "Way out: Leave (top, always)"; the critic found two Leave buttons on screen at once.

### Practical Typography
tags: TYPOGRAPHY
seen: screenshot references/benchmarks/78-page-practical-typography-page/desktop.jpg (line-length page)
measured: valkyrie-text 21.84 px, line height 1.45, 71 characters a line, `#000000` on `#FFFFFF`, 652 px column.
steal: the reading measure set by characters (65 to 72), not by a pixel width.
why here: Content "Chapter: reading comfort matters most".

### A printed paperback page (outside the web)
tags: TYPOGRAPHY, NAV
seen: not reachable as a site; from the object (a Penguin Classics page: running head, folio, chapter opening drop).
measured: could not, no instrument here; the convention is text block about 60% of page width, folio at the foot.
steal: the page ends. A visible bottom, a folio, a running head that tells you where you are without counting.
why here: Only here "the stop cue a printed page gives and a feed removes".

### The slot-machine reel and casino floor (outside the web)
tags: INTERACTION
seen: not reachable, from Natasha Dow Schull, Addiction by Design (2012): reels, near-miss, "machine zone".
measured: could not; the book's own figure is spins every three to four seconds with no natural stopping point.
steal: show the reel's mechanism with the reward taken out, so the reader sees the machine instead of feeling it.
why here: Only here "the variable reward of a pull-to-refresh", and the stance (nothing that pulls the reader on).
