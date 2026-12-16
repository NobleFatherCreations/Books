# Homepage v23: The Night Shelf (design notes, 2026-12-16)

Owner order (docs/directives/ACTIVE.md): redesign the homepage from the ground up. The hub navigates the books. The glow pendants live on /portals, not here. Kept from the old page on purpose: the book coming off the shelf and landing beside its description (the cover lifts, turns in the air, lands, the text rises line by line). Everything else is new.

Skills used for direction: awwwards (juliobsz) concept and art-direction steps, awwwards (tponscr) principles, frontend-design. The Awwwards live-reference tool did not load in this session and was not used.

## Concept card
- **Idea:** A dark room with a lit shelf. Every cover sits there in grey, the way the eyes see at night. The lamp finds one book, or the books that match what you say is happening, and colour comes back to them.
- **Anchor (why it is this site and no other):** Shae's own words, "I could lose myself, or I could learn to see in the dark", and the readers he wrote for: someone awake at 3am on a phone.
- **Metaphor:** dark adaptation. In the dark you see shape and edges, not colour. Light gives colour and names back.
- **Signature:** the lamp. One pool of warm light that moves: along the hero shelf by itself, to the shelf that matches the chooser, to the shelf in the middle of the screen as you scroll (phones), to the cover under the pointer (desktop).
- **Motion verb:** come into colour fast, adapt back slowly (0.25s in, 1.6s out). Same rule for hover, focus, tap and scroll.
- **Idle:** the hero lamp walks to the next book every 6 seconds and the pool breathes. Both stop for Calm and prefers-reduced-motion.
- **Screenshot frame:** one cover in full colour under the lamp in a row of grey covers, the title large above.
- **Kept physics:** book off the shelf into its description (cover flight, 820ms, tilt -4deg, text rises line by line).

## System
- **Palette (named):** night #06070b (ground), deep #0d1017 (raised), bone #ece6d8 (text), dim #aeaaa0 (secondary text, passes AA on night), lamp #f0b765 (the one accent, only where light is), exit #ff8272 (coral, reserved for Leave now and the crisis block so it always means safety).
- **Type:** Newsreader (display and reading, optical size 72 for display, 8 for text) and Bricolage Grotesque (labels, buttons, navigation). No Fraunces, Inter, Instrument Serif or Gloock. Body 19px, nothing under 15px.
- **Grid:** 12 columns, 8px spacing grid, two strong lines: the text edge at column 1 and the book rows from column 4.
- **Layout families (one each):** poster hero with a shelf strip; shelf rows with a left label column (library); a diptych with an index console (tools); an index list (workshop); a statement band (music); a long-read column (about); a quiet two-column form (support); a crisis block.
- **Shape:** covers 3px radius (they are objects), controls 999px pills, panels 0.
- **Safety:** Leave now is in the sticky header (never floats over content) and Esc leaves (Esc first closes an open panel or menu). Calm turns off motion, sound and the grey-until-lit effect.

## Genericness test (frontend-design step)
Would a generic model land here for "free books on manipulation, dark site"? It would land on a near-black page, a gold accent and a serif headline over a card grid. What I changed: covers are grey until lit (the concept decides the colour logic); the shelf is the layout (no card grid); there is no gold accent, the only accent is light itself; the exit colour is reserved for safety; no eyebrow labels, no numbered cards, no italic accent word.

## Not decided by the owner, flagged in the hand-off
- Pendants removed from the hub (owner, 16 Dec). The Workshop section links to /portals.
- The Listening Room returns to the hub (directive lists #music; it was hidden on 13 Dec).
- "Read Chapter One" is written "Read the first entry" (project rule: never "chapters").
- No pendant prices exist in the repo; the page makes no price claim.

## Decisions log (2026-12-16, after the owner said: decide with the skills, do not ask)
Each line = skill, what it decided, so nothing is "I asked the owner".
- **Direction (design-director N4 + impeccable critique, blind critic A):** comps A/B/C scored 26/26/28 of 32 and the critic said only the "name the thing" idea could not belong to another product. Chosen: the lit shelf (kept shelf physics) WITH the pattern name as the headline. Flat-colour comps dropped.
- **visual-art-director:** one lead idea (lamp on one book, its pattern name as the headline), one signature move (cover lifts off the shelf into the reader), one accent role: none invented; colour comes from the covers; coral only for exit and crisis. Materiality in CSS: grain, vignette, plank edge light, contact shadow and floor reflection. No stock imagery.
- **behavioral-ux-architect:** max three primary choices at the first screen (Start here, a quiet minute, the shelf); Leave now always visible; the lamp moves slowly and never faster than one book per 6 s; nothing urgent.
- **typography-editorial-craft:** Newsreader (display, reading) + Bricolage Grotesque (interface). Self-hosted subset woff2 from /f/, font-display swap, fallback metrics set with size-adjust/ascent/descent override, clamp() display scale, text-wrap balance, tabular-nums for counts, display tracking -0.035em (apple-design: tracking shrinks as size grows).
- **a11y-trauma-guardian:** targets 48px; AA on all three atmospheres (dark default, light, Calm); Esc and the Leave now button both call location.replace('https://google.com'); no cookie/localStorage; forced-colors gets real borders; Calm mode removes grain, glow, motion.
- **motion-audit + emil-design-eng + apple-design:** easing --ease-out cubic-bezier(.23,1,.32,1); transitions (interruptible) not keyframes for lamp and hover; press scale .97 at 120ms; lamp in 250ms, out 1600ms (asymmetric); cover flight uses WAAPI from the live on-screen rect, cancellable by Esc (interruptible); transform and opacity only; no animation on keyboard-initiated actions beyond the focus ring; hover effects gated by (hover:hover) and (pointer:fine); reduced motion = cross-fade and no flight.
- **conversion-sanctuary-architect:** everything says free; support (Venmo, Cash App) once, after the books, never a banner; no scarcity or streaks; each book panel ends in "Next book" and the matching tool.
- **Open flags for the owner (cannot be settled by a skill):** which pattern name belongs to which book on the lamp (placeholder pairing unconfirmed), and the new hero sentence.
