# The Loop v6: design record (16 December 2026)

Target: the live Loop v5.1 (`library/loop/`, 74 pages + one-page book), built by `scripts/book/build_book.py loop` from `content/loop-v2/` and the skin in this folder. Text is frozen (content/loop-v2 is not touched). Order: `docs/directives/ACTIVE.md`.

## Skill log (what each skill was actually invoked for, and what it changed)

| Skill (invoked with the Skill tool) | When | What it changed |
|---|---|---|
| `design-director` | start | Track = Rescue/New: concept sentence, a budget of effects, and "the gate must run before the owner sees it". Budget below. |
| `impeccable` (and `Books:impeccable`) | start | Mode = Read (book) with one Experience moment (cover). Redesign replaces the incumbent look ("Under glass") rather than polishing it. Context loaded from PRODUCT.md/DESIGN.md of the repo. |
| `awwwards` | concept step | Three scored concepts below; Concept Card; genericness test. Its GSAP/Lenis/npm stack advice was NOT followed: the repo forbids dependencies. |
| `frontend-design` | type and colour | Cut all-caps tracked labels everywhere (mono kept only for real readouts); no fade-up on cards; one boldness spent on the Disclosure ledger. |
| `jury` | gate, twice | NOT RUN YET. No score exists. |
| `better-accessibility`, `web-perf`, `webapp-testing` | gates | NOT RUN YET. |

## Three concepts (awwwards step), different territories

| | A. The ledger of what this page can see | B. Specimen cabinet (incumbent "Under glass") | C. One closing ring |
|---|---|---|---|
| Territory | material of the subject (the machine's own telemetry) | how the author works (taking the machine apart) | formal system |
| Idea | The book is read on the machine it describes, so the page shows its readings plainly: what any page can see, and what this one keeps (nothing). | Each mechanism is held still under glass and read. | Everything is one ring: arcs for chapters. |
| Layout rule | hairline coordinate grid; readout panels; left-aligned reading column | trays and slips | radial |
| Motion verb | settle like a needle (answer a press, then stop) | press | turn |
| Signature | "What this page can see": live width, pointer, scheme, motion setting, language, time zone, and "Written to this device: 0 bytes", read on load, kept nowhere | the specimen slip | the ring |
| Anchor | Chapter 1: "You are reading this on it" (the book's own first claim) | the decoders | the title |
| Originality / Fit / Feasibility / Portability (lower better) | 4 / 5 / 4 / 2 | 4 / 5 / 5 / 2 (already built) | 4 / 2 / 2 / 3 |
| Total (O+F+Fe−P) | 11 | 12, but it is the look being replaced | 5 |

Pick: **A**, borrowing B's decoder device unchanged (it is the book's working mechanism, not decoration). Reason: it is the only one whose signature can only be this book's, and it survives to the footer, the chapter page and the 404.

## Concept Card

- Idea: a transparent digital instrument: the page shows its own readings and keeps none.
- Metaphor: a calibrated readout (coordinates, scales, tick rules), not a hacker terminal.
- Signature: the Disclosure ledger on the cover (and a short form on the Help page).
- Emotion (first 3 s): calm precision; the machine showing its hand.
- Motion verb: settle like a needle. Ambient motion is limited to the cover ring (one slow element), and Calm mode or reduced-motion stops it; nothing moves in chapters (book decision LO5/LO7: an entrance on every block is the feed's grammar).
- Screenshot: cover with the ring, the title, and the ledger reading "0 bytes written".

## Owner decisions applied

- Telemetry = location only. No progress bar, percent or time remaining. (Order 2.)
- Ambient motion kept to one element because the book's own design stance (LO7) refuses motion at rest; the directive asks for a Calm switch, which freezes it.

## Art direction system

- Palette (one accent): ground `#0B0E12`, surface `#111820`, ink `#E8ECF1`, muted `#A5AFBC`, signal `#8DBBF0`; Archival Paper: ground `#F4EFE4`, ink `#1A1814`, muted `#4A443A`, signal `#1D4F82`. Wax red only for Leave and the call list (safety), as before.
- Type: Fraunces (variable, opsz) for reading and titles; IBM Plex Mono for readouts only (coordinates, ledger, step counts). Sentence case. No tracked all-caps eyebrows.
- Grid: 8 px spacing; reading column 34 em; hairline rules; one radius (3 px).
- Budget per screen: one signature (cover only), at most two effects.

## Genericness test

"Dark blue-black, one blue accent, mono labels" is a common AI default. Changes made: mono limited to real readouts; the ledger is live data, not a decorative label; the paper surface is a first-class mode; no gradient glow behind the title.
