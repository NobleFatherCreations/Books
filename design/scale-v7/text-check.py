#!/usr/bin/env python3
"""Frozen-text guard for the v7 core. The book text must be unchanged; only interface strings (STRINGS in build_scale_v2.py) may differ.

  python3 design/scale-v7/text-check.py [built_dir] [frozen_snapshot.json]
  python3 design/scale-v7/text-check.py --make-baseline <dir_built_with_SKIN=b>   (rewrites design/scale-v7/text-baseline-skin-b.json: the blocks of the current live design)

1. Runs scripts/book/text-diff.py check (whole-page text, as the other books do) and prints its summary.
   Whole-page text legitimately differs, because the interface around the text changed (rail, sheets, opener, footer).
2. Then the real test: for every page, collect the text of each block element (p, li, h1-h4, td, th, summary, blockquote, dt, dd, figcaption)
   outside the interface chrome. Every block of the frozen page must still be present word for word in the built page (nothing lost, nothing reworded),
   and every block that is new must be one of the declared interface strings. Exit 1 on any lost or unexplained block.
"""
import json, re, subprocess, sys
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
D = Path(ARGS[0]) if ARGS else ROOT / "library/scale"
SNAP = Path(ARGS[1]) if len(ARGS) > 1 else ROOT / "design/scale-v5/text-frozen-v5.1.json"
BASE_B = ROOT / "design/scale-v7/text-baseline-skin-b.json"   # blocks of the live default build (SKIN=b) before the core, incl. the v5.2 cover sections

sys.path.insert(0, str(ROOT / "scripts/seo"))
import os
os.environ["SKIN"] = "core"
import importlib.util
spec = importlib.util.spec_from_file_location("b", ROOT / "scripts/seo/build_scale_v2.py"); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
ST = B.STRINGS
declared = set()
for v in ST.values():
    for x in (v if isinstance(v, list) else [v]):
        declared.add(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x)).strip())

declared |= set(B.POS) | {"rude abusive"}   # the seven position names (the dial's labels) and the two end captions
BLOCKS = ["p", "li", "h1", "h2", "h3", "h4", "td", "th", "summary", "blockquote", "dt", "dd", "figcaption", "label", "button", "legend"]
CHROME = ["script", "style", "nav.rail", "div.sheet", "div.scrim", "#nf-chrome", "header.bar", "nav.dock", "nav.rail", "header.bar", ".prog", "div.hrow", ".skip"]


def blocks(h, core):
    s = BeautifulSoup(h, "html.parser")
    for sel in CHROME:
        for e in s.select(sel):
            e.decompose()
    out = []
    for e in s.find_all(BLOCKS):
        if e.find(BLOCKS):
            continue
        t = re.sub(r"\s+", " ", e.get_text(" ")).replace(" ,", ",").replace(" .", ".").strip()
        t = re.sub(r"\s+([.,;:!?)’])", r"\1", t)
        t = re.sub(r"([(‘])\s+", r"\1", t)
        if t:
            out.append(t)
    return out


# interface lines of the old shell that the core replaces on purpose (owner decision: orientation line 'Movement 4 of 6 · chapter 12 of 14', discreet moves to Display)
OLD_UI = r"(Movement [IVX]+: .*, chapter \d+ of \d+|Discreet mode|Full read|Just the steps|On this page|Leave|Search|Help|Contents|(?i:movement) [IVX]+ .*|In danger right now\? Stop weighing and get safe\. When weighing stops\. The Leave button at the top clears this page instantly\.)"


def norm(t):
    # Narrow, deliberate relaxation (owner-requested British date order, part 2 step 0): only the build-time review date in the byline compares as DATE, so
    # '30 November 2026' (core) equals 'November 30, 2026' (the SKIN=b baseline). No book sentence is touched by this rule.
    t = re.sub(r"(Last reviewed) (?:\d{1,2} [A-Z][a-z]+ \d{4}|[A-Z][a-z]+ \d{1,2}, \d{4})", r"\1 DATE", t)
    return re.sub(r"[\s⁣]+", "", t)


if "--make-baseline" in sys.argv:
    out = {f.name: blocks(f.read_text(encoding="utf-8"), False) for f in sorted(D.glob("*.html"))}
    BASE_B.write_text(json.dumps(out, ensure_ascii=False)); print(f"baseline saved: {len(out)} pages"); sys.exit(0)

r = subprocess.run([sys.executable, str(ROOT / "scripts/book/text-diff.py"), "check", str(D), str(SNAP)], capture_output=True, text=True)
print("[1] scripts/book/text-diff.py check against the frozen v5.1 snapshot (whole-page text; differs because the interface around the text changed):")
print("   ", r.stdout.splitlines()[0] if r.stdout else r.stderr[:200])

UI_OK = re.compile(r"(Movement \d of \d \u00b7 chapter \d+ of \d+|\d+ chapters|Show \d more.*|\d+|\d+ KB.*|(?i:movement) [IVX]+ .*|This page weighs .*|Literata \d+ KB, Bricolage Grotesque \d+ KB|Ultra, Crimson Pro, UnifrakturMaguntia \d+ KB|\d{4}-\d\d-\d\d|inside this page|Begin|Contents|Begin Contents)")


def compare(label, old_by_page):
    lost_total = new_total = 0
    rep = []
    for name, old in sorted(old_by_page.items()):
        f = D / name
        if not f.exists():
            rep.append(f"{name}: page missing"); lost_total += 1; continue
        new = blocks(f.read_text(encoding="utf-8"), True)
        nn, on = {norm(x) for x in new}, {norm(x) for x in old}
        lost = [x for x in old if norm(x) not in nn and not re.fullmatch(OLD_UI, x)]
        added = [x for x in new if norm(x) not in on and x not in declared and not UI_OK.fullmatch(x)]
        lost_total += len(lost); new_total += len(added)
        if lost or added:
            rep.append(f"{name}: {len(lost)} lost, {len(added)} unexplained new")
            rep += [f"    LOST  {x[:130]}" for x in lost[:6]] + [f"    NEW   {x[:130]}" for x in added[:6]]
    print(f"[{label}] {len(old_by_page)} pages; blocks lost: {lost_total}; unexplained new blocks: {new_total}")
    print("\n".join(rep[:60]))
    return lost_total + new_total


bad = 0
snap = json.loads(SNAP.read_text())
bad += compare("2a block compare vs frozen v5.1 (cover sections added in v5.2 show as new here)", {k: blocks(v["html"], False) for k, v in snap.items()} )
bad_b = compare("2b block compare vs the live default build (the strict gate)", json.loads(BASE_B.read_text()))
sys.exit(1 if bad_b else 0)
