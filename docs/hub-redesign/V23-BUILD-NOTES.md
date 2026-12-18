# Homepage v23 source → hub v21 (2026-12-18)

Source: `design/hub-v23/` (template.html, home.css, home.js, data.json, img/). Build: sites.json hub.buildCommand.
Book copy: `docs/hub-redesign/BOOK-COPY.json` (owner framework: `DESCRIPTIONS-FRAMEWORK-OWNER.md`).

## Bugs found by Playwright and fixed this round
- Hero size variables (`--h`, `--w`) lived on `.art`, but `.hero` padding and `.chip` read them: the calc was invalid,
  so on phone and tablet the headline ran up under the wordmark and across the art, and the chip glow sat off-screen
  (desktop: never lit). Now declared on `.hero` at every breakpoint.
- `.cov{position:relative}` in the finish block overrode `position:absolute`, which turned `bottom:16px` into a
  16px upward shift: covers were clipped by the phone rail and floated off the shelf line elsewhere. Removed.
- Lamp: a pointer outside the art (or a synthetic one at 0,0) parked the light off the image. Now it returns to the chip.
- Book sheet order: the statement was hidden on a phone's first tap and the Read button sat below the modal on
  desktop. Now: cover + title, statement, who it is for, Read, Previous/Next, then what is inside and the quote.
- Stale relative `@font-face url(fonts/…)` rules 404'd; build_home.py now refuses any relative `url()`.

- Link diff against the live homepage: /press (The Press) and /resin (The Casting) were only reachable from the
  old menu and the new page had dropped them. Restored under the Portals and in the footer index; release-check guards both.

## Independent critique (Sonnet impeccable-finish-reviewer, 2026-12-18): verdict "ship after fixes"
Checked each claim against the screenshots before acting. Fixed: the look-up list had no CSS at all (browser bullets,
outside the gutter) and is now a hairline index, 2 columns on phone and 3 on desktop; word spacing on display headings
(.06em); Sources heading touching its card; Portals links stranded at the bottom on desktop; a fade cue when the
desktop book sheet scrolls. Not changed, owner's call: the hero art (the brand figure with the NFC chip) is the
owner's own brand image; an illustrated Sources cover (the card is a typographic cover today); a "show all" row on
the shelf groups.

## Checks (scratch `v23/check.js`)
Phone (iPhone 15), 768, 1440, phone and desktop with reduced motion: 0 page or console errors, 0 failed requests,
no horizontal overflow; the only opacity-0 elements are the cover sheen layers (intended).

## Not done
- Other ~20 sites still carry the Cloudflare beacon until each is rebuilt and redeployed (release-check now fails them).
- A second agent's design critique of this round (owner rule) was not run: subagent capacity ran out earlier.

## 2026-12-18, order 11 (v23.2 / v23.3, still v21 in sites.json, not deployed)

Owner order: one-line hero statement under each book, the full Noble Father Creations logo on the main screen, 10 more high-end effects, the best easy-reading sophisticated font.

- **Font:** Newsreader (Production Type, OFL, variable opsz 6–72, wght 250–600) replaces Fraunces for display and reading. Chosen from specimens against Literata, EB Garamond, Crimson Pro, Fraunces and Source Serif 4. The candidates are kept with their licences in tools/fonts/. Public Sans stays for UI text. About, Sources and Topics keep Gloock (unchanged).
- **Shelf lines:** `shelfLine` in BOOK-COPY.json, ≤10 words, Newsreader italic under each title and in the sheet.
- **Logo:** design/hub-v23/img/wordmark-900.webp (from design/brand/wordmark-white.png, specks removed), used as a CSS mask with an ivory-to-brass gradient. It is the hero crest top-left and the bar mark. The crest hands off to the bar on scroll.
- **10 effects** (all with reduced-motion fallbacks, verified in Playwright with both settings):
  1. gold-leaf sweep on the crest
  2. crest-to-bar handoff
  3. cover tilt toward the pointer
  4. magnetic primary button
  5. brass rule drawn under headings
  6. hero drifts out on scroll
  7. page steps back when a sheet opens
  8. sheet cover swings in
  9. footer signature ink reveal
  10. brass arrival pulse on in-page jumps, with an animated focus ring
- **Found and fixed:** the footer index, the note form and the social links had no CSS at all since the first v23 commit. Nothing had checked the footer.
- **Independent critique** (Sonnet, impeccable-finish-reviewer). Fixed after checking each claim:
  - the bar mark used a different logo
  - phone CTA below the fold (722 > 659 on iPhone 15, now 657)
  - shelf and sheet lines looked like captions
  - the sheet top grazed the bar
  - dead column under the sheet cover (now sticky)
  - faint form fields
- **Rejected:** hiding the bar while a sheet is open. "Leave now" must stay reachable.
- **Not acted on:** Newsreader weight on category rows (taste call); a hero parallax.
- **The reviewer's honest point:** only about four of the ten effects are obvious to a visitor. The rest are finishing polish.
