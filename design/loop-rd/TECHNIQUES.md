# Techniques: everything the design will do, by category

| category | technique | USE or NOT | from |
|---|---|---|---|
| display type | A poster face used as an object (title built into the signature object), tight tracking, leading under 1 | USE | frontend-design, apple-design, ui-ux-pro-max |
| reading type | Serif reading face at 18 to 20 px, measure under 70 characters, line-height 1.6 or more; Fraunces and Public Sans retired | USE | frontend-design, impeccable (default-face list) |
| ground and colour | The ground is the colour, at page scale; two working colours with meaning: the machine and the human | USE | impeccable (Drenched), owner's pinned spec, Works in Progress |
| page structure | Rail of location at a fixed height; reading in ruled "windows" on the ground; full-bleed quiet frames between passages | USE | impeccable (cutting-bench challenger) |
| navigation | One Leave; bottom bar of at most three; top duplicates removed; location words only, no counts | USE | ui-ux-pro-max, apple-design, LO16 |
| signature interaction | A hand-driven plate: frames of one motion that the thumb scrubs; stops dead when touched; never self-starts | USE | PROMPT-LOOP, apple-design, emil-design-eng, phenakistiscope reference |
| scroll and motion | No entrance or scroll-reveal motion anywhere; press feedback 120 ms; steps wipe with clip-path | USE | emil-design-eng, frontend-design |
| scroll and motion (declined) | Scroll-velocity rotation, parallax, fade-up on sections, clip-path headline reveals on scroll | NOT: it pulls the reader on and runs without the hand (motion law). The pinned spec's rotating diagram is adapted to rotate under the thumb | BRIEF conflicts |
| imagery and texture | Authored SVG plates per mechanism; film grain by feTurbulence at low strength; the book's real cover art shown large once | USE | impeccable, owner's pinned spec, GENERIC.md (buried cover) |
| micro-details | Frame numbers on real sequences only; marks for state (cross, punched corner, tape flag); drop cap on chapter openings; hairline pull-quotes | USE | impeccable, frontend-design, owner's pinned spec |
| contents page | A contact sheet: each part a strip of frames, each chapter one frame with its question; the whole book visible at once | USE | Muybridge reference, PROMPT-LOOP, apple-design |
| chapter opening | A plate for the chapter's mechanism, the part named as a sentence, a monumental numeral or initial at architectural scale | USE | owner's pinned spec, impeccable |
| chapter ending | An end-of-reel mark and a held last frame, then Next and Contents at equal weight; no nudge | USE | film-leader reference, PROMPT-LOOP |
| dark theme | Designed as the darkroom or the unlit bench: its own ground and its own working colours, not an inversion | USE | GENERIC.md, apple-design |
| discreet or safety look | Discreet: every plate replaced by a plain grey still, plain type, tab title "Reading". Safety page: no plate, calls first, full-width 56 px rows in order of urgency | USE | PROMPT-LOOP, ui-ux-pro-max |
| print | One print stylesheet in the book's look: black on white, plates as line art, controls gone | USE | REMAKE-DESIGN-CORE |
| share card | Re-rendered from the new first screen; chapter count read from plan.json | USE | REMAKE-DESIGN-CORE |
