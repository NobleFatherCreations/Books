#!/bin/bash
# Prints the hard rules, the owner's active directive and any open redesign on every prompt.
# Resolves the repo from this file's own location, so it works whatever folder the session started in.
D="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
echo "=== OWNER'S HARD RULES (must follow; see .claude/HONESTY-RULES.md) ==="
sed -n '/^1\./,$p' "$D/.claude/HONESTY-RULES.md"
if [ -f "$D/docs/directives/ACTIVE.md" ]; then
  echo; echo "=== ACTIVE OWNER DIRECTIVE: do all of it, report each part as DONE-with-evidence or NOT DONE ==="
  cat "$D/docs/directives/ACTIVE.md"
fi
if ls "$D"/design/*-rd/LEDGER.json >/dev/null 2>&1; then
  echo; echo "=== OPEN REDESIGN (the ledger decides; a HUMAN GATE means end your turn) ==="
  python3 "$D/scripts/redesign/rd.py" status --short 2>/dev/null
fi
