#!/usr/bin/env python3
"""WCAG contrast check for At Will's skin: every part ink on both papers, band text, labels. Exit 1 on any failure."""
import re, sys
from pathlib import Path
src = Path(__file__).with_name("skin.py").read_text()
def L(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def cr(a, b):
    la, lb = sorted([L(a), L(b)], reverse=True); return (la + .05) / (lb + .05)
tabs = dict((k, (a, b)) for k, a, b in re.findall(r'"(\w+)": \("(#[0-9a-f]{6})", "(#[0-9a-f]{6})"\)', src))
LIGHT, DARK = ["#f6f2ea", "#fffdf8", "#efe8da"], ["#0f1622", "#172131", "#1c2839"]
bad = 0
for k, (li, dk) in tabs.items():
    for p in LIGHT:
        r = cr(li, p); bad += r < 4.5; print(f"{k:6} light {li} on {p}: {r:.2f}{'  FAIL' if r < 4.5 else ''}")
    for p in DARK:
        r = cr(dk, p); bad += r < 4.5; print(f"{k:6} dark  {dk} on {p}: {r:.2f}{'  FAIL' if r < 4.5 else ''}")
    r = cr("#ffffff", li); bad += r < 4.5; print(f"{k:6} white tab label on {li}: {r:.2f}{'  FAIL' if r < 4.5 else ''}")
    r = cr("#0f1622", dk); bad += r < 4.5; print(f"{k:6} dark tab label on {dk}: {r:.2f}{'  FAIL' if r < 4.5 else ''}")
for fg, bg, what in [("#17202e", "#f6f2ea", "text light"), ("#4d5664", "#f6f2ea", "fg2 light"), ("#4d5664", "#efe8da", "fg2 on panel2"),
                     ("#e8ebf0", "#0f1622", "text dark"), ("#aab3c0", "#0f1622", "fg2 dark"), ("#aab3c0", "#1c2839", "fg2 dark panel2"),
                     ("#d9dfe8", "#14223a", "band labels"), ("#e2b65c", "#14223a", "brass on band"), ("#14223a", "#e2b65c", "navy on brass"),
                     ("#ffffff", "#8a2b2b", "leave"), ("#8a2b2b", "#fbeeee", "warn light"), ("#f29a9a", "#2a1820", "warn dark")]:
    r = cr(fg, bg); bad += r < 4.5; print(f"{what:16} {r:.2f}{'  FAIL' if r < 4.5 else ''}")
print("FAILURES:", bad); sys.exit(1 if bad else 0)
