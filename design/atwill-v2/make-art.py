#!/usr/bin/env python3
"""Cut At Will v2's plates into the crops the pages use (design/atwill-v2/art/), one per breakpoint and theme.

Masters: design/atwill-v2/assets/gen/*.webp (generated, see ASSETS.md). Run once after a master changes:
  python3 design/atwill-v2/make-art.py
Phone crops are cut for the phone (not the desktop image scaled down); every file is AVIF with a WebP fallback.
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
SRC, OUT = HERE / "assets/gen", HERE / "art"
OUT.mkdir(exist_ok=True)

# name: (master, output size, crop box as fractions of the master: left, top, right, bottom)
CUTS = {
    "hero-phone-light": ("hero-stack-light-9x16", (720, 1280), (0, 0, 1, 1)),
    "hero-phone-dark": ("hero-stack-dark-9x16", (720, 1280), (0, 0, 1, 1)),
    "hero-wide-light": ("hero-stack-light-16x9", (1600, 900), (0, 0, 1, 1)),
    "hero-wide-dark": ("hero-stack-dark-16x9", (1600, 900), (0, 0, 1, 1)),
    # interludes: a 4:5 crop of the lower half for the phone, the whole 9:16 portrait for the desktop column
    "stamp-phone-light": ("interlude-stamp-light-9x16", (720, 900), (0, .42, 1, .98)),
    "stamp-phone-dark": ("interlude-stamp-dark-9x16", (720, 900), (0, .42, 1, .98)),
    "stamp-tall-light": ("interlude-stamp-light-9x16", (560, 1000), (0, 0, 1, 1)),
    "stamp-tall-dark": ("interlude-stamp-dark-9x16", (560, 1000), (0, 0, 1, 1)),
    "folder-phone-light": ("interlude-folder-light-9x16", (720, 900), (0, .40, 1, .96)),
    "folder-phone-dark": ("interlude-folder-dark-9x16", (720, 900), (0, .40, 1, .96)),
    "folder-tall-light": ("interlude-folder-light-9x16", (560, 1000), (0, 0, 1, 1)),
    "folder-tall-dark": ("interlude-folder-dark-9x16", (560, 1000), (0, 0, 1, 1)),
}

for name, (master, size, (l, t, r, b)) in CUTS.items():
    im = Image.open(SRC / f"{master}.webp").convert("RGB")
    w, h = im.size
    box = (round(l * w), round(t * h), round(r * w), round(b * h))
    crop = im.crop(box)
    # fit the box to the output's aspect without distortion (centre crop)
    tw, th = size
    cw, ch = crop.size
    if cw / ch > tw / th:
        nw = round(ch * tw / th); crop = crop.crop(((cw - nw) // 2, 0, (cw - nw) // 2 + nw, ch))
    else:
        nh = round(cw * th / tw); crop = crop.crop((0, (ch - nh) // 2, cw, (ch - nh) // 2 + nh))
    crop = crop.resize(size, Image.LANCZOS)
    crop.save(OUT / f"{name}.avif", quality=52, speed=4)
    crop.save(OUT / f"{name}.webp", quality=74, method=6)
    print(name, size, (OUT / f"{name}.avif").stat().st_size, (OUT / f"{name}.webp").stat().st_size)
