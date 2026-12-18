#!/usr/bin/env python3
"""Build any Book Flow v4 book from its source: one engine, one skin per book.

Run:  python3 scripts/book/build_book.py <slug> [--og]

Reads content/<slug>-v2/ (plan.json, old_routes.json, NN-*.md) and the book's skin, named in book.json under
"build": {"skin": "design/<slug>-v1/skin.py", "version": ...}. Writes library/<slug>/: one page per chapter and tool,
index.html (the skin's cover page), contents.html, search.html (offline, nothing sent anywhere), all.html (the whole
book on one page, for offline reading and print), redirect pages for retired addresses, sitemap.xml.

The engine is shared, the skin is not (docs/BOOK-FLOW-V4.md section 2). The engine owns the mechanics every book
shares: chapter pages with the short answer, sources, "Next, if this is you", the rail, the dock, Just the steps,
Discreet mode, Leave, search, the one-page book, contents, redirects, the sitemap and the structured data. The skin owns
what is the book's own: BOOK (title, version, description, notice), FONTS, CSS, the part colours (part_vars,
part_accent), crisis pages, phone-number pages, the cover page (index_html) and the share card. The hooks a skin must
define are listed in SKIN_NEEDS below.

Proof (Step 0 of the flow): for The Long After this engine with design/longafter-v6/skin.py writes the same bytes as
scripts/seo/build_longafter_v2.py (scripts/book/build-proof.sh longafter).
"""
import html
import importlib.util as _iu
import json
import os
import re
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/seo"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo_common as S  # noqa: E402
import shell as SH  # noqa: E402
from shell import smart, inline, telify, md, split_sources, plain, ico, mask, ICONS  # noqa: E402,F401

SKIN_NEEDS = ["BOOK", "FONTS", "CSS", "CRISIS", "TEL_PAGES", "OG_ALT", "HELP_SLUG", "ABOUT_SLUG", "ABOUT_LABEL", "PRELOAD",
              "PARTS_HEADING", "CONTENTS_DESC", "part_vars", "part_accent", "callnow", "index_html"]
ROMAN = {"i": "I", "ii": "II", "iii": "III", "iv": "IV", "v": "V", "vi": "VI", "vii": "VII", "viii": "VIII",
         "ix": "IX", "x": "X", "xi": "XI", "xii": "XII", "xiii": "XIII", "xiv": "XIV", "xv": "XV"}
MANIFEST = json.loads((ROOT / "site_manifest.json").read_text())
META, META_BODY = {}, {}
K = None            # the skin (a module)
HOUSE = None        # the shared catalogue drawer, seal menu and beacon (shell.house)


def setup(slug):
    """Load the book's source and skin; set the engine's globals."""
    global SLUG, SRC, OUT, BASE, URL, PLAN, OLD, CH, ORDER, PARTS, JS, K, BOOKCFG
    SLUG = slug
    SRC = ROOT / f"content/{slug}-v2"
    BOOKCFG = json.loads((SRC / "book.json").read_text())
    build = dict(BOOKCFG.get("build") or {})
    # Redesign staging (scripts/redesign/rd.py): build with another skin into another folder, so live output and
    # book.json are never touched while a redesign is being judged. Both unset = exactly the normal build.
    if os.environ.get("RD_SKIN"): build["skin"] = os.environ["RD_SKIN"]
    if os.environ.get("RD_OUT"): build["out"] = os.environ["RD_OUT"]
    assert build.get("skin"), f"{SRC}/book.json has no build.skin: name the book's skin file (design/<slug>-v1/skin.py)"
    OUT = ROOT / build.get("out", f"library/{slug}")
    BASE = "/" + slug
    URL = S.DOMAIN + BASE
    PLAN = json.loads((SRC / "plan.json").read_text())
    OLD = json.loads((SRC / "old_routes.json").read_text())
    CH = {c["slug"]: c for c in PLAN["chapters"]}
    ORDER = [c["slug"] for c in PLAN["chapters"]]
    PARTS = {p["id"]: p for p in PLAN["parts"]}
    SH.BASE = BASE
    JS = SH.js(OLD["chapters"], OLD["routes"], BASE)
    # the skin runs with the engine's names already defined, so its CSS and cover page can use them directly
    K = types.ModuleType(f"skin_{slug}")
    K.__file__ = str(ROOT / build["skin"])
    for name in ("html", "json", "re", "S", "SH", "smart", "inline", "telify", "md", "split_sources", "plain", "ico",
                 "mask", "ICONS", "ROOT", "SRC", "OUT", "BASE", "URL", "PLAN", "OLD", "CH", "ORDER", "PARTS", "META",
                 "META_BODY", "MANIFEST", "ROMAN", "frame", "simple", "contents_list", "tools_list"):
        setattr(K, name, globals()[name])
    exec(compile((ROOT / build["skin"]).read_text(), K.__file__, "exec"), K.__dict__)
    missing = [n for n in SKIN_NEEDS if not hasattr(K, n)]
    assert not missing, f"{build['skin']} does not define {missing}"
    return K


# ---------------------------------------------------------------- page frame
def leave_ctl(named=False):
    """The Leave control. A skin that sets LEAVE_HREF gets a real link, so Leave still leaves with scripts off
    (scripts still blank the page first); without it, today's button."""
    label = ' aria-label="Leave this page now"' if named else ""
    href = getattr(K, "LEAVE_HREF", "")
    if href:
        return f'<a class="leave" href="{html.escape(href)}" data-leave rel="noreferrer"{label}>Leave</a>'
    return f'<button class="leave" type="button" data-leave{label}>Leave</button>'


def frame(*, title, desc, url, ld, body, part, robots=None, og_type="article", extra_css=""):
    theme, root_vars = K.part_vars(part)
    hc, hh, hj, beacon = HOUSE
    head = S.head_tags(K.BOOK, title, desc, url, f"{URL}/og.png", K.OG_ALT, og_type)
    if robots:
        head = re.sub(r'<meta name="robots"[^>]*>', f'<meta name="robots" content="{robots}">', head)
    body = body.replace('<div class="sky"', '<div class="sky" role="region" aria-label="Title"', 1)
    title_txt = K.BOOK["title"]
    return ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n" + head +
            f'<meta name="theme-color" content="{theme}">\n'
            + "".join(f'<link rel="preload" href="{BASE}/f/{f}.woff2" as="font" type="font/woff2" crossorigin>\n' for f in K.PRELOAD) +
            "<script>document.documentElement.className+=' js'</script>\n"
            f"<style>{K.FONTS}{K.CSS}{extra_css}{root_vars}</style>\n{hc}\n"
            + (f'<script type="application/ld+json">{S.ld_json(ld)}</script>\n' if ld else "") + "</head>\n<body>\n"
            + (f'<header class="bar">{leave_ctl(True)}<a class="skip" href="#text">Skip to the text</a>'   # LEAVE_FIRST: Leave is the first stop in the tab order
               f'<a class="home" href="{BASE}">{title_txt}</a>'
               f'<a class="b" href="{BASE}/search">Search</a><a class="b" href="{BASE}/{K.HELP_SLUG}">Help</a></header>\n'
               if getattr(K, "LEAVE_FIRST", False) else
            '<a class="skip" href="#text">Skip to the text</a>\n'
            f'<header class="bar"><a class="home" href="{BASE}">{title_txt}</a>'
            f'<a class="b" href="{BASE}/search">Search</a><a class="b" href="{BASE}/{K.HELP_SLUG}">Help</a>'
            f'{leave_ctl(True)}</header>\n')
            + body +
            f'\n<footer><div class="wrap"><p>{S.LICENSE_LINE}</p><p>{K.BOOK["notice_short"]} '
            f'<a href="{BASE}/{K.ABOUT_SLUG}">{K.ABOUT_LABEL}</a>.</p>'
            + (f'<p class="help">{S.HELP_LINE}</p>' if getattr(K, "HELP_FOOT", False) else "") +   # owner, round 4 (13 Dec 2026): a skin opts in
            f'<nav aria-label="More"><a href="{BASE}">{title_txt}</a><a href="{BASE}/contents">Every chapter</a>'
            f'<a href="{BASE}/search">Search</a><a href="{BASE}/all">The whole book on one page</a><a href="/playbook">The Pattern Decoder</a>'
            '<a href="/topics">All topics</a><a href="/">Noble Father Creations</a></nav>'
            '<button class="disc" type="button" data-discreet aria-pressed="false" data-js>Discreet mode</button></div></footer>\n'
            + hh + "\n" + hj + "\n" + JS + "\n" + (K.EXTRA_JS + "\n" if getattr(K, "EXTRA_JS", "") else "") + (PRIVATE_SEARCH_JS + "\n" if getattr(K, "SEARCH_PRIVATE", False) else "") + beacon + "\n</body>\n</html>\n")


def loc_line(c):
    if c["part"] == "start":
        return f'<a href="{BASE}">Start here</a>'
    if c["part"] == "tools":
        return f'<a href="{BASE}#toolbox">Toolbox</a>'
    p = PARTS[c["part"]]
    k = p["chapters"].index(c["slug"]) + 1   # position within the part (plans that number chapters across the whole book still read right)
    head = f'{part_label(c["part"])}: {html.escape(p["title"])}' if c["part"] in ROMAN else html.escape(p["title"])
    pos = f', chapter {k} of {len(p["chapters"])}' if getattr(K, "POSITION", True) else ""   # a skin sets POSITION = False to drop "chapter k of n" (The Loop keeps no position counter)
    return f'<a href="{BASE}#part-{c["part"]}">{head}</a>{pos}'


def part_label(pid):
    """'Part IV', or just the part's title for an unnumbered part such as a remake's "back" (back of the book)."""
    return f"Part {ROMAN[pid]}" if pid in ROMAN else "Back of the book"


def crumbs(c, url):
    trail = [("Noble Father Creations", S.DOMAIN + "/"), (K.BOOK["title"], URL)]
    if c["part"] not in ("start", "tools"):
        trail.append((f"{part_label(c['part'])}: {PARTS[c['part']]['title']}" if c['part'] in ROMAN else PARTS[c['part']]['title'], f"{URL}#part-{c['part']}"))
    trail.append((c["title"], url))
    return S.crumbs_ld(trail)


def faq_items(body):
    out = []
    for q, a in re.findall(r"^\*\*(.+?\?)\*\* (.+?) \[Read more\]", body, re.M):
        out.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(md(a))}})
    return out


def terms(body):
    return [{"@type": "DefinedTerm", "name": t.rstrip("."), "description": plain(md(d.split("[")[0])).strip()}
            for t, d in re.findall(r"^\*\*(.+?)\*\* (.+)$", body, re.M)]


# ---------------------------------------------------------------- one chapter page
def page(slug, ch, pos):
    c = CH[slug]
    m = ch["meta"]
    url = f"{URL}/{slug}"
    main, src = split_sources(ch["body"])
    body_html = md(main)
    if slug in K.TEL_PAGES:
        body_html = getattr(K, "TELIFY", telify)(body_html)   # a skin may wrap telify to link more lines (The Loop: text lines, +1 numbers)
    callnow = K.callnow(slug)
    src_html = ""
    if src:
        src_html = '<details class="sources"><summary>Sources for this page</summary>' + md(src) + "</details>"
    # next, if this is you: the next page in reading order, then the first in-text chapter links
    links = []
    i = ORDER.index(slug)
    if i + 1 < len(ORDER):
        links.append(("Next", ORDER[i + 1]))
    for t in re.findall(r"\]\(ch:([a-z0-9-]+)", main):
        if t != slug and t not in [l[1] for l in links]:
            links.append(("Related", t))
        if len(links) >= 3:
            break
    nxt = ('<nav class="next" aria-labelledby="nx-h"><h2 id="nx-h">Next, if this is you</h2><ul>'
           + "".join(f'<li><a href="{BASE}/{t}"><small>{k}</small>{html.escape(CH[t]["title"])}</a></li>' for k, t in links)
           + "</ul></nav>")
    # whole sentences only, never cut with "…" (pass B, 13 Dec); a skin opts in with WHOLE_DESC = True
    # (every skin sets it now, The Long After since its own pass on 13 Dec; build-proof no longer matches the old builder)
    # a chapter may give its own "desc:" header line where its short answer does not make a whole-sentence snippet
    desc = (S.describe([inline(m.get("desc") or m["short"])], body_html,
                       tail=[f"From {K.BOOK['title']} by Shae Stovell, free to read online.", "Free to read online."])
            if getattr(K, "WHOLE_DESC", False) else S.clip(m["short"], 158))
    title = m["seo"]
    node = {"@type": "Chapter", "@id": url + "#chapter", "name": c["title"], "position": pos, "url": url,
            "isPartOf": {"@id": URL + "#book"}, "author": {"@id": S.PERSON["@id"]}, "inLanguage": "en",
            "isAccessibleForFree": True, "license": S.LICENSE_URL, "description": m["short"], "abstract": m["short"],
            "keywords": ", ".join([c["keyword"]] + c["keywords2"])}
    if c["keywords2"]:
        node["alternateName"] = c["keywords2"]
    cites = [re.sub(r"[*_]", "", l[2:]).strip() for l in src.splitlines() if l.startswith("- ")] if src else []
    if cites:
        node["citation"] = cites
    graph = [{"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "en",
              "isPartOf": {"@id": URL + "#book"}, "breadcrumb": {"@id": url + "#crumbs"}, "datePublished": K.BOOK.get("published", "2026-11-22"), "dateModified": S.TODAY,
              "author": {"@id": S.PERSON["@id"]}, "isAccessibleForFree": True, "license": S.LICENSE_URL,
              "primaryImageOfPage": f"{URL}/og.png", "mainEntity": {"@id": url + "#chapter"}},
             node, dict(crumbs(c, url), **{"@id": url + "#crumbs"}), S.book_node(K.BOOK), S.PERSON, S.ORG]
    if slug == getattr(K, "FAQ_SLUG", None):
        graph[0]["@type"] = ["WebPage", "FAQPage"]
        graph[0]["mainEntity"] = faq_items(main)
    if slug == getattr(K, "TERMS_SLUG", None):
        graph.append({"@type": "DefinedTermSet", "@id": url + "#terms", "name": K.TERMS_NAME, "hasDefinedTerm": terms(main)})
    h2s = [(i, plain(t)) for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body_html)]
    mins = max(1, round(len(plain(body_html + " " + m["short"]).split()) / 220))
    jump = "".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in h2s)
    otp = f'<details class="otp"><summary>On this page</summary><ol>{jump}</ol></details>' if len(h2s) >= 5 else ""
    title_h = html.escape(smart(c["title"]))
    end = (f'<aside class="end" aria-label="Who made this"><p>{html.escape(MANIFEST["who_made_this"])} '
           f'<a href="{MANIFEST["about_url"]}">Who made this →</a></p>'
           + ('<p class="share" data-js>Know someone this would help? <button type="button" data-share>Share this page</button></p>'
              if getattr(K, "SHARE", True) else "") + '</aside>'   # a skin sets SHARE = False to drop the share line (The Silence: a copied or shared link can be found later)
           if slug not in K.CRISIS else "")
    # the book's last page names two or three sibling books, once, as plain links (pass B, 13 Dec; a skin sets RELATED_LINE;
    # RELATED_SLUG puts it on another page, for a book whose last page in reading order is not its closing page)
    if slug == getattr(K, "RELATED_SLUG", ORDER[-1]) and getattr(K, "RELATED_LINE", ""):
        end += f'<aside class="end related" aria-label="Other books by the author"><p>{K.RELATED_LINE}</p></aside>'
    chrome = (('<div class="prog" aria-hidden="true"><i></i></div>' if getattr(K, "PROGRESS", True) else "")   # a skin sets PROGRESS = False to drop the scroll bar (The Loop refuses progress mechanics)
              + f'<nav class="rail" aria-label="This chapter"><p class="r-loc">{loc_line(c)}</p><p class="r-t">{title_h}</p>'
              + (f'<ol>{jump}</ol>' if h2s else "") +
              leave_ctl() + '</nav>'
              '<nav class="dock" aria-label="Quick actions"><button type="button" data-mode-toggle aria-pressed="false" data-js>Just the steps</button>'
              f'<a href="{BASE}/contents">Contents</a>{leave_ctl()}</nav>\n')
    body = (f'{chrome}<div class="sky"><div class="in"><p class="loc">{loc_line(c)}</p>'
            f'<h1 id="top">{title_h}</h1><p class="q">{html.escape(smart(m["question"]))}</p>'
            f'<p class="by">By <a href="{MANIFEST["about_url"]}">{MANIFEST["author"]}</a> · Last reviewed <time datetime="{S.TODAY}">{S.TODAY_HUMAN}</time> · <span style="white-space:nowrap">{mins} min read</span></p>'
            '<div class="hrow"><div class="tools" data-js><div class="mode" role="group" aria-label="How much to show">'
            '<button type="button" data-mode="full" aria-pressed="true">Full read</button><button type="button" data-mode="steps" aria-pressed="false">Just the steps</button></div>'
            f'<button class="disc" type="button" data-discreet aria-pressed="false">Discreet mode</button></div>{otp}</div></div></div>\n'
            f'<main id="text">{callnow}<section class="short" aria-label="The short answer"><p class="lab">The short answer</p>'
            f'<p>{(inline(m["short"]))}</p></section>\n<p class="notice">{K.BOOK["notice_short"]} <a href="{BASE}/{K.ABOUT_SLUG}">Full notice</a>.</p>\n<article>{body_html}</article>{src_html}{nxt}{end}</main>')
    return frame(title=title, desc=desc, url=url, ld={"@context": "https://schema.org", "@graph": graph}, body=body, part=c["part"])


# ---------------------------------------------------------------- lists and the shared pages
def contents_list():
    out = ['<ol class="path">']
    for pid in [p["id"] for p in PLAN["parts"] if p["id"] not in ("start", "tools")]:
        p = PARTS[pid]
        out.append(f'<li id="part-{pid}" style="--pa:{K.part_accent(pid)}"><h3 id="ph-{pid}"><small>{"PART " + ROMAN[pid] if pid in ROMAN else ""}</small>{html.escape(p["title"])}</h3><ol>')
        for s in p["chapters"]:
            c = CH[s]
            out.append(f'<li><a href="{BASE}/{s}"><b>{html.escape(c["title"])}</b><span>{html.escape(smart(META[s]["question"]))}</span></a></li>')
        out.append("</ol></li>")
    out.append("</ol>")
    return "\n".join(out)


def tools_list():
    if "tools" not in PARTS:
        return ""
    return ('<ul class="where" id="toolbox-list">' + "".join(
        f'<li><a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a></li>' for s in PARTS["tools"]["chapters"]) + "</ul>")


def simple(title, desc, url, inner, robots=None, part="start", ld=None):
    t = K.BOOK["title"]
    body = (f'<div class="sky"><div class="in"><p class="loc"><a href="{BASE}">{t}</a></p><h1 id="top">{title}</h1></div></div>'
            f'<main id="text"><div class="wrap" style="padding-top:24px">{inner}</div></main>')
    return frame(title=f"{plain(title)} · {t}", desc=desc, url=url, ld=ld, body=body, part=part, robots=robots)


# SEARCH_PRIVATE (skin switch, off by default): a skin's own search box (input id="q", with no name, so a form sent
# with scripts off carries no words) goes to the search page with the words after '#' instead of in '?q=': a fragment
# is never sent to the server, and the search page wipes it from the address and history as soon as it reads it.
PRIVATE_SEARCH_JS = ("<script>document.addEventListener('submit',function(e){var i=e.target.querySelector('#q');if(!i)return;"
                     "e.preventDefault();var v=i.value.trim();location.href=e.target.action+(v?'#q='+encodeURIComponent(v):'')})</script>")


def search_html():
    idx = [{"s": s, "t": CH[s]["title"], "q": META[s]["question"],
            "k": " ".join([CH[s]["keyword"]] + CH[s]["keywords2"] + re.findall(r"^## (.+)$", META_BODY[s], re.M)),
            "a": META[s]["short"]} for s in ORDER]
    # SEARCH_SEALED (skin switch, off by default): the search page's own box gets no name, so pressing Enter with
    # scripts off sends no words to the server (onsubmit only runs with scripts), and spellcheck is off, because a
    # browser's enhanced spellchecker sends what is typed in a checked field to its maker's servers.
    sealed = getattr(K, "SEARCH_SEALED", False)
    inner = (f'<form class="find" action="{BASE}/search" method="get" role="search" onsubmit="return false">'
             '<label class="skip" for="sq">Search the book</label>'
             + ('<input id="sq" type="search" placeholder="Type it the way you’d say it" autocomplete="off" spellcheck="false">' if sealed else
                '<input id="sq" name="q" type="search" placeholder="Type it the way you’d say it" autocomplete="off">')
             + '<button type="button" id="sb">Search</button></form><p class="lede" style="color:var(--fg2)">Nothing you type is sent anywhere or saved.</p>'
             + (f'<noscript><p class="lede">{K.SEARCH_NOSCRIPT}</p></noscript>' if getattr(K, "SEARCH_NOSCRIPT", "") else "") +   # a skin names what to do when search can't run (scripts off)
             '<ul class="results" id="res" aria-live="polite"></ul>'
             f'<script>var I={json.dumps(idx)};'
             "function n(s){return s.toLowerCase().replace(/[’']/g,'').replace(/[^a-z0-9 ]+/g,' ')}"
             "function go(){var q=n(document.getElementById('sq').value).split(' ').filter(function(w){return w.length>2});var r=document.getElementById('res');r.innerHTML='';if(!q.length)return;"
             "var sc=I.map(function(x){var t=n(x.t),k=n(x.k+' '+x.q),a=n(x.a),s=0;q.forEach(function(w){if(t.indexOf(w)>-1)s+=5;if(k.indexOf(w)>-1)s+=3;if(a.indexOf(w)>-1)s+=1;});return [s,x]}).filter(function(p){return p[0]>0}).sort(function(a,b){return b[0]-a[0]}).slice(0,12);"
             f"if(!sc.length){{r.innerHTML='<li>No match. Try other words, or see <a href=\"{BASE}/{getattr(K, 'TERMS_SLUG', 'contents')}\">A to Z</a>.</li>';return}}"
             f"sc.forEach(function(p){{var x=p[1],li=document.createElement('li'),a=document.createElement('a');a.href='{BASE}/'+x.s;a.textContent=x.t;var sp=document.createElement('span');sp.textContent=x.q;a.appendChild(sp);li.appendChild(a);r.appendChild(li)}})}}"
             "document.getElementById('sb').onclick=go;document.getElementById('sq').oninput=go;"
             + ("var h=location.hash.match(/^#q=(.+)$/),u=h?decodeURIComponent(h[1]):null;if(h)history.replaceState(null,'',location.pathname);"   # SEARCH_PRIVATE: the words come after '#', so they never reach a server log, and are wiped from the address and history at once
                if getattr(K, "SEARCH_PRIVATE", False) else "var u=new URLSearchParams(location.search).get('q');")
             + "if(u){document.getElementById('sq').value=u;go()}</script>")
    return simple("Search", f"Search {K.BOOK['title']}. Nothing you type leaves this page.", f"{URL}/search", inner, robots="noindex, follow")


def _own_ids(h, s):
    """On the one-page book, a skin that sets ALL_UNIQUE_IDS gets each chapter's heading ids (and the links to them)
    prefixed with the chapter's slug, so two chapters' "Sources" or "The two-minute version" no longer share an id."""
    if not getattr(K, "ALL_UNIQUE_IDS", False):
        return h
    return re.sub(r'(id|href)="#?([^"]+)"', lambda m: (f'id="{s}--{m.group(2)}"' if m.group(1) == "id" else
                  f'href="#{s}--{m.group(2)}"' if m.group(0).startswith('href="#') else m.group(0)), h)


def all_html():
    parts = []
    for s in ORDER:
        c, mm = CH[s], META[s]
        main, _ = split_sources(META_BODY[s])
        body = md(main)
        if getattr(K, "TELIFY_ALL", False) and s in K.TEL_PAGES:   # a skin may make the one-page book's numbers tappable too
            body = getattr(K, "TELIFY", telify)(body)
        parts.append(f'<section id="{s}"><h2 style="font:400 2rem/1.15 var(--disp);color:#fff;margin:2.4em 0 .2em">{html.escape(c["title"])}</h2>'
                     f'<p class="q" style="color:var(--fg2)">{html.escape(smart(mm["question"]))}</p>'
                     f'<div class="short" style="margin:16px 0"><p class="lab">The short answer</p><p>{(inline(mm["short"]))}</p></div>'
                     f'<article>{_own_ids(body, s)}</article></section>')
    toc = "<ol>" + "".join(f'<li><a href="#{s}">{html.escape(CH[s]["title"])}</a></li>' for s in ORDER) + "</ol>"
    inner = ('<p class="lede">The whole book on one page, for reading offline or printing. Save this page to keep it on your device. '
             f'Each chapter also has its own page with sources.</p><details><summary>Contents</summary>{toc}</details>' + "".join(parts))
    return simple("The whole book on one page", f"{K.BOOK['title']}, every chapter on one page.", f"{URL}/all", inner, robots="noindex, follow")


def _src_key(t):
    return re.sub(r"[^a-z0-9]+", " ", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t).lower()).strip()


def sources_html():
    """Every source in the book on one page, each with the chapters that cite it (14 Dec 2026; the pattern The Weighing
    and The Long After already had). Web addresses are links (shell.autolink)."""
    seen = {}
    for s in ORDER:
        _, src = split_sources(META_BODY[s])
        for line in src.splitlines():
            m = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*\S)\s*$", line)
            if m:
                e = seen.setdefault(_src_key(m.group(1)), [m.group(1), []])
                if s not in e[1]:
                    e[1].append(s)
    items = sorted(seen.values(), key=lambda e: _src_key(e[0]))
    t = K.BOOK["title"]
    lis = "".join(f'<li>{inline(e[0])} <span class="cited">Cited in: '
                  + ", ".join(f'<a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a>' for s in e[1]) + "</span></li>" for e in items)
    inner = (f'<p class="lede">Every source named in the chapters of {html.escape(t)}, {len(items)} in all, in one list. '
             'Each one says which chapters use it, and links to the original where it is online.</p>'
             '<style>.srclist{padding-left:1.4em}.srclist li{margin:.8em 0}.srclist a{overflow-wrap:anywhere}'
             '.srclist .cited{display:block;color:var(--fg2);font-size:.9em}</style>'
             f'<ol class="srclist">{lis}</ol>'
             f'<p class="notice" style="margin-top:28px">{K.BOOK["notice_short"]} <a href="{BASE}/{K.ABOUT_SLUG}">Full notice</a>.</p>')
    graph = [{"@type": "CollectionPage", "@id": URL + "/sources", "url": URL + "/sources", "name": f"{t}: Sources",
              "isPartOf": {"@id": URL + "#book"}, "inLanguage": "en", "dateModified": S.TODAY},
             S.crumbs_ld([("Noble Father Creations", S.DOMAIN + "/"), (t, URL), ("Sources", URL + "/sources")]), S.book_node(K.BOOK), S.PERSON, S.ORG]
    return simple("Sources", f"Every source cited in {t}, {len(items)} in all, with links and the chapters that use each one.",
                  URL + "/sources", inner, ld={"@context": "https://schema.org", "@graph": graph}), len(items)


def contents_html():
    t = K.BOOK["title"]
    hid, htxt = K.PARTS_HEADING
    tools = f'<h2 id="toolbox">Toolbox</h2>{tools_list()}' if "tools" in PARTS else ""
    inner = (f'<p class="lede">Every chapter of {t}, by part. {len(ORDER) if getattr(K, "COUNT_ALL", False) else len([s for s in ORDER if CH[s]["part"] not in ("start","tools")])} chapters, free to read.</p>'
             f'<h2 id="{hid}" style="font:400 1.6rem/1.2 var(--disp);color:#fff">{htxt}</h2>{contents_list()}{tools}'
             f'<p style="margin-top:28px"><a href="{BASE}/sources">Every source in the book, in one list</a></p>'
             f'<p class="notice" style="margin-top:28px">{K.BOOK["notice_short"]} <a href="{BASE}/{K.ABOUT_SLUG}">Full notice</a>.</p>')
    graph = [{"@type": "CollectionPage", "@id": URL + "/contents", "url": URL + "/contents", "name": f"{t}: Every Chapter",
              "isPartOf": {"@id": URL + "#book"}, "inLanguage": "en", "dateModified": S.TODAY,
              "mainEntity": {"@type": "ItemList", "numberOfItems": len(ORDER), "itemListElement": [
                  {"@type": "ListItem", "position": i + 1, "url": f"{URL}/{s}", "name": CH[s]["title"]} for i, s in enumerate(ORDER)]}},
             S.crumbs_ld([("Noble Father Creations", S.DOMAIN + "/"), (t, URL), ("Every chapter", URL + "/contents")]),
             S.book_node(K.BOOK), S.PERSON, S.ORG]
    return simple("Every chapter", K.CONTENTS_DESC, URL + "/contents", inner, ld={"@context": "https://schema.org", "@graph": graph})


def redirect_html(to):
    """A retired address. One h1 like every other page, and the beacon (owner rule: every page; Long After pass, 13 Dec),
    so the page is whole without a visit-counter run after the build."""
    u = f"{URL}/{to}"
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex, follow">'
            f'<link rel="canonical" href="{u}"><meta http-equiv="refresh" content="0; url={BASE}/{to}"></head>'
            f'<body><h1>This page has moved</h1><p>Its new address: <a href="{BASE}/{to}">{BASE}/{to}</a></p>{HOUSE[3]}</body></html>\n')


# ---------------------------------------------------------------- build
def main(argv):
    global HOUSE
    args = [a for a in argv if not a.startswith("--")]
    assert args, "usage: build_book.py <slug> [--og] [--preview]"
    setup(args[0])
    chs = SH.parse(SRC)
    missing = [s for s in ORDER if s not in chs]
    assert not missing, f"unwritten pages: {missing}"
    thin = [s for s in ORDER if not all(chs[s]["meta"].get(k) for k in ("seo", "question", "short"))]
    if thin and "--preview" not in argv:
        raise SystemExit(f"pages missing seo/question/short: {thin[:8]}{' ...' if len(thin) > 8 else ''} (use --preview to build a draft anyway)")
    for s in ORDER:
        if "--preview" in argv:   # a draft build while chapters are still being written: never deploy one
            m = chs[s]["meta"]
            m.setdefault("seo", CH[s]["title"]); m.setdefault("question", ""); m.setdefault("short", CH[s]["title"])
            CH[s].setdefault("keywords2", [])
        META[s] = chs[s]["meta"]; META_BODY[s] = chs[s]["body"]
    HOUSE = SH.house(SLUG)
    if not getattr(K, "HOUSE_VEIL", True):   # a skin that hides the house's page-change veil sets HOUSE_VEIL = False to drop
        hc, hh, hj, beacon = HOUSE           # the veil's click handler too: in browsers without view transitions it holds
        hj, n = re.subn(r"document\.addEventListener\('click',function\(e\)\{\s*if\(nativeVT\|\|reduced\|\|.*?\},true\);",
                        "", hj, count=1, flags=re.S)   # every internal link 190ms behind a veil the skin never shows
        assert n == 1, "HOUSE_VEIL: the house veil's click handler was not found; check scripts/book/shell.py house()"
        HOUSE = (hc, hh, hj, beacon)
    keep ={"index.html", "contents.html", "search.html", "all.html", "sources.html", "AUDIT.md", "DESIGN-STATE.md", "qa.js"} | set(getattr(K, "KEEP", ()))
    POST = getattr(K, "POST", None) or (lambda kind, slug, h: h)   # skin hook, default off: reshape a built page's chrome (top bar, rail, dock, block order); the words must survive (text-diff gate)
    for i, s in enumerate(ORDER, 1):
        S.write(OUT / f"{s}.html", POST("chapter", s, page(s, chs[s], i)))
        keep.add(f"{s}.html")
    for old, new in PLAN.get("old_redirects", {}).items():
        S.write(OUT / f"{old}.html", redirect_html(new)); keep.add(f"{old}.html")
    S.write(OUT / "index.html", K.index_html())
    S.write(OUT / "contents.html", POST("contents", "contents", contents_html()))
    S.write(OUT / "search.html", POST("search", "search", search_html()))
    S.write(OUT / "all.html", POST("all", "all", all_html()))
    src_page, n_src = sources_html()
    S.write(OUT / "sources.html", POST("sources", "sources", src_page))
    stale = [f.name for f in OUT.glob("*.html") if f.name not in keep]
    for n in stale:
        (OUT / n).unlink()
    urls = [URL, URL + "/contents", URL + "/sources"] + [f"{URL}/{s}" for s in ORDER]
    S.write(OUT / "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"  <url><loc>{u}</loc><lastmod>{S.TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    if "--og" in argv and hasattr(K, "share_card"):
        K.share_card()
    print(f"{SLUG} {K.BOOK['version']}: {len(ORDER)} pages + index, contents, search, all, sources ({n_src}); {len(stale)} stale pages removed; sitemap {len(urls)} URLs")


if __name__ == "__main__":
    main(sys.argv[1:])
