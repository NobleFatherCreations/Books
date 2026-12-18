pick: c

# Juror 2 (editorial and print background)

Judged from `sheet.jpg`, `DIRECTIONS.md`, and the larger shots `b-phone-index`, `c-phone-index`, `c-phone-chapter`, `b-desk-index`, `c-desk-index`. I did not open the larger A shots; A is judged from the sheet alone. These are static shots, so no interaction was tested.

## A. The Instrument

The weakest of the three, and the one closest to the old verdict of "no idea on the page".

- Near-black ground, dot grid, glass panels, mono caps labels with wide tracking, a cyan and amber pair: this is the default look of every dev-tool, crypto and AI landing page of the last four years. A jury sees it forty times a week.
- The dial is a diagram, not an idea. It labels the loop; it does not make me feel anything about it. Turning it with a thumb shows nothing I could not read off the still.
- "Blue means the machine, amber means you" is a legend, and a legend is not a concept. In the chapter shot amber has all but vanished, so the code does no work where the reading happens.
- The giant faint "03" behind the heading and the waveform divider are decoration from a template. The numeral also collides with the part label.
- The dashboard look sides with the machine. A stressed reader lands on something that looks like the product that stressed them.
- In its favour: the chapter text is calm and legible, and the "short answer" panel is well set. It is the safest reading page. Safe does not win.

## B. The Cutting Bench

The strongest first impression and the best body-text surface, with the wrong temperament.

- The poster is a real poster. Anton at that size on flag orange has the confidence the other two lack, and black serif on a white window is the most readable chapter text on the sheet.
- But condensed black caps on a hot ground with thick black boxes is the neo-brutalist house style of the moment. It will look dated first.
- The ground shouts. Flag orange at full screen is the colour of a notification badge and a sale banner. For a reader who arrives stressed, at night, this is the feed's own volume turned back on them. The book's stance is quiet refusal; this is a louder ad.
- The white cross sits top right, next to a title, and reads as a close button. On a book whose first control is "Leave", that is a real confusion, not a quibble.
- The film metaphor fits loosely. A feed is not a reel that someone cuts; nobody edits it. Sprocket holes are also a stock motif.
- The chapter heading eats the whole first screen ("HOW A FEED DECIDES" in three lines of poster caps). Seventy-four of those in a row is tiring, and long titles will break badly.
- Pulling a part sideways as a strip of film is horizontal scrolling on a phone, the pattern the feed itself uses, and it fights the browser's back swipe.

## C. The Plate

The only direction where the concept and the book's argument are the same thing.

- Muybridge froze motion to show what it was made of. This book freezes the scroll to show what it is made of. The reader's finger plays the plate and lifting stops it: the rule "motion only follows the hand" stops being a restriction and becomes the signature. That is the kind of idea a jury can repeat in one sentence.
- It is the only one with a period, a material and a colour that nobody else in this field is using. Prussian blue with white line is ownable.
- The chapter strip (gather, narrow, predict, score) is the best single element on the whole sheet. It explains the chapter before a word is read.
- It is calm. A stressed reader gets a quiet blue page and a serif.

What is weak in it as shown:

- The twelve frames are almost the same drawing. They read as a grid of phone icons, not as a sequence. Until the motion is visible in the still, the concept is a caption, not a picture.
- The page gradient (lighter at top, darker below) is a screen habit. A cyanotype is flat and slightly uneven, never a smooth vignette.
- Desktop is unresolved: the subtitle runs through the descender of the "p" in "Loop", and the intro lines run the full 1240px, roughly 150 characters a line.
- Instrument Serif is used too small: the caption, the contents cells, the Leave button and the top bar are thin and condensed, and the pale blue italic caption on blue is low contrast.
- White text on a saturated mid blue for eight minutes will glow and tire the eye. The chapter body is not yet a proven reading surface.
- The filled white frame 5 on the plate has no stated meaning. In a book that refuses to mark your place it looks like a "you are here".

## Why C

A is competent and anonymous. B is memorable and wrong for the reader and the stance. C is the one whose signature interaction could not belong to any other book, and whose mood suits someone arriving on a phone under stress. Its faults are faults of drawing and typesetting, which can be fixed in the build. B's fault is its temperament and A's is its lack of an idea; neither can be fixed without starting again.

## Three things the builder must fix or push

1. **Make the plate a real sequence, drawn like a plate.** Each of the twelve frames must differ in a way the eye can measure: the thumb travels, the feed advances a fixed amount per frame, and the first and last frames match so the loop closes. Add the furniture of a scientific plate: a faint registration grid behind the figure, plate and frame numbers, a set caption line. The scrub must track the finger one to one, must not hijack vertical page scroll (decide the gesture axis and test it on a real phone), and must be a complete picture when untouched. Give the white frame a meaning or remove it. Then set a drawing system that can produce a strip for every mechanism chapter; if only three chapters get strips, the concept dies on chapter four.

2. **Prove the reading surface before building anything else.** Set one whole 8-minute chapter and read it on a phone in a dark room and in daylight. Deepen and slightly grey the ground behind body text, drop the gradient, use a soft off-white rather than pure white, Spectral at regular weight around 18 to 19px with about 1.6 line height, and hold captions and meta text to at least 4.5:1 contrast. Cap the measure at 60 to 66 characters on desktop. Do not ship the "red safelight" dark theme as described: red text on black is the least legible pairing there is. If a second theme is wanted, make it the print: blue ink on unbleached paper, which is also the true positive of a cyanotype.

3. **Typeset it like a printed book, not a web page in a costume.** Keep Instrument Serif for display only (roughly 24px and up); set the top bar, Leave, captions, contents cells and bylines in Spectral. Fix the desktop first screen on a real grid so the subtitle clears the descender and the plate aligns to the title's cap height. Design the contents contact sheets for 74 chapters at phone width with titles a thumb can hit and an eye can read (44px targets, no three-word truncations), and work out how a long chapter title sits in a frame. Keep the crisis block inside the system but make the numbers the highest-contrast thing on the page.
