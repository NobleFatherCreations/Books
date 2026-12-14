# New session prompt: At Will redesign (paste everything below)

You are art-directing **At Will** (`atwill`): a free US guide to the coercive workplace, 83 chapters in 8 parts. Its readers are frightened workers, often reading on a phone at lunch or on a work screen. Its core advice is **keep your own record**. Three other sessions are redesigning The Silence, The Slow Take and The Loop right now; At Will must not look like any of them.

**First, read `docs/REMAKE-DESIGN-CORE.md`.** It holds the shared rules: frozen words, the live-output rule, what a skin controls (including the new `POST` hook), the safety contract, Gates 1 and 2, the definition of done and which skills to use. This prompt holds only what is unique to At Will. Then run `git merge origin/main` and `python3 scripts/book/text-diff.py snap atwill`. For the reader's needs only (not as a style to keep), read `content/atwill-v2/DESIGN-PASS.md` and decision A15 in `docs/REMAKES-DECISION-LOG.md`.

## Concept to beat
A record you keep that the employer can't take away. Paper with a duplicate underneath, time and dates that hold up, the dull look of an office document used as cover.

## The signature: "Keep a copy"
The thumb lifts the top sheet of a chapter's key form and the carbon duplicate underneath shows in carbon blue. Let go and it settles back on a spring.
- It teaches: what shows on the carbon is the chapter's "write this down" lines, the ones the reader should copy into their own record.
- With scripts off, the carbon layer is shown printed under the sheet.
- One signature only. The date stamp idea stays a small detail (see 4 below), not a second signature.

## Seeds (beat them if you can)
- **A. Carbon & Ledger.** Triplicate carbon forms in white, canary and pink, typewriter platen ridges, perforations, rubber-stamp ink. Type: a typewriter-cut serif for heads with a plain text face. **The strongest fit; the risk is pastiche. No fake-vintage dirt.**
- **B. Time Clock.** The punch clock and timecard as the system: a steel-grey card, a red time stamp, Bundy patent drawings as plates. The clock is about who owns your hours, which is the book's subject.
- **C. After Hours.** The office at 2 a.m. as documentary photography (Hine, LOC) under one cold fluorescent tone. The reader's own record is the warm thing in a cold building. **Rule:** the light changes only when the reader acts, never on its own.

Union Broadside was dropped from the 14 Dec seeds: red-and-black wood type fails the work-screen glance test.

## Design ideas to develop (new on 14 Dec, pick what fits the chosen direction)
1. **Contents as a timecard.** Each part is a column or band of the card. Each chapter is a row, with its reading time set as a time stamp (`readMin` from `plan.json`). Nothing is punched for chapters read: nothing is tracked.
2. **The eight parts as file-folder tabs.** The `TABS` part colours already exist in the v1 skin. On a phone they become a bottom tab strip of folder tabs in the thumb zone; on desktop, a tabbed edge down the side.
3. **Discreet mode passes for a spreadsheet.** System font, a grey grid, a cell-like column, a tab title "Reading", no plates, no colour. It has to pass a manager glancing over a shoulder from three metres away. This is At Will's Discreet look; design it as a comp frame of its own.
4. **"Try" blocks and fill-in sheets as carbon forms** with a perforated tear line. The print stylesheet prints the form alone, in black, with a blank "Date" and "Witness" line. Dates in the evidence-log chapters take a small date-stamp treatment (ink, no rotation over 2°).
5. **On fill-in sheets, a line about which device to use:** "Do this on your own phone, not a work device." The words are frozen, so draft the line and get the owner's approval first.
6. **Share card:** a carbon sheet with the title typed on it, re-rendered from the build.

## Pages for the interactive comp
- the index;
- `being-managed-out` (long chapter);
- `if-youre-not-safe-at-work` (safety page; it stays art-light);
- the contents.

## Public-domain sources (verified 14 Dec; read each licence line before downloading)
- Bundy time-recorder patents (US patents of that age are public domain):
  - https://patents.google.com/patent/US393205
  - https://patents.google.com/patent/US671125A
- Lewis Hine, National Child Labor Committee, Library of Congress ("no known restrictions"): https://www.loc.gov/collections/national-child-labor-committee/about-this-collection
- Hine's composites (1913), Public Domain Review: https://publicdomainreview.org/collection/lewis-hine-s-composite-photographs-of-child-labourers-1913
- Taylor, *Principles of Scientific Management* (1911), with its charts and title page usable as texture: https://archive.org/details/principlesofscie1911tayl
- Fifth source: find a verified CC0 form, ledger or office-machine item (Smithsonian, Met, Cleveland or AIC) and say how you checked it.

## Known At Will defects the new skin must fix
- At 1440x800 on long chapters, the rail's last link ("Recall it") sits under the rail's Leave block.
- The cover sits at the top of the index, but decision S9 says covers stay at the foot. Decide which, and make the records agree.
- `©` and `✕` fall back to a system font in today's subsets.
- There is only one `theme-color`.

Run Gate 1 now and stop where the core says to stop.
