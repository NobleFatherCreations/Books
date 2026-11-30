# The Weighing: final design, integrated, with the phone pass (2026-11-30)

Status: a proposal for the owner to confirm. Nothing of it is built yet. The Stage 1 build agent was stopped before it produced anything usable (only two font files exist, uncommitted). Every claim below about how it will feel is a design intent that must be proved on a real phone in Stage 4.

Inputs: DESIGN-SYNTHESIS.md (spine and three concepts), the earlier options A Instrument, B current, C Ledger, D Dial, the coverage ledger, both skill idea sheets, the owner's answers (open fonts, Night and Paper with a switch, bold, experimental art-object references), and the audience correction (readers who want to learn to test discernment, not frightened readers).

## 1. The ideas run against each other

| Idea | Its best case (steelman) | Where it breaks | Verdict |
|---|---|---|---|
| **The Dial** (sculptural, Night first) | The book has one subject, a scale of tolerance. A dial you can drag is the subject made touchable, and it is memorable in a way a layout is not. | Night-first suits a gallery, not a long read; a dial on every page would be a gimmick; a cute abusive end would be wrong for this content. | **Keep as the single signature object** (cover, gradient scene, tool). Drop as the whole identity. |
| **The Plate** (print object, Paper first) | Long reading is the real job. Chalk paper, ink Literata and a generous measure are the best reading surface on a phone. Printed-object devices (receipts, plates, tickets) are a fresh language that does not look like an app. | Least interactive; could feel passive; heavy type needs tuning; Night must not be an afterthought. | **Keep as the reading identity** and the register for scenes, receipts and the cover plate. |
| **The Field Kit** (tool-first) | Many readers arrive with a situation, not a chapter. Doors by situation, a tray of tools reachable anywhere, a guided minute and a one-question gate turn the book into something used in the moment. | Can read as software; a persistent tray can crowd the text. | **Keep the behaviour** (situation doors, tray, guided minute, gate flow). Drop the app-board look. |
| **A Instrument** | Precision and labels. | Registration corners and ticks decorate; they measure nothing. | Dropped. Its tabular figures and small labels survive. |
| **C Ledger** | Receipts, tickets, stubs: the book's own devices drawn honestly. | Hard light-only look, shadows, stamps feel loud. | Receipts, stub and perforation kept, softened into Plate. |
| **D Dial** | The ring and the dial are one idea. | A ring on every page repeats the object until it means nothing. | Ring dropped; the strip does orientation. |
| **B current** | Safe, tested, works. | It is a reading skin, not a design. | Becomes the fallback baseline for the discreet look only. |

## 2. The one final design: THE GAUGE PLATE

A printed volume that has exactly one machine part. The Plate supplies the reading and the objects. The Dial is the only instrument. The Tray is the carrying case.

**Look.** Two themes from one set of tokens. Paper: cool chalk ground, ink-black Literata, one deep-ochre tolerance accent, oxblood used only for stop. Night: near-black (not pure black, so OLED does not smear), warm off-white text, tolerance yellow. Paper is what you get when the phone does not say; the phone setting wins. Both are designed, not inverted.
**Type.** Literata (reading, with its optical size axis) and Bricolage Grotesque (display and interface), both variable, self-hosted, size-adjusted fallbacks, no italic file, sentence case throughout.
**Signature move.** The cover is a printed plate that develops in once over about half a second, above a dial you can drag. That is the only entrance effect on the cover; everything else is still.
**Motion character.** Print-like and exact: things are laid down, never bounced. Critically damped needle, no overshoot, no confetti, no streaks.
**Firewall.** No gamification, no scores, no percentages, no pre-ticked gate, no urgency, no sound.

## 3. The phone pass: the 15 ideas that matter most

Chosen by what a person with one thumb, a small bright screen, possibly at night, possibly with someone nearby, would actually feel. Grouped by area.

### Navigation (thumb first)
1. **One bottom rail, always there.** Four 48 px targets in the thumb zone: Contents, Tools, Find help, Leave. Solid, never animated, never hidden on scroll, never confirmed. The top header goes away entirely, which returns about 56 px of reading space. Leave replaces history; no "leave site?" prompt.
2. **The tool tray.** Tools opens a bottom sheet with the nine tags. It snaps to peek, half and full, drags down to close, respects the home indicator, and opens any tool or the gate from any page. This is the Field Kit's best idea and the biggest change to how the book gets used.
3. **Situation doors.** Under the cover dial, six big tiles ("A partner", "Someone new", "Family", "A friend", "A boss or group", "Myself") route to the right chapters and tools. Uses the existing situation text; one new interface line at most.
4. **Edge section ruler.** A slim strip at the right edge: drag it and a floating label names each section you pass, like a contacts index. It names places, it never shows a percentage. Right edge only, so it does not fight the browser's back swipe.
5. **End-of-chapter landing.** One thumb-height tile for the next chapter. The chapter number and title carry across to the next opener with a cross-document view transition (reversed going back). No auto-advance and no pull-to-continue; you tap.

### Look and text display
6. **A phone-first reading measure.** About 36 to 40 characters a line, line height about 1.55, base size from the system's own text size, with an A−/A+ control in settings (carried in the address, not stored). Balanced headings, `text-wrap: pretty` on paragraphs, hanging punctuation where supported, tabular figures. Scenes switch register: serif title card, first-line indent, tinted ground, a real-text "Composite" label.
7. **A chapter opener built for one screen.** One large sentence-case title, the line "Movement 4 of 6 · chapter 12 of 14" and a six-segment strip (orientation, never fill), with the first lines of the text peeking above the fold so the title never delays reading. Quiet chapters get the same layout with nothing extra.
8. **Theme as an event.** The switch lives in the rail's settings sheet. Changing theme is a circular reveal from the exact tap point, with the browser's `theme-color` and status bar changing with it. Reduced motion gets an instant swap. High contrast and forced-colours versions are designed, not left to the default.

### Interface and interaction
9. **The thumb dial.** The needle handle is 56 px and sits low on the arc so the thumb does not cover the reading label; vertical page scroll still works because only the handle captures touch. Seven detents, a label that changes in plain words, a 'Show as a table' disclosure, deep links such as `#unkind`, keyboard and screen reader slider semantics. A 10 ms haptic tick at each detent on browsers that allow it (Android Chrome yes; iPhone Safari does not, so nothing may depend on it). Rubber-band at the ends, and nothing cute at the abusive end.
10. **The gate, one question at a time.** The "Safe to find out?" check becomes a stack of large cards with 64 px tick targets, nothing pre-ticked, and a flat seal at the end that says what to do. A "Show all as a list" link keeps the overview and the accessible version. No humour, no animation beyond a plain swap.
11. **The guided minute.** The 60-second weigh as a reader-started sequence: a stepped clock (no ticking, no sound), Pause always present, ends quietly with the saved-nowhere summary and a Copy action. Under reduced motion it becomes a plain numbered list.
12. **The gradient scene.** On phones, a sticky panel holds the dial and three tolerance bands while captions swap as you scroll (CSS scroll-driven animation as an enhancement, no library). Without support or with reduced motion, the same content is stacked captions. It is the one scroll-driven showpiece, and no other chapter has one.
13. **Receipts and tags as drawn objects.** The two receipts print downward once as they enter view (clip-path reveal, about 600 ms). The nine tools are luggage tags with a hole, perforation and stub; Copy this card presses (120 ms), the label swaps (140 ms) and a status line confirms. Reduced motion shows both finished.

### Safety and speed
14. **The quiet register.** Content-note chapters and the crisis page drop every effect: no reveals, no view transition, larger text, plainest layout, Find help first. Phone discreet mode (a setting and `?discreet`) swaps to a neutral grey notes look with a plain tab title. No humour near any of it.
15. **Speed as design.** Chapter pages under about 70 KB excluding the shared fonts (cover 90, kit 80), fonts preloaded, the next chapter prefetched and nothing else (never help pages), and a footer line "This page weighs N KB". Fast pages on a poor signal are the most honest kind of polish, and the budget is a failing test, not an aim.

## 4. Why this should stand out

I cannot promise a prize. What I can say is that these are the qualities award juries reward and this design is built around each:
- **One memorable object that is the subject.** The dial is a scale of tolerance, and the book is about a scale of tolerance.
- **Restraint with a point of view.** One signature move per screen, one dealt moment per chapter, a written restraint ledger, no decoration that does not carry meaning.
- **Craft at the smallest scale.** Optical sizing, tabular figures, press timings measured in milliseconds, a designed state for every effect under reduced motion, transparency and contrast.
- **Concept and content in one piece.** The book's own devices (receipts, camera crop, base-rate charts, tags) are drawn rather than described, each with a table alternative.
- **Performance and access as visible features.** The page declares its weight and the book works with a screen reader, keyboard, forced colours and no motion.
- **Safety built into the form.** Leave and Find help are the most solid things on the screen, and the quiet register is part of the design, not a warning label.

## 5. What is deliberately not done
No page-wide parallax, no cursor effects, no smooth-scroll hijack, no sound, no streaks or progress percentages, no confetti, no preloader, no splash, no WebGL (the dial is SVG; it does the job at a fraction of the weight), no third-party library (CSS, native view transitions and a few hundred bytes of script cover it; Draggable and MorphSVG are not needed).

## 6. Risks and checks to run on a real phone
- iPhone support for cross-document view transitions and scroll-driven animation differs by version: every effect must degrade to the plain page, and the guards will test with the feature switched off.
- The bottom rail plus tray must not cover the last line of text or the home indicator (safe-area and last-line guards).
- Haptics are Android-only; nothing may rely on them.
- The thumb dial must not trap the scroll (guard: a vertical swipe that starts on the dial's page region scrolls the page).
- Both themes need contrast measured for every token pair, and the reduced-motion table must show every effect's replacement.

## 7. Decisions for the owner
1. Confirm THE GAUGE PLATE as the one design (or name what to change).
2. Cover: the painted plate developing in beneath the dial, or the dial alone with the painting moved to the About page?
3. Orientation strip and "Movement 4 of 6 · chapter 12 of 14" with no fill or percentage: confirmed?
4. Wording of the rail: Contents, Tools, Find help, Leave (matching the book's "Find help"). Any change?
5. Paper as the default when the phone gives no preference: confirmed?

On "yes" the next steps are: the shared core (fonts, tokens, themes, dial, tags, rail, tray, strip), then the page types, then comps for you in Night and Paper on phone, then a critic told to find missing additions, then guards and release prep.
