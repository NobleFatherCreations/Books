#!/usr/bin/env python3
"""Record a deploy the moment it finishes.   python3 scripts/record-deploy.py <slug> <netlify-deploy-id> "<one-line summary>"

Netlify deploys here come from the CLI/MCP, not from git, so nothing records them unless we do.
This writes sites.json -> <slug>.lastDeploy {date, version, deployId, commit, branch}, refuses if the
working tree has uncommitted changes to the site's folder (live would not match any commit), then
re-runs live-status for that site so STATUS.md shows MATCH. Commit and push straight after.
"""
import datetime, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sh = lambda *a: subprocess.run(a, cwd=ROOT, capture_output=True, text=True).stdout.strip()
slug, dep, summary = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.loads((ROOT / "sites.json").read_text())
p = d["hub"] if slug == "hub" else next(x for x in d["projects"] if x.get("slug") == slug)
folder = p.get("localSource") or p.get("repoPath")
if sh("git", "status", "--porcelain", "--", folder):
    sys.exit(f"Uncommitted changes in {folder}: commit first, so the deploy matches a commit.")
p["lastDeploy"] = {"date": datetime.date.today().isoformat(), "version": p.get("version"), "deployId": dep,
                   "commit": sh("git", "rev-parse", "--short", "HEAD"), "branch": sh("git", "branch", "--show-current"),
                   "note": summary}
(ROOT / "sites.json").write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
subprocess.run([sys.executable, str(ROOT / "scripts/live-status.py"), "--only", slug], cwd=ROOT)
print("Recorded. Now: tick the fixed lines in docs/OPEN-ITEMS.md, commit and push.")
