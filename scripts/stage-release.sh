#!/usr/bin/env bash
# Make the folder a deploy uploads: an exact copy of what is COMMITTED for one site, never the working folder.
#
#   bash scripts/stage-release.sh <slug>        # prints the staging folder; deploy from there
#
# Stops if the release check fails (a fix is missing, the build is uncommitted, or sites.json points at _undeployed).
# Also leaves out notes that must never be served (*.md, qa.js).
set -euo pipefail
cd "$(dirname "$0")/.."
slug="${1:?usage: stage-release.sh <slug>}"
python3 scripts/release-check.py "$slug"
dir=$(python3 -c "
import json,os,sys
d=json.load(open('sites.json')); s=sys.argv[1]
if s=='hub': print('hub'); sys.exit()
if s=='nfc': print('workshop/nfcguide'); sys.exit()
p=[x for x in d['projects'] if x['slug']==s][0]['repoPath'].split(' ')[0]
print(os.path.dirname(p) if p.endswith('.html') else p.rstrip('/'))" "$slug")
stage="${TMPDIR:-/tmp}/stage-$slug-$(git rev-parse --short HEAD)"
rm -rf "$stage"; mkdir -p "$stage"
if [ "$slug" = hub ]; then   # the homepage ships a file list, its page as index.html and its routing rules (homepage.md rule 1)
  files=$(python3 -c "import json;h=json.load(open('sites.json'))['hub'];print(' '.join(h['siteFiles']))")
  git archive HEAD $files hub/catalogue-redesign.html hub/catalogue-redesign._redirects | tar -x -C "$stage" --strip-components=1
  mv "$stage/catalogue-redesign.html" "$stage/index.html"; mv "$stage/catalogue-redesign._redirects" "$stage/_redirects"
  echo "commit $(git rev-parse --short HEAD) of the homepage staged at: $stage ($(find "$stage" -type f | wc -l) files)"; exit 0
fi
git archive HEAD "$dir" | tar -x -C "$stage" --strip-components="$(awk -F/ '{print NF}' <<<"$dir")"
find "$stage" \( -name '*.md' -o -name 'qa.js' \) -delete
find "$stage" -type d -name og-src -prune -exec rm -rf {} +   # share-image sources, never served
echo "commit $(git rev-parse --short HEAD) of $dir staged at: $stage ($(find "$stage" -type f | wc -l) files)"
