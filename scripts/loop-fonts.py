#!/usr/bin/env python3
"""Subset the two self-hosted families used by The Loop into design/loop/fonts/*.woff2.
Fraunces (variable, OFL) keeps wght 400-700 and opsz; SOFT/WONK are pinned to 0.
IBM Plex Mono (OFL) static 400 + 500. Run once; build-loop.py inlines the result."""
import io, os
from fontTools import subset as subsetter, ttLib
from fontTools.varLib import instancer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "fonts")
OUT = os.path.join(ROOT, "design", "loop", "fonts")
os.makedirs(OUT, exist_ok=True)
UNI = ([*range(0x20, 0x7F), *range(0xA0, 0x100), 0x131, 0x152, 0x153, 0x2C6, 0x2DA, 0x2DC]
       + list(range(0x2010, 0x2028)) + [0x2030, 0x2039, 0x203A, 0x2044, 0x20AC, 0x2122, 0x2190, 0x2191,
       0x2192, 0x2193, 0x2212, 0x21BB, 0x2022, 0x00B7, 0x25CF, 0x2713])

def subset(font, name, flavor="woff2"):
    opts = subsetter.Options()
    opts.layout_features = ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk", "onum", "lnum", "tnum", "pnum", "case", "frac", "ss01"]
    opts.flavor = flavor
    opts.name_IDs = [1, 2, 3, 4, 6]
    opts.notdef_outline = True
    opts.drop_tables += ["DSIG"]
    s = subsetter.Subsetter(opts)
    s.populate(unicodes=UNI)
    s.subset(font)
    path = os.path.join(OUT, name)
    font.flavor = flavor
    font.save(path)
    print(name, os.path.getsize(path))

for style, fn in (("roman", "Fraunces[SOFT,WONK,opsz,wght].ttf"), ("italic", "Fraunces-Italic[SOFT,WONK,opsz,wght].ttf")):
    f = ttLib.TTFont(os.path.join(SRC, "fraunces", fn))
    f = instancer.instantiateVariableFont(f, {"SOFT": 0, "WONK": 0, "wght": (400, 700), "opsz": (9, 144)})
    buf = io.BytesIO(); f.save(buf); buf.seek(0); f = ttLib.TTFont(buf)  # reload: instancer output is lazy
    subset(f, f"fraunces-{style}.woff2")
for w, fn in (("400", "IBMPlexMono-Regular.ttf"), ("500", "IBMPlexMono-Medium.ttf")):
    subset(ttLib.TTFont(os.path.join(SRC, "ibmplexmono", fn)), f"plexmono-{w}.woff2")
