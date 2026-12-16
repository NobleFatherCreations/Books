# The Loop (v6 restyle, local build): jury score
Estimate, not affiliated with Awwwards. Independent critic (fresh subagent, evidence only), from 3 page folders (home, loop, search), 16 Dec 2026. Local build served at `/loop/` on a test server.

**The idea, as the critic read it:** a free, plain-spoken book about how feeds and ad systems hold attention, built as a deliberately un-manipulative reader (no streaks, no tracking, Leave button, crisis numbers, a panel of what the page can see).
**Critic overall: 7.1** (0.4 x 7 + 0.3 x 7 + 0.2 x 7 + 0.1 x 8), critic's own numbers, unadjusted.
**Jury estimate: about 8.2** (critic + 1.1 offset from calibration.md). Treat this as an upper figure: see limits below.
**Band:** Site of the Day range by the offset formula, but see limits.

| Criterion | Score | Evidence |
|---|---|---|
| Design (40%) | 7 | home/d-01-hero: Fraunces display, one paper palette, orbit diagram around cover. Held back by uniform contents column (d-03..06), crowded hero. |
| Usability (30%) | 7 | 60 fps, LCP 1344 ms, CLS 0. skipLinkFirst false, Search noHoverChange, search placeholder clips at 390. |
| Creativity (20%) | 7 | Book refuses the mechanisms it describes; "What this page can see" panel. Rest is a conventional index. |
| Content (10%) | 8 | Plain-voice contents questions, real disclaimers and numbers. |

| Developer | Score | Evidence |
|---|---|---|
| Semantics/SEO | 6 | 0 FAIL, 446 WARN (no robots/sitemap on test server, 404 no h1). |
| Animations/Transitions | 5 | noHoverChange Search; colorOnly on Leave/NF/Discreet/The Loop; transition frames identical to destination. |
| Accessibility | 6 | 1 serious axe (`.nf-seal`, pre-existing house chrome); skipLinkFirst false (Leave deliberately first); reduced.hiddenText 22 (closed house nav panel). |
| WPO | 8 | ~345 KB heaviest page, LCP 1344, CLS 0. |
| Responsive | 8 | no overflow; one small target "Sources 69x21" in this run's report. |
| Markup/Meta-data | 6 | no favicon link on test server; OG/Twitter not evidenced. |

## Fixes the critic ranked
1. Real hover treatment on pills/Search/text links (not colour-only).
2. A page transition (cross-fade or shared element).
3. Skip link first vs Leave first (owner decision), fix `.nf-seal` name, check hiddenText 22.
4. favicon, robots, sitemap, 404 h1 (some are test-server artefacts).
5. Vary the contents rhythm; move telemetry panel and Display below the CTA.
6. Search placeholder clipping at 390; Sources tap target (my own probe after the last fix found it at 44px; the jury run still lists it: re-check).
7. Repeated Q&A sentences.

## Limits (honest)
- The critic opened about 20 of about 110 PNGs and said so.
- No chapter reading page was evidenced (the crawl produced test-server 404 folders, which I removed from the evidence). Reading typography, drop cap, landmarks and the cadence visualiser were NOT judged.
- Light mode only (headless default); the dark Instrument mode was not in this evidence.
- Motion feel (spring toggles, scroll rotation, clip reveals) cannot be judged from stills.
- 7.1 is the number to trust; the 8.2 is the offset formula and probably generous given the thin coverage.
