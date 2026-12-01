"""Round 3 (owner request): the brand figure for the Lens and the colophon mark.

From assets/brand/ (the owner's figure, regenerated layers, see CREDITS.md there) writes into assets/comp/:
  fig-bare-night.webp   the faceless figure, candlelit, cropped to the lens plate (800x1120 of the 1200 source)
  fig-bare-paper.webp   the same figure printed as a two-ink gravure on paper (Paper theme)
  fig-mask-night.webp   the cracked porcelain mask alone, cropped to its bounds (alpha kept)
  fig-mask-paper.webp   the same mask printed in ink on paper (alpha kept)
  brand-mark.webp       the owner's logo, small, for the colophon
The mask's resting place was fitted against figure-night-masked.webp (best fit: no rotation, centre 379,656).
Run: python3 design/scale-v8/brand-cut.py   (after gravure.py exists beside it)
"""
from pathlib import Path
from PIL import Image, ImageEnhance
import numpy as np

H = Path(__file__).resolve().parent
B, O = H / "assets/brand", H / "assets/comp"
CROP = (120, 30, 920, 1150)
MASKBOX = (226, 8, 636, 507)

# gravure() only, without running gravure.py's own outputs again
src = (H / "gravure.py").read_text().split("\ndef cut(")[0]
ns = {"__file__": str(H / "gravure.py")}
exec(compile(src, "gravure.py", "exec"), ns)
gravure = ns["gravure"]

bare = Image.open(B / "figure-night-bare.webp").convert("RGB").crop(CROP)
bare.save(O / "fig-bare-night.webp", quality=80, method=6)
# the painting is low-key: open it up before it is printed, so the black fedora still prints black
b2 = ImageEnhance.Contrast(ImageEnhance.Brightness(bare.resize((640, 896), Image.LANCZOS)).enhance(1.9)).enhance(1.6)
g = gravure(np.asarray(b2), period=3.4, lift=0)
Image.fromarray(g).save(O / "fig-bare-paper.webp", quality=62, method=6)

m = Image.open(B / "mask-porcelain.webp").convert("RGBA").crop(MASKBOX)
m = m.resize((328, 399), Image.LANCZOS)
m.save(O / "fig-mask-night.webp", quality=82, method=6)
arr = np.asarray(m)
gm = gravure(arr[..., :3], period=3.2, lift=.1)
Image.fromarray(np.dstack([gm, arr[..., 3]]), "RGBA").save(O / "fig-mask-paper.webp", quality=80, method=6)

logo = Image.open(B / "brand-figure-source.jpg").convert("RGB")
logo.resize((192, 177), Image.LANCZOS).save(O / "brand-mark.webp", quality=80, method=6)
for n in ("fig-bare-night", "fig-bare-paper", "fig-mask-night", "fig-mask-paper", "brand-mark"):
    print(n, (O / f"{n}.webp").stat().st_size)
# placement of the mask inside the plate, in percent
cx, cy, w, h = 379 - CROP[0], 656 - CROP[1], MASKBOX[2] - MASKBOX[0], MASKBOX[3] - MASKBOX[1]
W, Hh = CROP[2] - CROP[0], CROP[3] - CROP[1]
print("mask left %.2f%% top %.2f%% width %.2f%% height %.2f%%" % ((cx - w / 2) / W * 100, (cy - h / 2) / Hh * 100, w / W * 100, h / Hh * 100))
