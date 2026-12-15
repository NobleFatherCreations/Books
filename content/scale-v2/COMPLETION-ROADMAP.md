# The Weighing: roadmap from here to "completely finished" (2026-11-28)

**Definition of finished:** every gate in section 9 is green, the owner has signed off on the final pages, the book is deployed and verified live against the repo, the link web (both directions) works live, and the ledgers (`sites.json`, `BOOKS.md`, `MEMORY.md`) match what is live. Nothing deploys without the owner's words "deploy The Weighing"; each other site deploys only when named.

**State today:** 12 of 15 text files rewritten and committed; 06-vi-a running; 06-vi-b and 07-tools waiting. Look B (Plain Speech) is built into the builder (speed and accessibility fixed). The 22 search descriptions are in. Names pass 2 done. Outreach, directories, and measurement setup are parked at the owner's request.

## 1. Finish the writing (3 files, one agent at a time)
| Step | What | Checks before I accept it |
|---|---|---|
| 1.1 | **06-vi-a** (running): THE LOGBOOK card, the Zainab/Malik swap, aftermath and unresolved cases | rewrite-check, voice-check (now also fails uncommon names), readability, block balance, links diffed, safety wording intact |
| 1.2 | **06-vi-b**: weighing-an-expert, helping-someone-else-weigh, weighing-after-youve-left, when-weighing-stops (safety: zero humour), changing-your-mind-out-loud, trust-as-a-skill-you-rebuild | same, plus the five danger conditions identical to the other safety pages |
| 1.3 | **07-tools**: the field card becomes **the kit** (the 8 tool cards, looked up by "what's happening to you?"); add the missing seventh gate line ("cutting me off from help, or making leaving hard or dangerous"); the 60-second weigh; the 38 FAQ answers refreshed against the rewritten chapters; A to Z gains the 8 named tools as entries (citable terms); sheets; limits | same, plus: tool names identical everywhere, FAQ answers still match their chapters |

Each agent writes its line-by-line audit first. I verify every file myself and commit it through the per-file gate.

## 2. Whole-book integration pass (me, scripts, no agents)
1. Rebuild; run `bash scripts/scale-pipeline.sh` (source checks, manifest, findability, on-page, Decoder links, seal menu, all-page axe, speed).
2. Re-run the whole-book voice scan from STEELMAN-2 and report before/after for the full 15 files.
3. Cross-chapter consistency by script: tool names, "three tests", "the kit", the safety lists (seven gate lines, five danger conditions) identical on every page that states them, book-wide name uniqueness, gender balance of harm cases, count of wider-lives cases (target 12 or more), and shape counts against CAST.md.
4. Regenerate the READABILITY, MESO and TAXONOMY reports; confirm 68/68 handoffs.
5. Re-snapshot the text so design can't change words.

## 3. Steelman 3: the content (one agent, then me)
**One agent** over the whole v5.1 diff, working from `review/STEELMAN-3-QUEUE.md` (about 35 flagged lines) and the owner's purpose rule. It checks:
- **Safety:** humour near safety content; danger lists; every doubt tool has its "doesn't apply if you're in danger" line.
- **Weaponisation red-team:** could an abuser quote a tool card, self-check or script to make someone doubt themselves?
- **Accuracy:** every added or changed claim; the two new citations; every removed unsourced claim stays removed.
- **Repetition:** jokes and mirror lines reused across chapters.
- **Examples:** realism, names, the 8 gender swaps, misuse cases, wider lives.
- **Tone:** each flagged line against "reflect honestly and own it without shame".

It fixes clear problems and writes `STEELMAN-3.md`; I verify the accuracy items. Anything judgment-based comes back to the owner as one short digest (about 10 lines, yes or no).

## 4. Owner checkpoint 1: content
The owner approves the digest and glances at two finished chapters. **Content freeze v5.1.** Any later text change reopens this step.

## 5. Visual design to finished (design-director, Rescue track, remaining steps)
Already done: look chosen (B), fonts and speed fixed, accessibility clean, quizzes in fours, movement cards, tool and self-check cards, the gradient drawn as a ramp.

| Step | What | Skills / tools |
|---|---|---|
| 5.1 | **Signature move everywhere it belongs:** the gradient ramp on the cover, in its chapter and on the kit | frontend-design, cognitive-design |
| 5.2 | **The kit:** one-screen phone form and one-page print form (8 tools, grouped by situation); printable sheets | apple-design, emil-design-eng |
| 5.3 | **Crisis page:** one clear "find help where you live" action near the top; the safety refrain (47 chapters) drawn as one small, recognisable guard box | ux-heuristics, better-accessibility |
| 5.4 | **Phone polish:** header hides on scroll (Leave stays in the dock), nothing hidden behind the dock when tabbing (WCAG 2.4.11), a phone-sized cover image, tap targets 44px, focus rings, 0.2 to 0.3s motion, reduced motion designed, discreet mode (kept, off by default) checked on the new look | impeccable polish, web-perf |
| 5.5 | **Every page type:** search (including no-results), contents, the whole-book page, redirect pages, 404, print | webapp-testing |
| 5.6 | **Gates:** `design-gates.mjs` on 6 pages (cover, a chapter, the gradient, the kit, the crisis page, a late-movement chapter) across phone-dark, phone-reduced and desktop-dark; I read every contact sheet | design-director law 1 |
| 5.7 | **One fresh critic** (`impeccable-finish-reviewer`) with phone, reduced-motion, desktop and late-movement shots against the concept sentence. I accept only findings that help the reader | design-director R5 |
| 5.8 | **Fix round:** each fix gets a guard in `design/scale-v5/check-*.mjs` that fails first, then passes; regenerate shots including a movement I against late-movement side-by-side | design-director law 2 |

## 6. SEO: the book's own pages (final)
1. All 68 descriptions checked (22 hand-written plus automatic); trim "What is coercive control?" to about 60 words; titles within length.
2. Keyword list: add the higher-volume variant for the "am I the toxic one" chapter; confirm each chapter's phrase is in its title, short answer and a question heading.
3. The 8 tools as citable entries: A to Z entries plus DefinedTerm structured data; FAQ schema regenerated from the refreshed answers.
4. `seo-audit`, `ai-seo` and `schema` re-run on the final build; the schema validator (now includes this book); `llms.txt` regenerated.
5. Internal link web re-verified: every `ch:` link resolves, no orphan pages, every chapter has 3 or more inbound links.
6. Sources: DOIs re-verified against Crossref for anything added.

## 7. Link web between the book, the Pattern Decoder and the other books
**Book to others (before release, scripted, live-checked):** every link from the book to the Decoder (about 99 pages) and to sister books (about 56 pages) re-checked live after the rewrite; `decoder-relink --check` clean.

**Others to book (after release, each needs the owner to name the site):**
1. The Weighing deploys first, so nothing links to a missing page. Every old v4 address still resolves (verified earlier; re-verified at release).
2. **Pattern Decoder:** rebuilt so its pages pick up the links to the v5 chapters (about 95); deploy on "deploy the Pattern Decoder".
3. **Sister books:** the 13-link plan (`CROSS-LINKS.md`) applied as targeted edits (never a full rebuild, per the standing rule), one site at a time on "deploy <site>": The Long After, Repair, The Loop, At Will, The Silence, The Sacred Divide, Feminine.
4. **Homepage:** The Weighing's llms.txt line fixed (tagline repeated four times) and the book featured, on "deploy the homepage".
5. After each deploy, a live check that the new links return 200 in both directions.

## 8. Release (only on "deploy The Weighing"; Netlify connector needed here)
1. Version v5: builder version, the on-page Updates line, and `sites.json` version and changelog in the same commit.
2. Rebuild; commit `library/scale`; stage without `*.md` or `qa.js`; deploy to site `27ab9f53-5850-4fb1-8bed-6513b33ee11f`.
3. Compare live against repo (md5) on 6 pages, on both the Netlify address and noblefathercreations.com/scale; confirm old v4 routes and inbound anchors resolve.
4. IndexNow ping; update `sites.json` lastDeploy, `BOOKS.md`, `MEMORY.md`, DESIGN-STATE and the handoff.
5. Owner phone card (at most 4 yes/no checks: touch feel, the real phone's layout, Leave on a real device, discreet mode).
6. Owner submits `/scale/sitemap.xml` in Google Search Console (two minutes).

## 9. Gates: all must be green to call it finished
| Area | Gate |
|---|---|
| Writing | 0 problems: rewrite-check and voice-check on all 15 files; 0 paragraphs over 90 words; grades within limit; 68/68 handoffs; safety wording identical everywhere; names unique and common |
| Steelman | STEELMAN-3 findings fixed or owner-decided; critic scores 4 or more on every axis; every flagged line resolved |
| Accuracy | every citation re-verified; no unsourced superlatives |
| SEO | verify_seo and on-page clean; schema validator clean; descriptions all within length; llms.txt current; no broken links; no orphans |
| Link web | all Decoder and sister-book links live; Decoder and sister books link back (after named deploys) |
| Design and UI | design gates 0 failures on 6 pages x 3 profiles; guards for every fix; no console errors; no overflow; nothing stuck at opacity 0 |
| Accessibility | axe 0 on every page, both themes; keyboard walk; focus never hidden; 200 percent text; reflow at 320px; reduced motion |
| Speed | CLS under 0.1, LCP under 2.5s on the cover, a chapter, the gradient and the crisis page |
| Safety and privacy | humour limits honoured; Leave works; no external requests except the one analytics beacon; nothing stored in the reader's browser |
| Words frozen | after the content freeze, text-diff shows only new interface strings |
| Release | live matches repo; ledgers updated; owner sign-off |

## 10. What this roadmap cannot promise
- **"Nothing missed" can't be proven.** The method is layered so one miss is unlikely to survive all layers: script scans of every sentence, an agent audit of every line, three steelman rounds, a design critic, independent re-verification by me, and the owner's reads. The owner remains the only check on real-phone feel.
- **Search authority** (other sites linking to the book) rises over months. The link web above is the part we control; outreach stays parked until the owner asks.
- **Cost:** roughly four more agent runs (two writers, one steelman, one critic), plus scripted work. The usage limit may pause it; work is saved after every file.

## 11. Connectors by step
Nothing is needed until step 8 (release): Netlify. Search Console and keyword tools only if the owner wants measurement after release. Everything else stays off.
