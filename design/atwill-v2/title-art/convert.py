"""Raw 1024x768 JPEGs -> design/atwill-v2/art/title-<slug>.avif/.webp at 720x540 (sharpened a touch)."""
import sys, pathlib
from PIL import Image, ImageFilter
src = pathlib.Path(sys.argv[1]); art = pathlib.Path(__file__).resolve().parents[1] / "art"
for f in sorted(src.glob("*.jpg")):
    im = Image.open(f).convert("RGB").resize((720, 540), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 40, 2))
    im.save(art / f"title-{f.stem}.avif", quality=58, speed=4)
    im.save(art / f"title-{f.stem}.webp", quality=74, method=6)
tot = sum(p.stat().st_size for p in art.glob("title-*.avif")); n = len(list(art.glob("title-*.avif")))
print(n, "images; avif avg", tot // max(n, 1) // 1024, "KB")
