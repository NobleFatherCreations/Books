# ACTIVE DIRECTIVE from the owner (verbatim, saved 2026-12-18). Re-read before acting. Delete this file only when the owner says it is finished.

Session: hub redesign (claude/laughing-lamport-n1mgkw). Earlier orders in this session, verbatim:

1. "We will be doing some design work on my main hub site noble father creations.  Load all design mcps and playwright"
2. "Load and run impeccable, frontend design and apple design.  I want all 3 as subagents auditing all bad design choices to eliminate unnecessary areas - and build a more streamlined and high end minimalistic but advanced design upgrades."
3. "Please analyze the live version"
4. "These stand out most - the descriptions of the books are horrible - the click for nfc is horrible / the about should be a button that brings someone to it - the books should be more easy to navigate through - keep leave button but remove all other top buttons - the portal art should have a button or slide at the top that looks nice - I didn't see a sources link with its custom cover slide - the titles and fonts are horrible - etc"
5. "Continue - ensure any design decision is audited by another agent to ensure nothing is plain or defaulting to just checking if things are done - Mcp playwright and high level design must be a deciding factor -"
6. "I would like the finished result to resemble an apple minimalistic highly intuitive navigated beautiful visual design style.  Where the attention to detail in the minamwlism and ui and animations and interactions are all bespoke gentleman vibes"
7. "Continue let's finish up and deploy once your done"
8. (2026-12-18) "Remove the tracking counter . [...] Ensure all SEO linking is done the about and sources link is there and use playwright to check things before deploying.  Also - add 10 of the biggest highest effect upgrades that a high end website would do to make the wow factor and first impression last"

Working prototype (scratch, not committed): critic3/index.v3.html in the session scratchpad.
9. (2026-12-18) "We are removing anything that tracks things so that I can say my website and guides have 100% no ads tracking or anything of any kind.  Please also send images that show when someone taps on a book - what the high end beautiful book description shows for the book that would add the most value to showcasing the book is"
10. (2026-12-18) "All of the descriptions need upgrading - here's an old framework to build on : I want a powerful description that frames the strongest stand out ideas the book showcases - that resonate directly with the people it's for .  It's a description written as a powerful statement of the value of the work" (framework saved verbatim at docs/hub-redesign/DESCRIPTIONS-FRAMEWORK-OWNER.md; its numbers are older and must be checked against the live books)
11. (2026-12-18) "Make each books 1 line under it before the descriptions have optmized hero statements that powerfully describe the book .  I want my noble father creations full logo somewhere on the main screen.  And add 10 animation or ui effects that add the most high end feel to it in addition to the 10 I asked for previously.  And I want you to find and download the best font you can that exudes easy reading with sophistication. And high class"
12. (2026-12-18) VERBATIM, whole message:
"Goal: make the claim "no ads, no analytics, no tracking of any kind" true for every page of noblefathercreations.com, and prove it before saying so.

Repo: /home/user/Books, branch claude/laughing-lamport-n1mgkw. Read CLAUDE.md and .claude/rules/homepage.md first.

Known state (18 Dec):
- The homepage (hub) is clean and live (deploy 6b24a37d77b0b02d2cdac9ce).
- About 20 other sites still load the Cloudflare beacon (static.cloudflareinsights.com/beacon.min.js). /portals, /press and /resin do.
- Netlify keeps server logs and form submissions. That is host-side, not page code, so it must be disclosed, not claimed away.

Steps:
1. Inventory: list every live site and every page that loads a third-party request or script, using `python3 scripts/live-status.py` and a Playwright pass that records every network request to a domain other than noblefathercreations.com. Report the list before changing anything.
2. Remove: for each page on the list, remove the beacon, counters, pixels and any /api/visits call from the SOURCE, then rebuild with that site's build script. Do not run scripts/visit-counter.py over the whole repo: it rewrote 1,215 unrelated files last time. Run it only on the files a site's build names.
3. Verify: release-check must PASS per site, and the Playwright network log must show zero requests off-domain on each page, at 375 and 1440 px.
4. Deploy: do NOT deploy any site. Deploys happen only on the owner's exact words "deploy <site>".
5. Report, NOT-done first: which sites are still unfixed, which are fixed in the repo but not deployed, and the Netlify server-log and form-storage caveat. Do not say "100%" unless steps 1-3 show zero off-domain requests on every live page. Once all is ready - this is my permission for all - deploy"
NOTE: step 4 and the last sentence conflict; the last sentence is the owner's later word: deploy only AFTER steps 1-3 pass, per site that passes.
