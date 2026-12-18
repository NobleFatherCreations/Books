---
name: deploy-site
description: Deploy one Noble Father Creations site to Netlify safely, with every step that past deploys got wrong. Use whenever the owner says "deploy <site>", "make it live", "ship", "push it live", or asks to update what readers see. Not for git pushes (those are automatic).
---

# Deploy one site (production; there is no draft)

**Redesign lock:** if `design/<slug>-rd/LEDGER.json` exists and is open, run `python3 scripts/redesign/rd.py deploy-ok <slug>` first. If it fails, stop: the owner has not approved that build.

**Approval:** only the owner's words "deploy <site>" approve a deploy, and only for the site named. The homepage only on
"deploy the homepage". A shared part (menu, counts, catalogue) changing many sites: list them and ask about each by name.

0. **Full round first (owner rule, 8 Dec).** Open the book's section in `docs/OPEN-ITEMS.md` (the router gives the line)
   plus Step 2's a–f list. Every open line for this book must be done, or the owner has said in words to leave it for later.
   If any remain, list them and ask; do not deploy a count-only or menu-only fix.
0b. **Can this session deploy?** It must reach noblefathercreations.com (live checks) and have the Netlify tools.
   If `live-status.py` prints "every site unreachable from here", stop: the network blocks the site and every live check
   below would be blind. Builds that subset fonts need `pip install fonttools brotli`.
0c. **The remakes (atwill, silence, slowtake, loop, repair):** the deploy folder `library/<slug>` holds the OLD v4 until
   `bash scripts/book/promote.sh <slug>` has run (only after the book's design is picked and built). The release check
   below fails until then. After promoting, commit and rebuild the homepage (step 2 for `hub`) so llms.txt and the sitemap
   describe v5.
1. **Current state.** `python3 scripts/live-status.py --only <slug>` → read the site's line in `docs/STATUS.md`.
   `python3 scripts/live-lineage.py` → what is live must be older than (an ancestor of) what you ship. If live has work the
   repo lacks (it happened: Decoder 6 Dec), stop and tell the owner.
2. **Build from source** with the site's build script (the prompt router prints it; else
   `docs/handoff-2026-12-08/04-REFERENCES.md`). Never hand-edit built output.
3. **Beacon:** `python3 scripts/visit-counter.py --all`.
4. **Release check (blocking):** `python3 scripts/release-check.py <slug>` must print PASS. It reads the built pages for
   every fix the audits and fix passes made (one row each; a fix that went missing fails here), refuses `_undeployed`
   paths and an uncommitted build. Never deploy on FAIL. A new fix adds its row to that script in the same commit.
4b. **Checks:** the site's guard (`node scripts/decoder-verify.js …`, `design/scale-v8/book/check-v8.mjs`, `scripts/verify-book.js`),
   `python3 scripts/seo/verify_seo.py <slug>` if present, and 375 + 1440 screenshots, light + dark, reduced motion,
   no console errors, no horizontal overflow. Quote what each printed.
5. **Version (same commit):** bump `sites.json` version + changelog entry (plain language), and the page's own Updates note
   (`.claude/rules/book-design-and-versioning.md`; not on the homepage). Commit.
6. **Deploy:** Netlify MCP `deploy-site` with the site's `netlifySiteId` from `sites.json` (load with ToolSearch
   `select:mcp__Netlify__netlify-deploy-services-updater`). Run the npx command it returns **from a staging copy**
   of the site folder made by `bash scripts/stage-release.sh <slug>` (an exact copy of the COMMITTED files at HEAD, notes
   and qa scripts left out; the homepage gets index.html and `_redirects`), never from the repo or the working folder.
   Commit first (step 5): the staging copy only holds what is committed.
7. **Verify live:** md5 of repo files vs `<site>.netlify.app` and `noblefathercreations.com/<path>`
   (`node scripts/verify-deployed.mjs <slug>`).
8. **Record:** `python3 scripts/record-deploy.py <slug> <deployId> "<summary>"`; tick the site's items in `docs/OPEN-ITEMS.md`;
   optionally `python3 scripts/seo/indexnow.py <slug>`. Git saving and merging into main happen automatically at turn end.
