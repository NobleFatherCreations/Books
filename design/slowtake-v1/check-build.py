#!/usr/bin/env python3
"""Structural checks on The Slow Take's built pages, for a machine with no browser (design pass, 12 December 2026).

Run:  python3 design/slowtake-v1/check-build.py [build dir]   (default: the build named in content/slowtake-v2/book.json)

Per page: outside requests other than the Cloudflare beacon, any storage API, duplicate ids, images without alt,
inputs without a label, buttons without type, Leave not first in the tab order, heading levels that skip, missing
landmarks, reduced-motion and focus styles, links to a section (#id) on this page or another page of the book that
lead nowhere, and an element hidden in the markup that holds reading text. Exit 1 on any failure. It reads HTML; it cannot see layout, so the
browser checks in DESIGN-PASS.md still apply.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
cfg = json.loads((ROOT / "content/slowtake-v2/book.json").read_text())
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / cfg["build"]["out"]
BEACON = "static.cloudflareinsights.com/beacon.min.js"
bad = Counter()
pages = sorted(p for p in OUT.glob("*.html") if "http-equiv=\"refresh\"" not in p.read_text()[:600])


def fail(page, what, detail=""):
    bad[what] += 1
    if bad[what] <= 3:
        print(f"  x {page}: {what} {detail}".rstrip())


for p in pages:
    h = p.read_text()
    code = re.sub(r"<script\b[^>]*>.*?</script>", "", h, flags=re.S)       # markup only (scripts may write tags)
    for m in re.finditer(r"<(script|link|img|iframe|source|video|audio)\b[^>]*>", h):
        u = re.search(r"\b(?:src|href)=\"((?:https?:)?//[^\"]+)\"", m.group(0))
        if u and m.group(1) == "link" and re.search(r'rel="(canonical|alternate|license)"', m.group(0)):
            continue
        if u and BEACON not in u.group(1):
            fail(p.name, "outside request", u.group(1)[:60])
    if re.search(r"url\((['\"]?)https?:", h):
        fail(p.name, "outside url() in CSS")
    for api in ("localStorage", "sessionStorage", "document.cookie", "indexedDB"):
        if api in h:
            fail(p.name, "storage API", api)
    ids = Counter(re.findall(r'\sid="([^"]+)"', code))
    for i, n in ids.items():
        if n > 1:
            fail(p.name, "duplicate id", i)
    for img in re.findall(r"<img\b[^>]*>", code):
        if " alt=" not in img:
            fail(p.name, "img without alt")
    for inp in re.findall(r"<input\b[^>]*>", code):
        i = re.search(r'id="([^"]+)"', inp)
        if not (i and f'for="{i.group(1)}"' in code) and "aria-label" not in inp:
            fail(p.name, "input without label")
    for b in re.findall(r"<button\b[^>]*>", code):
        if ' type="' not in b:
            fail(p.name, "button without type")
    body = code[code.find("<body"):]
    first = re.search(r"<(a|button|input|summary|select|textarea)\b[^>]*>", body[6:])
    if not first or "data-leave" not in first.group(0):
        fail(p.name, "Leave is not first in the tab order")
    levels = [int(x) for x in re.findall(r"<h([1-6])\b", body)]
    if levels.count(1) != 1:
        fail(p.name, f"{levels.count(1)} h1 elements")
    for a, b in zip(levels, levels[1:]):
        if b > a + 1:
            fail(p.name, f"heading jumps h{a} to h{b}")
            break
    for lm in ("<header", "<main", "<footer", "<nav"):
        if lm not in body:
            fail(p.name, f"no {lm[1:]} landmark")
    if "prefers-reduced-motion" not in h:
        fail(p.name, "no reduced-motion rule")
    if ":focus-visible" not in h:
        fail(p.name, "no focus style")

# links to a section: every #id must exist where it points
idx = {p.stem: set(re.findall(r'\sid="([^"]+)"', p.read_text())) for p in pages}
for p in pages:
    h = re.sub(r"<script\b[^>]*>.*?</script>", "", p.read_text(), flags=re.S)
    for pre, slug, frag in re.findall(r'href="(/slowtake/?([a-z0-9-]*))?#([^"]+)"', h):
        target = (slug or "index") if pre else p.stem
        if target in idx and frag not in idx[target]:
            fail(p.name, "link to a missing section", f"{target}#{frag}")
    for m in re.finditer(r"<(p|li|div|section|article)\b[^>]*\shidden\b[^>]*>", h):
        fail(p.name, "reading text hidden in markup", m.group(0)[:60])

print(f"{len(pages)} pages checked in {OUT}")
for what, n in sorted(bad.items()):
    print(f"  {n:4} x {what}")
print("BUILD CHECKS:", "all pass" if not bad else f"{sum(bad.values())} failures")
sys.exit(1 if bad else 0)
