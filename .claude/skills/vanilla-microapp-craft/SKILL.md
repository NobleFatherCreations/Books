---
name: vanilla-microapp-craft
description: Build small interactive tools in plain HTML, CSS and JavaScript with no dependencies. WHEN TO AUTO-INVOKE whenever the owner says add a quiz, card, slider, map, explorer, filter or interactive piece. Use it silently and never ask which library.
---

# vanilla-microapp-craft

Dormant until triggered.

## Rules
1. Self-contained inside `hub/`: `index.html`, `home-master.css`, `home-master.js`, `home-data.json`. No CDN, no framework, no build step.
2. `home-data.json` is minified, under 45 KB, loaded with `fetch` after first paint (deferred). The page must still read and link correctly if it fails to load.
3. Absolute asset paths (`/home-master.js`) because of proxy routing.
4. Native elements first (`details`, `dialog`, `button`, `a`). Progressive enhancement: the core links work without JavaScript.
5. Respect Calm Mode and reduced motion in every interaction. Audio only on tap.


## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script or approach to use. Detect intent from plain words, run the chain (`a11y-trauma-guardian`, `asset-forge`), verify with `npm run doctor`, reply in plain words. Ask only what only the owner can answer. Use the words books, entries and projects, never chapters. No Rose Lotus mark anywhere.
