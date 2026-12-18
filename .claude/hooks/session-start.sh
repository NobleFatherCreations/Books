#!/bin/bash
set -euo pipefail

# SessionStart hook for Wookbook project
# Ensures critical context files are available in every new session

PROJECT_DIR="${CLAUDE_PROJECT_DIR:-.}"

echo "📖 Checking project context files..."

[ -f "$PROJECT_DIR/CLAUDE.md" ] && echo "✓ CLAUDE.md (project instructions)" || echo "⚠ CLAUDE.md not found"
[ -f "$PROJECT_DIR/MEMORY.md" ] && echo "✓ MEMORY.md (lean; full log in archive/MEMORY-2026-12-18.md: query it, never read it whole)" || echo "⚠ MEMORY.md not found"
[ -f "$PROJECT_DIR/BOOKS.md" ] && echo "✓ BOOKS.md (book reference)" || echo "⚠ BOOKS.md not found"

echo "🔎 find-skills is installed (.claude/skills/find-skills). STANDING RULE: at the start of every coding thread, invoke the find-skills skill via the Skill tool, and use it whenever a task might be served by an installable skill (npx skills find <query>)."

echo "export CLAUDE_PROJECT_DIR=\"$PROJECT_DIR\"" >> "${CLAUDE_ENV_FILE:-.env}"
# Sequential Thinking MCP at user scope, so it is there whatever folder a chat opens in. A server added here
# takes effect when the session next starts or resumes; the environment setup script does the same before the
# first start. Idempotent and never fails the hook.
# (`claude mcp get` would also match the repo's own .mcp.json entry, so just add at user scope; "already exists" is fine.)
if command -v claude >/dev/null 2>&1; then
  claude mcp add --scope user sequential-thinking -- npx -y @modelcontextprotocol/server-sequential-thinking@2.0.0 >/dev/null 2>&1 \
    && echo "✓ Sequential Thinking MCP registered (user scope)" || echo "✓ Sequential Thinking MCP already registered"
fi

# Book index (.cache/library.db, git-ignored): refresh in the background so the hook never waits (full build ~2 min, refresh <5 s).
mkdir -p "$PROJECT_DIR/.cache"
"$PROJECT_DIR/scripts/autosync.sh" start </dev/null || true
nohup python3 "$PROJECT_DIR/scripts/lib_index.py" > "$PROJECT_DIR/.cache/index.log" 2>&1 &
# Live check of every site (~1 min, network) -> docs/STATUS.md, in the background.
nohup python3 "$PROJECT_DIR/scripts/live-status.py" > "$PROJECT_DIR/.cache/live-status.log" 2>&1 &
echo "🌐 docs/STATUS.md is being refreshed from the live sites (ready in ~1 min; log .cache/live-status.log)."
echo "📚 Find things in the books, sources and notes with: python3 scripts/lib_query.py \"<words>\" (skill: book-recall). Live state: docs/STATUS.md. Work list: docs/OPEN-ITEMS.md."
echo "✓ Session initialized"
