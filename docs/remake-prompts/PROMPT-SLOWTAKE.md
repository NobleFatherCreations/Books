# New session prompt: The Slow Take redesign (paste everything below)

You are art-directing **The Slow Take** (`slowtake`): a free US guide for adult children worried about a parent's money (scams, family and caregiver exploitation, what to say, who to call), 76 chapters. Often the parent is reading beside them. Body text stays large (18–20 px today). Three other sessions are redesigning At Will, The Silence and The Loop right now; The Slow Take must not look like any of them.

**First, read `docs/REMAKE-DESIGN-CORE.md`.** It holds the shared rules: frozen words, the live-output rule, the skin's `POST` hook, the safety contract, the gates, the definition of done and the skills. This prompt holds only what is unique to The Slow Take. Then run `git merge origin/main` and `python3 scripts/book/text-diff.py snap slowtake`. Read `content/slowtake-v2/DESIGN-PASS.md` for the reader's needs only.

## Concept to beat
**Reading slowly is the defence.** The scam works by hurry; the book works by close reading, done together at the kitchen table, with the parent still in charge.

## The signature: "Read the small print"
A thumb-sized lens with a glass rim, dragged over a specimen document drawn in the chapter's plate (a scam letter, a power-of-attorney form, a gift-card demand).
- What the lens brings up is the chapter's actual red flags.
- It must teach, not decorate. Every flag under the lens also appears as plain text beside the plate, with scripts on or off.
- The lens is a bonus view; the text is the real content.

## Seeds (beat them if you can)
- **A. Old Master Reading Room.** Dou's and Rembrandt's old women reading: window light on paper, oil glaze. The parent as the one who reads and decides. **The strongest fit for dignity.**
- **B. The Kitchen Table.** Seen from above: the day's mail, reading glasses, the landline, the chequebook, tea going cold, in the style of a still-life photograph. The signature can be sorting the mail into safe and suspicious with the thumb, which teaches the triage chapter directly.
- **C. Intaglio** (keep only if it passes the forgery test). Guilloche rosettes and hatched engraving as texture, never a note's layout. **Rule:** nothing shared from this book may look like a real bank, agency or government notice. The design audit already pulled the engraved band off the share card for this.

## Design ideas to develop (new on 14 Dec)
1. **A two-person layout.** Design 820x1180 (a tablet on the kitchen table) as a first-class size for this book only. It is two readers at arm's length: larger measure, larger type, and the lens big enough for two to see.
2. **The red flags as margin notes** in a real handwriting face (open licence), set as Tufte sidenotes beside the specimen letter. On a phone they sit inline under the line they mark.
3. **Contents as a sorted mail pile.** Each part is a labelled stack and each chapter an envelope edge with its title. It must stay plainly a book; never a statement or bill layout (forgery rule).
4. **Phone numbers as fridge cards.** Every number on "Numbers on this page" prints as a large tear-off card. On screen each number is one tap, at 48 px or larger.
5. **Discreet mode passes for a recipe or a crossword page.** Warm plain paper, no plates. Use the case where the parent's own scammer or the exploiting relative is in the room.
6. **Dignity in every plate:** hands and rooms of people still in charge. No frail, helpless, senile or infantilising imagery, and no walkers in the hallway.
7. **Share card:** re-rendered from the new design. Today's says 75 chapters; the book has 76.

## Pages for the interactive comp
- the index;
- the longest chapter;
- `if-its-happening-right-now` (safety page; art-light, every number one tap);
- the contents.

## Public-domain sources (verified 14 Dec; read each licence line)
- Gerrit Dou, *Old Woman Reading* (c. 1631–32), Rijksmuseum SK-A-2627, Public Domain Mark: https://www.rijksmuseum.nl/en/collection/SK-A-2627
- Rembrandt, *Old Woman Reading, Probably the Prophetess Anna* (1631), Rijksmuseum SK-A-3066: https://www.rijksmuseum.nl/en/collection/SK-A-3066
- National Bank Note proof sheet, NMAH, CC0. **For texture only, never layout:** https://si.edu/object/national-bank-note-proof-sheet%3Anmah_1341288
- BEP 1c Washington plate proof, National Postal Museum, CC0: https://www.si.edu/object/1c-washington-plate-proof:npm_0.242263.2918
- Fifth source: a CC0 still life of letters, spectacles or a writing table (Met, NGA, Cleveland, AIC). Note that one Smithsonian record (nmah_1633781) says "restrictions" despite its CC0 metadata: read the page.

## Known Slow Take defects the new skin must fix
- At 375 px the bar title wraps to two lines.
- `©`, accented letters and `✕` aren't in the base Hanken subset.
- There is only one `theme-color` (#e4eedf).

(Dropped from the 14 Dec list as fixed: "911" in "the federal 911 office" is no longer a call link.)

Run Gate 1 now and stop where the core says to stop.
