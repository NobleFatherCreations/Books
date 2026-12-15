# The Weighing: four design directions, built and steelmanned (2026-11-30)

Audience (owner, corrected today): anyone who wants to learn better ways to test discernment. People in danger are a subset the book protects (Leave, find-help, the safety note), not the frame for the whole design.
All four are the same markup and words (frozen); only the skin differs, so they compare fairly. Built in `design/scale-v6/skin-{a,c,d}.css` over the shared structure in `design/scale-v5/skin-b.css`; B is the current build. Sheets: `design/scale-v6/sheet-{a,b,c,d}.png`, `compare-phone.png`, `compare-desktop.png`. Rebuild any option with `SKIN=a|b|c|d python3 scripts/seo/build_scale_v2.py`.
References: no fresh reference fetch was possible here; the genre exemplars I'm designing against are long-read editorial sites, tool-in-text books (the Stripe Press kind), and instrument/data-sheet interfaces. Treat them as inspiration, not verified citations.

## Shared in every option (added today)
Movement tracker on every chapter and the contents; chapter numeral; cover with Start here and Search; situation chips and nine tool tags on the cover; tool cards as one object (tag with a hole and a perforation) with Copy this card; the safety gate that answers when you tick; quiz counter; page cross-fades; Safety note badge; Find help on the crisis page.

## A. The Instrument
**Concept:** discernment as measurement. Graph-paper ground, one amber hue, a ruler down every chapter's margin with a major tick each section, sections numbered like a data sheet, tool cards as instrument labels with registration corners, the dial drawn as a calibrated scale.
**Strongest case for it:** the most coherent with the book's own claim (a measuring discipline); the ruler gives long chapters a sense of place and progress; very distinctive; works well in print as a spec sheet; keeps the dark theme.
**Hostile case:** it can feel cold and technical for a book that is partly about feelings and mistakes; numbered sections and tracked caps risk reading as "template chrome"; the ruler adds visual noise down the whole text column; amber on graph paper is a known 'tool' look, less personal.
**Cost:** low; mostly CSS.
**Best for:** readers who like frameworks and checklists.

## B. Plain Speech + (current)
**Concept:** blunt, big sans type on a calm dark ground, one yellow accent; everything quiet except the type and the tags.
**Strongest case:** maximum readability; the voice (dry, direct) is carried by the type; fastest; least risk; already accessible and tested.
**Hostile case:** it is the safest of the four. Without the new additions it is a good dark reading skin with no memorable object; the new movement strip and tool tags help but it still looks like a well-made template. Weakest answer to "award-winning".
**Cost:** none (built).
**Best for:** readers who just want to read.

## C. The Ledger
**Concept:** weighing is accounting. Cool thermal-paper white, ink black, one red stamp; hard drop shadows; tool cards as tickets with notched sides; dashed rules like receipt cuts; the safety note as a rotated stamp.
**Strongest case:** the most ownable look and the one least like every other self-help site; the receipt metaphor fits the cost-of-refusing and track-record tools; light theme suits daytime reading and print; a real change of mood.
**Hostile case:** it drops the dark theme the owner asked to preserve; the heavy outlines and shadows are loud over 100,000 words; red is both brand and alarm, so the safety signal competes with the brand; more CSS touches the shared base (rail, buttons) and needs a full re-test for contrast; reading a long book on stark white is harder at night.
**Cost:** medium to high (full contrast and accessibility re-pass, discreet mode, print).
**Best for:** readers who like editorial print design; could ship as a light reading theme next to a dark one.

## D. The Dial
**Concept:** the dial is the book's one object. A drawn, tappable dial is the cover (seven positions, rude to abusive; tap a notch and the needle moves and names it); each chapter wears a ring that fills as you move through the six movements; round forms against hard type on an indigo-black ground.
**Strongest case:** the strongest idea and the only one with a signature interaction; it teaches the book's core model in two seconds before the first sentence; it makes the cover memorable and shareable; it ties navigation (ring), idea (dial) and tools together; everything else stays calm.
**Hostile case:** it replaces the painted cover image on the cover page (the art moves elsewhere); a toy dial can look gimmicky or trivialise abuse if the 'abusive' end is a cute notch; the dial must be accessible (keyboard, labels, reduced motion) and the words are frozen so it can only show what the book already says; more JS; less obvious for readers who just want chapters.
**Cost:** medium (dial component, accessibility, tests).
**Best for:** first-time visitors and sharing; the best candidate for "award-worthy".

## My recommendation
D's cover and chapter ring, B's reading pages, plus A's best small idea (the ruler tick on long chapters, optional). Offer C as a light reading theme later, not as the main look. Reasons: D gives the book an identity and an interaction; B keeps 100,000 words comfortable to read at night; C is the boldest but the costliest and breaks an owner preference; A is coherent but cold.

## Questions only the owner can answer
1. Pick a direction by picture (A, B, C, D, or D + B as recommended).
2. Should the painted cover image stay on the cover page if D is chosen (small, below the dial), or move to the About page?
3. Is a light reading theme wanted (C as an option)?
