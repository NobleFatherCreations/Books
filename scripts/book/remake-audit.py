#!/usr/bin/env python3
"""Gate for a remade book's source files (Book Flow V4, Phase 3 and 3.5). Read-only.

  python3 scripts/book/remake-audit.py <slug> <file-stem>     check one source file, e.g. atwill 01-i-a
  python3 scripts/book/remake-audit.py <slug> --all            every file, plus the book-wide checks
  python3 scripts/book/remake-audit.py <slug> --all --written  only chapters that are written (no "TO WRITE")

Per chapter (FAIL stops acceptance, WARN is reported):
  header fields title/question/seo/short; short 35-70 words and holding the plan keyword; no "TO WRITE";
  the chapter opens with ::: summary; one ::: try; a handoff line with a ch: link after the try; a ::: sort recall;
  ## Sources with at least two entries; scene blocks open with the book's label line; every ch:, /playbook/ and
  sister-book link resolves; no legal claim without a place (US books: federal, a state, or a route to where-to-check);
  paragraphs over 90 words; reading grade; banned stock phrases; dashes per 1,000 words; heavy chapters link to safety.
Book-wide (--all): sentences or 7-word runs repeated in three or more chapters (the Long After joke x9 and the Weighing
refrain x47 lessons), and one safety wording per service.
Settings come from content/<slug>-v2/book.json "remake": scene_line, safety_slug, place_regex, legal_regex, exempt.
"""
import json, re, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/book"))
from common import main_body, blocks, words, grade, plain  # noqa: E402

BANNED = [r"it'?s important to", r"\bdelve", r"\bnavigat(e|ing) (the|this|these|your)", r"\bjourney\b", r"\bempower",
          r"you'?ve got this", r"\byou are valid\b", r"in today'?s", r"\blandscape\b", r"\bcrucial\b", r"game.?changer",
          r"\bunlock\b", r"\btapestry\b", r"\bseamless", r"\brobust\b", r"\bholistic\b", r"hold space", r"self-care journey",
          r"let'?s dive", r"\bembark", r"\btestament to\b", r"\bin conclusion\b", r"\bat the end of the day\b",
          r"\bnot just\b.{0,40}\bbut\b", r"\bit'?s not about\b.{0,40}\bit'?s about\b", r"\bleverage (your|this|it)\b"]
LEGAL_DEFAULT = (r"\b(illegal|unlawful|against the law|the law (says|allows|requires|lets|protects)|legally|statute|"
                 r"entitled to|(can|can't|cannot|may not|must) (legally )?(fire|dismiss|retaliate|pay|deduct|require)|"
                 r"overtime (pay|law)|minimum wage|protected (activity|class|characteristic)|retaliation is|"
                 r"has to pay|owe(s)? you|your rights?)\b")
PLACE_DEFAULT = (r"\b(federal|state|states|statewide|US|U\.S\.|United States|nationwide|American|Alabama|Alaska|Arizona|"
                 r"Arkansas|California|Colorado|Connecticut|Delaware|Florida|Georgia|Hawaii|Idaho|Illinois|Indiana|Iowa|"
                 r"Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|"
                 r"Nebraska|Nevada|New Hampshire|New Jersey|New Mexico|New York|North Carolina|North Dakota|Ohio|Oklahoma|"
                 r"Oregon|Pennsylvania|Rhode Island|South Carolina|South Dakota|Tennessee|Texas|Utah|Vermont|Virginia|"
                 r"Washington|West Virginia|Wisconsin|Wyoming|DC|Title VII|FLSA|NLRA|ADA|FMLA|OSHA|EEOC|NLRB|ADEA|PWFA|"
                 r"where you live|city|county)\b|ch:where-to-check")


def parse(path):
    out = []
    for block in re.split(r"^=== ", path.read_text(encoding="utf-8"), flags=re.M)[1:]:
        slug, rest = block.split("\n", 1)
        head, _, body = rest.partition("\n---\n")
        out.append((slug.strip(), dict(re.findall(r"^(\w+):\s*(.+)$", head, re.M)), body))
    return out


def link_ok(t, slugs):
    if t.startswith("ch:"):
        return t[3:].split("#")[0] in slugs
    if t.startswith("/playbook/"):
        s = t[len("/playbook/"):].split("#")[0].rstrip("/")
        return (ROOT / "instruments/playbook/site" / f"{s}.html").exists()
    m = re.match(r"^/([a-z0-9]+)/([^#?]*)", t)
    if m and (ROOT / "library" / m.group(1)).is_dir():
        page = m.group(2).rstrip("/") or "index"
        return (ROOT / "library" / m.group(1) / f"{page}.html").exists()
    return True


def check(slug, meta, body, plan, cfg, slugs, last_slug):
    F, W = [], []
    c = plan[slug]
    if "TO WRITE" in body or "TO WRITE" in meta.get("short", ""):
        return ["not written yet"], []
    ex = set(cfg.get("exempt", {}).get(slug, []))
    for k in ("title", "question", "seo", "short"):
        if not meta.get(k):
            F.append(f"header {k} missing")
    sw = len(meta.get("short", "").split())
    if meta.get("short") and not 35 <= sw <= 70:
        F.append(f"short is {sw} words (35-70)")
    kw = c.get("keyword", "")
    stop = {"a", "an", "the", "of", "to", "in", "at", "my", "is", "for", "on", "and", "or", "i", "if", "can", "what", "how", "do", "does", "your", "you", "was", "be"}
    sh = re.findall(r"[a-z0-9]+", meta.get("short", "").lower().replace("’", "'").replace("'", ""))
    need = [w for w in re.findall(r"[a-z0-9]+", kw.lower().replace("'", "")) if w not in stop]
    if kw and not all(any(x == w or x.startswith(w) or w.startswith(x) and len(x) > 3 for x in sh) for w in need):
        F.append(f"short lacks the words of keyword '{kw}'")   # every content word of the keyword, any order (pilot feedback: exact phrases read stiffly)
    fences = re.findall(r"^:::(.*)$", body, re.M)
    kinds = [f.strip().split(" ")[0] for f in fences if f.strip()]
    if len([f for f in fences if f.strip()]) != len([f for f in fences if not f.strip()]):
        F.append("unbalanced ::: fences")
    first = next((ln for ln in body.strip().split("\n") if ln.strip()), "")
    if "summary" not in ex and not first.startswith("::: summary"):
        F.append("does not open with ::: summary")
    if "try" not in ex and kinds.count("try") != 1:
        F.append(f"{kinds.count('try')} ::: try blocks (want 1)")
    if "sort" not in ex and "sort" not in kinds:
        F.append("no ::: sort recall")
    main, _, src = body.partition("\n## Sources")
    if "sources" not in ex:
        n_src = len(re.findall(r"^- ", src, re.M))
        if n_src < 2:
            F.append(f"Sources has {n_src} entries (want 2+)")
    if "handoff" not in ex and slug != last_slug:
        tail = main.split("\n:::\n")[-1] if "::: try" in main else main
        after_try = main[main.rfind("::: try"):] if "::: try" in main else ""
        after = after_try.split("\n:::", 1)[1] if "\n:::" in after_try else ""
        if "(ch:" not in after:
            F.append("no handoff ch: link after the try block")
    scene_line = cfg.get("scene_line")
    for m in re.finditer(r"^::: scene[^\n]*\n(.*)$", body, re.M):
        if scene_line and m.group(1).strip() != scene_line:
            F.append(f"scene label line is '{m.group(1).strip()[:50]}'")
    for t in re.findall(r"\]\(([^)\s]+)\)", body):
        if not link_ok(t, slugs):
            F.append(f"link does not resolve: {t}")
    mb = main_body(body)
    bl = blocks(mb)
    legal, place = re.compile(cfg.get("legal_regex", LEGAL_DEFAULT), re.I), re.compile(cfg.get("place_regex", PLACE_DEFAULT))
    sec_place, cur = {}, 0   # a legal line passes if its own H2 section names the place (writers' feedback: no "under federal law" in every sentence)
    for i, (kind, t) in enumerate(bl):
        if kind == "heading" and t.startswith("## "):
            cur = i
        sec_place.setdefault(cur, False)
        if place.search(t):
            sec_place[cur] = True
    secs, cur = [], 0
    for i, (kind, t) in enumerate(bl):
        if kind == "heading" and t.startswith("## "):
            cur = i
        secs.append(cur)
    for i, (kind, t) in enumerate(bl):
        n = len(words(t))
        if kind == "para" and n > 90:
            F.append(f"paragraph of {n} words")
        elif kind == "para" and n > 60:
            W.append(f"paragraph of {n} words")
        if kind in ("para", "label", "list") and legal.search(t) and not place.search(t) and not sec_place.get(secs[i]):
            F.append("legal claim with no place: " + re.sub(r"\s+", " ", plain(t))[:110])
    g = grade("\n".join(t for k, t in bl if k != "heading"))
    gmax = cfg["grade_max"].get(c["part"], cfg["grade_max"]["default"])
    if g > gmax + 1:
        F.append(f"reading grade {g:.1f} (max {gmax})")
    elif g > gmax:
        W.append(f"reading grade {g:.1f} (max {gmax})")
    low = plain(mb).lower()
    for b in BANNED:
        m = re.search(b, low)
        if m:
            F.append(f"stock phrase: '{m.group(0)}'")
    for rule in cfg.get("flags", []):   # book-specific phrasing the book was written to avoid (book.json remake.flags)
        if slug in rule.get("except", []):
            continue
        m = re.search(rule["re"], plain(mb), re.I)
        if m:   # "level": "warn" flags it for review without failing the chapter
            (W if rule.get("level") == "warn" else F).append(f"{rule['label']}: '{m.group(0)}'")
    nw = max(1, len(words(mb)))
    dashes = mb.count("—") + mb.count(" – ")
    if dashes * 1000 / nw > 3:
        F.append(f"{dashes} dashes in {nw} words (max 3 per 1,000)")
    safety = cfg.get("safety_slug")
    if c.get("heavy") and safety and slug != safety and f"(ch:{safety}" not in body:
        F.append(f"heavy chapter without a link to {safety}")
    return F, W


def book_wide(chs):
    """Repetition across chapters: whole sentences and 7-word runs found in three or more chapters."""
    sent_at, gram_at = defaultdict(set), defaultdict(set)
    for slug, body in chs:
        mb = main_body(body)
        mb = re.sub(r"^\*Made up[^\n]*$", "", mb, flags=re.M)
        # 2026-12-12: "a.m."/"p.m." are not sentence ends (link text like "The chatbot at 2 a.m." was split into a false repeat)
        for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\b([ap])\.m\.", r"\1m", plain(mb))):
            s = s.strip().lower()
            if len(s.split()) >= 5:
                sent_at[s].add(slug)
        w = [x.lower() for x in words(mb)]
        for i in range(len(w) - 6):
            gram_at[" ".join(w[i:i + 7])].add(slug)
    sents = sorted(((s, v) for s, v in sent_at.items() if len(v) >= 3), key=lambda x: -len(x[1]))
    grams = sorted(((s, v) for s, v in gram_at.items() if len(v) >= 3), key=lambda x: -len(x[1]))
    return sents, grams


def main(argv):
    slug = argv[1]
    D = ROOT / f"content/{slug}-v2"
    book = json.loads((D / "book.json").read_text())
    cfg = book.get("remake", {})
    cfg.setdefault("grade_max", {"default": 9})
    pj = json.loads((D / "plan.json").read_text())
    plan = {c["slug"]: c for c in pj["chapters"]}
    slugs = set(plan) | set(cfg.get("extra_pages", []))
    last_slug = cfg.get("last_slug", pj["chapters"][-1]["slug"])
    files = sorted(D.glob("[0-9][0-9]-*.md")) if "--all" in argv else [D / f"{argv[2]}.md"]
    fails = warns = written = 0
    chs = []
    for f in files:
        for s, meta, body in parse(f):
            if "--written" in argv and "TO WRITE" in body:
                continue
            F, W = check(s, meta, body, plan, cfg, slugs, last_slug)
            if F != ["not written yet"]:
                written += 1; chs.append((s, body))
            for x in F:
                print(f"FAIL {f.stem} {s}: {x}")
            for x in W:
                print(f"warn {f.stem} {s}: {x}")
            fails += len(F); warns += len(W)
    rep = 0
    if "--all" in argv and chs:
        sents, grams = book_wide(chs)
        allow = [re.sub(r"\b([ap])\.m\.", r"\1m", a.lower()) for a in cfg.get("repeat_ok", [])]
        for s, v in sents:
            if not any(a in s or s in a for a in allow):   # 2026-12-11: a piece of an allowed line counts too (the splitter cuts at 'a.m.')
                print(f"REPEAT sentence in {len(v)} chapters: '{s[:90]}' ({', '.join(sorted(v)[:4])}...)"); rep += 1
        allow_words = [re.sub(r"[^a-z0-9' ]", " ", a).split() for a in allow]
        for s, v in grams[:40]:
            # a 7-word run inside a required line (safety lines, scene label) is allowed
            if not any(a in s or s in " ".join(w) for a, w in zip(allow, allow_words)):
                print(f"repeat 7-word run in {len(v)} chapters: '{s}'")
    print(f"{written} chapters checked: {fails} failing, {warns} warnings" + (f", {rep} repeated sentences" if "--all" in argv else ""))
    sys.exit(1 if fails or rep else 0)


if __name__ == "__main__":
    main(sys.argv)
