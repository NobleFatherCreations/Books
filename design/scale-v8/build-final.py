"""Assemble comp-final.html: paste the engraved scale SVG into the page source."""
from pathlib import Path
H = Path(__file__).resolve().parent
src = (H / "comp-final.src.html").read_text()
svg = (H / "scale-engraved.svg.txt").read_text()
(H / "comp-final.html").write_text(src.replace("{{SCALE}}", svg))
print("ok", len(src) + len(svg))
