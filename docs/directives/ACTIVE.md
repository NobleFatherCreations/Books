# ACTIVE DIRECTIVE from the owner (verbatim, saved 2026-12-16). Re-read before acting. Delete this file only when the owner says it is finished.

We're gonna try this.  Download these and beginnwitj this prompt • Anthropic Official frontend-design skill: npx skills add https://github.com/anthropics/skills --skill frontend-design
• Awwwards + Jury Skill (juliobsz/skills): npx skills add juliobsz/skills -g (includes /awwwards creative direction and /jury blind screenshot critique)
• Awwwards Creative Direction Skill (tponscr-debug/claude-skill-awwwards): GitHub
• Awwwards MCP (awwwards-mcp): claude mcp add awwwards -- npx -y awwwards-mcp (pulls live Awwwards references, palettes, and scroll/hover animation choreography)
• Playwright MCP: Official browser inspection and DOM/visual audit server.

document:
# MASTER DIRECTIVE: Top 0.01% Redesign of `noblefathercreations.com` via Elite Design Skills & MCPs

Your mission is to completely redesign and rebuild the `noblefathercreations.com` homepage (`build_home.py`, CSS, and `home.js`) from the ground up to earn **10/10 across all 13 audit categories** on both Desktop (`1440x900`) and Mobile (`390x844`).

**CRITICAL RULE ON CREATIVE DIRECTION:**
Do **NOT** rely on your base training defaults, and do **NOT** settle for safe, flat, or generic web templates. You must delegate all art direction, typography selection, spatial composition, visual depth, and motion choreography to the highest-caliber **Frontend Design / Awwwards / Impeccable / Taste** skills and **Design / Browser MCPs** available in your environment.

---

## PHASE 0: SKILL, MCP & REPOSITORY DISCOVERY (Execute First)
1. **Audit & Activate Installed Skills and MCPs:**
   - Inspect `~/.claude/skills/`, `.claude/skills/`, active plugins, and configured MCP servers.
   - Invoke the elite design and critique skills present in your environment (such as `/awwwards`, `frontend-design`, `impeccable`, `taste-skill`, `design-motion-principles`, `ui-ux-pro-max`, or `awwwards-mcp` / `maxibestof` / `playwright` MCPs).
   - If elite design skills (`anthropics/skills` `frontend-design`, `juliobsz/skills` `awwwards` & `jury`, or `impeccable`) are not yet installed and network/CLI installation is permitted in this workspace, install them first so you execute with full creative-direction tooling.
2. **Read-Only Codebase & Asset Inventory:**
   - Inspect `build_home.py`, existing CSS/JS bundles, data manifests (`sites.json` or equivalent), local font files, audio files, and `/media/v18/`.
   - Catalog every real book cover, pendant daylight/night photograph (`portal-*-day-720.webp`, `portal-*-night-720.webp`), NFC diagram, audio file, signature asset, and internal route so **100% of links and media resolve (`200 OK`)**.
   - Extract Shae Stovell’s first-person founder story (`"Someone studied the way I love..."`) and preserve every single word **100% verbatim**.
   - Keep `build_home.py` as the single deterministic build generator for `index.html`.

---

## PHASE 1: NON-NEGOTIABLE GUARDRAILS (Content, Safety & Engineering Constraints)
While your active design skills have total creative authority over the aesthetic, typography, layout system, and animations, every creative decision must obey these hard invariants:

1. **Zero Storage, Zero Telemetry & Discreet History Hygiene:**
   - `localStorage.length === 0`, `sessionStorage.length === 0`, and `document.cookie === ""` at all times.
   - Zero runtime external CDN requests (Cloudflare beacon only). Self-host all fonts, scripts, styles, audio, and images.
   - Use `history.replaceState` (never `pushState`) for interactive book/tactic drawers so a visitor’s browser history is never flooded with sensitive titles, while still allowing `Esc` and an explicit `Close` control to dismiss overlays.
2. **Performance, CLS & Zero Console Noise:**
   - `0` console errors and `0` console warnings (eliminate `SplitText called before fonts loaded` and `GSAP target not found`).
   - Total initial network transfer on load (including `#top` and cold load) must be **< 850 KB**. Do **NOT** preload or autoplay `intro-film.mp4` (2.0 MB); remove it from initial load completely.
   - Explicit `width`/`height`/`aspect-ratio` on all media (`CLS === 0.000`), `fetchpriority="high"` on above-the-fold hero imagery, `content-visibility: auto` on below-fold sections, and `<script type="speculationrules">` for instant click transitions.
   - Steady 60fps scrolling (`0` frames > 33ms).
3. **Trauma-Informed Safety & Ethical Copy:**
   - **Delete** the morphing urgency copy (*"Read before it's too late"*) and **delete** *"Notice what changed"* from the hero.
   - **Ban** rose-lotus motifs everywhere. **Ban** weapon/lightsaber imagery. Use the faceless hat-man illustration **at most once** on the entire page (never as hero tiles or product stand-ins).
   - Maintain a persistent **`Leave now`** quick-exit button (`https://google.com`) + `Esc` hotkey, padded with `env(safe-area-inset-bottom)` so it **never** overlaps hero art, mobile Safari toolbars, interactive cards, or footer crisis lines.
   - Honor `Calm` mode, `prefers-reduced-motion: reduce`, `@media (forced-colors: active)`, and provide a clean ink-friendly `@media print` stylesheet.
4. **Complete Information Architecture (Every Project Reachable):**
   - **Single Clean Header (Desktop & Labelled Mobile `Menu` Drawer):** Unified naming (`Books`, `Tools`, `Workshop`, `Music`, `About`, `Get help`), `Calm` toggle, and `Meditate` trigger. Delete stacked marquee tickers and split `Portals` / `Art` / `NFC guide` naming. Fix scroll-spy so it tracks every section accurately.
   - **Hero:** Single clear value proposition for Shae Stovell’s free books, tools, and handmade pieces + single primary CTA (`Start here`) + quiet meditation audio trigger + real book covers & real strontium-glow pendant photography (with interactive charge-to-glow preview).
   - **Library (`#books`):** Integrated situational triage chips (*"What's happening?"*), instant search (`>= 44px` input, `16px` font) matching titles, descriptions, shelves, AND tactic keywords (e.g., `"gas"` matches gaslighting), shelf-filter recovery button, and an accessible `role="dialog"` book reader drawer with `"Read Chapter One"` visible above the mobile fold.
   - **Tools (`#tools`):** Equal-height twin showcase for **The Pattern Decoder** (335 tactics) and **The Root** (18-step practice) + interactive *"Look up a pattern"* pills with instant inline tactic preview.
   - **Studio (`#workshop` & `#music`):** Unified **The Workshop** (real daylight/glow pendant photos, status/pricing clarity, **How to Program NFC Tags** 139 recipes, **The Press**, **The Casting**) paired with **The Listening Room** (`#music`)—both reachable from nav and footer.
   - **Sources (`#sources`), Verbatim Story (`#about`), Support (`#support`), Safety Footer & SEO:** Open bibliography link, full verbatim story + signature, optional tip jar + note form, `16px` Crisis Support block (`911`, `988`, `1-800-799-7233`, `Text START to 88788`) unobstructed by floating controls, clean heading outline (`>= 15px` minimum text everywhere), and complete JSON-LD (`WebSite`, `Person`, `ItemList`, `Product`/`Brand`, `FAQPage`).

---

## PHASE 2: SKILL-DRIVEN DESIGN EXECUTION & JURY CRITIQUE LOOP
1. **Invoke Your Design Skill Workflow:**
   - Run the full creative direction pipeline from your active design skill (`frontend-design` / `awwwards` / `taste-skill`) to establish a cohesive, non-generic aesthetic direction, font pairing (zero generic `Inter`/`Roboto`/`system-ui` defaults), spatial rhythm, lighting/texture depth, and GPU-composited motion choreography.
   - Do **NOT** truncate code or leave unused legacy CSS/JS behind.
2. **Execute `/jury` / `/impeccable critique` + Playwright Verification at `1440x900` and `390x844`:**
   - Run automated assertions verifying: `0` console errors/warnings, `< 850 KB` transfer, `0` storage/cookies, `100%` of mobile touch targets `>= 44x44px`, `100%` of text `>= 15px`, `"gas"` search working without hiding `#tools`, accessible book drawer, and zero overlap between `Leave now` and the `88788` crisis block.
   - Capture full-page and fold screenshots at `1440x900` and `390x844`. Run your critique skill (`/jury` or `/impeccable critique`) against the rendered screenshots—rejecting any generic layout patterns, visual dead zones, or weak typography—and iterate through at least two full polish passes until every single category is an undeniable **10/10**.


---
## Owner correction, 2026-12-16 (verbatim, added mid-session; supersedes the pendant-in-hero parts above)

"To be clear the portal pendants are supposed to be on the seperate portal page - the main hub should navigate the books.  Keep the book opening off shelf physics with the description that was built to enter the book - but everything else I expect to be fully reimagined"


---
## Owner orders, 2026-12-16 (verbatim, added mid-session)

"Outline when you will activate every skill and use it not just read its file in this process"

"You will use each skill to its highest capability.  You will never again cut corners in any way"

(Session note: the design-director skill's New track says three directions are shown as phone hero comps and the owner picks by picture; the awwwards skill says three scored concepts. Both are being done before any page code.)

## Owner order repeated, 2026-12-16 (after the three comps were sent)
"You will use each skill to its highest capability.  You will never again cut corners in any way"
Session note: three phone comps (design/hub-v23/comps/sheet.png) sent; the owner's pick question was not answered yet. Skills actually invoked via the Skill tool this turn: visual-art-director, behavioral-ux-architect, impeccable (critique run as two isolated sub-agents, A then B).

## Owner order, 2026-12-16 (verbatim)
"Don't build anything until you have decided in a full .01% website design scheme with all details listed and audited against generic slop or anything where the scheme wouldn't be an award winner"
Status at saving: build stopped; hub/ outputs restored to HEAD; the drafted home.css/home.js/build_home.py are unbuilt drafts and do not count as the scheme.

## Owner order, 2026-12-16 (verbatim)
"I expect every advanced design technique animation, ui , high end design fonts and backrounds, effects, to be listed so that you can clearly see and prove and audit against what the top websites in the world and award winners would compare against"
Status at saving: decisions for all 56 catalogue categories written to design/hub-v23/technique-decisions.py; coverage script and matrix next. No building.

## Owner order, 2026-12-16 (verbatim)
"We are not hiding the home page for safety - we are wowing people who come to my site for the first time with the design layout and high end design"
Meaning I took: the first screen is built to WOW a first-time visitor with layout and high-end design. Safety stays as the owner's own listed invariants (Leave now, Calm, reduced-motion, crisis block) but must not make the page timid, hide things, or cut spectacle.

## Owner order, 2026-12-16 (verbatim)
"Ensure every design idea is made by a skill and not you, and every audit is done by a jury and not you"
Confession at saving: I wrote the three comps (A lit shelf, B daylight gallery, C index) myself and read them myself, which breaks this order. They are withdrawn and were not sent. Design ideas come only from skill procedures (awwwards, impeccable, design-director, visual-art-director); audits come only from the jury skill.

## Owner order, 2026-12-16 (verbatim)
"Every step from now on should be compared to the prompt I gave you"
How I apply it: design/hub-v23/PROMPT-COMPARE.md maps every line of the MASTER DIRECTIVE above to its current status. I re-check it after each step and say what a step changed in it.

## Owner order, 2026-12-16 (verbatim)
"And why the fuck are you naming random manipulations for the design next to. A book get rid of it what the fuck"
Meaning I took: no manipulation or pattern names (Gaslighting, The silent treatment, Coercive control, etc.) anywhere beside, over, or paired with a book in the hero, shelf or book panel. I invented that pairing idea; it was never in the prompt. It is removed everywhere. Pattern names appear only where the prompt asks for them: Tools "Look up a pattern" pills and the search.

## Owner order, 2026-12-16 (verbatim, section 4 + the two pasted master directives; the second paste is the adaptable version and supersedes the first where they differ)

"## 4. FINAL GALLERY ATELIER POLISH DETAILS (Mandatory)
1. **Physical Book Anatomy in Hero:** Render each of the 3 hero covers with realistic bound-book depth—a vertical spine-crease highlight/shadow gradient, layered cream page-edge thickness along the right side, and soft gallery contact shadows (never flat tilted rectangles).
2. **Progressive Strontium Charge Ring:** In the hero and Workshop, make the pendant's "Hold or Tap to Charge" interaction animate a circular SVG charge ring around the piece while dimming its local pedestal shadow so `portal-*-night-720.webp` blooms naturally in strontium teal (`#2DD4BF`), with a single-click/keyboard toggle fallback.
3. **Editorial Section Dividers:** Separate major sections with centered Roman numeral index markers (`I`–`VI`) flanked by double-hairline antique-gold gallery rules.
4. **Monumental Pull-Quote in Story:** Feature *"You were aimed at. And the part they aimed at was what's good in you."* as an oversized italic display serif pull-quote framed by hairline rules inside Shae's verbatim story.
5. **Direct Regression Check:** Before concluding, compare your `./audit-home/` screenshots directly against the previous thumbnail-grid failures and verify: zero grid hero, zero edge-clipped text, and zero flat unlit slabs."

### Pasted master directive (second paste, adaptable version)
MASTER DIRECTIVE: High-End Bespoke "Gallery Atelier" Redesign of noblefathercreations.com. Rebuild the homepage (build_home.py, CSS, home.js) into an Awwwards Site of the Day / Criterion Collection / Aesop-caliber literary & craft flagship. May adapt: exact pixel proportions, spacing rhythms, responsive breakpoints, hover micro-interactions, visual composition to fit the real images and typography. NEVER disregard anything marked [HARD INVARIANT]; never skip, simplify, truncate (/* ... */) or replace one with a generic fallback.
0. RECON & PIPELINE LOCK [HARD INVARIANTS]: (1) inspect build_home.py, existing CSS/JS, sites.json, local .woff2, audio, signature assets, /media/v18/ first so 100% of links and media resolve (200 OK). (2) edit build_home.py directly (never hand-edit generated index.html), fingerprint/version CSS and JS references for cache-busting, purge 100% of unused legacy CSS/JS. (3) preserve 100.0% of Shae Stovell's first-person founder story verbatim. (4) base CSS keeps all prose, headings, cards at opacity:1 and visibility:visible so the page reads with JS slow or disabled.
1. DESIGN DIRECTION ("THE GALLERY ATELIER"): warm museum-grade Editorial Vellum & Burnished Espresso aesthetic, distinct from The Loop's dark digital-instrument look. [HARD INVARIANTS] NO thumbnail-wall hero (never a multi-column grid of covers in the hero). NO flat unlit backgrounds: layer warm archival cotton vellum #F7F3EB, subtle upper-left gallery skylight gradient, zero-KB inline SVG feTurbulence paper grain (opacity .03), hairline antique-gold borders. NO edge-clipped text: every headline and container inside max-width 1320px with fluid clamp() sizing (overflow-x hidden across 1440, 390, 320 and 200% zoom). NO generic system fonts: preload local Bodoni/Didone editorial display serif, refined humanist body sans, tabular monospace (font-display swap); ban Inter, Roboto, Arial, Helvetica, raw system-ui. NO hat-man wallpaper (at most once in maker/sources), rose-lotus motifs, weapon imagery, urgency copy ("Read before it's too late"), or auto-playing video (<850 KB load transfer).
[CREATIVE CRAFT, adapt to repo assets] (1) Daylight Vellum default: vellum #F7F3EB, deep roasted espresso ink #1C1613 (>=12:1), burnished antique gold #A67C2E / #D4AF37 hairlines, bioluminescent strontium teal #0F766E / #2DD4BF accents; accessible header toggle Daylight/Candlelight into deep espresso #14100D with warm ivory prose #F5EFE6, zero localStorage/cookies. (2) Editorial typography: hero h1 clamp(2.85rem,5vw,4.6rem) text-wrap balance; section h2 clamp(2rem,3.2vw,2.85rem); body 18px, 64ch; UI/meta >=15px. Separate major sections with centered Roman numeral index markers (I-VI) flanked by double-hairline antique-gold rules; editorial drop-cap and monumental italic pull-quote ("You were aimed at. And the part they aimed at was what's good in you.") inside Shae's story; animate Shae's signature with an SVG stroke-draw reveal.
2. SIGNATURE ARCHITECTURE. A. Sticky Gallery Header 76px + precision scroll-spy [HARD]: desktop 1440: "Noble Father Creations" serif wordmark | Books, Tools, Workshop, Music, About, Get help | Candlelight toggle + Calm pill + Meditate trigger; zero ticker marquees. Mobile 390: wordmark + labelled Menu button (>=44x44) opening a focus-trapped drawer (role=dialog, aria-modal, Esc closes) with all 6 destinations, Candlelight, Calm, 10-Minute Meditation audio player, and Get help now. Scroll-spy via IntersectionObserver locked to exact section bounds.
B. Hero, Editorial Monograph + Tactile Gallery Pedestal. Left (6 cols): eyebrow "SHAE STOVELL · NOBLE FATHER CREATIONS", balanced h1 "Free books and tools to take your mind back.", one-sentence descriptor, ONE burnished gold primary CTA "Start here", ONE quiet underlined link "Listen to Shae's 10-minute guided meditation" opening an accessible HTML5 audio sheet. Right (6 cols): interactive museum-lit gallery pedestal (adapt angles/spacing) with three layered 3D bound book editions (The Long After, The Fractal, The Sovereign Divine Feminine; curved spine-crease shading, layered cream page-edge thickness, contact shadows) beside a real strontium resin pendant (portal-0-day-720.webp / portal-0-night-720.webp) with a progressive "Hold or Tap to Charge" circular SVG luminescence ring (aria-pressed) that dims its pedestal and ignites the teal glow #2DD4BF.
C. Situational Triage & Library (#books) [HARD]: "What's happening?" chips inside the Library header (>=44px, horizontal scroll-fade on mobile) highlighting a recommended starting book; live instant search (44px, 16px) over titles, subtitles, descriptions, shelves AND tactic keywords ("gas" matches gaslighting) with aria-live=polite and a "Search all 14 books" recovery button; accessible book drawer (role=dialog, aria-modal) with focus trap, history.replaceState hash routing (never pushState), centered cover above title on mobile, and "Read Chapter One" visible above the synopsis.
D. Tools (#tools), Workshop (#workshop), Listening Room (#music): equal-height twin gallery cards (+-2.5deg pointer-reactive 3D tilt on hover:hover) for The Pattern Decoder (inline "What it sounds like vs. What is actually happening" toggle) and The Root, plus "Look up a pattern" pills (>=44px) expanding an instant inline tactic card on the homepage. Workshop: unified section ("Worn in the light. Alive in the dark." once as subtitle) with real daylight-to-glow pendant photography and interactive charge toggle, transparent status/pricing path, "See the pendants" CTA, structured atelier cards for How to Program NFC Tags (139 recipes), The Press, The Casting. Listening Room (#music): interactive audio showcase card for Shae's original music, linked in header nav and footer.
E. Sources, story, crisis, SEO [HARD]: open bibliography link, Shae's 100% verbatim story, optional tip jar + feedback form (>=44px), 16px high-visibility crisis band (911, 988, 1-800-799-7233, Text START to 88788, all >=44px links), footer padding-bottom calc(92px + env(safe-area-inset-bottom)) so Leave now (window.location.replace('https://google.com') + Esc) never covers a word; outbound links rel="noopener noreferrer"; speculationrules; @media print; forced-colors; Calm / prefers-reduced-motion instant freeze; 0 storage/cookies; <850 KB initial transfer; CLS 0.000; JSON-LD WebSite, Person, ItemList, Product, FAQPage.
3. PLAYWRIGHT & VISUAL REGRESSION GATE [HARD]: rebuild via build_home.py with 60fps GPU-only animations (transform, opacity, clip-path); run Playwright at 1440x900, 390x844, 320x568 and 200% zoom asserting 0 console errors/warnings, <850 KB, CLS 0.000, 0 storage/cookies, 0 horizontal overflow, 100% mobile tap targets >=44x44, >=15px min font, "gas" search works without hiding #tools, Daylight/Candlelight toggle works, zero overlap on 88788; save desktop and mobile screenshots in both Daylight Vellum and Candlelight Espresso to ./audit-home/ and inspect them directly: zero thumbnail-wall hero, zero edge-clipped text, genuine Site of the Day gallery luxury before concluding.
(The first paste carried the same content with "NEVER" framing and the same section 4 details; nothing in it contradicts the above.)

## Owner order, 2026-12-16 (later, verbatim; supersedes the pendant-in-hero parts of the Gallery Atelier order)
"Ensure better designed book descriptions in both writing, font, and Backround design. Ensure the backrounds are unique and dynamic not single color. Add in what you believe to be the things that will make it a 10 then have impeccable audit . Find the most unique beautiful outside the box additions"
Pasted with it: a "SURGICAL 10/10 ELEVATION DIRECTIVE": (1) remove the pendant and flat pedestal box from the hero; show the three covers (The Fractal, The Long After, The Sovereign Divine Feminine) in an uncrowded asymmetric architectural arrangement with curved spine-crease shading, cream page-edge thickness, layered soft shadows, pointer-reactive lift under (hover:hover). (2) Library shelves fill the full 1320px container in a 3 or 4 column editorial grid (minmax(260px,1fr)) so no empty right half. (3) No hold-to-charge pendant widgets on the homepage; Workshop gets a gallery-framed visual link card to the Portals site plus atelier cards for How to Program NFC Tags (139 recipes), The Press, The Casting, and The Listening Room (#music). (4) Typography: preloaded local woff2 display serif + humanist sans + tabular mono, display tracking -0.025em, refined italic contrast, small-caps eyebrows (Stripe Press / Criterion feel); multi-layer backgrounds in Daylight Vellum and Candlelight Espresso with no flat fills (skylight/chiaroscuro radial blooms, feTurbulence paper grain 0.03, masked hairline coordinate rules, 1px top-lit gradient borders and inset 0 1px 0 highlights on cards); hover/focus choreography cubic-bezier(0.16,1,0.3,1) underline sweeps, radial border illumination, tactile 3D book lift. (5) Rebuild via build_home.py, <850 KB, CLS 0, zero storage, 0 console errors; screenshots 1440x900 and 390x844 in both modes; run /impeccable critique; fix every flaw. Keep all earlier invariants (Leave now + Esc, 44px targets, 15px text, story verbatim).
