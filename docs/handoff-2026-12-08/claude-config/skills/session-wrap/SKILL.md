---
name: session-wrap
description: Close out a work session so nothing is lost or stale. Use when the owner says they are done, says "wrap up", "save everything", "handoff", or before a long pause, and after finishing any task that changed books, scripts or notes.
---

# Wrap up a session

1. New findings and anything unfinished → `docs/OPEN-ITEMS.md` (the only work list; tick what is done). Never a new list.
2. Append one dated entry to the END of `MEMORY.md` (5–10 lines: what changed, where, what's next). Update `BOOKS.md`
   if a book's content or stance changed. Owner answers → `content/design/OWNER-TASTE.md`.
3. If anything was deployed: `record-deploy.py` was run and `docs/STATUS.md` shows MATCH for it.
4. Tell the owner in plain words: what is done, what is live, what is waiting on them (at most 4 questions).
5. Saving to GitHub and merging into main are automatic at turn end (`scripts/autosync.sh stop`). If it reports a
   conflict, merge `origin/main`, resolve the source (rebuild built output), and commit.
