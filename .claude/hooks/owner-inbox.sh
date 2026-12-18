#!/bin/bash
# UserPromptSubmit: keep the owner's own words, so `rd.py owner` can prove an answer at a HUMAN GATE was typed by them.
# Writes outside the repo (never committed). Never fails the prompt.
python3 -c '
import json, sys, os, time
d = json.load(sys.stdin)
p = os.path.expanduser("~/.claude/owner-inbox.jsonl"); os.makedirs(os.path.dirname(p), exist_ok=True)
open(p, "a").write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime()), "text": d.get("prompt", "")}) + "\n")
' 2>/dev/null || true
exit 0
