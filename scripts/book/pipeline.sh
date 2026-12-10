#!/usr/bin/env bash
# Any Book Flow v4 book: one command from edited Markdown to a checked build (docs/BOOK-FLOW-V4.md section 3, Step 0).
# Generalised from scripts/longafter-pipeline.sh and scripts/scale-pipeline.sh. Stops at the first failing gate.
#
#   bash scripts/book/pipeline.sh --book <slug>          every stage
#   bash scripts/book/pipeline.sh --book <slug> --fast   no browser stage
#
# Stages
#   1 content    the book's own audit, if book.json names one (build.content_audit); voice-check on every source file
#   1a manifest  scripts/manifest-check.py --book <slug>   counts and titles agree with site_manifest.json
#   1b reports   readability, meso, taxonomy (not gates: the numbers the owner sees)
#   2 build      scripts/book/build_book.py <slug>          content/<slug>-v2 + the book's skin -> library/<slug>
#   3 beacon     scripts/visit-counter.py --all           Cloudflare beacon on every page (owner rule; redirect stubs skipped)
#   4 SEO        verify_seo.py <slug>; decoder-relink --check
#   5 seal menu  scripts/audit-seal-nav.py                  every page lists every book
#   6 credits    scripts/credit-scan.py --book <slug> --gate   no Tier A term left uncredited
#   7 browser    shoot.js (375 + 1440, errors, overflow, stuck content, reduced motion) + a11y.js (axe) + perf.js;
#                skipped, with a note, where no browser is installed (cloud sessions without Chromium)
# Nothing here deploys. Deploys happen only on the owner's words "deploy <book>".
set -euo pipefail
cd "$(dirname "$0")/../.."
SLUG=""; FAST=0
while [[ $# -gt 0 ]]; do case "$1" in --book) SLUG="$2"; shift 2;; --fast) FAST=1; shift;; *) echo "unknown: $1"; exit 2;; esac; done
[[ -n "$SLUG" ]] || { echo "usage: pipeline.sh --book <slug> [--fast]"; exit 2; }
SRC="content/$SLUG-v2"; [[ -f "$SRC/book.json" ]] || { echo "no $SRC/book.json"; exit 2; }
OUT="${TMPDIR:-/tmp}/$SLUG-pipeline"; mkdir -p "$OUT"
step() { printf '\n== %s\n' "$1"; }
cfg() { python3 -c "import json,sys; d=json.load(open('$SRC/book.json')); v=d.get('build',{}).get('$1'); print(v if v else '')"; }

step "1 content"
AUDIT="$(cfg content_audit)"
if [[ -n "$AUDIT" ]]; then eval "$AUDIT" | tail -3; else echo "no book-specific content audit named in book.json (build.content_audit)"; fi
if [[ "$(cfg voice_check)" == "True" ]]; then
  for f in "$SRC"/[0-9][0-9]-*.md; do python3 scripts/book/voice-check.py "$f" | tail -1; done
fi
step "1a manifest";  python3 scripts/manifest-check.py --book "$SLUG" || { echo "a page disagrees with site_manifest.json"; exit 1; }
step "1b reports (not a gate)"; for r in readability meso taxonomy; do python3 scripts/book/$r.py --book "$SLUG" | tail -2; done
step "2 build";      python3 scripts/book/build_book.py "$SLUG"
# (no nf-catalogue-sweep here: it rewrites every book's files; the seal-menu stage below checks this book's menu)
step "3 beacon";     python3 scripts/visit-counter.py --all | tail -1   # --all skips redirect stubs
step "4 SEO"
BUILD_OUT="$(cfg out)"
if [[ -n "$BUILD_OUT" ]]; then   # a remake builds to its own folder (book.json build.out): check that build, not the live copy
  python3 -c "
import sys,pathlib; sys.path.insert(0,'scripts/seo'); import verify_seo as v
p,s=v.check_book('$SLUG', pathlib.Path('$BUILD_OUT').resolve())
print(f'== $SLUG ($BUILD_OUT): {len(s)} pages'); [print('  x',x) for x in p]; print('  all findability checks pass' if not p else ''); sys.exit(1 if p else 0)"
else python3 scripts/seo/verify_seo.py "$SLUG" | tail -2; fi
python3 scripts/decoder-relink.py --check || { echo "book links point at old Decoder addresses: run python3 scripts/decoder-relink.py"; exit 1; }
step "5 seal menu";  python3 scripts/audit-seal-nav.py | tail -2
step "6 credits"
if [[ -n "$BUILD_OUT" ]]; then   # remake: scan the source chapters (credit-scan's own globs point at the live copy)
  python3 -c "
import importlib.util,sys,io,contextlib
spec=importlib.util.spec_from_file_location('cs','scripts/credit-scan.py'); cs=importlib.util.module_from_spec(spec); sys.argv=['x']; spec.loader.exec_module(cs)
with contextlib.redirect_stdout(io.StringIO()): r=cs.scan([('$SLUG','$SLUG',['$SRC/[0-9][0-9]-*.md'])])['$SLUG']
bad=[k.split('|')[0] for k,x in r['terms'].items() if x['tier']=='A' and x['status']=='UNCREDITED']
print('credit gate (source chapters):', 'FAILED: '+', '.join(bad) if bad else 'passed'); sys.exit(1 if bad else 0)"
else python3 scripts/credit-scan.py --book "$SLUG" --gate | tail -2; fi
[[ $FAST == 1 ]] && { echo; echo "fast run complete (browser checks skipped)"; exit 0; }

step "7 browser checks"
if ! node -e "require('playwright').chromium.executablePath()" >/dev/null 2>&1 || \
   ! node -e "const p=require('playwright').chromium.executablePath(); process.exit(require('fs').existsSync(p)?0:1)" >/dev/null 2>&1; then
  if [[ ! -x /opt/pw-browsers/chromium ]]; then echo "no browser installed here: screenshots, axe and perf skipped (run them where Chromium exists)"; exit 0; fi
fi
if ! curl -fs -o /dev/null "http://localhost:8765/$SLUG"; then
  python3 scripts/seo/serve.py >"$OUT/serve.log" 2>&1 & SERVER=$!; trap 'kill $SERVER 2>/dev/null' EXIT
  for _ in $(seq 20); do curl -fs -o /dev/null "http://localhost:8765/$SLUG" && break; sleep 0.3; done
fi
B="http://localhost:8765/$SLUG"
PAGES="$B $B/contents $B/search $(python3 -c "
import json; p=json.load(open('$SRC/plan.json')); print(' '.join('$B/'+c['slug'] for c in p['chapters'][:4]))")"
node scripts/seo/shoot.js "$OUT/shots" $PAGES | python3 -c '
import sys, json
bad = 0
for l in sys.stdin:
    try: d = json.loads(l)
    except ValueError: continue
    if d["overflow"] or d["stuck"] or d["errs"] or d["failed"]:
        bad += 1; print("  FAIL", d["url"], d["w"], d["rm"], d["errs"], d["failed"])
print("  screenshots:", "problems found" if bad else "no overflow, errors or stuck content")
sys.exit(1 if bad else 0)'
AXE_DIR="$(dirname "$(node -p "require.resolve('axe-core/package.json')" 2>/dev/null || true)")"
if [[ -z "$AXE_DIR" || "$AXE_DIR" == "." ]]; then (cd "$OUT" && npm i --silent --no-save axe-core >/dev/null 2>&1) ; export NODE_PATH="$OUT/node_modules"; fi
node scripts/seo/a11y.js $PAGES | tail -1 | tee "$OUT/a11y.txt"
grep -q 'TOTAL {}' "$OUT/a11y.txt" || { echo "accessibility issues found"; exit 1; }
node scripts/seo/perf.js $PAGES
echo; echo "pipeline passed for $SLUG"
