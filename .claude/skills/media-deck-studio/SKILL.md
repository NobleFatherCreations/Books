---
name: media-deck-studio
description: Manage hyperframes HTML-to-MP4 vertical decks, poster compression, transcripts, and persistent View-Transition album audio bindings. Use when building, re-rendering or embedding the TikTok decks or any video.
---

# media-deck-studio

Dormant until triggered.

1. Decks are authored as HTML and rendered to 9:16 MP4 with `hyperframes`. Source stays in Git; the rendered MP4 (`content/tiktok-deck/out/01-decoder.mp4` to `16-root.mp4`) does not.
2. MP4s go to Cloudflare R2. Any production write needs the owner's go-ahead. Pages embed `<video preload="none" poster="...">` behind a click-to-load facade. No autoplay.
3. Every video ships with a poster (AVIF/WebP, under 30 KB) and a transcript file whose words match the narration. Do not edit script prose.
4. Album audio: one persistent `<audio>` element survives navigation via the View Transition API, and each page binds to it by track id. Without View Transition support, fall back to a normal page load and resume from the stored time.
5. Respect `prefers-reduced-motion` and keep a visible pause control.
