# Remakes decision log (At Will, The Silence, The Slow Take, The Loop)

Owner, 2026-12-10, verbatim: "I need you to do the whole book, audit, and design - every single thing start to finish and I will look at the final results to offer feedback. Make all decisions optimally, audit and steelman hour outputs, ensure mistakes from previous book builds are not repeated - and show me you have made this as best as you can , seo optimizes and writing quality top notch and no ai slop and sourced fully - all of it. For this book and the 3 others."

Every decision Claude made on the owner's behalf is listed here with its reason, so the owner can review and overturn any of them. Nothing is deployed until the owner says "deploy <book>".

## Shared (all four books)
| # | Decision | Why |
|---|---|---|
| S1 | Order: At Will, then The Silence, The Slow Take, The Loop. | Owner said At Will first; the rest follow BOOK-FLOW-V4 §7. |
| S2 | Writing agents run one at a time, one source file (about five chapters) each, on the highest model offered. The top model (Fable) returned "out of usage credits" on 10 Dec, so writing runs on Opus, the next tier. | CLAUDE.md dispatch rules; the Weighing showed big one-shot agents fail; owner asked for the highest-level agent. |
| S3 | Every chapter follows the Weighing v5 chapter standard (question headings, scene, recall, try, handoff, Sources) with a shape chosen per chapter. | It is the strongest chapter format the owner has approved. |
| S4 | Past mistakes are written into each brief as hard rules and checked by script (repetition, refrains, one term = one meaning, place-less law, credits, sources). | BOOK-FLOW-V4 §5 lessons; owner asked that previous mistakes not repeat. |
| S5 | Browser-based checks (screenshots at 375 and 1440, axe, overflow, reduced motion) cannot run on this machine: there is no Chromium and installing one is barred. Design is built and checked structurally; the browser guards must run before any deploy. | CLAUDE.md: never run `playwright install`; owner rule on installs. |
| S6 | Search demand is estimated from known high-volume US questions; Ubersuggest and Search Console are not reachable here. | Tools blocked from this machine. |

## At Will
| # | Decision | Why |
|---|---|---|
| A1 | Voice: best friend (owner's pick, A). | Owner, 10 Dec. |
| A2 | Places: US only, federal first, then "in most states", then named states. | Owner, 10 Dec. |
| A3 | Depth: full coverage, no word target; outline of 83 chapters in 9 parts. | Owner, 10 Dec ("full coverage"); outline in `content/atwill-v2/EXPANSION-OUTLINE.md`. |
| A4 | Example-story label: "Made up. You've worked with them." | Shortest of the four drafts, reads in one glance at a phone, says both "invented" and "true to life"; the other three lean on a single job type (shifts, office, clocking in) and At Will spans all jobs. |
| A5 | The pilot (01-i-a) is the quality bar; brief tuned after it: a little more friend-talk inside legal lists, don't reuse the brief's own examples, thinking exercises go in a printable sheet, facts already explained get a short line plus a link. | Read the pilot in full; it was accurate and clean but a touch formal in the legal lists. |
| A6 | US spelling throughout At Will (favorite, labor, organize); the new chapter slug is the-favorite-and-the-rest. | A US book for US searches; the old v4 text mixed British spelling. Converted in the final copy-edit pass. |

- **A7 (2026-12-10) Decoder fields follow the chapters.** Writers link Decoder pages where the text actually uses them, so each chapter's `decoder` list in plan.json is now filled from its own /playbook/ links after acceptance (route pages excluded; every slug checked to exist). Why: the build and the Decoder count audit read plan.json, and four chapters had empty lists while their text linked real patterns.

- **A8 (2026-12-10) At Will design: "The working file".** Kept the stance BOOKS.md set (Spectral, a working file, form-header rule, filed rows, navy and brass) and made it serve a reader under pressure at work: daylight paper by default with a deep-navy dark mode (read on a lunch break or in a parked car), a navy file cover on every page with a FILE / PART / CHAPTER rule for orientation, one folder-tab colour per part for wayfinding (all 8 inks pass AA on both papers, design/atwill-v1/check-contrast.py), and blocks drawn as the paperwork the book teaches (file note, carbon-slip case example, three-field decoder form with Copy, check-yourself cards that hide the answer until tapped, a one-line plan slip, cut-along sheets). Why not Long After's look: that book is night-to-dawn recovery; this one is daylight evidence-keeping, and reusing a skin across books is a past mistake (CLAUDE.md). Fonts: the v4 subsets, extracted to woff2 files, no new fonts. Built to library/_undeployed/atwill-v5 (not library/atwill) so nothing half-written can be deployed by accident; moved into place only on Shae's "deploy atwill".
- **A9 (2026-12-10) Engine: `--preview` flag.** build_book.py now refuses to build when any page lacks seo/question/short, unless `--preview` is given (draft only, never deploy). The Long After proof is still byte-identical (108 files).
- **S7 (2026-12-10) Web search allowance.** The writing pass used up this stretch's shared search allowance after 11 of 17 At Will files. The last 5 files need live fact checks, so they wait for the next stretch rather than being written from memory; design work went ahead meanwhile.

## The Silence (decisions made by me under Shae's 10 Dec delegation)

- **SI1 Voice: the friend who believes you first.** Plain, direct, low-literary (the book's design argument is subtraction and its brief asks for less literary), warm without being soft, no jokes near abuse. Why: disbelief (by police, family, friends and the man himself) is the main barrier the research names for male victims; the first job of every chapter is to be the person who believes him, then to be useful.
- **SI2 Country: US first, with one page for readers elsewhere.** US law and services throughout (protective orders, custody, police, the National Domestic Violence Hotline, 988), each legal line naming federal law or the state, like At Will; one "Outside the US" page with the national lines for the UK, Canada, Australia and Ireland. Why: the legal chapters are state-based and the library's other law-heavy remake (At Will) is US; men's services are thin everywhere, so the international lines are kept rather than dropped.
- **SI3 Coverage: full.** Expand from 46 chapters to what the coverage map needs (expected 70-80), keeping every live address.
- **SI4 Psychology the writing is built on:** the At Will base (two-minute version, chunking, worked examples, normalising with real figures, self-efficacy, implementation intentions, retrieval practice, autonomy support, peak-end) plus what this reader needs most: shame versus guilt (Tangney), masculine norms and help-seeking (Addis and Mahalik 2003), testimonial injustice (Fricker 2007), DARVO (Freyd 1997), psychological reactance (Brehm). All to be verified on primary sources in the writing pass.
- **SI5 Stance kept, and tested:** "this exists alongside the book for women, not instead of it"; no comparative-grievance sentence anywhere except the one licensed chapter (the v4 qa.js AUDIT 6 test becomes a remake-audit check).
- **SI7 Design kept:** Source Serif 4, subtraction (no italic hero, no cards, a plain ruled list, tighter measure), cool blue-grey. Built on the shared engine with its own skin.
