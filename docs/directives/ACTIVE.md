# ACTIVE OWNER ORDER (saved word for word, 2026-12-16)

## Order 1 (the original message; it ends mid-sentence as sent)

We are redesigning the live Loop site page.

# FINAL MASTER DIRECTIVE: Top 0.01% Ground-Up Redesign of *The Loop* (`noblefathercreations.com`)

You are acting as a Principal Creative Technologist, Art Director, Trauma-Informed UX Architect, and Accessibility/Performance Engineer. Your mission is to completely redesign and rebuild **The Loop** (*"The machine that learns you"* — Volume I in *The Catalogue*, shelved under *Screens and judgement*) on `noblefathercreations.com` so it stands out as an **unmistakably computer-digital, top 0.01% interactive digital book**—earning **10/10 across all audit categories** on Desktop (`1440x900`), Mobile (`390x844`), Small Mobile (`320x568`), and `200%` text zoom.

**CRITICAL CREATIVE & ENGINEERING MANDATES:**
1. **Pure Skill-Driven Art Direction:** Do **NOT** rely on base defaults, cliché hacker/Matrix tropes, or flat e-book templates. Delegate all visual direction, typography pairing, layout composition, surface materiality, and GPU motion choreography to the highest-caliber **Frontend Design / Awwwards / Impeccable** skills and **Awwwards / Playwright MCPs** in your environment—calibrated to make *The Loop* look and feel like a **living, tactile computer-digital instrument** while belonging seamlessly to `noblefathercreations.com`.
2. **Zero Shortcuts & Progressive Resilience:** Never truncate code with `/* ... */` placeholders, purge all unused legacy CSS/JS from the book bundle, and ensure 100% of prose renders readable even if JavaScript is slow or disabled (never lock content at `opacity: 0` in base CSS).

---

## PHASE 0: SKILL, MCP & REPOSITORY BOOTSTRAP (Execute Before Writing Code)
1. **Verify, Load, or Auto-Install Design Skills & MCPs (Note spelling: `awwwards` has three `w`s):**
   - Check `~/.claude/skills/`, `.claude/skills/`, active plugins, and connected MCP servers (`awwwards`, `playwright`).
   - **If any core skill is missing from `~/.claude/skills/`, install it immediately via bash:**
     - **Awwwards + Jury Critique Skills (`juliobsz/skills`):**
       `npx skills add juliobsz/skills -g -a claude-code` (fallback: `git clone --depth 1 https://github.com /tmp/juliobsz-skills && mkdir -p ~/.claude/skills && cp -r /tmp/juliobsz-skills/awwwards /tmp/juliobsz-skills/jury ~/.claude/skills/`)
     - **Impeccable Design Skill (`pbakaus/impeccable`):**
       `npx impeccable install --providers=claude --scope=global`
     - **Anthropic `frontend-design` Skill (`anthropics/skills`):**
       `npx skills add https://github.com --skill frontend-design -g -a claude-code`
   - **Check `awwwards` MCP (`awwwards-mcp`):**
     - If `awwwards` MCP is already connected in this session, call it to gather top editorial/digital-instrument references, typography pairings, and motion patterns.
     - If `awwwards` MCP is not yet registered, run `claude mcp add awwwards -- npx -y awwwards-mcp` (and if MCPs require a fresh session to initialize, also clone `https://github.com /tmp/awwwards-mcp` and read `skills/awwwards-inspiration/SKILL.md` directly so you have its full creative-direction rules immediately in this session without stalling).
   - **Read & Invoke Skill Instructions Directly:** Read the `SKILL.md` files for `awwwards`, `jury`, `impeccable`, and `frontend-design` from `~/.claude/skills/` and apply their exact creative-direction, craft standards, and critique rubrics throughout Phases 1–3.

2. **Read-Only Codebase, Build-Pipeline, Canonical SEO & Verbatim Prose Audit:**
   - Inspect how book pages are built (`build_books.py`, `build_home.py`, templates, `sites.json`, shared partials, `/media/v18/loop-480.webp` and high-res variants, local fonts, `<link rel="canonical">`, `og:*` tags, cache-busting asset versioning, and Netlify routing rules).
   - Scope *The Loop*’s bespoke computer-digital theme cleanly (via modular CSS/JS and data attributes) and fingerprint/version updated CSS/JS references in the build script so Cloudflare/browser caches never serve stale styles—while ensuring re-running the build pipeline **never overwrites your work** and **never alters the other 13 books**.
   - Snapshot the exact word count and full text of *The Loop* (every chapter, epigraph, note, and citation) before editing, and preserve **100.0% verbatim prose parity** (zero rewrites, zero omissions).
   - Verify every internal route (Library, *The Weighing*, *Pattern Decoder* tactic slugs, *Sources*) against actual repo files so **100% of links resolve (`200 OK`)**.

---

## PHASE 1: CONCEPT & ARCHITECTURE — "THE TRANSPARENT DIGITAL INSTRUMENT"
1. **Unmistakably Computer-Digital Craft (Calm, Elevated, Zero Clichés):**
   - Translate the book’s theme (*"The machine that learns you"*) into refined, museum-grade digital materiality—precision structural grids, crisp live reading telemetry (chapter coordinates, scroll progress, reading time remaining—computed strictly in-memory), subtle optical screen materiality, and bespoke interactive reading mechanics that expose how algorithmic loops work while keeping Shae’s prose serene and effortless to read.
   - **Touch vs. Pointer Discipline:** Gate all hover-reactive telemetry/effects strictly behind `@media (hover: hover) and (pointer: fine)` so touch devices never experience sticky hover states or double-tap delays.
   - **Zero-Storage Reader Calibration Controls:** Include accessible in-page controls letting readers toggle:
     - **Surface Polarity:** *Digital Instrument* mode vs. warm, low-glare *Archival Paper* mode (**WCAG AAA `>= 7:1`** body prose contrast in both modes).
     - **Reading Scale:** *Standard (`18px`)* vs. *Large (`21px`)* body typography.
     - **Calm Mode:** Instantaneous freeze of all ambient motion and optical textures (also triggered automatically by `prefers-reduced-motion: reduce`) with 100% identical layout geometry.
2. **Seamless Continuity, Bidirectional Chapter Hash & Inline Tactic / Concept Lookup:**
   - Maintain cohesive site navigation (`Books`, `Tools`, `Workshop`, `Music`, `About`, `Get help`), *The Catalogue* access (`Volume I · The Loop`), cover art (`loop-480.webp`), and direct shelf cross-links to **The Weighing** (*How to be right about people*) and **The Pattern Decoder** (335 tactics).
   - **Bidirectional Chapter Hash Sync (`history.replaceState`):** Smoothly update the URL hash as the reader moves through chapters (and honor direct `#chapter-*` arrival with clean scroll-margin offset) without polluting `pushState` history or touching browser storage.
   - **Accessible Chapter Index (`role="dialog"` on Mobile) & Quick-Jump:** Full keyboard focus-trap, focus restoration on `Esc`/close, `aria-current="location"` on the active chapter, `>= 44x44px` trigger, instant in-book keyword/concept jump filter, and effortless `Previous Chapter` / `Next Chapter` progression.
   - **Non-Destructive Inline Pattern Callouts:** Allow readers to inspect referenced tactics (*Variable reward*, *Intermittent reinforcement*, *Outrage bait*, etc.) inline without losing their reading position.

---

## PHASE 2: NON-NEGOTIABLE GUARDRAILS (Privacy, Trauma-Informed Safety & Performance)
1. **Zero Storage, Zero Telemetry & Discreet Exit Hygiene:**
   - `localStorage.length === 0`, `sessionStorage.length === 0`, and `document.cookie === ""` at all times, and no persistent Service Worker storage.
   - Zero runtime external CDN requests (Cloudflare beacon only). Self-host all fonts, scripts, styles, and images.
   - **`Leave now` + `Esc` Quick-Exit:** Must execute `window.location.replace('https://google.com')` so the browser **Back** button cannot bounce a distressed reader back onto the page. Padded with `env(safe-area-inset-bottom)` so it **never** overlaps chapter prose, mobile navigation, or footer crisis lines. All outbound links carry `rel="noopener noreferrer"`.
2. **Trauma-Informed Safety & Ethical UX:**
   - **Zero Dark Patterns:** No infinite-scroll traps, no urgency timers, no manipulative nudges.
   - **Bans:** Zero rose-lotus motifs; zero weapon imagery; never use the faceless hat-man mascot as filler art.
   - **Offline Print & Forced-Colors Resilience:** Support `@media (forced-colors: active)` and provide a clean, ink-saving `@media print` stylesheet (crisp black-on-white typography, floating UI hidden) so readers can safely print or save chapters as PDFs.
3. **Typography, Performance & Accessibility:**
   - Use preloaded local `.woff2` fonts (`font-display: swap`; **zero** generic `Inter`/`Roboto`/`system-ui` defaults).
   - Body prose `>= 18px` (`60ch–68ch` optimal reading measure); all UI/telemetry/footer labels **`>= 15px` minimum**.
   - Every visible interactive control on mobile (`390x844`) must have `width >= 44px` and `height >= 44px`, and **zero horizontal overflow** (`scrollWidth <= innerWidth`) across `1440px`, `390px`, `320px`, and `200%` text zoom.
   - Initial load transfer **< 750 KB**; `CLS === 0.000`; `0` console errors and `0` console warnings; steady 60fps scrolling (`0` frames > 33ms); `<script type="speculationrules">` for instant return navigation.
   - High-visibility `16px` Crisis Support block (`911`, `988`, `1-800-799-7233`, `Text START to 88788`, all `>= 44px` tap height) with `padding-bottom: calc(92px + env(safe-area-inset-bottom))` so `Leave now` never covers text, plus valid `Book` / `CreativeWork` Schema.org JSON-LD.

---

## PHASE 3: SKILL-DRIVEN EXECUTION & TWO-PASS `/jury` VISUAL AUDIT LOOP
1. Execute your loaded design skill workflows (`awwwards`, `impeccable`, `frontend-design`) to craft the complete visual system, layout, and custom digital interactions.
2. Run a headless Playwright verification + `jury` (`axe-core` + screenshot) visual audit at **`1440x900`**, **`390x844`**, **`320x568`**, and **`200%` zoom**:

(message ends here)

## Order 2 (owner answers, same session)

- On the conflict between the book's "no progress bar / no completion percentage" text and the "scroll progress / reading time remaining" telemetry: owner chose **"Location only, no progress"**. Telemetry shows where you are (movement, chapter, section) and never how much is done: no percent, no bar, no time remaining. Prose and stance stay intact.
- Owner warning (pasted from another branch): skills must be ACTUALLY ACTIVATED with the Skill tool, not just read as files. Reading a SKILL.md is not using the skill. Record one line per skill on what it changed. No self-scoring: scores come from a real `jury` run. No describing screenshots that were not opened.
- Owner on the target: "The new Loop is saved in your Books repo on GitHub, but it isn't on the website yet. It's in the library/_undeployed folder, in the Loop's v5 folder ... I couldn't open the repo from here to check the exact folder name." 
  Checked in the repo (2026-12-16): there is no `library/_undeployed/loop-v5`. The v5 remake was deployed on 14 Dec as v5.1 and now lives in `library/loop/` (82 files), built by `design/loop-v1/skin.py` on the shared engine; `docs/STATUS.md` shows live = repo (MATCH, v5.1). Its design pass is the open item.

## Order 3 (16 Dec): owner-pinned visual spec, supersedes the receipt direction (a pinned brief beats the roll)
Verbatim summary of the pasted text (full text in the chat transcript):
1. Architectural scale: chapter numbers as monumental margin landmarks clamp(4.5rem,9vw,8.5rem) / lh .85 / opacity .12 (anti-plainness list: clamp(5rem,10vw,9rem)) with tabular mono coordinates tracking .14em. Display serif + geometric/humanist sans body at 64ch + tabular mono telemetry.
2. Surfaces: base #090B0E; 24px dot grid rgba(255,255,255,.035) masked out behind the reading column; smoked glass #11141A, 1px top-lit gradient border (.12/.14 -> .02), inset 0 1px 0 rgba(255,255,255,.08/.09), pointer-tracking 320px radial spotlight on hover; cyan #38BDF8 = machine, amber #F59E0B = human agency; Paper mode vellum #F5F2EB.
3. Art/motion: hero pairs 3D-tilted loop-480.webp with concentric SVG feedback-loop diagram rotating with scroll velocity; SVG waveform dividers (erratic spikes resolving to calm sine); Variable-Reward Cadence visualizer and expandable Pattern Decoder tactic cards as machined instruments, spring toggles cubic-bezier(.34,1.56,.64,1), clip-path headline reveals cubic-bezier(.16,1,.3,1).
Anti-plainness: no Inter/Roboto/Arial/Helvetica/system-ui as primary; tabular mono .14em; oversized numerals; Chapter 1 drop cap; hairline pull-quotes. Four-layer background: obsidian + top radial cyan bloom rgba(56,189,248,.12); dot grid via mask-image; inline SVG feTurbulence grain opacity .025; glass panels.
"If you cannot do this exactly, adapt and/or enhance it. Not allowed to disregard any."
Pasted blueprint also proposed: top amber/cyan reading progress thread, "Read Depth 00-100%", "Est. minutes left", "CH.01 / 14". These CONFLICT with the owner's earlier answer "Location only, no progress" and the book's stance; adapted, not applied (reported).
