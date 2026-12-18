# ui-ux-pro-max : what it produced for The Loop
Ran 18 Dec via the Skill tool: `search.py "editorial long-form book reading museum" --design-system --variance 8` and a typography domain search.

**Honest note: most of its design-system output is off-brief and is NOT used.** It returned a marketing pattern ("Hero + Testimonials + CTA"), a "book brown + page amber" palette on cream #FFFBEB, and Cormorant Garamond with Crimson Pro: the exact generic look this redesign exists to leave. (The same thing happened on the homepage; see ROOT-CAUSES.) What is kept:

- IDEA: Its style match was Brutalism: "sharp corners (0px), bold type 700+, visible borders, no smooth transitions (instant)". Kept as a material rule for the plate and bench directions: square corners, ruled borders that mean something, state changes that are instant marks.
- IDEA: From its typography search: a condensed display for impact with a plain reading face (its "Barlow Condensed / Barlow" pairing). Carried as: a condensed poster grotesk for titles and frame numbers, paired with a reading face that is nothing like it.
- IDEA: Its priority table puts touch first: every target 44 px with 8 px between; the old Loop's 911 and 000 links are 29 and 36 px wide. Crisis numbers become full-width rows, 56 px tall, in order of urgency.
- IDEA: "Bottom nav at most 5, predictable back": the fixed bottom bar keeps at most three things (Leave, Contents, one reading tool) and the top bar loses its duplicates; one Leave on screen, not two.
- IDEA: "Reserve space, CLS under 0.1": the hero object has a fixed aspect box and is drawn in SVG so nothing shifts when the script wakes it.
- IDEA: "Motion conveys meaning; no reduced-motion = fail": under reduced motion the plate is shown as the full still grid, which is also the scripts-off state; the still version is the primary design and the motion is the bonus.
