# The Loop: design pass, 12 December 2026

Design only; text frozen; nothing deployed. Build: `library/_undeployed/loop-v5`. Skin and checks: `design/loop-v1/` (`skin.py`, `check-contrast.py`, `check-build.py`).

## Ten findings (worst first)

1. Leave was 4th–5th in the tab order on every page, and a dead button with scripts off.
2. The bar overflowed at 375px (about 432px of fixed controls).
3. The cover opened on red notification badges and a watching eye, preloaded at 130 KB, beside the line saying the book uses none of that.
4. Every heading and block faded in at the reading edge, the feed's own grammar; text arrived at half strength.
5. Crisis lines weren't tappable: text HOME to 741741, START to 678-678, 838255, 844-878-2274, 1-800-MY-RESET and 1-800-CALL-FBI, on the safety page and five chapters. `tel:` links lacked +1. The call list had four tiles.
6. The decoder, the book's main device, had 47 Copy buttons that copied instructions, and the app's words looked like any quote.
7. Tracked capital labels everywhere (THE SHORT ANSWER, DECODER, PART I).
8. Card soup: four coloured side stripes, and a thick top border on a rounded card.
9. The house seal had a gold glow.
10. The one-page book had 7 duplicate ids and no tappable numbers; search was silent with scripts off.

## Three directions

**A. The page that ends, finished** (refinement): v4's look, fixes only. *Steelman:* the owner chose v4 (LO10); least change, least risk. *Against:* no interactions; reads like any tidy site.

**B. Under glass** (picked): the book holds each piece of the machine still. The app's words sit on a slip in the phone's own system font, in a ruled tray; the book's reading hangs below on a hairline, ending on a closed ring. The bar carries the open loop (v4's refresh mark); chapters end on the ring without its arrow. Nothing moves until the reader presses. *Steelman:* shows the subject instead of decorating it, keeps v4's palette and faces, and its tools hand back the stopping cues feeds removed. *Against:* the slip's font varies by device; the hatch must stay quiet.

**C. Off air** (bold): broadcast sign-off, colour-bar parts, condensed display. *Steelman:* most distinctive; "end of transmission" is a real stopping cue. *Against:* costume, clashes with 13 accessible inks, breaks LO10, riskiest.

| | Fit | Distinct | Legible / a11y | Interactions | Risk (5 = low) | Total |
|---|---|---|---|---|---|---|
| A | 4 | 3 | 4 | 2 | 5 | 18 |
| B | 5 | 4 | 4 | 5 | 4 | **22** |
| C | 3 | 5 | 2 | 3 | 2 | 15 |

**Pick B**, with A's fixes and C's lesson that a page's end is a designed moment. It stays apart from At Will (memo paper), Silence (slate, whole rest) and Slow Take (green safety paper).

## What was built

- **Bar:** Leave first in the page, drawn right in wax, a real link to weather.gov with scripts off. Search becomes an icon at 440px and below. Seal flat and still; veil off.
- **Title:** part name beside a small ring; the question in Public Sans, not Fraunces italic; sentence-case labels throughout.
- **Decoder:** hatched tray, lifted slip in the system font, hairline to "What it's doing", part-ink ring at "What you can do". Copy hidden. The six decoders that describe rather than quote are drawn as a dashed grey sketch.
- **Blocks:** summary one quiet card; try a slip under a brass rule; warn and pull on 1px rules; sheets cut along dashes; recall questions on a ruled list whose ring fills when open, no score.
- **Chapter end:** the closed ring between hairlines, no words.
- **Cover:** large open loop, title at up to 5.5rem, stance, safety note, Start here, Search, Contents, Updates. The signed cover moved into Updates, small and lazy (owner's call).
- **Safety page:** seven tiles with a full wax border: 911, 988 (+ text), HOME to 741741, Trevor (+ START to 678-678), NCMEC, CCRI image-abuse line, 1-800-MY-RESET (+ text), all `tel:+1…`. MY-RESET dials `tel:+18006973738`.
- **Motion:** scroll reveal removed. Only a 0.97 press, the stop ring closing once, a step changing colour; all off under reduced motion.
- **Print, forced colours:** chrome hidden, link addresses shown, sheets on their own page; icon, ring and line fallbacks.

| Feature | Scripts on | Scripts off |
|---|---|---|
| Step through it (7 passages: feed ranking, eight stages, ad auction, money chain, lost pause, parlays, preference loop) | All steps visible; current in ink, rest grey; Back, Next/Finish, Show all; step announced | The full numbered list |
| Pick a place to stop (chapters with 3+ sections, not the safety page) | "After 'section'" puts a stop mark with the closed ring in the text; Remove; nothing saved | Not shown; the chapter's own end ring stays |
| Tap to call or text | 132 links on chapters (102 before); 122 on the one-page book (0 before) | Same: plain links |
| Print this sheet (4 sheets) | That sheet alone | The chapter, sheets on own pages |
| Wide tables | Labelled, focusable scroller | Scroll by touch |
| Search | As before | Note points to contents |

None counts, stores, scores or pulls to the next page (LO4, LO5).

**Engine** (both off by default): `TELIFY` lets a skin wrap `telify`; `TELIFY_ALL` applies it on the one-page book. Then `build-proof.sh longafter`: **PROOF OK: 108 files identical** (and `git checkout -- library/longafter`). At Will, Silence and Slow Take were rebuilt with no change in git.

## Skills, lenses and connectors

| Skill or lens | What it found | What changed |
|---|---|---|
| impeccable critique, audit | Findings 1–10 | Direction B; all fixed |
| impeccable detector (CSS expanded) | Before: rounded accent border, Fraunces, house glow | Border gone. Left: Fraunces (pinned, LO10) and the house ribbon's CSS; that ribbon is never placed here (no element, no `data-nf-reveal`) |
| typeset, optimize, web-perf | Fraunces italic (81 KB) on 76 pages just for the question; 108 KB italic TTF; cover preloaded | Fraunces italic needed on 0 pages; 24 KB woff2 italic; cover lazy |
| layout, adapt, apple-design, mobile-developer | Bar overflow; cover buried the words | Icon search; type-led cover; 44–72px targets; safe areas |
| colorize, quieter, distill, no-ai-slop, refactoring-ui, taste-skill | Stripes, capitals, glow, red as decoration | One card style, sentence case, flat seal; wax only for safety |
| animate, improve/review-animations, animation-vocabulary, find-animation-opportunities, emil-design-eng | Feed-like reveal | Removed; motion only on press |
| gsap-* | No library allowed; nothing moves at rest | Not used |
| delight, bolder, design-director, frontend-design, ui-designer, visual-storyteller, brand-guardian | v5 had no idea of its own | Specimen tray; open and closed loop |
| clarify, copy-editing | Copy on instructions | Copy hidden; typeface shows whose words |
| harden, better-accessibility, web-accessibility, ux-heuristics | Dead Leave, silent search, duplicate ids | Real link, noscript note, unique ids, live region, focusable tables |
| cognitive-design, information-architecture, site-architecture, ux-researcher, grill-me | Panicked readers scan for numbers; "where do I stop?" is the book's question | Tiles say who each line is for; stop mark offered, never prompted |
| ponytail, ponytail-review, ponytail-audit | Extra JS must earn its place | One 4.9 KB script built from existing markup |
| code-reviewer, architect-review, security-auditor | Engine edits must not move other books | Off-by-default switches; proof passed |
| test-writer-fixer, webapp-testing | No browser here | `check-build.py`, `check-contrast.py` |
| SEO skills (seo-audit, schema, ai-seo, programmatic-seo, llms.txt, link-building, directory-submissions) | Pipeline SEO stage | All checks pass; nothing changed |
| Other agents and skills (content-*, impeccable-* helpers, frontend-developer, pick-ui-library, prototype, ui-ux-pro-max, web-design-guidelines) | Nothing beyond the rows above | None |
| book-recall, deploy-site, session-wrap, find-skills | No deploy or commit in this pass | Not used |
| Artlist, Suno | No new image or audio; og look unchanged | Not used; og.png kept |
| Claude Docs, Netlify | Deliverable is this file; nothing deploys | Not used |
| dataviz | No charts in the book | Not used |
| sequential thinking | Planned inline | Not used |

## Results

- **Contrast:** 368 checked, 0 failures (light and dark; page, panel, card, glow and tray hatch; 13 inks; Leave; delta-E between parts).
- **Pipeline:** `pipeline.sh --book loop --fast` ends "fast run complete", exit 0; SEO, manifest and credits pass.
- **Structure** (`check-build.py`, 78 pages, all pass):
  - only the beacon is fetched from outside; no storage
  - unique ids; alt text, labels and button types present
  - Leave first; one h1; no skipped heading levels; landmarks
  - reduced-motion rule and focus styles on every page
  - no progress bar or counter; `tel:+1`; crisis text lines linked
  - no reading text hidden in the markup

| Page | Before (bytes / gzip) | After |
|---|---|---|
| index | 103,001 / 25,217 | 110,804 / 26,731 |
| variable-reward | 87,954 / 24,116 | 95,117 / 25,330 |
| if-its-happening-right-now | 101,984 / 26,817 | 110,070 / 28,191 |
| contents | 94,449 / 23,728 | 101,562 / 24,929 |
| search | 136,391 / 40,236 | 143,713 / 41,588 |
| all | 927,055 / 283,391 | 956,726 / 287,733 |

The HTML is about 1.2 KB larger gzipped (tools script and CSS). A chapter's first visit falls from about 307 KB to about 143 KB (no Fraunces italic; italic woff2 instead of TTF). The index no longer preloads the 130 KB cover.

## Needs a real browser (none on this machine)

1. Bar at 320, 375 and 440px: Leave, Help, search icon and seal (my arithmetic gives 367px at 375).
2. Specimen tray in light and dark, on iOS, Android and Windows system fonts; the dashed sketch slips.
3. Step through it on how-a-feed-decides and the-eight-stages-ported: sticky bar above the dock, scrolling, focus return, VoiceOver and TalkBack.
4. Pick a place to stop: the panel in the title row, the ring closing once, focus after Remove.
5. Safety tiles at 375px, dark mode, and that each dials or opens messages on a real phone.
6. Print preview: a-family-tech-agreement (sheet alone) and a whole chapter.
7. Windows High Contrast; reduced motion (nothing moves).

Suggested decision-log entry (LO18): Under glass adopted; reveal removed; cover moved to Updates (keep or drop); Copy off the decoder.

## Skills sweep (12 December 2026)

The Loop's pass named every skill, but four only in a catch-all row ("nothing beyond the rows above": pick-ui-library, prototype, ui-ux-pro-max, web-design-guidelines) and none of the seven impeccable commands below. Those were run now; the rest stand from the pass. The stance outranks every skill: nothing counts, scores, stores or nudges. No browser here. Rebuilt with `pipeline.sh --book loop --fast` (exit 0, "fast run complete"); contrast 368, 0 failures; check-build 78/78.

| Skill | What it found | What changed (or why nothing) |
|---|---|---|
| web-design-guidelines | The Vercel checklist, fetched and run over 78 pages. Both search boxes had spellcheck on (an enhanced spellchecker sends typed words to its maker's servers); the search page's box carried `name="q"`, so Enter with scripts off put the words in the address and the server's log; placeholder without "…"; 9 tables without tabular figures; hover colour not gated (colour only) | `spellcheck="false"` on the index box; new engine switch `SEARCH_SEALED`; placeholder ends in "…". Tabular figures left for a browser check of Public Sans's subset |
| ui-ux-pro-max | `--design-system` proposed a testimonials carousel and Google Fonts by CDN: rejected (a carousel is the feed's own grammar). Domain searches: focus not obscured (met: 88px top, 104px bottom), stepper patterns (its "step 2 of 7" is the count the stance refuses; the pass's "Step n of the list" stays) | Nothing |
| pick-ui-library | No library, as expected: the step-through and stop mark are 4.9 KB of plain JS; motion or Sonner would add a dependency and motion the book refuses | None |
| prototype | Would build three versions of "Pick a place to stop" (a list of sections, a mark dragged into the text, one button per heading) behind the picker; needs a browser | Not run |
| review-animations, web-perf (re-run on the house script) | The skin hid the house veil, but the house still held every internal link 190ms in browsers without view transitions (older iPhones), behind a veil it never shows | New engine switch `HOUSE_VEIL = False` removes the wait |
| impeccable shape | The brief exists (three directions with cases for and against); nobody to interview in this run | Read, not run |
| impeccable onboard | First value: the safety note, Start here and the short answer. **Finding:** this book has a router chapter (where-are-you-right-now), as the other three do, but its index offers no doors into it; a reader is one tap further from their situation. Doors are an offer, not a nudge, so the stance would allow them; the pass chose a short cover | Nothing: the owner's or the next pass's call |
| impeccable overdrive | Needs proposals, a pick and a browser; any spectacle would be the machine the book takes apart | No spectacle |
| impeccable init | The repo's PRODUCT.md is the Pattern Decoder's; this book's truth is BOOKS.md and the decision log (LO entries) | Not written: needs the owner's answers |
| impeccable document | DESIGN.md would duplicate the palette `check-contrast.py` reads from `skin.py` | Not written |
| impeccable extract | Shared patterns listed in the audit. One difference found: The Loop's print-one cleans up only on `afterprint`, while the other three also clean up on the next tap, for browsers that skip `afterprint` | Listed, not extracted |
| impeccable live | Needs a browser and a dev server | Not run |

**Still needs a browser:** page changes in Safari 16 (no wait); a second, whole-page print after Print this sheet on iOS (the `afterprint` gap); search with scripts off.
