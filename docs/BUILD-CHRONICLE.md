# Noble Father Creations: Build Chronicle and System Architecture

Last updated 2026-12-15. Branch `feat/codex-v20-merge`. This is the single story of how the Codex reading shell was built, why, and how Claude is meant to run it.

## 1. Why it is built this way
- **Prose lock.** Your words across all 17 volumes (2,398 entries, 5.24 million words) are never rewritten. Extraction is a deterministic script, and every paragraph is SHA-256 hashed (`content/index/prose-hashes.json`). `npm run doctor` re-checks 2,398 / 2,398.
- **Zero token waste.** Claude never opens whole books. A 650-token catalogue points to a per-volume heading map and 42 small term shards, so any task reads only the 30 to 60 lines it needs.
- **Tiered budgets.** Entry reading pages keep a shell under 35 KB so a reader on weak signal gets a entry fast and can save a whole volume offline. Showcase pages (home, volume explorers, gallery) get up to 150 KB for animation and visual work.
- **Silent phone auto-pilot.** You talk in plain English. The 13 skills in `.claude/skills/` cost nothing until triggered, then chain themselves without asking technical questions.
- **Never uniform.** Each book keeps its own design stance (`BOOKS.md`).

## 2. Prompt by prompt
| # | What was built | Why |
|---|---|---|
| 1 | `scripts/extract-codex.mjs`, `.mcp.json`, `.claude/CLAUDE.md`, first skills, `content/tomes/` Markdown, catalogue and per-volume indexes, prose lock, `public/llms.txt` | Convert the books without spending tokens or risking rewrites |
| 2 | Sharded cross-references, registry, backlinks, bridges, graph coordinates, smart cards, draft pathways, loop-checked 301 redirects, offline guardrails | Instant recall across 17 volumes; links stored outside the prose |
| 3 | Astro shell, `theme.css` with Obsidian, Dusk and Parchment, gold-foil versus gold-ink, thumb-arc dock, Calm mode, Esc exit, card drawer, bridge notes, constellation | A calm, accessible, trauma-informed reading room with no animation framework |
| 4 | Glued-word fix in the extractor, every long entry compiled, image and audio manifests, media facade, support band | Whole library compiles with nothing split or skipped |
| 5 | Pagefind offline search, service worker with Save Volume, zoomable constellation, Typst print templates, R2 offload inventory | Readers can load a volume before a festival and print pocket cards |
| 6 | Sitemap, canonicals, Open Graph, JSON-LD, `llms.txt`, pinned `mcpdoc`, draft gating, the 8-point release gate | Findable by search engines and AI assistants, checked before every release |
| 7 | `session-navigator`, plain-English skill triggers, `PUBLIC_INDEXABLE`, 539 redirects merged, `npm run doctor`, `OWNER-GUIDE.md` | You never name a file or tool |
| 8 | Branch and deploy audit; the shell scoped under `/tomes/` as its own Netlify site; `scripts/hub-reconcile.mjs` | Never overwrite the live hub |
| 9 | Merged with `main` (hub v20); re-extracted 17 volumes; six volumes rebuilt as per-entry pages; indexes regenerated; 492 smart cards | Bring the newest books into the reader (1,913 to 2,398 entries) |
| 10 | Four new skills (`motion-audit`, `svg-motion-craft`, `video-factory`, `voice-caption-studio`), tiered budgets, spring easing, CSS reading hairline | Creative room where it is safe, speed where it matters |
| 11 | Rose Lotus mark removed from the whole `/tomes/` site; flagship landing screen; zoomable Fractal and Fractal² explorers; this chronicle | A museum-grade front door and a way into 670 entries |

## 3. What prompt 11 changed
- **Rose Lotus removed.** The pentagram SVG component, its animation CSS and its use in the footer band are gone. The Sovereign Divine Feminine volume and its text are untouched.
- **Landing screen** (`src/pages/index.astro`, served at `/tomes/`, styles in `src/styles/showcase.css`, loaded only by the landing screen and the two explorers): live telemetry (17 volumes, 2,398 entries, 5.24M words, 100% free); a three-door triage; a flip card drawn from the 492 smart cards; the constellation; a 56 px catalogue grid with one-tap Save offline. Calm mode flattens the flip and removes the grain.
- **Fractal and Fractal² explorers** (`src/components/Explorer.astro`): tier 1 four realms, tier 2 cluster drawers, tier 3 entry nodes with up to two cross-volume jumps (Pattern Decoder, Loop, Weighing, Repair first). Entry rows load only when a drawer opens (`explore.json`).
- Realm and cluster names are navigation labels chosen by rule in `src/lib/explorer.ts` (Fractal by entry number; Fractal² by the stage printed on each tactic page). Change them there if you want a different grouping. No entry text is touched.

## 4. How Claude runs it automatically
1. **Intent to skill chaining** (see `.claude/CLAUDE.md`): lookups and edits start at `session-navigator`; structure at `tome-archiver`; cross-links at `wikilink-mesh`; look and motion at `design-director` and `motion-audit`; audio and video at `media-deck-studio`, `video-factory`, `voice-caption-studio`; search visibility at `seo-aeo-sentinel`; `steelman-audit` before any commit.
2. **Surgical reading.** Catalogue, then per-volume map, then term shards, then only the line range. Never a whole book, `cross-ref-map.yaml` or `prose-lock.json`.
3. **Self-verification.** Before finishing, `npm run doctor` (7 checks) and `npm run release:gate` (8 criteria) must pass.
4. **Production writes** (Netlify deploys, R2, merges to `main`) still need your go-ahead each time.

## 5. Inventory
**6 MCP servers** (`.mcp.json`): `jcodemunch`, `context-mode`, `mcpdoc`, `playwright`, `sequential-thinking`, `higgsfield` (dormant until an API key is set).
**19 skills (13 listed here plus the six added in prompt 12):** session-navigator, tome-archiver, wikilink-mesh, steelman-audit, design-director, asset-forge, media-deck-studio, nfc-route-manager, seo-aeo-sentinel, motion-audit, svg-motion-craft, video-factory, voice-caption-studio.

## 6. Prompt 12: clean slate and homepage redesign (2026-12-15)
- **Astro shell removed** (`src/`, `dist`, service worker, Astro build scripts and dependencies). The earlier rounds are kept in git history (last shell commit `00b4334f8` on this branch).
- **Kept:** `content/tomes/` (2,398 / 2,398 entries, 5.24M words, word for word), `content/index/`, `design-director/` (read only) and all 6 MCP servers.
- **Words:** books, entries and projects. Never "chapters".
- **`hub/` is locked** to `origin/main` except `hub/index.html`, `hub/home-master.css`, `hub/home-master.js`, `hub/home-data.json`. `npm run doctor` checks this.
- **Rose Lotus mark:** banned everywhere.
- **19 skills** now: the 13 earlier ones plus `behavioral-ux-architect`, `visual-art-director`, `a11y-trauma-guardian`, `vanilla-microapp-craft`, `typography-editorial-craft`, `conversion-sanctuary-architect`.
