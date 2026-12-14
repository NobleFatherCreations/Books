#!/usr/bin/env bash
# Promote a finished v5 remake into the folder that deploys.
#
#   bash scripts/book/promote.sh <atwill|silence|slowtake|loop>
#
# Why: sites.json, the deploy, the live checks and the homepage builder all read library/<slug>. Until this runs, that
# folder is still the OLD v4 book and the v5 build sits in library/_undeployed/<slug>-v5, so a deploy would ship v4.
# What it does: points the book's build output at library/<slug>, replaces the v4 folder with the v5 build (v4 stays in
# git history; its old addresses are kept as redirect pages by the build), rebuilds there, adds the beacon, removes the
# _undeployed copy, and runs the release check. Then: commit, rebuild the homepage (llms.txt, sitemap), deploy.
# Run it only after the book's design is picked and its build passes. Safe to re-run.
set -euo pipefail
cd "$(dirname "$0")/../.."
slug="${1:-}"
case "$slug" in atwill|silence|slowtake|loop|repair) ;; *) echo "usage: promote.sh <atwill|silence|slowtake|loop|repair>"; exit 2;; esac
src="library/_undeployed/$slug-v5"; dst="library/$slug"; cfg="content/$slug-v2/book.json"

if [ -d "$src" ]; then
  rm -rf "$dst" && mkdir -p "$dst" && cp -a "$src/." "$dst/"
fi
python3 - "$cfg" "$slug" <<'EOF'
import re, sys
p, slug = sys.argv[1], sys.argv[2]
t = open(p).read()
n = re.sub(r'("out"\s*:\s*")library/_undeployed/[a-z]+-v5(")', r'\1library/' + slug + r'\2', t)
if n != t:
    open(p, "w").write(n); print(f"{p}: build output now library/{slug}")
elif f'"library/{slug}"' in t:
    print(f"{p}: already promoted")
else:
    sys.exit(f"{p}: no build output line found")
EOF
python3 scripts/book/build_book.py "$slug"
python3 scripts/visit-counter.py "$dst" | tail -1
[ -d "$src" ] && git rm -rq "$src" 2>/dev/null || rm -rf "$src"
python3 scripts/release-check.py "$slug" || true
echo
echo "Promoted $slug. Next: commit; rebuild the homepage (sites.json hub buildCommand) so llms.txt and the sitemap list v5;"
echo "set the version (v5) and changelog in sites.json and the book's Updates; then the deploy-site skill."
