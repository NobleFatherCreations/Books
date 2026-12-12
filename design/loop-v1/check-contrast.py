#!/usr/bin/env python3
"""WCAG contrast check for The Loop's skin: every text/background pair and every part ink, on both modes.

Reads LIGHT, DARK, ACC, LEAVE_HOVER and GLOW straight out of skin.py (no copied values), so a palette edit is checked
as written. Four papers per mode: the page, the panel (bar, rail, dock), the card (summary, decoder, try, sheet, call
list, cover safety line, On this page) and the glow (the still signal glow behind the title, at its brightest point).
Thresholds: 4.5:1 for all text (body, secondary, labels, links, part inks, buttons, the numbers on the safety page,
the paper-coloured label on a filled button); 3:1 for large text and for the edges a control needs to be seen (search
field, step-button outline, Leave against the bar, the try card's brass rule, the sheet's cut line, the checkbox tick).
Under glass (12 December 2026) adds the specimen tray: its fine hatch (--hatch) over the panel is decoration, but the
"It says" label and anything that could slip off its pill are checked on the hatch too. Stepped lists dim the
other steps to --fg2 (secondary text, checked on every paper). The stop mark's ring and the step buttons are part inks.
Hairlines (--line) are decoration and not held to 3:1: every ruled thing also has a label or a heading.
Also checks that the 13 part inks can be told apart (CIE76 delta-E >= 10 between any two, >= 15 between neighbours),
reported as a failure like any other. Exit 1 on any failure.
"""
import ast
import math
import sys
from pathlib import Path

tree = ast.parse(Path(__file__).with_name("skin.py").read_text())
V = {t.id: ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
     for t in n.targets if isinstance(t, ast.Name) and t.id in ("LIGHT", "DARK", "ACC", "LEAVE_HOVER", "GLOW")}
LIGHT, DARK, ACC, LEAVE_HOVER, GLOW = V["LIGHT"], V["DARK"], V["ACC"], V["LEAVE_HOVER"], V["GLOW"]
ORDER = ["start", "i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "back"]
assert list(ACC) == ORDER, f"ACC must list the 13 parts in book order: {list(ACC)}"


def rgb(h):
    h = h.lstrip("#"); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def lin(c):
    c = c / 255; return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4


def lum(h):
    r, g, b = (lin(x) for x in rgb(h)); return .2126 * r + .7152 * g + .0722 * b


def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + .05) / (lb + .05)


def blend(base, over, alpha):
    return "#" + "".join(f"{round(x + (y - x) * alpha):02x}" for x, y in zip(rgb(base), rgb(over)))


def lab(h):
    r, g, b = (lin(x) for x in rgb(h))
    X = (r * .4124 + g * .3576 + b * .1805) / .95047; Y = r * .2126 + g * .7152 + b * .0722; Z = (r * .0193 + g * .1192 + b * .9505) / 1.08883
    f = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116  # noqa: E731
    return (116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z)))


bad = n = 0


def check(what, fg, bg, need=4.5):
    global bad, n
    r = cr(fg, bg); fail = r < need; bad += fail; n += 1
    print(f"{what:58} {fg} on {bg}: {r:5.2f} (need {need}){'  FAIL' if fail else ''}")


def apart(what, a, b, need):
    global bad, n
    d = math.dist(lab(a), lab(b)); fail = d < need; bad += fail; n += 1
    if fail or need >= 15:
        print(f"{what:58} {a} vs {b}: delta-E {d:5.1f} (need {need}){'  FAIL' if fail else ''}")


for mode, P, i in (("light", LIGHT, 0), ("dark", DARK, 1)):
    glow = blend(P["bg"], *GLOW[mode])
    papers = {"page": P["bg"], "panel": P["panel"], "card": P["card"], "glow": glow}
    for pn, bg in papers.items():
        check(f"{mode} body text on {pn}", P["fg"], bg)
        check(f"{mode} secondary text on {pn}", P["fg2"], bg)
        check(f"{mode} safety ink (call-now, cover safety links) on {pn}", P["warm"], bg)
        check(f"{mode} brass label (Try this) on {pn}", P["brassink"], bg)
        for pid, inks in ACC.items():
            check(f"{mode} part {pid} ink on {pn}", inks[i], bg)
        check(f"{mode} search field / sheet edge on {pn}", P["fg2"], bg, 3)
        check(f"{mode} try card brass rule on {pn}", P["brass"], bg, 3)
        check(f"{mode} large title on {pn}", P["fg"], bg, 3)
    check(f"{mode} specimen label on the tray hatch", P["fg2"], P["hatch"])
    check(f"{mode} body text on the tray hatch", P["fg"], P["hatch"])
    check(f"{mode} the app's words on the slip (card)", P["fg"], P["card"])
    check(f"{mode} described slip (secondary on card)", P["fg2"], P["card"])
    check(f"{mode} call tile edge (safety ink on card)", P["warm"], P["card"], 3)
    check(f"{mode} step button edge, disabled (secondary on page)", P["fg2"], P["bg"], 3)
    for pid, inks in ACC.items():                       # step / stop button hover: paper-coloured label on the part ink
        check(f"{mode} part {pid} hover label (paper on ink)", P["bg"], inks[i])
    check(f"{mode} white on Leave", "#ffffff", P["leave"])
    check(f"{mode} white on Leave hover", "#ffffff", LEAVE_HOVER)
    check(f"{mode} Leave edge on the bar (panel)", P["leave"], P["panel"], 3)
    check(f"{mode} pressed toggle (paper on ink)", P["bg"], P["fg"])
    check(f"{mode} search button (paper on ink)", P["bg"], P["fg"])
    if mode == "light":
        check("light checkbox tick (white on ink, palest part)", "#ffffff", max((v[0] for v in ACC.values()), key=lum), 3)
    else:
        check("dark checkbox tick (paper on ink, darkest part)", P["bg"], min((v[1] for v in ACC.values()), key=lum), 3)
    inks = [ACC[k][i] for k in ORDER]
    for a in range(len(ORDER)):
        for b in range(a + 1, len(ORDER)):
            apart(f"{mode} parts {ORDER[a]} and {ORDER[b]} told apart", inks[a], inks[b], 15 if b == a + 1 else 10)
    apart(f"{mode} safety ink apart from every part ink", P["warm"], min(inks, key=lambda x: math.dist(lab(x), lab(P["warm"]))), 15)

print(f"CHECKED: {n}  FAILURES: {bad}")
sys.exit(1 if bad else 0)
