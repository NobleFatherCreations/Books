#!/usr/bin/env python3
"""Release check: is every fix that was made actually in the pages about to ship?

Run it after the build and before the deploy (the deploy-site skill does). It reads the BUILT pages in the folder that
deploys (sites.json repoPath), never a report about them. Every fix the audits and fix passes asked for is a row below;
a fix that later goes missing (a rebuild drops it, a restore puts old output back) fails here instead of reaching readers.

  python3 scripts/release-check.py <slug> [<slug> ...]     # before deploying those sites
  python3 scripts/release-check.py --all                    # everything (a launch round)
  python3 scripts/release-check.py --list                   # slugs it knows

Exit 0: every row passes. Exit 1: something failed (listed). Do not deploy on 1.

ADDING A FIX: add its row here in the same commit as the fix: (glob inside the site's folder, text, "has" or "none",
where the fix came from). "has" = at least one page carries it; "none" = no page carries it. Rows with "re:" in front
of the text are regular expressions. Checklist of record: docs/RELEASE-CHECK.md.
"""
import glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

REMAKES = ("atwill", "silence", "slowtake", "loop", "repair")   # repair: remade on book flow v4 from 14 Dec; held, like the others
CUT_DESC = r're:<meta name="description" content="[^"]*…"'

# Rows every book shares. A book can opt out of one by listing it in SKIP.
COMMON = [
    ("*.html", "cloudflareinsights", "none", "Owner 2026-12-18: no tracking of any kind (beacon removed)"),
    ("*.html", "api/visits", "none", "Owner 2026-12-18: no visit counter"),
    ("*.html", "fonts.googleapis.com", "none", "Owner 2026-12-18: no third-party requests (fonts are self-hosted)"),
    ("*.html", "fonts.gstatic.com", "none", "Owner 2026-12-18: no third-party requests (fonts are self-hosted)"),
    ("*.html", "re:only an anonymous page visit|tallies (page )?visits|counts? visits with|One anonymous visit counter|anonymous count of visits", "none", "Owner 2026-12-18: no page may say visits are counted"),
    ("*.html", "re:(?<!<em>)(?<!Commission, )988 Suicide and Crisis", "none", "Fix pass A: 988 Suicide & Crisis Lifeline (the FCC page title is a source title)"),
    ("*.html", "Twelve guides for the festival world", "none", "Fix pass A: Festie Bible has 21 guides"),
    ("*.html", "#REPLACE", "none", "Deploy hygiene: no placeholders"),
    ("*.html", "data-here", "none", "Deploy hygiene: no placeholders"),
    ("*.html", "VERIFY BEFORE PUBLISHING", "none", "Deploy hygiene: no build notes"),
]
BOOK_COMMON = COMMON + [
    ("*.html", CUT_DESC, "none", "Fix pass B: search descriptions end on a whole sentence"),
]

ROWS = {
    "repair": [],   # the v4.1 rows (pass A/B/C) retired 14 Dec: v4.1 will not ship; the v5 remake replaces it
    "fracture": [
        ("*.html", "the Suicide and Crisis Lifeline", "none", "Fix pass A"),
        ("*.html", "All 13 episodes", "none", "Fix pass A: 12 episodes"),
        ("*.html", "for the same pattern at every scale", "has", "Fix pass B: related books"),
        ("index.html", "with help from AI", "has", "Fix pass C item 2"),
        ("*.html", "Grossman", "has", "Research pass 2: polyvagal framed"),
        ("*.html", "Furness", "has", "Research pass 4"),
        ("*.html", "statistically likely to be the reason", "none", "Research pass 5a"),
        ("*.html", "5.5 billion", "has", "Research pass 5e"),
        ("*.html", "Reutersinvestigative", "none", "Research pass 5e typo"),
        ("*.html", "34 seconds after the mirror", "none", "Round 5: Sarah's Tuesday line"),
    ],
    "scale": [
        ("index.html", "v5.7", "has", "Fix pass A: Updates list"),
        ("*.html", "two others of mine go with it", "has", "Fix pass B: related books"),
        ("*.html", "with help from AI", "has", "Fix pass C item 2"),
        ("*.html", "re:Stop weighing and get safe\\. Call <a[^>]*>911", "has", "Fix pass C item 11"),
        ("*.html", "Everyone told me that's crazy", "none", "Fix pass C item 11"),
        ("*.html", "88788", "has", "Fix pass C item 6"),
    ],
    "faith": [
        ("**/*.html", "Every grade on these pages is my own judgment", "has", "Fix pass A"),
        ("**/*.html", "These grades haven't been reviewed yet", "has", "Fix pass C item 15"),
        ("**/*.html", "has never once been used", "none", "Round 5: crazy wisdom line"),
        ("*.html", r"re:Where the name comes from: ((?:[^<]|<i>|</i>)+)</p><p[^>]*>Where the name comes from: \1</p>", "none", "14 Dec: no credit line printed twice (builder rerun)"),
        ("index.html", "with help from AI", "has", "Fix pass C item 2"),
    ],
    "children": [
        ("*.html", "relational trick ", "none", "Fix pass A"),
        ("*.html", "All rights reserved", "none", "Fix pass A: CC licence"),
        ("*.html", "Darkness to Light", "has", "Fix pass A: body-safety card"),
        ("*.html", "Chartrand", "has", "Research pass 6"),
        ("*.html", "Schrodt", "has", "Research pass 7"),
        ("*.html", "on the apps and games built to keep kids scrolling", "has", "Fix pass B"),
        ("index.html", "with help from AI", "has", "Fix pass C item 2"),
    ],
    "feminine": [
        ("*.html", "A NOTE ON THE MIRROR SCENES", "has", "Fix pass A"),
        ("*.html", "Or you confront them", "none", "Fix pass A"),
        ("*.html", "trans women included", "has", "Fix pass A"),
        ("*.html", "The spiritual language is offered, not required", "has", "Fix pass A"),
        ("*.html", "In immediate danger, call 911", "has", "Fix pass A: 30-Minute Rescue"),
        ("*.html", "A word of care", "has", "Fix pass C item 10"),
        ("*.html", "Two of my newer books sit closest", "has", "Fix pass B"),
        ("*.html", "Leave", "every", "Fix pass C item 1"),
        ("index.html", "with help from AI", "has", "Fix pass C item 2"),
    ],
    "wook": [
        ("*.html", "icsa.com", "none", "Fix pass A: ICSA address"),
        ("*.html", "all fifty US states", "none", "Fix pass A: Good Samaritan"),
        ("*.html", "attachment neuroscience", "none", "Fix pass A"),
        ("*.html", "only nonprofit test-kit", "none", "Fix pass A: DanceSafe"),
        ("*.html", "legally-supported conduct contracts", "none", "Fix pass A"),
        ("*.html", "bfrp.com", "none", "Last checks 2: Bunk Police"),
        ("*.html", "Galinsky", "has", "Research pass 10"),
        ("*.html", "Two more books by the same author", "has", "Fix pass B"),
        ("index.html", "All rights reserved", "none", "Fix pass B: meta copyright"),
        ("index.html", "with help from AI", "has", "Fix pass C item 2"),
    ],
    "festival": [
        ("*.html", "statistically the most dangerous part", "none", "Round 5: drive home line"),
        ("*.html", "the full field manual for the festival world", "has", "Fix pass B"),
        ("index.html", "with help from AI", "has", "Fix pass C item 2"),
    ],
    "fractal": [
        ("*.html", "twenty-six sectors", "none", "Fractal sectors 13 Dec: 30 sectors"),
        ("*.html", "2,340", "none", "Fractal sectors 13 Dec: 2,640 examples"),
        ("index.html", "2,640", "has", "Fractal sectors 13 Dec"),
        ("*.html", "Anxiety, depression and the other diagnoses are real", "has", "Fix pass A defect 6"),
        ("*.html", "In my view, the expansion of the DSM", "has", "Fix pass C item 12"),
        ("*.html", "sector episode", "none", "Fix pass C item 12"),
        ("*.html", "three others of mine go with it", "has", "Fix pass B"),
        ("*.html", "Ruth Feldman", "has", "Research pass 13"),
        ("*.html", "Volkow", "has", "Research pass 14"),
        ("index.html", "with help from AI", "has", "Fix pass C item 2"),
    ],
    "playbook": [
        ("*.html", "1-800-799-7233", "every", "Fix pass A: US hotlines on every page"),
        ("*.html", "Dutton and Painter 1993", "has", "Research pass 1"),
        ("index.html", '"vanity metrics"', "none", "Last checks 3: wrong alias removed (rebuild the Decoder)"),
        ("index.html", '"constructive dismissal"', "none", "Last checks 3: wrong alias removed"),
        ("index.html", '"manterrupting"', "none", "Last checks 3: wrong alias removed"),
        ("index.html", "with help from AI", "has", "Fix pass C item 2"),
    ],
    "shadowroot": [
        ("index.html", "<h1", "has", "Fix pass A"),
        ("index.html", "It is not therapy or medical advice", "has", "Fix pass A"),
        ("index.html", 'rel="canonical"', "has", "Fix pass B"),
        ("index.html", "If this brings up more than you can hold", "has", "Fix pass C item 14"),
        ("index.html", "with help from AI", "has", "Fix pass C item 2"),
    ],
    "nfc": [
        ("index.html", "120+ recipes", "none", "Fix pass A: 139 recipes"),
        ("index.html", "noblefathercreations.com/nfc\"", "has", "Fix pass B: canonical"),
        ("index.html", "with help from AI", "has", "Fix pass C item 2"),
    ],
    "longafter": [
        ("*.html", "1-855-812-1001", "has", "Long After pass: Deaf Hotline"),
        ("*.html", "with help from AI", "has", "Long After pass: AI line"),
        ("*.html", "88788", "has", "Long After pass: help foot"),
        ("*.html", "Leave", "has", "Long After: Leave"),
    ],
    "hub": [
        ("catalogue-redesign.html", "88788", "none", "Owner 2026-12-18 (supersedes Fix pass C item 6): crisis numbers removed from the homepage footer"),
        ("about.html", "88788", "has", "Fix pass C item 6"),
        ("about.html", "How these books were made", "has", "Fix pass C item 17"),
        ("about.html", "dapperdadnfc@gmail.com", "has", "PRO-AUDIT: About contact"),
        ("*.html", "couldn't tell you where it is", "none", "Fix pass C item 5"),
        ("catalogue-redesign.html", "fractal2-corporate", "none", "PRO-AUDIT: JSON-LD Fractal2"),
        ("robots.txt", "entertainment/sitemap.xml", "none", "PRO-AUDIT: robots"),
        ("sitemap.xml", "/music", "none", "PRO-AUDIT: /music hidden"),
        ("catalogue-redesign.html", 'href="/about"', "has", "Owner 2026-12-17: About is a link that takes you there"),
        ("catalogue-redesign.html", 'href="/sources"', "has", "Owner 2026-12-17: Sources link with its own cover"),
        ("catalogue-redesign.html", "Leave now", "has", "Owner 2026-12-17: keep Leave now"),
        ("catalogue-redesign.html", "It was never about one person", "has", "Owner 2026-12-18: framework book statements (BOOK-COPY.json)"),
        ("*.html", "api/visits", "none", "Owner 2026-12-18: no tracking of any kind"),
        ("catalogue-redesign.html", "tel:911", "none", "Owner 2026-12-18: crisis numbers removed from the footer"),
        ("catalogue-redesign.html", "tel:988", "none", "Owner 2026-12-18: crisis numbers removed from the footer"),
        ("catalogue-redesign.html", "Look up a word", "none", "Owner 2026-12-18: the keyword list was never asked for"),
        ("catalogue-redesign.html", 'name="keywords"', "none", "Owner 2026-12-18: no keywords meta tag"),
        ("catalogue-redesign.html", 'id="slider"', "none", "Owner 2026-12-18: Portals is one button, no slider effects"),
        ("catalogue-redesign.html", 'href="https://nfcportals.netlify.app/"', "has", "Owner 2026-12-18: the Portals button goes to the Portals site"),
        ("catalogue-redesign.html", 'href="/press"', "has", "v21: the workshop (The Press) stays reachable from the homepage"),
        ("catalogue-redesign.html", 'href="/resin"', "has", "v21: the workshop (The Casting) stays reachable from the homepage"),
        ("sitemap.xml", "/sources", "has", "Owner 2026-12-17: Sources reachable"),
        ("sitemap.xml", "/about", "has", "Owner 2026-12-17: About reachable"),
    ],
    # The four remakes: checked in the folder that deploys (library/<slug>) once v5 is promoted there.
    "atwill": [("*.html", "Congressional Research Service", "has", "Research pass 15")],
    "silence": [("*.html", "Rhode Island (2026)", "has", "Research pass 16")],
    "slowtake": [
        ("for-professionals.html", "APS", "has", "Fix pass C item 13"),
        ("*.html", 'href="tel:911">911</a> office', "none", "Audit 14 Dec: 'the federal 911 office' is not a number"),
    ],
    "loop": [("*.html", "February 8, 2027", "has", "Last checks 4: CFTC rule")],
}
for s in REMAKES:
    ROWS[s] = [
        ("how-to-use-this-book.html", "How was this book written?", "has", "PROMOTED: v5 is in the folder that deploys (scripts/book/promote.sh)"),
        ("*.html", "Leave", "every", "BOOK-FLOW: Leave on every page"),
        ("*.html", "dapperdadnfc@gmail.com", "has", "Fix pass A: corrections email"),
        ("*.html", "Noble Father Creations homepage", "none", "Fix pass A"),
        ("*.html", "How do I cite this book", "has", "Fix pass A: how to cite"),
        ("*.html", "Formal reviews have been submitted and are pending", "has", "Fix pass C item 3"),
        ("*.html", "88788", "has", "Fix pass C item 6"),
        ("*.html", "re:two others of mine|Two other books of mine", "has", "Fix pass B: related books"),
        ("*.html", "localStorage", "none", "Remake safety: nothing stored"),
    ] + ROWS[s]

SKIP = {"hub": {CUT_DESC}, "nfc": set()}


def sites():
    d = json.load(open("sites.json"))
    out = {}
    for p in d["projects"]:
        rp = (p.get("repoPath") or "").split(" ")[0]
        if not rp:
            continue
        out[p["slug"]] = os.path.dirname(rp) if rp.endswith(".html") else rp.rstrip("/")
    out["hub"] = "hub"
    out["nfc"] = "workshop/nfcguide"
    return out


def pages(folder, pattern):
    fs = glob.glob(os.path.join(folder, pattern), recursive=True)
    return [f for f in fs if os.path.isfile(f) and "/og-src/" not in f]


def run(slug, folder):
    fails = []
    if "_undeployed" in folder:
        fails.append(f"sites.json points {slug} at {folder}: never deploy from _undeployed")
    if not os.path.isdir(folder):
        return [f"folder {folder} does not exist"]
    rows = (COMMON if slug in ("hub", "nfc", "shadowroot", "music", "playbook") else BOOK_COMMON) + ROWS.get(slug, [])
    for g, text, want, why in rows:
        if text in SKIP.get(slug, ()):
            continue
        fs = pages(folder, g)
        if not fs:
            fails.append(f"{g}: no files to check  [{why}]")
            continue
        rx = text[3:] if text.startswith("re:") else None
        hit = [f for f in fs if (re.search(rx, open(f, encoding="utf-8", errors="ignore").read()) if rx
                                  else text in open(f, encoding="utf-8", errors="ignore").read())]
        label = text[3:] if rx else text
        if want == "has" and not hit:
            fails.append(f"missing «{label}» in {g}  [{why}]")
        elif want == "none" and hit:
            fails.append(f"«{label}» still in {len(hit)} page(s), e.g. {hit[0]}  [{why}]")
        elif want == "every" and len(hit) < len(fs):
            miss = sorted(set(fs) - set(hit))
            fails.append(f"«{label}» missing on {len(miss)} of {len(fs)} page(s), e.g. {miss[0]}  [{why}]")
    if slug == "hub":   # the homepage must describe the remakes that are actually in library/<slug>
        llms = open("hub/llms.txt", encoding="utf-8").read()
        for s in REMAKES:
            v5 = os.path.exists(f"library/{s}/how-to-use-this-book.html")
            listed = f"noblefathercreations.com/{s}/how-to-use-this-book" in llms
            if v5 != listed:
                fails.append(f"hub/llms.txt describes the {'v4' if v5 else 'v5'} {s} but library/{s} is {'v5' if v5 else 'v4'}: rebuild the homepage")
    dirty = subprocess.run(["git", "status", "--porcelain", "--", folder], capture_output=True, text=True).stdout.strip()
    if dirty:
        fails.append(f"uncommitted changes in {folder} ({len(dirty.splitlines())} files): commit the build before staging")
    return fails


def main(argv):
    m = sites()
    if not argv or argv == ["--list"]:
        print("slugs:", " ".join(sorted(m)))
        return 0
    want = sorted(m) if argv == ["--all"] else argv
    bad = 0
    for s in want:
        if s not in m:
            print(f"UNKNOWN {s}"); bad += 1; continue
        if s.startswith("fractal2") or s == "fractal-entertainment":
            print(f"SKIP  {s} (Fractal², outside this release)"); continue
        fails = run(s, m[s])
        print(f"{'PASS' if not fails else 'FAIL'}  {s}  ({m[s]})")
        for f in fails:
            print(f"      - {f}")
        bad += bool(fails)
    print(f"\n{len(want) - bad} pass, {bad} fail")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
