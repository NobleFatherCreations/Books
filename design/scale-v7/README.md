# The Weighing, v7 core: THE GAUGE PLATE (parts 1 and 2)

Source for the `SKIN=core` build of `scripts/seo/build_scale_v2.py`. Nothing here is deployed. The text of the book (`content/scale-v2/*.md`) is frozen and untouched;
`scripts/book/shell.py` is untouched (the other books keep using it).

| File | What it is |
|---|---|
| `core.css` | All styling: tokens (Paper, Night, more contrast, discreet), rail, sheets, opener, cover, blocks, Tag, dial, material, quiet register, forced colours, print. Minified by the builder and shipped as `/scale/f/core.css`. |
| `core.js` | All behaviour: Leave, the four sheets (built here from data), settings carried in the address, theme reveal, Tag copy, gate, dial. No storage of any kind. Shipped as `/scale/f/core.js`. |
| `head.js` | Runs before first paint (about 0.6 KB, inline): reads `?theme= ?size= ?space= ?contrast= ?steps ?discreet`. |
| `check-core.mjs` | The guards (Playwright + axe-core). Exit 1 on any failure. |
| `text-check.py` | Frozen-text guard (called by `check-core.mjs`): nothing lost, only declared interface strings added. `--make-baseline` rewrites `text-baseline-skin-b.json`. |
| `shoot-core.mjs` | Phone screenshots in both themes into `shots/`. |
| `text-baseline-skin-b.json` | Text blocks of the live default (SKIN=b) build, the strict baseline for the text guard. |
| `check-core.out` | Output of the last full run of `check-core.mjs`. |

## Build and check

```
cd /home/user/Books
SKIN=core python3 scripts/seo/build_scale_v2.py                 # writes library/scale (restore the v4 copy with: git checkout -q library/scale && git clean -fdq library/scale)
(setsid nohup python3 scripts/seo/serve.py >/tmp/serve.log 2>&1 &)   # serves /scale on :8765
NODE_PATH=<dir containing node_modules/axe-core> node design/scale-v7/check-core.mjs        # all guards (about 6 minutes); --only=dial,tray,axe for a subset
node design/scale-v7/shoot-core.mjs                              # screenshots
```
axe-core is not in the repo: `npm i --no-save axe-core` in any scratch folder and pass that folder's `node_modules` in `NODE_PATH`.

## Where things live

* **Interface strings:** one `STRINGS` dict in `scripts/seo/build_scale_v2.py` (the builder hands the sheet strings to `core.js` as data). The dial position names are `POS` there.
* **Markup:** `core_doc`, `core_chapter`, `core_index`, `core_simple`, `dial_core`, `rail_html`, `footer_core` in the builder. Other skins are untouched (`SKIN` unset still builds v5.1 exactly as before).
* **Page weight:** each page is HTML only plus two shared files (`core.css`, `core.js`) that the browser keeps for the next page, plus two shared fonts. The footer line and the colophon say so. The weight guard measures the HTML of every page against 70 KB (chapter), 90 KB (cover), 80 KB (kit).
* **Hooks left for later parts** (class names exist, nothing built): `.stub` (torn-stub tile), `.slip` (lens slips), `.epi` (thermal epigraph), `.interlude` (movement interludes), `.scene-pin` (gradient scene), `.receipt` is used by the colophon only.

## Rules the code keeps (each has a guard)

No storage, no cookies, no service worker, no third-party host (the Cloudflare beacon is the one sanctioned exception and is blocked by the test run), no sensor, no SVG lighting filter,
no feTurbulence, no sound, no gamification, nothing pre-ticked, no urgency. Leave is `location.replace('about:blank')`, no exit handler. Every effect has a designed still version under
`prefers-reduced-motion`; grain is off under forced colours, more contrast, discreet and in the quiet register.

## Part 2 (dealt moments, interludes, stub)

| File | What it is |
|---|---|
| `slips.json` | The five lens-slip pairs: exact existing strings the builder must find verbatim (build fails otherwise). Audit: `content/scale-v2/review/LENS-SLIP-AUDIT.md`. |
| `epigraphs.json` | The eight existing pull blocks that become thermal epigraphs (same verbatim rule). |
| `head-stub.js` | Inline, only on pages that carry a stub tile: names the tile's number and title for the cross-document view transition (forward and back). |
| `shoot-part2.mjs` | Part 2 screenshots (`shots/p2-*`). |

Restraint ledger: at most one of epigraph, receipts, lens slip, gradient scene per chapter; none on quiet pages, the crisis page, discreet or print (guard `ledger`).
