---
paths:
  - "hub/**"
  - "scripts/seo/build_hub.py"
  - "scripts/seo/build_home.py"
  - "scripts/seo/build_site.py"
  - "scripts/verify-hub.mjs"
---
<!-- Moved verbatim from CLAUDE.md on 2026-12-08 to save tokens: loads only when a matching file is read or edited. Binding for the homepage. -->

## HOMEPAGE (hub) — OPEN BRIEF (owner decision 2026-11-20; overrides everything below for the homepage only)

The owner removed every homepage restriction that lacks a hard reason. For
`hub/` (noblefathercreations.com itself) **only these 10 rules remain**. All
other rules in this file (design standard, fonts/accent/grid limits, dark
theme, MOVEMENT labels, THE HOUSE tab, the 0.2–0.3s easing, the reference
sites, "native IntersectionObserver, no library", section and nav order,
book order, the Start-here count, the intro video, patch notes/version badge)
**do not apply to the homepage**. Animation libraries such as GSAP are
allowed, pasted inline into the page. `scripts/verify-hub.mjs` encodes the old
v17 layout, so rewrite it to the new design rather than designing to it.

1. Existing URLs and anchors that are linked or indexed keep working, and
   `hub/catalogue-redesign._redirects` ships with the homepage. It routes
   every book onto the domain.
2. No third-party requests: nothing fetched from another company's server.
   The Cloudflare beacon is the one exception. Same-site endpoints (our own
   Netlify functions) are fine.
3. Nothing personal stored in the visitor's browser, and no cookies or
   per-person tracking. This is reader safety on shared phones. Anonymous
   aggregate counts are fine.
4. Accessibility floor: WCAG AA contrast, 44px tap targets, keyboard
   reachable, and a designed `prefers-reduced-motion` version (self-running
   motion stops; scroll-linked motion may stay).
5. Audio plays only on tap. This is browser policy.
6. No living people named in Fracture titles or summaries. Defamation risk.
7. Book titles exactly match the books. The copy around them is free.
8. Absolute asset paths, because of proxy routing.
9. Built through `scripts/seo/build_hub.py` then `build_site.py`, or
   replace those scripts. Never hand-edit an output that a script rewrites.
10. A weight budget exists (number open; measured with `scripts/seo/perf.js`).
    It is deployed only on the owner's words "deploy the homepage".

The homepage carries **no on-page version or update notes**. `sites.json`
still records `hub` version and changelog for us, invisibly.
