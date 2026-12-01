"""Round 4: crisp pan cut-outs for the scene, the cooling heart, and the cover's inline placeholder.

From assets/brand/cover-clean-2000.webp (the clean 4K cover) writes into assets/comp/:
  pan-heart.webp      the burning heart, cut at 2.8x the old resolution with a tight luminance matte
  pan-heart-ash.webp  the same heart cooled to ash (the heart pan crossfades into it, one step per entry)
  pan-evidence.webp   letters, phone, photograph and magnifier, cut the same way
and prints the base64 low-res placeholder that sits under the tissue before the plate decodes (lqip.txt).
Run: python3 design/scale-v8/pan-cut.py
"""
from pathlib import Path
import base64, io
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np

H = Path(__file__).resolve().parent
O = H / "assets/comp"
src = Image.open(H / "assets/brand/cover-clean-2000.webp").convert("RGB")
K = src.width / 720                       # 720-px cover coordinates -> 4K source


def cut(name, box, ell, lo, hi, out_w, sat=1.0, contrast=1.08, sharpen=True):
    b = tuple(int(round(v * K)) for v in box)
    im = src.crop(b)
    a = np.asarray(im).astype(np.float32)
    mx = a.max(axis=2)
    k = np.clip((mx - lo) / (hi - lo), 0, 1)
    k = k * k * (3 - 2 * k)
    m = Image.new("L", im.size, 0)
    e = tuple(int(round((v - o) * K)) for v, o in zip(ell, (box[0], box[1], box[0], box[1])))
    ImageDraw.Draw(m).ellipse(e, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(3 * K))
    alpha = (k * np.asarray(m).astype(np.float32) / 255)
    alpha = np.clip((alpha - .12) / .7, 0, 1)          # a tight matte: no square halo from the flames
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(sat)).enhance(contrast)
    if sharpen:
        im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=90, threshold=2))
    rgba = im.convert("RGBA")
    rgba.putalpha(Image.fromarray((alpha * 255).astype(np.uint8)))
    oh = round(out_w * rgba.height / rgba.width)
    rgba = rgba.resize((out_w, oh), Image.LANCZOS)
    rgba.save(O / f"{name}.webp", quality=84, method=6)
    print(name, rgba.size, (O / f"{name}.webp").stat().st_size)
    return rgba


def heart_matte(im, th=80):
    """The heart alone, without its flames: flood the dark ground from the edges, keep the shape at the centre."""
    L = np.asarray(im.convert("L"))
    dark = Image.fromarray(((L < th) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
    W, Hh = dark.size
    for pt in [(0, 0), (W - 1, 0), (0, Hh - 1), (W - 1, Hh - 1), (W // 2, 0), (0, Hh // 2), (W - 1, Hh // 2)]:
        if dark.getpixel(pt) == 0:
            ImageDraw.floodfill(dark, pt, 128)
    inside = Image.fromarray(((np.asarray(dark) != 128) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(3))
    ImageDraw.floodfill(inside, (W // 2, int(Hh * .62)), 128)
    m = Image.fromarray(((np.asarray(inside) == 128) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))
    return m.filter(ImageFilter.GaussianBlur(1.2))


def cut_heart(out_w=170):
    b = tuple(int(round(v * K)) for v in (92, 646, 218, 770))
    im = src.crop(b)
    m = heart_matte(im)
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.05)).enhance(1.08).filter(ImageFilter.UnsharpMask(radius=2, percent=90, threshold=2))
    rgba = im.convert("RGBA"); rgba.putalpha(m)
    rgba = rgba.crop(rgba.getbbox())
    rgba = rgba.resize((out_w, round(out_w * rgba.height / rgba.width)), Image.LANCZOS)
    rgba.save(O / "pan-heart.webp", quality=84, method=6)
    print("pan-heart", rgba.size, (O / "pan-heart.webp").stat().st_size)
    return rgba


heart = cut_heart()
# ash: the same heart, cooled: colour drained toward warm grey, the fire's highlights dropped
h = np.asarray(heart).astype(np.float32)
L = (h[..., 0] * .3 + h[..., 1] * .55 + h[..., 2] * .15)
L = np.clip((L - 20) * .78 + 34, 0, 255)
ash = np.dstack([L * 1.02, L * .98, L * .93, h[..., 3] * np.clip(L / 60, .55, 1)])
Image.fromarray(np.clip(ash, 0, 255).astype(np.uint8), "RGBA").save(O / "pan-heart-ash.webp", quality=84, method=6)
print("pan-heart-ash", (O / "pan-heart-ash.webp").stat().st_size)
cut("pan-evidence", (384, 562, 704, 792), (388, 566, 700, 792), 60, 150, 300, sat=.95)

# the plate's inline placeholder: the clean painting at 48 px, softened, so 0-100 ms already shows the plate
base = Image.open(O / "plate-base.webp").convert("RGB")
lq = base.resize((60, 65), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6))
buf = io.BytesIO(); lq.save(buf, "WEBP", quality=60, method=6)
b64 = base64.b64encode(buf.getvalue()).decode()
(H / "lqip.txt").write_text("data:image/webp;base64," + b64)
print("lqip bytes", len(b64))
