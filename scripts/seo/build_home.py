#!/usr/bin/env python3
"""Homepage v18 "The Press" (owner, 2026-11-21). Replaces build_hub.py, which reshaped the old v17 page.

Sources (edit these, never the output):
  design/hub-v18/data.json   books, shelves, situations, tools, songs, Portals, links
  design/hub-v18/home.css    styles (tokens in docs/hub-redesign/DESIGN-STATE.md)
  design/hub-v18/home.js     behaviour
  design/hub-v18/img/        Portals photos, the NFC guide picture
  content/covers/signed/     the book covers (signature versions)
  tools/vendor/gsap-3.13.0/  GSAP core + ScrollTrigger, pasted inline (no outside requests)
Output: hub/catalogue-redesign.html, hub/media/v18/*.webp, hub/f/*.woff2

Full chain (sites.json hub.buildCommand):
  build_home.py && build_site.py && visit-counter.py hub/catalogue-redesign.html hub/topics.html
"""
import html, json, re, subprocess, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "design/hub-v18"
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

DOCK = '<div class="dock" id="dock" role="toolbar" aria-label="Page controls"><button class="ico sw" id="sound-btn" type="button" aria-label="Sound" aria-pressed="false" title="Sound on or off (off until you turn it on)"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 4.702a.705.705 0 0 0-1.203-.498L6.413 7.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.705.705 0 0 0 11 19.298z"/><g class="on"><path d="M16 9a5 5 0 0 1 0 6"/><path d="M19.364 18.364a9 9 0 0 0 0-12.728"/></g><g class="off"><line x1="22" x2="16" y1="9" y2="15"/><line x1="16" x2="22" y1="9" y2="15"/></g></svg><span class="ico-w">Sound</span></button><button class="ico sw" id="still-btn" type="button" aria-label="Motion" aria-pressed="true" title="Moving effects on or off"><svg viewBox="0 0 24 24" aria-hidden="true"><g class="on"><path d="M12 3l1.8 4.9L19 9.7l-4.2 3.2 1.4 5.1L12 15.2 7.8 18l1.4-5.1L5 9.7l5.2-1.8z"/></g><g class="off"><circle cx="12" cy="12" r="9"/><line x1="10" x2="10" y1="15" y2="9"/><line x1="14" x2="14" y1="15" y2="9"/></g></svg><span class="ico-w">Motion</span></button><button class="ico sw" id="theme-btn" type="button" aria-label="Atmosphere: Obsidian" title="Atmosphere: Obsidian, Dusk or Warm Parchment (this visit only)"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 3v18" /><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor" stroke="none"/></svg><span class="ico-w">Atmosphere</span></button><button class="ico sw" id="calm-btn" type="button" aria-label="Calm mode" aria-pressed="false" title="Calm mode: no motion, no sound, fewer decorations, one next step"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg><span class="ico-w">Calm</span></button><a class="leave" href="https://www.google.com/search?q=weather" data-leave aria-label="Leave now" title="Leave this site now (or press Esc)"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="m16 17 5-5-5-5"/><path d="M21 12H9"/></svg><span class="ico-w">Leave now</span></a></div>'

ONPAGE = [("#welcome", "Where to go"), ("#start-here", "Start here"), ("#library", "The Library"), ("/playbook", "The Pattern Decoder"), ("/shadowroot", "The Root"),
          ("#music", "The Listening Room"), ("#art", "The Portals"), ("#guide", "NFC guide"), ("#about", "Who made this"), ("#support", "Support the work"), ("/topics", "Topics A to Z")]

def chrome_html(hide=()):
    """hide: catalogue slugs left off the homepage (data.json music.hidden hides "music": its on-page row and its Catalogue row)."""
    rows = [(h, t) for h, t in ONPAGE if not ("music" in hide and h == "#music")]
    onpage = "".join(f'<li class="nf-row"><a href="{h}"><span class="nf-dot" aria-hidden="true"></span><span class="nf-num">{i:02d}</span><span class="nf-vol">{t}</span></a></li>' for i, (h, t) in enumerate(rows))
    return ('<div id="nf-chrome" class="nf-chrome" data-nf-page="home"><div class="nf-veil" aria-hidden="true"></div>'
            '<button class="nf-seal" type="button" aria-expanded="false" aria-controls="nf-panel" aria-label="NF, open the Catalogue — Noble Father Creations"><span class="nf-seal-mark" aria-hidden="true">NF</span></button>'
            '<div class="nf-scrim" aria-hidden="true"></div>'
            '<nav class="nf-panel" id="nf-panel" aria-label="The Catalogue" aria-hidden="true"><div class="nf-panel-head"><div><div class="nf-eyebrow">Noble Father Creations</div><h2 class="nf-panel-title">The Catalogue</h2></div>'
            '<button class="nf-close" type="button" aria-label="Close the Catalogue">&#10005;</button></div>'
            f'<div class="nf-onpage"><p class="nf-eyebrow" style="padding:14px 26px 0">On this page</p><ul class="nf-toc nf-toc-page">{onpage}</ul></div>'
            '<p class="nf-eyebrow" style="padding:14px 26px 0">Every book and page</p>'
            + CAT.toc("home", hide) + f'<div class="nf-panel-foot">{CAT.foot(hide)}</div></nav></div>')

sys.path.insert(0, str(Path(__file__).resolve().parent))
import about_content as AB   # the owner's bio, content/about.md
from seo_common import HELP_LINE   # owner, round 4 (13 Dec 2026): one small crisis line at the foot of the homepage

MUSIC = json.loads((ROOT / "instruments/music/MANIFEST.json").read_text())

GSAP_PLUGINS = ["ScrollTrigger", "SplitText", "DrawSVGPlugin"]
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


def sources_scene():
    """The reader in the library, peering over a massive book whose cover is the link to /sources. Pure inline SVG."""
    import random
    r = random.Random(7); shelves = []
    pal = ["#3a2418","#2c1c14","#4a2b1b","#1f2a2e","#2a2f24","#3b2a35","#21242f","#4b3a22","#2e1d1a","#3a3326"]
    for row, y in enumerate((120, 340, 560)):
        x = -20; out = []
        while x < 1640:
            w = r.randint(22, 46); h = r.randint(150, 200); c = r.choice(pal)
            out.append(f'<rect x="{x}" y="{y+200-h}" width="{w}" height="{h}" fill="{c}"/>')
            if r.random() < .5: out.append(f'<rect x="{x}" y="{y+200-h+16}" width="{w}" height="3" fill="#b88a3e" opacity=".55"/>')
            x += w + r.randint(0, 3)
        shelves.append(f'<g>{"".join(out)}<rect x="-20" y="{y+200}" width="1680" height="14" fill="#0c0805"/></g>')
    motes = "".join(f'<text class="so-n" x="{x}" y="{y}" style="--d:{d}s">{t}</text>' for x, y, t, d in
                    ((420,330,"1",0),(1180,300,"2",1.4),(300,620,"3",2.2),(1300,640,"4",.7),(560,220,"5",3),(1060,210,"6",2.6),(250,430,"7",1.9),(1350,470,"8",3.4)))
    return (f'<svg class="so-svg" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" role="group" aria-labelledby="so-t so-d">'
      '<title id="so-t">A figure in a fedora reads a massive book called Sources</title><desc id="so-d">A faceless figure in a fedora and dark suit stands in a candle-lit library and holds an enormous book upright, peering over its top. The cover reads Sources and opens the master sources list.</desc>'
      '<defs><linearGradient id="so-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0907"/><stop offset="1" stop-color="#241810"/></linearGradient>'
      '<radialGradient id="so-lamp" cx=".22" cy=".42" r=".6"><stop offset="0" stop-color="#ffbb66" stop-opacity=".55"/><stop offset="1" stop-color="#ffbb66" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="so-moon" cx=".82" cy=".1" r=".7"><stop offset="0" stop-color="#86ecd2" stop-opacity=".28"/><stop offset="1" stop-color="#86ecd2" stop-opacity="0"/></radialGradient>'
      '<linearGradient id="so-cov" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b1d22"/><stop offset=".55" stop-color="#3b1216"/><stop offset="1" stop-color="#25090c"/></linearGradient>'
      '<linearGradient id="so-gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1d38a"/><stop offset=".5" stop-color="#c79a45"/><stop offset="1" stop-color="#f1d38a"/></linearGradient>'
      '<linearGradient id="so-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1b10"/><stop offset="1" stop-color="#0a0604"/></linearGradient>'
      '<filter id="so-blur"><feGaussianBlur stdDeviation="14"/></filter></defs>'
      '<rect width="1600" height="1000" fill="url(#so-wall)"/>' + "".join(shelves) +
      '<rect width="1600" height="1000" fill="url(#so-lamp)"/><rect width="1600" height="1000" fill="url(#so-moon)"/>'
      '<rect y="860" width="1600" height="140" fill="url(#so-floor)"/><ellipse cx="800" cy="900" rx="330" ry="26" fill="#000" opacity=".6" filter="url(#so-blur)"/>'
      # figure behind the book
      '<g class="so-fig"><path d="M545 880 L575 540 Q600 430 700 410 L900 410 Q1000 430 1025 540 L1055 880 Z" fill="#14151a"/>'
      '<path d="M700 410 L800 520 L900 410 L860 400 L800 470 L740 400 Z" fill="#23252c"/><path d="M790 520 L800 700 L810 520 Z" fill="#0b0b0e"/>'
      '<ellipse cx="800" cy="360" rx="58" ry="66" fill="#050507"/><path d="M742 330 Q800 300 858 330 L858 345 Q800 320 742 345 Z" fill="#101014"/>'
      '<path d="M648 322 Q800 296 952 322 Q972 330 950 340 Q800 372 650 340 Q628 330 648 322 Z" fill="#0b0b0e"/>'
      '<path d="M718 318 Q720 214 800 204 Q880 214 882 318 Q800 296 718 318 Z" fill="#0e0e12"/><path d="M722 300 Q800 282 878 300 L878 316 Q800 296 722 316 Z" fill="#4a4a52"/>'
      '<path d="M648 322 Q800 296 952 322" fill="none" stroke="#86ecd2" stroke-opacity=".55" stroke-width="2"/><path d="M718 318 Q722 218 800 206" fill="none" stroke="#ffbb66" stroke-opacity=".5" stroke-width="2"/></g>'
      + motes +
      # the book, which is the link
      '<a href="/sources" class="so-link"><g transform="translate(0 -80)"><g class="so-book">'
      '<rect x="604" y="446" width="394" height="570" rx="6" fill="#0b0405" transform="translate(14 14)" opacity=".5"/>'
      '<rect x="600" y="436" width="400" height="570" rx="6" fill="url(#so-cov)"/><rect x="586" y="436" width="22" height="570" rx="4" fill="#1d0709"/>'
      '<rect x="620" y="456" width="360" height="530" rx="3" fill="none" stroke="url(#so-gold)" stroke-width="3"/><rect x="632" y="468" width="336" height="506" rx="2" fill="none" stroke="url(#so-gold)" stroke-width="1" opacity=".7"/>'
      '<circle cx="800" cy="600" r="64" fill="none" stroke="url(#so-gold)" stroke-width="2"/><circle cx="800" cy="600" r="50" fill="none" stroke="url(#so-gold)" stroke-width="1" opacity=".6"/>'
      '<path d="M800 556 L800 644 M756 600 L844 600 M769 569 L831 631 M831 569 L769 631" stroke="url(#so-gold)" stroke-width="1.5" opacity=".8"/>'
      '<text x="800" y="770" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="54" letter-spacing="5" fill="url(#so-gold)">SOURCES</text>'
      '<path d="M690 800 H910" stroke="url(#so-gold)" stroke-width="1.5"/><text x="800" y="846" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-style="italic" font-size="26" fill="#e9cf91">The master list</text>'
      '<text x="800" y="940" text-anchor="middle" font-family="Public Sans,system-ui,sans-serif" font-size="17" letter-spacing="5" fill="#c79a45" opacity=".9">SHAE STOVELL</text></g>'
      # hands over the book
      '<g class="so-hands" fill="#0a0a0d"><path d="M566 560 q-8 60 6 110 q10 20 28 10 l8 -100 q-6 -24 -22 -30 q-14 0 -20 10z"/><path d="M1034 560 q8 60 -6 110 q-10 20 -28 10 l-8 -100 q6 -24 22 -30 q14 0 20 10z"/></g></g></a></svg>')

def subset_fonts(text):
    """Subset the two families to the characters the page uses."""
    FONTS.mkdir(exist_ok=True)
    chars = "".join(sorted(set(text + " .,;:!?'\"“”‘’—–-()&/0123456789$@%+…")))
    jobs = [("tools/fonts/gloock/Gloock-Regular.ttf", "gloock-400-normal.woff2"),
            ("tools/fonts/public-sans/PublicSans[wght].ttf", "public-sans-100-900-normal.woff2"),
            ("tools/fonts/fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf", "fraunces-var-normal.woff2"),
            ("tools/fonts/fraunces/Fraunces-Italic[SOFT,WONK,opsz,wght].ttf", "fraunces-var-italic.woff2")]
    for src, out in jobs:
        subprocess.run([sys.executable, "-m", "fontTools.subset", str(ROOT / src), f"--text={chars}",
                        "--flavor=woff2", f"--output-file={FONTS / out}", "--layout-features=kern,liga,calt,onum,pnum,tnum"],
                       check=True)
    return ("@font-face{font-family:'Gloock';font-style:normal;font-weight:400;font-display:swap;src:url(/f/gloock-400-normal.woff2) format('woff2')}"
            "@font-face{font-family:'Public Sans';font-style:normal;font-weight:100 900;font-display:swap;src:url(/f/public-sans-100-900-normal.woff2) format('woff2')}"
            "@font-face{font-family:'Fraunces';font-style:normal;font-weight:100 900;font-display:swap;src:url(/f/fraunces-var-normal.woff2) format('woff2')}"
            "@font-face{font-family:'Fraunces';font-style:italic;font-weight:100 900;font-display:swap;src:url(/f/fraunces-var-italic.woff2) format('woff2')}")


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
    # The Listening Room is hidden from the homepage for now (owner, 13 Dec 2026): no section, door, nav row, now-playing bar,
    # footer link or player script. /music itself stays live. Set data.json music.hidden to false to bring it back.
    show_music = not d["music"].get("hidden")
    if not show_music:
        d["doors"] = [dr for dr in d["doors"] if dr["href"] != "#music"]
    man = {t["file"]: t for t in json.loads((ROOT / "instruments/music/MANIFEST.json").read_text())["tracks"]}

    # images
    for b in d["books"]:
        folder = "original" if b.get("src") == "original" else "signed"
        src = ROOT / "content/covers" / folder / b["cover"]
        b["img"], b["w"], b["h"] = webp(src, b["slug"], 480)
        b["imgLg"] = webp(src, b["slug"], 760)[0]
    for t in d["tools"]:
        t["img"], t["w"], t["h"] = webp(ROOT / "content/covers/signed" / t["cover"], t["slug"], 480)
    for lg in d["logos"]:
        lg["img"] = webp(SRC / "img" / lg["file"], "logo-" + lg["id"], 560, 64)[0]
    logo_by = {lg["id"]: lg for lg in d["logos"]}
    # the navigator's wax seal (Artlist render, cut out with its alpha kept): 168px = 3x the 56px button
    sw = Image.open(SRC / "img/seal-wax.png").convert("RGBA").resize((168, 168), Image.LANCZOS)
    sw.save(MEDIA / "seal-wax-168.webp", "WEBP", quality=86, method=6)
    for i, p in enumerate(d["portals"]):
        p["dayImg"] = webp(SRC / "img" / p["day"], f"portal-{i}-day", 720)[0]
        p["nightImg"] = webp(SRC / "img" / p["night"], f"portal-{i}-night", 720)[0]
    nfcpos = webp(SRC / "img" / "nfc-reading-position.jpg", "nfc-reading-position", 640, 78)[0]
    d["guide"]["src"] = webp(SRC / "img" / d["guide"]["img"], "nfc-guide", 640)[0]
    for t in d["music"]["tracks"]:
        t["dur"] = round(man[t["file"]]["duration"])
    books = {b["slug"]: b for b in d["books"]}
    fmt = lambda s: f"{s // 60}:{s % 60:02d}"

    def book_li(b, eager=False):
        return (f'<li data-shelf="{b["shelf"]}" data-q="{E((b["title"] + " " + b["line"]).lower())}"><a class="bk" href="/{b["slug"]}"><span class="cov" style="aspect-ratio:{b["w"]}/{b["h"]}"><img src="{b["img"]}" width="{b["w"]}" height="{b["h"]}" '
                f'alt="" loading="{"eager" if eager else "lazy"}" decoding="async"><span class="glint" aria-hidden="true"></span></span><b>{E(b["title"])}</b><small>{E(b["line"])}</small></a></li>')

    def tint(sid):
        px = []
        for b in d["books"]:
            if b["shelf"] != sid: continue
            im = Image.open(HUB / b["img"].lstrip("/")).convert("RGB").resize((8, 8))
            px += [im.getpixel((x, y)) for x in range(8) for y in range(8)]
        r, g, bl = (sum(c[i] for c in px) // len(px) for i in range(3))
        return f"#{r:02x}{g:02x}{bl:02x}"

    shelves = "".join(
        f'<div class="shelf" id="shelf-{s["id"]}" style="--tint:{tint(s["id"])}"><div><h3>{E(s["name"])}</h3><svg class="rule" viewBox="0 0 200 10" preserveAspectRatio="none" aria-hidden="true"><path d="M2 6 C40 3 80 8 120 5 S180 3 198 6"/></svg><p class="why">{E(s["why"])}</p></div>'
        f'<ul class="books" aria-label="{E(s["name"])}">' + "".join(book_li(b) for b in d["books"] if b["shelf"] == s["id"]) + "</ul></div>"
        for s in d["shelves"])
    catbtns = "".join(f'<button class="cat" type="button" data-cat="{s["id"]}" aria-pressed="false">{E(s["name"])}</button>' for s in d["shelves"]) + '<button class="cat" type="button" data-cat="bigger" aria-pressed="false">The bigger picture</button>'
    bigger = "".join(book_li(b) for b in d["books"] if b["shelf"] == "bigger")
    spines = "".join(f'<i style="background-image:url({b["img"]})"></i>' for b in d["books"] if b["shelf"] == "bigger")
    chips = "".join(f'<button class="chip" type="button" data-s="{s["id"]}" aria-pressed="false">{E(s["label"])}</button>' for s in d["situations"])
    lookups = "".join(f'<li><a href="{E(x["href"])}">{E(x["label"])}</a></li>' for x in d["lookups"])
    tools = "".join(f'<a class="tool tool-{t["slug"]}" href="/{t["slug"]}"><span class="tool-art"><img src="{t["img"]}" width="{t["w"]}" height="{t["h"]}" alt="" loading="lazy" decoding="async">' + ('<span class="scan" aria-hidden="true"></span>' if t["slug"] == "playbook" else ROOTS_SVG if t["slug"] == "shadowroot" else '') + '</span><span class="glare" aria-hidden="true"></span>'
                    f'<span><h3>{E(t["title"])}</h3><p class="muted">{E(t["line"])}</p></span></a>' for t in d["tools"])
    live = d["music"]["live"]
    music_link = '<a class="more" href="/music">Open the Listening Room</a>' if live else '<p class="more is-off">176 songs, back soon</p>'
    tracks = "".join(
        f'<li class="trk" data-src="/music/audio/{E(t["file"])}" data-title="{E(t["title"])}">'
        + (f'<button class="play" type="button" aria-label="Play {E(t["title"])}">{PLAY}</button>' if live else f'<span class="n" aria-hidden="true">{i + 1}</span>')
        + f'<span><span class="t">{E(t["title"])}</span><span class="s">{E(t["shelf"])}</span></span><time>{fmt(t["dur"])}</time>'
        + '<span class="bar" aria-hidden="true"><i></i></span></li>' for i, t in enumerate(d["music"]["tracks"]))
    pairs = "".join(
        f'<li><figure class="portal" data-name="{E(p["name"])}" data-set="{E(p["set"])}"><img class="day" src="{p["dayImg"]}" width="700" height="875" alt="{E(p["name"])} pendant in daylight" loading="lazy" decoding="async">'
        f'<img class="night" src="{p["nightImg"]}" width="700" height="875" alt="" loading="lazy" decoding="async">'
        f'<span class="lamp" aria-hidden="true"></span></figure>'
        f'<p class="legend"><span>{E(p["name"])}</span><button class="charge" type="button">'
        f'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="20" class="track"/><circle cx="24" cy="24" r="20" class="fill" pathLength="1"/></svg>'
        f'<span class="label">Hold to charge</span><span class="vh"> {E(p["name"])}</span></button></p><p class="vh portal-status" role="status"></p></li>'
        for p in d["portals"])
    making = "".join(f'<div class="mk card soon">{ICONS[m["icon"]]}<span><b>{E(m["title"])}</b><small>{E(m["line"])}</small></span></div>' for m in d["making"])
    g = d["guide"]
    pay = "".join(f'<a class="btn" href="{E(p["url"])}" target="_blank" rel="noopener">{E(p["name"])} {E(p["handle"])}</a>' for p in d["support"])
    ribbon_titles = [books[s]["title"] for s in ("longafter", "silence", "atwill", "repair", "loop", "scale", "slowtake", "feminine")]
    ribbon = "".join(f"<span>{E(t)}</span>" for t in ribbon_titles) * 2
    first = books["longafter"]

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
              "situations": d["situations"],
              # the whole Listening Room catalogue, compact: [title, file, seconds, shelf index]; rows are built only when someone opens the list
              "songs": {"shelves": [sh["name"] for sh in MUSIC["shelves"]],
                        "t": [[t["title"], t["file"], round(t["duration"]), [sh["id"] for sh in MUSIC["shelves"]].index(t["shelf"])] for t in MUSIC["tracks"]]}}
    if not show_music:
        del client["songs"]
    nav = [("books", "#library", "Books"), ("decoder", "/playbook", "Pattern Decoder"), ("root", "/shadowroot", "The Root"), ("music", "#music", "Music"), ("art", "#art", "Art"), ("nfc", "#guide", "NFC guide")]
    if not show_music:
        nav = [x for x in nav if x[0] != "music"]
    music_sec = f"""<section class="sec music" id="music" data-nav="music"><div class="wrap"><div class="music-head"><div><h2>The Listening Room</h2><p class="muted" style="margin-top:16px">Songs written and produced by Shae: call-outs, love songs, festival anthems.</p></div>
{music_link}</div>
<ul class="tracks">{tracks}</ul><button class="btn all-songs" id="all-btn" type="button" aria-expanded="false" aria-controls="all-songs">Show all {len(MUSIC["tracks"])} songs</button><div class="all-songs" id="all-songs" hidden></div><p class="note" id="music-note" role="status">{"" if live else E(d["music"]["note"])}</p></div></section>
""" if show_music else ""
    nowbar = f'<div class="nowbar" id="nowbar" hidden><button class="play" id="np-play" type="button" aria-label="Pause">{PAUSE}</button><span class="np-t"><span class="np-k">Now playing</span><b id="np-title"></b></span><button class="np-next" id="np-next" type="button" aria-label="Next song"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 1l8 6-8 6zM11 1h2v12h-2z"/></svg></button><span class="np-bar" aria-hidden="true"><i id="np-prog"></i></span></div>\n' if show_music else ""
    music_foot = '<li><a href="/music">The Listening Room</a></li>' if show_music else ""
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
    navhtml = "".join(f'<a href="{h}" data-nav="{k}">{t}</a>' for k, h, t in nav)
    sheet_links = "".join(f'<a href="{h}">{t}</a>' for k, h, t in nav) + '<a href="/topics">Topics A to Z</a><a href="#about">Who made this</a><a href="#support">Support the work</a>'

    door_tiles = "".join(f'<a class="door-t" href="{dr["href"]}" data-logo="{dr["logo"]}"><img src="{logo_by[dr["logo"]]["img"]}" width="640" height="640" alt="" style="object-position:{logo_by[dr["logo"]]["pos"]}" decoding="async"{' fetchpriority="high"' if k == 0 else ''}><b>{E(dr["label"])}</b></a>' for k, dr in enumerate(d["doors"]))
    deck = "".join(f'<img src="{lg["img"]}" data-logo="{lg["id"]}" alt="" width="640" height="640" style="object-position:{lg["pos"]}" decoding="async">' for lg in d["logos"])
    body = f"""<a class="skip" href="#main">Skip to the books</a>
<header class="top"><div class="wrap"><a class="brand" href="/">Noble Father</a>
<nav class="nav" aria-label="Sections"><span class="pill" aria-hidden="true"></span>{navhtml}</nav>
</div><span class="progress" aria-hidden="true"><i></i></span></header>
{nowbar}
<div class="ribbon" aria-hidden="true"><div class="ribbon-track">{ribbon}</div></div>
<main id="main">
<section class="doors" id="welcome" aria-labelledby="welcome-title"><span class="anchor" id="top"></span><div class="wrap">
<div class="doors-head"><p class="eyebrow">Shae Stovell</p><h1 id="welcome-title">Noble Father Creations</h1><p class="tagline">Worn in the light. <span>Alive in the dark.</span></p><div class="notice" id="notice"><p class="notice-line" id="notice-line">Every book here is free. You owe us nothing. Read at your own pace.</p><button class="notice-btn" id="notice-btn" type="button" tabindex="-1" aria-hidden="true">Notice what changed</button><p class="notice-note" id="notice-note" aria-live="polite" hidden></p></div><p class="doors-cta"><a class="btn solid" href="#start-here">Start here</a></p></div>
<nav class="door-grid" aria-label="Where to go">{door_tiles}</nav>
<div class="deck" aria-hidden="true">{deck}</div></div></section>
<section class="hero" id="start-here" data-nav="books"><div class="wrap"><div>
<h2 class="h1"><span class="ln"><span>Free books for</span></span> <span class="ln"><span>the moment you</span></span> <span class="ln"><span>start to wonder.</span></span></h2>
<p class="lede">Field guides on manipulation and control, written plainly by Shae Stovell. Free to read, nothing to sign up for.</p>
<p class="ask" id="ask">What's happening?</p>
<div class="chips" role="group" aria-labelledby="ask">{chips}</div>
<p class="vh" id="result-status" role="status"></p>
<div class="result" id="result" role="region" aria-labelledby="result-title"><div><div class="result-inner">
<div class="result-head"><h2 id="result-title">Your starting point</h2><button class="redo" id="redo" type="button">Change answer</button><p class="muted" id="result-note"></p></div>
<div class="result-grid" id="result-grid"></div></div></div></div></div>
<figure class="stage"><div class="halo"></div><span class="floor" aria-hidden="true"></span><div class="book-in"><div class="book-tilt"><div class="book3d"><span class="back" aria-hidden="true"></span><span class="sp"></span><span class="tp" aria-hidden="true"></span><span class="bt" aria-hidden="true"></span><div class="inside" aria-hidden="true"><span class="page-k">Chapter one</span><span class="lines"></span><span class="page-sig"></span></div><span class="riffle" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><div class="face" id="hero-face"><div class="leaf" id="hero-leaf"><span class="sheen" aria-hidden="true"></span><img id="hero-cover" src="{first["imgLg"]}" width="760" height="1133" alt="{E(first["title"])}, cover" fetchpriority="high" decoding="async"></div></div><span class="pg"></span></div></div></div>
<figcaption>Your answer turns the book.</figcaption></figure></div></section>



<section class="cinema" id="intro" aria-label="Introduction video"><div class="wrap"><figure class="frame"><video id="intro-video" aria-label="Introduction video, nine seconds, starts without sound" playsinline preload="metadata" controls controlslist="nodownload noremoteplayback" disablepictureinpicture muted poster="/media/intro-poster.webp" width="540" height="960"><source src="/media/intro.mp4" type="video/mp4"></video><span class="sheen" aria-hidden="true"></span></figure><p class="cin-cap"><b>Nine seconds.</b> <span>Starts quiet. Turn Sound on from the bar to hear it.</span></p></div></section>

<section class="sec" id="library" data-nav="books"><div class="wrap">
<div class="sec-head"><h2>The library</h2><p class="muted">Fourteen free books. Find the shelf that sounds like your life; each one opens straight to the first chapter.</p></div>
<div class="lib-tools"><div class="strip" id="cat-strip" role="group" aria-label="Show books by shelf"><button class="cat" type="button" data-cat="all" aria-pressed="true">All</button>{catbtns}</div><label class="vh" for="lib-q">Search the books</label><input class="lib-q" id="lib-q" type="search" inputmode="search" enterkeyhint="search" autocomplete="off" placeholder="Search the books" spellcheck="false"></div><p class="vh" id="lib-status" role="status"></p>
{shelves}
<div class="door" id="door" data-open><div class="door-head"><div class="spines" aria-hidden="true">{spines}</div>
<div><h3>{E(d["bigger"]["name"])}</h3><p class="muted">{E(d["bigger"]["why"])}</p></div></div>
<div class="door-body" id="door-body"><div><ul class="books" aria-label="The bigger picture">{bigger}</ul></div></div></div>
</div></section>

<section class="sec" id="tools" data-nav="tools" style="padding-top:0"><span class="anchor" id="instruments"></span><div class="wrap">
<div class="sec-head"><h2>Free tools</h2><p class="muted">For when you need a name for something, or a few quiet minutes.</p></div>
<div class="tools">{tools}</div>
<div class="lookup" id="lookup"><h3>Look up a pattern</h3><p class="muted">What each one looks like, what it isn't, and a safe next step, in plain words.</p><ul class="lookups">{lookups}</ul><p class="lookup-more"><a href="/playbook">All 335 tactics in the Pattern Decoder</a><a href="/topics">Every topic, A to Z</a></p></div></div></section>

{music_sec}
<section class="threshold" id="art" data-nav="art" data-night="1"><span class="anchor" id="workshop"></span><span class="anchor" id="manifesto"></span><span class="burn" aria-hidden="true"></span><span class="stars" aria-hidden="true"></span><div class="wrap">
<h2><span class="lit">Worn in the light.</span> <span class="glowline">Alive in the dark.</span></h2>
<p class="muted">The Workshop: hand-poured resin pendants with a strontium glow and a chip inside that plays a song, a message or a memory when a phone touches it.</p></div></section>

<section class="workshop" data-nav="art" data-night="1"><div class="wrap">
<h3>The Portals</h3><p class="muted" style="margin-top:20px">A portfolio of finished pieces. Strontium drinks in light and gives it back in the dark: press and hold a pendant to charge it, then let go. Every photo shows the real glow; each set glows its own colour. The shop opens soon.</p>
<ul class="pairs portals">{pairs}</ul>
<a class="more" href="/portals" style="margin-top:24px">See every Portal</a>
<div class="wk-row" id="guide" data-nav="nfc">
<a class="card guide" href="{E(g["url"])}"><img src="{g["src"]}" width="600" height="852" alt="" loading="lazy" decoding="async"><span><img class="nfc-pos" src="{nfcpos}" width="640" height="632" alt="Where to hold the phone: near the top of the back on an iPhone (XR and later), the centre or top of the back on Android" loading="lazy" decoding="async"><span class="tag">Free guide</span><h3>{E(g["title"])}</h3><p class="muted">{E(g["line"])}</p><span class="btn">Read the guide</span></span></a>
<div class="making"><p>In the making</p>{making}</div></div></div></section>

<section class="sources" id="sources-door" data-night="1" aria-labelledby="so-h"><div class="wrap so-wrap"><div class="so-copy"><h2 id="so-h">Check our work.</h2><p class="muted">Every tactic and pattern names where it came from. The whole list is open to anyone.</p><p><a class="btn" href="/sources">Open the sources list</a></p></div><div class="so-art">{sources_scene()}</div></div></section>

{about}

<section class="support" id="support" data-night="1"><div class="wrap"><div><h2 style="font-size:clamp(32px,2vw + 18px,48px)">Every book is free, and always will be.</h2>
<p class="muted" style="margin-top:16px">If one found you at the right moment, you can leave something in the hat. Pay what you like, or nothing at all; it keeps the next one free for the next person.</p></div>
<div class="pay">{pay}</div></div><span class="anchor" id="maker"></span></section>
{feedback}
</main>
<footer><div class="wrap"><div><h2>Noble Father Creations</h2><p>Books, tools and art by</p><img class="sig" src="/media/v18/signature.png" width="220" height="64" alt="Shae Stovell" loading="lazy"><button class="btn up" id="up" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>Back to the light</button></div>
<div><h2>Books</h2><ul>{"".join(f'<li><a href="#shelf-{s["id"]}">{E(s["name"])}</a></li>' for s in d["shelves"])}<li><a href="#door">The bigger picture</a></li></ul></div>
<div><h2>{"Tools and music" if show_music else "Tools"}</h2><ul><li><a href="/playbook">The Pattern Decoder</a></li><li><a href="/shadowroot">The Root</a></li>{music_foot}<li><a href="/topics">Topics A to Z</a></li></ul></div>
<div><h2>Art</h2><ul><li><a href="/portals">The Portals</a></li><li><a href="/nfc/">NFC guide</a></li><li><a href="{E(d["tiktok"])}" target="_blank" rel="noopener">TikTok</a></li><li><a href="#support">Support the work</a></li></ul></div>
<div><h2>The maker</h2><ul><li><a href="/about">Who made this</a></li><li><a href="{E(AB.INSTAGRAM)}" target="_blank" rel="noopener me">Instagram</a></li><li><a href="{E(AB.THREADS)}" target="_blank" rel="noopener me">Threads</a></li><li><a href="{E(AB.FACEBOOK)}" target="_blank" rel="noopener me">Facebook</a></li><li><a href="mailto:{AB.EMAIL}">{AB.EMAIL}</a></li><li><a href="#feedback">Send a note</a></li></ul></div>
<p class="legal">Every book is free to share under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>: credit the author, no selling, no changes.</p>
<p class="legal help">{HELP_LINE}</p></div></footer>"""

    # signature as a light PNG for the footer
    sig = Image.open(ROOT / "tools/brand/signature-shae-stovell.png").convert("L")
    rgba = Image.new("RGBA", sig.size, (236, 226, 207, 0)); rgba.putalpha(Image.eval(sig, lambda v: 255 - v))
    rgba = rgba.crop(rgba.getbbox()); rgba.thumbnail((440, 160)); MEDIA.mkdir(parents=True, exist_ok=True); rgba.save(MEDIA / "signature.png", optimize=True)
    ink = Image.new("RGBA", rgba.size, (58, 44, 26, 0)); ink.putalpha(rgba.getchannel("A")); ink.save(MEDIA / "signature-ink.png", optimize=True)

    body += chrome_html(() if show_music else ("music",))
    body += DOCK
    chrome_css, chrome_js = chrome_parts()
    text = re.sub(r"<[^>]+>", " ", body) + json.dumps(client, ensure_ascii=False) + "Close the bigger picture Pause That song could not start"
    fontcss = subset_fonts(html.unescape(text))
    # GSAP core + only the plugins the page uses (all vendored in tools/vendor/gsap-3.13.0, free under the GSAP standard licence)
    home_js = (SRC / "home.js").read_text()
    if not show_music:   # the player script serves only the Listening Room section
        home_js = re.sub(r"  /\* music:start .*?/\* music:end \*/\n", "", home_js, count=1, flags=re.S)
        assert "music:start" not in home_js and "#nowbar" not in home_js, "music block not removed"
    gs = "\n".join((ROOT / f"tools/vendor/gsap-3.13.0/{p}.min.js").read_text() for p in ["gsap"] + GSAP_PLUGINS)
    # scripts ship as same-origin, content-hashed files so Chrome parses them off the main thread (inline scripts are parsed on it) and repeat visits cache them
    import hashlib
    JSD = HUB / "h"; JSD.mkdir(exist_ok=True); urls = []
    for nm, code in (("gsap", gs), ("home", home_js)):
        fn = f"{nm}-{hashlib.sha256(code.encode()).hexdigest()[:10]}.js"; (JSD / fn).write_text(code); urls.append(f"/h/{fn}")
    for old in JSD.glob("*.js"):
        if f"/h/{old.name}" not in urls: old.unlink()
    gs_url, home_url = urls
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#16110d"><meta name="color-scheme" content="dark">
<title>Noble Father Creations</title>
<meta name="description" content="Free books and tools by Shae Stovell.">
{(SRC / "favicon.html").read_text()}
<link rel="preload" href="/f/gloock-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/f/fraunces-var-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/f/fraunces-var-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{first["imgLg"]}" as="image">
<style>{fontcss}{(SRC / "home.css").read_text()}</style>
<style id="nf-chrome-css">{chrome_css}</style>
</head><body>
{body}
<script type="application/json" id="home-data">{json.dumps(client, ensure_ascii=False).replace("</", "<\\/")}</script>
<script defer src="{gs_url}"></script>
<script defer src="{home_url}"></script>
<script id="nf-chrome-js">{chrome_js}</script>
</body></html>
"""
    (HUB / "catalogue-redesign.html").write_text(page)
    print(f"hub/catalogue-redesign.html {len(page.encode()) // 1024} KB; media {sum(f.stat().st_size for f in MEDIA.iterdir()) // 1024} KB")


if __name__ == "__main__":
    main()
