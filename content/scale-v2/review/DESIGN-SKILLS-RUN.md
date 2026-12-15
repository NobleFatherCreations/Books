# Design pass: what each skill was run on, and what it changed (2026-11-30)

Corrects an earlier claim: the first design round used design-director and the impeccable-finish-reviewer agent only. The other skills were listed but not run. They were run afterwards, in the order below. Words stayed frozen throughout (`text-diff.py check` shows only new interface strings).

| # | Skill | What I ran | Result | Changed |
|---|---|---|---|---|
| 1 | design-director | Rescue track: gates on 6 pages x 3 profiles, contact sheets read, guards, one fresh critic | 18/18 gate runs pass | cover, header, kit cards, crisis find-help, print |
| 2 | impeccable (finish reviewer agent) | fresh critic on frames | scores 2-4; 9 material faults | all 9 fixed (seal, header, badge, ramp, labels, print, tables, cover action, find-help) |
| 3 | impeccable (detector, polish) | `detect.mjs` on built pages and skin-b.css | thick accent border on a rounded card (2 places), zero-offset glow in the shared catalogue seal | border faults fixed; the glow lives in the shared site-wide catalogue chrome and is left (not this book's code) |
| 4 | frontend-design | read against the design plan; checked for default tells | tracked all-caps labels read as template chrome; one accent kept | try/ask labels set in bold sentence case; ramp made one accent in seven steps |
| 5 | taste-skill | read; it builds company sites (photos, scenes, hover lift on cards), so most of its kit does not apply to a safety book with a fixed concept | applied only: equal content edges, no captions under images, nothing tilted or staggered (all passed in the gate) | nothing needed |
| 6 | apple-design | checked response, interruptibility, reduced motion, materials, tracking | header hide/return is a short transition, instant on focus, none under reduced motion; reduced-transparency and contrast preferences were missing | added `prefers-reduced-transparency` and `prefers-contrast: more` |
| 7 | emil-design-eng | scanned CSS for `transition: all`, ease-in, scale(0), transform on hover, long durations, press feedback | none found; press feedback already present; hover rules are colour only | nothing needed (verified) |
| 8 | cognitive-design | 3-question check (attention, memory, clarity) on cover, chapter, kit, crisis | cover has one focal point plus the danger notice; chunking by cards; crisis page leads with the five conditions | no change |
| 9 | refactoring-ui | diagnostic: hierarchy, spacing scale, radii, shadows | radii sprawl (2,3,5,10,14 px mixed with 4,6,8,12) | snapped to the 4/6/8/12/pill scale in this book's CSS; shared shell untouched |
| 10 | ux-heuristics | Trunk test and Nielsen checks | every page shows site, movement and chapter, search and Leave; fear exit one tap away; "Find help" now also in the crisis dock | no further change |
| 11 | web-accessibility | WCAG 2.2: focus visible, focus not obscured, target size, reduced motion, forced colours | forced-colors support missing; 24px targets fine; scroll padding present | added a forced-colors block (system colours for boxes, badge, cards, ramp) |
| 12 | better-accessibility | same walks plus names, announcements, zoom | no outline:none, skip link and main present, zoom not blocked; badge made 44px; axe 0 on all 73 pages | badge tap target, forced colours, contrast and transparency preferences |
| 13 | web-design-guidelines | fetched the live Vercel guidelines and checked built pages against them | missing touch-action and tap highlight; theme-color did not match the page background; two trailing-off "..." in one quotation | added touch-action: manipulation, a chosen tap highlight, theme-color #111214; the quotation's "..." left because it is frozen wording (note for a later typography pass) |
| 14 | web-perf | measured with the pipeline's browser run (no DevTools MCP here) | cover LCP 0.84s, chapters 0.88s, CLS 0, 118-149 KB, 5 requests, no render-blocking CSS (inline) | phone-sized cover image earlier cut LCP from 1.47s |
| 15 | webapp-testing | Playwright scripts: 31 guards, console and request checks | all pass | guards live in `design/scale-v5/check-design-pass.mjs` |
| 16 | find-animation-opportunities | the gate (frequency, purpose, speed, function) over the whole book | see below | none added |

## find-animation-opportunities: verdict
Opportunities that survived: none worth adding. The book is read at 2am, often by someone frightened; restraint is the design.
Considered and rejected:
- Accordion height animation on movement cards: used once per visit, fails the function test because it delays reading.
- A staggered entrance on the kit's nine cards: occasional page, but decoration on a safety tool; fails purpose.
- Animating the seven-step ramp: fails the reduced-motion budget and the "one moving part" is the reader's own attention, not the screen.
- Anything on the crisis page: no effects there by rule.
Already present and correct: press feedback on buttons, header hide/return, quizzes revealed in fours on tap.

## Honest limits
- Guards for the critic's fixes were written after the fixes; the critic's frames are the evidence that those faults existed.
- No real-device check yet: touch feel, a real phone's layout, Leave on a real device and discreet mode are on the phone card after release.
- Lighthouse / DevTools MCP was not available; performance numbers come from the pipeline's Playwright run.
