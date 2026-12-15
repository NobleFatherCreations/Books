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
            out.append((b, clean_inline(body), urls[0] if urls else None, [(text(t), u) for u, t in refs]))
    # The Long After: all-sources.html, plain li with "Cited in:".
    h = S.read(LIB / "longafter/all-sources.html")
    for li in re.findall(r"<li>(.*?)</li>", h, re.S):
        if "Cited in:" not in li:
            continue
        body, cited = li.split("Cited in:", 1)
        urls = re.findall(r'<a href="(https?://[^"]+)"', body)
        body = re.sub(r'\s*<a href="https?://[^"]+"[^>]*>.*?</a>', "", body)
        refs = re.findall(r'<a href="(/[^"]+)">(.*?)</a>', cited)
        out.append(("longafter", clean_inline(body), urls[0] if urls else None, [(text(t), u) for u, t in refs]))
    # The Fracture: <cite> on each episode page, its verified link right after.
    for f in sorted((LIB / "fracture").glob("*.html")):
        if f.name in SKIP:
            continue
        h = S.read(f)
        page = (chapter_title(h), f"/fracture/{f.stem}")
        for c, u in re.findall(r'<cite>(.*?)</cite>(?:\s*<a href="(https?://[^"]+)")?', h, re.S):
            out.append(("fracture", clean_inline(c), u or None, [page]))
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
            out.append(("faith", body, urls[0] if urls else None, [page]))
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
PRIORITY = ["scale", "longafter", "repair", "silence", "atwill", "slowtake", "loop", "faith", "fracture"]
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
            e = {"text": t, "url": u, "cites": OrderedDict(), "texts": OrderedDict()}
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
        for m in re.finditer(r'<p class="named-by">(.*?)</p>', h, re.S):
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
            term = text(term).rstrip(".:")
            if "," in term or len(term) > 80 or not text(c).strip():
                continue
            out.append((term, clean_inline(c.strip()), b, "Terms and who coined them", u))
    h = S.read(LIB / "scale/how-to-use-this-book.html")
    blk = h[h.find('id="terms-and-who-coined-them"'):]
    blk = blk[:blk.find("</ul>")]
    for term, c in re.findall(r"<li><strong>(.*?):</strong>\s*(.*?)</li>", blk, re.S):
        out.append((text(term), clean_inline(c), "scale", "How to use this book", "/scale/how-to-use-this-book#terms-and-who-coined-them"))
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
CSS = """:root{color-scheme:dark;--bg:#141019;--fg:#ECE4D6;--mut:#BCB1A0;--acc:#E8C879;--line:#2C2236;--panel:#1B1622}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:400 1.0625rem/1.6 Georgia,'Times New Roman',serif}
a{color:var(--acc);text-underline-offset:.18em}a:hover{color:var(--fg)}:focus-visible{outline:2px solid var(--acc);outline-offset:3px}
main{max-width:48rem;margin:0 auto;padding:32px 16px 96px}h1{font:600 clamp(2rem,1.4rem + 3vw,3rem)/1.1 Georgia,serif;margin:0 0 16px}
.lede{color:var(--mut);font-size:1.1875rem;margin:0 0 16px}.crumbs{font-size:.9375rem;color:var(--mut);margin:0 0 24px}.crumbs a{color:var(--mut)}
h2{font:600 1.5rem/1.25 Georgia,serif;margin:56px 0 8px;scroll-margin-top:96px}
h3.letter{font:700 .875rem/1 system-ui,sans-serif;letter-spacing:.12em;color:#C9A35B;margin:40px 0 8px;scroll-margin-top:96px}
.tools{position:sticky;top:0;z-index:2;background:var(--bg);padding:16px 0 8px;border-bottom:1px solid var(--line);display:none}
.js .tools{display:block}.tools label{display:block;font:600 .875rem/1.4 system-ui,sans-serif;color:var(--mut);margin:0 0 8px}
.row{display:flex;gap:8px;flex-wrap:wrap}.row input,.row select{font:inherit;font-size:1rem;min-height:44px;padding:8px 12px;border-radius:8px;border:1px solid #4A3E58;background:var(--panel);color:var(--fg)}
.row input{flex:1 1 16rem;min-width:0}.row select{flex:0 1 14rem;max-width:100%}#count{font:400 .9375rem/1.4 system-ui,sans-serif;color:var(--mut);margin:8px 0 0}
.az{display:flex;flex-wrap:wrap;gap:0 12px;margin:8px 0 0;font:700 1rem/1 system-ui,sans-serif}.az a{min-width:24px;min-height:44px;display:inline-flex;align-items:center;text-decoration:none}
ol.src,ol.terms{list-style:none;margin:0;padding:0}ol.src>li,ol.terms>li{padding:12px 0;border-top:1px solid var(--line);overflow-wrap:anywhere}
.src .u{font-size:.9375rem}.in{display:block;margin:4px 0 0;font:400 .875rem/1.5 system-ui,sans-serif;color:var(--mut)}.in b{color:var(--fg);font-weight:600}
.in a{color:var(--mut)}.terms .t{font-weight:600}.terms ul{margin:4px 0 0;padding-left:1.1em}.terms ul li{margin:4px 0}
.note{background:var(--panel);border-left:3px solid var(--acc);padding:16px;margin:24px 0;font-size:1rem}.note p{margin:0 0 8px}.note p:last-child{margin:0}
[hidden]{display:none!important}footer{max-width:48rem;margin:0 auto;padding:24px 16px 96px;color:var(--mut);font-size:.9375rem;border-top:1px solid var(--line)}footer a{color:var(--mut)}
@media (prefers-reduced-motion:no-preference){a{transition:color .2s ease}}"""

JS = r"""(function(){document.documentElement.classList.add('js');
var q=document.getElementById('q'),bk=document.getElementById('bk'),cnt=document.getElementById('count');
var items=[].slice.call(document.querySelectorAll('ol.src>li,ol.terms>li')),heads=[].slice.call(document.querySelectorAll('h3.letter'));
items.forEach(function(li){li._t=li.textContent.toLowerCase();});
function run(){var w=q.value.trim().toLowerCase().split(/\s+/).filter(Boolean),b=bk.value,n=0;
items.forEach(function(li){var ok=(!b||(' '+li.getAttribute('data-b')+' ').indexOf(' '+b+' ')>=0)&&w.every(function(x){return li._t.indexOf(x)>=0;});li.hidden=!ok;if(ok)n++;});
heads.forEach(function(h){var e=h.nextElementSibling,any=false;[].forEach.call(e.children,function(li){if(!li.hidden)any=true;});h.hidden=e.hidden=!any;});
cnt.textContent=(w.length||b)?n+' of '+items.length+' entries match':items.length+' entries';}
function fromHash(){var m=location.hash.match(/^#q=(.*)$/);if(m){q.value=decodeURIComponent(m[1].replace(/\+/g,' '));run();}}
var t;q.addEventListener('input',function(){clearTimeout(t);t=setTimeout(function(){run();history.replaceState(null,'',q.value?'#q='+encodeURIComponent(q.value):location.pathname);},150);});
bk.addEventListener('change',run);window.addEventListener('hashchange',fromHash);fromHash();if(!q.value)run();})();"""


def cites_html(cites):
    parts = []
    for b, pages in cites.items():
        links = ", ".join(f'<a href="{u}">{S.esc(n)}</a>' for u, n in pages.items())
        parts.append(f"<b>{NAMES[b]}</b>: {links}")
    return '<span class="in">' + "; ".join(parts) + "</span>"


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
        u = f' <a class="u" href="{S.esc(e["url"])}" rel="noopener">{S.esc(e["url"])}</a>' if e["url"] else ""
        alt = ('<span class="in">Also cited as: ' + " · ".join(e["alts"]) + "</span>") if e["alts"] else ""
        body.append(f'<li data-b="{" ".join(e["cites"])}">{e["text"]}{u}{alt}{cites_html(e["cites"])}</li>')
    body.append("</ol>")
    az = "".join(f'<a href="#w-{L.lower() if L != "#" else "num"}">{L}</a>' for L in letters)

    tb = []
    for e in terms:
        cl = "".join(f'<li>{c["text"]}{cites_html(c["where"])}</li>' for c in e["credits"].values())
        bs = sorted({b for c in e["credits"].values() for b in c["where"]})
        tb.append(f'<li data-b="{" ".join(bs)}"><span class="t">{S.esc(e["term"])}</span><ul>{cl}</ul></li>')

    books_w = sorted({b for e in ents for b in e["cites"]}, key=lambda b: NAMES[b])
    books_c = sorted({b for e in terms for c in e["credits"].values() for b in c["where"]}, key=lambda b: NAMES[b])
    opts = "".join(f'<option value="{b}">{NAMES[b]}</option>' for b in sorted(set(books_w) | set(books_c), key=lambda b: NAMES[b]))
    credit_only = [b for b in ("fractal", "feminine", "wook") if b not in books_w]
    no_list = ["children", "festival"]

    url = f"{S.DOMAIN}/sources"
    title = "Sources: Every Book’s Research in One List"
    desc = (f"Every source cited across the Noble Father Creations library in one searchable list: {len(ents)} works, "
            f"merged where books share them, and {len(terms)} terms with who named them, each linked to the chapters that use it.")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "en",
         "isPartOf": {"@id": S.DOMAIN + "/#site"}, "dateModified": S.TODAY, "license": S.LICENSE_URL},
        S.crumbs_ld([("Noble Father Creations", S.DOMAIN + "/"), ("Sources", url)]), S.PERSON, S.ORG]}
    import build_site as B
    menu = B.seal_menu()
    nl = lambda xs: ", ".join(f'<a href="/{b}">{NAMES[b]}</a>' for b in xs)
    page = ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            f"<title>{S.esc(title)}</title>\n<meta name=\"description\" content=\"{S.esc(desc)}\">\n<link rel=\"canonical\" href=\"{url}\">\n"
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Noble Father Creations">\n'
            f'<meta property="og:title" content="{S.esc(title)}">\n<meta property="og:description" content="{S.esc(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{S.DOMAIN}/og.png">\n'
            f'<meta property="og:image:alt" content="Noble Father Creations: free books by Shae Stovell">\n<meta name="twitter:card" content="summary_large_image">\n'
            f'<link rel="license" href="{S.LICENSE_URL}">\n<meta name="theme-color" content="#141019">\n<style>{CSS}</style>\n{menu[0]}\n'
            f'<script type="application/ld+json">{S.ld_json(ld)}</script>\n</head>\n<body>\n<main>\n'
            '<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Noble Father Creations</a> › Sources</nav>\n'
            f'<h1>Sources</h1>\n<p class="lede">Every source behind every book, in one place. {len(ents)} works cited and '
            f'{len(terms)} named ideas, each with the books and chapters that use it. Where two books cite the same work, it appears once.</p>\n'
            '<div class="note"><p><b>For researchers and the people cited here.</b> If a source is wrong, misattributed or stretched '
            'past what it says, write to <a href="mailto:dapperdadnfc@gmail.com">dapperdadnfc@gmail.com</a>. Corrections '
            'are made in the book and show up here the next time this page is built.</p>'
            f'<p>Books with a full bibliography: {nl(books_w)}. Books that credit who named each idea but have no bibliography yet: '
            f'{nl(credit_only)}. {nl(no_list)} have no source list.</p></div>\n'
            '<div class="tools" role="search"><label for="q">Search every source (a name, a term, a journal, a book)</label>'
            '<div class="row"><input id="q" type="search" autocomplete="off" spellcheck="false" placeholder="Try: Freyd, DARVO, coercive control">'
            f'<select id="bk" aria-label="Only show one book"><option value="">All books</option>{opts}</select></div>'
            '<p id="count" aria-live="polite"></p></div>\n'
            f'<h2 id="named">Who named what</h2>\n<p>The terms the books use, who coined or first described each one, and where it appears. '
            'Some ideas carry more than one credit line because books word them differently.</p>\n'
            f'<ol class="terms">{"".join(tb)}</ol>\n'
            f'<h2 id="works">Works cited</h2>\n<p>Research, books, laws, reports and services, A to Z.</p>\n'
            f'<nav class="az" aria-label="Jump to a letter">{az}</nav>\n' + "\n".join(body) + "\n</main>\n"
            f'<footer><p>{S.LICENSE_LINE}</p><p><a href="/">All books</a> · <a href="/topics">Topics</a> · '
            '<a href="/playbook/sources">Pattern Decoder sources</a></p></footer>\n'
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
    lost = [r for r in rows for _, u in r[3] if (f"/{r[0]}" if r[0] in NOT_LIVE_PAGES else u) not in links]
    print("chapter links missing from the page:", len(lost))
    print("rows with words missing from the page:", len(miss))
    for r in miss[:10]:
        print("   ", r[0], text(r[1])[:100])
    print("page size KB:", round(len(page.encode()) / 1024))
    return not lost and not miss


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(0 if check() else 1)
    _, ents, _, terms, page = build()
    print(f"sources: {len(ents)} works, {len(terms)} terms, {round(len(page.encode())/1024)} KB -> hub/sources.html")
