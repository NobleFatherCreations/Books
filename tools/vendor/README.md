# tools/vendor: animation and 3D libraries (served from our own files only)

Allowed by the owner on 18 Dec 2026. Never load any of these from a CDN. A page gets them pasted inline by its build
script (see `scripts/seo/build_home.py` for the GSAP pattern), or as a file inside the site's own folder.

| Folder | Version | Licence | Files | Size (min / gzip) | Downloaded |
|---|---|---|---|---|---|
| `gsap-3.13.0/` | 3.13.0 | GSAP standard licence (free, incl. plugins) | `gsap.min.js`, `ScrollTrigger.min.js`, Draggable, Inertia, Flip, Observer, SplitText, CustomEase, DrawSVG, MorphSVG, Physics2D | 72 KB core | 18 Dec 2026 |
| `lenis-1.3.32/` | 1.3.32 | MIT (`LICENSE`) | `lenis.min.js` (UMD, `window.Lenis`), `lenis.mjs` (ESM), `lenis.css` | 25 KB | 19 Dec 2026, npm registry |
| `three-0.187.0/` | r187 | MIT (`LICENSE`) | `three.module.min.js` (ESM, the full library, minified here with esbuild from the npm build; three ships no minified file) | 749 KB / 190 KB | 19 Dec 2026, npm registry |

Rules that go with them (standard 2 and the GPU floor in `.claude/rules/book-design-and-versioning.md`):
- **Lenis only on showcase surfaces, never on reading text.** Reading text scrolls natively.
- **Three.js costs 190 KB gzipped.** Use it only when the hero truly needs a 3D scene. A single full-screen shader
  needs no library: raw WebGL in about 60 lines is lighter. Load it after the text is painted (`type="module"`,
  never in the head before the words), one canvas, `renderer.setPixelRatio(Math.min(devicePixelRatio, 2))`,
  pause with IntersectionObserver when off-screen, and a still image or CSS fallback when WebGL is missing or
  `prefers-reduced-motion` is set.
- Checked offline in Chromium by `node tools/vendor/smoke.mjs` (no network: every library must start from disk).

**How to inline Three.js in a single self-contained page** (an ES module cannot be pasted into a plain `<script>`):

```html
<script type="text/plain" id="three-src">/* contents of three.module.min.js, with "</script" escaped */</script>
<script type="module">
const THREE = await import(URL.createObjectURL(new Blob([document.getElementById('three-src').textContent], {type: 'text/javascript'})));
</script>
```
This is the pattern `smoke.mjs` tests. GSAP and Lenis are plain scripts and can be pasted into `<script>` directly.
