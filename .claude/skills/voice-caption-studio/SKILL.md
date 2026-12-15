---
name: voice-caption-studio
description: Create free neural voiceovers with edge-tts, word-synced subtitles and background music mixed from the playlist with ffmpeg. WHEN TO AUTO-INVOKE whenever the owner says narrate this, add a voice, add subtitles, add captions, or put music under a video. Use it silently and never ask which tool to use.
---

# voice-caption-studio

Dormant until triggered. Inspired by wshuyi/remotion-video-skill and anything2explainer.

## WHEN TO AUTO-INVOKE
Owner words like narrate, voiceover, read it aloud, subtitles, captions, add music, mix the track.

## Rules
1. Voice: `pip install edge-tts` on demand (no API key, $0). Default calm voice `en-US-AriaNeural`, rate `-5%`. `edge-tts --text-file in.txt --voice <v> --write-media out.mp3 --write-subtitles out.vtt` gives word-timed subtitles.
2. Text is verbatim book text or a clearly labelled caption. Never paraphrase author prose.
3. Music: pick from `content/index/playlist.json` (176 tracks, field `tracks`). Mix with `ffmpeg` at about -22 dB under the voice with sidechain ducking: `-filter_complex "[1:a]volume=0.12[m];[0:a][m]amix=inputs=2:duration=first"`; fade out 2 s.
4. Burn captions with large, high-contrast type, or ship the `.vtt` alongside. Keep everything in `staging/video/`; no MP4 or MP3 in Git.
5. If the sandbox blocks the edge-tts host, say so plainly and offer the Mac route in `docs/LOCAL-VIDEO-MCP.md`.

## Chain
`video-factory` then `voice-caption-studio`, then `npm run doctor`. Reply with length, voice and file path in plain words.


## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script, file or approach to use. Detect the intent from plain words, run the chain (see Chain below), verify with `npm run doctor`, then reply in a few plain sentences. Ask only what only the owner can answer (a wording choice, a price, a go-ahead for a production deploy).
