#!/usr/bin/env python3
"""WCAG 2.2 contrast check for At Will's skin ("Your copy", 12 Dec 2026). Reads LIGHT, DARK and TABS straight from
skin.py, so a colour changed there is checked here. Text pairs need 4.5:1; UI parts (borders that mark a control,
the tab swatch, the focus ring) need 3:1. Exit 1 on any failure."""
import ast, sys
from pathlib import Path

tree = ast.parse(Path(__file__).with_name("skin.py").read_text())
V = {t.id: ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
     for t in n.targets if isinstance(t, ast.Name) and t.id in ("LIGHT", "DARK", "TABS")}


def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + .05) / (lb + .05)


checks = []   # (what, fg, bg, minimum)
for mode, P in (("light", V["LIGHT"]), ("dark", V["DARK"])):
    papers = {"paper": P["bg"], "panel": P["panel"], "carbon": P["carbon"]}
    for name in ("fg", "fg2", "acc"):                           # ink, secondary ink, links/tools on every surface
        for pn, pv in papers.items():
            checks.append((f"{mode} {name} on {pn}", P[name], pv, 4.5))
    checks += [(f"{mode} safe on paper", P["safe"], P["bg"], 4.5), (f"{mode} safe on safebg", P["safe"], P["safebg"], 4.5),
               (f"{mode} fg on safebg", P["fg"], P["safebg"], 4.5),
               (f"{mode} Leave label", "#ffffff", P["leave"], 4.5), (f"{mode} Leave label (hover)", "#ffffff", P["leave-h"], 4.5),
               (f"{mode} Leave on paper (UI)", P["leave"], P["bg"], 3), (f"{mode} on-acc on acc (Copy hover)", P["on-acc"], P["acc"], 4.5),
               (f"{mode} paper on ink (pressed toggles, Search button)", P["bg"], P["fg"], 4.5),
               (f"{mode} input rule fg2 on paper (UI)", P["fg2"], P["bg"], 3), (f"{mode} focus ring acc on paper (UI)", P["acc"], P["bg"], 3),
               (f"{mode} focus ring acc on carbon (UI)", P["acc"], P["carbon"], 3)]
    i = 0 if mode == "light" else 1
    for k, inks in V["TABS"].items():
        for pn in ("paper", "panel"):
            checks.append((f"{mode} part {k} ink on {pn}", inks[i], papers[pn], 4.5))
        checks.append((f"{mode} part {k} tab label", P["on-tab"], inks[i], 4.5))

bad = 0
for what, fg, bg, need in checks:
    r = cr(fg, bg)
    fail = r < need
    bad += fail
    print(f"{what:52} {fg} on {bg}: {r:5.2f}{'  FAIL (needs %.1f)' % need if fail else ''}")
low = min(checks, key=lambda c: cr(c[1], c[2]) / c[3])
print(f"\n{len(checks)} pairs checked, {len(checks) - bad} pass, {bad} fail. "
      f"Tightest against its minimum: {low[0]} {cr(low[1], low[2]):.2f} (needs {low[3]}).")
sys.exit(1 if bad else 0)
