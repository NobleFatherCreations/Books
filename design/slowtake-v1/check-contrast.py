#!/usr/bin/env python3
"""WCAG contrast check for The Slow Take's skin: every text/background pair and every part ink, on both papers.

Reads LIGHT, DARK, ACC and LEAVE_HOVER straight out of skin.py (no copied values), so a palette edit is checked as
written. Three papers per mode: the page, the panel (title band, bar, scene note, dock, recall answers) and the card
(every block, the Leave-side buttons, the call-now list). Thresholds: 4.5:1 for all text (body, labels, links,
buttons, the numbers on the safety page); 3:1 for large text and for the edge a control needs to be seen (search field,
checkbox, Copy outline, the try card's brass edge, the warning's rust edge, the sheet's cut line, the focus ring, Leave's
edge on the bar). The thread and the engraved band ("guil") are decoration (every entry on the thread also has a
heading or a label; the band never sits behind text) and are not held to 3:1. Exit 1 on any failure.
Design pass of 12 December 2026 ("Safety paper"): the bar is now on the page paper, the focus ring is in body ink,
the warning is a rust hairline card, the seal is drawn in secondary ink on the card.
"""
import ast
import sys
from pathlib import Path

tree = ast.parse(Path(__file__).with_name("skin.py").read_text())
V = {t.id: ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
     for t in n.targets if isinstance(t, ast.Name) and t.id in ("LIGHT", "DARK", "ACC", "LEAVE_HOVER")}
LIGHT, DARK, ACC, LEAVE_HOVER = V["LIGHT"], V["DARK"], V["ACC"], V["LEAVE_HOVER"]


def lum(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + .05) / (lb + .05)


bad = n = 0


def check(what, fg, bg, need=4.5):
    global bad, n
    r = cr(fg, bg); fail = r < need; bad += fail; n += 1
    print(f"{what:52} {fg} on {bg}: {r:5.2f} (need {need}){'  FAIL' if fail else ''}")


for mode, P, i in (("light", LIGHT, 0), ("dark", DARK, 1)):
    papers = {"page": P["bg"], "panel": P["panel"], "card": P["card"]}
    for pn, bg in papers.items():
        check(f"{mode} body text on {pn}", P["fg"], bg)
        check(f"{mode} secondary text on {pn}", P["fg2"], bg)
        check(f"{mode} safety ink (call-now, warn label) on {pn}", P["warm"], bg)
        check(f"{mode} brass label (Try this) on {pn}", P["brassink"], bg)
        for pid, inks in ACC.items():
            check(f"{mode} part {pid} ink on {pn}", inks[i], bg)
        check(f"{mode} search field edge on {pn}", P["fg2"], bg, 3)
        check(f"{mode} try card brass edge on {pn}", P["brass"], bg, 3)
        check(f"{mode} focus ring (body ink) on {pn}", P["fg"], bg, 3)
        check(f"{mode} warning / urgent-note rust edge on {pn}", P["warm"], bg, 3)
    for pid, inks in ACC.items():                       # Copy button hover: paper-coloured label on the part ink
        check(f"{mode} part {pid} hover label (paper on ink)", P["bg"], inks[i])
    check(f"{mode} white on Leave", "#ffffff", P["leave"])
    check(f"{mode} white on Leave hover", "#ffffff", LEAVE_HOVER)
    check(f"{mode} Leave edge on the bar (page)", P["leave"], P["bg"], 3)
    check(f"{mode} Leave edge on the dock (panel)", P["leave"], P["panel"], 3)
    check(f"{mode} Leave edge in the rail (card)", P["leave"], P["card"], 3)
    check(f"{mode} house seal label on its card", P["fg2"], P["card"])
    check(f"{mode} reply text (part ink label) on reply card", P["fg"], P["card"])
    check(f"{mode} pressed toggle (paper on ink)", P["bg"], P["fg"])
    check(f"{mode} search button (paper on ink)", P["bg"], P["fg"])
    check(f"{mode} large title on panel band", P["fg"], P["panel"], 3)
    check(f"{mode} sheet cut line on card", P["fg2"], P["card"], 3)
    if mode == "light":
        check("light checkbox tick (white on ink, palest part)", "#ffffff", max((v[0] for v in ACC.values()), key=lum), 3)
    else:
        check("dark checkbox tick (paper on ink, darkest part)", P["bg"], min((v[1] for v in ACC.values()), key=lum), 3)

# Distinct papers (skills sweep, 12 Dec 2026): the light paper must read as its own paper beside its siblings', not
# as one cream. CIE76 delta-E, read from each sibling's skin.py; 5 is the floor (The Loop's was 3.0 before the shift).
def _lab(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    xyz = ((c[0] * .4124 + c[1] * .3576 + c[2] * .1805) / .95047, c[0] * .2126 + c[1] * .7152 + c[2] * .0722,
           (c[0] * .0193 + c[1] * .1192 + c[2] * .9505) / 1.08883)
    f = [t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116 for t in xyz]
    return 116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])


for sib in ("loop", "silence", "atwill"):
    st = ast.parse((Path(__file__).resolve().parents[1] / f"{sib}-v1/skin.py").read_text())
    other = next(ast.literal_eval(a.value) for a in st.body if isinstance(a, ast.Assign)
                 for t in a.targets if isinstance(t, ast.Name) and t.id == "LIGHT")["bg"]
    de = sum((x - y) ** 2 for x, y in zip(_lab(LIGHT["bg"]), _lab(other))) ** .5
    fail = de < 5; bad += fail; n += 1
    print(f"{'light paper apart from ' + sib:52} {LIGHT['bg']} vs {other}: dE {de:5.1f} (need 5){'  FAIL' if fail else ''}")

print(f"CHECKED: {n}  FAILURES: {bad}")
sys.exit(1 if bad else 0)
