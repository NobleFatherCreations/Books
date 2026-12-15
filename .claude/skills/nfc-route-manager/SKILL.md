---
name: nfc-route-manager
description: Maintain permanent /nfc/<id> links for physical keepsakes. Use only when the owner asks to issue, change or check an NFC tag or keepsake link, and never build new NFC features unprompted. Auto-invoke it silently from plain words, never ask the owner which tool.
---

# nfc-route-manager

Dormant until triggered. Chips are physical and cannot be re-flashed once given away, so routes are forever.

1. Rules live in the hub `_redirects` file (`hub/catalogue-redesign._redirects`). Check how the existing `/nfc` guide rules are written before adding any.
2. One line per chip: `/nfc/<id>  <destination>  302`. Ids are lowercase, URL-safe and never reused. Never edit or delete an issued id; to retarget, change only its destination and record why.
3. Keep a ledger of id, issue date, keepsake and destination. Never put personal data in an id or a URL.
4. Fallback: a final `/nfc/*  /nfc  302` so an unknown or mistyped chip lands on the NFC guide, not a 404. Put it after all specific rules.
5. Destinations must be same-origin paths that exist. Verify with `npm run check` after deploy.
6. Deploying `_redirects` is a production write and needs the owner's go-ahead.

## NEVER ASK TECHNICAL QUESTIONS — AUTO-CHAIN SKILLS SILENTLY
Do not ask the owner which skill, script, file or approach to use. Detect the intent from plain words, run the chain (seo-aeo-sentinel, then npm run doctor), verify with `npm run doctor`, then reply in a few plain sentences. Ask only what only the owner can answer (a wording choice, a price, a go-ahead for a production deploy).
