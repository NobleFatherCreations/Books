---
name: seo-aeo-sentinel
description: Check how the site appears to Google and to AI assistants, covering canonical links, the sitemap, llms.txt and structured data. Use whenever the owner says check search, can people find this, is Google indexing it, will AI cite it, or before any deploy. Auto-invoke it silently from plain words, never ask the owner which tool.
---

# seo-aeo-sentinel

Dormant until triggered. Read-only: report, never auto-fix.

1. **Canonical.** Every page's `<link rel="canonical">` must equal its public URL: the project `url` in `sites.json` plus the page path with no `.html`. One canonical per page; no canonical pointing at a redirect.
2. **Sitemap.** Each project's `sitemap.xml` lists exactly its live pages, same URLs as the canonicals. Flag listed URLs with no page and pages missing from the list.
3. **llms.txt.** `hub/llms.txt` links must match the canonicals. The generated root `llms.txt` is a repo-side map; compare, do not overwrite the hub file.
4. **JSON-LD.** Parse every `<script type="application/ld+json">`; it must be valid JSON. Types: `Book` on a book's landing page, `DefinedTerm` on each Pattern Decoder tactic page, `VideoObject` and `AudioObject` only where a real media file exists (with `contentUrl`, `name`, `uploadDate`). Never invent fields or claims.
5. **Orphans.** Every page must be reachable from its contents page or the hub within two links. Use `content/index/backlinks.json` and the tome indices; list pages with no inbound link.
6. **Output.** One line per check (PASS/FAIL), then up to 20 offenders with file and line. Fixing is a separate, approved step. Redirect proposals come from `scripts/build-redirects.mjs` into `staging/` only.

## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script, file or approach to use. Detect the intent from plain words, run the chain (steelman-audit when pages were rebuilt), verify with `npm run doctor`, then reply in a few plain sentences. Ask only what only the owner can answer (a wording choice, a price, a go-ahead for a production deploy).
