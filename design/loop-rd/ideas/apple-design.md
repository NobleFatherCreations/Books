# apple-design : what it produced for The Loop
Ran 18 Dec via the Skill tool (Designing Fluid Interfaces, translated to the web). It turns the book's motion law into exact physics.

- IDEA: The strip or disc is direct manipulation: it stays glued to the thumb from where it was grabbed (`setPointerCapture`, respect the grab offset), responds on pointer-down, and is interruptible at any instant: touch it while it coasts and it stops dead under the finger. That last behaviour is the book's argument made physical: you can always stop the machine.
- IDEA: After a flick it coasts with the scroll-deceleration projection `v/1000 * d/(1-d)` (d about 0.99, the snappier value) and settles on a frame boundary with a critically damped spring (damping 1.0, response 0.4): no overshoot, no bounce, because the push came from a hand and physics ends it. It never starts again by itself.
- IDEA: Rubber-banding at the ends: `overshoot * dim * 0.55 / (dim + 0.55 * |overshoot|)`.
- IDEA: Reduced motion is a gentler equivalent, not a removal: the frames change one at a time under the thumb with no inertia (a ratchet), and the full grid is shown still.
- IDEA: Type by size: large display gets negative tracking and tight leading (about -0.02em, 0.9 to 1.05), body near 0 and looser; spacing in rem so the reader's text size scales the layout. Hierarchy from weight, size and leading as a set.
- IDEA: Materials: the fixed bar is a real layer the text scrolls under with a soft edge mask where it overlaps, not an opaque strip with a 1 px border; `prefers-reduced-transparency` and `prefers-contrast: more` get a solid bar with a ruled edge.
- IDEA: Wayfinding answers four questions on every screen (where am I, where can I go, what is there, how do I get out) with location words only; "how do I get out" is Leave, always in the same place.
- IDEA: Simplicity is not minimalism: adding the frame grid to the contents makes 74 chapters simpler to grasp at once than a long quiet list.
