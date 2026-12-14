# Remake design core (shared by the At Will, Silence, Slow Take and Loop redesign sessions)

Written 14 Dec 2026. Each book's own prompt says what is unique to it; this file is what all four share, so it is written once. Where the book prompt and this file disagree, the book prompt wins.

## Ground truth
- Rules: `CLAUDE.md`, `.claude/rules/book-design-and-versioning.md`, `content/design/OWNER-TASTE.md` (phone is the primary target).
- Words are frozen: `content/<slug>-v2/` only, proven by `scripts/book/text-diff.py snap` before you start and `check` after every build.
- v5 is live since 14 Dec and builds into `library/<slug>/`. **That folder is live output: don't touch it, `book.json` or the old skin until the owner picks a comp.** Comps go in `design/<slug>-v2/comps/`, art in `design/<slug>-v2/assets/`.
- What a skin controls (checked in `build_book.py`, 14 Dec):
  - The whole index page (`K.index_html()`).
  - `CSS`, `EXTRA_JS`, `FONTS`, `PRELOAD`.
  - About 20 switches: `SHARE`, `PROGRESS`, `POSITION`, `LEAVE_FIRST`, `LEAVE_HREF`, `HELP_FOOT`, `TELIFY`, `SEARCH_*`, `HOUSE_VEIL`, `WHOLE_DESC` and others.
  - **New: `POST(kind, slug, html) -> html`**, default off. It runs on every chapter, contents, search and all page, so the skin can rebuild the top bar, rail, dock, mode pills and block order in Python without editing the engine.
  - The text-diff gate still has to pass after it.
- **Don't edit `scripts/book/*`, `docs/design-catalogue/*`, `docs/OPEN-ITEMS.md`, `MEMORY.md` or `sites.json`**: three other sessions run at the same time. If you need something the hook can't do, write it in `design/<slug>-v2/DESIGN-STATE.md` and stop.

## Safety contract (function, never look)
- **Leave:** it is the first tab stop on every page. With scripts on, it blanks the page and replaces history (about:blank). With scripts off, it is a real link (`LEAVE_HREF`). Pressing Escape twice also leaves.
- **Discreet mode:** sets the tab title to "Reading" and drops every plate.
- **Search:** sends nothing. Search words go after `#` and are wiped.
- **Storage:** nothing is stored (no localStorage, sessionStorage or cookies), and nothing is scored or counted.
- **Help:** the line "In danger now? Call" is in every footer, and every number is tap-to-call.
- **Fill-in sheets:** they save nothing.
- **Safety page:** stays art-light. Its first screen is the help itself, not a plate.
- **Banned:** calm, sterile, wireframe or minimalist "safe" looks. Safety is a function. The look is an art object.

## Gate 1: directions (then STOP)
1. **Reference board first** (design-director N2): five live award-level editorial or museum sites, one line each on what they do that we don't. Then three directions. The book prompt gives seeds; beat them if you can. For each direction give:
   - one concept sentence and the budget: one lead style, one signature move, one type system, one accent, at most three effects per screen;
   - a type pairing (open licence, self-hosted; check every character the text uses against the font's cmap, including `©`, `✕` and accented letters);
   - light and dark palettes in hex, with **ΔE ≥ 10 from every sibling's ground** (`library/{atwill,silence,slowtake,loop,longafter}`);
   - an ASCII phone wireframe of the index and a chapter;
   - the motion plan;
   - how Discreet mode looks;
   - the stance risk.
2. **Image prompts: 4 per book, not 20.**
   - Hero plate: light and dark, 9:16 and 16:9.
   - Signature object: isolated on flat #808080, one ratio.
   - One interlude: 9:16 and 16:9; the dark version is made in CSS where it can be.
   - One tileable texture: 1024 px.
   - Every prompt states the medium, subject, composition with a clear title zone, light, palette in hex, texture, the shared style token and "no text, no letters, no numbers, no logos, no watermark".
   - Generate at 2560 px. **Ship at 828 w for phone and 1600 w for desktop, as AVIF/WebP. The 500 KB budget is what ships per page, with one eager plate.**
3. **Public-domain sources:** the book prompt lists them. Read each item's licence line before downloading and log source, licence and URL in `design/<slug>-v2/ASSETS.md`.
4. **At most three one-line questions** to the owner. Four sessions are asking at once. Then STOP until the art is in `assets/`.

## Gate 2: pick by picture, then build one
- Three **static** phone comps per direction (390x844): the index first screen, a chapter first screen and the signature object at rest. Plus one 1440 frame each. The owner picks from the pictures.
- Then build the **winner only** as an interactive comp on real content:
  - the index, the long chapter named in the book prompt, the safety page and the contents;
  - light and dark, Discreet mode, reduced motion;
  - with scripts off: the signature shows a still state and nothing is hidden.
- Motion: native first (Pointer Events, a CSS `@property` spring or a 20-line spring, `IntersectionObserver`, CSS scroll-driven animations with a fallback). Vendor GSAP locally only if a scroll sequence really needs it, and say why.
- Banned mechanics are in `.claude/skills/design-director/SKILL.md`. Scroll-linked motion may stay under reduced motion; self-running motion stops.

## Things every redesign must also do (missed by the 14 Dec prompts)
- **Share card:** re-render `og.png` from the new design. No hand-painted counts and no ALL-CAPS label. Check the chapter count against `plan.json`.
- **Contents is designed, not listed:** each book prompt names an idea for it.
- **Print:** a print stylesheet in the book's own look. Fill-in sheets print alone, with no site name where the book prompt says so.
- **Dark `theme-color`** via a media query.
- **Accessibility settings:**
  - `forced-colors: active`: Leave and the help line stay visible.
  - `prefers-contrast: more` gets a plain-ground variant.
  - `Save-Data` and `prefers-reduced-data` get no plates.
- **404 page and the all page** in the new look (the engine builds `all.html`).
- **Discreet mode is designed as a look of its own**, not "the same page without art". The book prompt says what it should pass for.

## Proof and definition of done
- **Screenshots, read before any claim:**
  - 390x844, 360x780, 820x1180 and 1440x900;
  - light and dark;
  - Discreet mode;
  - reduced motion;
  - 200% zoom.
  - Run `node scripts/design-gates.mjs <url> <outdir>` on the comp.
- **Blind test:** the contact sheet at 390 beside the four siblings with titles cropped off. A fresh critic agent must name the book from its picture alone. Dispatch one agent at a time.
- **Floors (fail any = not done):**
  - AA contrast in both themes;
  - 44 px targets;
  - LCP < 2.5 s on throttled 4G;
  - CLS < 0.05;
  - no horizontal overflow at 320;
  - text-diff check passes;
  - `python3 scripts/release-check.py <slug>` prints PASS.
- **One critic:** an art director agent scores against the book's concept sentence. Every claim cites a screenshot file. There are no self-awarded 9/10s: the score is the critic's.
- **After the pick:**
  - build the skin in `design/<slug>-v2/skin.py` in small steps;
  - point `book.json` at it;
  - run `bash scripts/book/pipeline.sh --book <slug>`;
  - write a one-page `design/<slug>-v2/DESIGN-STATE.md`.
  - **Never deploy.** Deploying is the `deploy-site` skill, on the owner's words "deploy <slug>".

## Not yours to change (flag only)
- **"Last reviewed"** shows the build date on every chapter. It is an engine line, flagged once in OPEN-ITEMS. Don't change it per book.
- **Version numbers and changelog** go in `sites.json`, at deploy time, by the deploy session.

## Skills (use by phase; one line each on what it changed, drop any that changed nothing)
| Phase | Skills |
|---|---|
| Directions | `design-director` (binding process), `frontend-design` (type and colour), `impeccable shape` |
| Signature and touch | `apple-design`, `emil-design-eng` |
| Before the critic | `impeccable critique`, `better-accessibility`, `web-perf` |

`taste-skill` is for company sites: use its anti-slop list only. Its "not an art piece" rules don't apply here.
