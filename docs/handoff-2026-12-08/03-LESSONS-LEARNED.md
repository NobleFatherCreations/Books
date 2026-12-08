# 03 — Lessons learned (The Long After v6, The Weighing v5–v8 and v5.6, the Decoder, the fleet)

Every rule below cost real time or a real mistake. Sources: `docs/BOOK-FLOW-V3.md` §1, `docs/handoff-2026-11-23/02-PROBLEMS-AND-FIXES.md`,
`docs/FAILURE-LOG-WEIGHING-V8-2026-12-01.md` §2–4, `content/fractal2/design/FAILURE-LOG.md`, and this audit (8 Dec).
For the full book process (phases, skills, commands) use `docs/BOOK-FLOW-V3.md`. This file is the "don't repeat it" list.

## 1. State and branches (new, 8 Dec — the cause of the stale data)
1. **Start every session with:** `git fetch origin && git merge origin/main`, then `python3 scripts/live-status.py`. Read `docs/STATUS.md`. If it lists a branch holding work you lack, merge it first.
2. **End every session by merging your branch into `main` and pushing.** A branch nobody merges is lost work (10 of 18 were).
3. **Never trust a handoff, MEMORY line or audit about what is live.** Only `docs/STATUS.md` (generated) and Netlify say what is live.
4. **Record every deploy at once:** `python3 scripts/record-deploy.py <slug> <deployId> "<summary>"`. Netlify deploys are not tied to git.
5. **Build from the newest source, never from a stale branch.** The 6 Dec Decoder deploy was built from a branch that lacked the 23 Nov work, and silently replaced it on live. Before deploying a site, check `docs/LIVE-LINEAGE.md`: live must be an ancestor of what you deploy.
6. **Don't delete branches.** Sessions based on a deleted branch cannot reopen.
7. **One list.** New findings go into `docs/OPEN-ITEMS.md`, never a new list.

## 2. Deploying
1. **"Deploy X" means only X.** A shared part (menu, catalogue count) touches many sites; list them and ask about each by name. A sweep's file list is never approval.
2. Homepage deploys only on the words "deploy the homepage".
3. Run `python3 scripts/visit-counter.py --all` after every build (the beacon fell off a page once, and is missing on live `/nfc` now).
4. Verify after deploy by md5 of repo files vs both the `*.netlify.app` and the `noblefathercreations.com/<path>` URL.
5. Netlify MCP `deploy-site` gives an `npx @netlify/mcp … --proxy-path` command: run it from a staging copy of the site folder. There is no draft option; a deploy is production.
6. Absolute asset paths only (the `/nfc` vs `/nfc/` lesson; two failed deploys).

## 3. Building and editing
1. **A fresh build must reproduce live byte for byte before any change** (baseline). Then change.
2. **Never `git checkout` a file a script did not create** (wiped homepage work once).
3. A full rebuild deletes before it writes: don't use it for a small link change; don't interrupt it.
4. **Grep the exact location before a string replacement** (first-match replacement hit the wrong spot 4 times). Parse the file (`ast.parse`, `node --check`) after every edit (5 syntax slips).
5. Don't hand-edit outputs a script rewrites (Decoder `instruments/playbook/site`, hub, books built from `content/`).
6. Merge conflicts in built output: never hand-merge; resolve the **source**, then rebuild. Check JSON validity after any merge (`python3 -c "import json;json.load(open('sites.json'))"`): a leftover conflict marker broke `sites.json` once today.

## 4. Checking (never on trust)
1. Check every agent's work with a script (`scripts/book/rewrite-check.py`, text-diff, content audit). Commit after each file.
2. **Words stay the same during design:** `scripts/book/text-diff.py snap|check` (Weighing: `design/scale-v7/text-check.py`). After an intended text change, regenerate the baseline and say the gate now only guards future drift.
3. Every visual change: phone **and** 1440, light **and** dark, reduced motion, before saying done. Wait for animations to finish before measuring.
4. Run the one relevant guard after each change; the full suite (Weighing: 178 guards, ~9 min) before release.
5. **Never approximate an approved design and report it as done.** Diff against the comp feature by feature.
6. **Say only what a command printed.** Not "pushed", "ready", "all features" without running it.
7. Adjusting a guard to fit a change: say which and why; ask the owner if it touches safety.
8. Gate false positives exist (closed `<details>` counted as overlap). Look before "fixing".
9. Rounding: Python `round()` is banker's rounding; JS rounds half up. Match them (Weighing page-weight footer failed on 52.5 KB).

## 5. Writing and content (The Long After, The Weighing)
1. Voice: "a best friend sending their bestie info that may help"; humour blunt where it lands a truth; **no jokes next to safety content**.
2. Credit every coined term where readers meet it (Dr Fontes: "perspecticide" = Evan Stark). Run `scripts/credit-scan.py`; Tier A must be credited at use.
3. Every researcher named in prose needs a matching Sources entry ("Cited in" links on the Sources page).
4. Check every number against the book or `sites.json` before it goes in a card, email or bio (34 traditions; 5 countries; 335 tactics).
5. The owner's bio is his voice: no helplines in it. Use the owner's own art (`design/brand/`), never a generated stand-in.
6. Rhymes/memory lines: two-paragraph `::: pull` blocks before `## Sources` (a two-space line break collapses). `::: handle` is forbidden by voice-check.
7. Inbound anchors from other sites keep their headings word for word.

## 6. Working with agents and limits
1. One background agent at a time; a canary first after a limit hit; on a limit: commit WIP, push, schedule one `send_later` after the reset, resume the same agent.
2. Long text work: scripts in the main session, commit often.
3. Ask the owner only what only they can answer: at most 4 questions, by picture where possible; record answers in `content/design/OWNER-TASTE.md`.
4. A permission denial is the owner's answer; don't retry the same call.
5. Asking a session to reveal its reasoning/transcript trips a safeguard and can stop the session (Noble Codex, 8 Dec). Ask for "a summary of what was done and what's left" instead.

## 7. What it took (for planning the next book)
- The Long After v6: see `docs/BOOK-FLOW-V3.md` §3.
- The Weighing: 21.7k → expanded book, 73 pages, v5 (1 Dec), v5.6 (6–7 Dec: ~700 tone edits across 14 sources, source audit with 78 entries, kit sheet, Movement V opener, 61 rhymes). 178 guards. Not yet read by a person after the tone edits and rhymes.
