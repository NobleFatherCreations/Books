#!/usr/bin/env python3
"""Ask the book index instead of opening books.   (index: scripts/lib_index.py -> .cache/library.db)

  python3 scripts/lib_query.py "trauma bond"                  top passages, every book (compact: book, heading, file:line, url, snippet)
  python3 scripts/lib_query.py "trauma bond" --book scale,longafter
  python3 scripts/lib_query.py "who coined perspecticide" --kind notes      search MEMORY/docs/handoffs instead of re-reading them
  python3 scripts/lib_query.py --where "coercive control"     which books use a term, how often, one example each (cross-book map)
  python3 scripts/lib_query.py --concept DARVO                a Decoder tactic: credit, aliases, and where every book uses it
  python3 scripts/lib_query.py --edit "safety plan" --book longafter-v2    source file + LINE to open with Read offset/limit
  python3 scripts/lib_query.py --stats

Options: -n N results (default 8), --phrase (exact phrase), --raw (FTS5 syntax: AND OR NOT NEAR "...").
Output is short on purpose: open only the window you need (Read with offset/limit around the line given).
"""
import argparse, re, sqlite3, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / ".cache" / "library.db"


def fts(q, phrase=False, raw=False):
    if raw:
        return q
    if phrase:
        return '"' + q.replace('"', "") + '"'
    toks = [t for t in re.findall(r"[\w'’-]+", q) if t.lower() not in {"the", "a", "an", "of", "in", "and", "or", "to", "is", "who", "what", "where", "how", "did", "does"}]
    return " ".join('"' + t + '"' for t in toks) or '""'


def snippet(c, rowid_where, args):
    return c.execute(f"SELECT book, kind, head, path, line, anchor, url, snippet(passages, 0, '[', ']', ' … ', 28) "
                     f"FROM passages WHERE {rowid_where} ORDER BY rank LIMIT ?", args).fetchall()


def show(rows):
    for book, kind, head, path, line, anchor, url, snip in rows:
        loc = f"{path}:{line}" if line else path + (f"#{anchor}" if anchor else "")
        print(f"- [{book}/{kind}] {head[:70]}\n  {loc}{('  ' + url) if url and kind == 'book' else ''}\n  {snip}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", nargs="?")
    ap.add_argument("--book"); ap.add_argument("--kind"); ap.add_argument("-n", type=int, default=8)
    ap.add_argument("--phrase", action="store_true"); ap.add_argument("--raw", action="store_true")
    ap.add_argument("--where"); ap.add_argument("--concept"); ap.add_argument("--edit"); ap.add_argument("--stats", action="store_true")
    a = ap.parse_args()
    if not DB.exists():
        subprocess.run([sys.executable, str(ROOT / "scripts/lib_index.py")], check=True)
    c = sqlite3.connect(DB)
    filt, args = [], []
    if a.book:
        bs = a.book.split(","); filt.append("book IN (%s)" % ",".join("?" * len(bs))); args += bs
    if a.kind:
        filt.append("kind = ?"); args.append(a.kind)
    extra = "".join(" AND " + f for f in filt)

    if a.stats:
        print("built:", c.execute("SELECT v FROM meta WHERE k='built'").fetchone()[0])
        for r in c.execute("SELECT kind, book, count(*) FROM passages GROUP BY 1,2 ORDER BY 1,3 DESC"):
            print(f"  {r[0]:7} {r[1]:26} {r[2]}")
        return

    if a.where or a.concept:
        terms = [a.where] if a.where else []
        if a.concept:
            row = c.execute("SELECT name, aliases, credit, line FROM concepts WHERE name LIKE ? ORDER BY length(name) LIMIT 1", (f"%{a.concept}%",)).fetchone()
            if row:
                print(f"{row[0]}  (Decoder line: {row[3]})\n  credit: {row[2] or '–'}\n  also called: {row[1].replace('|', ', ') or '–'}")
                terms = [row[0]] + [x for x in row[1].split("|") if x]
            else:
                terms = [a.concept]; print(f"(not a Decoder tactic; searching the phrase)")
        q = " OR ".join('"' + t.replace('"', '') + '"' for t in terms)
        rows = c.execute(f"SELECT book, kind, count(*) FROM passages WHERE passages MATCH ?{extra} GROUP BY book, kind ORDER BY 3 DESC", [q] + args).fetchall()
        print(f"\nwhere {' / '.join(terms)} appears (passages per book):")
        for book, kind, n in rows:
            ex = snippet(c, f"passages MATCH ? AND book = ? AND kind = ?", [q, book, kind, 1])
            loc = ex[0][3] + (f":{ex[0][4]}" if ex and ex[0][4] else "") if ex else ""
            print(f"  {book:24} {kind:7} {n:5}   e.g. {loc}")
        return

    if a.edit:
        q = fts(a.edit, a.phrase, a.raw)
        rows = snippet(c, "passages MATCH ? AND kind = 'source'" + extra, [q] + args + [a.n])
        if not rows:
            print("no source passage; the book may be generated from code or data (see docs/handoff-2026-12-08/04-REFERENCES.md). Built page hits:")
            rows = snippet(c, "passages MATCH ? AND kind = 'book'" + extra, [q] + args + [a.n])
        show(rows)
        return

    if not a.q:
        ap.print_help(); return
    show(snippet(c, "passages MATCH ?" + extra, [fts(a.q, a.phrase, a.raw)] + args + [a.n]))


if __name__ == "__main__":
    main()
