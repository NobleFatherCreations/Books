# The Loop: shape brief (Impeccable `shape` + `new-work`)

Status: **brief only. No code written. Awaiting owner confirmation.**
Produced by following `.claude/skills/impeccable/reference/shape.md` and `new-work.md`. The concept came from the skill's own roll, not from me (see "What the skill decided").
Mode: **Read** (the visitor understands something).

## Discovery (round 1), answers asserted from the owner's directive and `ACTIVE.md`
The owner said "you choose best options", so these are assumptions for them to correct, not answers they gave.
- **Job:** a free offline book that shows a reader how a machine learns a person through small remembered inputs. 11 parts, 69 chapters, prose frozen at 100% parity.
- **Reader:** someone shaken or unsure, usually on a phone, often late, who may be watched by someone nearby. Exit must be one action.
- **Success:** they can name what a page or app can see about them, and leave safely at any moment.
- **Untouched:** all prose, the 69-chapter structure, the stance (no progress, percent, streaks or completion marks), the other 13 books.
- **Would feel wrong even if polished:** hacker/Matrix tropes, a dashboard that scores the reader, anything that implies the page is tracking them.

## What the skill decided (new-work, "replace the visual world")
- **Rut named:** the dark glassy "tech dashboard", and its opposite, the warm cream serif book. Both excluded from the candidate list.
- **Seven grounded candidates, ordered by resonance (my list; written AFTER the script printed its index, so the order is disclosed as not blind):**
  1. OS permission sheets and settings panels (the screens this reader uses daily)
  2. Browser inspector panel (the tool that shows what a page sends)
  3. Bench instrument front panel (seven-segment readout, one reading at a time)
  4. **Thermal receipt tape: a machine printing an itemised list of what it knows, then tearing it off**
  5. Government weather bulletin (plain monospace text product)
  6. Aircraft emergency checklist card
  7. Library call slip
- **Roll:** `concept-seed.mjs --scope direction --mode read`, key `c3f59888`, **assigned index 4: the receipt tape**.
- **Challengers dealt (6), weighed on audience identification and product clarity only:** cloud quarry (fails clarity: a surreal world for a safety book); iridescent cloud edge (strong calm and "mark uncertainty", weak identification: nothing here is about weather); art-paul magazine (editorial, not digital); warm consumer app (the category standard: familiar but not "computer-digital", and it is the rut's cousin); exposure-record sheets (conflict-by-hatching is unrelated to this book); film cutting bench (its persisted "flag where you stopped" breaks the no-storage rule). None beat the assigned direction on both axes.
- **Not run:** the owner decision page (`serve-question.mjs`) and image sketches. No image generation tool exists here, so the cards would be text only. The owner's "you choose" stands in; they can re-roll.

## Selected direction: "Receipt" (assigned #4)
- **Idea:** the book is a till roll. A reading machine prints, in plain columns, what a page can see about you right now and keeps none of it. Chapters are lengths of tape with a tear line between them.
- **Visual world:** thermal paper in an instrument housing. Warm-white tape on a dark cabinet (dark Instrument surface) and a light tape-on-desk surface (Archival Paper). Ink is near-black. The thermal fade is the one motion idea: print appears line by line once, then rests.
- **Structure:** one narrow column that is also the reading measure (60 to 68ch for prose). Part openers are a header block (store-name equivalent: part title, roll number). Items are the page's "readings" (screen width, language, time, touch or pointer), printed as `label ......... value` rows. A chapter ends at a perforation. Contents is the roll index.
- **Safety:** Leave is a "VOID / TEAR OFF" control, always fixed, safe-area padded; Esc runs it. Crisis lines print as a footer block at the end of every roll.
- **Stance:** location only (part and chapter name on the tape header). No percent, no length remaining, no completion stamps. "Paid" or "complete" marks are refused.
- **Honest risks:** (1) receipt kitsch if the paper texture is overdone; (2) mono body text over 69 chapters is tiring, so the reading face must be a reading face; (3) the metaphor of "itemising" can imply the book is surveilling; every row must say it is read from this page and never stored; (4) the owner wanted "unmistakably computer-digital": a receipt printer is a computer's output, but the cabinet and live readout must carry that.

## Open decisions the builder must not invent
1. **Type.** Fraunces is pinned by owner decision LO10 for the reading text. The label/readout face is open: IBM Plex Mono is on the skill's training-default list and needs a stated reason before use. Resolve in the typeset step.
2. **Leave target:** google.com (directive) vs weather.gov (v5.1 live) vs about:blank (playbook). The directive wins unless the owner says otherwise.
3. **Single Esc vs the frozen prose "Escape twice".** Needs an owner call.
4. **Settings carried in links (no storage) vs the playbook's "URL-less".**
5. **Colour:** the skill's strategy is Restrained (neutrals plus one accent). Which accent is not chosen yet.

## Next, once confirmed
`impeccable craft-floor` → build in the generator (`design/loop-v1/skin.py` successor; never `library/` by hand) → `design-gates.mjs`, `fidelity.py loop`, axe, perf → a real jury run with a blind critic → finish reviewer and documenter. No deploy without a separate go-ahead.
