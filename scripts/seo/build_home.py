#!/usr/bin/env python3
"""Homepage v23 "The Night Shelf" (owner, 2026-12-16): rebuilt from the ground up.

Sources (edit these, never the output):
  design/hub-v18/data.json        books, shelves, situations, tools, links (data only; its old styles and script are retired)
  design/hub-v23/home.css, home.js  styles and behaviour (no libraries)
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
V23 = ROOT / "design/hub-v23"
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
# Lamp pairings: the book's own text names the pattern, and the Pattern Decoder page for it exists.
PAIRS = [("feminine", "DARVO", "darvo"), ("atwill", "Gaslighting", "gaslighting"), ("silence", "Coercive control", "route-coercive-control")]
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


def fonts(text):
    """Self-hosted: Newsreader (display and reading) and Bricolage Grotesque (interface), axes trimmed and subset."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    FONTS.mkdir(exist_ok=True)
    chars = "".join(sorted(set(text + " .,;:!?'\"“”‘’—–-()&/0123456789$@%+…#→·")))
    jobs = [("tools/fonts/newsreader/Newsreader[opsz,wght].ttf", "newsreader-normal.woff2", {"opsz": (8, 72), "wght": (300, 700)}),
            ("tools/fonts/newsreader/Newsreader-Italic[opsz,wght].ttf", "newsreader-italic.woff2", {"opsz": (8, 72), "wght": (300, 600)}),
            ("tools/fonts/bricolagegrotesque/BricolageGrotesque[opsz,wdth,wght].ttf", "bricolage-normal.woff2", {"opsz": (12, 36), "wdth": 100, "wght": (400, 750)})]
    for src, out, axes in jobs:
        f = TTFont(str(ROOT / src)); f = instancer.instantiateVariableFont(f, axes)
        tmp = ROOT / "design/hub-v23/.tmp-font.ttf"; f.save(str(tmp))
        subprocess.run([sys.executable, "-m", "fontTools.subset", str(tmp), f"--text={chars}", "--flavor=woff2", f"--output-file={FONTS / out}",
                        "--layout-features=kern,liga,calt,onum,pnum,tnum,lnum"], check=True)
        tmp.unlink()
    # fallback faces with metrics set so the swap does not move the text (values measured from the fonts' hhea tables vs Georgia/Arial defaults)
    return ("@font-face{font-family:'Newsreader';font-style:normal;font-weight:300 700;font-display:swap;src:url(/f/newsreader-normal.woff2) format('woff2')}"
            "@font-face{font-family:'Newsreader';font-style:italic;font-weight:300 600;font-display:swap;src:url(/f/newsreader-italic.woff2) format('woff2')}"
            "@font-face{font-family:'Bricolage Grotesque';font-style:normal;font-weight:400 750;font-display:swap;src:url(/f/bricolage-normal.woff2) format('woff2')}"
            "@font-face{font-family:'Newsreader Fallback';src:local('Georgia');size-adjust:96%;ascent-override:92%;descent-override:26%;line-gap-override:0%}"
            "@font-face{font-family:'Bricolage Fallback';src:local('Arial');size-adjust:101%;ascent-override:93%;descent-override:24%;line-gap-override:0%}")


def grain():
    """A small film-grain tile for the dark room (random, fixed seed so the build is deterministic)."""
    rnd = random.Random(23)
    im = Image.new("L", (160, 160)); im.putdata([rnd.randint(0, 255) for _ in range(160 * 160)])
    im.save(MEDIA / "grain.webp", "WEBP", quality=60, method=6)


def main():
    d = json.loads((SRC / "data.json").read_text())
    MEDIA.mkdir(parents=True, exist_ok=True); grain()
    books = {b["slug"]: b for b in d["books"]}
    for b in d["books"]:
        folder = "original" if b.get("src") == "original" else "signed"
        src = ROOT / "content/covers" / folder / b["cover"]
        b["img"], b["w"], b["h"] = webp(src, b["slug"], 340, 72)
        b["imgMd"] = webp(src, b["slug"], 480, 76)[0]
        b["imgLg"] = webp(src, b["slug"], 760)[0]
        if b["slug"] in {p[0] for p in PAIRS}:
            b["imgNight"] = webp(src, b["slug"] + "-night", 480, 70, tint="night")[0]
    for t in d["tools"]:
        t["img"], t["w"], t["h"] = webp(ROOT / "content/covers/signed" / t["cover"], t["slug"], 360, 72)
    guide_img = webp(SRC / "img" / d["guide"]["img"], "nfc-guide", 640)[0]
    so, sw, sh = webp(SRC / "sources-cover.png", "sources", 760, 84)

    shelf_name = {s["id"]: s["name"] for s in d["shelves"]}; shelf_name["bigger"] = d["bigger"]["name"]
    shelf_why = {s["id"]: s["why"] for s in d["shelves"]}; shelf_why["bigger"] = d["bigger"]["why"]
    order = [b for s in d["shelves"] for b in d["books"] if b["shelf"] == s["id"]] + [b for b in d["books"] if b["shelf"] == "bigger"]
    assert len(order) == len(d["books"]) == 14

    # ---- the hero shelf ----
    hero_books = "".join(
        f'<button class="hb" type="button" data-slug="{s}" aria-label="{E(books[s]["title"])}. Read about it.">'
        f'<img class="g" src="{books[s]["imgNight"]}" width="480" height="720" alt="" decoding="async"{" fetchpriority=high" if s == "atwill" else ""}>'
        f'<img class="c" src="{books[s]["imgMd"]}" width="480" height="720" alt="" loading="eager" decoding="async">'
        f'<span class="ref" aria-hidden="true"><img src="{books[s]["imgNight"]}" width="480" height="720" alt=""></span>'
        f'<span class="lab" aria-hidden="true">{E(books[s]["title"])}</span></button>' for s, _, _ in PAIRS)
    pairs_html = "".join(
        f'<div class="pair" data-slug="{s}"><span class="word">{E(n)}</span><p class="def">{E(meta_def(sl))} <a href="/playbook/{sl}">Read the full entry</a></p></div>' for s, n, sl in PAIRS)

    # ---- library ----
    shelves_html = ""
    for sid in [s["id"] for s in d["shelves"]] + ["bigger"]:
        cards = "".join(
            f'<li data-slug="{b["slug"]}"><a class="card" href="/{b["slug"]}" data-slug="{b["slug"]}"><span class="cv"><img src="{b["img"]}" width="{b["w"]}" height="{b["h"]}" alt="" loading="lazy" decoding="async"></span>'
            f'<b>{E(b["title"])}</b><small>{E(b["line"])}</small></a></li>' for b in order if b["shelf"] == sid)
        shelves_html += (f'<div class="shelfhead" data-shelf="{sid}"><h3>{E(shelf_name[sid])}</h3><p class="muted">{E(shelf_why[sid])}</p></div>'
                         f'<ul class="grid" id="grid-{sid}" role="list" style="--n:0">{cards}</ul>')
    def article(b):
        first = FIRST.get(b["slug"])
        go = (f'<a class="btn solid" href="{first}">Read the first entry</a>' if first else f'<a class="btn solid" href="/{b["slug"]}">Open the book</a>')
        gets = "".join(f"<li>{E(x)}</li>" for x in b["gets"]); about = "".join(f"<p>{E(x)}</p>" for x in b["about"])
        return (f'<article class="dt" data-slug="{b["slug"]}" aria-labelledby="h-{b["slug"]}"><div class="dt-cov"><img src="{b["imgLg"]}" width="760" height="{round(760 * b["h"] / b["w"])}" alt="{E(b["title"])}, cover" decoding="async"></div>'
                f'<div><p class="eyebrow l">{E(shelf_name[b["shelf"]])}</p><h3 class="l" id="h-{b["slug"]}">{E(b["title"])}</h3><p class="hook l">{E(b["hook"])}</p>'
                f'<div class="about l">{about}</div><h4 class="l">What you get</h4><ul class="l">{gets}</ul><p class="for l"><b>Best for</b> {E(b["for"])}</p>'
                f'<div class="go l">{go}<button class="btn" type="button" data-next>Next book</button><button class="btn" type="button" data-close>Back to all books</button></div></div></article>')
    articles = "".join(article(b) for b in order)
    chips = "".join(f'<button class="pill chip" type="button" data-s="{s["id"]}" aria-pressed="false">{E(s["label"])}</button>' for s in d["situations"])

    # ---- tools and lookups ----
    si = json.loads((ROOT / "content/decoder-v20/standard_index.json").read_text())
    tactics = []
    for name, v in si.items():
        slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
        if (PB / f"{slug}.html").exists():
            tactics.append([name, slug, " ".join(v.get("also_called") or [])])
    lookups = []
    labels = {x["href"].split("/playbook/")[-1]: x["label"] for x in d["lookups"] if "/playbook/" in x["href"]}
    for sl in LOOKUPS:
        lookups.append({"slug": sl, "label": labels[sl], "def": meta_def(sl)})
    pills = "".join(f'<li><button class="pill lk" type="button" data-slug="{x["slug"]}" aria-pressed="false">{E(x["label"])}</button></li>' for x in lookups)
    topic_pills = "".join(f'<li><a class="pill" href="{E(x["href"])}">{E(x["label"])}</a></li>' for x in d["lookups"] if "/topics#" in x["href"])
    meta = {"playbook": ("335 tactics", "Open the Pattern Decoder"), "shadowroot": ("18 steps", "Begin the Root")}
    tools = "".join(
        f'<a class="tool" href="/{t["slug"]}"><img src="{t["img"]}" width="{t["w"]}" height="{t["h"]}" alt="" loading="lazy" decoding="async"><span><span class="n">{meta[t["slug"]][0]}</span><h3>{E(t["title"])}</h3><p>{E(t["line"])}</p><span class="btn">{meta[t["slug"]][1]}</span></span></a>' for t in d["tools"])
    nsongs = len(json.loads((ROOT / "instruments/music/MANIFEST.json").read_text())["tracks"])
    making = "".join(f'<div><b>{E(m["title"])}</b><span class="muted">{E(m["line"])}</span></div>' for m in d["making"])
    pay = "".join(f'<a class="btn" href="{E(p["url"])}" target="_blank" rel="noopener">{E(p["name"])} {E(p["handle"])}</a>' for p in d["support"])

    # ---- the founder story, verbatim ----
    wm = Image.open(ROOT / "design/brand/wordmark-white.png").convert("RGBA"); wm = wm.crop(wm.getbbox()); wm.thumbnail((640, 640), Image.LANCZOS)
    wm.save(MEDIA / "wordmark.webp", "WEBP", quality=88, method=6)
    ab_title, ab_body = AB.blocks()
    ab_body = ab_body.replace("{WORDMARK}", AB.WORDMARK.format(w=wm.width, h=wm.height))
    ab_social = "".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener me"><b>{E(n)}</b> <span class="muted">{E(h)}</span></a></li>' for n, u, h in AB.SOCIAL)
    sig = Image.open(ROOT / "tools/brand/signature-shae-stovell.png").convert("L")
    rgba = Image.new("RGBA", sig.size, (236, 226, 207, 0)); rgba.putalpha(Image.eval(sig, lambda v: 255 - v))
    rgba = rgba.crop(rgba.getbbox()); rgba.thumbnail((440, 160)); rgba.save(MEDIA / "signature.png", optimize=True)
    ink = Image.new("RGBA", rgba.size, (58, 44, 26, 0)); ink.putalpha(rgba.getchannel("A")); ink.save(MEDIA / "signature-ink.png", optimize=True)

    faq = [("Is it really free?", "Yes. Every book is free to read and always will be. Nothing to sign up for."),
           ("Does this site track me?", "It saves nothing on your device and sets no cookies. A visit counter that uses no cookies counts how many people came."),
           ("What if someone is watching my screen?", "Press Leave now, top right, or the Esc key. This page is replaced with a search engine and does not stay in your Back button. To hide that you visited at all, use a private window."),
           ("Is the Pattern Decoder a diagnosis?", "No. It is a reading aid. It describes patterns, never people, and it shows you what would point the other way.")]
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False)

    ic = lambda p: f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
    MENU, CALM, PLAY = ic('<path d="M4 7h16M4 12h16M4 17h16"/>'), ic('<path d="M2 12c3-5 7-5 10 0s7 5 10 0"/>'), ic('<path d="M7 4.5v15l12-7.5z"/>')
    EXIT = ic('<path d="M10 4H5v16h5M15 8l4 4-4 4M19 12H9"/>')
    nav = [("books", "Books"), ("tools", "Tools"), ("workshop", "Workshop"), ("music", "Music"), ("about", "About"), ("help", "Get help")]
    navh = "".join(f'<a href="#{k}">{t}</a>' for k, t in nav)
    menuh = "".join(f'<li><a href="#{k}">{t}</a></li>' for k, t in nav + [("sources", "Sources"), ("support", "Support the work")])
    client = {"title": "Noble Father Creations", "books": [{"slug": b["slug"], "title": b["title"], "q": " ".join([b["title"], b["line"], b["hook"], b["for"], *b["about"], *b["gets"], shelf_name[b["shelf"]]])} for b in d["books"]],
              "situations": d["situations"], "tactics": tactics, "lookups": lookups}

    body = f"""<a class="skip" href="#main">Skip to the books</a>
<header class="top"><div class="row"><a class="brand" href="/" aria-label="Noble Father Creations, home">Noble Father</a>
<nav class="nav" aria-label="Sections">{navh}</nav>
<button class="ico" id="calm" type="button" aria-pressed="false" aria-label="Calm mode: stop all movement and sound">{CALM}<span class="w">Calm</span></button>
<button class="ico" id="med" data-med type="button" aria-pressed="false" aria-label="Guided meditation, about ten minutes">{PLAY}<span class="w">Meditate</span></button>
<a class="ico leave" href="https://google.com" data-leave aria-label="Leave now. You can also press Escape.">{EXIT}<span class="w">Leave now</span></a>
<button class="ico menu-btn" id="menu-btn" type="button" aria-haspopup="dialog" aria-expanded="false" aria-label="Open the menu">{MENU}<span class="w">Menu</span></button>
</div><div class="progress" aria-hidden="true"><i></i></div></header>
<dialog id="menu" aria-label="Menu"><div class="mh"><h2>Menu</h2><button class="ico" type="button" data-close aria-label="Close the menu">Close</button></div><ul>{menuh}</ul>
<div class="sub"><button class="btn" type="button" data-med>Guided meditation</button></div></dialog>

<main id="main">
<section class="hero" id="welcome" aria-label="Welcome"><div class="room" aria-hidden="true"><div class="cone"></div><div class="pool"></div><div class="vig"></div><div class="grain"></div></div>
<div class="wrap hero-in"><div class="words" aria-live="off">{pairs_html}</div>
<div class="hero-copy"><p class="value">Free books and tools that name what is being done to you, in plain words.</p></div>
<div class="shelf"><div class="plank" aria-hidden="true"></div>{hero_books}</div>
<div class="hero-act"><div class="acts"><a class="btn solid" href="#books">Start here</a><button class="quiet" type="button" data-med>A quiet minute</button></div>
<button class="rot" id="rot" type="button" aria-pressed="false"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 2h4v12H3zM9 2h4v12H9z"/></svg><span class="rl">Pause the shelf</span></button></div></div></section>

<section class="sec" id="books" aria-labelledby="books-h"><div class="wrap">
<header class="sec-head rv"><p class="eyebrow">The Library</p><h2 id="books-h">Fourteen free books. Start with what is happening.</h2></header>
<p class="ask" id="ask">What's happening?</p><div class="chips" role="group" aria-labelledby="ask">{chips}</div><p class="note" id="note" role="status"></p>
<div class="find"><label class="vh" for="q">Search the books and patterns</label><input id="q" type="search" inputmode="search" enterkeyhint="search" autocomplete="off" spellcheck="false" placeholder="Search: try gas, money, festival"><button class="btn" id="clear" type="button">Show all 14 books</button></div>
<div class="hits" id="hits"></div><p class="vh" id="status" role="status"></p>
<div id="grid">{shelves_html}</div>
<p class="empty" id="empty" hidden>No book matches that. Try another word, or press Show all 14 books.</p>
</div></section>

<section class="sec alt" id="tools" aria-labelledby="tools-h"><div class="wrap">
<header class="sec-head rv"><p class="eyebrow">Free tools</p><h2 id="tools-h">When you need a name for something, or a few quiet minutes.</h2></header>
<div class="twin rv">{tools}</div>
<div class="lookup"><h3>Look up a pattern</h3><p class="muted">What it looks like, what it isn't, and a safe next step, in plain words.</p>
<ul class="lookups">{pills}{topic_pills}</ul><div class="lk-box" id="lk-box" role="status" aria-live="polite"></div></div>
</div></section>

<section class="sec" id="workshop" aria-labelledby="wk-h"><div class="wrap two">
<div class="rv"><p class="eyebrow">The Workshop</p><h2 id="wk-h" style="font-size:clamp(2rem,1.4rem + 3vw,3.75rem);margin:12px 0 18px">Made by hand, with something inside.</h2>
<p class="muted" style="max-width:46ch">Wax seals and resin figures that carry a song, a message or a memory. A phone touches it and it plays. The pendants have their own page.</p>
<p style="margin-top:24px"><a class="btn solid" href="/portals">See the pendants</a></p></div>
<div class="making rv">{making}<a class="cardlink" href="{E(d["guide"]["url"])}"><img src="{guide_img}" width="640" height="632" alt="" loading="lazy" decoding="async"><span><b>{E(d["guide"]["title"])}</b><span class="muted">{E(d["guide"]["line"])}</span></span></a></div>
</div></section>

<section class="sec alt" id="music" aria-labelledby="mu-h"><div class="wrap two"><div class="rv"><p class="eyebrow">The Listening Room</p><h2 id="mu-h" style="font-size:clamp(2rem,1.4rem + 3vw,3.75rem);margin:12px 0 18px">{nsongs} songs, written and produced by Shae.</h2>
<p class="muted" style="max-width:46ch">Call-outs, love songs, festival anthems. Press play and keep reading.</p></div><p class="rv"><a class="btn solid" href="/music">Open the Listening Room</a></p></div></section>

<section class="sec" id="sources" aria-labelledby="so-h"><div class="wrap so"><a href="/sources" class="rv"><img src="{so}" width="{sw}" height="{sh}" alt="Sources: the master list. A faceless figure in a fedora reads a glowing book in a vast library." loading="lazy" decoding="async"></a>
<div class="rv"><p class="eyebrow">Sources</p><h2 id="so-h" style="font-size:clamp(2rem,1.4rem + 3vw,3.75rem);margin:12px 0 18px">Check our work.</h2><p class="muted" style="max-width:46ch">Every tactic and pattern names its source. The whole list is open.</p><p style="margin-top:24px"><a class="btn" href="/sources">Open the master list</a></p></div></div></section>

<section class="about alt" id="about" aria-labelledby="about-h"><article class="ab"><p class="eyebrow">Who made this</p><h2 id="about-h">{E(ab_title)}</h2>
<div class="ab-body">{ab_body}</div><nav class="ab-social" aria-label="Shae Stovell elsewhere"><ul>{ab_social}</ul></nav>
<p style="margin-top:20px"><a href="/about">This story on its own page</a></p></article></section>

<section class="sec" id="support" aria-labelledby="sup-h"><div class="wrap sup"><div><h2 id="sup-h" style="font-size:clamp(1.75rem,1.3rem + 2vw,2.75rem)">Every book is free, and always will be.</h2>
<p class="muted" style="max-width:54ch;margin-top:12px">If one found you at the right moment, you can leave something in the hat. Pay what you like, or nothing at all. It keeps the next one free for the next person.</p></div><div class="pay">{pay}</div>
<details class="fb" id="feedback"><summary><h2>Send me a note</h2></summary><p class="muted" style="margin-top:12px;max-width:54ch">For feedback, corrections, or to tell me something helped. What you type here is sent to me by email and kept by the site host.</p>
<form class="fb-form" name="feedback" method="POST" data-netlify="true" netlify-honeypot="bot-field"><input type="hidden" name="form-name" value="feedback">
<p class="vh" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<div><label for="fb-m">Your message</label><textarea id="fb-m" name="message" rows="6" required></textarea></div>
<div><label for="fb-e">Your email (only if you want a reply)</label><input id="fb-e" type="email" name="email" autocomplete="email" inputmode="email"></div>
<button class="btn solid" type="submit">Send</button></form><p class="muted" style="margin-top:12px">Or email <a href="mailto:{AB.EMAIL}">{AB.EMAIL}</a>.</p></details></div></section>

<section class="sec alt faq" aria-labelledby="faq-h"><div class="wrap" style="max-width:820px"><h2 id="faq-h" style="font-size:clamp(1.75rem,1.3rem + 2vw,2.75rem);margin-bottom:12px">Questions people ask</h2>{faq_html}</div></section>

<section class="help" id="help" aria-labelledby="help-h"><div class="wrap"><h2 id="help-h">If you need help now</h2>
<ul><li><a href="tel:911"><b>911</b>Danger right now</a></li><li><a href="tel:988"><b>988</b>Crisis line, call or text</a></li><li><a href="tel:18007997233"><b>1-800-799-7233</b>National Domestic Violence Hotline</a></li><li><a href="sms:88788?body=START"><b>Text START to 88788</b>Domestic violence hotline by text</a></li></ul>
<p class="nt">Outside the US, use your local emergency number. Leave now, top right, closes this page at once.</p></div></section>
</main>
<footer><div><h2>Noble Father Creations</h2><p class="muted">Books, tools and handmade pieces by</p><img class="sig" src="/media/v18/signature.png" width="220" height="64" alt="Shae Stovell" loading="lazy"></div>
<div><h2>Books</h2><ul><li><a href="#books">The Library</a></li><li><a href="/topics">Topics A to Z</a></li><li><a href="/sources">Sources</a></li></ul></div>
<div><h2>Tools and music</h2><ul><li><a href="/playbook">The Pattern Decoder</a></li><li><a href="/shadowroot">The Root</a></li><li><a href="/music">The Listening Room</a></li></ul></div>
<div><h2>Workshop</h2><ul><li><a href="/portals">The pendants</a></li><li><a href="/nfc/">NFC guide</a></li><li><a href="{E(d["tiktok"])}" target="_blank" rel="noopener">TikTok</a></li><li><a href="#support">Support the work</a></li></ul></div>
<div><h2>The maker</h2><ul><li><a href="/about">Who made this</a></li><li><a href="{E(AB.INSTAGRAM)}" target="_blank" rel="noopener me">Instagram</a></li><li><a href="{E(AB.THREADS)}" target="_blank" rel="noopener me">Threads</a></li></ul></div>
<p class="legal">Every book is free to share under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>: credit the author, no selling, no changes.</p></footer>
<p class="vh" id="live" role="status"></p>"""

    text = re.sub(r"<[^>]+>", " ", body) + json.dumps(client, ensure_ascii=False) + " Close Pause Play"
    fontcss = fonts(html.unescape(text))
    code = (V23 / "home.js").read_text()
    JSD = HUB / "h"; JSD.mkdir(exist_ok=True)
    fn = f"home-{hashlib.sha256(code.encode()).hexdigest()[:10]}.js"; (JSD / fn).write_text(code)
    for old in JSD.glob("*.js"):
        if old.name != fn: old.unlink()
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#06070b"><meta name="color-scheme" content="dark light">
<title>Noble Father Creations</title>
<meta name="description" content="Free books and tools by Shae Stovell.">
{(SRC / "favicon.html").read_text()}
<link rel="preload" href="/f/newsreader-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/f/bricolage-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{books["atwill"]["imgNight"]}" as="image" fetchpriority="high">
<style>{fontcss}{(V23 / "home.css").read_text()}</style>
</head><body>
{body}
<dialog id="bk" aria-label="About this book"><button class="ico x" type="button" data-close aria-label="Close">Close</button>{articles}</dialog>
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
