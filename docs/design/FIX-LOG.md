# Design fix log (every book, append-only)

One row per fix that a future book could repeat. Newest round at the top. Each row: what broke, the
cause, the fix, and the guard that now catches it. Read this before starting any book design; add to it
in the same commit as the fix. (Per-design detail stays in that design's `REGRESSIONS.md`.)

## At Will v2: 2026-12-13 to 2026-12-14

| # | What broke | Cause | Fix | Guard |
|---|---|---|---|---|
| 1 | Fonts looked generic (owner, from a phone) | Picked "safe" faces (Public Sans + Newsreader) without a specimen | Rendered 3 pairings as one image; chose Bricolage condensed + Fraunces; static WOFF2 instances via `make-fonts.py` | `# FACE` lines + generic list in `check-faults.js`; ledger check |
| 2 | Skill passes never visibly ran (owner) | Skills used as checkers at the end | `docs/design/SKILL-PASSES.md`: 17 passes as idea generators, ledger rows | `scripts/design-ledger-check.py` |
| 3 | Keep a copy text smeared and squashed | 3D hinge (`rotateX` 64°) applied to a text sheet | Flat mechanism: grid `0fr→1fr` slot, carbon slides out | `check-faults.js` fails on any text element tilted >10° |
| 4 | Tray invisible and unclickable | Stub's perforation `mask` clipped its absolutely-positioned child | Paper and mask moved to `.stub::before`; `isolation:isolate` | Interaction test opens the tray and clicks an item |
| 5 | Drag release jumped | Animated from the CSS target, not the on-screen value | WAAPI from the current computed height/transform | `interact.js` saves mid-drag + released frames |
| 6 | Hidden carbon still "overlapped" text in the gate | Off-screen geometry still laid out | `visibility:hidden` while closed (delayed so it fades out first) | `design-gates.mjs` text-over-text |
| 7 | Cover title on top of the picture on phones | Absolute hero art at every width | ≤899px: art in flow under the title, 4:3, art-directed crop | Gate on cover at phone profile |
| 8 | 195px (200% zoom on phone): stub, copy buttons, sort grid, cover-foot, `a.tel`, long URLs, title overflowed | Fixed widths and `nowrap` | ≤299px block: stacked stub, `overflow-wrap:anywhere`, wrapping tel, single column | Overflow probe at 195/320/360/390/1440 |
| 9 | CLS 0.0046 | The italic question face swapped in late | Preload `awserif-400i` | Throttled perf script (CLS ≤ 0.002) |
| 10 | axe: label-content-name mismatch (seal, copy button) | aria-label didn't contain the visible text | Labels start with the visible words | axe both themes |
| 11 | Escape didn't close the tray | No handler | Escape closes open `details`, returns focus to the summary | `interact.js` |
| 12 | Tally "/" marker leaked onto summary lists (two markers) | Global `ul>li::marker` | `::marker{content:none}` on lists with their own markers | Screenshot of the summary block |
| 13 | Red used for decoration | Red accent on notebook scenes | Red reserved for safety (Leave, help rule) | impeccable critique; noted in SKILL-PASSES |
| 14 | Safety page too busy | Same art and gadgets as chapters | `aw-crisis` body class: quiet h1, no ghost, no Keep a copy, single-column call tiles | Gate on the safety page |
| 15 | NF seal sat over text when scrolling | Fixed position | Absolute: it scrolls away | Gate on chapter scroll |
| 16 | Cover brand mark misaligned with the title on desktop (x=364 vs 148) | Bar used the chapter column width on the cover | `body:has(.hero) .bar .home` takes the hero width and padding | refactoring-ui pass, screenshot |
| 17 | Preview checks failed for no reason | Preview server dies on every worker restart | Restart it before any browser check | Note in the design's DESIGN-STATE |
| 18 | Safety call tiles didn't read as one set (911 centred, 988 left) | `justify-content:center` survived into the phone row layout | Left-aligned rows, fixed-width number column | cognitive-design pass; screenshot of `.callnow` |
| 19 | Stub never showed where you are; Help on the safety page linked to itself | No current-page state | `aria-current="page"` added in POST, pressed look with an under-rule | ux-heuristics trunk test; grep count in the build |
| 20 | Android grey-blue tap flash | `-webkit-tap-highlight-color` never set | Canary on prose links; transparent where press feedback exists | web-design-guidelines pass |
| 21 | Reduced motion also killed colour and press feedback | Blanket `*{transition-duration:0s}` | Keep colour/background/border/opacity transitions; drop movement only | improve-animations pass |
| 22 | "On this page" list snapped open | No transition on the `details` body | Reuse `aw-in` .18s; off under reduced motion | find-animation-opportunities pass |
| 23 | Dark highlighter behind bold lead-ins read as a strike-through at a glance | Band at 46% height across the x-height, olive at .34 alpha on navy | Dark only: 26% band at the baseline, .42 alpha | Gate contact sheet, safety page phone-dark (thumbnail read) |
| 24 | Owner: "Why does the dark look generic? WTF keeps your checks allowing this?" Light and dark At Will v2 used stock surfaces (off-white + white boxes; slate navy + lighter navy boxes; black/white ink) | Every gate measured breakage or paperwork; the "every aspect" sheet listed small details (2% of pixels) while the ground, containers and ink (95%) stayed stock. Dark was derived from light, never designed | Two full-surface directions comped (A copy desk, B the duplicate), owner picks by picture | `scripts/design-generic-check.mjs`: G1 neutral surfaces, G2 generic dark ground, G3 containers indistinct, G4 stock ink; failed v2 10 times before any change |
| 25 | Generic check compared a gradient ground with itself (false G3 on Contents) | Colour buckets not merged | Merge buckets closer than 0.035 OKLab before ranking | Re-run on round-3 build still fails 10x |
| 26 | Contents was a bare list on the desk, unlike chapters | Containers only applied to chapter sections | Each Part is a sheet | design-generic-check G3 |
| 27 | Dark: marker under bold lead-ins read as a link underline | Moved the band to the baseline (fix 23) | Dark lead-ins in canary ink, no band | Screenshot, chapter list, phone dark |
| 28 | Discreet mode stayed vivid blue in dark (not "plain, dull") | Discreet removed details but kept the palette | Discreet swaps every token to plain greys in both themes, drops the typewriter and sheet bands | Screenshot of Discreet, light and dark; add to interact.js next |
| 29 | 200% zoom test showed "SearchContents" run together | The test faked zoom with `body.style.zoom`, which skips media queries; real browser zoom changes the CSS viewport | `interact.js` zooms the real way (640x400 at 2x); short screens get a 48px stub with icons beside labels | `interact.js` zoom200 frame |
| 30 | Gate 3 critic, 5/6/6/6: "a new palette and fonts on the old template" | The concept lived in colours, not in the structure of the page | Chapter head is a printed form (Filed under / Subject / Your question on ruled lines / by-date-time cells, ink header band); desktop uses a margin column of fields; cover is a form slip on the photographed desk | Critic re-score; generic check |
| 31 | Cover photos contradicted the desk (white table, black leather) | Art shot before the palette | Multiply onto the canary in light; luminosity duotone onto ultramarine in dark; normal in Discreet | Desktop and phone screenshots of the cover |
| 32 | Carbon copy slid out under the fixed bar | Opening never checked the bottom against the stub | After opening, scroll so the copy ends 24px above the stub (instant under reduced motion) | `interact.js` keep-open frame |
| 33 | Progress tape printed over the text at the top | 4px fixed strip with a transparent gap pattern | Tape on its own 7px strip of desk with a rule | Chapter mid-scroll screenshot |
| 34 | Light heading ghost read as a tan drop shadow | Translucent blue over yellow mixes to tan | Solid pale blue ghost #97a3e4 | Chapter screenshot, light |
| 35 | Discreet tray left open over the text; NF badge still blue | Discreet changed style only | Pressing Discreet closes the tray and returns focus; badge greys | Discreet screenshots |
| 36 | Desktop header 1056px wide, body 728px and off its left edge; margin column ended where the header ended | Header and body grids written separately | Article main box = header box (max 66rem, centred); body column sits on the header's left edge (measured 192px both) | s9 desktop screenshot + edge measure |
| 37 | Cover slip undersized on desktop | Slip capped by a phone-first max-width | Slip min(56vw,52rem), title clamp(6rem,10vw,10.5rem); title line-height .94 + 16px gap so it no longer runs into the subtitle (design gate text-over-text) | design-gates index desktop |
| 38 | Ghost misregistration vanished in dark, read as a shadow in light | Offset too small, dark ghost too close to the ground | Offset .07em/.02em; dark ghost #4560ea | Dark chapter + index screenshots |
| 39 | Index Search and Contents sat on bare desk | Sections were plain blocks | Index sections are sheets; Part lists inside lose their own sheet so nothing double-boxes | Index screenshots both themes |
| 40 | Reduced-motion test frame showed the copy half-hidden | Test scrolled the page itself after 100ms | Test waits 450ms and does not scroll; product already scrolls instantly under reduced motion | interact.js reduced-keep frame |
| 41 | Ground read as flat mustard | One even colour, grain at alpha 30/255 too faint to see | Copy set: each Part on its own copy stock; fibre grain; lamp light | Phone screenshots of four Parts |
| 42 | First grain looked like cork/sandpaper, denim in dark | Blurred tooth noise too strong | Finer tooth gated above 0.6 sd, fibres carry the texture, max alpha 70 | Crop at 1:1 both themes |
| 43 | Page turn never played | An old skin rule `::view-transition-old(root){animation:none!important}`; the shared house template loads after the skin with its own root rules | Removed the old rule; turn rules on `html::view-transition-*` (higher specificity); never edit the shared template | `document.getAnimations()` lists `aw-pull` |
| 44 | Turn still ran under reduced motion | The house template re-declares `@view-transition{navigation:auto}` after the skin's reduced-motion `none` | Skip in `pagereveal` when reduced motion matches | Same check under `reducedMotion:'reduce'`: skipped |
| 45 | "Aborted transition" page errors in tests | Navigating to a page that did not opt in; extensionless URLs 404 on the plain test server | Catch `viewTransition.ready`; test server that resolves extensionless URLs (scratch `srv.py`, port 8767) | Errors [] |
| 46 | Owner: name and "last reviewed" on every page | Engine byline kept by default | Skin drops the name and date fields (read time stays); "Made by" line removed | grep of built pages |
| 47 | Owner: "shitty circle NF" | Shared house seal kept by default | Hidden by CSS (not removed: the house script queries it); footer carries the way home | Screenshots, no page errors |
| 48 | Owner: title images must be bespoke | One stamp/folder plate repeated across 82 chapters | One art direction, one generated still life per chapter, prompts kept in the repo; a contact sheet read before the batch went on | Contact sheet + head screenshots, phone and desktop, both themes |
| 49 | Desktop head had a tall empty gap under the title | The image spanned the rows the title also spanned | Title, question, filing and read time stack on the left; the print spans the right | Desktop screenshots |
| 50 | Search, sources and whole-book pages on bare desk, off the head's edge | Sheets were only added to chapter pages | `main>.wrap` with a lede becomes a sheet; whole book gets one sheet per chapter (never nested) | Phone + desktop screenshots |
| 51 | Footer and safety page off the desktop left edge | Edge alignment rule written for chapter pages only | One 66rem box for head, body and footer on every page | Desktop screenshots |
| 52 | Search placeholder clipped on phones | Input and button forced onto one line; an older `form.find input` rule outranked the fix | Wrap under 520px at matching specificity | Measured input width at 320/390/600 |
| 53 | Optimizing what was not slow | Habit | Measure first: coverage, gzip sizes, glyph counts, LCP before/after; record what was measured and left | DESIGN-STATE round 9 |
