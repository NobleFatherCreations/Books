#!/usr/bin/env python3
"""WCAG contrast check for The Silence's skin: every text/background pair and every part ink, on both papers.

Reads LIGHT, DARK and ACC straight out of skin.py (no copied values), so a palette edit is checked as written.
Thresholds: 4.5:1 for all text (body, labels, links, buttons); 3:1 for large text and for the boundary a control
needs to be seen (the search field, checkbox, Copy button outline). Exit 1 on any failure.
"""
import ast
import sys
from pathlib import Path

tree = ast.parse(Path(__file__).with_name("skin.py").read_text())
V = {t.id: ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
     for t in n.targets if isinstance(t, ast.Name) and t.id in ("LIGHT", "DARK", "ACC")}
LIGHT, DARK, ACC = V["LIGHT"], V["DARK"], V["ACC"]


def lum(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + .05) / (lb + .05)


bad = 0


def check(what, fg, bg, need=4.5):
    global bad
    r = cr(fg, bg); fail = r < need; bad += fail
    print(f"{what:44} {fg} on {bg}: {r:5.2f} (need {need}){'  FAIL' if fail else ''}")


for mode, P, i in (("light", LIGHT, 0), ("dark", DARK, 1)):
    papers = {"page": P["bg"], "panel": P["panel"]}
    for pn, bg in papers.items():
        check(f"{mode} body text on {pn}", P["fg"], bg)
        check(f"{mode} secondary text on {pn}", P["fg2"], bg)
        check(f"{mode} safety ink (links, call-now) on {pn}", P["warm"], bg)
        for pid, inks in ACC.items():
            check(f"{mode} part {pid} ink on {pn}", inks[i], bg)
    for pid, inks in ACC.items():                       # Copy button hover: paper-coloured label on the part ink
        check(f"{mode} part {pid} hover label (paper on ink)", P["bg"], inks[i])
    check(f"{mode} white on Leave", "#ffffff", P["leave"])
    check(f"{mode} white on Leave hover", "#ffffff", P["leave-h"])
    check(f"{mode} Leave edge on page (UI)", P["leave"], P["bg"], 3)
    check(f"{mode} Leave edge on panel (UI)", P["leave"], P["panel"], 3)
    check(f"{mode} focus ring (ink) on page (UI)", P["fg"], P["bg"], 3)
    check(f"{mode} safety hairlines on page (UI)", P["warm"], P["bg"], 3)
    check(f"{mode} house seal letters (secondary ink)", P["fg2"], P["bg"])
    check(f"{mode} search placeholder", P["fg2"], P["bg"])
    for pid, inks in ACC.items():                       # the rest under each title and at each chapter's end
        check(f"{mode} part {pid} rest mark (UI)", inks[i], P["bg"], 3)
    check(f"{mode} pressed toggle (paper on ink)", P["bg"], P["fg"])
    check(f"{mode} search button (paper on ink)", P["bg"], P["fg"])
    check(f"{mode} large title on page", P["fg"], P["bg"], 3)
    check(f"{mode} search field edge on page", P["fg2"], P["bg"], 3)
    check(f"{mode} sheet cut line on page", P["fg2"], P["bg"], 3)
    if mode == "light":
        check("light checkbox tick (white on ink, worst part)", "#ffffff", max((v[0] for v in ACC.values()), key=lum), 3)
    else:
        check("dark checkbox tick (paper on ink, worst part)", P["bg"], min((v[1] for v in ACC.values()), key=lum), 3)

print("FAILURES:", bad)
sys.exit(1 if bad else 0)
