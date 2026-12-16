#!/usr/bin/env python3
"""Homepage v22 (owner, 2026-12-16): rebuilt from the ground up. Styles and script live in design/hub-v22/; data, images and the Catalogue drawer still come from design/hub-v18/.

Sources (edit these, never the output):
  design/hub-v18/data.json   books, shelves, situations, tools, songs, Portals, links
  design/hub-v22/base.css + library.css    styles
  design/hub-v22/home.js     behaviour (no libraries)
  design/hub-v18/img/        Portals photos, the NFC guide picture
  content/covers/signed/     the book covers (signature versions)
Output: hub/catalogue-redesign.html, hub/media/v18/*.webp, hub/f/*.woff2

Full chain (sites.json hub.buildCommand):
  build_home.py && build_site.py && visit-counter.py hub/catalogue-redesign.html hub/topics.html
"""
import html, json, re, subprocess, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "design/hub-v18"
V22 = ROOT / "design/hub-v22"
HUB = ROOT / "hub"
MEDIA = HUB / "media/v18"
FONTS = HUB / "f"
E = lambda s: html.escape(str(s), quote=True)


# the sitewide seal + Catalogue drawer (the same component the books carry; list from scripts/nf-catalogue.py)
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("nf_catalogue", ROOT / "scripts/nf-catalogue.py"); CAT = _ilu.module_from_spec(_spec); _spec.loader.exec_module(CAT)

def chrome_parts():
    css = (SRC / "chrome/nf-chrome.css").read_text()
    css = css.replace("--nf-display:'Fraunces',Georgia,'Times New Roman',serif;", "--nf-display:'Gloock',Georgia,serif;")
    css = css.replace("--nf-mono:'Space Mono','IBM Plex Mono',ui-monospace,'SFMono-Regular',monospace;", "--nf-mono:'Public Sans',system-ui,sans-serif;")
    assert "Fraunces" not in css and "Space Mono" not in css, "chrome fonts not swapped"
    js = (SRC / "chrome/nf-chrome.js").read_text()
    # the homepage binds Escape (twice) to Leave now: closing the Catalogue with Escape must not also count toward leaving
    old = "if(e.key==='Escape'&&root.classList.contains('nf-open')){shut();return}"
    assert js.count(old) == 1
    js = js.replace(old, "if(e.key==='Escape'&&root.classList.contains('nf-open')){e.preventDefault();e.stopImmediatePropagation();shut();return}")
    # run the drawer's keys in the capture phase so they are handled before the page's own Escape/Tab handlers
    old_end = "    }\n  });\n  // bookmark ribbon"
    assert js.count(old_end) == 1, "keydown tail"
    js = js.replace(old_end, "    }\n  },true);\n  // bookmark ribbon")
    return css, js

SETTINGS_BTNS = '<button class="ico sw" id="calm-btn" type="button" aria-label="Calm mode" aria-pressed="false" title="Calm mode: no motion, no sound, fewer decorations, one next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg><span class="ico-w">Calm</span></button>'

ONPAGE = [("#welcome", "Welcome"), ("#books", "The Library"), ("#tools", "Free tools"), ("/playbook", "The Pattern Decoder"), ("/shadowroot", "The Root"),
          ("#workshop", "The Workshop"), ("/music", "The Listening Room"), ("#about", "Who made this"), ("#support", "Support the work"), ("#help", "Get help now")]

def chrome_html(hide=()):
    """hide: catalogue slugs left off the homepage (data.json music.hidden hides "music": its on-page row and its Catalogue row)."""
    rows = list(ONPAGE)
    onpage = "".join(f'<li class="nf-row"><a href="{h}"><span class="nf-dot" aria-hidden="true"></span><span class="nf-num">{i:02d}</span><span class="nf-vol">{t}</span></a></li>' for i, (h, t) in enumerate(rows))
    return ('<div id="nf-chrome" class="nf-chrome" data-nf-page="home"><div class="nf-veil" aria-hidden="true"></div>'
            '<button class="nf-seal" type="button" aria-expanded="false" aria-controls="nf-panel" aria-label="NF, open the Catalogue — Noble Father Creations"><span class="nf-seal-mark" aria-hidden="true">NF</span></button>'
            '<span class="nf-hint" aria-hidden="true">The seal opens the whole site</span>'
            '<div class="nf-scrim" aria-hidden="true"></div>'
            '<nav class="nf-panel" id="nf-panel" aria-label="The Catalogue" aria-hidden="true"><div class="nf-panel-head"><div><div class="nf-eyebrow">Noble Father Creations</div><h2 class="nf-panel-title">The Catalogue</h2></div>'
            '<button class="nf-close" type="button" aria-label="Close the Catalogue">&#10005;</button></div>'
            '<div class="nf-settings-wrap"><p class="nf-eyebrow" style="padding:14px 26px 0">This visit</p><div class="nf-settings" role="group" aria-label="Page settings">' + SETTINGS_BTNS + '</div></div>'
            f'<div class="nf-onpage"><p class="nf-eyebrow" style="padding:14px 26px 0">On this page</p><ul class="nf-toc nf-toc-page">{onpage}</ul></div>'
            '<p class="nf-eyebrow" style="padding:14px 26px 0">Every book and page</p>'
            + CAT.toc("home", hide) + f'<div class="nf-panel-foot">{CAT.foot(hide)}</div></nav></div>')

sys.path.insert(0, str(Path(__file__).resolve().parent))
import about_content as AB   # the owner's bio, content/about.md
from seo_common import HELP_LINE   # owner, round 4 (13 Dec 2026): one small crisis line at the foot of the homepage

MUSIC = json.loads((ROOT / "instruments/music/MANIFEST.json").read_text())

ROOTS_SVG = '<svg class="roots" viewBox="0 0 200 120" aria-hidden="true"><path d="M100 0 C100 30 96 48 84 66 S60 96 40 118"/><path d="M100 0 C102 34 110 52 124 70 S150 98 168 116"/><path d="M98 26 C86 40 70 46 52 50"/><path d="M103 40 C118 52 134 56 152 58"/><path d="M90 62 C84 80 86 98 92 116"/><path d="M118 66 C124 84 122 100 116 118"/></svg>'

def webp(src, name, width, quality=80):
    """Resize to a width and save as WebP under /media/v18; returns (url, w, h)."""
    MEDIA.mkdir(parents=True, exist_ok=True)
    out = MEDIA / f"{name}-{width}.webp"
    im = Image.open(src).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    if not out.exists() or out.stat().st_mtime < Path(src).stat().st_mtime:
        im.save(out, "WEBP", quality=quality, method=6)
    return f"/media/v18/{out.name}", im.width, im.height


def sources_cover():
    """The Sources book cover (the owner's artwork, 2:3) as the link to /sources."""
    u480, w4, h4 = webp(ROOT / "design/hub-v18/sources-cover.png", "sources", 480, 84)
    u760, w7, h7 = webp(ROOT / "design/hub-v18/sources-cover.png", "sources", 760, 84)
    return (f'<a class="so-cover" href="/sources"><img src="{u760}" srcset="{u480} 480w, {u760} 760w" sizes="(min-width:900px) 380px, 44vw" width="{w7}" height="{h7}" '
            'alt="Sources: the master list. A faceless figure in a fedora reads a glowing book in a vast library." loading="lazy" decoding="async"></a>')

def subset_fonts(text):
    """Subset the two families to the characters the page uses."""
    FONTS.mkdir(exist_ok=True)
    chars = "".join(sorted(set(text + " .,;:!?'\"“”‘’—–-()&/0123456789$@%+…")))
    jobs = [("tools/fonts/gloock/Gloock-Regular.ttf", "gloock-400-normal.woff2"),
            ("tools/fonts/public-sans/PublicSans[wght].ttf", "public-sans-100-900-normal.woff2"),
            ("tools/fonts/bodonimoda/BodoniModa[opsz,wght].ttf", "bodoni-var-normal.woff2"),
            ("tools/fonts/bodonimoda/BodoniModa-Italic[opsz,wght].ttf", "bodoni-var-italic.woff2")]
    for src, out in jobs:
        subprocess.run([sys.executable, "-m", "fontTools.subset", str(ROOT / src), f"--text={chars}",
                        "--flavor=woff2", f"--output-file={FONTS / out}", "--layout-features=kern,liga,calt,onum,pnum,tnum"],
                       check=True)
    return ("@font-face{font-family:'Gloock';font-style:normal;font-weight:400;font-display:swap;src:url(/f/gloock-400-normal.woff2) format('woff2')}"
            "@font-face{font-family:'Public Sans';font-style:normal;font-weight:100 900;font-display:swap;src:url(/f/public-sans-100-900-normal.woff2) format('woff2')}"
            "@font-face{font-family:'Bodoni Moda';font-style:normal;font-weight:400 900;font-display:swap;src:url(/f/bodoni-var-normal.woff2) format('woff2')}"
            "@font-face{font-family:'Bodoni Moda';font-style:italic;font-weight:400 900;font-display:swap;src:url(/f/bodoni-var-italic.woff2) format('woff2')}")


ICONS = {
    # a wax seal: scalloped rim, pressed monogram
    "seal": '<svg class="mk-ico" viewBox="0 0 64 64" aria-hidden="true"><path fill="currentColor" opacity=".9" d="M32 4l4.6 3.4 5.6-.9 2.6 5 5.3 2-.3 5.7 3.9 4.1-2.4 5.2 2.4 5.2-3.9 4.1.3 5.7-5.3 2-2.6 5-5.6-.9L32 60l-4.6-3.4-5.6.9-2.6-5-5.3-2 .3-5.7-3.9-4.1 2.4-5.2-2.4-5.2 3.9-4.1-.3-5.7 5.3-2 2.6-5 5.6.9z"/><circle cx="32" cy="32" r="16" fill="none" stroke="#07090a" stroke-width="2" opacity=".55"/><path d="M25 40V24l14 16V24" fill="none" stroke="#07090a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity=".7"/></svg>',
    # a casting: a pour into a mould, a figure rising
    "cast": '<svg class="mk-ico" viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14 8h18l-4 8H18z"/><path d="M23 16v10"/><path d="M10 30h44v22a4 4 0 0 1-4 4H14a4 4 0 0 1-4-4z"/><path d="M26 56V44a6 6 0 0 1 12 0v12"/><circle cx="32" cy="38" r="0.5" fill="currentColor"/><path d="M23 26c0 2 1 3 0 4"/></svg>',
}
PLAY = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1l10 6-10 6z"/></svg>'
PAUSE = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1h3v12H3zM8 1h3v12H8z"/></svg>'
KNOB = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M7 5l-4 5 4 5M13 5l4 5-4 5"/></svg>'


def main():
    d = json.loads((SRC / "data.json").read_text())

    # images
    for b in d["books"]:
        folder = "original" if b.get("src") == "original" else "signed"
        src = ROOT / "content/covers" / folder / b["cover"]
        b["img"], b["w"], b["h"] = webp(src, b["slug"], 340, 72)
        b["imgLg"] = webp(src, b["slug"], 760)[0]
    for t in d["tools"]:
        t["img"], t["w"], t["h"] = webp(ROOT / "content/covers/signed" / t["cover"], t["slug"], 360, 72)
    # the navigator's wax seal (Artlist render, cut out with its alpha kept): 168px = 3x the 56px button
    sw = Image.open(SRC / "img/seal-wax.png").convert("RGBA").resize((168, 168), Image.LANCZOS)
    sw.save(MEDIA / "seal-wax-168.webp", "WEBP", quality=86, method=6)
    nfcpos = webp(SRC / "img" / "nfc-reading-position.jpg", "nfc-reading-position", 640, 78)[0]
    d["guide"]["src"] = webp(SRC / "img" / d["guide"]["img"], "nfc-guide", 640)[0]
    books = {b["slug"]: b for b in d["books"]}
    fmt = lambda s: f"{s // 60}:{s % 60:02d}"

    shelf_name = {sh["id"]: sh["name"] for sh in d["shelves"]}; shelf_name["bigger"] = d["bigger"]["name"]
    order = [b for sh in d["shelves"] for b in d["books"] if b["shelf"] == sh["id"]] + [b for b in d["books"] if b["shelf"] == "bigger"]
    assert len(order) == len(d["books"]), "a book is on no shelf"

    def reel_li(b, eager=False):
        return (f'<li data-shelf="{b["shelf"]}" data-slug="{b["slug"]}" data-q="{E(" ".join([b["title"], b["line"], b["hook"], b["for"], *b["about"], *b["gets"], shelf_name[b["shelf"]]]).lower())}"><a class="bk" href="/{b["slug"]}" aria-expanded="false" aria-controls="detail"><span class="cov" style="aspect-ratio:{b["w"]}/{b["h"]}"><img src="{b["img"]}" width="{b["w"]}" height="{b["h"]}" '
                f'alt="" loading="{"eager" if eager else "lazy"}" decoding="async" draggable="false"><span class="glint" aria-hidden="true"></span></span><b>{E(b["title"])}</b><small>{E(b["line"])}</small></a></li>')

    def detail_article(b):
        gets = "".join(f"<li>{E(x)}</li>" for x in b["gets"])
        about = "".join(f"<p>{E(x)}</p>" for x in b["about"])
        return (f'<article class="dt" id="dt-{b["slug"]}" data-slug="{b["slug"]}" aria-labelledby="dt-{b["slug"]}-h" hidden>'
                f'<div class="dt-cov"><span class="dt-gloss" aria-hidden="true"></span><img src="{b["imgLg"]}" width="760" height="{round(760 * b["h"] / b["w"])}" alt="{E(b["title"])}, cover" loading="lazy" decoding="async"></div>'
                f'<div class="dt-head"><p class="dt-eyebrow">{E(shelf_name[b["shelf"]])}</p><h3 id="dt-{b["slug"]}-h">{E(b["title"])}</h3><p class="dt-hook">{E(b["hook"])}</p></div>'
                f'<div class="dt-main"><div class="dt-about">{about}</div><h4 class="dt-k">What you get</h4><ul class="dt-gets">{gets}</ul>'
                f'<p class="dt-for"><b>Best for</b> {E(b["for"])}</p>'
                f'<div class="dt-act"><a class="btn dt-go" href="/{b["slug"]}">Start reading, free</a><button class="dt-next" type="button">Next book</button><button class="dt-x" type="button">Back to all books</button></div></div></article>')

    reel = "".join(reel_li(b, eager=i < 4) for i, b in enumerate(order))
    details = "".join(detail_article(b) for b in order)
    cnt = lambda sid: sum(1 for b in d["books"] if b["shelf"] == sid)
    catbtns = "".join(f'<button class="cat" type="button" data-cat="{sh["id"]}" aria-pressed="false">{E(sh["name"])}<i>{cnt(sh["id"])}</i></button>' for sh in d["shelves"]) + f'<button class="cat" type="button" data-cat="bigger" aria-pressed="false">The bigger picture<i>{cnt("bigger")}</i></button>'
    anchors = "".join(f'<span class="anchor" id="shelf-{sh["id"]}"></span>' for sh in d["shelves"]) + '<span class="anchor" id="door"></span>'
    NBOOKS = len(order)
    chips = "".join(f'<button class="chip" type="button" data-s="{s["id"]}" aria-pressed="false">{E(s["label"])}</button>' for s in d["situations"])
    # ---- v22 (owner, 16 Dec 2026): the page rebuilt from the ground up ----
    # real pendant photographs: daylight and in the dark (480px wide keeps them light)
    for p in d["portals"]:
        p["dayImg"] = webp(SRC / "img" / p["day"], f"pend-{p['set']}-day", 480, 62)[0]
        p["nightImg"] = webp(SRC / "img" / p["night"], f"pend-{p['set']}-glow", 480, 62)[0]
    pend = d["portals"]
    lookups = "".join(f'<li><a href="{E(x["href"])}">{E(x["label"])}</a></li>' for x in d["lookups"])
    chips = "".join(f'<button class="chip" type="button" data-s="{s["id"]}" aria-pressed="false">{E(s["label"])}</button>' for s in d["situations"])
    tool_html = lambda t: (f'<a class="tool tool-{t["slug"]}" href="/{t["slug"]}"><span class="tool-art"><img src="{t["img"]}" width="{t["w"]}" height="{t["h"]}" alt="" loading="lazy" decoding="async"></span>'
                           f'<span class="tool-t"><span class="tag">{E(t["tag"])}</span><h3>{E(t["title"])}</h3><p>{E(t["line"])}</p><span class="btn">{E(t["cta"])}</span></span></a>')
    tmeta = {"playbook": ("335 tactics", "Open the Pattern Decoder"), "shadowroot": ("18 steps", "Begin the Root")}
    for t in d["tools"]:
        t["tag"], t["cta"] = tmeta[t["slug"]]
    tools = "".join(tool_html(t) for t in d["tools"])
    pendants = "".join(
        f'<li><button class="pend" type="button" aria-pressed="false" aria-label="{E(p["name"])} pendant. Press to see it glow in the dark."><span class="pend-ph">'
        f'<img class="day" src="{p["dayImg"]}" width="480" height="600" alt="{E(p["name"])} pendant in daylight" loading="lazy" decoding="async">'
        f'<img class="glow" src="{p["nightImg"]}" width="480" height="600" alt="" loading="lazy" decoding="async"></span>'
        f'<span class="pend-n">{E(p["name"])}</span><span class="pend-s" aria-hidden="true">Press to glow</span></button></li>' for p in pend[:6])
    hp = pend[0]
    making = "".join(f'<div class="mk">{ICONS[m["icon"]]}<span><b>{E(m["title"])}</b><small>{E(m["line"])}</small></span></div>' for m in d["making"])
    g = d["guide"]
    pay = "".join(f'<a class="btn" href="{E(p["url"])}" target="_blank" rel="noopener">{E(p["name"])} {E(p["handle"])}</a>' for p in d["support"])
    fan = "".join(f'<li><img src="{books[s]["img"]}" width="{books[s]["w"]}" height="{books[s]["h"]}" alt="{E(books[s]["title"])}, cover" decoding="async"{" fetchpriority=high" if i == 1 else ""}></li>' for i, s in enumerate(("silence", "longafter", "atwill")))
    # Who made this: the owner's full bio (content/about.md); the same text is the /about page (build_site.py)
    wm = Image.open(ROOT / "design/brand/wordmark-white.png").convert("RGBA"); wm = wm.crop(wm.getbbox()); wm.thumbnail((640, 640), Image.LANCZOS)
    MEDIA.mkdir(parents=True, exist_ok=True); wm.save(MEDIA / "wordmark.webp", "WEBP", quality=88, method=6)
    ab_title, ab_body = AB.blocks()
    ab_body = ab_body.replace("{WORDMARK}", AB.WORDMARK.format(w=wm.width, h=wm.height))
    ab_social = "".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener me"><b>{E(n)}</b> <span>{E(h)}</span></a></li>' for n, u, h in AB.SOCIAL)
    _cut = [m.end() for m in re.finditer(r"</p>", ab_body)][2]
    ab_body = ab_body[:_cut] + '<details class="ab-more" id="about-more"><summary><span>Read the whole story</span></summary>' + ab_body[_cut:] + '</details>'
    about = (f'<section class="about" id="about" aria-labelledby="about-title" data-night="1"><div class="wrap"><article class="ab-col">'
             f'<p class="ab-eyebrow">Who made this</p><h2 id="about-title">{E(ab_title)}</h2><div class="ab-body">{ab_body}</div>'
             f'<nav class="ab-social" aria-label="Shae Stovell elsewhere"><ul>{ab_social}</ul></nav>'
             f'<p class="ab-perma"><a href="/about">This story on its own page</a></p></article></div></section>')

    client = {"books": [{k: b[k] for k in ("slug", "title", "line", "img", "imgLg", "w", "h")} for b in d["books"]],
              "tools": [{k: t[k] for k in ("slug", "title", "line", "img")} for t in d["tools"]],
              "situations": d["situations"]}
    # feedback box (owner, 13 Dec 2026): Netlify Forms on this same site, plain HTML POST, works without JS
    feedback = f"""<section class="feedback" id="feedback" aria-labelledby="feedback-title" data-night="1"><div class="wrap">
<details class="fb-more" id="feedback-more"><summary><h2 id="feedback-title">Send me a note</h2></summary>
<p class="fb-why">For feedback, corrections, or to tell me something helped. What you type here is sent to me by email and kept by the site host.</p>
<form class="fb-form" name="feedback" method="POST" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="feedback">
<p class="vh" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<div><label for="fb-message">Your message</label><textarea id="fb-message" name="message" rows="6" required></textarea></div>
<div><label for="fb-email">Your email (only if you want a reply)</label><input id="fb-email" type="email" name="email" autocomplete="email" inputmode="email"></div>
<button class="btn" type="submit">Send</button>
</form>
<p class="fb-contact">Or email <a href="mailto:{AB.EMAIL}">{AB.EMAIL}</a>.</p></details>
</div></section>"""
    nav = [("books", "#books", "Books"), ("tools", "#tools", "Tools"), ("workshop", "#workshop", "Workshop"), ("music", "/music", "Music"), ("about", "#about", "About"), ("help", "#help", "Get help")]
    navhtml = "".join(f'<a href="{h}" data-nav="{k}">{t}</a>' for k, h, t in nav)
    nsongs = len(MUSIC["tracks"])
    ic = lambda p: f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
    ICO_MENU, ICO_CALM, ICO_PLAY = ic('<path d="M4 7h16M4 12h16M4 17h16"/>'), ic('<path d="M2 12c3-5 7-5 10 0s7 5 10 0"/>'), ic('<path class="mi-play" d="M7 4.5v15l12-7.5z"/><g class="mi-pause"><path d="M8 5v14M16 5v14"/></g>')
    body = f"""<a class="skip" href="#main">Skip to the books</a>
<header class="top"><div class="wrap">
<a class="brand" href="/" aria-label="Noble Father Creations, home">Noble Father</a>
<nav class="nav" aria-label="Sections">{navhtml}</nav>
<div class="top-actions">
<button class="ico" id="calm-top" type="button" aria-pressed="false" aria-label="Calm mode: stop all movement and sound" title="Calm mode: stops all movement and sound">{ICO_CALM}<span class="ico-w">Calm</span></button>
<button class="ico" id="med-top" type="button" aria-pressed="false" aria-label="Play the guided meditation, about ten minutes" title="Guided meditation (plays only when you press it)">{ICO_PLAY}<span class="ico-w">Meditate</span></button>
<a class="ico leave" href="https://google.com" data-leave aria-label="Leave now" title="Leave this site now (or press Esc)"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="m16 17 5-5-5-5"/><path d="M21 12H9"/></svg><span class="ico-w">Leave now</span></a>
<button class="ico menu-top" id="menu-top" type="button" aria-label="Open the menu" aria-haspopup="dialog">{ICO_MENU}<span class="ico-w">Menu</span></button>
</div><span class="progress" aria-hidden="true"><i></i></span></div></header>

<main id="main">
<section class="hero" id="welcome" aria-labelledby="welcome-title"><div class="wrap hero-grid">
<div class="hero-copy">
<p class="eyebrow">Shae Stovell · Noble Father Creations</p>
<h1 id="welcome-title">Free books for the moment you start to <em>wonder.</em></h1>
<p class="lede">Plain-spoken guides to manipulation and control, a decoder that names 335 tactics, and hand-poured pendants that glow in the dark. Everything to read is free. Nothing to sign up for.</p>
<p class="cta"><a class="btn solid" href="#books">Start here</a><a class="btn" href="#workshop">See the pendants</a></p>
<div class="med" id="med" role="group" aria-labelledby="med-k"><p class="med-s"><b id="med-k">Guided meditation, about ten minutes.</b> Press play, then read and scroll while a calm voice guides you.</p>
<button class="med-go" id="med-go" type="button" aria-pressed="false" aria-label="Play the guided meditation, about ten minutes">{ICO_PLAY}<span class="med-l">Click here</span></button><span class="med-bar" aria-hidden="true"><i></i></span></div>
</div>
<div class="hero-art">
<button class="pend pend-hero" id="hero-pend" type="button" aria-pressed="false" aria-label="{E(hp["name"])} pendant. Press to see it glow in the dark."><span class="pend-ph"><img class="day" src="{hp["dayImg"]}" width="480" height="600" alt="{E(hp["name"])} pendant in daylight" fetchpriority="high" decoding="async"><img class="glow" src="{hp["nightImg"]}" width="480" height="600" alt="" decoding="async"></span><span class="pend-s" aria-hidden="true">Press to glow</span></button>
<ul class="fan" aria-label="Three of the books">{fan}</ul>
</div></div></section>

<section class="sec" id="books" data-nav="books"><div class="wrap">
<header class="sec-head"><p class="eyebrow">The Library</p><h2>Fourteen free books. Start with what is happening.</h2></header>
<div class="triage"><p class="ask" id="ask">What's happening?</p><div class="chips" role="group" aria-labelledby="ask">{chips}</div><p class="triage-note" id="triage-note" role="status"></p></div>
<div class="lib-bar"><div class="seg" id="cat-strip" role="group" aria-label="Show books by shelf"><span class="seg-pill" aria-hidden="true"></span><button class="cat" type="button" data-cat="all" aria-pressed="true">All<i>{NBOOKS}</i></button>{catbtns}</div>
<div class="lib-find"><label class="vh" for="lib-q">Search the books</label><input class="lib-q" id="lib-q" type="search" inputmode="search" enterkeyhint="search" autocomplete="off" placeholder="Search: try gaslighting, money, festival" spellcheck="false"></div></div>
<p class="vh" id="lib-status" role="status"></p>
<div class="reel" id="reel"><button class="reel-nav prev" type="button" aria-label="Previous books" disabled><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
<ul class="reel-track" id="reel-track" role="list" aria-label="Every book in the library. Choose one to read about it.">{reel}</ul>
<button class="reel-nav next" type="button" aria-label="Next books"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div>
<div class="reel-meta"><span class="reel-prog" aria-hidden="true"><i></i></span><span class="reel-hint" id="reel-count">{NBOOKS} books. Swipe, drag or use the arrows. Choose one to read about it.</span></div>
<div class="detail" id="detail" role="dialog" aria-modal="false" aria-label="About this book" aria-hidden="true" inert><div class="dt-wrap">{details}</div></div>
<p class="empty" id="lib-empty" hidden>No book matches that. <button class="linkbtn" id="lib-clear" type="button">Show all {NBOOKS} books</button></p>
</div></section>

<section class="sec tools-sec" id="tools" data-nav="tools"><div class="wrap">
<header class="sec-head"><p class="eyebrow">Free tools</p><h2>For when you need a name for something, or a few quiet minutes.</h2></header>
<div class="tools">{tools}</div>
<div class="lookup" id="lookup"><h3>Look up a pattern</h3><p class="muted">What each one looks like, what it isn't, and a safe next step, in plain words.</p><ul class="lookups">{lookups}</ul><p class="lookup-more"><a href="/playbook">All 335 tactics in the Pattern Decoder</a><a href="/topics">Every topic, A to Z</a></p></div></div></section>

<section class="sec workshop" id="workshop" data-nav="workshop" data-night="1"><div class="wrap">
<header class="sec-head"><p class="eyebrow">The Workshop</p><h2>Worn in the light. <span class="glowline">Alive in the dark.</span></h2>
<p class="muted">Hand-poured resin pendants with a strontium glow, and a chip inside that plays a song, a message or a memory when a phone touches it. A portfolio of finished pieces: each is poured by hand, so no two match.</p></header>
<ul class="pends">{pendants}</ul>
<p class="pend-cta"><a class="btn solid" href="/portals">See every pendant</a></p>
<div class="wk-grid" id="guide">
<a class="card guide" href="{E(g["url"])}"><img src="{nfcpos}" width="640" height="632" alt="Where to hold the phone: near the top of the back on an iPhone (XR and later), the centre or top of the back on Android" loading="lazy" decoding="async"><span><span class="tag">Free guide</span><h3>{E(g["title"])}</h3><p class="muted">{E(g["line"])}</p><span class="btn">Read the guide</span></span></a>
<div class="making"><p class="eyebrow">In the making</p>{making}</div></div></div></section>

<section class="sec music" id="music" data-nav="music"><div class="wrap band"><div><p class="eyebrow">The Listening Room</p><h2>{nsongs} songs, written and produced by Shae.</h2><p class="muted">Call-outs, love songs, festival anthems. Press play and keep reading.</p></div>
<a class="btn solid" href="/music">Open the Listening Room</a></div></section>

<section class="sources" id="sources-door" aria-labelledby="so-h"><div class="wrap so-wrap"><div class="so-copy"><p class="eyebrow">Sources</p><h2 id="so-h">Check our work.</h2><p class="muted">Every tactic and pattern names its source. The whole list is open.</p><p><a class="btn" href="/sources">Open the list</a></p></div><div class="so-art">{sources_cover()}</div></div></section>

{about}

<section class="support" id="support" data-night="1"><div class="wrap"><div><h2>Every book is free, and always will be.</h2>
<p class="muted">If one found you at the right moment, you can leave something in the hat. Pay what you like, or nothing at all; it keeps the next one free for the next person.</p></div>
<div class="pay">{pay}</div></div></section>
{feedback}
<section class="help" id="help" aria-labelledby="help-h"><div class="wrap"><h2 id="help-h">If you need help now</h2>
<ul class="help-list"><li><a href="tel:911"><b>911</b><span>Danger right now</span></a></li><li><a href="tel:988"><b>988</b><span>Crisis line, call or text</span></a></li><li><a href="tel:18007997233"><b>1-800-799-7233</b><span>Domestic violence hotline</span></a></li><li><a href="sms:88788&amp;body=START"><b>Text START to 88788</b><span>Domestic violence, by text</span></a></li></ul>
<p class="help-note">Outside the US, use your local emergency number. The red Leave now button, top right, closes this page at once.</p></div></section>
</main>
<footer><div class="wrap"><div><h2>Noble Father Creations</h2><p>Books, tools and handmade pieces by</p><img class="sig" src="/media/v18/signature.png" width="220" height="64" alt="Shae Stovell" loading="lazy"></div>
<div><h2>Books</h2><ul>{"".join(f'<li><a href="#books" data-shelf="{s["id"]}">{E(s["name"])}</a></li>' for s in d["shelves"])}<li><a href="#books" data-shelf="bigger">The bigger picture</a></li></ul></div>
<div><h2>Tools and music</h2><ul><li><a href="/playbook">The Pattern Decoder</a></li><li><a href="/shadowroot">The Root</a></li><li><a href="/music">The Listening Room</a></li><li><a href="/topics">Topics A to Z</a></li></ul></div>
<div><h2>Workshop</h2><ul><li><a href="/portals">The pendants</a></li><li><a href="/nfc/">NFC guide</a></li><li><a href="{E(d["tiktok"])}" target="_blank" rel="noopener">TikTok</a></li><li><a href="#support">Support the work</a></li></ul></div>
<div><h2>The maker</h2><ul><li><a href="/about">Who made this</a></li><li><a href="{E(AB.INSTAGRAM)}" target="_blank" rel="noopener me">Instagram</a></li><li><a href="{E(AB.THREADS)}" target="_blank" rel="noopener me">Threads</a></li><li><a href="{E(AB.FACEBOOK)}" target="_blank" rel="noopener me">Facebook</a></li><li><a href="mailto:{AB.EMAIL}">{AB.EMAIL}</a></li><li><a href="#feedback">Send a note</a></li></ul></div>
<p class="legal">Every book is free to share under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>: credit the author, no selling, no changes.</p></div></footer>"""

    # signature as a light PNG for the footer
    sig = Image.open(ROOT / "tools/brand/signature-shae-stovell.png").convert("L")
    rgba = Image.new("RGBA", sig.size, (236, 226, 207, 0)); rgba.putalpha(Image.eval(sig, lambda v: 255 - v))
    rgba = rgba.crop(rgba.getbbox()); rgba.thumbnail((440, 160)); MEDIA.mkdir(parents=True, exist_ok=True); rgba.save(MEDIA / "signature.png", optimize=True)
    ink = Image.new("RGBA", rgba.size, (58, 44, 26, 0)); ink.putalpha(rgba.getchannel("A")); ink.save(MEDIA / "signature-ink.png", optimize=True)

    body += chrome_html(())
    chrome_css, chrome_js = chrome_parts()
    text = re.sub(r"<[^>]+>", " ", body) + json.dumps(client, ensure_ascii=False) + "Close the bigger picture Pause That song could not start"
    fontcss = subset_fonts(html.unescape(text))
    home_js = (V22 / "home.js").read_text()
    # the script ships as a same-origin, content-hashed file so Chrome parses it off the main thread and repeat visits cache it
    import hashlib
    JSD = HUB / "h"; JSD.mkdir(exist_ok=True); urls = []
    for nm, code in (("home", home_js),):
        fn = f"{nm}-{hashlib.sha256(code.encode()).hexdigest()[:10]}.js"; (JSD / fn).write_text(code); urls.append(f"/h/{fn}")
    for old in JSD.glob("*.js"):
        if f"/h/{old.name}" not in urls: old.unlink()
    (home_url,) = urls
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#16110d"><meta name="color-scheme" content="dark">
<title>Noble Father Creations</title>
<meta name="description" content="Free books and tools by Shae Stovell.">
{(SRC / "favicon.html").read_text()}
<link rel="preload" href="/f/gloock-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/f/bodoni-var-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/f/bodoni-var-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{hp["dayImg"]}" as="image" fetchpriority="high">
<style>{fontcss}{(V22 / "base.css").read_text() + (V22 / "library.css").read_text()}</style>
<style id="nf-chrome-css">{chrome_css}</style>
</head><body>
{body}
<script type="speculationrules">{{"prefetch":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script>
<script type="application/json" id="home-data">{json.dumps(client, ensure_ascii=False).replace("</", "<\\/")}</script>
<script defer src="{home_url}"></script>
<script id="nf-chrome-js">{chrome_js}</script>
</body></html>
"""
    (HUB / "catalogue-redesign.html").write_text(page)
    print(f"hub/catalogue-redesign.html {len(page.encode()) // 1024} KB; media {sum(f.stat().st_size for f in MEDIA.iterdir()) // 1024} KB")


if __name__ == "__main__":
    main()
