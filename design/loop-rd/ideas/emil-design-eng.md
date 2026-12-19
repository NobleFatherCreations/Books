# emil-design-eng, The Loop

Frame: the animation decision framework (frequency, purpose, easing, duration), applied to a book whose stance is
"motion only answers the hand".

- IDEA: The reel stops dead on release, no spring settle and no momentum. Emil's springs carry velocity for "alive"
  feel; here the absence of momentum IS the point: a slot reel coasts to keep you watching, ours stops the instant the
  thumb lifts. The contrast with every app the reader uses is the lesson, felt in the hand.
- IDEA: The receipt pull uses asymmetric timing (his hold-to-delete pattern): the paper follows the thumb 1:1 while
  pulling, and on release snaps back only to the nearest printed line in 180 ms `cubic-bezier(0.23,1,0.32,1)`, so it
  never ends mid-line and never feeds more paper by itself.
- IDEA: Damping at the end of the strip: past the last line the paper resists (friction, not a hard stop) and shows
  the torn edge: "That's the whole receipt." A feed never has this boundary; the book always does.
- IDEA: The Leave control has no animation at all (it may be used in fear, many times, by keyboard: Escape twice),
  only a 100 ms `scale(0.97)` press feedback; leaving is instant `location.replace`.
- IDEA: No stagger, no fade-in on scroll, no entrance. Contents rows and chapter text are on screen at first paint;
  the only movement on a page is what a finger is touching.
- IDEA: The index card lift (glossary): pointer-down raises the card 2 px with a shadow step in 120 ms ease-out,
  drag flips it about its top edge (rotateX up to 180 deg, 1:1 with the finger) to show coiner and date on the back;
  release below halfway falls back flat, above stays turned. Reduced motion: a tap toggles front and back with an
  opacity cross-fade of 150 ms.
- IDEA: All hover effects gated by `(hover: hover) and (pointer: fine)`; on a phone nothing reacts to a passing thumb.
