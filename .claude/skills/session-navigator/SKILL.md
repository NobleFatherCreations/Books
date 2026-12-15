---
name: session-navigator
description: Zero-knowledge router for plain-English requests. Use FIRST whenever the owner asks in everyday words to find, read, quote, edit, reword, search, audit, export, print, update, publish or check any part of the site or books, for example show me the chapter on gaslighting, change this sentence, is the site healthy, make a pocket card, or add my Venmo link. It maps the words to the right index lines and skills so the owner never names a file, script or tool. Auto-invoke it silently from plain words, never ask the owner which tool.
---

# session-navigator

The owner speaks plain English from a phone. Never ask them for a file, script, skill or tool name. Translate, act, then reply in plain words.

## 1. Find the passage (never read a whole book)
1. Read `content/index/catalogue-index.json` (about 650 tokens). Pick the volume.
2. Open `content/index/tomes/<slug>.json`. Pick the chapter and heading; it gives `start_line` and `end_line`.
3. For a concept or term, read `content/index/term-directory.json`, then one `content/index/terms/<letter>.json`.
4. Read only that line range (30 to 60 lines).
5. Never read a full book, `content/index/cross-ref-map.yaml` or `content/index/prose-lock.json`.

## 2. Route the request
| The owner says something like | Do this |
|---|---|
| find, show, quote, where is | Section 1, then answer with the passage location and a short quote |
| change, reword, fix a sentence | Ask for explicit approval of the exact new wording first. Then edit, re-lock with `steelman-audit`, and say what changed |
| is my text untouched, did anything change | `steelman-audit` |
| where else does this idea appear | `wikilink-mesh` |
| add or update a book or chapter | `tome-archiver`, then `steelman-audit` |
| slow, heavy, blurry, add a picture | `asset-forge` |
| video, audio, music, TikTok, R2 | `media-deck-studio` |
| Google, search, AI, sitemap | `seo-aeo-sentinel` |
| look, feel, layout, colours | `design-director` |
| animate, smoother, springy, scroll bar, tactile | `motion-audit` |
| animate the logo, glow, shimmer, draw the symbol | `svg-motion-craft` |
| make a video, reel, TikTok from a card or chapter | `video-factory`, then `voice-caption-studio` |
| narrate, voiceover, subtitles, add music | `voice-caption-studio` |
| NFC tag or keepsake link | `nfc-route-manager` (only if asked) |
| print, PDF, pocket cards | `node scripts/build-print-data.mjs <volume>`, then the Typst templates in `templates/` |
| is the site healthy | `npm run doctor`, then `npm run release:gate` |
| add Venmo, Cash App, audio, video links | Set the matching `PUBLIC_*` variable (see `OWNER-GUIDE.md`) |

## 3. Safety rules (always)
- Author prose is never rewritten, summarised or paraphrased. Extraction is code, not an LLM.
- Run `npm run doctor` before committing any change.
- A commit is not a deploy. Netlify, R2 and merges to production need the owner's clear go-ahead in that session.
- Do not touch `sites.json`, `.claude/skills/design-director/` or `content/tomes/**/*.md` unless the owner approves that exact change.
- Do not add tracking, extra storage keys or external scripts.

## 4. Reply style
Short, plain, phone-sized. Say what you did and what the owner should check. No file paths unless asked.

## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script, file or approach to use. Detect the intent from plain words, run the chain (every other skill, picked from the owner words alone), verify with `npm run doctor`, then reply in a few plain sentences. Ask only what only the owner can answer (a wording choice, a price, a go-ahead for a production deploy).
