---
name: media-deck-studio
description: Handle videos, short clips, audio players and posters. Use whenever the owner says add a video, add music or audio, make a TikTok clip, update the video page, the player is not working, or host media on Cloudflare R2. Auto-invoke it silently from plain words, never ask the owner which tool.
---

# media-deck-studio

Dormant until triggered.

1. Decks are authored as HTML and rendered to 9:16 MP4 with `hyperframes`. Source stays in Git; the rendered MP4 (`content/tiktok-deck/out/01-decoder.mp4` to `16-root.mp4`) does not.
2. MP4s go to Cloudflare R2. Any production write needs the owner's go-ahead. Pages embed `<video preload="none" poster="...">` behind a click-to-load facade. No autoplay.
3. Every video ships with a poster (AVIF/WebP, under 30 KB) and a transcript file whose words match the narration. Do not edit script prose.
4. Album audio: one persistent `<audio>` element survives navigation via the View Transition API, and each page binds to it by track id. Without View Transition support, fall back to a normal page load and resume from the stored time.
5. Respect `prefers-reduced-motion` and keep a visible pause control.

## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script, file or approach to use. Detect the intent from plain words, run the chain (video-factory for new clips, voice-caption-studio for narration, then asset-forge for posters), verify with `npm run doctor`, then reply in a few plain sentences. Ask only what only the owner can answer (a wording choice, a price, a go-ahead for a production deploy).
