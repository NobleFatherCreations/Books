#!/bin/bash
# PostToolUse (Edit|Write|MultiEdit): keep the book index fresh for the one file just changed.
# Claude Code passes the tool call as JSON on stdin (there is no $CLAUDE_FILE_PATH variable).
# Silent, never blocks, skips if the index has not been built yet.
DIR="${CLAUDE_PROJECT_DIR:-$(pwd)}"
[ -f "$DIR/.cache/library.db" ] || exit 0
f=$(python3 -c 'import json,sys; d=json.load(sys.stdin); print((d.get("tool_input") or {}).get("file_path",""))' 2>/dev/null)
[ -n "$f" ] || exit 0
case "$f" in *.md|*.html) python3 "$DIR/scripts/lib_index.py" --file "$f" >/dev/null 2>&1 ;; esac
exit 0
