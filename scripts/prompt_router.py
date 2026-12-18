#!/usr/bin/env python3
"""UserPromptSubmit hook: when the owner names a book or asks to deploy/design/fix, add a SHORT routing card
(≤ ~1 KB) so Claude goes straight to the right files instead of reading big docs. Prints nothing otherwise.
Input: hook JSON on stdin ({"prompt": "..."}). Never fails the prompt."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# slug -> (words that name it, OPEN-ITEMS heading start, how it is built, extra must-read)
SITES = {
    "scale": (r"weighing|\bscale\b", "### The Weighing", "SKIN=v8 python3 scripts/seo/build_scale_v2.py; gates design/scale-v7/text-check.py, design/scale-v8/book/check-v8.mjs", "docs/HANDOFF-WEIGHING-2026-11-24.md"),
    "longafter": (r"long after|longafter", "### The Long After", "scripts/longafter-pipeline.sh (source content/longafter-v2/)", "docs/HANDOFF-LONGAFTER-FINISH.md"),
    "silence": (r"\bsilence\b", "### The Silence", "python3 scripts/seo/build_jsbook.py", "REMAKE queued: docs/BOOK-FLOW-V4.md (no interim deploy)"),
    "repair": (r"\brepair\b", "### The Repair", "python3 scripts/seo/build_jsbook.py", ""),
    "atwill": (r"at will|atwill", "### At Will", "python3 scripts/seo/build_jsbook.py", "REMAKE queued: docs/BOOK-FLOW-V4.md (no interim deploy)"),
    "slowtake": (r"slow take|slowtake", "### The Slow Take", "python3 scripts/seo/build_jsbook.py", "REMAKE queued: docs/BOOK-FLOW-V4.md (no interim deploy)"),
    "loop": (r"\bthe loop\b|\bloop book\b|\bloop\b", "### The Loop", "python3 scripts/book/build_book.py loop (Loop refuses gamification/tracking: BOOKS.md)", "look rejected by owner 18 Dec 2026: redesign pending, skill `redesign`"),
    "fracture": (r"fracture", "### The Fracture", "see BOOKS.md (Fracture: no living people in titles/summaries)", ""),
    "fractal": (r"fractal", "### The Fractal", "see docs/FRACTAL-DIGEST.md", "docs/FRACTAL-DIGEST.md, content/fractal2/design/FAILURE-LOG.md"),
    "faith": (r"sacred divide|\bfaith\b", "### The Sacred Divide", "see BOOKS.md", ""),
    "feminine": (r"feminine", "### The Sovereign Divine Feminine", "see BOOKS.md", ""),
    "children": (r"playground|children", "### Playground Protectors", "see BOOKS.md (wants gamification)", ""),
    "festival": (r"festie bible|festival", "### The Festie Bible", "python3 scripts/festie-build.py", ""),
    "wook": (r"festie codex|\bcodex\b|\bwook\b", "### The Festie Codex", "see BOOKS.md", ""),
    "playbook": (r"decoder|playbook", "### The Pattern Decoder", "python3 design/build-decoder-v15.py; node scripts/decoder-verify.js", "docs/DECODER-V21-PLAN.md"),
    "shadowroot": (r"\broot\b|shadowroot", "### The Root", "python3 scripts/build-root-sitemap.py", ""),
    "music": (r"listening room|\bmusic\b", "### The Listening Room", "python3 scripts/build-music.py", ""),
    "hub": (r"homepage|home page|\bhub\b", "### Homepage", "scripts/seo/build_hub.py then build_site.py (rules: .claude/rules/homepage.md; deploy only on 'deploy the homepage')", ""),
    "portals": (r"portals?|\bshop\b", "### Portals", "", ""),
    "nfc": (r"\bnfc\b", "### NFC guide", "assets must be inlined (scripts/nfcguide-inline.py)", ""),
    "seals": (r"seals?|\bpress\b", "### Seals", "", ""),
}
INTENTS = [
    (r"\bdeploy|go live|make (it )?live|ship\b", "DEPLOY: use skill `deploy-site` (lineage check → build → verify → deploy only the named site → record-deploy.py → version/changelog). Owner's words 'deploy <site>' are required."),
    (r"design|redesign|restyle|remake|overhaul|layout|look|animation|visual", "DESIGN: run skill `redesign` (binding). Nothing past the hero directions is built before the owner picks from pictures; at a HUMAN GATE end your turn."),
    (r"credit|coined|source|citation", "CREDITS: `python3 scripts/lib_query.py --concept <term>`; register content/decoder-v20/attributions.tsv; scan scripts/credit-scan.py."),
    (r"what'?s live|is it live|live version|stale|up to date", "LIVE STATE: only docs/STATUS.md (refreshed at session start by scripts/live-status.py)."),
    (r"where|find|which (book|page|file)|mention", "FIND: `python3 scripts/lib_query.py \"<words>\"` (--where, --concept, --edit for file:line)."),
]


def open_items(head):
    t = (ROOT / "docs/OPEN-ITEMS.md").read_text(encoding="utf-8")
    i = t.find("\n" + head)
    if i < 0:
        return 0, ""
    j = t.find("\n### ", i + 5); k = t.find("\n## ", i + 5)
    end = min(x for x in (j, k, len(t)) if x > 0)
    sec = t[i:end]
    return sec.count("- [ ]"), t[:i].count("\n") + 2


def live(slug):
    try:
        for s in json.loads((ROOT / "status/live-status.json").read_text())["sites"]:
            if s["slug"] == slug:
                return f"{s['state']} (ledger {s.get('ledgerVersion')}, {len(s.get('pagesDiffer') or [])} page(s) differ)"
    except Exception:
        pass
    return "see docs/STATUS.md"


def main():
    try:
        p = json.load(sys.stdin).get("prompt", "")
    except Exception:
        return
    low = p.lower()
    out = []
    for slug, (rx, head, build, extra) in SITES.items():
        if re.search(rx, low):
            n, line = open_items(head)
            out.append(f"- {slug}: live={live(slug)}; open items={n} at docs/OPEN-ITEMS.md:{line}; build: {build or 'see docs/handoff-2026-12-08/04-REFERENCES.md'}"
                       + (f"; read first: {extra}" if extra else ""))
        if len(out) >= 4:
            break
    for rx, msg in INTENTS:
        if re.search(rx, low):
            out.append("- " + msg)
    if out:
        print("[router] Context for this request (read the named lines/files, not whole docs):\n" + "\n".join(out[:7]))


if __name__ == "__main__":
    main()
