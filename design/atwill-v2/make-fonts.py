"""Subset At Will v2's faces from the variable masters in tools/fonts into f/ (static instances, WOFF2).
Bricolage Grotesque (OFL): AWDisp = condensed stamp heads; AWSans = controls and labels.
Fraunces (OFL): AWSerif = reading text.  AWGlyph (Spectral) is kept for the arrow and the triangle.
  python3 design/atwill-v2/make-fonts.py"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
HERE = Path(__file__).parent; T = HERE.parents[1] / "tools/fonts"
RANGE = "U+20-7E,U+A0-FF,U+131,U+152-153,U+2010-2027,U+2030,U+2032-2033,U+20AC,U+2122"
BRI = T / "bricolagegrotesque/BricolageGrotesque[opsz,wdth,wght].ttf"
FRA = T / "fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf"; FRI = T / "fraunces/Fraunces-Italic[SOFT,WONK,opsz,wght].ttf"
JOBS = {"awdisp-800": (BRI, {"wght": 800, "wdth": 77, "opsz": 72}),
        "awsans-650": (BRI, {"wght": 650, "wdth": 100, "opsz": 14}),
        "awsans-800": (BRI, {"wght": 800, "wdth": 100, "opsz": 14}),
        "awserif-400": (FRA, {"wght": 400, "opsz": 14, "SOFT": 0, "WONK": 0}),
        "awserif-600": (FRA, {"wght": 600, "opsz": 14, "SOFT": 0, "WONK": 0}),
        "awserif-400i": (FRI, {"wght": 400, "opsz": 24, "SOFT": 0, "WONK": 1}),
        "awserif-900": (FRA, {"wght": 900, "opsz": 144, "SOFT": 0, "WONK": 0})}
opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["kern", "liga", "calt", "lnum", "pnum", "tnum", "ss01"]
opts.name_IDs = [0, 1, 2, 3, 4, 5, 6]; opts.notdef_outline = True
uni = subset.parse_unicodes(RANGE)
for name, (src, loc) in JOBS.items():
    f = instancer.instantiateVariableFont(TTFont(src), loc)
    s = subset.Subsetter(opts); s.populate(unicodes=uni); s.subset(f)
    out = HERE / "f" / f"{name}.woff2"; f.flavor = "woff2"; f.save(out); print(name, out.stat().st_size)
for old in ["awsans-900", "OFL-PublicSans.txt", "OFL-Newsreader.txt"]:
    p = HERE / "f" / (old if "." in old else old + ".woff2"); p.unlink(missing_ok=True)
(HERE / "f/OFL-BricolageGrotesque.txt").write_text((T / "bricolagegrotesque/OFL.txt").read_text())
(HERE / "f/OFL-Fraunces.txt").write_text((T / "fraunces/OFL.txt").read_text())
