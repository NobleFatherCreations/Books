#!/usr/bin/env bash
# One repeatable homepage build (sites.json hub.buildCommand chain), then put back every hub file that is not the homepage.
#   build_home.py        design/hub-v18/* -> hub/catalogue-redesign.html (+ hub/media/v18/*, hub/f/*)
#   build_site.py        SEO head, about, topics, llms.txt, sitemap (we only keep the homepage's head)
#   visit-counter.py     the Cloudflare beacon on the homepage
# Afterwards `git status --porcelain -- hub/` must list only hub/catalogue-redesign.html and the homepage's own media.
set -euo pipefail
cd "$(dirname "$0")/../.."
python3 scripts/seo/build_home.py
python3 scripts/seo/build_site.py >/dev/null
python3 scripts/visit-counter.py hub/catalogue-redesign.html >/dev/null
# 1. tracked hub files the chain rewrote that are not the homepage: restore from origin/main (else HEAD)
REF=HEAD   # this branch carries the deployed hub files; origin/main is far behind live
git diff --name-only -- hub | { grep -vx 'hub/catalogue-redesign.html' || true; } | { grep -v -e '^hub/media/v18/' -e '^hub/h/' || true; } | while read -r f; do git checkout "$REF" -- "$f"; done
# the signature PNGs are re-encoded on every run (same pixels, new bytes): keep the committed ones
git checkout HEAD -- hub/media/v18/signature.png hub/media/v18/signature-ink.png 2>/dev/null || true
# 2. untracked hub files that are not the homepage's own media or fonts
git ls-files --others --exclude-standard -- hub | { grep -v -e '^hub/media/' -e '^hub/f/' -e '^hub/h/' || true; } | while read -r f; do rm -f -- "$f"; done
echo "pipeline done"; git status --porcelain -- hub/
