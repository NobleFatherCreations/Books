# ui-ux-pro-max, The Loop

Run on 19 Dec 2026 with the Skill tool, then its own search script:
- `--design-system "long-form reading book editorial calm" -p "The Loop" --variance 4 --motion 2 --density 3`
- `--domain typography "long reading serif body"`
- `--domain ux "skip link escape exit"`, `"dragging movements"`, `"line length readability"`

## What it returned, and what is off-brief

- Pattern "Hero + Testimonials + CTA" with a testimonials carousel: OFF-BRIEF. The Loop sells nothing, has no
  testimonials, and a rotating carousel is the kind of unprompted motion the book argues against. Refused.
- Style "Swiss Modernism 2.0", 12-column grid: partly usable (rational grid, one column on a phone), but its stock look
  is a corporate site. Only the arithmetic spacing is kept.
- Colours: cream `#FFFBEB` ground, brown and amber accent ("book brown + page amber"): OFF-BRIEF. That is generic trait 1
  and close to the live cream-plus-serif look the redesign replaces. Refused.
- Type: Cormorant Garamond / Crimson Pro / Cinzel caps, loaded from Google Fonts: OFF-BRIEF twice. The Google Fonts
  links break the self-contained rule, and Cinzel all-caps labels are the "parchment academia" cliché. Refused.
- Motion: GSAP scroll reveal (fade and rise on viewport entry): OFF-BRIEF. The stance allows motion only when the
  reader's hand moves something. Refused.

## What fits, from its UX guidelines

- IDEA: Every drag has a button twin (its WCAG 2.2 "Dragging Movements" row, severity High). The signature drag (reel,
  receipt or card) also turns, prints or flips with a visible "Next line" button and with the arrow keys, so a reader
  with one finger, a switch or a keyboard gets the same thing. The drag is never the only way to reach any words.
- IDEA: Line length 65 to 75 characters and line height 1.5 to 1.75 for the reading column (its Typography rows), checked
  against the measured references: Ciechanowski about 70 characters, Practical Typography 71 at 1.45. For a serif at
  18 to 20 px on a phone, set the column to about 68 characters on desktop and line height 1.6, written in DESIGN.md
  from those numbers, not from this file.
- IDEA: A skip link plus the Leave control as the first two things Tab reaches (its Skip Links row, joined with the
  book's own Escape-twice exit): Tab once reaches "Skip to the chapter", Tab twice reaches "Leave this site". Neither is
  hidden behind a menu.
- IDEA: No icon without a word (its accessibility checklist: no icon-only buttons). The live page's unexplained "NF"
  disc and the refresh-arrow mark are replaced by words: "Contents", "Search", "Leave this site".
- IDEA: Spacious density (dial 3, its 24 to 96 px spacing scale) for reading pages, but the contents page dense
  (dial 7): 74 chapters should fit in a few thumb-lengths, set as a plain list a reader can scan, not as cards.
- IDEA: Reduced motion keeps the same controls (its pre-delivery checklist): the reel shows every line as a list with
  the same "Next line" button, the receipt shows all its lines printed, the card shows both faces side by side.
