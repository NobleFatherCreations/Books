# The Long After: its own pass before launch (13 Dec 2026)

Repo only. Nothing deployed, nothing committed, `record-deploy.py` not run, no Netlify call. Version stays v6.1
(no bump, no Updates entry: those go in at deploy, on the owner's go-ahead). No share image changed
(`library/longafter/og.png` and `cover.webp` untouched), no font file changed, no other book's output touched.

This is the first pass allowed to change The Long After since v6.1. Until now every pass restored it byte for byte, so
the book-wide changes from fix passes A, B and C had not reached it. Everything below was made in the source
(`content/longafter-v2/*.md`), the skin (`design/longafter-v6/skin.py`) or the shared engine (`scripts/book/`), then
built with `python3 scripts/book/build_book.py longafter`. No built page was edited by hand.

`bash scripts/book/build-proof.sh longafter` now reports PROOF FAILED (the old builder `scripts/seo/build_longafter_v2.py`
no longer matches). That is expected: the engine is now the only builder for this book. The book was rebuilt with the
engine afterwards.

## Changes

### 1. Search descriptions in whole sentences
- Skin: `WHOLE_DESC = True`.
- Eight chapters whose short answer did not make a clean snippet got their own `desc:` header line in the source (the
  engine now reads `m.get("desc") or m["short"]`): a-to-z, surveillance-and-technology, find-help, the-card,
  helping-someone-in-year-one, finding-a-therapist-who-understands-this, when-your-child-is-pulled-in,
  if-youre-not-safe-right-now. Each uses only the chapter's own words.
- BEFORE (`a-safety-plan-for-after-youve-left`): "…and who to call. It…" (cut). AFTER: "A safety plan after leaving an
  abusive relationship covers your home, your routines, work, school, handovers, your phone and car, and who to call."
- BEFORE (first auto pick for `a-to-z`, rejected): "From The Long After by Shae Stovell, free to read online. Free to read
  online." AFTER: "The post-separation abuse terms people search for, from address confidentiality to vexatious litigant,
  each explained in a line or two."
- BEFORE (first auto pick for `find-help`, rejected): "Domestic abuse help near you is usually one phone call away. Domestic
  abuse help near me: start with your country's helpline below." AFTER: "Domestic abuse help near you is usually one phone
  call away. Here are the national helplines for the US, UK, Canada, Australia and Ireland."
- og:description and twitter:description come from the same value (0 mismatches).

| | Before | After |
|---|---|---|
| Descriptions ending in "…" | 96 of 101 | 0 |
| Longer than 160 characters | 0 | 0 |
| og/twitter different from the description | 0 | 0 |

(The redirect page has no description, by design: it is `noindex` and forwards at once.)

### 2. One h1 on every page
- `what-this-book-is-not.html` is the book's one retired address (a redirect to How to use this book), built by the
  engine's `redirect_html`. BEFORE: `<body><p>This page has moved: …</p></body>`. AFTER: `<body><h1>This page has
  moved</h1><p>Its new address: …</p>` plus the beacon (it had none in the repo: the old recipe needed a separate
  visit-counter run after every build). Only The Long After has an `old_redirects` entry, so no other book is affected.
- Pages with exactly one h1: 101 of 102 before, 102 of 102 after. Skipped heading levels: 0 before, 0 after. First
  heading on every page is the h1.

### 3. What the other books got in passes A, B and C
- **Drawer.** BEFORE: "Twelve guides for the festival world" on 101 pages; the drawer's own-book row had lost
  `aria-current="page"`; every page said `data-nf-page="silence"`. AFTER: "Twenty-one guides" on 101 pages, the
  current catalogue, `aria-current="page"` on The Long After's row, `data-nf-page="longafter"`. Fix made in the engine
  (`scripts/book/shell.py` `house()`: the canonical catalogue is put back after `house_parts` strips it), so the drawer
  is now byte-identical to what `nf-catalogue-sweep.py` writes; `nf-catalogue-sweep.py --dry` no longer lists
  longafter. The sweep itself was not run (it would rewrite other books).
- **988 name.** BEFORE "988 Suicide and Crisis Lifeline" (5 source lines: if-youre-not-safe-right-now sources,
  when-its-more-than-aftermath sources, find-help, and two all-sources entries; 5 built pages). AFTER "988 Suicide &
  Crisis Lifeline" everywhere (0 pages with the old name).
- **Not-professional-help line.** The notice on every page and in every footer. BEFORE: "Information, not legal, medical
  or therapeutic advice. If you are in danger, contact your local emergency services." AFTER: "Information, not legal,
  medical or therapeutic advice, and it doesn't replace help from a qualified professional. If you are in danger,
  contact your local emergency services." (101 pages.)
- **Licence line.** Already on all 101 pages (`© 2026 Shae Stovell · Free forever… CC BY-NC-ND 4.0`, `rel="license"`).
  No change.
- **Related books.** New, once, on the closing chapter `the-long-after` (the last page in reading order is the
  bibliography, so the skin sets `RELATED_SLUG`, a new engine option that defaults to the last page as before): "If this
  book helped, three others of mine go with it: The Sovereign Divine Feminine, for the relationship and the leaving, the
  part before this one; The Weighing, for telling control from an ordinary rough patch; and the Pattern Decoder, which
  names hundreds of tactics, one page each." Plain links, no counters. The Repair was left out: this is a survivor's book
  (pass B left The Long After out of The Repair's line for the same reason; the book already bridges to The Repair where
  a reader may recognise themselves).
- **AI and review lines.** BEFORE: only on For professionals (two bullets, first person "These books were written by
  me…"), which a general reader rarely opens, while How to use this book asked "Who wrote it, and how is it checked?"
  without them. AFTER, one place: How to use this book (where every page's "Full notice" link goes): "The Long After is
  written by Shae Stovell, with help from AI, as part of a free library. How that worked, and what was checked:
  noblefathercreations.com/about. Formal reviews have been submitted and are pending." (third person, to match that
  section, as pass C did for The Fracture). For professionals now points there: "How AI helped write it, and where its
  formal reviews stand: Who wrote it, and how is it checked?"
- **Compact help footer.** BEFORE: none (the numbers were one tap away behind the Help button, not on the page). AFTER:
  `HELP_FOOT = True`, the shared line on 101 pages: "In danger now? Call 911. Crisis: call or text 988. Domestic
  violence: 1-800-799-7233 or text START to 88788. Outside the US, use your local emergency number." (tap-to-call).
- **Leave.** Already on 101 of 101 content pages. No change.

### 4. Other open Long After lines (mechanical)
- **Deaf callers** (OPEN-ITEMS, 10 Dec). Find help, Help by need. BEFORE: "In the US, the National Domestic Violence
  Hotline has ways for Deaf people to reach it. Search "Deaf domestic violence hotline" for the latest details." AFTER:
  "In the US, the Deaf Hotline (ASL, by videophone) is 1-855-812-1001. It's open 24 hours a day and works with the
  National Domestic Violence Hotline." (wording and facts as verified by The Silence remake,
  `content/silence-v2/FACTS-TO-CHECK.md`; tap-to-call). Sources line on find-help and all-sources: "Hourglass; SignHealth;
  love is respect; the Deaf Hotline (ADWAS with the National Domestic Violence Hotline)". Source count unchanged (263).
- **Tap-to-call for love is respect** (10 Dec): now built (find-help links 1-866-331-9474).
- **Private search** (OPEN-ITEMS): `SEARCH_PRIVATE = True`; the cover's search box has no `name` (and no spellcheck), so
  words go after "#" and are wiped from the address. `SEARCH_SEALED = True` does the same for the search page's own box
  (Enter with scripts off sends no words), as the four remakes have.
- **data-nf-page** (OPEN-ITEMS): set per book (above).

### Engine changes and other books
`scripts/book/build_book.py` (desc override, `RELATED_SLUG`, redirect page h1 and beacon) and `scripts/book/shell.py`
(drawer) are shared. Their defaults leave other skins as they were, except the drawer: the next time a remake is built,
its drawer gets `aria-current="page"` back on its own row, the canonical attribute order, and its own `data-nf-page`.
No other book was rebuilt in this pass, and no other book's files changed.

## Not done (owner decisions or research)
- Licence: CC BY-NC-ND 4.0 stays; the move to CC BY-NC-SA 4.0 is the owner's call (asked 8 Dec).
- Title "Normal Breakup vs Narcissist Breakup: An Honest Test" (`abuse-or-a-hard-breakup`): owner's call.
- Hourglass (UK) "It's open day and night": Hourglass's own pages disagree; needs a source check, not a mechanical edit.
- Browser gates (375/1440 screenshots, axe, perf, first-screen help line at 390 px): no Chromium in this session.
- "2 SEO warnings" (5 "Read more" anchors, 2 keywords): `verify_seo.py longafter` shows no warnings now. The "Read more"
  links are what the FAQ structured data is built from, so they stay.

## Gates
- `pipeline.sh --book longafter --fast`: complete. Content audit 0 failing (97 written, 105,868 words); manifest 0
  disagreements; build; beacon 0 changed; SEO all findability checks pass; decoder links current; seal menu complete;
  credit gate passed (0 Tier A uncredited). Browser stage skipped (no Chromium).
- `remake-audit.py longafter --all --written`: 97 chapters, 408 failing, 4 warnings, 27 repeated sentences. Identical,
  line for line, to the same audit at HEAD before this pass: the remake checks (try, sort, handoff and so on) were
  written for the v5 remakes, and The Long After v6 predates them. Nothing new.
- `verify_seo.py longafter`: pass, 0 warnings.
- `longafter-sources.py`: 263 sources (research 120, law 70, services 73), 104 linked; clean.
- Built twice: 113 files byte-identical.
- One h1 on 102 of 102 pages; 0 skipped levels; 0 descriptions ending in "…".
- Beacon: 102 of 102 pages (`visit-counter.py library/longafter`: 0 would change; `--all`: 1,389 scanned, 0 changed).
- `node --check`: 405 inline scripts, 0 failures. JSON-LD: 0 parse failures.
- Fonts: no font file regenerated or changed. Share images: unchanged.
- `build-proof.sh longafter`: PROOF FAILED, as expected (see the top).
- READABILITY.md and MESO.md were regenerated by the pipeline (the new find-help and How to use this book text).

## Suggested Updates line (for the deploy, v6.2)
"v6.2 · [deploy date]. Search results now show a whole sentence for every page. Find help lists the Deaf Hotline
(1-855-812-1001), and the crisis line uses its full name, the 988 Suicide & Crisis Lifeline. A small help line with 911,
988 and the National Domestic Violence Hotline sits at the foot of every page. How to use this book now says the book
was written with help from AI and that formal reviews are pending. Searching from the front page no longer puts your
words in the address, and the last chapter points to three other books in the library."
