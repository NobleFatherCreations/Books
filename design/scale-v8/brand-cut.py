"""Round 3 (owner request): the brand figure for the Lens and the colophon mark.

From assets/brand/ (the owner's figure, regenerated layers, see CREDITS.md there) writes into assets/comp/:
  fig-bare-night.webp   the faceless figure, candlelit, cropped to the lens plate (800x1120 of the 1200 source)
  fig-bare-paper.webp   the same figure printed as a warm duotone aquatint on paper (Paper theme; round 4: no line screen)
  fig-mask-night.webp   the cracked porcelain mask alone, cropped to its bounds (alpha kept)
  fig-mask-paper.webp   the same mask printed in the same duotone (alpha kept)
  fig-mask-in.webp      round 4: the inside of the porcelain shell, seen from behind (mirrored, concave, rim lit)
  brand-mark.webp       the owner's logo, small, for the colophon
The mask's resting place was fitted against figure-night-masked.webp (best fit: no rotation, centre 379,656).
Run: python3 design/scale-v8/brand-cut.py   (after gravure.py exists beside it)
"""
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter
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


def duotone(rgb, grain=5.0, seed=3):
    """Round 4: a warm two-ink aquatint (no line screen, so no moire at 390 or 1440): ink in the shadows,
    a burnt sienna second ink in the mid-tones, the paper left in the lights, and a fine stochastic grain."""
    a = rgb.astype(np.float32) / 255
    L = np.clip(a[..., 0] * .3 + a[..., 1] * .55 + a[..., 2] * .15, 0, 1)
    warmth = np.clip((a[..., 0] - a[..., 2]) * 1.6, 0, 1)
    r = np.random.default_rng(seed)
    L = np.clip(L + r.normal(0, grain / 255, L.shape), 0, 1)
    ink = np.clip((.62 - L) / .62, 0, 1) ** 1.15              # black ink from the shadows
    tone = np.clip(np.sin(np.clip(L, 0, 1) * np.pi) * .55 + warmth * .45, 0, .85) * (1 - ink * .6)
    out = PAPER * (1 - tone[..., None] * (1 - WARM2)) * (1 - ink[..., None] * (1 - BLACK))
    return (np.clip(out, 0, 1) * 255).astype(np.uint8)


PAPER = np.array([236, 223, 195], np.float32) / 255
WARM2 = np.array([178, 92, 52], np.float32) / 255
BLACK = np.array([24, 16, 11], np.float32) / 255
g = duotone(np.asarray(b2))
Image.fromarray(g).save(O / "fig-bare-paper.webp", quality=64, method=6)

m = Image.open(B / "mask-porcelain.webp").convert("RGBA").crop(MASKBOX)
m = m.resize((328, 399), Image.LANCZOS)
m.save(O / "fig-mask-night.webp", quality=82, method=6)
arr = np.asarray(m)
m2 = ImageEnhance.Brightness(Image.fromarray(arr[..., :3])).enhance(1.12)
gm = duotone(np.asarray(m2), grain=3.0)
Image.fromarray(np.dstack([gm, arr[..., 3]]), "RGBA").save(O / "fig-mask-paper.webp", quality=80, method=6)

# the inside of the shell: seen from behind, so mirrored; concave, so lit from the far rim and dark in the bowl;
# the glaze stops at the rim, so the inside is the matt biscuit of unglazed porcelain
al = arr[..., 3].astype(np.float32) / 255
hh, ww = al.shape
yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
cx, cy = ww * .5, hh * .46
bowl = np.clip(1 - (((xx - cx) / (ww * .5)) ** 2 + ((yy - cy) / (hh * .55)) ** 2), 0, 1)   # 1 at the centre
amask = Image.fromarray((al * 255).astype(np.uint8))
er = np.asarray(amask.filter(ImageFilter.MinFilter(9))).astype(np.float32) / 255
rim = np.clip(al - er, 0, 1)                                          # a thin band at the edge
lumsrc = np.asarray(Image.fromarray(arr[..., :3]).convert("L")).astype(np.float32) / 255
shade = .30 + .46 * (1 - bowl) ** 1.4 + .40 * rim                   # dark bowl, lit rim
holes = np.asarray(Image.fromarray(((lumsrc < .2) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
shade = shade * (1 - .8 * holes)                                     # the eye holes go through
shade = np.clip(shade + (xx / ww - .5) * .18, 0, 1)                  # light falls from the candle side
biscuit = np.array([214, 200, 176], np.float32)
inside = np.clip(shade[..., None] * biscuit, 0, 255)
inside_rgba = np.dstack([inside, al * 255]).astype(np.uint8)
Image.fromarray(inside_rgba, "RGBA").transpose(Image.FLIP_LEFT_RIGHT).filter(ImageFilter.SMOOTH).save(O / "fig-mask-in.webp", quality=72, method=6)

logo = Image.open(B / "brand-figure-source.jpg").convert("RGB")
logo.resize((192, 177), Image.LANCZOS).save(O / "brand-mark.webp", quality=80, method=6)
for n in ("fig-bare-night", "fig-bare-paper", "fig-mask-night", "fig-mask-paper", "fig-mask-in", "brand-mark"):
    print(n, (O / f"{n}.webp").stat().st_size)
# placement of the mask inside the plate, in percent
cx, cy, w, h = 379 - CROP[0], 656 - CROP[1], MASKBOX[2] - MASKBOX[0], MASKBOX[3] - MASKBOX[1]
W, Hh = CROP[2] - CROP[0], CROP[3] - CROP[1]
print("mask left %.2f%% top %.2f%% width %.2f%% height %.2f%%" % ((cx - w / 2) / W * 100, (cy - h / 2) / Hh * 100, w / W * 100, h / Hh * 100))
