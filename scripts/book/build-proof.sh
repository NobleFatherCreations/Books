#!/usr/bin/env bash
# Step 0 proof (docs/BOOK-FLOW-V4.md section 3): the shared engine writes the same bytes as a book's own builder.
#   bash scripts/book/build-proof.sh longafter
# Builds with the old builder, hashes every file in library/<slug>, builds with scripts/book/build_book.py, hashes
# again, and fails on any difference. Run on a clean tree; both builds write the same files, so nothing is left changed.
set -euo pipefail
cd "$(dirname "$0")/../.."
slug="${1:?usage: build-proof.sh <slug>}"
old="scripts/seo/build_${slug}_v2.py"
[ -f "$old" ] || { echo "no old builder $old"; exit 2; }
hashes() { (cd "library/$slug" && find . -type f ! -name '*.woff2' ! -name '*.png' ! -name '*.webp' -print0 | sort -z | xargs -0 md5sum); }
python3 "$old" > /dev/null
hashes > /tmp/proof-old.txt
python3 scripts/book/build_book.py "$slug" > /dev/null
hashes > /tmp/proof-new.txt
if diff -q /tmp/proof-old.txt /tmp/proof-new.txt > /dev/null; then
  echo "PROOF OK: $(wc -l < /tmp/proof-old.txt) files identical (old builder vs scripts/book/build_book.py $slug)"
else
  echo "PROOF FAILED: files differ:"; diff /tmp/proof-old.txt /tmp/proof-new.txt | head -20; exit 1
fi
