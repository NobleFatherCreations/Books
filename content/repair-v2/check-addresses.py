#!/usr/bin/env python3
"""Repair remake: prove every live address is kept. Run from the repo root: python3 content/repair-v2/check-addresses.py"""
import json, re, glob, hashlib
D = "content/repair-v2"
def blocks(files):
    b = {}
    for f in files:
        for p in re.split(r"(?m)^(?==== )", open(f).read()):
            if p.strip(): b[p.split("\n",1)[0][4:].strip()] = p.rstrip("\n")
    return b
old = blocks(sorted(glob.glob(f"{D}/v4-source/*.md")))
new = blocks(sorted(glob.glob(f"{D}/[0-9][0-9]-*.md")))
plan = json.load(open(f"{D}/plan.json")); routes = json.load(open(f"{D}/old_routes.json"))
ps = [c["slug"] for c in plan["chapters"]]
print("plan chapters", len(ps), "source blocks", len(new), "plan order == file order", ps == list(new))
miss = [s for s in routes["chapters"].values() if s not in ps]
print("old_routes chapters", len(routes["chapters"]), "missing from plan:", miss)
print("route targets", routes["routes"], "missing:", [v for v in routes["routes"].values() if v not in ps])
same = [s for s in old if old[s] == new.get(s)]
print("kept chapters byte-identical to v4 migration:", len(same), "of", len(old))
