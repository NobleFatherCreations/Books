#!/usr/bin/env python3
"""/sources: one master list of every source in every book, built from the books' own built pages.

Run: python3 scripts/seo/build_sources.py      (writes hub/sources.html; build_site.py also calls it)
     python3 scripts/seo/build_sources.py --check   (completeness report only)

Two parts:
  1. Who named what: every term credit (Pattern Decoder sources page, the "Where the name comes from" lines in
     The Fractal, The Sacred Divide and The Sovereign Divine Feminine, the Codex's methodology list), merged by term.
  2. Works cited: every bibliographic entry (the remakes' and The Weighing's Sources pages, The Long After's
     all-sources page, The Fracture's episode citations, each Sacred Divide tradition's source list), merged when two
     books cite the same work (same DOI, else same address, else the same words), with every chapter that cites it.
Nothing is typed by hand: rerun after any book changes. Books with no bibliography (credits only) are named on the page.
"""
import html
import json
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo_common as S

LIB = S.ROOT / "library"
HUB = S.ROOT / "hub"
NAMES = {"faith": "The Sacred Divide", "children": "Playground Protectors", "feminine": "The Sovereign Divine Feminine",
         "fractal": "The Fractal", "fracture": "The Fracture", "wook": "The Festie Codex", "festival": "The Festie Bible",
         "longafter": "The Long After", "silence": "The Silence", "repair": "The Repair", "atwill": "At Will",
         "slowtake": "The Slow Take", "loop": "The Loop", "scale": "The Weighing", "playbook": "Pattern Decoder"}
# Books whose chapter pages are built in the repo but not yet live: cite the book, not the chapter, until deployed.
NOT_LIVE_PAGES = {"repair"}
SKIP = {"index.html", "contents.html", "search.html", "all.html", "sources.html", "all-sources.html", "codex.html"}


def text(s):
    """Inner HTML to plain text (keeps nothing but words)."""
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s))).strip()


def clean_inline(s):
    """Keep <em>/<i> as <em>, drop every other tag, unescape then re-escape safely."""
    s = re.sub(r"<(/?)(?:em|i)\b[^>]*>", lambda m: "\x00" + m.group(1) + "em\x01", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.escape(html.unescape(re.sub(r"\s+", " ", s)).strip(), quote=False)
    return s.replace("\x00", "<").replace("\x01", ">")


def title_of(h):
    m = re.search(r'<meta property="og:title" content="([^"]*)"', h) or re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
    t = text(m.group(1)) if m else ""
    return re.split(r" \| | · | — The ", t)[0].strip()


def chapter_title(h):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
    return text(m.group(1)) if m else title_of(h)


# ---------------------------------------------------------------- works cited
def works():
    """Yield (book, text_html, url_or_None, [(page_title, page_url)])."""
    out = []
    # Sources pages with "Cited in" spans: the five remakes and The Weighing.
    for b in ("silence", "atwill", "slowtake", "loop", "repair", "scale"):
        h = S.read(LIB / b / "sources.html")
        for li in re.findall(r"<li>(.*?)</li>", h, re.S):
            if 'class="cited"' not in li:
                continue
            body, cited = li.split('<span class="cited">', 1)
            urls = re.findall(r'<a href="(https?://[^"]+)"', body)
            body = re.sub(r'\s*<a href="https?://[^"]+"[^>]*>.*?</a>', "", body)
            refs = re.findall(r'<a href="(/[^"]+)">(.*?)</a>', cited)
            out.append((b, clean_inline(body), urls or None, [(text(t), u) for u, t in refs]))
    # Pattern Decoder: each tactic page's "Research behind this" list.
    for f in sorted((S.ROOT / "instruments/playbook/site").glob("*.html")):
        h = S.read(f)
        m = re.search(r'<h2>Research behind this</h2>.*?<ul class="src">(.*?)</ul>', h, re.S)
        if not m:
            continue
        page = (chapter_title(h), f"/playbook/{f.stem}")
        for li in re.findall(r"<li>(.*?)</li>", m.group(1), re.S):
            urls = re.findall(r'<a href="(https?://[^"]+)"', li)
            body = re.sub(r'<span class="lab">.*?</span>', "", li)
            body = re.sub(r'\s*<a href="https?://[^"]+"[^>]*>.*?</a>', "", body)
            out.append(("playbook", clean_inline(body), urls or None, [page]))
    # The Long After: all-sources.html, plain li with "Cited in:".
    h = S.read(LIB / "longafter/all-sources.html")
    for li in re.findall(r"<li>(.*?)</li>", h, re.S):
        if "Cited in:" not in li:
            continue
        body, cited = li.split("Cited in:", 1)
        urls = re.findall(r'<a href="(https?://[^"]+)"', body)
        body = re.sub(r'\s*<a href="https?://[^"]+"[^>]*>.*?</a>', "", body)
        refs = re.findall(r'<a href="(/[^"]+)">(.*?)</a>', cited)
        out.append(("longafter", clean_inline(body), urls or None, [(text(t), u) for u, t in refs]))
    # The Long After: every chapter's own "Sources for this page" list too (its all-sources page missed a few).
    for f in sorted((LIB / "longafter").glob("*.html")):
        if f.name in SKIP:
            continue
        h = S.read(f)
        m = re.search(r"Sources for this page</(?:h2|summary)>(.*?)</(?:details|section)>", h, re.S)
        if not m:
            continue
        page = (chapter_title(h), f"/longafter/{f.stem}")
        for li in re.findall(r"<li>(.*?)</li>", m.group(1), re.S):
            urls = re.findall(r'<a href="(https?://[^"]+)"', li)
            body = re.sub(r'\s*<a href="https?://[^"]+"[^>]*>.*?</a>', "", li)
            out.append(("longafter", clean_inline(body), urls or None, [page]))
    # The Fracture: <cite> on each episode page, its verified link right after.
    for f in sorted((LIB / "fracture").glob("*.html")):
        if f.name in SKIP:
            continue
        h = S.read(f)
        page = (chapter_title(h), f"/fracture/{f.stem}")
        for c, u in re.findall(r'<cite>(.*?)</cite>(?:\s*<a href="(https?://[^"]+)")?', h, re.S):   # one link per cite
            out.append(("fracture", clean_inline(c), u or None, [page]))
    # The Fracture: the full "Sources & Citations" list on its front page (holds a few sources no episode page shows).
    h = S.read(LIB / "fracture/index.html")
    sec = h[h.find('id="sources"'):]
    sec = sec[:sec.find("</section>")]
    for gid, ept, body in re.findall(r'<div class="src-group" id="([^"]+)"><p class="src-ep">.*?<span class="src-ep-t">(.*?)</span>.*?</p>(.*?)</ol>', sec, re.S):
        if "coined" in ept:
            continue   # the terms list is read in credits()
        for li in re.findall(r"<li[^>]*>(.*?)</li>", body, re.S):
            urls = re.findall(r'<a[^>]*href="(https?://[^"]+)"', li)
            li = re.sub(r'\s*<a[^>]*href="https?://[^"]+"[^>]*>.*?</a>', "", li)
            out.append(("fracture", clean_inline(li), urls or None, [(text(ept), f"/fracture#{gid}")]))
    # The Weighing: each chapter's own "Sources for this page" list too.
    for f in sorted((LIB / "scale").glob("*.html")):
        if f.name in SKIP:
            continue
        h = S.read(f)
        m = re.search(r'<details class="sources">.*?<ul>(.*?)</ul>', h, re.S)
        if not m:
            continue
        page = (chapter_title(h), f"/scale/{f.stem}")
        for li in re.findall(r"<li>(.*?)</li>", m.group(1), re.S):
            urls = re.findall(r'<a href="(https?://[^"]+)"', li)
            body = re.sub(r'\s*<a href="https?://[^"]+"[^>]*>.*?</a>', "", li)
            out.append(("scale", clean_inline(body), urls or None, [page]))
    # The Sacred Divide: each tradition page's #sources list.
    for f in sorted((LIB / "faith").glob("*.html")):
        if f.name in SKIP:
            continue
        h = S.read(f)
        m = re.search(r'<section[^>]*id="sources".*?</section>', h, re.S)
        if not m:
            continue
        page = (chapter_title(h), f"/faith/{f.stem}")
        lis = [li for ol in re.findall(r"<ol\b.*?</ol>", m.group(0), re.S) for li in re.findall(r"<li\b[^>]*>(.*?)</li>", ol, re.S)]
        for li in lis:
            urls = re.findall(r'<a[^>]*href="(https?://[^"]+)"', li)
            body = re.sub(r'\s*<a[^>]*href="https?://[^"]+"[^>]*>.*?</a>', "", li)
            body = re.sub(r"\s*[—–]\s*$", "", clean_inline(body))
            out.append(("faith", body, urls or None, [page]))
    return out


def norm_text(s):
    s = text(s).lower().replace("’", "'")
    s = re.sub(r"https?://\S+", "", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()[:160]


def norm_text_full(s):
    s = text(s).lower().replace("’", "'")
    s = re.sub(r"https?://\S+", "", s)
    return re.sub(r"[^a-z0-9]+", " ", s)


def norm_url(u):
    u = u.strip().rstrip(".,;)")
    m = re.search(r"(10\.\d{4,9}/\S+)", u)
    if m and "doi" in u.lower():
        return "doi:" + m.group(1).lower()
    return "url:" + re.sub(r"^https?://(www\.)?", "", u.lower()).rstrip("/")


def doi_in(t):
    m = re.search(r"\b(10\.\d{4,9}/[^\s<\"]+)", t)
    return ("doi:" + m.group(1).rstrip(".,;)").lower()) if m else None


STOP = set("checked read updated accessed retrieved january february march april june july august september october "
           "november december 2024 2025 2026 legal information institute cornell school home page".split())


COMMON = set()  # words in many citations (agency names, "national", "violence"): filled by merge(), ignored when matching


def words(t):
    return {w for w in norm_text_full(t).split() if len(w) > 3 and w not in STOP and w not in COMMON}


def similar(a, b):
    """Same work in different wording: most of the shorter entry's words are in the longer one."""
    return close(words(a), words(b))


def close(wa, wb):
    if len(wa) < 3 or len(wb) < 3:
        return False
    return len(wa & wb) / min(len(wa), len(wb)) >= 0.8


# Whose wording leads when books share a work: the formal reference styles first, annotated notes last.
PRIORITY = ["scale", "longafter", "repair", "silence", "atwill", "slowtake", "loop", "playbook", "faith", "fracture"]
SECONDARY = re.compile(r"\bciting\b|\(on |\babstract of\b|\breview of\b|\brecord for\b|\bcatalog record\b|\bsummary\b|\breviewed in\b|\bdefining\b", re.I)
LAW = re.compile(r"U\.S\.C|U\.S\. Code|§|\bCode\b|\bStat\b|\bAct\b|C\.F\.R|\bCFR\b|v\. ", re.I)


def fuzzy(ents):
    """Second pass: the same paper or book cited in two styles (no shared DOI or address). Same years, at least six
    content words, and 80% of the shorter one's words in the longer. Laws and cases are never fuzzy-merged."""
    out, by_year = [], {}
    for e in ents:
        t = text(e["text"])
        yrs = frozenset(re.findall(r"\b(1[89]\d\d|20\d\d)\b", t))
        w = words(t)
        hit = None
        loose = set(e["cites"]) != {"faith"}
        if loose and yrs and len(w) >= 3 and not LAW.search(t) and not SECONDARY.search(t):
            for x in by_year.get(yrs, []):
                if set(x["cites"]) != {"faith"} and not SECONDARY.search(text(x["text"])) and close(w, x["_w"]):
                    hit = x
                    break
        if hit is None:
            e["_w"] = w
            out.append(e)
            if yrs:
                by_year.setdefault(yrs, []).append(e)
            continue
        if e["rank"] < hit["rank"]:
            hit["text"], hit["rank"] = e["text"], e["rank"]
        hit["url"] = hit["url"] or e["url"]
        for k, v in e["urls"].items():
            hit["urls"].setdefault(k, v)
        hit["texts"].update(e["texts"])
        for b, pages in e["cites"].items():
            for u, n in pages.items():
                hit["cites"].setdefault(b, OrderedDict()).setdefault(u, n)
    return out


def merge(rows):
    """Merge rows citing the same work: the same DOI, or the same words, or the same address with near-identical
    wording. A shared address alone is not enough (one bibliography page can stand behind several studies)."""
    from collections import Counter
    df = Counter(w for r in rows for w in {w for w in norm_text_full(r[1]).split() if len(w) > 3})
    COMMON.clear()
    COMMON.update(w for w, n in df.items() if n >= 25)
    ents, by_key, by_url = [], {}, {}
    for b, t, u, refs in rows:
        ulist = u if isinstance(u, list) else ([u] if u else [])
        u = ulist[0] if ulist else None
        doi = doi_in(t) or (norm_url(u) if u and "doi" in u.lower() else None)
        if SECONDARY.search(text(t)):
            doi = None
        tk = "txt:" + norm_text(t)
        uk = norm_url(u) if u else None
        e = by_key.get(doi) if doi else None
        e = e or by_key.get(tk)
        if e is None and uk and b != "faith":
            yrs = set(re.findall(r"\b(1[89]\d\d|20[01]\d)\b", text(t)))
            e = next((x for x in by_url.get(uk, []) if similar(x["text"], t)
                      and yrs == set(re.findall(r"\b(1[89]\d\d|20[01]\d)\b", text(x["text"])))
                      and bool(SECONDARY.search(text(t))) == bool(SECONDARY.search(text(x["text"])))), None)
        if e is None:
            e = {"text": t, "url": u, "cites": OrderedDict(), "texts": OrderedDict(), "urls": OrderedDict()}
            ents.append(e)
        if doi:
            by_key.setdefault(doi, e)
        by_key.setdefault(tk, e)
        if uk:
            lst = by_url.setdefault(uk, [])
            if not any(x is e for x in lst):
                lst.append(e)
        e["texts"].setdefault(norm_text_full(t).strip(), t)
        rank = (PRIORITY.index(b), -len(text(t)))
        if "rank" not in e or rank < e["rank"]:
            e["text"], e["rank"] = t, rank
        for x in ulist:
            e["urls"].setdefault(norm_url(x), x)
        if u and not e["url"]:
            e["url"] = u
        for name, url in refs:
            if b in NOT_LIVE_PAGES:
                url = f"/{b}"
            e["cites"].setdefault(b, OrderedDict()).setdefault(url, name)
    ents = fuzzy(ents)
    allw = lambda s: set(norm_text_full(s).split())
    for e in ents:
        shown = allw(e["text"])
        e["alts"] = []
        for v in e["texts"].values():   # only wordings that add something (not just capitals or punctuation)
            if allw(v) - shown:
                e["alts"].append(v)
                shown |= allw(v)
    return ents


# ---------------------------------------------------------------- who named what
def credits():
    """Yield (term, credit_html, book, page_title, page_url)."""
    out = []
    h = S.read(S.ROOT / "instruments/playbook/site/sources.html")
    for u, t, c in re.findall(r'<a class="row" href="(/playbook/[^"]+)"[^>]*>.*?<b>(.*?)</b><small>(.*?)</small>', h, re.S):
        out.append((text(t), clean_inline(c), "playbook", text(t), u))
    for b in ("fractal", "faith"):
        for f in sorted((LIB / b).glob("*.html")):
            if f.name in SKIP:
                continue
            h = S.read(f)
            pt = chapter_title(h)
            heads = [(m.start(), m.group(1)) for m in re.finditer(r"<h[34][^>]*>(.*?)</h[34]>", h, re.S)]
            for m in re.finditer(r'<p\b[^>]*class="named-by"[^>]*>(.*?)</p>', h, re.S):
                hs = [x for pos, x in heads if pos < m.start()]
                term = re.sub(r"^\s*\d+\s*·\s*", "", text(hs[-1])) if hs else pt
                c = re.sub(r"^\s*(?:<small>)?\s*Where the names? comes? from:\s*", "", m.group(1))
                out.append((term, clean_inline(c), b, pt, f"/{b}/{f.stem}"))
    for f in sorted((LIB / "feminine").glob("*.html")):
        if f.name in SKIP:
            continue
        h = S.read(f)
        for m in re.finditer(r'<p[^>]*>\s*(?:<small>)?\s*(Where the names? comes? from:.*?)</p>', h, re.S):
            c = re.sub(r"^\s*Where the names? comes? from:\s*", "", m.group(1))
            out.append((chapter_title(h), clean_inline(c), "feminine", chapter_title(h), f"/feminine/{f.stem}"))
    # "Terms and who coined them" pages in the remakes, and The Weighing's list in How to use this book.
    for b in ("silence", "atwill", "slowtake", "loop", "repair"):
        f = LIB / b / "terms-and-who-coined-them.html"
        if not f.exists():
            continue
        h = S.read(f)
        art = h[h.find("<article"):h.find("</article>")]
        u = f"/{b}" if b in NOT_LIVE_PAGES else f"/{b}/terms-and-who-coined-them"
        for tag, term, c in re.findall(r"<(li|p)><strong>(.*?)</strong>(.*?)</\1>", art, re.S):
            ct = text(c)
            if re.match(r"(is|are|covers)\b", ct) or re.match(r"(and|,)[^.]*\b(mean|means|is|are)\b", ct):
                continue   # a bold word in a usage sentence ("Abuse is the umbrella word..."), not a credited term
            term = text(term).rstrip(".:")
            if "," in term or len(term) > 80 or not text(c).strip():
                continue
            out.append((term, clean_inline(c.strip()), b, "Terms and who coined them", u))
    for b in ("scale", "longafter"):
        h = S.read(LIB / f"{b}/how-to-use-this-book.html")
        blk = h[h.find('id="terms-and-who-coined-them"'):]
        blk = blk[:blk.find("</ul>")]
        for term, c in re.findall(r"<li><strong>(.*?):</strong>\s*(.*?)</li>", blk, re.S):
            out.append((text(term), clean_inline(c), b, "How to use this book", f"/{b}/how-to-use-this-book#terms-and-who-coined-them"))
    # The Festie Bible: "Terms and who coined them" on its front page (plain "Term: credit" lines).
    h = S.read(LIB / "festival/index.html")
    blk = h[h.find(">Terms and who coined them<"):]
    blk = blk[:blk.find("</ul>")]
    for li in re.findall(r"<li>(.*?)</li>", blk, re.S):
        if ":" in li:
            term, c = li.split(":", 1)
            out.append((text(term), clean_inline(c.strip()), "festival", "Terms and who coined them", "/festival"))
    # The Fracture: "Terms and who coined them" in its front-page source list.
    h = S.read(LIB / "fracture/index.html")
    m = re.search(r'<ul class="terms-list">(.*?)</ul>', h, re.S)
    if m:
        for term, c in re.findall(r"<li><b>(.*?):</b>(.*?)</li>", m.group(1), re.S):
            out.append((text(term), clean_inline(c), "fracture", "Terms and who coined them", "/fracture#terms"))
    # Playground Protectors: the "Where these ideas come from" card on its resources page.
    h = S.read(LIB / "children/resources.html")
    blk = h[h.find("Where these ideas come from"):]
    blk = blk[blk.find("</div>") + 6:]
    blk = blk[:blk.find("</div>")]
    for term, c in re.findall(r"<p>(.*?):\s*(.*?)</p>", blk, re.S):
        out.append((text(term).strip("“”\""), clean_inline(c), "children", "Resources", "/children/resources"))
    # The Festie Codex: the research foundations paragraph ("persuasion science (Robert Cialdini, Daniel Kahneman), ...").
    h = S.read(LIB / "wook/a-note-on-methodology.html")
    m = re.search(r"derived from:</p><p>(.*?)</p>", h, re.S)
    if m:
        for field, who in re.findall(r"([A-Za-z][^,()]*?)\s*\(([^)]+)\)", text(m.group(1))):
            field = re.sub(r"^(and|Clinical literature on)\s+", "", field.strip())
            out.append((field[:1].upper() + field[1:], html.escape(who), "wook", "A Note on Methodology", "/wook/a-note-on-methodology"))
    h = S.read(LIB / "wook/a-note-on-methodology.html")
    blk = h[h.find("Terms the book borrows"):]
    blk = blk[:blk.find("</ul>")]
    for t, c in re.findall(r"<li><strong>(.*?):</strong>\s*(.*?)</li>", blk, re.S):
        out.append((text(t), clean_inline(c), "wook", "A Note on Methodology", "/wook/a-note-on-methodology"))
    return out


def term_key(t):
    t = t.lower().replace("’", "'")
    t = re.sub(r"\(.*?\)", "", t)
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def merge_credits(rows):
    terms = OrderedDict()
    for term, c, b, pt, u in rows:
        k = term_key(term)
        e = terms.setdefault(k, {"term": term, "credits": OrderedDict()})
        ck = norm_text(c)
        ce = e["credits"].setdefault(ck, {"text": c, "where": OrderedDict()})
        ce["where"].setdefault(b, OrderedDict()).setdefault(u, pt)
    return list(terms.values())


# ---------------------------------------------------------------- page
TRY = ["Freyd", "DARVO", "coercive control", "gaslighting", "Bancroft", "trauma bond", "Cialdini"]
CSS = """@font-face{font-family:'Gloock';font-style:normal;font-weight:400;font-display:swap;src:url(/f/gloock-400-normal.woff2) format('woff2')}
@font-face{font-family:'Public Sans';font-style:normal;font-weight:100 900;font-display:swap;src:url(/f/public-sans-100-900-normal.woff2) format('woff2')}
:root{color-scheme:dark;--bg:#0c1112;--raise:#121a1b;--line:#1f2a28;--line2:#2c3a37;--fg:#e6dcc9;--paper:#ece2cf;--mut:#b9ad97;--acc:#e7c77d;--brass:#c9a24a}
*{box-sizing:border-box}html{scroll-padding-top:128px}
body{margin:0;background:var(--bg);color:var(--fg);font:400 1.0625rem/1.6 'Public Sans',system-ui,sans-serif;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
a{color:var(--acc);text-decoration-thickness:1px;text-underline-offset:.2em}a:hover{color:var(--paper)}
:focus-visible{outline:2px solid var(--acc);outline-offset:3px;border-radius:4px}
main{max-width:46rem;margin:0 auto;padding:24px 16px 0}
.crumbs{font-size:.9375rem;color:var(--mut);margin:0 0 48px}.crumbs a{color:var(--mut)}
h1,h2{font-family:'Gloock',Georgia,serif;font-weight:400;color:var(--paper);text-wrap:balance}
h1{font-size:clamp(3rem,2rem + 5vw,5rem);line-height:1;letter-spacing:-.02em;margin:0 0 24px}
.lede{font-size:clamp(1.1875rem,1.1rem + .4vw,1.375rem);line-height:1.5;color:var(--fg);margin:0 0 32px;max-width:38rem;text-wrap:pretty}
.lede b{color:var(--paper);font-weight:600;font-variant-numeric:tabular-nums}
.note{border:1px solid var(--line2);border-radius:12px;background:var(--raise);padding:20px 24px;margin:0 0 40px;font-size:.9375rem;line-height:1.6;color:var(--mut)}
.note p{margin:0 0 12px}.note p:last-child{margin:0}.note strong{color:var(--paper);font-weight:600}
.tools{position:sticky;top:0;z-index:3;margin:0 -16px;padding:12px 16px 8px;background:rgba(12,17,18,.86);-webkit-backdrop-filter:blur(14px) saturate(140%);backdrop-filter:blur(14px) saturate(140%);border-bottom:1px solid var(--line);display:none}
.js .tools{display:block}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.row{display:flex;gap:8px}
.row input,.row select{font:inherit;font-size:1rem;min-height:48px;border-radius:10px;border:1px solid var(--line2);background:#0f1617;color:var(--paper)}
.row input{flex:1 1 auto;min-width:0;padding:0 16px}.row input::placeholder{color:#8f8676}
.row select{flex:0 0 auto;width:10.5rem;padding:0 12px;color:var(--fg)}
.row input:focus,.row select:focus{border-color:var(--brass);outline:none;box-shadow:0 0 0 3px rgba(201,162,74,.25)}
.jump{display:flex;align-items:center;gap:4px 16px;flex-wrap:wrap;margin:8px 0 0;font-size:.875rem;color:var(--mut)}
.jump a{display:inline-flex;align-items:center;gap:8px;min-height:40px;color:var(--fg);text-decoration:none;font-weight:600}
.jump a:hover{color:var(--acc)}.jump .n{font-weight:400;color:var(--mut);font-variant-numeric:tabular-nums}
#count{margin-left:auto;font-variant-numeric:tabular-nums}
h2{font-size:clamp(2rem,1.6rem + 2vw,2.75rem);line-height:1.1;letter-spacing:-.01em;margin:72px 0 12px}
.intro{color:var(--mut);margin:0 0 16px;max-width:38rem}
.az{display:flex;flex-wrap:wrap;gap:0 4px;margin:0 0 8px}
.az a{min-width:36px;min-height:44px;display:inline-flex;align-items:center;justify-content:center;border-radius:8px;text-decoration:none;font-weight:600;font-size:.9375rem;color:var(--fg)}
.az a:hover{background:var(--raise);color:var(--acc)}
h3.letter{font:400 1.75rem/1 'Gloock',Georgia,serif;color:var(--brass);margin:40px 0 0;padding:0 0 12px;border-bottom:1px solid var(--line2)}
ol.src,ol.terms{list-style:none;margin:0;padding:0}
ol.src>li,ol.terms>li{padding:16px 0;border-bottom:1px solid var(--line);overflow-wrap:anywhere}
ol.src>li{padding-left:24px;text-indent:-24px}ol.src>li>*{text-indent:0}
.u{font-size:.875rem;color:var(--mut);text-decoration-color:var(--line2)}.u:hover{color:var(--acc)}
.in{display:block;margin:8px 0 0;font-size:.875rem;line-height:1.55;color:var(--mut)}
.in b{color:var(--paper);font-weight:600}.in a{color:var(--mut);text-decoration-color:var(--line2)}.in a:hover{color:var(--acc);text-decoration-color:currentColor}
.alt{display:block;margin:8px 0 0;font-size:.875rem;line-height:1.55;color:var(--mut)}.alt i{font-style:normal;color:var(--fg)}
.inb{display:block;margin:2px 0 4px;font-size:.875rem;color:var(--acc)}.found{margin:16px 0 0;padding:16px 20px;border:1px solid var(--line2);border-radius:12px;background:var(--raise);font-size:.9375rem;color:var(--mut)}.found b{color:var(--paper)}
.terms .t{display:block;font-weight:650;font-size:1.0625rem;color:var(--paper)}
.terms ul{list-style:none;margin:4px 0 0;padding:0}.terms ul li{margin:8px 0 0;padding-left:16px;border-left:1px solid var(--line2)}
.brand{display:block;margin:0 -16px 24px;border-radius:0 0 16px 16px;overflow:hidden;background:#0a0e14}
.brand img{display:block;width:100%;height:auto;aspect-ratio:1600/893;max-height:340px;object-fit:cover;object-position:center 40%}
@media (min-width:760px){.brand{margin:16px 0 32px;border-radius:16px;border:1px solid var(--line)}}
mark{background:rgba(231,199,125,.22);color:var(--paper);border-radius:3px;padding:0 1px;box-shadow:0 0 0 1px rgba(231,199,125,.25)}
ol.src>li,ol.terms>li{margin:0 -12px;padding-left:12px;padding-right:12px;border-radius:10px}
ol.src>li{padding-left:36px}
ol.src>li:hover,ol.terms>li:hover,ol.src>li:focus-within,ol.terms>li:focus-within{background:var(--raise)}
.u::after{content:"";display:inline-block;width:.7em;height:.7em;margin-left:4px;vertical-align:-.02em;background:currentColor;opacity:.75;
-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M7 7h10v10M7 17 17 7'/%3E%3C/svg%3E") center/contain no-repeat;
mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M7 7h10v10M7 17 17 7'/%3E%3C/svg%3E") center/contain no-repeat}
.in .bk{display:block;margin:2px 0 0}
.bkf{font:inherit;font-weight:600;color:var(--paper);background:none;border:0;padding:0;margin:0 4px 0 0;cursor:default}
.js .bkf{cursor:pointer;text-decoration:underline dotted var(--line2);text-underline-offset:.25em}.js .bkf:hover{color:var(--acc);text-decoration-color:currentColor}
details.alt{margin:8px 0 0;font-size:.875rem;line-height:1.55;color:var(--mut)}
details summary{cursor:pointer;color:var(--mut);list-style:none;display:inline-flex;align-items:center;min-height:32px}
details summary::-webkit-details-marker{display:none}
details.alt>summary::before{content:"";width:0;height:0;border:4px solid transparent;border-left:6px solid currentColor;margin-right:8px;transition:transform .2s ease}
details.alt[open]>summary::before{transform:rotate(90deg) translateX(2px)}
details summary:hover{color:var(--acc)}
details.more{display:inline}details.more>summary{display:inline;min-height:0;text-decoration:underline dotted;text-underline-offset:.25em}details.more[open]>summary{display:none}
.top{position:fixed;left:16px;bottom:16px;z-index:4;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--line2);
background:rgba(18,26,27,.92);color:var(--paper);font:600 .875rem/1 'Public Sans',system-ui,sans-serif;text-decoration:none;box-shadow:0 6px 20px rgba(0,0,0,.35);
opacity:0;transform:translateY(8px);pointer-events:none;transition:opacity .25s ease,transform .25s ease}
.top.on{opacity:1;transform:none;pointer-events:auto}.top:hover{color:var(--acc)}
.kbd{font:600 .75rem/1 'Public Sans',system-ui,sans-serif;border:1px solid var(--line2);border-radius:4px;padding:2px 6px;color:var(--mut)}
@media (hover:none){.kbd{display:none}}
@media (prefers-reduced-motion:reduce){.top{transition:none}details.alt>summary::before{transition:none}}
.empty{margin:32px 0;padding:24px;border:1px dashed var(--line2);border-radius:12px;color:var(--mut)}.empty b{color:var(--paper)}
.empty button{font:inherit;font-weight:600;color:var(--acc);background:none;border:0;padding:0;min-height:44px;text-decoration:underline;text-underline-offset:.2em;cursor:pointer}
[hidden]{display:none!important}
footer{margin:96px 0 0;padding:32px 0 96px;color:var(--mut);font-size:.9375rem;border-top:1px solid var(--line)}footer a{color:var(--mut)}
@media (max-width:480px){.row select{width:8.5rem}.tools{padding-top:8px}.note{padding:16px}}
@media (prefers-reduced-transparency:reduce){.tools{background:var(--bg);-webkit-backdrop-filter:none;backdrop-filter:none}}
.bkf::before,.chip::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--c,var(--brass));margin-right:8px;vertical-align:.08em;box-shadow:0 0 0 2px rgba(0,0,0,.35)}
.shelf-wrap{display:none;margin:24px 0 0}.js .shelf-wrap{display:block}
.lab{margin:0 0 8px;font-size:.75rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.shelf{display:flex;flex-wrap:wrap;gap:8px}
.chip{font:600 .875rem/1 'Public Sans',system-ui,sans-serif;color:var(--fg);background:var(--raise);border:1px solid var(--line2);border-radius:999px;min-height:40px;padding:0 14px;display:inline-flex;align-items:center;cursor:pointer;transition:border-color .2s ease,background-color .2s ease,color .2s ease}
.chip .n{font-weight:400;color:var(--mut);margin-left:6px;font-variant-numeric:tabular-nums}
.chip:hover{border-color:var(--c,var(--brass));color:var(--paper)}
.chip[aria-pressed=true]{background:color-mix(in srgb,var(--c,var(--brass)) 22%,var(--raise));border-color:var(--c,var(--brass));color:var(--paper)}
.chip:active,.try:active,.cp:active{transform:scale(.97)}
@media (max-width:640px){.shelf{flex-wrap:nowrap;overflow-x:auto;margin:0 -16px;padding:0 16px 8px;scroll-snap-type:x proximity;scrollbar-width:none}.shelf::-webkit-scrollbar{display:none}.chip{flex:0 0 auto;scroll-snap-align:start}}
.tries{margin:16px 0 0;display:flex;flex-wrap:wrap;align-items:center;gap:8px}.tries .lab{margin:0 4px 0 0}
.try{font:500 .875rem/1 'Public Sans',system-ui,sans-serif;color:var(--acc);background:none;border:1px dashed var(--line2);border-radius:999px;min-height:36px;padding:0 12px;cursor:pointer}
.try:hover{border-style:solid;border-color:var(--brass);color:var(--paper)}
.nb{display:block;width:fit-content;text-indent:0;margin:0 0 8px;padding:3px 10px;border-radius:999px;font:600 .75rem/1.3 'Public Sans',system-ui,sans-serif;letter-spacing:.02em;color:#1a1408;background:linear-gradient(180deg,#ecd08b,#c9a24a)}
.cp{float:right;margin:0 0 4px 12px;text-indent:0;font:600 .75rem/1 'Public Sans',system-ui,sans-serif;color:var(--mut);background:var(--bg);border:1px solid var(--line2);border-radius:999px;min-height:32px;padding:0 12px;cursor:pointer;opacity:.7;transition:opacity .2s ease,color .2s ease,border-color .2s ease}
ol.src>li:hover .cp,.cp:focus-visible{opacity:1}.cp:hover{color:var(--paper);border-color:var(--brass)}.cp.ok{color:#1a1408;background:var(--acc);border-color:var(--acc);opacity:1}
@media (hover:hover){.cp{opacity:0}}
@media (prefers-reduced-motion:reduce){.chip,.cp{transition:none}.chip:active,.try:active,.cp:active{transform:none}}
@media (prefers-reduced-motion:no-preference){a,.az a{transition:color .2s ease,background-color .2s ease}html{scroll-behavior:smooth}}"""

JS = r"""(function(){document.documentElement.classList.add('js');
var q=document.getElementById('q'),bk=document.getElementById('bk'),cnt=document.getElementById('count'),emp=document.getElementById('empty');
var items=[].slice.call(document.querySelectorAll('ol.src>li,ol.terms>li')),heads=[].slice.call(document.querySelectorAll('h3.letter'));
var nT=document.getElementById('nT'),nW=document.getElementById('nW'),fmt=function(n){return n.toLocaleString('en-US');},lit=[];
items.forEach(function(li){li._t=li.textContent.toLowerCase();li._w=li.parentNode.className==='src';});
function esc(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');}
function unmark(){lit.forEach(function(li){li.innerHTML=li._h;});lit=[];}
function mark(li,re){li._h=li.innerHTML;lit.push(li);var w=document.createTreeWalker(li,4),ns=[],n;while(n=w.nextNode())if(re.test(n.nodeValue))ns.push(n);re.lastIndex=0;
ns.forEach(function(n){var f=document.createDocumentFragment(),s=n.nodeValue,i=0;s.replace(re,function(m,o){f.appendChild(document.createTextNode(s.slice(i,o)));var k=document.createElement('mark');k.textContent=m;f.appendChild(k);i=o+m.length;});f.appendChild(document.createTextNode(s.slice(i)));n.parentNode.replaceChild(f,n);});}
function run(){unmark();var w=q.value.trim().toLowerCase().split(/\s+/).filter(Boolean),b=bk.value,n=0,t=0,s=0,shown=[];
items.forEach(function(li){var ok=(!b||(' '+li.getAttribute('data-b')+' ').indexOf(' '+b+' ')>=0)&&w.every(function(x){return li._t.indexOf(x)>=0;});li.hidden=!ok;if(ok){n++;if(li._w)s++;else t++;shown.push(li);}});
heads.forEach(function(h){var e=h.nextElementSibling,any=false;[].forEach.call(e.children,function(li){if(!li.hidden)any=true;});h.hidden=e.hidden=!any;});
nT.textContent=fmt(t);nW.textContent=fmt(s);var f=w.length||b;[].forEach.call(document.querySelectorAll('.az'),function(z){z.hidden=!!f;});
if(w.length&&shown.length<=400){var re=new RegExp(w.map(esc).join('|'),'gi');shown.forEach(function(li){mark(li,re);});}
cnt.textContent=f?fmt(n)+' match'+(n==1?'':'es'):'';emp.hidden=!(f&&!n);
var fd=document.getElementById('found'),seen={};if(w.length&&n){shown.forEach(function(li){li.getAttribute('data-b').split(' ').forEach(function(x){seen[x]=1;});});
var names=[].slice.call(bk.options).filter(function(o){return o.value&&seen[o.value];}).map(function(o){return o.text;});
fd.innerHTML='';var bb=document.createElement('b');bb.textContent='“'+q.value.trim()+'” appears in '+names.length+(names.length==1?' book':' books')+': ';fd.appendChild(bb);fd.appendChild(document.createTextNode(names.join(', ')+'.'));fd.hidden=false;}else fd.hidden=true;
if(f&&!n)document.getElementById('eq').textContent=q.value.trim()||bk.options[bk.selectedIndex].text;}
function fromHash(){var m=location.hash.match(/^#q=(.*)$/);if(m){q.value=decodeURIComponent(m[1].replace(/\+/g,' '));run();}}
var tm;q.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(function(){run();history.replaceState(null,'',q.value?'#q='+encodeURIComponent(q.value):location.pathname);},150);});
function sync(){[].forEach.call(document.querySelectorAll('.chip'),function(c){c.setAttribute('aria-pressed',c.getAttribute('data-f')===bk.value?'true':'false');});}
var _run=run;run=function(){_run();sync();};
bk.addEventListener('change',run);
document.addEventListener('click',function(e){var c=e.target.closest&&e.target.closest('.chip');if(c){bk.value=bk.value===c.getAttribute('data-f')?'':c.getAttribute('data-f');run();return;}
var t=e.target.closest&&e.target.closest('.try');if(t){q.value=t.getAttribute('data-q');run();history.replaceState(null,'','#q='+encodeURIComponent(q.value));document.getElementById('found').scrollIntoView({block:'center'});return;}
var p=e.target.closest&&e.target.closest('.cp');if(p){var li=p.closest('li'),k=li.cloneNode(true);[].forEach.call(k.querySelectorAll('.cp,.in,.nb,details'),function(x){x.remove();});
var s=k.textContent.replace(/\s+/g,' ').replace(/ ↗/g,'').trim();var done=function(){p.textContent='Copied';p.classList.add('ok');setTimeout(function(){p.textContent='Copy';p.classList.remove('ok');},1600);};
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(s).then(done,function(){});else{var a=document.createElement('textarea');a.value=s;document.body.appendChild(a);a.select();try{document.execCommand('copy');done();}catch(x){}a.remove();}}});
document.querySelectorAll('ol.src>li').forEach(function(li){var b=document.createElement('button');b.type='button';b.className='cp';b.textContent='Copy';b.setAttribute('aria-label','Copy this citation');li.insertBefore(b,li.firstChild);});window.addEventListener('hashchange',fromHash);
document.getElementById('clr').addEventListener('click',function(){q.value='';bk.value='';history.replaceState(null,'',location.pathname);run();q.focus();});
document.addEventListener('click',function(e){var x=e.target.closest&&e.target.closest('.bkf');if(!x)return;var li=x.closest('li[data-b]');bk.value=bk.value===x.getAttribute('data-f')?'':x.getAttribute('data-f');run();
if(li&&!li.hidden)li.scrollIntoView({block:'center'});});
var top=document.getElementById('top');addEventListener('scroll',function(){top.classList.toggle('on',scrollY>1200);},{passive:true});
document.addEventListener('keydown',function(e){if(e.key==='/'&&!/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)){e.preventDefault();q.focus();q.select();}});
fromHash();if(!q.value)run();})();"""


EXT = ('<svg class="ext" aria-hidden="true" viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" '
       'stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round"><path d="M7 7h10v10"/><path d="M7 17 17 7"/></svg>')


def cites_html(cites):
    lines = []
    for b, pages in cites.items():
        seen, items = set(), []
        for u, n in pages.items():          # one link per chapter name (a page and its anchor can share a title)
            if n not in seen:
                seen.add(n)
                items.append(f'<a href="{u}">{S.esc(n)}</a>')
        links = ", ".join(items[:3])
        if len(items) > 4:
            links += f' <details class="more"><summary>+{len(items) - 3} more</summary>{", ".join(items[3:])}</details>'
        elif len(items) == 4:
            links += ", " + items[3]
        lines.append(f'<span class=bk><button class=bkf data-f={b}>{NAMES[b]}</button> {links}</span>')
    return '<span class="in">' + "".join(lines) + "</span>"


def sort_key(t):
    s = text(t).lower()
    s = re.sub(r"^[^a-z0-9]+", "", s)
    s = re.sub(r"^(the|a|an) ", "", s)
    return s


def letter(t):
    c = sort_key(t)[:1].upper()
    return c if c.isalpha() else "#"


def build(write=True):
    rows = works()
    ents = merge(rows)
    crows = credits()
    terms = merge_credits(crows)
    ents.sort(key=lambda e: sort_key(e["text"]))
    terms.sort(key=lambda e: sort_key(e["term"]))

    # Works cited, by letter
    body, letters, cur = [], [], None
    for e in ents:
        L = letter(e["text"])
        if L != cur:
            if cur is not None:
                body.append("</ol>")
            cur = L
            letters.append(L)
            lid = "w-" + (L.lower() if L != "#" else "num")
            body.append(f'<h3 class="letter" id="{lid}">{L}</h3><ol class="src">')
        urls = sorted(e["urls"].values(), key=lambda x: (0 if "doi.org" in x else 1))   # every link any book gives, DOI first
        disp = lambda x: re.sub(r"^https?://(www\.)?", "", x).rstrip("/")
        u = "".join(f' <a class="u" href="{S.esc(x)}" rel="noopener">{S.esc(disp(x))}</a>' for x in urls)
        na = len(e["alts"])
        alt = (f'<details class="alt"><summary>Also cited as ({na} other wording{"s" if na > 1 else ""})</summary>'
               + "<br>".join(e["alts"]) + "</details>") if e["alts"] else ""
        nb = f'<span class="nb">Cited in {len(e["cites"])} books</span>' if len(e["cites"]) >= 3 else ""
        body.append(f'<li data-b="{" ".join(e["cites"])}">{nb}{e["text"]}{u}{alt}{cites_html(e["cites"])}</li>')
    body.append("</ol>")
    az = "".join(f'<a href="#w-{L.lower() if L != "#" else "num"}">{L}</a>' for L in letters)

    tb, tletters, cur = [], [], None
    for e in terms:
        L = letter(e["term"])
        if L != cur:
            if cur is not None:
                tb.append("</ol>")
            cur = L
            tletters.append(L)
            tb.append(f'<h3 class="letter" id="n-{L.lower() if L != "#" else "num"}">{L}</h3><ol class="terms">')
        cl = "".join(f'<li>{c["text"]}{cites_html(c["where"])}</li>' for c in e["credits"].values())
        bs = sorted({b for c in e["credits"].values() for b in c["where"]})
        inb = (f'<span class="inb">In {len(bs)}: ' + ", ".join(NAMES[b] for b in sorted(bs, key=lambda b: NAMES[b])) + "</span>") if len(bs) > 1 else ""
        tb.append(f'<li data-b="{" ".join(bs)}"><span class="t">{S.esc(e["term"])}</span>{inb}<ul>{cl}</ul></li>')
    tb.append("</ol>")
    taz = "".join(f'<a href="#n-{L.lower() if L != "#" else "num"}">{L}</a>' for L in tletters)

    books_w = sorted({b for e in ents for b in e["cites"]}, key=lambda b: NAMES[b])
    books_c = sorted({b for e in terms for c in e["credits"].values() for b in c["where"]}, key=lambda b: NAMES[b])
    opts = "".join(f'<option value="{b}">{NAMES[b]}</option>' for b in sorted(set(books_w) | set(books_c), key=lambda b: NAMES[b]))
    credit_only = [b for b in ("fractal", "feminine", "wook", "children", "festival") if b not in books_w]
    no_list = []

    url = f"{S.DOMAIN}/sources"
    title = "Sources: Every Book’s Research in One List"
    desc = (f"Every source cited across the Noble Father Creations library in one searchable list: {len(ents)} works, "
            f"merged where books share them, and {len(terms)} terms with who named them, each linked to the chapters that use it.")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "en",
         "isPartOf": {"@id": S.DOMAIN + "/#site"}, "dateModified": S.TODAY, "license": S.LICENSE_URL},
        S.crumbs_ld([("Noble Father Creations", S.DOMAIN + "/"), ("Sources", url)]), S.PERSON, S.ORG]}
    import build_site as B
    menu = [m.replace('data-nf-page="silence"', 'data-nf-page="sources"') for m in B.seal_menu()]
    # Each book's own colour, the same one its row in the Catalogue menu uses.
    tpl = S.read(S.ROOT / "scripts/book/house-template.html")
    col = {u: c for u, c in re.findall(r'href="https://noblefathercreations\.com/([a-z0-9]+)/?"[^>]*><span class="nf-dot" style="--va:(#[0-9A-Fa-f]{6})', tpl)}
    dots = "".join(f'[data-f={b}]{{--c:{col[b]}}}' for b in NAMES if b in col)
    shown_b = sorted(set(books_w) | set(books_c), key=lambda b: NAMES[b])
    nper = defaultdict(int)
    for e in ents:
        for b in e["cites"]:
            nper[b] += 1
    for e in terms:
        for b in {b for c in e["credits"].values() for b in c["where"]}:
            nper[b] += 1
    shelf = "".join(f'<button type="button" class="chip" data-f="{b}" aria-pressed="false">{NAMES[b]} <span class="n">{nper[b]:,}</span></button>' for b in shown_b)
    tries = "".join(f'<button type="button" class="try" data-q="{x}">{x}</button>' for x in TRY)
    nl = lambda xs: ", ".join(f'<a href="/{b}">{NAMES[b]}</a>' for b in xs)
    page = ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            f"<title>{S.esc(title)}</title>\n<meta name=\"description\" content=\"{S.esc(desc)}\">\n<link rel=\"canonical\" href=\"{url}\">\n"
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Noble Father Creations">\n'
            f'<meta property="og:title" content="{S.esc(title)}">\n<meta property="og:description" content="{S.esc(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{S.DOMAIN}/og.png">\n'
            f'<meta property="og:image:alt" content="Noble Father Creations: free books by Shae Stovell">\n<meta name="twitter:card" content="summary_large_image">\n'
            f'<link rel="license" href="{S.LICENSE_URL}">\n<meta name="theme-color" content="#0c1112">\n<style>{CSS}{dots}</style>\n{menu[0]}\n'
            f'<script type="application/ld+json">{S.ld_json(ld)}</script>\n</head>\n<body>\n<main>\n'
            '<a class="brand" id="top-of-page" href="/" aria-label="Noble Father Creations, home"><img src="/media/v18/brand-header-1600.webp" width="1600" height="893" '
            'alt="Noble Father Creations" fetchpriority="high" decoding="async"></a>\n'
            '<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Noble Father Creations</a> › Sources</nav>\n'
            f'<h1>Sources</h1>\n<p class="lede">Every source behind every book, in one place: <b>{len(ents):,}</b> works cited and '
            f'<b>{len(terms):,}</b> named ideas, each linked to the chapters that use it. When two books cite the same work, it appears once.</p>\n'
            '<div class="note"><p><strong>Spotted a mistake?</strong> If a source is wrong, misattributed or stretched past what it says, '
            'write to <a href="mailto:dapperdadnfc@gmail.com">dapperdadnfc@gmail.com</a>. Corrections are made in the book and appear here the next time this page is built.</p>'
            f'<p>Full bibliographies: {nl(books_w)}. Credits for named ideas only: {nl(credit_only)}.' + (f' No source list: {nl(no_list)}.' if no_list else '') + '</p></div>\n'
            '<div class="tools" role="search"><label class="sr" for="q">Search every source</label>'
            '<div class="row"><input id="q" type="search" autocomplete="off" spellcheck="false" enterkeyhint="search" placeholder="Search a name, term or journal">'
            f'<select id="bk" aria-label="Show one book"><option value="">All books</option>{opts}</select></div>'
            '<p class="jump"><a href="#named">Who named what <span class="n" id="nT"></span></a><a href="#works">Works cited <span class="n" id="nW"></span></a>'
            '<span id="count" aria-live="polite"></span><span class="kbd" aria-hidden="true">/ to search</span></p></div>\n'
            f'<div class="shelf-wrap"><p class="lab" id="shelf-l">Show one book</p><div class="shelf" role="group" aria-labelledby="shelf-l">{shelf}</div>'
            f'<p class="tries"><span class="lab">Try</span> {tries}</p></div>\n'
            '<p class="found" id="found" aria-live="polite" hidden></p>\n'
            '<div class="empty" id="empty" hidden><p>Nothing matches <b id="eq"></b>. Try a surname or a single word. <button type="button" id="clr">Show everything</button></p></div>\n'
            '<h2 id="named">Who named what</h2>\n<p class="intro">The terms the books use, who coined or first described each one, and where it appears. '
            'Some ideas carry more than one credit because books word them differently.</p>\n'
            f'<nav class="az" aria-label="Who named what, by letter">{taz}</nav>\n' + "\n".join(tb) + "\n"
            '<h2 id="works">Works cited</h2>\n<p class="intro">Research, books, laws, reports and services, A to Z.</p>\n'
            f'<nav class="az" aria-label="Works cited, by letter">{az}</nav>\n' + "\n".join(body) + "\n"
            f'<footer><p>{S.LICENSE_LINE}</p><p><a href="/">All books</a> · <a href="/topics">Topics</a> · '
            '<a href="/playbook/sources">Pattern Decoder sources</a></p></footer>\n</main>\n'
            '<a class="top" id="top" href="#top-of-page">↑ Back to top</a>\n'
            f'<script>{JS}</script>\n' + menu[1] + "\n" + menu[2] + '\n</body>\n</html>\n')
    if write:
        S.write(HUB / "sources.html", page)
    return rows, ents, crows, terms, page


def check():
    rows, ents, crows, terms, page = build(write=False)
    pt = text(page)
    by = defaultdict(int)
    for b, *_ in rows:
        by[b] += 1
    pw = set(norm_text_full(page).split())
    miss = [r for r in rows if set(norm_text_full(r[1]).split()) - pw]
    print("works rows by book:", dict(by), "total", len(rows), "-> merged", len(ents))
    print("credit rows:", len(crows), "-> terms", len(terms))
    links = set(re.findall(r'href="(/[^"#]+)"', page))
    lost = [r for r in rows for _, u in r[3] if (f"/{r[0]}" if r[0] in NOT_LIVE_PAGES else u.split("#")[0]) not in links]
    print("chapter links missing from the page:", len(lost))
    print("rows with words missing from the page:", len(miss))
    for r in miss[:10]:
        print("   ", r[0], text(r[1])[:100])
    print("page size KB:", round(len(page.encode()) / 1024))
    # Checked against the BOOKS, not against what the extractor found (15 Dec: The Sovereign Divine Feminine's credit
    # lines were missed because they lack the usual class, and the old checks could not see what was never extracted).
    bad = 0
    for b in ("fractal", "faith", "feminine"):
        raw = sum(len(re.findall(r"Where the names? comes? from:", S.read(f))) for f in (LIB / b).glob("*.html") if f.name not in SKIP)
        got = sum(1 for r in crows if r[2] == b)
        if raw != got:
            bad += 1
            print(f"CREDIT LINES {b}: {raw} in the book, {got} on the page")
    places = {b: LIB / b for b in NAMES if b != "playbook"}
    places["playbook"] = S.ROOT / "instruments/playbook/site"
    for name in WATCH + WATCH_TERMS:
        inbook = {b for b, d in places.items() if d.exists() and any(name.lower() in S.read(f).lower()
                  for f in d.glob("*.html") if f.name not in SKIP)}
        shown = {b for e in ents if name.lower() in (text(e["text"]) + " ".join(text(a) for a in e["alts"])).lower() for b in e["cites"]}
        shown |= {b for e in terms for c in e["credits"].values() if name.lower() in text(c["text"]).lower() for b in c["where"]}
        shown |= {b for e in terms if name.lower() in e["term"].lower() for c in e["credits"].values() for b in c["where"]}
        gone = inbook - shown
        if name in WATCH:   # a person (or DARVO): every book that names them must show on the page
            print(f"{name}: in {len(inbook)} books, on the page for {len(shown & inbook)}" + (f"; MISSING {sorted(gone)}" if gone else " OK"))
            bad += bool(gone)
        elif gone:          # a term used in a book that never credits where it comes from: a gap in the BOOK
            print(f"  note, term used without a credit in the book itself: {name}: {sorted(gone)}")
    # Every DOI anywhere in any book or the Decoder must be on the page.
    lowpage = page.lower()
    dirs = [LIB / b for b in NAMES if b != "playbook"] + [S.ROOT / "instruments/playbook/site"]
    for d in dirs:
        if not d.exists():
            continue
        found = {m.rstrip(".,;)").lower() for f in d.glob("*.html") if f.name != "codex.html"
                 for m in re.findall(r"(10\.\d{4,9}/[^\s\"<>&]+)", S.read(f))}
        gone = sorted(x for x in found if x not in lowpage and x not in KNOWN_BOOK_DOI_TYPOS)
        if gone:
            bad += 1
            print(f"DOIs in {d.name} missing from the page: {len(gone)} {gone[:4]}")
    # Every link inside a dated citation (a list item with a year) in any book or the Decoder must be on the page.
    # Same DOI or a trailing-slash difference counts as the same link. Help lines and social video links are not sources.
    def key(u):
        u = html.unescape(u).lower().rstrip("/")
        m = re.search(r"(10\.\d{4,9}/\S+)", u)
        return m.group(1) if m else u
    have = {key(u) for u in re.findall(r'href="(https?://[^"]+)"', page)}
    noise = ("noblefathercreations", "weather.gov", "tiktok.com", "facebook.com/share", "instagram.com")
    for d in dirs:
        if not d.exists():
            continue
        gone = set()
        for f in d.glob("*.html"):
            for li in re.findall(r"<li[^>]*>(.*?)</li>", S.read(f), re.S):
                if re.search(r"\((?:19|20)\d\d[a-z]?\)|\b(?:19|20)\d\d\.", li):
                    gone |= {u for u in re.findall(r'href="(https?://[^"]+)"', li)
                             if not any(n in u for n in noise) and key(u) not in have}
        if gone:
            bad += 1
            print(f"cited links in {d.name} missing from the page: {len(gone)} {sorted(gone)[:4]}")
    # Every book folder is either read here or excluded with a reason; every book with a terms list has credits on the page.
    for d in sorted(LIB.iterdir()):
        if d.is_dir() and not d.name.startswith("_") and d.name not in NAMES and d.name not in NOT_ON_DOMAIN:
            bad += 1
            print(f"book folder not read and not excluded: {d.name}")
    got = defaultdict(int)
    for c in crows:
        got[c[2]] += 1
    for b in NAMES:
        d = LIB / b
        if b != "playbook" and d.exists() and any(re.search(r">\s*Terms and who coined them\s*<", S.read(f)) for f in d.glob("*.html")) and not got[b]:
            bad += 1
            print(f"{NAMES[b]} has a 'Terms and who coined them' list but no credits on the page")
    return not lost and not miss and not bad


# DOIs mistyped in a book itself (logged in OPEN-ITEMS for the owner); the correct DOI is on the page.
# Book folders deliberately not read, with the reason (the check fails on any other unread folder).
NOT_ON_DOMAIN = {"fractal2": "Fractal² is not on noblefathercreations.com yet (/fractal2 is 404 live); add it when it is."}
KNOWN_BOOK_DOI_TYPOS = {"10.1007/978-1-349-17295-54"}   # loop what-it-optimises-for JSON-LD; real: 10.1007/978-1-349-17295-5

# Names and terms whose coverage is checked book by book against the books' own pages. Add any name the owner
# is writing to or asks about.
WATCH = ["Freyd", "DARVO", "Stark", "Herman", "Bancroft", "Lifton", "Hassan", "Cialdini"]   # surnames: books write names many ways
WATCH_TERMS = ["institutional betrayal", "coercive control", "gaslighting", "trauma bond"]


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(0 if check() else 1)
    if not check():
        sys.exit("build_sources: coverage check failed (see above); hub/sources.html NOT written")
    _, ents, _, terms, page = build()
    print(f"sources: {len(ents)} works, {len(terms)} terms, {round(len(page.encode())/1024)} KB -> hub/sources.html")
