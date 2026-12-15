---
name: video-factory
description: Make vertical 1080 by 1920 videos with kinetic typography from a smart card or any chapter, installing Remotion or Chromium on demand. WHEN TO AUTO-INVOKE whenever the owner says make a video, reel, TikTok, short or clip from a card, tactic or chapter. Use it silently and never ask which tool to use.
---

# video-factory

Dormant until triggered. Inspired by claude-remotion-skill, hyperframes and iart-ai/motion-skills.

## WHEN TO AUTO-INVOKE
Owner words like make a video, reel, short, TikTok, clip, from this card, from chapter N.

## Rules
1. Source text: a card from `content/index/smart-cards.json` (492 entries, field `t` title, `cat`, `g` gist) or a quoted passage found with `session-navigator` (30 to 60 lines at most). Quote it verbatim; never rewrite author prose. A caption or hook is written separately and labelled as such.
2. Output 1080x1920, 30 fps, 15 to 60 s, dark theme, `--gold` accent, one idea per frame, large type, safe margins for phone UI. Respect Calm mode: no flashing, nothing faster than 3 flashes per second.
3. Render with Remotion (`npx remotion`, installed on demand into a scratch folder, never into the repo `package.json`) or headless Chromium frames plus `ffmpeg`. Free and open source only.
4. MP4s never enter Git or a Netlify deploy. Write to `staging/video/` (git-ignored) and report the path. Hosting goes through `media-deck-studio` and Cloudflare R2, which needs the owner go-ahead.
5. Add `voice-caption-studio` for narration, captions and music.

## Chain
`session-navigator` (find text) then `video-factory` then `voice-caption-studio` then `media-deck-studio` (only to host). Summarise in plain words with the file path and length.


## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script, file or approach to use. Detect the intent from plain words, run the chain (see Chain below), verify with `npm run doctor`, then reply in a few plain sentences. Ask only what only the owner can answer (a wording choice, a price, a go-ahead for a production deploy).
