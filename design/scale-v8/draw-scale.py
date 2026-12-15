"""Draw the wood-engraved balance for comp-final as an SVG fragment.

White-line engraving: solid ink masses with paper-coloured burin lines cut into them,
lines wider where light falls (left), finer into the shadow (right). Heavy enough to
stand next to Ultra. Output: design/scale-v8/scale-engraved.svg.txt (pasted into the page).
Coordinates: viewBox 0 0 640 420, pivot at (320,132).
"""
import math
from pathlib import Path

P = (320, 132)
L = 226  # half beam
out = []
A = out.append


def lines_in(clip_id, x0, x1, y0, y1, step, w0, w1, vertical=True):
    """Parallel burin lines clipped to a shape; width ramps w0 (left/top) -> w1."""
    g = [f'<g clip-path="url(#{clip_id})">']
    n = int((x1 - x0) / step) if vertical else int((y1 - y0) / step)
    for i in range(n + 1):
        t = i / max(1, n)
        w = w0 + (w1 - w0) * t
        if w <= 0.15:
            continue
        if vertical:
            x = x0 + i * step
            g.append(f'<path d="M{x:.1f} {y0}V{y1}" class="w" stroke-width="{w:.2f}"/>')
        else:
            y = y0 + i * step
            g.append(f'<path d="M{x0} {y:.1f}H{x1}" class="w" stroke-width="{w:.2f}"/>')
    g.append("</g>")
    return "".join(g)


defs = []
D = defs.append

# ---------- stand (fixed) ----------
# plinth steps
# Round 5: the steps are narrowed so the sunk pan at entry 7 (and the left pan at entry 1) clears the plinth by 8 px or more
steps = [(242, 398, 342, 358), (217, 423, 358, 378), (192, 448, 378, 402)]
stand = []
S = stand.append
for i, (x0, x1, y0, y1) in enumerate(steps):
    cid = f"cs{i}"
    D(f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"/></clipPath>')
    S(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" class="k"/>')
    S(lines_in(cid, x0, x1, y0 + 4, y1, 4.2, 2.2, 0.5, vertical=False))
    S(f'<path d="M{x0} {y0+1.5}H{x1}" class="w" stroke-width="2.2"/>')
# column with flutes
col = "M302 150 L338 150 L344 342 L296 342Z"
D(f'<clipPath id="ccol"><path d="{col}"/></clipPath>')
S(f'<path d="{col}" class="k"/>')
S(lines_in("ccol", 300, 342, 150, 342, 5.2, 3.0, 0.3))
# collar rings
for y in (176, 300, 318):
    S(f'<rect x="290" y="{y}" width="60" height="10" rx="2" class="k"/><path d="M293 {y+3}H346" class="w" stroke-width="1.8"/>')
# capital and fork holding the knife edge
S('<path d="M284 138 L356 138 L346 154 L294 154Z" class="k"/><path d="M290 142H350" class="w" stroke-width="2"/>')
S('<path d="M296 138 L300 108 L310 108 L310 138Z M344 138 L340 108 L330 108 L330 138Z" class="k"/>')
S('<path d="M302 112V134M338 112V134" class="w" stroke-width="1.6"/>')
# index arc (fixed): engraved plate with seven notches
R0, R1 = 66, 92
def pol(r, a):
    a = math.radians(a)
    return P[0] + r * math.sin(a), P[1] - r * math.cos(a)
a0, a1 = -34, 34
x0, y0 = pol(R1, a0); x1, y1 = pol(R1, a1); x2, y2 = pol(R0, a1); x3, y3 = pol(R0, a0)
arc = f"M{x0:.1f} {y0:.1f} A{R1} {R1} 0 0 1 {x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} A{R0} {R0} 0 0 0 {x3:.1f} {y3:.1f}Z"
S(f'<path d="{arc}" class="k"/>')
ax, ay = pol(R1 - 6, a0); bx, by = pol(R1 - 6, a1)
S(f'<path d="M{ax:.1f} {ay:.1f} A{R1-6} {R1-6} 0 0 1 {bx:.1f} {by:.1f}" class="w" stroke-width="1.6" fill="none"/>')
for i in range(7):
    ang = -3 + i * 3.0
    px0, py0 = pol(R0 + 4, ang * 1.0); px1, py1 = pol(R1 - 9, ang)
    S(f'<path d="M{px0:.1f} {py0:.1f}L{px1:.1f} {py1:.1f}" class="w notch" data-i="{i}" stroke-width="2.4"/>')
for ang in (-30, -20, -10, 0):
    px0, py0 = pol(R0 + 4, ang); px1, py1 = pol(R0 + 14, ang)
    S(f'<path d="M{px0:.1f} {py0:.1f}L{px1:.1f} {py1:.1f}" class="w" stroke-width="1.4"/>')

# ---------- beam (rotates) ----------
beam = []
B = beam.append
bp = f"M{P[0]-L} {P[1]-5} Q{P[0]} {P[1]-16} {P[0]+L} {P[1]-5} L{P[0]+L} {P[1]+5} Q{P[0]} {P[1]+22} {P[0]-L} {P[1]+5}Z"
D(f'<clipPath id="cbeam"><path d="{bp}"/></clipPath>')
B(f'<path d="{bp}" class="k"/>')
B(f'<path d="M{P[0]-L+10} {P[1]-3} Q{P[0]} {P[1]-12} {P[0]+L-10} {P[1]-3}" class="w" stroke-width="2.4" fill="none"/>')
# cross hatch cut into the underside
B('<g clip-path="url(#cbeam)">' + "".join(
    f'<path d="M{x} {P[1]+3}l6 14" class="w" stroke-width="1.3"/>' for x in range(P[0] - L + 14, P[0] + L - 10, 9)) + "</g>")
# needle up to the arc
B(f'<path d="M{P[0]-5} {P[1]} L{P[0]} {P[1]-R1+2} L{P[0]+5} {P[1]}Z" class="k"/>')
B(f'<path d="M{P[0]} {P[1]-8}V{P[1]-R0}" class="w" stroke-width="1.2"/>')
# boss and knife edge
B(f'<circle cx="{P[0]}" cy="{P[1]}" r="15" class="k"/><circle cx="{P[0]}" cy="{P[1]}" r="10" class="w" fill="none" stroke-width="2"/><path d="M{P[0]-6} {P[1]+4}L{P[0]} {P[1]-6}L{P[0]+6} {P[1]+4}Z" class="wf"/>')
for s in (-1, 1):
    ex = P[0] + s * (L - 4)
    B(f'<circle cx="{ex}" cy="{P[1]}" r="10" class="k"/><circle cx="{ex}" cy="{P[1]}" r="4.5" class="wf"/>')


# ---------- hangers (stay plumb) ----------
def hanger(side, content):
    h = []
    H = h.append
    # hook
    H('<path d="M0 0 q9 6 0 16 q-8 5 0 12" class="ks" stroke-width="4.5" fill="none"/>')
    # chains to the rim, drawn as heavy links
    for dx in (-64, 0, 64):
        if dx == 0:
            continue
        H(f'<path d="M0 28 L{dx} 196" class="chain" />')
    H('<path d="M0 28 L0 186" class="chain"/>')
    H(content)
    # the bowl: rim ellipse, deep dish, white-line modelling
    cid = f"cpan{side}"
    bowl = "M-80 198 C-76 246 -34 262 0 262 C34 262 76 246 80 198Z"
    D(f'<clipPath id="{cid}"><path d="{bowl}"/></clipPath>')
    H(f'<path d="{bowl}" class="k"/>')
    arcs = ""
    for i in range(1, 8):
        yb = 262 - i * 7.5
        wl = max(0.5, 3.0 - i * 0.3)
        arcs += f'<path d="M-82 {204+i} C-78 {yb-12:.1f} -36 {yb:.1f} 0 {yb:.1f}" class="w" stroke-width="{wl:.2f}" fill="none"/>'
        arcs += f'<path d="M0 {yb:.1f} C36 {yb:.1f} 78 {yb-12:.1f} 82 {204+i}" class="w" stroke-width="{wl*0.32:.2f}" fill="none"/>'
    H(f'<g clip-path="url(#{cid})">{arcs}</g>')
    H('<ellipse cx="0" cy="198" rx="80" ry="9" class="k"/><ellipse cx="0" cy="197" rx="74" ry="5" class="w" fill="none" stroke-width="1.6"/>')
    H('<path d="M-14 262 h28 l6 10 h-40z" class="k"/>')
    return "".join(h)


# Round 4: crisp cut-outs from the 4K cover (pan-cut.py). The heart cools to ash and shrinks one step per entry,
# the evidence grows: two stacked images crossfade, a group scales from the pan's lip (set in the page script)
heart = ('<g class="heart-g"><image class="pan-img heart-hot" href="assets/comp/pan-heart.webp" x="-44" y="84" width="88" height="114" preserveAspectRatio="xMidYMax meet"/>'
         '<image class="pan-img heart-ash" href="assets/comp/pan-heart-ash.webp" x="-44" y="84" width="88" height="114" preserveAspectRatio="xMidYMax meet" opacity="0"/></g>')
evid = ('<g class="ev-g"><image class="pan-img" href="assets/comp/pan-evidence.webp" x="-86" y="76" width="172" height="124" preserveAspectRatio="xMidYMax meet"/></g>'
        '<g class="slips">' + "".join(
            f'<g class="slip"><g transform="translate({x} {y}) rotate({r})"><rect x="-17" y="-6" width="34" height="12" class="slip-p"/><path d="M-12 -1.5h22M-12 2.5h15" class="ks" stroke-width="1.3"/></g></g>'
            for x, y, r in ((-42, 190, -8), (-10, 192, 5), (24, 190, -4), (50, 188, 9), (-26, 182, 12), (10, 180, -10))) + "</g>")

HL = hanger("l", heart)
HR = hanger("r", evid)
svg = (
    '<svg class="scale-svg" viewBox="14 40 612 430" preserveAspectRatio="xMidYMax meet" role="img" aria-label="A wood-engraved balance. The left pan holds a burning heart, what it felt like. The right pan holds letters, a phone, a photograph and a magnifier, the evidence. At each position the beam tips one notch further, the heart cools, and the evidence pan fills.">'
    '<defs>' + "".join(defs) + '</defs>'
    '<g class="stand">' + "".join(stand) + '</g>'
    f'<g class="hang-l" transform="translate({P[0]-L+4} {P[1]})">' + HL + '</g>'
    f'<g class="hang-r" transform="translate({P[0]+L-4} {P[1]})">' + HR + '</g>'
    '<g class="beam">' + "".join(beam) + '</g>'
    '</svg>'
)
Path(__file__).with_name("scale-engraved.svg.txt").write_text(svg)
print(len(svg))
