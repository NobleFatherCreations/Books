# Homepage v24 "Gallery Atelier": status against the owner's directive (2026-12-16)
Built through `bash scripts/seo/build_home_pipeline.sh` (scripts/seo/build_home.py, design/hub-v24/home.css, home.js). Not deployed, not merged.

DONE and checked this round (scripts/verify-home-v24.cjs, 111 assertions, ALL PASSED at 1440x900, 390x844, 320x568, 200% zoom stand-in, Daylight and Candlelight):
- 0 console errors/warnings (beacon request blocked in test), cold load 190-400 KB (<850), CLS 0.000, zero storage/cookies, no horizontal overflow, no edge-clipped text, phone tap targets >=44px (outside running prose), min font 15px, "gas" search finds Gaslighting and keeps #tools, Candlelight toggle, keyboard charge ring, book drawer via replaceState with "Click to read" above the synopsis, Esc closes drawer without leaving, 88788 link uncovered.
- Founder story identical to content/about.md (7,837 characters compared), pull-quote added after the paragraph, aria-hidden.
- Screenshots in audit-home/ (Daylight and Candlelight, desktop and phone).

NOT DONE / UNPROVEN:
- Owner's list of 13 audit categories was never supplied; no "10/10" claim is made.
- 60fps on a phone cannot be measured in this container (no GPU); unproven.
- The signature reveal is a clip-path wipe on the PNG, not an SVG stroke-draw (no vector signature exists; no potrace here).
- "Hold or Tap to Charge": the night photo is tinted teal with a CSS hue-rotate; the pendant photos are real but the glow colour is adjusted.
- Workshop status/pricing: no price data exists in the repo, the page points to /portals for availability and prices.
- The Press and The Casting cards are not links (no URL in the repo for them).
- "Read Chapter One" wording replaced by "Click to read" (the standing ban on the word chapters, plus the owner's earlier "Click to read").
- All new copy needs owner approval: section headings, "Worn in the light" supporting line, Workshop paragraph, music card text.
- The Listening Room card plays /media/now-playing.mp3 (same host); the 176 songs are hosted on another site so are not streamed here.
- Pendants in hero and Workshop conflict with the earlier "pendants only on the Portals page" correction; the newest directive was followed.
- Blind jury pass 4 result: see .jury/127.0.0.1-4400/scorecard-critic.md.
