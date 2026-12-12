# Design-stage audit: At Will, The Silence, The Slow Take, The Loop (12 December 2026)

Independent check of the four v5 design passes (347a3b49, d80140b0, a87c4f93, 36923f65); I had no part in them. Nothing deployed. No Chromium here, so every finding is structural; nothing below says how a page looks.

**Checks per book:** check-contrast.py, check-build.py (Silence's and Slow Take's run against At Will, which has none), `remake-audit.py --all --written`, the impeccable detector (`--no-config`), and my scans of the built HTML: storage, outside requests, duplicate ids, labels, button types, motion and focus rules, first tab stop, every `tel:`/`sms:` target against its printed number, every `#fragment` link.

## At Will ("Your copy")

**Verdict:** a sound pick, well built. Three loose ends came from engine switches that arrived after its pass, and the house seal was still red. All fixed.

| Check | Result | Evidence |
|---|---|---|
| Skills and lenses | Mostly | 7 lenses and 6 connectors listed. Not listed: refactoring-ui, taste-skill, ui-ux-pro-max, ux-heuristics, web-accessibility, web-design-guidelines, review-animations, web-perf, gsap-* other than core, and impeccable shape, onboard, overdrive, live, init, document, extract. |
| Claims in code | Found | Copy on all 25 blockquotes (each a script to send); labelled fill-in inputs; Leave as a real link; tiles `tel:911`, `tel:988`, `sms:988`; Spectral split by range; no Bricolage; 0.18s fade, off under reduced motion |
| Three directions | Real, uneven | C gets one line; the agent that drew the directions also scored them |
| Built fully | Structurally yes | 87 pages: 0 storage, 0 outside requests, 0 unlabelled inputs, 0 untyped buttons, motion and focus rules on every page; contrast 100/100; sibling check-builds pass |
| Stance | Pass after fix | Nothing scored; recall answers are `<details>`; glossy red seal beside the red Leave (fixed) |
| Safety | Pass | Leave is the first tab stop on 87/87 pages; 47/47 tel/sms targets match |
| Audit | 0 failing, 0 warnings | |

**Strongest objection:** the "your copy" tools invite typing evidence and copying it on whatever device is to hand, often a work device. The book's own rule is that the log never lives on an employer device. The sheet note says nothing is saved, not "not on a work computer". One added sentence is the owner's call; no redesign is needed.

**Fixed** (design/atwill-v1/skin.py, rebuilt, checks re-run):
1. `ALL_UNIQUE_IDS`: 8 shared ids on all.html are now unique, with 0 broken links.
2. `SEARCH_NOSCRIPT`: added.
3. `TELIFY_ALL`: 22 numbers on all.html are now tappable.
4. The seal is drawn flat in the page's ink, so red means safety only, as the pass itself decided.

**Needs a browser:** bar and seal at 320/375px, sheets on phones, Copy with screen readers, forced colours, print one sheet.

## The Silence ("Low voice")

**Verdict:** the most coherent pick: the look and the safety work are one idea. Its behaviour still leaks in three places.

| Check | Result | Evidence |
|---|---|---|
| Skills and lenses | Mostly | Same gaps as At Will |
| Claims in code | Found | Whole-rest mark; router doors; print-alone (`@page{margin:0}`, title blanked); spoken "Reply copied"; cover lazy at the foot; 2px bar in a part ink |
| Three directions | Real | Each has a steelman and a critic line; a fourth was dropped with a reason |
| Built fully | Structurally yes | check-build 85/85; contrast 0 failures; scans clean |
| Stance | Partial | Nothing stored, red only for safety, seal flat; see the objection |
| Safety | Pass | Leave first on 85/85 pages; 199/199 targets match |
| Audit | 0 failing, 0 warnings | |

**Strongest objection:** subtraction reached the look, not all of the behaviour.
The index search box submits to `/silence/search?q=<his words>`, putting them in the browser history and the server's request log, under the line "Nothing you type leaves this page". "Share this page" copies the book's address to the clipboard where there's no share sheet, and "Copy a reply" leaves the reply there; clipboard history is a place a monitoring partner looks. This should change before deploy; it is an owner decision below because each fix has a cost.

**Fixed:** `TELIFY_ALL`. all.html had 0 tappable numbers; it now has 173, and all match.

**Needs a browser:** print-alone in three browsers, the rest mark, the bar at 320px, screen readers.

## The Slow Take ("Safety paper")

**Verdict:** distinctive and useful. Tapping any number to call it and the per-page numbers list are the right tools for this reader.

| Check | Result | Evidence |
|---|---|---|
| Skills and lenses | Mostly | Same gaps as At Will; find-skills accounted for |
| Claims in code | Found | Guilloche mask; the thread; numbers list built from existing `tel:` links, with a labelled Copy; print-alone; doors; 48px targets |
| Three directions | Real, uneven | C gets one line; critique marked "DEGRADED: single-context" |
| Built fully | Structurally yes | check-build 79/79; contrast 184 checked, 0 failures; scans clean |
| Stance | Pass | No log or tracking look; the parent is addressed directly; the mirror chapter is linked from the index |
| Safety | Pass | Leave first on 79/79 pages; 153/153 targets match |
| Audit | 0 failing; 2 warnings, kept at freeze | |

**Strongest objection:** cheque safety paper is a bank's visual language. In a book about scams that impersonate banks and agencies, the page borrows the look scammers forge, and it frames the parent through their money. Its light paper (#edf1e9) is also only ΔE 3.0 from The Loop's (#f5f1e8). Keep it, but have an adult child and a parent look at it in a browser before deploy.

**Fixed:** `TELIFY_ALL`. all.html went from 0 to 143 tappable numbers, all matching.

**Needs a browser:** the band on cheap screens and forced colours, the bar at 320px, the numbers list with a screen reader, print-alone.

## The Loop ("Under glass")

**Verdict:** the best-documented pass. The stance holds line by line.

| Check | Result | Evidence |
|---|---|---|
| Skills and lenses | Complete | Every skill and agent in `.claude/` is accounted for, some only in grouped rows |
| Claims in code | Found | 7 walkthrough lists; a stop mark that is never saved; `tel:+1` and `sms:` lines; 7 tiles; Copy hidden; Fraunces italic on 0 pages |
| Three directions | Real | Each has a steelman and a case against |
| Built fully | Structurally yes | check-build 78/78; contrast 368, 0 failures; scans clean |
| Stance | Pass | No `div.prog`, no position counter, no reveal hook, no ribbon element, no storage, Share hidden. "Step n of the list" gives no total. "Next, if this is you" is the engine's plain next link: quiet, offered, never automatic. |
| Safety | Pass | Leave first on 78/78 pages; 256/256 targets match (MY-RESET dials 1-800-697-3738) |
| Audit | 0 failing; 4 warnings (quoted app messages) | |

**Strongest objection:** the house script still ships a reading-progress ribbon, a scroll reveal and count-up numerals on every page. They are inert only because nothing places their hooks, so one house edit could switch them on in the book that promises never to show them. "Step through it… Finish" is a guided sequence too, but it is opt-in and has no count, so keep it.

**Fixed:** CSS guards in the skin. `.nf-ribbon` is hidden, and `.nf-r` and `.nf-pop` are forced visible. Rebuilt; the checks still pass.

**Needs a browser:** the bar at 375px (by the pass's own arithmetic, 367px), the tray in each system font, walkthrough focus, the tiles and `sms:…?body=` on a real phone.

## Distinctness

| | At Will | The Silence | The Slow Take | The Loop |
|---|---|---|---|---|
| Type | Spectral, with Plex Mono for typed fields | Source Serif 4 | Hanken Grotesk (the only sans) | Fraunces and Public Sans |
| Ground, light / dark | #fcfcfb / #0f1729 | #edeef0 / #14171a | #edf1e9 / #111813 | #f5f1e8 / #0e1116 |
| Idea | Memo; a carbon sheet means "yours" | Subtraction, 34rem column | Cheque paper, record thread | Specimen tray |
| Mark | Double rule with a folder tab | Whole rest | Guilloche band, dots on a thread | Open loop and closed ring |
| Tools | Copy, fill-in sheets | Doors, print-alone | Doors, numbers list, print-alone | Step-through, stop mark |

Four different books by type, mark and tools; not by colour alone (dark Silence and dark Loop grounds are ΔE 2.8 apart, light Slow Take and light Loop ΔE 3.0). Most shared features fit (Leave first, print a sheet, doors). Two look reflexive: print-alone without the book's name (essential in The Silence, arguable in The Slow Take) and weather.gov as the Leave target in all four with no per-book reason.

## Engine and proof

All seven switches added on 12 December default off: `LEAVE_HREF`, `EXTRA_JS` and `SEARCH_NOSCRIPT` to empty strings, `LEAVE_FIRST`, `ALL_UNIQUE_IDS` and `TELIFY_ALL` to False, and `TELIFY` to the engine's own `telify`. With no switch set, `leave_ctl()` returns the old button byte for byte. `build-proof.sh longafter` printed **PROOF OK: 108 files identical**, both before and after my rebuilds, and `library/longafter` was restored. I made no engine edits.

## Overall verdict

The owner's claim was that every design skill was run and audited, the best version chosen, and each book built fully into an award-winning dynamic interactive book. **It holds only in part.**

- **Run and audited.** Only in the weak sense: one agent applied each skill as a lens and wrote a row; no skill ran as its own process ("no agents started"), and the four passes were committed within 62 minutes. Three tables omit about ten installed design skills; none mentions seven impeccable commands (live can't run without a browser, but no table says so).
- **Best version chosen.** Defensible in all four, but on paper: directions were scored, never built and compared, and the bold option won by 5 or 6 points every time on its author's own scores.
- **Built fully.** Structurally yes, after these fixes: one stylesheet per book with light, dark, print and forced-colours rules; every claimed feature exists, is a real control and degrades with scripts off.
- **Award-winning.** Can't be judged: no screenshot exists.
- **Not logged.** The four picks are not in REMAKES-DECISION-LOG.md, and BOOKS.md still describes the old looks.

**Owner decisions before any deploy:**
1. **Index search** (all four books, and the live Long After) puts the typed words in the URL, against its own promise. Options: (a) make the box a link to the search page, where search runs in the page; (b) correct the sentence; (c) an engine fix. For The Silence, choose (a) or (c).
2. **The Silence:** hide "Share this page"; decide whether "Copy a reply" stays.
3. **Covers:** all four moved the cover to the foot of the index or into Updates.
4. **One chapter-count rule.** The Silence og says 81 and its index 77. The Slow Take index says 75 and contents 71. The Loop contents says 71 and its plan has 74. At Will says 80 and its plan has 83.
5. **weather.gov** as the Leave target.

## Skills sweep (12 December 2026, later the same day)

**Gap closed.** Every skill this audit found missing was read and run on each book it was missed on, and recorded in a "Skills sweep" table at the foot of each book's DESIGN-PASS.md (content/atwill-v2, silence-v2, slowtake-v2, loop-v2). Skills that need a browser or an install (prototype, webapp-testing, impeccable live) were not run; each row says what they need. Nothing deployed.

**Fixed in all four:** the search page's box sent typed words to the address bar and the server's log on Enter with scripts off, and both search boxes left spellcheck on (an enhanced spellchecker sends typed text off the device); the house veil held every link 190ms in browsers without view transitions. At Will also lost its view-transition blur and its dark veil, gained bottom scroll padding (focus not obscured by the dock) and an Undo after Clear. The Silence lost its dark veil flash. The Slow Take lost its page fade.

**Slow Take objections.** Light paper moved to #e4eedf (ΔE 6.3 from The Loop, now checked by its check-contrast.py; the distinctness table above is a snapshot from before). The engraved band stays in the page (not misleading there) and is gone from the share card, where it could pass for a bank notice in a message thread.

**Engine:** two new default-off skin switches in scripts/book/build_book.py, `SEARCH_SEALED` and `HOUSE_VEIL`, both set in the four skins. Proof: "PROOF OK: 108 files identical".

**What remains:** a browser pass for each book (listed per book); spacing off the 4/8 scale in all four (33 to 60 values each), to snap with screenshots; The Loop's index has no doors into its router chapter, and its print-one cleans up only on `afterprint` (owner's or next pass's call); tabular figures in tables (At Will, The Loop) once the font subsets are checked for them; dark Silence and dark Loop grounds are still ΔE 2.8 apart; owner decisions unchanged (Silence "Copy a reply"); extract candidates (Leave styling, flat seal, veil override, live region, print-one, font sync, contrast-check scaffolding) for a later engine pass.

## What was settled after this audit (12 December 2026)

Under the owner's delegation: (1) index search is private in all four (engine `SEARCH_PRIVATE`: the box has no name, the words travel after "#" and are wiped from the address; the live Long After still needs it); (2) The Silence drops "Share this page" (`SHARE = False`) and keeps "Copy a reply"; (3) covers stay at the foot of each index, open to the owner's overturn; (4) one count everywhere, every chapter page in the plan (`COUNT_ALL`; At Will 83, The Silence 81, The Slow Take 75, The Loop 74; At Will's share card redrawn); (5) weather.gov stays the scripts-off Leave target, open to overturn. The four picks are now in REMAKES-DECISION-LOG.md (S9, A15, SI16, ST15, LO18) and BOOKS.md.
