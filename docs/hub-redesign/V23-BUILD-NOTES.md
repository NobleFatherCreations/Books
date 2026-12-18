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
