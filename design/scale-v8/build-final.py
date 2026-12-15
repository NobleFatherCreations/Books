"""Assemble comp-final.html: paste the engraved scale SVG and the cover's inline placeholder into the page source."""
from pathlib import Path
H = Path(__file__).resolve().parent
src = (H / "comp-final.src.html").read_text()
svg = (H / "scale-engraved.svg.txt").read_text()
lqip = (H / "lqip.txt").read_text().strip()   # written by pan-cut.py
out = src.replace("{{SCALE}}", svg).replace("{{LQIP}}", lqip)
(H / "comp-final.html").write_text(out)
print("ok", len(out))
