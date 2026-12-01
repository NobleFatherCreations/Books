"""Two-ink gravure helpers (Round 3): the pan cut-outs for the scene, and the glassine fibre texture.

Reads the layers cut by cut-cover.py from assets/comp/ and writes g-*.webp beside them:
a warm second ink laid as continuous aquatint tone, then a black engraved line screen
whose line width follows the shadow. Alpha is kept, so the layers still register.
Run after cut-cover.py: python3 design/scale-v8/gravure.py
"""
from pathlib import Path
from PIL import Image
import numpy as np

H = Path(__file__).resolve().parent / "assets/comp"
PAPER = np.array([236, 223, 195], np.float32) / 255
WARM = np.array([174, 66, 32], np.float32) / 255     # the warm second ink
BLACK = np.array([22, 16, 12], np.float32) / 255
rng = np.random.default_rng(7)


def gravure(rgb, period=4.2, angle=28, scale=1.0, lift=0.0):
    a = rgb.astype(np.float32) / 255
    L = (a[..., 0] * .3 + a[..., 1] * .55 + a[..., 2] * .15)
    L = np.clip(L * 1.25 + lift, 0, 1) ** .85
    warmth = np.clip((a[..., 0] - a[..., 2]) * 2.2, 0, 1)      # red/orange in the painting
    h, w = L.shape
    y, x = np.mgrid[0:h, 0:w].astype(np.float32) * scale
    th = np.deg2rad(angle)
    t = (y * np.cos(th) + x * np.sin(th)) / period
    # slight burin wobble so the lines read cut, not ruled
    t += .10 * np.sin(x * scale / 53.0) + .07 * np.sin(y * scale / 31.0)
    dist = np.abs(t - np.floor(t) - .5) * 2               # 0 at line centre, 1 between
    d = np.clip((.66 - L) / .6, 0, 1) ** .9                # line width from shadow
    edge = .5 / (period / scale)
    c1 = np.clip((d - dist) / edge + .5, 0, 1)            # antialiased engraved line
    grain = rng.normal(0, .06, L.shape).astype(np.float32)
    c2 = np.clip((1 - L) * .55 + warmth * .55 + grain, 0, .95)  # aquatint tone in warm ink
    out = PAPER * (1 - c2[..., None] * (1 - WARM)) * (1 - c1[..., None] * (1 - BLACK))
    return (np.clip(out, 0, 1) * 255).astype(np.uint8)


def cut(name, q=84, **kw):
    """A cut-out printed straight onto the page: paper becomes transparent, only ink is kept."""
    im = Image.open(H / f"{name}.webp").convert("RGBA")
    arr = np.asarray(im).astype(np.float32)
    a = arr[..., :3] / 255
    L = np.clip((a[..., 0] * .3 + a[..., 1] * .55 + a[..., 2] * .15) * 1.25 + kw.get("lift", 0), 0, 1) ** .85
    h, w = L.shape
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (y * np.cos(.49) + x * np.sin(.49)) / kw.get("period", 3.2)
    dist = np.abs(t - np.floor(t) - .5) * 2
    d = np.clip((.86 - L) / .62, 0, 1) ** .75
    c1 = np.clip((d - dist) / .16 + .5, 0, 1)
    warmth = np.clip((a[..., 0] - a[..., 2]) * 2.4, 0, 1)
    tone = np.clip(warmth * np.clip((.92 - L) / .35, 0, 1) * 1.1 + np.clip((.8 - L) / .8, 0, 1) * .35, 0, .95)
    key = np.clip(arr[..., 3] / 255 * 1.4, 0, 1)
    alpha = (1 - (1 - c1) * (1 - tone)) * key
    col = (WARM * (1 - c1[..., None]) + BLACK * c1[..., None]) * 255
    res = Image.fromarray(np.dstack([col, alpha * 255]).astype(np.uint8), "RGBA")
    res.save(H / f"g-{name}.webp", quality=q, method=6)
    print("g-" + name, res.size, (H / f"g-{name}.webp").stat().st_size)


def run(name, q=80, **kw):
    im = Image.open(H / f"{name}.webp")
    rgba = im.convert("RGBA")
    arr = np.asarray(rgba)
    out = gravure(arr[..., :3], **kw)
    res = Image.fromarray(np.dstack([out, arr[..., 3]]) if im.mode == "RGBA" else out, "RGBA" if im.mode == "RGBA" else "RGB")
    res.save(H / f"g-{name}.webp", quality=q, method=6)
    print("g-" + name, res.size, (H / f"g-{name}.webp").stat().st_size)


# Round 3: the cover plate now uses the crisp re-cut painting with a CSS line screen; only the scene cut-outs
# and the glassine are printed here. run() is kept for brand-cut.py-style use.
cut("cut-heart", lift=.02)
cut("cut-evidence", lift=.0)


# glassine fibres (round 4): short, fine, dense, low in contrast and close to the tissue's own tone.
# No near-white strands: the fibres are a warm off-white at low alpha, so they read as the sheet's grain,
# not as scratches on a screen. Tileable.
def glassine(n=1400, size=256):
    from PIL import ImageDraw, ImageFilter
    big = size * 2
    im = Image.new("L", (big, big), 0)
    d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y = rng.uniform(0, big, 2)
        ang = rng.normal(0, .3) + (np.pi / 2 if rng.random() < .2 else 0)
        ln = rng.uniform(5, 26)
        bend = rng.normal(0, .3)
        pts = []
        for k in range(5):
            t = k / 4
            a = ang + bend * (t - .5)
            pts.append((x + np.cos(a) * ln * t, y + np.sin(a) * ln * t))
        val = int(rng.uniform(40, 110))
        for ox in (-big, 0, big):
            for oy in (-big, 0, big):
                d.line([(px + ox, py + oy) for px, py in pts], fill=val, width=1)
    im = im.filter(ImageFilter.GaussianBlur(.7)).resize((size, size), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    cloud = np.asarray(Image.fromarray(rng.normal(128, 40, (size // 8, size // 8)).clip(0, 255).astype(np.uint8)).resize((size, size), Image.BICUBIC)).astype(np.float32)
    a = np.clip(a * .5 + (cloud - 128) * .12 + 14 + rng.normal(0, 3, a.shape), 0, 90).astype(np.uint8)
    tone = [Image.new("L", (size, size), v) for v in (242, 234, 214)]
    out = Image.merge("RGBA", tone + [Image.fromarray(a)])
    out.save(H / "glassine.webp", quality=50, method=6)
    print("glassine", (H / "glassine.webp").stat().st_size)


glassine()
