#!/usr/bin/env python3
"""cover/tells-card/check-card PNGs (content/festie-teleprompter/images/<guide>/) -> public/media/art/<guide>-<kind>-<w>.{avif,webp}
Widths 360 and 720 (sources are 1080x1920). Writes content/index/asset-report.json with before/after bytes. Sources are not modified."""
import json, os, glob
from PIL import Image
SRC, OUT = 'content/festie-teleprompter/images', 'public/media/art'
os.makedirs(OUT, exist_ok=True); rows = []; before = after = 0
for g in sorted(os.listdir(SRC)):
    for kind in ('cover', 'tells-card', 'check-card'):
        p = f'{SRC}/{g}/{kind}.png'
        if not os.path.exists(p): continue
        im = Image.open(p).convert('RGB'); b = os.path.getsize(p); a = 0
        for w in (360, 720):
            r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            r.save(f'{OUT}/{g}-{kind}-{w}.avif', quality=42); r.save(f'{OUT}/{g}-{kind}-{w}.webp', quality=68, method=6)
            a += os.path.getsize(f'{OUT}/{g}-{kind}-{w}.avif') + os.path.getsize(f'{OUT}/{g}-{kind}-{w}.webp')
        rows.append([g, kind, b, os.path.getsize(f'{OUT}/{g}-{kind}-720.avif'), os.path.getsize(f'{OUT}/{g}-{kind}-720.webp')]); before += b; after += a
json.dump({'note': 'rows: guide, kind, source png bytes, 720w avif bytes, 720w webp bytes', 'images': len(rows), 'png_total': before, 'avif720_total': sum(r[3] for r in rows), 'webp720_total': sum(r[4] for r in rows), 'all_variants_total': after, 'rows': rows}, open('content/index/asset-report.json', 'w'))
print(len(rows), 'images; png', before // 1024, 'KB; avif720', sum(r[3] for r in rows) // 1024, 'KB; webp720', sum(r[4] for r in rows) // 1024, 'KB; all 4 variants', after // 1024, 'KB')
