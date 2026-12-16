# Scorecard (critic, evidence only)

Idea (one sentence): a calm, warm-parchment "safe room" homepage for a free library of books and tools on manipulation and coercive control, with a handmade glowing resin pendant as the tactile signature object and a Leave-now exit always in reach.

## Scores
| Area | Score | Evidence |
|---|---|---|
| Design | 7.0 | d-01-hero: high-contrast Didone display, gold eyebrow, one gold CTA, book-stack-on-shelf plus pendant; coherent palette and measure. d-04/d-06: ~65-char reading column, drop cap, hairline rules. Costs: d-02 book rows fill only the left 60% of the width and leave a dead right half; d-01 shelf slab with a lone "Hold or Tap to Charge" label looks empty; book covers (illustrated) clash with the quiet editorial shell; d-04..06 is a long wall of text. |
| Usability | 7.0 | keyboard.skipLinkFirst true, noVisibleFocus [], stuck false; "Leave now" and Calm/Candlelight in the top bar (d-01, m-01); LCP 204 ms desktop, 664 ms throttled phone, CLS 0/0.002, scrollFps 60/60. Costs: h-03 "Listen to Shae's 10-minute..." is in hover.noHoverChange (primary, no reaction); hover.covered lists the Sovereign Divine Feminine card as covered; 404s for /festival, /playbook, /faith, /music in failed[]; m-01 header has no wordmark-to-nav room (Menu collapse OK) but phone hero pushes the visual below the fold; mobile loadMs 10.9 s (2.5 MB images). |
| Creativity | 6.5 | The charge-the-pendant hold interaction (h-06 moves opacity+transform) and the calm/candlelight/meditate controls are specific to this subject and not a template. But the page structure (hero, topic chips, shelves, long essay) is a known pattern; no signature moment beyond the pendant. |
| Content | 8.0 | d-04/d-06: first-person voice, specific, non-lecturing, honest about scope ("I'm not a guru"). Real titles and covers (d-02). Straight claims on price/availability. Only WARN: one em dash in the lede (d-01, m-01). |
| Overall (0.4/0.3/0.2/0.1) | 7.0 | 0.4*7.0+0.3*7.0+0.2*6.5+0.1*8.0 = 2.8+2.1+1.3+0.8 = 7.0 |

## Developer areas
| Area | Score | Evidence |
|---|---|---|
| Semantics/SEO | 8 | audit 0 FAIL; one h1 (desktop.h1); unique descriptive title; sitemap.xml, robots.txt, llms.txt present in listing (d-91). |
| Animations/Transitions | 6 | Hover: 5 of 6 primary targets move (transform/boxShadow) and colorOnly is empty, good; h-03 has none, h-04 only masked. d-90..d-92: page transition frames are not usable evidence (d-91 is a server directory listing, a test-routing artifact of "/" ); no continuous transition proven. Reduced motion calm (reduced.moving false). |
| Accessibility | 8 | axe violations [], serious 0; skip link first; every stop has a visible focus (k-*); reduced.hiddenText 0; contrastNeedsReview 3 to clear; small targets 23 px link and 20 px licence link (smallTargets). |
| WPO | 6 | Page ~2640 KB, images 2521 KB (under the 3 MB line but heavy); JS 15 KB gz; LCP 204/664 ms; CLS ~0; but mobile loadMs 10982 ms on throttled 4G. |
| Responsive | 8 | m-01, m-04: no overflowX, no offenders, readable 390 px type, clear Leave-now/Menu header; hero visual dropped under the copy and cropped by the pendant at the right edge (m-01 bottom). smallTargets 22 px link. |
| Markup/Meta-data | 8 | audit 0 FAIL; og.png exists; lang and viewport pass. Cloudflare beacon CORS noise on localhost is environment, not scored. |

## Visible defects
- d-02: right 40% of the Books shelves is empty beside two-book rows.
- d-01: the shelf slab under the books is a blank beige block with one small label.
- d-91: navigation landed on a bare "Directory listing for /" (logo href "/" resolved on the test server; check that it is correct live).
- m-01: pendant overlaps the third book at the bottom of the hero.
- 404 targets in report.failed: /festival, /playbook, /faith, /music.

## Top 8 fixes (most gain first)
1. d-02: fill the book shelves (grid of 4 to 5 covers or a feature plus list) so the right half is not empty; +0.4 Design.
2. Hover: give h-03 (guided meditation link) and h-04 a motion response (underline draw, arrow nudge, lift) so noHoverChange is empty; +0.3 Animations, +0.2 Usability.
3. Fix the 404 internal links (/festival, /playbook, /faith, /music in report.failed) or confirm they are proxy routes live; +0.3 Usability.
4. d-01: replace the empty shelf slab with a purposeful treatment (caption row, book labels, or shorter slab) and keep the pendant from overlapping the book on phone (m-01); +0.3 Design.
5. WPO: convert the cover images to AVIF/WebP at display size and lazy-load below the fold; target page <1.2 MB and lower mobile loadMs (10.9 s); +1 WPO.
6. Creativity: carry the pendant's "charge/glow" idea into one more moment (a section that warms up as you scroll, or the Candlelight mode shown in a screenshot); +0.5 Creativity.
7. Break up the long essay (d-04..d-06) with a pull quote or marginal note and a visual pause; +0.2 Design.
8. Raise small targets (211x23 and 118x20 links in smallTargets) to 24 px minimum and clear the 3 contrast "needs review" items; +0.5 Accessibility.
