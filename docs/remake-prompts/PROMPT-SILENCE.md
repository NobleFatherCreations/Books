# New session prompt: The Silence redesign (paste everything below)

You are art-directing **The Silence** (`silence`): a free US guide for men in coercive relationships, 81 chapters. The reader may be read over the shoulder or have his phone checked. The book's stance is part of its credibility:
- it sits beside the book for women, not instead of it;
- it never says "brave";
- it makes no comparative grievance (decisions SI5, SI9 in `docs/REMAKES-DECISION-LOG.md`).

Three other sessions are redesigning At Will, The Slow Take and The Loop right now; The Silence must not look like any of them.

**First, read `docs/REMAKE-DESIGN-CORE.md`.** It holds the shared rules: frozen words, the live-output rule, the skin's `POST` hook, the safety contract, the gates, the definition of done and the skills. This prompt holds only what is unique to The Silence. Then run `git merge origin/main` and `python3 scripts/book/text-diff.py snap silence`. Read `content/silence-v2/DESIGN-PASS.md` and SI16 for the reader's needs only.

## Concept to beat
**Being believed: a quiet room where something is finally said out loud.** The art must hold silence (rooms, distance, light, the unsaid) and still be bold. Bold here means scale, material and light, not noise.

## The signature: "The room"
A painted interior heads each part. As the reader scrolls a chapter, light crosses the floor and a door opens one step.
- It is scroll-linked and reversible, and nothing runs on its own.
- At the chapter's end the door stands open.
- With scripts off it is a still plate at mid-light, and the text is fully legible at every step.

Dropped from the 14 Dec prompt: "a held press that brings a muted line up from near-silence". Low-contrast text fails AA, so it can't ship.

## Seeds (beat them if you can)
- **A. The Hammershøi Room.** Grey northern light, doors open in a row, empty chairs, a figure from behind; oil-paint grain. **The strongest fit.**
- **B. Nocturne.** Whistler's blue-and-gold river fog, dark first. The fog thins as the reader scrolls, which suits the chapter "The fog". **Risk:** dark ground near The Loop's. Today they are only ΔE 2.8 apart; the core asks for ≥ 10.
- **C. Score of Rests.** An engraved music manuscript where only rests are written: whole rests, fermatas, a full bar of silence, heavy engraved type. A purely typographic direction; it costs no plates.

## Design ideas to develop (new on 14 Dec)
1. **Time of day by part.** Each part's plate is the same room at a later hour, from morning light to evening lamp. This is a fixed art choice per part. Nothing is stored and nothing tracks where he is.
2. **Contents as a floor plan.** Each part is a room and each chapter a door, drawn as one architectural plan. On a phone it stacks as a sequence of rooms, scrolling down the corridor.
3. **The first sentence said out loud.** Each chapter opens with its first sentence set large and alone in the room plate. That is the book's "saying it out loud" as typography, not as an effect.
4. **A rest as the chapter end:** a fermata or whole-rest mark, now at a size you'd see (today's 32x6 px mark goes unnoticed). Before the safety page there is a full bar of rest.
5. **Leave treatment:** the word "Leave" stays and stays obvious, framed as a doorway with a line of light. It must read as Leave at a glance, and it stays first in tab order.
6. **Discreet mode passes for a plain news article:** neutral sans, white, no plates, no title art, tab title "Reading". Print-alone sheets print with no book name or address (keep that function). Keep `SHARE = False`.
7. **Share card:** a room plate with the title in the light on the floor, rendered from the build. The count must match `plan.json` (the 81 on today's card was hand-painted).

**Image rule:** never bruises, fists, shouting or a man crying into his hands. It is a cliché, and it outs the reader.

## Pages for the interactive comp
- the index;
- `the-fog`;
- `if-youre-not-safe-right-now` (safety page; art-light, its first screen is the help);
- the contents.

## Public-domain sources (verified 14 Dec; read each licence line)
- Hammershøi, *Interior, The Music Room, Strandgade 30* (1907), AIC, CC0: https://www.artic.edu/artworks/270002/interior-the-music-room-strandgade-30
- Hammershøi, *Moonlight, Strandgade 30*, The Met Open Access: https://www.metmuseum.org/art/collection/search/441933
- Hammershøi, *Strandgade, Sunshine*, Cleveland Open Access: https://www.clevelandart.org/art/87891
- Whistler, *Nocturne in Blue and Gold: Valparaiso*, Smithsonian, CC0: https://asia.si.edu/explore-art-culture/collections/search/edanmdm:fsg_F1909.127a-b
- Whistler, *Nocturne: Blue and Silver, Battersea Reach*: https://asia.si.edu/object/F1902.97a-b/ (confirm CC0 on the page)

## Known Silence defects the new skin must fix
- At 1440 the rail's Leave word renders top-left and underlined inside its red box; the other books centre it.
- `©`, `é`, `ü`, `æ` and `✕` aren't in the base Source Serif subset.
- There is only one `theme-color` (#edeef0).

Run Gate 1 now and stop where the core says to stop.
