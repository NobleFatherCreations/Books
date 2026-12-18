#!/usr/bin/env python3
"""Build or refresh the book index: one SQLite FTS5 file holding every passage of every book, its sources and the notes.

    python3 scripts/lib_index.py            # incremental: only files whose size/mtime changed (a full build if no index)
    python3 scripts/lib_index.py --full     # rebuild from scratch
    python3 scripts/lib_index.py --file PATH [PATH...]   # refresh just these files (the PostToolUse hook uses this)

What is indexed (kind):
  book    built pages of every site in sites.json (projects + craft) and Fractal² (library/fractal2/site), chunked by heading
  source  book sources that pages are generated from (content/scale-v2, content/longafter-v2, ...), with LINE NUMBERS
  notes   MEMORY.md, BOOKS.md, CLAUDE.md, docs/**/*.md, content/design/OWNER-TASTE.md, with line numbers
  concept the Pattern Decoder's tactics and patterns (name, aliases, credit) so a term can be traced across all books

The index lives at .cache/library.db (git-ignored, ~1 minute to build, rebuilt automatically at session start).
Query it with scripts/lib_query.py. Read-only on the repo.
"""
import argparse, csv, glob, hashlib, html, json, os, re, sqlite3, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / ".cache" / "library.db"
CHUNK = 1400
SKIP_DIRS = ("_undeployed", "/f/", "/og/", "/assets/", "/statues/", "node_modules")

SOURCES = ["content/scale-v2/*.md", "content/longafter-v2/*.md", "content/wook-new-chapters/**/*.md",
           "content/fractal/**/*.md", "content/fractal2/**/*.md", "content/sacred-divide/**/*.md", "content/prose/*.md",
           "content/about.md", "content/festie-new-guides/**/*.md"]
NOTES = ["MEMORY.md", "archive/MEMORY-*.md", "BOOKS.md", "CLAUDE.md", "docs/**/*.md", "content/design/OWNER-TASTE.md", "content/scale-v2/review/*.md"]


def sites():
    s = json.loads((ROOT / "sites.json").read_text())
    out = []
    for p in s["projects"] + s["craftBusiness"]:
        rp = p.get("repoPath")
        if not rp or not (ROOT / rp).exists():
            continue
        base = rp if (ROOT / rp).is_dir() else os.path.dirname(rp)
        slug = p.get("slug") or re.sub(r"\W+", "-", (p.get("title") or base).lower()).strip("-")
        out.append((slug, p.get("title") or slug, base.rstrip("/"), (p.get("url") or "").rstrip("/")))
    out.append(("fractal2", "Fractal² (undeployed parts included)", "library/fractal2/site", "https://noblefathercreations.com/fractal2"))
    return out


HOUSE_RE = re.compile(r'(?is)<(nav|div|aside)[^>]*(?:id|class)="[^"]*(?:house|nh-|catalogue-drawer|seal-menu)[^"]*".*?</\1>')


def clean(t):
    t = re.sub(r"(?is)<(style|svg|noscript|template)\b.*?</\1>", " ", t)
    t = re.sub(r"(?is)<script[^>]*application/ld\+json.*?</script>", " ", t)
    t = re.sub(r"data:[a-z/+.-]+;base64,[A-Za-z0-9+/=]+", " ", t)
    t = t.replace("\\u2019", "’").replace("\\u2014", "—").replace("\\n", "\n").replace("\\'", "'").replace('\\"', '"')
    t = re.sub(r"(?s)<!--.*?-->", " ", t)
    return t


def html_chunks(path):
    raw = path.read_text(encoding="utf-8", errors="ignore")
    if len(raw) > 40_000_000:
        return []
    raw = HOUSE_RE.sub(" ", clean(raw))
    title = re.search(r"(?is)<title>(.*?)</title>", raw)
    title = html.unescape(re.sub(r"\s+", " ", title.group(1))).strip() if title else path.stem
    parts = re.split(r"(?is)(<h[1-4][^>]*>.*?</h[1-4]>)", raw)
    out, head, anchor = [], title, ""
    for part in parts:
        m = re.match(r"(?is)<h[1-4]([^>]*)>(.*?)</h[1-4]>", part)
        if m:
            head = html.unescape(re.sub(r"<[^>]+>|\s+", " ", m.group(2))).strip()[:160] or head
            a = re.search(r'id="([^"]+)"', m.group(1)); anchor = a.group(1) if a else ""
            continue
        txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", part))).strip()
        if len(txt) < 40:
            continue
        for i in range(0, len(txt), CHUNK):
            out.append((head, anchor, None, txt[i:i + CHUNK + 150]))
    return title, out


def md_chunks(path):
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    out, head, buf, start = [], path.stem, [], 1
    def flush(end):
        txt = re.sub(r"\s+", " ", " ".join(buf)).strip()
        if len(txt) >= 40:
            for i in range(0, len(txt), CHUNK):
                out.append((head, "", start, txt[i:i + CHUNK + 150]))
    for n, l in enumerate(lines, 1):
        if re.match(r"^(#{1,4} |=== )", l):
            flush(n); buf, start = [], n
            head = l.lstrip("#= ").strip()[:160]
        else:
            buf.append(l)
        if sum(len(b) for b in buf) > CHUNK * 2:
            flush(n); buf, start = [], n + 1
    flush(len(lines))
    return path.stem, out


def schema(c):
    c.executescript("""
    CREATE TABLE IF NOT EXISTS files(path TEXT PRIMARY KEY, kind TEXT, book TEXT, title TEXT, url TEXT, sig TEXT);
    CREATE VIRTUAL TABLE IF NOT EXISTS passages USING fts5(text, head, path UNINDEXED, book UNINDEXED, kind UNINDEXED,
        line UNINDEXED, anchor UNINDEXED, url UNINDEXED, tokenize='porter unicode61');
    CREATE TABLE IF NOT EXISTS concepts(name TEXT, slug TEXT, kind TEXT, aliases TEXT, credit TEXT, line TEXT);
    CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY, v TEXT);
    """)


def wanted():
    """Every file to index -> (kind, book, url)."""
    w = {}
    for slug, title, base, url in sites():
        for p in (ROOT / base).rglob("*.html"):
            rel = p.relative_to(ROOT).as_posix()
            if any(s in "/" + rel for s in SKIP_DIRS) or (slug != "fractal2" and "library/fractal2/" in rel):
                continue
            if slug == "fractal" and "/sectors/" in rel and "/site/" in rel:
                continue   # indexed under fractal-entertainment
            page = p.relative_to(ROOT / base).as_posix()
            u = url + ("/" if page == "index.html" else "/" + page[:-5])
            w.setdefault(rel, ("book", slug, u))
    for pat in SOURCES:
        for p in glob.glob(str(ROOT / pat), recursive=True):
            rel = Path(p).relative_to(ROOT).as_posix()
            w.setdefault(rel, ("source", rel.split("/")[1], ""))
    for pat in NOTES:
        for p in glob.glob(str(ROOT / pat), recursive=True):
            rel = Path(p).relative_to(ROOT).as_posix()
            if "/handoff-2026-12-08/" in rel:
                continue   # copies of docs already indexed
            w.setdefault(rel, ("notes", "notes", ""))
    return w


def sig(p):
    st = p.stat(); return f"{st.st_size}:{int(st.st_mtime)}"


def index_file(c, rel, kind, book, url):
    p = ROOT / rel
    c.execute("DELETE FROM passages WHERE path=?", (rel,)); c.execute("DELETE FROM files WHERE path=?", (rel,))
    if not p.exists():
        return 0
    title, chunks = (html_chunks(p) or ("", [])) if rel.endswith(".html") else md_chunks(p)
    seen = set(); n = 0
    for head, anchor, line, txt in chunks:
        h = hashlib.md5(txt.encode()).hexdigest()
        if h in seen:
            continue
        seen.add(h); n += 1
        c.execute("INSERT INTO passages(text,head,path,book,kind,line,anchor,url) VALUES(?,?,?,?,?,?,?,?)",
                  (txt, head, rel, book, kind, line, anchor, url))
    c.execute("INSERT INTO files VALUES(?,?,?,?,?,?)", (rel, kind, book, title, url, sig(p)))
    return n


def concepts(c):
    c.execute("DELETE FROM concepts")
    singles = ROOT / "content/decoder-v20/playbook_singles.json"
    if not singles.exists():
        return
    ap = ROOT / "content/decoder-v21/aliases.json"
    alias = {k: v for k, v in json.loads(ap.read_text()).items() if not k.startswith("_")} if ap.exists() else {}
    credit = {}
    tp = ROOT / "content/decoder-v20/attributions.tsv"
    if tp.exists():
        for l in tp.read_text(encoding="utf-8").splitlines():
            if l.startswith("#") or "|" not in l:
                continue
            f = [x.strip() for x in l.split("|")]
            credit[f[0].lower()] = f[2] if len(f) > 2 else ""
    for line, items in json.loads(singles.read_text()).items():
        for name in items:
            slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
            c.execute("INSERT INTO concepts VALUES(?,?,?,?,?,?)",
                      (name, slug, "tactic", "|".join(alias.get(name, [])), credit.get(name.lower(), ""), line))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--full", action="store_true"); ap.add_argument("--file", nargs="*")
    a = ap.parse_args()
    DB.parent.mkdir(exist_ok=True)
    if a.full and DB.exists():
        DB.unlink()
    c = sqlite3.connect(DB); schema(c)
    t0 = time.time(); w = wanted()
    if a.file:
        todo = []
        for f in a.file:
            rel = Path(f).resolve().relative_to(ROOT).as_posix() if os.path.isabs(f) else f
            if rel in w:
                todo.append(rel)
        if not todo:
            return
    else:
        have = dict(c.execute("SELECT path, sig FROM files"))
        todo = [r for r in w if have.get(r) != sig(ROOT / r)]
        for gone in set(have) - set(w):
            c.execute("DELETE FROM passages WHERE path=?", (gone,)); c.execute("DELETE FROM files WHERE path=?", (gone,))
    n = 0
    for rel in todo:
        n += index_file(c, rel, *w[rel])
    if not a.file:
        concepts(c)
    c.execute("INSERT OR REPLACE INTO meta VALUES('built', ?)", (time.strftime("%Y-%m-%d %H:%M"),))
    c.commit()
    tot = c.execute("SELECT count(*) FROM passages").fetchone()[0]
    if not a.file or len(todo) > 3:
        print(f"indexed {len(todo)} file(s), {n} passages in {time.time() - t0:.0f}s; index holds {tot} passages -> {DB.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
