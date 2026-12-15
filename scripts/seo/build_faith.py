#!/usr/bin/env python3
"""The Sacred Divide: findability pass over the pages scripts/sacred-divide-site.py generates.

The Sacred Divide is already one page per tradition (34) plus a front page, so no text is split or
moved. This step adds, idempotently (every tag carries data-seo / data-seo-block):
  * title, description, canonical, Open Graph, Twitter card, JSON-LD (Book / Chapter / BreadcrumbList);
  * ids on the few headings without one;
  * a one-line notice + the licence at the foot of each tradition page, and a full notice on the front page;
  * the v6 entry in the front page's Updates, og.png and sitemap.xml.

ALWAYS run after scripts/sacred-divide-site.py (sites.json buildCommand says so), or a rebuild drops it.
Run: python3 scripts/seo/build_faith.py
"""
import html
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo_common as S
from bs4 import BeautifulSoup

OUT = S.ROOT / "library/faith"
CONTACT = "dapperdadnfc@gmail.com"
BOOK = {
    "slug": "faith", "title": "The Sacred Divide", "version": "v6.2",
    "fonts": ["Codex Display", "Newsreader"],
    "theme": {"scheme": "dark", "bg": "#141010", "fg": "#ECE4D6", "fg2": "#BCB1A0", "panel": "#1E1817",
              "line": "#2E2624", "glow": "#33231a", "acc": "#C9A35B", "accink": "#141010",
              "disp": "'Codex Display',Georgia,serif", "body": "'Newsreader',Georgia,serif"},
    "description": ("A free, sourced record of how institutional power works inside 34 religious traditions, each held to "
                    "the same standard: leadership, money, disclosure, what leaving costs, and 30 control techniques graded "
                    "with evidence."),
    "index_title": "The Sacred Divide: How Power Works in 34 Faiths (Free, Sourced)",
    "index_desc": ("How institutional power works inside 34 religious traditions, each held to one standard and every claim "
                   "sourced. Free to read, with PDFs."),
    "genre": ["Religion", "Sociology of religion", "Investigative reference"],
    "about": ["Religious authority", "Spiritual abuse", "High-control groups", "Coercive control", "Shunning",
              "Religious freedom", "Financial transparency", "Leaving religion"],
    "keywords": ["spiritual abuse", "high-control religion", "shunning", "leaving a religion", "church financial transparency",
                 "religious trauma", "free book"],
    "notice_short": ("A sourced record of institutional teachings and practices, not a judgement of individual believers; "
                     "not legal, medical or religious advice."),
    "notice_href": "/faith#notice",
}
NOTICE_INDEX = f"""<section id="notice" data-seo-block style="max-width:44rem;margin:48px auto;padding:24px;border:1px solid #2E2624;border-radius:12px;color:#BCB1A0;font:400 1rem/1.6 'Newsreader',Georgia,serif">
<h2 id="h-notice" style="font:600 1.25rem/1.3 'Codex Display',Georgia,serif;color:#ECE4D6;margin:0 0 12px">About this record</h2>
<p style="margin:0 0 12px">The Sacred Divide describes how institutions are organized and what they teach and practise, using cited sources on every page. It is about institutions, not the faith or worth of the people in them, and it is not legal, medical or religious advice. If you are in danger, contact emergency services; each page lists help lines.</p>
<p style="margin:0 0 12px">The evidence grades on each page are my own judgment as of December 2026, made from the sources listed there. They are not court findings or researchers' verdicts, and a source for each grade is still being added. These grades haven't been reviewed yet, and the institutions haven't been asked to reply.</p>
<p style="margin:0 0 12px">Every page lists its sources and its own corrections. If you find an error, write to <a href="mailto:{CONTACT}" style="color:#C9A35B">{CONTACT}</a> and it will be reviewed and corrected.</p>
<p style="margin:0 0 12px">{S.AI_LINE_BOOK.replace('<a href="/about">', '<a href="/about" style="color:#C9A35B">')} {S.REVIEW_LINE}</p>
<p style="margin:0 0 12px">Privacy facts: no ads, no cookies, no accounts, nothing you read is stored. The only thing counted is an anonymous page visit (Cloudflare Web Analytics).</p>
<p style="margin:0 0 12px">Where the names come from: the thirty techniques draw on named research, and each technique's entry on a tradition page says where its name comes from. "Coercive control" is Evan Stark's term (<i>Coercive Control</i>, 2007).</p>
<p style="margin:0 0 12px">Other named ideas in these pages: cognitive dissonance, Leon Festinger (1957); peak experience, Abraham Maslow (1964); burnout, Herbert Freudenberger (1974); emotional labor, Arlie Hochschild (1983); the shadow, as in shadow work, Carl Jung; ego death, Timothy Leary, Ralph Metzner and Richard Alpert, <i>The Psychedelic Experience</i> (1964); brainwashing, the journalist Edward Hunter (1950).</p>
<p style="margin:0 0 12px">{S.LICENSE_LINE}</p>
<p class="related" style="margin:0">Two other books of mine go with this one: <a href="https://noblefathercreations.com/fractal" style="color:#C9A35B">The Fractal</a>, for the same pattern of control in every kind of institution, and <a href="https://noblefathercreations.com/scale" style="color:#C9A35B">The Weighing</a>, for checking a single relationship against the same standard.</p>
</section>"""
PAGE_FOOT = (f'<aside data-seo-block style="max-width:44rem;margin:48px auto 120px;padding:24px 16px 0;border-top:1px solid #2E2624;'
             f'color:#BCB1A0;font:400 .9375rem/1.6 \'Newsreader\',Georgia,serif"><p style="margin:0 0 8px">By Shae Stovell · Updated '
             f'<time datetime="{S.TODAY}">{S.TODAY_HUMAN}</time> · Free to read</p><p style="margin:0 0 8px">{BOOK["notice_short"]} '
             f'<a href="/faith#notice" style="color:#C9A35B">Full notice</a>.</p><p style="margin:0 0 8px">Found an error? Write to '
             f'<a href="mailto:{CONTACT}" style="color:#C9A35B">{CONTACT}</a>. No ads, no cookies, no accounts; only an anonymous '
             f'page visit is counted.</p><p style="margin:0">{S.LICENSE_LINE}</p></aside>')
# Where each technique's name comes from (one short line under the name, on every tradition page). From the Pattern
# Decoder's credit register (content/decoder-v20/attributions.tsv); techniques with no known originator get no line.
NAMED_BY = {
    1: "Term traced to 1970s Unification Church recruiting; described by Margaret Singer, <i>Cults in Our Midst</i> (1995).",
    2: "Name used in this record. Related research: reciprocity, Robert Cialdini, <i>Influence</i> (1984).",
    3: "A popular term from writing on narcissistic abuse; no single documented originator.",
    4: "A popular term from abuse-recovery writing, after the Hoover vacuum; no single documented originator.",
    5: "Idealization and devaluation: Otto Kernberg (1975).",
    6: "Named after Patrick Hamilton's play <i>Gas Light</i> (1938).",
    7: "Gregory Bateson, Don Jackson, Jay Haley and John Weakland (1956).",
    8: "Charles Ferster and B. F. Skinner, <i>Schedules of Reinforcement</i> (1957).",
    11: "From Sigmund Freud's psychoanalytic theory.",
    12: "Term coined by Jennifer J. Freyd (1997).",
    14: "Albert Biderman's Chart of Coercion (1957); the Duluth Power and Control Wheel (1984).",
    15: "Murray Bowen, family systems theory (1966).",
    16: "A popular term from abuse-recovery writing, after the winged monkeys in L. Frank Baum's <i>The Wonderful Wizard of Oz</i> (1900).",
    17: "Name used in this record. Related research: attacks on reputation in Heinz Leymann's mobbing research (1990).",
    18: "Stonewalling is one of John Gottman's \"Four Horsemen\" (<i>Why Marriages Succeed or Fail</i>, 1994).",
    19: "Edward Herman and Noam Chomsky, <i>Manufacturing Consent</i> (1988), after Walter Lippmann, <i>Public Opinion</i> (1922).",
    20: "Traumatic bonding: Donald Dutton and Susan Painter (1981).",
    21: "Martin Seligman and Steven Maier (1967).",
    24: "Name used in this record. Related research: perspecticide, Evan Stark (2007) and Lisa A. Fontes, <i>Invisible Chains</i> (2015).",
    25: "Term coined by the psychologist John Welwood (1984).",
    26: "Economic abuse: the Duluth Power and Control Wheel (1984); Adrienne Adams and colleagues, Scale of Economic Abuse (2008).",
    30: "US covert-action doctrine, National Security Council directive NSC 10/2 (1948).",
}
NB_STYLE = 'margin:0 0 12px;font-size:.875rem;line-height:1.5;color:#BCB1A0'
DASH_KEY = ('<p data-seo-block style="margin:-8px 0 24px;font-size:.875rem;line-height:1.5;color:#BCB1A0">'
            'A dash (—) in a table means there is nothing to record in that column.</p>')
STARK = ('<p data-seo-block style="' + NB_STYLE + '">"Coercive control" is Evan Stark\'s term '
         '(<i>Coercive Control</i>, 2007).</p>')
# Owner, round 2 (13 Dec): say plainly that the grades are the author's judgment, dated; sourcing each grade comes later.
GRADES = ('<p data-seo-block style="' + NB_STYLE + '">Every grade on these pages is my own judgment as of December 2026, '
          'made from the sources listed on the page. A grade is not a court finding or a researcher\'s verdict, and a source '
          'for each grade is still being added. These grades haven\'t been reviewed yet, and the institutions haven\'t been '
          'asked to reply.</p>')   # owner, round 4 (13 Dec 2026)
# Audit 13 Dec: h4 straight under an h2 (no h3 between) is promoted to h3 and keeps its h4 look through these rules.
AS_H4_CSS = ('<style id="as-h4-css">h3.as-h4,.box.card h3.as-h4,.box.case h3.as-h4{font:600 14px/1.4 var(--serif);'
             'letter-spacing:.14em;text-transform:uppercase;color:var(--acc);margin:32px 0 8px;text-wrap:wrap}'
             '.box.hardq h3.as-h4{margin:24px 0 8px}.box.hardq h3.as-h4.ex{color:var(--ink2)}'
             '.contacts .contact h3.as-h4{font:400 24px/1.2 var(--display);text-transform:none;letter-spacing:0;color:#F6EFE4;margin:0}</style>')


def rail_label(h):
    """Pass B, 13 Dec: the side rail's "On this page" label came before the page's h1 as an h2, so the outline started
    at h2. It becomes a plain label inside the rail's own landmark (aria-label "Sections on this page"), same look. Idempotent."""
    h = re.sub(r'<h2(?: id="on-this-page")?>On this page</h2>', '<p class="rail-h">On this page</p>', h)
    return h.replace(".rail h2{font:600 12px/1 var(--serif)", ".rail h2,.rail .rail-h{font:600 12px/1 var(--serif)", 1)


def promote_h4(h):
    """Promote every h4 whose section has no h3 above it (h2 -> h4 jump) to h3 class="as-h4". Idempotent."""
    h = re.sub(r'<style id="as-h4-css">.*?</style>\n?', "", h, flags=re.S)
    b = h.find("<body")
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", h[b:], flags=re.S)
    state = {"last": 0}
    def walk(x):
        def rep(m):
            close, lvl, attrs = m.group(1), int(m.group(2)), m.group(3) or ""
            if close:
                return m.group(0)
            if lvl == 4 and state["last"] == 2:
                state["pending"] = state.get("pending", 0) + 1
                if 'class="' in attrs:
                    attrs = attrs.replace('class="', 'class="as-h4 ', 1)
                else:
                    attrs = ' class="as-h4"' + attrs
                return f"<h3 data-p4{attrs}>"
            if lvl in (1, 2, 3):
                state["last"] = lvl
            return m.group(0)
        x = re.sub(r"<(/?)h([1-6])\b([^>]*)>", rep, x)
        return x
    out = []
    for x in parts:
        if x.startswith(("<script", "<style")):
            out.append(x); continue
        # close tags of promoted headings: an opening <h3 class="as-h4"...> is always followed by its own </h4>
        x = walk(x)
        x = re.sub(r'<h3 data-p4([^>]*)>((?:(?!</?h[1-6]\b).)*)</h4>', r"<h3\1>\2</h3>", x, flags=re.S)
        assert "data-p4" not in x, "a promoted heading was not closed"

        out.append(x)
    h = h[:b] + "".join(out)
    if 'class="as-h4' in h:
        h = h.replace("</head>", AS_H4_CSS + "\n</head>", 1)
    return h


TAG = re.compile(r'[ \t]*<(?:meta|link)\b[^>]*\bdata-seo\b[^>]*>\n?|[ \t]*<script type="application/ld\+json" data-seo>.*?</script>\n?|'
                 r'\n?<(section|aside)\b[^>]*\bdata-seo-block\b[^>]*>.*?</\1>|<p\b[^>]*\bdata-seo-block\b[^>]*>.*?</p>', re.S)
# (14 Dec) matches the marker in any attribute order and as data-seo-block="" too: decoder_links re-serializes <main>
# with BeautifulSoup, which rewrote the bare marker, so a second run stacked a second copy of every credit line.


def head_block(title, desc, url, ld, og_type):
    tags = S.head_tags(BOOK, title, desc, url, f"{S.DOMAIN}/faith/og.png", "The Sacred Divide by Shae Stovell, free to read", og_type)
    tags = "\n".join(t for t in tags.split("\n") if t and not t.startswith(("<title>", '<meta name="description"')))
    return re.sub(r"<(meta|link)\b", r"<\1 data-seo", tags) + f'\n<script type="application/ld+json" data-seo>{S.ld_json(ld)}</script>\n'


def set_title_desc(h, title, desc):
    h = re.sub(r"<title>.*?</title>", f"<title>{S.esc(title)}</title>", h, count=1, flags=re.S)
    return re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{S.esc(desc)}">', h, count=1)


def heading_ids(h):
    """Give the few h2/h3 without an id a readable one (no other change to the markup)."""
    def fix(m):
        tag, attrs, inner = m.group(1), m.group(2) or "", m.group(3)
        if "id=" in attrs:
            return m.group(0)
        return f'<{tag}{attrs} id="{S.slugify(re.sub("<[^>]+>", "", inner), 50)}">{inner}</{tag}>'
    return re.sub(r"<(h[23])(\s[^>]*)?>(.*?)</\1>", fix, h, flags=re.S)


def credits(h):
    """Name origins under each technique, the coercive-control credit in the techniques intro, and a key under
    every table that uses a dash. Idempotent: every inserted paragraph carries data-seo-block (TAG strips them)."""
    h = re.sub(r'(<h4 id="t-(\d+)">[^<]*</h4>)', lambda m: m.group(1) + (
        f'<p data-seo-block class="named-by" style="{NB_STYLE}">Where the name comes from: {NAMED_BY[int(m.group(2))]}</p>'
        if int(m.group(2)) in NAMED_BY else ""), h)
    h = re.sub(r'(<p>A fixed checklist of thirty influence and control patterns from research on coercive control.*?</p>)',
               lambda m: m.group(1) + STARK + GRADES, h, count=1, flags=re.S)
    return re.sub(r'(<table>(?:(?!</table>).)*<td>—</td>(?:(?!</table>).)*</table></div>)', lambda m: m.group(1) + DASH_KEY,
                  h, flags=re.S)


# Readability (Book Flow V4: no paragraph over 90 words). The generator's text is split at the sentence boundary
# nearest the middle. Idempotent: a split paragraph is already under the limit.
ABBR = re.compile(r"(?:\b(?:Mr|Mrs|Ms|Dr|St|Jr|Sr|vs|Inc|Co|Corp|Ltd|No|U\.S|U\.K|e\.g|i\.e|etc|al|approx|Gen|Sen|Rep|Gov|Prof)|\b[A-Z])\.$")


def _wc(s):
    return len(html.unescape(re.sub(r"<[^>]+>", "", s)).split())


def _split(inner):
    total = _wc(inner)
    if total <= 90:
        return [inner]
    best = None
    for m in re.finditer(r'[.?!][”’"]?(?= [“"A-Z0-9$])', inner):
        end, before = m.end(), inner[:m.end()]
        if ABBR.search(before[:m.start() + 1]) or before.count("<") != before.count(">"):
            continue
        if len(re.findall(r"<(?!/)(?!br)[a-z]", before)) != len(re.findall(r"</[a-z]", before)):
            continue
        a = _wc(before)
        if a >= 20 and total - a >= 20 and (best is None or abs(2 * a - total) < best[0]):
            best = (abs(2 * a - total), end)
    if not best:
        return [inner]
    return _split(inner[:best[1]].strip()) + _split(inner[best[1]:].strip())


def split_long(h):
    b = h.find("<body")
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", h[b:], flags=re.S)
    def rep(m):
        bits = _split(m.group(2))
        return "".join(f"<p{m.group(1)}>{x}</p>" for x in bits) if len(bits) > 1 else m.group(0)
    return h[:b] + "".join(x if x.startswith(("<script", "<style")) else
                           re.sub(r"<p((?:\s+class=\"[^\"]*\")?)>(.*?)</p>", rep, x, flags=re.S) for x in parts)


def decoder_links(h, terms):
    """Link the first mention of up to four Decoder tactic names in the page's main text (14 Dec 2026; every other
    book except the children's already did). Idempotent: runs only on a page that has none yet (data-seo-term)."""
    if "data-seo-term" in h or "<main" not in h:
        return h
    a, b = h.index(">", h.index("<main")) + 1, h.index("</main>")
    inner = S.link_terms(h[a:b], terms, limit=4)
    inner = re.sub(r'<a href="(/playbook/[^"]+)">', r'<a data-seo-term href="\1">', inner)
    return h[:a] + inner + h[b:]


def main():
    pages = sorted(p for p in OUT.glob("*.html") if p.name not in ("index.html", "codex.html"))   # codex: scripts/faith-codex.py
    chs = []
    for p in pages:
        h = S.read(p)
        name = BeautifulSoup(h[:h.find("</h1>") + 5], "html.parser").find("h1").get_text(" ", strip=True)
        chs.append({"slug": p.stem, "title": name, "file": p})
    burl = f"{S.DOMAIN}/faith"
    extra = S.load_extra("faith")
    terms = S.decoder_terms()
    for i, c in enumerate(chs):
        aka = extra.get(c["slug"], {}).get("aka") or []
        h = TAG.sub("", S.read(c["file"]))
        url = f"{burl}/{c['slug']}"
        title = S.fit_title(f"{c['title']}: How Institutional Power Works", BOOK["title"])
        desc = S.describe([f"How institutional power works in {c['title']}: size, leadership, money, disclosure and what "
                           "leaving costs."],     # whole sentences only (pass B, 13 Dec)
                          tail=["The same standard for every tradition, with sources named.", "Free to read online."])
        crumbs = [("Noble Father Creations", S.DOMAIN + "/"), (BOOK["title"], burl), (c["title"], url)]
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "en",
             "isPartOf": {"@id": burl + "#book"}, "breadcrumb": {"@id": url + "#crumbs"}, "dateModified": S.TODAY,
             "author": {"@id": S.PERSON["@id"]}, "isAccessibleForFree": True, "license": S.LICENSE_URL,
             "about": {"@type": "Thing", "name": c["title"]}, "mainEntity": {"@id": url + "#chapter"}},
            {"@type": "Chapter", "@id": url + "#chapter", "name": c["title"], "position": i + 1, "url": url,
             "isPartOf": {"@id": burl + "#book"}, "author": {"@id": S.PERSON["@id"]}, "license": S.LICENSE_URL,
             "isAccessibleForFree": True, "inLanguage": "en", "about": {"@type": "Thing", "name": c["title"]},
             **({"alternateName": aka, "keywords": ", ".join(aka)} if aka else {})},
            dict(S.crumbs_ld(crumbs), **{"@id": url + "#crumbs"}), S.book_node(BOOK), S.PERSON, S.ORG]}
        h = set_title_desc(h, title, desc)
        h = h.replace("</head>", head_block(title, desc, url, ld, "article") + "</head>", 1)
        h = heading_ids(promote_h4(rail_label(h)))
        h = split_long(credits(h))
        if aka:
            h = re.sub(r"(<h1[^>]*>.*?</h1>)", lambda m: m.group(1) + '<p data-seo-block style="margin:8px 0 16px;font-size:.875rem;'
                       'line-height:1.5;color:#BCB1A0">Also known as: ' + S.esc(", ".join(aka)) + "</p>", h, count=1, flags=re.S)
        h = decoder_links(h, terms)
        i_nf = h.find('<div id="nf-chrome"')
        h = h[:i_nf] + PAGE_FOOT + "\n" + h[i_nf:]
        S.write(c["file"], h)
    # front page
    idx = OUT / "index.html"
    h = TAG.sub("", S.read(idx))
    h = set_title_desc(h, BOOK["index_title"], BOOK["index_desc"])
    ld = {"@context": "https://schema.org", "@graph": [
        dict(S.book_node(BOOK, chs), **{"mainEntityOfPage": burl}),
        {"@type": "WebPage", "@id": burl, "url": burl, "name": BOOK["index_title"], "description": BOOK["index_desc"],
         "inLanguage": "en", "about": {"@id": burl + "#book"}, "dateModified": S.TODAY, "isAccessibleForFree": True,
         "license": S.LICENSE_URL}, S.PERSON, S.ORG]}
    h = h.replace("</head>", head_block(BOOK["index_title"], BOOK["index_desc"], burl, ld, "book") + "</head>", 1)
    h = h.replace('<footer class="updates" id="updates"', NOTICE_INDEX + '\n<footer class="updates" id="updates"', 1)
    v6 = ('<span class="ver">v6 — 2026-11-08</span><ul><li>Each tradition page now tells search engines and AI assistants '
          'exactly what it is, with a share card, so people looking for this can find it.</li><li>Added a notice on what this '
          'record is and is not, a corrections address, and the free licence (credit required, no selling).</li></ul>\n')
    v61 = ('<span class="ver">v6.1 — 2026-12-08</span><ul><li>Each technique now says where its name comes from, with the '
           'researchers who named it, and the notice on the front page names who coined the other ideas these pages use.</li><li>Tables explain what a dash means, long paragraphs are split for easier reading, '
           'and every page carries the corrections address and the privacy facts.</li></ul>\n')
    v62 = ('<span class="ver">v6.2 — 2026-12-14</span><ul><li>Where a page names a known control tactic, the first mention links '
           'to its entry in the Pattern Decoder.</li><li>The earlier single-page reference edition is back at its address, with one '
           'correction carried over, and a new share picture for links.</li></ul>\n')
    if "v6.2 — 2026-12-14" not in h:
        h = h.replace('<span class="ver">v6.1 — 2026-12-08</span>', v62 + '<span class="ver">v6.1 — 2026-12-08</span>', 1)
    if "v6.1 — 2026-12-08" not in h:
        h = h.replace('<span class="ver">v6 — 2026-11-08</span>', v61 + '<span class="ver">v6 — 2026-11-08</span>', 1)
    if "v6 — 2026-11-08" not in h:
        h = h.replace('<span class="ver">v5 — 2026-10-27</span>', v6 + '<span class="ver">v5 — 2026-10-27</span>', 1)
    S.write(idx, h)
    S.write(OUT / "sitemap.xml", S.sitemap(BOOK, chs).replace(f"  <url><loc>{burl}/contents</loc><lastmod>{S.TODAY}</lastmod></url>\n", ""))
    tmp = S.ROOT / "library" / "_seo_tmp_faith"          # fonts are only needed to draw the share card
    (tmp / "f").mkdir(parents=True, exist_ok=True)
    try:
        S.export_fonts(S.read(idx), tmp / "f", BOOK["fonts"])
        if (OUT / "og.png").exists():          # kept as is when no browser can draw a new one (make_og)
            shutil.copy(OUT / "og.png", tmp / "og.png")
        S.make_og(BOOK, tmp, "Free · 34 traditions · every claim sourced", "How institutional power works inside the world's faiths.")
        shutil.copy(tmp / "og.png", OUT / "og.png")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"faith: {len(chs)} tradition pages + front page tagged; sitemap + og.png written")


if __name__ == "__main__":
    main()
