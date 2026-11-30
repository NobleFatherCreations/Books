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

---

# Addendum (2026-11-30): the five signature elements and the ten upgrades, analysed

Two outside proposals arrived: five bold signature elements, and a critique with ten upgrades. Each was tested against the same rules: words frozen (no new prose), WCAG 2.2 AA from the first frame, nothing stored or asked of the reader's device, no gamification, no effects near content-note chapters, a designed reduced-motion state, the restraint ledger (one signature move per screen, at most one dealt moment per chapter) and the weight budget (70 KB chapter, 90 cover, 80 kit, excluding shared fonts).

The critique's central point is right and is adopted: the Gauge Plate was too quiet. The fix is **atmosphere through material, not through motion**: surface, metal, paper, edges and scale carry the boldness, so the page stays calm for a reader who may be in a hard moment.

## Verdicts on the five signature elements

| # | Proposal | Verdict | What changes |
|---|---|---|---|
| 1 | Thermal-burn epigraphs | **Incorporate, improved** | The text never starts below AA contrast: a faint watermark fails low-vision readers and anyone whose browser ignores scroll-driven animation. What develops is the ground (chalk to a warm ochre tint, or obsidian to a warm dark) and a hairline rule, while the text stays fully legible and sharpens only in weight and tone. Uses `animation-timeline: view()` as an enhancement inside `@supports`; without support, with reduced motion, or in forced colours, the finished state shows. Counts as the chapter's one dealt moment. Never in quiet chapters. |
| 2 | Redaction and reveal evidence slips | **Incorporate: the strongest new idea, with a condition** | Both layers live in the page as real text in reading order (the said line, then the plain translation), so a screen reader and a no-script page get both. The lens is a labelled range control (keyboard, touch on the handle only), with a "Show both" button. **Condition: no new words.** Scenes in the book are narrative, not said-and-meant pairs, so each slip must reuse a quotation and the book's own adjacent translation sentence. A text audit comes first; if fewer than four clean pairs exist, fewer slips ship. Never in content-note chapters or on survivor scenes such as Jordan's. Framed as reading a line, never as catching someone out. |
| 3 | Heavy-press drop-cap numerals and vernier rule | **Incorporate, narrowed** | The giant numeral (four lines of Literata, hairline frame) goes on the six Movement interludes only, where the book already pauses; it is hidden from screen readers because "Movement 4 of 6" is already read. The vernier rule must measure something, so it is the movement strip drawn vertically with the current movement marked. Decorative ticks stay out (the Instrument option was dropped for exactly that). |
| 4 | Gyroscope-driven foil sheen with `fePointLight` | **Decline the mechanism, keep the effect** | iPhone makes a page ask for motion-sensor permission with a prompt, which is wrong for a safety-sensitive book and reads as tracking on a shared phone. SVG lighting filters also repaint every frame on a phone and cost battery. The same glint is produced with a scroll-driven gradient on the cover plate, dial bezel and tag eyelets: no sensor, no permission, no filter, a few hundred bytes. Static highlight under reduced motion. |
| 5 | Torn-stub end-of-chapter tile | **Incorporate, with a firewall clause** | The tile carries a perforation. On tap the stub drops a few pixels and fades while the top half carries the number and title into the next opener (two named view-transition groups, about 300 ms, reversed going back). It must not mean "completed": a reader arriving by a situation door has not "finished" anything, and there is no done state, count or memory of it. Instant swap under reduced motion; not used when the next page is the crisis page or a content-note chapter. |

## Verdicts on the ten upgrades

| # | Upgrade | Verdict | Note |
|---|---|---|---|
| 1 | Split-plate cover | **Accept**: resolves decision 2 | Painted plate above, the dial in its own clean housing below, no overlap. **Conflict to resolve:** guards require the danger notice and a Start action inside the first phone screen, so the plate is a compact crop (about 36 percent of the screen), then the dial, Start and the notice; situation doors move just below the fold. |
| 2 | Marginalia and specimen plates | **Accept, narrowed** | Applied to the existing pull-quotes and short answers only, with hairlines. No new reference numbers or words. |
| 3 | Dial detent mechanics | **Partly accept** | Accept: the label slides out and in like a drum counter (about 140 ms, identical for every position, nothing special at the abusive end) and a hairline shadow that widens when the handle is held. Reject: the vernier micro-scale. The dial has seven discrete positions, and a fine scale implies a precision the book does not claim. |
| 4 | Procedural paper and ink texture | **Accept, changed method** | Live `feTurbulence` as a full-page background repaints while scrolling and burns battery. Use one tiny pre-rendered grain tile (about 1.5 KB, inside the budget) at 2 to 3 percent, off under forced colours, more contrast and the discreet look, and contrast measured with it on. |
| 5 | Perforated tear-off receipts | **Accept** | Serrated edge by CSS mask (no bytes), thermal feel from the system monospace stack (no extra font download), a soft fold-crease gradient. Printed once; static with reduced motion. |
| 6 | Tactile luggage tags | **Accept** | Brass or ochre eyelet, one-pixel card-stock edge, a "stamped" state on Copy that resets on reload (nothing remembered). |
| 7 | Replace the edge ruler | **Accept: the critique is right** | Android's back gesture works from both edges and cases make edges hard to hit. The ruler is removed. The Contents button opens a sheet that lists "In this chapter" first, then the movements. Long-press scrubbing may be added as an optional extra but never as the only route. |
| 8 | Dramatic opener contrast | **Accept** | Already in the plan; tracking tightened to about -0.03em at display sizes only, checked for legibility. |
| 9 | Hairline wipe on chapter change | **Reject as a separate effect** | It would compete with the stub transition. One transition language only: the number and title carry across. |
| 10 | Tappable page-weight footer | **Accept, one line removed** | Tap opens a plain colophon receipt: the page's size, font subset sizes, hosts contacted (none), data stored (none), generated at build so it cannot drift. The "offline cache status" line is dropped because there is no offline cache and saying so would be false. |

## Restraint ledger after the additions

Per chapter at most one dealt moment, chosen from: thermal epigraph, receipts printing, lens slip, gradient scene. The cover has one (the plate developing). Constant, not dealt, because they carry no motion: the grain, the metal sheen (scroll-driven, very slow), the drop-cap numerals, the marginalia plates and the tag eyelets. The stub transition and the theme reveal are navigation, not moments. No quiet chapter, the crisis page or the discreet look gets any of the above.

## Weight check (an estimate, not a measurement)
Grain tile about 1.5 KB, plates and tag, receipt and stub CSS about 3 KB, scroll-driven CSS about 1 KB, lens script under 1 KB, colophon about 0.5 KB: roughly 6 to 7 KB on top of the core. That should fit the 70 KB chapter budget, but the number only counts when the guard measures it.

## Decisions still needed
1. Confirm the split-plate cover and the first-screen order (plate crop, dial, Start, notice; doors below).
2. Approve the text audit for the evidence slips (finding existing said-and-translation pairs; fewer slips if fewer pairs).
3. Confirm the rail wording and Paper as default (earlier questions 3 to 5 still stand).
