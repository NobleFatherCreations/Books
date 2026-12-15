# Marketing rules (binding; moved verbatim from CLAUDE.md on 2026-12-08)

Read before any social, video-clip or outreach work.

## Channel routing

- Books → warm, curious, value-first voice.
- Craft/business (NFC wax seals, candles, resin) → visual, premium,
  product-focused voice.
- Music → mood, behind-the-scenes voice.
Tag content by category at creation; never manage channels by hand.

## Clip pipeline (long video → many posts)

Input: timestamped transcript. Output: 30–50 clips (15–90s), each with
start/end time, hook title, category, virality score, caption, 5 hashtags.
Then: Claude writes an FFmpeg batch script to cut + crop to 9:16; Whisper
auto-captions; category tag routes each clip to its channel. Always surface
the top 5–10 "post first" clips. Free/open-source stack only.

## Outreach system

Loop: Analyze (core value, ideal audience, hook) → Find (~20 real targets)
→ Draft (personalized, <150 words, leads with value to *their* audience) →
Track (`outreach-tracker.csv`). **Human-in-the-loop is mandatory** — never
auto-send. Frame: "I made something free that will genuinely help the
people you serve," not self-promotion.
