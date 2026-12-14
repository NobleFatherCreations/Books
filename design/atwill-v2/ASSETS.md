# At Will v2: asset register (merge into the shared register later)

| File (under `design/atwill-v2/assets/`) | Source | Licence / rights line (checked 14 Dec 2026) | URL |
|---|---|---|---|
| `pd/bundy-US393205-sheet-1.png` | W. L. Bundy, Time Recorder, US Patent 393,205, 20 Nov 1888, drawing sheet 1 (200 dpi from the patent PDF) | US patent, public domain | https://patents.google.com/patent/US393205 · PDF https://patentimages.storage.googleapis.com/72/0e/4e/ecb0c489e6da07/US393205.pdf |
| `pd/bundy-US671125-sheet-01.png` | W. Le G. Bundy, Time-Recorder, US Patent 671,125, 2 Apr 1901, drawing sheet 1 | US patent, public domain | https://patents.google.com/patent/US671125A · PDF https://patentimages.storage.googleapis.com/d0/7c/00/1f817ba76f4c8f/US671125.pdf |
| `pd/loc-nclc-02928-hine-1914-whistle-blows-noon.jpg` | Lewis Hine, "Whistle blows noon Opelika Cotton Mill…", Oct 1914, NCLC collection | LOC: "No known restrictions on publication." Shows children at work: stance flag | https://www.loc.gov/pictures/collection/nclc/item/2018677734/ |
| `pd/loc-nclc-03702-hine-1910-messengers-close-of-day.jpg` | Lewis Hine, "Messengers at the main office, Postal Telegraph Co., 283 B'way, turning in their uniforms at close of the day", July 1910 | LOC: "No known restrictions on publication." Shows children at work: stance flag | https://www.loc.gov/pictures/collection/nclc/item/2018675697/ |
| `pd/taylor-1911-titlepage-007.png` | F. W. Taylor, The Principles of Scientific Management (Harper, 1913 printing of the 1911 book), title page, 200 dpi | US publication 1911, public domain. Scan by Harold B. Lee Library (BYU) via Internet Archive; no copyright flag on the item | https://archive.org/details/principlesofscie1911tayl |
| `pd/met-399838-hogarth-industry-idleness-1.jpg` | William Hogarth, The Fellow 'Prentices at their Looms (Industry and Idleness, plate 1), 1747; reduced to 2560px | The Met Open Access, CC0 (`isPublicDomain: true` in the Met collection API) | https://www.metmuseum.org/art/collection/search/399838 · image https://images.metmuseum.org/CRDImages/dp/original/DP825269.jpg |

Not downloaded: Public Domain Review's Hine composites (https://publicdomainreview.org/collection/lewis-hine-s-composite-photographs-of-child-labourers-1913). Same LOC collection and rights line, same stance flag.

Generated art (owner to make from the prompts in `DESIGN-STATE.md`): `hero-stack`, `carbon-sheet`, `interlude-stamp`, `interlude-folder`, `texture-flimsy`, each `-{light,dark}-{9x16,16x9}.png`. Log the tool (Ideogram or Gemini), the date and the prompt token `AW-CARBON` here when they arrive.

## Generated art (Artlist, Nano Banana Pro, 14 Dec 2026, style token AW-CARBON)
Owner's Artlist account, folder "At Will"; 9 generations, 1,440 credits. Masters in `assets/gen/` (WebP q90):
hero-stack light/dark 9:16 and 16:9; interlude-stamp light/dark 9:16; interlude-folder light/dark 9:16. The light
9:16 hero is an Artlist edit of the first result that removed garbled embossed lettering. The light 16:9 was cooled
toward #ECEEE8 locally. No people, no logos, no text. Crops in `art/` are made by `make-art.py`.
`art/grain-l.png`, `art/grain-d.png`: 192px noise tiles generated locally with PIL (seed 7), about 5 KB each.
