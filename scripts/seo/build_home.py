#!/usr/bin/env python3
"""Homepage v24 "The Gallery Atelier" (owner master directive, 2026-12-16): rebuilt from the ground up.

Sources (edit these, never the output):
  design/hub-v18/data.json        books, shelves, situations, tools, links (data only; its old styles and script are retired)
  design/hub-v24/home.css, home.js  styles and behaviour (no libraries)
  content/covers/signed/          the book covers (signed versions)
  content/decoder-v20/standard_index.json + instruments/playbook/site/*.html   pattern names and the published definitions
  content/about.md via about_content.py   the founder story, verbatim
Output: hub/catalogue-redesign.html, hub/media/v18/*.webp, hub/f/*.woff2, hub/h/home-<hash>.js
Chain: bash scripts/seo/build_home_pipeline.sh  (this file, then build_site.py, then visit-counter.py, then restores every non-homepage hub file)
"""
import hashlib, html, json, random, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "design/hub-v18"
V24 = ROOT / "design/hub-v24"
HUB = ROOT / "hub"
MEDIA = HUB / "media/v18"
FONTS = HUB / "f"
PB = ROOT / "instruments/playbook/site"
E = lambda s: html.escape(str(s), quote=True)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import about_content as AB

# First entries that were checked on the live library pages. Others have no clean first entry, so they say "Open the book".
FIRST = {"feminine": "/feminine/preface", "children": "/children/a-note-for-grown-ups-and-kids-reading-together",
         "scale": "/scale/you-learned-to-see-this-is-how-you-learn-to-weigh", "wook": "/wook/before-we-roll",
         "fractal": "/fractal/the-pattern", "fracture": "/fracture/fifty-trillion-dollars"}
LOOKUPS = ["gaslighting", "love-bombing", "trauma-bonding", "withholding-silent-treatment", "triangulation", "hoovering-relief-bait",
           "future-faking", "stonewalling", "isolation", "financial-control", "darvo"]


def webp(src, name, width, quality=80, tint=None):
    MEDIA.mkdir(parents=True, exist_ok=True)
    out = MEDIA / f"{name}-{width}.webp"
    im = Image.open(src).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    if tint == "night":   # the dark-adapted copy used on the hero shelf: greyscale, dimmed
        im = ImageEnhance.Brightness(im.convert("L").convert("RGB")).enhance(.42)
        im = ImageEnhance.Contrast(im).enhance(1.1)
    if not out.exists() or out.stat().st_mtime < Path(src).stat().st_mtime or tint:
        im.save(out, "WEBP", quality=quality, method=6)
    return f"/media/v18/{out.name}", im.width, im.height


def meta_def(slug):
    """The published one-line definition from the Pattern Decoder page, first sentence only."""
    t = (PB / f"{slug}.html").read_text()
    m = re.search(r'name="description" content="([^"]*)"', t)
    s = html.unescape(m.group(1)).strip()
    s = re.sub(r"^What is [^?]+\?\s*", "", s)
    s = re.sub(r"^[A-Za-z' -]+:\s+(?=[A-Z])", "", s)
    first = re.split(r"(?<=[a-z\)])\.\s", s)[0].rstrip(".") + "."
    return first[0].upper() + first[1:]



HERO = ["longafter", "fractal", "feminine"]
PENDANTS = {"shop": "portal-4"}


def entry(slug):
    """Real text from the published Pattern Decoder page: what it sounds like, what it is not, one safe next step."""
    t = (PB / f"{slug}.html").read_text()
    strip = lambda x: html.unescape(re.sub(r"<[^>]+>", "", x)).strip()
    says = re.search(r'<ul class="says">(.*?)</ul>', t, re.S)
    says = [strip(x) for x in re.findall(r"<li>(.*?)</li>", says.group(1), re.S)][:2] if says else []
    isnt = re.search(r"<h3>What it is not</h3><ul>(.*?)</ul>", t, re.S)
    isnt = [strip(x) for x in re.findall(r"<li>(.*?)</li>", isnt.group(1), re.S)][:2] if isnt else []
    nxt = re.search(r"<h3>(?:Set a clear limit|Ask about it gently|Step back)</h3><p>(.*?)</p>", t, re.S)
    return {"says": says, "isnt": isnt, "next": strip(nxt.group(1)) if nxt else ""}


def pend(name, key, width=560, q=70):
    src = MEDIA / f"{key}-720.webp"
    out = MEDIA / f"pendant-{name}-{key.rsplit('-',1)[-1]}-{width}.webp"
    im = Image.open(src).convert("RGB"); im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(out, "WEBP", quality=q, method=6)
    return f"/media/v18/{out.name}", im.width, im.height


def palette(src):
    """Two dominant, saturated colours from a cover, used for that book's own atmosphere."""
    im = Image.open(src).convert("RGB").resize((48, 72)); q = im.quantize(6).convert("RGB")
    cols = [c for n, c in sorted(q.getcolors(), reverse=True)]
    sat = lambda c: (max(c) - min(c)) / (max(c) or 1) * (1 if 40 < sum(c) / 3 < 220 else .35)
    cols.sort(key=lambda c: -sat(c)); a = cols[0]
    b = next((c for c in cols[1:] if sum(abs(x - y) for x, y in zip(a, c)) > 90), cols[-1])
    hx = lambda c: "#%02x%02x%02x" % c
    return hx(a), hx(b)


def paper():
    """Tiny seamless paper-grain tile (the directive asks for an inline SVG feTurbulence; this returns that data URI)."""
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2' stitchTiles='stitch'/>"
           "<feColorMatrix values='0 0 0 0 .35  0 0 0 0 .28  0 0 0 0 .2  0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>")
    return "url(\"data:image/svg+xml," + svg.replace("<", "%3C").replace(">", "%3E").replace("#", "%23").replace('"', "'") + "\")"


def main():
    d = json.loads((SRC / "data.json").read_text())
    MEDIA.mkdir(parents=True, exist_ok=True)
    books = {b["slug"]: b for b in d["books"]}
    for b in d["books"]:
        folder = "original" if b.get("src") == "original" else "signed"
        src = ROOT / "content/covers" / folder / b["cover"]
        b["img"], b["w"], b["h"] = webp(src, b["slug"], 340, 72)
        b["imgMd"] = webp(src, b["slug"], 480, 76)[0]
        b["imgLg"] = webp(src, b["slug"], 760)[0]
        b["c1"], b["c2"] = palette(src)
    for t in d["tools"]:
        t["img"], t["w"], t["h"] = webp(ROOT / "content/covers/signed" / t["cover"], t["slug"], 360, 72)
    guide_img = webp(SRC / "img" / d["guide"]["img"], "nfc-guide", 640)[0]
    so, sw, sh = webp(SRC / "sources-cover.png", "sources", 760, 84)
    pa = {k: (pend(k, v + "-day"), pend(k, v + "-night")) for k, v in PENDANTS.items()}
    shelf_name = {s["id"]: s["name"] for s in d["shelves"]}; shelf_name["bigger"] = d["bigger"]["name"]
    shelf_why = {s["id"]: s["why"] for s in d["shelves"]}; shelf_why["bigger"] = d["bigger"]["why"]
    order = [b for s in d["shelves"] for b in d["books"] if b["shelf"] == s["id"]] + [b for b in d["books"] if b["shelf"] == "bigger"]
    assert len(order) == len(d["books"]) == 14

    ic = lambda p: f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{p}</svg>'
    MENU = ic('<path d="M4 7h16M4 12h16M4 17h16"/>'); EXIT = ic('<path d="M10 4H5v16h5M15 8l4 4-4 4M19 12H9"/>')
    CALM = ic('<path d="M2 12c3-5 7-5 10 0s7 5 10 0"/>'); MOON = ic('<path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/>')
    PLAY = ic('<path d="M7 4.5v15l12-7.5z"/>')

    def roman(n, label):
        return (f'<div class="rule" aria-hidden="true"><i></i><span>{n}</span><i></i></div>')

    # ---- hero: three bound books ----
    def book3d(slug, cls):
        b = books[slug]
        return (f'<button class="bk3 {cls}" type="button" data-open="{slug}" aria-label="{E(b["title"])}. Read about it.">'
                f'<span class="bx"><span class="fr"><img src="{b["imgMd"]}" width="480" height="{round(480 * b["h"] / b["w"])}" alt="" decoding="async"{" fetchpriority=high" if slug == "longafter" else ""}><span class="sp"></span></span>'
                f'<span class="pg"></span><span class="bk"></span></span><span class="cs"></span></button>')
    hero_stage = (f'<div class="stage" aria-label="Three of the books, standing in the light"><div class="books">{book3d("fractal","l")}{book3d("longafter","c")}{book3d("feminine","r")}</div></div>')

    # ---- library ----
    shelves_html = ""
    for sid in [s["id"] for s in d["shelves"]] + ["bigger"]:
        cards = "".join(
            f'<li data-slug="{b["slug"]}"><a class="card" href="/{b["slug"]}" data-slug="{b["slug"]}"><span class="cv"><span class="spine"></span><img src="{b["img"]}" width="{b["w"]}" height="{b["h"]}" alt="" loading="lazy" decoding="async"></span>'
            f'<b>{E(b["title"])}</b><small>{E(b["line"])}</small></a></li>' for b in order if b["shelf"] == sid)
        shelves_html += (f'<section class="shelf" data-shelf="{sid}" aria-label="{E(shelf_name[sid])}"><header><h3>{E(shelf_name[sid])}</h3><p>{E(shelf_why[sid])}</p><span class="ct">{sum(1 for b in order if b["shelf"] == sid)} books</span></header>'
                         f'<ul class="row" role="list">{cards}</ul></section>')
    def article(b):
        paras = [f"<p>{E(x)}</p>" for x in b["about"]]
        lede = f'<p class="dlede">{E(b["about"][0])}</p>' if b["about"] else ""
        rest = "".join(paras[1:]); gets = "".join(f"<li>{E(x)}</li>" for x in b["gets"])
        go = FIRST.get(b["slug"]) or f"/{b['slug']}"
        return (f'<article class="dt" data-slug="{b["slug"]}" aria-labelledby="h-{b["slug"]}" style="--c1:{b["c1"]};--c2:{b["c2"]}" hidden><div class="dt-bg" aria-hidden="true"></div>'
                f'<div class="dt-cov"><span class="spine"></span><img src="{b["imgLg"]}" width="760" height="{round(760 * b["h"] / b["w"])}" alt="{E(b["title"])}, cover" decoding="async"></div>'
                f'<div class="dt-tx"><p class="eyebrow">{E(shelf_name[b["shelf"]])}</p><h3 id="h-{b["slug"]}">{E(b["title"])}</h3><p class="hook">{E(b["hook"])}</p>'
                f'<p class="go"><a class="btn gold" href="{go}">Click to read</a></p>{lede}<div class="syn">{rest}</div><h4>What you get</h4><ul class="gets">{gets}</ul>'
                f'<aside class="for"><b>Who it is for</b>{E(b["for"])}</aside>'
                f'<div class="dnav"><button class="btn" type="button" data-prev>Previous book</button><button class="btn" type="button" data-next>Next book</button></div></div></article>')
    articles = "".join(article(b) for b in order)
    chips = "".join(f'<button class="chip" type="button" data-s="{s["id"]}" aria-pressed="false">{E(s["label"])}</button>' for s in d["situations"])

    # ---- tools ----
    si = json.loads((ROOT / "content/decoder-v20/standard_index.json").read_text())
    tactics = []
    for name, v in si.items():
        slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
        if (PB / f"{slug}.html").exists():
            tactics.append([name, slug, " ".join(v.get("also_called") or [])])
    labels = {x["href"].split("/playbook/")[-1]: x["label"] for x in d["lookups"] if "/playbook/" in x["href"]}
    lookups = [{"slug": sl, "label": labels[sl], "def": meta_def(sl), **entry(sl)} for sl in LOOKUPS]
    pills = "".join(f'<li><button class="pill lk" type="button" data-slug="{x["slug"]}" aria-pressed="false" aria-controls="lk-box">{E(x["label"])}</button></li>' for x in lookups)
    g = lookups[0]  # gaslighting: used by the decoder card's sounds-like / what-is-happening toggle
    dec = next(t for t in d["tools"] if t["slug"] == "playbook"); root_t = next(t for t in d["tools"] if t["slug"] == "shadowroot")
    sounds = "".join(f"<li>“{E(x)}”</li>" for x in g["says"])
    tools_html = (
        f'<article class="tool" data-tilt><div class="tool-cv"><img src="{dec["img"]}" width="{dec["w"]}" height="{dec["h"]}" alt="" loading="lazy" decoding="async"></div>'
        f'<div class="tool-tx"><p class="eyebrow">335 tactics</p><h3><a href="/playbook">{E(dec["title"])}</a></h3><p>{E(dec["line"])}</p>'
        f'<div class="seg" role="group" aria-label="Example: {E(g["label"])}"><button type="button" aria-pressed="true" data-seg="a">What it sounds like</button><button type="button" aria-pressed="false" data-seg="b">What is actually happening</button></div>'
        f'<div class="seg-body" aria-live="polite"><ul data-pane="a">{sounds}</ul><p data-pane="b" hidden>{E(g["def"])}</p></div>'
        f'<a class="btn" href="/playbook">Open the Pattern Decoder</a></div></article>'
        f'<article class="tool" data-tilt><div class="tool-cv"><img src="{root_t["img"]}" width="{root_t["w"]}" height="{root_t["h"]}" alt="" loading="lazy" decoding="async"></div>'
        f'<div class="tool-tx"><p class="eyebrow">18 steps</p><h3><a href="/shadowroot">{E(root_t["title"])}</a></h3><p>{E(root_t["line"])}</p>'
        f'<ol class="steps" aria-label="The practice, in four moves"><li>A reaction</li><li>The belief under it</li><li>Where it came from</li><li>One true thing to do</li></ol>'
        f'<a class="btn" href="/shadowroot">Begin the Root</a></div></article>')
    nsongs = len(json.loads((ROOT / "instruments/music/MANIFEST.json").read_text())["tracks"])
    sd, sn = pa["shop"]
    portal = (f'<a class="portal" href="/portals"><span class="mat"><img class="d" src="{sd[0]}" width="{sd[1]}" height="{sd[2]}" alt="A handmade resin pendant with gold flecks, seen in daylight" loading="lazy" decoding="async">'
              f'<img class="n" src="{sn[0]}" width="{sn[1]}" height="{sn[2]}" alt="" loading="lazy" decoding="async"></span>'
              f'<span class="plate">The Portals<span>Handmade resin pendants that glow in the dark. See them all.</span></span></a>')
    DROP = ic('<path d="M12 3c3 4 6 6 6 10a6 6 0 0 1-12 0c0-4 3-6 6-10z"/>')
    making = "".join(f'<article class="atelier"><span class="m">{"<img src=/media/v18/seal-wax-168.webp width=84 height=84 alt= loading=lazy decoding=async>" if m["slug"] == "press" else DROP}</span><div><h3>{E(m["title"])}</h3><p>{E(m["line"])}</p></div></article>' for m in d["making"])
    pay = "".join(f'<a class="btn" href="{E(p["url"])}" target="_blank" rel="noopener noreferrer">{E(p["name"])} {E(p["handle"])}</a>' for p in d["support"])

    # ---- the founder story, verbatim, with the pull-quote placed after the paragraph that holds the sentence ----
    wm = Image.open(ROOT / "design/brand/wordmark-white.png").convert("RGBA"); wm = wm.crop(wm.getbbox()); wm.thumbnail((640, 640), Image.LANCZOS)
    wm.save(MEDIA / "wordmark.webp", "WEBP", quality=88, method=6)
    ab_title, ab_body = AB.blocks()
    ab_body = ab_body.replace("{WORDMARK}", AB.WORDMARK.format(w=wm.width, h=wm.height))
    marker = "You were aimed at. And the part they aimed at was what's good in you"
    pq = ('<figure class="pq" aria-hidden="true"><blockquote>You were aimed at. And the part they aimed at was what’s good in you.</blockquote></figure>')
    i = ab_body.index(marker); j = ab_body.index("</p>", i) + 4
    ab_body = ab_body[:j] + pq + ab_body[j:]
    ab_social = "".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener noreferrer me"><b>{E(n)}</b> <span>{E(h)}</span></a></li>' for n, u, h in AB.SOCIAL)
    sig = Image.open(ROOT / "tools/brand/signature-shae-stovell.png").convert("L")
    rgba = Image.new("RGBA", sig.size, (236, 226, 207, 0)); rgba.putalpha(Image.eval(sig, lambda v: 255 - v))
    rgba = rgba.crop(rgba.getbbox()); rgba.thumbnail((440, 160)); rgba.save(MEDIA / "signature.png", optimize=True)
    ink = Image.new("RGBA", rgba.size, (28, 22, 19, 0)); ink.putalpha(rgba.getchannel("A")); ink.save(MEDIA / "signature-ink.png", optimize=True)

    faq = [("Is it really free?", "Yes. Every book is free to read and always will be. Nothing to sign up for."),
           ("Does this site track me?", "It saves nothing on your device and sets no cookies. A visit counter that uses no cookies counts how many people came."),
           ("What if someone is watching my screen?", "Press Leave now, top right, or the Esc key. This page is replaced with a search engine and does not stay in your Back button. To hide that you visited at all, use a private window."),
           ("Is the Pattern Decoder a diagnosis?", "No. It is a reading aid. It describes patterns, never people, and it shows you what would point the other way.")]
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        {"@type": "Brand", "name": "Noble Father Creations", "url": "https://noblefathercreations.com/"},
        {"@type": "Product", "name": "Handmade strontium resin pendants", "brand": {"@type": "Brand", "name": "Noble Father Creations"},
         "description": "Handmade resin pendants that glow in the dark.", "url": "https://noblefathercreations.com/portals",
         "image": "https://noblefathercreations.com" + pa["shop"][0][0]}]}
    faq_ld = json.dumps(ld, ensure_ascii=False)

    nav = [("books", "Books"), ("tools", "Tools"), ("workshop", "Workshop"), ("music", "Music"), ("about", "About"), ("help", "Get help")]
    navh = "".join(f'<a href="#{k}">{t}</a>' for k, t in nav)
    menuh = "".join(f'<li><a href="#{k}">{t}</a></li>' for k, t in nav)
    client = {"books": [{"slug": b["slug"], "title": b["title"], "q": " ".join([b["title"], b["line"], b["hook"], b["for"], *b["about"], *b["gets"], shelf_name[b["shelf"]]])} for b in d["books"]],
              "situations": d["situations"], "tactics": tactics, "lookups": lookups, "order": [b["slug"] for b in order]}

    body = f"""<a class="skip" href="#main">Skip to the books</a>
<header class="top"><div class="row"><a class="brand" href="/" aria-label="Noble Father Creations, home"><span class="b1">Noble Father Creations</span><span class="b2">Noble Father</span></a>
<nav class="nav" aria-label="Sections">{navh}</nav>
<div class="tools-bar"><button class="pillbtn" id="theme" type="button" aria-pressed="false" aria-label="Candlelight mode: warm dark colours">{MOON}<span>Candlelight</span></button>
<button class="pillbtn" id="calm" type="button" aria-pressed="false" aria-label="Calm mode: stop all movement and sound">{CALM}<span>Calm</span></button>
<button class="pillbtn med-t" type="button" data-med aria-label="Meditate: Shae's guided meditation, about ten minutes">{PLAY}<span>Meditate</span></button></div>
<a class="pillbtn leave" href="https://google.com" data-leave aria-label="Leave now. You can also press Escape.">{EXIT}<span>Leave now</span></a>
<button class="pillbtn menu-btn" id="menu-btn" type="button" aria-haspopup="dialog" aria-expanded="false" aria-label="Open the menu">{MENU}<span>Menu</span></button></div></header>
<dialog id="menu" aria-label="Menu"><div class="mh"><h2>Menu</h2><button class="pillbtn" type="button" data-close>Close</button></div><ul>{menuh}</ul>
<div class="mt"><button class="pillbtn" type="button" data-theme-d aria-pressed="false">{MOON}<span>Candlelight</span></button><button class="pillbtn" type="button" data-calm-d aria-pressed="false">{CALM}<span>Calm</span></button></div>
<button class="btn" type="button" data-med>10-Minute Meditation</button><a class="btn gold" href="#help" data-close-go>Get help now</a></dialog>
<dialog id="medp" aria-labelledby="medp-h"><div class="mh"><h2 id="medp-h">Guided meditation</h2><button class="pillbtn" type="button" data-close>Close</button></div>
<p class="muted">Shae's guided meditation, about ten minutes. Audio starts only when you press play.</p>
<div class="ctl"><button class="play" id="play" type="button" aria-label="Play the guided meditation">{PLAY}</button><div class="scrub"><label class="vh" for="seek">Position in the meditation</label><input id="seek" type="range" min="0" max="577" value="0" step="1"><span id="left" aria-live="off">9:37 left</span></div></div></dialog>

<main id="main">
<section class="hero" id="welcome" aria-labelledby="hero-h"><div class="wrap hero-in"><div class="hero-l"><p class="eyebrow">SHAE STOVELL · NOBLE FATHER CREATIONS</p>
<h1 id="hero-h">Free books and tools to take your mind back.</h1>
<p class="lede">Plain-language field guides on manipulation and coercive control, an interactive tactic decoder, and handmade luminous pieces—100% free, with no sign-up and no tracking.</p>
<p class="acts"><a class="btn gold" href="#books">Start here</a></p><p><button class="quiet" type="button" data-med>Listen to Shae's 10-minute guided meditation</button></p></div>
<div class="hero-r">{hero_stage}</div></div></section>

{roman("I", "The Library")}
<section class="sec" id="books" aria-labelledby="books-h"><div class="wrap">
<header class="sec-head"><p class="eyebrow">The Library</p><h2 id="books-h">Fourteen free books. Start with what is happening.</h2>
<p class="ask" id="ask">What's happening?</p><div class="chips" role="group" aria-labelledby="ask">{chips}</div><p class="note" id="note" role="status"></p>
<div class="find"><label class="vh" for="q">Search the books and patterns</label><input id="q" type="search" inputmode="search" enterkeyhint="search" autocomplete="off" spellcheck="false" placeholder="Search: try gas, money, festival"><button class="btn" id="clear" type="button">Search all 14 books</button></div>
<p class="vh" id="status" role="status" aria-live="polite"></p></header>
<div id="grid">{shelves_html}</div><p class="empty" id="empty" hidden>No book matches that. Try another word, or press Search all 14 books.</p>
</div></section>

{roman("II", "Free tools")}
<section class="sec" id="tools" aria-labelledby="tools-h"><div class="wrap">
<header class="sec-head"><p class="eyebrow">Free tools</p><h2 id="tools-h">When you need a name for something, or a way in.</h2></header>
<div class="twin">{tools_html}</div>
<div class="lookup"><h3>Look up a pattern</h3><p class="muted">What it looks like, what it isn't, and a safe next step, in plain words.</p>
<ul class="lookups">{pills}</ul><div class="lk-box" id="lk-box" role="region" aria-live="polite" aria-label="Pattern preview"></div></div>
</div></section>

{roman("III", "The Workshop")}
<section class="sec" id="workshop" aria-labelledby="wk-h"><div class="wrap wk"><div class="wk-l"><p class="eyebrow">The Workshop</p><h2 id="wk-h">Made by hand, with something inside.</h2>
<p class="sub"><em>Worn in the light. Alive in the dark.</em></p>
<p class="muted">Strontium resin pendants charge in daylight and glow when the lights go out. Wax seals and resin figures carry a song, a message or a memory.</p>
<p class="acts"><a class="btn gold" href="/portals">See the pendants</a></p>
<p class="muted small">What is available, and what each piece costs, is shown on the pendants page.</p></div>
<div class="wk-r">{portal}</div>
<div class="ateliers">{making}<a class="atelier" href="#music"><span class="m">{PLAY}</span><div><h3>The Listening Room</h3><p>Call-outs, love songs, festival anthems.</p></div></a><a class="atelier" href="{E(d["guide"]["url"])}"><span class="m"><img src="{guide_img}" width="640" height="632" alt="" loading="lazy" decoding="async"></span><div><h3>{E(d["guide"]["title"])}</h3><p>{E(d["guide"]["line"])}</p></div></a></div>
</div></section>

{roman("IV", "The Listening Room")}
<section class="sec" id="music" aria-labelledby="mu-h"><div class="wrap two"><div><p class="eyebrow">The Listening Room</p><h2 id="mu-h">{nsongs} songs, written and produced by Shae.</h2>
<p class="muted">Call-outs, love songs, festival anthems. Press play and keep reading.</p></div><div class="mu-c"><button class="play" type="button" id="mplay" aria-label="Play a song from the Listening Room">{PLAY}</button><div><b>A song from the Listening Room</b><span class="muted" id="mtitle">Press play for a song. Audio starts only when you tap.</span></div><a class="btn" href="/music">Open the Listening Room</a></div></div></section>

{roman("V", "About and sources")}
<section class="sec" id="sources" aria-labelledby="so-h"><div class="wrap so"><a href="/sources" class="so-i"><img src="{so}" width="{sw}" height="{sh}" alt="Sources: the master list. A faceless figure in a fedora reads a glowing book in a vast library." loading="lazy" decoding="async"></a>
<div><p class="eyebrow">Sources</p><h2 id="so-h">Check our work.</h2><p class="muted">Every tactic and pattern names its source. The whole list is open.</p><p class="acts"><a class="btn" href="/sources">Open the master list</a></p></div></div></section>
<section class="about" id="about" aria-labelledby="about-h"><article class="ab"><p class="eyebrow">Who made this</p><h2 id="about-h">{E(ab_title)}</h2>
<div class="story">{ab_body}</div><img class="sigimg" src="/media/v18/signature-ink.png" width="{rgba.width}" height="{rgba.height}" alt="Shae Stovell, signature" loading="lazy">
<nav class="ab-social" aria-label="Shae Stovell elsewhere"><ul>{ab_social}</ul></nav><p><a href="/about">This story on its own page</a></p></article></section>

{roman("VI", "Support and help")}
<section class="sec" id="support" aria-labelledby="sup-h"><div class="wrap sup"><div><h2 id="sup-h">Every book is free, and always will be.</h2>
<p class="muted">If one found you at the right moment, you can leave something in the hat. Pay what you like, or nothing at all. It keeps the next one free for the next person.</p><div class="pay">{pay}</div></div>
<details class="fb" id="feedback"><summary><h2>Send me a note</h2></summary><p class="muted">For feedback, corrections, or to tell me something helped. What you type here is sent to me by email and kept by the site host.</p>
<form class="fb-form" name="feedback" method="POST" data-netlify="true" netlify-honeypot="bot-field"><input type="hidden" name="form-name" value="feedback">
<p class="vh" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<div><label for="fb-m">Your message</label><textarea id="fb-m" name="message" rows="6" required></textarea></div>
<div><label for="fb-e">Your email (only if you want a reply)</label><input id="fb-e" type="email" name="email" autocomplete="email" inputmode="email"></div>
<button class="btn gold" type="submit">Send</button></form><p class="muted">Or email <a href="mailto:{AB.EMAIL}">{AB.EMAIL}</a>.</p></details></div></section>
<section class="sec faq" aria-labelledby="faq-h"><div class="wrap narrow"><h2 id="faq-h">Questions people ask</h2>{faq_html}</div></section>
<section class="help" id="help" aria-labelledby="help-h"><div class="wrap"><h2 id="help-h">If you need help now</h2>
<ul><li><a href="tel:911"><b>911</b><span>Danger right now</span></a></li><li><a href="tel:988"><b>988</b><span>Crisis line, call or text</span></a></li><li><a href="tel:18007997233"><b>1-800-799-7233</b><span>National Domestic Violence Hotline</span></a></li><li><a href="sms:88788?body=START"><b>Text START to 88788</b><span>Domestic violence hotline by text</span></a></li></ul>
<p class="nt">Outside the US, use your local emergency number. Leave now, top right, closes this page at once.</p></div></section>
</main>
<footer><div class="wrap fg"><div><h2>Noble Father Creations</h2><p>Books, tools and handmade pieces by Shae Stovell.</p></div>
<div><h2>Books</h2><ul><li><a href="#books">The Library</a></li><li><a href="/topics">Topics A to Z</a></li><li><a href="/sources">Sources</a></li></ul></div>
<div><h2>Tools and music</h2><ul><li><a href="/playbook">The Pattern Decoder</a></li><li><a href="/shadowroot">The Root</a></li><li><a href="/music">The Listening Room</a></li></ul></div>
<div><h2>Workshop</h2><ul><li><a href="/portals">The pendants</a></li><li><a href="/nfc/">NFC guide</a></li><li><a href="{E(d["tiktok"])}" target="_blank" rel="noopener noreferrer">TikTok</a></li><li><a href="#support">Support the work</a></li></ul></div>
<div><h2>The maker</h2><ul><li><a href="/about">Who made this</a></li><li><a href="{E(AB.INSTAGRAM)}" target="_blank" rel="noopener noreferrer me">Instagram</a></li><li><a href="{E(AB.THREADS)}" target="_blank" rel="noopener noreferrer me">Threads</a></li></ul></div></div>
<p class="legal wrap">Every book is free to share under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/" rel="noopener noreferrer">CC BY-NC-ND 4.0</a>: credit the author, no selling, no changes.</p></footer>
<p class="vh" id="live" role="status"></p>"""

    css = (V24 / "home.css").read_text().replace("__PAPER__", paper())
    code = (V24 / "home.js").read_text()
    JSD = HUB / "h"; JSD.mkdir(exist_ok=True)
    fn = f"home-{hashlib.sha256(code.encode()).hexdigest()[:10]}.js"; (JSD / fn).write_text(code)
    for old in JSD.glob("*.js"):
        if old.name != fn: old.unlink()
    page = f"""<!doctype html>
<html lang="en" data-theme="day"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#F7F3EB"><meta name="color-scheme" content="light dark">
<title>Noble Father Creations</title>
<meta name="description" content="Free books and tools by Shae Stovell.">
{(SRC / "favicon.html").read_text()}
<link rel="preload" href="/f/bodoni-var-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/f/hanken-grotesk-100-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{books["longafter"]["imgMd"]}" as="image" fetchpriority="high">
<style>{css}</style>
</head><body>
{body}
<dialog id="bk" aria-label="About this book"><button class="pillbtn x" type="button" data-close>Close</button>{articles}</dialog>
<script type="speculationrules">{{"prefetch":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script>
<script type="application/ld+json">{faq_ld}</script>
<script type="application/json" id="home-data">{json.dumps(client, ensure_ascii=False).replace("</", "<\\/")}</script>
<script defer src="/h/{fn}"></script>
</body></html>
"""
    (HUB / "catalogue-redesign.html").write_text(page)
    print(f"hub/catalogue-redesign.html {len(page.encode()) // 1024} KB")


if __name__ == "__main__":
    main()
