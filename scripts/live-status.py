#!/usr/bin/env python3
"""What is actually live, right now, for every site.   python3 scripts/live-status.py [--only scale,loop] [--quick]

Reads the site list from sites.json (projects, hub, craftBusiness), fetches every built page from the live
site, and compares it byte for byte with the repo copy. Also reads the live cover page for the facts that keep
going stale: title, meta description, on-page version, "N tactics" / "N traditions" counts.

Writes (generated, never hand-edit):
  status/live-status.json   machine copy
  docs/STATUS.md            the page to read first in any session

Per site:  MATCH   every repo page is byte-identical to live
           DRIFT   some pages differ (live is older or newer than the repo; the list says which)
           DOWN    the cover page did not load
--quick checks the cover page only. Read-only: it never deploys or edits a page.
"""
import argparse, datetime, hashlib, json, os, re, subprocess, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S = json.loads((ROOT / "sites.json").read_text())
M = json.loads((ROOT / "site_manifest.json").read_text())
TACTICS = M.get("decoder_tactics")
TRADITIONS = 34          # current count of traditions (repo, Dec 2026); change here when it changes
UA = {"User-Agent": "nfc-live-status/1.0"}


def targets():
    out = [{"slug": "hub", "title": "Homepage", "url": "https://noblefathercreations.com",
            "base": "hub", "files": {"catalogue-redesign.html": "/"}, "version": S["hub"].get("version")}]
    rows = [(p.get("slug"), p) for p in S["projects"]] + \
           [(re.sub(r"\W+", "-", (p.get("title") or "").lower()).strip("-"), p) for p in S["craftBusiness"]]
    bases = {}
    for slug, p in rows:
        rp = p.get("repoPath")
        if not rp or not p.get("url") or not (ROOT / rp).exists():
            continue
        base = rp if (ROOT / rp).is_dir() else os.path.dirname(rp)
        bases[slug] = base.rstrip("/")
        out.append({"slug": slug, "title": p.get("title") or slug, "url": p["url"].rstrip("/"),
                    "base": base.rstrip("/"), "version": p.get("version"), "files": None})
    others = set(bases.values())
    for t in out:
        if t["files"] is not None:
            continue
        files = {}
        for r, ds, fs in os.walk(ROOT / t["base"]):
            rel = os.path.relpath(r, ROOT)
            ds[:] = [d for d in ds if not d.startswith(("_", ".")) and
                     os.path.join(rel, d) not in others]
            for f in fs:
                if f.endswith(".html"):
                    path = os.path.relpath(os.path.join(r, f), ROOT / t["base"])
                    files[path] = "/" if path == "index.html" else "/" + path
        t["files"] = files
    return out


def fetch(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:  # noqa: BLE001
        return f"error: {type(e).__name__}", b""


def md5(b):
    return hashlib.md5(b).hexdigest()


def facts(html):
    t = html.decode("utf-8", "replace")
    text = re.sub(r"\s+", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", t, flags=re.S))
    title = re.search(r"<title>(.*?)</title>", t, re.S)
    desc = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', t)
    ver = re.search(r"\bv(\d+(?:\.\d+)?)\s*(?:·|—|-|–)\s*\d{1,2}\s+\w+\s+20\d\d|\bv(\d+(?:\.\d+)?)\s*(?:·|—|-|–)\s*20\d\d-\d\d-\d\d", text)
    tac = sorted({int(n.replace(",", "")) for n in re.findall(r"\b(\d[\d,]{1,4})\s+tactics\b", text)})
    tra = sorted({int(n) for n in re.findall(r"\b(\d{1,3})\s+traditions\b", text)})
    f = {"title": title.group(1).strip() if title else None,
         "description": desc.group(1) if desc else None,
         "pageVersion": ("v" + (ver.group(1) or ver.group(2))) if ver else None,
         "tactics": tac, "traditions": tra,
         "beacon": "cloudflareinsights" in t}
    problems = []
    if not f["description"]:
        problems.append("no meta description")
    elif f["title"] and f["description"].count(f["title"].split("|")[0].split(":")[0].strip()) > 1:
        problems.append("meta description repeats the title")
    if TACTICS and any(n != TACTICS for n in tac if n > 200):
        problems.append(f"says {', '.join(map(str, tac))} tactics (should be {TACTICS})")
    if any(n != TRADITIONS for n in tra if n > 10):
        problems.append(f"says {', '.join(map(str, tra))} traditions (should be {TRADITIONS})")
    if f["beacon"]:   # owner 2026-12-18: no tracking of any kind; a live beacon now means the page needs a redeploy
        problems.append("tracking beacon still live (owner removed all tracking 2026-12-18)")
    f["problems"] = problems
    return f


def check(t, quick):
    files = t["files"] if not quick else {k: v for k, v in t["files"].items() if v == "/"}
    if not files:
        files = dict(list(t["files"].items())[:1])
    jobs = []
    for path, urlpath in files.items():
        local = (ROOT / t["base"] / path).read_bytes()
        jobs.append((path, t["url"] + urlpath, local))
    with ThreadPoolExecutor(16) as ex:
        res = list(ex.map(lambda j: (j[0], j[1], j[2], *fetch(j[1])), jobs))
    differ, missing, cover = [], [], None
    for path, url, local, status, live in res:
        if urlpath_is_cover(path, t):
            cover = (status, live)
        if status != 200:
            missing.append(f"{path} ({status})")
        elif md5(local) != md5(live):
            differ.append(path)
    if cover is None or cover[0] != 200:
        state = "DOWN"
        f = {"problems": ["cover page did not load"]}
    else:
        state = "MATCH" if not differ and not missing else "DRIFT"
        f = facts(cover[1])
    return {"slug": t["slug"], "title": t["title"], "url": t["url"], "repo": t["base"],
            "ledgerVersion": t["version"], "state": state, "pagesChecked": len(jobs),
            "pagesDiffer": differ, "pagesMissingLive": missing, **f}


def urlpath_is_cover(path, t):
    return t["files"].get(path) == "/"


def stranded_branches():
    """Remote branches holding commits this branch does not have: work that will be lost or go stale."""
    sh = lambda *a: subprocess.run(a, cwd=ROOT, capture_output=True, text=True).stdout
    sh("git", "fetch", "-q", "origin")
    out = []
    for b in sh("git", "branch", "-r").split():
        if "->" in b or b == "origin/HEAD" or not b.startswith("origin/"):
            continue
        n = sh("git", "rev-list", "--count", "HEAD.." + b).strip()
        if n and n != "0":
            out.append((b, int(n), sh("git", "log", "-1", "--format=%cs %s", b).strip()[:110]))
    return out


def write(rows, quick):
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    (ROOT / "status").mkdir(exist_ok=True)
    (ROOT / "status/live-status.json").write_text(json.dumps({"checked": now, "quick": quick, "sites": rows}, indent=1))
    L = [f"# Live status — generated {now}", "",
         "Generated by `python3 scripts/live-status.py`. Do not edit by hand; re-run it.",
         "This page is the truth about what is live. Any note, handoff or audit older than the time above",
         "may be stale on live state; trust this page over it. Open work lives in `docs/OPEN-ITEMS.md`.", "",
         "| Site | State | Pages differ / checked | Ledger version | On-page version | Live problems |",
         "|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| [{r['title']}]({r['url']}) | **{r['state']}** | {len(r['pagesDiffer']) + len(r['pagesMissingLive'])} / {r['pagesChecked']} "
                 f"| {r['ledgerVersion'] or '–'} | {r.get('pageVersion') or '–'} | {'; '.join(r.get('problems', [])) or 'none'} |")
    L += ["", "## Drift detail", ""]
    for r in rows:
        if r["state"] != "MATCH":
            L.append(f"**{r['title']}** (`{r['repo']}`): " +
                     (f"{len(r['pagesDiffer'])} differ: {', '.join(r['pagesDiffer'][:12])}{' …' if len(r['pagesDiffer']) > 12 else ''}. " if r['pagesDiffer'] else "") +
                     (f"Missing live: {', '.join(r['pagesMissingLive'][:8])}." if r['pagesMissingLive'] else ""))
            L.append("")
    L += ["DRIFT means repo and live differ. Usually the repo has unshipped fixes (it needs a redeploy you name),",
          "but it can also mean someone deployed from somewhere else. Check `sites.json` → changelog before deploying."]
    sb = stranded_branches()
    L += ["", "## Branches with work this branch does not have", ""]
    L += [f"- `{b}`: {n} commit(s), last: {s}. Merge it (`git merge {b}`) before trusting anything above." for b, n, s in sb] or \
         ["None. Every branch on GitHub is merged into this one."]
    (ROOT / "docs/STATUS.md").write_text("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    only = set(filter(None, a.only.split(",")))
    rows = []
    for t in targets():
        if only and t["slug"] not in only:
            continue
        r = check(t, a.quick)
        rows.append(r)
        print(f"{r['state']:5}  {r['slug']:24} {len(r['pagesDiffer']) + len(r['pagesMissingLive'])}/{r['pagesChecked']}  "
              f"{'; '.join(r.get('problems', []))}", flush=True)
    if rows and all(r["state"] == "DOWN" for r in rows):
        # Every site unreachable means THIS machine cannot see the web (a blocked network), not that the sites are down.
        # Writing it would replace the last real check with a false "all DOWN".
        print("every site unreachable from here: docs/STATUS.md left as it was (run from a session whose network allows the sites)")
        return 3
    if only:   # keep the other sites' rows from the last full check
        try:
            old = json.load(open(ROOT / "status/live-status.json"))["sites"]
            mine = {r["slug"] for r in rows}
            rows = [r if r["slug"] not in mine else next(x for x in rows if x["slug"] == r["slug"]) for r in old] + \
                   [r for r in rows if r["slug"] not in {o["slug"] for o in old}]
        except (OSError, KeyError, ValueError):
            pass
    write(rows, a.quick)
    print("wrote docs/STATUS.md and status/live-status.json")


if __name__ == "__main__":
    sys.exit(main())
