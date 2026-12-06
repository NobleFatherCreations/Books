# The Weighing, v8: the approved final comp applied to the whole book (`SKIN=v8`)

Source for the `SKIN=v8` build of `scripts/seo/build_scale_v2.py`. The design is the final comp (`design/scale-v8/comp-final.src.html`, jury round 5: 9/9/9/9/9). The book's text is frozen and untouched; `scripts/book/shell.py` is untouched. v8 is a layer over the v7 core (`design/scale-v7/`): same markup, behaviour, settings, rail, sheets, dial data, slips and epigraphs, with the comp's look and parts on top.

## Build and check
```
SKIN=v8 python3 scripts/seo/build_scale_v2.py                 # writes library/scale (uncommitted until release)
(setsid nohup python3 scripts/seo/serve.py >/tmp/serve.log 2>&1 &)
NODE_PATH=<dir with node_modules/axe-core>:$(npm root -g) node design/scale-v8/book/check-v8.mjs     # all guards; --only=a,b for a subset
python3 design/scale-v8/book/build-cover.py                   # re-extract the cover from the comp after editing the comp
```

## Files
| File | What |
|---|---|
| `v8.css` | The theme layer: tokens (Paper and Night grounds), Ultra and Crimson Pro, the ledger margin rule, the labelled-card system, illuminated initial, Lens figure, movement plates, forced-colour, print and discreet rules. Appended after `core.css`. |
| `cover.css`, `cover.js`, `cover.html.src` | The tissue-guard cover, extracted from the comp by `build-cover.py` (classes renamed so they cannot collide with the core: `.cover`→`.cv8`, `.plate`→`.cplate`, `.title`→`.ctitle`, `.seg*`→`.tseg*`). |
| `plates/` | Small renditions: six movement plates (light and gilt), the figure and the mask for the Lens slips. |
| `check-v8.mjs` | The guards (adapted from `design/scale-v7/check-core.mjs`). |

## Page type → comp part
| Page | Parts |
|---|---|
| Home (`index`) | Tissue-guard cover (clean 4K painting, six cut layers, glassine tissue, lift tab), dial, doors, tools, search, contents with movement plates |
| Chapter | Pressed-type title, illuminated initial on the short answer, labelled cards for every block, epigraphs, Lens slips with the brand figure |
| `the-gradient` | The core's scale scene, restyled (the comp's pinned engraved scale is not ported; see Not done) |
| Contents | Six movement openers with giant numerals and a plate each |
| Kit pages, search, all, A to Z, sources, how-to-use | Same type, ground and cards |
| Quiet and crisis pages | Same type and ground at a larger size; no animation, no texture, no pressed filter, no Lens theatrics; Find help first |
| Discreet (`?discreet`) | No imagery, texture, plates or figure; plain grey |

## Rules relaxed from v7 (and why)
1. Cover guards: the compact-plate and "whole safety notice on the first screen" rules are replaced. The approved cover is a full-height plate by design. Find help and Leave are in the rail on the first screen and the safety notice follows the plate.
2. Palette constants in the theme guards changed to the v8 Paper (#E9DEC6) and Night (#1B1714) grounds.
3. Metal-sheen guards read the dial bezel (the cover plate no longer carries the sheen).
4. Interlude numeral font: Crimson Pro (was Literata).
5. Hairline "specimen plate" check reads the card border (the card has a 2 px border, not an outline).
6. `feTurbulence` is used for the ink-bite and cover filters; still banned on quiet and crisis pages and in discreet mode (no filter applies there).

## Not done / open
- The comp's pinned, engraved scale scene is not ported; `the-gradient` keeps the core's scale scene in the new look.
- The mirror-type opener animation (letters pressed in) is not ported; titles use the static ink-bite filter.
- Jury polish items: tab off the tissue underside and a curling corner (b), a textured Night dial fade (c), a tighter mask swing (d, done for the Lens). Cover tab 8 px in (done).
- Safari and a real phone are untested (Chromium only).
- v8 guard relaxed (documented): the gradient scene's CLS only has to stay under 0.1 (entries grow when active, ~0.05).
