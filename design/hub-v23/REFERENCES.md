# References looked at (design-director step N2), 2026-12-16

Opened from `references/shots/` (captured 2026-11-10, phone 390): Stripe Press, The Pudding, The Hotline, Women's Aid, Igloo Inc, Noomo, Mana Yerba Mate, Lando Norris.
Captured live today at phone size (Playwright, no GPU): Stripe Press, Igloo Inc, Oryzo, NHS. Awwwards.com itself is blocked from this container, so no live Awwwards pages were opened and the Awwwards tool did not load; everything below comes from the repo's verified data (`docs/design-catalogue/09-award-winners-data.md`) plus these captures.

| Site | What I saw (from the image) | Steal | Avoid |
|---|---|---|---|
| Stripe Press (live) | One book shown as a tilted 3D object lying over its own cover art; titles in a huge serif strip; tiny mono UI at the corners | Each book is an object with its own world; tiny quiet chrome | Mono bracket labels (template chrome) |
| The Pudding | Loud coloured story cards, number badges, brush wordmark | Every item its own colour identity | Loud, numbered: wrong register for frightened readers |
| The Hotline | A safety alert is the first thing; red X top right; "press Escape twice" in plain words | Say how to leave in plain words, in the first screen | Blocking modal on arrival |
| Women's Aid | A yellow EXIT SITE tab fixed on the right edge, always visible | A leave control that is always in the same place | Strong brand colour that is itself noticeable on a shared screen |
| Noomo | Giant display type overlapping itself, unreadable in places | Type as the image | Collision (failure F2): it cannot be read |
| Mana Yerba Mate | One flat colour field, giant type, round shapes, playful | A single colour world per idea | Playful register is wrong for this subject |
| Lando Norris | Huge portrait, tiny corner UI, nothing else | Confidence: little chrome, one subject | Needs a portrait; we have covers |
| Oryzo (live) | One object in a ring with fine orange measuring marks on an olive field | One hero object, executed with restraint | Needs 3D; not for a phone-first page |
| Igloo (live) | Grey frame only, no GPU in this container | Cannot judge: not claimed | n/a |
| NHS (live) | A cookie prompt covers the page; then a plain headline and large cards | Plain headline; large tap targets | A consent wall (we have no cookies, so none) |

## What this changes in the design
1. Leave now sits in the same place on every screen and the page says in plain words how to leave (Esc or the button). Nothing blocks the first screen.
2. Each book is treated as an object with its own colour (Stripe Press), so the colour in the interface comes from the covers, not from an accent I invented. This also removes the gold-on-black "premium" trap the repo names as failure F4/F10.
3. Little chrome and one subject on the first screen (Lando Norris, Oryzo): a headline, one line, one action, and the shelf.
4. No overlapping display type (Noomo's failure).

## Coverage (design-director step N3): USE / NOT for the ten categories that matter
| Category (names bible) | USE | NOT, and why |
|---|---|---|
| 3 Hero types | Poster hero with a object strip | Video/WebGL hero: no GPU, phone-first, weight |
| 4 Navigation/header | Sticky header, labelled Menu drawer on phones | Hidden hamburger without a label: owner and directive want "Menu" |
| 7 Scroll | Native scroll, IO-driven "light the shelf" | Scroll-jacking, smooth-scroll libraries: fights the user |
| 9 Preloaders | None | A loader delays a frightened reader |
| 13 Hover/interaction | Fast-in slow-out on covers and buttons | Cursor followers, magnetic buttons: phone-first audience |
| 26 Microinteractions | Press feedback, focus ring, the lookup preview | Sounds on interaction: audio only on tap |
| 29 Search/filter | Instant search, situation chips, recovery button | Faceted filters: too heavy |
| 32 Overlays | Native dialog for the book panel and menu | Blocking modals on arrival |
| 44 Accessibility | Calm, reduced motion, forced-colors, print, Esc to leave | Motion without a switch |
| 45 Performance | Pre-greyed images cross-faded by opacity, content-visibility, no libraries | CSS filters on many items (banned by the design-director skill) |
| 52 Dark patterns | None used: no urgency, no countdowns, no gating | Any morphing urgency copy (owner deleted it) |

Intensity map (budget rule: at least 30% Quiet, never two Loud in a row): hero Medium, library Medium, tools Quiet, workshop Quiet, music Medium, sources Quiet, about Quiet (the story is read, nothing moves), support Quiet, help Quiet. Loud: none. Feature effects per screen stay at or under 3: lamp pool, grey-to-colour, cover lift.
