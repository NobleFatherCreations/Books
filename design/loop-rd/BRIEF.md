# Brief: The Loop (test run of the redesign process, 19 Dec 2026)

## Subject and reader
The Loop, "The machine that learns you": a free book in 74 chapters across nine parts (Part I "The machine that has
no motive" to Part IX "The counter") on how feeds, apps and ad systems are built to hold attention, what that does,
and what a reader can change. Readers: adults and parents on a phone, often tired or worried, some arriving in a crisis
(sextortion, gambling, a partner tracking the phone) through the "If it's happening right now" page.

## Must keep
- Leave button always visible at the top (and the bottom bar on the safety page); Escape twice clears the page.
- Discreet mode; Help; Search; "Just the steps" and "On this page" on the safety page; crisis numbers as tappable links.
- The book's stance, in its own words: "no streaks, no progress bar, no badges, no saved place, nothing stored on your device."
- Every chapter URL under /loop/; the contents page by part; the whole book on one page; sources; the Pattern Decoder link.
- Frozen words: chapter text, crisis text and legal footer are not edited by the design.
- Light and dark themes; reduced motion; self-hosted fonts; no outside requests except the Cloudflare beacon.

## Must not
- Any progress, position or completion device (bar, "N of 74", ticks, "read" marks), streak, badge or stored state.
- Motion the reader did not cause; scroll-jacking or smooth-scroll on reading text; a preloader or intro.
- Anything that makes the safety page slower, busier or harder to leave.
- The rejected look "The Plate" (OWNER-TASTE, 18 Dec 2026) or anything close to it.

## Conflicts settled
- Owner's standard 4 (a signature tactile interaction) against the book's stance (nothing that pulls the reader on):
  adapted. The signature may only answer the reader's hand and must stop when the hand stops; it never counts, rewards
  or remembers. The owner sees this at the pick gate.
- Owner's standard 3 (a cross-book thread) against "nothing stored, no tracking": no conflict; it is plain links.

## Live state
Live at noblefathercreations.com/loop, v5.1, source `library/loop/` (docs/STATUS.md: MATCH, 0 of 79 pages differ).
Stranded branch `claude/upbeat-edison-4hgmav` (Loop v6 jury work, 16 Dec) is not merged. This run builds nothing
past three direction screens; nothing is deployed.
