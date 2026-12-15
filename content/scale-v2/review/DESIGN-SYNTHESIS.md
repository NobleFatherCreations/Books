# The Weighing: design synthesis (2026-11-30)

Inputs: DESIGN-COVERAGE.md (87 catalogue sections, 2,994 techniques judged), SKILL-IDEAS-A.md (9 design skills, 99 proposals, 20 convergent ideas), SKILL-IDEAS-B.md (21 skills, 23 new ideas), owner answers (OWNER-TASTE.md, last section): open to new open-licence fonts, dark and a designed light theme with a switch, bold ambition under a small weight budget, experimental art-object references. Nothing existing is preserved by default. Fixed: frozen words (new interface strings fine), safe access (Leave, Find help, safety note), WCAG 2.2 AA, designed reduced motion, self-contained static pages, nothing stored about the reader.

## The spine: what every skill converged on (built once, shared by all three concepts)
1. **Two themes from one token set, Night and Paper**, chosen by the phone setting, switched by a control with a circular reveal from the tapped switch; override carried by a URL parameter (nothing stored); designed High contrast and forced-colours versions; a designed Discreet look.
2. **Two variable fonts: Literata (reading) and Bricolage Grotesque (display and interface)**; no italic file; size-adjusted fallbacks; tabular figures inside Literata; sentence case, no tracked caps, no section numbers.
3. **The dial as the one signature object**: SVG-first, drag, tap and keyboard, slider semantics, a 'Show as a table' disclosure, deep-linkable positions (#unkind), critically damped needle with rubber-band ends (no bounce, nothing cute at the abusive end), static version under reduced motion.
4. **The nine tools as one physical object (the Tag)**: hole, perforation, When, Ask yourself, Copy this card (press 120ms plus label swap 140ms plus a status line).
5. **Leave and Find help as solid, never-animated, never-confirmed controls**, a separate fixed escape class; Leave replaces history, no 'leave site?' prompt; Esc twice declared on a keyboard sheet; the dock may slide away but the escape chip never does.
6. **Orientation, not progress**: a six-segment movement strip and the line 'Movement 4 of 6 · chapter 12 of 14'; no fills, percentages, streaks, scores or celebrations.
7. **Cross-document view transitions** (symmetric forward and back; instant for Leave and the crisis page).
8. **A quiet register** for the content-note chapters and the crisis page: no effects, plainest layout, no humour near it.
9. **Draw the book's own devices**: the two receipts, the camera-test crop slider, 'twice' chapters as stacked panels, unit charts for base rates, with a table alternative for each.
10. **A designed reduced-motion, reduced-transparency and more-contrast version of every effect**; a restraint ledger (one signature move, at most one dealt moment per chapter); a weight budget and a footer line 'This page weighs N KB'; next-chapter prefetch only, never help pages.
11. **Interludes** between movements (one-screen statement pages from existing blurbs) and a three-item delayed 'From earlier' recall from existing quiz items, no storage.
12. **Information design**: contents as a map with a plain list underneath, situation routing as the first door, search as a designed destination (command sheet, chips, zero-result state pointing to Find help), the kit as a destination, print as designed objects.
13. **Firewall**: no gamification, no dark patterns, no pre-ticked gate, no urgency.

## Three concepts (same spine, three different identities)

### 1. THE DIAL (sculptural, Night first)
The book is one object you can hold. Cover: a full-height dial you drag, needle starting off the scale; seven positions in flat tolerance-yellow regions on near-black; Bricolage at poster scale. The painted plate is a small 'plate' that develops in below. Chapters open with the strip and one huge sentence-case title; the-gradient is a pinned scrubbable scene on desktop (three tolerance bands), stacked captions on phones. Tags are flat yellow bodies. Mood: instrument panel meets gallery piece. Risk: gimmick if the abusive end is cute; mitigated by plain labels and the table.

### 2. THE PLATE (print object, Paper first)
The book is a printed volume. Cool chalk paper (not cream), ink-black Literata at a generous measure, oxblood used once per page; the painted cover is a photographic plate that develops in over 560ms, once. Scenes switch register (serif title card, first-line indent, tinted ground, a real-text 'Composite' label). The dial is a printed gauge plate with engraved ticks (tap or drag, quiet motion). Receipts print downward with a clip-path reveal; tags are luggage tickets with a stub. Night is the same page inverted (ink on charcoal). Mood: literary, editorial, calm. Risk: least 'interactive'; heavy type needs careful tuning; Paper is the default so night reading must be excellent.

### 3. THE FIELD KIT (tool-first, product craft)
The book is a toolkit you carry. Cover: situation routing as the first door (a partner, someone new, family, a friend, a boss or group, myself) and a tray of the nine tools; a persistent tool tray/command sheet (Ctrl or Cmd K, or a dock button) opens any tool, the gate or search from any page; the 60-second weigh as a reader-started guided minute with a stepped clock and Pause; the gate as a single-question-at-a-time flow with a flat seal result; the kit as an app-like card board with print as a fold-and-keep field card. Mood: precise, Stripe/Linear-grade detail on a calm ground. Risk: feels like software, not a book; mitigated by Literata reading pages and the Plate's scene register.

## What is the same and what differs
Same: markup, words, the spine above. Different: cover composition, chapter-opener composition, default theme, how the tools are reached, the character of motion (sculptural / print / product), and the one scroll-driven showpiece per concept (pinned dial / plate development and receipts / guided minute and tray).

## Build plan
Stage 1 (core): fonts, tokens and themes with the reveal switch, dial component, tag object, escape controls, strip and line, view transitions, quiet register, reduced-motion variants, guards.
Stage 2: three concept skins and their cover/opener/showpiece pieces.
Stage 3: comps for the owner (cover, chapter, gradient scene, tool, kit, gate, contents; phone and desktop; Night and Paper), steelman, one critic told to find missing additions.
Stage 4: finish the chosen concept across every page type, accessibility and print, guards, release prep.
