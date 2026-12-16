# Homepage v25 "surgical elevation": status against the owner's order (2026-12-16)
Built through `bash scripts/seo/build_home_pipeline.sh`. Not deployed, not merged, no PR.

NOT DONE / UNPROVEN (first):
- The owner's list of 13 audit categories was never supplied. No "10/10" claim is made. The only score is the blind critic's: 6.9 overall on the pre-round-2 build (pass 5; pass 4 was 7.0). That is Honorable Mention range, NOT Site of the Day. Round-2 fixes (below) were NOT re-scored by a critic.
- "Better written" book descriptions: the font, layout and background were redesigned; NO sentence was rewritten (lede, body, list and who-it-is-for reuse the existing text). New copy needs the owner's approval first.
- 60fps on a phone cannot be measured here. Page is about 2.5 MB if every image loads (cold load 188-205 KB). Images not re-compressed.
- Blind-critic points still open: no single signature moment beyond the new Candlelight light-spread (View Transitions, circle from the button) which the critic has not seen; page-transition evidence missing (test server); the 404s it saw (/playbook, /nfc/) are the bare test server, not the live site; the em dash in the lede is the owner's own text.
- The Press and The Casting cards are not links (no URL in the repo). No prices exist in the repo.
- Signature is a clip-path wipe, not a stroke draw.

DONE and checked this turn (scripts/verify-home-v24.cjs, 118 assertions, ALL PASSED after the last edit; 1440x900, 390x844, 320x568, 200% zoom stand-in, Daylight and Candlelight; npm run doctor healthy before the last two edits and must be re-run at commit):
- Hero pendant, charge ring and plinth removed everywhere (a check fails if any return). Three books (The Fractal, The Long After, The Sovereign Divine Feminine) float asymmetrically with spine crease, cream page edge, layered shadows, pointer lift under hover+fine pointer.
- Library: one full-width grid, 4 columns at 1440 and 2 on phone; shelf names became dark title plaques inside the grid.
- Workshop: gallery-framed Portals link card (/portals, returned 200 live), four equal atelier cards: The Press, The Casting, The Listening Room, How to Program NFC Tags.
- Book drawer: each book has its own atmosphere taken from its cover colours, drop-cap lede, diamond list, "Who it is for" panel.
- Backgrounds layered in both modes (hairline grid, blooms, grain, per-section atmosphere, scroll-linked skylight). Underline sweeps, radial card edge light.
- Blind critic pass 5 saved in .jury/127.0.0.1-4400/scorecard-critic.md; pass 4 in scorecard-critic-pass4.md.
