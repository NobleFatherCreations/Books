---
name: The Loop, "The Plate"
colors:
  ground: "#0c2748"        # Prussian blue, the cyanotype
  plate: "#081c38"         # the darker blue a drawing sits on
  card: "#12305a"
  ink: "#f4efe4"           # warm paper white: all reading text
  ink-soft: "#c5d2e6"
  rule: "#3b5785"
  machine: "#9cd0f2"       # pale blue line: everything the machine does, in every drawing
  hand: "#f2c063"          # amber: the reader's hand. Every link, every control you can touch, the thumb in the drawings
  leave: "#c8372d"         # red means the way out and nothing else
  dark-ground: "#120807"   # the darkroom
  dark-ink: "#f1e4d8"      # text stays paper white under the safelight
  dark-machine: "#f0604a"  # the plates turn safelight red
  dark-hand: "#ff8b6b"
typography:
  display: { family: "Instrument Serif", file: display.woff2, use: "titles and numerals of 24 px and up only", tracking: "-0.025em", leading: 0.9 }
  text: { family: "Spectral", files: [text.woff2, text-i.woff2, text-sb.woff2], size: "19px (18px on small phones)", leading: 1.62, measure: "35rem" }
  mark: { family: "Jost", file: mark.woff2, use: "buttons, labels, frame numbers", size: "15px minimum" }
spacing: { unit: 4px, gutter: 16px, cell-gap: 6px }
radii: { all: 0 }
motion:
  press: "scale(.97), 120ms, cubic-bezier(.23,1,.32,1)"
  plate: "moves only while a finger moves it; a flick coasts with decay .994 per ms and settles on a frame; a touch stops it dead; never self-starts; reduced motion: no coast"
  scroll: "nothing is revealed, pinned, counted or animated by scrolling"
---
# Why

The old Loop refused every trick and so looked like it had no design. This one makes the refusal visible: a feed is motion you cannot see the parts of, so the book freezes it into frames, the way Muybridge froze a horse. A part's chapters are the frames of one motion (posts falling into a ranked order, a crowd pulled into two camps, a strip being cut). The only thing that moves is the plate on the first page, and only under the reader's finger.

Carried from the owner's 16 December spec: one colour that always means the machine and one that always means the reader; large display numerals; drop cap; hairline pull-quotes; no Inter, Roboto, Arial, Helvetica or system font as a primary face. Not carried: the obsidian dashboard look (three jurors called it the stock dev-tool look), scroll-driven rotation and reveals (they move without the hand).

Jurors' conditions built in: frames that visibly differ, deeper and greyer ground with no gradient, warm white text, display face only at large sizes, a plainer face for marks, contact-sheet contents with a drawing per chapter, a designed chapter end, safelight tinting the plates and not the text.
