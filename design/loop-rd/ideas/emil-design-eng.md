# emil-design-eng : what it produced for The Loop
Ran 18 Dec via the Skill tool. Its decision framework (should it animate at all, purpose, easing, speed) and gesture rules, applied to a book whose stance is "motion only answers the hand".

- IDEA: The framework's first question kills almost all motion here, on purpose: the reading page is seen for minutes at a time, so nothing in it animates. Motion is reserved for rare, reader-started moments (the signature object, a step change, placing the stop flag).
- IDEA: Press feedback on every control: `transform: scale(0.97)` on `:active`, 120 ms, strong ease-out `cubic-bezier(0.23, 1, 0.32, 1)`. The interface is heard at once; nothing else moves.
- IDEA: The step-through uses `clip-path: inset()` to wipe the ink across the current frame (200 ms ease-out) instead of fading opacity, so a step reads as a shutter opening. Keyboard-started steps do not animate at all ("never animate keyboard-initiated actions").
- IDEA: The scrub object: pointer capture on press, ignore a second finger, track 1:1, and compute release velocity from the last few moves. A flick is enough; no threshold drag.
- IDEA: Hold-to-leave is wrong here (a safety exit must be instant), but its asymmetric timing rule is right for the stop flag: slow and deliberate to place (follows the finger), snappy on release (160 ms).
- IDEA: Friction, not hard stops, at the ends of the strip: past the first or last frame the strip follows the thumb less and less.
- IDEA: Hover effects only inside `@media (hover: hover) and (pointer: fine)`; transitions name their properties (never `transition: all`); only transform and opacity animate.
- IDEA: Cohesion: one easing and one duration family for the whole book, slightly mechanical (a shutter, a ratchet), never bouncy; no bounce anywhere because nothing here is playful.
