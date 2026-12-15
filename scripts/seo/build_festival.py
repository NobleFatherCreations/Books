#!/usr/bin/env python3
"""The Festie Bible: one plain page per guide (21) and per scenario (270), rendered from the book's own
FESTIE_DATA with the book's own section labels (same order as its renderScenario()); plus the findability
head, a static notice + licence the app's footer lacked, and the v11 entry in the book's own changelog.

Run: python3 scripts/seo/build_festival.py   (reads/writes library/festival/)
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo_common as S

OUT = S.ROOT / "library/festival"
CONTACT = "dapperdadnfc@gmail.com"
BOOK = {
    "slug": "festival", "contents_eyebrow": "Free to read · 21 guides and 270 scenarios", "title": "The Festie Bible", "version": "v11.1",
    "fonts": ["Fraunces", "Hanken Grotesk"],
    "theme": {"scheme": "dark", "bg": "#141019", "fg": "#ECE4D6", "fg2": "#BCB1A0", "panel": "#1B1522",
              "line": "#2C2236", "glow": "#3a2028", "acc": "#E8C879", "accink": "#141019",
              "disp": "'Fraunces',Georgia,serif", "body": "'Hanken Grotesk',system-ui,sans-serif"},
    "description": ("Twenty-one free field guides to psychological safety at festivals, one for each corner of the scene: "
                    "women, men, first-timers, sober, LGBTQ+, BIPOC, disabled, artists, vendors, crew, harm reduction and "
                    "more. 270 scenarios with the tells, what is happening, and what to say."),
    "index_title": "The Festie Bible: 21 Free Festival Safety Guides",
    "index_desc": ("Twenty-one free festival safety guides: women, first-timers, sober, LGBTQ+, artists, vendors, crew and "
                   "more. 270 scenarios, the tells, and what to say."),
    "genre": ["Harm reduction", "Self-help", "Psychology"],
    "about": ["Festival safety", "Love bombing", "Coercive control", "Consent", "Harm reduction",
              "Sober festival", "Workplace exploitation in events", "Predatory behavior"],
    "keywords": ["festival safety tips", "festival love bombing", "first festival guide", "sober at a festival",
                 "festival vendor exploitation", "free festival guide"],
    "notice_short": ("Field guides for awareness and harm reduction, not medical, legal or mental-health advice. "
                     "Scenarios are illustrative. In immediate danger, contact emergency services; in crisis, call or text 988."),
    "notice_href": "/festival#notice",
    "unit": "guides and scenarios",
}
RELATED = [("wook", "The Festie Codex", "The full field manual: 33 chapters on spotting Wooks in sheep's clothing"),
           ("playbook", "The Pattern Decoder", "335 manipulation and control tactics, each with signs and what to do"),
           ("feminine", "The Sovereign Divine Feminine", "A field guide to manipulation tactics and counter-moves")]

NOTICE_HTML = f"""<section id="notice" style="max-width:44rem;margin:48px auto 120px;padding:24px;border:1px solid rgba(201,163,91,.16);border-radius:12px;color:#BCB1A0;font:400 15px/1.6 'Hanken Grotesk',system-ui,sans-serif">
<h2 style="font:600 20px/1.3 'Fraunces',Georgia,serif;color:#ECE4D6;margin:0 0 12px">About these guides</h2>
<p style="margin:0 0 12px">Twenty-one field guides for awareness and harm reduction, written by festies, for festies. They are not medical, legal or mental-health advice, and they diagnose no one. Scenarios are illustrative, not accounts of real, identifiable people. In immediate danger, contact emergency services; in crisis, call or text 988.</p>
<p style="margin:0 0 12px">Every guide and scenario also has its own page: <a href="/festival/contents" style="color:#E8C879">read them guide by guide</a>. Corrections and feedback: <a href="mailto:{CONTACT}" style="color:#E8C879">{CONTACT}</a>.</p>
<p style="margin:0 0 12px">{S.AI_LINE.replace("These books were", "These guides were").replace('<a href="/about">', '<a href="/about" style="color:#E8C879">')} {S.REVIEW_LINE}</p>
<p style="margin:0 0 12px">Privacy facts: no ads, no cookies, no accounts, nothing you read is stored. The only thing counted is an anonymous page visit (Cloudflare Web Analytics).</p>
<h3 style="font-size:1rem;margin:16px 0 8px;color:inherit">Terms and who coined them</h3>
<ul style="margin:0 0 12px;padding-left:1.2em">
<li>Love bombing: traced to 1970s cult recruiting; described by Margaret Singer, <i>Cults in Our Midst</i> (1995).</li>
<li>Coercive control: Evan Stark, <i>Coercive Control</i> (2007).</li>
<li>Forced teaming: Gavin de Becker, <i>The Gift of Fear</i> (1997).</li>
<li>BITE model: Steven Hassan.</li>
<li>Gaslighting: after Patrick Hamilton's play <i>Gas Light</i> (1938).</li>
<li>Intermittent reinforcement: Charles Ferster and B. F. Skinner (1957).</li>
<li>Traumatic bonding: Donald Dutton and Susan Painter (1981).</li>
<li>Bystander effect and diffusion of responsibility: John Darley and Bibb Latan&eacute; (late 1960s).</li>
<li>Social proof: Robert Cialdini, <i>Influence</i> (1984).</li>
<li>Parasocial relationships: Donald Horton and Richard Wohl (1956).</li>
<li>Testimonial injustice: Miranda Fricker, <i>Epistemic Injustice</i> (2007).</li>
<li>Emotional labor: Arlie Hochschild, <i>The Managed Heart</i> (1983).</li>
<li>Burnout: Herbert Freudenberger (1974).</li>
<li>Cognitive load: John Sweller (1988).</li>
<li>Psychological safety: as used here, after Amy Edmondson's research on teams (1999).</li>
<li>PLUR (peace, love, unity, respect): usually traced to the early-1990s New York rave scene and DJ Frankie Bones.</li>
<li>Tone policing: spread through online activist writing in the 2010s; no single coiner.</li>
<li>Flow (the flow state): Mihaly Csikszentmihalyi, <i>Flow</i> (1990).</li>
<li>Peak experience: Abraham Maslow (1964).</li>
<li>Ego dissolution (ego death): 1960s psychedelic writing, notably Timothy Leary, Ralph Metzner and Richard Alpert, <i>The Psychedelic Experience</i> (1964).</li>
<li>Radical acceptance: Marsha Linehan's dialectical behaviour therapy (1993); Tara Brach's book <i>Radical Acceptance</i> (2003) carried it further.</li>
<li>Culture of silence: Paulo Freire, <i>Pedagogy of the Oppressed</i> (1968).</li>
<li>Future faking and hoovering: popular terms from abuse-recovery writing, with no single documented originator.</li>
</ul>
<p style="margin:0">{S.LICENSE_LINE}</p>
{{CHAPTER_LINKS}}
<p class="related" style="margin:16px 0 0">Two other books of mine go with these guides: <a href="https://noblefathercreations.com/wook" style="color:#E8C879">The Festie Codex</a>, the full field manual for the festival world, and <a href="https://noblefathercreations.com/scale" style="color:#E8C879">The Weighing</a>, for telling a harmful relationship from a rough one.</p>
</section>"""



def low(role):
    """A guide's role for use inside a sentence: lower case, acronyms kept (BIPOC, LGBTQ+). Pass B, 13 Dec."""
    return " ".join(w if w.rstrip("+") in ("BIPOC", "LGBTQ") else w.lower() for w in role.split())

def data_of(h):
    m = re.search(r"FESTIE_DATA\s*=\s*", h)
    d, _ = json.JSONDecoder().raw_decode(h, m.end())
    return d


def paras(text):
    """A field may hold several paragraphs separated by a blank line (the book's own paras() does the same)."""
    return "".join(f"<p>{S.esc(x)}</p>" for x in text.split("\n\n"))


def hook_title(hk):
    return S.title_case(hk.strip('"'))


def build(h):
    d = data_of(h)
    terms = S.decoder_terms()
    order = []
    for g in d["guides"]:
        gslug = S.slugify(g["role"], 40)
        role_tc = S.title_case(g["role"])
        mv = f"{g['acronym']} · {g['edition']}"
        checks = "".join(f"<li><strong>{S.esc(c['letter'])} — {S.esc(c['name'])}.</strong> {S.esc(c['desc'])}</li>" for c in g["checks"])
        outline = "".join(f"<li><strong>{S.esc(o['key'].title())}.</strong> {S.esc(o['desc'])}</li>" for o in g["outline"])
        sentences = "".join(f"<li>{S.esc(s)}</li>" for s in g.get("sentences", []))
        sc_list = "".join(f'<li class="nav"><a href="/festival/{g["slug"]}-{S.slugify(hook_title(s["hook"]), 44)}">{S.esc(hook_title(s["hook"]))}</a> — '
                          f'{S.esc(s["archetype"])}</li>' for s in g["scenarios"])
        body = (f"<p>{S.esc(g['intro'])}</p>"
                f"<h2>The {S.esc(g['acronym'])} check</h2><ul>{checks}</ul>"
                f"<h2>How the guide is built</h2><ul>{outline}</ul>"
                + (f"<h2>Sentences to carry</h2><ul>{sentences}</ul>" if sentences else "")
                + f"<h2>The {len(g['scenarios'])} scenarios</h2><ol>{sc_list}</ol>")
        order.append(dict(slug=gslug, title=f"{g['acronym']}: {g['edition']}", eyebrow=f"Guide for {role_tc.lower()}",
                          aka=[f"festival safety for {g['role'].lower()}", f"{g['role'].lower()} at festivals"],
                          lede=g["intro"], movement=mv, html=body,
                          seo_title=S.fit_title(f"Festival Safety Guide for {role_tc}", "The Festie Bible"),
                          desc=S.describe([g["intro"]],      # whole sentences only (pass B, 13 Dec)
                                          tail=[f"{len(g['scenarios'])} scenarios with the tells and what to say.",
                                                f"A free festival safety guide for {low(g['role'])}.", "Free to read online."])))
        for i, s in enumerate(g["scenarios"]):
            hk = hook_title(s["hook"])
            tells = "".join(f"<li>{S.esc(t)}</li>" for t in s["tells"])
            dark = (f"<h2>Dark Reality{' — ' + S.esc(s['darkTitle']) if s.get('darkTitle') else ''}</h2>{paras(s['dark'])}"
                    if s.get("dark") else "")
            body = ((f"<p><strong>Clinical:</strong> {S.esc(s['clinical'])}</p>" if s.get("clinical") else "")
                    + (f"<h2>Who You’re Dealing With</h2>{paras(s['who'])}" if s.get("who") else "")
                    + (f"<h2>The Scene</h2>{paras(s['scene'])}" if s.get("scene") else "")
                    + (f"<h2>Spot It — The Tells</h2><ul>{tells}</ul>" if tells else "")
                    + (f"<h2>What’s Actually Happening</h2>{paras(s['happening'])}" if s.get("happening") else "")
                    + (f"<blockquote><p>{s['check']}</p></blockquote>" if s.get("check") else "")
                    + dark
                    + f"<h2>The Move</h2>{paras(s['move'])}"
                    + f"<h2>Say This</h2><blockquote><p>“{S.esc(s['say'])}”</p></blockquote>"
                    + f"<h2>The Truth</h2>{paras(s['truth'])}"
                    + f'<p class="nav"><a href="/festival/{gslug}">Back to the {S.esc(g["acronym"])} guide</a> · '
                      f'<a href="/festival#/{g["slug"]}/{i + 1}">Open this scenario in the book</a></p>')
            body = S.link_terms(body, terms, limit=4)
            clinical = (s.get("clinical") or "").split("/")[0].strip()
            # In plain words = the book's own "What's Actually Happening", first two sentences; aka = its clinical names
            happen = re.split(r"(?<=[.!?])\s+", s.get("happening") or "")
            plain_words = " ".join(happen[:2]).strip()
            aka_terms = [x.strip() for x in re.split(r"\s*[/+]\s*", s.get("clinical") or "") if x.strip()]
            seo = f"“{hk}”: {clinical}" if clinical else hk
            order.append(dict(slug=f"{g['slug']}-{S.slugify(hk, 44)}", title=hk, plain=plain_words or None, aka=aka_terms or None,
                              eyebrow=f"{g['acronym']} · {S.title_case(s['section'])} · {i + 1} of {len(g['scenarios'])}",
                              lede=s["archetype"], movement=mv, html=body,
                              seo_title=S.fit_title(seo, "Festie Bible"),
                              desc=S.describe([f"{s['archetype']} ({clinical or s['section'].title()}), for {low(g['role'])} "
                                               "at festivals.", s.get("who") or ""],      # whole sentences only (pass B, 13 Dec)
                                              tail=["From The Festie Bible, free to read online.", "Free to read online."])))
    seen = {}
    for c in order:                              # the same hook in two guides: say whose guide it is
        seen.setdefault(c["seo_title"], []).append(c)
    for title, cs in seen.items():
        if len(cs) > 1:
            for c in cs:
                who = c["movement"].split(" · ")[1].replace(" Edition", "")
                full = f"{c['seo_title'].split(' · ')[0]} ({who})"
                c["seo_title"] = full if len(full) <= 65 else S.fit_title(f"“{c['title']}” ({who})", "Festie Bible")
    for c in order:
        c["html"], c["heads"] = S.give_heading_ids(c["html"])
    slugs = [c["slug"] for c in order]
    assert len(slugs) == len(set(slugs)), "duplicate festival page slugs"
    return order, d


def patch_index(h, chs, d):
    h = S.inject_index(BOOK, h, chs)
    h = h.replace('<meta name="copyright" content="Copyright © 2026 Shae Stovell. All rights reserved.">',
                  '<meta name="copyright" content="© 2026 Shae Stovell. Free to share with credit under CC BY-NC-ND 4.0.">')
    h = h.replace("'<div class=\"fb-disclaimer\">For educational purposes only • Noble Father Creations • In immediate danger? Contact emergency services.</div>'",
                  "'<div class=\"fb-disclaimer\">For educational purposes only; not medical, legal or mental-health advice • Noble Father Creations • In immediate danger? Contact emergency services.</div>'")
    h = h.replace("'<div class=\"fb-disclaimer\">Copyright © 2026 Shae Stovell. All rights reserved. The Festie Bible and Noble Father Creations are works of Shae Stovell.</div>'",
                  "'<div class=\"fb-disclaimer\">" + S.LICENSE_LINE.replace("'", "\\'") + " The Festie Bible and Noble Father Creations are works of Shae Stovell.</div>'")
    if "All rights reserved" in h:
        raise SystemExit("festival: an 'All rights reserved' line was not replaced")
    # the book's own changelog lives in its data: version + newest entry
    if not any(c["version"] == "v11" for c in data_of(h)["changelog"]):   # v11.1+ entries are written into the data directly
        entry = {"version": "v11", "date": "2026-11-08",
                 "summary": ("Every guide and all 270 scenarios now also have their own pages, so a search or an AI "
                             "assistant can send someone straight to the one they need. Added a not-advice line, a "
                             "corrections address and the free licence (credit required, no selling).")}
        old_head = f'"updated":"{d["updated"]}","changelog":['
        assert h.count(old_head) == 1, "festival: changelog head not unique"
        h = h.replace(old_head, '"updated":"2026-11-08","changelog":[' + json.dumps(entry, ensure_ascii=False, separators=(",", ":")) + ",", 1)
        old_ver = f'"version":"{d["version"]}"}}'
        assert h.count(old_ver) == 1, "festival: version key not unique"
        h = h.replace(old_ver, '"version":"v11"}', 1)
    h = re.sub(r'\n?<section id="notice" style=.*?</section>', "", h, flags=re.S)
    h = re.sub(r'\n?<h1 class="sr-title"[^>]*>.*?</h1>', "", h, flags=re.S)
    h = re.sub(r"(<body[^>]*>)", r'\1\n<h1 class="sr-title" style="position:absolute;width:1px;height:1px;overflow:hidden;'
               r'clip:rect(0 0 0 0);white-space:nowrap">The Festie Bible: Twenty-One Field Guides to Psychological Safety '
               r'in the Festival World</h1>', h, count=1)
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
    chs, d = build(h)
    S.write_book(BOOK, h, chs, OUT, RELATED)
    S.write(src, patch_index(h, chs, d))
    S.make_og(BOOK, OUT, "Free · 21 guides · 270 scenarios", "Know the pattern. Trust your body. Protect the magic.")
    print(f"festival: {len(chs)} pages")
    for c in chs[:4] + chs[21:24]:
        print(f"  /festival/{c['slug']:44} {len(S.plain(c['html']).split()):>5}w  {c['seo_title']}")


if __name__ == "__main__":
    main()
