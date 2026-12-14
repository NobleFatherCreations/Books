# New session prompt: The Loop redesign (paste everything below)

You are art-directing **The Loop** (`loop`): a free book on how feeds, apps and ads are built to hold your attention (dark patterns, data brokers, AI chatbots, kids online, and what you can change). 74 chapters in 13 parts, for adults and for parents of kids and teens. The voice is the clear-headed engineer friend (LO1).

The book **refuses gamification and tracking** (LO5, `CLAUDE.md`):
- no streaks, progress bar, completion percentage, badges or stored position;
- no infinite scroll, auto-advance or "next" nudges, even as decoration.

Three other sessions are redesigning At Will, The Silence and The Slow Take right now; The Loop must not look like any of them.

**First, read `docs/REMAKE-DESIGN-CORE.md`.** It holds the shared rules: frozen words, the live-output rule, the skin's `POST` hook, the safety contract, the gates, the definition of done and the skills. This prompt holds only what is unique to The Loop. Then run `git merge origin/main` and `python3 scripts/book/text-diff.py snap loop`. Read `content/loop-v2/DESIGN-PASS.md` and LO1–LO10 for the reader's needs only.

## Motion law (decided; don't ask the owner)
Motion never pulls the reader onward:
- Scroll-linked motion may follow the reader's own scroll. It must be reversible, never pin in a way that traps, and **stop dead when the scroll stops** (no coasting on scroll).
- Nothing runs on its own, nothing counts and nothing rewards finishing.

## Concept to beat
**See the machine, then stop it.** The book takes the mechanism apart in front of you, and the design shows the loop as an object you can hold still.

## The signature: "Hand-cranked"
A persistence-of-vision disc (phenakistiscope) that animates **only while the thumb drives it**.
- Let go and it coasts to a stop through physical inertia, then stays stopped. Coasting after a hand's push is physics; coasting after a scroll is the banned kind.
- No autoplay, no snap-back, no reward.
- With scripts off, the frames show as a still strip.
- It lives on the index and at part openers, not on every chapter.

## Seeds (beat them if you can)
- **A. Optical Toy.** 1830s phenakistiscope discs and zoetrope drums, hand-coloured engraving, black lacquer and brass. **The strongest fit.**
- **B. Chronophotography Lab.** Muybridge and Marey: frame grids, measuring lines, sequential exposures. The signature is scrubbing a mechanism frame by frame with the thumb. This direction teaches the mechanics chapters best.
- **C. Mechanism Under Glass.** A dissected slot machine in a museum bell jar with specimen labels. **Rule:** it must read as dissection, never as play. No reels that spin to a result, no lights and no sound. Keep it only if it clears that bar in the comp.

**Colour:** not near-black with one bright accent (today's dark Loop is close to that), and ΔE ≥ 10 from The Silence's dark ground (today they are 2.8 apart).

## Design ideas to develop (new on 14 Dec)
1. **Contents as a contact sheet.** Each part is a strip of frames and each chapter one frame with its title. It is a still grid you can see whole, the opposite of a feed, and it shows no progress.
2. **The end of a chapter is a stop.** A held final frame, an "end of reel" mark, then quiet links to Next and Contents of equal weight. This is the stance made visible: the book lets you put it down. Keep the closed ring from LO10 if it fits.
3. **A printable disc.** A print stylesheet on one page lets the reader print a phenakistiscope to cut out and spin, away from the screen. It is hands-on and offline, with no score; owner to approve which page carries it.
4. **The "Invented person. Real mechanics." scenes** get their own treatment, like a specimen card or a lab plate, so fiction and mechanism read differently at a glance.
5. **Discreet mode is "stopped".** Every plate is replaced by one plain grey still, with system type. It passes for a homework or reading-list page on a shared family device. Tab title "Reading".
6. **Kids and teens part:** if its look differs, it differs only in plates, never in rewards or playfulness. A grade-9 reader gets the same respect.
7. **Share card:** re-rendered from the new design, with no ALL-CAPS label. Today's 74 was hand-painted; check it against `plan.json`.

## Pages for the interactive comp
- the index;
- the longest chapter in the kids and teens part;
- `if-its-happening-right-now` (safety page: sextortion, self-harm content, threats; art-light, every line one tap);
- the contents.

## Public-domain sources (verified 14 Dec; read each licence line)
- Phenakistoscopes (1833, McLean), Public Domain Review: https://publicdomainreview.org/collection/phenakistoscopes-1833
- Muybridge, *The Horse in Motion* (1878), NGA: https://www.nga.gov/artworks/206147-horse-motion
- Marey, *Chronophotograph of a Man on a Bicycle*, NGA: https://www.nga.gov/artworks/125658-chronophotograph-man-bicycle
- Marey, *Chronophotograph of a Flying Heron*, Cleveland, CC0 (confirm on clevelandart.org)
- Muybridge, *[Horse Jumping]*, The Met Open Access: https://www.metmuseum.org/pt/art/collection/search/286885

**Not usable:** Science Museum Group discs and cameras are CC BY-NC-SA.

## Known Loop defects the new skin must fix
- "Share this page" is hidden by CSS only and is still in every page. Set `SHARE = False` as The Silence does.
- `PROGRESS = False` must stay set (LO5).
- Public Sans Italic ships as a 108 KB TTF. "→" (on 73 pages) and "ğ" fall outside the subsets.
- The index has no door into `where-are-you-right-now`.
- Print-one cleans up only on `afterprint`, which iOS doesn't fire reliably.
- There is only one `theme-color` (#f5f1e8).

Run Gate 1 now and stop where the core says to stop.
