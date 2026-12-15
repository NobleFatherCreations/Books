"""Cut depth layers from the painted cover.

Round 3: the source is now assets/brand/cover-clean-2000.webp, the book's own cover regenerated at 4K with
the baked title and signature removed (registered to the published cover at 0,0). It is supersampled down to
720 px so the cuts are crisp at the same coordinates. The published library/scale/cover.webp is untouched.

Writes WebP layers with soft feathered alpha into design/scale-v8/assets/comp/.
All boxes are in original cover pixels (720x1073). The baked title (y < 172) and
the signature (y > 948) are cropped out of every output.
Run: python3 design/scale-v8/cut-cover.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageEnhance
import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE / "assets/brand/cover-clean-2000.webp"
OUT = HERE / "assets/comp"
OUT.mkdir(parents=True, exist_ok=True)
im = Image.open(SRC).convert("RGB").resize((720, 1073), Image.LANCZOS)
W, H = im.size
TOP, BOT = 172, 948  # crop out baked title and signature
Q = 80


def feather(shape_fn, blur):
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    shape_fn(d)
    return m.filter(ImageFilter.GaussianBlur(blur))


def save_layer(name, mask, box=None, img=None, q=Q):
    src = (img or im).copy()
    src.putalpha(mask)
    box = box or (0, TOP, W, BOT)
    src.crop(box).save(OUT / f"{name}.webp", quality=q, method=6)
    print(name, box)


# base plate: the painting, title and signature removed
base = im.crop((0, TOP, W, BOT))
base.save(OUT / "plate-base.webp", quality=74, method=6)

# layers keep the full plate frame (0..720 x TOP..BOT) so they register by CSS inset:0
ml = feather(lambda d: (d.ellipse((-40, 175, 310, 560), fill=255), d.ellipse((-30, 430, 110, 600), fill=255)), 22)
mr = feather(lambda d: (d.ellipse((415, 180, 760, 590), fill=255),), 22)
hp = feather(lambda d: d.ellipse((28, 640, 272, 850), fill=255), 14)
ep = feather(lambda d: d.ellipse((388, 560, 712, 850), fill=255), 14)
sc = feather(lambda d: (d.rectangle((300, 228, 418, 520), fill=255), d.rectangle((292, 515, 428, 870), fill=255),
                        d.ellipse((222, 840, 498, 940), fill=255), d.rounded_rectangle((122, 392, 600, 452), 20, fill=255)), 8)
for n, m in (("layer-masks-left", ml), ("layer-masks-right", mr), ("layer-heart-pan", hp),
             ("layer-evidence-pan", ep), ("layer-scale-core", sc)):
    save_layer(n, m)

# candle glow: a soft screen layer built from the bright core around the candle and lantern
g = feather(lambda d: d.ellipse((230, 260, 485, 640), fill=255), 46)
lum = im.convert("L").point(lambda v: max(0, v - 70) * 2)
glow_a = ImageChops.multiply(g, lum)
glow = Image.new("RGB", (W, H), (255, 190, 110))
glow.putalpha(glow_a)
glow.crop((0, TOP, W, BOT)).resize((180, 194), Image.LANCZOS).save(OUT / "layer-candle-glow.webp", quality=70, method=6)


def keyed(name, box, lo, hi, ell, blur=6, extra=None):
    """Luminance key: dark painted ground becomes transparent, so the object sits on paper."""
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    mx = a.max(axis=2)
    k = np.clip((mx - lo) / (hi - lo), 0, 1)
    k = k * k * (3 - 2 * k)
    f = np.asarray(feather(lambda d: d.ellipse(ell, fill=255), blur)).astype(np.float32) / 255
    alpha = Image.fromarray((k * f * 255).astype(np.uint8))
    src = im
    if extra:
        src = extra(im)
    save_layer(name, alpha, box=box, img=src, q=82)


# scene cut-outs: the heart (what it felt like) and the evidence (what was said, done, written)
keyed("cut-heart", (88, 640, 222, 772), 70, 170, (92, 646, 218, 770), 4)
keyed("cut-evidence", (384, 562, 704, 792), 52, 150, (388, 566, 700, 792), 5)

# frisket texture: the front cracked mask, desaturated toward ink (used softly, under print)
mask_box = (553, 266, 719, 486)
fm = ImageEnhance.Color(im.crop(mask_box)).enhance(0.25)
fm = ImageEnhance.Contrast(fm).enhance(1.35)
fm.save(OUT / "frisket-mask.webp", quality=72, method=6)

# interlude: the cracked masks for Movement V, set as the dark glass inside a mirror frame
im.crop((0, 186, 720, 600)).save(OUT / "mirror-masks.webp", quality=70, method=6)
print("done")

# mirror frame (de Bruyn, CC0, from assets/made): open the glass so the masks show through
for v in ("light", "gilt"):
    fr = Image.open(HERE / f"assets/made/mv5-mirror-frame-{v}.webp").convert("RGB").resize((800, 597), Image.LANCZOS)
    # the glass is the bright paper inside the frame's inner rectangle (notches included)
    lum = np.asarray(Image.open(HERE / "assets/made/mv5-mirror-frame-light.webp").convert("L").resize((800, 597))).astype(np.int16)
    box = np.zeros_like(lum, dtype=bool); box[118:446, 200:604] = True
    glass = (lum > 200) & box
    gm = Image.fromarray((glass * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5))
    ImageDraw.floodfill(gm, (400, 300), 128)
    g2 = Image.fromarray(((np.asarray(gm) == 128) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))
    inner = g2.filter(ImageFilter.GaussianBlur(1))
    alpha = ImageChops.invert(inner)
    fr.putalpha(alpha)
    fr.save(OUT / f"mirror-frame-{v}.webp", quality=62, method=6)
    print("mirror", v, np.asarray(inner).mean() / 255)
