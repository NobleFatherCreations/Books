#!/usr/bin/env python3
"""Build At Will with the v2 skin into design/atwill-v2/preview/atwill/ (not library/, not book.json).

  python3 design/atwill-v2/build-preview.py            then serve design/atwill-v2/preview/ at /
The engine is run unchanged; only the book.json it reads is swapped in memory (skin and out), so library/atwill and
the live skin stay as they are until the owner points book.json at design/atwill-v2/skin.py.
"""
import importlib.util, json, shutil, sys, types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTREL = "design/atwill-v2/preview/atwill"
out = ROOT / OUTREL
out.mkdir(parents=True, exist_ok=True)
for f in ("cover.webp", "og.png", "favicon.ico", "_redirects"):   # files the engine doesn't write
    s = ROOT / "library/atwill" / f
    if s.exists() and not (out / f).exists():
        shutil.copyfile(s, out / f)

spec = importlib.util.spec_from_file_location("build_book", ROOT / "scripts/book/build_book.py")
bb = importlib.util.module_from_spec(spec)
sys.path.insert(0, str(ROOT / "scripts/book"))
spec.loader.exec_module(bb)
_loads = json.loads


def loads(s, *a, **k):
    d = _loads(s, *a, **k)
    if isinstance(d, dict) and d.get("slug") == "atwill" and "build" in d:
        d["build"] = dict(d["build"], skin="design/atwill-v2/skin.py", out=OUTREL)
    return d


bb.json = types.SimpleNamespace(**{k: getattr(json, k) for k in ("dumps", "dump", "load")}, loads=loads)
bb.main(["atwill"] + sys.argv[1:])
