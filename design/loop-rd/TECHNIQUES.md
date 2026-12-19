# Techniques, The Loop

Sources: the six idea files (`ideas/*.md`), catalogue files under `docs/design-catalogue/` (numbers are file and section),
measured references in `REFERENCES.md`. Directions A (cabinet), B (till roll), C (card drawer) are in `directions/DIRECTIONS.md`.

| category | technique | USE or NOT | which skill or reference it came from |
|---|---|---|---|
| display type | A literary display serif per direction, tracked -0.02em at 48 px and above: Gloock (A), Instrument Serif (B), Bodoni Moda (C) | USE | apple-design (tracking by size); frontend-design (type as the active element); 06 s.11; OWNER-TASTE standard 1 |
| display type | Condensed grotesk poster type, all caps | NOT | rejected look (orange condensed poster), OWNER-TASTE |
| reading type | Screen serif for reading, 18 px phone minimum, 1.55-1.6 leading, about 68 characters: Source Serif 4 (A), Newsreader (B), Literata (C) | USE | ui-ux-pro-max (65-75 ch, 1.5-1.75); Ciechanowski (about 70 ch) and Practical Typography (71 ch, 1.45) measured in REFERENCES.md |
| ground and colour | One paper or metal ground per direction, one ink, one red that means only "Leave" | USE | frontend-design (one red, one meaning); 07 s.2 (Budget: one accent) |
| ground and colour | Cream ground with terracotta or amber accent | NOT | frontend-design calibration trait 1; ui-ux-pro-max palette refused as off-brief; the live look |
| page structure | Single reading column on phone; on desktop the figure column beside it, not empty margins | USE | Ciechanowski figure-in-prose (REFERENCES.md); taste-skill (equal edges); GENERIC.md (column pinned left) |
| navigation | Words not icons: "Contents", "Search", "Leave this site"; skip link then Leave as the first two Tab stops | USE | ui-ux-pro-max (skip link, no icon-only buttons); GENERIC.md ("NF" disc, refresh-arrow mark) |
| navigation | Hamburger menu hiding the contents | NOT | 06 s.52 (hamburger-everything, mystery icons) |
| signature interaction | One drag that answers the thumb 1:1 and stops dead on release, with a button and keyboard twin | USE | emil-design-eng (no momentum, stop on release); apple-design (1:1 tracking, pointer capture); ui-ux-pro-max (WCAG 2.5.7) |
| scroll and motion | Native scroll only; nothing moves because the page scrolled; no entrance fades or staggers | USE | BRIEF.md stance; OWNER-TASTE standard 2; 07 s.8 (scroll-jacked slideshows, uniform parallax) |
| scroll and motion | Lenis smooth scroll, GSAP ScrollTrigger reveals | NOT | standards.mjs (Lenis fails on reading text); taste-skill and ui-ux-pro-max scroll reveals refused as off-brief |
| imagery and texture | The subject's own objects drawn as flat SVG with mass (reel strip, receipt edge, card rules), no stock photographs | USE | 07 s.1 F3 (give the figure mass); STRATEGY "Only here" |
| micro-details | 100 ms press highlight on pointer-down, 10 px hit padding, hover only under `(hover:hover)` | USE | apple-design (response, hit padding); emil-design-eng (press 100-160 ms, hover gate) |
| contents page | All 74 chapters as one dense list a thumb can scan; parts by material or tab, not coloured tags | USE | ui-ux-pro-max (density split); frontend-design (parts as paper stocks); GENERIC.md (default per-part tag colours) |
| chapter opening | The mechanism named first in the direction's own object (cabinet plate, itemised receipt, typed card), then prose | USE | ideas/CONCEPTS.md seeds 1, 2, 5; 06 s.34 (thesis statement, chapter title) |
| chapter ending | A visible stop: torn edge, end of card, closed panel; no "up next" autoplay | USE | ideas/CONCEPTS.md seed 12 (stop cue kept); 06 s.52 (autoplay, infinite scroll traps) |
| dark theme | Designed dark ground per direction (unlit cabinet, night counter, steel drawer), not an inverted page; contrast checked AA | USE | GENERIC.md (dark mode is just inverted); apple-design (contrast-more mode) |
| discreet or safety look | Discreet mode and the safety page set like a plain leaflet: numbered steps, no figure, no script needed | USE | ideas/CONCEPTS.md seed 4 (leaflet kept for safety page); 07 s.7 R4 "Quiet crisis-safe"; GOV.UK in REFERENCES.md |
| print | Print style drops the figure, keeps text, links printed as words | USE | 06 s.34 (share/print); BRIEF.md must-keep |
| share card | One still image per direction of its object with the title, made at build, no script | USE | 06 s.50 (social devices), BRIEF.md (URLs kept) |
| share card | Share counters or "share your progress" | NOT | 06 s.51 gamification; BRIEF.md must-not (no progress or streaks) |
| signature tactile interaction | Reel (A), pulled receipt (B), lifted card (C); reduced motion: lines listed, all printed, both faces shown | USE | OWNER-TASTE standard 4; apple-design and emil-design-eng reduced-motion forms; standards.mjs [data-signature] |
| cross-book thread | One quiet line at the foot of every page linking the library and the Pattern Decoder, marked `data-thread` | USE | OWNER-TASTE standard 3; standards.mjs [data-thread] |
| surface and texture | Faint material texture drawn in CSS (thermal banding, card rules, brushed panel), never grain over text | USE | 07 s.1 F11 (text on texture); 06 s.21 surfaces |
| surface and texture | Glass blur header | NOT | apple-design idea (solid paper header); GENERIC.md (default blur wash) |
| first paint and exit | HTML text readable with no script, font fallback sized to match, no preloader; one fixed Leave control marked `data-exit`, 44 px+, Escape twice still works | USE | OWNER-TASTE standard 2; standards.mjs; GENERIC.md (two Leave buttons); BRIEF.md must-keep |
