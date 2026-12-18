# Brief: The Loop

## Subject and reader
A free book on how feeds, apps and ads are built to hold attention (dark patterns, data brokers, AI chatbots, kids online, what you can change). 74 chapters, 13 parts. Readers: adults who feel pulled by their phone, and parents of kids and teens. They arrive on a phone, usually from a search for one question ("why can't I stop scrolling"), often tired, sometimes in a crisis (the safety page covers sextortion, self-harm content, threats). Voice: the clear-headed engineer friend (LO1).

## Must keep
(functions and promises; no look is kept)
- Every word frozen: content/loop-v2 (text-diff check).
- Every live address keeps working (74 chapters, contents, search, all, sources).
- Leave: first tab stop on every page; with scripts it blanks the page; without scripts a real link; Escape twice leaves.
- Discreet mode; private search (words after #, nothing sent); nothing stored (no localStorage, sessionStorage, cookies).
- Help line in every footer; every crisis number one tap.
- Safety page (if-its-happening-right-now) art-light: the first screen is the help.
- Self-hosted fonts and art; the only outside request is the Cloudflare beacon.
- Built by scripts/book/build_book.py through a skin; never hand-edit output.

## Must not
- Nothing that counts, tracks, scores, stores or pulls the reader onward (LO5, LO16): no progress bar, no position counter, no percent, no minutes left, no streak, no badge, no auto-advance, no infinite scroll.
- Motion law (PROMPT-LOOP): motion may follow the reader's own hand and must stop when the hand stops. Nothing runs on its own.
- No hacker or Matrix cliches. No weapon imagery, no Rose Lotus mark, no faceless hat-man mascot.
- Must not look like its siblings (At Will, The Silence, The Slow Take, The Long After).

## Conflicts settled
(owner's newest words > the site's own stance and safety contract > standing rules > old notes)
- BOOKS.md says the Loop's "Design status: already excellent" and the design rule says "preserve the dark theme, numbered chapter cards". Owner's newer words (30 Nov "no restriction on design ideas, preserve nothing"; 18 Dec "top 0.01%") win. The old look is not kept.
- Owner's pinned visual spec for the Loop (16 Dec, branch claude/upbeat-edison-4hgmav, docs/directives/ACTIVE.md Order 3: obsidian ground, cyan = machine, amber = human, monumental numerals, drop cap, waveform dividers, cadence visualiser) versus the owner's 18 Dec order to prove the new process (directions from skills, a jury picks). Settled: the pinned spec is built faithfully as direction A and judged beside two others. Whichever wins, its ideas that survive in any look (cyan/amber meaning, oversized numerals, drop cap, hairline pull-quotes, cadence visualiser) are requirement rows. "Not allowed to disregard any; adapt or enhance."
- Pinned spec's progress thread, "Read Depth %", "minutes left", "CH.01 / 14" versus the book's stance (owner answer LO5 "location only, no progress"). Stance wins; adapted to a location with no total.
- Master directive "Leave runs location.replace('https://google.com')" and single Esc, versus the house safety contract (weather.gov, Escape twice; owner ruling R1 "every call I made on the four remakes kept ... Leave target"). The R1 ruling is the owner's later word on the Leave target; kept, and listed as reversible.
- Directive "body 18px, labels 15px or more" is adopted as this run's text floor (min_text=15).
- The stranded v7 restyle on claude/upbeat-edison-4hgmav (blind critic 7.1) is not merged: it is a repaint of v5.1 and this run rebuilds the structure.

## Live state
Live is v5.1 and matches the repo (docs/STATUS.md: MATCH, 0 of 79 pages differ). Source: content/loop-v2, skin design/loop-v1/skin.py, output library/loop (live output, not touched by this run). This run builds with RD_SKIN=design/loop-rd/skin.py into design/loop-rd/site.
