#!/usr/bin/env python3
"""The Fractal: one plain page per chapter, rendered from the book's own DATA object exactly the way
the book's own renderer lays it out (essays: h/stage/tech/table/p blocks; sectors: narrative, then the
thirty techniques grouped by stage, each at individual / institutional / civilizational scale).

Sectors the book itself marks "in production" (no techniques yet) get no page.
Also adds the book's first Editorial & Legal Notice (it had none; see docs/LEGAL-AUDIT-2026-11-08.md).

Run: python3 scripts/seo/build_fractal.py   (reads/writes library/fractal/)
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo_common as S

OUT = S.ROOT / "library/fractal"
CONTACT = "dapperdadnfc@gmail.com"
BOOK = {
    "slug": "fractal", "contents_eyebrow": "Free to read · 7 essays and 30 sectors", "title": "The Fractal", "version": "v4.1",
    "fonts": ["Fraunces", "Spectral"],
    "theme": {"scheme": "dark", "bg": "#0A0B11", "fg": "#E7E5EE", "fg2": "#A9AAC0", "panel": "#141625",
              "line": "#1F2236", "glow": "#2a1d3d", "acc": "#E5A93C", "accink": "#0A0B11",
              "disp": "'Fraunces',Georgia,serif", "body": "'Spectral',Georgia,serif"},
    "description": ("A free book on one manipulation cycle that runs at every scale: thirty techniques, from love "
                    "bombing to learned helplessness, traced through religion, politics, healthcare, housing and 25 more "
                    "parts of life, in a person, an institution and a civilization."),
    "index_title": "The Fractal: How One Manipulation Pattern Runs the World (Free)",
    "index_desc": ("A free book tracing one manipulation cycle and its thirty techniques through religion, politics, "
                   "healthcare, housing and more, at every scale."),
    "genre": ["Psychology", "Sociology", "Social criticism"],
    "about": ["Psychological manipulation", "Coercive control", "Institutional abuse", "Love bombing",
              "Trauma bonding", "Learned helplessness", "Propaganda", "Systems thinking"],
    "keywords": ["manipulation tactics in institutions", "love bombing in religion", "narcissistic abuse cycle society",
                 "institutional gaslighting", "learned helplessness", "free book"],
    "notice_short": ("Educational commentary on patterns, not accusations against any person or organization; the "
                     "author's interpretation, not legal, medical, psychological or financial advice."),
    "notice_href": "/fractal#notice",
    "unit": "chapters",
}
RELATED = [("fracture", "The Fracture", "The who: where roughly $50 trillion went, with 195 public-record sources"),
           ("playbook", "The Pattern Decoder", "335 manipulation and control tactics, each with signs and what to do"),
           ("feminine", "The Sovereign Divine Feminine", "A field guide to manipulation tactics and counter-moves")]

NOTICE_HTML = f"""<section class="fx-notice" id="notice" style="max-width:40rem;margin:64px auto;padding:24px;border:1px solid rgba(150,160,200,.16);border-radius:12px;font-size:.9375rem;line-height:1.6;color:#A9AAC0">
<h2 style="font:600 1.25rem/1.3 'Fraunces',Georgia,serif;color:#E7E5EE;margin:0 0 12px">Editorial &amp; Legal Notice</h2>
<p style="margin:0 0 12px"><b>What this is.</b> The Fractal is educational commentary and analysis. It describes how one pattern of manipulation can show up in a person, an institution and a society. Its examples illustrate patterns; they are not accusations that any particular person, organization or institution has done any particular thing.</p>
<p style="margin:0 0 12px"><b>Opinion and interpretation.</b> The framings, comparisons and conclusions are the author&rsquo;s perspective. Where the book refers to real events, it draws on what has been publicly reported.</p>
<p style="margin:0 0 12px"><b>How it was written.</b> These books were written by me with help from AI. How that worked, and what I checked: <a href="/about" style="color:#E5A93C">noblefathercreations.com/about</a>. Formal reviews have been submitted and are pending.</p>
<p style="margin:0 0 12px"><b>Not advice.</b> Nothing here is legal, medical, psychological, financial or religious advice, or a diagnosis of anyone. If you are in danger, contact emergency services.</p>
<p style="margin:0 0 12px"><b>Privacy facts.</b> No ads, no cookies, no accounts. Your place, text size and progress are kept only in this browser on your device. Only an anonymous page visit is counted, through Cloudflare Web Analytics.</p>
<p style="margin:0 0 6px"><b>Terms and who coined them.</b> Each of the thirty techniques carries its own line saying where the name comes from. Other named ideas in the book:</p>
<ul style="margin:0 0 12px;padding-left:1.2em">
<li>Coercive control: the sociologist Evan Stark, <i>Coercive Control</i> (2007).</li>
<li>Stockholm syndrome: named after a 1973 bank siege in Stockholm; the name is credited to the psychiatrist Nils Bejerot.</li>
<li>Moral injury: the psychiatrist Jonathan Shay, <i>Achilles in Vietnam</i> (1994).</li>
<li>Dorsal vagal shutdown: from Stephen Porges&rsquo;s polyvagal theory (1990s), which other researchers dispute.</li>
<li>Fawn response: a term popularised by the therapist Pete Walker.</li>
<li>Cognitive dissonance: the psychologist Leon Festinger (1957).</li>
<li>Broken windows policing: after James Q. Wilson and George Kelling, &ldquo;Broken Windows&rdquo;, <i>The Atlantic</i> (1982).</li>
<li>Regulatory capture: the economist George Stigler (1971).</li>
<li>Planned obsolescence: popularised by Bernard London&rsquo;s 1932 pamphlet.</li>
<li>Fight-or-flight: the physiologist Walter Cannon (1915).</li>
<li><i>The Body Keeps the Score</i>: the psychiatrist Bessel van der Kolk&rsquo;s book (2014).</li>
<li>Attention economy: Michael Goldhaber (1997), building on Herbert Simon&rsquo;s point (1971) that information consumes attention.</li>
<li>Parasocial relationships: Donald Horton and Richard Wohl (1956).</li>
<li>Loss aversion: Daniel Kahneman and Amos Tversky, prospect theory (1979).</li>
<li>Peak experience: the psychologist Abraham Maslow (1964).</li>
<li>Growth mindset: the psychologist Carol Dweck (2006).</li>
<li>Emotional intelligence: Peter Salovey and John Mayer (1990); made popular by Daniel Goleman (1995).</li>
<li>Burnout: the psychologist Herbert Freudenberger (1974); later measured by Christina Maslach.</li>
<li>Emotional labor: the sociologist Arlie Hochschild, <i>The Managed Heart</i> (1983).</li>
<li>Enmeshment: the family therapist Salvador Minuchin (1974).</li>
<li>The shadow, as in shadow work: the psychiatrist Carl Jung.</li>
<li>Restorative justice: the psychologist Albert Eglash (1958); developed by Howard Zehr, <i>Changing Lenses</i> (1990).</li>
<li>Psychological safety: as used here, after Amy Edmondson&rsquo;s research on teams (1999).</li>
<li>Cultural capital: the sociologist Pierre Bourdieu (1970s).</li>
<li>Theory of mind: David Premack and Guy Woodruff (1978).</li>
<li>Spiritual abuse: David Johnson and Jeff VanVonderen, <i>The Subtle Power of Spiritual Abuse</i> (1991).</li>
<li>Astroturfing: coined by US Senator Lloyd Bentsen (1985).</li>
<li>Computational propaganda: Samuel Woolley and Philip Howard (2010s).</li>
<li>Post-truth: the playwright Steve Tesich (1992).</li>
<li>Blaming the victim: the psychologist William Ryan, <i>Blaming the Victim</i> (1971).</li>
<li>Pig butchering: a translation of <i>sha zhu pan</i>, the scammers&rsquo; own slang.</li>
<li>Fractal: the mathematician Beno&icirc;t Mandelbrot (1975).</li>
</ul>
<p style="margin:0 0 6px"><b>Earlier work on the same ground.</b> Others mapped parts of this pattern before. These are good places to check the book&rsquo;s claims against:</p>
<ul style="margin:0 0 12px;padding-left:1.2em">
<li>Albert Biderman, Chart of Coercion (1957).</li>
<li>Paulo Freire, <i>Pedagogy of the Oppressed</i> (1968).</li>
<li>Ivan Illich, <i>Deschooling Society</i> (1971) and <i>Medical Nemesis</i> (1975).</li>
<li>Jack D. Forbes, <i>Columbus and Other Cannibals</i> (1979).</li>
<li>Donald Dutton and Susan Painter on traumatic bonding (1981).</li>
<li>Judith Herman, <i>Trauma and Recovery</i> (1992).</li>
<li>Walter Wink, <i>Engaging the Powers</i> (1992).</li>
<li>Evan Stark, <i>Coercive Control</i> (2007).</li>
<li>Miranda Fricker, <i>Epistemic Injustice</i> (2007).</li>
</ul>
<p style="margin:0 0 12px"><b>Corrections.</b> If you find a factual error, write to <a href="mailto:{CONTACT}" style="color:#E5A93C">{CONTACT}</a> and it will be reviewed and corrected.</p>
<p style="margin:0">{S.LICENSE_LINE} <a href="/fractal/contents" style="color:#E5A93C">Read it chapter by chapter</a>.</p>
{{CHAPTER_LINKS}}
</section>"""


def load_data(h):
    m = re.search(r"const DATA\s*=\s*", h)
    data, _ = json.JSONDecoder().raw_decode(h, m.end())
    return data


def render_closing(ch, stages, terms):
    out = []
    for b in ch["blocks"]:
        t = b["t"]
        if t == "h":
            out.append(f"<h2>{S.esc(b['x'])}</h2>")
        elif t == "stage":
            gl = f" — {S.esc(b['gloss'])}" if b.get("gloss") else ""
            out.append(f"<h2>Stage: {S.esc(b['name'])}{gl}</h2>")
        elif t == "tech":
            out.append(f"<h3>{int(b['n']):02d} · {S.esc(b['name'])}</h3>")
        elif t == "table":
            th = "".join(f"<th>{S.esc(x)}</th>" for x in b["head"])
            rows = "".join("<tr>" + "".join(f"<td>{S.esc(c)}</td>" for c in r) + "</tr>" for r in b["rows"])
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>")
        else:
            out.append(f"<p>{b['x']}</p>")       # the book renders paragraph blocks as HTML; same here
    return "\n".join(out)


def render_sector(sec, data):
    stages = {s["key"]: s for s in data["stages"]}
    out = [f"<p><strong>Controls</strong> {S.esc(sec['controls'])}</p>",
           f"<p><strong>Captured</strong> <em>{S.esc(sec['impulse'])}</em></p>",
           ]
    if sec.get("note"):
        out.append(f"<p role=\"note\"><em>{S.esc(sec['note'])}</em></p>")
    out.append("<h2>The Narrative — from the inside</h2>")
    out += [f"<p>{S.esc(p.strip())}</p>" for p in re.split(r"\n\s*\n", sec["narrative"]) if p.strip()]
    by_stage = {}
    for t in sec["techs"]:
        by_stage.setdefault(data["techStage"][str(t["num"])], []).append(t)
    seen = set()
    for s in data["stages"]:
        sk = s["key"]
        if sk in seen or sk not in by_stage:
            continue
        seen.add(sk)
        out.append(f"<h2>Stage {s['n']}: {S.esc(s['name'])}</h2><p><em>{S.esc(s['fn'])}</em></p>")
        for t in by_stage[sk]:
            ess = data["essence"].get(str(t["num"]), "")
            nb = data.get("namedBy", {}).get(str(t["num"]), "")
            out.append(f"<h3>{int(t['num']):02d} · {S.esc(t['name'])}</h3>")
            if ess:
                out.append(f"<p><em>{S.esc(ess)}</em></p>")
            if nb:
                out.append(f'<p class="named-by"><small>Where the name comes from: {S.esc(nb)}</small></p>')
            for key, lab in (("ind", "Individual"), ("inst", "Institutional"), ("civ", "Civilizational")):
                ps = [p.strip() for p in re.split(r"\n\s*\n", t[key]) if p.strip()]
                out.append(f"<p><strong>{lab}.</strong> {S.esc(ps[0])}</p>" + "".join(f"<p>{S.esc(p)}</p>" for p in ps[1:]))
    return "\n".join(out)


def build(h):
    data = load_data(h)
    closings = {c["slug"]: c for c in data["closings"]}
    terms = S.decoder_terms()
    order = []
    for slug in ("intro", "origin", "spiritual"):
        c = closings[slug]
        order.append(dict(kind="closing", src=c, title=c["title"], eyebrow=c.get("kicker", ""), lede=c.get("sub"),
                          movement="Before the thirty", slug=S.slugify(c["title"], 48)))
    n = 0
    for sec in data["sectors"]:   # 29 sectors; The Mirror (below) is the thirtieth (13 Dec)
        n += 1
        if not sec.get("techs"):
            continue          # the book marks it "in production"
        name = S.title_case(sec["full"])
        order.append(dict(kind="sector", src=sec, title=name, eyebrow=f"Sector {n} of 30",
                          lede=f"How the pattern captures {sec['impulse'][0].lower() + sec['impulse'][1:]}.",
                          movement="The thirty sectors", slug=S.slugify(sec["short"], 48)))
    m = closings["mirror"]
    order.append(dict(kind="closing", src=m, title=m["title"], eyebrow=m.get("kicker", ""), lede=m.get("sub"),
                      movement="The thirty sectors", slug="the-mirror"))
    for slug in ("body", "chain", "frequency", "epilogue"):
        c = closings[slug]
        order.append(dict(kind="closing", src=c, title=c["title"], eyebrow=c.get("kicker", ""), lede=c.get("sub"),
                          movement="After the thirty", slug=S.slugify(c["title"], 48)))
    for c in order:
        body = render_closing(c["src"], data["stages"], terms) if c["kind"] == "closing" else render_sector(c["src"], data)
        body, heads = S.give_heading_ids(body)
        body = S.link_terms(body, terms, limit=6)
        c["html"], c["heads"] = body, heads
        if c["kind"] == "sector":
            sec = c["src"]
            imp = sec["impulse"][0].lower() + sec["impulse"][1:]
            c["plain"] = (f"The Fractal's chapter on {sec['short'].lower()}: how one manipulation cycle captures {imp.rstrip('.')}, "
                          "traced through 30 techniques, from love bombing to learned helplessness, at the personal, "
                          "institutional and societal scale.")
            cand = f"Manipulation in {c['src']['short']}: 30 Techniques"
            c["seo_title"] = S.fit_title(cand if len(cand) <= 65 else f"Manipulation in {c['src']['short']}", "The Fractal")
            sl = c["src"]["short"].lower()       # whole sentences only (pass B, 13 Dec)
            lead = (S.describe([f"How love bombing, gaslighting and 28 more manipulation techniques run through {sl}, "
                                "in a person, an institution and a society."])
                    or f"How 30 manipulation techniques run through {sl}, in a person, an institution and a society.")
            c["desc"] = S.describe([lead], tail=["Free, from The Fractal."])
        else:
            c["seo_title"] = c["title"]
            c["desc"] = S.describe([c["lede"]], body, tail=[f"{S.plain(c['title'])}, from The Fractal, free to read online.",
                                                            "From The Fractal, free to read online."])
        del c["src"]
    return order


def patch_index(h, chs):
    h = S.inject_index(BOOK, h, chs)
    h = h.replace("no cookies, no personal data, nothing that leaves this domain",
                  "anonymous visit counts through Cloudflare: no cookies, no personal data")
    h = re.sub(r'\n?<section class="fx-notice" id="notice".*?</section>', "", h, flags=re.S)
    entry = ('<p class="ch-p"><b>v4 &middot; November 8, 2026.</b> Every essay and every finished sector now also has its own '
             'page, so a search or an AI assistant can send someone straight to it (<a href="/fractal/contents">see them all</a>). '
             'Added an editorial and legal notice with a corrections address, and the free licence (credit required, no selling).</p>')
    anchor = '<h3 class="ch-h">Updates</h3>\n'
    assert anchor in h, "fractal: updates heading not found"
    if "v4 &middot; November 8, 2026" not in h:
        h = h.replace(anchor, anchor + "          " + entry + "\n", 1)
    entry41 = ('<p class="ch-p"><b>v4.1 &middot; December 8, 2026.</b> Each of the thirty techniques now says where its '
               'name comes from, and the notice lists who coined the other named ideas and earlier work on the same ground. '
               'Fixed two techniques whose one-line summaries were swapped (Spiritual Bypassing and Financial Control). '
               'Long paragraphs are broken up for easier reading, the notice now states the privacy facts, and the links to the other books '
               'go to their main addresses and use The Festie Codex&rsquo;s current name.</p>')
    h = re.sub(r' *<p class="ch-p"><b>v4\.1 &middot; December 8, 2026\.</b>.*?</p>\n', "", h, flags=re.S)  # rewrite, not stack
    h = h.replace(anchor, anchor + "          " + entry41 + "\n", 1)
    i = h.find('<div id="nf-chrome"')
    links = "".join(f'<li><a href="/{BOOK["slug"]}/{c["slug"]}" style="color:inherit">{S.esc(c["title"])}</a></li>'
                    for c in chs if (BOOK["slug"] != "festival" or c["eyebrow"].startswith("Guide for")))
    block = (f'<h3 style="font-size:1rem;margin:16px 0 8px;color:inherit">Every {"guide" if BOOK["slug"] == "festival" else "chapter"}</h3>'
             f'<ul style="margin:0;padding-left:1.2em;columns:16rem;column-gap:24px">{links}</ul>')
    h = h[:i] + NOTICE_HTML.replace("{CHAPTER_LINKS}", block) + "\n" + h[i:]
    return h


def main():
    src = OUT / "index.html"
    h = S.read(src)
    for f in OUT.glob("*.html"):
        if f.name != "index.html":
            f.unlink()
    chs = build(h)
    S.write_book(BOOK, h, chs, OUT, RELATED)
    S.write(src, patch_index(h, chs))
    S.make_og(BOOK, OUT, "Free to read · 30 techniques · 30 sectors", "One pattern. Every scale. Once you see it, you see it everywhere.")
    print(f"fractal: {len(chs)} pages")
    for c in chs:
        print(f"  {c['movement'][:20]:20} /fractal/{c['slug']:34} {len(S.plain(c['html']).split()):>6}w {len(c['heads']):>3}h  {c['seo_title'][:62]}")


if __name__ == "__main__":
    main()
