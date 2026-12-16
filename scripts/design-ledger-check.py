#!/usr/bin/env python3
"""Fail a book design that skipped a required skill pass or left an aspect generic.

Usage: python3 scripts/design-ledger-check.py design/<book>-v<N>
Rules: docs/design/SKILL-PASSES.md.
"""
import re
import sys
from pathlib import Path

REQUIRED = [
    "design-director", "impeccable (shape)", "frontend-design", "taste-skill", "refactoring-ui",
    "cognitive-design", "ux-heuristics", "web-design-guidelines", "emil-design-eng", "apple-design",
    "find-animation-opportunities", "improve-animations", "impeccable (critique)",
    "better-accessibility", "web-perf", "copy-editing", "no-ai-slop", "impeccable (overdrive)", "ui-ux-pro-max"]
MAY_BE_NA = {"copy-editing", "no-ai-slop"}
ASPECTS = [
    "Display face", "Reading face", "Headings", "Section containers", "Links", "Buttons",
    "List markers", "Focus ring", "Selection", "Icons", "Progress bar", "Quote / callout",
    "Examples / scenes", "Tables", "Search field", "Footer", "Drop cap / first line",
    "Paper / ground", "Cover moment", "Motion", "Dark theme", "Discreet / print",
]
GENERIC = re.compile(r"\b(inter|public sans|roboto|open sans|newsreader|source serif|ibm plex sans|"
                     r"hanken grotesk|system-ui|arial|helvetica|georgia|lato|montserrat|poppins)\b", re.I)


def section(text, title):
    m = re.search(r"^## " + re.escape(title) + r"\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def rows(block):
    out = {}
    for line in block.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and not set(cells[0]) <= set("-: ") and cells[0].lower() not in ("skill", "aspect"):
            out[cells[0].strip("`").lower()] = cells[1:]
    return out


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    d = Path(sys.argv[1])
    fails = []
    state = d / "DESIGN-STATE.md"
    if not (d / "REGRESSIONS.md").exists():
        fails.append("REGRESSIONS.md missing")
    text = state.read_text() if state.exists() else ""
    if not text:
        fails.append("DESIGN-STATE.md missing")

    led = section(text, "Skill ledger")
    if led is None:
        fails.append("no '## Skill ledger' section in DESIGN-STATE.md")
    else:
        r = rows(led)
        for s in REQUIRED:
            cells = r.get(s.lower())
            if not cells:
                fails.append(f"skill not run / not recorded: {s}")
                continue
            body = " ".join(cells[1:]).strip()
            if body.lower().startswith("n/a"):
                if s not in MAY_BE_NA:
                    fails.append(f"{s} cannot be n/a")
                elif len(body) < 25:
                    fails.append(f"{s} n/a needs a reason")
            elif len(body) < 30 or re.fullmatch(r"(ran|passed|ok|done)[ .,a-z]*", body.lower()):
                fails.append(f"{s}: row must name the idea and what changed, not just that it ran")

    asp = section(text, "Every aspect")
    if asp is None:
        fails.append("no '## Every aspect' section in DESIGN-STATE.md")
    else:
        r = rows(asp)
        for a in ASPECTS:
            cells = r.get(a.lower())
            if not cells or not cells[-1] or cells[-1].lower() in ("default", "browser default", "-", "tbd"):
                fails.append(f"aspect left generic or blank: {a}")

    skin = d / "skin.py"
    if skin.exists():
        faces = re.findall(r"^# FACE \w+ = (.+)$", skin.read_text(), re.M)
        if not faces:
            fails.append("skin.py has no '# FACE <role> = <family>' lines")
        for f in faces:
            fam = f.split("(")[0].split(":")[0]
            if GENERIC.search(fam):
                fails.append(f"generic face in skin.py: {fam.strip()}")

    for f in fails:
        print("FAIL:", f)
    print("LEDGER CHECK", "PASS" if not fails else f"FAIL ({len(fails)})")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
