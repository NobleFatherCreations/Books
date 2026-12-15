# Owner guide (phone version)

You never need to name a file, script or tool. Say what you want in plain words. Claude finds the right place, checks it, and tells you what changed.

## Sentences you can copy and paste

**Find or read something**
- "Show me where the Pattern Decoder talks about gaslighting."
- "Quote the grounding step for Emotional Blackmail."
- "Which books mention isolation?"

**Change wording (safe)**
- "In the entry called <title>, change this sentence to <new sentence>." Claude will repeat the exact change and wait for your yes before touching your words.
- "Check my words are still exactly mine." This proves nothing in the books changed.

**Search and ideas**
- "Where else does love bombing appear across the books?"
- "Connect the entries about coercive control."

**Print and cards**
- "Make a print PDF of The Loop."
- "Make pocket cards for Dodging blame."

**Links and media, later**
- "Add my Venmo link: <paste link>."
- "Add my Cash App link: <paste link>."
- "Turn on the music and videos. Here is my media address: <paste address>."
- "Use this one song for the audio bar: <paste link>."

**Animation, symbols and videos**
- "Make the buttons feel springier."
- "Add a reading progress line to entries." (already on)
- "Make the Rose Lotus symbol shimmer." / "Draw the star in when the page opens."
- "Make a vertical video from the Emotional Blackmail card with a calm voice and music."
- "Make 5 reels from the Dodging blame cards, no music." (the 492 smart cards are the source; videos are saved to a staging folder, never published without your yes)

**The front page**
- "Change the three doors on the front page to start at <entry name>."
- "Show me what the front page looks like on a phone in Parchment mode."

**Health and release**
- "Is the site healthy?"
- "Is it ready to go live?"
- "Can Google and AI assistants find the site?"

**Reading pathways**
- "Show me the draft pathways." Review them in docs/DRAFT-PATHWAYS-REVIEW.md, then say "Publish the pathway called <name>."

## What is on and what is optional

| Item | Status |
|---|---|
| All 17 volumes, 1,913 entries, word-for-word | Active |
| Search across every entry, with filters | Active |
| Save a volume to read offline | Active |
| Calm mode, three looks, instant exit (Esc or the Exit button) | Active |
| Map of ideas across the books | Active |
| Search engines allowed to index | Active (set in the build settings) |
| Sitemap and AI reading map (llms.txt) | Active |
| Old page links redirecting to clean links | Active in the main site's redirect file, goes live at your next deploy |
| Venmo and Cash App links | Optional later |
| Music, audio bar and videos | Optional later (needs your media address) |
| Moving the 9 video files to Cloudflare R2 | Optional later. They stay in the project until then |
| Draft reading pathways | Optional later. Hidden until you approve |
| Print PDFs and pocket cards | On request |
| Going live (deploy, merge) | Only when you say so |

## Safety promises
- Your words are never rewritten, summarised or edited by a tool.
- Nothing goes live without your yes.
- No tracking, no ads, nothing stored about readers except their chosen look and calm mode.

## What was built, in one paragraph (updated 2026-12-15)
Eleven rounds built the `/tomes/` reader: your 17 volumes (2,398 entries, 5.24M words) word for word, offline search, Calm mode and Esc exit, 13 silent helper skills, 6 tool servers, a front page with a three-door start, a pattern card and a map, and zoomable explorers for Fractal and Fractal². Entry pages stay under 35 KB; showcase pages may use up to 150 KB. The Rose Lotus mark has been removed from the site. The full story is in `docs/BUILD-CHRONICLE.md`.

Update 2026-12-15: the `/tomes/` reader was removed. The front page is `hub/index.html` with its three helper files; nothing else in `hub/` changes unless you ask. Words used: books, entries, projects.
