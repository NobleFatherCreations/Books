#!/bin/bash
# Stop: remind (never block, never push) when work would be stranded: uncommitted files, or commits not on the remote.
DIR="${CLAUDE_PROJECT_DIR:-$(pwd)}"; cd "$DIR" 2>/dev/null || exit 0
dirty=$(git status --porcelain 2>/dev/null | grep -v '^??' | wc -l)
br=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)
ahead=$(git rev-list --count "origin/$br..HEAD" 2>/dev/null || echo "?")
msg=""
[ "$dirty" -gt 0 ] && msg="$dirty changed file(s) not committed. "
[ "$ahead" != "0" ] && msg="${msg}Branch $br has ${ahead} commit(s) not pushed. "
[ -n "$msg" ] && printf '{"systemMessage": "Before ending: %sCommit, merge into main, push (CLAUDE.md session routine)."}\n' "$msg"
exit 0
