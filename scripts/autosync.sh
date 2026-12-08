#!/bin/bash
# Automatic git for the owner (who does not use git). Called by hooks in .claude/settings.json.
#   autosync.sh start   SessionStart: fetch, bring main's newest work into this branch (only if it merges cleanly).
#   autosync.sh stop    Stop: commit everything, push this branch, merge it into main and push main (only if clean).
# Never force-pushes, never rewrites history, never deletes branches. A conflict is reported, not forced.
# Off switch: create the file .claude/autosync-off (or set NFC_AUTOSYNC=0).
DIR="${CLAUDE_PROJECT_DIR:-$(pwd)}"; cd "$DIR" || exit 0
[ "${NFC_AUTOSYNC:-1}" = "0" ] || [ -f .claude/autosync-off ] && exit 0
INPUT=$(cat 2>/dev/null || true)
gd=$(git rev-parse --git-dir 2>/dev/null) || exit 0
[ -e "$gd/MERGE_HEAD" ] || [ -d "$gd/rebase-merge" ] || [ -d "$gd/rebase-apply" ] && exit 0   # mid-merge: leave it to Claude
BR=$(git rev-parse --abbrev-ref HEAD); [ "$BR" = "HEAD" ] && exit 0
push() { for i in 1 2 3; do git push -q "$@" 2>/dev/null && return 0; sleep $((i*2)); done; return 1; }
say() { printf '{"systemMessage": "%s"}\n' "$1"; }

if [ "$1" = "start" ]; then
  git fetch -q origin 2>/dev/null || { echo "autosync: offline, skipped fetch"; exit 0; }
  if git rev-parse -q --verify origin/main >/dev/null && ! git merge-base --is-ancestor origin/main HEAD; then
    if [ -z "$(git status --porcelain --untracked-files=no)" ] && git merge -q --no-edit origin/main >/dev/null 2>&1; then
      echo "autosync: brought in the newest work from main"
    else
      git merge --abort 2>/dev/null
      echo "autosync: main has work this branch lacks and it did not merge cleanly. Merge origin/main by hand before working (CLAUDE.md routine)."
    fi
  else
    echo "autosync: branch is up to date with main"
  fi
  exit 0
fi

# stop
# 1. commit (skip files over 50 MB: GitHub refuses them)
big=$(git status --porcelain | awk '{print $NF}' | while read -r f; do [ -f "$f" ] && [ $(stat -c%s "$f") -gt 52428800 ] && echo "$f"; done)
if [ -n "$(git status --porcelain)" ]; then
  git add -A
  for f in $big; do git reset -q -- "$f"; done
  git -c user.name="${GIT_AUTHOR_NAME:-Claude}" commit -q -m "Autosave: $(git diff --cached --stat | tail -1 | sed 's/^ *//')" >/dev/null 2>&1
fi
# 2. push this branch
ahead=$(git rev-list --count "origin/$BR..HEAD" 2>/dev/null || echo 1)
[ "$ahead" != "0" ] && { push -u origin "$BR" || { say "Autosync: could not push $BR (network). Work is committed locally; it will retry next turn."; exit 0; }; }
# 3. merge into main (only if it merges cleanly)
[ "$BR" = "main" ] && exit 0
git fetch -q origin main 2>/dev/null || exit 0
git merge-base --is-ancestor HEAD origin/main && exit 0          # main already has everything
tmp=$(mktemp -d); trap 'git worktree remove --force "$tmp" >/dev/null 2>&1; rm -rf "$tmp"' EXIT
if git worktree add -q --detach "$tmp" origin/main >/dev/null 2>&1 && (cd "$tmp" && git merge -q --no-edit "$BR" >/dev/null 2>&1); then
  (cd "$tmp" && push origin HEAD:main) && say "Autosync: saved and merged into main on GitHub." || say "Autosync: branch saved; main moved meanwhile, will retry next turn."
else
  files=$(cd "$tmp" 2>/dev/null && git diff --name-only --diff-filter=U | head -5 | tr '\n' ' ')
  (cd "$tmp" && git merge --abort >/dev/null 2>&1)
  if echo "$INPUT" | grep -q '"stop_hook_active": *true'; then
    say "Autosync: branch $BR saved to GitHub, but it conflicts with main ($files). Ask Claude to merge main."
  else
    echo "Autosync: your branch is saved on GitHub, but merging it into main conflicts in: $files. Run: git fetch origin && git merge origin/main, resolve the source (rebuild built output, never hand-merge it), commit; the next turn end will push and merge." >&2
    exit 2
  fi
fi
exit 0
